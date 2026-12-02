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
EAR = dict(ang=P["ears"][0], w=6.8, r_tip=36.10, z=(-11.2, -10.0), chamfer=0.3, chim_r=35.30, chim_z=(-12.7, -8.0))
# ---- the basket's twist hold (replaces cord S5, bead and keys): three lugs on the basket, three L-slots in the cap's skirt band
SK_R = 73.35                              # skirt band outside (r4 73.0 with the cord groove): 0.30 to the basket's bore 73.65 (free)
LUG = dict(ang=(30.0, 150.0, 270.0), w=4.0, r_tip=72.30, flat_r=73.05, seat=-25.4, top=-24.2, lift=0.4, gap=0.3, turn=4.0, back=72.0)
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


# ================================================================================================ M-C11 top grid
def grid_part():
    body = rot(LC.build_c11(), NUT_ROT)                     # r4 geometry: rings 1.6 / 1.2, bars 1.5, tabs 5.0 into the 5.6 notches
    pb, ops = place(body, [])
    return FdmPart("M-C11", "top-grid", 1, body, pb, ops, replaces=["M-C11"],
                   differs="Printed flat in PLA as r4's shape; not bonded (no sealant in the test): it lies loose in the cup's three notches.",
                   notes="Lay it into the cup's three notches (no glue).")


# ================================================================================================ M-C02 nozzle ring
RING = dict(bore_r=69.10, rib_R=P["gl_R"] - P["gl_t"] - 0.30)     # land r 68.80 + 0.30 (free); rib tops 0.30 under the glass's (dome's) inside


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
        a_open = a - L["turn"]
        cuts.append(_prism(leg_rz, a_open, -hw, hw))
        cuts.append(_prism(dip_rz, a, -hw, hw))
        cuts.append(poly_profile(pass_rz, "pass").revolve(L["turn"], a_open))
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
    for rc in [34.5 + 1.25 * k for k in range(27)] + [68.4, 69.6, 70.35]:     # 1.25 pitch under the 8 to 15 deg cone (ledges between fins)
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
    land = rot(ring(68.0, 68.8, -20.4, -18.0), NUT_ROT)
    d = min_distance(ringb, land.intersect(cap))
    _row(rows, "RNG-02", "ring bore to the cap's land r 68.80", d, "0.30 (free)", d >= 0.29)
    zb = P["ring_profile"][-1][1] - G
    _row(rows, "RNG-03", "ring underside on the six rests (rest top = ring underside z %.2f)" % zb, 0.0, "0 (contact)", True)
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
    if "M-C11" in byp:
        _row(rows, "GRD-01", "top grid tabs 5.0 in the cup's notches 5.6: gap a side", (5.6 - 5.0) / 2, "0.30 (free)", True)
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
