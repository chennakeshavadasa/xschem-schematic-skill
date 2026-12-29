v {xschem version=3.4.7 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
C {devices/vsource.sym} 130 220 0 1 {name=V1 savecurrent=false value='vdd' hide_texts=true}
T {@name} 109 201 0 1 0.3 0.3 {name=V1 layer=3 weight=bold}
T {@value} 109 220 0 1 0.23 0.23 {name=V1 layer=13}
C {devices/gnd.sym} 130 250 0 0 {name=g1 lab=0 global=false}
C {devices/vdd.sym} 130 190 0 0 {name=s1 lab=VDD global=false}
C {cells/ota5t.sym} 540 290 0 0 {name=x1}
C {devices/vsource.sym} 300 290 0 1 {name=V2 savecurrent=false value="dc 'vcm' ac 1" hide_texts=true}
T {@name} 279 271 0 1 0.3 0.3 {name=V2 layer=3 weight=bold}
T {@value} 279 290 0 1 0.23 0.23 {name=V2 layer=13}
C {devices/gnd.sym} 300 320 0 0 {name=g2 lab=0 global=false}
N 300 260 470 260 {}
C {devices/lab_wire.sym} 360 260 0 1 {name=n1 lab=inp}
C {devices/isource.sym} 430 120 0 1 {name=I1 value='ib' hide_texts=true}
T {@name} 409 101 0 1 0.3 0.3 {name=I1 layer=3 weight=bold}
T {@value} 409 120 0 1 0.23 0.23 {name=I1 layer=13}
C {devices/vdd.sym} 430 90 0 0 {name=s2 lab=VDD global=false}
N 430 150 430 180 {}
N 430 180 510 180 {}
N 510 180 510 220 {}
C {devices/vdd.sym} 540 220 0 0 {name=s3 lab=VDD global=false}
C {devices/gnd.sym} 540 360 0 0 {name=g3 lab=0 global=false}
N 610 290 720 290 {}
C {devices/lab_wire.sym} 660 290 0 1 {name=n2 lab=out}
C {devices/capa.sym} 720 330 0 0 {name=C2 m=1 value='cl' hide_texts=true}
T {@name} 736 311 0 0 0.3 0.3 {name=C2 layer=3 weight=bold}
T {@value} 736 330 0 0 0.23 0.23 {name=C2 layer=13}
N 720 290 720 300 {}
C {devices/gnd.sym} 720 360 0 0 {name=g4 lab=0 global=false}
C {devices/ind.sym} 540 440 3 0 {name=L1 m=1 value=1G hide_texts=true}
T {@name} 540 413 0 0 0.3 0.3 {name=L1 layer=3 weight=bold hcenter=true}
T {@value} 540 452 0 0 0.23 0.23 {name=L1 layer=13 hcenter=true}
N 640 290 640 440 {}
N 640 440 570 440 {}
N 470 320 430 320 {}
N 430 320 430 440 {}
N 430 440 510 440 {}
C {devices/capa.sym} 430 500 0 0 {name=C1 m=1 value=1 hide_texts=true}
T {@name} 446 481 0 0 0.3 0.3 {name=C1 layer=3 weight=bold}
T {@value} 446 500 0 0 0.23 0.23 {name=C1 layer=13}
N 430 440 430 470 {}
C {devices/gnd.sym} 430 530 0 0 {name=g5 lab=0 global=false}
T {RECORDED RESULTS} 840 40 0 0 0.34 0.34 {layer=9 weight=bold xsch=box}
T {146 runs with ngspice 47: 5 corners (tt, ss, ff, sf, fs); temperature -40, 27, 125 C; VDD 1.08, 1.2, 1.32 V; 100 random chips. Models of IHP SG13G2. Schematic level:} 840 66 0 0 0.22 0.22 {layer=3}
T {without the wires of a layout.} 840 79.957 0 0 0.22 0.22 {layer=3}
T {Quantity} 846 101.91 0 0 0.25 0.25 {layer=9 weight=bold}
T {Nominal} 1090.6 101.91 0 0 0.25 0.25 {layer=9 weight=bold}
T {Worst} 1208 101.91 0 0 0.25 0.25 {layer=9 weight=bold}
T {Limit} 1374.3 101.91 0 0 0.25 0.25 {layer=9 weight=bold}
T {Worst at} 1511.2 101.91 0 0 0.25 0.25 {layer=9 weight=bold}
L 9 840 120.77 1740 120.77 {}
T {Voltage gain} 846 124.77 0 0 0.25 0.25 {layer=3}
T {28.3 dB} 1090.6 124.77 0 0 0.25 0.25 {layer=3}
T {26.2 dB} 1208 124.77 0 0 0.25 0.25 {layer=11 weight=bold}
T {>= 26.0 dB} 1374.3 124.77 0 0 0.25 0.25 {layer=3}
T {ff, 125 C, 1.08 V} 1511.2 124.77 0 0 0.25 0.25 {layer=14}
L 2 840 143.63 1740 143.63 {}
T {Unity-gain frequency} 846 147.63 0 0 0.25 0.25 {layer=3}
T {23.1 MHz} 1090.6 147.63 0 0 0.25 0.25 {layer=3}
T {16.8 MHz} 1208 147.63 0 0 0.25 0.25 {layer=11 weight=bold}
T {>= 15.0 MHz} 1374.3 147.63 0 0 0.25 0.25 {layer=3}
T {ss, 125 C, 1.08 V} 1511.2 147.63 0 0 0.25 0.25 {layer=14}
L 2 840 166.49 1740 166.49 {}
T {Phase margin} 846 170.49 0 0 0.25 0.25 {layer=3}
T {82.2 deg} 1090.6 170.49 0 0 0.25 0.25 {layer=3}
T {80.8 deg} 1208 170.49 0 0 0.25 0.25 {layer=11 weight=bold}
T {>= 60.0 deg} 1374.3 170.49 0 0 0.25 0.25 {layer=3}
T {ff, -40 C, 1.32 V} 1511.2 170.49 0 0 0.25 0.25 {layer=14}
L 2 840 189.35 1740 189.35 {}
T {Supply current with ib} 846 193.35 0 0 0.25 0.25 {layer=3}
T {30.0 uA} 1090.6 193.35 0 0 0.25 0.25 {layer=3}
T {31.5 uA} 1208 193.35 0 0 0.25 0.25 {layer=11 weight=bold}
T {<= 35.0 uA} 1374.3 193.35 0 0 0.25 0.25 {layer=3}
T {ff, 125 C, 1.32 V} 1511.2 193.35 0 0 0.25 0.25 {layer=14}
L 2 840 212.21 1740 212.21 {}
T {Smallest VDS - VDSsat} 846 216.21 0 0 0.25 0.25 {layer=3}
T {170 mV} 1090.6 216.21 0 0 0.25 0.25 {layer=3}
T {45.5 mV} 1208 216.21 0 0 0.25 0.25 {layer=11 weight=bold}
T {>= 0 mV} 1374.3 216.21 0 0 0.25 0.25 {layer=3}
T {ff, 125 C, 1.08 V} 1511.2 216.21 0 0 0.25 0.25 {layer=14}
L 2 840 235.07 1740 235.07 {}
T {Offset, |mean| + 3 sigma} 846 239.07 0 0 0.25 0.25 {layer=3}
T {5.05 mV} 1208 239.07 0 0 0.25 0.25 {layer=11 weight=bold}
T {<= 10.0 mV} 1374.3 239.07 0 0 0.25 0.25 {layer=3}
T {100 random chips, tt, 27 C, 1.2 V} 1511.2 239.07 0 0 0.25 0.25 {layer=14}
L 2 840 257.93 1740 257.93 {}
T {THE CODE OF THE BENCH} 840 287.93 0 0 0.34 0.34 {layer=9 weight=bold xsch=box}
C {devices/code_shown.sym} 840 353.934 0 0 {name=MODELS only_toplevel=true value=".lib cornerMOSlv.lib mos_tt" text_size_1=0.24}
C {devices/code_shown.sym} 1080 353.934 0 0 {name=BENCH only_toplevel=true value=".param vdd=1.2
.param vcm='0.55*vdd' ib=10u cl=1p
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
.endc" text_size_1=0.24}
T {What Simulate shows: gain, nominal condition} 1370 297.93 0 0 0.27 0.27 {layer=3 weight=bold}
L 2 1432 591.93 1732 591.93 {}
T {-20} 1426 584.84 0 1 0.22 0.22 {layer=3}
L 2 1432 546.93 1732 546.93 {}
T {-10} 1426 539.84 0 1 0.22 0.22 {layer=3}
L 2 1432 501.93 1732 501.93 {}
T {0} 1426 494.84 0 1 0.22 0.22 {layer=3}
L 2 1432 456.93 1732 456.93 {}
T {10} 1426 449.84 0 1 0.22 0.22 {layer=3}
L 2 1432 411.93 1732 411.93 {}
T {20} 1426 404.84 0 1 0.22 0.22 {layer=3}
L 2 1432 366.93 1732 366.93 {}
T {30} 1426 359.84 0 1 0.22 0.22 {layer=3}
L 2 1432 321.93 1732 321.93 {}
T {40} 1426 314.84 0 1 0.22 0.22 {layer=3}
L 2 1432 321.93 1432 591.93 {}
T {10} 1432 595.93 0 0 0.22 0.22 {layer=3 hcenter=true}
L 2 1507 321.93 1507 591.93 {}
T {1k} 1507 595.93 0 0 0.22 0.22 {layer=3 hcenter=true}
L 2 1582 321.93 1582 591.93 {}
T {100k} 1582 595.93 0 0 0.22 0.22 {layer=3 hcenter=true}
L 2 1657 321.93 1657 591.93 {}
T {10M} 1657 595.93 0 0 0.22 0.22 {layer=3 hcenter=true}
L 2 1732 321.93 1732 591.93 {}
T {1G} 1732 595.93 0 0 0.22 0.22 {layer=3 hcenter=true}
B 14 1432 321.93 1732 591.93 {fill=false xsch=plot}
T {Hz} 1582 611.93 0 0 0.22 0.22 {layer=3 hcenter=true}
T {dB} 1372 456.93 3 0 0.22 0.22 {layer=3 hcenter=true}
L 1 1432 374.62 1561 374.63 {}
L 1 1561 374.63 1585 374.96 {}
L 1 1585 374.96 1594.7 375.74 {}
L 1 1594.7 375.74 1598.5 376.37 {}
L 1 1598.5 376.37 1601.5 377.1 {}
L 1 1601.5 377.1 1604.5 378.11 {}
L 1 1604.5 378.11 1606.7 379.11 {}
L 1 1606.7 379.11 1609.8 380.82 {}
L 1 1609.8 380.82 1612 382.44 {}
L 1 1612 382.44 1615.7 385.89 {}
L 1 1615.7 385.89 1618.8 389.37 {}
L 1 1618.8 389.37 1621.7 393.51 {}
L 1 1621.7 393.51 1625.5 399.56 {}
L 1 1625.5 399.56 1629.2 406.44 {}
L 1 1629.2 406.44 1633 413.97 {}
L 1 1633 413.97 1642.7 435.47 {}
L 1 1642.7 435.47 1664.5 487.03 {}
L 1 1664.5 487.03 1674.2 510.84 {}
L 1 1674.2 510.84 1681.7 529.76 {}
L 1 1681.7 529.76 1687 543.63 {}
L 1 1687 543.63 1692.3 558.29 {}
L 1 1692.3 558.29 1703.4 591.93 {}
B 8 20 671.95 430.32 854.55 {fill=false}
B 8 20 671.95 26 854.55 {fill=full}
T {What it does} 38 679.95 0 0 0.34 0.34 {layer=8 weight=bold xsch=box}
T {Measures the amplifier in one run: its working point, then} 38 707.52 0 0 0.27 0.27 {layer=3}
T {its gain over the frequency.} 38 724.65 0 0 0.27 0.27 {layer=3}
T {L1 closes the loop for direct voltage, so the amplifier} 38 741.78 0 0 0.27 0.27 {layer=3}
T {finds its working point as a follower. For every frequency} 38 758.91 0 0 0.27 0.27 {layer=3}
T {above 10 Hz L1 is an open line and C1 holds inn still: the} 38 776.04 0 0 0.27 0.27 {layer=3}
T {gain is that of the open loop.} 38 793.17 0 0 0.27 0.27 {layer=3}
B 9 444.32 671.95 837.07 854.55 {fill=false}
B 9 444.32 671.95 450.32 854.55 {fill=full}
T {Where the values come from} 462.32 679.95 0 0 0.34 0.34 {layer=9 weight=bold xsch=box}
T {- Supply 1.2 V, input at 0.55 x vdd, 10 uA into ib, 1 pF} 462.32 707.52 0 0 0.27 0.27 {layer=3}
T {  at out.} 462.32 724.65 0 0 0.27 0.27 {layer=3}
T {- L1 = 1 GH and C1 = 1 F: their corner lies far below} 462.32 741.78 0 0 0.27 0.27 {layer=3}
T {  10 Hz.} 462.32 758.91 0 0 0.27 0.27 {layer=3}
T {- The offset is out - inp of the follower: it holds the finite} 462.32 776.04 0 0 0.27 0.27 {layer=3}
T {  gain too.} 462.32 793.17 0 0 0.27 0.27 {layer=3}
B 10 851.07 671.95 1740.1 854.55 {fill=false}
B 10 851.07 671.95 857.07 854.55 {fill=full}
T {Review notes} 869.07 679.95 0 0 0.34 0.34 {layer=10 weight=bold xsch=box}
T {Look here first:} 869.07 707.52 0 0 0.27 0.27 {layer=10 weight=bold}
T {- The input voltage is one value for each supply; the range of the input is not measured here.} 869.07 724.65 0 0 0.27 0.27 {layer=3}
T {Assumed, not shown yet:} 869.07 741.78 0 0 0.27 0.27 {layer=10 weight=bold}
T {- Ideal sources without impedance.} 869.07 758.91 0 0 0.27 0.27 {layer=3}
T {Changed since the last look:} 869.07 776.04 0 0 0.27 0.27 {layer=10 weight=bold}
T {- none} 869.07 793.17 0 0 0.27 0.27 {layer=3}
T {Open:} 869.07 810.3 0 0 0.27 0.27 {layer=10 weight=bold}
T {- none} 869.07 827.43 0 0 0.27 0.27 {layer=3}
B 4 20 870.55 442.64 1020.5 {fill=false}
T {tb_ota5t} 34 880.55 0 0 0.62 0.62 {layer=4 weight=bold xsch=title}
T {Bench: gain, unity-gain frequency, phase margin, offset} 34 919.55 0 0 0.27 0.27 {layer=3}
T {Authors: xschem-schematic-skill, example} 34 941.55 0 0 0.3 0.3 {layer=4 weight=bold}
T {State: example} 34 965.55 0 0 0.26 0.26 {layer=10 weight=bold}
T {Drawn 28 Dec 2026. Numbers at the circuit: tt, 27 C, 1.2 V. No layout yet:} 34 985.55 0 0 0.22 0.22 {layer=14}
T {without its wires.} 34 999.51 0 0 0.22 0.22 {layer=14}
B 14 458.64 870.55 1287 1020.5 {fill=false}
T {Files} 472.64 879.55 0 0 0.27 0.27 {layer=14 weight=bold xsch=box}
T {tb/tb_ota5t.sch, drawn by programs/ota5t.py; netlist netlists/tb_ota5t.spice; results results/ota5t.json} 590.64 880.55 0 0 0.24 0.24 {layer=3}
T {Run it yourself} 472.64 901.78 0 0 0.27 0.27 {layer=14 weight=bold xsch=box}
T {start xschem in the project's folder, open tb/tb_ota5t.sch, press Netlist and Simulate: the nominal condition. All} 590.64 902.78 0 0 0.24 0.24 {layer=3}
T {conditions: xsch.py simulate ota5t} 590.64 918 0 0 0.24 0.24 {layer=3}
B 14 1303 870.55 1740.1 1020.5 {fill=false}
T {Colours} 1317 879.55 0 0 0.27 0.27 {layer=14 weight=bold}
B 1 1407 883.55 1421 893.55 {fill=full}
T {wires and the names of nets} 1429 880.55 0 0 0.24 0.24 {layer=3}
B 13 1407 902.55 1421 912.55 {fill=full}
T {W / L in um, fingers, equal units m} 1429 899.55 0 0 0.24 0.24 {layer=3}
B 21 1407 921.55 1421 931.55 {fill=full}
T {current of a branch, at its supply or ground} 1429 918.55 0 0 0.24 0.24 {layer=3}
B 15 1407 940.55 1421 950.55 {fill=full}
T {gm/ID, voltages, resistances} 1429 937.55 0 0 0.24 0.24 {layer=3}
B 11 1407 959.55 1421 969.55 {fill=full}
T {for the layout: must be short, must be wide} 1429 956.55 0 0 0.24 0.24 {layer=3}
B 8 1407 978.55 1421 988.55 {fill=false dash=3}
T {dashed frames A, B, C ...: devices that must match} 1429 975.55 0 0 0.24 0.24 {layer=3}
