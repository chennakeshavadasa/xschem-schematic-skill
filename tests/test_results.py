"""Recorded results: limits, tables, numbers, and when results are lost. Only the font is needed."""
import json
import os
import unittest

from common import Copy, Problem
from xsch import pdk, records, sim, texts
from xsch.layers import BAD, GOOD, SPEC, TEXT
from xsch.sheet import Sheet, worst_places
from xsch.texts import records as objects
from xsch.values import eng, short, sig, value

BENCH = "* t\n{lib}\n.param vdd={vdd}\n.temp 27\n.control\nop\nprint v(a)\nplot v(a)\n.endc\n"


class Numbers(unittest.TestCase):
    def test_read_and_write(self):
        self.assertEqual([value(x) for x in ("2.8u", "10k", "1meg", "1.5e-6", "3p", "abc", "'vdd'")], [2.8e-6, 1e4, 1e6, 1.5e-6, 3e-12, "abc", "'vdd'"])
        self.assertEqual([sig(x) for x in (0.012345, 9.996, 123.4, 0, 26.2)], ["0.0123", "10.0", "123", "0", "26.2"])
        self.assertEqual([eng(x, "A") for x in (9.62e-6, 58.1e-9, 2.7e-3, 0, 9.999e-7)], ["9.62 uA", "58.1 nA", "2.70 mA", "0 A", "1.00 uA"])
        self.assertEqual(short({"a": [1.23456789, 2], "b": float("nan")}), {"a": [1.23457, 2], "b": None})


class Limits(unittest.TestCase):
    def test_worst(self):
        """The value with the least room to its limit counts, not the largest one."""
        c = sim.judge(dict(what="gain", unit="dB", min=26), 28.0, [(28.0, "a"), (26.2, "b"), (31.0, "c")])
        self.assertEqual((c["worst"], c["at"], c["ok"], c["low"], c["high"], c["nominal"]), (26.2, "b", True, 26.2, 31.0, 28.0))
        self.assertFalse(sim.judge(dict(what="gain", unit="dB", min=26), 28.0, [(28.0, "a"), (25.9, "b")])["ok"])
        c = sim.judge(dict(what="duty", unit="%", min=45, max=55), 50.0, [(46.0, "a"), (54.8, "b")])
        self.assertEqual((c["worst"], c["ok"]), (54.8, True))

    def test_missing_value_is_a_fault(self):
        c = sim.judge(dict(what="gain", unit="dB", min=26), 28.0, [(28.0, "a"), ("fails", "b")])
        self.assertEqual((c["worst"], c["at"], c["ok"]), ("fails", "b", False))

    def test_places_of_the_worst(self):
        g = [dict(cols="ab", v=[[1.0, 5.0], [3.0, None]], min=0, q="x"), dict(cols="ab", v=[[9.0, 5.0], [7.0, 8.0]], max=10, q="y"), dict(cols="ab", v=[[1.0, 2.0], [3.0, 4.0]], q=None)]
        self.assertEqual(worst_places(g), {(0, 0, 0), (1, 0, 0)})


@unittest.skipIf(not texts.fontfile(), "not installed: the font Liberation Sans")
class Table(unittest.TestCase):
    def test_colours(self):
        """Exact values, the limit in the heading, the worst value bold: green inside its limit, red outside."""
        with Copy() as e:
            s = Sheet("t", "cells", e.project())
            s.conditions(0, 0, 700, "every condition", ["corner"], [("tt",), ("ss",)], [dict(name="gain, dB (>= 26)", cols=["cold", "hot"], v=[[28.12, 26.21], [27.0, 26.5]], f="{:.2f}", min=26, q="g"),
                                                                                       dict(name="current, uA (<= 30)", cols=["cold", "hot"], v=[[29.0, 31.5], [28.0, 30.5]], f="{:.1f}", max=30, q="i")])
            at = {f[0]: f[7] for k, f in objects(s.write()) if k == "T"}
        self.assertIn("gain, dB (>= 26)", at)
        look = lambda t: (int(at[t].split("layer=")[1].split()[0]), "weight=bold" in at[t])  # noqa: E731
        self.assertEqual([look(t) for t in ("26.21", "28.12", "27.00", "31.5", "30.5", "29.0")], [(GOOD, True), (TEXT, False), (TEXT, False), (BAD, True), (BAD, False), (TEXT, False)])
        self.assertEqual(look("gain, dB (>= 26)"), (SPEC, True))

    def test_markdown(self):
        with Copy() as e:
            t = records.markdown(json.loads(e.read("results/ota5t.json")))
        self.assertIn("| Voltage gain | 28.3 dB | 26.2 dB | >= 26 dB | ff, 125 C, 1.08 V | met |", t)
        self.assertEqual(sum(ln.startswith(("| tt", "| ss", "| ff", "| sf", "| fs")) for ln in t.splitlines()), 15)


class Belonging(unittest.TestCase):
    def test_lost_and_kept(self):
        with Copy() as e:
            p = e.project()
            self.assertEqual(records.misfit(p, "ota5t", records.read(p, "ota5t")), "")
            e.change("netlists/ota5t.spice", "XM1 ", "XM11 ")
            d = records.load(p, "ota5t")
            self.assertIn("xm11", d["dev"], "a renamed transistor keeps its numbers")
            e.change("netlists/tb_ota5t.spice", "cl=1p", "cl=2p")
            self.assertIn("the bench has changed", records.misfit(p, "ota5t", records.read(p, "ota5t")))
            self.assertIsNone(records.load(p, "ota5t"))
            e.change("netlists/tb_ota5t.spice", "cl=2p", "cl=1p")
            e.change("netlists/ota5t.spice", "w=4.4u", "w=5u")
            self.assertIn("the circuit has changed", records.misfit(p, "ota5t", records.read(p, "ota5t")))


class Decks(unittest.TestCase):
    def test_conditions(self):
        """The text of a bench at another corner, temperature, supply and with random devices, for each adapter."""
        for kit in pdk.all_kits():
            with self.subTest(kit.name):
                t = BENCH.format(lib="\n".join(kit.lines(("mos",))), vdd=kit.vdd)
                self.assertEqual(sim.nominal(t, kit, ("corner", "temp", "vdd")), dict(corner="tt", temp=27.0, vdd=kit.vdd))
                d = sim.deck(t, kit, dict(corner="ss", temp=-40, vdd=1.5))
                self.assertIn(kit.lines(("mos",), "ss")[-1], d)
                self.assertNotIn(kit.lines(("mos",), "tt")[-1], d)
                self.assertIn(".temp -40", d)
                self.assertIn(".param vdd=1.5", d)
                self.assertNotIn("plot", d)
                if kit.mismatch:
                    d = sim.deck(t, kit, dict(corner="tt"), seed=7)
                    self.assertIn(".options seed=7", d)
                    self.assertIn(kit.lines(("mos",), "tt", mismatch=True)[-1], d)
                with self.assertRaises(Problem):
                    sim.deck(t.replace(kit.lines(("mos",))[-1], ""), kit, dict(corner="ss"))
                with self.assertRaises(Problem):
                    sim.nominal(t, kit, ("corner", "vcc"))


if __name__ == "__main__":
    unittest.main()
