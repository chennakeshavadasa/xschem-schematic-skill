"""The reader of netlists, the comparison of two circuits, and the fingerprints. Nothing has to be installed for them."""
import os
import unittest

from common import KIT, ROOT
from xsch import lvs, netlist, pdk

AMP = """* an amplifier
.subckt amp inp inn out ib vdd vss
XM3 x x vdd vdd sg13_lv_pmos w=2u l=1u ng=1 m=2 mm_ok=1
XM4 out x vdd vdd sg13_lv_pmos w=2u l=1u ng=1 m=2 mm_ok=1
XM1 x inp t vss sg13_lv_nmos w=3u l=1u ng=1 m=2 mm_ok=1
XM2 out inn t vss sg13_lv_nmos w=3u l=1u ng=1 m=2 mm_ok=1
XM5 t ib vss vss sg13_lv_nmos w=4u l=2u ng=1 m=2 mm_ok=1
XM6 ib ib vss vss sg13_lv_nmos w=4u l=2u ng=1 m=1 mm_ok=1
XR1 out net1 vss rppd w=1u l=10u b=0 m=1
XC1 net1 vss cap_cmim w=5u l=5u m=4
.ends
"""
BENCH = """* a bench
V1 vdd 0 'vdd'
I1 vdd ib 10u
x1 inp out out ib vdd 0 amp
V2 inp 0 dc 0.6 ac 1
C1 out 0 1p m=1
.lib cornerMOSlv.lib mos_tt
.param vdd=1.2
.temp 27
.control
save all
op
print v(out)
tran 1n 1u
meas tran top max v(out)
write bench.raw
.endc
""" + AMP.split("\n", 1)[1]


def swap(t, *pairs):
    for a, b in pairs:
        assert a in t, a
        t = t.replace(a, b, 1)
    return t


class Reader(unittest.TestCase):
    def test_lines(self):
        t = "title is no device\nR1 a b\n+ 1k ; a remark\n* a comment\nC1 a 0 1p $ another\nX1 a b dev w = 1u l='2 * a'\n"
        self.assertEqual(list(netlist.logical(t)), ["R1 a b  1k", "C1 a 0 1p", "X1 a b dev w = 1u l='2 * a'"])
        self.assertEqual(netlist.tokens("X1 a b dev w = 1u l='2 * a'"), ["X1", "a", "b", "dev", "w=1u", "l='2 * a'"])

    def test_blocks_are_opened(self):
        t = "* t\n.subckt inner a b w=1u\nXM1 a b 0 0 sg13_lv_nmos w=w l=1u ng=1 m=2\n.ends\n.subckt outer p q\nx1 p mid inner w=3u m=4\nx2 mid q inner\n.ends\n"
        d = {p: (m, n, par) for p, m, n, par in netlist.flat(t, "outer", KIT)}
        self.assertEqual(d["x1.xm1"], ("sg13_lv_nmos", ["p", "x1.mid" if "x1.mid" in d["x1.xm1"][1] else "mid", "0", "0"], {"w": "3u", "l": "1u", "ng": "1", "m": "8"}))
        self.assertEqual(d["x2.xm1"][2]["m"], "2")
        self.assertEqual(d["x2.xm1"][2]["w"], "1u")

    def test_library_gates_stay_closed(self):
        t = "* t\n.subckt sg13g2_inv_1 Y A VDD VSS\nX0 Y A VDD VDD sg13_lv_pmos w=1.12u l=0.13u ng=1 m=1\n.ends\n.subckt two a y vdd vss\nx1 n a vdd vss sg13g2_inv_1\nx2 y n vdd vss sg13g2_inv_1\n.ends\n"
        self.assertEqual([m for _, m, _, _ in netlist.flat(t, "two", KIT)], ["sg13g2_inv_1"] * 2)

    def test_sizes(self):
        """The same transistor as each kit writes it."""
        for name, model, par in (("ihp-sg13g2", "sg13_lv_nmos", dict(w="4u", l="2u", ng="2", m="3")), ("sky130A", "sky130_fd_pr__nfet_01v8", dict(W="4", L="2", nf="2", mult="3", ad="'x'")),
                                 ("gf180mcuD", "nfet_03v3", dict(W="4u", L="2u", nf="2", m="3", ad="'x'"))):
            with self.subTest(name):
                v = pdk.load(name).size(model, par)
                self.assertEqual({k: round(x * (1e6 if k in "wl" else 1), 6) for k, x in v.items()}, dict(w=4, l=2, ng=2, m=3))


