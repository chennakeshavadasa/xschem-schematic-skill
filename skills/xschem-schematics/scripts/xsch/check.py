"""Checks sheets against the rules of SKILL.md: wires, texts, devices, symbols, numbers, notes, circuit.

Every rule stands in RULES: what it finds, and how to repair it. A sheet that a program of the project draws has to keep all of them. For any other .sch file only the rules about the drawing, the devices and the symbols count.
A program may break a rule on purpose: ACCEPT = [(rule, pattern, reason)]. The pattern is searched in "place: text" of the finding. An entry that fits no finding is a finding itself."""
import math
import os
import re

from . import build, bus, lvs, netlist, records
from .geometry import Drawing, far, meet, on, overlap
from .layers import CUR
from .sheet import LAYOUT, REVIEW
from .strokes import roles
from .texts import attributes, records as objects
from .tools import Problem
from .values import UNIT, few, sig

RULES = {
    # ---- wires
    "slanted-wire": ("a wire is neither level nor upright, and is not one of the two crossed connections of a latch", "draw it in level and upright pieces; s.wire() makes one turn by itself. s.cross() and s.latch() are for two devices of which each drives the other"),
    "loose-end": ("a wire ends on no pin and on no other wire", "lead it to the pin, for example s.wire(m1.D, ...), or take the piece away"),
    "four-meet": ("four or more wires meet in one point", "move one branch by 10 or 20 units, so that at most three meet at a dot"),
    "wire-through-device": ("a wire runs through a symbol", "lead the wire round the symbol, or move the symbol"),
    "wire-under-text": ("a wire runs under a text", "move the text or the wire"),
    "named-net": ("parts of a net are joined only by its name", "draw the wire; a name in its place is for supplies, grounds, bias lines (setting 'bias' in xsch.json) and one long run on a sheet"),
    "two-names": ("one piece of wire has two names, so two nets are joined", "take one of the names away, or separate the wires"),
    "wire-over-wire": ("two wires lie over each other: they are one net, and the window shows a single line", "draw the line once, or move one of the two wires"),
    "open-pin": ("a pin of a device is joined with nothing", "draw its wire; an output that stays open on purpose gets s.open()"),
    "loose-name": ("the name of a net lies on no wire and on no pin", "put it exactly on the wire: one unit beside it, and the wire has another name without any message"),
    "bus-width": ("a net has not as many bits as the pins on it take: xschem uses its bits again from the start, or leaves the last ones out, without a message", "make the two widths equal; one net for all members of an array has a name without a range"),
    "lone-port": ("a pin of the cell that nothing on its sheet uses", "lead its wire to a device, or take the pin away; is its name the one of the net?"),
    "two-outputs": ("two outputs drive one net", "is a wire laid over another one, or a name used twice? What is meant so (outputs that can switch off, currents that are added) goes into ACCEPT"),
    "undriven": ("nothing drives a net: only gates, inputs and capacitors hang on it", "look at its name and at its wire: a gate line that lost its diode has no drain on it"),
    "idle-net": ("nothing uses a net of the cell: a single pin, or drains alone", "look for the wire or the name that is missing: the gate line of a diode, the output; an output that stays open on purpose gets s.open()"),
    "off-grid": ("a symbol or the end of a wire is not on the grid of 10", "move it to multiples of 10: beside the grid a wire can miss a pin without showing it"),
    "unnamed-pin": ("a pin of the sheet or a net name is empty", "give it a name (attribute lab)"),
    # ---- texts
    "text-over-text": ("two texts lie over each other or touch", "move one of them; s.beside() and s.gmid() put lines under each other"),
    "text-over-line": ("a text lies on a line of a symbol, a frame or a curve, or touches it", "move the text, or make the frame larger"),
    "no-room": ("the drawing kit found no room for something it had to write", "make the box or the table wider, or the text shorter"),
    # ---- devices
    "missing-symbol": ("a symbol file is not found: the window shows a box MISSING SYMBOL", "write its name as xschem finds it (xsch.py symbols WORD), or complete the search path with xsch.py init ."),
    "invented-device": ("a device has a symbol that belongs neither to the kit nor to xschem", "use the kit's own symbol (xsch.py kinds, xsch.py symbols WORD)"),
    "other-model": ("a device has another model than its symbol in the kit, or one that the project does not allow", "take the symbol that belongs to the model; allowed models stand in the setting 'models' of xsch.json"),
    "ideal-in-cell": ("an ideal element (source, resistor, capacitor, ...) stands inside a cell", "use a device of the kit, or move the element to the bench"),
    "large-device": ("a single large device: a finger of a transistor over 10 um or more than 2 fingers in a unit, a capacitor over 10 um a side, a resistor over 20 um long",
                     "draw equal units: a transistor or a capacitor many times (m=...), resistors in series; the limits are settings of xsch.json (finger_um, fingers, length_um, cap_um, res_um)"),
    "too-small": ("a transistor is smaller than the kit allows", "make its finger wider or its length larger (smallest sizes: the adapter of the kit)"),
    "size-digits": ("a width or a length has more significant digits than a process can hold", "round it: xsch.few(4.00759) is 4; the number of digits is a setting of xsch.json (digits)"),
    "match-frame": ("devices that must match do not stand in a dashed frame with a letter and a colour, or the layout notes name others", "s.match('input pair', 'M1 M2'); the matching line of the layout notes names the same devices, or says none"),
    "size-grid": ("a size is not on the kit's grid, so it cannot be laid out", "round the width of a finger and the length to the grid"),
    "always-off": ("a transistor has its gate on its own source, so it never conducts", "lead the gate to the drain (a diode) or to its line; a device that is meant to stay off goes into ACCEPT"),
    "series-transistors": ("two transistors in series on one gate line imitate a longer one", "use one length that the kit has; if the row is wanted, list the reason in ACCEPT"),
    "name-twice": ("two devices have the same name", "give every device its own name"),
    "too-many-devices": ("more devices on one sheet than a reader can take in", "make blocks with their own sheets and symbols (setting 'devices' in xsch.json)"),
    "colours": ("the project's xschemrc sets colours of its own", "take the lines with dark_colors, light_colors or cadlayers out: a sheet looks the same in every window"),
    # ---- symbols of one's own cells
    "empty-symbol": ("the symbol of a cell is an empty box", "draw a small picture of the circuit inside (references/symbols.md)"),
    "sign-missing": ("an input lacks its sign: plus and minus at an amplifier or comparator, the triangle of a clock, the ring of an input that acts when low", "let symbol() draw it, or name the pin for what it is (more words after the direction: plus, minus, clock, ring)"),
    "lead": ("a pin of a symbol has no straight lead that touches the picture", "draw a level or upright line from the pin to the picture"),
    "pin-name": ("a pin of a symbol does not show its name", "write the name beside its lead"),
    "step": ("a line in a symbol has a step in it", "lead the line straight, or let the two parts stand on one height"),
    "symbol-ports": ("the pins of a symbol are not those of its sheet", "make names and directions the same in both"),
    "no-sheet": ("a cell has a symbol but no sheet, or a symbol whose type keeps xschem from reading the sheet, so nothing of it reaches the netlist",
                 "draw its sheet beside the symbol (type=subcircuit), or mark a symbol that lives from the code of a bench with bench=True"),
    # ---- numbers
    "size-shown": ("a transistor does not show its W, L, fingers and units", "draw it with s.dev(): it writes them beside the symbol"),
    "gmid-shown": ("a transistor that conducts in saturation and has a recorded gm/ID does not show it", "s.gmid(m1, m2, ...)"),
    "typed-number": ("a current or a gm/ID on the sheet is not a recorded one", "take it from the results: s.current(node, s.op(m1, 'id')), s.gmid(m1)"),
    "current-place": ("the current of a branch does not stand at a node of a supply or a ground", "write it where the branch meets its supply or its ground, never in the middle of the branch"),
    "current-arrow": ("a current is written with an arrow", "write only the value: the node says which branch it is"),
    "current-twice": ("the current of one branch stands at both of its ends", "keep the value at the ground and take the one at the supply away"),
    "total-current": ("the current of the whole cell does not stand at its supply pin", "s.current(place of the supply pin, sum of the branches, 'a')"),
    "markers": ("a plot holds markers: values over corners, temperatures or supplies have to stand in a table", "s.pvt() or s.conditions() writes the exact values; a plot is for a continuous axis"),
    "no-table": ("the values over corners, temperatures and supplies do not stand in a table", "s.pvt(x, y, w, title)"),
    "curve-outside": ("a curve leaves the frame of its plot", "s.plot() ends it at the frame; make the range of the axis larger where the curve matters"),
    # ---- what a reviewer needs
    "box-missing": ("a part that every sheet needs is missing: a box, a heading of the notes, a line of the title", "s.notes(), s.results(), s.title(); a bench also s.code(). A heading without content says 'none'"),
    "empty-area": ("a large part of the sheet is empty", "move a box, a table or a plot there, or make the sheet smaller (setting 'empty' in xsch.json: largest share)"),
    "no-results": ("the sheet has no recorded results", "write sim/<cell>.json and run xsch.py simulate <cell>"),
    "old-results": ("the recorded results do not belong to the circuit any more", "run xsch.py simulate <cell>"),
    "limit-missed": ("a recorded value is beyond its limit", "change the circuit, or change the specification with the person who set it; say it first in the report"),
    # ---- circuit
    "unused-pin": ("a pin of the cell stands in its .subckt line and in no line of its netlist", "its net has another name there: of two names on one wire xschem takes the one that stands first in the file"),
    "global-net": ("a sign of a supply or a ground makes its net global: it takes the net away from the pins of this name in every block", "s.supply() and s.ground() write global=false"),
    "model-pins": ("a model in the code of a bench has other pins than its symbol, or the same in another order", "write its .subckt line with the pins in the order of the symbol: only the order counts"),
    "reference": ("the circuit is not that of its reference netlist", "repair the drawing or the reference; a wanted difference is listed in DEVIATE"),
    "exception-unused": ("an exception is listed that nothing needs", "take the entry out of ACCEPT"),
}
LABEL = {"label", "ipin", "opin", "iopin", "show_label"}              # symbols that only give a net its name
QUIET = LABEL | {"noconn", "stop", "probe", "scope", "launcher", "logo", "netlist_commands", "annotator", "bus_tap", "ic", "short", "pad"}       # symbols that are no device
WAYS = {"ipin": "in", "opin": "out", "iopin": "inout"}
AMPLIFIER = re.compile(r"\b(ampli\w*|compara\w*|ota|op-?amps?)\b", re.I)


