"""Printed test version of P1, package "rim": M-D01 dome (printed stand-in for the glass), M-D02 seat ring, M-D05 top ring.

    python3 fdm/pkg_rim.py [--only M-D02,M-D05] [--fast] [--nochecks]

--fast: slicer off (printcheck only). --only: these part numbers only (the report then holds only them).
The r4 builders of lid_rim.py are used with r4 parameters overridden in THIS process only (section OVERRIDES below);
the r4 hub, nut and glass solids (lid_hub_nut.py, lid_glass.py) are the masters at the dome's hole and are not changed.
After run_package the package's own check rows are appended to fdm/out/rim_report.txt.
"""
import os
import sys
import time
from math import asin, atan, ceil, cos, degrees, floor, pi, radians, sin, sqrt, tan

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.dirname(HERE)
if P1 not in sys.path:
    sys.path.insert(0, P1)

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from fdm.tools import OUT, RULES, FdmPart, place, run_package  # noqa: E402
from params import GL_CZ, P  # noqa: E402

# ----------------------------------------------------------------------------------------------------------- OVERRIDES
# Only in this process, before lid_rim is imported (its module constants are read from P at import).
R4 = P["r4_rim"]
Z_STOP = -61.40          # clamp plane (wall tops = top ring underside): r4 -61.32 moved 0.08 down so that it is 11.6 above the seat plane (layer grid)
WALL_T = 0.9             # gland wall and outer wall 1.2 -> 0.9 (two lines): channel 5.3 -> 5.9 so that a 5.1 boss keeps 0.40 a side
P["wall_top_z"] = Z_STOP
P["wall_r"] = (144.3, 144.3 + WALL_T)              # gland wall inner face dia 288.6 kept (the dome's locating face)
P["rim_outer_wall_t"] = WALL_T                     # outer face dia 304.0 kept
RE_CH = 0.5 * ((152.0 - WALL_T) - (144.3 + WALL_T)) # 2.95: round ends of pockets and bays = half the channel
P["rim_pocket_end_R"] = RE_CH
P["rim_pocket_break"] = 0.4                        # every channel top edge 0.4 x 45 (the boss's root R0.5 passes over pockets too): root to break (0.4 + 0.4 - 0.5) / sqrt 2 = 0.21
R4["bay_break"] = 0.4                              # bays the same (r4 0.5): with 0.9 walls a 0.5 break leaves too little flat wall top
n_v, w_v, _d_v, a_v = P["rim_vent"]
P["rim_vent"] = (n_v, w_v, 0.4, a_v)                # breather slots 0.4 deep (two layers)
BOSS_W, BOSS_H = 5.1, 7.0                          # 5.1 wide: 0.40 a side in the 5.9 channel, so the root R0.5 clears the 0.4 breaks by 0.21
R4["boss"] = (BOSS_W, BOSS_W + 2.2, BOSS_H, 0.3, 0.5)   # stadium boss 5.1 x 7.3 (round ends R2.55 centred 1.10 either side of the screw), 7.0 high
R4["pad_h"] = 1.2                                  # pad top z -68.6 = 4.4 above the seat plane (layer grid); boss end -68.40: 0.20 above it
R4["pocket_ends"] = (R4["bay_len"] + RE_CH, 1.10 + 2 * RE_CH + R4["stop_web"])

import lid_rim  # noqa: E402  (after the overrides)
from lib import box, common_volume, cut_all, cylinder, fuse_all, min_distance, polar_xy, ring  # noqa: E402

Z_SEAT = P["seat_z"]                 # -73.0: the pan's seat plane = the seat ring's underside (S1's recess filled)
Z_WEB_BOT = lid_rim.Z_WEB_BOT        # -71.0 (r4 web underside: the countersink's mouth stays here)
Z_WEB_TOP = lid_rim.Z_WEB_TOP        # -69.8
Z_PAD = lid_rim.Z_PAD                # -68.6
Z_ROOF = lid_rim.Z_ROOF              # -61.40
Z_TOP = lid_rim.Z_TOP                # -59.40
Z_BOSS = lid_rim.Z_BOSS              # -68.40
RS = lid_rim.RS                      # 148.15
ANG = lid_rim.BOSS_ANG               # 15 + 30k
SCREW_PN = R4["screw_pn"]            # 92125A128, M3 x 8 flat head (BUILD.md BP-17)
CB_D = 7.0                           # counterbore for the head and the 2.0 key, from the underside to the r4 countersink mouth
HOLE_PASS = RULES["hole_M3_clear"]   # 3.5
HOLE_FORM = RULES["hole_M3_form"]    # 2.7: the screw cuts its own thread
FLOOR_SEEN = 2.8                     # solid PLA left between the blind hole's floor and the top ring's seen face

