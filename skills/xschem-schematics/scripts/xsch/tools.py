"""The programs that are used from outside (xschem, ngspice, a screen that only exists in memory) and the error that says in plain words what is wrong and what to do about it."""
import os
import re
import shutil
import signal
import subprocess


class Problem(Exception):
    """Something the user can repair. The text says what happened and what to do; it is shown without a traceback."""


HOW = {
    "xschem": "Install xschem (https://github.com/StefanSchippers/xschem; tested with 3.4.7), or set XSCHEM to its program file.",
    "ngspice": "Install ngspice (https://ngspice.sourceforge.io; tested with 47), or set NGSPICE to its program file.",
    "Xvfb": "Install Xvfb (Debian and Ubuntu: apt-get install xvfb), or work on a machine with a screen (DISPLAY).",
    "xterm": "Install xterm (Debian and Ubuntu: apt-get install xterm): xschem's button Simulate opens ngspice in it.",
}


def find(name):
    """The program file, or None."""
    own = os.environ.get(name.upper())
    return own if own and os.path.exists(own) else shutil.which(name)


def need(name):
    p = find(name)
    if not p:
        raise Problem(f"{name} was not found. {HOW.get(name, '')}")
    return p


def run(cmd, timeout, cwd=None, env=None):
    """A program with a time limit: (exit code, its output as text). Its children end with it when the time is over."""
    p = subprocess.Popen(cmd, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace", start_new_session=True)
    try:
        out, _ = p.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        stop(p)
        raise Problem(f"{os.path.basename(cmd[0])} did not finish within {timeout:g} s: {' '.join(map(str, cmd))[:200]}") from None
    return p.returncode, out


def stop(p):
    """Ends a program that was started with start_new_session, and everything it started."""
    for s in (signal.SIGTERM, signal.SIGKILL):
        try:
            os.killpg(p.pid, s)
            p.wait(3)
            return
        except ProcessLookupError:
            return
        except subprocess.TimeoutExpired:
            continue


def version(name):
    """What a program says about its version, or an empty text where it is missing."""
    p = find(name)
    if not p:
        return ""
    if name not in ("xschem", "ngspice"):
        return "found"
    try:
        out = run([p, "--version"], 20)[1]
    except (Problem, OSError):
        return "found, but it does not start"
    m = re.search(r"XSCHEM V?([\w.]+)", out, re.I) if name == "xschem" else re.search(r"ngspice-([\w.+]+)", out)
    return m[1] if m else "found"


def sharedir():
    """The folder share/xschem of the installed xschem: its own symbols lie in xschem_library/devices below it."""
    own, x = os.environ.get("XSCHEM_SHAREDIR"), find("xschem")
    up = lambda p: os.path.join(os.path.dirname(os.path.dirname(p)), "share", "xschem")  # noqa: E731
    places = ([own] if own else []) + ([up(os.path.realpath(x)), up(x)] if x else []) + ["/usr/share/xschem", "/usr/local/share/xschem"]
    for p in places:
        if os.path.isdir(os.path.join(p, "xschem_library", "devices")):
            return p
    raise Problem("xschem's own symbols (share/xschem/xschem_library/devices) were not found. " + HOW["xschem"] + " Or set XSCHEM_SHAREDIR to its folder share/xschem.")
