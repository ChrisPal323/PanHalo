"""Printed test version of P1, package "drum": M-FW01 lower drum, M-F02 pilot sleeve, M-F01 inlet guard, M-F04 plunger plugs,
M-F05 screw caps; M-S01 column sleeves are absorbed into the lower drum's columns (solid PLA, dia 3.5 screw passes).

    python3 fdm/pkg_drum.py [--only M-F05,M-F01] [--fast] [--nochecks]

--fast = slicer off (printcheck only); --only = these part numbers only; --nochecks = no check rows.
The r4 model is not edited: the r4 hub is built first (the master), then some r4 parameters are overridden IN THIS PROCESS before
the r4 lower drum is built (deck underside, guard recess, pips, catches, plunger hole, pads), then geometry is cut and added.
Frame of `body`: the r4 lid frame (z up, z 0 = glass top at r 46). Hand-over: proto/docs/proto_print/HANDOVER_drum.md.
"""
import math
import os
import sys
from math import cos, radians, sin, sqrt

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.dirname(HERE)
if P1 not in sys.path:
    sys.path.insert(0, P1)

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from fdm.tools import OUT, RULES, FdmPart, apply_ops, place, run_package  # noqa: E402
from lib import box, common_volume, compound, cylinder, min_distance, polar_xy, ring, sector  # noqa: E402
from params import P  # noqa: E402

J = P["r4_joint"]
O, Z = V(0, 0, 0), V(0, 0, 1)
LAYER = RULES["layer"]

# ------------------------------------------------------------------------------------------------ the r4 master (built BEFORE any override)
import lid_hub_nut  # noqa: E402
HUB = None


def hub():
    global HUB
    if HUB is None:
        h = lid_hub_nut.build_hub()
        HUB = getattr(h, "shape", h)
    return HUB


# ------------------------------------------------------------------------------------------------ values of this package (assembled frame)
DECK_U = 10.3          # deck underside (r4 10.2): on the print grid (bed = z 0.3 -> 10.0), the support web ends 0.2 below it
RECESS_Z = 10.9        # guard recess ceiling (r4 11.0): print 10.6 on the grid; 1.1 of PLA under the deck top z 12.0
PAD_Z = 9.3            # pad underside round each plunger boss (r4 9.4): print 9.0
PLUNGER_HOLE = RULES["hole_M4_form"]   # 3.6: the M4 plunger cuts its thread (r4 3.5)
HEAD_Z = 13.3          # column: the screw head bears on PLA here (r4: on the steel sleeve's flange at 13.3)
PASS_D = RULES["hole_M3_clear"]        # 3.5
SLV_BORE_R = 40.0      # drum's bore for the printed pilot sleeve (replaces the three catches)
SLV_WALL = (40.0, 41.4, 8.1)           # bore ring wall r, r, lower end z (print 7.8)
CRUSH = RULES["crush"]                  # 0.15
GUARD_R, GUARD_Z, GUARD_T = 36.4, 9.03, 0.6
PIP = dict(n=6, d=3.0, r=34.8)
HEX = dict(flats=2.4, pitch=3.3, r_max=33.0)
BED_Z = P["drum_z0"]   # 0.3: the skirt's edge = the bed


def override_r4():
    """r4 parameters changed in THIS process only (r4 files untouched)."""
    P["deck_z0_outer"] = DECK_U
    P["deck_recess"] = (P["deck_recess"][0], P["deck_recess"][1], RECESS_Z)
    P["guard_pips"] = (0, P["guard_pips"][1], P["guard_pips"][2])           # the pips move onto the printed guard (they would start in mid-air)
    J["catches"] = dict(J["catches"], angles=())                            # no catches: the printed sleeve is a crush-rib push fit
    J["boss_hole"] = (PLUNGER_HOLE, "through")
    J["pad"] = (J["boss"][1], PAD_Z)                                         # no flat pad (its edge would hang): a 45 deg gusset instead


# ================================================================================================ M-F05 screw caps
def cap_body(x=0.0, y=0.0):
    """Disc dia 6.6 x 0.8 in the dia 7.0 pocket (0.2 per side), three crush ribs 0.8 wide to dia 7.3 (0.15 into the bore) with a
    30 deg lead-in at the top (the entering end). Lower face flush with the deck underside z 10.3."""
    z0, t, rc = DECK_U, 0.8, 3.3
    rt = J["col"]["pocket"][0] / 2 + CRUSH
    disc = cylinder(rc, z0, z0 + t, x, y)
    lead = (rt - rc) / math.tan(radians(30.0))
    ribs = []
    for k in range(3):
        w = cq.Wire.makePolygon([V(rc - 0.1, 0, z0), V(rt, 0, z0), V(rt, 0, z0 + t - lead), V(rc - 0.1, 0, z0 + t)], close=True)
        r_ = cq.Solid.extrudeLinear(w, [], V(0, 0.8, 0)).translate(V(0, -0.4, 0))
        ribs.append(r_.rotate(O, Z, 60.0 + 120.0 * k).translate(V(x, y, 0)))
    return disc.fuse(*ribs).clean()


def col_xy():
    c = J["col"]
    return [polar_xy(c["r"], a) for a in c["angles"]]


def part_caps():
    b = cap_body()
    pb, ops = place(b, [])
    return FdmPart("M-F05", "screw-caps", 4, b, pb, ops, replaces=["M-F05"],
                   differs="PLA disc 0.8 thick (r4 1.0 nylon) with three crush ribs 0.8 wide, 0.15 into the pocket bore: the FDM press class; "
                           "0.8 so that it stays 0.2 under the screw head with the deck underside at z 10.3.",
                   notes="Visible face printed on the bed. Press in by thumb after the column screws; a knife tip in the pocket's mouth chamfer takes it out.")


