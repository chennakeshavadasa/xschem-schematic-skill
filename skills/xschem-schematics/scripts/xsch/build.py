"""Draws the sheets of a project: symbols and sheets, the netlists that xschem writes from them, and a picture of every sheet.

A sheet shows its recorded results only while they belong to its circuit and its bench; so it is drawn, turned into a netlist, and drawn once more with the results that fit."""
import filecmp
import glob
import hashlib
import os
import re
import shutil
import sys
import tempfile
import types

from . import history, netlist, records, tools, window
from .geometry import Drawing
from .project import Project, use
from .tools import Problem

COPY = ("cells", "netlists", "results", "reference", "history", "waves")


def put(path, t):
    """Writes a file only when it changes, so that its date says when it did. Returns whether it did."""
    if os.path.exists(path):
        with open(path) as f:
            if f.read() == t:
                return False
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(t)
    return True


class Program:
    """A drawing program (programs/<name>.py) or a description (programs/<name>.json).

    sheets     {"cells/ota5t": function that gives a Sheet}
    symbols    {"cells/ota5t.sym": function that gives the text of the file}
    reference  {"ota5t": file of a netlist to compare the drawn one with}
    accept     [(rule, pattern of the finding's text, reason)]: rules that are broken on purpose
    deviate    {"ota5t": [(device, parameter, drawn value, value of the reference)]}: listed differences from the reference"""
    def __init__(self, project, path):
        self.path, self.file = path, os.path.basename(path)
        self.name = self.file.rsplit(".", 1)[0]
        use(project)
        if path.endswith(".json"):
            from . import describe
            self.sheets, self.symbols, self.reference, self.accept, self.deviate = describe.program(project, path)
            return
        folder = os.path.dirname(path)
        if folder not in sys.path:
            sys.path.insert(0, folder)
        M = types.ModuleType("xsch_program_" + hashlib.md5(f"{project.home} {path}".encode()).hexdigest()[:12])
        M.__file__ = path
        with open(path) as f:                                         # not by Python's import: its cache goes by the second and the size of a file, so a size that is changed twice in a second would be drawn as it was
            exec(compile(f.read(), path, "exec"), M.__dict__)
        self.sheets, self.symbols = getattr(M, "SHEETS", {}), getattr(M, "SYMBOLS", {})
        self.reference, self.accept, self.deviate = getattr(M, "REFERENCE", {}), getattr(M, "ACCEPT", []), getattr(M, "DEVIATE", {})
        if not self.sheets and not self.symbols:
            self.sheets = {}                                          # a helper that other programs import


def programs(project, names=()):
    """The programs of a project; names: only those that have this name or draw a sheet of this name."""
    fs = sorted(f for e in ("py", "json") for f in glob.glob(os.path.join(project.programs, "*." + e)) if not os.path.basename(f).startswith("_"))
    if not fs:
        raise Problem(f"There is no drawing program in {project.programs}. Write one (references/kit.md), or copy one from the examples.")
    every = [Program(project, f) for f in fs]
    if not names:
        return [p for p in every if p.sheets or p.symbols]
    hit = [p for p in every if p.name in names or any(n in (r, os.path.basename(r)) for r in [*p.sheets, *p.symbols] for n in names)]
    if not hit:
        raise Problem(f"No program draws {', '.join(names)}. There are: {', '.join(sorted({os.path.basename(r) for p in every for r in p.sheets}))}")
    return hit


def sheets(project, wanted=()):
    """[(sheet, its program)]: all sheets of the programs, or those that are named. A .sch file that no program draws is taken as it is; its program is None."""
    here = lambda n: os.path.relpath(os.path.abspath(n), project.folder) if os.path.exists(n) else n if os.path.exists(project.path(n)) else None  # noqa: E731
    free = [here(n)[:-4] for n in wanted if n.endswith(".sch") and here(n)]
    try:
        every = [(r, P) for P in programs(project) for r in P.sheets]
    except Problem:
        if not free:
            raise
        every = []
    short = [n[:-4] if n.endswith(".sch") else n for n in wanted]
    own = [(r, P) for r, P in every if not wanted or r in free or any(n in (r, os.path.basename(r)) for n in short)]
    out = own + [(f, None) for f in dict.fromkeys(free) if f not in [r for r, _ in own]]
    if not out:
        raise Problem(f"There is no sheet {', '.join(wanted)}. There are: {', '.join(r for r, _ in every) or 'none'}")
    return out


def draw(project, P):
    """Writes the symbols and sheets of one program. Returns what found no room."""
    use(project)
    project.program = P.file
    for ref, f in P.symbols.items():
        put(project.path(ref), f())
    bad = []
    for ref, f in P.sheets.items():
        s = f()
        if s.ref != ref:
            raise Problem(f"{P.file}: SHEETS names {ref}, but its function draws {s.ref}")
        put(project.path(ref + ".sch"), s.write())
        curves = s.data()
        if curves:
            put(project.path("waves", s.name + ".txt"), curves)
        bad += [f"{ref}: {b}" for b in s.bad + [t for _, t in s.wrong]]
    return bad


