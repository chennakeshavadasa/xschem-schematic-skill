v {xschem version=3.4.7 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
C {cells/unit.sym} 280 260 0 0 {name=X0}
C {cells/unit.sym} 500 260 0 0 {name=X3[3:0]}
C {cells/unit.sym} 720 260 0 0 {name=X2[1:0]}
C {cells/unit.sym} 940 260 0 0 {name=X1}
C {devices/iopin.sym} 120 100 0 1 {name=p1 lab=VDD}
N 120 100 280 100 {}
N 280 100 500 100 {}
N 500 100 720 100 {}
N 720 100 940 100 {}
N 280 100 280 190 {}
N 500 100 500 190 {}
N 720 100 720 190 {}
N 940 100 940 190 {}
N 190 160 850 160 {}
N 190 160 190 240 {}
N 190 240 210 240 {}
N 410 160 410 240 {}
N 410 240 430 240 {}
N 630 160 630 240 {}
N 630 240 650 240 {}
N 850 160 850 240 {}
N 850 240 870 240 {}
C {devices/iopin.sym} 120 370 0 1 {name=p2 lab=ib}
N 120 370 190 370 {}
N 190 370 280 370 {}
N 280 370 280 330 {}
N 190 370 190 240 {}
N 210 280 210 320 {}
C {devices/gnd.sym} 210 320 0 0 {name=g1 lab=VSS global=false}
N 500 330 500 370 {}
N 500 370 720 370 {}
N 720 370 940 370 {}
N 940 370 1080 370 {}
N 720 330 720 370 {}
N 940 330 940 370 {}
C {devices/iopin.sym} 1080 370 0 0 {name=p3 lab=iout}
C {sg13g2_inv_2.sym} 250 460 0 0 {name=X5[2:0] VDD=VDD VSS=VSS}
C {devices/ipin.sym} 120 460 0 0 {name=p4 lab=code[2:0]}
N 120 460 210 460 {bus=true}
C {devices/iopin.sym} 120 540 0 1 {name=p5 lab=VSS}
N 120 540 210 540 {}
C {devices/gnd.sym} 210 540 0 0 {name=g2 lab=VSS global=false}
N 290 460 840 460 {bus=true}
C {devices/lab_wire.sym} 330 460 0 1 {name=n1 lab=n[2:0] hide_texts=true}
T {@lab} 330 440 0 0 0.27 0.27 {name=n1 layer=1}
C {devices/bus_tap.sym} 400 460 0 0 {name=l1 lab=[2]}
N 410 450 410 280 {}
N 410 280 430 280 {}
C {devices/bus_tap.sym} 620 460 0 0 {name=l2 lab=[1]}
N 630 450 630 280 {}
N 630 280 650 280 {}
C {devices/bus_tap.sym} 840 460 0 0 {name=l3 lab=[0]}
N 850 450 850 280 {}
N 850 280 870 280 {}
T {10.0 uA} 280 81.52 0 0 0.24 0.24 {layer=21 hcenter=true}
T {40.2 uA} 500 81.52 0 0 0.24 0.24 {layer=21 hcenter=true}
T {20.1 uA} 720 81.52 0 0 0.24 0.24 {layer=21 hcenter=true}
T {10.0 uA} 940 81.52 0 0 0.24 0.24 {layer=21 hcenter=true}
T {80.3 uA} 160 81.52 0 0 0.24 0.24 {layer=21 hcenter=true}
T {RECORDED RESULTS} 1240 40 0 0 0.34 0.34 {layer=9 weight=bold xsch=box}
T {146 runs with ngspice 47: 5 corners (tt, ss, ff, sf, fs); temperature -40, 27, 125 C; VDD 1.08, 1.2, 1.32 V; 100 random chips. Models of IHP SG13G2. Schematic level: without} 1240 66 0 0 0.22 0.22 {layer=3}
T {the wires of a layout.} 1240 79.957 0 0 0.22 0.22 {layer=3}
T {Quantity} 1246 101.91 0 0 0.25 0.25 {layer=9 weight=bold}
T {Nominal} 1501.4 101.91 0 0 0.25 0.25 {layer=9 weight=bold}
T {Worst} 1624 101.91 0 0 0.25 0.25 {layer=9 weight=bold}
T {Limit} 1797.7 101.91 0 0 0.25 0.25 {layer=9 weight=bold}
T {Worst at} 1940.8 101.91 0 0 0.25 0.25 {layer=9 weight=bold}
L 9 1240 120.77 2180 120.77 {}
T {Full scale} 1246 124.77 0 0 0.25 0.25 {layer=3}
T {70.3 uA} 1501.4 124.77 0 0 0.25 0.25 {layer=3}
T {70.1 to 71.3 uA} 1624 124.77 0 0 0.25 0.25 {layer=11 weight=bold}
T {66.0 to 74.0 uA} 1797.7 124.77 0 0 0.25 0.25 {layer=3}
T {ff, 125 C, 1.32 V} 1940.8 124.77 0 0 0.25 0.25 {layer=14}
L 2 1240 143.63 2180 143.63 {}
T {Largest error of a step} 1246 147.63 0 0 0.25 0.25 {layer=3}
T {0.158 %} 1501.4 147.63 0 0 0.25 0.25 {layer=3}
T {0.267 %} 1624 147.63 0 0 0.25 0.25 {layer=11 weight=bold}
T {<= 5.00 %} 1797.7 147.63 0 0 0.25 0.25 {layer=3}
T {ss, -40 C, 1.08 V} 1940.8 147.63 0 0 0.25 0.25 {layer=14}
L 2 1240 166.49 2180 166.49 {}
T {Smallest VDS - VDSsat} 1246 170.49 0 0 0.25 0.25 {layer=3}
T {303 mV} 1501.4 170.49 0 0 0.25 0.25 {layer=3}
T {186 mV} 1624 170.49 0 0 0.25 0.25 {layer=11 weight=bold}
T {>= 50.0 mV} 1797.7 170.49 0 0 0.25 0.25 {layer=3}
T {ss, 125 C, 1.08 V} 1940.8 170.49 0 0 0.25 0.25 {layer=14}
L 2 1240 189.35 2180 189.35 {}
T {Step 3 to 4, |mean| + 3 sigma} 1246 193.35 0 0 0.25 0.25 {layer=3}
T {7.33 %} 1624 193.35 0 0 0.25 0.25 {layer=11 weight=bold}
T {<= 50.0 %} 1797.7 193.35 0 0 0.25 0.25 {layer=3}
T {100 random chips, tt, 27 C, 1.2 V} 1940.8 193.35 0 0 0.25 0.25 {layer=14}
L 2 1240 212.21 2180 212.21 {}
T {Every condition} 1240 228.21 0 0 0.27 0.27 {layer=3 weight=bold xsch=conditions}
T {corner} 1246 267.8 0 0 0.23 0.23 {layer=9 weight=bold}
T {tt} 1246 290.4 0 0 0.23 0.23 {layer=3 weight=bold}
T {ss} 1246 343.17 0 0 0.23 0.23 {layer=3 weight=bold}
T {ff} 1246 395.94 0 0 0.23 0.23 {layer=3 weight=bold}
T {sf} 1246 448.72 0 0 0.23 0.23 {layer=3 weight=bold}
T {fs} 1246 501.49 0 0 0.23 0.23 {layer=3 weight=bold}
T {VDD} 1301.5 267.8 0 0 0.23 0.23 {layer=9 weight=bold}
T {1.08 V} 1301.5 290.4 0 0 0.23 0.23 {layer=3}
T {1.2 V} 1301.5 307.99 0 0 0.23 0.23 {layer=3}
T {1.32 V} 1301.5 325.58 0 0 0.23 0.23 {layer=3}
T {1.08 V} 1301.5 343.17 0 0 0.23 0.23 {layer=3}
T {1.2 V} 1301.5 360.76 0 0 0.23 0.23 {layer=3}
T {1.32 V} 1301.5 378.35 0 0 0.23 0.23 {layer=3}
T {1.08 V} 1301.5 395.94 0 0 0.23 0.23 {layer=3}
T {1.2 V} 1301.5 413.53 0 0 0.23 0.23 {layer=3}
T {1.32 V} 1301.5 431.13 0 0 0.23 0.23 {layer=3}
T {1.08 V} 1301.5 448.72 0 0 0.23 0.23 {layer=3}
T {1.2 V} 1301.5 466.31 0 0 0.23 0.23 {layer=3}
T {1.32 V} 1301.5 483.9 0 0 0.23 0.23 {layer=3}
T {1.08 V} 1301.5 501.49 0 0 0.23 0.23 {layer=3}
T {1.2 V} 1301.5 519.08 0 0 0.23 0.23 {layer=3}
T {1.32 V} 1301.5 536.67 0 0 0.23 0.23 {layer=3}
T {Full scale, uA (66 to 74)} 1486.8 250.21 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
L 2 1348.1 250.21 1348.1 555.26 {}
T {-40 C} 1394.3 267.8 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {70.1} 1394.3 290.4 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.3} 1394.3 307.99 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.6} 1394.3 325.58 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.1} 1394.3 343.17 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.1} 1394.3 360.76 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.3} 1394.3 378.35 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.3} 1394.3 395.94 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.6} 1394.3 413.53 0 0 0.23 0.23 {layer=3 hcenter=true}
T {71.1} 1394.3 431.13 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.2} 1394.3 448.72 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.4} 1394.3 466.31 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.8} 1394.3 483.9 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.1} 1394.3 501.49 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.2} 1394.3 519.08 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.4} 1394.3 536.67 0 0 0.23 0.23 {layer=3 hcenter=true}
T {27 C} 1486.8 267.8 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {70.1} 1486.8 290.4 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.3} 1486.8 307.99 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.7} 1486.8 325.58 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.1} 1486.8 343.17 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.1} 1486.8 360.76 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.3} 1486.8 378.35 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.3} 1486.8 395.94 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.7} 1486.8 413.53 0 0 0.23 0.23 {layer=3 hcenter=true}
T {71.1} 1486.8 431.13 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.2} 1486.8 448.72 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.5} 1486.8 466.31 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.9} 1486.8 483.9 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.1} 1486.8 501.49 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.2} 1486.8 519.08 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.5} 1486.8 536.67 0 0 0.23 0.23 {layer=3 hcenter=true}
T {125 C} 1579.2 267.8 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {70.3} 1579.2 290.4 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.6} 1579.2 307.99 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.9} 1579.2 325.58 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.1} 1579.2 343.17 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.2} 1579.2 360.76 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.5} 1579.2 378.35 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.6} 1579.2 395.94 0 0 0.23 0.23 {layer=3 hcenter=true}
T {71.0} 1579.2 413.53 0 0 0.23 0.23 {layer=3 hcenter=true}
T {71.3} 1579.2 431.13 0 0 0.23 0.23 {layer=11 weight=bold hcenter=true}
T {70.4} 1579.2 448.72 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.8} 1579.2 466.31 0 0 0.23 0.23 {layer=3 hcenter=true}
T {71.1} 1579.2 483.9 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.2} 1579.2 501.49 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.4} 1579.2 519.08 0 0 0.23 0.23 {layer=3 hcenter=true}
T {70.7} 1579.2 536.67 0 0 0.23 0.23 {layer=3 hcenter=true}
T {Largest error of a step, % (<= 5)} 1764.1 250.21 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
L 2 1625.4 250.21 1625.4 555.26 {}
T {-40 C} 1671.6 267.8 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {0.24} 1671.6 290.4 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.18} 1671.6 307.99 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.15} 1671.6 325.58 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.27} 1671.6 343.17 0 0 0.23 0.23 {layer=11 weight=bold hcenter=true}
T {0.19} 1671.6 360.76 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.15} 1671.6 378.35 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.23} 1671.6 395.94 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.18} 1671.6 413.53 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.15} 1671.6 431.13 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.23} 1671.6 448.72 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.18} 1671.6 466.31 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.15} 1671.6 483.9 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.25} 1671.6 501.49 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.19} 1671.6 519.08 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.15} 1671.6 536.67 0 0 0.23 0.23 {layer=3 hcenter=true}
T {27 C} 1764.1 267.8 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {0.21} 1764.1 290.4 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.16} 1764.1 307.99 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.13} 1764.1 325.58 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.23} 1764.1 343.17 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.16} 1764.1 360.76 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.13} 1764.1 378.35 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.21} 1764.1 395.94 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.16} 1764.1 413.53 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.13} 1764.1 431.13 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.21} 1764.1 448.72 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.16} 1764.1 466.31 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.13} 1764.1 483.9 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.22} 1764.1 501.49 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.16} 1764.1 519.08 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.13} 1764.1 536.67 0 0 0.23 0.23 {layer=3 hcenter=true}
T {125 C} 1856.5 267.8 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {0.20} 1856.5 290.4 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.14} 1856.5 307.99 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.11} 1856.5 325.58 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.20} 1856.5 343.17 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.14} 1856.5 360.76 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.11} 1856.5 378.35 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.23} 1856.5 395.94 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.15} 1856.5 413.53 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.10} 1856.5 431.13 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.21} 1856.5 448.72 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.15} 1856.5 466.31 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.11} 1856.5 483.9 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.20} 1856.5 501.49 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.14} 1856.5 519.08 0 0 0.23 0.23 {layer=3 hcenter=true}
T {0.11} 1856.5 536.67 0 0 0.23 0.23 {layer=3 hcenter=true}
T {Smallest VDS - VDSsat, mV (>= 50)} 2041.4 250.21 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
L 2 1902.7 250.21 1902.7 555.26 {}
T {-40 C} 1948.9 267.8 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {248} 1948.9 290.4 0 0 0.23 0.23 {layer=3 hcenter=true}
T {327} 1948.9 307.99 0 0 0.23 0.23 {layer=3 hcenter=true}
T {364} 1948.9 325.58 0 0 0.23 0.23 {layer=3 hcenter=true}
T {198} 1948.9 343.17 0 0 0.23 0.23 {layer=3 hcenter=true}
T {295} 1948.9 360.76 0 0 0.23 0.23 {layer=3 hcenter=true}
T {373} 1948.9 378.35 0 0 0.23 0.23 {layer=3 hcenter=true}
T {279} 1948.9 395.94 0 0 0.23 0.23 {layer=3 hcenter=true}
T {317} 1948.9 413.53 0 0 0.23 0.23 {layer=3 hcenter=true}
T {331} 1948.9 431.13 0 0 0.23 0.23 {layer=3 hcenter=true}
T {267} 1948.9 448.72 0 0 0.23 0.23 {layer=3 hcenter=true}
T {326} 1948.9 466.31 0 0 0.23 0.23 {layer=3 hcenter=true}
T {349} 1948.9 483.9 0 0 0.23 0.23 {layer=3 hcenter=true}
T {224} 1948.9 501.49 0 0 0.23 0.23 {layer=3 hcenter=true}
T {315} 1948.9 519.08 0 0 0.23 0.23 {layer=3 hcenter=true}
T {373} 1948.9 536.67 0 0 0.23 0.23 {layer=3 hcenter=true}
T {27 C} 2041.4 267.8 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {239} 2041.4 290.4 0 0 0.23 0.23 {layer=3 hcenter=true}
T {303} 2041.4 307.99 0 0 0.23 0.23 {layer=3 hcenter=true}
T {330} 2041.4 325.58 0 0 0.23 0.23 {layer=3 hcenter=true}
T {189} 2041.4 343.17 0 0 0.23 0.23 {layer=3 hcenter=true}
T {282} 2041.4 360.76 0 0 0.23 0.23 {layer=3 hcenter=true}
T {347} 2041.4 378.35 0 0 0.23 0.23 {layer=3 hcenter=true}
T {256} 2041.4 395.94 0 0 0.23 0.23 {layer=3 hcenter=true}
T {283} 2041.4 413.53 0 0 0.23 0.23 {layer=3 hcenter=true}
T {293} 2041.4 431.13 0 0 0.23 0.23 {layer=3 hcenter=true}
T {253} 2041.4 448.72 0 0 0.23 0.23 {layer=3 hcenter=true}
T {296} 2041.4 466.31 0 0 0.23 0.23 {layer=3 hcenter=true}
T {313} 2041.4 483.9 0 0 0.23 0.23 {layer=3 hcenter=true}
T {216} 2041.4 501.49 0 0 0.23 0.23 {layer=3 hcenter=true}
T {298} 2041.4 519.08 0 0 0.23 0.23 {layer=3 hcenter=true}
T {342} 2041.4 536.67 0 0 0.23 0.23 {layer=3 hcenter=true}
T {125 C} 2133.8 267.8 0 0 0.23 0.23 {layer=9 weight=bold hcenter=true}
T {216} 2133.8 290.4 0 0 0.23 0.23 {layer=3 hcenter=true}
T {249} 2133.8 307.99 0 0 0.23 0.23 {layer=3 hcenter=true}
T {263} 2133.8 325.58 0 0 0.23 0.23 {layer=3 hcenter=true}
T {186} 2133.8 343.17 0 0 0.23 0.23 {layer=11 weight=bold hcenter=true}
T {258} 2133.8 360.76 0 0 0.23 0.23 {layer=3 hcenter=true}
T {294} 2133.8 378.35 0 0 0.23 0.23 {layer=3 hcenter=true}
T {202} 2133.8 395.94 0 0 0.23 0.23 {layer=3 hcenter=true}
T {216} 2133.8 413.53 0 0 0.23 0.23 {layer=3 hcenter=true}
T {222} 2133.8 431.13 0 0 0.23 0.23 {layer=3 hcenter=true}
T {213} 2133.8 448.72 0 0 0.23 0.23 {layer=3 hcenter=true}
T {234} 2133.8 466.31 0 0 0.23 0.23 {layer=3 hcenter=true}
T {243} 2133.8 483.9 0 0 0.23 0.23 {layer=3 hcenter=true}
T {206} 2133.8 501.49 0 0 0.23 0.23 {layer=3 hcenter=true}
T {258} 2133.8 519.08 0 0 0.23 0.23 {layer=3 hcenter=true}
T {280} 2133.8 536.67 0 0 0.23 0.23 {layer=3 hcenter=true}
L 9 1240 286.4 2180 286.4 {}
L 2 1240 341.17 2180 341.17 {}
L 2 1240 393.94 2180 393.94 {}
L 2 1240 446.72 2180 446.72 {}
L 2 1240 499.49 2180 499.49 {}
L 2 1240 552.26 2180 552.26 {}
T {All eight codes, nominal condition} 20 600 0 0 0.27 0.27 {layer=3 weight=bold}
L 14 94 630 94 801.26 {dash=4}
T {0 ns} 94 804.26 0 0 0.22 0.22 {layer=14 hcenter=true}
L 14 371 630 371 801.26 {dash=4}
T {100 ns} 371 804.26 0 0 0.22 0.22 {layer=14 hcenter=true}
L 14 648 630 648 801.26 {dash=4}
T {200 ns} 648 804.26 0 0 0.22 0.22 {layer=14 hcenter=true}
L 14 925 630 925 801.26 {dash=4}
T {300 ns} 925 804.26 0 0 0.22 0.22 {layer=14 hcenter=true}
L 14 1202 630 1202 801.26 {dash=4}
T {400 ns} 1202 804.26 0 0 0.22 0.22 {layer=14 hcenter=true}
L 2 94 667.68 1202 667.68 {}
L 10 94 636.85 648 636.85 {}
L 10 648 636.85 648.28 667.68 {}
L 10 648.28 667.68 1202 667.68 {}
T {code[2]} 88 645.17 0 1 0.22 0.22 {layer=10 weight=bold}
L 2 94 710.49 1202 710.49 {}
L 10 94 679.67 371 679.67 {}
L 10 371 679.67 371.3 710.49 {}
L 10 371.3 710.49 648 710.49 {}
L 10 648 710.49 648.28 679.67 {}
L 10 648.28 679.67 925 679.67 {}
L 10 925 679.67 925.28 710.49 {}
L 10 925.28 710.49 1202 710.49 {}
T {code[1]} 88 687.99 0 1 0.22 0.22 {layer=10 weight=bold}
L 2 94 753.31 1202 753.31 {}
L 10 94 722.48 232.5 722.48 {}
L 10 232.5 722.48 232.78 753.31 {}
L 10 232.78 753.31 371 753.31 {}
L 10 371 753.31 371.28 722.48 {}
L 10 371.28 722.48 509.5 722.48 {}
L 10 509.5 722.48 509.8 753.31 {}
L 10 509.8 753.31 648 753.31 {}
L 10 648 753.31 648.28 722.48 {}
L 10 648.28 722.48 786.5 722.48 {}
L 10 786.5 722.48 786.8 753.31 {}
L 10 786.8 753.31 925 753.31 {}
L 10 925 753.31 925.28 722.48 {}
L 10 925.28 722.48 1063.5 722.48 {}
L 10 1063.5 722.48 1063.8 753.31 {}
L 10 1063.8 753.31 1202 753.31 {}
T {code[0]} 88 730.8 0 1 0.22 0.22 {layer=10 weight=bold}
L 2 94 796.13 1202 796.13 {}
L 1 94 769.02 232.78 768.93 {}
L 1 232.78 768.93 235.35 770.51 {}
L 1 235.35 770.51 238.12 771.89 {}
L 1 238.12 771.89 240.33 772.57 {}
L 1 240.33 772.57 244.21 773.19 {}
L 1 244.21 773.19 249.2 773.43 {}
L 1 249.2 773.43 286.87 772.94 {}
L 1 286.87 772.94 371.18 772.89 {}
L 1 371.18 772.89 371.41 772.33 {}
L 1 371.41 772.33 374.73 774.28 {}
L 1 374.73 774.28 377.5 775.58 {}
L 1 377.5 775.58 381.93 776.65 {}
L 1 381.93 776.65 385.81 777.02 {}
L 1 385.81 777.02 393.01 777.16 {}
L 1 393.01 777.16 424.59 776.81 {}
L 1 424.59 776.81 509.8 776.67 {}
L 1 509.8 776.67 514.02 778.91 {}
L 1 514.02 778.91 517.34 779.94 {}
L 1 517.34 779.94 521.77 780.6 {}
L 1 521.77 780.6 527.87 780.89 {}
L 1 527.87 780.89 572.19 780.65 {}
L 1 572.19 780.65 648.18 780.68 {}
L 1 648.18 780.68 648.41 778.92 {}
L 1 648.41 778.92 653.36 781.88 {}
L 1 653.36 781.88 656.69 783.17 {}
L 1 656.69 783.17 661.12 784.07 {}
L 1 661.12 784.07 667.77 784.56 {}
L 1 667.77 784.56 786.8 784.42 {}
L 1 786.8 784.42 789.91 785.99 {}
L 1 789.91 785.99 792.68 786.94 {}
L 1 792.68 786.94 794.9 787.45 {}
L 1 794.9 787.45 799.33 788.04 {}
L 1 799.33 788.04 805.42 788.37 {}
L 1 805.42 788.37 925.18 788.38 {}
L 1 925.18 788.38 925.41 787.77 {}
L 1 925.41 787.77 929.28 789.73 {}
L 1 929.28 789.73 933.71 791.02 {}
L 1 933.71 791.02 939.25 791.78 {}
L 1 939.25 791.78 945.9 792.13 {}
L 1 945.9 792.13 961.41 792.27 {}
L 1 961.41 792.27 1063.8 792.17 {}
L 1 1063.8 792.17 1065.8 793.15 {}
L 1 1065.8 793.15 1068.6 794.12 {}
L 1 1068.6 794.12 1071.3 794.77 {}
L 1 1071.3 794.77 1076.9 795.51 {}
L 1 1076.9 795.51 1084.6 795.92 {}
L 1 1084.6 795.92 1104.6 796.11 {}
L 1 1104.6 796.11 1202 796.13 {}
T {iout} 88 773.62 0 1 0.22 0.22 {layer=1 weight=bold}
T {Step from code 3 to 4 of 100 random chips} 1240 569.26 0 0 0.27 0.27 {layer=3 weight=bold}
L 2 1302 779.26 2172 779.26 {}
T {0} 1296 772.17 0 1 0.22 0.22 {layer=3}
L 2 1302 732.76 2172 732.76 {}
T {5} 1296 725.67 0 1 0.22 0.22 {layer=3}
L 2 1302 686.26 2172 686.26 {}
T {10} 1296 679.17 0 1 0.22 0.22 {layer=3}
L 2 1302 639.76 2172 639.76 {}
T {15} 1296 632.67 0 1 0.22 0.22 {layer=3}
L 2 1302 593.26 2172 593.26 {}
T {20} 1296 586.17 0 1 0.22 0.22 {layer=3}
L 2 1374.5 593.26 1374.5 779.26 {}
T {-10} 1374.5 783.26 0 0 0.22 0.22 {layer=3 hcenter=true}
L 2 1555.8 593.26 1555.8 779.26 {}
T {-5} 1555.8 783.26 0 0 0.22 0.22 {layer=3 hcenter=true}
L 2 1737 593.26 1737 779.26 {}
T {0} 1737 783.26 0 0 0.22 0.22 {layer=3 hcenter=true}
L 2 1918.2 593.26 1918.2 779.26 {}
T {5} 1918.2 783.26 0 0 0.22 0.22 {layer=3 hcenter=true}
L 2 2099.5 593.26 2099.5 779.26 {}
T {10} 2099.5 783.26 0 0 0.22 0.22 {layer=3 hcenter=true}
B 14 1302 593.26 2172 779.26 {fill=false xsch=plot}
T {% above the average step} 1737 799.26 0 0 0.22 0.22 {layer=3 hcenter=true}
T {chips} 1242 686.26 3 0 0.22 0.22 {layer=3 hcenter=true}
B 21 1520.5 769.96 1554.8 779.26 {fill=full xsch=bar}
B 21 1556.8 742.06 1591 779.26 {fill=full xsch=bar}
B 21 1593 723.46 1627.2 779.26 {fill=full xsch=bar}
B 21 1629.2 686.26 1663.5 779.26 {fill=full xsch=bar}
B 21 1665.5 630.46 1699.8 779.26 {fill=full xsch=bar}
B 21 1701.8 611.86 1736 779.26 {fill=full xsch=bar}
B 21 1738 639.76 1772.2 779.26 {fill=full xsch=bar}
B 21 1774.2 649.06 1808.5 779.26 {fill=full xsch=bar}
B 21 1810.5 723.46 1844.8 779.26 {fill=full xsch=bar}
B 21 1846.8 714.16 1881 779.26 {fill=full xsch=bar}
B 21 1919.2 769.96 1953.5 779.26 {fill=full xsch=bar}
B 21 1955.5 769.96 1989.8 779.26 {fill=full xsch=bar}
B 21 1991.8 769.96 2026 779.26 {fill=full xsch=bar}
B 8 20 837.18 423.95 1019.8 {fill=false}
B 8 20 837.18 26 1019.8 {fill=full}
T {What it does} 38 845.18 0 0 0.34 0.34 {layer=8 weight=bold xsch=box}
T {Turns a number of three bits into a current: 10 uA out of} 38 872.75 0 0 0.27 0.27 {layer=3}
T {iout for every step.} 38 889.88 0 0 0.27 0.27 {layer=3}
T {Eight equal cells carry the bias current. X0 sets the gate} 38 907.01 0 0 0.27 0.27 {layer=3}
T {line: it is a mirror with a closed switch like the others.} 38 924.14 0 0 0.27 0.27 {layer=3}
T {The bit 2 lets the four cells of X3 out to iout, the bit 1 the} 38 941.27 0 0 0.27 0.27 {layer=3}
T {two cells of X2, the bit 0 the cell X1.} 38 958.4 0 0 0.27 0.27 {layer=3}
T {The three inverters X5 close a switch when its bit is} 38 975.53 0 0 0.27 0.27 {layer=3}
T {high.} 38 992.65 0 0 0.27 0.27 {layer=3}
B 9 437.95 837.18 809.14 1019.8 {fill=false}
B 9 437.95 837.18 443.95 1019.8 {fill=full}
T {Specification and reasons} 455.95 845.18 0 0 0.34 0.34 {layer=9 weight=bold xsch=box}
T {- Steps equal to a half step: a difference between} 455.95 872.75 0 0 0.27 0.27 {layer=3}
T {  two cells is what makes them unequal, so all cells} 455.95 889.88 0 0 0.27 0.27 {layer=3}
T {  are one drawing, X3[3:0] is four of them.} 455.95 907.01 0 0 0.27 0.27 {layer=3}
T {- The hardest step is the one from 3 to 4: three} 455.95 924.14 0 0 0.27 0.27 {layer=3}
T {  cells go off, four others come on.} 455.95 941.27 0 0 0.27 0.27 {layer=3}
T {- Load 5 kOhm to ground: up to 0.35 V at iout,} 455.95 958.4 0 0 0.27 0.27 {layer=3}
T {  below the largest output voltage of the cell.} 455.95 975.53 0 0 0.27 0.27 {layer=3}
B 10 823.14 837.18 1445.4 1019.8 {fill=false}
B 10 823.14 837.18 829.14 1019.8 {fill=full}
T {Review notes} 841.14 845.18 0 0 0.34 0.34 {layer=10 weight=bold xsch=box}
T {Look here first:} 841.14 872.75 0 0 0.27 0.27 {layer=10 weight=bold}
T {- The spread of the step from 3 to 4: 7.3 % of a step for three standard deviations.} 841.14 889.88 0 0 0.27 0.27 {layer=3}
T {Assumed, not shown yet:} 841.14 907.01 0 0 0.27 0.27 {layer=10 weight=bold}
T {- The bias current is drawn out of ib by a block that is not drawn here.} 841.14 924.14 0 0 0.27 0.27 {layer=3}
T {Changed since the last look:} 841.14 941.27 0 0 0.27 0.27 {layer=10 weight=bold}
T {- none} 841.14 958.4 0 0 0.27 0.27 {layer=3}
T {Open:} 841.14 975.53 0 0 0.27 0.27 {layer=10 weight=bold}
T {- How long the output needs after a step, and how high it jumps, is not measured.} 841.14 992.65 0 0 0.27 0.27 {layer=3}
B 11 1459.4 837.18 2180 1019.8 {fill=false}
B 11 1459.4 837.18 1465.4 1019.8 {fill=full}
T {Layout notes} 1477.4 845.18 0 0 0.34 0.34 {layer=11 weight=bold xsch=box}
T {Matching: all eight cells, X0 to X3, alike: one row, same direction, a dummy at both ends} 1477.4 872.75 0 0 0.27 0.27 {layer=3}
T {Placement: X0 in the middle, the cells of X3 and X2 on both sides of it, so that a slope across the row} 1477.4 889.88 0 0 0.27 0.27 {layer=3}
T {acts on all groups alike} 1477.4 907.01 0 0 0.27 0.27 {layer=3}
T {Wiring: the gate line without current in it; iout away from the bits} 1477.4 924.14 0 0 0.27 0.27 {layer=3}
T {Wire capacitance already counted: none} 1477.4 941.27 0 0 0.27 0.27 {layer=3}
T {Shielding: none} 1477.4 958.4 0 0 0.27 0.27 {layer=3}
T {Supplies and wells: one n-well at VDD} 1477.4 975.53 0 0 0.27 0.27 {layer=3}
T {Size: eight cells of 4.4 um x 1 um and their switches, about 100 um2 with the wells, an estimate} 1477.4 992.65 0 0 0.27 0.27 {layer=3}
B 4 20 1035.8 414.52 1185.8 {fill=false}
T {dac3} 34 1045.8 0 0 0.62 0.62 {layer=4 weight=bold xsch=title}
T {Current DAC with three bits} 34 1084.8 0 0 0.27 0.27 {layer=3}
T {Authors: xschem-schematic-skill, example} 34 1106.8 0 0 0.3 0.3 {layer=4 weight=bold}
T {State: example} 34 1130.8 0 0 0.26 0.26 {layer=10 weight=bold}
T {Drawn 29 Dec 2026. Numbers at the circuit: tt, 27 C, 1.2 V. No} 34 1150.8 0 0 0.22 0.22 {layer=14}
T {layout yet: without its wires.} 34 1164.8 0 0 0.22 0.22 {layer=14}
B 14 430.52 1035.8 1727 1185.8 {fill=false}
T {Files} 444.52 1044.8 0 0 0.27 0.27 {layer=14 weight=bold xsch=box}
T {cells/dac3.sch, drawn by programs/dac3.py; netlist netlists/dac3.spice; results results/dac3.json} 562.52 1045.8 0 0 0.24 0.24 {layer=3}
T {Run it yourself} 444.52 1067 0 0 0.27 0.27 {layer=14 weight=bold xsch=box}
T {start xschem in the project's folder, open tb/tb_dac3.sch, press Netlist and Simulate: the nominal condition. All conditions: xsch.py simulate dac3} 562.52 1068 0 0 0.24 0.24 {layer=3}
B 14 1743 1035.8 2180 1185.8 {fill=false}
T {Colours} 1757 1044.8 0 0 0.27 0.27 {layer=14 weight=bold}
B 1 1847 1048.8 1861 1058.8 {fill=full}
T {wires and the names of nets} 1869 1045.8 0 0 0.24 0.24 {layer=3}
B 13 1847 1067.8 1861 1077.8 {fill=full}
T {W / L in um, fingers, equal units m} 1869 1064.8 0 0 0.24 0.24 {layer=3}
B 21 1847 1086.8 1861 1096.8 {fill=full}
T {current of a branch, at its supply or ground} 1869 1083.8 0 0 0.24 0.24 {layer=3}
B 15 1847 1105.8 1861 1115.8 {fill=full}
T {gm/ID, voltages, resistances} 1869 1102.8 0 0 0.24 0.24 {layer=3}
B 11 1847 1124.8 1861 1134.8 {fill=full}
T {for the layout: must be short, must be wide} 1869 1121.8 0 0 0.24 0.24 {layer=3}
B 8 1847 1143.8 1861 1153.8 {fill=false dash=3}
T {dashed frames A, B, C ...: devices that must match} 1869 1140.8 0 0 0.24 0.24 {layer=3}
B 8 201 185 1020.6 341.5 {fill=false dash=6}
T {A: eight equal cells} 281 171.52 0 0 0.24 0.24 {layer=8 weight=bold}
