"""The process as an adapter. One module in this folder describes one kit: where its files lie, what its symbols are called, how sizes are written, how a corner is chosen, which limits its devices have.
Nothing else in this package knows a process. How to write a new one: references/new-process.md."""
import importlib
import os
import pkgutil
import re

from ..layers import SIZE, TEXT
from ..tools import Problem
from ..values import value

NAME, VALUE = f"layer={TEXT} weight=bold", f"layer={SIZE}"         # how a name and a size are written beside a device


class Kind:
    """One sort of device that a drawing program may ask for.

    ref    the symbol file, as xschem finds it
    pins   {name in the program: name in the symbol}, where they differ
    attrs  attributes that every instance gets
    texts  (text, dx, dy, size, xschem attributes) beside the symbol. They take the place of the symbol's own texts, so that they stand at the same place at every device; they show the instance's
           attributes, so they follow when a size is changed in the window
    body   the texts to use when the body goes to another net than the source and its name stands between
    mos    'n' or 'p' for a transistor
    lying  the symbol is turned by 90 degrees
    sized  a resistor or a capacitor of the kit: it needs w and l, in um"""
    def __init__(self, ref, pins=None, attrs=None, texts=(), body=(), mos="", lying=False, sized=False):
        self.ref, self.pins, self.attrs, self.texts, self.body, self.mos, self.lying, self.sized = ref, pins or {}, attrs or {}, texts, body or texts, mos, lying, sized


def beside(size, units):
    """The texts at the right of a transistor whose symbol has its drain and source 20 to the right of the middle: (as usual, with a named body)."""
    return ((("@name", 27, -21, 0.3, NAME), (size, 27, -2, 0.23, VALUE), (units, 27, 12, 0.23, VALUE)),
            (("@name", 27, -31, 0.3, NAME), (size, 27, 5, 0.23, VALUE), (units, 27, 19, 0.23, VALUE)))


def passive(expr, unit="", dx=16):
    """The texts at the right of a resistor or a capacitor: name, value, size. xschem computes the value itself from the size, so it follows when the size is changed in the window. expr: W and L in metres, and other
    attributes of the symbol in capital letters, with + - * / ( ) and ==. The sizes stand in the file as numbers (7e-06): xschem 3.4.7 cannot compute with 7u."""
    expr = re.sub(r"\b[A-Z]+\b", lambda m: f"@{m[0].lower()} ", expr)
    return (("@name", dx, -21, 0.3, NAME), (f"tcleval([to_eng [ev {{{expr}}}]]{unit})", dx, -3, 0.23, VALUE), ("tcleval([ev {@w * 1e6}]u / [ev {@l * 1e6}]u  m @m )", dx, 11, 0.23, VALUE))


# xschem's own library: ideal elements and sources, for test benches
_TWO = (("@name", 16, -19, 0.3, NAME), ("@value", 16, 0, 0.23, VALUE))
_SRC = (("@name", 21, -19, 0.3, NAME), ("@value", 21, 0, 0.23, VALUE))
_LIE = (("@name", 0, -27, 0.3, NAME + " hcenter=true"), ("@value", 0, 12, 0.23, VALUE + " hcenter=true"))
_PM = dict(P="p", M="m")
IDEAL = {
    "c": Kind("devices/capa.sym", _PM, dict(m=1), _TWO), "r": Kind("devices/res.sym", {}, dict(m=1), _TWO), "l": Kind("devices/ind.sym", _PM, dict(m=1), _TWO),
    "ch": Kind("devices/capa.sym", _PM, dict(m=1), _LIE, lying=True), "rh": Kind("devices/res.sym", {}, dict(m=1), _LIE, lying=True), "lh": Kind("devices/ind.sym", _PM, dict(m=1), _LIE, lying=True),
    "v": Kind("devices/vsource.sym", _PM, dict(savecurrent="false"), _SRC), "i": Kind("devices/isource.sym", _PM, {}, _SRC),
}