T0 = time.time()


def log(msg):
    print("[%5.1f s] %s" % (time.time() - T0, msg), flush=True)


def revolve(pts, deg=360.0):
    """Closed (r, z) polygon revolved about z (points closer than 0.001 to the one before are dropped)."""
    q = [pts[0]]
    for p in pts[1:]:
        if abs(p[0] - q[-1][0]) + abs(p[1] - q[-1][1]) > 1e-3:
            q.append(p)
    if abs(q[-1][0] - q[0][0]) + abs(q[-1][1] - q[0][1]) <= 1e-3:
        q.pop()
    pts = q
    return cq.Workplane("XZ").polyline(pts).close().revolve(deg, (0, 0, 0), (0, 1, 0)).val()


# =========================================================================================================== M-D05 top ring
def top_hole(a):
    """Blind dia 2.7 hole from the boss end, 0.4 x 45 lead-in, floor FLOOR_SEEN under the seen face."""
    x, y = polar_xy(RS, a)
    z_floor = Z_TOP - FLOOR_SEEN
    h = cylinder(HOLE_FORM / 2, Z_BOSS - 0.5, z_floor, x, y)
    lead = cq.Solid.makeCone(HOLE_FORM / 2 + 0.4 + 0.5, HOLE_FORM / 2, 0.4 + 0.5, V(x, y, Z_BOSS - 0.5), V(0, 0, 1))
    return h.fuse(lead)


def build_top_ring():
    body, _ = lid_rim.build_top_ring_body(holes=False)
    body = cut_all(body, [top_hole(a) for a in ANG], sequential=True)
    return body


# =========================================================================================================== M-D02 seat ring
def seat_tool(a, d_cb=CB_D):
    """From the underside (z -73.0): counterbore dia 7.0 with a 0.4 x 45 bed chamfer up to z -71.0, the r4 90 deg countersink
    (dia 6.8 at z -71.0) as a 45 deg roof, the dia 3.5 pass through pad and web."""
    x, y = polar_xy(RS, a)
    cb = cylinder(d_cb / 2, Z_SEAT - 0.5, Z_WEB_BOT, x, y)
    ch = cq.Solid.makeCone(d_cb / 2 + 0.4 + 0.5, d_cb / 2, 0.4 + 0.5, V(x, y, Z_SEAT - 0.5), V(0, 0, 1))
    d0 = lid_rim.CSK_D
    cone = cq.Solid.makeCone(d0 / 2, HOLE_PASS / 2, (d0 - HOLE_PASS) / 2, V(x, y, Z_WEB_BOT), V(0, 0, 1))
    hole = cylinder(HOLE_PASS / 2, Z_WEB_BOT - 0.1, Z_PAD + 0.5, x, y)
    return cb.fuse(ch).fuse(cone).fuse(hole)


def filler(r_out=164.5):
    """The recess of S1 filled: the underside flat at the seat plane z -73.0 from r 123.0 to r_out, 0.4 x 45 on both bed edges."""
    r0 = P["ring_r"][0]
    c = 0.4
    return revolve([(r0 + c, Z_SEAT), (r_out - c, Z_SEAT), (r_out, Z_SEAT + c), (r_out, Z_WEB_BOT + 0.1), (r0, Z_WEB_BOT + 0.1), (r0, Z_SEAT + c)])


def build_seat_ring():
    body, _ = lid_rim.build_seat_ring_body()
    body = body.fuse(filler()).clean()
    body = cut_all(body, [seat_tool(a) for a in ANG], sequential=True)
    return body


def trim_318(body):
    """The seat ring trimmed to dia 318 (r 159.0): brim edge 0.4 x 45 below, 0.8 x 45 above."""
    r = 159.0
    cutter = revolve([(r - 1.4, Z_SEAT - 1.0), (220.0, Z_SEAT - 1.0), (220.0, Z_WEB_TOP + 1.0), (r - 1.8, Z_WEB_TOP + 1.0),
                      (r, Z_WEB_TOP - 0.8), (r, Z_SEAT + 0.4)])
    return body.cut(cutter).clean()



