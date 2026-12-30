"""The recorded results of a cell (results/<cell>.json): are they those of the circuit as it is drawn now, how do they stand in a table, how are they written.

A record holds the fingerprints of the circuit and of the bench it was simulated with, and one row for every condition. The sheet shows its numbers only while both fingerprints fit."""
import json
import os
import re
import time

from . import netlist
from .tools import Problem
from .values import short, sig


def text(project, name):
    """The netlist that xschem wrote for a cell or a bench, or None."""
    p = project.path("netlists", name + ".spice")
    if not os.path.exists(p):
        return None
    with open(p) as f:
        return f.read()


def read(project, cell):
    """The record of a cell as it was written, or None."""
    p = project.path("results", cell + ".json")
    if not os.path.exists(p):
        return None
    with open(p) as f:
        return json.load(f)


def misfit(project, cell, d):
    """Why a record does not belong to the circuit as it is drawn now, or an empty text."""
    t, b = text(project, cell), text(project, d["bench"])
    if not t or not b:
        return "there is no netlist yet"
    try:
        if netlist.of_cell(t, cell, project.kit) != d["circuit"]:
            return "the circuit has changed since its last simulation"
        if netlist.of_bench(b, project.kit) != d["bench_mark"]:
            return "the bench has changed since the last simulation"
    except Problem as e:
        return str(e)
    if d["kit"] != project.kit.name:
        return f"the results were made with another process ({d['kit']})"
    return ""


def load(project, cell):
    """The record of a cell if it belongs to the circuit as it is drawn now, else None. A device that has a new name is found again by its place in the circuit."""
    d = read(project, cell)
    if not d or misfit(project, cell, d):
        return None
    old, now = d.get("places", {}), netlist.places(text(project, cell), cell, project.kit) if d.get("places") else {}
    if any(now.get(k) != v for k, v in old.items()):
        at = {}
        for k in sorted(now):
            at.setdefault(now[k], []).append(k)
        new = {k: at[v].pop(0) for k, v in sorted(old.items()) if at.get(v)}
        d["dev"] = {new.get(k, k): v for k, v in d["dev"].items()}
    return d


def of(project, name, bench=False):
    """The record for a sheet: of the cell itself, or for a bench that of the cell which was simulated with it."""
    if not bench:
        return load(project, name)
    folder = project.path("results")
    for f in sorted(os.listdir(folder)) if os.path.isdir(folder) else ():
        if f.endswith(".json"):
            d = read(project, f[:-5])
            if d.get("bench") == name:
                return load(project, f[:-5])
    return None


def why(project, name, bench=False):
    """What stands on a sheet that has no results: the reason, and the command that has to run."""
    d = read(project, name) if not bench else None
    cell = name[3:] if bench and name.startswith("tb_") else name
    return (f"Not valid any more: {misfit(project, name, d)}. " if d else "Not simulated yet. ") + f"Run: xsch.py simulate {cell}"


def limits(c):
    """The limits of a quantity as a text: '>= 26', '<= 25', '55 to 80'."""
    f = lambda v: f"{v:g}"  # noqa: E731
    return f"{f(c['min'])} to {f(c['max'])}" if "min" in c and "max" in c else f">= {f(c['min'])}" if "min" in c else f"<= {f(c['max'])}" if "max" in c else ""


def grid(d, keys=None, columns="temp"):
    """The rows of a record as a table for Sheet.conditions(): (heads, rows, groups)."""
    cond, units = d["conditions"], d.get("units", {})
    name = lambda k, v: f"{v:g} {units[k]}".strip() if units.get(k) and isinstance(v, (int, float)) else f"{v}"  # noqa: E731
    if columns not in cond:
        columns = list(cond)[-1]
    left = [k for k in cond if k != columns]
    combos = [()]
    for k in left:
        combos = [(*c, v) for c in combos for v in cond[k]]
    by = {tuple(r[k] for k in left) + (r[columns],): r for r in d["rows"]}
    groups = []
    for k, c in d["checks"].items():
        if (keys and k not in keys) or c.get("runs"):
            continue
        v = [[by.get((*row, q), {}).get(k) for q in cond[columns]] for row in combos]
        big = max((abs(x) for r in v for x in r if isinstance(x, (int, float))), default=1)
        lim = limits(c)
        groups.append(dict(name=f"{c['what']}, {c['unit']}" + (f" ({lim})" if lim else ""), cols=[name(columns, q) for q in cond[columns]], v=v, f=c.get("format") or ("{:.0f}" if big >= 100 else "{:.1f}" if big >= 10 else "{:.2f}"), q=k,
                           **{s: c[s] for s in ("min", "max") if s in c}))
    return [{"corner": "corner", "temp": "T"}.get(k, k.upper()) for k in left], [tuple(name(k, v) for k, v in zip(left, r)) for r in combos], groups


