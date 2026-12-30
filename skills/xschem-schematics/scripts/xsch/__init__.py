"""Schematics for xschem, drawn by programs: sheets, symbols, netlists, pictures, checks, simulations and records.

A drawing program needs only this:

    from xsch import Sheet, few, symbol, strokes as Y

Everything else is used through the command line, xsch.py. Nothing here knows a process: that is the job of the adapters in xsch/pdk."""
from . import layers, strokes  # noqa: F401
from .bus import names  # noqa: F401
from .project import Project, current  # noqa: F401
from .sheet import Sheet  # noqa: F401
from .strokes import symbol  # noqa: F401
from .tools import Problem  # noqa: F401
from .values import few  # noqa: F401

__version__ = "1.2"