class Kit:
    """What the rest of the package asks a process. A module of this folder makes one object of a class derived from it and calls it KIT."""
    name = title = folder = ""                                     # its name; one line for people; the name of its folder in PDK_ROOT
    aliases = ()
    where = ""                                                     # where to get it
    library = ()                                                   # folders with symbols, below the kit's folder, in the order in which xschem looks
    models = ()                                                    # folders with simulation files; those that are missing are skipped
    main = ""                                                      # the file that every simulation needs (in one of these folders)
    kinds = {}                                                     # {kind: Kind}: nmos and pmos at least
    gate_file = ""                                                 # symbol of a library gate, with {kind} and {size}; empty: the kit has no gate symbols
    closed = ()                                                    # beginnings of the names of library gates: they stay closed when a netlist is opened
    names = dict(w="w", l="l", ng="ng", m="m")                     # what the kit's models call the size of a transistor
    unit = 1.0                                                     # what a bare number for a size stands for, in metres (1e-6: the kit counts in um)
    derived = ()                                                   # parameters that follow from the size or do not make another device
    resistor = r"res|rhigh|rppd|rsil"                              # models whose two ends may change places
    smallest = {}                                                  # {model: (width of a finger, length)} in um
    finger_um, length_um, grid_um = 10.0, 20.0, 0.005              # largest width of a finger, largest length, grid
    vdd, vdds, temps = 1.0, (), (-40, 27, 125)                     # supply and temperatures for a first look
    groups, corners = {}, {}                                       # {group: line with {corner}}, {corner: {group: name of the section}}; the first corner is the nominal one
    fixed = ()                                                     # model lines that no corner changes
    mismatch = None                                                # {group: line} for one chip with random devices, or None

    # ---- files -----------------------------------------------------------------------------------------------------------------------------
    def root(self, must=True):
        """The kit's folder."""
        base = os.environ.get("PDK_ROOT", "")
        places = [os.path.join(base, self.folder)] if base else []
        home = os.path.expanduser("~")
        places += [os.path.join(p, self.folder) for p in (os.path.join(home, ".ciel"), os.path.join(home, ".volare"), "/usr/share/pdk", "/usr/local/share/pdk", "/foss/pdks", os.path.join(home, "pdk"))]
        for p in places:
            if os.path.isdir(p):
                return p
        if must:
            raise Problem(f"The kit {self.folder} was not found. Set PDK_ROOT to the folder that contains {self.folder}" + (f" (now: {base})" if base else "") + f". {self.where}")
        return None

    def symbol_folders(self):
        r = self.root()
        return [os.path.join(r, f) for f in self.library]

    def model_folders(self):
        r = self.root()
        return [p for p in (os.path.join(r, f) for f in self.models) if os.path.isdir(p)]

    def missing(self, root):
        """Files that an installed kit still lacks, as texts: for the command doctor."""
        return []

    # ---- devices ---------------------------------------------------------------------------------------------------------------------------
    def mos(self, model):
        """'n', 'p', or '' for anything that is no transistor."""
        m = re.search(r"([np])(?:mos|fet)", model.lower())
        return m[1] if m and "cap" not in model.lower() and not self.is_gate(model) else ""

    def is_gate(self, model):
        return bool(self.closed) and model.startswith(self.closed)

    def mos_attrs(self, w, l, ng, m):
        """A transistor's size as its symbol wants it. w: width of one unit in um, all its fingers together; l in um; ng: fingers of one unit; m: equal units."""
        n = self.names
        return {n["w"]: f"{w:g}u", n["l"]: f"{l:g}u", n["ng"]: ng, n["m"]: m}

    def gate_attrs(self, vdd, vss):
        return dict(VDD=vdd, VSS=vss)

    def size(self, model, par):
        """The parameters of a device as numbers: w, l (metres), ng and m whatever the kit calls them, and the others that count."""
        back = {v.lower(): k for k, v in self.names.items()}
        o = {}
        for k, v in par.items():
            k = k.lower()
            if k in self.derived:
                continue
            k, x = back.get(k, k), value(v)
            o[k] = x * self.unit if k in ("w", "l") and isinstance(x, float) and re.fullmatch(r"[-+.\deE]+", str(v)) else x
        return o

    # ---- simulation ------------------------------------------------------------------------------------------------------------------------
    def lines(self, groups=("mos",), corner=None, mismatch=False):
        """The lines that load the models, for a bench. groups: which sorts of device the bench needs."""
        c = corner or next(iter(self.corners))
        if c not in self.corners:
            raise Problem(f"{self.title} has no corner {c}: {', '.join(self.corners)}")
        if mismatch and not self.mismatch:
            raise Problem(f"The adapter of {self.title} does not know how to switch mismatch on.")
        o = list(self.fixed)
        for g in groups:
            if g not in self.groups:
                raise Problem(f"{self.title} has no model group {g}: {', '.join(self.groups)}")
            o.append((self.mismatch.get(g) if mismatch else None or self.groups[g]).format(corner=self.corners[c].get(g, "")))
        return o

    def spiceinit(self):
        """What ngspice has to read before a netlist: it goes into a file .spiceinit in the folder where ngspice runs. PDK_ROOT and PDK are taken from the environment."""
        return "setcs sourcepath = ( $sourcepath " + " ".join(f"$PDK_ROOT/$PDK/{f}" for f in self.models) + " )\nset num_threads=1\n"

    def op(self, path, model):
        """{id, gm, gds, vth, vdsat, vgs, vds: ngspice's name of it} for the transistor at this path (instance names from the top, joined by dots, in lower case)."""
        raise NotImplementedError


def all_kits():
    """Every adapter in this folder."""
    return [importlib.import_module(f"{__name__}.{m.name}").KIT for m in pkgutil.iter_modules(__path__)]


def load(name):
    kits = all_kits()
    for k in kits:
        if name.lower() in (x.lower() for x in (k.name, k.folder, *k.aliases)):
            return k
    raise Problem(f"There is no adapter for the process {name}. There are: {', '.join(k.name for k in kits)}. How to write one: references/new-process.md")
