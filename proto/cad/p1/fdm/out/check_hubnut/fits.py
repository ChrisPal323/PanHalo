"""P-hubnut check: fits and overlaps measured on the solids in fdm/out/brep (my own code, lib.common_volume / min_distance only).
    python3 fdm/out/check_hubnut/fits.py"""
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, P1)
os.chdir(P1)
import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402
from lib import box, common_volume, cylinder, min_distance, polar_xy, ring, rot, sector  # noqa: E402
from params import P  # noqa: E402

t0 = time.time()
B = os.path.join(P1, "fdm", "out", "brep")
ld = lambda n: cq.Shape.importBrep(os.path.join(B, n + ".brep"))  # noqa: E731
hub, nut = ld("M-H01_hub"), ld("M-H02_clamp-nut")
res = {}


def row(k, v):
    res[k] = v
    print("%-58s %s   (%.0f s)" % (k, v, time.time() - t0), flush=True)


row("hub valid / solids / volume", (hub.isValid(), len(hub.Solids()), round(hub.Volume(), 1)))
row("nut valid / solids / volume", (nut.isValid(), len(nut.Solids()), round(nut.Volume(), 1)))
# ---------------------------------------------------------------- notch width at the bed face and higher (hub, notch at 0 deg)
for z in (-6.99, -6.9, -6.5, -6.0):
    sl = hub.intersect(box(41.9, 42.7, -3.0, 3.0, z - 0.005, z + 0.005))
    ys = sorted([(s.BoundingBox().ymin, s.BoundingBox().ymax) for s in sl.Solids()])
    gap = [round(b[0] - a[1], 3) for a, b in zip(ys[:-1], ys[1:])]
    row("notch at 0 deg, width at z %.2f (r 41.9..42.7)" % z, gap)
# ---------------------------------------------------------------- the lock screw in its notch (240 deg), as the package places it
from bought import hardware  # noqa: E402
lump_r = 42.1
for ang_off in (0.0,):
    sx, sy = polar_xy(lump_r, 240.0)
    tip = -7.0 + 1.2 - 0.125
    scr = hardware.dog_point_m3x6(worst=True).mirror("XY").translate(V(sx, sy, tip - 6.0))
    row("dog screw (dia 2.0) vs hub: overlap mm3 / distance", (round(common_volume(scr, hub), 4), round(min_distance(scr, hub), 3)))
    row("dog screw vs nut: overlap mm3 (thread cut in the 2.7 hole: expected > 0)", round(common_volume(scr, nut), 2))
    hole = cylinder(1.35, -12.0, -8.0, sx, sy)
    row("nut material inside the dia 2.7 hole cylinder z -11.5..-8.1 (mm3)", round(common_volume(cylinder(1.3, -11.5, -8.1, sx, sy), nut), 3))
    for zz in (-11.0, -9.0, -8.2):
        # wall round the hole: smallest distance from the dia 2.7 hole's surface to the air outside the lump at this height
        outside = cylinder(6.0, zz - 0.01, zz + 0.01, sx, sy).cut(nut).cut(cylinder(1.36, zz - 1, zz + 1, sx, sy))
        row("lump wall round the 2.7 hole at z %.1f (hole surface to the air outside)" % zz,
            round(min_distance(cylinder(1.35, zz - 0.01, zz + 0.01, sx, sy), outside), 3) if outside.Volume() > 1e-6 else "no air within r 6")
