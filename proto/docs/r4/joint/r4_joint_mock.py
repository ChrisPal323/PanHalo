"""R4 joint, REVISION B: geometry check on CadQuery mock-ups of the new hub and drum features against the r3 parts.

    cd proto/docs/r4/joint && python3 r4_joint_mock.py            # all checks, writes r4_joint_mock.out and .json
    python3 r4_joint_mock.py --pictures                           # also the pictures of the inlet gap (png)

What it does (brief 10.17, task item 9):
  1. builds the r4 hub (r3 hub profile with the base ring and lip; three blocks: tongue, stem, lug, ramp, detent pocket) and
     the r4 lower drum (r3 drum profile with the ring beam; feet, stop webs, thick wall, rails, plunger bosses, column stubs
     with their pockets) from r4_joint_params.R4 and the r3 modules of proto/cad/p1 (params, lib, lid_hub_nut, puck_drum);
  2. turns the drum from the entry position (30 deg) to locked (0 deg) in 2 deg steps at the locked height and 0.4 lower
     (riding on the lug tops) and lowers it at 30 deg: common volume with the hub, the glass and the gasket must be 0;
  3. scans every angle (1 deg) for a position where the drum can come down: only the entry position may exist;
  4. measures the clearances of the fit table on the solids;
  5. flow areas: the model's own check function (checks.flow_areas) for the sections it holds, and every section between
     the drum's underside and the hub / glass (the V4 method: from each point of the drum's wall to the nearest point of
     the opposite wall), net of everything that is not round, for the r3 parts and for the r4 mock-up.
"""
import json
import math
import os
import sys
import time
from math import atan2, cos, degrees, pi, radians, sin, sqrt, tan

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.normpath(os.path.join(HERE, "..", "..", "..", "cad", "p1"))
sys.path.insert(0, P1)
sys.path.insert(0, HERE)

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

import lid_hub_nut as LH  # noqa: E402
import puck_drum as PD  # noqa: E402
from lib import (Profile, box, common_volume, compound, cut_all, cylinder, fuse_all, min_distance, polar_xy, rect_profile, ring, rot,  # noqa: E402
                 sector)
from params import GL_CZ, P, glass_top  # noqa: E402
from r4_joint_params import R4  # noqa: E402

O, Z = V(0, 0, 0), V(0, 0, 1)
LOG = []


def out(s=""):
    print(s)
    LOG.append(s)


def sec(r0, r1, z0, z1, a0, a1):
    """Sector solid between angles a0 and a1 (deg)."""
    return sector(r0, r1, z0, z1, 0.5 * (a0 + a1), a1 - a0)


# ============================================================================================ r4 hub
def hub_profile_r4(thread_r):
    """The r3 sleeve-and-flange profile (lid_hub_nut.hub_profiles) with the r4 rim: cone to r 54.3, lip down to 0.7 over the
    glass, outer face r 55.5, top at z 0.60 running in to (51.0, 1.23)."""
    fu0, fu1 = P["hub_flange_under"]
    (_, _), (rB, zB), (rC, zC) = P["hub_flange_top"]
    ri, zb = P["sleeve_r_in"], P["sleeve_z_bot"]
    rg, zg0, zg1 = P["relief_groove"][0] / 2, P["relief_groove"][1], P["relief_groove"][2]
    gc, gw, gd = P["hub_spring_groove"]
    R3, z3 = P["hub_step_R"], P["sleeve_R3_z"]
    ztop = P["hub_top_z"]
    r_meet = ri + R3 - sqrt(R3 ** 2 - (ztop - z3) ** 2)
    cx = ri + R3
    a_mid = (cx - sqrt(R3 ** 2 - (0.5 * (ztop - z3)) ** 2), z3 + 0.5 * (ztop - z3))
    br = R4["base_ring"]
    rel = R4["flange_relief"]
    s = Profile("r4 hub sleeve and flange")
    s.pt(ri, zb)
    s.pt(thread_r, zb)
    s.pt(thread_r, zg0)
    s.pt(rg, zg0)
    s.pt(rg, zg1)
    s.pt(gc - gw / 2, zg1)
    s.pt(gc - gw / 2, zg1 + gd)
    s.pt(gc + gw / 2, LH._cone(fu0, fu1, gc + gw / 2) + gd)
    s.pt(gc + gw / 2, LH._cone(fu0, fu1, gc + gw / 2))
    s.pt(br["r"], LH._cone(fu0, fu1, br["r"]))            # the gasket cone to the flange's edge r 54.0, as r3 (no lip)
    s.pt(br["r"], br["face_z"][1])                         # upright face
    s.pt(br["r"] - br["chamfer"], flange_top_r4(br["r"] - br["chamfer"]))   # 0.8 x 45 deg edge chamfer
    s.pt(rel[2][0], rel[2][1])                             # (51.0, 1.23)
    s.pt(rel[1][0], rel[1][1])                             # (44.9, 3.00): the relief between the blocks
    s.pt(rel[0][0], rel[0][1])                             # (44.2, 3.70): end of the hub top plane
    s.pt(r_meet, ztop)
    s.arc(a_mid, (ri, z3))
    return s


def flange_top_r4(r):
    """Top surface of the r4 hub between the blocks (revolved part): the relief polyline of R4['flange_relief']."""
    pts = sorted(R4["flange_relief"])
    if r <= pts[0][0]:
        return P["hub_top_z"]
    for (r0, z0), (r1, z1) in zip(pts[:-1], pts[1:]):
        if r <= r1:
            return z0 + (z1 - z0) * (r - r0) / (r1 - r0)
    return pts[-1][1]


def tongue_span(w):
    """Angles of a block's tongue from its centre: 10 deg clockwise (the post's half width if larger) to +14 deg."""
    t0, t1 = R4["tongue_deg"]
    return min(t0, -w / 2.0), t1


def hub_block(a, w):
    """One lug block at angle a: tongue (hub top plane to the post), post, lug with its root fillet and lower edge chamfer,
    the ball ramp (one flat plane) and the detent
    notch (straight 15 deg flank and 45 deg back face). The blend radii of R4 (block_foot_R, lug_corner_R, lug_top_R) are
    NOT in this mock-up: they only take material off the lug or add it where nothing of the drum comes.
    Returns (solid to fuse, list of cutters)."""
    t0, t1 = R4["tongue_r"]
    s0, s1 = R4["stem_r"]
    l0, l1 = R4["lug_r"]
    z0, z1 = R4["lug_z"]
    ztr = P["hub_top_z"]
    ch = R4["lug_edge_chamfer"]
    rr = R4["lug_root_R"]
    ta, tb = tongue_span(w)
    tongue = sec(t0 - 0.5, 48.5, 1.9, ztr, a + ta, a + tb).fuse(sec(48.5, t1 + 0.05, 0.95, ztr, a + ta, a + tb))
    stem = sec(s0, s1, 0.0, z1, a - w / 2, a + w / 2)
    lugp = Profile("lug").pt(l0 - 0.05, z0).pt(l1 - ch, z0).pt(l1, z0 + ch).pt(l1, z1 - ch).pt(l1 - ch, z1).pt(l0 - 0.05, z1)
    lug = lugp.revolve(w, a - w / 2)
    k = rr * (1 - cos(radians(45)))
    root = Profile("lug root").pt(l0 - 0.05, z0 - rr).pt(l0, z0 - rr).arc((l0 + k, z0 - k), (l0 + rr, z0)).pt(l0 + rr, z0 + 0.05).pt(l0 - 0.05, z0 + 0.05)
    root = root.revolve(w, a - w / 2)
    solid = fuse_all(stem, [tongue, lug, root])
    cuts = []
    # ramp: one flat plane, z = track at y0 (the line +3 deg at the track radius), falling to ramp_low_z at y1 (+14 deg at the
    # track radius); y is measured square to the block's centre line. Cut only inside the tongue's sector.
    d0, d1 = R4["ramp_deg"]
    rtk = R4["track_r"]
    y0, y1 = rtk * sin(radians(d0)), rtk * sin(radians(d1))
    sl = (ztr - R4["ramp_low_z"]) / (y1 - y0)
    y2 = y1 + 4.0
    wedge = cq.Solid.extrudeLinear(cq.Wire.makePolygon([V(38.0, y0, ztr), V(38.0, y2, ztr - sl * (y2 - y0)), V(38.0, y2, ztr + 0.6), V(38.0, y0, ztr + 0.6)], close=True),
                                   [], V(16.0, 0, 0))
    wedge = wedge.intersect(sec(t0, t1 + 0.1, 0.0, ztr + 0.8, d0 - 0.5, tb + 0.6)).rotate(O, Z, a)
    cuts.append(wedge)
    dt = R4["detent"]
    rt = R4["track_r"]
    lh = dt["flank_len"] * cos(radians(dt["flank_deg"]))
    dp = dt["flank_len"] * sin(radians(dt["flank_deg"]))
    y_top = dt["rest"]
    y_bot = y_top - lh
    y_back = y_bot - dp / tan(radians(dt["back_deg"]))
    x0, x1 = dt["r"]
    notch = cq.Solid.extrudeLinear(cq.Wire.makePolygon([V(x0, y_top, ztr), V(x0, y_bot, ztr - dp), V(x0, y_back, ztr), V(x0, y_back, ztr + 0.3), V(x0, y_top, ztr + 0.3)],
                                                       close=True), [], V(x1 - x0, 0, 0)).rotate(O, Z, a)
    cuts.append(notch)
    return solid, cuts