def write_netlist(project, ref):
    """Lets xschem write the netlist of a sheet, a cell as a block with its pins, and keeps it as netlists/<name>.spice. Returns what xschem itself finds on the sheet and on those below it: shorted nets, nets that nothing
    drives, open nets. It says so only when it is asked."""
    name = os.path.basename(ref)
    rc = project.path("xschemrc")
    if not os.path.exists(rc):
        raise Problem(f"{project.folder} has no xschemrc. Write it: xsch.py init {project.home}")
    with tempfile.TemporaryDirectory(prefix="xsch_") as tmp:
        tcl = f"set top_is_subckt {int(not project.is_bench(ref))}; set netlist_dir {{{tmp}}}; set say [xschem netlist -messages]; set f [open {{{tmp}/said}} w]; puts $f $say; close $f; exit"
        code, out = tools.run([tools.need("xschem"), "-x", "-q", "--rcfile", rc, "--command", tcl, ref + ".sch"], 120, project.folder, project.env())
        f = os.path.join(tmp, name + ".spice")
        bad = [ln.strip() for ln in out.splitlines() if re.search(r"rror|not found|undefined|unconnected|shorted|MISSING", ln)]
        if code or bad or not os.path.exists(f):
            raise Problem(f"xschem could not write the netlist of {ref}: {'; '.join(bad[:5]) or out[-400:]}")
        with open(f) as g:
            t = g.read()
        with open(os.path.join(tmp, "said"), errors="replace") as g:
            said = g.read()
    if "IS MISSING" in t:
        raise Problem(f"{ref}: a symbol was not found by xschem: {'; '.join(ln for ln in t.splitlines() if 'IS MISSING' in ln)[:300]}")
    put(project.path("netlists", name + ".spice"), netlist.clean(t, name, ref))
    out, at = [], ref
    for ln in said.splitlines():
        m = re.match(r"-+(/.*)\.sch\s*$", ln)
        at = os.path.relpath(m[1], project.folder) if m else at
        if re.match(r"\s*(Error|Warning):", ln):
            out.append(f"{at}: xschem says {ln.strip()}")
    return list(dict.fromkeys(out))


def build(project, P, what="", who="", names=()):
    """Sheets, netlists, a line in the history of every sheet whose circuit has changed, sheets with the results that fit. Returns what found no room, and what xschem says about the nets. what, who: the comment for the history
    and its author; where no circuit has changed, the comment goes to the sheets in names."""
    before = {ref: records.text(project, os.path.basename(ref)) for ref in P.sheets}
    draw(project, P)
    said = [x for ref in P.sheets for x in write_netlist(project, ref)]
    now = {ref: records.text(project, os.path.basename(ref)) for ref in P.sheets}
    old = [ref for ref in P.sheets if history.behind(project, os.path.basename(ref))]
    for ref in P.sheets:
        n = os.path.basename(ref)
        history.note(project, n, before[ref], now[ref], what if ref in old or not old and (ref in names or n in names) else "", who)
    if project.folder == project.home:                                # where the buttons in the window find this program
        put(project.path("simulations", ".tool"), os.path.join(os.path.dirname(os.path.dirname(os.path.realpath(__file__))), "xsch.py") + "\n")
    return draw(project, P) + list(dict.fromkeys(said))


# ---- pictures ---------------------------------------------------------------------------------------------------------------------------------
def stamp(project, ref):
    """What a picture was made from: the sheet and the symbols on it."""
    with open(project.path(ref + ".sch")) as f:
        t = f.read()
    for s in sorted(set(re.findall(r"^C \{(.*?)\}", t, re.M))):
        with open(project.find(s), errors="replace") as f:
            t += f.read()
    return hashlib.sha256(t.encode()).hexdigest()[:16]


def pictured(project, ref):
    """The stamp inside the picture of a sheet, or None."""
    from PIL import Image
    p = project.path("pictures", os.path.basename(ref) + ".png")
    if not os.path.exists(p):
        return None
    with Image.open(p) as im:
        return im.text.get("sheet")


def paint(im, colours):
    """The picture in the window's own colours, each in eight steps to its background (the edges of lines and letters): a small file, and every colour stays what it is."""
    import numpy as np
    from PIL import Image
    c = np.array([[int(h[i:i + 2], 16) for i in (1, 3, 5)] for h in dict.fromkeys(colours)])[:28]
    pal = np.unique(np.concatenate([np.rint(c[0] + (c - c[0]) * k / 8) for k in range(9)]), axis=0).astype(int)
    a = np.asarray(im.convert("RGB")).astype(int)
    seen, at = np.unique(a[..., 0] << 16 | a[..., 1] << 8 | a[..., 2], return_inverse=True)
    rgb = np.stack([seen >> 16, seen >> 8 & 255, seen & 255], 1)
    near = np.array([np.argmin(((pal - v) ** 2).sum(1)) for v in rgb], dtype=np.uint8)
    o = Image.fromarray(near[at].reshape(a.shape[:2]), "P")
    o.putpalette([int(v) for v in pal.ravel()])
    return o


