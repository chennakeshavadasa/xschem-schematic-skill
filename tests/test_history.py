"""The history of a sheet: lines that come by themselves, with git and without, the button of the window, and results that stay when only a pin is new."""
import os
import re
import subprocess
import unittest

from common import Copy, needs
from xsch import build, carry, check, history, records, window

PROGRAM, CELL = "programs/ota5t.py", "cells/ota5t.sch"


def draw(e, what="", who="", names=()):
    p = e.project()
    for P in build.programs(p):
        build.build(p, P, what, who, names)
    return p


def lines(p, name="ota5t"):
    return [(r["by"], r["what"]) for r in history.entries(p, name)]


@needs("xschem")
class History(unittest.TestCase):
    def test_changes_in_words(self):
        a = "* t\n.subckt c d g\nXM1 d g 0 0 sg13_lv_nmos w=1u l=0.13u ng=1 m=1\nXM2 d g 0 0 sg13_lv_nmos w=1u l=0.13u ng=1 m=1\n.ends\n"
        said = lambda b: history.changes(history.own(a, "c"), history.own(b, "c"))  # noqa: E731
        self.assertEqual(said(a), "")
        self.assertEqual(said(a.replace("w=1u", "w=2u", 1)), "XM1 W 1u to 2u")
        self.assertEqual(said(a.replace("ng=1 m=1", "ng=1 m=4", 1)), "XM1 units 1 to 4")
        self.assertEqual(said(a.replace("XM2 d g 0", "XM2 d d 0")), "XM2 connected otherwise")
        self.assertEqual(said(a.replace("XM2", "XM3")), "new: XM3; taken out: XM2")

    def test_without_git(self):
        """The first line, no line for a sheet that only moved, one for a new size with its comment, and the sheet shows them."""
        with Copy() as e:
            os.remove(e.path("history/ota5t.txt"))
            p = draw(e)
            first = lines(p)
            self.assertEqual(len(first), 1)
            self.assertIn("6 devices and blocks", first[0][1])
            e.change(PROGRAM, 's.port("out", "out", 660, node)', 's.port("out", "out", 680, node)')
            e.change(PROGRAM, "s.wire((m4.D[0], node), (660, node))", "s.wire((m4.D[0], node), (680, node))")
            self.assertEqual(lines(draw(e)), first)
            e.change(PROGRAM, "pair=(7, 2.5, 2)", "pair=(8, 2.5, 2)")
            p = draw(e, "wider pair", "somebody")
            self.assertEqual(lines(p)[1:], [("somebody", "wider pair (XM1 W 7u to 8u; XM2 W 7u to 8u)")])
            t = e.read(CELL)
            self.assertIn("T {wider pair (XM1 W 7u to 8u; XM2 W 7u to 8u)}", t)
            self.assertRegex(t, r"T \{[^}]*, by somebody\}.*xsch=edited")
            self.assertEqual(history.behind(p, "ota5t"), "")

    def test_with_git(self):
        """All draws before one commit are one line, counted from the last commit; changed and changed back leaves none."""
        with Copy() as e:
            git = lambda *a: subprocess.run(["git", "-C", e.folder, "-c", "user.name=t", "-c", "user.email=t@example.com", *a], capture_output=True, check=True)  # noqa: E731
            git("init", "-q")
            git("add", "-A")
            git("commit", "-q", "-m", "begin")
            first = lines(e.project())
            for w in ("8", "9"):
                e.write(PROGRAM, re.sub(r"pair=\([\d.]+, 2.5, 2\)", f"pair=({w}, 2.5, 2)", e.read(PROGRAM)))
                p = draw(e, "wider pair" if w == "8" else "")
            self.assertEqual(lines(p), first + [(p["authors"], "wider pair (XM1 W 7u to 9u; XM2 W 7u to 9u)")])
            git("commit", "-q", "-a", "-m", "wider")
            e.change(PROGRAM, "pair=(9, 2.5, 2)", "pair=(6, 2.5, 2)")
            self.assertEqual(len(lines(draw(e))), len(first) + 2)
            e.change(PROGRAM, "pair=(6, 2.5, 2)", "pair=(9, 2.5, 2)")
            self.assertEqual(len(lines(draw(e))), len(first) + 1, "changed back before the commit")

    def test_saved_in_the_window(self):
        """What the button does after it has saved: a line, the box drawn anew, and `current` says that the program does not know the change."""
        with Copy() as e:
            p = e.project()
            before = e.read(CELL)
            n = len(lines(p))
            self.assertTrue(history.stamp(p, e.path(CELL), "somebody", "moved a name"))
            self.assertEqual(lines(p)[n:], [("somebody", "moved a name")])
            t = e.read(CELL)
            self.assertIn("T {moved a name}", t)
            self.assertRegex(t, r"T \{[^}]*, by somebody\}.*xsch=edited")
            bare = lambda t: sorted(ln for ln in t.splitlines() if "xsch=history" not in ln and "xsch=edited" not in ln)  # noqa: E731
            self.assertEqual(bare(t), bare(before), "nothing else has changed")
            self.assertEqual([f.show() for f in check.check(p, ["ota5t"])[0]], [])
            self.assertIn("saved in the window by somebody", history.behind(p, "ota5t"))

    def test_new_pin(self):
        """A pin that leads an inner net out takes the results away; carry brings them back, but not when a size has changed as well."""
        with Copy() as e:
            e.change(PROGRAM, 's.net("tail", 310, tail)', 's.net("tail", 310, tail)\n    s.port("io", "tail", 700, tail, flip=0)\n    s.wire((520, tail), (700, tail))')
            e.change(PROGRAM, '("ib", -30, -70, "inout", "beside")', '("ib", -30, -70, "inout", "beside"), ("tail", 30, -70, "inout", "beside")')
            e.change(PROGRAM, "s.supply(\"VDD\", x.VDD)", "s.supply(\"VDD\", x.VDD)\n    s.open(x.tail)")
            p = draw(e)
            self.assertIsNone(records.load(p, "ota5t"))
            self.assertEqual(carry.carry(p, ["ota5t:tail"]), (["ota5t"], []))
            d = records.load(p, "ota5t")
            self.assertIn("tail", d["carried"])
            self.assertAlmostEqual(d["dev"]["xm1"]["gmid"], 15.3, delta=0.1)
            with self.assertRaisesRegex(Exception, "no pin nothing"):
                carry.carry(p, ["ota5t:nothing"])
        with Copy() as e:
            e.change(PROGRAM, 's.net("tail", 310, tail)', 's.net("tail", 310, tail)\n    s.port("io", "tail", 700, tail, flip=0)\n    s.wire((520, tail), (700, tail))')
            e.change(PROGRAM, '("ib", -30, -70, "inout", "beside")', '("ib", -30, -70, "inout", "beside"), ("tail", 30, -70, "inout", "beside")')
            e.change(PROGRAM, "s.supply(\"VDD\", x.VDD)", "s.supply(\"VDD\", x.VDD)\n    s.open(x.tail)")
            e.change(PROGRAM, "tail=(7, 2, 2)", "tail=(7.1, 2, 2)")
            p = draw(e)
            done, left = carry.carry(p, ["ota5t:tail"])
            self.assertEqual((done, len(left)), ([], 1))
            self.assertIsNone(records.load(p, "ota5t"))


