"""Does Verilog beside ngspice see every edge of the circuit? Edges are put on purpose right behind an output of the logic, where the code model d_cosim of ngspice 47 loses them.

  python3 cosim_edge.py [--delay 1p]        needs ngspice and an Icarus Verilog with libvvp (variable ICARUS, else the one on the PATH); some seconds; exit code 1 when an edge is lost, 2 when the test could not run

How an edge gets lost. A step of the circuit from T1 to T2 holds an edge of the circuit and, just before it, an output of the logic. d_cosim cuts the step back to a third of its `delay` behind the output and forgets all
edges that waited. Those behind the cut are reported again when the step is repeated. One between the output and the cut counts as done for ngspice; nobody reports it a second time. There is no message.
The repair is ngspice_cosim_edge.patch beside this file (for the source of ngspice 47):  patch -p1 -d ngspice-47 < ngspice_cosim_edge.patch, then build and install as before; only digital.cm changes."""
import argparse
import os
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
    lost = {b: n for b in (0.01, 0.1, 0.2, 0.3) for n in [seen(b * a.delay, a.delay, ng, ic)] if n != 100}
    if lost:
        print("edges are lost: " + ", ".join(f"{100 - n} of 100 at {b * a.delay:g} ps behind an output of the logic" for b, n in lost.items()))
        print("repair: ngspice_cosim_edge.patch beside this file")
        sys.exit(1)
    print("no edge is lost")


if __name__ == "__main__":
    main()
