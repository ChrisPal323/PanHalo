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
    adds.append(ring(w["lip_r"][0] + 0.3, w["r"], w["lip_z"][1] - 0.3, w["tip_shroud_z"][1]))   # shroud's inner face flat at z 14.6 (r4 a 0.2 cone)
    body = fuse_all(body, adds)
    cuts = [box(-50, 50, -50, 50, WHEEL_BED, 30.0)]                                             # back plate top at the bed face z 24.0
    cuts.append(cylinder(c["r_in"], c["floor"][1] - 0.01, WHEEL_BED + 1.0))                     # the cup's inside to the top
    cuts.append(cylinder(c["recess"][0] / 2, RECESS_Z, c["floor"][1] + 0.1))                     # recess 0.4 deep (grid)
    cuts.append(cylinder(BORE_D / 2, c["floor"][0] - 0.1, c["floor"][1] + 0.1))
    body = cut_all(body, cuts)
    return body


GUSSET = (2.0, 0)       # (not used: a full web carries each shroud bay; the gussets alone left the bay's rim edges free)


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


def bay_webs(tz):
    """A web in each of the eleven bays between the blades, under the shroud (in print the shroud is the ceiling and each bay's rim
    is a free edge): it stands on the back plate's inner face with one empty layer (ruling 14) on a foot strip, fins 0.5 at 2.5,
    toothed tops one layer under the shroud; it keeps 0.3 from the blades."""
    import puck_fan
    from shapely.geometry import Polygon
    w = P["wheel"]
    plate = tz - w["back_z"][0]                  # back plate's inner face in print (0.9)
    roof = tz - w["tip_shroud_z"][1]             # shroud's inner face in print (9.4, flat)
    z0, z1 = plate + LAYER, roof - LAYER
    q = Polygon(puck_fan._blade_outline(w["beta"][1])).buffer(0.3, join_style=1).simplify(0.02)
    pts = list(q.exterior.coords)[:-1]
    out = []
    for i in range(w["blades"]):
        a = i * 360.0 / w["blades"] + 5.0
        wire = cq.Wire.makePolygon([V(x, y, -1) for x, y in pts], close=True)
        bl = cq.Solid.extrudeLinear(wire, [], V(0, 0, 30)).rotate(O, Z, a)
        out.append(bl.mirror("XZ"))              # the print turn (x 180) mirrors y
    env = cut_all(ring(w["lip_r"][0] + 0.3, w["r"] - 0.3, z0, z1), out)
    web = grid_web(env.translate(V(0, 0, -z0)), 2.5, 2.5, (-42, 42), (-42, 42), ang=7.0).translate(V(0, 0, z0))
    foot = env.intersect(box(-50, 50, -50, 50, z0, z0 + 0.6))
    sols = solids_of(web.fuse(foot))
    return sols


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
    sups += bay_webs(tz)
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


# ================================================================================================ M-T01 drum top
TOP_BED = J["col"]["split_z"]            # 17.0: the column ends are the bed face
RIB_N, RIB_W = 3, 0.8
SECTORS = 12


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
        adds.append(sector(pr0, pr1 + 0.05, pz1 - 0.05, PIL_TOP, a, dl))
    # the hollow over the seam lip (r 55.87 to 59.0) filled: no closed pocket to support
    rfl = P["seam_floor_r"]
    fill = Profile("fill").pt(rfl, 21.3).pt(59.05, 23.25).pt(59.05, 25.2).pt(rfl, 25.2).revolve()
    adds.append(fill)
    body = fuse_all(body, adds)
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


def part_top():
    override_done()
    body = top_body()
    pb, ops = place(body, [], centre=False)
    c = J["col"]
    r_in, r_out = P["hat_skin_hole"][0] / 2 + 0.3, 61.2
    env = stair_env(top_under, r_in, r_out)
    keep = [cylinder(c["head_d"] / 2 + 0.3, -1, 30, *polar_xy(c["r"], a)) for a in c["angles"]]
    env = cut_all(env, keep)
    web = grid_web(env, 2.5, 2.5, (-62, 62), (-62, 62), ang=15.0)
    sups = []
    for k in range(SECTORS):
        a0 = 360.0 / SECTORS * k
        reg = sector(0, 70, -1, 30, a0 + 15.0, 360.0 / SECTORS - 2 * math.degrees(0.2 / 30.0))   # gap 0.4 at r 30 between pieces
        piece = web.intersect(reg)
        edges = []
        for s_ in (-1, 1):                                               # an edge fin along each cut, 0.45 inside it, so the cut is no corridor
            aa = a0 + 15.0 + s_ * (180.0 / SECTORS)
            e = box(r_in - 1, r_out + 1, -0.25, 0.25, -0.01, 30).translate(V(0, -s_ * 0.6, 0)).rotate(O, Z, aa)
            edges.append(e.intersect(env).intersect(reg))
        grip = box(30.0, 45.0, -0.6, 0.6, 0.0, 3.0).rotate(O, Z, a0 + 15.0).intersect(env)
        pc = fuse_all(piece, [x for x in edges if x.Volume() > 0.01] + [grip])
        sups += solids_of(pc)
    # pilasters: a small comb under each (their undersides are the hat's stop: fins 1.5 pitch)
    angs, dl, (pr0, pr1), (pz0, pz1), _ = P["pilasters"]
    for a in angs:
        envp = sector(pr0, P["hat_skin_hole"][0] / 2 - 0.3, 0.0, pz0 - TOP_BED - 0.2, a, dl)
        cmb = grid_web(envp, 1.5, 1.5, (-30, 30), (-30, 30), ang=a)
        foot = sector(pr0 - 5.0, P["hat_skin_hole"][0] / 2 - 0.3, 0.0, 0.6, a, dl)
        sups += solids_of(fuse_all(cmb, [foot]))
    return FdmPart("M-T01", "drum-top", 1, body, pb, ops, supports=sups, replaces=["M-T01", "BP-42"],
                   differs="PLA, printed right way up on its four column ends (the crown, neck and LOCK are top layers). The hollow over the seam "
                           "lip (r 55.9-59.0) is filled; M3 insert holes dia 4.1 x 5.8 with lead-ins; neck blocks reach down to z 30.0; three PLA "
                           "crush ribs (0.15) and a key with a 45 deg underside in the opening; pilasters raised to z 30.3 as the hard stop where "
                           "the sponge pads were (pads left out).",
                   remove="Lift the part off the bed, turn it over, and lift each of the twelve web sectors out by its grip bar (flat pliers); "
                          "then the four small combs under the pilasters.",
                   fasteners=[("BP-70 94459A130 M3 heat-set insert (BUILD.md 5g)", 8, "4 in the column ends, 4 in the neck top, flush")],
                   notes="Held on the bed by the four column ends (small: clean bed, glue stick); the web stands on the bed beside them. "
                         "Set the eight inserts with the soldering iron, flush, after the web is out.")


def checks(parts):
    raise NotImplementedError


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