def build_hub_r4():
    thread_major = P["thread"]["ext_major"][0] / 2
    well_pr, _ = LH.hub_profiles(thread_major)
    sl_pr = hub_profile_r4(thread_major)
    well, sleeve = well_pr.revolve(), sl_pr.revolve()
    n, t, a0, (rr0, rr1), (_, rz1) = P["hub_rib"]
    rz0, z3 = P["hub_rib_z0"], P["sleeve_R3_z"]
    ribs = [rot(box(rr0 - 0.2, rr1 + 0.2, -t / 2, t / 2, rz0, R4["rib_top_z"]), a0 + 360.0 * i / n) for i in range(n)]   # rib tops z 0.9 (r3: 3.2)
    hub = fuse_all(sleeve, [well] + ribs)
    try:
        hub = LH._window_corners(hub, n, t, a0, rr0, rr1, z3)
    except AssertionError:
        pass            # the r3 corner-radius helper expects ribs up to z 3.2; with the rib tops at z 0.9 the mock-up leaves the window corners sharp
    base = hub                                             # the revolved part with its ribs (no blocks): for the flow sections
    blocks, cuts = [], []
    for a, w in zip(R4["lug_angles"], R4["lug_w_deg"]):
        b, c = hub_block(a, w)
        blocks.append(b)
        cuts += c
    hub = fuse_all(hub, blocks)
    hub = cut_all(hub, cuts)
    reg = R4["rim_reg"]
    hub = hub.cut(ring(reg["d"] / 2.0, P["well_r"][1] + 0.3, reg["z"][0], P["hub_top_z"] + 0.3))      # the pilot's register on the well rim
    nw, nd = P["notch"]
    notches = [rot(box(P["sleeve_r_in"] - 0.5, thread_major + 0.5, -nw / 2, nw / 2, P["sleeve_z_bot"] - 0.5, P["sleeve_z_bot"] + nd), 360.0 * i / P["notch_n"])
               for i in range(P["notch_n"])]
    hub = cut_all(hub, notches)
    blk = compound(blocks)
    return hub, base, blk, sl_pr


# ============================================================================================ r4 lower drum
def drum_profile_r4():
    """puck_drum.drum_profile() with the ring beam under the deck (r 57.3 to the skirt, underside z 8.7)."""
    bt, bz, bR, bw = P["bm"]
    cx, cz = bt + bR, bz
    a = radians(225.0)
    R = P["drum_r"]
    rf = P["seam_floor_r"]
    K30, LTV = PD.K30, PD.LTV
    zlo = lambda r: P["seam_face_z"][0] - (R - r) * K30      # noqa: E731
    rw = P["skirt_r_in"]
    (b0, b1), bzu = R4["beam"]
    bc = R4["beam_chamfer"]
    pr = Profile("r4 lower drum")
    pr.pt(bt, bz)
    pr.arc((cx + bR * cos(a), cz + bR * sin(a)), (cx, cz - bR))
    pr.pt(P["deck_recess"][1], P["deck_recess"][2])
    pr.pt(P["deck_land"][0], P["deck_land"][2])
    pr.pt(P["deck_land"][1], P["deck_land"][2])
    pr.pt(P["deck_land"][1], P["deck_z0_outer"])
    pr.pt(b0, P["deck_z0_outer"])                           # ring beam
    pr.pt(b0, bzu + bc)
    pr.pt(b0 + bc, bzu)
    pr.pt(rw, bzu)
    rc, zc = P["skirt_chamfer"]
    pr.pt(rw, zc)
    pr.pt(rc, P["drum_z0"])
    pr.pt(R, P["drum_z0"], 0.25)
    pr.pt(R, P["seam_face_z"][0], P["up14"]["seam_lip_R"])
    pr.pt(rf, zlo(rf))
    pr.pt(rf, zlo(rf) - LTV)
    pr.pt(rw, zlo(rw) - LTV)
    pr.pt(rw, P["deck_top"][1][2])
    pr.pt(P["deck_top"][1][0], P["deck_top"][1][2])
    pr.pt(P["deck_top"][0][1], P["deck_top"][0][2])
    pr.pt(cx, cz - bR + bw)
    pr.arc((cx + (bR - bw) * cos(a), cz + (bR - bw) * sin(a)), (bt + bw, bz))
    return pr


def zones():
    """Angles (drum locked) of every joint feature, per lug: opening, lead shelf, foot, stop block, travel zone, closed arc."""
    A, W = R4["lug_angles"], R4["lug_w_deg"]
    T, sl, ww, fm = R4["turn"], R4["open_slack"], R4["web_w_deg"], R4["foot_margin"]
    zs = []
    for i, a in enumerate(A):
        h = W[i] / 2.0
        j = (i + 1) % len(A)
        nxt_open0 = a + ((A[j] - a) % 360.0) - T - W[j] / 2.0 - sl                    # where the next lug's opening starts
        zs.append(dict(a=a, w=W[i], opening=(a - T - h - sl, a - T + h + sl), shelf=(a - T + h + sl, a - h - fm), foot=(a - h - fm, a + h),
                       web=(a + h, a + h + ww), zone=(a - T - h - sl, a + h + ww), closed=(a + h + ww, nxt_open0)))
    return zs


def drum_features():
    """The joint features of the lower drum as plain sectors (r0, r1, z0, z1, a0, a1, name): used for the solids AND for the
    flow sections. Chamfers, fillets and the lead-in are added on the solids only."""
    f = []
    dk = P["deck_z0_outer"]
    f0, f1 = R4["foot_r"]
    fz0, fz1 = R4["foot_z"]
    (b0, b1), bzu = R4["beam"]
    for zn in zones():
        f.append((R4["shelf_r"], f1 + 1.0, fz0, fz1, zn["shelf"][0], zn["shelf"][1], "shelf"))
        f.append((f0, f1 + 1.0, fz0, fz1, zn["foot"][0], zn["foot"][1], "foot"))
        f.append((f0, f1 + 1.0, fz1, dk + 0.05, zn["web"][0], zn["web"][1], "web"))
        f.append((R4["wall_r"], f1 + 0.05, fz1, bzu + 0.05, zn["zone"][0], zn["web"][0], "thick wall"))
        f.append((b0, b1 + 0.05, R4["rail_z"], bzu + 0.05, zn["closed"][0], zn["closed"][1], "rail"))
    return f


