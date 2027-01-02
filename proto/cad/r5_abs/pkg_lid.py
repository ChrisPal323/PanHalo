"""R5 in ABS, package LID, cut for a 220 x 220 bed: A1 + A17 dome quarters, A2 + A18 pan rim quarters, A3 spring ring
(definition: ../../docs/r5_abs/DEFINITION.md, hand-over: HANDOVER_lid.md).

    python3 pkg_lid.py [A1 A2 A3 A17 A18]      writes out/stl, out/brep, out/lid.json and prints the print checks
    python3 check_lid.py               the proofs of fit, motion, seats and spring
"""
import sys
from common import *  # noqa: F401,F403
from math import asin, atan2, cos, degrees, hypot, radians, sin, sqrt, tan  # noqa: E402

GLASS_LOOK = (0.80, 0.84, 0.86, 1)

# ------------------------------------------------------------------------------------------------ A1, A17 dome: four quarters (dome_half is the shape they are cut from)
Z_T = -65.2                     # flat top of the pan rim
# The halves meet on plain flat faces in the plane x = 0: each half stands on the bed with its full wall, nothing thin and nothing in the air. Two pieces of
# the owner's own 1.75 filament in each arm line the faces up; ABS glue joins them for good (the real dome is one piece).
R_PIN = (60.0, 112.0)           # places of the pins along the arm
D_PIN, L_PIN, H_PIN = 2.1, 12.0, 6.5     # hole for 1.75 filament as drawn; on the slicer's lines it comes out about 0.10 to 0.14 smaller, so a pin should slide in by hand without drilling; length of the piece, depth of the hole in each piece
PIN_IN, BOSS_R = 2.05, 2.0      # hole's middle under the outside, radius of the little swelling on the inside: walls 1.0
C_SEAM = 0.3                    # 45 degree edge along the seam: takes the first layer's squash
C_HOLE = 0.8                    # 45 degree edges of the hole, above and below: they leave only 1.4 of the arch for the support
S_IN = 1.20                     # the underside ends in a straight cone (50 degrees from the print's vertical) instead of running on to 55
RA = (RO - TG) * S_IN / hypot(1, S_IN)
R_FT = 139.6                    # the foot's outside
Z_CONE, Z_TIP = -66.4, -67.2    # the foot's 45 degree seat cone, on which the lid stands in the rim: it presses the halves together
A_LUG, W_LUG = (60, 120, 240, 300), 10.0    # four lugs on the foot, pointing inward: nothing of the lock is seen from above
R_LUG, Z_LUG = 135.2, -67.2     # lug's inner face, top face


def r_in(z):
    """underside of the foot"""
    return RA + (gu(RA) - z) / S_IN


def dome_profile():
    m = (R_HOLE + R_FT) / 2
    c = C_HOLE
    p = Profile("dome").pt(R_HOLE, -c).pt(R_HOLE + c, go(R_HOLE + c)).arc((m, go(m)), (R_FT, go(R_FT))).pt(R_FT, Z_CONE).pt(R_FT + Z_TIP - Z_CONE, Z_TIP).pt(r_in(Z_TIP), Z_TIP).pt(RA, gu(RA))
    m = (R_HOLE + RA) / 2
    return p.arc((m, gu(m)), (R_HOLE + c, gu(R_HOLE + c))).pt(R_HOLE, gu(R_HOLE) + c)


def pin_axes():
    """(y, z) of the pins in the plane x = 0"""
    out = []
    for r in R_PIN:
        k = (RO - PIN_IN) / RO
        out += [(q * r * k, ZC + (go(r) - ZC) * k) for q in (1, -1)]
    return out


def pins():
    """all 10 pieces of filament in the closed dome: 4 straight and 4 slanted ones in the seam x = 0, 2 straight ones in the seam y = 0"""
    g = [cq.Solid.makeCylinder(1.75 / 2, L_PIN, V(-L_PIN / 2, y, z), V(1, 0, 0)) for y, z in pin_axes()]
    g += [cq.Solid.makeCylinder(1.75 / 2, L_PIN, V(q * x, -L_PIN / 2, z), V(0, 1, 0)) for x, z in pin_axes_y() for q in (1, -1)]
    return compound(g + [lock_pin(c, e) for c, e in lock_axes()])


def lug():
    """the lug at +60 degrees of the half on +x. Its lower end in print grows out of the foot at 50 degrees"""
    p = [(r_in(-66.0) + 0.6, -66.0), (r_in(Z_LUG), Z_LUG), (R_LUG, Z_LUG), (R_LUG, -68.0), (R_LUG + 1.8, -69.8), (138.2, -69.8), (R_FT, -68.4), (R_FT, -66.0)]
    s = cq.Solid.revolve(cq.Wire.makePolygon([V(r, 0, z) for r, z in p], close=True), [], W_LUG, O, Z).rotate(O, Z, 60 - W_LUG / 2)
    x, y = polar_xy(r_in(Z_TIP), 60 + W_LUG / 2)
    k = 1.15
    s = s.cut(cq.Solid.extrudeLinear(cq.Wire.makePolygon([V(x, y, -80), V(x + 20, y - 20 * k, -80), V(x - 20, y - 20 * k, -80), V(x - 20, y, -80)], close=True), [], V(0, 0, 30)))
    return s.cut(cq.Solid.extrudeLinear(cq.Wire.makePolygon([V(x, 60, Z_TIP), V(x + 10, 60, Z_TIP - 10 * k), V(x - 20, 60, Z_TIP - 10 * k), V(x - 20, 60, Z_TIP)], close=True), [], V(0, 90, 0)))


