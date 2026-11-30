"""PanHalo P1 - lower lid: the cartridge. Cap with chimney M-C01, nozzle ring M-C02 (acetal, the only ring), six pads S4,
basket cord S5, and the r4 replaceable filter cartridge: frame M-C10, top grid M-C11, lip G11, pleat pack BP-05, carbon BP-06.

Round r4 (R4_cartridge.md Revision B, closed; brief 10.29, 10.32 item 7, 10.34): the aluminium frame M-C04, the frame band G7,
the carbon wrap G8 and the carbon plug in the chimney are DELETED. The cartridge is one unit shaped like a top hat: a printed
ring with the potted pleat pack, three spokes, a cup with the carbon that goes up into the cap's chimney (0.5 gap, no seal), a
silicone lip G11 on the skirt's bore, two hook tabs. It lies on the basket's ledge and stops 0.40 under the cap's inner roof.
The cap's only r4 change: a 1.0 x 30 deg lead-in on the chimney's top outer edge (for the drum's pilot sleeve). Parameters of
the cartridge: P["r4_lid"] (params_r4_lid.py); checks: r4_checks_cart.py.

Source (r3 parts): lid definition 4.5 (cap), 4.6 (rings), 2.2 (S4, S5), 10 (joint), 11.2 steps 12 to 17; brief 10.9, 10.10
item 2, 10.12 (simplification: no magnets, no pockets, no 1.5 mm ring, no PEEK ring); P1_r2_lid_numbers.json (ear.*, ring.*, pad.*).
Every height is the LOCKED state (ears in the detent), 3.0 mm glass. The cartridge hangs on the nut, so it is turned with the
nut (params nut_rot) and moves down with it on thicker glass (lid_hub_nut.nut_shift). Angles below are the cap's own frame.

CAP M-C01, 6061-T6 from bar dia 155 x 40 (or plate), black anodise Type II, NO bead blasting. Lathe from above and from below;
mill from above (ears' flanks, the engraved lines and LOCK text); mill from below (keys).
  Plug stops: the definition's three bosses (270, 30, 150 deg; 5.5 wide; r 29.6 to the chimney wall; z 5.75 to 8.25). In r4
       they stand 0.80 over the cartridge cup's top and back up its bonded top grid M-C11.
  The acetal ring with its bore sized for 15 C (dia 137.68) is the only nozzle ring (brief 10.10 item 2, 10.12 item 4).
"""
import os
import sys
from math import asin, atan2, cos, degrees, pi, radians, sin, sqrt, tan

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from bought import soft  # noqa: E402
from lib import Part, Profile, box, compound, cut_all, cylinder, fuse_all, poly_profile, polar_xy, rect_profile, rot, sector  # noqa: E402
from lid_lib import arc_slot, stroke, tab_solid  # noqa: E402
from params import GL_CZ, P, glass_under  # noqa: E402

G = P["contact_gap"]
(R0C, Z0C), (R1C, Z1C) = P["cap_cone"]


def floor(r):
    """Slot floor of the cap (the cone through (42, -13.5) and (74, -17.9)) [lid 4.5]."""
    return Z0C + (Z1C - Z0C) * (r - R0C) / (R1C - R0C)


# ============================================================================================ cap M-C01
def cap_profile():
    c0, c1 = P["chim_r"]
    zc0, zc1 = P["chim_z"]
    rd, (rz0, rz1) = P["land_relief"]                     # 0.25 deep from z -20.4 (the flat) up to -17.9: the ring's bead runs in it
    assert abs(P["land_d"] / 2 - 68.8) < 1e-9 and abs(rz0 - P["cap_flat"][0]) < 1e-9
    pr = Profile("cap with chimney M-C01")
    # the chimney's top inner corner is left square in the model: the three plug stops stand flush in it (drawing: break 0.2)
    la, lang = P["r4_lid"]["cap_chim_lead"]               # r4 (brief 10.32 item 7): lead-in on the chimney's top outer edge, 1.0 x 30 deg to the axis
    lr = la * tan(radians(lang))                           # 0.577 in radius
    rn = P["r4_lid"]["cap_neck_r"]                        # r4 corrections (audit CG-1, brief 10.39 item 1): outer face 71.2 -> 71.5, neck 0.56 -> 0.82
    assert abs(P["cap_flat"][1][1] - rn) < 1e-9 and abs(P["cap_ledge"][1][0] - rn) < 1e-9
    pts = [((c0, zc0), 0.2), ((c0, zc1), 0.0), ((c1 - lr, zc1), 0.0), ((c1, zc1 - la), 0.0), ((c1, -12.7), 0.5), ((40.0, -12.7), 0.0), ((42.0, -13.5), 0.0),
           ((68.8, floor(68.8)), 0.15), ((68.8, rz1), 0.0), ((68.8 - rd, rz1), 0.0), ((68.8 - rd, rz0), 0.0),      # land, then its relief (turned)
           ((rn, -20.4), 0.2), ((rn, -21.4), 0.5), ((75.5, -21.4), 0.3),
           ((75.5, -22.2), 0.3), ((73.0, -22.2), 0.5), ((73.0, -27.0), 0.3), ((70.85, -27.0), 0.2), ((70.85, -21.4), 0.2),
           ((69.2, -21.4), 0.2), ((69.2, -21.0), 0.2), ((67.6, -21.0), 0.2), ((67.6, -18.22), 0.5), ((42.0, -14.7), 0.0),
           ((38.0, -14.5), 0.0), ((c1, zc0), 0.0)]
    for (r, z), f in pts:
        pr.pt(r, z, f)
    return pr


def engrave(tool, depth, r0, r1):
    """Constant-depth engraving of a vertical tool into the slot-floor cone between r0 and r1."""
    shell = poly_profile([(r0, floor(r0) + 0.05), (r1, floor(r1) + 0.05), (r1, floor(r1) - depth), (r0, floor(r0) - depth)], "engrave").revolve()
    return tool.intersect(shell)


