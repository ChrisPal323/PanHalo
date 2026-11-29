#!/usr/bin/env python3
"""Section sketches of the P1 lower lid (revision 3), drawn from the numbers of P1_r2_lid_checks.py.

Run:  python3 P1_r2_lid_figs.py      writes fig/P1_r2_lid_section.svg, fig/P1_r2_rim_detail.svg, fig/P1_r2_hub_nozzle_detail.svg
      (the glass dome drawing is made by P1_glass_dome_drawing.py)
Half-sections in the CAD frame (r to the right, z up, mm), 3.0 mm glass, every part at its nominal place, cartridge locked.
Set the environment variable P1_PREVIEW to a folder to get PNG previews as well.
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["svg.fonttype"] = "none"
matplotlib.rcParams["font.family"] = "DejaVu Sans"
import matplotlib.pyplot as plt                                  # noqa: E402
from matplotlib.patches import Circle, Ellipse, Polygon          # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import P1_r2_lid_checks as C                                      # noqa: E402

P = C.P
FIG = os.path.join(HERE, "fig")
os.makedirs(FIG, exist_ok=True)
COL = dict(glass="#9fd3e6", al="#b9bec6", al2="#8d949e", sil="#e8a33d", ring="#d9c58a", steel="#6f7b8a", carbon="#3a3a3a",
           media="#f1eee4", ear="#c0392b", mag="#b03060")
EDGE = "#222222"


def save(fig, name):
    """SVG into fig/; a PNG preview too if the environment variable P1_PREVIEW names a folder."""
    fig.savefig(os.path.join(FIG, name + ".svg"))
    prev = os.environ.get("P1_PREVIEW")
    if prev:
        fig.savefig(os.path.join(prev, name + ".png"), dpi=120)
    plt.close(fig)


def arc_pts(f, r0, r1, n=40):
    return [(r0 + (r1 - r0) * i / n, f(r0 + (r1 - r0) * i / n)) for i in range(n + 1)]


def zf(r):
    """Underside of the hub flange: the glass's outer surface plus the squeezed gasket G1."""
    return C.z_out(r) + P["g1_sq"]


def zn(r):
    """Top face of the nut: the glass's inner surface less the squeezed gasket G2."""
    return C.z_in(r) - P["g2_sq"]


