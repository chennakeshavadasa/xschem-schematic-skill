"""SkyWater SKY130, 130 nm CMOS, as open_pdks installs it (sky130A). Its symbols count W and L in um without a unit."""
from . import IDEAL, Kind, Kit, beside

_MOS, _BODY = beside("@W / @L", "nf @nf  m @mult")
_PR = "sky130_fd_pr/"


class SKY130(Kit):
    name, title, folder = "sky130A", "SkyWater SKY130", "sky130A"
    aliases = ("sky130", "sky")
    where = "Install it with ciel (pip install ciel; ciel enable --pdk-family sky130 VERSION) or with open_pdks."
    library = ("libs.tech/xschem",)
    models = ("libs.tech/combined", "libs.tech/ngspice", "libs.ref/sky130_fd_sc_hd/spice")
    main = "sky130.lib.spice"
    kinds = {
        "nmos": Kind(_PR + "nfet_01v8.sym", texts=_MOS, body=_BODY, mos="n"), "pmos": Kind(_PR + "pfet_01v8.sym", texts=_MOS, body=_BODY, mos="p"),
        "nmos_lvt": Kind(_PR + "nfet_01v8_lvt.sym", texts=_MOS, body=_BODY, mos="n"), "pmos_lvt": Kind(_PR + "pfet_01v8_lvt.sym", texts=_MOS, body=_BODY, mos="p"),
        "pmos_hvt": Kind(_PR + "pfet_01v8_hvt.sym", texts=_MOS, body=_BODY, mos="p"),
        "nmos_hv": Kind(_PR + "nfet_g5v0d10v5.sym", texts=_MOS, body=_BODY, mos="n"), "pmos_hv": Kind(_PR + "pfet_g5v0d10v5.sym", texts=_MOS, body=_BODY, mos="p"),
        **IDEAL,
    }
    gate_file = "sky130_stdcells/{kind}_{size}.sym"
    closed = ("sky130_fd_sc_",)
    names, unit = dict(w="W", l="L", ng="nf", m="mult"), 1e-6
    derived = ("ad", "as", "pd", "ps", "nrd", "nrs", "sa", "sb", "sd", "m")          # the symbol computes them from W and nf; m repeats mult
    resistor = r"__res_"
    smallest = {f"sky130_fd_pr__{m}": s for m, s in dict(nfet_01v8=(0.42, 0.15), pfet_01v8=(0.42, 0.15), nfet_01v8_lvt=(0.42, 0.15), pfet_01v8_lvt=(0.42, 0.35), pfet_01v8_hvt=(0.42, 0.15),
                                                         nfet_g5v0d10v5=(0.42, 0.5), pfet_g5v0d10v5=(0.42, 0.5)).items()}
    finger_um, length_um = 10.0, 20.0
    vdd, vdds = 1.8, (1.62, 1.8, 1.98)
    groups = {"mos": ".lib sky130.lib.spice {corner}", "gates": ".include sky130_fd_sc_hd.spice"}
    corners = {c: dict(mos=c) for c in ("tt", "ss", "ff", "sf", "fs")}
    mismatch = {"mos": ".lib sky130.lib.spice {corner}_mm"}

    def mos_attrs(self, w, l, ng, m):
        return dict(W=f"{w:g}", L=f"{l:g}", nf=ng, mult=m)

    def gate_attrs(self, vdd, vss):
        return dict(VPWR=vdd, VPB=vdd, VGND=vss, VNB=vss)

    def spiceinit(self):
        return super().spiceinit() + "set ngbehavior=hsa\nset ng_nomodcheck\n"

    def op(self, path, model):
        return {k: f"@m.{path}.m{model}[{v}]" for k, v in dict(id="id", gm="gm", gds="gds", vth="vth", vdsat="vdsat", vgs="vgs", vds="vds").items()}


KIT = SKY130()
