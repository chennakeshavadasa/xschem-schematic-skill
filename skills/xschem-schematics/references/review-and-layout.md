# Review notes and layout notes

`s.notes(does, spec, review, layout)` writes four boxes below the circuit. They stand on every sheet in the same order, with the same headings; what you leave out says "none", so that nobody has to guess whether it was forgotten. A bench
has the first three.

Write for somebody who sees the sheet for the first time and has two minutes. Short sentences, numbers with units, names as they stand in the drawing. Take numbers from the results (`s.op`, `s.record`), so that they change with the
circuit. No praise; the history of the work has a box of its own ([results.md](results.md#the-history-of-a-sheet)).

## What it does (`does`)

Two to five lines: the task of the cell, then its parts in the order of the signal, by the names of the devices. "M1 and M2 share the current of M5: what one gets more, the other gets less."

## Specification and reasons (`spec`)

One line for each limit that shaped the circuit, with the way from the limit to the size: "Unity-gain frequency at least 15 MHz with 1 pF: the pair needs gm = 2 pi x 15 MHz x 1 pF = 94 uS". On a bench this box says where the values of the
sources come from (`spec_title="Where the values come from"`).

## Review notes (`review`)

| Key | Heading | What belongs there | What does not |
|---|---|---|---|
| `first` | Look here first | the weakest point, with its number: the transistor with the least room, the limit with the least margin, the part you are least sure of | "everything is fine" |
| `assumed` | Assumed, not shown yet | what the numbers take for granted: load, ideal bias, no wires, a supply without ripple, a model in place of a block | what was simulated |
| `changed` | Changed since the last look | what a reviewer who knows the old sheet has to look at again, and why it was changed | a diary |
| `open` | Open | what is not decided or not measured, and what it waits for | wishes |

A limit that is missed stands under `first`, in the first sentence.

## Layout notes (`layout`)

They are the order of the designer to the person who draws the layout, and that person sees only what stands there. So they speak from both sides. The designer says what the circuit needs and why, with a number: what breaks it first,
and by how much. The layout says what is drawn: unit, pattern, metal, width, neighbour. "Keep it symmetrical" says neither. One line for each key:

| Key | Heading | Whose view | What to say |
|---|---|---|---|
| `needs` | What the circuit needs | designer | the one to three things that break this circuit, the heaviest first, each with its effect: "1 fF of difference between p and q is 0.6 mV of offset, 20 mV are allowed". What does not matter is worth a word too: it saves area and time |
| `matching` | Matching | layout | which devices must match and the pattern written out: unit, fingers, `A B B A`, dummies at the ends, same direction of the current, same distance to the edge of the well. `s.match("input pair", "M1 M2")` draws the dashed frame round them; every device named here stands in a frame. "none" if nothing has to match |
| `placement` | Placement | layout | what stands beside what, from which side the pins leave, what must stay away from switching parts and how far |
| `wiring` | Wiring | both | net by net where it counts: short, or of equal length, layer and neighbours as which other net; how much capacitance or resistance it may have beyond what is counted; `s.mark(x, y, "text")` points at a net |
| `counted` | Wire capacitance already counted | designer | what the schematic holds for wires, and where: "20 fF at y, as C1 of the bench". "none" if nothing is counted |
| `currents` | Currents and widths | both | the largest average and peak current of each supply and output line, and the metal width and number of vias that the process's rules ask for |
| `shielding` | Shielding | layout | nets that need a shield, between which layers, and to what it is tied; what may not run above resistors and capacitors |
| `supplies` | Supplies and wells | layout | which wells at which net, guard rings and their taps, separate supplies, decoupling |
| `size` | Size | layout | area of the devices, computed from their sizes, and an estimate of the whole marked as one; the proportion that fits its neighbours |
| `done` | Done when | designer | what the extracted layout has to fulfil: which bench runs again with it, which limits count, which two capacitances may differ by how much |

**Where the numbers for `needs` come from: simulate them.** Add 1 fF to a net, 100 Ohm to a line, 1 mV to the gate of one device of a pair in the bench, one at a time, and look at the values that have limits. An hour of runs tells
which three nets of a block deserve the care, and what the rest may cost. A sensitivity that is estimated is marked as an estimate.

The units on the sheet are already a layout decision: a transistor of 28 um as four units of 7 um can be placed around a common centre, a single wide one cannot. That is why the check wants equal small units.

## After the layout

Compare the extracted netlist with the drawn one (`xsch.py compare`), simulate the extracted one with the same bench, and move what was counted from `counted` and `assumed` to what is now known. This tool draws no layout and extracts
nothing.
