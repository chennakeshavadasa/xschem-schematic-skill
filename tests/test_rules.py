"""One planted fault for every rule of the check. The example has no finding; a copy of it gets one fault, and the check has to name its rule."""
import json
import os
import re
import unittest

from common import Copy, needs
from xsch import check, strokes as Y, symbol

CELL, SYM, BENCH, PROGRAM = "cells/ota5t.sch", "cells/ota5t.sym", "tb/tb_ota5t.sch", "programs/ota5t.py"
DAC = "cells/dac3.sch"
PINS = [("inp", -70, -30, "in"), ("inn", -70, 30, "in"), ("out", 70, 0, "out"), ("ib", -30, -70, "inout"), ("VDD", 0, -70, "inout"), ("VSS", 0, 70, "inout")]
BOX = (-50, -50, 50, 50)
MIM = "C {sg13g2_pr/cap_cmim.sym} 620 480 0 0 {name=C9 w=%s l=%s m=1}"
RES = "C {sg13g2_pr/rppd.sym} 620 480 0 0 {name=R9 w=1u l=%s b=0 m=1}"
NMOS = "C {sg13g2_pr/sg13_lv_nmos.sym} %d %d 0 0 {name=%s w=1u l=1u ng=1 m=1}"
PLANTS = {}


def plant(rule, example="ota5t"):
    """Marks a function that puts a fault for this rule into a copy of an example. A rule may have several."""
    def keep(f):
        PLANTS.setdefault(rule, []).append((f, example))
        return f
    return keep


def line(e, f, pattern):
    """The first line of a file that fits the pattern."""
    return next(ln for ln in e.read(f).splitlines() if re.search(pattern, ln))


def drop(e, f, pattern):
    e.change(f, line(e, f, pattern) + "\n", "")


def other(e, pins, code="", **more):
    """Puts a symbol with these pins on the bench; code: a block of code beside it."""
    e.write("cells/other.sym", symbol(pins, BOX, [Y.inverter(0, 0)], **more))
    e.add(BENCH, "C {cells/other.sym} 620 580 0 0 {name=x9}", *([f'C {{devices/code_shown.sym}} 20 1300 0 0 {{name=MODEL only_toplevel=true value="{code}"}}'] if code else []))


# ---- wires
@plant("slanted-wire")
def _(e): e.add(CELL, "N 600 440 660 480 {}")
@plant("slanted-wire")
def _(e): e.add(CELL, "N 600 430 660 490 {}", "N 660 430 600 490 {}")   # two that cross like those of a latch, but no two devices drive each other
@plant("loose-end")
def _(e): e.add(CELL, "N 600 440 660 440 {}")
@plant("four-meet")
def _(e): e.add(CELL, "N 400 380 400 400 {}")
@plant("wire-through-device")
def _(e): e.add(CELL, "N 340 450 440 450 {}")
@plant("wire-under-text")
def _(e): e.add(CELL, "N 306 306 360 306 {}")
@plant("named-net")
def _(e): e.add(CELL, *(f"C {{devices/lab_pin.sym}} {x} {y} 0 0 {{name=q{x}{y} lab=s{y}}}" for x in (610, 680) for y in (420, 450)))
@plant("two-names")
def _(e): e.add(CELL, "C {devices/lab_wire.sym} 600 250 0 0 {name=q1 lab=zz}")
@plant("wire-over-wire")
def _(e): e.add(CELL, "N 150 100 250 100 {}")                        # over a part of the supply line
@plant("wire-over-wire")
def _(e): e.add(CELL, "N 300 220 300 240 {}")                        # inside a longer upright one
@plant("loose-name")
def _(e): e.add(CELL, "C {devices/lab_wire.sym} 600 251 0 0 {name=q1 lab=out2}")
@plant("bus-width", "dac3")
def _(e): e.change(DAC, "lab=n[2:0]", "lab=n[1:0]")                    # three inverters on two nets
@plant("bus-width", "dac3")
def _(e): e.change(DAC, "lab=n[2:0]", "lab=n[3:0]")                    # and on four
@plant("lone-port")
def _(e): e.add(CELL, "C {devices/ipin.sym} 600 480 0 0 {name=q1 lab=spare}")
@plant("lone-port", "dac3")
def _(e): e.change(DAC, "lab=code[2:0]", "lab=code[3:0]")              # its last bit
@plant("two-outputs", "dac3")
def _(e): e.add(DAC, "C {sg13g2_inv_2.sym} 600 540 0 0 {name=X9 VDD=VDD VSS=VSS}", *(f"C {{devices/lab_pin.sym}} {x} 540 0 0 {{name=q{x} lab={n}[1]}}" for x, n in ((560, "code"), (640, "n"))))
@plant("two-outputs", "dac3")
def _(e): e.change(DAC, "lab=n[2:0]", "lab=n[2]")                      # the row of inverters on one net
@plant("undriven")
def _(e): drop(e, CELL, r"^N 200 410 280 410 ")                       # the gate line of the mirror loses its diode
@plant("undriven")
def _(e): e.add(CELL, NMOS % (600, 440, "M8"), "C {devices/lab_pin.sym} 580 440 0 0 {name=q1 lab=bias_n}")
@plant("idle-net")
def _(e): drop(e, CELL, r"^N 400 250 400 180 ")                       # the diode of the load: its drain is left with another drain
@plant("open-pin")
def _(e): e.add(CELL, MIM % ("5u", "5u"))
@plant("off-grid")
def _(e): e.add(CELL, "N 605 443 655 443 {}")
@plant("unnamed-pin")
def _(e): e.change(CELL, "lab=inn", 'lab=""')


