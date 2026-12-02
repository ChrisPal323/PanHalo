"""P-tools check, static fits measured on fdm/out/brep (own code, not the designer's functions).
run from proto/cad/p1:  bash -c "ulimit -v 4500000; timeout 900 python3 fdm/out/check_tools/c1_static.py"
"""
import os
import sys
import time
from math import atan2, cos, degrees, radians, sin, sqrt

P1 = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, P1)
import cadquery as cq  # noqa
from cadquery import Vector as V  # noqa
from lib import box, common_volume, cylinder, min_distance, ring, rot  # noqa

B = os.path.join(P1, "fdm", "out", "brep")
t0 = time.time()


def L(n):
    return cq.Shape.importBrep(os.path.join(B, n + ".brep"))


def out(*a):
    print(*a, flush=True)


def dia_in(shape, x, y, z, half=12.0):
    """width of the solid's section in a thin slab at z inside a box round (x, y): (xlen, ylen)"""
    s = shape.intersect(box(x - half, x + half, y - half, y + half, z - 0.01, z + 0.01))
    if s.Volume() < 1e-9:
        return None
    bb = s.BoundingBox()
    return bb.xlen, bb.ylen


def hole_d(shape, x, y, z):
    e = cq.Edge.makeLine(V(x, y, z - 0.005), V(x, y, z + 0.005))
    return 2 * min_distance(e, shape)


sp, key = L("M-X06a_hub-spanner"), L("M-X06b_nut-key")
hub, nut, dome = L("M-H01_hub"), L("M-H02_clamp-nut"), L("M-D01_dome")
out("loaded %.0f s" % (time.time() - t0))

# ---------------------------------------------------------------- spanner
bb = sp.BoundingBox()
out("SPANNER bbox z %.3f..%.3f  x %.1f..%.1f y %.1f..%.1f" % (bb.zmin, bb.zmax, bb.xmin, bb.xmax, bb.ymin, bb.ymax))
zr = bb.zmin
out("spanner/hub overlap %.4f  /dome %.4f  /nut %.4f" % (common_volume(sp, hub), common_volume(sp, dome), common_volume(sp, nut)))
out("spanner/dome dist %.3f" % min_distance(sp, dome))
blocks = hub.intersect(ring(48.0, 64.0, zr + 0.05, 12.0))
out("spanner/blocks dist %.3f" % min_distance(sp, blocks))
# inside corners of the notches: cylindrical faces of small radius between r 48 and 62
small = []
for f in sp.Faces():
    if f.geomType() == "CYLINDER":
        c = f.Center()
        r_ = sqrt(c.x ** 2 + c.y ** 2)
        try:
            rad = f._geomAdaptor().Cylinder().Radius()
        except Exception:
            rad = -1
        if rad < 10:
            small.append((round(rad, 2), round(r_, 1), round(degrees(atan2(c.y, c.x)) % 360, 1)))
out("small cylinder faces (radius, at r, at deg):", sorted(small))
vert = [e for e in sp.Edges() if e.geomType() == "LINE" and e.BoundingBox().zlen > 4.0]
ve = []
for e in vert:
    c = e.Center()
    r_ = sqrt(c.x ** 2 + c.y ** 2)
    if 47 < r_ < 62.5:
        ve.append((round(r_, 2), round(degrees(atan2(c.y, c.x)) % 360, 2)))
out("vertical sharp edges in the notch zone (r, deg): %d" % len(ve), sorted(ve, key=lambda t: t[1]))
# shifted 0.15 in 8 directions: blocks overlap / distance
for k in range(8):
    a = radians(45 * k)
    s2 = sp.translate(V(0.15 * cos(a), 0.15 * sin(a), 0))
    out("spanner shifted 0.15 at %3d deg: blocks overlap %.4f dist %.3f" % (45 * k, common_volume(s2, blocks), min_distance(s2, blocks)))
# notch width check: play by bisection 0.01 deg
for sg in (1, -1):
    lo, hi = 0.0, 3.0
    while hi - lo > 0.01:
        m = (lo + hi) / 2
        if common_volume(rot(sp.translate(V(0, 0, 0.02)), sg * m), blocks) > 1e-4:
            hi = m
        else:
            lo = m
    out("spanner turn play sign %d: %.2f deg" % (sg, hi))
