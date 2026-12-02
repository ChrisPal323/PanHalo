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
from math import cos, floor as mfloor, pi, radians, sin, sqrt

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
EAR = dict(ang=P["ears"][0], w=6.8, r_tip=36.20, z=(-11.2, -10.0), chamfer=0.3, chim_r=35.30, chim_z=(-12.7, -8.0), bevel=0.15)
CHIM_HUB = dict(r=35.15, z0=-8.0)       # chimney r 35.15 (r4 35.25) from z -8.0 up past the printed hub's well (C-cart-6); top set in cap_body
# ---- the basket's twist hold (replaces cord S5, bead and keys): three lugs on the basket, three L-slots in the cap's skirt band
SK_R = 73.35                              # skirt band outside (r4 73.0 with the cord groove): 0.30 to the basket's bore 73.65 (free)
LUG = dict(ang=(30.0, 150.0, 270.0), w=4.0, r_tip=72.40, flat_r=73.05, seat=-25.4, top=-24.2, lift=0.4, gap=0.3, turn=8.0, back=72.0)   # turn 8 deg clockwise from above to lock (C-cart-7)
BK_RIM_Z = -23.2                          # basket rim top (r4 -22.5): 1.0 under the cap's shoulder, room for the 0.4 lift + 0.3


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
# with 0.9 webs of constant width (keystone slots) for r4's open area (ruling 11). Bead and key notches gone (the cap's skirt band
# carries the lugs' L-slots); three lugs on the bore; rim top -23.2.
BK = dict(cone=((43.0, -43.0), (50.0, -36.0)), ledge_z=-31.6, rim_z=-23.2, n_slots=106, web=0.9, clear_dish=1.0, clear_bend=0.9)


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


def basket_lug(a, w=None):
    L = LUG
    hw = (w or L["w"]) / 2
    return _prism(lug_profile(), a, -hw, hw)


def basket_body():
    env, _, D = _basket_r4(BK["cone"])
    ri, t = P["bk_r_in"], P["bk_t"]
    # rim top -23.2; the r4 bead (it would stand 0.10 into the cap's skirt band) and the key notches go
    env = env.cut(cylinder(90.0, BK["rim_z"], 0.0))
    env = env.cut(ring(ri - 1.0, ri, -24.6, -23.0))
    env = env.fuse(ring(ri, ri + t, -24.8, BK["rim_z"]))
    env = fuse_all(env, [basket_lug(a) for a in LUG["ang"]])
    v0 = env.Volume()
    body = env.cut(compound(basket_slots(D)))
    open_mm2 = (v0 - body.Volume()) / t
    assert body.isValid() and len(body.Solids()) == 1, "basket: %d solids" % len(body.Solids())
    return body, open_mm2, D