def picture(project, ref, out=None, scale=2, part=None):
    """pictures/<name>.png: what xschem's window shows, drawn by the window itself (its own function to print a picture), two dots for a unit. The stamp of the sheet stands inside the file. Works for any .sch file. part:
    only this rectangle of the sheet (x1, y1, x2, y2)."""
    from PIL import Image, PngImagePlugin
    file = ref if ref.endswith(".sch") else ref + ".sch"
    d = Drawing(project, project.path(file))
    x1, y1, x2, y2 = d.box()
    x1, y1, x2, y2 = int(min(x1 - 20, 0 if x1 > 0 else x1 - 20)), int(min(y1 - 20, 0 if y1 > 0 else y1 - 20)), int(x2) + 20, int(y2) + 20
    if part:
        x1, x2, y1, y2 = *sorted(map(round, part[::2])), *sorted(map(round, part[1::2]))
        if x1 == x2 or y1 == y2:
            raise Problem(f"The part {part} has no area: give x1 y1 x2 y2.")
    w, h = x2 - x1, y2 - y1
    out = out or project.path("pictures", os.path.basename(file)[:-4] + ".png")
    with tempfile.TemporaryDirectory(prefix="xsch_") as tmp:
        png, col = os.path.join(tmp, "s.png"), os.path.join(tmp, "colours")
        said = window.command(project, f"xschem print png {{{png}}} {scale * w} {scale * h} {x1} {y1} {x2} {y2}; set f [open {{{col}}} w]; puts $f [expr {{$dark_colorscheme ? $dark_colors : $light_colors}}]; close $f", file)
        if not os.path.exists(png) or not os.path.exists(col):
            raise Problem(f"xschem drew no picture of {ref}: {said[-400:]}")
        with open(col) as f:
            im = paint(Image.open(png), re.findall(r"#[0-9a-fA-F]{6}", f.read()))
        info = PngImagePlugin.PngInfo()
        info.add_text("sheet", stamp(project, file[:-4]))
        os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
        im.save(out, optimize=True, pnginfo=info)
    return out


# ---- is everything current? ---------------------------------------------------------------------------------------------------------------------
def current(project, names=()):
    """Builds in a copy and compares: what is not what its program draws today, which results do not belong to their circuit any more, which picture is old. Returns the list; empty means that everything is current."""
    from . import starter
    bad, P = [], programs(project, names)
    with tempfile.TemporaryDirectory(prefix="xsch_") as tmp:
        copy = Project(project.home, out=tmp)
        for d in sorted({r.split("/")[0] for p in P for r in [*p.sheets, *p.symbols]} | set(COPY)):
            if os.path.isdir(project.path(d)):
                shutil.copytree(project.path(d), os.path.join(tmp, d))
        for f in ("xschemrc", "window.tcl", "values.sym"):
            if os.path.exists(project.path(f)):
                shutil.copy(project.path(f), tmp)
        for p in programs(copy, names):
            bad += build(copy, p)
            for f in [*(r + ".sch" for r in p.sheets), *p.symbols, *(f"{d}/{os.path.basename(r)}.{e}" for r in p.sheets for d, e in (("netlists", "spice"), ("waves", "txt")))]:
                a, b = project.path(f), os.path.join(tmp, f)
                if f.startswith("waves/") and not os.path.exists(a) and not os.path.exists(b):
                    continue                                          # a sheet without plots
                if not os.path.exists(a) or not os.path.exists(b) or not filecmp.cmp(a, b, False):
                    bad.append(f"{f} is not what {p.file} draws today. Run: xsch.py draw")
    use(project)
    for p in P:
        for ref in p.sheets:
            n = os.path.basename(ref)
            bad += [history.behind(project, n)] if history.behind(project, n) else []
            if os.path.exists(project.path(ref + ".sch")) and pictured(project, ref) != stamp(project, ref):
                bad.append(f"pictures/{n}.png is not a picture of the sheet of today. Run: xsch.py picture {n}")
            d = None if project.is_bench(ref) else records.read(project, n)
            if d and records.misfit(project, n, d):
                bad.append(f"results/{n}.json: {records.misfit(project, n, d)}. Run: xsch.py simulate {n}")
            elif d and d.get("spec_mark") and d["spec_mark"] != spec_mark(project, n):
                bad.append(f"results/{n}.json: sim/{n}.json asks for something else today. Run: xsch.py simulate {n}")
    return bad + starter.old(project)


def spec_mark(project, cell):
    """Fingerprint of what a cell's simulation asks for (sim/<cell>.json)."""
    import json
    p = os.path.join(project.home, "sim", cell + ".json")
    if not os.path.exists(p):
        return ""
    with open(p) as f:
        return hashlib.sha256(json.dumps(json.load(f), sort_keys=True).encode()).hexdigest()[:12]