def dome_half():
    """the half on +x; the other one is the same part turned 180 degrees"""
    X = V(1, 0, 0)
    a = dome_profile().revolve().intersect(box(0, 200, -200, 200, -100, 20))
    q = lug()
    a = fuse_all(a, [q, q.mirror("XZ")])
    # the 0.3 edge runs round the whole face that lies on the bed, also round its two short ends (the foot's cone and tip, the hole's edge):
    # the first layer's squash would otherwise stand out on the cone the dome sits on and in the hole
    seam = [e for e in a.Edges() if abs(e.BoundingBox().xmax) < 1e-6 and abs(e.BoundingBox().xmin) < 1e-6]
    assert len([e for e in seam if e.geomType() == "CIRCLE" and e.Length() > 60]) == 4, "seam edges"
    a = a.chamfer(C_SEAM, None, seam)
    assert a.isValid() and len(a.Solids()) == 1, "seam edge"
    H = H_PIN
    boss = [cq.Solid.makeCylinder(BOSS_R, H + 0.5, V(0, y, z), X).fuse(cq.Solid.makeCone(BOSS_R, 0.5, 1.5, V(H + 0.5, y, z), X)) for y, z in pin_axes()]
    inner = cq.Solid.makeSphere(RO - 0.6, V(0, 0, ZC), Z, -90, 90, 360)              # nothing of the swelling reaches the outside or the seam's edge
    a = fuse_all(a, [q.intersect(inner) for q in boss])
    hole = [cq.Solid.makeCylinder(D_PIN / 2, H, V(0, y, z), X).fuse(cq.Solid.makeCone(D_PIN / 2 + 0.4, D_PIN / 2, 0.4, V(0, y, z), X)) for y, z in pin_axes()]
    return cut_all(a, hole, sequential=True)


def arch_support():
    """breakaway sheet that carries the crown of the hole's arch: follows the dome's shape, one empty layer under the arch"""
    h = 0.2
    y_of = lambda x: sqrt(max(R_HOLE ** 2 - x * x, 0.0))                          # noqa: E731
    c, ax = V(0, 0, ZC), V(0, 1, 0)                                                 # poles far away from the sheet
    sheet = cq.Solid.makeSphere(RO - C_HOLE, c, ax, -90, 90, 360).cut(cq.Solid.makeSphere(RO - TG + C_HOLE, c, ax, -90, 90, 360))
    y_start = 29.0                                                                  # outside this the arch is steeper than 45 degrees
    pts, k = [], 0
    n = int(round(R_HOLE / h))
    prev = 14.0
    for k in range(n):
        x0, xm = k * h, (k + 0.5) * h
        lim = min(y_of(xm) - 0.35, y_of(xm + h)) if y_of(xm + h) > 0 else 0.0
        grow = min(14.0 + max(0.0, x0 - 4.0) * 0.72, y_start)
        w = min(grow, lim)
        if w < 1.0:
            break
        pts.append((x0, w))
        prev = w
    out = []
    for x0, w in pts:
        if out and abs(out[-1][1] - w) < 1e-9:
            continue
        out.append((x0, w))
    x_end = pts[-1][0] + h
    # outline in x, y: smooth 45 degree sides below, steps of one layer above
    right, last = [], None
    for x0, w in out:
        rising = x0 < 4.0 + (y_start - 14.0) / 0.72 and w > 13.9 and (last is None or w >= last)
        if not rising and last is not None:
            right.append((x0, last))
        right.append((x0, w))
        last = w
    right.append((x_end, last))
    q = [right[0]]
    for p in right[1:]:
        if hypot(p[0] - q[-1][0], p[1] - q[-1][1]) > 1e-6:
            q.append(p)
    # straight runs keep only their ends
    r = [q[0]]
    for a_, b_, c_ in zip(q, q[1:], q[2:]):
        if abs((b_[0] - a_[0]) * (c_[1] - a_[1]) - (b_[1] - a_[1]) * (c_[0] - a_[0])) > 1e-6:
            r.append(b_)
    r.append(q[-1])
    loop = [V(x, y, -20) for x, y in r] + [V(x, -y, -20) for x, y in reversed(r)]
    plate = cq.Solid.extrudeLinear(cq.Wire.makePolygon(loop, close=True), [], V(0, 0, 40)).intersect(sheet)
    foot = [box(0, 0.6, -14, 14, -5.5, 4.0)]
    for y in (-10.0, 0.0, 10.0):                                                    # three stiffening ribs on the hole's upper side
        z0 = go(abs(y)) - 1.5 if abs(y) > 0 else go(0.01) - 1.5
        foot.append(cq.Solid.extrudeLinear(cq.Wire.makePolygon([V(0, y - 0.6, z0), V(0, y - 0.6, z0 + 6.0), V(20, y - 0.6, z0)], close=True), [], V(0, 1.2, 0)))
    zc = go(7) - 1.5
    foot[0] = box(0, 0.6, -14, 14, zc - 4, zc + 6)
    return fuse_all(plate, foot)


