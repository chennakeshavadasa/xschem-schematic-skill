"""The pages: plain letters, links that lead somewhere, every rule, call, setting and key described as the code has it, and examples that run."""
import inspect
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest

from common import KIT, ROOT, SCRIPTS, SKILL, Project, needs
from xsch import Sheet, build, check, describe, pdk, project, sim, starter, strokes

PAGES = os.path.join(SKILL, "references")


def published():
    """Every file that git would publish; without git every file of the folder."""
    r = subprocess.run(["git", "ls-files", "-co", "--exclude-standard"], cwd=ROOT, capture_output=True, text=True)
    if r.returncode == 0:
        return [f for f in r.stdout.splitlines() if os.path.isfile(os.path.join(ROOT, f))]
    return [os.path.relpath(os.path.join(d, f), ROOT) for d, _, fs in os.walk(ROOT) for f in fs if "__pycache__" not in d and "cache" not in d]


def read(*p):
    with open(os.path.join(*p), encoding="utf-8") as f:
        return f.read()


def block(page, kind, n=0):
    """The nth block of code of this kind on a page."""
    return re.findall(rf"^```{kind}\n(.*?)^```", read(PAGES, page), re.S | re.M)[n]


class Text(unittest.TestCase):
    def test_letters(self):
        """Plain ASCII: no long dashes, no curved quotation marks. And no path of one machine."""
        for f in published():
            if f.endswith(".png"):
                continue
            t = read(ROOT, f)
            self.assertEqual([c for c in t if ord(c) > 126 or ord(c) < 32 and c not in "\n\t"][:5], [], f)
            if f != "tests/test_text.py":
                self.assertIsNone(re.search(r"/root/|/home/\w|/tmp/\w|/Users/\w", t), f)

    def test_front_matter(self):
        """What the specification of skills asks for."""
        t = read(SKILL, "SKILL.md")
        head = dict(re.findall(r"^(\w[\w-]*): *(.*)$", t.split("---\n")[1], re.M))
        self.assertEqual(head["name"], os.path.basename(SKILL))
        self.assertRegex(head["name"], r"^[a-z0-9]+(-[a-z0-9]+)*$")
        self.assertTrue(1 <= len(head["description"]) <= 1024, len(head["description"]))
        self.assertTrue(len(head["compatibility"]) <= 500, len(head["compatibility"]))
        self.assertLess(len(t.splitlines()), 500)

    def test_links(self):
        """Every link inside the repository leads to a file, and to a heading that is there."""
        slug = lambda h: re.sub(r"[^\w\- ]", "", h.strip().lower()).replace(" ", "-")  # noqa: E731
        for f in (f for f in published() if f.endswith(".md")):
            here = os.path.dirname(os.path.join(ROOT, f))
            for to in re.findall(r"\]\((?!https?:)([^)\s]+)\)", re.sub(r"```.*?```", "", read(ROOT, f), flags=re.S)):
                file, _, head = to.partition("#")
                p = os.path.normpath(os.path.join(here, file)) if file else os.path.join(ROOT, f)
                self.assertTrue(os.path.exists(p), f"{f}: {to}")
                if head:
                    self.assertIn(head, [slug(h) for h in re.findall(r"^#+ (.*)$", read(p), re.M)], f"{f}: {to}")
        for p in os.listdir(PAGES):
            self.assertIn(f"references/{p}", read(SKILL, "SKILL.md"), "a page that SKILL.md does not name is not found")

    def test_commands(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("command_line", os.path.join(SCRIPTS, "xsch.py"))
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        sub = next(a for a in m.parser()._actions if a.dest == "command")
        for c in sub.choices:
            self.assertRegex(read(SKILL, "SKILL.md"), rf"[`$ ]{c}[` ]", c)


class Described(unittest.TestCase):
    def test_every_rule(self):
        """The table of drawing.md is the one of the code, word for word."""
        rows = re.findall(r"^\| `([a-z-]+)` \| (.*?) \| (.*?) \|$", read(PAGES, "drawing.md"), re.M)
        self.assertEqual({r[0]: (r[1], r[2]) for r in rows if r[0] in check.RULES}, {k: tuple(x.replace("|", "\\|") for x in v) for k, v in check.RULES.items()})

    def test_number_of_rules(self):
        self.assertIn(f"against {len(check.RULES)} rules", read(ROOT, "README.md"))

    def test_every_call(self):
        """kit.md has every call of a sheet with its values as they are in the code; every stroke of a symbol stands in symbols.md."""
        t = read(PAGES, "kit.md")
        shown = {}
        for n, args in re.findall(r"`s\.(\w+)\(([^`]*)\)`(?=[,; |])", t[t.index("| Call |"):]):
            shown.setdefault(n, args)                                 # the first one is the call as it is; the others are examples
        for n, f in inspect.getmembers(Sheet, inspect.isfunction):
            if n.startswith("_") or n == "write":
                continue
            self.assertIn(n, shown, f"kit.md does not show s.{n}()")
            p = [q for k, q in enumerate(inspect.signature(f).parameters.values()) if k]
            name = lambda v: {0: "BG", 1: "WIRE", 3: "TEXT", 4: "DEV", 9: "SPEC", 15: "OP", 21: "S2"}[v]  # noqa: E731
            want = ", ".join(("**" if q.kind is q.VAR_KEYWORD else "*" if q.kind is q.VAR_POSITIONAL else "") + q.name + ("" if q.default is q.empty else "=" + (name(q.default) if q.name in ("layer", "head") else json.dumps(q.default) if isinstance(q.default, str) else repr(q.default))) for q in p)
            self.assertEqual(shown[n], want, n)
        for c in describe.CALLS:
            self.assertTrue(hasattr(Sheet, c), c)
        y = read(PAGES, "symbols.md")
        for n in describe.STROKES:
            self.assertRegex(y, rf"`Y\.{n}\(", n)
            self.assertTrue(callable(getattr(strokes, n)), n)

    def test_every_setting(self):
        for k in project.DEFAULT:
            self.assertIn(f"`{k}`", read(PAGES, "kit.md"), k)
        for k in sim.KEYS:
            self.assertIn(f"`{k}`", read(PAGES, "benches.md"), k)
        for k, v in vars(pdk.Kit).items():
            if not k.startswith("_"):
                self.assertRegex(read(PAGES, "new-process.md"), rf"`(\w+`, `)*{k}\b", k)


@needs("xschem", "ngspice")
class Examples(unittest.TestCase):
    """The program, the conditions and the description that the pages show, in a new project."""
    @classmethod
    def setUpClass(cls):
        cls.folder = tempfile.mkdtemp(prefix="xsch_test_")
        for kind in ("python", "json"):
            starter.init(os.path.join(cls.folder, kind), KIT.name, "Your Name")
        for f, t in (("python/programs/inv.py", block("kit.md", "python")), ("python/sim/inv.json", block("benches.md", "json")), ("json/programs/inv.json", block("kit.md", "json"))):
            with open(os.path.join(cls.folder, f), "w") as g:
                g.write(t)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.folder, ignore_errors=True)

    def test_program(self):
        p = Project(os.path.join(self.folder, "python"))
        for _ in range(2):
            self.assertEqual([b for P in build.programs(p) for b in build.build(p, P)], [])
            rec = sim.simulate(p, "inv", 2)
        self.assertEqual([k for k, c in rec["checks"].items() if not c["ok"]], [])
        self.assertEqual(len(rec["rows"]), 45)
        for P in build.programs(p):
            build.build(p, P)
        self.assertEqual([f.show() for f in check.check(p)[0]], [])

    def test_description(self):
        """The description in JSON gives the same sheet and the same symbol as the program."""
        a, b = (Project(os.path.join(self.folder, k)) for k in ("python", "json"))
        for p in (a, b):
            for P in build.programs(p):
                shutil.rmtree(p.path("results"), ignore_errors=True)
                build.draw(p, P)
        self.assertEqual(read(a.path("cells/inv.sym")), read(b.path("cells/inv.sym")))
        self.assertEqual(read(a.path("cells/inv.sch")), read(b.path("cells/inv.sch")).replace("programs/inv.json", "programs/inv.py"))

    def test_symbols(self):
        """The programs of the other pages draw symbols without a finding."""
        d = os.path.join(self.folder, "more")
        starter.init(d, KIT.name, "Your Name")
        p = Project(d)
        for n, t in enumerate(re.findall(r"^```python\n(.*?)^```", read(PAGES, "symbols.md"), re.S | re.M)):
            with open(os.path.join(d, "programs", f"p{n}.py"), "w") as f:
                f.write(t)
        for P in build.programs(p):
            build.draw(p, P)
            for ref in P.symbols:
                self.assertEqual([x for x in check.symbol(p, ref) if x[0] != "no-sheet"], [], ref)


class Digits(unittest.TestCase):
    def test_few(self):
        """Sizes for a drawing: two significant digits, whole numbers stay as they are."""
        from xsch import few
        for v, r in ((4.00759, 4), (1.385, 1.4), (0.13, 0.13), (0.5249, 0.52), (119, 119), (9.96, 10), (2.0, 2), ("1.11", 1.1)):
            self.assertEqual(few(v), r)
        self.assertEqual(f"{few(4.00759):g}", "4")
        self.assertEqual(few(4.00759, 3), 4.01)

if __name__ == "__main__":
    unittest.main()
