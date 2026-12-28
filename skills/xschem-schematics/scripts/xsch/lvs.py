"""Are two netlists the same circuit? Both are given as devices: (path, model, nodes, {parameter: value}), as netlist.flat() yields them.

The nets are told apart by what hangs on them, step by step (colour refinement, as layout-versus-schematic programs do), so names do not matter. Drain and source of a transistor may change places, the ends of a
resistor and of a capacitor too. Sizes are compared afterwards, device by device."""
import hashlib
import math
import re

from . import netlist
from .values import value


def ends(d, kit):
    """The kind of every node of a device, in the order of its line."""
    m = d[1].lower()
    if kit.mos(m):
        return ("c", "g", "c", "b")
    if m[:2] in ("r ", "c ", "l "):
        return ("t", "t")
    if re.search(kit.resistor, m):
        return ("t", "t", "bulk")[:len(d[2])]
    return tuple(range(len(d[2])))


def sizes(d, kit):
    """What makes a device: a transistor of m equal units counts with its whole width and all its fingers; an ideal element with its value."""
    if " " in d[1]:
        return {"value": value(d[1].split(" ", 1)[1])}
    p = kit.size(d[1], d[3])
    if kit.mos(d[1]):
        m = p.pop("m", None) or 1.0
        p.update(w=p["w"] * m, ng=(p.get("ng") or 1.0) * m)
    return {k: v for k, v in p.items() if (k, v) not in (("m", 1.0), ("b", 0.0), ("ng", 1.0), ("subblock", 0.0))}


def colours(devs, fixed, kit):
    """The colours of the devices after every step of the refinement, until no more kinds appear."""
    h = lambda *a: hashlib.md5(repr(a).encode()).hexdigest()[:16]  # noqa: E731
    kind = [d[1].split(" ")[0].lower() for d in devs]
    pins = [list(zip(ends(d, kit), d[2])) for d in devs]
    net = {n: fixed.get(n, "") for p in pins for _, n in p}
    steps, seen = [], 0
    while True:
        dev = [h(k, sorted((str(e), net[n]) for e, n in p)) for k, p in zip(kind, pins)]
        steps.append(dev)
        at = {n: [] for n in net}
        for c, p in zip(dev, pins):
            for e, n in p:
                at[n].append((c, str(e)))
        net = {n: fixed.get(n) or h(sorted(at[n])) for n in net}
        k = len(set(net.values())) + len(set(dev))
        if k <= seen:
            return steps
        seen = k


def groups(devs, colour, kit):
    """{colour: its devices in the order of their sizes}"""
    order = lambda d: sorted((k, str(v)) for k, v in sizes(d, kit).items())  # noqa: E731
    o = {}
    for c, d in zip(colour, devs):
        o.setdefault(c, []).append(d)
    return {c: sorted(x, key=order) for c, x in o.items()}


def compare(a, b, kit, fixed=(), allowed=(), tol=0.01):
    """Differences between circuit a (drawn) and circuit b (reference), as texts. fixed: names of nets that are the same in both, the pins of the cell. allowed: listed deviations (path in a, parameter, value in a, value in b)."""
    fix = {"0": "gnd", **{n: f"pin {n}" for n in fixed}}
    ca, cb = colours(a, fix, kit), colours(b, fix, kit)
    n = max(len(ca), len(cb))
    ca, cb = ca + ca[-1:] * (n - len(ca)), cb + cb[-1:] * (n - len(cb))
    bad, used = [], set()
    num = lambda v: f"{v:g}" if isinstance(v, float) else str(v)  # noqa: E731
    k = next((k for k in range(n) if sorted(ca[k]) != sorted(cb[k])), n - 1)                    # the first step that tells them apart: there the devices with the fault stand, later all their neighbours too
    ga, gb = groups(a, ca[k], kit), groups(b, cb[k], kit)
    for c in sorted(set(ga) | set(gb)):
        x, y = ga.get(c, []), gb.get(c, [])
        if len(x) != len(y):
            bad.append(f"connected in another way: drawn {', '.join(d[0] for d in x) or 'nothing'}; reference {', '.join(d[0] for d in y) or 'nothing'}")
            continue
        for p, q in zip(x, y):
            s, t = sizes(p, kit), sizes(q, kit)
            for k in sorted(set(s) | set(t)):
                u, v = s.get(k, 1.0), t.get(k, 1.0)
                if u == v or isinstance(u, float) and isinstance(v, float) and abs(u - v) <= tol * max(abs(u), abs(v)):
                    continue
                same = lambda a, b: math.isclose(value(a), value(b), rel_tol=1e-6) if isinstance(value(a), float) and isinstance(value(b), float) else a == b  # noqa: E731
                hit = next((i for i, w in enumerate(allowed) if w[0].lower() == p[0] and w[1] == k and same(w[2], u) and same(w[3], v)), None)
                if hit is None:
                    bad.append(f"{p[0]} (reference: {q[0]}): {k} is {num(u)}, reference {num(v)}")
                else:
                    used.add(hit)
    return sorted(bad) + [f"listed deviation that is none: {', '.join(map(str, w))}" for i, w in enumerate(allowed) if i not in used]


def differences(drawn, reference, cell, kit, allowed=()):
    """The same for two netlists as texts. cell: the block that is compared; None: everything that stands outside a block."""
    ports = [netlist.ports(t, cell) if cell else [] for t in (drawn, reference)]
    bad = compare(list(netlist.flat(drawn, cell, kit)), list(netlist.flat(reference, cell, kit)), kit, sorted(set(ports[0]) & set(ports[1])), allowed)
    return bad + ([f"the pins differ: {', '.join(ports[0])}; reference {', '.join(ports[1])}"] if sorted(ports[0]) != sorted(ports[1]) else [])
