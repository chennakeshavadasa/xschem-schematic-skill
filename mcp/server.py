#!/usr/bin/env python3
"""MCP server for schematics in xschem: every command of xsch.py as a tool, its pages as a guide. Plain Python over standard input and output, no package besides those that the tool itself needs.

One line of JSON is one message (JSON-RPC 2.0). Every call runs xsch.py as a program of its own, one after another. Meanwhile the server still answers, reports that the call is alive, and ends it when the client cancels.

Run it as: python3 server.py [--project DIR]    (what to write into the settings of a client: README.md in this folder)"""
import argparse
import base64
import importlib.util
import io
import json
import os
import queue
import re
import signal
import subprocess
import sys
import tempfile
import threading
import time

HERE = os.path.dirname(os.path.realpath(__file__))
SKILL = os.path.join(os.path.dirname(HERE), "skills", "xschem-schematics")
TOOL = os.path.join(SKILL, "scripts", "xsch.py")
VERSIONS = ("2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05")     # of the protocol; the first one is offered to a client that asks for another
LIMIT = float(os.environ.get("XSCH_TIMEOUT", 3600))                     # seconds for one call
LONG = 60000                                                            # letters of one answer
SIDE = 1600                                                             # dots of the longer side of a picture that is sent
INSTRUCTIONS = """Draws, checks, simulates and documents transistor-level and gate-level schematics in xschem with open process kits. Read the page SKILL with xsch_guide before the first drawing and follow its order of the work; where it says
'$X check', use the tool xsch_check. 'project' is the full path of a project's folder; xsch_init makes one. A sheet is described by a program (programs/<cell>.py) or in JSON (programs/<cell>.json, page kit): write the file with your own
tools, or with xsch_save if you have none. Look at the picture of every sheet you draw (xsch_picture). Report what the tools returned, limits that are missed first."""
READS = {"doctor", "kinds", "symbols", "symbol", "rules", "netlist", "compare", "fingerprint", "table", "history", "curves", "guide", "read"}     # these run no program of the project and change nothing
MORE = {
    "init": "Existing files are kept.", "draw": "Needs a drawing program in programs/. Afterwards look at the sheets with xsch_picture and run xsch_check. Say with 'message' what was done, and with 'by' who did it.",
    "check": "One line for each fault: where, what, [rule].", "simulate": "Needs sim/<cell>.json (page benches). Can take minutes. Gives nominal and worst value of every quantity; a line that begins with ! misses its limit.",
    "picture": "Draws what is old and returns the picture; with 'part' a detail in full sharpness.", "window": "Returns a photograph of the screen with ngspice's plot.",
}


def command_line():
    """{name: parser} of the commands of xsch.py."""
    if not os.path.exists(TOOL):
        sys.exit(f"xsch: {TOOL} is missing: the server needs the whole repository, not only its folder mcp.")
    spec = importlib.util.spec_from_file_location("xsch_command_line", TOOL)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return next(a for a in m.parser()._actions if a.dest == "command").choices


def shown(sub):
    """The arguments of a command that a tool offers."""
    return [a for a in sub._actions if a.help != argparse.SUPPRESS and not isinstance(a, argparse._HelpAction)]


def schema(sub):
    """The arguments of a command as a JSON schema: (properties, required)."""
    p, must = {}, []
    for a in shown(sub):
        t = {"type": "boolean"} if a.nargs == 0 else {"type": {int: "integer", float: "number"}.get(a.type, "string")}
        if a.nargs in ("*", "+"):
            t = {"type": "array", "items": t, **({"minItems": 1} if a.nargs == "+" else {})}
        elif isinstance(a.nargs, int) and a.nargs:
            t = {"type": "array", "items": t, "minItems": a.nargs, "maxItems": a.nargs}
        p[a.dest] = {**t, **({"description": a.help} if a.help else {}), **({"default": a.default} if a.default not in (None, False, "", []) else {})}
        if not a.option_strings and a.nargs in (None, "+"):
            must.append(a.dest)
    return p, must


def words(sub, given):
    """The command line for these arguments."""
    flags, free = [], []
    for a in shown(sub):
        v = given.get(a.dest)
        if v is None or v is False:
            continue
        o = a.option_strings[-1] if a.option_strings else None
        if a.nargs == 0:
            flags.append(o)
        elif o and isinstance(v, list):
            flags += [o, *map(str, v)]
        elif o:
            flags.append(f"{o}={v}")
        else:
            free += map(str, v if isinstance(v, list) else [v])
    return [*flags, *(["--"] if free else []), *free]


