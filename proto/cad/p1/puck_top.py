"""PanHalo P1 - puck: the drum top with the neck M-T01 (one MJF part) and what is fitted to it: (r4) the column inserts and the
collar inserts (brass heat-set, BP-70), the four sponge pads on the pilasters.

Source: architecture r2 3.2 (top skin, cap band, seam roof, column heads), 3.5 (neck, collar, pilasters, key, crush ribs).
Brief 10.12 removes the service channel, the skin hole, the cable groove, the neck's cable hole and the exhaust-probe rails.
Brief 10.14 item 3 and the audits (looks L-1, L-5, L-10; geometry G-2, G-3, G-13, G-26):
  * the collar is a thin clean ring under the head (r 35.2, 1.2 thick, underside z 35.8, lower edge R0.5) that runs smoothly
    into TWO LOBES, one at the front and one at the back, 5.2 deep (bottom z 31.8), which hold the four head-floor nuts. Nothing
    is cut off by an edge and no pocket opens to the outside or downward.
  * r4 (R4_head.md rev B 7, brief 10.31 item 6): no nuts any more. Four M3 heat-set inserts (BP-70, 94459A130) in blind holes
    dia 4.0 x 5.0 from the collar's top; the lobes go down to z 30.8 (1.2 of nylon under each hole).
  * the two grip sides (+x and -x) have only the 1.2 ring: finger room under the head 8 mm high or more over 10 mm of depth.
  * LOCK and its arrow are ENGRAVED 0.4, read from the cook's side (-y), letter tops towards the head; the arrow points clockwise.
Reading P-2 (puck_drum): the column nut slot floor is z 18.8 (arch 19.2) so that the steel sleeve carries the clamp.
"""
import os
import sys
from math import atan2, cos, degrees, radians, sin, sqrt, tan  # noqa: F401

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from fits import M3  # noqa: E402
from lib import Part, Profile, box, compound, cut_all, cylinder, fuse_all, polar_xy, rot, sector  # noqa: E402
from params import P, skin_under  # noqa: E402
from bought import fasteners as F  # noqa: E402
from puck_drum import rim_box  # noqa: E402
from puck_lib import nut_slot  # noqa: E402

U = P["up14"]
J = P["r4_joint"]

O, Z = V(0, 0, 0), V(0, 0, 1)
K30 = tan(radians(P["seam_deg"]))
RC = 57.5 ** 2 / (2 * P["crown"])


SKIN_RELIEF = (26.2, 40.8, 25.56)   # [REVIEW R-3] r from, r to, flat underside z of the relief over the wheel


def top_z(r):
    """Top surface of the crowned skin (z 27.0 at the axis' extension, 26.5 at r 57.5) [arch 3.2; V4 crown]."""
    return P["drum_top_z"] - r * r / (2 * RC)


