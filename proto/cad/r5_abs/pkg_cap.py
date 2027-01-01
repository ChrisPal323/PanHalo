"""CAP: parts A4 to A8 (cap floor, cap chimney, filter frame, grease screen, basket) and tube_features() for the fan unit's tube (A9).

    python3 pkg_cap.py [A4 ...]        writes the STL files and runs the print checks
    python3 check_cap.py               proves the movements by steps
Sizes that both sides of a joint need stand at the top. z 0 = glass top at the hole's edge.
"""
import os
import sys
from math import acos, atan2, cos, degrees, hypot, pi, radians, sin, sqrt

from common import *  # noqa: F401,F403
from common import Part, run

# ---------------------------------------------------------------- twist-lock (chimney A5 in the fan unit's tube A9)
A_LUG = LUG_ANG                                     # 0, 110, 235
TURN = 20.0                                         # the fan unit goes in turned by +20 and is turned clockwise (seen from above) to 0
LUG_TIP, LUG_HW = 38.5, 7.64                        # lug: tip radius, half width in degrees (10 mm)
LUG_Z0, LUG_Z1 = -8.6, -7.2                         # lug's edge at its tip; both faces run at 45 degrees to the root
PK_R = 38.9                                         # pockets in the tube reach this radius
SHELF_LEAD = 0.7                                    # the shelf starts this much lower
TUBE_I, TUBE_O, TUBE_END = R_SPIG_I, R_SPIG_O, Z_SPIG_END
BULB_R, BULB_Z0, BULB_Z1 = 43.0, -6.4, -15.9        # thicker lower end of the tube: 45 degree cone from z -6.4 out to r 43, down to z -15.9
SEAL_R0, SEAL_R1, SEAL_Z = 38.9, 42.0, -13.48       # groove for the bought tube 3.0 x 2.0, open at the bottom
CONE = 24.2                                         # chimney foot: r + z = CONE (45 degrees); the seal presses on it
END_C = TUBE_I + TUBE_END + 0.2                     # the tube's end face runs parallel to it: r + z = 25.0, 0.8 over the foot
# catches
A_CATCH = (90, 270)
ARM_Z0, ARM_Z1 = -0.5, Z_CHIM_TOP                   # the arm lies inside the chimney wall at its top edge (on the bed, bends in the bed plane)
ARM_DEG = 36.0                                      # length from the tooth's middle to the root (21.7 mm)
ARM_RI, ARM_RO, SKIN_R = 33.8, 35.3, 35.8           # arm 1.5 thick, gap 0.5, closed skin 0.9 outside it
TOOTH_R, TOOTH_HW = 38.4, 5.5                       # tooth: tip radius, half width in degrees (7.4 mm)
TOOTH_Z0 = 3.6
STOP = 0.55                                         # the stop lies this many degrees past home
TP_R, TP_B, TP_F = 38.6, TOOTH_HW + 0.55, TOOTH_HW + 0.55 + STOP      # pocket in the tube, blind (0.9 of wall stays): behind and in front of the tooth


def swirl(prof, a0, a1, n):
    """solid through the outlines prof(angle) = [(r, z), ...] at n + 1 angles: smooth ramps on a round part"""
    ws = []
    for i in range(n + 1):
        a = a0 + (a1 - a0) * i / n
        ws.append(cq.Wire.makePolygon([V(r * cos(radians(a)), r * sin(radians(a)), z) for r, z in prof(a)], close=True))
    return cq.Solid.makeLoft(ws, n < 2)


def turned_body(pr):
    """pr.revolve(), but every rounding is a chain of straight lines, 0.005 off the arc at the most: cones instead of ring faces. OCC meshes a
    ring face with coarse teeth (0.17 on the basket's edge) whatever fineness it is asked for; cones come out true"""
    pts = []
    for q in pr.prims():
        pts.append(q[1])
        if q[0] == "A":
            (x0, y0), (xm, ym), (x1, y1) = q[1:]
            hx, hy, sg = (x0 + x1) / 2, (y0 + y1) / 2, hypot(x1 - x0, y1 - y0) / 2
            h = hypot(xm - hx, ym - hy)                                             # height of the arc over its chord; the roundings are all under 180 degrees
            r = (sg * sg + h * h) / 2 / h
            cx, cy = xm + (hx - xm) * r / h, ym + (hy - ym) * r / h
            a0 = atan2(y0 - cy, x0 - cx)
            sw = (atan2(y1 - cy, x1 - cx) - a0 + 3 * pi) % (2 * pi) - pi
            n = max(2, int(abs(sw) / (2 * acos(1 - 0.005 / r))) + 1)
            pts += [(cx + r * cos(a0 + sw * i / n), cy + r * sin(a0 + sw * i / n)) for i in range(1, n)]
    return poly_profile(pts, pr.name).revolve()