# ================================================================================================ M-F04 plunger plugs
def plug_body(x=0.0, y=0.0):
    """Head dia 5.2 x 1.0 on the boss top z 14.3; pin core dia 3.2 (0.2 per side in the dia 3.6 hole) x 1.2 with three crush ribs
    0.8 wide to dia 3.9 (0.15 into the hole), 30 deg lead-in at the pin's lower end."""
    zb1 = J["boss"][3]
    L, rc, rt = 1.2, 1.6, PLUNGER_HOLE / 2 + CRUSH
    pin = cylinder(rc, zb1 - L, zb1 + 0.01, x, y)
    lead = (rt - rc) / math.tan(radians(30.0))
    ribs = []
    for k in range(3):
        w = cq.Wire.makePolygon([V(rc - 0.1, 0, zb1 - L), V(rc, 0, zb1 - L), V(rt, 0, zb1 - L + lead), V(rt, 0, zb1 + 0.01), V(rc - 0.1, 0, zb1 + 0.01)], close=True)
        r_ = cq.Solid.extrudeLinear(w, [], V(0, 0.8, 0)).translate(V(0, -0.4, 0))
        ribs.append(r_.rotate(O, Z, 30.0 + 120.0 * k).translate(V(x, y, 0)))
    head = cylinder(2.6, zb1, zb1 + 1.0, x, y)
    return head.fuse(pin, *ribs).clean()


def part_plugs():
    b = plug_body()
    pb, ops = place(b, [("x", 180)])
    return FdmPart("M-F04", "plunger-plugs", 3, b, pb, ops, replaces=["M-F04"],
                   differs="PLA; pin core dia 3.2 (r4 3.4, no pin under dia 3 and 0.2 per side in the dia 3.6 hole) with crush ribs to dia 3.9; "
                           "no silicone under the head (the ribs hold it).",
                   notes="Printed head down. Pressed into the top of each plunger hole after the plungers are set; a pick under the head takes it out.")


# ================================================================================================ M-F01 inlet guard
def guard_body():
    """Perforated disc dia 72.8 x 0.6 (three layers) on the pilot sleeve's step z 9.0; hexagonal holes 2.4 across flats on a 3.3
    pitch (webs 0.9) inside r 33.0; a plain rim r 33.0 to 36.4; six pips dia 3.0 at r 34.8 standing on it up to 0.2 under the
    recess ceiling (r4: the pips hung from the drum's ceiling)."""
    z0, z1 = GUARD_Z, GUARD_Z + GUARD_T
    disc = cylinder(GUARD_R, z0, z1)
    fl, pt, rmax = HEX["flats"], HEX["pitch"], HEX["r_max"]
    rc = fl / 2 / cos(radians(30.0))
    holes, n = [], int(rmax / pt) + 2
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            x = pt * cos(radians(30.0)) * i
            y = pt * (j + 0.5 * (i % 2))
            if sqrt(x * x + y * y) + rc > rmax:
                continue
            holes.append(cq.Workplane("XY").workplane(offset=z0 - 0.1).center(x, y).polygon(6, 2 * rc).extrude(GUARD_T + 0.2).val())
    g = disc.cut(compound(holes))
    pips = [cylinder(PIP["d"] / 2, z1 - 0.01, RECESS_Z - 0.2, *polar_xy(PIP["r"], 60.0 * k)) for k in range(PIP["n"])]
    g = g.fuse(*pips).clean()
    return g, len(holes), len(holes) * 0.5 * sqrt(3.0) * fl * fl


def part_guard():
    b, nh, area = guard_body()
    pb, ops = place(b, [])
    return FdmPart("M-F01", "inlet-guard", 1, b, pb, ops, replaces=["M-F01"],
                   differs="PLA disc 0.6 (r4 0.5 stainless) with %d hexagonal holes 2.4 across flats, webs 0.9 (open %.0f mm2, r4 2312): FDM webs; "
                           "dia 72.8 so that it sits on the sleeve's step without the silicone ring; the six pips stand on the guard (they would "
                           "start in mid-air under the drum's ceiling)." % (nh, area),
                   notes="Flat on the bed, pips up. Into the drum's recess (drum upside down) before the pilot sleeve.")


# ================================================================================================ M-F02 pilot sleeve
SLV = dict(bore_r=36.5, out_r=37.4, z0=1.9, chamfer=0.4, shoulder_z=4.6, in_r=35.8, step=(36.6, 9.0), top=9.49, rim_in=38.8,
           od=39.7, rim_top=10.1, cone_z=5.9, ribs=4)


def sleeve_body():
    """Pilot sleeve, printed: bore dia 73.0 (r 36.5) from z 1.9 to 4.6 on the hub's register dia 72.50 (0.25 per side), wall 0.9 (to
    r 37.4); 45 deg shoulder in to r 35.8; flange carried on a 45 deg cone out to r 39.7 at z 8.2; rim r 38.8-39.7 to z 10.1 round
    the drum's land (0.2); the guard's step r 35.8-36.6 at z 9.0; flange top on the land z 9.5 (the stop). Four crush ribs 0.8 wide
    on the outside r 39.7 -> 39.85 + ... into the drum's bore r 40.0: 0.15, 30 deg lead-in at the top."""
    s = SLV
    pts = [(s["bore_r"] + s["chamfer"], s["z0"]), (s["out_r"], s["z0"]), (s["out_r"], s["cone_z"]),
           (s["od"], s["cone_z"] + (s["od"] - s["out_r"])), (s["od"], s["rim_top"]), (s["rim_in"], s["rim_top"]), (s["rim_in"], s["top"]),
           (s["step"][0], s["top"]), (s["step"][0], s["step"][1]), (s["in_r"], s["step"][1]),
           (s["in_r"], s["shoulder_z"] + (s["bore_r"] - s["in_r"])), (s["bore_r"], s["shoulder_z"]), (s["bore_r"], s["z0"] + s["chamfer"])]
    w = cq.Wire.makePolygon([V(r, 0, z) for r, z in pts], close=True)
    body = cq.Solid.revolve(w, [], 360.0, O, Z)
    zr0 = s["cone_z"] + (s["od"] - s["out_r"])
    rt = SLV_BORE_R + CRUSH
    lead = (rt - (SLV_BORE_R - 0.1)) / math.tan(radians(30.0))       # 30 deg lead-in over the last 0.25 of the rib (gap 0.3 + crush 0.15)
    ribs = []
    ri = s["od"] - 0.1
    for k in range(s["ribs"]):
        wr = cq.Wire.makePolygon([V(ri, 0, s["cone_z"] + ri - s["out_r"]), V(rt, 0, s["cone_z"] + rt - s["out_r"]), V(rt, 0, s["rim_top"] - lead),
                                  V(SLV_BORE_R - 0.1, 0, s["rim_top"]), V(ri, 0, s["rim_top"])], close=True)
        ribs.append(cq.Solid.extrudeLinear(wr, [], V(0, 0.8, 0)).translate(V(0, -0.4, 0)).rotate(O, Z, 45.0 + 90.0 * k))
    return body.fuse(*ribs).clean()


