"""PanHalo P1 - lower lid: the rim. Seat ring M-D02, top ring M-D05, pan silicone S1 (the sponge alternative S1x is removed by brief 10.12),
glass seat gasket S2 (and its 0.8 shim ring S2b), edge tube S3, twelve rim screws BP-17.

Source: lid definition 4.1 (seat ring), 4.2 (top ring), 2.2 (S1, S1x, S2, S3), 2.3 (BP-17), 3 (stack under the glass),
11.2 steps 2 to 7 (assembly); brief 10.9 (rim rulings); P1_r2_lid_numbers.json (rim.*).

Stack from the seat plane up (3.0 mm glass, nominal): S1 2.0 (z -73.0 to -71.0), web 1.2 (to -69.8), S2 1.6 squeezed to
1.55 (to -68.25), glass inner corner at (138.05, -68.25). The edge tube lies on S2 between the glass edge and the gland wall
(r 144.3), centre r 141.3, 3.0 above S2, wholly under the top ring (bore r 139.0); the glass corner presses into it.

Machining (lid 4.1): seat ring from 6061-T651 plate 340 x 340 x 12, set-up 1 from the top (web top, wall, bosses, tapped holes,
contours), set-up 2 from below (the 1.0 deep recess between the lips). Top ring machined from 6061-T651 plate (countersinks on
laser-cut sheet are not confirmed [R9]). Inside corners of the section (floor to wall) R0.2 as a flat end mill leaves them: the
S1 and S2 edges stand 0.2 to 0.3 from those walls, so an R0.5 would lift their edges [CAD reading].
Tapped holes are modelled at tap-drill size (dia 2.5); the drawing states "12 x M3-6H THRU" [brief 10.8 item 4].

RESTYLE (brief 10.14 item 4, 29 November): the rim reads as one band. The seat ring gains an OUTER WALL, r 150.8 to 152.0, whose
outside is flush with the top ring's (dia 304.00 +-0.05 on both) and whose top is the same hard stop as the gland wall (z -61.32,
8.48 +-0.05 above the web, one set-up, one facing cut). The twelve round posts are gone: the space between the two walls is
twelve lightening POCKETS 5.3 wide with full-round ends (R2.65), and the metal left between two pocket ends is the web that carries
each M3 thread (6.5 wide at mid-channel: the same 1.75 of metal round the thread as the old dia 6.5 boss). No cusp, no corner
under R0.5 (audit G-18); cutter dia 5 or less, 8.48 deep. Outside: root R2.0 where the band meets the brim, 0.3 x 45 on both
sides of the joint (an even V-line), brim edge R1.0 above / R0.7 below. One breather slot 3.0 x 0.3 per pocket across the outer
wall's top, inside the joint's V: the closed pockets are vented and can dry (they cannot drain with the lid upright; the top ring
comes off with its 12 screws for cleaning).
UNCHANGED, exactly: the web (1.2, one plane, top z -69.8), the two lips and the recess for S1, the gland wall (r 144.3 to 145.5,
inner face dia 288.6, corner radii on the gland side), its height, the 12 x M3-6H tapped through on dia 296.0 at 15 + 30k deg,
the top ring's bore, its inner edge, its thickness, holes and countersinks, S1, S2, S3 and the screws.

ROUND r4 (brief 10.18 item 2, 10.23, 10.30; definition proto/docs/r4/R4_rim.md revision B, closed; values P["r4_rim"] from
params_r4_rim.py): NO SCREW, HOLE OR MARK ON THE TOP RING'S UPPER FACE. The twelve screws come from below: 12 x M3 x 8 flat head
18-8 (McMaster-Carr 92125A128, the solid from bought/fasteners.py) through dia 3.4 holes and 90 deg countersinks dia 6.8 in the
seat ring's underside (head 0.20 under the surface), into blind M3-6H threads in twelve STADIUM bosses (4.8 x 7.0, 7.0 high,
root R0.5, screw at the middle) on the top ring's underside, on dia 296.30 (the channel's mid circle). In the seat ring the
channel floor is raised 1.25 at each screw (a PAD: 2.45 of metal for the countersink), the channel is cut at full width over
it (a BAY, top edges broken 0.5 x 45) and a full-height STOP WEB 2.5 thick stands on its clockwise side: the top ring is turned
clockwise until its bosses touch the webs, and the holes then line up. The clamp still closes metal on metal on the wall and
web tops (boss end 0.23 above the pad). The pan silicone S1 is bonded LAST, over the heads (opaque, red). The web, lips, recess,
gland wall, outer wall, root, joint V, breather slots, the top ring's bore, thickness and outside, S1, S2, S3 and the glass's
clearances are the r3 solids (r4_checks_rim.py rows RIM-02, RIM-04, RIM-18 compare them). The r3 rim is still built by
build_r3_reference() for those comparisons and the "before" pictures.
"""
import os
import sys
from math import asin, cos, degrees, pi, radians, sin, tan

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from bought import fasteners as FAST  # noqa: E402  (brief 10.23: the only source of fastener geometry)
from bought import soft  # noqa: E402
from fits import M3  # noqa: E402
from lib import Part, Profile, box, compound, cut_all, cylinder, fuse_all, polar_xy, rot  # noqa: E402
from lid_lib import arc_slot_wire  # noqa: E402
from params import P  # noqa: E402

G = P["contact_gap"]
Z_S1 = P["seat_z"]                          # -73.0
Z_WEB_BOT = Z_S1 + P["s1_t"]                 # -71.0
Z_WEB_TOP = P["web_top_z"]                   # -69.8
Z_S2_TOP = Z_WEB_TOP + P["s2_sq"]            # -68.25
Z_ROOF = P["wall_top_z"]                     # -61.32 (top ring underside)
Z_TOP = Z_ROOF + P["top_t"]                  # -59.32
BOSS_ANG = [P["boss_angle0"] + 360.0 * i / P["boss_n"] for i in range(P["boss_n"])]