out("t %.0f" % (time.time() - t0))

# ---------------------------------------------------------------- key
bb = key.BoundingBox()
out("KEY bbox z %.3f..%.3f r-extent x %.1f..%.1f y %.1f..%.1f" % (bb.zmin, bb.zmax, bb.xmin, bb.xmax, bb.ymin, bb.ymax))
out("key/nut overlap %.4f  /dome %.4f /hub %.4f" % (common_volume(key, nut), common_volume(key, dome), common_volume(key, hub)))
out("key/nut dist %.3f  key/dome dist %.3f" % (min_distance(key, nut), min_distance(key, dome)))
import fdm.pkg_hubnut as H  # noqa
posts = [(H.NUT["post_r"], a) for a in H.NUT["post_a"]]
out("posts from pkg_hubnut:", posts, H.NUT["post_d"])
pr, pa = posts[0]
# where are the posts in the lid frame? find by probing the nut solid at z -11.9 around r 58
found = []
for a in range(0, 360, 1):
    x, y = pr * cos(radians(a)), pr * sin(radians(a))
    if nut.isInside(V(x, y, -11.8), 1e-4):
        found.append(a)
out("nut material at r 58, z -11.8 at deg:", found)
# post diameter at several z
a0 = None
groups = []
for a in found:
    if groups and a - groups[-1][-1] <= 1:
        groups[-1].append(a)
    else:
        groups.append([a])
cen = [sum(g) / len(g) for g in groups]
out("post centres (deg, est. from 1 deg probe):", cen)
ac = cen[0]
px, py = pr * cos(radians(ac)), pr * sin(radians(ac))
for z in (-11.98, -11.9, -11.7, -11.6, -11.5, -11.0, -10.5, -10.0, -9.6):
    d = dia_in(nut, px, py, z, half=4.0)
    out("post at %.1f deg, z %.2f: section %s" % (ac, z, None if d is None else "%.3f x %.3f" % d))
# key hole diameter at several z (key top -10.4, bottom -16.0)
for z in (-10.41, -10.5, -10.7, -10.8, -11.0, -12.0, -14.0, -15.9):
    out("key hole at %.1f deg, z %.2f: dia %.3f" % (ac, z, hole_d(key, px, py, z)))
# how far can the key be pushed up before it touches the nut (roof)?
lo, hi = 0.0, 2.0
while hi - lo > 0.005:
    m = (lo + hi) / 2
    if common_volume(key.translate(V(0, 0, m)), nut) > 1e-4:
        hi = m
    else:
        lo = m
out("key can rise %.3f until it touches the nut" % lo)
k2 = key.translate(V(0, 0, lo))
out("key raised: dist to dome %.3f, overlap dome %.4f" % (min_distance(k2, dome), common_volume(k2, dome)))
# where does it touch?
c = k2.translate(V(0, 0, 0.02)).intersect(nut)
if c.Volume() > 0:
    cb = c.BoundingBox()
    out("contact zone bbox r-ish x %.1f..%.1f y %.1f..%.1f z %.2f..%.2f vol %.4f" % (cb.xmin, cb.xmax, cb.ymin, cb.ymax, cb.zmin, cb.zmax, c.Volume()))
# key shifted 0.15 radial/tangential: overlap with posts
near = nut.intersect(ring(54.0, 62.0, -12.5, -9.0))
for k in range(8):
    a = radians(45 * k)
    k3 = key.translate(V(0.15 * cos(a), 0.15 * sin(a), 0))
    out("key shifted 0.15 at %3d deg: overlap posts %.4f dist %.3f" % (45 * k, common_volume(k3, near), min_distance(k3, near)))
# outer wall over each hole at the face towards the nut (z -10.4) and 1 mm down
for z in (-10.41, -10.81, -11.4, -12.4):
    # radial line from hole edge outward: find key material along it
    pts = []
    for i in range(0, 1400):
        rr = 58.0 + i * 0.01
        if key.isInside(V(rr * cos(radians(ac)), rr * sin(radians(ac)), z), 1e-5):
            pts.append(rr)
    if pts:
        out("key ring on the hole's outer side at z %.2f: material r %.2f..%.2f (%.2f)" % (z, min(pts), max(pts), max(pts) - min(pts)))
out("t %.0f" % (time.time() - t0))