def top_profile(full_collar=False):
    """The drum top's revolved section. full_collar: the collar drawn down to its underside on the grip sides (z 35.8), as the
    part's real section there (checks' wall rule); the built part takes the lower 0.6 and the lobes from collar_solid()."""
    R, Re = P["drum_r"], P["edge_R"]
    zu = P["seam_face_z"][1]
    zup = lambda r: zu - (R - r) * K30                       # noqa: E731  seam roof (passage surface)
    rs = 57.5
    czr = top_z(rs) - Re
    x0 = rs + sqrt(Re * Re - (zu - czr) ** 2)
    a0 = atan2(zu - czr, x0 - rs)
    am = 0.5 * (a0 + radians(90))
    rn, rb = P["neck"][0], P["neck"][1]
    fr = J["neck_foot"]["foot_R"]                                              # r4: R3.5 at the neck's foot [brief 10.28 item 5, 10.32 item 3] (r3: R2)
    zf = top_z(rn + fr)
    ro, zco, zct, (zc0, zc1) = P["collar"]
    r_open = P["hat_skin_hole"][0] / 2
    pr = Profile("drum top")
    pr.pt(x0, zup(x0), U["seam_lip_R"])                                        # upper seam lip, R0.3 [audit L-10] (was a sharp edge)
    a_t = a0 + 0.6 / Re                                                        # the R4 arc ends 0.6 above the lip; a chord (4 deg off its tangent) takes the round
    pr.pt(rs + Re * cos(a_t), czr + Re * sin(a_t))
    am = 0.5 * (a_t + radians(90))
    pr.arc((rs + Re * cos(am), czr + Re * sin(am)), (rs, top_z(rs)))           # R4 top edge
    # crown: the r3 arc (through r 57.5, 45 and 30: the same surface, on which the LOCK engraving's boolean is known to work),
    # ended at the R3.5 round's start r 31.5 instead of r 30 (r4)
    from lib import _circle_from_3
    (ccx, ccz), crr = _circle_from_3((rs, top_z(rs)), (45.0, top_z(45.0)), (rn + 2.0, top_z(rn + 2.0)))
    crz = lambda r: ccz + sqrt(crr * crr - (r - ccx) ** 2)                     # noqa: E731  the r3 crown circle
    # r4 corrections (brief 10.36, joint_check F2): the inside stays exactly r3 over the fan wheel; the drum top's skin gets its extra
    # 0.3 on the OUTSIDE: raised 0.3 from the neck's foot round (r 31.5) to r 36, running out to nothing by r 38 (under the head)
    sk = J["neck_foot"]
    up, r_up, r_out = sk.get("raise", 0.3), sk["skin_r"][1], sk.get("raise_out_r", 38.0)
    zf = crz(rn + fr) + up
    pr.arc((45.0, top_z(45.0)), (r_out, crz(r_out)))                           # r3 crown from r 57.5 to r 38
    pr.arc((0.5 * (r_out + r_up), crz(0.5 * (r_out + r_up)) + 0.5 * up + 0.04), (r_up, crz(r_up) + up))   # run-out r 38 -> 36 (0.3 up)
    pr.arc((0.5 * (r_up + rn + fr), crz(0.5 * (r_up + rn + fr)) + up), (rn + fr, zf))                       # raised 0.3: r 36 -> 31.5
    a = radians(225.0)
    bR = fr - up                                                               # the round still meets the neck where it did (z 30.35): 3.5 across,
    pr.arc((rn + fr + fr * cos(a), zf + bR + bR * sin(a)), (rn, zf + bR))      # 3.2 up (the collar's root round sits just above it)
    rc, z_col = U["collar_r"], zct - U["collar_t"] + (0.0 if full_collar else 0.6)   # the collar's lower 0.6 and its lobes are collar_solid() (one solid, one edge round)
    pr.pt(rn, z_col)
    pr.pt(rc, z_col)
    pr.pt(rc, zct - 0.4)
    pr.arc((rc - 0.4 + 0.4 * cos(radians(45)), zct - 0.4 + 0.4 * sin(radians(45))), (rc - 0.4, zct))   # R0.4 on the collar's top edge
    pr.pt(rb, zct)                                                             # collar top z 37.0 to the bore
    pr.pt(rb, P["hat_flange"][1][1])                                           # bore dia 52.0 down to z 27.0
    pr.pt(r_open, P["hat_flange"][1][1])                                       # opening dia 52.4 for the hat flange
    pr.pt(r_open, skin_under(r_open))                                          # r4 corrections (brief 10.36): the underside is r3's again
    pr.arc((40.0, skin_under(40.0)), (P["cap_band"][0], skin_under(P["cap_band"][0])))   # skin underside 1.5 under the crown (r3)
    pr.pt(P["cap_band"][0], zup(P["cap_band"][0]) + P["seam_lip_t"] / cos(radians(P["seam_deg"])))
    rf = P["seam_floor_r"]
    pr.pt(rf, zup(rf) + P["seam_lip_t"] / cos(radians(P["seam_deg"])))
    pr.pt(rf, zup(rf))
    return pr


