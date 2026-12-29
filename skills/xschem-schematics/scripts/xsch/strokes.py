"""Strokes for the pictures inside symbols: small transistors, gates, signs, waveforms, leads and names, and the text of the symbol file.

A symbol of one's own block is a small picture of what is inside, never an empty box. Every stroke is a line of an xschem file; a picture is a list of them:

    from xsch import symbol, strokes as Y
    text = symbol([("inp", -60, -20, "in"), ("inn", -60, 20, "in"), ("out", 60, 0, "out")], box=(-40, -40, 40, 40), what="amplifier", picture=[Y.amplifier(0, 0)])

symbol() draws the box, the leads, the names and the signs that a pin's name asks for: a triangle at a clock, a ring at an input that acts when it is low, plus and minus at the two inputs of a pair."""
import math
import re

from .layers import DEV, TEXT
from .texts import EM, HEAD, esc
from .tools import Problem

CLOCK = re.compile(r"(^|_)([a-z]?clk|clock|ck)\d*(_?[pnb]|_in|_ref)?$|^cpn?$", re.I)
LOW = re.compile(r"(_n|_b|_bar|_l)$|^n(rst|reset|en|clr|set)$|^(rst|reset|en|clr|set)(n|b)$", re.I)
_PAIRS = (("_p", "_n"), ("p", "n"), ("_plus", "_minus"), ("plus", "minus"), ("p", "m"), ("_p", "_m"))


def roles(pins):
    """What the name of an input promises: {name: 'plus', 'minus', 'low', 'clock', 'clock low'}. pins: {name: direction}. The two inputs of a pair (inp and inn, in_p and in_n) get plus and minus; every other input
    whose name ends in _n, _b or _bar acts when it is low."""
    ins, o = [n for n, way in pins.items() if way in ("in", "input")], {}
    low = {n.lower(): n for n in ins}
    for n in ins:
        if CLOCK.search(n):
            o[n] = "clock low" if LOW.search(n) else "clock"
    for n in ins:
        for a, b in _PAIRS:
            k = n.lower()
            if k.endswith(a) and len(k) > len(a) - (a == "plus") and k[:len(k) - len(a)] + b in low and n not in o:
                m = low[k[:len(k) - len(a)] + b]
                if m not in o:
                    o[n], o[m] = "plus", "minus"
    for n in ins:
        if n not in o and LOW.search(n):
            o[n] = "low"
    return o


# ---- lines ------------------------------------------------------------------------------------------------------------------------------------
def line(x1, y1, x2, y2, layer=DEV):
    return f"L {layer} {x1:g} {y1:g} {x2:g} {y2:g} {{}}"


def path(*pts, layer=DEV):
    """Lines from point to point."""
    return [line(*a, *b, layer=layer) for a, b in zip(pts, pts[1:])]


def shape(pts, fill=False, layer=DEV):
    return f"P {layer} {len(pts)} " + " ".join(f"{x:.4g} {y:.4g}" for x, y in pts) + f" {{fill={'full' if fill else 'false'}}}"


def rect(x1, y1, x2, y2, dash=0):
    return f"B {DEV} {x1:g} {y1:g} {x2:g} {y2:g} {{fill=false{f' dash={dash}' if dash else ''}}}"


def ring(x, y, r=3):
    """The ring of an inversion, or of an input that acts when it is low."""
    return f"A {DEV} {x:g} {y:g} {r:g} 0 360 {{}}"


def dot(x, y, r=2.2):
    """Three lines that meet."""
    return f"A {DEV} {x:g} {y:g} {r:g} 0 360 {{fill=full}}"


def label(t, x, y, size=0.2, layer=TEXT, align="l", bold=False):
    """A text whose middle line lies at y; align l, c or r."""
    return f"T {{{esc(t)}}} {x:g} {y - EM / 2 * size:g} 0 {int(align == 'r')} {size:g} {size:g} {{layer={layer}{' weight=bold' if bold else ''}{' hcenter=true' if align == 'c' else ''}}}"


def plus(x, y, r=5):
    return [line(x - r, y, x + r, y), line(x, y - r, x, y + r)]


def minus(x, y, r=5):
    return [line(x - r, y, x + r, y)]


