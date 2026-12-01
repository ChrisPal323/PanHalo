"""PanHalo P1 - puck: the fan group: the hat M-T02 (one file), motor BP-50 with its leads and M2 base screws, hub cup
M-FW03, clamp ring M-FW05, the one fan wheel M-FW02, their screws, the fan-board screws and the thermal pad.

Source: architecture r2 3.4 (hat, hub cup, wheel), 3.5 (pilasters); brief 10.12 item 4 (one hat at the motor's published
height; bought shim washers trim it if the wheel rubs; one wheel design; no thermostat and no thermostat seat); R6 7.2.

HAT M-T02, 6061-T6, black anodise Type II, NO bead blasting; motor seat, post tops and every thread masked. The seat is cut
for the motor's published height H = 13.5 (seat z = 14.8 + H). Shim washers (M2, 0.1 to 0.5 thick, on the four motor screws
between the hat's ceiling and the motor's base) move the motor and wheel DOWN when a motor shorter than published lets the
wheel's back plate rub above; the room for them is checked in puck_checks (row "shim room"). Motor screw pattern and lead
angle are taken from the maker's published drawing (UNCONFIRMED, worst case drawn).
"""
import os
import sys
from math import atan2, cos, pi, radians, sin, sqrt, tan

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402
O, Z = V(0, 0, 0), V(0, 0, 1)

from bought import motor  # noqa: E402
from fits import M2, M3, THREAD_AL  # noqa: E402
from bought import fasteners as FB  # noqa: E402

FB_SCREW, FB_WASHER = "92095A177", "93475A210"      # fan-board screws: M3 x 5 button head, 18-8, and its washer (brief 10.45 item 2)
from lib import Part, Profile, box, compound, cut_all, cylinder, fuse_all, polar_xy, ring, rot  # noqa: E402
from params import P  # noqa: E402

U = P["up14"]


def seat_z(offset=0.0):
    """Motor seat (ceiling underside) for a motor of height H = motor_H + offset [arch 3.4: 14.8 + H]."""
    return P["z_bell"] + P["motor_H"] + offset


