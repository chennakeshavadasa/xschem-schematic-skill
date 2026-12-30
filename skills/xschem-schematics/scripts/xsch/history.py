"""The history of every sheet: when it was changed, by whom, and what was done. It stands in a box under the title of the sheet, newest line first; all of it in history/<sheet>.txt, one line for a change.

Two ways lead into it:
  draw            writes a line when the circuit of a sheet is another one than before: what changed device by device, and the comment that is given with -m. Several draws before one commit stay one line
  Check and save  the button in the window of xschem (window.tcl): it checks the sheet, asks who did what, saves, and calls the command stamp, which writes the line and draws the box of the saved sheet anew

A line: time | who | what was done | fingerprint of the sheet's own circuit (its devices, sizes and connections, the code of a bench). A fingerprint that begins with = is that of a sheet saved by hand."""
import datetime
import hashlib
import os
import re
import subprocess

from . import netlist, records
from .layers import DEV, DOES, GREY, TEXT
from .texts import EM, LINE, wrap
from .tools import Problem

HEAD = "# time | who | what was done | fingerprint of the sheet's circuit. Newest last. Written by xsch.py draw and by the button Check and save\n"
SHOWN = 6                                                             # lines on the sheet


def zone(project):
    if project["zone"].upper() == "UTC":
        return datetime.timezone.utc
    try:
        import zoneinfo
        return zoneinfo.ZoneInfo(project["zone"])
    except Exception:
        raise Problem(f"The setting 'zone' of xsch.json, {project['zone']}, is no time zone that this machine knows. Examples: UTC, Europe/Berlin, Asia/Tokyo.") from None


def now(project):
    return datetime.datetime.now(zone(project)).strftime("%Y-%m-%d %H:%M")


def spoken(t):
    """2026-12-30 12:41 as it stands on a sheet: 30 Dec 2026, 12:41."""
    d, h = (t.split(" ") + [""])[:2]
    return records.day(d) + (f", {h}" if h else "")


def parse(t):
    out = []
    for ln in t.splitlines():
        w = [x.strip() for x in ln.split(" | ")]
        if not ln.startswith("#") and len(w) == 4:
            out.append(dict(t=w[0], by=w[1], what=w[2], fp=w[3]))
    return out


def entries(project, name):
    p = project.path("history", name + ".txt")
    if not os.path.exists(p):
        return []
    with open(p) as f:
        return parse(f.read())


def write(project, name, rows):
    from .build import put
    one = lambda x: re.sub(r"\s+", " ", x.replace("|", "/")).strip()  # noqa: E731
    put(project.path("history", name + ".txt"), HEAD + "".join(f"{one(r['t'])} | {one(r['by'])} | {one(r['what'])} | {r['fp']}\n" for r in rows))


# ---- what a sheet itself holds: its devices and blocks, not what stands inside the blocks ------------------------------------------------------
def own(t, name):
    """{name: (kind, nodes, parameters)} of the devices and blocks of one sheet from its netlist; for a bench also its settings, as one entry."""
    subs = netlist.subckts(t)
    cell = name.lower() in subs
    out = {}
    for ln in subs[name.lower() if cell else None][2]:
        w = netlist.tokens(ln)
        par = {k: v for k, v in (x.split("=", 1) for x in w if "=" in x) if (k, v) not in (("m", "1"), ("ng", "1"), ("nf", "1"), ("mult", "1")) and k != "mm_ok"}
        w = [x for x in w if "=" not in x]
        if w[0][0] in "xXmMqQdDaA":
            out[w[0]] = (w[-1], w[1:-1], par)
        else:
            out[w[0]] = (w[0][0].upper(), w[1:3], dict(value=" ".join(w[3:]), **par))
    if not cell:
        out["the bench's settings"] = ("code", [], dict(value=hashlib.md5("\n".join(netlist.settings(t)).encode()).hexdigest()[:8]))
    return out


def mark(t, name):
    return hashlib.md5(repr(sorted(own(t, name).items())).encode()).hexdigest()[:8]


