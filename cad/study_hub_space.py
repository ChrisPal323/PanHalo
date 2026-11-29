#!/usr/bin/env python3
"""Feasibility study (staging only): fan board at the motor hub (B: fan-chamber side, C: top of the cap band inside the
neck foot), Hall switch in the deck's inner flange with a flex tail through one hollow service strut, exhaust NTC bead in
the seam roof.  Builds the accepted V4 model, withdraws the outer-deck board, adds / cuts the study bodies, and runs the
interference check, the removal sweeps, the clearances and the mass comparison.  Writes out_v4_stage_hub/ only.

    nice python3 study_hub_space.py            # about 6 min, one core
"""
import json
import os
import sys
import time
from math import cos, pi, radians, sin, sqrt

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cadquery as cq  # noqa: E402
import panhalo_v4 as m  # noqa: E402
from panhalo_v4 import V, Z0, ZAX, box, compound, cylinder, fuse_all, sector  # noqa: E402

OUT = os.path.join(HERE, "out_v4_stage_hub")

S = dict(                      # study parameters (mm, deg); CAD frame z = 0 at the glass top at the hole edge
    service_strut_deg=289.0,   # the hollow strut (of 23 / 107 / 197 / 289: 289 is 30 deg or more from every bayonet hook)
    service_strut_w=2.5,       # tangential thickness of the service strut (the other three stay 1.2)
    slot_t=2.0, slot_r=0.4,    # vertical slot in it: 2.0 tangential x 0.4 radial
    tail_w=1.5, tail_t=0.1,    # Hall flex tail
    deck_groove=(2.0, 0.3),    # groove in the deck top: width, depth (potted flush)
    skin_groove=(2.0, 0.5),    # groove in the cap-band skin underside: width, depth (potted flush)
    skin_hole_r=21.5,          # where the tail goes up through the skin into the neck foot (outside the plate, inside the neck)
    magnet=(1.0, 2.0, 1.5),    # N42SH block magnet in the chimney rim: radial x tangential x height
    hall=(1.4, 1.1, 0.4),      # Hall switch, X2SON-class package: radial x tangential x height
    hall_pocket_depth=0.55,    # pocket in the deck's inner flange top (flange z 11.0-12.0)
    ntc_deg_off=6.0,           # NTC bead: angle from the service strut
    ntc_r=56.6, ntc_d=1.2,     # bead centre radius and diameter
    # board C (top of the cap band inside the neck foot) and its mounting plate
    plate_r=20.0, plate_t=1.5, # aluminium mounting plate dia 40 x 1.5 on the skin top (variant C1)
    boardC_r=(1.5, 22.5), boardC_t=0.8,
    partsC_r=(2.5, 21.5), partsC_h=3.0,       # tall-part envelope (inductor 2-3 mm)
    usb_shadow=(5.2, 16.0),    # keep-out under the USB-C socket: |x| <= 5.2, y >= 16.0 (parts there <= usb_low_h)
    usb_low_h=0.6,
    lead_r=1.0,                # motor-lead bundle (3 leads) through the stem and skin centre
    flex_y=-15.5, flex_w=12.0, flex_t=0.2,    # power + signal flex from the head board L4 down the neck (-y side, away from USB-C)
)


def cut_seq(shape, tools):
    """Cut tools one at a time (a compound of overlapping tools gives an invalid result)."""
    for t in tools:
        shape = shape.cut(t)
    assert shape.isValid()
    return shape


def at(shape, deg):
    return shape.rotate(Z0, ZAX, deg)


def band(D, r0, r1, d0, d1, P):
    """Revolved band between the cap-band skin underside + d0 and + d1 (follows the crown), r0..r1."""
    t = P["shell_t"]
    pts = []
    n = 24
    for i in range(n + 1):
        r = r0 + (r1 - r0) * i / n
        pts.append((r, D["crown_z"](r, -t) + d0))
    for i in range(n, -1, -1):
        r = r0 + (r1 - r0) * i / n
        pts.append((r, D["crown_z"](r, -t) + d1))
    w = cq.Wire.makePolygon([V(r, 0, z) for r, z in pts], close=True)
    return cq.Solid.revolve(w, [], 360.0, Z0, ZAX)


