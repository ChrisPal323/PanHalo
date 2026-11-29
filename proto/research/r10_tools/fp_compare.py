#!/usr/bin/env python3
"""Compare our drawn footprint with a reference footprint of the same package: for each of the two possible
90-degree rotations of the reference, say which reference pin lands on which of our pad numbers.
usage: fp_compare.py OURS.kicad_mod REFERENCE.kicad_mod"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sexpr
from kicad_fp_pads import pads


def perim(path):
    root = sexpr.load(path)[0]
    out = {}
    for p in pads(root):
        try:
            n = int(p['num'])
        except (ValueError, TypeError):
            continue
        if p['type'] != 'smd' or p['size'] is None:
            continue
        w, h = float(p['size'][0]), float(p['size'][1])
        if max(w, h) > 1.5:
            continue
        if n not in out:
            out[n] = (float(p['at'][0]), float(p['at'][1]))
    return out


ours = perim(sys.argv[1])
ref = perim(sys.argv[2])
for label, rot in (('reference turned +90 deg (clockwise on screen)', lambda x, y: (-y, x)), ('reference turned -90 deg', lambda x, y: (y, -x)),
                   ('reference not turned', lambda x, y: (x, y)), ('reference turned 180 deg', lambda x, y: (-x, -y))):
    mapping = {}
    worst = 0.0
    for n, (x, y) in ref.items():
        rx, ry = rot(x, y)
        best = min(ours.items(), key=lambda kv: math.hypot(kv[1][0] - rx, kv[1][1] - ry))
        d = math.hypot(best[1][0] - rx, best[1][1] - ry)
        worst = max(worst, d)
        mapping[n] = best[0]
    if worst > 0.3:
        print("%s: pads do not coincide (worst distance %.2f mm)" % (label, worst))
        continue
    offs = sorted(set((mapping[n] - n) % 40 for n in mapping))
    same = sum(1 for n in mapping if mapping[n] == n)
    print("%s: pad positions coincide within %.3f mm; pins with the SAME number in both: %d of %d; our number = reference pin + %s (mod 40)" % (label, worst, same, len(mapping), offs))
    print("   e.g. reference pin 1 (DVDD) sits on our pad %d; pins 9-11 (VM) on our pads %s; pins 13-20 (motor outputs, PGND) on our pads %s" % (
        mapping[1], [mapping[n] for n in (9, 10, 11)], [mapping[n] for n in range(13, 21)]))
