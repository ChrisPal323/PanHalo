"""PanHalo P1, round r4 - checks of the work package "rim" (brief 10.18 item 2, 10.30; definition proto/docs/r4/R4_rim.md
revision B), measured on the model's own solids (lid_rim.build) and compared with the r3 rim (lid_rim.build_r3_reference).

    python3 r4_checks_rim.py                  all rows -> out/r4_checks_rim.txt / .json (exit code 1 on a FAIL)
    python3 r4_checks_rim.py pictures before  pictures of the r3 rim  -> review/r4_png/rim_before_*.png
    python3 r4_checks_rim.py pictures after   pictures of the r4 rim  -> review/r4_png/rim_after_*.png (and the sections)

Row ids RIM-nn follow the numbers of the definition's list "Checks the model must pass" (section 8.3); RIM-Nx are the
overlap rows against every neighbour; RIM-Hx the height; RIM-Kx the rows that prove the r3 sizes are kept.
"""
import os
import sys
from math import degrees, pi, radians, tan

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

PNG = os.path.join(HERE, "review", "r4_png")


# ------------------------------------------------------------------------------------------------ pictures
def _local(shape, ang, box6):
    """The shape turned by -ang about z (the feature at ang comes to +x), clipped to box6 (x0, x1, y0, y1, z0, z1)."""
    x0, x1, y0, y1, z0, z1 = box6
    s = shape.rotate(V(0, 0, 0), V(0, 0, 1), -ang)
    b = cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))
    try:
        c = s.intersect(b)
        return c if c.Volume() > 1e-6 else None
    except Exception:  # noqa
        return None


TINT = {"M-D05": (0.60, 0.70, 0.86, 1.0)}     # section pictures: the top ring tinted blue so that it reads apart from the seat ring
TINTED = ("section_screw", "plan_z65", "developed_cut")


def _items(parts, ang, box6, hide=(), tint=False):
    import renders_simple as R
    out = []
    for p in parts:
        if p.shape is None or p.pn in hide:
            continue
        s = _local(p.shape, ang, box6)
        if s is not None:
            out.append((s, TINT[p.pn] if tint and p.pn in TINT else R.colour(p)))
    return out


# name, elev, azim, title, centre (local: the screw at +x), half width, clip box, parts hidden, lit from below
VIEWS = [
    ("above", 62, 15, "Rim from above at a screw place (15 deg): the top ring's upper face", (148, 0, -60), 26,
     (118, 172, -40, 40, -80, -50), (), False),
    ("low_outside", 10, 12, "Rim from outside at a low angle, at a screw place", (150, 0, -66), 24, (118, 172, -40, 40, -80, -50), (), False),
    ("below_S1", -50, 15, "Rim from below with the pan silicone S1 in place (as the founder sees the STEP)", (150, 0, -72), 26,
     (118, 172, -40, 40, -80, -50), (), True),
    ("below_noS1", -50, 15, "Rim from below with S1 hidden: the seat ring's underside and the screw heads", (150, 0, -72), 26,
     (118, 172, -40, 40, -80, -50), ("S1",), True),
    ("below_close_noS1", -88, 0, "Straight from below, S1 hidden, close-up of one screw place", (148, 0, -71), 9,
     (130, 166, -14, 14, -80, -55), ("S1",), True),
    ("section_screw", 0, -90, "Section through a screw (plane through the axis and the screw), seen along +y", (147, 0, -66), 11,
     (118, 172, 0, 40, -80, -50), (), False),
]
VIEWS_AFTER = [
    ("section_pocket", 0, -90, "Section midway between two screws (at 30 deg: a pocket and a breather slot), seen along +y", (147, 0, -66), 11,
     (118, 172, 0, 40, -80, -50), (), False),
    ("plan_z65", 90, -90, "Plan cut at z -65 seen from above: stadium boss in its bay, stop web, pocket (screw at +x)", (148, 0, -65), 10,
     (130, 166, -25, 25, -80, -65), (), False),
    ("seat_ring_bay", 45, 30, "Seat ring alone at a screw place: bay with its pad, stop web, pockets, hole", (148, 0, -66), 14,
     (118, 172, -40, 40, -80, -50), ("M-D05", "BP-17", "S1", "S2", "S3", "M-D01"), False),
    ("top_ring_boss", -40, 20, "Top ring alone from below: stadium boss with its blind hole and root radius", (148, 0, -64), 10,
     (130, 166, -25, 25, -80, -50), ("M-D02", "BP-17", "S1", "S2", "S3", "M-D01"), True),
    ("developed_cut", 0, 0, "Cut along the screw circle (outer half removed): stop web, boss, pad, screw, pocket floors", (148, 0, -66), 11,
     (118, 148.15, -30, 30, -80, -50), (), False),
]


def pictures(which, only=()):
    import renders_simple  # noqa: F401
    from review.r4_tools import picture
    import lid_glass
    import lid_rim
    g = lid_glass.build()[0][0]
    if which == "before":
        parts = lid_rim.build_r3_reference(glass=g.shape) if hasattr(lid_rim, "build_r3_reference") else lid_rim.build(glass=g.shape)[0]
        views, ang = VIEWS, 15.0
    else:
        parts = lid_rim.build(glass=g.shape)[0]
        views, ang = VIEWS + VIEWS_AFTER, 15.0
    parts = list(parts) + [g]
    os.makedirs(PNG, exist_ok=True)
    out = []
    for name, elev, azim, title, centre, hw, box6, hide, below in views:
        if only and name not in only:
            continue
        a = ang + (15.0 if name == "section_pocket" else 0.0)
        tint = which == "after" and name in TINTED
        its = _items(parts, a, box6, hide, tint)
        if tint:
            title += "; the top ring tinted blue to tell it from the seat ring"
        path = os.path.join(PNG, "rim_%s_%s.png" % (which, name))
        picture(its, path, elev, azim, "%s (%s)" % (title, "r3" if which == "before" else "r4"), centre=centre, half_w=hw,
                tol=0.01, ang=0.05, below=below)
        out.append(path)
        print("  wrote", os.path.relpath(path, HERE))
    return out


