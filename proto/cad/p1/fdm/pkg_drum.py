"""Printed test version of P1, package "drum": M-FW01 lower drum, M-F02 pilot sleeve, M-F01 inlet guard, M-F04 plunger plugs,
M-F05 screw caps; M-S01 column sleeves are absorbed into the lower drum's columns (solid PLA, dia 3.5 screw passes).

    python3 fdm/pkg_drum.py --nochecks        (1) the parts, files, printcheck and slicer: about 10 min
    python3 fdm/pkg_drum.py --checksonly      (2) the own check rows, appended to fdm/out/drum_report.txt: about 5 min (ruling 38)
    python3 fdm/pkg_drum.py [--only M-F05,M-F01] [--fast] [--nochecks] [--keep]

--fast = slicer off (printcheck only); --only = these part numbers only; --nochecks = no check rows; --keep (with --only) = the
other parts' table rows and report lines of the last run are kept (then run --checksonly for the check rows).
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
HEX = dict(flats=3.0, pitch=3.9, r_max=35.3, pip_keep=2.4)   # [ruling 11, C-drum-6] holes cut off at r 35.3 (0.5 inside the sleeve's step r 35.8) and 0.9 round each pip
CAP = dict(rib_in=3.15, rib_top=11.7)                     # [C-drum-3]
R4_GUARD_OPEN = 2312.0                                    # mm2, r4 (dia 2.4 holes on 3.0 pitch)
BED_Z = P["drum_z0"]   # 0.3: the skirt's edge = the bed
BEAM_U = 9.9           # [C-drum-5, ruling 29] beam underside over each opening (r4 8.7): 1.6 over the lug tops; print 9.6, on the grid
BOSS_Z = 4.9           # [ruling 29] plunger boss face (r4 4.5): 1.2 over the track, so that the boss does not bound the lug's window; print 4.6


def override_r4():
    """r4 parameters changed in THIS process only (r4 files untouched)."""
    P["deck_z0_outer"] = DECK_U
    P["deck_recess"] = (P["deck_recess"][0], P["deck_recess"][1], RECESS_Z)
    P["guard_pips"] = (0, P["guard_pips"][1], P["guard_pips"][2])           # the pips move onto the printed guard (they would start in mid-air)
    J["catches"] = dict(J["catches"], angles=())                            # no catches: the printed sleeve is a crush-rib push fit
    J["boss_hole"] = (PLUNGER_HOLE, "through")
    J["pad"] = (J["boss"][1], PAD_Z)
    J["boss"] = (J["boss"][0], J["boss"][1], BOSS_Z, J["boss"][3])                                         # no flat pad (its edge would hang): a 45 deg gusset instead


# ================================================================================================ M-F05 screw caps
def cap_body(x=0.0, y=0.0):
    """[C-drum-3] Disc dia 6.6 x 0.8 in the dia 7.0 pocket (0.2 per side) with a 0.4 x 45 chamfer on its bed (seen) edge; three
    crush ribs 0.8 wide, r 3.15 to 3.65 (0.15 into the pocket bore r 3.50), that stand up to z 11.7 beside the screw head (head
    r 2.75: 0.40 clear in plan), so that the full rib bears from z 10.60 (where the pocket's mouth chamfer ends) to 11.40 (0.8 long);
    45 deg under the rib at the mouth, 30 deg lead-in at the top (the entering end). Lower face flush with the deck underside z 10.3."""
    z0, t, rc = DECK_U, 0.8, 3.3
    rt, ri, zt = J["col"]["pocket"][0] / 2 + CRUSH, CAP["rib_in"], CAP["rib_top"]
    w = cq.Wire.makePolygon([V(0, 0, z0), V(rc - 0.4, 0, z0), V(rc, 0, z0 + 0.4), V(rc, 0, z0 + t), V(0, 0, z0 + t)], close=True)
    disc = cq.Solid.revolve(w, [], 360.0, O, Z).translate(V(x, y, 0))
    lead = CRUSH / math.tan(radians(30.0))
    ribs = []
    for k in range(3):
        w = cq.Wire.makePolygon([V(ri, 0, z0), V(rt - 0.3, 0, z0), V(rt, 0, z0 + 0.3), V(rt, 0, zt - lead), V(rt - CRUSH, 0, zt), V(ri, 0, zt)], close=True)
        r_ = cq.Solid.extrudeLinear(w, [], V(0, 0.8, 0)).translate(V(0, -0.4, 0))
        ribs.append(r_.rotate(O, Z, 60.0 + 120.0 * k).translate(V(x, y, 0)))
    return disc.fuse(*ribs).clean()


def col_xy():
    c = J["col"]
    return [polar_xy(c["r"], a) for a in c["angles"]]


def part_caps():
    b = cap_body(*col_xy()[0])                       # [ruling 28] body: the cap of the 40 deg column in its place; asm: all four
    pb, ops = place(b, [])
    return FdmPart("M-F05", "screw-caps", 4, b, pb, ops, replaces=["M-F05"], asm=compound([cap_body(x, y) for x, y in col_xy()]),
                   differs="PLA disc 0.8 thick (r4 1.0 nylon) with three crush ribs 0.8 wide, 0.15 into the pocket bore: the FDM press class; "
                           "0.8 so that it stays 0.2 under the screw head with the deck underside at z 10.3.",
                   notes="Visible face printed on the bed. Print the 4 caps and the 3 plugs together on one plate beside the pilot sleeve (alone "
                         "a layer takes 1 s and does not cool). Press in by thumb after the column screws, ribs first; a knife tip in the pocket's "
                         "mouth chamfer takes it out.")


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
    bxy = [polar_xy(J["boss"][0], a) for a in J["lug_angles"]]
    b = plug_body(*bxy[0])                           # [ruling 28] body: the plug of the 90 deg boss in its place; asm: all three
    pb, ops = place(b, [("x", 180)])
    return FdmPart("M-F04", "plunger-plugs", 3, b, pb, ops, replaces=["M-F04"], asm=compound([plug_body(x, y) for x, y in bxy]),
                   differs="PLA; pin core dia 3.2 (r4 3.4, no pin under dia 3 and 0.2 per side in the dia 3.6 hole) with crush ribs to dia 3.9; "
                           "no silicone under the head (the ribs hold it).",
                   notes="Printed head down; print the 3 plugs together with the 4 caps on one plate beside the pilot sleeve (alone a layer "
                         "takes 2 s and does not cool). Pressed into the top of each plunger hole after the plungers are set; a pick under the head takes it out. "
                         "A plug that is loose may be left out (ruling 77).")


# ================================================================================================ M-F01 inlet guard
def guard_body():
    """[ruling 11, C-drum-6] Perforated disc dia 72.8 x 0.6 (three layers) on the pilot sleeve's step z 9.0; hexagonal holes 3.0
    across flats on a 3.9 pitch (webs 0.9), the pattern cut off at r 35.3 and 2.4 round each pip's axis (0.9 of solid round the
    pip); plain rim r 35.3 to 36.4; six pips dia 3.0 at r 34.8 standing on it up to 0.2 under the recess ceiling (r4: the pips hung
    from the drum's ceiling). Returns (solid, open area mm2 measured on the solid)."""
    z0, z1 = GUARD_Z, GUARD_Z + GUARD_T
    disc = cylinder(GUARD_R, z0, z1)
    fl, pt, rmax = HEX["flats"], HEX["pitch"], HEX["r_max"]
    rc = fl / 2 / cos(radians(30.0))
    holes, n = [], int(rmax / pt) + 3
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            x = pt * cos(radians(30.0)) * i
            y = pt * (j + 0.5 * (i % 2))
            if sqrt(x * x + y * y) - rc > rmax:
                continue
            holes.append(cq.Workplane("XY").workplane(offset=z0 - 0.1).center(x, y).polygon(6, 2 * rc).extrude(GUARD_T + 0.2).val())
    keep = cylinder(rmax, z0 - 0.2, z1 + 0.2).cut(compound([cylinder(HEX["pip_keep"], z0 - 0.3, z1 + 0.3, *polar_xy(PIP["r"], 60.0 * k)) for k in range(PIP["n"])]))
    g = disc.cut(compound(holes).intersect(keep))
    area = (disc.Volume() - g.Volume()) / GUARD_T
    pips = [cylinder(PIP["d"] / 2, z1 - 0.01, RECESS_Z - 0.2, *polar_xy(PIP["r"], 60.0 * k)) for k in range(PIP["n"])]
    g = g.fuse(*pips).clean()
    return g, len(holes), area


GUARD_OPEN = [0.0]


def part_guard():
    b, nh, area = guard_body()
    GUARD_OPEN[0] = area
    pb, ops = place(b, [])
    return FdmPart("M-F01", "inlet-guard", 1, b, pb, ops, replaces=["M-F01"],
                   differs="PLA disc 0.6 (r4 0.5 stainless) with hexagonal holes 3.0 across flats, webs 0.9, out to r 35.3 (open %.0f mm2, r4 2312): FDM webs; "
                           "dia 72.8 so that it sits on the sleeve's step without the silicone ring; the six pips stand on the guard (they would "
                           "start in mid-air under the drum's ceiling)." % area,
                   notes="Flat on the bed, pips up. Into the drum's recess (drum upside down) before the pilot sleeve; centre it by eye, the sleeve's "
                         "45 deg lead-in then pushes it into place.")


# ================================================================================================ M-F02 pilot sleeve
SLV = dict(bore_r=36.5, out_r=37.4, z0=1.9, chamfer=0.4, shoulder_z=4.6, in_r=35.8, step=(36.6, 9.0), top=9.49, rim_in=38.8,
           od=39.7, rim_top=10.1, cone_z=5.9, ribs=4, rib_z0=8.3)


def sleeve_body():
    """Pilot sleeve, printed: bore dia 73.0 (r 36.5) from z 1.9 to 4.6 on the hub's register dia 72.50 (0.25 per side), wall 0.9 (to
    r 37.4); 45 deg shoulder in to r 35.8; flange carried on a 45 deg cone out to r 39.7 at z 8.2; rim r 38.8-39.7 to z 10.1 round
    the drum's land (0.2); the guard's step r 35.8-36.6 at z 9.0 with a 45 deg lead-in from r 36.6 (z 9.0) to r 37.09 (z 9.49) that
    centres the guard [C-drum-4]; flange top on the land z 9.5 (the stop). Ribs: 30 deg lead-in over the crush only [C-drum-13]. Four crush ribs 0.8 wide
    on the outside r 39.7 -> 39.85 + ... into the drum's bore r 40.0: 0.15, 30 deg lead-in at the top."""
    s = SLV
    pts = [(s["bore_r"] + s["chamfer"], s["z0"]), (s["out_r"], s["z0"]), (s["out_r"], s["cone_z"]),
           (s["od"], s["cone_z"] + (s["od"] - s["out_r"])), (s["od"], s["rim_top"]), (s["rim_in"], s["rim_top"]), (s["rim_in"], s["top"]),
           (s["step"][0] + (s["top"] - s["step"][1]), s["top"]), (s["step"][0], s["step"][1]), (s["in_r"], s["step"][1]),   # [C-drum-4] 45 deg lead-in
           (s["in_r"], s["shoulder_z"] + (s["bore_r"] - s["in_r"])), (s["bore_r"], s["shoulder_z"]), (s["bore_r"], s["z0"] + s["chamfer"])]
    w = cq.Wire.makePolygon([V(r, 0, z) for r, z in pts], close=True)
    body = cq.Solid.revolve(w, [], 360.0, O, Z)
    zr0 = s["cone_z"] + (s["od"] - s["out_r"])
    rt = SLV_BORE_R + CRUSH
    lead = CRUSH / math.tan(radians(30.0))                           # [C-drum-13] 30 deg lead-in over the crush only (0.26 high)
    ribs = []
    ri = s["od"] - 0.1
    for k in range(s["ribs"]):
        wr = cq.Wire.makePolygon([V(ri, 0, s["cone_z"] + ri - s["out_r"]), V(rt, 0, s["cone_z"] + rt - s["out_r"]), V(rt, 0, s["rim_top"] - lead),
                                  V(SLV_BORE_R, 0, s["rim_top"]), V(ri, 0, s["rim_top"])], close=True)   # underside on the 45 deg cone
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
    for zn in puck_drum.zones():                                             # [C-drum-5] beam underside over each opening raised 0.2
        a0, a1 = zn["opening"][0], zn["shelf"][0] + 0.5                       # (z 8.7 -> 9.9: 1.6 over the lug tops; ruling 29)
        cuts.append(sector(J["beam"][0][0] - 0.15, J["wall_r"], J["beam"][1] - 0.2, BEAM_U, 0.5 * (a0 + a1), a1 - a0))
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


SECT = (15.0, 50.0, 75.0, 105.0, 135.0, 165.0, 195.0, 215.0, 255.0, 285.0, 320.0, 345.0)   # [C-drum-1] sector cuts of the web
# (5.5 deg or more from each column pocket's rings, 10 deg from each boss); sectors 20 to 40 deg
STAG = 1.5                      # deg: on alternate rings the cut lies 1.5 deg before / after the sector line (no straight slot)
TOOTH, NOTCH, NOTCH_D = 1.0, 1.5, 0.4   # [ruling 20] toothed fin tops: teeth 1.0 long, 1.5 apart (40 % touches), notches 0.4 deep
RING_R = [29.3, 30.5, 31.7, 34.1, 36.4, 37.3, 38.1, 39.4, 40.7, 43.0, 45.3, 47.6, 49.9, 52.3, 53.5, 54.7, 55.85, 57.0, 58.1, 59.1]
# 40.7 under the sleeve's bore wall; 37.3 and 38.1 under the land z 9.5 (pitch 0.8: the sleeve's stop face) [C-drum-9]; 53.5 next
# to the feet's inner ends; 54.7 under the foot's and stop block's inner ends, 57.0 under the shelf's and beam's inner ends,
# 29.3 at the foot of the bellmouth's 45 deg cone
UP_R = [55.9, 56.8, 57.65]      # [C-drum-2] fins standing on each foot (0.2 over it), under the deck
UP_PLATE = (55.5, 57.9)         # their foot plate, r; over the flat foot top (the foot's inner edge r 55.2, its fillet from r 58.2)
UP_A0 = 4.0                     # deg: the plate starts 4 deg into the foot (the foot's first 3 deg are the ramp from the shelf)
FOOT_TOP_P = round(J["foot_z"][1] - P["drum_z0"], 3)   # 5.0: the foot top in print position
TAB = (21.0, 1.2, 5.0)          # grip tab of each sector: from r 21.0 to the first ring, 1.2 thick, 5.0 tall
GAP_PAD = 4.5                   # deg about a local ring's centre: a gap cut where a part wall stands beside the ring (ruling 87)
RING_GAPS = []                  # (angle of the column/boss, ring r0, r1, gap from, to (deg about the ring's centre), ring top) of the last build


def polar_xy_inv(x, y):
    return math.hypot(x, y), math.degrees(math.atan2(y, x)) % 360.0


def drum_support(pb, only_upper=False):
    """Designed support web in print position [C-drum-1, C-drum-2, ruling 20]:
    LOWER web standing on the bed in 12 sectors (SECT), each a separate piece with its own grip tab (TAB) in the open centre:
    concentric fins 0.5 thick (RING_R) and radial ties (every 7.5 deg or closer, every 5 deg next to the feet), small rings under each
    boss and in each column pocket tied to their sector by a bar; the cut between two sectors is staggered ring by ring.
    UPPER pieces, one over each foot + lead shelf: fins UP_R standing on a foot strip that lies 0.2 or more over the foot / shelf
    (ruling 14), radial ties every 4 deg; their tops under the deck.
    Every fin top is (lowest face over its footprint widened by 0.28) - 0.2, down to the 0.2 grid, and toothed (TOOTH, NOTCH)."""
    import numpy as np
    import puck_drum
    mesh = _mesh(pb)
    gx, g = 0.28, LAYER
    fl = lambda z: round(math.floor((z - 0.2) / g + 1e-6) * g, 3)       # noqa: E731  fin top under a face at z
    ce = lambda z: round(math.ceil((z + 0.2) / g - 1e-6) * g, 3)        # noqa: E731  foot strip over a face at z

    def hits(samples):
        o = np.array([[x, y, 0.01] for x, y in samples])
        d = np.tile([0.0, 0.0, 1.0], (len(o), 1))
        loc, idx, _ = mesh.ray.intersects_location(o, d, multiple_hits=True)
        hs = [[] for _ in range(len(o))]
        for p, i in zip(loc, idx):
            hs[i].append(p[2])
        return [sorted(h) for h in hs]

    def first(samples):
        return np.array([h[0] if h else 99.0 for h in hits(samples)])

    def foot_box(rc, a, da, w):
        smp = []
        for rr in (rc - w - gx, rc, rc + w + gx):
            ex = math.degrees(gx / rr)
            for aa in (a - ex, a + da / 2, a + da + ex):
                smp.append(polar_xy(rr, aa))
        return smp

    def arc_runs(rc, a0, a1, topf):
        """Fin segments of about 0.8 mm along ring rc from a0 to a1 (deg); topf(list of segments) -> tops; returns runs (a, span, h)."""
        n = max(1, int(math.radians(a1 - a0) * rc / 0.8))
        da = (a1 - a0) / n
        segs = [(a0 + k * da, da) for k in range(n)]
        tops = topf(segs)
        runs, i = [], 0
        while i < n:
            j = i
            while j + 1 < n and abs(tops[j + 1] - tops[i]) < 1e-6:
                j += 1
            runs.append((segs[i][0], (j - i + 1) * da, tops[i]))
            i = j + 1
        return runs

    def arc_notches(rc, a, span, h, cx=0.0, cy=0.0):
        L, out, s0 = math.radians(span) * rc, [], TOOTH
        while s0 + NOTCH <= L - TOOTH * 0.5 + 1e-6 and h >= 1.0:
            out.append(sector(rc - 0.3, rc + 0.3, h - NOTCH_D, h + 0.2, a + math.degrees((s0 + NOTCH / 2) / rc), math.degrees(NOTCH / rc)).translate(V(cx, cy, 0)))
            s0 += TOOTH + NOTCH
        return out

    def line_notches(r0, r1, h, ang):
        out, s0 = [], r0 + TOOTH
        while s0 + NOTCH <= r1 - TOOTH * 0.5 and h >= 1.0:
            out.append(box(s0, s0 + NOTCH, -0.3, 0.3, h - NOTCH_D, h + 0.2).rotate(O, Z, ang))
            s0 += TOOTH + NOTCH
        return out

    def t_arc(rc, a, span, z0, h, cx=0.0, cy=0.0):
        el = sector(rc - 0.25, rc + 0.25, z0, h, a + span / 2, span).translate(V(cx, cy, 0))
        nt = arc_notches(rc, a, span, h, cx, cy)
        return el.cut(compound(nt)) if nt else el

    def t_bar(r0, r1, z0, h, ang):
        el = box(r0, r1, -0.25, 0.25, z0, h).rotate(O, Z, ang)
        nt = line_notches(r0, r1, h, ang)
        return el.cut(compound(nt)) if nt else el

    def lower_tops(rc):
        def f(segs):
            smp = []
            for a, da in segs:
                smp += foot_box(rc, a, da, 0.25)
            zz = first(smp).reshape(len(segs), 9).min(axis=1)
            return [fl(z) if z < 50 else -1.0 for z in zz]
        return f

    ns = len(SECT)
    zones = puck_drum.zones()
    zone_a = [(zn["shelf"][0], zn["foot"][1]) for zn in zones]
    fins = [[] for _ in range(ns)]
    notch = [[] for _ in range(ns)]

    def sector_of(ang):
        ang %= 360.0
        for k in range(ns):
            a0, a1 = SECT[k], SECT[(k + 1) % ns] + (360.0 if k == ns - 1 else 0.0)
            if a0 <= ang < a1 or a0 <= ang + 360.0 < a1:
                return k
        return 0
    # ---- lower rings
    for ri, rc in enumerate([] if only_upper else RING_R):
        st = STAG if ri % 2 else -STAG
        dl = math.degrees(0.3 / rc)
        for k in range(ns):
            a0 = SECT[k] + st + dl
            a1 = SECT[(k + 1) % ns] + st - dl + (360.0 if k == ns - 1 else 0.0)
            for a, span, h in arc_runs(rc, a0, a1, lower_tops(rc)):
                if h >= 0.4:
                    fins[k].append(t_arc(rc, a, span, 0.0, h))
    # ---- lower radial ties: every 15 deg or closer in each sector; every 5 deg next to the feet (r 49.9 to 55.0)
    ties = []
    for k in range(0 if only_upper else ns):
        a0, a1 = SECT[k], SECT[(k + 1) % ns] + (360.0 if k == ns - 1 else 0.0)
        m = int(math.ceil((a1 - a0) / 7.5))
        ties += [(k, a0 + (a1 - a0) * (i + 0.5) / m, RING_R[0], RING_R[-1] + 0.25) for i in range(m)]
        for z0, z1 in zone_a:
            for ang in np.arange(z0, z1 + 0.1, 5.0):
                for aa in (ang, ang + 360.0):
                    if a0 + 3.0 < aa < a1 - 3.0:
                        ties.append((k, aa, 49.9, 55.0))
    for k, ang, r0, r1 in ties:
        rs = np.arange(r0, r1 - 0.01, 1.2)
        smp = []
        for r_ in rs:
            for rr in (r_ - gx, r_ + 0.6, r_ + 1.2 + gx):
                for side in (-0.25 - gx, 0.0, 0.25 + gx):
                    x, y = polar_xy(rr, ang)
                    smp.append((x - side * sin(radians(ang)), y + side * cos(radians(ang))))
        zt = first(smp).reshape(len(rs), 9).min(axis=1)
        for r_, z in zip(rs, zt):
            h = fl(z) if z < 50 else -1.0
            if h >= 0.4:
                fins[k].append(t_bar(r_, min(r_ + 1.2, r1), 0.0, h, ang))
    # ---- tabs in the open centre
    for k in range(0 if only_upper else ns):
        a0, a1 = SECT[k], SECT[(k + 1) % ns] + (360.0 if k == ns - 1 else 0.0)
        ang = 0.5 * (a0 + a1)
        smp = [polar_xy(r_, ang + math.degrees(sd / r_)) for r_ in np.arange(TAB[0], RING_R[0] + 0.3, 0.5) for sd in (-0.9, 0.0, 0.9)]
        zt = first(smp).min()
        h = min(TAB[2], fl(zt) if zt < 50 else TAB[2])
        fins[k].append(box(TAB[0], RING_R[0], -TAB[1] / 2, TAB[1] / 2, 0.0, h).rotate(O, Z, ang))
    # ---- local rings under each boss and in each column pocket, tied by a bar (they join their sector)
    loc = [(polar_xy(J["boss"][0], a), a, [(2.25, 2.95)]) for a in J["lug_angles"]]       # boss face r 1.8-3.2: 0.25 over the ring
    loc += [(xy, a, [(1.9, 2.4), (2.7, 3.2), (4.1, 4.6)]) for xy, a in zip(col_xy(), J["col"]["angles"])]
    for (cx, cy), ang, rings in ([] if only_upper else loc):
        k = sector_of(ang)
        for (a_, b_) in rings:
            smp = []
            for rr in (a_ - gx, (a_ + b_) / 2, b_ + gx):
                for q in range(24):
                    smp.append((cx + rr * cos(radians(15.0 * q)), cy + rr * sin(radians(15.0 * q))))
            zm = first(smp).min()
            h = fl(zm) if zm < 50 else -1.0
            if h >= 0.4:
                rr_ = ring(a_, b_, 0.0, h).translate(V(cx, cy, 0))
                nt = arc_notches(0.5 * (a_ + b_), 0.0, 360.0, h, cx, cy)
                # [ruling 87, A-print-4] a part wall that stands beside the ring below its top (the 24 rays above miss small ones, e.g.
                # the stop block's corner at r 54.2, 221 deg beside the 225 deg column's outer ring: 0.15 in plan) gets a gap through
                # the ring's whole width: rays every 0.5 deg at 0.05 to 0.27 outside the ring; where one finds the part below the ring's
                # top + 0.15, the ring is cut from GAP_PAD deg before to GAP_PAD deg after (its ends then keep 0.30 or more in plan)
                ang_s = np.arange(0.0, 360.0, 0.5)
                rad_s = (b_ + 0.05, b_ + 0.15, b_ + 0.27)          # 0.27: the pocket wall r 3.5 stands 0.30 off the ring r 3.2 (allowed)
                smp = [(cx + rr * cos(radians(q)), cy + rr * sin(radians(q))) for q in ang_s for rr in rad_s]
                zw = first(smp).reshape(len(ang_s), len(rad_s)).min(axis=1)
                wall = [q for q, z in zip(ang_s, zw) if z < h + 0.15]
                if wall:
                    gaps = [[wall[0], wall[0]]]
                    for q in wall[1:]:
                        if q - gaps[-1][1] <= 1.0:
                            gaps[-1][1] = q
                        else:
                            gaps.append([q, q])
                    for g0, g1 in gaps:
                        span = g1 - g0 + 2 * GAP_PAD
                        gs_ = sector(a_ - 0.3, b_ + 0.3, -0.1, h + 0.3, 0.5 * (g0 + g1), span).translate(V(cx, cy, 0))
                        rr_ = rr_.cut(gs_).clean()           # the gap first, on its own (a cut with the overlapping notches left it out)
                        RING_GAPS.append((round(polar_xy_inv(cx, cy)[1], 1), a_, b_, round(g0 - GAP_PAD, 1), round(g1 + GAP_PAD, 1), round(h, 2)))
                        print("  ring r %.2f-%.2f at the %.0f deg column/boss: gap %.1f to %.1f deg (about its centre), a part wall beside it under its top %.2f"
                              % (a_, b_, polar_xy_inv(cx, cy)[1], g0 - GAP_PAD, g1 + GAP_PAD, h))
                fins[k].append(rr_.cut(compound(nt)) if nt else rr_)
                fins[k].append(box(-0.25, 0.25, -b_, b_, 0.0, min(h, 3.0)).rotate(O, Z, ang).translate(V(cx, cy, 0)))
    pieces = []
    for k in range(0 if only_upper else ns):
        sk = fins[k][0].fuse(*fins[k][1:]).clean()
        pieces += [("lower %d (%.0f-%.0f deg)" % (k + 1, SECT[k], SECT[(k + 1) % ns]), so) for so in sk.Solids()]
    # ---- upper pieces, one over each foot: a foot plate 0.4 thick lying 0.2 over the flat foot top (ruling 14), three toothed fins
    # and radial ties every 4 deg on it, tops under the deck. The lead shelves and the foot's first 3 deg (sloped tops) get none: the deck over a shelf spans
    # 2.9 from the lower web's fin r 55.85 to the wall over 5 to 11 deg (11 mm or less along the ring).
    for zi, zn in enumerate(zones):
        a0, a1 = zn["foot"][0] + UP_A0, zn["foot"][1] - math.degrees(0.35 / 55.0)
        r_in, r_out = UP_PLATE
        smp = [polar_xy(r_, a_) for r_ in np.arange(r_in - gx, r_out + gx + 0.01, 0.25) for a_ in np.arange(a0 - 0.3, a1 + 0.31, 0.5)]
        hs = hits(smp)
        bad = [h for h in hs if len(h) < 3 or abs(h[1] - FOOT_TOP_P) > 0.03]
        if bad:
            print("  upper piece %d: %d of %d rays do not find the flat foot top under the plate" % (zi + 1, len(bad), len(hs)))
        zb = round(FOOT_TOP_P + 0.2, 3)
        span = a1 - a0
        fu = [sector(r_in, r_out, zb, zb + 0.4, a0 + span / 2, span)]
        for rc in UP_R:
            n = max(1, int(math.radians(span) * rc / 0.8))
            da = span / n
            segs = [(a0 + q * da, da) for q in range(n)]
            sm = []
            for a, d_ in segs:
                sm += foot_box(rc, a, d_, 0.25)
            hh = hits(sm)
            tops = [fl(min(h[2] for h in hh[9 * q: 9 * q + 9])) for q in range(n)]
            q = 0
            while q < n:
                j = q
                while j + 1 < n and abs(tops[j + 1] - tops[q]) < 1e-6:
                    j += 1
                fu.append(t_arc(rc, segs[q][0], (j - q + 1) * da, zb, tops[q]))
                q = j + 1
        for ang in np.arange(a0 + 2.0, a1 - 1.0, 4.0):
            sm = [polar_xy(r_, ang + math.degrees(sd / r_)) for r_ in np.arange(r_in, r_out, 0.4) for sd in (-0.53, 0.0, 0.53)]
            fu.append(t_bar(r_in, r_out, zb, fl(min(h[2] for h in hits(sm))), ang))
        su = fu[0].fuse(*fu[1:]).clean()
        if not all(_mesh(so, 0.01).is_watertight for so in su.Solids()):
            su = su.fix()
            print("  upper piece %d: mesh not closed, healed: %s" % (zi + 1, all(_mesh(so, 0.01).is_watertight for so in su.Solids())))
        pieces += [("upper %d (%.0f-%.0f deg)" % (zi + 1, zn["foot"][0], zn["foot"][1]), so) for so in su.Solids()]
    return pieces


SUP_INFO = []      # (name, volume mm3, plan area of the drum's faces it carries (upper bound, mm2), bed / foot-strip area)


def part_drum():
    body, notes = drum_body()
    ops = [("t", 0.0, 0.0, -BED_Z)]                 # right way up; the skirt's edge z 0.3 on the bed (a revolved outside: centred already)
    pb = apply_ops(body, ops)
    pieces = drum_support(pb)
    SUP_INFO.clear()
    for nm, so in pieces:
        bb = so.BoundingBox()
        if nm.startswith("lower"):
            k = int(nm.split()[1]) - 1
            span = (SECT[(k + 1) % len(SECT)] - SECT[k]) % 360.0
            carried = math.pi * (59.0 ** 2 - 29.0 ** 2) * (span + 2 * STAG) / 360.0
        else:
            zn = [zn_["foot"] for zn_ in __import__("puck_drum").zones()][int(nm.split()[1]) - 1]
            carried = math.pi * (59.0 ** 2 - 55.2 ** 2) * (zn[1] - zn[0]) / 360.0
        SUP_INFO.append((nm, so.Volume(), carried, bb.zmin, bb.zmax))
        print("  support %-24s %7.0f mm3  carries <= %4.0f mm2  z %.2f to %.2f" % (nm, so.Volume(), carried, bb.zmin, bb.zmax))
    sols = [so for _, so in pieces]
    nl = sum(1 for nm, _ in pieces if nm.startswith("lower"))
    return FdmPart("M-FW01", "lower-drum", 1, body, pb, ops, supports=sols, replaces=["M-FW01", "M-S01"],
                   differs="PLA, right way up. Sleeves M-S01 absorbed: solid columns with dia 3.5 screw passes, the screw head bears on PLA at "
                           "z 13.3. Ring beam left out over the lead shelves and feet (it would hang over the seat) and raised 0.2 over the openings "
                           "(z 9.9: 1.6 over the lug tops, room for growth and the sag of two supported faces; boss faces z 4.9); catches replaced by a bore "
                           "r 40.0 for the printed sleeve; plunger holes dia 3.6; deck underside z 10.3, pads z 9.3, recess ceiling z 10.9 "
                           "(print grid); no pips (they are on the guard); stop blocks carried down to the feet's underside (r4 touched the foot along a "
                           "line only); bellmouth foot and seam lip underside at 45 deg.",
                   remove="Lift the drum off the bed with the web inside and turn it over. The web is %d separate pieces: pull each of the %d sectors "
                          "out of the skirt by its tab in the open centre (flat pliers, pull straight out; the pocket and boss rings come with their "
                          "sector). Then, in each of the three lug channels, grip the inner fin of the small piece that lies on the foot with flat "
                          "pliers and slide it inward out of the channel. Scrape any whisker off the pocket roofs." % (len(sols), nl),
                   settings=dict(brim=5),
                   fasteners=[("92855A309 (BUILD 5b)", 4, "column screws, M3 x 8 low head, from below into the drum top's inserts: turn each in until the "
                               "head sits and the screw stops turning easily, then stop (no extra part-turn; ruling 74)"),
                              ("85015A46 (BUILD 5i)", 3, "ball plungers, cut their thread in the dia 3.6 boss holes; set as BUILD.md 60-62 but turned in "
                               "only until the knock is gone, then stop (no turning on until it turns hard, no extra part-turn; ruling 74)")],
                   notes="Supports OFF in the slicer: the web is in the file (%d pieces). Brim 5 mm on the outside (the skirt stands on a ring "
                         "1.0 wide); after printing take the brim off the seen edge with a blade. Column screws: until the head sits and the screw "
                         "stops turning easily, then stop; next day, if one has gone slack, until its head sits again, then stop (ruling 74). "
                         "Lift the finished lid by the head gently: the drum's wall above each of its three feet carries the lower lid, as the "
                         "hub's lugs do (ruling 77)." % len(sols))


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
        dch = min_distance(caps[0], screws[0])
        R.add("D-CAP1", "cap to the screw head: least distance (disc top 0.2 under the head, ribs beside it)", dch, "0.20 or more", dch >= 0.199,
              "disc top z %.2f, head underside z %.2f" % (DECK_U + 0.8, sb.zmin))
        R.add("D-CAP2", "cap lower face to the deck underside (flush)", cb.zmin - DECK_U, "0.00", abs(cb.zmin - DECK_U) < 0.01)
        core = cylinder(3.3, DECK_U + 0.4, DECK_U + 0.8, *xy0)
        R.add("D-CAP3", "cap core dia 6.6 (above its 0.4 bed chamfer) to the pocket bore: gap per side", min_distance(core, drum), "0.20 (locating)", abs(min_distance(core, drum) - 0.2) < 0.02)
        zs = [DECK_U + 0.05 * q for q in range(1, 29)]
        crush = []
        for zq in zs:                                                                 # rib tip and pocket radius at the SAME z [C-drum-12]
            ti = probe_r_line(caps[0], xy0[0], xy0[1], zq, 60.0)
            pk_ = [iv for iv in probe_r_line(drum, xy0[0], xy0[1], zq, 60.0) if iv[0] > 2.0]
            if ti and pk_:
                crush.append((zq, ti[-1][1] - pk_[0][0]))
        full = [zq for zq, c_ in crush if c_ >= 0.14]
        cmax = max(c_ for _, c_ in crush) if crush else -1
        R.add("D-CAP4", "cap crush rib tip into the pocket bore at the same z: largest / z range where it is 0.14 or more",
              "%.3f / %.2f-%.2f" % (cmax, min(full), max(full)) if full else "%.3f / none" % cmax, "0.15 (crush class) over 0.6 or more",
              bool(full) and abs(cmax - 0.15) < 0.02 and max(full) - min(full) >= 0.6)
        cov = sum(common_volume(k, drum) for k in caps)
        cov_core = sum(common_volume(k.intersect(cylinder(3.31, 0.0, 30.0, *xy)), drum) for k, xy in zip(caps, col_xy()))
        R.add("D-CAP5", "caps against the drum: overlap all / outside the ribs (core r 3.31)", "%.3f / %.4f" % (cov, cov_core), "> 0 / 0.00 mm3", cov > 0.01 and cov_core <= 0.001)
    # ---- plungers, bosses, plugs, balls on the r4 track
    pl = J["plunger"]
    z0p = P["hub_top_z"] + J["stop_play"]
    bxy = [polar_xy(J["boss"][0], a) for a in J["lug_angles"]]
    bh = probe_r_line(drum, bxy[0][0], bxy[0][1], 10.0, 0.0)
    hole_r = bh[0][0] if bh else -1
    R.add("D-PL1", "plunger hole dia (M4 self-cut, rule 3.6)", 2 * hole_r, "3.60", abs(2 * hole_r - 3.6) < 0.03)
    wall = (bh[0][1] - bh[0][0]) if bh else -1
    bw = (probe_r_line(drum, bxy[0][0], bxy[0][1], 6.0, 90.0) or [(0, 0)])[0][1] - hole_r
    R.add("D-PL2", "boss wall round the hole at z 6.0 (three lines 1.35)", bw, "1.35 or more", bw >= 1.35)
    R.add("D-PL3", "plunger thread engaged in the boss (boss face z %.1f to the plunger's top z %.2f)" % (J["boss"][2], z0p + pl["length"]), z0p + pl["length"] - J["boss"][2], "6.0 or more", z0p + pl["length"] - J["boss"][2] >= 6.0)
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
    cz = []
    for q in range(0, 45):
        zq = 7.9 + 0.05 * q
        t_ = [iv for iv in probe_r(slv, zq, 45.0) if iv[1] > 39.0]
        b_ = [iv for iv in probe_r(drum, zq, 45.0) if 39.0 < iv[0] < 41.0]
        if t_ and b_ and t_[-1][1] - b_[0][0] >= 0.10:
            cz.append(zq)
    R.add("D-SL8", "sleeve crush ribs: z range in which the rib is 0.10 or more into the drum's bore [C-drum-13]", "%.2f-%.2f" % (min(cz), max(cz)) if cz else "none",
          "1.0 or more long", bool(cz) and max(cz) - min(cz) >= 1.0)
    sec_p = drum.intersect(ring(38.7, 56.5, 10.79, 10.81)).Volume() / 0.02
    r4p = os.path.join(OUT, "check_drum", "r4_drum.brep")
    sec_r4 = cq.Shape.importBrep(r4p).intersect(ring(38.7, 56.5, 10.79, 10.81)).Volume() / 0.02 if os.path.exists(r4p) else -1
    full_a = math.pi * (56.5 ** 2 - 38.7 ** 2)
    R.add("D-AIR2", "deck at z 10.8, r 38.7-56.5: plan area NOT solid, printed / r4 (the 4 blind screw pockets and 3 plugged plunger holes: about 185)",
          "%.0f / %.0f mm2" % (full_a - sec_p, full_a - sec_r4 if sec_r4 > 0 else -1), "no air path through the deck (as r4)",
          full_a - sec_p <= 200 and (sec_r4 < 0 or abs((full_a - sec_p) - (full_a - sec_r4)) < 60))
    if "M-F01" in by:
        g = by["M-F01"].body
        li = [iv for iv in probe_r(slv, GUARD_Z + 0.01, 0.0) if iv[0] > 36.0]
        R.add("D-GD1", "guard edge r 36.4 to the sleeve's lead-in at the guard's lower face (measured)", (li[0][0] - GUARD_R) if li else -1, "0.20 (locating)", bool(li) and li[0][0] - GUARD_R >= 0.199)
        gz = g.BoundingBox().zmin - SLV["step"][1]
        R.add("D-GD2", "guard seat on the sleeve's step: radial overlap r 35.8-36.4 / z gap (measured)", "%.2f / %.3f" % (GUARD_R - SLV["in_r"], gz), "0.5 or more / 0.00 to 0.05 (resting)",
              GUARD_R - SLV["in_r"] >= 0.5 and -0.001 <= gz <= 0.05)
        lt = [iv for iv in probe_r(slv, SLV["top"] - 0.01, 0.0) if iv[0] > 36.0]
        R.add("D-GD6", "guard 0.6 off centre (recess wall r 37.0): its edge r 37.0 lands on the 45 deg lead-in, which ends at r (flat top beyond) [C-drum-4]",
              lt[0][0] if lt else -1, "more than 37.0", bool(lt) and lt[0][0] > 37.0)
        R.add("D-GD3", "pips' tops to the recess ceiling (z play)", RECESS_Z - g.BoundingBox().zmax, "0.20", abs(RECESS_Z - g.BoundingBox().zmax - 0.2) < 0.01)
        R.add("D-GD4", "guard against drum and sleeve: overlap", common_volume(g, drum) + common_volume(g, slv), "0.00 mm3", common_volume(g, drum) + common_volume(g, slv) <= 0.02)
        R.add("D-GD5", "guard web between hexagonal holes (pitch - flats)", HEX["pitch"] - HEX["flats"], "0.90 or more", HEX["pitch"] - HEX["flats"] >= 0.9 - 1e-9)
        R.add("D-AIR1", "air path [ruling 11]: guard open area (measured on the solid) / r4 2312 mm2", "%.0f mm2 = %.1f %%" % (GUARD_OPEN[0], 100.0 * GUARD_OPEN[0] / R4_GUARD_OPEN),
              "95 % or more", GUARD_OPEN[0] >= 0.95 * R4_GUARD_OPEN)
    # ---- twist-lock against the r4 hub (master)
    a = 90.0
    lug = [iv for iv in probe_z(H, 57.0, a) if iv[0] > 4.0]
    fz = [iv for iv in probe_z(drum, 56.0, a) if iv[1] < 6.0]
    R.add("D-TL1", "foot top under the key lug (seat): foot top z / lug underside z", "%.2f / %.2f" % (fz[0][1], lug[0][0]) if fz and lug else "-", "equal (the seat)", bool(fz and lug) and abs(fz[0][1] - lug[0][0]) < 0.01)
    over = [iv for iv in probe_z(drum, 57.5, a) if iv[0] > 7.0]
    R.add("D-TL2", "lug top to the drum above it, locked (beam left out over the foot: deck underside)", (over[0][0] - lug[0][1]) if over and lug else -1, "0.30 or more (free)", bool(over and lug) and over[0][0] - lug[0][1] >= 0.3)
    ob = [iv for iv in probe_z(drum, 57.5, a - 30.0) if iv[0] > 7.0]
    R.add("D-TL3", "beam over the opening: its underside over the lug top at entry (30 deg) [C-drum-5]", (ob[0][0] - lug[0][1]) if ob and lug else -1, "1.60 (r4 0.40; ruling 29)", bool(ob and lug) and abs(ob[0][0] - lug[0][1] - 1.6) < 0.02)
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
    # [ruling 29] the lug's window in FDM: drum faces grown 0.15 (union of the drum moved +-0.15 in z), lug 0.15 thicker (+-0.075),
    # 0.3 of sag on the beam's underside over the opening and on the lug's underside; turned 30 -> 0 deg in 1 deg steps
    Dk = drum.intersect(sector(43.0, 62.0, 0.0, 11.0, 75.0, 90.0))
    Gd = Dk.translate(V(0, 0, 0.15)).fuse(Dk.translate(V(0, 0, -0.15)), sector(J["beam"][0][0] - 0.15, J["wall_r"], BEAM_U - 0.45, BEAM_U, 60.0, 27.0)).clean()
    Hk = H.intersect(sector(40.0, 60.0, -2.0, 9.5, 90.0, 40.0))
    lg = H.intersect(sector(54.0, 58.7, J["lug_z"][0] - 0.05, J["lug_z"][1] + 0.05, 90.0, 24.0))
    Hg = Hk.fuse(lg.translate(V(0, 0, 0.075)), lg.translate(V(0, 0, -0.075)),
                 lg.intersect(sector(54.0, 58.7, J["lug_z"][0] - 0.05, J["lug_z"][0] + 0.3, 90.0, 24.0)).translate(V(0, 0, -0.375))).clean()
    band = {}
    for dz in (-0.5, -0.6, -0.7, -0.8, -0.9, -1.0):
        band[dz] = [phi for phi in range(0, int(T) + 1) if common_volume(mv(Gd, float(phi), dz), Hg) > 0.005]
    free = [dz for dz, b_ in band.items() if not b_]
    R.add("D-TL12", "window with drum grown 0.15, lug 0.15 thicker, 0.3 sag on beam and lug undersides: heights (dz under locked, 0.1 steps) free over 30 -> 0 deg",
          "%s" % free, "a band of 0.3 or more (ruling 29)", bool(free) and max(free) - min(free) >= 0.29,
          "; ".join("dz %+.1f: %d angles hit" % (dz, len(b_)) for dz, b_ in band.items() if b_))
    # the printed hub (hubnut package, its post thickened to r 51.1 by ruling 32), if its file is there: the same turn, nominal sizes
    hp = os.path.join(OUT, "brep", "M-H01_hub.brep")
    if os.path.exists(hp):
        HP = cq.Shape.importBrep(hp).intersect(ring(40.0, 62.0, -5.0, 12.0))
        wp = max(common_volume(mv(drum, float(phi), dz), HP) for dz in (0.0, -0.4) for phi in range(0, int(T) + 1, 2))
        dp = min(min_distance(mv(drum, float(phi), -0.2), HP) for phi in range(2, int(T) + 1, 4))
        R.add("D-TL13", "printed hub M-H01 (ruling 32 post r 51.1): turn 30 -> 0 deg (2 deg steps) at dz 0 and -0.4: worst overlap / least distance at dz -0.2",
              "%.3f / %.3f" % (wp, dp), "0.00 mm3 / 0.20 or more", wp <= 0.02 and dp >= 0.19)
    else:
        R.add("D-TL13", "printed hub M-H01: file fdm/out/brep/M-H01_hub.brep not found", "-", "not run", True, "NOT RUN")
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
          "plunger set on the hub as BUILD.md 60-61 (ball height from the hub, not from the boss face, now z %.1f); travel left %.2f / %.2f" % (J["boss"][2], 0.8 - p0, 0.8 - p2))
    # ---- PLA stress (estimates of load marked)
    F_foot, L_, b_, t_ = 30.0, 2.6, 16.7, 3.0
    s_foot = 6 * F_foot * L_ / (b_ * t_ * t_)
    R.add("D-ST1", "foot bending: 30 N per foot (est.: lower lid 1.2 kg (est.) lifted by the head, 2.5 g), lever 2.6, foot 16.7 x 3.0, in the layers", s_foot, "20 MPa (in plane)", s_foot <= 20)
    F_clamp = 150.0
    p_head = F_clamp / (math.pi / 4 * (5.5 ** 2 - PASS_D ** 2))
    R.add("D-ST2", "screw head on PLA: 150 N clamp (est., turned until the head sits, then stop) on the annulus dia 5.5 / 3.5", p_head, "20 MPa (compression; creep: snug only)", p_head <= 20)
    tau = 150.0 / (math.pi * 5.5 * (J["col"]["split_z"] - HEAD_Z))
    R.add("D-ST3", "column: shear-out of the PLA over the head (150 N on dia 5.5 x 3.7)", tau, "8 MPa (across layers)", tau <= 8)
    tq = 1000.0 / (3 * 56.0)
    R.add("D-ST4", "stop block on the lug: 1 Nm hand torque (est.) over 3 blocks at r 56 -> N per block on 8.9 mm2", tq / 8.9, "20 MPa", tq / 8.9 <= 20, "%.1f N" % tq)
    s_wall = F_foot / (16.9 * 2.5) + 6 * F_foot * 3.5 / (16.9 * 2.5 ** 2)
    R.add("D-ST6", "thick wall above the foot, ACROSS the layers: 30 N (est.) at 3.5 lever on 16.9 x 2.5 (wall alone; the stop block adds section) [C-drum-11]",
          s_wall, "8 MPa (across layers)", s_wall <= 8)
    tau_t = pl["f_comp"] / (math.pi * PLUNGER_HOLE * 6.0 * 0.5)
    R.add("D-ST5", "plunger thread in PLA: spring 10.2 N on 6 mm of self-cut thread", tau_t, "8 MPa", tau_t <= 8)
    return R