def basket_supports(body_p, dz):
    """Ring web under the flange (print z = lid z + dz): fins 0.5 at 1.25 pitch r 51.0 to 74.25, toothed tops one empty layer under
    the flange's underside, on a 0.6 plate, 12 pieces of 30 deg, each with a tab outside the wall."""
    rings = []
    for rc in [51.0 + 1.25 * k for k in range(18)] + [73.4, 74.35]:
        fo = min(LBF(rc - 0.25), LBF(rc + 0.25)) + dz
        rings.append((rc, LAYER * (int(-(-(fo - LAYER / 2) // LAYER)) - 1)))
    bounds = [15.0 + 30.0 * k for k in range(12)]
    return ring_fins(rings, (50.4, 74.5, 0.6), bounds, [(b + 15.0, 74.3, 78.0) for b in bounds], 0.0)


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
                        "0.8 webs), open %.2f cm2 (r4 12.89); the cord, bead and key notches are replaced by three lugs that hang in the "
                        "cap's L-slots (8 deg turn clockwise seen from above, drop 0.4); rim top -23.2 (r4 -22.5) for the lift; ledge "
                        "solid, top -31.6 (r4 -31.05 lip), so that the frame rides 0.55 lower and clears the cap's roof while the basket is lifted."
                        % (BK["n_slots"], open_mm2 / 100.0),
                remove="Lift the basket off the bed, then pull the twelve orange pieces out from under the flange by their tabs outside the wall.",
                notes="Printed dish down. Scrape any loose strand off the three lugs' undersides before the first fit.")
    p.open_mm2 = open_mm2
    return p


# ================================================================================================ M-C10 filter frame
# r4 shape, printed right way up on its two finger tabs (z -35.3 on the bed). It sits 0.55 lower than r4 (the basket's ledge top
# -31.6): with the basket lifted 0.4 to unlock, the ring's top keeps 0.55 to the cap's roof (r4's 0.40 would close to 0.0).
FR_DZ = -0.55


def frame_body():
    return rot(LC.build_c10(), NUT_ROT).translate(V(0, 0, FR_DZ))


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
    keep_in = [sector(60.0, 67.5, -1.0, 40.0, a - 3.9 / 64.5 * 180 / pi, 7.8 / 64.5 * 180 / pi) for a in (0.0, 120.0, 240.0)]
    cut_in = ring(60.0, 67.45, -1.0, 40.0).cut(compound(keep_in))
    cut_tab = compound([sector(60.0, 70.2, -1.0, 40.0, a - 10.5, 21.0) for a in (90.0, 270.0)])
    for s in A:
        s = s.cut(cut_in).cut(cut_tab)
        pieces += list(s.Solids())
    # B. spokes: underside -20.25 from r 33.25 to 45, -21.0 from 45 to the web r 64.5; 2.0 wide to r 50, 8.0 at r 63.7
    for a in (0.0, 120.0, 240.0):
        fins = [box(33.0, 65.0, -4.2, 4.2, 0.0, 0.6).intersect(_spoke_plan(0.0))]
        for (r0, r1, zf) in ((33.6, 44.6, -20.25), (45.4, 64.2, -21.0)):
            top = _top_under(zf + FR_DZ + dz)
            for y in (-3.0, -1.75, -0.5, 0.5, 1.75, 3.0):
                rs = max(r0, 50.0 + (abs(y) + 0.3 - 1.0) * 13.7 / 3.0) if abs(y) > 0.75 else r0
                if rs > r1 - 2.0:
                    continue
                fins.append(radial_fin(0.0, y, rs, r1, 0.3, top))
            x = r0 + 2.0
            while x < r1 - 1.0:
                hw = 1.0 if x < 50.0 else 1.0 + 3.0 * (x - 50.0) / 13.7
                fins.append(box(x - 0.25, x + 0.25, -min(hw, 4.0) + 0.5, min(hw, 4.0) - 0.5, 0.3, top - 1.0))
                x += 5.0
        sp = fuse_all(fins[0], fins[1:])
        pieces.append(rot(sp, a))
    # C. cup floor (z -13.75) and cup wall (r 32.25 to 33.25), except over the spoke feet (r 29.5 to 33.25 at 0 / 120 / 240, 2.0 wide)
    top_c = _top_under(-13.75 + FR_DZ + dz)
    rings = [(1.0, top_c), (2.25, top_c), (3.5, top_c), (10.6, top_c), (21.6, top_c), (32.75, top_c)]
    C = ring_fins(rings, (0.0, 33.3, 0.6), [30.0, 150.0, 270.0], [(a, 33.0, 37.5) for a in (90.0, 210.0, 330.0)], 0.0)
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
    return FdmPart("M-C10", "filter-frame", 1, body, pb, ops, supports=sup, replaces=["M-C10", "G11"],
                   differs="r4 shape in PLA; no pack, lip, carbon or potting in the test (the frame drops into the basket empty); it sits "
                           "0.55 lower than r4 on the printed basket's lowered ledge so that its ring top clears the cap's roof while the "
                           "basket is lifted to unlock.",
                   remove="Lift the frame off the bed; pull the twelve ring pieces off the flange's underside by their tabs outside, the "
                          "three spoke pieces down from under the spokes, and the cup pieces down out of the cup's underside by their tabs.",
                   notes="Printed on its two finger tabs. No pack: it drops into the basket empty; the top grid lies in its cup.")


# ================================================================================================ M-C11 top grid
def grid_part():
    body = rot(LC.build_c11(), NUT_ROT).translate(V(0, 0, FR_DZ))   # r4 geometry, in the frame's cup (the frame sits 0.55 lower)
    pb, ops = place(body, [])
    return FdmPart("M-C11", "top-grid", 1, body, pb, ops, replaces=["M-C11"],
                   differs="Printed flat in PLA as r4's shape; not bonded (no sealant in the test): it lies loose in the cup's three notches, 0.55 lower than r4 with the frame.",
                   notes="Lay it into the cup's three notches (no glue).")


# ================================================================================================ M-C02 nozzle ring
RING = dict(bore_r=69.10, rib_R=P["gl_R"] - P["gl_t"] - 0.85)     # land r 68.80 + 0.30 (free); rib tops 0.85 under the dome's inside (C-cart-2:
                                                                   # 0.40 riding lift + 0.30 free + 0.15 print)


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
                           "since a bead that still catches leaves under 0.3 to the relief; the 12 rib tops end 0.30 under the dome (r4 touch "
                           "the glass on squeezed pads): the ring rests on six rigid rests on the cap, so the nozzle crest stays where r4 has it.",
                   notes="Lay it on the cap's six rests, bead side (flat face) down; it lies loose and is held in the lid by the dome above.")


# ================================================================================================ M-C01 cartridge cap
def ear(a):
    z0, z1 = EAR["z"]
    e = tab_solid(EAR["chim_r"], EAR["r_tip"] + 0.5, EAR["w"] / 2, 0.5, z0, z1)
    e = e.intersect(cylinder(EAR["r_tip"], z0 - 1, z1 + 1))
    c = EAR["chamfer"]
    rt = EAR["r_tip"]
    e = e.cut(poly_profile([(rt - c - 0.05, z1 + 0.05), (rt + 0.6, z1 + 0.05), (rt + 0.6, z1 - c - 0.6), (rt - c, z1)], "tip chamfer").revolve())
    bv = EAR["bevel"]                                   # 45 deg bevel under the ear at the chimney: the first layer reaches 0.75, not 0.90
    rc = EAR["chim_r"]
    bev = _prism([(rc - 0.3, z0 - bv), (rc, z0 - bv), (rc + bv, z0), (rc + bv, z0 + 0.3), (rc - 0.3, z0 + 0.3)], 0.0, -EAR["w"] / 2 + 0.6, EAR["w"] / 2 - 0.6)
    e = e.fuse(bev)
    return rot(e, a)


def lug_profile(dz=0.0, grow=0.0):
    """The basket lug's (r, z) outline in the seated (locked) state, moved up by dz, grown by `grow` on tip, underside and top."""
    L = LUG
    s, t = L["seat"] + dz - grow, L["top"] + dz + grow
    fr = L["flat_r"]
    return [(L["r_tip"] - grow, s), (fr, s), (73.75, s - (73.75 - fr)), (73.75, t), (L["r_tip"] - grow, t)]


def lug_slots():
    """Cutters of the three L-slots in the cap's skirt band (cap frame). Leg open from the skirt end, pass at the riding height (lug's
    underside on the upper floor, 0.4 over the seat), dip at the locked place (0.4 deep): the floor follows the lug's underside
    (flat, then 45 deg out), roof 0.3 over the lug riding; back wall r 72.0 (0.3 from the lug's tip)."""
    L = LUG
    g, lift = L["gap"], L["lift"]
    roof = L["top"] + lift + g
    fr, back = L["flat_r"], L["back"]
    out = 74.5

    def floor_pts(zf):
        return [(back, zf), (fr, zf), (out, zf - (out - fr))]
    top = [(out, -22.2), (back + (-22.2 - roof), -22.2), (back, roof)]       # roof rises 45 deg outward from the back wall (prints)
    pass_rz = floor_pts(L["seat"] + lift) + top
    dip_rz = floor_pts(L["seat"]) + top
    leg_rz = [(back, Z_SKIRT - 1.0), (out, Z_SKIRT - 1.0)] + top
    hw = L["w"] / 2 + g
    cuts = []
    for a in L["ang"]:
        a_open = a + L["turn"]                            # leg 8 deg counter-clockwise of the dip: the basket locks turning clockwise
        cuts.append(_prism(leg_rz, a_open, -hw, hw))      # seen from above, so that taking it off drives the cap's ears against
        cuts.append(_prism(dip_rz, a, -hw, hw))           # their slot ends (the cap's locking way), not out of their dips
        cuts.append(poly_profile(pass_rz, "pass").revolve(L["turn"], a))
    return cuts


def cap_body():
    cap, _ = LC.build_cap()                                 # cap frame (r4 angles)
    adds, cuts = [], []
    # 1. cord groove filled, keys gone: the skirt band r 73.35 from the skirt end to the shoulder (holds the basket's lugs)
    cuts.append(rect_profile(73.0 + 0.001, 74.6, -24.25, -22.2).revolve())                     # the three r4 keys
    adds.append(rect_profile(71.5, SK_R, Z_SKIRT, -22.2 + 0.001).revolve())
    # 2. the ears for the printed nut, and the chimney band r 35.30 through the nut's ring bore (locating 0.20 to r 35.50)
    for a in EAR["ang"]:
        cuts.append(rot(box(35.26, 37.0, -1.6, 1.6, -11.3, -9.6), a))                        # r4 ears (2.0 wide, R0.5 roots)
    # 3. the three plug stops: r4 blocks hang 4.15 mm in print; redrawn with a 45 deg underside from the chimney's bore
    c0 = P["chim_r"][0]
    bz0, bz1 = P["mag_boss"][3]
    for a in P["mag_boss"][0]:
        cuts.append(rot(box(P["mag_boss"][1] - 0.5, c0 - 0.02, -P["mag_boss"][2] / 2 - 0.6, P["mag_boss"][2] / 2 + 0.6, bz0 - 0.01, bz1 + 0.5), a))
    cap = cut_all(cap, cuts)
    adds.append(rect_profile(34.0, EAR["chim_r"], EAR["chim_z"][0], EAR["chim_z"][1]).revolve())
    adds.append(poly_profile([(EAR["chim_r"] - 0.01, EAR["chim_z"][1]), (EAR["chim_r"] - 0.01, EAR["chim_z"][1] + 0.05),
                              (P["chim_r"][1] - 0.01, EAR["chim_z"][1] + 0.05 + 0.06), (P["chim_r"][1] - 0.01, EAR["chim_z"][1])], "taper").revolve())
    adds += [ear(a) for a in EAR["ang"]]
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
    # 4b. chimney r 35.15 from z -8.0 to 0.5 over the printed hub's well top, 45 deg steps at both ends (C-cart-6: free 0.30 to the
    #     hub's well r 35.45; the drum's pilot bore only gets wider)
    r0, z0, z1 = CHIM_HUB["r"], CHIM_HUB["z0"], CHIM_HUB["z1"]
    rr = P["chim_r"][1]
    cap = cap.cut(poly_profile([(EAR["chim_r"] + 0.01, z0), (r0 + 0.01, z0 + EAR["chim_r"] - r0), (r0, z0 + EAR["chim_r"] - r0), (r0, z1),
                                (rr, z1 + rr - r0), (rr + 0.08, z1 + rr - r0), (rr + 0.08, z0)], "chimney past the hub").revolve())
    # 5. the basket's L-slots; 0.4 x 45 at the skirt band's bed edge
    cap = cut_all(cap, lug_slots())
    cap = cap.cut(poly_profile([(SK_R - 0.4, Z_SKIRT - 0.01), (SK_R + 0.01, Z_SKIRT - 0.01), (SK_R + 0.01, Z_SKIRT + 0.41)], "foot").revolve())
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
    return inner, outer


def cap_part():
    body = rot(cap_body(), NUT_ROT)
    pb, ops = place(body, [], centre=False)
    dz = ops[-1][3]
    inner, outer = cap_supports(dz)
    sup = [rot(s, NUT_ROT) for s in inner + outer]
    return FdmPart("M-C01", "cartridge-cap", 1, body, pb, ops, supports=sup, replaces=["M-C01", "S4", "S5"],
                   differs="Ears 7.0 wide for the printed nut's slots (hubnut hand-over), chimney r 35.30 in the nut's bore; the cord groove "
                           "and the three keys are replaced by a skirt band r 73.35 with three L-slots that hold the basket's lugs (no cord in "
                           "PLA); six rigid rests on the pad ledge replace the pads S4; the plug stops have 45 deg undersides so that they print.",
                   remove="Lift the cap off the bed, then pull the twelve inner pieces down out of it by their tabs (reach them through the "
                          "chimney) and the three outer pieces off the shoulder by theirs; scrape any whisker off with a flat blade.",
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
    band = rot(ring(EAR["chim_r"] - 0.5, EAR["chim_r"], -11.9, -8.6), NUT_ROT)
    dch = min_distance(band, nut)
    _row(rows, "BAY-05", "chimney r 35.30 to the nut's ring bore r 35.50 (locating)", dch, "0.20 (0.17..0.25)", 0.17 <= dch <= 0.25)
    # PLA: 20 N pull on the cap, carried by two of the three ears (est.: one ear may be 0.15 high)
    F = 20.0 / 2
    b, h = EAR["w"], EAR["z"][1] - EAR["z"][0]
    arm = 0.5 * ((35.50 + EAR["r_tip"]) / 2 - EAR["chim_r"]) * 2
    sb = F * arm / (b * h * h / 6.0)
    _row(rows, "EAR-01", "ear %.1f x 1.2 bent" % EAR["w"] + " at the chimney by 10 N (20 N pull on two ears), lever %.2f to the bearing's middle (MPa, in the layers)" % arm, sb, "<= 20", sb <= 20)
    ts = F / (b * h)
    _row(rows, "EAR-02", "ear root shear by 10 N over 6.8 x 1.2 (MPa; acts on the layer planes too)", ts, "<= 8 (across layers)", ts <= 8)
    bear = F / (b * (EAR["r_tip"] - 35.50))
    _row(rows, "EAR-03", "ear bearing on the dip floor 6.8 x %.2f (MPa)" % (EAR["r_tip"] - 35.50), bear, "<= 20", bear <= 20)
    for k, din in enumerate((0.0, 0.35)):                  # bearing area of one ear on its dip floor: centred, and 0.35 inward (C-cart-5)
        e1 = rot(ear(EAR["ang"][0]), NUT_ROT)
        ang = radians(EAR["ang"][0] + NUT_ROT)
        e1 = e1.translate(V(-din * cos(ang), -din * sin(ang), 0))
        a_ = common_volume(e1.translate(V(0, 0, -0.05)), nut) / 0.05
        _row(rows, "EAR-0%d" % (5 + k), "one ear's bearing on the nut's dip floor, ear %.2f inward (mm2; overlap of the ear 0.05 lower / 0.05)" % din, a_,
             ">= 3.0" if din == 0 else ">= 1.5", a_ >= (3.0 if din == 0 else 1.5))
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
def build_parts(only=None):
    parts = []
    if only in (None, "M-K01"):
        parts.append(basket_part())
    if only in (None, "M-C10"):
        parts.append(frame_part())
    if only in (None, "M-C11"):
        parts.append(grid_part())
    if only in (None, "M-C02"):
        parts.append(ring_part())
    if only in (None, "M-C01"):
        parts.append(cap_part())
    return parts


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
        grid = byp["M-C11"].body
        v = common_volume(grid, frame)
        notch = frame.intersect(cylinder(34.0, 3.0, 6.0).cut(cylinder(31.5, 3.0, 6.0)))
        tabs = grid.intersect(cylinder(34.0, 3.0, 6.0).cut(cylinder(32.1, 3.0, 6.0)))
        d = min_distance(tabs, notch.cut(box(-80, 80, -80, 80, -20.0, 4.95 - 1.2 + FR_DZ + 0.1)))
        _row(rows, "GRD-01", "top grid in the printed frame's cup: overlap (mm3) / tabs to the notches' flanks (measured)", "%.3f / %.3f" % (v, d), "0 / >= 0.29 (free)", v <= 1e-3 and d >= 0.29)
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
    rows = []
    bk = bp.body
    L = LUG
    lugs_core = bk.intersect(ring(71.5, P["bk_r_in"] - 0.01, L["seat"] + 0.3, L["top"] + 1.0))
    worst, steps, near = 0.0, 0, 99.0
    for k in range(16):                                  # up the legs, 0.2 steps, to the riding height (seat 0.40 over the dip)
        b_ = bk.rotate(V(0, 0, 0), V(0, 0, 1), L["turn"]).translate(V(0, 0, L["lift"] - 3.0 + 0.2 * k + 0.01))
        worst = max(worst, common_volume(b_, cap)); steps += 1
    for k in range(17):                                  # 8 deg clockwise in 0.5 deg steps over the upper floor
        a_ = L["turn"] - 0.5 * k
        b_ = bk.rotate(V(0, 0, 0), V(0, 0, 1), a_).translate(V(0, 0, L["lift"] + 0.01))
        worst = max(worst, common_volume(b_, cap)); steps += 1
        lc = lugs_core.rotate(V(0, 0, 0), V(0, 0, 1), a_).translate(V(0, 0, L["lift"] + 0.01))
        near = min(near, min_distance(lc, cap))
    for k in range(5):                                   # drop into the dips
        b_ = bk.translate(V(0, 0, L["lift"] - 0.1 * k))
        worst = max(worst, common_volume(b_, cap)); steps += 1
    _row(rows, "BSK-01", "basket (whole) in the cap's L-slots: up the legs, 8 deg clockwise, drop 0.4: worst overlap (mm3), %d steps" % steps, worst, "0", worst <= 1e-3)
    _row(rows, "BSK-02", "lugs riding (above their lowest 0.3): nearest cap face (flanks, roof, back wall)", near, ">= 0.29 (free)", near >= 0.29)
    gs = min_distance(lugs_core, cap)
    _row(rows, "BSK-03", "lugs seated in the dips: nearest cap face to flanks, roof, back wall", gs, ">= 0.29", gs >= 0.29)
    ov = common_volume(bk, cap)
    _row(rows, "BSK-04", "basket locked against the cap: overlap (mm3)", ov, "0", ov <= 1e-3)
    up = min_distance(bk.cut(ring(70.0, 80.0, -26.5, -24.0)).translate(V(0, 0, L["lift"] + 0.3)), cap)
    _row(rows, "BSK-05", "basket lifted 0.70 (unlock 0.40 + 0.30): rim and body to the cap (lugs left out)", up, "> 0", up > 0.0)
    o = bp.open_mm2
    _row(rows, "AIR-02", "basket slots: open area on the cone (cm2) against r4 12.89 cm2 (ruling 11)", o / 100.0, "12.24..13.53", 1224.0 <= o <= 1353.0)
    F, b, h = 10.0, L["w"], L["top"] - L["seat"]
    arm = (P["bk_r_in"] - L["r_tip"]) / 2 + 0.3
    sb = F * arm / (b * h * h / 6.0)
    _row(rows, "BSK-06", "lug 4.0 x 1.2 bent by 10 N (20 N pull on two lugs; the basket weighs about 0.4 N), lever %.2f (MPa, in the layers)" % arm, sb, "<= 20", sb <= 20)
    _row(rows, "BSK-07", "lug bearing on the dip floor, flat %.2f x 4.0 at 10 N (MPa)" % (L["flat_r"] - L["r_tip"]), F / (b * (L["flat_r"] - L["r_tip"])), "<= 20", F / (b * (L["flat_r"] - L["r_tip"])) <= 20)
    for nm in ("M-D01_dome", "M-H02_clamp-nut", "M-H01_hub", "M-C02_nozzle-ring"):
        o_ = _brep(nm)
        if o_ is None:
            rows.append("BSK-%s: brep missing: not run" % nm)
            continue
        v, d = common_volume(bk, o_), min_distance(bk, o_)
        _row(rows, "BSK-" + nm.split("_")[0][2:], "basket (locked) against the printed %s: overlap (mm3) / nearest (mm)" % nm, "%.3f / %.2f" % (v, d), "0 / info", v <= 1e-3)
    return rows


def frame_rows(frame, cap, basket):
    rows = []
    v = common_volume(frame, cap)
    _row(rows, "FRM-01", "frame (on the basket's ledge) against the cap: overlap (mm3)", v, "0", v <= 1e-3)
    ringtop = frame.intersect(ring(67.0, 68.5, -23.0, -20.0))
    d = min_distance(ringtop, cap)
    _row(rows, "FRM-02", "frame's ring top to the cap's roof (up stop), basket seated", d, ">= 0.70 (lift 0.40 + 0.30)", d >= 0.70)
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
        parts = [_B("M-C11", "top-grid"), _B("M-C02", "nozzle-ring"), _B("M-C01", "cartridge-cap")]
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
    rc = run_package("cart", parts, slicer="--fast" not in args)
    if "--nochecks" not in args:
        rows = check_rows(parts, only)
        bad = sum(1 for r_ in rows if r_.endswith("FAILED"))
        txt = "\ncheck rows of package cart (id, what is measured, value, limit, ok)\n" + "\n".join(rows) + "\ncheck rows: %d FAILED\n" % bad
        open(os.path.join(OUT, "cart_report.txt"), "a").write(txt)
        print(txt)
        rc = rc or (1 if bad else 0)
    sys.exit(rc)
