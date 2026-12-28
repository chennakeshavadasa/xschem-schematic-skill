"""GlobalFoundries GF180MCU, 180 nm CMOS, as open_pdks installs it (gf180mcuD)."""
from . import IDEAL, Kind, Kit, beside

_MOS, _BODY = beside("@W / @L", "nf @nf  m @m")
_PR = "symbols/"


class GF180MCU(Kit):
    name, title, folder = "gf180mcuD", "GlobalFoundries GF180MCU", "gf180mcuD"
    aliases = ("gf180mcu", "gf180", "gf180mcud")
    where = "Install it with ciel (pip install ciel; ciel enable --pdk-family gf180mcu VERSION) or with open_pdks."
    library = ("libs.tech/xschem",)
    models = ("libs.tech/ngspice",)
    main = "sm141064.ngspice"
    kinds = {
        "nmos": Kind(_PR + "nfet_03v3.sym", texts=_MOS, body=_BODY, mos="n"), "pmos": Kind(_PR + "pfet_03v3.sym", texts=_MOS, body=_BODY, mos="p"),
        "nmos_hv": Kind(_PR + "nfet_06v0.sym", texts=_MOS, body=_BODY, mos="n"), "pmos_hv": Kind(_PR + "pfet_06v0.sym", texts=_MOS, body=_BODY, mos="p"),
        **IDEAL,
    }
    names = dict(w="W", l="L", ng="nf", m="m")
    derived = ("ad", "as", "pd", "ps", "nrd", "nrs", "sa", "sb", "sd", "par")        # the symbol computes them from W and nf; par repeats m
    resistor = r"^[np]plus_u|^[np]polyf_|^nwell|^[rt]m\d"
    smallest = dict(nfet_03v3=(0.22, 0.28), pfet_03v3=(0.22, 0.28), nfet_06v0=(0.3, 0.7), pfet_06v0=(0.3, 0.55))
    finger_um, length_um = 10.0, 20.0
    vdd, vdds = 3.3, (2.97, 3.3, 3.63)
    fixed = (".include design.ngspice",)
    groups = {"mos": ".lib sm141064.ngspice {corner}", "res": ".lib sm141064.ngspice res_{corner}", "cap": ".lib sm141064.ngspice mimcap_{corner}"}
    corners = {c: dict(mos=m, res=r, cap=r) for c, m, r in (("tt", "typical", "typical"), ("ss", "ss", "ss"), ("ff", "ff", "ff"), ("sf", "sf", "typical"), ("fs", "fs", "typical"))}

    def op(self, path, model):
        return {k: f"@m.{path}.m0[{v}]" for k, v in dict(id="id", gm="gm", gds="gds", vth="vth", vdsat="vdsat", vgs="vgs", vds="vds").items()}


KIT = GF180MCU()
