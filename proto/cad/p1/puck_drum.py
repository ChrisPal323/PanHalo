"""PanHalo P1 - puck (round r4: R4_joint.md rev B; the r3 constants below are kept for the r3 check rows only): the lower drum M-FW01 with what is fitted to it: inlet guard M-F01, inlet sleeve M-F02, the
fresh-air sponge ring, the guard's silicone ring, the four column sleeves M-S01 (turned SUS304, made part) and screws (BP-16).

Source: architecture r2 3.2 (outside and air path = CAD V4 deck_profile, drum construction, hooks, seat ribs, guard,
sleeve, seal), brief 10.8 item 2 (the joint), 10.10 item 7 (the column screws clamp through the steel sleeves), 10.11
item 1 (sleeves are made parts), 10.12 (removed: the Hall-board pocket and its thickened deck, the intake-probe rails, the
plug hole and the service channel; the deck is plain there).

Readings made here (INTERFACES "Conflicts found", P-x rows):
  P-2  column clamp through steel [brief 10.10 item 7]: the sleeve (9.0 long) stands 0.2 proud of the deck underside
       (z 10.0 to 19.0) and 0.2 into the drum top's nut slot, whose floor is lowered to z 18.8: the printed span between
       the head and the nut is 8.6, so even at +0.3 print the screw clamps steel only.
  P-3  guard ring: the 0.5 silicone ring lies between the sleeve flange and the guard (FIT-34); the flange top under
       the guard is stepped down to z 9.0 (r 35.8 to 37.0); against the land it stays z 9.5.
  P-4  pips: six at r 35.5 at 0, 60 ... 300 deg.
"""
import os
import sys
from math import atan2, cos, degrees, radians, sin, sqrt, tan

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from fits import M3  # noqa: E402
from bought import fasteners as F  # noqa: E402
from lib import Part, Profile, box, compound, cut_all, cylinder, fuse_all, polar_xy, ring, rot, sector  # noqa: E402
from params import P  # noqa: E402

O, Z = V(0, 0, 0), V(0, 0, 1)
K30 = tan(radians(P["seam_deg"]))
LTV = P["seam_lip_t"] / cos(radians(P["seam_deg"]))       # 1.5 normal = 1.732 vertical

# ---- column clamp (P-2)
SLEEVE = (5.0, 3.2, 9.0)          # M-S01 OD, ID, length (turned SUS304, length +-0.05)
SLEEVE_Z = (10.0, 19.0)           # 0.2 proud of the deck underside (10.2) at the bottom, 0.2 into the nut slot at the top
NUT_SLOT_FLOOR = 18.8             # drum top (P-2: 19.2 in arch 3.2, lowered 0.4)


def t_local(shape, deg):
    """Build at 0 deg (x radial, y along the rim, +y counter-clockwise), then turn to deg."""
    return shape.rotate(O, Z, deg)


def rim_box(r0, r1, t0, t1, z0, z1, deg):
    """Box r0..r1 radial, t0..t1 tangential (mm), at angle deg."""
    return t_local(box(r0, r1, t0, t1, z0, z1), deg)


def drum_profile():
    bt, bz, bR, bw = P["bm"]
    cx, cz = bt + bR, bz
    a = radians(225.0)
    R = P["drum_r"]
    rf = P["seam_floor_r"]
    zlo = lambda r: P["seam_face_z"][0] - (R - r) * K30      # noqa: E731  seam floor (passage surface)
    rw = P["skirt_r_in"]
    pr = Profile("lower drum")
    pr.pt(bt, bz)
    pr.arc((cx + bR * cos(a), cz + bR * sin(a)), (cx, cz - bR))                 # bellmouth, air side R5
    pr.pt(P["deck_recess"][1], P["deck_recess"][2])                             # recess ceiling z 11.0 to r 37.0
    pr.pt(P["deck_land"][0], P["deck_land"][2])                                 # land z 9.5 r 37.0-38.6
    pr.pt(P["deck_land"][1], P["deck_land"][2])
    pr.pt(P["deck_land"][1], P["deck_z0_outer"])                                # deck underside z 10.2
    pr.pt(rw, P["deck_z0_outer"])
    rc, zc = P["skirt_chamfer"]
    pr.pt(rw, zc)                                                               # skirt inner chamfer (60.0, 2.3) -> (61.0, 0.3)
    pr.pt(rc, P["drum_z0"])
    pr.pt(R, P["drum_z0"], 0.25)
    pr.pt(R, P["seam_face_z"][0], P["up14"]["seam_lip_R"])                      # lower seam lip, R0.3 [audit L-10] (was a sharp 60 deg edge)
    pr.pt(rf, zlo(rf))
    pr.pt(rf, zlo(rf) - LTV)
    pr.pt(rw, zlo(rw) - LTV)
    pr.pt(rw, P["deck_top"][1][2])                                              # wall inner face r 60.0 down to the deck top
    pr.pt(P["deck_top"][1][0], P["deck_top"][1][2])
    pr.pt(P["deck_top"][0][1], P["deck_top"][0][2])
    pr.pt(cx, cz - bR + bw)
    pr.arc((cx + (bR - bw) * cos(a), cz + (bR - bw) * sin(a)), (bt + bw, bz))   # bellmouth, chamber side R4
    return pr


