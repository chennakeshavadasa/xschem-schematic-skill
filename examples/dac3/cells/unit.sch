v {xschem version=3.4.7 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
C {sg13g2_pr/sg13_lv_pmos.sym} 300 190 0 0 {name=M1 w=4.4u l=1u ng=1 m=1 hide_texts=true}
T {@name} 327 169 0 0 0.3 0.3 {name=M1 layer=3 weight=bold}
T {@w / @l} 327 188 0 0 0.23 0.23 {name=M1 layer=13}
T {ng @ng  m @m} 327 202 0 0 0.23 0.23 {name=M1 layer=13}
N 320 190 320 160 {}
C {sg13g2_pr/sg13_lv_pmos.sym} 300 320 0 0 {name=M2 w=2u l=0.13u ng=1 m=1 hide_texts=true}
T {@name} 327 289 0 0 0.3 0.3 {name=M2 layer=3 weight=bold}
T {@w / @l} 327 325 0 0 0.23 0.23 {name=M2 layer=13}
T {ng @ng  m @m} 327 339 0 0 0.23 0.23 {name=M2 layer=13}
C {devices/lab_pin.sym} 320 320 0 1 {name=b1 lab=VDD text_size_0=0.2}
C {devices/iopin.sym} 240 100 0 1 {name=p1 lab=VDD}
N 240 100 320 100 {}
N 320 100 320 160 {}
C {devices/ipin.sym} 120 190 0 0 {name=p2 lab=vb}
N 120 190 280 190 {}
C {devices/ipin.sym} 120 320 0 0 {name=p3 lab=on_n}
N 120 320 280 320 {}
N 320 220 320 290 {}
N 320 350 320 410 {}
N 320 410 480 410 {}
C {devices/iopin.sym} 480 410 0 0 {name=p4 lab=iout}
T {10.0 uA} 320 81.52 0 0 0.24 0.24 {layer=21 hcenter=true}
T {gm/ID 7.97} 327 217 0 0 0.23 0.23 {layer=15}
T {gm/ID 12.5} 327 354 0 0 0.23 0.23 {layer=15}
T {RECORDED RESULTS} 580 40 0 0 0.34 0.34 {layer=9 weight=bold xsch=box}
T {46 runs with ngspice 47: 5 corners (tt, ss, ff, sf, fs); temperature -40, 27, 125 C; VDD 1.08, 1.2, 1.32 V. Models of IHP SG13G2. Schematic level: without the wires of a layout.} 580 66 0 0 0.22 0.22 {layer=3}
T {Quantity} 586 87.957 0 0 0.25 0.25 {layer=9 weight=bold}
T {Nominal} 841.43 87.957 0 0 0.25 0.25 {layer=9 weight=bold}
T {Worst} 964.04 87.957 0 0 0.25 0.25 {layer=9 weight=bold}
T {Limit} 1137.7 87.957 0 0 0.25 0.25 {layer=9 weight=bold}
T {Worst at} 1280.8 87.957 0 0 0.25 0.25 {layer=9 weight=bold}
L 9 580 106.82 1520 106.82 {}
T {Current at 0.35 V} 586 110.82 0 0 0.25 0.25 {layer=3}
T {10.0 uA} 841.43 110.82 0 0 0.25 0.25 {layer=3}
T {10.0 to 10.2 uA} 964.04 110.82 0 0 0.25 0.25 {layer=11 weight=bold}
T {9.50 to 10.5 uA} 1137.7 110.82 0 0 0.25 0.25 {layer=3}
T {ff, 125 C, 1.32 V} 1280.8 110.82 0 0 0.25 0.25 {layer=14}
L 2 580 129.68 1520 129.68 {}
T {Output resistance} 586 133.68 0 0 0.25 0.25 {layer=3}
T {16.7 MOhm} 841.43 133.68 0 0 0.25 0.25 {layer=3}
T {7.08 MOhm} 964.04 133.68 0 0 0.25 0.25 {layer=11 weight=bold}
T {>= 1.00 MOhm} 1137.7 133.68 0 0 0.25 0.25 {layer=3}
T {ff, 125 C, 1.08 V} 1280.8 133.68 0 0 0.25 0.25 {layer=14}
L 2 580 152.54 1520 152.54 {}
T {Largest output voltage} 586 156.54 0 0 0.25 0.25 {layer=3}
T {0.942 V} 841.43 156.54 0 0 0.25 0.25 {layer=3}
T {0.809 V} 964.04 156.54 0 0 0.25 0.25 {layer=11 weight=bold}
T {>= 0.500 V} 1137.7 156.54 0 0 0.25 0.25 {layer=3}
T {ss, 125 C, 1.08 V} 1280.8 156.54 0 0 0.25 0.25 {layer=14}
L 2 580 175.4 1520 175.4 {}
T {Current with an open switch} 586 179.4 0 0 0.25 0.25 {layer=3}
T {0.0589 nA} 841.43 179.4 0 0 0.25 0.25 {layer=3}
T {21.1 nA} 964.04 179.4 0 0 0.25 0.25 {layer=11 weight=bold}
T {<= 50.0 nA} 1137.7 179.4 0 0 0.25 0.25 {layer=3}
T {ff, 125 C, 1.32 V} 1280.8 179.4 0 0 0.25 0.25 {layer=14}
L 2 580 198.26 1520 198.26 {}
T {VDS - VDSsat of M1} 586 202.26 0 0 0.25 0.25 {layer=3}
T {365 mV} 841.43 202.26 0 0 0.25 0.25 {layer=3}
T {197 mV} 964.04 202.26 0 0 0.25 0.25 {layer=11 weight=bold}
T {>= 50.0 mV} 1137.7 202.26 0 0 0.25 0.25 {layer=3}
T {ss, 27 C, 1.08 V} 1280.8 202.26 0 0 0.25 0.25 {layer=14}
L 2 580 221.12 1520 221.12 {}
T {Every condition} 580 237.12 0 0 0.27 0.27 {layer=3 weight=bold xsch=conditions}
T {corner} 586 276.71 0 0 0.23 0.23 {layer=9 weight=bold}
T {tt} 586 299.3 0 0 0.23 0.23 {layer=3 weight=bold}
T {ss} 586 352.07 0 0 0.23 0.23 {layer=3 weight=bold}
T {ff} 586 404.85 0 0 0.23 0.23 {layer=3 weight=bold}
T {sf} 586 457.62 0 0 0.23 0.23 {layer=3 weight=bold}
T {fs} 586 510.39 0 0 0.23 0.23 {layer=3 weight=bold}
T {VDD} 641.46 276.71 0 0 0.23 0.23 {layer=9 weight=bold}
T {1.08 V} 641.46 299.3 0 0 0.23 0.23 {layer=3}
T {1.2 V} 641.46 316.89 0 0 0.23 0.23 {layer=3}
T {1.32 V} 641.46 334.48 0 0 0.23 0.23 {layer=3}
T {1.08 V} 641.46 352.07 0 0 0.23 0.23 {layer=3}
T {1.2 V} 641.46 369.66 0 0 0.23 0.23 {layer=3}
T {1.32 V} 641.46 387.26 0 0 0.23 0.23 {layer=3}
T {1.08 V} 641.46 404.85 0 0 0.23 0.23 {layer=3}
T {1.2 V} 641.46 422.44 0 0 0.23 0.23 {layer=3}
T {1.32 V} 641.46 440.03 0 0 0.23 0.23 {layer=3}
T {1.08 V} 641.46 457.62 0 0 0.23 0.23 {layer=3}
T {1.2 V} 641.46 475.21 0 0 0.23 0.23 {layer=3}
T {1.32 V} 641.46 492.8 0 0 0.23 0.23 {layer=3}
T {1.08 V} 641.46 510.39 0 0 0.23 0.23 {layer=3}
T {1.2 V} 641.46 527.98 0 0 0.23 0.23 {layer=3}
T {1.32 V} 641.46 545.58 0 0 0.23 0.23 {layer=3}
T {Current at 0.35 V, uA (9.5 to 10.5)} 896.08 259.12 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
L 2 688.11 259.12 688.11 564.17 {}
T {-40 C} 757.43 276.71 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {10.0} 757.43 299.3 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.0} 757.43 316.89 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.1} 757.43 334.48 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.0} 757.43 352.07 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.0} 757.43 369.66 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.0} 757.43 387.26 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.0} 757.43 404.85 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.1} 757.43 422.44 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.2} 757.43 440.03 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.0} 757.43 457.62 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.1} 757.43 475.21 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.1} 757.43 492.8 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.0} 757.43 510.39 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.0} 757.43 527.98 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.1} 757.43 545.58 0 0 0.23 0.23 {layer=3 hcenter=true}
T {27 C} 896.08 276.71 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {10.0} 896.08 299.3 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.0} 896.08 316.89 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.1} 896.08 334.48 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.0} 896.08 352.07 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.0} 896.08 369.66 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.0} 896.08 387.26 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.1} 896.08 404.85 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.1} 896.08 422.44 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.2} 896.08 440.03 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.0} 896.08 457.62 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.1} 896.08 475.21 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.1} 896.08 492.8 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.0} 896.08 510.39 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.0} 896.08 527.98 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.1} 896.08 545.58 0 0 0.23 0.23 {layer=3 hcenter=true}
T {125 C} 1034.7 276.71 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {10.0} 1034.7 299.3 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.1} 1034.7 316.89 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.1} 1034.7 334.48 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.0} 1034.7 352.07 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.0} 1034.7 369.66 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.1} 1034.7 387.26 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.1} 1034.7 404.85 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.1} 1034.7 422.44 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.2} 1034.7 440.03 0 0 0.23 0.23 {layer=11 weight=bold hcenter=true}
T {10.1} 1034.7 457.62 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.1} 1034.7 475.21 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.2} 1034.7 492.8 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.0} 1034.7 510.39 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.1} 1034.7 527.98 0 0 0.23 0.23 {layer=3 hcenter=true}
T {10.1} 1034.7 545.58 0 0 0.23 0.23 {layer=3 hcenter=true}
T {VDS - VDSsat of M1, mV (>= 50)} 1312 259.12 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
L 2 1104.1 259.12 1104.1 564.17 {}
T {-40 C} 1173.4 276.71 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {261} 1173.4 299.3 0 0 0.23 0.23 {layer=3 hcenter=true}
T {369} 1173.4 316.89 0 0 0.23 0.23 {layer=3 hcenter=true}
T {477} 1173.4 334.48 0 0 0.23 0.23 {layer=3 hcenter=true}
T {205} 1173.4 352.07 0 0 0.23 0.23 {layer=3 hcenter=true}
T {314} 1173.4 369.66 0 0 0.23 0.23 {layer=3 hcenter=true}
T {422} 1173.4 387.26 0 0 0.23 0.23 {layer=3 hcenter=true}
T {314} 1173.4 404.85 0 0 0.23 0.23 {layer=3 hcenter=true}
T {421} 1173.4 422.44 0 0 0.23 0.23 {layer=3 hcenter=true}
T {529} 1173.4 440.03 0 0 0.23 0.23 {layer=3 hcenter=true}
T {288} 1173.4 457.62 0 0 0.23 0.23 {layer=3 hcenter=true}
T {395} 1173.4 475.21 0 0 0.23 0.23 {layer=3 hcenter=true}
T {503} 1173.4 492.8 0 0 0.23 0.23 {layer=3 hcenter=true}
T {233} 1173.4 510.39 0 0 0.23 0.23 {layer=3 hcenter=true}
T {341} 1173.4 527.98 0 0 0.23 0.23 {layer=3 hcenter=true}
T {450} 1173.4 545.58 0 0 0.23 0.23 {layer=3 hcenter=true}
T {27 C} 1312 276.71 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {257} 1312 299.3 0 0 0.23 0.23 {layer=3 hcenter=true}
T {365} 1312 316.89 0 0 0.23 0.23 {layer=3 hcenter=true}
T {472} 1312 334.48 0 0 0.23 0.23 {layer=3 hcenter=true}
T {197} 1312 352.07 0 0 0.23 0.23 {layer=11 weight=bold hcenter=true}
T {305} 1312 369.66 0 0 0.23 0.23 {layer=3 hcenter=true}
T {413} 1312 387.26 0 0 0.23 0.23 {layer=3 hcenter=true}
T {312} 1312 404.85 0 0 0.23 0.23 {layer=3 hcenter=true}
T {420} 1312 422.44 0 0 0.23 0.23 {layer=3 hcenter=true}
T {527} 1312 440.03 0 0 0.23 0.23 {layer=3 hcenter=true}
T {285} 1312 457.62 0 0 0.23 0.23 {layer=3 hcenter=true}
T {392} 1312 475.21 0 0 0.23 0.23 {layer=3 hcenter=true}
T {500} 1312 492.8 0 0 0.23 0.23 {layer=3 hcenter=true}
T {227} 1312 510.39 0 0 0.23 0.23 {layer=3 hcenter=true}
T {335} 1312 527.98 0 0 0.23 0.23 {layer=3 hcenter=true}
T {443} 1312 545.58 0 0 0.23 0.23 {layer=3 hcenter=true}
T {125 C} 1450.7 276.71 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {264} 1450.7 299.3 0 0 0.23 0.23 {layer=3 hcenter=true}
T {371} 1450.7 316.89 0 0 0.23 0.23 {layer=3 hcenter=true}
T {478} 1450.7 334.48 0 0 0.23 0.23 {layer=3 hcenter=true}
T {201} 1450.7 352.07 0 0 0.23 0.23 {layer=3 hcenter=true}
T {308} 1450.7 369.66 0 0 0.23 0.23 {layer=3 hcenter=true}
T {416} 1450.7 387.26 0 0 0.23 0.23 {layer=3 hcenter=true}
T {319} 1450.7 404.85 0 0 0.23 0.23 {layer=3 hcenter=true}
T {427} 1450.7 422.44 0 0 0.23 0.23 {layer=3 hcenter=true}
T {535} 1450.7 440.03 0 0 0.23 0.23 {layer=3 hcenter=true}
T {292} 1450.7 457.62 0 0 0.23 0.23 {layer=3 hcenter=true}
T {399} 1450.7 475.21 0 0 0.23 0.23 {layer=3 hcenter=true}
T {507} 1450.7 492.8 0 0 0.23 0.23 {layer=3 hcenter=true}
T {232} 1450.7 510.39 0 0 0.23 0.23 {layer=3 hcenter=true}
T {340} 1450.7 527.98 0 0 0.23 0.23 {layer=3 hcenter=true}
T {447} 1450.7 545.58 0 0 0.23 0.23 {layer=3 hcenter=true}
L 9 580 295.3 1520 295.3 {}
L 2 580 350.07 1520 350.07 {}
L 2 580 402.85 1520 402.85 {}
L 2 580 455.62 1520 455.62 {}
L 2 580 508.39 1520 508.39 {}
L 2 580 561.17 1520 561.17 {}
T {Every condition, continued} 580 580.17 0 0 0.27 0.27 {layer=3 weight=bold xsch=conditions}
T {corner} 586 619.76 0 0 0.23 0.23 {layer=9 weight=bold}
T {tt} 586 642.35 0 0 0.23 0.23 {layer=3 weight=bold}
T {ss} 586 695.12 0 0 0.23 0.23 {layer=3 weight=bold}
T {ff} 586 747.9 0 0 0.23 0.23 {layer=3 weight=bold}
T {sf} 586 800.67 0 0 0.23 0.23 {layer=3 weight=bold}
T {fs} 586 853.44 0 0 0.23 0.23 {layer=3 weight=bold}
T {VDD} 641.46 619.76 0 0 0.23 0.23 {layer=9 weight=bold}
T {1.08 V} 641.46 642.35 0 0 0.23 0.23 {layer=3}
T {1.2 V} 641.46 659.94 0 0 0.23 0.23 {layer=3}
T {1.32 V} 641.46 677.53 0 0 0.23 0.23 {layer=3}
T {1.08 V} 641.46 695.12 0 0 0.23 0.23 {layer=3}
T {1.2 V} 641.46 712.71 0 0 0.23 0.23 {layer=3}
T {1.32 V} 641.46 730.31 0 0 0.23 0.23 {layer=3}
T {1.08 V} 641.46 747.9 0 0 0.23 0.23 {layer=3}
T {1.2 V} 641.46 765.49 0 0 0.23 0.23 {layer=3}
T {1.32 V} 641.46 783.08 0 0 0.23 0.23 {layer=3}
T {1.08 V} 641.46 800.67 0 0 0.23 0.23 {layer=3}
T {1.2 V} 641.46 818.26 0 0 0.23 0.23 {layer=3}
T {1.32 V} 641.46 835.85 0 0 0.23 0.23 {layer=3}
T {1.08 V} 641.46 853.44 0 0 0.23 0.23 {layer=3}
T {1.2 V} 641.46 871.04 0 0 0.23 0.23 {layer=3}
T {1.32 V} 641.46 888.63 0 0 0.23 0.23 {layer=3}
T {Largest output voltage, V (>= 0.5)} 896.08 602.17 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
L 2 688.11 602.17 688.11 907.22 {}
T {-40 C} 757.43 619.76 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {0.85} 757.43 642.35 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.95} 757.43 659.94 0 0 0.23 0.23 {layer=3 hcenter=true}
T {1.05} 757.43 677.53 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.86} 757.43 695.12 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.96} 757.43 712.71 0 0 0.23 0.23 {layer=3 hcenter=true}
T {1.06} 757.43 730.31 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.84} 757.43 747.9 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.94} 757.43 765.49 0 0 0.23 0.23 {layer=3 hcenter=true}
T {1.04} 757.43 783.08 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.84} 757.43 800.67 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.94} 757.43 818.26 0 0 0.23 0.23 {layer=3 hcenter=true}
T {1.04} 757.43 835.85 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.85} 757.43 853.44 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.95} 757.43 871.04 0 0 0.23 0.23 {layer=3 hcenter=true}
T {1.05} 757.43 888.63 0 0 0.23 0.23 {layer=3 hcenter=true}
T {27 C} 896.08 619.76 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {0.83} 896.08 642.35 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.94} 896.08 659.94 0 0 0.23 0.23 {layer=3 hcenter=true}
T {1.05} 896.08 677.53 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.84} 896.08 695.12 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.95} 896.08 712.71 0 0 0.23 0.23 {layer=3 hcenter=true}
T {1.05} 896.08 730.31 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.83} 896.08 747.9 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.94} 896.08 765.49 0 0 0.23 0.23 {layer=3 hcenter=true}
T {1.04} 896.08 783.08 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.83} 896.08 800.67 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.94} 896.08 818.26 0 0 0.23 0.23 {layer=3 hcenter=true}
T {1.04} 896.08 835.85 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.84} 896.08 853.44 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.94} 896.08 871.04 0 0 0.23 0.23 {layer=3 hcenter=true}
T {1.05} 896.08 888.63 0 0 0.23 0.23 {layer=3 hcenter=true}
T {125 C} 1034.7 619.76 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {0.81} 1034.7 642.35 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.92} 1034.7 659.94 0 0 0.23 0.23 {layer=3 hcenter=true}
T {1.03} 1034.7 677.53 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.81} 1034.7 695.12 0 0 0.23 0.23 {layer=11 weight=bold hcenter=true}
T {0.92} 1034.7 712.71 0 0 0.23 0.23 {layer=3 hcenter=true}
T {1.03} 1034.7 730.31 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.81} 1034.7 747.9 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.92} 1034.7 765.49 0 0 0.23 0.23 {layer=3 hcenter=true}
T {1.03} 1034.7 783.08 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.81} 1034.7 800.67 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.92} 1034.7 818.26 0 0 0.23 0.23 {layer=3 hcenter=true}
T {1.03} 1034.7 835.85 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.81} 1034.7 853.44 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.92} 1034.7 871.04 0 0 0.23 0.23 {layer=3 hcenter=true}
T {1.03} 1034.7 888.63 0 0 0.23 0.23 {layer=3 hcenter=true}
T {Current with an open switch, nA (<= 50)} 1312 602.17 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
L 2 1104.1 602.17 1104.1 907.22 {}
T {-40 C} 1173.4 619.76 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {0.0} 1173.4 642.35 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.0} 1173.4 659.94 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.0} 1173.4 677.53 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.0} 1173.4 695.12 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.0} 1173.4 712.71 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.0} 1173.4 730.31 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.0} 1173.4 747.9 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.0} 1173.4 765.49 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.0} 1173.4 783.08 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.0} 1173.4 800.67 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.0} 1173.4 818.26 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.0} 1173.4 835.85 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.0} 1173.4 853.44 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.0} 1173.4 871.04 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.0} 1173.4 888.63 0 0 0.23 0.23 {layer=3 hcenter=true}
T {27 C} 1312 619.76 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {0.1} 1312 642.35 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.1} 1312 659.94 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.1} 1312 677.53 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.0} 1312 695.12 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.0} 1312 712.71 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.0} 1312 730.31 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.5} 1312 747.9 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.5} 1312 765.49 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.6} 1312 783.08 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.2} 1312 800.67 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.2} 1312 818.26 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.2} 1312 835.85 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.0} 1312 853.44 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.0} 1312 871.04 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.0} 1312 888.63 0 0 0.23 0.23 {layer=3 hcenter=true}
T {125 C} 1450.7 619.76 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {3.4} 1450.7 642.35 0 0 0.23 0.23 {layer=3 hcenter=true}
T {3.8} 1450.7 659.94 0 0 0.23 0.23 {layer=3 hcenter=true}
T {4.1} 1450.7 677.53 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.6} 1450.7 695.12 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.6} 1450.7 712.71 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.7} 1450.7 730.31 0 0 0.23 0.23 {layer=3 hcenter=true}
T {17.8} 1450.7 747.9 0 0 0.23 0.23 {layer=3 hcenter=true}
T {19.4} 1450.7 765.49 0 0 0.23 0.23 {layer=3 hcenter=true}
T {21.1} 1450.7 783.08 0 0 0.23 0.23 {layer=11 weight=bold hcenter=true}
T {7.9} 1450.7 800.67 0 0 0.23 0.23 {layer=3 hcenter=true}
T {8.6} 1450.7 818.26 0 0 0.23 0.23 {layer=3 hcenter=true}
T {9.4} 1450.7 835.85 0 0 0.23 0.23 {layer=3 hcenter=true}
T {1.4} 1450.7 853.44 0 0 0.23 0.23 {layer=3 hcenter=true}
T {1.5} 1450.7 871.04 0 0 0.23 0.23 {layer=3 hcenter=true}
T {1.6} 1450.7 888.63 0 0 0.23 0.23 {layer=3 hcenter=true}
L 9 580 638.35 1520 638.35 {}
L 2 580 693.12 1520 693.12 {}
L 2 580 745.9 1520 745.9 {}
L 2 580 798.67 1520 798.67 {}
L 2 580 851.44 1520 851.44 {}
L 2 580 904.22 1520 904.22 {}
T {Current over the output voltage, nominal condition} 20 470 0 0 0.27 0.27 {layer=3 weight=bold}
C {values.sym} 550 477 0 0 {name=h1 descr="values: Ctrl click" tclcommand="xsch_values unit 1"}
L 2 98.727 494 98.727 861.22 {}
L 2 115.45 494 115.45 861.22 {}
L 2 132.18 494 132.18 861.22 {}
L 2 148.91 494 148.91 861.22 {}
L 2 182.36 494 182.36 861.22 {}
L 2 199.09 494 199.09 861.22 {}
L 2 215.82 494 215.82 861.22 {}
L 2 232.55 494 232.55 861.22 {}
L 2 266 494 266 861.22 {}
L 2 282.73 494 282.73 861.22 {}
L 2 299.45 494 299.45 861.22 {}
L 2 316.18 494 316.18 861.22 {}
L 2 349.64 494 349.64 861.22 {}
L 2 366.36 494 366.36 861.22 {}
L 2 383.09 494 383.09 861.22 {}
L 2 399.82 494 399.82 861.22 {}
L 2 433.27 494 433.27 861.22 {}
L 2 450 494 450 861.22 {}
L 2 466.73 494 466.73 861.22 {}
L 2 483.45 494 483.45 861.22 {}
L 2 516.91 494 516.91 662.41 {}
L 2 516.91 675 516.91 861.22 {}
L 2 533.64 494 533.64 662.41 {}
L 2 533.64 675 533.64 861.22 {}
L 14 165.64 494 165.64 861.22 {dash=2}
L 14 249.27 494 249.27 861.22 {dash=2}
L 14 332.91 494 332.91 861.22 {dash=2}
L 14 416.55 494 416.55 861.22 {dash=2}
L 14 500.18 494 500.18 861.22 {dash=2}
L 2 82 848.98 542 848.98 {}
L 2 82 836.74 542 836.74 {}
L 2 82 824.5 542 824.5 {}
L 2 82 812.26 542 812.26 {}
L 2 82 787.77 542 787.77 {}
L 2 82 775.53 542 775.53 {}
L 2 82 763.29 542 763.29 {}
L 2 82 751.05 542 751.05 {}
L 2 82 726.57 542 726.57 {}
L 2 82 714.33 542 714.33 {}
L 2 82 702.09 542 702.09 {}
L 2 82 689.85 542 689.85 {}
L 2 82 665.37 510.4 665.37 {}
L 2 538 665.37 542 665.37 {}
L 2 82 653.13 542 653.13 {}
L 2 82 640.89 542 640.89 {}
L 2 82 628.65 542 628.65 {}
L 2 82 604.17 542 604.17 {}
L 2 82 591.92 542 591.92 {}
L 2 82 579.68 542 579.68 {}
L 2 82 567.44 542 567.44 {}
L 2 82 542.96 542 542.96 {}
L 2 82 530.72 542 530.72 {}
L 2 82 518.48 542 518.48 {}
L 2 82 506.24 542 506.24 {}
L 14 82 800.01 542 800.01 {dash=2}
L 14 82 738.81 542 738.81 {dash=2}
L 14 82 677.61 542 677.61 {dash=2}
L 14 82 616.41 542 616.41 {dash=2}
L 14 82 555.2 542 555.2 {dash=2}
T {0} 76 854.12 0 1 0.22 0.22 {layer=3}
T {2} 76 792.92 0 1 0.22 0.22 {layer=3}
T {4} 76 731.72 0 1 0.22 0.22 {layer=3}
T {6} 76 670.52 0 1 0.22 0.22 {layer=3}
T {8} 76 609.31 0 1 0.22 0.22 {layer=3}
T {10} 76 548.11 0 1 0.22 0.22 {layer=3}
T {12} 76 486.91 0 1 0.22 0.22 {layer=3}
T {0} 82 865.22 0 0 0.22 0.22 {layer=3 hcenter=true}
T {0.2} 165.64 865.22 0 0 0.22 0.22 {layer=3 hcenter=true}
T {0.4} 249.27 865.22 0 0 0.22 0.22 {layer=3 hcenter=true}
T {0.6} 332.91 865.22 0 0 0.22 0.22 {layer=3 hcenter=true}
T {0.8} 416.55 865.22 0 0 0.22 0.22 {layer=3 hcenter=true}
T {1} 500.18 865.22 0 0 0.22 0.22 {layer=3 hcenter=true}
B 14 82 494 542 861.22 {fill=false xsch=plot}
T {V} 312 881.22 0 0 0.22 0.22 {layer=3 hcenter=true}
T {uA} 22 677.61 3 0 0.22 0.22 {layer=3 hcenter=true}
P 1 55 81.9979 553.807 278.541 554.553 311.989 554.963 341.252 555.768 378.877 557.603 399.777 559.025 416.495 560.419 433.21 562.126 445.741 563.705 458.267 565.684 466.607 567.346 474.938 569.435 483.262 572.183 487.409 573.909 491.556 575.956 495.701 578.4 499.834 581.329 503.978 585.179 508.133 589.483 512.286 594.603 516.445 600.654 520.608 607.727 524.776 615.9 528.948 625.234 533.121 635.773 537.297 647.546 541.476 660.582 542.524 660.246 538.339 647.195 534.151 635.387 529.962 624.807 525.769 615.426 521.573 607.198 517.373 600.063 513.168 593.944 508.958 588.753 504.749 584.393 500.529 580.474 496.299 577.476 492.08 574.987 487.864 572.907 483.647 571.151 475.244 568.378 466.848 566.272 458.46 564.601 445.896 562.616 433.335 561.033 416.596 559.323 399.86 557.928 378.941 556.505 341.294 554.669 312.011 553.864 278.55 553.453 82.0021 552.707 81.9979 553.807 {fill=full xsch=curve}
T {6.56} 536 662.41 0 1 0.22 0.22 {layer=1 weight=bold}
A 1 542 660.41 2.4 0 360 {fill=full xsch=note}
B 8 20 931.22 252.97 1199.5 {fill=false}
B 8 20 931.22 26 1199.5 {fill=full}
T {What it does} 38 939.22 0 0 0.34 0.34 {layer=8 weight=bold xsch=box}
T {One of the eight equal cells of} 38 966.79 0 0 0.27 0.27 {layer=3}
T {the DAC: a current source} 38 983.92 0 0 0.27 0.27 {layer=3}
T {with a switch.} 38 1001 0 0 0.27 0.27 {layer=3}
T {M1 copies the current that the} 38 1018.2 0 0 0.27 0.27 {layer=3}
T {gate line vb carries. M2 lets it} 38 1035.3 0 0 0.27 0.27 {layer=3}
T {out to iout while on_n is low,} 38 1052.4 0 0 0.27 0.27 {layer=3}
T {and holds it back while on_n} 38 1069.6 0 0 0.27 0.27 {layer=3}
T {is high.} 38 1086.7 0 0 0.27 0.27 {layer=3}
T {A closed M2 has its gate at} 38 1103.8 0 0 0.27 0.27 {layer=3}
T {ground and works as a} 38 1120.9 0 0 0.27 0.27 {layer=3}
T {cascode: the voltage across} 38 1138.1 0 0 0.27 0.27 {layer=3}
T {M1 hardly follows the one at} 38 1155.2 0 0 0.27 0.27 {layer=3}
T {iout.} 38 1172.3 0 0 0.27 0.27 {layer=3}
B 9 266.97 931.22 560.12 1199.5 {fill=false}
B 9 266.97 931.22 272.97 1199.5 {fill=full}
T {Specification and reasons} 284.97 939.22 0 0 0.34 0.34 {layer=9 weight=bold xsch=box}
T {- 10 uA for every cell, the same as the} 284.97 966.79 0 0 0.27 0.27 {layer=3}
T {  bias current.} 284.97 983.92 0 0 0.27 0.27 {layer=3}
T {- M1 at gm/ID near 8 and L 1 um: a} 284.97 1001 0 0 0.27 0.27 {layer=3}
T {  current source shall have a large} 284.97 1018.2 0 0 0.27 0.27 {layer=3}
T {  overdrive, so that a difference in the} 284.97 1035.3 0 0 0.27 0.27 {layer=3}
T {  threshold of two cells changes the} 284.97 1052.4 0 0 0.27 0.27 {layer=3}
T {  current little.} 284.97 1069.6 0 0 0.27 0.27 {layer=3}
T {- M2 as short as the kit allows: a small} 284.97 1086.7 0 0 0.27 0.27 {layer=3}
T {  switch loads iout little; closed it leaves} 284.97 1103.8 0 0 0.27 0.27 {layer=3}
T {  584 mV across M1.} 284.97 1120.9 0 0 0.27 0.27 {layer=3}
B 10 574.12 931.22 862.56 1199.5 {fill=false}
B 10 574.12 931.22 580.12 1199.5 {fill=full}
T {Review notes} 592.12 939.22 0 0 0.34 0.34 {layer=10 weight=bold xsch=box}
T {Look here first:} 592.12 966.79 0 0 0.27 0.27 {layer=10 weight=bold}
T {- Above the largest output voltage in} 592.12 983.92 0 0 0.27 0.27 {layer=3}
T {  the table M1 and M2 leave} 592.12 1001 0 0 0.27 0.27 {layer=3}
T {  saturation, and the current falls.} 592.12 1018.2 0 0 0.27 0.27 {layer=3}
T {Assumed, not shown yet:} 592.12 1035.3 0 0 0.27 0.27 {layer=10 weight=bold}
T {- The gate line comes from an equal} 592.12 1052.4 0 0 0.27 0.27 {layer=3}
T {  cell that carries the bias current} 592.12 1069.6 0 0 0.27 0.27 {layer=3}
T {  through its own closed switch.} 592.12 1086.7 0 0 0.27 0.27 {layer=3}
T {Changed since the last look:} 592.12 1103.8 0 0 0.27 0.27 {layer=10 weight=bold}
T {- none} 592.12 1120.9 0 0 0.27 0.27 {layer=3}
T {Open:} 592.12 1138.1 0 0 0.27 0.27 {layer=10 weight=bold}
T {- none} 592.12 1155.2 0 0 0.27 0.27 {layer=3}
B 11 876.56 931.22 1520 1199.5 {fill=false}
B 11 876.56 931.22 882.56 1199.5 {fill=full}
T {Layout notes} 894.56 939.22 0 0 0.34 0.34 {layer=11 weight=bold xsch=box}
T {What the circuit needs: that all eight copies are alike: draw it once and place it eight times,} 894.56 966.79 0 0 0.27 0.27 {layer=3}
T {never flipped or turned} 894.56 983.92 0 0 0.27 0.27 {layer=3}
T {Matching: none on this sheet: M1 of all eight cells match, see the sheet of the DAC} 894.56 1001 0 0 0.27 0.27 {layer=3}
T {Placement: M1 above M2 in one n-well at VDD; the cells stand side by side in one row, vb} 894.56 1018.2 0 0 0.27 0.27 {layer=3}
T {runs through all of them} 894.56 1035.3 0 0 0.27 0.27 {layer=3}
T {Wiring: iout short and narrow: its capacitance adds up eight times; the node between M1 and} 894.56 1052.4 0 0 0.27 0.27 {layer=3}
T {M2 stays inside the cell} 894.56 1069.6 0 0 0.27 0.27 {layer=3}
T {Wire capacitance already counted: none} 894.56 1086.7 0 0 0.27 0.27 {layer=3}
T {Currents and widths: 10 uA in every line: the narrowest metal carries it} 894.56 1103.8 0 0 0.27 0.27 {layer=3}
T {Shielding: none} 894.56 1120.9 0 0 0.27 0.27 {layer=3}
T {Supplies and wells: n-well at VDD, shared by the row} 894.56 1138.1 0 0 0.27 0.27 {layer=3}
T {Size: none} 894.56 1155.2 0 0 0.27 0.27 {layer=3}
T {Done when: the extracted cell passes this bench} 894.56 1172.3 0 0 0.27 0.27 {layer=3}
B 4 20 1215.5 414.52 1365.5 {fill=false}
T {unit} 34 1225.5 0 0 0.62 0.62 {layer=4 weight=bold xsch=title}
T {Unit cell of the DAC: current source and switch} 34 1264.5 0 0 0.27 0.27 {layer=3}
T {Authors: xschem-schematic-skill, example} 34 1286.5 0 0 0.3 0.3 {layer=4 weight=bold}
T {State: example} 34 1310.5 0 0 0.26 0.26 {layer=10 weight=bold}
T {Drawn 29 Dec 2026. Numbers at the circuit: tt, 27 C, 1.2 V. No} 34 1330.5 0 0 0.22 0.22 {layer=14}
T {layout yet: without its wires.} 34 1344.5 0 0 0.22 0.22 {layer=14}
B 14 430.52 1215.5 1067 1365.5 {fill=false}
T {Last edited} 444.52 1224.5 0 0 0.27 0.27 {layer=14 weight=bold xsch=box}
T {30 Dec 2026, 08:03, by xschem-schematic-skill, example} 562.52 1225.5 0 0 0.24 0.24 {layer=3 weight=bold xsch=edited}
T {Files} 444.52 1246.7 0 0 0.27 0.27 {layer=14 weight=bold xsch=box}
T {cells/unit.sch, drawn by programs/dac3.py; netlist netlists/unit.spice; results} 562.52 1247.7 0 0 0.24 0.24 {layer=3}
T {results/unit.json} 562.52 1263 0 0 0.24 0.24 {layer=3}
T {Run it yourself} 444.52 1284.2 0 0 0.27 0.27 {layer=14 weight=bold xsch=box}
T {start xschem in the project's folder, open tb/tb_unit.sch, press Netlist and Simulate:} 562.52 1285.2 0 0 0.24 0.24 {layer=3}
T {the nominal condition. All conditions: xsch.py simulate unit} 562.52 1300.4 0 0 0.24 0.24 {layer=3}
B 14 1083 1215.5 1520 1365.5 {fill=false}
T {Colours} 1097 1224.5 0 0 0.27 0.27 {layer=14 weight=bold}
B 1 1187 1228.5 1201 1238.5 {fill=full}
T {wires and the names of nets} 1209 1225.5 0 0 0.24 0.24 {layer=3}
B 13 1187 1247.5 1201 1257.5 {fill=full}
T {W / L in um, fingers, equal units m} 1209 1244.5 0 0 0.24 0.24 {layer=3}
B 21 1187 1266.5 1201 1276.5 {fill=full}
T {current of a branch, at its supply or ground} 1209 1263.5 0 0 0.24 0.24 {layer=3}
B 15 1187 1285.5 1201 1295.5 {fill=full}
T {gm/ID, voltages, resistances} 1209 1282.5 0 0 0.24 0.24 {layer=3}
B 11 1187 1304.5 1201 1314.5 {fill=full}
T {for the layout: must be short, must be wide} 1209 1301.5 0 0 0.24 0.24 {layer=3}
B 8 1187 1323.5 1201 1333.5 {fill=false dash=3}
T {dashed frames A, B, C ...: devices that must match} 1209 1320.5 0 0 0.24 0.24 {layer=3}
B 14 20 1379.5 1520 1454 {fill=false xsch=history}
T {History of this sheet} 34 1388.5 0 0 0.27 0.27 {layer=14 weight=bold xsch=history}
T {time: UTC, newest first} 1506 1389.5 0 1 0.22 0.22 {layer=14 xsch=history}
T {30 Dec 2026, 08:03} 34 1413.5 0 0 0.24 0.24 {layer=3 xsch=history}
T {xschem-schematic-skill} 184 1413.5 0 0 0.24 0.24 {layer=4 weight=bold xsch=history}
T {Here the history begins: 2 devices and blocks} 354 1413.5 0 0 0.24 0.24 {layer=3 xsch=history}
T {29 Dec 2026} 34 1430.7 0 0 0.24 0.24 {layer=3 xsch=history}
T {simulation} 184 1430.7 0 0 0.24 0.24 {layer=8 weight=bold xsch=history}
T {Simulated from this drawing, 45 conditions: all 5 limits met} 354 1430.7 0 0 0.24 0.24 {layer=3 xsch=history}
