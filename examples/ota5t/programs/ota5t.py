"""A differential amplifier with five transistors, its symbol and its bench: the example for the whole way from a program to a sheet with recorded results. One program serves three processes: the drawing is the same, the
sizes and voltages stand in SIZE."""
from xsch import Sheet, symbol, strokes as Y
from xsch.layers import S1, S2

DRAWN, STATE = "28 Dec 2026", "example"
# Sizes in um: (width of a unit, length, units). gm/ID from lookup tables of the process at typical conditions: pair 15, load 8 to 10, tail and bias 10. vcm: input voltage, a share of the supply
SIZE = {
    "ihp-sg13g2": dict(pair=(2.8, 1, 2), load=(2.2, 1, 2), tail=(3.6, 2, 2), bias=(3.6, 2, 1), vcm="vdd/2"),
    "sky130A": dict(pair=(3.3, 1, 2), load=(4.3, 1, 2), tail=(4, 2, 2), bias=(4, 2, 1), vcm="1.0"),
    "gf180mcuD": dict(pair=(7.3, 1, 2), load=(5.8, 1, 2), tail=(9.7, 2, 2), bias=(9.7, 2, 1), vcm="vdd/2"),
}


def par(z):
    return dict(w=z[0], l=z[1], m=z[2])


def cell():
    s = Sheet("ota5t", "cells")
    z = SIZE[s.kit.name]
    top, bot, node, tail = 100, 540, 250, 390                         # rails, drains of the pair, its common source
    m3 = s.dev("pmos", "M3", 320, 180, flip=1, **par(z["load"]))
    m4 = s.dev("pmos", "M4", 480, 180, **par(z["load"]))
    m1 = s.dev("nmos", "M1", 280, 330, body="VSS", **par(z["pair"]))
    m2 = s.dev("nmos", "M2", 520, 330, flip=1, body="VSS", **par(z["pair"]))
    m5 = s.dev("nmos", "M5", 380, 460, **par(z["tail"]))
    m6 = s.dev("nmos", "M6", 220, 460, flip=1, **par(z["bias"]))
    s.rail("VDD", top, 120, m3.S, m4.S)
    s.rail("VSS", bot, 120, m6.S, m5.S)
    s.wire(m3.G, m4.G)                                                # one gate line; the device that sets the current is joined with it at its drain
    s.wire((m3.D[0], node), (400, node), (400, m3.G[1]))
    s.wire(m3.D, m1.D)
    s.wire(m4.D, m2.D)
    s.wire((m4.D[0], node), (660, node))
    s.port("out", "out", 660, node)
    s.net("x", 312, node)
    s.port("in", "inp", 120, 330)
    s.wire((120, 330), m1.G)
    s.port("in", "inn", 660, 330, flip=1)
    s.wire((660, 330), m2.G)
    s.wire(m1.S, (m1.S[0], tail), (m2.S[0], tail), m2.S)
    s.wire((m5.D[0], tail), m5.D)
    s.net("tail", 312, tail)
    s.wire(m6.G, m5.G)
    s.port("io", "ib", 120, 405)
    s.wire((120, 405), (200, 405), m6.D)
    s.wire((200, 405), (280, 405), (280, m6.G[1]))
    # numbers from the recorded results: currents at the supply and at the ground, gm/ID beside the devices
    i3, i4 = s.op(m3, "id"), s.op(m4, "id")
    s.current((m3.S[0], top), i3, "a")
    s.current((m4.S[0], top), i4, "a")
    s.current((150, top), i3 and i3 + i4, "a")
    s.current((m5.S[0], bot), s.op(m5, "id"), "b")
    s.current((m6.S[0], bot), s.op(m6, "id"), "b")
    s.gmid(m1, m2, m3, m4, m5, m6)
    x, w = 780, 960
    e = s.results(x, 40, w)
    e = s.pvt(x, e + 16, w, "Every condition", ["gain_db", "gbw", "pm", "idd"])
    v = s.record and s.record["waves"]
    if v:
        f, g = v["nominal"]["frequency"], v["nominal"]["gain"]
        s.plot(x, e + 14, 470, 250, "Gain over the frequency", [dict(x=f, y=g, layer=S1, name="nominal", at=(20, max(g) + 4)), dict(x=v["gbw"]["frequency"], y=v["gbw"]["gain"], layer=S2, name="slowest condition", at=(2e4, 14))],
               "Hz", "dB", (10, 1e9), (-20, 40), [10 ** k for k in range(1, 10)], range(-20, 41, 10), limits=((0, "gain 1", "below"),), xlog=True, xfmt=power)
        c = s.record["checks"]["vos"]
        r = c["max"] * 1.2
        s.histogram(x + 490, e + 14, 470, 250, f"Offset of {c['runs']} random chips", s.record["chips"]["vos"], "mV", (-r, r), [-c["max"], -c["max"] / 2, 0, c["max"] / 2, c["max"]], limits=((-c["max"], "limit"), (c["max"], "limit")))
    n = lambda k, d=3: f"{s.record['checks'][k]['worst']:.{d}g}" if s.record else "?"  # noqa: E731
    s.notes(
        does="""Amplifies the difference between inp and inn and drives a capacitor of 1 pF.
M1 and M2 share the current of M5: what one gets more, the other gets less.
M3 and M4 turn the two currents into one: M4 copies the current of M1 to the output, so that both halves work into out.
M6 takes the bias current ib from outside and sets the gate line of M5.""",
        spec=f"""- Unity-gain frequency at least 15 MHz with 1 pF: gm of the pair is 2 pi x 15 MHz x 1 pF = 94 uS in the slowest condition; it is sized for 150 uS.
- Pair M1, M2 at gm/ID 15: much gm for its current, and still fast.
- Load M3, M4 at gm/ID {'10' if s.kit.name == 'sky130A' else '8'}: little noise and offset from it.
- Tail and bias M5, M6 at gm/ID 10 and L {z['tail'][1]} um: a current that hardly follows the voltage across it.
- Units of at most {s.p.unit:g} um, one finger, two side by side: they can be laid out around one centre.""",
        review=dict(
            first=[f"Smallest VDS - VDSsat of all transistors: {n('sat')} mV at {s.record['checks']['sat']['at']}: there the tail has the least room." if s.record else "no results yet"],
            assumed=["1 pF at the output includes the wires.", "ib comes from a bias block that is not drawn here; it is constant over all conditions."],
            open="none, this is an example"),
        layout=dict(
            matching="M1 with M2 and M3 with M4: same unit, same direction, common centre, dummies at both ends; M5 with M6 in one row",
            placement="pair in the middle, load above, tail below",
            wiring="the two drains alike in length and layer; out leaves on the side away from the inputs",
            supplies="guard ring to VSS around pair and tail; one n-well at VDD for M3 and M4",
            size="about 20 um x 20 um"))
    s.title("Differential amplifier with five transistors", STATE, DRAWN)
    return s


