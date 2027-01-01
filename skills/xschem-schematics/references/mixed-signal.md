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

Four things fail **without a message**; the outputs then stay at 0 V:

- **No `` `timescale`` in the Verilog file.** Its unit of time is then a second, and the counter never moves within nanoseconds.
- **An asynchronous reset that is active from the start.** `always @(posedge clk or negedge rst_n)` needs an edge, and a reset that is low from time zero gives none: the registers stay unknown, and the bridge shows unknown as 0 V. Begin
  with the reset inactive for a moment, or let a clock edge see it.
- **An output that is 1 from the start and never changes.** If its value comes from a variable with a value in its declaration (`reg r = 1; assign q = r;`), ngspice may never hear of it (it depends on the set-up: the same small test gave 0 V one day and the right level another). Give every output of the wrapper a delay (`assign #1 q = r;`),
  and let the program compare each static line, a trim code for instance, with the number that the logic was given.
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

## Traps of a long mixed run

Found in long runs of a mixed-signal circuit of some thousand transistors beside its gate netlist, in ngspice with Icarus Verilog through `d_cosim`:

| What happens | Why | What to do |
|---|---|---|
| every answer of the logic is 1 ns late | the bridge into the logic has a default delay of its own | `rise_delay=1p fall_delay=1p` on every `adc_bridge`; look for the bridges that ngspice puts in by itself |
| a pulse that delay cells make is missing | a gate that a program turned into a model without delay does nothing in zero time | the cells that make a pulse get their real delay |
| "Timestep too small" at cold corners, right at the start | the first step of `tran 5n 18u` is 0.5 ns and jumps over everything the logic does in its first 0.1 ns | a short first step and a separate limit: `tran 0.1n 18u 0 5n` |
| the solver crawls for minutes | steps of picoseconds were forced while the logic switches a gain or a threshold | force fine steps only round the edges that are measured (a breakpoint source, or a small maximum step in a window) |
| the run hangs for ever at the start | a port of the logic with more than 32 bits | one port for each line |
| the analog part starts dead | every output of the logic is 0 at time 0, also those that rest high | hold such lines from the bench until the logic is awake |
| the bias is wrong at first and creeps back over tens of microseconds | the same for lines that never change: a trim code is 0 at time 0, and the operating point is computed with it | each such line comes from its number for the first nanoseconds, then from the logic. Let the program compare a bias level at time 0 with the same level at the end, and refuse the run when they differ |
| the run judges an old version of a block | the netlist of the top carries a copy of every cell; the cell was drawn again, the top was not | before a long run compare each cell in the top's netlist with the cell's own |
| a good run is stopped as "crawling" | the watchdog counts the clock on the wall, and the machine is busy | count the processor time that the simulator has had |
| a calibration comes out wrong while everything beside it is right (practice) | `method=trap` with a free-running ring in the circuit: its trapezoidal ringing moves the period | `method=gear`; compare the period once with both |
| a counter is short by one now and then, a word is wrong though every wave of the circuit is right | `d_cosim` of ngspice 47 loses an edge of the circuit that is handed over at the very instant of an output of the logic or less than a third of its `delay` after it. No message. In a long run with a ring that was about one edge in 200 | `scripts/cosim_edge.py` provokes it (100 of 100 edges lost, none with the repair) and sends 4500 random edges behind it; `scripts/ngspice_cosim_edge.patch` repairs it. Before you look for a fault in the circuit, count the edges in the waves and those the logic saw (a counter with `$display` in the wrapper) |
| after a repair of a tool some results are right and others stay wrong at the same places (practice) | the repair covers the case that was found, not its neighbour. Here: edges just behind an output were kept, those at the very same instant were still thrown away | besides the test for the known cause, one with random cases that knows nothing of it; run the failing cases themselves again before you call it repaired |
| results of the old simulator come back after the repair | kept results are found again by circuit, bench and condition, not by the version of the simulator | name the version of every tool in the key, or keep the results of each version in a folder of their own |
| a flip-flop changes its state without a clock edge, at the full supply, in a slow simulation (practice) | steps much longer than the latch's own time: the solver lands in the other stable state when an input changes | steps of 1 ns at the most from the first input edge on; check the state before the event that you want to look at |
| a ring or an oscillator runs 10 % too fast | the wires inside the blocks are missing though the bench of the block had them | carry the counted wire capacitance of every block into the joined run |

Not every block has to be transistors in every run. A block that rests is represented by a stand-in: it draws its recorded current, loads its lines with its real input capacitance, and drives its outputs to the levels it has at rest.
Each stand-in is compared once with its transistors, and a table on the bench says which block was represented how. Its error has to be on the bad side.

- **The largest step.** The logic wakes the analog solver only at its own edges; in between the step grows up to the largest one of `.tran`. A clocked comparator then regenerates inside a step or two and can decide wrongly, without a message: a circuit that is right by itself
  reads wrong in the whole. Give the run a largest step well below the latch's time constant times ten, and show by halving it that no answer changes.
- **Start values of a big circuit.** Where the whole finds no operating point, start the analog block alone, and give its node voltages to the whole as start values.

## Before you believe the result

1. Replace one modelled block by its transistors for a few clock periods, at the slowest corner, and compare edges and currents.
2. Start from zero: supply ramp, bias, reset, enable, in the order of the real chip. No start values set by hand.
3. Look at the step: ten points or more on the fastest edge between logic and analog. Halve it once.
4. Look at every block's own values again inside the joined circuit: voltage left at each transistor, levels, thresholds. A bench holds a level with a source or leaves it unloaded; in the chip a neighbour hangs on it. The two halves of a
   converter, one that gives current and one that takes it, never match, and some ten nanoamperes of difference into a level with a resistance of megaohms are tens of millivolts, which the amplifier on the same level then lacks. Neither bench
   can show it.
5. Say on the sheet under `assumed` what is a model and with which values: "Divider stages 3 to 7 are event models with 190 ps, 2.8 fF at each clock input and no supply current."