def parts():
    """Every revolved part of the lower lid as (key, colour, polygon), in drawing order."""
    E, H = C.E0, C.H0
    zr, zwt, zwb, zs = C.Z_ROOF, C.Z_WEB_TOP, C.Z_WEB_BOT, C.Z_SEAT
    r0, r1 = P["ring_r"]
    w0, w1 = P["wall_r"]
    lw, lh = P["lip_w"], P["lip_h"]
    out = []
    # glass: hole wall and edge square to the glass
    g = arc_pts(C.z_out, H["r_out"], E["ro"]) + [(E["ri"], E["zi"])] + arc_pts(C.z_in, E["ri"], H["r_in"])
    out.append(("glass", COL["glass"], g))
    # rim
    out.append(("seat", COL["al"], [(r0, zwb - lh), (r0 + lw, zwb - lh), (r0 + lw, zwb), (r1 - lw, zwb), (r1 - lw, zwb - lh), (r1, zwb - lh),
                                    (r1, zwt), (w1, zwt), (w1, zr), (w0, zr), (w0, zwt), (r0, zwt)]))
    t0, t1 = P["top_r"]
    out.append(("top", COL["al2"], [(t0 + 0.5, zr), (t1, zr), (t1, zr + P["top_t"]), (t0 + 0.6, zr + P["top_t"]), (t0, zr + P["top_t"] - 0.6), (t0, zr + 0.5)]))
    out.append(("s1", COL["sil"], [(r0 + lw, zs), (r1 - lw, zs), (r1 - lw, zwb), (r0 + lw, zwb)]))
    out.append(("s2", COL["sil"], [(P["s2_r"][0], zwt), (P["s2_r"][1], zwt), (P["s2_r"][1], C.Z_S2_TOP), (P["s2_r"][0], C.Z_S2_TOP)]))
    # hub (section between two ribs): flange and sleeve, then the well
    gr0, gr1 = P["spring_r"] - P["spring_groove"][0] / 2, P["spring_r"] + P["spring_groove"][0] / 2
    gd = P["spring_groove"][1]
    rt = P["thread_major_d"] / 2
    rg = P["relief_groove_d"] / 2
    hub = [(P["sleeve_r_in"], P["hub_top_z"]), (47.0, P["hub_top_z"]), (51.0, zf(51.0) + P["hub_skirt_t"]), (54.0, zf(54.0) + P["hub_skirt_t"]), (54.0, zf(54.0)),
           (gr1, zf(gr1)), (gr1, zf(gr1) + gd), (46.0, zf(46.0) + gd), (gr0, zf(46.0) + gd), (gr0, zf(46.0)), (rg, zf(46.0)), (rg, 0.5), (rt, 0.5),
           (rt, P["sleeve_z_bot"]), (P["sleeve_r_in"], P["sleeve_z_bot"])]
    out.append(("hub", COL["al"], hub))
    out.append(("well", COL["al"], [(P["well_r"][0], P["well_z_bot"]), (P["well_r"][1], P["well_z_bot"]), (P["well_r"][1], P["hub_top_z"]), (P["well_r"][0], P["hub_top_z"])]))
    out.append(("g1", COL["sil"], [(P["g1_r"][0], C.z_out(P["g1_r"][0])), (P["g1_r"][1], C.z_out(P["g1_r"][1])), (P["g1_r"][1], zf(P["g1_r"][1])), (P["g1_r"][0], zf(P["g1_r"][0]))]))
    # nut with its collar, lip, bayonet ring and posts
    lip = P["nut_lip_r"]
    nut = [(43.95, P["sleeve_z_bot"]), (P["nut_roof"][0], P["nut_roof"][1]), (lip, C.roof(lip)), (lip, zn(lip)), (46.0, zn(46.0)), (P["collar_r_out"], zn(46.0)),
           (P["collar_r_out"], -P["collar_top_below_glass_top"]), (43.95, -P["collar_top_below_glass_top"])]
    out.append(("nut", COL["al2"], nut))
    out.append(("g2", COL["sil"], [(P["g2_r"][0], zn(P["g2_r"][0])), (lip, zn(lip)), (lip, C.z_in(lip)), (P["g2_r"][0], C.z_in(P["g2_r"][0]))]))
    out.append(("g6", COL["sil"], [(P["collar_r_out"], zn(46.0)), (P["collar_r_out"] + 0.8, zn(46.0)), (P["collar_r_out"] + 0.8, zn(46.0) + 4.0), (P["collar_r_out"], zn(46.0) + 4.0)]))
    b0, b1 = P["bay_r"]
    out.append(("bay", COL["al2"], [(b0, P["bay_z"][0]), (b1, P["bay_z"][0]), (b1, P["bay_z"][1] - 1.0), (b1 - 1.0, P["bay_z"][1]), (b0, P["bay_z"][1])]))
    pr, pd = P["post_r"], P["post_d"] / 2
    out.append(("post", COL["al2"], [(pr - pd, C.NUM["nut.post_tip_z"]), (pr + pd, C.NUM["nut.post_tip_z"]), (pr + pd, C.roof(pr + pd)), (pr - pd, C.roof(pr - pd))]))
    # cartridge cap with chimney
    fl = C.floor
    land, sk0, sk1 = P["ring_land_r"], P["skirt_r"][0], P["skirt_r"][1]
    gb = P["cord_groove_bottom_d"] / 2
    cap = [(35.25, P["cap_inner_top"]), (40.0, P["cap_inner_top"]), (42.0, -13.5), (land, fl(land)), (land, P["relief_z"][1]), (land - 0.25, P["relief_z"][1]),
           (land - 0.25, P["flat_z"]), (P["ledge_r"][0], P["flat_z"]), (P["ledge_r"][0], P["ledge_z"]), (P["ledge_r"][1], P["ledge_z"]),
           (P["ledge_r"][1], P["flange_bottom_z"]), (sk1, P["flange_bottom_z"]), (sk1, P["cord_z"] + 1.1), (gb, P["cord_z"] + 1.1), (gb, P["cord_z"] - 1.1),
           (sk1, P["cord_z"] - 1.1), (sk1, P["skirt_z_bot"]), (sk0, P["skirt_z_bot"]), (sk0, P["cap_shoulder_z"]), (P["frame_r"][0], P["cap_shoulder_z"]),
           (P["frame_r"][0], -21.0), (P["land_wall_r_in"], -21.0), (P["land_wall_r_in"], fl(P["land_wall_r_in"]) - P["cap_t"]), (42.0, -14.7), (38.0, -14.5),
           (35.25, P["chim_z"][0])]
    out.append(("cap", COL["al"], cap))
    c0, c1 = P["chim_r"]
    out.append(("chim", COL["al"], [(c0, P["chim_z"][0]), (c1, P["chim_z"][0]), (c1, P["chim_z"][1]), (c0, P["chim_z"][1])]))
    # nozzle ring with its snap bead, and one of its 12 ribs
    rb = P["ring_r_in"]
    ring = [(rb, fl(rb)), (74.0, -17.9), (75.5, C.Z_LIP), (76.0, C.Z_LIP - 0.6), (75.5, C.Z_LIP - 1.2), (75.5, P["ring_bottom_z"]), (rb - 0.25, P["ring_bottom_z"]),
            (rb - 0.25, P["ring_bottom_z"] + P["bead"][1]), (rb, P["ring_bottom_z"] + P["bead"][1])]
    out.append(("ring", COL["ring"], ring))
    out.append(("rib", COL["ring"], arc_pts(C.z_in, P["rib_r0"], 75.45, 6) + [(75.45, fl(75.45)), (P["rib_r0"], fl(P["rib_r0"]))]))
    out.append(("carbon", COL["carbon"], [(0, P["honey_z"][0]), (P["honey_r"], P["honey_z"][0]), (P["honey_r"], P["honey_z"][1]), (0, P["honey_z"][1])]))
    f0, f1 = P["frame_r"]
    out.append(("frame", COL["al2"], [(f0, P["frame_z"][0]), (P["frame_flange_r"], P["frame_z"][0]), (P["frame_flange_r"], P["frame_z"][0] + P["frame_flange_t"]),
                                      (f1, P["frame_z"][0] + P["frame_flange_t"]), (f1, P["frame_z"][1]), (f0, P["frame_z"][1])]))
    out.append(("pack", COL["media"], [(0, P["pack_z"][0]), (P["pack_r"], P["pack_z"][0]), (P["pack_r"], P["pack_z"][1]), (0, P["pack_z"][1])]))
    # basket (profile of the first CAD run; rim top, bead and ledge of this revision)
    ri, t = P["bk_r_in"], P["bk_t"]
    bh, bw, bz = P["bk_bead"]
    ft = lambda r: P["bk_flange_top_z"] - (r - 50.0) / 24.0     # noqa: E731
    lr, lz = P["bk_ledge"]
    bk = [(0, P["bk_dish_under_z"]), (41.0, P["bk_dish_under_z"]), (50.3, -36.65), (ri + t, ft(ri + t) - t), (ri + t, P["bk_top_z"]), (ri, P["bk_top_z"]), (ri, bz),
          (ri - bh, bz - bh), (ri - bh, bz - bw + bh), (ri, bz - bw), (ri, lz), (lr, lz), (lr, lz - 1.0), (ri, lz - 1.0), (ri, ft(ri)), (49.2, -35.65),
          (42.3, P["bk_dish_under_z"] + 1.0), (0, P["bk_dish_under_z"] + 1.0)]
    out.append(("basket", COL["al"], bk))
    return out


