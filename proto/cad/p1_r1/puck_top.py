"""PanHalo P1 - puck group T: drum top with the neck M-T01 (one MJF part), plate M-T02, gap pad BP-30,
power board M-E02 (envelope until the board job's STEP arrives), board screws.

Level: SKELETON for M-T01 (crowned skin, R4 cap band, seam roof over 120-240 deg with two struts, neck tube
and its four lugs, crawl-space seal rib, blower corner pads, plate hooks, five counterbored screw bosses);
REAL for the plate. Source: params.py; reasons: DESIGN_NOTES.md section 1.
"""
import os
import sys
from math import cos, radians, sin, tan

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from fits import M3  # noqa: E402
from lib import Part, Profile, box, compound, cut_all, cylinder, fuse_all, poly_profile, polar_xy, rect_profile, ring, rot, sector  # noqa: E402
from params import PARAMS, derive  # noqa: E402


def build(P=None):
    P = P or PARAMS
    D = derive(P)
    g = P["contact_gap"]
    R = P["puck_r"]
    eR = P["edge_R"]
    rs = R - eR
    st, su = D["skin_top"], D["skin_under"]
    nb, no = P["neck_r"]
    parts = []
    # ------------------------------------------------------------------ skin + closed-sector cap band (360) and the neck tube
    zt_top = P["top_edge_z"]
    zc = P["seam_top_z"]
    pr = Profile("drum_top")
    pr.pt(nb, su(nb)).pt(nb, P["neck_top_z"]).pt(no, P["neck_top_z"]).pt(no, st(no)).pt(P["crown_r"], st(P["crown_r"])).pt(rs, zt_top)
    am = radians(45.0)
    pr.arc((rs + eR * cos(am), zc + eR * sin(am)), (R, zc))
    pr.pt(R - 3.0, zc).pt(R - 3.0, su(R - 3.0)).pt(P["crown_r"], su(P["crown_r"]))
    top = pr.revolve()
    # seam roof wedge over the seam arc (passage roof at 30 deg, nose at the passage inner end)
    a0, a1 = P["seam_arc"]
    up = D["seam_up"]
    r_in = P["seam_r_in"]
    roof = poly_profile([(R - 0.02, zc), (r_in, up(r_in)), (r_in, su(r_in) + 0.2), (R - 3.0, su(R - 3.0) + 0.2), (R - 3.0, zc)], "roof").revolve(a1 - a0, a0)
    # struts across the passage (stand on the lower drum's passage floor)
    lo = D["seam_lo"]
    (sa, sw, (sr0, sr1)) = P["struts"]
    env = poly_profile([(sr0, lo(sr0) + g), (sr1, lo(sr1) + g), (sr1, up(sr1) + 0.2), (sr0, up(sr0) + 0.2)], "strut_env").revolve()
    struts = [env.intersect(rot(box(sr0 - 1, sr1 + 1, -sw / 2, sw / 2, 0, 60), a)) for a in sa]
    # neck lugs for the head screws (nut pockets from below)
    la, lr, (lz0, lz1) = P["neck_lugs"]
    lugs = [sector(no - 0.3, lr + 3.0, lz0, lz1, a, 14.0) for a in la]
    # crawl-space seal rib along the blower's -x top edge and round its -x corners (pieces follow the crown)
    rib_pieces = []
    e = 37.0
    xw = -half_wall_x(P)
    segs = [((-e, -e), (-e, e))] + [((x0, sgn * e), (x1, sgn * e)) for sgn in (-1, 1) for (x0, x1) in [(-e, xw)]]
    for (xa, ya), (xb, yb) in segs:
        L = ((xb - xa) ** 2 + (yb - ya) ** 2) ** 0.5
        n = max(1, int(L / 4.0))
        for i in range(n):
            xm = xa + (xb - xa) * (i + 0.5) / n
            ym = ya + (yb - ya) * (i + 0.5) / n
            rm = (xm * xm + ym * ym) ** 0.5
            dx, dy = (xb - xa) / n, (yb - ya) / n
            w = 1.5
            if abs(dx) > abs(dy):
                b = box(xm - abs(dx) / 2 - 0.4, xm + abs(dx) / 2 + 0.4, ym - w / 2, ym + w / 2, D["blower_z"][1] + g, su(rm) + 0.6)
            else:
                b = box(xm - w / 2, xm + w / 2, ym - abs(dy) / 2 - 0.4, ym + abs(dy) / 2 + 0.4, D["blower_z"][1] + g, su(rm) + 0.6)
            rib_pieces.append(b)
    # pads on the blower's top corners
    pads = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx * 34.3, sy * 34.3
            pads.append(cylinder(3.0, D["blower_z"][1] + g, su((x * x + y * y) ** 0.5) + 0.6, x, y))
    # plate hooks (catch the plate's lower chamfer)
    pr_, pt_, pz_ = P["plate"]
    hooks = [rot(box(pr_ + 0.1, pr_ + 1.6, -1.5, 1.5, pz_ + 0.1, su(pr_ + 1.0) + 0.6), a) for a in (0.0, 120.0, 220.0)]
    # counterbored screw bosses
    bosses, cuts = [], []
    od = M3.min_boss_od()
    for ang, rr in P["drum_top_screws"]:
        x, y = polar_xy(rr, ang)
        zj = su(rr) - 3.5
        bosses.append(cylinder(od / 2, zj, su(rr) + 0.6, x, y))
        cuts.append(cylinder(M3.clear_hole("MJF") / 2, zj - 1, st(rr) + 1, x, y))
        cuts.append(cylinder(M3.counterbore()[0] / 2, st(rr) - M3.shcs_head[1] - M3.counterbore()[1], st(rr) + 1, x, y))
    for a in la:
        x, y = polar_xy(lr, a)
        cuts.append(cylinder(M3.clear_hole("MJF") / 2, lz0 - 1, lz1 + 1, x, y))
        cuts.append(M3.nut_pocket_cutter(x, y, lz0 - 0.01, angle=a))
    body = fuse_all(top, [roof] + struts + lugs + rib_pieces + pads + hooks + bosses)
    body = cut_all(body, cuts)
    parts.append(Part("M-T01", "drum-top-neck-B", "Drum top with neck, Module B: crowned skin (z %.1f at the edge, %.1f inside r %.0f), R4 cap band, seam roof 120-240 deg with 2 struts, "
                      "neck tube dia %.0f to z %.1f with 4 lugs (captive nuts), crawl-space seal rib, corner pads, plate hooks, 5 counterbored screw bosses" % (
                          zt_top, P["crown_z"], P["crown_r"], 2 * no, P["neck_top_z"]),
                      "puck", "MJF", "PA12, black", shape=body, density=P["rho_mjf"], profiles=[pr], level="skeleton", asm_step=32, asm_dir=(0, 0, -1),
                      asm_with="drum", rules=dict(wall=P["skin_t"], strut=sw, hole=M3.clear_hole("MJF")),
                      notes="to add: spigot and stop faces to the lower drum, coring of the seam roof, probe clip, wire grommet in the crawl seal, cable slot finish"))
    # ------------------------------------------------------------------ plate M-T02 (real)
    plate = cylinder(pr_, pz_, pz_ + pt_)
    na, nw, nr0 = P["plate_notch"]
    plate = plate.cut(rot(box(nr0, pr_ + 1, -nw / 2, nw / 2, pz_ - 1, pz_ + pt_ + 1), na))
    (ha, hr) = P["plate_holes"]
    hcuts = []
    for a in ha:
        x, y = polar_xy(hr, a)
        hcuts.append(cylinder(M3.clear_hole("CNC_METAL") / 2, pz_ - 1, pz_ + pt_ + 1, x, y))
        hcuts.append(cq.Solid.makeCone(3.45 + 0.05, 1.7, 1.75 + 0.05, V(x, y, pz_ - 0.05), V(0, 0, 1)))   # 90-deg countersink dia 6.9
    plate = cut_all(plate, hcuts)
    cham = Profile("cham").pts([(pr_ - 0.6, pz_ - 0.1), (pr_ + 0.1, pz_ - 0.1), (pr_ + 0.1, pz_ + 0.7)]).revolve()
    plate = plate.cut(cham)
    parts.append(Part("M-T02", "plate", "Plate 6061 dia %.0f x %.1f on the blower's top face: 3 holes dia 3.4 countersunk from below at r %.0f (M3 x 10 countersunk screws up through the board), wire notch at %.0f deg, 0.6 chamfer for the hooks" % (
        2 * pr_, pt_, hr, na), "puck", "CNC_METAL", "aluminium 6061-T6, anodised if offered", shape=plate, density=P["rho_al6061"], asm_step=31, asm_with="drum",
        rules=dict(wall=pt_, hole=M3.clear_hole("CNC_METAL"))))
    gp0, gp1 = P["gap_pad_t"]
    pad = cylinder(P["pb_r"], pz_ + pt_ + g, P["pb_z0"] - g)
    pad = pad.cut(rot(box(P["pb_notch"][2], 40, -P["pb_notch"][1] / 2, P["pb_notch"][1] / 2, pz_, P["pb_z0"] + 1), P["pb_notch"][0]))
    pad = cut_all(pad, [cylinder(2.0, pz_, P["pb_z0"] + 1, *polar_xy(P["pb_holes"][1], a)) for a in P["pb_holes"][0]])
    parts.append(Part("BP-30", "gap-pad", "Gap pad 0.5 (squeezed 0.4), cut to the board's outline: insulates and carries the board over the whole plate", "puck", "CUT",
                      "insulating thermal pad, 150 C or more", shape=pad, density=P["rho_gap_pad"], asm_step=33, asm_with="drum"))
    # ------------------------------------------------------------------ power board M-E02 (envelope: outline, holes, notch, parts cylinder)
    pz0 = P["pb_z0"]
    pbr = P["pb_r"]
    board = cylinder(pbr, pz0, pz0 + P["pb_t"])
    na, nw, nr0 = P["pb_notch"]
    board = board.cut(rot(box(nr0, pbr + 1, -nw / 2, nw / 2, pz0 - 1, pz0 + 3), na))
    (ha, hr, hd) = P["pb_holes"]
    board = cut_all(board, [cylinder(hd / 2, pz0 - 1, pz0 + 3, *polar_xy(hr, a)) for a in ha])
    zt = pz0 + P["pb_t"]
    zp = D["pb_parts_top"]
    env = cylinder(P["pb_envelope_r"], zt + g, zp)
    env = env.cut(rot(box(nr0 - 0.5, 30, -nw / 2 - 0.5, nw / 2 + 0.5, zt - 1, zp + 1), na))      # keep the notch column clear for the wires
    env = cut_all(env, [cylinder(4.0, zt - 1, zp + 1, *polar_xy(hr, a)) for a in ha])            # key access above each screw
    parts.append(Part("M-E02", "power-board", "Power board dia 50 x 1.6 (envelope): wire notch at 270, 3 holes r 21; parts cylinder r %.1f to z %.1f" % (P["pb_envelope_r"], zp),
                      "board", "PCB", "FR-4 TG155+, assembled", shape=compound([board, env]), envelope=compound([board, env]), fixed_mass=P["m_power_board"],
                      level="envelope", asm_step=33, asm_with="drum"))
    screws = []
    pz_ = P["plate"][2]
    for a in ha:
        x, y = polar_xy(hr, a)
        screws += [M3.csk(10.0, x, y, pz_ + M3.csk_head[1] + 0.02), M3.washer_solid(x, y, zt + g), M3.nut_solid(x, y, zt + M3.washer[2] + 2 * g, nylock=True)]
    parts.append(Part("BP-17", "power-board-screws", "3 x M3 x 10 countersunk (ISO 10642) up from the plate's underside (flush), nylon washer and nylock on the board",
                      "puck", "BOUGHT", "A2 stainless, nylon washers", shape=compound(screws), fixed_mass=3 * (M3.mass("shcs", 8.0) + M3.mass("nylock") + 0.03),
                      qty=3, asm_step=33, asm_with="drum"))
    return parts, D


def half_wall_x(P):
    """x of the diffuser side walls' inner end on the blower's +-y sides (where the crawl seal rib ends)."""
    s, h, tol = P["blower_body"]
    a = P["diffuser_walls"][0]
    half = s / 2 + tol
    return abs(half / tan(radians(a))) - 1.0


if __name__ == "__main__":
    import time
    t0 = time.time()
    parts, D = build()
    for p in parts:
        print("%-7s %-18s valid %s %6.1f g" % (p.pn, p.name, p.shape.isValid(), p.mass()))
    print("%.1f s" % (time.time() - t0))