def arcs(pts, mid, half):
    """the outline pts (r, z) turned over mid +- half degrees"""
    w = cq.Wire.makePolygon([V(r, 0, z) for r, z in pts], close=True)
    return rot(cq.Solid.revolve(w, [], 2.0 * half, O, Z), mid - half)


def tube_features(body):
    """Lower end of the fan unit's tube. body: part A9 with a plain tube r 37.1 to 39.5 that ends anywhere between z 6 and -12.3.
    Returns it with the thick end, the three lug pockets, the groove for the tube-end seal and the two blind catch pockets."""
    body = body.cut(ring(TUBE_I - 1.0, BULB_R + 3.0, -30, BULB_Z0 + 0.4))
    pts = [(TUBE_I, 5.0), (TUBE_O, 5.0), (TUBE_O, BULB_Z0), (BULB_R, BULB_Z0 - (BULB_R - TUBE_O)), (BULB_R, BULB_Z1 + 0.4), (BULB_R - 0.4, BULB_Z1), (SEAL_R1, BULB_Z1),
           (SEAL_R1, SEAL_Z), (SEAL_R0, SEAL_Z), (SEAL_R0, END_C - SEAL_R0), (TUBE_I, END_C - TUBE_I)]
    body = fuse_all(body, [poly_profile(pts, "tube end").revolve()])
    ri = TUBE_I - 0.6
    shelf = lambda r: LUG_Z0 - LUG_TIP + r                                          # noqa: E731  45 degree face the lug rests on
    roof = lambda r: LUG_Z1 + LUG_TIP - r + 0.9                                     # noqa: E731
    cuts = []
    e = LUG_HW + 0.6                                # half width of the way in
    for a in A_LUG:
        cuts.append(arcs([(ri, -20), (PK_R, -20), (PK_R, roof(PK_R)), (ri, roof(ri))], a - TURN, e))
        pocket = lambda dz: [(ri, shelf(ri) - dz), (PK_R, shelf(PK_R) - dz), (PK_R, roof(PK_R)), (ri, roof(ri))]     # noqa: E731,B023
        a0, a1, a2 = a - TURN + e - 0.5, a - TURN + e + 5.0, a + LUG_HW + STOP       # stop at a2
        cuts.append(arcs(pocket(0), (a1 + a2) / 2, (a2 - a1) / 2))
        cuts.append(swirl(lambda t: pocket(SHELF_LEAD * (a1 - t) / (a1 - a0)), a0, a1, 1))      # noqa: B023  lead-in ramp
    for a in A_CATCH:
        z = 1.6                                     # lower edge at the bore; rises outward at 45 degrees
        cuts.append(arcs([(ri, z - TUBE_I + ri), (TP_R, z + TP_R - TUBE_I), (TP_R, 7.0), (ri, 7.0)], a + (TP_F - TP_B) / 2, (TP_F + TP_B) / 2))
    return cut_all(body, cuts, sequential=True)


def plain_tube(z1=9.0):
    """stand-in for A9 in the checks"""
    return tube_features(ring(TUBE_I, TUBE_O, -6.0, z1))


# ---------------------------------------------------------------- A5 chimney
FOOT_R, FOOT_Z = 43.9, -20.2                        # lower edge of the chimney's 45 degree foot
FOOT_IN = CONE - 2.2 * sqrt(2)                      # bore of the foot: wall 2.2 square to it
A_KEY, KEY_W = (45, 150, 300), 5.0                  # three keys at uneven angles: the foot fits into the floor one way only
A_NUB = (0, 105, 225)                               # three small nubs hold it before (and without) glue
RM = (ARM_RI + ARM_RO) / 2
ARM_E, REC_E = 11.0, 13.1                           # end of the arm and of its recess, degrees past the tooth's middle


