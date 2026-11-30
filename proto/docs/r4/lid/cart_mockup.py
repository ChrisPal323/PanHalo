"""Round r4, cartridge definition (Revision B, closed): mock-up of the printed frame M-C10 (and top grid M-C11, lip G11) against the r3 cap,
nut, basket and glass. Prints every clearance and overlap, the flow areas it touches and the mass; writes
cart_numbers.json and the section picture cart_section.png.  Run:  python3 proto/docs/r4/lid/cart_mockup.py
Frame of reference: the lid's (r from the axis, z up, z = 0 glass outer surface at r 46), cap locked. Angles: the cap's own.
"""
import json
import os
import sys
from math import pi, sqrt, cos, sin, radians

HERE = os.path.dirname(os.path.abspath(__file__))
CAD = os.path.abspath(os.path.join(HERE, "..", "..", "..", "cad", "p1"))
sys.path.insert(0, CAD)
sys.path.insert(0, os.path.join(CAD, "review"))

import cadquery as cq  # noqa: E402
from lib import Part, box, cylinder, cut_all, fuse_all, poly_profile, rect_profile, rot  # noqa: E402
from params import P  # noqa: E402

# ------------------------------------------------------------------ the definition's numbers (R4_cartridge.md 10.2)
C = dict(                                                   # Revision B (closed), R4_cartridge.md 10.2
    ring_r=(67.2, 68.4), ring_z=(-31.0, -21.4),
    flange_r=72.5, flange_z=(-31.0, -29.5),                 # no tell-tale rim in Rev B: the fingernail slot under the skirt is 2.5 high
    rib_up=(69.0, -22.8, -21.8), rib_lo=(69.0, -24.7, -23.7),   # (outer r, z0, z1): the lip's groove is between them; upper rib top 0.4 under the ring top
    lip=(68.4, 71.6, 0.8),                                  # lip washer G11 mounted (stretched 2 %), relaxed: inner r, outer r, thickness
    pack_r=67.0, pack_z=(-31.0, -21.0), pleats=45, pitch=3.0, pot_w=2.5,
    pot_bead=((-29.6, -28.4), (-24.2, -23.0), 0.6),        # two beads on the ring's bore that lock the potting: z ranges, height
    spoke_w=2.0, spoke_w_out=8.0, spoke_ang=(0.0, 120.0, 240.0), spoke_gap_cap=1.0, spoke_under_in=-20.25,
    web_r=(64.5, 67.25), web_w=8.0,
    cup_r=(32.25, 33.25), cup_z=(-13.75, 4.95), floor_t=1.0, cup_chamfer=0.6,
    grid_rings=((10.0, 11.2), (21.0, 22.2)), grid_bar_w=1.2, grid_bar_ang=(60.0, 180.0, 300.0),
    top_t=1.2, top_tab=(5.0, 33.0), top_notch=(5.6, 1.2), top_ang=(60.0, 180.0, 300.0),
    tab_r=(67.0, 69.5), tab_len=14.0, tab_z=-35.3, tab_ang=(90.0, 270.0), hook=(65.5, -35.3, -33.3),
    carbon_r=32.0, scrim_t=0.5,                           # closing disc each face: 40-mesh stainless cloth 0.5
)
RHO_PA12 = P["rho"]["PA12"]


def cap_under(r):
    """Underside of the cap's body (r3 profile): (67.6,-18.22) - (42,-14.7) - (38,-14.5) - (35.25,-13.75)."""
    pts = [(35.25, -13.75), (38.0, -14.5), (42.0, -14.7), (67.6, -18.22)]
    for (r0, z0), (r1, z1) in zip(pts, pts[1:]):
        if r0 <= r <= r1:
            return z0 + (z1 - z0) * (r - r0) / (r1 - r0)
    return -13.75 if r < 35.25 else -21.0


