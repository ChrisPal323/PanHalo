"""R5 in ABS, package LID: A1 dome halves, A2 flat pan rim, A3 spring ring (definition: ../../docs/r5_abs/DEFINITION.md, hand-over: HANDOVER_lid.md).

    python3 pkg_lid.py [A1 A2 A3]      writes out/stl, out/brep, out/lid.json and prints the print checks
    python3 check_lid.py               the proofs of fit, motion, seats and spring
"""
import sys
from common import *  # noqa: F401,F403
from math import atan2, cos, degrees, hypot, radians, sin, sqrt  # noqa: E402

GLASS_LOOK = (0.80, 0.84, 0.86, 1)

# ------------------------------------------------------------------------------------------------ A1 dome, two equal halves
Z_T = -65.2                     # flat top of the pan rim
# The halves meet on plain flat faces in the plane x = 0: each half stands on the bed with its full wall, nothing thin and nothing in the air. Two pieces of
# the owner's own 1.75 filament in each arm line the faces up; ABS glue joins them for good (the real dome is one piece).
R_PIN = (60.0, 112.0)           # places of the pins along the arm
D_PIN, L_PIN, H_PIN = 2.1, 12.0, 6.5     # hole for 1.75 filament, length of the piece, depth of the hole in each half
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
    return compound([cq.Solid.makeCylinder(1.75 / 2, L_PIN, V(-L_PIN / 2, y, z), V(1, 0, 0)) for y, z in pin_axes()])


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
    seam = [e for e in a.Edges() if e.geomType() == "CIRCLE" and abs(e.BoundingBox().xmax) < 1e-6 and e.Length() > 60]
    assert len(seam) == 4, "seam edges"
    a = a.chamfer(C_SEAM, None, seam)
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
    h = dome_half()
    r = pan_rim()
    s = spring_ring()
    both = compound([h, h.rotate(O, Z, 180)])
    return [
        Part("A1", "dome-half", 2, h, [("y", -90)], GLASS_LOOK, "The glass dome in two equal halves, glued on their flat cut faces and lined up by four short pieces of 1.75 filament. Same outside as the glass; four small lugs on the foot hold the pan rim.",
             dict(walls=4, infill=30, brim=8, brim_type="outer only"), [arch_support()], "Break out the thin curved sheet in the half-round hole: push its middle, it comes off in one piece.", both),
        Part("A2", "pan-rim", 1, r, [("x", 180)], GRAPHITE2, "The silicone rim as a flat ring: one flat top, the four pan steps underneath. It holds the two dome halves together and goes on with a short turn and a click.",
             dict(walls=3, infill=15, brim=8, brim_type="outer only")),
        Part("A3", "spring-ring", 1, s, [("x", 180)], GRAPHITE2, "Replaces the soft gasket: three feet stand on the dome and centre the fan unit in the hole; the flat ring between them is the spring that pushes the fan unit up.",
             dict(walls=8), all=compound([spring_ring(squeezed)])),
    ]


_stl = cq.Shape.exportStl


def fine_stl(s, f, *_):
    """common's call meshes relative to the size of a face: 0.14 deep facets on the dome. Here: 0.005 absolute, so that no facet can be seen or felt"""
    return _stl(s, f, 0.005, 0.05, False, False)


if __name__ == "__main__":
    cq.Shape.exportStl = fine_stl
    sys.exit(run("lid", parts(), sys.argv[1:]))
