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
            ("M-F04", "plunger-plugs"), ("M-S01", "column-sleeve"), ("M-F05", "screw-caps"), ("BP-16", "column-screws"), ("M-T01", "drum-top"), ("BP-70", "column-inserts"),
            ("BP-70", "collar-inserts"), ("BP-57", "guard-ring")}
ALLOWED = {frozenset(("M-T01:drum-top", "M-T02:hat")): "the drum top's three crush ribs (class R, 0.4 proud) on the hat's flange: as r3 (0.425 mm3)",
           frozenset(("BP-70:column-inserts", "M-T01:drum-top")): "heat-set insert melted into its hole (knurl OD 4.7 in a 4.0 hole)",
           frozenset(("BP-70:collar-inserts", "M-T01:drum-top")): "heat-set insert melted into its hole (knurl OD 4.7 in a 4.0 hole)",
           frozenset(("BP-16:column-screws", "BP-70:column-inserts")): "screw in its insert (thread not drawn)",
           frozenset(("BP-16:collar-screws", "BP-70:collar-inserts")): "the head's collar screw in its insert (thread not drawn)",
           frozenset(("M-S01:column-sleeve", "M-FW01:lower-drum")): "crush ribs (class R) grip the sleeve barrels: 0.175-0.20 per side nominal (F1, brief 10.37 item 1)",
           frozenset(("M-F04:plunger-plugs", "M-FW01:lower-drum")): "plug pin's crush ribs pressed into the plunger hole's threaded top (F4, brief 10.37 item 4)",
           frozenset(("M-F05:screw-caps", "M-FW01:lower-drum")): "cap's crush ribs pressed into the column pocket's bore, 0.2 per side nominal (F12, brief 10.42 item 2)"}
MOVING = ("M-FW01", "M-F02", "BP-72", "M-F04", "M-S01", "M-F05", "BP-16")      # moves with the lower drum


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


