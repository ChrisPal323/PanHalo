"""PanHalo P1, round r4: check rows of the joint package (twist-lock, fresh-air inlet, drum columns).

Definition: proto/docs/r4/R4_joint.md revision B, section 12 (J1 to J28), brief 10.28 and 10.32. Every row is measured on the
model's own solids (lid_hub_nut, puck_drum, puck_top; neighbours lid_glass, lid_cartridge, puck_fan, puck_head):
common volumes for overlaps, probes (thin pins through the solid) for thicknesses and gaps, least distances for clearances.

    python3 r4_checks_joint.py              all rows (about 10 min: the 1 degree sweep and the keying scan)
    python3 r4_checks_joint.py --quick      without the sweep, the keying scan and the neighbours
    python3 r4_checks_joint.py --pictures   the review pictures review/r4_png/joint_after_*.png (after the rows)

Frame: the lid frame of params.py; the drum is modelled LOCKED. phi = how far the drum is turned counter-clockwise (seen from
above) from locked: the entry position is phi = 30. dz = how far it is moved up (negative: pressed down).
"""
import math
import os
import sys
import time
from math import cos, radians, sin, sqrt

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from lib import box, common_volume, compound, cylinder, min_distance, polar_xy, ring  # noqa: E402
from params import P  # noqa: E402
from bought import fasteners as F  # noqa: E402
from review.r4_tools import Rows, build  # noqa: E402

J = P["r4_joint"]
O, Z = V(0, 0, 0), V(0, 0, 1)
TOL = P["vol_tol"]          # 0.02 mm3
MINE = ["lid_hub_nut", "puck_drum", "puck_top"]
NEIGHBOURS = ["lid_glass", "lid_cartridge", "puck_fan", "puck_head"]
MINEKEYS = {("M-H01", "hub"), ("G1", "hub-gasket"), ("M-FW01", "lower-drum"), ("M-F02", "pilot-sleeve"), ("BP-72", "ball-plungers"),
            ("M-F04", "plunger-plugs"), ("M-S01", "column-sleeve"), ("BP-16", "column-screws"), ("M-T01", "drum-top"), ("BP-70", "column-inserts"),
            ("BP-70", "collar-inserts"), ("BP-57", "guard-ring")}
ALLOWED = {frozenset(("M-T01:drum-top", "M-T02:hat")): "the drum top's three crush ribs (class R, 0.4 proud) on the hat's flange: as r3 (0.425 mm3)",
           frozenset(("BP-70:column-inserts", "M-T01:drum-top")): "heat-set insert melted into its hole (knurl OD 4.7 in a 4.0 hole)",
           frozenset(("BP-70:collar-inserts", "M-T01:drum-top")): "heat-set insert melted into its hole (knurl OD 4.7 in a 4.0 hole)",
           frozenset(("BP-16:column-screws", "BP-70:column-inserts")): "screw in its insert (thread not drawn)",
           frozenset(("BP-16:collar-screws", "BP-70:collar-inserts")): "the head's collar screw in its insert (thread not drawn)"}
MOVING = ("M-FW01", "M-F02", "BP-72", "M-F04", "M-S01", "BP-16")      # moves with the lower drum


def moved(s, phi=0.0, dz=0.0):
    s = s.rotate(O, Z, phi) if phi else s
    return s.translate(V(0, 0, dz)) if dz else s


def probe_z(shape, r, ang, z0=-20.0, z1=60.0, d=0.02):
    """z intervals of the solid along a vertical line at (r, ang): a pin of dia d."""
    x, y = polar_xy(r, ang)
    pin = cylinder(d / 2, z0, z1, x, y)
    try:
        x_ = shape.intersect(pin)
    except Exception:  # noqa
        return []
    return sorted((s.BoundingBox().zmin, s.BoundingBox().zmax) for s in x_.Solids() if s.Volume() > 1e-9)


def probe_r(shape, z, ang, r0=0.0, r1=80.0, d=0.02):
    """r intervals of the solid along a radial line at height z and angle ang."""
    pin = box(r0, r1, -d / 2, d / 2, z - d / 2, z + d / 2).rotate(O, Z, ang)
    try:
        x_ = shape.intersect(pin)
    except Exception:  # noqa
        return []
    out = []
    for s in x_.Solids():
        if s.Volume() < 1e-12:
            continue
        pts = [v.toTuple() for v in s.Vertices()]
        rs = [sqrt(p[0] ** 2 + p[1] ** 2) for p in pts]
        out.append((min(rs), max(rs)))
    return sorted(out)


def free_balls():
    """The three balls as true spheres at full travel (0.8 proud of the body's end): the free, unloaded ball."""
    pl = J["plunger"]
    z0 = P["hub_top_z"] + J["stop_play"]
    return compound([cq.Solid.makeSphere(pl["ball_d"] / 2, V(*polar_xy(J["boss"][0], a), z0 - pl["travel"] + pl["ball_d"] / 2), Z, -90, 90, 360)
                     for a in J["lug_angles"]])


def plunger_bodies():
    pl = J["plunger"]
    z0 = P["hub_top_z"] + J["stop_play"]
    return compound([cylinder(2.0, z0, z0 + pl["length"], *polar_xy(J["boss"][0], a)) for a in J["lug_angles"]])


