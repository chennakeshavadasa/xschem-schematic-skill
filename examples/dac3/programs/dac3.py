"""A current DAC of three bits, made of eight equal cells: the example for arrays, buses and blocks inside a block. Four sheets: the cell, the DAC, and a bench for each."""
from xsch import Sheet, names, symbol, strokes as Y
from xsch.layers import S1, S2, S3, S4

DRAWN, STATE = "29 Dec 2026", "example"
# Sizes in um: (width, length). For another process: another line, sized with its own models
SIZE = {
    "ihp-sg13g2": dict(source=(4.4, 1), switch=(2, 0.13)),
}


# ---- the cell -----------------------------------------------------------------------------------------------------------------------------------
def unit():
    s = Sheet("unit", "cells")
    z = SIZE[s.kit.name]
    top = 100
    m1 = s.dev("pmos", "M1", 300, 190, w=z["source"][0], l=z["source"][1])
    m2 = s.dev("pmos", "M2", 300, 320, body="VDD", w=z["switch"][0], l=z["switch"][1])
    s.rail("VDD", top, 240, m1.S)
    s.port("in", "vb", 120, 190)
    s.wire((120, 190), m1.G)
    s.port("in", "on_n", 120, 320)
    s.wire((120, 320), m2.G)
    s.wire(m1.D, m2.S)
    s.wire(m2.D, (m2.D[0], 410), (480, 410))
    s.port("io", "iout", 480, 410, flip=0)
    s.current((m1.S[0], top), s.op(m1, "id"), "a")
    s.gmid(m1, m2)
    x, w = 580, 940
    e = s.results(x, 40, w)
    e = s.pvt(x, e + 16, w, "Every condition", ["i1", "sat"])
    e = s.pvt(x, e + 16, w, "Every condition, continued", ["vmax", "ioff"])
    r = s.record
    if r:
        f = r["waves"]["nominal"]
        s.plot(20, 470, 530, e - 470, "Current over the output voltage, nominal condition", [dict(x=f["v(v-sweep)"], y=f["iu"], layer=S1)], "V", "uA", (0, 1.1), (0, 12), [k / 10 for k in range(0, 12, 2)], range(0, 13, 2))
    s.notes(
        does="""One of the eight equal cells of the DAC: a current source with a switch.
M1 copies the current that the gate line vb carries. M2 lets it out to iout while on_n is low, and holds it back while on_n is high.
A closed M2 has its gate at ground and works as a cascode: the voltage across M1 hardly follows the one at iout.""",
        spec=f"""- 10 uA for every cell, the same as the bias current.
- M1 at gm/ID near 8 and L {z['source'][1]:g} um: a current source shall have a large overdrive, so that a difference in the threshold of two cells changes the current little.
- M2 as short as the kit allows: a small switch loads iout little{f"; closed it leaves {s.op(m1, 'vds') * 1e3:.0f} mV across M1" if r else ''}.""",
        review=dict(first="Above the largest output voltage in the table M1 and M2 leave saturation, and the current falls.",
                    assumed="The gate line comes from an equal cell that carries the bias current through its own closed switch."),
        layout=dict(needs="that all eight copies are alike: draw it once and place it eight times, never flipped or turned", matching="none on this sheet: M1 of all eight cells match, see the sheet of the DAC", placement="M1 above M2 in one n-well at VDD; the cells stand side by side in one row, vb runs through all of them",
                    wiring="iout short and narrow: its capacitance adds up eight times; the node between M1 and M2 stays inside the cell", currents="10 uA in every line: the narrowest metal carries it", supplies="n-well at VDD, shared by the row", done="the extracted cell passes this bench"))
    s.title("Unit cell of the DAC: current source and switch", STATE, DRAWN)
    return s


def unit_sym():
    pins = [("vb", -70, -20, "in", "line"), ("on_n", -70, 20, "in", "line"), ("iout", 0, 70, "inout", "beside"), ("VDD", 0, -70, "inout", "beside")]
    return symbol(pins, box=(-50, -50, 50, 50), what="current source with a switch", names=(56, -20),
                  picture=[Y.mos(-12, -20, p=True, k=0.6), Y.mos(-12, 20, p=True, k=0.6, arrow=False), Y.line(-50, -20, -24, -20), Y.line(-50, 20, -24, 20), Y.line(0, -50, 0, -38), Y.line(0, -2, 0, 2), Y.line(0, 38, 0, 50)])