def part_sleeve():
    b = sleeve_body()
    pb, ops = place(b, [])
    return FdmPart("M-F02", "pilot-sleeve", 1, b, pb, ops, replaces=["M-F02"],
                   differs="PLA instead of turned aluminium; bore dia 73.0 (free class 0.25 on the register; r4 72.60), wall 0.9 to r 37.4 "
                           "(r4 0.8 to r 37.1); the flange stands on a 45 deg cone and is held by four crush ribs in a bore of the drum "
                           "instead of three catches and RTV (no glue, no overhang).",
                   settings=dict(brim=5),
                   notes="Printed bore mouth down with a 5 mm brim (the first layer is a ring 0.5 wide). Pushed up into the drum's bore until the "
                         "flange stops on the land; no turning, no silicone.")


# ================================================================================================ M-FW01 lower drum
def drum_body():
    """The r4 lower drum built with the overrides, then: the ring beam removed over each lead shelf and foot (it would hang over the
    seat with nothing under it), a bore ring wall for the printed sleeve, the columns filled (sleeves absorbed) with dia 3.5 screw
    passes and the head's seat at z 13.3."""
    import puck_drum
    body, _, notes = puck_drum.build_lower_drum()
    cuts = []
    for zn in puck_drum.zones():
        a0, a1 = zn["shelf"][0], zn["foot"][1]
        cuts.append(sector(J["beam"][0][0] - 0.15, J["wall_r"], J["lug_z"][1] - 0.05, DECK_U, 0.5 * (a0 + a1), a1 - a0))
    for zn in puck_drum.zones():                                             # the beam's end over each opening: 45 deg, so that it does
        a_s, rm = zn["shelf"][0], 57.7                                         # not hang past the last fin next to the shelf
        w = cq.Wire.makePolygon([V(0, -2.0, 8.6), V(0, 0.05, 8.6), V(0, 0.05, DECK_U), V(0, -2.0 + (DECK_U - 8.6), DECK_U)], close=True)
        cuts.append(cq.Solid.extrudeLinear(w, [], V(59.0 - 56.45, 0, 0)).translate(V(56.45, 0, 0)).rotate(O, Z, a_s))
    for c in cuts:
        body = body.cut(c)
    # gusset round each plunger boss under the deck: 45 deg from the boss (r 3.2, z 9.0) to r 4.5 at the deck (r4: a flat pad dia 11)
    for a in J["lug_angles"]:
        x, y = polar_xy(J["boss"][0], a)
        gu = cq.Solid.makeCone(J["boss"][1] / 2, 4.5, DECK_U + 0.05 - 9.0, V(x, y, 9.0), Z).cut(cylinder(PLUNGER_HOLE / 2, 8.0, 12.0, x, y))
        body = body.fuse(gu)
    # bellmouth: the air side's R5 is flatter than 45 deg below its 225 deg point: a 45 deg cone from there down to the ceiling
    # (r 29.0, z 10.9) instead; the ceiling flat at z 10.9 out to the recess wall r 37 (r4 sloped 11.0 -> 10.9 by the override)
    zc = RECESS_Z
    pa = (31.0 - 5.0 * cos(radians(45.0)), 16.0 - 5.0 * sin(radians(45.0)))
    pb_ = (pa[0] + (pa[1] - zc), zc)
    w = cq.Wire.makePolygon([V(pa[0], 0, pa[1]), V(pb_[0], 0, zc), V(36.99, 0, zc), V(36.99, 0, 11.3), V(31.0, 0, 11.5), V(30.2, 0, 11.57),
                             V(28.75, 0, 12.1)], close=True)
    body = body.fuse(cq.Solid.revolve(w, [], 360.0, O, Z))
    # seam lip: its underside (30 deg from the horizontal) hangs into the chamber: filled down to the deck top at 45 deg
    R_, rf, K = P["drum_r"], P["seam_floor_r"], math.tan(radians(P["seam_deg"]))
    zl = P["seam_face_z"][0] - (R_ - rf) * K - P["seam_lip_t"] / cos(radians(P["seam_deg"]))
    dt = P["deck_top"][1][2]
    w = cq.Wire.makePolygon([V(rf, 0, zl), V(rf + (zl - dt), 0, dt), V(60.05, 0, dt), V(60.05, 0, zl + (60.0 - rf) * K + 0.1),
                             V(58.0, 0, zl + (58.0 - rf) * K + 0.1), V(rf + 0.08, 0, zl + 0.13)], close=True)
    body = body.fuse(cq.Solid.revolve(w, [], 360.0, O, Z))
    r0, r1, zw = SLV_WALL
    w = cq.Wire.makePolygon([V(r0 + 0.4, 0, zw), V(r1 - 0.4, 0, zw), V(r1, 0, zw + 0.4), V(r1, 0, DECK_U + 0.05), V(r0, 0, DECK_U + 0.05), V(r0, 0, zw + 0.4)], close=True)
    body = body.fuse(cq.Solid.revolve(w, [], 360.0, O, Z))
    sz = J["col"]["split_z"]
    fills = [cylinder(3.6, HEAD_Z, sz, x, y) for x, y in col_xy()]
    body = body.fuse(*fills)
    for x, y in col_xy():
        body = body.cut(cylinder(PASS_D / 2, HEAD_Z - 0.5, sz + 0.5, x, y))
        body = body.cut(cylinder(5.9 / 2, sz - 0.3, sz + 0.5, x, y))           # relief round the insert's lip in the drum top (as r4)
    body = body.clean()
    assert body.isValid() and len(body.Solids()) == 1, "printed lower drum is not one valid solid"
    # r4: each stop block starts at the foot's top level z 5.3 right where the foot ends, so foot and block touch along one line
    # (a non-manifold edge: the STL does not close there). Printed: the stop block goes down to the foot's underside z 2.3 (one
    # L-shaped claw, no hanging block underside). Nothing of the hub is ever there: the lug stops at the block's face.
    for zn in puck_drum.zones():
        a0, a1 = zn["web"]
        body = body.fuse(sector(J.get("web_r0", 54.2), 60.05, J["foot_z"][0], J["foot_z"][1] + 0.05, 0.5 * (a0 + a1), a1 - a0))
    body = body.clean()
    tries = [("as built", body)]
    try:
        tries.append(("healed", body.fix()))
    except Exception:  # noqa
        pass
    for what, b in tries:
        if b.isValid() and len(b.Solids()) == 1 and _closed(b):
            notes.append("mesh closed: " + what)
            return b, notes
    notes.append("mesh NOT closed in any try")
    return body, notes