# ---------------------------------------------------------------- r4 parts: hub, nut, cap, basket, plungers
import lid_hub_nut as L  # noqa: E402
r4hub = L.build_hub().shape
r4nut, _ = L.build_nut()
row("r4 hub / nut built", (round(r4hub.Volume(), 1), round(r4nut.Volume(), 1)))
# master zones (definition section 3): boolean difference printed vs r4 in each zone
zones = {
    "hub flange underside (clamp face) r 44.8..54.2, z -1.2..1.8 (below the face)": ("hub", ring(44.8, 54.2, -1.2, 1.8)),
    "hub twist-lock: r 44.2..59, z 1.9..8.5 (tongues, posts, lugs, ramps, detents)": ("hub", ring(44.2, 59.0, 1.9, 8.5)),
    "hub register dia 72.50 and well top: r 35.0..38.0, z 0.9..3.75": ("hub", ring(35.0, 38.0, 0.9, 3.75)),
    "hub flange top / spanner seats r 38..56, z 0.0..3.75": ("hub", ring(38.0, 56.0, 0.0, 3.75)),
    "nut top cone + collar r 43.9..62.5, z -10.2..-0.5 above the top cone line": ("nut", None),
    "nut lip r 56..62.5 z -11..-7": ("nut", ring(56.0, 62.5, -11.0, -7.0)),
}
for k, (w, z_) in zones.items():
    a, b = (hub, r4hub) if w == "hub" else (nut, r4nut)
    if z_ is None:   # nut: the solid above the cone line 0.3 under the top face (the clamp face layer)
        (r0, z0), (r1, z1) = P["nut_top"]
        prof = [(43.9, -0.5), (45.2, -0.5), (45.2, z0 + (z1 - z0) * (45.2 - r0) / (r1 - r0) - 0.3), (62.5, z1 + (z1 - z0) * 0.5 / (r1 - r0) - 0.3), (62.5, 2.0), (43.9, 2.0)]
        z_ = cq.Solid.revolve(cq.Face.makeFromWires(cq.Workplane("XZ").polyline(prof).close().wires().val()), 360, V(0, 0, 0), V(0, 0, 1))
    pa, pb = a.intersect(z_), b.intersect(z_)
    row("ZONE " + k + ": printed-minus-r4 / r4-minus-printed (mm3)", (round(pa.cut(pb).Volume(), 3), round(pb.cut(pa).Volume(), 3)))
import lid_cartridge  # noqa: E402
cps, _ = lid_cartridge.build(P)
cap = [p for p in cps if p.pn == "M-C01"][0].shape
ringc = [p for p in cps if p.pn == "M-C02"][0].shape
import lid_basket  # noqa: E402
bps, _ = lid_basket.build(P)
bask = [p for p in bps if p.pn == "M-K01"][0].shape
import puck_drum  # noqa: E402
pls = puck_drum.plunger_solids()
dome, drum = ld("M-D01_dome"), ld("M-FW01_lower-drum")
plugs = ld("M-F04_plunger-plugs")
sleeve = ld("M-F02_pilot-sleeve")
pairs = [("hub", hub, "nut", nut), ("hub", hub, "dome (printed)", dome), ("nut", nut, "dome (printed)", dome),
         ("hub", hub, "lower drum (printed)", drum), ("nut", nut, "lower drum (printed)", drum), ("hub", hub, "pilot sleeve (printed)", sleeve),
         ("nut", nut, "r4 cap M-C01 (locked)", cap), ("hub", hub, "r4 cap M-C01", cap), ("nut", nut, "r4 nozzle ring M-C02", ringc),
         ("nut", nut, "r4 basket M-K01", bask), ("hub", hub, "plugs (printed)", plugs)]
for i, p in enumerate(pls):
    pairs.append(("hub", hub, "ball plunger %d (r4 place)" % i, p))
for na, a, nb, b in pairs:
    v = common_volume(a, b)
    d = min_distance(a, b) if v < 1e-3 else 0.0
    row("PAIR %s / %s: overlap mm3, distance" % (na, nb), (round(v, 3), round(d, 3)))
# the printed nut against the r4 cap: what of the nut is new near the cap (spokes, lumps, posts to z -12.0)
row("r4 cap z range / nut z range", ((round(cap.BoundingBox().zmin, 2), round(cap.BoundingBox().zmax, 2)), (round(nut.BoundingBox().zmin, 2), round(nut.BoundingBox().zmax, 2))))
# radial: cap chimney radius at the ring bore, ear tip radius (r4)
for zz in (-11.5, -10.5, -9.5):
    s = cap.intersect(ring(30.0, 40.0, zz - 0.01, zz + 0.01))
    rr = [math.hypot(v.X, v.Y) for v in s.Vertices()]
    row("r4 cap r range at z %.1f (r 30..40)" % zz, (round(min(rr), 3), round(max(rr), 3)) if rr else None)
json.dump({k: (list(v) if isinstance(v, tuple) else v) for k, v in res.items()}, open(os.path.join(HERE, "fits.json"), "w"), indent=1, default=str)
print("done %.0f s" % (time.time() - t0))
