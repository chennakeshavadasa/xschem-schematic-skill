"""A raw file of ngspice of any size, made small enough for a window: only the signals that are asked for are read, each in at most 2 x bins points, the lowest and the highest value of every piece of the time axis, so that no
peak is lost. A file of 1 GB takes a few seconds."""
import os
import re

from .tools import Problem


def head(path):
    """(names, number of points, place where the numbers begin, complex or not)"""
    with open(path, "rb") as f:
        b = f.read(1 << 20)
    if b"Binary:\n" not in b:
        raise Problem(f"{path} is no binary raw file of ngspice (a bench that sets filetype=ascii writes another form).")
    i = b.index(b"Binary:\n")
    h = b[:i].decode(errors="replace")
    n = int(re.search(r"No\. Variables:\s*(\d+)", h)[1])
    names = [ln.split()[1] for ln in h[h.index("\nVariables:") + 11:].strip("\n").splitlines()[:n]]
    cx = "complex" in re.search(r"^Flags:(.*)$", h, re.M)[1]
    return names, (os.path.getsize(path) - i - 8) // (8 * n * (2 if cx else 1)), i + 8, cx


def curves(path, wanted, bins=4000):
    """[(name, x, y)] of the signals; after an ac analysis y is the size in dB."""
    import numpy as np
    names, n, start, cx = head(path)
    lost = [w for w in wanted if w not in names]
    if lost:
        raise Problem(f"{path} has no signal {', '.join(lost)}. Without names this command lists what there is.")
    if not n:
        raise Problem(f"{path} holds no point yet.")
    a = np.memmap(path, dtype="<f8", mode="r", offset=start, shape=(n, len(names) * (2 if cx else 1)))
    col = lambda k: np.array(a[:, 2 * k]) + 1j * np.array(a[:, 2 * k + 1]) if cx else np.array(a[:, k])  # noqa: E731
    x, out = np.real(col(0)), []
    for w in wanted:
        y = col(names.index(w))
        y = 20 * np.log10(np.abs(y) + 1e-30) if cx else y
        if n > 2 * bins:
            e = np.linspace(0, n, bins + 1).astype(int)
            i = np.unique(np.concatenate([[0, n - 1]] + [(s + np.argmin(y[s:t]), s + np.argmax(y[s:t])) for s, t in zip(e[:-1], e[1:])]))
            out.append((w, x[i], y[i]))
        else:
            out.append((w, x, y))
    return out


def text(path, wanted, bins=4000):
    """The curves in the form of waves/<sheet>.txt, which the viewer reads; the time in us."""
    first, q = head(path)[0][0], curves(path, wanted, bins)
    k, unit = (1e6, "us") if first == "time" else (1.0, first)
    out = [f"plot\t1\t{os.path.basename(path)}\t{unit}\t{q[0][1][0] * k:.8g}\t{q[0][1][-1] * k:.8g}"]
    for w, x, y in q:
        out += [f"curve\t{w}\t{'A' if w.startswith('i(') or '#branch' in w else 'V'}", " ".join(f"{v * k:.8g}" for v in x), " ".join(f"{v:.5g}" for v in y)]
    return "\n".join(out)