class Fault(Exception):
    """What the client did wrong, in words that help to do it right."""


class Server:
    def __init__(self, project=None):
        self.project, self.commands = project, command_line()
        self.jobs, self.stops, self.lock = queue.Queue(), {}, threading.Lock()
        pages = ["SKILL"] + sorted(f[:-3] for f in os.listdir(os.path.join(SKILL, "references")) if f.endswith(".md"))
        where = {"project": {"type": "string", "description": "full path of the project's folder" + (f"; default: {project}" if project else "")}}
        need = [] if project else ["project"]
        self.tools = {"guide": (dict(page={"type": "string", "enum": pages, "default": "SKILL", "description": "SKILL has the rules, the order of the work, and which page to read when"}), [], "The pages of the skill: how to draw, check and simulate, every call of the drawing kit, every rule.")}
        for n, s in self.commands.items():
            p, must = schema(s)
            if n in ("doctor", "rules"):
                here = ({**where, "project": {**where["project"], "description": where["project"]["description"] + "; may be left out"}}, []) if n == "doctor" else ({}, [])
            elif n == "init":
                p["folder"] = {"type": "string", "description": "full path of the new project's folder"}
                here = ({}, ["folder"])
            else:
                here = (where, need)
            if n == "picture":
                del p["out"], p["scale"], p["force"]
                p["part"]["description"] = "x1, y1, x2, y2 in the units of the sheet: only this part (one name)"
            if n == "window":
                del p["out"]
            self.tools[n] = ({**here[0], **p}, here[1] + must, s.description[0].upper() + s.description[1:] + ". " + MORE.get(n, ""))
        file = {"type": "string", "description": "path inside the project, for example programs/inv.json"}
        self.tools["read"] = ({**where, "file": file}, [*need, "file"], "A text file of a project: a program, sim/<cell>.json, results/<cell>.json, a sheet, a netlist.")
        self.tools["save"] = ({**where, "file": file, "text": {"type": "string", "description": "the whole text of the file"}}, [*need, "file", "text"],
                              "Writes programs/<name>.json (a drawing in JSON, page kit), sim/<cell>.json (conditions and limits, page benches) or reference/<name>.spice. For clients without file tools of their own.")

    # ---- messages --------------------------------------------------------------------------------------------------------------------------
    def send(self, m):
        with self.lock:
            sys.stdout.write(json.dumps(m) + "\n")
            sys.stdout.flush()

    def listing(self):
        return [dict(name="xsch_" + n, description=d.strip(), inputSchema=dict(type="object", properties=p, required=must, additionalProperties=False),
                     annotations=dict(readOnlyHint=n in READS, destructiveHint=n == "save", openWorldHint=False)) for n, (p, must, d) in self.tools.items()]

    def receive(self, m):
        """One message. Gives the answer, or None where there is none (yet)."""
        if not isinstance(m, dict) or m.get("jsonrpc") != "2.0" or not isinstance(m.get("method", ""), str):
            return dict(jsonrpc="2.0", id=None, error=dict(code=-32600, message="This is no JSON-RPC 2.0 message."))
        if "method" not in m:
            return None                                               # an answer to a question that this server never asks
        what, p, i = m["method"], m.get("params") or {}, m.get("id")
        if "id" not in m:
            if what == "notifications/cancelled" and p.get("requestId") in self.stops:
                self.stops[p["requestId"]].set()
            return None
        ok = lambda r: dict(jsonrpc="2.0", id=i, result=r)  # noqa: E731
        if what == "initialize":
            v = p.get("protocolVersion")
            return ok(dict(protocolVersion=v if v in VERSIONS else VERSIONS[0], capabilities=dict(tools={}), serverInfo=dict(name="xschem-schematics", title="Schematics in xschem", version="1.3"), instructions=INSTRUCTIONS.replace("\n", " ")))
        if what == "ping":
            return ok({})
        if what == "tools/list":
            return ok(dict(tools=self.listing()))
        if what != "tools/call":
            return dict(jsonrpc="2.0", id=i, error=dict(code=-32601, message=f"There is no method {what}."))
        n = str(p.get("name", ""))
        if not n.startswith("xsch_") or n[5:] not in self.tools:
            return dict(jsonrpc="2.0", id=i, error=dict(code=-32602, message=f"There is no tool {n}. There are: {', '.join('xsch_' + k for k in self.tools)}"))
        self.stops[i] = threading.Event()
        self.jobs.put((i, n[5:], p.get("arguments") or {}, (p.get("_meta") or {}).get("progressToken")))
        return None

    def work(self):
        """Runs the calls, one after another."""
        while True:
            i, n, given, token = self.jobs.get()
            stop = self.stops[i]
            try:
                r = None if stop.is_set() else self.call(n, given, stop, token)
            except Fault as e:
                r = dict(content=[text(str(e))], isError=True)
            except Exception as e:  # noqa: BLE001  a fault of this server must not end it
                r = dict(content=[text(f"The server failed: {type(e).__name__}: {e}")], isError=True)
            if r is not None and not stop.is_set():
                self.send(dict(jsonrpc="2.0", id=i, result=r))
            self.stops.pop(i, None)
            self.jobs.task_done()

    # ---- calls -----------------------------------------------------------------------------------------------------------------------------
    def call(self, n, given, stop, token):
        p, must, _ = self.tools[n]
        odd, gone = [k for k in given if k not in p], [k for k in must if given.get(k) in (None, "")]
        if odd or gone:
            raise Fault("; ".join(([f"xsch_{n} has no argument {', '.join(odd)}"] if odd else []) + ([f"xsch_{n} needs {', '.join(gone)}"] if gone else [])) + f". Its arguments: {', '.join(p) or 'none'}")
        if n == "guide":
            return page(given.get("page") or "SKILL")
        project = os.path.expanduser(str(given.get("project") or self.project or ""))
        if project and not os.path.isabs(project):
            raise Fault(f"project has to be a full path, not {project}")
        if project and not os.path.isdir(project):
            raise Fault(f"There is no folder {project}. Make a project with xsch_init.")
        if n in ("read", "save"):
            return dict(content=[text(getattr(self, n)(project, str(given["file"]), given.get("text")))])
        if n == "init" and not os.path.isabs(os.path.expanduser(str(given["folder"]))):
            raise Fault(f"folder has to be a full path, not {given['folder']}")
        rest = {k: os.path.expanduser(v) if k == "folder" else v for k, v in given.items() if k != "project"}
        with tempfile.TemporaryDirectory(prefix="xsch_mcp_") as tmp:
            if n == "picture" and rest.get("part"):
                rest["out"] = os.path.join(tmp, "part.png")
            start = time.time()
            code, out, err = self.run([sys.executable, TOOL, *(["--project", project] if project else []), n, *words(self.commands[n], rest)], project or tmp, stop, token, n)
            t = out.strip() or err.strip() or f"xsch.py ended with exit code {code} and said nothing."
            r = dict(content=[text(t)], isError=code not in (0, 1) or not out.strip())
            if not r["isError"] and n == "picture":
                files = [rest["out"]] if "out" in rest else [os.path.join(project, "pictures", os.path.basename(re.sub(r"\.sch$", "", f)) + ".png") for f in rest.get("names") or ()]
                r["content"] = [text(t.replace(rest["out"], "the part, as below") if "out" in rest else t)] + [image(f) for f in files[:4] if os.path.exists(f)]
                if not files:
                    r["content"].append(text("Give names to see pictures here."))
            if n == "window":
                f = os.path.join(project, "pictures", os.path.basename(re.sub(r"\.sch$", "", str(rest["name"]))) + "_window.png")
                r["content"] += [image(f)] if os.path.exists(f) and os.path.getmtime(f) >= start - 1 else []
            return r

    def run(self, cmd, cwd, stop, token, what):
        """xsch.py as a program of its own: (exit code, output, messages). It ends its own children when it is told to end."""
        with tempfile.TemporaryFile() as out, tempfile.TemporaryFile() as err:
            p = subprocess.Popen(cmd, cwd=cwd, stdin=subprocess.DEVNULL, stdout=out, stderr=err, start_new_session=True)
            start = told = time.time()
            try:
                while p.poll() is None:
                    late = time.time() - start > LIMIT
                    if stop.wait(0.05) or late:
                        break
                    if token is not None and time.time() - told > 5:
                        told = time.time()
                        self.send(dict(jsonrpc="2.0", method="notifications/progress", params=dict(progressToken=token, progress=round(told - start), message=f"xsch.py {what} has been running for {told - start:.0f} s")))
            finally:
                running = p.poll() is None
                for s, wait in ((signal.SIGTERM, 15), (signal.SIGKILL, 5)):
                    if p.poll() is None:
                        try:
                            os.killpg(p.pid, s)
                            p.wait(wait)
                        except (ProcessLookupError, subprocess.TimeoutExpired):
                            pass
            if running and not stop.is_set():
                raise Fault(f"xsch.py {what} did not finish within {LIMIT:g} s and was stopped (setting: environment variable XSCH_TIMEOUT).")
            for f in (out, err):
                f.seek(0)
            return p.returncode, out.read().decode(errors="replace"), err.read().decode(errors="replace")

    def read(self, project, file, _):
        p = os.path.realpath(os.path.join(project, file))
        if not p.startswith(os.path.realpath(project) + os.sep) or not p.endswith((".json", ".py", ".sch", ".sym", ".spice", ".md")):
            raise Fault("Only text files inside the project can be read: .json, .py, .sch, .sym, .spice, .md")
        if not os.path.exists(p):
            raise Fault(f"There is no {file}.")
        with open(p, errors="replace") as f:
            return f.read()

    def save(self, project, file, t):
        if not re.fullmatch(r"(programs|sim)/\w[\w.-]*\.json|reference/\w[\w.-]*\.spice", file):
            raise Fault(f"{file} cannot be written here; only programs/<name>.json, sim/<cell>.json and reference/<name>.spice can.")
        if not os.path.exists(os.path.join(project, "xsch.json")):
            raise Fault(f"{project} is no project: it has no xsch.json. Make one with xsch_init.")
        if file.endswith(".json"):
            try:
                json.loads(t)
            except ValueError as e:
                raise Fault(f"This is no valid JSON: {e}. Nothing was written.") from None
        p = os.path.join(project, file)
        if not os.path.realpath(p).startswith(os.path.realpath(project) + os.sep):
            raise Fault(f"{file} leads out of the project.")
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w") as f:
            f.write(t)
        return f"-> {file}, {len(t.splitlines())} lines"

    # ---- the loop --------------------------------------------------------------------------------------------------------------------------
    def serve(self):
        """Reads until the client closes the input, then ends what still runs."""
        threading.Thread(target=self.work, daemon=True).start()
        for ln in sys.stdin:
            if not ln.strip():
                continue
            try:
                m = json.loads(ln)
            except ValueError:
                self.send(dict(jsonrpc="2.0", id=None, error=dict(code=-32700, message="This line is no JSON.")))
                continue
            for x in m if isinstance(m, list) else [m]:               # several messages in one line, as the protocol of March 2025 allows, are answered one by one
                a = self.receive(x)
                if a:
                    self.send(a)
        busy = list(self.stops.values())
        for s in busy:
            s.set()
        end = time.time() + 20
        while busy and self.stops and time.time() < end:
            time.sleep(0.05)


