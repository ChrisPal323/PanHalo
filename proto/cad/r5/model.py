"""R5 lid, 3D model of the design definition ../../docs/r5/R5_DESIGN.md (revision C). Every size comes from R5_geom.py.

Run:  python3 model.py [output folder]     writes r5_lid.step (one named, coloured body group per part)
Frame: z up, z = 0 at the glass top at the edge of its hole; the seat on a 10 in pan is z -73. Back (USB) = +y, front = -y.
Lid parts are drawn closed and at home, on nominal sizes. Soft parts are drawn squeezed, as they sit.
The points where the model departs from the definition are listed in README.md.
"""
import os
import sys
from math import asin, hypot, atan2, cos, degrees, pi, radians, sin, sqrt, tan

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.join(HERE, "..", "p1")
sys.path[:0] = [os.path.join(HERE, "..", "..", "docs", "r5"), P1]
sys.dont_write_bytecode = True
import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402
from lib import Profile, box, compound, cut_all, cylinder, fuse_all, poly_profile, polar_xy, ring, rot, sector  # noqa: E402
from R5_geom import *  # noqa: E402,F401,F403

O, Z = V(0, 0, 0), V(0, 0, 1)
A_BOSS, A_FIN, A_TAB, A_PIP = (60, 180, 300), (0, 120, 240), (90, 270), (30, 150, 270)
A_LEG = {"hook": 270, "right": 0, "left": 180, "back": 75}
A_WIRE = 112
GRAPHITE, GRAPHITE2, BLACK = (0.235, 0.247, 0.263, 1), (0.285, 0.298, 0.315, 1), (0.10, 0.10, 0.11, 1)
STEEL, SIL, GLOW, GLASS = (0.76, 0.77, 0.78, 1), (0.22, 0.23, 0.245, 1), (1.0, 0.90, 0.72, 1), (0.84, 0.92, 0.93, 0.25)
parts = []          # (number, name, shape, colour, material, density g/cm3 or None, group)


def add(no, name, shape, colour, material, rho, group):
    b = shape.BoundingBox()
    assert shape.isValid() and shape.Volume() > 0.05 and min(b.xlen, b.ylen) > 0.5, name
    parts.append((no, name, shape, colour, material, rho, group))
    print("%-3s %-34s valid %s  solids %d  %8.0f mm3" % (no, name, shape.isValid(), len(shape.Solids()), shape.Volume()), flush=True)


def rbox(r0, r1, w, z0, z1, deg):
    return rot(box(r0, r1, -w / 2, w / 2, z0, z1), deg)


def xz_prism(pts, y0, y1):
    w = cq.Wire.makePolygon([V(x, y0, z) for x, z in pts], close=True)
    return cq.Solid.extrudeLinear(w, [], V(0, y1 - y0, 0))


def radial_prism(pts, w, deg):
    return rot(xz_prism(pts, -w / 2, w / 2), deg)


def oval_ring(r, z0, z1, width, wall):
    """a soft tube squeezed between z0 and z1"""
    h, zc = z1 - z0, (z0 + z1) / 2
    o = cq.Workplane("XZ").center(r, zc).slot2D(width, h).revolve(360, (-r, 0, 0), (-r, 1, 0)).val()
    i = cq.Workplane("XZ").center(r, zc).slot2D(width - 2 * wall, h - 2 * wall).revolve(360, (-r, 0, 0), (-r, 1, 0)).val()
    return o.cut(i)


def vent_closed(a):
    """the vent is shut on the two grip sides"""
    return min(abs((a + 180) % 360 - 180), abs(a % 360 - 180)) < BLANK_HALF - 1


def blank(r0, r1, zt, a, half):
    pr = Profile("blank").pt(r0, zlow(r0) - 0.3).pt(r1, zlow(r1) - 0.3).pt(r1, zlow(r1) + DZ_VENT + zt).pt(r0, zlow(r0) + DZ_VENT + zt)
    return pr.revolve().intersect(sector(50, 62, 5, 35, a, 2 * half))


def zlow(r):
    return LIP_OUT[1] - (LIP_OUT[0] - r) * tan(radians(VENT_ANG))


# ------------------------------------------------------------------------------------------------ 1 glass, 2 rim, 3 gasket
def glass():
    m = (R_HOLE + R_EDGE) / 2
    pr = Profile("glass").pt(R_HOLE, 0).arc((m, go(m)), (R_EDGE, go(R_EDGE))).pt(138.7, gu(138.7)).arc((m, gu(m)), (R_HOLE, gu(R_HOLE)))
    return pr.revolve()


def rim(gl):
    soft = {(163.4, -68.0): 0.8, (162.8, -66.2): 1.2, (152, -65.2): 0.0, (145, -64.2): 14.0, (138.6, -60.6): 0.8, (119.0, -74.5): 0.3}
    pr = Profile("rim")
    for p in [q for q in RIM if q != (152, -65.2)]:                                  # one sweep instead of two on top
        pr.pt(p[0], p[1], soft.get(p, 0.0))
    return pr.revolve().cut(gl)


