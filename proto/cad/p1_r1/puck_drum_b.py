"""PanHalo P1 - puck group, Module B lower drum M-FB01 and what sits in it: guard M-F01, guard clamp ring
M-FB04 with the G3 seal, the blower BP-01 on its sponge BP-42, the sensor tab M-E03, the fire thermostat
BP-12 and the exhaust probe BP-04.

Level: SKELETON for the lower drum (foot, wall, deck, hooks, seam lower lip and 30-degree ramp, diffuser
side walls, blower datum ribs, pad ribs, drum-top bosses, tab pocket, grommet hole are in their final
places; nut-slot detail, ribs, powder escape holes, thermostat clip and the G2 spreader option are for the
puck engineer). The guard is REAL. Source: params.py; layout and reasons: DESIGN_NOTES.md section 1.
"""
import os
import sys
from math import cos, radians, sin, sqrt, tan

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from bought import catalog as bc  # noqa: E402
from fits import FIT, M3  # noqa: E402
from lib import Part, Profile, box, compound, cut_all, cylinder, fuse_all, poly_profile, polar_xy, rect_profile, ring, rot, sector  # noqa: E402
from params import PARAMS, derive  # noqa: E402


def blower_keepout(P, D, grow):
    """Square prism round the blower body (body + tolerance + grow per side), deck to the drum top."""
    s, h, tol = P["blower_body"]
    a = s / 2 + tol + grow
    return box(-a, a, -a, a, P["deck_top"] - 1.0, D["blower_z"][1] + 5.0)


