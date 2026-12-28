"""Symbol files of xschem: their pins, their lines, their texts, and where all of it lies once the symbol is placed on a sheet."""
import functools
import math
import os
import re

from .texts import attributes, records, unesc
from .tools import Problem


def turn(rot, flip, x, y):
    """A point of a symbol after xschem's mirror (first) and rotation, relative to the place of the instance."""
    x = -x if flip else x
    return ((x, y), (-y, x), (-x, -y), (y, -x))[rot % 4]


class Sym:
    """One symbol file.

    pins     {name: (x, y)} in the order of the file, which is the order in the netlist
    ways     {name: in, out or inout}
    lines    every stroke as (x1, y1, x2, y2); arcs as short pieces
    texts    (text, x, y, rotation, mirrored, size, attributes)
    k        its global attributes as text; type and template read from them"""
    def __init__(self, path):
        self.path, self.pins, self.ways, self.lines, self.texts = path, {}, {}, [], []
        with open(path, errors="replace") as f:
            self.record = records(f.read())
        self.k = next((f[0] for kind, f in self.record if kind == "K" and f), "") or next((f[0] for kind, f in self.record if kind == "G" and f), "")
        t = re.search(r'template="((?:[^"\\]|\\.)*)"', unesc(self.k), re.S)
        self.template = attributes(t[1].replace('\\"', "'")) if t else {}
        self.type = (re.search(r"(?:^|\s)type=(\w+)", self.k) or [None, ""])[1]
        for kind, f in self.record:
            if kind == "B" and len(f) > 5 and f[0] == "5" and re.search(r"(?:^|\s)name=", f[5]):
                a, b, c, d = map(float, f[1:5])
                p = attributes(f[5])
                self.pins[p["name"]] = (round((a + c) / 2, 3), round((b + d) / 2, 3))
                self.ways[p["name"]] = p.get("dir", "inout")
            elif kind == "L":
                self.lines.append(tuple(map(float, f[1:5])))
            elif kind == "B":
                a, b, c, d = map(float, f[1:5])
                self.lines += [(a, b, c, b), (c, b, c, d), (c, d, a, d), (a, d, a, b)]
            elif kind == "P":
                p = corners(f)
                self.lines += [(*p[i], *p[i + 1]) for i in range(len(p) - 1)]
            elif kind == "A":
                x, y, r, a0, da = map(float, f[1:6])
                n = max(4, int(abs(da) / 20))
                p = [(x + r * math.cos(math.radians(a0 + da * i / n)), y - r * math.sin(math.radians(a0 + da * i / n))) for i in range(n + 1)]
                self.lines += [(*p[i], *p[i + 1]) for i in range(n)]
            elif kind == "T" and len(f) > 6:
                self.texts.append((unesc(f[0]), float(f[1]), float(f[2]), int(f[3]), int(f[4]), float(f[5]), f[7] if len(f) > 7 else ""))


def corners(f):
    """The points of a shape (P) of a file."""
    v = list(map(float, f[2:2 + 2 * int(f[1])]))
    return list(zip(v[::2], v[1::2]))


@functools.lru_cache(2000)
def _load(path, stamp):
    return Sym(path)


def load(path):
    """The symbol in this file; read again only when the file has changed."""
    if not os.path.exists(path):
        raise Problem(f"There is no symbol file {path}.")
    s = os.stat(path)
    return _load(path, (s.st_mtime_ns, s.st_size))
