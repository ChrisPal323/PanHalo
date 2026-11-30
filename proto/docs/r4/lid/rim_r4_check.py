"""P1 round r4: the rim with its twelve screws hidden. Geometry check of the definition proto/docs/r4/R4_rim.md.

Builds the r4 seat ring M-D02 and top ring M-D05 from the r3 model's own profiles (proto/cad/p1/lid_rim.py is imported, not
changed) plus the r4 values in RIM below, puts the exact bought screw in, and prints clearances, overlaps, walls, masses and
the section estimates. Writes rim_r4_sections.png and rim_r4_numbers.json beside this file.

    python3 proto/docs/r4/lid/rim_r4_check.py          (about 1 minute)
"""
import json
import os
import sys
from math import asin, cos, degrees, pi, radians, sin, sqrt, tan

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import r4_lid_lib as L4  # noqa: E402  (also puts proto/cad/p1 on the path)

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

import lid_glass  # noqa: E402
import lid_rim  # noqa: E402
from lib import common_volume, compound, cut_all, cylinder, fuse_all, min_distance, polar_xy, Profile, rect_profile, rot  # noqa: E402
from lid_lib import arc_slot_wire  # noqa: E402
from params import P  # noqa: E402

# ------------------------------------------------------------------------------------------ the r4 values (R4_rim.md section 8)
RIM = dict(
    rim_screw_r=148.15,              # screw circle = the middle of the channel between the gland wall (r 145.5) and the outer wall (r 150.8)
    rim_screw=("M3", 8.0),           # McMaster 92125A128: M3 x 0.5 x 8 flat head hex drive, 18-8 [R13 2.3]
    rim_head=(6.0, 1.7, 2.0),        # head dia, head height, hex key [R13 2.3, McMaster table]
    rim_head_iso=(6.72, 1.86),       # ISO 10642 largest head (theoretical sharp dia at the head's top plane, height): must not stand proud either
    rim_csk=(6.8, 0.1, 3.4),         # countersink dia at the seat ring's underside, its + tolerance, through hole dia
    rim_pad_h=1.25,                  # pad: floor of the channel raised by this at each screw (metal under the head 1.2 + 1.25 = 2.45)
    rim_pad_tol=(-0.10, 0.0),        # pad height tolerance (it can only be lower: the boss must never land on it)
    rim_bay_len=4.0,                 # from the screw axis to where the lightening pocket begins (apex of its round end)
    rim_stop_web=2.5,                # full-height web left on the clockwise side of each boss, at mid-channel
    rim_boss=(4.8, 7.0, 0.3, 0.2),   # boss dia (0 / -0.10), height (0 / -0.10), end chamfer, root radius (max: it must stay clear of the walls' top edges)
    rim_boss_tol=(-0.10, 0.0),
    rim_thread=(6.5, 7.3, 2.5),      # blind M3-6H: full thread from the boss end (min), tap drill depth to full diameter (max), tap drill dia
    rim_wall_tol=0.05,               # wall top above the web top 8.48 +-0.05 (unchanged)
    rim_screw_len_tol=0.29,          # ISO 4759-1 js15 on a length of 8
)

G = P["contact_gap"]
Z_WEB_BOT, Z_WEB_TOP, Z_ROOF, Z_TOP = lid_rim.Z_WEB_BOT, lid_rim.Z_WEB_TOP, lid_rim.Z_ROOF, lid_rim.Z_TOP
R_CH, W_CH = lid_rim.R_CH, lid_rim.W_CH
RE = P["rim_pocket_end_R"]
N = P["boss_n"]
ANG = [P["boss_angle0"] + 360.0 * k / N for k in range(N)]
RS = RIM["rim_screw_r"]
Z_PAD = Z_WEB_TOP + RIM["rim_pad_h"]
BD, BH, BCH, BRR = RIM["rim_boss"]
Z_BOSS = Z_ROOF - BH
DPM = degrees(1.0 / R_CH)                                   # degrees per mm along the channel's mid circle
DA_P0 = (RIM["rim_bay_len"] + RE) * DPM                     # pocket start (centre of its round end) after the screw axis
DA_P1 = (2 * RE + RIM["rim_stop_web"]) * DPM                # pocket end (centre of its round end) before the next screw axis
assert abs(RS - R_CH) < 1e-9, "the screw circle is the channel's mid circle"

rows = []


def row(what, value, limit, ok=None, unit="mm"):
    rows.append((what, value, unit, limit, ok))
    v = ("%.3f" % value) if isinstance(value, float) else str(value)
    print("  %-4s %-92s %10s %-4s %s" % ("ok" if ok else ("--" if ok is None else "FAIL"), what, v, unit, limit))


