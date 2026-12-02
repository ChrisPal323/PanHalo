"""A-pla audit: the release pinhole (r4: cap side wall at 180 deg, z 45.15) on the printed cap, base and bolt."""
import math, os, sys
sys.path.insert(0, os.getcwd()); sys.path.insert(0, "fdm/out/audit_pla")
import cadquery as cq
from air import intervals_r, intervals_z
B = "fdm/out/brep/"
L = lambda n: cq.Shape.importBrep(B + n + ".brep")
f = lambda iv: [(round(a, 2), round(b, 2)) for a, b in iv]
cap, base, bolt = L("M-G02_head-cap"), L("M-G01_head-base"), L("M-G09_latch-bolt")
for z in (44.0, 44.5, 45.0, 45.15, 45.5, 46.0, 46.3):
    for deg in (179.0, 180.0, 181.0):
        print("z %.2f %5.1f deg: cap %s | base %s | bolt %s" % (z, deg, f(intervals_r([cap], deg, z, 20, 45)), f(intervals_r([base], deg, z, 20, 45)), f(intervals_r([bolt], deg, z, 20, 45))))
    sys.stdout.flush()
# cap wall at r 39.5: vertical extent of the hole at 180 deg
x, y = -39.6, 0.0
print("cap vertical at r 39.6, 180 deg:", f(intervals_z([cap], x, y, 36, 56)))
for dy in (-1.2, -0.8, -0.4, 0.4, 0.8, 1.2):
    print("cap vertical at r 39.6, y %.1f:" % dy, f(intervals_z([cap], x, dy, 36, 56)))
