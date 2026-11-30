"""P1 round r4: the rim with its twelve screws hidden. Geometry and strength check of the definition proto/docs/r4/R4_rim.md,
REVISION B (closed): stadium bosses 4.8 x 7.0 with a root radius R0.5, the bays' top edges broken 0.5 x 45, position
tolerances, the screw taken from bought/fasteners.py, strength rows for the lead's note C1, STEP round trip of both rings.

Builds the r4 seat ring M-D02 and top ring M-D05 from the r3 model's own profiles (proto/cad/p1/lid_rim.py is imported, not
changed) plus the r4 values in RIM below, puts the exact bought screw in, and prints clearances, overlaps, walls, masses and
the section and strength estimates. Writes rim_r4_sections.png and rim_r4_numbers.json beside this file.

    python3 proto/docs/r4/lid/rim_r4_check.py          (about 2 minutes)
"""
import json
import os
import sys
import tempfile
from math import cos, degrees, pi, radians, sin, sqrt, tan

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import r4_lid_lib as L4  # noqa: E402  (also puts proto/cad/p1 on the path)

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

import lid_glass  # noqa: E402
import lid_rim  # noqa: E402
from bought import fasteners as FAST  # noqa: E402  (brief 10.23: the only source of fastener geometry)
from lib import common_volume, compound, cut_all, cylinder, fuse_all, min_distance, polar_xy, rect_profile, rot, sector  # noqa: E402
from lid_lib import arc_slot_wire  # noqa: E402
from params import P  # noqa: E402

# ------------------------------------------------------------------------------------------ the r4 values (R4_rim.md section 8.2)
RIM = dict(
    rim_screw_r=148.15,              # screw circle = the middle of the channel between the gland wall (r 145.5) and the outer wall (r 150.8)
    rim_screw_pn="92125A128",        # McMaster-Carr: M3 x 0.5 x 8 flat head hex drive, 18-8 [R13 2.3]; the solid comes from bought/fasteners.py
    rim_screw=("M3", 8.0),
    rim_head=(6.0, 1.7, 2.0),        # head dia, head height, hex key [R13 2.3, McMaster table]: asserted against fasteners.py below
    rim_head_iso=(6.72, 1.86),       # ISO 10642 largest head (sharp dia at the head's top plane, height): information only (rev B: not a design case)
    rim_csk=(6.8, 0.1, 3.4),         # countersink dia at the seat ring's underside, its + tolerance, through hole dia
    rim_csk_ang=(90.0, 1.0),         # countersink angle and its +- tolerance (rev B: on the drawing)
    rim_pad_h=1.25,                  # pad: floor of the channel raised by this at each screw (metal under the head 1.2 + 1.25 = 2.45)
    rim_pad_tol=(-0.10, 0.0),        # pad height tolerance (it can only be lower: the boss must never land on it)
    rim_bay_len=4.0,                 # from the screw axis to where the lightening pocket begins (apex of its round end)
    rim_stop_web=2.5,                # full-height web left on the clockwise side of each boss, at mid-channel
    rim_boss=(4.8, 7.0, 7.0, 0.3, 0.5),   # rev B: STADIUM boss: width across the channel, length along it (round ends R2.4, the screw at its middle), height, end chamfer, root radius
    rim_boss_w_tol=(-0.05, 0.0),     # rev B: width 4.80 0 / -0.05 (least wall round the thread 0.80)
    rim_boss_h_tol=(-0.10, 0.0),     # height 7.00 0 / -0.10 (it can only be shorter)
    rim_boss_R_tol=(0.0, 0.1),       # root radius R0.5 +0.1 / 0 (brief 10.15: 0.5 or more)
    rim_bay_break=0.5,               # rev B: 0.5 x 45 (+0.1 / 0) on the top edges of each bay (both walls and the stop web's bay face), so that the R0.5 root clears them
    rim_thread=(6.5, 7.3, 2.5, 7.9), # blind M3-6H: full thread from the boss end (min); 118 deg tap drill, depth of its full diameter (max); tap drill dia; flat-bottomed hole allowed to this depth (max)
    rim_floor_min=0.85,              # solid metal that must stay between the hole's deepest point and the seen face (0.95 nominal, 0.90 with a 1.95 plate)
    rim_thread_major=3.10,           # largest major diameter of the tapped thread (est.): for the least wall
    rim_wall_tol=0.05,               # wall top above the web top 8.48 +-0.05 (unchanged)
    rim_plate_tol=0.05,              # top ring plate 2.00 +-0.05 (unchanged)
    rim_screw_len_tol=0.29,          # ISO 4759-1 js15 on a length of 8
    rim_tol=dict(circle_r=0.025,     # rev B: both circles dia 296.30 +-0.05 (holes and countersinks in the seat ring; bosses and threads in the top ring)
                 place=0.025,        # each hole, each boss, each bay end within dia 0.05 of its true place
                 csk_conc=0.05,      # each countersink concentric with its hole within 0.05 (cut after the part is turned over: picked up from the holes)
                 chan_r=0.025,       # channel faces dia 291.00 +-0.05 and dia 301.60 +-0.05
                 thread_ecc=0.025),  # thread concentric with its boss within dia 0.05
    rim_torque=(0.5, 0.4, 0.6),      # rev B: tightening torque N m: target, least, most ("long arm in the screw, turn by the short arm")
)

G = P["contact_gap"]
Z_WEB_BOT, Z_WEB_TOP, Z_ROOF, Z_TOP = lid_rim.Z_WEB_BOT, lid_rim.Z_WEB_TOP, lid_rim.Z_ROOF, lid_rim.Z_TOP
R_CH, W_CH = lid_rim.R_CH, lid_rim.W_CH
RE = P["rim_pocket_end_R"]
N = P["boss_n"]
ANG = [P["boss_angle0"] + 360.0 * k / N for k in range(N)]
RS = RIM["rim_screw_r"]
Z_PAD = Z_WEB_TOP + RIM["rim_pad_h"]
BW, BL, BH, BCH, BRR = RIM["rim_boss"]
BC = (BL - BW) / 2.0                                        # half distance between the centres of the stadium's two round ends (1.10)
BRK_BAY = RIM["rim_bay_break"]
Z_BOSS = Z_ROOF - BH
DPM = degrees(1.0 / R_CH)                                   # degrees per mm along the channel's mid circle
DA_BC = BC * DPM
DA_P0 = (RIM["rim_bay_len"] + RE) * DPM                     # pocket start (centre of its round end) after the screw axis
DA_P1 = (BC + 2 * RE + RIM["rim_stop_web"]) * DPM           # pocket end (centre of its round end) before the next screw axis
assert abs(RS - R_CH) < 1e-9, "the screw circle is the channel's mid circle"
FS = FAST.get(RIM["rim_screw_pn"])
assert (FS.head_d, FS.head_h, FS.key, FS.length) == (RIM["rim_head"][0], RIM["rim_head"][1], RIM["rim_head"][2], RIM["rim_screw"][1]), "RIM agrees with bought/fasteners.py"