# ---- the four quarters. Second seam: the plane y = 0. Quarter a is x > 0, y > 0 (lug at 60 degrees); quarter b is x > 0, y < 0 (lug at 300): its mirror image but for
# the lock pins and the latch. Both are printed standing on their face in the plane x = 0, so nothing can stick out of that face.
# Seam x = 0 (on the bed): two straight pieces of the owner's 1.75 filament per arm guide the faces together and set them flush; two slanted pieces per arm, pushed
#   in from the inside after closing, cross the seam in two different directions: the pieces can then not be pulled apart (held by shape, not by friction).
# Seam y = 0 (upright in print): one straight pin per arm near the hole; a printed strap of a lies on the underside of b and drops a tooth into a shallow pocket of b: a click.
#   Slanted pins cannot be used here: the boss of a pin that rises from this face would start in the air in print.
R_PIN_Y = (60.0,)               # straight pin of the seam y = 0, along the arm (a second one further out has no room beside the strap)
LOCKS = ((89.5, -1), (101.0, 1))  # lock pins of the seam x = 0: radius on the underside where the pin crosses, in a: toward the hole (-1) or the foot (1)
B_LOCK = 45.0                   # slant of a lock pin from the seam's normal = lean of its bosses from the vertical in print
D_LOCK, R_LBOSS, L_LBOSS = 2.1, 2.0, 6.1     # hole (as D_PIN), boss round it, length of the boss on each side of the seam
LOCK_IN = 0.82                  # the pin crosses the seam with its middle this far inside the underside
LOCK_U0 = 12.0                  # the pin's axis is nearest to the ball's centre 12 out of the seam on the side it is pushed in from: room for the pin on its way in
TAIL, TAIL_P = 45.0, 50.0       # in print, degrees from the vertical: underside of the seam y = 0's straight-pin boss; run-out of the pocket's floor (less 1.5)
S_LATCH, LT_A = 91.1, 62.0     # latch strap of the seam y = 0: radius where its root sits, slant from the seam's normal (in print its lower edge rises at 42 degrees)
LT_W, LT_T, LT_CL = 4.5, 1.2, 0.25    # strap: width, thickness, distance from the underside of a and of b (it stops b from standing inward)
LT_Y = (5.0, -8.4)              # strap from here on a to here over b
LT_FREE, LT_MID = 2.5, 2.225    # the strap is fused to a only beyond this distance from the seam: it bends over a longer way, the strain at its root falls from
#                                 about 1.5 % to about 0.7 % (plate calculation of the fit check); y at which the strap's middle crosses the radius S_LATCH
LT_RAMP = 2.0                   # the root's far end is cut back by this much for every 1 of depth: in print the root then starts on the wall and not in the air
LT_TOOTH, LT_H, LT_PLAY = -5.2, 0.65, 0.6     # the tooth's steep face (from the seam), its reach into b's pocket, play against being pulled apart. The click needs
#                                 the seam closed to within this play less four times what the printer's lines are too wide a side: 0.6 leaves 0.2 at 0.10
LT_POCKET = 1.0                 # depth of the pocket in b's underside: 2.0 of wall stay


def pin_axes_y():
    """(x, z) of the straight pins in the plane y = 0, arm x > 0"""
    k = (RO - PIN_IN) / RO
    return [(r * k, ZC + (go(r) - ZC) * k) for r in R_PIN_Y]


def lock_axes(only=None):
    """(middle, direction) of the four lock pins; direction points out of the end they are pushed in from (always on a quarter a).
    only = 'a': the two of quarter a (x > 0, y > 0), 'b': the two of quarter b (x > 0, y < 0)"""
    c0, A = V(0, 0, ZC), []
    for s, sg in LOCKS:
        th, rho = asin(s / (RO - TG)), RO - TG - LOCK_IN
        r, t, n = V(0, sin(th), cos(th)), V(0, cos(th), -sin(th)), V(1, 0, 0)
        e = (n * cos(radians(B_LOCK)) + t * (sg * sin(radians(B_LOCK)))).normalized()
        A.append((c0 + r * rho, (e - r * (LOCK_U0 / rho)).normalized()))
    B = [(V(-c.x, -c.y, c.z), V(-e.x, -e.y, e.z)) for c, e in A]
    return A if only == "a" else B if only == "b" else A + B


def lock_pin(c, e, out=0.0):
    """the piece of filament of a lock pin; out = how far it is still pulled out of its end"""
    return cq.Solid.makeCylinder(1.75 / 2, L_PIN, c + e * (out - L_PIN / 2), e)


def _shell(r0, r1):
    c = V(0, 0, ZC)
    return cq.Solid.makeSphere(r1, c, Z, -90, 90, 360).cut(cq.Solid.makeSphere(r0, c, Z, -90, 90, 360))


