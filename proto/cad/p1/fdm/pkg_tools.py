"""Printed test version, package "tools": M-X06a hub spanner, M-X06b nut key, M-X10 practice block, M-X20 fit test (new), PLA.

    python3 fdm/pkg_tools.py                        all parts, slicer on, check rows appended to fdm/out/tools_report.txt
    python3 fdm/pkg_tools.py --only M-X10 --fast    one part (M-X06a, M-X06b, M-X10, M-X20 = its three pieces), slicer off
    --nochecks                                      skip the check rows

The r4 tools (lid_tools.spanner, nut_key; puck_drum.practice_block) are steel sheet and MJF nylon; here every tool is redrawn
for PLA on the founder's FDM printer and shaped to the PRINTED hub and nut (fdm/out/brep/M-H01_hub.brep, M-H02_clamp-nut.brep).
The spanner and the key are modelled in the lid frame where they sit when used (spanner on the hub above the dome, key on the
nut's posts below it). The practice block and the fit test are in their own frames (z 0 = bed).
M-X20 is printed as three pieces (bolt, ring, plate): run_package takes one solid per file, so they are three files
(M-X20a, M-X20b, M-X20c) that the founder puts on one plate in the slicer.
"""
import os
import sys
import time
from math import cos, pi, radians, sin, sqrt, tan

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.dirname(HERE)
if P1 not in sys.path:
    sys.path.insert(0, P1)

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from fdm.tools import RULES, FdmPart, OUT, place, run_package  # noqa: E402
from lib import box, common_volume, compound, cut_all, cylinder, fuse_all, min_distance, polar_xy, ring, rot, sector  # noqa: E402
from params import P  # noqa: E402

TH = RULES["thread"]
CH = RULES["foot_chamfer"]                               # 0.4 x 45 on the bed-face edge of every fit, bore and thread start


# ================================================================================================ small helpers
def _rev(pts):
    """Solid of revolution of a closed (r, z) polygon about the z axis."""
    w = cq.Workplane("XZ").polyline(pts).close().wires().val()
    return cq.Solid.revolve(cq.Face.makeFromWires(w), 360.0, V(0, 0, 0), V(0, 0, 1))


def hole(x, y, d, z0, z1, bed=0.0, top=0.0):
    """Cutter for an upright round hole dia d from z0 to z1 with a 45 deg chamfer 'bed' at z0 and 'top' at z1 (0 = none).
    The cutter runs 1.0 past each end."""
    r = d / 2.0
    pts = [(0.0, z0 - 1.0), (r + bed + 1.0, z0 - 1.0), (r + bed + 1.0, z0 - 0.0001)] if bed else [(0.0, z0 - 1.0), (r, z0 - 1.0)]
    if bed:
        pts = [(0.0, z0 - 1.0), (r + bed + 1.0, z0 - 1.0), (r + bed, z0), (r, z0 + bed)]
    if top:
        pts += [(r, z1 - top), (r + top, z1), (r + top + 1.0, z1 + 1.0), (0.0, z1 + 1.0)]
    else:
        pts += [(r, z1 + 1.0), (0.0, z1 + 1.0)]
    return _rev(pts).translate(V(x, y, 0))


def blind(x, y, d, depth, z_top, lead=0.0):
    """Cutter for a blind hole dia d, 'depth' down from the face z_top, flat bottom, 45 deg lead-in 'lead' at the face."""
    r = d / 2.0
    zb = z_top - depth
    pts = [(0.0, zb), (r, zb)]
    if lead:
        pts += [(r, z_top - lead), (r + lead + 1.0, z_top + 1.0)]
    else:
        pts += [(r, z_top + 1.0)]
    pts += [(0.0, z_top + 1.0)]
    return _rev(pts).translate(V(x, y, 0))


def rounded_box(x0, x1, y0, y1, z0, z1, R):
    b = box(x0, x1, y0, y1, z0, z1)
    return cq.Workplane("XY").add(b).edges("|Z").fillet(R).val() if R else b


def _row(rows, id_, what, value, limit, ok):
    rows.append("%-8s %-100s %12s  %-28s %s" % (id_, what, value if isinstance(value, str) else "%.3f" % value, limit, "ok" if ok else "FAILED"))
    return ok


def _brep(name):
    f = os.path.join(OUT, "brep", name + ".brep")
    return cq.Shape.importBrep(f) if os.path.exists(f) else None


def probe_radius(shape, x, y, z):
    """Radius of a round hole measured on the solid: distance from a short axis segment at height z to the solid."""
    e = cq.Edge.makeLine(V(x, y, z - 0.05), V(x, y, z + 0.05))
    return min_distance(e, shape)


def probe_floor(shape, x, y, z_top):
    """Highest material under the hole axis below z_top (None if the hole goes through)."""
    c = cylinder(0.2, -50.0, z_top - 0.01, x, y)
    s = shape.intersect(c)
    return None if s.Volume() < 1e-6 else s.BoundingBox().zmax


def span(shape, x, y, z, axis, L=20.0):
    """Free width of the gap round the point (x, y, z) along x or y, measured on the solid (a thin probe bar)."""
    e = 0.05
    if axis == "x":
        s = shape.intersect(box(x - L, x + L, y - e, y + e, z - e, z + e))
        lo = max([b.BoundingBox().xmax for b in s.Solids() if b.BoundingBox().xmax <= x + 1e-6] or [x - L])
        hi = min([b.BoundingBox().xmin for b in s.Solids() if b.BoundingBox().xmin >= x - 1e-6] or [x + L])
    else:
        s = shape.intersect(box(x - e, x + e, y - L, y + L, z - e, z + e))
        lo = max([b.BoundingBox().ymax for b in s.Solids() if b.BoundingBox().ymax <= y + 1e-6] or [y - L])
        hi = min([b.BoundingBox().ymin for b in s.Solids() if b.BoundingBox().ymin >= y - 1e-6] or [y + L])
    return hi - lo


def wall_round(shape, x, y, r, z0, z1, R_out=60.0):
    """Thinnest wall round a hole of radius r (axis x, y, from z0 to z1): distance from the hole's surface to the outside air
    in plan, measured on the solid: the air = a big box minus the shape, minus the hole itself."""
    air = box(x - R_out, x + R_out, y - R_out, y + R_out, z0, z1).cut(shape).cut(cylinder(r + 0.05, z0 - 1.0, z1 + 1.0, x, y))
    return min_distance(cq.Edge.makeLine(V(x, y, z0), V(x, y, z1)), air) - r


# ================================================================================================ M-X10 practice block
BLK = dict(size=(62.0, 20.0, 10.0), x0=-20.0, R=1.5,
           ins_m3=[(-14.0, 4.5), (-5.0, 4.5)], ins_m2=[(4.0, 4.5), (12.5, 4.5)],
           self_m3=(-12.0, -4.5), self_m2=(-2.0, -4.5), plunger=(9.0, -4.5),
           rim=[(24.0, 0.0), (34.0, 0.0)])                                     # two rim boss copies (ruling 44)
# [C-tools-5] a copy of one rim boss (pkg_rim: M-D05 top ring boss, M-D02 seat ring countersink), measured on pkg_rim's numbers:
# the block's top face stands for the seat ring's countersink mouth (z -71.0 in the lid); r4 90 deg countersink dia 6.8 down to the
# dia 3.5 pass; boss end 2.60 under the mouth (-68.40); dia 2.8 hole (ruling 7) with 0.4 x 45 lead-in, 6.60 deep from the boss end
# (floor -61.80: 1.02 under the screw tip, ruling 22); wall 1.15 round it (the rim's 5.1 boss round a 2.8 hole) over the engaged
# length: a moat 1.6 wide open to the bed round a dia 5.1 tube, its roof a 45 deg cone (no ring-shaped bridge).
RIMB = dict(csk_d=6.8, pass_d=3.5, boss_dz=2.60, d=2.8, lead=0.4, depth=6.60, tube_d=5.1, moat_w=1.6)


def rim_boss_cutters(x, y, z_top):
    R_ = RIMB
    zb = z_top - R_["boss_dz"]                                                   # boss end (lid -68.40)
    zf = zb - R_["depth"]                                                        # hole floor (lid -61.80)
    rp, rh, rc = R_["pass_d"] / 2, R_["d"] / 2, R_["csk_d"] / 2
    top = _rev([(0.0, zf), (rh, zf), (rh, zb - R_["lead"]), (rh + R_["lead"], zb), (rp, zb), (rp, z_top - (rc - rp)), (rc, z_top),
                (rc + 1.0, z_top + 1.0), (0.0, z_top + 1.0)])
    rt, rm = R_["tube_d"] / 2, R_["tube_d"] / 2 + R_["moat_w"]
    z_roof = zb - R_["moat_w"]                                                   # the cone roof meets the tube at the boss end's level
    moat = _rev([(rt, -1.0), (rm, -1.0), (rm, z_roof), (rt, z_roof + (rm - rt))])
    return [top.translate(V(x, y, 0)), moat.translate(V(x, y, 0))]