def main():
    t0 = time.time()
    os.makedirs(OUT, exist_ok=True)
    P = m.apply_step_variant(dict(m.PARAMS))
    parts, D = m.build_all(P, verbose=False)
    base_mass = m.mass_table(P, D, parts)
    parts = [p for p in parts if p.name != "deck_board"]           # 4. withdrawn
    by = {p.name: p for p in parts}
    R = {}                                                           # results
    th = S["service_strut_deg"]
    gap = P["contact_gap"]
    zi = lambda r: D["crown_z"](r, -P["shell_t"])                    # noqa: E731  skin underside
    zt = lambda r: D["crown_z"](r)                                   # noqa: E731  skin top
    k30 = 1.0 / cos(radians(P["reveal_deg"]))

    # ------------------------------------------------------------------ magnets in the chimney rim (3 x 120 deg)
    mr, mt, mh = S["magnet"]
    rc = 0.5 * sum(P["chimney_r"])
    ztop = P["chimney_z"][1]
    mag_angles = [th, th + 120.0, th + 240.0]
    mags = [at(box(rc - mr / 2, rc + mr / 2, -mt / 2, mt / 2, ztop - mh, ztop), a) for a in mag_angles]
    by["cart_chimney"].shape = cut_seq(by["cart_chimney"].shape, ([at(box(rc - mr / 2 - gap, rc + mr / 2 + gap, -mt / 2 - gap, mt / 2 + gap, ztop - mh - gap, ztop + 1), a) for a in mag_angles]))
    R["magnet"] = dict(size_r_t_h=S["magnet"], centre_r=rc, z=(ztop - mh, ztop), angles=mag_angles,
                       note="three magnets 120 deg apart: the cartridge ears (45/165/285) allow three locked orientations")

    # ------------------------------------------------------------------ Hall pocket in the deck's inner flange
    hr, ht, hh = S["hall"]
    zf_top = 12.0                                                    # flange top at r 31-38 (deck profile)
    zpk = zf_top - S["hall_pocket_depth"]
    pocket = at(box(rc - hr / 2 - 0.2, rc + hr / 2 + 0.2, -ht / 2 - 0.2, ht / 2 + 0.2, zpk, zf_top + 0.5), th)
    tail_floor = zpk
    hall = at(box(rc - hr / 2, rc + hr / 2, -ht / 2, ht / 2, zpk + S["tail_t"] + gap, zpk + S["tail_t"] + gap + hh), th)
    z_el = zpk + S["tail_t"] + gap + hh / 2
    R["hall"] = dict(centre_r=rc, angle=th, package_r_t_h=S["hall"], z=(zpk + S["tail_t"] + gap, zpk + S["tail_t"] + gap + hh),
                     element_z=round(z_el, 3), pocket=dict(r=(rc - hr / 2 - 0.2, rc + hr / 2 + 0.2), z=(zpk, zf_top), floor_left=round(zpk - 11.0, 3)),
                     element_to_magnet_top_face=round(z_el - ztop, 3), element_to_magnet_centre=round(z_el - (ztop - mh / 2), 3))

    # ------------------------------------------------------------------ deck groove + tail on the deck
    gw, gd = S["deck_groove"]
    tw, tt = S["tail_w"], S["tail_t"]
    rs0, rs1 = P["strut_r"]
    rsc = 0.5 * (rs0 + rs1)
    g_in = at(box(rc, 38.05, -gw / 2, gw / 2, zf_top - gd, zf_top + 0.5), th)
    g_out = at(box(37.95, rsc + 0.4, -gw / 2, gw / 2, P["deck_top"] - gd, P["deck_top"] + 0.5), th)
    lip_lo = lambda r: D["rev_lo"](r) - P["reveal_lip_t"] * k30      # noqa: E731  lip underside
    lip_slot = at(box(rsc - S["slot_r"] / 2, rsc + S["slot_r"] / 2, -S["slot_t"] / 2, S["slot_t"] / 2, lip_lo(rsc) - 1.0, D["rev_lo"](rsc) + 1.0), th)
    by["puck_deck"].shape = cut_seq(by["puck_deck"].shape, [pocket, g_in, g_out, lip_slot])
    re_ = rc + hr / 2 + 0.2                                          # pocket outer edge
    tail = [at(box(rc - 0.5, re_ - 0.1, -tw / 2, tw / 2, tail_floor, tail_floor + tt), th),                 # pocket floor, under the Hall
            at(box(re_ - 0.2, re_ - 0.1, -tw / 2, tw / 2, tail_floor, zf_top - gd + tt), th),               # riser to the groove floor
            at(box(re_ - 0.2, 38.0, -tw / 2, tw / 2, zf_top - gd, zf_top - gd + tt), th),
            at(box(37.95, 38.05, -tw / 2, tw / 2, P["deck_top"] - gd, zf_top - gd + tt), th),             # step down at r 38
            at(box(37.95, rsc + 0.05, -tw / 2, tw / 2, P["deck_top"] - gd, P["deck_top"] - gd + tt), th)]   # under the lower felt to the strut
    # tail climbs at r = rsc (radial thickness 0.1) through the under-lip pocket, the lip, the strut, the roof sheet, into the cavity
    z_cav = zi(rsc) + S["skin_groove"][1] - 0.02
    tail.append(at(box(rsc - tt / 2, rsc + tt / 2, -tw / 2, tw / 2, P["deck_top"] - gd, z_cav), th))

    # ------------------------------------------------------------------ service strut (2.5 thick, slot 2.0 x 0.4), other three unchanged
    dl = (P["reveal_liner_t"] + 2 * gap) * k30
    env = m.Profile("strut_env").pt(rs0, D["rev_lo"](rs0) + dl).pt(rs1, D["rev_lo"](rs1) + dl).pt(rs1, D["rev_up"](rs1) - dl).pt(rs0, D["rev_up"](rs0) - dl).revolve()
    def strut(w):
        return box(rs0, rs1, -w / 2, w / 2, P["deck_top"] - 6, 30).intersect(env)
    slot = box(rsc - S["slot_r"] / 2, rsc + S["slot_r"] / 2, -S["slot_t"] / 2, S["slot_t"] / 2, 0, 40)
    others = [a for a in P["strut_angles"] if abs(((a - th + 180) % 360) - 180) > 1]
    sv = strut(S["service_strut_w"]).cut(slot)
    by["struts"].shape = compound([at(strut(P["strut_w"]), a) for a in others] + [at(sv, th)])
    walls = ((S["service_strut_w"] - S["slot_t"]) / 2, ((rs1 - rs0) - S["slot_r"]) / 2)
    hp = (P["reveal_z"][1] - P["reveal_z"][0] - 2 * (P["reveal_liner_t"] + gap)) * cos(radians(P["reveal_deg"]))
    a_old = (2 * pi * rsc - len(P["strut_angles"]) * P["strut_w"]) * hp
    a_new = (2 * pi * rsc - (len(others) * P["strut_w"] + S["service_strut_w"])) * hp
    # liners: slot where the tail passes; NTC lead hole
    lin_cut = [at(box(rsc - S["slot_r"] / 2, rsc + S["slot_r"] / 2, -S["slot_t"] / 2, S["slot_t"] / 2, 10, 30), th)]

    # ------------------------------------------------------------------ cap-band skin: roof-sheet slot, underside groove, hole into the neck foot
    sw, sd = S["skin_groove"]
    rh = S["skin_hole_r"]
    groove = band(D, rh - 0.5, P["deck_skirt_r_in"] - 1.0 + 0.02, -0.02, sd, P).intersect(box(0, 70, -sw / 2, sw / 2, 0, 40))
    roof_slot = box(rsc - S["slot_r"] / 2, rsc + S["slot_r"] / 2, -S["slot_t"] / 2, S["slot_t"] / 2, D["rev_up"](rsc) - 1.0, zi(rsc) + 0.1)
    skin_hole = box(rh - 0.2, rh + 0.2, -S["slot_t"] / 2, S["slot_t"] / 2, zi(rh) - 0.1, zt(rh) + 0.1)
    tail.append(at(band(D, rh - 0.05, rsc + 0.05, sd - 0.02 - tt, sd - 0.02, P).intersect(box(0, 70, -tw / 2, tw / 2, 0, 40)), th))
    # NTC bead in the seam roof near the entry, 6 deg from the service strut; leads up through the roof sheet into the cavity
    tn = th + S["ntc_deg_off"]
    zr = D["rev_up"](S["ntc_r"]) - P["reveal_liner_t"] - gap
    bead_c = (S["ntc_r"], zr - S["ntc_d"] / 2)
    bead = at(cq.Solid.makeSphere(S["ntc_d"] / 2, V(S["ntc_r"], 0, bead_c[1])), tn)
    leads = at(cylinder(0.2, bead_c[1] + 0.3, D["rev_up"](S["ntc_r"]) + 1.5 + 0.6, S["ntc_r"], 0.0), tn)
    lead_hole = at(cylinder(0.35, bead_c[1], D["rev_up"](S["ntc_r"]) + 2.0, S["ntc_r"], 0.0), tn)
    lin_cut.append(lead_hole)
    by["reveal_liners"].shape = cut_seq(by["reveal_liners"].shape, lin_cut)
    # motor leads: stem top (24.8) up through the skin centre and the plate into board C
    zC0 = zt(0.0) + gap
    plate = cylinder(S["plate_r"], zC0, zC0 + S["plate_t"]).cut(cylinder(S["lead_r"] + 0.5, 0, 40))
    zb0 = zC0 + S["plate_t"] + gap
    zb1 = zb0 + S["boardC_t"]
    leads_m = cylinder(S["lead_r"], P["imp_back_z"][1] + 0.5 + gap, zb0 - gap)
    centre_hole = cylinder(S["lead_r"] + 0.3, 0, 40)
    by["puck_shell"].shape = cut_seq(by["puck_shell"].shape, [at(groove, th), at(roof_slot, th), at(skin_hole, th), lead_hole, centre_hole])
    # tail up through the skin hole to the underside of board C
    tail.append(at(box(rh - tt / 2, rh + tt / 2, -tw / 2, tw / 2, zi(rh) + sd - 0.02 - tt, zb0 - gap), th))

    # ------------------------------------------------------------------ board C, parts envelopes, power flex
    b0, b1 = S["boardC_r"]
    boardC = cylinder(b1, zb0, zb1).cut(cylinder(b0, 0, 40))
    p0, p1 = S["partsC_r"]
    tall = cylinder(p1, zb1, zb1 + S["partsC_h"]).cut(cylinder(p0, 0, 40))
    ux, uy = S["usb_shadow"]
    ush_deg = P["usb_deg"]
    shadow = at(box(uy, 40, -ux, ux, 0, 60), ush_deg)                # USB-C at +y (90 deg): local x radial
    landing = box(-S["flex_w"] / 2 - 0.5, S["flex_w"] / 2 + 0.5, S["flex_y"] - 1.0, S["flex_y"] + 1.0, 0, 60)   # flex solder-pad strip, no parts
    tall = tall.cut(shadow).cut(landing)
    low = cylinder(p1, zb1, zb1 + S["usb_low_h"]).cut(cylinder(p0, 0, 40)).intersect(shadow)
    partsC = fuse_all(tall, [low])
    flex = box(-S["flex_w"] / 2, S["flex_w"] / 2, S["flex_y"] - S["flex_t"] / 2, S["flex_y"] + S["flex_t"] / 2, zb1 + gap, D["pcb_z"][0] - gap)
    new = dict(magnets=compound(mags), hall=hall, hall_tail=compound(tail), ntc_bead=fuse_all(bead, [leads]),
               plate_C=plate, board_C=boardC, board_C_parts=partsC, motor_leads=leads_m, neck_flex=flex)
    groups = dict(magnets="cartridge", hall="puck", hall_tail="puck", ntc_bead="puck", plate_C="puck", board_C="puck", board_C_parts="puck", motor_leads="puck", neck_flex="head")
    for n, s in new.items():
        ps = m.PartSpec(n, None, "pcb", "pcb", groups[n], "extras", "electronics", (0, 0, 0), None, fixed_mass=0.0, label=n)
        ps.shape = s
        parts.append(ps)
    by = {p.name: p for p in parts}

    # ------------------------------------------------------------------ checks
    print("study: bodies built %.0f s" % (time.time() - t0))
    for p in parts:
        assert p.shape.isValid(), p.name
    inter = m.interference_report(parts)
    R["interference"] = [list(x) for x in inter]
    def dist(a, b):
        return round(by[a].shape.distance(by[b].shape), 3)
    pairs = [("board_C_parts", "usb_c"), ("board_C_parts", "neck"), ("board_C_parts", "cell_pack"), ("board_C_parts", "pcb"), ("board_C", "neck"),
             ("board_C", "usb_c"), ("plate_C", "neck"), ("board_C_parts", "head_shell"), ("neck_flex", "cell_pack"), ("neck_flex", "neck"), ("neck_flex", "usb_c"),
             ("neck_flex", "pcb"), ("motor_leads", "impeller"), ("motor_leads", "motor"), ("hall", "impeller"), ("hall", "guard"), ("hall", "magnets"),
             ("hall_tail", "impeller"), ("hall_tail", "felt_lower"), ("hall_tail", "felt_upper"), ("hall_tail", "guard"), ("hall_tail", "struts"),
             ("hall_tail", "reveal_liners"), ("hall_tail", "puck_hooks"), ("hall_tail", "neck"), ("hall_tail", "motor"), ("ntc_bead", "struts"), ("ntc_bead", "puck_deck"),
             ("ntc_bead", "felt_upper"), ("ntc_bead", "impeller"), ("magnets", "guard"), ("magnets", "cart_honeycomb"), ("magnets", "g3_seal"), ("magnets", "hub"),
             ("impeller", "puck_shell"), ("struts", "puck_deck"), ("struts", "puck_shell")]
    R["clearances"] = {"%s / %s" % (a, b): dist(a, b) for a, b in pairs}
    # running clearance above the wheel back plate (B) and skin left over the groove
    rows = []
    for r in (5.0, 6.0, 8.0, 10.0, 16.0, 20.0, 21.0, 25.0, 30.0, 35.0, 39.7):
        sk = zi(r)
        top = P["imp_back_z"][1] if r >= 6.0 else None
        rows.append(dict(r=r, skin_underside=round(sk, 3), skin_top=round(zt(r), 3), back_plate_top=top,
                         gap_to_back_plate=None if top is None else round(sk - top, 3)))
    R["above_back_plate"] = rows
    R["boss"] = dict(boss_ring_r=(4.6, 8.0), boss_bottom_z=P["imp_back_z"][1] + 0.3, stem_r=4.5, stem_top_z=P["imp_back_z"][1] + 0.5,
                     back_plate_inner_r=6.0, back_plate_z=P["imp_back_z"], motor_body=dict(r=P["motor_r"], z=(P["imp_hub_z0"] + 2.1, P["imp_back_z"][0] - 0.5)),
                     hub_cup=dict(r_out=P["imp_hub_r"], wall_r_in=15.0, nose_z=P["imp_hub_z0"]))
    R["boardC"] = dict(plate=dict(r=S["plate_r"], z=(round(zC0, 3), round(zC0 + S["plate_t"], 3)), mass_al_g=round(pi * S["plate_r"] ** 2 * S["plate_t"] / 1000 * 2.70, 2),
                                  mass_cu_g=round(pi * S["plate_r"] ** 2 * S["plate_t"] / 1000 * 8.96, 2), mass_steel_g=round(pi * S["plate_r"] ** 2 * S["plate_t"] / 1000 * 7.9, 2)),
                       board=dict(r=S["boardC_r"], z=(round(zb0, 3), round(zb1, 3)), area_mm2=round(pi * (b1 ** 2 - b0 ** 2), 0)),
                       parts=dict(r=S["partsC_r"], z_top=round(zb1 + S["partsC_h"], 3), usb_shadow_low_h=S["usb_low_h"]),
                       free_above_board_to_pack_bottom=round(D["pack_axis_z"] - P["pack_d"] / 2 - zb1, 3),
                       pack_bottom_z=round(D["pack_axis_z"] - P["pack_d"] / 2, 3), head_board_z=[round(x, 3) for x in D["pcb_z"]],
                       neck=dict(r_in=P["neck_r"] - P["neck_wall"], z0=round(zt(P["neck_r"] - P["neck_wall"]) + 0.05, 3), z1=P["head_z0"] + P["head_wall"] - 0.05),
                       usb=dict(z=(round(D["usb_z"] - P["usb_h"] / 2, 3), round(D["usb_z"] + P["usb_h"] / 2, 3)), r=(round(P["neck_r"] - 0.3 - P["usb_d"], 3), P["neck_r"] - 0.3), half_w=P["usb_w"] / 2, deg=P["usb_deg"]))
    R["tail"] = dict(angle=th, deck_groove=S["deck_groove"], deck_groove_r=(rc, rsc + 0.4), deck_groove_z=dict(inner=(zf_top - gd, zf_top), outer=(P["deck_top"] - gd, P["deck_top"])),
                     riser_r=rsc, lip_underside_z=round(lip_lo(rsc), 3), lip_top_z=round(D["rev_lo"](rsc), 3), roof_z=round(D["rev_up"](rsc), 3),
                     roof_top_z=round(D["rev_up"](rsc) + 1.3 * k30, 3), skin_underside_at_riser=round(zi(rsc), 3),
                     skin_groove=S["skin_groove"], skin_groove_r=(rh - 0.5, P["deck_skirt_r_in"] - 1.0), skin_left=round(P["shell_t"] - sd, 3), skin_hole_r=rh,
                     felt_lower=dict(r=P["felt_lo_r"], z=(P["deck_top"] + gap, P["deck_top"] + P["felt_t"])), felt_upper_r=P["felt_up_r"],
                     length_mm=round((38 - rc) + (rsc - 38) + (z_cav - (P["deck_top"] - gd)) + (rsc - rh) + (zb0 - zi(rh)) + 1.0, 1))
    R["service_strut"] = dict(angle=th, thickness=S["service_strut_w"], r=(rs0, rs1), slot_t_r=(S["slot_t"], S["slot_r"]), walls_tangential_radial=walls,
                              seam_net_cm2_before=round(a_old / 100, 3), seam_net_cm2_after=round(a_new / 100, 3),
                              ntc_bead_blockage_mm2=round(S["ntc_d"] ** 2, 2), seam_net_cm2_after_with_bead=round((a_new - S["ntc_d"] ** 2) / 100, 3))
    R["ntc"] = dict(angle=tn, centre_r=S["ntc_r"], centre_z=round(bead_c[1], 3), d=S["ntc_d"], roof_underside_z=round(zr, 3),
                    passage_floor_z=round(D["rev_lo"](S["ntc_r"]) + P["reveal_liner_t"] + gap, 3), passage_entry_r=P["reveal_floor_r"])
    # sweeps
    mov = [by[n].shape for n in ("cart_chimney", "cart_cap", "cart_seal_g4", "cart_seal_g5", "cart_potting", "cart_frame", "magnets")] + [D["honey_viewer"], D["basket_viewer"]]
    fix = [by[n].shape for n in ("hub", "nut", "gasket_bottom", "glass")]
    steps = [0.5 * i for i in range(1, 50)] + [26, 30, 40, 60]
    v1, _ = m.sweep_check(mov, fix, -P["lslot_turn_deg"], steps, -1)
    movp = [by[n].shape for n in ("puck_deck", "puck_hooks", "g3_seal", "hall", "hall_tail", "ntc_bead", "struts", "puck_shell", "reveal_liners")] + [D["guard_viewer"]]
    fixp = [by[n].shape for n in ("hub", "gasket_top", "frit_hole", "glass", "cart_chimney", "magnets", "cart_cap", "nut")] + [D["honey_viewer"]]
    v2, _ = m.sweep_check(movp, fixp, 30.0, [0.5 * i for i in range(1, 30)] + [20, 30], +1)
    v3, _ = m.sweep_check(movp, fixp, 0.0, [1.0], +1)
    R["sweeps"] = dict(cartridge_basket_turn20_drop60_mm3=v1, puck_turn30_lift30_mm3=v2, puck_control_no_turn_mm3=v3)
    # mass
    new_mass = m.mass_table(P, D, [p for p in parts if p.mgroup != "extras"])
    R["mass"] = dict(before=base_mass["totals"], after=new_mass["totals"],
                     groups_before={k: g["mass_g"] for k, g in base_mass["groups"].items()}, groups_after={k: g["mass_g"] for k, g in new_mass["groups"].items()},
                     unrounded_changes_g={n: round(sum(r["mass_g"] for r in new_mass["parts"] if r["name"] == n) - sum(r["mass_g"] for r in base_mass["parts"] if r["name"] == n), 3)
                                          for n in ("puck_deck", "puck_shell", "struts", "reveal_liners", "cart_chimney")})
    json.dump(R, open(os.path.join(OUT, "hub_study_results.json"), "w"), indent=1, default=lambda o: list(o) if isinstance(o, tuple) else str(o))
    for n in list(new) + ["puck_deck", "puck_shell", "struts", "cart_chimney", "reveal_liners"]:
        m.export_stl(by[n].shape, os.path.join(OUT, n + ".stl"), 0.02, 0.1)
    cq.exporters.export(cq.Workplane().add(compound([by[n].shape for n in list(new)])), os.path.join(OUT, "hub_study_bodies.step"))
    print(json.dumps(R, indent=1, default=lambda o: list(o) if isinstance(o, tuple) else str(o)))
    print("study done in %.0f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
