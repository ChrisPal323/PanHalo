#!/usr/bin/env python3
"""Pad-by-pad check of the MCF8316A footprint against (1) TI's RGF0040E drawing values and pin figure 5-1
(SLLSFI0C rev C, read from the datasheet copy) and (2) an independent library footprint (Ultra Librarian
RGF0040E-MFG, as found in a GitHub repository by R10; read as data). Writes reports/footprint_check_mcf.txt."""
import math, re, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def pads(path):
    t = open(path).read()
    out = []
    for m in re.finditer(r'\(pad "?([^"\s]*)"? (smd|thru_hole) (\w+)\s*\(at ([-\d.]+) ([-\d.]+)(?: ([-\d.]+))?\)\s*\(size ([-\d.]+) ([-\d.]+)\)', t):
        n, kind, shape, x, y, r, w, h = m.groups()
        w, h = float(w), float(h)
        if r and abs(float(r)) % 180 == 90:
            w, h = h, w
        out.append((n, kind, float(x), float(y), w, h))
    return out


mine = pads(os.path.join(HERE, "lib", "fb.pretty", "TI_RGF0040E_MCF8316A.kicad_mod"))
lines = []
P = lambda s: (lines.append(s), print(s))
# (1) TI: expected positions from figure 5-1 + land drawing
from make_lib import RGF_PINS  # noqa
P("MCF8316A footprint: pad-by-pad check")
P("(1) against TI RGF0040E (land 0.6 x 0.25, rows 4.8 / 6.8 apart, pitch 0.5, numbering of figure 5-1: 1-12 left long side top to bottom, 13-20 bottom, 21-32 right bottom to top, 33-40 top right to left)")
exp = {}
for i in range(12): exp[str(1 + i)] = (-2.4, -2.75 + 0.5 * i, 0.6, 0.25)
for i in range(8): exp[str(13 + i)] = (-1.75 + 0.5 * i, 3.4, 0.25, 0.6)
for i in range(12): exp[str(21 + i)] = (2.4, 2.75 - 0.5 * i, 0.6, 0.25)
for i in range(8): exp[str(33 + i)] = (1.75 - 0.5 * i, -3.4, 0.25, 0.6)
bad = 0
for n, kind, x, y, w, h in mine:
    if n in exp:
        ex, ey, ew, eh = exp[n]
        ok = abs(x - ex) < 1e-6 and abs(y - ey) < 1e-6 and abs(w - ew) < 1e-6 and abs(h - eh) < 1e-6
        bad += not ok
ep = [p for p in mine if p[0] == "41" and p[1] == "smd"]
vias = [p for p in mine if p[0] == "41" and p[1] == "thru_hole"]
P(f"   40 signal lands: {40 - bad} match TI exactly, {bad} differ")
P(f"   thermal land: {ep[0][4]} x {ep[0][5]} at ({ep[0][2]}, {ep[0][3]}) (TI 3.7 x 5.7): {'OK' if (ep[0][4], ep[0][5]) == (3.7, 5.7) else 'DIFFERS'}")
P(f"   vias on pad 41: {len(vias)} (TI 16) at x in {sorted(set(v[2] for v in vias))}, y in {sorted(set(v[3] for v in vias))} (TI: x +-0.625, +-1.6; y 0, +-1.35, +-2.6)")
# (2) Ultra Librarian
ul_path = sys.argv[1] if len(sys.argv) > 1 else None
if ul_path:
    ul = pads(ul_path)
    ulp = {p[0]: p for p in ul if p[1] == "smd"}
    P(f"(2) against the Ultra Librarian footprint {os.path.basename(ul_path)} ({len(ul)} pads)")
    best = None
    for rot in (0, 90, 180, 270):
        for flip in (1, -1):
            c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
            dmax = 0; nmatch = 0
            for n, kind, x, y, w, h in mine:
                if n not in exp or n not in ulp:
                    continue
                ux, uy = ulp[n][2], ulp[n][3] * flip
                rx, ry = c * ux - s * uy, s * ux + c * uy
                d = math.hypot(rx - x, ry - y)
                dmax = max(dmax, d); nmatch += d < 0.05
            if best is None or nmatch > best[0]:
                best = (nmatch, rot, flip, dmax)
    P(f"   best alignment: UL rotated {best[1]} deg{' with y flipped' if best[2] < 0 else ''}: {best[0]} of 40 pad centres within 0.05 mm (largest offset {best[3]:.3f} mm)")
    sizes = sorted(set((round(min(p[4], p[5]), 3), round(max(p[4], p[5]), 3)) for p in ul if p[0] in exp))
    P(f"   UL land sizes {sizes}; thermal pad {[ (p[4], p[5]) for p in ul if p[0] in ('41', 'EP', '') and p[1]=='smd'][:3]}")
    for n in ("1", "12", "13", "20", "21", "32", "33", "40"):
        m = [p for p in mine if p[0] == n][0]
        P(f"   pad {n:>2s}: ours ({m[2]:+.3f}, {m[3]:+.3f})  UL ({ulp[n][2]:+.3f}, {ulp[n][3]:+.3f})")
open(os.path.join(HERE, "reports", "footprint_check_mcf.txt"), "w").write("\n".join(lines) + "\n")