J = P["r4_joint"]


def drum_profile_r4():
    """r4 (R4_joint 2.2): drum_profile() with the ring beam under the deck all round (r 56.6 to the skirt, underside z 8.7, 0.5 x 45
    on its lower inner edge). Everything else of the revolved section is r3."""
    bt, bz, bR, bw = P["bm"]
    cx, cz = bt + bR, bz
    a = radians(225.0)
    R = P["drum_r"]
    rf = P["seam_floor_r"]
    zlo = lambda r: P["seam_face_z"][0] - (R - r) * K30      # noqa: E731
    rw = P["skirt_r_in"]
    (b0, b1), bzu = J["beam"]
    bc = J["beam_chamfer"]
    pr = Profile("r4 lower drum")
    pr.pt(bt, bz)
    pr.arc((cx + bR * cos(a), cz + bR * sin(a)), (cx, cz - bR))
    pr.pt(P["deck_recess"][1], P["deck_recess"][2])
    pr.pt(P["deck_land"][0], P["deck_land"][2])
    pr.pt(P["deck_land"][1], P["deck_land"][2])
    pr.pt(P["deck_land"][1], P["deck_z0_outer"])
    pr.pt(b0, P["deck_z0_outer"])                                               # ring beam
    pr.pt(b0, bzu + bc)
    pr.pt(b0 + bc, bzu)
    pr.pt(rw, bzu)
    rc, zc = P["skirt_chamfer"]
    pr.pt(rw, zc)
    pr.pt(rc, P["drum_z0"])
    pr.pt(R, P["drum_z0"], 0.25)
    pr.pt(R, P["seam_face_z"][0], P["up14"]["seam_lip_R"])
    pr.pt(rf, zlo(rf))
    pr.pt(rf, zlo(rf) - LTV)
    pr.pt(rw, zlo(rw) - LTV)
    pr.pt(rw, P["deck_top"][1][2])
    pr.pt(P["deck_top"][1][0], P["deck_top"][1][2])
    pr.pt(P["deck_top"][0][1], P["deck_top"][0][2])
    pr.pt(cx, cz - bR + bw)
    pr.arc((cx + (bR - bw) * cos(a), cz + (bR - bw) * sin(a)), (bt + bw, bz))
    return pr


def zones():
    """Angles (drum locked) of every claw feature, per block (R4_joint 2.2 table): opening, lead shelf, foot, stop block, the thick
    wall's zone, the closed arc with its rail."""
    A, W = J["lug_angles"], J["lug_w_deg"]
    T, sl, ww, fm = J["turn"], J["open_slack"], J["web_w_deg"], J["foot_margin"]
    zs = []
    for i, a in enumerate(A):
        h = W[i] / 2.0
        j = (i + 1) % len(A)
        nxt_open0 = a + ((A[j] - a) % 360.0) - T - W[j] / 2.0 - sl
        zs.append(dict(a=a, w=W[i], opening=(a - T - h - sl, a - T + h + sl), shelf=(a - T + h + sl, a - h - fm), foot=(a - h - fm, a + h),
                       web=(a + h, a + h + ww), zone=(a - T - h - sl, a + h + ww), closed=(a + h + ww, nxt_open0)))
    return zs


def _sec(r0, r1, z0, z1, a0, a1):
    return sector(r0, r1, z0, z1, 0.5 * (a0 + a1), a1 - a0)


def claw_features():
    """The claws as plain sectors (r0, r1, z0, z1, a0, a1, name), as R4_joint 2.2; the solids add the chamfers, rounds and lead-in."""
    f = []
    dk = P["deck_z0_outer"]
    f0, f1 = J["foot_r"]
    fz0, fz1 = J["foot_z"]
    (b0, b1), bzu = J["beam"]
    for zn in zones():
        f.append((J["shelf_r"], f1 + 1.0, fz0, fz1, zn["shelf"][0], zn["shelf"][1], "shelf"))
        f.append((f0, f1 + 1.0, fz0, fz1, zn["foot"][0], zn["foot"][1], "foot"))
        f.append((J.get("web_r0", f0), f1 + 1.0, fz1, dk + 0.05, zn["web"][0], zn["web"][1], "web"))   # r4 corrections F3: from r 54.2
        f.append((J["wall_r"], f1 + 0.05, fz1, bzu + 0.05, zn["zone"][0], zn["web"][0], "thick wall"))
        f.append((b0, b1 + 0.05, J["rail_z"], bzu + 0.05, zn["closed"][0], zn["closed"][1], "rail"))
    return f


def _round_edges(body, pick, R, what):
    es = [e for e in body.Edges() if pick(e)]
    if not es:
        return body, "%s: no edges" % what
    try:
        f = body.fillet(R, es)
        assert f.isValid() and len(f.Solids()) == 1
        return f, "%s R%.1f (%d edges)" % (what, R, len(es))
    except Exception as ex:  # noqa
        return body, "%s refused (%s)" % (what, type(ex).__name__)


