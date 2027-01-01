# A sheet that can be read

A reader should understand the circuit from the drawing alone, and find every number in the same place on every sheet. The first part of this page is for the eye; the second part is the table of all rules of `xsch.py check`.

## Where things stand

| Part | Place | Calls |
|---|---|---|
| circuit | top left; pins of the cell at x = 120, supply at y = 100 | `s.dev`, `s.wire`, `s.rail`, `s.port` |
| results and the table of all conditions | right of the circuit, 100 or more away from its last text; 800 to 960 wide | `s.results`, `s.pvt` |
| plots | below the circuit and below the tables | `s.plot`, `s.histogram` |
| code (bench only) | right, below the results | `s.code` |
| boxes: what it does, specification, review, layout | one row below all of this, as wide as the sheet | `s.notes` |
| title, files, how to run it, colours | the lowest row | `s.title` |

Draw in this order: `notes` and `title` go below whatever is there. When a part stays empty, move a table or a plot into it, or make the circuit's rows and columns wider; do not stretch the wires of one device.

## The circuit

- Supply on top, ground at the bottom, the signal from left to right. Current flows down the page: whatever carries the same current stands in one column.
- **A pair is a mirror image**: the left device as it is, the right one with `flip=1`, the common source in the middle, the tail below it. The load above it is mirrored the other way, so that its gates meet in the middle.
- **A current mirror stands on one gate line**, the device that sets the current beside those that copy it; the wire from its drain to the gate line is short and visible.
- Cascodes stand right above the device they protect. Gates of the same kind stand on the same height.
- Leave 160 to 200 between columns and 130 to 150 between rows, so that names, sizes and gm/ID have their place at the right of a transistor (at the left with `flip=1`).
- Wires: from pin to pin, with one turn if possible. A feedback wire runs around the circuit, above or below it. A crossing without a dot is no connection; where a branch leaves a wire, three ends meet at a dot. Never let four meet: move one branch by 20.
- Name the nets that somebody talks about (`tail`, `x`, `out1`) at the wire with `s.net`. A name in place of a wire is for supplies, bias lines and one long run on a sheet.
- One unit and `m` say how a device is laid out: a transistor of 28 um is 7 um with `m=4`, or 14 um with two fingers and `m=2`. A capacitor of 1 pF is many equal squares of at most 10 um a side, not one of 26 um. A long resistor is a row of equal ones.
- More than about 25 devices: make blocks with their own sheets and symbols.

### Like a figure in a textbook

This comes before every other rule of drawing: the reader follows the signal with one finger.

- Signal from left to right, supply on top, ground below, feedback above or below the forward path and never through it. One column for one stage.
- Two pins that belong together are joined by one short straight wire. Move the device before you bend the wire. A name in place of a wire only for lines that go everywhere (clock, bias, enable) or to another stage.
- Known groups in their known shape: a pair side by side with its tail below, a mirror with both gates on one line, a latch with its cross in the middle, an inverter with PMOS above NMOS, a gate of logic with its series devices in one column.
- The same holds for small cells of your own logic. They are opened as often as the big sheets.
- A program that draws tends to minimise crossings or area and ends with a maze. Let it place the groups along the signal first and give it a score for bends and wire length for each connection; look at every sheet above the limit.
- **A new drawing of a finished circuit has to be the same circuit.** Compare both netlists by program: devices, sizes, connections, order of the pins. A gate shorted by a nicer wire looks perfect.

## Numbers at the circuit

- W / L, fingers and units stand beside every transistor by themselves. `s.gmid(m1, m2)` adds the recorded gm/ID, `s.beside(m5, f"VDS {s.op(m5, 'vds') * 1e3:.0f} mV")` a line of your own, also from the results.
- `s.current((m5.S[0], 550), s.op(m5, "id"), "b")` writes the current of a branch at the node where it meets the ground. Once for a branch: at the ground if it ends there, else at the supply; never in the middle, never with an arrow.
- The current of the whole cell stands at its supply pin: `s.current((150, 100), i3 + i4, "a")`.
- Values over corners, temperatures and supplies stand in `s.pvt()`, with the exact numbers. No plot of them, no markers.

## Look at the picture

`xsch.py picture <name>` draws `pictures/<name>.png` the way the window shows it. Look at it before the check and after every change, in full size and in
parts (`--part 100 60 700 580 --out detail.png`, in the units of the sheet). The check does not see:

- whether the circuit is recognised at a glance, or a wire has to be followed twice;
- symmetry of a pair, a mirror that is torn apart, columns that are a little beside each other;
- a feedback path that is hidden, a device far from its neighbours for no reason;
- texts that say nothing, abbreviations that nobody explained, a limit without a reason;
- the picture inside a block symbol: does it show what is inside?

## Every rule of the check

`xsch.py check` prints one line for each fault; `-v` adds the repair. A sheet that a program draws keeps all rules. For any other `.sch` file (`xsch.py check path/to/file.sch`) the rules on the drawing, the devices and the symbols are looked at.

**Wires**