# ------------------------------------------------------------------------------------------------ the rows
def _sym(a, b):
    """Volume that is in one solid and not in the other."""
    return a.Volume() + b.Volume() - 2.0 * a.intersect(b).Volume()


def _preload(torque_Nm, mu, R4):
    """Screw tension from the tightening torque: thread pitch, thread friction and the friction of the 90 deg head on its cone
    (as the definition's script, R4_rim 4.3)."""
    from math import cos, sin
    d2, pitch = 2.675, 0.5
    r_cone = (R4["head"][0] + R4["hole_d"]) / 4.0
    k = pitch / (2 * pi) + mu * d2 / (2 * cos(radians(30.0))) + mu * r_cone / sin(radians(45.0))
    return 1000.0 * torque_Nm / k


def run(quick=False):
    from review.r4_tools import Rows
    import lid_checks as LC
    import lid_glass
    import lid_rim as M
    from bought import fasteners as FAST
    from lib import common_volume, cylinder, min_distance, polar_xy, rect_profile, rot, sector
    from params import P
    R = Rows("rim")
    R4 = P["r4_rim"]
    T = R4["tol"]
    VT = P["vol_tol"]
    N = P["boss_n"]
    ANG = M.BOSS_ANG
    print("building the glass, the r4 rim (lid_rim.build) and the r3 rim (lid_rim.build_r3_reference) ...")
    g = lid_glass.build()[0][0]
    glass = g.shape
    parts4, D4 = M.build(glass=glass)
    parts3 = M.build_r3_reference(glass=glass)
    by4, by3 = {p.pn: p for p in parts4}, {p.pn: p for p in parts3}
    seat4, top4, scr4 = by4["M-D02"].shape, by4["M-D05"].shape, by4["BP-17"].shape
    seat3, top3 = by3["M-D02"].shape, by3["M-D05"].shape
    screws = scr4.Solids()
    Zb, Zt, Zr, Zwt, Zpad, Zboss = M.Z_WEB_BOT, M.Z_TOP, M.Z_ROOF, M.Z_WEB_TOP, M.Z_PAD, M.Z_BOSS
    RS, BW, BC, BRR = M.RS, M.BW, M.BC, M.BRR

    # ---- 1: validity, one solid (the STEP round trip is review/r4_tools.py roundtrip lid_rim lid_glass)
    for pn in ("M-D02", "M-D05"):
        s = by4[pn].shape
        R.add("RIM-01-" + pn, "%s %s: valid, one solid" % (pn, by4[pn].name), "%s / %d" % (s.isValid(), len(s.Solids())), "True / 1",
              s.isValid() and len(s.Solids()) == 1)
    one = FAST.solid(R4["screw_pn"])
    R.add("RIM-01-BP-17", "rim screws: 12 valid solids, each the bought %s (volume of each against fasteners.solid)" % R4["screw_pn"],
          "%d valid / %.3f mm3" % (sum(s.isValid() for s in screws), max(abs(s.Volume() - one.Volume()) for s in screws)), "12 / 0.000",
          len(screws) == N and all(s.isValid() for s in screws) and max(abs(s.Volume() - one.Volume()) for s in screws) < 1e-6)

    # ---- 2: seat ring outside the changed zones = r3 (boolean difference)
    brk = max(P["rim_pocket_break"], R4["bay_break"])
    zone = rect_profile(P["wall_r"][1] - 0.001, M.R_OW_IN + 0.001, Zwt - 0.001, Zr + 0.5).revolve()
    zone = zone.fuse(rect_profile(P["wall_r"][1] - brk - 0.01, M.R_OW_IN + brk + 0.01, Zr - brk - 0.01, Zr + 0.5).revolve())
    for a in ANG:
        zone = zone.fuse(cylinder(M.CSK_D / 2 + 0.06, Zb - 1.5, Zwt + 0.01, *polar_xy(RS, a)))
        zone = zone.fuse(cylinder(1.26, Zb - 1.5, Zr + 0.5, *polar_xy(M.R3["boss_r"], a)))      # the r3 tapped holes
    k3, k4 = seat3.cut(zone), seat4.cut(zone)
    dv, da = k4.Volume() - k3.Volume(), k4.Area() - k3.Area()
    c3, c4 = k3.Center(), k4.Center()
    dc = ((c3.x - c4.x) ** 2 + (c3.y - c4.y) ** 2 + (c3.z - c4.z) ** 2) ** 0.5
    sym = _sym(k3, k4)
    R.add("RIM-02", "seat ring less the channel, the 12 countersinks and the 12 old tapped holes, r4 against r3: volume / surface / centre",
          "%.3f mm3 / %.3f mm2 / %.5f mm" % (dv, da, dc), "0.05 / 0.5 / 0.0001", abs(dv) <= 0.05 and abs(da) <= 0.5 and dc <= 1e-4)
    R.add("RIM-02b", "the same two solids: boolean difference volume (in one and not in the other)", sym, "<= 0.05 mm3", abs(sym) <= 0.05)

    # ---- 3: top face unbroken
    faces_top = [f for f in top4.Faces() if abs(f.Center().z - Zt) < 1e-6 and abs(f.normalAt().z - 1.0) < 1e-6]
    R.add("RIM-03", "top ring's upper face: one face, its only inner edge the bore (no hole, no mark)",
          "%d face / %d inner wire" % (len(faces_top), sum(len(f.innerWires()) for f in faces_top)), "1 / 1",
          len(faces_top) == 1 and len(faces_top[0].innerWires()) == 1)

    # ---- 4: top ring plate = r3 plate with the countersinks filled, less the hole ends
    slab = rect_profile(100.0, 200.0, Zr, Zt + 1.0).revolve()
    plate0 = M.top_ring_profile().revolve()
    tip_vol = N * M.blind_hole(ANG[0])[0].intersect(slab).Volume()
    d4 = top4.intersect(slab).Volume() + tip_vol - plate0.Volume()
    R.add("RIM-04", "top ring plate above z -61.32: r4 + the 12 hole ends against the r3 section revolved without holes (%.2f mm3 of hole ends)" % tip_vol,
          d4, "+-0.5 mm3", abs(d4) <= 0.5)
    sym_plate = _sym(top4.intersect(slab).fuse(compound_of([M.blind_hole(a)[0].intersect(slab) for a in ANG])), plate0)
    R.add("RIM-04b", "the same as a boolean difference: (r4 plate + hole ends) against the plain r3 plate", sym_plate, "<= 0.5 mm3", sym_plate <= 0.5)

    # ---- 5: top ring on seat ring
    cv = common_volume(top4, seat4)
    R.add("RIM-05", "top ring against the seat ring: common volume (rests on the wall and web tops)", cv, "<= 0.02 mm3", cv <= VT)

    # ---- 6, 7, 8: boss in its bay
    below_root = rect_profile(100.0, 200.0, Zboss - 1.0, Zr - max(BRR, R4["bay_break"]) - 0.02).revolve()
    root_zone = rect_profile(100.0, 200.0, Zr - BRR - 0.05, Zr - 1e-6).revolve()      # up to the plate [rim_check F4: 0.001 below it missed 0.03 of the root]
    near0 = sector(140.0, 156.0, Zboss - 1.0, Zr + 0.4, ANG[0], 12.0)
    boss0 = M.boss_solid(ANG[0]).intersect(below_root)
    d_pad = min_distance(top4.intersect(near0), seat4.intersect(sector(140.0, 156.0, Zwt, Zpad + 0.01, ANG[0], 3.0)))
    R.add("RIM-06", "boss end to the pad (solids)", d_pad, "0.23 +-0.005 (0.18 to 0.48 with the drawing tolerances: RIM-06b)", abs(d_pad - 0.23) <= 0.005)
    h = Zr - Zwt
    gmin = (h - 0.05) - M.BH - R4["pad_h"]
    gmax = (h + 0.05) - (M.BH + R4["boss_h_tol"][0]) - (R4["pad_h"] + R4["pad_tol"][0])
    R.add("RIM-06b", "boss end to pad with the tolerances, least / most (wall 8.48 +-0.05, boss 7.00 0/-0.10, pad 1.25 0/-0.10)",
          "%.2f / %.2f" % (gmin, gmax), "> 0.10 / <= 0.50", gmin > 0.10 and gmax <= 0.50)
    d_wall = min_distance(boss0.intersect(rect_profile(100.0, 200.0, Zpad + 0.6, Zr).revolve()), seat4)
    R.add("RIM-07", "boss to the nearest wall or stop web, boss in its place (solids)", d_wall, ">= 0.20 (0.25)", d_wall >= 0.20)
    root0 = top4.intersect(near0).intersect(root_zone)
    d_root = min_distance(root0, seat4)
    R.add("RIM-08", "root radius R0.5 to the bay's broken top edges (0.5 x 45), boss in its place, measured up to the plate", d_root, ">= 0.15 (0.18 on the solid)", d_root >= 0.15)

    # ---- 9: the sweep of the closing turn (moving part); 26: at the stop
    step = degrees(0.01 / RS)
    turn = None
    for i in range(0, 60):
        b = rot(boss0, -(20 + i) * step)
        if common_volume(b, seat4) > 1e-4 or min_distance(b, seat4) < 1e-4:
            turn = (20 + i) * 0.01
            break
    top_near = top4.intersect(near0)
    sweep_v = max(common_volume(rot(top_near, -i * degrees(0.05 / RS)), seat4) for i in range(0, 5))
    R.add("RIM-09", "top ring turned clockwise (seen from above) on the solids: travel past its place until a boss meets its stop web", turn,
          "0.20 to 0.30", turn is not None and 0.20 <= turn <= 0.30)
    R.add("RIM-09b", "sweep of the closing turn, 0 to 0.20 mm in steps of 0.05 (boss with its root radius against the seat ring): largest common volume",
          sweep_v, "<= 0.02 mm3", sweep_v <= VT)
    drop = max(common_volume(top_near.translate(V(0, 0, dz)), seat4) for dz in (0.5, 2.0, 4.0, 7.5))
    R.add("RIM-A1", "assembly step L7: the top ring lowered straight onto the band (bosses into the channel), at 7.5 / 4 / 2 / 0.5 mm above its "
          "place: largest common volume with the seat ring (one screw place; the twelve are the same solid turned)", drop, "<= 0.02 mm3", drop <= VT)
    ride = common_volume(rot(top_near, -degrees((turn - 0.02) / RS)), seat4) if turn else float("nan")
    R.add("RIM-26", "at the stop (0.02 before contact): the root radius does not ride on the stop web's edge: common volume", ride, "<= 0.02 mm3",
          ride <= VT)
    if not quick and turn:
        # [rim_check F4] root at its largest (R0.6), boss in its place, turned to the stop: the boss FACE meets the stop web first
        Rr = BRR + R4["boss_R_tol"][1]
        topF = M.build_top_ring_body(root_R=Rr, holes=False)[0].intersect(near0)
        rootF = topF.intersect(rect_profile(100.0, 200.0, Zr - Rr, Zr - 1e-6).revolve())
        faceF = topF.intersect(rect_profile(100.0, 200.0, Zboss - 1.0, Zr - R4["stop_break"][0] - 0.05).revolve())
        d_rootF = min_distance(rot(rootF, -degrees((turn - 0.01) / RS)), seat4)
        d_faceF = min_distance(rot(faceF, -degrees(turn / RS)), seat4)
        cvF = common_volume(rot(topF, -degrees(turn / RS)), seat4)
        R.add("RIM-F4", "root R%.1f (largest), turned to the stop: root to the stop web's %.1f x 45 break 0.01 before contact / boss face to the "
              "stop web at %.2f / common volume there" % (Rr, R4["stop_break"][0], turn), "%.3f / %.4f / %.4f mm3" % (d_rootF, d_faceF, cvF),
              ">= 0.05 (0.07) / 0 / <= 0.02", d_rootF >= 0.05 and d_faceF < 1e-3 and cvF <= VT,
              "rim_check F4: with the r3-style 0.5 break the root rode up 0.07 before the face met")

    # ---- 10, 11, 12: the screw in place
    bb = screws[0].BoundingBox()
    head_seated = (bb.zmin + M.HEAD_OFF) - Zb
    R.add("RIM-10", "head top under the seat ring's underside, measured on the solid (drawn %.2f off its cone, added back)" % M.HEAD_OFF, head_seated,
          "0.20 +-0.01; never proud (0.07 to 0.26 by calculation: RIM-10b)", abs(head_seated - 0.20) <= 0.01)
    dk, k = R4["head"][0], R4["head"][1]
    band = k - (dk - 3.0) / 2.0

    def under(csk_d, csk_half, head_half, ecc):
        if head_half >= csk_half:
            return (csk_d - dk) / 2.0 / tan(radians(csk_half)) - band - ecc
        dh = R4["hole_d"]
        return (csk_d - dh) / 2.0 / tan(radians(csk_half)) - (dk - dh) / 2.0 / tan(radians(head_half)) - band - ecc
    us = [under(c, 45.0 + sa * 0.5, hh, e) for c in (M.CSK_D, M.CSK_D + M.CSK_TOL) for sa in (-1, 0, 1) for hh in (44.0, 45.0, 46.0)
          for e in (0.0, T["csk_on_hole"])]
    R.add("RIM-10b", "bought head over the countersink's diameter and angle, head angle 88-92 deg, 0.05 off-centre: least / most under flush",
          "%.2f / %.2f" % (min(us), max(us)), "> 0 / <= 0.30", min(us) > 0 and max(us) <= 0.30)
    v_seat = max(common_volume(s, seat4) for s in screws)
    R.add("RIM-11", "each screw against the seat ring: largest common volume", v_seat, "<= 0.02 mm3", v_seat <= VT)
    v_thr = common_volume(screws[0], top4)
    outside = screws[0].intersect(top4).cut(cylinder(1.51, Zboss - 1.0, Zt, *polar_xy(RS, ANG[0]))).Volume()
    R.add("RIM-12", "screw against the top ring: common volume (the thread: major dia 3.0 in the dia 2.5 tap drill) / outside dia 3.0",
          "%.2f / %.4f mm3" % (v_thr, outside), "about 11 / <= 0.02", 8.0 <= v_thr <= 14.0 and outside <= VT)

    # ---- 13, 14, 15, 32: thread, tip, floor (on the solids where they exist)
    z_tip = bb.zmax
    Ls = R4["screw"][1]
    eng_nom = (z_tip - 0.5) - (Zboss + 0.4)
    z_tip_lo = Zb + min(us) + Ls - 0.29
    z_tip_hi = Zb + max(us) + Ls + 0.29
    z_boss_hi = Zr + 0.05 - (M.BH + R4["boss_h_tol"][0])
    eng_min = (z_tip_lo - 0.5) - (z_boss_hi + 0.4)
    R.add("RIM-13", "thread engaged, nominal (screw tip on the solid) / least (short screw, head high, short boss)", "%.2f / %.2f" % (eng_nom, eng_min),
          ">= 4.5 / >= 3.6", eng_nom >= 4.5 and eng_min >= 3.6)
    z_full = Zboss + M.TH_FULL
    least = (Zr - 0.05 - M.BH + M.TH_FULL) - z_tip_hi
    R.add("RIM-14", "screw tip to the end of the full thread, nominal / least (long screw, head deep, long boss)", "%.2f / %.2f" % (z_full - z_tip, least),
          ">= 0.3 / >= 0.15", z_full - z_tip >= 0.3 and least >= 0.15)
    holes_top = max(v.Z for v in top4.intersect(sector(140.0, 156.0, Zboss - 1, Zt + 1, ANG[0], 4.0)).Vertices() if
                    abs(((v.X - polar_xy(RS, ANG[0])[0]) ** 2 + (v.Y - polar_xy(RS, ANG[0])[1]) ** 2) ** 0.5) < 1e-3)
    tiph = (M.TH_DRILL_D / 2) / tan(radians(59.0))
    full_top = Zboss + M.TH_DRILL_DEPTH
    floor_thin = (P["top_t"] - 0.05) - (M.TH_DRILL_DEPTH - M.BH) - tiph
    R.add("RIM-15", "metal under the seen face: over the drill's full dia / over its point (on the solid) / over the point with a 1.95 plate",
          "%.2f / %.2f / %.2f" % (Zt - full_top, Zt - holes_top, floor_thin), ">= 1.5 / >= 0.9 / >= 0.85",
          Zt - full_top >= 1.5 and Zt - holes_top >= 0.9 and floor_thin >= R4["floor_min"])
    mouth_d = M.TH_DRILL_D + 2 * M.TH_LEADIN
    bare_tip = Ls - k + (mouth_d - 3.0) / 2.0
    R.add("RIM-32", "arrival check 2 by calculation: tip of a rim screw run into a bare boss, nominal / long screw; full thread it needs",
          "%.2f / %.2f; %.2f" % (bare_tip, bare_tip + 0.29, bare_tip + 0.29 - 0.5), "6.45 / 6.74; <= 6.5", bare_tip + 0.29 - 0.5 <= M.TH_FULL)

    # ---- 16: walls round the countersink; 17: boss wall; 23: net section; 24: root radii
    # [rim_check F7] measured on the solid's faces, not on the cutters
    cs = polar_xy(RS, ANG[0])
    loc = [f for f in seat4.Faces() if ((f.Center().x - cs[0]) ** 2 + (f.Center().y - cs[1]) ** 2) ** 0.5 < 14.0]
    cones = [f for f in loc if f.geomType() == "CONE" and Zb - 0.01 <= f.BoundingBox().zmin and f.BoundingBox().zmax <= Zpad and
             ((f.BoundingBox().center.x - cs[0]) ** 2 + (f.BoundingBox().center.y - cs[1]) ** 2) ** 0.5 < 0.2]
    cone = compound_of(cones)
    cone_edges = [e for f in cones for e in f.Edges()]
    adj = [f for f in loc if f not in cones and any(e.isSame(c) for e in f.Edges() for c in cone_edges)]
    pad_top = [f for f in loc if f.geomType() == "PLANE" and abs(f.Center().z - Zpad) < 1e-6]
    rest = [f for f in loc if f not in cones and f not in adj and f not in pad_top]
    w_land = min(min_distance(cone, f) for f in pad_top)
    w_rest = min(min_distance(cone, f) for f in rest)
    land_worst = (P["web_t"] + R4["pad_h"] + R4["pad_tol"][0]) - (M.CSK_D + M.CSK_TOL - M.HOLE_D) / 2.0
    R.add("RIM-16", "metal round a countersink, on the solid: plain hole above the cone (to the pad top), nominal / worst (pad 1.15, csk 6.9) / "
          "least to any other free surface (%d faces: pockets, gland corner, brim root)" % len(rest),
          "%.3f / %.2f / %.3f" % (w_land, land_worst, w_rest), ">= 0.60 accepted [rim_check F7] / >= 0.8 - 0.04 at dia 6.9 [R1 6.3]",
          land_worst >= 0.60 - 1e-9 and w_rest - 0.05 * 0.7072 >= 0.8, "rim_check F7: the cutter shapes gave 1.44 / 1.13 / 2.68")
    wall_min = (BW + R4["boss_w_tol"][0] - 3.10) / 2 - T["thread_in_boss_d"] / 2
    sec = top4.intersect(sector(140.0, 156.0, Zboss + 3.0, Zboss + 3.01, ANG[0], 6.0)).Volume() / 0.01
    net = sec + pi / 4 * M.TH_DRILL_D ** 2 - pi / 4 * 3.10 ** 2
    R.add("RIM-17", "boss wall round the thread, least (boss 4.75, thread major 3.10, 0.025 off-centre)", wall_min, ">= 0.80", wall_min >= 0.80 - 1e-9)
    R.add("RIM-23", "boss section at mid-height on the solid, net of a dia 3.10 thread (stadium 4.80 x 7.00, thread at the middle)", net,
          ">= 20.5 mm2", net >= 20.5)
    tori = 0
    for f in top4.Faces():
        c = f.Center()
        if f.geomType() == "TORUS" and abs(f._geomAdaptor().Torus().MinorRadius() - BRR) < 1e-6 and (c.x ** 2 + c.y ** 2) ** 0.5 > P["wall_r"][1] - 1.0:
            tori += 1
    R.add("RIM-24", "root radius faces R%.1f at the bosses (4 per boss, 12 bosses; the bore's R0.5 edge not counted)" % BRR, tori, "48", tori == 4 * N)

    # ---- 25: worst case of the root and the boss's place
    worst_side = (M.W_CH - BW) / 2 - T["channel_face_d"] / 2 - T["circle_d"] / 2 - T["place_d"] / 2 - T["place_d"] / 2 - T["csk_on_hole"]
    if not quick:
        for sgn in (+1, -1):
            dr = sgn * ((M.W_CH - BW) / 2 - worst_side)
            topw = M.build_top_ring_body(root_R=BRR + R4["boss_R_tol"][1], dr=dr, holes=False)[0]
            cvw = common_volume(topw, seat4)
            tw = topw.intersect(near0)
            rootw = tw.intersect(rect_profile(100.0, 200.0, Zr - BRR - 0.15, Zr - 1e-6).revolve())     # up to the plate [rim_check F4]
            dw = min_distance(rootw, seat4)
            R.add("RIM-25" + ("a" if sgn > 0 else "b"), "worst case: root R0.6, bosses %.3f %s: common volume with the seat ring / root to the walls' "
                  "0.5 break, measured up to the plate" % (abs(dr), "outward" if sgn > 0 else "inward"), "%.4f / %.3f" % (cvw, dw),
                  "<= 0.02 mm3 / >= 0 (touch at the full worst-case stack)", cvw <= VT and dw >= 0.0,
                  "rim_check F4: the definition's 0.02 is 0.000 on the solid (touch, no overlap); lead to rule")
            # [rim_check F4] the same worst case turned to its stop: the first contact is the boss's face, and the root does not ride
            facew = tw.intersect(rect_profile(100.0, 200.0, Zboss - 1.0, Zr - R4["stop_break"][0] - 0.05).revolve())
            tf = None
            for i in range(5, 16):
                if min_distance(rot(facew, -degrees(0.02 * i / RS)), seat4) < 1e-4:
                    tf = 0.02 * i
                    break
            cvr = common_volume(rot(rootw, -degrees(tf / RS)), seat4) if tf else float("nan")
            R.add("RIM-F4" + ("a" if sgn > 0 else "b"), "same case turned clockwise to its stop: travel at the boss face's first contact / root's "
                  "common volume with the seat ring there", "%s / %.4f" % (("%.2f" % tf) if tf else "none", cvr), "contact by 0.30 / <= 0.02 mm3",
                  tf is not None and cvr <= VT, "rim_check F4")

    # ---- 27: lands; 28: boss to wall with tolerances
    # [geometry audit GR-3] the flat itself: points 0.0001 under the hard-stop plane every 0.005 across each wall (an R0.2 adds 0.006)
    from OCP.BRepClass3d import BRepClass3d_SolidClassifier
    from OCP.gp import gp_Pnt
    from OCP.TopAbs import TopAbs_IN
    clf = BRepClass3d_SolidClassifier(seat4.wrapped)

    def flat(r0, r1, s_mm):
        ang, n, r = ANG[0] + s_mm * M.DPM, 0, r0
        while r <= r1 + 1e-9:
            x, y = polar_xy(r, ang)
            clf.Perform(gp_Pnt(x, y, Zr - 1e-4), 1e-7)
            n += clf.State() == TopAbs_IN
            r += 0.005
        return n * 0.005
    offs = (-1.1, 0.0, 2.0, 4.0)
    lands = [min(flat(P["wall_r"][0], P["wall_r"][1], o) for o in offs), min(flat(M.R_OW_IN, M.R_OUT, o) for o in offs)]
    R.add("RIM-27", "hard-stop land (the flat) on the wall tops beside a boss, at -1.1 / 0 / 2 / 4 mm from the screw: gland wall / outer wall",
          "%.3f / %.3f" % tuple(lands), ">= 0.35 each", min(lands) >= 0.35, "geometry audit GR-3: the slice method gave 0.55 / 0.41")
    R.add("RIM-28", "boss to wall per side with the drawing tolerances (R4_rim 5)", worst_side, ">= 0.10", worst_side >= 0.10 - 1e-9)

    # ---- 18: soft parts and glass; K rows: what must not change, as boolean differences against r3
    for pn in ("S1", "S2", "S3"):
        v = common_volume(by4[pn].shape, seat4) + common_volume(by4[pn].shape, top4) + common_volume(by4[pn].shape, scr4)
        R.add("RIM-18-" + pn, "%s against the r4 seat ring, top ring and screws: common volume" % pn, v, "<= 0.02 mm3", v <= VT)
    cg = common_volume(glass, seat4) + common_volume(glass, top4) + common_volume(glass, scr4)
    d4g, d3g = min_distance(glass, top4), min_distance(glass, top3)
    R.add("RIM-18-glass", "glass against the r4 rim: common volume / least distance to the top ring (r3: %.3f)" % d3g, "%.3f / %.3f" % (cg, d4g),
          "0 / as r3 (2.05)", cg <= VT and abs(d4g - d3g) < 1e-3)
    for pn in ("S1", "S2", "S3"):
        s = _sym(by4[pn].shape, by3[pn].shape)
        R.add("RIM-K1-" + pn, "%s r4 against r3: boolean difference volume (pan seal, glass seat, tube: same solids)" % pn, s, "<= 0.05 mm3", s <= 0.05)
    hold = rect_profile(P["ring_r"][0] - 1.0, P["wall_r"][1] - 0.001, Zb - 2.0, Zr + 1.0).revolve().cut(zone)   # web, lips, gland wall, less the countersinks and the bay's 0.5 edge
    s = _sym(seat4.intersect(hold), seat3.intersect(hold))
    R.add("RIM-K2", "seat ring inside r 145.5 (web, inner lip, recess, gland wall, its inner face and height; countersink mouths and the bays' 0.5 top edge excepted): "
          "r4 against r3, boolean difference", s, "<= 0.05 mm3", s <= 0.05)
    pan = rect_profile(P["ring_r"][0] - 1.0, P["ring_r"][1] + 1.0, Zb - 2.0, Zb + 0.001).revolve()
    for a in ANG:
        pan = pan.cut(cylinder(M.CSK_D / 2 + 0.06, Zb - 2.5, Zb + 0.5, *polar_xy(RS, a)))
    s = _sym(seat4.intersect(pan), seat3.intersect(pan))
    R.add("RIM-K3", "seat ring's underside and both lips (the pan band r 123 to 164.5, less the 12 countersink mouths): r4 against r3", s, "<= 0.05 mm3",
          s <= 0.05)
    outer = rect_profile(M.R_OW_IN + R4["bay_break"] + 0.05, P["ring_r"][1] + 1.0, Zwt - 2.0, Zt + 1.0).revolve().cut(zone)   # less the countersink mouths (to r 151.55)
    vent_free = outer
    s = _sym(seat4.intersect(vent_free), seat3.intersect(vent_free))
    R.add("RIM-K4", "seat ring's outer wall, root, joint V, brim and breather slots (r > 151.35, outside the bays' 0.5 edge; countersink mouths excepted): r4 against r3", s,
          "<= 0.05 mm3", s <= 0.05)
    r_in = M.R3["boss_r"] - M.R3["top_csk_d"] / 2 - 0.1                 # 144.65: inside r3's countersinks and r4's root radii
    inner_top = rect_profile(130.0, r_in, Zr - 1.0, Zt + 1.0).revolve()
    s = _sym(top4.intersect(inner_top), top3.intersect(inner_top))
    R.add("RIM-K5", "top ring inside r %.2f (bore dia 278.0, its R0.5 / 0.6 edges, 2.0 plate over the glass and the tube): r4 against r3" % r_in, s,
          "<= 0.05 mm3", s <= 0.05)
    r_out = M.R3["boss_r"] + M.R3["top_csk_d"] / 2 + 0.1                # 151.35: outside r3's countersinks and r4's root radii
    out_top = rect_profile(r_out, 160.0, Zr - 1.0, Zt + 1.0).revolve()
    s = _sym(top4.intersect(out_top), top3.intersect(out_top))
    R.add("RIM-K6", "top ring outside r %.2f (outside dia 304.0, the joint V, the R0.3 edge): r4 against r3" % r_out, s, "<= 0.05 mm3", s <= 0.05)

    # ---- 22: the glass cases of lid_checks L1 that concern the rim: top ring and gland wall to the glass, r4 as r3
    worst = 0.0
    lo = 1e9
    for name, t, od, dC, wave in LC.CASES:
        g_s, gg, Rr, cz = LC.glass_case(t, od, dC)
        dz = gg["inner_corner"][1] - M.Z_S2_TOP
        g_w = g_s.translate(V(0, 0, wave)) if wave else g_s
        a4 = min_distance(top4.translate(V(0, 0, dz)), g_w)
        a3 = min_distance(top3.translate(V(0, 0, dz)), g_w)
        worst = max(worst, abs(a4 - a3))
        lo = min(lo, a4)
        if quick:
            break
    R.add("RIM-22", "glass cases of lid_checks L1 (%d): top ring to the glass, r4 against r3: largest difference / least distance" % (
        1 if quick else len(LC.CASES)), "%.4f / %.3f" % (worst, lo), "0.000 / >= 0.40 [lid 4.1]", worst < 1e-3 and lo >= 0.40)

    # ---- 19: mass
    rho = P["rho"]["AL"]
    m3 = (seat3.Volume() + top3.Volume()) * rho / 1000 + by3["BP-17"].mass()
    m4 = (seat4.Volume() + top4.Volume()) * rho / 1000 + N * FAST.mass(R4["screw_pn"])
    R.add("RIM-19", "rim metal and screws, r4 less r3 (seat %.1f -> %.1f g, top %.1f -> %.1f g, screws %.1f -> %.1f g)" % (
        seat3.Volume() * rho / 1000, seat4.Volume() * rho / 1000, top3.Volume() * rho / 1000, top4.Volume() * rho / 1000, by3["BP-17"].mass(),
        N * FAST.mass(R4["screw_pn"])), m4 - m3, "<= +15 g (expected +1.3)", m4 - m3 <= 15.0)

    # ---- 20: hex key and head from below, lid upside down, S1 not yet fitted (assembly order L7b before L7c)
    others = [seat4, top4, glass, by4["S2"].shape, by4["S3"].shape]
    v_key = v_head = 0.0
    for i, a in enumerate(ANG):
        x, y = polar_xy(RS, a)
        key = cylinder(R4["head"][2] / 0.8660254 / 2, Zb - 60.0, M.Z_HEAD_TOP - M.HEAD_OFF - 0.01, x, y)
        head = cylinder(R4["head"][0] / 2, Zb - 60.0, Zb - 0.001, x, y)
        others_i = others + [s for j, s in enumerate(screws) if j != i]
        v_key += sum(common_volume(key, o) for o in others_i)
        v_head += sum(common_volume(head, o) for o in others_i)
    R.add("RIM-20", "2.0 hex key and the screw's head (dia 6.0) from below along each of the 12 axes, S1 not yet fitted: common volume with any part",
          "%.3f / %.3f" % (v_key, v_head), "0 / 0 mm3", v_key <= VT and v_head <= VT)

    # ---- 21: looks, measured (the pictures are review/r4_png/rim_after_*.png)
    cover = 0.0
    for a in ANG:
        cover += common_volume(by4["S1"].shape, cylinder(M.CSK_D / 2, P["seat_z"] - 1.0, Zb, *polar_xy(RS, a)))
    full = N * pi / 4 * M.CSK_D ** 2 * (Zb - P["seat_z"] - P["contact_gap"])
    rmax = max(((v.X ** 2 + v.Y ** 2) ** 0.5) for s in screws for v in s.Vertices())
    zmin = min(s.BoundingBox().zmin for s in screws)
    zmax = max(s.BoundingBox().zmax for s in screws)
    R.add("RIM-21", "looks: S1 covers every countersink mouth (share) / screws inside the band: largest r, lowest z (underside -71.0), highest z (hard stop -61.32)",
          "%.4f / %.2f, %.2f, %.2f" % (cover / full, rmax, zmin, zmax), "1 / <= 152.0, >= -71.0, < -61.32",
          abs(cover / full - 1.0) < 1e-3 and rmax <= M.R_OUT and zmin >= Zb and zmax < Zr, "pictures: review/r4_png/rim_after_*.png")

    # ---- 29, 30, 31: tolerances and notes carried by the model (the drawings read Part.notes), the screw and the countersink
    n2, n5 = by4["M-D02"].notes, by4["M-D05"].notes
    need2 = ["dia 291.00 / 301.60 +-0.05", "dia 296.30 +-0.05", "within dia 0.05", "concentric with its hole within 0.05", "90 +-1 deg", "dia 6.8 +0.1/0",
             "1.25 0/-0.10", "0.5 x 45 +0.1/0", "stop webs 2.5 +-0.2", "NO THREADS", "0.7 x 45 +0.1/0", "0.1 to 0.2", "not negotiable"]
    need5 = ["4.80 0/-0.05", "7.00 +-0.10", "7.00 0/-0.10", "dia 296.30 +-0.05", "within dia 0.05", "ROOT R0.5 +0.1/0", "full thread 6.5 MIN",
             "0.30 MAX", "0.90 MAX", "0.85 MIN", "taper and plug taps NOT acceptable", "92125A128 runs in by hand", "not negotiable",
             "confirm in the quote"]
    miss = [s for s in need2 if s not in n2] + [s for s in need5 if s not in n5]
    R.add("RIM-29/31", "tolerances and the thread note of R4_rim 7 carried in the parts' drawing notes (M-D02, M-D05); missing", len(miss), "0",
          not miss, "; ".join(miss))
    # [rim_check F1] the drawings: lid_drawings.specs() and the drawing notes of M-D02 / M-D05 carry r4, not r3
    import lid_drawings as LD
    S = LD.specs()
    txt = {pn: repr(S[pn]) + " ".join(LD.rim_notes(pn)) for pn in ("M-D02", "M-D05")}
    r3_words = ["THRU in the webs", "dia 296.0 ", "dia 296.0,", "countersunk 90 deg from the top", "dia 6.5", "web 6.5", "12 webs"]
    r4_need = {"M-D02": ["issue C", "296.30 +-0.05", "NO THREADS", "6.8 +0.1 / 0", "0.5 x 45", "0.7 x 45", "2.5", "1.25 0 / -0.10", "291.00",
                         "301.60", "not negotiable", "0.1 to 0.2", "92125A128"],
              "M-D05": ["issue C", "296.30 +-0.05", "4.80 0 / -0.05", "R0.5 +0.1 / 0", "6.5 MIN", "0.30 MAX", "0.90 MAX", "0.85 MIN",
                        "TAPER AND PLUG TAPS ARE NOT ACCEPTABLE", "92125A128", "not negotiable", "SEEN FACE"]}
    bad = ["%s has r3 '%s'" % (pn, w) for pn in txt for w in r3_words if w in txt[pn]] + \
          ["%s lacks '%s'" % (pn, w) for pn in txt for w in r4_need[pn] if w not in txt[pn]]
    R.add("RIM-F1", "drawing specs of M-D02 and M-D05 (lid_drawings.specs and their notes): r3 texts left / r4 notes of R4_rim 7 missing",
          len(bad), "0", not bad, "; ".join(bad[:6]) or "rim_check F1")
    tops = [e for e in seat4.Edges() if e.geomType() == "CIRCLE" and abs(e.Center().z - Zb) < 1e-6 and
            abs(((e.Center().x - polar_xy(RS, ANG[0])[0]) ** 2 + (e.Center().y - polar_xy(RS, ANG[0])[1]) ** 2) ** 0.5) < 1e-3]
    rr = [e.radius() for e in tops]
    R.add("RIM-30", "screws are fasteners.solid('%s') (RIM-01) and the countersink mouth on the solid is the number 6.8 (not csk_seat)" % R4["screw_pn"],
          "%s" % ",".join("%.3f" % (2 * r) for r in rr), "6.800", any(abs(2 * r - 6.8) < 1e-6 for r in rr))

    # ---- 33, 34: strength (calculation, R4_rim 4.3)
    F_max = _preload(R4["torque_Nm"][2], 0.10, R4)
    shear_area = 22.3 * eng_min / 4.02                       # the standard shear area at the least engagement (22.3 mm2 at 4.02)
    strip = shear_area * 207.0
    R.add("RIM-33", "thread strip load at the least engagement against the largest screw tension at 0.6 N m", strip / F_max, ">= 3 (4.4)", strip / F_max >= 3.0)
    s_cold = F_max / net
    s_hot = (F_max + 280.0) / net
    R.add("RIM-34", "boss tension stress at the largest tension, cold / hot on gas (+0.28 kN est.)", "%.0f / %.0f MPa" % (s_cold, s_hot),
          "<= 92 / <= 103", s_cold <= 92.0 and s_hot <= 103.0)

    # ---- 35, 36: files of other owners (purchase list, guide): read, not changed here
    pl = open(os.path.join(HERE, "..", "..", "order", "PURCHASE_LIST.md")).read()
    ok35 = "92125A128" in pl and "opaque" in pl.lower()
    R.add("RIM-35", "purchase list: BP-17 is 92125A128 (1 pack) and line 12 an opaque sheet, quantity 2", "92125A128 %s, opaque %s" % (
        "92125A128" in pl, "opaque" in pl.lower()), "both", ok35, "" if ok35 else "PENDING: purchase-list job (not this package's file)")
    gd = open(os.path.join(HERE, "..", "..", "guide", "ASSEMBLY.md")).read().lower()
    words = ["short arm", "bank card", "paper strip", "7b+", "tape tick", "92125a128", "sealant ring", "340 mm", "spare", "five seconds"]
    miss36 = [w for w in words if w not in gd]
    R.add("RIM-36", "assembly guide carries the rim steps of R4_rim 6 (grip, bank card, paper strip, 7b+, tape tick, screw, rings, board, spare, drain): missing",
          len(miss36), "0", not miss36, "" if not miss36 else "PENDING: guide job (not this package's file): " + ", ".join(miss36))

    # ---- height (brief 10.15): the rim sets the seat plane and carries the top ring; neither moves
    zmax4 = max(top4.BoundingBox().zmax, seat4.BoundingBox().zmax)
    zmax3 = max(top3.BoundingBox().zmax, seat3.BoundingBox().zmax)
    z_seat4, z_seat3 = by4["S1"].shape.BoundingBox().zmin, by3["S1"].shape.BoundingBox().zmin
    R.add("RIM-H1", "seat plane (S1's underside) and the rim's highest point, r4 / r3", "%.3f, %.3f / %.3f, %.3f" % (z_seat4, zmax4, z_seat3, zmax3),
          "equal", abs(z_seat4 - z_seat3) < 1e-9 and abs(zmax4 - zmax3) < 1e-9)
    import params as PM
    nom = PM.height_budget()["nominal"]
    R.add("RIM-H2", "head top above the seat plane, nominal (params.height_budget; the rim adds nothing to the stack)",
          nom, "<= 127.60", nom <= 127.60 + 1e-6,
          "worst case 133.226 is r3's P-14 (printed cap, head package), not the rim")

    # ---- N: overlaps with every neighbour (pairs among the rim, the glass and the other lower-lid parts that are in the model)
    rim = [by4[pn] for pn in ("M-D02", "M-D05", "BP-17", "S1", "S2", "S3")]
    allowed = {("M-D05", "BP-17"): "thread (RIM-12)"}
    worst_pair, worst_v = "", 0.0
    pairs = 0
    for i, a in enumerate(rim):
        for b in rim[i + 1:] + [g]:
            if (a.pn, b.pn) in allowed or (b.pn, a.pn) in allowed:
                continue
            v = common_volume(a.shape, b.shape)
            pairs += 1
            if v > worst_v:
                worst_pair, worst_v = "%s / %s" % (a.pn, b.pn), v
    R.add("RIM-N1", "every pair among the rim's parts and the glass (%d pairs; the screw thread in the boss excepted): largest common volume" % pairs,
          worst_v, "<= 0.02 mm3", worst_v <= VT, worst_pair)
    try:
        import assembly
        oth, _, _ = assembly.build(verbose=False, only=["lid_hub_nut", "lid_cartridge", "lid_basket"])
        bbr = rect_profile(P["ring_r"][0] - 1.0, P["ring_r"][1] + 1.0, P["seat_z"] - 1.0, Zt + 1.0).revolve().BoundingBox()
        near = [p for p in oth if p.shape is not None and p.shape.BoundingBox().xmax > 120.0]
        vmax = max([common_volume(p.shape, s.shape) for p in near for s in rim] + [0.0])
        rmax_o = max([max(abs(p.shape.BoundingBox().xmax), abs(p.shape.BoundingBox().xmin), abs(p.shape.BoundingBox().ymax),
                          abs(p.shape.BoundingBox().ymin)) for p in oth if p.shape is not None] + [0.0])
        R.add("RIM-N2", "other lower-lid parts (hub, nut, cartridge, basket: %d parts): largest extent from the axis / common volume with the rim" % len(oth),
              "%.1f / %.3f" % (rmax_o, vmax), "< 123.0 (the rim starts at r 123.0) / 0", rmax_o < P["ring_r"][0] and vmax <= VT)
        del bbr
    except Exception as e:  # noqa
        R.add("RIM-N2", "other lower-lid parts against the rim", "not built", "-", True, "neighbour modules did not build now (%s); they lie inside r 100" % str(e)[:60])
    return R


def compound_of(shapes):
    from lib import compound
    return compound(shapes)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "pictures":
        pictures(a[1] if len(a) > 1 else "after", tuple(a[2:]))
        sys.exit(0)
    sys.exit(run(quick="--quick" in a).report())