def gasket(gl):
    t = GK_T
    pr = Profile("gasket").pt(GK_RIN, gu(R_HOLE) - t, 0.8).pt(GK_ROUT, gu(GK_ROUT) - t, 0.5).pt(GK_ROUT, gu(GK_ROUT)).arc((50, gu(50)), (R_HOLE, gu(R_HOLE)))
    pr.pt(R_HOLE, 0).arc((50, go(50)), (GK_ROUT, go(GK_ROUT))).pt(GK_ROUT, go(GK_ROUT) + t, 0.5).pt(GK_RIN, t, 0.8)
    body = pr.revolve()
    z0, z1 = go(R_FEET) + t, go(R_FEET) + t + COL_H - COL_SQ
    for a in A_BOSS:
        x, y = polar_xy(R_FEET, a)
        col = cylinder(COL_OD / 2, z0 - 1.0, z1, x, y).cut(cylinder(COL_ID / 2, z0 + 0.7, z1 + 1, x, y)).cut(cq.Solid.makeSphere(RO + 0.4, V(0, 0, ZC), Z, -90, 90, 360))
        body = body.fuse(col)
    for a in A_FIN:
        body = body.cut(rbox(GK_RIN - 1, GK_RIN + 0.8, 2.0, -8, 4, a))
    return body


# ------------------------------------------------------------------------------------------------ 4 cap
def cap():
    zu = lambda r: slot_floor(r) - CAP_FLOOR_T                                      # noqa: E731
    pts = [(R_CHIM_I, Z_CHIM_TOP), (R_CHIM_O, Z_CHIM_TOP), (R_CHIM_O, -13.5), (38.9, -13.5), (38.9, -14.7), (42.0, -14.7), (42.0, -13.5),
           (74, slot_floor(74)), (R_NOZ, Z_NOZ_LIP), (76.2, -17.2), (76.2, -19.6), (R_SKIRT_O, -20.4), (R_SKIRT_O, Z_SKIRT_END), (R_SKIRT_I, Z_SKIRT_END),
           (R_SKIRT_I, zu(R_SKIRT_I)), (44, zu(44)), (44, -16.7), (36.6, -16.7), (R_CHIM_I, -15.7)]
    body = poly_profile(pts, "cap").revolve()
    rib = [(50, zu(50) + .3), (70.95, zu(70.95) + .3), (70.95, zu(70.95) - .1), (67, -19.7), (50, -19.7)]      # nothing lower than z -19.7: the filter must rise 1.75
    ribs = [radial_prism(rib, 1.6, a) for a in range(0, 360, 30) if a not in A_TAB]
    for a in A_TAB:                                                                 # a pair 4.6 apart takes the filter's beam
        ribs += [rot(xz_prism(rib, s * 3.1 - 0.8, s * 3.1 + 0.8), a) for s in (-1, 1)]
    gate = ring(50.0, 51.2, -19.7, zu(50) + .3)                                     # ring rib with two gates: a filter turned wrongly cannot go in
    ribs.append(cut_all(gate, [rot(box(45, 55, -2.3, 2.3, -25, 0), a) for a in A_TAB]))
    noz = [rbox(74.8, 76.0, RIB_T, -17.6, -12, a + 15).intersect(cq.Solid.makeSphere(RO - TG, V(0, 0, ZC), Z, -90, 90, 360)) for a in range(0, 360, 30)]
    pips = [rbox(R_SKIRT_O - 0.5, R_SKIRT_O + 1.3, 6.0, -26.6, -25.0, a) for a in A_PIP]
    hw = degrees(asin(LUG_W / 2 / 37.5))
    lugs = [sector(R_CHIM_O - 0.5, R_CHIM_O + LUG_PROUD, Z_SPIG_END + SHELF, Z_SPIG_END + SHELF + LUG_H, a, 2 * hw) for a in LUG_ANG]
    body = fuse_all(body, ribs + noz + pips + lugs)
    cuts = []
    for a in A_TAB:                                                                 # spring tab 12 x 16 x 1.4: slits beside it, thinned from outside
        cuts += [rot(box(33, 38, s * 6.5 - 0.5, s * 6.5 + 0.5, Z_CHIM_TOP - 16, Z_CHIM_TOP + 1), a) for s in (-1, 1)]
        cuts.append(rot(ring(R_CHIM_I + 1.4, 38, Z_CHIM_TOP - 16, Z_CHIM_TOP + 1).intersect(box(30, 40, -6.2, 6.2, -20, 20)), a))
    body = cut_all(body, cuts, sequential=True)
    tabs = []
    for a in A_TAB:
        tooth = xz_prism([(R_CHIM_I + 1.0, 1.0), (R_CHIM_O + TOOTH_PROUD, 1.0), (R_CHIM_O + TOOTH_PROUD, 2.4), (R_CHIM_I + 1.6, 4.0), (R_CHIM_I + 1.0, 4.0)], -5.9, 5.9)
        ledge = xz_prism([(R_CHIM_I - LEDGE, 0), (R_CHIM_I + 0.6, 0), (R_CHIM_I + 0.6, 2.4), (R_CHIM_I - LEDGE, 1.5)], -5.4, 5.4)
        ear = box(R_CHIM_I - EAR, R_CHIM_I + 0.6, -3, 3, 4.5, 7.5)
        tabs += [rot(s.intersect(cylinder(R_CHIM_O + TOOTH_PROUD, -20, 20)), a) for s in (tooth, ledge, ear)]
    body = fuse_all(body, tabs)
    return body