def build_hat(offset=0.0):
    rf, (zf0, zf1) = P["hat_flange"]
    rb, zb1 = P["hat_boss"]
    zs = seat_z(offset)
    ceiling = zb1 - zs
    assert ceiling >= P["hat_ceiling_min"] - 1e-9, "hat ceiling %.2f under 1.5 for offset %+.1f" % (ceiling, offset)
    body = fuse_all(cylinder(rf, zf0, zf1), [cylinder(rb, zf1 - 0.01, zb1)])
    n, pd, pr, pang, ptop, pdepth = P["hat_posts"]
    posts = [cylinder(pd / 2, zf1 - 0.01, ptop, *polar_xy(pr, a)) for a in pang]
    body = fuse_all(body, posts)
    cuts = [cylinder(P["hat_pocket_r"], zf0 - 0.5, zs)]                                  # motor pocket dia 27.6 up to the seat
    kw, kd, ka = P["hat_key_notch"]
    cuts.append(rot(box(rf - kd, rf + 0.5, -kw / 2, kw / 2, zf0 - 0.1, zf1 + 0.1), ka))     # key notch 3.8 x 1.2 at 180 deg
    pcd, hd, cskd, a0 = P["hat_motor_holes"]
    for i in range(4):                                                                   # 4 x M2 countersunk from above, heads flush
        x, y = polar_xy(pcd / 2, a0 + 90.0 * i)
        cuts.append(cylinder(hd / 2, zs - 0.5, zb1 + 0.5, x, y))
        import cadquery as cq
        cuts.append(cq.Solid.makeCone(0.01, cskd / 2 + 0.01, cskd / 2, V(x, y, zb1 - cskd / 2), V(0, 0, 1)))
    cuts.append(cylinder(P["hat_relief_d"] / 2, zs - 0.5, zb1 + 0.5))                    # centre relief dia 7
    sw, (sr0, sr1), sa = P["hat_lead_slot"]
    cuts.append(rot(box(sr0, sr1 + 0.5, -sw / 2, sw / 2, zf1, zb1 + 0.5), sa))           # lead slot 4.6 wide, r 8 to 15, full boss height
    tap = THREAD_AL["M3"].tap_drill
    pdepth = U["hat_post_hole"][0]                                                       # [audit G-7] flat-bottomed 4.2 deep (floor 0.9), thread 3.7
    for a in pang:                                                                       # M3 blind, at tap-drill size
        x, y = polar_xy(pr, a)
        cuts.append(cylinder(tap / 2, ptop - pdepth, ptop + 0.5, x, y))
    hat = cut_all(body, cuts)
    tag = "seat%+.1f" % offset if offset else "nominal"
    return Part("M-T02", "hat", "Hat: flange dia 51.8, boss dia 30 with the motor pocket dia 27.6, seat z %.2f for H %.1f (ceiling %.2f), 3 posts M3 blind "
                "(thread 3.7 in a flat-bottomed hole 4.2 deep: 0.9 left to the flange underside), lead slot" % (zs, P["motor_H"] + offset, ceiling), "puck", "CNC_AL",
                "aluminium 6061-T6, black anodise Type II 8-15 um, NO bead blasting; seat, post tops and threads masked",
                shape=hat, density=P["rho"]["AL"], asm_step="A2", asm_dir=(0, 0, 1), asm_with="fan", level="real", owner="puck",
                variant=tag, rules=dict(wall=min(rb - P["hat_pocket_r"], ceiling), hole=hd),
                notes="One file, seat for the published motor height 13.5; M2 shim washers under the motor trim it. Seat to flange underside class C (+-0.05). Boss top 0.10-0.20 above (post tops - 0.5) [FIT-07]. "
                      "Motor bolt circle and angle, lead angle: maker's drawing (UNCONFIRMED). Motor-screw countersinks 90 deg to dia 4.4 (the definition's 3.6 "
                      "left a 3.8-4.0 head 0.4 proud: INTERFACES Conflicts C-5).",
                unconfirmed=["motor bolt circle 12.0 and its angle", "lead exit at 0 deg", "motor H 13.5"])


# ============================================================================================ hub cup, clamp ring, wheels
# Readings (INTERFACES "Conflicts found"):
#  P-7  clamp: the definition's bosses dia 2.8 round an M2 clearance hole leave a 0.3 wall (machining rule 0.8) and the hub
#       ring's dia 3.0 holes at r 17 leave a 0.2 printed web at its bore (MJF rule 1.0). Built instead: three SOLID pins
#       dia 2.8 x 0.95 on the clamp ring at 60/180/300 deg, three M2 x 4 countersunk screws at 0/120/240 deg; the hub ring
#       has six U-notches open to its bore (3.0 wide for the pins, 2.4 for the screws), so no thin web. Metal-to-metal
#       clamp and the 0.05 squeeze of the nylon are kept [FIT-26]; the pins also key the wheel's angle (balance).
#       The cup's wall (spigot) ends at z 23.2 (arch 23.3), 0.05 under the clamp ring, whose bore is dia 29.2 so that
#       the dia 4.0 countersinks (flush M2 heads) keep a land on both sides.
#  P-8  brief 10.10 item 8: the shroud lip's lower inner corner is trimmed to an arc R 2.70 about the bellmouth's centre
#       (31.0, 16.0), and the blades' lower edge over the eye is raised from z 17.1 to 17.3: least distance wheel to
#       bellmouth 1.30 nominal, 0.30 at the definition's worst stack (1.00). Eye area unchanged (14.17).
CUP_TOP = 23.2
CUP_HEAD_PROUD = (4.0 - 3.6) / 2 + 0.2   # a 4.0 x 1.2 ISO head (0.2 band) in the definition's dia 3.6 countersink stands 0.4 under the nose
CLAMP = dict(r=(P["up14"]["clamp_bore_r"], 19.3), z=(23.25, 24.25), pin=(2.8, 0.95, (60.0, 180.0, 300.0)), screws=(0.0, 120.0, 240.0), csk=4.0, hole=2.2)
LIP_TRIM_R = 4.0 - 1.30
BM_C = (P["bm"][0] + P["bm"][2], P["bm"][1])