def latch(bent=0.0):
    """(strap with its tooth: part of a, pocket: cut out of b), seam y = 0, arm x > 0. bent: the tooth end lifted off b by this much (riding on b's underside)"""
    RI = RO - TG
    th = asin(S_LATCH / RI)
    r0, t0, Y = V(sin(th), 0, cos(th)), V(cos(th), 0, -sin(th)), V(0, 1, 0)
    o = V(0, 0, ZC) + r0 * RI
    k, hw = tan(radians(LT_A)), LT_W / cos(radians(LT_A)) / 2
    mid = LT_MID
    at = lambda y, u, d=0.0: o + Y * y + t0 * u + r0 * d                             # noqa: E731
    ym = lambda y: (mid - y) * k                                                    # noqa: E731  middle of the strap at y

    def band(y0, y1):
        w = cq.Wire.makePolygon([at(y0, ym(y0) - hw, -8), at(y0, ym(y0) + hw, -8), at(y1, ym(y1) + hw, -8), at(y1, ym(y1) - hw, -8)], close=True)
        return cq.Solid.extrudeLinear(w, [], r0 * 12.0)
    root = band(LT_Y[0], LT_FREE - 0.05).intersect(_shell(RI - LT_CL - LT_T, RI + 0.5))
    # in print (x is up) the root's lowest point was its corner 1.45 off the wall: four layers began in the air. Its far end now leans: it starts at the wall and
    # reaches its full depth LT_RAMP x 1.45 further along the strap. The cut face holds the wall's own slope, so it is as steep as the wall
    c0 = V(0, 0, ZC)
    a0 = c0 + (at(LT_Y[0], ym(LT_Y[0]) - hw) - c0).normalized() * (RI + 0.1)          # the root's lowest corner, on the wall
    e1 = (t0 * k - Y).normalized()                                                  # along the strap, toward the tooth
    g2 = e1 * LT_RAMP - r0
    nn = t0.cross(g2).normalized()
    nn = nn if nn.dot(r0 * -1.0 - e1 * 0.01) > 0 else nn * -1.0                       # toward the corner that is cut away
    w = cq.Wire.makePolygon([a0 + t0 * i * 25.0 + g2 * j * 12.0 for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))], close=True)
    root = root.cut(cq.Solid.extrudeLinear(w, [], nn * 12.0))
    # the tooth: steep face toward the seam, 30 degree back toward the strap's end; it stands on the strap's outer face
    yt = LT_TOOTH
    ut = ym(yt - 0.6)
    p = V(0, 0, ZC) + (r0 + (Y * (yt - 1.5) + t0 * ut) * (1 / RI)).normalized() * RI    # on the underside, under the tooth
    rr = (p - V(0, 0, ZC)).normalized()
    yy = (Y - rr * Y.dot(rr)).normalized()
    tt = yy.cross(rr)
    top = LT_H
    q = lambda dy, h: p + yy * (dy + 1.5) + rr * h - tt * 2.0                        # noqa: E731
    free, tooth = band(LT_FREE, LT_Y[1]), cq.Solid.extrudeLinear(cq.Wire.makePolygon([q(0, -LT_CL - 0.6), q(0, top), q(-0.8, top), q(-0.8 - (top + LT_CL) * 1.75, -LT_CL), q(-0.8 - (top + LT_CL) * 1.75, -LT_CL - 0.6)], close=True), [], tt * 4.0)
    free = free.intersect(_shell(RI - LT_CL - LT_T, RI - LT_CL)).fuse(tooth.cut(cq.Solid.makeSphere(RI - LT_CL - 0.3, V(0, 0, ZC), Z, -90, 90, 360)))
    if bent:
        ax = at(LT_FREE, ym(LT_FREE), -LT_CL - LT_T / 2)                            # the strap swings about the line where it leaves its root on a
        free = free.rotate(ax, ax + (t0 * k - Y).normalized().cross(r0) * -1.0, degrees(bent / ((LT_FREE - yt) / cos(radians(LT_A)))))
    strap = root.fuse(free)
    # the pocket: 0.4 of play beside the tooth. Toward the foot its floor runs out at 50 degrees from the print's vertical: the wall above it grows back without a ledge
    ln = (LT_POCKET + 0.2) / tan(radians(TAIL_P - 1.5) - asin(rr.x + 2.4 * tt.x / RI))
    g = lambda u, h: p + yy * (LT_PLAY + 1.5) + tt * u + rr * h                      # noqa: E731
    w = cq.Wire.makePolygon([g(-2.4, -1), g(-2.4, LT_POCKET), g(2.4, LT_POCKET), g(2.4 + ln, -0.2), g(2.4 + ln, -1)], close=True)
    pocket = cq.Solid.extrudeLinear(w, [], yy * -(LT_PLAY + 4.2))
    return strap, pocket


def dome_quarters(bent=0.0):
    """(a, b) in their assembled place: a is x > 0, y > 0; b is x > 0, y < 0. The other two are the same parts turned 180 degrees"""
    half = dome_half()
    inner = cq.Solid.makeSphere(RO - 0.6, V(0, 0, ZC), Z, -90, 90, 360)
    strap, pocket = latch(bent)
    H, out = H_PIN, []
    for kind, sg in (("a", 1), ("b", -1)):                # b is cut from the half like a, not mirrored: the lugs of both point the same way round
        Y = V(0, sg, 0)
        room = box(0, 200, 0, 200, -100, 20) if sg > 0 else box(0, 200, -200, 0, -100, 20)
        boss, hole = [], []
        for (x, z), r in zip(pin_axes_y(), R_PIN_Y):
            # the boss lies level in print: a tail under it runs down into the wall at 45 degrees from the vertical
            ln = 1.15 / sin(radians(TAIL) - asin(r / RO))
            vx, vz = -cos(radians(TAIL)) * ln, sin(radians(TAIL)) * ln
            wx, wz = BOSS_R * sin(radians(TAIL)), BOSS_R * cos(radians(TAIL))
            cyl = lambda dx, dz: cq.Solid.makeCylinder(BOSS_R, H + 0.5, V(x + dx, 0, z + dz), Y)      # noqa: E731,B023
            web = cq.Solid.extrudeLinear(cq.Wire.makePolygon([V(x + wx, 0, z + wz), V(x - wx, 0, z - wz), V(x + vx - wx, 0, z + vz - wz), V(x + vx + wx, 0, z + vz + wz)], close=True), [], Y * (H + 0.5))
            boss.append(fuse_all(cyl(0, 0), [cyl(vx, vz), web]).intersect(inner))
            hole.append(cq.Solid.makeCylinder(D_PIN / 2, H, V(x, 0, z), Y).fuse(cq.Solid.makeCone(D_PIN / 2 + 0.4, D_PIN / 2, 0.4, V(x, 0, z), Y)))
        ax = lock_axes(kind)
        boss += [cq.Solid.makeCylinder(R_LBOSS, 2 * L_LBOSS, c - e * L_LBOSS, e).intersect(room) for c, e in ax]
        hole += [cq.Solid.makeCylinder(D_LOCK / 2, 18.0, c - e * 9.0, e) for c, e in ax]
        # the underside's edge along the new seam is broken 0.3 x 45 as along the old seam (the cap's ribs slide across it); the outside stays sharp and flush
        c0, RI, t0, t1 = V(0, 0, ZC), RO - TG, radians(15.0), asin(129.0 / (RO - TG))
        d0 = V(sin(t0), 0, cos(t0))
        w = cq.Wire.makePolygon([c0 + d0 * (RI - 0.05), c0 + d0 * (RI + C_SEAM), c0 + d0 * (RI - 0.05) + Y * (C_SEAM + 0.05)], close=True)
        edge = cq.Solid.revolve(w, [], degrees(t1 - t0), c0, c0 + V(0, 1, 0))
        s = cut_all(fuse_all(half.intersect(room).cut(edge), boss), hole, sequential=True)
        s = fuse_all(s, [strap]) if kind == "a" else s.cut(pocket)
        assert s.isValid() and len(s.Solids()) == 1, "dome quarter " + kind
        out.append(s.Solids()[0])
    return out