def _recess():
    """what is taken out of the wall for one catch arm, in the frame 'tooth at angle 0, root at -ARM_DEG'. A closed skin stays outside:
    the recess closes from it inward at 45 degrees, so nothing hangs in the air."""
    z = ARM_Z0 - 0.5
    rec = arcs([(33.0, 9), (SKIN_R, 9), (SKIN_R, z), (33.0, z - SKIN_R + 33.0)], (REC_E - ARM_DEG) / 2, (REC_E + ARM_DEG) / 2)
    x, y = polar_xy(SKIN_R - 0.5, -ARM_DEG)
    # window for the tooth, with a 45 degree gable
    h, zt = TOOTH_R * sin(radians(TOOTH_HW)) + 0.5, TOOTH_Z0 - 0.4
    w = cq.Wire.makePolygon([V(33, y_, z_) for y_, z_ in ((-h, 12), (-h, zt), (0, zt - h), (h, zt), (h, 12))], close=True)
    return [rec, cylinder(0.5, z, 9, x, y), cq.Solid.extrudeLinear(w, [], V(8, 0, 0))]


HOOK = ((34.6, 9.0), (29.0, 17.5), (21.6, 28.0), (18.6, 44.0), (18.4, 60.0))      # middle line of the finger hook (radius, degrees past the tooth): 13 to 14 free behind it


def _arm():
    """arm with tooth outward and finger hook inward; its root swells a little into the bore"""
    ri = lambda t: ARM_RI if t > -26 else (ARM_RI - 0.7 * sin(radians((-26 - t) / 11.0 * 90)) if t > -37 else 33.1 + 1.3 * (1 - cos(radians((-37 - t) / 9 * 90))))     # noqa: E731
    sec = lambda ro: (lambda t: [(ri(t), ARM_Z1), (ro - 0.25, ARM_Z1), (ro, ARM_Z1 - 0.25), (ro, ARM_Z0), (ri(t), ARM_Z0)])      # noqa: E731  small bevel at the bed: the gap stays open
    beam = fuse_all(arcs(sec(ARM_RO)(0), (ARM_E - 26) / 2, (ARM_E + 26) / 2), [swirl(sec(ARM_RO), -ARM_DEG, -26, 6)])
    beam = beam.cut(arcs([(ARM_RI - .3, ARM_Z0 + .8), (ARM_RI + .6, ARM_Z0 - .1), (ARM_RI - .3, ARM_Z0 - .1)], 0, 15))      # lead for the filter's posts
    pad = swirl(sec(34.9), -46, -ARM_DEG + 0.0, 6)
    pad = pad.cut(ring(R_CHIM_I + 0.3, 50, ARM_Z0 - 1, 9).intersect(sector(30, 50, -5, 12, -46, 4)))
    lead = ARM_Z1 - 0.5
    tooth = arcs([(ARM_RO - 0.5, ARM_Z1), (R_CHIM_O - 0.5, ARM_Z1), (TOOTH_R, lead - (TOOTH_R - R_CHIM_O)), (TOOTH_R, TOOTH_Z0), (ARM_RO - 0.5, TOOTH_Z0)], 0, TOOTH_HW)
    p = [V(*polar_xy(r, a), ARM_Z0) for r, a in HOOK]
    w = cq.Wire.assembleEdges([cq.Edge.makeSpline(p)]).offset2D(1.15, "arc")[0]
    hook = cq.Solid.extrudeLinear(w, [], V(0, 0, ARM_Z1 - ARM_Z0)).cut(ring(ARM_RO, 45, -5, 12))
    s = fuse_all(beam, [tooth, hook]).Solids()
    assert len(s) == 1 and s[0].isValid(), "catch arm"
    return s[0], pad


def lugs(r0=36.0):
    """the chimney's three lugs: both long faces at 45 degrees"""
    k = LUG_TIP - r0
    return [arcs([(r0, LUG_Z0 - k), (LUG_TIP, LUG_Z0), (LUG_TIP, LUG_Z1), (r0, LUG_Z1 + k)], a, LUG_HW) for a in A_LUG]


