"""What stands in a plot besides its curves: a coarse and a fine grid, the values of the curves, and notes that say what to look at.

A note holds no typed number. It names what is to be measured; the program takes the value from the recorded curve and writes it beside the place, with a dot or an arrow:

    peak("out")                              highest value and where: 1.21 V at 25 ns          low(...): the lowest one
    wide("out")                              width at half of the height: 26 ns at half height
    delay("clk", "out")                      from the edge of one curve to that of another, each at half of its height
    delay("clk", "clk", n2=2, text="{} period")     from the first rising edge to the second; up=False, up2=False: falling edges; level, level2: heights in units of the axis
    delay(0, "out")                          a number in place of a name: from the event at this x
    gap("supply", "out", 30)                 upright arrow between two curves at x = 30
    at(50, "turn-off")                       an upright line at an event
    value("late", 2.5)                       the value of a curve at x = 2.5
    passes("gain", 0, "{x}: gain 1")         where a curve passes a height: the x of its first passage (n: of a later one)
    band(-85, 85, "allowed")                 the edges of what is allowed
    ..., same=81.5                           the recorded value of the same quantity, in units of the x axis: the note has to agree with it within 3 %, else it is a fault

{} in the text of a note is the measured value with its unit, {x} its place. A note that finds no clean place is reported (no-room), never drawn over something else."""
import math

from .layers import GREY, GRID, SPEC
from .texts import EM, width
from .values import sig

TIME = {"s": 1.0, "ms": 1e-3, "us": 1e-6, "ns": 1e-9, "ps": 1e-12, "fs": 1e-15}
VOLT = {"V": 1.0, "mV": 1e-3, "uV": 1e-6}
AMP = {"A": 1.0, "mA": 1e-3, "uA": 1e-6, "nA": 1e-9, "pA": 1e-12}
HERTZ = {"GHz": 1e9, "MHz": 1e6, "kHz": 1e3, "Hz": 1.0}
THICK = 0.55                                                          # half of a curve's thickness, units
NOTE = SPEC                                                           # white: a note belongs to the reader, not to a curve


def peak(name, text="{} at {x}", **a):
    return dict(kind="peak", name=name, text=text, sign=1, **a)


def low(name, text="{} at {x}", **a):
    return dict(kind="peak", name=name, text=text, sign=-1, **a)


def wide(name, level=None, up=True, n=1, text="{} at half height", **a):
    return dict(kind="delay", name=name, name2=name, level=level, level2=level, up=up, up2=not up, n=n, n2=None, text=text, **a)


def delay(name, name2, text="{}", up=True, up2=True, n=1, n2=1, level=None, level2=None, **a):
    return dict(kind="delay", name=name, name2=name2, text=text, up=up, up2=up2, n=n, n2=n2, level=level, level2=level2, **a)


def gap(name, name2, x, text="{}", **a):
    return dict(kind="gap", name=name, name2=name2, x=x, text=text, **a)


def at(x, text, **a):
    return dict(kind="at", x=x, text=text, **a)


def value(name, x, text="{}", **a):
    return dict(kind="value", name=name, x=x, text=text, **a)


def passes(name, level, text="{x}", up=None, n=1, **a):
    return dict(kind="passes", name=name, level=level, text=text, up=up, n=n, **a)


def band(lo, hi, text="allowed", **a):
    return dict(kind="band", lo=lo, hi=hi, text=text, **a)


def unit(label):
    """The unit at the beginning of the text of an axis: 'ns after the clock' is ns."""
    w = label.split()[0] if label.split() else ""
    return w if any(w in f for f in (TIME, VOLT, AMP, HERTZ)) or w in ("%", "dB", "degrees") else ""


def quantity(v, u):
    """A measured value with three digits that count, in the unit that a person would say: 0.0816 ns is 81.6 ps."""
    for f in (TIME, VOLT, AMP, HERTZ):
        if u in f and v and not 0.1 <= abs(v) < 1000:
            s = abs(v * f[u])
            best = min((k for k in f if s / f[k] >= 0.9995), key=lambda k: s / f[k], default=u)
            v, u = v * f[u] / f[best], best
    t = sig(v) if abs(v) < 1000 else f"{v:.0f}"
    t = t.rstrip("0").rstrip(".") if "." in t and float(t) == round(v, 6) else t
    return f"{t} {u}".strip()