# ---- the DAC ------------------------------------------------------------------------------------------------------------------------------------
def dac():
    s = Sheet("dac3", "cells")
    top, line, out, bus = 100, 160, 370, 460                          # supply, gate line, output, the bits
    place = dict(X0=280, X3=500, X2=720, X1=940)
    cell = {n: s.dev("cells/unit.sym", dict(X3="X3[3:0]", X2="X2[1:0]").get(n, n), x, 260) for n, x in place.items()}
    s.rail("VDD", top, 120, *(c.VDD for c in cell.values()))
    # the gate line: every cell hangs on it, and the first one, which carries the bias current, sets it
    s.wire((210 - 20, line), (870 - 20, line))
    for c in cell.values():
        s.wire((c.vb[0] - 20, line), (c.vb[0] - 20, c.vb[1]), c.vb)
    b = cell["X0"]
    s.port("io", "ib", 120, out)
    s.wire((120, out), (190, out), (280, out), b.iout)
    s.wire((190, out), (190, 240))
    s.wire(b.on_n, (210, 320))
    s.ground("VSS", (210, 320))
    # the three groups on one output
    s.wire(cell["X3"].iout, (500, out), (720, out), (940, out), (1080, out))
    for n in ("X2", "X1"):
        s.wire(cell[n].iout, (place[n], out))
    s.port("io", "iout", 1080, out, flip=0)
    # the bits: a row of three inverters, and one tap for each group
    inv = s.gate("inv", "X5[2:0]", 250, bus, "VDD", "VSS", size=2)
    s.port("in", "code[2:0]", 120, bus)
    s.wire((120, bus), inv.A, bus=True)
    s.port("io", "VSS", 120, 540)
    s.wire((120, 540), (210, 540))
    s.ground("VSS", (210, 540))
    s.wire(inv.Y, (840, bus), bus=True)
    s.net("n[2:0]", 330, bus)
    for bit, n in ((2, "X3"), (1, "X2"), (0, "X1")):
        t = s.tap(bit, cell[n].on_n[0] - 30, bus)
        s.wire(t.tap, (t.tap[0], cell[n].on_n[1]), cell[n].on_n)
    s.match("eight equal cells", "X0 X1 X2* X3*")
    r = s.record
    amps = {n: r and sum(r["dev"][f"{m.lower()}.xm1"]["id"] for m in names(c.name_)) for n, c in cell.items()}      # names("X2[1:0]") gives X2[1] and X2[0]
    for n, c in cell.items():
        s.current((c.VDD[0], top), amps[n], "a")
    s.current((160, top), r and sum(amps.values()), "a")
    x, w = 1240, 940
    e = s.results(x, 40, w)
    e = s.pvt(x, e + 16, w, "Every condition", ["ifs", "dnl", "sat"])
    if r:
        f = r["waves"]["nominal"]
        n = [t * 1e9 for t in f["time"]]
        s.stack(20, 600, 1190, e + 270 - 600, "All eight codes, nominal condition", n, [*((f"code[{k}]", f[f"v(code[{k}])"], 1.2, S3) for k in (2, 1, 0)), ("iout", f["v(iout)"], 0.4, S1)], (0, 400), marks=[(50 * k, f"{50 * k} ns") for k in range(0, 9, 2)])
        c = r["checks"]["dnl4"]
        s.histogram(x, e + 14, w, 256, f"Step from code 3 to 4 of {c['runs']} random chips", r["chips"]["dnl4"], "% above the average step", (-12, 12), range(-10, 11, 5), bins=24)
    s.notes(
        does="""Turns a number of three bits into a current: 10 uA out of iout for every step.
Eight equal cells carry the bias current. X0 sets the gate line: it is a mirror with a closed switch like the others. The bit 2 lets the four cells of X3 out to iout, the bit 1 the two cells of X2, the bit 0 the cell X1.
The three inverters X5 close a switch when its bit is high.""",
        spec=f"""- Steps equal to a half step: a difference between two cells is what makes them unequal, so all cells are one drawing, X3[3:0] is four of them.
- The hardest step is the one from 3 to 4: three cells go off, four others come on.
- Load 5 kOhm to ground: up to {(r['checks']['ifs']['nominal'] if r else 70) * 5e-3:.2f} V at iout, below the largest output voltage of the cell.""",
        review=dict(first=f"The spread of the step from 3 to 4: {c['worst']:.2g} % of a step for three standard deviations." if r else "no results yet",
                    assumed="The bias current is drawn out of ib by a block that is not drawn here.", open="How long the output needs after a step, and how high it jumps, is not measured."),
        layout=dict(needs="equal currents: the step from code 3 to 4 changes seven cells at once, so a slope across the row is the first enemy, a random difference the second. A voltage drop along VDD counts as much as a difference of the thresholds: 1 mV of it is 1 mV at the gate of a cell",
                    matching="all eight cells, X0 to X3, alike: one row, same direction, a dummy cell at both ends", placement="X0 in the middle, the cells of X3 and X2 on both sides of it, so that a slope across the row acts on all groups alike",
                    wiring="VDD of the row wide and fed from its middle; the gate line carries no current; iout away from the bits", currents="80 uA in VDD, 70 uA in iout at the most", supplies="one n-well at VDD", size="eight cells of 4.4 um x 1 um and their switches, about 100 um2 with the wells, an estimate", done="the extracted row passes this bench, and VDD drops by less than 1 mV from the first to the last cell"))
    s.title("Current DAC with three bits", STATE, DRAWN)
    return s


