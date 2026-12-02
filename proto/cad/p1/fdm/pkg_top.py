"""Printed test version of P1, package "top": M-T01 drum top, M-T02 motor hat, M-FW02 fan wheel. The hub cup M-FW03 and the clamp
ring M-FW05 are absorbed into the printed wheel (one piece: wheel, hub, cup), because the r4 three-piece clamp needs M2 threads in a
1.5 thick flange and a pressed dia 1.50 bore: neither is sound in PLA.

    python3 fdm/pkg_top.py                         parts, files, printcheck, slicer, then the own check rows (appended to the report)
    python3 fdm/pkg_top.py --only M-T02 --fast      only these part numbers, slicer off (printcheck only)
    python3 fdm/pkg_top.py --checksonly             only the check rows (no files written)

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
BLOCK_Z0 = 30.0        # neck blocks' underside (r4 30.8): 1.2 of PLA under the deeper insert hole (floor z 31.2)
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
        tops.append(LAYER * (ceil((ue - 0.1) / LAYER - 1e-9) - 1))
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


def grid_web(env, sx, sy, xr, yr, band=0.6, fin=0.5, tooth=1.0, ang=0.0):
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
                   notes="PLA softens at 55 C: ten minutes at the highest fan speed at most, then let the motor cool. Fan board screws: until the "
                         "head sits, then one eighth of a turn; motor screws: until the head sits, then stop.")


_OVR = [False]


def override_done():
    if not _OVR[0]:
        override_r4()
        _OVR[0] = True


# ================================================================================================ M-FW02 wheel (absorbs M-FW03, M-FW05)
def wheel_body():
    import puck_fan
    w = P["wheel"]
    wa, _ = puck_fan.build_wheel(w["blades"], w["beta"][1])
    cup, _ = puck_fan.build_cup()
    c = P["cup"]
    body = wa.fuse(cup)
    adds = [ring(c["r_in"] + 0.05, w["back_r"][0] + 0.1, w["hub_ring"][1][0], WHEEL_BED + 0.1)]    # hub disc r 14 to 19.6 solid (fills notches, clamp)
    # blades behind the lip run in to the lip's inner face (r 29.6), joined to the blades over the eye: each shroud bay is closed
    bl_lo = cq.Wire.makePolygon([V(x, y, 13.0) for x, y in puck_fan._blade_outline(w["beta"][1])], close=True)
    core = cq.Solid.extrudeLinear(bl_lo, [], V(0, 0, 5.0)).intersect(ring(w["lip_r"][0] + 0.05, w["lip_r"][1] + 0.5, w["lip_z"][1] - 0.2, 17.6))
    adds += [core.rotate(O, Z, i * 360.0 / w["blades"] + 5.0) for i in range(w["blades"])]
    adds += gussets()
    body = fuse_all(body, adds)
    cuts = [box(-50, 50, -50, 50, WHEEL_BED, 30.0)]                                             # back plate top at the bed face z 24.0
    cuts.append(cylinder(c["r_in"], c["floor"][1] - 0.01, WHEEL_BED + 1.0))                     # the cup's inside to the top
    cuts.append(cylinder(c["recess"][0] / 2, RECESS_Z, c["floor"][1] + 0.1))                     # recess 0.4 deep (grid)
    cuts.append(cylinder(BORE_D / 2, c["floor"][0] - 0.1, c["floor"][1] + 0.1))
    body = cut_all(body, cuts)
    return body


GUSSET = (2.0, 4)       # reach at the shroud, steps of 0.5 x 0.5 (45 deg)


def gussets():
    """45 deg gussets along each blade where it meets the shroud (in print the shroud is the ceiling): the bay between two blades
    is then 10 mm or less across. Four stacked slabs of the blade outline grown 2.0, 1.5, 1.0, 0.5."""
    import puck_fan
    from shapely.geometry import Polygon
    w = P["wheel"]
    pts = puck_fan._blade_outline(w["beta"][1])
    poly = Polygon(pts)
    g, n = GUSSET
    keep = ring(w["lip_r"][0] + 0.05, w["r"] - 0.05, 12.0, 20.0)
    zf = w["tip_shroud_z"][1]                  # 14.6 (shroud's inner face at the tip; 14.4 at the lip)
    out = []
    for k in range(n):
        off = g - 0.5 * k
        z0, z1 = (w["lip_z"][1] - 0.2) if k == 0 else zf + 0.5 * k, zf + 0.5 * (k + 1)
        q = poly.buffer(off, join_style=1).simplify(0.02)
        wire = cq.Wire.makePolygon([V(x, y, z0) for x, y in list(q.exterior.coords)[:-1]], close=True)
        s = cq.Solid.extrudeLinear(wire, [], V(0, 0, z1 - z0)).intersect(keep)
        out += [s.rotate(O, Z, i * 360.0 / w["blades"] + 5.0) for i in range(w["blades"])]
    return out


def part_wheel():
    override_done()
    body = wheel_body()
    pb, ops = place(body, [("x", 180)], centre=False)
    tz = ops[-1][3]
    c = P["cup"]
    seat = tz - c["floor"][1]                           # bell seat in print (9.2)
    rec = tz - RECESS_Z                                 # recess ceiling in print (9.6)
    env = cylinder(c["r_in"] - 0.3, 0.0, seat - 0.2).fuse(cylinder(c["recess"][0] / 2 - 0.3, 0.0, rec - 0.2))
    web = grid_web(env, 2.5, 1.5, (-14, 14), (-14, 14))
    bar = box(-9.0, 9.0, -0.6, 0.6, 0.0, 3.0).intersect(env)
    web = web.fuse(bar)
    sups = solids_of(web)
    return FdmPart("M-FW02", "fan-wheel", 1, body, pb, ops, supports=sups, replaces=["M-FW02", "M-FW03", "M-FW05"],
                   differs="One printed piece: wheel, hub and cup (the r4 cup M-FW03 and clamp ring M-FW05 are absorbed: M2 threads in a 1.5 flange "
                           "and a pressed dia 1.5 bore are not sound in PLA). Back plate 0.9 (top z 24.0); 45 deg gussets 2.0 at the shroud, "
                           "blades run in to the lip; bore dia 2.1, the two countersunk M2 screws centre it.",
                   remove="Pull the small web out of the cup by its middle bar with flat pliers.",
                   fasteners=[("BP-59 M2 x 3 countersunk (BUILD.md)", 2, "through the cup floor into the motor's bell face")],
                   notes="Spins at several thousand rpm: print with the standard settings, check it runs true before the lid is closed; "
                         "ten minutes at the highest speed at most (PLA near the motor).")


# ================================================================================================ main
def main(argv):
    only = None
    if "--only" in argv:
        only = set(argv[argv.index("--only") + 1].split(","))
    fast = "--fast" in argv
    override_done()
    makers = [("M-T02", part_hat), ("M-FW02", part_wheel), ("M-T01", part_top)]
    parts = [mk() for pn, mk in makers if only is None or pn in only]
    rc = 0
    if "--checksonly" not in argv:
        rc = run_package("top", parts, slicer=not fast)
    if "--nochecks" not in argv and "--checksonly" in argv or (only is None and "--nochecks" not in argv):
        R = checks(parts)
        bad = sum(1 for r in R.rows if " FAILED " in r[:18])
        txt = "\n".join(["", "own check rows (package top, measured on the solids)"] + R.rows + ["own check rows: %d rows, %d FAILED" % (len(R.rows), bad)])
        open(os.path.join(OUT, "top_report.txt"), "a").write(txt + "\n")
        print(txt)
        rc = rc or (1 if bad else 0)
    return rc


def part_top():
    raise NotImplementedError


def checks(parts):
    raise NotImplementedError


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