def nice(a, b, most=9):
    """Round values between a and b, at most `most` of them: the numbers of an axis."""
    if not b > a:
        return [a]
    s = 10 ** math.floor(math.log10((b - a) / most))
    s *= next(k for k in (1, 2, 5, 10, 20, 50) if (b - a) / (s * k) <= most)
    return [float(f"{i * s:.6g}") for i in range(math.ceil(a / s - 1e-9), math.floor(b / s + 1e-9) + 1)]


def edges(x, y, level, up=None):
    """Where a curve passes a level, on the line between its points; up: only upwards or only downwards."""
    out = []
    for (a, p), (b, q) in zip(zip(x, y), zip(x[1:], y[1:])):
        if p < level <= q and up is not False or p >= level > q and up is not True:
            out.append(a + (b - a) * (level - p) / (q - p))
    return out


def on(x, y, v):
    """The value of a curve at v."""
    for (a, p), (b, q) in zip(zip(x, y), zip(x[1:], y[1:])):
        if a <= v <= b:
            return p + (q - p) * (v - a) / (b - a) if b > a else q
    raise ValueError(f"the curve has no value at {v}")


def measure(n, curves, ux, uy):
    """What a note finds: its places [(x, y), ...] in values of the axes, and its text with the numbers in it. curves: {name: (x, y)}; ux, uy: the units of the axes."""
    for k in (n.get("name"), n.get("name2")):
        if isinstance(k, str) and k not in curves:
            raise ValueError(f"there is no curve '{k}'; there are: {', '.join(curves)}")
    x, y = curves[n["name"]] if isinstance(n.get("name"), str) else (None, None)
    half = lambda y, level: (max(y) + min(y)) / 2 if level is None else level  # noqa: E731
    if n["kind"] == "peak":
        i = max(range(len(y)), key=lambda k: n["sign"] * y[k])
        return [(x[i], y[i])], n["text"].replace("{x}", quantity(x[i], ux)).replace("{}", quantity(y[i], uy))
    if n["kind"] == "value":
        v = on(x, y, n["x"])
        return [(n["x"], v)], n["text"].replace("{x}", quantity(n["x"], ux)).replace("{}", quantity(v, uy))
    if n["kind"] == "passes":
        q = edges(x, y, n["level"], n["up"])
        if len(q) < n["n"]:
            raise ValueError(f"{n['name']} does not pass {n['level']:g}" + (f" {n['n']} times" if n["n"] > 1 else ""))
        v = q[n["n"] - 1]
        if n.get("same") and abs(v / n["same"] - 1) > 0.03:
            raise ValueError(f"the note '{n['text']}' measures {v:.4g} and the recorded result is {n['same']:.4g}: take the level that the bench uses")
        return [(v, n["level"])], n["text"].replace("{x}", quantity(v, ux)).replace("{}", quantity(n["level"], uy))
    x2, y2 = curves[n["name2"]] if isinstance(n["name2"], str) else (None, None)
    if n["kind"] == "gap":
        a, b = on(x, y, n["x"]), on(x2, y2, n["x"])
        return [(n["x"], a), (n["x"], b)], n["text"].replace("{}", quantity(abs(a - b), uy))
    la, lb = half(y, n["level"]) if x else None, half(y2, n["level2"]) if x2 else None
    la, lb = lb if la is None else la, la if lb is None else lb                                # an event stands at the height of the other end
    a = edges(x, y, la, n["up"]) if x else [n["name"]] * n["n"]
    if len(a) < n["n"]:
        raise ValueError(f"{n['name']} has no edge {n['n']} at {la:g}")
    a = a[n["n"] - 1]
    b = [v for v in edges(x2, y2, lb, n["up2"]) if n["n2"] is not None or v > a] if x2 else [n["name2"]] * (n["n2"] or 1)
    k = (n["n2"] or 1) - 1
    if len(b) <= k:
        raise ValueError(f"{n['name2']} has no edge {k + 1} at {lb:g}")
    v = abs(b[k] - a)
    if n.get("same") and abs(v / n["same"] - 1) > 0.03:
        raise ValueError(f"the note '{n['text']}' measures {v:.4g} and the recorded result is {n['same']:.4g}: take the levels that the bench uses")
    return [(a, la or 0.0), (b[k], lb or 0.0)], n["text"].replace("{}", quantity(v, ux))