# ---- texts
@plant("text-over-text")
def _(e): e.add(CELL, "T {over it} 307 300 0 0 0.3 0.3 {layer=3}")
@plant("text-over-line")
def _(e): e.add(CELL, "T {on it} 370 465 0 0 0.3 0.3 {layer=3}")
@plant("text-over-line")
def _(e): e.write(SYM, symbol(PINS, BOX, [Y.amplifier(0, 0, 100, 120), Y.label("here", 0, -30)], "amplifier", frame=False))
@plant("no-room")
def _(e): e.change(PROGRAM, "STATE, DRAWN)", "STATE, DRAWN, run='many words ' * 200)")


# ---- devices
@plant("missing-symbol")
def _(e): e.add(CELL, "C {sg13g2_pr/no_such.sym} 620 480 0 0 {name=C9}")
@plant("invented-device")
def _(e):
    e.write("cells/mine.sym", symbol([("D", 0, -40, "inout"), ("G", -40, 0, "in"), ("S", 0, 40, "inout")], (-20, -20, 20, 20), Y.mos(0, 0)).replace("type=subcircuit", "type=nmos"))
    e.add(CELL, "C {cells/mine.sym} 620 480 0 0 {name=M9}")
@plant("other-model")
def _(e): e.change(CELL, "name=M5 w=", "name=M5 model=my_nmos w=")
@plant("other-model")
def _(e): e.setting(models=["sg13_lv_nmos"])
@plant("ideal-in-cell")
def _(e): e.add(CELL, "C {devices/res.sym} 620 480 0 0 {name=R9 value=1k}")
@plant("large-device")
def _(e): e.change(CELL, "name=M5 w=7u l=2u ng=1 m=2", "name=M5 w=14u l=2u ng=1 m=1")
@plant("large-device")
def _(e): e.change(CELL, "name=M5 w=7u l=2u ng=1 m=2", "name=M5 w=14u l=2u ng=4 m=1")
@plant("large-device")
def _(e): e.change(CELL, "name=M5 w=7u l=2u", "name=M5 w=7u l=12u")
@plant("large-device")
def _(e): e.add(CELL, MIM % ("10.5u", "5u"))
@plant("large-device")
def _(e): e.add(CELL, MIM % ("5e-6", "30e-6"))
@plant("large-device")
def _(e): e.add(CELL, RES % "21u")
@plant("too-small")
def _(e): e.change(CELL, "name=M5 w=7u l=2u", "name=M5 w=0.1u l=2u")
@plant("size-grid")
def _(e): e.change(CELL, "name=M5 w=7u l=2u", "name=M5 w=7.0013u l=2u")
@plant("size-digits")
def _(e): e.add(CELL, (NMOS % (600, 440, "M8")).replace("w=1u", "w=4.00759u"))
@plant("match-frame")
def _(e): e.change(PROGRAM, '    s.match("input pair", "M1 M2")\n', "")
@plant("always-off")
def _(e): e.add(CELL, NMOS % (600, 440, "M8"), "N 580 440 580 470 {}", "N 580 470 620 470 {}")
@plant("series-transistors")
def _(e): e.add(CELL, NMOS % (600, 440, "M8"), NMOS % (600, 520, "M9"), "N 620 470 620 490 {}", "N 580 440 580 520 {}")
@plant("name-twice")
def _(e): e.change(CELL, "name=M6 w=", "name=M5 w=")
@plant("too-many-devices")
def _(e): e.setting(devices=5)
@plant("colours")
def _(e): e.add("xschemrc", 'set dark_colors "#000000 #ffffff"')


