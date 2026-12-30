"""A differential amplifier with five transistors, its symbol and its bench: the example for the whole way from a program to a sheet with recorded results."""
from xsch import Sheet, plots as PL, symbol, strokes as Y
from xsch.layers import S1, S2

DRAWN, STATE = "28 Dec 2026", "example"
# Sizes in um: (width of a unit, length, units). They follow from gm/ID, which the sheet shows beside every transistor. vcm: input voltage. For another process: another line, sized with its own models
SIZE = {
    "ihp-sg13g2": dict(pair=(7, 2.5, 2), load=(4.4, 1, 2), tail=(7, 2, 2), bias=(7, 2, 1), vcm="0.55*vdd"),
}


def par(z):
    return dict(w=z[0], l=z[1], m=z[2])


def cell():
    s = Sheet("ota5t", "cells")
    z = SIZE[s.kit.name]
    top, bot, node, tail = 100, 550, 250, 400                         # rails, drains of the pair, its common source
    m3 = s.dev("pmos", "M3", 320, 180, flip=1, **par(z["load"]))
    m4 = s.dev("pmos", "M4", 480, 180, **par(z["load"]))
    m1 = s.dev("nmos", "M1", 280, 330, body="VSS", **par(z["pair"]))
    m2 = s.dev("nmos", "M2", 520, 330, flip=1, body="VSS", **par(z["pair"]))
    m5 = s.dev("nmos", "M5", 380, 470, **par(z["tail"]))
    m6 = s.dev("nmos", "M6", 220, 470, flip=1, **par(z["bias"]))
    s.rail("VDD", top, 120, m3.S, m4.S)
    s.rail("VSS", bot, 120, m6.S, m5.S)
    s.wire(m3.G, m4.G)                                                # one gate line; the device that sets the current is joined with it at its drain
    s.wire((m3.D[0], node), (400, node), (400, m3.G[1]))
    s.wire(m3.D, m1.D)
    s.wire(m4.D, m2.D)
    s.wire((m4.D[0], node), (660, node))
    s.port("out", "out", 660, node)
    s.net("x", 310, node)
    s.port("in", "inp", 120, 330)
    s.wire((120, 330), m1.G)
    s.port("in", "inn", 660, 330, flip=1)
    s.wire((660, 330), m2.G)
    s.wire(m1.S, (m1.S[0], tail), (m2.S[0], tail), m2.S)
    s.wire((m5.D[0], tail), m5.D)
    s.net("tail", 310, tail)
    s.wire(m6.G, m5.G)
    s.port("io", "ib", 120, 410)
    s.wire((120, 410), (200, 410), m6.D)
    s.wire((200, 410), (280, 410), (280, m6.G[1]))
    # numbers from the recorded results: currents at the supply and at the ground, gm/ID beside the devices
    i3, i4 = s.op(m3, "id"), s.op(m4, "id")
    s.current((m3.S[0], top), i3, "a")
    s.current((m4.S[0], top), i4, "a")
    s.current((150, top), i3 and i3 + i4, "a")
    s.current((m5.S[0], bot), s.op(m5, "id"), "b")
    s.current((m6.S[0], bot), s.op(m6, "id"), "b")
    s.gmid(m1, m2, m3, m4, m5, m6)
    s.match("input pair", "M1 M2")
    s.match("load 1:1", "M3 M4")
    s.match("mirror 1:2", "M6 M5")
    x, w = 780, 960
    e = s.results(x, 40, w)
    e = s.pvt(x, e + 16, w, "Every condition", ["gain_db", "gbw", "pm", "idd"])
    r = s.record
    if r:
        f, slow = r["waves"]["nominal"], r["waves"]["gbw"]
        two = lambda k, a, b: [dict(x=f["frequency"], y=f[k], layer=S1, name="nominal", at=a), dict(x=slow["frequency"], y=slow[k], layer=S2, name="slowest condition", at=b)]  # noqa: E731
        ax = dict(xlab="Hz", xr=(10, 1e9), xlog=True, xfmt=power)
        s.plot(30, 600, 700, e + 264 - 600, "Gain over the frequency", two("gain", (20, max(f["gain"]) + 5), (20, max(f["gain"]) - 8)), ylab="dB", yr=(-20, 40), xt=[10 ** k for k in range(1, 10)], yt=range(-20, 41, 10),
               limits=((0, "gain 1", "below"),), notes=[PL.passes("nominal", 0, same=r["checks"]["gbw"]["nominal"] * 1e6), PL.passes("slowest condition", 0, same=r["checks"]["gbw"]["worst"] * 1e6)], **ax)
        s.plot(x, e + 14, 470, 250, "Phase over the frequency", two("phase", (20, -40), (20, -65)), ylab="degrees", yr=(-180, 0), xt=[10 ** k for k in range(1, 10, 2)], yt=range(-180, 1, 45), notes=[PL.value("nominal", r["checks"]["gbw"]["nominal"] * 1e6, "{} at gain 1")], **ax)
        c = r["checks"]["vos"]
        q = c["max"] * 1.2
        s.histogram(x + 490, e + 14, 470, 250, f"Offset of {c['runs']} random chips", r["chips"]["vos"], "mV", (-q, q), [-c["max"], -c["max"] / 2, 0, c["max"] / 2, c["max"]], limits=((-c["max"], "limit"), (c["max"], "limit")))
    first = "no results yet"
    if r:
        k = min(r["dev"], key=lambda d: r["dev"][d]["room"])
        first = f"The transistor with the least VDS - VDSsat is {k[1:].upper()}: {r['dev'][k]['room'] * 1e3:.0f} mV at {r['dev'][k]['room_at']}."
    area = sum(n * z[k][0] * z[k][1] * z[k][2] for k, n in dict(pair=2, load=2, tail=1, bias=1).items())
    s.notes(
        does="""Amplifies the difference between inp and inn and drives a capacitor of 1 pF.
M1 and M2 share the current of M5: what one gets more, the other gets less.
M3 and M4 turn the two currents into one: M4 copies the current of M1 to the output, so that both halves work into out.
M6 takes the bias current ib from outside and sets the gate line of M5.""",
        spec=f"""- Unity-gain frequency at least 15 MHz with 1 pF: the pair needs gm = 2 pi x 15 MHz x 1 pF = 94 uS in the slowest condition{f'; it has {s.op(m1, "gm") * 1e6:.0f} uS in the nominal one' if r else ''}.
- Pair at gm/ID 15 and L {z['pair'][1]:g} um: much gm for its current; its length gives the gain.
- Load, tail and bias at gm/ID 11 to 13: they stay saturated at the lowest supply.
- Tail and bias with L {z['tail'][1]:g} um: a current that hardly follows the voltage across it.
- Units of at most {s.p.finger:g} um, one finger, two side by side: they can be laid out around one centre.""",
        review=dict(
            first=first,
            assumed=["1 pF at the output includes the wires.", "ib comes from a bias block that is not drawn here; it is constant over all conditions."],
            open="the range of the input voltage is not measured"),
        layout=dict(
            needs=(f"a small offset: M1 with M2 and M3 with M4 decide it, {r['checks']['vos']['sigma']:.1f} mV for one standard deviation from their areas alone; whatever makes their surroundings unequal comes on top. " if r else "a small offset, set by M1 with M2 and M3 with M4. ")
            + "Speed is no trouble: 10 fF of wire at out cost 1 % of the unity-gain frequency",
            matching="M1 with M2 (A B B A, two units each) and M3 with M4 (A B B A): same unit, same direction of current, a dummy finger at each end tied off to its source; M5 with M6 in one row, M6 in the middle of the two units of M5",
            placement="one column on a centre line: load on top, pair, tail at the bottom; inputs from the left and from the right, out on the side away from both",
            wiring="x and out alike in length, layer and neighbours between pair and load; tail wide and short, so that both halves see the same source",
            currents=f"{s.kit.vdd:g} V and at most {r['checks']['idd']['max']:g} uA in all: the narrowest metal and one via carry it" if r else "none",
            supplies="guard ring to VSS round pair and tail; one n-well at VDD for M3 and M4, its edge as far from both, at least 3 um as an estimate",
            size=f"{area:.0f} um2 of gates; with dummies and rings about four times that, an estimate",
            done="the extracted netlist passes this bench at every condition, and the wires at x and out differ by less than 5 fF"))
    s.title("Differential amplifier with five transistors", STATE, DRAWN)
    return s