def changes(a, b, most=5):
    """What makes circuit b out of circuit a, in words; an empty text when they are the same."""
    few = lambda q: ", ".join(q[:4]) + (f" and {len(q) - 4} more" if len(q) > 4 else "")  # noqa: E731
    label = dict(w="W", W="W", l="L", L="L", ng="fingers", nf="fingers", m="units", mult="units", value="")
    out, code = [], False
    for k in b:
        if k not in a or a[k] == b[k]:
            continue
        (ma, na, pa), (mb, nb, pb) = a[k], b[k]
        if mb == "code":
            code = True
            continue
        val = lambda q, p: q.get(p, "1" if label.get(p) in ("units", "fingers") else "none")  # noqa: E731
        said = [f"is now {mb}"] * (ma != mb) + [f"{label.get(p, p)} {val(pa, p)} to {val(pb, p)}".strip() for p in dict.fromkeys([*pa, *pb]) if pa.get(p) != pb.get(p)] + ["connected otherwise"] * (na != nb)
        out.append(f"{k} {', '.join(said)}")
    new, gone = [k for k in b if k not in a and b[k][0] != "code"], [k for k in a if k not in b and a[k][0] != "code"]
    text = out[:most] + ([f"{len(out) - most} more devices changed"] if len(out) > most else [])
    text += ([f"new: {few(new)}"] if new else []) + ([f"taken out: {few(gone)}"] if gone else []) + (["the bench's settings"] if code else [])
    return "; ".join(text)