def chimney(press=0.0):
    """press: how far the two teeth are pushed in (mm), the arms turned about their roots"""
    c = 0.3
    pr = Profile("chimney").pt(R_CHIM_I + c, ARM_Z1).pt(R_CHIM_O - c, ARM_Z1).pt(R_CHIM_O, ARM_Z1 - c).pt(R_CHIM_O, CONE - R_CHIM_O, 1.0)
    pr.pt(FOOT_R, CONE - FOOT_R).pt(FOOT_R, FOOT_Z).pt(FOOT_IN - FOOT_Z, FOOT_Z).pt(R_CHIM_I, FOOT_IN - R_CHIM_I, 8.0).pt(R_CHIM_I, ARM_Z1 - c)
    arm, pad = _arm()
    flip = lambda s: s.mirror("XZ")                                                 # noqa: E731
    both = lambda s: [rot(s, 90), rot(flip(s), 270)]                                # noqa: E731
    body = fuse_all(turned_body(pr), lugs() + both(pad))
    cuts = [q for s in _recess() for q in both(s)] + [rbox(42.2, 46, KEY_W + 0.4, -24, -17, a) for a in A_KEY]
    body = cut_all(body, cuts, sequential=True)
    if press:                                                                       # for the checks only: the arms as separate pieces
        px, py = polar_xy(RM, -ARM_DEG)
        d = 2 * RM * sin(radians(ARM_DEG / 2))
        arm = arm.rotate(V(px, py, 0), V(px, py, 1), degrees(press / d / cos(radians(ARM_DEG / 2))))
        return compound([body] + both(arm))
    return fuse_all(body, both(arm))


def bed_strips():
    """one layer on the bed in front of each tooth window: closes the ring there, so that the slicer's outer brim stays outside. It touches neither
    tooth nor arm (0.6 free on the bed, 0.35 at the nearest) and lies in the brim, with which it is cut off"""
    z0, z1, h = ARM_Z1 - 0.2, ARM_Z1, 11.0
    bow = lambda a: arcs([(36.9, z0), (37.8, z0), (37.8, z1), (36.9, z1)], a, h)     # noqa: E731
    end = lambda a: arcs([(36.0, z0), (37.0, z0), (37.0, z1), (36.0, z1)], a, 1.6)   # noqa: E731  grips the wall beside the window
    return [fuse_all(bow(a), [end(a - h + 1.6), end(a + h - 1.6)]) for a in A_CATCH]


# ---------------------------------------------------------------- A4 cap floor
CF_TOP, CF_T = -16.8, 2.0                           # flat top face (on the bed) and floor thickness
CF_LOW = CF_TOP - CF_T
COL_Z = -21.6                                       # lower edge of the collar round the chimney's foot; its two gates let the filter's beam through
SK_END = Z_SKIRT_END - 2.5                          # everything of the filter sits 2.5 lower than in R5
RIB_IN = 1.8                                        # half gap between the two ribs that guide the filter's beam (beam 3.0)
PIP_R, PIP_Z, PIP_HW = 75.1, -27.9, degrees(3.0 / 74.0)     # pip: tip radius, height of its bearing edge at the tip (45 degrees from there to the root)


def pips(r0=73.0):
    """the three pips on which the basket hangs: bearing face at 45 degrees"""
    return [arcs([(r0, PIP_Z + PIP_R - r0), (PIP_R, PIP_Z), (PIP_R, PIP_Z - 0.9), (r0, PIP_Z - 0.9)], a, PIP_HW) for a in A_PIP]


