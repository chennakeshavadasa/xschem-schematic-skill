"""IHP SG13G2, 130 nm BiCMOS, the open kit of IHP (IHP-Open-PDK)."""
import os

from . import IDEAL, NAME, VALUE, Kind, Kit, beside

_MOS, _BODY = beside("@w / @l", "ng @ng  m @m")
_PR = "sg13g2_pr/"


class SG13G2(Kit):
    name, title, folder = "ihp-sg13g2", "IHP SG13G2", "ihp-sg13g2"
    aliases = ("ihp", "sg13g2")
    where = "Get it from https://github.com/IHP-GmbH/IHP-Open-PDK; its README says how to compile the Verilog-A models for ngspice."
    library = ("libs.tech/xschem", "libs.tech/xschem/sg13g2_pr", "libs.ref/sg13g2_stdcell/sym/xschem", "libs.ref/sg13g2_io/sym/xschem")
    models = ("libs.tech/ngspice/models", "libs.ref/sg13g2_stdcell/spice")
    main = "cornerMOSlv.lib"
    kinds = {
        "nmos": Kind(_PR + "sg13_lv_nmos.sym", texts=_MOS, body=_BODY, mos="n"), "pmos": Kind(_PR + "sg13_lv_pmos.sym", texts=_MOS, body=_BODY, mos="p"),
        "nmos_hv": Kind(_PR + "sg13_hv_nmos.sym", texts=_MOS, body=_BODY, mos="n"), "pmos_hv": Kind(_PR + "sg13_hv_pmos.sym", texts=_MOS, body=_BODY, mos="p"),
        "rppd": Kind(_PR + "rppd.sym", attrs=dict(b=0, m=1), texts=(("@name", 14, -21, 0.3, NAME), ("@r", 14, -3, 0.23, VALUE), ("@w / @l", 14, 11, 0.23, VALUE))),
        "mom": Kind(_PR + "cap_cmomf.sym", dict(P="c0", M="c1"), dict(mmin=1, mmax=4, m=1), (("@name", 16, -21, 0.3, NAME), ("@c", 16, -3, 0.23, VALUE), ("@w / @l", 16, 11, 0.23, VALUE))),
        **IDEAL,
    }
    gate_file = "sg13g2_{kind}_{size}.sym"
    closed = ("sg13g2_",)
    derived = ("mm_ok",)                                           # only says that the kit's mismatch may act on the device
    smallest = {"sg13_lv_nmos": (0.15, 0.13), "sg13_lv_pmos": (0.15, 0.13), "sg13_hv_nmos": (0.3, 0.45), "sg13_hv_pmos": (0.3, 0.4)}
    finger_um, length_um = 10.0, 10.0                              # the kit's own largest finger (nmos_maxW in its technology file)
    vdd, vdds = 1.2, (1.08, 1.2, 1.32)
    groups = {"mos": ".lib cornerMOSlv.lib mos_{corner}", "mos_hv": ".lib cornerMOShv.lib mos_{corner}", "res": ".lib cornerRES.lib res_{corner}", "cap": ".lib cornerCAP.lib cap_{corner}"}
    corners = {c: dict(mos=c, mos_hv=c, res=r, cap=r) for c, r in (("tt", "typ"), ("ss", "wcs"), ("ff", "bcs"), ("sf", "typ"), ("fs", "typ"))}
    mismatch = {"mos": ".lib cornerMOSlv.lib mos_{corner}_mismatch", "mos_hv": ".lib cornerMOShv.lib mos_{corner}_mismatch", "res": ".lib cornerRES.lib res_{corner}_mismatch",
                "cap": ".lib cornerCAP.lib cap_{corner}_mismatch"}

    def spiceinit(self):
        return super().spiceinit() + "".join(f"osdi '$PDK_ROOT/$PDK/libs.tech/ngspice/osdi/{m}.osdi'\n" for m in ("psp103", "psp103_nqs", "r3_cmc", "mosvar", "cap_cmomi", "cap_cmomf"))

    def missing(self, root):
        f = "libs.tech/ngspice/osdi/psp103.osdi"
        return [] if os.path.exists(os.path.join(root, f)) else [f"{f} (the compiled transistor model: the kit's README says how to compile it with openvaf)"]

    def op(self, path, model):
        return {k: f"@n.{path}.n{model}[{v}]" for k, v in dict(id="ids", gm="gm", gds="gds", vth="vth", vdsat="vdss", vgs="vgs", vds="vds").items()}


KIT = SG13G2()