# ------------------------------------------------------------------------------------------ solids
def slot_tool(a0, a1, z_floor, floor_R, brk):
    """A channel slot from a0 to a1 (centres of its round ends), floor at z_floor, with the floor radius of a bull-nose cutter and
    the edge break flared at the top (as lid_rim.pocket_tool)."""
    def outline(off):
        return arc_slot_wire(R_CH, RE, a0, a1, grow=off)
    body = outline(0.0).extrude(Z_ROOF - z_floor + 1.0).val().translate(V(0, 0, z_floor))
    body = cq.Workplane(obj=body).faces("<Z").edges().fillet(floor_R).val()
    flare = cq.Solid.extrudeLinear(outline(brk).wires().val(), [], V(0, 0, 1.0)).translate(V(0, 0, Z_ROOF))
    lo = outline(0.0).wires().val().translate(V(0, 0, Z_ROOF - brk))
    hi = outline(brk).wires().val().translate(V(0, 0, Z_ROOF))
    return body.fuse(cq.Solid.makeLoft([lo, hi])).fuse(flare)


def csk_tool(a, d=None):
    d = RIM["rim_csk"][0] if d is None else d
    dh = RIM["rim_csk"][2]
    x, y = polar_xy(RS, a)
    cone = cq.Solid.makeCone(d / 2, dh / 2, (d - dh) / 2, V(x, y, Z_WEB_BOT), V(0, 0, 1))
    return cone.fuse(cylinder(d / 2, Z_WEB_BOT - 1.2, Z_WEB_BOT, x, y)).fuse(cylinder(dh / 2, Z_WEB_BOT - 0.1, Z_PAD + 0.6, x, y))


def build_seat_ring_r4():
    pr = lid_rim.seat_ring_profile()                        # web, lips, gland wall, outer wall, root, joint V: all as r3
    body = pr.revolve()
    pockets = [slot_tool(a + DA_P0, a + 360.0 / N - DA_P1, Z_WEB_TOP, P["rim_pocket_floor_R"], P["rim_pocket_break"]) for a in ANG]
    bays = [slot_tool(a, a + DA_P0, Z_PAD, P["rim_pocket_floor_R"], P["rim_pocket_break"]) for a in ANG]
    body = cut_all(body, pockets + bays, sequential=True)
    body = cut_all(body, [csk_tool(a) for a in ANG], sequential=True)
    body = cut_all(body, [lid_rim.vent_tool(k) for k in range(P["rim_vent"][0])])
    return body, pockets, bays


def boss_solid(a):
    rb = BD / 2
    pr = Profile("boss")
    pr.pt(0.0, Z_BOSS).pt(rb - BCH, Z_BOSS).pt(rb, Z_BOSS + BCH).pt(rb, Z_ROOF, BRR).pt(rb + 1.0, Z_ROOF).pt(rb + 1.0, Z_ROOF + 0.4).pt(0.0, Z_ROOF + 0.4)
    s = pr.revolve()
    x, y = polar_xy(RS, a)
    return s.translate(V(x, y, 0))


def blind_hole(a):
    full, depth, dd = RIM["rim_thread"]
    x, y = polar_xy(RS, a)
    tip = (dd / 2) / tan(radians(59.0))                    # 118 deg drill point
    h = cylinder(dd / 2, Z_BOSS - 0.2, Z_BOSS + depth, x, y)
    h = h.fuse(cq.Solid.makeCone(dd / 2, 0.0, tip, V(x, y, Z_BOSS + depth), V(0, 0, 1)))
    h = h.fuse(cq.Solid.makeCone(1.65, dd / 2, 1.65 - dd / 2, V(x, y, Z_BOSS), V(0, 0, 1)))       # lead-in 0.4 x 45 to dia 3.3
    return h, Z_BOSS + depth + tip


def build_top_ring_r4():
    body = lid_rim.top_ring_profile().revolve()            # the r3 plate: bore, edges, thickness; NO countersinks, NO holes
    plate_v = body.Volume()
    body = fuse_all(body, [boss_solid(a) for a in ANG])
    holes = [blind_hole(a) for a in ANG]
    body = cut_all(body, [h for h, _ in holes], sequential=True)
    return body, plate_v, holes[0][1]


def head_top_z(csk_d, dk_theo):
    """z of the head's flat top when its 90 deg cone sits on the countersink's cone. dk_theo = sharp diameter of the head's cone
    at its top plane (d + 2 k)."""
    return Z_WEB_BOT + (csk_d - dk_theo) / 2.0


def screw_solid(a, z_head_top, length):
    dk, k, _ = RIM["rim_head"]
    d = 3.0
    land = k - (dk - d) / 2.0
    x, y = polar_xy(RS, a)
    s = cylinder(dk / 2, z_head_top, z_head_top + land, x, y)
    s = s.fuse(cq.Solid.makeCone(dk / 2, d / 2, (dk - d) / 2, V(x, y, z_head_top + land), V(0, 0, 1)))
    s = s.fuse(cylinder(d / 2, z_head_top + k - 0.01, z_head_top + length - 0.4, x, y))
    s = s.fuse(cq.Solid.makeCone(d / 2, d / 2 - 0.4, 0.4, V(x, y, z_head_top + length - 0.4), V(0, 0, 1)))
    hexs = cq.Workplane("XY").workplane(offset=z_head_top - 0.01).center(x, y).polygon(6, 2.0 / 0.8660254).extrude(1.2).val()
    return s.cut(hexs).clean()