# ---- symbols
@plant("empty-symbol")
def _(e): e.write(SYM, symbol(PINS, BOX, what="block"))
@plant("empty-symbol")
def _(e): e.write(SYM, symbol(PINS, BOX, [Y.line(-6, 20, 6, 20)], "block"))
@plant("sign-missing")
def _(e): e.write(SYM, symbol([(*p, "plain") if p[3] == "in" else p for p in PINS], BOX, [Y.amplifier(0, 0, 30, 30)], "amplifier"))
@plant("sign-missing")
def _(e): other(e, [("clk", -70, 0, "in", "plain")])
@plant("sign-missing")
def _(e): other(e, [("en_n", -70, 0, "in", "plain")])
@plant("lead")
def _(e): e.change(SYM, "L 4 -70 -30 -50 -30 {}\n", "")
@plant("pin-name")
def _(e): drop(e, SYM, r"^T \{inp\}")
@plant("step")
def _(e): e.write(SYM, symbol(PINS, BOX, [Y.inverter(0, 0), Y.path((-40, 30), (-10, 30), (-10, 40), (20, 40))]))
@plant("symbol-ports")
def _(e): e.change(CELL, "lab=ib", "lab=bias_in")
@plant("symbol-ports")
def _(e): e.change(SYM, "name=ib dir=inout", "name=ib dir=in")
@plant("symbol-ports", "dac3")
def _(e): e.change("cells/dac3.sym", "name=code[2:0]", "name=code[1:0]")
@plant("no-sheet")
def _(e): other(e, [("a", -70, 0, "in"), ("y", 70, 0, "out")])
@plant("no-sheet")
def _(e): e.change(SYM, "type=subcircuit", "type=primitive")


# ---- numbers
@plant("size-shown")
def _(e): drop(e, CELL, r"^T \{@w / @l\}.*name=M5 ")
@plant("gmid-shown")
def _(e): drop(e, CELL, r"^T \{gm/ID")
@plant("typed-number")
def _(e): e.change(CELL, "gm/ID 15.3", "gm/ID 18.3")
@plant("typed-number")
def _(e): e.change(CELL, "T {20.0 uA}", "T {25.0 uA}")
@plant("current-place")
def _(e):                                                             # at the wire between M3 and M1
    e.change(CELL, line(e, CELL, r"^T \{10.0 uA\} 300 "), "T {10.0 uA} 250 280 0 0 0.24 0.24 {layer=21}")
@plant("current-arrow")
def _(e): e.change(CELL, "T {20.0 uA}", "T {-> 20.0 uA}")
@plant("current-arrow")
def _(e): e.add(CELL, "P 21 4 400 520 404 512 396 512 400 520 {fill=full}")
@plant("current-twice")
def _(e): e.add(CELL, "C {devices/gnd.sym} 300 570 0 0 {name=g9 lab=VSS}", "T {10.0 uA} 310 572 0 0 0.24 0.24 {layer=21}")
@plant("total-current")
def _(e): drop(e, CELL, r"^T \{20.0 uA\} 150 ")
@plant("markers")
def _(e): e.add(CELL, "P 21 5 300 700 306 700 306 706 300 706 300 700 {fill=full}")
@plant("markers")
def _(e): e.add(CELL, "A 21 300 700 4 0 360 {}")
@plant("curve-outside")
def _(e): e.add(CELL, "L 21 300 700 340 560 {}")
@plant("no-table")
def _(e): e.change(CELL, "xsch=conditions", "")