def keep_others(old_rows, old_lines, only, order):
    """--keep with --only (as the cart and top packages): run_package rewrites fdm/out/drum_parts.json and drum_report.txt with the
    parts run now; the other parts' table rows and printcheck / slicer lines are put back from the last run (their STL, BREP and
    PNG files are not touched), in the package's order. The old check rows are NOT kept: run --checksonly after this."""
    import json
    jf = os.path.join(OUT, "drum_parts.json")
    new = {r_["pn"]: r_ for r_ in json.load(open(jf))}
    old = {r_["pn"]: r_ for r_ in old_rows}
    rows = [new[pn] if pn in only else old[pn] for pn in order if pn in new or pn in old]
    json.dump(rows, open(jf, "w"), indent=1)
    rep = os.path.join(OUT, "drum_report.txt")
    blocks = {}
    for src, fresh in ((old_lines, False), (open(rep).read().split("\n"), True)):
        cur = None
        for ln in src:
            pn = ln.split("_")[0] if ln.startswith("M-") else None
            if pn in order:
                cur = pn if (fresh or pn not in only) else None
                if cur:
                    blocks[cur] = [ln]
            elif cur and ln.startswith("    "):
                blocks[cur].append(ln)
            else:
                cur = None
    out = []
    for pn in order:
        out += blocks.get(pn, [])
    bad = sum(1 for r_ in rows if not r_["ok"])
    out.append("package drum: %d parts, %d FAILED (%s run now; the others' lines and table rows kept from the last run)"
               % (len(rows), bad, ",".join(sorted(only))))
    open(rep, "w").write("\n".join(out) + "\n")
    print("\n".join(out))
    return 1 if bad else 0


