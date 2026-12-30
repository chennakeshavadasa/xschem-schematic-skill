"""The statements of references/long-runs.md and references/mixed-signal.md about ngspice, looked at again with the installed programs."""
import os
import re
import tempfile
import unittest

from common import KIT, needs
from xsch import tools


def icarus():
    """The folder of an Icarus Verilog that has its library libvvp (variable ICARUS, else the one on the PATH), or None."""
    p = os.environ.get("ICARUS") or (tools.find("iverilog") and os.path.dirname(os.path.dirname(os.path.realpath(tools.find("iverilog")))))
    return p if p and os.path.exists(os.path.join(p, "lib", "libvvp.so")) else None


def ng(t, kit=False, more=None, env=None):
    """Runs a deck in a folder of its own; (all text, {name: number})."""
    with tempfile.TemporaryDirectory(prefix="xsch_test_") as d:
        for f, x in {"t.cir": t, ".spiceinit": KIT.spiceinit() if kit else "* none\n", **(more or {})}.items():
            with open(os.path.join(d, f), "wb" if isinstance(x, bytes) else "w") as g:
                g.write(x)
            os.chmod(os.path.join(d, f), 0o755)
        e = {**os.environ, **(env or {})}
        if kit:
            e.update(PDK_ROOT=os.path.dirname(KIT.root()), PDK=KIT.folder)
        out = tools.run([tools.need("ngspice"), "-b", "t.cir"], 120, d, e)[1]
        return out, {k: float(v) for k, v in re.findall(r"^\s*(\S+)\s*=\s*([-+.\deE]+)\s*$", out, re.M)}


@needs("ngspice")
class Values(unittest.TestCase):
    def test_gmin(self):
        """The current of a junction at rest is that of gmin, not of the junction."""
        out, _ = ng("* t\nV1 a 0 1\nD1 0 a dd\n.model dd d(is=1e-19)\n.control\nop\nprint i(v1)\noption gmin=1e-15 abstol=1e-16\nop\nprint i(v1)\n.endc\n.end\n")
        a, b = (-float(x) for x in re.findall(r"i\(v1\) = (\S+)", out))
        self.assertAlmostEqual(a * 1e12, 1, delta=0.01)
        self.assertAlmostEqual(b * 1e15, 1, delta=0.01)

    def test_dc_of_a_pwl(self):
        out, _ = ng("* t\nV1 a 0 dc 0.7 pwl(0 0 1n 1)\nV2 b 0 pwl(0 0.2 1n 1)\nR1 a 0 1k\nR2 b 0 1k\n.control\nop\nprint v(a) v(b)\ntran 0.1n 2n\nlet a0 = v(a)[0]\nlet b0 = v(b)[0]\nprint a0 b0\n.endc\n.end\n")
        v = dict(re.findall(r"^(v\(\w\)|\w0) = (\S+)", out, re.M))
        self.assertEqual([float(v[k]) for k in ("v(a)", "v(b)", "a0", "b0")], [0.7, 0.2, 0, 0.2])

    def test_gnd_is_node_0(self):
        """A pin with the name gnd is node 0; what the cell above joins to it stays without current."""
        t = "* t\n.subckt cell a %s\nR1 a %s 1k\n.ends\nV1 a 0 1\nV2 low 0 0.5\nX1 a low cell\n.control\nop\nprint i(v1) i(v2)\n.endc\n.end\n"
        i = lambda n: [round(float(x) * 1e3, 6) for x in re.findall(r"i\(v\d\) = (\S+)", ng(t % (n, n))[0])]  # noqa: E731
        self.assertEqual(i("gnd"), [-1, 0])
        self.assertEqual(i("low_"), [-0.5, 0.5])

    def test_noise_plots(self):
        out, v = ng("* t\nV1 in 0 dc 0 ac 1\nR1 in out 1k\nC1 out 0 1n\n.control\nnoise v(out) V1 dec 10 1 1g\nprint onoise_total\nsetplot previous\nlet n = length(onoise_spectrum)\nprint n\nprint inoise_spectrum[0]\n.endc\n.end\n")
        self.assertAlmostEqual(v["onoise_total"] * 1e6, 2.03, delta=0.02)      # the root of kT/C
        self.assertEqual(v["n"], 91)
        self.assertIn("inoise_spectrum[0]", v)

    def test_inside_a_cell(self):
        out, v = ng("* t\n.subckt cell a b\nVk k 0 1\nVm a m 0\nR1 m k 1k\nE1 b 0 k 0 2\n.ends\nV1 a 0 2\nX1 a b cell\nR2 b 0 1k\n.control\nop\nprint i(v.x1.vm) e.x1.e1#branch v(x1.k)\nalter v.x1.vk dc = 1.5\nop\nprint v(b)\n.endc\n.end\n")
        self.assertEqual([round(v[k], 6) for k in ("i(v.x1.vm)", "e.x1.e1#branch", "v(x1.k)", "v(b)")], [0.001, -0.002, 1, 3])

    def test_latch_in_the_middle(self):
        """The operating point of two inverters in a ring is the balance of both."""
        _, v = ng("""* t
.lib cornerMOSlv.lib mos_tt
.temp 27
Vdd vdd 0 1.2
X1 a b vdd inv
X2 b a vdd inv
.subckt inv a y vdd
XM1 y a 0 0 sg13_lv_nmos w=1u l=0.13u ng=1 m=1 mm_ok=1
XM2 y a vdd vdd sg13_lv_pmos w=2u l=0.13u ng=1 m=1 mm_ok=1
.ends
.control
op
print v(a) v(b)
.endc
.end
""", True)
        self.assertAlmostEqual(v["v(a)"], v["v(b)"], delta=1e-3)
        self.assertTrue(0.3 < v["v(a)"] < 0.9, v)