def _ear(angle):
    """Ear 2.0 wide x 1.3 high x 1.1 proud [lid 4.5], lower corners R0.3; where its flanks meet the chimney the cutter leaves R0.5."""
    z0, z1 = P["ears"][2]
    e = tab_solid(P["chim_r"][1], P["ears"][3], P["ears"][1] / 2, P["cap_root_R"]["ear"], z0, z1)
    low = [ed for ed in e.Edges() if abs(ed.BoundingBox().zmax - z0) < 1e-6 and abs(ed.BoundingBox().zmin - z0) < 1e-6
           and ed.BoundingBox().xlen > 0.2 and abs(ed.Center().y) > 0.5 and ed.Center().x > P["chim_r"][1] + 0.02]
    try:
        f = e.fillet(P["ear_R"], low)
        e = f if f.isValid() else e
    except Exception:  # noqa  (keep the plain ear if OCC refuses)
        pass
    return rot(e, angle)


def key_z():
    """Keys z range: the definition's -24.2 to -22.2, with the underside raised to the cord groove's top (-24.1): the groove is
    turned right across the key ring, so nothing of a key can stand below it (audit G-16: a 0.1 x 0.7 lip)."""
    z0, z1 = P["cap_keys"][3]
    gw, _, gz = P["cord_groove"]
    return max(z0, gz + gw / 2), z1


def _key(angle):
    w = P["cap_keys"][1]
    z0, z1 = key_z()
    k = tab_solid(P["skirt"][0] / 2, P["cap_keys"][2], w / 2, P["cap_root_R"]["key"], z0, z1)
    k = cq.Workplane(obj=k).edges("|Z and >X").fillet(0.2).val()
    return rot(k, angle)


# single-line letters: cutter centre-lines in (u, v), u along the reading direction, v up, on a cell W wide and H tall.
# Each entry: (points, closed). An arm that starts on a stem starts 0.06 inside it, so that no two cutter paths end on the same point.
def _glyphs(W, H):
    c = 0.28 * W
    return {
        "L": [([(0, H), (0, 0), (0.85 * W, 0)], False)],
        "O": [([(c, 0), (W - c, 0), (W, c), (W, H - c), (W - c, H), (c, H), (0, H - c), (0, c)], True)],
        "C": [([(W, H - c), (W - c, H), (c, H), (0, H - c), (0, c), (c, 0), (W - c, 0), (W, c)], False)],
        "K": [([(0, 0), (0, H)], False), ([(0.06, 0.40 * H), (W, H)], False), ([(0.30 * W, 0.40 * H + 0.30 * 0.60 * H), (W, 0)], False)],
    }


def lock_text_layout():
    """LOCK and its arrow on the cap's slot floor, cap frame. The text starts at the start angle and reads towards +theta
    (counter-clockwise seen from above), letter tops towards the axis: the right way up for someone looking at the near side of
    the ring, and the way the cartridge turns to lock. The arrow follows on the same radius and points the same way.
    Returns the letter paths [(xy points, closed)], the arrow (shaft angles, head outline xy), the radial band, the end angle."""
    txt, H, _, a_start, r_mid = P["cart_lock_text"]
    sw, W, gap = P["cap_engrave"]
    G_ = _glyphs(W, H)
    r_base = r_mid + H / 2.0                               # letter feet on the larger radius, tops towards the axis

    def at(u, v):
        return polar_xy(r_base - v, a_start + degrees(u / r_mid))
    paths = []
    u0 = 0.0
    for ch in txt:
        for line, closed in G_[ch]:
            paths.append(([at(u0 + u, v) for u, v in line], closed))
        u0 += W + sw + gap                                 # stroke edges of neighbouring letters stand `gap` apart
    L, _ = P["lid_marks_arrow"]
    ua, ub = u0 + 0.6, u0 + 0.6 + L
    hl, hw = 2.2, 0.85                                     # head: a small solid triangle (its corners are the cutter's radius)
    head = [at(ub - sw / 2, H / 2.0), at(ub - hl, H / 2.0 + hw), at(ub - hl, H / 2.0 - hw)]
    shaft = (a_start + degrees(ua / r_mid), a_start + degrees((ub - 0.6 * hl) / r_mid))    # the shaft ends inside the head
    return paths, (shaft, head), (r_mid - H / 2.0 - sw / 2, r_mid + H / 2.0 + sw / 2), a_start + degrees(ub / r_mid)


def lock_text_tool():
    paths, (shaft, head), rr, _ = lock_text_layout()
    sw = P["cap_engrave"][0]
    r_mid = P["cart_lock_text"][4]
    sol = [stroke(pts, sw, -24.0, -12.0, closed=closed) for pts, closed in paths]
    sol.append(arc_slot(r_mid, sw / 2, shaft[0], shaft[1], -24.0, -12.0))
    sol.append(stroke(head, sw, -24.0, -12.0, filled=True))
    tool = sol[0]
    for s in sol[1:]:
        tool = tool.fuse(s)
    return tool, rr