class Finding:
    """One fault: the rule, the file, what and where on the sheet. reason: why it is accepted, or an empty text."""
    def __init__(self, rule, where, text, reason=""):
        self.rule, self.where, self.text, self.reason = rule, where, text, reason

    def show(self):
        return dict(rule=self.rule, where=self.where, text=self.text, **(dict(reason=self.reason) if self.reason else dict(repair=RULES[self.rule][1])))


def at(p):
    return f"({p[0]:g}, {p[1]:g})"


def brief(t):
    """The beginning of a text, in quotation marks."""
    t = " ".join(t.split())
    return f"'{t[:28] + '...' if len(t) > 31 else t}'"


# ---- the sheet as the rules see it --------------------------------------------------------------------------------------------------------------
class Nets:
    """What is joined with what: pieces, as they are drawn, and names, which join pieces."""
    def __init__(self, d):
        n = len(d.wires)
        self.d, self.up = d, list(range(n + len(d.pins)))
        first = {}
        for k, (_, _, p) in enumerate(d.pins):
            self.join(n + k, first.setdefault(p, n + k))
            for j, w in enumerate(d.wires):
                if on(p, w):
                    self.join(n + k, j)
        for i, w in enumerate(d.wires):
            for j, v in enumerate(d.wires[:i]):
                if any(on(p, v) for p in (w[:2], w[2:])) or any(on(p, w) for p in (v[:2], v[2:])):
                    self.join(i, j)
        self.names, self.pin, self.members = {}, {}, {}
        for k in range(len(self.up)):
            self.members.setdefault(self.root(k), []).append(k)
        for k, (i, pin, _) in enumerate(d.pins):
            r = self.root(n + k)
            self.pin[id(i), pin] = r
            if i.sym.type in LABEL and i.a.get("lab"):
                self.names.setdefault(r, set()).add(i.a["lab"].lower())
        for i in d.inst:                                              # a tap: the net at its pin tap is one bit of the bus at its pin bus
            if i.sym and i.sym.type == "bus_tap" and {"tap", "bus"} <= set(i.pins) and self.pin[id(i), "bus"] in self.names:
                self.names.setdefault(self.pin[id(i), "tap"], set()).add(bus.base(min(self.names[self.pin[id(i), "bus"]])) + i.a.get("lab", "").lower())

    def root(self, k):
        while self.up[k] != k:
            self.up[k] = self.up[self.up[k]]
            k = self.up[k]
        return k

    def join(self, a, b):
        self.up[self.root(a)] = self.root(b)

    def points(self, piece):
        """The ends of wires and the pins of a piece."""
        n = len(self.d.wires)
        return {p for k in self.members[piece] for p in ((self.d.wires[k][:2], self.d.wires[k][2:]) if k < n else (self.d.pins[k - n][2],))}

    def net(self, i, pin):
        """The name of the net at a pin, or the number of its piece where it has none."""
        r = self.pin[id(i), pin]
        return min(self.names[r]) if r in self.names else r

    def singles(self, piece):
        """The nets of a piece one by one: the bits of a bus. Without a name xschem gives it as many as the smallest part on it takes."""
        if piece in self.names:
            return bus.names(min(self.names[piece]))
        n = min((bus.width(i.name) * bus.width(p) for i, p, _ in (self.d.pins[k - len(self.d.wires)] for k in self.members[piece] if k >= len(self.d.wires)) if i.sym.type not in QUIET), default=1)
        return tuple(f"#{piece}[{k}]" if n > 1 else f"#{piece}" for k in range(n))

    def bits(self, i, pin):
        """[(member of the array i, its bit of the pin, the net it gets)]"""
        nets, one = self.singles(self.pin[id(i), pin]), bus.names(pin)
        return [(m, b, nets[(j * len(one) + k) % len(nets)]) for j, m in enumerate(bus.names(i.name)) for k, b in enumerate(one)]