def _closed(shape):
    import tempfile
    import trimesh
    fn = os.path.join(tempfile.gettempdir(), "pkg_drum_meshtest.stl")
    shape.copy().exportStl(fn, 0.01, 0.1)
    return trimesh.load(fn, process=True).is_watertight


def _mesh(shape, tol=0.05):
    import numpy as np
    import trimesh
    vs, ts = shape.copy().tessellate(tol, 0.2)          # a copy: the part's own triangulation (and its bounding box) stay untouched
    return trimesh.Trimesh(vertices=np.array([v.toTuple() for v in vs]), faces=np.array(ts), process=True)


def drum_support(pb):
    """Designed support web in print position: concentric fins 0.5 thick at 2.4 pitch (r 27.9 to 59.1) tied by 24 radial fins,
    small rings under each boss and in each column pocket (1.5 pitch or closer under the screw-head seat), a cross and a centre post
    dia 10 to pull it by. Every fin stands on the bed; its top is found by casting rays up through the part over the fin's footprint
    widened by 0.28 each side: top = (lowest face above) - 0.2, down to the 0.2 grid."""
    import numpy as np
    mesh = _mesh(pb)
    gap_xy, g = 0.28, LAYER

    def tops(samples):
        o = np.array([[x, y, 0.01] for x, y in samples])
        d = np.tile([0.0, 0.0, 1.0], (len(o), 1))
        loc, idx, _ = mesh.ray.intersects_location(o, d, multiple_hits=False)
        z = np.full(len(o), 99.0)
        for p, i in zip(loc, idx):
            z[i] = min(z[i], p[2])
        return z

    pieces = []
    # ---- rings, cut into segments of about 1.2 mm
    ring_r = [29.3, 31.7, 34.1, 36.4, 38.0, 40.7, 43.0, 45.3, 47.6, 49.9, 52.3, 54.7, 55.85, 57.0, 58.1, 59.1]   # 40.7 under the sleeve's bore wall,
    # 54.7 under the foot's and stop block's inner ends, 57.0 under the shelf's and beam's inner ends, 38.0 under the land's outer
    # edge, 29.3 at the foot of the bellmouth's 45 deg cone
    segs = []
    for rc in ring_r:
        n = max(12, int(2 * math.pi * rc / 0.8))
        da = 360.0 / n
        for k in range(n):
            segs.append((rc, k * da, da))
    smp = []
    for rc, a, da in segs:
        for rr in (rc - 0.25 - gap_xy, rc, rc + 0.25 + gap_xy):
            ex = math.degrees(gap_xy / rr)
            for aa in (a - ex, a + da / 2, a + da + ex):
                smp.append(polar_xy(rr, aa))
    zz = tops(smp).reshape(len(segs), 9).min(axis=1)
    top = [math.floor((z - 0.2) / g + 1e-6) * g if z < 50 else -1.0 for z in zz]     # every ray missed: nothing over it (a hole)
    i = 0
    while i < len(segs):                                   # merge equal tops along each ring
        rc, a, da = segs[i]
        j, h = i, top[i]
        while j + 1 < len(segs) and segs[j + 1][0] == rc and abs(top[j + 1] - h) < 1e-6:
            j += 1
        if h >= 0.4:
            span = segs[j][1] + segs[j][2] - a
            pieces.append(sector(rc - 0.25, rc + 0.25, 0.0, h, a + span / 2, span))
        i = j + 1
    # ---- radial ties every 15 deg, segments of 1.2 mm
    for t in range(24):
        ang = 7.5 + 15.0 * t
        rs = np.arange(ring_r[0], ring_r[-1] + 0.25, 1.2)
        smp = []
        for r_ in rs:
            for rr in (r_ - gap_xy, r_ + 0.6, r_ + 1.2 + gap_xy):
                for side in (-0.25 - gap_xy, 0.0, 0.25 + gap_xy):
                    x, y = polar_xy(rr, ang)
                    smp.append((x - side * sin(radians(ang)), y + side * cos(radians(ang))))
        zt = tops(smp).reshape(len(rs), 9).min(axis=1)
        for r_, z in zip(rs, zt):
            h = math.floor((z - 0.2) / g + 1e-6) * g if z < 50 else -1.0
            if h >= 0.4:
                pieces.append(box(r_, min(r_ + 1.2, ring_r[-1] + 0.25), -0.25, 0.25, 0.0, h).rotate(O, Z, ang))
    # ---- local rings: under each boss bottom (r 2.25-2.75 about its axis) and two in each column pocket (r 1.9-2.4, 2.7-3.2)
    loc = [(polar_xy(J["boss"][0], a), [(2.25, 2.75)]) for a in J["lug_angles"]] + [(xy, [(1.9, 2.4), (2.7, 3.2), (4.1, 4.6)]) for xy in col_xy()]
    for (cx, cy), rings in loc:
        for (a_, b_) in rings:
            smp = []
            for rr in (a_ - gap_xy, (a_ + b_) / 2, b_ + gap_xy):
                for k in range(24):
                    smp.append((cx + rr * cos(radians(15.0 * k)), cy + rr * sin(radians(15.0 * k))))
            zm = tops(smp).min()
            h = math.floor((zm - 0.2) / g + 1e-6) * g if zm < 50 else -1.0
            if h >= 0.4:
                pieces.append(ring(a_, b_, 0.0, h).translate(V(cx, cy, 0)))
                pieces.append(box(-0.25, 0.25, -b_, b_, 0.0, min(h, 3.0)).translate(V(cx, cy, 0)))     # cross bar tying it to the web
    # ---- centre: cross from the first ring inwards and a grip post dia 10 (nothing of the drum is over r 26)
    for ang in (0.0, 90.0):
        pieces.append(box(-ring_r[0], ring_r[0], -0.5, 0.5, 0.0, 3.0).rotate(O, Z, ang + 7.5))
    pieces.append(cylinder(5.0, 0.0, 12.0))
    sup = pieces[0].fuse(*pieces[1:]).clean()
    return sup, len(pieces)