# ------------------------------------------------------------------------------------------------ 5 basket, 6 mesh, 7 frame, 8 pack
def basket():
    ri = R_BK_O - BK_T
    c = R_CONE_I
    pr = Profile("basket").pt(R_BK_O, Z_BK_TOP, 0.3).pt(R_BK_O, -36.9, 1.8).pt(R_CONE_O, -36.2, 0.8).pt(c, Z_CONE_END - 0.2, 0.4).pt(c, Z_BK_DISH, 0.8)
    pr.pt(0, Z_BK_DISH).pt(0, Z_BK_DISH + BK_T).pt(c - BK_T, Z_BK_DISH + BK_T).pt(c - BK_T, Z_CONE_END + 0.9).pt(R_CONE_O - 0.5, -35.0).pt(ri, -35.7, 0.6).pt(ri, Z_BK_TOP, 0.3)
    body = fuse_all(pr.revolve(), [ring(71.4, ri + 0.3, -32.8, -31.62)])
    hooks = [radial_prism([(67.0, -34.55), (ri + 0.3, -34.55), (ri + 0.3, -32.4), (71.6, -32.4), (71.0, -33.0), (67.0, -33.0)], 6.0, a) for a in A_HOOK]
    body = fuse_all(body, hooks)
    ang = degrees(atan2(7.0, 9.0))                                                  # the slope
    slot = cq.Workplane("XY").slot2D(SLOT_L, SLOT_W).extrude(6).translate((0, 0, -3)).val()
    slot = slot.rotate(O, V(0, 1, 0), -ang).translate(V(45.5 - 0.35, 0, -39.4 + 0.45))
    body = body.cut(compound([rot(slot, 360.0 * i / N_SLOT + 3.75) for i in range(N_SLOT)]))
    # hook slot, angle from the pip at home towards the entry: way in, ramp, crest, and a pocket 1.0 deep in which the basket drops
    cuts = []
    for a in A_PIP:
        se = lambda t0, t1, z1, z0=-28.6: sector(ri - 0.6, R_BK_O + 1, z0, z1, a + (t0 + t1) / 2, t1 - t0)      # noqa: E731
        steps = [(5.4 + i * 0.65, 5.4 + (i + 1) * 0.65 + 0.02, -26.0 + (i + .5) * 0.1) for i in range(10)]
        cuts.append(fuse_all(se(-2.9, 2.92, -25.0), [se(2.9, 5.42, -26.0), se(11.9, 18.1, Z_BK_TOP + 1)] + [se(*q) for q in steps]))
    return cut_all(body, cuts, sequential=True)


def mesh():
    """etched disc, drawn as a thin plate with its rim notches (15,500 holes of 0.5 are not drawn), turned home"""
    d = cylinder(R_MESH, Z_MESH0, Z_MESH0 + MESH_T)
    return cut_all(d, [rbox(66.4, 73, 7.0, -36, -34, a + 60) for a in A_HOOK])


def frame():
    z1, z2 = Z_PACK_TOP - PACK_H, Z_PACK_TOP
    r_o = 68.5                                                                      # was 70.4: a 4.0 tube needs 4.7 of width (README)
    body = poly_profile([(67.3, z2 + .3), (r_o, z2 + .3), (r_o, Z_FRAME_FLANGE_TOP), (73.2, Z_FRAME_FLANGE_TOP), (73.2, z1), (67.3, z1)]).revolve()
    top = Z_BEAM_TOP
    zc = lambda r: -18.5 - max(r - 49.3, 0) * 2.57 / 18.7                          # noqa: E731  1.8 under the cap's floor, so that the filter can rise
    beam = [(-68, z2), (68, z2), (68, zc(68)), (49.3, top), (-49.3, top), (-68, zc(68))]
    add_ = [rot(xz_prism(beam, -BEAM_W / 2, BEAM_W / 2), 90)]
    for a in A_TAB:
        add_.append(rbox(POST_R - POST_T, POST_R, POST_W, z2 + 0.5, Z_POST_TOP, a).intersect(cylinder(POST_R, -30, 10)))
        r0 = POST_R - POST_T
        add_.append(radial_prism([(r0 + .2, Z_POST_TOP - 1), (r0 - POST_RIB_D, Z_POST_TOP - 5), (r0 - POST_RIB_D, z2 + .5), (r0 + .2, z2 + .5)], POST_RIB_T, a))
        add_ += [rot(xz_prism([(r0, top - .1), (POST_R, top - .1), (POST_R, z2), (r0, z2)], -6, 6), a)]     # foot of the post, down to the pack's top
    return fuse_all(body, add_)


def pack():
    t = 0.6                                                                         # half the drawn cloth thickness
    z1, z2 = Z_PACK_TOP - PACK_H, Z_PACK_TOP
    n, p = N_PLEAT, PLEAT_PITCH
    x0 = -n * p / 2
    mid = [(x0 + i * p / 2, z1 if i % 2 == 0 else z2) for i in range(2 * n + 1)]
    h = t / sin(atan2(PACK_H - 2 * t, p / 2)) * 1.0                                 # shift along x that gives the thickness
    lo = [(x - h, z) for x, z in mid]
    up = [(x + h, z) for x, z in mid]
    legs = []
    for i in range(2 * n):
        q = [lo[i], up[i], up[i + 1], lo[i + 1]]
        legs.append(xz_prism(q, -70, 70))
    s = fuse_all(legs[0], legs[1:])
    return s.intersect(cylinder(R_PACK + 0.25, z1, z2))


