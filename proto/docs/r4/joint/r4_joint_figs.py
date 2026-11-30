"""R4 joint: the two sketches of the definition, drawn from the parameter block (r4_joint_params.R4) and the r3 parameters.

    cd proto/docs/r4/joint && python3 r4_joint_figs.py
    -> fig_section.png   section through a 20 deg lug block (the plane of the plunger), drum locked
    -> fig_developed.png the bayonet path unrolled at r 57 (feet and lugs) and at r 47.8 (ball, ramp, pocket)
"""
import os
import sys
from math import cos, radians, sin, sqrt, tan

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "..", "cad", "p1")))
sys.path.insert(0, HERE)

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Circle, Polygon, Rectangle  # noqa: E402

import r4_joint_mock as M  # noqa: E402
from params import P, glass_top, glass_under  # noqa: E402
from r4_joint_params import R4  # noqa: E402

NY, AL, SI, ST, GL = "#3a3a3d", "#8d949c", "#d9cfc0", "#b9bcc2", "#bfe3ee"


def poly(ax, pts, fc, ec="k", lw=0.8, z=2, alpha=1.0, hatch=None):
    ax.add_patch(Polygon(pts, closed=True, fc=fc, ec=ec, lw=lw, zorder=z, alpha=alpha, hatch=hatch))


def dim(ax, p0, p1, txt, off=(0, 0), fs=7.5, col="#b00020"):
    ax.annotate("", xy=p0, xytext=p1, arrowprops=dict(arrowstyle="<->", color=col, lw=0.7), zorder=9)
    ax.text(0.5 * (p0[0] + p1[0]) + off[0], 0.5 * (p0[1] + p1[1]) + off[1], txt, fontsize=fs, color=col, ha="center", va="center", zorder=10,
            bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.85))


def note(ax, xy, xyt, txt, fs=7.5):
    ax.annotate(txt, xy=xy, xytext=xyt, fontsize=fs, arrowprops=dict(arrowstyle="-", color="#333", lw=0.6), zorder=10,
                bbox=dict(fc="white", ec="none", pad=0.5, alpha=0.9))