def build_cup():
    c = P["cup"]
    zf0, zf1 = c["floor"]
    (fr0, fr1), (fz0, fz1) = c["flange"]
    rb = c["bore"] / 2
    pr = Profile("hub cup").pt(rb, zf0).pt(c["r_out"], zf0, 0.3).pt(c["r_out"], fz0).pt(fr1, fz0, 0.3).pt(fr1, fz1, 0.3)
    pr.pt(c["r_out"], fz1).pt(c["r_out"], CUP_TOP, 0.2).pt(c["r_in"], CUP_TOP).pt(c["r_in"], zf1, 0.5).pt(rb, zf1)
    body = pr.revolve()
    cuts = [cylinder(c["recess"][0] / 2, zf1 - c["recess"][1], zf1 + 0.1)]         # [audit G-4] the recess reaches the bore: no 0.01 tube; H7 length 0.9
    n, hd, pcd = c["vent"]
    cuts += [cylinder(hd / 2, zf0 - 0.1, zf1 + 0.1, *polar_xy(pcd / 2, 30.0 + 60.0 * i)) for i in range(n)]
    for x in (-c["bell_screws"] / 2, c["bell_screws"] / 2):                    # 2 x M2 countersunk from below into the bell face
        cuts.append(cylinder(1.1, zf0 - 0.1, zf1 + 0.1, x, 0.0))
        cuts.append(cq.Solid.makeCone(1.8 + 0.01, 0.01, 1.81, V(x, 0, zf0 - 0.01), V(0, 0, 1)))
    tap = THREAD_AL["M2"].tap_drill
    cuts += [cylinder(tap / 2, fz0 - 0.1, fz1 + 0.1, *polar_xy(c["pcd"] / 2, a)) for a in CLAMP["screws"]]
    return cut_all(body, cuts), pr


def build_clamp():
    r0, r1 = CLAMP["r"]
    z0, z1 = CLAMP["z"]
    pd, ph, pang = CLAMP["pin"]
    pcd = P["cup"]["pcd"]
    body = fuse_all(ring(r0, r1, z0, z1), [cylinder(pd / 2, z0 - ph + P["contact_gap"], z0 + 0.05, *polar_xy(pcd / 2, a)) for a in pang])
    cuts = []
    for a in CLAMP["screws"]:
        x, y = polar_xy(pcd / 2, a)
        cuts.append(cylinder(CLAMP["hole"] / 2, z0 - 0.1, z1 + 0.1, x, y))
        cuts.append(cylinder(CLAMP["csk"] / 2, z1 - 0.2, z1 + 0.1, x, y))                                     # 0.2 band of the head
        cuts.append(cq.Solid.makeCone(CLAMP["csk"] / 2, 0.01, CLAMP["csk"] / 2, V(x, y, z1 - 0.2), V(0, 0, -1)))
    return cut_all(body, cuts)