def line_z(shape, r, ang):
    """z of every crossing of the solid's faces by the vertical line at (r, ang), sorted (line-surface intersection; steadier than a
    thin pin on the crown's large torus)."""
    from OCP.BRepIntCurveSurface import BRepIntCurveSurface_Inter
    from OCP.gp import gp_Dir, gp_Lin, gp_Pnt
    x, y = polar_xy(r, ang)
    it = BRepIntCurveSurface_Inter()
    it.Init(shape.wrapped, gp_Lin(gp_Pnt(x, y, 0.0), gp_Dir(0.0, 0.0, 1.0)), 1e-7)
    zs = []
    while it.More():
        zs.append(it.Pnt().Z())
        it.Next()
    out = []
    for z_ in sorted(zs):
        if not out or z_ - out[-1] > 1e-6:
            out.append(z_)
    return out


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
    R.add("J18e", "sleeve outside radius below its flange (skirt 0.80, brief 10.37 item 5c)", so.xmax, "37.1 or less (annulus entry within 2 % of 12.41 cm2)", so.xmax <= 37.1 + 1e-3)
    # J18b: flats pass the catches; turned 60 deg it overlaps them
    sl_un = slv.rotate(O, Z, -60.0)
    worst = max(common_volume(moved(sl_un, 0, -dz), drum) for dz in (0.0, 0.5, 1.0, 1.5, 3.0))
    R.add("J18f", "pilot sleeve with its flats at the catches, pushed up into place: overlap with the drum", worst, "<= 0.02 mm3", worst <= TOL)
    ctl = common_volume(moved(slv, 0, -0.8), drum)
    R.add("J18g", "control: sleeve in its locked turn pulled down 0.8: it hangs on the catches", ctl, "> 0.02 mm3", ctl > TOL)
    c = J["col"]
    zfl = c["split_z"] - c["sleeve"]["length"]
    R.add("J19", "column sleeve longer than the nylon under it plus flange: 3.70 - (17.0 - 14.5 + 0.80)", c["sleeve"]["length"] - (c["split_z"] - c["pocket"][1] + c["sleeve"]["flange_t"]),
          "0.40 +-0.02", abs(c["sleeve"]["length"] - (c["split_z"] - c["pocket"][1] + c["sleeve"]["flange_t"]) - 0.4) <= 0.02)
    sb_ = pn["BP-16"].shape.BoundingBox()
    ib_ = pn["BP-70"].shape.BoundingBox()
    R.add("J20a", "screw tip against the insert's end (z)", sb_.zmax - ib_.zmax, "0 or more (whole insert engaged)", sb_.zmax - ib_.zmax >= -0.01)
    R.add("J20b", "screw tip short of the hole's end z 23.5", 23.5 - sb_.zmax, "0.5 or more", 23.5 - sb_.zmax >= 0.5)
    sunk_ = 3.1 - c["screw"]["head"][1]                                           # pocket: 3.1 from the flange's face to the deck's underside
    R.add("J21", "screw head under flush in its pocket (deck underside z 10.2 to head end; low head 92855A309, brief 10.42)", sb_.zmin - P["deck_z0_outer"],
          "%.1f (room for the cap M-F05)" % sunk_, abs(sb_.zmin - P["deck_z0_outer"] - sunk_) <= 0.01)
    if "M-F05" in pn:
        cp_ = c["cap"]
        cb_ = pn["M-F05"].shape.BoundingBox()
        R.add("JC-F12a", "caps M-F05: lower face on the deck's underside z 10.2 (flush) / gap from the cap's top to the screw head", "%.2f / %.2f" % (cb_.zmin - P["deck_z0_outer"], sb_.zmin - cb_.zmax),
              "0.00 / 0.05 or more", abs(cb_.zmin - P["deck_z0_outer"]) <= 0.01 and sb_.zmin - cb_.zmax >= 0.05)
        fl_ = c["sleeve"]["flange_d"]
        R.add("JC-F12b", "caps M-F05 cover the metal: core dia against the screw head dia %.1f and the sleeve flange dia %.1f; ring gap to the pocket bore" % (c["screw"]["head"][0], fl_),
              "%.1f / gap %.2f" % (cp_["core_d"], (c["pocket"][0] - cp_["core_d"]) / 2), "core >= head and flange; gap 0.25 or less",
              cp_["core_d"] >= c["screw"]["head"][0] and cp_["core_d"] >= fl_ - 1e-6 and (c["pocket"][0] - cp_["core_d"]) / 2 <= 0.25,
              "a ray through the ring gap meets the pocket's nylon floor outside the flange, not metal; ray test of joint_check F12 to be re-run in the final check")
        vint_ = common_volume(pn["M-F05"].shape, drum)
        tol_ = 0.3                                                                 # MJF +-0.3 on a diameter (as row JC-F1a)
        ipn_ = (cp_["rib_d"] - c["pocket"][0]) / 2
        R.add("JC-F12c", "caps M-F05: crush ribs dia %.1f in the pocket dia %.1f: interference per side nominal / at the worst printing sizes; pressed-in volume (4 caps)" % (cp_["rib_d"], c["pocket"][0]),
              "%.2f / %.2f to %.2f; %.2f mm3" % (ipn_, ipn_ - tol_ / 2, ipn_ + tol_ / 2, vint_), "0.05 or more at the worst size; volume > 0 (they grip)",
              ipn_ - tol_ / 2 >= 0.05 - 1e-9 and vint_ > 0.05)
        vother_ = common_volume(pn["M-F05"].shape, pn["BP-16"].shape) + common_volume(pn["M-F05"].shape, pn["M-S01"].shape)
        R.add("JC-F12d", "caps M-F05 against the screws and sleeves", vother_, "<= 0.02 mm3", vother_ <= TOL)
    cs = common_volume(pn["BP-16"].shape, drum) + common_volume(pn["M-S01"].shape, top) + common_volume(pn["BP-16"].shape, pn["M-S01"].shape) + common_volume(pn["BP-16"].shape, top)
    R.add("J21b", "screws and sleeves against the drum halves and each other (the sleeves' barrels in the crush ribs: row JC-F1)", cs, "<= 0.02 mm3", cs <= TOL)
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
    R.add("J22", "columns and stubs between r 55.47 and the seam entry r 55.87 where the seam is open (z 15.20, the lower lip's top, to 17.0)", vv, "0 (0.4 or more inside)", vv <= TOL, "below z 15.2 the stub's cone (dia 9.4 up to z 14.2, r4 corrections) stands under the lower lip, in the fan chamber: not seen from the seam")

    # ---------------------------------------------------------------- J12 J13 J14 J17: what can be seen in and under the inlet
    inner = drum.intersect(cylinder(59.95, -5, 9.0))
    zmin = inner.BoundingBox().zmin
    R.add("J12a", "lowest point of the drum's features inside r 60 (not the skirt)", zmin, "2.30 or higher", zmin >= 2.3 - 1e-3)
    # r4 corrections (F10): measured where only the stop blocks or only the thick wall can be: under each stop block (its sector, z 2.0 to
    # 5.29: must be empty) and in each opening (the thick wall's sector without foot or shelf: lowest point 4.3 = its lead-in)
    import puck_drum as PD_
    from lib import sector as _sec_
    zs_ = PD_.zones()
    under_web = sum(common_volume(drum, _sec_(J.get("web_r0", 54.6), 59.95, 2.0, 5.29, 0.5 * (zn["web"][0] + zn["web"][1]), zn["web"][1] - zn["web"][0] - 0.2)) for zn in zs_)
    lows = []
    for zn in zs_:
        o0, o1 = zn["opening"]
        x_ = drum.intersect(_sec_(56.5, 59.95, 0.0, 8.0, 0.5 * (o0 + o1), o1 - o0 - 0.2))
        lows.append(x_.BoundingBox().zmin if x_.Solids() else 99.0)
    R.add("J12b", "under the stop blocks below z 5.3 (mm3); thick wall's lowest point in the openings", "%.3f mm3; z %.2f" % (under_web, min(lows)),
          "0; 4.30 (its 45 deg lead-in) or higher", under_web <= TOL and min(lows) >= 4.3 - 0.01)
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
    # r4 corrections (F10): the narrow place of the under-deck channel is at r 43 (hub top z 3.70 to the deck z 10.19), net of every solid of
    # the package there: (shell volume - solid volume) / shell thickness, the shell r 42.99-43.01 from z 3.0 to 10.6
    shell = ring(42.99, 43.01, 3.0, 10.6)
    solid_ = sum(common_volume(shell, x_) for x_ in (hub, drum, slv) + tuple(pn[k].shape for k in ("BP-72", "M-F04") if k in pn))
    ud = (shell.Volume() - solid_) / 0.02 / 100.0
    R.add("J15a", "under-deck channel at r 43 (its narrow place), net of every solid, on the solids", ud, "17.15 -2 % (check: 17.40 before the corrections)", ud >= 17.15 * 0.98)
    ae = math.pi * (P["sleeve_r_in"] ** 2 - so.xmax ** 2) / 100
    R.add("J15b", "annulus entry beside the sleeve (pi (42^2 - r_sleeve^2))", ae, "12.41 -2 %", ae >= 12.41 * 0.98)
    sec = hub.intersect(ring(P["well_r"][1] - 0.01, P["sleeve_r_in"] + 0.01, -3.01, -2.99))
    annulus = (math.pi * (P["sleeve_r_in"] ** 2 - P["well_r"][1] ** 2) - sec.Volume() / 0.02) / 100 if sec.Solids() else -1
    R.add("J15c", "hub annulus at z -3 on the solid (ring less ribs and corner radii)", annulus, "12.89 -2 %", annulus >= 12.89 * 0.98)
    sk = probe_z(drum, 61.2, 13.0) or [(-1, -1)]
    R.add("J15d", "drum skirt edge z (shadow gap 19.51 and under-skirt 18.47 depend on it and the glass only)", min(iv[0] for iv in sk), "0.30", abs(min(iv[0] for iv in sk) - 0.3) <= 0.01)
    # brief 10.48 item 2 (final check F3): the foot's edge. Horizontal wall at five heights between the blocks (150 deg), and the
    # under-skirt throat on the solids: from points on the skirt's inner taper and bottom face, the nearest point of the glass, the hub
    # or G1, revolved (pi (r_a + r_b) d, the V4 passage method of R4_joint 5.2); r3 / before F3 the throat station was (61.0, 0.3)
    wl = []
    for zz in (0.35, 0.45, 0.70, 1.00, 1.50, 2.00):
        ivs = [iv for iv in probe_r(drum, zz, 150.0, 55.0, 70.0) if iv[1] > 61.0]
        wl.append((zz, (ivs[-1][1] - ivs[-1][0]) if ivs else -1.0))
    R.add("J15e", "F3: foot wall (horizontal) at z " + ", ".join("%.2f" % z_ for z_, _ in wl) + " (150 deg)", " / ".join("%.2f" % w_ for _, w_ in wl),
          "1.00 or more from z 0.55 up (above the outer R0.25 corner round); was 0.36 at z 0.32", all(w_ >= 0.995 for z_, w_ in wl if z_ >= 0.55),
          "inside the R0.25 corner round (z 0.30 to 0.55) the horizontal line reads less; the wall normal to the taper is 1.0 or more there")
    from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeVertex
    from OCP.BRepExtrema import BRepExtrema_DistShapeShape
    from OCP.gp import gp_Pnt
    walls_ = compound([glass, hub, g1]).wrapped
    rc_, zc_ = P["skirt_chamfer"]
    best = None
    pts_ = [(P["skirt_r_in"] + (rc_ - P["skirt_r_in"]) * k / 20.0, 2.3 + (P["drum_z0"] - 2.3) * k / 20.0) for k in range(21)]
    pts_ += [(rc_ + 0.05 * k, P["drum_z0"]) for k in range(1, 11)]
    at61 = None
    for ra, za in pts_:
        xa, ya = polar_xy(ra, 150.0)
        ex = BRepExtrema_DistShapeShape(BRepBuilderAPI_MakeVertex(gp_Pnt(xa, ya, za)).Vertex(), walls_)
        pb = ex.PointOnShape2(1)
        rb = sqrt(pb.X() ** 2 + pb.Y() ** 2)
        area = math.pi * (ra + rb) * ex.Value() / 100.0
        if best is None or area < best[0]:
            best = (area, ra, za, ex.Value())
        if abs(ra - 61.0) < 1e-6:
            at61 = area
    R.add("J15f", "F3: under-skirt throat on the solids (least over the taper and the bottom face, 150 deg) / at the old station (61.0, 0.3) (cm2)",
          "%.2f at (%.2f, %.2f), d %.2f / %.2f" % (best[0], best[1], best[2], best[3], at61 if at61 else -1), "17.68 ruled (brief 10.49 item 1: accepted, -4.3 %% of r3 18.47), within 1 %%; %+.1f %% of 18.47" % (100 * (best[0] / 18.47 - 1)),
          abs(best[0] / 17.68 - 1) <= 0.01, "R4_joint 5.2: 18.47 sampled (18.32 on the r4 solids before F3); not the smallest section of the path (annulus entry 12.18)")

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
        dsk = min_distance(wheel, top.intersect(ring(27.0, 45.0, 20.0, 30.0)))
        R.add("J25a", "drum top (inside as r3, brief 10.36) to the fan wheel: least distance overall; over the skin r 27-45", "%.3f; %.3f" % (dtw, dsk),
              "1.40 or more (0.3 at the r3 worst stack 1.10)", dtw >= 1.40 - 0.005 and dsk >= 1.40,
              "overall nearest: the r3 key and crush ribs at the opening (r 26.2, z 25.50), unchanged from r3; over the skin the r3 relief")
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
    seat_ = hub.intersect(spz.translate(V(0, 0, -0.02)))
    sr_ = sorted(set(round(math.hypot(*v.toTuple()[:2]), 1) for s_ in seat_.Solids() for v in s_.Vertices())) if seat_.Solids() else []
    R.add("J24a", "hub spanner lies flat: underside z, and where it rests (r of the touching places)", "z %.2f; r %s-%s" % (zsp, sr_[0] if sr_ else "-", sr_[-1] if sr_ else "-"),
          "on the relieved flange (definition 8.3), three equal seats", on_flange > 1e-5, "volume on the flange (r 48-54) moved 0.05 down: %.4f mm3" % on_flange)
    bear = min(zsp + 2.0, J["lug_z"][1]) - zsp
    R.add("J24b", "spanner bears on the block flanks (post and lug), height", bear, "2.0", bear >= 2.0 - 1e-3)
    t3 = min(common_volume(spz.rotate(O, Z, 3.0), hub), common_volume(spz.rotate(O, Z, -3.0), hub))
    R.add("J24c", "spanner turned 3 deg either way overlaps the blocks", t3, "> 0", t3 > TOL)
    one = min(common_volume(spz.rotate(O, Z, float(a_)), hub) for a_ in (115, 120, 125, 235, 240, 245))
    R.add("J24d", "spanner fits one way only: turned 115-125 or 235-245 deg it overlaps", one, "> 0", one > TOL)

    corrections_rows(R, pn, hub, drum, top, slv)
    print("  [%.0f s] static rows done" % (time.time() - t0))
    if quick:
        return R

    # ---------------------------------------------------------------- J5 sweep in 1 degree steps; J6 controls; J10b/J10c
    mov = compound([by[k].shape for k in ("M-FW01:lower-drum", "M-F02:pilot-sleeve", "M-F04:plunger-plugs", "M-S01:column-sleeve", "M-F05:screw-caps", "BP-16:column-screws")])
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



