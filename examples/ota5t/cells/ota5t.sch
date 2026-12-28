v {xschem version=3.4.7 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
C {sg13g2_pr/sg13_lv_pmos.sym} 320 180 0 1 {name=M3 w=2.2u l=1u ng=1 m=2 hide_texts=true}
T {@name} 293 159 0 1 0.3 0.3 {name=M3 layer=3 weight=bold}
T {@w / @l} 293 178 0 1 0.23 0.23 {name=M3 layer=13}
T {ng @ng  m @m} 293 192 0 1 0.23 0.23 {name=M3 layer=13}
N 300 180 300 150 {}
C {sg13g2_pr/sg13_lv_pmos.sym} 480 180 0 0 {name=M4 w=2.2u l=1u ng=1 m=2 hide_texts=true}
T {@name} 507 159 0 0 0.3 0.3 {name=M4 layer=3 weight=bold}
T {@w / @l} 507 178 0 0 0.23 0.23 {name=M4 layer=13}
T {ng @ng  m @m} 507 192 0 0 0.23 0.23 {name=M4 layer=13}
N 500 180 500 150 {}
C {sg13g2_pr/sg13_lv_nmos.sym} 280 330 0 0 {name=M1 w=2.8u l=1u ng=1 m=2 hide_texts=true}
T {@name} 307 299 0 0 0.3 0.3 {name=M1 layer=3 weight=bold}
T {@w / @l} 307 335 0 0 0.23 0.23 {name=M1 layer=13}
T {ng @ng  m @m} 307 349 0 0 0.23 0.23 {name=M1 layer=13}
C {devices/lab_pin.sym} 300 330 0 1 {name=b1 lab=VSS text_size_0=0.2}
C {sg13g2_pr/sg13_lv_nmos.sym} 520 330 0 1 {name=M2 w=2.8u l=1u ng=1 m=2 hide_texts=true}
T {@name} 493 299 0 1 0.3 0.3 {name=M2 layer=3 weight=bold}
T {@w / @l} 493 335 0 1 0.23 0.23 {name=M2 layer=13}
T {ng @ng  m @m} 493 349 0 1 0.23 0.23 {name=M2 layer=13}
C {devices/lab_pin.sym} 500 330 0 0 {name=b2 lab=VSS text_size_0=0.2}
C {sg13g2_pr/sg13_lv_nmos.sym} 380 460 0 0 {name=M5 w=3.6u l=2u ng=1 m=2 hide_texts=true}
T {@name} 407 439 0 0 0.3 0.3 {name=M5 layer=3 weight=bold}
T {@w / @l} 407 458 0 0 0.23 0.23 {name=M5 layer=13}
T {ng @ng  m @m} 407 472 0 0 0.23 0.23 {name=M5 layer=13}
N 400 460 400 490 {}
C {sg13g2_pr/sg13_lv_nmos.sym} 220 460 0 1 {name=M6 w=3.6u l=2u ng=1 m=1 hide_texts=true}
T {@name} 193 439 0 1 0.3 0.3 {name=M6 layer=3 weight=bold}
T {@w / @l} 193 458 0 1 0.23 0.23 {name=M6 layer=13}
T {ng @ng  m @m} 193 472 0 1 0.23 0.23 {name=M6 layer=13}
N 200 460 200 490 {}
C {devices/iopin.sym} 120 100 0 1 {name=p1 lab=VDD}
N 120 100 300 100 {}
N 300 100 500 100 {}
N 300 100 300 150 {}
N 500 100 500 150 {}
C {devices/iopin.sym} 120 540 0 1 {name=p2 lab=VSS}
N 120 540 200 540 {}
N 200 540 400 540 {}
N 200 540 200 490 {}
N 400 540 400 490 {}
N 340 180 460 180 {}
N 300 250 400 250 {}
N 400 250 400 180 {}
N 300 210 300 300 {}
N 500 210 500 300 {}
N 500 250 660 250 {}
C {devices/opin.sym} 660 250 0 0 {name=p3 lab=out}
C {devices/lab_wire.sym} 312 250 0 1 {name=n1 lab=x}
C {devices/ipin.sym} 120 330 0 0 {name=p4 lab=inp}
N 120 330 260 330 {}
C {devices/ipin.sym} 660 330 0 1 {name=p5 lab=inn}
N 660 330 540 330 {}
N 300 360 300 390 {}
N 300 390 500 390 {}
N 500 390 500 360 {}
N 400 390 400 430 {}
C {devices/lab_wire.sym} 312 390 0 1 {name=n2 lab=tail}
N 240 460 360 460 {}
C {devices/iopin.sym} 120 405 0 1 {name=p6 lab=ib}
N 120 405 200 405 {}
N 200 405 200 430 {}
N 200 405 280 405 {}
N 280 405 280 460 {}
T {RECORDED RESULTS} 780 40 0 0 0.34 0.34 {layer=9 weight=bold xsch=box}
T {Not simulated yet. Run: xsch.py simulate ota5t} 780 74 0 0 0.3 0.3 {layer=7 weight=bold xsch=none}
B 8 20 569 353.38 785.86 {fill=false}
B 8 20 569 26 785.86 {fill=full}
T {What it does} 38 577 0 0 0.34 0.34 {layer=8 weight=bold xsch=box}
T {Amplifies the difference between inp and inn} 38 604.57 0 0 0.27 0.27 {layer=3}
T {and drives a capacitor of 1 pF.} 38 621.7 0 0 0.27 0.27 {layer=3}
T {M1 and M2 share the current of M5: what one} 38 638.83 0 0 0.27 0.27 {layer=3}
T {gets more, the other gets less.} 38 655.96 0 0 0.27 0.27 {layer=3}
T {M3 and M4 turn the two currents into one: M4} 38 673.08 0 0 0.27 0.27 {layer=3}
T {copies the current of M1 to the output, so that} 38 690.21 0 0 0.27 0.27 {layer=3}
T {both halves work into out.} 38 707.34 0 0 0.27 0.27 {layer=3}
T {M6 takes the bias current ib from outside and} 38 724.47 0 0 0.27 0.27 {layer=3}
T {sets the gate line of M5.} 38 741.6 0 0 0.27 0.27 {layer=3}
B 9 367.38 569 811.88 785.86 {fill=false}
B 9 367.38 569 373.38 785.86 {fill=full}
T {Specification and reasons} 385.38 577 0 0 0.34 0.34 {layer=9 weight=bold xsch=box}
T {- Unity-gain frequency at least 15 MHz with 1 pF: gm of the} 385.38 604.57 0 0 0.27 0.27 {layer=3}
T {  pair is 2 pi x 15 MHz x 1 pF = 94 uS in the slowest condition;} 385.38 621.7 0 0 0.27 0.27 {layer=3}
T {  it is sized for 150 uS.} 385.38 638.83 0 0 0.27 0.27 {layer=3}
T {- Pair M1, M2 at gm/ID 15: much gm for its current, and still} 385.38 655.96 0 0 0.27 0.27 {layer=3}
T {  fast.} 385.38 673.08 0 0 0.27 0.27 {layer=3}
T {- Load M3, M4 at gm/ID 8: little noise and offset from it.} 385.38 690.21 0 0 0.27 0.27 {layer=3}
T {- Tail and bias M5, M6 at gm/ID 10 and L 2 um: a current that} 385.38 707.34 0 0 0.27 0.27 {layer=3}
T {  hardly follows the voltage across it.} 385.38 724.47 0 0 0.27 0.27 {layer=3}
T {- Units of at most 10 um, one finger, two side by side: they can} 385.38 741.6 0 0 0.27 0.27 {layer=3}
T {  be laid out around one centre.} 385.38 758.73 0 0 0.27 0.27 {layer=3}
B 10 825.88 569 1203.7 785.86 {fill=false}
B 10 825.88 569 831.88 785.86 {fill=full}
T {Review notes} 843.88 577 0 0 0.34 0.34 {layer=10 weight=bold xsch=box}
T {Look here first:} 843.88 604.57 0 0 0.27 0.27 {layer=10 weight=bold}
T {- no results yet} 843.88 621.7 0 0 0.27 0.27 {layer=3}
T {Assumed, not shown yet:} 843.88 638.83 0 0 0.27 0.27 {layer=10 weight=bold}
T {- 1 pF at the output includes the wires.} 843.88 655.96 0 0 0.27 0.27 {layer=3}
T {- ib comes from a bias block that is not drawn here;} 843.88 673.08 0 0 0.27 0.27 {layer=3}
T {  it is constant over all conditions.} 843.88 690.21 0 0 0.27 0.27 {layer=3}
T {Changed since the last look:} 843.88 707.34 0 0 0.27 0.27 {layer=10 weight=bold}
T {- none} 843.88 724.47 0 0 0.27 0.27 {layer=3}
T {Open:} 843.88 741.6 0 0 0.27 0.27 {layer=10 weight=bold}
T {- none, this is an example} 843.88 758.73 0 0 0.27 0.27 {layer=3}
B 11 1217.7 569 1740 785.86 {fill=false}
B 11 1217.7 569 1223.7 785.86 {fill=full}
T {Layout notes} 1235.7 577 0 0 0.34 0.34 {layer=11 weight=bold xsch=box}
T {Matching: M1 with M2 and M3 with M4: same unit, same direction,} 1235.7 604.57 0 0 0.27 0.27 {layer=3}
T {common centre, dummies at both ends; M5 with M6 in one row} 1235.7 621.7 0 0 0.27 0.27 {layer=3}
T {Placement: pair in the middle, load above, tail below} 1235.7 638.83 0 0 0.27 0.27 {layer=3}
T {Wiring: the two drains alike in length and layer; out leaves on the side} 1235.7 655.96 0 0 0.27 0.27 {layer=3}
T {away from the inputs} 1235.7 673.08 0 0 0.27 0.27 {layer=3}
T {Wire capacitance already counted: none} 1235.7 690.21 0 0 0.27 0.27 {layer=3}
T {Shielding: none} 1235.7 707.34 0 0 0.27 0.27 {layer=3}
T {Supplies and wells: guard ring to VSS around pair and tail; one n-well at} 1235.7 724.47 0 0 0.27 0.27 {layer=3}
T {VDD for M3 and M4} 1235.7 741.6 0 0 0.27 0.27 {layer=3}
T {Size: about 20 um x 20 um} 1235.7 758.73 0 0 0.27 0.27 {layer=3}
B 4 20 801.86 341.91 937.86 {fill=false}
T {ota5t} 34 811.86 0 0 0.62 0.62 {layer=4 weight=bold xsch=title}
T {Differential amplifier with five transistors} 34 850.86 0 0 0.27 0.27 {layer=3}
T {Authors: <your name>} 34 872.86 0 0 0.3 0.3 {layer=4 weight=bold}
T {State: example} 34 896.86 0 0 0.26 0.26 {layer=10 weight=bold}
T {Drawn 28 Dec 2026. No recorded results yet.} 34 916.86 0 0 0.22 0.22 {layer=14}
B 14 357.91 801.86 1335.5 937.86 {fill=false}
T {Files} 371.91 810.86 0 0 0.27 0.27 {layer=14 weight=bold xsch=box}
T {cells/ota5t.sch, drawn by programs; netlist netlists/ota5t.spice; results results/ota5t.json} 489.91 811.86 0 0 0.24 0.24 {layer=3}
T {Run it yourself} 371.91 833.09 0 0 0.27 0.27 {layer=14 weight=bold xsch=box}
T {start xschem in the project's folder, open the bench.sch, press Netlist and Simulate: the nominal condition. All conditions: xsch.py simulate} 489.91 834.09 0 0 0.24 0.24 {layer=3}
T {ota5t} 489.91 849.31 0 0 0.24 0.24 {layer=3}
B 14 1351.5 801.86 1740 937.86 {fill=false}
T {Colours} 1365.5 810.86 0 0 0.27 0.27 {layer=14 weight=bold}
B 1 1455.5 814.86 1469.5 824.86 {fill=full}
T {wires and the names of nets} 1477.5 811.86 0 0 0.24 0.24 {layer=3}
B 13 1455.5 833.86 1469.5 843.86 {fill=full}
T {W / L in um, fingers, equal units m} 1477.5 830.86 0 0 0.24 0.24 {layer=3}
B 21 1455.5 852.86 1469.5 862.86 {fill=full}
T {current of a branch, at its supply or ground} 1477.5 849.86 0 0 0.24 0.24 {layer=3}
B 15 1455.5 871.86 1469.5 881.86 {fill=full}
T {gm/ID, voltages, resistances} 1477.5 868.86 0 0 0.24 0.24 {layer=3}
B 11 1455.5 890.86 1469.5 900.86 {fill=full}
T {for the layout: must match, must be short} 1477.5 887.86 0 0 0.24 0.24 {layer=3}