def build_cap():
    pr = cap_profile()
    body = pr.revolve()
    adds = [_ear(a) for a in P["ears"][0]] + [_key(a) for a in P["cap_keys"][0]]
    c0 = P["chim_r"][0]
    bz0, bz1 = P["mag_boss"][3]
    # three plug stops (the carbon plug's top seat, z 5.75): the definition's three bosses at 270, 30, 150 deg, 5.5 wide, from
    # r 29.6 to the chimney wall, now plain (no magnet pockets) [lid 4.5; brief 10.12]
    adds += [rot(tab_solid(c0, P["mag_boss"][1], P["mag_boss"][2] / 2, P["cap_root_R"]["stop"], bz0, bz1), a) for a in P["mag_boss"][0]]
    body = fuse_all(body, adds)
    # cord groove: 2.2 wide, bottom dia 143.3, centre z -25.2 (turned; the keys' underside is its top, see _key)
    gw, gd, gz = P["cord_groove"]
    body = body.cut(rect_profile(gd / 2, P["cap_keys"][2] + 0.5, gz - gw / 2, gz + gw / 2).revolve())      # right across the keys, as the lathe cuts it
    # three engraved lines on the slot floor (lock marks) and the LOCK text with an arrow
    ma, md, ml, (mr0, mr1) = P["cap_marks"]
    w = P["cap_engrave"][0]
    marks = [engrave(rot(stroke([(mr0 + w / 2, 0.0), (mr1 - w / 2, 0.0)], w, -24.0, -10.0), a), md, mr0 - 0.5, mr1 + 0.5) for a in ma]
    tool, (tr0, tr1) = lock_text_tool()
    marks.append(engrave(tool, P["cart_lock_text"][2], tr0 - 0.5, tr1 + 0.5))
    body = cut_all(body, marks)
    return body, pr


# ============================================================================================ nozzle rings
def ring_profile(bore_d, bead_d, gap):
    rb, rbe = bore_d / 2, bead_d / 2
    z_crest = -16.54 + (P["nozzle_gap"] - gap)               # M-C02b: crest 0.5 higher
    zb = P["ring_profile"][-1][1]                            # -19.4
    hb, ch = P["ring_bead_h"], P["ring_bead_chamfer"]
    pr = Profile("nozzle ring %.1f" % gap)
    pr.pt(rb, floor(rb)).pt(74.0, -17.9).pt(75.5, z_crest).pt(76.0, z_crest - 0.6, 0.2).pt(75.5, z_crest - 1.2)
    pr.pt(75.5, zb, 0.2).pt(rbe + ch, zb).pt(rbe, zb + ch).pt(rbe, zb + hb).pt(rb, zb + hb)
    return pr, z_crest


def rib_solid(angle, z_crest):
    n, w, a0, (r0, r1) = P["ring_ribs"]
    Ri = P["gl_R"] - P["gl_t"]                               # 169.0: the rib tops lie on this sphere, centred as the glass
    ball = cq.Solid.makeSphere(Ri, V(0, 0, GL_CZ), angleDegrees1=-90, angleDegrees2=90)
    r_crest = P["ring_profile"][2][0]                        # 75.5: the rib's outer end lies on the crest's own radius (audit G-17:
    #                                                          ending 0.05 short of it left a V-groove 0.05 x 0.05 at each rib's foot)
    b = box(r0, r_crest + 1.0, -w / 2, w / 2, -18.6, -13.0).intersect(ball).intersect(cylinder(r_crest, -19.0, -12.0))
    try:
        top = [e for e in b.Edges() if e.Center().z > floor(r1) + 0.3 and abs(abs(e.Center().y) - w / 2) < 1e-3
               and not (e.BoundingBox().xlen < 0.5 and e.Center().x > r_crest - 0.5)]
        b = b.fillet(P["ring_rib_R"], top)
    except Exception:  # noqa  (keep the plain rib)
        pass
    return rot(b, angle)


def build_ring(material, gap=None):
    gap = P["nozzle_gap"] if gap is None else gap
    bore = P["ring_bore"][material]
    pr, z_crest = ring_profile(bore, P["ring_bead_d"][material], gap)
    body = pr.revolve()
    n, w, a0, _ = P["ring_ribs"]
    body = fuse_all(body, [rib_solid(a0 + 360.0 * i / n, z_crest) for i in range(n)])
    return body, pr, z_crest


# ============================================================================================ r4: the replacement cartridge
# R4_cartridge.md Revision B (closed), section 2 (frame M-C10, top grid M-C11), 4.1 (lip G11), 6 (pack BP-05, carbon BP-06);
# brief 10.29, 10.34. Parameters: P["r4_lid"] (params_r4_lid.py). Every height with the cap locked, 3.0 glass, the cap's own angles.
C4 = P["r4_lid"]


def cap_under(r):
    """Underside of the cap's body (the cap profile above): (35.25,-13.75) (38,-14.5) (42,-14.7) (67.6,-18.22)."""
    pts = [(P["chim_r"][1], P["chim_z"][0]), (38.0, -14.5), (42.0, -14.7), (67.6, -18.22)]
    for (r0, z0), (r1, z1) in zip(pts, pts[1:]):
        if r0 <= r <= r1:
            return z0 + (z1 - z0) * (r - r0) / (r1 - r0)
    raise ValueError(r)


def c10_ring_profile():
    """Ring wall, flange (no rim), the two lip ribs with the groove between them [R4_cartridge 2.1]. The lower rib's outer top
    edge is the lip's hinge: R0.4. The flange's root on the ring's outside R0.5."""
    r0, r1 = C4["c10_ring_r"]
    z0, z1 = C4["c10_ring_z"]
    fr, (fz0, fz1) = C4["c10_flange_r"], C4["c10_flange_z"]
    ru, ruz0, ruz1 = C4["c10_rib_up"]
    rl, rlz0, rlz1 = C4["c10_rib_lo"]
    assert abs(C4["c10_groove"][0] - r1) < 1e-9 and abs(C4["c10_groove"][1] - rlz1) < 1e-9 and abs(C4["c10_groove"][2] - ruz0) < 1e-9
    pr = Profile("cartridge frame M-C10 ring")
    for (r, z), f in [((r0, z0), 0.0), ((fr, z0), 0.0), ((fr, fz1), 0.3), ((r1, fz1), C4["c10_root_R"]), ((r1, rlz0), 0.0),
                      ((rl, rlz0), 0.0), ((rl, rlz1), 0.4), ((r1, rlz1), 0.0), ((r1, ruz0), 0.0), ((ru, ruz0), 0.0),
                      ((ru, ruz1), 0.0), ((r1, ruz1), 0.0), ((r1, z1), 0.0), ((r0, z1), 0.0)]:
        pr.pt(r, z, f)
    return pr


