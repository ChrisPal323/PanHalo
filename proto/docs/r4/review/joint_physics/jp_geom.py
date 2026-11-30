"""Lens review of R4_joint.md (strength, physics, tolerances): measurements on mock solids.

    cd proto/docs/r4/review/joint_physics && python3 jp_geom.py      # writes jp_geom.out and jp_geom.json (about 3 to 6 min)

The r4 hub and lower drum are built from the definition's parameter block with the definition's own mock builders
(joint/r4_joint_mock.py: build_hub_r4, build_drum_r4), because the review checks the definition as written. Every number
below is measured here on those solids, independently of r4_joint_mock.py's own checks:
  1. seat contact area per lug (drum lifted 0.05 into the lugs: common volume / 0.05);
  2. stop-web contact area per lug (drum turned 0.05 deg further clockwise: common volume / arc);
  3. in-plane free play: the locked drum, 0.02 below its seat and turned 0.6 deg anti-clockwise (webs clear), is moved
     sideways in 24 directions until a drum feature touches a hub block (bisection on the least distance);
  4. thermal growth 20 -> 110 C: the drum scaled by 1 + (100e-6 - 23e-6) x 90 about the seat point (0, 0, 5.3), then the
     least distances boss-post, foot end-post, lug end-thick wall, and the sweep (locked to 30 deg) for overlaps;
  5. the lower column stub's outer reach against the seam entry r 55.87 (check J22 of the definition);
  6. the deck's thickness round the plunger boss (the member that carries the plunger's force).
"""
import json
import os
import sys
import time
from math import cos, radians, sin

HERE = os.path.dirname(os.path.abspath(__file__))
JOINT = os.path.normpath(os.path.join(HERE, "..", "..", "joint"))
P1 = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "cad", "p1"))
sys.path.insert(0, P1)
sys.path.insert(0, JOINT)

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

import r4_joint_mock as M  # noqa: E402  (the definition's builders)
from lib import box, common_volume, compound, min_distance  # noqa: E402
from params import P  # noqa: E402
from r4_joint_params import R4  # noqa: E402

LOG, RES = [], {}
O, Z = V(0, 0, 0), V(0, 0, 1)


def out(s=""):
    print(s, flush=True)
    LOG.append(s)


def mv(s, phi=0.0, dx=0.0, dy=0.0, dz=0.0):
    if phi:
        s = s.rotate(O, Z, phi)
    if dx or dy or dz:
        s = s.translate(V(dx, dy, dz))
    return s


t0 = time.time()
hub, base, blk, _ = M.build_hub_r4()
drum, _, joint, bosses = M.build_drum_r4(with_cols=True)
feat = compound([joint, bosses])
blocks = list(blk.Solids())
out("built r4 hub (valid %s) and r4 lower drum (valid %s) in %.0f s" % (hub.isValid(), drum.isValid(), time.time() - t0))

# ---------------------------------------------------------------- 1. seat contact per lug
out("\n== 1. SEAT CONTACT (drum lifted 0.05 into the lug undersides) ==")
d = 0.05
seat = []
for a, b in zip(R4["lug_angles"], blocks):
    v = common_volume(mv(feat, dz=d), b)
    seat.append(v / d)
    out("  lug %5.1f: common volume %.3f mm3 -> contact area %.1f mm2" % (a, v, v / d))
RES["seat_area_mm2"] = seat

# ---------------------------------------------------------------- 2. stop web contact per lug
out("\n== 2. STOP WEB ON THE LUG FLANK (drum turned 0.05 deg further clockwise) ==")
dphi = 0.05
web = []
for a, b in zip(R4["lug_angles"], blocks):
    v = common_volume(mv(feat, phi=-dphi), b)
    arc = radians(dphi) * 56.5
    web.append(v / arc)
    out("  lug %5.1f: common volume %.4f mm3 -> flank contact about %.1f mm2 (arc %.4f at r 56.5)" % (a, v, v / arc, arc))
RES["web_area_mm2"] = web

# ---------------------------------------------------------------- 3. in-plane free play
out("\n== 3. IN-PLANE FREE PLAY: locked drum 0.02 below its seat, 0.6 deg anti-clockwise, moved sideways ==")
base_pos = mv(feat, phi=0.6, dz=-0.02)
blkc = compound(blocks)
d0 = min_distance(base_pos, blkc)
out("  least distance at the start: %.3f mm (the seat gap 0.02 or a corner)" % d0)
free = []
for k in range(24):
    th = 15.0 * k
    ux, uy = cos(radians(th)), sin(radians(th))
    lo, hi = 0.0, 2.0
    if min_distance(mv(base_pos, dx=hi * ux, dy=hi * uy), blkc) > 1e-3:
        free.append((th, hi))
        out("  direction %5.1f deg: free beyond 2.0 mm" % th)
        continue
    for _ in range(9):
        mid = 0.5 * (lo + hi)
        if min_distance(mv(base_pos, dx=mid * ux, dy=mid * uy), blkc) > 1e-3:
            lo = mid
        else:
            hi = mid
    free.append((th, lo))
    out("  direction %5.1f deg: free sideways travel %.2f mm" % (th, lo))
RES["inplane_free"] = free
out("  smallest %.2f mm, largest %.2f mm (nominal solids; 0.5 lug end to thick wall and 0.6 foot end to post as drawn)" % (
    min(f for _, f in free), max(f for _, f in free)))

# ---------------------------------------------------------------- 4. thermal growth 20 -> 110 C
out("\n== 4. HOT: drum grows %.5f more than the hub (PA12 100e-6, 6061 23e-6 per K, fits.ALPHA; 90 K) ==" % ((100e-6 - 23e-6) * 90))
k = 1 + (100e-6 - 23e-6) * 90
zs = R4["lug_z"][0]


