# Changes

## 1.4

- Drawing: sheets like the figures of a textbook, with the signal, also for small cells of logic; and a redrawn circuit is compared with the old netlist.
- Mixed runs: the largest step that a clocked comparator allows, and start values from the block alone.
- The check wants a picture in every symbol: a word or a single short stroke in a box counts as empty.
- Verilog beside ngspice: an output that is 1 from the start may never reach the analog side (tested).
- Verilog beside ngspice: ngspice 47 loses a clock edge that comes at the instant of an output of the logic or right after it, without a message. `cosim_edge.py` shows it and tries 4500 random edges, `ngspice_cosim_edge.patch` repairs it (second form; the first one missed the same instant).
- Three traps more: a repair that covers only the case that was found, kept results of an older simulator, a flip-flop that the solver turns over.
- Three more values that look right and are not: a trim code one too low, a bias core that stands without current, a test that ran nothing.
- Mixed runs: four more traps (trim codes at time 0, an old copy of a block in the top's netlist, a watchdog on a busy machine, `method=trap` with a ring), and why every block's own values have to be read again when the blocks are joined.

## 1.3

- Every sheet has its history: when it was changed, by whom, and what was done, in a box under the title and in `history/`. `draw -m "what was done" --by "who"` writes it, and so does the new button "Check and save" in the window of xschem.
- A viewer in the window of xschem for the values of a plot: a cursor, two marks with their difference, zoom; it opens a raw file of 1 GB in seconds (`curves`).
- Plots have a grid, their curves carry their highest, lowest and last value, and notes mark what a reviewer looks for: a delay, a width, a peak, the place where a gain is 1. The program measures them on the recorded curve and compares them with
  the table.
- The two connections of a latch may be drawn as an X (`s.cross`, `s.latch`); the check looks into the circuit whether there is a latch.
- `carry` takes results over to a cell that has only got a new pin, and proves it.
- Layout notes speak from both sides: what the circuit needs and by how much it breaks otherwise, and what the layout draws; currents, and when the layout is done.
- Repaired: a program that was changed twice within one second was drawn as it was before the second change.

## 1.2

- New page [`long-runs.md`](skills/xschem-schematics/references/long-runs.md): values that look right and are not, runs that do not start, that take hours, that measure time; starting up.
- Logic beside ngspice (`d_cosim` with Icarus Verilog) is now run and tested, with three traps that give no message.
- Buses and arrays in the kit, the check and the comparison, with a small DAC as second example.
- `tests/test_simulation.py` holds the new statements about ngspice.

## 1.1

- Matched devices in dashed frames, one letter and colour for each group. At most two significant digits for every width and length.