# ------------------------------------------------------------------------------------------------ 11 lower body
def lower():
    zb = go(R_FEET) + GK_T + COL_H - COL_SQ
    pr = Profile("lower").pt(R_DRUM, Z_FOOT, 0.3).pt(*LIP_OUT).pt(*LIP_IN).pt(56.2, Z_DECK1).pt(38, Z_DECK1).pt(38, 12.0).pt(31, 12)
    s = sqrt(0.5)
    pr.arc((31 - 4 * s, 16 - 4 * s), (27, 16)).pt(26, 16).arc((31 - 5 * s, 16 - 5 * s), (31, 11)).pt(36, 11).pt(36, Z_GR0).pt(R_SPIG_I, Z_GR0)
    pr.pt(R_SPIG_I, Z_SPIG_END).pt(R_FLANGE, Z_SPIG_END).pt(R_FLANGE, Z_SPIG_END + FLANGE_H).pt(R_SPIG_O, Z_SPIG_END + FLANGE_H + 1).pt(R_SPIG_O, Z_DECK0, 1.0)
    pr.pt(60, Z_DECK0, 1.0).pt(60, 2.0).pt(60.8, Z_FOOT)
    body = pr.revolve()
    vt = lambda r, dz=0.0: zlow(r) + DZ_VENT + 0.8 + dz                             # noqa: E731
    vane = [(VANE_R0, zlow(VANE_R0)), (VANE_R1, zlow(VANE_R1) - 0.4), (VANE_R1, vt(VANE_R1)), (VANE_R0, vt(VANE_R0))]
    short = [(56.8, zlow(56.8)), (VANE_R1, zlow(VANE_R1) - 0.4), (VANE_R1, vt(VANE_R1)), (56.8, vt(56.8))]
    more = [radial_prism(short if vent_closed(5 + 10 * i) else vane, VANE_T, 5 + 10 * i) for i in range(N_VANE)]
    more += [blank(BLANK_R0, BLANK_R1, 0.8, a, BLANK_HALF) for a in (0, 180)]
    more += [cylinder(D_FOOT / 2, zb - 1.0, Z_DECK0 + .5, *polar_xy(R_FEET, a)) for a in A_BOSS]
    more += [radial_prism([(39.2, 10.4), (44.0, 10.4), (44.0, 1.6), (45.1, 1.4), (45.1, -3.6), (44.0, -4.6), (39.2, -4.6)], FIN_T, a) for a in A_FIN]
    more += [ring(max(i * 4.4, 0.01) if i else 0.0, i * 4.4 + 1.5, Z_GR0, Z_GR1) if i else cylinder(1.5, Z_GR0, Z_GR1) for i in range(6)]
    more += [rbox(1.0, 23.0, 1.5, Z_GR0, Z_GR1, 60 * i) for i in range(6)]
    more += [radial_prism([(23, Z_GR0), (36.4, Z_GR0), (36.4, 11.2), (31, 11.2), (27.5, 11.0), (24, Z_GR1), (23, Z_GR1)], 1.5, 10 * i) for i in range(36)]
    hw = degrees(asin(5.5 / 37.5))
    more += [sector(R_SPIG_O - .3, R_SPIG_O + 1.2, Z_SPIG_END + .1, -6.5, a - 10, 2 * hw + 24) for a in LUG_ANG]
    body = fuse_all(body, more)
    cuts = []
    for a in LUG_ANG:
        cuts.append(sector(R_SPIG_I - .5, R_CHIM_O + LUG_PROUD + .4, Z_SPIG_END - 1, -7.6, a - 20, 2 * hw))          # way in
        cuts.append(sector(R_SPIG_I - .5, R_CHIM_O + LUG_PROUD + .4, Z_SPIG_END + SHELF, -7.6, a - 10, 2 * hw + 20))   # run of 20 degrees
        cuts.append(sector(R_SPIG_I - .5, R_CHIM_O + LUG_PROUD + .4, Z_SPIG_END + SHELF - .6, -7.6, a - 20 + hw + 2.5, 5))   # lead-in, 0.6 lower
    cuts += [rot(box(36, 40.5, -6.3, 6.3, 0.8, 4.2), a) for a in A_TAB]
    for a in A_BOSS:
        x, y = polar_xy(R_FEET, a)
        cuts += [cylinder(4.5, zb - 2, zb, x, y), cylinder(3.1, zb - 1, zb + 2.5, x, y), cylinder(1.7, zb, Z_DECK1 + 1, x, y)]
    return cut_all(body, cuts, sequential=True)


# ------------------------------------------------------------------------------------------------ 12 upper body
def saddle_prism(sgn, dz, r_lim, below, y=60):
    """one raised side: everything outside (below=True: under) one smooth S-shaped surface, as a solid. dz lifts it to the bowl's floor"""
    zu, zr = Z_HEAD_UNDER + dz, SCOOP_ROOF + dz
    a, b = V(28.6 * sgn, -y, zu), V(38.0 * sgn, -y, zr)
    e = [cq.Edge.makeSpline([a, V(33.3 * sgn, -y, (zu + zr) / 2), b], tangents=[V(sgn, 0, 0), V(sgn, 0, 0)])]
    far = -9.0 if below else 40.0                                                    # stays above the drum
    p = [b, V(r_lim * sgn, -y, zr), V(r_lim * sgn, -y, zu + far), V(28.6 * sgn, -y, zu + far), a]
    e += [cq.Edge.makeLine(p[k], p[k + 1]) for k in range(4)]
    return cq.Solid.extrudeLinear(cq.Wire.assembleEdges(e), [], V(0, 2 * y, 0))


def flap_solid(g=0.0):
    """USB cover, lying in the head's wall; g = gap round it"""
    w = FLAP_W / 2 + g
    s_ = box(-w, w, 40, 50, Z_FLAP0 - g, Z_WALL_TOP + 0.01)
    s_ = s_.fillet(2.0, [e for e in s_.Edges() if abs(e.tangentAt(.5).y) > .9 and e.Center().z < Z_FLAP0 + 0.1])
    s_ = s_.intersect(ring(R_FLAP - g, R_HEAD + (2.0 if g else 0.0), 40, 60))
    if g:                                              # finger scoop under the cover's lower edge
        s_ = s_.fuse(cylinder(5.0, 0, 3.0).rotate(O, V(1, 0, 0), -90).translate(V(0, R_FLAP - 0.4, Z_FLAP0 + 1.8)))
    return s_


