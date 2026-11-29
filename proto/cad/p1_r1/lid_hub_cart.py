"""PanHalo P1 - lid group H and C: hub M-H01, clamp nut M-H02, gaskets G1/G2, cartridge (chimney M-C03,
carbon BP-06, magnets BP-11, cap M-C01, frame M-C04, pleat pack BP-05).

Level: SKELETON. The surfaces at the interfaces with the puck group (IF-1 to IF-4 of INTERFACES.md:
hub top z 3.7, lugs, the height limit under the hooks, the well rim, chimney top and bosses, magnets) and
with the dome and basket are drawn at their final values. Threads, L-slot ramps and leaf springs, the
cap's snap or detent, O-ring groove, rib detail and the frame's combs are for the lid engineer.
"""
import os
import sys
from math import atan, cos, degrees, radians, sin

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import cadquery as cq  # noqa: E402

from lib import Part, Profile, box, compound, cut_all, cylinder, fuse_all, poly_profile, polar_xy, rect_profile, ring, rot, sector  # noqa: E402
from params import PARAMS, derive  # noqa: E402


def build(P=None):
    P = P or PARAMS
    D = derive(P)
    G = D["dome"]
    g = P["contact_gap"]
    parts = []
    rh = P["dome_hole_r"]
    tg = P["hub_g_squeezed_t"]
    # ------------------------------------------------------------------ G1 on the dome top (r 49.5-54), G2 under it (r 49.5-62)
    def band_on(r0, r1, d0, d1, n=24, under=False):
        f = G.under if under else G.top
        top = [(r0 + (r1 - r0) * i / n, f(r0 + (r1 - r0) * i / n) + d1) for i in range(n + 1)]
        bot = [(r1 - (r1 - r0) * i / n, f(r1 - (r1 - r0) * i / n) + d0) for i in range(n + 1)]
        return poly_profile(top + bot)
    g1 = band_on(rh, P["hub_flange_r"], g, tg - g)
    g2 = band_on(rh, 61.0, -tg + 2 * g, -g, under=True)
    parts.append(Part("SR-04", "hub-gasket-G1", "G1 hub gasket 1.6 (BP-08) on the dome top, r 49.5-54, drawn squeezed", "lid", "CUT", "silicone sheet 1/16 in",
                      shape=g1.revolve(), density=P["rho_silicone"], asm_step=23, level="skeleton"))
    parts.append(Part("SR-05", "hub-gasket-G2", "G2 nut gasket 1.6 (BP-08) under the dome, r 49.5-61, drawn squeezed", "lid", "CUT", "silicone sheet 1/16 in",
                      shape=g2.revolve(), density=P["rho_silicone"], asm_step=23, level="skeleton"))
    # ------------------------------------------------------------------ hub M-H01
    z_stop = G.top(rh) + tg                                  # flange underside at the hole edge = collar stop
    zt = P["hub_top_z"]
    (s_in, s_out) = P["sleeve_r"]
    r_th = s_out - P["thread"][1]                            # thread root (envelope of the sleeve)
    wr_in, wr_out, wr_slot = P["well_r"]
    wz0, wz1 = P["well_z"]
    rf = P["hub_flange_r"]
    sf = Profile("hub_sleeve_flange").pts([
        (s_in, P["sleeve_z_bot"]), (r_th, P["sleeve_z_bot"]), (r_th, z_stop), (rh, z_stop),
        (rf, G.top(rf) + tg), (rf, G.top(rf) + tg + 1.1), (51.4, G.top(51.4) + tg + 1.1), (49.0, zt), (s_in, zt)])
    sf.nodes[-1] = ((s_in, zt), 3.0, None)                      # R3 round at the turn into the make-up annulus (V4 annulus_round)
    well = Profile("hub_well").pts([(wr_in, wz0), (wr_slot, wz0), (wr_slot, wz1), (wr_out, wz1 + 0.5), (wr_out, zt), (wr_in, zt)])
    # L-slots for the chimney's ears (cut into the well before fusing): vertical entry leg and the 20 deg horizontal leg
    # (no ramp, no leaf spring here: lid engineer)
    cuts = []
    for a in P["lslot_angles"]:
        cuts.append(sector(wr_in - 0.3, wr_in + P["lslot_depth"], wz0 - 0.5, -8.0 + 0.6, a - P["lslot_turn_deg"], 8.0 + 2 * 0.6 + 2.0))
        cuts.append(sector(wr_in - 0.3, wr_in + P["lslot_depth"], -9.45 - 0.6, -8.45 + 0.6, a - P["lslot_turn_deg"] / 2, P["lslot_turn_deg"] + 8.0 + 1.2))
    well_s = cut_all(well.revolve(), cuts)
    ribs = [rot(box(wr_out - 0.3, s_in + 0.3, -P["hub_rib"][1] / 2, P["hub_rib"][1] / 2, P["sleeve_z_bot"] + 1.0, zt - 0.5), 30.0 + 60.0 * i) for i in range(P["hub_rib"][0])]
    lugs = [sector(P["lug_r"][0], P["lug_r"][1], P["lug_z"][0], P["lug_z"][1], a, P["lug_w_deg"]) for a in P["lug_angles"]]
    hub = fuse_all(sf.revolve(), [well_s] + ribs + lugs)
    parts.append(Part("M-H01", "hub", "Hub: flange, sleeve (thread to add), well with 3 L-slots (ramp and leaf springs to add), 6 ribs, 3 drum lugs",
                      "lid", "MJF", "PA12, black", shape=hub, density=P["rho_mjf"], profiles=[sf, well], asm_step=23, asm_dir=(0, 0, -1),
                      level="skeleton", rules=dict(wall=min(wr_out - wr_in, 1.2), hole=0.0)))
    # ------------------------------------------------------------------ clamp nut M-H02: collar in the hole, lip under the dome, 6 posts
    c_in, c_out = P["nut_collar_r"]
    k = 2.0 / 11.25                                          # V4 roof line slope: sleeve end -7.0 to -9.0 at r 56
    under = lambda r: P["sleeve_z_bot"] - (r - c_in) * k     # noqa: E731
    top = lambda r: (G.under(r) - tg - g) if r <= 62.0 else (G.under(r) - 0.3)  # noqa: E731
    r = 56.0
    while top(r) - under(r) > 0.4 and r < 80:
        r += 0.05
    r_tip = r
    n = 30
    pts = [(c_in + (r_tip - c_in) * i / n, under(c_in + (r_tip - c_in) * i / n)) for i in range(n + 1)]
    pts += [(r_tip - (r_tip - rh) * i / n, top(r_tip - (r_tip - rh) * i / n)) for i in range(n + 1)]
    pts += [(c_out, top(rh)), (c_out, z_stop - g), (c_in, z_stop - g)]
    nut_pr = poly_profile(pts, "nut")
    nut = nut_pr.revolve()
    pn, pd, prr, pa0, pcl = P["post"]
    cap_floor = lambda rr: P["cap_cone"][0][1] + (rr - 42.0) * (P["cap_cone"][1][1] - P["cap_cone"][0][1]) / 32.0  # noqa: E731
    posts = [cylinder(pd / 2, cap_floor(prr - pd / 2) + pcl, under(prr) + 0.3, *polar_xy(prr, pa0 + 60.0 * i)) for i in range(pn)]
    nut = fuse_all(nut, posts)
    D["nut_lip_r"] = r_tip
    parts.append(Part("M-H02", "clamp-nut", "Clamp nut: collar r %.1f-%.1f in the dome hole (thread to add), lip under the dome to r %.1f, 6 posts 0.7 clear of the cap" % (c_in, c_out, r_tip),
                      "lid", "MJF", "PA12, black", shape=nut, density=P["rho_mjf"], profiles=[nut_pr], asm_step=23, asm_dir=(0, 0, 1), level="skeleton"))
    # ------------------------------------------------------------------ cartridge
    ci, co = P["chimney_r"]
    hr, hz0, hz1 = P["honey"]
    chim_pr = rect_profile(ci, co, hz0, P["chimney_top_z"], name="chimney")
    chim = chim_pr.revolve()
    bosses, pockets, mags = [], [], []
    for a in P["magnet_angles"]:
        bosses.append(sector(P["chimney_boss_r_in"], ci + 0.3, hz1 + g, P["chimney_boss_top_z"], a, 9.0))
        x, y = polar_xy(P["magnet_r"], a)
        pockets.append(cylinder(P["magnet"][0] / 2 + 0.05, hz1, P["magnet_top_z"] + 0.02, x, y))
        mags.append(cylinder(P["magnet"][0] / 2, P["magnet_top_z"] - P["magnet"][1], P["magnet_top_z"], x, y))
    ears = [sector(co - 0.3, wr_in + P["lslot_depth"] - 0.4, -9.45, -8.45, a, 8.0) for a in P["lslot_angles"]]
    chim = cut_all(fuse_all(chim, bosses + ears), pockets)
    parts.append(Part("M-C03", "chimney", "Chimney: tube r 33.5-35.0, 3 bayonet ears, 3 magnet bosses (pockets open downward, closed by the carbon)",
                      "lid", "MJF", "PA12, black", shape=chim, density=P["rho_mjf"], profiles=[chim_pr], asm_step=26, asm_dir=(0, 0, 1),
                      asm_turn=-P["lslot_turn_deg"], asm_with="cartridge", level="skeleton", rules=dict(wall=co - ci)))
    parts.append(Part("BP-11", "magnets", "3 N42SH magnets 3.18 x 1.59 at r %.2f, %s deg (locked)" % (P["magnet_r"], "/".join("%.0f" % a for a in P["magnet_angles"])),
                      "lid", "BOUGHT", "NdFeB N42SH, 150 C", shape=compound(mags), fixed_mass=0.1, qty=3, asm_step=26, asm_with="cartridge"))
    parts.append(Part("BP-06", "carbon-plug", "Carbon honeycomb plug dia 66 x 20 cored from the 100 x 100 x 20 block", "lid", "BOUGHT", "activated carbon honeycomb",
                      shape=cylinder(hr, hz0, hz1 - g), fixed_mass=P["m_carbon"], asm_step=26, asm_with="cartridge"))
    # cap M-C01 (envelope of the V4 profile with 1.5 walls)
    t = P["cap_t"]
    (r0c, z0c), (r1c, z1c) = P["cap_cone"]
    rl, gap, nrib, wrib, rr0 = P["nozzle"]
    zl = G.under(rl - 0.5) - gap
    rs0, rs1 = P["cap_skirt_r"]
    ct = lambda rr: z0c + (rr - r0c) * (z1c - z0c) / (r1c - r0c)  # noqa: E731
    cap_pr = poly_profile([(co + g, -12.7), (40.0, -12.7), (r0c, z0c), (r1c, z1c), (rl - 0.5, zl), (rl, zl - 0.6), (rl - 0.5, zl - 1.2),
                           (r1c, z1c - t), (rs1, ct(rs1) - t), (rs1, P["cap_skirt_z_bot"]), (rs0, P["cap_skirt_z_bot"]), (rs0, ct(rs0) - t),
                           (r0c, z0c - t), (38.0, z0c - t + 0.2), (co + g, hz0 + 0.6)], "cap")
    cap = cap_pr.revolve()
    ribs = []
    for i in range(nrib):
        a = 15.0 + 360.0 * i / nrib
        r_a, r_b = rr0, rl - 0.55
        env = poly_profile([(r_a, ct(r_a) - 0.2), (r_b, ct(r_b) - 0.2), (r_b, G.under(r_b) - g), (r_a, G.under(r_a) - g)]).revolve()
        ribs.append(env.intersect(rot(box(r_a - 1, r_b + 1, -wrib / 2, wrib / 2, -40, 0), a)))
    cap = fuse_all(cap, ribs)
    D["nozzle_lip_z"] = zl
    parts.append(Part("M-C01", "cartridge-cap", "Cartridge top cap, POM, 2.0 mm nozzle: slot floor, lip r 76, 12 ribs 1.5 on the dome, skirt (O-ring groove, keys, detent to add)",
                      "lid", "CNC_PLASTIC", "POM (acetal), black", shape=cap, density=P["rho_pom"], profiles=[cap_pr], asm_step=28, asm_dir=(0, 0, 1),
                      asm_turn=-P["lslot_turn_deg"], asm_with="cartridge", level="skeleton", rules=dict(wall=t, rib=wrib)))
    fr0, fr1 = P["frame_r"]
    pz0, pz1 = P["pack_z"]
    fr_pr = Profile("frame").pts([(fr0, pz0), (fr1, pz0), (fr1, pz1 - g), (fr0, pz1 - g), (fr0, pz0 + P["frame_flange_t"]),
                                  (P["pack_r"] + g, pz0 + P["frame_flange_t"]), (P["pack_r"] + g, pz0)])
    parts.append(Part("M-C04", "filter-frame", "Filter frame dia 146: wall, bottom flange (combs to add); its lower edge is the G10 face on the basket ledge",
                      "lid", "MJF", "PA12, black", shape=fr_pr.revolve(), density=P["rho_mjf"], profiles=[fr_pr], asm_step=28, asm_with="cartridge",
                      level="skeleton", rules=dict(wall=fr1 - fr0)))
    parts.append(Part("BP-05", "pleat-pack", "Pleat pack dia 138 x 10, 46 pleats at 3.0 mm, folded on M-X02 (envelope)", "lid", "BOUGHT", "filter media (route b)",
                      shape=cylinder(P["pack_r"], pz0 + g, pz1 - g), fixed_mass=P["m_pleats"] + P["m_potting"], asm_step=27, asm_with="cartridge", level="envelope"))
    return parts, D


if __name__ == "__main__":
    parts, D = build()
    for p in parts:
        print("%-7s %-16s valid %s %6.1f g" % (p.pn, p.name, p.shape.isValid(), p.mass()))
    print("nut lip ends at r %.2f; nozzle lip crest z %.2f" % (D["nut_lip_r"], D["nozzle_lip_z"]))
