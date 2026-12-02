"""P-head check: the cap's path with own stepping, on the BREP files (assembled position = cap locked).
Lowered at -12 deg from 17 mm (1 mm steps, 0.25 mm steps over the last 3 mm), then turned home in 0.5 deg steps.
Moving: cap + button + plug + 3 segments. Fixed: base (lands reported apart), bolt pushed in 1.6, tray, board, pack.
Then the same path with the moving set shifted 0.15 in four directions in plan (worst print size, est. of a 0.15 growth)."""
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, P1)
import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402
from lib import common_volume, compound, min_distance, sector  # noqa: E402

O, Z = V(0, 0, 0), V(0, 0, 1)
BR = os.path.join(P1, "fdm", "out", "brep")
ld = lambda k: cq.Shape.importBrep(os.path.join(BR, k + ".brep"))  # noqa: E731
import params_r4_head  # noqa: E402
Lg = params_r4_head.light()["groups_deg"]
base, cap, btn, plug, seg0, bolt, tray = [ld(k) for k in ("M-G01_head-base", "M-G02_head-cap", "M-G03_button", "M-G07_usb-plug", "M-G08_window-segment",
                                                          "M-G09_latch-bolt", "M-G06_light-tray")]
segs = [seg0.rotate(O, Z, g - Lg[0]) for g in Lg]
mov0 = compound([cap, btn, plug] + segs)
# land zones: sectors round the four pads' leading edges (r 37.41-37.9, z 39.3-44.7)
LE = (75.44, 151.94, 249.94, 326.44)
lz = compound([sector(37.41, 37.9, 39.3, 44.7, a - 1.5, 5.0) for a in LE])
lands = base.intersect(lz)
base_nl = base.cut(lz)
bolt_in = bolt.translate(V(1.6, 0, 0))
import boards  # noqa: E402
hb = next(p for p in boards.build()[0] if p.name == "head-board")
board = hb.shape
RES = {"land_vol_mm3": round(lands.Volume(), 3)}
t0 = time.time()


def mv(s, dz, a, dx=0.0, dy=0.0):
    return s.rotate(O, Z, a).translate(V(dx, dy, dz))


def run(tag, dx=0.0, dy=0.0, fine=True):
    zs = [17, 15, 13, 11, 9, 7, 5, 4, 3, 2.75, 2.5, 2.25, 2.0, 1.75, 1.5, 1.25, 1.0, 0.75, 0.5, 0.25, 0.0] if fine else [1.0, 0.0]
    ang = [-12.0 + 0.5 * i for i in range(25)] if fine else [-12.0, -9.0, -6.0, -3.0, -1.0, 0.0]
    steps = [(z, -12.0) for z in zs] + [(0.0, a) for a in ang[1:]]
    worst = dict(base=(0, None), bolt=(0, None), tray=(0, None), board=(0, None))
    landv = []
    for dz, a in steps:
        m = mv(mov0, dz, a, dx, dy)
        for k, o in (("base", base_nl), ("bolt", bolt_in), ("tray", tray), ("board", board)):
            v = common_volume(m, o)
            if v > worst[k][0]:
                worst[k] = (round(v, 3), (dz, a))
        if dz == 0.0:
            landv.append((a, round(common_volume(mv(cap, dz, a, dx, dy), lands), 3)))
    RES[tag] = dict(worst_overlap=worst, lands=[x for x in landv if x[1] > 0.0005])
    print(tag, RES[tag], "%.0f s" % (time.time() - t0), flush=True)


run("nominal")
# smallest distances on the nominal path at the critical places
dmin = {}
for dz, a in ((0.5, -12.0), (0.0, -12.0), (0.0, -11.0), (0.0, -9.0), (0.0, -6.0), (0.0, -2.5)):
    dmin["%s/%s" % (dz, a)] = round(min_distance(mv(mov0, dz, a), base_nl), 3)
RES["dist_base_nl"] = dmin
print("dist", dmin, flush=True)
for dx, dy in ((0.15, 0), (-0.15, 0), (0, 0.15), (0, -0.15)):
    run("shift_%+.2f_%+.2f" % (dx, dy), dx, dy, fine=False)
# the bolt OUT (spring) as the cap comes down at -12 deg: first contact height (the pad's chamfer must meet the bolt's chamfer)
bc = []
for dz in (6, 5, 4, 3, 2.5, 2, 1.5, 1, 0.5, 0):
    bc.append((dz, round(common_volume(mv(cap, dz, -12.0), bolt), 3)))
RES["bolt_out_vs_cap_lowering"] = bc
RES["bolt_out_vs_cap_home"] = round(common_volume(cap, bolt), 4)
print("bolt", bc, RES["bolt_out_vs_cap_home"], flush=True)
json.dump(RES, open(os.path.join(HERE, "path.json"), "w"), indent=1)
print("done %.0f s" % (time.time() - t0))