def section():
    fig, ax = plt.subplots(figsize=(14, 8.2), dpi=130)
    # glass
    rr = [44.0 + 0.25 * i for i in range(90)]
    poly(ax, [(r, glass_top(r)) for r in rr if r >= 46.0] + [(r, glass_under(r)) for r in reversed(rr) if r >= 46.3], GL, lw=0.6, z=1)
    # hub: revolved profile, then the block in this plane
    hp = M.hub_profile_r4(P["thread"]["ext_major"][0] / 2).polyline(2.0)
    poly(ax, hp, AL, z=3)
    ztr = P["hub_top_z"]
    poly(ax, [(R4["rim_reg"]["d"] / 2, R4["rim_reg"]["z"][0]), (P["well_r"][1] + 0.01, R4["rim_reg"]["z"][0]), (P["well_r"][1] + 0.01, ztr + 0.02), (R4["rim_reg"]["d"] / 2, ztr + 0.02)], "white", lw=0.4, z=4)
    wr0, wr1 = P["well_r"]
    poly(ax, [(wr0, -7.0), (wr1, -7.0), (wr1, R4["rim_reg"]["z"][0]), (R4["rim_reg"]["d"] / 2, R4["rim_reg"]["z"][0]), (R4["rim_reg"]["d"] / 2, ztr - 0.4), (R4["rim_reg"]["d"] / 2 - 0.4, ztr), (wr0, ztr)], AL, z=3)
    ax.text(34.3, -2.0, "well\nwall", fontsize=7, ha="center")
    t0, t1 = R4["tongue_r"]
    s0, s1 = R4["stem_r"]
    l0, l1 = R4["lug_r"]
    z0, z1 = R4["lug_z"]
    ch = R4["lug_edge_chamfer"]
    blk = [(t0, 2.2), (t0, ztr), (s0, ztr), (s0, z1), (l1 - 1.5, z1), (l1 - 0.45, z1 - 0.45), (l1, z1 - 1.5), (l1, z0 + ch), (l1 - ch, z0), (l0 + 1.0, z0), (l0 + 0.3, z0 - 0.3), (l0, z0 - 1.0), (l0, -0.27), (53.2, 0.5), (51.0, 1.23), (44.9, 3.0)]
    poly(ax, blk, AL, z=4)
    # gasket G1
    fu0, fu1 = P["hub_flange_under"]
    cone = lambda r: fu0[1] + (fu1[1] - fu0[1]) * (r - fu0[0]) / (fu1[0] - fu0[0])   # noqa: E731
    g1r = R4["g1"]["r"][1]
    poly(ax, [(50.0, glass_top(50.0)), (g1r, glass_top(g1r)), (g1r, cone(g1r)), (50.0, cone(50.0))], "#111111", z=3)
    # drum: revolved profile (clipped), foot, thick wall, boss, plunger
    dp = [q for q in M.drum_profile_r4().polyline(2.0)]
    poly(ax, dp, NY, z=3)
    f0, f1 = R4["foot_r"]
    fz0, fz1 = R4["foot_z"]
    fc = R4["foot_chamfer"]
    wr = R4["wall_r"]
    (b0, b1), bzu = R4["beam"]
    poly(ax, [(f0, fz0), (60.0, fz0), (60.0, bzu), (wr, bzu), (wr, fz1 + 1.0), (wr - 0.3, fz1 + 0.3), (wr - 1.0, fz1), (f0 + fc, fz1), (f0, fz1 - fc)], NY, z=4)
    rb, db, zb0, zb1 = R4["boss"]
    poly(ax, [(rb - db / 2, zb0), (rb + db / 2, zb0), (rb + db / 2, zb1), (rb - db / 2, zb1)], NY, z=4)
    pl = R4["plunger"]
    zbody = ztr + R4["stop_play"]
    pdd, pdz = R4["pad"]
    poly(ax, [(rb - pdd / 2, pdz), (rb + pdd / 2, pdz), (rb + pdd / 2, 10.2), (rb - pdd / 2, 10.2)], NY, z=4)
    poly(ax, [(rb - 2.0, zbody), (rb + 2.0, zbody), (rb + 2.0, zbody + pl["length"]), (rb - 2.0, zbody + pl["length"])], ST, z=5)
    poly(ax, [(rb - 1.75, zbody + pl["length"]), (rb + 1.75, zbody + pl["length"]), (rb + 1.75, zb1), (rb - 1.75, zb1)], "white", z=5)
    poly(ax, [(rb - 1.75, zb1 - 1.0), (rb + 1.75, zb1 - 1.0), (rb + 1.75, zb1), (rb + 2.6, zb1), (rb + 2.6, zb1 + 0.6), (rb - 2.6, zb1 + 0.6), (rb - 2.6, zb1), (rb - 1.75, zb1)], "#222222", z=6)
    ax.add_patch(Circle((rb, ztr - 0.122 + pl["ball_d"] / 2), pl["ball_d"] / 2, fc="#e8e8ea", ec="k", lw=0.7, zorder=6))
    # pilot sleeve M-F02 (turned aluminium) on the well rim's register
    q = R4["pilot"]
    (pf0, pf1), (pz0, pz1) = q["flange_r"], q["flange_z"]
    (pm0, pm1), pmz = q["rim"]
    pt0, pt1 = q["tube_r"]
    prb = q["bore_d"] / 2.0
    pb0, pb1 = q["bore_z"]
    poly(ax, [(pt0, pb1), (prb, pb1), (prb, pb0 + 0.5), (prb + 0.5, pb0), (pt1, pb0), (pt1, pz0), (pf1, pz0), (pm1, pmz), (pm0, pmz), (pm0, pz1), (36.6, pz1), (36.6, 9.0), (pt0, 9.0)], "#9aa0a8", z=6)
    # sight lines through the gap
    R, zf = P["drum_r"], P["drum_z0"]
    for el, col in ((0.0, "#1565c0"), (20.0, "#2e7d32"), (45.0, "#ef6c00")):
        x1 = 66.0
        zz = zf + (x1 - R) * tan(radians(el))
        # where it ends: glass or base ring
        r = R
        while r > 50.0:
            r -= 0.02
            z = zf - (R - r) * tan(radians(el))
            if z <= glass_top(r) or (r <= R4["base_ring"]["r"] and z <= 0.27):
                break
        ax.plot([x1, r], [zz, z], color=col, lw=1.0, ls="--", zorder=8)
        ax.text(x1 + 0.2, zz, "eye %d deg" % el, color=col, fontsize=8, va="center")
    # air path
    ax.annotate("", xy=(56.5, -1.2), xytext=(63.5, -3.4), arrowprops=dict(arrowstyle="->", color="#0277bd", lw=1.6), zorder=8)
    ax.annotate("", xy=(40.5, 7.3), xytext=(44.3, 7.3), arrowprops=dict(arrowstyle="->", color="#0277bd", lw=1.6), zorder=8)
    ax.text(62.6, -5.0, "fresh air in: under the skirt and under the feet,\nthen up and inward BESIDE the blocks", color="#0277bd", fontsize=8, ha="center")
    # dimensions and notes
    dim(ax, (l0 + 1.2, z0), (l0 + 1.2, z1), "lug 3.0", off=(1.6, 0))
    dim(ax, (f0 + 2.2, fz0), (f0 + 2.2, fz1), "foot 3.0", off=(0, 0))
    dim(ax, (61.9, fz0), (61.9, zf), "2.0", off=(0.7, 0))
    dim(ax, (57.8, z1), (57.8, bzu), "0.4", off=(-1.0, 0))
    dim(ax, (l1, 7.3), (wr, 7.3), "0.5", off=(0.0, 0.5))
    dim(ax, (s1, 4.4), (f0, 4.4), "0.6", off=(0.0, -0.5))
    dim(ax, (s0, 9.0), (s1, 9.0), "post %.1f" % (s1 - s0), off=(0, 0.45))
    dim(ax, (rb + 3.6, ztr), (rb + 3.6, zb0), "0.8", off=(0.8, 0))
    dim(ax, (wr, 6.2), (61.5, 6.2), "wall 2.5", off=(3.2, 0.0))
    note(ax, (56.5, z0), (62.6, 12.6), "seat: foot top on lug underside z %.1f\nband r 55.2 to 57.9 (hard, 3 places)" % z0)
    note(ax, (rb, ztr - 0.05), (39.0, -3.0), "ball on the detent flank; the plunger's body ends\n%.2f over the tongue (z 3.7): the down stop" % R4["stop_play"])
    note(ax, (rb, 11.0), (40.2, 18.2), "M4 ball spring plunger %s in a through hole,\nset from above; black plug M-F04 on top" % pl["pn"])
    note(ax, (54.0, -0.6), (58.2, -6.6), "base ring: flange edge r 54.0, 0.8 x 45 chamfer, no lip;\nG1 black, its edge 0.3 inside: no slit")
    note(ax, (52.0, -1.2), (45.5, -5.6), "gasket G1 (r 50 to %.1f, black)" % g1r)
    note(ax, (57.6, 9.5), (62.6, 15.3), "ring beam r %.1f to 60, z %.1f to 10.2\n(landing face; in the closed arcs down to z %.1f)" % (b0, bzu, R4["rail_z"]))
    note(ax, (36.6, 3.0), (30.0, 0.6), "pilot: bore dia %.2f on the well rim's\nregister dia %.2f (0.05 to 0.10 radial)" % (q["bore_d"], R4["rim_reg"]["d"]))
    note(ax, (36.4, 7.0), (30.0, 15.0), "pilot sleeve M-F02 (turned 6061):\ncentres the drum, seals the fresh air")
    note(ax, (rb - 4.5, 9.6), (40.5, 13.2), "deck pad dia %.0f (2.1 thick)" % pdd)
    note(ax, (46.5, 2.6), (41.0, -6.6), "hub top relieved between the blocks\n(dashed: the flange there)")
    note(ax, (61.25, 0.3), (63.0, 2.6), "skirt edge z 0.3\n(unchanged)")
    note(ax, (53.0, 6.5), (45.0, 19.0), "post and lug: one piece with the hub;\nthe relief under the lug is turned")
    ax.plot([44.2, 44.9, 51.0], [3.7, 3.0, 1.23], color="white", lw=0.9, ls="--", zorder=11)
    ax.text(50.0, 2.9, "tongue", fontsize=7.5, color="white", ha="center", zorder=11)
    ax.set_xlim(29.5, 70.5)
    ax.set_ylim(-8.5, 20.5)
    ax.set_aspect("equal")
    ax.set_xlabel("r (mm)")
    ax.set_ylabel("z (mm), 0 = glass outer surface at r 46")
    ax.set_title("R4 joint: section through a lug block and its claw, drum locked (lid frame). Grey = hub (6061), dark = drum (PA12), blue = glass", fontsize=10)
    ax.grid(True, lw=0.3, alpha=0.5)
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, "fig_section.png"))
    plt.close(fig)


