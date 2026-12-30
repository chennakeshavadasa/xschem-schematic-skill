#!/usr/bin/env python3
"""Schematics in xschem, drawn by programs: draw, check, picture, simulate, compare. Run it with --help, or with doctor to see what is installed."""
import argparse
import json
import os
import signal
import sys

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, HERE)
from xsch import Problem, Project, __version__, tools  # noqa: E402


def names(refs):
    """cells/ota5t.sch or ota5t: both name the same sheet."""
    return [r[:-4] if r.endswith(".sch") else r for r in refs]


def doctor(a):
    from xsch import doctor as d
    p = Project(a.project) if os.path.exists(os.path.join(a.project, "xsch.json")) else None
    rows = d.look(p)
    ok = all(r[1] is not False for r in rows)
    text = [f"{'ok     ' if r[1] else 'MISSING' if r[1] is False else 'without'}  {r[0]:24s} {r[2]}" + (f"\n           {r[3]}" if r[3] else "") for r in rows]
    return dict(ok=ok, found=[dict(what=r[0], ok=r[1], found=r[2], todo=r[3]) for r in rows]), "\n".join(text + ["", "Everything that is needed is there." if ok else "Something that is needed is missing: see the lines marked MISSING."])


def init(a):
    from xsch import starter
    done = starter.init(a.folder, a.pdk, a.authors, a.force)
    return dict(ok=True, folder=os.path.abspath(a.folder), written=done), "\n".join([f"-> {os.path.join(a.folder, f)}" for f in done] or ["nothing to do: every file is there"])


def kinds(a):
    k = Project(a.project).kit
    o = [dict(kind=n, symbol=v.ref, mos=v.mos, pins=sorted(v.pins) or None) for n, v in k.kinds.items()]
    head = f"{k.title}: a transistor gets w (um, all fingers of one unit), l (um), ng (fingers of one unit), m (equal units). One finger at most {k.finger_um:g} um."
    return dict(ok=True, kit=k.name, title=k.title, kinds=o, gates=k.gate_file or None, corners=list(k.corners), vdd=k.vdd, finger_um=k.finger_um), "\n".join([head] + [f"  {x['kind']:10s} {x['symbol']}" for x in o] + ([f"  gates      s.gate(kind, name, x, y, vdd, vss): {k.gate_file}"] if k.gate_file else []))


def symbols(a):
    p = Project(a.project)
    o, seen = [], set()
    for d in p.folders():
        for top, dirs, fs in os.walk(d):
            dirs.sort()
            for f in sorted(fs):
                ref = os.path.relpath(os.path.join(top, f), d)
                if f.endswith(".sym") and (not a.word or a.word.lower() in ref.lower()) and os.path.realpath(os.path.join(top, f)) not in seen:
                    seen.add(os.path.realpath(os.path.join(top, f)))
                    o.append(dict(symbol=ref, of=p.owner(ref)))
    more = len(o) - a.limit
    return dict(ok=True, symbols=o[:a.limit], more=max(0, more)), "\n".join([f"{x['of'] or '-':8s} {x['symbol']}" for x in o[:a.limit]] + ([f"... and {more} more: give a word, or --limit N"] if more > 0 else []) or ["none"])


def symbol(a):
    p = Project(a.project)
    k = p.kit.kinds.get(a.ref)
    s = p.symbol(k.ref if k else a.ref)
    xs, ys = [v for ln in s.lines for v in ln[::2]] or [0], [v for ln in s.lines for v in ln[1::2]] or [0]
    d = dict(ok=True, symbol=k.ref if k else a.ref, type=s.type, pins={n: dict(x=x, y=y, dir=s.ways[n]) for n, (x, y) in s.pins.items()}, parameters=s.template, box=[min(xs), min(ys), max(xs), max(ys)], file=s.path)
    if k and k.pins:
        d["names in a program"] = {a: b for a, b in k.pins.items()}
    return d, "\n".join([f"{d['symbol']} ({s.type}), box {d['box']}"] + [f"  pin {n:10s} at ({x:g}, {y:g})  {s.ways[n]}" for n, (x, y) in s.pins.items()] + [f"  {n} = {v}" for n, v in s.template.items()])


