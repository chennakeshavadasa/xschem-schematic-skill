"""Plots and their notes: every number comes from the curve, a note that contradicts the results is a fault, and a big raw file keeps its peaks."""
import os
import struct
import tempfile
import unittest

from common import Copy, Problem, needs
from xsch import build, plots as PL, rawfile, sheet

T = [k / 10 for k in range(101)]                                       # 0 to 10 ns
PULSE = [min(1.2, max(0.0, (t - 2) * 1.2)) if t < 6 else max(0.0, 1.2 - (t - 6) * 0.6) for t in T]       # rises from 2 to 3 ns, falls from 6 to 8 ns


def find(note, **curves):
    return PL.measure(note, curves or {"out": (T, PULSE)}, "ns", "V")


class Measure(unittest.TestCase):
    def test_values(self):
        for note, text in ((PL.peak("out"), "1.2 V at 3 ns"), (PL.low("out", "{}"), "0 V"), (PL.value("out", 2.5), "0.6 V"), (PL.wide("out", text="{}"), "4.5 ns"), (PL.delay(0, "out"), "2.5 ns"), (PL.delay(0, "out", level2=0.12), "2.1 ns"),
                           (PL.delay("out", "out", "{} between", up2=False), "4.5 ns between"), (PL.passes("out", 0.6, "{x}: half"), "2.5 ns: half"), (PL.passes("out", 0.6, n=2), "7 ns")):
            with self.subTest(note["kind"], text=text):
                self.assertEqual(find(note)[1], text)
        self.assertEqual(find(PL.gap("a", "b", 5), a=(T, [1.2] * 101), b=(T, [0.9] * 101))[1], "0.3 V")

    def test_unit_that_a_person_says(self):
        self.assertEqual([PL.quantity(*q) for q in ((0.0816, "ns"), (23.0986e6, "Hz"), (1500, "ps"), (0, "V"), (-97.8, "degrees"), (0.00031, "V"))], ["81.6 ps", "23.1 MHz", "1.5 ns", "0 V", "-97.8 degrees", "310 uV"])

    def test_what_cannot_be_measured(self):
        for note, word in ((PL.peak("nothing"), "no curve"), (PL.passes("out", 2), "does not pass"), (PL.delay(0, "out", n2=2), "no edge 2"), (PL.delay(0, "out", same=3.0), "recorded result is 3"), (PL.passes("out", 0.6, same=2.0), "recorded")):
            with self.subTest(word), self.assertRaisesRegex(ValueError, word):
                find(note)
        find(PL.delay(0, "out", same=2.45))                            # within 3 %

    def test_axis(self):
        self.assertEqual(PL.nice(0, 14), [0, 2, 4, 6, 8, 10, 12, 14])
        self.assertEqual(PL.nice(-0.1, 1.1), [0, 0.2, 0.4, 0.6, 0.8, 1])
        self.assertEqual(PL.fine([0, 10, 20], 2), [-5, 5, 15, 25])
        self.assertEqual(PL.fine([0, 10, 30], 2), [], "unequal steps get no fine lines")

    def test_ribbon(self):
        """The band round a line is as wide everywhere, also at a corner and where the line turns back."""
        p = PL.ribbon([(0, 0), (10, 0), (10, 10)], 0.5)
        self.assertEqual([(round(x, 3), round(y, 3)) for x, y in p], [(0, 0.5), (9.5, 0.5), (9.5, 10), (10.5, 10), (10.5, -0.5), (0, -0.5), (0, 0.5)])
        self.assertTrue(all(abs(x) < 12 for x, _ in PL.ribbon([(0, 0), (10, 0), (0, 0.01)], 0.5)))


class Drawn(unittest.TestCase):
    @needs()
    def test_notes_on_a_sheet(self):
        """Notes and values find clean places: no text lies on a curve or on another text, and what contradicts the results is said."""
        with Copy() as e:
            build.use(e.project())
            s = sheet.Sheet("a", "cells")
            s.plot(0, 0, 500, 300, "P", [dict(x=T, y=PULSE, layer=PL.NOTE, name="out")], "ns", "V", (0, 10), (0, 1.4), range(0, 11, 2), [0, 0.5, 1], notes=[PL.wide("out"), PL.peak("out"), PL.at(6, "off"), PL.band(0.2, 1.3)])
            s.stack(0, 340, 500, 200, "S", T, [("clk", [1.2 * (t >= 1) for t in T], 1.2, 1), ("out", PULSE, 1.2, 21)], (0, 10), marks=[(6, "off")], notes=[PL.delay("clk", "out", same=1.55)])
            self.assertEqual(s.bad, [])
            from xsch.geometry import Drawing
            from xsch import check
            look = type("Look", (), dict(d=Drawing(e.project(), text=s._file())))
            self.assertEqual(list(check.texts(look)), [])
            self.assertEqual(look.d.marks, [], "dots and arrows of the kit are no markers")
            self.assertIn("1.55 ns", [t.t for t in look.d.texts])
            self.assertEqual([ln.split("\t")[2] for ln in s.data().splitlines() if ln.startswith("plot")], ["P", "S"])
            s.stack(0, 600, 500, 200, "S", T, [("out", PULSE, 1.2, 21)], (0, 10), notes=[PL.delay(0, "out", same=9)])
            self.assertIn("recorded result is 9", s.bad[0])

    @needs()
    def test_picture_and_curves(self):
        """The example shows its unity-gain frequency in the plot, and its curves are written for the viewer."""
        with Copy() as e:
            p = e.project()
            t = e.read("waves/ota5t.txt")
            self.assertTrue(t.count("\nplot\t") == 2 and t.count("\ncurve\t") == 4)
            self.assertIn("T {23.1 MHz}", e.read("cells/ota5t.sch"))
            self.assertIn("tclcommand=\"xsch_values ota5t 1\"", e.read("cells/ota5t.sch"))
            self.assertTrue(p.find("values.sym"))


class Raw(unittest.TestCase):
    def test_a_big_file(self):
        """200000 points in 2 x 50: the one high point stays, and only the wanted signal is read."""
        n = 200000
        with tempfile.TemporaryDirectory() as d:
            f = os.path.join(d, "a.raw")
            with open(f, "wb") as g:
                g.write(b"Title: t\nPlotname: Transient Analysis\nFlags: real\nNo. Variables: 3\nNo. Points: 200000\nVariables:\n\t0\ttime\ttime\n\t1\tv(a)\tvoltage\n\t2\ti(v1)\tcurrent\nBinary:\n")
                g.write(b"".join(struct.pack("<3d", k * 1e-12, 7.0 if k == 123456 else 0.5, -1e-6) for k in range(n)))
            self.assertEqual(rawfile.head(f)[:2], (["time", "v(a)", "i(v1)"], n))
            (_, x, y), = rawfile.curves(f, ["v(a)"], 50)
            self.assertTrue(len(x) <= 102 and max(y) == 7.0 and min(y) == 0.5 and x[0] == 0 and round(x[-1] * 1e12) == n - 1)
            self.assertAlmostEqual(x[list(y).index(7.0)] * 1e12, 123456, places=3)
            t = rawfile.text(f, ["v(a)", "i(v1)"], 50).split("\n")
            self.assertEqual((t[0].split("\t")[3], t[1].split("\t")[1:], t[4].split("\t")[1:]), ("us", ["v(a)", "V"], ["i(v1)", "A"]))
            with self.assertRaisesRegex(Problem, "no signal v\\(b\\)"):
                rawfile.curves(f, ["v(b)"])


if __name__ == "__main__":
    unittest.main()