# ---- what a reviewer needs
@plant("box-missing")
def _(e): drop(e, CELL, r"^T \{Layout notes\}")
@plant("box-missing")
def _(e): drop(e, CELL, r"^T \{Shielding: none\}")
@plant("box-missing")
def _(e): e.change(CELL, "Authors: xschem-schematic-skill, example", "Authors: <your name>")
@plant("empty-area")
def _(e): e.add(CELL, "T {far away} 2600 1300 0 0 0.3 0.3 {layer=3}")
@plant("no-results")
def _(e): os.remove(e.path("results/ota5t.json"))
@plant("old-results")
def _(e): e.change("netlists/ota5t.spice", "w=4.4u", "w=4.5u", 2)
@plant("limit-missed")
def _(e):
    d = json.loads(e.read("results/ota5t.json"))
    d["checks"]["gbw"].update(min=17, ok=False)
    e.write("results/ota5t.json", json.dumps(d))


# ---- circuit
@plant("unused-pin")
def _(e): e.change("netlists/ota5t.spice", ".subckt ota5t ", ".subckt ota5t spare ")
@plant("global-net")
def _(e): e.add(CELL, "C {devices/gnd.sym} 300 550 0 0 {name=g9 lab=VSS}")
@plant("model-pins")
def _(e): other(e, [("a", -70, 0, "in"), ("y", 70, 0, "out")], ".subckt other y a\nR1 a y 1k\n.ends", bench=True)
@plant("model-pins")
def _(e): other(e, [("d[1:0]", -70, 0, "in"), ("y", 70, 0, "out")], ".subckt other d y\nR1 d y 1k\n.ends", bench=True)
@plant("model-pins")
def _(e): other(e, [("a", -70, 0, "in"), ("y", 70, 0, "out")], bench=True)
@plant("reference")
def _(e): e.change("reference/ota5t.spice", "com  ib   vss  vss", "com  a    vss  vss")
@plant("exception-unused")
def _(e): e.add(PROGRAM, 'ACCEPT = [("loose-end", "nowhere", "a reason")]')