def power(v):
    """10, 100, 1k ... for the frequency axis."""
    k = len(f"{v:.0f}") - 1
    return f"{10 ** (k % 3)}{('', 'k', 'M', 'G')[k // 3]}"


def sym():
    pins = [("inp", -60, -20, "in"), ("inn", -60, 20, "in"), ("out", 60, 0, "out", "beside"), ("ib", -20, -60, "inout", "beside"), ("VDD", 0, -60, "inout", "beside"), ("VSS", 0, 60, "inout", "beside")]
    return symbol(pins, box=(-40, -40, 40, 40), frame=False, what="amplifier", names=(30, -52), picture=[Y.amplifier(0, 0, 80, 80), Y.line(-20, -40, -20, -30), Y.line(0, -40, 0, -20), Y.line(0, 40, 0, 20)])


def bench():
    s = Sheet("tb_ota5t", "tb")
    z = SIZE[s.kit.name]
    s.source("V1", 130, 130, "'vdd'")
    s.supply("VDD", (130, 130))
    x = s.dev("cells/ota5t.sym", "x1", 560, 260)
    s.source("V2", 330, 240, "dc 'vcm' ac 1")
    s.wire((330, 240), x.inp)
    s.net("inp", 380, 240)
    i = s.dev("i", "I1", 460, 130, flip=1, value="'ib'")
    s.supply("VDD", i.P)
    s.wire(i.M, (i.M[0], 180), (x.ib[0], 180), x.ib)
    s.supply("VDD", x.VDD)
    s.ground("0", x.VSS)
    s.wire(x.out, (720, 260))
    s.net("out", 660, 260)
    c = s.dev("c", "C2", 720, 300, value="'cl'")
    s.wire((720, 260), c.P)
    s.ground("0", c.M)
    l1 = s.dev("lh", "L1", 560, 380, value="1G")
    s.wire((640, 260), (640, 380), l1.M if l1.M[0] > l1.P[0] else l1.P)
    s.wire(x.inn, (460, x.inn[1]), (460, 380), l1.P if l1.M[0] > l1.P[0] else l1.M)
    c1 = s.dev("c", "C1", 460, 430, value="1")
    s.wire((460, 380), c1.P)
    s.ground("0", c1.M)
    s.code(30, 510, [
        ("MODELS", 0, s.kit.lines(("mos",))),
        ("BENCH", 330, f"""
.param vdd={s.kit.vdd:g}
.param vcm='{z['vcm']}' ib=10u cl=1p
.temp 27
.control
save all
op
let idd = -i(v1)
let vos = v(out) - v(inp)
print idd vos
ac dec 50 10 1g
let gain = vdb(out)
let phase = 180/pi*cph(out)
meas ac gain_db find gain at=10
meas ac gbw when gain=0
meas ac phu find phase when gain=0
let pm = 180 + phu
print pm
write tb_ota5t.raw gain phase
plot gain phase xlog
.endc""")])
    s.results(840, 40, 900)
    s.notes(
        does="""Measures the amplifier in one run: its working point, then its gain over the frequency.
L1 closes the loop for direct voltage, so the amplifier finds its working point as a follower. For every frequency above 10 Hz L1 is an open line and C1 holds inn still: the gain is that of the open loop.""",
        spec=f"""- Supply {s.kit.vdd:g} V, input at {z['vcm'].replace('vdd/2', 'half the supply')}{'' if 'vdd' in z['vcm'] else ' V'}, 10 uA into ib, 1 pF at out.
- L1 = 1 GH and C1 = 1 F: their corner lies far below 10 Hz.
- The offset is out - inp of the follower: it holds the finite gain too.""",
        review=dict(first="The input voltage is one value per supply; the range of the input is not measured here.", assumed="Ideal sources without impedance."),
        spec_title="Where the values come from")
    s.title("Bench: gain, unity-gain frequency, phase margin, offset", STATE, DRAWN)
    return s


SYMBOLS = {"cells/ota5t.sym": sym}
SHEETS = {"cells/ota5t": cell, "tb/tb_ota5t": bench}
REFERENCE = {"ota5t": "reference/ota5t.spice"}