R_OUT = P["top_r"][1]                        # 152.0: the band's outside = the top ring's outside
R_OW_IN = R_OUT - P["rim_outer_wall_t"]      # 150.8: outer wall's inner face
R_CH = 0.5 * (P["wall_r"][1] + R_OW_IN)      # 148.15: mid-radius of the channel between the two walls
W_CH = R_OW_IN - P["wall_r"][1]              # 5.3: pocket width
RE = P["rim_pocket_end_R"]                   # 2.65: round ends of pockets and bays (full rounds of the channel)

# ---- r3 values, kept only for build_r3_reference() (the comparison rows of r4_checks_rim.py and the "before" pictures)
R3 = dict(boss_r=148.0, rim_web_min=6.5, top_csk_d=6.5, top_hole_d=3.4, rim_screw=("M3", 10.0))   # params.py before the r4 OVERRIDE

# ---- round r4 (R4_rim.md revision B; P["r4_rim"] from params_r4_rim.py)
R4 = P["r4_rim"]
RS = R4["screw_r"]                           # 148.15: screw, boss and thread circle = the channel's mid circle
assert abs(RS - R_CH) < 1e-9 and abs(P["boss_r"] - RS) < 1e-9, "screw circle = channel mid circle (R4_rim 1)"
BW, BL, BH, BCH, BRR = R4["boss"]            # stadium boss 4.8 x 7.0, 7.0 high, end chamfer 0.3, root R0.5
BC = (BL - BW) / 2.0                         # 1.10: centres of the boss's round ends either side of the screw axis
assert abs(BC + R4["bay_cw_end"]) < 1e-9, "the bay's clockwise round end is centred on the boss's (R4_rim 2)"
Z_PAD = Z_WEB_TOP + R4["pad_h"]              # -68.55: pad top (channel floor at each screw)
Z_BOSS = Z_ROOF - BH                         # -68.32: boss end (0.23 above the pad)
DPM = degrees(1.0 / R_CH)                    # degrees per mm along the channel's mid circle
DA_BC = BC * DPM
DA_P0 = (R4["bay_len"] + RE) * DPM           # pocket start (centre of its round end) after a screw axis: 6.65 mm
DA_P1 = (BC + 2 * RE + R4["stop_web"]) * DPM  # pocket end (centre of its round end) before the next screw axis: 8.90 mm
assert abs(R4["bay_len"] + RE - R4["pocket_ends"][0]) < 1e-9 and abs(BC + 2 * RE + R4["stop_web"] - R4["pocket_ends"][1]) < 1e-9
CSK_D, CSK_TOL, CSK_ANG, CSK_ANG_TOL = R4["csk"]   # 6.8 +0.1/0, 90 +-1 deg: WRITTEN AS A NUMBER (brief 10.30 item 6 / R4_rim 4.1)
HOLE_D = R4["hole_d"]                        # 3.4
TH_NAME, TH_FULL, TH_DRILL_DEPTH, TH_DRILL_D, TH_LEADIN = R4["thread"]   # M3-6H, 6.5 min, 7.3 (drill's full dia), 2.5, 0.4
SCREW = FAST.get(R4["screw_pn"])             # McMaster-Carr 92125A128
assert (SCREW.head_d, SCREW.head_h, SCREW.key) == tuple(R4["head"]) and SCREW.length == R4["screw"][1], "params_r4_rim agrees with bought/fasteners.py"
Z_HEAD_TOP = Z_WEB_BOT + (CSK_D - (SCREW.d + 2.0 * SCREW.head_h)) / 2.0   # -70.80: the head's flat top seated on its cone (0.20 under)
HEAD_OFF = 0.02                              # the screw is drawn 0.02 off its cone (no coincident faces; R4_rim 8.3 row 11)


def seat_ring_profile():
    """Section of the seat ring through a screw web (the band r 144.3 to 152.0 solid up to the hard stop); the pockets are cut after."""
    r0, r1 = P["ring_r"]
    lw, lh = P["lip_w"], P["lip_h"]
    w0, w1 = P["wall_r"]
    eb = P["edge_break"]
    jb = P["rim_joint_break"]
    et, ebt = P["rim_brim_edge_R"]
    pr = Profile("seat ring M-D02")
    pr.pt(r0, Z_WEB_BOT - lh, eb).pt(r0 + lw, Z_WEB_BOT - lh, eb).pt(r0 + lw, Z_WEB_BOT, 0.2)            # inner lip and recess: unchanged
    pr.pt(r1 - lw, Z_WEB_BOT, 0.2).pt(r1 - lw, Z_WEB_BOT - lh, eb).pt(r1, Z_WEB_BOT - lh, ebt)          # outer lip: its outside corner rounded
    pr.pt(r1, Z_WEB_TOP, et)                                                                             # brim top outer edge, hand-safe
    pr.pt(R_OUT, Z_WEB_TOP, P["rim_root_R"])                                                             # soft root where the band meets the brim
    pr.pt(R_OUT, Z_ROOF - jb).pt(R_OUT - jb, Z_ROOF)                                                     # 0.3 x 45: lower half of the joint's V
    pr.pt(w0, Z_ROOF, 0.2).pt(w0, Z_WEB_TOP, 0.2)                                                        # gland wall top and inner face: unchanged
    pr.pt(r0, Z_WEB_TOP, eb)
    return pr


def pocket_half_angle(web_min=None):
    """r3: angle (deg) from a screw axis to the centre of the nearest pocket end, so that the web is web_min wide at mid-channel.
    In r4 the pocket's two ends differ (pocket_end_angles()); this stays for the r3 reference and old drawing code."""
    half = 0.5 * (R3["rim_web_min"] if web_min is None else web_min) + P["rim_pocket_end_R"]
    return degrees(asin(half / R_CH))