def rules(a):
    from xsch import check
    o = [dict(rule=k, means=v[0], repair=v[1]) for k, v in check.RULES.items()]
    return dict(ok=True, rules=o), "\n".join(f"{x['rule']:18s} {x['means']}\n{'':18s} repair: {x['repair']}" for x in o)


def draw(a):
    from xsch import build
    p = Project(a.project)
    bad, out = [], []
    for P in build.programs(p, names(a.names)):
        bad += build.build(p, P, a.message, a.by, names(a.names))
        out += [r + ".sch" for r in P.sheets] + list(P.symbols)
        if a.pictures:
            out += [os.path.relpath(build.picture(p, r), p.folder) for r in P.sheets if build.pictured(p, r) != build.stamp(p, r)]
    return dict(ok=not bad, files=out, no_room=bad), "\n".join([f"-> {f}" for f in out] + [f"! {b}" for b in bad])


def picture(a):
    from xsch import build
    p = Project(a.project)
    if a.part and (not a.out or len(a.names) != 1):
        raise Problem("--part needs the name of one sheet and the file to write (--out): pictures/ holds whole sheets only.")
    o = [build.picture(p, r, a.out if a.out else None, a.scale, a.part) for r, _ in build.sheets(p, a.names) if a.force or a.out or build.pictured(p, r) != build.stamp(p, r) or a.scale != 2]
    return dict(ok=True, pictures=o), "\n".join([f"-> {f}" for f in o] or ["every picture is of today"])


def check(a):
    from xsch import check as c
    p = Project(a.project)
    found, n = c.check(p, a.names)
    bad = [f for f in found if not f.reason]
    text = [f"{f.where}: {f.text}  [{f.rule}]" + (f"\n    repair: {c.RULES[f.rule][1]}" if a.verbose else "") for f in bad] + [f"accepted: {f.where}: {f.text}  [{f.rule}] because {f.reason}" for f in found if f.reason]
    return dict(ok=not bad, sheets=n, findings=[f.show() for f in bad], accepted=[f.show() for f in found if f.reason]), "\n".join(text + [f"{n} sheet{'s' * (n != 1)}, {len(bad)} finding{'s' * (len(bad) != 1)}"])


def netlist(a):
    from xsch import records
    p = Project(a.project)
    n = os.path.basename(names([a.name])[0])
    t = records.text(p, n)
    if not t:
        raise Problem(f"There is no netlist of {n}. Run: xsch.py draw {n}")
    return dict(ok=True, file=p.path("netlists", n + ".spice"), text=t), t


def compare(a):
    from xsch import lvs, netlist as N
    p = Project(a.project)
    t = []
    for f in (a.drawn, a.reference):
        q = f if os.path.exists(f) else p.path(f)
        if not os.path.exists(q):
            raise Problem(f"There is no file {f}")
        with open(q) as g:
            t.append(g.read())
    cell = a.cell or next((k for k in N.subckts(t[1]) if k and k in N.subckts(t[0])), None)
    if not cell and any(k for x in t for k in N.subckts(x)):
        raise Problem("The two netlists have no block of the same name: say which one with --cell.")
    bad = lvs.differences(*t, cell, p.kit)
    return dict(ok=not bad, cell=cell, differences=bad), "\n".join(bad or [f"{cell or 'the two netlists'}: the same circuit"])


def fingerprint(a):
    from xsch import netlist as N, records
    p = Project(a.project)
    n = os.path.basename(names([a.name])[0])
    t = records.text(p, n)
    if not t:
        raise Problem(f"There is no netlist of {n}. Run: xsch.py draw {n}")
    bench = n.lower() not in N.subckts(t)
    m = N.of_bench(t, p.kit) if bench else N.of_cell(t, n, p.kit)
    d = dict(ok=True, name=n, sort="bench" if bench else "cell", mark=m, devices=N.models(t, None if bench else n, p.kit))
    old = None if bench else records.read(p, n)
    if old:
        d["results"] = records.misfit(p, n, old) or "belong to this circuit"
    return d, f"{m}  {n} ({d['sort']})" + (f"\nresults/{n}.json: {d['results']}" if old else "")


