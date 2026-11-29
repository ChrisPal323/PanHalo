"""PanHalo P1 - puck group G: head shell M-G01, top cap M-G02, button cap M-G03, light ring M-G04,
head board M-E01 (envelope until the board job's STEP arrives), battery pack BP-03, 12-way cable BP-35,
head screws.

Level: SKELETON (outer shape, floor, posts, USB-C opening, cable slot, ring section and every interface of
INTERFACES.md section 3 in place; captive-nut detail, cradle shape, top-cap fixing, button travel stop and
the dividers are for the puck engineer). Source: params.py.
"""
import os
import sys
from math import cos, radians, sin

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from bought import catalog as bc  # noqa: E402
from fits import M3  # noqa: E402
from lib import Part, Profile, box, compound, cut_all, cylinder, fuse_all, poly_profile, polar_xy, rect_profile, ring, rot, sector  # noqa: E402
from params import PARAMS, derive  # noqa: E402


def build(P=None):
    P = P or PARAMS
    D = derive(P)
    g = P["contact_gap"]
    parts = []
    hr, hw, z0 = P["head_r"], P["head_wall"], P["head_z0"]
    zf = z0 + P["head_floor_t"]
    zw = P["head_wall_top_z"]
    # ------------------------------------------------------------------ shell: floor + wall, posts, slot, holes, USB-C opening
    pr = Profile("head_shell").pt(0, z0).pt(hr, z0, 2.0).pt(hr, zw).pt(hr - hw, zw).pt(hr - hw, zf, 0.5).pt(0, zf)
    shell = pr.revolve()
    (pa, prr, phd) = P["hb_holes"]
    posts = [cylinder(4.0, zf - 0.2, P["hb_z0"] - g, *polar_xy(prr, a)) for a in pa]
    rails = [box(-30.0, 25.0, sy * 10.6 - 0.75, sy * 10.6 + 0.75, zf - 0.2, zf + 4.0) for sy in (-1, 1)]
    shell = fuse_all(shell, posts + rails)
    (sx0, sx1), (sy0, sy1) = P["head_slot"]
    cuts = [box(sx0, sx1, sy0, sy1, z0 - 1, zf + 1)]
    cuts += [cylinder(M3.thread_forming_pilot / 2, zf, P["hb_z0"] + 1, *polar_xy(prr, a)) for a in pa]
    la, lr, _ = P["neck_lugs"]
    cuts += [cylinder(M3.clear_hole("MJF") / 2, z0 - 1, zf + 1, *polar_xy(lr, a)) for a in la]
    uw, uh, ud, uy = P["usb"]
    c = P["usb_open_clear"]
    zu = P["hb_z0"] - uh / 2
    ow, oh = uw + 2 * c, uh + 2 * c
    y0, y1 = uy - 4.0, hr + 1.0

    def stadium_y(w_, h_, ya, yb, z_):
        return fuse_all(box(-w_ / 2 + h_ / 2, w_ / 2 - h_ / 2, ya, yb, z_ - h_ / 2, z_ + h_ / 2),
                        [cq.Solid.makeCylinder(h_ / 2, yb - ya, V(sx * (w_ / 2 - h_ / 2), ya, z_), V(0, 1, 0)) for sx in (-1, 1)])
    usb_open = stadium_y(ow, oh, y0, y1, zu)
    cw, ch, cd = P["usb_cbore"]
    cuts.append(stadium_y(cw, ch, hr - cd, hr + 2.0, zu))           # counterbore for the plug's overmould
    cuts.append(usb_open)
    shell = cut_all(shell, cuts)
    parts.append(Part("M-G01", "head-shell", "Grip head shell dia %.0f: floor z %.1f-%.1f with the cable slot and 4 neck-screw holes, wall to z %.1f, 4 board posts at r %.0f, "
                      "cradle rails, USB-C opening %.1f x %.1f at +y" % (2 * hr, z0, zf, zw, prr, uw + 2 * c, uh + 2 * c),
                      "puck", "MJF", "PA12, black, matte", shape=shell, density=P["rho_mjf"], profiles=[pr], level="skeleton", asm_step=35, asm_dir=(0, 0, -1),
                      rules=dict(wall=hw, hole=M3.clear_hole("MJF"))))
    # ------------------------------------------------------------------ light ring M-G04: three frosted PMMA arcs on the 45-degree chamfer
    (ro, zo), (rin, zin) = P["ring_chamfer"]
    e0, e1, ez = P["ring_entry"]
    rpr = poly_profile([(e0, ez), (e1, ez), (ro, zo), (rin, zin), (e0, zin)], "ring")
    rr_ = rpr.revolve()
    (da, dw) = P["ring_dividers"]
    segs = [rr_.intersect(sector(30, 45, zo - 2, zin + 1, a + 60.0, 120.0 - dw)) for a in da]
    parts.append(Part("M-G04", "light-ring", "Light ring: 3 frosted PMMA arcs r %.1f-%.0f: top land, 45-deg chamfer r %.1f-%.0f, segment centres 270/30/150, 4-deg gaps" % (e0, ro, rin, ro),
                      "puck", "CNC_PLASTIC", "cast PMMA, bead-blasted (frosted)", shape=compound(segs), density=P["rho_pmma"], profiles=[rpr], qty=3, asm_step=35,
                      rules=dict()))
    # ------------------------------------------------------------------ top cap M-G02 and button cap M-G03
    tt, t_in, t_out = P["top_cap"]
    ztop = D["head_top"]
    parts.append(Part("M-G02", "top-cap", "Service top cap (land r %.1f-%.1f), lifts off for the battery, BOOT and RESET" % (t_in, t_out), "puck", "MJF", "PA12, black, matte",
                      shape=ring(t_in, t_out - g, ztop - tt, ztop), density=P["rho_mjf"], level="skeleton", asm_step=38, rules=dict(wall=tt)))
    br, bt, bg = P["button"]
    zsw = D["hb_z"][1] + P["hb_top_parts_h"]
    btn = fuse_all(cylinder(br, ztop - bt, ztop), [cylinder(2.0, zsw + 0.3, ztop - bt + 0.1)])
    parts.append(Part("M-G03", "button-cap", "Button cap dia %.0f with a post onto the tactile switch (0.3 travel), %.1f gap round it" % (2 * br, bg), "puck", "MJF", "PA12, black",
                      shape=btn, density=P["rho_mjf"], level="skeleton", asm_step=36, rules=dict(wall=bt, gap=bg)))
    # ------------------------------------------------------------------ head board M-E01 (envelope)
    hb0, hb1 = D["hb_z"]
    hbr = P["hb_r"]
    hb = cylinder(hbr, hb0, hb1).cut(box(-50, 50, P["hb_flat_y"], 60, hb0 - 1, hb1 + 1))
    hb = cut_all(hb, [cylinder(phd / 2, hb0 - 1, hb1 + 1, *polar_xy(prr, a)) for a in pa])
    sw = box(-2.55, 2.55, -2.55, 2.55, hb1, hb1 + 1.5)
    leds = []
    for a in (270.0, 30.0, 150.0):
        for off in (-52, -41, -16, 16, 41, 52):
            x, y = polar_xy(P["hb_led_r"], a + off)
            leds.append(rot(box(-0.8, 0.8, -0.4, 0.4, hb1, hb1 + 0.8), a + off + 90.0).translate(V(x, y, 0)))
    usb = fuse_all(box(-uw / 2 + uh / 2, uw / 2 - uh / 2, uy - ud, uy, hb0 - uh, hb0 - g),
                   [cq.Solid.makeCylinder(uh / 2 - g / 2, ud, V(sx * (uw / 2 - uh / 2), uy - ud, hb0 - uh / 2 - g / 2), V(0, 1, 0)) for sx in (-1, 1)])
    j2 = box(-16.2, 16.2, 15.1, 20.9, hb0 - 9.8, hb0 - g)
    parts.append(Part("M-E01", "head-board", "Head board dia 82 (flat at y %.1f) x 1.6, z %.2f-%.2f (envelope): switch, 18 LEDs at r %.1f, USB-C on the underside at +y, E1-J2 12-way below" % (
        P["hb_flat_y"], hb0, hb1, P["hb_led_r"]), "board", "PCB", "FR-4 1.6, assembled both sides", shape=compound([hb, sw, usb, j2] + leds),
        fixed_mass=P["m_head_board"], level="envelope", asm_step=36))
    # ------------------------------------------------------------------ battery pack (worst case) on its foam
    pd, pl, px0, pz = P["pack"]
    pack = bc.battery_pack(worst=True).translate(V(px0, 0, pz + pd / 2))
    parts.append(Part("BP-03", "battery-pack", "Battery pack, worst case dia %.0f x %.0f along x from x %.0f, lead bend zone x 32-40 (BatterySpace HG2, 15 A PCB)" % (pd, pl, px0),
                      "puck", "BOUGHT", "bought", shape=pack, fixed_mass=P["m_pack"], asm_step=35, unconfirmed=["outline 19.0-20.0 x 68-71", "lead exit"]))
    parts.append(Part("SR-07", "pack-foam", "Foam pad 1.0 under the pack", "puck", "CUT", "silicone sponge or foam tape", shape=box(-30, 25, -9, 9, zf + g, pz - g),
                      density=P["rho_sponge"], asm_step=35))
    # ------------------------------------------------------------------ 12-way cable (BP-35), head screws
    z_lo = D["pb_z"][1] + 9.8
    cable = box(-8.0, 8.0, 13.5, 21.5, z_lo + g, hb0 - 9.8 - g)
    parts.append(Part("BP-35", "cable-12way", "12-way XH cable, power board E2-J1 (+y) to head board E1-J2, straight up through the floor slot (envelope of the wires)",
                      "puck", "BOUGHT", "bought", shape=cable, fixed_mass=P["m_cable12"], level="envelope", asm_step=33))
    scr = []
    for a in la:
        x, y = polar_xy(lr, a)
        scr.append(M3.shcs(6.0, x, y, zf + g, down=True))
    parts.append(Part("BP-16", "head-screws", "4 x M3 x 6 SHCS from inside the head into the neck lugs' nuts", "puck", "BOUGHT", "A2 stainless", shape=compound(scr),
                      fixed_mass=4 * (M3.mass("shcs", 6.0) + M3.mass("nut")), qty=4, asm_step=35))
    return parts, D


if __name__ == "__main__":
    import time
    t0 = time.time()
    parts, D = build()
    for p in parts:
        print("%-7s %-14s valid %s %6.1f g" % (p.pn, p.name, p.shape.isValid(), p.mass()))
    print("head top z %.1f = %.1f above the pan rim; %.1f s" % (D["head_top"], D["head_top_above_rim"], time.time() - t0))