def pocket_end_angles():
    """r4: angles (deg) from a screw axis to the centres of a pocket's two round ends: after this screw, before the next one."""
    return DA_P0, DA_P1


def pocket_tool(k):
    """r3 pocket (r3 reference only)."""
    """r3 lightening pocket k (between the screws at 15 + 30k and 45 + 30k deg): an arc slot from the web top to above the band, with
    the floor radius on its lower edge and the edge break flared at the top."""
    Re = P["rim_pocket_end_R"]
    assert abs(2 * Re - W_CH) < 1e-6, "pocket ends are full rounds: rim_pocket_end_R must be half the channel width"
    da = pocket_half_angle()
    a0 = P["boss_angle0"] + 360.0 * k / P["boss_n"] + da
    a1 = P["boss_angle0"] + 360.0 * (k + 1) / P["boss_n"] - da
    am = 0.5 * (a0 + a1)

    def outline(off):
        return arc_slot_wire(R_CH, Re, a0, a1, grow=off)
    brk = P["rim_pocket_break"]
    body = outline(0.0).extrude(Z_ROOF - Z_WEB_TOP + 1.0).val().translate(V(0, 0, Z_WEB_TOP))
    body = cq.Workplane(obj=body).faces("<Z").edges().fillet(P["rim_pocket_floor_R"]).val()
    # edge break: the outline grown by brk at the top face, running out to nothing brk below it (a 45 deg flare)
    flare = cq.Solid.extrudeLinear(outline(brk).wires().val(), [], V(0, 0, 1.0)).translate(V(0, 0, Z_ROOF))
    lo = outline(0.0).wires().val().translate(V(0, 0, Z_ROOF - brk))
    hi = outline(brk).wires().val().translate(V(0, 0, Z_ROOF))
    cone = cq.Solid.makeLoft([lo, hi])
    return body.fuse(cone).fuse(flare)


def vent_tool(k):
    """Breather / weep slot k across the outer wall's top, at mid-pocket: from inside the pocket out through the joint's V."""
    n, w, d, a0 = P["rim_vent"]
    b = box(R_OW_IN - 1.0, R_OUT + 1.0, -w / 2, w / 2, Z_ROOF - d, Z_ROOF + 1.0)
    return rot(b, a0 + 360.0 * k / n)


def build_seat_ring_r3():
    """The r3 seat ring (r3 reference only)."""
    pr = seat_ring_profile()
    body = pr.revolve()
    body = cut_all(body, [pocket_tool(k) for k in range(P["boss_n"])])
    holes = [M3.tap_cutter(Z_WEB_BOT - 0.5, Z_ROOF + 0.5, *polar_xy(R3["boss_r"], a)) for a in BOSS_ANG]
    body = cut_all(body, holes)
    body = cut_all(body, [vent_tool(k) for k in range(P["rim_vent"][0])])
    return Part("M-D02", "seat-ring", "Seat ring: web 1.2 r 123.0-164.5 with two edge lips, gland wall r 144.3-145.5 and outer wall r 150.8-152.0 "
                "to z -61.32 (one band dia 304 outside), 12 lightening pockets between them, 12 webs on r 148 with M3-6H tapped through", "lid", "CNC_AL",
                "aluminium 6061-T651 plate, clear anodise Type II 8-15 um, NO bead blasting", shape=body, density=P["rho"]["AL"],
                profiles=[pr], asm_step="L4", asm_dir=(0, 0, 1), asm_with="rim", level="real", owner="lid",
                rules=dict(wall=min(P["web_t"], P["wall_r"][1] - P["wall_r"][0], P["rim_outer_wall_t"], P["lip_w"], (R3["rim_web_min"] - 3.0) / 2), hole=2.5,
                           gap=W_CH),
                notes="Tops of the gland wall, the 12 webs and the outer wall in one plane, 8.48 +-0.05 above the web top (the clamp's hard stop, one "
                      "facing cut); gland wall inner face dia 288.6 +-0.1 Ra 1.6; band outside dia 304.00 +-0.05 (flush with the top ring); underside "
                      "flat within 0.3 restrained (12 x 10 N on the webs, ISO 10579-NR). 12 x M3-6H THRU, threads to gauge after coating. 12 pockets "
                      "5.3 wide x 8.48 deep, ends R2.65, floor R0.5; root R2.0; 12 breather slots 3.0 x 0.3 in the outer wall's top. Rack marks in the recess only.")


def top_ring_profile():
    t0, t1 = P["top_r"]
    pr = Profile("top ring M-D05")
    jb = P["rim_joint_break"]
    pr.pt(t0, Z_ROOF, 0.5).pt(t1 - jb, Z_ROOF).pt(t1, Z_ROOF + jb)        # bore edge R0.5 below (unchanged); 0.3 x 45: upper half of the joint's V
    pr.pt(t1, Z_TOP, P["edge_break"]).pt(t0 + 0.6, Z_TOP).pt(t0, Z_TOP - 0.6)
    return pr


def csk_cutter(x, y, z_face, d_top, d_hole, depth_total):
    """90 deg countersink from the face downward, plus the plain hole."""
    h = (d_top - d_hole) / 2.0
    cone = cq.Solid.makeCone(d_top / 2, d_hole / 2, h, V(x, y, z_face), V(0, 0, -1))
    up = cylinder(d_top / 2, z_face, z_face + 1.0, x, y)
    hole = cylinder(d_hole / 2, z_face - depth_total - 0.5, z_face + 0.1, x, y)
    return cone.fuse(up).fuse(hole)