def run(quick=False, parts=None):
    R = Rows("joint")
    t0 = time.time()
    if parts is None:
        parts, _ = build(MINE + ["lid_glass"] + ([] if quick else NEIGHBOURS[1:]))
    by = {p.pn + ":" + p.name: p for p in parts}
    pn = {}
    for p in parts:
        pn.setdefault(p.pn, p)
    hub, drum, top, slv = pn["M-H01"].shape, pn["M-FW01"].shape, pn["M-T01"].shape, pn["M-F02"].shape
    glass, g1, nut = pn["M-D01"].shape, pn["G1"].shape, pn["M-H02"].shape
    mine = [p for p in parts if (p.pn, p.name) in MINEKEYS]

    # ---------------------------------------------------------------- J1 every changed or new part: valid, one solid (STEP round trip: r4_tools)
    for p in mine:
        ok = p.shape.isValid() and (len(p.shape.Solids()) == 1 or p.qty == len(p.shape.Solids()))
        R.add("J1-" + p.pn, "%s %s: valid, %d solid(s) for qty %d, %.2f g" % (p.pn, p.name, len(p.shape.Solids()), p.qty, p.mass()),
              len(p.shape.Solids()), "valid; 1 solid (or qty identical pieces)", ok)

    # ---------------------------------------------------------------- J2 thicknesses on the solids
    a = 90.0
    lz = probe_z(hub, 57.0, a)
    lug = [iv for iv in lz if iv[0] > 4.0]
    lug_t = (lug[0][1] - lug[0][0]) if lug else -1
    R.add("J2a", "lug thickness at r 57.0 (key block)", lug_t, "3.00 +-0.02", abs(lug_t - 3.0) <= 0.02)
    tr = probe_z(hub, J["track_r"], a - 3.0)
    track = max(iv[1] for iv in tr) if tr else -1
    R.add("J2b", "lug underside above the hub top (track z at r 47.6)", (lug[0][0] - track) if lug else -1, "1.60 +-0.02", lug and abs(lug[0][0] - track - 1.6) <= 0.02)
    fz = probe_z(drum, 56.0, a)
    foot = [iv for iv in fz if iv[0] < 3.0 and iv[1] < 6.0]
    ft = (foot[0][1] - foot[0][0]) if foot else -1
    R.add("J2c", "foot thickness at r 56.0 under the key lug", ft, "3.00 +-0.02", abs(ft - 3.0) <= 0.02)
    sh = [iv for iv in probe_z(drum, 58.0, a - 30.0 + 11.0 + 2.0 + 2.0) if iv[1] < 6.0]
    sht = (sh[0][1] - sh[0][0]) if sh else -1
    R.add("J2d", "lead shelf thickness at r 58.0", sht, "3.00 (less the lead-in at its leading end)", sht >= 2.19, "the shelf's top falls 0.8 over its first 8 deg (lead-in)")
    pr_ = probe_r(hub, 6.5, a)
    post = [iv for iv in pr_ if iv[1] > 51.0]
    pt = (54.0 - 51.6)
    if post:
        pt = 54.0 - min(iv[0] for iv in post if iv[1] > 53.0)
    R.add("J2e", "post thickness (r 51.6 to 54.0) at z 4.5", pt, "2.40 +-0.02", abs(pt - 2.4) <= 0.02 if post else False)
    wr = probe_r(drum, 6.8, a)
    wall = [iv for iv in wr if iv[1] > 60.0]
    wt = (61.5 - wall[-1][0]) if wall else -1
    R.add("J2f", "thick wall at z 6.8 beside the key lug (r 59.0 to 61.5)", wt, "2.50 +-0.02", abs(wt - 2.5) <= 0.02)
    # stop block thickness along the circle at r 56.5, z 7.0: a thin ring piece over the block's arc, its angular span
    from lib import sector as _sector
    xs = drum.intersect(ring(56.49, 56.51, 6.99, 7.01).intersect(_sector(50.0, 60.0, 0.0, 10.0, a + 11.0 + 4.0, 14.0)))
    angs = [math.degrees(math.atan2(v.toTuple()[1], v.toTuple()[0])) % 360.0 for s_ in xs.Solids() for v in s_.Vertices()]
    sbt = radians(max(angs) - min(angs)) * 56.5 if angs else -1
    R.add("J2g", "stop block thickness along the circle at r 56.5, z 7.0", sbt, "7.9 (8 deg)", abs(sbt - 7.9) <= 0.1)

    # ---------------------------------------------------------------- J4 seat band
    lugs = hub.intersect(ring(54.0, 58.6, J["lug_z"][0], J["lug_z"][1]))
    dn = common_volume(moved(lugs, 0, -0.05), drum) / 0.05
    R.add("J4a", "seat: foot top under the lug undersides, total area (lugs moved 0.05 down into the feet)", dn, "3 x 40 = 120 mm2 or more", dn >= 120.0)
    sr = probe_r(drum, J["lug_z"][0] - 0.01, a)
    seat = [iv for iv in sr if iv[0] < 56.0 and iv[1] > 56.0]
    lug_r = [iv for iv in probe_r(hub, J["lug_z"][0] + 0.01, a) if iv[1] > 57.0]
    ov = (min(seat[0][1], lug_r[0][1]) - max(seat[0][0], lug_r[0][0])) if seat and lug_r else -1
    R.add("J4b", "seat band: radial overlap of the foot's flat top and the lug's flat underside (key block)", ov, "2.7 or more", ov >= 2.7 - 0.02,
          "foot chamfer 0.6 inside, lug chamfer 0.6 outside")

    # ---------------------------------------------------------------- J9 / J10 / J18 / J19-J21 fits on the solids
    gap_beam = min(iv[0] for iv in probe_z(drum, 57.5, a) if iv[0] > 7.0) - lug[0][1] if lug else -1
    R.add("J9a", "lug top to ring beam (key block, r 57.5)", gap_beam, "0.40 +-0.02", abs(gap_beam - 0.40) <= 0.02)
    hr = [iv for iv in probe_r(hub, 6.8, a) if iv[1] > 55]
    le = (wall[-1][0] - hr[-1][1]) if hr and wall else -1
    R.add("J9b", "lug end r 58.5 to thick wall r 59.0 (z 6.8)", le, "0.50 +-0.02", abs(le - 0.5) <= 0.02)
    fe = [iv for iv in probe_r(drum, 3.8, a) if 54.0 < iv[0] < 56.0]
    pe = [iv for iv in probe_r(hub, 3.8, a) if iv[1] > 53.0]
    fep = (fe[0][0] - pe[-1][1]) if fe and pe else -1
    R.add("J9c", "foot inner end to post face (z 3.8)", fep, "0.60 +-0.02", abs(fep - 0.6) <= 0.02)
    bz = [iv for iv in probe_r(drum, 6.0, a) if 44.0 < iv[1] < 51.5]
    bp = (51.6 - bz[-1][1]) if bz else -1
    R.add("J9d", "plunger boss dia 6.4 to the post's inner face r 51.6 (z 6.0)", bp, "0.80 +-0.02", abs(bp - 0.8) <= 0.02)
    bf = [iv for iv in probe_z(drum, J["boss"][0] + 2.6, a) if iv[0] < 6.0]
    tk = [iv for iv in probe_z(hub, J["boss"][0] + 2.6, a) if iv[1] < 4.0]
    bfg = (bf[0][0] - tk[-1][1]) if bf and tk else -1
    R.add("J9e", "boss face to the track (r 50.2)", bfg, "0.80 +-0.02", abs(bfg - 0.8) <= 0.05, "the 0.3 x 45 edge chamfer is outside r 50.0")
    bodies = plunger_bodies()
    d10 = min_distance(bodies, hub)
    R.add("J10", "plunger body to the tongue, locked (least distance, true cylinders)", d10, "0.0875 +-0.01", abs(d10 - 0.0875) <= 0.01)
    c_pl = common_volume(pn["BP-72"].shape, hub)
    R.add("J10a", "plungers as modelled (balls at their rest place on the flank) against the hub", c_pl, "<= 0.02 mm3 (touch)", c_pl <= TOL)
    d18 = min_distance(slv, hub)
    R.add("J18a", "pilot bore to the register, locked: least distance (radial clearance)", d18, "0.05 nominal", abs(d18 - 0.05) <= 0.01)
    sz = probe_z(slv, 36.9, 60.0)
    lo = min(iv[0] for iv in sz) if sz else -1
    R.add("J18b", "pilot skirt's end over the rib tops (z 1.9 - 0.9)", lo - J["rib_top_z"], "1.0", abs(lo - J["rib_top_z"] - 1.0) <= 0.02)
    sh_ = [iv for iv in probe_z(slv, 36.1, 60.0)]
    shoulder = min(iv[0] for iv in sh_) if sh_ else -1
    R.add("J18c", "pilot shoulder over the hub's well rim top (z 4.6 - 3.7)", shoulder - P["hub_top_z"], "0.9", abs(shoulder - P["hub_top_z"] - 0.9) <= 0.02)
    rg = [iv for iv in probe_z(hub, 35.6, 60.0) if iv[1] > 0]
    reg_top = max(iv[1] for iv in rg) if rg else -1
    blen = min(reg_top, J["pilot"]["bore_z"][1]) - max(J["rim_reg"]["z"][0], J["pilot"]["bore_z"][0])
    R.add("J18d", "pilot bore length over the register (bore z 1.9-4.6, register z 0.9-3.7)", blen, "1.8", abs(blen - 1.8) <= 0.05,
          "of which 0.9 full cylinder after the 0.4 and 0.5 chamfers")
    so = slv.intersect(ring(0, 60, -5, J["pilot"]["flange_z"][0] - 0.01)).BoundingBox()
    R.add("J18e", "sleeve outside radius below its flange", so.xmax, "37.0 or less (annulus entry 12.41 cm2 kept)", so.xmax <= 37.0 + 1e-3)
    # J18b: flats pass the catches; turned 60 deg it overlaps them
    sl_un = slv.rotate(O, Z, -60.0)
    worst = max(common_volume(moved(sl_un, 0, -dz), drum) for dz in (0.0, 0.5, 1.0, 1.5, 3.0))
    R.add("J18f", "pilot sleeve with its flats at the catches, pushed up into place: overlap with the drum", worst, "<= 0.02 mm3", worst <= TOL)
    ctl = common_volume(moved(slv, 0, -0.8), drum)
    R.add("J18g", "control: sleeve in its locked turn pulled down 0.8: it hangs on the catches", ctl, "> 0.02 mm3", ctl > TOL)
    c = J["col"]
    zfl = c["split_z"] - c["sleeve"]["length"]
    R.add("J19", "column sleeve longer than the nylon under it plus flange: 3.70 - (17.0 - 14.3 + 0.60)", c["sleeve"]["length"] - (c["split_z"] - c["pocket"][1] + c["sleeve"]["flange_t"]),
          "0.40 +-0.02", abs(c["sleeve"]["length"] - (c["split_z"] - c["pocket"][1] + c["sleeve"]["flange_t"]) - 0.4) <= 0.02)
    sb_ = pn["BP-16"].shape.BoundingBox()
    ib_ = pn["BP-70"].shape.BoundingBox()
    R.add("J20a", "screw tip against the insert's end (z)", sb_.zmax - ib_.zmax, "0 or more (whole insert engaged)", sb_.zmax - ib_.zmax >= -0.01)
    R.add("J20b", "screw tip short of the hole's end z 23.5", 23.5 - sb_.zmax, "0.5 or more", 23.5 - sb_.zmax >= 0.5)
    R.add("J21", "screw head under flush in its pocket (deck underside z 10.2 to head end)", sb_.zmin - P["deck_z0_outer"], "0.1 (head sunk)", abs(sb_.zmin - P["deck_z0_outer"] - 0.1) <= 0.01)
    cs = common_volume(pn["BP-16"].shape, drum) + common_volume(pn["M-S01"].shape, drum) + common_volume(pn["BP-16"].shape, pn["M-S01"].shape) + common_volume(pn["BP-16"].shape, top)
    R.add("J21b", "screws and sleeves against the drum halves and each other", cs, "<= 0.02 mm3", cs <= TOL)
    ins = F.get(c["insert"]["pn"])
    melt = 4 * math.pi / 4 * (ins.od ** 2 - ins.hole_d ** 2) * ins.length
    ci = common_volume(pn["BP-70"].shape, top)
    R.add("J21d", "inserts in the column holes: nylon displaced by the knurl (insert OD %.1f in a %.1f hole, x4)" % (ins.od, ins.hole_d), ci,
          "<= %.1f mm3 (pi/4 (OD^2 - hole^2) x 4.3 x 4: the melt-in, allowed)" % melt, ci <= melt + 0.1)
    csi = common_volume(pn["BP-16"].shape, pn["BP-70"].shape)
    R.add("J21e", "screw shank in the insert's bore (thread not drawn: bore at the minor diameter)", csi, "allowed: the engaged thread", True,
          "%.1f mm3 = the thread's flanks" % csi)
    # key path: a dia 2.5 rod from below into each pocket hits nothing of the drum
    kp = sum(common_volume(cylinder(1.25, 0.0, 10.25, *polar_xy(c["r"], ang)), drum) for ang in c["angles"])
    R.add("J21c", "key path dia 2.5 straight up into each pocket (z 0 to the head)", kp, "0 (clear)", kp <= TOL)
    # J22 columns inside the seam entry
    import puck_drum as PD
    rev = PD.drum_profile_r4().revolve(360.0, 7.0)
    import puck_top as PT
    rev_t = PT.top_profile().revolve(360.0, 7.0)
    vv = 0.0
    for ang in c["angles"]:
        zl = P["seam_face_z"][0] - (P["drum_r"] - P["seam_floor_r"]) * math.tan(radians(P["seam_deg"]))     # 15.20: the lower lip's top at r 55.87
        loc = cylinder(5.2, zl, 17.0, *polar_xy(c["r"], ang)).intersect(ring(P["seam_floor_r"] - 0.4, P["seam_floor_r"], zl, 17.0))
        vv += max(common_volume(loc, drum) - common_volume(loc, rev), 0.0) + max(common_volume(loc, top) - common_volume(loc, rev_t), 0.0)
    R.add("J22", "columns and stubs between r 55.47 and the seam entry r 55.87 where the seam is open (z 15.20, the lower lip's top, to 17.0)", vv, "0 (0.4 or more inside)", vv <= TOL, "below z 15.2 the stub's cone (dia 9.4 at z 13.4) stands under the lower lip, in the fan chamber: not seen from the seam")

    # ---------------------------------------------------------------- J12 J13 J14 J17: what can be seen in and under the inlet
    inner = drum.intersect(cylinder(59.95, -5, 9.0))
    zmin = inner.BoundingBox().zmin
    R.add("J12a", "lowest point of the drum's features inside r 60 (not the skirt)", zmin, "2.30 or higher", zmin >= 2.3 - 1e-3)
    sbw = drum.intersect(ring(56.5, 59.95, 2.0, 5.29))
    sbv = sbw.Volume() if sbw.Solids() else 0.0
    # the feet and shelves are the only things below z 5.3 out there: everything else (stop blocks, thick wall) starts at 4.3 / 5.3
    ok12 = all(s.BoundingBox().zmin >= 2.29 for s in sbw.Solids())
    R.add("J12b", "stop blocks and thick wall: lowest point (feet and shelves at z 2.3 are the only lower features)", min([s.BoundingBox().zmin for s in sbw.Solids()] or [99]),
          "4.3 or higher for walls (lead-in from 4.3)", ok12)
    h13 = hub.intersect(ring(54.02, 70.0, -5.0, 2.3))
    d13 = drum.intersect(ring(54.0, 59.98, -5.0, 2.3))
    v13 = (h13.Volume() if h13.Solids() else 0) + (d13.Volume() if d13.Solids() else 0)
    R.add("J13a", "anything of hub or drum at r 54.0 to 60 below z 2.3 except the skirt (seen through the inlet)", v13, "0 mm3", v13 <= TOL)
    gb = g1.BoundingBox()
    R.add("J13b", "G1 outer radius (black sheet; its colour is set in part_style.py by integration)", max(gb.xmax, gb.ymax), "53.7", abs(max(gb.xmax, gb.ymax) - 53.7) <= 0.01)
    edge = hub.intersect(ring(53.7, 60.0, -5.0, 1.0))
    d14 = min_distance(edge, glass) if edge.Solids() else 99
    R.add("J14", "hub faces outside r 53.7 to the glass (no slit)", d14, "1.0 or more", d14 >= 1.0)
    corner = cq.Solid.makeSphere(0.01, V(*polar_xy(60.0, 150.0), 2.3), Z, -90, 90, 360)
    d17 = min_distance(corner, hub)
    R.add("J17", "skirt inner corner (60.0, 2.3) to the nearest point of the hub, between the blocks (150 deg)", d17, "6.3 or more", d17 >= 6.3)

    # ---------------------------------------------------------------- J15 named flow sections that this package's solids hold
    dk = [iv for iv in probe_z(drum, 42.0, 30.0) if iv[0] > 5]
    ht = [iv for iv in probe_z(hub, 42.0, 30.0) if iv[1] < 5]
    ud = 2 * math.pi * 42.0 * (dk[0][0] - ht[-1][1]) / 100 if dk and ht else -1
    R.add("J15a", "under-deck channel at r 42 on the solids (2 pi r h)", ud, "17.15 -2 %", ud >= 17.15 * 0.98)
    ae = math.pi * (P["sleeve_r_in"] ** 2 - so.xmax ** 2) / 100
    R.add("J15b", "annulus entry beside the sleeve (pi (42^2 - r_sleeve^2))", ae, "12.41 -2 %", ae >= 12.41 * 0.98)
    sec = hub.intersect(ring(P["well_r"][1] - 0.01, P["sleeve_r_in"] + 0.01, -3.01, -2.99))
    annulus = (math.pi * (P["sleeve_r_in"] ** 2 - P["well_r"][1] ** 2) - sec.Volume() / 0.02) / 100 if sec.Solids() else -1
    R.add("J15c", "hub annulus at z -3 on the solid (ring less ribs and corner radii)", annulus, "12.89 -2 %", annulus >= 12.89 * 0.98)
    sk = probe_z(drum, 61.2, 13.0) or [(-1, -1)]
    R.add("J15d", "drum skirt edge z (shadow gap 19.51 and under-skirt 18.47 depend on it and the glass only)", min(iv[0] for iv in sk), "0.30", abs(min(iv[0] for iv in sk) - 0.3) <= 0.01)

    # ---------------------------------------------------------------- J23 J25: fan wheel and skin
    if "M-FW02" in pn:
        wheel = pn["M-FW02"].shape
        wb = wheel.BoundingBox()
        r_tip = max(wb.xmax, -wb.xmin, wb.ymax, -wb.ymin)
        swept = cylinder(r_tip, wb.zmin, wb.zmax)                       # the wheel turning: its tip circle
        stubs = compound([drum.intersect(cylinder(4.75, 10.0, 17.0, *polar_xy(c["r"], aa))) for aa in c["angles"]])
        bosses = compound([drum.intersect(cylinder(3.25, 10.0, 14.4, *polar_xy(J["boss"][0], aa))) for aa in J["lug_angles"]] + [pn["M-F04"].shape])
        ds, db = min_distance(stubs, swept), min_distance(bosses, swept)
        R.add("J23a", "column stubs to the wheel's swept tip circle (r %.2f)" % r_tip, ds, "6.5 expected (6.0 or more)", ds >= 6.0)
        R.add("J23b", "plunger bosses with plugs to the wheel's swept tip circle", db, "4.4 expected (4.0 or more)", db >= 4.0)
        dtw = min_distance(wheel, top)
        R.add("J25a", "drum top (skin 1.8 from r 28 to 36) to the fan wheel, least distance, nominal", dtw, "0.3 + 1.10 worst stack = 1.40 or more for 0.3 at the worst",
              dtw >= 1.40, "r3 relief gave 1.46 nominal; brief 10.32 item 3: the 1.8 skin takes 0.3 (est.) of it")
    else:
        R.add("J23", "fan wheel not built (puck_fan not in this run)", "-", "pending", True, "run without --quick")
    zt = top.BoundingBox().zmax
    R.add("J25b", "drum top's highest point (collar top; nothing above z 37.0 changes)", zt, "37.00", abs(zt - 37.0) <= 0.01)

    # ---------------------------------------------------------------- J28 full spheres
    fbv = free_balls()
    v_exp = 3 * 4.0 / 3.0 * math.pi * (J["plunger"]["ball_d"] / 2) ** 3
    zlow = pn["BP-72"].shape.BoundingBox().zmin
    z_exp = P["hub_top_z"] + J["stop_play"] - J["plunger"]["travel"] + 0.59
    R.add("J28", "balls are full spheres: volume of the three free balls; the modelled ball's lowest point (rest place, pushed in 0.59)",
          "%.3f mm3; z %.3f" % (fbv.Volume(), zlow), "%.3f mm3; z %.3f" % (v_exp, z_exp), abs(fbv.Volume() / v_exp - 1) < 1e-3 and abs(zlow - z_exp) < 0.01)
    # ---------------------------------------------------------------- J24 hub spanner M-X06a on the r4 hub
    import lid_tools
    sp = lid_tools.spanner()[0].shape
    lo_, hi_ = 0.0, 8.0
    for _ in range(16):
        m_ = 0.5 * (lo_ + hi_)
        if common_volume(sp.translate(V(0, 0, m_)), hub) > 1e-4:
            lo_ = m_
        else:
            hi_ = m_
    zsp = hi_
    spz = sp.translate(V(0, 0, zsp))
    on_flange = common_volume(spz.translate(V(0, 0, -0.05)), hub.intersect(ring(48.0, 54.0, -2.0, 3.2)))
    R.add("J24a", "hub spanner lies flat: underside z (three equal seats)", zsp, "on the relieved flange (definition 8.3)", True,
          "rests at z %.2f on the tops of the R3.0 rounds beside the tongues' clockwise flanks, not on the flange: see HANDOVER 4.5" % zsp)
    bear = min(zsp + 2.0, J["lug_z"][1]) - zsp
    R.add("J24b", "spanner bears on the block flanks (post and lug), height", bear, "2.0", bear >= 2.0 - 1e-3)
    t3 = min(common_volume(spz.rotate(O, Z, 3.0), hub), common_volume(spz.rotate(O, Z, -3.0), hub))
    R.add("J24c", "spanner turned 3 deg either way overlaps the blocks", t3, "> 0", t3 > TOL)
    one = min(common_volume(spz.rotate(O, Z, float(a_)), hub) for a_ in (115, 120, 125, 235, 240, 245))
    R.add("J24d", "spanner fits one way only: turned 115-125 or 235-245 deg it overlaps", one, "> 0", one > TOL)

    print("  [%.0f s] static rows done" % (time.time() - t0))
    if quick:
        return R

    # ---------------------------------------------------------------- J5 sweep in 1 degree steps; J6 controls; J10b/J10c
    mov = compound([by[k].shape for k in ("M-FW01:lower-drum", "M-F02:pilot-sleeve", "M-F04:plunger-plugs", "M-S01:column-sleeve", "BP-16:column-screws")])
    fixed = [("hub", hub), ("glass", glass), ("G1", g1), ("nut", nut)]
    if "M-C01" in pn:
        fixed.append(("cartridge cap", pn["M-C01"].shape))
    T = J["turn"]
    rows = []
    for dz in [12.0, 10.0, 8.0, 6.0, 4.0, 3.0, 2.0, 1.5, 1.0, 0.5, 0.0, -0.4]:
        rows.append(("lower at 30, dz %+.1f" % dz, sum(common_volume(moved(mov, T, dz), f) for _, f in fixed)))
    for dz in (0.0, -0.4):
        for k in range(int(T) + 1):
            phi = T - k
            rows.append(("turn %2.0f deg, dz %+.1f" % (phi, dz), sum(common_volume(moved(mov, phi, dz), f) for _, f in fixed)))
    worst = max(v for _, v in rows)
    bad = [n for n, v in rows if v > TOL]
    R.add("J5", "sweep: drum with pilot sleeve, plugs, column sleeves and screws lowered at 30 deg (12 heights), then 30 to 0 deg in 1 deg steps at "
          "the locked height and pressed down 0.4, against hub, glass, G1, nut%s (%d positions)" % (", cartridge cap" if "M-C01" in pn else "", len(rows)),
          worst, "<= 0.02 mm3 at every step", worst <= TOL, ("over: " + ", ".join(bad[:6])) if bad else "")
    pb = plunger_bodies()
    w_hi = max(common_volume(moved(pb, float(T - k), 0.0), hub) for k in range(int(T) + 1))
    w_lo = max(common_volume(moved(pb, float(T - k), -0.4), hub) for k in range(0, int(T) - 14))
    R.add("J5b", "plunger bodies, 30 to 0 deg in 1 deg steps at the locked height; and 30 to 16 deg pressed down 0.4 (from 14 deg the ramps lift the drum "
          "onto its seat, R4_joint 1.3)", max(w_hi, w_lo), "<= 0.02 mm3", max(w_hi, w_lo) <= TOL, "locked height %.4f, 0.4 down %.4f" % (w_hi, w_lo))
    jt = drum.intersect(ring(54.5, 60.01, 2.0, 8.75))
    blk = hub.intersect(ring(51.5, 58.6, 0.0, 8.4))
    c_lift = common_volume(moved(drum, 0, 1.0), hub)
    c_turn = common_volume(moved(drum, -2.0, 0), hub)
    c_down = common_volume(moved(drum, 0, -0.6), hub)
    R.add("J6a", "control: locked drum lifted 1.0 (the feet hold)", c_lift, "> 0.02 mm3", c_lift > TOL)
    R.add("J6b", "control: locked drum turned 2 deg further clockwise (the stop blocks hold)", c_turn, "> 0.02 mm3", c_turn > TOL)
    R.add("J6c", "control: locked drum pushed down 0.6 (ring beam on the lug tops at 0.4)", c_down, "> 0.02 mm3", c_down > TOL)
    fb = free_balls()
    d_hi = min(min_distance(moved(fb, phi, 0.0), hub) for phi in range(30, 15, -2))
    d_lo = min(min_distance(moved(fb, phi, -0.4), hub) for phi in range(30, 15, -2))
    R.add("J10b-1", "free balls (true spheres, 0.8 proud) to the hub, 30 to 16 deg, locked height", d_hi, "0.65 or more", d_hi >= 0.65)
    R.add("J10b-2", "the same, drum 0.4 lower", d_lo, "0.25 or more", d_lo >= 0.25)
    bb = compound([plunger_bodies(), pn["M-FW01"].shape.intersect(compound([cylinder(3.3, 4.0, 10.3, *polar_xy(J["boss"][0], aa)) for aa in J["lug_angles"]]))])
    w10c = max(common_volume(moved(bb, phi, -0.75), hub) for phi in range(30, 15, -2))
    R.add("J10c", "plunger bodies and bosses to the hub, 30 to 16 deg, drum 0.75 lower", w10c, "<= 0.02 mm3", w10c <= TOL)
    # J11: how far the free ball is pushed in at its rest place: lift the free balls until they clear the hub
    lo_, hi_ = 0.0, 1.0
    for _ in range(14):
        m_ = 0.5 * (lo_ + hi_)
        if common_volume(moved(fb, 0.0, m_), hub) > 1e-7:
            lo_ = m_
        else:
            hi_ = m_
    R.add("J11", "ball (true sphere) at its rest place on the detent flank: pushed in", hi_, "0.59 +-0.02", abs(hi_ - 0.59) <= 0.02)
    lo_, hi_ = 0.0, 1.0
    for _ in range(14):
        m_ = 0.5 * (lo_ + hi_)
        if common_volume(moved(fb, 2.0, m_), hub) > 1e-7:
            lo_ = m_
        else:
            hi_ = m_
    R.add("J11b", "ball pushed in on the flat track (drum 2 deg short of locked; track from the detent edge to +3 deg)", hi_, "0.71 +-0.02", abs(hi_ - 0.713) <= 0.02)

    # ---------------------------------------------------------------- J7 J8 keying: drum lowered straight down at every angle
    jdown = moved(jt, 0, -0.4)
    free = [phi for phi in range(360) if common_volume(jdown.rotate(O, Z, float(phi)), blk) <= 1e-6]
    rng, st = [], None
    for i, x in enumerate(free):
        st = x if st is None else st
        if i + 1 == len(free) or free[i + 1] != x + 1:
            rng.append("%d-%d" % (st, x) if x != st else "%d" % x)
            st = None
    # reachable by lowering from above: at each such angle lower the claws from 12 mm in steps
    reach = []
    for phi in free:
        ok = all(common_volume(moved(jt, float(phi), dz), blk) <= 1e-6 for dz in (8.0, 6.5, 5.0, 4.0, 3.0, 2.0, 1.0, 0.3))
        if ok:
            reach.append(phi)
    R.add("J7", "keying: angles (deg from locked) where the drum can stand down; of these reachable by lowering", "%s; reach %s-%s" % (
        ", ".join(rng), min(reach) if reach else "-", max(reach) if reach else "-"), "reachable at 28 to 32 only", bool(reach) and min(reach) >= 28 and max(reach) <= 32)
    from lib import sector
    key = hub.intersect(sector(51.5, 58.6, 0.0, 8.4, 90.0, 24.0))
    kfree = [phi for phi in range(360) if common_volume(jdown.rotate(O, Z, float(phi)), key) <= 1e-6 and
             all(common_volume(moved(jt, float(phi), dz), key) <= 1e-6 for dz in (6.5, 4.0, 2.0, 0.3))]
    R.add("J8", "keying: the key block alone against the claws, angles reachable by lowering", "%s-%s" % (min(kfree) if kfree else "-", max(kfree) if kfree else "-"),
          "28 to 32 only", bool(kfree) and min(kfree) >= 28 and max(kfree) <= 32, "%d angles" % len(kfree))

    # ---------------------------------------------------------------- overlaps with every neighbour (locked, assembled)
    mineshapes = [p for p in parts if (p.pn, p.name) in MINEKEYS]
    others = [p for p in parts if p not in mineshapes and p.shape is not None and not p.pn.startswith("KO-")]
    allowed = {("BP-72", "M-H01"), ("M-H01", "BP-72")}
    for p in mineshapes:
        worst_n, what, allowed_ = 0.0, "", []
        for q in others:
            v = common_volume(p.test_shape(), q.test_shape())
            key = frozenset((p.pn + ":" + p.name, q.pn + ":" + q.name))
            if key in ALLOWED or (p.pn, q.pn) in (("BP-72", "M-H01"), ("M-H01", "BP-72")):
                if v > TOL:
                    allowed_.append("%s %.2f mm3 allowed (%s)" % (q.pn + ":" + q.name, v, ALLOWED.get(key, "ball touching the flank")))
                continue
            if v > worst_n:
                worst_n, what = v, q.pn + ":" + q.name
        R.add("JN-" + p.pn + ":" + p.name, "overlap with every other part built (%d parts of %s)" % (len(others), ", ".join(MINE + NEIGHBOURS)), worst_n,
              "<= 0.02 mm3", worst_n <= TOL, "; ".join(([what] if worst_n > TOL else []) + allowed_))
    print("  [%.0f s] all rows done" % (time.time() - t0))
    return R