def floor_():
    f = CONE + 0.14
    rc = FOOT_R + 0.2
    pts = Profile("cap floor").pt(41.6, CF_TOP).pt(75.8, CF_TOP).pt(76.2, CF_TOP - 0.4).pt(76.2, -19.0).pt(R_SKIRT_O, -21.6, 2.0).pt(R_SKIRT_O, SK_END).pt(R_SKIRT_I, SK_END)
    pts.pt(R_SKIRT_I, CF_LOW, 1.5).pt(46.3, CF_LOW, 0.8).pt(46.3, COL_Z).pt(rc, COL_Z).pt(rc, f - rc).pt(41.6, f - 41.6)
    body = turned_body(pts)
    more = []
    rib = [(46.0, CF_LOW + .3), (R_SKIRT_I + .3, CF_LOW + .3), (R_SKIRT_I + .3, COL_Z), (46.0, COL_Z)]
    more += [radial_prism(rib, 1.6, a) for a in range(0, 360, 30) if a not in A_TAB]
    for a in A_TAB:
        more += [rot(xz_prism(rib, s * (RIB_IN + 0.8) - 0.8, s * (RIB_IN + 0.8) + 0.8), a) for s in (-1, 1)]
    ball = cq.Solid.makeSphere(RO - TG, V(0, 0, ZC), Z, -90, 90, 360)
    finger = [(75.0, CF_TOP), (80.6, CF_TOP), (80.6, -18.8), (76.4, -21.0), (72.5, -21.0)]
    fing = [radial_prism(finger, 1.8, a + 15).intersect(ball) for a in range(0, 360, 30)]
    more += pips()
    z = FOOT_Z - 0.05
    more += [arcs([(rc + .3, z + .3), (rc - 0.5, z - 0.5), (rc + .3, z - 1.3)], a, 5.0) for a in A_NUB]
    more += [rbox(42.4, 45.5, KEY_W, COL_Z, CF_LOW + 0.6, a).intersect(poly_profile([(42.4, f - 42.4 + .3), (45.5, -18), (45.5, COL_Z), (42.8, COL_Z), (42.4, COL_Z + 0.4)]).revolve()) for a in A_KEY]
    body = fuse_all(body, more + [x for x in fing])
    return cut_all(body, [rot(box(42, 48, -RIB_IN, RIB_IN, COL_Z - 1, CF_LOW), a) for a in A_TAB], sequential=True)


# ---------------------------------------------------------------- A6 filter frame
FR_Z0, FR_FL, FR_TOP = -34.1, -32.5, -24.1          # lower face, top of the flange (seat of the filter seal), top of the ring
FR_R = 73.0
WEB = 3.0
POST_RO, POST_WD, POST_TH, POST_TOP = 33.45, 8.0, 2.4, 5.0


def frame():
    body = poly_profile([(67.3, FR_Z0), (FR_R - 0.4, FR_Z0), (FR_R, FR_Z0 + 0.4), (FR_R, FR_FL), (68.6, FR_FL), (68.6, FR_TOP), (67.3, FR_TOP)]).revolve()
    half = [(67.9, FR_Z0), (67.9, -21.4), (67.1, -20.6), (44.7, -20.6), (44.7, -22.0), (36.0, -22.0), (33.6, -19.6), (32.0, -19.6), (32.0, 3.0), (27.0, -2.0), (27.0, -11.0), (23.0, -15.0)]
    web = xz_prism(half + [(-x, z) for x, z in reversed(half)], -WEB / 2, WEB / 2)
    soft = [e for e in web.Edges() if abs(e.tangentAt(.5).y) > .9 and abs(abs(e.Center().x) - 27) < .1 or abs(e.tangentAt(.5).y) > .9 and abs(abs(e.Center().x) - 23) < .1]
    web = web.fillet(3.0, soft)
    add_ = [rot(web, 90)]
    h = POST_WD / 2
    for a in A_TAB:
        w = cq.Wire.makePolygon([V(POST_RO - POST_TH, y, z) for y, z in
                                 ((-WEB / 2, -24.4), (WEB / 2, -24.4), (h, -24.4 + h - WEB / 2), (h, POST_TOP - 1), (h - 1, POST_TOP), (1 - h, POST_TOP), (-h, POST_TOP - 1), (-h, -24.4 + h - WEB / 2))], close=True)
        p = cq.Solid.extrudeLinear(w, [], V(POST_TH + 1, 0, 0)).intersect(cylinder(POST_RO, -30, 10))
        add_.append(rot(p, a))
    return fuse_all(body, add_)


# ---------------------------------------------------------------- A7 grease screen, A8 basket
SCR_R, SCR_T, SCR_Z1 = 73.65, 0.8, FR_Z0            # the frame stands on the screen's closed edge, the screen on the basket's ledge
HEX, HEX_WEB, SCR_FIELD = 2.4, 0.9, 69.6            # holes across flats, bars between, radius of the pierced field


