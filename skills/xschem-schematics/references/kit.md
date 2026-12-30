# The drawing kit

A drawing program is a file `programs/<name>.py`. It describes sheets and symbols; the command `draw` writes them, lets xschem make the netlists, and draws the sheets again with the results that fit. The same can be written as a
description, `programs/<name>.json`: see [the end of this page](#the-same-as-a-description-in-json).

## Places

- The unit is that of xschem, the grid is 10. x runs to the right, **y runs down**. Pins and the ends of wires stand on the grid.
- A device is placed by its middle. A transistor at (x, y) has its gate at (x - 20, y), drain and source at (x + 20, y - 30) and (x + 20, y + 30): the drain on top for NMOS, the source on top for PMOS. `flip=1` turns the gate to the right.
- Never type the place of a pin: `m1.D` is a point `(x, y)`, `m1.D[0]` its x. `xsch.py symbol nmos` shows the pins of a symbol.
- Beside a transistor stand up to four lines of text, about 110 wide. Leave 160 between two columns of transistors and 130 to 150 between two rows.

## A whole program

This is `programs/inv.py` of a new project (`xsch.py init`); its conditions are in [benches.md](benches.md).

```python
"""An inverter, its symbol and its bench."""
from xsch import Sheet, symbol, strokes as Y


def cell():
    s = Sheet("inv", "cells")
    p = s.dev("pmos", "M2", 280, 180, w=2, l=0.13, m=2)
    n = s.dev("nmos", "M1", 280, 320, w=1, l=0.13, m=2)
    s.rail("VDD", 100, 120, p.S)                  # pin at x = 120, a level wire at y = 100, a branch to the source
    s.rail("VSS", 400, 120, n.S)
    s.wire(p.D, n.D)                              # from pin to pin
    s.wire((n.D[0], 250), (420, 250))
    s.port("out", "y", 420, 250)
    s.wire(p.G, (220, 180), (220, 320), n.G)
    s.wire((120, 250), (220, 250))
    s.port("in", "a", 120, 250)
    y = s.results(560, 40, 860)                   # the recorded values; before the first simulation the command that has to run
    s.pvt(560, y + 16, 860, "Every condition")
    s.notes(
        does="Turns the signal round: y is high when a is low.",
        spec="- Drives 20 fF with a delay of at most 60 ps in every condition.\n- M2 twice as wide as M1: holes are slower than electrons.",
        review=dict(first="The delay at the lowest supply.", assumed="20 fF stand for the wires and the next gate."),
        layout=dict(placement="M2 above M1, one gate line", supplies="n-well of M2 at VDD, substrate at VSS"))
    s.title("Inverter", "example", "28 Dec 2026")
    return s


def sym():
    pins = [("a", -60, 0, "in", "beside"), ("y", 60, 0, "out", "beside"), ("VDD", 0, -60, "inout", "beside"), ("VSS", 0, 60, "inout", "beside")]
    return symbol(pins, box=(-40, -40, 40, 40), what="inverter", picture=[
        Y.mos(-12, -18, p=True, k=0.6), Y.mos(-12, 18, k=0.6), Y.line(0, -40, 0, -36), Y.line(0, 40, 0, 36), Y.line(40, 0, 0, 0), Y.line(-40, 0, -24, 0), Y.line(-24, -18, -24, 18)])


def bench():
    s = Sheet("tb_inv", "tb")                     # a sheet in the folder tb is a bench
    s.source("V1", 120, 160, "'vdd'")
    s.supply("VDD", (120, 160))
    s.source("V2", 260, 280, "pulse(0 'vdd' 0.2n 20p 20p 1n 2n)")
    x = s.dev("cells/inv.sym", "x1", 440, 280)    # a cell of one's own, by its file
    s.wire((260, 280), x.a)
    s.net("a", 310, 280)
    s.supply("VDD", x.VDD)
    s.ground("0", x.VSS)
    c = s.dev("c", "C1", 560, 310, value="20f")
    s.wire(x.y, c.P)
    s.net("y", 520, 280)
    s.ground("0", c.M)
    y = s.results(700, 40, 860)
    s.code(700, y + 20, [("MODELS", 0, s.kit.lines(("mos",))), ("BENCH", 260, """.param vdd=1.2
.temp 27
.control
save all
tran 1p 2n
let half = v(vdd)[0]/2
meas tran fall trig v(a) val=$&half rise=1 targ v(y) val=$&half fall=1
meas tran rise trig v(a) val=$&half fall=1 targ v(y) val=$&half rise=1
write tb_inv.raw v(a) v(y)
plot v(a) v(y)
.endc""")])
    s.notes(
        does="One pulse at the input; measures the delay from the input to the output at half of the supply.",
        spec="- Input edges of 20 ps.\n- 20 fF at the output.",
        review=dict(first="Only one input edge is tried."), spec_title="Where the values come from")
    s.title("Bench of the inverter", "example", "28 Dec 2026")
    return s


SHEETS = {"cells/inv": cell, "tb/tb_inv": bench}
SYMBOLS = {"cells/inv.sym": sym}
```

A program has up to five tables:

| Table | What stands in it |
|---|---|
| `SHEETS` | `{"cells/inv": function that gives a Sheet}`; the name in `Sheet(name, folder)` is the same |
| `SYMBOLS` | `{"cells/inv.sym": function that gives the text of the file}` ([symbols.md](symbols.md)) |
| `REFERENCE` | `{"inv": "reference/inv.spice"}`: the drawn circuit has to be the one of this netlist |
| `DEVIATE` | `{"inv": [("xm1", "w", 1e-6, 2e-6)]}`: a difference that is wanted: device, parameter, drawn value, value of the reference |
| `ACCEPT` | `[(rule, pattern, reason)]`: a rule that is broken on purpose ([drawing.md](drawing.md)) |

A `.py` file in `programs/` without `SHEETS` and `SYMBOLS` is a helper that other programs import. The order of the pins in the netlist is the order in the symbol.

## The circuit

| Call | What it does |
|---|---|
| `s.dev(kind, name, x, y, rot=0, flip=0, body=None, w=None, l=None, ng=1, m=1, **a)` | a device of the kit, an ideal element, or a cell of your own by its file (`"cells/inv.sym"`). `w` and `l` in um: `w` is the width of one unit with all its `ng` fingers, `m` the number of equal units. The body of a transistor is wired to its source, or goes to the net that `body` names. Further values become attributes of the symbol. A name with a range, `"X3[3:0]"`, is an array ([buses.md](buses.md)). `xsch.py kinds` lists the kinds |
| `s.gate(kind, name, x, y, vdd, vss, flip=0, size=1)` | a gate of the kit's library: `s.gate("nand2", "x3", 400, 200, "VDD", "VSS")` |
| `s.put(ref, name, x, y, rot=0, flip=0, pins=None, **a)` | any symbol file, with its own texts |
| `s.source(name, x, y, value, flip=1, kind="v")` | a source of a bench: its upper end at (x, y), its lower end on ground |
| `s.wire(*pts, bus=False)` | one wire through these points; pins are points. Two neighbours that share neither x nor y are joined with one turn: first along x, then along y. `bus`: a thick wire, for a net of several bits |
| `s.cross(a, b, c, d)` | the two connections of a latch as slanted wires that cross, from a to b and from c to d. Only for two devices of which each drives the other; the check looks into the circuit for them. Between two transistors that face each other: `s.cross((m1.D[0], 220), (m2.G[0], 300), (m2.D[0], 220), (m1.G[0], 300))` |
| `s.latch(up, down, left, right, high, low)` | the same for two gates, one above the other, that hold a bit: `up` and `down` are (output, input) of the upper and of the lower one, `s.latch((x1.Y, x1.B), (x2.Y, x2.A), 200, 400, 340, 400)`; the lines run at x = left and right and cross between the two heights |
| `s.tap(bit, x, y, rot=0, flip=0)` | one bit of a bus: a short slanted line at (x, y) on the bus; the wire of the bit begins at its pin: `i = s.tap(2, 300, 460); s.wire(i.tap, m1.G)` ([buses.md](buses.md)) |
| `s.port(kind, net, x, y, below=False, flip=None)` | a pin of the cell: `"in"`, `"out"` or `"io"`. `below`: an input whose wire comes from below. `flip=1`: an input at the right side |
| `s.rail(net, y, x, *pins, kind="io")` | a supply or a ground: its pin at (x, y), a level wire, and an upright wire to each of the given pins |
| `s.net(name, x, y, up=False, flip=1)` | the name of a wire, written above it from x on; `up` beside an upright wire |
| `s.to(name, at, flip=1)` | the end of a wire that goes on elsewhere under this name: for supplies and settings |
| `s.supply(net, at)`, `s.ground(net, at, flip=0)` | the signs of a supply and of a ground at a pin |
| `s.open(at, flip=1)` | an output that stays open on purpose |
| `s.code(x, y, blocks, title="THE CODE OF THE BENCH")` | the text of a bench in blocks `(name, distance from the left one, text or list of lines)` |

`s.kit.lines(("mos", "res"))` gives the lines that load the models of these groups at the nominal corner. A return value of `dev`, `gate`, `put` and `source` is the placed device with its pins; the pin `code[2:0]` of a symbol is `x1.code`.
`names("X3[3:0]")` (from `xsch`) gives the single names of an array or a bus.

## Numbers from the results

They are only there while the results belong to the circuit ([results.md](results.md)): `s.record` is then the whole record, else `None`. So a program has to work without them.

| Call | What it does |
|---|---|
| `s.op(device, what=None)` | the recorded working point of a transistor: `s.op(m1, "id")`, also gm, gds, vth, vdsat, vgs, vds, gmid; without `what` all of them; `None` without results. A transistor inside a block by its path: `s.op("x3[3].xm1", "id")` |
| `s.gmid(*insts)` | the gm/ID beside each of these transistors |
| `s.current(at, value, side="l", size=0.24)` | the current of a branch **at the node** where it meets its supply or ground; side `"l"`, `"r"`, `"a"` above or `"b"` below; nothing is written for `None` |
| `s.beside(inst, *lines, layer=OP, size=0.23)` | more lines under the size of a transistor |
| `s.results(x, y, w, size=0.25)` | the table of the quantities: nominal, worst, limit, where |
| `s.pvt(x, y, w, title, keys=None, columns="temp", size=0.23)` | the table over all conditions; `keys` picks the quantities, `columns` the condition whose values stand side by side |
| `s.conditions(x, y, w, title, heads, rows, groups, size=0.23)` | the same table from values of your own |

## Boxes and texts

| Call | What it does |
|---|---|
| `s.notes(does, spec, review, layout=None, x=20, y=None, w=None, spec_title="Specification and reasons")` | the boxes below the circuit; a heading that you leave out says "none" ([review-and-layout.md](review-and-layout.md)). A bench has no layout notes |
| `s.title(what, state, date, x=20, y=None, w=None, condition=None, files=None, run=None)` | the lowest row: name, authors, state, date, condition, files, how to run it, the meaning of the colours |
| `s.boxes(items, x=20, y=None, w=None, gap=14, size=0.27)` | boxes of your own: `(title, text, layer)` |
| `s.table(x, y, widths, rows, size=0.27, head=SPEC)` | a table of texts; a cell may be `(text, layer)` or `(text, layer, bold)` |
| `s.text(x, y, t, size=0.3, layer=TEXT, bold=False, align="l", italic=False, tag="")` | a text; returns the y of the line below it |
| `s.match(text, *frames)` | devices that must match, for example `s.match("input pair", "M1 M2")`: a dashed frame round them with a letter and a colour of its own for each group. A frame is the names of its devices, also `"XR*"`; a group in several places has several frames. The frames are drawn last, and the text finds its own place |
| `s.mark(x, y, t, dx=0, dy=-14, align="l")` | a note for the layout with a small arrow to (x, y) |
| `s.line(x1, y1, x2, y2, layer=DEV, dash=0)`, `s.rect(x1, y1, x2, y2, layer=DEV, fill=False, dash=0, tag="")`, `s.poly(pts, layer=DEV, fill=False, dash=0, tag="")`, `s.curve(q, layer, dash=0)`, `s.dot(x, y, layer, r=2.4)` | plain drawing; `curve` draws a line through places of the sheet as thick as in a plot |
| `s.low()`, `s.right()`, `s.reach(x, w=0)` | the lower edge and the right edge of what is drawn so far; the width from x to the right edge of the tables and boxes |

The calls that draw a box, a table or a plot return its lower edge, so the next one is placed below: `y = s.results(...); s.pvt(x, y + 16, ...)`. What finds no room is reported by `draw` and by the check (`no-room`).

## Plots

For waveforms, sweeps over a continuous axis and distributions; values over corners belong into `s.pvt()`.

| Call | What it does |
|---|---|
| `s.plot(x, y, w, h, title, series, xlab, ylab, xr, yr, xt, yt, limits=(), xfmt="{:g}", yfmt="{:g}", size=0.22, xlog=False, notes=())` | curves: `series` is a list of `dict(x=[...], y=[...], layer=S1, name="nominal", at=(place of the name), dash=0)`; `xr`, `yr` ranges; `xt`, `yt` ticks; `limits`: `(value, text, "above" or "below")`; `notes`: what a reader should see, measured on the curves (below) |
| `s.histogram(x, y, w, h, title, values, xlab, xr, xt, bins=20, limits=(), layer=S2, size=0.22, xfmt="{:g}")` | how often a value comes out of the random chips |
| `s.stack(x, y, w, h, title, t, rows, tr, marks=(), size=0.22, note="", unit="ns", notes=())` | signals above each other on one time axis: `rows` are `(name, values, highest value, layer)`; `marks`: events `(time, text)`, written above an upright line; without numbers among them the axis has round times |
| `s.data()` | the curves of the plots as the viewer in the window reads them; `draw` writes them to `waves/<sheet>.txt` |

Every plot has a grid (a dotted line at each number, fine lines between them), and every curve carries its highest, its lowest and its last value beside a dot where there is room (`values=False` in the dict of a curve leaves them out).

**Notes say what to look at.** `from xsch import plots as PL`; a note names what is to be measured, never its value: the program takes it from the recorded curve and draws the arrow or the dot.

| Note | What it shows |
|---|---|
| `PL.peak("out")`, `PL.low("out")` | the highest or the lowest value and where it is |
| `PL.wide("out")` | the width of a pulse at half of its height |
| `PL.delay("clk", "out", "{} to the decision", up2=False)` | the time from an edge to an edge, as a dimension arrow; `up`, `up2`: rising or falling; `n`, `n2`: which edge; `level`, `level2`: heights other than half; a number in place of the first name: from this time on |
| `PL.passes("gain", 0, "{x}: gain 1")` | where a curve passes a height |
| `PL.value("out", 2.5)`, `PL.gap("vdd", "out", 2.5)` | the value of a curve at a place, the distance of two curves there |
| `PL.at(50, "clock off")`, `PL.band(-20, 20, "allowed")` | an event, the edges of what is allowed |

`{}` in the text is the measured value with its unit, `{x}` its place. With `same=` a note gets the recorded value of the same quantity: when plot and table differ by more than 3 %, the note is a fault (`no-room` says which), because one
of the two then measures something else than it says.

The curves come from `s.record["waves"]["nominal"]`: the axis (`"time"` or `"frequency"`) and the vectors that `sim/<cell>.json` asks for.

`from xsch.layers import ...` gives the colours by their use: `WIRE`, `TEXT`, `DEV`, `SIZE`, `OP` (voltages, gm/ID), `CUR` (currents), `DOES`, `SPEC`, `REV`, `LAY` (the boxes), `GREY`, `GRID`, `GOOD`, `BAD`, and `S1` to `S4` for curves.

## The same as a description in JSON

For whoever cannot write or may not run a program. A call is a list: the name of a method, its values in order, and at the end its named values. The sheet of the inverter:

```json
{
 "sheets": {
  "cells/inv": [
   ["dev", "pmos", "M2", 280, 180, {"w": 2, "l": 0.13, "m": 2}],
   ["dev", "nmos", "M1", 280, 320, {"w": 1, "l": 0.13, "m": 2}],
   ["rail", "VDD", 100, 120, "$M2.S"],
   ["rail", "VSS", 400, 120, "$M1.S"],
   ["wire", "$M2.D", "$M1.D"],
   ["wire", ["$M1.D.x", 250], [420, 250]],
   ["port", "out", "y", 420, 250],
   ["wire", "$M2.G", [220, 180], [220, 320], "$M1.G"],
   ["wire", [120, 250], [220, 250]],
   ["port", "in", "a", 120, 250],
   ["results", 560, 40, 860, {"as": "low"}],
   ["pvt", 560, "$low+16", 860, "Every condition"],
   ["notes", "Turns the signal round: y is high when a is low.",
    ["- Drives 20 fF with a delay of at most 60 ps in every condition.", "- M2 twice as wide as M1: holes are slower than electrons."],
    {"first": "The delay at the lowest supply.", "assumed": "20 fF stand for the wires and the next gate."},
    {"placement": "M2 above M1, one gate line", "supplies": "n-well of M2 at VDD, substrate at VSS"}],
   ["title", "Inverter", "example", "28 Dec 2026"]
  ]
 },
 "symbols": {
  "cells/inv.sym": {
   "pins": [["a", -60, 0, "in", "beside"], ["y", 60, 0, "out", "beside"], ["VDD", 0, -60, "inout", "beside"], ["VSS", 0, 60, "inout", "beside"]],
   "box": [-40, -40, 40, 40],
   "what": "inverter",
   "picture": [["mos", -12, -18, {"p": true, "k": 0.6}], ["mos", -12, 18, {"k": 0.6}], ["line", 0, -40, 0, -36], ["line", 0, 40, 0, 36], ["line", 40, 0, 0, 0], ["line", -40, 0, -24, 0], ["line", -24, -18, -24, 18]]
  }
 }
}
```

| Text | What it stands for |
|---|---|
| `"$M1.D"`, `"$M1.D.x"`, `"$M1.D.y"` | the place of a pin, its x, its y |
| `"$M1.D.x+40"`, `"$low+16"` | the same with a number added or taken away |
| `{"as": "low"}` | among the named values: keeps what the call returns under this name |
| `"$X3[3:0].on_n"`, `"$x1.code"` | a pin of an array; a pin `code[2:0]` without its range |
| `"$M1:id"`, `"$M3:id+M4:id"`, `"$x3[3].xm1:id"` | a recorded value, a sum of recorded values, one inside a block: `["current", ["$M3.S.x", 100], "$M3:id", "a"]` |
| `{"models": ["mos", "res"]}` | the lines that load the models, in a block of `code` |

A list of texts where one text is wanted stands for its lines. The tables `reference`, `accept` and `deviate` have the same meaning as in Python. Not available here: `plot`, `histogram`, `stack` and `conditions`, which need values that a
program works out. Nothing in the file is run as a program, but the code of a bench goes to ngspice, which has a command for the shell.

## The settings of a project

`xsch.json` lies in the project's folder; only what differs from the default has to stand there.

| Setting | Default | What it is |
|---|---|---|
| `pdk` | `"ihp-sg13g2"` | the process |
| `authors` | `"<your name>"` | stands in the title of every sheet; the check wants a real one |
| `programs`, `benches` | `"programs"`, `"tb"` | the folders of the drawing programs and of the benches |
| `supplies`, `grounds`, `bias` | names like `vdd*`, `vss*`, `vb*` | patterns of the names of nets; these nets may be joined by their name |
| `finger_um`, `length_um` | `null`: the kit's own | widest finger and longest channel of a transistor |
| `zone` | `"UTC"` | time zone of the history of the sheets, for example `"Europe/Berlin"` |
| `digits` | `2` | significant digits that a width or a length may have: 4.00759 um is refused, 4 um is not |
| `fingers` | `2` | fingers in one unit |
| `cap_um` | `10` | longest side of one capacitor |
| `res_um` | `20` | longest single resistor |
| `models` | `[]`: all | patterns of the models that may be used |
| `empty` | `0.07` | largest empty rectangle, as a share of the sheet |
| `devices` | `25` | most devices on one sheet |
