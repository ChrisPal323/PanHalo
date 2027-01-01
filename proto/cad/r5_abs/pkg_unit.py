"""UNIT: the fan unit, parts A9 to A15, and A16 (the wheel's shroud, printed on its own).

    python3 pkg_unit.py [A10 ...]      writes the STL files and runs the print checks
    python3 check_unit.py              proves fits, motions, button and cover
Frame as in cad/r5/model.py. Sizes that two parts share stand at the top. Hand-over: HANDOVER_unit.md.
"""
import csv
import sys
from math import hypot

from common import *  # noqa: F401,F403
from common import Part, fuse_all, run

# ---------------------------------------------------------------- the stack, bottom to top (every part on its own 0.2 grid)
Z_SPLIT = 8.9                       # A9's bed face = A10's bed face: the seam in the drum
T_DISC = 1.6                        # A9's disc
Z_BOSS = 4.5                        # end of A9's three bosses (A3 presses here; LID asked for 4.4, 4.5 is a whole layer)
Z_DECK = 11.7                       # A10's upper face (R5's deck)
Z_ROOF0, Z_ROOF1 = 25.5, 28.7       # A11: bed face, top
Z_SEAT, Z_BLOCK = 28.3, 31.3        # motor seat, upper face of the block (both as R5)
Z_HEAD = 39.2                       # A11's top = A12's bed face
Z_FL = 41.2                         # head floor inside
Z_BD0, Z_BD1 = 49.0, 50.0           # board
Z_WALL = 54.2                       # wall top
Z_PL0, Z_LID = 53.2, 55.4           # A14: underside of the plate, top of the lid
H_UP = Z_FL - Z_FLOOR               # 0.6: everything in the head sits this much higher than in R5
Y_BD = -0.5                         # the board sits 0.5 towards the front: the socket's mouth then lies in the recess of the cover
CH = 0.4                            # chamfer on bed edges
S45 = sqrt(0.5)

# screws
A_NECK, R_NECK_S = (30, 165, 285), 18.2     # three M3 x 10 countersunk, head to neck; uneven: the head goes on one way only
CSK = 6.4                                   # recess for an M3 countersunk head (dia 6 at most)
Z_CSK = 7.3                                 # mouth of the three countersinks for the M3 x 20 body screws, level with the disc's underside. Real heads (dia 5.5 to 6.0)
                                            # sink 0.2 to 0.45 into it: the tip then ends at z 27.5 to 27.75, 0.35 or more before the end of its hole
R_BORE = 14.6                               # bore of the neck

# vent (A10)
KEY_R0, KEY_R1, KEY_HW = 55.87, 57.1, 3.0   # pip between A10 and A11, see roof_key()
LIP_UP = 1.1                        # lower lip this much higher than R5's
# lock of the top plate (A12, A14)
A_LK, LK_HW, LK_TURN = (30, 150, 215, 325), 6.0, 14.0   # home angles, half width (degrees), turn to open (counter-clockwise from above)
R_IN, R_PL, R_LK, R_GRV = 45.0, 44.2, 45.7, 46.1        # bore, plate, lug tip, groove
Z_LKT = 51.2                                # the lug's 45 degree catch face starts here at its tip
Z_LK0 = 50.6                                # underside of the lug: 0.6 over the groove's floor, so that it can give way downward at the click
R_LKI, NECK_ON = 42.6, 3.0                  # inner face of the lug's neck (1.6 thick); the neck goes on 3 degrees past the end that clicks: less pull across the layers there
NECK_FL = 2.0                               # both ends of the neck widen at 45 degrees into the plate: a sharp corner there tore across the layers
Z_HOLD = 50.2                               # four small feet keep the board on its seats: one layer (0.2) over the board
A_HOLD = ((6, 11), (54, 58), (187, 192), (276.5, 281.5))    # beside the places where the plate rests on the wall: there it moves 0.1 or less at the click. Not on
                                            # the lugs, which go down by up to 0.4. Clear of the light funnels, the board's notches and the wires at 112
PLAY_HOME, PLAY_RUN = 0.20, 0.55            # height of the groove over the lug's catch face, at home and on the way
A_PADS = (65, 115, 182, 270, 358)           # where the plate rests on the wall
BUMP = 0.20                                 # interference of the click
# USB cover (A15) in the wall of A12: a plate with a tongue on each side that runs behind a lip of the wall (T shape, all walls two printed lines or more).
# The shut cover is drawn where it rests: pressed outward by the click, 0.05 short of the lips, flush with the wall
R_REC = 45.60                               # hidden wall behind the middle of the cover
CV_HW, CV_IN, CV_GAP = 10.0, 46.10, 0.30    # half width of the visible plate, its inner face (0.9 thick), gap beside plate and tongues
R_LIP = 46.10                               # inner face of the two lips: 0.9 thick
TG_X0, TG_HW, TG_R0, TG_R1 = 8.2, 11.75, 45.15, 46.05       # tongue: from, to (x), inner and outer face: 0.9 thick, 1.45 behind the lip
R_PK, PK_X0 = 44.70, 7.8                    # pocket for the tongue: floor (0.5 of play in all), inner side
R_BACK, Z_REC = 43.8, 52.8                  # inner face and top of the hidden wall behind the pockets
TRAVEL = 7.2
Z_TOOTH = 47.6                              # the tooth's flat lower end, cover closed
Y_SLOT, Y_TOOTH, Y_CLICK = 44.40, 44.95, 45.20      # floor of the tooth's slot, tip of the tooth, crest of the two clicks: the cover can move out
                                                    # 0.05 to the lips and must bend 0.20 more to pass a crest