def c10_spoke_profile():
    """(r, z) outline of one spoke, cut to its plan afterwards. Top 1.0 under the cap's underside; underside on the fold tips
    (z -21.0) out to the web, a step at r 45 to z -20.25 (root R0.5), the foot under the cup's floor to r 29.5. The outline runs
    1.0 down into the web (r 64.5 to 66.6) so that the spoke's root on the web's inner face is a real R0.5 [R4_cartridge 2.1]."""
    g = C4["c10_spoke_gap_cap"]
    ro = C4["c10_spoke_r_out"]
    R = C4["c10_root_R"]
    c1 = C4["c10_cup_r"][1]
    cz0 = C4["c10_cup_z"][0]
    (u0r, u0z), (u1r, u1z), (u2r, u2z), (u3r, u3z) = C4["c10_spoke_under"]
    (f0r, f0z), (f1r, f1z) = C4["c10_spoke_foot"]
    w0 = C4["c10_web_r"][0]
    assert abs(u3r - c1) < 1e-9 and abs(f0r - c1) < 1e-9 and abs(f1z - cz0) < 1e-9 and abs(u0r - ro) < 1e-9
    pr = Profile("spoke side")
    for (r, z), f in [((f1r, cz0), 0.0), ((c1, cz0), 0.0), ((c1, cap_under(P["chim_r"][1]) - g), R), ((P["chim_r"][1], cap_under(P["chim_r"][1]) - g), 0.0),
                      ((38.0, cap_under(38.0) - g), 0.0), ((42.0, cap_under(42.0) - g), 0.0), ((ro, cap_under(ro) - g), 0.0),
                      ((ro, u0z - 1.0), 0.0), ((w0, u0z - 1.0), 0.0), ((w0, u0z), R), ((u1r, u1z), 0.25), ((u2r, u2z), R),
                      ((u3r, u3z), 0.0), ((f0r, f0z), 0.0)]:
        pr.pt(r, z, f)
    return pr


def c10_spoke(a):
    w, wo = C4["c10_spoke_w"]
    w0 = C4["c10_web_r"][0]
    side = c10_spoke_profile().revolve()
    # the full width 8.0 starts at r 63.9, before the R0.5 root on the web's face (r 64.0 to 64.5), so that the root's sides are the web's
    # own flanks (r4 corrections: a taper to r 64.5 left 0.01-wide slivers beside the root, row FX-2)
    xf = w0 - C4["c10_root_R"] - 0.3
    plan = cq.Workplane("XY").polyline([(20.0, -w / 2), (50.0, -w / 2), (xf, -wo / 2), (68.0, -wo / 2), (68.0, wo / 2), (xf, wo / 2),
                                        (50.0, w / 2), (20.0, w / 2)]).close().extrude(40.0).translate((0, 0, -35.0)).val()
    return rot(side.intersect(plan), a)


def c10_web(a):
    """The web: a radial tab standing in the ring's bore, 8.0 wide, r 64.5 to the ring, with R0.5 where its flanks meet the bore
    (plan); its top z -21.0 inside r 66.6, z -21.4 outside (level with the ring's top: the ring alone is the up stop)."""
    (w0, w1), ww = C4["c10_web_r"], C4["c10_web_w"]
    zt_in, zt_out = C4["c10_web_top_z"]
    r_bore = C4["c10_ring_r"][0]
    z0 = C4["c10_ring_z"][0]
    web = tab_solid(r_bore, w0 - 0.5, ww / 2, C4["c10_root_R"], z0, zt_in, overlap=w1 - r_bore + 0.3)
    # r4 corrections (audit CG-2): the web's inner face and its top step are arcs (r 64.5, r 66.6), as the spoke's revolved ends, so
    # that no crescent sliver is left where they meet (was: planes x = 64.5 and x = 66.6)
    web = web.cut(cylinder(w0, z0 - 1.0, zt_in + 1.0))
    web = web.cut(rect_profile(C4["c10_spoke_r_out"], 70.0, zt_out, zt_in + 1.0).revolve())
    return rot(web, a)


def c10_tab(a):
    """Finger tab with its hook lip, revolved as an arc (r4 corrections: cart_check F1, F7; audit CG-4; brief 10.39 item 2): tab r 67.0
    to 69.4 (2.4 thick), z -35.3 to the flange, 20.0 long at its outer face; hook lip r 65.5 to 67.0, z -35.3 to -33.3. Roots R0.5 at
    the tab's outer face under the flange (its round ends at r 69.9 on the flange: 1.1 to the basket ledge's edge cold) and at the
    hook under the tab. Free edges R0.3 (along the arc in the outline; the two end faces' edges by a fillet), the hook's top inner
    edge, on which the fingernail pulls, R0.2."""
    t0, t1 = C4["c10_tab_r"]
    tz = C4["c10_tab_z"]
    hr, hz0, hz1 = C4["c10_hook"]
    R = C4["c10_root_R"]
    e3, e2 = C4["c10_tab_edge"]
    fz0, fz1 = C4["c10_flange_z"]
    r_bore = C4["c10_ring_r"][0]
    assert abs(hz0 - tz) < 1e-9
    pts = [((hr, tz), e3), ((t1, tz), e3), ((t1, fz0), R), ((t1 + 1.0, fz0), 0.0), ((t1 + 1.0, fz0 + 1.0), 0.0), ((r_bore, fz0 + 1.0), 0.0),
           ((r_bore, fz0), 0.0), ((t0, fz0), 0.0), ((t0, hz1), R), ((hr, hz1), e2)]
    pr = Profile("tab")
    for (r, z), f in pts:
        pr.pt(r, z, f)
    span = degrees(C4["c10_tab_len"] / t1)
    tab = pr.revolve(span, -span / 2)
    # edge breaks on the two end faces (radial planes): every edge of an end face that lies wholly under the flange
    ends = []
    for fc in tab.Faces():
        if fc.geomType() != "PLANE":
            continue
        n = fc.normalAt()
        if abs(n.z) > 1e-6:
            continue
        ends += [e for e in fc.Edges() if e.BoundingBox().zmax < fz0 - 0.05]
    for sel in (ends, [e for e in ends if e.geomType() == "LINE"]):
        try:
            f_ = tab.fillet(e3, sel)
            if f_.isValid() and len(f_.Solids()) == 1:
                tab = f_
                break
        except Exception:  # noqa  (keep the sharp end edges if OCC refuses; the row K16b says which)
            pass
    return rot(tab, a)