FIN_Y, FIN_H, FIN_T, FIN_GAP = (72.0, 118.0), 45.0, 1.35, 0.5
FIN_TAB, TAB_W, TAB_H = (8.0, 18.0, 28.0, 42.0), 0.8, 0.6      # heights in print at which a fin is tied to the wall by a small neck (three layers): the fins then prop the
#                                 leaning quarter from the first layer on. At y 72 the necks lie at 72.4 to 77.5 and at 83.4 from the lid's middle: clear of the band 79 to 81 of the cap's ribs


def quarter_supports():
    """breakaway pieces of quarter a in its assembled place (quarter b: mirror them in the plane y = 0):
    the sheet under the half arch of the hole, and two fins on the hollow side. The quarter's centre of mass lies 14 mm beside its face on the bed.
    The fins stand 0.4 free of the wall but for four small necks each (0.8 x 0.6), which tie them to it: fin and rib make the footprint 40 deep instead of 12"""
    out = [arch_support().intersect(box(-1, 60, -6.0, 60, -30, 30))]
    RI = RO - TG
    for y1 in FIN_Y:
        zt = lambda x: ZC + sqrt(RI ** 2 - x * x - (y1 + FIN_T / 2) ** 2) - FIN_GAP      # noqa: E731,B023
        xs = [FIN_H * i / 18 for i in range(19)]
        p = [V(x, y1 - FIN_T / 2, zt(x)) for x in xs] + [V(FIN_H, y1 - FIN_T / 2, zt(FIN_H) - 4.0), V(0, y1 - FIN_T / 2, zt(0) - 38.0)]
        fin = cq.Solid.extrudeLinear(cq.Wire.makePolygon(p, close=True), [], V(0, FIN_T, 0))
        zr = zt(0) - 20.0
        rib = cq.Solid.extrudeLinear(cq.Wire.makePolygon([V(0, y1 - 7, zr), V(0, y1 + 7, zr), V(22, y1 + FIN_T / 2, zr), V(22, y1 - FIN_T / 2, zr)], close=True), [], V(0, 0, FIN_T))
        tabs = [box(xt, xt + TAB_H, y1 - TAB_W / 2, y1 + TAB_W / 2, zt(xt) - 0.6, ZC + sqrt(RI ** 2 - xt * xt - y1 * y1) + 0.25) for xt in FIN_TAB]      # noqa: B023
        out.append(fuse_all(fin, [rib] + tabs))
    return out


def four(a, b):
    """the closed dome (or rim): a, b turned half round, a turned half round, b: counter-clockwise from 0 degrees"""
    return [a, b.rotate(O, Z, 180), a.rotate(O, Z, 180), b]


# ------------------------------------------------------------------------------------------------ A2 pan rim, flat top
TURN = 12.5                     # degrees from the way in to the stop
R_OPEN = 140.0
R_CH = 134.8                    # inner wall of the lug's channel
Z_LEDGE = -66.8                 # underside of the ledges that hold the lugs: 0.4 above the lugs
BUMP_R = R_LUG + 0.7            # the catch reaches 0.7 behind the lug
A_CATCH = (60, 240)              # where a catch arm sits: behind the two lugs whose back end is square
ARM_H, ARM_L, ARM_SLOT = 2.2, 15.5, 1.2
Z_ARM = -68.0


def wedge(pts, a0, a1):
    s = cq.Solid.revolve(cq.Wire.makePolygon([V(r, 0, z) for r, z in pts], close=True), [], a1 - a0, O, Z)
    return s.rotate(O, Z, a0)


