---
name: xschem-schematics
description: Draw, check, simulate and document transistor-level and gate-level schematics in xschem with open process kits (IHP SG13G2, SkyWater SKY130, GlobalFoundries GF180MCU). Use whenever a circuit has to become a real .sch file that opens cleanly in the xschem window and simulates from it - an OTA, op-amp, comparator, bias, mirror, ring, divider, any cell or its test bench - or when somebody asks for a block symbol (.sym), a netlist from a drawing, a picture of a sheet, a comparison of two netlists (LVS), results over corners, supplies and temperatures in a table, review notes or layout notes on a sheet, or a check of an existing xschem file for missing symbols, crossing texts, wires that end nowhere, unnamed pins, oversized single transistors. Also for questions about how xschem finds symbols, netlists, or starts ngspice. Works from the command line and as an MCP server.
license: Apache-2.0
compatibility: Linux, Python 3.9 or later with numpy and Pillow, xschem (tested with 3.4.7), ngspice (tested with 47), an open process kit; Xvfb for pictures and xterm for the window test. Run "xsch.py doctor" to see what is missing.
metadata:
  version: "1.2"
---

# Schematics in xschem, drawn by programs

A sheet is described by a short program (Python) or a description (JSON). The tool writes the `.sch` and `.sym` files with the kit's own symbols, lets xschem itself write the netlist and draw the picture, checks the
drawing and the circuit, runs the bench over all conditions, and puts the recorded numbers back on the sheet.

**What counts is the `.sch` file opened in the window of xschem**, with its symbols found, its texts readable, and its bench running after *Netlist* and *Simulate*. A nice picture of a sheet that does not simulate is worth nothing.

All paths below are relative to this skill's folder. Call the tool with its full path:

```bash
X="python3 <skill-dir>/scripts/xsch.py"
$X doctor                              # what is installed, what is missing, how to get it
$X init mychip --pdk ihp-sg13g2 --authors "Your Name"
cd mychip                              # every other command works in the project's folder (or with --project DIR)
```

| Command | What it does |
|---|---|
| `kinds`, `symbols [word]`, `symbol REF` | devices that a program can ask for; the kit's symbol files; pins, parameters and box of one symbol |
| `draw [name] -m "what was done"` | runs the drawing programs: sheets, symbols, netlists written by xschem; the comment goes into the history of every sheet whose circuit has changed |
| `netlist NAME` | the netlist that xschem wrote |
| `check [name or file.sch]` | every rule below; one line for each fault, `-v` with how to repair it; exit code 1 when there is one |
| `rules` | all rules of the check, what each finds and how to repair it |
| `picture [name]` | the sheet as xschem's own window draws it, in its own dark colours (PNG); `--part X1 Y1 X2 Y2 --out FILE` a detail |
| `simulate CELL` | the bench at every corner, temperature and supply; saves one row for each condition; draws the sheet again with the numbers |
| `table CELL` | the recorded values as a markdown table |
| `window BENCH` | opens the sheet in the real window, presses Netlist and Simulate, waits for the result file, takes a photograph |
| `compare A.spice B.spice` | are two netlists the same circuit? Every difference with its device |
| `fingerprint CELL` | the mark of the circuit: names, order and places do not count; sizes, connections, sources and settings do |
| `history NAME` | when a sheet was changed, by whom, and what was done |
| `carry CELL:PIN` | takes results over to a cell that has only got a new pin; proven from the netlists |
| `curves FILE.raw [signals]` | the signals of a raw file of any size, made small for the viewer in the window |
| `stamp FILE.sch` | what the button Check and save of the window calls: a line in the history of a sheet that was saved by hand |
| `current` | is every file what its program draws today, and does every result still belong to its circuit? |

Add `--json` to any of them for a machine.

## Order of the work

1. **Say what the cell must do** in numbers with limits, before anything is drawn. Size it (gm/ID tables, hand calculation); the weakest corner decides, not the typical one.
2. **Look up the symbols** (`kinds`, `symbol`): use their real pins and parameters, never remembered ones.
3. **Write the program** `programs/<cell>.py`: the cell, its symbol, its bench. [references/kit.md](references/kit.md) has a whole one to copy and every call; the repository has more in `examples/`. A description in JSON does the same without a program.
4. `draw`, then `picture`, and **look at the picture**. Then `check`. Repair both what the check says and what the eye sees.
5. **Simulate**: `sim/<cell>.json` says which conditions and which limits. `simulate` puts the table on the sheet.
6. `window` on the bench: the proof that a person can press the two buttons.
7. Write the review notes and the layout notes from what was really found. Then `current`, and report.

## Rules

Each of them is checked by `check` unless it says "by eye".

**Wires.** What belongs together is joined by a drawn wire that a finger can follow; a name in place of a wire only for supplies, bias lines and one long run. Wires are level or upright, end on a pin or on a wire, run through no device
and under no text. A dot only where three meet; never four in one point. **The one exception is a latch:** where two devices really drive each other (a StrongARM latch, two gates that hold a bit), their two connections are drawn as an X,
`s.cross()` or `s.latch()`; the check looks into the circuit whether there is a latch. Signal from left to right, supply on top, ground at the bottom (by eye). A pair is drawn as a mirror image, a current mirror on one gate line with the device
that sets the current beside those that copy it (by eye).