def build_top_ring_r3():
    """The r3 top ring (r3 reference only)."""
    pr = top_ring_profile()
    body = pr.revolve()
    cut = [csk_cutter(*polar_xy(R3["boss_r"], a), Z_TOP, R3["top_csk_d"], R3["top_hole_d"], P["top_t"]) for a in BOSS_ANG]
    body = cut_all(body, cut)
    return Part("M-D05", "top-ring", "Rim top ring: flat ring bore dia 278.0, outside dia 304.0 flush with the seat ring's band, 2.0 thick, 12 countersinks 90 deg to dia 6.5",
                "lid", "CNC_AL", "aluminium 6061-T651 plate, clear anodise Type II 8-15 um, NO bead blasting", shape=body,
                density=P["rho"]["AL"], profiles=[pr], asm_step="L7", asm_dir=(0, 0, -1), asm_with="rim", level="real", owner="lid",
                rules=dict(wall=P["top_t"], hole=R3["top_hole_d"]),
                notes="Plain hole left under each countersink 0.45 (lid script minimum 0.3). Bore 278.0 +0.2/0; lower inner edge R0.5, upper 0.6 x 45; 12 holes dia 3.4 on dia 296.0 at 15 + 30k deg, countersunk "
                      "90 deg to dia 6.5 +0.1/0 (a real M3 head sits 0.1 proud to 0.5 under flush). Flat within 0.5. Outside dia 304.00 +-0.05, lower outer edge "
                      "0.3 x 45 (the joint's V with the seat ring's band), upper outer edge R0.3.")


def screw_head_top_r3():
    """r3: head top of an ISO 10642 M3 in the 90 deg countersink of dia 6.5 in the top ring's top face."""
    hd, hh, _ = M3.csk_head
    band = hh - (hd - M3.d) / 2
    return Z_TOP - (R3["top_csk_d"] - hd) / 2 + band


def screw_head_top():
    """r4: z of the rim screw's head top (flat face, seen from below), seated on its cone in the seat ring's underside: -70.80,
    0.20 under the surface. (In r3 this was the head top in the top ring's upper face.)"""
    return Z_HEAD_TOP


def build_screws_r3():
    """The r3 screws (r3 reference only)."""
    zf = screw_head_top_r3() + 0.02
    sol = [M3.screw_solid("csk", R3["rim_screw"][1], *polar_xy(R3["boss_r"], a), zf, up=False) for a in BOSS_ANG]
    return Part("BP-17", "rim-screws", "12 x M3 x 10 countersunk hex socket ISO 10642, A2 (2.0 mm key)", "lid", "BOUGHT",
                "stainless A2", shape=compound(sol), fixed_mass=12 * M3.mass("csk", 10.0), asm_step="L7", asm_dir=(0, 0, -1),
                asm_with="rim", level="real", owner="lid", bought=True, qty=12,
                notes="Head top %.2f above the ring face with the largest real head (5.81) [lid 4.2: 0.1 proud to 0.5 under]; tip at z %.2f, "
                      "inside the web (thread path 9.68, reach 8.4 at most)" % (zf - Z_TOP, zf - R3["rim_screw"][1]))


# ============================================================================================ round r4: the rim (R4_rim.md rev B)
def slot_tool(a0, a1, z_floor, brk):
    """A cut along the channel from a0 to a1 (centres of its round ends R2.65, deg): floor at z_floor with the bull-nose
    cutter's floor radius, the top edges broken brk x 45 (a flare from brk below the hard-stop plane), open above."""
    def outline(off):
        return arc_slot_wire(R_CH, RE, a0, a1, grow=off)
    body = outline(0.0).extrude(Z_ROOF - z_floor + 1.0).val().translate(V(0, 0, z_floor))
    body = cq.Workplane(obj=body).faces("<Z").edges().fillet(P["rim_pocket_floor_R"]).val()
    flare = cq.Solid.extrudeLinear(outline(brk).wires().val(), [], V(0, 0, 1.0)).translate(V(0, 0, Z_ROOF))
    lo = outline(0.0).wires().val().translate(V(0, 0, Z_ROOF - brk))
    hi = outline(brk).wires().val().translate(V(0, 0, Z_ROOF))
    return body.fuse(cq.Solid.makeLoft([lo, hi])).fuse(flare)


def pocket_tool_r4(a):
    """Lightening pocket after the screw at a (deg): floor z -69.8 (the web top), round-end centres 6.65 mm after this screw and
    8.90 mm before the next, top edges broken 0.2 as r3."""
    return slot_tool(a + DA_P0, a + 360.0 / P["boss_n"] - DA_P1, Z_WEB_TOP, P["rim_pocket_break"])


def bay_tool(a):
    """Bay over the pad at the screw at a: the channel at full width from the boss's clockwise round end (1.10 mm before the
    screw axis) to the pocket's start, floor on the pad (z -68.55), top edges broken 0.5 x 45 (the boss root clears them)."""
    return slot_tool(a - DA_BC, a + DA_P0, Z_PAD, R4["bay_break"])


def stop_break_geometry():
    """[rim_check F4] The stop web's bay face (the bay's clockwise round end, R2.65 about its centre c) is broken b0 x 45 at its
    middle and runs out into the bay's own 0.5 x 45 at +-th0 deg: a 45 deg cone whose axis is moved e from c towards the stop
    web, radius Rt at the hard-stop plane. On the round end the break is b(th) = Rt - |c + 2.65 (cos th, sin th) - (c + e u)|:
    b(0) = b0, b(+-th0) = 0.5; beyond +-th0 and along the walls the cone lies inside the bay's 0.5 break and cuts nothing.
    Returns (e, Rt)."""
    b0, th0 = R4["stop_break"]
    bb = R4["bay_break"]
    K = RE + b0 - bb
    e = (K * K - RE * RE) / (2.0 * (K - RE * cos(radians(th0))))
    return e, RE - e + b0


def stop_break_tool(a, depth=1.5):
    """The cone of stop_break_geometry() at the bay of the screw at a (deg), from depth below the hard-stop plane to 0.5 above it."""
    e, Rt = stop_break_geometry()
    phi = radians(a - DA_BC)                               # centre of the bay's clockwise round end
    cx, cy = R_CH * cos(phi), R_CH * sin(phi)
    ux, uy = sin(phi), -cos(phi)                           # towards the stop web (clockwise, seen from above)
    p = V(cx + e * ux, cy + e * uy, Z_ROOF - depth)
    return cq.Solid.makeCone(Rt - depth, Rt + 0.5, depth + 0.5, p, V(0, 0, 1))


