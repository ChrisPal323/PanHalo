"""PanHalo P1 - lower lid: hub M-H01, clamp nut M-H02 with its bayonet ring, hub gasket G1, spring ring S7, nut gasket G2,
centring band G6 and the one lock screw BP-50(lid).

Source: lid definition 4.3 (hub), 4.4 (nut), 2.2 (G1, G2, G6, S7), 2.3 (BP-50(lid)), 11.2 steps 8 to 11; brief 10.9 (lock,
spring, nut key); P1_r2_lid_numbers.json (hub.*, nut.*, lock.*).

HUB M-H01, 6061-T6, black anodise Type II 8-15 um, NO bead blasting, thread included. Lathe from below (sleeve, thread, relief
groove, flange cone, spring groove, well bore), lathe from above (flange top, hub top, the turned groove under the lug ring),
mill from above (annulus slots between the ribs, the lugs), mill from below (12 notches).
NUT M-H02, 6061-T6, black anodise Type II, NO bead blasting. Lathe from above (top cone, collar, thread), mill from below (roof
round the posts, spokes, lumps, ring bore, entry legs, tapped holes), a dia 6 x 1.6 keyseat cutter through the entry legs for the
horizontal legs and the dip (the one undercut of the lower lid).
Order geometry: the hub's external thread is its blank at the MAJOR diameter, the nut's internal thread its bore at the MINOR
diameter (as a tapped hole is modelled at tap-drill size); the drawings state the custom thread. The interference envelopes use
the PITCH diameters, so that the engaged thread does not show as an overlap.

Corrections to the definition made here (INTERFACES.md "Conflicts found"):
  L-1  the spokes (top z -8.0, ending at r 43.95) did not meet the nut, whose underside is at z -7.0 and above: they now run on
       to r 48.7 and rise into the underside outboard of r 43.95 (outside the hub's sleeve, r 43.785); top z -8.0 under the sleeve kept.
  L-2  the lock dog (dia 2.0 at r 42.9: r 41.9 to 43.9) must rise past the nut's own thread (crest r 42.99) into the hub's notch,
       and with 4.2 mm glass the screw's threaded body rises above the nut's thread end: each lump's hole goes on up through the
       nut's thread (tap drill dia 2.5 to z -4.4, M3-6H thread to z -5.8, nut frame).
The nut is modelled as locked: turned on by nut_rot (5 deg) from the definition's angles, so that the lump at 235 deg faces the
hub notch at 240 deg and carries the one screw. Every nut angle in this file is in the nut's own frame (the definition's).
"""
import os
import sys
from math import cos, degrees, radians, sin, sqrt, tan

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from bought import hardware  # noqa: E402
from lib import Part, Profile, box, common_volume, compound, cut_all, cylinder, fuse_all, polar_xy, rect_profile, ring, rot, sector  # noqa: E402
from lid_lib import arc_slot, stroke  # noqa: E402
from params import GL_CZ, P, glass_top, glass_under  # noqa: E402

G = P["contact_gap"]


def _cone(p0, p1, r):
    (r0, z0), (r1, z1) = p0, p1
    return z0 + (z1 - z0) * (r - r0) / (r1 - r0)


# ============================================================================================ hub M-H01
def hub_profiles(thread_r):
    """Two revolved bodies: the well (cartridge guide) and the sleeve with the flange; joined by six ribs."""
    w0, w1 = P["well_r"]
    well = rect_profile(w0, w1, P["well_z_bot"], P["hub_top_z"], name="hub well")
    fu0, fu1 = P["hub_flange_under"]                       # (46.0, 1.50), (54.0, -0.93)
    (rA, zA), (rB, zB), (rC, zC) = P["hub_flange_top"]     # (54.0, 0.27), (51.0, 1.23), (47.0, 3.7)
    ri, zb = P["sleeve_r_in"], P["sleeve_z_bot"]
    rg, zg0, zg1 = P["relief_groove"][0] / 2, P["relief_groove"][1], P["relief_groove"][2]
    gc, gw, gd = P["hub_spring_groove"]
    R3, z3 = P["hub_step_R"], P["sleeve_R3_z"]
    # partial R3 at the annulus mouth: tangent to the bore at z 1.5, meets the hub top at r 42 + 3 - sqrt(9 - 2.2^2) [lid 4.3]
    ztop = P["hub_top_z"]
    r_meet = ri + R3 - sqrt(R3 ** 2 - (ztop - z3) ** 2)
    cx = ri + R3
    a_mid = (cx - sqrt(R3 ** 2 - (0.5 * (ztop - z3)) ** 2), z3 + 0.5 * (ztop - z3))
    s = Profile("hub sleeve and flange")
    s.pt(ri, zb)
    s.pt(thread_r, zb)
    s.pt(thread_r, zg0)
    s.pt(rg, zg0)
    s.pt(rg, zg1)
    s.pt(gc - gw / 2, zg1)                                 # flat under the hole (r 42.9 to 45.8) at z 1.5
    s.pt(gc - gw / 2, zg1 + gd)                            # spring groove 0.2 deep, r 45.8 to 50.2
    s.pt(gc + gw / 2, _cone(fu0, fu1, gc + gw / 2) + gd)
    s.pt(gc + gw / 2, _cone(fu0, fu1, gc + gw / 2))
    s.pt(rA, zA - P["hub_rim_t"])                          # flange underside cone to the rim (54.0, -0.93)
    s.pt(rA, zA)                                           # rim 1.2 thick
    s.pt(rB, zB)                                           # flange top under the lugs
    s.pt(rC, zC, R3)                                       # up the step to the hub top, R3 on top [lid 4.3, as V4]
    s.pt(r_meet, ztop)
    s.arc(a_mid, (ri, z3))
    return well, s


def groove_bottom(r):
    """Underside of the hub's spring groove (the line the hub profile draws from (45.8, 1.7) to (50.2, cone + 0.2))."""
    gc, gw, gd = P["hub_spring_groove"]
    fu0, fu1 = P["hub_flange_under"]
    r0, z0 = gc - gw / 2, P["relief_groove"][2] + gd
    r1, z1 = gc + gw / 2, _cone(fu0, fu1, gc + gw / 2) + gd
    return z0 + (z1 - z0) * (r - r0) / (r1 - r0)


