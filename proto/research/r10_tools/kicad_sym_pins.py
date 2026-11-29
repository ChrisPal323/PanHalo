#!/usr/bin/env python3
"""Print the pin table of one symbol (or all matching a substring) from a
KiCad 6+ .kicad_sym library or from the lib_symbols section of a .kicad_sch.

usage: kicad_sym_pins.py FILE SUBSTRING [--csv]
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sexpr


def sym_pins(sym):
    """Return list of (number, name, etype, x, y, angle, unit) for a top-level symbol node."""
    out = []
    for sub in sexpr.walk(sym):
        if sub and sub[0] == 'pin' and len(sub) > 3 and isinstance(sub[1], str):
            etype = sub[1]
            name = None
            number = None
            at = None
            for c in sub:
                if isinstance(c, list) and c:
                    if c[0] == 'name':
                        name = c[1]
                    elif c[0] == 'number':
                        number = c[1]
                    elif c[0] == 'at':
                        at = c[1:]
            if number is not None:
                hide = any((isinstance(c, list) and c and c[0] == 'hide') or c == 'hide' for c in sub)
                out.append((number, name, etype, at, hide))
    return out


def find_symbols(tree, substr):
    res = []
    root = tree[0]
    cands = []
    if root[0] == 'kicad_symbol_lib':
        cands = sexpr.children(root, 'symbol')
    else:
        ls = sexpr.child(root, 'lib_symbols')
        if ls:
            cands = sexpr.children(ls, 'symbol')
    for s in cands:
        if substr.lower() in str(s[1]).lower():
            res.append(s)
    return res


def numkey(p):
    try:
        return (0, int(p[0]))
    except ValueError:
        return (1, p[0])


if __name__ == '__main__':
    path, substr = sys.argv[1], sys.argv[2]
    tree = sexpr.load(path)
    for s in find_symbols(tree, substr):
        pins = sorted(sym_pins(s), key=numkey)
        print("## symbol %s  (%d pins)  file %s" % (s[1], len(pins), path))
        ext = sexpr.child(s, 'extends')
        if ext:
            print("   extends", ext[1])
        for p in pins:
            print("%s\t%s\t%s\t%s%s" % (p[0], p[1], p[2], p[3], '\thidden' if p[4] else ''))
