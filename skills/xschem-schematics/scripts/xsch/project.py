"""The folder of a project: its settings (xsch.json), its kit, and where a symbol is found."""
import fnmatch
import json
import os

from . import pdk, symfile, tools
from .tools import Problem

FILE = "xsch.json"
DEFAULT = {
    "pdk": "ihp-sg13g2",                                          # name of an adapter in xsch/pdk
    "authors": "<your name>",                                     # stands in the title of every sheet
    "zone": "UTC",                                                # time zone of the history of the sheets, for example Europe/Berlin
    "programs": "programs",                                       # folder with the drawing programs (*.py) and descriptions (*.json)
    "benches": "tb",                                              # folder of the test benches; every other folder holds cells
    "grounds": ["0", "gnd*", "vss*", "agnd*", "dgnd*", "vgnd*"],   # names of nets that are a ground
    "supplies": ["vdd*", "vcc*", "avdd*", "dvdd*", "vpwr*"],      # names of nets that are a supply
    "bias": ["vb*", "ib*", "bias*", "vref*", "iref*"],             # names of bias lines and settings: like a supply, they may be joined by their name
    "finger_um": None,                                            # largest width of one finger of a transistor; null: the kit's own
    "fingers": 2,                                                 # largest number of fingers in one unit
    "length_um": None,                                            # largest length of a transistor; null: the kit's own
    "cap_um": 10,                                                 # largest side of one capacitor; a larger one is made of many equal small units times m
    "res_um": 20,                                                 # largest length of one resistor; a longer one is made of equal ones in series
    "digits": 2,                                                  # significant digits that a width or a length may have
    "models": [],                                                 # patterns of device models that may be used; empty: all of the kit
    "empty": 0.07,                                                # largest empty rectangle, share of the sheet
    "devices": 25,                                                # more devices than this on one sheet: make blocks
}


class Project:
    """A project's folder. home: where its settings, programs and conditions lie; folder: where the sheets, netlists, results and pictures are written, which is the same one except when `current` draws into a copy."""
    def __init__(self, folder=".", out=None):
        self.home = os.path.abspath(folder)
        self.folder = os.path.abspath(out) if out else self.home
        p = os.path.join(self.home, FILE)
        if not os.path.exists(p):
            raise Problem(f"{self.home} has no {FILE}, so it is no project. Make one: xsch.py init {folder} --pdk ihp-sg13g2")
        try:
            with open(p) as f:
                own = json.load(f)
        except ValueError as e:
            raise Problem(f"{p} is no valid JSON: {e}") from None
        odd = [k for k in own if k not in DEFAULT]
        if odd:
            raise Problem(f"{p}: unknown setting {', '.join(odd)}. There are: {', '.join(DEFAULT)}")
        self.set = {**DEFAULT, **own}
        self.kit = pdk.load(self.set["pdk"])
        self.program = ""                                             # the drawing program that runs now: the title of a sheet names it

    def __getitem__(self, k):
        return self.set[k]

    def path(self, *p):
        return os.path.join(self.folder, *p)

    @property
    def programs(self):
        return os.path.normpath(os.path.join(self.home, self["programs"]))

    @property
    def authors(self):
        return f"Authors: {self['authors']}"

    @property
    def finger(self):
        return self["finger_um"] or self.kit.finger_um

    @property
    def length(self):
        return self["length_um"] or self.kit.length_um

    def is_bench(self, ref):
        return ref.split("/")[0] == self["benches"]

    def _fits(self, name, setting):
        return any(fnmatch.fnmatch(name.lower(), p.lower()) for p in self[setting])

    def ground(self, net):
        return self._fits(net, "grounds")

    def supply(self, net):
        return self._fits(net, "supplies")

    def bias(self, net):
        return self._fits(net, "bias")

    def allowed(self, model):
        return self._fits(model, "models")

    def folders(self):
        """Where xschem looks for a symbol, in its order: the project first, then the kit, then xschem's own library."""
        lib = os.path.join(tools.sharedir(), "xschem_library")
        return [self.folder, *self.kit.symbol_folders(), lib, os.path.join(lib, "devices")]

    def find(self, ref, must=True):
        """The file of a symbol as a sheet names it."""
        for d in self.folders():
            p = os.path.join(d, ref)
            if os.path.exists(p):
                return p
        if must:
            raise Problem(f"The symbol {ref} was not found. Looked in: {', '.join(self.folders())}")
        return None

    def symbol(self, ref):
        return symfile.load(self.find(ref))

    def owner(self, ref):
        """Who a symbol belongs to: 'own', 'kit', 'xschem', or None when it is not found."""
        p = self.find(ref, False)
        if not p:
            return None
        inside = lambda d: os.path.realpath(p).startswith(os.path.realpath(d) + os.sep)  # noqa: E731
        return "own" if inside(self.folder) else "kit" if inside(self.kit.root()) else "xschem" if inside(tools.sharedir()) else "own"

    def env(self):
        """The environment for ngspice: where the kit is."""
        return {**os.environ, "PDK_ROOT": os.path.dirname(self.kit.root()), "PDK": self.kit.folder}


_now = []


def use(project):
    """The project that Sheet() draws for from now on."""
    _now[:] = [project]
    return project


def current():
    """The project in use; without one, the nearest folder above the present one that has a settings file."""
    if not _now:
        d = os.getcwd()
        while not os.path.exists(os.path.join(d, FILE)) and os.path.dirname(d) != d:
            d = os.path.dirname(d)
        use(Project(d if os.path.exists(os.path.join(d, FILE)) else "."))
    return _now[0]
