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
C {cells/unit.sym} 330 230 0 0 {name=x0}
C {cells/unit.sym} 620 230 0 0 {name=x1}
C {devices/vdd.sym} 330 160 0 0 {name=s2 lab=VDD global=false}
C {devices/vdd.sym} 620 160 0 0 {name=s3 lab=VDD global=false}
N 260 210 230 210 {}
N 230 210 230 340 {}
N 230 340 330 340 {}
N 330 340 330 300 {}
N 230 340 230 370 {}
C {devices/isource.sym} 230 400 0 0 {name=I1 value='ib' hide_texts=true}
T {@name} 251 381 0 0 0.3 0.3 {name=I1 layer=3 weight=bold}
T {@value} 251 400 0 0 0.23 0.23 {name=I1 layer=13}
C {devices/gnd.sym} 230 430 0 0 {name=g2 lab=0 global=false}
N 260 250 250 250 {}
N 250 250 250 270 {}
C {devices/gnd.sym} 250 270 0 0 {name=g3 lab=0 global=false}
N 330 340 500 340 {}
N 500 340 500 210 {}
N 500 210 550 210 {}
C {devices/lab_wire.sym} 380 340 0 1 {name=n1 lab=vb}
C {devices/vsource.sym} 530 430 0 1 {name=V3 savecurrent=false value=0 hide_texts=true}
T {@name} 509 411 0 1 0.3 0.3 {name=V3 layer=3 weight=bold}
T {@value} 509 430 0 1 0.23 0.23 {name=V3 layer=13}
C {devices/gnd.sym} 530 460 0 0 {name=g4 lab=0 global=false}
N 550 250 530 250 {}
N 530 250 530 400 {}
C {devices/vsource.sym} 680 430 0 1 {name=V2 savecurrent=false value=0.35 hide_texts=true}
T {@name} 659 411 0 1 0.3 0.3 {name=V2 layer=3 weight=bold}
T {@value} 659 430 0 1 0.23 0.23 {name=V2 layer=13}
C {devices/gnd.sym} 680 460 0 0 {name=g5 lab=0 global=false}
N 620 300 620 340 {}
N 620 340 680 340 {}
N 680 340 680 400 {}
C {devices/lab_wire.sym} 630 340 0 1 {name=n2 lab=iout}
T {RECORDED RESULTS} 840 40 0 0 0.34 0.34 {layer=9 weight=bold xsch=box}
T {46 runs with ngspice 47: 5 corners (tt, ss, ff, sf, fs); temperature -40, 27, 125 C; VDD 1.08, 1.2, 1.32 V. Models of IHP SG13G2. Schematic} 840 66 0 0 0.22 0.22 {layer=3}
T {level: without the wires of a layout.} 840 79.957 0 0 0.22 0.22 {layer=3}
T {Quantity} 846 101.91 0 0 0.25 0.25 {layer=9 weight=bold}
T {Nominal} 1052.5 101.91 0 0 0.25 0.25 {layer=9 weight=bold}
T {Worst} 1151.7 101.91 0 0 0.25 0.25 {layer=9 weight=bold}
T {Limit} 1292.1 101.91 0 0 0.25 0.25 {layer=9 weight=bold}
T {Worst at} 1407.7 101.91 0 0 0.25 0.25 {layer=9 weight=bold}
L 9 840 120.77 1600 120.77 {}
T {Current at 0.35 V} 846 124.77 0 0 0.25 0.25 {layer=3}
T {10.0 uA} 1052.5 124.77 0 0 0.25 0.25 {layer=3}
T {10.0 to 10.2 uA} 1151.7 124.77 0 0 0.25 0.25 {layer=11 weight=bold}
T {9.50 to 10.5 uA} 1292.1 124.77 0 0 0.25 0.25 {layer=3}
T {ff, 125 C, 1.32 V} 1407.7 124.77 0 0 0.25 0.25 {layer=14}
L 2 840 143.63 1600 143.63 {}
T {Output resistance} 846 147.63 0 0 0.25 0.25 {layer=3}
T {16.7 MOhm} 1052.5 147.63 0 0 0.25 0.25 {layer=3}
T {7.08 MOhm} 1151.7 147.63 0 0 0.25 0.25 {layer=11 weight=bold}
T {>= 1.00 MOhm} 1292.1 147.63 0 0 0.25 0.25 {layer=3}
T {ff, 125 C, 1.08 V} 1407.7 147.63 0 0 0.25 0.25 {layer=14}
L 2 840 166.49 1600 166.49 {}
T {Largest output voltage} 846 170.49 0 0 0.25 0.25 {layer=3}
T {0.942 V} 1052.5 170.49 0 0 0.25 0.25 {layer=3}
T {0.809 V} 1151.7 170.49 0 0 0.25 0.25 {layer=11 weight=bold}
T {>= 0.500 V} 1292.1 170.49 0 0 0.25 0.25 {layer=3}
T {ss, 125 C, 1.08 V} 1407.7 170.49 0 0 0.25 0.25 {layer=14}
L 2 840 189.35 1600 189.35 {}
T {Current with an open switch} 846 193.35 0 0 0.25 0.25 {layer=3}
T {0.0589 nA} 1052.5 193.35 0 0 0.25 0.25 {layer=3}
T {21.1 nA} 1151.7 193.35 0 0 0.25 0.25 {layer=11 weight=bold}
T {<= 50.0 nA} 1292.1 193.35 0 0 0.25 0.25 {layer=3}
T {ff, 125 C, 1.32 V} 1407.7 193.35 0 0 0.25 0.25 {layer=14}
L 2 840 212.21 1600 212.21 {}
T {VDS - VDSsat of M1} 846 216.21 0 0 0.25 0.25 {layer=3}
T {365 mV} 1052.5 216.21 0 0 0.25 0.25 {layer=3}
T {197 mV} 1151.7 216.21 0 0 0.25 0.25 {layer=11 weight=bold}
T {>= 50.0 mV} 1292.1 216.21 0 0 0.25 0.25 {layer=3}
T {ss, 27 C, 1.08 V} 1407.7 216.21 0 0 0.25 0.25 {layer=14}
L 2 840 235.07 1600 235.07 {}
T {THE CODE OF THE BENCH} 840 265.07 0 0 0.34 0.34 {layer=9 weight=bold xsch=box}
C {devices/code_shown.sym} 840 331.074 0 0 {name=MODELS only_toplevel=true value=".lib cornerMOSlv.lib mos_tt" text_size_1=0.24}
C {devices/code_shown.sym} 1080 331.074 0 0 {name=BENCH only_toplevel=true value=".param vdd=1.2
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
.endc" text_size_1=0.24}
T {What Simulate shows: the current over v(iout)} 20 500 0 0 0.27 0.27 {layer=3 weight=bold}
C {values.sym} 780 507 0 0 {name=h1 descr="values: Ctrl click" tclcommand="xsch_values tb_unit 1"}
L 2 107.09 524 107.09 629.07 {}
L 2 132.18 524 132.18 629.07 {}
L 2 157.27 524 157.27 629.07 {}
L 2 182.36 524 182.36 629.07 {}
L 2 232.55 524 232.55 629.07 {}
L 2 257.64 524 257.64 629.07 {}
L 2 282.73 524 282.73 629.07 {}
L 2 307.82 524 307.82 629.07 {}
L 2 358 524 358 629.07 {}
L 2 383.09 524 383.09 629.07 {}
L 2 408.18 524 408.18 629.07 {}
L 2 433.27 524 433.27 629.07 {}
L 2 483.45 524 483.45 629.07 {}
L 2 508.55 524 508.55 629.07 {}
L 2 533.64 524 533.64 629.07 {}
L 2 558.73 524 558.73 629.07 {}
L 2 608.91 524 608.91 629.07 {}
L 2 634 524 634 629.07 {}
L 2 659.09 524 659.09 629.07 {}
L 2 684.18 524 684.18 629.07 {}
L 2 734.36 524 734.36 629.07 {}
L 2 759.45 524 759.45 573.62 {}
L 2 759.45 586.2 759.45 629.07 {}
L 14 207.45 524 207.45 629.07 {dash=2}
L 14 332.91 524 332.91 629.07 {dash=2}
L 14 458.36 524 458.36 629.07 {dash=2}
L 14 583.82 524 583.82 629.07 {dash=2}
L 14 709.27 524 709.27 629.07 {dash=2}
L 14 82 611.56 772 611.56 {dash=2}
L 14 82 594.05 772 594.05 {dash=2}
L 14 82 576.54 740.4 576.54 {dash=2}
L 14 768 576.54 772 576.54 {dash=2}
L 14 82 559.02 772 559.02 {dash=2}
L 14 82 541.51 772 541.51 {dash=2}
T {0} 76 621.98 0 1 0.22 0.22 {layer=3}
T {2} 76 604.47 0 1 0.22 0.22 {layer=3}
T {4} 76 586.96 0 1 0.22 0.22 {layer=3}
T {6} 76 569.44 0 1 0.22 0.22 {layer=3}
T {8} 76 551.93 0 1 0.22 0.22 {layer=3}
T {10} 76 534.42 0 1 0.22 0.22 {layer=3}
T {12} 76 516.91 0 1 0.22 0.22 {layer=3}
T {0} 82 633.07 0 0 0.22 0.22 {layer=3 hcenter=true}
T {0.2} 207.45 633.07 0 0 0.22 0.22 {layer=3 hcenter=true}
T {0.4} 332.91 633.07 0 0 0.22 0.22 {layer=3 hcenter=true}
T {0.6} 458.36 633.07 0 0 0.22 0.22 {layer=3 hcenter=true}
T {0.8} 583.82 633.07 0 0 0.22 0.22 {layer=3 hcenter=true}
T {1} 709.27 633.07 0 0 0.22 0.22 {layer=3 hcenter=true}
B 14 82 524 772 629.07 {fill=false xsch=plot}
T {V} 427 649.07 0 0 0.22 0.22 {layer=3 hcenter=true}
T {uA} 22 576.54 3 0 0.22 0.22 {layer=3 hcenter=true}
P 1 39 81.9996 541.505 376.817 541.719 470.906 542.067 527.357 542.592 583.808 543.398 627.712 544.339 659.067 545.383 684.14 546.772 702.937 548.564 709.188 549.409 715.439 550.517 727.959 553.226 734.205 554.96 740.455 556.985 746.705 559.323 752.954 561.99 759.205 565.001 765.456 568.363 771.719 572.089 772.281 571.144 765.998 567.406 759.704 564.021 753.409 560.989 747.114 558.301 740.818 555.946 734.522 553.906 728.223 552.158 715.652 549.437 709.358 548.322 703.063 547.471 684.223 545.675 659.115 544.284 627.742 543.239 583.828 542.298 527.37 541.492 470.913 540.967 376.819 540.619 82.0004 540.405 81.9996 541.505 {fill=full xsch=curve}
T {6.56} 766 573.62 0 1 0.22 0.22 {layer=1 weight=bold}
A 1 772 571.62 2.4 0 360 {fill=full xsch=note}
B 8 20 710 405.13 892.6 {fill=false}
B 8 20 710 26 892.6 {fill=full}
T {What it does} 38 718 0 0 0.34 0.34 {layer=8 weight=bold xsch=box}
T {Measures one cell of the DAC. x0 carries the bias} 38 745.57 0 0 0.27 0.27 {layer=3}
T {current and sets the gate line, as in the DAC; x1 is} 38 762.7 0 0 0.27 0.27 {layer=3}
T {measured.} 38 779.82 0 0 0.27 0.27 {layer=3}
T {V2 holds the output at a voltage and is the ammeter;} 38 796.95 0 0 0.27 0.27 {layer=3}
T {V3 opens and closes the switch.} 38 814.08 0 0 0.27 0.27 {layer=3}
B 9 419.13 710 879.93 892.6 {fill=false}
B 9 419.13 710 425.13 892.6 {fill=full}
T {Where the values come from} 437.13 718 0 0 0.34 0.34 {layer=9 weight=bold xsch=box}
T {- Output swept from 0 to 1.1 V in steps of 10 mV: the DAC works} 437.13 745.57 0 0 0.27 0.27 {layer=3}
T {  between 0 and 0.35 V.} 437.13 762.7 0 0 0.27 0.27 {layer=3}
T {- Output resistance from the currents at 0.25 V and 0.45 V.} 437.13 779.82 0 0 0.27 0.27 {layer=3}
T {- Largest output voltage: there the current is 5 % below that at} 437.13 796.95 0 0 0.27 0.27 {layer=3}
T {  0.35 V.} 437.13 814.08 0 0 0.27 0.27 {layer=3}
B 10 893.93 710 1600 892.6 {fill=false}
B 10 893.93 710 899.93 892.6 {fill=full}
T {Review notes} 911.93 718 0 0 0.34 0.34 {layer=10 weight=bold xsch=box}
T {Look here first:} 911.93 745.57 0 0 0.27 0.27 {layer=10 weight=bold}
T {- The current with an open switch is the leakage of M2 alone.} 911.93 762.7 0 0 0.27 0.27 {layer=3}
T {Assumed, not shown yet:} 911.93 779.82 0 0 0.27 0.27 {layer=10 weight=bold}
T {- Ideal sources without impedance.} 911.93 796.95 0 0 0.27 0.27 {layer=3}
T {Changed since the last look:} 911.93 814.08 0 0 0.27 0.27 {layer=10 weight=bold}
T {- none} 911.93 831.21 0 0 0.27 0.27 {layer=3}
T {Open:} 911.93 848.34 0 0 0.27 0.27 {layer=10 weight=bold}
T {- none} 911.93 865.47 0 0 0.27 0.27 {layer=3}
B 4 20 908.6 465.53 1058.6 {fill=false}
T {tb_unit} 34 918.6 0 0 0.62 0.62 {layer=4 weight=bold xsch=title}
T {Bench: current, output resistance and range of the unit cell} 34 957.6 0 0 0.27 0.27 {layer=3}
T {Authors: xschem-schematic-skill, example} 34 979.6 0 0 0.3 0.3 {layer=4 weight=bold}
T {State: example} 34 1003.6 0 0 0.26 0.26 {layer=10 weight=bold}
T {Drawn 29 Dec 2026. Numbers at the circuit: tt, 27 C, 1.2 V. No layout yet:} 34 1023.6 0 0 0.22 0.22 {layer=14}
T {without its wires.} 34 1037.6 0 0 0.22 0.22 {layer=14}
B 14 481.53 908.6 1147 1058.6 {fill=false}
T {Last edited} 495.53 917.6 0 0 0.27 0.27 {layer=14 weight=bold xsch=box}
T {30 Dec 2026, 08:03, by xschem-schematic-skill, example} 613.53 918.6 0 0 0.24 0.24 {layer=3 weight=bold xsch=edited}
T {Files} 495.53 939.83 0 0 0.27 0.27 {layer=14 weight=bold xsch=box}
T {tb/tb_unit.sch, drawn by programs/dac3.py; netlist netlists/tb_unit.spice; results} 613.53 940.83 0 0 0.24 0.24 {layer=3}
T {results/unit.json} 613.53 956.05 0 0 0.24 0.24 {layer=3}
T {Run it yourself} 495.53 977.28 0 0 0.27 0.27 {layer=14 weight=bold xsch=box}
T {start xschem in the project's folder, open tb/tb_unit.sch, press Netlist and Simulate: the} 613.53 978.28 0 0 0.24 0.24 {layer=3}
T {nominal condition. All conditions: xsch.py simulate unit} 613.53 993.5 0 0 0.24 0.24 {layer=3}
B 14 1163 908.6 1600 1058.6 {fill=false}
T {Colours} 1177 917.6 0 0 0.27 0.27 {layer=14 weight=bold}
B 1 1267 921.6 1281 931.6 {fill=full}
T {wires and the names of nets} 1289 918.6 0 0 0.24 0.24 {layer=3}
B 13 1267 940.6 1281 950.6 {fill=full}
T {W / L in um, fingers, equal units m} 1289 937.6 0 0 0.24 0.24 {layer=3}
B 21 1267 959.6 1281 969.6 {fill=full}
T {current of a branch, at its supply or ground} 1289 956.6 0 0 0.24 0.24 {layer=3}
B 15 1267 978.6 1281 988.6 {fill=full}
T {gm/ID, voltages, resistances} 1289 975.6 0 0 0.24 0.24 {layer=3}
B 11 1267 997.6 1281 1007.6 {fill=full}
T {for the layout: must be short, must be wide} 1289 994.6 0 0 0.24 0.24 {layer=3}
B 8 1267 1016.6 1281 1026.6 {fill=false dash=3}
T {dashed frames A, B, C ...: devices that must match} 1289 1013.6 0 0 0.24 0.24 {layer=3}
B 14 20 1072.6 1600 1129.8 {fill=false xsch=history}
T {History of this sheet} 34 1081.6 0 0 0.27 0.27 {layer=14 weight=bold xsch=history}
T {time: UTC, newest first} 1586 1082.6 0 1 0.22 0.22 {layer=14 xsch=history}
T {30 Dec 2026, 08:03} 34 1106.6 0 0 0.24 0.24 {layer=3 xsch=history}
T {xschem-schematic-skill} 184 1106.6 0 0 0.24 0.24 {layer=4 weight=bold xsch=history}
T {Here the history begins: 6 devices and blocks} 354 1106.6 0 0 0.24 0.24 {layer=3 xsch=history}