class Look:
    """A sheet with everything that the rules ask about it."""
    def __init__(self, project, ref, program=None):
        self.p, self.ref, self.name, self.program, self.bench = project, ref, os.path.basename(ref), program, project.is_bench(ref)
        path = project.path(ref + ".sch")
        if not os.path.exists(path):
            raise Problem(f"There is no {ref}.sch yet. Run: xsch.py draw")
        with open(path, errors="replace") as f:
            self.text = f.read()
        self.d = Drawing(project, text=self.text)
        self.nets = Nets(self.d)
        self.dev = [i for i in self.d.inst if i.pins and i.sym.type not in QUIET]
        self.mos = [i for i in self.dev if {"D", "G", "S"} <= set(i.pins) and project.owner(i.ref) == "kit" and project.kit.mos(model(i))]
        self.record = records.of(project, self.name, self.bench) if program else None

    def rail(self, piece):
        """'supply', 'ground' or '' for a piece of wire."""
        n = self.nets.names.get(piece, ())
        return "ground" if any(map(self.p.ground, n)) else "supply" if any(map(self.p.supply, n)) else ""


def model(i):
    """The model of a placed device; a symbol without this attribute has it as its name."""
    return i.a.get("model") or os.path.basename(i.ref).rsplit(".", 1)[0]


def size(s, i):
    """{w, l (metres), ng, m} of a placed device of the kit; what is no number is left out."""
    names = {v.lower() for v in s.p.kit.names.values()}
    v = s.p.kit.size(model(i), {k: x for k, x in i.a.items() if k.lower() in names})
    return {k: x for k, x in v.items() if k in ("w", "l", "ng", "m") and isinstance(x, float)}


# ---- wires --------------------------------------------------------------------------------------------------------------------------------------
def through(w, i, e=0.37):
    """Does a wire cut through the strokes of a symbol? It is looked at a little to both sides, so that a stroke that only ends at the wire does not count."""
    k = int(w[0] == w[2])                                             # 1: upright
    lo, hi, v = *sorted((w[k], w[k + 2])), w[1 - k]

    def cut(v):
        for ln in i.lines:
            s, t, u, q = (ln[k], ln[1 - k], ln[k + 2], ln[3 - k])
            if (t - v) * (q - v) < 0 and lo + 1 < s + (u - s) * (v - t) / (q - t) < hi - 1:
                return True
        return False
    return cut(v - e) and cut(v + e)


def cross(a, b):
    """Do two lines cut each other, not only touch?"""
    side = lambda p, q, r: (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])  # noqa: E731
    p, q, r, t = a[:2], a[2:], b[:2], b[2:]
    return side(p, q, r) * side(p, q, t) < 0 and side(r, t, p) * side(r, t, q) < 0


def mirrored(w, v):
    """Is one slanted wire the mirror image of the other, left and right or top and bottom, so that they cross in the middle?"""
    for k in (0, 1):                                                  # k: the axis along which they are mirrored
        a, b = (sorted((q[:2], q[2:]), key=lambda p: p[1 - k]) for q in (w, v))
        if all(abs(p[1 - k] - q[1 - k]) < 0.1 for p, q in zip(a, b)) and abs(a[0][k] + b[0][k] - a[1][k] - b[1][k]) < 0.1 and (a[0][k] - b[0][k]) * (a[1][k] - b[1][k]) < 0:
            return True
    return False


def slanted(s):
    """Slanted wires are for one thing: the two connections of a latch, drawn as lines that cross. Each needs its mirror image that it crosses, and in the circuit two devices of which each drives the other."""
    todo = [w for w in s.d.wires if w[0] != w[2] and w[1] != w[3]]
    if not todo:
        return
    out, inp = {}, {}
    for i in s.dev:
        for n in i.pins:
            q = ("out" if n == "D" else "in" if n == "G" else "") if {"D", "G", "S"} <= set(i.pins) else i.sym.ways.get(n, "")
            for way, use in ((("out", "output", "inout"), out), (("in", "input", "inout"), inp)):
                if q in way:
                    use.setdefault(s.nets.net(i, n), set()).add(i.name)
    net = {}
    for k, w in enumerate(s.d.wires):
        r = s.nets.root(k)
        net[w] = min(s.nets.names[r]) if r in s.nets.names else r
    for w in todo:
        v = next((v for v in todo if v != w and mirrored(w, v)), None)
        if not v:
            yield f"the wire from {at(w[:2])} to {at(w[2:])}"
        elif w < v:
            a, b = net[w], net[v]
            both = lambda x, y: out.get(x, set()) & inp.get(y, set())  # noqa: E731
            if not (both(a, b) and both(b, a)):
                yield f"the crossed wires at {at(w[:2])} and {at(v[:2])} join no latch: there are no two devices of which each drives the other"


def over(w, v):
    """Do two wires lie over each other along a line, by more than a point?"""
    k = int(w[0] == w[2])                                             # 1: upright
    return w[1 - k] == w[3 - k] == v[1 - k] == v[3 - k] and min(max(w[k], w[k + 2]), max(v[k], v[k + 2])) > max(min(w[k], w[k + 2]), min(v[k], v[k + 2]))


def wires(s):
    d, ends, pins = s.d, s.d.ends(), {p for _, _, p in s.d.pins}
    for n, w in enumerate(d.wires):
        for v in d.wires[:n]:
            if over(w, v):
                yield "wire-over-wire", f"the wires from {at(v[:2])} to {at(v[2:])} and from {at(w[:2])} to {at(w[2:])}"
    off = lambda p: any(abs(v / 10 - round(v / 10)) > 1e-6 for v in p)  # noqa: E731
    for t in slanted(s):
        yield "slanted-wire", t
    for w in d.wires:
        for p in (w[:2], w[2:]):
            if p not in pins and ends[p] == 1 and not any(on(p, v, True) for v in d.wires):
                yield "loose-end", f"a wire ends at {at(p)} on nothing"
            if off(p):
                yield "off-grid", f"the end of a wire at {at(p)}"
        for i in d.inst:
            if through(w, i) if w[0] == w[2] or w[1] == w[3] else any(cross(w, ln) for ln in i.lines):
                yield "wire-through-device", f"the wire from {at(w[:2])} to {at(w[2:])} runs through {i.name}"
        for t in d.all_texts:
            if overlap(w, t.box, 1) > 2:
                yield "wire-under-text", f"the wire from {at(w[:2])} to {at(w[2:])} runs under {brief(t.t)}"
    for p, n in ends.items():
        if n + 2 * sum(on(p, v, True) for v in d.wires) > 3:
            yield "four-meet", f"at {at(p)}"
    for i in d.inst:
        if i.pins and off((i.x, i.y)):
            yield "off-grid", f"{i.name} at {at((i.x, i.y))}"
        if i.sym and i.sym.type in LABEL and i.a.get("lab", "").strip() in ("", "xxx"):
            yield "unnamed-pin", f"{i.name} ({i.sym.type}) at {at((i.x, i.y))}"
        elif i.sym and i.sym.type in LABEL and i.sym.type not in WAYS and i.pins and all(len(s.nets.members[s.nets.pin[id(i), n]]) == 1 for n in i.pins):
            yield "loose-name", f"{i.a.get('lab')} at {at((i.x, i.y))}"
    for i in s.dev:
        for n, p in i.pins.items():
            if len(s.nets.members[s.nets.pin[id(i), n]]) == 1:
                yield "open-pin", f"{i.name}: pin {n} at {at(p)}"
    by = {}
    for piece, n in s.nets.names.items():
        if len(n) > 1:
            yield "two-names", f"{', '.join(sorted(n))} at {at(min(s.nets.points(piece)))}"
        for x in n:
            by.setdefault(x, []).append(piece)
    run = {}                                                          # {name: the longest gap between two of its pieces}
    for n, q in by.items():
        if len(q) > 1 and not s.p.supply(n) and not s.p.ground(n) and not s.p.bias(n):
            pts = [s.nets.points(k) for k in q]
            run[n] = max(min(math.dist(a, b) for a in x for b in y) for i, x in enumerate(pts) for y in pts[:i])
    for n in sorted(run, key=lambda n: (-run[n], n))[1:]:
        yield "named-net", f"{n}: {len(by[n])} parts that no wire joins"


