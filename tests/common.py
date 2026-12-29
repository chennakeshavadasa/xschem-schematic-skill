"""What the tests share: where the package lies, what is installed, and a copy of the example to put faults into."""
import json
import os
import shutil
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(ROOT, "skills", "xschem-schematics")
SCRIPTS = os.path.join(SKILL, "scripts")
sys.path.insert(0, SCRIPTS)
from xsch import Problem, Project, pdk, tools  # noqa: E402

EXAMPLES = os.path.join(ROOT, "examples")
EXAMPLE = os.path.join(EXAMPLES, "ota5t")
KIT = pdk.load("ihp-sg13g2")


def lacking(*programs):
    """What is missing for a test, as a text; empty when everything is there."""
    gone = [p for p in programs if not tools.find(p)]
    try:
        tools.sharedir()
    except Problem:
        gone.append("the symbols of xschem")
    return ", ".join(gone + ([] if KIT.root(False) else ["the IHP kit (PDK_ROOT)"]))


def needs(*programs):
    """A test that is skipped, and says so, when a program or the kit is missing."""
    gone = lacking(*programs)
    return unittest.skipIf(gone, f"not installed: {gone}")


class Copy:
    """A copy of an example in a folder of its own, for as long as the block runs."""
    def __init__(self, example="ota5t"):
        self.example = os.path.join(EXAMPLES, example)

    def __enter__(self):
        self.folder = tempfile.mkdtemp(prefix="xsch_test_")
        shutil.copytree(self.example, self.folder, dirs_exist_ok=True, ignore=shutil.ignore_patterns("cache", "*.raw", "__pycache__", "*_window.png", "*.spice~"))
        return self

    def __exit__(self, *_):
        shutil.rmtree(self.folder, ignore_errors=True)

    def path(self, f):
        return os.path.join(self.folder, f)

    def read(self, f):
        with open(self.path(f)) as g:
            return g.read()

    def write(self, f, t):
        os.makedirs(os.path.dirname(self.path(f)), exist_ok=True)
        with open(self.path(f), "w") as g:
            g.write(t)

    def add(self, f, *lines):
        """Puts lines at the end of a file."""
        self.write(f, self.read(f) + "\n".join(lines) + "\n")

    def change(self, f, old, new, times=1):
        """Replaces a text; it has to be there."""
        t = self.read(f)
        if old not in t:
            raise AssertionError(f"{f} has no '{old}': the planted fault does not fit the example any more")
        self.write(f, t.replace(old, new, times))

    def setting(self, **kw):
        self.write("xsch.json", json.dumps({**json.loads(self.read("xsch.json")), **kw}))

    def project(self):
        return Project(self.folder)
