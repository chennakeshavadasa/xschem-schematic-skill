"""Reads netlists: the devices of a cell with the blocks inside it opened, and fingerprints of the circuit.

The recorded results carry these fingerprints: a sheet shows a number only while its circuit and its bench are those that were simulated. Another drawing, other names, another order, or a transistor made of units in
place of fingers keep the numbers; another size, connection, source or setting takes them away."""
import hashlib
import json
import re

from .tools import Problem
from .values import value

IDEAL = "rclvibefghdjqm"                                          # first letters of SPICE's own elements
BIT = re.compile(r"<(\d+)>")


def tokens(ln):
    """The words of a line. What stands in quotes or braces is one word, spaces around = do not count."""
    ln = re.sub(r"\s*=\s*", "=", ln)
    return re.findall(r"(?:[^\s'\"{(]|'[^']*'|\"[^\"]*\"|\{[^}]*\}|\([^)]*\))+", ln)


def logical(t):
    """The lines of a netlist after its title: continued lines joined, comments left out."""
    t = re.sub(r"\n[ \t]*\+", " ", "\n".join(ln for ln in t.splitlines()[1:] if not ln.lstrip().startswith("*")))
    for ln in t.splitlines():
        ln = re.sub(r"\s[$;].*$", "", ln).strip()
        if ln:
            yield ln


def clean(t, name, ref):
    """xschem's netlist without its comment lines (they hold paths of one machine), with a title: the first line of a SPICE file is never read as a device."""
    t = "\n".join(ln.rstrip() for ln in t.splitlines() if not re.match(r"\*\*|\* expanding|\*\.\w+|\* noconn|\* tap:", ln))
    return f"* {name}: written by xschem from {ref}.sch, not by hand\n" + re.sub(r"\n{3,}", "\n\n", t).strip("\n") + "\n"


def subckts(t):
    """{name: (pins, parameters, [lines of its elements])}; what stands outside every block under the name None. Of two blocks with one name the first counts, as in ngspice. The bit of a bus written t<3> is t[3] here."""
    o, cur, top, run = {}, None, ([], {}, []), False
    for ln in logical(t):
        low = ln.lower()
        if low.startswith((".control", ".endc")):
            run = low.startswith(".control")
        elif run:
            continue                                                  # commands, no elements
        elif low.startswith(".subckt"):
            w = tokens(BIT.sub(r"[\1]", ln))
            cur = ([x for x in w[2:] if "=" not in x and x.lower() != "params:"], dict(x.split("=", 1) for x in w if "=" in x), [])
            o.setdefault(w[1].lower(), cur)
        elif low.startswith(".ends"):
            cur = None
        elif ln[0].isalpha():
            (cur or top)[2].append(BIT.sub(r"[\1]", ln))
    o[None] = top
    return o


def flat(t, cell, kit, prefix="", nets=None, given=None, units=1.0, subs=None):
    """Every device of a cell, its blocks opened: (path, model, nodes, {parameter: text}), names in lower case. The gates of the kit's library stay closed, though xschem writes their transistors out. cell None: the
    whole netlist, as for a bench. A block that stands m times gives each of its devices m times the units."""
    subs = subs or subckts(t)
    key = cell.lower() if cell else None
    if key not in subs:
        raise Problem(f"The netlist has no block {cell}. There are: {', '.join(k for k in subs if k) or 'none'}")
    pins, params, els = subs[key]
    par_of = {k.lower(): v for k, v in {**params, **(given or {})}.items()}
    nets = nets or {p.lower(): p.lower() for p in pins}
    net = lambda n: "0" if n.lower() in ("0", "gnd") and n.lower() not in nets else nets.get(n.lower()) or prefix + n.lower()  # noqa: E731

    def put(v):
        """A parameter's value, with the block's own parameters set in."""
        k = v.strip("'\"{}").strip().lower()
        if k in par_of:
            return par_of[k]
        used = [p for p in par_of if re.search(rf"\b{re.escape(p)}\b", k)]
        if used:
            raise Problem(f"The block {cell} computes with its parameters ({v}): this reader puts a parameter in only where it stands alone. Write the sizes as numbers.")
        return v
    for ln in els:
        w = tokens(ln)
        first, path = w[0][0].lower(), (prefix + w[0]).lower()
        if first != "x" and first in IDEAL:
            n = 4 if first in "egm" else 3 if first in "jq" else 2
            yield path, " ".join([first] + [str(put(x)).lower() for x in w[1 + n:] if x.lower() != "m=1"]), [net(x) for x in w[1:1 + n]], {}
            continue
        if first == "a":                                              # a model of ngspice's own (XSPICE): its nodes may stand in brackets, a ~ turns one round
            w = [y for x in w for y in re.sub(r"%\w+|[\[\]()]", " ", x).split()]
            yield path, f"a {w[-1].lower()} {''.join('~' if x[0] == '~' else '.' for x in w[1:-1])}", [net(x.lstrip("~")) for x in w[1:-1]], {}
            continue
        par = {k.lower(): put(v) for k, v in (x.split("=", 1) for x in w if "=" in x)}
        w = [x for x in w if "=" not in x]
        model, nodes = w[-1], [net(n) for n in w[1:-1]]
        if model.lower() in subs and not kit.is_gate(model):
            many = value(par.pop("m", "1"))
            inner = subs[model.lower()][0]
            if len(inner) != len(nodes):
                raise Problem(f"{path}: {model} has {len(inner)} pins and is given {len(nodes)}")
            yield from flat(t, model, kit, path + ".", dict(zip((p.lower() for p in inner), nodes)), par, units * many, subs)
        else:
            if units != 1.0:
                m = next((k for k in (kit.names["m"].lower(), "m") if k in par), "m")
                par = {**par, m: f"{value(par.get(m, 1)) * units:g}"}
            yield path, model, nodes, par