def _window_corners(hub, n, t, a0, rr0, rr1, z3):
    """Corner radius of the six annulus windows (params hub_window_R): the upright inside corners where a rib meets the well, the
    bore and the R3 mouth. A cutter leaves its own radius there; R0.5 cannot be cut 10.7 deep, so the real radius is modelled
    (audit G-18) and counted in the annulus area."""
    R = P["hub_window_R"]
    sel = []
    for e in hub.Edges():
        bb = e.BoundingBox()
        if bb.zlen < 0.3:
            continue
        c = e.Center()
        r = sqrt(c.x * c.x + c.y * c.y)
        on_wall = abs(r - rr0) < 0.02 or (abs(r - rr1) < 0.02 and c.z < z3 + 0.1) or (rr1 - 0.01 < r < rr1 + 0.6 and c.z > z3 - 0.01)
        if not on_wall:
            continue
        for i in range(n):
            a = radians(a0 + 360.0 * i / n)
            xl, yl = c.x * cos(a) + c.y * sin(a), -c.x * sin(a) + c.y * cos(a)
            if xl > 0 and abs(abs(yl) - t / 2) < 1e-4:
                sel.append(e)
                break
    assert len(sel) == 6 * n, "hub: %d rib-root edges found, %d expected" % (len(sel), 6 * n)
    out = hub.fillet(R, sel)
    assert out.isValid() and len(out.Solids()) == 1, "hub: window corner radius failed"
    return out


def build_hub_r3():
    """The r3 hub (three thin lugs 1.2 thick), kept for 'before' comparisons only; not a part of r4."""
    thread_major = P["thread"]["ext_major"][0] / 2
    well_pr, sl_pr = hub_profiles(thread_major)
    well, sleeve = well_pr.revolve(), sl_pr.revolve()
    n, t, a0, (rr0, rr1), (_, rz1) = P["hub_rib"]
    rz0, z3 = P["hub_rib_z0"], P["sleeve_R3_z"]
    ribs = [rot(box(rr0 - 0.2, rr1 + 0.2, -t / 2, t / 2, rz0, z3 + 0.05).fuse(box(rr0 - 0.2, rr1 + 0.85, -t / 2, t / 2, z3, rz1)), a0 + 360.0 * i / n)
            for i in range(n)]
    lugs = [sector(P["lug_r"][0], P["lug_r"][1], P["lug_z"][0], P["lug_z"][1], a, P["lug_w_deg"]) for a in P["lug_angles"]]
    hub = _window_corners(fuse_all(sleeve, [well] + ribs), n, t, a0, rr0, rr1, z3)
    return fuse_all(hub, lugs)


# ============================================================================================ hub M-H01, round r4 (R4_joint.md rev B 2.1)
J = P["r4_joint"]


def flange_top_r4(r):
    """Top of the r4 hub between the blocks (milled relief, R4_joint 2.1): z 3.70 to r 44.2, then (44.9, 3.00), (51.0, 1.23), (54.0, 0.27)."""
    pts = sorted(J["flange_relief"])
    if r <= pts[0][0]:
        return P["hub_top_z"]
    for (r0, z0), (r1, z1) in zip(pts[:-1], pts[1:]):
        if r <= r1:
            return z0 + (z1 - z0) * (r - r0) / (r1 - r0)
    return pts[-1][1]


def hub_profile_r4(thread_r):
    """Sleeve-and-flange profile of the r4 hub: r3 below (thread, relief groove, spring groove, gasket cone to r 54.0); the flange's
    edge at r 54.0 up to z -0.27 with a 0.8 x 45 deg chamfer (no lip, no slit); the relieved top between the blocks; the hub top
    z 3.70 from r 44.2 inward; the partial R3 at the annulus mouth as r3. R1.0 on the relief's two corners."""
    fu0, fu1 = P["hub_flange_under"]
    ri, zb = P["sleeve_r_in"], P["sleeve_z_bot"]
    rg, zg0, zg1 = P["relief_groove"][0] / 2, P["relief_groove"][1], P["relief_groove"][2]
    gc, gw, gd = P["hub_spring_groove"]
    R3, z3 = P["hub_step_R"], P["sleeve_R3_z"]
    ztop = P["hub_top_z"]
    r_meet = ri + R3 - sqrt(R3 ** 2 - (ztop - z3) ** 2)
    cx = ri + R3
    a_mid = (cx - sqrt(R3 ** 2 - (0.5 * (ztop - z3)) ** 2), z3 + 0.5 * (ztop - z3))
    br, rel = J["base_ring"], J["flange_relief"]
    s = Profile("r4 hub sleeve and flange")
    s.pt(ri, zb)
    s.pt(thread_r, zb)
    s.pt(thread_r, zg0)
    s.pt(rg, zg0)
    s.pt(rg, zg1)
    s.pt(gc - gw / 2, zg1)
    s.pt(gc - gw / 2, zg1 + gd)
    s.pt(gc + gw / 2, _cone(fu0, fu1, gc + gw / 2) + gd)
    s.pt(gc + gw / 2, _cone(fu0, fu1, gc + gw / 2))
    s.pt(br["r"], _cone(fu0, fu1, br["r"]))                 # gasket cone to the flange's edge r 54.0 (as r3)
    s.pt(br["r"], br["face_z"][1])                          # upright face of the base ring
    s.pt(br["r"] - br["chamfer"], flange_top_r4(br["r"] - br["chamfer"]))   # 0.8 x 45 deg chamfer
    s.pt(rel[2][0], rel[2][1])                              # (51.0, 1.23)
    s.pt(rel[1][0], rel[1][1], 1.0)                         # (44.9, 3.00), R1.0
    s.pt(rel[0][0], rel[0][1], 1.0)                         # (44.2, 3.70), R1.0: end of the hub top plane
    s.pt(r_meet, ztop)
    s.arc(a_mid, (ri, z3))
    return s


def _sec(r0, r1, z0, z1, a0, a1):
    return sector(r0, r1, z0, z1, 0.5 * (a0 + a1), a1 - a0)


def _tongue_span(w):
    t0, t1 = J["tongue_deg"]
    return min(t0, -w / 2.0 - 0.0), t1          # 10 deg clockwise (11 at the 22 deg key block) to 14 deg counter-clockwise


def _flank_round_cutter(a_flank, side, z_edge, up, R, r0, r1):
    """Cutter that rounds the straight edge where a radial flank plane (angle a_flank) meets the horizontal plane z_edge with R,
    from r0 to r1 along the flank (a classic fillet cutter: the corner square less the quarter disc, run straight along the flank).
    side +1: the block lies counter-clockwise of the flank; up +1: the edge is a top edge (block below it)."""
    s = 1.0 if up > 0 else -1.0
    zc = z_edge - s * R
    w = cq.Workplane("YZ").workplane(offset=r0).moveTo(-1.0, z_edge + s * 1.0).lineTo(R, z_edge + s * 1.0).lineTo(R, z_edge)\
        .threePointArc((R - R * sin(radians(45)), zc + s * R * cos(radians(45))), (0.0, zc)).lineTo(-1.0, zc).close().wires().val()
    c = cq.Solid.extrudeLinear(cq.Face.makeFromWires(w), V(r1 - r0, 0, 0))
    if side < 0:
        c = c.mirror("XZ")
    return c.rotate(V(0, 0, 0), V(0, 0, 1), a_flank)