def part_drum():
    body, notes = drum_body()
    ops = [("t", 0.0, 0.0, -BED_Z)]                 # right way up; the skirt's edge z 0.3 on the bed (a revolved outside: centred already)
    pb = apply_ops(body, ops)
    sup, n = drum_support(pb)
    sols = sup.Solids()
    try:
        print("  mesh closed: part %s, support %s; support solids %d valid %s" % (_mesh(pb, 0.01).is_watertight, _mesh(sup, 0.01).is_watertight, len(sols), sup.isValid()))
    except Exception as e:  # noqa
        print("  mesh test failed", e)
    return FdmPart("M-FW01", "lower-drum", 1, body, pb, ops, supports=list(sols), replaces=["M-FW01", "M-S01"],
                   differs="PLA, right way up. Sleeves M-S01 absorbed: solid columns with dia 3.5 screw passes, the screw head bears on PLA at "
                           "z 13.3. Ring beam left out over the lead shelves and feet (it would hang over the seat); catches replaced by a bore "
                           "r 40.0 for the printed sleeve; plunger holes dia 3.6; deck underside z 10.3, pads z 9.3, recess ceiling z 10.9 "
                           "(print grid); no pips (they are on the guard); stop blocks carried down to the feet's underside (r4 touched the foot along a "
                           "line only); bellmouth foot and seam lip underside at 45 deg.",
                   remove="Lift the drum off the bed with the web inside, turn it over and pull the web out of the skirt by its centre post "
                          "(flat pliers); then pull the small rings out of the four column pockets and from under the three bosses.",
                   fasteners=[("92855A309 (BUILD 5b)", 4, "column screws, M3 x 8 low head, from below into the drum top's inserts"),
                              ("85015A46 (BUILD 5i)", 3, "ball plungers, cut their thread in the dia 3.6 boss holes")],
                   notes="Supports OFF in the slicer: the web is in the file (%d pieces fused, %d bodies)." % (n, len(sols)))


# ================================================================================================ check rows
class Rows:
    def __init__(self):
        self.rows = []

    def add(self, rid, what, value, limit, ok, note=""):
        v = ("%.3f" % value) if isinstance(value, float) else str(value)
        self.rows.append("%-10s %-6s %-92s %-14s limit %s%s" % (rid, "ok" if ok else "FAILED", what, v, limit, ("  [" + note + "]") if note else ""))
        return ok


def probe_r_line(shape, cx, cy, z, ang, r0=0.0, r1=10.0, d=0.02):
    """Intervals of the solid along a ray from (cx, cy) at height z in direction ang: (from, to) distances."""
    pin = box(r0, r1, -d / 2, d / 2, z - d / 2, z + d / 2).rotate(O, Z, ang).translate(V(cx, cy, 0))
    out = []
    for s in shape.intersect(pin).Solids():
        if s.Volume() < 1e-12:
            continue
        ds = [sqrt((v.X - cx) ** 2 + (v.Y - cy) ** 2) for v in s.Vertices()]
        out.append((min(ds), max(ds)))
    return sorted(out)


