"""xschem with its window: on the screen of the machine, or on a screen that only exists in memory (Xvfb). Pictures are drawn by the window itself; a photograph shows the whole screen."""
import os
import select
import shutil
import struct
import subprocess
import tempfile
import time

from . import tools
from .tools import Problem


class Screen:
    """A screen in memory for as long as the block runs: with Screen(1600, 1200) as s: ... s.env is the environment for a program, s.photo(path) takes a photograph."""
    def __init__(self, w=1600, h=1200, env=None):
        self.w, self.h, self.env = w, h, dict(env or os.environ)

    def __enter__(self):
        x = tools.need("Xvfb")
        self.dir = tempfile.mkdtemp(prefix="xsch_")
        r, w = os.pipe()
        self.p = subprocess.Popen([x, "-displayfd", str(w), "-screen", "0", f"{self.w}x{self.h}x24", "-fbdir", self.dir, "-nolisten", "tcp"], pass_fds=(w,), stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                  stderr=subprocess.DEVNULL, start_new_session=True)
        os.close(w)
        with os.fdopen(r) as f:
            n = f.readline().strip() if select.select([f], [], [], 60)[0] else ""       # Xvfb writes the number of its screen when it is ready
        if not n:
            self.__exit__()
            raise Problem("Xvfb did not start. " + tools.HOW["Xvfb"])
        self.env["DISPLAY"] = f":{n}"
        self.env.pop("XAUTHORITY", None)
        return self

    def __exit__(self, *_):
        tools.stop(self.p)
        shutil.rmtree(self.dir, ignore_errors=True)

    def photo(self, path):
        """Writes what the screen shows now as a PNG."""
        from PIL import Image
        with open(os.path.join(self.dir, "Xvfb_screen0"), "rb") as f:          # an XWD file: a header of 32-bit numbers, the colours, the dots
            b = f.read()
        head = struct.unpack(">25I", b[:100])
        size, w, h, order, bits, line, colours = head[0], head[4], head[5], head[7], head[11], head[12], head[19]
        if bits != 32:
            raise Problem(f"The screen has {bits} bits per dot; 32 were expected.")
        Image.frombuffer("RGB", (w, h), b[size + 12 * colours:size + 12 * colours + line * h], "raw", "BGRX" if order == 0 else "XRGB", line, 1).save(path, optimize=True)
        return path


def command(project, tcl, ref, cwd=None, env=None, timeout=120, size=(1600, 1200)):
    """xschem with its window runs these Tcl commands on a sheet and ends. Returns what it printed."""
    x, env = tools.need("xschem"), env or project.env()
    call = [x, "-q", "--command", tcl + "; exit", project.path(ref)]
    if tools.find("Xvfb"):
        with Screen(*size, env=env) as s:
            return tools.run(call, timeout, cwd or project.folder, s.env)[1]
    if not env.get("DISPLAY"):
        tools.need("Xvfb")
    return tools.run(call, timeout, cwd or project.folder, env)[1]


def press(project, ref, out, wait=60, env=None, size=(2400, 1500), clean_env=False):
    """The test that a person would do: open the sheet in the real window, press Netlist and Simulate, wait for the result, photograph the screen.

    Success means that the netlist and the raw file of ngspice were written newly by these two buttons. clean_env: only HOME, PATH and PDK_ROOT are kept, to prove that the project finds everything by itself. Returns
    {ok, netlist, raw, seconds, photo, text}."""
    x = tools.need("xschem")
    tools.need("xterm")
    name = os.path.basename(ref).rsplit(".", 1)[0]
    sim = project.path("simulations")
    env = env or project.env()
    if clean_env:
        env = {k: env[k] for k in ("HOME", "PATH", "PDK_ROOT") if k in env}
    before = {f: os.stat(os.path.join(sim, f)).st_mtime_ns for f in os.listdir(sim)} if os.path.isdir(sim) else {}
    new = lambda end: [f for f in sorted(os.listdir(sim)) if f.endswith(end) and os.stat(os.path.join(sim, f)).st_mtime_ns != before.get(f)] if os.path.isdir(sim) else []  # noqa: E731
    log = os.path.join(tempfile.gettempdir(), f"xsch_window_{os.getpid()}.log")
    start, raw = time.time(), []
    with Screen(*size, env=env) as s, open(log, "w") as f:
        tcl = f"wm geometry . {size[0] * 5 // 8}x{size[1] - 60}+0+0; update; after 1500 {{xschem zoom_full; xschem netlist; after 500 {{simulate}}}}"
        p = subprocess.Popen([x, "--command", tcl, project.path(ref if ref.endswith(".sch") else ref + ".sch")], cwd=project.folder, env=s.env, stdin=subprocess.DEVNULL, stdout=f, stderr=f, start_new_session=True)
        try:
            while time.time() - start < wait and p.poll() is None:
                time.sleep(0.5)
                raw = new(".raw")
                if raw and time.time() - os.stat(os.path.join(sim, raw[-1])).st_mtime > 1.5:
                    break
            time.sleep(1.5)                                           # the plots that the bench opens
            took = time.time() - start
            os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
            s.photo(out)
        finally:
            tools.stop(p)
    with open(log, errors="replace") as f:
        said = f.read()
    os.remove(log)
    nets = [f for f in new(".spice") if f == name + ".spice"]
    return dict(ok=bool(nets and raw), netlist=nets[0] if nets else None, raw=raw[-1] if raw else None, seconds=round(took, 1), photo=out, text=said[-2000:])