class Comparison(unittest.TestCase):
    def same(self, b):
        return lvs.differences(AMP, b, "amp", KIT)

    def test_same(self):
        self.assertEqual(self.same(AMP), [])
        other = AMP.replace("XM1", "XMpos").replace(" t ", " common ").replace("net1", "zz")
        self.assertEqual(self.same("\n".join([other.splitlines()[0], other.splitlines()[1], *reversed(other.splitlines()[2:-1]), ".ends", ""])), [], "names and order do not count")
        self.assertEqual(self.same(swap(AMP, ("XM5 t ib vss vss sg13_lv_nmos w=4u l=2u ng=1 m=2", "XM5 vss ib t vss sg13_lv_nmos w=8u l=2u ng=2 m=1"))), [], "units in place of fingers, drain and source changed")
        self.assertEqual(self.same(swap(AMP, ("XR1 out net1", "XR1 net1 out"))), [], "the ends of a resistor may change places")

    def test_other_size(self):
        bad = self.same(swap(AMP, ("XM5 t ib vss vss sg13_lv_nmos w=4u", "XM5 t ib vss vss sg13_lv_nmos w=5u")))
        self.assertEqual(len(bad), 1)
        self.assertIn("xm5", bad[0])
        self.assertIn("w is 8e-06, reference 1e-05", bad[0])

    def test_other_connection(self):
        bad = self.same(swap(AMP, ("XM2 out inn t", "XM2 out inp t")))
        self.assertTrue(any("connected in another way" in b for b in bad), bad)

    def test_other_pins(self):
        self.assertTrue(any("pins differ" in b for b in self.same(swap(AMP, (" ib vdd vss", " ibias vdd vss"), ("XM5 t ib", "XM5 t ibias"), ("XM6 ib ib", "XM6 ibias ibias")))))

    def test_listed_difference(self):
        a, b = AMP, swap(AMP, ("XC1 net1 vss cap_cmim w=5u l=5u m=4", "XC1 net1 vss cap_cmim w=5u l=5u m=5"))
        self.assertEqual(len(lvs.differences(a, b, "amp", KIT)), 1)
        self.assertEqual(lvs.differences(a, b, "amp", KIT, [("xc1", "m", 4, 5)]), [])
        self.assertIn("listed deviation that is none", lvs.differences(a, a, "amp", KIT, [("xc1", "m", 4, 5)])[0])


class Buses(unittest.TestCase):
    """The DAC of examples/dac3 as xschem writes it, with arrays and blocks, and as a list of sixteen transistors with the bits written t<2>."""
    @classmethod
    def setUpClass(cls):
        cls.drawn, cls.hand = (open(os.path.join(ROOT, "examples", "dac3", f)) for f in ("netlists/dac3.spice", "reference/dac3.spice"))
        cls.drawn, cls.hand = [(f.read(), f.close())[0] for f in (cls.drawn, cls.hand)]

    def test_same(self):
        self.assertEqual(lvs.differences(self.drawn, self.hand, "dac3", KIT), [])
        self.assertEqual(netlist.ports(self.hand, "dac3")[:3], ["code[2]", "code[1]", "code[0]"])

    def test_one_bit(self):
        """One switch at another bit, two bits exchanged, one cell less: each is found."""
        for what, t in (("another bit", self.hand.replace("Xk4 iout off<2>", "Xk4 iout off<1>")), ("exchanged", self.hand.replace("code<2> VDD", "code<9> VDD").replace("code<0> VDD", "code<2> VDD").replace("code<9> VDD", "code<0> VDD")),
                        ("one less", "\n".join(ln for ln in self.hand.splitlines() if not ln.startswith(("Xs7", "Xk7"))))):
            self.assertNotEqual(t, self.hand, what)
            self.assertTrue(lvs.differences(self.drawn, t, "dac3", KIT), what)