def build_top():
    pr = top_profile()
    body = pr.revolve()
    adds, cuts = [], []
    c = J["col"]
    for ang in c["angles"]:                                                    # r4: one plain round column dia 8.4 from the skin down to z 17.0 [R4_joint 7.1]
        x, y = polar_xy(c["r"], ang)
        hd = c["head_d"]
        col = cq.Workplane("XY").workplane(offset=c["split_z"]).center(x, y).circle(hd / 2).extrude(skin_under(c["r"] - hd / 2) + 0.3 - c["split_z"])\
            .faces("<Z").edges().chamfer(c["split_chamfer"]).val()               # 0.3 x 45 on its lower outer edge; top 0.3 into the skin
        adds.append(col.rotate(V(x, y, 0), V(x, y, 1), ang + 90.0))
    # brief 10.14 item 3: two smooth lobes of the collar (front and back) hold the four head-floor nuts; no boss is cut off
    xy, bd, bz0, af, depth, roof, hole = P["collar_nuts"]
    collar = collar_solid()
    # pilasters r 24.2-26.0, z 27.0-28.6, 16 deg long
    angs, dl, (pr0, pr1), (pz0, pz1), _ = P["pilasters"]
    for a in angs:
        adds.append(sector(pr0, pr1 + 0.05, pz0, pz1, a, dl))
    # key for the hat at 180 deg and three crush ribs in the opening (class R, 0.4 proud x 1.0)
    kw, kp, ka = P["hat_key"]
    r_open = P["hat_skin_hole"][0] / 2
    adds.append(rim_box(r_open - kp, r_open + 0.05, -kw / 2, kw / 2, P["hat_flange"][1][0], P["hat_flange"][1][1], ka))
    _, nrib, prd, rw = P["hat_skin_hole"]
    for a in (0.0, 120.0, 240.0):
        adds.append(rim_box(r_open - prd, r_open + 0.05, -rw / 2, rw / 2, max(skin_under(r_open) + 0.05, SKIN_RELIEF[2]), P["hat_flange"][1][1], a))   # [REVIEW R-3] ribs start at the relief
    body = fuse_all(body, adds)
    bc = body.fuse(collar)                                                     # r4 corrections: lib.fuse_all's clean() returned no solid here
    try:
        bcc = bc.clean()
        bc = bcc if (bcc.isValid() and len(bcc.Solids()) == 1) else bc
    except Exception:  # noqa
        pass
    assert bc.isValid() and len(bc.Solids()) == 1, "drum top: collar fuse failed"
    body = bc
    ins = c["insert"]
    for ang in c["angles"]:                                                    # r4: blind hole for the M3 heat-set insert, from the column's end
        x, y = polar_xy(c["r"], ang)
        cuts.append(cylinder(ins["hole_d"] / 2, c["split_z"] - 0.5, c["split_z"] + ins["hole_depth"], x, y))   # dia 4.0 x 5.0 (z 17.0 to 22.0)
        cuts.append(cylinder(3.4 / 2, c["split_z"] + ins["hole_depth"] - 0.05, 23.5, x, y))                  # then dia 3.4 to z 23.5 (screw tip room)
    ci = J["collar_inserts"]                                                   # r4: M3 heat-set inserts in the lobes for the head's base (R4_head.md rev B 7;
    for x, y in xy:                                                            # brief 10.31 item 6): nut slots, bumps and dia 3.5 holes deleted
        cuts.append(F.insert_hole_cutter(ci["pn"], x, y, z_open=ci["z_top"] + 0.5, up=False, extra_depth=0.5))   # dia 4.0 x 5.0 from the collar top z 37.0 to 32.0
    # [REVIEW R-3] relief 0.30 deep in the skin's underside over the wheel's back plate (r 26.2 to 40.8, flat at z 25.56):
    # the back plate to the skin was 1.16 nominal, 0.06 at the definition's worst stack (1.10); the founder's rule is
    # 0.3 or more at the worst. With the relief: 1.46 nominal, 0.36 at the worst. Skin left 1.20 at r 40 (MJF wall >= 1.0).
    # r4 corrections (brief 10.36, F2): the r3 relief is kept whole (r 26.2 to 40.8, flat z 25.56): the wheel keeps its r3 clearances
    cuts.append(cylinder(SKIN_RELIEF[1], SKIN_RELIEF[2] - 1.0, SKIN_RELIEF[2]).cut(cylinder(SKIN_RELIEF[0], SKIN_RELIEF[2] - 2.0, SKIN_RELIEF[2] + 1.0)))
    body = cut_all(body, cuts)
    # LOCK and its arrow, engraved 0.45 with a 0.8 cutter, at 270 deg: read from the cook's side with the letter tops towards the head
    lock = lock_cutter()
    if lock is not None:
        body = body.cut(lock)
    mark = index_cutter()
    if mark is not None:
        body = body.cut(mark)
    return body, pr