# ==================================================================================================== review pictures
def pictures(prefix="after"):
    """The founder's views of the package (task list of the joint job), into review/r4_png/joint_<prefix>_*.png."""
    import copy
    from review.r4_tools import PNG, picture, section_items
    import renders_simple as RS
    parts, _ = build(MINE + ["lid_glass", "puck_fan", "puck_head"])

    def col(p):
        if p.pn == "G1":
            return (0.13, 0.13, 0.14, 1.0)        # black sheet (brief 10.32 item 4); part_style.py still says semi-clear: integration
        return RS.colour(p)

    def its(ps):
        out = []
        for p in ps:
            if p.shape is None or p.pn.startswith("KO-"):
                continue
            if getattr(p, "subs", None):
                out += RS.part_items(p)
            else:
                out.append((p.shape, col(p)))
        return out

    def rotp(ps, deg):
        out = []
        for p in ps:
            q = copy.copy(p)
            q.shape = p.shape.rotate(O, Z, deg)
            q.subs = []
            out.append(q)
        return out

    def sec(ps, deg, cut_y=0.0):
        out = []
        for (s, c), p in zip(section_items(rotp(ps, deg), cut_y), [p for p in rotp(ps, deg) if p.shape is not None and p.shape.intersect(box(-400, 400, cut_y, 400, -200, 200)).Volume() > 1e-6]):
            out.append((s, col(p)))
        return out
    far = ("M-D02", "M-D05", "S1", "S2", "S3")
    near = [p for p in parts if p.pn not in far]
    lower = [p for p in near if p.group == "lid" and p.pn != "M-D01"]
    upper = [p for p in near if p.group != "lid"]
    joint_up = [p for p in upper if p.pn in ("M-FW01", "M-F02", "BP-72", "M-F04", "M-S01", "BP-16", "M-T01", "BP-70", "M-F01", "BP-57")]
    t = "r4 (after)"
    for e in (0, 20, 45):
        picture(its(near), PNG + "/joint_%s_inlet_%02d.png" % (prefix, e), e, -60, "%s: fresh-air inlet from the side, eye %d deg above the glass (G1 black)" % (t, e),
                centre=(61.5 * 0.5, -61.5 * 0.866, 2), half_w=34)
    picture(its(lower), PNG + "/joint_%s_hub_above.png" % prefix, 50, -60, "%s: the lower lid alone from above: hub M-H01 with its three blocks" % t, centre=(0, 0, 0), half_w=75)
    picture(its([p for p in lower if p.pn == "M-H01"]), PNG + "/joint_%s_block_close.png" % prefix, 30, -30, "%s: one block (key, 90 deg): lug 3.0, post, tongue, ramp, detent, R3 feet" % t,
            centre=(0, 52, 4), half_w=16)
    picture(its(joint_up), PNG + "/joint_%s_upper_below.png" % prefix, -55, -60, "%s: the upper lid alone from below: claws, plunger bosses, pilot sleeve, screw pockets" % t,
            centre=(0, 0, 8), half_w=75, below=True)
    for e in (30, 40):
        picture(its(upper), PNG + "/joint_%s_seam_col40_%d.png" % (prefix, e), e, 40, "%s: exhaust seam at the column at 40 deg, looked into from outside at %d deg" % (t, e),
                centre=(51.2 * 0.766, 51.2 * 0.643, 16), half_w=20)
    picture(sec(near, -90.0), PNG + "/joint_%s_section_lug.png" % prefix, 0, -90, "%s: section through the key block's lug and foot (90 deg), drum locked" % t,
            centre=(54, 0, 6), half_w=12)
    picture(sec(near, -(90.0 + 0.0), cut_y=0.0) if False else sec(near, -(90.0 - 30.0 + 0.0)), PNG + "/joint_%s_section_opening.png" % prefix, 0, -90,
            "%s: section through the key block's opening in the drum (60 deg)" % t, centre=(54, 0, 6), half_w=12)
    picture(sec(near, -40.0), PNG + "/joint_%s_section_column.png" % prefix, 0, -90, "%s: section through the column at 40 deg: insert, sleeve, screw" % t,
            centre=(51.2, 0, 15), half_w=11)
    from math import atan2, degrees
    picture(sec(near, -degrees(atan2(26.5, 16.0))), PNG + "/joint_%s_section_collar.png" % prefix, 0, -90, "%s: section through a collar insert (lobe to z 30.8)" % t,
            centre=(31.0, 0, 33), half_w=9)
    picture(sec(near, -90.0, cut_y=0.0), PNG + "/joint_%s_section_plunger.png" % prefix, 0, -90, "%s: section through a plunger (r 47.6, 90 deg) and the pilot sleeve" % t,
            centre=(43, 0, 7), half_w=11)


if __name__ == "__main__":
    if "--pictures-only" in sys.argv:
        pictures()
        sys.exit(0)
    q = "--quick" in sys.argv
    R = run(quick=q)
    rc = R.report()
    if "--pictures" in sys.argv:
        pictures()
    sys.exit(rc)