def csk_tool(a, d=None):
    """90 deg countersink from the seat ring's underside (z -71.0) to dia d at the face, and the dia 3.4 hole through pad and web."""
    d = CSK_D if d is None else d
    x, y = polar_xy(RS, a)
    cone = cq.Solid.makeCone(d / 2, HOLE_D / 2, (d - HOLE_D) / 2, V(x, y, Z_WEB_BOT), V(0, 0, 1))
    return cone.fuse(cylinder(d / 2, Z_WEB_BOT - 1.2, Z_WEB_BOT, x, y)).fuse(cylinder(HOLE_D / 2, Z_WEB_BOT - 0.1, Z_PAD + 0.6, x, y))


def build_seat_ring_body():
    pr = seat_ring_profile()                     # web, lips, recess, gland wall, outer wall, root, joint V: the r3 section
    body = pr.revolve()
    body = cut_all(body, [pocket_tool_r4(a) for a in BOSS_ANG] + [bay_tool(a) for a in BOSS_ANG], sequential=True)
    body = cut_all(body, [stop_break_tool(a) for a in BOSS_ANG], sequential=True)      # [rim_check F4] stop web's face 0.7 x 45
    body = cut_all(body, [csk_tool(a) for a in BOSS_ANG], sequential=True)
    body = cut_all(body, [vent_tool(k) for k in range(P["rim_vent"][0])])
    return body, pr


def build_seat_ring():
    body, pr = build_seat_ring_body()
    return Part("M-D02", "seat-ring", "Seat ring: web 1.2 r 123.0-164.5 with two edge lips, gland wall r 144.3-145.5 and outer wall r 150.8-152.0 "
                "to z -61.32 (one band dia 304 outside); between the walls 12 bays with a pad 1.25 high and 12 stop webs 2.5, 12 lightening pockets; "
                "12 holes dia 3.4 on dia 296.30 countersunk 90 deg to dia 6.8 from below; no thread", "lid", "CNC_AL",
                "aluminium 6061-T651 plate, clear anodise Type II 8-15 um, NO bead blasting", shape=body, density=P["rho"]["AL"],
                profiles=[pr], asm_step="L4", asm_dir=(0, 0, 1), asm_with="rim", level="real", owner="lid",
                rules=dict(wall=min(P["web_t"], P["wall_r"][1] - P["wall_r"][0], P["rim_outer_wall_t"], P["lip_w"], R4["stop_web"]), hole=HOLE_D,
                           gap=W_CH),
                notes="Drawing issue C (R4_rim 7). Tops of the gland wall, the 12 stop webs and the outer wall in one plane, 8.48 +-0.05 above the web "
                      "top (one facing cut); channel faces dia 291.00 / 301.60 +-0.05 concentric with A (outside dia 304.00 +-0.05) within 0.05; "
                      "12 x dia 3.4 +0.1/0 THRU on dia 296.30 +-0.05 at 15 + 30k deg, each within dia 0.05; 12 countersinks 90 +-1 deg to dia 6.8 "
                      "+0.1/0 from the underside, each concentric with its hole within 0.05; pads 1.25 0/-0.10 above the web top; bay round end "
                      "R2.65 centred 1.10 before each hole, top edges of each bay 0.5 x 45 +0.1/0 (other channel edges 0.2); the stop web's "
                      "face 0.7 x 45 +0.1/0 at its middle, running out to the bay's 0.5 at 80 deg either side [rim_check F4]; stop webs 2.5 +-0.2. "
                      "NO THREADS in this part. Gland wall inner face dia 288.6 +-0.1 Ra 1.6; underside flat within 0.3 restrained. Deburr: "
                      "break the pad steps into the pockets and the hole mouths on the pads 0.1 to 0.2 [geometry audit GR-2]. The two screw "
                      "circles (this part's holes, M-D05's bosses) are a pair: +-0.05 is not negotiable; if it cannot be held, measure both "
                      "circles and send the values with the parts [rim_check F5]. Rack marks in the recess only.")


def boss_solid(a, dr=0.0):
    """Stadium boss at the screw at a (an arc slot along the channel, round ends R2.4 centred 1.10 mm either side of the screw
    axis), from the boss end up to 0.4 inside the plate, end chamfered 0.3. dr moves it radially (tolerance cases)."""
    w = arc_slot_wire(R_CH + dr, BW / 2.0, a - DA_BC, a + DA_BC)
    s = w.extrude(BH + 0.4).val().translate(V(0, 0, Z_BOSS))
    return cq.Workplane(obj=s).faces("<Z").edges().chamfer(BCH).val()


def blind_hole(a):
    """Blind M3-6H at the middle of the boss, modelled at tap-drill size: dia 2.5 to 7.30 from the boss end with a 118 deg point,
    lead-in 0.4 x 45 at the mouth. Returns (cutter, z of the drill's point)."""
    x, y = polar_xy(RS, a)
    tip = (TH_DRILL_D / 2) / tan(radians(59.0))
    h = cylinder(TH_DRILL_D / 2, Z_BOSS - 0.2, Z_BOSS + TH_DRILL_DEPTH, x, y)
    h = h.fuse(cq.Solid.makeCone(TH_DRILL_D / 2, 0.0, tip, V(x, y, Z_BOSS + TH_DRILL_DEPTH), V(0, 0, 1)))
    r_mouth = TH_DRILL_D / 2 + TH_LEADIN
    h = h.fuse(cq.Solid.makeCone(r_mouth, TH_DRILL_D / 2, TH_LEADIN, V(x, y, Z_BOSS), V(0, 0, 1)))
    return h, Z_BOSS + TH_DRILL_DEPTH + tip


