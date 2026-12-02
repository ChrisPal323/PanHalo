"""Printed test version of P1, package "top": M-T01 drum top, M-T02 motor hat, M-FW02 fan wheel. The hub cup M-FW03 and the clamp
ring M-FW05 are absorbed into the printed wheel (one piece: wheel, hub, cup), because the r4 three-piece clamp needs M2 threads in a
1.5 thick flange and a pressed dia 1.50 bore: neither is sound in PLA.

    python3 fdm/pkg_top.py                         parts, files, printcheck, slicer, then the own check rows (appended to the report)
    python3 fdm/pkg_top.py --only M-T02 --fast      only these part numbers, slicer off (printcheck only)
    python3 fdm/pkg_top.py --checksonly             only the check rows (no files written)
    python3 fdm/pkg_top.py --only M-FW02 --merge    these parts with the slicer; the other parts' rows of the last run are kept

The r4 model is not edited: r4 parameters are overridden IN THIS PROCESS before the r4 builders run (post tops, screw passes,
neck block underside), then geometry is cut and added. Frame of `body`: the r4 lid frame. Hand-over: HANDOVER_top.md.
"""
import math
import os
import sys
from math import ceil, cos, radians, sin, sqrt, tan

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.dirname(HERE)
if P1 not in sys.path:
    sys.path.insert(0, P1)

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from fdm.tools import OUT, RULES, FdmPart, apply_ops, place, run_package  # noqa: E402
from lib import Profile, box, common_volume, compound, cut_all, cylinder, fuse_all, min_distance, polar_xy, ring, sector  # noqa: E402
from params import P, skin_under  # noqa: E402

J = P["r4_joint"]
O, Z = V(0, 0, 0), V(0, 0, 1)
LAYER = RULES["layer"]
CRUSH = RULES["crush"]

# ------------------------------------------------------------------------------------------------ values of this package (assembled frame)
POST_TOP = 30.5        # hat post tops = fan board underside (r4 30.6): on the 0.2 grid from the hat's bed face z 25.5
PIL_TOP = 30.3         # pilasters raised from 28.6 to 0.2 under the fan board: the hard stop where the sponge pads were
BLOCK_Z0 = 27.4        # neck blocks reach down into the trench floor (r4 30.8 over the trench): no bridge with free ends, and 3.8 under the hole
WHEEL_BED = 24.0       # wheel's bed face = back plate top (r4 24.1; plate 0.9): bell seat z 14.8 is then 9.2 over the bed
RECESS_Z = 14.4        # cup floor recess for the bell's raised centre (r4 14.5): 0.4 deep, on the grid
BORE_D = 2.1           # cup bore (r4 1.50 H7): the shaft stub 1.5 + 0.3 a side; the two countersunk M2 screws centre the wheel
INS_D, INS_DEPTH = RULES["insert_M3"]     # 4.1 x 5.8


def override_r4():
    """r4 parameters changed in THIS process only, before the r4 builders run."""
    n, pd, pr, pang, ptop, pdepth = P["hat_posts"]
    P["hat_posts"] = (n, pd, pr, pang, POST_TOP, pdepth)
    pcd, hd, cskd, a0 = P["hat_motor_holes"]
    P["hat_motor_holes"] = (pcd, RULES["hole_M2_clear"], cskd, a0)           # M2 pass dia 2.5 (r4 2.2)
    fb = dict(P["fb"])
    fb["z"] = (POST_TOP, POST_TOP + fb["t"])
    P["fb"] = fb
    nk = dict(J["neck"])
    nk["block_z0"] = BLOCK_Z0
    J["neck"] = nk


# ================================================================================================ designed supports (generic)
def stair_env(under, r0, r1, dr=0.05, win=0.3):
    """Revolved support envelope in PRINT coordinates: from the bed up to one empty layer under the face under(r) (print z), on
    the 0.2 grid. Near a step of the face (more than 0.3 within 0.3 in plan) the lower value is taken (0.3 plan clearance)."""
    n = int(round((r1 - r0) / dr))
    rs = [r0 + i * dr for i in range(n + 1)]
    u = [under(r) for r in rs]
    k = int(round(win / dr))
    tops = []
    for i in range(len(rs)):
        w = u[max(0, i - k):i + k + 1]
        m = min(w)
        ue = m if u[i] - m > 0.3 else u[i]
        tops.append(LAYER * (ceil((ue - 0.1 - STAIR_MARGIN) / LAYER - 1e-9) - 1))
    pts = [(r0, 0.0), (r0, tops[0])]
    for i in range(1, len(rs)):
        if abs(tops[i] - tops[i - 1]) > 1e-6:
            rm = 0.5 * (rs[i] + rs[i - 1])
            pts += [(rm, tops[i - 1]), (rm, tops[i])]
    pts += [(r1, tops[-1]), (r1, 0.0)]
    pr = Profile("support envelope")
    for p in pts:
        pr.pt(*p)
    return pr.revolve()


def grid_web(env, sx, sy, xr, yr, band=0.6, fin=0.5, tooth=1.0, ang=0.0, plain=None):
    """Fins 0.5 thick: x-fins (parallel to x) every sy, y-fins every sx, inside env; toothed tops: in the top band (0.6) each fin
    keeps 1.0 at the crossings and is cut back between them. ang turns the grid about z."""
    x0, x1 = xr
    y0, y1 = yr
    zt = env.BoundingBox().zmax + 1.0
    fins, bars = [], []
    ys = [y0 + i * sy for i in range(int((y1 - y0) / sy) + 1)]
    xs = [x0 + j * sx for j in range(int((x1 - x0) / sx) + 1)]
    for y in ys:
        fins.append(box(x0 - 1, x1 + 1, y - fin / 2, y + fin / 2, -0.01, zt))
        if sy - tooth > 0.3:
            bars.append(box(x0 - 1, x1 + 1, y + fin / 2 + (tooth - fin) / 2, y + sy - fin / 2 - (tooth - fin) / 2, -1, zt))
    for x in xs:
        fins.append(box(x - fin / 2, x + fin / 2, y0 - 1, y1 + 1, -0.01, zt))
        bars.append(box(x + tooth / 2, x + sx - tooth / 2, y0 - 1, y1 + 1, -1, zt))
    F = fuse_all(fins[0], fins[1:])
    B = fuse_all(bars[0], bars[1:])
    if ang:
        F, B = F.rotate(O, Z, ang), B.rotate(O, Z, ang)
    if plain is not None:              # no teeth here (under a sloped face the 0.2 stair already touches along one line a fin)
        B = B.cut(plain)
    low = env.intersect(env.translate(V(0, 0, -band)))
    keep = low.fuse(env.cut(B))
    return F.intersect(keep)


def solids_of(s, vmin=0.5):
    return [x for x in s.Solids() if x.Volume() > vmin]


# ================================================================================================ M-T02 hat
def hat_body():
    import puck_fan
    h = puck_fan.build_hat(0.0)
    body = h.shape
    rf, (zf0, zf1) = P["hat_flange"]
    n, pd, pr, pang, ptop, pdepth = P["hat_posts"]
    cuts = []
    for a in pang:                                       # M3 x 5 (fan board) cut their thread: dia 2.7 through the post and flange
        x, y = polar_xy(pr, a)
        cuts.append(cylinder(RULES["hole_M3_form"] / 2, zf0 - 0.5, ptop + 0.5, x, y))
    cuts.append(cq.Solid.makeCone(P["hat_pocket_r"] + 0.4, P["hat_pocket_r"], 0.4, V(0, 0, zf0), Z))   # 0.4 x 45 at the pocket's bed edge
    body = cut_all(body, cuts)
    ch = cylinder(rf + 1, zf0 - 1, zf0 + 0.4).cut(cq.Solid.makeCone(rf - 0.4, rf + 1.0, 1.4, V(0, 0, zf0), Z))  # 0.4 x 45 on the flange's bed edge (lead-in)
    return body.cut(ch)


HAT_BED = P["hat_flange"][1][0]      # 25.5