def _blade_outline(beta2, n_pts=48, r_from=None):
    """Blade outline in plan (camber line 25 -> beta2 deg, thickness t, round nose). r_from: the outline of the blade's lower
    part behind the shroud lip: the SAME two flanks, starting at this radius with its own round nose (audit G-9)."""
    w = P["wheel"]
    r1, r2, t = w["le_r"], w["r"], w["blade_t"]
    b1, b2 = radians(w["beta"][0]), radians(beta2)
    rs = [r1 + (r2 + 1.0 - r1) * i / n_pts for i in range(n_pts + 1)]
    beta = lambda r: b1 + (b2 - b1) * min(max((r - r1) / (r2 - r1), 0.0), 1.0)     # noqa: E731
    f = lambda r: 1.0 / (r * tan(beta(r)))                                         # noqa: E731
    th = [0.0]
    for i in range(n_pts):
        th.append(th[-1] - 0.5 * (f(rs[i]) + f(rs[i + 1])) * (rs[i + 1] - rs[i]))
    cam = [(r * cos(a), r * sin(a)) for r, a in zip(rs, th)]
    left, right = [], []
    for i, (x, y) in enumerate(cam):
        ax, ay = cam[max(i - 1, 0)]
        bx, by = cam[min(i + 1, n_pts)]
        L = sqrt((bx - ax) ** 2 + (by - ay) ** 2)
        tx, ty = (bx - ax) / L, (by - ay) / L
        left.append((x - ty * t / 2, y + tx * t / 2))
        right.append((x + ty * t / 2, y - tx * t / 2))
    k, u = 0, 0.0
    if r_from is not None:                                                         # start part-way along the flanks (on their own polylines)
        k = max(i for i in range(n_pts) if rs[i] <= r_from)
        u = (r_from - rs[k]) / (rs[k + 1] - rs[k])
        k, u = (k + 1, 0.0) if u > 0.85 else ((k, 0.0) if u < 0.15 else (k, u))    # no stub segment at the start
    lerp = lambda a, b: (a[0] + u * (b[0] - a[0]), a[1] + u * (b[1] - a[1]))       # noqa: E731
    L0, R0 = lerp(left[k], left[k + 1]), lerp(right[k], right[k + 1])
    mx, my = 0.5 * (L0[0] + R0[0]), 0.5 * (L0[1] + R0[1])
    rho = 0.5 * sqrt((L0[0] - R0[0]) ** 2 + (L0[1] - R0[1]) ** 2)
    nx, ny = (L0[0] - R0[0]) / (2 * rho), (L0[1] - R0[1]) / (2 * rho)
    tx, ty = ny, -nx
    if tx * (cam[k + 1][0] - cam[k][0]) + ty * (cam[k + 1][1] - cam[k][1]) < 0:
        tx, ty = -tx, -ty
    nose = [(mx + rho * (-nx * cos(pi * q / 6) - tx * sin(pi * q / 6)), my + rho * (-ny * cos(pi * q / 6) - ty * sin(pi * q / 6))) for q in range(1, 6)]
    return [L0] + left[k + 1:] + right[:k:-1] + [R0] + nose


def shroud_profile():
    w = P["wheel"]
    (rl0, rl1), (zl0, zl1) = w["lip_r"], w["lip_z"]
    R = w["r"]
    zt0, zt1 = w["tip_shroud_z"]
    cx, cz = BM_C
    rr = LIP_TRIM_R
    za = cz - sqrt(rr * rr - (cx - rl0) ** 2)                 # trim arc meets the lip's inner face
    rb = cx - sqrt(rr * rr - (cz - zl0) ** 2)                 # ... and its underside
    a0, a1 = atan2(za - cz, rl0 - cx), atan2(zl0 - cz, rb - cx)
    am = 0.5 * (a0 + a1)
    pr = Profile("shroud").pt(rl0, za).arc((cx + rr * cos(am), cz + rr * sin(am)), (rb, zl0))
    pr.pt(rl1, zl0).pt(R, zt0).pt(R, zt1).pt(rl0, zl1)                 # upper outer corner sharp: the blade feet stand on it up to r 40.0 (audit G-9)
    return pr