def upper():
    # outside: straight lines and tangent radii only, so that the surface has no kinks
    pr = Profile("upper body").pt(*UP_IN).pt(*UP_OUT).pt(R_DRUM, 27.0, 1.4).pt(44.0, Z_DRUM_TOP, 60.0).pt(R_NECK, Z_DRUM_TOP, 5.8).pt(R_NECK, Z_HEAD_UNDER, 4.0)
    pr.pt(R_HEAD, Z_HEAD_UNDER, 3.5).pt(R_HEAD, Z_WALL_TOP).pt(0, Z_WALL_TOP).pt(0, Z_MOT1).pt(14.4, Z_MOT1).pt(14.4, 25.4)
    pr.pt(26, 25.4).pt(40, 25.3).pt(52, 25.0)
    body = pr.revolve()
    for sgn in (1, -1):                                                             # raised sides
        body = body.cut(saddle_prism(sgn, 0, 60, True))
    edge = [e for e in body.Edges() if abs(e.Center().x) > 30 and e.geomType() != "LINE" and 39.2 < e.Center().z < 45 and all(abs(hypot(*e.positionAt(t).toTuple()[:2]) - R_HEAD) < 0.01 for t in (0.1, 0.5, 0.9)) and e.BoundingBox().zmin < SCOOP_ROOF + .01 < e.BoundingBox().zmax + .02]
    print("edges to round on the raised sides:", len(edge))
    try:
        f = body.fillet(1.2, edge)
        body = f if f.isValid() else body
    except Exception as x:                                                          # noqa: BLE001
        print("not rounded:", x)
    # the bowl: open to dia 40 in the middle, floor 1.6 thick everywhere
    bowl = box(-60, 60, -60, 60, Z_FLOOR, 70)
    for sgn in (1, -1):
        bowl = bowl.cut(saddle_prism(sgn, 1.6, 70, True, 61))
    body = body.cut(bowl.intersect(cylinder(43.6, 30, 70))).cut(cylinder(R_BOWL, Z_BOARD0, 60)).cut(cylinder(R_FLOOR_HOLE, 31.3, 60))
    body = body.cut(box(-28.4, 28.4, -34.9, 34.9, Z_FLOOR, 49.4).intersect(cylinder(R_BOWL - 0.1, 30, 60)))    # the pack's corners reach past the board's ledge (README)
    pads = [sector(40.5, 44.5, 46.6, Z_BOARD0, a, w) for a, w in ((0, 40), (180, 40), (270, 30))]        # wider board seats where the pack leaves room (README)
    posts = [cylinder(3.5, Z_DECK1, 25.6, *polar_xy(R_FEET, a)) for a in A_BOSS]
    # wall round the tool slot: a tool cannot reach the battery
    guard = box(38.8, 44.6, -5.4, 5.4, 40.0, 48.2).intersect(cylinder(45.2, 30, 60)).cut(box(40.0, 50, -4.4, 4.4, Z_FLOOR, 49))
    body = fuse_all(body, posts + pads + [rot(guard, A_TOOL)])
    vt = lambda r: zlow(r) + DZ_VENT + 0.9                                          # noqa: E731
    cuts = [radial_prism([(VANE_R0 - .3, 14), (VANE_R1 + .3, 16), (VANE_R1 + .3, vt(VANE_R1 + .3)), (VANE_R0 - .3, vt(VANE_R0 - .3))], VANE_T + 0.6, 5 + 10 * i) for i in range(N_VANE)]
    body = body.cut(compound(cuts))
    body = cut_all(body, [blank(BLANK_R0 - 0.3, BLANK_R1 + 0.3, 0.9, a, BLANK_HALF + 0.5) for a in (0, 180)], sequential=True)
    c2 = [cylinder(1.25, Z_DECK1 - 1, 24.7, *polar_xy(R_FEET, a)) for a in A_BOSS]
    c2 += [cylinder(1.15, 27, 33, *polar_xy(6.0, 45 + 90 * i)) for i in range(4)]
    c2 += [box(-4, 4, 10.6, 13.6, 27, 33)]          # wire slot
    c2 += [box(-3.0, 3.0, 18, 39.6, 39.6, 41).rotate(O, Z, A_WIRE - 90)]                                                   # trench
    c2 += [rot(box(41.9, 43.1, -1.6, 1.6, 38, 42), A_TOOL)]                         # tool slot
    c2 += [box(-4.8, 4.8, 43, 49, 48.1, 52)]           # USB notch
    c2 += [flap_solid(0.15)]                           # flat recess in which the USB cover lies flush
    c2 += [rbox(44.8, R_BOWL + 0.8, 8.0, 49.7, 50.7, a) for a in A_LEG.values()]
    return cut_all(body, c2, sequential=True)


# ------------------------------------------------------------------------------------------------ 13 wheel, 14 motor
def wheel():
    import puck_fan
    from params import P
    w, _ = puck_fan.build_wheel(P["wheel"]["blades"], P["wheel"]["beta"][1])               # r4's wheel: same blades, shroud, back plate
    w = w.cut(cylinder(20.5, 10, 23.05)).cut(cylinder(20.5, 23.0, 30))
    hub = Profile("hub").pt(0.75, Z_WH0).pt(15, Z_WH0, 0.5).pt(15, 23.1).pt(20.6, 23.1).pt(20.6, 24.1).pt(13.7, 24.1).pt(13.7, 14.8).pt(0.75, 14.8).revolve()
    hub = cut_all(hub, [cylinder(1.1, 12, 16, x, 0) for x in (-2.5, 2.5)] + [cylinder(1.5, 12, 16, *polar_xy(9.5, a)) for a in (90, 210, 330)])
    return fuse_all(w, [hub])