def screen():
    from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeFace, BRepBuilderAPI_MakePolygon
    from OCP.gp import gp_Dir, gp_Pln, gp_Pnt
    p, z = HEX + HEX_WEB, SCR_Z1 - SCR_T
    k = HEX / 2 / cos(radians(30))
    mk = BRepBuilderAPI_MakeFace(gp_Pln(gp_Pnt(0, 0, z), gp_Dir(0, 0, 1)), cq.Wire.makeCircle(SCR_R, V(0, 0, z), Z).wrapped, True)
    n = int(SCR_FIELD / p) + 3
    for j in range(-n, n + 1):
        for i in range(-n, n + 1):
            x, y = p * (i + (j % 2) / 2), p * j * cos(radians(30))
            if hypot(x, y) + k <= SCR_FIELD:
                w = BRepBuilderAPI_MakePolygon()
                for q in range(6):
                    w.Add(gp_Pnt(x + k * sin(radians(60 * q)), y + k * cos(radians(60 * q)), z))        # runs the other way round: a hole
                w.Close()
                mk.Add(w.Wire())
    return cq.Solid.extrudeLinear(cq.Face(mk.Face()), V(0, 0, SCR_T))


def screen_plain():
    return cylinder(SCR_R, SCR_Z1 - SCR_T, SCR_Z1)


BK_R, BK_RI, BK_TOP, BK_BOT, BK_FL = 76.6, 74.0, -24.8, -47.5, -46.1
APEX_R, APEX_Z, FLANK = 50.0, -37.9, 2.2            # raised ring: 45 degree flanks, 2.2 measured upright = 1.56 square to the flank
SL_W, SL_R0, SL_R1 = 3.0, 43.05, 50.7                # 48 air slots, cut upright through the inner flank and the crest: they have no roof to hang
BK_SLOT_R = 75.5


def basket():
    lz = SCR_Z1 - SCR_T                                                             # ledge under the screen
    pr = Profile("basket").pt(0, BK_BOT)
    pr.pt(APEX_R - (APEX_Z - FLANK - BK_BOT), BK_BOT).pt(APEX_R, APEX_Z - FLANK).pt(APEX_R + (APEX_Z - FLANK - BK_BOT), BK_BOT)
    pr.pt(BK_R - 1.2, BK_BOT).pt(BK_R, BK_BOT + 1.2).pt(BK_R, BK_TOP, 0.6).pt(BK_RI, BK_TOP, 0.6).pt(BK_RI, lz).pt(71.4, lz).pt(71.4, lz - 0.6).pt(74.8, lz - 4.0, 2.0)
    pr.pt(74.8, BK_FL, 3.0).pt(APEX_R + (APEX_Z - BK_FL), BK_FL, 2.0).pt(APEX_R, APEX_Z, 1.0).pt(APEX_R - (APEX_Z - BK_FL), BK_FL, 2.0).pt(0, BK_FL)
    body = turned_body(pr)
    s = cq.Workplane("XY").slot2D(SL_R1 - SL_R0, SL_W).extrude(13).translate(((SL_R0 + SL_R1) / 2, 0, BK_BOT - 1)).val()
    body = body.cut(compound([rot(s, 360.0 * i / N_SLOT + 3.75) for i in range(N_SLOT)]))
    nub = [arcs([(BK_RI + .3, -34.1), (73.4, -33.2), (73.4, -33.0), (BK_RI + .3, -32.1)], a, 3.0) for a in (90, 210, 330)]
    body = fuse_all(body, nub)
    # way of the pips: in from above, up a ramp, over the crest, drop 1.0 into the pocket (blind: nothing shows outside)
    ri, zl = 73.0, PIP_Z - 0.9 - 1.9
    prof = lambda d: [(ri, PIP_Z + PIP_R - ri - d), (BK_SLOT_R, PIP_Z + PIP_R - BK_SLOT_R - d), (BK_SLOT_R, zl), (ri, zl)]      # noqa: E731
    cuts = []
    t0, t1, t2, t3, t4 = -PIP_HW - 0.25, PIP_HW + 0.3, 5.4, 11.9, 18.1
    for a in A_PIP:
        c = [arcs(prof(0), a + (t0 + t1) / 2, (t1 - t0) / 2), arcs(prof(1.0), a + (t1 - .3 + t2 + .1) / 2, (t2 + .1 - t1 + .3) / 2)]
        c.append(swirl(lambda t: prof((a + t3 - t) / (t3 - t2)), a + t2, a + t3, 4))    # noqa: B023
        c.append(sector(ri, BK_SLOT_R, zl, BK_TOP + 1, a + (t3 - .1 + t4) / 2, t4 - t3 + .1))
        cuts += c
    return cut_all(body, cuts, sequential=True)