def build_wheel(n_blades, beta2):
    w = P["wheel"]
    (hr0, hr1), (hz0, hz1) = w["hub_ring"]
    (br0, br1), (bz0, bz1) = w["back_r"], w["back_z"]
    hub = Profile("wheel hub and back plate").pt(w["bore"] / 2, hz0).pt(hr1, hz0).pt(hr1, bz0).pt(br1, bz0).pt(br1, bz1, 0.3)
    hub.pt(br0, bz1).pt(br0, hz1).pt(w["bore"] / 2, hz1)
    sh = shroud_profile()
    (rr0, rr1), (rz0, rz1) = w["bal_rib"]
    body = fuse_all(hub.revolve(), [sh.revolve(), ring(rr0, rr1, rz0, bz0 + 0.05)])
    rl = w["lip_r"][0]
    zs = lambda r: w["lip_z"][1] + (r - rl) * (w["tip_shroud_z"][1] - w["lip_z"][1]) / (w["r"] - rl)    # noqa: E731 shroud top
    zle = P["bm"][1] + 1.30            # P-8: the blades' lower edge over the eye 1.30 above the bellmouth's tip (V4 1.1), like the lip
    # [audit G-9] each blade is two pieces on one camber line: over the eye (above z 17.3) from its leading edge at r 27, and behind
    # the lip (down to the shroud) starting with its own round nose at the lip's inner face r 29.6; both end exactly at the wheel's
    # r 40.0 and the foot is embedded 0.35 in the shroud: no knife edge, fin, sliver or crack.
    emb, Rw = U["blade_embed"], w["r"]
    env_up = Profile("blade envelope over the eye").pt(w["le_r"] - 0.7, zle).pt(Rw, zle).pt(Rw, bz0).pt(w["le_r"] - 0.7, bz0)
    env_lo = Profile("blade envelope behind the lip").pt(rl - 0.1, zs(rl - 0.1) - emb).pt(Rw - 1.0, zs(Rw - 1.0) - emb)
    env_lo.pt(Rw, zs(Rw)).pt(Rw, zle).pt(rl - 0.1, zle)                        # foot 0.35 in the shroud, running out to its top edge at the tip
    up_w = cq.Wire.makePolygon([V(x, y, zle - 0.5) for x, y in _blade_outline(beta2)], close=True)
    lo_w = cq.Wire.makePolygon([V(x, y, 13.0) for x, y in _blade_outline(beta2, r_from=U["blade_start_r"])], close=True)
    blade = cq.Solid.extrudeLinear(up_w, [], V(0, 0, bz0 + 1.0 - zle)).intersect(env_up.revolve())
    blade = fuse_all(blade, [cq.Solid.extrudeLinear(lo_w, [], V(0, 0, zle + 0.5 - 13.0)).intersect(env_lo.revolve())])
    blades = [blade.rotate(O, Z, i * 360.0 / n_blades + 5.0) for i in range(n_blades)]
    body = fuse_all(body, blades)
    cuts = []
    pcd = P["cup"]["pcd"]
    for a in CLAMP["pin"][2]:                                                  # U-notches open to the bore (P-7)
        cuts.append(rim_box(w["bore"] / 2 - 0.5, pcd / 2 + 1.5, -1.5, 1.5, hz0 - 0.1, hz1 + 0.1, a))
    for a in CLAMP["screws"]:
        cuts.append(rim_box(w["bore"] / 2 - 0.5, pcd / 2 + 1.2, -1.2, 1.2, hz0 - 0.1, hz1 + 0.1, a))
    for k in range(24):                                                        # balance ticks on the rib every 15 deg (double at 0)
        for d in ((-0.6, 0.6) if k == 0 else (0.0,)):
            cuts.append(rim_box(rr0 - 0.1, rr0 + 0.3, d - 0.2, d + 0.2, rz0 - 0.1, rz0 + 0.4, 15.0 * k))
    body = cut_all(body, cuts)
    ribs = [rim_box(w["bore"] / 2 - 0.4, w["bore"] / 2 + 0.05, -0.5, 0.5, hz0 + 0.1, hz1 - 0.1, a) for a in (30.0, 150.0, 270.0)]   # 3 crush ribs (class R), 0.1 lead at both ends
    return fuse_all(body, ribs), [hub, sh]


def rim_box(r0, r1, t0, t1, z0, z1, deg):
    return box(r0, r1, t0, t1, z0, z1).rotate(O, Z, deg)


