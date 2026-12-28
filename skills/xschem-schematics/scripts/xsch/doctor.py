"""What is installed, what is missing, and how to get it."""
import importlib
import os
import sys

from . import pdk, texts, tools


def look(project=None):
    """[(what, ok, what was found, what to do)]; ok None: only needed for a part of the work."""
    o = [("Python", sys.version_info >= (3, 9), sys.version.split()[0], "" if sys.version_info >= (3, 9) else "Python 3.9 or later is needed.")]
    for m, use, how in (("numpy", "reading results", "pip install numpy"), ("PIL", "measuring texts, pictures", "pip install pillow")):
        try:
            o.append((m, True, importlib.import_module(m).__version__, ""))
        except ImportError:
            o.append((m, False, "missing", f"{how} (for {use})"))
    f = texts.fontfile()
    o.append(("Liberation Sans", bool(f), f or "missing", "" if f else "Debian and Ubuntu: apt-get install fonts-liberation"))
    for p, must in (("xschem", True), ("ngspice", True), ("Xvfb", None), ("xterm", None)):
        v = tools.version(p)
        o.append((p, bool(v) or (must if must is None else False), v or "missing", "" if v else tools.HOW[p] + ("" if must else " Needed for pictures and the window test on a machine without a screen." if p == "Xvfb" else "")))
    try:
        o.append(("symbols of xschem", True, tools.sharedir(), ""))
    except tools.Problem as e:
        o.append(("symbols of xschem", False, "missing", str(e)))
    kits = [project.kit] if project else pdk.all_kits()
    found = 0
    for k in kits:
        r = k.root(False)
        if not r:
            o.append((k.title, False if project else None, "not found", k.where + f" Then set PDK_ROOT to the folder that contains {k.folder}."))
            continue
        gone = [d for d in k.symbol_folders()[:1] if not os.path.isdir(d)] + ([] if any(os.path.exists(os.path.join(d, k.main)) for d in k.model_folders()) else [f"the model file {k.main} in {' or '.join(k.models)}"])
        gone += [x.ref for x in (k.kinds["nmos"], k.kinds["pmos"]) if not any(os.path.exists(os.path.join(d, x.ref)) for d in k.symbol_folders())]
        gone += k.missing(r)
        found += not gone
        o.append((k.title, not gone, r, "missing: " + ", ".join(gone) + ". " + k.where if gone else ""))
    if not project and not found:
        o.append(("a process kit", False, "none", "At least one kit is needed; see the lines above."))
    return o