def build_block():
    L_, W_, H_ = BLK["size"]
    x0 = BLK["x0"]
    blk = rounded_box(x0, x0 + L_, -W_ / 2, W_ / 2, 0.0, H_, BLK["R"])
    d3, h3 = RULES["insert_M3"]
    d2, h2 = RULES["insert_M2"]
    cuts = [blind(x, y, d3, h3, H_, lead=0.5) for x, y in BLK["ins_m3"]]
    cuts += [blind(x, y, d2, h2, H_, lead=0.5) for x, y in BLK["ins_m2"]]
    cuts += [hole(*BLK["self_m3"], RULES["hole_M3_form"], 0.0, H_, bed=CH, top=0.3),
             hole(*BLK["self_m2"], RULES["hole_M2_form"], 0.0, H_, bed=CH, top=0.3),
             hole(*BLK["plunger"], RULES["hole_M4_form"], 0.0, H_, bed=CH, top=0.3)]
    for x, y in BLK["rim"]:
        cuts += rim_boss_cutters(x, y, H_)
    b = cut_all(blk, cuts)
    assert b.isValid() and len(b.Solids()) == 1
    return b


def block_part():
    b = build_block()
    pb, ops = place(b, [])
    return FdmPart("M-X10", "practice-block", 1, b, pb, ops, replaces=["M-X10"],
                   differs="PLA instead of MJF nylon; 62 x 20 x 10 (r4 20 x 15 x 10) to hold the printed version's holes: two M3 and two M2 insert holes "
                           "of definition 2.6 (dia 4.1 x 5.8, dia 3.3 x 4.0, 0.5 x 45 lead-in), one M3 (dia 2.7) and one M2 (dia 1.75) self-cut hole and "
                           "one dia 3.6 hole for the M4 ball plunger, all through 10; and two copies of a rim boss (the rim's 12 screws): 90 deg countersink "
                           "dia 6.8 and dia 3.5 pass as in the seat ring, then a dia 2.8 blind hole 6.6 deep with a 1.15 wall as in the top ring's bosses.",
                   fasteners=[("94459A130 (BUILD 5g)", 2, "M3 inserts, practice"), ("94459A120 (BUILD 5h)", 2, "M2 inserts, practice"),
                              ("91292A112 (BUILD 5c)", 1, "M3 x 8 cuts its thread in the dia 2.7 hole, practice"),
                              ("92125A052 (BUILD 5f)", 1, "M2 x 6 cuts its thread in the dia 1.75 hole, practice"),
                              ("85015A46 (BUILD 5i)", 1, "ball plunger cuts its thread in the dia 3.6 hole, then out again"),
                              ("92125A128 (BUILD 5a)", 2, "M3 x 8 flat head cuts its thread in each rim boss copy, practice (the pack of 100 has spares)")],
                   notes="Holes seen from the top, the long side towards you: back row (left to right) M3 insert, M3 insert, M2 insert, M2 insert; "
                         "front row: M3 self-cut (dia 2.7), M2 self-cut (dia 1.75), ball plunger (dia 3.6); at the right end, in the middle, the two rim "
                         "boss copies (the countersunk holes).")


def block_rows(b):
    rows = []
    H_ = BLK["size"][2]
    items = [("BLK-01", "M3 insert hole", x, y, RULES["insert_M3"], 1.6) for x, y in BLK["ins_m3"]]
    items += [("BLK-02", "M2 insert hole", x, y, RULES["insert_M2"], 1.6) for x, y in BLK["ins_m2"]]
    items += [("BLK-03", "M3 self-cut hole", *BLK["self_m3"], (RULES["hole_M3_form"], 6.0), 1.35),
              ("BLK-04", "M2 self-cut hole", *BLK["self_m2"], (RULES["hole_M2_form"], 5.0), 1.35),
              ("BLK-05", "M4 plunger hole", *BLK["plunger"], (RULES["hole_M4_form"], 9.0), 1.35)]
    for id_, nm, x, y, (d, dep), wmin in items:
        r = probe_radius(b, x, y, H_ - min(dep, H_) / 2.0)
        fl = probe_floor(b, x, y, H_)
        depth = H_ - fl if fl is not None else H_
        insert = "insert" in nm
        ok_d = abs(2 * r - d) <= 0.02
        ok_h = abs(depth - dep) <= 0.02 if insert else depth >= dep - 1e-6
        _row(rows, id_ + "d", "%s at (%.1f, %.1f): diameter measured at mid-depth (definition 2.6: %.2f)" % (nm, x, y, d), 2 * r, "%.2f +-0.02" % d, ok_d)
        _row(rows, id_ + "h", "%s at (%.1f, %.1f): depth from the top face (%s)" % (nm, x, y, "blind" if fl is not None else "through"), depth,
             ("%.1f" % dep) if insert else ">= %.1f" % dep, ok_h)
        w = wall_round(b, x, y, r, 0.5, H_ - 1.0)
        _row(rows, id_ + "w", "%s at (%.1f, %.1f): thinnest wall round it in plan" % (nm, x, y), w, ">= %.2f" % wmin, w >= wmin - 1e-3)
    # [C-tools-5, ruling 44] the two rim boss copies
    R_ = RIMB
    zb = H_ - R_["boss_dz"]
    for k, (x, y) in enumerate(BLK["rim"]):
        r = probe_radius(b, x, y, zb - R_["lead"] - 2.0)
        fl = probe_floor(b, x, y, zb)
        depth = zb - fl if fl is not None else None
        n = "BLK-%02d" % (6 + k)
        _row(rows, n + "d", "rim boss copy at (%.1f, %.1f): hole diameter measured 2.0 under the lead-in (ruling 7, pkg_rim HOLE_FORM: 2.80)" % (x, y), 2 * r, "2.80 +-0.02", abs(2 * r - 2.8) <= 0.02)
        _row(rows, n + "h", "rim boss copy: blind depth from the boss end (z %.2f, 2.60 under the top face as -68.40 under -71.0; rim -68.40 to -61.80)" % zb,
             depth if depth is not None else "through", "6.60 +-0.02", depth is not None and abs(depth - 6.6) <= 0.02)
        w = wall_round(b, x, y, r, 1.0, zb - R_["moat_w"] - 0.2)
        _row(rows, n + "w", "rim boss copy: wall round the hole from z 1.0 to %.1f (the rim's boss: 1.15, RIM-P15)" % (zb - R_["moat_w"] - 0.2), w, "1.15 +-0.02", abs(w - 1.15) <= 0.02)
        dp = span(b, x, y, zb + 0.5, "x", L=4.0)
        _row(rows, n + "p", "rim boss copy: pass 0.5 above the boss end, measured across in a section (seat ring: dia 3.50)", dp, "3.50 +-0.02", abs(dp - 3.5) <= 0.02)
        tip = H_ - 0.20 - 8.0                                                   # head's flat top 0.20 under the mouth (lid_rim Z_HEAD_TOP), M3 x 8
        eng = (zb - R_["lead"]) - tip
        _row(rows, n + "e", "M3 x 8 flat head seated: engaged length (rim RIM-P16 5.18) / tip above the floor (rim RIM-P17 1.02)", "%.2f / %.2f" % (eng, tip - (fl or 0.0)),
             "5.18 / 1.02 +-0.05", abs(eng - 5.18) <= 0.05 and abs(tip - (fl or 0.0) - 1.02) <= 0.05)
    return rows


# ================================================================================================ M-X20 fit test (three pieces)
# Frame of the fit test: z 0 = the bolt's bed face; the ring as threaded onto the bolt, 0.2 over the bolt's flange (one layer).
# [C-tools-10, ruling 45] cut towards an hour: flange 1.2 (was 3.0), bore r 11.0 under the thread with a 45 deg cone up to the
# pin's r 8.0 (was r 8.0 all through), pin 4.5 (was 6.0), plate 1.2 (was 2.0) and smaller, every boss as low as its hole allows
# (20.4 / 20.6: 4.0, was 6.0; M3 / M2 insert 6.4 / 5.0, was 8.0 / 6.0; self-cut 6.0 / 5.0, was 8.0 / 6.0; slot block 6.0, was 8.0);
# a screw pass under each insert hole so that no test screw bottoms (C-tools-6).
FT = dict(major=30.0, z_thr=(1.2, 9.6), bore_r=8.0, bore_low=11.0, pin=(10.0, 4.5), flange_af=38.0, flange_t=1.2,
          ring_z0=1.4, ring_h=6.4, ring_r=18.0, root_cap=30.0 / 2 + 0.35, lead=0.8,
          lug=(16.5, 31.0, 10.0, 3.0),                      # tab on the ring: r 16.5 (in the wall) to 31.0, 10 wide, 3.0 thick (the hub's lug); ring wall 2.5 (was 4.0)
          plate_t=1.2, plate_box=(-13.0, 40.5, -28.5, 13.0), holes=[(20.4, (0.0, 0.0)), (20.6, (28.0, 0.0))], hole_boss=(2.4, 4.0),
          ins_pass={"ins_m3": 3.5, "ins_m2": 2.5},
          row_y=-21.0, ins_m3=(-6.0, 8.0, 6.4), ins_m2=(4.5, 7.0, 5.0), self_m3=(14.0, 6.8, 6.0), self_m2=(22.5, 5.6, 5.0),
          slot=(34.0, 3.6, 10.6, 6.0), slot_wall=2.4)
