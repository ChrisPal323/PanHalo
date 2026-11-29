#!/usr/bin/env python3
"""Print the pad table of a .kicad_mod footprint, or of every footprint in a
.kicad_pcb whose name or reference/value matches SUBSTRING.

usage: kicad_fp_pads.py FILE [SUBSTRING]
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sexpr


def pads(fp):
    out = []
    for c in fp:
        if isinstance(c, list) and c and c[0] == 'pad':
            num = c[1]
            ptype = c[2]
            shape = c[3]
            at = size = drill = net = layers = None
            rr = None
            for d in c:
                if isinstance(d, list) and d:
                    if d[0] == 'at':
                        at = d[1:]
                    elif d[0] == 'size':
                        size = d[1:]
                    elif d[0] == 'drill':
                        drill = d[1:]
                    elif d[0] == 'net':
                        net = d[1:]
                    elif d[0] == 'layers':
                        layers = d[1:]
                    elif d[0] == 'roundrect_rratio':
                        rr = d[1]
            out.append(dict(num=num, type=ptype, shape=shape, at=at, size=size, drill=drill, net=net, layers=layers, rr=rr))
    return out


def fp_text(fp, kind):
    for c in fp:
        if isinstance(c, list) and c:
            if c[0] == 'fp_text' and len(c) > 2 and c[1] == kind:
                return c[2]
            if c[0] == 'property' and len(c) > 2 and c[1].lower() == kind:
                return c[2]
    return None


def show(fp, path):
    name = fp[1] if len(fp) > 1 and isinstance(fp[1], str) else '?'
    at = sexpr.child(fp, 'at')
    layer = sexpr.child(fp, 'layer')
    print("## footprint %s  ref=%s value=%s at=%s layer=%s file=%s" % (
        name, fp_text(fp, 'reference'), fp_text(fp, 'value'), at[1:] if at else None,
        layer[1] if layer else None, path))
    for p in pads(fp):
        print("%s\t%s\t%s\tat=%s\tsize=%s\tdrill=%s\tnet=%s\tlayers=%s" % (
            p['num'], p['type'], p['shape'], p['at'], p['size'], p['drill'], p['net'],
            ','.join(p['layers']) if p['layers'] else None))


if __name__ == '__main__':
    path = sys.argv[1]
    substr = sys.argv[2].lower() if len(sys.argv) > 2 else None
    tree = sexpr.load(path)
    root = tree[0]
    if root[0] in ('footprint', 'module'):
        show(root, path)
    else:
        for fp in sexpr.children(root, 'footprint') + sexpr.children(root, 'module'):
            name = str(fp[1]).lower()
            ref = str(fp_text(fp, 'reference')).lower()
            val = str(fp_text(fp, 'value')).lower()
            if substr is None or substr in name or substr in val or substr == ref:
                show(fp, path)