def _lug(a, w):
    """The upper block: post top and lug as ONE sector r 51.6 to 58.5, z 5.3 to 8.3 (lug 3.00 thick, r 54.0 to 58.5), as wide as its
    block [F3, F6, JP-2 of the r4 check and audit; brief 10.37 items 3 and 7]:
      * the two outer upright corners R1.0 in plan (fillet on the square sector: clean ends on the top and bottom planes);
      * R0.3 on the whole top contour (inner arc, both flanks' top edges, the corner arcs, the outer arc): one tangent chain;
      * R1.5 on the lug's outer upper edge and 0.6 x 45 on its outer lower edge, both TURNED (revolved cutters), so that they no
        longer run round the corners onto the flanks (r4 first model: the R1.5 and the chamfer ran onto the flanks and left the stop
        face 1.5 tall, 3.6 mm2 of contact);
      * R0.3 on both flanks' lower edges from r 55.2 (where the drum's foot top is flat) to the plan corner: the round stops square
        at r 55.2 (inside it the lug's R1.0 root blends the underside into the post).
    The root R1.0 under the lug is fused under it (its top 0.05 inside the block: with a sharp flank edge there no flake is left)."""
    l0, l1 = J["lug_r"]
    z0, z1 = J["lug_z"]
    s0 = J["stem_r"][0]
    blk = _sec(s0, l1, z0, z1, a - w / 2, a + w / 2)
    made = []
    es = [ed for ed in blk.Edges() if ed.BoundingBox().zlen > 2.9 and abs(sqrt(ed.positionAt(0.5).x ** 2 + ed.positionAt(0.5).y ** 2) - l1) < 0.01]
    blk = blk.fillet(J["lug_corner_R"], es)
    made.append("plan corners R1.0")
    tops = [ed for ed in blk.Edges() if ed.BoundingBox().zmin > z1 - 1e-6]
    blk = blk.fillet(0.3, tops)
    made.append("top contour R0.3")
    R = J["lug_top_R"]
    k = R * (1 - cos(radians(45)))
    cut_top = Profile("lug top R1.5").pt(l1 - R, z1).pt(l1 - R, z1 + 1.0).pt(l1 + 1.0, z1 + 1.0).pt(l1 + 1.0, z1 - R).pt(l1, z1 - R)\
        .arc((l1 - k, z1 - k), (l1 - R, z1)).revolve(w + 4.0, a - w / 2 - 2.0)
    c = J["lug_edge_chamfer"]
    cut_bot = Profile("lug lower chamfer").pt(l1 - c, z0 - 0.5).pt(l1 + 1.0, z0 - 0.5).pt(l1 + 1.0, z0 + c + 1.0).pt(l1 - c, z0).revolve(w + 4.0, a - w / 2 - 2.0)
    rf0 = J["foot_r"][0] + J["foot_chamfer"]                                   # 55.2: the foot's flat top starts here
    cut_fl = [_flank_round_cutter(a - w / 2, +1, z0, -1, 0.3, rf0, l1 + 1.0), _flank_round_cutter(a + w / 2, -1, z0, -1, 0.3, rf0, l1 + 1.0)]
    blk = cut_all(blk, [cut_top, cut_bot] + cut_fl, sequential=True)
    made += ["outer top edge R1.5 (turned)", "outer lower edge 0.6 x 45 (turned)", "flank lower edges R0.3 from r %.1f" % rf0]
    rr = J["lug_root_R"]
    kr = rr * (1 - cos(radians(45)))
    root = Profile("lug root").pt(l0 - 0.05, z0 - rr).pt(l0, z0 - rr).arc((l0 + kr, z0 - kr), (l0 + rr, z0)).pt(l0 + rr, z0 + 0.05).pt(l0 - 0.05, z0 + 0.05)
    return blk.fuse(root.revolve(w, a - w / 2)), made


def _cove(theta, side, r0, r1, R, ztop, rcut=None):
    """The round a dia 6 ball-nose leaves where a radial flank at angle theta meets the relieved flange top (block_foot_R),
    from r0 to r1, on the flank's side 'side' (+1 = counter-clockwise of the flank). Cut off at ztop. Built segment by segment
    of the relief's polyline as a straight oblique extrusion of the quarter-round section (the floor is sloped along r only).
    rcut = (r_in, r_out): its two ends are then CYLINDERS about the lid's axis (r4 corrections, JP-3: plane ends against the
    tongue's round end left slits of 0.005 and slivers)."""
    br = J["base_ring"]
    rc = br["r"] - br["chamfer"]                                   # 53.2: the edge chamfer begins

    def floor(r):
        return flange_top_r4(r) if r <= rc else flange_top_r4(rc) - (r - rc)
    s0_ = J["stem_r"][0]
    s_j = floor(s0_) + R - P["hub_top_z"]                              # 0.338: at the post's inner face r 51.6 the round's top meets the tongue's top
                                                                       # z 3.70 exactly (no 0.01 face left where the two rounds of a flank meet)
                                                                       # NB: no break of the extrusion at a radius where a ring cut is (slivers)

    def sink(r):                                                       # r4 corrections (JP-3): the round is sunk under the floor so that it leaves the
        r_a, r_b = J["flange_relief"][0][0], J["flange_relief"][1][0]   # floor at an angle, never in a feather: 0.4 on the hub top and its R1.0 edge
        if r <= r_a:                                                   # (r 44.2), 0.1 from the relief's foot (r 44.9) to r 51.0, then to s_j at r 51.6
            return 0.4
        if r < r_b:
            return 0.4 - 0.3 * (r - r_a) / (r_b - r_a)
        if r <= s0_ - 1.2:
            return 0.1
        return 0.1 + (s_j - 0.1) * min(1.0, (r - (s0_ - 1.2)) / 0.6)     # 0.1 at r 50.4 to s_j at r 51.0, s_j beyond (no change at a cut)
    if rcut is not None:                                                       # run 0.2 past both ends: the ends are made by the cylinders alone
        r0, r1 = r0 - 0.2, r1 + 0.2
    pts = sorted(set([r0, r1] + [p[0] for p in J["flange_relief"] if r0 < p[0] < r1] + [x for x in (rc, s0_ - 1.2, s0_ - 0.6) if r0 < x < r1]))
    pieces = []
    for ra, rb in zip(pts[:-1], pts[1:]):
        za, zb = floor(ra) - sink(ra), floor(rb) - sink(rb)
        w = cq.Workplane("YZ").workplane(offset=ra).moveTo(0.0, za - 0.25).lineTo(R, za - 0.25).lineTo(R, za)\
            .threePointArc((R - R * sin(radians(45)), za + R - R * cos(radians(45))), (0.0, za + R)).close().wires().val()   # its side ON the flank plane (r4: 0.02 into it left 0.003 wide faces)
        f = cq.Face.makeFromWires(w)
        pieces.append(cq.Solid.extrudeLinear(f, V(rb - ra, 0, zb - za)))
    c = pieces[0]
    for p_ in pieces[1:]:
        c = c.fuse(p_)
    c = c.intersect(box(r0 - 1, r1 + 1, -R - 1, R + 1, -2.0, ztop))
    if rcut is None:
        c = c.intersect(cylinder(br["r"] + 0.3, -3.0, ztop + 1.0))
    else:
        c = c.intersect(ring(rcut[0], rcut[1], -3.0, ztop + 1.0))
    if side < 0:
        c = c.mirror("XZ")
    return c.rotate(V(0, 0, 0), V(0, 0, 1), theta)