def committed(project, path):
    """A file of the project as it stands in the last commit; None without git, and for a file that is not in it."""
    r = subprocess.run(["git", "-C", project.home, "show", f"HEAD:./{path}"], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def note(project, name, before, text, what="", who=""):
    """A line for a sheet that a program has drawn: when its circuit is another one, or when there is something to say. before: its netlist until now, or None. In a git repository a line that is not committed yet is written
    anew, not joined by a second one, and the changes are counted from the last commit."""
    rows, who = entries(project, name), who or project["authors"]
    done, base = len(rows), before                                    # the lines that stay as they are, and the circuit that the changes are counted from
    if committed(project, "xsch.json") is not None:
        done, base = len(parse(committed(project, f"history/{name}.txt") or "")), committed(project, f"netlists/{name}.spice")
    if done:
        diff = changes(own(base or before or text, name), own(text, name))
    elif rows and not committed(project, "xsch.json"):
        diff = changes(own(before or text, name), own(text, name))
    else:
        diff = f"{'First drawn' if base is None else 'Here the history begins'}: {len([k for k, v in own(text, name).items() if v[0] != 'code'])} devices and blocks"
    mine = [r for r in rows[done:] if r["by"] == who]
    what = what or (mine[-1]["what"].split(" (", 1)[0] if mine and " (" in mine[-1]["what"] else "")
    if not diff and not what:
        if mine and not mine[-1]["fp"].startswith("="):               # changed and changed back before the commit
            write(project, name, [r for r in rows if r is not mine[-1]])
        return
    line = dict(t=now(project), by=who, what=f"{what} ({diff})" if what and diff else what or diff[0].upper() + diff[1:], fp=mark(text, name))
    if mine:
        if (mine[-1]["what"], mine[-1]["fp"]) == (line["what"], line["fp"]):
            return
        rows = [r for r in rows if r is not mine[-1]]
    write(project, name, rows + [line])


def behind(project, name):
    """What is wrong with the history of a sheet, or an empty text: its circuit has changed without a line, or somebody has saved it in the window and its program does not know that yet."""
    rows, t = entries(project, name), records.text(project, name)
    if not rows:
        return f"{name} has no history yet. Run: xsch.py draw {name}"
    if rows[-1]["fp"].startswith("="):
        return f"{name} was saved in the window by {rows[-1]['by']}, {spoken(rows[-1]['t'])}: \"{rows[-1]['what']}\". Take the change into the program that draws the sheet, then: xsch.py draw {name} -m \"what was done\""
    return f'the circuit of {name} has changed since the last line of its history. Run: xsch.py draw {name} -m "what was done"' if t and rows[-1]["fp"] != mark(t, name) else ""


# ---- the box on the sheet -----------------------------------------------------------------------------------------------------------------------
def last(project, name):
    """When a sheet was edited last and by whom, for its title."""
    r = sorted(entries(project, name), key=lambda x: x["t"])           # of two in one minute the later line
    return f"{spoken(r[-1]['t'])}, by {r[-1]['by']}" if r else ""


def rows_of(project, name):
    """The lines for the box, newest first, and how many more there are. The last simulation stands among them: it comes from the recorded results, not from the file."""
    r = entries(project, name)
    d = None if name.startswith("tb_") else records.load(project, name)
    if d:
        lim = [c for c in d["checks"].values() if records.limits(c)]
        bad = [c["what"] for c in lim if not c["ok"]]
        said = f"{len(bad)} of {len(lim)} limits missed: {', '.join(bad[:2])}" if bad else f"all {len(lim)} limits met" if lim else "no limits set"
        r = r + [dict(t=d.get("time") or d["date"], by="simulation", what=f"Simulated from this drawing, {len(d['rows'])} conditions: {said}", fp="")]
    r = sorted(r, key=lambda x: x["t"])[::-1]
    return r[:SHOWN], len(r) - SHOWN


def box(s, x, y, w):
    """Draws the history of a sheet at this place; returns the lower edge, or y when there is none."""
    rows, more = rows_of(s.p, s.name)
    if not rows:
        return y
    size, a, b = 0.24, 150, 170
    lh = EM * size * LINE + 2
    text = [wrap(r["what"], size, w - a - b - 40)[:2] for r in rows]
    who = [wrap(r["by"], size, b - 12, True)[0].rstrip(",;") for r in rows]
    h = 34 + sum(map(len, text)) * lh + (lh if more > 0 else 0) + 6
    s.rect(x, y, x + w, y + h, GREY, tag="history")
    s.text(x + 14, y + 9, "History of this sheet", 0.27, GREY, True, tag="history")
    s.text(x + w - 14, y + 10, f"time: {s.p['zone']}, newest first", 0.22, GREY, align="r", tag="history")
    yy = y + 34
    for r, t, n in zip(rows, text, who):
        s.text(x + 14, yy, spoken(r["t"]), size, TEXT, tag="history")
        s.text(x + 14 + a, yy, n, size, DOES if r["by"] == "simulation" else DEV, True, tag="history")
        s.text(x + 14 + a + b, yy, "\n".join(t), size, TEXT, tag="history")
        yy += len(t) * lh
    if more > 0:
        s.text(x + 14, yy, f"{more} earlier: history/{s.name}.txt", 0.22, GREY, tag="history")
    s.regions.append(("history", s.name, x, y, x + w, y + h))
    return y + h


def stamp(project, file, who, what):
    """A sheet that was saved in xschem's window: the line into its history, and in the file its box and its last edit drawn anew."""
    from .sheet import Sheet
    file = os.path.abspath(file)
    ref = os.path.relpath(file, project.folder)[:-4]
    name = os.path.basename(ref)
    with open(file, errors="replace") as f:
        t = f.read()
    bare = re.sub(r"^[TB] .*xsch=(history|edited).*$", "", t, flags=re.M)
    write(project, name, entries(project, name) + [dict(t=now(project), by=who or project["authors"], what=what or "Checked and saved", fp="=" + hashlib.md5(bare.encode()).hexdigest()[:7])])
    frame = re.search(r"^B \d+ (\S+) (\S+) (\S+) (\S+) \{[^}]*\bxsch=history\b[^}]*\}$", t, re.M)
    if frame:
        x1, y1, x2, y2 = map(float, frame.groups())
        s = Sheet(name, os.path.dirname(ref), project)
        box(s, min(x1, x2), min(y1, y2), abs(x2 - x1))
        t = "".join(ln for ln in t.splitlines(True) if not re.search(r"\bxsch=history\b[^}]*\}$", ln.rstrip("\n"))).rstrip("\n") + "\n" + "\n".join(s.out) + "\n"
        t = re.sub(r"^T \{[^}]*\}(.*\bxsch=edited\b.*)$", lambda m: f"T {{{last(project, name)}}}{m[1]}", t, flags=re.M)
        with open(file, "w") as f:
            f.write(t)
    return bool(frame)