def build_lower_drum():
    """r4 lower drum M-FW01 (R4_joint 2.2): r3 outside, skirt, deck, bellmouth, seam; ring beam; three closed claws (opening, lead
    shelf with lead-in, foot 3.0 thick under the locked lug, stop block 7.9 thick, thick wall 2.5, rail in the closed arc);
    three plunger bosses dia 6.4 with deck pads dia 11 and through holes dia 3.5; three rigid catches for the pilot sleeve;
    four column stubs (dia 9.4, cone, dia 8.4 to z 17.0) with pockets dia 7.0 for the screw heads and sleeve flanges.
    Deleted: hooks, teeth, detent bumps, seat ribs, snap hooks."""
    pr = drum_profile_r4()
    body = pr.revolve()
    adds, cuts, notes = [], [], []
    fz0, fz1 = J["foot_z"]
    f0, f1 = J["foot_r"]
    fc, rr, wr = J["foot_chamfer"], J["foot_root_R"], J["wall_r"]
    zs = zones()
    for (r0, r1, z0, z1, a0, a1, name) in claw_features():
        if name == "foot":
            k = rr * (1 - cos(radians(45)))
            fp = Profile("foot").pt(r0, z0).pt(r1, z0).pt(r1, z1 + rr).pt(wr, z1 + rr).arc((wr - k, z1 + k), (wr - rr, z1)).pt(r0 + fc, z1).pt(r0, z1 - fc)
            sol = fp.revolve(a1 - a0, a0)
        elif name == "thick wall":
            sol = Profile("thick wall").pt(r0, z0).pt(r1, z0 - J["wall_lead"]).pt(r1, z1).pt(r0, z1).revolve(a1 - a0, a0)
        else:
            sol = _sec(r0, r1, z0, z1, a0, a1)
        if name in ("foot", "shelf"):
            ld, la = J["foot_lead"]                                            # lead-in on the shelf's leading (clockwise) end
            lead0 = [zn["shelf"][0] for zn in zs if zn["shelf"][0] - 1e-6 <= a0 <= zn["foot"][1]][0]
            ym, rl0 = 58.0, J["foot_r"][0]
            lead = cq.Solid.extrudeLinear(cq.Wire.makePolygon([V(rl0 - 1, 0, z1 - ld), V(rl0 - 1, radians(la) * ym, z1), V(rl0 - 1, radians(la) * ym, z1 + 2),
                                                               V(rl0 - 1, -1.0, z1 + 2), V(rl0 - 1, -1.0, z1 - ld)], close=True), [], V(r1 - rl0 + 2, 0, 0)).rotate(O, Z, lead0)
            sol = sol.cut(lead)
        adds.append(sol)
    rb, db, zb0, zb1 = J["boss"]
    pd, pz = J["pad"]
    for a in J["lug_angles"]:
        x, y = polar_xy(rb, a)
        bs = cq.Workplane("XY").workplane(offset=zb0).center(x, y).circle(db / 2).extrude(zb1 - zb0).faces("<Z").edges().chamfer(J["boss_chamfer"]).val()
        adds.append(bs)
        adds.append(cylinder(pd / 2, pz, P["deck_z0_outer"] + 0.05, x, y))          # deck pad dia 11, deck 2.1 thick there
        cuts.append(cylinder(J["boss_hole"][0] / 2, zb0 - 0.5, zb1 + 0.5, x, y))      # through hole dia 3.5: the plunger cuts its thread
    ca = J["catches"]
    for ang in ca["angles"]:                                                     # three RIGID catches for the pilot sleeve's flange
        (l0, l1), (cz0, cz1), w = ca["leg_r"], ca["z"], ca["w"]
        leg = rim_box(l0, l1, -w / 2, w / 2, cz0, P["deck_z0_outer"] + 0.05, 0.0)
        catch = rim_box(ca["catch_r"], l0 + 0.05, -w / 2, w / 2, cz0, cz1, 0.0)
        adds.append(t_local(leg.fuse(catch), ang))
    n, pdd, pr_ = P["guard_pips"]
    for i in range(n):
        x, y = polar_xy(pr_, 60.0 * i)
        adds.append(cylinder(pdd / 2, P["guard_z"][1] + P["contact_gap"], P["deck_recess"][2] + 0.05, x, y))
    c = J["col"]
    sd, sz, hd, sz1 = c["stub_d"]
    for ang in c["angles"]:
        x, y = polar_xy(c["r"], ang)
        stub = cylinder(sd / 2, P["deck_top"][1][2] - 0.05, sz, x, y)
        cone = cq.Solid.makeCone(sd / 2, hd / 2, sz1 - sz, V(x, y, sz), Z)
        top = cq.Workplane("XY").workplane(offset=sz1 - 0.02).center(x, y).circle(hd / 2).extrude(c["split_z"] - sz1 + 0.02).faces(">Z").edges().chamfer(c["split_chamfer"]).val()
        adds += [stub, cone, top]
        ch = J["boss_chamfer"]
        pk = cq.Solid.makeCylinder(c["pocket"][0] / 2, c["pocket"][1] - P["deck_z0_outer"] + 1.5, V(x, y, P["deck_z0_outer"] - 1.5), Z)
        pk = pk.fuse(cq.Solid.makeCone(c["pocket"][0] / 2 + ch + 0.5, c["pocket"][0] / 2, ch + 0.5, V(x, y, P["deck_z0_outer"] - 0.5), Z))   # 0.3 x 45 at the mouth
        cuts.append(pk)
        cuts.append(cylinder(J["col_ribs"]["hole_d"] / 2, c["pocket"][1] - 0.1, c["split_z"] + 0.5, x, y))   # r4 corrections F1: dia 5.60, three crush ribs below
        cuts.append(cylinder(5.9 / 2, c["split_z"] - 0.3, c["split_z"] + 0.5, x, y))   # relief dia 5.9 x 0.3 at the joint face (raised nylon round the insert)
    body = fuse_all(body, adds)
    body = cut_all(body, cuts)
    body = fuse_all(body, column_ribs())                                         # r4 corrections F1: the drum halves locate on the four steel barrels
    # R1.0 where each stop block meets the thick wall (upright edge at r 59.0) and the ring beam's underside
    def stop_root(e):
        bb = e.BoundingBox()
        p = e.positionAt(0.5)
        r = sqrt(p.x * p.x + p.y * p.y)
        ang = degrees(atan2(p.y, p.x)) % 360.0
        on_web = any(abs(((ang - zn["web"][1] + 180) % 360) - 180) < 0.3 or abs(((ang - zn["web"][0] + 180) % 360) - 180) < 0.3 for zn in zs)
        upright = bb.zlen > 1.5 and abs(r - wr) < 0.05 and bb.zmin > fz1 - 0.05      # r4 corrections F7: the edge runs z 6.3-8.7 (above the foot's R1.0), 2.4 long
        under_beam = bb.zlen < 0.01 and abs(bb.zmax - J["beam"][1]) < 0.01 and r < wr and r > J["beam"][0][0] + 0.4
        return on_web and (upright if stop_root.kind == "upright" else under_beam)
    stop_root.kind = "under_beam"
    body, note = _round_edges(body, stop_root, J.get("web_beam_R", J["web_root_R"]), "stop block roots under the beam")   # r4 corrections: R0.4 (beam 0.4 over the lug)
    notes.append(note)
    # r4 corrections F7: R1.0 upright where each stop block's face meets the thick wall (r 59.0), z 6.3 (top of the foot's R1.0) up into the
    # beam. OCC's fillet refuses this corner (3 rounds meet there), so the round is added as a filler: the corner square less the R1.0 disc
    # tangent to the stop face and to the wall's cylinder (exact tangency, no sliver)
    R1, wr_ = J["web_root_R"], J["wall_r"]
    xc = sqrt((wr_ - R1) ** 2 - R1 ** 2)
    tp = (xc * wr_ / (wr_ - R1), -R1 * wr_ / (wr_ - R1))                          # tangent point on the wall
    k = 1.0 / sqrt((wr_ - xc) ** 2 + R1 ** 2)
    mid = (xc + R1 * (wr_ - xc) * k, -R1 + R1 * R1 * k)
    far = 0.5 + wr_
    fill = cq.Workplane("XY").workplane(offset=fz1 + R1).moveTo(xc, 0.0).lineTo(far, 0.0).lineTo(far * xc / (wr_ - R1), -far * R1 / (wr_ - R1))\
        .lineTo(*tp).threePointArc(mid, (xc, 0.0)).close().extrude(J["beam"][1] - fz1 - R1 + 0.05).val()
    fillers = [fill.rotate(O, Z, zn["web"][0]) for zn in zs]
    try:
        f_ = fuse_all(body, fillers)
        assert f_.isValid() and len(f_.Solids()) == 1
        body = f_
        notes.append("stop block wall corners R1.0 upright (filler, z %.1f to the beam)" % (fz1 + R1))
    except Exception as ex:  # noqa
        notes.append("stop block wall corners R1.0 NOT made (%s)" % type(ex).__name__)
    assert body.isValid() and len(body.Solids()) == 1, "r4 lower drum is not one valid solid"
    return body, pr, notes