# =========================================================================================================== M-D01 dome
R_O, R_I = P["gl_R"], P["gl_R"] - P["gl_t"]        # 172.0 outside (the glass's), 169.0 inside
CZ = GL_CZ                                          # sphere centre z -165.735
Z_BED_D = Z_WEB_TOP                                 # the dome's foot sits on the seat ring's web top: z -69.8 = the dome's bed
R_HOLE = 45.0 + RULES["fit_locate"]                 # 45.2: the hole centres the nut's collar (r4 collar face r 45.0) with the locating gap
R_FOOT = P["wall_r"][0] - RULES["fit_locate"]       # 144.1: foot centred in the gland wall (r 144.3) with the locating gap
R_FOOT_IN = 139.5                                   # the foot block's inner face: under the top ring (bore r 139.0, R0.5 below)
Z_FOOT_TOP = Z_ROOF - 0.2                           # -61.60: 0.2 under the top ring
HUB_LAND = (50.4, 53.7)                             # replaces G1 (r4 r 50.0 to 53.7): the hub flange's cone r 50.2 to 54.0 clamps on it
NUT_LAND_R1 = 62.0                                  # replaces G2 (r4 r 46.3 to 62.0): the nut's top cone clamps on it
R_SUP = 78.5                                        # designed web carries the underside inside this radius
R_STAIR = 104.0                                     # from R_SUP to here the underside is a stair (0.8 or less per two layers): no web needed
STEP = 0.4                                          # stair rise: one layer with a ledge, one without


def zo(r):
    return CZ + sqrt(R_O ** 2 - r ** 2)


def zi(r):
    return CZ + sqrt(R_I ** 2 - r ** 2)


def ri_at(z):
    return sqrt(R_I ** 2 - (z - CZ) ** 2)


def hub_cone():
    """(r, z) line of the r4 hub flange's underside cone (clamp face), measured on the r4 hub solid's section."""
    return (50.2, 0.224), (54.0, -0.93)


def zh(r):
    (r0, z0), (r1, z1) = HUB_CONE
    return z0 + (z1 - z0) * (r - r0) / (r1 - r0)


def zn(r):
    """The r4 nut's top cone (clamp face under G2)."""
    (r0, z0), (r1, z1) = P["nut_top"]
    return z0 + (z1 - z0) * (r - r0) / (r1 - r0)


HUB_CONE = hub_cone()


def r_cross():
    """Radius where the nut cone (continued) meets the inner sphere: inside it the underside is the cone (the land)."""
    lo, hi = 55.0, 75.0
    for _ in range(60):
        m = 0.5 * (lo + hi)
        if zn(m) < zi(m):
            lo = m
        else:
            hi = m
    return 0.5 * (lo + hi)


def under(r):
    """Smooth underside (before the stair): the nut land's cone inside r_cross, the inner sphere outside."""
    return min(zn(r), zi(r))


def stair_treads():
    """(r_in, r_out, z_tread) of each stair tread between R_SUP and R_STAIR: treads on the print grid (multiples of STEP above the
    dome's bed), each riser's top on the inner sphere, so the dome is 3.0 thick at the risers and up to 3.0 + 0.4 at a tread's inner end."""
    out = []
    zt = Z_BED_D + floor((zi(R_STAIR) - Z_BED_D) / STEP + 1e-9) * STEP
    r_out = R_STAIR
    while True:
        rn = ri_at(zt + STEP)
        out.append((max(rn, R_SUP), r_out, zt))
        if rn <= R_SUP:
            break
        r_out, zt = rn, zt + STEP
    return out