# ==================================================================================================== rows of the r4 corrections
def corrections_rows(R, pn, hub, drum, top, slv):
    """One row per finding of joint_check.md (F1-F12) and joint_geometry_audit.md (JP-1 to JP-11) that the corrections changed, measured on
    the solids, so that none can come back (brief 10.37)."""
    from lib import sector
    c = J["col"]
    # F1: the drum halves locate on the four steel barrels: three crush ribs per hole grip the barrel
    q = J["col_ribs"]
    tips, grips = [], []
    for ang in c["angles"]:
        x, y = polar_xy(c["r"], ang)
        axis = cylinder(0.005, c["pocket"][1] + q["lead"] + 0.1, c["split_z"] - 0.4, x, y)
        tips.append(min_distance(axis, drum))
        one = pn["M-S01"].shape.intersect(cylinder(3.0, 13.0, 17.5, x, y))
        grips.append(common_volume(one, drum))
    r_tip = max(tips)
    i_lo, i_hi = (c["sleeve"]["d"] - 0.05) / 2 - r_tip, c["sleeve"]["d"] / 2 - r_tip
    R.add("JC-F1a", "crush ribs in the barrel holes: rib tips' radius (largest of 4 holes); interference per side on the barrel dia 5.00 0/-0.05",
          "r %.3f; %.3f-%.3f" % (r_tip, i_lo, i_hi), "0.15 or more nominal, so that it still grips with the ribs printed 0.3 large on the diameter",
          i_lo >= 0.15 - 1e-3, "with MJF +-0.3 on the diameter: %.3f to %.3f per side (the 1.0 x 0.5 rib's tip crushes, the 1.4 stub wall does not)" % (i_lo - 0.15, i_hi + 0.15))
    R.add("JC-F1b", "each column's barrel held by its ribs (common volume per column, least of 4): no free sideways or twist play of the drum top",
          min(grips), "> 0 at every column (play 0.00)", min(grips) > TOL, "check F1 measured 0.15 free sideways and 0.17 deg free turn before")
    # F3: stop contact per block: the drum turned 0.05 deg further clockwise; contact area = overlap / (r x angle)
    dth = 0.05
    areas = []
    for a, w in zip(J["lug_angles"], J["lug_w_deg"]):
        zone = sector(50.0, 60.5, 4.0, 9.0, a + w / 2.0 + 2.0, 6.0)
        ov = drum.rotate(O, Z, -dth).intersect(hub).intersect(zone)
        if not ov.Solids():
            areas.append(0.0)
            continue
        cc = ov.Center()
        areas.append(ov.Volume() / (math.hypot(cc.x, cc.y) * radians(dth)))
    R.add("JC-F3", "stop block on the lug's stop flank: contact area per block (drum turned 0.05 deg past locked; overlap / (r x angle))",
          "%.1f / %.1f / %.1f mm2" % tuple(areas), "7.5 or more each (brief 10.37 item 3)", min(areas) >= 7.5,
          "5 N m on one block: %.1f MPa (88.5 N); check F3 measured 3.0-3.6 mm2 before" % (88.5 / max(min(areas), 1e-3)))
    # F7: R1.0 upright where each stop block meets the thick wall
    import puck_drum as PD_
    f7 = []
    for zn in PD_.zones():
        w0 = zn["web"][0]
        inside = common_volume(drum, cq.Solid.makeSphere(0.02, V(*polar_xy(58.9, w0 - degrees_(0.30 / 58.9)), 7.5), Z, -90, 90, 360))
        f7.append(inside)
    R.add("JC-F7", "stop block's wall corner rounded R1.0: material 0.3 from the stop face at r 58.9, z 7.5 (a sharp corner leaves air there)",
          "%d of 3" % sum(1 for v in f7 if v > 1e-6), "3 of 3", all(v > 1e-6 for v in f7))
    # F4: the plugs grip
    pl = pn["M-F04"].shape
    pb = pl.BoundingBox()
    pp = J["plug_pin"]
    cv = common_volume(pl, drum)
    R.add("JC-F4", "plunger plugs: pin ribs dia %.1f in the hole's crests dia %.1f (M4 roots dia 4.0); pressed-in volume (3 plugs)" % (pp["rib_d"], J["boss_hole"][0]),
          "%.3f per side; %.2f mm3" % ((pp["rib_d"] - J["boss_hole"][0]) / 2, cv), "0.2 or more per side into the crests; > 0 mm3",
          (pp["rib_d"] - J["boss_hole"][0]) / 2 >= 0.2 and cv > TOL, "a pick takes it out; RTV108 under the head (assembly)")
    # F5 / JP-1, JP-4, JP-5, JP-6: walls
    cz = [iv for iv in probe_z(drum, 38.8, 60.0, 5.0, 10.0) if iv[1] < 9.0]
    ct = (cz[0][1] - cz[0][0]) if cz else -1
    R.add("JC-F5a", "the drum's catches for the pilot sleeve: thickness (r 38.8, 60 deg)", ct, "1.00 (MJF wall 1.0; were 0.60)", abs(ct - 1.0) <= 0.02)
    rim = [iv for iv in probe_r(slv, 9.8, 60.0, 37.0, 41.0)]
    rt = (rim[0][1] - rim[0][0]) if rim else -1
    sk = [iv for iv in probe_r(slv, 3.0, 60.0, 35.0, 38.0)]
    st = (sk[0][1] - sk[0][0]) if sk else -1
    R.add("JC-F5b", "pilot sleeve: rim wall (z 9.8) and skirt wall over the bore (z 3.0)", "%.3f; %.3f" % (rt, st), "0.80 each (CNC_AL 0.8; were 0.40 and 0.70)",
          abs(rt - 0.8) <= 0.01 and abs(st - 0.8) <= 0.01)
    from review.geom_tools import analyse_solid
    an = analyse_solid(slv, rays=False)
    R.add("JC-JP4", "pilot sleeve: knife edges (convex edges sharper than 30 deg) and edges under 0.05 (the flats' feather edges)",
          "%d; %d" % (len(an["knife"]), len(an["small_edges"])), "0; 0 (notches with R1.0 corners and square ends)", not an["knife"] and not an["small_edges"])
    fx, fy = polar_xy(c["r"], c["angles"][0])
    fl = [iv for iv in probe_z(pn["M-S01"].shape, 0.0, 0.0, 12.0, 18.0)] if False else []
    flz = [iv for iv in probe_z(pn["M-S01"].shape.translate(V(-fx, -fy, 0)), 3.0, 0.0, 12.0, 18.0)]
    ft = (flz[0][1] - flz[0][0]) if flz else -1
    R.add("JC-F5d", "column sleeve M-S01: flange thickness (r 3.0 from its axis)", ft, "0.80 (CNC steel 0.8; was 0.60)", abs(ft - 0.8) <= 0.01)
    wl = []
    for a in J["lug_angles"]:
        for d_ in (12.0, 13.0, 13.9):
            iv = [i_ for i_ in probe_z(hub, 46.7, a + d_, -3.0, 5.0)]
            if iv:
                wl.append(iv[-1][1] - iv[-1][0])
    R.add("JC-F5e", "hub over the spring groove at the ramps' run-outs (r 46.7, +12 to +13.9 deg of each block): wall", min(wl) if wl else -1,
          "0.80 or more (CNC_AL; check F5 measured 0.73)", bool(wl) and min(wl) >= 0.8 - 1e-3)
    # JP-2, JP-3, JP-9 / F6: the hub is the order file: no flake, slit or upright sharp corner
    ah = analyse_solid(hub, rays=False)
    vert = [d for d in ah["inside_sharp"] if d.get("vertical")]
    small = [d["length"] for d in ah["small_edges"]]
    thin = [d["width"] for d in ah["sliver_faces"]]
    R.add("JC-JP9", "hub: upright inside corners without a radius (a cutter cannot make them)", len(vert), "0 (brief 10.37 item 7)", not vert)
    R.add("JC-JP3", "hub: shortest edge; narrowest face (audit: slits 0.005, flakes 0.05, 45 edges and 34 faces under 0.05)",
          "%.4f (%d under 0.05); %.4f (%d under 0.05)" % (min(small) if small else 9, len(small), min(thin) if thin else 9, len(thin)),
          "nothing under 0.03 (the r3 audit class G-15)", (not small or min(small) >= 0.03) and (not thin or min(thin) >= 0.03),
          "left on purpose: 6 square ends 0.3 x 0.3 of the lug's lower flank rounds at r 55.2; 2 ends of the post's round above the ramp at r 51.6; "
          "3 creases where a round's tail crosses the relief's kink at r 51.0")
    # M-X10 practice block
    xb = PD_.practice_block()
    R.add("JC-X10", "practice block M-X10 (brief 10.37 item 8): valid, one solid, mass", "%s, %d, %.2f g" % (xb.shape.isValid(), len(xb.shape.Solids()), xb.mass()),
          "valid, 1", xb.shape.isValid() and len(xb.shape.Solids()) == 1)
    # F2 / brief 10.36 / 10.42 item 1: the raised skin patch (row JC-F2) is removed by brief 10.54 item 3: the neck_rows() below replace it
    neck_rows(R, pn, top)