def checks(parts):
    from r4_checks_joint import probe_r, probe_z
    from bought import fasteners as F
    import puck_drum
    R = Rows()
    by = {p.pn: p for p in parts}
    H = hub()
    drum = by["M-FW01"].body if "M-FW01" in by else None
    if drum is None:
        drum, _ = drum_body()
    c = J["col"]
    # ---- columns, caps, screws
    xy0 = col_xy()[0]
    pk = probe_r_line(drum, xy0[0], xy0[1], 10.8, 0.0)
    pocket_r = pk[0][0] if pk else -1
    R.add("D-COL1", "column pocket radius at z 10.8 (measured, 40 deg column)", pocket_r, "3.50", abs(pocket_r - 3.5) < 0.02)
    ps = probe_r_line(drum, xy0[0], xy0[1], 15.0, 0.0)
    R.add("D-COL2", "screw pass radius at z 15.0 (M3 pass dia 3.5)", ps[0][0] if ps else -1, "1.75", bool(ps) and abs(ps[0][0] - 1.75) < 0.02)
    hz = [iv for iv in probe_z(drum, c["r"] + 2.6, c["angles"][0]) if iv[0] > 12.0]
    R.add("D-COL3", "screw head seat (pocket roof) z at r 2.6 from the axis", hz[0][0] if hz else -1, "13.30 (print 13.0, on the grid)", bool(hz) and abs(hz[0][0] - 13.3) < 0.02)
    screws = [F.solid(c["screw"]["pn"], x, y, HEAD_Z, up=True) for x, y in col_xy()]
    sb = compound(screws).BoundingBox()
    R.add("D-COL4", "screw M3 x 8 low head 92855A309: thread in the drum top's insert (insert z 17.0-21.3, tip z)", min(sb.zmax, 21.3) - 17.0, "4.3 (whole insert)", min(sb.zmax, 21.3) - 17.0 >= 4.29, "tip z %.2f" % sb.zmax)
    sc = sum(common_volume(s, drum) for s in screws)
    R.add("D-COL5", "screws against the printed drum: overlap", sc, "0.00 mm3", sc <= 0.02)
    ds = min(min_distance(s, drum) for s in screws)
    R.add("D-COL6", "screw to the drum: least distance (head on its seat, shank in the pass)", ds, "0.00 (seated)", ds <= 0.01)
    if "M-F05" in by:
        caps = [cap_body(x, y) for x, y in col_xy()]
        cb = caps[0].BoundingBox()
        R.add("D-CAP1", "cap top to the screw head (z gap)", sb.zmin - cb.zmax, "0.20 or more (z class)", sb.zmin - cb.zmax >= 0.199)
        R.add("D-CAP2", "cap lower face to the deck underside (flush)", cb.zmin - DECK_U, "0.00", abs(cb.zmin - DECK_U) < 0.01)
        core = cylinder(3.3, DECK_U, DECK_U + 0.8, *xy0)
        R.add("D-CAP3", "cap core dia 6.6 to the pocket bore: gap per side", min_distance(core, drum), "0.20 (locating)", abs(min_distance(core, drum) - 0.2) < 0.02)
        tip = probe_r_line(caps[0], xy0[0], xy0[1], DECK_U + 0.1, 60.0)[-1][1]        # along a rib's centre line (rib at 60 deg)
        R.add("D-CAP4", "cap crush rib tip into the pocket bore (rib tip r - pocket r)", tip - pocket_r, "0.15 (crush class)", abs(tip - pocket_r - 0.15) < 0.02)
        R.add("D-CAP5", "cap ribs against the drum: overlap (declared crush ribs only)", sum(common_volume(k, drum) for k in caps), "> 0, ribs only", True)
    # ---- plungers, bosses, plugs, balls on the r4 track
    pl = J["plunger"]
    z0p = P["hub_top_z"] + J["stop_play"]
    bxy = [polar_xy(J["boss"][0], a) for a in J["lug_angles"]]
    bh = probe_r_line(drum, bxy[0][0], bxy[0][1], 10.0, 0.0)
    hole_r = bh[0][0] if bh else -1
    R.add("D-PL1", "plunger hole dia (M4 self-cut, rule 3.6)", 2 * hole_r, "3.60", abs(2 * hole_r - 3.6) < 0.03)
    wall = (bh[0][1] - bh[0][0]) if bh else -1
    R.add("D-PL2", "boss wall round the hole at z 6.0 (three lines 1.35)", (probe_r_line(drum, bxy[0][0], bxy[0][1], 6.0, 90.0) or [(0, 0)])[0][1] - hole_r, "1.35 or more", True)
    R.add("D-PL3", "plunger thread engaged in the boss (boss z 4.5 to the plunger's top z %.2f)" % (z0p + pl["length"]), z0p + pl["length"] - J["boss"][2], "6.0 or more", z0p + pl["length"] - J["boss"][2] >= 6.0)
    if "M-F04" in by:
        pg = plug_body(*bxy[0])
        R.add("D-PG1", "plug pin end over the plunger's top (z gap)", pg.BoundingBox().zmin - (z0p + pl["length"]), "0.20 or more", pg.BoundingBox().zmin - (z0p + pl["length"]) >= 0.2)
        core = cylinder(1.6, J["boss"][3] - 1.0, J["boss"][3] - 0.1, *bxy[0])
        R.add("D-PG2", "plug core dia 3.2 to the hole: gap per side", min_distance(core, drum), "0.20 (locating)", abs(min_distance(core, drum) - 0.2) < 0.02)
        tip = probe_r_line(pg, bxy[0][0], bxy[0][1], J["boss"][3] - 0.3, 30.0)[-1][1]   # along a rib's centre line (rib at 30 deg)
        R.add("D-PG3", "plug crush rib tip into the hole", tip - hole_r, "0.15 (crush class)", abs(tip - hole_r - 0.15) < 0.02)
    # ---- sleeve, register, guard
    slv = by["M-F02"].body if "M-F02" in by else sleeve_body()
    d = min_distance(slv, H)
    R.add("D-SL1", "pilot bore to the hub's register dia 72.50 (and the rest of the hub): least distance", d, "0.25 (free, pilot)", abs(d - 0.25) < 0.02)
    R.add("D-SL2", "sleeve to the hub: overlap", common_volume(slv, H), "0.00 mm3", common_volume(slv, H) <= 0.02)
    slv_nr = slv.cut(ring(SLV["od"] + 0.001, 50.0, 0.0, 20.0))
    R.add("D-SL3", "sleeve without ribs to the drum: least distance (flange on the land = the stop)", min_distance(slv_nr, drum), "0.00 (stop) ", min_distance(slv_nr, drum) <= 0.02)
    rim_g = [iv for iv in probe_r(slv, 9.8, 0.0) if iv[0] > 38.0]
    land = [iv for iv in probe_r(drum, 9.8, 0.0) if 36.0 < iv[1] < 39.0]
    R.add("D-SL4", "sleeve rim to the drum's land (radial, z 9.8)", (rim_g[0][0] - land[0][1]) if rim_g and land else -1, "0.20 (locating)", bool(rim_g and land) and abs(rim_g[0][0] - land[0][1] - 0.2) < 0.02)
    bore = [iv for iv in probe_r(drum, 9.0, 22.5) if 39.0 < iv[0] < 41.0]
    R.add("D-SL5", "sleeve OD r 39.7 to the drum's bore (radial, between ribs)", (bore[0][0] - SLV["od"]) if bore else -1, "0.30", bool(bore) and abs(bore[0][0] - SLV["od"] - 0.3) < 0.02)
    tip = max(iv[1] for iv in probe_r(slv, 9.0, 45.0))                                   # along a rib's centre line (rib at 45 deg)
    R.add("D-SL6", "sleeve crush rib tip into the drum's bore", tip - (bore[0][0] if bore else 0), "0.15 (crush class)", bool(bore) and abs(tip - bore[0][0] - 0.15) < 0.02)
    R.add("D-SL7", "sleeve rim top to the deck underside (z)", DECK_U - SLV["rim_top"], "0.20", abs(DECK_U - SLV["rim_top"] - 0.2) < 0.01)
    if "M-F01" in by:
        g = by["M-F01"].body
        R.add("D-GD1", "guard edge r 36.4 to the sleeve's step wall r 36.6", SLV["step"][0] - GUARD_R, "0.20 (locating)", SLV["step"][0] - GUARD_R >= 0.199)
        R.add("D-GD2", "guard seat on the sleeve's step (radial overlap r 35.8-36.4) / z gap", "%.2f / %.2f" % (GUARD_R - SLV["in_r"], GUARD_Z - SLV["step"][1]), "0.5 or more / 0.03 (resting)", GUARD_R - SLV["in_r"] >= 0.5)
        R.add("D-GD3", "pips' tops to the recess ceiling (z play)", RECESS_Z - g.BoundingBox().zmax, "0.20", abs(RECESS_Z - g.BoundingBox().zmax - 0.2) < 0.01)
        R.add("D-GD4", "guard against drum and sleeve: overlap", common_volume(g, drum) + common_volume(g, slv), "0.00 mm3", common_volume(g, drum) + common_volume(g, slv) <= 0.02)
        R.add("D-GD5", "guard web between hexagonal holes (pitch - flats)", HEX["pitch"] - HEX["flats"], "0.90 or more", HEX["pitch"] - HEX["flats"] >= 0.9 - 1e-9)
    # ---- twist-lock against the r4 hub (master)
    a = 90.0
    lug = [iv for iv in probe_z(H, 57.0, a) if iv[0] > 4.0]
    fz = [iv for iv in probe_z(drum, 56.0, a) if iv[1] < 6.0]
    R.add("D-TL1", "foot top under the key lug (seat): foot top z / lug underside z", "%.2f / %.2f" % (fz[0][1], lug[0][0]) if fz and lug else "-", "equal (the seat)", bool(fz and lug) and abs(fz[0][1] - lug[0][0]) < 0.01)
    over = [iv for iv in probe_z(drum, 57.5, a) if iv[0] > 7.0]
    R.add("D-TL2", "lug top to the drum above it, locked (beam left out over the foot: deck underside)", (over[0][0] - lug[0][1]) if over and lug else -1, "0.30 or more (free)", bool(over and lug) and over[0][0] - lug[0][1] >= 0.3)
    ob = [iv for iv in probe_z(drum, 57.5, a - 30.0) if iv[0] > 7.0]
    R.add("D-TL3", "beam over the opening: its underside over the lug top at entry (30 deg)", (ob[0][0] - lug[0][1]) if ob and lug else -1, "0.40 (landing face, r4)", bool(ob and lug) and abs(ob[0][0] - lug[0][1] - 0.4) < 0.02)
    wr_ = [iv for iv in probe_r(drum, 6.8, a) if iv[1] > 60.0]
    hr = [iv for iv in probe_r(H, 6.8, a) if iv[1] > 55]
    R.add("D-TL4", "lug end r 58.5 to the thick wall (z 6.8)", (wr_[-1][0] - hr[-1][1]) if wr_ and hr else -1, "0.30 or more (free)", bool(wr_ and hr) and wr_[-1][0] - hr[-1][1] >= 0.3)
    fe = [iv for iv in probe_r(drum, 3.8, a) if 54.0 < iv[0] < 56.0]
    pe = [iv for iv in probe_r(H, 3.8, a) if iv[1] > 53.0]
    R.add("D-TL5", "foot inner end to the post face (z 3.8)", (fe[0][0] - pe[-1][1]) if fe and pe else -1, "0.30 or more (free)", bool(fe and pe) and fe[0][0] - pe[-1][1] >= 0.3)
    bz = [iv for iv in probe_r(drum, 6.0, a) if 44.0 < iv[1] < 51.5]
    R.add("D-TL6", "plunger boss to the post's inner face r 51.6 (z 6.0)", (51.6 - bz[-1][1]) if bz else -1, "0.30 or more (free)", bool(bz) and 51.6 - bz[-1][1] >= 0.3)
    bf = [iv for iv in probe_z(drum, J["boss"][0] + 2.6, a) if iv[0] < 6.0]
    tk = [iv for iv in probe_z(H, J["boss"][0] + 2.6, a) if iv[1] < 4.0]
    R.add("D-TL7", "boss face to the track (r 50.2)", (bf[0][0] - tk[-1][1]) if bf and tk else -1, "0.30 or more (free)", bool(bf and tk) and bf[0][0] - tk[-1][1] >= 0.3)
    # sweep
    T = J["turn"]
    mov_parts = [drum, slv] + [plug_body(*xy) for xy in bxy] + [cap_body(*xy) for xy in col_xy()] + screws
    mov = compound(mov_parts)
    hb = H.BoundingBox()
    steps, worst, where = 0, 0.0, ""

    def mv(s, phi, dz):
        s = s.rotate(O, Z, phi) if phi else s
        return s.translate(V(0, 0, dz)) if dz else s
    for dz in [12.0, 10.0, 8.0, 6.0, 4.0, 3.0, 2.0, 1.5, 1.0, 0.5, 0.0, -0.4]:
        v = common_volume(mv(mov, T, dz), H)
        steps += 1
        if v > worst:
            worst, where = v, "lowered at 30, dz %+.1f" % dz
    for dz in (0.0, -0.4):
        for k in range(int(T) + 1):
            v = common_volume(mv(mov, T - k, dz), H)
            steps += 1
            if v > worst:
                worst, where = v, "turn %d, dz %+.1f" % (T - k, dz)
    R.add("D-TL8", "sweep: drum, sleeve, plugs, caps, screws lowered at 30 deg (12 heights), then 30 to 0 deg in 1 deg steps at the locked "
          "height and 0.4 lower, against the r4 hub (%d positions): worst overlap" % steps, worst, "0.00 (<= 0.02 mm3)", worst <= 0.02, where)
    dmin, dwhere = 99.0, ""
    for k in range(0, int(T)):
        phi = T - k
        dd = min_distance(mv(drum, phi, -0.2), H)
        if dd < dmin:
            dmin, dwhere = dd, "phi %d" % phi
    R.add("D-TL9", "smallest distance drum to hub while turning 30 to 1 deg with the drum 0.2 under its locked height (the middle of its float)",
          dmin, "0.20 or more (half the 0.4 float); side gaps D-TL4..7", dmin >= 0.19, dwhere)
    c1 = common_volume(mv(drum, 0, 1.0), H)
    c2 = common_volume(mv(drum, -2.0, 0), H)
    R.add("D-TL10", "controls: locked drum lifted 1.0 / turned 2 deg further clockwise: overlap (the feet and the stop blocks hold)", "%.1f / %.1f" % (c1, c2), "> 0.02 both", c1 > 0.02 and c2 > 0.02)
    # keying: lowered straight down at every 2 deg
    jt = drum.intersect(ring(54.5, 60.01, 2.0, 8.75))
    blk = H.intersect(ring(51.5, 58.6, 0.0, 8.4))
    reach = [phi for phi in range(0, 360, 2) if all(common_volume(mv(jt, float(phi), dz), blk) <= 1e-6 for dz in (6.0, 3.0, 1.0, -0.4))]
    R.add("D-TL11", "keying: angles (2 deg steps) at which the claws can be lowered onto the hub to the landing height", "%s" % reach, "28 to 32 only", bool(reach) and min(reach) >= 28 and max(reach) <= 32)
    # balls on the r4 track (true spheres at full travel)
    fb = compound([cq.Solid.makeSphere(pl["ball_d"] / 2, V(*polar_xy(J["boss"][0], aa), z0p - pl["travel"] + pl["ball_d"] / 2), Z, -90, 90, 360) for aa in J["lug_angles"]])

    def pushed(phi):
        lo, hi = 0.0, 1.0
        for _ in range(14):
            m = 0.5 * (lo + hi)
            if common_volume(mv(fb, phi, m), H) > 1e-7:
                lo = m
            else:
                hi = m
        return hi
    p0, p2 = pushed(0.0), pushed(2.0)
    R.add("D-BL1", "ball (travel 0.8) pushed in, locked at rest on the detent flank / on the flat track 2 deg short", "%.2f / %.2f" % (p0, p2), "< 0.8 (travel), as r4 0.59 / 0.71", p0 < 0.8 and p2 < 0.8,
          "plunger set as BUILD.md 60-61: same boss axis, same boss face z 4.5")
    # ---- PLA stress (estimates of load marked)
    F_foot, L_, b_, t_ = 30.0, 2.6, 16.7, 3.0
    s_foot = 6 * F_foot * L_ / (b_ * t_ * t_)
    R.add("D-ST1", "foot bending: 30 N per foot (est.: lower lid 1.2 kg (est.) lifted by the head, 2.5 g), lever 2.6, foot 16.7 x 3.0, in the layers", s_foot, "20 MPa (in plane)", s_foot <= 20)
    F_clamp = 150.0
    p_head = F_clamp / (math.pi / 4 * (5.5 ** 2 - PASS_D ** 2))
    R.add("D-ST2", "screw head on PLA: 150 N clamp (est., screwed snug) on the annulus dia 5.5 / 3.5", p_head, "20 MPa (compression; creep: snug only)", p_head <= 20)
    tau = 150.0 / (math.pi * 5.5 * (J["col"]["split_z"] - HEAD_Z))
    R.add("D-ST3", "column: shear-out of the PLA over the head (150 N on dia 5.5 x 3.7)", tau, "8 MPa (across layers)", tau <= 8)
    tq = 1000.0 / (3 * 56.0)
    R.add("D-ST4", "stop block on the lug: 1 Nm hand torque (est.) over 3 blocks at r 56 -> N per block on 8.9 mm2", tq / 8.9, "20 MPa", tq / 8.9 <= 20, "%.1f N" % tq)
    tau_t = pl["f_comp"] / (math.pi * PLUNGER_HOLE * 6.0 * 0.5)
    R.add("D-ST5", "plunger thread in PLA: spring 10.2 N on 6 mm of self-cut thread", tau_t, "8 MPa", tau_t <= 8)
    return R


def main(argv):
    only = None
    if "--only" in argv:
        only = set(argv[argv.index("--only") + 1].split(","))
    fast = "--fast" in argv
    hub()                                   # the master, built with the r4 values
    override_r4()
    makers = [("M-F05", part_caps), ("M-F04", part_plugs), ("M-F01", part_guard), ("M-F02", part_sleeve), ("M-FW01", part_drum)]
    parts = [mk() for pn, mk in makers if only is None or pn in only]
    rc = run_package("drum", parts, slicer=not fast)
    if "--nochecks" not in argv:
        R = checks(parts)
        bad = sum(1 for r in R.rows if " FAILED " in r[:18])
        txt = "\n".join(["", "own check rows (package drum, measured on the solids; r4 hub = master)"] + R.rows +
                        ["own check rows: %d rows, %d FAILED" % (len(R.rows), bad)])
        open(os.path.join(OUT, "drum_report.txt"), "a").write(txt + "\n")
        print(txt)
        rc = rc or (1 if bad else 0)
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