def pan_rim():
    """drawn at home; the lid goes in with the rim turned +12.5 degrees and is locked by turning the rim back to 0"""
    pr = Profile("pan rim").pt(119.0, Z_T - 0.4).pt(119.4, Z_T).pt(162.6, Z_T).pt(163.4, Z_T - 0.8).pt(163.4, -68.4, 0.8).pt(162.5, -69.4, 0.4)
    for (r0, r1, z), nxt in zip(reversed(SEATS), list(reversed(SEATS))[1:] + [None]):
        pr.pt(r0, z)
        if nxt:
            pr.pt(nxt[1], nxt[2])
    body = pr.pt(120.3, -74.6).pt(119.4, -74.6).pt(119.0, -74.2).revolve()
    # groove for the dome's foot: open at the top, 45 degree roof in print; its outer flank is the lid's seat
    g = lambda z: r_in(z) - 0.6                                                     # noqa: E731
    zz = (RA + gu(RA) / S_IN - 0.6 - R_FT + Z_CONE) / (1 + 1 / S_IN)                  # where the two flanks meet
    top = Z_T + 0.5
    groove = Profile("groove").pt(g(Z_T) - 0.4 - 0.5, top).pt(R_OPEN + 0.4 + 0.5, top).pt(R_OPEN, Z_T - 0.4).pt(R_OPEN, Z_CONE + R_OPEN - R_FT)
    groove = groove.pt(R_FT + zz - Z_CONE, zz).pt(g(Z_T - 0.4), Z_T - 0.4).revolve()
    cuts = [groove]
    hw = W_LUG / 2
    dg = lambda mm, r=135.0: degrees(mm / r)                                        # noqa: E731
    for a in A_LUG:
        e = a - TURN                                                                 # where the lug comes in
        ch0, ch1 = e - hw - 0.35, a + hw + 0.15
        chan = [(R_CH, Z_LEDGE), (R_CH, -68.2), (R_CH + 2.2, -70.4), (138.1, -70.4), (R_OPEN, -68.5), (R_OPEN, -65.8), (R_OPEN - 1.8, -65.8), (R_OPEN - 1.8, Z_LEDGE)]
        cuts.append(wedge(chan, ch0, ch1))
        tip = a - hw + 0.25                                                          # free end of the catch arm
        cuts.append(wedge([(R_CH, top), (R_CH, Z_LEDGE - 0.1), (R_OPEN - 1, Z_LEDGE - 0.1), (R_OPEN - 1, top)], ch0, tip + 0.45))   # way in through the ledge
        if a not in A_CATCH:
            continue
        root = tip - 0.7 - dg(ARM_L)
        r0, r1 = R_CH - ARM_H - ARM_SLOT, R_CH - ARM_H
        cuts.append(wedge([(r0, top), (r0, -68.4), (r1, -68.4), (r1, top)], root, tip + 0.45))                                       # slot behind the arm
        cuts.append(wedge([(r0, Z_ARM), (r0, -68.4), (r0 + 2.0, -70.4), (R_CH + 2.3, -70.4), (R_CH + 0.1, -68.2), (R_CH + 0.1, Z_ARM)], root, tip + 0.45))     # free under the arm
        cuts.append(wedge([(r1 - 0.1, top), (r1 - 0.1, -68.2), (R_CH + 0.1, -68.2), (R_CH + 0.1, top)], tip, tip + 0.45))             # gap at the arm's end
    body = cut_all(body, cuts, sequential=True)
    add = []
    for a in A_CATCH:
        tip = a - hw + 0.25
        p = lambda r, d: V(r * cos(radians(d)), r * sin(radians(d)), Z_T)           # noqa: E731
        d1 = a - hw - 0.12                                                            # contact point of the steep side behind the lug at home
        # steep side 60 degrees, gentle side 30 degrees
        rise = BUMP_R - R_CH
        hi1 = d1 - dg((BUMP_R - R_LUG) / 1.732)
        lo1 = d1 + dg(0.4 / 1.732)
        hi0 = hi1 - dg(0.8)
        lo0 = hi0 - dg(rise / 0.577)
        w = cq.Wire.makePolygon([p(R_CH - 0.5, lo0), p(R_CH, lo0), p(BUMP_R, hi0), p(BUMP_R, hi1), p(R_CH, min(lo1, tip)), p(R_CH - 0.5, min(lo1, tip))], close=True)
        add.append(cq.Solid.extrudeLinear(w, [], V(0, 0, Z_ARM - Z_T)))
        add[-1] = add[-1].cut(wedge([(R_CH + 0.0, Z_T + 1), (R_CH + 0.4, Z_T), (R_CH + 3, Z_T - 0.0), (R_CH + 3, Z_T + 1)], a - 20, a + 20))
    return fuse_all(body, add)


# ---- the four rim quarters: cut at 0, 90, 180 and 270 degrees, well clear of the channels (42 to 65 degrees and so on). Every quarter has two keys on its
# counter-clockwise end and two sockets on its clockwise end, so the quarter 0 to 90 (with a catch arm) is the same part as 180 to 270, and 90 to 180 (plain) the same
# as 270 to 360. A key is a fork of two prongs with a hook on the outside of each; it goes right through the rim, so a quarter is pressed in straight down with
# both flat tops on the table. The hooks stop the quarters from being pulled apart; their outer flanks are 0.2 larger than the socket: each prong bends in by that
# much (a light press fit that takes up what the printer adds or leaves off); a tongue of the socket between the prongs stops them from bending further than 0.9, so the hooks (1.55 behind their ledges) cannot come out.
FACE = 0.1                      # each flat cut face stands back this far from the cut plane: 0.2 between two quarters
KEY_R = (127.0, 152.0)          # middle of the two keys: inner land (7.8 thick) and outer land (5.4 to 4.2 thick)
K_G, K_W, K_HK, K_U0, K_U1 = 3.6, 2.0, 1.8, 11.5, 15.5       # gap between the prongs, prong width, height of the hook, hook from .. to (from the cut plane)
K_PRESS, K_SIDE, K_PULL, K_TIP, K_ISL = 0.2, 0.25, 0.2, 0.4, 0.9   # press on the hook's flank; free beside the prong, behind the hook, at the tip, between prong and tongue
K_FOOT = ((0.2, 0.3), (0.4, 0.2), (0.6, 0.1))     # the first three layers of key and socket stand back 0.3, 0.2, 0.1: room for the first layer's squash, and the way in for the hooks
C_FACE = 0.3                    # 45 degree edge along the cut faces at the flat top (on the bed): takes the first layer's squash, as on the dome's seam
K_L = (K_U0 + K_U1) / 2 + FACE  # bending length of a prong


def key_plan(bend=0.0):
    """the two prongs in plan: u out of the quarter across the cut, v along the radius from the key's middle. bend: hooks pushed in by this much"""
    vn, vo, c = K_G / 2 + K_W, K_G / 2 + K_W + K_HK, 0.6
    p = [(-0.6, K_G / 2), (K_U1, K_G / 2), (K_U1, vo - c), (K_U1 - c, vo), (K_U0, vo), (K_U0, vn), (-0.6, vn)]
    p = [(u, v - bend * max(u + FACE, 0.0) / (K_U0 + FACE)) for u, v in p]        # the whole hook flank is then clear of the socket
    return [p, [(u, -v) for u, v in reversed(p)]]


def socket_plan():
    vn, vo, i = K_G / 2 + K_W, K_G / 2 + K_W + K_HK, K_G / 2 - K_ISL
    p = [(-0.6, i), (K_U1 + K_TIP, i), (K_U1 + K_TIP, vo - K_PRESS), (K_U0 - K_PULL, vo - K_PRESS), (K_U0 - K_PULL, vn + K_SIDE), (-0.6, vn + K_SIDE)]
    return [p, [(u, -v) for u, v in reversed(p)]]