def developed():
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(14, 9.2), dpi=130, gridspec_kw=dict(height_ratios=[1.25, 1.0]))
    T, sl, ww, fm = R4["turn"], R4["open_slack"], R4["web_w_deg"], R4["foot_margin"]
    h = min(R4["lug_w_deg"]) / 2.0
    fz0, fz1 = R4["foot_z"]
    z0, z1 = R4["lug_z"]
    (b0, b1), bzu = R4["beam"]
    dk = P["deck_z0_outer"]
    SH = "#5a5b60"
    # ---- upper panel: at r 58 (drum features fixed; the lug moves to the right = the drum turns clockwise seen from above)
    ax = a1
    ax.add_patch(Rectangle((-62, bzu), 100, dk - bzu, fc=NY, ec="k", lw=0.6))                                 # ring beam
    ax.add_patch(Rectangle((-62, dk), 100, 1.3, fc=NY, ec="k", lw=0.6))                                       # deck
    ax.add_patch(Rectangle((-62, R4["rail_z"]), 62 - T - h - sl, bzu - R4["rail_z"], fc=NY, ec="k", lw=0.6))   # rail before the opening
    ax.add_patch(Rectangle((h + ww, R4["rail_z"]), 38 - h - ww, bzu - R4["rail_z"], fc=NY, ec="k", lw=0.6))    # rail after the stop block
    ld, la = R4["foot_lead"]
    s0, s1 = -T + h + sl, -h - fm
    ax.add_patch(Polygon([(s0, fz0), (s1, fz0), (s1, fz1), (s0 + la, fz1), (s0, fz1 - ld)], closed=True, fc=SH, ec="k", lw=0.6))   # lead shelf
    ax.add_patch(Rectangle((s1, fz0), h + fm + h, fz1 - fz0, fc=NY, ec="k", lw=0.6))                          # foot under the lug
    ax.add_patch(Rectangle((h, fz1), ww, dk - fz1, fc=NY, ec="k", lw=0.6))                                    # stop block
    ax.axhline(P["drum_z0"], color="k", lw=0.8, ls=":")
    ax.text(36.5, P["drum_z0"] + 0.15, "skirt edge z 0.3", fontsize=7.5, ha="right")
    for c, ls, lab in ((-T, "--", "1  lug at entry"), (0.0, "-", "3  lug locked")):
        ax.add_patch(Rectangle((c - h, z0), 2 * h, z1 - z0, fc=AL, ec="k", lw=0.9, ls=ls, alpha=0.9, zorder=5))
        ax.text(c, 0.5 * (z0 + z1), lab, fontsize=8, ha="center", va="center", zorder=6)
    ax.add_patch(Rectangle((-T - h, -1.6), 2 * h, 3.0, fc=AL, ec="k", lw=0.7, ls=":", alpha=0.35))
    ax.annotate("", xy=(-T, z0 - 0.15), xytext=(-T, 1.5), arrowprops=dict(arrowstyle="->", color="#b00020", lw=1.4))
    ax.text(-T - 0.8, 3.4, "lower the drum:\nthe lug comes up\nthrough the opening", fontsize=7.5, color="#b00020", ha="right")
    ax.annotate("", xy=(0.0, 12.2), xytext=(-T, 12.2), arrowprops=dict(arrowstyle="->", color="#b00020", lw=1.4))
    ax.text(-T / 2, 12.35, "2  turn the drum 30 deg clockwise (seen from above): the lug slides over the shelf and the foot to the stop block", fontsize=8, color="#b00020", ha="center", va="bottom", zorder=12)
    ax.text(h + ww / 2, 7.6, "stop\nblock", fontsize=7.5, color="white", ha="center", va="center")
    ax.text(0.0, 3.8, "foot (3.0 thick,\nr 54.6 to the wall)", fontsize=7.5, color="white", ha="center", va="center")
    ax.text(0.5 * (s0 + s1) + 1.0, 3.6, "lead shelf\n(r %.1f to the wall)" % R4["shelf_r"], fontsize=7.5, color="white", ha="center", va="center")
    ax.text(-52.0, 7.2, "rail: closed arc,\nno lug can enter", fontsize=7.5, color="white", ha="center", va="center")
    ax.text(28.0, 7.2, "rail", fontsize=7.5, color="white", ha="center", va="center")
    ax.text(-25.0, 9.45, "ring beam: underside z 8.7 = landing face while turning (0.4 over the lug)", fontsize=7.5, color="white", ha="center", va="center")
    dim(ax, (-T - h - sl, 1.0), (-T + h + sl, 1.0), "opening %.0f deg (lug %.0f deg + 2 + 2); %.0f deg for the %.0f deg key lug" % (2 * h + 2 * sl, 2 * h, max(R4["lug_w_deg"]) + 2 * sl, max(R4["lug_w_deg"])), off=(0, -0.55))
    dim(ax, (s0, 1.9), (s1, 1.9), "shelf %.0f deg" % (s1 - s0), off=(0, -0.45))
    dim(ax, (s1, 1.9), (h, 1.9), "foot %.0f deg" % (h - s1), off=(0, -0.45))
    dim(ax, (s0, fz1 + 0.05), (s0 + la, fz1 + 0.05), "lead-in %.1f x %.0f deg" % (ld, la), off=(0, 0.45), fs=7)
    ax.text(26.0, 3.6, "nothing here below z 5.3:\nthe air passes", fontsize=7.5, color="#0277bd", ha="center", va="center")
    ax.set_xlim(-62, 38)
    ax.set_ylim(-1.8, 13.3)
    ax.set_ylabel("z (mm)")
    ax.set_title("Unrolled at r 58: the drum's claw (dark) seen from the axis; the hub's lug (grey) moves to the right when the drum is turned clockwise seen from above. "
                 "1 deg = 1.0 mm", fontsize=9)
    ax.grid(True, lw=0.3, alpha=0.5)
    # ---- lower panel: at the ball track r 47.8 (hub fixed; the ball moves to the left = towards smaller angles)
    ax = a2
    ztr = P["hub_top_z"]
    d0, d1 = R4["ramp_deg"]
    k = 3.14159 / 180.0 * R4["track_r"]                      # mm per degree
    zlow = R4["ramp_low_z"]
    dt = R4["detent"]
    from math import atan, degrees, cos, sin
    lh, dp = dt["flank_len"] * cos(radians(dt["flank_deg"])), dt["flank_len"] * sin(radians(dt["flank_deg"]))
    e_top = dt["rest"] / k
    e_bot = e_top - lh / k
    e_back = e_bot - dp / k
    ax.add_patch(Polygon([(-10, 1.2), (-10, ztr), (e_back, ztr), (e_bot, ztr - dp), (e_top, ztr), (d0, ztr), (d1, zlow), (d1, 1.2)], closed=True, fc=AL, ec="k", lw=0.8))
    ax.plot([d1, 34], [2.22, 2.22], color="k", lw=0.8)
    ax.text(24.0, 1.9, "flange top between the blocks at r %.1f: z 2.22" % R4["track_r"], fontsize=7.5, ha="center")
    zb0 = R4["boss"][2]
    pl = R4["plunger"]
    hb = R4["boss"][1] / 2 / k
    zbody = ztr + R4["stop_play"]
    from matplotlib.patches import Ellipse
    for c, dz, lab, al in ((30.0, -0.4, "A  free: the drum rides\n0.4 low on the lug tops", 0.45), (13.2, -0.4, "B  meets the ramp", 0.45),
                           (7.5, 0.0, "C  up the ramp:\nlifts the drum, then loads", 0.45), (0.0, 0.0, "D  on the flank:\nclack, stop", 1.0)):
        zball = zbody + dz - pl["travel"] + pl["ball_d"] / 2
        if lab.startswith("C"):
            zball = ztr - (ztr - zlow) * (c - d0) / (d1 - d0) + pl["ball_d"] / 2
        if lab.startswith("D"):
            zball = ztr - 0.122 + pl["ball_d"] / 2
        ax.add_patch(Rectangle((c - hb, zb0 + dz), 2 * hb, 2.6, fc=NY, ec="k", lw=0.6, alpha=al, zorder=5))
        ax.add_patch(Rectangle((c - 2.0 / k, zbody + dz), 4.0 / k, 2.6 + zb0 - zbody, fc=ST, ec="k", lw=0.5, alpha=al, zorder=6))
        ax.add_patch(Ellipse((c, zball), pl["ball_d"] / k, pl["ball_d"], fc="#e8e8ea", ec="k", lw=0.7, alpha=al, zorder=7))
        ax.text(c, zb0 + 2.9, lab, fontsize=7.5, ha="center", va="bottom")
    ax.annotate("", xy=(1.5, 8.6), xytext=(29.0, 8.6), arrowprops=dict(arrowstyle="->", color="#b00020", lw=1.4))
    ax.text(15.0, 8.7, "the ball moves with the drum (clockwise seen from above)", fontsize=8, color="#b00020", ha="center", va="bottom")
    dim(ax, (d0, 1.5), (d1, 1.5), "ramp %.0f deg = %.1f mm, rises %.2f (%.1f deg)" % (d1 - d0, (d1 - d0) * k, ztr - zlow, degrees(atan((ztr - zlow) / ((d1 - d0) * k)))), off=(0, -0.42))
    dim(ax, (-10, 2.6), (d0, 2.6), "track z 3.7 (hub top plane)", off=(0, 0.42))
    note(ax, (0.5 * (e_top + e_bot), ztr - 0.2), (-9.5, 0.2), "detent: flank 15 deg, %.1f long (%.2f deep), then a 45 deg back face;\nthe ball rests %.2f mm past the flank's top edge when the stop block meets the lug" % (dt["flank_len"], dp, dt["rest"]))
    note(ax, (2.0 / k, zbody), (-9.0, 6.6), "body end %.2f over the track:\nthe down stop (one eighth of a turn)" % R4["stop_play"])
    ax.text(-9.5, 1.45, "tongue of the hub block (-10 to +14 deg)", fontsize=8, color="k")
    ax.set_xlim(-12, 36)
    ax.set_ylim(-0.3, 9.6)
    ax.set_xlabel("angle from the block's centre (deg); 1 deg = %.2f mm at r %.1f" % (k, R4["track_r"]))
    ax.set_ylabel("z (mm)")
    ax.set_title("Unrolled at r %.1f: the ball of the spring plunger on the hub's tongue: free, ramp, track, detent flank (the plunger and boss belong to the drum)" % R4["track_r"], fontsize=9)
    ax.grid(True, lw=0.3, alpha=0.5)
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, "fig_developed.png"))
    plt.close(fig)


if __name__ == "__main__":
    section()
    developed()
    print("wrote fig_section.png, fig_developed.png")
