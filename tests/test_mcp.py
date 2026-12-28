"""The MCP server as a client sees it: one line of JSON for each message, over standard input and output."""
import base64
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
import time
import unittest
import uuid

from common import KIT, ROOT, SKILL, Copy, needs

SERVER = os.path.join(ROOT, "mcp", "server.py")


class Client:
    """A client as small as possible: starts the server, sends requests, waits for the answers."""
    def __init__(self, *args):
        self.mark = f"XSCH_TEST={uuid.uuid4()}"
        k, v = self.mark.split("=")
        self.p = subprocess.Popen([sys.executable, SERVER, *args], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, env={**os.environ, k: v}, cwd=tempfile.gettempdir())
        self.n, self.got, self.other, self.new = 0, {}, [], threading.Condition()
        threading.Thread(target=self.listen, daemon=True).start()

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.p.stdin.close()
        self.p.wait(30)
        self.p.stdout.close()
        self.p.stderr.close()

    def listen(self):
        for ln in self.p.stdout:
            m = json.loads(ln)                                        # whatever is no JSON on this channel is a fault
            with self.new:
                if m.get("id") is not None and "method" not in m:
                    self.got[m["id"]] = m
                else:
                    self.other.append(m)
                self.new.notify_all()

    def line(self, t):
        self.p.stdin.write(t + "\n")
        self.p.stdin.flush()

    def ask(self, method, **params):
        """Sends a request and gives its number."""
        self.n += 1
        self.line(json.dumps(dict(jsonrpc="2.0", id=self.n, method=method, params=params)))
        return self.n

    def wait(self, n, seconds=120):
        with self.new:
            if not self.new.wait_for(lambda: n in self.got, seconds):
                raise AssertionError(f"no answer to request {n} within {seconds} s")
            return self.got[n]

    def call(self, tool, **given):
        """(texts and pictures of the answer, whether it is an error)"""
        r = self.wait(self.ask("tools/call", name="xsch_" + tool, arguments=given))["result"]
        return r["content"], r.get("isError", False)

    def left(self):
        """Programs that this server started and that still run."""
        o = []
        for d in os.listdir("/proc"):
            if d.isdigit() and int(d) != self.p.pid:
                try:
                    with open(f"/proc/{d}/environ", "rb") as f, open(f"/proc/{d}/stat") as g:
                        if self.mark.encode() in f.read() and g.read().rsplit(")", 1)[1].split()[0] != "Z":
                            o.append(int(d))
                except OSError:
                    pass
        return o


class Protocol(unittest.TestCase):
    def test_hello(self):
        for asked, answered in (("2025-06-18", "2025-06-18"), ("2024-11-05", "2024-11-05"), ("1999-01-01", "2025-11-25")):
            with Client() as c:
                r = c.wait(c.ask("initialize", protocolVersion=asked, capabilities={}, clientInfo=dict(name="test", version="1")))["result"]
                self.assertEqual(r["protocolVersion"], answered)
                self.assertIn("tools", r["capabilities"])
                self.assertIn("xsch_guide", r["instructions"])
                c.line(json.dumps(dict(jsonrpc="2.0", method="notifications/initialized")))
                self.assertEqual(c.wait(c.ask("ping"))["result"], {})

    def test_tools(self):
        """Every command of xsch.py is a tool, with a description and the arguments that it needs."""
        with Client() as c:
            t = {x["name"]: x for x in c.wait(c.ask("tools/list"))["result"]["tools"]}
        with open(os.path.join(SKILL, "SKILL.md")) as f:
            for n in re.findall(r"^\| `(\w+)[ `]", f.read(), re.M):
                self.assertIn("xsch_" + n, t)
        for x in t.values():
            self.assertRegex(x["name"], r"^[a-z_]{1,64}$")
            self.assertGreater(len(x["description"]), 20, x["name"])
            self.assertLessEqual(set(x["inputSchema"]["required"]), set(x["inputSchema"]["properties"]))
        need = {n[5:]: sorted(x["inputSchema"]["required"]) for n, x in t.items()}
        self.assertEqual((need["simulate"], need["compare"], need["check"], need["init"], need["doctor"], need["symbol"]), (["cell", "project"], ["drawn", "project", "reference"], ["project"], ["folder"], [], ["project", "ref"]))
        self.assertEqual(t["xsch_picture"]["inputSchema"]["properties"]["part"]["minItems"], 4)
        self.assertFalse(t["xsch_draw"]["annotations"]["readOnlyHint"])
        with Client("--project", ROOT) as c:
            t = {x["name"]: x for x in c.wait(c.ask("tools/list"))["result"]["tools"]}
            self.assertEqual(t["xsch_simulate"]["inputSchema"]["required"], ["cell"], "a project that the server was started with need not be named")

    def test_faults(self):
        """What is wrong is said; the server goes on."""
        with Client() as c:
            self.assertEqual(c.wait(c.ask("resources/list"))["error"]["code"], -32601)
            self.assertEqual(c.wait(c.ask("tools/call", name="xsch_nothing", arguments={}))["error"]["code"], -32602)
            c.line("this is no JSON")
            c.line('{"jsonrpc": "2.0", "id": 77, "method": "ping"}')
            c.wait(77)
            self.assertEqual([m["error"]["code"] for m in c.other], [-32700])
            for tool, given, says in (("check", {}, "needs project"), ("check", dict(project="here"), "full path"), ("check", dict(project="/no/such/folder"), "no folder"), ("symbol", dict(project=ROOT, ref="nmos"), "is no project"),
                                      ("rules", dict(colour="red"), "no argument colour"), ("guide", dict(page="../../README"), "no page")):
                t, bad = c.call(tool, **given)
                self.assertTrue(bad, tool)
                self.assertIn(says, t[0]["text"])

    def test_pages_and_rules(self):
        with Client() as c:
            for f in sorted(os.listdir(os.path.join(SKILL, "references"))):
                t, bad = c.call("guide", page=f[:-3])
                with open(os.path.join(SKILL, "references", f)) as g:
                    self.assertEqual((t[0]["text"], bad), (g.read(), False))
            self.assertIn("## Order of the work", c.call("guide")[0][0]["text"])
            self.assertIn("repair:", c.call("rules")[0][0]["text"])

    def test_files(self):
        """Only the three kinds of files are written, and nothing outside the project is read or written."""
        with Copy() as e, Client("--project", e.folder) as c:
            t, bad = c.call("save", file="sim/new.json", text='{"measures": {}}')
            self.assertFalse(bad, t)
            self.assertEqual(c.call("read", file="sim/new.json")[0][0]["text"], '{"measures": {}}')
            os.symlink(tempfile.gettempdir(), e.path("programs/out"))
            for file, t in (("programs/x.py", "pass"), ("xsch.json", "{}"), ("../x.json", "{}"), ("programs/../../x.json", "{}"), ("sim/x.json", "no json"), ("sim/.x.json", "{}")):
                self.assertTrue(c.call("save", file=file, text=t)[1], file)
            for file in ("../../etc/passwd", "/etc/passwd", "programs/out/x.json", "nothing.json"):
                self.assertTrue(c.call("read", file=file)[1], file)