def arc(cx, cy, rx, ry, a0, a1, n=12):
    """Points of an ellipse from a0 to a1 (degrees, 0 to the right, clockwise on the paper)."""
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def wave(x, y, w, h, levels, layer=DEV):
    """A digital signal: levels is a text of 0 and 1, one letter per step."""
    d, pts = w / len(levels), []
    for i, c in enumerate(levels):
        v = y + h / 2 - h * (c == "1")
        pts += [(x + i * d, v), (x + (i + 1) * d, v)]
    return shape([p for i, p in enumerate(pts) if i == 0 or p != pts[i - 1]], layer=layer)


# ---- devices ----------------------------------------------------------------------------------------------------------------------------------
def bar(x, y1, y2, w=2.6):
    """A thick upright stroke: a gate, a channel."""
    return shape([(x - w / 2, y1), (x + w / 2, y1), (x + w / 2, y2), (x - w / 2, y2), (x - w / 2, y1)], True)


def mos(x, y, p=False, k=1.0, left=False, arrow=True):
    """A small transistor, gate and channel as thick bars and a filled arrow at the source: gate at (x - 20 k, y), drain and source at (x + 20 k, y -+ 30 k); left: turned round. p: PMOS, its source is on top."""
    u = lambda a: x + (-a if left else a) * k  # noqa: E731
    q = lambda *c: line(u(c[0]), y + c[1] * k, u(c[2]), y + c[3] * k)  # noqa: E731
    o = [q(-20, 0, -6, 0), bar(u(-5), y - 15 * k, y + 15 * k), bar(u(2), y - 19 * k, y + 19 * k), q(2, -14, 20, -14), q(2, 14, 20, 14), q(20, -30, 20, -14), q(20, 14, 20, 30)]
    a = [(4, -14), (13, -18.5), (13, -9.5)] if p else [(18, 14), (9, 9.5), (9, 18.5)]
    return o + ([shape([(u(c), y + d * k) for c, d in a + a[:1]], True)] if arrow else [])


def inverter(x, y, k=1.0):
    """Triangle with a ring: from (x - 14 k, y) to (x + 18 k, y)."""
    return [shape([(x - 14 * k, y - 13 * k), (x - 14 * k, y + 13 * k), (x + 12 * k, y), (x - 14 * k, y - 13 * k)]), ring(x + 15 * k, y, 3 * k)]


def buffer(x, y, k=1.0):
    """Triangle: from (x - 14 k, y) to (x + 12 k, y)."""
    return [shape([(x - 14 * k, y - 13 * k), (x - 14 * k, y + 13 * k), (x + 12 * k, y), (x - 14 * k, y - 13 * k)])]


def nand(x, y, k=1.0):
    """Inputs at (x - 14 k, y -+ 6 k), output at (x + 19 k, y)."""
    return [shape([(x - 14 * k, y - 13 * k), *arc(x, y, 13 * k, 13 * k, -90, 90), (x - 14 * k, y + 13 * k), (x - 14 * k, y - 13 * k)]), ring(x + 16 * k, y, 3 * k)]


def amplifier(x, y, w=60, h=70):
    """The triangle of an amplifier or a comparator, its tip to the right: from (x - w / 2, y) to (x + w / 2, y)."""
    return shape([(x - w / 2, y - h / 2), (x + w / 2, y), (x - w / 2, y + h / 2), (x - w / 2, y - h / 2)])


def clock(x, y, r=7):
    """The triangle of a clock input at the left edge x of a box."""
    return shape([(x, y - r), (x + 1.4 * r, y), (x, y + r)])


def flipflop(x, y, w=44, h=40):
    """A small flip-flop: d at (x - w / 2, y - h / 4), clock at (x - w / 2, y + h / 4), q at (x + w / 2, y - h / 4)."""
    return [rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2), clock(x - w / 2, y + h / 4, 5), label("D", x - w / 2 + 4, y - h / 4, 0.16), label("Q", x + w / 2 - 4, y - h / 4, 0.16, align="r")]


# ---- the symbol -------------------------------------------------------------------------------------------------------------------------------
def flat(x):
    """Strokes and lists of strokes as one list."""
    return [x] if isinstance(x, str) else [q for p in x for q in flat(p)]