def part_hat():
    override_done()
    body = hat_body()
    pb, ops = place(body, [], centre=False)
    zs = 28.3 - HAT_BED                                   # motor seat in print: 2.8
    env = cylinder(P["hat_pocket_r"] - 0.3, 0.0, zs - 0.2)
    web = grid_web(env, 2.5, 1.5, (-14, 14), (-14, 14))     # 1.5 pitch under the seat (functional face)
    rr = P["hat_relief_d"] / 2
    tab = cylinder(rr - 0.3, 0.0, (P["hat_boss"][1] - HAT_BED) + 1.6)     # push-out tab up through the centre hole dia 7
    foot = ring(4.0, 9.0, 0.0, 0.6)
    pcd, hd, cskd, a0 = P["hat_motor_holes"]
    hrings = [ring(hd / 2 + 0.3, hd / 2 + 0.8, 0.0, zs - 0.2).translate(V(*polar_xy(pcd / 2, a0 + 90.0 * i), 0)) for i in range(4)]
    web = fuse_all(web, [tab, foot, ring(rr + 0.3, rr + 0.8, 0.0, zs - 0.2)] + hrings)     # full rings round the centre hole and the screw holes
    sups = solids_of(web)
    return FdmPart("M-T02", "hat", 1, body, pb, ops, supports=sups, replaces=["M-T02"],
                   differs="PLA, flange down on the bed; motor screw passes dia 2.5, the fan board's three M3 x 5 cut their thread in dia 2.7 holes "
                           "through the posts; post tops 30.5 (r4 30.6, on the 0.2 grid); no thermal pad (the board's copper is 0.25 over the boss).",
                   remove="Push the web out of the motor pocket by pressing the round tab in the centre hole from the top.",
                   fasteners=[("BP-59 M2 x 4 countersunk (BUILD.md)", 4, "motor to the hat, heads flush in the countersinks"),
                              ("BP-16 92095A177 M3 x 5 + washer 93475A210", 3, "fan board onto the posts: they cut their thread in dia 2.7")],
                   notes="Room-temperature air only: never on a warm pan, never over a hob. Stop the fan at once if the wheel rubs or does not spin up. "
                         "If the drum top over the motor is too warm to keep a finger on, stop and let it cool (ruling 75). Fan board screws and motor "
                         "screws: turn each in until the head sits and the screw stops turning easily, then stop (ruling 74).")


_OVR = [False]


def override_done():
    if not _OVR[0]:
        override_r4()
        _OVR[0] = True


# ================================================================================================ M-FW02 wheel + M-FW02b shroud (ruling 53)
SEAM_Z = 14.6          # the shroud's inner face (flat, r 29.6 to 40) = the blades' feet: the seam between the two pieces
TEN_R = (31.5, 38.5)   # tenon on each blade's foot, along the blade between these radii (shoulders of the blade foot left at both ends)
TEN_TIP = 13.4         # tenon tip z: 0.6 under the pocket floor
POCKET_Z = 14.0        # floor of the staking pocket in the shroud's outer face (print z 0.6 from the shroud's bed face)
SLOT_GAP = 0.20        # slot = tenon grown 0.20 a side (locating); three crush ribs per slot take it to 0.15 into the tenon
POCKET_GROW = 0.60     # pocket = tenon grown 0.60 a side: room for the melted tip
# ruling 69 (withdraws 66 and what was left of 59): the cup is a plain bore r 14.0 all round (no rib, no tongue, no slit, no window); the flange
# outside the cup and the cup web are as before the tongues. The two M2 x 3 countersunk heads in their dia 4.4 x 90 deg cones centre the wheel.
# ruling 71: the seats go back to r4's height and stay cones: 90 deg from the pass hole dia 2.2 up to dia 3.6 at the floor's outer
# face (z 13.6), so that a head 4.0 stands about 0.4 proud (as r4) and the screw reaches no deeper into the bell than in r4
CSK_D = 3.6            # cup screws' cones dia 3.6 at the face, 90 deg (r4's countersink diameter): the M2 heads still centre on the cone
CSK_PASS_D = 2.2       # pass hole at the cone's small end (z 14.3) through to the recess floor (z 14.4)
M2_CSK_LEN = 3.0       # M2 x 3 countersunk (BP-59), length overall (head included)
BELL_HOLE_DEPTH = 2.0  # the bell face's M2 holes: about 2 deep (est., R6 10 #7; not in bought/motor.py, which draws the bell solid)
ARC_R = (1.2, 1.45, 1.6, 1.75)   # radii round each screw axis where the cone's arc left is measured (cone r 1.1 to 1.8)


def _poly_solid(poly, z0, z1):
    pts = list(poly.simplify(0.01).exterior.coords)[:-1]
    w = cq.Wire.makePolygon([V(x, y, z0) for x, y in pts], close=True)
    return cq.Solid.extrudeLinear(w, [], V(0, 0, z1 - z0))


def blade_angles():
    w = P["wheel"]
    return [i * 360.0 / w["blades"] + 5.0 for i in range(w["blades"])]


def tenon_poly():
    """Plan outline of one tenon (blade at angle 0): the blade's lower outline between TEN_R."""
    import puck_fan
    from shapely.geometry import Point, Polygon
    w = P["wheel"]
    from params import P as PP
    bl = Polygon(puck_fan._blade_outline(w["beta"][1], r_from=PP["up14"]["blade_start_r"]))
    ann = Point(0, 0).buffer(TEN_R[1], 256).difference(Point(0, 0).buffer(TEN_R[0], 256))
    return bl.intersection(ann)


def rib_polys(step):
    """Footprints of the three crush ribs of one slot (blade at angle 0) reaching `step` in from the slot's nominal wall (tenon
    + SLOT_GAP): two on one flank of the blade (at 30 % and 70 % of the tenon), one on the other (at 50 %)."""
    from math import atan2
    from shapely.geometry import Point
    t = tenon_poly()
    band = t.buffer(SLOT_GAP, join_style=2).difference(t.buffer(SLOT_GAP - step, join_style=2))
    pts = []
    for x, y in list(t.exterior.coords)[:-1]:
        r = sqrt(x * x + y * y)
        if TEN_R[0] + 0.6 < r < TEN_R[1] - 0.6:
            pts.append((r, atan2(y, x), x, y))
    fl = {1: [], -1: []}
    for r, th, x, y in pts:
        near = [q[1] for q in pts if abs(q[0] - r) < 0.3]
        fl[1 if th > 0.5 * (min(near) + max(near)) else -1].append((r, x, y))
    out = []
    for side, fr in ((1, (0.30, 0.70)), (-1, (0.50,))):
        for f in fr:
            rr = TEN_R[0] + f * (TEN_R[1] - TEN_R[0])
            r_, x, y = min(fl[side], key=lambda q: abs(q[0] - rr))
            out.append(band.intersection(Point(x, y).buffer(0.45 + SLOT_GAP, 64)))
    return out


def shroud_body():
    """M-FW02b: the r4 shroud ring (lip and bellmouth trim as r4), its inner face flat at z 14.6, with a slot for each blade's
    tenon (three crush ribs) and a staking pocket in its outer face."""
    import puck_fan
    w = P["wheel"]
    body = puck_fan.shroud_profile().revolve()
    body = body.fuse(ring(w["lip_r"][0], w["r"], w["lip_z"][1] - 0.4, SEAM_Z)).intersect(cylinder(w["r"] + 1, 0.0, SEAM_Z))
    t = tenon_poly()
    slot0 = _poly_solid(t.buffer(SLOT_GAP, join_style=1), POCKET_Z - 0.01, SEAM_Z + 0.1)
    pocket0 = _poly_solid(t.buffer(POCKET_GROW, join_style=1), 12.0, POCKET_Z)
    full = [_poly_solid(q, POCKET_Z - 0.02, SEAM_Z - 0.4) for q in rib_polys(SLOT_GAP + CRUSH)]        # full size over print z 0.2 to 0.6
    lead = [_poly_solid(q, SEAM_Z - 0.4, SEAM_Z - 0.2) for q in rib_polys(SLOT_GAP + CRUSH - 0.12)]     # lead-in: one layer 0.12 back; the entry layer has none
    cut0 = slot0
    for r_ in full + lead:
        cut0 = cut0.cut(r_)
    cut0 = cut0.fuse(pocket0)
    cuts = [cut0.rotate(O, Z, a) for a in blade_angles()]
    return cut_all(body, cuts)


