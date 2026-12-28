"""Every kind of device that the adapter of the IHP kit offers, once with the real tools: its symbol, its line in the netlist, its models in ngspice, and the value that stands beside it on the sheet."""
import os
import shutil
import tempfile
import unittest

from common import KIT, Problem, Project, needs
from xsch import build, records, sim, starter
from xsch.geometry import Drawing
from xsch.values import computed, value

PROGRAM = '''
from xsch import Sheet

PARTS = {"rsil": (1, 20, 1), "rppd": (0.5, 10, 1), "rhigh": (1, 10, 2), "mim": (7, 7, 4), "mom": (5, 5, 4)}


def bench():
    s = Sheet("tb_kinds", "tb")
    for i, (k, (w, l, m)) in enumerate(PARTS.items()):
        d = s.dev(k, k, 300 * i, 0, w=w, l=l, m=m)
        s.source(f"V{k}", 300 * i - 100, -30, "dc 0.1 ac 1")
        s.wire((300 * i - 100, -30), d.P)
        s.ground("0", d.M)
    for i, (k, name, val) in enumerate((("r", "R1", "1k"), ("rh", "R2", "1k"), ("c", "C1", "1p"), ("ch", "C2", "1p"), ("l", "L1", "1u"), ("lh", "L2", "1u"))):
        d = s.dev(k, name, 300 * i, 300, value=val)
        s.to("in", d.P)
        s.to("0", d.M)
    s.source("Vin", 1800, 300, "dc 0.1 ac 1")
    s.to("in", (1800, 300))
    for i, k in enumerate(("nmos", "pmos", "nmos_hv", "pmos_hv")):
        d, v = s.dev(k, k, 300 * i, 600, w=5, l=0.5, m=2), "-" * (k[0] == "p")
        s.to(f"g{i}", d.G)
        s.to(f"d{i}", d.D)
        s.to("0", d.S)
        s.source(f"Vg{i}", 300 * i - 120, 700, v + "1.2")
        s.to(f"g{i}", (300 * i - 120, 700))
        s.source(f"V{k}", 300 * i, 700, v + "0.6")
        s.to(f"d{i}", (300 * i, 700))
    g = s.gate("inv", "x9", 1500, 600, "VDD", "0")
    s.to("0", g.A)
    s.to("y", g.Y)
    s.source("V8", 1500, 700, "1.2")
    s.supply("VDD", (1500, 700))
    s.code(0, 1000, [("MODELS", 0, s.kit.lines(("mos", "mos_hv", "res", "cap"))), ("BENCH", 400, """.temp 27
.control
save all
op
let rsil = -0.1/i(vrsil)
let rppd = -0.1/i(vrppd)
let rhigh = -0.1/i(vrhigh)
print rsil rppd rhigh i(vnmos) i(vpmos) i(vnmos_hv) i(vpmos_hv) v(y)
ac lin 1 1meg 1meg
let mim = -imag(i(vmim))/(2*pi*1e6)
let mom = -imag(i(vmom))/(2*pi*1e6)
print mim mom
.endc""")])
    return s


SHEETS = {"tb/tb_kinds": bench}
'''


@needs("xschem", "ngspice")
class Kinds(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.folder = tempfile.mkdtemp(prefix="xsch_test_")
        starter.init(cls.folder, "ihp-sg13g2", "a test")
        with open(os.path.join(cls.folder, "programs", "kinds.py"), "w") as f:
            f.write(PROGRAM)
        cls.p = Project(cls.folder)
        for P in build.programs(cls.p):
            build.build(cls.p, P)
        cls.text = records.text(cls.p, "tb_kinds")
        cls.got = {c: sim.run(cls.p, sim.deck(cls.text, KIT, {"corner": c}), keep=False)["values"] for c in ("tt", "ss")}

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.folder, ignore_errors=True)

    def test_every_kind_is_there(self):
        placed = {i.ref for i in Drawing(self.p, self.p.path("tb/tb_kinds.sch")).inst if i.sym}
        self.assertEqual({k.ref for k in KIT.kinds.values()} - placed, {"devices/isource.sym"}, "the current source stands in the example")

    def test_value_beside_the_device(self):
        """What the sheet says beside a resistor or a capacitor is what ngspice finds, to within 2 percent."""
        shown = {i.name: i.texts[1].t for i in Drawing(self.p, self.p.path("tb/tb_kinds.sch")).inst if i.name in self.got["tt"]}
        self.assertEqual(set(shown), {"rsil", "rppd", "rhigh", "mim", "mom"})
        for k, t in shown.items():
            v = value(t.rstrip("F"))
            self.assertAlmostEqual(self.got["tt"][k] / v, 1, delta=0.02, msg=f"{k}: {t} on the sheet, {self.got['tt'][k]:g} in ngspice")

    def test_corners_reach_every_model(self):
        for k in ("rsil", "rppd", "rhigh", "mim", "i(vnmos)", "i(vpmos)", "i(vnmos_hv)", "i(vpmos_hv)"):
            a, b = abs(self.got["tt"][k]), abs(self.got["ss"][k])
            self.assertTrue(a > 0 and abs(a - b) > 0.01 * a, f"{k}: {a:g} at tt, {b:g} at ss")
        self.assertEqual(self.got["tt"]["mom"], self.got["ss"]["mom"], "the kit's metal capacitor has no corners: say so wherever it decides something")

    def test_gate_of_the_library(self):
        self.assertIn(".subckt sg13g2_inv_1 ", self.text, "xschem writes the transistors of the gate from the kit's own sheet")
        self.assertAlmostEqual(self.got["tt"]["v(y)"], 1.2, delta=0.01)


class Computed(unittest.TestCase):
    def test_as_the_window_shows_it(self):
        self.assertEqual(computed("tcleval([to_eng [ev {(7e-5 / 5e-07 + 260 * 1e-05 / (5e-07 + 6e-9)) / 1}]])"), "5.278k")
        self.assertEqual(computed("tcleval([ev {7e-06 * 1e6}]u / [ev {1.05e-05 * 1e6}]u  m 4 )"), "7u / 10.5u  m 4 ")
        self.assertEqual(computed("tcleval([ev {7u * 1e6}]u)"), "?u", "xschem cannot compute with 7u either")
        self.assertEqual(computed("tcleval([exec date])"), "")
        self.assertEqual(computed("tcleval([ev {9**9**9}])"), "?")

    @needs()
    def test_size_is_asked_for(self):
        with tempfile.TemporaryDirectory() as d:
            starter.init(d, "ihp-sg13g2", "a test")
            from xsch import Sheet
            with self.assertRaisesRegex(Problem, "needs w and l"):
                Sheet("x", "cells", Project(d)).dev("mim", "C1", 0, 0, w=5)


if __name__ == "__main__":
    unittest.main()
