"""Drawing programs as JSON (programs/<name>.json): the same calls as in Python, for whoever cannot write a program or may not run one. Nothing in such a file is executed.

    {"sheets":  {"cells/inv": [CALL, CALL, ...], "tb/tb_inv": [...]},
     "symbols": {"cells/inv.sym": {"pins": [["a", -60, 0, "in"], ...], "box": [-40, -30, 40, 30], "what": "inverter", "picture": [["inverter", 0, 0]]}},
     "reference": {"inv": "reference/inv.spice"}, "accept": [["rule", "pattern", "reason"]], "deviate": {}}

A CALL is a list: the name of a method of Sheet, its values in order, and at the end, where there are any, its named values: ["dev", "nmos", "M1", 260, 330, {"w": 2.8, "l": 1, "m": 2}]. A text that begins with $ stands for something:

    "$M1.D"         the place of pin D of M1            "$M1.D.x"       its x (or .y), also with a number added: "$M1.D.x+40"
    "$low"          what the call with "as": "low" gave, for example the lower edge of a table; "$low+16"
    "$M1:id"        a recorded value of the working point (id, gm, gmid, vds, ...); "$M3:id+M4:id" adds them; nothing is written while there are no results
    "$X3[3:0].on_n", "$x1.code[2:0].y", "$x3[3].xm1:id"   the same with an array, a pin that is a bus, and a device inside one of the cells
    {"models": ["mos"]}   the lines that load the models of the kit, for a block of code

A list of texts where one text is wanted stands for its lines."""
import inspect
import json
import re

from . import strokes
from .sheet import Sheet
from .tools import Problem

CALLS = {"put", "dev", "gate", "source", "wire", "port", "rail", "cross", "latch", "net", "to", "open", "ground", "supply", "tap", "code", "text", "line", "rect", "poly", "current", "beside", "gmid", "match", "mark", "boxes", "notes", "title", "table",
         "results", "pvt"}
STROKES = {"line", "path", "shape", "rect", "ring", "dot", "label", "plus", "minus", "wave", "bar", "mos", "inverter", "buffer", "nand", "amplifier", "clock", "flipflop"}
LINES = {"does", "spec", "files", "run", "what"}                      # named values that are one text; also the ones in order of notes and text
NAME = r"\w+?(?:\[[\d:.,]+\]\w*)?"                                    # M1, X3[3:0]
PLACE = re.compile(rf"\$({NAME})(?:\.({NAME}))?(?:\.(x|y))?\s*(?:([+-])\s*(\d+(?:\.\d+)?))?")


def named(f, d):
    """Are these the named values of a call? The notes of a review are a value of their own: their headings are no names of f."""
    p = inspect.signature(f).parameters
    return any(q.kind is q.VAR_KEYWORD for q in p.values()) or all(k in p or k == "as" for k in d)


