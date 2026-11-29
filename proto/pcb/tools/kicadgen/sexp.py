"""Minimal S-expression reader and writer for KiCad files (.kicad_sym, .kicad_sch,
.kicad_mod, .kicad_pcb). No KiCad needed; plain Python 3.

A parsed list keeps atoms as `str` and quoted strings as `Q` (a str subclass), so
writing a file back keeps the quoting KiCad expects.
"""
from __future__ import annotations


class Q(str):
    """A quoted string atom."""


def _tokens(text: str):
    i, n = 0, len(text)
    while i < n:
        c = text[i]
        if c in " \t\r\n":
            i += 1
        elif c == "(" or c == ")":
            yield c
            i += 1
        elif c == '"':
            j = i + 1
            buf = []
            while j < n:
                d = text[j]
                if d == "\\" and j + 1 < n:
                    nxt = text[j + 1]
                    buf.append({"n": "\n", "t": "\t", '"': '"', "\\": "\\"}.get(nxt, "\\" + nxt))
                    j += 2
                    continue
                if d == '"':
                    break
                buf.append(d)
                j += 1
            yield Q("".join(buf))
            i = j + 1
        else:
            j = i
            while j < n and text[j] not in " \t\r\n()\"":
                j += 1
            yield text[i:j]
            i = j


def loads(text: str):
    """Parse one S-expression (the whole file) into nested lists."""
    stack = [[]]
    for tok in _tokens(text):
        if tok == "(" and not isinstance(tok, Q):
            stack.append([])
        elif tok == ")" and not isinstance(tok, Q):
            done = stack.pop()
            stack[-1].append(done)
        else:
            stack[-1].append(tok)
    if len(stack) != 1 or len(stack[0]) != 1:
        raise ValueError("unbalanced S-expression")
    return stack[0][0]


def load(path: str):
    with open(path, encoding="utf-8") as f:
        return loads(f.read())


def _atom(a) -> str:
    if isinstance(a, Q):
        return '"' + a.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'
    if isinstance(a, bool):
        return "yes" if a else "no"
    if isinstance(a, float):
        s = f"{a:.6f}".rstrip("0").rstrip(".")
        return "0" if s in ("-0", "") else s
    return str(a)


def dumps(node, indent: int = 0) -> str:
    """Write nested lists in KiCad's layout: one child list per line, tabs."""
    if not isinstance(node, list):
        return _atom(node)
    head = [x for x in node if not isinstance(x, list)]
    kids = [x for x in node if isinstance(x, list)]
    tabs = "\t" * indent
    s = tabs + "(" + " ".join(_atom(x) for x in head)
    # short leaf lists such as (at 1 2 0) or (xy 1 2) stay on one line
    if kids and all(not any(isinstance(y, list) for y in k) and len(k) <= 4 for k in kids) and len(kids) <= 2 and len(s) < 60:
        return s + " " + " ".join(dumps(k, 0) for k in kids) + ")"
    if not kids:
        return s + ")"
    out = [s]
    for k in kids:
        out.append(dumps(k, indent + 1))
    return "\n".join(out) + "\n" + tabs + ")"


def find(node, key):
    """First direct child list whose head is `key`, or None."""
    for x in node:
        if isinstance(x, list) and x and x[0] == key:
            return x
    return None


def find_all(node, key):
    return [x for x in node if isinstance(x, list) and x and x[0] == key]


def walk(node):
    """Yield every list in the tree, depth first."""
    if isinstance(node, list):
        yield node
        for x in node:
            yield from walk(x)