Z_CLICK, Z_CLICK2 = 47.50, 41.80            # upper crest: the shut cover rests on its flank and is so held against the lips, without rattle; lower crest
# button (A14)
R_BTN, ARM_R0, ARM_R1, SLOT_B, T_ARM = 7.0, 7.6, 10.2, 0.6, 0.6
Z_PIP = 52.0                                # 0.5 over the switch (top 51.5): a board that sits 0.2 high does not press it


def leds():
    """(angle, radius) of the 36 LEDs on the board, as fixed in pcb/r5_board/fixed_geometry.py"""
    a = [98.0] + [105.0 + 10 * k for k in range(34)] + [82.0]
    mv, rl = {98: 101.4, 105: 105.8, 115: 118.2, 82: 78.4, 75: 73.0}, {105.8: 40.6, 118.2: 40.6}
    out = []
    for q in a:
        q = mv.get(q % 360, q % 360)
        out.append((q, rl.get(q, 40.9)))
    return out


def led_xy():
    return [(x, y + Y_BD) for x, y in (polar_xy(r, a) for a, r in leds())]


def hole_xy():
    """the light holes in the order of leds(): one even ring, every 10 degrees"""
    a = [95.0] + [105.0 + 10 * k for k in range(34)] + [85.0]
    return [(x, y + Y_BD) for x, y in (polar_xy(40.9, q) for q in a)]


LIGHT_POCKETS = ((71.0, 87.0), (93.0, 108.0), (113.0, 120.2))                      # degrees


def seg(pts, a0, a1):
    """the outline pts (r, z) turned from a0 to a1"""
    w = cq.Wire.makePolygon([V(r, 0, z) for r, z in pts], close=True)
    return rot(cq.Solid.revolve(w, [], a1 - a0, O, Z), a0)


def soft(pr, p0, p, p1, f):
    """adds the corner p (between p0 and p1) rounded with f, as short straight pieces of 15 degrees or less: cones. The mesher makes a saw-tooth
    of up to 0.13 of a thin round edge on a drum this size; cones come out true, and the difference in shape is under 0.01"""
    q = Profile("corner").pt(*p0).pt(*p, f).pt(*p1).polyline(15.0)
    for c in q:
        if min(hypot(c[0] - e[0], c[1] - e[1]) for e in (p0, p1)) > 1e-6:
            pr.pt(*c)
    return pr


def cone(d0, d1, z0, z1, x=0.0, y=0.0):
    return cq.Solid.makeCone(d0 / 2, d1 / 2, z1 - z0, V(x, y, z0), Z)


def csk_cut(z_face, x, y, up, thru):
    """countersink 90 degrees: wide end at z_face; up=True: the screw goes in from below"""
    s = 1 if up else -1
    k = (CSK - 3.4) / 2
    c = cq.Solid.makeCone(CSK / 2, 1.7, k, V(x, y, z_face), V(0, 0, s))
    return c.fuse(cq.Solid.makeCylinder(1.7, thru, V(x, y, z_face), V(0, 0, s)))


# ================================================================================================ A9 tube and skirt
def tube_and_skirt():
    from pkg_cap import tube_features
    z0 = Z_SPLIT - T_DISC
    pr = Profile("A9").pt(R_SPIG_I, Z_SPLIT).pt(R_DRUM - CH, Z_SPLIT).pt(R_DRUM, Z_SPLIT - CH)
    soft(pr, (R_DRUM, Z_SPLIT - CH), (R_DRUM, Z_FOOT), (R_DRUM - 0.7, Z_FOOT), 0.3).pt(R_DRUM - 0.7, Z_FOOT).pt(R_DRUM - SKIRT_T, 2.0)
    pr.pt(R_DRUM - SKIRT_T, z0, 1.0).pt(R_SPIG_O, z0, 1.0).pt(R_SPIG_O, -5.0).pt(R_SPIG_I, -5.0)
    body = pr.revolve()
    more = [cylinder(D_FOOT / 2, Z_BOSS, z0 + 0.5, *polar_xy(R_FEET, a)) for a in A_BOSS]
    more += [radial_prism([(39.2, z0 + .3), (44.0, z0 + .3), (44.0, 1.6), (45.1, 0.5), (45.1, -3.6), (44.0, -4.7), (39.2, -4.7)], FIN_T, a) for a in A_FIN]
    body = fuse_all(body, more)
    cuts = []
    for a in A_BOSS:
        x, y = polar_xy(R_FEET, a)
        cuts += [cylinder(4.5, Z_BOSS - 1, z0, x, y), cylinder(CSK / 2, z0 - 1, Z_CSK + .001, x, y), csk_cut(Z_CSK, x, y, True, 5)]
    return tube_features(cut_all(body, cuts, sequential=True))