# ------------------------------------------------------------------------------------------ section estimates (as lid_rim.rim_numbers)
def section_numbers():
    t_web, h = P["web_t"], Z_ROOF - Z_WEB_TOP
    b_web = P["ring_r"][1] - P["ring_r"][0]
    tw, to, tt = P["wall_r"][1] - P["wall_r"][0], P["rim_outer_wall_t"], P["top_t"]
    b_top = P["top_r"][1] - P["top_r"][0]
    ph = RIM["rim_pad_h"]

    def inertia(rects):
        A = sum(r[0] for r in rects)
        zc = sum(r[0] * r[1] for r in rects) / A
        return sum(r[2] + r[0] * (r[1] - zc) ** 2 for r in rects)
    web = (b_web * t_web, t_web / 2, b_web * t_web ** 3 / 12)
    wall = lambda t: (t * h, t_web + h / 2, t * h ** 3 / 12)  # noqa: E731
    block = ((lid_rim.R_OUT - P["wall_r"][0]) * h, t_web + h / 2, (lid_rim.R_OUT - P["wall_r"][0]) * h ** 3 / 12)
    pad = (W_CH * ph, t_web + ph / 2, W_CH * ph ** 3 / 12)
    topr = (b_top * tt, t_web + h + tt / 2, b_top * tt ** 3 / 12)
    I_pocket = inertia([web, wall(tw), wall(to)])
    I_web = inertia([web, block])
    I_pad = inertia([web, wall(tw), wall(to), pad])
    sector = 2 * pi * R_CH / N
    # lengths of equal area along the mid circle
    L_web3 = P["rim_web_min"] + 2 * RE - W_CH * pi / 4.0                       # r3 web 6.5 between two round pocket ends
    L_web4 = RIM["rim_stop_web"] + 2 * RE - W_CH * pi / 4.0                    # r4 stop web 2.5
    L_pad4 = RIM["rim_bay_len"] + RE * pi / 4.0 + (RE - RE * pi / 4.0)         # bay: half round end + straight + the pocket's round end
    f3w = L_web3 / sector
    f4w, f4p = L_web4 / sector, L_pad4 / sector
    I3 = 1.0 / ((1 - f3w) / I_pocket + f3w / I_web)
    I4 = 1.0 / ((1 - f4w - f4p) / I_pocket + f4w / I_web + f4p / I_pad)
    return dict(I_pocket=I_pocket, I_web=I_web, I_pad=I_pad, I_seat_r3=I3, I_seat_r4=I4, seat_ratio=I4 / I3,
                I_rim=inertia([web, wall(tw), wall(to), topr]), L_web_r3=L_web3, L_web_r4=L_web4, L_pad_r4=L_pad4)


