"""The whole way with the real tools, in a new project: init, a description in JSON, draw, check, simulate, picture, window, current. Skipped where xschem, ngspice or the kit is missing."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

from common import KIT, SCRIPTS, Problem, Project, needs
from xsch import build, check, records, sim, starter, window

INVERTER = {
    "symbols": {"cells/inv.sym": {"pins": [["a", -60, 0, "in", "beside"], ["y", 60, 0, "out", "beside"], ["VDD", 0, -60, "inout", "beside"], ["VSS", 0, 60, "inout", "beside"]], "box": [-40, -40, 40, 40], "what": "inverter",
                                  "picture": [["mos", -12, -18, {"p": True, "k": 0.6}], ["mos", -12, 18, {"k": 0.6}], ["line", 0, -40, 0, -36], ["line", 0, 40, 0, 36], ["line", 40, 0, 0, 0], ["line", -40, 0, -24, 0],
                                              ["line", -24, -18, -24, 18]]}},
    "sheets": {
        "cells/inv": [
            ["dev", "pmos", "M2", 280, 180, {"w": 2, "l": 0.13, "m": 2}],
            ["dev", "nmos", "M1", 280, 320, {"w": 1, "l": 0.13, "m": 2}],
            ["rail", "VDD", 100, 120, "$M2.S"], ["rail", "VSS", 400, 120, "$M1.S"],
            ["wire", "$M2.D", "$M1.D"], ["wire", ["$M1.D.x", 250], [420, 250]], ["port", "out", "y", 420, 250],
            ["wire", "$M2.G", [220, 180], [220, 320], "$M1.G"], ["wire", [120, 250], [220, 250]], ["port", "in", "a", 120, 250],
            ["results", 520, 40, 800, {"as": "low"}], ["pvt", 520, "$low+16", 800, "Every condition", {"as": "low"}],
            ["notes", ["Turns the signal round."], ["- Delay at most 60 ps with 20 fF."], {"first": "nothing"}, {"matching": "none needed"}],
            ["title", "Inverter", "test", "28 Dec 2026"]],
        "tb/tb_inv": [
            ["source", "V1", 120, 120, "'vdd'"], ["supply", "VDD", [120, 120]],
            ["source", "V2", 260, 240, "pulse(0 'vdd' 0.2n 20p 20p 1n 2n)"],
            ["dev", "cells/inv.sym", "x1", 440, 240], ["wire", [260, 240], "$x1.a"], ["net", "a", 310, 240],
            ["supply", "VDD", "$x1.VDD"], ["ground", "0", "$x1.VSS"],
            ["dev", "c", "C1", 560, 270, {"value": "20f"}], ["wire", "$x1.y", "$C1.P"], ["net", "y", 520, 240], ["ground", "0", "$C1.M"],
            ["results", 700, 40, 800, {"as": "low"}],
            ["code", 700, "$low+20", [["MODELS", 0, {"models": ["mos"]}], ["BENCH", 260, [".param vdd=1.2", ".temp 27", ".control", "save all", "tran 1p 2n", "meas tran fall trig v(a) val=0.6 rise=1 targ v(y) val=0.6 fall=1",
                                                                                              "meas tran low min v(y)", "write tb_inv.raw v(a) v(y)", ".endc"]]]],
            ["notes", "Measures the delay.", "One edge.", {"first": "nothing"}], ["title", "Bench of the inverter", "test", "28 Dec 2026"]]},
    "accept": [["empty-area", ".", "a test needs no full sheet"]],
}
ASK = {"bench": "tb_inv", "conditions": {"corner": ["tt", "ss"], "temp": [27, 125]}, "devices": "x1",
       "measures": {"fall": {"what": "Delay of the falling edge", "unit": "ps", "scale": 1e12, "max": 60}, "low": {"what": "Lowest output", "unit": "mV", "scale": 1000}}}


@needs("xschem", "ngspice", "Xvfb", "xterm")
class WholeWay(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.folder = tempfile.mkdtemp(prefix="xsch_test_")
        cls.first = starter.init(cls.folder, "ihp-sg13g2", "a test")
        with open(os.path.join(cls.folder, "programs", "inv.json"), "w") as f:
            json.dump(INVERTER, f)
        with open(os.path.join(cls.folder, "sim", "inv.json"), "w") as f:
            json.dump(ASK, f)
        cls.p = Project(cls.folder)
        cls.room = [b for P in build.programs(cls.p) for b in build.build(cls.p, P)]
        cls.before = {f.rule for f in check.check(cls.p)[0] if not f.reason}
        cls.rec = sim.simulate(cls.p, "inv", 2)
        cls.room += [b for P in build.programs(cls.p) for b in build.build(cls.p, P)]

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.folder, ignore_errors=True)

    def command(self, *a):
        r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "xsch.py"), "--project", self.folder, "--json", *a], capture_output=True, text=True, timeout=120)
        return r.returncode, json.loads(r.stdout)

    def test_1_start(self):
        self.assertEqual(set(self.first), {"xsch.json", "xschemrc", "simulations/.spiceinit", "window.tcl", "values.sym", "cells/xschemrc", "tb/xschemrc"})
        self.assertEqual(starter.init(self.folder), [], "a second init changes nothing")

    def test_2_netlist(self):
        t = records.text(self.p, "inv")
        self.assertIn(".subckt inv a y VDD VSS", t, "the order of the pins is that of the symbol")
        self.assertIn("XM2 y a VDD VDD sg13_lv_pmos w=2u l=0.13u ng=1 m=2 mm_ok=1", t)
        self.assertNotIn("/", t.split("\n", 1)[1], "no path of a machine")

    def test_3_results(self):
        self.assertIn("no-results", self.before)
        c = self.rec["checks"]["fall"]
        self.assertTrue(5 < c["nominal"] < 60 and c["worst"] > c["nominal"] and c["ok"], c)
        self.assertEqual(len(self.rec["rows"]), 4)
        self.assertEqual(set(self.rec["dev"]), {"xm1", "xm2"})
        self.assertTrue(-200 < self.rec["rows"][0]["low"] < 0, "the gate pulls the output a little below ground")

    def test_4_check(self):
        found, n = check.check(self.p)
        self.assertEqual((self.room, [f.show() for f in found if not f.reason], n), ([], [], 2))

    def test_5_same_in_the_window(self):
        r = window.press(self.p, "tb/tb_inv.sch", os.path.join(self.folder, "pictures", "tb_inv_window.png"), 40, clean_env=True)
        self.assertTrue(r["ok"], r)
        w = sim.raw(os.path.join(self.folder, "simulations", r["raw"]))
        half = lambda k, up: next(t + (0.6 - a) / (b - a) * (u - t) for t, u, a, b in zip(w["time"], w["time"][1:], w[k], w[k][1:]) if (a < 0.6 <= b if up else a > 0.6 >= b))  # noqa: E731
        self.assertAlmostEqual((half("v(y)", False) - half("v(a)", True)) * 1e12, self.rec["checks"]["fall"]["nominal"], delta=0.1)

    def test_6_command_line(self):
        code, d = self.command("picture")
        self.assertEqual((code, len(d["pictures"])), (0, 2))
        self.assertEqual(self.command("current"), (0, {"ok": True, "old": []}))
        code, d = self.command("fingerprint", "inv")
        self.assertEqual((code, d["results"], d["devices"]), (0, "belong to this circuit", {"sg13_lv_nmos": 1, "sg13_lv_pmos": 1}))
        code, d = self.command("compare", "netlists/inv.spice", "netlists/tb_inv.spice", "--cell", "inv")
        self.assertEqual((code, d["differences"]), (0, []))
        code, d = self.command("symbol", "nmos")
        self.assertEqual((code, set(d["pins"])), (0, {"D", "G", "S", "B"}))
        code, d = self.command("draw", "nothing")
        self.assertEqual((code, d["ok"]), (1, False))
        self.assertIn("No program draws nothing", d["problem"])

    def test_7_change_takes_results_away(self):
        """A drawing that moves keeps its results; another size loses them, and `current` and the check say so."""
        f = os.path.join(self.folder, "programs", "inv.json")
        try:
            for change, lost in ((("[420, 250]", "[440, 250]"), False), (('"w": 2,', '"w": 2.1,'), True)):
                with open(f, "w") as g:
                    g.write(json.dumps(INVERTER).replace(*change).replace('"y", 420, 250', '"y", 440, 250' if not lost else '"y", 420, 250'))
                p = Project(self.folder)
                for P in build.programs(p):
                    build.build(p, P)
                self.assertEqual("old-results" in {x.rule for x in check.check(p)[0]}, lost)
                self.assertEqual(any("results/inv.json" in x for x in build.current(p)), lost)
        finally:
            with open(f, "w") as g:
                json.dump(INVERTER, g)

    def test_8_model_that_is_missing(self):
        """A bench whose measurement gives nothing is a fault, not a zero."""
        out = sim.run(self.p, sim.deck(records.text(self.p, "tb_inv").replace("fall=1", "fall=9"), KIT, {}), keep=False)
        self.assertNotIn("fall", out["values"])


class Descriptions(unittest.TestCase):
    def test_faults_are_named(self):
        from xsch import describe
        with self.assertRaisesRegex(Problem, "call 1 .*neither a place"):
            with tempfile.TemporaryDirectory() as d:
                starter.init(d, "ihp-sg13g2", "a test")
                from xsch import project
                project.use(Project(d))
                describe.sheet("x.json", "cells/x", [["text", "$what is this", 0, "t"]])()


if __name__ == "__main__":
    unittest.main()