def simulate(a):
    from xsch import build, records, sim
    p = Project(a.project)
    P = build.programs(p, [a.cell])
    for x in P:
        build.build(p, x)
    rec = sim.simulate(p, a.cell, a.jobs, not a.fresh, say=lambda s: print(s, file=sys.stderr))
    for x in P:
        build.build(p, x)
    ok = all(c["ok"] for c in rec["checks"].values())
    return dict(ok=ok, file=p.path("results", a.cell + ".json"), table=records.markdown(rec), **records.rows(rec)), "\n".join([rec["head"], *sim.lines(rec), f"-> results/{a.cell}.json; the sheet shows these numbers now"])


def table(a):
    from xsch import records
    p = Project(a.project)
    d = records.read(p, a.cell)
    if not d:
        raise Problem(f"There are no recorded results of {a.cell}. Run: xsch.py simulate {a.cell}")
    why = records.misfit(p, a.cell, d)
    return dict(ok=not why, stale=why or None, table=records.markdown(d), **records.rows(d)), (f"NOT VALID ANY MORE: {why}\n\n" if why else "") + records.markdown(d)


def window(a):
    from xsch import build, window as w
    p = Project(a.project)
    ref = build.sheets(p, [a.name])[0][0]
    out = os.path.abspath(a.out or p.path("pictures", os.path.basename(ref) + "_window.png"))
    if not os.path.exists(p.path(ref + ".sch")):
        raise Problem(f"There is no {ref}.sch yet. Run: xsch.py draw")
    r = w.press(p, ref + ".sch", out, a.wait, clean_env=a.clean)
    return r, (f"ok: xschem wrote {r['netlist']} and ngspice {r['raw']} in {r['seconds']} s" if r["ok"] else f"FAILED: netlist {r['netlist'] or 'not written'}, raw file {r['raw'] or 'not written'}\n{r['text']}") + f"\n-> {out}"


def history(a):
    from xsch import history as h
    p = Project(a.project)
    n = os.path.basename(names([a.name])[0])
    r = h.entries(p, n)
    if not r:
        raise Problem(h.behind(p, n))
    why = h.behind(p, n)
    return dict(ok=not why, sheet=n, lines=r, behind=why or None), "\n".join([f"{x['t']}  {x['by']}: {x['what']}" for x in r] + ([why] if why else []))


def stamp(a):
    from xsch import check as c, history as h
    p = Project(a.project)
    if not os.path.isfile(a.file):
        raise Problem(f"There is no file {a.file}")
    drawn = h.stamp(p, a.file, a.by, a.what)
    found = [f for f in c.check(p, [os.path.abspath(a.file)])[0] if not f.reason]
    return dict(ok=True, box=drawn, findings=[f.show() for f in found]), "\n".join(f"{f.text}  [{f.rule}]\n    repair: {c.RULES[f.rule][1]}" for f in found)


def curves(a):
    from xsch import rawfile
    if not os.path.isfile(a.file):
        raise Problem(f"There is no file {a.file}")
    have = rawfile.head(a.file)
    return dict(ok=True, signals=have[0], points=have[1]), rawfile.text(a.file, a.signals, a.bins) if a.signals else "\n".join(have[0][1:])


def carry(a):
    from xsch import carry as c
    done, left = c.carry(Project(a.project), a.pins)
    return dict(ok=not left, carried=done, left=left), "\n".join([f"carried over: {', '.join(done) or 'nothing'}"] + left)


def current(a):
    from xsch import build
    bad = build.current(Project(a.project), names(a.names))
    return dict(ok=not bad, old=bad), "\n".join(bad or ["every sheet, netlist, picture and result is current"])