def ribbon(p, r=THICK):
    """The outline of a line of half thickness r along the points p: xschem draws its own lines one dot wide, too thin for a curve on a large sheet."""
    q = p[:1] + [b for a, b in zip(p, p[1:]) if math.dist(a, b) > 1e-6]
    if len(q) < 2:
        return []
    way = [((c - a) / math.dist((a, b), (c, d)), (d - b) / math.dist((a, b), (c, d))) for (a, b), (c, d) in zip(q, q[1:])]
    one, two = [], []
    for i, (x, y) in enumerate(q):
        (ax, ay), (bx, by) = way[max(i - 1, 0)], way[min(i, len(way) - 1)]
        nx, ny = -(ay + by), ax + bx
        k = math.hypot(nx, ny)
        if k < 0.35:                                                  # it turns back: two corners of its own in place of a point far out
            one += [(x - ay * r, y + ax * r), (x - by * r, y + bx * r)]
            two += [(x + ay * r, y - ax * r), (x + by * r, y - bx * r)]
            continue
        s = r * 2 / k                                                 # both edges stay r away from the line also at a corner
        one.append((x + nx / k * s, y + ny / k * s))
        two.append((x - nx / k * s, y - ny / k * s))
    return one + two[::-1] + one[:1]


class Room:
    """What stands in the frame of a plot already: a text or an arrow comes only where there is room for it."""
    def __init__(self, sheet, frame, size, curves):
        self.s, self.frame, self.size, self.curves, self.lh = sheet, frame, size, list(curves), EM * size
        self.taken, self.texts, self.shapes = [], [], []

    def box(self, a, b, t, al, bold=True):
        w = width(t, self.size, bold)
        return a - w * (al == "r") - w / 2 * (al == "c") - 2, b, a + w * (al == "l") + w / 2 * (al == "c") + 2, b + self.lh * 1.1

    def inside(self, r, m=1):
        f = self.frame
        return r[0] > f[0] + m and r[2] < f[2] - m and r[1] > f[1] + m and r[3] < f[3] - m

    def crossed(self, r, m=1.2):
        """Does a curve run through this box?"""
        x1, y1, x2, y2 = r[0] - m, r[1] - m, r[2] + m, r[3] + m
        for q in self.curves:
            for (a, b), (c, d) in zip(q, q[1:]):
                if max(a, c) < x1 or min(a, c) > x2 or max(b, d) < y1 or min(b, d) > y2:
                    continue
                u, v = 0.0, 1.0                                       # the part of the line inside the box (Liang and Barsky)
                for z, lo, hi in ((c - a, x1 - a, x2 - a), (d - b, y1 - b, y2 - b)):
                    if z == 0:
                        if lo > 0 or hi < 0:
                            u, v = 1.0, 0.0
                        continue
                    e, f = sorted((lo / z, hi / z))
                    u, v = max(u, e), min(v, f)
                if u < v:
                    return True
        return False

    def free(self, r):
        return self.inside(r) and not any(r[0] < o[2] and o[0] < r[2] and r[1] < o[3] and o[1] < r[3] for o in self.taken) and not self.crossed(r)

    def text(self, a, b, t, layer, al, bold=True):
        self.texts.append((a, b, t, layer, al, bold))
        self.taken.append(self.box(a, b, t, al, bold))

    def first(self, spots, layer):
        """Writes a text at the first of these places (x, y, text, side) that is free; False when none is."""
        for a, b, t, al in spots:
            if self.free(self.box(a, b, t, al)):
                self.text(a, b, t, layer, al)
                return True
        return False

    def head(self, x, y, dx, dy, layer=NOTE, n=6.5, w=2.3):
        """An arrow's head with its tip at (x, y), looking along (dx, dy)."""
        self.shapes.append(("head", [(x, y), (x - dx * n - dy * w, y - dy * n + dx * w), (x - dx * n + dy * w, y - dy * n - dx * w), (x, y)], layer))

    def line(self, *p, layer=NOTE, dash=0):
        self.shapes.append(("line", p, layer, dash))

    def spot(self, x, y, t, layer=NOTE):
        """A text beside a point; farther away it gets a thin line to the point. True when there was room."""
        d = self.lh
        near = ((0, -d * 1.4, "c"), (0, 5, "c"), (8, -d * 1.2, "l"), (-8, -d * 1.2, "r"), (8, 3, "l"), (-8, 3, "r"), (9, -d * 0.6, "l"), (-9, -d * 0.6, "r"), (16, -d * 2.2, "l"), (-16, -d * 2.2, "r"), (16, d * 1.1, "l"), (-16, d * 1.1, "r"))
        if self.first([(x + dx, y + dy, t, al) for dx, dy, al in near], layer):
            return True
        for far in range(18, int(self.frame[3] - self.frame[1]), 6):
            for dx, down, al in ((0, 1, "c"), (0, 0, "c"), (far * 0.8, 1, "l"), (-far * 0.8, 1, "r"), (far * 0.8, 0, "l"), (-far * 0.8, 0, "r")):
                a, b = x + dx, y + far if down else y - far - d
                if self.first([(a, b, t, al)], layer):
                    r = self.taken[-1]
                    self.line(x, y, min(max(x, r[0] + 6), r[2] - 6) if al == "c" else a + (2 if al == "r" else -2), b + 2 if down else b + d)
                    return True
        return False

    def span(self, xa, ya, xb, yb, t, heights):
        """A dimension arrow between two x, at the first height where it and its text find room; thin lines lead from the two places to it. True when there was room."""
        (xa, ya), (xb, yb) = sorted(((xa, ya), (xb, yb)))
        w, d = width(t, self.size, True), self.lh
        narrow = xb - xa < 24
        lo, hi = (xa - 16, xb + 16) if narrow else (xa, xb)
        for y in heights:
            if not self.frame[1] + 6 < y < self.frame[3] - 6 or any(lo < o[2] and o[0] < hi and y - 3 < o[3] and o[1] < y + 3 for o in self.taken):
                continue
            for a, b, al in ([((xa + xb) / 2, y - d * 1.25, "c"), ((xa + xb) / 2, y + 4, "c")] if xb - xa > w + 4 or narrow else []) + [(hi + 5, y - d * 0.62, "l"), (lo - 5, y - d * 0.62, "r")]:
                r = self.box(a, b, t, al)
                own = any(abs(z - y) > 4 and r[0] - 1 < x < r[2] + 1 and min(y, z) < r[3] and max(y, z) > r[1] for x, z in ((xa, ya), (xb, yb)))      # nor on one of its own thin lines
                if own or not self.first([(a, b, t, al)], NOTE):
                    continue
                self.line(lo, y, hi, y)
                self.taken.append((lo, y - 2, hi, y + 2))
                for x, z, out in ((xa, ya, -1), (xb, yb, 1)):
                    self.head(x, y, -out if narrow else out, 0)
                    if abs(z - y) > 4:
                        self.line(x, z, x, y + (3 if y > z else -3), dash=2)
                return True
        return False

    def draw(self):
        """The lines, heads, dots and texts of the notes."""
        for k, *a in self.shapes:
            if k == "dot":
                self.s.dot(*a[0], a[1])
            elif k == "line":
                self.s.line(*a[0], a[1], a[2])
            else:
                self.s.poly(a[0], a[1], True, tag="note")
        for a, b, t, layer, al, bold in self.texts:
            self.s.text(a, b, t, self.size, layer, bold, align=al)