def index_cutter(depth=0.4):
    """r4: engraved triangle 3 mm on the crown at 60 deg (R4_joint 8.2, index_mark): over the hub's wide key block when the drum
    is set down at its entry position (30 deg counter-clockwise of locked). Its tip points outward and lies at r 57.0, where the
    crown ends; depth 0.4 under the crowned skin. Curved faces split at 90 deg (STEP round trip, as lock_cutter)."""
    try:
        m = J["index_mark"]
        a, sz, r = m["angle"], m["size"], m["r"]
        h = sz * 0.8660254
        tri = cq.Workplane("XY").workplane(offset=20.0).polyline([(r, 0.0), (r - h, -sz / 2), (r - h, sz / 2)]).close().extrude(10.0).edges("|Z").fillet(0.3).val()
        tool = tri.rotate(O, Z, a).intersect(crown_band(depth))
        from math import pi as _pi
        from OCP.ShapeUpgrade import ShapeUpgrade_ShapeDivideAngle
        d = ShapeUpgrade_ShapeDivideAngle(_pi / 2, tool.wrapped)
        d.Perform()
        return cq.Shape.cast(d.Result())
    except Exception as e:  # noqa
        print("index mark not made:", e)
        return None


def collar_solid():
    """The collar's underside as ONE solid: a thin ring (underside z 35.8, 1.2 under the collar top) on the grip sides (+x, -x)
    that runs smoothly into TWO LOBES, front (-y) and back (+y), 5.2 deep (bottom z 31.8) over |x| <= 20.5, blended up to the ring
    by |x| = 27.5 with an S of two equal tangent arcs; the same (x, z) outline runs along y, so both lobes are one cut. A short
    sleeve on the neck's outer face belongs to it, so that the root round under the collar is an edge of this solid. Rounds made
    here in one chain each: R0.5 along the whole lower outer edge (ring, blends, lobes), R1.0 at the root on the neck. The solid
    reaches 0.15 into the profile's collar above (z 36.4, where its R0.5 has ended: no ledge)."""
    rn = P["neck"][0]
    zct = P["collar"][2]
    rc, zu = U["collar_r"], zct - U["collar_t"]
    _, x1, x2, _ = U["lobe"]
    zl = J["collar_inserts"]["lobe_bottom_z"]                                  # r4: 30.8 (r3 31.8): 1.2 of nylon under the insert's 5.0 deep hole [brief 10.31 item 6]
    e = U["lobe_edge_R"]
    ztop = zu + 0.75                                                           # 0.15 into the profile's collar (from z 36.4), under its R0.4 top round (from 36.6)
    r_in = rn - 0.8
    ringl = Profile("collar block").pt(r_in, zl - 0.01).pt(rc, zl - 0.01).pt(rc, ztop).pt(r_in, ztop).revolve(start=7.0)   # seam off the body's
    h, run = zu - zl, x2 - x1
    R = (run * run + h * h) / (4.0 * h)                                        # two equal tangent arcs: from the ring's underside down to the lobe's
    c1, c2 = (x2, zu - R), (x1, zl + R)                                        # arc centres (right side); the inflection is midway
    m = (0.5 * (c1[0] + c2[0]), 0.5 * (c1[1] + c2[1]))

    def on(c, p, t=0.5):                                                       # point on the arc about c between its ends p[0] and p[1] (by angle)
        a0, a1 = atan2(p[0][1] - c[1], p[0][0] - c[0]), atan2(p[1][1] - c[1], p[1][0] - c[0])
        am = a0 + t * (a1 - a0)
        return (c[0] + R * cos(am), c[1] + R * sin(am))
    P0, P1 = (x2, zu), (x1, zl)
    X = 60.0
    o = Profile("collar underside").pt(-X, ztop).pt(-X, zu).pt(-x2, zu)
    o.arc((-on(c1, (P0, m))[0], on(c1, (P0, m))[1]), (-m[0], m[1]))
    o.arc((-on(c2, (m, P1))[0], on(c2, (m, P1))[1]), (-x1, zl))
    o.pt(x1, zl)
    o.arc(on(c2, (P1, m)), m)
    o.arc(on(c1, (m, P0)), P0)
    o.pt(X, zu).pt(X, ztop)
    prism = o.extrude(-X, X).rotate(O, V(1, 0, 0), 90.0)                       # the (x, z) outline, run along y
    col = ringl.intersect(prism)
    sleeve = Profile("neck sleeve").pt(r_in, zl - 1.5).pt(rn, zl - 1.5).pt(rn, ztop).pt(r_in, ztop).revolve(start=7.0)
    col = col.fuse(sleeve).clean()
    out = col
    for rad, pick in ((U["lobe_edge_R"], lambda p, bb: bb.zmax < zu + 0.01 and abs(sqrt(p.x * p.x + p.y * p.y) - rc) < 0.02),
                      (U["collar_root_R"], lambda p, bb: bb.zmax < zu + 0.01 and bb.zmin > zl - 0.02 and abs(sqrt(p.x * p.x + p.y * p.y) - rn) < 0.02)):
        es = [ed for ed in out.Edges() if pick(ed.positionAt(0.5), ed.BoundingBox())]
        try:
            f = out.fillet(rad, es)
            assert f.isValid() and len(f.Solids()) == 1 and abs(f.Volume() - out.Volume()) < 60.0   # a root round adds about 38 mm3
            out = f
        except Exception as ex:  # noqa
            print("collar round R%.1f refused (%s, %d edges): left sharp" % (rad, type(ex).__name__, len(es)))
    return out


