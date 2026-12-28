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