def hub_block(a, w):
    """One block at angle a, width w (deg): tongue (the hub top plane z 3.70 carried out to the post), post r 51.6 to 54.0 (outer face
    flush with the base ring's face), lug with its root R1.0 and edge rounds, the R3.0 rounds at the block's feet; and the cutters
    of the ball ramp (one flat face, 9.4 deg) and of the detent (straight 15 deg flank, 1.5 long, 45 deg back face).
    Returns (solid to fuse, cutters, the rounds that were made)."""
    t0, t1 = J["tongue_r"]
    s0, s1 = J["stem_r"]
    ztr = P["hub_top_z"]
    ta, tb = _tongue_span(w)
    te = t1                                                                    # the tongue's round end ON the post's inner face r 51.6 (r4: 0.05 into it left a 0.05 strip beside the post)
    tongue = _sec(t0 - 0.5, 48.5, 1.9, ztr, a + ta, a + tb).fuse(_sec(48.5, te, 0.95, ztr, a + ta, a + tb))
    zf = J["base_ring"]["face_z"][1]
    post = Profile("post").pt(s0, 0.4).pt(s1 - 0.6, zf).pt(s1, zf).pt(s1, J["lug_z"][0] + 0.3).pt(s0, J["lug_z"][0] + 0.3).revolve(w, a - w / 2)
    lug, made = _lug(a, w)                                                     # the upper block: post top and lug, z 5.3 to 8.3
    R = J["block_foot_R"]
    coves = []
    try:
        zc = J["lug_z"][0] - 1.0 - 0.01                                       # 4.29: under the root's start (4.30), no band left [audit sliver r 53.8, z 4.295]
        # the tongue's clockwise flank is the post's (r4 corrections: tongue_deg -8): ONE round along it from inside the hub top (r 43.7,
        # buried) to the base ring's face r 54.0; the counter-clockwise post flank's round from the post's inner face r 51.6 [JP-3, JP-9]
        assert abs(ta + w / 2) < 1e-6, "hub block: the tongue's clockwise flank must be the post's"
        coves = [_cove(a + w / 2, +1, s0, s1, R, zc, rcut=(s0, s1)),
                 _cove(a - w / 2, -1, t0 - 0.5, s0, R, ztr, rcut=(30.0, s0)),       # beside the tongue: cut at the tongue's top z 3.70
                 _cove(a - w / 2, -1, s0, s1, R, zc, rcut=(s0, s1))]                  # beside the post
        made.append("feet R3.0 (post flanks, clockwise tongue flank)")
    except Exception as ex:  # noqa
        print("hub block %.0f: feet R3.0 not made (%s)" % (a, ex))
    solid = _fuse_seq(post, [tongue, lug] + coves)
    # the ramp and the detent cut only the tongue: never the turned body under it (F5e: the ramps ran 0.73 over the spring groove)
    # and never the post (JP-9: the ramp cutter took 0.1 out of the post's inner face and left sharp upright corners)
    keep = [_base_body(), post, lug] + coves                              # cut one by one (fusing these failed)
    cuts = []
    d0, d1 = J["ramp_deg"]
    rtk = J["track_r"]
    y0, y1 = rtk * sin(radians(d0)), rtk * sin(radians(d1))
    sl = (ztr - J["ramp_low_z"]) / (y1 - y0)
    y2 = y1 + 4.0
    wedge = cq.Solid.extrudeLinear(cq.Wire.makePolygon([V(38.0, y0, ztr), V(38.0, y2, ztr - sl * (y2 - y0)), V(38.0, y2, ztr + 0.6), V(38.0, y0, ztr + 0.6)], close=True),
                                   [], V(16.0, 0, 0))
    cuts.append(wedge.intersect(_sec(t0 - 0.5, te + 0.1, 0.0, ztr + 0.8, d0 - 0.5, tb + 0.6)).rotate(V(0, 0, 0), V(0, 0, 1), a))
    cuts[-1] = cut_all(cuts[-1], keep, sequential=True)
    dt = J["detent"]
    lh = dt["flank_len"] * cos(radians(dt["flank_deg"]))
    dp = dt["flank_len"] * sin(radians(dt["flank_deg"]))
    y_top = dt["rest"]
    y_bot = y_top - lh
    y_back = y_bot - dp / tan(radians(dt["back_deg"]))
    x0, x1 = dt["r"]
    notch = cq.Solid.extrudeLinear(cq.Wire.makePolygon([V(x0, y_top, ztr), V(x0, y_bot, ztr - dp), V(x0, y_back, ztr), V(x0, y_back, ztr + 0.3), V(x0, y_top, ztr + 0.3)],
                                                       close=True), [], V(x1 - x0, 0, 0))
    cuts.append(notch.rotate(V(0, 0, 0), V(0, 0, 1), a))
    cuts[-1] = cut_all(cuts[-1], keep, sequential=True)
    return solid, cuts, made


_BASE = {}


def _fuse_seq(base, others):
    """Fuse one by one and insist on one valid solid at every step (the one-shot fuse of lib.fuse_all returned a 'valid' shape with
    no solid for the r4 hub's three blocks)."""
    acc = base
    for o in others:
        r = acc.fuse(o)
        try:
            rc = r.clean()
            r = rc if (rc.isValid() and len(rc.Solids()) == 1) else r
        except Exception:  # noqa
            pass
        assert r.isValid() and len(r.Solids()) == 1, "hub: a fuse did not give one valid solid"
        acc = r
    return acc


def _base_body():
    """The turned body of the r4 hub (sleeve, flange with the relieved top, base ring), without the blocks: what the ramp and
    detent cutters must leave alone."""
    if "b" not in _BASE:
        _BASE["b"] = hub_profile_r4(P["thread"]["ext_major"][0] / 2).revolve()
    return _BASE["b"]


