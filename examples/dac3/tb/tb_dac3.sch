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
C {values.sym} 980 607 0 0 {name=h1 descr="values: Ctrl click" tclcommand="xsch_values tb_dac3 1"}
T {0.400} 941.65 781.48 0 0 0.22 0.22 {layer=1}
T {0} 941.65 815.17 0 0 0.22 0.22 {layer=1}
L 2 136.08 630 136.08 828.21 {}
L 2 178.17 630 178.17 828.21 {}
L 2 220.25 630 220.25 779.95 {}
L 2 220.25 792.54 220.25 828.21 {}
L 2 262.33 630 262.33 828.21 {}
L 2 346.5 630 346.5 828.21 {}
L 2 388.58 630 388.58 828.21 {}
L 2 430.66 630 430.66 828.21 {}
L 2 472.74 630 472.74 828.21 {}
L 2 556.91 630 556.91 828.21 {}
L 2 598.99 630 598.99 828.21 {}
L 2 641.08 630 641.08 828.21 {}
L 2 683.16 630 683.16 828.21 {}
L 2 767.32 630 767.32 828.21 {}
L 2 809.41 630 809.41 828.21 {}
L 2 851.49 630 851.49 828.21 {}
L 2 893.57 630 893.57 828.21 {}
L 14 304.41 630 304.41 828.21 {dash=2}
L 14 514.83 630 514.83 828.21 {dash=2}
L 14 725.24 630 725.24 828.21 {dash=2}
L 2 94 673.61 935.65 673.61 {}
L 2 94 723.16 935.65 723.16 {}
L 2 94 772.71 935.65 772.71 {}
L 2 94 822.27 935.65 822.27 {}
L 14 94 828.21 935.65 828.21 {}
T {0 ns} 94 831.21 0 0 0.22 0.22 {layer=3 hcenter=true}
T {100 ns} 304.41 831.21 0 0 0.22 0.22 {layer=3 hcenter=true}
T {200 ns} 514.83 831.21 0 0 0.22 0.22 {layer=3 hcenter=true}
T {300 ns} 725.24 831.21 0 0 0.22 0.22 {layer=3 hcenter=true}
T {400 ns} 935.65 831.21 0 0 0.22 0.22 {layer=3 hcenter=true}
P 10 9 94 640.461 514.281 640.461 514.491 674.157 935.654 674.157 935.654 673.057 515.584 673.057 515.374 639.361 94 639.361 94 640.461 {fill=full xsch=curve}
P 10 17 94 690.014 303.867 690.014 304.092 723.71 515.374 723.71 515.584 690.014 724.694 690.014 724.905 723.71 935.654 723.71 935.654 722.61 725.998 722.61 725.787 688.914 514.491 688.914 514.281 722.61 305.185 722.61 304.96 688.914 94 688.914 94 690.014 {fill=full xsch=curve}
P 10 33 94 739.567 198.66 739.567 198.871 773.264 304.96 773.264 305.171 739.567 409.074 739.567 409.299 773.264 515.374 773.264 515.584 739.567 619.488 739.567 619.713 773.264 725.787 773.264 725.998 739.567 829.901 739.567 830.111 773.264 935.654 773.264 935.654 772.164 831.204 772.164 830.994 738.467 724.905 738.467 724.694 772.164 620.805 772.164 620.58 738.467 514.491 738.467 514.281 772.164 410.392 772.164 410.167 738.467 304.077 738.467 303.867 772.164 199.964 772.164 199.753 738.467 94 738.467 94 739.567 {fill=full xsch=curve}
P 1 99 94.0005 793.192 199.209 793.089 201.025 794.699 203.199 796.257 204.982 797.044 208.021 797.746 211.876 798.008 240.511 797.475 304.965 797.42 305.02 797.228 306.914 798.828 309.102 800.303 312.587 801.512 315.617 801.935 321.13 802.081 345.125 801.705 409.66 801.548 412.768 803.924 415.404 805.095 418.865 805.843 423.554 806.161 457.239 805.899 515.466 805.932 515.589 804.577 518.584 807.151 521.212 808.615 524.685 809.626 529.813 810.175 620.081 810.019 622.339 811.66 624.519 812.737 626.273 813.315 629.705 813.976 634.386 814.335 725.801 814.346 725.879 814.051 728.222 815.753 731.699 817.212 735.994 818.062 741.094 818.45 752.898 818.605 830.486 818.497 831.919 819.489 834.092 820.581 836.268 821.318 840.544 822.138 846.484 822.592 861.654 822.804 935.654 822.817 935.654 821.717 861.662 821.704 846.533 821.493 840.69 821.046 836.549 820.252 834.517 819.564 832.482 818.541 830.829 817.396 752.905 817.505 741.143 817.351 736.143 816.97 732.022 816.154 728.765 814.789 725.225 812.215 724.954 813.246 634.428 813.235 629.851 812.884 626.55 812.248 624.937 811.716 622.91 810.715 620.437 808.918 529.871 809.074 524.899 808.543 521.639 807.593 519.217 806.244 514.688 802.351 514.462 804.831 457.235 804.799 423.587 805.061 419.019 804.751 415.747 804.044 413.333 802.971 410.031 800.447 345.115 800.605 321.136 800.981 315.708 800.837 312.846 800.437 309.598 799.311 307.578 797.949 304.43 795.289 304.135 796.32 240.5 796.375 211.903 796.907 208.183 796.654 205.331 795.996 203.747 795.297 201.712 793.838 199.626 791.989 93.9995 792.092 94.0005 793.192 {fill=full xsch=curve}
T {code[2]} 88 649.67 0 1 0.22 0.22 {layer=10 weight=bold}
T {code[1]} 88 699.22 0 1 0.22 0.22 {layer=10 weight=bold}
T {code[0]} 88 748.77 0 1 0.22 0.22 {layer=10 weight=bold}
T {iout} 88 798.33 0 1 0.22 0.22 {layer=1 weight=bold}
T {0.353} 205.42 779.95 0 0 0.22 0.22 {layer=1 weight=bold}
A 1 199.42 792.54 2.4 0 360 {fill=full xsch=note}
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
T {Last edited} 444.52 1071.7 0 0 0.27 0.27 {layer=14 weight=bold xsch=box}
T {30 Dec 2026, 08:03, by xschem-schematic-skill, example} 562.52 1072.7 0 0 0.24 0.24 {layer=3 weight=bold xsch=edited}
T {Files} 444.52 1093.9 0 0 0.27 0.27 {layer=14 weight=bold xsch=box}
T {tb/tb_dac3.sch, drawn by programs/dac3.py; netlist netlists/tb_dac3.spice; results results/dac3.json} 562.52 1094.9 0 0 0.24 0.24 {layer=3}
T {Run it yourself} 444.52 1116.2 0 0 0.27 0.27 {layer=14 weight=bold xsch=box}
T {start xschem in the project's folder, open tb/tb_dac3.sch, press Netlist and Simulate: the nominal condition. All conditions: xsch.py simulate dac3} 562.52 1117.2 0 0 0.24 0.24 {layer=3}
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
B 14 20 1226.7 1910 1283.9 {fill=false xsch=history}
T {History of this sheet} 34 1235.7 0 0 0.27 0.27 {layer=14 weight=bold xsch=history}
T {time: UTC, newest first} 1896 1236.7 0 1 0.22 0.22 {layer=14 xsch=history}
T {30 Dec 2026, 08:03} 34 1260.7 0 0 0.24 0.24 {layer=3 xsch=history}
T {xschem-schematic-skill} 184 1260.7 0 0 0.24 0.24 {layer=4 weight=bold xsch=history}
T {Here the history begins: 8 devices and blocks} 354 1260.7 0 0 0.24 0.24 {layer=3 xsch=history}