def root_edges(body):
    """The edges where the 12 bosses meet the plate's underside (4 per boss)."""
    out = []
    for e in body.Edges():
        vs = e.Vertices()
        if vs and abs(e.Center().z - Z_ROOF) < 1e-6 and all(
                abs(v.Z - Z_ROOF) < 1e-6 and P["wall_r"][1] - 0.2 < (v.X ** 2 + v.Y ** 2) ** 0.5 < R_OW_IN + 0.2 for v in vs):
            out.append(e)
    return out


def build_top_ring_body(root_R=None, dr=0.0, holes=True):
    root_R = BRR if root_R is None else root_R
    pr = top_ring_profile()                      # the r3 plate: bore, edges, thickness, outside; NO hole
    body = pr.revolve()
    body = fuse_all(body, [boss_solid(a, dr) for a in BOSS_ANG])
    edges = root_edges(body)
    assert len(edges) == 4 * P["boss_n"], "4 root edges per boss expected, found %d" % len(edges)
    body = body.fillet(root_R, edges)            # root radius R0.5 all round every boss (brief 10.15)
    if holes:
        body = cut_all(body, [blind_hole(a)[0] for a in BOSS_ANG], sequential=True)
    return body, pr


def build_top_ring():
    body, pr = build_top_ring_body()
    return Part("M-D05", "top-ring", "Rim top ring: flat ring bore dia 278.0, outside dia 304.0 flush with the seat ring's band, 2.0 thick, unbroken top face; "
                "12 stadium bosses 4.8 x 7.0 x 7.0 high underneath (root R0.5) on dia 296.30, each with a blind M3-6H", "lid", "CNC_AL",
                "aluminium 6061-T651 plate, clear anodise Type II 8-15 um, NO bead blasting", shape=body,
                density=P["rho"]["AL"], profiles=[pr], asm_step="L7", asm_dir=(0, 0, -1), asm_with="rim", level="real", owner="lid",
                rules=dict(wall=min(P["top_t"], (BW + R4["boss_w_tol"][0] - 3.10) / 2 - R4["tol"]["thread_in_boss_d"] / 2), hole=TH_DRILL_D),
                notes="Drawing issue C (R4_rim 7). TOP FACE IS THE SEEN FACE: no hole, no mark, no witness of the blind holes, Ra 1.6. 12 bosses "
                      "4.80 0/-0.05 x 7.00 +-0.10, round ends R2.40, 7.00 0/-0.10 high, on dia 296.30 +-0.05 at 15 + 30k deg, each within dia 0.05, "
                      "ROOT R0.5 +0.1/0 all round, end chamfer 0.3 x 45. 12 x M3-6H blind at the middle of each boss: full thread 6.5 MIN; tap drill "
                      "dia 2.5 118 deg, full diameter 0.30 MAX past the plate's underside (or flat-bottomed dia 2.5, 0.90 MAX); 0.85 MIN of metal "
                      "under the top face; thread mill or bottoming tap (taper and plug taps NOT acceptable); lead-in 0.4 x 45; gauge after "
                      "anodising (a 92125A128 runs in by hand to the boss end). Least boss wall round the thread 0.80 (boss 4.75, thread "
                      "major 3.10): please confirm in the quote [geometry audit GR-1]. The bosses' circle and M-D02's hole circle are a pair: "
                      "+-0.05 is not negotiable; if it cannot be held, measure both circles and send the values [rim_check F5]. Bore 278.0 "
                      "+0.2/0, lower inner edge R0.5; thickness 2.00 +-0.05; flat within 0.5; rough both faces before finishing either. Made "
                      "from plate 320 x 320 x 10.")


def build_screws():
    zf = Z_HEAD_TOP - HEAD_OFF
    sol = [FAST.solid(R4["screw_pn"], *polar_xy(RS, a), zf, up=True) for a in BOSS_ANG]
    n = P["boss_n"]
    return Part("BP-17", "rim-screws", FAST.title(R4["screw_pn"], n) + ", from below, heads under the pan silicone", "lid", "BOUGHT",
                FAST.material(R4["screw_pn"]) + " (McMaster-Carr %s)" % R4["screw_pn"], shape=compound(sol),
                fixed_mass=n * FAST.mass(R4["screw_pn"]), asm_step="L7b", asm_dir=(0, 0, 1),
                asm_with="rim", level="real", owner="lid", bought=True, qty=n,
                notes="McMaster-Carr %s, pack of %d, buy 1 (page not opened: UNCONFIRMED). Lid upside down; a trace of grease BP-51 on the first "
                      "threads; all twelve started by hand, then a star pattern in two rounds, 0.4 to 0.6 N m (long arm of the 2.0 key in the screw, "
                      "turn by the short arm). Head top %.2f under the seat ring's underside (0.07 to 0.26 with the tolerances); drawn %.2f off "
                      "its cone. Only this screw goes into the top ring." % (R4["screw_pn"], SCREW.pack, Z_HEAD_TOP - Z_WEB_BOT, HEAD_OFF))


def build_soft(dz=0.0):
    out = []
    s1 = soft.ring(P["s1_r"][0], P["s1_r"][1], Z_S1, Z_WEB_BOT - G)
    out.append(Part("S1", "pan-silicone", "Pan silicone ring S1: OPAQUE red solid 2.0 silicone sheet (BP-07), dia 249 / 326 cut with template A, "
                    "bonded LAST under the closed rim, over the twelve screw heads (paper square on each head), RTV108 in two beads and a closed "
                    "ring round each head", "lid", "CUT",
                    "silicone rubber sheet 2.0, opaque red, 200 C or more, food grade wanted (brief 10.30 item 1; two sheets of 350 x 350 or more, "
                    "the second is the spare ring)",
                    shape=s1, density=P["rho"]["SIL"], asm_step="L7c", asm_dir=(0, 0, 1), asm_with="rim", level="real", owner="lid", bought=True))
    s2 = soft.ring(P["s2_r"][0], P["s2_r"][1], Z_WEB_TOP + G, Z_S2_TOP - G)
    out.append(Part("S2", "seat-gasket", "Glass seat gasket S2: 1.6 silicone (BP-08), dia 266 / 288.2 cut with template B, out to the wall "
                    "(the floor of the edge tube)", "lid", "CUT", "silicone rubber 232 C, FDA (Zoro BULK-RS-S60CLRFDA-9)", shape=s2,
                    density=P["rho"]["SIL"], asm_step="L4", asm_with="rim", level="real", owner="lid", bought=True))
    return out


