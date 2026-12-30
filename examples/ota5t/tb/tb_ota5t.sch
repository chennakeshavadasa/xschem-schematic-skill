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
C {values.sym} 1740 304.934 0 0 {name=h1 descr="" tclcommand="xsch_values tb_ota5t 1"}
L 2 1443.3 321.93 1443.3 591.93 {}
L 2 1449.9 321.93 1449.9 591.93 {}
L 2 1454.6 321.93 1454.6 591.93 {}
L 2 1458.2 321.93 1458.2 591.93 {}
L 2 1461.2 321.93 1461.2 591.93 {}
L 2 1463.7 321.93 1463.7 591.93 {}
L 2 1465.9 321.93 1465.9 591.93 {}
L 2 1467.8 321.93 1467.8 591.93 {}
L 2 1480.8 321.93 1480.8 591.93 {}
L 2 1487.4 321.93 1487.4 591.93 {}
L 2 1492.1 321.93 1492.1 591.93 {}
L 2 1495.7 321.93 1495.7 591.93 {}
L 2 1498.7 321.93 1498.7 591.93 {}
L 2 1501.2 321.93 1501.2 591.93 {}
L 2 1503.4 321.93 1503.4 591.93 {}
L 2 1505.3 321.93 1505.3 591.93 {}
L 2 1518.3 321.93 1518.3 591.93 {}
L 2 1524.9 321.93 1524.9 591.93 {}
L 2 1529.6 321.93 1529.6 591.93 {}
L 2 1533.2 321.93 1533.2 591.93 {}
L 2 1536.2 321.93 1536.2 591.93 {}
L 2 1538.7 321.93 1538.7 591.93 {}
L 2 1540.9 321.93 1540.9 591.93 {}
L 2 1542.8 321.93 1542.8 591.93 {}
L 2 1555.8 321.93 1555.8 591.93 {}
L 2 1562.4 321.93 1562.4 591.93 {}
L 2 1567.1 321.93 1567.1 504.93 {}
L 2 1567.1 517.52 1567.1 591.93 {}
L 2 1570.7 321.93 1570.7 504.93 {}
L 2 1570.7 517.52 1570.7 591.93 {}
L 2 1573.7 321.93 1573.7 504.93 {}
L 2 1573.7 517.52 1573.7 591.93 {}
L 2 1576.2 321.93 1576.2 504.93 {}
L 2 1576.2 517.52 1576.2 591.93 {}
L 2 1578.4 321.93 1578.4 504.93 {}
L 2 1578.4 517.52 1578.4 591.93 {}
L 2 1580.3 321.93 1580.3 504.93 {}
L 2 1580.3 517.52 1580.3 591.93 {}
L 2 1593.3 321.93 1593.3 504.93 {}
L 2 1593.3 517.52 1593.3 591.93 {}
L 2 1599.9 321.93 1599.9 504.93 {}
L 2 1599.9 517.52 1599.9 591.93 {}
L 2 1604.6 321.93 1604.6 504.93 {}
L 2 1604.6 517.52 1604.6 591.93 {}
L 2 1608.2 321.93 1608.2 504.93 {}
L 2 1608.2 517.52 1608.2 591.93 {}
L 2 1611.2 321.93 1611.2 504.93 {}
L 2 1611.2 517.52 1611.2 591.93 {}
L 2 1613.7 321.93 1613.7 504.93 {}
L 2 1613.7 517.52 1613.7 591.93 {}
L 2 1615.9 321.93 1615.9 504.93 {}
L 2 1615.9 517.52 1615.9 591.93 {}
L 2 1617.8 321.93 1617.8 504.93 {}
L 2 1617.8 517.52 1617.8 591.93 {}
L 2 1630.8 321.93 1630.8 504.93 {}
L 2 1630.8 517.52 1630.8 591.93 {}
L 2 1637.4 321.93 1637.4 504.93 {}
L 2 1637.4 517.52 1637.4 591.93 {}
L 2 1642.1 321.93 1642.1 504.93 {}
L 2 1642.1 517.52 1642.1 591.93 {}
L 2 1645.7 321.93 1645.7 504.93 {}
L 2 1645.7 517.52 1645.7 591.93 {}
L 2 1648.7 321.93 1648.7 504.93 {}
L 2 1648.7 517.52 1648.7 591.93 {}
L 2 1651.2 321.93 1651.2 504.93 {}
L 2 1651.2 517.52 1651.2 591.93 {}
L 2 1653.4 321.93 1653.4 504.93 {}
L 2 1653.4 517.52 1653.4 591.93 {}
L 2 1655.3 321.93 1655.3 504.93 {}
L 2 1655.3 517.52 1655.3 591.93 {}
L 2 1668.3 321.93 1668.3 591.93 {}
L 2 1674.9 321.93 1674.9 591.93 {}
L 2 1679.6 321.93 1679.6 591.93 {}
L 2 1683.2 321.93 1683.2 591.93 {}
L 2 1686.2 321.93 1686.2 591.93 {}
L 2 1688.7 321.93 1688.7 591.93 {}
L 2 1690.9 321.93 1690.9 591.93 {}
L 2 1692.8 321.93 1692.8 591.93 {}
L 2 1705.8 321.93 1705.8 591.93 {}
L 2 1712.4 321.93 1712.4 591.93 {}
L 2 1717.1 321.93 1717.1 591.93 {}
L 2 1720.7 321.93 1720.7 591.93 {}
L 2 1723.7 321.93 1723.7 591.93 {}
L 2 1726.2 321.93 1726.2 591.93 {}
L 2 1728.4 321.93 1728.4 591.93 {}
L 2 1730.3 321.93 1730.3 591.93 {}
L 14 1507 321.93 1507 591.93 {dash=2}
L 14 1582 321.93 1582 504.93 {dash=2}
L 14 1582 517.52 1582 591.93 {dash=2}
L 14 1657 321.93 1657 504.93 {dash=2}
L 14 1657 517.52 1657 591.93 {dash=2}
L 2 1432 582.93 1732 582.93 {}
L 2 1432 573.93 1732 573.93 {}
L 2 1432 564.93 1732 564.93 {}
L 2 1432 555.93 1732 555.93 {}
L 2 1432 537.93 1732 537.93 {}
L 2 1432 528.93 1732 528.93 {}
L 2 1432 519.93 1732 519.93 {}
L 2 1432 510.93 1566.3 510.93 {}
L 2 1664.6 510.93 1732 510.93 {}
L 2 1432 492.93 1732 492.93 {}
L 2 1432 483.93 1732 483.93 {}
L 2 1432 474.93 1732 474.93 {}
L 2 1432 465.93 1732 465.93 {}
L 2 1432 447.93 1732 447.93 {}
L 2 1432 438.93 1732 438.93 {}
L 2 1432 429.93 1732 429.93 {}
L 2 1432 420.93 1732 420.93 {}
L 2 1432 402.93 1732 402.93 {}
L 2 1432 393.93 1732 393.93 {}
L 2 1432 384.93 1732 384.93 {}
L 2 1432 375.93 1732 375.93 {}
L 2 1432 357.93 1732 357.93 {}
L 2 1432 348.93 1732 348.93 {}
L 2 1432 339.93 1732 339.93 {}
L 2 1432 330.93 1732 330.93 {}
L 14 1432 546.93 1732 546.93 {dash=2}
L 14 1432 501.93 1732 501.93 {dash=2}
L 14 1432 456.93 1732 456.93 {dash=2}
L 14 1432 411.93 1732 411.93 {dash=2}
L 14 1432 366.93 1732 366.93 {dash=2}
T {-20} 1426 584.84 0 1 0.22 0.22 {layer=3}
T {-10} 1426 539.84 0 1 0.22 0.22 {layer=3}
T {0} 1426 494.84 0 1 0.22 0.22 {layer=3}
T {10} 1426 449.84 0 1 0.22 0.22 {layer=3}
T {20} 1426 404.84 0 1 0.22 0.22 {layer=3}
T {30} 1426 359.84 0 1 0.22 0.22 {layer=3}
T {40} 1426 314.84 0 1 0.22 0.22 {layer=3}
T {10} 1432 595.93 0 0 0.22 0.22 {layer=3 hcenter=true}
T {1k} 1507 595.93 0 0 0.22 0.22 {layer=3 hcenter=true}
T {100k} 1582 595.93 0 0 0.22 0.22 {layer=3 hcenter=true}
T {10M} 1657 595.93 0 0 0.22 0.22 {layer=3 hcenter=true}
T {1G} 1732 595.93 0 0 0.22 0.22 {layer=3 hcenter=true}
B 14 1432 321.93 1732 591.93 {fill=false xsch=plot}
T {Hz} 1582 611.93 0 0 0.22 0.22 {layer=3 hcenter=true}
T {dB} 1372 456.93 3 0 0.22 0.22 {layer=3 hcenter=true}
P 1 47 1432 375.167 1561 375.185 1584.97 375.513 1594.68 376.286 1598.39 376.908 1601.35 377.63 1604.3 378.627 1606.5 379.599 1609.45 381.28 1611.65 382.866 1615.35 386.269 1618.32 389.713 1621.29 393.82 1625.02 399.836 1628.76 406.69 1632.5 414.204 1642.25 435.686 1663.99 487.238 1673.74 511.044 1681.24 529.96 1686.48 543.823 1691.73 558.465 1702.92 592.107 1703.96 591.76 1692.77 558.106 1687.52 543.443 1682.26 529.563 1674.76 510.633 1665.01 486.815 1643.25 435.244 1633.5 413.731 1629.74 406.181 1625.98 399.282 1622.21 393.207 1619.18 389.03 1616.15 385.503 1612.35 382.012 1610.05 380.354 1607 378.615 1604.7 377.601 1601.65 376.573 1598.61 375.83 1594.82 375.194 1585.03 374.413 1561 374.085 1432 374.067 1432 375.167 {fill=full xsch=curve}
A 9 1670.6 501.93 2.4 0 360 {fill=full xsch=note}
T {23.1 MHz: gain 1} 1662.6 504.93 0 1 0.22 0.22 {layer=9 weight=bold}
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
T {Last edited} 472.64 879.55 0 0 0.27 0.27 {layer=14 weight=bold xsch=box}
T {30 Dec 2026, 08:03, by xschem-schematic-skill, example} 590.64 880.55 0 0 0.24 0.24 {layer=3 weight=bold xsch=edited}
T {Files} 472.64 901.78 0 0 0.27 0.27 {layer=14 weight=bold xsch=box}
T {tb/tb_ota5t.sch, drawn by programs/ota5t.py; netlist netlists/tb_ota5t.spice; results results/ota5t.json} 590.64 902.78 0 0 0.24 0.24 {layer=3}
T {Run it yourself} 472.64 924 0 0 0.27 0.27 {layer=14 weight=bold xsch=box}
T {start xschem in the project's folder, open tb/tb_ota5t.sch, press Netlist and Simulate: the nominal condition. All} 590.64 925 0 0 0.24 0.24 {layer=3}
T {conditions: xsch.py simulate ota5t} 590.64 940.23 0 0 0.24 0.24 {layer=3}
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
B 14 20 1034.5 1740.1 1091.8 {fill=false xsch=history}
T {History of this sheet} 34 1043.5 0 0 0.27 0.27 {layer=14 weight=bold xsch=history}
T {time: UTC, newest first} 1726.1 1044.5 0 1 0.22 0.22 {layer=14 xsch=history}
T {30 Dec 2026, 08:03} 34 1068.5 0 0 0.24 0.24 {layer=3 xsch=history}
T {xschem-schematic-skill} 184 1068.5 0 0 0.24 0.24 {layer=4 weight=bold xsch=history}
T {Here the history begins: 7 devices and blocks} 354 1068.5 0 0 0.24 0.24 {layer=3 xsch=history}