def build_drum_r4(with_cols=True):
    pr = drum_profile_r4()
    body = pr.revolve()
    adds, cuts = [], []
    fz0, fz1 = R4["foot_z"]
    f0, f1 = R4["foot_r"]
    fc = R4["foot_chamfer"]
    rr = R4["foot_root_R"]
    wr = R4["wall_r"]
    joint = []
    zs = zones()
    for (r0, r1, z0, z1, a0, a1, name) in drum_features():
        if name == "foot":
            # foot with the inner top chamfer and the R1 root at the thick wall
            k = rr * (1 - cos(radians(45)))
            fp = Profile("foot").pt(r0, z0).pt(r1, z0).pt(r1, z1 + rr).pt(wr, z1 + rr).arc((wr - k, z1 + k), (wr - rr, z1)).pt(r0 + fc, z1).pt(r0, z1 - fc)
            s = fp.revolve(a1 - a0, a0)
        elif name == "thick wall":
            wp = Profile("thick wall").pt(r0, z0).pt(r1, z0 - R4["wall_lead"]).pt(r1, z1).pt(r0, z1)
            s = wp.revolve(a1 - a0, a0)
        else:
            s = sec(r0, r1, z0, z1, a0, a1)
        if name in ("foot", "shelf"):
            # lead-in: the top falls foot_lead[0] over foot_lead[1] degrees from the shelf's leading (clockwise) end
            ld, la = R4["foot_lead"]
            lead0 = [zn["shelf"][0] for zn in zs if zn["shelf"][0] - 1e-6 <= a0 <= zn["foot"][1]][0]
            ym = 58.0
            rl0 = R4["foot_r"][0]
            lead = cq.Solid.extrudeLinear(cq.Wire.makePolygon([V(rl0 - 1, 0, z1 - ld), V(rl0 - 1, radians(la) * ym, z1), V(rl0 - 1, radians(la) * ym, z1 + 2), V(rl0 - 1, -1.0, z1 + 2),
                                                                V(rl0 - 1, -1.0, z1 - ld)], close=True), [], V(r1 - rl0 + 2, 0, 0)).rotate(O, Z, lead0)
            s = s.cut(lead)
        adds.append(s)
        joint.append(s)
    rb, db, zb0, zb1 = R4["boss"]
    dh = R4["boss_hole"][0]
    pd, pz = R4["pad"]
    bosses = []
    for a in R4["lug_angles"]:
        x, y = polar_xy(rb, a)
        bs = cylinder(db / 2, zb0, zb1, x, y)
        adds.append(bs)
        adds.append(cylinder(pd / 2, pz, P["deck_z0_outer"] + 0.05, x, y))      # deck pad round the boss
        bosses.append(bs)
        cuts.append(cylinder(dh / 2, zb0 - 0.5, zb1 + 0.5, x, y))               # through hole
    c = R4["col"]
    if with_cols:
        sd, sz, hd, sz1 = c["stub_d"]
        for ang in c["angles"]:
            x, y = polar_xy(c["r"], ang)
            stub = cylinder(sd / 2, P["deck_top"][1][2] - 0.05, sz, x, y)
            cone = cq.Solid.makeCone(sd / 2, hd / 2, sz1 - sz, V(x, y, sz), Z)
            adds += [stub, cone, cylinder(hd / 2, sz1 - 0.02, c["split_z"], x, y)]
            cuts.append(cylinder(c["pocket"][0] / 2, P["deck_z0_outer"] - 1.5, c["pocket"][1], x, y))
            cuts.append(cylinder(c["hole_d"] / 2, c["pocket"][1] - 0.1, c["split_z"] + 0.5, x, y))
    body = fuse_all(body, adds)
    body = cut_all(body, cuts)
    return body, pr, compound(joint), compound(bosses)


def plungers(dz_ball=0.0):
    """Three plungers as bought (body dia 4 x 9, ball dia 2.5 standing its travel proud), the body's end stop_play over the
    track (the 'rigid' setting of brief 10.28). Full spheres (review F6: makeSphere without angles gives half a sphere)."""
    pl = R4["plunger"]
    rb, db, zb0, zb1 = R4["boss"]
    bodies, balls = [], []
    for a in R4["lug_angles"]:
        x, y = polar_xy(rb, a)
        z0 = P["hub_top_z"] + R4["stop_play"]
        bodies.append(cylinder(2.0, z0, z0 + pl["length"], x, y))
        balls.append(cq.Solid.makeSphere(pl["ball_d"] / 2, V(x, y, z0 - pl["travel"] + pl["ball_d"] / 2 + dz_ball), Z, -90, 90, 360))
    return compound(bodies), compound(balls)


def pilot_sleeve():
    """Pilot sleeve M-F02 r4 rev B (turned 6061): flange with rim, tube, pilot bore over the hub's register. Moves with the drum."""
    q = R4["pilot"]
    (f0, f1), (fz0, fz1) = q["flange_r"], q["flange_z"]
    (m0, m1), mz = q["rim"]
    t0, t1 = q["tube_r"]
    rb = q["bore_d"] / 2.0
    bz0, bz1 = q["bore_z"]
    sr, sz = q["top_step"]
    pr = Profile("pilot sleeve").pt(t0, bz1).pt(rb, bz1).pt(rb, bz0).pt(t1, bz0).pt(t1, fz0).pt(f1, fz0).pt(m1, mz).pt(m0, mz).pt(m0, fz1 - 0.03)
    pr.pt(sr, fz1 - 0.03).pt(sr, sz).pt(t0, sz)
    return pr.revolve()


# ============================================================================================ checks
def moved(shape, phi, dz):
    s = shape.rotate(O, Z, phi) if phi else shape
    return s.translate(V(0, 0, dz)) if dz else s


