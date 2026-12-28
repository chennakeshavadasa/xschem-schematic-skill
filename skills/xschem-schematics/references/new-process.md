# A process that has no adapter yet

One file, `scripts/xsch/pdk/<process>.py`, is all that knows a process. It makes one object of a class derived from `Kit` and calls it `KIT`; every other part of the tool asks this object. Nothing has to be registered: each file of the
folder is an adapter.

Devices of a kit that only lack a short name need no adapter: place them by their symbol file, `s.put("sg13g2_pr/npn13G2.sym", "Q1", 400, 200)`.

## Steps

1. Install the kit; find its folder of xschem symbols, its model files, the file that chooses the corners, and the list of its smallest sizes and widest fingers.
2. Copy the adapter that is nearest: `ihp_sg13g2.py` (sizes with a unit, `7u`), `sky130.py` (sizes counted in um, other names of the parameters) or `gf180mcu.py`.
3. Fill in the attributes below, from the kit's files, not from memory. `xsch.py symbols <word>` and `xsch.py symbol <file>` show names, pins and parameters.
4. Test it as described at the end, and only then call the process tested.

## What `Kit` holds

| Attribute | What it is |
|---|---|
| `name`, `title`, `aliases` | how `xsch.json` names it, a line for people, other names that are understood |
| `folder`, `where` | the name of its folder in PDK_ROOT; where to get the kit |
| `library` | folders with symbols, below the kit's folder, in the order in which xschem looks: the same as in the kit's own `xschemrc` |
| `models`, `main` | folders with simulation files; the file that every simulation needs, which is looked up in them |
| `kinds` | `{"nmos": Kind(...), "pmos": Kind(...), ..., **IDEAL}`: what `s.dev()` can draw |
| `gate_file`, `closed` | the symbol file of a library gate with `{kind}` and `{size}`; the beginnings of the names of these gates, which stay closed when a netlist is read |
| `names`, `unit` | what the models call w, l, ng (fingers) and m (units); what a bare number for a size stands for in metres (`1e-6` where the kit counts in um) |
| `derived` | parameters that follow from the size (areas, perimeters) or make no other device: they do not count in fingerprints and comparisons |
| `resistor` | a pattern for the models whose two ends may change places |
| `smallest`, `grid_um` | `{model: (width of a finger, length)}` in um; the grid of sizes |
| `finger_um`, `length_um` | the widest finger and the longest channel |
| `vdd`, `vdds`, `temps` | nominal supply, supplies and temperatures for a first look |
| `groups` | `{"mos": ".lib models.lib {corner}"}`: the line that loads a group of models |
| `corners` | `{"tt": {"mos": "typical"}, ...}`: the section of each group; the first corner is the nominal one, the others as `ss`, `ff`, `sf`, `fs` |
| `fixed` | model lines that no corner changes |
| `mismatch` | `{group: line}` for random devices, or `None` |

And the methods, each with a default that fits most kits:

| Method | When to write your own |
|---|---|
| `mos(model)`, `is_gate(model)` | the default takes a name with `nmos`, `pmos`, `nfet` or `pfet` for a transistor, and `closed` for gates |
| `mos_attrs(w, l, ng, m)`, `gate_attrs(vdd, vss)` | how the symbol wants its size (default `w=7u`); what the supply attributes of the gate symbols are called |
| `size(model, par)` | sizes in the netlist as numbers; the default uses `names`, `unit`, `derived` |
| `lines(groups, corner, mismatch)` | the default puts the corner into `groups` |
| `spiceinit()` | what ngspice reads before a netlist: folders of the models, compiled models (`osdi`), its compatibility mode |
| `op(path, model)` | **always**: ngspice's names for id, gm, gds, vth, vdsat, vgs, vds of a transistor. Find them with `show all` or `display` after `op` in a bench with one transistor |
| `missing(root)` | files that an installed kit still lacks, such as compiled models: for `doctor` |
| `root()`, `symbol_folders()`, `model_folders()` | hardly ever: PDK_ROOT and the usual places are searched |

## Devices: `Kind`

`Kind(ref, pins=None, attrs=None, texts=(), body=(), mos="", lying=False, sized=False)`

- `ref`: the symbol file as xschem finds it; `pins`: `{"P": "c0"}` where the program shall use another name than the symbol; `attrs`: attributes that every instance gets.
- `texts`, `body`: the lines beside the device. For transistors `beside(size, units)` makes both: `beside("@w / @l", "ng @ng  m @m")`, with the parameter names of this kit.
- `mos="n"` or `"p"` for a transistor; `sized=True` for a resistor or capacitor that is given by `w` and `l` in um.
- `passive(expr, unit)` makes the texts of such a device: xschem computes its value from the size. `passive("(9e-6 / W + 7 * L / (W + 1e-8)) / M")` is the formula in the kit's own symbol, W and L in metres.

## Test it

1. `xsch.py doctor` finds the kit, its model file and its symbols.
2. `xsch.py init try --pdk <process>`, then in this project `xsch.py kinds` and `xsch.py symbol nmos`.
3. Every kind once on a sheet: `draw`, `picture`, `check`. Do the texts stand clear of the symbols? Does the netlist hold the sizes that you meant?
4. One transistor in a bench: does the current at tt fit the kit's documentation, and do the other corners differ in the right direction? Do the seven values of `op` come out?
5. The example `ota5t` with sizes for this process (its table `SIZE`), simulated over all conditions with mismatch, `window` on its bench, `current`. `tests/test_kinds.py` shows how each device of a kit is compared with ngspice.
6. Then write the process into the table of README.md as tested, with the versions. Until then it says "adapter written, not tested", as for SKY130 and GF180MCU today.