def notes(room, wanted, curves, axes, ux, uy, good):
    """Places the notes of a plot; returns what found no room or cannot be measured. axes: for the name of a curve (or None) its two functions from values to places; good: the layer of what is allowed."""
    f, bad, d = room.frame, [], room.lh
    for n in sorted(wanted, key=lambda n: n["kind"] not in ("at", "band")):      # lines first, so that no text gets in their way
        try:
            if n["kind"] == "at":
                a, t = axes(None)[0](n["x"]), n["text"].replace("{x}", quantity(n["x"], ux))
                room.line(a, f[1] + 1, a, f[3] - 1, dash=4)
                room.curves.append([(a, f[1]), (a, f[3])])            # no text stands on it
                ok = room.first([q for y in (f[1] + 4, f[3] - d * 1.2, (f[1] + f[3]) / 2) for q in ((a + 5, y, t, "l"), (a - 5, y, t, "r"))], NOTE)
            elif n["kind"] == "band":
                lo, hi = (axes(None)[1](n[k]) for k in ("lo", "hi"))
                for v in (lo, hi):
                    room.line(f[0], v, f[2], v, layer=good, dash=5)
                    room.curves.append([(f[0], v), (f[2], v)])
                ok = room.first([q for y in (hi + 3, lo - d * 1.25) for q in ((f[2] - 5, y, n["text"], "r"), (f[0] + 5, y, n["text"], "l"))], good)
            else:
                q, t = measure(n, curves, ux, uy)
                named = [v for v in (n["name"], n.get("name2")) if isinstance(v, str)]          # an event stands on the axes of the curve at the other end
                ax = [axes(v if isinstance(v, str) else named[0] if named else None) for v in (n["name"], n.get("name2", n["name"]))]
                pts = [(ax[k][0](a), ax[k][1](b)) for k, (a, b) in enumerate(q)]
                if n["kind"] in ("peak", "value", "passes"):
                    ok = room.spot(*pts[0], t) or n["text"].endswith(" at {x}") and room.spot(*pts[0], measure(dict(n, text=n["text"][:-7]), curves, ux, uy)[1])
                    if ok:
                        room.shapes.append(("dot", pts[0], NOTE))
                elif n["kind"] == "gap":
                    (a, b), (_, e) = pts
                    lo, hi = min(b, e), max(b, e)
                    ok = room.first([(a + 7, (lo + hi) / 2 - d * 0.6, t, "l"), (a - 7, (lo + hi) / 2 - d * 0.6, t, "r")], NOTE)
                    room.line(a, lo, a, hi)
                    room.head(a, lo, 0, -1)
                    room.head(a, hi, 0, 1)
                else:
                    (a, b), (c, e) = pts
                    first = [b] if n["name"] == n.get("name2") else []
                    more = [b + (e - b) * k / 6 for k in range(7)] + [f[1] + (f[3] - f[1]) * k / 24 for k in range(1, 24)]
                    ok = room.span(a, b, c, e, t, first + sorted(more, key=lambda v: abs(v - (b + e) / 2)))
            if not ok:
                bad.append(f"no room for the note '{n['text']}'")
        except ValueError as e:
            bad.append(str(e))
    return bad