# [ruling 78, A-fit-1] a crush-rib sample for the bolt's dia 20 pin: a boss 4.0 tall at the plate's right end; its hole's body dia 20.6
# (free class 0.30 to the pin) so that only the three ribs touch; ribs of definition 2.5: 0.8 wide, crown 0.15 into the pin (r 9.85),
# 30 deg lead-in (from the axis) at both ends (the pin may enter from either face; the lower lead is the bed-side entry and prints as
# a 30 deg face), full crown over 1.0 in the middle of the boss (short on purpose: push-on force, row FIT-18). Boss wall 4.0, so that
# the ribs crush rather than the boss ring bending open (row FIT-19). The plate is lengthened to x 46.0 to carry it.
FT["plate_box"] = (-13.0, 46.0, -28.5, 13.0)
FT["rib"] = dict(x=57.0, y=0.0, body_d=20.6, wall=4.0, h=4.0, crush=0.15, w=0.8, full=1.0, lead_deg=30.0, angles=(90.0, 210.0, 330.0))


def ft_rib_solids(grow=0.0):
    """The three crush ribs of the rib hole, plate frame. grow > 0: every face moved 'grow' into the hole (a fat print: crown and
    body face inward, rib wider; the leads keep their angle and start 'grow' lower / end 'grow' higher)."""
    R_ = FT["rib"]
    pr = FT["pin"][0]
    rb = R_["body_d"] / 2.0 - grow                                              # body face
    rc = pr - R_["crush"] - grow                                                # crown
    ld = (rb - rc) / tan(radians(R_["lead_deg"]))                               # lead length along the axis
    zm = R_["h"] / 2.0
    z_s, z_e = zm - R_["full"] / 2.0 - ld - grow, zm + R_["full"] / 2.0 + ld + grow
    prof = _rev([(rb + 0.3, z_s), (rb, z_s), (rc, z_s + ld), (rc, z_e - ld), (rb, z_e), (rb + 0.3, z_e)])
    w = R_["w"] + 2 * grow
    out = []
    for a in R_["angles"]:
        b = box(rc - 0.5, rb + 0.5, -w / 2, w / 2, z_s - 0.1, z_e + 0.1)
        out.append(rot(prof.intersect(b), a).translate(V(R_["x"], R_["y"], 0)))
    return out


def _hubnut():
    import fdm.pkg_hubnut as H
    return H


def ft_thread_pieces(gap=None, root_cap=None):
    """The two thread zones of the fit test, built exactly as the hub and nut are (pkg_hubnut.thread_ring, gap 0.50, root cap
    major/2 + 0.35, lead-ins 0.8): bolt (external, lead-in at its top end) and ring (internal, countersinks 0.8 at both faces)."""
    H = _hubnut()
    g = TH["radial_gap"] if gap is None else gap
    rc = FT["root_cap"] if root_cap is None else root_cap
    M, p, dep, fl = FT["major"], TH["pitch"], TH["depth"], TH["flat"]
    sh = 3.0 - FT["z_thr"][0]                                                   # built with the thread from z 3.0 (where OCC gives valid solids,
    z0, z1 = FT["z_thr"][0] + sh, FT["z_thr"][1] + sh                           # as before the flange was thinned) and both moved down:
    rM, rs = M / 2.0, M / 2.0 - FT["lead"]                                      # the two helices keep their phase to each other
    bolt = H.thread_ring(M, p, dep, fl, z0, z1, wall=rM - dep - FT["bore_r"], lead_in=False)
    bolt = bolt.cut(_rev([(rs - 1.0, z1 + 1.0), (rM + 2.0, z1 + 1.0), (rM + 2.0, z1 - (rM + 2.0 - rs)), (rs, z1)]))   # 45 deg lead-in at the top
    r0 = FT["ring_z0"] + sh
    nut = H.thread_ring(M, p, dep, fl, r0, r0 + FT["ring_h"], internal=True, radial_gap=g, lead_in=True,
                        wall=FT["ring_r"] - (rM + g), root_cap=rc)
    return bolt.translate(V(0, 0, -sh)), nut.translate(V(0, 0, -sh))


def build_ft_bolt(thr=None):
    z0, z1 = FT["z_thr"]
    thr = thr if thr is not None else ft_thread_pieces()[0]
    af = FT["flange_af"]
    flange = cq.Workplane("XY").polygon(6, af / cos(radians(30.0))).extrude(FT["flange_t"]).edges("|Z").fillet(2.0).val()
    pr, ph = FT["pin"]
    pin = _rev([(FT["bore_r"], z1 - 0.01), (pr, z1 - 0.01), (pr, z1 + ph - 0.5), (pr - 0.5, z1 + ph), (FT["bore_r"], z1 + ph)])   # 0.5 x 45 lead on top
    core = ring(FT["bore_r"], FT["major"] / 2 - TH["depth"] + 0.01, FT["flange_t"] - 0.01, z0 + 0.01)
    b = fuse_all(flange, [thr, pin, core])
    rb, rl = FT["bore_r"], FT["bore_low"]
    zc = z1 - (rl - rb)                                                         # the 45 deg cone from r 11.0 up to the pin's r 8.0 ends at z1
    b = b.cut(_rev([(0.0, -1.0), (rl + CH + 1.0, -1.0), (rl + CH, 0.0), (rl, CH), (rl, zc), (rb, z1), (rb, z1 + ph + 1.0), (0.0, z1 + ph + 1.0)]))
    assert b.isValid() and len(b.Solids()) == 1, "fit test bolt"
    return b


def build_ft_ring(thr=None):
    thr = thr if thr is not None else ft_thread_pieces()[1]
    r0 = FT["ring_z0"]
    a, b_, w, t = FT["lug"]
    lug = cq.Workplane("XY").add(box(a, b_, -w / 2, w / 2, r0, r0 + t)).edges("|Z and >X").fillet(1.5).val()
    s = thr.fuse(lug)
    try:                                                                       # R1.0 where the lug meets the ring (loaded inside corner)
        xj = sqrt(FT["ring_r"] ** 2 - (w / 2) ** 2)                            # where the lug's sides meet the ring's outside
        sel = [e for e in s.Edges() if abs(e.Center().x - xj) < 0.3 and abs(abs(e.Center().y) - w / 2) < 0.3 and e.BoundingBox().zlen > 2.0]
        s2 = s.fillet(1.0, sel) if sel else s
        s = s2 if s2.isValid() else s
    except Exception:
        pass
    # 0.4 x 45 on the lug's bed edges (its long sides: the faces that bear in the slot are its top and bed faces)
    s = s.cut(_lug_foot_chamfer(a, b_, w, r0))
    assert s.isValid() and len(s.Solids()) == 1, "fit test ring"
    return s


def _lug_foot_chamfer(a, b_, w, z0):
    c = CH
    cuts = []
    for sgn in (-1, 1):
        tri = cq.Workplane("YZ").polyline([(sgn * (w / 2 + 1.0), z0 - 1.0), (sgn * (w / 2 - c - 1.0), z0 - 1.0), (sgn * (w / 2 - c), z0), (sgn * w / 2, z0 + c), (sgn * (w / 2 + 1.0), z0 + c)]).close().extrude(b_ - 20.5).val()
        cuts.append(tri.translate(V(20.5, 0, 0)))
    return compound(cuts)