# material data (handbook values, est.; as the physics review)
E_AL, YIELD_AL, SHEAR_AL = 68900.0, 276.0, 207.0            # 6061-T651 at room temperature, MPa
YIELD_AL_200C = 103.0                                       # after 10,000 h at 204 C (the cautious value)
BREAK_A2_70, BREAK_70KSI = 700.0 * 5.03, 483.0 * 5.03       # M3 stress area 5.03 mm2: 3,521 N or 2,430 N (which one 92125A128 is: UNCONFIRMED)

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
    # rev B: the bay's clockwise round end is centred on the boss's clockwise round end (BC before the screw axis); its top edges carry the 0.5 x 45 break
    bays = [slot_tool(a - DA_BC, a + DA_P0, Z_PAD, P["rim_pocket_floor_R"], BRK_BAY) for a in ANG]
    body = cut_all(body, pockets + bays, sequential=True)
    body = cut_all(body, [csk_tool(a) for a in ANG], sequential=True)
    body = cut_all(body, [lid_rim.vent_tool(k) for k in range(P["rim_vent"][0])])
    return body, pockets, bays


def boss_solid(a, dr=0.0):
    """Stadium boss (an arc slot along the channel, the screw axis at its middle), from the boss end up to 0.4 inside the plate; end
    chamfered. Without the root radius (that is rolled on the fused top ring). dr moves it radially (tolerance cases)."""
    w = arc_slot_wire(R_CH + dr, BW / 2.0, a - DA_BC, a + DA_BC)
    s = w.extrude(BH + 0.4).val().translate(V(0, 0, Z_BOSS))
    return cq.Workplane(obj=s).faces("<Z").edges().chamfer(BCH).val()


def blind_hole(a):
    full, depth, dd, _ = RIM["rim_thread"]
    x, y = polar_xy(RS, a)
    tip = (dd / 2) / tan(radians(59.0))                    # 118 deg drill point
    h = cylinder(dd / 2, Z_BOSS - 0.2, Z_BOSS + depth, x, y)
    h = h.fuse(cq.Solid.makeCone(dd / 2, 0.0, tip, V(x, y, Z_BOSS + depth), V(0, 0, 1)))
    h = h.fuse(cq.Solid.makeCone(1.65, dd / 2, 1.65 - dd / 2, V(x, y, Z_BOSS), V(0, 0, 1)))       # lead-in 0.4 x 45 to dia 3.3
    return h, Z_BOSS + depth + tip


def root_edges(body):
    """The edges where the 12 bosses meet the plate's underside."""
    out = []
    for e in body.Edges():
        vs = e.Vertices()
        if vs and abs(e.Center().z - Z_ROOF) < 1e-6 and all(
                abs(v.Z - Z_ROOF) < 1e-6 and P["wall_r"][1] - 0.2 < (v.X ** 2 + v.Y ** 2) ** 0.5 < lid_rim.R_OW_IN + 0.2 for v in vs):
            out.append(e)
    return out


def build_top_ring_r4(root_R=None, dr=0.0, holes=True):
    root_R = BRR if root_R is None else root_R
    body = lid_rim.top_ring_profile().revolve()            # the r3 plate: bore, edges, thickness; NO countersinks, NO holes
    plate_v = body.Volume()
    body = fuse_all(body, [boss_solid(a, dr) for a in ANG])
    edges = root_edges(body)
    assert len(edges) == 4 * N, "4 root edges per boss expected, found %d" % len(edges)
    body = body.fillet(root_R, edges)                      # root radius all round every boss
    hs = [blind_hole(a) for a in ANG]
    if holes:
        body = cut_all(body, [h for h, _ in hs], sequential=True)
    return body, plate_v, hs[0][1]


def step_round_trip(shape, name):
    """Write the solid as STEP and read it back: (valid, number of solids, volume difference, surface difference, face count difference)."""
    d = tempfile.mkdtemp(prefix="rim_r4_")
    p = os.path.join(d, name + ".step")
    cq.exporters.export(cq.Workplane(obj=shape), p)
    back = cq.importers.importStep(p).val()
    return back.isValid(), len(back.Solids()), back.Volume() - shape.Volume(), back.Area() - shape.Area(), len(back.Faces()) - len(shape.Faces())


def head_top_z(csk_d, dk_theo):
    """z of the head's flat top when its 90 deg cone sits on the countersink's cone. dk_theo = sharp diameter of the head's cone
    at its top plane (d + 2 k)."""
    return Z_WEB_BOT + (csk_d - dk_theo) / 2.0


def screw_solid(a, z_head_top):
    """The bought screw from bought/fasteners.py (flat heads: z_face = the head's flat top; shank towards +z)."""
    x, y = polar_xy(RS, a)
    return FAST.solid(RIM["rim_screw_pn"], x, y, z_head_top, up=True)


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
    sect = 2 * pi * R_CH / N
    # lengths of equal area along the mid circle
    L_web3 = P["rim_web_min"] + 2 * RE - W_CH * pi / 4.0                       # r3 web 6.5 between two round pocket ends
    L_web4 = RIM["rim_stop_web"] + 2 * RE - W_CH * pi / 4.0                    # r4 stop web 2.5
    L_pad4 = BC + RIM["rim_bay_len"] + RE * pi / 4.0 + (RE - RE * pi / 4.0)    # bay: half round end + straight (BC before the axis to 4.0 after) + the pocket's round end
    f3w = L_web3 / sect
    f4w, f4p = L_web4 / sect, L_pad4 / sect
    I3 = 1.0 / ((1 - f3w) / I_pocket + f3w / I_web)
    I4 = 1.0 / ((1 - f4w - f4p) / I_pocket + f4w / I_web + f4p / I_pad)
    return dict(I_pocket=I_pocket, I_web=I_web, I_pad=I_pad, I_seat_r3=I3, I_seat_r4=I4, seat_ratio=I4 / I3,
                I_rim=inertia([web, wall(tw), wall(to), topr]), L_web_r3=L_web3, L_web_r4=L_web4, L_pad_r4=L_pad4)