# ---- nets, bit by bit -------------------------------------------------------------------------------------------------------------------------
def few_of(q, n=4):
    """The first ones of a list, and how many more there are."""
    q = list(dict.fromkeys(q))
    return ", ".join(q[:n]) + (f" and {len(q) - n} more" if len(q) > n else "")


def nets(s):
    """What drives every net and what uses it. An array counts with each of its members, a bus with each of its bits."""
    use, way = {}, dict(input="in", output="out")
    for i in s.dev:
        for p in i.pins:
            q, piece = s.nets.bits(i, p), s.nets.pin[id(i), p]
            have, want, wide = len(s.nets.singles(piece)), len(q), bus.width(p)
            if have not in (want, wide) and not (have == 1 and (wide == 1 or s.rail(piece))):
                yield "bus-width", f"{i.name}: pin {p} takes {want} nets, {few_of(s.nets.names.get(piece, ['its wire']))} has {have}: " + ("used again from the start" if have < want else "the last ones are left out")
            kind = "gate" if i in s.mos and p == "G" else "body" if i in s.mos and p == "B" else "drain" if i in s.mos and p == "D" else "capacitor" if i.sym.type == "capacitor" else way.get(i.sym.ways[p], i.sym.ways[p])
            for m, b, n in q:
                use.setdefault(n, []).append((kind, f"{m}.{b}"))
    ports, given = {}, {v.lower() for i in s.dev for k, v in i.a.items() if k != "name"}
    for i in s.d.inst:
        if i.sym and i.sym.type in WAYS:
            gone = [n for n in bus.names(i.a.get("lab", "").lower()) if n not in use and n not in given]
            ports.update((n, i) for n in bus.names(i.a.get("lab", "").lower()))
            if gone and s.d.wires + s.dev:
                yield "lone-port", f"{i.a.get('lab')} at {at((i.x, i.y))}" + (f": nothing uses {few_of(gone)}" if len(gone) < bus.width(i.a.get("lab", "")) else "")
    quiet = {n for i in s.d.inst if i.sym and i.sym.type == "noconn" for p in i.pins for n in s.nets.singles(s.nets.pin[id(i), p])}
    show = lambda n: f"{n}: " if n[0] != "#" else ""  # noqa: E731
    for n, q in use.items():
        kinds = [k for k, _ in q]
        if kinds.count("out") > 1:
            yield "two-outputs", show(n) + few_of(p for k, p in q if k == "out")
        if n in ports or n in quiet or s.p.supply(n) or s.p.ground(n):
            continue
        if set(kinds) <= {"gate", "in", "body", "capacitor"} and set(kinds) & {"gate", "in"}:
            yield "undriven", show(n) + few_of(p for _, p in q)
        elif not s.bench and (len(q) == 1 and len(s.nets.points(next(k for k in s.nets.members if n in s.nets.singles(k)))) > 1 or len(q) > 1 and set(kinds) == {"drain"}):
            yield "idle-net", show(n) + few_of(p for _, p in q)
    for i in s.mos:
        g, a, b = (s.nets.net(i, p) for p in "GSD")
        if g == a != b:
            yield "always-off", f"{i.name}: gate and source on {g if isinstance(g, str) else 'one net'}"


# ---- texts --------------------------------------------------------------------------------------------------------------------------------------
def texts(s):
    ts = sorted(s.d.all_texts, key=lambda t: t.box[0])
    for n, a in enumerate(ts):
        for b in ts[n + 1:]:
            if b.box[0] > a.box[2] + 2:
                break
            if meet(a.box, b.box, -2):
                yield "text-over-text", f"{brief(a.t)} and {brief(b.t)} at {at((round(b.box[0]), round(b.box[1])))}"
    lines = [(ln, "") for ln in s.d.lines] + [(ln, i.name) for i in s.d.inst for ln in i.lines]
    lines = [(min(a[0], a[2]), min(a[1], a[3]), max(a[0], a[2]), max(a[1], a[3]), a, n) for a, n in lines]
    for t in ts:
        x1, y1, x2, y2 = t.box
        hit = [n for a, b, c, d, ln, n in lines if c > x1 - 1 and a < x2 + 1 and d > y1 - 1 and b < y2 + 1 and (n != t.owner or not n) and overlap(ln, t.box, -1) > 0]
        if hit:
            yield "text-over-line", f"{brief(t.t)} at {at((round(x1), round(y1)))} lies on " + (f"{hit[0]}" if hit[0] else "a line")


# ---- devices ----------------------------------------------------------------------------------------------------------------------------------
def devices(s):
    p, kit, um = s.p, s.p.kit, lambda v: f"{v * 1e6:.4g} um"
    for i in s.d.inst:
        if not i.sym:
            yield "missing-symbol", f"{i.ref} ({i.name})"
    seen = set()
    for i in s.dev:
        if i.name in seen:
            yield "name-twice", i.name
        seen.add(i.name)
    if len(s.dev) > p["devices"] and not s.bench:
        yield "too-many-devices", f"{len(s.dev)} devices, at most {p['devices']}"
    known = None
    for i in s.dev:
        who, m = p.owner(i.ref), model(i)
        if who == "own" and i.sym.type != "subcircuit" and not (s.bench and "bench=true" in i.sym.k):
            yield "invented-device", f"{i.name}: {i.ref} is a {i.sym.type or 'device'} of its own"
        if who == "xschem" and not s.bench:
            yield "ideal-in-cell", f"{i.name} ({os.path.basename(i.ref)[:-4]})"
        if who != "kit" or kit.is_gate(m):
            continue
        if i.a.get("model") != i.sym.template.get("model"):
            known = known or models(p)
            if i.a["model"] not in known:
                yield "other-model", f"{i.name}: {i.a['model']} is no model of {kit.title}; its symbol has {i.sym.template.get('model')}"
        if p["models"] and not p.allowed(m):
            yield "other-model", f"{i.name}: {m} is not in the project's list ({', '.join(p['models'])})"
        yield from large(s, i, m, um)
    for n, a in enumerate(s.mos):
        for b in s.mos[:n]:
            if model(a) == model(b) and s.nets.net(a, "G") == s.nets.net(b, "G"):
                for x, y in (("S", "D"), ("D", "S")):
                    k = s.nets.pin[id(a), x]
                    here = [(i, q) for i in s.dev for q in i.pins if s.nets.pin[id(i), q] == k and not (q == "B" and s.nets.pin[id(i), "S"] == k)]
                    if k == s.nets.pin[id(b), y] and k not in s.nets.names and len(here) == 2:
                        yield "series-transistors", f"{b.name} and {a.name}"