| Rule | Finds | Repair |
|---|---|---|
| `slanted-wire` | a wire is neither level nor upright, and is not one of the two crossed connections of a latch | draw it in level and upright pieces; s.wire() makes one turn by itself. s.cross() and s.latch() are for two devices of which each drives the other |
| `loose-end` | a wire ends on no pin and on no other wire | lead it to the pin, for example s.wire(m1.D, ...), or take the piece away |
| `four-meet` | four or more wires meet in one point | move one branch by 10 or 20 units, so that at most three meet at a dot |
| `wire-through-device` | a wire runs through a symbol | lead the wire round the symbol, or move the symbol |
| `wire-under-text` | a wire runs under a text | move the text or the wire |
| `named-net` | parts of a net are joined only by its name | draw the wire; a name in its place is for supplies, grounds, bias lines (setting 'bias' in xsch.json) and one long run on a sheet |
| `two-names` | one piece of wire has two names, so two nets are joined | take one of the names away, or separate the wires |
| `wire-over-wire` | two wires lie over each other: they are one net, and the window shows a single line | draw the line once, or move one of the two wires |
| `open-pin` | a pin of a device is joined with nothing | draw its wire; an output that stays open on purpose gets s.open() |
| `loose-name` | the name of a net lies on no wire and on no pin | put it exactly on the wire: one unit beside it, and the wire has another name without any message |
| `bus-width` | a net has not as many bits as the pins on it take: xschem uses its bits again from the start, or leaves the last ones out, without a message | make the two widths equal; one net for all members of an array has a name without a range |
| `lone-port` | a pin of the cell that nothing on its sheet uses | lead its wire to a device, or take the pin away; is its name the one of the net? |
| `two-outputs` | two outputs drive one net | is a wire laid over another one, or a name used twice? What is meant so (outputs that can switch off, currents that are added) goes into ACCEPT |
| `undriven` | nothing drives a net: only gates, inputs and capacitors hang on it | look at its name and at its wire: a gate line that lost its diode has no drain on it |
| `idle-net` | nothing uses a net of the cell: a single pin, or drains alone | look for the wire or the name that is missing: the gate line of a diode, the output; an output that stays open on purpose gets s.open() |
| `off-grid` | a symbol or the end of a wire is not on the grid of 10 | move it to multiples of 10: beside the grid a wire can miss a pin without showing it |
| `unnamed-pin` | a pin of the sheet or a net name is empty | give it a name (attribute lab) |

**Texts**

| Rule | Finds | Repair |
|---|---|---|
| `text-over-text` | two texts lie over each other or touch | move one of them; s.beside() and s.gmid() put lines under each other |
| `text-over-line` | a text lies on a line of a symbol, a frame or a curve, or touches it | move the text, or make the frame larger |
| `no-room` | the drawing kit found no room for something it had to write | make the box or the table wider, or the text shorter |

**Devices**

| Rule | Finds | Repair |
|---|---|---|
| `missing-symbol` | a symbol file is not found: the window shows a box MISSING SYMBOL | write its name as xschem finds it (xsch.py symbols WORD), or complete the search path with xsch.py init . |
| `invented-device` | a device has a symbol that belongs neither to the kit nor to xschem | use the kit's own symbol (xsch.py kinds, xsch.py symbols WORD) |
| `other-model` | a device has another model than its symbol in the kit, or one that the project does not allow | take the symbol that belongs to the model; allowed models stand in the setting 'models' of xsch.json |
| `ideal-in-cell` | an ideal element (source, resistor, capacitor, ...) stands inside a cell | use a device of the kit, or move the element to the bench |
| `large-device` | a single large device: a finger of a transistor over 10 um or more than 2 fingers in a unit, a capacitor over 10 um a side, a resistor over 20 um long | draw equal units: a transistor or a capacitor many times (m=...), resistors in series; the limits are settings of xsch.json (finger_um, fingers, length_um, cap_um, res_um) |
| `too-small` | a transistor is smaller than the kit allows | make its finger wider or its length larger (smallest sizes: the adapter of the kit) |
| `size-digits` | a width or a length has more significant digits than a process can hold | round it: xsch.few(4.00759) is 4; the number of digits is a setting of xsch.json (digits) |
| `match-frame` | devices that must match do not stand in a dashed frame with a letter and a colour, or the layout notes name others | s.match('input pair', 'M1 M2'); the matching line of the layout notes names the same devices, or says none |
| `size-grid` | a size is not on the kit's grid, so it cannot be laid out | round the width of a finger and the length to the grid |
| `always-off` | a transistor has its gate on its own source, so it never conducts | lead the gate to the drain (a diode) or to its line; a device that is meant to stay off goes into ACCEPT |
| `series-transistors` | two transistors in series on one gate line imitate a longer one | use one length that the kit has; if the row is wanted, list the reason in ACCEPT |
| `name-twice` | two devices have the same name | give every device its own name |
| `too-many-devices` | more devices on one sheet than a reader can take in | make blocks with their own sheets and symbols (setting 'devices' in xsch.json) |
| `colours` | the project's xschemrc sets colours of its own | take the lines with dark_colors, light_colors or cadlayers out: a sheet looks the same in every window |