def build_ft_plate(ribs=True):
    t = FT["plate_t"]
    pl = rounded_box(*FT["plate_box"], 0.0, t, 3.0)
    adds, cuts = [], []
    wb, hb = FT["hole_boss"]
    for d, (x, y) in FT["holes"]:
        adds.append(cylinder(d / 2 + wb, 0.0, hb, x, y))
        cuts.append(hole(x, y, d, 0.0, hb, bed=CH, top=0.4))
    y = FT["row_y"]
    for key, (d_h, dep) in (("ins_m3", RULES["insert_M3"]), ("ins_m2", RULES["insert_M2"])):
        x, bd, bh = FT[key]
        adds.append(cylinder(bd / 2, 0.0, bh, x, y))
        cuts.append(blind(x, y, d_h, dep, bh, lead=0.5))
        cuts.append(hole(x, y, FT["ins_pass"][key], 0.0, bh - dep + 0.5, bed=CH))     # pass under the insert: no test screw bottoms
    for key, d_h in (("self_m3", RULES["hole_M3_form"]), ("self_m2", RULES["hole_M2_form"])):
        x, bd, bh = FT[key]
        adds.append(cylinder(bd / 2, 0.0, bh, x, y))
        cuts.append(hole(x, y, d_h, 0.0, bh, bed=CH, top=0.3))
    sx, sw, sl, sh = FT["slot"]
    ww = FT["slot_wall"]
    adds.append(rounded_box(sx - sw / 2 - ww, sx + sw / 2 + ww, y - sl / 2 - ww, y + sl / 2 + ww, 0.0, sh, 1.0))
    slot = box(sx - sw / 2, sx + sw / 2, y - sl / 2, y + sl / 2, -1.0, sh + 1.0)

    cuts.append(slot)
    R_ = FT["rib"]                                                              # [ruling 78] the rib hole's boss and body
    adds.append(cylinder(R_["body_d"] / 2 + R_["wall"], 0.0, R_["h"], R_["x"], R_["y"]))
    cuts.append(hole(R_["x"], R_["y"], R_["body_d"], 0.0, R_["h"], bed=CH, top=0.4))
    s = fuse_all(pl, adds)
    s = cut_all(s, cuts)
    if ribs:
        s = fuse_all(s, ft_rib_solids())
    # 0.4 x 45 on the slot's bed edges (a tapered extrusion cutter left a solid that became invalid when moved)
    se = [e for e in s.Edges() if e.BoundingBox().zmax < 1e-3 and abs(e.Center().x - sx) < sw / 2 + 0.01 + 1e-3 and abs(e.Center().y - y) < sl / 2 + 0.01 + 1e-3]
    s = s.chamfer(CH, None, se)
    # (engraved size labels were tried: the text cut left a solid that tools.self_check calls invalid; the hand-over names the holes by place)
    assert s.isValid() and len(s.Solids()) == 1, "fit test plate"
    return s


def ft_parts():
    bt, rt = ft_thread_pieces()
    bolt = build_ft_bolt(bt)
    rng = build_ft_ring(rt)
    plate = build_ft_plate()
    out = []
    pb, ops = place(bolt, [])
    out.append(FdmPart("M-X20a", "fit-test-bolt", 1, bolt, pb, ops, replaces=[],
                       differs="New test piece (no r4 part): a hollow bolt with 2.8 turns of the printed hub thread's profile at major dia 30 (pitch 3.0, depth "
                               "1.0, 45 deg flanks, flats 0.5, 0.8 lead-in at the top) on a hexagon flange 1.2 thick, with a dia 20.0 pin 4.5 long on top for the "
                               "plate's two holes.",
                       notes="Print M-X20a, b and c first, the three together on one plate, before any other part: about 1 h 10 min for the three "
                             "(slicecheck of the three on one plate, with the crush-rib boss of ruling 78: 71 min, 14.2 g)."))
    pb, ops = place(rng, [])
    out.append(FdmPart("M-X20b", "fit-test-ring", 1, rng, pb, ops, replaces=[],
                       differs="New test piece: a ring with 2.13 turns of the printed nut thread (the bolt's thread moved 0.50 out in radius, root cut flat "
                               "0.35 over the bolt's crest, 0.8 countersinks at both faces), wall 2.5, and a lug 3.0 thick like the hub's lugs (R1.0 at its root)."))
    pb, ops = place(plate, [])
    out.append(FdmPart("M-X20c", "fit-test-plate", 1, plate, pb, ops, replaces=[],
                       differs="New test piece: plate with a dia 20.4 hole (locating class) and a dia 20.6 hole (free class) for the bolt's pin, one M3 and one "
                               "M2 insert hole (each with a screw pass under it), one M3 and one M2 self-cut hole, a slot 3.6 wide for the ring's 3.0 lug (free class), "
                               "and at the right end a crush-rib hole for the pin (ruling 78): body dia 20.6 (free class) with three ribs 0.8 wide, 0.15 into the "
                               "pin, 30 deg lead-ins, in a boss 4.0 tall with a 4.0 wall; plate 1.2 thick, bosses as low as their holes allow.",
                       fasteners=[("94459A130 (BUILD 5g)", 1, "M3 insert, test"), ("94459A120 (BUILD 5h)", 1, "M2 insert, test"),
                                  ("92095A177 (BUILD 5d)", 1, "M3 x 5 button head into the M3 insert, test (a dia 3.5 pass under the insert: it cannot bottom)"),
                                  ("91292A112 (BUILD 5c)", 1, "M3 x 8 into the dia 2.7 hole, test"), ("92125A052 (BUILD 5f)", 1, "M2 x 6 into the dia 1.75 hole, test")],
                       notes="The rib hole (right end): the bolt's pin pushes into it with a thumb and does not fall out when the plate is turned over; "
                             "if it needs a tool: XY Size Compensation -0.05."))
    return out


def ft_rows(bolt, rng, plate, steps=12):
    rows = []
    t0 = time.time()
    bt, rt = ft_thread_pieces()
    p = TH["pitch"]
    worst, worst_v = 99.0, 0.0
    for k in range(steps):                                      # ring screwed OFF the bolt (up): +30 deg and +0.25 a step
        a, dz = 360.0 / steps * k, p * k / steps
        r_k = rot(rt, a).translate(V(0, 0, dz))
        worst = min(worst, min_distance(bt, r_k))
        worst_v = max(worst_v, common_volume(bolt, rot(rng, a).translate(V(0, 0, dz))))
    _row(rows, "FIT-01", "ring's thread zone turned along the helix, %d steps of one turn (30 deg, 0.25): nearest distance to the bolt's thread zone" % steps,
         worst, ">= 0.30 (2.6, ruling 36)", worst >= 0.30 - 1e-3)
    _row(rows, "FIT-02", "whole ring piece (with lug) against whole bolt piece in the same %d steps: overlap (mm3)" % steps, worst_v, "0", worst_v <= 1e-3)
    _, r_fat = ft_thread_pieces(gap=TH["radial_gap"] - 2 * 0.15 / sin(radians(45.0)), root_cap=FT["root_cap"] - 0.30)
    dg = min_distance(bt, r_fat)
    _row(rows, "FIT-03", "both pieces 0.15 fat on every face (ring thread gap 0.076, root cap %.2f), seated: nearest distance" % (FT["root_cap"] - 0.3), dg,
         "> 0 (still turns)", dg > 1e-3)
    zone = FT["ring_h"]
    full = zone - 2 * FT["lead"]
    _row(rows, "FIT-04", "ring thread zone %.1f mm = %.2f turns; full form on both (0.8 countersinks) %.1f mm = %.2f turns (hub/nut: 2.13 / 1.60)" % (zone, zone / p, full, full / p),
         "%.2f t" % (zone / p), ">= 2 turns of zone", zone / p >= 2.0 - 1e-6)
    gap_crest = FT["root_cap"] - FT["major"] / 2
    _row(rows, "FIT-05", "bolt crest r 15.00 to ring root r %.2f (cut flat as the nut's)" % FT["root_cap"], gap_crest, ">= 0.30", gap_crest >= 0.3 - 1e-6)
    # pin dia 20.0 in the two holes: the plate lowered over the pin, 0.5 over the bolt's top face, each hole on the pin's axis
    z1 = FT["z_thr"][1]
    for i, (d, (x, y)) in enumerate(FT["holes"]):
        pl = plate.translate(V(-x, -y, z1 + 0.5))                               # boss top level with the pin's top: 4.0 engaged
        v = common_volume(bolt, pl)
        g = min_distance(bolt, pl)
        cls, lim = ("locating", 0.20) if i == 0 else ("free", 0.30)
        _row(rows, "FIT-%02d" % (6 + i), "pin dia %.1f in the dia %.1f hole (%s class), 4.0 engaged (bosses 4.0): radial gap measured (overlap %.3f mm3)" % (2 * FT["pin"][0], d, cls, v), g,
             "%.2f +-0.01" % lim, abs(g - lim) <= 0.01 and v <= 1e-3)
    # lug 3.0 in slot 3.6: thickness and slot width measured on the solids
    a, b_, w, t = FT["lug"]
    lug = rng.intersect(box(24.0, 30.0, -w / 2 - 1, w / 2 + 1, -5.0, 30.0)).BoundingBox()
    sx, sw, sl, sh = FT["slot"]
    ys = FT["row_y"]
    sw_m = span(plate, sx, ys, sh / 2, "x")
    gap = (sw_m - lug.zlen) / 2.0
    _row(rows, "FIT-08", "lug thickness %.2f (measured) in the slot %.2f wide (measured at mid-height): gap a side" % (lug.zlen, sw_m), gap, "0.30 (free)", abs(gap - 0.30) <= 0.01)
    sl_m = span(plate, sx, ys, sh / 2, "y")
    gl = (sl_m - lug.ylen) / 2.0
    _row(rows, "FIT-09", "lug width %.2f in the slot's length %.2f: gap at each end" % (lug.ylen, sl_m), gl, ">= 0.30", gl >= 0.3 - 1e-3)
    # insert and self-cut holes in the plate
    y = FT["row_y"]
    for id_, key, (d, dep), wmin, insert in (("FIT-10", "ins_m3", RULES["insert_M3"], 1.6, True), ("FIT-11", "ins_m2", RULES["insert_M2"], 1.6, True),
                                             ("FIT-12", "self_m3", (RULES["hole_M3_form"], 6.0), 1.35, False), ("FIT-13", "self_m2", (RULES["hole_M2_form"], 5.0), 1.35, False)):
        x, bd, bh = FT[key]
        r = probe_radius(plate, x, y, bh - min(dep, bh) / 2.0)
        if insert:                                                              # the floor is a ledge round the screw pass under the insert
            off = 0.5 * (d / 2 + FT["ins_pass"][key] / 2)
            c_ = cylinder(0.1, -50.0, bh - 0.01, x + off, y)
            s_ = plate.intersect(c_)
            fl = None if s_.Volume() < 1e-6 else s_.BoundingBox().zmax
        else:
            fl = probe_floor(plate, x, y, bh)
        depth = bh - fl if fl is not None else bh
        w_ = wall_round(plate, x, y, r, FT["plate_t"] + 0.3, bh - 0.8)
        okd = abs(2 * r - d) <= 0.02 and ((abs(depth - dep) <= 0.02) if insert else depth >= dep - 1e-6) and w_ >= wmin - 1e-3
        _row(rows, id_, "%s hole in the plate: dia %.2f, depth %.2f (%s), thinnest wall %.2f (min %.2f)" % (key, 2 * r, depth, "blind" if fl is not None else "through", w_, wmin),
             2 * r, "%.2f / depth %s%.1f" % (d, "" if insert else ">= ", dep), okd)
    from OCP.BRepAdaptor import BRepAdaptor_Surface
    nf = sum(1 for f_ in rng.Faces() if f_.geomType() == "CYLINDER" and abs(BRepAdaptor_Surface(f_.wrapped).Cylinder().Radius() - 1.0) < 1e-3
             and f_.Center().x < 20.0 and f_.Center().x > 15.0)
    _row(rows, "FIT-14", "R1.0 rounds where the lug meets the ring (two inside corners; the check found it might be dropped silently)", "%d" % nf, "2", nf == 2)
    rows += ft_rib_rows(bolt, plate)
    rows.append("fit test rows: %.0f s" % (time.time() - t0))
    return rows