class Rules(unittest.TestCase):
    def test_table(self):
        """Every rule says what it finds and how to repair it, and has a planted fault."""
        self.assertEqual(sorted(check.RULES), sorted(PLANTS))
        for k, v in check.RULES.items():
            self.assertTrue(len(v) == 2 and all(v), k)

    @needs()
    def test_examples_are_clean(self):
        for example, sheets in (("ota5t", 2), ("dac3", 4)):
            with self.subTest(example), Copy(example) as e:
                found, n = check.check(e.project())
                self.assertEqual([f.show() for f in found], [])
                self.assertEqual(n, sheets)

    @needs()
    def test_planted(self):
        for rule, plants in PLANTS.items():
            for k, (f, example) in enumerate(plants):
                with self.subTest(rule=rule, fault=k), Copy(example) as e:
                    f(e)
                    found = {x.rule for x in check.check(e.project())[0]}
                    self.assertIn(rule, found)

    @needs()
    def test_nets_that_are_right(self):
        """What the rules about nets must not report: a model in the code of a bench whose pins fit, an output that is left open with its sign, a pin of several bits on ground."""
        with Copy() as e:
            other(e, [("d[1:0]", -70, 0, "in"), ("y", 70, 0, "out")], ".subckt other d[1] d[0] y\nR1 d[1] y 1k\n.ends", bench=True)
            e.add(BENCH, "C {devices/gnd.sym} 550 580 0 0 {name=q1 lab=0}", "C {devices/noconn.sym} 690 580 0 0 {name=q2}")
            self.assertEqual({f.rule for f in check.check(e.project(), ["tb_ota5t"])[0]} & {"bus-width", "model-pins", "invented-device", "no-sheet", "open-pin", "undriven", "global-net"}, set())
        with Copy("dac3") as e:                                       # one net at all members of an array, and a bit that is named instead of tapped
            e.add(DAC, "C {sg13g2_inv_2.sym} 600 540 0 0 {name=X9[1:0] VDD=VDD VSS=VSS}", *(f"C {{devices/lab_pin.sym}} {x} 540 0 0 {{name=q{x} lab={n}}}" for x, n in ((560, "code[1]"), (640, "u[1:0]"))))
            e.add(DAC, *(f"C {{devices/noconn.sym}} {x} 540 0 0 {{name=q9}}" for x in (640,)))
            self.assertEqual({f.rule for f in check.check(e.project(), ["dac3"])[0]} & {"bus-width", "two-outputs", "undriven", "idle-net", "lone-port", "named-net"}, set())

    @needs()
    def test_frames(self):
        """Every group of the example has its frame, letter and colour; a frame that fits is no fault, one round devices that do not exist is."""
        with Copy() as e:
            t = e.read(CELL)
            self.assertEqual([len(re.findall(rf"^B {k} .*dash=6", t, re.M)) for k in (8, 18, 17)], [1, 1, 1])
            self.assertEqual(sorted(re.findall(r"^T \{([ABC]): ", t, re.M)), ["A", "B", "C"])
            e.change(PROGRAM, 's.match("input pair", "M1 M2")', 's.match("input pair", "M1 M2 M77")')
            self.assertIn("M77", " ".join(x.text for x in check.check(e.project(), ["ota5t"])[0] if x.rule == "match-frame"))

    @needs()
    def test_digits(self):
        """Two significant digits are the limit, and the limit is a setting."""
        for w, n, bad in (("4.00759u", 2, True), ("4.08u", 2, True), ("4.1u", 2, False), ("0.35u", 2, False), ("4.08u", 3, False)):
            with self.subTest(w), Copy() as e:
                e.setting(digits=n)
                e.add(CELL, (NMOS % (600, 440, "M8")).replace("w=1u", f"w={w}"))
                self.assertEqual("size-digits" in {x.rule for x in check.check(e.project(), ["ota5t"])[0]}, bad)

    @needs()
    def test_limits_of_sizes(self):
        """What is just as large as allowed is no fault; the limits are settings."""
        for lines in ([MIM % ("10u", "10u")], [MIM % ("10e-6", "2e-6")], [RES % "20u"], [NMOS.replace("w=1u l=1u ng=1", "w=20u l=1u ng=2") % (600, 440, "M8")]):
            with self.subTest(lines[0]), Copy() as e:
                e.add(CELL, *lines)
                self.assertNotIn("large-device", {x.rule for x in check.check(e.project(), ["ota5t"])[0]})
        with Copy() as e:
            e.add(CELL, MIM % ("8u", "8u"))
            e.setting(cap_um=5, finger_um=6)
            found = [x.text for x in check.check(e.project(), ["ota5t"])[0] if x.rule == "large-device"]
            self.assertEqual(len([t for t in found if t.startswith("C9") and "m=4 units of 4 um x 4 um" in t]), 1, found)
            self.assertEqual(sorted(t[:2] for t in found), ["C9", "M1", "M2", "M5", "M6"])

    @needs()
    def test_accept(self):
        """A rule may be broken with a reason; the finding stays visible."""
        with Copy() as e:
            e.add(CELL, "N 600 440 660 440 {}")
            e.add(PROGRAM, 'ACCEPT = [("loose-end", r"\\(6[06]0, 440\\)", "a wire for a later block")]')
            found, _ = check.check(e.project())
            self.assertEqual({(f.rule, f.reason) for f in found}, {("loose-end", "a wire for a later block")})
            self.assertEqual(len(found), 2)

    @needs()
    def test_any_file(self):
        """A sheet that no program draws is checked for its drawing, not for boxes and results."""
        with Copy() as e:
            e.write("other/free.sch", "v {xschem version=3.4.7 file_version=1.2}\nG {}\nK {}\nV {}\nS {}\nE {}\nN 0 0 100 0 {}\nC {devices/nothing.sym} 200 0 0 0 {name=x1}\n")
            found, n = check.check(e.project(), [e.path("other/free.sch")])
            self.assertEqual((sorted(f.rule for f in found), n), (["loose-end", "loose-end", "missing-symbol"], 1))


if __name__ == "__main__":
    unittest.main()