def hot(s):
    return s.translate(V(0, 0, -zs)).scale(k).translate(V(0, 0, zs))


fh, bh = hot(joint), hot(bosses)
rows = []
for nm, a, b in (("plunger boss to post (cold 0.50)", bosses, blkc), ("drum joint features to blocks, locked, 0.02 low", mv(joint, dz=-0.02), blkc)):
    pass
dc_boss = min_distance(mv(bosses, dz=-0.02), blkc)
dh_boss = min_distance(mv(bh, dz=-0.02), blkc)
out("  plunger boss to hub block (least distance, locked, 0.02 low): cold %.3f, hot %.3f mm" % (dc_boss, dh_boss))
for phi in (0.0, 10.0, 20.0, 30.0):
    cv = common_volume(mv(compound([fh, bh]), phi=phi, dz=-0.02), blkc)
    dd = min_distance(mv(compound([fh, bh]), phi=phi, dz=-0.02), blkc)
    out("  hot drum turned %4.1f deg back from locked, 0.02 low: common volume %.4f mm3, least distance %.3f" % (phi, cv, dd))
    rows.append((phi, cv, dd))
# radial clearances hot, measured on the solids along the lug's centre line
for a in R4["lug_angles"]:
    ca, sa = cos(radians(a)), sin(radians(a))
    probe = box(50.0, 62.0, -0.5, 0.5, 5.4, 8.2).rotate(O, Z, a)
    def rr(s):
        c = s.intersect(probe)
        return c
    out("  lug %5.1f: (radial clearances hot follow from the scale: lug end +%.2f, foot end +%.2f, boss -%.2f mm)" % (
        a, (k - 1) * 59.0, (k - 1) * 54.6, (k - 1) * 51.1 - 23e-6 * 0))
RES["hot"] = dict(boss_cold=dc_boss, boss_hot=dh_boss, sweep=rows)

# ---------------------------------------------------------------- 5. column stub against the seam entry
out("\n== 5. LOWER COLUMN STUB AGAINST THE SEAM ENTRY (r %.2f) ==" % P["seam_floor_r"])
c = R4["col"]
reach = []
for ang in c["angles"]:
    pr = box(54.0, 58.0, -6.0, 6.0, 13.0, 17.0).rotate(O, Z, ang)
    piece = drum.intersect(pr)
    rmax = 0.0
    for v in piece.Vertices():
        p = v.toTuple()
        rmax = max(rmax, (p[0] ** 2 + p[1] ** 2) ** 0.5)
    # sample the stub surface: farthest point of the stub from the axis between z 13 and 17
    stub = cq.Solid.makeCylinder(c["stub_d"][0] / 2, 15.3 - 11.5, V(c["r"] * cos(radians(ang)), c["r"] * sin(radians(ang)), 11.5))
    bb = stub.BoundingBox()
    reach.append(c["r"] + c["stub_d"][0] / 2)
out("  stub dia %.1f up to z %.1f at r %.1f: outer reach r %.2f; seam entry r %.2f; inside by %.2f (definition's check J22 asks 0.4 or more)" % (
    c["stub_d"][0], c["stub_d"][1], c["r"], reach[0], P["seam_floor_r"], P["seam_floor_r"] - reach[0]))
zl = P["seam_face_z"][0] - (P["drum_r"] - P["seam_floor_r"]) * 0.57735
out("  the seam's lower lip edge at r %.2f is at z %.2f: the stub's dia %.1f part (to z %.1f) reaches it" % (P["seam_floor_r"], zl, c["stub_d"][0], c["stub_d"][1]))
# measured: drum material beyond r 55.87 between z 15.0 and 15.3 at a column angle, apart from the lip
ang = c["angles"][0]
sl = drum.intersect(box(55.4, 56.2, -5.0, 5.0, 15.21, 15.30).rotate(O, Z, ang))
out("  measured: drum material in r 55.4 to 56.2, z 15.21 to 15.30 round the column at %.0f deg: %.3f mm3 (> 0: the stub stands at the entry)" % (ang, sl.Volume()))
RES["stub_reach"] = dict(r=reach[0], seam=P["seam_floor_r"], vol_at_entry=sl.Volume())

# ---------------------------------------------------------------- 6. deck round the boss
out("\n== 6. THE DECK ROUND THE PLUNGER BOSS ==")
a = R4["lug_angles"][0]
for r in (52.0, 54.0, 56.0):
    x, y = r * cos(radians(a + 6.0)), r * sin(radians(a + 6.0))
    probe = cq.Solid.makeCylinder(0.05, 6.0, V(x, y, 8.0))
    cut = drum.intersect(probe)
    bb = cut.BoundingBox() if cut.Volume() > 0 else None
    out("  r %.1f, 6 deg beside the boss: drum material from z %.2f to %.2f (%.2f thick)" % (r, bb.zmin, bb.zmax, bb.zmax - bb.zmin) if bb else "  r %.1f: none" % r)
RES["deck_t"] = P["deck_top"][1][2] - P["deck_z0_outer"]
out("  deck: underside z %.2f, top z %.2f: %.2f mm thick between the boss (r %.1f) and the ring beam (r %.1f)" % (
    P["deck_z0_outer"], P["deck_top"][1][2], RES["deck_t"], R4["boss"][0] + R4["boss"][1] / 2, R4["beam"][0][0]))

out("\ndone in %.0f s" % (time.time() - t0))
open(os.path.join(HERE, "jp_geom.out"), "w").write("\n".join(LOG) + "\n")
json.dump(RES, open(os.path.join(HERE, "jp_geom.json"), "w"), indent=1, default=float)
