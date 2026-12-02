"""P-rim check, scratch: slice the dome STL once (slicecheck's BASE settings, supports off) and look at the 'Bridge infill' moves on the
web's shelf layers: their length and their angle to the radial direction (a shelf is an annulus held on its two ring edges)."""
import os, sys, re, math
HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, P1)
from fdm.slicecheck import BASE, slice_one
g = os.path.join(HERE, "dome_plain.gcode")
if not os.path.exists(g):
    rc, log = slice_one(os.path.join(P1, "fdm", "out", "stl", "M-D01_dome.stl"), dict(BASE), g)
    print("slice rc", rc, log[-300:])
typ, z, x, y = None, 0.0, 0.0, 0.0
segs = {}
for line in open(g, errors="replace"):
    if line.startswith(";TYPE:"):
        typ = line[6:].strip()
    elif line.startswith(";Z:"):
        z = round(float(line[3:]), 2)
    elif line.startswith("G1 "):
        mx, my, me = re.search(r"X(-?[\d.]+)", line), re.search(r"Y(-?[\d.]+)", line), re.search(r"E(-?[\d.]+)", line)
        nx = float(mx.group(1)) - 175.0 if mx else x
        ny = float(my.group(1)) - 175.0 if my else y
        if me and float(me.group(1)) > 0 and typ and "Bridge" in typ and (mx or my):
            L = math.hypot(nx - x, ny - y)
            mxp, myp = (nx + x) / 2, (ny + y) / 2
            r = math.hypot(mxp, myp)
            if L > 0.5 and r > 1:
                c = abs(((nx - x) * mxp + (ny - y) * myp) / (L * r))   # cos of angle to radial
                segs.setdefault(z, []).append((L, math.degrees(math.acos(min(1, c))), r))
        x, y = nx, ny
for z in sorted(segs):
    s = segs[z]
    if z < 45:
        continue
    longest = max(s)
    tang = [a for a in s if a[1] > 60]
    print("z %.2f bridge moves %d, longest %.1f mm (angle to radial %.0f deg, r %.1f); moves more than 60 deg off radial: %d, their longest %.1f"
          % (z, len(s), longest[0], longest[1], longest[2], len(tang), max([a[0] for a in tang] or [0])))
