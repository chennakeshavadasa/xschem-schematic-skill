"""Does Verilog beside ngspice see every edge of the circuit? Edges are put on purpose right behind an output of the logic, where the code model d_cosim of ngspice 47 loses them.

  python3 cosim_edge.py [--delay 1p]        needs ngspice and an Icarus Verilog with libvvp (variable ICARUS, else the one on the PATH); some seconds; exit code 1 when an edge is lost, 2 when the test could not run

How an edge gets lost. A step of the circuit from T1 to T2 holds an edge of the circuit and, just before it, an output of the logic. d_cosim cuts the step back to a third of its `delay` behind the output and forgets all
edges that waited. Those behind the cut are reported again when the step is repeated. One between the output and the cut counts as done for ngspice; nobody reports it a second time. There is no message.
An edge at the very instant of the output is a case of its own: a repair that only keeps the waiting edges still loses it, because it is then thrown away as an event of the past. So the test has a second part that is not made for
a cause that is known: 1500 edges on three nets at random times, many within 2 ps of each other, while the logic changes its outputs within half a picosecond of an edge, at once behind one and at random times.
The repair is ngspice_cosim_edge.patch beside this file (for the source of ngspice 47):  patch -p1 -d ngspice-47 < ngspice_cosim_edge.patch, then build and install as before; only digital.cm changes."""
import argparse
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile

VERILOG = """`timescale 1ns/100fs
module cnt (input a, output q);
  reg r = 0; assign q = r; integer n = 0;
  always #1.0 r = ~r;
  always @(posedge a) begin n = n + 1; $display("saw %0d", n); end
endmodule
"""
DECK = """* edges right behind an output of the logic
Va a 0 pulse(0 1 {a:.7f}n 0.6n 0.6n 0.3n 2n)
Vb b 0 pulse(0 1 {b:.7f}n 0.2n 0.2n 0.5n 2n)
Rb b 0 1k
A1 [a] [ia] adc
.model adc adc_bridge(in_low=0.5 in_high=0.5 rise_delay={d}p fall_delay={d}p)
A2 [ia] [oq] null dut
.model dut d_cosim simulation="ivlng" sim_args=["cnt"] delay={d}p
A3 [oq] [q] dac
.model dac dac_bridge(out_low=0 out_high=1)
R1 q 0 100k
.control
tran 20p 200n 0 50p
.endc
.end
"""

RANDOM = """`timescale 1ns/100fs
module rnd (input [2:0] a, output [2:0] q);
  reg [2:0] r = 0; assign q = r;
  initial begin TOGGLES end
  always @(posedge a[0]) r[1] = ~r[1];
  always @(negedge a[1]) #0.0213 r[2] = ~r[2];
  genvar g; generate for (g = 0; g < 3; g = g + 1) begin : n always @(a[g]) $display("net %0d %b at %0d", g, a[g], $rtoi($realtime * 10000)); end endgenerate
endmodule
"""


def icarus():
    p = os.environ.get("ICARUS") or (shutil.which("iverilog") and os.path.dirname(os.path.dirname(os.path.realpath(shutil.which("iverilog")))))
    return p if p and os.path.exists(os.path.join(p, "lib", "libvvp.so")) else None


def seen(behind, delay=1.0, ng="ngspice", ic=None):
    """How many of 100 edges the logic sees when each is handed over `behind` ps after an output of the logic; delay: of the bridge and of d_cosim, in ps."""
    ic = ic or icarus()
    with tempfile.TemporaryDirectory(prefix="edge_") as w:
        with open(os.path.join(w, "cnt.v"), "w") as f:
            f.write(VERILOG)
        subprocess.run([os.path.join(ic, "bin", "iverilog"), "-g2012", "-o", "cnt", "-s", "cnt", "cnt.v"], cwd=w, check=True)
        t = 1.0 + (behind - delay) * 1e-3                                   # ns: the moment at which the circuit's step has to end, so that the bridge hands the edge over at that place
        with open(os.path.join(w, "t.cir"), "w") as f:
            f.write(DECK.format(a=t - 0.3002, b=t, d=delay))
        env = dict(os.environ, LD_LIBRARY_PATH=os.path.join(ic, "lib") + ":" + os.environ.get("LD_LIBRARY_PATH", ""))
        r = subprocess.run([ng, "-b", "t.cir"], cwd=w, env=env, capture_output=True, text=True, timeout=120)
        n = [int(x) for x in re.findall(r"saw (\d+)", r.stdout + r.stderr)]
        if "cnt" not in r.stdout + r.stderr and not n and r.returncode:
            raise RuntimeError((r.stdout + r.stderr)[-600:])
        return max(n) if n else 0


