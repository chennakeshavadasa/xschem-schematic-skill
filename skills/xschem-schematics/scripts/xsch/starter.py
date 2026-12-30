"""A new project: its settings, and the files with which xschem and ngspice find everything by themselves."""
import json
import os
import re

from . import pdk
from .project import FILE, Project
from .tools import Problem

RC = r"""# xschem reads this file when it is started in this folder. Written by "xsch.py init"; nothing in it belongs to one machine.
# It finds the process kit, puts this folder first in the search path of symbols, and sets where Netlist and Simulate write.
set xsch_here [file dirname [file normalize [info script]]]
set xsch_kit KIT
if {![info exists env(PDK_ROOT)] || ![file isdirectory $env(PDK_ROOT)/$xsch_kit]} {
  foreach d [list $env(HOME)/.ciel $env(HOME)/.volare /usr/share/pdk /usr/local/share/pdk /foss/pdks $env(HOME)/pdk] {
    if {[file isdirectory $d/$xsch_kit]} {set env(PDK_ROOT) $d; break}
  }
}
if {![info exists env(PDK_ROOT)] || ![file isdirectory $env(PDK_ROOT)/$xsch_kit]} {
  puts stderr "The process kit $xsch_kit was not found. Set PDK_ROOT to the folder that contains $xsch_kit, then start xschem again."
}
set env(PDK) $xsch_kit
if {![info exists env(PWD)]} {set env(PWD) [pwd]}
source $env(PDK_ROOT)/$xsch_kit/libs.tech/xschem/xschemrc
set XSCHEM_LIBRARY_PATH "$xsch_here:$XSCHEM_LIBRARY_PATH"
set netlist_dir $xsch_here/simulations
if {[file exists $xsch_here/window.tcl]} {source $xsch_here/window.tcl}
set svg_font_name {Liberation Sans}
set cairo_font_name {Liberation Sans}
"""
UP = """# xschem started in this folder reads the settings of the project, so that every symbol is found from here too.
source [file dirname [file dirname [file normalize [info script]]]]/xschemrc
"""
# the link at a plot: Ctrl and a click open its curves in the viewer of window.tcl. xschem's own launcher symbol is larger than the title of a plot
LINK = """v {xschem version=3.4.7 file_version=1.2}
G {}
K {type=launcher
format="** @descr"
spice_ignore=true
verilog_ignore=true
vhdl_ignore=true
template="name=h1
descr=values
tclcommand=xxx"}
V {}
S {}
E {}
P 8 4 -10 -5 0 0 -10 5 -10 -5 {fill=true}
T {@descr} -14 -5.7 0 1 0.22 0.22 {layer=8}
"""
INIT = "* Read by ngspice when the window of xschem starts it (button Simulate): the netlists and results of the window lie in this folder. PDK_ROOT and PDK are set by the project's xschemrc.\n"


def files(project):
    """{path: text} of what every project needs besides its settings."""
    kit = project.kit
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "window.tcl")) as f:
        tcl = f.read().replace("BENCHES", project["benches"])
    o = {"xschemrc": RC.replace("KIT", kit.folder), "simulations/.spiceinit": INIT + kit.spiceinit(), "window.tcl": tcl, "values.sym": LINK}
    for d in {"cells", project["benches"]}:
        o[f"{d}/xschemrc"] = UP
    return o


def old(project):
    """Which of these files are missing or are not those of today."""
    bad = []
    for f, t in files(project).items():
        p = os.path.join(project.home, f)
        if not os.path.exists(p):
            bad.append(f"{f} is missing: from its folder xschem finds no symbols, or Simulate finds no models. Run: xsch.py init .")
        else:
            with open(p) as g:
                if g.read() != t:
                    bad.append(f"{f} is not what init writes today: compare, then run xsch.py init . --force")
    return bad


def init(folder, kit=None, authors=None, force=False):
    """Makes a project, or completes one. Files that exist are kept unless force is given; settings are never overwritten. Returns the files that were written."""
    folder = os.path.abspath(folder)
    p = os.path.join(folder, FILE)
    done = []
    if not os.path.exists(p):
        k = pdk.load(kit or "ihp-sg13g2")
        os.makedirs(folder, exist_ok=True)
        with open(p, "w") as f:
            json.dump({"pdk": k.name, "authors": authors or "<your name>"}, f, indent=2)
            f.write("\n")
        done.append(FILE)
    elif kit and pdk.load(kit).name != Project(folder).kit.name:
        raise Problem(f"{p} says {Project(folder).kit.name}. Change it there; the netlists and results of the other process are not valid any more.")
    project = Project(folder)
    for d in ("cells", project["benches"], "netlists", "results", "pictures", "sim", "simulations", "history"):
        os.makedirs(os.path.join(folder, d), exist_ok=True)
    os.makedirs(project.programs, exist_ok=True)
    for f, t in files(project).items():
        q = os.path.join(folder, f)
        if force or not os.path.exists(q):
            with open(q, "w") as g:
                g.write(t)
            done.append(f)
    if not re.search(r"\S", " ".join(done)):
        return []
    return done