def crown_band(below, above=2.0):
    """Solid between 'below' under the skin's top surface and 'above' over it (features that follow the crown)."""
    return Profile("crown band").pt(30.0, top_z(30.0) - below).pt(58.0, top_z(58.0) - below).pt(58.0, top_z(58.0) + above).pt(30.0, top_z(30.0) + above).revolve()


def _glyphs(W, H):
    """Single-line capitals (the letter shapes of the cartridge cap's LOCK, lid_cartridge._glyphs; the K's arms here are one '<'
    path whose joint lies inside the stem): paths in (u, v), u along the text, v up the letter."""
    c = 0.28 * W
    return {
        "L": [([(0, H), (0, 0), (0.85 * W, 0)], False)],
        "O": [([(c, 0), (W - c, 0), (W, c), (W, H - c), (W - c, H), (c, H), (0, H - c), (0, c)], True)],
        "C": [([(W, H - c), (W - c, H), (c, H), (0, H - c), (0, c), (c, 0), (W - c, 0), (W, c)], False)],
        "K": [([(0, 0), (0, H)], False), ([(W, H), (0.17, 0.45 * H), (W, 0)], False)],   # one '<' with its joint 0.17 inside the stem's centre line (no tangent caps)
    }


def lock_layout():
    """LOCK and its arrow on the crown at 270 deg (the cook's side, -y). The cook reads it left to right (+x), letter tops towards
    the head (the axis); the arrow lies under the word (nearer the cook) and points the way the drum turns to lock: clockwise
    seen from above, to the cook's left. Returns the letter paths [(xy points, closed)], the arrow (shaft angles a_tail, a_tip),
    the head outline, the radial band."""
    L = U["lock"]
    r_mid, deg, H, sw, W, gap = L["r"], L["deg"], L["h"], L["stroke"], L["w"], L["gap"]
    G_ = _glyphs(W, H)
    r_base = r_mid + H / 2.0                                                   # letter feet on the larger radius (towards the cook)
    total = len(L["text"]) * W + (len(L["text"]) - 1) * (sw + gap)

    def at(u, v):
        return polar_xy(r_base - v, deg + degrees((u - total / 2.0) / r_mid))
    paths = []
    u0 = 0.0
    for ch in L["text"]:
        for line, closed in G_[ch]:
            paths.append(([at(u0 + u, v) for u, v in line], closed))
        u0 += W + sw + gap                                                     # stroke edges of neighbouring letters stand `gap` apart
    ra = L["arrow_r"]
    a_tail, a_tip = L["arrow_deg"]
    hl, hw = L["head"]
    a_hb = a_tip + degrees(hl / ra)                                            # the head's base line
    head = [polar_xy(ra, a_tip + degrees(sw / 2 / ra)), polar_xy(ra + hw / 2, a_hb), polar_xy(ra - hw / 2, a_hb)]
    return paths, (a_tail, a_hb - degrees(0.3 * hl / ra)), head, (r_mid - H / 2.0 - sw / 2, ra + hw / 2 + sw / 2)


