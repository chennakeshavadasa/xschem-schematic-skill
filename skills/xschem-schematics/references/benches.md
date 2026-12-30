# Benches and simulation

A bench is a sheet in the folder `tb/`: the cell as a block, its sources, and a code block with the models and the commands. The window and the command line run the same text: `Simulate` in the window gives the nominal condition,
`xsch.py simulate <cell>` all of them.

## The code of a bench

```spice
.lib cornerMOSlv.lib mos_tt
.param vdd=1.2
.temp 27
.control
save all
tran 1p 2n
let half = v(vdd)[0]/2
meas tran fall trig v(a) val=$&half rise=1 targ v(y) val=$&half fall=1
write tb_inv.raw v(a) v(y)
plot v(a) v(y)
.endc
```

- The lines of the models come from `s.kit.lines(("mos",))`: only so the corner can be changed. Groups: those of the adapter, for IHP `mos`, `mos_hv`, `res`, `cap`.
- **Every line `name = number` that ngspice prints is a value**: from `meas`, or from `print name`. One `print` line is all or nothing: when one of its names does not exist, none of them is printed. A `meas` that fails prints none, and the value is then a fault ("fails"), never a zero.
- A condition other than corner and temperature is a parameter: one `.param` with a plain number. It has to stand there exactly once (`.param vdd=1.2`), what follows from it in formulas (`.param vcm='0.55*vdd'`).
- A level that follows the supply is worked out from the simulated voltage: `let half = v(vdd)[0]/2`, then `val=$&half`.
- A net of a bus needs quotation marks in `print`, `let` and `write`: `"t[2]"` ([buses.md](buses.md)).
- `write` with the curves stands last. `plot` is for the window; the command line leaves it out.
- The nominal condition is what the text of the bench says: the first corner of the kit, `.temp`, `.param`.

## Settled measurement

- Measure after the start is over: skip the first periods, or wait several time constants. Then show that it is over: measure the same quantity twice, early and late, and compare.
- Take a period over many cycles, `(time of the 25th edge - time of the 5th) / 20`, not one of them.
- Start the way the chip starts: supply ramp, reset, enable. A start value set by hand (`.ic`, `uic`) hides a circuit that never starts; say so in the notes if you need it.
- The step of `tran` limits what an edge can show: at least ten points on the fastest edge that counts. Halve the step once and look whether the result moves.
- An operating point can have more than one solution (bias circuits, latches): try both starts.
- A frequency response needs the closed-loop working point: a very large inductor closes the loop for direct voltage and a very large capacitor holds the input for the signal, as in `examples/ota5t`.

## Conditions and limits: `sim/<cell>.json`

```json
{
  "bench": "tb_inv",
  "conditions": {"corner": ["tt", "ss", "ff", "sf", "fs"], "vdd": [1.08, 1.2, 1.32], "temp": [-40, 27, 125]},
  "measures": {
    "fall": {"what": "Delay, output falls", "unit": "ps", "scale": 1e12, "max": 60},
    "rise": {"what": "Delay, output rises", "unit": "ps", "scale": 1e12, "max": 60}
  },
  "devices": "x1"
}
```

| Key | What it is |
|---|---|
| `bench` | the name of the bench; default `tb_<cell>` |
| `conditions` | lists of values; every combination is run. Default: all corners and temperatures of the kit. Every other name is a parameter of the bench |
| `units` | units of the conditions; default `C` for `temp`, `V` for names that begin with v |
| `measures` | `{name: {...}}`, in the order of the table: `what` (a few words) and `unit`; `name` if ngspice calls it otherwise; `scale` (the printed value times this); `min`, `max`; `format`, for example `"{:.2f}"` |
| `devices` | the instance of the cell in the bench (`"x1"`): then the working point of every transistor is recorded. A measure with `"from": "saturation"` is the smallest VDS - VDSsat of all of them; `"of": "x0.*"` (a pattern or a list) takes it from some: a cell that is switched off has no saturation |
| `waves` | `{"vectors": ["gain", "phase"], "worst": ["gbw"]}`: curves to keep from the raw file, at the nominal condition and where these quantities are worst; `"between": [1.9e-9, 3.1e-9]` keeps only this part of the axis |
| `mismatch` | `{"runs": 100, "measures": {...}}`: random chips at the nominal condition; the value that is compared with the limit is the size of the mean plus three sigma |
| `timeout` | seconds for one run; default 300 |
| `note` | a sentence for the head of the table |

`xsch.py simulate inv --jobs 2` runs two at a time (default: number of cores minus one). A run is kept in `simulations/cache` and not repeated while its text, the models' size and the version of ngspice are the same; `--fresh` runs all again.
The answer has one line for each quantity; exit code 1 when a limit is missed.

Choose the conditions by what the cell has to stand: all corners, the lowest and the highest supply, the lowest and the highest temperature, always together. The worst value is rarely where one expects it: gain at ff and hot, speed at
ss, hot and low supply in the example. Mismatch comes on top; it is no corner.

## The window test

`xsch.py window tb_inv` does what a person does: it opens the sheet in the real window of xschem, presses Netlist and Simulate, waits for a new raw file, and takes a photograph (`pictures/tb_inv_window.png`). It is passed when the netlist and
the raw file were written by these two buttons. `--clean` keeps only HOME, PATH and PDK_ROOT: the proof that the project finds everything by itself. Look at the photograph too: symbols, texts, and the plot in ngspice's window.

When it fails, see [xschem-facts.md](xschem-facts.md). The usual reasons: no `write` in the code block, ngspice not on the PATH, no `.spiceinit` in `simulations/` (`xsch.py init .` writes it).
