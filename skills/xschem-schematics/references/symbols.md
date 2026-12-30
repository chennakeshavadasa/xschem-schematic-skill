# Block symbols

The symbol of a cell of your own is a small picture of the circuit inside, so that a sheet with ten blocks still reads like a circuit. An empty box with pins says nothing.
A word in it ("DAC", "logic") says no more than the cell's name, and one short stroke neither: the check adds up all strokes inside the outline and wants 0.3 of its diagonal. Draw what the block does to its input: a staircase for a converter, a
hysteresis loop for a Schmitt trigger, a switch with its contacts for a multiplexer, two edges a little apart for a delay, a pair of transistors for an amplifier's stage.

## The call

```python
from xsch import symbol, strokes as Y


def amplifier():
    pins = [("inp", -70, -30, "in"), ("inn", -70, 30, "in"), ("out", 70, 0, "out", "beside"),
            ("ib", -30, -70, "inout", "beside"), ("VDD", 0, -70, "inout", "beside"), ("VSS", 0, 70, "inout", "beside")]
    return symbol(pins, box=(-50, -50, 50, 50), frame=False, what="amplifier", names=(40, -56), picture=[
        Y.amplifier(0, 0, 100, 120),                                        # a triangle is its own outline: no box
        Y.line(-30, -50, -30, -48), Y.line(0, -50, 0, -30), Y.line(0, 50, 0, 30)])      # the leads go on to the edge of the triangle


SYMBOLS = {"cells/ota.sym": amplifier}
```

`symbol(pins, box, picture=(), what="", names=None, frame=True, bench=False, more="")` gives the text of the file; `SYMBOLS` names the file, and `draw` writes it.

- `pins`: `(name, x, y, direction, ...)`, in the order in which the netlist shall have them; on the grid of 10, outside the box, straight beside one of its edges; `"in"`, `"out"` or `"inout"`, the same as in the sheet.
- `box`: `(x1, y1, x2, y2)`; the leads end at it. `frame=False` leaves the box itself out when the picture has an outline of its own.
- `what`: a few words. With "amplifier", "comparator", "OTA" or "op-amp" in it the check wants plus and minus at the inputs.
- `names`: where the names of the instance and of the cell stand; by default above the box.
- `bench=True`: a symbol without a sheet whose text stands in the code of a bench, for example a model of the outside world.

Inputs at the left, outputs at the right, supply on top, ground at the bottom. Pins 40 or more apart at the sides, so that wires and names have room.

## Signs come from the names

| Name of an input | Sign that `symbol()` draws |
|---|---|
| a pair: `inp` and `inn`, `in_p` and `in_n`, `vplus` and `vminus` | plus and minus |
| `clk`, `clock`, `ck`, `phi_clk`, `clk_in`, `cp` | the triangle of a clock |
| ends in `_n`, `_b`, `_bar`, `_l`; `nrst`, `rstn`, `enb` and the like | the ring of an input that acts when low |
| `clkb`, `clk_n` | triangle, and the ring where the name ends in `_n` or `_b` |

More words after the direction change this: `"ring"`, `"clock"`, `"plus"`, `"minus"` ask for a sign that the name does not promise, `"plain"` for none. `"beside"` writes the name outside the box beside the lead; `"line"` lets the picture go on
straight from the lead and writes the name along that line.

## Strokes

All sizes are in units of the drawing; `k` makes a stroke larger or smaller.

| Stroke | What it draws |
|---|---|
| `Y.mos(x, y, p=False, k=1.0, left=False, arrow=True)` | a small transistor with thick gate and channel and a filled arrow: gate at (x - 20k, y), drain and source at (x + 20k, y - 30k) and (x + 20k, y + 30k); `p=True`: PMOS, the source on top; `left=True`: turned round |
| `Y.inverter(x, y, k=1.0)`, `Y.buffer(x, y, k=1.0)` | a triangle with and without a ring: from x - 14k to x + 18k, or to x + 12k |
| `Y.nand(x, y, k=1.0)` | inputs at (x - 14k, y - 6k) and (x - 14k, y + 6k), output at (x + 19k, y) |
| `Y.amplifier(x, y, w=60, h=70)` | a triangle with its tip to the right |
| `Y.flipflop(x, y, w=44, h=40)` | a small flip-flop: d upper left, clock lower left, q upper right |
| `Y.clock(x, y, r=7)` | the triangle of a clock at the left edge x |
| `Y.wave(x, y, w, h, levels)` | a digital signal: `"0110"`, one letter for a step |
| `Y.line(x1, y1, x2, y2)`, `Y.path(*pts)` | a line; lines from point to point |
| `Y.rect(x1, y1, x2, y2, dash=0)`, `Y.shape(pts, fill=False)` | a box; any closed or open shape |
| `Y.bar(x, y1, y2, w=2.6)` | a thick upright stroke |
| `Y.plus(x, y, r=5)`, `Y.minus(x, y, r=5)`, `Y.ring(x, y, r=3)`, `Y.dot(x, y, r=2.2)` | signs; the dot where three lines meet |
| `Y.label(t, x, y, size=0.2, align="l")` | a short text |

## Two more pictures

A ring of gates, and an inverter of small transistors. The feedback line runs around the gates; nothing has a step in it.

```python
from xsch import symbol, strokes as Y


def ring():
    pins = [("en", -80, -10, "in", "line"), ("out", 80, 0, "out", "beside"), ("VDD", 0, -60, "inout", "beside"), ("VSS", 0, 60, "inout", "beside")]
    return symbol(pins, box=(-60, -40, 60, 40), what="ring oscillator", picture=[
        Y.nand(-20, 0, 1.3), Y.inverter(17, 0, 0.7), Y.inverter(40, 0, 0.5),
        Y.line(-60, -10, -38, -10), Y.line(5, 0, 7, 0), Y.line(30, 0, 33, 0), Y.line(49, 0, 60, 0), Y.dot(54, 0),
        Y.path((54, 0), (54, 26), (-50, 26), (-50, 10), (-38, 10))])


def inverter():
    pins = [("a", -60, 0, "in", "beside"), ("y", 60, 0, "out", "beside"), ("VDD", 0, -60, "inout", "beside"), ("VSS", 0, 60, "inout", "beside")]
    return symbol(pins, box=(-40, -40, 40, 40), what="inverter", names=(48, 24), picture=[
        Y.mos(-12, -18, p=True, k=0.6), Y.mos(-12, 18, k=0.6), Y.line(0, -40, 0, -36), Y.line(0, 40, 0, 36),
        Y.line(40, 0, 0, 0), Y.line(-40, 0, -24, 0), Y.line(-24, -18, -24, 18)])


SYMBOLS = {"cells/ring.sym": ring, "cells/inverter.sym": inverter}
```

Show the idea, not every transistor: for a comparator its pair and its latch, for a charge pump two switches and two sources, for a divider a row of flip-flops. Up to about ten strokes can be read at the size of a symbol.

## What the check looks at

- `empty-symbol`: besides the box, the leads and the signs there has to be at least one stroke.
- `lead`: a level or upright line leads from every pin and touches the picture or its box. `pin-name`: every pin shows its name.
- `sign-missing`: plus, minus, triangle and ring where the name or `what` asks for them.
- `step`: a line that goes on in its first direction after a short piece across it looks like a snake. Put both ends on one height, or let two elements touch.
- `text-over-text`, `text-over-line`: names on each other or on a stroke.
- `symbol-ports`, `no-sheet`: names and directions as on the sheet of the cell, and the sheet is there.

Whether the picture is the right one, and whether it is beautiful, only the eye can say: look at the sheet that uses it, `xsch.py picture tb_<cell>`.
