"""P-head check: holes, walls and small dimensions measured on the BREP files by thin probes (own code)."""
import json
import os
import sys
from math import atan2, degrees, hypot

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, P1)
import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402
from lib import box, common_volume, cylinder, min_distance, ring  # noqa: E402
from params import P  # noqa: E402

O, Z = V(0, 0, 0), V(0, 0, 1)
BR = os.path.join(P1, "fdm", "out", "brep")
ld = lambda k: cq.Shape.importBrep(os.path.join(BR, k + ".brep"))  # noqa: E731
base, cap, btn, tray, bolt, plug = [ld(k) for k in ("M-G01_head-base", "M-G02_head-cap", "M-G03_button", "M-G06_light-tray", "M-G09_latch-bolt", "M-G07_usb-plug")]
RES = {}


def ray_x(s, a, z, x0=0.0, x1=45.0, w=0.02):
    """Solid intervals along the ray at angle a (deg) and height z, as r ranges."""
    p = s.rotate(O, Z, -a).intersect(box(x0, x1, -w, w, z - w, z + w))
    iv = sorted((round(q.BoundingBox().xmin, 3), round(q.BoundingBox().xmax, 3)) for q in p.Solids())
    return iv


def ray_line(s, p0, d, L, w=0.02):
    """Solid intervals along a line from p0 in axis direction d ('x','y','z'), length L."""
    x, y, z = p0
    b = {"x": box(x, x + L, y - w, y + w, z - w, z + w), "y": box(x - w, x + w, y, y + L, z - w, z + w), "z": box(x - w, x + w, y - w, y + w, z, z + L)}[d]
    p = s.intersect(b)
    k = {"x": 0, "y": 1, "z": 2}[d]
    out = []
    for q in p.Solids():
        bb = q.BoundingBox()
        out.append((round((bb.xmin, bb.ymin, bb.zmin)[k], 3), round((bb.xmax, bb.ymax, bb.zmax)[k], 3)))
    return sorted(out)


R = P["r4_head"]
# cap wall behind the pockets (z 42 to 49), in the middle of each pocket's lip run, and at a plain place
for K in R["key_deg"]:
    RES["cap wall at %.1f+6 deg, z 45" % K] = ray_x(cap, K + 6.0, 45.0, 36.0, 42.0)
    RES["cap wall at %.1f+6 deg, z 48" % K] = ray_x(cap, K + 6.0, 48.0, 36.0, 42.0)
RES["cap wall at 20 deg, z 45 (plain)"] = ray_x(cap, 20.0, 45.0, 36.0, 42.0)
# M3 passes in the base's floor bosses
for x, y in P["collar_nuts"][0]:
    a = degrees(atan2(y, x))
    r = hypot(x, y)
    RES["M3 boss at (%.1f, %.1f): solid along r at z 37.1 / 38.0 / 40.0" % (x, y)] = [ray_x(base, a, z, r - 6, r + 6) for z in (37.1, 38.0, 40.0)]
    RES["M3 boss at (%.1f, %.1f): along z at the axis" % (x, y)] = ray_line(base, (x, y, 36.0), "z", 8.0)
# M2 insert holes in the posts
for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
    x, y = sx * R["post_xy"], sy * R["post_xy"]
    RES["post (%.1f, %.1f): along x at z 50.5 / 48.0" % (x, y)] = [ray_line(base, (x - 6, y, z), "x", 12.0) for z in (50.5, 48.0)]
    RES["post (%.1f, %.1f): along z at the axis" % (x, y)] = ray_line(base, (x, y, 36.0), "z", 16.0)
# button hole at its bed face (z 54.5) and the button's top (z 54.5)
RES["cap button hole at z 54.55 / 54.35 / 54.0 (solid along x from 0)"] = [ray_x(cap, 0.0, z, 0.0, 16.0) for z in (54.55, 54.35, 54.0)]
RES["button along x at z 54.55 / 54.35 / 54.0"] = [ray_x(btn, 0.0, z, 0.0, 16.0) for z in (54.55, 54.35, 54.0)]
# what is under the button (tray, between r 10 and 14)
RES["tray along x at z 52.2 / 53.0 / 53.5, r 0-20, at 0 / 90 / 180 / 270 deg"] = {a: [ray_x(tray, a, z, 0.0, 20.0) for z in (52.2, 53.0, 53.5)] for a in (0, 90, 180, 270)}
# bolt guide pocket width (base) at the bolt's height, along y at x -36
RES["guide pocket along y at x -36.0, z 45 / 41"] = [ray_line(base, (-36.0, -6.0, z), "y", 12.0) for z in (45.0, 41.0)]
RES["bolt along y at x -36.0, z 45"] = ray_line(bolt, (-36.0, -6.0, 45.0), "y", 12.0)
RES["cap latch slot along y at x -38.0, z 45 / 39.5"] = [ray_line(cap, (-38.0, -6.0, z), "y", 12.0) for z in (45.0, 39.5)]
# USB opening and plug
RES["cap USB opening along x at y 39.2, z = zc"] = None
json.dump(RES, open(os.path.join(HERE, "misc.json"), "w"), indent=1, default=str)
for k, v in RES.items():
    print(k, ":", v)
