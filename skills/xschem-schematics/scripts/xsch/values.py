"""Numbers: how SPICE writes them and how a sheet writes them."""
import math
import re

UNIT = {"": 1.0, "t": 1e12, "g": 1e9, "meg": 1e6, "k": 1e3, "m": 1e-3, "u": 1e-6, "n": 1e-9, "p": 1e-12, "f": 1e-15, "a": 1e-18}
NUMBER = re.compile(r"([-+]?(?:\d+\.?\d*|\.\d+)(?:e[-+]?\d+)?)(meg|[tgkmunpfa])?[a-z]*", re.I)


def value(x):
    """The number that a SPICE text stands for (2.8u, 10k, 1meg), or the text itself where it is none."""
    if isinstance(x, (int, float)):
        return float(x)
    m = NUMBER.fullmatch(str(x).strip())
    return float(m[1]) * UNIT[(m[2] or "").lower()] if m else x


def sig(v, n=3):
    """A number with n digits that count, without a power of ten."""
    if v is None or not math.isfinite(v):
        return "-"
    if v == 0:
        return "0"
    return f"{v:.{max(0, n - 1 - math.floor(math.log10(abs(v) * (1 + 5 * 10 ** -(n + 1)))))}f}"


def few(v, n=2):
    """A width or a length with at most n significant digits: 4.00759 is 4, 1.385 is 1.4, 119 is 119 (whole numbers stay). For sizes that come out of a calculation: no process makes 4.00759 um."""
    v = float(v)
    r = float(f"{v:.{n}g}")
    return int(v) if v == int(v) else int(r) if r == int(r) else r


def eng(v, unit="", n=3):
    """A value with the prefix that keeps it between 1 and 1000: 9.62 uA, 58.1 nA, 2.70 mA."""
    if v is None or not math.isfinite(v):
        return "-"
    if v == 0:
        return f"0 {unit}".strip()
    for f, u in ((1e12, "T"), (1e9, "G"), (1e6, "M"), (1e3, "k"), (1.0, ""), (1e-3, "m"), (1e-6, "u"), (1e-9, "n"), (1e-12, "p"), (1e-15, "f")):
        if abs(v) >= f * 0.9995:
            return f"{sig(v / f, n)} {u}{unit}".strip()
    return f"{v * 1e18:.3g} a{unit}"


def short(v, n=6):
    """Numbers with n digits that count, in lists and tables too: a file of results is read by people."""
    if isinstance(v, dict):
        return {str(k): short(x, n) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [short(x, n) for x in v]
    if hasattr(v, "tolist"):
        return short(v.tolist(), n)
    if isinstance(v, float):
        return float(f"{v:.{n}g}") if math.isfinite(v) else None
    return v


def computed(t):
    """What xschem shows for a text that computes something from the size of a device, as the adapters write it: tcleval([to_eng [ev {...}]]F). Its ev gives four digits, its to_eng a prefix. Empty where a command is
    left that is not known here."""
    def ev(m):
        if not re.fullmatch(r"[-+*/()=.\deE\s]+", m[1]) or "**" in m[1]:       # numbers and signs only
            return "?"
        try:
            return f"{eval(m[1], {'__builtins__': {}}):.4g}"
        except (SyntaxError, ZeroDivisionError, TypeError, OverflowError):
            return "?"

    def prefix(m):
        v = float(m[1])
        f, u = next(((f, u) for f, u in ((1e12, "T"), (1e9, "G"), (1e6, "M"), (1e3, "k"), (0.1, ""), (1e-3, "m"), (1e-6, "u"), (1e-9, "n"), (1e-12, "p"), (1e-15, "f")) if abs(v) >= f), (1e-18, "a"))
        return f"{v / (f if u else 1):.5g}{u}" if v else "0"
    x = re.sub(r"\[to_eng ([-+.\deE]+)\]", prefix, re.sub(r"\[ev \{([^{}\[\]]*)\}\]", ev, t[8:-1]))
    return "" if "[" in x else x