def draw(ax, local=False):
    """All parts.  local=True adds the features that exist at three places only (ear, magnet, spoke, lump, lock screw, drum lug)."""
    S2T = C.Z_S2_TOP
    # the edge tube first, so that the glass is drawn over the part of the free circle that the glass's corner presses in
    cr = P["wall_r"][0] - P["tube_od"] / 2
    cz = S2T + P["tube_od"] / 2
    ax.add_patch(Circle((cr, cz), P["tube_od"] / 2, facecolor=COL["sil"], edgecolor=EDGE, lw=0.5, zorder=1))
    ax.add_patch(Circle((cr, cz), P["tube_id"] / 2, facecolor="white", edgecolor=EDGE, lw=0.4, zorder=1.1))
    for key, col, poly in parts():
        ax.add_patch(Polygon(poly, closed=True, facecolor=col, edgecolor=EDGE, lw=0.5, zorder=2))
    # pleats
    n = int(P["pack_r"] / 1.5)
    ax.plot([i * 1.5 for i in range(n + 1)], [P["pack_z"][1] - 0.2 if i % 2 == 0 else P["pack_z"][0] + 0.2 for i in range(n + 1)], color="#9a927c", lw=0.5, zorder=2.5)
    # hub spring ring S7: 2 x 3 tube squeezed 1.3 between the glass and its groove
    h = P["pad_od"] - C.NUM["hub.spring_ring_squeeze"]
    ax.add_patch(Ellipse((P["spring_r"], C.z_out(P["spring_r"]) + h / 2 + 0.05), 3.9, h, angle=-16, facecolor=COL["sil"], edgecolor=EDGE, lw=0.4, zorder=3))
    # nozzle-ring pad: 2 x 3 tube squeezed 1.0 between the ledge and the ring
    hp = P["ring_bottom_z"] - P["ledge_z"]
    ax.add_patch(Ellipse((P["pad_r"], P["ledge_z"] + hp / 2), 3.6, hp, facecolor=COL["sil"], edgecolor=EDGE, lw=0.4, zorder=3))
    # basket cord in its groove
    ax.add_patch(Circle((P["cord_groove_bottom_d"] / 2 + P["cord_d"] / 2, P["cord_z"]), P["cord_d"] / 2, facecolor=COL["sil"], edgecolor=EDGE, lw=0.4, zorder=3))
    if local:
        # ear in the L-slot of the bayonet ring (slot shown as a white window)
        b0 = P["bay_r"][0]
        ax.add_patch(Polygon([(b0, P["bay_slot_z"][0] - P["bay_dip"]), (b0 + P["bay_slot_depth"], P["bay_slot_z"][0] - P["bay_dip"]), (b0 + P["bay_slot_depth"], P["bay_slot_z"][1]),
                              (b0, P["bay_slot_z"][1])], closed=True, facecolor="white", edgecolor=EDGE, lw=0.4, zorder=4))
        ew, eh, ep = P["ear"]
        ax.add_patch(Polygon([(P["chim_r"][1], P["ear_under_z"]), (P["chim_r"][1] + ep, P["ear_under_z"]), (P["chim_r"][1] + ep, P["ear_under_z"] + eh),
                              (P["chim_r"][1], P["ear_under_z"] + eh)], closed=True, facecolor=COL["ear"], edgecolor=EDGE, lw=0.4, zorder=5))
        # magnet boss, pocket from below, magnet
        br, bwid, bz0, bz1 = P["boss_mag"]
        ax.add_patch(Polygon([(br, bz0), (P["chim_r"][0], bz0), (P["chim_r"][0], bz1), (br, bz1)], closed=True, facecolor=COL["al"], edgecolor=EDGE, lw=0.5, zorder=4))
        mr, md, mt = P["magnet_r"], P["magnet_d"] / 2, P["magnet_t"]
        ax.add_patch(Polygon([(mr - md, P["magnet_top_z"] - mt), (mr + md, P["magnet_top_z"] - mt), (mr + md, P["magnet_top_z"]), (mr - md, P["magnet_top_z"])],
                             closed=True, facecolor=COL["mag"], edgecolor=EDGE, lw=0.4, zorder=5))
        # spoke with its lock lump and the one lock screw (section through a spoke), notch in the sleeve's end
        ax.add_patch(Polygon([(P["spoke_r"][0], P["spoke_z"][0]), (P["spoke_r"][1], P["spoke_z"][0]), (P["spoke_r"][1], P["spoke_z"][1]), (P["spoke_r"][0], P["spoke_z"][1])],
                             closed=True, facecolor=COL["al2"], edgecolor=EDGE, lw=0.4, alpha=0.6, zorder=3))
        lr, ld = P["lump_r"], P["lump_d"] / 2
        ax.add_patch(Polygon([(lr - ld, P["lump_z"][0]), (lr + ld, P["lump_z"][0]), (lr + ld, P["lump_z"][1]), (lr - ld, P["lump_z"][1])],
                             closed=True, facecolor=COL["al2"], edgecolor=EDGE, lw=0.4, alpha=0.6, zorder=3.2))
        tip = P["sleeve_z_bot"] + P["notch"][1] - 0.125
        dog = P["lock_dog"]
        ax.add_patch(Polygon([(P["sleeve_r_in"], P["sleeve_z_bot"]), (P["thread_major_d"] / 2, P["sleeve_z_bot"]), (P["thread_major_d"] / 2, P["sleeve_z_bot"] + P["notch"][1]),
                              (P["sleeve_r_in"], P["sleeve_z_bot"] + P["notch"][1])], closed=True, facecolor="white", edgecolor=EDGE, lw=0.4, zorder=4))
        ax.add_patch(Polygon([(lr - 1.5, tip - P["lock_screw_len"]), (lr + 1.5, tip - P["lock_screw_len"]), (lr + 1.5, tip - dog[1]), (lr + dog[0] / 2, tip - dog[1]),
                              (lr + dog[0] / 2, tip), (lr - dog[0] / 2, tip), (lr - dog[0] / 2, tip - dog[1]), (lr - 1.5, tip - dog[1])],
                             closed=True, facecolor=COL["steel"], edgecolor=EDGE, lw=0.4, zorder=5))
        # drum lug on the hub
        ax.add_patch(Polygon([(P["lug_r"][0], P["lug_z"][0]), (P["lug_r"][1], P["lug_z"][0]), (P["lug_r"][1], P["lug_z"][1]), (P["lug_r"][0], P["lug_z"][1])],
                             closed=True, facecolor=COL["al"], edgecolor=EDGE, lw=0.4, alpha=0.6, zorder=3))
    ax.axhline(C.Z_SEAT, color="#c0392b", lw=0.6, ls="--", zorder=1)
    ax.set_aspect("equal")


