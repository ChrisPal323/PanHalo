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
from lib import Part, Profile, box, common_volume, compound, cut_all, cylinder, fuse_all, polar_xy, rect_profile, rot, sector  # noqa: E402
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


def build_hub():
    thread_major = P["thread"]["ext_major"][0] / 2         # 43.785: the turned blank (order geometry)
    thread_pitch = P["thread"]["ext_pitch"][0] / 2         # 43.245: interference envelope
    parts_geo = {}
    for key, tr in (("order", thread_major), ("env", thread_pitch)):
        well_pr, sl_pr = hub_profiles(tr)
        well, sleeve = well_pr.revolve(), sl_pr.revolve()
        n, t, a0, (rr0, rr1), (_, rz1) = P["hub_rib"]
        rz0, z3 = P["hub_rib_z0"], P["sleeve_R3_z"]
        # each rib: up to z 1.5 it ends in the sleeve's bore wall; above, it runs on into the flange behind the R3 mouth, so that it
        # meets the mouth's surface with no crack (audit G-15). r 42.85 stays inside the neck (relief groove r 42.9)
        ribs = [rot(box(rr0 - 0.2, rr1 + 0.2, -t / 2, t / 2, rz0, z3 + 0.05).fuse(box(rr0 - 0.2, rr1 + 0.85, -t / 2, t / 2, z3, rz1)), a0 + 360.0 * i / n)
                for i in range(n)]
        lugs = [sector(P["lug_r"][0], P["lug_r"][1], P["lug_z"][0], P["lug_z"][1], a, P["lug_w_deg"]) for a in P["lug_angles"]]
        hub = fuse_all(sleeve, [well] + ribs)
        hub = _window_corners(hub, n, t, a0, rr0, rr1, z3)
        hub = fuse_all(hub, lugs)
        nw, nd = P["notch"]
        notches = [rot(box(P["sleeve_r_in"] - 0.5, tr + 0.5, -nw / 2, nw / 2, P["sleeve_z_bot"] - 0.5, P["sleeve_z_bot"] + nd), 360.0 * i / P["notch_n"])
                   for i in range(P["notch_n"])]
        hub = cut_all(hub, notches)
        parts_geo[key] = (hub, [well_pr, sl_pr])
    hub, profs = parts_geo["order"]
    env = parts_geo["env"][0]
    return Part("M-H01", "hub", "Hub: flange with 3 drum lugs, sleeve through the glass hole with the M87.6 x 1.5 thread, well dia 70.90, "
                "6 ribs over the fresh-air annulus, 12 lock notches, spring groove", "lid", "CNC_AL",
                "aluminium 6061-T6, black anodise Type II 8-15 um, NO bead blasting", shape=hub, envelope=env, density=P["rho"]["AL"],
                profiles=profs, asm_step="L8", asm_dir=(0, 0, -1), asm_with="hub", level="real", owner="lid",
                rules=dict(wall=min(0.88, 0.9), hole=0.0),
                notes="Annulus windows between the ribs: corner radius R%.1f (cutter dia %.0f or less, 10.7 deep), also where the ribs meet the R3 mouth; "
                      "rib underside z %.1f, level with the lock notches' roof. Spring groove under the flange: turned from below with a face-grooving tool. " % (
                          P["hub_window_R"], 2 * P["hub_window_R"], P["hub_rib_z0"]) +
                      "Thread M87.6 x 1.5 external: major 87.57 0/-0.24, pitch 86.49 0/-0.16, root 85.76 max (6g less 0.10 for anodising); "
                      "fitted pair with M-H02. Well bore 70.90 +0.07/0. Hub top z 3.7 +-0.1. 'The space under the three lugs is a turned groove.' "
                      "Partial R3 at the annulus mouth (tangent to the bore at z 1.5, meets the top at r %.2f): CAD reading of lid 4.3." % (
                          P["sleeve_r_in"] + P["hub_step_R"] - sqrt(P["hub_step_R"] ** 2 - (P["hub_top_z"] - P["sleeve_R3_z"]) ** 2)))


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
    r0, r1 = P["g1"][2]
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
             Part("G1", "hub-gasket", "Hub gasket G1: 1.6 silicone (BP-08) r 50 to 54, template C, squeezed to 1.5 under the hub flange", "lid",
                  "CUT", "silicone rubber 232 C, FDA", shape=build_g1(), density=P["rho"]["SIL"], asm_step="L8", asm_with="hub",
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
