"""A-pla audit: sections for the strength and function checks (button, drum wall above the foot, release hole, hat posts).
Run from proto/cad/p1:  bash -c "ulimit -v 4500000; timeout 900 python3 -u fdm/out/audit_pla/sections.py"
"""
import math, os, sys
sys.path.insert(0, os.getcwd())
import cadquery as cq
sys.path.insert(0, "fdm/out/audit_pla")
from air import intervals_z, intervals_r

B = "fdm/out/brep/"
L = lambda n: cq.Shape.importBrep(B + n + ".brep")
f = lambda iv: [(round(a, 2), round(b, 2)) for a, b in iv]

btn = L("M-G03_button"); kp = L("M-G03b_button-keeper"); cap = L("M-G02_head-cap")
bb = btn.BoundingBox(); print("button box", round(bb.xmin, 2), round(bb.xmax, 2), round(bb.ymin, 2), round(bb.ymax, 2), round(bb.zmin, 2), round(bb.zmax, 2), "vol", round(btn.Volume(), 1))
cx, cy = (bb.xmin + bb.xmax) / 2, (bb.ymin + bb.ymax) / 2
for r in (0.0, 1.0, 2.0, 4.0, 8.0, 10.0, 11.0, 11.5):
    print("button z at r %.1f: %s | cap %s | keeper %s" % (r, f(intervals_z([btn], cx + r, cy, 45, 60)), f(intervals_z([cap], cx + r, cy, 45, 60)), f(intervals_z([kp], cx + r, cy, 45, 60))))
sys.stdout.flush()

drum = L("M-FW01_lower-drum")
for deg in (80, 89.5, 100, 205, 330):
    for z in (3.0, 5.0, 6.0, 7.0, 9.0, 11.0):
        print("drum radial at %5.1f deg z %4.1f: %s" % (deg, z, f(intervals_r([drum], deg, z, 44, 64))))
    sys.stdout.flush()
for deg in (89.5, 205):
    for r in (55.0, 57.0, 59.0, 60.5):
        a = math.radians(deg)
        print("drum vertical at %5.1f deg r %4.1f: %s" % (deg, r, f(intervals_z([drum], r * math.cos(a), r * math.sin(a), -1, 20))))

base = L("M-G01_head-base"); bolt = L("M-G09_latch-bolt"); top = L("M-T01_drum-top")
for r in (36.5, 37.0, 37.5):
    for deg in (178.0, 180.0, 182.0):
        a = math.radians(deg)
        x, y = r * math.cos(a), r * math.sin(a)
        print("release probe r %.1f %.0f deg: base %s bolt %s drumtop %s cap %s" % (r, deg, f(intervals_z([base], x, y, 30, 60)), f(intervals_z([bolt], x, y, 30, 60)), f(intervals_z([top], x, y, 0, 40)), f(intervals_z([cap], x, y, 30, 60))))
sys.stdout.flush()
hat = L("M-T02_hat")
hb = hat.BoundingBox(); print("hat box z", round(hb.zmin, 2), round(hb.zmax, 2))
for deg in range(0, 360, 15):
    iv = intervals_r([hat], deg, 29.0, 0, 30)
    if len(iv) > 1 or (iv and iv[-1][1] > 22):
        print("hat radial z 29.0 at %3d deg: %s" % (deg, f(iv)))
