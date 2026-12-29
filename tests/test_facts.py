"""The facts about xschem and ngspice that references/xschem-facts.md states, looked at again with the installed programs: with a new version this shows which of them have changed."""
import json
import os
import re
import shutil
import tempfile
import unittest

from common import KIT, SKILL, Project, needs
from xsch import build, names, starter, tools
from xsch.texts import attrs

HEAD = "v {xschem version=3.4.7 file_version=1.2}\nG {}\nK {%s}\nV {}\nS {}\nE {}\n"
SYM = HEAD % 'type=subcircuit\nformat="@name @pinlist @symname"\ntemplate="name=x1"' + "B 5 37.5 -2.5 42.5 2.5 {name=B dir=out}\nB 5 -2.5 -2.5 2.5 2.5 {name=A dir=in}\nL 4 0 0 40 0 {}\n"
PATH = "set XSCHEM_LIBRARY_PATH {%s:%s/xschem_library}\n"
LAB = "C {devices/lab_pin.sym} %g %g 0 0 {name=%s lab=%s}"
PART = "C {%s.sym} %g %g 0 0 {name=%s}"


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

    def symbol(self, name, *pins, kind="subcircuit"):
        """A symbol whose pins lie under each other, 20 apart."""
        self.write(f"start/{name}.sym", HEAD % f'type={kind}\nformat="@name @pinlist @symname"\ntemplate="name=x1"' + "".join(f"B 5 -2.5 {20 * i - 2.5} 2.5 {20 * i + 2.5} {{name={n} dir=inout}}\n" for i, n in enumerate(pins)) + "L 4 0 0 40 0 {}\n")

    def net(self, *objects, tcl="", file="t.sch"):
        """The lines of the netlist that xschem writes for a sheet with these objects, without its comments and the empty blocks of symbols that have no sheet."""
        self.write("start/xschemrc", PATH % (os.path.join(self.d, "lib"), tools.sharedir()))
        self.sheet("start/" + file, *objects)
        code, t, self.said = self.run_in("start", file, tcl)
        self.assertEqual(code, 0)
        return [ln for ln in t.splitlines() if ln and not re.match(r"\*|\.end$", ln)]

    def says(self, sheet):
        """What xschem reports about the nets of a sheet when it is asked."""
        said = self.run_in("start", sheet, "set say [xschem netlist -messages]")[2]
        return [ln.strip() for ln in said.splitlines() if re.match(r"\s*(Error|Warning)", ln)]

    # ---- buses and arrays: references/buses.md
    def test_names_with_ranges(self):
        """names() spells a name out as xschem does; where the pin takes more nets than there are, xschem begins again from the start."""
        self.symbol("wide", "p[11:0]")
        forms = ["t", "a[3:0]", "a[0:3]", "a[6:0:2]", "a[0:1:4:3]", "a[3:0,7]", "a[3,1]", "a[3..0]", "a[1:0]_n", "a[2..0..2]", "VSS,r[3:1]", "2*a[1:0]", "a[1:0]*2", "(a,b)*2", "2*(a[1:0],b)", "2*VDD,a,b", "a[0..1..4..3]"]
        t = self.net(*(x for k, f in enumerate(forms) for x in (PART % ("wide", 0, 100 * k, f"X{k}"), LAB % (0, 100 * k, f"l{k}", f))))
        for k, f in enumerate(forms):
            got = next(ln for ln in t if ln.startswith(f"X{k} ")).split()[1:-1]
            self.assertEqual(got, [names(f)[i % len(names(f))] for i in range(12)], f)

    def test_arrays(self):
        self.symbol("unit", "a", "y", "VSS")
        self.symbol("two", "d[1:0]", "y")
        with open(os.path.join(SKILL, "references", "buses.md")) as f:
            shown = [ln for ln in re.search(r"^```spice\n(.*?)^```", f.read(), re.S | re.M)[1].splitlines() if ln[0] != "*"]
        part = lambda x, name, *nets: [PART % (x, *at, name) for at in ((0, 0),)] + [LAB % (0, 20 * i, f"l{i}", n) for i, n in enumerate(nets)]  # noqa: E731
        self.assertEqual([ln for ln in self.net(*part("unit", "X1[3:0]", "t[3:0]", "y", "VSS")) if ln[0] == "X"], shown)
        for name, nets, want in (("X1[0:3]", ("t[3:0]", "y", "VSS"), ["X1[0] t[3] y VSS unit", "X1[3] t[0] y VSS unit"]),
                                 ("X1[3:0]", ("t[1:0]", "y", "VSS"), ["X1[3] t[1] y VSS unit", "X1[1] t[1] y VSS unit"]),                        # too narrow: used again
                                 ("X1[1:0]", ("t[3:0]", "y", "VSS"), ["X1[1] t[3] y VSS unit", "X1[0] t[2] y VSS unit"])):                       # too wide: the last bits are left out
            t = [ln for ln in self.net(*part("unit", name, *nets)) if ln[0] == "X"]
            self.assertEqual([t[0], t[3 if len(t) > 3 and name == "X1[0:3]" else 2 if len(t) > 3 else 1]], want)
        for nets, want in ((("t[3:0]", "y"), ["X1[1] t[3] t[2] y two", "X1[0] t[1] t[0] y two"]), (("t[1:0]", "y"), ["X1[1] t[1] t[0] y two", "X1[0] t[1] t[0] y two"]), (("t", "y"), ["X1[1] t t y two", "X1[0] t t y two"])):
            t = self.net(*part("two", "X1[1:0]", *nets))
            self.assertEqual([ln for ln in t if ln[0] == "X"], want)
        self.assertIn(".subckt two d[1] d[0] y", t)
        self.assertEqual(self.net(*part("two", "X1[1:0]", "t[3:0]", "y"), tcl="set bus_replacement_char {__}")[:2], ["X1_1_ t_3_ t_2_ y two", "X1_0_ t_1_ t_0_ y two"])
        self.assertEqual(self.net(*part("two", "Xa_[1..0]", "t[3:0]", "y"))[1], "Xa_0 t[1] t[0] y two")

    def test_wire_without_a_name(self):
        """It takes the width of the smallest part on it."""
        self.symbol("unit", "a")
        for a, b, want in (("X1[3:0]", "X2", {"net1"}), ("X1[7:0]", "X2[3:0]", {f"net1[{k}]" for k in range(4)}), ("X2[3:0]", "X1[7:0]", {f"net1[{k}]" for k in range(4)})):
            t = [ln.split() for ln in self.net(PART % ("unit", 0, 0, a), PART % ("unit", 100, 0, b), "N 0 0 100 0 {}") if ln[0] == "X"]
            self.assertEqual({ln[1] for ln in t}, want)
            self.assertEqual(len(t), len(names(a)) + len(names(b)))

    def test_tap(self):
        """bus_tap.sym gives its wire the name of the bus with the number at the tap; for a bus with the bits t3, t2 ... the number stands without brackets."""
        self.symbol("unit", "a")
        for bus, bit, want in (("t[7:0]", "[3]", "t[3]"), ("t[7..0]", "3", "t3"), ("t[7..0]", "[3]", "t[3]")):
            t = self.net("N 0 0 100 0 {bus=true}", LAB % (0, 0, "l1", bus), f"C {{devices/bus_tap.sym}} 50 0 0 0 {{name=l2 lab={bit}}}", "N 60 -10 200 -10 {}", PART % ("unit", 200, -10, "X1"))
            self.assertIn(f"X1 {want} unit", t)

    def test_description_with_a_bus(self):
        """A sheet as JSON with an array, a bus pin, taps, and places that are named with their ranges."""
        starter.init(self.d + "/p", "ihp-sg13g2", "a test")
        p = Project(self.d + "/p")
        calls = [["gate", "inv", "X5[2:0]", 250, 460, "VDD", "VSS", {"size": 2}], ["wire", [120, 460], "$X5[2:0].A", {"bus": True}], ["port", "in", "code[2:0]", 120, 460], ["wire", "$X5[2:0].Y", [840, 460], {"bus": True}],
                 ["net", "n[2:0]", 330, 460], ["dev", "nmos", "M1[1:0]", 500, 300, {"w": 1, "l": 0.13, "body": "VSS"}], ["tap", 2, 460, 460], ["wire", ["$M1[1:0].G.x-10", 450], "$M1[1:0].G"]]
        with open(p.path("programs/t.json"), "w") as f:
            json.dump({"sheets": {"cells/t": calls}}, f)
        for P in build.programs(p, ["t"]):
            build.build(p, P)
        with open(p.path("netlists/t.spice")) as f:
            t = f.read()
        self.assertEqual(re.findall(r"^X5\S+ \S+ \S+", t, re.M), ["X5[2] n[2] code[2]", "X5[1] n[1] code[1]", "X5[0] n[0] code[0]"])
        self.assertEqual(re.findall(r"^XM1\S+ \S+ (\S+)", t, re.M), ["n[2]", "n[2]"])

    # ---- nets: references/xschem-facts.md
    def test_two_names(self):
        """The name that stands first in the file counts, a pin of the sheet too."""
        self.symbol("unit", "a")
        port, name = "C {devices/ipin.sym} 0 0 0 0 {name=p1 lab=in}", "C {devices/lab_wire.sym} 50 0 0 0 {name=l1 lab=other}"
        rest = ["N 0 0 100 0 {}", PART % ("unit", 100, 0, "X1")]
        for order, want in (((port, name), "in"), ((name, port), "other")):
            t = self.net(*order, *rest, tcl="set top_is_subckt 1")
            self.assertEqual(t[:2], [".subckt t in", f"X1 {want} unit"])
        self.assertIn("Error: Net shorted: other - in", self.says("t.sch"))

    def test_name_beside_the_wire(self):
        """One unit beside the wire: the wire has another name, xschem ends as if all were well, and says something only when it is asked."""
        self.symbol("unit", "a")
        t = self.net("N 0 0 100 0 {}", LAB % (50, 1, "l1", "q"), PART % ("unit", 100, 0, "X1"))
        self.assertIn("X1 net1 unit", t)
        self.assertTrue(self.says("t.sch"))
        self.assertIn("X1 q unit", self.net("N 0 0 100 0 {}", LAB % (50, 0, "l1", "q"), PART % ("unit", 100, 0, "X1")))

    def test_what_is_joined(self):
        """The table of references/xschem-facts.md: every row as a drawing with a part A and a part B, and whether both get one net."""
        self.symbol("unit", "a")
        for what, wires, a, b, yes in (
                ("an end on a wire", ["N 0 0 100 0 {}", "N 50 0 50 100 {}"], (0, 0), (50, 100), True), ("crossing", ["N 0 0 100 0 {}", "N 50 -50 50 50 {}"], (0, 0), (50, 50), False),
                ("over a pin", ["N 0 0 100 0 {}"], (0, 0), (50, 0), True), ("over each other", ["N 0 0 100 0 {}", "N 50 0 200 0 {}"], (0, 0), (200, 0), True),
                ("inside another", ["N 0 0 100 0 {}", "N 20 0 80 0 {}", "N 80 0 80 50 {}"], (0, 0), (80, 50), True), ("pin on pin", [], (0, 0), (0, 0), True),
                ("a name at the crossing", ["N 0 0 100 0 {}", "N 50 -50 50 50 {}", LAB % (50, 0, "l1", "q")], (0, 0), (50, 50), True),
                ("one name twice", [LAB % (0, 0, "l1", "q"), LAB % (50, 0, "l2", "q")], (0, 0), (50, 0), True), ("ten units apart", ["N 0 0 90 0 {}"], (0, 0), (100, 0), False)):
            t = dict(ln.split()[:2] for ln in self.net(*wires, PART % ("unit", *a, "XA"), PART % ("unit", *b, "XB")) if ln[0] == "X")
            self.assertEqual(t["XA"] == t["XB"], yes, what)

    def test_type_of_a_symbol(self):
        """subcircuit without a sheet: xschem adds an empty block of its name. Another type: only the line that uses it, also where there is a sheet."""
        for kind, empty in (("subcircuit", True), ("primitive", False), ("block", False)):
            self.symbol("model", "a", "b", kind=kind)
            t = self.net(PART % ("model", 0, 0, "X1"), LAB % (0, 0, "l1", "p"), LAB % (0, 20, "l2", "q"))
            self.assertEqual((t[0], any(ln.startswith(".subckt model") for ln in t)), ("X1 p q model", empty), kind)
        self.sheet("start/model.sch", "C {devices/iopin.sym} 0 0 0 0 {name=p1 lab=a}")
        self.assertFalse(any(ln.startswith(".subckt model") for ln in self.net(PART % ("model", 0, 0, "X1"))))

    def test_global_over_a_pin(self):
        """A sign of a supply without global=false writes .GLOBAL; what ngspice makes of it: test_global_wins."""
        self.symbol("unit", "a")
        for more, want in (("", [".GLOBAL VDD"]), (" global=false", [])):
            t = self.net(PART % ("unit", 0, 0, "X1"), f"C {{devices/vdd.sym}} 0 0 0 0 {{name=l1 lab=VDD{more}}}")
            self.assertEqual([ln for ln in t if ln.startswith(".GLOBAL")], want)

    def test_quotation_marks(self):
        """A block of code with quotation marks, backslashes and braces comes back as it was; a plain quotation mark ends the text there and the rest is lost."""
        code = '.param a={1+2}\necho "two words" $x \\ end\nprint "t[3]"'
        t = self.net(f"C {{devices/code_shown.sym}} 0 0 0 0 {{{attrs(dict(name='S', only_toplevel='false', value=code))}}}")
        self.assertEqual(t, code.splitlines())
        t = self.net('C {devices/code_shown.sym} 0 0 0 0 {name=S only_toplevel=false value="echo "two words"\nprint a"}')
        self.assertNotIn("print a", "\n".join(t))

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

    def test_names_with_brackets(self):
        """references/buses.md: a bracket behind a name is a place in a list for print, let and write; quotation marks help. A transistor inside a member of an array is found by show, not by print."""
        t = """* t
.lib cornerMOSlv.lib mos_tt
.temp 27
Vdd vdd 0 1.2
V3 t[3] 0 pulse(0 1.2 1n 20p 20p 2n 4n)
V2 t[2] 0 0.5
B1 b 0 v=v(t[2])*2
Xa[1] t[3] y[1] vdd 0 inv
Xa[0] t[2] y[0] vdd 0 inv
Xb_1 t[2] z vdd 0 inv
.subckt inv a y vdd vss
XM1 y a vss vss sg13_lv_nmos w=1u l=0.13u ng=1 m=1 mm_ok=1
XM2 y a vdd vdd sg13_lv_pmos w=2u l=0.13u ng=1 m=1 mm_ok=1
.ends
.control
%s
.endc
.end
"""
        dev = ".xm1.nsg13_lv_nmos"
        out, raw, v = self.ng(t % f"""op
let good = "t[2]"*2
let plain = v(t[2])*2
let fine = v("t[2]") + v(b)
let far = @n.xb_1{dev}[ids]
let near = @n.xa[0]{dev}[ids]
let quoted = "@n.xa[0]{dev}[ids]"
print good
print fine
print far
print near
print quoted
print plain
show n.xa[0]{dev} : ids gm
tran 10p 6n
meas tran top max v(t[3])
write one.raw "t[3]"
write two.raw v(t[3])
write three.raw v("t[3]")""")
        self.assertEqual((v["good"], v["fine"], v["top"]), (1.0, 1.5, 1.2))
        self.assertIn("far", v)
        self.assertFalse({"plain", "near", "quoted"} & set(v), v)
        self.assertEqual(float(re.search(r"^\s+ids\s+(\S+)", out, re.M)[1]), float(f"{v['far']:.6g}"))
        self.assertEqual(raw, {"one.raw", "three.raw"})

    def test_brackets_and_logic(self):
        """references/buses.md: in the line of a digital part a bracket holds a list, so the names in it have none."""
        t = "* t\nV1 %s 0 1.2\na1 [%s] [q] adc\n.model adc adc_bridge(in_low=0.6 in_high=0.6)\na2 [q] [y] dac\n.model dac dac_bridge(out_low=0 out_high=1.2)\n.control\ntran 1n 10n\nmeas tran top max v(y)\n.endc\n.end\n"
        self.assertEqual(self.ng(t % ("d1", "d1"))[2].get("top"), 1.2)
        self.assertNotIn("top", self.ng(t % ("d[1]", "d[1]"))[2])

    def test_global_wins(self):
        """references/xschem-facts.md: a global net takes the place of the pin of the same name inside a block."""
        t = "* t\nV1 vdda 0 1\nV2 vdd 0 5\nx1 y vdda cell\nR9 y 0 1g\n%s.subckt cell a VDD\nR1 a VDD 1k\n.ends\n.control\nop\nprint y\n.endc\n.end\n"
        self.assertEqual([round(self.ng(t % g)[2]["y"], 3) for g in ("", ".global vdd\n")], [1.0, 5.0])

    def test_first_block_counts(self):
        """Of two blocks with one name ngspice takes the first and warns; the reader of netlists does the same."""
        from xsch import netlist
        t = "* t\nV1 a 0 1\nx1 a y m\nR9 y 0 1k\n.subckt m a y\nR1 a y 1k\n.ends\n.subckt m a y\nR1 a y 3k\n.ends\n.control\nop\nprint y\n.endc\n.end\n"
        out, _, v = self.ng(t)
        self.assertEqual(v["y"], 0.5)
        self.assertRegex(out, "(?i)redefinition of .subckt m")
        self.assertEqual(netlist.subckts(t)["m"][2], ["R1 a y 1k"])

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