def build(P=None):
    P = P or PARAMS
    D = derive(P)
    g = P["contact_gap"]
    R, wt = P["puck_r"], P["drum_wall"]
    ri = R - wt
    z0 = P["drum_z0"]
    dt, du = P["deck_top"], P["deck_z0_outer"]
    rch, zch = P["skirt_chamfer"]
    parts = []
    s, h, tol = P["blower_body"]
    half = s / 2 + tol
    # ------------------------------------------------------------------ lower drum: base (360 deg) to z 20
    z_base = 20.0
    base = Profile("drum_base").pts([(P["deck_hole_r"], P["guard"][2]), (37.0, P["guard"][2]), (37.0, du), (ri, du), (ri, zch), (rch, z0)])
    base.pt(R, z0, 0.25).pt(R, z_base).pt(ri, z_base).pt(ri, dt).pt(P["deck_hole_r"], dt)
    body = base.revolve()
    # closed sector wall (the 240 deg outside the seam arc) up to the drum top's cap band
    a0, a1 = P["seam_arc"]
    closed = sector(ri, R, z_base - 0.5, P["seam_top_z"] - g, (a1 + a0 + 360.0) / 2.0 % 360.0, 360.0 - (a1 - a0))
    # seam sector: outer wall to the lip, the passage floor / lip (1.5 normal) and the 30-degree ramp down to the blower outlet
    k = tan(radians(P["seam_deg"]))
    lo = D["seam_lo"]
    tv = P["seam_lip_t"] / cos(radians(P["seam_deg"]))
    r_in = D["blower_side_r"]
    lip = poly_profile([(R, z_base - 0.5), (R, D["seam_lip_z"]), (r_in, lo(r_in)), (r_in, lo(r_in) - tv), (ri, lo(ri) - tv), (ri, z_base - 0.5)], "lip_ramp")
    lipr = lip.revolve(a1 - a0, a0)
    lipr = lipr.cut(blower_keepout(P, D, P["blower_side_clear"]))
    body = fuse_all(body, [closed, lipr])
    # diffuser side walls (dead side of 120 and 240 deg), deck to the skin underside / cap band
    walls = []
    wl = P["diffuser_wall_t"]
    for ang, side in ((P["diffuser_walls"][0], -1), (P["diffuser_walls"][1], 1)):
        r_w0 = half / abs(sin(radians(ang))) + P["blower_side_clear"]
        top = lambda r: min(D["skin_under"](r) - g, P["seam_top_z"] - g if r > R - P["edge_R"] else 99.0)  # noqa: E731
        pts = [(r_w0, dt - 0.2), (ri + 0.2, dt - 0.2), (ri + 0.2, P["seam_top_z"] - g), (R - P["edge_R"], P["seam_top_z"] - g),
               (R - P["edge_R"], D["skin_under"](R - P["edge_R"]) - g), (r_w0, D["skin_under"](r_w0) - g)]
        pr = poly_profile(pts, "wall")
        w = cq.Solid.extrudeLinear(cq.Wire.makePolygon([V(x, 0, z) for x, z in pts], close=True), [], V(0, side * wl, 0))
        walls.append(rot(w, ang))
    # grommet hole in the 240 wall
    ga, gr, gz = P["grommet_pos"]
    grom = rot(cq.Solid.makeCylinder(3.0, 6.0, V(gr, -3.0, gz), V(0, 1, 0)), ga)
    # blower datum ribs (+x two, +y one) and pad ribs (-y two): class S face 0.3 off the largest body
    rib_face = half + FIT["S"].per_side
    ribs = [box(rib_face, rib_face + 2.0, y - 2.0, y + 2.0, dt - 0.2, 35.0) for y in (-20.0, 20.0)]
    ribs.append(box(15.0 - 2.0, 15.0 + 2.0, rib_face, rib_face + 2.0, dt - 0.2, 35.0))
    pad_face = half + P["blower_side_clear"]
    ribs += [box(x - 2.0, x + 2.0, -pad_face - 2.0, -pad_face, dt - 0.2, 35.0) for x in (-20.0, 20.0)]
    # drum-top screw bosses with a side-entry nut slot 2.0 below the joint
    bosses, boss_cuts = [], []
    od = M3.min_boss_od()
    for ang, rr in P["drum_top_screws"]:
        x, y = polar_xy(rr, ang)
        zj = D["skin_under"](rr) - 3.5
        bosses.append(cylinder(od / 2, dt - 0.2, zj - g, x, y))
        boss_cuts.append(cylinder(M3.clear_hole("MJF") / 2, dt + 1.0, zj + 1.0, x, y))
        slot = box(-M3.nut_pocket_af() / 2, od, -M3.nut_pocket_af() / 2, M3.nut_pocket_af() / 2, zj - 2.0 - M3.nut_pocket_depth(), zj - 2.0)
        boss_cuts.append(rot(slot, ang).translate(V(x, y, 0)))
    # bayonet hooks (class M 0.6 to the lugs)
    (fr0, fr1), (fz0, fz1), (lr0, lr1), lw = P["hook"]
    lr0 += 0.1
    lr1 += 0.1
    hooks = []
    gap_deg = 0.6 / 56.0 * 57.2958
    for a in P["lug_angles"]:
        hooks.append(sector(fr0, fr1, fz0, fz1, a + P["hook_angle_offset"], P["lug_w_deg"] + lw - 2.0))
        hooks.append(sector(lr0, lr1, fz0, du + 0.2, a + P["lug_w_deg"] / 2 + gap_deg + lw / 2, lw))
    body = fuse_all(body, walls + ribs + bosses + hooks)
    # tab pocket on the deck top at 270 and its locating peg
    tr0, tr1 = P["tab_r"]
    pocket = rot(box(tr0 - 0.3, tr1 + 0.3, -4.2, 4.2, dt - P["tab_pocket"], dt + 0.5), P["tab_angle"])
    body = cut_all(body, [pocket, grom] + boss_cuts)
    px, py = polar_xy(P["tab_hole_r"], P["tab_angle"])
    body = fuse_all(body, [cylinder(1.45, dt - P["tab_pocket"] - 0.1, dt - P["tab_pocket"] + 1.6, px, py)])
    parts.append(Part("M-FB01", "lower-drum-B", "Lower drum, Module B: foot (shadow gap), wall, deck with the dia 61 hole, 3 bayonet hooks, seam lower lip and "
                      "30-degree ramp over 120-240 deg, diffuser side walls, blower datum and pad ribs, 5 drum-top bosses, tab pocket, grommet",
                      "puck", "MJF", "PA12, black", shape=body, density=P["rho_mjf"], profiles=[base], level="skeleton", asm_step=30,
                      asm_dir=(0, 0, -1), asm_turn=-P["drum_turn_deg"], asm_with="drum",
                      rules=dict(wall=wt, hole=M3.clear_hole("MJF"), lip=P["seam_lip_t"]),
                      notes="to add: nut-slot detail, powder escape holes under the ramp, thermostat clip on the ramp, detents of the bayonet, "
                            "spigot to the drum top, tongue for the wall tops, ribs"))
    # ------------------------------------------------------------------ guard M-F01 (real: V4 pattern)
    gr_, gz0, gz1, ghd, gp = P["guard"]
    guard = cylinder(gr_, gz0, gz1 - g)
    pts = []
    n = int(gr_ / gp) + 2
    for i in range(-n, n + 1):
        for j in range(-2 * n, 2 * n + 1):
            x = (i + 0.5 * (j % 2)) * gp
            y = j * gp * sqrt(3) / 2
            if (x * x + y * y) ** 0.5 + ghd / 2 < gr_ - 1.2:
                pts.append((x, y))
    holes = cq.Workplane("XY").workplane(offset=gz0 - 0.5).pushPoints(pts).circle(ghd / 2).extrude(gz1 - gz0 + 1).val()
    guard_env = guard
    guard = guard.cut(holes)
    import math
    open_frac = len(pts) * math.pi * ghd ** 2 / 4 / (math.pi * gr_ ** 2)
    D["guard_holes"] = len(pts)
    D["guard_open_under_inlet_mm2"] = sum(math.pi * ghd ** 2 / 4 for (x, y) in pts if (x * x + y * y) ** 0.5 < P["deck_hole_r"] - ghd / 2)
    parts.append(Part("M-F01", "guard", "Fan guard 304 0.5, dia %.1f, %d holes dia %.0f on %.1f hex (%.0f %% open)" % (2 * gr_, len(pts), ghd, gp, 100 * open_frac),
                      "puck", "SHEET", "304 stainless 0.5 mm", shape=guard, envelope=guard_env, density=P["rho_304"], asm_step=30, asm_with="drum",
                      rules=dict(wall=0.5, hole=ghd, web=gp - ghd)))
    # guard clamp ring and G3 sponge on the hub's well rim
    c0, c1 = P["g3_r"]
    parts.append(Part("M-FB04", "guard-clamp-ring", "Guard clamp ring (snaps into the deck; G3 sponge under it bears on the hub's well rim)", "puck", "MJF", "PA12, black",
                      shape=ring(c0, c1, 6.0, gz0 - g), density=P["rho_mjf"], level="skeleton", asm_step=30, asm_with="drum", rules=dict(wall=c1 - c0)))
    parts.append(Part("SR-06", "G3-seal", "G3 fresh/clean seal: silicone sponge ring (BP-42) r %.1f-%.1f, compressed on the hub's well rim" % (c0, c1), "puck", "CUT",
                      "closed-cell silicone sponge", shape=ring(c0, c1, P["hub_top_z"] + g, 6.0 - g), density=P["rho_sponge"], asm_step=30, asm_with="drum"))
    # ------------------------------------------------------------------ blower BP-01 on its sponge
    zb0 = P["blower_z0"]
    bl, info = bc.blower(nominal=True, outlet_end=-1)
    bl_worst, _ = bc.blower(nominal=False)
    rot_deg = P["blower_outlet_side_deg"] - 180.0       # local outlet faces -x
    parts.append(Part("BP-01", "blower", "Blower Same Sky CBM-7530BF-160-540-22, 75.7 x 75.7 x 30, outlet facing %.0f deg (drawn at the -y end of that side; UNCONFIRMED)" % P["blower_outlet_side_deg"],
                      "puck", "BOUGHT", "bought", shape=rot(bl, rot_deg).translate(V(0, 0, zb0)), envelope=rot(bl_worst, rot_deg).translate(V(0, 0, zb0 + g)),
                      fixed_mass=P["m_blower"], asm_step=30, asm_dir=(0, 0, -1), asm_with="drum",
                      unconfirmed=["outlet end and size", "inlet dia and offset", "lead exit", "holes", "mass 80-100 g", "tolerance +-0.5"]))
    # sponge: seal ring round the inlet (Hall cut-out), four corner pads, -y side strips, wall-end strips
    zs0, zs1 = dt + g, zb0 - g
    sr0, sr1 = P["sponge_seal_r"]
    hx, hy = polar_xy(P["tab_hall_r"], P["tab_angle"])
    seal = ring(sr0, sr1, zs0, zs1).cut(box(hx - 1.6, hx + 1.6, hy - 1.6, hy + 1.6, zs0 - 1, zs1 + 1))
    seal = seal.cut(rot(box(sr0 - 1, sr1 + 1, -4.3, 4.3, zs0 - 1, dt + 0.35), P["tab_angle"]))     # thinner over the tab
    pads = [box(sx * 31.0 - 5.0, sx * 31.0 + 5.0, sy * 31.0 - 5.0, sy * 31.0 + 5.0, zs0, zs1) for sx in (-1, 1) for sy in (-1, 1)]
    strips = [box(x - 2.0, x + 2.0, -pad_face + g, -half - g, 16.0, 34.0) for x in (-20.0, 20.0)]
    sponge = compound([seal] + pads + strips)
    parts.append(Part("BP-42", "blower-sponge", "Blower sponge (silicone, closed cell, 3.2 free -> 1.8): seal ring r %.1f-%.1f round the inlet, 4 corner pads, 2 side strips" % (sr0, sr1),
                      "puck", "CUT", "closed-cell silicone sponge 1/8 in", shape=sponge, density=P["rho_sponge"], asm_step=30, asm_with="drum",
                      unconfirmed=["product and compression-force (new bought part)"]))
    # ------------------------------------------------------------------ sensor tab M-E03 (envelope) with the Hall and E3-J1
    tz0 = dt - P["tab_pocket"] + g
    tab = box(tr0, tr1, -4.0, 4.0, tz0, tz0 + 0.8)
    tab = tab.cut(cylinder(1.6, tz0 - 1, tz0 + 2, P["tab_hole_r"], 0.0))
    hall = box(P["tab_hall_r"] - 0.75, P["tab_hall_r"] + 0.75, -0.75, 0.75, tz0 + 0.8, tz0 + 1.2)
    term = box(43.5, 54.0, -3.75, 3.75, tz0 + 0.8, tz0 + 0.8 + 12.0)
    parts.append(Part("M-E03", "sensor-tab", "Sensor tab 8 x 24 x 0.8 at %.0f deg, r %.0f-%.0f: Hall (0.6 mm or less) at r %.2f, E3-J1 terminal r 43.5-54 (envelope)" % (
        P["tab_angle"], tr0, tr1, P["tab_hall_r"]), "board", "PCB", "FR-4 0.8 mm, assembled", shape=rot(compound([tab, hall, term]), P["tab_angle"]),
        fixed_mass=P["m_tab"], level="envelope", asm_step=30, asm_with="drum"))
    # ------------------------------------------------------------------ fire thermostat on the ramp (in the gas), exhaust probe at the seam entry
    ta, tr = P["tstat_pos"][0], P["tstat_pos"][1]
    # worst-case body 20.3 (tangential) x 7.3 (up the ramp) x 3.8 (thickness), lying on the 30-degree ramp; its ends
    # rest on the conical ramp, so its middle stands 0.7 above it (a printed cradle fills that, puck engineer)
    ts = box(-3.65, 3.65, -10.15, 10.15, 0.0, 3.8)
    ts = ts.rotate(V(0, 0, 0), V(0, 1, 0), -P["seam_deg"]).translate(V(tr, 0, lo(tr) + 0.7 + g))
    parts.append(Part("BP-12", "fire-thermostat", "Fire thermostat KSD9700 150 C (worst-case body 20.3 x 7.3 x 3.8) on the ramp at %.0f deg, in the exhaust gas; leads through the grommet at %.0f deg" % (ta, ga),
                      "puck", "BOUGHT", "bought", shape=rot(ts, ta), fixed_mass=P["m_tstat"], asm_step=31, asm_with="drum", unconfirmed=["lead length >= 200 mm"]))
    pa, pr_ = P["probe_pos"]
    zmid = 0.5 * (D["seam_lo"](pr_) + D["seam_up"](pr_))
    bead = bc.probe_bead().rotate(V(0, 0, 0), V(0, 0, 1), 90.0).translate(V(pr_ - 1.5, -2.5, zmid))
    parts.append(Part("BP-04", "exhaust-probe", "Exhaust probe bead (worst 2.0 x 5.0) at the seam entry, %.0f deg r %.1f z %.1f" % (pa, pr_, zmid), "puck", "BOUGHT", "bought",
                      shape=rot(bead, pa), fixed_mass=P["m_probe"], asm_step=31, asm_with="drum"))
    return parts, D


if __name__ == "__main__":
    import time
    t0 = time.time()
    parts, D = build()
    for p in parts:
        print("%-7s %-18s valid %s %6.1f g" % (p.pn, p.name, p.shape.isValid(), p.mass()))
    print("guard holes %d, guard open area under the deck hole %.1f cm2; %.1f s" % (D["guard_holes"], D["guard_open_under_inlet_mm2"] / 100, time.time() - t0))
