"""What a drawn sheet looks like, read back from its .sch file: wires, the pins and strokes of every placed symbol, and the box of every text, those of the symbols included."""
import re

from .symfile import turn
from .texts import EM, LOWER, attributes, height, records, unesc, width
from .values import computed


class Text:
    def __init__(self, t, x, y, size, attr, rot=0, right=False, owner=""):
        self.t, self.owner, self.size, self.layer = t, owner, size, int((re.search(r"layer=(\d+)", attr) or [0, 0])[1])
        self.tag = (re.search(r"xsch=(\w+)", attr) or [0, ""])[1]
        lines = t.split("\n")
        w = max(map(len, lines)) * EM * size * 0.602 if "font=Monospace" in attr else width(t, size, "weight=bold" in attr)
        h = height(t, size)
        dx = -w / 2 if "hcenter=true" in attr else -w if right else 0
        dy = -h / 2 if "vcenter=true" in attr else 0
        top, bot = 0.14 * EM * size, h - LOWER * EM * size * (not re.search(r"[gpqyj_{}()|,;/]", lines[-1]))
        self.box = (x + dx, y + dy + top, x + dx + w, y + dy + bot) if rot % 2 == 0 else (x + dy + top, y - w - dx, x + dy + bot, y - dx)      # rotation 3: written upwards


class Instance:
    """A placed symbol. sym is None when its file was not found: that is what the window shows as MISSING SYMBOL."""
    def __init__(self, project, ref, x, y, rot, flip, attr):
        self.ref, self.x, self.y, self.rot, self.flip = ref, x, y, rot, flip
        self.sym = project.symbol(ref) if project.find(ref, False) else None
        self.a = {**(self.sym.template if self.sym else {}), **attributes(attr)}
        at = lambda px, py: tuple(round(a + b, 3) for a, b in zip((x, y), turn(rot, flip, px, py)))  # noqa: E731
        self.pins = {n: at(*p) for n, p in self.sym.pins.items()} if self.sym else {}
        self.lines = [(*at(a, b), *at(c, d)) for a, b, c, d in self.sym.lines] if self.sym else []
        xs, ys = [v for ln in self.lines for v in ln[::2]] or [x], [v for ln in self.lines for v in ln[1::2]] or [y]
        self.box = min(xs), min(ys), max(xs), max(ys)
        self.name = self.a.get("name", "?")
        self.texts = []
        for n, (t, tx, ty, r, f, size, ta) in enumerate(self.sym.texts if self.sym and self.a.get("hide_texts") != "true" else ()):
            s, size, way = self.show(t), float(self.a.get(f"text_size_{n}", size)), (r + rot) % 4
            if s.strip() and "hide=" not in ta:
                px, py = turn(rot, flip, tx, ty)
                if way == 2:                                          # xschem keeps letters upright: the line's top is then below its place
                    py -= EM * size
                self.texts.append(Text(s, x + px, y + py, size, ta, 0 if way == 2 else way, bool(f) ^ bool(flip) ^ (way == 2), self.name))

    def show(self, t):
        """A text of the symbol with this instance's attributes in it; what xschem would read from a simulation is left out."""
        full = lambda t: re.sub(r"@(\w+)", lambda m: self.ref.split("/")[-1].rsplit(".", 1)[0] if m[1] == "symname" else self.a.get(m[1], ""), t)  # noqa: E731
        if t.startswith("tcleval(["):
            return computed(full(t))
        return "" if re.search(r"spice_get|tcleval|ngspice::|@#\d+:|@path", t) else full(t)