def large(s, i, m, um):
    """The size of one device against the limits of the project and of the kit."""
    p, kit, z = s.p, s.p.kit, size(s, i)
    w, l, ng, many = z.get("w"), z.get("l"), z.get("ng") or 1.0, z.get("m") or 1.0  # noqa: E741
    e, n = 1 + 1e-6, p["digits"]
    for what, v in (("width", w), ("length", l)):
        if v and abs(v * 1e6 - few(v * 1e6, n)) > 1e-6 * v * 1e6:
            yield "size-digits", f"{i.name}: {what} {v * 1e6:.6g} um, at most {n} digits: {few(v * 1e6, n):g} um"
    if kit.mos(m):
        if w and w / ng > p.finger * 1e-6 * e:
            yield "large-device", f"{i.name}: a finger is {um(w / ng)} wide, at most {p.finger:g} um; for example {split(w / ng, p.finger)} units of {um(w / ng / split(w / ng, p.finger))}"
        if ng > p["fingers"]:
            yield "large-device", f"{i.name}: {ng:g} fingers in one unit, at most {p['fingers']}; for example m={math.ceil(ng / p['fingers']) * many:g} units of {p['fingers']}"
        if l and l > p.length * 1e-6 * e:
            yield "large-device", f"{i.name}: {um(l)} long, at most {p.length:g} um"
        low = kit.smallest.get(m)
        if low and w and l and (w / ng < low[0] * 1e-6 / e or l < low[1] * 1e-6 / e):
            yield "too-small", f"{i.name}: finger {um(w / ng)}, length {um(l)}; the kit allows {low[0]:g} um and {low[1]:g} um"
        for n, v in (("finger", w and w / ng), ("length", l)):
            if v and abs(v * 1e6 / kit.grid_um - round(v * 1e6 / kit.grid_um)) > 1e-3:
                yield "size-grid", f"{i.name}: {n} {v * 1e6:.6g} um, grid {kit.grid_um:g} um"
    elif re.search(kit.resistor, m.lower()):
        if l and l > p["res_um"] * 1e-6 * e:
            yield "large-device", f"{i.name}: a resistor {um(l)} long, at most {p['res_um']:g} um; for example {split(l, p['res_um'])} in series of {um(l / split(l, p['res_um']))}"
    elif (w or 0) > p["cap_um"] * 1e-6 * e or (l or 0) > p["cap_um"] * 1e-6 * e:
        a, b = split(w or 0, p["cap_um"]), split(l or 0, p["cap_um"])
        yield "large-device", f"{i.name} ({m}): {um(w or 0)} x {um(l or 0)}, at most {p['cap_um']:g} um a side; for example m={a * b * many:g} units of {um((w or 0) / a)} x {um((l or 0) / b)}"


def split(v, limit):
    """In how many equal parts a length has to be divided."""
    return max(1, math.ceil(v * 1e6 / limit - 1e-6))


def models(p):
    """The models that the symbols of the kit name."""
    o = set()
    for d in p.kit.symbol_folders():
        for top, _, fs in os.walk(d):
            for f in fs:
                if f.endswith(".sym"):
                    with open(os.path.join(top, f), errors="replace") as g:
                        o.update(re.findall(r"\bmodel=(\w+)", g.read()))
    return o


# ---- symbols of one's own cells -----------------------------------------------------------------------------------------------------------------
def chains(lines):
    """Open lines that are joined end to end and nowhere else, as lists of points."""
    at_, used = {}, set()
    for k, ln in enumerate(lines):
        for p in (ln[:2], ln[2:]):
            at_.setdefault(p, []).append(k)
    for k, ln in enumerate(lines):
        if k in used:
            continue
        used.add(k)
        row = [ln[:2], ln[2:]]
        for end in (0, -1):
            while len(at_[row[end]]) == 2:
                n = next((q for q in at_[row[end]] if q not in used), None)
                if n is None:
                    break
                used.add(n)
                q = lines[n][2:] if lines[n][:2] == row[end] else lines[n][:2]
                row.insert(0, q) if end == 0 else row.append(q)
        yield row


def stepped(row):
    """Does a line go on in its first direction after a piece across it?"""
    d = [(b[0] - a[0], b[1] - a[1]) for a, b in zip(row, row[1:]) if a != b]
    return any((a[1] == c[1] == b[0] == 0 and a[0] * c[0] > 0) or (a[0] == c[0] == b[1] == 0 and a[1] * c[1] > 0) for a, b, c in zip(d, d[1:], d[2:]))


def gap(q, ln):
    """Distance of a point from a stroke."""
    (x, y), (a, b, c, d) = q, ln
    n = (c - a) ** 2 + (d - b) ** 2
    k = max(0, min(1, ((x - a) * (c - a) + (y - b) * (d - b)) / n)) if n else 0
    return math.dist(q, (a + k * (c - a), b + k * (d - b)))


