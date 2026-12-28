v {xschem version=3.4.7 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
C {sg13g2_pr/sg13_lv_pmos.sym} 320 180 0 1 {name=M3 w=4.4u l=1u ng=1 m=2 hide_texts=true}
T {@name} 293 159 0 1 0.3 0.3 {name=M3 layer=3 weight=bold}
T {@w / @l} 293 178 0 1 0.23 0.23 {name=M3 layer=13}
T {ng @ng  m @m} 293 192 0 1 0.23 0.23 {name=M3 layer=13}
N 300 180 300 150 {}
C {sg13g2_pr/sg13_lv_pmos.sym} 480 180 0 0 {name=M4 w=4.4u l=1u ng=1 m=2 hide_texts=true}
T {@name} 507 159 0 0 0.3 0.3 {name=M4 layer=3 weight=bold}
T {@w / @l} 507 178 0 0 0.23 0.23 {name=M4 layer=13}
T {ng @ng  m @m} 507 192 0 0 0.23 0.23 {name=M4 layer=13}
N 500 180 500 150 {}
C {sg13g2_pr/sg13_lv_nmos.sym} 280 330 0 0 {name=M1 w=7u l=2.5u ng=1 m=2 hide_texts=true}
T {@name} 307 299 0 0 0.3 0.3 {name=M1 layer=3 weight=bold}
T {@w / @l} 307 335 0 0 0.23 0.23 {name=M1 layer=13}
T {ng @ng  m @m} 307 349 0 0 0.23 0.23 {name=M1 layer=13}
C {devices/lab_pin.sym} 300 330 0 1 {name=b1 lab=VSS text_size_0=0.2}
C {sg13g2_pr/sg13_lv_nmos.sym} 520 330 0 1 {name=M2 w=7u l=2.5u ng=1 m=2 hide_texts=true}
T {@name} 493 299 0 1 0.3 0.3 {name=M2 layer=3 weight=bold}
T {@w / @l} 493 335 0 1 0.23 0.23 {name=M2 layer=13}
T {ng @ng  m @m} 493 349 0 1 0.23 0.23 {name=M2 layer=13}
C {devices/lab_pin.sym} 500 330 0 0 {name=b2 lab=VSS text_size_0=0.2}
C {sg13g2_pr/sg13_lv_nmos.sym} 380 470 0 0 {name=M5 w=7u l=2u ng=1 m=2 hide_texts=true}
T {@name} 407 449 0 0 0.3 0.3 {name=M5 layer=3 weight=bold}
T {@w / @l} 407 468 0 0 0.23 0.23 {name=M5 layer=13}
T {ng @ng  m @m} 407 482 0 0 0.23 0.23 {name=M5 layer=13}
N 400 470 400 500 {}
C {sg13g2_pr/sg13_lv_nmos.sym} 220 470 0 1 {name=M6 w=7u l=2u ng=1 m=1 hide_texts=true}
T {@name} 193 449 0 1 0.3 0.3 {name=M6 layer=3 weight=bold}
T {@w / @l} 193 468 0 1 0.23 0.23 {name=M6 layer=13}
T {ng @ng  m @m} 193 482 0 1 0.23 0.23 {name=M6 layer=13}
N 200 470 200 500 {}
C {devices/iopin.sym} 120 100 0 1 {name=p1 lab=VDD}
N 120 100 300 100 {}
N 300 100 500 100 {}
N 300 100 300 150 {}
N 500 100 500 150 {}
C {devices/iopin.sym} 120 550 0 1 {name=p2 lab=VSS}
N 120 550 200 550 {}
N 200 550 400 550 {}
N 200 550 200 500 {}
N 400 550 400 500 {}
N 340 180 460 180 {}
N 300 250 400 250 {}
N 400 250 400 180 {}
N 300 210 300 300 {}
N 500 210 500 300 {}
N 500 250 660 250 {}
C {devices/opin.sym} 660 250 0 0 {name=p3 lab=out}
C {devices/lab_wire.sym} 310 250 0 1 {name=n1 lab=x}
C {devices/ipin.sym} 120 330 0 0 {name=p4 lab=inp}
N 120 330 260 330 {}
C {devices/ipin.sym} 660 330 0 1 {name=p5 lab=inn}
N 660 330 540 330 {}
N 300 360 300 400 {}
N 300 400 500 400 {}
N 500 400 500 360 {}
N 400 400 400 440 {}
C {devices/lab_wire.sym} 310 400 0 1 {name=n2 lab=tail}
N 240 470 360 470 {}
C {devices/iopin.sym} 120 410 0 1 {name=p6 lab=ib}
N 120 410 200 410 {}
N 200 410 200 440 {}
N 200 410 280 410 {}
N 280 410 280 470 {}
T {10.0 uA} 300 81.52 0 0 0.24 0.24 {layer=21 hcenter=true}
T {10.0 uA} 500 81.52 0 0 0.24 0.24 {layer=21 hcenter=true}
T {20.0 uA} 150 81.52 0 0 0.24 0.24 {layer=21 hcenter=true}
T {20.0 uA} 400 552 0 0 0.24 0.24 {layer=21 hcenter=true}
T {10.0 uA} 200 552 0 0 0.24 0.24 {layer=21 hcenter=true}
T {gm/ID 15.3} 307 364 0 0 0.23 0.23 {layer=15}
T {gm/ID 15.3} 493 364 0 1 0.23 0.23 {layer=15}
T {gm/ID 10.8} 293 207 0 1 0.23 0.23 {layer=15}
T {gm/ID 10.8} 507 207 0 0 0.23 0.23 {layer=15}
T {gm/ID 12.9} 407 497 0 0 0.23 0.23 {layer=15}
T {gm/ID 12.9} 193 497 0 1 0.23 0.23 {layer=15}
T {RECORDED RESULTS} 780 40 0 0 0.34 0.34 {layer=9 weight=bold xsch=box}
T {146 runs with ngspice 47: 5 corners (tt, ss, ff, sf, fs); temperature -40, 27, 125 C; VDD 1.08, 1.2, 1.32 V; 100 random chips. Models of IHP SG13G2. Schematic level: without the} 780 66 0 0 0.22 0.22 {layer=3}
T {wires of a layout.} 780 79.957 0 0 0.22 0.22 {layer=3}
T {Quantity} 786 101.91 0 0 0.25 0.25 {layer=9 weight=bold}
T {Nominal} 1046.9 101.91 0 0 0.25 0.25 {layer=9 weight=bold}
T {Worst} 1172.1 101.91 0 0 0.25 0.25 {layer=9 weight=bold}
T {Limit} 1349.5 101.91 0 0 0.25 0.25 {layer=9 weight=bold}
T {Worst at} 1495.6 101.91 0 0 0.25 0.25 {layer=9 weight=bold}
L 9 780 120.77 1740 120.77 {}
T {Voltage gain} 786 124.77 0 0 0.25 0.25 {layer=3}
T {28.3 dB} 1046.9 124.77 0 0 0.25 0.25 {layer=3}
T {26.2 dB} 1172.1 124.77 0 0 0.25 0.25 {layer=11 weight=bold}
T {>= 26.0 dB} 1349.5 124.77 0 0 0.25 0.25 {layer=3}
T {ff, 125 C, 1.08 V} 1495.6 124.77 0 0 0.25 0.25 {layer=14}
L 2 780 143.63 1740 143.63 {}
T {Unity-gain frequency} 786 147.63 0 0 0.25 0.25 {layer=3}
T {23.1 MHz} 1046.9 147.63 0 0 0.25 0.25 {layer=3}
T {16.8 MHz} 1172.1 147.63 0 0 0.25 0.25 {layer=11 weight=bold}
T {>= 15.0 MHz} 1349.5 147.63 0 0 0.25 0.25 {layer=3}
T {ss, 125 C, 1.08 V} 1495.6 147.63 0 0 0.25 0.25 {layer=14}
L 2 780 166.49 1740 166.49 {}
T {Phase margin} 786 170.49 0 0 0.25 0.25 {layer=3}
T {82.2 deg} 1046.9 170.49 0 0 0.25 0.25 {layer=3}
T {80.8 deg} 1172.1 170.49 0 0 0.25 0.25 {layer=11 weight=bold}
T {>= 60.0 deg} 1349.5 170.49 0 0 0.25 0.25 {layer=3}
T {ff, -40 C, 1.32 V} 1495.6 170.49 0 0 0.25 0.25 {layer=14}
L 2 780 189.35 1740 189.35 {}
T {Supply current with ib} 786 193.35 0 0 0.25 0.25 {layer=3}
T {30.0 uA} 1046.9 193.35 0 0 0.25 0.25 {layer=3}
T {31.5 uA} 1172.1 193.35 0 0 0.25 0.25 {layer=11 weight=bold}
T {<= 35.0 uA} 1349.5 193.35 0 0 0.25 0.25 {layer=3}
T {ff, 125 C, 1.32 V} 1495.6 193.35 0 0 0.25 0.25 {layer=14}
L 2 780 212.21 1740 212.21 {}
T {Smallest VDS - VDSsat} 786 216.21 0 0 0.25 0.25 {layer=3}
T {170 mV} 1046.9 216.21 0 0 0.25 0.25 {layer=3}
T {45.5 mV} 1172.1 216.21 0 0 0.25 0.25 {layer=11 weight=bold}
T {>= 0 mV} 1349.5 216.21 0 0 0.25 0.25 {layer=3}
T {ff, 125 C, 1.08 V} 1495.6 216.21 0 0 0.25 0.25 {layer=14}
L 2 780 235.07 1740 235.07 {}
T {Offset, |mean| + 3 sigma} 786 239.07 0 0 0.25 0.25 {layer=3}
T {5.05 mV} 1172.1 239.07 0 0 0.25 0.25 {layer=11 weight=bold}
T {<= 10.0 mV} 1349.5 239.07 0 0 0.25 0.25 {layer=3}
T {100 random chips, tt, 27 C, 1.2 V} 1495.6 239.07 0 0 0.25 0.25 {layer=14}
L 2 780 257.93 1740 257.93 {}
T {Every condition} 780 273.93 0 0 0.27 0.27 {layer=3 weight=bold xsch=conditions}
T {corner} 786 313.52 0 0 0.23 0.23 {layer=9 weight=bold}
T {tt} 786 336.12 0 0 0.23 0.23 {layer=3 weight=bold}
T {ss} 786 388.89 0 0 0.23 0.23 {layer=3 weight=bold}
T {ff} 786 441.66 0 0 0.23 0.23 {layer=3 weight=bold}
T {sf} 786 494.44 0 0 0.23 0.23 {layer=3 weight=bold}
T {fs} 786 547.21 0 0 0.23 0.23 {layer=3 weight=bold}
T {VDD} 841.46 313.52 0 0 0.23 0.23 {layer=9 weight=bold}
T {1.08 V} 841.46 336.12 0 0 0.23 0.23 {layer=3}
T {1.2 V} 841.46 353.71 0 0 0.23 0.23 {layer=3}
T {1.32 V} 841.46 371.3 0 0 0.23 0.23 {layer=3}
T {1.08 V} 841.46 388.89 0 0 0.23 0.23 {layer=3}
T {1.2 V} 841.46 406.48 0 0 0.23 0.23 {layer=3}
T {1.32 V} 841.46 424.07 0 0 0.23 0.23 {layer=3}
T {1.08 V} 841.46 441.66 0 0 0.23 0.23 {layer=3}
T {1.2 V} 841.46 459.25 0 0 0.23 0.23 {layer=3}
T {1.32 V} 841.46 476.85 0 0 0.23 0.23 {layer=3}
T {1.08 V} 841.46 494.44 0 0 0.23 0.23 {layer=3}
T {1.2 V} 841.46 512.03 0 0 0.23 0.23 {layer=3}
T {1.32 V} 841.46 529.62 0 0 0.23 0.23 {layer=3}
T {1.08 V} 841.46 547.21 0 0 0.23 0.23 {layer=3}
T {1.2 V} 841.46 564.8 0 0 0.23 0.23 {layer=3}
T {1.32 V} 841.46 582.39 0 0 0.23 0.23 {layer=3}
T {Voltage gain, dB (>= 26)} 994.6 295.93 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
L 2 888.11 295.93 888.11 600.98 {}
T {-40 C} 923.6 313.52 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {29.2} 923.6 336.12 0 0 0.23 0.23 {layer=3 hcenter=true}
T {29.4} 923.6 353.71 0 0 0.23 0.23 {layer=3 hcenter=true}
T {29.5} 923.6 371.3 0 0 0.23 0.23 {layer=3 hcenter=true}
T {29.4} 923.6 388.89 0 0 0.23 0.23 {layer=3 hcenter=true}
T {29.6} 923.6 406.48 0 0 0.23 0.23 {layer=3 hcenter=true}
T {29.7} 923.6 424.07 0 0 0.23 0.23 {layer=3 hcenter=true}
T {29.1} 923.6 441.66 0 0 0.23 0.23 {layer=3 hcenter=true}
T {29.2} 923.6 459.25 0 0 0.23 0.23 {layer=3 hcenter=true}
T {29.3} 923.6 476.85 0 0 0.23 0.23 {layer=3 hcenter=true}
T {29.3} 923.6 494.44 0 0 0.23 0.23 {layer=3 hcenter=true}
T {29.5} 923.6 512.03 0 0 0.23 0.23 {layer=3 hcenter=true}
T {29.6} 923.6 529.62 0 0 0.23 0.23 {layer=3 hcenter=true}
T {29.1} 923.6 547.21 0 0 0.23 0.23 {layer=3 hcenter=true}
T {29.3} 923.6 564.8 0 0 0.23 0.23 {layer=3 hcenter=true}
T {29.4} 923.6 582.39 0 0 0.23 0.23 {layer=3 hcenter=true}
T {27 C} 994.6 313.52 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {28.1} 994.6 336.12 0 0 0.23 0.23 {layer=3 hcenter=true}
T {28.3} 994.6 353.71 0 0 0.23 0.23 {layer=3 hcenter=true}
T {28.4} 994.6 371.3 0 0 0.23 0.23 {layer=3 hcenter=true}
T {28.3} 994.6 388.89 0 0 0.23 0.23 {layer=3 hcenter=true}
T {28.5} 994.6 406.48 0 0 0.23 0.23 {layer=3 hcenter=true}
T {28.6} 994.6 424.07 0 0 0.23 0.23 {layer=3 hcenter=true}
T {28.0} 994.6 441.66 0 0 0.23 0.23 {layer=3 hcenter=true}
T {28.1} 994.6 459.25 0 0 0.23 0.23 {layer=3 hcenter=true}
T {28.3} 994.6 476.85 0 0 0.23 0.23 {layer=3 hcenter=true}
T {28.2} 994.6 494.44 0 0 0.23 0.23 {layer=3 hcenter=true}
T {28.4} 994.6 512.03 0 0 0.23 0.23 {layer=3 hcenter=true}
T {28.5} 994.6 529.62 0 0 0.23 0.23 {layer=3 hcenter=true}
T {28.1} 994.6 547.21 0 0 0.23 0.23 {layer=3 hcenter=true}
T {28.2} 994.6 564.8 0 0 0.23 0.23 {layer=3 hcenter=true}
T {28.3} 994.6 582.39 0 0 0.23 0.23 {layer=3 hcenter=true}
T {125 C} 1065.6 313.52 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {26.5} 1065.6 336.12 0 0 0.23 0.23 {layer=3 hcenter=true}
T {26.7} 1065.6 353.71 0 0 0.23 0.23 {layer=3 hcenter=true}
T {26.9} 1065.6 371.3 0 0 0.23 0.23 {layer=3 hcenter=true}
T {26.8} 1065.6 388.89 0 0 0.23 0.23 {layer=3 hcenter=true}
T {26.9} 1065.6 406.48 0 0 0.23 0.23 {layer=3 hcenter=true}
T {27.1} 1065.6 424.07 0 0 0.23 0.23 {layer=3 hcenter=true}
T {26.2} 1065.6 441.66 0 0 0.23 0.23 {layer=11 weight=bold hcenter=true}
T {26.4} 1065.6 459.25 0 0 0.23 0.23 {layer=3 hcenter=true}
T {26.6} 1065.6 476.85 0 0 0.23 0.23 {layer=3 hcenter=true}
T {26.7} 1065.6 494.44 0 0 0.23 0.23 {layer=3 hcenter=true}
T {26.8} 1065.6 512.03 0 0 0.23 0.23 {layer=3 hcenter=true}
T {27.0} 1065.6 529.62 0 0 0.23 0.23 {layer=3 hcenter=true}
T {26.4} 1065.6 547.21 0 0 0.23 0.23 {layer=3 hcenter=true}
T {26.6} 1065.6 564.8 0 0 0.23 0.23 {layer=3 hcenter=true}
T {26.7} 1065.6 582.39 0 0 0.23 0.23 {layer=3 hcenter=true}
T {Unity-gain frequency, MHz (>= 15)} 1207.6 295.93 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
L 2 1101.1 295.93 1101.1 600.98 {}
T {-40 C} 1136.6 313.52 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {27.5} 1136.6 336.12 0 0 0.23 0.23 {layer=3 hcenter=true}
T {28.2} 1136.6 353.71 0 0 0.23 0.23 {layer=3 hcenter=true}
T {28.9} 1136.6 371.3 0 0 0.23 0.23 {layer=3 hcenter=true}
T {26.4} 1136.6 388.89 0 0 0.23 0.23 {layer=3 hcenter=true}
T {27.2} 1136.6 406.48 0 0 0.23 0.23 {layer=3 hcenter=true}
T {27.8} 1136.6 424.07 0 0 0.23 0.23 {layer=3 hcenter=true}
T {28.6} 1136.6 441.66 0 0 0.23 0.23 {layer=3 hcenter=true}
T {29.4} 1136.6 459.25 0 0 0.23 0.23 {layer=3 hcenter=true}
T {30.0} 1136.6 476.85 0 0 0.23 0.23 {layer=3 hcenter=true}
T {27.1} 1136.6 494.44 0 0 0.23 0.23 {layer=3 hcenter=true}
T {27.8} 1136.6 512.03 0 0 0.23 0.23 {layer=3 hcenter=true}
T {28.5} 1136.6 529.62 0 0 0.23 0.23 {layer=3 hcenter=true}
T {27.9} 1136.6 547.21 0 0 0.23 0.23 {layer=3 hcenter=true}
T {28.7} 1136.6 564.8 0 0 0.23 0.23 {layer=3 hcenter=true}
T {29.3} 1136.6 582.39 0 0 0.23 0.23 {layer=3 hcenter=true}
T {27 C} 1207.6 313.52 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {22.6} 1207.6 336.12 0 0 0.23 0.23 {layer=3 hcenter=true}
T {23.1} 1207.6 353.71 0 0 0.23 0.23 {layer=3 hcenter=true}
T {23.6} 1207.6 371.3 0 0 0.23 0.23 {layer=3 hcenter=true}
T {21.8} 1207.6 388.89 0 0 0.23 0.23 {layer=3 hcenter=true}
T {22.3} 1207.6 406.48 0 0 0.23 0.23 {layer=3 hcenter=true}
T {22.8} 1207.6 424.07 0 0 0.23 0.23 {layer=3 hcenter=true}
T {23.5} 1207.6 441.66 0 0 0.23 0.23 {layer=3 hcenter=true}
T {24.0} 1207.6 459.25 0 0 0.23 0.23 {layer=3 hcenter=true}
T {24.4} 1207.6 476.85 0 0 0.23 0.23 {layer=3 hcenter=true}
T {22.3} 1207.6 494.44 0 0 0.23 0.23 {layer=3 hcenter=true}
T {22.8} 1207.6 512.03 0 0 0.23 0.23 {layer=3 hcenter=true}
T {23.2} 1207.6 529.62 0 0 0.23 0.23 {layer=3 hcenter=true}
T {22.9} 1207.6 547.21 0 0 0.23 0.23 {layer=3 hcenter=true}
T {23.4} 1207.6 564.8 0 0 0.23 0.23 {layer=3 hcenter=true}
T {23.9} 1207.6 582.39 0 0 0.23 0.23 {layer=3 hcenter=true}
T {125 C} 1278.6 313.52 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {17.4} 1278.6 336.12 0 0 0.23 0.23 {layer=3 hcenter=true}
T {17.8} 1278.6 353.71 0 0 0.23 0.23 {layer=3 hcenter=true}
T {18.1} 1278.6 371.3 0 0 0.23 0.23 {layer=3 hcenter=true}
T {16.8} 1278.6 388.89 0 0 0.23 0.23 {layer=11 weight=bold hcenter=true}
T {17.2} 1278.6 406.48 0 0 0.23 0.23 {layer=3 hcenter=true}
T {17.5} 1278.6 424.07 0 0 0.23 0.23 {layer=3 hcenter=true}
T {18.0} 1278.6 441.66 0 0 0.23 0.23 {layer=3 hcenter=true}
T {18.4} 1278.6 459.25 0 0 0.23 0.23 {layer=3 hcenter=true}
T {18.7} 1278.6 476.85 0 0 0.23 0.23 {layer=3 hcenter=true}
T {17.2} 1278.6 494.44 0 0 0.23 0.23 {layer=3 hcenter=true}
T {17.5} 1278.6 512.03 0 0 0.23 0.23 {layer=3 hcenter=true}
T {17.8} 1278.6 529.62 0 0 0.23 0.23 {layer=3 hcenter=true}
T {17.6} 1278.6 547.21 0 0 0.23 0.23 {layer=3 hcenter=true}
T {18.0} 1278.6 564.8 0 0 0.23 0.23 {layer=3 hcenter=true}
T {18.3} 1278.6 582.39 0 0 0.23 0.23 {layer=3 hcenter=true}
T {Phase margin, deg (>= 60)} 1420.5 295.93 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
L 2 1314.1 295.93 1314.1 600.98 {}
T {-40 C} 1349.6 313.52 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {81.4} 1349.6 336.12 0 0 0.23 0.23 {layer=3 hcenter=true}
T {81.3} 1349.6 353.71 0 0 0.23 0.23 {layer=3 hcenter=true}
T {81.2} 1349.6 371.3 0 0 0.23 0.23 {layer=3 hcenter=true}
T {81.7} 1349.6 388.89 0 0 0.23 0.23 {layer=3 hcenter=true}
T {81.6} 1349.6 406.48 0 0 0.23 0.23 {layer=3 hcenter=true}
T {81.5} 1349.6 424.07 0 0 0.23 0.23 {layer=3 hcenter=true}
T {81.1} 1349.6 441.66 0 0 0.23 0.23 {layer=3 hcenter=true}
T {80.9} 1349.6 459.25 0 0 0.23 0.23 {layer=3 hcenter=true}
T {80.8} 1349.6 476.85 0 0 0.23 0.23 {layer=11 weight=bold hcenter=true}
T {81.4} 1349.6 494.44 0 0 0.23 0.23 {layer=3 hcenter=true}
T {81.3} 1349.6 512.03 0 0 0.23 0.23 {layer=3 hcenter=true}
T {81.2} 1349.6 529.62 0 0 0.23 0.23 {layer=3 hcenter=true}
T {81.4} 1349.6 547.21 0 0 0.23 0.23 {layer=3 hcenter=true}
T {81.3} 1349.6 564.8 0 0 0.23 0.23 {layer=3 hcenter=true}
T {81.1} 1349.6 582.39 0 0 0.23 0.23 {layer=3 hcenter=true}
T {27 C} 1420.5 313.52 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {82.3} 1420.5 336.12 0 0 0.23 0.23 {layer=3 hcenter=true}
T {82.2} 1420.5 353.71 0 0 0.23 0.23 {layer=3 hcenter=true}
T {82.1} 1420.5 371.3 0 0 0.23 0.23 {layer=3 hcenter=true}
T {82.5} 1420.5 388.89 0 0 0.23 0.23 {layer=3 hcenter=true}
T {82.4} 1420.5 406.48 0 0 0.23 0.23 {layer=3 hcenter=true}
T {82.3} 1420.5 424.07 0 0 0.23 0.23 {layer=3 hcenter=true}
T {82.0} 1420.5 441.66 0 0 0.23 0.23 {layer=3 hcenter=true}
T {81.9} 1420.5 459.25 0 0 0.23 0.23 {layer=3 hcenter=true}
T {81.8} 1420.5 476.85 0 0 0.23 0.23 {layer=3 hcenter=true}
T {82.3} 1420.5 494.44 0 0 0.23 0.23 {layer=3 hcenter=true}
T {82.2} 1420.5 512.03 0 0 0.23 0.23 {layer=3 hcenter=true}
T {82.1} 1420.5 529.62 0 0 0.23 0.23 {layer=3 hcenter=true}
T {82.3} 1420.5 547.21 0 0 0.23 0.23 {layer=3 hcenter=true}
T {82.1} 1420.5 564.8 0 0 0.23 0.23 {layer=3 hcenter=true}
T {82.0} 1420.5 582.39 0 0 0.23 0.23 {layer=3 hcenter=true}
T {125 C} 1491.5 313.52 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {83.4} 1491.5 336.12 0 0 0.23 0.23 {layer=3 hcenter=true}
T {83.2} 1491.5 353.71 0 0 0.23 0.23 {layer=3 hcenter=true}
T {83.1} 1491.5 371.3 0 0 0.23 0.23 {layer=3 hcenter=true}
T {83.6} 1491.5 388.89 0 0 0.23 0.23 {layer=3 hcenter=true}
T {83.4} 1491.5 406.48 0 0 0.23 0.23 {layer=3 hcenter=true}
T {83.3} 1491.5 424.07 0 0 0.23 0.23 {layer=3 hcenter=true}
T {83.2} 1491.5 441.66 0 0 0.23 0.23 {layer=3 hcenter=true}
T {83.1} 1491.5 459.25 0 0 0.23 0.23 {layer=3 hcenter=true}
T {82.9} 1491.5 476.85 0 0 0.23 0.23 {layer=3 hcenter=true}
T {83.4} 1491.5 494.44 0 0 0.23 0.23 {layer=3 hcenter=true}
T {83.3} 1491.5 512.03 0 0 0.23 0.23 {layer=3 hcenter=true}
T {83.2} 1491.5 529.62 0 0 0.23 0.23 {layer=3 hcenter=true}
T {83.4} 1491.5 547.21 0 0 0.23 0.23 {layer=3 hcenter=true}
T {83.2} 1491.5 564.8 0 0 0.23 0.23 {layer=3 hcenter=true}
T {83.1} 1491.5 582.39 0 0 0.23 0.23 {layer=3 hcenter=true}
T {Supply current with ib, uA (<= 35)} 1633.5 295.93 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
L 2 1527 295.93 1527 600.98 {}
T {-40 C} 1562.5 313.52 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {29.0} 1562.5 336.12 0 0 0.23 0.23 {layer=3 hcenter=true}
T {29.6} 1562.5 353.71 0 0 0.23 0.23 {layer=3 hcenter=true}
T {30.2} 1562.5 371.3 0 0 0.23 0.23 {layer=3 hcenter=true}
T {28.3} 1562.5 388.89 0 0 0.23 0.23 {layer=3 hcenter=true}
T {28.9} 1562.5 406.48 0 0 0.23 0.23 {layer=3 hcenter=true}
T {29.5} 1562.5 424.07 0 0 0.23 0.23 {layer=3 hcenter=true}
T {29.7} 1562.5 441.66 0 0 0.23 0.23 {layer=3 hcenter=true}
T {30.3} 1562.5 459.25 0 0 0.23 0.23 {layer=3 hcenter=true}
T {30.9} 1562.5 476.85 0 0 0.23 0.23 {layer=3 hcenter=true}
T {28.6} 1562.5 494.44 0 0 0.23 0.23 {layer=3 hcenter=true}
T {29.3} 1562.5 512.03 0 0 0.23 0.23 {layer=3 hcenter=true}
T {29.8} 1562.5 529.62 0 0 0.23 0.23 {layer=3 hcenter=true}
T {29.3} 1562.5 547.21 0 0 0.23 0.23 {layer=3 hcenter=true}
T {29.9} 1562.5 564.8 0 0 0.23 0.23 {layer=3 hcenter=true}
T {30.5} 1562.5 582.39 0 0 0.23 0.23 {layer=3 hcenter=true}
T {27 C} 1633.5 313.52 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {29.5} 1633.5 336.12 0 0 0.23 0.23 {layer=3 hcenter=true}
T {30.0} 1633.5 353.71 0 0 0.23 0.23 {layer=3 hcenter=true}
T {30.5} 1633.5 371.3 0 0 0.23 0.23 {layer=3 hcenter=true}
T {28.9} 1633.5 388.89 0 0 0.23 0.23 {layer=3 hcenter=true}
T {29.4} 1633.5 406.48 0 0 0.23 0.23 {layer=3 hcenter=true}
T {29.9} 1633.5 424.07 0 0 0.23 0.23 {layer=3 hcenter=true}
T {30.1} 1633.5 441.66 0 0 0.23 0.23 {layer=3 hcenter=true}
T {30.7} 1633.5 459.25 0 0 0.23 0.23 {layer=3 hcenter=true}
T {31.1} 1633.5 476.85 0 0 0.23 0.23 {layer=3 hcenter=true}
T {29.2} 1633.5 494.44 0 0 0.23 0.23 {layer=3 hcenter=true}
T {29.7} 1633.5 512.03 0 0 0.23 0.23 {layer=3 hcenter=true}
T {30.2} 1633.5 529.62 0 0 0.23 0.23 {layer=3 hcenter=true}
T {29.8} 1633.5 547.21 0 0 0.23 0.23 {layer=3 hcenter=true}
T {30.3} 1633.5 564.8 0 0 0.23 0.23 {layer=3 hcenter=true}
T {30.8} 1633.5 582.39 0 0 0.23 0.23 {layer=3 hcenter=true}
T {125 C} 1704.5 313.52 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {30.2} 1704.5 336.12 0 0 0.23 0.23 {layer=3 hcenter=true}
T {30.6} 1704.5 353.71 0 0 0.23 0.23 {layer=3 hcenter=true}
T {31.0} 1704.5 371.3 0 0 0.23 0.23 {layer=3 hcenter=true}
T {29.6} 1704.5 388.89 0 0 0.23 0.23 {layer=3 hcenter=true}
T {30.0} 1704.5 406.48 0 0 0.23 0.23 {layer=3 hcenter=true}
T {30.5} 1704.5 424.07 0 0 0.23 0.23 {layer=3 hcenter=true}
T {30.7} 1704.5 441.66 0 0 0.23 0.23 {layer=3 hcenter=true}
T {31.1} 1704.5 459.25 0 0 0.23 0.23 {layer=3 hcenter=true}
T {31.5} 1704.5 476.85 0 0 0.23 0.23 {layer=11 weight=bold hcenter=true}
T {29.9} 1704.5 494.44 0 0 0.23 0.23 {layer=3 hcenter=true}
T {30.3} 1704.5 512.03 0 0 0.23 0.23 {layer=3 hcenter=true}
T {30.7} 1704.5 529.62 0 0 0.23 0.23 {layer=3 hcenter=true}
T {30.4} 1704.5 547.21 0 0 0.23 0.23 {layer=3 hcenter=true}
T {30.9} 1704.5 564.8 0 0 0.23 0.23 {layer=3 hcenter=true}
T {31.3} 1704.5 582.39 0 0 0.23 0.23 {layer=3 hcenter=true}
L 9 780 332.12 1740 332.12 {}
L 2 780 386.89 1740 386.89 {}
L 2 780 439.66 1740 439.66 {}
L 2 780 492.44 1740 492.44 {}
L 2 780 545.21 1740 545.21 {}
L 2 780 597.98 1740 597.98 {}
T {Gain over the frequency} 30 600 0 0 0.27 0.27 {layer=3 weight=bold}
L 2 92 818.98 722 818.98 {}
T {-20} 86 811.89 0 1 0.22 0.22 {layer=3}
L 2 92 786.49 722 786.49 {}
T {-10} 86 779.39 0 1 0.22 0.22 {layer=3}
L 2 92 753.99 722 753.99 {}
T {0} 86 746.9 0 1 0.22 0.22 {layer=3}
L 2 92 721.49 722 721.49 {}
T {10} 86 714.4 0 1 0.22 0.22 {layer=3}
L 2 92 688.99 112.71 688.99 {}
L 2 221.11 688.99 722 688.99 {}
T {20} 86 681.9 0 1 0.22 0.22 {layer=3}
L 2 92 656.5 722 656.5 {}
T {30} 86 649.4 0 1 0.22 0.22 {layer=3}
L 2 92 624 722 624 {}
T {40} 86 616.91 0 1 0.22 0.22 {layer=3}
L 2 92 624 92 818.98 {}
T {10} 92 822.98 0 0 0.22 0.22 {layer=3 hcenter=true}
L 2 170.75 624 170.75 680.18 {}
L 2 170.75 694.91 170.75 818.98 {}
T {100} 170.75 822.98 0 0 0.22 0.22 {layer=3 hcenter=true}
L 2 249.5 624 249.5 818.98 {}
T {1k} 249.5 822.98 0 0 0.22 0.22 {layer=3 hcenter=true}
L 2 328.25 624 328.25 818.98 {}
T {10k} 328.25 822.98 0 0 0.22 0.22 {layer=3 hcenter=true}
L 2 407 624 407 818.98 {}
T {100k} 407 822.98 0 0 0.22 0.22 {layer=3 hcenter=true}
L 2 485.75 624 485.75 818.98 {}
T {1M} 485.75 822.98 0 0 0.22 0.22 {layer=3 hcenter=true}
L 2 564.5 624 564.5 818.98 {}
T {10M} 564.5 822.98 0 0 0.22 0.22 {layer=3 hcenter=true}
L 2 643.25 624 643.25 818.98 {}
T {100M} 643.25 822.98 0 0 0.22 0.22 {layer=3 hcenter=true}
L 2 722 624 722 818.98 {}
T {1G} 722 822.98 0 0 0.22 0.22 {layer=3 hcenter=true}
B 14 92 624 722 818.98 {fill=false xsch=plot}
T {Hz} 407 838.98 0 0 0.22 0.22 {layer=3 hcenter=true}
T {dB} 32 721.49 3 0 0.22 0.22 {layer=3 hcenter=true}
T {gain 1} 717 755.99 0 1 0.22 0.22 {layer=14}
T {nominal} 115.71 638.93 0 0 0.22 0.22 {layer=1 weight=bold}
T {slowest condition} 115.71 681.18 0 0 0.22 0.22 {layer=21 weight=bold}
L 14 92 753.99 722 753.99 {dash=5}
L 1 92 662.05 362.9 662.06 {}
L 1 362.9 662.06 413.3 662.3 {}
L 1 413.3 662.3 432.2 662.79 {}
L 1 432.2 662.79 446.38 663.69 {}
L 1 446.38 663.69 457.4 665.03 {}
L 1 457.4 665.03 463.7 666.18 {}
L 1 463.7 666.18 468.43 667.28 {}
L 1 468.43 667.28 476.3 669.63 {}
L 1 476.3 669.63 482.6 672.03 {}
L 1 482.6 672.03 488.9 674.9 {}
L 1 488.9 674.9 496.77 679.13 {}
L 1 496.77 679.13 504.65 683.99 {}
L 1 504.65 683.99 512.52 689.34 {}
L 1 512.52 689.34 521.97 696.25 {}
L 1 521.97 696.25 531.42 703.51 {}
L 1 531.42 703.51 550.32 718.62 {}
L 1 550.32 718.62 577.1 740.61 {}
L 1 577.1 740.61 599.15 759.08 {}
L 1 599.15 759.08 614.9 772.69 {}
L 1 614.9 772.69 625.93 782.64 {}
L 1 625.93 782.64 636.95 793.13 {}
L 1 636.95 793.13 646.4 802.63 {}
L 1 646.4 802.63 662.15 818.98 {}
L 1 662.15 818.98 722 818.98 {}
L 21 92 667.01 356.6 667.02 {}
L 21 356.6 667.02 407 667.24 {}
L 21 407 667.24 425.9 667.7 {}
L 21 425.9 667.7 440.08 668.54 {}
L 21 440.08 668.54 451.1 669.79 {}
L 21 451.1 669.79 457.4 670.87 {}
L 21 457.4 670.87 462.12 671.9 {}
L 21 462.12 671.9 470 674.13 {}
L 21 470 674.13 476.3 676.43 {}
L 21 476.3 676.43 482.6 679.2 {}
L 21 482.6 679.2 488.9 682.43 {}
L 21 488.9 682.43 495.2 686.09 {}
L 21 495.2 686.09 503.08 691.18 {}
L 21 503.08 691.18 512.52 697.85 {}
L 21 512.52 697.85 521.97 704.96 {}
L 21 521.97 704.96 539.3 718.65 {}
L 21 539.3 718.65 561.35 736.63 {}
L 21 561.35 736.63 586.55 757.56 {}
L 21 586.55 757.56 605.45 773.68 {}
L 21 605.45 773.68 618.05 784.88 {}
L 21 618.05 784.88 629.07 795.18 {}
L 21 629.07 795.18 638.53 804.46 {}
L 21 638.53 804.46 652.7 818.92 {}
L 21 652.7 818.92 722 818.98 {}
T {Phase over the frequency} 780 614.98 0 0 0.27 0.27 {layer=3 weight=bold}
L 2 842 818.98 1242 818.98 {}
T {-180} 836 811.89 0 1 0.22 0.22 {layer=3}
L 2 842 773.98 1242 773.98 {}
T {-135} 836 766.89 0 1 0.22 0.22 {layer=3}
L 2 842 728.98 1242 728.98 {}
T {-90} 836 721.89 0 1 0.22 0.22 {layer=3}
L 2 842 683.98 854.05 683.98 {}
L 2 906.54 683.98 1242 683.98 {}
T {-45} 836 676.89 0 1 0.22 0.22 {layer=3}
L 2 842 638.98 1242 638.98 {}
T {0} 836 631.89 0 1 0.22 0.22 {layer=3}
L 2 842 638.98 842 818.98 {}
T {10} 842 822.98 0 0 0.22 0.22 {layer=3 hcenter=true}
L 2 942 638.98 942 696.12 {}
L 2 942 710.85 942 818.98 {}
T {1k} 942 822.98 0 0 0.22 0.22 {layer=3 hcenter=true}
L 2 1042 638.98 1042 818.98 {}
T {100k} 1042 822.98 0 0 0.22 0.22 {layer=3 hcenter=true}
L 2 1142 638.98 1142 818.98 {}
T {10M} 1142 822.98 0 0 0.22 0.22 {layer=3 hcenter=true}
L 2 1242 638.98 1242 818.98 {}
T {1G} 1242 822.98 0 0 0.22 0.22 {layer=3 hcenter=true}
B 14 842 638.98 1242 818.98 {fill=false xsch=plot}
T {Hz} 1042 838.98 0 0 0.22 0.22 {layer=3 hcenter=true}
T {degrees} 782 728.98 3 0 0.22 0.22 {layer=3 hcenter=true}
T {nominal} 857.05 672.12 0 0 0.22 0.22 {layer=1 weight=bold}
T {slowest condition} 857.05 697.12 0 0 0.22 0.22 {layer=21 weight=bold}
L 1 842 638.98 959 639.12 {}
L 1 959 639.12 984 639.43 {}
L 1 984 639.43 1002 640 {}
L 1 1002 640 1018 641.11 {}
L 1 1018 641.11 1025 641.91 {}
L 1 1025 641.91 1031 642.84 {}
L 1 1031 642.84 1037 644.07 {}
L 1 1037 644.07 1042 645.37 {}
L 1 1042 645.37 1047 647.01 {}
L 1 1047 647.01 1051 648.6 {}
L 1 1051 648.6 1057 651.58 {}
L 1 1057 651.58 1062 654.7 {}
L 1 1062 654.7 1068 659.34 {}
L 1 1068 659.34 1073 664.04 {}
L 1 1073 664.04 1077 668.33 {}
L 1 1077 668.33 1082 674.31 {}
L 1 1082 674.31 1096 692.71 {}
L 1 1096 692.71 1101 698.93 {}
L 1 1101 698.93 1107 705.6 {}
L 1 1107 705.6 1113 711.26 {}
L 1 1113 711.26 1120 716.67 {}
L 1 1120 716.67 1127 721.01 {}
L 1 1127 721.01 1135 725.09 {}
L 1 1135 725.09 1151 732.22 {}
L 1 1151 732.22 1158 735.64 {}
L 1 1158 735.64 1165 739.7 {}
L 1 1165 739.7 1171 743.95 {}
L 1 1171 743.95 1175 747.26 {}
L 1 1175 747.26 1178 750.04 {}
L 1 1178 750.04 1185 757.53 {}
L 1 1185 757.53 1191 764.97 {}
L 1 1191 764.97 1207 786.33 {}
L 1 1207 786.33 1212 792.33 {}
L 1 1212 792.33 1217 797.63 {}
L 1 1217 797.63 1223 802.9 {}
L 1 1223 802.9 1229 807 {}
L 1 1229 807 1235 810.08 {}
L 1 1235 810.08 1242 812.67 {}
L 21 842 638.98 956 639.13 {}
L 21 956 639.13 981 639.43 {}
L 21 981 639.43 999 640.01 {}
L 21 999 640.01 1015 641.12 {}
L 21 1015 641.12 1022 641.93 {}
L 21 1022 641.93 1028 642.87 {}
L 21 1028 642.87 1034 644.1 {}
L 21 1034 644.1 1039 645.41 {}
L 21 1039 645.41 1044 647.06 {}
L 21 1044 647.06 1048 648.66 {}
L 21 1048 648.66 1054 651.66 {}
L 21 1054 651.66 1059 654.79 {}
L 21 1059 654.79 1065 659.46 {}
L 21 1065 659.46 1070 664.17 {}
L 21 1070 664.17 1074 668.49 {}
L 21 1074 668.49 1078 673.24 {}
L 21 1078 673.24 1093 692.91 {}
L 21 1093 692.91 1099 700.3 {}
L 21 1099 700.3 1105 706.8 {}
L 21 1105 706.8 1108 709.67 {}
L 21 1108 709.67 1112 713.12 {}
L 21 1112 713.12 1119 718.21 {}
L 21 1119 718.21 1126 722.34 {}
L 21 1126 722.34 1133 725.85 {}
L 21 1133 725.85 1149 733.23 {}
L 21 1149 733.23 1157 737.51 {}
L 21 1157 737.51 1164 742.09 {}
L 21 1164 742.09 1168 745.21 {}
L 21 1168 745.21 1171 747.82 {}
L 21 1171 747.82 1177 753.85 {}
L 21 1177 753.85 1184 762.25 {}
L 21 1184 762.25 1189 769.01 {}
L 21 1189 769.01 1201 786.11 {}
L 21 1201 786.11 1207 794.01 {}
L 21 1207 794.01 1212 799.74 {}
L 21 1212 799.74 1217 804.51 {}
L 21 1217 804.51 1222 808.25 {}
L 21 1222 808.25 1225 810.04 {}
L 21 1225 810.04 1228 811.52 {}
L 21 1228 811.52 1234 813.75 {}
L 21 1234 813.75 1242 815.64 {}
T {Offset of 100 random chips} 1270 614.98 0 0 0.27 0.27 {layer=3 weight=bold}
L 2 1332 818.98 1732 818.98 {}
T {0} 1326 811.89 0 1 0.22 0.22 {layer=3}
L 2 1332 773.98 1732 773.98 {}
T {10} 1326 766.89 0 1 0.22 0.22 {layer=3}
L 2 1332 728.98 1732 728.98 {}
T {20} 1326 721.89 0 1 0.22 0.22 {layer=3}
L 2 1332 683.98 1732 683.98 {}
T {30} 1326 676.89 0 1 0.22 0.22 {layer=3}
L 2 1332 638.98 1732 638.98 {}
T {40} 1326 631.89 0 1 0.22 0.22 {layer=3}
L 2 1365.3 638.98 1365.3 818.98 {}
T {-10} 1365.3 822.98 0 0 0.22 0.22 {layer=3 hcenter=true}
L 2 1448.7 638.98 1448.7 818.98 {}
T {-5} 1448.7 822.98 0 0 0.22 0.22 {layer=3 hcenter=true}
L 2 1532 638.98 1532 818.98 {}
T {0} 1532 822.98 0 0 0.22 0.22 {layer=3 hcenter=true}
L 2 1615.3 638.98 1615.3 818.98 {}
T {5} 1615.3 822.98 0 0 0.22 0.22 {layer=3 hcenter=true}
L 2 1698.7 638.98 1698.7 818.98 {}
T {10} 1698.7 822.98 0 0 0.22 0.22 {layer=3 hcenter=true}
B 14 1332 638.98 1732 818.98 {fill=false xsch=plot}
T {mV} 1532 838.98 0 0 0.22 0.22 {layer=3 hcenter=true}
T {chips} 1272 728.98 3 0 0.22 0.22 {layer=3 hcenter=true}
T {limit} 1361.3 643.98 0 1 0.22 0.22 {layer=14}
T {limit} 1702.7 643.98 0 0 0.22 0.22 {layer=14}
B 21 1473 814.48 1491 818.98 {fill=full xsch=bar}
B 21 1493 809.98 1511 818.98 {fill=full xsch=bar}
B 21 1513 742.48 1531 818.98 {fill=full xsch=bar}
B 21 1533 656.98 1551 818.98 {fill=full xsch=bar}
B 21 1553 679.48 1571 818.98 {fill=full xsch=bar}
B 21 1573 778.48 1591 818.98 {fill=full xsch=bar}
B 21 1593 800.98 1611 818.98 {fill=full xsch=bar}
L 14 1365.3 638.98 1365.3 818.98 {dash=5}
L 14 1698.7 638.98 1698.7 818.98 {dash=5}
B 8 20 871.9 344.41 1105.9 {fill=false}
B 8 20 871.9 26 1105.9 {fill=full}
T {What it does} 38 879.9 0 0 0.34 0.34 {layer=8 weight=bold xsch=box}
T {Amplifies the difference between inp and inn} 38 907.47 0 0 0.27 0.27 {layer=3}
T {and drives a capacitor of 1 pF.} 38 924.6 0 0 0.27 0.27 {layer=3}
T {M1 and M2 share the current of M5: what} 38 941.73 0 0 0.27 0.27 {layer=3}
T {one gets more, the other gets less.} 38 958.86 0 0 0.27 0.27 {layer=3}
T {M3 and M4 turn the two currents into one:} 38 975.99 0 0 0.27 0.27 {layer=3}
T {M4 copies the current of M1 to the output,} 38 993.12 0 0 0.27 0.27 {layer=3}
T {so that both halves work into out.} 38 1010.2 0 0 0.27 0.27 {layer=3}
T {M6 takes the bias current ib from outside} 38 1027.4 0 0 0.27 0.27 {layer=3}
T {and sets the gate line of M5.} 38 1044.5 0 0 0.27 0.27 {layer=3}
B 9 358.41 871.9 794.69 1105.9 {fill=false}
B 9 358.41 871.9 364.41 1105.9 {fill=full}
T {Specification and reasons} 376.41 879.9 0 0 0.34 0.34 {layer=9 weight=bold xsch=box}
T {- Unity-gain frequency at least 15 MHz with 1 pF: the pair} 376.41 907.47 0 0 0.27 0.27 {layer=3}
T {  needs gm = 2 pi x 15 MHz x 1 pF = 94 uS in the slowest} 376.41 924.6 0 0 0.27 0.27 {layer=3}
T {  condition; it has 154 uS in the nominal one.} 376.41 941.73 0 0 0.27 0.27 {layer=3}
T {- Pair at gm/ID 15 and L 2.5 um: much gm for its current; its} 376.41 958.86 0 0 0.27 0.27 {layer=3}
T {  length gives the gain.} 376.41 975.99 0 0 0.27 0.27 {layer=3}
T {- Load, tail and bias at gm/ID 11 to 13: they stay saturated at} 376.41 993.12 0 0 0.27 0.27 {layer=3}
T {  the lowest supply.} 376.41 1010.2 0 0 0.27 0.27 {layer=3}
T {- Tail and bias with L 2 um: a current that hardly follows the} 376.41 1027.4 0 0 0.27 0.27 {layer=3}
T {  voltage across it.} 376.41 1044.5 0 0 0.27 0.27 {layer=3}
T {- Units of at most 10 um, one finger, two side by side: they} 376.41 1061.6 0 0 0.27 0.27 {layer=3}
T {  can be laid out around one centre.} 376.41 1078.8 0 0 0.27 0.27 {layer=3}
B 10 808.69 871.9 1200.2 1105.9 {fill=false}
B 10 808.69 871.9 814.69 1105.9 {fill=full}
T {Review notes} 826.69 879.9 0 0 0.34 0.34 {layer=10 weight=bold xsch=box}
T {Look here first:} 826.69 907.47 0 0 0.27 0.27 {layer=10 weight=bold}
T {- The transistor with the least VDS - VDSsat is M6: 45} 826.69 924.6 0 0 0.27 0.27 {layer=3}
T {  mV at ff, 125 C, 1.08 V.} 826.69 941.73 0 0 0.27 0.27 {layer=3}
T {Assumed, not shown yet:} 826.69 958.86 0 0 0.27 0.27 {layer=10 weight=bold}
T {- 1 pF at the output includes the wires.} 826.69 975.99 0 0 0.27 0.27 {layer=3}
T {- ib comes from a bias block that is not drawn here; it} 826.69 993.12 0 0 0.27 0.27 {layer=3}
T {  is constant over all conditions.} 826.69 1010.2 0 0 0.27 0.27 {layer=3}
T {Changed since the last look:} 826.69 1027.4 0 0 0.27 0.27 {layer=10 weight=bold}
T {- none} 826.69 1044.5 0 0 0.27 0.27 {layer=3}
T {Open:} 826.69 1061.6 0 0 0.27 0.27 {layer=10 weight=bold}
T {- the range of the input voltage is not measured} 826.69 1078.8 0 0 0.27 0.27 {layer=3}
B 11 1214.2 871.9 1740 1105.9 {fill=false}
B 11 1214.2 871.9 1220.2 1105.9 {fill=full}
T {Layout notes} 1232.2 879.9 0 0 0.34 0.34 {layer=11 weight=bold xsch=box}
T {Matching: M1 with M2 and M3 with M4: same unit, same direction,} 1232.2 907.47 0 0 0.27 0.27 {layer=3}
T {common centre, dummies at both ends; M5 with M6 in one row} 1232.2 924.6 0 0 0.27 0.27 {layer=3}
T {Placement: pair in the middle, load above, tail below} 1232.2 941.73 0 0 0.27 0.27 {layer=3}
T {Wiring: the two drains alike in length and layer; out leaves on the side} 1232.2 958.86 0 0 0.27 0.27 {layer=3}
T {away from the inputs} 1232.2 975.99 0 0 0.27 0.27 {layer=3}
T {Wire capacitance already counted: none} 1232.2 993.12 0 0 0.27 0.27 {layer=3}
T {Shielding: none} 1232.2 1010.2 0 0 0.27 0.27 {layer=3}
T {Supplies and wells: guard ring to VSS around pair and tail; one n-well at} 1232.2 1027.4 0 0 0.27 0.27 {layer=3}
T {VDD for M3 and M4} 1232.2 1044.5 0 0 0.27 0.27 {layer=3}
T {Size: 130 um2 of gates; with dummies and rings about four times that, an} 1232.2 1061.6 0 0 0.27 0.27 {layer=3}
T {estimate} 1232.2 1078.8 0 0 0.27 0.27 {layer=3}
B 4 20 1121.9 414.52 1271.9 {fill=false}
T {ota5t} 34 1131.9 0 0 0.62 0.62 {layer=4 weight=bold xsch=title}
T {Differential amplifier with five transistors} 34 1170.9 0 0 0.27 0.27 {layer=3}
T {Authors: xschem-schematic-skill, example} 34 1192.9 0 0 0.3 0.3 {layer=4 weight=bold}
T {State: example} 34 1216.9 0 0 0.26 0.26 {layer=10 weight=bold}
T {Drawn 28 Dec 2026. Numbers at the circuit: tt, 27 C, 1.2 V. No} 34 1236.9 0 0 0.22 0.22 {layer=14}
T {layout yet: without its wires.} 34 1250.9 0 0 0.22 0.22 {layer=14}
B 14 430.52 1121.9 1287 1271.9 {fill=false}
T {Files} 444.52 1130.9 0 0 0.27 0.27 {layer=14 weight=bold xsch=box}
T {cells/ota5t.sch, drawn by programs/ota5t.py; netlist netlists/ota5t.spice; results results/ota5t.json} 562.52 1131.9 0 0 0.24 0.24 {layer=3}
T {Run it yourself} 444.52 1153.1 0 0 0.27 0.27 {layer=14 weight=bold xsch=box}
T {start xschem in the project's folder, open tb/tb_ota5t.sch, press Netlist and Simulate: the nominal condition. All} 562.52 1154.1 0 0 0.24 0.24 {layer=3}
T {conditions: xsch.py simulate ota5t} 562.52 1169.4 0 0 0.24 0.24 {layer=3}
B 14 1303 1121.9 1740 1271.9 {fill=false}
T {Colours} 1317 1130.9 0 0 0.27 0.27 {layer=14 weight=bold}
B 1 1407 1134.9 1421 1144.9 {fill=full}
T {wires and the names of nets} 1429 1131.9 0 0 0.24 0.24 {layer=3}
B 13 1407 1153.9 1421 1163.9 {fill=full}
T {W / L in um, fingers, equal units m} 1429 1150.9 0 0 0.24 0.24 {layer=3}
B 21 1407 1172.9 1421 1182.9 {fill=full}
T {current of a branch, at its supply or ground} 1429 1169.9 0 0 0.24 0.24 {layer=3}
B 15 1407 1191.9 1421 1201.9 {fill=full}
T {gm/ID, voltages, resistances} 1429 1188.9 0 0 0.24 0.24 {layer=3}
B 11 1407 1210.9 1421 1220.9 {fill=full}
T {for the layout: must be short, must be wide} 1429 1207.9 0 0 0.24 0.24 {layer=3}
B 8 1407 1229.9 1421 1239.9 {fill=false dash=3}
T {dashed frames A, B, C ...: devices that must match} 1429 1226.9 0 0 0.24 0.24 {layer=3}
B 8 255 295 545 379.96 {fill=false dash=6}
T {A: input pair} 303 281.52 0 0 0.24 0.24 {layer=8 weight=bold}
B 18 226.99 145 573.01 222.96 {fill=false dash=6}
T {B: load 1:1} 226.99 131.52 0 0 0.24 0.24 {layer=18 weight=bold}
B 17 126.99 435 473.01 512.96 {fill=false dash=6}
T {C: mirror 1:2} 286.99 421.52 0 0 0.24 0.24 {layer=17 weight=bold}