# ================================================================================================ A10 vent plate
def grille():
    """rings 1.0 wide with gaps of 3.4 on six radial bars, 1.2 high, flat on the bed"""
    z0, z1 = Z_SPLIT, Z_SPLIT + 1.2
    s = [cylinder(2.0, z0, z1)]
    r = 4.9
    while r < 30.5:
        s.append(ring(r, r + 1.0, z0, z1))
        r += 4.4
    s += [rbox(1.0, 33.0, 1.0, z0, z1, 60 * i) for i in range(6)]
    return s


def roof_key(g):
    """pip on A10's closed wall at angle 0 only, and (g = gap) its pocket in A11's underside: A10 fits in one of its three positions, closed sides under the grips"""
    z1 = Z_ROOF0 + 1.0 + (0.4 if g else 0.0)
    return ring(KEY_R0 - g, KEY_R1 + g, Z_ROOF0 - 0.3, z1).intersect(box(40, 70, -KEY_HW - g, KEY_HW + g, 0, 60))


def vent_plate():
    # no upper lip: the slats run up to the roof, whose flat underside (to r 59.7) closes the vent. That is 3.3 higher than R5's lip on the inside,
    # so the lower lip (30 degrees, as R5) is raised by LIP_UP: again 6.9 square to the flow, and nothing between the slats that needs a support
    zr = lambda r: LIP_OUT[1] + LIP_UP - (LIP_OUT[0] - r) * tan(radians(VENT_ANG))   # noqa: E731
    zb = 15.7                                                                       # tip of the inlet
    ri5, ro4 = 31.0, 31.0
    pr = Profile("A10").pt(R_DRUM - CH, Z_SPLIT).pt(R_DRUM, Z_SPLIT + CH)
    lo, li = (LIP_OUT[0], zr(LIP_OUT[0])), (LIP_IN[0], zr(LIP_IN[0]))
    soft(soft(pr, (R_DRUM, Z_SPLIT + CH), lo, li, 0.3), lo, li, (LIP_IN[0], Z_DECK), 0.4).pt(LIP_IN[0], Z_DECK).pt(31.0, Z_DECK)
    # inlet: R5's curve down to 45 degrees, then a straight 45 degree cone to the bed
    a45 = (ri5 - 5 * S45, zb - 5 * S45)
    pr.pt(ro4, zb - 4.0).arc((ro4 - 4 * S45, zb - 4 * S45), (ro4 - 4.0, zb)).pt(ri5 - 5.0, zb)
    pr.arc((ri5 - 5 * cos(pi / 8), zb - 5 * sin(pi / 8)), a45).pt(a45[0] + a45[1] - Z_SPLIT, Z_SPLIT)
    body = pr.revolve()
    more = grille()
    vane = [(VANE_R0, Z_DECK - .3), (VANE_R1, Z_DECK - .3), (VANE_R1, Z_ROOF0), (VANE_R0, Z_ROOF0)]
    short = [(56.6, Z_DECK - .3), (VANE_R1, Z_DECK - .3), (VANE_R1, Z_ROOF0), (56.6, Z_ROOF0)]
    more += [radial_prism(short if vent_closed(5 + 10 * i) else vane, VANE_T, 5 + 10 * i) for i in range(N_VANE)]
    more += [ring(LIP_IN[0], BLANK_R1, 12, Z_ROOF0).intersect(sector(50, 62, 5, 35, a, 2 * BLANK_HALF)) for a in (0, 180)]
    for a in A_BOSS:
        x, y = polar_xy(R_FEET, a)
        more += [cylinder(3.7, Z_SPLIT, Z_ROOF0, x, y), cone(9.4, 7.4, Z_DECK - 0.01, Z_DECK + 1.0, x, y)]
    more.append(roof_key(0.0))
    body = fuse_all(body, more)
    cuts = []
    for a in A_BOSS:
        x, y = polar_xy(R_FEET, a)
        cuts += [cylinder(1.65, Z_SPLIT - 1, Z_ROOF0 + 1, x, y), cone(5.0, 3.3, Z_SPLIT - 0.001, Z_SPLIT + 0.85, x, y)]
    return cut_all(body, cuts, sequential=True)


