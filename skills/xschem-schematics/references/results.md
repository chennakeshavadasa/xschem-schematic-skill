# Recorded results

Every number on a sheet comes from `results/<cell>.json`, written by `xsch.py simulate <cell>`. Nobody types a number, neither into a sheet nor into this file.

## What a record holds

| Key | What it is |
|---|---|
| `cell`, `bench`, `kit`, `simulator`, `date` | what was run, with which process and which version of ngspice, on which day (UTC) |
| `circuit`, `bench_mark`, `spec_mark` | fingerprints of the cell, of the bench, and of `sim/<cell>.json` |
| `head` | one sentence over the table: number of runs, corners, temperatures, supplies, random chips |
| `conditions`, `units`, `nominal` | what was varied, in which units, and the condition of the numbers at the circuit |
| `rows` | one entry for every condition: `{"corner": "ss", "temp": 125, "vdd": 1.08, "gbw": 16.827, ...}`; a value that ngspice did not give is `"fails"` |
| `checks` | for every quantity `what`, `unit`, `min`, `max`, `nominal`, `worst`, `at` (where it is worst), `low`, `high`, `n` (number of values), `ok`; for random chips also `runs`, `mean`, `sigma` |
| `chips` | the values of the random chips, one by one |
| `dev` | the working point of every transistor at the nominal condition (id, gm, gds, vth, vdsat, vgs, vds without signs, `gmid`); over all conditions its gm/ID (`gmid_low`, `gmid_high`), its smallest VDS - VDSsat (`room`) and where that is (`room_at`) |
| `places` | the place of every transistor in the circuit, so that a transistor with a new name keeps its numbers |
| `waves` | the curves that `sim/<cell>.json` asks for, thinned out where they are straight |

Numbers have six digits. `worst` is the value with the least room to its limit, not the largest one; without a limit it is the one with the largest size. `ok` is false when a limit is missed or a single value is missing.

A program reads the record as it is, or asks for it: `xsch.py --json table <cell>` gives checks and rows, and `stale` with the reason when they do not belong to the circuit any more (exit code 1). In a drawing program `s.record` is
the whole record, `s.op(m1, "id")` one working point; both are `None` while there is none that fits.

## When results are lost

The marks are made from the netlists that xschem writes, never from the drawing. `xsch.py fingerprint <cell>` shows the mark and whether the results belong to it, with `--json` also the devices it counts.

| Change | Results |
|---|---|
| a symbol, a wire, a text or a box moved; another picture inside a block symbol | kept |
| names of transistors and nets, order of the lines | kept |
| units in place of fingers: `w=4 ng=2 m=1` to `w=2 ng=1 m=2` (same width of a finger, same number of fingers) | kept |
| a part of the circuit moved into a block of its own, or out of it | kept |
| size, length, model, connection, one device more or less | lost |
| names and order of the cell's own pins | lost |
| in the bench: a source, a load, a parameter, temperature, options, the analysis, a line that works out or prints a value (`let`, `meas`, `print`) | lost |
| in the bench: `save`, `write`, `plot`; names of sources and nets, as long as no line that works out a value uses them | kept |
| in `sim/<cell>.json`: a limit, a condition, a text | the numbers stay on the sheet, `current` asks for a new run |
| another process | lost |

Lost means: the sheet shows no number any more but the sentence "Not valid any more: the circuit has changed since its last simulation" and the command to run; the check reports `old-results`. The file stays, so nothing is gone until the
new run writes over it. **Never carry an old number over to the changed circuit**, not even when the change looks harmless.

Two things no mark sees: another version of the kit's models or of ngspice, and a file that a bench reads by a line of its own (`.include`). After such a change run `xsch.py simulate <cell> --fresh`.

## Commands

| Command | Answer |
|---|---|
| `xsch.py simulate <cell>` | draws, runs every condition, writes the record, draws the sheets again with the numbers; one line for each quantity, `!` before one that misses its limit |
| `xsch.py table <cell>` | markdown: quantities with worst value and limit, then every condition, the worst value bold |
| `xsch.py fingerprint <cell>` | the mark, and whether the results belong to the circuit |
| `xsch.py current` | builds everything in a copy and compares: sheets, symbols, netlists, pictures, results, settings; exit code 1 when something is old. The last command before you say that the work is done |

Keep the programs, `sim/`, the sheets, `netlists/`, `results/` and `pictures/` together under version control: then every number can be traced to the circuit it came from. `simulations/` (raw files, cache) need not be kept, except its
`.spiceinit`.

## In a report

Copy the table of `xsch.py table`, not numbers from memory. Say the conditions, the limits that are missed, and what the numbers do not hold: no wires before there is a layout, no mismatch unless random chips were run.

## The history of a sheet

Under the title of every sheet stands a box with its last changes: time, who, what was done, the newest line first; "Last edited" stands beside the title as well. All lines are in `history/<sheet>.txt`, a file to be committed with the
sheet. A line comes from one of two places:

- **`draw`** writes one when the circuit of a sheet is another one than before: which devices changed, from which size to which, what is new, what is gone, what is connected otherwise. Your own words come first: `xsch.py draw ota5t
  -m "wider pair for less offset" --by "A. Designer"`. Without `--by` the authors of the project stand there. In a git repository all draws before one commit are one line, counted from the last commit; without git every change is a line.
  A sheet that only moved gets no line.
- **`Check and save`**, a button in the window of xschem, saves the open sheet and writes the line that you type.

A sheet that was saved in the window is not what its program draws any more. `current` says so, with the comment of that save: take the change into the program, then `draw` it with `-m`. The last simulation stands in the box too; it comes
from the recorded results. The times are those of the setting `zone`.

## The two buttons in the window

`init` writes `window.tcl` and `values.sym` into the project, and its `xschemrc` reads them. They add a menu "Sheet" and two buttons:

| Button | What it does |
|---|---|
| Check and save | asks xschem for its own findings about nets, then asks who did what, saves, writes the history, and shows what the check of the rules finds |
| Values | the curves of a plot in a window of their own, also with Ctrl and a click on `values` beside a plot. The mouse reads every curve, a click sets the mark A, a right click the mark B, their differences stand in the table; drag or turn the wheel to zoom |

"My last run" in the viewer opens the raw file of your own simulation. xschem's own graph reads every signal at every point; the viewer reads only the signals that you pick, and keeps the lowest and the highest value of every piece of the
time axis: a file of 1 GB opens in seconds and no peak is lost. `xsch.py curves FILE.raw [SIGNAL ...]` does the same on the command line. The buttons find the tool through `simulations/.tool`, which `draw` writes, or through the
environment variable `XSCH`.

## A new pin on a finished cell

A pin that leads an inner net out, for a test or for the block above, changes the fingerprint, and the results leave the sheet though no current has changed. `xsch.py carry CELL:PIN` takes them over: it takes the pin out of today's
netlists again, from the cell and from every place where it is used, and works out the old fingerprints. Only when they come out exactly as recorded do the results stay, with a note in the record. If anything else has changed, it says so
and the cell has to be simulated again.