def build_dome(stair=True):
    """Shell between the spheres R 172 / R 169, foot block, the two lands round the hole, the hole, the stair under the shell."""
    big = 400.0
    outer = cq.Solid.makeSphere(R_O, V(0, 0, CZ), angleDegrees1=-90, angleDegrees2=90)
    inner = cq.Solid.makeSphere(R_I, V(0, 0, CZ), angleDegrees1=-90, angleDegrees2=90)
    shell = outer.cut(inner).intersect(cylinder(R_FOOT, Z_BED_D, 50.0))
    c = 0.4
    foot = revolve([(R_FOOT_IN, zo(R_FOOT_IN) - 1.0), (R_FOOT_IN, Z_FOOT_TOP - 0.5), (R_FOOT_IN + 0.5, Z_FOOT_TOP), (R_FOOT - 0.3, Z_FOOT_TOP),
                    (R_FOOT, Z_FOOT_TOP - 0.3), (R_FOOT, Z_BED_D + c), (R_FOOT - c, Z_BED_D), (ri_at(Z_BED_D) + 0.5, Z_BED_D)])
    rx = r_cross()
    nut_land = revolve([(R_HOLE - 0.5, zn(R_HOLE - 0.5)), (rx, zn(rx)), (rx, zi(rx) + 0.8), (R_HOLE - 0.5, zi(R_HOLE - 0.5) + 1.0)])
    hub_land = revolve([(HUB_LAND[0], zo(HUB_LAND[0]) - 1.0), (HUB_LAND[0], zh(HUB_LAND[0])), (HUB_LAND[1], zh(HUB_LAND[1])), (HUB_LAND[1], zo(HUB_LAND[1]) - 1.0)])
    adds = [foot, nut_land, hub_land]
    if stair:
        adds += [ring(r0, r1, zt, zi(r0) + 0.6) for r0, r1, zt in stair_treads()]
    body = fuse_all(shell, adds)
    zb = zn(R_HOLE + c)
    zt = zo(R_HOLE) - 0.3
    hole = revolve([(0, -40.0), (R_HOLE + c + (zb + 40.0), -40.0), (R_HOLE, zb + c), (R_HOLE, zt), (R_HOLE + (20.0 - zt), 20.0), (0, 20.0)])
    return body.cut(hole).clean()


def web_rings():
    """Radii of the web's rings (pitch 1.25) and which of them stand on the bed (walls, at most 8.2 apart: the shelves bridge between them)."""
    r0 = R_HOLE + 0.3 + 0.25 + 0.2
    n = int((R_SUP - r0) / 1.25) + 1
    rs = [r0 + 1.25 * k for k in range(n)]
    walls = [0]
    for k in range(1, n):
        if rs[k] - rs[walls[-1]] > 8.2:
            walls.append(k - 1)
    if walls[-1] != n - 1:
        walls.append(n - 1)
    return rs, walls


def build_web():
    """The designed support under the dome's flat underside (print position: dome bed = z 0)."""
    rs, walls = web_rings()
    zb = Z_BED_D
    g = 0.2
    tops = []
    for r in rs:
        u = min(under(r - 0.25), under(r + 0.25))
        tops.append(u - g)
    solids = []
    shelf = {}
    for i in range(len(walls) - 1):
        a, b = walls[i], walls[i + 1]
        lo = min(tops[a:b + 1]) - 1.0
        zt = zb + floor((lo - zb) / 0.2) * 0.2
        shelf[i] = zt
        solids.append(ring(rs[a] + 0.2, rs[b] - 0.2, zt - 0.6, zt))
    for k, r in enumerate(rs):
        if k in walls:
            z0 = zb
        else:
            i = max(j for j in range(len(walls) - 1) if rs[walls[j]] <= r)
            z0 = shelf[i] - 0.1
        solids.append(ring(r - 0.25, r + 0.25, z0, tops[k]))
    for a in (0.0, 180.0):                                 # two tabs to grip, inside the inner wall
        solids.append(box(rs[0] - 12.0, rs[0], -0.6, 0.6, zb, zb + 8.0).rotate(V(0, 0, 0), V(0, 0, 1), a))
    web = fuse_all(solids[0], solids[1:])
    return web.translate(V(0, 0, -zb))