# ================================================================================================ A11 roof and neck
def roof_and_neck():
    r1 = R_DRUM
    e0 = 59.7
    pr = Profile("A11").pt(R_BORE, Z_BLOCK).pt(R_BORE, Z_HEAD).pt(26.0, Z_HEAD).pt(R_NECK, Z_HEAD - 4.0, 4.0).pt(R_NECK, Z_ROOF1, 4.6)
    lo = (r1, Z_ROOF0 + r1 - e0)
    soft(soft(pr, (R_NECK, Z_ROOF1), (r1, Z_ROOF1), lo, 0.9), (r1, Z_ROOF1), lo, (e0, Z_ROOF0), 0.3).pt(e0, Z_ROOF0).pt(14.4, Z_ROOF0).pt(14.4, Z_SEAT).pt(0, Z_SEAT).pt(0, Z_BLOCK)
    body = pr.revolve()
    cuts = [cylinder(1.15, 27, 33, *polar_xy(6.0, 45 + 90 * i)) for i in range(4)]
    cuts.append(box(-4, 4, 10.6, 13.6, 27, 33).intersect(cylinder(R_BORE, 20, 40)))   # wires
    cuts.append(roof_key(0.3))
    for a in A_BOSS:
        x, y = polar_xy(R_FEET, a)
        cuts += [cylinder(1.3, Z_ROOF0 - 1, Z_ROOF0 + 2.6, x, y), cone(3.4, 2.6, Z_ROOF0 - 0.001, Z_ROOF0 + 0.4, x, y)]
    for a in A_NECK:
        x, y = polar_xy(R_NECK_S, a)
        cuts += [cylinder(1.3, Z_HEAD - 9.6, Z_HEAD + 1, x, y), cone(2.6, 3.4, Z_HEAD - 0.4, Z_HEAD + .001, x, y)]
    return cut_all(body, cuts, sequential=True)


def fins(r, z0, z1, foot):
    """breakaway piece: a thin foot with a grid of fins (0.9 wide, 3.0 apart) in a cylinder r; foot = "low" or "high" """
    env = cylinder(r, z0, z1)
    s = [cylinder(r, z0, z0 + 0.6) if foot == "low" else cylinder(r, z1 - 0.6, z1)]
    for i in range(-4, 5):
        s += [box(-20, 20, 3.0 * i - 0.45, 3.0 * i + 0.45, z0, z1), box(3.0 * i - 0.45, 3.0 * i + 0.45, -20, 20, z0, z1)]
    return fuse_all(s[0], s[1:]).intersect(env)


def seat_puck():
    """under the motor seat, one empty layer below it; pushed out through the wire hole"""
    return fins(14.0, Z_ROOF0, Z_SEAT - 0.2, "low")


# ================================================================================================ A12 head bowl
BSL, H_BEV = 0.8, 9.4


def depth(a):
    """how far the bevel round the bottom of the head comes in: 0.5 at the front and back, 7.0 at the two grip sides"""
    return 0.5 + 6.5 * cos(radians(a)) ** 6


def bevel_solid(dr, z0, z1):
    """everything inside the bevel, moved in by dr (level); 39 degrees from the vertical all round"""
    ws = []
    for z in (z0, z1):
        p = [V(*polar_xy(R_HEAD - depth(a) + BSL * (z - Z_HEAD) - dr, a), z) for a in range(0, 360, 5)]
        ws.append(cq.Wire.assembleEdges([cq.Edge.makeSpline(p, periodic=True)]))
    return cq.Solid.makeLoft(ws, True)


def head_outside():
    return bevel_solid(0.0, Z_HEAD, Z_HEAD + H_BEV).intersect(cylinder(R_HEAD, Z_HEAD, Z_HEAD + H_BEV)).fuse(cylinder(R_HEAD, Z_HEAD + H_BEV - 0.4, Z_WALL)).clean()


def xr(x0, x1, r0, r1, z0, z1):
    """on both sides of the middle (x0 to x1; x0 = 0: one piece) between the radii r0 and r1, at the back"""
    s = ring(r0, r1, z0, z1)
    if not x0:
        return s.intersect(box(-x1, x1, 30, 60, z0, z1))
    return compound([s.intersect(box(min(q * x0, q * x1), max(q * x0, q * x1), 30, 60, z0, z1)) for q in (-1, 1)])


def cover_way():
    """what the wall of A12 loses for the cover: opening, the two pockets behind the lips, lead-ins at their hidden upper edge; over Z_REC no hidden wall"""
    w = TG_HW + CV_GAP
    out = [xr(0, CV_HW + CV_GAP, R_REC, 50, 30, 60), xr(0, w, 43.0, R_LIP, Z_REC, 60)]
    out += list(xr(PK_X0, w, R_PK, R_LIP, 30, 60).Solids())
    for x0, x1, r, c in ((0, PK_X0 + 0.01, R_REC, 0.6), (PK_X0, w, R_PK, 0.4)):
        q = poly_profile([(r + 0.05, Z_REC - c - 0.05), (r + 0.05, Z_REC + 0.1), (r - c - 0.1, Z_REC + 0.1)]).revolve()
        out += [q.intersect(xx) for xx in xr(x0, x1, 40, 50, 50, 60).Solids()]
    return out


def lock_line(cl):
    """outline (r, z) of the wall's lock groove; cl = height of free play over the lug's 45 degree face"""
    zt = Z_LKT + R_LK - R_GRV + cl
    return [(44.0, Z_BD1), (R_GRV, Z_BD1), (R_GRV, zt), (44.0, zt + R_GRV - 44.0)]