def lock_cutter():
    """LOCK and the clockwise arrow as one engraving tool: strokes of an end mill of dia L['stroke'] (2D offset outlines, round
    ends and joints: no slivers, every land between strokes >= the gap), L['depth'] deep under the crowned skin."""
    try:
        from lid_lib import stroke
        from puck_lib import arc_slot as _arc
        L = U["lock"]
        sw = L["stroke"]
        paths, (a0, a1), head, _ = lock_layout()
        sol = [stroke(pts, sw, 20.0, 30.0, closed=closed) for pts, closed in paths]
        a_mid, a_len = 0.5 * (a0 + a1), abs(a0 - a1)
        sol.append(_arc(L["arrow_r"], sw, a_mid, radians(a_len) * L["arrow_r"] + sw, 20.0, 30.0))
        sol.append(stroke(head, sw, 20.0, 30.0, filled=True))
        tool = sol[0]
        for t in sol[1:]:
            tool = tool.fuse(t)
        # Split every curved face of the tool at 90 degrees: a cutter end whose round cap crosses the global +x direction (the
        # seam of a periodic surface) came back from a STEP round trip as an inverted face (the K's foot; the part read invalid).
        from math import pi as _pi
        from OCP.ShapeUpgrade import ShapeUpgrade_ShapeDivideAngle
        _d = ShapeUpgrade_ShapeDivideAngle(_pi / 2, tool.intersect(crown_band(L["depth"])).wrapped)
        _d.Perform()
        return cq.Shape.cast(_d.Result())
    except Exception as e:  # noqa
        print("LOCK engraving not made:", e)
        return None


