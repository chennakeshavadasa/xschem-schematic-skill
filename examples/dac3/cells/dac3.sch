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
C {values.sym} 1210 607 0 0 {name=h1 descr="values: Ctrl click" tclcommand="xsch_values dac3 1"}
T {0.400} 1171.7 759.92 0 0 0.22 0.22 {layer=1}
T {0} 1171.7 789.03 0 0 0.22 0.22 {layer=1}
L 2 147.58 630 147.58 801.26 {}
L 2 201.17 630 201.17 801.26 {}
L 2 254.75 630 254.75 801.26 {}
L 2 308.33 630 308.33 801.26 {}
L 2 415.5 630 415.5 801.26 {}
L 2 469.08 630 469.08 801.26 {}
L 2 522.66 630 522.66 801.26 {}
L 2 576.24 630 576.24 801.26 {}
L 2 683.41 630 683.41 801.26 {}
L 2 736.99 630 736.99 801.26 {}
L 2 790.58 630 790.58 801.26 {}
L 2 844.16 630 844.16 801.26 {}
L 2 951.32 630 951.32 801.26 {}
L 2 1004.9 630 1004.9 801.26 {}
L 2 1058.5 630 1058.5 801.26 {}
L 2 1112.1 630 1112.1 801.26 {}
L 14 361.91 630 361.91 801.26 {dash=2}
L 14 629.83 630 629.83 801.26 {dash=2}
L 14 897.74 630 897.74 801.26 {dash=2}
L 2 94 667.68 1165.7 667.68 {}
L 2 94 710.49 1165.7 710.49 {}
L 2 94 753.31 1165.7 753.31 {}
L 2 94 796.13 1165.7 796.13 {}
L 14 94 801.26 1165.7 801.26 {}
T {0 ns} 94 804.26 0 0 0.22 0.22 {layer=3 hcenter=true}
T {100 ns} 361.91 804.26 0 0 0.22 0.22 {layer=3 hcenter=true}
T {200 ns} 629.83 804.26 0 0 0.22 0.22 {layer=3 hcenter=true}
T {300 ns} 897.74 804.26 0 0 0.22 0.22 {layer=3 hcenter=true}
T {400 ns} 1165.7 804.26 0 0 0.22 0.22 {layer=3 hcenter=true}
P 10 9 94 639.113 629.282 639.113 629.55 668.228 1165.65 668.228 1165.65 667.128 630.64 667.128 630.372 638.013 94 638.013 94 639.113 {fill=full xsch=curve}
P 10 17 94 681.929 361.369 681.929 361.656 711.044 630.372 711.044 630.64 681.929 897.196 681.929 897.464 711.044 1165.65 711.044 1165.65 709.944 898.554 709.944 898.286 680.829 629.55 680.829 629.282 709.944 362.745 709.944 362.458 680.829 94 680.829 94 681.929 {fill=full xsch=curve}
P 10 33 94 724.745 227.412 724.745 227.68 753.86 362.459 753.86 362.726 724.745 495.326 724.745 495.612 753.86 630.372 753.86 630.64 724.745 763.239 724.745 763.526 753.86 898.286 753.86 898.554 724.745 1031.15 724.745 1031.42 753.86 1165.65 753.86 1165.65 752.76 1032.51 752.76 1032.24 723.645 897.464 723.645 897.196 752.76 764.615 752.76 764.329 723.645 629.55 723.645 629.282 752.76 496.702 752.76 496.415 723.645 361.637 723.645 361.369 752.76 228.77 752.76 228.502 723.645 94 723.645 94 724.745 {fill=full xsch=curve}
P 1 99 94.0004 771.079 228.072 770.99 230.447 772.418 233.188 773.752 235.41 774.417 239.227 775.015 244.096 775.24 280.545 774.779 362.453 774.732 362.576 774.44 365.268 775.984 368.02 777.242 372.396 778.272 376.205 778.633 383.2 778.759 413.748 778.434 496.023 778.299 500.03 780.377 503.332 781.373 507.686 782.011 513.622 782.284 556.501 782.058 630.482 782.086 630.659 780.77 634.776 783.171 638.077 784.419 642.442 785.282 648.926 785.752 763.943 785.618 766.872 787.063 769.613 787.981 771.808 788.472 776.141 789.039 782.071 789.347 898.291 789.357 898.433 788.993 901.684 790.596 906.057 791.841 911.477 792.569 917.941 792.903 932.958 793.037 1031.84 792.943 1033.72 793.827 1036.46 794.759 1039.19 795.388 1044.6 796.091 1052.13 796.482 1071.43 796.664 1165.65 796.676 1165.65 795.576 1071.44 795.564 1052.16 795.382 1044.7 794.994 1039.38 794.304 1036.76 793.7 1034.14 792.806 1032.09 791.843 932.963 791.937 917.974 791.803 911.578 791.473 906.282 790.761 902.081 789.566 897.842 787.475 897.538 788.256 782.099 788.247 776.241 787.942 772 787.388 769.909 786.92 767.292 786.043 764.199 784.517 648.965 784.652 642.589 784.19 638.381 783.358 635.251 782.175 629.788 778.989 629.52 780.986 556.498 780.958 513.644 781.184 507.792 780.915 503.572 780.296 500.445 779.354 496.291 777.198 413.741 777.334 383.204 777.659 376.267 777.534 372.575 777.184 368.378 776.197 365.771 775.004 362.044 772.867 361.722 773.632 280.538 773.679 244.114 774.14 239.338 773.919 235.654 773.342 233.589 772.724 230.972 771.45 228.377 769.89 93.9996 769.979 94.0004 771.079 {fill=full xsch=curve}
T {code[2]} 88 646.03 0 1 0.22 0.22 {layer=10 weight=bold}
T {code[1]} 88 688.84 0 1 0.22 0.22 {layer=10 weight=bold}
T {code[0]} 88 731.66 0 1 0.22 0.22 {layer=10 weight=bold}
T {iout} 88 774.48 0 1 0.22 0.22 {layer=1 weight=bold}
T {Step from code 3 to 4 of 100 random chips} 1240 569.26 0 0 0.27 0.27 {layer=3 weight=bold}
L 2 1338.2 593.26 1338.2 779.26 {}
L 2 1410.8 593.26 1410.8 779.26 {}
L 2 1447 593.26 1447 779.26 {}
L 2 1483.2 593.26 1483.2 779.26 {}
L 2 1519.5 593.26 1519.5 779.26 {}
L 2 1592 593.26 1592 779.26 {}
L 2 1628.2 593.26 1628.2 779.26 {}
L 2 1664.5 593.26 1664.5 779.26 {}
L 2 1700.8 593.26 1700.8 779.26 {}
L 2 1773.2 593.26 1773.2 779.26 {}
L 2 1809.5 593.26 1809.5 779.26 {}
L 2 1845.8 593.26 1845.8 779.26 {}
L 2 1882 593.26 1882 779.26 {}
L 2 1954.5 593.26 1954.5 779.26 {}
L 2 1990.8 593.26 1990.8 779.26 {}
L 2 2027 593.26 2027 779.26 {}
L 2 2063.2 593.26 2063.2 779.26 {}
L 2 2135.8 593.26 2135.8 779.26 {}
L 14 1374.5 593.26 1374.5 779.26 {dash=2}
L 14 1555.8 593.26 1555.8 779.26 {dash=2}
L 14 1737 593.26 1737 779.26 {dash=2}
L 14 1918.2 593.26 1918.2 779.26 {dash=2}
L 14 2099.5 593.26 2099.5 779.26 {dash=2}
L 2 1302 769.96 2172 769.96 {}
L 2 1302 760.66 2172 760.66 {}
L 2 1302 751.36 2172 751.36 {}
L 2 1302 742.06 2172 742.06 {}
L 2 1302 723.46 2172 723.46 {}
L 2 1302 714.16 2172 714.16 {}
L 2 1302 704.86 2172 704.86 {}
L 2 1302 695.56 2172 695.56 {}
L 2 1302 676.96 2172 676.96 {}
L 2 1302 667.66 2172 667.66 {}
L 2 1302 658.36 2172 658.36 {}
L 2 1302 649.06 2172 649.06 {}
L 2 1302 630.46 2172 630.46 {}
L 2 1302 621.16 2172 621.16 {}
L 2 1302 611.86 2172 611.86 {}
L 2 1302 602.56 2172 602.56 {}
L 14 1302 732.76 2172 732.76 {dash=2}
L 14 1302 686.26 2172 686.26 {dash=2}
L 14 1302 639.76 2172 639.76 {dash=2}
T {0} 1296 772.17 0 1 0.22 0.22 {layer=3}
T {5} 1296 725.67 0 1 0.22 0.22 {layer=3}
T {10} 1296 679.17 0 1 0.22 0.22 {layer=3}
T {15} 1296 632.67 0 1 0.22 0.22 {layer=3}
T {20} 1296 586.17 0 1 0.22 0.22 {layer=3}
T {-10} 1374.5 783.26 0 0 0.22 0.22 {layer=3 hcenter=true}
T {-5} 1555.8 783.26 0 0 0.22 0.22 {layer=3 hcenter=true}
T {0} 1737 783.26 0 0 0.22 0.22 {layer=3 hcenter=true}
T {5} 1918.2 783.26 0 0 0.22 0.22 {layer=3 hcenter=true}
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
B 8 20 837.18 330.08 1071.2 {fill=false}
B 8 20 837.18 26 1071.2 {fill=full}
T {What it does} 38 845.18 0 0 0.34 0.34 {layer=8 weight=bold xsch=box}
T {Turns a number of three bits into a} 38 872.75 0 0 0.27 0.27 {layer=3}
T {current: 10 uA out of iout for every step.} 38 889.88 0 0 0.27 0.27 {layer=3}
T {Eight equal cells carry the bias current.} 38 907.01 0 0 0.27 0.27 {layer=3}
T {X0 sets the gate line: it is a mirror with a} 38 924.14 0 0 0.27 0.27 {layer=3}
T {closed switch like the others. The bit 2} 38 941.27 0 0 0.27 0.27 {layer=3}
T {lets the four cells of X3 out to iout, the bit} 38 958.4 0 0 0.27 0.27 {layer=3}
T {1 the two cells of X2, the bit 0 the cell X1.} 38 975.53 0 0 0.27 0.27 {layer=3}
T {The three inverters X5 close a switch} 38 992.65 0 0 0.27 0.27 {layer=3}
T {when its bit is high.} 38 1009.8 0 0 0.27 0.27 {layer=3}
B 9 344.08 837.18 647.55 1071.2 {fill=false}
B 9 344.08 837.18 350.08 1071.2 {fill=full}
T {Specification and reasons} 362.08 845.18 0 0 0.34 0.34 {layer=9 weight=bold xsch=box}
T {- Steps equal to a half step: a difference} 362.08 872.75 0 0 0.27 0.27 {layer=3}
T {  between two cells is what makes them} 362.08 889.88 0 0 0.27 0.27 {layer=3}
T {  unequal, so all cells are one drawing,} 362.08 907.01 0 0 0.27 0.27 {layer=3}
T {  X3[3:0] is four of them.} 362.08 924.14 0 0 0.27 0.27 {layer=3}
T {- The hardest step is the one from 3 to 4:} 362.08 941.27 0 0 0.27 0.27 {layer=3}
T {  three cells go off, four others come on.} 362.08 958.4 0 0 0.27 0.27 {layer=3}
T {- Load 5 kOhm to ground: up to 0.35 V at} 362.08 975.53 0 0 0.27 0.27 {layer=3}
T {  iout, below the largest output voltage of} 362.08 992.65 0 0 0.27 0.27 {layer=3}
T {  the cell.} 362.08 1009.8 0 0 0.27 0.27 {layer=3}
B 10 661.55 837.18 1029 1071.2 {fill=false}
B 10 661.55 837.18 667.55 1071.2 {fill=full}
T {Review notes} 679.55 845.18 0 0 0.34 0.34 {layer=10 weight=bold xsch=box}
T {Look here first:} 679.55 872.75 0 0 0.27 0.27 {layer=10 weight=bold}
T {- The spread of the step from 3 to 4: 7.3 % of a} 679.55 889.88 0 0 0.27 0.27 {layer=3}
T {  step for three standard deviations.} 679.55 907.01 0 0 0.27 0.27 {layer=3}
T {Assumed, not shown yet:} 679.55 924.14 0 0 0.27 0.27 {layer=10 weight=bold}
T {- The bias current is drawn out of ib by a block that} 679.55 941.27 0 0 0.27 0.27 {layer=3}
T {  is not drawn here.} 679.55 958.4 0 0 0.27 0.27 {layer=3}
T {Changed since the last look:} 679.55 975.53 0 0 0.27 0.27 {layer=10 weight=bold}
T {- none} 679.55 992.65 0 0 0.27 0.27 {layer=3}
T {Open:} 679.55 1009.8 0 0 0.27 0.27 {layer=10 weight=bold}
T {- How long the output needs after a step, and how} 679.55 1026.9 0 0 0.27 0.27 {layer=3}
T {  high it jumps, is not measured.} 679.55 1044 0 0 0.27 0.27 {layer=3}
B 11 1043 837.18 2180 1071.2 {fill=false}
B 11 1043 837.18 1049 1071.2 {fill=full}
T {Layout notes} 1061 845.18 0 0 0.34 0.34 {layer=11 weight=bold xsch=box}
T {What the circuit needs: equal currents: the step from code 3 to 4 changes seven cells at once, so a slope across the row is the first enemy, a random difference the} 1061 872.75 0 0 0.27 0.27 {layer=3}
T {second. A voltage drop along VDD counts as much as a difference of the thresholds: 1 mV of it is 1 mV at the gate of a cell} 1061 889.88 0 0 0.27 0.27 {layer=3}
T {Matching: all eight cells, X0 to X3, alike: one row, same direction, a dummy cell at both ends} 1061 907.01 0 0 0.27 0.27 {layer=3}
T {Placement: X0 in the middle, the cells of X3 and X2 on both sides of it, so that a slope across the row acts on all groups alike} 1061 924.14 0 0 0.27 0.27 {layer=3}
T {Wiring: VDD of the row wide and fed from its middle; the gate line carries no current; iout away from the bits} 1061 941.27 0 0 0.27 0.27 {layer=3}
T {Wire capacitance already counted: none} 1061 958.4 0 0 0.27 0.27 {layer=3}
T {Currents and widths: 80 uA in VDD, 70 uA in iout at the most} 1061 975.53 0 0 0.27 0.27 {layer=3}
T {Shielding: none} 1061 992.65 0 0 0.27 0.27 {layer=3}
T {Supplies and wells: one n-well at VDD} 1061 1009.8 0 0 0.27 0.27 {layer=3}
T {Size: eight cells of 4.4 um x 1 um and their switches, about 100 um2 with the wells, an estimate} 1061 1026.9 0 0 0.27 0.27 {layer=3}
T {Done when: the extracted row passes this bench, and VDD drops by less than 1 mV from the first to the last cell} 1061 1044 0 0 0.27 0.27 {layer=3}
B 4 20 1087.2 414.52 1237.2 {fill=false}
T {dac3} 34 1097.2 0 0 0.62 0.62 {layer=4 weight=bold xsch=title}
T {Current DAC with three bits} 34 1136.2 0 0 0.27 0.27 {layer=3}
T {Authors: xschem-schematic-skill, example} 34 1158.2 0 0 0.3 0.3 {layer=4 weight=bold}
T {State: example} 34 1182.2 0 0 0.26 0.26 {layer=10 weight=bold}
T {Drawn 29 Dec 2026. Numbers at the circuit: tt, 27 C, 1.2 V. No} 34 1202.2 0 0 0.22 0.22 {layer=14}
T {layout yet: without its wires.} 34 1216.2 0 0 0.22 0.22 {layer=14}
B 14 430.52 1087.2 1727 1237.2 {fill=false}
T {Last edited} 444.52 1096.2 0 0 0.27 0.27 {layer=14 weight=bold xsch=box}
T {30 Dec 2026, 08:03, by xschem-schematic-skill, example} 562.52 1097.2 0 0 0.24 0.24 {layer=3 weight=bold xsch=edited}
T {Files} 444.52 1118.4 0 0 0.27 0.27 {layer=14 weight=bold xsch=box}
T {cells/dac3.sch, drawn by programs/dac3.py; netlist netlists/dac3.spice; results results/dac3.json} 562.52 1119.4 0 0 0.24 0.24 {layer=3}
T {Run it yourself} 444.52 1140.7 0 0 0.27 0.27 {layer=14 weight=bold xsch=box}
T {start xschem in the project's folder, open tb/tb_dac3.sch, press Netlist and Simulate: the nominal condition. All conditions: xsch.py simulate dac3} 562.52 1141.7 0 0 0.24 0.24 {layer=3}
B 14 1743 1087.2 2180 1237.2 {fill=false}
T {Colours} 1757 1096.2 0 0 0.27 0.27 {layer=14 weight=bold}
B 1 1847 1100.2 1861 1110.2 {fill=full}
T {wires and the names of nets} 1869 1097.2 0 0 0.24 0.24 {layer=3}
B 13 1847 1119.2 1861 1129.2 {fill=full}
T {W / L in um, fingers, equal units m} 1869 1116.2 0 0 0.24 0.24 {layer=3}
B 21 1847 1138.2 1861 1148.2 {fill=full}
T {current of a branch, at its supply or ground} 1869 1135.2 0 0 0.24 0.24 {layer=3}
B 15 1847 1157.2 1861 1167.2 {fill=full}
T {gm/ID, voltages, resistances} 1869 1154.2 0 0 0.24 0.24 {layer=3}
B 11 1847 1176.2 1861 1186.2 {fill=full}
T {for the layout: must be short, must be wide} 1869 1173.2 0 0 0.24 0.24 {layer=3}
B 8 1847 1195.2 1861 1205.2 {fill=false dash=3}
T {dashed frames A, B, C ...: devices that must match} 1869 1192.2 0 0 0.24 0.24 {layer=3}
B 14 20 1251.2 2180 1325.7 {fill=false xsch=history}
T {History of this sheet} 34 1260.2 0 0 0.27 0.27 {layer=14 weight=bold xsch=history}
T {time: UTC, newest first} 2166 1261.2 0 1 0.22 0.22 {layer=14 xsch=history}
T {30 Dec 2026, 08:03} 34 1285.2 0 0 0.24 0.24 {layer=3 xsch=history}
T {xschem-schematic-skill} 184 1285.2 0 0 0.24 0.24 {layer=4 weight=bold xsch=history}
T {Here the history begins: 11 devices and blocks} 354 1285.2 0 0 0.24 0.24 {layer=3 xsch=history}
T {29 Dec 2026} 34 1302.4 0 0 0.24 0.24 {layer=3 xsch=history}
T {simulation} 184 1302.4 0 0 0.24 0.24 {layer=8 weight=bold xsch=history}
T {Simulated from this drawing, 45 conditions: all 4 limits met} 354 1302.4 0 0 0.24 0.24 {layer=3 xsch=history}
B 8 201 185 1020.6 341.5 {fill=false dash=6}
T {A: eight equal cells} 281 171.52 0 0 0.24 0.24 {layer=8 weight=bold}