def plan_solid(poly, deg, rk, grow=0.0, z0=-80.0, z1=-60.0):
    """a plan outline at the cut at deg, as a prism from z0 to z1; grow: the outline moved out (+) or in (-) by this much"""
    from shapely.geometry import Polygon
    if grow:
        poly = list(Polygon(poly).buffer(grow, join_style=2).exterior.coords)[:-1]
    c, s_ = cos(radians(deg)), sin(radians(deg))
    w = cq.Wire.makePolygon([V((rk + v) * c - u * s_, (rk + v) * s_ + u * c, z0) for u, v in poly], close=True)
    return cq.Solid.extrudeLinear(w, [], V(0, 0, z1 - z0))


def rim_quarters(bent=0.0, ring_=None):
    """(with catch arm: 0 to 90 degrees, plain: 90 to 180 degrees) in their assembled place; bent: the prongs as they sit in their sockets (pushed in by K_PRESS)"""
    ring_ = ring_ or pan_rim()
    tri = lambda f: cq.Wire.makePolygon([f(FACE - 0.01, Z_T + 0.01), f(FACE + C_FACE, Z_T + 0.01), f(FACE - 0.01, Z_T - C_FACE)], close=True)      # noqa: E731
    edge = [cq.Solid.extrudeLinear(tri(lambda d, z: V(100, d, z)), [], V(80, 0, 0)), cq.Solid.extrudeLinear(tri(lambda d, z: V(d, 100, z)), [], V(0, 80, 0))]
    out = []
    for a0 in (0, 90):
        r = rot(ring_, -a0)
        body = r.intersect(box(FACE, 200, FACE, 200, -80, -60))
        cuts, keys = list(edge), []
        for rk in KEY_R:
            for p in socket_plan():
                cuts += [plan_solid(p, 0, rk)] + [plan_solid(p, 0, rk, g, Z_T - h, -60) for h, g in K_FOOT]
            for i, p in enumerate(key_plan(bent)):
                # the outermost prong lies under the 45 degree step between two seats: the step would leave a feather edge (0 to 0.9 wide) along its top.
                # It ends flat at the height of the outer seat instead
                zl = SEATS[-1][2] if (rk == KEY_R[-1] and i == 0) else -80
                k = plan_solid(p, 90, rk, 0.0, zl, Z_T - K_FOOT[-1][0])
                for (h, g), h0 in zip(K_FOOT, (0.0,) + tuple(h for h, g in K_FOOT)):
                    k = k.fuse(plan_solid(p, 90, rk, -g, zl, Z_T - h0))
                keys.append(k.intersect(r))
        q = cut_all(body, cuts, sequential=True).fuse(*keys)
        assert q.isValid() and len(q.Solids()) == 1, "rim quarter %d" % a0
        out.append(rot(q.Solids()[0], a0))
    return out


# ---- the brim of a rim quarter is drawn into its file. The slicer's own brim would also be laid in the groove for the dome's foot (cut into quarters it is open at
# both ends, so it counts as outside), in the lug openings, round the catch arm, in the sockets and between the prongs: over 1100 mm2 of skin a quarter to cut out
# of narrow places. Drawn strips lie only where a knife runs along an open edge: outside the outer round edge, inside the inner round edge, along the cut face
# at the socket end (it closes the sockets' mouths and the groove's end on the bed) and as a pad across the tips of each pair of prongs.
BS_W, BS_H, BS_LAP, BS_PAD = 8.0, 0.2, 0.07, 6.0       # width of a strip, one layer, how far a strip reaches into the part's first layer (the slicer prints both as one), pad beyond the prongs' tips


def rim_bed_strips(a0):
    """one-layer strips on the bed round the rim quarter that starts at a0 (0: with catch arm, 90: plain), in its assembled place; cut off with a knife"""
    z0, z1 = Z_T - BS_H, Z_T
    ro, ri = 162.6 + (BS_H / 2 - BS_LAP), 119.4 - (BS_H / 2 - BS_LAP)          # the round edges are 45 degree edges: half a layer up they stand 0.1 further out and in
    quad = box(FACE, 200, FACE, 200, -80, -60)
    yf = FACE + C_FACE - BS_H / 2 + BS_LAP                                       # the cut face's 45 degree edge, half a layer up
    u = fuse_all(ring(ro, ro + BS_W, z0, z1).intersect(quad), [ring(ri - BS_W, ri, z0, z1).intersect(quad), box(ri - BS_W, ro + BS_W, yf - BS_W, yf, z0, z1)])
    assert u.isValid() and len(u.Solids()) == 1, "bed strip"
    out = [u.Solids()[0]]
    ut, w = K_U1 - K_FOOT[0][1], K_G / 2 + K_W + K_HK + 1.5                      # tip of the prongs in the first layer
    for rk in KEY_R:
        out.append(plan_solid([(ut - BS_LAP, -w), (ut + BS_PAD, -w), (ut + BS_PAD, w), (ut - BS_LAP, w)], 90, rk, 0.0, z0, z1))
    return [rot(q, a0) for q in out]


# ------------------------------------------------------------------------------------------------ A3 spring ring
Z_BOSS = 4.5                    # end of UNIT's three bosses (dia 12 with a dia 9 pocket); 2.8 under the fan unit's disc so that the spring has room
SQ = 1.8                        # squeezed at nominal sizes, travel +-0.8, as R5
SP_R0, SP_R1, SP_H = 46.4, 53.4, 2.2
A_FOOT, W_FOOT = (0, 120, 240), 11.0
R_FORK = 43.7                   # the feet reach in to here (the thickest place of the tube is r 43.0)