def ring_profile():
    r0, r1 = C["ring_r"]
    z0, z1 = C["ring_z"]
    fr, (fz0, fz1) = C["flange_r"], C["flange_z"]
    ru, ruz0, ruz1 = C["rib_up"]
    rl, rlz0, rlz1 = C["rib_lo"]
    return [(r0, z0), (fr, z0), (fr, fz1), (r1, fz1), (r1, rlz0), (rl, rlz0), (rl, rlz1), (r1, rlz1),
            (r1, ruz0), (ru, ruz0), (ru, ruz1), (r1, ruz1), (r1, z1), (r0, z1)]


def spoke_side():
    """(r, z) outline of one spoke: 1.0 under the cap's underside, on the pleat tips outboard, lifted at the cup."""
    g = C["spoke_gap_cap"]
    c1 = C["cup_r"][1]
    top = [(29.5, -13.75), (c1, -13.75), (c1, -13.75 - g), (35.25, -13.75 - g), (38.0, -14.5 - g), (42.0, -14.7 - g),
           (66.6, cap_under(66.6) - g)]
    zi = C["spoke_under_in"]
    bot = [(66.6, -21.0), (45.0, -21.0), (45.0, zi), (c1, zi), (c1, -18.75), (29.5, -13.75 - 0.01)]
    return top + bot


def build_frame():
    ring = poly_profile(ring_profile(), "M-C10 ring").revolve()
    adds = []
    # no comb bars: the pack enters from the flange side (the spokes would trap it otherwise); two beads lock the potting ring
    (b0, b1), (b2, b3), bh = C["pot_bead"]
    r0 = C["ring_r"][0]
    adds += [poly_profile([(r0 + 0.05, z0), (r0 - bh, z0 + bh), (r0 - bh, z1 - bh), (r0 + 0.05, z1)], "bead").revolve() for z0, z1 in ((b0, b1), (b2, b3))]
    n_slots = 0
    # spokes: side outline revolved, cut to the plan shape (2.0 wide, widening to 5.0 at the web)
    side = poly_profile(spoke_side(), "spoke side").revolve()
    w, wo = C["spoke_w"], C["spoke_w_out"]
    plan = cq.Workplane("XY").polyline([(0, -w / 2), (50, -w / 2), (64.5, -wo / 2), (66.6, -wo / 2), (66.6, wo / 2), (64.5, wo / 2),
                                        (50, w / 2), (0, w / 2)]).close().extrude(40).translate((0, 0, -35)).val()
    spoke = side.intersect(plan)
    # web: top at the pack top inside r 66.6, level with the ring top (-21.4) outside it (the cap's wall is at r 67.6)
    ww = C["web_w"]
    web = box(C["web_r"][0], 66.6, -ww / 2, ww / 2, C["pack_z"][0], C["pack_z"][1]).fuse(
        box(66.6, C["web_r"][1], -ww / 2, ww / 2, C["pack_z"][0], C["ring_z"][1]))
    for a in C["spoke_ang"]:
        adds += [rot(spoke, a), rot(web, a)]
    # cup: wall, floor grid (rings, three bars continuing the spokes, three more bars)
    c0, c1 = C["cup_r"]
    cz0, cz1 = C["cup_z"]
    ft = C["floor_t"]
    ch = C["cup_chamfer"]
    cup = poly_profile([(c0, cz0), (c1, cz0), (c1, cz1 - ch), (c1 - ch, cz1), (c0, cz1)], "cup").revolve()
    nw, nd = C["top_notch"]
    cup = cut_all(cup, [rot(box(c0 - 0.5, c1 + 0.5, -nw / 2, nw / 2, cz1 - nd, cz1 + 0.5), a) for a in C["top_ang"]])
    adds.append(cup)
    for g0, g1 in C["grid_rings"]:
        adds.append(rect_profile(g0, g1, cz0, cz0 + ft).revolve())
    adds.append(cylinder(4.0, cz0, cz0 + ft))
    for a in C["spoke_ang"]:
        adds.append(rot(box(0, c0 + 0.2, -w / 2, w / 2, cz0, cz0 + ft), a))
    for a in C["grid_bar_ang"]:
        adds.append(rot(box(0, c0 + 0.2, -C["grid_bar_w"] / 2, C["grid_bar_w"] / 2, cz0, cz0 + ft), a))
    # two finger tabs under the flange (toward the cook when the lid lies upside down)
    t0, t1 = C["tab_r"]
    for a in C["tab_ang"]:
        adds.append(rot(box(t0, t1, -C["tab_len"] / 2, C["tab_len"] / 2, C["tab_z"], C["flange_z"][0] + 0.2), a))
        hr, hz0, hz1 = C["hook"]
        adds.append(rot(box(hr, t0 + 0.2, -C["tab_len"] / 2, C["tab_len"] / 2, hz0, hz1), a))
    body = fuse_all(ring, adds)
    return body, n_slots


