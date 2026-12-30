"""The drawing kit: a sheet is described by a short program and written as a file of xschem.

Every device is an instance of the kit's own symbol. Its pins are read from the symbol file, so a wire runs from pin to pin and never to a place that somebody typed. All lengths are units of xschem: the grid is 10, a
transistor is 60 high. x runs to the right, y runs down.

    s = Sheet("ota5t", "cells")
    m1 = s.dev("nmos", "M1", 260, 330, w=2.8, l=1, m=2, body="VSS")
    s.wire(m1.D, (m1.D[0], 200))

Nothing that was simulated is typed: the sheet reads it from the recorded results (s.record), and they are only there while they belong to the circuit as it is drawn now."""
import fnmatch
import math
import re

from . import bus, plots, texts
from .layers import BAD, CUR, DEV, DOES, GOOD, GREY, GRID, LAY, MATCH, OP, REV, S1, S2, S3, S4, SIZE, SPEC, TEXT, WIRE
from .project import current
from .symfile import turn
from .texts import EM, LINE, attrs, esc, width, wrap
from .tools import Problem
from .values import eng, sig

VALUES = "values.sym"                                             # the link at a plot that opens the viewer (starter.py)
DEVS = "devices/"                                                  # xschem's own library: the same for every process
PORT = {"in": DEVS + "ipin.sym", "out": DEVS + "opin.sym", "io": DEVS + "iopin.sym"}
WIRE_NAME, PIN_NAME, GROUND, SUPPLY, OPEN, CODE, TAP = (DEVS + n + ".sym" for n in ("lab_wire", "lab_pin", "gnd", "vdd", "noconn", "code_shown", "bus_tap"))
LAYOUT = (("needs", "What the circuit needs"), ("matching", "Matching"), ("placement", "Placement"), ("wiring", "Wiring"), ("counted", "Wire capacitance already counted"), ("currents", "Currents and widths"), ("shielding", "Shielding"),
          ("supplies", "Supplies and wells"), ("size", "Size"), ("done", "Done when"))
REVIEW = (("first", "Look here first"), ("assumed", "Assumed, not shown yet"), ("changed", "Changed since the last look"), ("open", "Open"))


def thin(p, tol=0.12):
    """The points of a curve that are needed to draw it to within tol (Douglas and Peucker)."""
    if len(p) < 3:
        return p
    keep, todo = {0, len(p) - 1}, [(0, len(p) - 1)]
    while todo:
        i, j = todo.pop()
        (ax, ay), (bx, by) = p[i], p[j]
        n = math.hypot(bx - ax, by - ay)
        far = lambda k: abs((bx - ax) * (p[k][1] - ay) - (by - ay) * (p[k][0] - ax)) / n if n else math.hypot(p[k][0] - ax, p[k][1] - ay)  # noqa: E731, B023
        k = max(range(i + 1, j), key=far, default=None)
        if k is not None and far(k) > tol:
            keep.add(k)
            todo += [(i, k), (k, j)]
    return [p[k] for k in sorted(keep)]


def cut(p, lo, hi):
    """The pieces of a curve between two heights: it ends at the edge where it leaves them, and nothing runs along the edge."""
    out, row = [], []
    for (ax, ay), (bx, by) in zip(p, p[1:]):
        k = sorted(min(max((h - ay) / (by - ay), 0.0), 1.0) for h in (lo, hi)) if ay != by else [0.0, float(lo <= ay <= hi)]
        if k[0] < k[1]:
            q = [(ax + (bx - ax) * v, ay + (by - ay) * v) for v in k]
            if k[0] > 0 or not row:
                out, row = out + [row] * bool(row), q[:1]
            row.append(q[1])
        if row and k[1] < 1 or k[0] == k[1]:
            out, row = out + [row] * bool(row), []
    return out + [row] * bool(row)


class Inst:
    """A symbol on a sheet. m1.D, m1["D"] are the places of its pins; its own fields end in _. A pin that is a bus, code[2:0], is also found without its range: x1.code. pins: the program's name of a pin -> the symbol's."""
    def __init__(self, sym, ref, name, x, y, rot, flip, a, pins=None):
        self.sym_, self.ref_, self.name_, self.x_, self.y_, self.rot_, self.flip_, self.a_, self.pins_, self.low_ = sym, ref, name, x, y, rot, flip, a, pins or {}, 0

    def __getitem__(self, pin):
        n = self.pins_.get(pin, pin)
        n = n if n in self.sym_.pins else next((p for p in self.sym_.pins if "[" in p and bus.base(p) == n), n)
        if n not in self.sym_.pins:
            raise Problem(f"{self.name_} ({self.ref_}) has no pin {pin}. Its pins: {', '.join([*self.pins_, *self.sym_.pins])}")
        dx, dy = turn(self.rot_, self.flip_, *self.sym_.pins[n])
        return self.x_ + dx, self.y_ + dy

    def __getattr__(self, pin):
        if pin.startswith("__") or pin.endswith("_"):
            raise AttributeError(pin)
        return self[pin]