def boss_section(w, length, d_hole):
    """Stadium section less the thread: area, I for a radial load (bending across the channel), I for a load along the channel."""
    r, s = w / 2.0, length - w
    a_full = w * s + pi * r * r
    a_hole = pi * d_hole ** 2 / 4.0
    i_circ = pi * r ** 4 / 4.0
    i_hole = pi * d_hole ** 4 / 64.0
    i_rad = s * w ** 3 / 12.0 + i_circ - i_hole                                 # neutral axis along the channel
    yh = 4.0 * r / (3.0 * pi)
    i_half = (pi / 8.0 - 8.0 / (9.0 * pi)) * r ** 4
    i_tan = w * s ** 3 / 12.0 + 2.0 * (i_half + (pi * r * r / 2.0) * (s / 2.0 + yh) ** 2) - i_hole   # neutral axis across the channel
    return a_full - a_hole, i_rad, i_tan


def preload(torque_Nm, mu):
    """Screw tension from the tightening torque: thread pitch, thread friction and the friction of the 90 deg head on its cone."""
    d2, pitch = 2.675, 0.5
    r_cone = (RIM["rim_head"][0] + RIM["rim_csk"][2]) / 4.0
    k = pitch / (2 * pi) + mu * d2 / (2 * cos(radians(30.0))) + mu * r_cone / sin(radians(45.0))
    return 1000.0 * torque_Nm / k