def c10_cup():
    c0, c1 = C4["c10_cup_r"]
    cz0, cz1 = C4["c10_cup_z"]
    ch = C4["c10_cup_chamfer"]
    ft = C4["c10_floor_t"]
    cup = poly_profile([(c0, cz0), (c1, cz0), (c1, cz1 - ch), (c1 - ch, cz1), (c0, cz1)], "cup").revolve()
    nw, nd, nang = C4["c10_top_notch"]
    cup = cut_all(cup, [rot(box(c0 - 0.5, c1 + 0.5, -nw / 2, nw / 2, cz1 - nd, cz1 + 0.5), a) for a in nang])
    grid = [rect_profile(g0, g1, cz0, cz0 + ft).revolve() for g0, g1 in C4["c10_floor_rings"]]
    grid.append(cylinder(C4["c10_floor_hub_d"] / 2, cz0, cz0 + ft))
    for bw, angs in C4["c10_floor_bars"]:
        grid += [rot(box(0.0, c0 + 0.3, -bw / 2, bw / 2, cz0, cz0 + ft), a) for a in angs]
    return fuse_all(cup, grid)


def build_c10():
    """Frame M-C10: ring + two potting beads + three webs and spokes + cup with floor grid + two hook tabs; one solid."""
    ring = c10_ring_profile().revolve()
    (b0, b1), (b2, b3), bh = C4["c10_pot_bead"]
    r0 = C4["c10_ring_r"][0]
    adds = [poly_profile([(r0 + 0.05, z0), (r0 - bh, z0 + bh), (r0 - bh, z1 - bh), (r0 + 0.05, z1)], "bead").revolve() for z0, z1 in ((b0, b1), (b2, b3))]
    for a in C4["c10_spoke_ang"]:
        adds += [c10_web(a), c10_spoke(a)]
    adds.append(c10_cup())
    adds += [c10_tab(a) for a in C4["c10_tab_ang"]]
    body = fuse_all(ring, adds)
    if not (body.isValid() and len(body.Solids()) == 1):
        acc = ring
        for s in adds:
            acc = acc.fuse(s)
        body = acc.clean() if acc.clean().isValid() else acc
    assert body.isValid() and len(body.Solids()) == 1, "M-C10 is not one valid solid (%d)" % len(body.Solids())
    return body


def build_c11():
    """Top grid M-C11: outer ring (dia 64.0, the cloth discs' template), inner ring, hub, three bars, three tabs into the cup's
    notches. Drawn 0.03 (contact_gap) above the notches' floor, on which it is bonded with three dabs."""
    z0, z1 = C4["c11_z"]
    z0, z1 = z0 + G, z1 + G
    parts = [rect_profile(*C4["c11_ring_r"], z0, z1).revolve(), rect_profile(*C4["c11_ring2_r"], z0, z1).revolve(), cylinder(C4["c11_hub_d"] / 2, z0, z1)]
    bw = C4["c11_bar_w"]
    parts += [rot(box(0.0, C4["c11_ring_r"][0] + 0.3, -bw / 2, bw / 2, z0, z1), a) for a in C4["c10_spoke_ang"]]
    tw, tr, tang = C4["c11_tab"]
    parts += [rot(box(C4["c11_ring_r"][1] - 0.3, tr, -tw / 2, tw / 2, z0, z1), a) for a in tang]
    body = fuse_all(parts[0], parts[1:])
    assert body.isValid() and len(body.Solids()) == 1
    return body


def lip_fold():
    """The lip G11 as it lies in the skirt's bore: flat on the lower rib in the groove (r 68.4 to 69.0), folded down over the rib's
    corner (the hinge, r 69.0, z -23.7) like a wiper toward the dirty side, its outer top corner on the bore (r 70.85, less the
    model's contact gap). A rigid flap of the sheet's thickness (the definition's model, section 4.1). Returns the (r, z) outline,
    the fold angle (deg, from the flat) and the developed outer radius."""
    from math import acos, atan2, degrees as deg
    ri, ro = C4["g11_r_fitted"]
    t = C4["g11_t"]
    zl, zt = C4["g11_z"]
    hr = C4["c10_rib_lo"][0]
    L = ro - hr                                            # 2.6: the part of the lip outside the hinge
    rb = P["skirt"][1] / 2 - G                             # the bore, less the contact gap
    th = 0.5
    for _ in range(60):                                    # hr + L cos th + t sin th = rb
        f = hr + L * cos(th) + t * sin(th) - rb
        th -= f / (-L * sin(th) + t * cos(th))
    d = (cos(th), -sin(th))
    n = (sin(th), cos(th))
    A = (hr, zl)
    B = (hr + L * d[0], zl + L * d[1])
    Cc = (B[0] + t * n[0], B[1] + t * n[1])
    Dd = (A[0] + t * n[0], A[1] + t * n[1])
    pts = [(ri, zl), A, B, Cc, Dd, (hr, zt), (ri, zt)]
    return pts, deg(th), hr + L, B


def build_g11():
    pts, th, ro_dev, tip = lip_fold()
    return poly_profile(pts, "lip G11 folded").revolve(), th, ro_dev, tip