# =========================================================================================================== parts
def rim_parts(only=None):
    parts = []
    want = lambda pn: only is None or pn in only  # noqa: E731
    fast = [(SCREW_PN, 12, "rim: from below through M-D02 into the bosses of M-D05 (BP-17, as BUILD.md)")]
    if want("M-D01"):
        log("dome")
        dm = build_dome()
        pb, ops = place(dm, [], centre=False)
        web = build_web()
        parts.append(FdmPart(
            "M-D01", "dome", 1, dm, pb, ops, supports=[web], replaces=["M-D01", "S2", "S3", "G1", "S7", "G2", "G6"],
            differs="PLA dome 3.0 thick with the glass's outside (sphere R 172), printed convex up. The soft parts are lands: a foot ring "
                    "(r 139.5 to 144.1, 8.2 high) sits on the seat ring's web, centred in the gland wall (0.2) and 0.2 under the top ring "
                    "(replaces S2, S3); round the hole a land under the hub's flange cone (replaces G1, S7), a land on the nut's top cone "
                    "(replaces G2) and the hole dia 90.4 on the nut's collar (replaces G6). Underside stepped 0.4 / 0.8 or less between "
                    "r 78.5 and 104 so that it prints without a web there (up to 0.4 thicker than 3.0).",
            remove="Lift the dome off the bed, turn it over and pull the web (rings, shelves and walls in one piece) down out of the dome by "
                   "its two tabs; snap off any ring that stays and scrape the nut land clean with a flat blade.",
            settings=dict(brim=5),
            notes="Brim 5 mm round the foot and the web's walls (both stand on narrow rings). Print time is long (see the table)."))
    if want("M-D05"):
        log("top ring")
        tr = build_top_ring()
        pb, ops = place(tr, [("x", 180)])
        parts.append(FdmPart(
            "M-D05", "top-ring", 1, tr, pb, ops, replaces=["M-D05"],
            differs="PLA, printed seen face down. Bosses 5.1 wide (r4 4.8) with a dia 2.7 hole in which the M3 cuts its own thread (r4: tapped M3); "
                    "the seat ring's channel walls are 0.9 thick (r4 1.2) so that the bosses keep 0.40 a side. Clamp plane 0.08 lower (layer grid).",
            settings=dict(brim=5), fasteners=fast,
            notes="Brim 5 mm on the bed face (thin 2.0 plate, 304 across: its edge lifts without one); trim the brim off the seen edge with a knife."))
    if want("M-D02") or want("M-D02b"):
        log("seat ring")
        sr = build_seat_ring()
        if want("M-D02"):
            pb, ops = place(sr)
            parts.append(FdmPart(
                "M-D02", "seat-ring", 1, sr, pb, ops, replaces=["M-D02", "S1", "S2"],
                differs="PLA, printed underside down. The pan seal's recess is filled (underside flat at the seat plane); the 12 screw heads sit in "
                        "dia 7.0 counterbores 2.0 deep from below, then the r4 countersink as a 45 deg roof, pass dia 3.5. Channel walls 0.9 thick "
                        "(r4 1.2), channel 5.9 wide; clamp plane 0.08 lower; pad 1.20 high.",
                fasteners=fast,
                notes="No brim: 37,000 mm2 on the bed (est. enough); clean the bed with alcohol and let the part cool on the bed before taking it off."))
        if want("M-D02b"):
            st = trim_318(sr)
            pb, ops = place(st)
            parts.append(FdmPart(
                "M-D02", "seat-ring_for-320-bed", 1, st, pb, ops, replaces=["M-D02", "S1", "S2"],
                differs="As M-D02 seat-ring, brim trimmed from dia 329 to dia 318 for printers with a 320 mm bed (print this OR the full ring).",
                fasteners=fast, notes="Alternative file: print only one of the two seat rings."))
    return parts