def ft_rib_rows(bolt, plate):
    """[ruling 78, A-fit-1] the bolt's pin pushed into the rib hole: overlap = ribs only, body gap, push-on force (est.)."""
    rows = []
    R_ = FT["rib"]
    x, y = R_["x"], R_["y"]
    z1 = FT["z_thr"][1]
    pr = FT["pin"][0]
    dz = z1 + 0.01                                                              # plate's bed face 0.01 over the bolt's top face: seated
    pl = plate.translate(V(-x, -y, dz))
    ribs = [r_.translate(V(-x, -y, dz)) for r_ in ft_rib_solids()]
    v = common_volume(bolt, pl)
    each = [common_volume(bolt, r_) for r_ in ribs]
    vr = sum(each)
    _row(rows, "FIT-15", "pin dia 20.0 pushed into the rib hole, plate seated on the bolt's top face: overlap with the plate (mm3) / of that in the three ribs",
         "%.3f / %.3f" % (v, vr), "= ribs only, > 0", abs(v - vr) <= 1e-3 and vr > 0.05)
    _row(rows, "FIT-16", "overlap per rib (mm3): crown 0.15 into the pin, 0.8 wide, full over 1.0, 30 deg leads", " / ".join("%.3f" % e for e in each),
         "3 ribs, each > 0.05", len(each) == 3 and min(each) > 0.05)
    pin = bolt.intersect(cylinder(pr + 0.5, z1 + 0.05, z1 + 10.0))             # the pin alone (not the bolt's top face the plate sits on)
    body = build_ft_plate(ribs=False).translate(V(-x, -y, dz))
    g = min_distance(pin, body)
    _row(rows, "FIT-17", "rib hole's body (dia %.1f) to the pin, ribs left out: radial gap measured (both 0.15 fat: %.2f - 0.30 = %.2f)" % (R_["body_d"], g, abs(g - 0.30)),
         g, "0.30 +-0.01 (free)", abs(g - 0.30) <= 0.01)
    # push-on force (est.), as the cart package's GRD-04: each rib's crown crushes; contact area A = rib overlap / crush depth; F = mu p A
    mu = 0.3
    A = vr / R_["crush"]
    Fn = {p: mu * p * A for p in (15.0, 30.0, 60.0)}
    _row(rows, "FIT-18", "push-on force nominal (est.) F = mu p A, mu 0.3, A = rib overlap / 0.15 = %.2f mm2 (3 ribs), p 30 MPa (15..60: crest yield) (N)" % A,
         "%.0f (%.0f..%.0f)" % (Fn[30.0], Fn[15.0], Fn[60.0]), "<= 60 at p 60 (a thumb)", Fn[60.0] <= 60.0)
    fat_pin = cylinder(pr + 0.15, -1.0, R_["h"] + 1.0, x, y)                     # plate frame: pin 0.15 fat, ribs 0.15 fat (crush 0.45)
    vf = sum(common_volume(fat_pin, r_) for r_ in ft_rib_solids(grow=0.15))
    Af = vf / (R_["crush"] + 0.30)
    Ff = {p: mu * p * Af for p in (15.0, 30.0, 60.0)}
    _row(rows, "FIT-18f", "the same, pin and plate each 0.15 fat (crush 0.45, the ribs crushed down to the body; overlap %.3f mm3, A = %.2f mm2) (N)" % (vf, Af),
         "%.0f (%.0f..%.0f)" % (Ff[30.0], Ff[15.0], Ff[60.0]), "<= 100 at p 30 (heel of the hand)", Ff[30.0] <= 100.0)
    # the boss ring under the three rib forces (thin ring, three equal radial loads: M = P Rm / 2 (1/a - 1/tan a), a = 60 deg)
    t, h = R_["wall"], R_["h"]
    Rm = R_["body_d"] / 2.0 + t / 2.0
    al = pi / 3.0
    sig = lambda P_: 6.0 * P_ * Rm / 2.0 * (1.0 / al - 1.0 / tan(al)) / (h * t * t)
    sn, sf, sf60 = sig(30.0 * A / 3.0), sig(30.0 * Af / 3.0), sig(60.0 * Af / 3.0)
    _row(rows, "FIT-19", "boss ring %.1f x %.1f, three rib forces p A / 3: bending in the layers, nominal / fat at p 30 / fat at p 60 (MPa, est.)" % (t, h),
         "%.1f / %.1f / %.1f" % (sn, sf, sf60), "<= 20 nominal and fat at p 30", sn <= 20.0 and sf <= 20.0)
    return rows


# ================================================================================================ M-X06a hub spanner
# The r4 outline (lid_tools.spanner: opening dia 96, stepped notches of R4_joint 8.3, handle 25 wide to r 150, dia 6 hole at r 130)
# in PLA 5.6 thick; the body ring is r 66 (r4 64) so that the ring beside each notch is 6.7 wide. It rests on the hub's relieved
# flange (the 17 deg cone) with the edge of its opening, as r4, and its notch flanks bear on the blocks' flanks.
SPN = dict(t=6.8, body_r=70.0, handle_a=267.5, top_ch=0.6, bed_ch=0.4, outer_extra=0.4, inner_extra=0.25, corner_R=1.0)
# outer notch step 0.4 deg wider than r4 (0.16 from the R3.0 rounds at the thickened posts' feet with r4's width); inner step out to
# r 52.05 (r4 51.8: 0.19 from the tongues' ends r 51.6, chords included).
# [C-tools-1] R1.0 in the four inside corners of each notch (r 59.3 at the outer step's ends, r 52.05 at the inner step's ends), body
# ring r 70 (band behind the notch 10.7 wide). [ruling 43] t 6.8: the lower lid is set upside down on the spanner lying on the table,
# the hub's blocks in the notches and its flange on the spanner; the blocks' tops (z 8.30) then stay 0.5 clear of the table.