def build_tube(glass_shape, s2_top=Z_S2_TOP):
    """Edge tube S3 (6 x 4) lying on S2 against the wall, with the glass's corner pressed into it (the free circle less the glass)."""
    cr = P["wall_r"][0] - P["tube_od"] / 2
    cz = s2_top + P["tube_od"] / 2
    o = cq.Workplane("XZ").moveTo(cr, cz).circle(P["tube_od"] / 2 - G).revolve(360.0, (0, 0, 0), (0, 1, 0)).val()
    i = cq.Workplane("XZ").moveTo(cr, cz).circle(P["tube_id"] / 2).revolve(360.0, (0, 0, 0), (0, 1, 0)).val()
    tube = o.cut(i).cut(glass_shape)
    return tube, (cr, cz)


RIM_BEFORE = dict(seat_ring_g=159.2, top_ring_g=62.4)     # CAD masses of the plate-on-posts rim (r2 export of 28 Nov, out/masses.csv)


def rim_numbers(seat=None, top=None):
    """Mass of the rim's two metal parts against the rim before the restyle (limit +40 g, brief 10.14 item 4) and the section
    estimates asked for with it. Estimates (est.): thin rectangles, E 68.9 GPa; the screwed joint is taken as carrying shear.
      I   second moment of the section about its horizontal centroid axis (out-of-plane bending and rolling of the ring), mm4
      J   torsion constant: open sections sum b t^3 / 3; the closed cell web / gland wall / top ring / outer wall by Bredt
          (4 A^2 / sum(s / t)); the cell is closed only through the two clamped joints and 12 screws, so J is an upper bound."""
    t_web, h = P["web_t"], Z_ROOF - Z_WEB_TOP
    b_web = P["ring_r"][1] - P["ring_r"][0]
    tw, to, tt = P["wall_r"][1] - P["wall_r"][0], P["rim_outer_wall_t"], P["top_t"]
    b_top = P["top_r"][1] - P["top_r"][0]

    def inertia(rects):                                    # rects: (area, centroid height above the web's underside, own I)
        A = sum(r[0] for r in rects)
        zc = sum(r[0] * r[1] for r in rects) / A
        return sum(r[2] + r[0] * (r[1] - zc) ** 2 for r in rects)
    web = (b_web * t_web, t_web / 2, b_web * t_web ** 3 / 12)
    wall = lambda t: (t * h, t_web + h / 2, t * h ** 3 / 12)  # noqa: E731
    block = ((R_OUT - P["wall_r"][0]) * h, t_web + h / 2, (R_OUT - P["wall_r"][0]) * h ** 3 / 12)
    topr = (b_top * tt, t_web + h + tt / 2, b_top * tt ** 3 / 12)
    I_flat = web[2]
    I_old = inertia([web, wall(tw)])
    I_pocket = inertia([web, wall(tw), wall(to)])
    I_web = inertia([web, block])
    n = P["boss_n"]
    L_pocket = n * (2 * pi * R_CH / n - sum(R4["pocket_ends"]) + W_CH * pi / 4)   # r4 pocket length of equal area: between the end centres (62.02), plus the two half-round ends
    f_p = min(1.0, L_pocket / (2 * pi * R_CH))
    I_new = 1.0 / (f_p / I_pocket + (1 - f_p) / I_web)     # pocket and web sections in series along the ring
    I_old_asm = inertia([web, wall(tw), topr])
    I_new_asm = inertia([web, wall(tw), wall(to), topr])
    J_open = lambda parts_: sum(b * t ** 3 / 3 for b, t in parts_)  # noqa: E731
    J_old_seat = J_open([(b_web, t_web), (h, tw)])
    J_new_seat = J_open([(b_web, t_web), (h, tw), (h, to)])
    J_old_asm = J_old_seat + J_open([(b_top, tt)])
    wc = (R_OUT - to / 2) - (P["wall_r"][0] + tw / 2)        # cell width between the walls' mid-lines
    hc = h + t_web / 2 + tt / 2                              # cell height between the web's and the top ring's mid-lines
    J_cell = 4 * (wc * hc) ** 2 / (wc / t_web + wc / tt + hc / tw + hc / to)
    J_new_asm = J_cell + J_open([(P["wall_r"][0] - P["ring_r"][0], t_web), (P["ring_r"][1] - R_OUT, t_web), (P["wall_r"][0] - P["top_r"][0], tt)])
    Lc_old, Lc_new = P["ring_r"][1] - P["wall_r"][1], P["ring_r"][1] - R_OUT
    out = dict(I_flat=I_flat, I_seat_old=I_old, I_seat_new=I_new, I_seat_pocket=I_pocket, I_seat_web=I_web, seat_bending_gain=I_new / I_old,
               I_rim_old=I_old_asm, I_rim_new=I_new_asm, rim_bending_gain=I_new_asm / I_old_asm,
               J_seat_old=J_old_seat, J_seat_new=J_new_seat, J_rim_old=J_old_asm, J_rim_new_closed=J_new_asm, rim_torsion_gain_upper=J_new_asm / J_old_asm,
               brim_cantilever_old=Lc_old, brim_cantilever_new=Lc_new, brim_edge_stiffness_gain=(Lc_old / Lc_new) ** 3,
               brim_root_stress_ratio=Lc_new / Lc_old, pocket_fraction=f_p)
    if seat is not None and top is not None:
        ms, mt = seat.mass(), top.mass()
        out.update(seat_ring_g=ms, top_ring_g=mt, rim_metal_g=ms + mt, rim_metal_before_g=RIM_BEFORE["seat_ring_g"] + RIM_BEFORE["top_ring_g"],
                   gain_g=ms + mt - RIM_BEFORE["seat_ring_g"] - RIM_BEFORE["top_ring_g"], gain_limit_g=40.0)
    return out