def note(ax, xy, xytext, s, fs=6.5, ha="left"):
    ax.annotate(s, xy=xy, xytext=xytext, fontsize=fs, ha=ha, va="center", zorder=10,
                arrowprops=dict(arrowstyle="-", lw=0.4, color="#444444", shrinkA=1, shrinkB=0),
                bbox=dict(boxstyle="square,pad=0.12", facecolor="white", edgecolor="none", alpha=0.85))


def pans(ax, z_txt, z_bot, fs=6):
    for r, nm in zip(P["seat_r"], ("10 in", "11 in", "12 in", "12.5 in")):
        ax.add_patch(Polygon([(r - 1.5, z_bot), (r + 1.5, z_bot), (r + 1.5, C.Z_SEAT), (r - 1.5, C.Z_SEAT)], closed=True, facecolor="#dddddd", edgecolor="#555555", lw=0.4, zorder=2))
        ax.text(r, z_txt, nm, ha="center", va="center", fontsize=fs, zorder=10)


def fig_section():
    fig, ax = plt.subplots(figsize=(13.5, 7.6))
    draw(ax, local=True)
    ax.plot([0, 0], [-84, 16], color="#888888", lw=0.5, ls="-.")
    ax.set_xlim(-4, 178)
    ax.set_ylim(-84, 18)
    pans(ax, -80.6, -79.0)
    ax.text(121.5, -72.6, "seat plane z -73.0", ha="right", va="bottom", fontsize=6.5, color="#c0392b")
    note(ax, (104, C.z_out(104) - 1.5), (112, -14), "M-D01 glass dome, outer R 172, 3.0 mm;\nhole smallest dia 92.0 at the inner face")
    note(ax, (51, 1.8), (62, 13.5), "M-H01 hub: flange, sleeve, short well, 3 drum lugs")
    note(ax, (57, -8.4), (88, 4.5), "M-H02 clamp nut: collar in the hole, 6 posts, 3 spokes\nwith lock lumps, bayonet ring under the well")
    note(ax, (36.3, -10.4), (2, -57), "bayonet ring of the nut;\n3 ears machined on the chimney")
    note(ax, (60, -16.6), (113, -24.5), "M-C01 cap with chimney (one part)")
    note(ax, (74.6, -18.6), (120, -31), "M-C02p nozzle ring, PEEK (acetal M-C02: cold fit checks only): lip and\n12 ribs on the glass, 2.0 mm nozzle; floats on 6 bonded tube pads")
    note(ax, (69.7, -28), (126, -39.5), "M-C04 frame with the pleat pack (slip fit, held by the basket's ledge)")
    note(ax, (74.2, -34), (131, -46.5), "M-K01 basket: hangs on the cap's 2 mm cord; mesh bonded")
    note(ax, (18, -4), (2, -64), "carbon plug dia 66 x 19.5")
    note(ax, (32.1, 6.7), (2, 13.5), "3 magnets in pockets closed on top, r 32.1")
    note(ax, (155, -70.4), (150, -50), "M-D02 seat ring (web 1.2),\nS1 pan silicone bonded under it")
    note(ax, (147, -60.3), (82, -53), "M-D05 top ring, bore dia 278.0,\n12 x M3 flush")
    note(ax, (141.3, -65.2), (82, -61), "S3 edge tube on the seat gasket S2,\nunder the top ring")
    ax.set_xlabel("r (mm)")
    ax.set_ylabel("z (mm)   z = 0: outer sphere of the dome at r 46.0")
    ax.set_title("P1 lower lid, revision 3: half section (3.0 mm glass, nominal, cartridge locked). Sketch from P1_r2_lid_checks.py, not a manufacturing drawing", fontsize=8.5)
    ax.grid(True, lw=0.2, color="#cccccc")
    fig.tight_layout()
    save(fig, "P1_r2_lid_section")