def _window_corners_r4(hub, n, t, a0, rr0, rr1):
    """Corner radius R1.5 of the annulus windows where the r4 ribs (tops at z 0.9) meet the well and the bore: 4 upright edges a rib."""
    R = P["hub_window_R"]
    sel = []
    for e in hub.Edges():
        bb = e.BoundingBox()
        if bb.zlen < 0.3 or bb.zmax > J["rib_top_z"] + 0.01:
            continue
        c = e.Center()
        r = sqrt(c.x * c.x + c.y * c.y)
        if not (abs(r - rr0) < 0.02 or abs(r - rr1) < 0.02):
            continue
        for i in range(n):
            a = radians(a0 + 360.0 * i / n)
            xl, yl = c.x * cos(a) + c.y * sin(a), -c.x * sin(a) + c.y * cos(a)
            if xl > 0 and abs(abs(yl) - t / 2) < 1e-4:
                sel.append(e)
                break
    assert len(sel) == 4 * n, "r4 hub: %d rib-root edges found, %d expected" % (len(sel), 4 * n)
    out = hub.fillet(R, sel)
    assert out.isValid() and len(out.Solids()) == 1, "r4 hub: window corner radius failed"
    return out


def build_hub():
    """r4 hub M-H01 (R4_joint.md rev B 2.1): the r3 sleeve, thread, grooves, well, annulus windows and notches; three solid blocks
    (tongue, post, lug 3.0 thick) at 90 (key, 22 deg), 205 and 330 deg; the top relieved between them; the base ring's edge at
    r 54.0 with a 0.8 chamfer; the well rim turned to dia 72.50 as the pilot's register; the ribs' tops at z 0.9."""
    thread_major = P["thread"]["ext_major"][0] / 2         # 43.785: the turned blank (order geometry)
    thread_pitch = P["thread"]["ext_pitch"][0] / 2         # 43.245: interference envelope
    blocks, cuts, made = [], [], {}
    for a, w in zip(J["lug_angles"], J["lug_w_deg"]):
        b, c, m = hub_block(a, w)
        blocks.append(b)
        cuts += c
        made[a] = m
    reg = J["rim_reg"]
    w0, w1 = P["well_r"]
    regcut = Profile("register").pt(reg["d"] / 2.0, reg["z"][0]).pt(w1 + 0.3, reg["z"][0]).pt(w1 + 0.3, P["hub_top_z"] + 0.3)\
        .pt(reg["d"] / 2.0 - reg["chamfer"] - 0.3, P["hub_top_z"] + 0.3).pt(reg["d"] / 2.0, P["hub_top_z"] - reg["chamfer"]).revolve()
    n, t, a0, (rr0, rr1), _ = P["hub_rib"]
    geo = {}
    for key, tr in (("order", thread_major), ("env", thread_pitch)):
        well = rect_profile(w0, w1, P["well_z_bot"], P["hub_top_z"], name="hub well")
        sl_pr = hub_profile_r4(tr)
        ribs = [rot(box(rr0 - 0.2, rr1 + 0.2, -t / 2, t / 2, P["hub_rib_z0"], J["rib_top_z"]), a0 + 360.0 * i / n) for i in range(n)]
        hub = fuse_all(sl_pr.revolve(), [well.revolve()] + ribs)
        hub = _window_corners_r4(hub, n, t, a0, rr0, rr1)
        hub = _fuse_seq(hub, blocks)
        hub = cut_all(hub, cuts + [regcut], sequential=True)                 # (the feet's rounds end on the base ring's face r 54.0 by their own cylinder cut)
        nw, nd = P["notch"]
        notches = [rot(box(P["sleeve_r_in"] - 0.5, tr + 0.5, -nw / 2, nw / 2, P["sleeve_z_bot"] - 0.5, P["sleeve_z_bot"] + nd), 360.0 * i / P["notch_n"])
                   for i in range(P["notch_n"])]
        hub = cut_all(hub, notches)
        try:                                                                   # merge faces split on one surface by the booleans (split lines read as slivers)
            hc = hub.clean()
            if hc.isValid() and len(hc.Solids()) == 1 and abs(hc.Volume() - hub.Volume()) < 0.01:
                hub = hc
            # (on this hub clean() returns an invalid solid: the raw result is kept; it has no slit, flake or upright sharp corner)
        except Exception:  # noqa
            pass
        assert hub.isValid() and len(hub.Solids()) == 1, "r4 hub (%s) is not one valid solid" % key
        geo[key] = (hub, [well, sl_pr])
    hub, profs = geo["order"]
    rounds = "; ".join("%d deg: %s" % (a, ", ".join(m)) for a, m in made.items())
    return Part("M-H01", "hub", "Hub r4: flange with 3 solid blocks (tongue, post, lug 3.0 thick to dia 117; key block 22 deg at 90 deg, 16 deg at 205 and 330), "
                "ball ramps and detent flanks, top relieved between the blocks, base ring dia 108 with 0.8 chamfer, well rim turned to dia 72.50 (pilot register), "
                "sleeve through the glass hole with the M87.6 x 1.5 thread, 6 ribs (tops z 0.9), 12 lock notches, spring groove", "lid", "CNC_AL",
                "aluminium 6061-T6, black anodise Type II 8-15 um, NO bead blasting", shape=hub, envelope=geo["env"][0], density=P["rho"]["AL"],
                profiles=profs, asm_step="L8", asm_dir=(0, 0, -1), asm_with="hub", level="real", owner="lid",
                rules=dict(wall=0.8, hole=0.0),
                notes="R4_joint.md rev B 2.1 and 8.1. Lug underside 1.60 +-0.05 above the hub top; lug 3.00 +-0.05; register dia 72.50 0/-0.05 concentric "
                      "with the thread within 0.05; ball track r 46.3-48.9 Ra 0.8; detent flank 15 +-1 deg. Rounds made: %s. "
                      "Thread M87.6 x 1.5 external as r3 (fitted pair with M-H02). Bar stock dia 120 x 17." % rounds)


# ============================================================================================ clamp nut M-H02
def nut_top(r):
    """Top face cone of the nut (under G2) [lid 4.4: through (46.0, -3.87) and (62.0, -9.27)]."""
    (r0, z0), (r1, z1) = P["nut_top"]
    return z0 + (z1 - z0) * (r - r0) / (r1 - r0)


def nut_roof(r):
    """Underside (slot roof) of the nut [lid 4.4]: flat z -7.0 to r 44.75, then the line through (56.0, -9.0)."""
    (_, zf), (r1, z1), (r2, z2) = P["nut_roof"]
    return zf if r <= r1 else z1 + (z2 - z1) * (r - r1) / (r2 - r1)


