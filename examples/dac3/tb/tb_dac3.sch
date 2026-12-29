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
C {cells/dac3.sym} 690 260 0 0 {name=x1}
C {devices/vdd.sym} 690 190 0 0 {name=s2 lab=VDD global=false}
C {devices/gnd.sym} 720 330 0 0 {name=g2 lab=0 global=false}
N 660 330 660 370 {}
C {devices/isource.sym} 660 400 0 0 {name=I1 value='ib' hide_texts=true}
T {@name} 681 381 0 0 0.3 0.3 {name=I1 layer=3 weight=bold}
T {@value} 681 400 0 0 0.23 0.23 {name=I1 layer=13}
C {devices/gnd.sym} 660 430 0 0 {name=g3 lab=0 global=false}
N 180 260 600 260 {bus=true}
C {devices/lab_wire.sym} 200 260 0 1 {name=n1 lab=code[2:0] hide_texts=true}
T {@lab} 200 240 0 0 0.27 0.27 {name=n1 layer=1}
C {devices/bus_tap.sym} 400 260 2 1 {name=l1 lab=[0]}
N 410 270 410 320 {}
C {devices/vsource.sym} 410 350 0 0 {name=V2 savecurrent=false value="pulse('vdd' 0 50n 100p 100p 49.9n 100n)" hide_texts=true}
T {@name} 431 331 0 0 0.3 0.3 {name=V2 layer=3 weight=bold}
T {@value} 431 350 0 0 0.23 0.23 {name=V2 layer=13}
C {devices/gnd.sym} 410 380 0 1 {name=g4 lab=0 global=false}
C {devices/bus_tap.sym} 290 260 2 1 {name=l2 lab=[1]}
N 300 270 300 420 {}
C {devices/vsource.sym} 300 450 0 0 {name=V3 savecurrent=false value="pulse('vdd' 0 100n 100p 100p 99.9n 200n)" hide_texts=true}
T {@name} 321 431 0 0 0.3 0.3 {name=V3 layer=3 weight=bold}
T {@value} 321 450 0 0 0.23 0.23 {name=V3 layer=13}
C {devices/gnd.sym} 300 480 0 1 {name=g5 lab=0 global=false}
C {devices/bus_tap.sym} 180 260 2 1 {name=l3 lab=[2]}
N 190 270 190 520 {}
C {devices/vsource.sym} 190 550 0 0 {name=V4 savecurrent=false value="pulse('vdd' 0 200n 100p 100p 199.9n 400n)" hide_texts=true}
T {@name} 211 531 0 0 0.3 0.3 {name=V4 layer=3 weight=bold}
T {@value} 211 550 0 0 0.23 0.23 {name=V4 layer=13}
C {devices/gnd.sym} 190 580 0 1 {name=g6 lab=0 global=false}
N 780 260 920 260 {}
C {devices/lab_wire.sym} 800 260 0 1 {name=n2 lab=iout}
C {devices/res.sym} 840 340 0 0 {name=R1 m=1 value=5k hide_texts=true}
T {@name} 856 321 0 0 0.3 0.3 {name=R1 layer=3 weight=bold}
T {@value} 856 340 0 0 0.23 0.23 {name=R1 layer=13}
C {devices/capa.sym} 920 340 0 0 {name=C1 m=1 value=0.5p hide_texts=true}
T {@name} 936 321 0 0 0.3 0.3 {name=C1 layer=3 weight=bold}
T {@value} 936 340 0 0 0.23 0.23 {name=C1 layer=13}
N 840 260 840 310 {}
N 920 260 920 310 {}
C {devices/gnd.sym} 840 370 0 0 {name=g7 lab=0 global=false}
C {devices/gnd.sym} 920 370 0 0 {name=g8 lab=0 global=false}
T {RECORDED RESULTS} 1010 40 0 0 0.34 0.34 {layer=9 weight=bold xsch=box}
T {146 runs with ngspice 47: 5 corners (tt, ss, ff, sf, fs); temperature -40, 27, 125 C; VDD 1.08, 1.2, 1.32 V; 100 random chips. Models of IHP SG13G2. Schematic level:} 1010 66 0 0 0.22 0.22 {layer=3}
T {without the wires of a layout.} 1010 79.957 0 0 0.22 0.22 {layer=3}
T {Quantity} 1016 101.91 0 0 0.25 0.25 {layer=9 weight=bold}
T {Nominal} 1260.6 101.91 0 0 0.25 0.25 {layer=9 weight=bold}
T {Worst} 1378 101.91 0 0 0.25 0.25 {layer=9 weight=bold}
T {Limit} 1544.3 101.91 0 0 0.25 0.25 {layer=9 weight=bold}
T {Worst at} 1681.2 101.91 0 0 0.25 0.25 {layer=9 weight=bold}
L 9 1010 120.77 1910 120.77 {}
T {Full scale} 1016 124.77 0 0 0.25 0.25 {layer=3}
T {70.3 uA} 1260.6 124.77 0 0 0.25 0.25 {layer=3}
T {70.1 to 71.3 uA} 1378 124.77 0 0 0.25 0.25 {layer=11 weight=bold}
T {66.0 to 74.0 uA} 1544.3 124.77 0 0 0.25 0.25 {layer=3}
T {ff, 125 C, 1.32 V} 1681.2 124.77 0 0 0.25 0.25 {layer=14}
L 2 1010 143.63 1910 143.63 {}
T {Largest error of a step} 1016 147.63 0 0 0.25 0.25 {layer=3}
T {0.158 %} 1260.6 147.63 0 0 0.25 0.25 {layer=3}
T {0.267 %} 1378 147.63 0 0 0.25 0.25 {layer=11 weight=bold}
T {<= 5.00 %} 1544.3 147.63 0 0 0.25 0.25 {layer=3}
T {ss, -40 C, 1.08 V} 1681.2 147.63 0 0 0.25 0.25 {layer=14}
L 2 1010 166.49 1910 166.49 {}
T {Smallest VDS - VDSsat} 1016 170.49 0 0 0.25 0.25 {layer=3}
T {303 mV} 1260.6 170.49 0 0 0.25 0.25 {layer=3}
T {186 mV} 1378 170.49 0 0 0.25 0.25 {layer=11 weight=bold}
T {>= 50.0 mV} 1544.3 170.49 0 0 0.25 0.25 {layer=3}
T {ss, 125 C, 1.08 V} 1681.2 170.49 0 0 0.25 0.25 {layer=14}
L 2 1010 189.35 1910 189.35 {}
T {Step 3 to 4, |mean| + 3 sigma} 1016 193.35 0 0 0.25 0.25 {layer=3}
T {7.33 %} 1378 193.35 0 0 0.25 0.25 {layer=11 weight=bold}
T {<= 50.0 %} 1544.3 193.35 0 0 0.25 0.25 {layer=3}
T {100 random chips, tt, 27 C, 1.2 V} 1681.2 193.35 0 0 0.25 0.25 {layer=14}
L 2 1010 212.21 1910 212.21 {}
T {THE CODE OF THE BENCH} 1010 242.21 0 0 0.34 0.34 {layer=9 weight=bold xsch=box}
C {devices/code_shown.sym} 1010 308.214 0 0 {name=MODELS only_toplevel=true value=".lib cornerMOSlv.lib mos_tt" text_size_1=0.24}
C {devices/code_shown.sym} 1250 308.214 0 0 {name=BENCH only_toplevel=true value=".param vdd=1.2
.param ib=10u
.temp 27
.control
save all
op
tran 0.2n 400n
* the last 5 ns of every code, from 7 down to 0
let v = vector(8)
meas tran a7 avg v(iout) from=44n to=49n
let v[7] = a7
meas tran a6 avg v(iout) from=94n to=99n
let v[6] = a6
meas tran a5 avg v(iout) from=144n to=149n
let v[5] = a5
meas tran a4 avg v(iout) from=194n to=199n
let v[4] = a4
meas tran a3 avg v(iout) from=244n to=249n
let v[3] = a3
meas tran a2 avg v(iout) from=294n to=299n
let v[2] = a2
meas tran a1 avg v(iout) from=344n to=349n
let v[1] = a1
meas tran a0 avg v(iout) from=394n to=399n
let v[0] = a0
let vfs = v[7]
let lsb = (v[7] - v[0])/7
let d = v[1,7] - v[0,6]
let ifs = vfs/5k
let dnl = 100*vecmax(abs(d/lsb - 1))
let dnl4 = 100*((v[4] - v[3])/lsb - 1)
print ifs dnl dnl4
write tb_dac3.raw \\"code[2]\\" \\"code[1]\\" \\"code[0]\\" v(iout)
plot \\"code[2]\\"+4 \\"code[1]\\"+2 \\"code[0]\\" v(iout)
.endc" text_size_1=0.24}
T {What Simulate shows} 20 600 0 0 0.27 0.27 {layer=3 weight=bold}
L 14 94 630 94 828.21 {dash=4}
T {0 ns} 94 831.21 0 0 0.22 0.22 {layer=14 hcenter=true}
L 14 313.5 630 313.5 828.21 {dash=4}
T {100 ns} 313.5 831.21 0 0 0.22 0.22 {layer=14 hcenter=true}
L 14 533 630 533 828.21 {dash=4}
T {200 ns} 533 831.21 0 0 0.22 0.22 {layer=14 hcenter=true}
L 14 752.5 630 752.5 828.21 {dash=4}
T {300 ns} 752.5 831.21 0 0 0.22 0.22 {layer=14 hcenter=true}
L 14 972 630 972 828.21 {dash=4}
T {400 ns} 972 831.21 0 0 0.22 0.22 {layer=14 hcenter=true}
L 2 94 673.61 972 673.61 {}
L 10 94 637.93 533 637.93 {}
L 10 533 637.93 533.22 673.61 {}
L 10 533.22 673.61 972 673.61 {}
T {code[2]} 88 648.67 0 1 0.22 0.22 {layer=10 weight=bold}
L 2 94 723.16 972 723.16 {}
L 10 94 687.48 313.5 687.48 {}
L 10 313.5 687.48 313.73 723.16 {}
L 10 313.73 723.16 533 723.16 {}
L 10 533 723.16 533.22 687.48 {}
L 10 533.22 687.48 752.5 687.48 {}
L 10 752.5 687.48 752.72 723.16 {}
L 10 752.72 723.16 972 723.16 {}
T {code[1]} 88 698.23 0 1 0.22 0.22 {layer=10 weight=bold}
L 2 94 772.71 972 772.71 {}
L 10 94 737.04 203.75 737.04 {}
L 10 203.75 737.04 203.97 772.71 {}
L 10 203.97 772.71 313.5 772.71 {}
L 10 313.5 772.71 313.72 737.04 {}
L 10 313.72 737.04 423.25 737.04 {}
L 10 423.25 737.04 423.48 772.71 {}
L 10 423.48 772.71 533 772.71 {}
L 10 533 772.71 533.22 737.04 {}
L 10 533.22 737.04 642.75 737.04 {}
L 10 642.75 737.04 642.98 772.71 {}
L 10 642.98 772.71 752.5 772.71 {}
L 10 752.5 772.71 752.72 737.04 {}
L 10 752.72 737.04 862.25 737.04 {}
L 10 862.25 737.04 862.47 772.71 {}
L 10 862.47 772.71 972 772.71 {}
T {code[0]} 88 747.78 0 1 0.22 0.22 {layer=10 weight=bold}
L 2 94 822.27 972 822.27 {}
L 1 94 790.9 203.97 790.79 {}
L 1 203.97 790.79 206.01 792.62 {}
L 1 206.01 792.62 208.2 794.22 {}
L 1 208.2 794.22 209.96 795.01 {}
L 1 209.96 795.01 213.03 795.73 {}
L 1 213.03 795.73 216.98 796 {}
L 1 216.98 796 246.83 795.43 {}
L 1 246.83 795.43 313.64 795.38 {}
L 1 313.64 795.38 313.82 794.73 {}
L 1 313.82 794.73 316.45 796.98 {}
L 1 316.45 796.98 318.65 798.49 {}
L 1 318.65 798.49 322.16 799.72 {}
L 1 322.16 799.72 325.23 800.16 {}
L 1 325.23 800.16 330.94 800.31 {}
L 1 330.94 800.31 355.96 799.91 {}
L 1 355.96 799.91 423.48 799.75 {}
L 1 423.48 799.75 426.83 802.34 {}
L 1 426.83 802.34 429.46 803.53 {}
L 1 429.46 803.53 432.97 804.3 {}
L 1 432.97 804.3 437.8 804.63 {}
L 1 437.8 804.63 472.92 804.35 {}
L 1 472.92 804.35 533.14 804.39 {}
L 1 533.14 804.39 533.32 802.36 {}
L 1 533.32 802.36 537.25 805.78 {}
L 1 537.25 805.78 539.88 807.27 {}
L 1 539.88 807.27 543.4 808.31 {}
L 1 543.4 808.31 548.66 808.88 {}
L 1 548.66 808.88 555.69 808.99 {}
L 1 555.69 808.99 642.98 808.72 {}
L 1 642.98 808.72 645.45 810.54 {}
L 1 645.45 810.54 647.65 811.64 {}
L 1 647.65 811.64 649.4 812.22 {}
L 1 649.4 812.22 652.92 812.91 {}
L 1 652.92 812.91 657.74 813.29 {}
L 1 657.74 813.29 752.64 813.3 {}
L 1 752.64 813.3 752.82 812.6 {}
L 1 752.82 812.6 755.89 814.86 {}
L 1 755.89 814.86 759.41 816.35 {}
L 1 759.41 816.35 763.8 817.24 {}
L 1 763.8 817.24 769.06 817.64 {}
L 1 769.06 817.64 781.36 817.81 {}
L 1 781.36 817.81 862.47 817.69 {}
L 1 862.47 817.69 864.08 818.82 {}
L 1 864.08 818.82 866.27 819.94 {}
L 1 866.27 819.94 868.47 820.7 {}
L 1 868.47 820.7 872.86 821.55 {}
L 1 872.86 821.55 879 822.03 {}
L 1 879 822.03 894.81 822.25 {}
L 1 894.81 822.25 972 822.27 {}
T {iout} 88 797.34 0 1 0.22 0.22 {layer=1 weight=bold}
B 8 20 864.13 351.98 1046.7 {fill=false}
B 8 20 864.13 26 1046.7 {fill=full}
T {What it does} 38 872.13 0 0 0.34 0.34 {layer=8 weight=bold xsch=box}
T {Counts the DAC from 7 down to 0 and} 38 899.7 0 0 0.27 0.27 {layer=3}
T {measures the output after every step.} 38 916.83 0 0 0.27 0.27 {layer=3}
T {Every bit has its own source: V2 changes} 38 933.96 0 0 0.27 0.27 {layer=3}
T {every 50 ns, V3 every 100 ns, V4 every 200} 38 951.09 0 0 0.27 0.27 {layer=3}
T {ns. The bus code[2:0] takes them to the} 38 968.22 0 0 0.27 0.27 {layer=3}
T {DAC.} 38 985.35 0 0 0.27 0.27 {layer=3}
B 9 365.98 864.13 856.74 1046.7 {fill=false}
B 9 365.98 864.13 371.98 1046.7 {fill=full}
T {Where the values come from} 383.98 872.13 0 0 0.34 0.34 {layer=9 weight=bold xsch=box}
T {- 50 ns for every code: the output has 5 kOhm and less than 1 pF, so} 383.98 899.7 0 0 0.27 0.27 {layer=3}
T {  it is settled after 20 ns; the mean of the last 5 ns counts.} 383.98 916.83 0 0 0.27 0.27 {layer=3}
T {- The average step is a seventh of the way from code 0 to code 7; the} 383.98 933.96 0 0 0.27 0.27 {layer=3}
T {  error of a step is given in percent of it.} 383.98 951.09 0 0 0.27 0.27 {layer=3}
T {- The count begins at 7, so that the working point shows all cells with} 383.98 968.22 0 0 0.27 0.27 {layer=3}
T {  current.} 383.98 985.35 0 0 0.27 0.27 {layer=3}
B 10 870.74 864.13 1910 1046.7 {fill=false}
B 10 870.74 864.13 876.74 1046.7 {fill=full}
T {Review notes} 888.74 872.13 0 0 0.34 0.34 {layer=10 weight=bold xsch=box}
T {Look here first:} 888.74 899.7 0 0 0.27 0.27 {layer=10 weight=bold}
T {- Without mismatch the steps are equal but for the output resistance; what counts are the random chips.} 888.74 916.83 0 0 0.27 0.27 {layer=3}
T {Assumed, not shown yet:} 888.74 933.96 0 0 0.27 0.27 {layer=10 weight=bold}
T {- Ideal sources without impedance; steps of 100 ps at the bits.} 888.74 951.09 0 0 0.27 0.27 {layer=3}
T {Changed since the last look:} 888.74 968.22 0 0 0.27 0.27 {layer=10 weight=bold}
T {- none} 888.74 985.35 0 0 0.27 0.27 {layer=3}
T {Open:} 888.74 1002.5 0 0 0.27 0.27 {layer=10 weight=bold}
T {- none} 888.74 1019.6 0 0 0.27 0.27 {layer=3}
B 4 20 1062.7 414.52 1212.7 {fill=false}
T {tb_dac3} 34 1072.7 0 0 0.62 0.62 {layer=4 weight=bold xsch=title}
T {Bench: full scale and steps of the DAC} 34 1111.7 0 0 0.27 0.27 {layer=3}
T {Authors: xschem-schematic-skill, example} 34 1133.7 0 0 0.3 0.3 {layer=4 weight=bold}
T {State: example} 34 1157.7 0 0 0.26 0.26 {layer=10 weight=bold}
T {Drawn 29 Dec 2026. Numbers at the circuit: tt, 27 C, 1.2 V. No} 34 1177.7 0 0 0.22 0.22 {layer=14}
T {layout yet: without its wires.} 34 1191.7 0 0 0.22 0.22 {layer=14}
B 14 430.52 1062.7 1457 1212.7 {fill=false}
T {Files} 444.52 1071.7 0 0 0.27 0.27 {layer=14 weight=bold xsch=box}
T {tb/tb_dac3.sch, drawn by programs/dac3.py; netlist netlists/tb_dac3.spice; results results/dac3.json} 562.52 1072.7 0 0 0.24 0.24 {layer=3}
T {Run it yourself} 444.52 1093.9 0 0 0.27 0.27 {layer=14 weight=bold xsch=box}
T {start xschem in the project's folder, open tb/tb_dac3.sch, press Netlist and Simulate: the nominal condition. All conditions: xsch.py simulate dac3} 562.52 1094.9 0 0 0.24 0.24 {layer=3}
B 14 1473 1062.7 1910 1212.7 {fill=false}
T {Colours} 1487 1071.7 0 0 0.27 0.27 {layer=14 weight=bold}
B 1 1577 1075.7 1591 1085.7 {fill=full}
T {wires and the names of nets} 1599 1072.7 0 0 0.24 0.24 {layer=3}
B 13 1577 1094.7 1591 1104.7 {fill=full}
T {W / L in um, fingers, equal units m} 1599 1091.7 0 0 0.24 0.24 {layer=3}
B 21 1577 1113.7 1591 1123.7 {fill=full}
T {current of a branch, at its supply or ground} 1599 1110.7 0 0 0.24 0.24 {layer=3}
B 15 1577 1132.7 1591 1142.7 {fill=full}
T {gm/ID, voltages, resistances} 1599 1129.7 0 0 0.24 0.24 {layer=3}
B 11 1577 1151.7 1591 1161.7 {fill=full}
T {for the layout: must be short, must be wide} 1599 1148.7 0 0 0.24 0.24 {layer=3}
B 8 1577 1170.7 1591 1180.7 {fill=false dash=3}
T {dashed frames A, B, C ...: devices that must match} 1599 1167.7 0 0 0.24 0.24 {layer=3}
