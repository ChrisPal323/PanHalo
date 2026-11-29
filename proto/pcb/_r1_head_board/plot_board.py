#!/usr/bin/env python3
"""Draw the head board (top and bottom, both seen from the top) from reports/board_dump.json, with the
mechanical zones of DESIGN.md section 2 marked, to check the placement by eye. Host Python with matplotlib.

    python3 plot_board.py [--labels] [--out reports/layout_check.png]
"""
import argparse
import json
import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Circle, Polygon, Rectangle  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument("--labels", action="store_true")
ap.add_argument("--out", default=os.path.join(HERE, "reports", "layout_check.png"))
ap.add_argument("--dump", default=os.path.join(HERE, "reports", "board_dump.json"))
ap.add_argument("--dpi", type=int, default=110)
a = ap.parse_args()
d = json.load(open(a.dump))

HOLES = [(37 * math.cos(math.radians(t)), 37 * math.sin(math.radians(t))) for t in (60, 120, 240, 300)]
NETCOL = {"GND": "#3a7d44", "+3V3": "#c0392b", "VBAT_SW": "#e67e22", "BAT_P": "#d35400", "BAT_RAW_P": "#a04000",
          "BAT_RAW_N": "#7f8c8d", "VSYS": "#8e44ad", "VBUS": "#2980b9", "+3V3_SW": "#e84393", "BAT_RAW_N2": "#000"}


def netcol(n):
    n = n.lstrip("/")
    return NETCOL.get(n, "#b08d57")


fig, axes = plt.subplots(1, 2, figsize=(20, 10))
for ax, side, title in ((axes[0], "F", "TOP side (seen from the top)"),
                        (axes[1], "B", "BOTTOM side (seen from the top, through the board)")):
    ax.set_aspect("equal")
    ax.set_xlim(-44, 44)
    ax.set_ylim(-44, 44)
    ax.set_title(title)
    th = [math.radians(a) for a in range(0, 361)]
    xs = [41 * math.cos(a) for a in th]
    ys = [min(41 * math.sin(a), 40.6) for a in th]
    ax.plot(xs, ys, lw=1.5, color="k")
    ax.add_patch(Circle((0, 0), 41.5, fill=False, lw=0.6, ls=":", color="k"))
    for hx, hy in HOLES:
        ax.add_patch(Circle((hx, hy), 1.6, fill=True, color="k"))
        ax.add_patch(Circle((hx, hy), 4.0 if side == "F" else 4.5, fill=False, ls="--", color="r"))
    if side == "B":
        ax.add_patch(Rectangle((-39, -10), 71, 20, fill=True, alpha=0.08, color="b"))
        ax.add_patch(Rectangle((-40, -11), 81, 22, fill=False, ls="--", color="b"))
        ax.text(-37, -9.2, "battery pack under the board (strip |y| < 11: no parts but TH1)", fontsize=7, color="b")
        ax.add_patch(Rectangle((32, -10), 8, 20, fill=False, ls=":", color="b"))
        ax.text(32.3, 10.0, "lead bend", fontsize=6, color="b")
        ax.add_patch(Rectangle((13.3, 11.0), 9.2, 10.3, fill=True, alpha=0.10, color="m"))
        ax.add_patch(Rectangle((4.0, 11.0), 9.3, 10.3, fill=False, ls=":", color="m"))
        ax.text(13.6, 12.0, "J1 plug", fontsize=6, color="m")
        ax.text(4.3, 12.0, "lead approach", fontsize=5.5, color="m")
    else:
        ax.add_patch(Circle((0, 0), 22.6, fill=False, ls="--", color="g"))
        ax.text(-6, 23.0, "button cap", fontsize=7, color="g")
        for r in (38.5, 43):
            ax.add_patch(Circle((0, 0), r, fill=False, ls=":", color="orange"))
    ax.add_patch(Rectangle((-9.5, -41), 19, 41 - 33.55, fill=False, ls="--", lw=0.8, color="c"))
    for z in d["zones"]:
        lay = "F.Cu" if side == "F" else "B.Cu"
        if z["rule_area"]:
            if lay in z["layers"]:
                for ol in z["outline"]:
                    ax.add_patch(Polygon(ol, closed=True, fill=False, ls="--", lw=0.8, color="m"))
            continue
        for poly in z["filled"].get(lay, []):
            ax.add_patch(Polygon(poly, closed=True, fill=True, alpha=0.25, lw=0, color=netcol(z["net"])))
    for t in d["tracks"]:
        if t["layer"] != side:
            continue
        ax.plot([t["a"][0], t["b"][0]], [t["a"][1], t["b"][1]], lw=max(0.4, t["w"] * 3.2), solid_capstyle="round",
                color=netcol(t["net"]), alpha=0.9)
    for v in d["vias"]:
        ax.add_patch(Circle(v["xy"], v["d"] / 2, color="#555", zorder=4))
    for fp in d["footprints"]:
        on = fp["side"] == side
        for p in fp["pads"]:
            if not (on or p["hole"]):
                continue
            for poly in p["poly"]:
                ax.add_patch(Polygon(poly, closed=True, fill=True, color="#d4a017" if on else "#999", alpha=0.9,
                                     lw=0, zorder=3))
        if not on:
            continue
        for poly in fp["courtyard"]:
            ax.add_patch(Polygon(poly, closed=True, fill=False, lw=0.5, color="#444", zorder=5))
        if a.labels:
            ax.text(fp["xy"][0], fp["xy"][1], fp["ref"], fontsize=5.5, ha="center", va="center", zorder=6,
                    color="navy")
    ax.grid(True, lw=0.2)
plt.tight_layout()
os.makedirs(os.path.dirname(a.out), exist_ok=True)
plt.savefig(a.out, dpi=a.dpi)
print("wrote", a.out)