def fig_rim():
    fig, ax = plt.subplots(figsize=(12.5, 7.4))
    draw(ax)
    ax.set_xlim(112, 180)
    ax.set_ylim(-79.5, -51)
    E, zr, zwt, zwb = C.E0, C.Z_ROOF, C.Z_WEB_TOP, C.Z_WEB_BOT
    br, bd = P["boss_r"], P["boss_d"] / 2
    # boss (lighter: it exists at 12 places), the tapped hole right through boss and web, and the screw
    ax.add_patch(Polygon([(br - bd, zwt), (br + bd, zwt), (br + bd, zr), (br - bd, zr)], closed=True, facecolor=COL["al"], edgecolor=EDGE, lw=0.5, alpha=0.6, zorder=2.2))
    ax.add_patch(Polygon([(br - 1.5, zwb), (br + 1.5, zwb), (br + 1.5, zr), (br - 1.5, zr)], closed=True, facecolor="white", edgecolor=EDGE, lw=0.4, zorder=2.4))
    top = zr + P["top_t"]
    ax.add_patch(Polygon([(br - 1.5, top - 10.0), (br + 1.5, top - 10.0), (br + 1.5, top - 1.5), (br + 3.0, top), (br - 3.0, top), (br - 1.5, top - 1.5)],
                         closed=True, facecolor=COL["steel"], edgecolor=EDGE, lw=0.5, zorder=3))
    pans(ax, -78.3, -77.4, 6.5)
    ax.plot([125, 162], [-79.0, -79.0], color="#c0392b", lw=2.0, alpha=0.5)
    ax.text(143.5, -78.95, "r 125 to 162: nothing hard below the seat plane", ha="center", va="center", fontsize=6.5, color="#7b241c",
            bbox=dict(boxstyle="square,pad=0.1", facecolor="white", edgecolor="none"))
    g0 = C.g0
    xl, xr = 113, 156
    note(ax, (0.5 * (E["ro"] + E["ri"]), 0.5 * (E["zo"] + E["zi"])), (xl, -54.2), "glass edge ground square to the glass: outer corner r %.2f\n(dia 281.0), z %.2f; inner corner r %.2f, z %.2f, stands on S2" % (E["ro"], E["zo"], E["ri"], E["zi"]), 7)
    note(ax, (P["top_r"][0], zr + 1.0), (xl, -58.6), "M-D05 top ring: bore dia 278.0 (r 139.0), 2.0 thick; %.2f from\nthe glass (0.67 tightest glass, 0.61 tall mould at the tightest)" % g0["ring_gap"], 7)
    note(ax, (P["wall_r"][0] - 3.0, C.Z_S2_TOP + 4.6), (xl, -62.2), "S3 edge tube 6 x 4 (drawn free): it lies on S2 between the\nglass edge and the wall, under the top ring; the glass\npresses %.1f mm into it (0.85 to 2.7)" % g0["squeeze"], 7)
    note(ax, (136, zwt + 0.8), (xl, -66.2), "S2 seat gasket 1.6, r 133.0 to 144.1:\nunder the glass edge and out to the wall", 7)
    note(ax, (129, zwb + 0.6), (xl, -69.2), "seat ring web 1.2, one plane (r 123.0 to 164.5)", 7)
    note(ax, (129, -72.0), (xl, -74.6), "S1 pan silicone 2.0, bonded with RTV108 (3 beads)", 7)
    note(ax, (br, top - 0.3), (xr, -53.0), "12 x M3 x 10 countersunk A2 on r %.1f,\ncountersink dia 6.5: flush" % br, 7)
    note(ax, (P["wall_r"][1] - 0.6, -63.6), (xr, -57.2), "gland wall r 144.3 to 145.5 and 12 bosses dia 6.5\n(one part with the seat ring);\nwall top z %.2f, 8.48 above the web" % zr, 7)
    note(ax, (br, -68.0), (xr, -62.2), "M3 tapped right through boss and web:\na screw cannot bottom (reach 8.4 at most)", 7)
    note(ax, (P["ring_r"][1] - 0.6, -71.6), (xr, -66.2), "edge lips 1.2 wide, 1.0 deep:\nlocate S1, hide the glue line", 7)
    ax.text(179.5, -72.8, "seat plane z -73.0", ha="right", va="bottom", fontsize=7, color="#c0392b")
    ax.set_xlabel("r (mm)")
    ax.set_ylabel("z (mm)")
    ax.set_title("P1 rim, revision 3: section through a screw boss (3.0 mm glass, nominal)", fontsize=9)
    ax.grid(True, lw=0.2, color="#cccccc")
    fig.tight_layout()
    save(fig, "P1_r2_rim_detail")