**Symbols of one's own cells**

| Rule | Finds | Repair |
|---|---|---|
| `empty-symbol` | the symbol of a cell is an empty box | draw a small picture of the circuit inside (references/symbols.md) |
| `sign-missing` | an input lacks its sign: plus and minus at an amplifier or comparator, the triangle of a clock, the ring of an input that acts when low | let symbol() draw it, or name the pin for what it is (more words after the direction: plus, minus, clock, ring) |
| `lead` | a pin of a symbol has no straight lead that touches the picture | draw a level or upright line from the pin to the picture |
| `pin-name` | a pin of a symbol does not show its name | write the name beside its lead |
| `step` | a line in a symbol has a step in it | lead the line straight, or let the two parts stand on one height |
| `symbol-ports` | the pins of a symbol are not those of its sheet | make names and directions the same in both |
| `no-sheet` | a cell has a symbol but no sheet, or a symbol whose type keeps xschem from reading the sheet, so nothing of it reaches the netlist | draw its sheet beside the symbol (type=subcircuit), or mark a symbol that lives from the code of a bench with bench=True |

**Numbers**

| Rule | Finds | Repair |
|---|---|---|
| `size-shown` | a transistor does not show its W, L, fingers and units | draw it with s.dev(): it writes them beside the symbol |
| `gmid-shown` | a transistor that conducts in saturation and has a recorded gm/ID does not show it | s.gmid(m1, m2, ...) |
| `typed-number` | a current or a gm/ID on the sheet is not a recorded one | take it from the results: s.current(node, s.op(m1, 'id')), s.gmid(m1) |
| `current-place` | the current of a branch does not stand at a node of a supply or a ground | write it where the branch meets its supply or its ground, never in the middle of the branch |
| `current-arrow` | a current is written with an arrow | write only the value: the node says which branch it is |
| `current-twice` | the current of one branch stands at both of its ends | keep the value at the ground and take the one at the supply away |
| `total-current` | the current of the whole cell does not stand at its supply pin | s.current(place of the supply pin, sum of the branches, 'a') |
| `markers` | a plot holds markers: values over corners, temperatures or supplies have to stand in a table | s.pvt() or s.conditions() writes the exact values; a plot is for a continuous axis |
| `no-table` | the values over corners, temperatures and supplies do not stand in a table | s.pvt(x, y, w, title) |
| `curve-outside` | a curve leaves the frame of its plot | s.plot() ends it at the frame; make the range of the axis larger where the curve matters |

**What a reviewer needs**

| Rule | Finds | Repair |
|---|---|---|
| `box-missing` | a part that every sheet needs is missing: a box, a heading of the notes, a line of the title | s.notes(), s.results(), s.title(); a bench also s.code(). A heading without content says 'none' |
| `empty-area` | a large part of the sheet is empty | move a box, a table or a plot there, or make the sheet smaller (setting 'empty' in xsch.json: largest share) |
| `no-results` | the sheet has no recorded results | write sim/<cell>.json and run xsch.py simulate <cell> |
| `old-results` | the recorded results do not belong to the circuit any more | run xsch.py simulate <cell> |
| `limit-missed` | a recorded value is beyond its limit | change the circuit, or change the specification with the person who set it; say it first in the report |

**Circuit**

| Rule | Finds | Repair |
|---|---|---|
| `unused-pin` | a pin of the cell stands in its .subckt line and in no line of its netlist | its net has another name there: of two names on one wire xschem takes the one that stands first in the file |
| `global-net` | a sign of a supply or a ground makes its net global: it takes the net away from the pins of this name in every block | s.supply() and s.ground() write global=false |
| `model-pins` | a model in the code of a bench has other pins than its symbol, or the same in another order | write its .subckt line with the pins in the order of the symbol: only the order counts |
| `reference` | the circuit is not that of its reference netlist | repair the drawing or the reference; a wanted difference is listed in DEVIATE |
| `exception-unused` | an exception is listed that nothing needs | take the entry out of ACCEPT |

## Breaking a rule with a reason

```text
ACCEPT = [("series-transistors", r"M8 and M9", "a single device of this length is not allowed in the kit; both are laid out in one row")]
```

The pattern is searched in `place: text` of the finding, as `check` prints it. The finding stays visible with its reason. An entry that fits nothing any more is itself a finding (`exception-unused`). Limits that hold for the whole project are
settings in `xsch.json` instead ([kit.md](kit.md#the-settings-of-a-project)).

## The reference netlist

`REFERENCE = {"ota5t": "reference/ota5t.spice"}` compares the drawn circuit with a netlist that was written independently: by hand from the paper design, or an older version. Names, order, and units in place of fingers do not matter;
connections, models and sizes do (to 1 percent). `xsch.py compare A.spice B.spice --cell NAME` does the same for any two netlists. It is the best guard against a wire that is drawn wrong and looks right.