def markdown(d, keys=None, columns="temp"):
    """The same table as markdown, after the list of the quantities with their worst values."""
    from .sheet import worst_places
    num = lambda v, c: "" if v is None else f"{sig(v, 4 if abs(v) >= 1000 else 3)} {c['unit']}" if isinstance(v, (int, float)) else str(v)  # noqa: E731
    o = [f"**{d['cell']}**: {d['head']}", "", "| Quantity | Nominal | Worst | Limit | Worst at | |", "|---|---|---|---|---|---|"]
    for c in d["checks"].values():
        o.append(f"| {c['what']} | {num(c.get('nominal'), c)} | {num(c['worst'], c)} | {limits(c)} {c['unit'] if limits(c) else ''} | {c['at']} | {'met' if c['ok'] and limits(c) else '' if c['ok'] else '**not met**'} |")
    heads, rows, groups = grid(d, keys, columns)
    if groups:
        worst = worst_places(groups)
        o += ["", "| " + " | ".join(heads + [f"{g['name']}: {c}" for g in groups for c in g["cols"]]) + " |", "|" + "---|" * (len(heads) + sum(len(g["cols"]) for g in groups))]
        for r, row in enumerate(rows):
            cells = []
            for i, g in enumerate(groups):
                for c, v in enumerate(g["v"][r]):
                    t = "-" if v is None else g["f"].format(v) if isinstance(v, (int, float)) else str(v)
                    cells.append(f"**{t}**" if (i, r, c) in worst or isinstance(v, str) else t)
            o.append("| " + " | ".join([*row, *cells]) + " |")
        o += ["", "Bold: the worst value of a quantity."]
    return "\n".join(o)


def rows(d):
    """One row for each condition, for a program that reads them."""
    return {"cell": d["cell"], "head": d["head"], "nominal": d["nominal"], "checks": d["checks"], "conditions": d["conditions"], "rows": d["rows"]}


def save(project, cell, obj):
    """Writes results/<cell>.json, one line for each row, with the fingerprints of the circuit and of the bench. Returns its path."""
    from . import history
    t, b = text(project, cell), text(project, obj["bench"])
    at = netlist.places(t, cell, project.kit) if obj.get("dev") else {}
    d = short({"cell": cell, "circuit": netlist.of_cell(t, cell, project.kit), "bench": obj["bench"], "bench_mark": netlist.of_bench(b, project.kit), "kit": project.kit.name, "time": history.now(project), "date": time.strftime("%Y-%m-%d", time.gmtime()), **obj})
    if d.get("dev"):
        d["places"] = {k: at[k] for k in d["dev"]}
    line = []
    for k, v in d.items():
        if isinstance(v, dict) and v and all(isinstance(x, (dict, list)) for x in v.values()):
            v = "{\n  " + ",\n  ".join(f"{json.dumps(a)}: {json.dumps(b)}" for a, b in v.items()) + "\n }"
        elif isinstance(v, list) and v and isinstance(v[0], dict):
            v = "[\n  " + ",\n  ".join(map(json.dumps, v)) + "\n ]"
        else:
            v = json.dumps(v)
        line.append(f" {json.dumps(k)}: {v}")
    p = project.path("results", cell + ".json")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w") as f:
        f.write("{\n" + ",\n".join(line) + "\n}\n")
    return p


def day(d):
    """2026-12-28 as 28 Dec 2026"""
    m = re.fullmatch(r"(\d+)-(\d+)-(\d+)", d)
    return f"{int(m[3])} {'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()[int(m[2]) - 1]} {m[1]}" if m else d
