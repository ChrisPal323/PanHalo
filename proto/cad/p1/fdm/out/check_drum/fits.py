"""P-drum check: fits and overlaps measured on the handed-over solids (fdm/out/brep), my own code.
    python3 fdm/out/check_drum/fits.py"""
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, P1)
import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402
from lib import box, common_volume, compound, cylinder, min_distance, polar_xy, ring, sector  # noqa: E402
from params import P  # noqa: E402

J = P["r4_joint"]
O, Z = V(0, 0, 0), V(0, 0, 1)
BR = os.path.join(P1, "fdm", "out", "brep")
T0 = time.time()


def rd(n):
    s = cq.Shape.importBrep(os.path.join(BR, n + ".brep"))
    return s


def say(*a):
    print("[%4.0fs]" % (time.time() - T0), *a, flush=True)


drum = rd("M-FW01_lower-drum")
slv = rd("M-F02_pilot-sleeve")
grd = rd("M-F01_inlet-guard")
plug = rd("M-F04_plunger-plugs")
cap = rd("M-F05_screw-caps")
for n, s in (("drum", drum), ("sleeve", slv), ("guard", grd), ("plug", plug), ("cap", cap)):
    b = s.BoundingBox()
    say("BBOX %-7s x %.2f..%.2f y %.2f..%.2f z %.2f..%.2f vol %.1f valid %s solids %d" % (n, b.xmin, b.xmax, b.ymin, b.ymax, b.zmin, b.zmax, s.Volume(), s.isValid(), len(s.Solids())))

import lid_hub_nut  # noqa: E402
h = lid_hub_nut.build_hub()
HUB4 = getattr(h, "shape", h)
HUBP = rd("M-H01_hub")
say("hubs built")


def probe_r(shape, z, ang, r0=0.0, r1=70.0, d=0.02):
    pin = box(r0, r1, -d / 2, d / 2, z - d / 2, z + d / 2).rotate(O, Z, ang)
    out = []
    for s in shape.intersect(pin).Solids():
        if s.Volume() < 1e-12:
            continue
        ds = [math.hypot(v.X, v.Y) for v in s.Vertices()]
        out.append((round(min(ds), 3), round(max(ds), 3)))
    return sorted(out)


def probe_z(shape, r, ang, z0=-10, z1=30, d=0.02):
    pin = box(r - d / 2, r + d / 2, -d / 2, d / 2, z0, z1).rotate(O, Z, ang)
    out = []
    for s in shape.intersect(pin).Solids():
        if s.Volume() < 1e-12:
            continue
        b = s.BoundingBox()
        out.append((round(b.zmin, 3), round(b.zmax, 3)))
    return sorted(out)


# ---- sleeve on the hub register
for nm, H in (("r4 hub", HUB4), ("printed hub", HUBP)):
    say("SLEEVE-%s: overlap %.4f mm3, least distance %.3f" % (nm, common_volume(slv, H), min_distance(slv, H)))
for a in (0.0, 45.0, 90.0):
    say("radial at z 3.0, %g deg: sleeve %s | r4 hub %s | printed hub %s" % (a, probe_r(slv, 3.0, a, 30, 45), probe_r(HUB4, 3.0, a, 30, 45), probe_r(HUBP, 3.0, a, 30, 45)))
say("sleeve z intervals at r 36.8:", probe_z(slv, 36.8, 0.0), " hub register at r 36.0:", probe_z(HUB4, 36.0, 0.0, -2, 8), probe_z(HUBP, 36.0, 0.0, -2, 8))
# ---- sleeve in the drum: overlap only at the four ribs
ov = common_volume(slv, drum)
wedges = compound([sector(30, 45, -5, 20, 45.0 + 90.0 * k, 4.0) for k in range(4)])
ov_norib = common_volume(slv.cut(wedges), drum)
say("SLEEVE-DRUM overlap %.3f mm3 total, outside the rib wedges %.4f mm3; least distance without rib wedges %.3f" % (ov, ov_norib, min_distance(slv.cut(wedges), drum)))
for z in (8.4, 8.7, 9.0, 9.4, 9.8, 10.05):
    say("  z %.2f rib 45 deg: sleeve %s drum %s | between ribs 0 deg: sleeve %s drum %s" % (z, probe_r(slv, z, 45.0, 35, 43), probe_r(drum, z, 45.0, 35, 43), probe_r(slv, z, 0.0, 35, 43), probe_r(drum, z, 0.0, 35, 43)))