def sweep_checks(hub, drum, joint, bosses, blk, glass, g1, res):
    out("\n== 2. THE PATH: lowering at 30 deg, then 30 deg to 0 deg in 2 deg steps (common volume, mm3) ==")
    fixed = [("hub", hub), ("glass", glass), ("gasket G1", g1)]
    worst = 0.0
    rows = []
    T = R4["turn"]
    for dz in [12.0, 10.0, 8.0, 6.0, 4.0, 3.0, 2.0, 1.5, 1.0, 0.5, 0.0, -0.4]:
        v = sum(common_volume(moved(drum, T, dz), f) for _, f in fixed)
        rows.append(("lower at %2.0f deg, drum %+5.1f mm" % (T, dz), v))
        worst = max(worst, v)
    for dz in (0.0, -0.4):
        for k in range(int(T / 2) + 1):
            phi = T - 2.0 * k
            v = sum(common_volume(moved(drum, phi, dz), f) for _, f in fixed)
            rows.append(("turn %4.1f deg, drum %+4.1f mm" % (phi, dz), v))
            worst = max(worst, v)
    for name, v in rows:
        if v > 1e-6:
            out("  %-34s %10.4f  <-- OVERLAP" % (name, v))
    out("  %d positions tested, worst common volume %.5f mm3 (limit %.2f)" % (len(rows), worst, P["vol_tol"]))
    res["sweep_positions"] = len(rows)
    res["sweep_worst_mm3"] = worst
    # controls: the lock must hold
    c_lift = common_volume(moved(joint, 0.0, 1.0), blk)
    c_turn = common_volume(moved(joint, -2.0, 0.0), blk)
    c_low = common_volume(moved(drum, 0.0, -0.6), blk)
    out("  control: locked drum lifted 1.0 without turning: %.2f mm3 (> 0: the feet hold)" % c_lift)
    out("  control: locked drum turned 2 deg further clockwise: %.2f mm3 (> 0: the stop blocks hold)" % c_turn)
    out("  control: locked drum pushed down 0.6: %.2f mm3 (> 0: the ring beam is the down stop at 0.4)" % c_low)
    res.update(control_lift=c_lift, control_turn=c_turn, control_down=c_low)
    # pilot sleeve (moves with the drum) against the hub: the whole path at the locked height and 0.75 low (the worst print's drop)
    slv = pilot_sleeve()
    body, balls = plungers()
    w2 = 0.0
    for dz in [12.0, 8.0, 5.0, 3.0, 2.0, 1.5, 1.0, 0.5, 0.0, -0.4, -0.75]:
        w2 = max(w2, common_volume(moved(slv, T, dz), hub))
    for phi in (30.0, 20.0, 10.0, 0.0):
        for dz in (0.0, -0.75):
            w2 = max(w2, common_volume(moved(slv, phi, dz), hub))
    out("  pilot sleeve against the hub, lowering and turning, at the locked height and 0.75 low: worst common volume %.5f mm3" % w2)
    # plunger bodies and free balls: free turn (30 to 16 deg) with the drum 0.75 low; bodies at the locked height from 14 to 0 deg
    w3 = 0.0
    for phi in (30.0, 26.0, 22.0, 18.0, 16.0):
        w3 = max(w3, common_volume(moved(body, phi, -0.75), hub), common_volume(moved(balls, phi, -0.75), hub), common_volume(moved(bosses, phi, -0.75), hub))
    w4 = max(common_volume(moved(body, phi, 0.0), hub) for phi in (14.0, 10.0, 6.0, 3.0, 1.0, 0.0))
    out("  plunger bodies, free balls and bosses on the free turn (30 to 16 deg) with the drum 0.75 low: worst common volume %.5f mm3" % w3)
    out("  plunger bodies from 14 deg to locked at the locked height (0.0875 over the track): worst common volume %.5f mm3" % w4)
    res.update(sleeve_sweep=w2, plunger_free_turn=w3, plunger_body_locked=w4)


def keying_scan(joint, blk, res):
    """Where can the drum come down (0.4 under the locked height) with nothing under a lug? Only at the entry angle."""
    out("\n== 3. KEYING: every drum angle from 0 to 359 deg, drum lowered to the riding height ==")
    ok = []
    j = joint.translate(V(0, 0, -0.4))
    for phi in range(0, 360):
        if common_volume(j.rotate(O, Z, float(phi)), blk) <= 1e-6:
            ok.append(phi)
    rng, st = [], None
    for i, a in enumerate(ok):
        if st is None:
            st = a
        if i + 1 == len(ok) or ok[i + 1] != a + 1:
            rng.append("%d-%d" % (st, a) if a != st else "%d" % a)
            st = None
    out("  angles (deg, counter-clockwise from locked) at which the drum could be down: %s" % ", ".join(rng))
    res["down_angles"] = ok
    # which of these are reachable by lowering (not only by turning from the entry)?
    DZ = (2.0, 0.3, 4.0, -0.4, 5.0, 3.0, 1.0, 6.5, 8.0, 10.0)      # the heights where something is most often in the way first
    drop = []
    for phi in ok:
        if all(common_volume(joint.translate(V(0, 0, dz)).rotate(O, Z, float(phi)), blk) <= 1e-6 for dz in DZ):
            drop.append(phi)
    out("  of these, reachable by lowering the drum straight down: %s" % drop)
    res["drop_angles"] = drop
    # each lug block alone: at which drum angles can it pass the ring of feet, webs and rails at all? (a block that cannot pass
    # an opening can never get above a foot there, level or tilted, because rails and webs close every other way in)
    per = []
    for i, b in enumerate(blk.Solids()):
        ok_i = [phi for phi in range(0, 360)
                if all(common_volume(joint.translate(V(0, 0, dz)).rotate(O, Z, float(phi)), b) <= 1e-6 for dz in DZ)]
        rng, st = [], None
        for k, a in enumerate(ok_i):
            if st is None:
                st = a
            if k + 1 == len(ok_i) or ok_i[k + 1] != a + 1:
                rng.append("%d-%d" % (st, a) if a != st else "%d" % a)
                st = None
        per.append(rng)
        out("  block %d alone (volume %.0f mm3) can pass the ring of shelves, feet, stop blocks and rails at drum angles: %s" % (i + 1, b.Volume(), ", ".join(rng)))
    res["per_block_pass"] = per


def clearance_table(hub, blk, drum, joint, bosses, glass, res):
    out("\n== 4. CLEARANCES measured on the solids (mm), drum locked at its nominal height ==")
    rows = []

    def add(name, v, req):
        rows.append((name, v, req))
        out("  %-78s %7.3f   %s" % (name, v, req))
    zs = zones()[1:] + zones()[:1]                          # sample: a 20 deg lug
    A0 = zs[0]["a"]
    w = zs[0]["w"]
    # single-feature solids at lug 1
    f0, f1 = R4["foot_r"]
    fz0, fz1 = R4["foot_z"]
    l0, l1 = R4["lug_r"]
    z0, z1 = R4["lug_z"]
    lug = sec(l0, l1, z0, z1, A0 - w / 2, A0 + w / 2)
    add("foot top to lug underside, locked (the seat: contact)", z0 - fz1, "0 (contact)")
    add("  the same while riding 0.4 low (turning with the drum pressed down)", z0 - fz1 + 0.4, ">= 0.05 worst")
    add("lug top to the ring beam's underside (down stop)", R4["beam"][1] - z1, "0.40 nominal")
    add("shelf and rail inner radius under the lug top's flat (r %.1f less the 0.6 chamfer): overlap" % l1, l1 - R4["lug_edge_chamfer"] - R4["shelf_r"], ">= 1.2 (0.8 with the drum 0.5 off centre)")
    add("lug outer end to the thick wall (radial)", R4["wall_r"] - l1, "0.50 nominal")
    add("foot inner end to the post face (radial)", f0 - R4["stem_r"][1], "0.60 nominal")
    d = min_distance(joint, blk)
    add("least distance drum joint features to hub blocks, locked (0 = the seat faces and stops touch)", d, "0 by design")
    d2 = min_distance(moved(joint, 2.0, -0.2), blk)
    add("  the same 2 deg before the stop and 0.2 low", d2, "> 0")
    add("boss face to the track (hub top plane)", R4["boss"][2] - P["hub_top_z"], "0.80 nominal")
    add("boss outer edge to the post's inner face (radial)", R4["stem_r"][0] - (R4["boss"][0] + R4["boss"][1] / 2), "0.80 nominal (0.45 hot)")
    add("boss inner edge outside the hub top plane's edge r %.1f (radial)" % R4["hub_flat_r"], R4["boss"][0] - R4["boss"][1] / 2 - R4["hub_flat_r"], "0.20 nominal")
    body, balls = plungers()
    add("plunger body to the hub, locked (the down stop), measured on the solids", min_distance(body, hub), "0.0875 = one eighth of a turn")
    add("free balls to the hub on the free turn, drum at the locked height (30, 22, 16 deg): least", min(min_distance(balls.rotate(O, Z, p), hub) for p in (30.0, 22.0, 16.0)), ">= 0.75 (the drum can drop that far)")
    add("plunger body to the hub on the free turn, drum at the locked height: least", min(min_distance(body.rotate(O, Z, p), hub) for p in (30.0, 22.0, 16.0)), ">= 0.85")
    slv = pilot_sleeve()
    add("pilot sleeve to the hub, locked: least distance (the radial fit)", min_distance(slv, hub), "0.05 nominal (0.05 to 0.10)")
    add("pilot bore's length over the register, locked", P["hub_top_z"] - R4["pilot"]["bore_z"][0], "1.8 (0.9 of full cylinder after both chamfers)")
    add("pilot skirt's end above the rib tops, locked", R4["pilot"]["foot_z"] - R4["rib_top_z"], "1.0 (0.25 with the drum 0.75 low)")
    add("pilot bore's shoulder above the well rim, locked", R4["pilot"]["bore_z"][1] - P["hub_top_z"], "0.9 (0.15 with the drum 0.75 low)")
    add("pilot tube bore to the chimney (r %.2f)" % P["chim_r"][1], R4["pilot"]["tube_r"][0] - P["chim_r"][1], "0.55 as r3")
    add("foot underside above the skirt's edge (hidden from eye level and from 20 deg below)", fz0 - P["drum_z0"], ">= 0.2")
    zg = glass_top(f0)
    add("foot underside to the glass at the foot's inner end (vertical)", fz0 - zg, "> 3")
    add("hub to the glass, least distance (flange edge r 54.0 over the glass; gasket G1 fills it to r 53.7)", min_distance(hub, glass), "about 1.4: no slit")
    add("opening for a lug: width minus lug width (deg), every lug", 2 * R4["open_slack"], "4.0 deg = 4.0 mm at r 57")
    res["clearances"] = [(n, round(v, 4), r) for n, v, r in rows]


