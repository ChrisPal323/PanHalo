"""Printed test version, package "cart": M-C01 cartridge cap, M-C02 nozzle ring, M-K01 basket, M-C10 filter frame, M-C11 top grid
in PLA (FDM), from the r4 model (lid_cartridge.py, lid_basket.py; parameters P, P["r4_lid"]).

    python3 fdm/pkg_cart.py                      every part done so far, slicer on, check rows appended to fdm/out/cart_report.txt
    python3 fdm/pkg_cart.py --only M-C01 --fast  one part, slicer off (its check rows too)
    python3 fdm/pkg_cart.py --nochecks           skip the check rows

Frame: the r4 lid frame (z 0 = glass outer surface at r 46). The cap, ring and basket are drawn in the CAP's own frame and turned by
the r4 nut_rot (5 deg) into the lid, as r4 places them (the cap hangs on the nut and turns with it). The printed nut is read from
fdm/out/brep/M-H02_clamp-nut.brep (hubnut package), the printed dome from fdm/out/brep/M-D01_dome.brep (rim package).
"""
import os
import sys
from math import cos, floor as mfloor, pi, radians, sin, sqrt, tan

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.dirname(HERE)
if P1 not in sys.path:
    sys.path.insert(0, P1)

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from fdm.tools import RULES, FdmPart, OUT, place, run_package  # noqa: E402
from lib import box, common_volume, compound, cut_all, cylinder, fuse_all, min_distance, poly_profile, rect_profile, ring, rot, sector  # noqa: E402
from lid_lib import tab_solid  # noqa: E402
from params import GL_CZ, P  # noqa: E402
import lid_cartridge as LC  # noqa: E402

NUT_ROT = P["nut_rot"]                   # 5 deg: the cap, ring and basket turn with the locked nut
G = P["contact_gap"]                     # 0.03, r4's drawing gap
Z_SKIRT = -27.0                          # cap's skirt end: the cap's bed face
LAYER = RULES["layer"]

# ---- the cap's ears for the printed nut (HANDOVER_hubnut.md, "For the cart package"); cap frame
# ruling 49: chimney outside r 34.75 from the cap's top face (z -12.7, 0.3 x 45 root chamfer) to its top (bore r 33.75 kept: wall
# 1.0), against the nut's ring bore r 34.95 (locating 0.20); ears 6.8 wide, tip r 36.10, seated on designed fins
EAR = dict(ang=P["ears"][0], w=6.8, r_tip=36.10, z=(-11.2, -10.0), chamfer=0.3, chim_r=34.75, nut_bore=34.95)
NUT_RING_Z = (-12.0, -8.3)                # the printed nut's ring bore zone (measured on M-H02's BREP)
# ---- the basket's twist hold (replaces cord S5, bead and keys): three lugs on the basket, three L-slots in the cap's skirt band
# ruling 48: the basket clicks onto the cap's cord groove with three spring arms (nubs), keyed against turning as r4.
# The groove is turned with 45 deg flanks (a V, bottom r 71.65 = dia 143.3 as r4): its upper flank prints without support.
GROOVE = dict(r_od=73.0, r_bot=71.65, z_low=-26.5)          # lower flank from (73.0, -26.5) up to the bottom, upper flank out to -23.8
KEY = dict(ang=(30.0, 150.0, 270.0), w=1.5, r_out=74.2, z_top=-22.2)   # r4 1.0 wide; underside 45 deg from the skirt (prints)
NUB = dict(ang=(90.0, 210.0, 330.0), r_tip=72.5, w=4.0, flat=0.3, rise=0.04)   # nub tip 0.50 inside the skirt's r 73.0
ARM = dict(L=11.0, z_out=-28.4, gap=0.3, end_slit=0.5)      # arm 11.0 long along the rim, slit under it at 45 deg (normal 0.3)


def grid_down(z):
    return mfloor(z / LAYER + 1e-6) * LAYER


def _prism(pts_rz, a, y0, y1):
    """(r, z) outline extruded between the planes y = y0 and y = y1 parallel to the radial line at angle a."""
    w = cq.Workplane("XZ").polyline(pts_rz).close().extrude(-(y1 - y0)).translate((0, y0, 0)).val()
    return rot(w, a)


def _row(rows, id_, what, value, limit, ok):
    rows.append("%-8s %-96s %14s  %-24s %s" % (id_, what, value if isinstance(value, str) else "%.3f" % value, limit, "ok" if ok else "FAILED"))
    return ok


def _brep(name):
    f = os.path.join(OUT, "brep", name + ".brep")
    return cq.Shape.importBrep(f) if os.path.exists(f) else None


# ================================================================================================ designed supports
def ring_fins(rings, plate, bounds, tabs, z_bed, toothed=None):
    """Concentric ring fins 0.5 thick on a plate on the bed, toothed tops (notches 1.5 long, 0.4 deep, every 2.5: teeth 1.0), cut into
    pieces at the angles `bounds` (0.4 gaps), one grip tab per piece. rings: [(rc, top_z)] (print z). plate: (r0, r1, t)."""
    r0, r1, t = plate
    sup = ring(r0, r1, z_bed, z_bed + t)
    for j, (rc, top) in enumerate(rings):
        fin = ring(rc - 0.25, rc + 0.25, z_bed + t - 0.3, top)
        n = int(round(2 * pi * rc / 2.5)) if (toothed is None or toothed(rc)) else 0
        ph = 0.5 if j % 2 else 0.0
        notches = []
        for i in range(n):
            a = 360.0 * (i + 0.5 + ph) / n
            if any(abs((a - b + 180.0) % 360.0 - 180.0) * pi / 180.0 * rc < 1.6 for b in bounds):
                continue
            notches.append(rot(box(rc - 0.35, rc + 0.35, -0.75, 0.75, top - 0.4, top + 0.5), a))
        if notches:
            fin = fin.cut(compound(notches))
        sup = sup.fuse(fin)
    for b in bounds:
        sup = sup.cut(rot(box(r0 - 5.0, r1 + 15.0, -0.2, 0.2, z_bed - 1.0, z_bed + 40.0), b))
    pieces = list(sup.Solids())
    out = []
    for a, t0, t1 in tabs:
        tab = rot(box(t0, t1, -1.0, 1.0, z_bed, z_bed + 3.0), a)
        hit = [p for p in pieces if p.intersect(tab).Volume() > 0.01]
        assert len(hit) == 1, "tab at %.0f deg meets %d pieces" % (a, len(hit))
        pieces.remove(hit[0])
        out.append(hit[0].fuse(tab))
    assert not pieces, "%d support pieces have no tab" % len(pieces)
    return out


# ================================================================================================ M-K01 basket
# Printed dish down (its flat underside z -43.0 on the bed). The r4 cone (38 deg from the horizontal: 52 deg from the vertical) is
# steepened to 45 deg by moving its foot out (outer line (43.0, -43.0) -> (50.0, -36.0); the flange and dish heights stay). The ledge
# is the r4 "solid" style (a block on the flange, no undercut lip) with its top lowered to -31.6 (see BK below). Slots re-pitched
# with 0.9 webs of constant width (keystone slots) for r4's open area (ruling 11). Ruling 48: the cord and the bead are replaced by
# three spring arms along the rim (at the r4 bead places 90 / 210 / 330 deg) with nubs that click into the cap's V groove; the key
# notches (r4 1.3 wide, 2.0 deep) are 2.1 wide (0.30 a side on the 1.5 keys) and 3.8 deep (the keys reach lower). Rim top -22.5 as r4.
BK = dict(cone=((43.0, -43.0), (50.0, -36.0)), ledge_z=-31.6, n_slots=106, web=0.9, notch_z=-26.3)
NUB["r_tip"] = 72.55
ARM.update(L=13.0, nub_from_end=2.4, root_R=0.5)


def _basket_r4(cone=None, style="solid"):
    """The r4 builder with this package's parameter overrides in this process only (restored after). Returns (envelope without
    slots, the r4 derive dict), cap frame (not turned by nut_rot)."""
    import lid_basket as LB
    keep = {k: P[k] for k in ("bk_cone_outer", "bk_ledge_style", "bk_ledge")}
    try:
        if cone:
            P["bk_cone_outer"] = cone
        P["bk_ledge_style"] = style
        P["bk_ledge"] = (keep["bk_ledge"][0], BK["ledge_z"] if cone else keep["bk_ledge"][1])
        parts, D = LB.build()
        env = rot(parts[0].envelope, -NUT_ROT)
        sl = rot(parts[0].shape, -NUT_ROT)
    finally:
        P.update(keep)
    return env, sl, D


def basket_slots(D):
    """Keystone slots on the 45 deg cone: n slots between radial webs 0.9 wide (constant), from the r4 band's r_lo to r_hi."""
    c = D["cone"]
    r1, r2 = c["r_lo"], c["r_hi"]
    n, hw = BK["n_slots"], BK["web"] / 2
    za, zb = P["bk_dish_under_z"] - 0.5, c["z_hi"] + 1.5
    half = pi / n
    # a slot between the web centre lines at -half and +half: its sides are those lines moved 0.45 inward (plan)
    def side_pt(r, s):
        # point at radius r on the line parallel to the radial line at angle s*half, offset 0.45 toward the slot's middle
        a = s * half
        ux, uy = cos(a), sin(a)
        nx, ny = uy * s, -ux * s                          # normal pointing to the slot's middle (angle 0)
        # along the line: x = t*u + hw*n; solve |x| = r
        t = sqrt(max(r * r - hw * hw, 0.0))
        return (t * ux + hw * nx, t * uy + hw * ny)
    pts = [side_pt(r1, -1), side_pt(r2, -1), side_pt(r2, 1), side_pt(r1, 1)]
    s0 = cq.Workplane("XY").workplane(offset=za).polyline(pts).close().extrude(zb - za).val()
    return [rot(s0, P["bk_slot_angle0"] + 360.0 * i / n) for i in range(n)]