say("  drum z intervals r 39.0 (land) %s, r 40.2 (bore wall) %s, r 38.2 %s; sleeve at r 39.0 %s r 38.0 %s" % (probe_z(drum, 39.0, 0.0, 0, 20), probe_z(drum, 40.2, 0.0, 0, 20), probe_z(drum, 38.2, 0.0, 0, 20), probe_z(slv, 39.0, 0.0), probe_z(slv, 38.0, 0.0)))
# ---- guard
say("GUARD overlap drum %.4f sleeve %.4f; distance drum %.3f sleeve %.3f" % (common_volume(grd, drum), common_volume(grd, slv), min_distance(grd, drum), min_distance(grd, slv)))
say("  guard z at r 36.0 %s, r 34.8 (pip) %s; drum over the pip %s; drum r 36.9..37.2 at z 9.8 %s; sleeve step at r 36.2 %s" % (
    probe_z(grd, 36.0, 0.0), probe_z(grd, 34.8, 0.0), probe_z(drum, 34.8, 0.0, 0, 20), probe_r(drum, 9.8, 0.0, 30, 40), probe_z(slv, 36.2, 0.0)))
# ---- caps at the four columns
c = J["col"]
cxy = [polar_xy(c["r"], a) for a in c["angles"]]
caps = [cap.translate(V(x, y, 0)) for x, y in cxy]
from bought import fasteners as F  # noqa: E402
screws = [F.solid(c["screw"]["pn"], x, y, 13.3, up=True) for x, y in cxy]
sb = screws[0].BoundingBox()
say("SCREW bbox z %.2f..%.2f (head side down?)" % (sb.zmin, sb.zmax))
cov = [common_volume(k, drum) for k in caps]
cw = compound([sector(0, 5, 0, 20, 60.0 + 120.0 * k, 40.0) for k in range(3)])
cap_core = cap.cut(cap.intersect(ring(3.31, 5.0, 0, 20)))
say("CAPS overlap with drum %s mm3; core (r<3.31) to drum distance %.3f; cap to screw distance %.3f; caps vs screws overlap %.4f" % (
    [round(v, 3) for v in cov], min_distance(cap_core.translate(V(*cxy[0], 0)), drum), min_distance(caps[0], screws[0]), sum(common_volume(a, b) for a, b in zip(caps, screws))))