def ramp(p0, p1, a0, a1):
    """piece of the lock groove whose play goes evenly from p0 to p1: one smooth face"""
    from pkg_cap import swirl
    f = lambda t: lock_line(p0 + (p1 - p0) * min(max((t - a0) / (a1 - a0), 0.0), 1.0))                    # noqa: E731
    return swirl(f, a0 - 0.02, a1 + 0.02, max(1, int((a1 - a0) / 1.5 + 0.99))) if p0 != p1 else seg(lock_line(p0), a0 - 0.02, a1 + 0.02)


def head_bowl():
    body = head_outside()
    # inside
    lo = bevel_solid(2.4, Z_FL, Z_HEAD + H_BEV).fuse(cylinder(46, Z_HEAD + H_BEV - 0.1, Z_BD0 + 0.01)).intersect(cylinder(43.6, 30, 70))
    body = body.cut(lo).cut(box(-28.4, 28.4, -35.3, 35.3, Z_FL, Z_BD0 + 1).intersect(cylinder(R_BOWL - 0.1, 30, Z_BD0 + 1)))
    bore = cylinder(R_IN, Z_BD1, 60).cut(seg([(R_BACK, 40), (50, 40), (50, 60), (44.6, 60), (44.6, Z_REC), (R_BACK, Z_REC)], 72, 108))      # the wall stays thicker behind the cover
    body = body.cut(cylinder(44.4, Z_BD0, 60, 0, Y_BD)).cut(bore)
    # seats and keys for the board
    add = []
    ri = 40.5
    for a, w in ((0, 40), (180, 40), (270, 30)):
        add.append(seg([(ri, Z_BD0), (ri, Z_BD0 - 0.8), (43.8, Z_BD0 - 4.1), (44.5, Z_BD0 - 4.1), (44.5, Z_BD0)], a - w / 2, a + w / 2))
    for a in A_LEG.values():
        k = box(42.3, 45.4, -4.0, 4.0, Z_BD0 - 1.0, Z_BD1)
        k = k.fuse(xz_prism([(42.3, Z_BD0 - 0.5), (42.3, Z_BD0 - 1.0), (45.0, Z_BD0 - 4.4), (45.4, Z_BD0 - 4.4), (45.4, Z_BD0 - 0.5)], -4.0, 4.0))
        add.append(rot(k, a).translate(V(0, Y_BD, 0)))
    skin = bevel_solid(0.6, Z_HEAD, Z_HEAD + H_BEV).intersect(cylinder(46.0, Z_HEAD, Z_HEAD + H_BEV)).fuse(cylinder(46.0, Z_HEAD + H_BEV - 0.1, Z_WALL))
    body = fuse_all(body, [q.intersect(skin) for q in add])      # nothing shows outside
    # ways for the cells' wires round the two back corners of the pack: r 45.75, so 2.0 beside cells that lie in the middle; the wall keeps 1.25
    for a0, a1 in ((44, 66), (114, 136)):
        w = seg([(43.0, Z_FL), (45.75, Z_FL), (45.75, Z_BD0 - 1.8), (43.9, Z_BD0 + 0.05), (43.0, Z_BD0 + 0.05)], a0, a1)
        body = body.cut(w.intersect(bevel_solid(1.6, Z_FL, Z_BD0 + 0.1)))
    # hole over the neck, screws, wires
    cuts = [cylinder(R_BORE, 30, Z_FL + 1), cone(2 * R_BORE, 2 * R_BORE + 1.0, Z_FL - 0.5, Z_FL + 0.001)]
    for a in A_NECK:
        x, y = polar_xy(R_NECK_S, a)
        cuts.append(csk_cut(Z_FL, x, y, False, 5))
    cuts.append(rot(box(10.0, 39.6, -3.0, 3.0, Z_FL - 1.0, Z_FL + 1), A_WIRE))
    # its inner end is broken 0.6 x 45 where the wires bend over the edge of the hole
    e = poly_profile([(R_BORE - 0.5, Z_FL - 1.7), (R_BORE + 0.05, Z_FL - 1.6), (R_BORE + 0.65, Z_FL - 1.0), (R_BORE + 0.65, Z_FL - 0.9), (R_BORE - 0.5, Z_FL - 0.9)]).revolve()
    cuts.append(e.intersect(rot(box(10.0, 39.6, -3.0, 3.0, Z_FL - 2.0, Z_FL), A_WIRE)))
    # lock of the top plate: ways in from above, run, click, place at home
    hw = LK_HW + 0.45
    for a in A_LK:
        e = a + LK_HW                                                               # the lug's trailing edge at home; the click sits behind it
        cuts.append(seg([(44.0, Z_BD1), (R_GRV, Z_BD1), (R_GRV, 60), (44.0, 60)], a + LK_TURN - hw, a + LK_TURN + hw))
        cuts.append(seg(lock_line(PLAY_HOME), a - LK_HW - 0.45, e + 0.1))           # home; the stop is its end
        way = [(e + 0.1, PLAY_HOME), (e + 1.1, -BUMP), (e + 2.1, -BUMP), (e + 4.6, PLAY_RUN), (a + LK_TURN, PLAY_RUN)]
        for (a0, p0), (a1, p1) in zip(way, way[1:]):
            cuts.append(ramp(p0, p1, a0, a1))
    # USB: opening for the socket, recess for the cover, slot for its tooth
    cuts.append(box(-4.8, 4.8, 42, 48, Z_BD0, 60))
    cuts.append(box(-6.6, 6.6, 42, 44.3, Z_BD0 - 0.2, 60))
    cuts += cover_way()
    cuts.append(box(-2.3, 2.3, Y_SLOT, 47, Z_TOOTH - TRAVEL, 60))
    cuts.append(box(-2.3, 2.3, 42, 47, Z_BD0 - 0.2, 60))
    body = cut_all(body, cuts, sequential=True)
    # two clicks for the cover in the floor of the slot
    for z in (Z_CLICK, Z_CLICK2):
        body = body.fuse(xz_yridge(Y_SLOT, Y_CLICK, z, 2.4))
    return body