class Sheet:
    def __init__(self, name, folder="cells", project=None):
        self.p = project or current()
        self.kit, self.name, self.folder = self.p.kit, name, folder
        self.ref = f"{folder}/{name}"
        self.bench = self.p.is_bench(self.ref)
        self.out, self.inst, self.n, self.regions = [], [], {}, []
        self.waves = []                                               # the curves of the plots, for the viewer
        self.bad = []                                                 # what found no room: the command draw shows it
        self.wrong = []                                               # (rule, text) of what does not fit together: the check shows it
        self.groups, self.matching = [], None                         # devices that must match, and what the layout notes say about them
        self._rec = False

    @property
    def record(self):
        """The recorded results that belong to this sheet, or None. For a bench: those of the cell that was simulated with it."""
        if self._rec is False:
            from . import records
            self._rec = records.of(self.p, self.name, self.bench)
        return self._rec

    def op(self, device, what=None):
        """The operating point of a transistor from the recorded results: {id, gm, gds, vth, vdsat, vgs, vds, gmid, ...}, or one of these numbers. None while there are no results that belong to this circuit. A device inside a
        block is named with its path, 'x1.xm1'; an array of blocks by one of its members, 'x1[7].xm1', and of an array of transistors the first one counts."""
        name = bus.names((device.name_ if isinstance(device, Inst) else device).lower())[0]                  # of an array its first member
        d = ((self.record or {}).get("dev") or {}).get(name if name.startswith("x") else "x" + name)
        return d if what is None or d is None else d.get(what)

    # ---- circuit ------------------------------------------------------------------------------------------------------------------------------
    def put(self, ref, name, x, y, rot=0, flip=0, pins=None, **a):
        """An instance of any symbol file."""
        i = Inst(self.p.symbol(ref), ref, name, x, y, rot, flip, a, pins)
        if any(q.name_ == name for q in self.inst):
            raise Problem(f"{self.ref}: two instances are called {name}")
        self.inst.append(i)
        self.out.append(f"C {{{ref}}} {x:g} {y:g} {rot} {flip} {{{attrs(dict(name=name, **a))}}}")
        return i

    def dev(self, kind, name, x, y, rot=0, flip=0, body=None, w=None, l=None, ng=1, m=1, **a):
        """A device of the kit, an ideal element of a bench (the command kinds lists both), or a cell of one's own (its .sym file, for example cells/ota5t.sym).

        A transistor stands upright, flip=1 turns its gate to the right. w: width of one unit in um with all its fingers; l: length in um; ng: fingers of one unit; m: equal units side by side. Its body is joined with its
        source by a wire, or goes to the net that `body` names. A resistor or a capacitor of the kit gets w, l (in um) and m; its value is shown beside it."""
        k = self.kit.kinds.get(kind)
        if not k:
            if not kind.endswith(".sym"):
                raise Problem(f"{self.kit.title} has no kind {kind}. There are: {', '.join(self.kit.kinds)}; a cell of your own is named by its file, for example cells/ota5t.sym")
            return self.put(kind, name, x, y, rot, flip, **a)
        if k.mos:
            if rot:
                raise Problem(f"{name}: a transistor stands upright; turn its gate to the right with flip=1")
            if not w or not l:
                raise Problem(f"{name}: a transistor needs w and l (in um)")
            a = {**k.attrs, **self.kit.mos_attrs(w, l, ng, m), **a}
        else:
            if k.sized and not (w and l):
                raise Problem(f"{name}: {kind} needs w and l (in um)")
            a = {**{n: f"{v * 1e-6:g}" if k.sized else v for n, v in (("w", w), ("l", l)) if v}, **k.attrs, **({"m": m} if m != 1 else {}), **a}
        i = self.put(k.ref, name, x, y, 3 if k.lying else rot, flip, k.pins, **a, hide_texts="true")
        for t, dx, dy, size, attr in k.body if body else k.texts:
            self.out.append(f"T {{{esc(t)}}} {x + (-dx if flip else dx):g} {y + dy:g} 0 {flip} {size:g} {size:g} {{name={name} {attr}}}")
        if k.mos:
            i.low_ = 34 if body else 27                                  # where the next line of text beside it starts
            if body:
                self.put(PIN_NAME, self._auto("b"), *i.B, 0, 1 - flip, lab=body, text_size_0=0.2)
            else:
                self.wire(i.B, i.S)
        return i

    def gate(self, kind, name, x, y, vdd, vss, flip=0, size=1):
        """A cell of the kit's library of gates with its own symbol; its supplies are attributes."""
        if not self.kit.gate_file:
            raise Problem(f"{self.kit.title}: this kit has no symbols of library gates.")
        return self.put(self.kit.gate_file.format(kind=kind, size=size), name, x, y, 0, flip, **self.kit.gate_attrs(vdd, vss))

    def source(self, name, x, y, value, flip=1, kind="v"):
        """A source of a bench: its upper end at (x, y), its lower end on ground; what it gives stands to its left (flip=1) or right."""
        i = self.dev(kind, name, x, y + 30, 0, flip, value=value)
        self.ground("0", i.M, 1 - flip)
        return i

    def _auto(self, p):
        self.n[p] = self.n.get(p, 0) + 1
        return f"{p}{self.n[p]}"

    def wire(self, *pts, bus=False):
        """One drawn wire through these points; a point may be a pin. Two neighbours share x or y, or the wire turns once: first along x, then along y. bus: a thick wire, for a net of several bits; its name says which."""
        p = [tuple(map(float, q)) for q in pts]
        full = [p[0]]
        for q in p[1:]:
            a = full[-1]
            if abs(a[0] - q[0]) > 1e-6 and abs(a[1] - q[1]) > 1e-6:
                full.append((q[0], a[1]))
            full.append(q)
        self.out += [f"N {a[0]:g} {a[1]:g} {b[0]:g} {b[1]:g} {{{'bus=true' if bus else ''}}}" for a, b in zip(full, full[1:]) if a != b]

    def cross(self, a, b, c, d):
        """The two connections of a latch as slanted wires that cross: from a to b and from c to d. Only for two devices of which each drives the other: the two wires are mirror images, and the check looks into the circuit
        for the latch. s.cross((m1.D[0], y1), (m2.G[0], y2), (m2.D[0], y1), (m1.G[0], y2)) between two transistors that face each other."""
        self.out += [f"N {p[0]:g} {p[1]:g} {q[0]:g} {q[1]:g} {{}}" for p, q in ((a, b), (c, d))]

    def latch(self, up, down, left, right, high, low):
        """Two gates, one above the other, that hold a bit: up and down are (output, input) of the upper and of the lower one. The lines run beside the gates at x = left and right, and cross between the heights high and low."""
        for (out, _), (_, inp), a, b in ((up, down, high, low), (down, up, low, high)):
            self.wire(out, (right, out[1]), (right, a))
            self.wire((left, b), (left, inp[1]), inp)
        self.cross((right, high), (left, low), (right, low), (left, high))

    def tap(self, bit, x, y, rot=0, flip=0):
        """One bit of a bus: a short slanted line from the bus at (x, y), with the number of the bit. The wire of the bit begins at its pin tap: i = s.tap(3, 200, 100); s.wire(i.tap, ...). The bus needs its name on it. A bus named t[7..0] has bits without
        brackets: there the bit is a text, s.tap("3", ...)."""
        return self.put(TAP, self._auto("l"), x, y, rot, flip, lab=f"[{bit}]" if isinstance(bit, int) else bit)

    def port(self, kind, net, x, y, below=False, flip=None):
        """A pin of the cell: 'in' (left edge), 'out' (right edge) or 'io'; the wire starts at (x, y). below: an input whose wire comes from below. flip=1: an input at the right side."""
        i = self.put(PORT[kind], self._auto("p"), x, y, 3 * below, int(kind == "io") if flip is None else flip, lab=net, **(dict(hide_texts="true") if below else {}))
        if below:
            self.out.append(f"T {{@lab}} {x:g} {y + 21:g} 0 0 0.33 0.33 {{name={i.name_} layer={WIRE} hcenter=true}}")
        return i

    def rail(self, net, y, x, *pins, kind="io"):
        """A supply or a ground: its pin of the cell at (x, y), a level wire past every branch, and from it an upright wire to each of these pins."""
        self.port(kind, net, x, y)
        far = [q[0] for q in pins]
        if min(far) < x:
            raise Problem(f"rail {net}: its port at x = {x:g} has to stand left of every branch")
        at = [x, *sorted(set(far))]
        for a, b in zip(at, at[1:]):
            self.wire((a, y), (b, y))
        for q in pins:
            self.wire((q[0], y), q)

    def net(self, name, x, y, up=False, flip=1):
        """The name of a wire, written above it from x on (flip=0: up to x); up: beside an upright wire. A range, t[3:0], makes the wire a bus."""
        wide = not up and bus.width(name) > 1                         # a thick wire: its name stands higher
        i = self.put(WIRE_NAME, self._auto("n"), x, y, 0, 1 if up else flip, lab=name, **(dict(hide_texts="true") if up or wide else {}))
        if up or wide:
            self.out.append(f"T {{@lab}} {x + 5 * up:g} {y - (7 if up else 20):g} 0 {int(wide and not flip)} 0.27 0.27 {{name={i.name_} layer={WIRE}}}")
        return i

    def to(self, name, at, flip=1):
        """The end of a wire that goes on somewhere else under this name: for supplies and settings of a bench. flip=0: the name stands to the left."""
        return self.put(PIN_NAME, self._auto("t"), *at, 0, flip, lab=name, text_size_0=0.27)

    def open(self, at, flip=1):
        """An output that is left open on purpose."""
        return self.put(OPEN, self._auto("o"), *at, 0, flip)

    def ground(self, net, at, flip=0):
        return self.put(GROUND, self._auto("g"), *at, 0, flip, lab=net, **{"global": "false"})

    def supply(self, net, at):
        return self.put(SUPPLY, self._auto("s"), *at, lab=net, **{"global": "false"})

    def code(self, x, y, blocks, title="THE CODE OF THE BENCH"):
        """The text of a bench in blocks beside each other: (name, distance from the left one, text or list of lines)."""
        self.text(x, y, title, 0.34, SPEC, True, tag="box")
        for n, dx, c in blocks:
            self.put(CODE, n, x + dx, y + 66, only_toplevel="true", value=c if isinstance(c, str) else "\n".join(c), text_size_1=0.24)

    # ---- drawing ------------------------------------------------------------------------------------------------------------------------------
    def text(self, x, y, t, size=0.3, layer=TEXT, bold=False, align="l", italic=False, tag=""):
        """Text whose first line has its top at y; align l, c or r. Returns the y of the line below. tag: a word for the checks, which the window does not show."""
        for i, ln in enumerate(t.split("\n")):
            if ln.strip():
                more = (" weight=bold" if bold else "") + (" slant=italic" if italic else "") + (" hcenter=true" if align == "c" else "") + (f" xsch={tag}" if tag else "")
                self.out.append(f"T {{{esc(ln)}}} {x:.5g} {y + i * EM * size * LINE:.5g} 0 {int(align == 'r')} {size:g} {size:g} {{layer={layer}{more}}}")
        return y + len(t.split("\n")) * EM * size * LINE

    def line(self, x1, y1, x2, y2, layer=DEV, dash=0):
        self.out.append(f"L {layer} {x1:.5g} {y1:.5g} {x2:.5g} {y2:.5g} {{{f'dash={dash}' if dash else ''}}}")

    def rect(self, x1, y1, x2, y2, layer=DEV, fill=False, dash=0, tag=""):
        x1, x2, y1, y2 = min(x1, x2), max(x1, x2), min(y1, y2), max(y1, y2)
        self.out.append(f"B {layer} {x1:.5g} {y1:.5g} {x2:.5g} {y2:.5g} {{fill={'full' if fill else 'false'}{f' dash={dash}' if dash else ''}{f' xsch={tag}' if tag else ''}}}")

    def poly(self, pts, layer=DEV, fill=False, dash=0, tag=""):
        self.out.append(f"P {layer} {len(pts)} " + " ".join(f"{x:.6g} {y:.6g}" for x, y in pts) + f" {{{'fill=full' if fill else 'fill=false'}{f' dash={dash}' if dash else ''}{f' xsch={tag}' if tag else ''}}}")

    # ---- numbers and marks at the circuit -------------------------------------------------------------------------------------------------------
    def current(self, at, value, side="l", size=0.24):
        """The current of a branch, written at the node where the branch meets its supply or its ground, without an arrow. value: amperes, or a text. side: 'l' or 'r' of the node, 'a' above it, 'b' below it. One value for
        one branch: at the ground if the branch ends there, else at the supply. The total of the cell stands at its supply pin."""
        if value is None:
            return                                                    # nothing recorded for the present circuit: nothing is written
        h = EM * size
        self.text(at[0] + dict(l=-9, r=9).get(side, 0), at[1] + dict(a=-h - 6, b=2).get(side, -h / 2 + 3), value if isinstance(value, str) else eng(value, "A"), size, CUR, align=dict(l="r", r="l").get(side, "c"))

    def beside(self, inst, *lines, layer=OP, size=0.23):
        """More lines beside a transistor, under its size: gm/ID, the largest voltage, the resistance of a switch."""
        for t in lines:
            self.text(inst.x_ + (-27 if inst.flip_ else 27), inst.y_ + inst.low_, t, size, layer, align="r" if inst.flip_ else "l")
            inst.low_ += 14

    def gmid(self, *insts):
        """Writes the recorded gm/ID beside each of these transistors."""
        for i in insts:
            v = self.op(i, "gmid")
            if v:
                self.beside(i, f"gm/ID {sig(v)}")

    def match(self, text, *frames):
        """A group of devices that must match: a dashed frame round them with a letter and a colour of its own (A, B, C ... at most six groups on a sheet). A frame is the names of its devices, 'M1 M2' or 'XR*'; a group whose
        devices stand apart has several frames, all with its letter. The frames are drawn last, when all else has its place, and the text (short: 'input pair') goes where there is room. The matching line of the layout notes
        has to name the same devices."""
        self.groups.append((text, frames))

    def mark(self, x, y, t, dx=0, dy=-14, align="l"):
        """A mark for the layout at a wire: a small arrow to (x, y) and the text at its other end."""
        n, ex, ey = math.hypot(dx, dy), x, y + (-2 if dy < 0 else 2)
        ux, uy = -dx / n, -dy / n
        self.line(x + dx, y + dy, ex - ux * 6, ey - uy * 6, LAY)
        self.poly([(ex, ey), (ex - ux * 6 - uy * 2.7, ey - uy * 6 + ux * 2.7), (ex - ux * 6 + uy * 2.7, ey - uy * 6 - ux * 2.7), (ex, ey)], LAY, True)
        self.text(x + dx + (4 if align == "l" else -4 if align == "r" else 0), y + dy - (EM * 0.22 * LINE if dy < 0 else -1), t, 0.22, LAY, align=align, italic=True)

    # ---- boxes --------------------------------------------------------------------------------------------------------------------------------
    def reach(self, x, w=0):
        """Width from x to the right edge of the results, plots and boxes drawn so far, at least w: so the rows of a sheet end at one line."""
        return max([w] + [r[4] - x for r in self.regions])

    def low(self):
        """The lower edge of everything drawn so far."""
        from .geometry import Drawing
        return Drawing(self.p, text=self._file()).box()[3]

    def right(self):
        """The right edge of everything drawn so far."""
        from .geometry import Drawing
        return Drawing(self.p, text=self._file()).box()[2]

    def _lines(self, body, w, size):
        """(line, bold) of a box's text; a line that ends with a colon and is no item is a heading."""
        out = []
        for par in body.split("\n"):
            bold = par.endswith(":") and not par.startswith("- ")
            out += [(ln, bold) for ln in wrap(par, size, w - 32, bold)]
        return out

    def _share(self, items, w, size):
        """Widths for these boxes, w in all, with which they are as low as possible; no heading is broken in two."""
        least = [32 + max([width(i[0], 0.34, True)] + [width(p, size, True) for p in i[1].split("\n") if p.endswith(":") and not p.startswith("- ")]) for i in items]
        need = lambda body, n: next(v for v in range(150, 4000, 10) if len(self._lines(body, v, size)) <= n or v == 3990)  # noqa: E731
        lo, hi = 1, max(len(self._lines(i[1], 150, size)) for i in items)
        while lo < hi:
            n = (lo + hi) // 2
            lo, hi = (lo, n) if sum(max(need(i[1], n), v) for i, v in zip(items, least)) <= w else (n + 1, hi)
        ws = [max(need(i[1], lo), v) for i, v in zip(items, least)]
        return [v * w / sum(ws) for v in ws]

    def boxes(self, items, x=20, y=None, w=None, gap=14, size=0.27):
        """Titled boxes side by side, all as high as the longest text needs, below what is drawn and up to the right edge of it. items: (title, text, layer). Returns the lower edge."""
        y = self.low() + 24 if y is None else y
        th, lh = EM * 0.34 * LINE, EM * size * LINE
        ws = self._share(items, (w or self.reach(x, max(900, self.right() - x))) - gap * (len(items) - 1), size)
        txt = [self._lines(i[1], v, size) for i, v in zip(items, ws)]
        h = th + 24 + max(map(len, txt)) * lh
        for (title, _, layer), v, lines in zip(items, ws, txt):
            self.rect(x, y, x + v, y + h, layer)
            self.rect(x, y, x + 6, y + h, layer, True)
            self.text(x + 18, y + 8, title, 0.34, layer, True, tag="box")
            for i, (ln, bold) in enumerate(lines):
                if ln.strip():
                    self.text(x + 18, y + 14 + th + i * lh, ln, size, layer if bold else TEXT, bold)
            self.regions.append(("box", title, x, y, x + v, y + h))
            x += v + gap
        return y + h

    def notes(self, does, spec, review, layout=None, x=20, y=None, w=None, spec_title="Specification and reasons"):
        """The boxes below the circuit. does, spec: texts. review: {first, assumed, changed, open}; layout: {needs, matching, placement, wiring, counted, currents, shielding, supplies, size, done}: each a text or a list of texts; what is missing stands
        there as 'none', so that nobody has to guess whether it was forgotten. A bench has no layout notes. Returns the lower edge."""
        def item(d, heads, what):
            odd = [k for k in d if k not in dict(heads)]
            if odd:
                raise Problem(f"{self.ref}: the {what} notes have no heading {', '.join(odd)}. There are: {', '.join(dict(heads))}")
            o = []
            for k, h in heads:
                v = d.get(k) or "none"
                v = [v] if isinstance(v, str) else v
                o += [f"{h}:"] + [f"- {t}" for t in v] if what == "review" else [f"{h}: {'; '.join(v)}"]
            return "\n".join(o)
        if not self.bench:
            v = (layout or {}).get("matching") or "none"
            self.matching = v if isinstance(v, str) else "; ".join(v)
        items = [("What it does", does, DOES), (spec_title, spec, SPEC), ("Review notes", item(review, REVIEW, "review"), REV)]
        if not self.bench:
            items.append(("Layout notes", item(layout or {}, LAYOUT, "layout"), LAY))
        return self.boxes(items, x, y, w)

    def title(self, what, state, date, x=20, y=None, w=None, condition=None, files=None, run=None):
        """The title at the lower left: name, what it is, authors, state, date, condition of the numbers; beside it when the sheet was edited last, the files behind it, how to run it, and what the colours mean; under it the
        history of the sheet. Returns the lower edge."""
        r = self.record
        cell = r["cell"] if r and self.bench else self.name[3:] if self.bench and self.name.startswith("tb_") else self.name
        if condition is None:
            condition = "Numbers at the circuit: " + r["nominal"] + ". No layout yet: without its wires." if r else "No recorded results yet."
        prog = "/".join(filter(None, (self.p["programs"], self.p.program)))
        bench = self.ref if self.bench else f"{self.p['benches']}/{r['bench'] if r else 'tb_' + self.name}"
        from . import history
        edited = history.last(self.p, self.name)
        files = files or f"{self.ref}.sch, drawn by {prog}; netlist netlists/{self.name}.spice; results results/{cell}.json"
        run = run or f"start xschem in the project's folder, open {bench}.sch, press Netlist and Simulate: the nominal condition. All conditions: xsch.py simulate {cell}"
        key = [(WIRE, "wires and the names of nets"), (SIZE, "W / L in um, fingers, equal units m"), (CUR, "current of a branch, at its supply or ground"), (OP, "gm/ID, voltages, resistances"), (LAY, "for the layout: must be short, must be wide"), (0, "dashed frames A, B, C ...: devices that must match")]
        c = 140 + max(width(t, 0.24) for _, t in key)
        y = self.low() + 16 if y is None else y
        w = w or self.reach(x, 900)
        a = min(0.36 * w, 60 + max(width(self.name, 0.62, True), width(self.p.authors, 0.3, True), width(what, 0.27) if width(what, 0.27) < 620 else width(what, 0.27) / 2 + 60))
        cond = wrap(f"Drawn {date}. {condition}", 0.22, a - 28)
        b = w - a - c - 32
        ls = wrap(what, 0.27, a - 28)
        h = max(105 + 17 * len(ls) + 14 * len(cond), 18 + 19 * len(key))
        self.rect(x, y, x + a, y + h, DEV)
        self.text(x + 14, y + 10, self.name, 0.62, DEV, True, tag="title")
        self.text(x + 14, y + 49, "\n".join(ls), 0.27, TEXT)
        yy = y + 54 + 17 * len(ls)
        self.text(x + 14, yy, self.p.authors, 0.3, DEV, True)
        self.text(x + 14, yy + 24, f"State: {state}", 0.26, REV, True)
        self.text(x + 14, yy + 44, "\n".join(cond), 0.22, GREY)
        self.regions.append(("title", self.name, x, y, x + a, y + h))
        self.rect(x + a + 16, y, x + a + 16 + b, y + h, GREY)
        yy = y + 9
        for t, body in ([("Last edited", edited)] if edited else []) + [("Files", files), ("Run it yourself", run)]:
            self.text(x + a + 30, yy, t, 0.27, GREY, True, tag="box")
            yy = self.text(x + a + 30 + 118, yy + 1, "\n".join(wrap(body, 0.24, b - 150)), 0.24, TEXT, t == "Last edited", tag="edited" if t == "Last edited" else "") + 6
        if yy > y + h:
            self.bad.append(f"the box of the files needs {yy - y:.0f} units and has {h}: make the sheet wider or the texts shorter")
        c0 = x + w - c
        self.rect(c0, y, x + w, y + h, GREY)
        self.text(c0 + 14, y + 9, "Colours", 0.27, GREY, True)
        for i, (layer, t) in enumerate(key):
            self.rect(c0 + 104, y + 13 + i * 19, c0 + 118, y + 23 + i * 19, layer or MATCH[0], bool(layer), 0 if layer else 3)
            self.text(c0 + 126, y + 10 + i * 19, t, 0.24, TEXT)
        self.regions.append(("foot", self.name, x + a + 16, y, x + w, y + h))
        return history.box(self, x, y + h + 14, w)

    # ---- results ------------------------------------------------------------------------------------------------------------------------------
    def table(self, x, y, widths, rows, size=0.27, head=SPEC):
        """Rows of texts; the first row is the head. A cell may be (text, layer) or (text, layer, bold). Cells wrap. Returns the lower edge."""
        lh, w = EM * size * LINE, sum(widths)
        for r, row in enumerate(rows):
            cells = [(c if isinstance(c, tuple) else (c,)) for c in row]
            lines = [wrap(c[0], size, cw - 12, len(c) > 2 and c[2] or r == 0) for c, cw in zip(cells, widths)]
            n, xx = max(map(len, lines)), x
            for c, cw, ls in zip(cells, widths, lines):
                for i, ln in enumerate(ls):
                    if ln.strip():
                        self.text(xx + 6, y + 4 + i * lh, ln, size, c[1] if len(c) > 1 else (head if r == 0 else TEXT), r == 0 or (len(c) > 2 and c[2]))
                xx += cw
            y += n * lh + 7
            self.line(x, y, x + w, y, head if r == 0 else GRID)
        return y

    def results(self, x, y, w, size=0.25):
        """What the cell does against what it must do, from its recorded results; without them the command that has to run. Returns the lower edge."""
        self.text(x, y, "RECORDED RESULTS", 0.34, SPEC, True, tag="box")
        op = self.record
        if not op:
            from . import records
            self.text(x, y + 34, "\n".join(wrap(records.why(self.p, self.name, self.bench), 0.3, w, True)), 0.3, BAD, True, tag="none")
            self.regions.append(("results", "none", x, y, x + w, y + 90))
            return y + 90
        y = self.text(x, y + 26, "\n".join(wrap(op["head"], 0.22, w)), 0.22, TEXT)
        rows = [("Quantity", "Nominal", "Worst", "Limit", "Worst at")]
        for c in op["checks"].values():
            f, u = lambda v: v if isinstance(v, str) else sig(v, 4 if abs(v) >= 1000 else 3), c["unit"]  # noqa: E731
            lim = f"{f(c['min'])} to {f(c['max'])}" if "min" in c and "max" in c else f">= {f(c['min'])}" if "min" in c else f"<= {f(c['max'])}" if "max" in c else ""
            worst = "fails" if c["worst"] == "fails" else (f(c["worst"]) if not ("min" in c and "max" in c) else f"{f(c['low'])} to {f(c['high'])}") + f" {u}"
            rows.append((c["what"], f"{f(c['nominal'])} {u}" if c.get("nominal") is not None else "", (worst, GOOD if c["ok"] else BAD, True) if lim or not c["ok"] else worst, f"{lim} {u}" if lim else "", (c["at"], GREY)))
        r = w / 920
        e = self.table(x, y + 4, [v * r for v in (250, 120, 170, 140, 240)], rows, size)
        self.regions.append(("results", "table", x, y, x + w, e))
        return e

    def conditions(self, x, y, w, title, heads, rows, groups, size=0.23):
        """The exact values at every condition, in a table: whoever reviews it must not have to read them off a plot. heads: names of the first columns; rows: the texts in them, written once while they repeat. groups of
        columns: dicts name, cols (their heads), v (a list of values for every row, None: not simulated), f (how a number is written), min, max (limits, if there are any), q (groups with the same q show one quantity;
        None: no worst value). The worst value of every quantity is bold: green inside its limit, red outside, white where there is no limit. Returns the lower edge."""
        lh = EM * size * LINE + 3
        self.text(x, y, title, 0.27, TEXT, True, tag="conditions")
        top = y + 22
        lab = [max(width(t, size, True) for t in (h, *(r[i] for r in rows))) + 16 for i, h in enumerate(heads)]
        cw = (w - sum(lab)) / sum(len(g["cols"]) for g in groups)
        out = lambda g, v: "min" in g and v < g["min"] or "max" in g and v > g["max"]  # noqa: E731
        worst = worst_places(groups)
        at, end = x, top + (2 + len(rows)) * lh + 6
        for i, (h, b) in enumerate(zip(heads, lab)):
            self.text(at + 6, top + lh, h, size, SPEC, True)
            for r, row in enumerate(rows):
                if not r or row[: i + 1] != rows[r - 1][: i + 1]:
                    self.text(at + 6, top + 5 + (2 + r) * lh, row[i], size, TEXT, i == 0)
            at += b
        for i, g in enumerate(groups):
            n = len(g["cols"])
            if width(g["name"], size, True) > n * cw - 6:
                self.bad.append(f"'{title}': no room for '{g['name']}'")
            self.text(at + n * cw / 2, top, g["name"], size, SPEC, True, align="c")
            self.line(at, top, at, end, GRID)
            for c, h in enumerate(g["cols"]):
                self.text(at + (c + 0.5) * cw, top + lh, h, size, SPEC, True, align="c")
                for r, row in enumerate(g["v"]):
                    v, bold = row[c], (i, r, c) in worst
                    if v is None or isinstance(v, str):                       # not simulated, or simulated without a value: that is a fault
                        self.text(at + (c + 0.5) * cw, top + 5 + (2 + r) * lh, v or "-", size, BAD if v else GREY, bool(v), align="c")
                        continue
                    t = g.get("f", "{:g}").format(v)
                    if width(t, size, bold) > cw - 4:
                        self.bad.append(f"'{title}': no room for {t}")
                    self.text(at + (c + 0.5) * cw, top + 5 + (2 + r) * lh, t, size, BAD if out(g, v) else GOOD if bold and ("min" in g or "max" in g) else TEXT, bold, align="c")
            at += n * cw
        self.line(x, top + 2 * lh + 1, x + w, top + 2 * lh + 1, SPEC)
        for r in range(1, len(rows) + 1):
            if r == len(rows) or rows[r][0] != rows[r - 1][0]:
                self.line(x, top + 3 + (2 + r) * lh, x + w, top + 3 + (2 + r) * lh, GRID)
        self.regions.append(("plot", title, x, y, x + w, end))
        return end

    def pvt(self, x, y, w, title, keys=None, columns="temp", size=0.23):
        """The recorded values at every condition (corners, supplies, temperatures) as a table: one row for each combination, the values of `columns` beside each other. keys: which quantities; None: all that were simulated at
        every condition. Returns the lower edge."""
        if not self.record:
            return y
        from . import records
        return self.conditions(x, y, w, title, *records.grid(self.record, keys, columns), size=size)

    # ---- plots --------------------------------------------------------------------------------------------------------------------------------
    # ---- plots --------------------------------------------------------------------------------------------------------------------------------
    def _axes(self, x, y, w, h, title, xlab, ylab, xr, yr, xt, yt, xfmt, yfmt, size, xlog=False):
        """The functions from values to places of a plot, its frame, and a function that draws frame, grid and numbers when it is known where texts stand."""
        lh, lg = EM * size, math.log10 if xlog else (lambda v: v)
        self.text(x, y, title, 0.27, TEXT, True)
        x0, y0, x1, y1 = x + 62, y + 24, x + w - 8, y + h - 46
        px = lambda v: x0 + (lg(v) - lg(xr[0])) / (lg(xr[1]) - lg(xr[0])) * (x1 - x0)  # noqa: E731
        py = lambda v: y1 - (v - yr[0]) / (yr[1] - yr[0]) * (y1 - y0)  # noqa: E731

        def finish(room):
            ten = [k * 10 ** e for e in range(math.floor(lg(xr[0])), math.ceil(lg(xr[1])) + 1) for k in range(2, 10)] if xlog else []       # between the powers of ten
            plots.grid(self, (x0, y0, x1, y1), [px(v) for v in xt], [py(v) for v in yt], room, [px(v) for v in ten if xr[0] < v < xr[1]] if xlog else None)
            for v in yt:
                self.text(x0 - 6, py(v) - lh * 0.62, yfmt.format(v), size, TEXT, align="r")
            for v in xt:
                self.text(px(v), y1 + 4, xfmt(v) if callable(xfmt) else xfmt.format(v), size, TEXT, align="c")
            self.rect(x0, y0, x1, y1, GREY, tag="plot")
            self.text((x0 + x1) / 2, y1 + 20, xlab, size, TEXT, align="c")
            self.out.append(f"T {{{esc(ylab)}}} {x + 2:.5g} {(y0 + y1) / 2:.5g} 3 0 {size:g} {size:g} {{layer={TEXT} hcenter=true}}")
            self.regions.append(("plot", title, x, y, x + w, y + h))
        return px, py, (x0, y0, x1, y1), finish

    def plot(self, x, y, w, h, title, series, xlab, ylab, xr, yr, xt, yt, limits=(), xfmt="{:g}", yfmt="{:g}", size=0.22, xlog=False, notes=()):
        """Curves over a continuous axis: waveforms, sweeps. A curve ends where it leaves the frame, and carries its highest, its lowest and its last value where there is room. Values at corners, temperatures or supplies are
        no curve: they stand in a table (pvt, conditions). series: dicts x, y, layer, name, at (place of the name, in values), dash, values (False: no numbers at this curve); limits: (value, text, 'above' or 'below'). xlog:
        the x axis counts in powers of ten. notes: what a reader should see, measured on the curves (plots.py): peak, low, wide, delay, gap, passes, at, value, band. Returns the lower edge."""
        lh = EM * size
        px, py, frame, finish = self._axes(x, y, w, h, title, xlab, ylab, xr, yr, xt, yt, xfmt, yfmt, size, xlog)
        x0, y0, x1, y1 = frame
        self._viewed(x, y, w, title, xlab, xr, [(s.get("name") or ylab, ylab, s["x"], s["y"]) for s in series])
        name = lambda s: s.get("name") or ylab  # noqa: E731
        shown = [[(a, b) for a, b in zip(s["x"], s["y"]) if xr[0] <= a <= xr[1] and b is not None] for s in series]
        drawn = [[thin(q) for q in cut([(px(a), py(b)) for a, b in p], y0, y1)] for p in shown]
        room = plots.Room(self, frame, size, [q for d in drawn for q in d] + [[(x0, py(v)), (x1, py(v))] for v, _, _ in limits])
        for v, n, where in limits:
            room.text(x1 - 5, py(v) - lh * 1.12 if where == "above" else py(v) + 2, n, GREY, "r", False)
        for s in series:
            if s.get("at"):
                room.text(px(s["at"][0]), py(s["at"][1]) - lh * 0.6, s["name"], s["layer"], "l")
        self._notes(title, room, notes, {name(s): tuple(zip(*p)) for s, p in zip(series, shown) if p}, lambda n: (px, py), xlab, ylab)
        told = {n["name"] for n in notes if n["kind"] == "peak" and n["sign"] > 0}
        dots = plots.numbers(room, [([q for q in p if yr[0] <= q[1] <= yr[1]], s["layer"], name(s) in told) for s, p in zip(series, shown) if s.get("values", True)], px, py)
        finish(room.taken)
        for v, _, _ in limits:
            self.line(x0, py(v), x1, py(v), GREY, dash=5)
        for s, d in zip(series, drawn):
            for q in d:
                self.curve(q, s["layer"], s.get("dash", 0))
        room.draw()
        for d in dots:
            self.dot(*d)
        return y + h

    def curve(self, q, layer, dash=0):
        """A curve through places of the sheet, as a band of its colour; a dashed one stays a thin line."""
        if dash:
            for a, b in zip(q, q[1:]):
                self.line(*a, *b, layer, dash)
        else:
            p = plots.ribbon(q)
            if p:
                self.poly(p, layer, True, tag="curve")

    def dot(self, x, y, layer, r=2.4):
        self.out.append(f"A {layer} {x:.5g} {y:.5g} {r:g} 0 360 {{fill=full xsch=note}}")

    def _notes(self, title, room, notes, curves, axes, xlab, ylab):
        for b in plots.notes(room, notes, curves, axes, plots.unit(xlab), plots.unit(ylab), GOOD):
            self.bad.append(f"the plot '{title[:40]}': {b}")

    def _viewed(self, x, y, w, title, xlab, xr, curves):
        """Keeps the curves of a plot for the viewer in xschem's window (waves/<sheet>.txt), and puts its link at the right end of the plot's title: Ctrl and a click open it."""
        self.waves.append((title, xlab, xr, curves))
        if self.p.find(VALUES, False):
            room = w - width(title, 0.27, True)
            t = next((t for t in ("values: Ctrl click", "values") if room > width(t, 0.22) + 36), "")
            self.put(VALUES, f"h{len(self.waves)}", x + w, y + (7 if t or room > 20 else 19), descr=t, tclcommand=f"xsch_values {self.name} {len(self.waves)}")

    def data(self):
        """What the plots of the sheet show, for the viewer; None when it has none."""
        num = lambda v: f"{v:.5g}"  # noqa: E731
        out = [f"# The curves of the sheet {self.name} for the viewer in xschem's window, written by xsch.py draw from the recorded results"]
        for k, (title, xlab, xr, curves) in enumerate(self.waves, 1):
            out.append(f"plot\t{k}\t{title}\t{xlab}\t{num(xr[0])}\t{num(xr[1])}")
            for name, unit, xs, ys in curves:
                p = [(a, b) for a, b in zip(xs, ys) if b is not None]
                out += [f"curve\t{name}\t{unit}", " ".join(num(a) for a, _ in p), " ".join(num(b) for _, b in p)]
        return "\n".join(out) + "\n" if self.waves else None

    def histogram(self, x, y, w, h, title, values, xlab, xr, xt, bins=20, limits=(), layer=S2, size=0.22, xfmt="{:g}"):
        """How often a value comes out of many random chips. limits: (value, text). Returns the lower edge."""
        d = (xr[1] - xr[0]) / bins
        n = [0] * bins
        for v in values:
            n[min(bins - 1, max(0, int((v - xr[0]) / d)))] += 1
        top = max(n)
        step = next(s for s in (1, 2, 5, 10, 20, 50, 100, 200, 500, 1000) if top / s <= 5)
        yr = (0, step * (top // step + 1))
        px, py, (x0, y0, x1, y1), finish = self._axes(x, y, w, h, title, xlab, "chips", xr, yr, xt, range(0, yr[1] + 1, step), xfmt, "{:g}", size)
        mid, room = sum(xr) / 2, plots.Room(self, (x0, y0, x1, y1), size, [])
        for v, t in limits:
            room.text(px(v) + (4 if v >= mid else -4), py(yr[1]) + 5, t, GREY, "l" if v >= mid else "r")
        finish(room.taken)
        for i, k in enumerate(n):
            if k:
                self.rect(px(xr[0] + i * d) + 1, py(k), px(xr[0] + (i + 1) * d) - 1, y1, layer, True, tag="bar")
        for v, _ in limits:
            self.line(px(v), y0, px(v), y1, GREY, dash=5)
        room.draw()
        return y + h

    def stack(self, x, y, w, h, title, t, rows, tr, marks=(), size=0.22, note="", unit="ns", notes=()):
        """Signals above each other on one time axis, each between its own 0 and its highest value. rows: (name, values, highest, layer); unit: of the time; marks: events (time, text), written above their line; a mark that is
        only a number is a number of the axis, and without such marks the axis has round times. A signal that is no logic level gets its scale at the right and its highest, lowest and last value. notes: delays and widths,
        measured on the curves (plots.py). note: a line under the axis. Returns the lower edge."""
        lh, level = EM * size, lambda v: sum(min(abs(q), abs(q - max(v))) < 0.08 * max(map(abs, v)) for q in v) > 0.8 * len(v) if max(map(abs, v)) else True  # noqa: E731
        plain = [level([a for a in v if a is not None]) for _, v, _, _ in rows]
        self.text(x, y, title, 0.27, TEXT, True)
        axis = [(v, q) for v, q in marks if re.fullmatch(r"\s*-?[\d.]+(\s*\w+)?\s*", q)]
        event = [m for m in marks if m not in axis and m[1].strip()]
        axis = axis or [(v, f"{v:g}") for v in plots.nice(*tr)]
        x0, x1 = x + 74, x + w - (8 if all(plain) else 14 + max(width(sig(top), size) for _, _, top, _ in rows))
        y0, y1 = y + (46 if event else 30), y + h - (40 if note else 24)
        px = lambda v: x0 + (v - tr[0]) / (tr[1] - tr[0]) * (x1 - x0)  # noqa: E731
        dy = (y1 - y0) / len(rows)
        place = lambda k: (y0 + dy * (k + 0.88), y0 + dy * (k + 0.2))  # noqa: E731
        axes = {name: (px, (lambda b, a, top: lambda v: b - (v / top) * (b - a))(*place(k), top)) for k, (name, _, top, _) in enumerate(rows)}
        shown = {name: [(a, b) for a, b in zip(t, v) if tr[0] <= a <= tr[1] and b is not None] for name, v, _, _ in rows}
        drawn = [[thin(q) for q in cut([(px(a), axes[n][1](b)) for a, b in shown[n]], place(k)[1] - 0.16 * dy, place(k)[0] + 0.1 * dy)] for k, (n, *_) in enumerate(rows)]
        self._viewed(x, y, w, title, unit, tr, [(n, "", *zip(*shown[n])) for n, *_ in rows if shown[n]])
        room = plots.Room(self, (x0, y0, x1, y1), size, [q for d in drawn for q in d] + [[(x0, place(k)[0]), (x1, place(k)[0])] for k in range(len(rows))] + [[(px(v), y0), (px(v), y1)] for v, _ in event])
        self._notes(title, room, notes, {n: tuple(zip(*q)) for n, q in shown.items() if q}, lambda n: axes[n or rows[0][0]], unit, "")
        dots, whole = [], room.frame
        for k, (name, _, top, layer) in enumerate(rows):
            if not plain[k] and shown[name]:
                b, a = place(k)
                self.text(x1 + 6, a - lh * 0.62, sig(top), size, layer)
                self.text(x1 + 6, b - lh * 0.62, "0", size, layer)
                room.frame = (x0, y0 + dy * k, x1, y0 + dy * (k + 1))
                dots += plots.numbers(room, [(shown[name], layer, False)], *axes[name])
        room.frame = whole
        plots.grid(self, whole, [px(v) for v, _ in axis], [], room.taken)
        for k in range(len(rows)):
            self.line(x0, place(k)[0], x1, place(k)[0], GRID)
        self.line(x0, y1, x1, y1, GREY)
        for v, q in axis:
            self.text(px(v), y1 + 3, q, size, TEXT, align="c")
        for v, q in event:
            self.line(px(v), y0, px(v), y1, plots.NOTE, dash=4)
            self.text(px(v), y0 - lh * 1.12, q, size, plots.NOTE, True, align="c")
        if not any(re.search(r"[a-zA-Z]", q) for _, q in axis):       # the unit at the end of the axis, unless its numbers carry it
            last = max((px(v) + width(q, size) / 2 for v, q in axis), default=x0)
            self.text(max(x1, last + 5 + width(unit, size)), y1 + 3, unit, size, TEXT, align="r")
        for (_, _, _, layer), d in zip(rows, drawn):
            for q in d:
                self.curve(q, layer)
        for k, (name, _, _, layer) in enumerate(rows):
            self.text(x0 - 6, sum(place(k)) / 2 - lh * 0.62, name, size, layer, True, align="r")
        room.draw()
        for d in dots:
            self.dot(*d)
        if note:
            self.text(x0, y1 + 3 + lh * LINE, note, size, GREY)
        self.regions.append(("plot", title, x, y, x + w, y + h))
        return y + h

    # ---- file ---------------------------------------------------------------------------------------------------------------------------------
    def write(self):
        """The text of the finished sheet: the frames round matched devices come in here, last of all."""
        if self.matching is not None or self.groups:
            groups, note, self.groups, self.matching = self.groups, self.matching or "none", [], None
            self._frames(groups, note)
        return self._file()

    def _file(self):
        return texts.HEAD + "G {}\nK {}\nV {}\nS {}\nE {}\n" + "\n".join(self.out) + "\n"

    # ---- devices that must match ------------------------------------------------------------------------------------------------------------------
    def _frames(self, groups, note):
        from . import geometry as G
        fault = lambda t: self.wrong.append(("match-frame", t))  # noqa: E731
        d = G.Drawing(self.p, text=self._file())
        part = {i.name: i for i in d.inst if i.lines and not i.ref.startswith(DEVS + "lab_") and i.ref not in (*PORT.values(), GROUND, SUPPLY, OPEN, CODE)}
        solid = [ln for i in d.inst for ln in i.lines]
        held = set()
        if len(groups) > len(MATCH):
            fault(f"{len(groups)} groups, at most {len(MATCH)}: make blocks with their own sheets")
        for key, col, (text, frames) in zip("ABCDEF", MATCH, groups):
            todo = f"{key}: {text}"
            for f in frames:
                lost = [p for p in f.split() if not fnmatch.filter(part, p)]
                own = [i for n, i in part.items() if any(fnmatch.fnmatchcase(n, p) for p in f.split())]
                if lost or not own:
                    fault(f"group {key}: there is no device {' '.join(lost) or '(no name given)'}")
                    continue
                held |= {i.name for i in own}
                box, cost = min((self._around(G, d, own, part, m) for m in (8, 12, 16, 20, 5)), key=lambda x: x[1])
                if cost >= 100:
                    fault(f"group {key}: no clean frame round {f}: another device or a text stands in its way")
                self.rect(*box, col, dash=6)
                x1, y1, x2, y2 = box
                d.lines += [(x1, y1, x2, y1), (x2, y1, x2, y2), (x2, y2, x1, y2), (x1, y2, x1, y1)]
                for t in dict.fromkeys((todo, "\n".join(wrap(todo, 0.24, max(x2 - x1, 80), True)), key)):
                    w, h = width(t, 0.24, True), EM * 0.24 * (1 + LINE * t.count("\n"))
                    xs = [x1 + 8 * k for k in range(int(max(0, x2 - x1 - w) // 8) + 1)] + [x2 - w, x1 + 5] + [x1 + 8 * k for k in range(int((x2 - x1) // 8))]
                    ys = [y1 + 8 * k for k in range(int(max(0, y2 - y1 - h) // 8) + 1)]
                    spots = [(x, y) for y in (y1 - h - 1, y2 + 1, y1 + 1, y2 - h - 1) for x in xs] + [(x, y) for x in ((x2 + 4,) if "\n" in t else (x2 + 4, x1 - w - 4)) for y in ys]
                    at = next((q for q in spots if self._free(G, d, solid, G.Text(t, *q, 0.24, "weight=bold"))), None)
                    if at:
                        self.text(*at, t, 0.24, col, True)
                        d.all_texts.append(G.Text(t, *at, 0.24, "weight=bold"))
                        todo = todo if t == key else key
                        break
                else:
                    fault(f"group {key}: no room for its letter at {f}")
            if todo != key:
                fault(f"group {key}: no room for '{text}': make it shorter, or leave more room round the devices")
        named = [n for n in dict.fromkeys(re.findall(r"\w+", note)) if n in part]
        if note.lower().startswith("none"):
            if groups:
                fault("the layout notes say that nothing has to match, but there are frames")
        elif not self.bench:
            miss = [n for n in named if n not in held]
            if miss:
                fault(f"{', '.join(miss)}: named in the matching line of the layout notes, but in no frame")
            if not named and not groups:
                fault("the matching line of the layout notes names no device and there is no frame")

    @staticmethod
    def _around(G, d, own, part, m):
        """A frame round some devices, m from them; a text or a sign at its edge is taken in. Returns the frame and what is wrong with it: 100 for every other device in it and every text or symbol on its edge."""
        b = [f(v) for f, v in zip((min, min, max, max), zip(*[x for i in own for x in (i.box, *(t.box for t in i.texts))]))]
        b = [b[0] - m, b[1] - m, b[2] + m, b[3] + m]
        cut = lambda q: G.meet(q, b) and not (b[0] <= q[0] and b[1] <= q[1] and q[2] <= b[2] and q[3] <= b[3])  # noqa: E731
        for _ in range(12):
            on = [q for q in [t.box for t in d.all_texts] + [i.box for i in d.inst if i.name not in part] if cut(q) and max(b[0] - q[0], b[1] - q[1], q[2] - b[2], q[3] - b[3]) < 100]
            if not on:
                break
            q = on[0]
            b = [min(b[0], q[0] - 4), min(b[1], q[1] - 4), max(b[2], q[2] + 4), max(b[3], q[3] + 4)]
        alien = sum(G.meet(i.box, b) for i in part.values() if i not in own) + sum(cut(t.box) for t in d.all_texts) + sum(cut(i.box) for i in d.inst if i.lines)
        along = sum(abs(w[0] - x) < 4 and min(max(w[1], w[3]), b[3]) - max(min(w[1], w[3]), b[1]) > 8 for w in d.wires + d.lines if w[0] == w[2] for x in b[::2])
        along += sum(abs(w[1] - y) < 4 and min(max(w[0], w[2]), b[2]) - max(min(w[0], w[2]), b[0]) > 8 for w in d.wires + d.lines if w[1] == w[3] for y in b[1::2])
        return b, 100 * alien + 10 * along + 0.01 * m

    def _free(self, G, d, solid, t):
        """Nothing lies under this text, and it is in no table, plot or box."""
        x1, y1, x2, y2 = t.box
        return x1 > 5 and y1 > 5 and not any(G.meet(t.box, r[2:]) for r in self.regions) and not any(G.overlap(w, t.box) > 0 for w in d.wires + d.lines + solid) and not any(G.meet(t.box, q.box, 1) for q in d.all_texts)


def worst_places(groups):
    """{(group, row, column)} of the worst value of every quantity in a table of conditions: the one with the least room to its limit; without a limit the largest."""
    def room(g, v):
        r = ([(g["max"] - v) / (abs(g["max"]) or 1)] if "max" in g else []) + ([(v - g["min"]) / (abs(g["min"]) or 1)] if "min" in g else [])
        return min(r) if r else -abs(v)
    spots = {}
    for i, g in enumerate(groups):
        for r, row in enumerate(g["v"]):
            spots.setdefault(g.get("q", i), []).extend((room(g, v), i, r, c) for c, v in enumerate(row) if isinstance(v, (int, float)))
    return {min(s)[1:] for q, s in spots.items() if q is not None and s}


CURVES = (S1, S2, S3, S4)