**Devices.** Every transistor, resistor, capacitor and gate is the kit's own symbol with the kit's own model, in xschem's own colours. None is invented. **No single large device of any kind:** one unit of a transistor has at most two
fingers, each at most as wide as the kit's largest finger (10 um); one capacitor is at most 10 um a side; one resistor is at most 20 um long. Whatever is larger is made of equal units: transistors and capacitors times `m`, resistors in
series. The limits are settings of the project (`finger_um`, `fingers`, `length_um`, `cap_um`, `res_um` in `xsch.json`). Two transistors in series that imitate a longer one need a listed reason. No ideal element inside a cell.

**At most two significant digits** for every width and length, in the drawing and in its texts: no process makes 4.00759 um. Round what a calculation gives (`few(4.00759)` is 4) before it is drawn, then simulate the rounded size
(setting `digits`).

**Devices that must match stand in a dashed frame**, one letter and one colour for each group (A, B, C ...), with two or three words: `s.match("input pair", "M1 M2")`. The matching line of the layout notes names the same devices, or says
that nothing has to match. The same on every sheet.

**Symbols of one's own cells** are a small picture of the circuit inside, never an empty box: small transistors with thick gate and channel and a filled arrow, or gates (which picture: by eye). An amplifier or comparator shows plus and minus at its inputs, a
clock input its triangle, an input that acts when low its ring. Every pin has a straight lead that touches the picture, and its name. **No line with a step in it:** such connections look like snakes. More: [references/symbols.md](references/symbols.md).

**Numbers come from recorded results, never typed.** Beside every transistor its W / L, fingers and units; beside every one that was sized by gm/ID its gm/ID.

**Currents stand at the node.** The current of a branch is written directly where the branch meets its supply or its ground, never in the middle of the branch and without an arrow; one value for a branch is enough (at the ground if it ends there, else at the supply); the
cell's total stands at its supply pin.

**Values over corners, temperatures and supplies stand in a table** with the exact numbers, the limit in the heading, the worst value bold: green inside the limit, red outside. Never as markers in a plot: a reviewer would have to search
for them on the axes. Plots are for waveforms, sweeps over a continuous axis and distributions.

**A plot is read without a ruler.** It has a grid, its curves carry their highest, lowest and last value, and what a reviewer looks for is marked in it: a delay as an arrow with its value, a peak, the place where a gain is 1, an event, a
limit. Such a note is measured on the recorded curve (`notes=[PL.delay("clk", "out")]`, [references/kit.md](references/kit.md)), never typed, and compared with the table (`same=`). Two or three for a plot, not ten.

**Every sheet says what a reviewer needs** without asking anybody: what it does; specification and reasons; recorded results; review notes (look here first, assumed, changed, open); layout notes from both sides: what the designer needs and by how
much it breaks otherwise, and what the layout draws (matching pattern, placement, wiring, counted capacitance, currents, shielding, supplies and wells, size, when it is done), each with "none" where there is nothing; files; how to run it; title with authors, state, date and condition. A bench shows its code in place of the layout notes. No large empty area.

**Results belong to the circuit, not to the drawing.** Another place, name, order or symbol keeps them. Another size, connection, source, setting or measurement takes them off the sheet until the circuit has run again. Never copy an old number to a changed circuit.

**Every sheet says when it was edited last, by whom, and what was done.** Give `draw` a comment, `-m "wider pair for less offset"`, and your name with `--by`. A person who changes a sheet in the window presses "Check and save". More:
[references/results.md](references/results.md#the-history-of-a-sheet).

**A rule may be broken with a reason**, listed in the program (`ACCEPT`), never by leaving the check out. The check shows the reason, and it objects to an exception that is no longer needed.

## Say what is true

Tell the user which commands ran and what they returned: conditions simulated, limits met and not met, what is assumed (no layout parasitics before there is a layout), and what was not tested. A missing measured value is a fault, not a zero.
If a limit is not met, show it in red and say so first.

## More

| Read | When |
|---|---|
| [references/kit.md](references/kit.md) | writing a drawing program or a JSON description: every call, coordinates, examples |
| [references/drawing.md](references/drawing.md) | how a readable sheet is laid out; every rule of the check and its repair |
| [references/symbols.md](references/symbols.md) | block symbols: pictures, signs, names, leads |
| [references/buses.md](references/buses.md) | a row of equal parts, a bus, a pin of several bits: names with a range, their order, one bit of a bus, what a bench writes for them |
| [references/benches.md](references/benches.md) | benches, settled measurement, corners, mismatch, `sim/<cell>.json`, the window test |
| [references/long-runs.md](references/long-runs.md) | values that look right and are not, runs that do not start, that take hours, that measure time; starting up |
| [references/results.md](references/results.md) | recorded results, fingerprints, tables, when results are lost |
| [references/review-and-layout.md](references/review-and-layout.md) | what belongs into the notes |
| [references/mixed-signal.md](references/mixed-signal.md) | simulating a complete chip with logic without making it look better or worse than it is |
| [references/xschem-facts.md](references/xschem-facts.md) | when xschem or ngspice does something unexpected: missing symbols, empty netlists, Simulate that does nothing |
| [references/new-process.md](references/new-process.md) | a process kit that has no adapter yet |