def xz_yridge(y0, y1, z, hx):
    """level ridge across x, 45 degree flanks, crest at y1"""
    h = y1 - y0
    w = cq.Wire.makePolygon([V(-hx, y0 - 0.3, z - 1.4 * (h + 0.3)), V(-hx, y1, z), V(-hx, y0 - 0.3, z + h + 0.3)], close=True)
    return cq.Solid.extrudeLinear(w, [], V(2 * hx, 0, 0))


# ================================================================================================ A15 USB cover
def usb_cover(dz=0.0):
    z1 = Z_WALL - 0.1
    s = xr(0, CV_HW, CV_IN, 50, Z_HEAD, z1).intersect(head_outside())
    more = list(xr(TG_X0, CV_HW, TG_R0, CV_IN + 0.3, Z_HEAD, z1).Solids()) + list(xr(TG_X0, TG_HW, TG_R0, TG_R1, Z_HEAD, z1).Solids())
    # tooth: rides in the slot under the socket, stops the cover when open
    t, y, c = Z_TOOTH, Y_TOOTH, 0.2
    w = cq.Wire.makePolygon([V(-1.9, y + c, t), V(-1.9, 46.4, t), V(-1.9, 46.4, t + 0.5 + 46.4 - y), V(-1.9, y, t + 0.5), V(-1.9, y, t + c)], close=True)
    more.append(cq.Solid.extrudeLinear(w, [], V(3.8, 0, 0)))
    # thumb ridge
    more.append(Profile("ridge").pt(46.5, 43.6).pt(47.0, 43.6).pt(47.9, 44.5, 0.3).pt(47.9, 45.1, 0.3).pt(47.0, 46.0).pt(46.5, 46.0).revolve(16.0, 82.0))
    return fuse_all(s, more).translate(V(0, 0, dz))


# ================================================================================================ A14 top plate with button
def lugs():
    """four lugs; only the last 3 degrees of each carry (full height), so that it meets the click at the end of the turn.
    Lugs and feet end flat at the plate's underside: where they shared the plate's rim with it, the kernel lost two of them"""
    lug = lambda z: [(R_LKI, Z_PL0), (R_LKI, Z_LK0 + 0.2), (R_LKI + 0.2, Z_LK0), (R_LK - 0.2, Z_LK0), (R_LK, Z_LK0 + 0.2), (R_LK, z), (R_PL, z + R_LK - R_PL), (R_PL, Z_PL0)]     # noqa: E731
    low = [(R_LKI, Z_PL0), (R_LKI, Z_LK0 + 0.2), (R_LKI + 0.2, Z_LK0), (R_LK - 0.5, Z_LK0), (R_LK - 0.3, Z_LK0 + 0.2), (R_LK - 0.3, Z_LKT - 0.2), (R_PL, Z_LKT + R_LK - R_PL - 0.5), (R_PL, Z_PL0)]
    neck = [(R_LKI, Z_PL0), (R_LKI, Z_LK0 + 0.2), (R_LKI + 0.2, Z_LK0), (R_PL - 0.2, Z_LK0), (R_PL, Z_LK0 + 0.2), (R_PL, Z_PL0)]
    return [fuse_all(seg(low, a - LK_HW, a + LK_HW), [seg(lug(Z_LKT), a + LK_HW - 3.0, a + LK_HW), seg(neck, a + LK_HW - 1.0, a + LK_HW + NECK_ON)] + flares(a)) for a in A_LK]


def flares(a):
    """45 degree wedges at the two ends of a lug's neck, under the plate"""
    out = []
    for e, q in ((a - LK_HW, -1), (a + LK_HW + NECK_ON, 1)):
        w = cq.Wire.makePolygon([V(40, q * y, z) for y, z in ((-0.5, Z_PL0), (NECK_FL, Z_PL0), (0, Z_PL0 - NECK_FL), (-0.5, Z_PL0 - NECK_FL))], close=True)
        out.append(rot(cq.Solid.extrudeLinear(w, [], V(8, 0, 0)), e).intersect(ring(R_LKI, R_PL, Z_LK0, Z_PL0)))
    return out