def notch_cutter(t):
    """Opening and the three stepped notches as one cutter (true arcs), its convex vertical corners rounded R1.0 (= R1.0 inside
    corners of the spanner)."""
    S = P["spanner"]
    SP = P["r4_joint"]["spanner"]
    r_in = S["open_d"] / 2
    c = cylinder(r_in, -1.0, t + 1.0)
    corners = []
    for a, wo, icw in zip(P["r4_joint"]["lug_angles"], SP["outer_w"], SP.get("inner_cw", (SP["inner"][0],) * 3)):
        i0, i1 = icw, SP["inner"][1]
        ri1, ro1 = SP["inner_r"][1] + SPN["inner_extra"], SP["outer_r"][1]
        wo = wo + SPN["outer_extra"]
        c = c.fuse(sector(r_in - 1.0, ri1, -1.0, t + 1.0, a + (i0 + i1) / 2.0, i1 - i0))
        c = c.fuse(sector(ri1 - 0.75, ro1, -1.0, t + 1.0, a, wo))
        corners += [polar_xy(ro1, a - wo / 2), polar_xy(ro1, a + wo / 2), polar_xy(ri1, a + i0), polar_xy(ri1, a + i1)]
    c = c.clean()
    sel = []
    for e in c.Edges():
        if e.geomType() != "LINE" or e.BoundingBox().zlen < t:
            continue
        p = e.Center()
        if min((p.x - x) ** 2 + (p.y - y) ** 2 for x, y in corners) < 0.01:
            sel.append(e)
    assert len(sel) == 12, "notch corners found: %d" % len(sel)
    c = c.fillet(SPN["corner_R"], sel)
    assert c.isValid()
    return c


def build_spanner_flat():
    """The spanner in its own frame: underside on z 0 (= the bed face), r4 angles."""
    S = P["spanner"]
    t = SPN["t"]
    hw, hl = S["handle"][0] / 2, S["handle"][1]
    ha = SPN["handle_a"]
    disc = cylinder(SPN["body_r"], 0.0, t)
    handle = box(0.0, hl - hw, -hw, hw, 0.0, t).fuse(cylinder(hw, 0.0, t, hl - hw, 0.0))
    body = disc.fuse(rot(handle, ha))
    junction = [e for e in body.Edges() if e.geomType() == "LINE" and e.BoundingBox().zlen > t - 1e-3
                and abs(V(e.Center().x, e.Center().y, 0).Length - SPN["body_r"]) < 0.5]
    body = body.fillet(5.0, junction)                                          # R5 where the handle meets the ring (loaded inside corners)
    cuts = [notch_cutter(t), hole(*polar_xy(S["hole"][1], ha), S["hole"][0], 0.0, t, bed=CH, top=0.4)]
    body = cut_all(body, cuts)
    # 0.4 x 45 on every bed-face edge of the opening and the notches (inner edges, r < 61)
    bed_inner = [e for e in body.Edges() if e.BoundingBox().zmax < 1e-3 and max(V(*e.positionAt(u).toTuple()[:2], 0).Length for u in (0.0, 0.5, 1.0)) < 61.0]
    body = body.chamfer(SPN["bed_ch"], None, bed_inner)
    assert body.isValid() and len(body.Solids()) == 1, "spanner"
    return body


def spanner_rest(sp, hub):
    """Lowest z the flat spanner can sit at on the hub (bisection on overlap): returns the translation in z."""
    lo, hi = 0.0, 6.0
    for _ in range(12):
        mid = 0.5 * (lo + hi)
        if common_volume(sp.translate(V(0, 0, mid)), hub) > 1e-4:
            lo = mid
        else:
            hi = mid
    return hi


def spanner_part(hub):
    flat = build_spanner_flat()
    z = spanner_rest(flat, hub)
    body = flat.translate(V(0, 0, z))
    pb, ops = place(body, [])
    return FdmPart("M-X06a", "hub-spanner", 1, body, pb, ops, replaces=["M-X06a"],
                   differs="PLA 6.8 thick instead of 2.0 stainless (PLA is about 1/10 as strong and 1/60 as stiff; 6.8 so that the lower lid can stand "
                           "upside down on it with the hub's blocks 0.5 clear of the table, ruling 43); body ring r 70 (r4 64) so that the band behind each "
                           "notch is 10.7 wide; R1.0 in the four inside corners of each notch (r4 sharp); notches, opening and handle otherwise as r4: "
                           "outer notch steps 0.4 deg wider and inner steps out to r 52.05 so that every face keeps 0.2 or more from the printed hub's "
                           "blocks (r4 0.16 and 0.19 at two places); R5 where the handle meets the ring; 0.4 x 45 on the bed edges of the opening and notches.",
                   notes="Used flat on the table, the face that lay on the printer's bed (chamfered edges) UP: the lower lid is set upside down on it so that the hub's three blocks drop into the notches (the "
                         "wide notch takes the wide block; it fits one way only) and the hub's flange rests on it; one hand holds the handle down."), z


# ================================================================================================ M-X06b nut key
# A ring on the nut's six posts (dia 5.0 at r 58, from z -12.0 down; hubnut hand-over "For the tools package"), below the dome, with
# a tongue going down at 50 deg from the ring's edge as r4 (the dome's underside comes down to z -10.6 at r 66, so a flat handle
# cannot pass under it). Printed upside down: the ring's top face (towards the nut) on the bed, the tongue rising at 50 deg.
KEY = dict(top=-10.4, t=5.6, r_in=51.0, r_flat=62.2, hole_d=5.6, tongue_w=24.0, tongue_L=60.0, bend=50.0, fillet=3.0)


def _hn_posts():
    H = _hubnut()
    return [(H.NUT["post_r"], a) for a in H.NUT["post_a"]], H.NUT["post_d"]


def build_key():
    K = KEY
    zt, t = K["top"], K["t"]
    zb = zt - t
    r_out = K["r_flat"] + t                                                     # 45 deg cone from the flat top's edge down to the underside
    ringp = _rev([(K["r_in"], zb), (r_out, zb), (K["r_flat"], zt), (K["r_in"], zt)])
    posts, pd = _hn_posts()
    angs = sorted(a % 360.0 for _, a in posts)
    ta = (angs[0] + angs[1]) / 2.0                                              # tongue half way between two posts
    th = radians(K["bend"])
    d = (cos(th), -sin(th))                                                     # down and out
    n = (-sin(th), -cos(th))                                                    # from the tongue's upper face to its lower face
    P0 = (K["r_flat"], zt)
    P1 = (P0[0] + K["tongue_L"] * d[0], P0[1] + K["tongue_L"] * d[1])
    P2 = (P1[0] + t * n[0], P1[1] + t * n[1])
    # the lower face meets the ring's underside zb at C; R3 fillet there (inside corner)
    s_c = (zb - (P0[1] + t * n[1])) / d[1]
    C = (P0[0] + t * n[0] + s_c * d[0], zb)
    R = K["fillet"]
    half = (pi - th) / 2.0                                                      # half of the empty angle (180 - 50 deg... of 130 deg)
    tl = R / tan(half)
    T1 = (C[0] - tl, zb)
    T2 = (C[0] + tl * d[0], C[1] + tl * d[1])
    cen = (T1[0], zb - R)
    arc = []
    a1 = pi / 2.0                                                               # from the centre: T1 is straight up
    a2 = pi / 2.0 - th                                                          # T2 is turned 50 deg clockwise
    for i in range(1, 6):
        a_ = a1 + (a2 - a1) * i / 6.0
        arc.append((cen[0] + R * cos(a_), cen[1] + R * sin(a_)))
    sec = [(K["r_flat"] - 4.0, zt), P0, P1, P2, T2] + arc[::-1] + [T1, (K["r_flat"] - 4.0, zb)]
    w_ = K["tongue_w"]
    tongue = cq.Workplane("XZ").polyline(sec).close().extrude(-w_).translate((0, -w_ / 2, 0)).val()
    tongue = cq.Workplane("XY").add(tongue).edges("|Y").edges(">X").fillet(1.0).val() if False else tongue
    key = ringp.fuse(rot(tongue, ta))
    cuts = []
    for r_, a in posts:
        x, y = polar_xy(r_, a)
        # hole dia 5.6 (post 5.0 + free 0.3 a side, as the hubnut hand-over says: C-tools-8), 0.4 x 45 at the top face (= the bed face in print, where the posts enter)
        cuts.append(_rev([(0.0, zb - 1.0), (K["hole_d"] / 2, zb - 1.0), (K["hole_d"] / 2, zt - CH), (K["hole_d"] / 2 + CH + 1.0, zt + 1.0), (0.0, zt + 1.0)]).translate(V(x, y, 0)))
    # 0.4 x 45 on the bed edge of the ring's inner bore
    cuts.append(_rev([(K["r_in"] - 1.0, zt + 1.0), (K["r_in"] + CH + 1.0, zt + 1.0), (K["r_in"], zt - CH), (K["r_in"] - 1.0, zt - CH)]))
    key = cut_all(key, cuts)
    assert key.isValid() and len(key.Solids()) == 1, "nut key"
    return key, ta