def power(v):
    """10, 100, 1k ... for the frequency axis."""
    k = len(f"{v:.0f}") - 1
    return f"{10 ** (k % 3)}{('', 'k', 'M', 'G')[k // 3]}"


def sym():
    pins = [("inp", -70, -30, "in"), ("inn", -70, 30, "in"), ("out", 70, 0, "out", "beside"), ("ib", -30, -70, "inout", "beside"), ("VDD", 0, -70, "inout", "beside"), ("VSS", 0, 70, "inout", "beside")]
    return symbol(pins, box=(-50, -50, 50, 50), frame=False, what="amplifier", names=(40, -56), picture=[Y.amplifier(0, 0, 100, 120), Y.line(-30, -50, -30, -48), Y.line(0, -50, 0, -30), Y.line(0, 50, 0, 30)])


def bench():
    s = Sheet("tb_ota5t", "tb")
    z = SIZE[s.kit.name]
    s.source("V1", 130, 190, "'vdd'")
    s.supply("VDD", (130, 190))
    x = s.dev("cells/ota5t.sym", "x1", 540, 290)
    s.source("V2", 300, 260, "dc 'vcm' ac 1")
    s.wire((300, 260), x.inp)
    s.net("inp", 360, 260)
    i = s.dev("i", "I1", 430, 120, flip=1, value="'ib'")
    s.supply("VDD", i.P)
    s.wire(i.M, (i.M[0], 180), (x.ib[0], 180), x.ib)
    s.supply("VDD", x.VDD)
    s.ground("0", x.VSS)
    s.wire(x.out, (720, 290))
    s.net("out", 660, 290)
    c = s.dev("c", "C2", 720, 330, value="'cl'")
    s.wire((720, 290), c.P)
    s.ground("0", c.M)
    l1 = s.dev("lh", "L1", 540, 440, value="1G")
    left, right = sorted((l1.P, l1.M))
    s.wire((640, 290), (640, 440), right)
    s.wire(x.inn, (430, x.inn[1]), (430, 440), left)
    c1 = s.dev("c", "C1", 430, 500, value="1")
    s.wire((430, 440), c1.P)
    s.ground("0", c1.M)
    e = s.results(840, 40, 900)
    s.code(840, e + 30, [
        ("MODELS", 0, s.kit.lines(("mos",))),
        ("BENCH", 240, f""".param vdd={s.kit.vdd:g}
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
    if s.record:
        f = s.record["waves"]["nominal"]
        s.plot(1370, e + 40, 370, 340, "What Simulate shows: gain, nominal condition", [dict(x=f["frequency"], y=f["gain"], layer=S1)], "Hz", "dB", (10, 1e9), (-20, 40), [10 ** k for k in range(1, 10, 2)], range(-20, 41, 10), xlog=True, xfmt=power, notes=[PL.passes("dB", 0, "{x}: gain 1")])
    s.notes(
        does="""Measures the amplifier in one run: its working point, then its gain over the frequency.
L1 closes the loop for direct voltage, so the amplifier finds its working point as a follower. For every frequency above 10 Hz L1 is an open line and C1 holds inn still: the gain is that of the open loop.""",
        spec=f"""- Supply {s.kit.vdd:g} V, input at {z['vcm'].replace('*', ' x ')}, 10 uA into ib, 1 pF at out.
- L1 = 1 GH and C1 = 1 F: their corner lies far below 10 Hz.
- The offset is out - inp of the follower: it holds the finite gain too.""",
        review=dict(first="The input voltage is one value for each supply; the range of the input is not measured here.", assumed="Ideal sources without impedance."),
        spec_title="Where the values come from")
    s.title("Bench: gain, unity-gain frequency, phase margin, offset", STATE, DRAWN)
    return s


SYMBOLS = {"cells/ota5t.sym": sym}
SHEETS = {"cells/ota5t": cell, "tb/tb_ota5t": bench}
REFERENCE = {"ota5t": "reference/ota5t.spice"}