def feet():
    return [seg([(R_LKI, Z_PL0), (R_LKI, Z_HOLD), (43.6, Z_HOLD), (43.6, Z_PL0)], a0, a1) for a0, a1 in A_HOLD]


def top_plate(press=0.0):
    pr = Profile("A14").pt(0, Z_PL0).pt(R_PL, Z_PL0).pt(R_PL, Z_WALL + 0.2).pt(R_HEAD, Z_WALL + 0.2).pt(R_HEAD, Z_LID - 0.8).pt(R_HEAD - 0.8, Z_LID).pt(0, Z_LID)
    body = pr.revolve()
    add = [seg([(44.2, Z_WALL), (46.0, Z_WALL), (46.0, Z_WALL + .3), (44.2, Z_WALL + .3)], a - 6, a + 6) for a in A_PADS]
    body = fuse_all(body, add)
    # light: 36 small round holes in one even ring, a funnel under each. The five LEDs near the socket stand up to 6.6 degrees away from
    # their hole: there three flat pockets reach from the LEDs to the holes (floor 0.8 thick, on the bed in print, nothing hangs)
    funnel = [(0, Z_PL0 - 1), (1.5, Z_PL0 - 1), (1.5, Z_PL0), (0.8, Z_LID - 0.8), (0.8, Z_LID + 1), (0, Z_LID + 1)]
    cuts = [poly_profile(funnel).revolve().translate(V(x, y, 0)) for x, y in hole_xy()]
    cuts += [seg([(39.6, Z_PL0 - 1), (42.2, Z_PL0 - 1), (42.2, Z_LID - 0.8), (39.6, Z_LID - 0.8)], a0, a1).translate(V(0, Y_BD, 0)) for a0, a1 in LIGHT_POCKETS]
    for c in cuts:
        body = body.cut(c)
    # lugs and feet after the funnels: no nick in a neck
    under = lugs() + feet()
    want = body.Volume() + sum(q.Volume() for q in under)
    body = fuse_all(body, under)
    assert abs(body.Volume() - want) < 0.1, "a lug or foot got lost in the top plate"              # a valid solid can still miss one
    # button: disc on three arms in the plate's plane
    pocket = cylinder(ARM_R1 + SLOT_B + 0.8, Z_PL0 - 1, Z_LID - T_ARM)
    body = body.cut(pocket.cut(cylinder(R_BTN, 50, 60)))
    body = body.cut(cylinder(R_BTN + 0.1, 50, Z_LID - 1.6))
    sl = []
    for k in range(3):
        a = 90 + 120 * k
        sl.append(ring(R_BTN, ARM_R0, 50, 60).intersect(sector(1, 30, 50, 60, a + 14 + 53, 106)))          # inner slot: open but for 14 degrees at the arm's inner end
        sl.append(ring(ARM_R1, ARM_R1 + SLOT_B, 50, 60).intersect(sector(1, 30, 50, 60, a - 4 + 53, 106)))    # outer slot: open but for 14 degrees at the arm's outer end
        sl.append(rot(box(R_BTN + 0.1, ARM_R1 + SLOT_B - 0.1, -SLOT_B / 2, SLOT_B / 2, 50, 60), a - 2.5))        # between two arms
    body = body.cut(fuse_all(sl[0], sl[1:]))
    pip = cylinder(2.0, Z_PIP, Z_LID - 1.5, 0, Y_BD)
    return body.fuse(pip)


# ================================================================================================ A13 wheel, A16 shroud
WH_BED, SEAM_W = 24.0, 14.6                 # back plate's upper face (bed), joint of blades and shroud
TEN = (31.5, 38.5)


def _tenon(grow=0.0):
    import puck_fan
    from params import P
    from shapely.geometry import Point, Polygon
    b = Polygon(puck_fan._blade_outline(P["wheel"]["beta"][1], r_from=P["up14"]["blade_start_r"]))
    a = Point(0, 0).buffer(TEN[1], 256).difference(Point(0, 0).buffer(TEN[0], 256))
    return b.intersection(a).buffer(-0.4).buffer(0.4 + grow)                       # corners R0.4 on the foot, R0.6 in the slot


def _plan(poly, z0, z1):
    p = list(poly.simplify(0.01).exterior.coords)[:-1]
    return cq.Solid.extrudeLinear(cq.Wire.makePolygon([V(x, y, z0) for x, y in p], close=True), [], V(0, 0, z1 - z0))


def blade_angles():
    from params import P
    n = P["wheel"]["blades"]
    return [360.0 * i / n + 5.0 for i in range(n)]