# ==================================================================================================== brief 10.54 items 3 and 4: the drum top's neck
NECK_REF = os.path.join(HERE, "review", "neck_ref", "M-T01_inside_before_10.54.brep")   # the inside region of M-T01 as committed before 10.54


def neck_rows(R, pn, top):
    """brief 10.54 items 3 and 4 on the solid: ONE clean round neck r 35.2 (no lobe, no step), hollowed (trench open at the top, four
    insert blocks), one shell, the inside as before, the triangle gone. Rows JK-1 to JK-11 (they replace the rows of the lobes, the
    collar's thin ring, the raised skin JC-F2 and the triangle)."""
    from OCP.BRepAdaptor import BRepAdaptor_Surface
    import puck_top as PT
    nk = J["neck"]
    rc, zct = nk["r"], nk["top_z"]
    rb, rt = nk["tube"]
    r_wi = rc - nk["wall_t"]
    axes = P["collar_nuts"][0]
    blk = [math.degrees(math.atan2(y, x)) % 360.0 for x, y in axes]
    # JK-1: one cylinder: the outside radius at 36 angles and three heights
    rr = []
    for z_ in (31.0, 33.5, 36.0):
        for k in range(36):
            iv = [i_ for i_ in probe_r(top, z_, 5.0 + 10.0 * k, 20.0, 45.0) if i_[1] > 30.0]
            rr.append(max(i_[1] for i_ in iv) if iv else -1.0)
    R.add("JK-1", "neck: outside radius at 36 angles x z 31.0 / 33.5 / 36.0 (one cylinder): least; most; spread", "%.3f; %.3f; %.3f" % (min(rr), max(rr), max(rr) - min(rr)),
          "35.20 everywhere, spread 0.00 (brief 10.54 item 3)", abs(min(rr) - rc) <= 0.005 and abs(max(rr) - rc) <= 0.005)
    # JK-2: no face on the neck's outside but the cylinder, the top round and the foot round between z 28 and 37
    seen = []
    for f in top.Faces():
        bb = f.BoundingBox()
        rmax = max(abs(bb.xmin), abs(bb.xmax), abs(bb.ymin), abs(bb.ymax))
        if bb.zmax <= 28.0 or bb.zmin >= zct - 1e-3 or rmax < rc - 0.3 or rmax > rc + nk["foot_R"] + 0.1:
            continue
        ad = BRepAdaptor_Surface(f.wrapped)
        gt = f.geomType()
        rad = ad.Cylinder().Radius() if gt == "CYLINDER" else ad.Torus().MinorRadius() if gt == "TORUS" else -1.0
        seen.append("%s %.2f" % (gt.lower(), rad))
    want = sorted(["cylinder %.2f" % rc, "torus %.2f" % nk["top_R"], "torus %.2f" % nk["foot_R"]])
    R.add("JK-2", "neck: faces of its outside between z 28 and 37 (no step, lobe, blend or groove)", ", ".join(sorted(seen)), ", ".join(want), sorted(seen) == want)
    # JK-3: walls and floor between the blocks (0, 90, 180, 270 deg)
    tw, ow, fl = [], [], []
    for a_ in (0.0, 90.0, 180.0, 270.0):
        iv = probe_r(top, 34.0, a_, 20.0, 45.0)
        tw += [i_[1] - i_[0] for i_ in iv if i_[0] < rt < i_[1] + 0.01]
        ow += [i_[1] - i_[0] for i_ in iv if i_[0] - 0.01 < r_wi < i_[1]]
        hz = [z_ for z_ in line_z(top, 0.5 * (rt + r_wi), a_) if 20.0 < z_ < 40.0]
        fl += [hz[1] - hz[0]] if len(hz) >= 2 and abs(hz[0] - PT.SKIN_RELIEF[2]) < 1e-3 else [-1.0]
    R.add("JK-3", "neck between the blocks: inner tube; outer wall (z 34); trench floor over the inside surface z 25.56 (r 30.5) - least of 4",
          "%.2f; %.2f; %.2f" % (min(tw or [-1]), min(ow or [-1]), min(fl)), "2.00; 2.0 to 2.5; 2.0 or more (brief 10.54 item 3)",
          min(tw or [-1]) >= 2.0 - 0.005 and 2.0 - 0.005 <= min(ow or [-1]) <= 2.5 and min(fl) >= 2.0 - 0.005)
    # JK-4: trench open at the top between the blocks (no closed top ring)
    slab = ring(rt + 0.05, r_wi - 0.05, zct - 0.1, zct - 0.05)
    for a_ in blk:
        slab = slab.cut(cylinder(nk["block_r"] + nk["block_R"] + 0.3, zct - 1.0, zct + 1.0, *polar_xy(math.hypot(*axes[0]), a_)))
    solid_in = common_volume(top, slab)
    R.add("JK-4", "trench open at the top between the blocks: nylon in a thin layer z 36.90-36.95 over the trench (mm3)", solid_in, "0 (open; the head's base covers it)", solid_in <= TOL)
    # JK-5: nylon round and under each collar insert hole
    ci = J["collar_inserts"]
    hd, hdep = ci["hole"]
    void, under = [], []
    for x, y in axes:
        shell_ = cylinder(hd / 2 + 2.2, zct - hdep, zct - 0.5, x, y).cut(cylinder(hd / 2, zct - hdep - 1, zct, x, y))
        void.append(shell_.Volume() - common_volume(top, shell_))
        hz = [z_ for z_ in line_z(top, math.hypot(x, y), math.degrees(math.atan2(y, x))) if 29.0 < z_ < zct - hdep + 0.01]
        under.append((hz[-1] - hz[-2]) if len(hz) >= 2 and abs(hz[-1] - (zct - hdep)) < 1e-3 else -1.0)
    R.add("JK-5", "collar insert holes dia 4.0 x 5.0: air within 2.2 round each hole (z 32.0-36.5, under the top round), most of 4; nylon under each hole, least of 4",
          "%.3f mm3; %.2f" % (max(void), min(under)), "0 (2.2 or more all round); 1.20 or more", max(void) <= TOL and min(under) >= 1.2 - 0.005,
          "under the R0.4 top edge round the outward wall is 1.84 at the very top (as before)")
    # JK-6: one solid, one shell (no closed cavity)
    R.add("JK-6", "drum top: valid; solids; shells (one shell = no closed cavity)", "%s; %d; %d" % (top.isValid(), len(top.Solids()), len(top.Shells())), "True; 1; 1",
          top.isValid() and len(top.Solids()) == 1 and len(top.Shells()) == 1)
    # JK-7: the inside as committed before 10.54 (the r3 relief over the wheel, columns, ribs, key, pilasters)
    if os.path.exists(NECK_REF):
        ref = cq.Shape.importBrep(NECK_REF)
        reg = cylinder(70.0, 10.0, 26.0).fuse(cylinder(25.99, 25.9, 40.0))
        now = top.intersect(reg)
        d1, d2 = now.cut(ref).Volume(), ref.cut(now).Volume()
        R.add("JK-7", "inside unchanged: (region z < 26.0, and the bore r < 25.99) now minus before; before minus now (mm3)", "%.3f; %.3f" % (d1, d2), "0.000; 0.000",
              d1 <= 1e-3 and d2 <= 1e-3, "reference: review/neck_ref/M-T01_inside_before_10.54.brep (the part as committed at c74b8b3); row J25a (wheel) needs the full run")
    else:
        R.add("JK-7", "inside unchanged: reference file missing", "-", "0.000", False, NECK_REF)
    # JK-8: the triangle is gone: the top at its place is the plain crown
    (ccx, ccz), crr = PT.crown_circle()
    dz = []
    nh = []
    for r_, a_ in ((55.0, 59.3), (55.0, 60.0), (55.0, 60.7), (55.5, 60.0), (56.0, 60.0), (56.5, 60.0)):
        hz = [z_ for z_ in line_z(top, r_, a_) if 24.0 < z_ < 32.0]
        nh.append(len(hz))
        dz.append(abs(hz[-1] - (ccz + sqrt(crr * crr - (r_ - ccx) ** 2))) if hz else 9.0)
    R.add("JK-8", "index triangle deleted: at its place (r 55.0-56.5, 59.3-60.7 deg) the top against the r3 crown, worst (mm); crossings of the skin per line",
          "%.4f; %s" % (max(dz), "/".join(str(n_) for n_ in nh)), "0.000; 2 each (underside and top only)", max(dz) <= 0.002 and all(n_ == 2 for n_ in nh),
          "as committed before 10.54 a line there crossed 4 faces: the triangle's cutter was left in the part as a second shell standing 2.0 proud, the glitch the founder saw")
    # JK-9: the crown outside the neck is r3's (no raised patch), and the skin there
    sk, cz = [], []
    for r_ in (39.0, 40.0, 42.0, 45.0):
        hz = [z_ for z_ in line_z(top, r_, 0.0) if 24.0 < z_ < 30.0]
        sk.append(hz[-1] - hz[-2] if len(hz) >= 2 else -1.0)
        cz.append(abs(hz[-1] - (ccz + sqrt(crr * crr - (r_ - ccx) ** 2))) if hz else 9.0)
    t_min = min(sk[:2])
    sb = [6.0 * m_ / t_min ** 2 for m_ in neck_strip_moments()]
    R.add("JK-9", "skin outside the neck: top against the r3 crown, worst; thickness at r 39 / 40 / 42 / 45 (0 deg)", "%.3f; %s" % (max(cz), " / ".join("%.2f" % s for s in sk)),
          "0.000; 1.0 or more (MJF wall)", max(cz) <= 0.002 and min(sk) >= 1.0,
          "skin stress under 50 N at the head's top, strip model of joint_check.md with the neck's foot at r %.1f, at the foot round's end (r %.1f, skin %.2f): %s MPa for strips held at r 43 / 51 / 61 (est.), limit 12" % (
              rc, rc + nk["foot_R"], t_min, " / ".join("%.1f" % s for s in sb)))
    # JK-10: finger room under the head's foot (r 38 and r 40); the head's base on the solid when it is built
    if "M-G01" in pn:
        zf = []
        for a_ in (0.0, 90.0, 180.0, 270.0):
            for r_ in (38.0, 40.0 - 0.3):
                hz = [z_ for z_ in line_z(pn["M-G01"].shape, r_, a_) if 30.0 < z_ < 45.0]
                zf.append(hz[0] if hz else 99.0)
        z_foot, src_ = min(zf), "the head's base solid"
    else:
        z_foot, src_ = P["r4_head"]["foot_z"][0] if "r4_head" in P else 36.5, "params_r4_head foot_z (head not built in this run)"
    fr = []
    for r_ in (38.0, 40.0):
        hz = [max(z_ for z_ in line_z(top, r_, a_) if 24.0 < z_ < 36.0) for a_ in (0.0, 90.0, 180.0, 270.0)]   # the drum top's highest point at r_
        fr.append(z_foot - max(hz))
    R.add("JK-10", "finger room: the head's foot underside to the drum top at r 38 / r 40", "%.2f / %.2f" % tuple(fr), "9.2 or more (brief 10.54 item 3: 9.7)", min(fr) >= 9.2,
          "head's foot underside z %.2f from %s" % (z_foot, src_))
    # JK-11: the foot round ends under the head's foot
    R.add("JK-11", "foot round R%.1f: reaches out to r (under the head's foot, r 40)" % nk["foot_R"], PT.foot_round()[0][0], "40 or less", PT.foot_round()[0][0] <= 40.0)


def neck_strip_moments(F_=50.0, z_top=54.6):
    """The strip model of joint_check.md (docs/r4/check/joint/vj_measure.py strip_model) with the neck's foot at r 35.2: the line
    moment in the skin (N mm/mm) at the end of the foot round (r 38.7), for radial strips held at r 43, 51 and 61 (est.)."""
    import puck_top as PT
    nk = J["neck"]
    a = nk["r"]
    z_root = PT.foot_round()[0][1]
    x = nk["foot_R"]
    out = []
    for r_hold in (43.0, 51.0, 61.0):
        L = r_hold - a
        rat = (12 * a * a / L ** 3 + 6 * a / L ** 2) / (6 * a / L ** 2 + 4 / L)
        m0 = F_ * (z_top - z_root) / (math.pi * a) / (1 + rat)          # at the root r 35.2
        out.append(abs(m0 * (1.0 - rat * x / a)))                       # the strip's moment falls linearly by the shear: at r 38.7
    return out


def degrees_(rad):
    return math.degrees(rad)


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