@needs("xschem", "ngspice", "Xvfb")
class Work(unittest.TestCase):
    def size(self, content):
        from PIL import Image
        p = [x for x in content if x["type"] == "image"]
        self.assertEqual([x["mimeType"] for x in p], ["image/png"] * len(p))
        return [Image.open(io.BytesIO(base64.b64decode(x["data"]))).size for x in p]

    def test_from_nothing(self):
        """A client without files of its own: a project, a cell in JSON as in kit.md, its picture, the check."""
        with open(os.path.join(SKILL, "references", "kit.md")) as f:
            inv = re.search(r"^```json\n(.*?)^```", f.read(), re.S | re.M)[1]
        with tempfile.TemporaryDirectory(prefix="xsch_test_") as d, Client() as c:
            p = os.path.join(d, "chip")
            self.assertFalse(c.call("init", folder=p, pdk=KIT.name, authors="Your Name")[1])
            self.assertFalse(c.call("save", project=p, file="programs/inv.json", text=inv)[1])
            t, bad = c.call("draw", project=p)
            self.assertFalse(bad, t)
            self.assertIn("-> cells/inv.sch", t[0]["text"])
            self.assertIn(".subckt inv a y VDD VSS", c.call("netlist", project=p, name="inv")[0][0]["text"])
            t, bad = c.call("check", project=p, names=["inv"])
            self.assertFalse(bad, "findings are an answer, no error")
            self.assertIn("[no-results]", t[0]["text"])
            t, bad = c.call("picture", project=p, names=["inv"])
            self.assertFalse(bad, t)
            self.assertEqual(max(self.size(t)[0]), 1600)
            t = c.call("picture", project=p, names=["inv"], part=[100, 80, 440, 420])[0]
            self.assertEqual(self.size(t), [(680, 680)])
            self.assertEqual(os.listdir(os.path.join(p, "pictures")), ["inv.png"], "a part is not kept in the project")

    def test_simulate_and_stop(self):
        """The server answers while a call runs; a call that is cancelled ends with everything it started, and the next one works."""
        with Copy() as e, Client("--project", e.folder) as c:
            n = c.ask("tools/call", name="xsch_simulate", arguments=dict(cell="ota5t", jobs=2, fresh=True))
            end = time.time() + 30
            while len(c.left()) < 2 and time.time() < end:            # xsch.py and an ngspice
                time.sleep(0.1)
            time.sleep(2)
            start = time.time()
            c.wait(c.ask("ping"), 5)
            self.assertLess(time.time() - start, 1)
            c.line(json.dumps(dict(jsonrpc="2.0", method="notifications/cancelled", params=dict(requestId=n, reason="test"))))
            t, bad = c.call("table", cell="ota5t")
            self.assertLess(time.time() - start, 15)
            self.assertFalse(bad)
            self.assertIn("| Voltage gain | 28.3 dB |", t[0]["text"])
            self.assertEqual(c.left(), [])
            self.assertNotIn(n, c.got, "a cancelled call has no answer")
            t, bad = c.call("simulate", cell="ota5t", jobs=2)
            self.assertFalse(bad, t)
            self.assertIn("Unity-gain frequency", t[0]["text"])
            c.ask("tools/call", name="xsch_simulate", arguments=dict(cell="ota5t", jobs=2, fresh=True))
            time.sleep(2)
            c.p.stdin.close()                                         # the client goes away in the middle of a call
            self.assertEqual(c.p.wait(30), 0)
            self.assertEqual(c.left(), [])


if __name__ == "__main__":
    unittest.main()
