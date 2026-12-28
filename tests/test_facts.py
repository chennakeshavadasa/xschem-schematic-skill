"""The facts about xschem and ngspice that references/xschem-facts.md states, looked at again with the installed programs: with a new version this shows which of them have changed."""
import os
import re
import shutil
import tempfile
import unittest

from common import KIT, SKILL, needs
from xsch import tools

HEAD = "v {xschem version=3.4.7 file_version=1.2}\nG {}\nK {%s}\nV {}\nS {}\nE {}\n"
SYM = HEAD % 'type=subcircuit\nformat="@name @pinlist @symname"\ntemplate="name=x1"' + "B 5 37.5 -2.5 42.5 2.5 {name=B dir=out}\nB 5 -2.5 -2.5 2.5 2.5 {name=A dir=in}\nL 4 0 0 40 0 {}\n"
PATH = "set XSCHEM_LIBRARY_PATH {%s:%s/xschem_library}\n"


@needs("xschem")
class Xschem(unittest.TestCase):
    def setUp(self):
        self.d = os.path.realpath(tempfile.mkdtemp(prefix="xsch_test_"))
        for f in ("home/.xschem", "lib", "start/below", "out"):
            os.makedirs(os.path.join(self.d, f))
        self.write("lib/far.sym", SYM)
        self.write("start/here.sym", SYM)
        self.write("start/below/beside.sym", SYM)

    def tearDown(self):
        shutil.rmtree(self.d)

    def write(self, f, t):
        with open(os.path.join(self.d, f), "w") as g:
            g.write(t)

    def sheet(self, f, *lines):
        self.write(f, HEAD % "" + "\n".join(lines) + "\n")

    def run_in(self, folder, sheet, tcl="", env=None):
        """xschem writes the netlist of a sheet; `tcl` runs before and may fill the variable say. Returns (exit code, netlist without paths, what say holds)."""
        out = os.path.join(self.d, "out")
        t = f"set say {{}}; {tcl}; set f [open {{{out}/said}} w]; puts $f $say; close $f; set netlist_dir {{{out}}}; xschem netlist; exit"
        code, _ = tools.run([tools.need("xschem"), "-x", "-q", "--command", t, sheet], 60, os.path.join(self.d, folder), {**os.environ, "HOME": os.path.join(self.d, "home"), **(env or {})})
        with open(os.path.join(out, os.path.basename(sheet)[:-4] + ".spice")) as f, open(os.path.join(out, "said")) as g:
            return code, "\n".join(ln for ln in f.read().splitlines() if not re.match(r"\*\* s(ch|ym)_path", ln)), g.read().strip()

    def test_settings_and_symbols(self):
        """The settings of the start folder count, else those of the home folder. A symbol is looked up in the path, then from the start folder, not beside the sheet."""
        path = PATH % (os.path.join(self.d, "lib"), tools.sharedir())
        self.write("home/.xschem/xschemrc", path + "set whose home\n")
        self.sheet("start/below/t.sch", *(f"C {{{s}}} 0 {100 * i} 0 0 {{name=x{i}}}" for i, s in enumerate(("far.sym", "here.sym", "beside.sym", "below/beside.sym"))))
        code, t, said = self.run_in("start", "below/t.sch", "set say $whose")
        self.assertEqual(said, "home")
        self.write("start/xschemrc", path + "set whose folder\n")
        code, t, said = self.run_in("start", "below/t.sch", "set say $whose")
        self.assertEqual(said, "folder")
        self.assertEqual([bool(re.search(rf"^x{i} ", t, re.M)) for i in range(4)], [True, True, False, True], t)
        self.assertRegex(t, r"\*  x2 -  beside  IS MISSING")
        self.assertEqual(code, 0, "a missing symbol is no error for xschem")

    def test_own_library_by_default(self):
        """Without settings xschem finds gnd.sym, and not devices/gnd.sym."""
        self.sheet("start/t.sch", "C {devices/gnd.sym} 0 0 0 0 {name=l1 lab=a}", "C {gnd.sym} 0 100 0 0 {name=l2 lab=b}")
        t = self.run_in("start", "t.sch")[1]
        self.assertRegex(t, r"\*  l1 -  gnd  IS MISSING")
        self.assertNotRegex(t, r"\*  l2 ")

    def test_top_and_order_of_pins(self):
        """A sheet is written with its .subckt line as a comment unless top_is_subckt is set; its pins then stand in the order of the symbol file, not of the sheet."""
        self.write("start/xschemrc", PATH % (os.path.join(self.d, "lib"), tools.sharedir()))
        self.sheet("start/cell.sch", "C {devices/ipin.sym} 0 0 0 0 {name=p1 lab=A}", "C {devices/opin.sym} 40 0 0 0 {name=p2 lab=B}")
        self.assertIn("**.subckt cell A B", self.run_in("start", "cell.sch")[1])
        self.assertIn("\n.subckt cell A B\n", "\n" + self.run_in("start", "cell.sch", "set top_is_subckt 1")[1])
        self.write("start/cell.sym", SYM)
        self.assertIn("\n.subckt cell B A\n", "\n" + self.run_in("start", "cell.sch", "set top_is_subckt 1")[1])

    def test_global_nets(self):
        self.write("start/xschemrc", PATH % (os.path.join(self.d, "lib"), tools.sharedir()))
        self.sheet("start/t.sch", "C {far.sym} 0 0 0 0 {name=x1}", "C {devices/vdd.sym} 0 0 0 0 {name=l1 lab=VDD}", "C {devices/gnd.sym} 40 0 0 0 {name=l2 lab=VSS global=false}")
        t = self.run_in("start", "t.sch")[1]
        self.assertIn("x1 VSS VDD far", t)
        self.assertEqual(re.findall(r"\.GLOBAL (\w+)", t), ["VDD"])

    def test_texts_that_compute(self):
        """@name and %name both stand for an attribute, a bracket belongs to the name before it, a command that fails shows a question mark, and 3.4.7 cannot read 7u with its from_eng."""
        self.write("start/xschemrc", PATH % (os.path.join(self.d, "lib"), tools.sharedir()))
        self.sheet("start/t.sch", "C {far.sym} 0 0 0 0 {name=x1 w=7e-06}")
        want = {"@w ": "7e-06", "%w ": "7e-06", "[@w]": "[", "[@w ]": "[7e-06 ]", "%.3g": ".3g", "@none ": "", "tcleval([ev {@w * 1e6}]u)": "7u", "tcleval([to_eng [ev {@w / 1e9}]]F)": "7fF", "tcleval([no_such @w ])": "?"}
        tcl = f"foreach q [list {' '.join('{' + q + '}' for q in want)}] {{lappend say [string trim [xschem translate x1 $q]]}}; lappend say [catch {{from_eng 7u}}]; set say [join $say |]"
        said = self.run_in("start", "t.sch", tcl)[2].split("|")
        self.assertEqual(dict(zip(want, said)), want)
        if tools.version("xschem") == "3.4.7":
            self.assertEqual(said[-1], "1", "from_eng is broken in 3.4.7")

    def test_kit_reads_pwd(self):
        """The settings file of the IHP kit stops where the variable PWD is not set, as when a program starts xschem with a small environment; the project's own file sets it."""
        rc = os.path.join(KIT.root(), "libs.tech", "xschem", "xschemrc")
        with open(rc) as f:
            self.assertRegex(f.read(), r"(?m)^set netlist_dir \$env\(PWD\)")
        from xsch import starter
        self.assertIn("env(PWD)", starter.RC)