def build(Pp=None):
    parts = [build_hat(0.0)]
    zs = seat_z(0.0)
    m = motor.motor("BP-50", worst=True).translate(V(0, 0, zs))
    parts.append(Part("BP-50", "motor", "FlyFishRC Flash 2004 1800KV, hanging from the hat; bell OD 26.6 and stub 4.2 drawn (worst case)",
                      "puck", "BOUGHT", "bought", shape=m, fixed_mass=16.6, asm_step="A2", asm_dir=(0, 0, 1), asm_with="fan",
                      level="envelope", owner="skeleton", bought=True, unconfirmed=["motor height 13.5 as published; shim washers trim a shorter motor"]))
    ml = motor.leads_up("BP-50", z_from=0.0, z_to=P["fb"]["z"][1] + 1.0 - zs).translate(V(0, 0, zs))
    parts.append(Part("BP-50", "motor-leads", "The motor's three 22 AWG leads up through the hat's lead slot and the fan board's slot",
                      "puck", "BOUGHT", "bought", shape=ml, fixed_mass=0.0, asm_step="A2", asm_with="fan", level="envelope", owner="skeleton", bought=True))
    pcd, _, _, a0 = P["hat_motor_holes"]
    screws = []
    for i in range(4):
        x, y = polar_xy(pcd / 2, a0 + 90.0 * i)
        screws.append(M2.screw_solid("csk", 4.0, x, y, P["hat_boss"][1], up=False))      # M2 x 4 countersunk down into the base
    import cadquery as cq
    parts.append(Part("BP-59", "motor-screws", "4 x M2 x 4 countersunk into the motor base (M2 x 5 when shim washers are used)", "puck", "BOUGHT", "A2",
                      shape=cq.Compound.makeCompound(screws), fixed_mass=4 * M2.mass("csk", 4.0), asm_step="A2", asm_with="fan",
                      level="envelope", owner="skeleton", bought=True))
    cup, cpr = build_cup()
    parts.append(Part("M-FW03", "hub-cup", "Hub cup: floor 1.2 (z 13.6-14.8) with the dia 1.50 H7 bore, 6 vents, 2 x M2 countersunk from below; wall dia 28/30 to "
                      "z 23.2 (spigot, P-7); flange r 15-19 z 20.8-22.3 with 3 x M2 tapped through on dia 34", "puck", "CNC_AL",
                      "aluminium 6061-T6, black anodise Type II 8-15 um, NO bead blasting; bore and threads masked", shape=cup, density=P["rho"]["AL"],
                      profiles=[cpr], asm_step="A3", asm_dir=(0, 0, -1), asm_with="fan", owner="puck", rules=dict(wall=1.0, hole=P["cup"]["bore"]),
                      notes="Bore dia 1.50 H7 after anodising, over the 0.9 web left under the dia 9 x 0.3 recess (z 13.6-14.5; audit G-4); flange face square "
                            "to the bore within 0.02. Countersinks dia 3.6 at +-2.5 come 0.05 into the bore's lower mouth (the motor maker's drawing sets "
                            "the hole spacing). Black anodised so that no bright metal shows through the exhaust seam (audit L-11).",
                      unconfirmed=["bell-face screw spacing 5.0", "bell face raised centre (recess dia 9 x 0.3)", "shaft stub dia 1.50"]))
    cs = []
    for x in (-P["cup"]["bell_screws"] / 2, P["cup"]["bell_screws"] / 2):
        cs.append(M2.screw_solid("csk", 3.0, x, 0.0, P["cup"]["floor"][0] - CUP_HEAD_PROUD, up=True))   # a 4.0 head in the dia 3.6 countersink
    parts.append(Part("BP-59", "cup-screws", "2 x M2 x 3 countersunk into the bell face", "puck", "BOUGHT", "A2",
                      shape=compound(cs), fixed_mass=2 * M2.mass("csk", 3.0), asm_step="A3", asm_with="fan", level="envelope", owner="puck", bought=True, qty=2))
    clamp = build_clamp()
    parts.append(Part("M-FW05", "clamp-ring", "Wheel clamp ring r 14.2-19.3 x 1.0 (z 23.25-24.25 clamped), 3 solid pins dia 2.8 x 0.95, 3 countersinks dia 4.0 for M2 (P-7)",
                      "puck", "CNC_AL", "aluminium 6061-T6, black anodise Type II 8-15 um, NO bead blasting", shape=clamp, density=P["rho"]["AL"],
                      asm_step="A4", asm_dir=(0, 0, -1), asm_with="fan", owner="puck", rules=dict(wall=1.0, hole=CLAMP["hole"]),
                      notes="Audit G-8: bore dia 28.4 gives the countersinks a 0.8 land inside; the 0.3 land outside stays (the wheel's back plate begins at "
                            "r 19.5) and is stated on the drawing as accepted. Black anodised (audit L-11)."))
    ks = [M2.screw_solid("csk", 4.0, *polar_xy(P["cup"]["pcd"] / 2, a), CLAMP["z"][1], up=False) for a in CLAMP["screws"]]
    parts.append(Part("BP-59", "clamp-screws", "3 x M2 x 4 countersunk through the clamp ring into the cup flange, threadlocker", "puck", "BOUGHT", "A2",
                      shape=compound(ks), fixed_mass=3 * M2.mass("csk", 4.0), asm_step="A4", asm_with="fan", owner="puck", bought=True, qty=3))
    wa, wpr = build_wheel(P["wheel"]["blades"], P["wheel"]["beta"][1])
    parts.append(Part("M-FW02", "wheel", "Fan wheel: 11 backward-curved blades (25/40 deg, 1.2 thick), tip r 40, exit 8.5; shroud with the lip trimmed R 2.70 (P-8); "
                      "back plate z 23.1-24.1; hub ring with bore dia 30.6, 3 crush ribs and 6 U-notches; balance rib with ticks", "puck", "MJF",
                      "MJF PA12, black; printed standing on its back plate; two pieces", shape=wa, density=P["rho"]["PA12"], profiles=wpr,
                      asm_step="A4", asm_dir=(0, 0, -1), asm_with="fan", owner="puck", rules=dict(wall=1.0),
                      notes="Balanced in place (R6 8): target 0.2 g mm. Shroud lip to bellmouth 1.30 nominal (P-8)."))
    hd, hr, ha = P["fb"]["holes"]
    fs = []
    for a in ha:
        x, y = polar_xy(hr, a)
        # brief 10.45 item 2: exact bought parts from the catalogue (McMaster-Carr 92095A177 button head, washer 93475A210)
        fs.append(FB.washer_solid(FB_WASHER, x, y, P["fb"]["z"][1] + P["contact_gap"]))
        fs.append(FB.solid(FB_SCREW, x, y, P["fb"]["z"][1] + P["contact_gap"] + FB.WASHERS[FB_WASHER][2] + P["contact_gap"], up=False))
    parts.append(Part("BP-16", "fan-board-screws", FB.title(FB_SCREW, 3) + " with " + FB.title(FB_WASHER, 3) + ", through the fan board into the hat posts", "puck", "BOUGHT",
                      FB.material(FB_SCREW) + " (McMaster-Carr %s, washer %s)" % (FB_SCREW, FB_WASHER),
                      shape=compound(fs), fixed_mass=3 * (FB.mass(FB_SCREW) + FB.mass(FB_WASHER)), asm_step="B4", asm_with="fan", owner="puck", bought=True, qty=3))
    rb_, zb1 = P["hat_boss"]
    sw, (sr0, sr1), sa = P["hat_lead_slot"]
    pad = cut_all(cylinder(rb_, zb1 + P["contact_gap"], P["fb"]["z"][0] - P["contact_gap"]),
                  [rot(box(sr0, sr1 + 1.0, -sw / 2, sw / 2, zb1 - 1, zb1 + 1), sa)])
    parts.append(Part("BP-30", "thermal-pad", "Thermal pad dia 30 (0.5, squeezed to 0.35) on the hat boss under the fan board's bare copper; cut open over the lead slot",
                      "puck", "CUT", "gap pad 0.5, 3 W/mK class, 150 C", shape=pad, density=2.5, asm_step="B4", asm_with="fan", owner="puck", bought=True))
    return parts, dict(seat_z=zs)


if __name__ == "__main__":
    parts, D = build()
    for p in parts:
        bb = p.shape.BoundingBox()
        print("%-7s %-14s valid %s %6.2f g  z %.2f..%.2f" % (p.pn, p.name, p.shape.isValid(), p.mass(), bb.zmin, bb.zmax))