# =========================================================================================================== check rows
def checks(parts):
    """The package's own rows (id, what is measured, value, limit, ok), measured on the solids; appended to fdm/out/rim_report.txt."""
    import lid_glass
    import lid_hub_nut
    from bought import fasteners as FAST
    rows = []

    def row(i, what, val, lim, ok):
        rows.append("%-7s %-78s %12s  %-26s %s" % (i, what, val if isinstance(val, str) else "%.3f" % val, lim, "ok" if ok else "FAILED"))

    by = {p.key: p.body for p in parts}
    dome, seat, top = by.get("M-D01_dome"), by.get("M-D02_seat-ring"), by.get("M-D05_top-ring")
    log("checks: r4 hub, nut, glass")
    hp, _ = lid_hub_nut.build()
    hub, nut = hp[0].shape, hp[1].shape
    glass = lid_glass.build()[0][0].shape
    up = lambda s, dz: s.translate(V(0, 0, dz))  # noqa: E731
    if dome is not None:
        row("RIM-P01", "dome / r4 hub: overlap mm3 (hub flange cone clamps on the dome's land)", common_volume(dome, hub), "0.00", common_volume(dome, hub) < 0.01)
        d = min_distance(dome, hub)
        row("RIM-P02", "dome / r4 hub: distance (0 = the hub rests on the land at its r4 height)", d, "0.00 +-0.01", d < 0.01)
        row("RIM-P03", "dome / r4 nut: overlap mm3 (nut top cone clamps on the dome's under-land)", common_volume(dome, nut), "0.00", common_volume(dome, nut) < 0.01)
        d = min_distance(dome, nut)
        row("RIM-P04", "dome / r4 nut: distance (0 = the cone bears on the land at its r4 height)", d, "0.00 +-0.01", d < 0.01)
        d = min_distance(up(dome, 1.0), nut)
        row("RIM-P05", "dome hole / nut collar: radial gap (dome lifted 1.0 off the cone)", d, ">= 0.20 locating", d >= 0.195)
        v = glass.cut(dome).Volume()
        row("RIM-P06", "r4 glass outside the printed dome, mm3 (dome outside = the glass's outside)", v, "< 1", v < 1.0)
    if dome is not None and seat is not None:
        row("RIM-P07", "dome / seat ring: overlap mm3", common_volume(dome, seat), "0.00", common_volume(dome, seat) < 0.01)
        d = min_distance(dome, seat)
        row("RIM-P08", "dome foot on the seat ring's web top: distance", d, "0.00 +-0.01 (rests)", d < 0.01)
        d = min_distance(up(dome, 1.0), seat)
        row("RIM-P09", "dome foot / gland wall: radial gap (dome lifted 1.0)", d, ">= 0.20 locating", d >= 0.195)
    if dome is not None and top is not None:
        d = min_distance(dome, top)
        row("RIM-P10", "dome foot top / top ring underside: gap", d, ">= 0.20 in z", d >= 0.195)
        row("RIM-P11", "dome / top ring: overlap mm3", common_volume(dome, top), "0.00", common_volume(dome, top) < 0.01)
    if seat is not None and top is not None:
        bosses = top.intersect(box(-200, 200, -200, 200, -80.0, Z_ROOF - 1e-3))
        row("RIM-P12", "top ring on the seat ring as assembled: overlap mm3", common_volume(top, seat), "0.00", common_volume(top, seat) < 0.01)
        d = min_distance(bosses, box(-200, 200, -200, 200, -80, Z_PAD))
        row("RIM-P13", "boss end above the pad plane z %.2f" % Z_PAD, d, ">= 0.20 in z", d >= 0.195)
        for k, x in enumerate((3.0, 2.0, 1.0, 0.5, 0.0, -0.4)):
            b = bosses.rotate(V(0, 0, 0), V(0, 0, 1), degrees(x / RS))
            ov = common_volume(b, seat)
            d = min_distance(b, seat)
            lim = ">= 0.20, overlap 0" if x >= 0 else "0 (stop), overlap 0"
            ok = ov < 0.01 and (d >= 0.195 if x >= 0 else d < 0.02)
            row("RIM-P14%s" % "abcdef"[k], "twist path: bosses %+.1f mm along the screw circle from their place (+ = ccw): overlap %.3f mm3, distance" % (x, ov), d, lim, ok)
        # boss wall round the dia 2.7 hole: air in the hole to air outside the boss, in a 0.2 slab half way up the boss
        x0, y0 = polar_xy(RS, ANG[0])
        zc = Z_BOSS + 3.0
        air = box(x0 - 7, x0 + 7, y0 - 7, y0 + 7, zc, zc + 0.2).cut(top)
        axis = cylinder(HOLE_FORM / 2 + 0.05, zc - 1, zc + 1, x0, y0)
        wall = min_distance(air.intersect(axis), air.cut(axis))
        row("RIM-P15", "boss wall round the dia 2.7 hole (section 3.0 above the boss end)", wall if wall is not None else "n/a", ">= 1.2 (3 lines 1.35 wanted)", wall is not None and wall >= 1.2)
        zf = lid_rim.Z_HEAD_TOP - lid_rim.HEAD_OFF
        sc = FAST.solid(SCREW_PN, *polar_xy(RS, ANG[0]), zf, up=True)
        tip = sc.BoundingBox().zmax
        eng = tip - (Z_BOSS + 0.4)
        row("RIM-P16", "M3 x 8 (92125A128) engaged in the boss: tip z %.2f - (boss end + 0.4 lead-in)" % tip, eng, ">= 4.0 (r4 least 4.02)", eng >= 4.0)
        fl = (Z_TOP - FLOOR_SEEN) - tip
        row("RIM-P17", "screw tip below the blind hole's floor (%.1f of PLA under the seen face)" % FLOOR_SEEN, fl, ">= 0.40", fl >= 0.4)
        ov = common_volume(sc, seat)
        row("RIM-P18", "screw head and shank / seat ring (counterbore, cone, dia 3.5 pass): overlap mm3", ov, "0.00", ov < 0.01)
        d = min_distance(sc.cut(cylinder(1.6, Z_WEB_BOT - 0.2 + 1.7, 0, *polar_xy(RS, ANG[0]))), seat)
        row("RIM-P19", "screw head on its 45 deg seat: distance (head drawn 0.02 off as r4)", d, "0.02 +-0.01", abs(d - 0.02) < 0.012)
        # PLA (est.): screw turned until the head seats, then 1/8 turn, about 0.10 N m (est.): F = T / (0.2 d)
        F = 0.10 / (0.2 * 0.003)
        tau = F / (pi * 3.0 * eng * 0.5)
        row("RIM-P20", "PLA thread strip at 0.10 N m (est.): F %.0f N over pi x 3.0 x %.2f x 0.5, MPa" % (F, eng), tau, "<= 8 (across layers)", tau <= 8.0)
        a_boss = BOSS_W * (BOSS_W + 2.2) - (4 - pi) * (BOSS_W / 2) ** 2 - pi * (HOLE_FORM / 2) ** 2
        sig = F / a_boss
        row("RIM-P21", "boss in tension across its layers (%.1f mm2 net), MPa" % a_boss, sig, "<= 8 (across layers)", sig <= 8.0)
        a_seat = pi / 4 * (6.0 ** 2 - HOLE_PASS ** 2) / cos(radians(45))
        sig = F / a_seat
        row("RIM-P22", "PLA under the head on the 45 deg seat (%.1f mm2), MPa" % a_seat, sig, "<= 20", sig <= 20.0)
    w = [p for p in parts if p.pn == "M-D01"]
    if w:
        v = sum(s.Volume() for s in w[0].supports) / 1000.0
        row("RIM-P23", "dome web volume, cm3", v, "<= 100 (lead)", v <= 100.0)
    lines = ["", "rim package check rows (fdm/pkg_rim.py checks(), measured on the solids; r4 masters: lid_hub_nut.build(), lid_glass.build())"] + rows
    bad = sum(1 for r in rows if r.endswith("FAILED"))
    lines.append("rim check rows: %d rows, %d FAILED" % (len(rows), bad))
    open(os.path.join(OUT, "rim_report.txt"), "a").write("\n".join(lines) + "\n")
    print("\n".join(lines))
    return bad