@needs("ngspice")
class Ngspice(unittest.TestCase):
    def ng(self, t, init=None):
        with tempfile.TemporaryDirectory(prefix="xsch_test_") as d:
            for f, x in (("t.cir", t), (".spiceinit", KIT.spiceinit() if init is None else init)):
                with open(os.path.join(d, f), "w") as g:
                    g.write(x)
            _, out = tools.run([tools.need("ngspice"), "-b", "t.cir"], 120, d, {**os.environ, "PDK_ROOT": os.path.dirname(KIT.root()), "PDK": KIT.folder})
            return out, {f for f in os.listdir(d) if f.endswith(".raw")}, {k: float(v) for k, v in re.findall(r"^\s*(\w+)\s*=\s*([-+.\deE]+)", out, re.M)}

    def test_first_line_and_settings(self):
        """The first line is a title, never a device; .spiceinit of the folder is read."""
        out = self.ng("r1 a 0 1k\nv1 a 0 1\n.control\nop\nprint i(v1)\necho mark $mine\n.endc\n.end\n", "set mine=yes\n")[0]
        self.assertRegex(out, r"i\(v1\) = (-)?0")
        self.assertIn("mark yes", out)

    def test_name_that_is_missing(self):
        """One vector that does not exist: `write` writes no file at all. `save` takes no offence, and the later write fails."""
        t = "* t\nv1 a 0 1\nr1 a b 1k\nc1 b 0 1p\n.control\n%s\ntran 10p 1n\nwrite one.raw v(a) v(nothere)\nwrite two.raw v(a) v(b)\nwrite three.raw v(a)\nmeas tran late when v(b)=5 rise=1\n.endc\n.end\n"
        out, raw, val = self.ng(t % "save all", "")
        self.assertEqual(raw, {"two.raw", "three.raw"})
        self.assertNotIn("late", val, "a measurement that fails prints no value")
        self.assertEqual(self.ng(t % "save v(a) v(nothere)", "")[1], {"three.raw"})

    def test_narrow_fingers(self):
        """The same width in narrow fingers carries less current in the kit's model."""
        i = {}
        for ng in (1, 2, 5, 20):
            i[ng] = -self.ng(f"* t\nvd d 0 0.6\nvg g 0 0.6\nXM1 d g 0 0 sg13_lv_nmos w=10u l=0.13u ng={ng} m=1 mm_ok=1\n.lib cornerMOSlv.lib mos_tt\n.temp 27\n.control\nop\nlet i = i(vd)*1e6\nprint i\n.endc\n.end\n")[2]["i"]
        self.assertEqual([round(v) for v in i.values()], [304, 257, 211, 163])

    def test_logic_by_default(self):
        """The digital models of ngspice with their default values are far slower than a gate of this process."""
        v = self.ng("""* t
vdd vdd 0 1.2
vin in 0 pulse(0 1.2 5n 20p 20p 10n 20n)
a1 [in] [d] adc
.model adc adc_bridge(in_low=0.6 in_high=0.6)
a2 d q inv
.model inv d_inverter
a3 [q] [y] dac
.model dac dac_bridge(out_low=0 out_high=1.2)
XM1 z in 0 0 sg13_lv_nmos w=0.74u l=0.13u ng=1 m=1 mm_ok=1
XM2 z in vdd vdd sg13_lv_pmos w=1.12u l=0.13u ng=1 m=1 mm_ok=1
.lib cornerMOSlv.lib mos_tt
.temp 27
.control
tran 10p 20n
meas tran model trig v(in) val=0.6 rise=1 targ v(y) val=0.6 fall=1
meas tran gate trig v(in) val=0.6 rise=1 targ v(z) val=0.6 fall=1
.endc
.end
""")[2]
        self.assertAlmostEqual(v["model"] * 1e9, 2.5, delta=0.1)
        self.assertAlmostEqual(v["gate"] * 1e12, 12.4, delta=0.3)

    def test_flip_flop_four_ways(self):
        """references/mixed-signal.md: a divider by two as transistors and as a model with default, with no and with fitted delays: how fast each of them still divides, its delay and its supply current."""
        with open(os.path.join(SKILL, "references", "mixed-signal.md")) as f:
            page = f.read()
        fitted = re.search(r"^```spice\n(.*?)^Cin", page, re.S | re.M)[1]
        plain = re.sub(r"( (rise|fall|clk)_delay=1(77)?p| t_(rise|fall)=20p)", "", fitted)
        ways = {"transistors": "Xd q dqn clk dqn rst vdd 0 sg13g2_dfrbp_1\n", "default": plain, "no delay": fitted.replace("177p", "1p"), "fitted": fitted}
        self.assertNotIn("delay", plain)

        def divide(way, f):
            v = self.ng(f"""* t
.lib cornerMOSlv.lib mos_tt
.include sg13g2_stdcell.spice
.param vdd=1.2
.temp 27
Vdd vdd 0 'vdd'
Vclk clk 0 pulse(0 1.2 1n 20p 20p {0.5 / f - 20e-12:g} {1 / f:g})
Vr rst 0 pwl(0 0 0.5n 0 0.52n 1.2)
{ways[way]}Cq q 0 5f
.control
save all
tran 1p {1e-9 + 14 / f:g}
meas tran a when v(q)=0.6 rise=1
meas tran b when v(q)=0.6 rise=6
meas tran late trig v(clk) val=0.6 rise=5 targ v(q) val=0.6 cross=5
meas tran i avg i(vdd) from=1n to={1e-9 + 14 / f:g}
.endc
.end
""")[2]
            return abs((v.get("b", 0) - v.get("a", 0)) * f / 10 - 1) < 0.01, v
        for way, yes, no, late, amps in (("transistors", 3.5e9, 4e9, 189e-12, 44e-6), ("default", 0.45e9, 0.55e9, 3.5e-9, 0), ("no delay", 20e9, None, 14e-12, 0), ("fitted", 5.4e9, 5.8e9, 189e-12, 0)):
            with self.subTest(way):
                self.assertTrue(divide(way, yes)[0])
                if no:
                    self.assertFalse(divide(way, no)[0])
                v = divide(way, min(1e9, yes))[1]
                self.assertAlmostEqual(v["late"] / late, 1, delta=0.05)
                self.assertAlmostEqual(-v["i"] * 1e6, amps * 1e6, delta=0.5)

    def test_load_of_a_model(self):
        """references/mixed-signal.md: a model takes no current from the net that it reads, so a ring that drives it runs too fast; a capacitor puts it right."""
        ring = "Xn n1 en clk vdd 0 sg13g2_nand2_1\n" + "".join(f"Xi{k} {f'n{k + 1}' if k < 4 else 'clk'} n{k} vdd 0 sg13g2_inv_1\n" for k in range(1, 5))
        f = {}
        for way, t in (("alone", ""), ("transistors", "Xd q qn clk qn en vdd 0 sg13g2_dfrbp_1\nCq q 0 5f\n"), ("model", "a1 [clk] [d] adc\n.model adc adc_bridge(in_low=0.6 in_high=0.6 rise_delay=1p fall_delay=1p)\n"), ("model and capacitor", "a1 [clk] [d] adc\n.model adc adc_bridge(in_low=0.6 in_high=0.6 rise_delay=1p fall_delay=1p)\nCin clk 0 2.8f\n")):
            f[way] = self.ng(f"* t\n.lib cornerMOSlv.lib mos_tt\n.include sg13g2_stdcell.spice\n.temp 27\nVdd vdd 0 1.2\nVen en 0 pwl(0 0 0.2n 0 0.22n 1.2)\n{ring}{t}.control\ntran 1p 6n\nmeas tran a when v(clk)=0.6 rise=5\nmeas tran b when v(clk)=0.6 rise=15\nlet f=10e-9/(b-a)\nprint f\n.endc\n.end\n")[2]["f"]
        self.assertEqual([round(v, 2) for v in f.values()], [3.34, 3.06, 3.34, 3.08])

    def test_bridge_of_ngspice(self):
        """Where a logic model meets an analog node without a bridge, ngspice puts one in for 3.3 V; the parameter vcc changes that."""
        t = "* t\n%sVin in 0 pulse(0 1.2 1n 20p 20p 5n 10n)\na2 in q inv\n.model inv d_inverter\nR1 q 0 100k\n.control\ntran 10p 20n\nmeas tran hi max v(q)\nmeas tran lo min v(q)\n.endc\n.end\n"
        self.assertEqual([self.ng(t % "")[2][k] for k in ("hi", "lo")], [3.3, 3.3])
        self.assertEqual([self.ng(t % ".param vcc=1.2\n")[2][k] for k in ("hi", "lo")], [1.2, 0.0])


if __name__ == "__main__":
    unittest.main()
