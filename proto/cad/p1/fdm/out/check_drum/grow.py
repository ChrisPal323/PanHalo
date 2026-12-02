"""P-drum check: the drum's horizontal faces grown 0.15 (union of the drum moved +0.15 and -0.15 in z), turned on the r4 hub:
at which heights is the whole path 30 -> 0 deg free?  python3 fdm/out/check_drum/grow.py"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); P1 = os.path.abspath(os.path.join(HERE, "..", "..", "..")); sys.path.insert(0, P1)
import cadquery as cq
from cadquery import Vector as V
from lib import common_volume, sector
O, Z = V(0, 0, 0), V(0, 0, 1)
T0 = time.time()
drum = cq.Shape.importBrep(os.path.join(P1, "fdm", "out", "brep", "M-FW01_lower-drum.brep"))
import lid_hub_nut
h = lid_hub_nut.build_hub(); H = getattr(h, "shape", h)
D = drum.intersect(sector(43.0, 62.0, 0.0, 11.0, 75.0, 90.0))          # the key block's claw (lug at 90 deg), with the turn's range
Hk = H.intersect(sector(40.0, 60.0, -2.0, 9.5, 90.0, 40.0))
G = D.translate(V(0, 0, 0.15)).fuse(D.translate(V(0, 0, -0.15))).clean()
for nm, S in (("nominal", D), ("grown 0.15", G)):
    for dz in (0.0, -0.1, -0.2, -0.3, -0.4):
        bad = [phi * 0.5 for phi in range(0, 61) if common_volume(S.rotate(O, Z, phi * 0.5).translate(V(0, 0, dz)), Hk) > 0.005]
        print("[%4.0fs] %s drum at dz %+.1f: angles with overlap (0.5 deg steps): %s" % (time.time() - T0, nm, dz, (bad[:3] + ["..."] + bad[-3:]) if len(bad) > 6 else bad), flush=True)