def pleat_y():
    """Fold positions across the pack (the folds run along x, parallel to the 0 degree spoke): dirty folds (z -31.0) and clean
    folds (z -21.0) [R4_cartridge 6.1]."""
    n, pitch, _ = C4["pleat"]
    r = C4["pack_r"]
    bottoms = [-r + pitch / 2 + pitch * k for k in range(n)]
    tops = [-r + pitch * k for k in range(n + 1)]
    return bottoms, tops


pleat_x = pleat_y                                          # the r3 name (lid_tools and old scripts)


def build_pack(frame):
    """Pleat pack BP-05 as made: 45 folds of 0.45 media at 3.0 pitch, 10 deep, folds along x; disc dia 134 with three notches
    9 x 3 at the webs; potted at the edge (r 64.5 to the ring's bore, full depth, round the webs and beads); four pitch beads of
    sealant (dirty face x = +-30, 2.5 x 1.0; clean face x = +-13, 2.0 x 1.0). Returns (media + potting + beads as one solid,
    the potting and beads alone for the pictures). The media's cut ends that meet the ring's two beads are cut back by them
    (in the real pack they bend aside, R4_cartridge 2.1)."""
    n, pitch, tm = C4["pleat"]
    z0, z1 = C4["pack_z"]
    bottoms, tops = pleat_y()
    ys = sorted([(y, z0) for y in bottoms] + [(y, z1) for y in tops])
    h = tm / 2

    def offset_line(p, q, s):
        dy, dz = q[0] - p[0], q[1] - p[1]
        L = sqrt(dy * dy + dz * dz)
        return (p[0] - dz / L * s, p[1] + dy / L * s), (q[0] - dz / L * s, q[1] + dy / L * s)

    def inter(l1, l2):
        (x1, y1), (x2, y2) = l1
        (x3, y3), (x4, y4) = l2
        d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        a, b = x1 * y2 - y1 * x2, x3 * y4 - y3 * x4
        return ((a * (x3 - x4) - (x1 - x2) * b) / d, (a * (y3 - y4) - (y1 - y2) * b) / d)

    def side(s):
        lines = [offset_line(ys[i], ys[i + 1], s) for i in range(len(ys) - 1)]
        return [lines[0][0]] + [inter(lines[i], lines[i + 1]) for i in range(len(lines) - 1)] + [lines[-1][1]]
    up, dn = side(h), side(-h)
    poly = [(0.0, y, z) for y, z in up + dn[::-1]]
    sheet = cq.Solid.extrudeLinear(cq.Face.makeFromWires(cq.Wire.makePolygon([V(*p) for p in poly], close=True)), V(160.0, 0, 0)).translate(V(-80.0, 0, 0))
    pr = C4["pack_r"]
    # the offset outline's sharp folds would stand 1.5 past the fold line (a mitre at the 17 deg fold); real folds are round:
    # clip the media at its faces (dirty fold tips z -31.225, clean fold tips on the spokes' undersides, less the contact gap)
    media = sheet.intersect(cylinder(pr, z0 - h, z1 - G))
    nw, nd = C4["pack_web_notch"]
    # the notch's bottom is an arc r 64.0 (cut along M-X01's arc): 0.5 off the web's arc face everywhere (r4 corrections, audit CG-2/3)
    notch = [rot(box(pr - nd - 1.0, pr + 1.0, -nw / 2, nw / 2, z0 - 2.0, z1 + 1.0).cut(cylinder(pr - nd, z0 - 3.0, z1 + 2.0)), a) for a in C4["c10_spoke_ang"]]
    media = cut_all(media, notch)
    rp = pr - C4["pack_pot_w"]                             # 64.45
    r_bore = C4["c10_ring_r"][0]
    pot = rect_profile(rp, r_bore - G, z0 + G, z1 - G).revolve()
    # r4 corrections (cart_check F3): each notch is filled with potting to its bottom and past it, round the web: from r 63.5, 11 wide.
    # Each piece is cut by the frame BEFORE the fuse (fusing first and cutting after gave OCC a wrong result: 675 mm3 of frame kept)
    # The pads are annular sectors (11 wide at r 63.5): box-shaped pads round the webs at 120 and 240 deg came back from OCC's cut with
    # the web's volume left inside once the parts were turned into the lid (216 mm3 of overlap with the frame)
    npr, npw = C4["pack_notch_pot"]
    hp = degrees(npw / 2 / npr)
    pads = [Profile("notch pad").pt(npr, z0 + G).pt(r_bore - G, z0 + G).pt(r_bore - G, z1 - G).pt(npr, z1 - G).revolve(2 * hp, a - hp) for a in C4["c10_spoke_ang"]]
    pot = fuse_all(pot.cut(frame), [p.cut(frame) for p in pads])
    xd, wd, hd = C4["pack_beads_dirty"]
    xc, wc, hc = C4["pack_beads_clean"]
    beads = []
    for x, w, zb0, zb1 in ((xd, wd, z0 - hd, z0 + 0.3), (-xd, wd, z0 - hd, z0 + 0.3), (xc, wc, z1 - 0.3, z1 + hc - G), (-xc, wc, z1 - 0.3, z1 + hc - G)):
        L = sqrt(rp ** 2 - (abs(x) + w / 2) ** 2)
        beads.append(box(x - w / 2, x + w / 2, -L, L, zb0, zb1))
    seal = fuse_all(pot, beads)
    # the media inside the potting is the potting's (soaked): cut it there first, so that media and potting only touch when fused
    # (fusing the overlapping bodies after the r4 corrections gave OCC a pack that overlapped the frame by 221 mm3)
    env = fuse_all(rect_profile(rp, pr + 1.0, z0 - 2.0, z1 + 2.0).revolve(),
                   [Profile("pad env").pt(npr, z0 - 2.0).pt(pr + 1.0, z0 - 2.0).pt(pr + 1.0, z1 + 2.0).pt(npr, z1 + 2.0).revolve(2 * hp, a - hp)
                    for a in C4["c10_spoke_ang"]])
    notched = media.cut(frame)                             # the media as cut round M-X01 (row K29 measures its notches against the webs)
    media = notched.cut(env)
    pack = fuse_all(media, [seal])
    build_pack.notched = notched
    return pack, seal, media