# ============================================================================================ flow sections
def _nearest(p, poly):
    best = (1e9, None)
    for i in range(len(poly) - 1):
        (x0, y0), (x1, y1) = poly[i], poly[i + 1]
        dx, dy = x1 - x0, y1 - y0
        L2 = dx * dx + dy * dy
        t = 0.0 if L2 == 0 else max(0.0, min(1.0, ((p[0] - x0) * dx + (p[1] - y0) * dy) / L2))
        q = (x0 + t * dx, y0 + t * dy)
        d = math.hypot(p[0] - q[0], p[1] - q[1])
        if d < best[0]:
            best = (d, q)
    return best


def _dens(poly, step=0.25):
    o = []
    for (x0, y0), (x1, y1) in zip(poly[:-1], poly[1:]):
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) / step))
        o += [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n) for k in range(n)]
    o.append(poly[-1])
    return o


def walls(rev):
    """The two round walls of the fresh-air path in the r-z plane, from the foot's outer edge to r 42.
    Upper wall = the drum (foot land, inner chamfer, skirt, [ring beam], deck underside); lower wall = glass and hub top."""
    R, rw = P["drum_r"], P["skirt_r_in"]
    rc, zc = P["skirt_chamfer"]
    dk = P["deck_z0_outer"]
    up = [(R, P["drum_z0"]), (rc, P["drum_z0"]), (rw, zc)]
    if rev == "r4":
        (b0, b1), bzu = R4["beam"]
        up += [(rw, bzu), (b0 + R4["beam_chamfer"], bzu), (b0, bzu + R4["beam_chamfer"]), (b0, dk)]
    else:
        up += [(rw, dk)]
    up += [(42.0, dk)]
    if rev == "r4":
        br = R4["base_ring"]
        rel = R4["flange_relief"]
        r_edge = br["r"]
        hub = [(r_edge, br["face_z"][0]), (r_edge, br["face_z"][1]), (r_edge - br["chamfer"], flange_top_r4(r_edge - br["chamfer"])), rel[2], rel[1], rel[0], (42.0, 3.7)]
    else:
        r_edge = 54.0
        hub = [(54.0, -0.93), (54.0, 0.27), (51.0, 1.23), (47.0, 3.7), (42.0, 3.7)]
    glass = [(r, glass_top(r)) for r in [64.0 - 0.25 * i for i in range(int((64.0 - r_edge) / 0.25) + 1)]]
    low = glass + [(r_edge, glass_top(r_edge))] + hub
    return _dens(up), _dens(low)


def blockers(rev):
    """Everything in the path that is not round, as sectors (r0, r1, z0, z1, a0, a1) and upright cylinders (x, y, radius, z0, z1)."""
    S, C = [], []
    if rev == "r4":
        for (r0, r1, z0, z1, a0, a1, name) in drum_features():
            S.append((r0, r1, z0, z1, a0, a1))
        for a, w in zip(R4["lug_angles"], R4["lug_w_deg"]):
            ta, tb = tongue_span(w)
            S.append((R4["tongue_r"][0], R4["tongue_r"][1], 0.0, P["hub_top_z"], a + ta, a + tb))
            S.append((R4["stem_r"][0], R4["stem_r"][1], 0.0, R4["lug_z"][1], a - w / 2, a + w / 2))
            S.append((R4["lug_r"][0], R4["lug_r"][1], R4["lug_z"][0], R4["lug_z"][1], a - w / 2, a + w / 2))
            x, y = polar_xy(R4["boss"][0], a)
            C.append((x, y, R4["boss"][1] / 2, R4["boss"][2], P["deck_z0_outer"]))
            C.append((x, y, R4["pad"][0] / 2, R4["pad"][1], P["deck_z0_outer"]))
    else:
        h = P["hooks"]
        for a in h["angles"]:
            S.append((h["foot_r"][0], h["foot_r"][1], h["foot_z"][0], h["foot_z"][1], a - h["deg"] / 2, a + h["deg"] / 2))
            S.append((h["leg_r"][0], h["leg_r"][1], h["foot_z"][0], P["deck_z0_outer"], a - h["deg"] / 2, a + h["deg"] / 2))
            S.append((h["tooth_r"], h["leg_r"][0], h["tooth_z"][0], h["tooth_z"][1], a - 3.0, a + 3.0))
        for a in P["lug_angles"]:
            S.append((P["lug_r"][0], P["lug_r"][1], P["lug_z"][0], P["lug_z"][1], a - P["lug_w_deg"] / 2, a + P["lug_w_deg"] / 2))
        angs, rt, (rr0, rr1), rz0 = P["seat_ribs"]
        for a in angs:                                        # radial ribs 1.5 thick: as sectors of the same width at their mid radius
            hw = degrees(rt / 2 / (0.5 * (rr0 + rr1)))
            S.append((rr0, rr1, rz0, P["deck_z0_outer"], a - hw, a + hw))
        c = P["cols"]
        for a in c["angles"]:                                 # four button heads dia 5.7 x 1.65 under the deck
            x, y = polar_xy(c["r"], a)
            C.append((x, y, 2.85, P["deck_z0_outer"] - 1.85, P["deck_z0_outer"]))
    return S, C