def nut_profile(bore_r):
    c0, c1, ctop = P["nut_collar"]                       # 43.95, 45.0, -0.6
    lip_r, lip_t = P["nut_lip"]
    pr = Profile("clamp nut M-H02")
    pr.pt(bore_r + 0.3, ctop)                            # thread start: 0.3 x 45 deg to the minor diameter
    pr.pt(c1, ctop, 0.2)
    pr.pt(c1, nut_top(c1), 0.2)                          # collar foot (G6 sits on the face beside it)
    pr.pt(lip_r, nut_top(lip_r), 0.2)
    pr.pt(lip_r, nut_roof(lip_r), 0.2)                   # lip edge 0.8 thick
    pr.pt(P["nut_roof"][1][0], P["nut_roof"][1][1])
    pr.pt(bore_r, P["nut_roof"][0][1], 0.2)              # thread runs out into the slot at z -7.0
    pr.pt(bore_r, ctop - 0.3)
    return pr


def bay_profile():
    b0, b1 = P["bay_r"]
    z0, z1 = P["bay_z"]
    pr = Profile("bayonet ring")
    pr.pt(b0, z0, 0.2).pt(b1, z0, 0.2).pt(b1, z1 - 1.0).pt(b1 - 1.0, z1).pt(b0, z1, 0.2)
    return pr


def _local_prism(pts_xz, y0, y1, angle):
    """Polygon in the radial (x) / axial (z) plane extruded tangentially from y0 to y1, turned to angle."""
    w = cq.Workplane("XZ").polyline(pts_xz).close().extrude(-(y1 - y0)).translate((0, y0, 0)).val()
    return rot(w, angle)


def spoke_solid(angle):
    """Spoke 3.0 wide [lid 4.4], carried on to the roof (correction L-1)."""
    w = P["nut_spokes"][1]
    zb, zt = P["nut_spokes"][3]
    rj, ro = P["nut_join_r"], P["nut_spoke_out"]
    rl = P["nut_lumps"][1] + P["nut_lumps"][0] / 2        # 45.9: lump outer edge, where the 45 deg chamfer starts
    ri = P["bay_r"][1] - 1.0 - 0.1                         # 36.3: 0.1 inside the inner edge of the ring's 1 x 45 top chamfer, so that the
    #                                                          spoke's end stands on the ring's flat top and not in a V against the chamfer
    pts = [(ri, zb), (rl, zb), (ro, nut_roof(ro)), (ro, nut_roof(ro) + 1.2), (rj, nut_roof(rj) + 0.5), (rj, zt), (ri, zt)]
    return _local_prism(pts, -w / 2, w / 2, angle)


def lump_solid(angle):
    d, r, (z0, z1) = P["nut_lumps"]
    x, y = polar_xy(r, angle)
    c = cq.Workplane("XY").workplane(offset=z0).center(x, y).circle(d / 2).extrude(z1 - z0).faces("<Z").edges().chamfer(0.3).val()
    up = cylinder(d / 2, z1 - 0.1, nut_roof(P["nut_join_r"]) + 0.5, x, y)
    outer = sector(P["nut_join_r"], 60.0, z1 - 0.2, nut_roof(P["nut_join_r"]) + 0.6, angle, 40.0)
    return c.fuse(up.intersect(outer))


def lock_hole(angle):
    d, z_thread, z_drill = P["lock_hole"]
    x, y = polar_xy(P["nut_lumps"][1], angle)
    return cylinder(d / 2, P["nut_lumps"][2][0] - 0.5, z_drill, x, y)


def lslot_cutters(k):
    """L-slot k (entry 25 + 120k, locked 45 + 120k) as the cutters leave it [lid 4.4 machine access; audit G-18]:
      entry leg   end mill from below, radius = the slot's depth (1.1), its axis on the ring's inner face: 10 deg wide at the mouth,
                  quarter-round corners, up to z -9.2
      upper pass  dia 6.0 x 1.6 keyseat cutter, axis on r 33.6 (slot bottom r 36.6), floor z -10.8, roof -9.2, from the entry leg
                  to 0.3 deg beyond the locked angle
      ramp        the cutter going down 0.3 over 0.52 of travel (30 deg) into the dip
      dip         the cutter 0.3 lower (floor z -11.1) from 0.3 deg before to 0.3 deg beyond the locked angle
    Every end is the cutter's own radius R3.0 in plan (the definition's radial end wall and radial dip edges cannot be cut).
    The ear (2.0 wide, tip at x 36.35) sits in the dip with 0.37 beside each tip corner and more towards its root."""
    bs = P["bay_slot"]
    b0 = P["bay_r"][0]
    rs = b0 + bs["depth"]                                # 36.6: slot bottom
    a_in, a_lk = bs["entry"][k], bs["locked"][k]
    kd, kt, ktr = P["keyseat"]
    assert abs(kt - (bs["roof"] - bs["floor"])) < 1e-9, "the keyseat cutter's thickness is the slot's height"
    Rk = kd / 2.0
    rc = rs - Rk                                         # 33.6: cutter axis
    Re = bs["depth"]
    de = degrees(Re / b0)
    entry = arc_slot(b0, Re, a_in - bs["entry_w"] / 2 + de, a_in + bs["entry_w"] / 2 - de, P["bay_z"][0] - 0.5, bs["entry_top"])
    upper = arc_slot(rc, Rk, a_in, a_lk + ktr, bs["floor"], bs["roof"])
    d = bs["dip"]
    a_d0 = a_lk - ktr
    a_r0 = a_d0 - degrees(d / tan(radians(P["detent_ramp_deg"])) / (0.5 * (b0 + rs)))
    dip = arc_slot(rc, Rk, a_d0, a_lk + ktr, bs["floor"] - d, bs["floor"] + 0.1)
    # ramp: everything the cutter's underside passes on its way down from the upper floor (axis at a_r0) to the dip floor (axis at
    # a_d0). Built as a sheared prism: the cutter's disc with all that lies ahead of it, pushed along the move (0.3 down over the
    # ramp's length), then trimmed to the slot's own footprint between the two positions, so that its outer face IS the slot's
    # bottom r 36.6 and its back face is the cutter's own trailing arc (R3.0) at every height. The disc is taken 0.003 further out
    # than the cutter's axis so that the trailing arc runs into the slot's bottom instead of ending 0.001 short of it (a straight
    # move between two points of a circle falls inside the circle by that much).
    eps = 0.003
    cA, cB = polar_xy(rc + eps, a_r0), polar_xy(rc + eps, a_d0)
    mv = (cB[0] - cA[0], cB[1] - cA[1])
    ln = sqrt(mv[0] ** 2 + mv[1] ** 2)
    et = (mv[0] / ln, mv[1] / ln)                          # the way the cutter moves
    en = (et[1], -et[0])                                   # outward
    f, lr, wide = 0.25, 6.0, 1.0
    c0 = (cA[0] - f * mv[0], cA[1] - f * mv[1])            # begun a little above the floor
    p_out = (c0[0] + Rk * en[0], c0[1] + Rk * en[1])
    p_back = (c0[0] - Rk * et[0], c0[1] - Rk * et[1])
    p_in = (c0[0] - Rk * en[0], c0[1] - Rk * en[1])
    p_in2 = (p_in[0] + lr * et[0], p_in[1] + lr * et[1])
    p_far = (c0[0] + (Rk + wide) * en[0], c0[1] + (Rk + wide) * en[1])
    p_far2 = (p_far[0] + lr * et[0], p_far[1] + lr * et[1])
    face = cq.Face.makeFromWires(cq.Workplane("XY").moveTo(*p_out).threePointArc(p_back, p_in).lineTo(*p_in2).lineTo(*p_far2).lineTo(*p_far)
                                 .close().wires().val())
    k_ = 1.0 + f + 0.3
    ahead = cq.Solid.extrudeLinear(face.translate(V(0, 0, bs["floor"] + f * d)), V(k_ * mv[0], k_ * mv[1], -k_ * d))
    ramp = ahead.intersect(arc_slot(rc, Rk, a_r0 - 1.0, a_d0, bs["floor"] - d, bs["floor"] + 0.05))    # the footprint begins behind the ramp: it gives the slot's bottom radius and the heights only
    assert ramp.isValid() and ramp.Volume() > 1.0, "clamp nut: the detent ramp could not be built"
    return [entry, upper, dip, ramp]