class Drawing:
    """One .sch file, or the text of one."""
    def __init__(self, project, path=None, text=None):
        self.wires, self.inst, self.texts, self.lines, self.path, self.plots, self.marks = [], [], [], [], path, [], []
        if text is None:
            with open(path, errors="replace") as f:
                text = f.read()
        every = records(text)
        for kind, f in sorted(every, key=lambda r: r[0] != "C"):          # the instances first: a text with name=... shows the attributes of one of them
            if kind == "N":
                self.wires.append(tuple(map(float, f[:4])))
            elif kind == "C":
                self.inst.append(Instance(project, f[0], float(f[1]), float(f[2]), int(f[3]), int(f[4]), f[5] if len(f) > 5 else ""))
            elif kind == "T" and len(f) > 6:
                attr = f[7] if len(f) > 7 else ""
                of = re.search(r"(?:^| )name=(\S+)", attr)
                i = next((i for i in self.inst if i.name == of[1]), None) if of else None
                (i.texts if i else self.texts).append(Text(i.show(unesc(f[0])) if i else unesc(f[0]), float(f[1]), float(f[2]), float(f[5]), attr, int(f[3]), f[4] == "1", i.name if i else ""))
            elif kind == "L":
                self.lines.append(tuple(map(float, f[1:5])))
            elif kind == "B" and f[0] != "2" or kind == "B" and "flags=" not in (f[5] if len(f) > 5 else ""):
                a, b, c, d = map(float, f[1:5])
                box, attr = (min(a, c), min(b, d), max(a, c), max(b, d)), f[5] if len(f) > 5 else ""
                self.lines += [(a, b, c, b), (c, b, c, d), (c, d, a, d), (a, d, a, b)]
                if "xsch=plot" in attr:
                    self.plots.append(box)
                elif "fill=full" in attr or "fill=true" in attr:
                    if "xsch=bar" not in attr:
                        self.marks.append(box)
            elif kind == "A":
                x, y, r = map(float, f[1:4])
                if "xsch=note" not in f[-1]:
                    self.marks.append((x - r, y - r, x + r, y + r))
            elif kind == "P":
                v = list(map(float, f[2:2 + 2 * int(f[1])]))
                if "xsch=curve" in f[-1]:                             # the outline of a curve: no text lies on it, and it stays in its frame
                    p = list(zip(v[::2], v[1::2]))
                    self.lines += [(*a, *b) for a, b in zip(p, p[1:])]
                elif "xsch=note" not in f[-1]:
                    self.marks.append((min(v[::2]), min(v[1::2]), max(v[::2]), max(v[1::2])))
        self.gather()

    def gather(self):
        """All texts and all pins as one list each; to be called again after a change."""
        self.all_texts = self.texts + [t for i in self.inst for t in i.texts]
        self.pins = [(i, n, p) for i in self.inst for n, p in i.pins.items()]
        return self

    def box(self):
        """(left, top, right, bottom) of everything that is drawn."""
        t = [t.box for t in self.all_texts] + [i.box for i in self.inst]
        xs = [v for b in t for v in b[::2]] + [v for w in self.wires + self.lines for v in w[::2]] or [0]
        ys = [v for b in t for v in b[1::2]] + [v for w in self.wires + self.lines for v in w[1::2]] or [0]
        return min(xs), min(ys), max(xs), max(ys)

    def ends(self):
        """{point: how many ends of wires lie there}"""
        o = {}
        for a, b, c, d in self.wires:
            for p in ((a, b), (c, d)):
                o[p] = o.get(p, 0) + 1
        return o

    def pieces(self):
        """A function that gives for a point the number of the piece of connected wire it lies on, or None."""
        up = list(range(len(self.wires)))

        def root(i):
            while up[i] != i:
                up[i] = up[up[i]]
                i = up[i]
            return i
        for i, w in enumerate(self.wires):
            for j, v in enumerate(self.wires[:i]):
                if any(on(p, v) for p in (w[:2], w[2:])) or any(on(p, w) for p in (v[:2], v[2:])):
                    up[root(i)] = root(j)
        return lambda p: next((root(i) for i, w in enumerate(self.wires) if on(p, w)), None)


def on(p, w, inside=False):
    """Does the point lie on the wire (inside: not on its ends)? A slanted wire is joined at its ends only."""
    (x, y), (a, b, c, d) = p, w
    if a != c and b != d:
        return not inside and p in ((a, b), (c, d))
    if a == c == x and min(b, d) <= y <= max(b, d) or b == d == y and min(a, c) <= x <= max(a, c):
        return not inside or p not in ((a, b), (c, d))
    return False


def overlap(w, box, m=0.0):
    """Length of a straight line inside a box that is m smaller on every side (m below 0: larger)."""
    a, b, c, d = w
    x1, y1, x2, y2 = box[0] + m, box[1] + m, box[2] - m, box[3] - m
    if x1 >= x2 or y1 >= y2:
        return 0.0
    if b == d:
        return max(0.0, min(max(a, c), x2) - max(min(a, c), x1)) if y1 < b < y2 else 0.0
    if a == c:
        return max(0.0, min(max(b, d), y2) - max(min(b, d), y1)) if x1 < a < x2 else 0.0
    lo, hi = 0.0, 1.0                                                 # a slanted line: the part of it between the four edges
    for p, q, r, s in ((a, c - a, x1, x2), (b, d - b, y1, y2)):
        lo, hi = max(lo, min((r - p) / q, (s - p) / q)), min(hi, max((r - p) / q, (s - p) / q))
    return max(0.0, hi - lo) * ((c - a) ** 2 + (d - b) ** 2) ** 0.5


def meet(p, q, m=0.0):
    """Do two boxes overlap by more than m in both directions?"""
    return min(p[2], q[2]) - max(p[0], q[0]) > m and min(p[3], q[3]) - max(p[1], q[1]) > m


def far(b, p):
    """Distance of a point from a box, along x or along y, whichever is larger; 0 inside."""
    return max(b[0] - p[0], p[0] - b[2], b[1] - p[1], p[1] - b[3], 0)