def _blocked_arc(r, z, S, C):
    """Angle (rad) of the circle of radius r at height z that lies inside a blocker: sectors and upright cylinders, merged."""
    iv = []
    for (r0, r1, z0, z1, a0, a1) in S:
        if r0 <= r <= r1 and z0 <= z <= z1:
            iv.append((a0 % 360.0, (a0 % 360.0) + (a1 - a0)))
    for (cx, cy, cr, z0, z1) in C:
        if z0 <= z <= z1:
            Rc = math.hypot(cx, cy)
            if abs(r - Rc) < cr:
                h = degrees(math.acos(max(-1.0, min(1.0, (r * r + Rc * Rc - cr * cr) / (2 * r * Rc)))))
                am = degrees(atan2(cy, cx)) % 360.0
                iv.append((am - h, am + h))
    if not iv:
        return 0.0
    ev = []
    for a, b in iv:                                          # unwrap to [0, 360)
        a, b = a % 360.0, a % 360.0 + (b - a)
        if b > 360.0:
            ev += [(a, 360.0), (0.0, b - 360.0)]
        else:
            ev.append((a, b))
    ev.sort()
    tot, ca, cb = 0.0, ev[0][0], ev[0][1]
    for a, b in ev[1:]:
        if a > cb:
            tot += cb - ca
            ca, cb = a, b
        else:
            cb = max(cb, b)
    tot += cb - ca
    return radians(tot)


def section_scan(rev, ds=0.02):
    """For every point of the drum's wall: the straight section to the nearest point of the opposite wall, revolved (a cone
    frustum), with the blocked part taken out (exact arcs of every sector and cylinder at each of the section's radii).
    Returns rows (r_drum, z_drum, r_low, z_low, gap, gross cm2, net cm2)."""
    up, low = walls(rev)
    S, C = blockers(rev)
    rows = []
    for p in up:
        if p[0] < 42.0:
            continue
        d, q = _nearest(p, low)
        gross = 2 * pi * 0.5 * (p[0] + q[0]) * d
        ns = max(2, int(d / ds))
        blocked = 0.0
        for k in range(ns):
            t = (k + 0.5) / ns
            r, z = p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t
            blocked += (d / ns) * r * _blocked_arc(r, z, S, C)
        rows.append((p[0], p[1], q[0], q[1], d, gross / 100.0, (gross - blocked) / 100.0))
    return rows


def _poly_area(pts):
    s = 0.0
    for i in range(len(pts)):
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % len(pts)]
        s += x0 * y1 - x1 * y0
    return abs(s) / 2.0


def claw_section(rev):
    """The section at the claws, with the fact that a locked claw closes its arc from the hub to the skirt (est.).
    Open arcs: the cone from the skirt's inner corner (60.0, 2.3) to the nearest point of the hub. Arcs where a drum feature at
    foot level reaches inward: the section from that feature's inner lower corner to the nearest point of the hub, if smaller.
    Arcs where a lug (r4: with its post) stands behind the foot: closed. Plus the side panels under the feet through which
    air leaves a closed arc sideways. r3: hook arcs pass air under the hook foot (foot z 2.0 over the flange)."""
    up, low = walls(rev)
    C = (P["skirt_r_in"], P["skirt_chamfer"][1])
    g0, Q0 = _nearest(C, low)
    per_deg = lambda p, q, g: g * 0.5 * (p[0] + q[0]) * pi / 180.0          # noqa: E731  mm2 per degree of arc
    a0 = per_deg(C, Q0, g0)
    rows, total = [], 0.0
    if rev == "r4":
        fz0 = R4["foot_z"][0]
        K = (R4["shelf_r"], fz0)
        gk, Qk = _nearest(K, low)
        ak = min(a0, per_deg(K, Qk, gk))
        post = (R4["stem_r"][1], fz0)
        rim = (R4["base_ring"]["r"], R4["base_ring"]["face_z"][1])
        deg_lug = deg_shelf = 0.0
        panels = 0.0
        for zn in zones():
            deg_lug += zn["foot"][1] - zn["foot"][0]
            deg_shelf += zn["shelf"][1] - zn["shelf"][0]
            panels += _poly_area([C, Q0, Qk, K])                              # open arc -> shelf
            panels += _poly_area([K, Qk, rim, post])                          # shelf -> closed (foot with lug and post)
            panels += _poly_area([C, Q0, rim, post])                          # closed -> open (the stop block is above the foot's top)
        deg_open = 360.0 - deg_lug - deg_shelf
        total = deg_open * a0 + deg_shelf * ak + panels
        rows = [("open arcs", deg_open, g0, deg_open * a0 / 100), ("lead shelves (corner r %.1f)" % K[0], deg_shelf, gk, deg_shelf * ak / 100),
                ("feet under the lugs (closed by lug and post)", deg_lug, 0.0, 0.0), ("side panels under the feet, %d" % (3 * 3), 0.0, 0.0, panels / 100)]
    else:
        h = P["hooks"]
        K = (h["foot_r"][0], h["foot_z"][0])
        gk, Qk = _nearest(K, low)
        ak = min(a0, per_deg(K, Qk, gk))
        deg_hook = len(h["angles"]) * h["deg"]
        leg_in = (h["leg_r"][0], h["foot_z"][0])
        panels = 2 * len(h["angles"]) * _poly_area([C, Q0, Qk, K])
        deg_open = 360.0 - deg_hook
        total = deg_open * a0 + deg_hook * ak + panels
        rows = [("open arcs", deg_open, g0, deg_open * a0 / 100), ("hook arcs (air passes under the hook foot, corner r %.1f)" % K[0], deg_hook, gk, deg_hook * ak / 100),
                ("side panels, %d" % (2 * len(h["angles"])), 0.0, 0.0, panels / 100)]
    return total / 100.0, rows, (g0, Q0)


def occ_section(p, q, solids):
    """The same section cut on the solids: a 0.02 thick cone shell between p and q, minus the solids; open area in cm2."""
    t = 0.02
    n = ((q[1] - p[1]), -(q[0] - p[0]))
    L = math.hypot(*n)
    n = (n[0] / L * t / 2, n[1] / L * t / 2)
    w = cq.Wire.makePolygon([V(p[0] + n[0], 0, p[1] + n[1]), V(q[0] + n[0], 0, q[1] + n[1]), V(q[0] - n[0], 0, q[1] - n[1]), V(p[0] - n[0], 0, p[1] - n[1])], close=True)
    shell = cq.Solid.revolve(w, [], 360.0, O, Z)
    v0 = shell.Volume()
    v1 = shell.cut(solids).Volume()
    return v0 / t / 100.0, v1 / t / 100.0