def column_ribs():
    """r4 corrections F1 (BLOCKER of the independent check): three crush ribs in each of the four barrel holes of the lower drum (class R,
    1.0 wide, tips on dia 4.60 against the barrel dia 5.00 0/-0.05), from the pocket floor up
    to the relief under the joint face, with a 0.5 x 45 lead-in at their lower ends: the two drum halves locate on the steel barrels."""
    c, q = J["col"], J["col_ribs"]
    rh, rt = q["hole_d"] / 2.0, q["tip_d"] / 2.0
    z0, z1 = c["pocket"][1], c["split_z"] - 0.3
    rib = cq.Solid.extrudeLinear(cq.Wire.makePolygon([V(rt, -q["tip_w"] / 2, z0), V(rh + 0.05, -q["base_w"] / 2, z0), V(rh + 0.05, q["base_w"] / 2, z0),
                                                      V(rt, q["tip_w"] / 2, z0)], close=True), [], V(0, 0, z1 - z0))
    lead = cq.Solid.makeCone(rh + 0.3, rt - 0.01, q["lead"] + 0.31, V(0, 0, z0 - 0.3), Z)   # inside this cone is removed: 0.5 x 45 lead-in
    rib = rib.cut(lead)
    out = []
    for ang in c["angles"]:
        x, y = polar_xy(c["r"], ang)
        for k in range(q["n"]):
            out.append(rib.rotate(O, Z, ang + 180.0 + 120.0 * k).translate(V(x, y, 0)))
    return out


