"""Takes recorded results over to a cell that has got a new pin and is otherwise the same circuit.

A record carries the fingerprints of the cell and of the bench it was simulated with, and the pins are part of them. A pin that only leads an inner net out, and on which nothing hangs in the bench, changes no voltage and no
current. That is proven, not believed: the new pins are taken out of today's netlists again, from the cell and from every place where it is used, and the old fingerprints are worked out from what is left. Only where they come
out exactly as recorded does the record get today's fingerprints. One size, one connection or one setting changed, and it stays invalid."""
import json
import os
import re

from . import netlist, records
from .tools import Problem


def without(t, pins):
    """A netlist without the new pins {cell: {pin, ...}}, in lower case; their nets stay as inner nets."""
    top, *lines = re.sub(r"\n[ \t]*\+", " ", t).split("\n")
    at, out = {}, [top]
    for ln in lines:
        w = ln.split()
        if w and w[0].lower() == ".subckt" and w[1].lower() in pins:
            at[w[1].lower()] = [k for k, p in enumerate(w[2:]) if p.lower() in pins[w[1].lower()]]
    for ln in lines:
        w = ln.split()
        cell = w[1].lower() if w and w[0].lower() == ".subckt" else next((x.lower() for x in reversed(w) if "=" not in x), "") if w and w[0][0] in "xX" else ""
        if cell in at:
            skip = 2 if w[0].lower() == ".subckt" else 1
            w = [x for k, x in enumerate(w) if k - skip not in at[cell]]
            ln = " ".join(w)
        out.append(ln)
    return "\n".join(out)


def carry(project, wanted):
    """wanted: ["cell:pin", ...], all pins that were added since the results were recorded. Returns (cells whose results were carried over, why others were not)."""
    pins = {}
    for a in wanted:
        if a.count(":") != 1:
            raise Problem(f"{a}: write the cell and its new pin as CELL:PIN")
        c, p = a.lower().split(":")
        pins.setdefault(c, set()).add(p)
        have = netlist.subckts(records.text(project, a.split(":")[0]) or "*").get(c)
        if not have or p not in [x.lower() for x in have[0]]:
            raise Problem(f"The netlist of {a.split(':')[0]} has no pin {p}. Run: xsch.py draw")
    done, left, folder = [], [], project.path("results")
    for f in sorted(os.listdir(folder)) if os.path.isdir(folder) else ():
        cell = f[:-5]
        d = records.read(project, cell) if f.endswith(".json") else None
        if not d or not records.misfit(project, cell, d):
            continue
        t, b = records.text(project, cell), records.text(project, d["bench"])
        if not t or not b:
            continue
        old = (d["circuit"], d["bench_mark"])
        if (netlist.of_cell(without(t, pins), cell, project.kit), netlist.of_bench(without(b, pins), project.kit)) != old:
            left.append(f"{cell}: not carried over, something else has changed too")
            continue
        new = (netlist.of_cell(t, cell, project.kit), netlist.of_bench(b, project.kit))
        p = project.path("results", f)
        with open(p) as g:
            s = g.read()
        for x, y in zip(old, new):                                    # only the fingerprints change in the file, and the note comes in
            s = s.replace(f'"{x}"', f'"{y}"', 1)
        s = s.replace(' "kit": ', f' "carried": {json.dumps("new pins " + ", ".join(wanted) + ": the same devices, connections and settings, proven by xsch.py carry")},\n "kit": ', 1)
        d = json.loads(s)
        if d.get("dev"):                                              # the places of the devices in the circuit count the pins too
            now = netlist.places(t, cell, project.kit)
            s = s.replace(json.dumps(d["places"])[1:-1], json.dumps({k: now[k] for k in d["dev"]})[1:-1]) if json.dumps(d["places"])[1:-1] in s else s
            for k, v in d["places"].items():
                s = s.replace(f'"{k}": "{v}"', f'"{k}": "{now[k]}"')
        with open(p, "w") as g:
            g.write(s)
        done.append(cell)
    return done, left