def flow_checks(hub4, drum4, res):
    out("\n== 5. FLOW AREAS (cm2) ==")
    # 5a the model's own check function on the parameters (they do not change in r4)
    import checks
    rep = checks.Report()
    rows = checks.flow_areas([], {}, rep)
    named = {r["section"]: r for r in rows}
    out("  5a. the model's own function checks.flow_areas() with today's parameters (drum foot, deck, hub top, annulus, seam are unchanged in r4):")
    for k in ("shadow gap", "under-deck channel r 42", "hub annulus", "seam entry", "seam exit"):
        out("      %-28s %6.2f   (definition %.2f)" % (k, named[k]["p1"], named[k]["definition"]))
    ann_entry_r3 = pi * (P["sleeve_r_in"] ** 2 - max(P["sleeve_tube"][0][1], P["seal_r"][1]) ** 2) / 100.0
    ann_entry_r4 = pi * (P["sleeve_r_in"] ** 2 - R4["pilot"]["tube_r"][1] ** 2) / 100.0
    out("      %-28s %6.2f   r3 %.2f (P1_r2_checks.py formula: pi (42^2 - 37.0^2); the pilot sleeve's outside stays r 37.0, also below the hub top down to z 1.9)" % ("annulus entry beside sleeve", ann_entry_r4, ann_entry_r3))
    res["flow_named"] = {k: named[k]["p1"] for k in named}
    res["flow_named"]["annulus entry beside the sleeve"] = round(ann_entry_r4, 3)
    # 5b sections between the drum and the hub / glass, net of every lug, foot, web, rail, boss (V4 method)
    out("  5b. sections from each point of the drum's wall to the nearest point of the glass / hub (V4's passage_min), net of everything not round:")
    best = {}
    for rev in ("r3", "r4"):
        t0 = time.time()
        rows = section_scan(rev)
        best[rev] = rows
        g = min(rows, key=lambda r: r[5])
        n = min(rows, key=lambda r: r[6])
        out("      %s: smallest gross %.2f at drum point (%.2f, %.2f) to (%.2f, %.2f), gap %.2f; smallest net %.2f at (%.2f, %.2f), gap %.2f   [%d sections, %.0f s]"
            % (rev, g[5], g[0], g[1], g[2], g[3], g[4], n[6], n[0], n[1], n[4], len(rows), time.time() - t0))
    res["scan"] = {rev: dict(min_gross=min(r[5] for r in best[rev]), min_net=min(r[6] for r in best[rev])) for rev in best}
    stations = [("foot outer edge r 61.5 (the shadow gap)", lambda r: abs(r[0] - 61.5) < 1e-6 and abs(r[1] - 0.3) < 1e-6),
                ("foot inner edge r 61.0 (under-skirt throat)", lambda r: abs(r[0] - 61.0) < 0.13 and abs(r[1] - 0.3) < 1e-6),
                ("skirt inner face, z 2.3", lambda r: abs(r[0] - 60.0) < 1e-6 and abs(r[1] - 2.3) < 0.13),
                ("deck underside r 57", lambda r: abs(r[0] - 57.0) < 0.13 and abs(r[1] - 10.2) < 1e-6),
                ("deck underside r 54", lambda r: abs(r[0] - 54.0) < 0.13 and abs(r[1] - 10.2) < 1e-6),
                ("deck underside r 51", lambda r: abs(r[0] - 51.0) < 0.13 and abs(r[1] - 10.2) < 1e-6),
                ("deck underside r 49", lambda r: abs(r[0] - 49.0) < 0.13 and abs(r[1] - 10.2) < 1e-6),
                ("deck underside r 47", lambda r: abs(r[0] - 47.0) < 0.13 and abs(r[1] - 10.2) < 1e-6),
                ("deck underside r 45", lambda r: abs(r[0] - 45.0) < 0.13 and abs(r[1] - 10.2) < 1e-6),
                ("deck underside r 42 (named 17.15)", lambda r: abs(r[0] - 42.0) < 0.13 and abs(r[1] - 10.2) < 1e-6)]
    out("      %-46s %9s %9s %9s %9s %8s" % ("station", "r3 gross", "r3 net", "r4 gross", "r4 net", "change"))
    tab = []
    for name, f in stations:
        v = {}
        for rev in ("r3", "r4"):
            m = [r for r in best[rev] if f(r)]
            v[rev] = min(m, key=lambda r: r[6]) if m else None
        if v["r3"] and v["r4"]:
            ch = 100.0 * (v["r4"][6] / v["r3"][6] - 1.0)
            out("      %-46s %9.2f %9.2f %9.2f %9.2f %+7.1f%%" % (name, v["r3"][5], v["r3"][6], v["r4"][5], v["r4"][6], ch))
            tab.append((name, round(v["r3"][5], 3), round(v["r3"][6], 3), round(v["r4"][5], 3), round(v["r4"][6], 3), round(ch, 2)))
    res["stations"] = tab
    # V4's own figure (with its 0.16 frit under the drum): the same section at the foot's inner edge
    for frit in (0.16, 0.0):
        p = (61.0, 0.3)
        low = _dens([(r, glass_top(r) + frit) for r in [64.0 - 0.1 * i for i in range(200)]])
        d, q = _nearest(p, low)
        out("      under-skirt section at the foot's inner edge by the V4 formula, frit %.2f: %.2f cm2 (gap %.2f at r %.1f)" % (frit, 2 * pi * 0.5 * (p[0] + q[0]) * d / 100, d, p[0]))
        res["under_skirt_frit_%.2f" % frit] = 2 * pi * 0.5 * (p[0] + q[0]) * d / 100
    out("  5b2. the section at the claws, counting that a locked claw closes its arc (est.; see claw_section()):")
    res["claw_section"] = {}
    for rev in ("r3", "r4"):
        tot, rows, (g0, Q0) = claw_section(rev)
        out("      %s: %.2f cm2   (skirt corner to the hub: %.2f mm, to (%.2f, %.2f))" % (rev, tot, g0, Q0[0], Q0[1]))
        for nm, deg, gap, a in rows:
            out("          %-62s %6.1f deg  gap %5.2f  %6.2f cm2" % (nm, deg, gap, a))
        res["claw_section"][rev] = dict(total=round(tot, 3), rows=[(n, round(d, 2), round(g, 3), round(a, 3)) for n, d, g, a in rows])
    # 5c the same on the solids at three r4 sections (cone shells cut by the mock-up)
    out("  5c. the same sections cut on the r4 solids (0.02 mm cone shells minus hub and drum):")
    both = compound([hub4, drum4])
    rows4 = best["r4"]
    picks = [min(rows4, key=lambda r: r[6]),
             min([r for r in rows4 if abs(r[0] - 61.0) < 0.13 and abs(r[1] - 0.3) < 1e-6], key=lambda r: r[6]),
             min([r for r in rows4 if abs(r[0] - 54.0) < 0.13 and abs(r[1] - 10.2) < 1e-6], key=lambda r: r[6]),
             min([r for r in rows4 if abs(r[0] - 49.0) < 0.13 and abs(r[1] - 10.2) < 1e-6], key=lambda r: r[6])]
    occ = []
    for r in picks:
        k = 0.02 / max(r[4], 1e-9)                          # pull both ends 0.02 off the walls so that the shell does not graze them
        p = (r[0] + (r[2] - r[0]) * k, r[1] + (r[3] - r[1]) * k)
        q = (r[2] + (r[0] - r[2]) * k, r[3] + (r[1] - r[3]) * k)
        a0, a1 = occ_section(p, q, both)
        out("      drum point (%.2f, %.2f): sampled net %.2f; on the solids %.2f (gross %.2f)" % (r[0], r[1], r[6], a1, a0))
        occ.append((r[0], r[1], round(r[6], 3), round(a1, 3)))
    res["occ_sections"] = occ