def spring_ring(dz=None):
    """free shape; dz = function(angle) lowers the ring (for the drawing of the squeezed shape)"""
    zt = Z_BOSS + SQ
    if dz is None:
        body = Profile("spring").pt(SP_R0, zt).pt(SP_R1 + 1, zt).pt(SP_R1 + 1, zt - SP_H).pt(SP_R0, zt - SP_H).revolve()
    else:
        seg = []
        n = 12
        for i in range(6):
            ws = []
            for k in range(n + 1):
                a = 60.0 * i + 60.0 * k / n
                z = zt - dz(a)
                w = cq.Wire.makePolygon([V(r * cos(radians(a)), r * sin(radians(a)), q) for r, q in ((SP_R0, z), (SP_R1 + 1, z), (SP_R1 + 1, z - SP_H), (SP_R0, z - SP_H))], close=True)
                ws.append(w)
            seg.append(cq.Solid.makeLoft(ws, True))
        body = fuse_all(seg[0], seg[1:])
    ball = cq.Solid.makeSphere(RO, V(0, 0, ZC), Z, -90, 90, 360)
    feet = []
    hy = W_FOOT / 2
    for a in A_FOOT:
        f = box(42.0, 56.0, -hy, hy, -3, zt)
        # soft corners where the ring leaves the foot
        gus = cq.Solid.extrudeLinear(cq.Wire.makePolygon([V(SP_R0, -hy - 1.2, zt - SP_H), V(SP_R0, -hy, zt - SP_H - 1.2), V(SP_R0, hy, zt - SP_H - 1.2), V(SP_R0, hy + 1.2, zt - SP_H), V(SP_R0, hy, zt - 0.5), V(SP_R0, -hy, zt - 0.5)], close=True), [], V(9.0, 0, 0))
        f = f.fuse(gus).cut(ball)
        tab = ring(R_FORK, R_HOLE - 0.3, -2.8, 1.0).intersect(box(40, 50, -hy, hy, -5, 5))      # goes into the hole of the dome
        f = f.fuse(tab)
        f = f.cut(box(40, R_HOLE, -1.1, 1.1, -5, 20)).cut(cylinder(R_FORK, -5, 20))            # slot for the fin of the fan unit's tube, right through the tab
        feet.append(rot(f, a))
    return fuse_all(body, feet).intersect(cylinder(SP_R1, -5, 20))


def squeezed(a):
    """deflection of the ring at angle a for the nominal squeeze (clamped at the feet, pressed at the bosses)"""
    d = abs((a - 60 + 60) % 120 - 60)                                                # degrees from the nearest boss
    x = min(max((60 - d - 6.3) / (60 - 6.3 - 10.0), 0.0), 1.0)     # flat over 10 degrees each side of the boss
    return SQ * (3 * x * x - 2 * x ** 3)


# ------------------------------------------------------------------------------------------------ parts
def parts():
    a, b = dome_quarters()
    ring_ = pan_rim()
    ra, rb = rim_quarters(0.0, ring_)
    ra_, rb_ = rim_quarters(K_PRESS, ring_)
    s = spring_ring()
    sup = quarter_supports()
    half = lambda q: compound([q, q.rotate(O, Z, 180)])                             # noqa: E731
    dome = dict(walls=4, infill=30, brim=15, brim_type="outer only")
    rim = dict(walls=3, infill=15)                                                  # no slicer brim: the strips in the file are the brim
    off = ("Break off three pieces: the thin curved sheet under the hole's edge (push its middle, it comes off in one piece) and the two fins on the hollow side. "
           "Each fin is tied to the wall by four small necks: bend the fin to and fro until they break, then scrape the four marks flush.")
    cut = ("Three one-layer strips in the file are the brim (set the slicer's brim to 0): one round the outside, the inside and the socket end, and a pad across the tips of each pair of prongs. "
           "Cut them off with a knife along the edges.")
    return [
        Part("A1", "dome-quarter-a", 2, a, [("y", -90)], GLASS_LOOK, "One quarter of the glass dome (with the lug at 60 degrees). Same outside as the glass. It carries the strap that clicks into quarter b, and the open ends of the two slanted lock pins.",
             dome, sup, off, half(a)),
        Part("A2", "rim-quarter-with-catch", 2, ra, [("x", 180)], GRAPHITE2, "One quarter of the flat pan rim, with a catch arm. Two fork keys on one end, two sockets on the other: the four quarters press together straight down.",
             rim, rim_bed_strips(0), cut, half(ra_)),
        Part("A3", "spring-ring", 1, s, [("x", 180)], GRAPHITE2, "Replaces the soft gasket: three feet stand on the dome and centre the fan unit in the hole; the flat ring between them is the spring that pushes the fan unit up.",
             dict(walls=8), all=compound([spring_ring(squeezed)])),
        Part("A17", "dome-quarter-b", 2, b, [("y", -90)], GLASS_LOOK, "The mirror image of A1 (lug at 300 degrees), with the pocket for the strap's tooth.",
             dome, [q.mirror("XZ") for q in sup], off, half(b)),
        Part("A18", "rim-quarter-plain", 2, rb, [("x", 180)], GRAPHITE2, "One quarter of the flat pan rim, without a catch arm. Keys and sockets as A2.",
             rim, rim_bed_strips(90), cut, half(rb_)),
    ]


_stl = cq.Shape.exportStl


def fine_stl(s, f, *_):
    """common's call meshes relative to the size of a face: 0.14 deep facets on the dome. Here: 0.005 absolute, so that no facet can be seen or felt"""
    return _stl(s, f, 0.005, 0.05, False, False)


if __name__ == "__main__":
    cq.Shape.exportStl = fine_stl
    sys.exit(run("lid", parts(), sys.argv[1:]))
