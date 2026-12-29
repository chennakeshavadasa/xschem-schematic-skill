"""Names that stand for several: the buses and arrays of xschem, spelled out as its netlister does it.

t[3:0] stands for t[3], t[2], t[1], t[0] in this order, d[3..0] for d3, d2, d1, d0; a,b[1:0] for three names, 2*a for a twice. What xschem makes of them: references/buses.md."""
import functools
import re


def split(t, sep):
    """Cuts a text at every sep that stands in no bracket."""
    out, deep = [""], 0
    for c in t:
        deep += (c in "([") - (c in ")]")
        if c == sep and not deep:
            out.append("")
        else:
            out[-1] += c
    return out


@functools.lru_cache(4000)
def names(t):
    """The single names that the name of a net, of a pin or of a part stands for, in the order of the netlist."""
    out = []
    for part in split(re.sub(r"\s", "", t), ","):
        f = split(part, "*")
        if len(f) == 2 and f[0].isdigit():
            out += names(f[1]) * int(f[0])                            # 2*a[1:0]: the whole list twice
        elif len(f) == 2 and f[1].isdigit():
            out += [x for x in names(f[0]) for _ in range(int(f[1]))]     # a[1:0]*2: every name twice
        elif part.startswith("(") and part.endswith(")"):
            out += names(part[1:-1])
        else:
            out += numbered(part)
    return tuple(out)


def numbered(t):
    """One name with its range: a[3:0], a[6:0:2] (every second), a[0:1:4:3] (0 and 1, three times, 4 further each time), a[3:0,7], a[3..0] (a3, a2 ... without brackets)."""
    m = re.fullmatch(r"([^\[\]]*)\[([^\[\]]*)\](.*)", t)
    if not m:
        return [t]
    out = []
    for p in m[2].split(","):
        v = re.split(r":|\.\.", p)
        if not all(re.fullmatch(r"-?\d+", x) for x in v) or len(v) > 4:
            return [t]
        a, b, step, times = [*map(int, v), *(int(v[0]), 1, 1)[len(v) - 1:]] if len(v) < 4 else map(int, v)
        shift, step = (step, 1) if len(v) == 4 else (0, abs(step) or 1)
        out += [f"{m[1]}{k + n * shift}{m[3]}" if ".." in p else f"{m[1]}[{k + n * shift}]{m[3]}" for n in range(times) for k in range(a, b + (1 if b >= a else -1), step if b >= a else -step)]
    return out


def width(t):
    """How many nets or parts a name stands for."""
    return len(names(t))


def base(t):
    """The name without its range: code of code[2:0]."""
    return t.split("[")[0]