def main(argv):
    only = None
    if "--only" in argv:
        only = set(argv[argv.index("--only") + 1].split(","))
    fast = "--fast" in argv
    hub()                                   # the master, built with the r4 values
    override_r4()
    makers = [("M-F05", part_caps), ("M-F04", part_plugs), ("M-F01", part_guard), ("M-F02", part_sleeve), ("M-FW01", part_drum)]
    if "--checksonly" in argv:                       # [ruling 38] the check rows as a second command, on freshly built bodies (no files written)
        parts = [mk() for pn, mk in makers[:-1]]
        db, _ = drum_body()
        parts.append(FdmPart("M-FW01", "lower-drum", 1, db, apply_ops(db, [("t", 0.0, 0.0, -BED_Z)]), [("t", 0.0, 0.0, -BED_Z)]))
        rc = 0
    else:
        parts = [mk() for pn, mk in makers if only is None or pn in only]
        keep = "--keep" in argv and only is not None
        if keep:                                     # the other parts' table rows and report lines of the last run are put back
            import json
            old_rows = json.load(open(os.path.join(OUT, "drum_parts.json")))
            old_lines = open(os.path.join(OUT, "drum_report.txt")).read().split("\n")
        rc = run_package("drum", parts, slicer=not fast)
        if keep:
            rc = keep_others(old_rows, old_lines, only, [pn for pn, _ in makers])
    for p in parts:                                  # the drum's web seen from below (it hides inside the skirt)
        if p.pn == "M-FW01" and p.supports and "--nopics" not in argv:
            import renders_simple as RS
            try:
                its = [(p.print_body, (0.62, 0.64, 0.66, 1.0))] + [(s_, (0.95, 0.55, 0.10, 1.0)) for s_ in p.supports]
                RS.draw(its, os.path.join(OUT, "png", p.key + "_below.png"), -40, -55, "%s from below: 12 web sectors with tabs, a piece on each foot (orange)" % p.pn, tol=0.03, ang=0.1)
            except Exception as e:  # noqa
                print("  picture from below failed:", e)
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
