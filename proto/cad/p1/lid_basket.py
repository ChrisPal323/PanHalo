"""PanHalo P1 - lower lid: basket M-K01 (REAL) and its flame-trap mesh BP-28 (two layers, bonded).

Source: lid definition 4.8 (revision 3 changes), 2.1 (drawing remarks); the base shape is the first revision's machined
basket (proto/cad/p1_r1/lid_basket.py and its DESIGN_NOTES section 2, which the lid definition cites as [DN]),
inside shape of CAD V4: drum r 73.65 inside, flange top -35.65 at r 50 falling 1.0 outward, cone food-side line r 41 -> 50
(38 deg), dish underside -43.0 (food room 30.0). The wall grows inward, and on the food side only under the flange (0.65).

Revision 3 (lid 4.8): rim top z -22.5; detent bead on three 10 mm arcs only (90, 210, 330 deg), 0.4 high, 45 deg flanks,
z -24.4 to -23.4; plain bore line to line with the cord; three key notches 1.3 wide x 2.0 deep through the wall at 30, 150,
270 deg; mesh bonded at both edges with RTV108 (no retainer: M-K02 deleted).
Revision r4 (brief 10.34 item 3): a turned hook band on the rim's outside (2.0 wide, 0.65 proud, 3.0 under the cap's shoulder)
for a fingernail; nothing else changes (the tell-tale notch of the cartridge's revision A is not made).
Machined: turned (lathe) and 3-axis milled slots (cutter dia 1.5, axis vertical). Clear anodise, NO bead blasting.
"""
import os
import sys
from math import atan2, cos, pi, sin, tan

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import cadquery as cq  # noqa: E402

from lib import Part, Profile, box, compound, cut_all, fuse_all, poly_profile, rot, sector  # noqa: E402
from params import P  # noqa: E402


def derive():
    """Cone, slot band and food room of the basket (first revision's derivation, unchanged)."""
    D = {}
    t = P["bk_t"]
    (ax, az), (bx, bz) = P["bk_cone_outer"]
    ang = atan2(bz - az, bx - ax)
    d = (cos(ang), sin(ang))
    n_in = (-sin(ang), cos(ang))
    Ai = (ax + t * n_in[0], az + t * n_in[1])
    z_floor = P["bk_dish_under_z"] + t
    s_floor = (z_floor - Ai[1]) / d[1]
    s_corner = (P["bk_flange_top_z"] - Ai[1]) / d[1]
    s_lo = (z_floor + P["bk_slot_clear_dish"] - Ai[1]) / d[1]
    s_hi = s_corner - P["bk_slot_clear_bend"]
    D["cone"] = dict(ang=ang, d=d, n_in=n_in, Ai=Ai, s_floor=s_floor, s_corner=s_corner, s_lo=s_lo, s_hi=s_hi,
                     r_lo=Ai[0] + s_lo * d[0], r_hi=Ai[0] + s_hi * d[0], z_lo=Ai[1] + s_lo * d[1], z_hi=Ai[1] + s_hi * d[1],
                     band=s_hi - s_lo)
    D["dish_floor_z"] = z_floor
    D["flange_under_z"] = (P["bk_flange_top_z"] - t, P["bk_flange_top_z"] - t - P["bk_flange_slope"])
    c = D["cone"]
    w, web = P["bk_slot_w"], P["bk_slot_web_min"]
    r1 = c["r_lo"] + w / 2
    n = P["bk_slots"]
    assert int(2 * pi * r1 / (w + web)) >= n, "116 slots do not fit with 0.8 webs"
    plan1 = (c["r_hi"] - c["r_lo"] - w) * w + pi * w * w / 4
    face = n * plan1 / cos(ang)
    D["slots"] = dict(n=n, length=c["band"], face_mm2=face, web_in=2 * pi * r1 / n - w, web_out=2 * pi * (c["r_hi"] - w / 2) / n - w)
    D["food_room_dish"] = P["bk_dish_under_z"] - P["seat_z"]
    D["food_room_flange"] = (D["flange_under_z"][0] - P["seat_z"], D["flange_under_z"][1] - P["seat_z"])
    return D


def _flange_top(r):
    return P["bk_flange_top_z"] - P["bk_flange_slope"] * (r - 50.0) / 24.0