def dac_sym():
    pins = [("code[2:0]", -90, 0, "in"), ("ib", -30, 70, "inout", "beside"), ("iout", 90, 0, "inout"), ("VDD", 0, -70, "inout", "beside"), ("VSS", 30, 70, "inout", "beside")]
    stairs = [(-22 + 11 * (k // 2 + k % 2), 26 - 13 * (k // 2)) for k in range(8)]
    return symbol(pins, box=(-70, -50, 70, 50), what="current DAC", names=(76, -56), picture=[Y.shape(stairs)])


# ---- the benches --------------------------------------------------------------------------------------------------------------------------------
def tb_unit():
    s = Sheet("tb_unit", "tb")
    s.source("V1", 130, 190, "'vdd'")
    s.supply("VDD", (130, 190))
    a, b = s.dev("cells/unit.sym", "x0", 330, 230), s.dev("cells/unit.sym", "x1", 620, 230)
    for c in (a, b):
        s.supply("VDD", c.VDD)
    s.wire(a.vb, (230, 210), (230, 340), (330, 340), a.iout)
    s.wire((230, 340), (230, 370))
    s.dev("i", "I1", 230, 400, value="'ib'")
    s.ground("0", (230, 430))
    s.wire(a.on_n, (250, 250), (250, 270))
    s.ground("0", (250, 270))
    s.wire((330, 340), (500, 340), (500, 210), b.vb)
    s.net("vb", 380, 340)
    s.source("V3", 530, 400, "0")
    s.wire(b.on_n, (530, 250), (530, 400))
    s.source("V2", 680, 400, "0.35")
    s.wire(b.iout, (620, 340), (680, 340), (680, 400))
    s.net("iout", 630, 340)
    e = s.results(840, 40, 760)
    s.code(840, e + 30, [
        ("MODELS", 0, s.kit.lines(("mos",))),
        ("BENCH", 240, f""".param vdd={s.kit.vdd:g}
.param ib=10u
.temp 27
.control
save all
op
let sup = v(vdd)
alter v3 = $&sup
op
let ioff = i(v2)
print ioff
alter v3 = 0
dc v2 0 1.1 0.01
let iu = i(v2)*1e6
meas dc i1 find iu at=0.35
meas dc ia find iu at=0.25
meas dc ib find iu at=0.45
let rout = 0.2/(ia - ib)
print rout
let rel = iu/i1
meas dc vmax when rel=0.95 fall=1
write tb_unit.raw iu
plot iu
.endc""")])
    if s.record:
        f = s.record["waves"]["nominal"]
        s.plot(20, 500, 760, e + 440 - 500, "What Simulate shows: the current over v(iout)", [dict(x=f["v(v-sweep)"], y=f["iu"], layer=S1)], "V", "uA", (0, 1.1), (0, 12), [k / 10 for k in range(0, 12, 2)], range(0, 13, 2))
    s.notes(
        does="""Measures one cell of the DAC. x0 carries the bias current and sets the gate line, as in the DAC; x1 is measured.
V2 holds the output at a voltage and is the ammeter; V3 opens and closes the switch.""",
        spec="""- Output swept from 0 to 1.1 V in steps of 10 mV: the DAC works between 0 and 0.35 V.
- Output resistance from the currents at 0.25 V and 0.45 V.
- Largest output voltage: there the current is 5 % below that at 0.35 V.""",
        review=dict(first="The current with an open switch is the leakage of M2 alone.", assumed="Ideal sources without impedance."),
        spec_title="Where the values come from")
    s.title("Bench: current, output resistance and range of the unit cell", STATE, DRAWN)
    return s


def tb_dac():
    s = Sheet("tb_dac3", "tb")
    s.source("V1", 130, 190, "'vdd'")
    s.supply("VDD", (130, 190))
    x = s.dev("cells/dac3.sym", "x1", 690, 260)
    s.supply("VDD", x.VDD)
    s.ground("0", x.VSS)
    s.wire(x.ib, (x.ib[0], 370))
    s.dev("i", "I1", x.ib[0], 400, value="'ib'")
    s.ground("0", (x.ib[0], 430))
    # three sources, one for each bit, and the bus that takes them to the DAC
    s.wire((180, 260), x.code, bus=True)
    s.net("code[2:0]", 200, 260)
    for k, bit in enumerate((0, 1, 2)):
        t = s.tap(bit, 400 - 110 * k, 260, 2, 1)
        s.wire(t.tap, (t.tap[0], 320 + 100 * k))
        s.source(f"V{2 + k}", t.tap[0], 320 + 100 * k, f"pulse('vdd' 0 {50 * 2 ** bit}n 100p 100p {50 * 2 ** bit - 0.1:g}n {100 * 2 ** bit}n)", flip=0)
    s.wire(x.iout, (920, 260))
    s.net("iout", 800, 260)
    r1, c1 = s.dev("r", "R1", 840, 340, value="5k"), s.dev("c", "C1", 920, 340, value="0.5p")
    s.wire((840, 260), r1.P)
    s.wire((920, 260), c1.P)
    s.ground("0", r1.M)
    s.ground("0", c1.M)
    e = s.results(1010, 40, 900)
    s.code(1010, e + 30, [
        ("MODELS", 0, s.kit.lines(("mos",))),
        ("BENCH", 240, f""".param vdd={s.kit.vdd:g}
.param ib=10u
.temp 27
.control
save all
op
tran 0.2n 400n
* the last 5 ns of every code, from 7 down to 0
let v = vector(8)
""" + "\n".join(f"meas tran a{7 - k} avg v(iout) from={50 * k + 44}n to={50 * k + 49}n\nlet v[{7 - k}] = a{7 - k}" for k in range(8)) + """
let vfs = v[7]
let lsb = (v[7] - v[0])/7
let d = v[1,7] - v[0,6]
let ifs = vfs/5k
let dnl = 100*vecmax(abs(d/lsb - 1))
let dnl4 = 100*((v[4] - v[3])/lsb - 1)
print ifs dnl dnl4
write tb_dac3.raw "code[2]" "code[1]" "code[0]" v(iout)
plot "code[2]"+4 "code[1]"+2 "code[0]" v(iout)
.endc""")])
    if s.record:
        f = s.record["waves"]["nominal"]
        s.stack(20, 600, 960, e + 640 - 600, "What Simulate shows", [t * 1e9 for t in f["time"]], [*((f"code[{k}]", f[f"v(code[{k}])"], 1.2, S3) for k in (2, 1, 0)), ("iout", f["v(iout)"], 0.4, S1)], (0, 400), marks=[(50 * k, f"{50 * k} ns") for k in range(0, 9, 2)])
    s.notes(
        does="""Counts the DAC from 7 down to 0 and measures the output after every step.
Every bit has its own source: V2 changes every 50 ns, V3 every 100 ns, V4 every 200 ns. The bus code[2:0] takes them to the DAC.""",
        spec="""- 50 ns for every code: the output has 5 kOhm and less than 1 pF, so it is settled after 20 ns; the mean of the last 5 ns counts.
- The average step is a seventh of the way from code 0 to code 7; the error of a step is given in percent of it.
- The count begins at 7, so that the working point shows all cells with current.""",
        review=dict(first="Without mismatch the steps are equal but for the output resistance; what counts are the random chips.", assumed="Ideal sources without impedance; steps of 100 ps at the bits."),
        spec_title="Where the values come from")
    s.title("Bench: full scale and steps of the DAC", STATE, DRAWN)
    return s


SYMBOLS = {"cells/unit.sym": unit_sym, "cells/dac3.sym": dac_sym}
SHEETS = {"cells/unit": unit, "cells/dac3": dac, "tb/tb_unit": tb_unit, "tb/tb_dac3": tb_dac}
REFERENCE = {"dac3": "reference/dac3.spice"}