class Reader:
    def __init__(self, sheet):
        self.s, self.kept = sheet, {}

    def inst(self, name):
        i = next((i for i in self.s.inst if i.name_ == name), None)
        if not i:
            raise Problem(f"there is no device {name} yet")
        return i

    def look(self, v):
        """The value that a text with $ stands for."""
        m = PLACE.fullmatch(v)
        if not m and ":" in v:
            q = [self.s.op(*p.rsplit(":", 1)) for p in v[1:].replace(" ", "").split("+")]
            return None if None in q else sum(q)
        if not m:
            raise Problem(f"{v} is neither a place ($M1.D, $M1.D.x+40), nor a kept value ($low+16), nor a recorded one ($M1:id)")
        if m[2]:
            p = self.inst(m[1])[m[2]]
            if not m[3]:
                return p
            r = p[m[3] == "y"]
        elif m[1] in self.kept:
            r = self.kept[m[1]]
        else:
            raise Problem(f"nothing was kept under the name {m[1]} (\"as\": \"{m[1]}\")")
        return r + (float(m[4] + m[5]) if m[4] else 0)

    def value(self, v):
        if isinstance(v, str) and v.startswith("$"):
            return self.look(v)
        if isinstance(v, list):
            return [self.value(x) for x in v]
        if isinstance(v, dict):
            return self.s.kit.lines(tuple(v["models"])) if set(v) == {"models"} else {k: self.value(x) for k, x in v.items()}
        return v

    def call(self, c):
        if not isinstance(c, list) or not c or c[0] not in CALLS:
            raise Problem(f"{json.dumps(c)[:80]} is no call. A call is a list that begins with one of: {', '.join(sorted(CALLS))}")
        name, args = c[0], c[1:]
        kw = dict(args.pop()) if args and isinstance(args[-1], dict) and named(getattr(Sheet, name), args[-1]) else {}
        keep = kw.pop("as", None)
        text = lambda k, v: "\n".join(v) if isinstance(v, list) and v and all(isinstance(x, str) for x in v) and k in LINES else v  # noqa: E731
        kw = {k: text(k, self.value(v)) for k, v in kw.items()}
        if name in ("gmid", "beside"):
            args = [self.inst(v) if name == "gmid" or k == 0 else self.value(v) for k, v in enumerate(args)]
        else:
            args = [self.value(v) for v in args]
        if name == "notes":
            args = [text("does", v) for v in args]
        if name == "text" and len(args) > 2 and isinstance(args[2], list):
            args[2] = "\n".join(args[2])
        r = getattr(self.s, name)(*args, **kw)
        if keep:
            self.kept[keep] = r


def sheet(file, ref, calls):
    """The function that draws one sheet of the description."""
    def draw():
        folder, name = ref.split("/") if ref.count("/") == 1 else ("", "")
        if not name:
            raise Problem(f"{file}: a sheet is named folder/name, for example cells/inv; not {ref}")
        s = Sheet(name, folder)
        r = Reader(s)
        for n, c in enumerate(calls):
            try:
                r.call(c)
            except (Problem, TypeError, ValueError, KeyError, IndexError) as e:
                raise Problem(f"{file}: sheet {ref}, call {n + 1} ({json.dumps(c)[:90]}): {e}") from None
        return s
    return draw


def symbol(file, ref, d):
    """The function that gives the text of one symbol of the description."""
    def draw():
        try:
            pic = []
            for c in d.get("picture", ()):
                if c[0] not in STROKES:
                    raise Problem(f"there is no stroke {c[0]}. There are: {', '.join(sorted(STROKES))}")
                kw = c[-1] if isinstance(c[-1], dict) else {}
                pic.append(getattr(strokes, c[0])(*(c[1:-1] if kw else c[1:]), **kw))
            return strokes.symbol([tuple(p) for p in d["pins"]], tuple(d["box"]), pic, **{k: v for k, v in d.items() if k in ("what", "names", "frame", "bench")})
        except (Problem, TypeError, ValueError, KeyError, IndexError) as e:
            raise Problem(f"{file}: symbol {ref}: {type(e).__name__ + ' ' if not isinstance(e, Problem) else ''}{e}") from None
    return draw


def program(project, path):
    """(sheets, symbols, reference, accept, deviate) of a description, as a drawing program in Python has them."""
    file = path.rsplit("/", 1)[-1]
    with open(path) as f:
        try:
            d = json.load(f)
        except ValueError as e:
            raise Problem(f"{file} is no valid JSON: {e}") from None
    odd = set(d) - {"sheets", "symbols", "reference", "accept", "deviate"}
    if odd:
        raise Problem(f"{file}: unknown part {', '.join(sorted(odd))}. There are: sheets, symbols, reference, accept, deviate")
    return ({r: sheet(file, r, c) for r, c in d.get("sheets", {}).items()}, {r: symbol(file, r, y) for r, y in d.get("symbols", {}).items()}, d.get("reference", {}), [tuple(a) for a in d.get("accept", ())], d.get("deviate", {}))
