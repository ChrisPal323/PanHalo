"""Reviewer: compare the pads of a project footprint with a reference footprint (pad number, centre, size).
python3 compare_fp.py ours.kicad_mod reference.kicad_mod [tol_mm]"""
import re, sys

def pads(path):
    t = open(path).read()
    out = []
    for m in re.finditer(r'\(pad "([^"]*)" (\w+) (\w+)\s*\(at ([-\d.]+) ([-\d.]+)(?: ([-\d.]+))?\)\s*\(size ([-\d.]+) ([-\d.]+)\)', t):
        n, kind, shape, x, y, r, w, h = m.groups()
        w, h = float(w), float(h)
        if r and abs(float(r)) % 180 == 90:
            w, h = h, w
        out.append((n, kind, round(float(x), 3), round(float(y), 3), round(w, 3), round(h, 3)))
    return out

a, b = pads(sys.argv[1]), pads(sys.argv[2])
tol = float(sys.argv[3]) if len(sys.argv) > 3 else 0.02
num = lambda L: sorted([p for p in L if p[0]], key=lambda p: (p[0], p[2], p[3]))
A, B = num(a), num(b)
print(f"ours {len(A)} numbered pads, reference {len(B)}")
bad = 0
used = set()
for p in A:
    best = None
    for i, q in enumerate(B):
        if q[0] == p[0] and i not in used and abs(q[2] - p[2]) <= tol and abs(q[3] - p[3]) <= tol:
            best = i; break
    if best is None:
        bad += 1; print("  NO MATCH (number+position):", p)
    else:
        used.add(best); q = B[best]
        if abs(q[4] - p[4]) > tol or abs(q[5] - p[5]) > tol:
            print(f"  size differs pad {p[0]} at ({p[2]},{p[3]}): ours {p[4]}x{p[5]} ref {q[4]}x{q[5]}")
for i, q in enumerate(B):
    if i not in used:
        bad += 1; print("  reference pad not in ours:", q)
print("RESULT:", "EQUAL positions and numbers" if bad == 0 else f"{bad} differences")