def wheel_body():
    """M-FW02: back plate, hub, cup (r4 M-FW03 absorbed) and the eleven blades, each blade's foot with a tenon; no shroud."""
    import puck_fan
    w = P["wheel"]
    wa, _ = puck_fan.build_wheel(w["blades"], w["beta"][1])
    cup, _ = puck_fan.build_cup()
    c = P["cup"]
    body = wa.fuse(cup)
    adds = [ring(c["r_in"] + 0.05, w["back_r"][0] + 0.1, w["hub_ring"][1][0], WHEEL_BED + 0.1)]    # hub disc r 14 to 19.6 solid (fills notches, clamp)
    bl_lo = cq.Wire.makePolygon([V(x, y, 13.0) for x, y in puck_fan._blade_outline(w["beta"][1])], close=True)
    core = cq.Solid.extrudeLinear(bl_lo, [], V(0, 0, 5.0)).intersect(ring(w["lip_r"][0] + 0.05, w["lip_r"][1] + 0.5, SEAM_Z - 0.2, 17.6))
    adds += [core.rotate(O, Z, a) for a in blade_angles()]                                        # blades behind the lip run in to the lip's inner face
    adds.append(ring(w["back_r"][0] - 0.1, w["r"], WHEEL_BED - 1.0, w["back_z"][0] + 0.05))     # back plate 1.0 (inner face z 23.0, on the grid)
    body = fuse_all(body, adds)
    cuts = [box(-50, 50, -50, 50, WHEEL_BED, 30.0)]                                             # back plate top at the bed face z 24.0
    cuts.append(ring(20.0, 45.0, 0.0, SEAM_Z))                                                  # the shroud is the other piece
    cuts.append(cylinder(c["r_in"], c["floor"][1] - 0.01, WHEEL_BED + 1.0))                     # the cup's inside to the top
    cuts.append(cylinder(c["recess"][0] / 2, RECESS_Z, c["floor"][1] + 0.1))                     # recess 0.4 deep (grid)
    cuts.append(cylinder(BORE_D / 2, c["floor"][0] - 0.1, c["floor"][1] + 0.1))
    hcone = (CSK_D - CSK_PASS_D) / 2                                                            # 0.7: cone height (90 deg)
    for x in (-c["bell_screws"] / 2, c["bell_screws"] / 2):                                    # ruling 71: cones dia 3.6 x 90 deg to a pass hole dia 2.2
        cuts.append(cq.Solid.makeCone(CSK_D / 2 + 0.01, CSK_PASS_D / 2, hcone + 0.01, V(x, 0, c["floor"][0] - 0.01), Z))
        cuts.append(cylinder(CSK_PASS_D / 2, c["floor"][0] - 0.1, c["floor"][1] + 0.1, x, 0.0))
    body = cut_all(body, cuts)
    ten =_poly_solid(tenon_poly(), TEN_TIP, SEAM_Z + 0.05)
    body = fuse_all(body, [ten.rotate(O, Z, a) for a in blade_angles()])
    return body


def part_shroud():
    override_done()
    body = shroud_body()
    pb, ops = place(body, [("x", 180)], centre=False)
    return FdmPart("M-FW02b", "fan-shroud", 1, body, pb, ops, supports=[], replaces=["M-FW02"],
                   differs="The wheel's shroud ring printed as its own piece (ruling 53: as one piece it needs a support web in every bay that "
                           "cannot be pulled out). Pressed onto the eleven blade tenons (three crush ribs a slot) and staked with the soldering iron; "
                           "inner face flat at z 14.6 (r4 a 0.2 cone).",
                   notes="Inner face (the flat one) on the bed. Press it onto the wheel's tenons, then melt each tenon's tip into its pocket "
                         "with the soldering iron: nothing may stand above the shroud's outer face.")


def cup_web(tz):
    """The one small web in the cup (print position; tz = the place() lift): fins under the bell seat and the recess, 0.3 in plan from
    the plain bore r 14.0; it pulls straight out of the cup's mouth (ruling 65; no notches since ruling 69)."""
    c = P["cup"]
    seat = tz - c["floor"][1]                           # bell seat in print (9.2)
    rec = tz - RECESS_Z                                 # recess ceiling in print (9.6)
    env = cylinder(c["r_in"] - 0.3, 0.0, seat - 0.2).fuse(cylinder(c["recess"][0] / 2 - 0.3, 0.0, rec - 0.2))
    web = grid_web(env, 2.5, 1.5, (-14, 14), (-14, 14), plain=cylinder(6.5, -5.0, 40.0))
    bar = box(-9.0, 9.0, -0.6, 0.6, 0.0, 3.0).intersect(env)
    rr = c["recess"][0] / 2
    n, hd, pcd = c["vent"]
    vr = [ring(hd / 2 + 0.3, hd / 2 + 0.8, 0.0, seat - 0.2).translate(V(*polar_xy(pcd / 2, 30.0 + 60.0 * i), 0)).mirror("XZ") for i in range(n)]   # C-top-1: whole ring fin round each vent
    web = fuse_all(web, [bar, ring(rr + 0.3, rr + 0.8, 0.0, seat - 0.2), ring(rr - 0.8, rr - 0.3, 0.0, rec - 0.2)] + vr)
    return solids_of(web, 10.0)                         # one web piece


def part_wheel():
    override_done()
    body = wheel_body()
    pb, ops = place(body, [("x", 180)], centre=False)
    sups = cup_web(ops[-1][3])
    return FdmPart("M-FW02", "fan-wheel", 1, body, pb, ops, supports=sups, replaces=["M-FW02", "M-FW03", "M-FW05"],
                   differs="Wheel without its shroud (ruling 53: the shroud is M-FW02b, pressed on and staked); hub and cup in one (the r4 cup M-FW03 and "
                           "clamp ring M-FW05 are absorbed: M2 threads in a 1.5 flange and a pressed dia 1.5 bore are not sound in PLA). Back plate "
                           "z 23.0 to 24.0 (r4 23.1 to 24.1); a tenon on each blade's foot; the cup is a plain bore dia 28.0, loose round the bell by design (0.70 a side to the bell's worst "
                           "dia 26.6); the two M2 x 3 countersunk heads in their 90 deg cones (dia 3.6 at the face, r4's height: heads about 0.4 proud, ruling 71) centre the wheel and hold it (ruling 69; r4 centred it on the shaft in an H7 bore).",
                   remove="Pull the small web out of the cup by its middle bar with flat pliers (it drops out towards the back plate).",
                   fasteners=[("BP-59 M2 x 3 countersunk (BUILD.md)", 2, "through the cup floor into the motor's bell face")],
                   notes="Spins at several thousand rpm: check it runs true before the lid is closed. Room-temperature air only: never on a warm "
                         "pan, never over a hob. Stop the fan at once if the wheel rubs or does not spin up. If the drum top over the motor is too warm "
                         "to keep a finger on, stop and let it cool (ruling 75). The two M2 x 3: turn each in until the head sits and the screw stops "
                         "turning easily, then stop (ruling 74); if a screw stops turning before its head sits, do not force it: stop and report "
                         "(ruling 71). After the first run, check the two wheel screws once.")


# ================================================================================================ main
def main(argv):
    only = None
    if "--only" in argv:
        only = set(argv[argv.index("--only") + 1].split(","))
    fast = "--fast" in argv
    override_done()
    makers = [("M-T02", part_hat), ("M-FW02b", part_shroud), ("M-FW02", part_wheel), ("M-T01", part_top)]
    rc = 0
    if "--checksonly" in argv:                              # C-top-2: the rows on the solids the last run wrote (fdm/out/brep), no rebuild
        bodies = {pn: cq.Shape.importBrep(os.path.join(OUT, "brep", key + ".brep")) for pn, key in BREPS.items()}
    else:
        parts = [mk() for pn, mk in makers if only is None or pn in only]
        if "--below" in argv:                               # extra pictures from below (supports that hide in the print picture)
            import renders_simple as Rs
            os.makedirs(os.path.join(OUT, "png", "top"), exist_ok=True)
            for p in parts:
                its = [(p.print_body, (0.62, 0.64, 0.66, 1.0))] + [(s_, (0.95, 0.55, 0.10, 1.0)) for s_ in p.supports]
                Rs.draw(its, os.path.join(OUT, "png", "top", p.key + "_below.png"), -40, -55, "%s %s from below, print position (orange = designed support)" % (p.pn, p.name),
                        tol=0.03, ang=0.1, light_from=[0.3, -0.4, -0.85])
            return 0
        old_rows, old_rep = None, None
        if "--merge" in argv:                               # keep the other parts' rows and report lines from the last run
            import json
            old_rows = json.load(open(os.path.join(OUT, "top_parts.json")))
            old_rep = open(os.path.join(OUT, "top_report.txt")).read().split("\nown check rows")[0].splitlines()
        rc = run_package("top", parts, slicer=not fast)
        if old_rows is not None:
            rc = merge_report(old_rows, old_rep, [pn for pn, mk in makers])
        if "--nochecks" in argv or only is not None:
            return rc
        bodies = {p.pn: p.body for p in parts}
    R = checks(bodies)
    bad = sum(1 for r in R.rows if " FAILED " in r[:18])
    txt = "\n".join(["", "own check rows (package top, measured on the solids)"] + R.rows + ["own check rows: %d rows, %d FAILED" % (len(R.rows), bad)])
    open(os.path.join(OUT, "top_report.txt"), "a").write(txt + "\n")
    open(os.path.join(OUT, "top_checks.txt"), "w").write(txt + "\n")
    print(txt)
    return rc or (1 if bad else 0)


def merge_report(old_rows, old_lines, order):
    """--merge: the rows of the parts just run replace their rows of the last run; the others are kept (their files in fdm/out are
    those of the last run). Writes fdm/out/top_parts.json and top_report.txt for all parts again; returns 0 or 1."""
    import json
    new_rows = json.load(open(os.path.join(OUT, "top_parts.json")))
    new_lines = open(os.path.join(OUT, "top_report.txt")).read().splitlines()
    by = {r["pn"]: r for r in old_rows}
    by.update({r["pn"]: r for r in new_rows})
    rows = [by[pn] for pn in order if pn in by]

    def blocks(lines):
        out, cur = {}, None
        for ln in lines:
            if ln.startswith("    ") and cur:
                out[cur].append(ln)
            elif ln[:4] in ("M-T0", "M-FW"):
                cur = ln.split("_")[0]
                out[cur] = [ln]
            else:
                cur = None
        return out
    b = blocks(old_lines)
    b.update(blocks(new_lines))
    bad = sum(1 for r in rows if not r["ok"])
    lines = sum([b[pn] for pn in order if pn in b], [])
    lines.append("package top: %d parts, %d FAILED (rows of %s from this run, the others kept from the last run)" % (len(rows), bad, ", ".join(r["pn"] for r in new_rows)))
    json.dump(rows, open(os.path.join(OUT, "top_parts.json"), "w"), indent=1)
    open(os.path.join(OUT, "top_report.txt"), "w").write("\n".join(lines) + "\n")
    print(lines[-1])
    return 1 if bad else 0