def numbers(room, curves, px, py):
    """The highest, the lowest and the last value of every curve, each beside a dot, where there is room: no number lies on a curve, on another text or outside the frame. curves: (recorded points, layer, does a note name
    its peak already). Returns the dots."""
    dots = []
    for pts, layer, told in curves:
        if len(pts) < 3:
            continue
        ys = [p[1] for p in pts]
        seen, span = [], max(ys) - min(ys)
        if not span or span < 0.02 * max(map(abs, ys)):               # it does not move: one value says it all
            ys, span = [ys[-1]] * len(ys), abs(ys[-1]) or 1.0
            pts = [(a, ys[-1]) for a, _ in pts]
        digits = 0 if all(abs(v - round(v)) < 1e-9 for v in ys) else max(0, 2 - math.floor(math.log10(span)))
        top = ys.index(max(ys))
        for i in dict.fromkeys((top, ys.index(min(ys)), len(pts) - 1)):
            a, b, n = px(pts[i][0]), py(pts[i][1]), f"{pts[i][1]:.{digits}f}"
            n = n if float(n) else "0"
            if told and i == top or any(abs(a - c) < 26 and abs(b - d) < room.lh * 0.8 or n == m and abs(b - d) < 2 for c, d, m in seen):
                continue
            h, up = room.lh, i == top
            spots = [(a + dx, b + dy, n, al) for dx, dy, al in ((0, -h * 1.35 if up else 4, "c"), (6, -h * 1.1 if up else 2, "l"), (-6, -h * 1.1 if up else 2, "r"), (7, -h * 0.6, "l"), (-7, -h * 0.6, "r"), (0, 4 if up else -h * 1.35, "c"))]
            if room.first(spots, layer):
                dots.append((a, b, layer))
                seen.append((a, b, n))
    return dots


def fine(t, k):
    """The places between those of the axis that get a fine line: k parts of each step; none when the steps differ."""
    d = [b - a for a, b in zip(t, t[1:])]
    if not d or max(d) - min(d) > 1e-6 * abs(d[0]) + 1e-9:
        return []
    return [t[0] + d[0] * i / k for i in range(-k + 1, k * len(t)) if i % k]


def grid(s, frame, xs, ys, room, between=None):
    """The coarse lines at xs and ys (places on the sheet) and the fine ones between them; each leaves room for the texts. between: the places of the fine upright lines, when the steps are not equal."""
    x0, y0, x1, y1 = frame

    def ruled(v, along, layer, dash):
        if not (y0 if along else x0) + 1 < v < (y1 if along else x1) - 1:
            return
        a, b = (x0, x1) if along else (y0, y1)
        k = 0 if along else 1
        p = a
        for lo, hi in sorted((r[k], r[k + 2]) for r in room if r[1 - k] < v < r[3 - k]) + [(b, b)]:
            if min(lo, b) > p + 1:
                s.line(*((p, v, min(lo, b), v) if along else (v, p, v, min(lo, b))), layer, dash)
            p = max(p, hi)
    for q, along in ((xs, False), (ys, True)):
        step = abs(q[1] - q[0]) if len(q) > 1 else 0
        many = next((k for k in (5, 4, 2) if step / k >= 9), 1)       # fine lines stand at least 9 units apart
        for v in between if between is not None and not along else fine(q, many) if step else []:
            ruled(v, along, GRID, 0)
        for v in q:
            ruled(v, along, GREY, 2)