def plug_solid(x, y):
    """M-F04 plug (r4 corrections F4): pin core dia 3.4 x 1.2 with three crush ribs to dia 4.2 pressed into the plunger hole's top
    (threaded M4 by the plunger: crests dia 3.5, roots 4.0), head dia 5.2 x 1.0 on the boss top. A touch of RTV108 under the head."""
    rb, db, zb0, zb1 = J["boss"]
    pp, head = J["plug_pin"], J["plug"]["head"]
    pin = cylinder(pp["core_d"] / 2, zb1 - pp["length"], zb1 + 0.01, x, y)
    for k in range(pp["n"]):
        r = box(pp["core_d"] / 2 - 0.1, pp["rib_d"] / 2, -pp["rib_w"] / 2, pp["rib_w"] / 2, zb1 - pp["length"] + 0.3, zb1 + 0.01)
        pin = pin.fuse(r.rotate(O, Z, 30.0 + 120.0 * k).translate(V(x, y, 0)))
    tip = cylinder(pp["core_d"] / 2, zb1 - pp["length"], zb1 - pp["length"] + 0.3, x, y)
    return pin.fuse(tip).fuse(cylinder(head[0] / 2, zb1, zb1 + 1.0, x, y)).clean()


def cap_solid(x, y):
    """M-F05 screw cap (brief 10.42 item 2, joint_check F12): a black disc that closes a column pocket's mouth under the low-head
    screw, flush with the deck's underside: core dia 6.6 x 1.0 with three crush ribs to dia 7.4 in the dia 7.0 pocket (0.2 per side,
    class R), the ribs starting above the mouth's 0.3 chamfer. Pressed in with a thumb; a knife tip in the chamfer groove takes it out."""
    cp = J["col"]["cap"]
    z0 = P["deck_z0_outer"]
    cap = cylinder(cp["core_d"] / 2, z0, z0 + cp["t"], x, y)
    for k in range(cp["n"]):
        r = box(cp["core_d"] / 2 - 0.1, cp["rib_d"] / 2, -cp["rib_w"] / 2, cp["rib_w"] / 2, z0 + cp["rib_z0"], z0 + cp["t"])
        cap = cap.fuse(r.rotate(O, Z, 60.0 + 120.0 * k).translate(V(x, y, 0)))
    return cap.clean()


def plunger_solids():
    """BP-72 ball spring plungers as bought (McMaster-Carr 85015A46, data UNCONFIRMED): body M4 (dia 4.0) x 9, slotted at its top
    end; ball dia 2.5. Set: the body's lower end 0.0875 over the tongue (one eighth of a turn back from touching); the ball where
    it rests locked on the detent flank (pushed in 0.59: its lowest point 0.21 under the body's end). Full spheres (J28)."""
    pl = J["plunger"]
    rb = J["boss"][0]
    out = []
    for a in J["lug_angles"]:
        x, y = polar_xy(rb, a)
        z0 = P["hub_top_z"] + J["stop_play"]
        body = cylinder(2.0, z0, z0 + pl["length"], x, y).cut(box(-0.3, 0.3, -2.5, 2.5, pl["length"] - 0.8, pl["length"] + 0.1).translate(V(x, y, z0)).rotate(V(x, y, 0), V(x, y, 1), a))
        zc = z0 - pl["travel"] + 0.59 + pl["ball_d"] / 2
        ball = cq.Solid.makeSphere(pl["ball_d"] / 2, V(x, y, zc), Z, -90, 90, 360)
        out.append(body.fuse(ball))
    return out


def pilot_sleeve():
    """Pilot sleeve M-F02 r4 (R4_joint 2.3): turned 6061-T6, black anodise. Tube r 35.8-37.0 down to z 1.9 with the pilot bore dia
    72.60 from z 1.9 to the shoulder at z 4.6 (0.5 x 45 at its mouth); flange r 35.8-39.1, z 8.5-9.5 (top stepped to z 9.0 inside
    r 36.6 under the guard's ring); rim r 38.7-39.1 up to z 10.1 round the drum's land; three flats to r 38.0 at 0, 120, 240 deg
    (they pass the catches; the sleeve is then turned 60 deg: modelled in its locked place)."""
    q = J["pilot"]
    (f0, f1), (fz0, fz1) = q["flange_r"], q["flange_z"]
    (m0, m1), mz = q["rim"]
    t0, t1 = q["tube_r"]
    rb = q["bore_d"] / 2.0
    bz0, bz1 = q["bore_z"]
    sr, sz = q["top_step"]
    ch = q["bore_chamfer"]
    pr = Profile("pilot sleeve").pt(t0, bz1).pt(rb, bz1).pt(rb, bz0 + ch).pt(rb + ch, bz0).pt(t1, bz0).pt(t1, fz0).pt(f1, fz0).pt(m1, fz0).pt(m1, mz).pt(m0, mz)
    pr.pt(m0, fz1 - 0.03).pt(sr, fz1 - 0.03).pt(sr, sz).pt(t0, sz)
    s = pr.revolve()
    nq = q["notch"]                                                              # r4 corrections JP-1, JP-4: notches 6.6 wide to r 38.0, R1.0 inside
    flats = []                                                                   # corners, straight sides: the 0.8 rim ends square, no feather edge
    for a in q["flats_at"]:
        b = box(q["flats_r"], 45.0, -nq["half_w"], nq["half_w"], fz0 - 1.0, mz + 1.0)
        b = b.fillet(nq["R"], [e for e in b.Edges() if e.BoundingBox().zlen > 1.0 and abs(e.Center().x - q["flats_r"]) < 1e-6])
        flats.append(b.rotate(O, Z, a))
    s = cut_all(s, flats)
    # in the drum it is turned 60 deg after passing the catches: flats at 60 deg from the catches
    return s.rotate(O, Z, 0.0), pr