def symbol(p, ref):
    """The rules for one symbol file of the project: yields (rule, text)."""
    y = p.symbol(ref)
    what = attributes(y.k).get("what", "").strip('"')
    raw = [(k, f) for k, f in y.record if k in "LPAB" and not (k == "B" and f[0] == "5")]
    lines = [tuple(map(float, f[1:5])) for k, f in raw if k == "L"]
    rings = [tuple(map(float, f[1:4])) for k, f in raw if k == "A"]
    boxes = [(min(a, c), min(b, d), max(a, c), max(b, d)) for a, b, c, d in (tuple(map(float, f[1:5])) for k, f in raw if k == "B")]
    lead, inner = {}, {}
    for n, q in y.pins.items():
        for ln in lines:
            if q in (ln[:2], ln[2:]) and (ln[0] == ln[2]) != (ln[1] == ln[3]):
                e = ln[2:] if ln[:2] == q else ln[:2]
                if any(o != ln and gap(e, o) <= 1 for o in y.lines):
                    lead[n], inner[n] = ln, e
        if n not in lead:
            yield "lead", f"pin {n} at {at(q)}"
        if not any(t[0] == n for t in y.texts):
            yield "pin-name", f"pin {n} at {at(q)}"
    # signs: what the names of the inputs promise
    want, near = roles(y.ways), lambda n, x, yy, r: math.dist(inner[n], (x, yy)) <= r  # noqa: E731
    level = [ln for ln in lines if ln[1] == ln[3] and 5 <= abs(ln[0] - ln[2]) <= 16 and ln not in lead.values()]
    upright = [ln for ln in lines if ln[0] == ln[2] and 5 <= abs(ln[1] - ln[3]) <= 16 and ln not in lead.values()]
    mid = lambda ln: ((ln[0] + ln[2]) / 2, (ln[1] + ln[3]) / 2)  # noqa: E731
    signs = set()
    for n, r in want.items():
        if n not in inner:
            continue
        h, v = [ln for ln in level if near(n, *mid(ln), 32)], [ln for ln in upright if near(n, *mid(ln), 32)]
        cross = [(a, b) for a in h for b in v if math.dist(mid(a), mid(b)) < 1.5]
        signs |= {ln for ln in h + v}
        if r in ("plus", "minus") and AMPLIFIER.search(what):
            if r == "plus" and not cross or r == "minus" and not [a for a in h if a not in [c[0] for c in cross]]:
                yield "sign-missing", f"input {n} of the {what} shows no {r}"
        if "low" in r and not any(near(n, a, b, c + 1.5) for a, b, c in rings if c <= 8):
            yield "sign-missing", f"input {n} acts when low, and its lead has no ring"
        if "clock" in r and not any(near(n, *q, 14) for ln in y.lines if ln[0] != ln[2] and ln[1] != ln[3] and abs(ln[0] - ln[2]) <= 16 for q in (ln[:2], ln[2:])):
            yield "sign-missing", f"clock input {n} has no triangle"
    # the picture: what is neither the outline, nor a lead, nor a sign
    out = max(boxes, key=lambda b: (b[2] - b[0]) * (b[3] - b[1]), default=None)
    xs, ys = [v for ln in y.lines for v in ln[::2]] or [0], [v for ln in y.lines for v in ln[1::2]] or [0]
    edge = lambda ln: ln[0] == ln[2] and ln[0] in (min(xs), max(xs)) or ln[1] == ln[3] and ln[1] in (min(ys), max(ys))  # noqa: E731
    side = [q for n, q in inner.items()]
    drawn = [ln for ln in lines if ln not in lead.values() and ln not in signs and not (out is None and (edge(ln) or any(gap(e, ln) <= 1 for e in side) and abs(ln[0] - ln[2]) + abs(ln[1] - ln[3]) > 25))]
    shapes = [f for k, f in raw if k == "P"] + [b for b in boxes if b != out] + [r for r in rings if not any(math.dist(e, r[:2]) <= r[2] + 1.5 for e in side)]
    clocks = [n for n, r in want.items() if "clock" in r and n in inner]
    if len(drawn) + len(shapes) - len(clocks) <= 0:
        yield "empty-symbol", "only a box with its pins"
    elif out is not None:
        # a word or one short stroke in a box is no picture either: all strokes inside, against the diagonal of the box
        round_ = lambda f: [(float(a), float(b)) for a, b in zip(f[2:2 + 2 * int(f[1]):2], f[3:3 + 2 * int(f[1]):2])]  # noqa: E731
        ink = sum(math.dist(ln[:2], ln[2:]) for ln in drawn)
        for g in shapes:
            ink += 2 * math.pi * g[2] if len(g) == 3 and not isinstance(g[0], str) else 2 * (g[2] - g[0] + g[3] - g[1]) if len(g) == 4 and not isinstance(g[0], str) else sum(math.dist(*z) for z in zip(round_(g), round_(g)[1:]))
        if ink < 0.3 * math.dist(out[:2], out[2:]):
            yield "empty-symbol", f"its strokes together are {ink:.0f} long in a box with a diagonal of {math.dist(out[:2], out[2:]):.0f}: a word or a single stroke says nothing of the circuit"
    for row in [*chains([ln for ln in lines if ln not in signs]), *([(float(a), float(b)) for a, b in zip(f[2:2 + 2 * int(f[1]):2], f[3:3 + 2 * int(f[1]):2])] for k, f in raw if k == "P" and int(f[1]) == 4)]:
        if row[0] != row[-1] and stepped(row):
            yield "step", f"the line from {at(row[0])} to {at(row[-1])}"
    # texts inside the symbol
    from .geometry import Instance
    i = Instance(p, ref, 0, 0, 0, 0, "")
    for n, a in enumerate(i.texts):
        for ln in y.lines:
            if overlap(ln, a.box, -1) > 0:
                yield "text-over-line", f"{brief(a.t)} at {at((round(a.box[0]), round(a.box[1])))} lies on a line of the picture"
                break
        for b in i.texts[:n]:
            if meet(a.box, b.box, -2):
                yield "text-over-text", f"{brief(b.t)} and {brief(a.t)}"
    sheet = p.path(ref[:-4] + ".sch")
    if y.type == "subcircuit" and not os.path.exists(sheet):
        if "bench=true" not in y.k:
            yield "no-sheet", f"there is no {ref[:-4]}.sch"
    elif os.path.exists(sheet):
        if y.type != "subcircuit":
            yield "no-sheet", f"its type is {y.type or 'not given'}: xschem leaves {ref[:-4]}.sch out"
        ports = {n: WAYS[i.sym.type] for i in Drawing(p, sheet).inst if i.sym and i.sym.type in WAYS for n in bus.names(i.a.get("lab", ""))}
        ways = {n: y.ways[k] for k in y.pins for n in bus.names(k)}
        gone, more = sorted(set(ports) - set(ways)), sorted(set(ways) - set(ports))
        if gone or more:
            yield "symbol-ports", "; ".join(([f"only on the sheet: {', '.join(gone)}"] if gone else []) + ([f"only in the symbol: {', '.join(more)}"] if more else []))
        other = [f"{n} ({ports[n]} on the sheet, {w} in the symbol)" for n, w in ways.items() if n in ports and ports[n] != dict(input="in", output="out").get(w, w)]
        if other:
            yield "symbol-ports", f"another direction: {', '.join(other)}"


# ---- numbers ----------------------------------------------------------------------------------------------------------------------------------
AMPERE = re.compile(r"([-+]?\d+(?:\.\d+)?)\s*([TGMkmunpfa]?)A\b")
FACTOR = {"T": 1e12, "G": 1e9, "M": 1e6, "k": 1e3, "": 1.0, **{k: UNIT[k] for k in "munpfa"}}


def member(dev, name):
    """The recorded values of a transistor; of an array those of its first member."""
    n = bus.names(name.lower())[0]
    return dev.get("x" + n) or dev.get(n) or {}


def recorded(s):
    """Every number that the project has on record for this sheet and its blocks, and the sums of the currents on each net."""
    o = []

    def take(v):
        if isinstance(v, dict):
            [take(x) for x in v.values()]
        elif isinstance(v, list):
            [take(x) for x in v]
        elif isinstance(v, (int, float)):
            o.append(abs(v))
    folder = s.p.path("results")
    for f in sorted(os.listdir(folder)) if os.path.isdir(folder) else ():
        r = f.endswith(".json") and records.load(s.p, f[:-5])
        if r:
            take([v.get("id") for v in r.get("dev", {}).values()])
            for c in r["checks"].values():
                scale = UNIT.get(c["unit"][:1], 1.0) if len(c["unit"]) > 1 and c["unit"].endswith("A") else 1.0
                take([v * scale for k in ("nominal", "worst", "low", "high", "mean", "sigma") if isinstance(v := c.get(k), (int, float))])
    dev = (s.record or {}).get("dev") or {}
    add = {}
    for i in s.mos:
        for k, m in enumerate(bus.names(i.name)):
            v = member(dev, m).get("id")
            for n in {s.nets.bits(i, p)[k][2] for p in "SD"} if v else ():
                add[n] = add.get(n, 0) + v
    t = None if s.bench or not dev else records.text(s.p, s.name)
    if t:                                                             # what the devices inside a block or an array take from a net, for each placed symbol and for all together
        of = {m.lower(): i.name for i in s.dev for m in bus.names(i.name)}
        for path, m, nd, _ in netlist.flat(t, s.name, s.p.kit):
            v = " " not in m and s.p.kit.mos(m) and (dev.get(path) or {}).get("id")
            for n in {nd[0], nd[2]} if v else ():
                for k in ((n,), (n, of.get(path.split(".")[0]))):
                    add[k] = add.get(k, 0) + v
    return o + list(add.values())