def ports(t, cell):
    """The pins of a block, in their order."""
    subs = subckts(t)
    if cell.lower() not in subs:
        raise Problem(f"The netlist has no block {cell}.")
    return [p.lower() for p in subs[cell.lower()][0]]


def shape(kit, model, par):
    """The parameters of a device that make it what it is, as sorted texts: a transistor counts with the width of a finger and the number of its fingers, in one device or in units."""
    v = kit.size(model, par)
    if kit.mos(model):
        f = v.get("ng") or 1.0
        v.update(w=v["w"] / f, ng=f * (v.pop("m", None) or 1.0))
    return sorted((k, f"{x:.5g}" if isinstance(x, float) else str(x).lower()) for k, x in v.items() if (k, x) not in (("m", 1.0), ("b", 0.0), ("subblock", 0.0)))


def places(t, cell, kit):
    """{path of a device: its place in the circuit}: what it is and what hangs on its nodes, step by step outwards. Names of nets and devices and the order of the lines do not count, only the cell's own pins and
    ground."""
    h = lambda *a: hashlib.md5(repr(a).encode()).hexdigest()[:10]  # noqa: E731
    dev, on = list(flat(t, cell, kit)), {}
    for _, model, nd, _ in dev:
        for n in nd:
            on.setdefault(n, []).append(model[0] if " " in model else model)
    idle = {n for n, k in on.items() if n != "0" and cell is None and k.count("v") == 1 and set(k) == {"v", "i"}}        # a supply that feeds nothing but ideal current sources: to them it is ground
    dev = [(p, m, ["0" if n in idle else n for n in nd], par) for p, m, nd, par in dev if not (m.startswith("v ") and set(nd) <= idle | {"0"})]
    first = [h(m, shape(kit, m, par) if " " not in m else []) for _, m, _, par in dev]
    fixed = {"0"} | (set(ports(t, cell)) if cell else set())
    net, seen = {n: n if n in fixed else "" for _, _, nd, _ in dev for n in nd}, 0
    while True:
        now, at = [h(a, [net[n] for n in d[2]]) for a, d in zip(first, dev)], {n: [] for n in net}
        for c, d in zip(now, dev):
            for k, n in enumerate(d[2]):
                at[n].append((c, k))
        net = {n: n if n in fixed else h(sorted(x)) for n, x in at.items()}
        if len(set(now)) + len(set(net.values())) <= seen:
            return {d[0]: c for d, c in zip(dev, now)}
        seen = len(set(now)) + len(set(net.values()))


def _mark(*a):
    return hashlib.sha256(json.dumps(a).encode()).hexdigest()[:12]


def settings(t):
    """What a bench tells the simulator besides its circuit: models, temperature, parameters, options, the commands that run something, and those that work out a value: another meas line gives another number under the
    same name. Lines that only save or show do not count."""
    o, sub = [], False
    for ln in logical(t):
        ln = " ".join(ln.split()).lower()
        sub = sub and not ln.startswith(".ends") or ln.startswith(".subckt")
        if sub:
            o += [ln] if ln[0] == "." and not ln.startswith(".subckt") else []       # a model or a parameter inside a block
        elif (ln[0] == "." or re.match(r"(tran|op|dc|ac|noise|sens|disto|sp|pss|pz|tf|alter|altermod|alterparam|set|option|reset|run|let|meas|measure|print|fourier|fft|psd|linearize|setplot)\b", ln)) and not re.match(r"\.(ends?|control|endc|save)\b", ln):
            o.append(ln)
    return o


def of_bench(t, kit):
    """Fingerprint of a bench: its circuit with every source, and its settings."""
    return _mark(sorted(places(t, None, kit).values()), settings(t))


def of_cell(t, cell, kit):
    """Fingerprint of a cell: its circuit and the order of its pins."""
    return _mark(sorted(places(t, cell, kit).values()), ports(t, cell))


def models(t, cell, kit):
    """The devices of a cell whose symbols belong to the kit, as {model: how many}."""
    o = {}
    for _, m, _, _ in flat(t, cell, kit):
        if " " not in m:
            o[m] = o.get(m, 0) + 1
    return o