def leads(edge, pins, size=0.2, gap=5):
    """Leads and names of the pins of a box, with the signs that their names ask for. edge: (x1, y1, x2, y2). pins: (name, x, y, direction, ...): a pin lies outside the box, straight beside one of its edges. More
    words after the direction: 'ring', 'clock', 'plus' or 'minus' for a sign that the name does not ask for, 'plain' for none; 'line': the picture goes on straight from the lead, and the name stands beside that line;
    'beside': the name stands outside the box beside the lead."""
    x1, y1, x2, y2 = edge
    role = roles({p[0]: p[3] for p in pins})
    o = []
    for n, x, y, _, *more in pins:
        sign = set() if "plain" in more else set(role.get(n, "").split()) | {dict(ring="low").get(m, m) for m in more}
        side = "l" if x < x1 else "r" if x > x2 else "t" if y < y1 else "b" if y > y2 else ""
        if not side:
            raise Problem(f"Pin {n} lies inside the box of its symbol: put it outside, beside one of the edges.")
        ex, ey = {"l": (x1, y), "r": (x2, y), "t": (x, y1), "b": (x, y2)}[side]
        ux, uy = {"l": (-1, 0), "r": (1, 0), "t": (0, -1), "b": (0, 1)}[side]
        low = "low" in sign
        o += ([ring(ex + 3 * ux, ey + 3 * uy)] if low else []) + [line(x, y, ex + 6 * ux * low, ey + 6 * uy * low)]
        g = gap
        if "clock" in sign:
            o.append(clock(ex, ey) if side == "l" else shape([(ex - 7, ey), (ex, ey - 10 * uy), (ex + 7, ey)]) if side in "tb" else shape([(ex, ey - 7), (ex - 9.8, ey), (ex, ey + 7)]))
            g += 10
        if sign & {"plus", "minus"}:
            o += (plus if "plus" in sign else minus)(ex - 10 * ux, ey - 10 * uy)
            g += 15
        h, beside = EM / 2 * size, "line" in more
        if "beside" in more:                                          # the name stands beside the lead itself, outside the box: for a picture with an outline of its own
            o.append(label(n, x + 4, (y + ey) / 2, size) if side in "tb" else label(n, (x + ex) / 2, y - h - 2.5, size, align="c"))
            continue
        up = h + 2.5 if beside else 0
        o.append({"l": label(n, ex + g, y - up, size), "r": label(n, ex - g, y - up, size, align="r"), "t": label(n, x + 4 * beside, ey + g + h, size, align="l" if beside else "c"),
                  "b": label(n, x + 4 * beside, ey - g - h, size, align="l" if beside else "c")}[side])
    return o


def symbol(pins, box, picture=(), what="", names=None, frame=True, bench=False, more=""):
    """The text of a .sym file for a cell of one's own.

    pins     (name, x, y, direction, ...) in the order of the netlist; x and y on the grid of 10; direction in, out or inout; more words: see leads()
    box      (x1, y1, x2, y2); the leads end at it; frame=False: it is not drawn, because the picture has an outline of its own
    picture  strokes, or lists of strokes
    what     what the cell is, in a few words (an amplifier and a comparator have to show plus and minus)
    names    where the names of the instance and of the cell stand: (x, y) of the first one's middle; None: above the box
    bench    a model without a sheet of its own, whose .subckt stands in the code of a bench: its type is primitive, so that xschem writes only the line that uses it"""
    for n, x, y, *_ in pins:
        if round(x / 10, 6) != round(x / 10) or round(y / 10, 6) != round(y / 10):
            raise Problem(f"Pin {n} at ({x:g}, {y:g}) is not on the grid of 10: wires could not reach it.")
    x1, y1, x2, y2 = box
    at = names or (x1, y1 - 26 - 12 * any(p[2] < y1 for p in pins))
    body = ([rect(*box)] if frame else []) + leads(box, pins) + flat(picture) + [label("@name", *at, 0.27, bold=True), label("@symname", at[0], at[1] + 14, 0.22)]
    k = f"type={'primitive' if bench else 'subcircuit'}\nformat=\"@name @pinlist @symname\"\ntemplate=\"name=x1\"" + (f"\nwhat=\"{esc(what)}\"" if what else "") + ("\nbench=true" if bench else "") + (f"\n{more}" if more else "")
    return (HEAD + f"G {{}}\nK {{{k}}}\nV {{}}\nS {{}}\nE {{}}\n" + "\n".join(body) + "\n"
            + "".join(f"B 5 {x - 2.5:g} {y - 2.5:g} {x + 2.5:g} {y + 2.5:g} {{name={n} dir={d}}}\n" for n, x, y, d, *_ in pins))