def key_part():
    key, ta = build_key()
    pb, ops = place(key, [("x", 180.0)])
    return FdmPart("M-X06b", "nut-key", 1, key, pb, ops, replaces=["M-X06b"],
                   differs="PLA 5.6 thick instead of 2.0 stainless with one bend: a ring r 51.0 to 62.2 on the printed nut's six dia 5.0 posts (holes dia 5.6, "
                           "free class as the hubnut hand-over; r4 3.6 on dia 3.0 posts), top face 0.3 or more under the nut's roof, 1.6 of each post engaged; "
                           "the tongue 24 wide (r4 20) x 60, 50 deg from the ring as r4, but printed solid in one piece (no bend).",
                   notes="Printed upside down (ring face on the bed, tongue rising at 50 deg). In use (ruling 43) the lower lid lies upside down on the spanner: "
                         "put the key on the nut's six posts from above, tongue pointing up and away from the dome, keep it pressed down with the hand and turn."), ta


# ================================================================================================ spanner and key rows
TQ = 5000.0                     # N mm: a firm one-hand pull (50 N at r 100, est.); the strength rows use it (C-tools-2)
def _play(moving, fixed, step=0.05, a_max=5.0):
    """Angle (deg) the part turns each way from its place before it touches 'fixed' (overlap > 0.001 mm3), to 0.05."""
    out = []
    for sgn in (1, -1):
        lo, hi = 0.0, a_max
        if common_volume(rot(moving, sgn * hi), fixed) <= 1e-3:
            out.append(a_max)
            continue
        while hi - lo > step:
            mid = 0.5 * (lo + hi)
            if common_volume(rot(moving, sgn * mid), fixed) > 1e-3:
                hi = mid
            else:
                lo = mid
        out.append(hi)
    return out


def spanner_rows(sp, z_rest, hub):
    rows = []
    t0 = time.time()
    T = TQ                                                                      # a firm one-hand pull (C-tools-2)
    v0 = common_volume(sp, hub)
    v1 = common_volume(sp.translate(V(0, 0, -0.05)), hub)
    _row(rows, "SPN-01", "spanner resting on the printed hub: underside at z %.2f (lid frame); overlap at rest / 0.05 lower (mm3: %.3f / %.3f)" % (z_rest, v0, v1),
         v0, "0 at rest, > 0 lower", v0 <= 1e-3 and v1 > 1e-3)
    blocks = hub.intersect(ring(48.6, 62.0, z_rest + 0.05, 12.0))
    g = min_distance(sp, blocks)
    _row(rows, "SPN-02", "spanner to the hub's blocks (tongues, lug posts, lugs) above its underside, outside r 48.6", g, ">= 0.20 (locating)", g >= 0.2 - 1e-3)
    ri = min_distance(cq.Edge.makeLine(V(0, 0, 4.0), V(0, 0, 8.0)), hub.intersect(ring(48.6, 62.0, 4.0, 8.0)))
    _row(rows, "SPN-02r", "hub's blocks from z 4 to 8 (above the flange cone): innermost radius measured (lug posts; ruling 56 moves them out to r 51.40: SPN-02 can only widen)", ri, "info", True)
    worst = 0.0
    for dz in (12.0, 9.0, 7.0, 5.0, 4.0, 3.0, 2.0, 1.0, 0.5, 0.2):
        worst = max(worst, common_volume(sp.translate(V(0, 0, dz)), hub))
    _row(rows, "SPN-03", "spanner lowered onto the hub from 12 above in 10 steps: overlap (mm3)", worst, "0", worst <= 1e-3)
    pl = _play(sp.translate(V(0, 0, 0.02)), blocks)
    _row(rows, "SPN-04", "spanner turned on the hub until a notch flank meets a block: counter-clockwise / clockwise (deg)", "%.2f / %.2f" % tuple(pl), "info (r4 about 0.5 each)", True)
    dome = _brep("M-D01_dome")
    if dome is not None:
        dd = min_distance(sp, dome)
        _row(rows, "SPN-05", "spanner to the printed dome M-D01 (rim's BREP)", dd, ">= 1.0", dd >= 1.0)
    else:
        rows.append("SPN-05: fdm/out/brep/M-D01_dome.brep missing: not run")
    S = P["spanner"]
    t, w = SPN["t"], S["handle"][0]
    F = T / S["hole"][1]
    s_h = F * (S["hole"][1] - SPN["body_r"]) / (t * w ** 2 / 6.0)
    _row(rows, "SPN-06", "handle 25 x %.1f bent in the bed plane at the ring (r %.0f) by %.0f N m pulled at r 130 (%.1f N): stress in the layers (MPa)" % (t, SPN["body_r"], T / 1000, F), s_h,
         "<= 20 (in plane)", s_h <= 20.0)
    ro1 = P["r4_joint"]["spanner"]["outer_r"][1]
    wr = SPN["body_r"] - ro1
    Fb = T / 55.0                                                               # all on ONE block (worst play), bearing at r 55
    wo = P["r4_joint"]["spanner"]["outer_w"][0] + SPN["outer_extra"]           # the printed key notch (23.4 deg)
    arm = ro1 * radians(wo) / 2.0
    s_r = Fb * arm / (t * wr ** 2 / 6.0)
    _row(rows, "SPN-07", "band behind the key notch (%.1f deg) %.1f x %.1f, %.0f N m all on one block (%.0f N at r 55, lever %.1f): bending in the layers (MPa)" % (wo, wr, t, T / 1000, Fb, arm), s_r,
         "<= 20 (in plane)", s_r <= 20.0)
    kt = 1.7                                                                    # R1.0 corner in a 10.7 band (est., notch charts: r/d about 0.1)
    _row(rows, "SPN-07k", "the same at the R1.0 notch corner with a stress concentration of %.1f (est.)" % kt, s_r * kt, "<= 20 (in plane)", s_r * kt <= 20.0)
    _row(rows, "SPN-08", "strain there (stress / E 3300)", "%.2f %%" % (100 * s_r / RULES["E"]), "<= 1.0 % in use", s_r / RULES["E"] <= RULES["strain_use"])
    hb = min(SPN["t"], 8.3 - z_rest) * 2.4                                    # the blocks stand to z 8.3
    _row(rows, "SPN-09", "bearing of a notch flank on one post's flank (%.0f mm2: plate height on the post x post depth 2.4), %.0f N (MPa)" % (hb, Fb), Fb / hb, "<= 20", Fb / hb <= 20.0)
    # [ruling 43] lower lid upside down on the spanner lying on the table: the table is the spanner's upper face (lid frame)
    z_tab = z_rest + SPN["t"]
    zmax = hub.BoundingBox().zmax
    _row(rows, "SPN-10", "lid upside down on the spanner on the table: hub's highest point (block tops z %.2f) to the table (spanner's face z %.2f)" % (zmax, z_tab),
         z_tab - zmax, ">= 0.30", z_tab - zmax >= 0.3 - 1e-6)
    # [C-tools-1] inside corners of the notches: the smallest round radius on the part between r 47 and 62
    from OCP.BRepAdaptor import BRepAdaptor_Surface
    rr = [f_ for f_ in sp.Faces() if f_.geomType() == "CYLINDER"]
    rs_ = []
    for f_ in rr:
        c_ = f_.Center()
        rad = BRepAdaptor_Surface(f_.wrapped).Cylinder().Radius()
        if rad < 5.0 and 47.0 < (c_.x ** 2 + c_.y ** 2) ** 0.5 < 62.0:
            rs_.append(rad)
    _row(rows, "SPN-11", "round faces in the notch corners (r 47 to 62): count, smallest radius", "%d, R%.2f" % (len(rs_), min(rs_) if rs_ else 0.0),
         "12, >= R0.5 (2.3)", len(rs_) >= 12 and min(rs_) >= 0.5 - 1e-6)
    rows.append("spanner rows: %.0f s" % (time.time() - t0))
    return rows