# ============================================================================================ pictures
def pictures(hub4, drum4, glass, g1, extra):
    import numpy as np
    import renders_simple as RS
    BLK = (0.13, 0.13, 0.14, 1.0)
    ANO = (0.10, 0.10, 0.11, 1.0)
    SIL = (0.86, 0.84, 0.80, 1.0)
    GLS = (0.75, 0.88, 0.95, 0.22)
    sh = lambda c: RS._shade(c)   # noqa: E731
    G1B = (0.07, 0.07, 0.07, 1.0)                           # gasket G1 cut from black sheet (rev B)
    g1b = extra.get("g1_r4", g1)
    items4 = [(drum4, sh(BLK)), (hub4, sh(ANO)), (g1b, sh(G1B)), (glass, GLS)] + [(s, sh(c)) for s, c in extra["r4"]]
    items3 = [(extra["drum3"], sh(BLK)), (extra["hub3"], sh(ANO)), (g1, SIL), (glass, GLS)] + [(s, sh(c)) for s, c in extra["r3"]]
    az = 300.0
    for rev, items in (("r4", items4), ("r3", items3)):
        for el in (0.0, 20.0, 45.0):
            xl, yl = RS.frame(el, az, (61.5 * cos(radians(az)), 61.5 * sin(radians(az)), -1.0), 34.0, aspect=0.42)
            path = os.path.join(HERE, "inlet_view_%s_%02d.png" % (rev, int(el)))
            RS.draw(items, path, el, az, "%s mock-up: the inlet gap seen from %d deg above level (from the side at %d deg; picture 68 mm wide)" % (rev, int(el), int(az)),
                    size=(11, 5), dpi=110, xlim=xl, ylim=yl, tol=0.03, ang=0.08)
            out("  wrote %s" % os.path.relpath(path, HERE))
    # the drum from below (what the model engineer builds)
    xl, yl = RS.frame(-55.0, 300.0, (0, 0, 5.0), 70.0, aspect=0.8)
    RS.draw([(drum4, (0.55, 0.56, 0.60, 1.0))] + [(s, c) for s, c in extra["r4_drum_only"]], os.path.join(HERE, "drum_r4_from_below.png"), -55.0, 300.0,
            "r4 mock-up: lower drum from below, drawn grey to show its shape (it is black): shelves, feet, stop blocks, ring beam with rails, plunger bosses, column pockets",
            size=(11, 9), dpi=100, xlim=xl, ylim=yl, tol=0.04, ang=0.1, light_from=[0.3, -0.4, -0.85])
    xl, yl = RS.frame(40.0, 300.0, (0, 0, 2.0), 66.0, aspect=0.8)
    RS.draw([(hub4, (0.55, 0.56, 0.60, 1.0)), (g1b, G1B), (glass, GLS)], os.path.join(HERE, "hub_r4_from_above.png"), 40.0, 300.0,
            "r4 rev B mock-up: hub on the glass from above, drawn grey (it is black): relieved flange, three blocks (tongue, ramp, detent notch, post, lug), register on the well rim. Blend radii not drawn",
            size=(11, 9), dpi=100, xlim=xl, ylim=yl, tol=0.04, ang=0.1)
    out("  wrote drum_r4_from_below.png, hub_r4_from_above.png")


def _pictures_only(hub4, drum4, glass, g1, hub3, drum3):
    import puck_top
    top = puck_top.build_top()[0]
    slv = pilot_sleeve()
    nut = LH.build_nut()[0]
    g2 = LH.build_g2()
    body, balls0 = plungers()
    BLK = (0.13, 0.13, 0.14, 1.0)
    ANO = (0.10, 0.10, 0.11, 1.0)
    G2C = (0.30, 0.29, 0.28, 1.0)                           # G2 as in the STEP: silicone seen on the black nut (part_style SIL_ON_BLACK), not pale [hands 13]
    STL = (0.72, 0.72, 0.74, 1.0)
    g1r = R4["g1"]["r"]
    g1b = g1.intersect(cylinder(g1r[1], -5.0, 3.0))          # G1 cut 0.3 inside the flange's edge
    common = [(top, BLK), (nut, ANO), (g2, G2C)]
    extra = dict(r4=common + [(slv, ANO), (body, STL)], g1_r4=g1b,
                 r3=common, hub3=hub3, drum3=drum3, r4_drum_only=[(body, STL), (plungers(0.0)[1], STL), (slv, (0.35, 0.36, 0.40, 1.0))])
    pictures(hub4, drum4, glass, g1, extra)


def main():
    t0 = time.time()
    res = {}
    out("R4 JOINT MOCK-UP CHECK  %s" % time.strftime("%Y-%m-%d %H:%M"))
    out("\n== 1. BUILD ==")
    hub4, base4, blk, hub_pr = build_hub_r4()
    drum4, drum_pr, joint, bosses = build_drum_r4()
    import lid_glass
    glass = lid_glass.build()[0][0].shape
    g1 = LH.build_g1()
    for name, s in (("r4 hub", hub4), ("r4 lower drum", drum4), ("glass (r3)", glass), ("gasket G1 (r3)", g1)):
        bb = s.BoundingBox()
        out("  %-16s valid %s, solids %d, volume %9.1f mm3, r <= %.2f, z %.2f to %.2f" % (name, s.isValid(), len(s.Solids()), s.Volume(), max(bb.xmax, bb.ymax), bb.zmin, bb.zmax))
        assert s.isValid()
    hub3 = LH.build_hub().shape
    drum3 = PD.build_lower_drum()[0]
    res["hub_mass_g"] = (round(hub3.Volume() * 2.70 / 1000, 2), round(hub4.Volume() * 2.70 / 1000, 2))
    res["drum_mass_g"] = (round(drum3.Volume() * 1.01 / 1000, 2), round(drum4.Volume() * 1.01 / 1000, 2))
    out("  hub mass r3 %.1f g -> r4 %.1f g (6061); lower drum r3 %.1f g -> r4 %.1f g (PA12)" % (res["hub_mass_g"] + res["drum_mass_g"]))
    out("  hub outside dia r3 %.1f -> r4 %.1f (bar stock)" % (2 * P["lug_r"][1], 2 * R4["lug_r"][1]))
    for zn in zones():
        out("  lug %5.1f (%2.0f deg): opening %5.1f..%5.1f  shelf %5.1f..%5.1f  foot %5.1f..%5.1f  stop block %5.1f..%5.1f  closed arc (rail) %5.1f..%5.1f" % (
            zn["a"], zn["w"], zn["opening"][0], zn["opening"][1], zn["shelf"][0], zn["shelf"][1], zn["foot"][0], zn["foot"][1], zn["web"][0], zn["web"][1], zn["closed"][0], zn["closed"][1]))
    if "--pictures-only" in sys.argv:
        _pictures_only(hub4, drum4, glass, g1, hub3, drum3)
        return
    sweep_checks(hub4, drum4, joint, bosses, blk, glass, g1, res)
    keying_scan(joint, blk, res)
    clearance_table(hub4, blk, drum4, joint, bosses, glass, res)
    # plunger: ball against the track and on the detent flank ('rigid' setting: body 0.0875 over the track)
    body, balls = plungers()
    out("\n== 4b. PLUNGERS ('rigid' setting) ==")
    ztip = P["hub_top_z"] + R4["stop_play"] - R4["plunger"]["travel"]
    dt = R4["detent"]
    drop = dt["rest"] * tan(radians(dt["flank_deg"])) - R4["plunger"]["ball_d"] / 2 * (1.0 / cos(radians(dt["flank_deg"])) - 1.0)
    out("  ball tip free at z %.3f; track z %.2f: pushed in %.3f on the track, %.3f on the detent flank (the tip is %.3f below the track there); travel %.1f"
        % (ztip, P["hub_top_z"], P["hub_top_z"] - ztip, P["hub_top_z"] - ztip - drop, drop, R4["plunger"]["travel"]))
    res["ball_compression"] = (round(P["hub_top_z"] - ztip, 4), round(P["hub_top_z"] - ztip - drop, 4))
    # the ball as a true sphere at its rest place, lowered until it touches the flank: measured on the solid
    one = balls.Solids()[1]
    lo, hi = 0.0, 0.8
    for _ in range(18):
        mid = 0.5 * (lo + hi)
        if common_volume(one.translate(V(0, 0, mid)), hub4) > 1e-7:
            lo = mid
        else:
            hi = mid
    out("  on the solids: the free ball at its rest place must be lifted %.3f to clear the flank: pushed in %.3f on the flank (formula %.3f)" % (hi, hi, P["hub_top_z"] - ztip - drop))
    res["ball_on_flank_solid"] = round(hi, 4)
    flow_checks(hub4, drum4, res)
    if "--pictures" in sys.argv:
        out("\n== 6. PICTURES ==")
        _pictures_only(hub4, drum4, glass, g1, hub3, drum3)
    res["seconds"] = round(time.time() - t0, 1)
    out("\n  done in %.0f s" % (time.time() - t0))
    open(os.path.join(HERE, "r4_joint_mock.out"), "w").write("\n".join(LOG) + "\n")
    json.dump(res, open(os.path.join(HERE, "r4_joint_mock.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