@needs("xschem", "Xvfb")
class Buttons(unittest.TestCase):
    """The real window of xschem with the project's window.tcl: what the two buttons do."""
    def test_check_and_save_and_values(self):
        with Copy() as e:
            p = draw(e)                                                # writes where the buttons find the program
            n = len(lines(p))
            out = e.path("said")
            tcl = f"""set o [open {{{out}}} w]
                catch {{
                    puts $o "menu [winfo exists .menubar.xsch] buttons [winfo exists .toolbar.bXschSave] [winfo exists .toolbar.bXschValues]"
                    xsch::check_and_save; update
                    .xschsave.who delete 0 end; .xschsave.who insert end somebody
                    .xschsave.what insert end "tried the button"
                    xsch::save_now .xschsave [xschem get schname]; update
                    xsch_values ota5t 1; update
                    set c [lindex $::xsch::W(.xschw1,curves) 0]
                    puts $o "viewer [winfo exists .xschw1] [lindex $c 0] [format %.2f [xsch::at $c 10]]"
                }} m
                puts $o $m
                close $o"""
            env = {**p.env(), "HOME": e.folder}                        # the name of the last author is kept in the home folder: not in that of the person who runs the tests
            window.command(p, tcl.replace("\n", "; "), CELL, env=env)
            said = e.read("said")
            self.assertIn("menu 1 buttons 1 1", said)
            self.assertIn("viewer 1 nominal 28.29", said)
            self.assertEqual(lines(p)[n:], [("somebody", "tried the button")])
            self.assertIn("T {tried the button}", e.read(CELL))


if __name__ == "__main__":
    unittest.main()
