"""Runs the bench of a cell as xschem wrote it, at every corner, temperature and supply: the window and the command line simulate the same text.

What a bench does stands in its code block on the sheet. Its own meas and print lines give the values (name = number). The file sim/<cell>.json says which conditions are run and which limits the values have. One row is
kept for every condition, so that a table can always be made and a new question needs no new run. Format of the file and settled measurement: references/benches.md."""
import concurrent.futures
import fnmatch
import hashlib
import json
import math
import os
import re
import tempfile

from . import build, netlist, records, tools
from .tools import Problem
from .values import sig

VALUE = re.compile(r"^\s*([@\w.\[\]():#+-]+)\s*=\s*([-+]?(?:\d+\.?\d*|\.\d+)(?:e[-+]?\d+)?)(?=\s|$)", re.M | re.I)
DEVICE = re.compile(r"^xsch_device (\S+)\n(.*?)(?=^xsch_)", re.M | re.S)
SHOW = re.compile(r"^\s*(plot|hardcopy|gnuplot|iplot|asciiplot|display|quit|exit)\b.*\n", re.M | re.I)
KEYS = {"bench", "conditions", "units", "measures", "devices", "waves", "mismatch", "timeout", "note"}


def spec(project, cell):
    """sim/<cell>.json with its defaults."""
    p = os.path.join(project.home, "sim", cell + ".json")
    if not os.path.exists(p):
        raise Problem(f"There is no {p}: it says which bench, which conditions and which limits (references/benches.md).")
    with open(p) as f:
        try:
            s = json.load(f)
        except ValueError as e:
            raise Problem(f"{p} is no valid JSON: {e}") from None
    odd = set(s) - KEYS
    if odd:
        raise Problem(f"{p}: unknown key {', '.join(sorted(odd))}. There are: {', '.join(sorted(KEYS))}")
    if not s.get("measures"):
        raise Problem(f"{p}: 'measures' is missing: what the bench measures, with its unit and its limits.")
    s.setdefault("bench", "tb_" + cell)
    s["conditions"] = {"corner": list(project.kit.corners), "temp": list(project.kit.temps), **s.get("conditions", {})}
    s["units"] = {"temp": "C", **{k: "V" for k in s["conditions"] if k.startswith("v")}, **s.get("units", {})}
    bad = [c for c in s["conditions"]["corner"] if c not in project.kit.corners]
    if bad:
        raise Problem(f"{p}: {project.kit.title} has no corner {', '.join(bad)}. There are: {', '.join(project.kit.corners)}")
    return s


def nominal(t, kit, conditions):
    """The condition that the bench has by itself: what stands in its text."""
    o = {}
    for k in conditions:
        if k == "corner":
            o[k] = next(iter(kit.corners))
        elif k == "temp":
            m = re.search(r"^\s*\.temp\s+(\S+)", t, re.M | re.I)
            o[k] = float(m[1]) if m else 27.0
        else:
            m = re.search(rf"^\s*\.param\b.*?\b{re.escape(k)}\s*=\s*(\S+)", t, re.M | re.I)
            if not m:
                raise Problem(f"The bench has no parameter {k} (a line '.param {k}=...'), so it cannot be varied.")
            v = netlist.value(m[1])
            if not isinstance(v, float):
                raise Problem(f"The parameter {k} of the bench is no number ({m[1]}): give the number that is varied its own .param line.")
            o[k] = v
    return o