def key_rows(key, nut):
    rows = []
    t0 = time.time()
    K = KEY
    posts, pd = _hn_posts()
    near = compound([cylinder(pd / 2 + 0.6, -12.5, -9.0, *polar_xy(r_, a)) for r_, a in posts])
    v = common_volume(key, nut)
    _row(rows, "KEY-01", "key on the printed nut's posts (top face z %.1f): overlap (mm3)" % K["top"], v, "0", v <= 1e-3)
    gp = min_distance(key, nut.intersect(near))
    _row(rows, "KEY-02", "post dia %.1f in the key's hole dia %.1f: gap measured" % (pd, K["hole_d"]), gp, ">= 0.30 (free, hubnut hand-over 5.6)", gp >= 0.3 - 2e-3)
    gr = min_distance(key, nut.cut(near))
    _row(rows, "KEY-03", "key to the rest of the nut (roof, lip, spokes, lumps)", gr, ">= 0.30", gr >= 0.3 - 1e-3)
    dome = _brep("M-D01_dome")
    if dome is not None:
        dd = min_distance(key, dome)
        _row(rows, "KEY-04", "key (ring and 50 deg tongue) to the printed dome M-D01 (PLA tool on PLA dome: free class)", dd, ">= 0.30", dd >= 0.30)
    else:
        rows.append("KEY-04: fdm/out/brep/M-D01_dome.brep missing: not run")
    worst = 0.0
    for dz in (-8.0, -5.0, -3.0, -2.0, -1.0, -0.5, -0.2):
        worst = max(worst, common_volume(key.translate(V(0, 0, dz)), nut))
    _row(rows, "KEY-05", "key pushed up onto the posts from 8 below in 7 steps: overlap (mm3)", worst, "0", worst <= 1e-3)
    # the post ends measured on the nut solid (follow-up of 2 December: the nut of hubnut's follow-up, posts with a 0.4 foot chamfer)
    z_end = max(nut.intersect(cylinder(pd / 2 + 0.5, -20.0, -9.0, *polar_xy(r_, a))).BoundingBox().zmin for r_, a in posts)
    eng = K["top"] - z_end
    _row(rows, "KEY-06", "posts engaged in the key, key hanging (post end z %.2f measured, highest of six, to the key's top face; chamfers included)" % z_end, eng, ">= 1.5", eng >= 1.5 - 1e-6)
    lift = 0.0
    for _ in range(14):                                                         # key pressed home (ruling 43): how far until it touches the nut
        hi_ = lift + 1.0 / 2 ** _
        if common_volume(key.translate(V(0, 0, hi_)), nut) <= 1e-3:
            lift = hi_
    _row(rows, "KEY-06p", "key pressed home onto the nut (ruling 43): rise until it touches / posts engaged then", "%.2f / %.2f" % (lift, eng + lift), "info", True)
    # [C-tools-9, ruling 46] the posts' ends as printed, all six: section at the end (z end + 0.02) and 0.42 up; with the 0.4 x 45 foot
    # chamfer they read 4.24 / 5.00
    w0s, w1s = [], []
    for r_, a_ in posts:
        x_, y_ = polar_xy(r_, a_)
        b0 = nut.intersect(box(x_ - 4, x_ + 4, y_ - 4, y_ + 4, z_end + 0.01, z_end + 0.03)).BoundingBox()
        b1 = nut.intersect(box(x_ - 4, x_ + 4, y_ - 4, y_ + 4, z_end + 0.41, z_end + 0.43)).BoundingBox()
        w0s.append(min(b0.xlen, b0.ylen))
        w1s.append(min(b1.xlen, b1.ylen))
    ok_c = max(w0s) <= pd - 2 * CH + 0.06 + 0.02 and min(w1s) >= pd - 0.02
    _row(rows, "KEY-06c", "nut's six posts: plan size at the end (z %.2f) / 0.42 up, largest / smallest of six: 0.4 x 45 foot chamfer on the solid (ruling 46)" % (z_end + 0.02),
         "%.2f / %.2f" % (max(w0s), min(w1s)), "<= 4.30 / 5.00", ok_c)
    zf = z_end + CH                                                             # full dia 5.0 from here up
    full_h = (K["top"] - CH) - zf                                               # key's straight hole from its 0.4 entry chamfer down to zf
    full_p = full_h + lift
    r_p, a_p = posts[0]
    wf = K["r_flat"] - (r_p + K["hole_d"] / 2 + CH)                               # as drawn
    bar = rot(key, -a_p).intersect(box(r_p, r_p + 15.0, -0.02, 0.02, K["top"] - 0.06, K["top"] - 0.02)).BoundingBox()
    wm = bar.xlen                                                               # measured on the solid, 0.04 under the face
    _row(rows, "KEY-10", "wall outside a post hole at the key's top face, hole's 0.4 entry chamfer included: measured 0.04 under the face (drawn %.2f)" % wf, wm, ">= 0.90 (2.3)", wm >= 0.9 - 1e-3)
    pl = _play(key, nut.intersect(near))
    _row(rows, "KEY-07", "key turned on the posts until a hole meets a post: counter-clockwise / clockwise (deg)", "%.2f / %.2f" % tuple(pl), "info", True)
    T = TQ
    Lg = 45.0
    rg = K["r_flat"] + Lg * cos(radians(K["bend"]))
    F = T / rg
    s_t = F * Lg / (K["t"] * K["tongue_w"] ** 2 / 6.0)
    _row(rows, "KEY-08", "tongue 24 x 5.6, %.0f N m by a hand 45 along it (r %.0f, %.0f N), bending at its root; the tongue rises 50 deg in print: across layers (MPa)" % (T / 1000, rg, F),
         s_t, "<= 8 (across layers)", s_t <= 8.0)
    Fp = T / (2 * 58.0)
    s_b = Fp / (pd * full_p)
    _row(rows, "KEY-09", "%.0f N m on 2 of the 6 posts (play), key pressed home: bearing of a post in its straight hole over %.2f of full dia 5.0 (both chamfers off), %.0f N (MPa)" % (T / 1000, full_p, Fp),
         s_b, "<= 20", s_b <= 20.0)
    s_bh = Fp / (pd * full_h)
    _row(rows, "KEY-09h", "the same with the key hanging (not pressed home): %.2f of full dia engaged (MPa)" % full_h, s_bh, "<= 20", s_bh <= 20.0)
    rows.append("key rows: %.0f s" % (time.time() - t0))
    return rows


# ================================================================================================ main
def build_parts(only=None):
    parts = []
    if only in (None, "M-X10"):
        parts.append(block_part())
    if only in (None, "M-X20"):
        parts += ft_parts()
    if only in (None, "M-X06a"):
        p, z = spanner_part(_brep("M-H01_hub"))
        INFO["spanner_z"] = z
        parts.append(p)
    if only in (None, "M-X06b"):
        p, ta = key_part()
        INFO["tongue_a"] = ta
        parts.append(p)
    return parts


INFO = {}


def _fine_export():
    """The fit test's helical flanks need a finer STL than tools.export's default (0.01 / 0.1 rad): at the default the slicer
    reads the long facets of the lofted thread as flatter than 40 deg and wants support (hubnut found the same, its ruling 35).
    This wraps tools.export for THIS process and for M-X20a / M-X20b only (tools.py is not edited); the release must export
    those two at 0.005 / 0.03 too or copy this package's STL files."""
    import fdm.tools as T_
    if getattr(T_.export, "_tools", False):
        return
    base = T_.export

    def export(p, tol=0.01, ang=0.1):
        if p.pn in ("M-X20a", "M-X20b"):
            return base(p, 0.005, 0.03)
        return base(p, tol, ang)
    export._tools = True
    T_.export = export


def check_rows(parts):
    rows = []
    by = {p.pn: p for p in parts}
    if "M-X10" in by:
        rows += block_rows(by["M-X10"].body)
    if "M-X20a" in by:
        rows += ft_rows(by["M-X20a"].body, by["M-X20b"].body, by["M-X20c"].body)
    if "M-X06a" in by:
        rows += spanner_rows(by["M-X06a"].body, INFO["spanner_z"], _brep("M-H01_hub"))
    if "M-X06b" in by:
        rows += key_rows(by["M-X06b"].body, _brep("M-H02_clamp-nut"))
    return rows


if __name__ == "__main__":
    args = sys.argv[1:]
    only = args[args.index("--only") + 1] if "--only" in args else None
    t0 = time.time()
    parts = build_parts(only)
    print("built %d parts in %.0f s" % (len(parts), time.time() - t0), flush=True)
    _fine_export()
    rc = run_package("tools", parts, slicer="--fast" not in args)
    if "--nochecks" not in args:
        rows = check_rows(parts)
        bad = sum(1 for r_ in rows if r_.endswith("FAILED"))
        txt = "\ncheck rows of package tools (id, what is measured, value, limit, ok)\n" + "\n".join(rows) + "\ncheck rows: %d FAILED\n" % bad
        open(os.path.join(OUT, "tools_report.txt"), "a").write(txt)
        print(txt)
        rc = rc or (1 if bad else 0)
    print("total %.0f s" % (time.time() - t0))
    sys.exit(rc)
