# Review notes and layout notes

`s.notes(does, spec, review, layout)` writes four boxes below the circuit. They stand on every sheet in the same order, with the same headings; what you leave out says "none", so that nobody has to guess whether it was forgotten. A bench
has the first three.

Write for somebody who sees the sheet for the first time and has two minutes. Short sentences, numbers with units, names as they stand in the drawing. Take numbers from the results (`s.op`, `s.record`), so that they change with the
circuit. No history of the work, no praise.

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

What the person who draws the layout cannot see in the schematic. One line for each key; say what, how close, and why.

| Key | Heading | What to say |
|---|---|---|
| `matching` | Matching | which devices must match and how: same unit, same direction, common centre or one row, dummies at the ends. `s.match("input pair", "M1 M2")` draws the dashed frame round them; every device named here stands in a frame. "none" if nothing has to match |
| `placement` | Placement | what stands beside what; what must stay away from switching parts |
| `wiring` | Wiring | nets that must be short, of equal length, wide enough for their current, or far from each other; `s.mark(x, y, "text")` points at them |
| `counted` | Wire capacitance already counted | what the schematic holds for wires, and where: "20 fF at y, as C1 of the bench". "none" if nothing is counted |
| `shielding` | Shielding | nets that need a shield, and to what it is tied |
| `supplies` | Supplies and wells | which wells at which net, guard rings, separate supplies, decoupling |
| `size` | Size | area of the devices, computed from their sizes, and an estimate of the whole marked as one |

The units on the sheet are already a layout decision: a transistor of 28 um as four units of 7 um can be placed around a common centre, a single wide one cannot. That is why the check wants equal small units.

## After the layout

Compare the extracted netlist with the drawn one (`xsch.py compare`), simulate the extracted one with the same bench, and move what was counted from `counted` and `assumed` to what is now known. This tool draws no layout and extracts
nothing.
