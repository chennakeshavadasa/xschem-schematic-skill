# Logic in an analog simulation

A complete chip is only as good as its weakest path, and logic that is represented by a model hides some of these paths and invents others. Decide for every block how it is represented, say it on the sheet, and prove it once against
transistors. The numbers on this page were measured with ngspice 47 and the IHP kit; `tests/test_facts.py` of the repository measures them again.

## The ways

| Way | What it is | Good for |
|---|---|---|
| transistors | gates of the kit's library, `s.gate("nand2", "x3", x, y, "VDD", "VSS")`: xschem writes their transistors out from the kit's own sheets | whatever is fast or loads an analog node: the first dividers, phase detector, clock path, level shifters, the start of the chip |
| event models of ngspice (XSPICE) | `d_inverter`, `d_nand`, `d_dff`, ... between two bridges | slow logic that only sets switches, long simulations |
| Verilog beside ngspice (`d_cosim`) | the source code of the logic, compiled with Verilator or Icarus Verilog | large state machines that were verified by themselves; the final netlist of gates as well. Icarus has to be built with its library `libvvp`, which the package of Ubuntu 24.04 does not have. See below |

Mixed is normal: transistors where it is fast, models behind them. Large logic is verified in its own simulator first; here only what passes between logic and analog is in question.

## What a model hides: one flip-flop, four ways

The library's flip-flop `sg13g2_dfrbp_1` as a divider by two; tt, 27 C, 1.2 V, 5 fF at its output, input edges of 20 ps.

| The flip-flop as | Clock to output | Divides up to | Current from the supply at 1 GHz |
|---|---|---|---|
| transistors | 189 ps | 3.6 GHz | 44 uA |
| `d_dff` and bridges with their default values | 3.5 ns | 0.49 GHz | 0 |
| the same, every delay 1 ps, output edges of 20 ps | 14 ps | more than 20 GHz | 0 |
| the same, its delay fitted to the transistors | 189 ps | 5.6 GHz | 0 |

The default values let a good divider fail. Without delays, one that cannot work passes. Even the fitted model is too good by half, for it knows no setup time.

The model takes no current from the net it reads. A ring of five library gates that drives this clock input runs at 3.06 GHz with the flip-flop's transistors, at 3.34 GHz with the model, and at 3.08 GHz with the model and 2.8 fF, the
capacitance that the library's Liberty file gives for this pin.

The fitted model, as lines of a bench:

```spice
a1 [clk] [dclk] adc
.model adc adc_bridge(in_low='vdd/2' in_high='vdd/2' rise_delay=1p fall_delay=1p)
a2 dqn dclk null null dq dqn ff
.model ff d_dff(ic=0 clk_delay=177p rise_delay=1p fall_delay=1p)
a3 [dq] [q] dac
.model dac dac_bridge(out_low=0 out_high='vdd' t_rise=20p t_fall=20p)
Cin clk 0 2.8f
```

**Always write the bridges yourself.** Where a logic model meets an analog node without one, ngspice puts one in: for logic of 3.3 V with its threshold at 1.65 V. In a circuit of 1.2 V such an input never switches, and the output swings to
3.3 V. (`.param vcc=1.2` changes that value.)

## Verilog beside ngspice

```spice
A1 [clk rst] [dclk drst] adc
.model adc adc_bridge(in_low='vdd/2' in_high='vdd/2')
A2 [dclk drst] [d1 d0] null dut
.model dut d_cosim simulation="ivlng" sim_args=["cnt"] delay=1p
A3 [d1 d0] [q1 q0] dac
.model dac dac_bridge(out_low=0 out_high='vdd')
```

`iverilog -g2012 -o cnt -s cnt cnt.v` makes the file `cnt` that stands in `sim_args`; it lies in the folder where ngspice runs. The inputs stand in the order of the module's ports, then the outputs; a bus `[1:0]` begins with its highest bit.
The library `libvvp` has to be found (`LD_LIBRARY_PATH`).

Three things fail **without a message**; all outputs then stay at 0 V:

- **No `` `timescale`` in the Verilog file.** Its unit of time is then a second, and the counter never moves within nanoseconds.
- **An asynchronous reset that is active from the start.** `always @(posedge clk or negedge rst_n)` needs an edge, and a reset that is low from time zero gives none: the registers stay unknown, and the bridge shows unknown as 0 V. Begin
  with the reset inactive for a moment, or let a clock edge see it.
- **Unknown bits in general.** 0 V at an output can mean "0" or "unknown". Write one line with `$monitor` in the Verilog file for the first run.

ngspice sets `trtol` to 1 as soon as one digital part is in the circuit ("Reducing trtol to 1"). A comparison without the logic needs `.options trtol=1`, or it is run less finely.

With the whole chip together: the logic as its final gates, the block in question as transistors, others as models only with numbers from their own recorded results at the same corner; the sheet of the bench says which.

## Which way each simplification errs

| What is left out | Better than it is | Worse than it is | What to do |
|---|---|---|---|
| delay of the gates | loops look stable, races and late resets vanish | with default values (1 ns for each model and bridge) fast logic fails | measure the kit's gate with its real load at the slowest and the fastest corner, and give the models these values |
| input capacitance | drivers and oscillators are too fast | | a capacitor at every input, from the library's Liberty file |
| setup, hold, slow edges | no missed edge, never a state in between | | the parts near their limit as transistors |
| drive strength | the output is an ideal source: any load, always the same edge | | a buffer of the kit behind the bridge, where the load counts |
| supply current | quiet supply, too small a total | | add the measured or estimated current of the logic, and say so |
| levels | logic works below its lowest supply, level shifters seem needless | a fixed threshold is wrong at another supply | thresholds and levels from the parameter of the supply, as above; a model never follows a supply that ramps |
| start | flip-flops start at `ic`, so a missing reset stays unseen | | start with the reset of the chip; run it once with the other start value |
| corners | the logic is the same in every condition | | fit it for each corner, or take the slowest everywhere and say so |

## Before you believe the result

1. Replace one modelled block by its transistors for a few clock periods, at the slowest corner, and compare edges and currents.
2. Start from zero: supply ramp, bias, reset, enable, in the order of the real chip. No start values set by hand.
3. Look at the step: ten points or more on the fastest edge between logic and analog. Halve it once.
4. Say on the sheet under `assumed` what is a model and with which values: "Divider stages 3 to 7 are event models with 190 ps, 2.8 fF at each clock input and no supply current."