BREPS = {"M-T02": "M-T02_hat", "M-FW02b": "M-FW02b_fan-shroud", "M-FW02": "M-FW02_fan-wheel", "M-T01": "M-T01_drum-top"}


# ================================================================================================ M-T01 drum top
TOP_BED = J["col"]["split_z"]            # 17.0: the column ends are the bed face
RIB_N, RIB_W = 3, 0.8
SECTORS = 12
PIL_R0 = 24.5          # raised pilasters' inner face (r4 pilaster r 24.2): 0.5 to the fan board's underside parts (r 24.0)
EAR_R = 8.0            # ruling 55: one-layer bed ears dia 16 round the four column ends, cut off after printing
CORRIDOR_RINGS = (34.0, 44.0, 48.0, 54.0)   # plain ring fins that break long bridge lines over the teeth
COL_KEEP = 0.35        # web to the round columns (0.30 + facets: C-top-7 b)
STAIR_MARGIN = 0.0     # C-top-7 a: a margin of 0.02 here left two empty layers in a band r 50.3 to 51.4 that the slicer bridged along the ring (16.2 mm): not used


def top_body():
    import puck_top
    from bought import fasteners as F  # noqa: F401
    body, _ = puck_top.build_top()
    r_open = P["hat_skin_hole"][0] / 2                                   # 26.2
    rf, (zf0, zf1) = P["hat_flange"]                                     # 25.9, 25.5..27.0
    cuts, adds = [], []
    # the r4 ribs and key in the opening are replaced (PLA crush ribs, key with a 45 deg underside)
    cuts.append(ring(r_open - 1.2, r_open + 0.01, zf0 - 1.0, zf1 - 0.01))
    body = cut_all(body, cuts)
    cuts = []
    zr0 = 25.56                                                          # relief face = the opening's lower edge
    tip = rf - CRUSH                                                     # rib tip r 25.75: 0.15 into the hat flange
    lead = (r_open - tip) / tan(radians(30.0))                           # 30 deg lead-in from below
    for a in (0.0, 120.0, 240.0):
        w = cq.Wire.makePolygon([V(r_open + 0.05, 0, zr0), V(r_open + 0.05, 0, zf1), V(tip, 0, zf1), V(tip, 0, zr0 + lead), V(r_open - 0.01, 0, zr0)], close=True)
        rib = cq.Solid.extrudeLinear(w, [], V(0, RIB_W, 0)).translate(V(0, -RIB_W / 2, 0)).rotate(O, Z, a)
        adds.append(rib)
    kw, kp, ka = P["hat_key"]                                            # key 3.0 wide, 1.0 proud, at 180 deg; 45 deg underside
    w = cq.Wire.makePolygon([V(r_open + 0.05, 0, zr0), V(r_open + 0.05, 0, zf1), V(r_open - kp, 0, zf1), V(r_open - kp, 0, zr0 + kp)], close=True)
    adds.append(cq.Solid.extrudeLinear(w, [], V(0, kw, 0)).translate(V(0, -kw / 2, 0)).rotate(O, Z, ka))
    # pilasters raised to 0.2 under the fan board (hard stop where the sponge pads were)
    angs, dl, (pr0, pr1), (pz0, pz1), _ = P["pilasters"]
    for a in angs:
        adds.append(sector(PIL_R0, pr1 + 0.05, pz1 - 0.05, PIL_TOP, a, dl))     # raised part's inner face r 24.5: 0.5 from the board's parts (C-top-5)
    # the hollow over the seam lip (r 55.87 to 59.0) filled: no closed pocket to support
    rfl = P["seam_floor_r"]
    fill = Profile("fill").pt(rfl, 21.3).pt(59.05, 23.25).pt(59.05, 25.2).pt(rfl, 25.2).revolve()
    adds.append(fill)
    body = fuse_all(body, adds)
    # C-top-5: the r4 pilaster's inner top corner (r 24.2, z 28.6) comes 0.25 to the board's parts (r 24.0 from z 28.75, the board
    # 0.1 lower): its inner face goes to r 24.5 from z 28.4 up as well (0.61 then); the stop face z 27.0 is untouched
    cuts += [sector(pr0 - 0.2, PIL_R0, 28.4, PIL_TOP + 0.1, a, dl + 1.0) for a in angs]
    # M3 inserts: dia 4.1 x 5.8 with a 0.5 x 45 lead-in, in the four column ends and the neck's four blocks
    c = J["col"]
    for ang in c["angles"]:
        x, y = polar_xy(c["r"], ang)
        cuts.append(cylinder(INS_D / 2, TOP_BED - 0.5, TOP_BED + INS_DEPTH, x, y))
        cuts.append(cq.Solid.makeCone(INS_D / 2 + 0.5 + 0.5, INS_D / 2, 1.0, V(x, y, TOP_BED - 0.5), Z))
    zt = J["neck"]["top_z"]
    for x, y in P["collar_nuts"][0]:
        cuts.append(cylinder(INS_D / 2, zt - INS_DEPTH, zt + 0.5, x, y))
        cuts.append(cq.Solid.makeCone(INS_D / 2, INS_D / 2 + 1.0, 1.0, V(x, y, zt - 0.5), Z))
    return cut_all(body, cuts)


def top_under(r):
    """Underside of the drum top in print coordinates (z - 17.0) at radius r (between the opening and the lip)."""
    R, K30 = P["drum_r"], tan(radians(P["seam_deg"]))
    zu = P["seam_face_z"][1]
    rfl = P["seam_floor_r"]
    if r < 40.8:
        z = 25.56
    elif r < rfl:
        z = skin_under(r)
    else:
        z = zu - (R - r) * K30
    return z - TOP_BED