def cut_lslot(body, k):
    """Cut L-slot k and PROVE it is cut (OCC can skip a cut without an error): first with the four cutter volumes fused into one
    tool, else one after another; no nut material may be left inside any of them."""
    pieces = lslot_cutters(k)

    def left(b):
        return sum(common_volume(b, t) for t in pieces)
    tool = pieces[0]
    for t in pieces[1:]:
        tool = tool.fuse(t)
    try:                                                   # one face per surface of the tool, so that the cut leaves no strips
        tc = tool.clean()
        if tc.isValid() and len(tc.Solids()) == 1 and abs(tc.Volume() - tool.Volume()) < 1e-3:
            tool = tc
    except Exception:  # noqa
        pass
    sol = tool.Solids()
    tries = [lambda: body.cut(sol[0])] if len(sol) == 1 else []
    tries.append(lambda: cut_all(body, [pieces[1], pieces[2], pieces[3], pieces[0]], sequential=True))
    tries.append(lambda: cut_all(body, pieces[::-1], sequential=True))
    for fn in tries:
        try:
            out = fn()
        except Exception:  # noqa
            continue
        if out.isValid() and len(out.Solids()) == 1 and left(out) < 1e-4:
            try:                                         # one face per surface (the dip floor and the slot's bottom are cut in pieces)
                cl = out.clean()
                if cl.isValid() and len(cl.Solids()) == 1 and abs(cl.Volume() - out.Volume()) < 1e-6:
                    out = cl
            except Exception:  # noqa
                pass
            return out
    raise AssertionError("clamp nut: L-slot %d could not be cut cleanly" % k)


def build_nut(env=False, shift=0.0, rot_deg=None):
    """Clamp nut in the nut frame, turned by rot_deg (default nut_rot) and moved down by shift (thicker glass)."""
    rot_deg = P["nut_rot"] if rot_deg is None else rot_deg
    bore_r = (P["thread"]["int_pitch"][0] if env else P["thread"]["int_minor"][0]) / 2
    pr = nut_profile(bore_r)
    bpr = bay_profile()
    body = pr.revolve()
    adds = [bpr.revolve()]
    adds += [spoke_solid(a) for a in P["nut_spokes"][0]]
    adds += [lump_solid(a) for a in P["nut_spokes"][0]]
    n, d, r, a0, tip = P["nut_posts"]
    for i in range(n):
        x, y = polar_xy(r, a0 + 360.0 * i / n)
        post = cq.Workplane("XY").workplane(offset=tip).center(x, y).circle(d / 2).extrude(nut_roof(r - d / 2) + 0.6 - tip)
        adds.append(post.faces("<Z").edges().chamfer(0.2).val())
    body = fuse_all(body, adds)
    for k in range(3):
        body = cut_lslot(body, k)
    cuts = [lock_hole(a) for a in P["nut_spokes"][0]]
    sa, sw, sd = P["nut_sight"]
    zf = P["nut_roof"][0][1]
    cuts += [rot(stroke([(bore_r - 2.0, 0.0), (P["nut_roof"][1][0] - sw / 2, 0.0)], sw, zf - 0.2, zf + sd), a) for a in sa]   # round end R1.1 at r 44.75
    ma, mw, md = P["nut_marks"][:3], P["nut_marks"][3], P["nut_marks"][4]
    lip = P["nut_lip"][0]
    for a in ma:
        tri = cq.Workplane("XY").workplane(offset=-12.0).polyline([(lip - md, 0), (lip + 0.5, -mw / 2 - 0.5 * mw / md), (lip + 0.5, mw / 2 + 0.5 * mw / md)]).close().extrude(6.0).val()
        cuts.append(rot(tri, a))
    body = cut_all(body, cuts)
    if rot_deg:
        body = rot(body, rot_deg)
    if shift:
        body = body.translate(V(0, 0, -shift))
    return body, [pr, bpr]


def nut_shift(t):
    """How much lower the nut (and the cartridge on it) sits than with 3.0 mm glass [lidN nut.shift_t]."""
    return glass_under(P["ref_r"], P["gl_t"]) - glass_under(P["ref_r"], t)


# ============================================================================================ soft parts and the lock screw
def build_g1():
    r0, r1 = P["r4_joint"]["g1"]["r"]                     # r4: 50.0 to 53.7, its edge 0.3 inside the base ring's face [R4_joint 2.3, brief 10.32 item 4]
    fu0, fu1 = P["hub_flange_under"]
    rm = 0.5 * (r0 + r1)
    pr = Profile("G1")
    pr.pt(r0, glass_top(r0) + G).arc((rm, glass_top(rm) + G), (r1, glass_top(r1) + G))
    pr.pt(r1, _cone(fu0, fu1, r1) - G).pt(r0, _cone(fu0, fu1, r0) - G)
    return pr.revolve()