def _flange_under(r):
    return _flange_top(r) - P["bk_t"]


def basket_profile(D):
    c = D["cone"]
    t = P["bk_t"]
    (ax, az), _ = P["bk_cone_outer"]
    ang = c["ang"]
    r = ax
    for _ in range(60):                                    # outer cone line meets the sloped flange underside
        f = az + (r - ax) * tan(ang) - _flange_under(r)
        r -= f / (tan(ang) + P["bk_flange_slope"] / 24.0)
    r_oc, z_oc = r, az + (r - ax) * tan(ang)
    Ai, d = c["Ai"], c["d"]
    s = c["s_corner"]
    for _ in range(60):                                    # inner cone line meets the sloped flange top
        rr, zz = Ai[0] + s * d[0], Ai[1] + s * d[1]
        s -= (zz - _flange_top(rr)) / (d[1] + P["bk_flange_slope"] / 24.0 * d[0])
    corner = (Ai[0] + s * d[0], Ai[1] + s * d[1])
    floor = (Ai[0] + c["s_floor"] * d[0], D["dish_floor_z"])
    ri = P["bk_r_in"]
    ro = ri + t
    zt, zd = P["bk_top_z"], P["bk_dish_under_z"]
    rl, zl = P["bk_ledge"]
    pts = [(0.0, zd), (ax, zd), (r_oc, z_oc), (ro, _flange_under(ro)), (ro, zt), (ri, zt)]
    if P["bk_ledge_style"] == "solid":
        pts += [(ri, zl), (rl, zl), (rl, _flange_top(rl))]
    else:
        pts += [(ri, zl), (rl, zl), (rl, zl - 1.0), (ri, zl - 1.0), (ri, _flange_top(ri))]
    pts += [corner, floor, (0.0, D["dish_floor_z"])]
    fil = {(rl, _flange_top(rl)): 0.5, corner: 0.4, floor: 0.5, (ri, zl): 0.3}
    pr = Profile("basket")
    for p in pts:
        pr.pt(p[0], p[1], fil.get(p, 0.0))
    D["s_corner_sloped"] = s
    return pr