def build_top_grid():
    c0 = C["cup_r"][0]
    z1 = C["cup_z"][1]
    z0 = z1 - C["top_t"]
    parts = [rect_profile(c0 - 1.85, c0 - 0.25, z0, z1).revolve(), rect_profile(15.0, 16.2, z0, z1).revolve(), cylinder(4.0, z0, z1)]
    tw, tr = C["top_tab"]
    for a in C["top_ang"]:
        parts.append(rot(box(c0 - 1.0, tr, -tw / 2, tw / 2, z0, z1), a))
        parts.append(rot(box(0, c0 - 0.5, -0.75, 0.75, z0, z1), a + 60.0))
    return fuse_all(parts[0], parts[1:])


def draw_2d(path):
    """Clear 2-D section (r, z) through a spoke: r3 cap and basket in grey, the cartridge in colour."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon
    cap = [(33.75, -13.75), (33.75, 8.25), (35.25, 8.25), (35.25, -12.7), (40.0, -12.7), (42.0, -13.5), (68.8, -17.19), (68.8, -20.4),
           (71.2, -20.4), (71.2, -21.4), (75.5, -21.4), (75.5, -22.2), (73.0, -22.2), (73.0, -27.0), (70.85, -27.0), (70.85, -21.4),
           (69.2, -21.4), (69.2, -21.0), (67.6, -21.0), (67.6, -18.22), (42.0, -14.7), (38.0, -14.5), (35.25, -13.75)]
    stop = [(29.6, 5.75), (33.75, 5.75), (33.75, 8.25), (29.6, 8.25)]
    ri, t = P["bk_r_in"], P["bk_t"]
    rl, zl = P["bk_ledge"]
    ft = lambda r: P["bk_flange_top_z"] - P["bk_flange_slope"] * (r - 50.0) / 24.0   # noqa
    bk = [(ri, P["bk_top_z"]), (ri + t, P["bk_top_z"]), (ri + t, ft(ri + t) - t), (50.0, ft(50) - t), (41.0, -43.0), (20.0, -43.0), (20.0, -42.0),
          (40.6, -42.0), (49.4, ft(49.4)), (ri, ft(ri)), (ri, zl - 1.0), (rl, zl - 1.0), (rl, zl), (ri, zl)]
    fig, ax = plt.subplots(figsize=(16, 9.5))
    def poly(pts, fc, ec="k", lw=0.6, z=2, alpha=1.0):   # noqa
        ax.add_patch(Polygon(pts, closed=True, fc=fc, ec=ec, lw=lw, zorder=z, alpha=alpha))
    poly(cap, "#b9bcc2")
    poly(stop, "#8d9096")
    poly(bk, "#d9dbe0")
    ax.add_patch(plt.Circle((P["cord_groove"][1] / 2 + 1.0, P["cord_groove"][2]), 1.0, fc="#c0392b", ec="k", lw=0.5, zorder=3))
    pr, (pz0, pz1) = C["pack_r"], C["pack_z"]
    poly([(20, pz0), (pr - C["pot_w"], pz0), (pr - C["pot_w"], pz1), (20, pz1)], "#f4efd9", z=1)
    poly([(pr - C["pot_w"], pz0), (pr, pz0), (pr, pz1), (pr - C["pot_w"], pz1)], "#e8d9a0", z=1)
    poly(ring_profile(), "#2f6fb5")
    poly(spoke_side(), "#5b9bd5", z=3)
    c0, c1 = C["cup_r"]
    cz0, cz1 = C["cup_z"]
    poly([(c0, cz0), (c1, cz0), (c1, cz1), (c0, cz1)], "#2f6fb5", z=4)
    poly([(20, cz0), (c0, cz0), (c0, cz0 + C["floor_t"]), (20, cz0 + C["floor_t"])], "#2f6fb5", z=4, alpha=0.6)
    poly([(20, cz1 - C["top_t"]), (c0 - 0.25, cz1 - C["top_t"]), (c0 - 0.25, cz1), (20, cz1)], "#e67e22", z=4, alpha=0.8)
    zc0 = cz0 + C["floor_t"] + C["scrim_t"]
    poly([(20, zc0), (C["carbon_r"], zc0), (C["carbon_r"], zc0 + 15.5), (20, zc0 + 15.5)], "#444444", z=1)
    lz = C["rib_lo"][2]
    poly([(C["lip"][0], lz), (C["lip"][1], lz), (C["lip"][1], lz + 0.8), (C["lip"][0], lz + 0.8)], "#e74c3c", z=5, alpha=0.30)
    # the lip as it lies in the bore (folded down over the lower rib's corner; tip from cart_calc.py, cold nominal, on the ledge)
    hx, hz = C["rib_lo"][0], lz
    L = C["lip"][1] - hx
    from math import acos as _ac
    th = _ac((70.85 - 0.8 * 0.9 - hx) / L)
    tip = (hx + L * cos(th), hz - L * sin(th))
    ax.plot([C["lip"][0], hx, tip[0]], [hz + 0.4, hz + 0.4, tip[1] + 0.4], color="#c0392b", lw=3.2, zorder=6, solid_capstyle="round")
    (t0, t1) = C["tab_r"]
    hr, hz0, hz1 = C["hook"]
    poly([(t0, C["tab_z"]), (t1, C["tab_z"]), (t1, -31.0), (t0, -31.0)], "#2f6fb5", z=3, alpha=0.5)
    poly([(hr, hz0), (t0, hz0), (t0, hz1), (hr, hz1)], "#2f6fb5", z=3, alpha=0.5)
    notes = [((52, -11.0), "cap M-C01 (r3, unchanged)"), ((62, -40.5), "basket M-K01 (r3, unchanged)"),
             ((40, -26.0), "pleat pack dia 134 x 10, 45 pleats"), ((62.3, -29.0), "potting\nring"), ((22, -4.0), "carbon: honeycomb dia 64 x 15.5"),
             ((22, 6.3), "top grid M-C11"), ((50, -19.3), "spoke (3), 1.0 under the cap"), ((74.3, -19.3), "lip G11, stretched on\n(red: folded in the bore;\npale: as fitted)"),
             ((75.3, -29.5), "flange on the\nbasket's ledge;\nfingernail slot 2.5"), ((57.0, -34.6), "tab with hook (2)"), ((22, -13.3), "floor grid"),
             ((36.5, -9.0), "cup wall,\n0.5 gap,\nno seal"), ((36.0, -19.8), "spoke 5.5 deep at the cup")]
    for (x, y), s_ in notes:
        ax.text(x, y, s_, fontsize=9, zorder=9)
    ax.annotate("up stop 0.4", (67.8, -21.2), (58, -23.2), fontsize=8, arrowprops=dict(arrowstyle="->", lw=0.6), zorder=9)
    ax.annotate("0.8 to the plug stop", (31.5, 5.4), (37.5, 3.0), fontsize=8, arrowprops=dict(arrowstyle="->", lw=0.6), zorder=9)
    ax.annotate("entry 7.25 high", (33.3, -17.5), (24, -18.5), fontsize=8, arrowprops=dict(arrowstyle="->", lw=0.6), zorder=9)
    ax.set_xlim(19, 82)
    ax.set_ylim(-45, 10)
    ax.set_aspect("equal")
    ax.set_xlabel("r from the lid's axis, mm")
    ax.set_ylabel("z, mm (0 = glass outer surface at r 46)")
    ax.set_title("r4 replacement cartridge: section through a spoke. Blue: printed frame M-C10. Grey: the r3 cap and basket.")
    ax.grid(True, lw=0.2, alpha=0.5)
    fig.tight_layout()
    fig.savefig(path, dpi=110)
    plt.close(fig)


def shell_block(body, r, z0, z1):
    """Area of the body that stands in the cylinder of radius r between z0 and z1 (mm2)."""
    sh = rect_profile(r - 0.05, r + 0.05, z0, z1).revolve()
    return body.intersect(sh).Volume() / 0.1


def main():
    N = {}
    draw_2d(os.path.join(HERE, "cart_section_2d.png"))
    print("2-D section written: cart_section_2d.png")
    if "--draw" in sys.argv:
        return
    frame, n_slots = build_frame()
    top = build_top_grid()
    assert frame.isValid() and len(frame.Solids()) == 1, "frame is not one valid body (%d solids)" % len(frame.Solids())
    assert top.isValid() and len(top.Solids()) == 1
    N["frame_volume_cm3"] = frame.Volume() / 1000
    N["frame_mass_g"] = frame.Volume() / 1000 * RHO_PA12
    N["top_grid_mass_g"] = top.Volume() / 1000 * RHO_PA12
    N["comb_slots_per_bar"] = n_slots
    bb = frame.BoundingBox()
    N["frame_bbox"] = [round(v, 2) for v in (bb.xmin, bb.xmax, bb.ymin, bb.ymax, bb.zmin, bb.zmax)]
    print("frame M-C10: one solid, valid; volume %.2f cm3, mass %.1f g; top grid M-C11 %.2f g" % (
        N["frame_volume_cm3"], N["frame_mass_g"], N["top_grid_mass_g"]))

    # ---------------- flow areas
    c0, c1 = C["cup_r"]
    zt, zb = C["cup_z"][0], C["pack_z"][1]
    r3_entry = 2 * pi * 33.0 * (zt - zb) / 100
    for nm, r in (("entry_outside_cup", c1 + 0.06), ("entry_inside_cup", c0 - 0.06)):
        gross = 2 * pi * r * (zt - zb)
        blk = shell_block(frame, r, zb, zt)
        N[nm + "_cm2"] = (gross - blk) / 100
        N[nm + "_blocked_cm2"] = blk / 100
        print("plenum entry %-18s r %.2f: gross %.2f, blocked by the spokes %.3f, net %.2f cm2 (r3 %.2f: %+.1f %%)" % (
            nm, r, gross / 100, blk / 100, (gross - blk) / 100, r3_entry, ((gross - blk) / 100 / r3_entry - 1) * 100))
    N["r3_entry_cm2"] = r3_entry
    face = pi * c0 ** 2
    grid = frame.intersect(cylinder(c0, C["cup_z"][0], C["cup_z"][0] + C["floor_t"])).Volume() / C["floor_t"]
    tgrid = top.intersect(cylinder(c0, 0, 10)).Volume() / C["top_t"]
    N["carbon_face_cm2"] = face / 100
    N["floor_grid_open_cm2"] = (face - grid) / 100
    N["top_grid_open_cm2"] = (face - tgrid) / 100
    print("carbon face (cup bore) %.2f cm2 (r3 33.65: %+.1f %%); floor grid open %.2f cm2; top grid open %.2f cm2" % (
        face / 100, (face / 100 / 33.65 - 1) * 100, N["floor_grid_open_cm2"], N["top_grid_open_cm2"]))
    # pack: open face inside the potting ring, less the comb bars and the spokes' feet lying on it
    ro = C["pack_r"] - C["pot_w"]
    open_face = pi * ro ** 2
    slant = sqrt((C["pitch"] / 2) ** 2 + 10.0 ** 2)
    fac = 2 * slant / C["pitch"]
    N["pack_open_face_cm2"] = open_face / 100
    N["pack_media_open_cm2"] = open_face * fac / 100
    N["pack_media_gross_cm2"] = pi * C["pack_r"] ** 2 * fac / 100
    N["strip_len_mm"] = C["pleats"] * 2 * slant + 10
    r3_open = pi * (69.0 - C["pot_w"]) ** 2
    N["pack_open_face_r3_cm2"] = r3_open / 100
    print("pack dia %.1f: open face (inside a %.1f potting ring) %.1f cm2 (r3 dia 138 like for like %.1f: %+.1f %%); media open %.0f cm2, gross %.0f cm2; "
          "strip %.0f mm for %d pleats" % (2 * C["pack_r"], C["pot_w"], open_face / 100, r3_open / 100, (open_face / r3_open - 1) * 100,
                                          N["pack_media_open_cm2"], N["pack_media_gross_cm2"], N["strip_len_mm"], C["pleats"]))
    carbon_h = (C["cup_z"][1] - C["top_t"] - C["scrim_t"]) - (C["cup_z"][0] + C["floor_t"] + C["scrim_t"])
    N["carbon_h_mm"] = carbon_h
    N["carbon_vol_cm3"] = pi * C["carbon_r"] ** 2 * carbon_h / 1000
    print("carbon stack: dia %.0f x %.2f mm = %.1f cm3 (r3 plug dia 66 x 19.5 = %.1f cm3: %+.0f %%)" % (
        2 * C["carbon_r"], carbon_h, N["carbon_vol_cm3"], pi * 33 ** 2 * 19.5 / 1000, (N["carbon_vol_cm3"] / (pi * 33 ** 2 * 19.5 / 1000) - 1) * 100))

    # ---------------- against the r3 parts
    import assembly
    parts, D, _ = assembly.build(verbose=False, only=["lid_glass", "lid_hub_nut", "lid_cartridge", "lid_basket"])
    by = {}
    for p in parts:
        by.setdefault(p.pn, p)
    rd = P["nut_rot"]
    fr = rot(frame, rd)
    tp = rot(top, rd)
    pack = rot(rect_profile(0.0, C["pack_r"], C["pack_z"][0], C["pack_z"][1]).revolve(), rd)
    carbon = cylinder(C["carbon_r"], C["cup_z"][0] + C["floor_t"] + C["scrim_t"], C["cup_z"][0] + C["floor_t"] + C["scrim_t"] + carbon_h)
    lip = rect_profile(C["lip"][0] + 0.02, C["lip"][1], C["rib_lo"][2] + 0.01, C["rib_lo"][2] + 0.01 + C["lip"][2]).revolve()
    N["clear"] = {}
    print("\nclearances of the frame M-C10 (+ top grid) to the r3 parts (smallest distance, mm; overlap volume, mm3):")
    for pn in ("M-C01", "M-K01", "BP-28", "M-H02", "M-H01", "M-D01", "M-C02", "S5"):
        if pn not in by:
            continue
        o = by[pn].shape
        d = min(fr.distance(o), tp.distance(o))
        ov = fr.intersect(o).Volume() + tp.intersect(o).Volume()
        N["clear"][pn] = dict(name=by[pn].name, dist=round(d, 3), overlap_mm3=round(ov, 3))
        print("  %-6s %-14s distance %6.3f   overlap %8.3f" % (pn, by[pn].name, d, ov))
    cap = by["M-C01"].shape
    bk = by["M-K01"].shape
    # named gaps, measured on the model where a solid is there, else from the r3 profile
    named = {}
    wo = C["spoke_w_out"]
    sp_only = rot(poly_profile(spoke_side(), "s").revolve().intersect(box(0, 80, -wo / 2, wo / 2, -40, 10)), rd)
    named["spokes to the cap (smallest)"] = sp_only.distance(cap)
    named["ring top to the cap's roof z -21.0 (the up stop)"] = -21.0 - C["ring_z"][1]
    named["upper rib to the skirt bore r 70.85"] = 70.85 - C["rib_up"][0]
    named["ring wall to the skirt bore"] = 70.85 - C["ring_r"][1]
    named["fingernail slot: flange top to the skirt's bottom z -27.0"] = -27.0 - C["flange_z"][1]
    named["upper rib top under the outer roof z -21.4 (cartridge on the ledge)"] = -21.4 - C["rib_up"][2] - 0.05
    named["flange to the basket bore r 73.65"] = P["bk_r_in"] - C["flange_r"]
    named["flange overlap on the basket's ledge (r 71.0)"] = C["flange_r"] - P["bk_ledge"][0]
    named["flange underside above the ledge top"] = C["flange_z"][0] - P["bk_ledge"][1]
    named["cup to the chimney bore r 33.75"] = P["chim_r"][0] - C["cup_r"][1]
    named["cup top to the plug stops z 5.75"] = P["mag_boss"][3][0] - C["cup_z"][1]
    tabs = rot(rot(box(C["tab_r"][0], C["tab_r"][1], -C["tab_len"] / 2, C["tab_len"] / 2, C["tab_z"], -31.0), C["tab_ang"][0]), rd)
    named["finger tab to the basket (smallest)"] = tabs.distance(bk)
    named["finger tab corner to the ledge lip r 71.0 (radial)"] = P["bk_ledge"][0] - sqrt(C["tab_r"][1] ** 2 + (C["tab_len"] / 2) ** 2)
    named["finger tab underside above the basket's flange (vertical, at the tab's outer face)"] = C["tab_z"] - (P["bk_flange_top_z"] - P["bk_flange_slope"] * (C["tab_r"][1] - 50.0) / 24.0)
    named["upper rib top to the cap's roof z -21.0"] = -21.0 - C["rib_up"][2]
    named["lip G11 mounted, relaxed: overlap with the skirt bore (interference, radial)"] = C["lip"][1] - 70.85
    hooks = rot(rot(box(C["hook"][0], C["tab_r"][0] + 0.2, -C["tab_len"] / 2, C["tab_len"] / 2, C["hook"][1], C["hook"][2]), C["tab_ang"][0]), rd)
    named["hook lip to the basket (smallest)"] = hooks.distance(bk)
    named["fingernail room over the hook lip (to the pack's dirty face z -31.0)"] = -31.0 - C["hook"][2]
    for k, v in named.items():
        print("  %-66s %6.2f" % (k, v))
    N["named"] = {k: round(v, 3) for k, v in named.items()}
    json.dump(N, open(os.path.join(HERE, "cart_numbers.json"), "w"), indent=1)

    # ---------------- picture: section through a spoke (y = 0 of the cap's frame turned by nut_rot)
    if "--shaded" not in sys.argv:
        return
    try:
        import r4_tools as T
        mine = [Part("M-C10", "cartridge-frame", "printed frame", "lid", "MJF", "PA12", shape=rot(fr, -rd), density=RHO_PA12),
                Part("M-C11", "top-grid", "top grid", "lid", "MJF", "PA12", shape=rot(tp, -rd), density=RHO_PA12),
                Part("BP-05", "pleat-pack", "pack", "lid", "BOUGHT", "media", shape=rot(pack, -rd).cut(rot(fr, -rd)), density=0.1),
                Part("BP-06", "carbon", "carbon", "lid", "BOUGHT", "activated-carbon honeycomb", shape=carbon, density=0.4),
                Part("G11", "lip", "lip washer", "lid", "CUT", "silicone rubber", shape=lip, density=1.15)]
        others = [Part(p.pn, p.name, p.desc if hasattr(p, "desc") else p.name, "lid", getattr(p, "process", "CNC_AL"), getattr(p, "material", ""),
                       shape=rot(p.shape, -rd), density=1.0) for p in parts if p.pn in ("M-C01", "M-K01", "BP-28", "M-H02", "M-H01", "M-D01", "S5", "M-C02")]
        T.picture(T.section_items(mine + others, cut_y=0.0), os.path.join(HERE, "cart_section.png"), 0, -90,
                  "r4 cartridge mock-up, shaded CAD section through a spoke (frame M-C10 in the r3 cap and basket)",
                  centre=(38, 0, -14), half_w=44, aspect=0.6, size=(15, 9))
        T.picture(T.items(mine[:2]), os.path.join(HERE, "cart_frame_top.png"), 35, -60, "frame M-C10 with top grid M-C11, from above")
        T.picture(T.items(mine[:1]), os.path.join(HERE, "cart_frame_below.png"), -35, -60, "frame M-C10 from below (the side the cook sees)", below=True)
        print("pictures written")
    except Exception as e:  # noqa
        print("picture failed:", repr(e))


if __name__ == "__main__":
    main()