def parser():
    ap = argparse.ArgumentParser(prog="xsch.py", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--project", default=".", help="folder of the project (it has a file xsch.json); default: here")
    ap.add_argument("--json", action="store_true", help="answer as JSON")
    ap.add_argument("--version", action="version", version=__version__)
    sub = ap.add_subparsers(dest="command", required=True, metavar="COMMAND")

    def add(f, text, *args, name=None):
        s = sub.add_parser(name or f.__name__, help=text, description=text)
        s.set_defaults(run=f)
        s.add_argument("--json", action="store_true", default=argparse.SUPPRESS, help=argparse.SUPPRESS)
        s.add_argument("--project", default=argparse.SUPPRESS, help=argparse.SUPPRESS)
        for flags, kw in args:
            s.add_argument(*flags, **kw)
    A = lambda *f, **k: (f, k)  # noqa: E731
    add(doctor, "what is installed, what is missing, how to get it")
    add(init, "make a project, or complete one", A("folder", nargs="?", default="."), A("--pdk", help="ihp-sg13g2, sky130A, gf180mcuD"), A("--authors", help="stands in the title of every sheet"), A("--force", action="store_true", help="write xschemrc and .spiceinit again"))
    add(kinds, "devices that a drawing program can ask for")
    add(symbols, "symbol files of the project, the kit and xschem", A("word", nargs="?", default="", help="only those with this word"), A("--limit", type=int, default=60))
    add(symbol, "pins, parameters and box of one symbol", A("ref", help="a symbol file or a kind"))
    add(rules, "every rule of the check and how to repair a fault")
    add(draw, "sheets, symbols and netlists from the drawing programs", A("names", nargs="*"), A("--pictures", action="store_true", help="also the pictures that are old"), A("-m", "--message", default="", help="what was done: stands in the history of the sheets whose circuit has changed"), A("--by", default="", help="who did it; default: the authors of the project"))
    add(check, "the drawing, the symbols, the devices and the circuit against the rules", A("names", nargs="*", help="names of sheets, or any .sch file"), A("-v", "--verbose", action="store_true", help="with the repair of every fault"))
    add(picture, "PNG of a sheet, drawn by xschem's own window", A("names", nargs="*"), A("--out", help="file to write"), A("--scale", type=int, default=2, help="dots for one unit"), A("--part", type=float, nargs=4, metavar=("X1", "Y1", "X2", "Y2"), help="only this part of the sheet, in its own units; with --out"), A("--force", action="store_true", help="also those that are of today"))
    add(netlist, "the netlist that xschem wrote", A("name"))
    add(compare, "are two netlists the same circuit?", A("drawn"), A("reference"), A("--cell", help="name of the block"))
    add(fingerprint, "the mark of a circuit, and whether its results still belong to it", A("name"))
    add(simulate, "the bench of a cell at every condition; the numbers go to the sheet", A("cell"), A("--jobs", type=int, help="runs side by side; default: the number of cores minus one"), A("--fresh", action="store_true", help="run again what has run before"))
    add(table, "the recorded values as a markdown table", A("cell"))
    add(window, "open a bench in the real window, press Netlist and Simulate, photograph", A("name"), A("--out"), A("--wait", type=float, default=60, help="seconds"), A("--clean", action="store_true", help="with only HOME, PATH and PDK_ROOT set"))
    add(history, "when a sheet was changed, by whom, and what was done", A("name"))
    add(stamp, "a line in the history of a sheet that was saved in the window (the button Check and save calls this)", A("file"), A("--by", default=""), A("--what", default=""))
    add(curves, "the signals of a raw file of ngspice, or some of them made small for the viewer in the window", A("file"), A("signals", nargs="*"), A("--bins", type=int, default=4000, help="pieces of the axis, each with its lowest and highest value"))
    add(carry, "take results over to a cell that has only got new pins; proven from the netlists", A("pins", nargs="+", metavar="CELL:PIN"))
    add(current, "is every file what its program draws today?", A("names", nargs="*"))
    return ap


def main():
    a = parser().parse_args()
    for s in (signal.SIGINT, signal.SIGTERM):
        signal.signal(s, tools.end)
    try:
        d, text = a.run(a)
    except Problem as e:
        d, text = dict(ok=False, problem=str(e)), None
        if not a.json:
            sys.exit(f"xsch: {e}")
    print(json.dumps(d, indent=1) if a.json else text)
    sys.exit(0 if d["ok"] else 1)


if __name__ == "__main__":
    main()