# ------------------------------------------------------------------------------------------ main
def main():
    print("building the r3 rim (unchanged model) ...")
    glass = lid_glass.build()[0][0].shape
    parts3, D3 = lid_rim.build(glass=glass)
    by3 = {p.pn: p for p in parts3}
    seat3, top3 = by3["M-D02"].shape, by3["M-D05"].shape
    print("building the r4 rim (revision B) ...")
    seat4, pockets, bays = build_seat_ring_r4()
    top4, plate_v, z_drill_tip = build_top_ring_r4()
    dk, k, key = RIM["rim_head"]
    z_h = head_top_z(RIM["rim_csk"][0], 3.0 + 2 * k)
    Ls = RIM["rim_screw"][1]
    screws = [screw_solid(a, z_h - 0.02) for a in ANG]
    rho = P["rho"]["AL"]
    num = {}
    T = RIM["rim_tol"]

    print("\nA. solids")
    for nm, s in (("seat ring M-D02 r4", seat4), ("top ring M-D05 r4", top4), ("screw %s (bought/fasteners.py)" % RIM["rim_screw_pn"], screws[0])):
        row("%s: valid, one solid" % nm, "%s / %d" % (s.isValid(), len(s.Solids())), "True / 1", ok=s.isValid() and len(s.Solids()) == 1, unit="")
    for nm, s in (("seat ring", seat4), ("top ring", top4)):
        okv, ns, dv, dar, dfc = step_round_trip(s, nm.replace(" ", "_"))
        row("%s written as STEP and read back: valid / solids / faces lost or gained / volume and surface difference" % nm, "%s / %d / %d / %.3f mm3, %.3f mm2" % (okv, ns, dfc, dv, dar),
            "True / 1 / 0 / within 20 parts in a million (%.1f mm3)" % (2e-5 * s.Volume()), ok=okv and ns == 1 and dfc == 0 and abs(dv) <= 2e-5 * s.Volume() and abs(dar) <= 2e-5 * s.Area(), unit="")

    print("\nB. what must not change")
    brk = max(P["rim_pocket_break"], BRK_BAY)
    zone = rect_profile(P["wall_r"][1] - 0.001, lid_rim.R_OW_IN + 0.001, Z_WEB_TOP - 0.001, Z_ROOF + 0.5).revolve()       # the channel between the walls
    zone = zone.fuse(rect_profile(P["wall_r"][1] - brk - 0.01, lid_rim.R_OW_IN + brk + 0.01, Z_ROOF - brk - 0.01, Z_ROOF + 0.5).revolve())   # and the breaks on its top edges (0.2; 0.5 at the bays)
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

    print("\nC. bosses in the channel (stadium %.1f x %.1f, root R%.1f; bay edges broken %.1f x 45)" % (BW, BL, BRR, BRK_BAY))
    below_root = rect_profile(100.0, 200.0, Z_BOSS - 1.0, Z_ROOF - max(BRR, BRK_BAY) - 0.02).revolve()
    root_zone = rect_profile(100.0, 200.0, Z_ROOF - BRR - 0.05, Z_ROOF - 0.001).revolve()
    near0 = sector(140.0, 156.0, Z_BOSS - 1.0, Z_ROOF + 0.4, ANG[0], 12.0)
    boss0 = boss_solid(ANG[0]).intersect(below_root)        # the boss's straight part, below its root radius and below the bay's edge break
    row("top ring on the seat ring: common volume (it rests on the wall and web tops; root radii clear of the broken edges)", common_volume(top4, seat4), "<= 0.02 mm3",
        ok=common_volume(top4, seat4) <= P["vol_tol"], unit="mm3")
    d_pad = min_distance(boss0, seat4)
    row("boss end to the pad (nominal)", d_pad, "0.23 (0.18 to 0.48 with the tolerances)", ok=abs(d_pad - (Z_BOSS - Z_PAD)) < 0.005)
    d_wall = min_distance(boss0.intersect(rect_profile(100.0, 200.0, Z_PAD + 0.6, Z_ROOF).revolve()), seat4)
    row("boss to the nearest wall or stop web (boss centred on the screw axis)", d_wall, ">= 0.20", ok=d_wall >= 0.20)
    root0 = top4.intersect(near0).intersect(root_zone)      # the root radius of one boss
    d_root = min_distance(root0, seat4)
    row("root radius R%.1f to the bay's broken top edges (%.1f x 45), boss in its nominal place" % (BRR, BRK_BAY), d_root, ">= 0.15", ok=d_root >= 0.15)
    worst_side = (W_CH - BW) / 2 - T["chan_r"] - T["circle_r"] - T["place"] - T["place"] - T["csk_conc"]
    for sgn in (+1, -1):
        topw = build_top_ring_r4(root_R=BRR + RIM["rim_boss_R_tol"][1], dr=sgn * ((W_CH - BW) / 2 - worst_side), holes=False)[0]
        cv = common_volume(topw, seat4)
        dw = min_distance(topw.intersect(near0).intersect(rect_profile(100.0, 200.0, Z_ROOF - BRR - 0.15, Z_ROOF - 0.001).revolve()), seat4)
        row("worst case: root R%.1f, bosses %.3f %s of their place (%.3f left to the wall): common volume / root to the broken edge" % (
            BRR + RIM["rim_boss_R_tol"][1], (W_CH - BW) / 2 - worst_side, "outward" if sgn > 0 else "inward", worst_side), "%.4f / %.3f" % (cv, dw),
            "<= 0.02 mm3 / > 0: the ring still drops flat onto the walls", ok=cv <= P["vol_tol"] and dw > 0.0, unit="")
    step = degrees(0.01 / RS)
    turn_cw = None
    for i in range(0, 200):
        if common_volume(rot(boss0, -i * step), seat4) > 1e-4 or min_distance(rot(boss0, -i * step), seat4) < 1e-4:
            turn_cw = i * 0.01
            break
    row("top ring turned clockwise (seen from above): travel of the boss past its place until it meets the stop web", turn_cw, "0.20 to 0.30 (the screws pull the ring back as they seat)",
        ok=turn_cw is not None and 0.20 <= turn_cw <= 0.30)
    ride = common_volume(rot(top4.intersect(near0), -degrees((turn_cw - 0.02) / RS)), seat4) if turn_cw else float("nan")
    row("at the stop (0.02 before contact): the root radius does not ride on the stop web's edge: common volume", ride, "<= 0.02 mm3", ok=ride <= P["vol_tol"], unit="mm3")
    free_ccw = (360.0 / N) / DPM - (BC + 2 * RE + RIM["rim_stop_web"]) - (RE - BW / 2) - BC
    row("the other way: free travel until the boss meets the back of the next stop web (holes then show no thread)", free_ccw, "info")
    lands = []
    for r0, r1 in ((P["wall_r"][0] - 0.05, P["wall_r"][1] + 0.05), (lid_rim.R_OW_IN - 0.05, lid_rim.R_OUT + 0.05)):
        w_deg = 2.0 * DPM
        v = seat4.intersect(sector(r0, r1, Z_ROOF - 0.01, Z_ROOF + 0.1, ANG[0] + 1.0 * DPM, w_deg)).Volume()
        lands.append(v / 0.01 / (2.0 * 0.5 * (r0 + r1) / R_CH))
    row("hard-stop land left on the wall tops beside a boss: gland wall / outer wall", "%.2f / %.2f" % tuple(lands), ">= 0.35 each (0.2-break lands elsewhere: 0.8 / 0.7)",
        ok=min(lands) >= 0.35, unit="mm")
    num.update(boss_pad_gap=d_pad, boss_wall_gap=d_wall, boss_root_gap=d_root, stop_travel=turn_cw, lands=lands, boss_wall_worst=worst_side)

    print("\nD. screw %s (M3 x 8, head %.1f x %.1f) in the countersink dia %.1f" % (RIM["rim_screw_pn"], dk, k, RIM["rim_csk"][0]))
    row("head top under the seat ring's underside (sunk into the part), McMaster head 6.0 x 1.7, everything nominal", z_h - Z_WEB_BOT, "0.0 to 0.3 under flush [brief 10.23 item 5]",
        ok=0.0 <= z_h - Z_WEB_BOT <= 0.3)
    # rev B: the stack for the bought head: countersink diameter, angles (countersink 90 +-1, head 88 to 92), head off-centre in its countersink
    band = k - (dk - 3.0) / 2.0

    def under(csk_d, csk_half, head_half, ecc):
        if head_half >= csk_half:                           # the head's rim (dia dk) touches first
            return (csk_d - dk) / 2.0 / tan(radians(csk_half)) - band - ecc
        dh = RIM["rim_csk"][2]                              # the hole's edge touches the head's cone
        return (csk_d - dh) / 2.0 / tan(radians(csk_half)) - (dk - dh) / 2.0 / tan(radians(head_half)) - band - ecc
    ecc_max = T["csk_conc"]
    us = [under(c, 45.0 + sa * RIM["rim_csk_ang"][1] / 2.0, hh, e) for c in (RIM["rim_csk"][0], RIM["rim_csk"][0] + RIM["rim_csk"][1])
          for sa in (-1, 0, 1) for hh in (44.0, 45.0, 46.0) for e in (0.0, ecc_max)]
    row("the bought head over the countersink's diameter and angle, the head's angle (88 to 92 deg) and %.2f off-centre: least / most under flush" % ecc_max,
        "%.2f / %.2f" % (min(us), max(us)), "> 0 (never proud) / <= 0.30", ok=min(us) > 0 and max(us) <= 0.30, unit="mm")
    cases = []
    for csk in (RIM["rim_csk"][0], RIM["rim_csk"][0] + RIM["rim_csk"][1]):
        for nm, dth in (("McMaster 6.0 x 1.7", 3.0 + 2 * 1.7), ("ISO 10642 largest 6.72", RIM["rim_head_iso"][0]), ("small head 5.7 x 1.45 (est.)", 3.0 + 2 * 1.45)):
            cases.append((csk, nm, head_top_z(csk, dth) - Z_WEB_BOT))
    lo, hi = min(c[2] for c in cases), max(c[2] for c in cases)
    row("for information, any ISO 10642 head, nominal angles, centred (least / most); with the angles and 0.05 off-centre the largest ISO head is 0.10 PROUD: only %s is used" % RIM["rim_screw_pn"],
        "%.2f / %.2f" % (lo, hi), "info", unit="mm")
    v_seat = max(common_volume(s, seat4) for s in screws[:2])
    row("screw against the seat ring (head 0.02 off its cone): common volume", v_seat, "<= 0.02 mm3", ok=v_seat <= P["vol_tol"], unit="mm3")
    full, depth, dd, depth_flat = RIM["rim_thread"]
    lo_b, hi_b = min(us), max(us)                           # the bought head's range
    z_tip = z_h + Ls
    eng_nom = (z_tip - 0.5) - (Z_BOSS + 0.4)
    z_tip_hi = Z_WEB_BOT + max(hi, hi_b) + Ls + RIM["rim_screw_len_tol"]
    z_tip_lo = Z_WEB_BOT + min(lo, lo_b) + Ls - RIM["rim_screw_len_tol"]
    z_boss_hi = Z_ROOF + RIM["rim_wall_tol"] - (BH + RIM["rim_boss_h_tol"][0])    # shortest boss, highest ring
    eng_min = (z_tip_lo - 0.5) - (z_boss_hi + 0.4)
    row("thread engaged in the boss: nominal / least (short screw, head high, short boss); lead-in 0.4 and point 0.5 not counted", "%.2f / %.2f" % (eng_nom, eng_min),
        ">= 4.5 nominal (1.5 d) / >= 3.6 least (1.2 d)", ok=eng_nom >= 4.5 and eng_min >= 3.6, unit="mm")
    z_full = Z_BOSS + full
    z_boss_lo = Z_ROOF - RIM["rim_wall_tol"] - BH                                  # longest boss, lowest ring
    row("screw tip to the end of the full thread: nominal / least (long screw, head deep)", "%.2f / %.2f" % (z_full - z_tip, (z_boss_lo + full) - z_tip_hi + 0.0),
        ">= 0.3 / >= 0.15: the screw can never bottom", ok=z_full - z_tip >= 0.3 and (z_boss_lo + full) - z_tip_hi >= 0.15, unit="mm")
    tiph = (dd / 2) / tan(radians(59.0))
    into_plate = depth - BH                                 # how far the drill's full diameter may enter the plate (0.30): the drawing dimensions it from the underside
    floor_nom = Z_TOP - z_drill_tip
    floor_min = (P["top_t"] - RIM["rim_plate_tol"]) - into_plate - tiph
    row("118 deg tap drill: metal left under the seen face, over the full diameter / over the point (nominal) / over the point (thin plate 1.95)",
        "%.2f / %.2f / %.2f" % (Z_TOP - (Z_BOSS + depth), floor_nom, floor_min), ">= 1.5 / >= 0.9 / >= %.2f (the drawing's floor)" % RIM["rim_floor_min"], ok=Z_TOP - (Z_BOSS + depth) >= 1.5 and floor_nom >= 0.9 and floor_min >= RIM["rim_floor_min"], unit="mm")
    flat_into = depth_flat - BH
    row("allowed instead: flat-bottomed hole to %.1f from the boss end: metal left under the seen face, nominal / thin plate" % depth_flat,
        "%.2f / %.2f" % (P["top_t"] - flat_into, P["top_t"] - RIM["rim_plate_tol"] - flat_into), ">= %.2f" % RIM["rim_floor_min"], ok=P["top_t"] - RIM["rim_plate_tol"] - flat_into >= RIM["rim_floor_min"], unit="mm")
    run_pt = (depth - full, depth - full + RIM["rim_boss_h_tol"][0])
    run_fl = (depth_flat - full, depth_flat - full + RIM["rim_boss_h_tol"][0])
    row("room for the tap's lead beyond the full thread: pointed drill (nominal / short boss), flat-bottomed (nominal / short boss)",
        "%.2f / %.2f, %.2f / %.2f" % (run_pt + run_fl), ">= 0.70 (1.4 pitches: bottoming tap or thread mill); >= 1.25 (2.5 pitches: a blind-hole machine tap)",
        ok=run_pt[1] >= 0.70 - 1e-9 and run_fl[1] >= 1.25, unit="mm")
    # the arrival check of the bare top ring: a rim screw run into a bare boss until its head touches the boss end
    mouth_d = dd + 2 * 0.4
    bare_tip = Ls - k + (mouth_d - 3.0) / 2.0
    row("arrival check, bare top ring: a rim screw run in until its head touches the boss end: tip depth nominal / long screw; its full thread needs",
        "%.2f / %.2f; %.2f" % (bare_tip, bare_tip + RIM["rim_screw_len_tol"], bare_tip + RIM["rim_screw_len_tol"] - 0.5),
        "full thread needed <= 6.5; tip <= 7.3 (it cannot bottom in a good hole: a gap under the head means a short thread)",
        ok=bare_tip + RIM["rim_screw_len_tol"] - 0.5 <= full and bare_tip + RIM["rim_screw_len_tol"] <= depth, unit="mm")
    v_thr = common_volume(screws[0], top4)
    row("screw against the top ring: common volume = the thread only (major dia 3.0 in the dia 2.5 tap drill)", v_thr, "info: about %.1f expected" % (pi / 4 * (9 - dd ** 2) * (z_tip - Z_BOSS - 0.6)), unit="mm3")
    outside = screws[0].intersect(top4).cut(cylinder(1.51, Z_BOSS - 1.0, Z_TOP, *polar_xy(RS, ANG[0]))).Volume()
    row("the same: any of it outside the thread's cylinder dia 3.0", outside, "<= 0.02 mm3", ok=outside <= P["vol_tol"], unit="mm3")
    num.update(head_under_flush_bought=(lo_b, hi_b), head_under_flush_any=(lo, hi), head_top_z=z_h, tip_z=z_tip, engaged=(eng_nom, eng_min),
               floor=(Z_TOP - (Z_BOSS + depth), floor_nom, floor_min), tap_lead=(run_pt, run_fl))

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
    row("plain hole dia 3.4 left above the countersink's cone, in the pad", Z_PAD - (Z_WEB_BOT + (RIM["rim_csk"][0] - RIM["rim_csk"][2]) / 2), ">= 0.4", ok=Z_PAD - (Z_WEB_BOT + (RIM["rim_csk"][0] - RIM["rim_csk"][2]) / 2) >= 0.4)
    wall_nom = (BW - 3.0) / 2
    wall_min = (BW + RIM["rim_boss_w_tol"][0] - RIM["rim_thread_major"]) / 2 - T["thread_ecc"]
    wall_along = BC + BW / 2 - RIM["rim_thread_major"] / 2
    row("boss wall round the thread: across the channel nominal / least (narrow boss, thread major %.2f, %.3f off-centre) / along the channel" % (RIM["rim_thread_major"], T["thread_ecc"]),
        "%.2f / %.2f / %.2f" % (wall_nom, wall_min, wall_along), ">= 0.8 [R1 6.3]", ok=wall_min >= 0.8 - 1e-9, unit="mm")
    wmin = RIM["rim_stop_web"]
    row("stop web at mid-channel / pocket depth to width", "%.2f / %.2f" % (wmin, (Z_ROOF - Z_WEB_TOP) / W_CH), ">= 0.8 / <= 4", ok=wmin >= 0.8 and (Z_ROOF - Z_WEB_TOP) / W_CH <= 4.0, unit="")
    num.update(wall_csk_pocket=w_pocket, wall_csk_gland=w_gland, wall_csk_out=w_out, boss_wall=(wall_nom, wall_min, wall_along))

    print("\nF. tolerances (arithmetic worst case)")
    h = Z_ROOF - Z_WEB_TOP
    gmin = (h - RIM["rim_wall_tol"]) - BH - RIM["rim_pad_h"]
    gmax = (h + RIM["rim_wall_tol"]) - (BH + RIM["rim_boss_h_tol"][0]) - (RIM["rim_pad_h"] + RIM["rim_pad_tol"][0])
    row("boss end to pad: least / most (wall 8.48 +-0.05, boss 7.00 0/-0.10, pad 1.25 0/-0.10)", "%.2f / %.2f" % (gmin, gmax), "> 0.10 / <= 0.50: the ring always closes on the walls",
        ok=gmin > 0.10 and gmax <= 0.50, unit="mm")
    side = (W_CH - BW) / 2
    row("boss to wall per side: nominal / least (channel face 0.025, boss circle 0.025, boss place 0.025, hole place 0.025, countersink on its hole 0.05)",
        "%.3f / %.3f" % (side, worst_side), ">= 0.10", ok=worst_side >= 0.10 - 1e-9, unit="mm")
    mism = 2 * T["circle_r"]
    row("largest mismatch between the countersinks' circle and the threads' circle, on the radius (both dia 296.30 +-0.05)", mism, "<= 0.05 (it bends every boss the same way: section H)",
        ok=mism <= 0.05 + 1e-9)
    stop_rng = (side - 2 * T["place"] - T["csk_conc"] / 2.0, side + 2 * T["place"] + T["csk_conc"] / 2.0)
    row("boss to its stop web once the screws have centred the ring: least / most", "%.3f / %.3f" % stop_rng, "> 0.10 (no boss is pinched against its stop)", ok=stop_rng[0] > 0.10, unit="mm")
    num.update(gap_minmax=(gmin, gmax), circle_mismatch=mism)

    print("\nG. mass")
    m3s, m3t, m4s, m4t = seat3.Volume() * rho / 1000, top3.Volume() * rho / 1000, seat4.Volume() * rho / 1000, top4.Volume() * rho / 1000
    m_scr3 = by3["BP-17"].mass()
    m_scr4 = N * FAST.mass(RIM["rim_screw_pn"])
    row("seat ring M-D02: r3 -> r4", "%.1f -> %.1f" % (m3s, m4s), "info", unit="g")
    row("top ring M-D05: r3 -> r4", "%.1f -> %.1f" % (m3t, m4t), "info", unit="g")
    row("12 screws: r3 (M3 x 10, model) -> r4 (M3 x 8, fasteners.py)", "%.1f -> %.1f" % (m_scr3, m_scr4), "info", unit="g")
    gain = (m4s + m4t + m_scr4) - (m3s + m3t + m_scr3)
    row("rim metal and screws: r4 less r3", gain, "<= +15 g [task]", ok=gain <= 15.0, unit="g")
    num.update(mass=dict(seat_r3=m3s, top_r3=m3t, seat_r4=m4s, top_r4=m4t, screws_r3=m_scr3, screws_r4=m_scr4, gain=gain))

    print("\nH. stiffness and strength (estimates; 6061-T651: E 68.9 GPa, yield 276 MPa, shear 207 MPa; yield 103 MPa after long time at 204 C)")
    S = section_numbers()
    row("seat ring alone, out-of-plane bending: I r3 -> r4 (pocket %.0f, web %.0f, pad %.0f mm4)" % (S["I_pocket"], S["I_web"], S["I_pad"]), "%.0f -> %.0f" % (S["I_seat_r3"], S["I_seat_r4"]),
        "ratio %.3f; info (est.)" % S["seat_ratio"], unit="mm4")
    row("screwed-up rim: I (web, two walls, top ring), unchanged from r3", S["I_rim"], "= r3 (1,903)", ok=abs(S["I_rim"] - D3["rim"]["I_rim_new"]) < 1.0, unit="mm4")
    Tq, Tq_lo, Tq_hi = RIM["rim_torque"]
    F_lo, F_nom, F_hi = preload(Tq_lo, 0.25), preload(Tq, 0.15), preload(Tq_hi, 0.10)
    row("screw tension from the torque (pitch, thread friction, cone friction): %.1f N m dry (0.25) / %.1f N m (0.15) / %.1f N m greased (0.10)" % (Tq_lo, Tq, Tq_hi),
        "%.0f / %.0f / %.0f" % (F_lo, F_nom, F_hi), "info: A2-70 breaks at %.0f N, a 70 ksi screw at %.0f N" % (BREAK_A2_70, BREAK_70KSI), unit="N")
    row("the same against what tries to open the joint (tube 15.5 N, flat drop 49 N per screw): least tension / 49", F_lo / 49.0, ">= 5", ok=F_lo / 49.0 >= 5.0, unit="x")
    # thread strip: internal thread shear area ASn = pi n Le d_min [1/(2n) + 0.57735 (d_min - D2_max)], M3 x 0.5 6H/6g
    as_n = pi * (1 / 0.5) * eng_min * 2.874 * (0.5 / 2 + 0.57735 * (2.874 - 2.775))
    strip = as_n * SHEAR_AL
    row("thread strip load of the boss at the least engagement %.2f (shear area %.1f mm2 x 207 MPa): against the largest tension / A2-70 screw / 70 ksi screw" % (eng_min, as_n),
        "%.0f N: %.1f x / %.2f x / %.2f x" % (strip, strip / F_hi, strip / BREAK_A2_70, strip / BREAK_70KSI), ">= 3 x the largest tension; the screw breaks first (> 1.0 x)",
        ok=strip / F_hi >= 3.0 and strip / BREAK_A2_70 > 1.0, unit="")
    a_net, i_rad, i_tan = boss_section(BW + RIM["rim_boss_w_tol"][0], BL, RIM["rim_thread_major"])
    a_rnd, i_rnd, _ = boss_section(4.70, 4.70, RIM["rim_thread_major"])          # revision A's round boss at its least size, for comparison
    hot = F_hi + 280.0                                       # + the clamp's gain at 225 K above room (physics review, est.)
    row("boss in tension beside the thread: net area (rev A round boss %.1f) / stress at the largest tension / on gas at 200 C with the hot tension %.0f N" % (a_rnd, hot),
        "%.1f mm2 / %.0f / %.0f MPa" % (a_net, F_hi / a_net, hot / a_net), "<= 92 MPa cold (yield / 3) / <= %.0f MPa hot" % YIELD_AL_200C,
        ok=F_hi / a_net <= 92.0 and hot / a_net <= YIELD_AL_200C, unit="")
    kt = 1.75                                                # shoulder fillet R0.5 on a 4.8 boss (est., read from the standard charts)
    row("peak stress at the root radius R0.5 (Kt %.2f, est.) at the largest tension" % kt, kt * F_hi / a_net, "<= 138 MPa (yield / 2)", ok=kt * F_hi / a_net <= 138.0, unit="MPa")
    arm = 4.3                                                # root to the middle of the engaged thread
    f_wedge = 4900.0 * mism                                  # the two rings resist a circle mismatch with 4,900 N per mm, per screw (physics review, est.)
    s_wedge = f_wedge * arm * (BW / 2) / i_rad
    row("circle mismatch %.2f: side load on each boss / bending at its root / with the tension / peak with Kt" % mism,
        "%.0f N / %.0f / %.0f / %.0f MPa" % (f_wedge, s_wedge, s_wedge + F_hi / a_net, kt * (s_wedge + F_hi / a_net)), "peak <= 276 MPa (yield)",
        ok=kt * (s_wedge + F_hi / a_net) <= YIELD_AL, unit="")
    fy_rad = YIELD_AL * i_rad / ((BW / 2) * arm)
    fy_tan = YIELD_AL * i_tan / ((BL / 2) * arm)
    fy_rnd = YIELD_AL * i_rnd / (2.35 * arm)
    side_cap = 12 * 0.5 * (fy_rad + fy_tan) + 12 * F_nom * 0.3
    row("boss bent sideways by its screw: first yield across the channel / along it (rev A round boss %.0f N)" % fy_rnd, "%.0f / %.0f" % (fy_rad, fy_tan), "info", unit="N")
    row("drop on the band's edge: side load the joint carries before the first boss yields (friction 0.3 x 12 screws + 12 bosses)", side_cap,
        "info: rev A about 10,400 N; r3 about 25,000 N; after 0.25 mm of slip the bosses bear on the walls", unit="N")
    p = F_hi * tan(radians(30.0)) / (pi * 3.0 * eng_min)
    ro, ri = (BW + RIM["rim_boss_w_tol"][0]) / 2, RIM["rim_thread_major"] / 2
    hoop = p * (ro ** 2 + ri ** 2) / (ro ** 2 - ri ** 2)
    row("hoop stress in the boss's thin sides at the largest tension (thick-wall formula for a round boss: cautious)", hoop, "<= 92 MPa (yield / 3)", ok=hoop <= 92.0, unit="MPa")
    shear = F_hi / ((2 * (BL - BW) + pi * BW) * P["top_t"])
    row("shear round the boss root in the 2.0 plate at the largest tension", shear, "<= 55 MPa", ok=shear <= 55.0, unit="MPa")
    spread = BL + 2 * P["top_t"]                             # the boss length + 2 plate thicknesses
    a_bear = seat4.intersect(sector(P["wall_r"][0] - 0.05, lid_rim.R_OUT + 0.05, Z_ROOF - 0.01, Z_ROOF + 0.1, ANG[0], spread * DPM)).Volume() / 0.01
    bear = F_hi / a_bear
    row("bearing on the hard stop beside a boss (both wall-top lands and the stop web's top within %.0f mm, %.1f mm2): at the largest tension / on gas with the hot tension" % (spread, a_bear),
        "%.0f / %.0f" % (bear, hot / a_bear), "<= 92 MPa cold (yield / 3) / <= %.0f MPa hot" % YIELD_AL_200C, ok=bear <= 92.0 and hot / a_bear <= YIELD_AL_200C, unit="MPa")
    w = 0.2
    Lspan = 2 * pi * RS / N
    Ibeam = (P["top_r"][1] - P["top_r"][0]) * P["top_t"] ** 3 / 12
    sag = w * Lspan ** 4 / (384 * E_AL * Ibeam)
    row("top ring between two screws (%.1f mm) if the tube pushes up 0.2 N/mm (built-in ends)" % Lspan, sag, "<= 0.15 [lid 9 B]", ok=sag <= 0.15)
    num.update(section=S, preload=(F_lo, F_nom, F_hi), strip_N=strip, strip_area=as_n, boss_area=a_net, boss_I=(i_rad, i_tan), boss_first_yield=(fy_rad, fy_tan),
               side_capacity_N=side_cap, hoop_MPa=hoop, bearing_MPa=bear, sag=sag)

    print("\nI. the pan silicone S1 from the bought sheet")
    d_s1 = 2 * P["s1_r"][1] if "s1_r" in P else 326.0
    for sheet in ((500.0, 500.0), (500.0, 1000.0)):
        n_rings = int(sheet[0] // d_s1) * int(sheet[1] // d_s1)
        row("rings of dia %.0f from one sheet %d x %d mm" % (d_s1, sheet[0], sheet[1]), n_rings, "info: one ring for the build and one spare are needed (2 sheets of 500 x 500)", unit="")

    bad = [r for r in rows if r[4] is False]
    print("\n%d rows, %d ok, %d FAILED, %d info" % (len(rows), sum(1 for r in rows if r[4] is True), len(bad), sum(1 for r in rows if r[4] is None)))
    json.dump(dict(revision="B", RIM=RIM, numbers=num, rows=[dict(what=r[0], value=r[1], unit=r[2], limit=r[3], ok=r[4]) for r in rows]),
              open(os.path.join(HERE, "rim_r4_numbers.json"), "w"), indent=1, default=str)

    # ---------------------------------------------------------------------------------- pictures
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    col = dict(seat="#9fb4c7", top="#c9d3dc", screw="#7a5c2e", s1="#c0392b", s2="#e8e2d0", tube="#e3c9a0", glass="#bfe3f0")
    out_png = os.path.join(HERE, "rim_r4_sections.png")
    fig, axs = plt.subplots(1, 5, figsize=(29, 5.6), gridspec_kw=dict(width_ratios=[1.25, 1.0, 1.5, 1.35, 1.15]))
    for ax, deg, ttl in ((axs[0], ANG[0], "Section through a screw (15 deg)"), (axs[1], ANG[0] + 13.0, "Section through a pocket (28 deg)")):
        L4.draw(ax, L4.section_polys(glass, deg), col["glass"], zorder=2)
        L4.draw(ax, L4.section_polys(by3["S1"].shape, deg), col["s1"], zorder=2)
        L4.draw(ax, L4.section_polys(by3["S2"].shape, deg), col["s2"], zorder=2)
        L4.draw(ax, L4.section_polys(by3["S3"].shape, deg), col["tube"], zorder=2)
        L4.draw(ax, L4.section_polys(seat4, deg), col["seat"], zorder=3)
        L4.draw(ax, L4.section_polys(top4, deg), col["top"], zorder=3)
        if deg == ANG[0]:
            L4.draw(ax, L4.section_polys(screws[0], deg), col["screw"], zorder=4)
        L4.finish(fig, ax, (134.0, 167.0, -74.0, -58.0), ttl, out_png)
    ax = axs[0]
    L4.note(ax, (RS, Z_TOP), "top face: no holes", (150.5, -58.6))
    L4.note(ax, (RS + 1.9, Z_BOSS + 3.0), "boss 4.8 across x 7.0 high\nM3-6H blind, root R0.5", (154.5, -62.5))
    L4.note(ax, (RS + 1.2, Z_PAD + 0.11), "0.23 air", (154.5, -64.2))
    L4.note(ax, (RS + 2.4, Z_PAD - 0.5), "pad: 2.45 of metal", (154.5, -65.2))
    L4.note(ax, (RS + 1.0, z_h + 0.3), "M3 x 8 flat head 92125A128,\n0.2 under flush", (155.0, -66.9))
    L4.note(ax, (144.9, Z_ROOF), "hard stop z -61.32\n(both walls)", (135.2, -58.9))
    L4.note(ax, (141.0, -63.3), "tube S3", (136.2, -61.6))
    L4.note(ax, (140.0, -72.0), "S1 (opaque) bonded over the heads", (134.3, -73.75), colour="#ffffff")
    ax = axs[2]
    a0, a1 = ANG[0] - 6.0, ANG[0] + 6.0
    s0 = radians(6.0) * RS
    for shp, c, zo in ((seat4, col["seat"], 3), (top4, col["top"], 3), (screws[0], col["screw"], 4), (by3["S1"].shape, col["s1"], 2)):
        polys = [([(s - s0, z) for s, z in loop], hole) for loop, hole in L4.cyl_section_polys(shp, RS, a0, a1, -75.0, -57.0)]
        L4.draw(ax, polys, c, zorder=zo)
    L4.note(ax, (-BC - RE - 1.2, -64.0), "stop web 2.5\n(full height)", (-14.5, -59.0))
    L4.note(ax, (-11.0, Z_WEB_TOP + 0.05), "pocket floor z -69.8", (-15.2, -73.6), colour="#ffffff")
    L4.note(ax, (3.6, Z_PAD), "pad top z -68.55", (6.0, -73.6), colour="#ffffff")
    L4.note(ax, (BL / 2, -65.0), "boss 7.0 along the channel;\nturn the ring this way\n(clockwise) to the stop  <--", (5.0, -59.6))
    L4.finish(fig, ax, (-15.5, 15.5, -74.0, -58.0), "Developed section along the screw circle r 148.15 (seen from outside)", out_png,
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
    L4.note(ax, (5.0, RS), "stop web", (8.0, 153.6))
    L4.note(ax, (-1.6, RS + 1.9), "stadium boss 4.8 x 7.0 in the bay\n(0.25 all round), screw at its middle", (-11.8, 153.2))
    L4.note(ax, (-9.0, RS), "pocket", (-11.6, 147.0))
    L4.note(ax, (9.0, 144.9), "gland wall", (6.5, 141.2))
    L4.note(ax, (9.5, 151.4), "outer wall (the band)", (2.0, 155.0))
    L4.finish(fig, ax, (-12.0, 12.0, 139.5, 156.0), "Plan cut at z -65, seen from above (clockwise, the closing turn, is to the right)", out_png,
              xlabel="along the channel (mm)", ylabel="r (mm)")
    ax = axs[4]
    L4.draw(ax, L4.section_polys(seat4, ANG[0]), col["seat"], zorder=3)
    L4.draw(ax, L4.section_polys(top4, ANG[0]), col["top"], zorder=3)
    L4.draw(ax, L4.section_polys(screws[0], ANG[0]), col["screw"], zorder=4)
    L4.note(ax, (RS + BW / 2 + 0.15, Z_ROOF - 0.15), "root R0.5", (148.6, -60.2))
    L4.note(ax, (lid_rim.R_OW_IN + 0.25, Z_ROOF - 0.25), "bay edge 0.5 x 45", (150.2, -63.6))
    L4.note(ax, (lid_rim.R_OW_IN + 0.7, Z_ROOF), "land 0.4", (151.2, -60.6))
    L4.note(ax, (P["wall_r"][1] - 0.75, Z_ROOF), "land 0.5", (144.05, -60.6))
    L4.finish(fig, ax, (143.8, 152.4, -64.2, -59.0), "The boss root, enlarged (section through a screw)", out_png)
    print("wrote rim_r4_sections.png, rim_r4_numbers.json")
    return len(bad)


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