def fan_wheel():
    """R5's eleven blades on one plain disc with the cup for the motor's bell. Each blade's lower edge is one line: flat on the shroud, then up at
    47 degrees and level over the inlet's tip (1.6 clear)"""
    import puck_fan
    from params import P
    from shapely.geometry import Polygon
    w = P["wheel"]
    R = w["r"]
    pr = Profile("wheel").pt(0, 13.6).pt(15.0, 13.6, 0.5).pt(15.0, 23.0, 1.0).pt(R, 23.0).pt(R, WH_BED - 0.3).pt(R - 0.3, WH_BED).pt(13.8 + 0.4, WH_BED)
    body = pr.pt(13.8, WH_BED - 0.4).pt(13.8, 14.8).pt(0, 14.8).revolve()
    env = poly_profile([(26.0, 17.3), (27.7, 17.3), (30.2, SEAM_W), (R, SEAM_W), (R, 23.2), (26.0, 23.2)]).revolve()
    blade = _plan(Polygon(puck_fan._blade_outline(w["beta"][1])), 14.0, 23.5).intersect(env)
    ten = _plan(_tenon(), 13.8, SEAM_W + 0.05)
    body = fuse_all(body, [s.rotate(O, Z, a) for a in blade_angles() for s in (blade, ten)])
    # one slot for shaft (dia 1.5) and both screws: three single holes left 0.25 between them
    slot = box(-2.5, 2.5, -1.15, 1.15, 12, 16).fuse(cylinder(1.15, 12, 16, -2.5, 0), cylinder(1.15, 12, 16, 2.5, 0)).clean()
    cuts = [slot] + [cylinder(1.5, 12, 16, *polar_xy(9.5, a)) for a in A_PUSH]
    return cut_all(body, cuts, sequential=True)


A_PUSH = (90, 210, 330)                     # three holes dia 3.0 in the cup's floor: here the breakaway piece is pushed out


def wheel_web():
    """in the wheel's cup, one empty layer under the cup's floor: an open grid (upside down: it stands on the bed, z 24). 0.4 free all round, 0.7 in
    the first three layers; three posts stand right under the three holes, where a rod can push it out"""
    z0 = 15.0
    env = cylinder(13.4, z0, WH_BED - 0.6).fuse(cylinder(13.1, WH_BED - 0.7, WH_BED))
    s = []
    for i in range(-3, 4):
        s += [box(-20, 20, 3.8 * i - 0.45, 3.8 * i + 0.45, z0, WH_BED), box(3.8 * i - 0.45, 3.8 * i + 0.45, -20, 20, z0, WH_BED)]
    s += [cylinder(1.8, z0, WH_BED, *polar_xy(9.5, a)) for a in A_PUSH]
    return fuse_all(s[0], s[1:]).intersect(env)


def wheel_shroud():
    import puck_fan
    from params import P
    w = P["wheel"]
    body = puck_fan.shroud_profile().revolve()
    body = body.fuse(ring(w["lip_r"][0], w["r"], w["lip_z"][1] - 0.4, SEAM_W)).intersect(cylinder(w["r"] + 1, 0.0, SEAM_W))
    c = _plan(_tenon(0.2), 12, 16)
    return cut_all(body, [c.rotate(O, Z, a) for a in blade_angles()])


def parts():
    return make()


def make(only=()):
    B = {
        "A9": lambda: Part("A9", "tube-and-skirt", 1, tube_and_skirt(), [("x", 180)], GRAPHITE2, "The lower half of R5's lower body; the seam to A10 is a fine groove round the drum.", {}),
        "A10": lambda: Part("A10", "vent-plate", 1, vent_plate(), [], GRAPHITE2, "Inlet, grille, all 36 slats and the lower lip of the vent in one piece; the slats run straight up to the roof.", {}),
        "A11": lambda: Part("A11", "roof-and-neck", 1, roof_and_neck(), [], GRAPHITE, "Drum top and neck; the head is screwed on.", {}, [seat_puck()], "Push the small round piece out from the neck side, through the wire hole, with a screwdriver."),
        "A12": lambda: Part("A12", "head-bowl", 1, head_bowl(), [], GRAPHITE, "Flat floor; the raised grip sides are one smooth bevel.", {}),
        "A13": lambda: Part("A13", "fan-wheel", 1, fan_wheel(), [("x", 180)], BLACK, "Same blades as R5; the shroud is A16.", {}, [wheel_web()], "Before A16 is glued on: push the round grid out of the cup with a rod or hex key of 2 to 2.5 mm through the three holes in the cup's floor, a little at each hole in turn; the wheel lies on its rim meanwhile."),
        "A14": lambda: Part("A14", "top-plate", 1, top_plate(), [("x", 180)], GRAPHITE, "Cap, light ring and button in one: 36 light holes, button on three thin arms.", {}),
        "A15": lambda: Part("A15", "usb-cover", 1, usb_cover(), [("x", 180)], GRAPHITE, "Slides down instead of bending: lies flush, clicks shut, cannot come off.", {"brim": 5}),
        "A16": lambda: Part("A16", "wheel-shroud", 1, wheel_shroud(), [("x", 180)], BLACK, "Ring of the fan wheel; glued onto the eleven blade feet.", {}),
    }
    return [f() for k, f in B.items() if not only or k in only]


if __name__ == "__main__":
    from pkg_lid import fine_stl
    cq.Shape.exportStl = fine_stl
    sys.exit(run("unit", make(sys.argv[1:]), sys.argv[1:]))