# ---------------------------------------------------------------- bought pieces, drawn as they sit (for pictures and the whole-lid check)
def bought():
    pk = R5.pack().translate(V(0, 0, -2.5))
    pk = pk.cut(box(-WEB / 2 - .1, WEB / 2 + .1, -80, 80, -40, 0))
    fs = R5.oval_ring(71.3, FR_FL, SK_END, 4.6, 0.5)
    ts = ring(SEAL_R0 + .05, SEAL_R1 - .05, SEAL_Z - 2.7, SEAL_Z)                   # simplified: squeezed tube
    ts = ts.intersect(poly_profile([(38, 0), (38, CONE - 38), (43, CONE - 43), (43, 0)]).revolve())
    return [("8 pleated filter, two halves", pk), ("9 filter seal", fs), ("10 tube-end seal", ts)]


def parts(only=()):
    rows = [
        ("A4", "cap-floor", floor_, [("x", 180)], GRAPHITE2,
         "The slot floor is flat instead of a shallow cone. The twelve ribs that touch the glass stand just outside the nozzle instead of in it.", {}),
        ("A5", "cap-chimney", chimney, [("x", 180)], GRAPHITE2,
         "Split off the cap and glued into the floor for good. The two lock catches bend sideways inside the wall instead of upright tabs; two finger hooks release them.", {"brim": 5, "brim_type": "outer only"}),
        ("A6", "filter-frame", frame, [], (0.55, 0.57, 0.60, 1),
         "The cross beam reaches down to the bed and divides the filter in two halves; its raised middle is the grip.", {}),
        ("A7", "grease-screen", screen, [], (0.55, 0.57, 0.58, 1), "Printed grid with a closed edge instead of an etched steel disc. Clicks under three nubs of the basket.", {}),
        ("A8", "basket", basket, [], STEEL,
         "Flat bottom over the whole width; the 48 air slots sit in a raised ring, so the grease stays in the dish and in the outer trough. The hook slots do not show outside.", {}),
    ]
    more = {"A5": dict(sup=bed_strips(), remove="Two strips one layer thick in front of the teeth: they lie in the brim and come off with it.")}
    return [Part(no, name, 1, f(), ops, col, note, st, **more.get(no, {})) for no, name, f, ops, col, note, st in rows if not only or no in only]


def clean_stl(s, f, *_):
    """fine_stl; the basket's mesh then loses the thousands of needle triangles that OCC leaves round the slots (0.002 at most): the slicer
    took a few of them for overhangs"""
    from pkg_lid import _stl, fine_stl
    if len(s.Solids()) > 1:                                                         # A5 with its two strips: one skin
        s = fuse_all(s.Solids()[0], s.Solids()[1:])
        assert len(s.Solids()) == 1 and s.isValid(), "strips"
    big = len(s.Faces()) > 250 and s.BoundingBox().zlen > 5
    if big:
        _stl(s, f, 0.01, 0.05, False, False)
    else:
        fine_stl(s, f)
    if big:
        import manifold3d
        import numpy as np
        import trimesh
        m = trimesh.load(f)
        m.merge_vertices(digits_vertex=5)
        q = manifold3d.Manifold(manifold3d.Mesh64(np.asarray(m.vertices), np.asarray(m.faces, np.uint64)))
        assert q.status() == manifold3d.Error.NoError and abs(q.volume() - s.Volume()) < 2e-3 * s.Volume(), f
        q = q.simplify(0.002).to_mesh64()
        trimesh.Trimesh(np.asarray(q.vert_properties)[:, :3], np.asarray(q.tri_verts), process=False).export(f)


if __name__ == "__main__":
    import pkg_lid  # noqa: F401  before the next line: it keeps the original export
    cq.Shape.exportStl = clean_stl
    code = run("cap", parts(sys.argv[1:]), sys.argv[1:])
    f = os.path.join(OUT, "brep", "A5_cap-chimney.brep")                            # read back, one flat face of it fails the check: mend and write again
    s = cq.Shape.importBrep(f)
    if not s.isValid():
        s.fix().exportBrep(f)
        assert cq.Shape.importBrep(f).isValid(), "A5 brep"
    sys.exit(code)