def build_guard():
    d, t = P["guard_d"], P["guard_t"]
    z0, z1 = P["guard_z"]
    disc = cylinder(d / 2, z0, z1)
    rf0, rf1, hf, pf = P["guard_fine"]
    hc, pc = P["guard_coarse"]
    # P-6: one hole size all over, dia 2.4 on a 2.9 hex pitch (web 0.5 = the sheet), hole edges inside r 35.5, clear of
    # the six pips: 2312 mm2 open inside r 35.5 (the definition's mix of 4 / 4.8 and 2.4 / 3.0 packs to 2172 as drawn,
    # 2364 ideally; V4's 63 % field 2424). Every hole meets the 2.5 rule, so a magnet cannot pass anywhere.
    pitch, redge = 2.9, 35.5
    pips = [polar_xy(P["guard_pips"][2], 60.0 * i) for i in range(P["guard_pips"][0])]
    holes = []
    n = int(d / 2 / pitch) + 2
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            x = pitch * (i + 0.5 * (j % 2))
            y = pitch * 0.8660254 * j
            if sqrt(x * x + y * y) > redge - hf / 2:
                continue
            if any(sqrt((x - a) ** 2 + (y - b) ** 2) < P["guard_pips"][1] / 2 + hf / 2 + 0.5 for a, b in pips):
                continue
            holes.append(cylinder(hf / 2, z0 - 0.1, z1 + 0.1, x, y))
    g = disc.cut(compound(holes))
    return g, disc, len(holes)


def build_sleeve():
    (fr0, fr1), (fz0, fz1) = P["sleeve_flange"]
    (tr0, tr1), (tz0, tz1) = P["sleeve_tube"]
    lr = P["deck_land"][0]
    pr = Profile("inlet sleeve").pt(tr0, tz0).pt(tr1, tz0).pt(tr1, fz0).pt(fr1, fz0).pt(fr1, fz1 - P["contact_gap"])
    pr.pt(lr + 0.03, fz1 - P["contact_gap"]).pt(lr + 0.03, fz1 - 0.5).pt(tr0, fz1 - 0.5)                  # P-3: top z 9.0 under the guard
    return pr.revolve(), pr


def column_sleeve_local():
    """M-S01 r4: flanged, SUS304. Barrel dia 5.0 x 3.10, flange dia 6.6 x 0.60, bore 3.2, overall 3.70; flange at z 0 (its lower
    face), barrel up to z 3.70."""
    sl = J["col"]["sleeve"]
    b = cylinder(sl["d"] / 2, 0.0, sl["length"]).fuse(cylinder(sl["flange_d"] / 2, 0.0, sl["flange_t"]))
    return b.cut(cylinder(sl["bore"] / 2, -1.0, sl["length"] + 1.0))