# ------------------------------------------------------------------------------------------ main
def main():
    print("building the r3 rim (unchanged model) ...")
    glass = lid_glass.build()[0][0].shape
    parts3, D3 = lid_rim.build(glass=glass)
    by3 = {p.pn: p for p in parts3}
    seat3, top3 = by3["M-D02"].shape, by3["M-D05"].shape
    print("building the r4 rim ...")
    seat4, pockets, bays = build_seat_ring_r4()
    top4, plate_v, z_drill_tip = build_top_ring_r4()
    dk, k, key = RIM["rim_head"]
    z_h = head_top_z(RIM["rim_csk"][0], 3.0 + 2 * k)
    Ls = RIM["rim_screw"][1]
    screws = [screw_solid(a, z_h - 0.02, Ls) for a in ANG]
    rho = P["rho"]["AL"]
    num = {}

    print("\nA. solids")
    for nm, s in (("seat ring M-D02 r4", seat4), ("top ring M-D05 r4", top4), ("screw", screws[0])):
        row("%s: valid, one solid" % nm, "%s / %d" % (s.isValid(), len(s.Solids())), "True / 1", ok=s.isValid() and len(s.Solids()) == 1, unit="")

    print("\nB. what must not change")
    brk = P["rim_pocket_break"]
    zone = rect_profile(P["wall_r"][1] - 0.001, lid_rim.R_OW_IN + 0.001, Z_WEB_TOP - 0.001, Z_ROOF + 0.5).revolve()       # the channel between the walls
    zone = zone.fuse(rect_profile(P["wall_r"][1] - brk - 0.01, lid_rim.R_OW_IN + brk + 0.01, Z_ROOF - brk - 0.01, Z_ROOF + 0.5).revolve())   # and the 0.2 breaks on its top edges
    zone = zone.fuse(compound([cylinder(RIM["rim_csk"][0] / 2 + 0.06, Z_WEB_BOT - 1.5, Z_WEB_TOP + 0.01, *polar_xy(RS, a)) for a in ANG]))
    zone = zone.fuse(compound([cylinder(1.26, Z_WEB_BOT - 1.5, Z_ROOF + 0.5, *polar_xy(P["boss_r"], a)) for a in ANG]))    # the r3 tapped holes
    k3, k4 = seat3.cut(zone), seat4.cut(zone)               # both rings with the changed zones removed: they must be the same solid
    dv, da = k4.Volume() - k3.Volume(), k4.Area() - k3.Area()
    c3, c4 = k3.Center(), k4.Center()
    dc = ((c3.x - c4.x) ** 2 + (c3.y - c4.y) ** 2 + (c3.z - c4.z) ** 2) ** 0.5
    sym = k3.Volume() + k4.Volume() - 2.0 * k3.intersect(k4).Volume()
    row("seat ring outside the channel, the countersinks and the old tapped holes, r4 less r3: volume / surface / centre of mass", "%.3f mm3 / %.3f mm2 / %.5f mm" % (dv, da, dc),
        "0 / 0 / 0 (web, lips, recess, gland wall, outer wall, root, V, breather slots unchanged)", ok=abs(dv) <= 0.05 and abs(da) <= 0.5 and dc <= 1e-4, unit="")
    row("the same two solids: volume that is in one and not in the other", sym, "<= 0.05 mm3", ok=abs(sym) <= 0.05, unit="mm3")
    slab = rect_profile(100.0, 200.0, Z_ROOF, Z_TOP + 1.0).revolve()
    v_plate4 = top4.intersect(slab).Volume()
    tipvol = sum(h.intersect(slab).Volume() for h, _ in [blind_hole(ANG[0])]) * N
    row("top ring plate (z above the wall tops): r4 volume + the 12 hole ends against the plain r3 section revolved", v_plate4 + tipvol - plate_v, "+-0.5 mm3",
        ok=abs(v_plate4 + tipvol - plate_v) <= 0.5, unit="mm3")
    d_top = top4.cut(top3).cut(rect_profile(100.0, 200.0, Z_ROOF - 10.0, Z_ROOF).revolve()).Volume()
    v_csk3 = lid_rim.top_ring_profile().revolve().Volume() - top3.Volume()
    row("top ring plate: r4 fills the 12 old countersinks and holes (%.1f mm3), less the 12 blind-hole ends (%.1f mm3), and changes nothing else" % (v_csk3, tipvol),
        d_top - v_csk3 + tipvol, "+-0.5 mm3", ok=abs(d_top - v_csk3 + tipvol) <= 0.5, unit="mm3")
    faces_top = [f for f in top4.Faces() if abs(f.Center().z - Z_TOP) < 1e-6 and abs(f.normalAt().z - 1.0) < 1e-6]
    row("top ring: its top face is one unbroken ring (one face, its only inner edge is the bore)", "%d face(s), %d inner wire(s)" % (len(faces_top), sum(len(f.innerWires()) for f in faces_top)),
        "1 face, 1 inner wire", ok=len(faces_top) == 1 and len(faces_top[0].innerWires()) == 1, unit="")
    for pn in ("S1", "S2", "S3"):
        row("%s against the r4 seat ring and top ring: common volume" % pn, common_volume(by3[pn].shape, seat4) + common_volume(by3[pn].shape, top4), "<= 0.02 mm3",
            ok=common_volume(by3[pn].shape, seat4) + common_volume(by3[pn].shape, top4) <= P["vol_tol"], unit="mm3")
    row("glass against the r4 seat ring and top ring: common volume / least distance to the top ring", "%.3f / %.3f" % (
        common_volume(glass, seat4) + common_volume(glass, top4), min_distance(glass, top4)), "0 / as r3 (%.3f)" % min_distance(glass, top3),
        ok=common_volume(glass, seat4) + common_volume(glass, top4) <= P["vol_tol"] and abs(min_distance(glass, top4) - min_distance(glass, top3)) < 1e-3, unit="")

    print("\nC. bosses in the channel")
    boss0 = boss_solid(ANG[0]).intersect(rect_profile(100.0, 200.0, Z_BOSS - 1.0, Z_ROOF - BRR - 0.02).revolve())      # the boss below its root radius
    row("top ring on the seat ring: common volume (it rests on the wall and web tops)", common_volume(top4, seat4), "<= 0.02 mm3", ok=common_volume(top4, seat4) <= P["vol_tol"], unit="mm3")
    d_pad = min_distance(boss0, seat4)
    row("boss end to the pad (nominal)", d_pad, "0.23 (0.18 to 0.48 with the tolerances)", ok=abs(d_pad - (Z_BOSS - Z_PAD)) < 0.005)
    d_wall = min_distance(boss0.translate(V(0, 0, 2.0)).intersect(rect_profile(100.0, 200.0, Z_PAD + 2.2, Z_ROOF).revolve()), seat4)
    row("boss to the nearest wall or stop (boss centred on the screw axis)", d_wall, ">= 0.20", ok=d_wall >= 0.20)
    boss_full = boss_solid(ANG[0])
    d_root = min_distance(boss_full.intersect(rect_profile(100.0, 200.0, Z_ROOF - BRR - 0.02, Z_ROOF - 0.001).revolve()), seat4)
    row("boss root radius R%.1f to the walls' top edges (they have the 0.2 break); boss and walls may be 0.10 out of place" % BRR, d_root, ">= 0.15", ok=d_root >= 0.15)
    step = degrees(0.01 / RS)
    turn_cw = None
    for i in range(0, 200):
        if common_volume(rot(boss0, -i * step), seat4) > 1e-4 or min_distance(rot(boss0, -i * step), seat4) < 1e-4:
            turn_cw = i * 0.01
            break
    row("top ring turned clockwise (seen from above): travel of the boss past the screw axis until it meets the stop web", turn_cw, "0.20 to 0.30 (hole dia 3.4 lets the screw start at 0.3)",
        ok=turn_cw is not None and 0.20 <= turn_cw <= 0.30)
    free_ccw = (360.0 / N) / DPM - (2 * RE + RIM["rim_stop_web"]) - (BD / 2 - RE) - 0.0
    row("the other way: free travel until the boss meets the back of the next stop web (holes then show no thread)", free_ccw, "info")
    num.update(boss_pad_gap=d_pad, boss_wall_gap=d_wall, boss_root_gap=d_root, stop_travel=turn_cw)

    print("\nD. screw 92125A128 (M3 x 8, head %.1f x %.1f) in the countersink dia %.1f" % (dk, k, RIM["rim_csk"][0]))
    row("head top under the seat ring's underside (sunk into the part), McMaster head 6.0 x 1.7", z_h - Z_WEB_BOT, "0.0 to 0.6 under flush", ok=0.0 <= z_h - Z_WEB_BOT <= 0.6)
    cases = []
    for csk in (RIM["rim_csk"][0], RIM["rim_csk"][0] + RIM["rim_csk"][1]):
        for nm, dth in (("McMaster 6.0 x 1.7", 3.0 + 2 * 1.7), ("ISO 10642 largest 6.72", RIM["rim_head_iso"][0]), ("small head 5.7 x 1.45 (est.)", 3.0 + 2 * 1.45)):
            cases.append((csk, nm, head_top_z(csk, dth) - Z_WEB_BOT))
    lo, hi = min(c[2] for c in cases), max(c[2] for c in cases)
    row("head under flush over the countersink's tolerance and three head sizes (least / most)", "%.2f / %.2f" % (lo, hi), "> 0 (never proud) / <= 0.60", ok=lo > 0 and hi <= 0.60, unit="mm")
    v_seat = max(common_volume(s, seat4) for s in screws[:2])
    row("screw against the seat ring (head 0.02 off its cone): common volume", v_seat, "<= 0.02 mm3", ok=v_seat <= P["vol_tol"], unit="mm3")
    full, depth, dd = RIM["rim_thread"]
    z_tip = z_h + Ls
    eng_nom = (z_tip - 0.5) - (Z_BOSS + 0.4)
    z_tip_hi = Z_WEB_BOT + hi + Ls + RIM["rim_screw_len_tol"]
    z_tip_lo = Z_WEB_BOT + lo + Ls - RIM["rim_screw_len_tol"]
    z_boss_hi = Z_ROOF + RIM["rim_wall_tol"] - (BH + RIM["rim_boss_tol"][0])      # shortest boss, highest ring
    eng_min = (z_tip_lo - 0.5) - (z_boss_hi + 0.4)
    row("thread engaged in the boss: nominal / least (short screw, big head, short boss); lead-in 0.4 and point 0.5 not counted", "%.2f / %.2f" % (eng_nom, eng_min),
        ">= 4.5 nominal (1.5 d) / >= 3.6 least (1.2 d)", ok=eng_nom >= 4.5 and eng_min >= 3.6, unit="mm")
    z_full = Z_BOSS + full
    z_boss_lo = Z_ROOF - RIM["rim_wall_tol"] - BH                                  # longest boss, lowest ring
    row("screw tip to the end of the full thread: nominal / least (long screw, small head)", "%.2f / %.2f" % (z_full - z_tip, (z_boss_lo + full) - z_tip_hi + 0.0),
        ">= 0.3 / >= 0.15: the screw can never bottom", ok=z_full - z_tip >= 0.3 and (z_boss_lo + full) - z_tip_hi >= 0.15, unit="mm")
    row("tap drill: full diameter ends / point ends below the top face (the floor that keeps the top face unbroken)", "%.2f / %.2f" % (Z_TOP - (Z_BOSS + depth), Z_TOP - z_drill_tip),
        ">= 1.5 / >= 0.9", ok=Z_TOP - (Z_BOSS + depth) >= 1.5 and Z_TOP - z_drill_tip >= 0.9, unit="mm")
    row("room for the tap's lead between the full thread and the drill's full diameter", depth - full, ">= 0.75 (1.5 pitches: bottoming tap or thread mill)", ok=depth - full >= 0.75)
    v_thr = common_volume(screws[0], top4)
    row("screw against the top ring: common volume = the thread only (major dia 3.0 in the dia 2.5 tap drill)", v_thr, "info: %.1f expected" % (pi / 4 * (9 - dd ** 2) * (z_tip - Z_BOSS - 0.6)), unit="mm3")
    num.update(head_under_flush=(lo, hi), head_top_z=z_h, tip_z=z_tip, engaged=(eng_nom, eng_min), floor=(Z_TOP - (Z_BOSS + depth), Z_TOP - z_drill_tip))

    print("\nE. walls round the countersink and the pad (metal thickness = least distance between two cut-outs)")
    c0 = csk_tool(ANG[0], RIM["rim_csk"][0] + RIM["rim_csk"][1]).intersect(rect_profile(100.0, 200.0, Z_WEB_BOT - 0.5, Z_PAD + 1.0).revolve())
    w_pocket = min(min_distance(c0, pockets[0]), min_distance(c0, pockets[-1]))
    row("countersink (dia 6.9) to the nearest lightening pocket", w_pocket, ">= 0.8 [R1 6.3]", ok=w_pocket >= 0.8)
    gland_air = rect_profile(P["ring_r"][0], P["wall_r"][0], Z_WEB_TOP, Z_ROOF).revolve()
    w_gland = min_distance(c0, gland_air)
    row("countersink to the gland's floor corner (under S2 and the tube)", w_gland, ">= 0.8", ok=w_gland >= 0.8)
    out_air = rect_profile(lid_rim.R_OUT + P["rim_root_R"], P["ring_r"][1] + 5.0, Z_WEB_TOP, Z_ROOF).revolve()
    w_out = min_distance(c0, out_air)
    row("countersink to the brim's top face outside the band", w_out, ">= 0.8", ok=w_out >= 0.8)
    c_cone = cq.Solid.makeCone(RIM["rim_csk"][0] / 2, RIM["rim_csk"][2] / 2, (RIM["rim_csk"][0] - RIM["rim_csk"][2]) / 2, V(*polar_xy(RS, ANG[0]), Z_WEB_BOT), V(0, 0, 1))
    row("plain hole dia 3.4 left above the countersink's cone, in the pad", Z_PAD - (Z_WEB_BOT + (RIM["rim_csk"][0] - RIM["rim_csk"][2]) / 2), ">= 0.4", ok=Z_PAD - (Z_WEB_BOT + (RIM["rim_csk"][0] - RIM["rim_csk"][2]) / 2) >= 0.4)
    row("boss wall round the thread's major dia 3.0 / round the modelled tap drill dia 2.5", "%.2f / %.2f" % ((BD - 3.0) / 2, (BD - dd) / 2), ">= 0.8 / >= 0.8", ok=(BD - 3.0) / 2 >= 0.8, unit="mm")
    wmin = RIM["rim_stop_web"]
    row("stop web at mid-channel / pocket depth to width", "%.2f / %.2f" % (wmin, (Z_ROOF - Z_WEB_TOP) / W_CH), ">= 0.8 / <= 4", ok=wmin >= 0.8 and (Z_ROOF - Z_WEB_TOP) / W_CH <= 4.0, unit="")
    num.update(wall_csk_pocket=w_pocket, wall_csk_gland=w_gland, wall_csk_out=w_out)

    print("\nF. tolerances (arithmetic worst case)")
    h = Z_ROOF - Z_WEB_TOP
    gmin = (h - RIM["rim_wall_tol"]) - BH - RIM["rim_pad_h"]
    gmax = (h + RIM["rim_wall_tol"]) - (BH + RIM["rim_boss_tol"][0]) - (RIM["rim_pad_h"] + RIM["rim_pad_tol"][0])
    row("boss end to pad: least / most (wall 8.48 +-0.05, boss 7.00 0/-0.10, pad 1.25 0/-0.10)", "%.2f / %.2f" % (gmin, gmax), "> 0.10 / <= 0.50: the ring always closes on the walls",
        ok=gmin > 0.10 and gmax <= 0.50, unit="mm")
    side = (W_CH - BD) / 2
    row("boss to wall per side: nominal / least (boss circle +-0.05 on r, walls +-0.05 on r, boss dia 0/-0.1, place +-0.05)", "%.2f / %.2f" % (side, side - 0.15), "> 0.05", ok=side - 0.15 > 0.05, unit="mm")
    num.update(gap_minmax=(gmin, gmax))

    print("\nG. mass")
    m3s, m3t, m4s, m4t = seat3.Volume() * rho / 1000, top3.Volume() * rho / 1000, seat4.Volume() * rho / 1000, top4.Volume() * rho / 1000
    m_scr3 = by3["BP-17"].mass()
    m_scr4 = N * screws[0].Volume() * 7.93e-3
    row("seat ring M-D02: r3 -> r4", "%.1f -> %.1f" % (m3s, m4s), "info", unit="g")
    row("top ring M-D05: r3 -> r4", "%.1f -> %.1f" % (m3t, m4t), "info", unit="g")
    row("12 screws: r3 (M3 x 10, model) -> r4 (M3 x 8, solid)", "%.1f -> %.1f" % (m_scr3, m_scr4), "info", unit="g")
    gain = (m4s + m4t + m_scr4) - (m3s + m3t + m_scr3)
    row("rim metal and screws: r4 less r3", gain, "<= +15 g [task]", ok=gain <= 15.0, unit="g")
    num.update(mass=dict(seat_r3=m3s, top_r3=m3t, seat_r4=m4s, top_r4=m4t, screws_r3=m_scr3, screws_r4=m_scr4, gain=gain))

    print("\nH. stiffness (estimates, thin-rectangle sections as lid_rim.rim_numbers, E 68.9 GPa)")
    S = section_numbers()
    row("seat ring alone, out-of-plane bending: I r3 -> r4 (pocket %.0f, web %.0f, pad %.0f mm4)" % (S["I_pocket"], S["I_web"], S["I_pad"]), "%.0f -> %.0f" % (S["I_seat_r3"], S["I_seat_r4"]),
        "ratio %.3f; info (est.)" % S["seat_ratio"], unit="mm4")
    row("screwed-up rim: I (web, two walls, top ring), unchanged from r3", S["I_rim"], "= r3 (1,903)", ok=abs(S["I_rim"] - D3["rim"]["I_rim_new"]) < 1.0, unit="mm4")
    F = 1000.0
    As = 5.03
    row("screw tension at 0.6 N m (K 0.25, est.) / stress in the screw", "%.0f / %.0f" % (0.6 / (0.25 * 0.003), 0.6 / (0.25 * 0.003) / As), "info: A2-70 proof 450 MPa", unit="N / MPa")
    strip = pi * 3.0 * eng_min * 0.875 * 207.0
    row("thread strip load of 6061-T651 at the least engagement (shear 207 MPa, est.) against the screw's breaking load 3,520 N", strip, ">= 1.5 x 3,520", ok=strip >= 1.5 * 3520, unit="N")
    p = F * tan(radians(30.0)) / (pi * 3.0 * eng_min)
    ro, ri = BD / 2, 1.5
    hoop = p * (ro ** 2 + ri ** 2) / (ro ** 2 - ri ** 2)
    row("hoop stress in the boss wall at 1,000 N of screw tension (thick-wall formula, est.)", hoop, "<= 92 MPa (a third of 276 MPa yield)", ok=hoop <= 92.0, unit="MPa")
    shear = F / (pi * BD * P["top_t"])
    row("shear round the boss root in the 2.0 plate at 1,000 N", shear, "<= 55 MPa", ok=shear <= 55.0, unit="MPa")
    w = 0.2
    Lspan = 2 * pi * RS / N
    Ibeam = (P["top_r"][1] - P["top_r"][0]) * P["top_t"] ** 3 / 12
    sag = w * Lspan ** 4 / (384 * 68900.0 * Ibeam)
    row("top ring between two screws (%.1f mm) if the tube pushes up 0.2 N/mm (built-in ends)" % Lspan, sag, "<= 0.15 [lid 9 B]", ok=sag <= 0.15)
    num.update(section=S, strip_N=strip, hoop_MPa=hoop, sag=sag)

    bad = [r for r in rows if r[4] is False]
    print("\n%d rows, %d ok, %d FAILED, %d info" % (len(rows), sum(1 for r in rows if r[4] is True), len(bad), sum(1 for r in rows if r[4] is None)))
    json.dump(dict(RIM=RIM, numbers=num, rows=[dict(what=r[0], value=r[1], unit=r[2], limit=r[3], ok=r[4]) for r in rows]),
              open(os.path.join(HERE, "rim_r4_numbers.json"), "w"), indent=1, default=str)

    # ---------------------------------------------------------------------------------- pictures
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    col = dict(seat="#9fb4c7", top="#c9d3dc", screw="#7a5c2e", s1="#c0392b", s2="#e8e2d0", tube="#e3c9a0", glass="#bfe3f0")
    fig, axs = plt.subplots(1, 4, figsize=(23, 5.6), gridspec_kw=dict(width_ratios=[1.25, 1.0, 1.5, 1.35]))
    for ax, deg, ttl in ((axs[0], ANG[0], "Section through a screw (15 deg)"), (axs[1], ANG[0] + 13.0, "Section through a pocket (28 deg)")):
        L4.draw(ax, L4.section_polys(glass, deg), col["glass"], zorder=2)
        L4.draw(ax, L4.section_polys(by3["S1"].shape, deg), col["s1"], zorder=2)
        L4.draw(ax, L4.section_polys(by3["S2"].shape, deg), col["s2"], zorder=2)
        L4.draw(ax, L4.section_polys(by3["S3"].shape, deg), col["tube"], zorder=2)
        L4.draw(ax, L4.section_polys(seat4, deg), col["seat"], zorder=3)
        L4.draw(ax, L4.section_polys(top4, deg), col["top"], zorder=3)
        if deg == ANG[0]:
            L4.draw(ax, L4.section_polys(screws[0], deg), col["screw"], zorder=4)
        L4.finish(fig, ax, (134.0, 167.0, -74.0, -58.0), ttl, os.path.join(HERE, "rim_r4_sections.png"))
    ax = axs[0]
    L4.note(ax, (RS, Z_TOP), "top face: no holes", (150.5, -58.6))
    L4.note(ax, (RS + 1.9, Z_BOSS + 3.0), "boss dia 4.8 x 7.0\nM3-6H blind", (154.5, -62.5))
    L4.note(ax, (RS + 1.2, Z_PAD + 0.11), "0.23 air", (154.5, -66.0))
    L4.note(ax, (RS + 2.4, Z_PAD - 0.5), "pad: 2.45 of metal", (154.5, -67.6))
    L4.note(ax, (RS + 1.0, z_h + 0.3), "M3 x 8 flat head,\n0.2 under flush", (156.0, -73.75))
    L4.note(ax, (144.9, Z_ROOF), "hard stop z -61.32\n(both walls)", (135.2, -58.9))
    L4.note(ax, (141.0, -63.3), "tube S3", (136.2, -61.6))
    L4.note(ax, (142.0, -72.0), "S1 bonded over the heads", (134.3, -73.75))
    ax = axs[2]
    a0, a1 = ANG[0] - 6.0, ANG[0] + 6.0
    s0 = radians(6.0) * RS
    for shp, c, zo in ((seat4, col["seat"], 3), (top4, col["top"], 3), (screws[0], col["screw"], 4), (by3["S1"].shape, col["s1"], 2)):
        polys = [([(s - s0, z) for s, z in loop], hole) for loop, hole in L4.cyl_section_polys(shp, RS, a0, a1, -75.0, -57.0)]
        L4.draw(ax, polys, c, zorder=zo)
    L4.note(ax, (-RE - 1.2, -64.0), "stop web 2.5\n(full height)", (-14.5, -59.0))
    L4.note(ax, (-10.0, Z_WEB_TOP + 0.05), "pocket floor z -69.8", (-15.2, -73.6))
    L4.note(ax, (3.2, Z_PAD), "pad top z -68.55", (6.0, -73.6))
    L4.note(ax, (BD / 2, -65.0), "turn the ring this way\n(clockwise) to the stop  <--", (5.0, -59.0))
    L4.finish(fig, ax, (-15.5, 15.5, -74.0, -58.0), "Developed section along the screw circle r 148.15 (seen from outside)", os.path.join(HERE, "rim_r4_sections.png"),
              xlabel="along the channel from the screw axis (mm); + = counter-clockwise seen from above")
    ax = axs[3]
    zc = -65.0
    def swap(polys):                                         # a true view from above with the radius up the page: across = -y
        return [([(-y, x) for x, y in loop], hole) for loop, hole in polys]
    L4.draw(ax, swap(L4.plan_polys(seat4, zc, ANG[0])), col["seat"], zorder=3)
    L4.draw(ax, swap(L4.plan_polys(top4, zc, ANG[0])), col["top"], zorder=4)
    L4.draw(ax, swap(L4.plan_polys(screws[0], zc, ANG[0])), col["screw"], zorder=5)
    L4.draw(ax, swap(L4.plan_polys(by3["S3"].shape, zc, ANG[0])), col["tube"], zorder=2)
    L4.draw(ax, swap(L4.plan_polys(glass, zc, ANG[0])), col["glass"], zorder=2)
    L4.note(ax, (3.9, RS), "stop web", (8.0, 153.6))
    L4.note(ax, (-1.2, RS + 1.9), "boss dia 4.8 in the bay\n(0.25 all round)", (-11.6, 153.2))
    L4.note(ax, (-9.0, RS), "pocket", (-11.6, 147.0))
    L4.note(ax, (9.0, 144.9), "gland wall", (6.5, 141.2))
    L4.note(ax, (9.5, 151.4), "outer wall (the band)", (2.0, 155.0))
    L4.finish(fig, ax, (-12.0, 12.0, 139.5, 156.0), "Plan cut at z -65, seen from above (clockwise, the closing turn, is to the right)", os.path.join(HERE, "rim_r4_sections.png"),
              xlabel="along the channel (mm)", ylabel="r (mm)")
    print("wrote rim_r4_sections.png, rim_r4_numbers.json")
    return len(bad)


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