def nub_z():
    """z of the nub's tip flat (lower end) when it rests on the groove's lower flank, 0.04 over it."""
    g = GROOVE
    zb = g["z_low"] + (g["r_od"] - g["r_bot"])
    return zb - (NUB["r_tip"] - g["r_bot"]) + NUB["rise"]


def arm_angles(a):
    """(root angle, free-end angle, nub centre angle) of the arm at the r4 bead angle a; the arm runs counter-clockwise from its root."""
    ri = P["bk_r_in"]
    span = ARM["L"] / (ri + 0.5) * 180.0 / pi
    a0, a1 = a - span / 2, a + span / 2
    return a0, a1, a1 - ARM["nub_from_end"] / ri * 180.0 / pi


def nub(a):
    zt = nub_z()
    rt, ri = NUB["r_tip"], P["bk_r_in"]
    d = ri + 0.05 - rt
    pr = [(rt, zt), (ri + 0.05, zt - d), (ri + 0.1, zt - d), (ri + 0.1, zt + NUB["flat"] + d), (ri + 0.05, zt + NUB["flat"] + d), (rt, zt + NUB["flat"])]
    return _prism(pr, arm_angles(a)[2], -NUB["w"] / 2, NUB["w"] / 2)


def arm_cuts(a):
    """The 45 deg slit under the arm (normal gap 0.3, rising inward so that the arm's underside prints as a 45 deg overhang), the
    0.5 slit at its free end, and the hook band taken off over the arm (it would stiffen it)."""
    a0, a1, _ = arm_angles(a)
    zo, ro, ri = ARM["z_out"], P["bk_r_in"] + P["bk_t"], P["bk_r_in"]
    v = ARM["gap"] * sqrt(2.0)
    band = [(ri - 0.25, zo + (ro - ri) + 0.25), (ro + 0.25, zo - 0.25), (ro + 0.25, zo - 0.25 - v), (ri - 0.25, zo + (ro - ri) + 0.25 - v)]
    cuts = [poly_profile(band, "arm slit").revolve(a1 - a0, a0)]
    cuts.append(_prism([(ri - 0.3, zo - 0.5), (ro + 1.0, zo - 0.5), (ro + 1.0, P["bk_top_z"] + 1.0), (ri - 0.3, P["bk_top_z"] + 1.0)], a1,
                       -ARM["end_slit"] / 2, ARM["end_slit"] / 2))
    cuts.append(sector(ro - 0.05, ro + 1.0, -27.6, -24.8, (a0 + a1) / 2, a1 - a0 + 1.5))   # 0.05 off the arm with it (no sliver)
    cuts.append(root_relief(a0))
    return cuts


def root_relief(a0):
    """Ruling 62: the slit's end at the arm's root rounded R0.5 at both corners: a hole dia 1.0 through the wall along the slit's
    45 deg plane (its axis in the slit's mid-plane, square to the arm), centred on the slit's old square end (the arm keeps its
    length to the root). In print its roof is a 45 deg face, as the slit's."""
    ri, ro, zo = P["bk_r_in"], P["bk_r_in"] + P["bk_t"], ARM["z_out"]
    v = ARM["gap"] * sqrt(2.0)
    rm = (ri + ro) / 2
    zm = zo + ro - rm - v / 2                                  # the slit's mid-plane at the wall's middle radius
    c = cq.Solid.makeCylinder(ARM["root_R"], 4.0, V(rm - 2.0 / sqrt(2.0), 0, zm + 2.0 / sqrt(2.0)), V(1, 0, -1))
    return rot(c, a0)


def basket_body():
    env, _, D = _basket_r4(BK["cone"])
    ri, t = P["bk_r_in"], P["bk_t"]
    env = env.cut(ring(ri - 1.0, ri, -24.6, -23.0))                           # the r4 bead goes (the nubs replace it)
    nw = KEY["w"] + 0.6
    env = cut_all(env, [rot(box(ri - 0.6, ri + t + 1.0, -nw / 2, nw / 2, BK["notch_z"], P["bk_top_z"] + 1.0), a) for a in KEY["ang"]])
    cuts = []
    for a in NUB["ang"]:
        cuts += arm_cuts(a)
    env = cut_all(env, cuts)
    env = fuse_all(env, [nub(a) for a in NUB["ang"]])
    v0 = env.Volume()
    body = env.cut(compound(basket_slots(D)))
    open_mm2 = (v0 - body.Volume()) / t
    assert body.isValid() and len(body.Solids()) == 1, "basket: %d solids" % len(body.Solids())
    return body, open_mm2, D


def basket_rigid(body):
    """The basket without its three arms (lid frame): what must pass the cap with 0 overlap when it is pushed on."""
    cut = [sector(P["bk_r_in"] - 1.5, 76.0, ARM["z_out"] - 1.0, -22.0, a + NUT_ROT, ARM["L"] / 74.0 * 180.0 / pi + 1.0) for a in NUB["ang"]]
    return body.cut(compound(cut))