def build(Pp=None):
    parts = []
    drum, pr, rnotes = build_lower_drum()
    parts.append(Part("M-FW01", "lower-drum", "Lower drum r4: skirt, deck, bellmouth, seam floor with the lip; ring beam; 3 closed claws (feet 3.0 thick under the "
                      "locked lugs, stop blocks 7.9, thick wall 2.5, lead shelves, rails); 3 plunger bosses dia 6.4 with deck pads dia 11 and through holes "
                      "dia 3.5; 3 rigid catches 1.0 thick for the pilot sleeve; guard recess with 6 pips; 4 column stubs (dia 9.4 / 8.4) with pockets dia 7.0 and barrel holes "
                      "dia 5.6 with 3 crush ribs each",
                      "puck", "MJF", "MJF PA12, black, matte as printed", shape=drum, density=P["rho"]["PA12"], profiles=[pr], asm_step="D5", asm_dir=(0, 0, 1),
                      asm_with="drum", owner="puck", rules=dict(wall=1.2, hole=J["boss_hole"][0]),
                      notes="R4_joint.md rev B 2.2, 8.2. Three foot top faces functional: no support marks, no filler; flat within 0.1. Holes dia 3.5 and 5.3 "
                            "and pockets dia 7.0 free of powder; crush ribs not sanded. Pocket floor to joint face 2.50 +0/-0.2. Rounds: " + "; ".join(rnotes)))
    g, gdisc, nh = build_guard()
    parts.append(Part("M-F01", "inlet-guard", "Inlet guard dia 73.3 x 0.5, %d holes dia 2.4 on a 2.9 hex pitch inside r 35.5 (P-6)" % nh,
                      "puck", "SHEET", "304 stainless 0.5, laser cut, deburred", shape=g, density=P["rho"]["SS"],
                      asm_step="D1", asm_dir=(0, 0, 1), asm_with="drum", owner="puck", rules=dict(hole=P["guard_fine"][2], wall=0.5)))
    sl, spr = pilot_sleeve()
    parts.append(Part("M-F02", "pilot-sleeve", "Pilot sleeve r4: turned aluminium; tube r 35.8-37.1 to z 1.9 (skirt 0.80) with the pilot bore dia 72.60 over the hub's register; "
                      "flange r 35.8-39.5 with a rim 0.80 round the drum's land; 3 notches 6.6 wide to r 38.0 with R1.0 corners (pass the catches, then turned 60 deg); bedded in RTV108",
                      "puck", "CNC_AL", "aluminium 6061-T6, black anodise Type II, NO bead blasting", shape=sl, density=P["rho"]["AL"], profiles=[spr],
                      asm_step="D1", asm_dir=(0, 0, 1), asm_turn=60.0, asm_with="drum", owner="puck", rules=dict(wall=0.8),
                      notes="Bore dia 72.60 +0.05/0 Ra 1.6, dimensions after anodising; skirt and rim walls 0.80. Order 2 (one spare). R4_joint 2.3, 8.3; brief 10.37 item 5"))
    gap = P["contact_gap"]
    parts.append(Part("BP-57", "guard-ring", "Silicone ring 0.5 under the guard's rim on the sleeve flange (r 35.8-36.6)", "puck", "CUT", "solid silicone 0.5",
                      shape=ring(J["pilot"]["tube_r"][0] + 0.05, 36.6, J["pilot"]["top_step"][1] + gap, P["guard_z"][0] - gap),
                      density=P["rho"]["SIL"], asm_step="D1", asm_with="drum", owner="puck", bought=True))
    pls = plunger_solids()
    parts.append(Part("BP-72", "ball-plungers", "3 x ball-nose spring plunger M4 x 0.7 x 9, ball dia 2.5, 18-8 stainless, slotted (McMaster-Carr 85015A46)",
                      "puck", "BOUGHT", "18-8 stainless steel", shape=compound(pls), fixed_mass=3 * 0.8, asm_step="D4b", asm_dir=(0, 0, -1), asm_with="drum",
                      owner="puck", bought=True, qty=3,
                      unconfirmed=["85015A46: thread, length, ball, travel 0.8, forces 4.0 / 10.2 N and the slot's end read from a search snippet (R4_joint U1, U2); "
                                   "not in bought/fasteners.py (not a screw, washer or insert); mass 0.8 g each est."]))
    rb, db, zb0, zb1 = J["boss"]
    pin, head = J["plug"]["pin"], J["plug"]["head"]
    head_t = max(head[1], 1.0)                                                   # the definition's 0.6 is under the MJF wall rule (fits.PROCESS min_wall 1.0): 1.0
    plugs = [plug_solid(*polar_xy(rb, a)) for a in J["lug_angles"]]
    parts.append(Part("M-F04", "plunger-plugs", "3 x plug: pin dia 3.4 x 1.2 with 3 crush ribs to dia 4.2 (grip in the plunger hole's threaded top), head dia 5.2 x 1.0 "
                      "(MJF wall rule 1.0), pressed in after the setting with a touch of RTV108 under the head; a pick takes it out",
                      "puck", "MJF", "MJF PA12, black", shape=compound(plugs), density=P["rho"]["PA12"], asm_step="D4c", asm_dir=(0, 0, -1), asm_with="drum",
                      owner="puck", qty=3, rules=dict(wall=1.0), notes="Order 6. R4_joint 2.3; brief 10.37 item 4: crush ribs 1.0 wide (class R), 0.35 per side into the hole's crests; head 1.0 thick (MJF wall rule)"))
    c = J["col"]
    zfl = c["split_z"] - c["sleeve"]["length"]                                   # 13.30: flange's lower face; the screw's head bears on it
    sleeves, screws = [], []
    for ang in c["angles"]:
        x, y = polar_xy(c["r"], ang)
        sleeves.append(column_sleeve_local().translate(V(x, y, zfl)))
        screws.append(F.solid(c["screw"]["pn"], x, y, zfl, up=True))
    parts.append(Part("M-S01", "column-sleeve", "Column sleeve r4, flanged: barrel dia 5.0 x 2.90, flange dia 6.6 x 0.80, bore 3.2, overall 3.70 (x4, z 13.30-17.00): "
                      "screw head, sleeve and insert clamp steel on brass", "puck", "CNC_STEEL", "stainless steel SUS304, no finish (as machined, deburred)",
                      shape=compound(sleeves), density=P["rho"]["SS"], asm_step="D5", asm_with="drum", owner="puck", qty=4, level="real", rules=dict(wall=0.9, hole=3.2),
                      notes="Barrel 5.00 0/-0.05 (gripped by three crush ribs in the lower drum), flange 6.6 +-0.1 x 0.80 +-0.03, overall 3.70 +-0.03, ends square, deburred. Six ordered, four used. R4_joint 7.1, 8.3; brief 10.37 items 1, 5"))
    parts.append(Part("BP-16", "column-screws", F.title(c["screw"]["pn"], 4) + ", head sunk in the lower drum's pockets, on the sleeve flange", "puck", "BOUGHT",
                      F.material(c["screw"]["pn"]) + " (McMaster-Carr %s)" % c["screw"]["pn"], shape=compound(screws), fixed_mass=4 * F.mass(c["screw"]["pn"]),
                      asm_step="D5", asm_dir=(0, 0, 1), asm_with="drum", owner="puck", bought=True, qty=4))
    caps = [cap_solid(*polar_xy(c["r"], ang)) for ang in c["angles"]]
    parts.append(Part("M-F05", "screw-caps", "4 x black cap over a column screw's head: disc dia 6.6 x 1.0 with 3 crush ribs to dia 7.4 in the dia 7.0 pocket, "
                      "flush with the deck's underside; pressed in by thumb, taken out with a knife tip in the mouth's chamfer groove",
                      "puck", "MJF", "MJF PA12, black", shape=compound(caps), density=P["rho"]["PA12"], asm_step="D5", asm_dir=(0, 0, 1), asm_with="drum",
                      owner="puck", qty=4, rules=dict(wall=1.0),
                      notes="Order 8 (four fitted, four spare). Brief 10.37 item 10 and 10.42 item 2: hides the stainless screw heads from below through the glass; "
                            "crush ribs 1.0 wide (class R), 0.2 per side nominal in the pocket's bore"))
    one = column_sleeve_local()
    # the part files of the small parts that come in several identical pieces hold ONE piece (a supplier's upload takes one solid a file;
    # the quantity is typed on the order): the sleeve, one plug and one cap, each on the z axis
    return parts, dict(part_frame={"M-S01:column-sleeve": one, "M-F04:plunger-plugs": plug_solid(0.0, 0.0), "M-F05:screw-caps": cap_solid(0.0, 0.0)},
                       rounds=rnotes, variants={"M-X10": practice_block()})