def deck(t, kit, at, seed=None, extra=()):
    """The text of a bench at one condition. at: {corner, temp, names of parameters}; seed: one random chip with the kit's mismatch; extra: lines at the start of the control block."""
    corner = at.get("corner") or next(iter(kit.corners))
    first, hit = next(iter(kit.corners)), 0
    for g in kit.groups:
        old, new = kit.lines((g,), first)[-1], kit.lines((g,), corner, mismatch=seed is not None and g in (kit.mismatch or {}))[-1]
        t, n = re.subn(r"^\s*" + r"[ \t]+".join(re.escape(w) for w in old.split()) + r"[ \t]*$", lambda m, new=new: new, t, flags=re.M | re.I)
        hit += n and "{corner}" in kit.groups[g]
    if not hit:
        raise Problem(f"The bench has no line that loads the models at the corner {first}, for example '{kit.lines(('mos',))[-1]}': its corner cannot be changed.")
    if seed is not None and not kit.mismatch:
        raise Problem(f"The adapter of {kit.title} does not know how to switch mismatch on.")
    if "temp" in at:
        t, n = re.subn(r"^\s*\.temp\s+\S+", f".temp {at['temp']:g}", t, flags=re.M | re.I)
        if not n:
            t = re.sub(r"^(\s*\.control\b)", f".temp {at['temp']:g}\n\\1", t, count=1, flags=re.M | re.I)
    for k, v in at.items():
        if k not in ("corner", "temp"):
            t, n = re.subn(rf"^(\s*\.param\b.*?\b{re.escape(k)}\s*=\s*)[^\s]+", lambda m, v=v: f"{m[1]}{v:.6g}", t, flags=re.M | re.I)
            if n != 1:
                raise Problem(f"The bench sets the parameter {k} {n} times; it has to stand there once.")
    t = SHOW.sub("", t)
    add = ([f".options seed={seed}"] if seed is not None else [])
    if not re.search(r"^\s*\.control\b", t, re.M | re.I):
        raise Problem("The bench has no .control block: put the analysis and its meas and print lines there.")
    return re.sub(r"^\s*\.control\b.*$", "\n".join([*add, ".control", *extra]).replace("\\", r"\\"), t, count=1, flags=re.M | re.I)


def raw(path):
    """The last plot of an ngspice raw file: {name: list of numbers}; complex values by their size, except those that are real by themselves. The bit of a bus is v(t[3]) here, though the file says v("t[3]")."""
    import numpy as np
    with open(path, "rb") as f:
        b = f.read()
    i = b.rindex(b"Binary:\n")
    h = b[:i].decode(errors="replace")
    h = h[h.rindex("Title:"):]
    nv, npt = int(re.search(r"No\. Variables:\s*(\d+)", h)[1]), int(re.search(r"No\. Points:\s*(\d+)", h)[1])
    names = [ln.split()[1] for ln in h[h.index("Variables:\n") + 11:].splitlines()[:nv]]
    if re.search(r"Flags:.*complex", h):
        a = np.frombuffer(b[i + 8:], dtype=np.complex128, count=nv * npt).reshape(npt, nv)
        a = np.where(np.abs(a.imag) <= 1e-12 * np.abs(a.real), a.real, np.abs(a))
    else:
        a = np.frombuffer(b[i + 8:], dtype=np.float64, count=nv * npt).reshape(npt, nv)
    return {n.lower().replace('"', ""): a[:, k].tolist() for k, n in enumerate(names)}