def build(Pp=None):
    D = derive()
    c = D["cone"]
    t = P["bk_t"]
    ri = P["bk_r_in"]
    pr = basket_profile(D)
    solid = pr.revolve()
    # ---- detent bead: three 10 mm arcs, 0.4 high, 45 deg flanks, z -24.4 to -23.4 [lid 4.8]
    bh, bl, bz_top, n_arcs, arc_len, arc_angles = P["bk_bead"]
    zb0 = bz_top - bl
    bead_pr = poly_profile([(ri + 0.05, zb0), (ri - bh, zb0 + bh), (ri - bh, bz_top - bh), (ri + 0.05, bz_top)], "bead")
    arc_deg = arc_len / ri * 180.0 / pi
    beads = [bead_pr.revolve(arc_deg, a - arc_deg / 2) for a in arc_angles]
    solid = fuse_all(solid, beads)
    # ---- key notches through the wall, 1.3 wide x 2.0 deep from the rim top [lid 4.8]
    kw, kd = P["bk_key_notch"]
    notches = [rot(box(ri - 0.6, ri + t + 0.3, -kw / 2, kw / 2, P["bk_top_z"] - kd, P["bk_top_z"] + 0.3), a) for a in P["bk_keys"]]
    solid = cut_all(solid, notches)
    # ---- r4 (brief 10.34 item 3; R4_cart_closing.md 2 item 3 b): a turned hook band on the rim's outside, 2.0 wide, 0.65 proud,
    #      its top face 3.0 under the cap's shoulder (z -22.2): a fingernail pulls the basket off against its edge, not by friction.
    #      Turned in the same set-up as the rim; its upper (pull) edge broken 0.1, its lower edge 0.2. The only change to M-K01.
    hp, hw, hd, hbr = P["r4_lid"]["bk_hook_band"]
    ro_ = ri + t
    z_sh = P["cap_keys"][3][1]                                 # -22.2: the cap's shoulder (flange underside)
    hz1 = z_sh - hd
    band = Profile("hook band").pt(ro_ - 0.3, hz1 - hw).pt(ro_ + hp, hz1 - hw, hbr).pt(ro_ + hp, hz1, 0.1).pt(ro_ - 0.3, hz1).revolve()
    solid = fuse_all(solid, [band])
    D["hook_band"] = dict(r=(ro_, ro_ + hp), z=(hz1 - hw, hz1), shoulder_z=z_sh)
    envelope = solid
    # ---- 116 radial slots: stadium footprint (vertical cutter dia 1.5) on the inner surface
    w = P["bk_slot_w"]
    n = D["slots"]["n"]
    r1, r2 = c["r_lo"] + w / 2, c["r_hi"] - w / 2
    za, zb = P["bk_dish_under_z"] - 0.5, c["z_hi"] + 1.5
    slot0 = cq.Workplane("XY").workplane(offset=za).center(0.5 * (r1 + r2), 0).slot2D(r2 - r1 + w, w, 0).extrude(zb - za).val()
    v0 = solid.Volume()
    solid = solid.cut(compound([rot(slot0, P["bk_slot_angle0"] + 360.0 * i / n) for i in range(n)]))
    D["open_cad_mm2"] = (v0 - solid.Volume()) / t
    # the basket is keyed to the cap, which is locked in the nut: it turns with the nut's lock position [lid engineer]
    D["part_frame"] = {"M-K01:basket": solid}              # own frame (definition angles) for STEP and drawing
    solid, envelope = rot(solid, P["nut_rot"]), rot(envelope, P["nut_rot"])
    parts = [Part("M-K01", "basket", "Basket, machined 6061 wall 1.0: bore dia 147.3, flange, cone r 41-50 with %d radial slots 1.5 wide, dish, "
                  "ledge, bead on 3 arcs, 3 key notches, turned hook band on the rim (r4)" % n, "lid", "CNC_AL", "aluminium 6061-T6, clear anodise Type II, NO bead blasting",
                  shape=solid, envelope=envelope, density=P["rho"]["AL"], profiles=[pr], asm_step="L16", asm_dir=(0, 0, 1),
                  asm_with="basket", level="real", owner="lid", rules=dict(wall=t, web=D["slots"]["web_in"], hole=w),
                  notes="Bore 147.3 +0.1/0; slots 1.5 +-0.1; key notches 1.3 +0.1/0. Food room under the flange 0.65 less than V4 (carried open point, lid 4.8). "
                        "r4 (brief 10.34 item 3): hook band dia 150.60 0/-0.1, 2.0 wide, z -25.2 to -27.2 (3.0 under the cap's shoulder), upper edge break 0.1, lower 0.2.")]
    # ---- mesh sleeve: two layers of 40 mesh on the cone's inside, bonded at both edges (RTV108 beads not drawn)
    Ai, d, n_in = c["Ai"], c["d"], c["n_in"]
    gg = P["contact_gap"]
    s0, s1 = c["s_floor"] + 0.5, D["s_corner_sloped"] - 0.4
    mt = P["mesh"][0] * P["mesh"][1]
    pts = [(Ai[0] + s * d[0] + off * n_in[0], Ai[1] + s * d[1] + off * n_in[1]) for s, off in ((s0, gg), (s1, gg), (s1, gg + mt), (s0, gg + mt))]
    mpr = poly_profile(pts, "mesh")
    parts.append(Part("BP-28", "mesh-sleeve", "Flame-trap sleeve: two layers of 304 40-mesh cloth cut with template E, bonded with RTV108 at both edges",
                      "lid", "CUT", "304 woven wire cloth 40 mesh", shape=mpr.revolve(), density=P["rho"]["SS"] * 0.30, asm_step="L15",
                      asm_with="basket", level="real", owner="lid", bought=True))
    return parts, D


if __name__ == "__main__":
    parts, D = build()
    for p in parts:
        print("%-7s %-12s valid %s %6.1f g" % (p.pn, p.name, p.shape.isValid(), p.mass()))
    s = D["slots"]
    print("slots %d: analytic %.2f cm2, CAD %.2f cm2; webs %.2f / %.2f; food room dish %.2f, flange %.2f / %.2f" % (
        s["n"], s["face_mm2"] / 100, D["open_cad_mm2"] / 100, s["web_in"], s["web_out"], D["food_room_dish"], *D["food_room_flange"]))