def numbers(s):
    dev = (s.record or {}).get("dev") or {}
    has, analog = None, any(re.match(r"gm/ID\s*\d", x.t) for x in s.d.texts)
    fits = lambda v, all_: any(abs(v - r) <= 0.006 * max(r, 1e-30) for r in all_)  # noqa: E731
    for i in s.mos:
        t = " ".join(x.t for x in i.texts)
        words = re.findall(r"[\w.+-]+", t.replace("=", " "))
        names = s.p.kit.names
        a = {k: i.a.get(n) for k, n in names.items()}
        gone = [names[k] for k in ("w", "l") if a[k] not in words] + [names[k] for k in ("ng", "m") if (a[k] or "1") != "1" and a[k] not in words]
        if gone:
            yield "size-shown", f"{i.name}: {', '.join(gone)}"
        q = member(dev, i.name)
        v = q.get("gmid")
        near = [x for x in s.d.texts if re.match(r"gm/ID", x.t) and x.box[0] < i.box[2] + 60 and x.box[2] > i.box[0] - 60 and i.box[1] - 10 < x.box[1] < i.box[3] + 60 and (x.box[0] >= i.x) != bool(i.flip)]
        if v and not near and q.get("vds", 1) >= q.get("vdsat", 0) and (analog or q["id"] >= 1e-7):      # a switch, or a gate at rest, was not sized by gm/ID
            yield "gmid-shown", f"{i.name}: recorded {sig(v)}"
        for x in near[:1]:
            m = re.search(r"([\d.]+)", x.t[5:])
            if m and not (v and abs(float(m[1]) - v) <= 0.006 * v):
                yield "typed-number", f"{brief(x.t)} beside {i.name}: " + (f"recorded {sig(v)}" if v else "nothing is recorded for it")
    # currents
    rails = {k: s.rail(k) for k in s.nets.members if s.rail(k)}
    nodes = [(q, k) for k in rails for q in s.nets.points(k)]
    seen = []
    for t in s.d.texts:
        m = AMPERE.fullmatch(re.sub(r"\s*(->|<-|=>|<=|\^)\s*|^[\w()]+\s*=\s*", "", t.t).strip()) if t.layer == CUR else None
        if not m:
            continue
        v, where = float(m[1]) * FACTOR[m[2]], at((round(t.box[0]), round(t.box[1])))
        if re.search(r"->|<-|=>|\^", t.t):
            yield "current-arrow", f"{brief(t.t)} at {where}"
        if has is None:
            has = recorded(s)
        if not fits(abs(v), has):
            yield "typed-number", f"{brief(t.t)} at {where} is no recorded current" + ("" if s.record else "; there are no results that belong to this circuit")
        q = min(((far(t.box, q), k) for q, k in nodes), default=(1e9, None))
        if q[0] > 30:
            yield "current-place", f"{brief(t.t)} at {where}"
        else:
            seen.append((t, v, rails[q[1]]))
    for f in (f for k, f in objects(s.text) if k == "P" and f[0] == str(CUR) and "fill=full" in f[-1] and "xsch=" not in f[-1] and int(f[1]) <= 5):
        yield "current-arrow", f"a filled arrow at ({f[2]}, {f[3]})"
    for t, v, r in seen:
        if r == "supply" and any(g == "ground" and abs(u.box[0] + u.box[2] - t.box[0] - t.box[2]) < 120 and abs(w - v) <= 0.006 * abs(v) for u, w, g in seen):
            yield "current-twice", f"{brief(t.t)} at the supply and at the ground"
    if seen and not s.bench:
        pins = [i for i in s.d.inst if i.sym and i.sym.type in WAYS and s.p.supply(i.a.get("lab", ""))]
        if pins and not any(far(t.box, (i.x, i.y)) <= 60 for t, _, _ in seen for i in pins):
            yield "total-current", f"nothing at {', '.join(i.a['lab'] for i in pins)}"
    for b in s.d.plots:
        n = [m for m in s.d.marks if m[2] - m[0] <= 14 and m[3] - m[1] <= 14 and meet(m, b)]
        if n:
            yield "markers", f"{len(n)} marker{'s' * (len(n) > 1)} in the plot at {at((round(b[0]), round(b[1])))}"
        if any(overlap(ln, b, 1) > 1 and (min(ln[::2]) < b[0] - 1 or max(ln[::2]) > b[2] + 1 or min(ln[1::2]) < b[1] - 1 or max(ln[1::2]) > b[3] + 1) for ln in s.d.lines):
            yield "curve-outside", f"the plot at {at((round(b[0]), round(b[1])))}"


# ---- what a reviewer needs --------------------------------------------------------------------------------------------------------------------
def contents(s):
    tag = lambda k: [t.t for t in s.d.texts if t.tag == k]  # noqa: E731
    boxes, every = tag("box"), [t.t for t in s.d.texts]
    need = ["What it does", "RECORDED RESULTS", "Review notes", "Files", "Run it yourself"] + (["THE CODE OF THE BENCH"] if s.bench else ["Specification and reasons", "Layout notes"])
    gone = [n for n in need if n not in boxes] + ([] if tag("title") else ["the title"])
    gone += [f"'{h}'" for _, h in REVIEW + (() if s.bench else LAYOUT) if ("Review notes" if (_, h) in REVIEW else "Layout notes") in boxes and not any(t.startswith(h + ":") for t in every)]
    gone += [n for n in ("Authors:", "State:", "Drawn") if not any(t.startswith(n) for t in every)] if tag("title") else []
    if any("<your name>" in t for t in every):
        gone.append("the names of the authors (setting 'authors' in xsch.json)")
    if gone:
        yield "box-missing", ", ".join(gone)
    e = empty(s.d)
    if e[0] > s.p["empty"]:
        yield "empty-area", f"{e[0]:.0%} of the sheet, from {at(e[1][:2])} to {at(e[1][2:])}; at most {s.p['empty']:.0%}"
    if not s.record:
        d = None if s.bench else records.read(s.p, s.name)
        why = d and records.misfit(s.p, s.name, d)
        yield ("old-results", why) if why else ("no-results", records.why(s.p, s.name, s.bench))
    elif not s.bench:
        for c in s.record["checks"].values():
            if not c["ok"]:
                worst = c["worst"] if isinstance(c["worst"], str) else f"{sig(c['worst'])} {c['unit']}"
                yield "limit-missed", f"{c['what']}: {worst} at {c['at']}; limit {records.limits(c)} {c['unit']}"
        if len(s.record["rows"]) > 1 and not tag("conditions"):
            yield "no-table", f"{len(s.record['rows'])} conditions are recorded"