def run(project, t, waves=False, timeout=300, keep=True):
    """One run: {values: {name: number}, waves: {name: list}}. The same text gives the same answer from simulations/cache without running again, unless keep is False."""
    ng, kit = tools.need("ngspice"), project.kit
    model = next((os.path.join(d, kit.main) for d in kit.model_folders() if os.path.exists(os.path.join(d, kit.main))), None)
    if not model:
        raise Problem(f"The model file {kit.main} of {kit.title} was not found. Run: xsch.py doctor")
    key = hashlib.sha256(json.dumps([t, kit.spiceinit(), os.stat(model).st_size, tools.version("ngspice"), waves]).encode()).hexdigest()[:32]
    store = os.path.join(project.home, "simulations", "cache", key + ".json")
    if keep and os.path.exists(store):
        with open(store) as f:
            return json.load(f)
    with tempfile.TemporaryDirectory(prefix="xsch_") as w:
        for n, x in ((".spiceinit", kit.spiceinit()), ("t.cir", t)):
            with open(os.path.join(w, n), "w") as f:
                f.write(x)
        _, out = tools.run([ng, "-b", "t.cir"], timeout, w, project.env())
        o = {"values": {k.lower(): float(v) for k, v in VALUE.findall(out)}, "waves": {}, "text": out[-3000:]}
        for d, lines in DEVICE.findall(out):
            o["values"].update((f"@{d}[{k}]".lower(), float(v)) for k, v in re.findall(r"^\s+(\w+)\s+([-+]?\d\S*)\s*$", lines, re.M))
        if waves:
            fs = sorted((os.path.join(w, f) for f in os.listdir(w) if f.endswith(".raw")), key=os.path.getmtime)
            if not fs:
                raise Problem(f"The bench writes no raw file (a line 'write name.raw ...' at the end of its control block), so there are no curves to keep.\n{out[-800:]}")
            o["waves"] = raw(fs[-1])
    if keep and o["values"]:
        os.makedirs(os.path.dirname(store), exist_ok=True)
        with open(store + f".{os.getpid()}.{id(o)}", "w") as f:
            json.dump(o, f)
        os.replace(f.name, store)
    return o


def asked(dev):
    """The commands that print the inner values of these transistors. ngspice reads the first bracket of a name as the beginning of its parameter, so a device in a member of an array, x1[3].xm1, is not found by print:
    show finds it."""
    o = []
    for _, _, q in dev:
        d, want = next(iter(q.values())).rsplit("[", 1)[0].lstrip("@"), [v.rsplit("[", 1)[1].rstrip("]") for v in q.values()]
        o += [f"echo xsch_device {d}", f"show {d} : {' '.join(want)}", "echo xsch_end"] if "[" in d else [f"print {v}" for v in q.values()]
    return o


def transistors(t, cell, inst, kit):
    """[(path in the cell, model, {quantity: ngspice's name of it})] of every transistor of the cell, which stands in the bench as the instance inst."""
    return [(path, model, kit.op(f"{inst.lower()}.{path}", model)) for path, model, _, _ in netlist.flat(t, cell, kit) if " " not in model and kit.mos(model)]


