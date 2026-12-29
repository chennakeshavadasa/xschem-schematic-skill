# Buses and arrays

A row of equal parts is one symbol with a range in its name, `X3[3:0]`, and the nets that differ from part to part are one bus, `t[3:0]`. [`examples/dac3`](../../../examples/dac3) of the repository is a whole cell of this kind: eight equal
cells as four symbols, a pin `code[2:0]`, a row of three inverters, and a bench that counts through all codes.

Everything here was read from netlists that xschem 3.4.7 wrote, and `tests/test_facts.py` looks at it again.

## What xschem makes of a range

```spice
* the part X1[3:0] with the net t[3:0] at its first pin, y at its second, VSS at its third
X1[3] t[3] y VSS unit
X1[2] t[2] y VSS unit
X1[1] t[1] y VSS unit
X1[0] t[0] y VSS unit
```

- **The written order counts, not the number.** The first name of the bus goes to the first member of the array: `X1[0:3]` with `t[3:0]` puts `t[3]` at `X1[0]`.
- **A net without a range goes to every member.** That is how the gate line, the supplies and a common output are joined.
- A pin of a symbol may be a bus. `code[2:0]` stands in the `.subckt` line as `code[2] code[1] code[0]`. A net of three bits at this pin goes bit by bit; at an array of two such symbols a net of six bits is divided, the first three to
  the first member, and a net of three bits goes to both.
- Transistors, resistors, capacitors and library gates are arrays in the same way: `M1[3:0]`, `X5[2:0]`.

| Name | Stands for |
|---|---|
| `a[3:0]`, `a[0:3]` | a[3] a[2] a[1] a[0]; the other way round |
| `a[6:0:2]` | every second: a[6] a[4] a[2] a[0] |
| `a[0:1:4:3]` | three times, each time 4 further: a[0] a[1] a[4] a[5] a[8] a[9] |
| `a[3:0,7]` | a[3] a[2] a[1] a[0] a[7] |
| `a[3..0]` | without brackets: a3 a2 a1 a0 |
| `a[1:0]_n` | a[1]_n a[0]_n |
| `VSS,r[3:1]` | names in a row: the lower ends of a chain of four resistors whose upper ends are `r[3:0]` |
| `2*a[1:0]`, `a[1:0]*2` | a[1] a[0] a[1] a[0]; a[1] a[1] a[0] a[0] |

In a program `names("X3[3:0]")` (from `xsch`) gives the single names in this order.

## What goes wrong without a message

xschem writes the netlist and ends with exit code 0 in every one of these cases. The check finds them (`bus-width`, `two-outputs`, `undriven`, `lone-port`, `loose-name`).

- **A bus that is too narrow is used again from its start**; of one that is too wide the last bits stay without a part. An array of four on `t[1:0]` has its members 3 and 1 on one net.
- **A wire without a name takes the width of the smallest part on it.** Between an array of four and an array of eight it is a bus of four, so every net has three parts on it; between an array and a single part it is one net. Give every bus
  its name.
- Four outputs of an array on a net without a range are four outputs on one net.
- With `a[3..0]` the bits are called `a3 ... a0`. A wire named `a[3]` is then another net.

## One bit of a bus

A wire of its own with the name `t[2]` is the bit 2, wherever it is drawn. Where the bus is near, draw it: `s.tap(2, x, y)` puts xschem's own `bus_tap.sym` on the bus, a short slanted line with `[2]` beside it; the net at its other end is
the name of the bus with this number. The bus has to carry its name on a wire that is joined with it. For a bus `t[3..0]` the bit is a text without brackets: `s.tap("2", x, y)`.

```python
inv = s.gate("inv", "X5[2:0]", 250, 460, "VDD", "VSS")            # three inverters
s.port("in", "code[2:0]", 120, 460)
s.wire((120, 460), inv.A, bus=True)                               # thick: it is a bus
s.wire(inv.Y, (840, 460), bus=True)
s.net("n[2:0]", 330, 460)
t = s.tap(2, 420, 460)                                            # n[2] for the four cells of X3
s.wire(t.tap, (t.tap[0], 280), cell.on_n)
```

A pin with a range is found by its full name, `x1["code[2:0]"]`, and without the range, `x1.code`.

## An array or single parts?

- An array where the parts are the same drawing side by side, with the same nets except their bit: unit cells of a DAC, a register, switches, the inverters of a word.
- Groups where one bit drives several: `X3[3:0]` on `n[2]`, `X2[1:0]` on `n[1]`, `X1` on `n[0]`. The reader sees the weights.
- Single parts where the sizes differ, where the parts are joined in different ways, or where every one of them has a number of its own that a reviewer has to see.
- A transistor of equal units is no array: `m=4` is one device with one line. For the comparison of two netlists `m=4` and four devices are different.
- An array counts as one device for the limit of 25 devices on a sheet, and as one name in a frame: `s.match("unit cells", "X0 X1 X2* X3*")`.

## The bench

ngspice reads a bracket behind a name as a place in a list, so `v(t[2])` is the third value of a vector `t`. Quotation marks help:

| Works | Does not |
|---|---|
| `print "t[2]"`, `let a = "t[2]" - "t[1]"`, `v("t[2]")` | `print v(t[2])`, `let a = v(t[2])` |
| `write a.raw "t[2]"`, `wrdata a "t[2]"`, `plot "t[2]"` | `write a.raw v(t[2])`: no file at all |
| `meas tran a max v(t[2])`, `.ic v(t[2])=0`, `save v(t[2])`, a source with `v=v(t[2])*2` | |
| `show n.x1[3].xm1.nsg13_lv_nmos : ids gm` | `print @n.x1[3].xm1.nsg13_lv_nmos[ids]`, with or without quotation marks |
| `a1 [t2 t1] [d2 d1] adc` | `a1 [t[2] t[1]] ...`: ngspice stops |

- `simulate` reads the working point of a transistor inside an array with `show`. Its record has every member: `s.op("x3[3].xm1", "id")`.
- A current inside an array over the time needs a name without brackets. `set bus_replacement_char {__}` in the project's `xschemrc` lets xschem write `X1_3_` and `t_3_` everywhere; or name the array `Xa_[3..0]`, which gives `Xa_3`.
- In the raw file `write a.raw "t[2]"` is the vector `v("t[2]")`; the records and the sheet call it `v(t[2])`.
- The value of a source is the same for every member of an array, so each bit that has a course of its own needs its own source (the bench of the example).

A netlist from a layout often writes `t<2>`. `compare` and the reference netlist read it as `t[2]`.