def empty(d, step=10, room=10):
    """The largest empty rectangle of a sheet: (its share of the sheet, (x1, y1, x2, y2)). Texts, symbols, plots and lines are looked at with a little room round them; the inside of a frame counts as empty."""
    x1, y1, x2, y2 = d.box()
    nx, ny = int((x2 - x1) / step) + 1, int((y2 - y1) / step) + 1
    full = [bytearray(nx) for _ in range(ny)]

    def put(a, b, c, e, r=room):
        i, j = max(0, int((a - r - x1) / step)), min(nx, int((c + r - x1) / step) + 1)
        for k in range(max(0, int((b - r - y1) / step)), min(ny, int((e + r - y1) / step) + 1)):
            full[k][i:j] = b"\1" * (j - i)
    for b in [t.box for t in d.all_texts] + [i.box for i in d.inst] + d.plots + d.marks:
        put(*b)
    for a, b, c, e in d.wires + d.lines:
        if a == c or b == e:
            put(min(a, c), min(b, e), max(a, c), max(b, e))
        else:
            n = int(max(abs(c - a), abs(e - b)) / step) + 1
            for k in range(n + 1):
                put(a + (c - a) * k / n, b + (e - b) * k / n, a + (c - a) * k / n, b + (e - b) * k / n)
    best, high = (0, (0, 0, 0, 0)), [0] * (nx + 1)
    for k in range(ny):
        pile = []
        for i in range(nx + 1):
            high[i] = 0 if i == nx or full[k][i] else high[i] + 1
            j = i
            while pile and pile[-1][1] >= high[i]:
                j, h = pile.pop()
                if h * (i - j) > best[0]:
                    best = h * (i - j), (j, k - h + 1, i, k + 1)
            pile.append((j, high[i]))
    a, b, c, e = best[1]
    return best[0] / (nx * ny), tuple(round(o + v * step) for o, v in zip((x1, y1, x1, y1), (a, b, c, e)))


# ---- circuit ----------------------------------------------------------------------------------------------------------------------------------
def netted(s):
    """What the sheet makes of the netlist: signs of supplies that make a net global, pins that nothing uses, models in the code of a bench."""
    for i in s.d.inst:
        if i.sym and re.search(r"\bglobal=(true|1)\b", i.sym.k + f" global={i.a.get('global')}") and i.a.get("global") != "false" and i.a.get("lab", "").lower() not in ("0", "gnd"):
            yield "global-net", f"{i.a.get('lab')} at {at((i.x, i.y))}"
    code = "\n".join(i.a.get("value", "") for i in s.d.inst if i.sym and i.sym.type == "netlist_commands")
    for ref in sorted({i.ref for i in s.dev if s.p.owner(i.ref) == "own" and "bench=true" in i.sym.k}) if s.bench else ():
        name, want = os.path.basename(ref)[:-4], [n.lower() for p in s.p.symbol(ref).pins for n in bus.names(p)]
        have = netlist.subckts("*\n" + code).get(name.lower())
        if not have:
            if not re.search(r"^\s*\.(include|lib)\s+\S*" + re.escape(name), code, re.M | re.I):
                yield "model-pins", f"{name}: the code has no line .subckt {name} {' '.join(want)}"
        elif [p.lower() for p in have[0]] != want and (sorted(p.lower() for p in have[0]) == sorted(want) or len(have[0]) != len(want)):
            yield "model-pins", f"{name}: the model has {' '.join(have[0])}, the symbol {' '.join(want)}"
    b = None if s.bench or not s.program else netlist.subckts(records.text(s.p, s.name) or "*").get(s.name.lower())
    if b:
        words = {w.lower() for ln in b[2] for w in netlist.tokens(ln)[1:]}
        gone = [p for p in b[0] if p.lower() not in words]
        if gone:
            yield "unused-pin", few_of(gone)


def circuit(s):
    f = s.program.reference.get(s.name) if not s.bench else None
    if not f:
        return
    t, path = records.text(s.p, s.name), os.path.join(s.p.home, f)
    if not os.path.exists(path):
        yield "reference", f"there is no file {f}"
    elif not t:
        yield "reference", f"there is no netlist of {s.name} yet; run xsch.py draw"
    else:
        with open(path) as g:
            for x in lvs.differences(t, g.read(), s.name, s.p.kit, s.program.deviate.get(s.name, ())):
                yield "reference", x


# ---- all of it --------------------------------------------------------------------------------------------------------------------------------
def look(project, ref, program=None):
    """The findings of one sheet: (rule, text)."""
    s = Look(project, ref, program)
    groups = (wires, nets, texts, devices, netted) + ((numbers, contents, circuit) if program else ())
    for g in groups:
        yield from g(s)
    if program:
        drawn = program.sheets[ref]()
        drawn.write()
        for b in drawn.bad:
            yield "no-room", b
        yield from drawn.wrong
    with open(project.path("xschemrc")) if os.path.exists(project.path("xschemrc")) else open(os.devnull) as f:
        for m in re.finditer(r"^\s*(?:set|lappend|array set)\s+(dark_colors|light_colors|cadlayers|dark_colorscheme)\b.*$", f.read(), re.M):
            yield "colours", f"xschemrc: {m[1]}"


def check(project, names=()):
    """Every finding of the named sheets, or of all sheets of the programs, and the number of sheets. A finding with a reason is accepted."""
    out, used, done, whole = [], {}, set(), {}
    todo = build.sheets(project, names)
    for ref, P in todo:
        build.use(project)
        found = [(ref + ".sch", r, t) for r, t in look(project, ref, P)]
        own = {i.ref for i in Drawing(project, project.path(ref + ".sch")).inst if i.sym and i.sym.type not in QUIET and project.owner(i.ref) == "own"}
        own |= {f"{ref}.sym"} if os.path.exists(project.path(ref + ".sym")) else set()
        for y in sorted(own - done):
            done.add(y)
            found += [(y, r, t) for r, t in symbol(project, y)]
        for where, rule, t in dict.fromkeys(found):
            hit = None
            for k, (r, pattern, reason) in enumerate(P.accept if P else ()):
                if r == rule and re.search(pattern, f"{where}: {t}"):
                    hit = reason
                    used.setdefault(P.file, set()).add(k)
                    break
            out.append(Finding(rule, where, t, hit or ""))
        if P:
            whole.setdefault(P.file, (P, set()))[1].add(ref)
    for f, (P, seen) in whole.items():
        for k, a in enumerate(P.accept):
            if a[0] not in RULES:
                raise Problem(f"{f}: ACCEPT names a rule {a[0]} that does not exist. There are: {', '.join(RULES)}")
            if seen == set(P.sheets) and k not in used.get(f, ()):
                out.append(Finding("exception-unused", f"{project['programs']}/{f}", f"{a[0]}, '{a[1]}': {a[2]}"))
    return out, len(todo)