say("  pocket radial at z 10.35/10.6/11.0/12.5 (col 40):", [probe_r(drum.translate(V(-cxy[0][0], -cxy[0][1], 0)), z, 0.0, 0, 6) for z in (10.35, 10.6, 11.0, 12.5)])
say("  cap z %s, cap radial at z 10.4 rib(60) %s, z 10.9 %s" % (probe_z(cap, 2.0, 0.0), probe_r(cap, 10.4, 60.0, 0, 5), probe_r(cap, 10.9, 60.0, 0, 5)))
say("SCREWS overlap with drum %.4f; head to pocket wall distance %.3f; screw to drum least distance %.3f" % (sum(common_volume(s, drum) for s in screws), min_distance(screws[0].intersect(cylinder(2.76, 11.0, 13.3, *cxy[0])), drum), min_distance(screws[0], drum)))
say("  column z at r 1.9 from axis (pass wall): %s; at r 3.0 %s; at r 4.0 %s" % (probe_z(drum.translate(V(-cxy[0][0], -cxy[0][1], 0)), 1.9, 0.0, 0, 20), probe_z(drum.translate(V(-cxy[0][0], -cxy[0][1], 0)), 3.0, 0.0, 0, 20), probe_z(drum.translate(V(-cxy[0][0], -cxy[0][1], 0)), 4.0, 0.0, 0, 20)))
# ---- plungers and plugs
import puck_drum  # noqa: E402
pls = puck_drum.plunger_solids()
bxy = [polar_xy(J["boss"][0], a) for a in J["lug_angles"]]
plugs = [plug.translate(V(x, y, 0)) for x, y in bxy]
say("PLUNGERS overlap with drum %s (body dia 4.0 in hole 3.6: the self-cut thread)" % [round(common_volume(p, drum), 2) for p in pls])
say("PLUGS overlap with drum %s; plug to plunger distance %.3f; plug z %s" % ([round(common_volume(p, drum), 3) for p in plugs], min_distance(plugs[0], pls[0]), probe_z(plug, 0.5, 0.0)))
bd = drum.translate(V(-bxy[0][0], -bxy[0][1], 0))
say("  boss (90 deg) radial at z 5.0/8.0/10.0/12.5/14.0: %s" % [probe_r(bd, z, 90.0, 0, 8) for z in (5.0, 8.0, 10.0, 12.5, 14.0)])
say("  boss z at r 2.5: %s" % probe_z(bd, 2.5, 90.0, 0, 20))
# ---- printed drum against the hubs, locked, and the other bought parts
for nm, H in (("r4 hub", HUB4), ("printed hub", HUBP)):
    say("DRUM-%s locked: overlap %.4f, least distance %.3f; plungers vs hub overlap %.4f" % (nm, common_volume(drum, H), min_distance(drum, H), sum(common_volume(p, H) for p in pls)))
# ---- master faces: printed drum vs r4 drum above z 15.0 (joint face, stubs, seam)
override_free = puck_drum.build_lower_drum()[0]
for z0, z1, what in ((16.0, 17.5, "joint face z 17, stub tops"), (15.0, 16.0, "z 15-16"), (12.0, 15.0, "deck top to z 15")):
    zone = ring(0, 70, z0, z1)
    a = drum.intersect(zone)
    b = override_free.intersect(zone)
    say("MASTER %s: printed %.2f, r4 %.2f mm3; printed-r4 %.3f, r4-printed %.3f" % (what, a.Volume(), b.Volume(), a.cut(b).Volume(), b.cut(a).Volume()))
zone = ring(0, 70, 16.0, 17.5)
d1 = drum.intersect(zone).cut(override_free.intersect(zone))
d2 = override_free.intersect(zone).cut(drum.intersect(zone))
for nm, d in (("added", d1), ("removed", d2)):
    for s in d.Solids():
        if s.Volume() > 0.01:
            bb = s.BoundingBox()
            cc = s.Center()
            say("   %s %.3f mm3 at r %.1f, %d deg, z %.2f..%.2f" % (nm, s.Volume(), math.hypot(cc.x, cc.y), round(math.degrees(math.atan2(cc.y, cc.x)) % 360), bb.zmin, bb.zmax))
say("seam/stub radial at z 16.5, 40 deg col: printed %s r4 %s" % (probe_r(drum.translate(V(-cxy[0][0], -cxy[0][1], 0)), 16.5, 0.0, 0, 8), probe_r(override_free.translate(V(-cxy[0][0], -cxy[0][1], 0)), 16.5, 0.0, 0, 8)))
say("outer seam radial at z 15.5/16.5/17.5 (0 deg): printed %s r4 %s" % ([probe_r(drum, z, 0.0, 50, 70) for z in (15.5, 16.5, 17.5)], [probe_r(override_free, z, 0.0, 50, 70) for z in (15.5, 16.5, 17.5)]))
cq.exporters.export(override_free, os.path.join(HERE, "r4_drum.brep")) if False else override_free.exportBrep(os.path.join(HERE, "r4_drum.brep"))
say("done")