def build_carbon():
    """BP-06: the honeycomb disc dia 64.0 x 15.5 between two 40-mesh stainless cloth discs dia 64.0 x 0.5, in the cup between the
    floor grid (z -12.75) and the top grid (z 3.75) [R4_cartridge 6.2]. Drawn with the model's contact gaps."""
    r = C4["carbon_r"]
    c0, c1 = C4["carbon_z"]
    t = C4["carbon_disc_t"]
    honey = cylinder(r, c0 + G, c1 - G)
    cloth = compound([cylinder(r, c0 - t + G, c0), cylinder(r, c1, c1 + t - G)])
    return honey, cloth


def build(Pp=None, shift=0.0):
    rd = P["nut_rot"]

    def place(s):
        s = rot(s, rd)
        return s.translate(V(0, 0, -shift)) if shift else s
    cap, cap_pr = build_cap()
    parts = [Part("M-C01", "cap", "Cartridge cap with chimney: 3 machined ears, 3 plug stops inside the chimney top, 1.0 x 30 deg lead-in on the "
                  "chimney's top outer edge (r4), land dia 137.60 with relief, pad ledge, skirt dia 146.0 with the cord groove, 3 keys, 3 engraved lock lines and LOCK", "lid",
                  "CNC_AL", "aluminium 6061-T6, black anodise Type II 8-15 um, NO bead blasting", shape=place(cap), density=P["rho"]["AL"],
                  profiles=[cap_pr], asm_step="L17", asm_dir=(0, 0, 1), asm_turn=P["cart_turn"], asm_with="cartridge", level="real", owner="lid",
                  rules=dict(wall=0.8, hole=0.0),
                  notes="Chimney dia 70.50 0/-0.05; land dia 137.60 0/-0.05; skirt dia 146.0 0/-0.1; cord groove bottom dia 143.3 +-0.05; "
                        "ledge to the ears' underside +-0.05. Three plug stops 5.5 wide r 29.6-33.75 z 5.75-8.25 at 270/30/150 (they back up the "
                        "cartridge's top grid; no pockets, brief 10.12). r4 (brief 10.32 item 7): chimney top outer edge chamfer 1.0 x 30 deg to the axis "
                        "(0.58 radial, top land r 33.75 to 34.67), the drum's pilot sleeve finds it; chimney bore dia 67.50 +0.10/0 (cart_check F5). r4 corrections "
                        "(audit CG-1, brief 10.39 item 1): body outer face under the flat dia 143.0 (was 142.4): neck 0.82; roof 0.60 kept (confirm).")]
    variants = {}
    rings = {}
    frames = {"M-C01:cap": cap}                            # own frames (definition angles, no modelling gaps) for STEP and drawings
    body, pr, z_crest = build_ring("acetal", None)
    rings["acetal"] = (body, z_crest)
    frames["M-C02:nozzle-ring"] = body
    parts.append(Part("M-C02", "nozzle-ring", "Nozzle ring 2.0 mm, acetal POM-C, bore dia 137.68 (sized for 15 C): the only ring; 12 ribs 1.5 wide on the glass",
                      "lid", "CNC_PLASTIC", "acetal copolymer POM-C (JLCCNC), black", shape=place(body.translate(V(0, 0, -G))), density=P["rho"]["POM"],
                      profiles=[], asm_step="L13", asm_dir=(0, 0, 1), asm_with="ring", level="real", owner="lid", order=1,
                      rules=dict(wall=1.5, hole=0.0),
                      notes="Rib height above the lip crest %.2f +-0.05 on all 12 ribs (inspection report); bore %.2f +0.05/0; bead inside %.2f, 0.3 tall; "
                            "travel when locked 1.2 up, 1.0 down." % (P["nozzle_gap"], P["ring_bore"]["acetal"], P["ring_bead_d"]["acetal"])))
    # pads S4: six 8 mm pieces of the 2 x 3 tube bonded on the ledge, squeezed 1.0 when locked
    n, L, r, a0, sq = P["s4_pads"]
    z_l = P["cap_ledge"][0] + G
    z_t = P["ring_profile"][-1][1] - G - G
    pads = soft.pads(n, L, P["pad_free"], r, z_l, a0, P["pad_free"] - (z_t - z_l))
    parts.append(Part("S4", "ring-pads", "Six nozzle-ring pads S4: 8 mm pieces of the 2 x 3 tube (BP-44) bonded with RTV108 on the cap's ledge, "
                      "squeezed 1.0 when locked", "lid", "CUT", "silicone tube 2 x 3", shape=place(pads), density=P["rho"]["SIL"],
                      fixed_mass=n * 3.14159 / 4 * 5.0 * L * P["rho"]["SIL"] / 1000.0, asm_step="L12", asm_with="cartridge", level="real",
                      owner="lid", bought=True))
    # ---- r4: the replacement cartridge (R4_cartridge.md Rev B): frame M-C10, top grid M-C11, lip G11, pack BP-05, carbon BP-06
    c10 = build_c10()
    c11 = build_c11()
    g11, fold_deg, ro_dev, tip = build_g11()
    pack, seal, media = build_pack(c10)
    honey, cloth = build_carbon()
    frames["M-C10:cartridge-frame"] = c10
    frames["M-C11:cartridge-top-grid"] = c11.translate(V(0, 0, -G))
    stp = "L14"
    parts.append(Part("M-C10", "cartridge-frame", "Replacement filter cartridge frame: ring r 67.2-68.4 (its top the up stop), flange dia 145.0 on the "
                      "basket's ledge, two lip ribs with the groove for G11, two potting beads, three webs and spokes (2.0 x 5.5 at the cup, 8.0 at "
                      "the ring), cup dia 66.5 with floor grid and 0.6 chamfer, two finger tabs 2.4 x 20 (arcs, R0.5 root, R0.3 edges) with hook lips", "lid", "MJF",
                      "PA12 (JLC3DP MJF), natural grey, undyed", shape=place(c10), density=P["rho"]["PA12"], asm_step=stp, asm_dir=(0, 0, 1),
                      asm_with="frame", level="real", owner="lid", order=4, rules=dict(wall=1.0, hole=0.0),
                      notes="R4_cartridge.md rev B section 2.1. Order 4 (three cartridges and one to practise on). MJF +-0.3; no closed cavity. "
                            "Natural grey (undyed); black accepted if the order form offers only black (brief 10.29 item 10)."))
    parts.append(Part("M-C11", "cartridge-top-grid", "Cartridge top grid: dia 64.0 x 1.2, rings, hub, three bars, three tabs into the cup's notches; bonded "
                      "with three dabs of DOWSIL 748 when the cartridge is made; the template for the two cloth discs", "lid", "MJF",
                      "PA12 (JLC3DP MJF), natural grey, undyed", shape=place(c11), density=P["rho"]["PA12"], asm_step=stp, asm_dir=(0, 0, 1),
                      asm_with="frame", level="real", owner="lid", order=4, rules=dict(wall=1.2, hole=0.0)))
    parts.append(Part("G11", "cartridge-lip", "Cartridge lip seal G11: ring cut from the 0.8 silicone sheet (line 10) round template M-X08, inside dia "
                      "134.0, outside dia 140.5, stretched 2.1 %% into the frame's groove; drawn folded in the skirt's bore (%.0f deg)" % fold_deg,
                      "lid", "CUT", "silicone rubber sheet 0.8, translucent", shape=place(g11), density=P["rho"]["SIL"], asm_step=stp,
                      asm_with="frame", level="real", owner="lid", bought=True,
                      unconfirmed=["G11 sheet hardness (50A to 60A wanted; purchase line 10 does not say) and its drag 7 to 50 N (est.)"]))
    parts.append(Part("BP-05", "pleat-pack", "Pleat pack, potted: 45 pleats at 3.0 of glass-free polypropylene media (first build: Filtrete MPR 1900; "
                      "product: Fibertex Pleatex E-Flow), 10 deep, disc dia 134 with three notches 9 x 3, potted at the edge with DOWSIL 748 "
                      "(r 64.5 to the ring; each notch filled from r 63.5, 11 wide), four pitch beads (dirty face x +-30, clean face x +-13)", "lid", "BOUGHT",
                      "polypropylene filter media 0.45 (no glass fibre) with DOWSIL 748 potting", shape=place(pack), fixed_mass=19.0,
                      asm_step=stp, asm_with="frame", level="real", owner="lid", bought=True,
                      unconfirmed=["BP-05 media thickness 0.45 and its stiffness at 110 C (R12; est.)", "BP-05 mass 19 g with 12 ml of sealant (est.)"]))
    parts.append(Part("BP-06", "carbon-honeycomb", "Carbon: mineral-bonded honeycomb disc dia 64.0 x 15.5, cut by the maker (sample request); "
                      "until it comes, one pad disc dia 65.5 x 3.2 (not drawn)", "lid", "BOUGHT", "activated-carbon honeycomb",
                      shape=place(honey), fixed_mass=14.0, asm_step=stp, asm_with="frame", level="real", owner="lid", bought=True,
                      unconfirmed=["BP-06 honeycomb sample: maker, binder, size 64.0 x 15.5 cut by the maker, 10.8 to 18 g"]))
    parts.append(Part("BP-06", "carbon-cloth-discs", "Two closing cloth discs dia 64.0 cut round M-C11 from 40-mesh stainless cloth (line 17), one under and "
                      "one over the carbon", "lid", "CUT", "304 woven wire cloth 40 mesh", shape=place(cloth), density=P["rho"]["SS"] * 0.30,
                      asm_step=stp, asm_with="frame", level="real", owner="lid", bought=True))
    # basket cord in the skirt's groove (the basket's bore is line to line with it)
    gw_, gdia, gz = P["cord_groove"]
    cr = gdia / 2 + P["s5_cord"][0] / 2
    cord = cq.Workplane("XZ").moveTo(cr, gz).circle(P["s5_cord"][0] / 2 - G).revolve(360.0, (0, 0, 0), (0, 1, 0)).val()
    parts.append(Part("S5", "basket-cord", "Basket cord S5: 2.0 silicone cord, red 232 C (BP-46), 456 mm joined in the groove with RTV108", "lid",
                      "CUT", "silicone cord 70 Shore A", shape=place(cord), density=P["rho"]["SIL"], asm_step="L16", asm_with="cartridge",
                      level="real", owner="lid", bought=True))
    return parts, dict(variants=variants, part_frame=frames, ring_crest={k: v[1] for k, v in rings.items()}, shift=shift,
                       cart=dict(c10=c10, c11=c11, g11=g11, seal=seal, media=media, media_notched=build_pack.notched, fold_deg=fold_deg, lip_r_dev=ro_dev, lip_tip=tip,
                                 rot=rd))


if __name__ == "__main__":
    parts, D = build()
    for p in parts + list(D["variants"].values()):
        bb = p.shape.BoundingBox()
        print("%-7s %-20s valid %s solids %d %7.1f g  z %.2f..%.2f r %.2f" % (p.pn, p.name, p.shape.isValid(), len(p.shape.Solids()), p.mass(), bb.zmin, bb.zmax, bb.xmax))
    c = D["cart"]
    print("lip fold %.1f deg, developed outer r %.2f, tip %s" % (c["fold_deg"], c["lip_r_dev"], c["lip_tip"]))