def build(Pp=None, glass=None):
    import lid_glass
    if glass is None:
        glass = lid_glass.build()[0][0].shape
    parts = [build_seat_ring(), build_top_ring(), build_screws()] + build_soft()
    tube, (cr, cz) = build_tube(glass)
    parts.append(Part("S3", "edge-tube", "Edge tube S3: 6 x 4 silicone tube (BP-43), 890 mm, ends butted with RTV108 over a 10 mm sleeve of the "
                      "2 x 3 tube, lying on S2 between the glass edge and the wall, under the top ring", "lid", "CUT",
                      "silicone tube 70 Shore A, 216 C, FDA (Zoro ZUSA-HT-3667)", shape=tube, density=P["rho"]["SIL"], asm_step="L6",
                      asm_with="rim-tube", level="real", owner="lid", bought=True,
                      fixed_mass=3.14159 / 4 * (P["tube_od"] ** 2 - P["tube_id"] ** 2) * P["tube_len"] * P["rho"]["SIL"] / 1000.0,
                      notes="Drawn as the free circle less the glass that presses into it (squeeze 1.6 at the design glass)."))
    variants = {}
    s2b = soft.ring(P["s2_r"][0], P["s2_r"][1], Z_S2_TOP + G, Z_S2_TOP + P["s2b_t"] - G)
    variants["S2b"] = Part("S2b", "seat-shim-0.8", "Shim ring on S2: 0.8 silicone (BP-45), template B; only under glass 3.4 or thinner, 281.5 or "
                           "narrower and low (lid 11.1)", "lid", "CUT", "silicone rubber", shape=s2b, density=P["rho"]["SIL"], level="real",
                           owner="lid", bought=True, variant="shim", order=2)
    return parts, dict(variants=variants, tube_centre=(cr, cz), screw_head_under=Z_HEAD_TOP - Z_WEB_BOT, z=dict(s1=Z_S1, web_bot=Z_WEB_BOT,
                       web_top=Z_WEB_TOP, s2_top=Z_S2_TOP, roof=Z_ROOF, top=Z_TOP, pad=Z_PAD, boss_end=Z_BOSS, head_top=Z_HEAD_TOP),
                       rim=rim_numbers(parts[0], parts[1]),
                       pocket=dict(width=W_CH, mid_r=R_CH, end_angles=pocket_end_angles(), depth=Z_ROOF - Z_WEB_TOP))


def build_r3_reference(glass=None):
    """The r3 rim as released (seat ring with 12 tapped webs, top ring with 12 countersinks, 12 x M3 x 10 ISO 10642 from above),
    with r3's S1, S2 and S3: for the r4 comparison rows (r4_checks_rim.py) and the "before" pictures only. Not in the assembly."""
    import lid_glass
    if glass is None:
        glass = lid_glass.build()[0][0].shape
    parts = [build_seat_ring_r3(), build_top_ring_r3(), build_screws_r3()] + build_soft()
    tube, _ = build_tube(glass)
    parts.append(Part("S3", "edge-tube", "Edge tube S3 (r3 reference)", "lid", "CUT", "silicone tube", shape=tube, density=P["rho"]["SIL"], owner="lid"))
    return parts


if __name__ == "__main__":
    parts, D = build()
    for p in parts + list(D["variants"].values()):
        bb = p.shape.BoundingBox()
        print("%-6s %-16s valid %s %7.1f g  z %.2f..%.2f  r %.2f" % (p.pn, p.name, p.shape.isValid(), p.mass(), bb.zmin, bb.zmax, bb.xmax))
    print("screw head under the seat ring's underside %.3f (drawn %.2f further off its cone)" % (D["screw_head_under"], HEAD_OFF))
    R = D["rim"]
    print("rim metal: seat ring %.1f g + top ring %.1f g = %.1f g; before %.1f g; gain %+.1f g (limit +%.0f)" % (
        R["seat_ring_g"], R["top_ring_g"], R["rim_metal_g"], R["rim_metal_before_g"], R["gain_g"], R["gain_limit_g"]))
    print("section I (mm4): flat web %.1f; seat ring before %.0f, now %.0f (pocket %.0f, web %.0f): x %.2f; screwed-up rim %.0f -> %.0f: x %.2f" % (
        R["I_flat"], R["I_seat_old"], R["I_seat_new"], R["I_seat_pocket"], R["I_seat_web"], R["seat_bending_gain"], R["I_rim_old"], R["I_rim_new"],
        R["rim_bending_gain"]))
    print("torsion J (mm4): seat ring %.1f -> %.1f; rim open %.1f -> closed cell %.0f: up to x %.1f; brim cantilever %.1f -> %.1f (edge stiffness x %.1f, "
          "root stress x %.2f)" % (R["J_seat_old"], R["J_seat_new"], R["J_rim_old"], R["J_rim_new_closed"], R["rim_torsion_gain_upper"],
                                   R["brim_cantilever_old"], R["brim_cantilever_new"], R["brim_edge_stiffness_gain"], R["brim_root_stress_ratio"]))
    print("pocket: width %.2f, mid r %.2f, end centres %.3f / %.3f deg from the screws, depth %.2f" % (D["pocket"]["width"], D["pocket"]["mid_r"],
                                                                                                     *D["pocket"]["end_angles"], D["pocket"]["depth"]))