def contour_radii(r0, r1, dr=0.02):
    """Radii where the skin's underside (print z) crosses a layer's mid-plane: there a new layer of the skin begins (its inner
    edge hangs over the web unless a whole fin runs under it)."""
    out, prev = [], None
    r = r0
    while r <= r1:
        k = int((top_under(r) - 0.1) // LAYER)
        if prev is not None and k != prev:
            if not out or r - out[-1] > 0.6:
                out.append(r)
        prev, r = k, r + dr
    return out


def ring_fins(rcs, r_out):
    """A whole ring fin 0.5 just outside each contour (the side where the new layer lies)."""
    # and plain rings that cut the corridors between the teeth (the slicer's bridge lines over them: C-top-1, ruling 19): with the
    # radial fins every 15 deg no cell of plain fins is more than about 4 x 13.4 across
    return [ring(rc + 0.05, rc + 0.55, -2.0, 40.0) for rc in rcs] + [ring(r_ - 0.25, r_ + 0.25, -2.0, 40.0) for r_ in CORRIDOR_RINGS]


def part_top():
    override_done()
    body = top_body()
    pb, ops = place(body, [], centre=False)
    c = J["col"]
    r_in, r_out = P["hat_skin_hole"][0] / 2 + 0.3, 61.2
    env = stair_env(top_under, r_in, r_out)
    keep = [cylinder(c["head_d"] / 2 + COL_KEEP, -1, 30, *polar_xy(c["r"], a)) for a in c["angles"]]
    keep += [cylinder(EAR_R + 0.3, -1, 2 * LAYER, *polar_xy(c["r"], a)) for a in c["angles"]]     # 0.3 from the ears; above them the web stands on-gap (ruling 14)
    env = cut_all(env, keep)
    rcs = contour_radii(r_in, P["seam_floor_r"] - 0.3)
    cfins = ring_fins(rcs, r_out)
    sups = []
    for k in range(SECTORS):
        a0 = 360.0 / SECTORS * k
        reg = sector(0, 70, -1, 30, a0 + 15.0, 360.0 / SECTORS - 2 * math.degrees(0.2 / 30.0))   # gap 0.4 at r 30 between pieces
        envk = env.intersect(reg)
        bb = envk.BoundingBox()
        colx = [polar_xy(c["r"], a) for a in c["angles"]]
        plain = fuse_all(ring(P["seam_floor_r"] - 0.3, 70.0, -2.0, 40.0), [ring(0.0, r_in + 1.5, -2.0, 40.0)] + [cylinder(c["head_d"] / 2 + 2.0, -2.0, 40.0, x, y) for x, y in colx])
        piece = grid_web(envk, 2.5, 2.5, (bb.xmin - 1.3, bb.xmax + 1.3), (bb.ymin - 1.3, bb.ymax + 1.3), plain=plain)
        wedge = envk.intersect(ring(P["seam_floor_r"] + 0.25, 70.0, -2.0, 40.0))   # under the 30 deg seam roof: a solid stair (fins alone leave each layer's strip free between them)
        cring = [envk.intersect(ring(c["head_d"] / 2 + COL_KEEP, c["head_d"] / 2 + COL_KEEP + 0.5, -2.0, 40.0).translate(V(x, y, 0))) for x, y in colx]
        cring += [envk.intersect(f_) for f_ in cfins]                     # whole ring fins where a layer of the skin begins (C-top-1 ledges, slicer line)   # whole ring fin round each column
        piece = fuse_all(piece, [wedge, envk.intersect(ring(r_in, r_in + 0.5, -2.0, 40.0))] + [x for x in cring if x.Volume() > 0.01])   # a whole ring fin under the opening's edge (no free edge)
        edges = []
        for s_ in (-1, 1):                                               # an edge fin along each cut, just inside it, so the cut is no corridor
            aa = a0 + 15.0 + s_ * (180.0 / SECTORS)
            e = box(r_in - 1, r_out + 1, -0.25, 0.25, -0.01, 30).translate(V(0, -s_ * 0.6, 0)).rotate(O, Z, aa)
            edges.append(e.intersect(envk))
        edges.append(box(r_in - 1, r_out + 1, -0.25, 0.25, -0.01, 30).rotate(O, Z, a0 + 15.0).intersect(envk))   # a plain radial fin mid-sector (bridge lines)
        grip = box(30.0, 45.0, -0.6, 0.6, 0.0, 3.0).rotate(O, Z, a0 + 15.0).intersect(envk)
        pc = fuse_all(piece, [x for x in edges if x.Volume() > 0.01] + [grip])
        sups += solids_of(pc)
    ears = []
    for a in c["angles"]:
        x, y = polar_xy(c["r"], a)
        ch = c["split_chamfer"]                                             # the column end's 45 deg chamfer: r = head r - ch + z (print)
        r0_ = c["head_d"] / 2 - ch + 0.03
        cone = cq.Solid.makeCone(r0_ - 0.01, r0_ + 0.5 - 0.01, 0.5, V(x, y, -0.01), Z)
        ears.append(ring(r0_ - 1.0, EAR_R, 0.0, LAYER).translate(V(x, y, 0)).cut(cone))   # 0.03 off the chamfer: a closed mesh of its own; the slicer's closing radius joins the two
    sups += ears
    # pilasters: a small comb under each (their undersides are the hat's stop: fins 1.5 pitch)
    angs, dl, (pr0, pr1), (pz0, pz1), _ = P["pilasters"]
    for a in angs:
        envp = sector(pr0, P["hat_skin_hole"][0] / 2 - 0.3, 0.0, pz0 - TOP_BED - 0.2, a, dl)
        cmb = grid_web(envp, 1.5, 1.5, (-30, 30), (-30, 30), ang=a)
        foot = sector(pr0 - 5.0, P["hat_skin_hole"][0] / 2 - 0.3, 0.0, 0.6, a, dl)
        sups += solids_of(fuse_all(cmb, [foot]))
    return FdmPart("M-T01", "drum-top", 1, body, pb, ops, supports=sups, replaces=["M-T01", "BP-42"],
                   differs="PLA, printed right way up on its four column ends (the crown, neck and LOCK are top layers). The hollow over the seam "
                           "lip (r 55.9-59.0) is filled; M3 insert holes dia 4.1 x 5.8 with lead-ins; neck blocks solid to the trench floor; three PLA "
                           "crush ribs (0.15) and a key with a 45 deg underside in the opening; pilasters raised to z 30.3 as the hard stop where "
                           "the sponge pads were (pads left out).",
                   remove="Lift the part off the bed, turn it over, cut the four thin bed ears off the column ends with a knife (keep the blade flat on "
                          "the column end), then lift each of the twelve web sectors out by its grip bar (flat pliers), then the four small combs under the pilasters.",
                   fasteners=[("BP-70 94459A130 M3 heat-set insert (BUILD.md 5g)", 8, "4 in the column ends, 4 in the neck top, flush")],
                   notes="Held on the bed by the four column ends and their one-layer ears (dia 16); clean bed, glue stick; the web stands on the bed beside them. "
                         "Set the eight inserts with the soldering iron, flush, after the web is out.")


# ================================================================================================ check rows
class Rows:
    def __init__(self):
        self.rows = []

    def add(self, rid, what, value, limit, ok, note=""):
        v = ("%.3f" % value) if isinstance(value, float) else str(value)
        self.rows.append("%-10s %-6s %-96s %-14s limit %s%s" % (rid, "ok" if ok else "FAILED", what, v, limit, ("  [" + note + "]") if note else ""))
        return ok


def checks(by):
    """Fits, clearances, motion (wheel turned in steps), PLA stress: measured on the solids (assembled frame)."""
    import puck_fan
    import boards
    from r4_checks_joint import probe_r, probe_z
    from bought import motor as BM
    from bought import fasteners as F  # noqa: F401
    from fits import M2
    R = Rows()
    hat = by.get("M-T02") or hat_body()
    wheel = by.get("M-FW02") or wheel_body()
    top = by.get("M-T01") or top_body()
    shroud = by.get("M-FW02b") or shroud_body()
    wheel_only = wheel
    wheel = compound([wheel_only, shroud])                  # the fan as assembled: wheel + shroud (staked)
    zs = puck_fan.seat_z(0.0)
    mot = BM.motor("BP-50", worst=True).translate(V(0, 0, zs))
    board = boards.fan_board_envelope()
    ld_path = os.path.join(OUT, "brep", "M-FW01_lower-drum.brep")
    ld = cq.Shape.importBrep(ld_path) if os.path.exists(ld_path) else None
    # ---- hat in the drum top
    op = probe_r(top, 26.3, 60.0, 20.0, 30.0)
    r_open = op[0][0] if op else -1
    R.add("T-F01", "drum top opening radius at z 26.3, 60 deg (between ribs), hat flange r 25.9: gap a side", r_open - 25.9, "0.20 to 0.35 (locating / free)", 0.19 <= r_open - 25.9 <= 0.36, "opening r %.2f" % r_open)
    rb = probe_r(top, 26.8, 0.0, 20.0, 30.0)
    tip = rb[0][0] if rb else -1
    R.add("T-F02", "crush rib tip radius at z 26.8 (0 deg): interference into the flange r 25.9", 25.9 - tip, "0.15 (crush rib class)", abs(25.9 - tip - CRUSH) < 0.02)
    ov = common_volume(hat, top)
    R.add("T-F03", "hat against the drum top: overlap (only the three crush ribs: 3 x 0.8 wide x 0.15 x about 1.4 tall)", ov, "< 0.6 mm3 (ribs only)", ov < 0.6)
    pz = probe_z(top, 25.0, P["pilasters"][0][0], 20.0, 40.0)
    pil = [iv for iv in pz if iv[1] > 27.5]
    R.add("T-F04", "pilaster underside (the hat's stop) z, at r 25.0, 34 deg; hat flange top 27.0", pil[0][0] if pil else -1, "27.00 (contact)", bool(pil) and abs(pil[0][0] - 27.0) < 0.02)
    R.add("T-F05", "pilaster top z (hard stop where the sponge pads were) under the fan board's underside z %.1f" % POST_TOP, pil[0][1] if pil else -1, "0.2 under the board", bool(pil) and abs(POST_TOP - pil[0][1] - 0.2) < 0.02)
    db = min_distance(board, top)
    R.add("T-F06", "fan board (envelope, underside parts included) to the drum top: least distance", db, "0.20 or more", db >= 0.19)
    dbh = min_distance(board, hat.cut(cylinder(4.0, 30.0, 31.0, *polar_xy(21.0, 15.0))).cut(cylinder(4.0, 30.0, 31.0, *polar_xy(21.0, 135.0))).cut(cylinder(4.0, 30.0, 31.0, *polar_xy(21.0, 255.0))))
    R.add("T-F07", "fan board to the hat away from the three posts (boss top under the copper, no pad)", dbh, "0.20 or more", dbh >= 0.19)
    n_, pd_, pr_, pang_, ptop_, _ = P["hat_posts"]
    pt = probe_z(hat, pr_ + RULES["hole_M3_form"] / 2 + 0.45, pang_[0], 20.0, 40.0)            # C-top-8: beside the dia 2.7 hole, in the post's wall
    R.add("T-F08", "hat post top z (fan board seat), probed 0.45 beside the post's hole", pt[-1][1] if pt else -1, "%.2f" % POST_TOP, bool(pt) and abs(pt[-1][1] - POST_TOP) < 0.02)
    # ---- motor
    om = common_volume(mot, hat)
    R.add("T-M01", "motor (worst bell dia 26.6, stub 4.2) against the hat: overlap", om, "0.00", om < 0.01)
    rp = probe_r(hat, 26.5, 90.0, 0.0, 30.0)
    R.add("T-M02", "motor pocket radius (bell r 13.3 worst): gap a side", (rp[0][0] if rp else -1) - 13.3, "0.30 or more (bought part)", bool(rp) and rp[0][0] - 13.3 >= 0.29)
    sz = probe_z(hat, 8.0, 90.0, 20.0, 40.0)
    R.add("T-M03", "motor seat (pocket ceiling) z at r 8, 90 deg", sz[0][0] if sz else -1, "%.2f (motor top face)" % zs, bool(sz) and abs(sz[0][0] - zs) < 0.02)
    # ---- ruling 69: the cup is a plain bore r 14.0 all round; the two countersunk M2 x 3 centre the wheel
    ov_w, ov_s = common_volume(mot, wheel_only), common_volume(mot, shroud)
    R.add("T-M04", "motor (BP-50 worst: bell dia 26.6, stub 4.2) against the wheel / against the shroud: overlap (ruling 69: none anywhere)", "%.3f / %.3f" % (ov_w, ov_s),
          "0.000 / 0.000", ov_w < 0.001 and ov_s < 0.001, "mm3")
    c = P["cup"]
    cupz = wheel_only.intersect(ring(12.5, 20.5, c["floor"][1] + 0.05, WHEEL_BED - 0.05))      # the cup and its flange only (cheap probes)
    bore, outer = {}, {}
    for zz in (15.0, 17.0, 20.0, 22.5):
        for a in range(0, 360, 30):
            iv = probe_r(cupz, zz, float(a), 0.0, 20.5)
            bore[(zz, a)] = iv[0][0] if iv else -1.0
            if zz in (17.0, 21.5, 22.5):
                outer[(zz, a)] = iv[-1][1] if iv else -1.0
    rmin, rmax = min(bore.values()), max(bore.values())
    R.add("T-M05", "cup bore radius, 12 angles (every 30 deg) x z 15 / 17 / 20 / 22.5: least / largest; gap a side to the bell's worst r 13.30",
          "%.3f / %.3f; %.3f" % (rmin, rmax, rmin - 13.3), "r 14.00 all round (plain bore); gap 0.70 (0.30 or more)", rmax - rmin < 0.01 and abs(rmin - 14.0) < 0.01 and rmin - 13.3 >= 0.29)
    flg = [iv for iv in [probe_r(cupz, 21.5, float(a), 0.0, 20.5) for a in (30.0, 90.0, 210.0, 330.0)]]
    fl = ["%.2f-%.2f" % (v[0][0], v[-1][1]) if v else "none" for v in flg]
    ok_fl = all(v and len(v) == 1 and abs(v[0][0] - 14.0) < 0.01 and abs(v[-1][1] - flg[0][-1][1]) < 0.01 for v in flg)
    wall = sorted(set("%.2f" % v for v in outer.values()))
    R.add("T-M12", "cup wall and flange whole all round (ruling 69: no slit, no window, flange put back): solid r at z 21.5 at 30 / 90 / 210 / 330 deg (the old tongue places); wall outer r at z 17 and 22.5, 12 angles",
          "%s; wall %s" % (" / ".join(fl), ", ".join(wall)), "one solid band from r 14.00, the same at every angle", ok_fl and len(wall) <= 2)
    # the cup web (ruling 65, no notches since ruling 69): pulls straight out of the cup's mouth
    pbw, opw = place(wheel_only, [("x", 180)], centre=False)
    tzw = opw[-1][3]
    web = cup_web(tzw)
    seat_p = tzw - c["floor"][1]
    inb = pbw.intersect(cylinder(c["r_in"] - 0.001, -1.0, seat_p - 0.01)).Volume()
    wout = sum(w_.intersect(ring(c["r_in"] - 0.30 + 0.005, 30.0, -1.0, 30.0)).Volume() for w_ in web)
    R.add("T-M13", "cup web (%d piece, %.0f mm3, print position): part material inside the bore between mouth and seat / web material outside r %.2f (0.30 from the bore)" % (len(web), sum(w_.Volume() for w_ in web), c["r_in"] - 0.30),
          "%.3f / %.3f mm3" % (inb, wout), "0.000 / 0.000; one piece (straight pull-out path)", inb < 0.001 and wout < 0.001 and len(web) == 1)
    # each countersunk head's seat: the 90 deg cone between the hole and dia 4.4, measured on the solid round each screw axis
    xs_ = (-c["bell_screws"] / 2, c["bell_screws"] / 2)
    z_face = c["floor"][0]
    seat = {}
    for xs in xs_:
        loc = wheel_only.intersect(cylinder(3.2, z_face - 0.2, c["floor"][1] + 0.2, xs, 0.0)).translate(V(-xs, 0, 0))   # screw axis on z
        out_dir = 0.0 if xs > 0 else 180.0                       # away from the shaft hole

        def zlow(rho, th):
            iv = probe_z(loc, rho, th, z_face - 0.5, c["floor"][1] + 0.5)
            return iv[0][0] if iv else None
        zf_m = zlow(2.8, out_dir)                                 # the floor's outer face beside the cone
        band = []
        for i in range(0, 61):
            rho = 1.0 + 0.02 * i
            zl = zlow(rho, out_dir)
            if zl is not None and abs(zl - (zf_m + CSK_D / 2 - rho)) < 0.03:
                band.append(rho)
        arcs = {}
        for rho in ARC_R:
            ok_n = 0
            for k in range(72):
                zl = zlow(rho, 5.0 * k)
                if zl is not None and abs(zl - (zf_m + CSK_D / 2 - rho)) < 0.03:
                    ok_n += 1
            arcs[rho] = 5.0 * ok_n
        seat[xs] = (zf_m, min(band) if band else -1.0, max(band) if band else -1.0, arcs)
    worst_arc = min(min(v[3].values()) for v in seat.values())
    txt = []
    for xs in xs_:
        zf_m, b0, b1, arcs = seat[xs]
        txt.append("x %+.1f: cone r %.2f to %.2f (radial %.2f, %.2f along the cone; heads dia 4.0 and 3.8 both bear on all of it, their cone reaches r 2.00 / 1.90)" % (
            xs, b0, b1, b1 - b0, (b1 - b0) * sqrt(2.0)) + "; arc left at r %s: %s deg" % (" / ".join("%.2f" % r_ for r_ in ARC_R), " / ".join("%.0f" % arcs[r_] for r_ in ARC_R)))
    # the pass holes and the shaft hole: the material left between them at z 14.35 (above the cones' small end z 14.3), on the x axis
    web_pass = []
    for xs in xs_:
        iv = probe_r(wheel_only.intersect(cylinder(4.0, c["floor"][0] - 0.2, c["floor"][1] + 0.2)), z_face + (CSK_D - CSK_PASS_D) / 2 + 0.05, 0.0 if xs > 0 else 180.0, 0.0, 4.0)
        web_pass.append((iv[0][0], iv[0][1]) if iv else (-1.0, -1.0))
    R.add("T-M14", "countersunk heads' seats (ruling 71: 90 deg cones dia %.1f at the face to the pass hole dia %.1f; the shaft hole dia %.1f takes a piece of the cone's outer part): %s; "
          "between pass hole and shaft hole at z %.2f, solid from r %s (the pass holes do NOT merge with the shaft hole, the cones do above r %.2f)" % (
              CSK_D, CSK_PASS_D, BORE_D, " | ".join(txt), z_face + (CSK_D - CSK_PASS_D) / 2 + 0.05, " / ".join("%.2f to %.2f" % w_ for w_ in web_pass), c["bell_screws"] / 2 - BORE_D / 2),
          "%.0f deg" % worst_arc, "band 0.60 or more radial (ruling 71: about 0.7); 270 deg or more of arc left at every radius", min(v[2] - v[1] for v in seat.values()) >= 0.60 and worst_arc >= 270.0)
    # the screw's stack: head top against the floor's outer face, thread in the bell, tip not on the hole's bottom
    zb = probe_z(mot, 2.5, 0.0, 0.0, 40.0)
    z_bell = zb[0][0] if zb else -1.0                                       # bell face (the motor solid's underside beside the shaft)
    stack = []
    z_seat = {}
    for hd_try in (4.0, 3.8):
        zc = seat[xs_[1]][0] + CSK_D / 2 - hd_try / 2                       # where the cone has the head's diameter: the band's lower edge
        htop = zc - 0.2                                                     # head band 0.2 (M2 x 3: head 4.0 x 1.2, cone 1.0)
        tip = htop + M2_CSK_LEN
        eng = tip - z_bell
        z_seat[hd_try] = htop
        stack.append((hd_try, seat[xs_[1]][0] - htop, eng, BELL_HOLE_DEPTH - eng))
    scr = compound([M2.screw_solid("csk", M2_CSK_LEN, x, 0.0, z_seat[4.0], up=True) for x in xs_])     # head 4.0 seated
    ov_sw = common_volume(scr, wheel_only)
    R.add("T-M15", "M2 x 3 countersunk (BP-59; fits.M2 head 4.0 x 1.2, listing 3.8 to 4.0) in the cup floor (outer face z %.2f, cones dia %.1f), bell face z %.2f (motor solid): head 4.0 / 3.8: head proud of the face / thread in the bell / tip to the hole bottom (depth %.1f est., R6 10 #7); screws 4.0 against the wheel: overlap" % (
        seat[xs_[1]][0], CSK_D, z_bell, BELL_HOLE_DEPTH),
          " | ".join("%.1f: %.2f / %.2f / %.2f" % s_ for s_ in stack) + "; %.3f mm3" % ov_sw,
          "0.20 to 0.45 proud (ruling 71: about 0.4, as r4) / 1.20 or more (3 threads) / 0.50 or more (ruling 71); overlap 0.000",
          all(0.2 <= s_[1] <= 0.45 and s_[2] >= 1.2 and s_[3] >= 0.5 - 1e-6 for s_ in stack) and ov_sw < 0.01)
    # ruling 71: the proud heads against the printed parts below the wheel (fdm/out/brep), as swept by the turning wheel: a ring round the
    # axis from r (screw r - 2.0) to (screw r + 2.0), from the lowest head top (head 4.0) to the floor's outer face
    hz0 = min(z_seat.values())
    sweep = ring(c["bell_screws"] / 2 - 2.0, c["bell_screws"] / 2 + 2.0, hz0, seat[xs_[1]][0])
    below = []
    probe_box = box(-8.0, 8.0, -8.0, 8.0, hz0 - 15.0, hz0 + 0.01)
    for fn in sorted(os.listdir(os.path.join(OUT, "brep"))):
        if not fn.endswith(".brep") or fn.split("_")[0] in BREPS or fn.startswith(("M-X", "M-G", "M-D01_dome-test", "M-D02_seat-ring_for")):
            continue
        sh = cq.Shape.importBrep(os.path.join(OUT, "brep", fn))
        bb = sh.BoundingBox()
        if bb.zmax < hz0 - 15.0 or bb.zmin > hz0 or bb.xmin > 8.0 or bb.xmax < -8.0 or bb.ymin > 8.0 or bb.ymax < -8.0:
            continue
        if sh.intersect(probe_box).Volume() < 1e-6:
            continue
        below.append((min_distance(sweep, sh), fn[:-5], sh.intersect(probe_box).BoundingBox().zmax))
    below.sort()
    d_sc = min_distance(scr, ld) if ld is not None else -1.0
    R.add("T-M16", "proud heads (ruling 71; head 4.0 top z %.2f, swept round the axis r %.1f to %.1f) against the printed parts below the wheel within r 8 (fdm/out/brep): least distance (part, its top z there)%s; the two screws as placed to the lower drum %.2f" % (
        hz0, c["bell_screws"] / 2 - 2.0, c["bell_screws"] / 2 + 2.0, "".join("; %s %.2f (top z %.2f)" % (n_, d_, zt_) for d_, n_, zt_ in below[1:4]), d_sc),
          ("%.2f (%s, top z %.2f)" % below[0]) if below else "no part below",
          "0.60 or more (spins; both parts +-0.15)", (not below) or below[0][0] >= 0.6)
    m_fan = (wheel_only.Volume() + shroud.Volume()) * 1.24e-6
    f_ub = m_fan * 0.10e-3 * (8000 * 2 * math.pi / 60.0) ** 2
    R.add("T-S07", "unbalance force at 8000 rpm, fan (wheel + shroud, %.1f g PLA est.) 0.10 off centre (ruling 69): F = m e w^2, w = 8000 x 2 pi / 60 = 838 1/s (est.)" % (m_fan * 1000), f_ub, "stated (est.)", True, "N")
    # ---- wheel turned in steps: clearances
    w = P["wheel"]
    dmin = {}
    for k in range(4):
        wk = wheel.rotate(O, Z, k * 360.0 / w["blades"] / 4)
        for nm, other in (("drum top", top), ("hat", hat), ("lower drum", ld)):
            if other is None:
                continue
            d = min_distance(wk, other)
            dmin[nm] = min(dmin.get(nm, 99.0), d)
    R.add("T-W01", "wheel to the drum top, least distance over 4 steps of a quarter blade pitch", dmin["drum top"], "1.00 or more (r4 1.46)", dmin["drum top"] >= 1.0)
    R.add("T-W02", "wheel to the hat, least distance over 4 steps", dmin["hat"], "1.00 or more", dmin["hat"] >= 1.0)
    if ld is not None:
        R.add("T-W03", "wheel + shroud (tenon tips not yet staked) to the PRINTED lower drum M-FW01 (fdm/out/brep), least over 4 steps", dmin["lower drum"], "0.60 or more (spins; both parts +-0.15)", dmin["lower drum"] >= 0.6)
    else:
        R.add("T-W03", "wheel to the printed lower drum: brep not found", -1.0, "measured", False)
    # air path: open area of the wheel's exit (cylinder r 39.5) against r4
    wa, _ = puck_fan.build_wheel(w["blades"], w["beta"][1])

    def exit_open(sh):
        shell = ring(39.4, 39.6, 14.6, w["back_z"][0])
        return (shell.Volume() - shell.intersect(sh).Volume()) / 0.2
    a4, a5 = exit_open(wa), exit_open(wheel)
    R.add("T-W04", "wheel exit open area at r 39.5 between shroud and back plate, printed / r4 (ruling 11)", a5 / a4, "0.95 or more", a5 / a4 >= 0.95, "%.0f / %.0f mm2" % (a5, a4))
    # ---- neck top (head's master face) and inserts
    c = J["col"]
    nb = top.BoundingBox()
    R.add("T-N01", "drum top highest point z (neck top, head's seat)", nb.zmax, "37.00", abs(nb.zmax - 37.0) < 0.01)
    nr = probe_r(top, 36.0, 60.0, 30.0, 40.0)
    R.add("T-N02", "neck outer radius at z 36.0", nr[-1][1] if nr else -1, "35.20", bool(nr) and abs(nr[-1][1] - 35.2) < 0.02)
    hz = probe_z(top, sqrt(16.0 ** 2 + 26.5 ** 2) + 1.2, math.degrees(math.atan2(26.5, 16.0)), 25.0, 40.0)
    hz = [iv for iv in hz if iv[1] > 30.0]
    R.add("T-N03", "neck insert hole: block material under the hole floor (z 31.2), 1.2 off the hole axis: block underside z", hz[0][0] if hz else -1, "27.60 or lower (solid to the trench floor)", bool(hz) and hz[0][0] <= 27.61)
    ins = probe_r_xy(top, 16.0, 26.5, 34.0)
    R.add("T-N04", "neck insert hole radius at z 34 (rule dia 4.1)", ins, "2.05", abs(ins - 2.05) < 0.02)
    cx, cy = polar_xy(c["r"], c["angles"][0])
    ci = probe_r_xy(top, cx, cy, 20.0)
    R.add("T-N05", "column insert hole radius at z 20 (rule dia 4.1, depth 5.8 to z 22.8)", ci, "2.05", abs(ci - 2.05) < 0.02)
    zl = [iv for iv in probe_z(top, c["r"] + 1.9, c["angles"][0], 15.0, 30.0)]
    R.add("T-N06", "column: insert hole floor z (1.9 off the axis, outside the dia 3.4 tip room)", zl[0][0] if zl else -1, "22.80", bool(zl) and abs(zl[0][0] - 22.8) < 0.02)
    lead_r = probe_r_xy(top, 16.0, 26.5, 36.95)
    R.add("T-N07", "neck insert hole lead-in radius 0.05 under the neck top (0.5 x 45: r4 hole r 2.00 at the face; head package adapts, it only widens)", lead_r, "2.50", abs(lead_r - 2.50) < 0.03)
    # ---- bed hold (ruling 55) and pilasters against the board's parts (C-top-5)
    a_col = top.intersect(box(-70, 70, -70, 70, TOP_BED, TOP_BED + LAYER)).Volume() / LAYER
    civ = probe_r(top, TOP_BED + 0.1, c["angles"][0], c["r"], c["r"] + 6.0)
    r_co = (civ[0][1] - c["r"]) if civ else -1.0
    a_ear = len(c["angles"]) * math.pi * (EAR_R ** 2 - r_co ** 2)
    R.add("T-B01", "drum top's own first layer: four column ends %.0f mm2 + four ears dia %.0f round columns r %.2f (%.0f mm2)" % (a_col, 2 * EAR_R, r_co, a_ear), a_col + a_ear,
          "600 mm2 or more (ruling 55)", a_col + a_ear >= 600.0, "mm2")
    a_h = hat.intersect(box(-70, 70, -70, 70, HAT_BED, HAT_BED + LAYER)).Volume() / LAYER
    a_w = wheel_only.intersect(box(-70, 70, -70, 70, WHEEL_BED - LAYER, WHEEL_BED)).Volume() / LAYER
    a_s = shroud.intersect(box(-70, 70, -70, 70, SEAM_Z - LAYER, SEAM_Z)).Volume() / LAYER
    R.add("T-B02", "own first layer of the hat / wheel / shroud (supports not counted; C-top-8)", "%.0f / %.0f / %.0f" % (a_h, a_w, a_s), "stated", min(a_h, a_w, a_s) > 500, "mm2")
    bl = board.intersect(cylinder(PIL_R0 - 0.05, 28.0, POST_TOP - 0.02))
    dpl = min_distance(bl, top) if bl.Volume() > 0 else -1.0
    R.add("T-F09", "fan board's underside parts (below z 30.5, inside r 24.45) to the drum top (pilasters' inner face r %.1f from z 28.4 up): least distance" % PIL_R0, dpl, "0.30 or more (bought part)", dpl >= 0.29)
    # ---- PLA stress and strain (estimates marked)
    rho, om_ = 1240.0, 8000 * 2 * math.pi / 60.0
    hoop = rho * om_ ** 2 * (w["r"] / 1000.0) ** 2 / 1e6
    R.add("T-S01", "wheel hoop stress at the rim at 8000 rpm, thin ring rho w^2 r^2 (est.; the plate is stiffer)", hoop, "20 MPa in plane", hoop <= 20)
    L, t = w["exit_w"], w["blade_t"]
    q = rho * om_ ** 2 * (w["r"] / 1000.0) * (t / 1000.0)            # N/m2 of blade face: centrifugal load across the blade (worst: blade radial)
    sb = q * (L / 1000.0) ** 2 / 12.0 * 6.0 / (t / 1000.0) ** 2 / 1e6
    R.add("T-S02", "blade bending between back plate and shroud at 8000 rpm, fixed-fixed span 8.5, t 1.2, centrifugal load across it (est.)", sb, "8 MPa (across layers)", sb <= 8)
    tau = 0.05 / (2 * 0.0025) / (math.pi * 3.6e-3 * 0.8e-3) / 1e6
    R.add("T-S03", "torque 0.05 Nm (est., motor at full load) through 2 countersunk M2 heads at r 2.5 on 0.8 of PLA (bearing on the cone)", tau, "20 MPa", tau <= 20)
    eps = CRUSH / 25.9
    R.add("T-S04", "crush ribs: 0.15 into the flange r 25.9; if the ribs did not crush, hoop strain of the opening (upper bound)", eps * 100.0, "rib class 0.15 (crushes); 1.8 % once", eps <= 0.018, "% strain")
    pr_iv = probe_r(hat, 29.0, pang_[0], pr_ - 6.0, pr_ + 6.0)                            # C-top-8: measured on the solid, not from parameters
    hole_iv = [iv for iv in pr_iv if iv[0] > pr_ - 0.5]
    wall = (hole_iv[0][1] - hole_iv[0][0]) if hole_iv else -1.0
    eng = (pt[-1][1] - pt[0][0]) if pt else -1.0
    R.add("T-S05", "fan board M3 x 5 self-cut in the dia 2.7 posts: wall outside the hole (radial, z 29) / post + flange height the hole runs through",
          "%.2f / %.2f" % (wall, eng), "1.35 / screw engages 3.5 (M3 x 5 through board 1.0 and washer 0.5)", wall >= 1.35 and eng >= 3.5)
    # ---- the two-piece wheel (ruling 53): tenons, slots, crush ribs, staking
    ov = common_volume(wheel_only, shroud)
    R.add("T-T01", "wheel against the shroud, pressed home: overlap (only the 33 crush ribs, 0.15 into the tenons)", ov, "< 2.5 mm3 (ribs only)", 0.3 < ov < 2.5)
    ribs_all = []
    for a in blade_angles():
        for q in rib_polys(SLOT_GAP + CRUSH):
            ribs_all.append(_poly_solid(q.buffer(0.15), POCKET_Z - 0.1, SEAM_Z + 0.1).rotate(O, Z, a))
    sh_noribs = shroud.cut(fuse_all(ribs_all[0], ribs_all[1:]))
    dten = min_distance(wheel_only.intersect(ring(TEN_R[0] - 1, TEN_R[1] + 1, POCKET_Z - 0.6, SEAM_Z - 0.05)), sh_noribs)
    R.add("T-T02", "tenon to the slot wall away from the ribs (nominal; slot = tenon + 0.20 a side)", dten, "0.20 (locating)", abs(dten - SLOT_GAP) < 0.03)
    tz = wheel_only.BoundingBox().zmin
    R.add("T-T03", "tenon tip z before staking (pocket floor %.1f: tip 0.6 proud of the floor, ruling 53)" % POCKET_Z, tz, "%.2f" % (POCKET_Z - 0.6), abs(tz - (POCKET_Z - 0.6)) < 0.02)
    blank = puck_fan_shroud_blank()
    tip_v = wheel_only.intersect(ring(20.0, 45.0, 10.0, POCKET_Z)).Volume() / len(blade_angles())
    pocket_v = (blank.intersect(ring(20.0, 45.0, 10.0, POCKET_Z)).Volume() - shroud.intersect(ring(20.0, 45.0, 10.0, POCKET_Z)).Volume()) / len(blade_angles())
    R.add("T-T04", "staking: tenon tip volume under the pocket floor / pocket and slot volume under the shroud's outer face, per tenon", "%.2f / %.2f mm3" % (tip_v, pocket_v),
          "tip <= pocket: nothing proud after staking", tip_v <= pocket_v)
    shear_a = tenon_poly().area
    om = 8000 * 2 * math.pi / 60.0
    m_sh = shroud.Volume() * 1.24e-6                                   # kg
    f_ax = 150.0 * math.pi * (0.040 ** 2 - 0.0296 ** 2) + m_sh * 9.81 * 3   # fan pressure 150 Pa (est.) on the shroud + 3 g shocks
    tau_t = f_ax / (len(blade_angles()) * shear_a)
    R.add("T-T05", "tenons: axial load on the shroud (150 Pa on its face + 3 x its weight, est.) / 11 tenon sections %.1f mm2 (tension across the layers)" % shear_a, tau_t, "8 MPa across layers", tau_t <= 8, "N/mm2 = MPa")
    hoop_s = 1240.0 * om ** 2 * 0.040 ** 2 / 1e6
    R.add("T-T06", "shroud alone at 8000 rpm: hoop stress rho w^2 r^2 at r 40 (it carries its own spin; the tenons only locate it)", hoop_s, "20 MPa in plane", hoop_s <= 20)
    bal = max(abs(c_) for c_ in (shroud.Center().x, shroud.Center().y, wheel_only.Center().x, wheel_only.Center().y))
    R.add("T-T07", "balance by symmetry: centre of mass of wheel and shroud off the axis (largest of x, y; the model)", bal, "0.01 or less", bal <= 0.01)
    # ---- cup screws centre the wheel (C-top-4)
    c = P["cup"]
    csk = []
    for zz in (c["floor"][0] + 0.05, c["floor"][0] + 0.45):
        iv = probe_r(wheel_only, zz, 0.0, c["bell_screws"] / 2, 8.0)
        csk.append(iv[0][0] - c["bell_screws"] / 2 if iv else -1)
    exp6 = (CSK_D / 2 - 0.05, CSK_D / 2 - 0.45)
    R.add("T-M06", "cup screw cone: radius from the screw axis at 0.05 / 0.45 above the floor's face (ruling 71: 90 deg cone dia %.1f to the pass hole dia %.1f)" % (CSK_D, CSK_PASS_D),
          "%.2f / %.2f" % tuple(csk), "%.2f / %.2f" % exp6, abs(csk[0] - exp6[0]) < 0.05 and abs(csk[1] - exp6[1]) < 0.05)
    return R


def puck_fan_shroud_blank():
    """The shroud as printed but without slots and pockets (for the staking volume row)."""
    import puck_fan
    w = P["wheel"]
    body = puck_fan.shroud_profile().revolve()
    return body.fuse(ring(w["lip_r"][0], w["r"], w["lip_z"][1] - 0.4, SEAM_Z)).intersect(cylinder(w["r"] + 1, 0.0, SEAM_Z))


def probe_r_xy(shape, cx, cy, z):
    """Radius of the hole round (cx, cy) at height z: first solid met on a ray in +x from the axis."""
    pin = box(0.0, 6.0, -0.01, 0.01, z - 0.01, z + 0.01).translate(V(cx, cy, 0))
    xs = [s.BoundingBox().xmin - cx for s in shape.intersect(pin).Solids() if s.Volume() > 1e-12]
    return min(xs) if xs else -1.0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
