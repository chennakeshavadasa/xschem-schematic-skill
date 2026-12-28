v {xschem version=3.4.7 file_version=1.2}
G {}
K {}
V {}
S {}
E {}
C {devices/vsource.sym} 130 160 0 1 {name=V1 savecurrent=false value='vdd' hide_texts=true}
T {@name} 109 141 0 1 0.3 0.3 {name=V1 layer=3 weight=bold}
T {@value} 109 160 0 1 0.23 0.23 {name=V1 layer=13}
C {devices/gnd.sym} 130 190 0 0 {name=g1 lab=0 global=false}
C {devices/vdd.sym} 130 130 0 0 {name=s1 lab=VDD global=false}
C {cells/ota5t.sym} 560 260 0 0 {name=x1}
C {devices/vsource.sym} 330 270 0 1 {name=V2 savecurrent=false value="dc 'vcm' ac 1" hide_texts=true}
T {@name} 309 251 0 1 0.3 0.3 {name=V2 layer=3 weight=bold}
T {@value} 309 270 0 1 0.23 0.23 {name=V2 layer=13}
C {devices/gnd.sym} 330 300 0 0 {name=g2 lab=0 global=false}
N 330 240 500 240 {}
C {devices/lab_wire.sym} 380 240 0 1 {name=n1 lab=inp}
C {devices/isource.sym} 460 130 0 1 {name=I1 value='ib' hide_texts=true}
T {@name} 439 111 0 1 0.3 0.3 {name=I1 layer=3 weight=bold}
T {@value} 439 130 0 1 0.23 0.23 {name=I1 layer=13}
C {devices/vdd.sym} 460 100 0 0 {name=s2 lab=VDD global=false}
N 460 160 460 180 {}
N 460 180 540 180 {}
N 540 180 540 200 {}
C {devices/vdd.sym} 560 200 0 0 {name=s3 lab=VDD global=false}
C {devices/gnd.sym} 560 320 0 0 {name=g3 lab=0 global=false}
N 620 260 720 260 {}
C {devices/lab_wire.sym} 660 260 0 1 {name=n2 lab=out}
C {devices/capa.sym} 720 300 0 0 {name=C2 m=1 value='cl' hide_texts=true}
T {@name} 736 281 0 0 0.3 0.3 {name=C2 layer=3 weight=bold}
T {@value} 736 300 0 0 0.23 0.23 {name=C2 layer=13}
N 720 260 720 270 {}
C {devices/gnd.sym} 720 330 0 0 {name=g4 lab=0 global=false}
C {devices/ind.sym} 560 380 3 0 {name=L1 m=1 value=1G hide_texts=true}
T {@name} 560 353 0 0 0.3 0.3 {name=L1 layer=3 weight=bold hcenter=true}
T {@value} 560 392 0 0 0.23 0.23 {name=L1 layer=13 hcenter=true}
N 640 260 640 380 {}
N 640 380 590 380 {}
N 500 280 460 280 {}
N 460 280 460 380 {}
N 460 380 530 380 {}
C {devices/capa.sym} 460 430 0 0 {name=C1 m=1 value=1 hide_texts=true}
T {@name} 476 411 0 0 0.3 0.3 {name=C1 layer=3 weight=bold}
T {@value} 476 430 0 0 0.23 0.23 {name=C1 layer=13}
N 460 380 460 400 {}
C {devices/gnd.sym} 460 460 0 0 {name=g5 lab=0 global=false}
T {THE CODE OF THE BENCH} 30 510 0 0 0.34 0.34 {layer=9 weight=bold xsch=box}
C {devices/code_shown.sym} 30 576 0 0 {name=MODELS only_toplevel=true value=".lib cornerMOSlv.lib mos_tt" text_size_1=0.24}
C {devices/code_shown.sym} 360 576 0 0 {name=BENCH only_toplevel=true value="
.param vdd=1.2
.param vcm='vdd/2' ib=10u cl=1p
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
T {RECORDED RESULTS} 840 40 0 0 0.34 0.34 {layer=9 weight=bold xsch=box}
T {Not simulated yet. Run: xsch.py simulate ota5t} 840 74 0 0 0.3 0.3 {layer=7 weight=bold xsch=none}
B 8 20 909.25 444 1091.8 {fill=false}
B 8 20 909.25 26 1091.8 {fill=full}
T {What it does} 38 917.25 0 0 0.34 0.34 {layer=8 weight=bold xsch=box}
T {Measures the amplifier in one run: its working point, then} 38 944.82 0 0 0.27 0.27 {layer=3}
T {its gain over the frequency.} 38 961.94 0 0 0.27 0.27 {layer=3}
T {L1 closes the loop for direct voltage, so the amplifier finds} 38 979.07 0 0 0.27 0.27 {layer=3}
T {its working point as a follower. For every frequency above} 38 996.2 0 0 0.27 0.27 {layer=3}
T {10 Hz L1 is an open line and C1 holds inn still: the gain is} 38 1013.3 0 0 0.27 0.27 {layer=3}
T {that of the open loop.} 38 1030.5 0 0 0.27 0.27 {layer=3}
B 9 458 909.25 863.86 1091.8 {fill=false}
B 9 458 909.25 464 1091.8 {fill=full}
T {Where the values come from} 476 917.25 0 0 0.34 0.34 {layer=9 weight=bold xsch=box}
T {- Supply 1.2 V, input at half the supply, 10 uA into ib, 1} 476 944.82 0 0 0.27 0.27 {layer=3}
T {  pF at out.} 476 961.94 0 0 0.27 0.27 {layer=3}
T {- L1 = 1 GH and C1 = 1 F: their corner lies far below 10} 476 979.07 0 0 0.27 0.27 {layer=3}
T {  Hz.} 476 996.2 0 0 0.27 0.27 {layer=3}
T {- The offset is out - inp of the follower: it holds the finite} 476 1013.3 0 0 0.27 0.27 {layer=3}
T {  gain too.} 476 1030.5 0 0 0.27 0.27 {layer=3}
B 10 877.86 909.25 1740 1091.8 {fill=false}
B 10 877.86 909.25 883.86 1091.8 {fill=full}
T {Review notes} 895.86 917.25 0 0 0.34 0.34 {layer=10 weight=bold xsch=box}
T {Look here first:} 895.86 944.82 0 0 0.27 0.27 {layer=10 weight=bold}
T {- The input voltage is one value per supply; the range of the input is not measured here.} 895.86 961.94 0 0 0.27 0.27 {layer=3}
T {Assumed, not shown yet:} 895.86 979.07 0 0 0.27 0.27 {layer=10 weight=bold}
T {- Ideal sources without impedance.} 895.86 996.2 0 0 0.27 0.27 {layer=3}
T {Changed since the last look:} 895.86 1013.3 0 0 0.27 0.27 {layer=10 weight=bold}
T {- none} 895.86 1030.5 0 0 0.27 0.27 {layer=3}
T {Open:} 895.86 1047.6 0 0 0.27 0.27 {layer=10 weight=bold}
T {- none} 895.86 1064.7 0 0 0.27 0.27 {layer=3}
B 4 20 1107.8 442.64 1243.8 {fill=false}
T {tb_ota5t} 34 1117.8 0 0 0.62 0.62 {layer=4 weight=bold xsch=title}
T {Bench: gain, unity-gain frequency, phase margin, offset} 34 1156.8 0 0 0.27 0.27 {layer=3}
T {Authors: <your name>} 34 1178.8 0 0 0.3 0.3 {layer=4 weight=bold}
T {State: example} 34 1202.8 0 0 0.26 0.26 {layer=10 weight=bold}
T {Drawn 28 Dec 2026. No recorded results yet.} 34 1222.8 0 0 0.22 0.22 {layer=14}
B 14 458.64 1107.8 1335.5 1243.8 {fill=false}
T {Files} 472.64 1116.8 0 0 0.27 0.27 {layer=14 weight=bold xsch=box}
T {tb/tb_ota5t.sch, drawn by programs; netlist netlists/tb_ota5t.spice; results results/tb_ota5t.json} 590.64 1117.8 0 0 0.24 0.24 {layer=3}
T {Run it yourself} 472.64 1139 0 0 0.27 0.27 {layer=14 weight=bold xsch=box}
T {start xschem in the project's folder, open tb/tb_ota5t.sch, press Netlist and Simulate: the nominal condition. All conditions:} 590.64 1140 0 0 0.24 0.24 {layer=3}
T {xsch.py simulate tb_ota5t} 590.64 1155.3 0 0 0.24 0.24 {layer=3}
B 14 1351.5 1107.8 1740 1243.8 {fill=false}
T {Colours} 1365.5 1116.8 0 0 0.27 0.27 {layer=14 weight=bold}
B 1 1455.5 1120.8 1469.5 1130.8 {fill=full}
T {wires and the names of nets} 1477.5 1117.8 0 0 0.24 0.24 {layer=3}
B 13 1455.5 1139.8 1469.5 1149.8 {fill=full}
T {W / L in um, fingers, equal units m} 1477.5 1136.8 0 0 0.24 0.24 {layer=3}
B 21 1455.5 1158.8 1469.5 1168.8 {fill=full}
T {current of a branch, at its supply or ground} 1477.5 1155.8 0 0 0.24 0.24 {layer=3}
B 15 1455.5 1177.8 1469.5 1187.8 {fill=full}
T {gm/ID, voltages, resistances} 1477.5 1174.8 0 0 0.24 0.24 {layer=3}
B 11 1455.5 1196.8 1469.5 1206.8 {fill=full}
T {for the layout: must match, must be short} 1477.5 1193.8 0 0 0.24 0.24 {layer=3}