def sector_test(deg=12.0):
    """Printcheck of a sector of the dome with its web (for tuning; files under fdm/out/test/)."""
    from fdm import printcheck
    w = build_web()
    wedge = cq.Workplane("XY").polyline([(0, 0), (200, 0), (200 * cos(radians(deg)), 200 * sin(radians(deg)))]).close().extrude(200).val().translate(V(0, 0, -1))
    d = build_dome().translate(V(0, 0, -Z_BED_D)).intersect(wedge)
    sh = cq.Compound.makeCompound([d, w.intersect(wedge)])
    print('dome sector', d.isValid(), d.Volume(), d.BoundingBox().xmin, d.BoundingBox().ymax)
    os.makedirs(os.path.join(OUT, "test"), exist_ok=True)
    f = os.path.join(OUT, "test", "dome_sector.stl")
    sh.exportStl(f, 0.01, 0.1)
    R = printcheck.check(f, png=os.path.join(OUT, "test"), quiet=False)
    print(R["faults"][:10])


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--sector" in a:
        sector_test()
        sys.exit(0)
    only = None
    if "--only" in a:
        only = set(a[a.index("--only") + 1].split(","))
    ps = rim_parts(only)
    log("run_package")
    rc = run_package("rim", ps, slicer="--fast" not in a)
    if "--nochecks" not in a:
        rc = max(rc, 1 if checks(ps) else 0)
    log("done rc %d" % rc)
    sys.exit(rc)