class Fingerprints(unittest.TestCase):
    def test_cell(self):
        mark = lambda t: netlist.of_cell(t, "amp", KIT)  # noqa: E731
        first = mark(AMP)
        lines = AMP.splitlines()
        for what, t in (("names", AMP.replace("XM1", "XMpos").replace(" t ", " common ")), ("order", "\n".join([*lines[:2], *reversed(lines[2:-1]), ".ends", ""])),
                        ("units in place of fingers", AMP.replace("sg13_lv_nmos w=3u l=1u ng=1 m=2", "sg13_lv_nmos w=6u l=1u ng=2 m=1"))):
            self.assertEqual(mark(t), first, f"{what}: the fingerprint has to stay")
        for what, *pair in (("size", "w=2u", "w=2.1u"), ("length", "l=2u", "l=2.5u"), ("units", "w=4u l=2u ng=1 m=2", "w=4u l=2u ng=1 m=3"), ("width of a finger", "w=4u l=2u ng=1 m=2", "w=4u l=2u ng=2 m=2"),
                            ("connection", "XM2 out inn t", "XM2 out inp t"), ("model", "sg13_lv_nmos", "sg13_hv_nmos"), ("a device more", ".ends", "XC2 out vss cap_cmim w=5u l=5u m=1\n.ends"), ("order of the pins", "inp inn out", "inn inp out")):
            self.assertNotEqual(mark(swap(AMP, pair)), first, f"{what}: the fingerprint has to change")

    def test_blocks(self):
        """A part of the circuit in a block of its own is the same circuit, and so is a block of one unit that stands there m times."""
        mark = lambda t: netlist.of_cell(t, "amp", KIT)  # noqa: E731
        lines = AMP.splitlines()
        rest = [ln for ln in lines[2:-1] if not ln.startswith(("XM5", "XM6"))]
        block = "\n".join([lines[0], ".subckt mirror a b s", "XM5 b a s s sg13_lv_nmos w=4u l=2u ng=1 m=2", "XM6 a a s s sg13_lv_nmos w=4u l=2u ng=1 m=1", ".ends", lines[1], *rest, "x1 ib t vss mirror", ".ends", ""])
        self.assertEqual(mark(block), mark(AMP))
        many = "\n".join([lines[0], ".subckt unit a b s", "XM5 b a s s sg13_lv_nmos w=4u l=2u ng=1 m=1", ".ends", lines[1], *(ln for ln in lines[2:-1] if not ln.startswith("XM5")), "x1 ib t vss unit m=2", ".ends", ""])
        self.assertEqual(mark(many), mark(AMP))

    def test_bench(self):
        mark = lambda t: netlist.of_bench(t, KIT)  # noqa: E731
        first = mark(BENCH)
        for what, *pair in (("what is saved", "save all", "save v(out)"), ("a plot", "write bench.raw", "write bench.raw\nplot v(out)"), ("name of a source", "V2 inp 0", "Vin inp 0")):
            self.assertEqual(mark(swap(BENCH, pair)), first, f"{what}: the fingerprint has to stay")
        for what, *pair in (("source", "dc 0.6 ac 1", "dc 0.7 ac 1"), ("bias", "I1 vdd ib 10u", "I1 vdd ib 12u"), ("load", "C1 out 0 1p", "C1 out 0 2p"), ("parameter", ".param vdd=1.2", ".param vdd=1.1"), ("temperature", ".temp 27", ".temp 85"),
                            ("models", "mos_tt", "mos_ss"), ("analysis", "tran 1n 1u", "tran 1n 2u"), ("a device of the cell", "w=2u", "w=2.1u"), ("connection of the bench", "x1 inp out out", "x1 inp inp out"), ("what is measured", "meas tran top max v(out)", "meas tran top min v(out)"), ("a value that is printed", "print v(out)", "print v(inp)")):
            self.assertNotEqual(mark(swap(BENCH, pair)), first, f"{what}: the fingerprint has to change")

    def test_logic(self):
        """Models of ngspice's own (XSPICE) in a bench: their nodes in brackets are the nets of the circuit, their settings count, inside a block too."""
        mark = lambda t: netlist.of_bench(t, KIT)  # noqa: E731
        t = "* t\nV1 clk 0 1\nR1 clk other 1k\nC1 other 0 1p\na1 [clk] [d] adc\na2 d q inv\nx1 clk y box\n.model adc adc_bridge(in_low=0.6)\n.model inv d_inverter\n.subckt box a b\na1 a b buf\n.model buf d_buffer(rise_delay=1n)\n.ends\n"
        self.assertEqual([(m, n) for p, m, n, _ in netlist.flat(t, None, KIT) if p == "a1"], [("a adc ..", ["clk", "d"])])
        self.assertEqual(mark(t.replace("a1 [clk]", "a7 [clk]").replace(" d ", " data ").replace("[d]", "[data]")), mark(t))
        for pair in (("a1 [clk]", "a1 [other]"), ("in_low=0.6", "in_low=0.5"), ("rise_delay=1n", "rise_delay=2n"), ("a2 d q", "a2 ~d q")):
            self.assertNotEqual(mark(swap(t, pair)), mark(t), pair)

    def test_places(self):
        """A device that gets another name is found again; the two halves of a pair are told apart by what they drive."""
        a, b = netlist.places(AMP, "amp", KIT), netlist.places(AMP.replace("XM1", "XMpos"), "amp", KIT)
        self.assertEqual(a["xm1"], b["xmpos"])
        self.assertEqual(len(set(a.values())), len(a))


if __name__ == "__main__":
    unittest.main()