def build_s7():
    c, od, sq = P["s7"][2], P["s7"][1], P["s7"][3]
    w = od + 0.5 * sq
    r0, r1 = c - w / 2, c + w / 2
    pr = Profile("S7")
    rm = 0.5 * (r0 + r1)
    pr.pt(r0, glass_top(r0) + G, 0.6).pt(rm, glass_top(rm) + G).pt(r1, glass_top(r1) + G, 0.6)
    pr.pt(r1, groove_bottom(r1) - G, 0.6).pt(r0, groove_bottom(r0) - G, 0.6)
    return pr.revolve()


def build_g2(t=None, shift=0.0):
    t = P["gl_t"] if t is None else t
    r0, r1 = P["g2"][2]
    rm = 0.5 * (r0 + r1)
    pr = Profile("G2")
    pr.pt(r0, nut_top(r0) - shift + G).pt(r1, nut_top(r1) - shift + G)
    pr.pt(r1, glass_under(r1, t) - G).arc((rm, glass_under(rm, t) - G), (r0, glass_under(r0, t) - G))
    return pr.revolve()


def build_g6(shift=0.0):
    c1 = P["nut_collar"][1]
    z0 = nut_top(c1) + 0.2 + G
    return rect_profile(c1 + G, c1 + P["g6"][0] - 0.03, z0, z0 + P["g6_z"]).revolve().translate(V(0, 0, -shift))


def lock_screw_solid(lump_angle_hub):
    """ISO 4028 M3 x 6 dog point, dog UP, run up until it touches the notch roof and backed off a quarter turn (0.125)."""
    s = hardware.dog_point_m3x6(worst=True).mirror("XY")    # dog up: socket end at z 0, tip at z +6
    tip = P["sleeve_z_bot"] + P["notch"][1] - 0.125
    x, y = polar_xy(P["nut_lumps"][1], lump_angle_hub)
    return s.translate(V(x, y, tip - 6.0))


def screw_lump_angle():
    """The lump (nut frame) that faces a hub notch when the nut is turned by nut_rot, and its angle in the hub frame."""
    for a in P["nut_spokes"][0]:
        h = (a + P["nut_rot"]) % 360.0
        if abs((h + 1e-6) % 30.0) < 1e-3 or abs(h % 30.0 - 30.0) < 1e-3:
            return a, h
    raise AssertionError("nut_rot does not put a lump on a notch")


def build(Pp=None):
    hub = build_hub()
    nut, profs = build_nut()
    nut_env, _ = build_nut(env=True)
    a_nut, a_hub = screw_lump_angle()
    parts = [hub,
             Part("M-H02", "clamp-nut", "Clamp nut: collar in the glass hole, internal M87.6 x 1.5, top cone under G2, slot roof, 6 posts, "
                  "3 spokes with lock lumps (M3), bayonet ring with 3 L-slots, 3 sight notches, 3 marks", "lid", "CNC_AL",
                  "aluminium 6061-T6, black anodise Type II 8-15 um, NO bead blasting", shape=nut, envelope=nut_env, density=P["rho"]["AL"],
                  profiles=profs, asm_step="L9", asm_dir=(0, 0, 1), asm_with="nut", level="real", owner="lid",
                  rules=dict(wall=0.8, hole=P["lock_hole"][0]),
                  notes="Thread M87.6 x 1.5 internal: minor 85.98 +0.30/0, pitch 86.73 +0.21/0 (6H plus 0.10); fitted pair with M-H01. "
                        "Modelled turned on %.0f deg (locked: lump %.0f on the notch at %.0f). Corrections L-1 (spokes joined to the "
                        "underside) and L-2 (lump holes on through the thread)." % (P["nut_rot"], a_nut, a_hub)),
             Part("G1", "hub-gasket", "Hub gasket G1: 1.6 BLACK silicone sheet r 50.0 to 53.7 (edge 0.3 inside the hub's base ring), template C, squeezed to 1.5 under the hub flange", "lid",
                  "CUT", "black silicone rubber sheet 1.6, 50 to 60 Shore A, 200 C (purchase line 11b; product UNCONFIRMED, R4_joint U8)", shape=build_g1(), density=P["rho"]["SIL"], asm_step="L8", asm_with="hub",
                  level="real", owner="lid", bought=True),
             Part("S7", "hub-spring-ring", "Spring ring S7: 2 x 3 silicone tube (BP-44), 302 mm, ends butted, in the groove under the hub flange, "
                  "squeezed 1.3", "lid", "CUT", "silicone tube 2 x 3", shape=build_s7(), density=P["rho"]["SIL"],
                  fixed_mass=3.14159 / 4 * (9 - 4) * 302.0 * P["rho"]["SIL"] / 1000.0, asm_step="L8", asm_with="hub",
                  level="real", owner="lid", bought=True, unconfirmed=["BP-44 2 x 3 tube: no-name listing, hardness and tolerance UNCONFIRMED (measure OD 3.0 +-0.15)"]),
             Part("G2", "nut-gasket", "Nut gasket G2: 0.8 silicone (BP-45, McMaster 86465K21, measured 0.70 to 0.90), r 46.3 to 62.0, template D",
                  "lid", "CUT", "silicone rubber 204 C, FDA", shape=build_g2(), density=P["rho"]["SIL"], asm_step="L9", asm_with="nut",
                  level="real", owner="lid", bought=True),
             Part("G6", "centring-band", "Centring band G6: 0.8 silicone (BP-45) 4 x 283, bonded round the nut's collar with a dot of RTV108",
                  "lid", "CUT", "silicone rubber 260 C (Zoro BULK-RS-S60-50)", shape=build_g6(), density=P["rho"]["SIL"], asm_step="L9",
                  asm_with="nut", level="real", owner="lid", bought=True),
             Part("BP-50(lid)", "lock-screw", "Lock screw: M3 x 6 dog-point set screw ISO 4028 A2 (1.5 mm key), one fitted, in the lump "
                  "that faces a hub notch; dab of RTV108", "lid", "BOUGHT", "stainless A2", shape=lock_screw_solid(a_hub), fixed_mass=0.3,
                  asm_step="L11", asm_dir=(0, 0, 1), asm_with="nut", level="real", owner="lid", bought=True,
                  unconfirmed=["BP-50(lid) dog length 1.5-1.75 and dia 1.75-2.0 from a listing not opened: measure the dog (longer than 1.2)"])]
    return parts, dict(nut_rot=P["nut_rot"], screw_lump=(a_nut, a_hub),
                       part_frame={"M-H02:clamp-nut": build_nut(rot_deg=0.0)[0]})   # the nut in its own frame (definition angles) for STEP and drawing


if __name__ == "__main__":
    parts, D = build()
    for p in parts:
        bb = p.shape.BoundingBox()
        print("%-11s %-16s valid %s %7.1f g  z %.2f..%.2f r %.2f" % (p.pn, p.name, p.shape.isValid(), p.mass(), bb.zmin, bb.zmax, bb.xmax))
    print(D)
