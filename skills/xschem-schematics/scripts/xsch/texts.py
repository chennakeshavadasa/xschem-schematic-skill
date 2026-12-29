"""Texts as the window of xschem draws them, and the file format of xschem: the objects of a file, their attributes, the characters that need a backslash.

A text of size s is 52 s high (in units of the drawing). Its width is measured with the font that the project's xschemrc sets, Liberation Sans; Arial has the same widths."""
import functools
import os
import re

from .tools import Problem

HEAD = "v {xschem version=3.4.7 file_version=1.2}\n"
EM = 52                                                           # height of a text of size 1
LINE = 1.22                                                       # distance of two lines of a text, in heights
LOWER = 0.22                                                      # part of a line's height below the letters: only g, p, y and the like reach into it
FONTS = [os.path.join(d, n) for d, n in (
    ("/usr/share/fonts/truetype/liberation", "LiberationSans-{}.ttf"), ("/usr/share/fonts/truetype/liberation2", "LiberationSans-{}.ttf"), ("/usr/share/fonts/liberation", "LiberationSans-{}.ttf"),
    ("/usr/share/fonts/liberation-sans", "LiberationSans-{}.ttf"), ("/usr/share/fonts/TTF", "LiberationSans-{}.ttf"), ("/usr/local/share/fonts", "LiberationSans-{}.ttf"),
    (os.path.expanduser("~/.local/share/fonts"), "LiberationSans-{}.ttf"), (os.path.expanduser("~/.fonts"), "LiberationSans-{}.ttf"), ("/Library/Fonts", "LiberationSans-{}.ttf"),
    ("/System/Library/Fonts/Supplemental", "Arial {}.ttf"))]


def fontfile(bold=False):
    """The file of the font, or None."""
    for f in ([os.path.join(os.environ["XSCH_FONTS"], "LiberationSans-{}.ttf")] if "XSCH_FONTS" in os.environ else []) + FONTS:
        p = f.format("Bold" if bold else "Regular").replace(" Regular", "")
        if os.path.exists(p):
            return p
    return None


@functools.lru_cache(None)
def _font(bold):
    try:
        from PIL import ImageFont
    except ImportError:
        raise Problem("The Python package Pillow is missing: pip install pillow (the kit measures texts and makes pictures with it).") from None
    p = fontfile(bold)
    if not p:
        raise Problem("The font Liberation Sans is missing: the width of a text is measured with it. Debian and Ubuntu: apt-get install fonts-liberation. Or set XSCH_FONTS to a folder with LiberationSans-Regular.ttf and "
                      "LiberationSans-Bold.ttf.")
    return ImageFont.truetype(p, 1000)


@functools.lru_cache(20000)
def width(t, size, bold=False):
    """Width of the longest line of a text, as the window shows it at the most: seen from far away its letters are up to 6 % wider, because each takes a whole number of dots."""
    return 1.06 * max((_font(bool(bold)).getlength(x) for x in t.split("\n")), default=0.0) / 1000 * EM * size


def height(t, size):
    return (1 + LINE * t.count("\n")) * EM * size


def wrap(t, size, w, bold=False):
    """The text in lines that fit the width; a line that begins with '- ' hangs."""
    out = []
    for par in t.split("\n"):
        hang, cur = "  " if par.startswith("- ") else "", ""
        for word in par.split(" "):
            new = (cur + " " + word) if cur else word
            if cur and width(new, size, bold) > w:
                out.append(cur)
                cur = hang + word
            else:
                cur = new
        out.append(cur)
    return out


def esc(t):
    return t.replace("\\", "\\\\").replace("{", "\\{").replace("}", "\\}")


def unesc(t):
    return re.sub(r"\\([{}\\])", r"\1", t)


def attrs(a):
    """The attributes of an instance as xschem writes them. A quotation mark or a backslash inside a value gets a backslash, and the file doubles that one: two stand before a quotation mark. Without them the value ends there, and
    the rest of a block of code is lost without a message."""
    out = []
    for k, v in a.items():
        v = f"{v:g}" if isinstance(v, float) else str(v)
        v = esc(v.replace("\\", "\\\\").replace('"', '\\"'))
        out.append(f'{k}="{v}"' if re.search(r"\s", v) or v == "" else f"{k}={v}")
    return " ".join(out)


def attributes(a):
    """{name: value} of a list of attributes; a value with spaces stands in quotation marks."""
    return {k: re.sub(r"\\(.)", r"\1", v[1:-1] if v.startswith('"') else v, flags=re.S) for k, v in re.findall(r'([\w.]+)=("(?:[^"\\]|\\.)*"|(?:[^\s\\]|\\.)+)', unesc(a), re.S)}


def records(t):
    """The objects of an xschem file, in its order: (letter, [fields]). Braces nest, a backslash takes the next character with it. A symbol that is embedded in a sheet (between lines '[' and ']') is left out."""
    t = re.sub(r"^\[\n.*?^\]\n", "", t, flags=re.S | re.M)
    i, n, out = 0, len(t), []
    while i < n:
        if t[i].isspace():
            i += 1
            continue
        kind, fields, i = t[i], [], i + 1
        while i < n and t[i] != "\n":
            if t[i] == "{":
                d, j = 1, i + 1
                while d:
                    if j >= n:
                        raise Problem("This is no file of xschem, or it is cut off: a brace is not closed.")
                    if t[j] == "\\":
                        j += 1
                    elif t[j] == "{":
                        d += 1
                    elif t[j] == "}":
                        d -= 1
                    j += 1
                fields.append(t[i + 1:j - 1])
                i = j
            elif t[i].isspace():
                i += 1
            else:
                j = i
                while j < n and not t[j].isspace() and t[j] != "{":
                    j += 1
                fields.append(t[i:j])
                i = j
        out.append((kind, fields))
    return out