def motor_parts():
    base = fuse_all(cylinder(10, 26.4, Z_MOT1), [cylinder(3.2, 17.6, 26.6)])
    base = cut_all(base, [cylinder(0.8, 24, 30, *polar_xy(6.0, 45 + 90 * i)) for i in range(4)] + [cylinder(1.0, 10, 30)] + [cylinder(3.17, 17.65, 23.85).cut(cylinder(2.9, 17, 24))])
    coil = fuse_all(ring(3.15, 6.0, 17.7, 23.8), [rbox(5.8, 11.2, 2.6, 17.2, 24.2, 30 * i) for i in range(12)])
    bell = ring(0.75, 13.0, 14.8, 16.0).fuse(ring(11.7, 13.0, 15.9, 25.6))
    bell = cut_all(bell, [sector(5.6, 10.8, 14, 17, 40 * i + 20, 26) for i in range(9)] + [cylinder(0.8, 14, 17, x, 0) for x in (-2.5, 2.5)])
    return base, coil, bell, cylinder(0.75, 11.8, 27.5)


def screw(d, l, head_d, head_h, x, y, z_seat, up, drive=0.9):
    """head on z_seat, thread pointing up or down; a hex or cross recess drawn as a hexagon"""
    s = 1 if up else -1
    sh = cq.Solid.makeCylinder(d / 2, l, V(x, y, z_seat), V(0, 0, s))
    hd = cq.Solid.makeCylinder(head_d / 2, head_h, V(x, y, z_seat), V(0, 0, -s))
    hx = cq.Workplane("XY").polygon(6, drive * 2).extrude(head_h * 0.6).val()
    hx = hx.translate(V(x, y, z_seat - s * head_h - (0 if s > 0 else head_h * 0.6)))
    return hd.fuse(sh).cut(hx)


# ------------------------------------------------------------------------------------------------ 22 glow seal, 23 top cap
def seal():
    zb = Z_TOP - BUTTON_RECESS
    z0 = Z_SEAL0
    pts = [(0, zb), (5.0, zb), (5.0, z0 + .6), (7.0, z0 + .6), (7.2, Z_CAP0), (R_TOPCAP, Z_CAP0), (R_TOPCAP, Z_TOP), (R_CHAMF_TOP, Z_TOP), (R_HEAD, Z_WALL_TOP), (R_BOWL, Z_WALL_TOP),
           (R_BOWL, z0), (7.0, z0), (5.0, z0), (5.0, z0 + .2), (2.6, z0 + .2), (2.6, Z_BOARD1 + 1.6), (0, Z_BOARD1 + 1.6)]
    pr = Profile("seal")
    for p in dict.fromkeys(pts):
        pr.pt(p[0], p[1], 0.5 if p == (5.0, zb) else 0)
    body = cut_all(pr.revolve(), [rbox(41.9, 44.4, 8.4, z0 - .5, Z_CAP0, a) for a in A_LEG.values()])
    # USB cover: a flap on the back edge that swings up; its lip plugs into the socket's mouth
    lip = cq.Workplane("XZ").center(0, USB_Z + 1.64).slot2D(8.0, 2.2).extrude(-2.2).val().translate(V(0, R_FLAP + 0.1 - 2.2, 0))
    lip = lip.cut(box(-3.6, 3.6, 40, R_FLAP, USB_Z + 1.64 - 0.5, USB_Z + 1.64 + 0.5))
    hinge = cylinder(0.25, -12, 12).rotate(O, V(0, 1, 0), 90).translate(V(0, R_FLAP, Z_WALL_TOP - 0.45))       # thin line to bend on
    root = ring(R_FLAP, 46.6, Z_WALL_TOP - 0.1, Z_WALL_TOP + 0.3).intersect(box(-FLAP_W / 2, FLAP_W / 2, 40, 50, 50, 53))
    out = body.fuse(flap_solid().cut(hinge)).fuse(root).fuse(lip)
    assert out.Volume() > 5000 and len(out.Solids()) == 1, "the glow seal lost material when its cover was joined"
    return out


def topcap():
    pr = Profile("top cap").pt(7.2, Z_CAP0).pt(R_TOPCAP - .02, Z_CAP0).pt(R_TOPCAP - .02, Z_TOP).pt(7.6, Z_TOP).pt(7.2, Z_TOP - .4)
    legs = []
    for a in A_LEG.values():
        legs.append(radial_prism([(42.1, Z_CAP0 + .5), (42.1, 49.6), (43.4, 49.6), (45.6, 49.9), (45.6, 50.5), (43.4, 50.6), (43.4, Z_CAP0 + .5)], 7.6, a))
    return fuse_all(pr.revolve(), legs)


# ------------------------------------------------------------------------------------------------ 20 board (new layout still to be drawn: parts and places are illustrative)
USB_Z = Z_BOARD0 - 0.22                                 # underside of the sunk socket