def build(Pp=None):
    parts = []
    top, pr = build_top()
    parts.append(Part("M-T01", "drum-top", "Drum top with the neck: crowned skin 1.5 with the R4 edge, R5 at the neck's foot, cap band, seam roof, "
                      "r4: 4 plain round columns dia 8.4 with M3 insert holes 4.0 x 5.0, top raised 0.3 from the neck's foot to r 36 (out to nothing by r 38; inside as r3), R3.5 at the neck's foot, "
                      "index triangle at 60 deg; neck dia 56 x 10, collar ring dia 70.4 x 1.2 with two smooth lobes (front and back, to z 30.8) that hold the 4 M3 "
                      "heat-set inserts for the head's base, 4 pilasters, key, 3 crush ribs, clean top skin with LOCK and a clockwise "
                      "arrow engraved 0.45 (single-line letters, 0.8 strokes, 3.2 tall); 0.30 relief in the skin's underside over the wheel (r 26.2-40.8, flat z 25.56, as r3)",
                      "puck", "MJF", "MJF PA12, black, matte", shape=top, density=P["rho"]["PA12"], profiles=[top_profile(full_collar=True)], asm_step="D5",
                      asm_dir=(0, 0, -1), asm_with="drum-top", owner="puck", rules=dict(wall=1.2, hole=3.5),
                      notes="Opening dia 52.4 with 3 crush ribs (class R) for the hat flange; key 3.0 in the hat's 3.8 notch; neck bore dia 52.0. Four holes dia 4.0 x 5.0 from the column ends: free of powder (R4_joint 8.2)."))
    c = J["col"]
    ins = c["insert"]["pn"]
    inserts = [F.insert_solid(ins, *polar_xy(c["r"], ang), z_open=c["split_z"], up=True) for ang in c["angles"]]
    parts.append(Part("BP-70", "column-inserts", F.title(ins, 4) + " in the drum top's columns, set flush with the column ends (z 17.0)", "puck", "BOUGHT",
                      "brass (McMaster-Carr %s)" % ins, shape=compound(inserts), fixed_mass=4 * F.mass(ins), asm_step="D4a", asm_dir=(0, 0, 1), asm_with="drum-top",
                      owner="puck", bought=True, qty=4, unconfirmed=["94459A130: hole 4.0 from a reseller, OD 4.7 est. (R13; R4_joint U4)"]))
    ci = J["collar_inserts"]
    cins = [F.insert_solid(ci["pn"], x, y, z_open=ci["z_top"], up=False) for x, y in P["collar_nuts"][0]]   # flush with the collar's top, body down
    parts.append(Part("BP-70", "collar-inserts", F.title(ci["pn"], 4) + " in the collar's lobes at (+-16.0, +-26.5), flush with the collar top z 37.0, for the head's base",
                      "puck", "BOUGHT", "brass (McMaster-Carr %s)" % ci["pn"], shape=compound(cins), fixed_mass=4 * F.mass(ci["pn"]), asm_step="H0", asm_dir=(0, 0, -1),
                      asm_with="drum-top", owner="puck", bought=True, qty=4, unconfirmed=["94459A130: hole 4.0 from a reseller, OD 4.7 est. (R13)"]))
    angs, dl, (pr0, pr1), (pz0, pz1), sheet = P["pilasters"]
    pads = [sector(pr0 + 0.2, pr1 - 0.2, pz1 + P["contact_gap"], P["fb"]["z"][0] - P["contact_gap"], a, dl - 2.0) for a in angs]
    parts.append(Part("BP-42", "pilaster-pads", "4 pads of 3.2 silicone sponge on the pilasters, squeezed to 2.0 under the fan board's rim",
                      "puck", "CUT", "closed-cell silicone sponge 3.2", shape=compound(pads), density=P["rho"]["SIL_SPONGE"], asm_step="B2",
                      asm_with="drum-top", owner="puck", bought=True, qty=4))
    return parts, {}


if __name__ == "__main__":
    ps, D = build()
    for p in ps:
        bb = p.shape.BoundingBox()
        print("%-7s %-16s valid %s %6.2f g  r<=%.1f z %.2f..%.2f" % (p.pn, p.name, p.shape.isValid(), p.mass(), max(bb.xmax, bb.ymax), bb.zmin, bb.zmax))