def text(t):
    return dict(type="text", text=t if len(t) <= LONG else t[:LONG] + f"\n... cut here: {len(t)} letters in all. Ask for a part, or read the file.")


def image(path):
    """A picture as the protocol sends it, not larger than a model can see."""
    from PIL import Image
    with Image.open(path) as im:
        im = im.convert("RGB")
        im.thumbnail((SIDE, SIDE), Image.LANCZOS)
        b = io.BytesIO()
        im.save(b, "PNG", optimize=True)
    return dict(type="image", data=base64.b64encode(b.getvalue()).decode(), mimeType="image/png")


def page(name):
    p = os.path.join(SKILL, "SKILL.md") if name == "SKILL" else os.path.join(SKILL, "references", os.path.basename(name) + ".md")
    if not os.path.exists(p):
        raise Fault(f"There is no page {name}. SKILL names them all.")
    with open(p) as f:
        t = f.read()
    return dict(content=[text(t.split("---\n", 2)[2].strip() if name == "SKILL" else t)])


def main():
    ap = argparse.ArgumentParser(prog="server.py", description="MCP server for schematics in xschem, over standard input and output.")
    ap.add_argument("--project", default=os.environ.get("XSCH_PROJECT"), help="the project that is meant when a call names none")
    a = ap.parse_args()
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))
    Server(a.project and os.path.abspath(os.path.expanduser(a.project))).serve()


if __name__ == "__main__":
    main()