def fig_hub():
    fig, ax = plt.subplots(figsize=(13.5, 8.6))
    draw(ax, local=True)
    ax.set_xlim(14, 96)
    ax.set_ylim(-34, 18)
    rt = P["thread_major_d"] / 2
    for z in [x * 0.75 - 7.0 for x in range(0, 9)]:
        ax.plot([rt, 43.95], [z, z + 0.37], color=EDGE, lw=0.4, zorder=6)
    # upper-lid references: inlet guard and Hall element
    ax.plot([24, 36.5], [P["guard_z"][0], P["guard_z"][0]], color="#1f618d", lw=0.8, ls="--", zorder=6)
    ax.plot([P["hall_r"]], [P["hall_z"]], marker="s", ms=4, color="#1f618d", zorder=6)
    xl = 15
    note(ax, (P["hall_r"], P["hall_z"]), (xl, 16.3), "Hall element r 32.1, z 11.5 (upper lid)", 7)
    note(ax, (27, P["guard_z"][0]), (xl, 13.6), "inlet guard, underside z 9.5 (upper lid);\nchimney top z 8.25: 1.25 under it", 7)
    note(ax, (P["magnet_r"], P["magnet_top_z"] - 0.8), (xl, 9.6), "magnet in a pocket cut from below,\nroof 0.8: r 32.1, face z 7.45", 7)
    note(ax, (34.5, 2.5), (xl, 5.4), "chimney, wall 1.5 (part of the cap)", 7)
    note(ax, (39.3, 0.5), (xl, 2.4), "make-up annulus r 36.6 to 42.0:\n13.01 cm2", 7)
    note(ax, (36.0, -7.6), (xl, -1.6), "1.3 between the well and the\nbayonet ring (1.09 at 2.8 mm glass)", 7)
    note(ax, (35.9, -10.4), (xl, -6.4), "ear 2.0 x 1.3 x 1.1 machined on the\nchimney, in the L-slot: floor z -10.8,\nroof -9.2, detent dip to -11.1", 7)
    note(ax, (36.8, -11.6), (xl, -11.4), "bayonet ring of the nut:\nr 35.5 to 37.4, z -12.0 to -8.3", 7)
    note(ax, (25, -5), (xl, -16.2), "carbon plug dia 66 x 19.5", 7)
    note(ax, (30, -26), (xl, -32.2), "pleat pack 10 mm in the frame M-C04", 7)
    xm = 46
    note(ax, (P["lump_r"], -10.2), (38, -22.6), "at the 3 spokes (3.0 wide): lock lump dia 6 with ONE\nM3 x 6 dog-point screw in one of 12 notches of the\nsleeve's end; 1.0 between nut and hub", 7)
    note(ax, (58, -12.6), (52, -27.4), "6 posts dia 3 at r 58, 0.7 clear of the cap:\ndrive pins of the nut key", 7)
    note(ax, (72.65, -25.2), (52, -31.6), "2 mm cord in the skirt's groove: the basket hangs\non it (bead on 3 arcs of the basket)", 7)
    xr = 66
    note(ax, (rt + 0.05, -3.5), (xm, 16.3), "thread M87.6 x 1.5: 4.3 turns engaged\n(3.4 at 4.2 mm glass)", 7)
    note(ax, (P["lug_r"][1] - 1.0, 3.6), (xr, 16.3), "drum lug z 3.0 to 4.2 (3 places); hub top z 3.7", 7)
    note(ax, (P["spring_r"], C.z_out(P["spring_r"]) + 0.9), (xr, 13.2), "S7 spring ring: 2 x 3 tube at r 48 in a 0.2 groove", 7)
    note(ax, (52.5, C.z_out(52.5) + 0.7), (xr, 10.6), "G1, 1.6 mm sheet, r 50 to 54", 7)
    note(ax, (45.4, -1.6), (xr, 8.0), "G6 centring band 0.8 x 4, bonded to the collar", 7)
    note(ax, (59, C.z_in(59) - 0.4), (xr, 5.4), "G2, 0.8 mm sheet, to the nut's lip at r 62 (edge 0.8)", 7)
    note(ax, (75.5, C.Z_LIP + 1.0), (79, -4.5), "nozzle 2.00 mm between the\nlip and the glass", 7)
    note(ax, (74.0, C.z_in(74.0) - 0.9), (79, -8.8), "12 ribs rest on the glass", 7)
    note(ax, (71.5, -18.4), (79, -12.6), "M-C02p nozzle ring (PEEK):\ntravel 1.2 up, 1.0 down\nwhen locked", 7)
    note(ax, (P["pad_r"] + 0.6, -20.4), (79, -18.6), "6 pads of 2 x 3 tube, 8 long,\nbonded on the open ledge:\nthe spring, squeezed 1.0", 7)
    note(ax, (68.6, -19.2), (79, -23.6), "snap bead in the land's relief", 7)
    note(ax, (74.2, -27.5), (79, -27.2), "M-K01 basket, rim top z -22.5", 7)
    ax.set_xlabel("r (mm)")
    ax.set_ylabel("z (mm)")
    ax.set_title("P1 hub, clamp nut, bayonet and nozzle, revision 3 (3.0 mm glass, nominal; cartridge locked)", fontsize=9)
    ax.grid(True, lw=0.2, color="#cccccc")
    fig.tight_layout()
    save(fig, "P1_r2_hub_nozzle_detail")


if __name__ == "__main__":
    fig_section()
    fig_rim()
    fig_hub()
    print("wrote", sorted(f for f in os.listdir(FIG) if f.startswith("P1_r2_") and f.endswith(".svg")))