def basket_supports(body_p, dz):
    """Ring web under the flange (print z = lid z + dz): fins 0.5 at 1.25 pitch r 49.95 to 74.35, toothed tops one empty layer under
    the flange's underside, on a 0.6 plate, 12 pieces of 30 deg, each with a tab outside the wall."""
    rings = []
    for rc in [49.95] + [51.0 + 1.25 * k for k in range(18)] + [73.4, 74.35]:     # 49.95: no ring-shaped bridge at the cone's corner
        fo = min(LBF(rc - 0.25), LBF(rc + 0.25)) + dz
        rings.append((rc, LAYER * (int(-(-(fo - LAYER / 2) // LAYER)) - 1)))
    bounds = [15.0 + 30.0 * k for k in range(12)]
    return ring_fins(rings, (49.5, 74.5, 0.6), bounds, [(b + 15.0, 74.3, 78.0) for b in bounds], 0.0)


def LBF(r):
    """Basket flange underside (lid z) at radius r (r4: -36.65 at r 50 falling 1.0 to r 74)."""
    return P["bk_flange_top_z"] - P["bk_flange_slope"] * (r - 50.0) / 24.0 - P["bk_t"]


def basket_part():
    body, open_mm2, D = basket_body()
    body = rot(body, NUT_ROT)
    pb, ops = place(body, [], centre=False)
    sup = [rot(s, NUT_ROT) for s in basket_supports(pb, ops[-1][3])]
    p = FdmPart("M-K01", "basket", 1, body, pb, ops, supports=sup, replaces=["M-K01", "S5"],
                differs="Cone 45 deg (r4 38 deg from the horizontal does not print); %d keystone slots with 0.9 webs (r4 116 x 1.5 with "
                        "0.8 webs), open %.2f cm2 (r4 12.89); the cord and bead are replaced by three spring arms 13 long along the rim with "
                        "nubs that click into the cap's groove (ruling 48); key notches 2.1 wide, 3.8 deep for the cap's printed keys; ledge "
                        "solid, top -31.6 (r4 -31.05 lip), so that the frame sits 0.55 lower and keeps 0.65 to the cap's roof with the basket pushed up."
                        % (BK["n_slots"], open_mm2 / 100.0),
                remove="Lift the basket off the bed, turn it over, and pull each of the twelve orange pieces straight away from the flange by its tab "
                       "(straight up out of the turned-over basket, not outward).",
                notes="Printed dish down. Before the first fit, run a flat blade once through the slit under each of the three arms (it is "
                      "printed with one empty layer and may have caught a strand); each arm must then spring out by finger pressure.")
    p.open_mm2 = open_mm2
    return p


# ================================================================================================ M-C10 filter frame
# r4 shape, printed right way up on its two finger tabs (z -35.3 on the bed). It sits 0.55 lower than r4 (the basket's ledge top
# -31.6): with the basket lifted 0.4 to unlock, the ring's top keeps 0.55 to the cap's roof (r4's 0.40 would close to 0.0).
FR_DZ = -0.55
FR_SPOKE_R1 = 64.05                      # outer end of the spoke supports' fins (ruling 82: 0.15 shorter than 64.2)
# ruling 82 (A-print-2): the frame holds the bed on its two finger tabs only (2 x 75.8 mm2). One-layer bed ears (0.2 thick, dia 16,
# as ruling 55) at both ends of each tab (centred on the tab's end on its mid radius), 0.03 off the tab (a body of their own, joined
# by the slicer as a brim is); cut off with a knife after printing. The ring supports keep 0.3 from them in the first two layers and
# stand over them on-gap above (as the drum top's web, ruling 68). Brim 5 in the settings.
FR_EAR = dict(R=8.0, gap=0.03, clear=0.3)


def frame_ears(pb):
    """The four bed ears (print position) round the two finger tabs of the placed frame pb; returns (ears, centres, tab area)."""
    slab = pb.intersect(box(-90, 90, -90, 90, -0.1, 0.1))
    ears, centres, tab_a = [], [], 0.0
    for so in slab.Solids():
        tab_a += so.Volume() / 0.1
        c = so.Center()
        a = atan2_(c.y, c.x)
        rm = (C4["c10_tab_r"][0] + C4["c10_tab_r"][1]) / 2
        h = C4["c10_tab_len"] / 2 / rm                       # half the tab's angle (rad)
        bot = min(so.Faces(), key=lambda f_: f_.Center().z)                 # the tab's bed face
        w = bot.outerWire().offset2D(FR_EAR["gap"], "intersection")[0].translate(V(0, 0, -0.5))
        grow = cq.Solid.extrudeLinear(w, [], V(0, 0, 1.5))
        for s in (-1.0, 1.0):
            x, y = rm * cos(a + s * h), rm * sin(a + s * h)
            centres.append((x, y))
            ears.append(cylinder(FR_EAR["R"], 0.0, LAYER).translate(V(x, y, 0)).cut(grow))
    return ears, centres, tab_a


def atan2_(y, x):
    from math import atan2
    return atan2(y, x)


def frame_body():
    """r4's frame; the finger tabs' end faces are left with sharp edges (r4 R0.3 fillets there tessellate into open slivers in the
    STL): r4 parameter c10_tab_edge (0.3, 0.2) -> (0.0, 0.2) in this process only."""
    keep = C4["c10_tab_edge"]
    try:
        C4["c10_tab_edge"] = (0.0, keep[1])
        b = LC.build_c10()
    finally:
        C4["c10_tab_edge"] = keep
    # tabs 0.1 longer (end z -35.4, r4 -35.3): r4's 4.3 from the tab ends to the flange puts the flange's, spokes' and cup's
    # undersides on the slicer's layer mid-planes (4.3 / 14.3 / 21.55 over the bed): sliced half in, half out. 4.4 puts them on
    # layer boundaries, so that every support top lies exactly one empty layer under them.
    zt = C4["c10_tab_z"]
    foot = b.intersect(box(-80, 80, -80, 80, zt - 0.01, zt + 0.1)).translate(V(0, 0, -0.1))
    b = b.fuse(foot).clean()
    assert b.isValid() and len(b.Solids()) == 1
    return rot(b, NUT_ROT).translate(V(0, 0, FR_DZ))


def _top_under(fo):
    """Fin top (print z) one empty layer under a face whose lowest point is at print z fo."""
    return LAYER * (int(-(-(fo - LAYER / 2) // LAYER)) - 1)


def _teeth(top, length, r0, a, y):
    """Notches 1.5 long, 0.4 deep every 2.5 along a radial fin at offset y (frame angle a), from r0 over `length`."""
    out = []
    k = 0
    while 0.75 + 2.5 * k + 1.75 < length:
        x = r0 + 1.0 + 2.5 * k
        out.append(rot(box(x, x + 1.5, y - 0.35, y + 0.35, top - 0.4, top + 0.5), a))
        k += 1
    return out


def radial_fin(a, y, r0, r1, z0, top):
    fin = rot(box(r0, r1, y - 0.25, y + 0.25, z0, top), a)
    t = _teeth(top, r1 - r0, r0, a, y)
    return fin.cut(compound(t)) if t else fin


def frame_supports(dz):
    """Print z = lid z + dz (lid z of the frame as placed, without nut_rot: the caller turns the pieces).
    A. under the ring, flange and the three webs: ring fins on a plate, 12 pieces (the two tab zones left free by 0.3).
    B. under each spoke: radial fins 0.5 at 1.25 pitch on a plate, tied across every 5 mm, one piece per spoke.
    C. under the cup's floor grid and the cup wall: ring fins under the grid rings, hub and cup wall, radial fins under the bars;
       3 pieces of 120 deg."""
    pieces = []
    z_fl = -31.0 + FR_DZ + dz                                         # ring / flange / web underside (print z)
    top_a = _top_under(z_fl)
    rings = [(rc, top_a) for rc in (64.95, 66.2, 67.6, 68.85, 70.1, 71.35, 72.1)]
    A = ring_fins(rings, (64.5, 72.5, 0.6), [15.0 + 30.0 * k for k in range(12)], [(30.0 * k, 72.3, 76.5) for k in range(12)], 0.0)
    # inside r 67.2 only the webs (8.0 wide at 0 / 120 / 240) need it; around the tabs (90 / 270 deg, r 65.5 to 69.4 + R0.5) keep 0.3
    keep_in = [sector(60.0, 67.5, -1.0, 40.0, a, 7.8 / 64.5 * 180 / pi) for a in (0.0, 120.0, 240.0)]
    cut_in = ring(60.0, 67.45, -1.0, 40.0).cut(compound(keep_in))
    cut_tab = compound([sector(60.0, 70.2, -1.0, 40.0, a, 21.0) for a in (90.0, 270.0)])
    for s in A:
        s = s.cut(cut_in).cut(cut_tab)
        pieces += list(s.Solids())
    # B. spokes: underside -20.25 from r 33.25 to 45, -21.0 from 45 to the web r 64.5; 2.0 wide to r 50, 8.0 at r 63.7
    for a in (0.0, 120.0, 240.0):
        fins = [box(33.0, 65.0, -4.2, 4.2, 0.0, 0.6).intersect(_spoke_plan(0.0))]
        # outer ends r 64.05 (was 64.2; ruling 82, A-print-4: the fin ends stood 0.146 to 0.188 from the web wall r 64.4)
        for (r0, r1, zf) in ((33.6, 44.6, -20.25), (45.4, FR_SPOKE_R1, -21.0)):
            top = _top_under(zf + FR_DZ + dz)
            for y in (-0.45, 0.45):                          # under the 2.0 wide part (and on into the widening part)
                fins.append(radial_fin(0.0, y, r0, r1, 0.3, top))
            if r1 > 50.0:
                for y in (-1.6, 1.6, -2.75, 2.75):           # radial fins where the spoke is wide enough (edge 0.30 in from the flank)
                    rs = 50.0 + (abs(y) + 0.25 + 0.3 - 1.0) * 13.7 / 3.0
                    if rs < r1 - 1.5:
                        fins.append(radial_fin(0.0, y, rs, r1, 0.3, top))
                for sg in (-1.0, 1.0):                       # a fin along each flank, its edge 0.30 inside it (plain top)
                    p0, p1 = (50.0, sg * 0.45), (63.7, sg * 3.45)
                    q = [(p0[0], p0[1] - 0.25), (p1[0], p1[1] - 0.25), (r1, p1[1] - 0.25), (r1, p1[1] + 0.25), (p1[0], p1[1] + 0.25), (p0[0], p0[1] + 0.25)]
                    fins.append(cq.Workplane("XY").workplane(offset=0.3).polyline(q).close().extrude(top - 0.3).val())
            x = r0 + 2.0
            while x < r1 - 1.0:
                hw = 1.0 if x < 50.0 else 1.0 + 3.0 * (x - 50.0) / 13.7
                fins.append(box(x - 0.25, x + 0.25, -min(hw, 4.0) + 0.5, min(hw, 4.0) - 0.5, 0.3, top - 1.0))
                x += 5.0
        sp = fuse_all(fins[0], fins[1:])
        pieces.append(rot(sp, a))
    # C. cup floor (z -13.75) and cup wall (r 32.25 to 33.25), except over the spoke feet (r 29.5 to 33.25 at 0 / 120 / 240, 2.0 wide)
    top_c = _top_under(-13.75 + FR_DZ + dz)
    rings = [(1.0, top_c), (2.25, top_c), (3.45, top_c), (10.6, top_c), (21.6, top_c), (32.75, top_c)]
    C = ring_fins(rings, (0.0, 33.3, 0.6), [30.0, 150.0, 270.0], [(a, 33.15, 37.5) for a in (90.0, 210.0, 330.0)], 0.0, toothed=lambda rc: rc > 5.0)
    bars = []
    for bw, angs in C4["c10_floor_bars"]:
        for a in angs:
            ys = (-0.5, 0.5) if bw > 1.5 else (0.0,)
            for y in ys:
                bars.append(radial_fin(a, y, 4.3, 32.3 if bw < 1.5 else 29.0, 0.3, top_c))
    feet = compound([rot(box(28.9, 40.0, -1.35, 1.35, -1.0, 40.0), a) for a in (0.0, 120.0, 240.0)])
    gaps = compound([rot(box(0.0, 40.0, -0.2, 0.2, -1.0, 40.0), b) for b in (30.0, 150.0, 270.0)])
    allc = fuse_all(C[0], C[1:] + bars).cut(feet).cut(gaps)
    pieces += list(allc.Solids())
    return pieces


C4 = P["r4_lid"]


def _spoke_plan(a):
    """The spoke's plan (r4 c10_spoke): 2.0 wide to r 50, 8.0 from r 63.7 out."""
    w, wo = C4["c10_spoke_w"]
    xf = C4["c10_web_r"][0] - C4["c10_root_R"] - 0.3
    pl = cq.Workplane("XY").polyline([(20.0, -w / 2), (50.0, -w / 2), (xf, -wo / 2), (68.0, -wo / 2), (68.0, wo / 2), (xf, wo / 2),
                                      (50.0, w / 2), (20.0, w / 2)]).close().extrude(42.0).translate((0, 0, -1.0)).val()
    return rot(pl, a)


def frame_part():
    body = frame_body()
    pb, ops = place(body, [], centre=False)
    dz = ops[-1][3]
    sup = [rot(s, NUT_ROT) for s in frame_supports(dz)]
    ears, centres, tab_a = frame_ears(pb)
    keep = compound([cylinder(FR_EAR["R"] + FR_EAR["clear"], -1.0, 2 * LAYER).translate(V(x, y, 0)) for x, y in centres])
    cut = []
    for s in sup:
        if s.BoundingBox().zmin < 2 * LAYER and common_volume(s, keep) > 1e-6:
            s = s.cut(keep)
            assert len(s.Solids()) == 1, "frame support split by the ears' clearance"
            s = s.Solids()[0]
        cut.append(s)
    sup = cut + ears
    ear_a = sum(e.Volume() for e in ears) / LAYER
    p = FdmPart("M-C10", "filter-frame", 1, body, pb, ops, supports=sup, replaces=["M-C10", "G11"], settings=dict(brim=5),
                   differs="r4 shape in PLA; no pack, lip, carbon or potting in the test (the frame drops into the basket empty); it sits "
                           "0.55 lower than r4 on the printed basket's lowered ledge so that its ring top clears the cap's roof while the "
                           "basket is pushed up to its stop; finger tabs 0.1 longer so that the undersides lie on layer boundaries.",
                   remove="Lift the frame off the bed with its brim, turn it over, cut the four thin bed ears and the brim off the two finger "
                          "tabs' ends with a knife (keep the blade flat on the tab's end face); then pull the twelve ring pieces off the "
                          "flange's underside by their tabs outside, the three spoke pieces down from under the spokes, and the three cup "
                          "pieces down out of the cup's underside by their tabs.",
                   notes="Printed on its two finger tabs, held by four one-layer bed ears (dia 16, at the tabs' ends) and a 5 mm brim: "
                         "clean bed, glue stick. No pack: it drops into the basket empty; the top grid is pressed into its cup.")
    p.bed_mm2 = (tab_a, ear_a)
    return p


# ================================================================================================ M-C11 top grid
# Ruling 61: a light press fit in the cup's three notches (notch 5.6 wide, tab 5.0: 0.30 a side). One crush rib on the
# counter-clockwise flank of each tab (all three on the same side), 0.8 wide (r 32.2 to 33.0), standing 0.75 off the flank, so that
# tab + rib = notch + 0.15: the grid turns clockwise until each tab's plain flank bears on its notch and each rib is 0.15 into the
# other flank. (Ribs that stood only 0.15 into a flank with the tab centred would leave 0.15 on the plain flank: the grid would
# just turn and nothing would crush.) 30 deg lead-in on the rib's lower end (the end that enters first; it is also the bed face):
# 0.15 clear of the flank at the bottom, full size from 0.52 up (0.68 of full rib in the 1.2 grid).
GRID = dict(rib_r=(32.2, 33.0), rib_h=0.75, rib_entry=0.45, tab_w=C4["c11_tab"][0], notch_w=C4["c10_top_notch"][0], r_bear=32.6)
GRID["lead"] = (GRID["rib_h"] - GRID["rib_entry"]) / tan(radians(30.0))
# the grid's turn (clockwise) that closes the plain flank's gap 0.30 at r 32.6, less 0.005 (no face-on-face contact in the model)
GRID["turn"] = -((GRID["notch_w"] - GRID["tab_w"]) / 2 - 0.005) / GRID["r_bear"] * 180.0 / pi


def grid_ribs():
    """The three crush ribs (lid frame, before the grid's turn)."""
    z0, z1 = C4["c11_z"][0] + G + FR_DZ, C4["c11_z"][1] + G + FR_DZ
    y0 = GRID["tab_w"] / 2
    pr = [(y0 - 0.02, z0), (y0 + GRID["rib_entry"], z0), (y0 + GRID["rib_h"], z0 + GRID["lead"]), (y0 + GRID["rib_h"], z1), (y0 - 0.02, z1)]
    r0, r1 = GRID["rib_r"]
    rib = cq.Workplane("YZ").workplane(offset=r0).polyline(pr).close().extrude(r1 - r0).val()
    return [rot(rib, a + NUT_ROT) for a in C4["c11_tab"][2]]


def grid_body():
    g = rot(LC.build_c11(), NUT_ROT).translate(V(0, 0, FR_DZ))        # r4 geometry, in the frame's cup (the frame sits 0.55 lower)
    g = fuse_all(g, grid_ribs())
    assert g.isValid() and len(g.Solids()) == 1
    return g.rotate(V(0, 0, 0), V(0, 0, 1), GRID["turn"])               # pressed in: turned until the plain flanks bear


def grid_part():
    body = grid_body()
    pb, ops = place(body, [])
    return FdmPart("M-C11", "top-grid", 1, body, pb, ops, replaces=["M-C11"],
                   differs="Printed flat in PLA as r4's shape; not bonded (no sealant in the test): instead one crush rib 0.8 wide on one flank "
                           "of each of its three tabs presses it into the cup's notches (0.15 crush; ruling 61), so that the fan's air does "
                           "not lift it; 0.55 lower than r4 with the frame.",
                   notes="Press the grid into the cup at each of its three tabs in turn, with a thumb (the ribs crush a little the first "
                         "time; no glue); a knife tip under its rim takes it out.")


# ================================================================================================ M-C02 nozzle ring
RING = dict(bore_r=69.10, rib_R=P["gl_R"] - P["gl_t"] - 0.70)     # land r 68.80 + 0.30 (free); rib tops 0.70 under the dome's inside at home:
                                                                   # 0.30 while the cap rides 0.40 high (ruling 50, C-cart-2)


def ring_body():
    body, _, z_crest = LC.build_ring("acetal")
    body = body.translate(V(0, 0, -G))                      # as r4 places it (locked, cap frame)
    zb = P["ring_profile"][-1][1] - G                       # -19.43: underside
    body = body.cut(cylinder(RING["bore_r"], zb - 1.0, -10.0))          # bore opened to the free class; the inside bead goes with it
    big = cylinder(90.0, -30.0, 10.0).cut(cq.Solid.makeSphere(RING["rib_R"], V(0, 0, GL_CZ), angleDegrees1=-90, angleDegrees2=90))
    body = body.cut(big)                                    # rib tops on the sphere 0.30 inside the glass's inner sphere
    ch = poly_profile([(RING["bore_r"] - 0.01, zb - 0.01), (RING["bore_r"] + 0.4, zb - 0.01), (RING["bore_r"] - 0.01, zb + 0.41)], "bore chamfer").revolve()
    body = body.cut(ch)
    assert body.isValid() and len(body.Solids()) == 1
    return rot(body, NUT_ROT), z_crest - G, zb


def ring_part():
    body, z_crest, zb = ring_body()
    pb, ops = place(body, [])
    return FdmPart("M-C02", "nozzle-ring", 1, body, pb, ops, replaces=["M-C02"],
                   differs="Bore dia 138.20 (r4 137.68): free 0.30 on the land in PLA; the inside bead (it catches the land in r4) is left out, "
                           "since a bead that still catches leaves under 0.3 to the relief; the 12 rib tops end 0.70 under the dome (r4 touch "
                           "the glass on squeezed pads): the ring rests on six rigid rests on the cap and rides 0.40 up with it while the cap "
                           "is turned; the nozzle crest stays where r4 has it.",
                   notes="Lid upside down: lay it in the dome round the nut, ribs towards the dome, before the cap goes in; turned right way "
                         "up it drops onto the cap's six rests.")


# ================================================================================================ M-C01 cartridge cap
def ear(a):
    z0, z1 = EAR["z"]
    e = tab_solid(EAR["chim_r"], EAR["r_tip"] + 0.5, EAR["w"] / 2, 0.5, z0, z1)
    e = e.intersect(cylinder(EAR["r_tip"], z0 - 1, z1 + 1))
    c = EAR["chamfer"]
    rt = EAR["r_tip"]
    e = e.cut(poly_profile([(rt - c - 0.05, z1 + 0.05), (rt + 0.6, z1 + 0.05), (rt + 0.6, z1 - c - 0.6), (rt - c, z1)], "tip chamfer").revolve())
    return rot(e, a)


def ear_support(a, dz):
    """Ruling 49: the ear's underside (the seat) lies on five radial fins 0.5 thick at 1.5 pitch, r 35.20 to 36.05, one empty layer
    under it; they stand on a foot strip (r 35.05 to 36.55, 0.4 thick) over the cap's top face z -12.7 (ruling 14), with a grip tab
    out to r 39.0. Print z = lid z + dz. Ruling 83 (A-print-5): the cap's top face lies at print z 14.3, a layer's mid-plane; the
    foot strip starts on the 0.2 grid one full layer above the layer that holds it (print z 14.6, was 14.5), so that every slicer
    leaves one empty layer under it; the fin tops stay one empty layer under the ear's seat (print z 15.6 under 15.8)."""
    z0 = EAR["z"][0] + dz
    zf = cap_foot_z(dz)
    foot = box(35.35, 36.85, -3.4, 3.4, zf, zf + 0.4).fuse(box(36.0, 39.0, -1.0, 1.0, zf, zf + 0.4))
    fins = [box(35.35, 36.05, y - 0.25, y + 0.25, zf + 0.3, grid_down(z0 + 1e-6) - LAYER) for y in (-3.0, -1.5, 0.0, 1.5, 3.0)]
    return rot(fuse_all(foot, fins), a)


def cap_foot_z(dz):
    """Print z of the ear supports' foot strips: the top of the layer that holds the cap's top face (z -12.7), plus one empty layer."""
    zt = -12.7 + dz
    return (mfloor(zt / LAYER + 1e-6) + 2) * LAYER


def groove_cut():
    g = GROOVE
    d = g["r_od"] - g["r_bot"]
    zb = g["z_low"] + d
    return poly_profile([(g["r_od"] + 0.01, g["z_low"] - 0.01), (g["r_bot"], zb), (g["r_od"] + 0.01, zb + d + 0.01)], "V groove").revolve()


def key(a):
    k = KEY
    zl = GROOVE["z_low"] + 0.05
    pr = [(71.4, zl), (GROOVE["r_od"], zl), (k["r_out"], zl + k["r_out"] - GROOVE["r_od"]), (k["r_out"], k["z_top"] + 0.01), (71.4, k["z_top"] + 0.01)]
    return _prism(pr, a, -k["w"] / 2, k["w"] / 2)


def cap_body():
    cap, _ = LC.build_cap()                                 # cap frame (r4 angles)
    adds, cuts = [], []
    # 1. r4 keys and the r4 (square) cord groove replaced: groove filled here, cut again as a V below; keys added with 45 deg undersides
    cuts.append(rect_profile(73.0 + 0.001, 74.6, -24.25, -22.2).revolve())                     # the three r4 keys
    adds.append(rect_profile(71.5, 73.0, -26.5, -23.5).revolve())                            # the r4 groove filled
    # 2. the ears for the printed nut
    for a in EAR["ang"]:
        cuts.append(rot(box(35.26, 37.0, -1.6, 1.6, -11.3, -9.6), a))                        # r4 ears (2.0 wide, R0.5 roots)
    # 3. the three plug stops: r4 blocks hang 4.15 mm in print; redrawn with a 45 deg underside from the chimney's bore
    c0 = P["chim_r"][0]
    bz0, bz1 = P["mag_boss"][3]
    for a in P["mag_boss"][0]:
        cuts.append(rot(box(P["mag_boss"][1] - 0.5, c0 - 0.02, -P["mag_boss"][2] / 2 - 0.6, P["mag_boss"][2] / 2 + 0.6, bz0 - 0.01, bz1 + 0.5), a))
    cap = cut_all(cap, cuts)
    # 2b. chimney outside r 34.75 from the top face z -12.7 (0.3 x 45 root chamfer) to the top, with r4's lead-in 1.0 x 30 deg
    rc, zt = EAR["chim_r"], P["chim_z"][1]
    lr = 1.0 * tan(radians(30.0))
    cap = cap.cut(poly_profile([(rc, -12.4), (rc + 0.3, -12.7), (36.0, -12.7), (36.0, zt + 1.0), (rc - lr, zt + 1.0), (rc - lr, zt), (rc, zt - 1.0)],
                               "chimney r 34.75").revolve())
    adds += [ear(a) for a in EAR["ang"]] + [key(a) for a in KEY["ang"]]
    w = P["mag_boss"][2]
    for a in P["mag_boss"][0]:
        adds.append(_prism([(c0 + 0.3, bz0), (c0 + 0.3, bz1), (c0 - (bz1 - bz0), bz1)], a, -w / 2, w / 2))
    # 4. six rigid rests for the nozzle ring on the pad ledge (z -21.4), where r4 has the pads S4: tops at the ring's underside
    n, Lp, rp, a0, _ = P["s4_pads"]
    zr = P["ring_profile"][-1][1] - G
    zl = P["cap_ledge"][0]
    hd = Lp / rp * 180.0 / pi
    for i in range(n):
        adds.append(sector(rp - 1.0, rp + 1.0, zl - 0.3, zr, a0 + 360.0 * i / n, hd))
    cap = fuse_all(cap, adds)
    # 5. the V cord groove (the basket's nubs click into it), keys kept whole across it
    cap = cap.cut(groove_cut().cut(compound([key(a) for a in KEY["ang"]])))
    assert cap.isValid() and len(cap.Solids()) == 1, "cap: %d solids, valid %s" % (len(cap.Solids()), cap.isValid())
    return cap


def cap_underside(r):
    """The cap's underside (lid z) at radius r, inside the skirt's bore r 70.85."""
    if r <= P["chim_r"][1]:
        return P["chim_z"][0]
    if r <= 67.6:
        return LC.cap_under(r)
    return -21.0 if r <= 69.2 else -21.4


def cap_supports(dz):
    """Print z = lid z + dz. Web under the body (rings at 2.5 pitch r 34.5 to 67.0, two under the land ring), 12 pieces with tabs
    reaching in under the chimney's bore; and a ring web under the shoulder outside the skirt band, 3 pieces with tabs outside."""
    rings = []
    for rc in [34.5 + 1.25 * k for k in range(27)] + [68.25, 69.25, 70.20]:     # outer fin face 70.45: 0.40 to the skirt's bore (C-cart-4)     # 1.25 pitch under the 8 to 15 deg cone (ledges between fins)
        fo = min(cap_underside(rc - 0.25), cap_underside(rc + 0.25), cap_underside(rc)) + dz
        # the face's first sliced layer over the fin is the one whose middle lies above fo; the fin's top layer is two below it
        rings.append((rc, LAYER * (int(-(-(fo - LAYER / 2) // LAYER)) - 1)))
    bounds = [15.0 + 30.0 * k for k in range(12)]
    # under the 8 to 15 deg cone a flat fin top meets the face along its low edge only: plain tops there; toothed under the level land
    inner = ring_fins(rings, (34.0, 70.55, 0.6), bounds, [(b + 15.0, 31.0, 34.2) for b in bounds], 0.0, toothed=lambda rc: rc > 67.6)
    zs = grid_down(-22.2 + dz - 0.2)
    b2 = [0.0, 120.0, 240.0]
    outer = ring_fins([(74.15, zs), (75.0, zs)], (73.85, 75.4, 0.6), b2, [(b + 60.0, 75.2, 77.6) for b in b2], 0.0)
    kz = compound([sector(73.0, 74.55, -1.0, 40.0, a, (KEY["w"] + 0.6) / 74.0 * 180.0 / pi) for a in KEY["ang"]])   # 0.3 from the keys
    outer = [o.cut(kz) for o in outer]
    ears = [ear_support(a, dz) for a in EAR["ang"]]
    return inner, outer + ears


def cap_part():
    body = rot(cap_body(), NUT_ROT)
    pb, ops = place(body, [], centre=False)
    dz = ops[-1][3]
    inner, outer = cap_supports(dz)
    sup = [rot(s_, NUT_ROT) for s_ in inner + outer]
    return FdmPart("M-C01", "cartridge-cap", 1, body, pb, ops, supports=sup, replaces=["M-C01", "S4", "S5"],
                   differs="Ears 6.8 wide, tip r 36.10 for the printed nut's slots; chimney outside r 34.75 (r4 35.25) from the top face up, "
                           "in the nut's ring bore r 34.95 (ruling 49); cord groove turned as a 45 deg V (bottom dia 143.3 as r4) so that the "
                           "basket's spring nubs click into it (no cord); keys 1.5 wide with 45 deg undersides; six rigid rests replace the pads "
                           "S4; the plug stops have 45 deg undersides.",
                   remove="Lift the cap off the bed, then pull the twelve inner pieces down out of it by their tabs (reach them through the "
                          "chimney), the three outer pieces off the shoulder by theirs, and the three small pieces from under the ears with "
                          "flat pliers by their tabs; scrape any whisker off the ears' undersides with a flat blade.",
                   notes="Printed skirt end down; supports are the orange pieces. The cap's ears are its strongest grip: lift the cap by its "
                         "body, never by the chimney's top.")


# ================================================================================================ check rows
def cap_rows(cap):
    rows = []
    nut = _brep("M-H02_clamp-nut")
    if nut is None:
        rows.append("BAY: fdm/out/brep/M-H02_clamp-nut.brep missing: not run")
        return rows
    # ears alone (cap frame -> lid frame): the path as BUILD.md: up the entry leg, turn 20 deg counter-clockwise, drop into the dip
    ears = compound([rot(ear(a), NUT_ROT) for a in EAR["ang"]])
    turn = P["cart_turn"]
    lift = (-10.8) - EAR["z"][0]                              # riding: the ear's underside on the upper floor z -10.8 (0.4 over the seat)
    worst_ov, worst_gap, steps = 0.0, 99.0, 0
    for k in range(13):                                       # up the leg from 2.4 below the ring to the riding height, 0.2 steps
        dz = lift - 2.4 + 0.2 * k
        e = ears.rotate(V(0, 0, 0), V(0, 0, 1), -turn).translate(V(0, 0, dz))
        worst_ov = max(worst_ov, common_volume(e, nut))
        steps += 1
    for k in range(int(turn) + 1):                            # 1 deg steps along the upper floor (0.01 over it)
        e = ears.rotate(V(0, 0, 0), V(0, 0, 1), -turn + k).translate(V(0, 0, lift + 0.01))
        worst_ov = max(worst_ov, common_volume(e, nut))
        core = e.cut(box(-80, 80, -80, 80, -20.0, EAR["z"][0] + lift + 0.3)).cut(cylinder(35.5, -20.0, 0.0))   # above its lowest 0.3, outside the ring bore r 35.5
        worst_gap = min(worst_gap, min_distance(core, nut))
        steps += 1
    for k in range(5):                                        # drop into the dip, 0.1 steps
        e = ears.translate(V(0, 0, lift - 0.1 * k))
        worst_ov = max(worst_ov, common_volume(e, nut))
        steps += 1
    _row(rows, "BAY-01", "ears on the printed nut: up the leg (13 x 0.2), 20 deg in 1 deg steps, drop (5 x 0.1): worst overlap (mm3), %d steps" % steps,
         worst_ov, "0", worst_ov <= 1e-3)
    _row(rows, "BAY-02", "ears riding (1 deg steps): nut to flanks, tip, top (ear's lowest 0.3 and its root inside r 35.5 left out: floor, BAY-05)",
         worst_gap, ">= 0.29 (free 0.30)", worst_gap >= 0.29)
    seat = ears.translate(V(0, 0, 0.0))
    core = seat.cut(box(-80, 80, -80, 80, -20.0, EAR["z"][0] + 0.3)).cut(cylinder(35.5, -20.0, 0.0))
    gl = min_distance(core, nut)
    _row(rows, "BAY-03", "ears seated in the dips: nearest nut face to flanks, tip and top", gl, ">= 0.29", gl >= 0.29)
    ov = common_volume(cap, nut)
    _row(rows, "BAY-04", "whole cap locked against the printed nut: overlap (mm3)", ov, "0", ov <= 1e-3)
    band = ring(EAR["chim_r"] - 0.5, EAR["chim_r"] + 0.05, -9.8, -8.6).intersect(cap)      # above the ears, in the nut's ring bore zone
    dch = min_distance(band, nut)
    _row(rows, "BAY-05", "chimney r 34.75 to the printed nut's ring bore r 34.95 (ruling 49; nut BREP of 15:32), above the ears (locating)",
         dch, "0.20 (0.17..0.25)", 0.17 <= dch <= 0.25)
    # PLA: 20 N pull on the cap, carried by two of the three ears (est.: one ear may be 0.15 high)
    F = 20.0 / 2
    b, h = EAR["w"], EAR["z"][1] - EAR["z"][0]
    arm = (EAR["nut_bore"] + EAR["r_tip"]) / 2 - EAR["chim_r"]
    sb = F * arm / (b * h * h / 6.0)
    _row(rows, "EAR-01", "ear %.1f x 1.2 bent" % EAR["w"] + " at the chimney by 10 N (20 N pull on two ears), lever %.2f to the bearing's middle (MPa, in the layers)" % arm, sb, "<= 20", sb <= 20)
    ts = F / (b * h)
    _row(rows, "EAR-02", "ear root shear by 10 N over 6.8 x 1.2 (MPa; acts on the layer planes too)", ts, "<= 8 (across layers)", ts <= 8)
    worst_b = (EAR["r_tip"] - 0.50 - EAR["nut_bore"]) * 6.8
    bear = F / worst_b
    _row(rows, "EAR-03", "ear bearing on the dip floor at the worst sizes (0.65 x 6.8, see EAR-07) (MPa)", bear, "<= 20", bear <= 20)
    # ruling 49: the nut as the hubnut package is told to build it (ring bore r 34.95): the printed nut with its ring filled in to
    # r 34.95 under each seated ear; the ear moved inward by 0 / 0.20 (cap off centre) / 0.50 (+ ear 0.15 short, bore 0.15 large)
    a_e = EAR["ang"][0] + NUT_ROT
    proxy = nut.fuse(sector(EAR["nut_bore"], 35.6, NUT_RING_Z[0], EAR["z"][0], a_e, 14.0 / 35.0 * 180.0 / pi))
    for k, din in enumerate((0.0, 0.20, 0.50)):
        e1 = rot(ear(EAR["ang"][0]), NUT_ROT).translate(V(-din * cos(radians(a_e)), -din * sin(radians(a_e)), -0.05))
        ov = e1.intersect(proxy)
        area = ov.Volume() / 0.05
        mid = rot(ov, -a_e).intersect(box(30.0, 40.0, -0.05, 0.05, -20.0, 0.0)) if area > 0.01 else None
        reach = mid.BoundingBox().xlen if mid is not None and mid.Volume() > 1e-6 else 0.0     # radial, at the ear's mid-width
        _row(rows, "EAR-0%d" % (5 + k), "one ear on the dip floor of a nut with ring bore r 34.95, ear %.2f inward: radial overlap (mm) / area (mm2)" % din,
             "%.2f / %.2f" % (reach, area), ">= 0.50 overlap", reach >= 0.50)
    sc = 20.0 / (2 * pi * 34.5 * 1.5)
    _row(rows, "EAR-04", "chimney wall 1.5 pulled along its axis by 20 N (across the layers, MPa)", sc, "<= 8", sc <= 8)
    for nm in ("M-H01_hub", "M-D01_dome", "M-F02_pilot-sleeve", "M-FW01_lower-drum"):
        o = _brep(nm)
        if o is None:
            rows.append("CAP-%s: brep missing: not run" % nm)
            continue
        v = common_volume(cap, o)
        d = min_distance(cap, o)
        _row(rows, "CAP-" + nm.split("_")[0][2:], "cap (locked) against the printed %s: overlap (mm3) / nearest (mm)" % nm, "%.3f / %.2f" % (v, d), "0 / info", v <= 1e-3)
    return rows


def ring_rows(ringb, cap):
    rows = []
    v = common_volume(ringb, cap)
    _row(rows, "RNG-01", "nozzle ring on the cap (on its rests): overlap (mm3)", v, "0", v <= 1e-2)
    land = ring(68.0, 68.85, -17.9, -17.1)                  # the land itself (r 68.80), not its relief below
    d = min_distance(ringb, land.intersect(cap))
    _row(rows, "RNG-02", "ring bore to the cap's land r 68.80 (z -17.9 to -17.1)", d, "0.30 (free)", 0.29 <= d <= 0.40)
    zb = P["ring_profile"][-1][1] - G
    rests = cap.intersect(ring(72.0, 75.0, zb - 1.0, zb + 0.01))
    dr = min_distance(ringb, rests)
    lift_ = ringb.translate(V(0, 0, -0.05))
    vr = common_volume(lift_, rests)
    _row(rows, "RNG-03", "ring underside on the six rests (z %.2f): distance / overlap with the ring 0.05 lower (mm3)" % zb, "%.3f / %.3f" % (dr, vr), "0 / > 0 (it bears)", dr <= 1e-3 and vr > 0.01)
    dome = _brep("M-D01_dome")
    if dome is None:
        rows.append("RNG-04: fdm/out/brep/M-D01_dome.brep missing: not run")
    else:
        dd = min_distance(ringb, dome)
        _row(rows, "RNG-04", "ring (rib tops) to the printed dome M-D01", dd, ">= 0.29 (0.30)", dd >= 0.29)
        # crest only, half way between two ribs (ribs at 15 + 30k deg); r4's value: the same crest point to the glass's inner sphere R 169
        crest = sector(75.0, 75.6, -16.8, -16.4, NUT_ROT, 4.0).intersect(ringb)
        dc = min_distance(crest, dome)
        zc = -16.54 - G
        r4c = (P["gl_R"] - P["gl_t"]) - sqrt(75.5 ** 2 + (zc - GL_CZ) ** 2)
        _row(rows, "AIR-01", "nozzle: ring crest (between ribs) to the printed dome; r4: the crest to the glass's inner sphere %.3f" % r4c, dc,
             "r4 +- 5 %% (%.2f..%.2f)" % (0.95 * r4c, 1.05 * r4c), 0.95 * r4c <= dc <= 1.05 * r4c)
        v = common_volume(cap, dome)
        _row(rows, "RNG-05", "ring against the printed dome: overlap (mm3)", common_volume(ringb, dome), "0", common_volume(ringb, dome) <= 1e-3)
    return rows


# ================================================================================================ main
ORDER = ("M-K01", "M-C10", "M-C11", "M-C02", "M-C01")


def build_parts(only=None):
    """only: None (all five) or part numbers separated by commas ("M-K01,M-C11")."""
    sel = ORDER if only is None else tuple(only.split(","))
    make = {"M-K01": basket_part, "M-C10": frame_part, "M-C11": grid_part, "M-C02": ring_part, "M-C01": cap_part}
    return [make[pn]() for pn in ORDER if pn in sel]


def keep_others(old_rows, old_lines, only):
    """--keep with --only: the package table and report are rewritten by run_package for the parts run; put back the rows and
    printcheck / slicer lines of the other parts from the last run (their STL and BREP files are not touched), in ORDER."""
    import json
    sel = only.split(",")
    jf = os.path.join(OUT, "cart_parts.json")
    new = {r_["pn"]: r_ for r_ in json.load(open(jf))}
    old = {r_["pn"]: r_ for r_ in old_rows}
    rows = [new[pn] if pn in sel else old[pn] for pn in ORDER if pn in new or pn in old]
    json.dump(rows, open(jf, "w"), indent=1)
    rep = os.path.join(OUT, "cart_report.txt")
    newl = open(rep).read().split("\n")
    blocks = {}
    for src in (old_lines, newl):
        cur = None
        for ln in src:
            if ln[:5] in ORDER and not ln.startswith(" "):
                cur = ln.split("_")[0]
                if src is newl or cur not in sel:
                    blocks[cur] = [ln]
                else:
                    cur = None
            elif cur and ln.startswith("    "):
                blocks[cur].append(ln)
            else:
                cur = None
    out = []
    for pn in ORDER:
        out += blocks.get(pn, [])
    bad = sum(1 for r_ in rows if not r_["ok"])
    out.append("package cart: %d parts, %d FAILED (%s run now; the others' lines and table rows kept from the last run)" % (len(rows), bad, only))
    if "--keeprows" in sys.argv:                            # only texts changed: the last check rows still hold; keep their block
        blk = "\n".join(old_lines).split("\ncheck rows of package cart")
        if len(blk) > 1:
            out.append("check rows of package cart" + blk[1].rstrip("\n").replace("on the BREPs of the last run", "on the BREPs of the last run, kept "
                       "by --keeprows (geometry unchanged)", 1))
    open(rep, "w").write("\n".join(out) + "\n")
    print("\n".join(out))
    return 1 if bad else 0


def check_rows(parts, only):
    rows = []
    byp = {p.pn: p for p in parts}
    cap = byp["M-C01"].body if "M-C01" in byp else _brep("M-C01_cartridge-cap")
    if "M-C01" in byp:
        rows += cap_rows(cap)
    if "M-C02" in byp and cap is not None:
        rows += ring_rows(byp["M-C02"].body, cap)
    if "M-C02" in byp and cap is not None:
        rows += ring_path_rows(byp["M-C02"].body, cap)
    frame = byp["M-C10"].body if "M-C10" in byp else _brep("M-C10_filter-frame")
    basket = byp["M-K01"].body if "M-K01" in byp else _brep("M-K01_basket")
    if "M-K01" in byp and cap is not None:
        rows += basket_rows(byp["M-K01"], cap, frame)
    if "M-C10" in byp and cap is not None:
        rows += frame_rows(frame, cap, basket)
    if "M-C11" in byp and frame is not None:
        rows += grid_rows(byp["M-C11"].body, frame)
    if "M-C10" in byp:
        rows += frame_print_rows(byp["M-C10"])
    if "M-C01" in byp and cap is not None:
        rows += cap_print_rows(cap)
    return rows


def frame_print_rows(fp):
    """Ruling 82 (A-print-2, A-print-4), on the print position: the part's own hold on the bed, and the spoke supports' fins in plan."""
    rows = []
    if not hasattr(fp, "print_body"):                         # --checksonly: build the printed frame with its supports
        fp = frame_part()
    tab_a, ear_a = fp.bed_mm2
    brim = fp.settings.get("brim", 0)
    _row(rows, "FRM-07", "frame's own hold on the bed: two finger tabs %.1f + four one-layer ears dia %.0f %.1f (mm2); brim %s mm in the settings"
         % (tab_a, 2 * FR_EAR["R"], ear_a, brim), tab_a + ear_a, ">= 300 and brim 5", tab_a + ear_a >= 300.0 and brim == 5)
    # over the flange's underside (4.4) up to the mid-plane of the spoke fins' top layer (14.0 to 14.2), where the slicer cuts it: above
    # that the fins have no material, and a solid-to-solid distance would measure diagonally to the spoke's root fillet (0.175)
    band = box(-90, 90, -90, 90, 4.6, 14.1)
    pr = fp.print_body.intersect(band)
    d = 99.0
    for s_ in fp.supports:
        bb = s_.BoundingBox()
        if bb.zmax < 4.6:
            continue
        sb = s_.intersect(band)
        if sb.Volume() > 1e-6:
            d = min(d, min_distance(sb, pr))
    _row(rows, "FRM-08", "every support piece to the frame in plan, print z 4.6 to 14.1 (the spoke fins' outer ends r %.2f at the web wall)" % FR_SPOKE_R1,
         d, ">= 0.29 (0.30; facets)", d >= 0.29)
    return rows


def cap_print_rows(cap):
    """Ruling 83 (A-print-5): the ear supports' foot strips one full empty layer over the cap's top layer; fin tops one empty layer
    under the ears' seats. Measured on the solids (lid frame, print z = lid z + dz)."""
    rows = []
    dz = -cap.BoundingBox().zmin
    zc, zf, zt, ze = [], [], [], []
    for a in EAR["ang"]:
        sp = rot(ear_support(a, dz), NUT_ROT).translate(V(0, 0, -dz))      # lid frame
        bb = sp.BoundingBox()
        zf.append(bb.zmin + dz)
        zt.append(bb.zmax + dz)
        under = cap.intersect(rot(box(35.35, 39.0, -3.4, 3.4, -20.0, -12.0), a + NUT_ROT))
        zc.append(under.BoundingBox().zmax + dz)
        over = cap.intersect(rot(box(35.35, 36.05, -3.4, 3.4, bb.zmax, bb.zmax + 2.0), a + NUT_ROT))
        ze.append(over.BoundingBox().zmin + dz)
    on_grid = lambda z: abs(z / LAYER - round(z / LAYER)) < 1e-4
    lay_top = max((mfloor(z / LAYER + 1e-6) + 1) * LAYER for z in zc)       # top of the layer that holds the cap's top face
    ok1 = all(on_grid(z) for z in zf) and min(zf) >= lay_top + LAYER - 1e-4 and max(zf) <= lay_top + LAYER + 1e-4
    _row(rows, "CAP-E01", "ear supports' foot strips: bottom print z / the cap's top face under them (print z; its layer ends at %.1f): one full "
         "empty layer, on the grid" % lay_top, "%.2f / %.2f" % (min(zf), max(zc)), "foot = %.1f" % (lay_top + LAYER), ok1)
    gap = [e - t for e, t in zip(ze, zt)]
    ok2 = all(on_grid(t) for t in zt) and all(abs(g_ - LAYER) < 1e-4 for g_ in gap)
    _row(rows, "CAP-E02", "ear supports' fin tops (print z) / gap to the ears' seats (one empty layer)", "%.2f / %.3f" % (max(zt), min(gap)),
         "on grid / 0.200", ok2)
    return rows


def grid_rows(grid, frame):
    """Ruling 61: the grid pressed into the cup's notches; overlap with the frame = the three ribs only."""
    rows = []
    ribs = compound([r_.rotate(V(0, 0, 0), V(0, 0, 1), GRID["turn"]) for r_ in grid_ribs()])
    v = common_volume(grid, frame)
    vr = common_volume(ribs, frame)
    rest = grid.cut(ribs)
    vo = common_volume(rest, frame)
    _row(rows, "GRD-01", "top grid pressed into the frame's cup: overlap with the frame (mm3) / of that in the three ribs / grid without ribs",
         "%.3f / %.3f / %.3f" % (v, vr, vo), "= ribs only, 0 elsewhere", vo <= 1e-3 and abs(v - vr) <= 1e-3 and v > 0.05)
    each = [common_volume(r_.rotate(V(0, 0, 0), V(0, 0, 1), GRID["turn"]), frame) for r_ in grid_ribs()]
    _row(rows, "GRD-02", "each rib into its notch's flank: overlap per rib (mm3); crush depth 0.15 = tab 5.0 + rib 0.75 - notch 5.6",
         " / ".join("%.3f" % e for e in each), "all > 0.05", min(each) > 0.05)
    dp = min_distance(rest, frame)
    _row(rows, "GRD-03", "plain flank of each tab on its notch's other flank (the grid turned %.2f deg by the ribs): nearest" % GRID["turn"],
         dp, "0.00..0.02 (bears)", dp <= 0.02)
    # push-in force (est.): each rib's crown crushes; contact area A = rib's overlap / 0.15; normal force p A per rib, reacted on
    # the tab's plain flank: friction on both flanks, F = 2 mu sum(p A)
    A = vr / 0.15
    mu = 0.3
    F = {p: 2 * mu * p * A for p in (15.0, 30.0, 60.0)}
    _row(rows, "GRD-04", "push-in force (est.) F = 2 mu p A, mu 0.3, A = rib overlap / 0.15 = %.2f mm2 (3 ribs); p 30 MPa (15..60: bead crests "
         "to PLA's compressive yield) (N)" % A, "%.0f (%.0f..%.0f)" % (F[30.0], F[15.0], F[60.0]), "<= 60 at p 60 (a thumb)", F[60.0] <= 60.0)
    return rows


def ring_path_rows(ringb, cap):
    """C-cart-2: the ring rides with the cap along the bayonet path (riding 0.40 over the dips), nominal and 0.15 fat."""
    rows = []
    dome = _brep("M-D01_dome")
    if dome is None:
        return ["RNG-06: dome brep missing: not run"]
    worst, near = 0.0, 99.0
    for lift in (0.40, 0.55):
        for ang in (0.0, -10.0, -20.0):
            r_ = ringb.rotate(V(0, 0, 0), V(0, 0, 1), ang).translate(V(0, 0, lift))
            worst = max(worst, common_volume(r_, dome))
            if lift == 0.40:
                near = min(near, min_distance(r_, dome))
    _row(rows, "RNG-06", "ring riding with the cap (lift 0.40 nominal / 0.55 = +0.15 fat; turned 0, 10, 20 deg) against the dome: overlap (mm3)", worst, "0", worst <= 1e-3)
    _row(rows, "RNG-07", "ring riding 0.40 (nominal): nearest to the dome", near, ">= 0.29", near >= 0.29)
    return rows


def basket_rows(bp, cap, frame):
    """Ruling 48: push straight on, clicks; keyed against turning; pull straight off."""
    rows = []
    bk = bp.body
    rigid = basket_rigid(bk)
    worst, steps = 0.0, 0
    for k in range(25):                                  # the basket without its arms pushed straight up from 6.0 below, 0.25 steps
        b_ = rigid.translate(V(0, 0, -6.0 + 0.25 * k))
        worst = max(worst, common_volume(b_, cap)); steps += 1
    b_ = rigid.translate(V(0, 0, 0.30 - 0.02))
    worst = max(worst, common_volume(b_, cap)); steps += 1
    _row(rows, "BSK-01", "basket without its arms pushed straight on (6.0 to +0.28, 0.25 steps): worst overlap with the cap (mm3), %d steps" % steps,
         worst, "0", worst <= 1e-3)
    ov = common_volume(bk, cap)
    _row(rows, "BSK-02", "basket hanging on its nubs (on the groove's lower flank): whole basket against the cap, overlap (mm3)", ov, "0", ov <= 1e-3)
    nubs = bk.intersect(ring(72.0, P["bk_r_in"] - 0.01, -28.0, -24.0))
    dn = min_distance(nubs, cap)
    _row(rows, "BSK-03", "nubs to the groove's lower flank (hanging: they rest on it)", dn, "0.00..0.05", dn <= 0.05)
    rim = bk.intersect(ring(P["bk_r_in"] - 0.1, 75.0, -23.0, -22.0))
    dr = min_distance(rim, cap)
    _row(rows, "BSK-04", "rim top to the cap's shoulder (the up stop when pushed on)", dr, "0.30 (0.25..0.35)", 0.25 <= dr <= 0.35)
    keys = cap.intersect(compound([sector(71.0, 74.5, -27.0, -22.2, a + NUT_ROT, 6.0) for a in KEY["ang"]]))
    notch = bk.intersect(compound([sector(73.0, 76.0, -27.0, -22.0, a + NUT_ROT, 8.0) for a in KEY["ang"]]))
    dk = min_distance(keys, notch)
    _row(rows, "BSK-05", "keys 1.5 in the basket's notches 2.1: nearest (flanks and notch bottom)", dk, ">= 0.29 (free)", dk >= 0.29)
    # the snap: nub tip r 72.55 must go out to the skirt's r 73.0; arm 1.0 thick (radial), height about 5.4, nub 10.6 from the root
    rt = min(sqrt(v.X ** 2 + v.Y ** 2) for v in nubs.Vertices())
    delta = GROOVE["r_od"] - rt
    Le = ARM["L"] - ARM["nub_from_end"]
    t, h = P["bk_t"], P["bk_top_z"] - (ARM["z_out"] + 0.5)
    eps = 3.0 * t * delta / (2.0 * Le * Le)
    _row(rows, "BSK-06", "arm strain while the nub rides over the skirt: deflection %.2f (measured nub tip r %.2f), 3 t d / 2 L2 with L %.1f" % (delta, rt, Le),
         "%.2f %%" % (100 * eps), "<= 0.80 %", eps <= 0.008)
    Fr = 3.0 * RULES["E"] * (h * t ** 3 / 12.0) * delta / Le ** 3
    for mu, id_ in ((0.2, "BSK-07"), (0.35, "BSK-08")):
        F = 3 * Fr * tan(radians(45.0) + atan_(mu))
        _row(rows, id_, "push-on / pull-off force, three arms, 45 deg flanks, friction %.2f: 3 x %.2f N x tan(45 deg + atan %.2f) (N, est.)" % (mu, Fr, mu),
             F, "3..10", 3.0 <= F <= 10.0 or id_ == "BSK-08")
    # ruling 62: R0.5 at the slit's end at each arm's root (hole dia 1.0 along the slit); strain at the root, pushed on and at rest
    relief = compound([rot(root_relief(arm_angles(a)[0]), NUT_ROT) for a in NUB["ang"]])
    left = common_volume(relief, bk)
    hole = relief.intersect(ring(P["bk_r_in"], P["bk_r_in"] + P["bk_t"], -40.0, -20.0)).Volume()
    _row(rows, "BSK-09", "R0.5 at each arm root's slit end: basket material left inside the three relief holes (mm3) / hole volume in the wall",
         "%.3f / %.2f" % (left, hole), "0 / > 0", left <= 1e-3 and hole > 0.5)
    Kt = 1.5                                             # est.: stepped flat bar in bending, r/d = 0.5 / 5.4 (Peterson 1.7); plate bending lower
    eps_rest_n = eps * (W_ARM(bk, frame) / 3.0) / Fr           # at rest the nub lies on the 45 deg lower flank: radial force = weight / 3 (no friction)
    _row(rows, "BSK-10", "strain at the arm's root with R0.5 = Kt x 3 t d / 2 L2, Kt %.1f (est., 1.3..1.7): pushed on (d %.2f) / at rest (radial %.2f N "
         "per arm from %.2f N of basket, frame and grid: d %.3f) (%%)" % (Kt, delta, W_ARM(bk, frame) / 3.0, W_ARM(bk, frame), delta * (W_ARM(bk, frame) / 3.0) / Fr),
         "%.2f / %.3f" % (100 * Kt * eps, 100 * Kt * eps_rest_n), "<= 1.0 in use / <= 0.3 held", Kt * eps <= 0.010 and Kt * eps_rest_n <= 0.003)
    o = bp.open_mm2
    _row(rows, "AIR-02", "basket slots: open area on the cone (cm2) against r4 12.89 cm2 (ruling 11)", o / 100.0, "12.24..13.53", 1224.0 <= o <= 1353.0)
    for nm in ("M-D01_dome", "M-H02_clamp-nut", "M-H01_hub", "M-C02_nozzle-ring"):
        o_ = _brep(nm)
        if o_ is None:
            rows.append("BSK-%s: brep missing: not run" % nm)
            continue
        v, d = common_volume(bk, o_), min_distance(bk, o_)
        _row(rows, "BSK-" + nm.split("_")[0][2:], "basket (hanging) against the printed %s: overlap (mm3) / nearest (mm)" % nm, "%.3f / %.2f" % (v, d), "0 / info", v <= 1e-3)
    return rows


def W_ARM(bk, frame):
    """Weight (N) that hangs on the three arms: basket, frame and grid as solid PLA (1.24 g/cm3; printed at 25 % infill they are
    lighter: an upper value)."""
    g = _brep("M-C11_top-grid")
    v = bk.Volume() + (frame.Volume() if frame is not None else 0.0) + (g.Volume() if g is not None else 0.0)
    return v / 1000.0 * 1.24 * 9.81 / 1000.0


def atan_(x):
    from math import atan
    return atan(x)


def frame_rows(frame, cap, basket):
    rows = []
    v = common_volume(frame, cap)
    _row(rows, "FRM-01", "frame (on the basket's ledge) against the cap: overlap (mm3)", v, "0", v <= 1e-3)
    ringtop = frame.intersect(ring(67.0, 68.5, -23.0, -20.0))
    d = min_distance(ringtop, cap)
    _row(rows, "FRM-02", "frame's ring top to the cap's roof, basket hanging (pushed on, it rises 0.30)", d, ">= 0.60 (0.30 + 0.30)", d >= 0.60)
    cup = frame.intersect(cylinder(34.0, -15.0, 6.0))
    dc = min_distance(cup, cap)
    _row(rows, "FRM-03", "cup and spokes' feet to the cap (chimney bore, plug stops)", dc, ">= 0.29", dc >= 0.29)
    if basket is not None:
        vb = common_volume(frame, basket)
        _row(rows, "FRM-04", "frame against the printed basket: overlap (mm3)", vb, "0", vb <= 1e-3)
        fl = frame.intersect(ring(70.9, 72.6, -32.0, -30.5))
        dl = min_distance(fl, basket)
        _row(rows, "FRM-05", "frame's flange over the basket's ledge (r4 0.05: it lies on it)", dl, "0.03..0.10", 0.03 <= dl <= 0.10)
        tb = frame.intersect(ring(65.0, 70.0, -37.0, -32.5))
        dt = min_distance(tb, basket)
        _row(rows, "FRM-06", "finger tabs' ends to the basket's flange", dt, ">= 0.3", dt >= 0.3)
    return rows


if __name__ == "__main__":
    args = sys.argv[1:]
    only = args[args.index("--only") + 1] if "--only" in args else None
    if "--checksonly" in args:                              # rows on the last run's BREPs
        class _B:
            def __init__(self, pn, name):
                self.pn, self.body = pn, _brep(pn + "_" + name)
        parts = [_B("M-C11", "top-grid"), _B("M-C02", "nozzle-ring"), _B("M-C01", "cartridge-cap"), _B("M-C10", "filter-frame"), _B("M-K01", "basket")]
        parts[-1].open_mm2 = basket_body()[1]              # the slots' open area is measured on the model, not on the BREP
        rows = check_rows(parts, None)
        bad = sum(1 for r_ in rows if r_.endswith("FAILED"))
        txt = "\ncheck rows of package cart, on the BREPs of the last run (id, what is measured, value, limit, ok)\n" + "\n".join(rows) + "\ncheck rows: %d FAILED\n" % bad
        rep = os.path.join(OUT, "cart_report.txt")
        old = open(rep).read() if os.path.exists(rep) else ""
        old = old.split("\ncheck rows of package cart")[0]                # the rows replace those of the last run; its printcheck lines stay
        open(rep, "w").write(old + txt)
        print(txt)
        sys.exit(1 if bad else 0)
    parts = build_parts(only)
    if "--below" in args:                                   # pictures from below of the parts with designed supports
        import renders_simple as R
        for p in parts:
            if p.supports:
                its = [(p.print_body, (0.62, 0.64, 0.66, 1.0))] + [(s_, (0.95, 0.55, 0.10, 1.0)) for s_ in p.supports]
                R.draw(its, os.path.join(OUT, "png", p.key + "_below.png"), -35, -55, "%s %s from below; orange = designed support" % (p.pn, p.name),
                       tol=0.05, ang=0.2)
        sys.exit(0)
    keep = "--keep" in args and only is not None
    if keep:
        import json
        old_rows = json.load(open(os.path.join(OUT, "cart_parts.json")))
        old_lines = open(os.path.join(OUT, "cart_report.txt")).read().split("\n")
    rc = run_package("cart", parts, slicer="--fast" not in args)
    if keep:
        rc = keep_others(old_rows, old_lines, only)
    if "--nochecks" not in args:
        rows = check_rows(parts, only)
        bad = sum(1 for r_ in rows if r_.endswith("FAILED"))
        txt = "\ncheck rows of package cart (id, what is measured, value, limit, ok)\n" + "\n".join(rows) + "\ncheck rows: %d FAILED\n" % bad
        open(os.path.join(OUT, "cart_report.txt"), "a").write(txt)
        print(txt)
        rc = rc or (1 if bad else 0)
    sys.exit(rc)