def board():
    import board_models as B
    z = Z_BOARD1
    pcb = cylinder(44.0, Z_BOARD0, z)
    cuts = [box(-5.0, 5.0, 38.6, 46, 47, 51), rot(box(41.5, 46, -4, 4, 47, 51), A_WIRE)]
    cuts += [rbox(41.9, 46, 8.6, 47, 51, a) for a in A_LEG.values()]
    pcb = cut_all(pcb, cuts)
    out = {}

    def put(pieces, x, y, r=0, dz=0.0):
        for s, col in pieces:
            s = s.rotate(O, Z, r).translate(V(x, y, z + dz))
            out.setdefault(tuple(col), []).append(s)
    led = B.chip2(1.6, 0.8, 0.6, B.LED_BODY, 0.3) + [(box(-0.45, 0.45, -0.35, 0.35, 0.6, 0.72), B.LENS["WHITE"])]
    for i in range(36):
        a = 95 + 10 * i if i not in (0, 35) else (98 if i == 0 else 82)
        put(led, *polar_xy(40.9, a), a + 90)
    # LED resistors
    for i in range(36):
        a = 90 + 10 * i + 5
        if abs(((a - 90 + 180) % 360) - 180) > 16 and abs(((a - A_WIRE + 180) % 360) - 180) > 14:
            put(B.chip2(1.0, 0.5, 0.35, B.RES_BLACK, 0.22), *polar_xy(38.2, a), a + 90)
    put(B.tact_ts1187a(), 0, 0)
    put(B.esp32_c3_mini(), -22, -10, 90)
    ic = lambda L, W, H=0.9: B.nolead(L, W, H, int(L / 0.5) - 2, int(W / 0.5) - 2)    # noqa: E731
    put(ic(7, 5), 17, -10); put(ic(4, 4), 12, 24); put(ic(3, 3), 24, 8); put(ic(2, 2), 28, 16); put(ic(3, 3), -8, -24)
    put([(box(-3.3, 3.3, -3.3, 3.3, 0, 2.7), B.IND_GREY)], 22, 25)
    put([(box(-2.0, 2.0, -2.0, 2.0, 0, 2.0), B.IND_GREY)], 10, -20)
    put(B.chip2(3.2, 1.6, 0.9, B.FUSE_WHITE, 0.5), -24, 14, 90)
    for x, y, r in [(17, -17, 0), (17, -3.5, 0), (24.5, -10, 90), (28, -10, 90), (12, 30.2, 0), (5.5, 24, 90), (27, 3.5, 0), (15, 17.5, 0), (-24, 20.5, 0), (-14.5, 10, 90)]:
        put(B.chip2(3.2, 1.6, 1.6, B.CER_TAN, 0.5), x, y, r)
    for i in range(14):
        put(B.chip2(1.0, 0.5, 0.5, B.CER_TAN if i % 2 else B.RES_BLACK, 0.25), -13 + (i % 7) * 2.1, -29 - 2.2 * (i // 7), 90)
    for i in range(10):
        put(B.chip2(1.0, 0.5, 0.5, B.RES_BLACK if i % 3 else B.CER_TAN, 0.25), 8 + (i % 5) * 2.0, 9 + 2.2 * (i // 5), 90)
    put([(box(-3.2, 3.2, -2.0, 2.0, 0, 2.6), B.PICO_NATURAL)], -20, 23, -40)                # low 3-pin pack plug
    pads = [(box(-1.0, 1.0, -0.65, 0.65, 0, 0.05), B.GOLD)]
    for i in range(5):
        x, y = polar_xy(39.2, A_WIRE)
        t = (i - 2) * 1.6
        put(pads, x - t * sin(radians(A_WIRE)), y + t * cos(radians(A_WIRE)), A_WIRE)
    # sunk USB-C socket in the wall's notch
    usb = [(s, c) for s, c in B.usb4105()]
    usb = [(s.rotate(O, Z, 180), c) for s, c in usb]
    for s, c in usb:
        out.setdefault(tuple(c), []).append(s.scale(1.0).translate(V(0, 42.4, USB_Z)))
    return pcb, out


def wire(pts, d):
    e = cq.Edge.makeSpline([V(*p) for p in pts]) if len(pts) > 2 else cq.Edge.makeLine(V(*pts[0]), V(*pts[1]))
    w = cq.Wire.assembleEdges([e])
    c = cq.Workplane(cq.Plane(origin=pts[0], normal=e.tangentAt(0).toTuple())).circle(d / 2).wires().val()
    return cq.Solid.sweep(c, [], w, True, True)


def poly_wire(pts, d):
    """round wire along straight runs with ball joints"""
    s = []
    for a, b in zip(pts, pts[1:]):
        v = V(*b) - V(*a)
        s.append(cq.Solid.makeCylinder(d / 2, v.Length, V(*a), v))
    s += [cq.Solid.makeSphere(d / 2, V(*p), Z, -90, 90, 360) for p in pts[1:-1]]
    return fuse_all(s[0], s[1:])


def build():
    g = glass()
    add(1, "Glass dome", g, GLASS, "Glass", 2.5, "Lid")
    add(2, "Silicone rim, four seats", rim(g), SIL, "Silicone rubber", 1.15, "Lid")
    add(3, "Hole gasket with spring columns", gasket(g), (0.62, 0.64, 0.66, 1), "Silicone rubber", 1.15, "Lid")
    add(4, "Cap", cap(), GRAPHITE2, "PA12", 1.01, "Lid")
    add(5, "Basket", basket(), STEEL, "316 stainless", 7.9, "Filter")
    add(6, "Etched mesh disc", mesh(), (0.55, 0.57, 0.58, 1), "Etched 304 stainless, 0.25", 5.3, "Filter")
    add(7, "Filter frame", frame(), (0.55, 0.57, 0.60, 1), "PA12", 1.01, "Filter")
    add(8, "Pleated carbon filter", pack(), (0.16, 0.16, 0.17, 1), "Carbon filter cloth", 0.35, "Filter")
    add(9, "Filter seal tube", oval_ring(71.3, Z_FRAME_FLANGE_TOP, Z_SKIRT_END, 4.6, 0.5), (0.70, 0.30, 0.26, 1), "Silicone rubber", 1.15, "Filter")
    add(10, "Tube-end seal", oval_ring(40.45, -14.7, Z_SPIG_END, 3.08, 0.5), (0.70, 0.30, 0.26, 1), "Silicone rubber", 1.15, "Lid")
    add(11, "Lower body with vent vanes", lower(), GRAPHITE2, "PA12", 1.01, "Fan unit")
    add(12, "Upper body with neck and head", upper(), GRAPHITE, "PA12", 1.01, "Fan unit")
    add(13, "Fan wheel", wheel(), BLACK, "PA12", 1.01, "Turning")
    base, coil, bell, shaft = motor_parts()
    add(14, "Motor base", base, (0.20, 0.20, 0.22, 1), "Motor base, aluminium", 2.7, "Fan unit")
    add(14, "Motor windings", coil, (0.72, 0.42, 0.20, 1), "Motor windings", 4.0, "Fan unit")
    add(14, "Motor bell", bell, (0.30, 0.31, 0.33, 1), "Motor bell, steel and magnets", 5.0, "Turning")
    add(14, "Motor shaft", shaft, STEEL, "Motor shaft steel", 7.8, "Turning")
    add(15, "Motor screws M2 x 5", compound([screw(2.0, 5.0, 3.8, 1.3, *polar_xy(6, 45 + 90 * i), 31.3, False, .75) for i in range(4)]), STEEL, "304 stainless", 7.9, "Fan unit")
    add(16, "Wheel screws M2 x 4", compound([screw(2.0, 3.8, 3.4, 1.2, x, 0, Z_WH0, True, .75) for x in (-2.5, 2.5)]), STEEL, "304 stainless", 7.9, "Turning")
    zb = go(R_FEET) + GK_T + COL_H - COL_SQ + 2.5
    add(17, "Body screws 3 x 14", compound([screw(3.0, 14.0, 5.6, 2.2, *polar_xy(R_FEET, a), zb, True, 1.0) for a in A_BOSS]), STEEL, "304 stainless", 7.9, "Fan unit")
    z0 = Z_FLOOR + PAD_SQ
    cells = [box(-28, 25, y0 + .1, y0 + 34.4, z0, z0 + CELL_T_NEW) for y0 in (-34.5, 0)]
    cells = [c.fillet(0.9, [e for e in c.Edges() if abs(e.tangentAt(0.5).x) > .9]) for c in cells]
    add(18, "Battery cells", compound(cells), (0.72, 0.74, 0.77, 1), "Li-ion pouch cell", 2.0, "Fan unit")
    add(18, "Battery protection strip", box(25.1, 28, -32, 32, z0 + .3, z0 + 3.4), (0.80, 0.62, 0.16, 1), "FR-4 circuit board", 1.85, "Fan unit")
    pad = box(-28, 28, -34.5, 34.5, Z_FLOOR, Z_FLOOR + PAD_SQ).cut(box(-3.0, 3.0, 10, 45, 39, 42).rotate(O, Z, A_WIRE - 90))    # open over the wires
    add(19, "Foil-faced foam pad", pad, (0.88, 0.88, 0.86, 1), "Silicone foam", 0.25, "Fan unit")
    pcb, comps = board()
    add(20, "Circuit board", pcb, (0.09, 0.32, 0.20, 1), "FR-4 circuit board", 1.85, "Fan unit")
    names = {}
    for col, ss in comps.items():
        n = "Board parts %d" % (len(names) + 1)
        names[col] = n
        add(20, n, compound(ss), col, "Electronic component", 3.0, "Fan unit")
    wx, wy = polar_xy(42.8, A_WIRE)
    leads = []
    for i in range(3):
        o = (i - 1) * 1.5
        f = lambda r, z: (*[a + b for a, b in zip(polar_xy(r, A_WIRE), polar_xy(o, A_WIRE - 90))], z)
        leads.append(poly_wire([(o, 10.1, 27.2), (o, 12.0, 27.2), (o, 12.0, 34.0), f(18, 40.42), f(38.8, 40.42), f(39.8, 41.8), f(42.6, 47.2), f(42.6, 50.1)], 1.35))
    add(14, "Motor wires", compound(leads), (0.12, 0.12, 0.13, 1), "Copper wire, silicone insulated", 3.0, "Fan unit")
    add(22, "Glow seal with button", seal(), GLOW, "Silicone rubber", 1.15, "Fan unit")
    add(23, "Top cap", topcap(), GRAPHITE, "PA12", 1.01, "Fan unit")
    return parts


def write(out):
    import export
    A = cq.Assembly(name="R5 lid")
    groups = {}
    for no, name, s, col, mat, rho, grp in parts:
        lab = "%02d %s" % (no, name)
        A.add(s, name=lab, color=cq.Color(*col))
    export.write_assembly_step(A, os.path.join(out, "r5_lid.step"))


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "out")
    os.makedirs(out, exist_ok=True)
    build()
    import pickle
    for i, p in enumerate(parts):
        p[2].exportBrep(os.path.join(out, "b%02d.brep" % i))
    pickle.dump([(p[0], p[1], p[3], p[4], p[5], p[6]) for p in parts], open(os.path.join(out, "parts.pkl"), "wb"))
    write(out)
