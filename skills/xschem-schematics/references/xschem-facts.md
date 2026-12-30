# What xschem and ngspice do, and what to do about it

Seen with xschem 3.4.7, ngspice 47 and the IHP kit. `tests/test_facts.py` of the repository looks at most of it again, so a new version shows what has changed. First of all run `xsch.py doctor`, and `xsch.py init .` in the project's
folder: they repair most of what stands below.

## Symbols are missing

| What you see | Why | What to do |
|---|---|---|
| boxes "MISSING SYMBOL" in the window | xschem reads the `xschemrc` of the folder **it is started in**, else `~/.xschem/xschemrc`; without the kit's folders in `XSCHEM_LIBRARY_PATH` it finds nothing of the kit | start it in the project's folder (or in `cells/` or `tb/`, which have a file that reads the project's one) |
| one symbol is missing that lies beside the sheet | a symbol is looked up in the folders of `XSCHEM_LIBRARY_PATH`, then from the start folder, never from the folder of the sheet | name it from the project's folder: `cells/inv.sym` |
| `devices/gnd.sym` is missing, `gnd.sym` is found | xschem's own path ends at `xschem_library/devices` | put `xschem_library` into the path; the kit's xschemrc and the one of `init` do it |
| xschem stops while it reads the kit's `xschemrc`: no such variable PWD | the file of the IHP kit reads `$env(PWD)`, which is missing when another program starts xschem | the project's `xschemrc` sets it |

## The netlist is empty or wrong

| What you see | Why | What to do |
|---|---|---|
| a device is missing in the netlist, a comment `IS MISSING !!!!` stands in its place | its symbol was not found. xschem still ends with exit code 0 | see above; `xsch.py draw` stops at such a netlist |
| `**.subckt` and `**.ends` as comments | a sheet is written as the top of a simulation, not as a block | `set top_is_subckt 1` before `xschem netlist` for a cell, 0 for a bench |
| the pins of `.subckt` stand in another order than on the sheet | the order is that of the pins in the **symbol file** (`B 5` lines); without a symbol that of the sheet | change the order in `symbol(pins, ...)` |
| two nets are joined that should not be, or a supply of a block is not the one of its pin | `devices/vdd.sym` and `devices/gnd.sym` make their net global (`.GLOBAL`) unless `global=false` stands in their attributes. A global net wins over a pin of the same name: a block with a pin VDD, used with VDDA at it, gets VDD | `s.supply()` and `s.ground()` set it (`global-net`) |
| a wire ends beside a pin and is not joined | pins and wires join only at the same point | everything on the grid of 10 (`off-grid`, `loose-end`, `open-pin`) |
| a net is called `net1` although it has a name | the name lies one unit beside the wire | put it on the wire (`loose-name`) |
| a pin of the cell is not used, and another net appears in its place | two names on one net: the one that stands **first in the file** counts, a pin of the sheet too | one name for a net (`two-names`, `unused-pin`) |
| a cell gives nothing, and ngspice warns "redefinition of .subckt" | a symbol of type `subcircuit` without a sheet: xschem adds an empty `.subckt` of its name. ngspice takes the first one, so the model in a code block works only when that block stands before it (not with `place=end`) | a model that lives in the code of a bench has a symbol of type `primitive`: `symbol(..., bench=True)` |
| ngspice: "unknown subckt" of a cell that has a sheet | its symbol has another type than `subcircuit`: then xschem writes the line that uses it and leaves its sheet out | `type=subcircuit` (`no-sheet`) |
| a model in the code of a bench gets the wrong nets | the nets are given by their order, and xschem writes them in the order of the pins in the symbol | the same order in the `.subckt` line of the model (`model-pins`) |
| the code of a bench breaks off in the middle of a line | a quotation mark ends the text of the block. In the file it needs two backslashes before it, in the window's dialog one | the kit writes them |
| a bus has fewer bits than the parts on it, or more | xschem uses the bits again or leaves them out | [buses.md](buses.md) |
| paths of your machine in a netlist | xschem writes them as comments (`** sch_path`) | `xsch.py draw` takes them out of `netlists/` |

## What is joined, and what the window shows of it

| Drawn | Joined? | In the window |
|---|---|---|
| a wire ends on another wire | yes | a dot |
| two wires cross, also two slanted ones | no | no dot |
| a wire ends in the middle of a slanted wire | no | no dot: a slanted wire is joined at its two ends only |
| a wire runs over a pin without ending there | yes | only the red square of the pin, no dot |
| two wires lie over each other on one line, also by a part of it | yes | one line, no dot |
| two pins at the same point, without a wire | yes | the squares |
| a name exactly at the crossing of two wires | yes, all of it | no dot |
| the same name at two places | yes | nothing |

So a wire that is laid over another one, or over a pin on its way, joins two nets, and the picture does not show it. The check looks for the traces: `wire-over-wire`, `two-names`, `two-outputs`, `undriven`, `unused-pin`.

xschem's own check finds a part of them. `xschem netlist` alone says nothing and ends with exit code 0; `xschem netlist -messages` gives its findings as text: "Net shorted", "undriven node", "open net". `xsch.py draw` asks for them and shows them.

## Simulate does nothing

The button runs `xterm -e ngspice -i <netlist> -a` in the folder `$netlist_dir`.

| What you see | Why | What to do |
|---|---|---|
| nothing happens | no `xterm`, or ngspice is not on the PATH that xschem was started with | `xsch.py doctor`; start xschem from a shell that finds `ngspice` |
| "unknown subckt" or "could not find include file" | ngspice reads `.spiceinit` of the folder **it runs in**: there it learns the folders of the models and loads the compiled ones (`osdi`) | `init` writes `simulations/.spiceinit`, and the project's `xschemrc` sets `netlist_dir` to that folder |
| the first device of a hand-written file has no effect | the first line of a SPICE file is a title | begin with a comment line |
| no raw file | one name in the `write` line does not exist: then nothing at all is written | write only vectors that are there; look at ngspice's messages |
| `save` with chosen names, and a later `write` or `meas` fails | a name that is missing in `save` is passed over in silence, and whatever was not saved is gone | `save all` in a bench |
| a value is missing in the table ("fails") | a `meas` that finds no crossing prints no number | look at the curve at that condition; do not fill in a number |

## Texts and pictures

- `xschem print png FILE W H x1 y1 x2 y2` is the window's own drawing. It needs a screen; Xvfb is one in memory. `xsch.py picture` does both.
- The width of letters changes with the zoom: measured between 6 percent narrower and 3 percent wider than the font says, at zooms from 0.5 to 3. The drawing kit leaves 6 percent.
- `hide_texts=true` at an instance hides the symbol's own texts. A text of the sheet with `name=M1` among its attributes shows attributes of that instance (`@w`, `@m`), so it follows when a size is changed in the window. `s.dev` uses both.
- In such a text `@w` and `%w` both stand for the attribute, so a percent sign before a word disappears. A bracket belongs to the name before it: write `[@w ]`, not `[@w]`.
- `tcleval(...)` computes: `tcleval([ev {@w * 1e6}]u)` shows `7u` for `w=7e-06`. A command that fails shows `?`. In 3.4.7 `from_eng` is broken, so a size written `7u` cannot be computed with, and `expr_eng(...)` in some symbols of the
  kit is shown as raw text.
- Colours belong to the user: take no colour settings into a project's `xschemrc`.

## The IHP kit

- The name of a transistor's inner values: `@n.x1.xm1.nsg13_lv_pmos[ids]`, with the instance path in lower case. The adapter knows them.
- **Narrow fingers carry less current in the model.** An NMOS of 10 um with L 0.13 um, at VGS = VDS = 0.6 V, tt, 27 C: 304 uA with one finger, 257 uA with 2, 211 uA with 5, 163 uA with 20. So the width alone says little; size with the
  finger you will lay out.
- Its metal capacitor has the same value at every corner.
- The transistors need compiled models (`psp103.osdi`): `doctor` says when they are missing, and the kit's README how to compile them.