@needs("ngspice")
@unittest.skipUnless(icarus(), "not installed: an Icarus Verilog with libvvp (variable ICARUS)")
class Verilog(unittest.TestCase):
    DECK = """* t
Vc clk 0 pulse(0 1.2 10n 0.1n 0.1n 5n 10n)
Vr rst_n 0 pwl(%s)
A1 [clk rst_n] [dc dr] adc
.model adc adc_bridge(in_low=0.6 in_high=0.6)
A2 [dc dr] [d1 d0] null dut
.model dut d_cosim simulation="ivlng" sim_args=["cnt"] delay=1p
A3 [d1 d0] [q1 q0] dac
.model dac dac_bridge(out_low=0 out_high=1.2)
R1 q1 0 1Meg
R0 q0 0 1Meg
.control
tran 0.1n 48n
meas tran one find v(q0) at=15n
meas tran two find v(q1) at=25n
.endc
.end
"""
    LOW, MOMENT = "0 0 3n 0 3.1n 1.2", "0 1.2 1n 1.2 1.1n 0 3n 0 3.1n 1.2"

    BODY = " always @(posedge clk or negedge rst_n) if (!rst_n) q <= 0; else q <= q + 1;\n"

    def count(self, reset, scale="`timescale 1ns/1ps\n", ports="output reg [1:0] q", body=BODY):
        with tempfile.TemporaryDirectory(prefix="xsch_test_") as d:
            with open(os.path.join(d, "cnt.v"), "w") as f:
                f.write(scale + f"module cnt(input clk, input rst_n, {ports});\n{body}endmodule\n")
            code, out = tools.run([os.path.join(icarus(), "bin", "iverilog"), "-g2012", "-o", "cnt", "-s", "cnt", "cnt.v"], 60, d, dict(os.environ))
            self.assertEqual(code, 0, out)
            with open(os.path.join(d, "cnt"), "rb") as f:
                b = f.read()
        out, v = ng(self.DECK % reset, more={"cnt": b}, env={"LD_LIBRARY_PATH": os.path.join(icarus(), "lib")})
        self.assertIn("Reducing trtol to 1", out)
        return v["one"], v["two"]

    def test_counts(self):
        self.assertEqual(self.count(self.MOMENT), (1.2, 1.2))

    def test_reset_without_an_edge(self):
        self.assertEqual(self.count(self.LOW), (0, 0))

    def test_high_from_the_start(self):
        """An output that is 1 at time 0 through a variable with a value in its declaration, and never changes, is not handed over in every set-up; with a delay it always is."""
        plain, delayed = self.count(self.MOMENT, ports="output [1:0] q", body=" reg r = 1;\n assign q[0] = r;\n assign #1 q[1] = r;\n")
        self.assertEqual(delayed, 1.2)
        self.assertIn(plain, (0, 1.2))

    def test_edge_behind_an_output(self):
        """ngspice 47 as released loses every edge that is handed over right behind an output of the logic; with ngspice_cosim_edge.patch none is lost."""
        import cosim_edge
        self.assertEqual(cosim_edge.seen(-0.2, ic=icarus()), 100)
        self.assertIn(cosim_edge.seen(0.1, ic=icarus()), (0, 100))
        if cosim_edge.seen(0.1, ic=icarus()) == 100:                       # the repaired version: nothing else may be lost either
            self.assertEqual(cosim_edge.seen(0.0, ic=icarus()), 100)
            made, lost, late = cosim_edge.seen_random(1, ic=icarus())
            self.assertEqual((made, lost), (1500, []))
            self.assertLess(late, 60)

    def test_without_timescale(self):
        self.assertEqual(self.count(self.MOMENT, ""), (0, 0))


if __name__ == "__main__":
    unittest.main()