def practice_block():
    """M-X10 practice block (brief 10.37 item 8; R4_joint hands 11): MJF PA12 black, 20 x 15 x 10, printed with the drum parts and
    ordered twice. The founder first sets two M3 inserts (94459A130, holes dia 4.0 x 5.0) and two M2 inserts (94459A120, dia 3.3 x 4.7)
    with the soldering iron, and screws one ball plunger (85015A46) into the dia 3.5 through hole, before touching the real parts.
    Not part of the assembly (a variant of puck_drum, in its own frame: block from z 0 to 10, holes from the top face)."""
    tb = J["test_block"]
    L_, W_, H_ = tb["size"]
    blk = box(-L_ / 2, L_ / 2, -W_ / 2, W_ / 2, 0.0, H_)
    blk = cq.Workplane("XY").add(blk).edges("|Z").fillet(1.0).val()
    m3, m2 = J["col"]["insert"]["pn"], "94459A120"
    cuts = [F.insert_hole_cutter(m3, -6.0, -3.5, z_open=H_ + 0.5, up=False, extra_depth=0.5), F.insert_hole_cutter(m3, -6.0, 3.5, z_open=H_ + 0.5, up=False, extra_depth=0.5),
            F.insert_hole_cutter(m2, 1.0, -3.5, z_open=H_ + 0.5, up=False, extra_depth=0.5), F.insert_hole_cutter(m2, 1.0, 3.5, z_open=H_ + 0.5, up=False, extra_depth=0.5),
            cylinder(J["boss_hole"][0] / 2, -1.0, H_ + 1.0, 6.5, 0.0)]
    blk = cut_all(blk, cuts)
    return Part("M-X10", "practice-block", "Practice block 20 x 15 x 10: 2 holes dia 4.0 x 5.0 for M3 inserts 94459A130, 2 holes dia 3.3 x 4.7 for M2 inserts 94459A120, "
                "1 through hole dia 3.5 for the ball plunger 85015A46 (first try of the soldering iron and of the plunger's self-cut thread)",
                "puck", "MJF", "MJF PA12, black, matte (print with the drum parts)", shape=blk, density=P["rho"]["PA12"], owner="puck", order=2,
                rules=dict(wall=1.0, hole=3.3), notes="Order 2. Brief 10.37 item 8 (M-X08 and M-X09 are the cartridge's tools). Not in the assembly.")


if __name__ == "__main__":
    ps, D = build()
    for p in ps:
        bb = p.shape.BoundingBox()
        print("%-7s %-16s valid %s %6.2f g  r<=%.1f z %.2f..%.2f" % (p.pn, p.name, p.shape.isValid(), p.mass(), max(bb.xmax, bb.ymax), bb.zmin, bb.zmax))
    print(D)