def thin(w, n=400):
    """At most about n points of each curve, more where it bends."""
    names = list(w)
    x = w[names[0]]
    if len(x) <= n:
        return w
    from .sheet import thin as bends
    keep = set(range(0, len(x), max(1, len(x) // n)))
    for k in names[1:]:
        y = w[k]
        s = (max(y) - min(y)) or 1.0
        pts = [(1000.0 * i / len(x), 1000.0 * (v - min(y)) / s) for i, v in enumerate(y)]
        at = {p: i for i, p in enumerate(pts)}
        keep |= {at[p] for p in bends(pts, 1.0)}
    ids = sorted(keep | {len(x) - 1})
    return {k: [v[i] for i in ids] for k, v in w.items()}


def simulate(project, cell, jobs=None, keep=True, say=lambda s: None):
    """All runs of a cell. Writes results/<cell>.json and gives the record."""
    kit, s = project.kit, spec(project, cell)
    t, own = records.text(project, s["bench"]), records.text(project, cell)
    if not t or not own:
        raise Problem(f"There is no netlist of {s['bench'] if own else cell}. Run: xsch.py draw")
    cond, meas = s["conditions"], s["measures"]
    nom = nominal(t, kit, cond)
    combos = [{}]
    for k, vs in cond.items():
        combos = [{**c, k: v} for c in combos for v in vs]
    dev = transistors(own, cell, s["devices"], kit) if s.get("devices") else []
    if dev and not any(w[0].lower() == s["devices"].lower() for w in map(netlist.tokens, netlist.subckts(t)[None][2])):
        raise Problem(f"sim/{cell}.json: 'devices' has to name the instance of {cell} in the bench; there is no {s['devices']}.")
    ask = ["op", *asked(dev)] if dev else []
    limit, waves = s.get("timeout", 300), s.get("waves")
    name = lambda c: ", ".join(f"{v:g} {s['units'].get(k, '')}".strip() if isinstance(v, (int, float)) else str(v) for k, v in c.items())  # noqa: E731
    mm = s.get("mismatch")
    todo = [("nominal", nom, None)] + [("row", c, None) for c in combos] + [("chip", nom, n) for n in range(1, (mm or {}).get("runs", 0) + 1)]
    say(f"{len(todo)} runs with ngspice {tools.version('ngspice')}")

    def one(job):
        kind, at, seed = job
        return run(project, deck(t, kit, at, seed, ask if kind != "chip" else ()), kind == "nominal" and bool(waves), limit, keep)
    with concurrent.futures.ThreadPoolExecutor(jobs or max(1, (os.cpu_count() or 2) - 1)) as pool:
        out = list(pool.map(one, todo))
    if not any(o["values"] for o in out):
        raise Problem(f"ngspice gave no values. Its last lines:\n{out[0]['text'][-1500:]}")

    def ops(o):
        """{device: {id, gm, gds, vth, vdsat, vgs, vds, gmid}} of one run, sizes without signs."""
        r = {}
        for path, _, q in dev:
            v = {k: abs(o["values"][n.lower()]) for k, n in q.items() if n.lower() in o["values"]}
            r[path] = {**v, "gmid": v["gm"] / v["id"]} if v.get("id") and "gm" in v else v
        return r

    def values(o, which):
        r, op = {}, None
        for k, m in which.items():
            if m.get("from") == "saturation":
                op = op or ops(o)
                of = [m.get("of", "*")] if isinstance(m.get("of", "*"), str) else m["of"]
                room = [d["vds"] - d["vdsat"] for p, d in op.items() if "vds" in d and "vdsat" in d and any(fnmatch.fnmatchcase(p, w.lower()) for w in of)]
                r[k] = min(room) * m.get("scale", 1) if room else "fails"
            else:
                v = o["values"].get(m.get("name", k).lower())
                r[k] = "fails" if v is None else v * m.get("scale", 1)
        return r
    row = [{**at, **values(o, meas)} for (kind, at, _), o in zip(todo, out) if kind == "row"]
    first = values(out[0], meas)
    checks = {}
    for k, m in meas.items():
        checks[k] = judge(m, first[k], [(r[k], name({c: r[c] for c in cond})) for r in row])
    rec = {"bench": s["bench"], "nominal": name(nom), "units": s["units"], "conditions": cond, "checks": checks, "rows": row, "spec_mark": build.spec_mark(project, cell), "simulator": f"ngspice {tools.version('ngspice')}"}
    if mm:
        rec["chips"] = {}
        for k, m in mm["measures"].items():
            v = [values(o, {k: m})[k] for (kind, _, _), o in zip(todo, out) if kind == "chip"]
            good = [x for x in v if isinstance(x, float)]
            if len(good) < 2:
                raise Problem(f"The random chips gave no value {k}. Last lines of ngspice:\n{out[-1]['text'][-1000:]}")
            mean = sum(good) / len(good)
            sigma = math.sqrt(sum((x - mean) ** 2 for x in good) / (len(good) - 1))
            c = judge(m, None, [(abs(mean) + 3 * sigma, f"{len(v)} random chips, {name(nom)}")])
            c.update(runs=len(v), mean=mean, sigma=sigma, ok=c["ok"] and len(good) == len(v))
            checks[k], rec["chips"][k] = c, v
    if dev:
        rec["dev"] = ops(out[0])
        for at, o in [(at, o) for (kind, at, _), o in zip(todo, out) if kind == "row"]:
            for path, v in ops(o).items():
                d = rec["dev"][path]
                if "gmid" in v:
                    d["gmid_low"], d["gmid_high"] = min(d.get("gmid_low", v["gmid"]), v["gmid"]), max(d.get("gmid_high", v["gmid"]), v["gmid"])
                if "vds" in v and "vdsat" in v and v["vds"] - v["vdsat"] < d.get("room", 1e9):
                    d["room"], d["room_at"] = v["vds"] - v["vdsat"], name(at)
    if waves:
        rec["waves"] = {"nominal": pick(out[0]["waves"], waves["vectors"], waves.get("between"))}
        for k in waves.get("worst", ()):
            i = [n for n, (kind, at, _) in enumerate(todo) if kind == "row" and name(at) == checks[k]["at"]]
            if i:
                rec["waves"][k] = pick(run(project, deck(t, kit, todo[i[0]][1], None, ask), True, limit, keep)["waves"], waves["vectors"], waves.get("between"))
    lists = [f"{len(cond['corner'])} corners ({', '.join(cond['corner'])})"] + [f"{k.upper() if k != 'temp' else 'temperature'} {', '.join(f'{v:g}' for v in vs)} {s['units'].get(k, '')}".strip() for k, vs in cond.items() if k != "corner"]
    rec["head"] = f"{len(todo)} runs with ngspice {tools.version('ngspice')}: {'; '.join(lists)}{'; ' + str(mm['runs']) + ' random chips' if mm else ''}. Models of {kit.title}. Schematic level: without the wires of a layout." + (f" {s['note']}" if s.get("note") else "")
    records.save(project, cell, rec)
    return records.read(project, cell)


def pick(w, names, between=None):
    """The curves that a record keeps: the axis and the named vectors; between: only this part of the axis."""
    axis = next(iter(w))
    if between:
        i = [k for k, v in enumerate(w[axis]) if between[0] <= v <= between[1]]
        if not i:
            raise Problem(f"The raw file has no point between {between[0]:g} and {between[1]:g}; its axis runs from {w[axis][0]:g} to {w[axis][-1]:g}.")
        w = {k: v[i[0]:i[-1] + 1] for k, v in w.items()}
    gone = [n for n in names if n.lower() not in w]
    if gone:
        raise Problem(f"The raw file has no vector {', '.join(gone)}. It has: {', '.join(w)}")
    return thin({axis: w[axis], **{n: w[n.lower()] for n in names}})


def judge(m, nom, pairs):
    """One quantity against its limits. pairs: (value or 'fails', text of the condition). A value that is missing is a fault."""
    good = [(v, at) for v, at in pairs if isinstance(v, (int, float))]
    c = {"what": m["what"], "unit": m.get("unit", ""), "n": len(pairs), **{k: m[k] for k in ("min", "max", "format") if k in m}}
    if isinstance(nom, (int, float)):
        c["nominal"] = nom

    def room(v):
        r = ([(m["max"] - v) / (abs(m["max"]) or 1)] if "max" in m else []) + ([(v - m["min"]) / (abs(m["min"]) or 1)] if "min" in m else [])
        return min(r) if r else -abs(v)
    lost = [at for v, at in pairs if not isinstance(v, (int, float))]
    if lost or not good:
        return {**c, "worst": "fails", "at": lost[0] if lost else "", "ok": False, "low": None, "high": None}
    w, at = min(good, key=lambda p: room(p[0]))
    return {**c, "worst": w, "at": at, "low": min(v for v, _ in good), "high": max(v for v, _ in good), "ok": not ("max" in m and w > m["max"] or "min" in m and w < m["min"])}


def lines(rec):
    """The quantities of a record as lines for a terminal."""
    num = lambda v: "-" if v is None else v if isinstance(v, str) else sig(v, 4 if abs(v) >= 1000 else 3)  # noqa: E731
    return [f"{'  ' if c['ok'] else '! '}{c['what']:44s} nominal {num(c.get('nominal')):>8s}  worst {num(c['worst']):>8s} {c['unit']:5s} limit {records.limits(c) or '-':12s} at {c['at']}" for c in rec["checks"].values()]
