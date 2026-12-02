"""P-drum check: twist-lock path of the printed lower drum on the r4 hub and on the printed hub (fdm/out/brep/M-H01_hub.brep),
my own stepping (0.25 deg, 0.1 mm), then shifted 0.15 radially and lowered (print sizes).   python3 fdm/out/check_drum/motion.py"""
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, P1)
import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402
from lib import common_volume, min_distance, ring, cylinder, polar_xy  # noqa: E402
from params import P  # noqa: E402

J = P["r4_joint"]
O, Z = V(0, 0, 0), V(0, 0, 1)
T0 = time.time()
BR = os.path.join(P1, "fdm", "out", "brep")


def say(*a):
    print("[%4.0fs]" % (time.time() - T0), *a, flush=True)


drum = cq.Shape.importBrep(os.path.join(BR, "M-FW01_lower-drum.brep"))
import lid_hub_nut  # noqa: E402
h = lid_hub_nut.build_hub()
HUB4 = getattr(h, "shape", h)
HUBP = cq.Shape.importBrep(os.path.join(BR, "M-H01_hub.brep"))
import puck_drum  # noqa: E402
pls = puck_drum.plunger_solids()
D = drum.intersect(ring(43.0, 62.0, 0.0, 11.0))
D = cq.Compound.makeCompound([D] + [p.translate(V(0, 0, 0)) for p in []])
hubs = {}
for nm, H in (("r4", HUB4), ("printed", HUBP)):
    hubs[nm] = H.intersect(ring(40.0, 60.0, -2.0, 9.5))
say("prepared")


def mv(s, phi, dz, dx=0.0, dy=0.0):
    s = s.rotate(O, Z, phi) if phi else s
    return s.translate(V(dx, dy, dz))


T = J["turn"]
for nm, H in hubs.items():
    # landing height at entry (30 deg): lowest dz with no overlap, from above
    lo, hi = -2.0, 12.0
    for dz in [x * 0.1 for x in range(120, -21, -1)]:
        if common_volume(mv(D, T, dz), H) > 0.005:
            say("%s hub: at entry (30 deg) the drum lands at dz %.1f (first overlap at %.1f)" % (nm, dz + 0.1, dz))
            break
    else:
        say("%s hub: at entry no overlap down to dz -2.0" % nm)
    for dz in (0.0, -0.2, -0.4):
        worst, wphi, dmin, dphi = 0.0, None, 99.0, None
        for k in range(0, int(T * 4) + 1):
            phi = T - 0.25 * k
            v = common_volume(mv(D, phi, dz), H)
            if v > worst:
                worst, wphi = v, phi
        say("%s hub: turn 30 -> 0 deg in 0.25 deg steps at dz %+.1f: worst overlap %.4f mm3 at %s" % (nm, dz, worst, wphi))
# print sizes: drum off-centre 0.15 (x and y), and lowered further (lug 0.15 thicker under, foot 0.15 higher: 0.3)
H = hubs["r4"]
for dx, dy, dzs in ((0.15, 0.0, (0.0, -0.4)), (0.0, 0.15, (0.0, -0.4)), (-0.15, -0.15, (0.0, -0.4)), (0.0, 0.0, (-0.55, -0.7))):
    for dz in dzs:
        worst, wphi = 0.0, None
        for k in range(0, int(T * 2) + 1):
            phi = T - 0.5 * k
            v = common_volume(mv(D, phi, dz, dx, dy), H)
            if v > worst:
                worst, wphi = v, phi
        say("r4 hub, drum shifted dx %+.2f dy %+.2f dz %+.2f: turn 30 -> 0 in 0.5 deg: worst overlap %.4f mm3 at %s" % (dx, dy, dz, worst, wphi))
# the hub grown 0.15 on every face is approximated by the hub moved 0.15 each way in x, y, z (worst of the set) at the locked angle and at 15 deg
for d in ((0.15, 0, 0), (-0.15, 0, 0), (0, 0.15, 0), (0, -0.15, 0), (0, 0, 0.15)):
    for phi in (0.0, 15.0, 29.0):
        v = common_volume(mv(D, phi, -0.4 if phi else 0.0), H.translate(V(*d)))
        if v > 0.005:
            say("hub moved %s, drum at %g deg: overlap %.3f mm3" % (d, phi, v))
say("hub shift test done")
say("done")