def random_deck(seed, n=500):
    """-> (netlist, logic). Two nets behind 1 kOhm and 25 fF, so that no edge falls on a corner of a source; the third straight from its source, which hands an edge over at a known time: the logic's own output changes there, too."""
    rnd, edges = random.Random(seed), [[], [], []]
    for k in range(3):
        t = 1.0
        while len(edges[k]) < n:
            t += 0.25 + rnd.expovariate(1 / 0.35)
            if k and rnd.random() < 0.6:                                   # close to an edge of the first net
                e = min(edges[0], key=lambda x: abs(x - t)) + rnd.uniform(-0.002, 0.002)
                t = e if e > (edges[k][-1] if edges[k] else 0) + 0.25 else t
            edges[k].append(round(t, 4))
    end = max(e[-1] for e in edges) + 1
    q = sorted({round((x + 0.011) * 1e4) + rnd.randint(-3, 6) for x in edges[2] if rnd.random() < 0.7} | {rnd.randint(5000, int(end * 1e4) - 5000) for _ in range(n)})
    logic = RANDOM.replace("TOGGLES", " ".join(f"#{(b - a) * 1e-4:.4f} r[0] = ~r[0];" for a, b in zip([0] + q, q)))
    deck = "* random edges\n"
    for k in range(3):
        points = [f"{x - 0.01:.6f}n {i % 2} {x + 0.01:.6f}n {(i + 1) % 2}" for i, x in enumerate(edges[k])]
        deck += f"V{k} s{k} 0 pwl(0 0\n" + "".join(f"+ {' '.join(points[i:i + 20])}\n" for i in range(0, n, 20)) + f"+ )\nR{k} s{k} a{k} {1 if k == 2 else 1000}\nC{k} a{k} 0 25f\nCK{k} q{k} a{k} 0.5f\n"
    return deck + f"""A1 [a0 a1 a2] [i0 i1 i2] adc
.model adc adc_bridge(in_low=0.5 in_high=0.5 rise_delay=1p fall_delay=1p)
A2 [i2 i1 i0] [o2 o1 o0] null dut
.model dut d_cosim simulation="ivlng" sim_args=["rnd"] delay=1p
A3 [o0 o1 o2] [q0 q1 q2] dac
.model dac dac_bridge(out_low=0 out_high=1 t_rise=0.03n t_fall=0.03n)
.control
set wr_singlescale
tran 20p {end:g}n 0 50p
wrdata t.txt v(a0) v(a1) v(a2)
.endc
.end
""", logic


def seen_random(seed=0, ng="ngspice", ic=None):
    """-> (edges in the circuit's waves, a text for each net whose edges the logic did not all see in their turn, the largest delay in ps)."""
    ic = ic or icarus()
    with tempfile.TemporaryDirectory(prefix="edge_") as w:
        for name, text in zip(("t.cir", "rnd.v"), random_deck(seed)):
            with open(os.path.join(w, name), "w") as f:
                f.write(text)
        subprocess.run([os.path.join(ic, "bin", "iverilog"), "-g2012", "-o", "rnd", "-s", "rnd", "rnd.v"], cwd=w, check=True)
        env = dict(os.environ, LD_LIBRARY_PATH=os.path.join(ic, "lib") + ":" + os.environ.get("LD_LIBRARY_PATH", ""))
        r = subprocess.run([ng, "-b", "t.cir"], cwd=w, env=env, capture_output=True, text=True, timeout=300)
        told = [(int(k), int(v), int(t) * 0.1) for k, v, t in re.findall(r"net (\d) ([01]) at (\d+)", r.stdout + r.stderr)]
        with open(os.path.join(w, "t.txt")) as f:
            rows = [[float(x) for x in y.split()] for y in f]
    made, lost, late = 0, [], 0.0
    for k in range(3):
        real = [(int(b[1 + k] >= 0.5), 1e12 * (a[0] + (0.5 - a[1 + k]) / (b[1 + k] - a[1 + k]) * (b[0] - a[0]))) for a, b in zip(rows, rows[1:]) if (a[1 + k] >= 0.5) != (b[1 + k] >= 0.5)]
        got = [(v, t) for n, v, t in told if n == k]
        got = got[1:] if got and got[0][1] == 0 else got                   # the first value at time zero is no edge
        made += len(real)
        if [v for v, _ in real] != [v for v, _ in got]:
            lost.append(f"net {k}: {len(got)} of {len(real)}")
        else:
            late = max([late] + [abs(b - a) for (_, a), (_, b) in zip(real, got)])
    return made, lost, late


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--delay", type=float, default=1.0, help="delay of the bridge and of d_cosim, ps")
    a = p.parse_args()
    ng, ic = shutil.which("ngspice"), icarus()
    if not ng or not ic:
        print("not tested: " + ("ngspice is not on the PATH" if not ng else "no Icarus Verilog with libvvp (variable ICARUS)"))
        sys.exit(2)                                                      # a test that ran nothing has not passed
    far = seen(-0.2 * a.delay, a.delay, ng, ic)
    if far != 100:
        print(f"not tested: also far from an output only {far} of 100 edges were seen; the set-up itself does not work")
        sys.exit(2)
    lost = {b: n for b in (0.0, 0.01, 0.1, 0.2, 0.3) for n in [seen(b * a.delay, a.delay, ng, ic)] if n != 100}
    if lost:
        print("edges are lost: " + ", ".join(f"{100 - n} of 100 at {b * a.delay:g} ps behind an output of the logic" for b, n in lost.items()))
        print("repair: ngspice_cosim_edge.patch beside this file")
        sys.exit(1)
    for seed in range(3):
        made, wrong, late = seen_random(seed, ng, ic)
        if wrong or made < 1400 or late > 60:                             # 50 ps: one step of the circuit
            print(f"random edges, set {seed}: {made} made, seen " + (", ".join(wrong) or f"up to {late:.0f} ps late"))
            sys.exit(1)
    print(f"no edge is lost, also with random edges (3 sets of {made}, at most {late:.0f} ps late)")


if __name__ == "__main__":
    main()
