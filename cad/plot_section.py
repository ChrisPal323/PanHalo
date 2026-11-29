#!/usr/bin/env python3
"""Quick 2-D check plot (V2 cut_xz format or V3 outlines_rz format) of the y = 0 section from section_profiles.json (matplotlib, no Blender).

    python3 plot_section.py out_v2/section_profiles.json out_v2/section_check.png [--zoom]

Draws the true cut loops (cut_xz) of every part, filled with a colour per material.  This is a
diagnostic for the CAD engineer, not the labelled marketing/engineering diagram.
"""
import json
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Polygon  # noqa: E402

COL = {
    "glass": "#9fd3e0", "silicone_black": "#222222", "silicone_dark": "#3a3a3d", "silicone_grey": "#8a8d91",
    "steel_brushed": "#7f8a99", "steel": "#9aa3ad", "steel_mesh": "#4a4f57", "white": "#d8d6cf",
    "filter_white": "#c9b458", "carbon": "#111111", "accent": "#f26b1d", "matte_black": "#101012",
    "satin_black": "#2b2b30", "graphite": "#4b4e55", "fan_grey": "#2f66c2", "copper": "#c87a4a",
    "pcb": "#16803c", "silicone_warm": "#6b655e", "shell_graphite": "#3a3c40", "interior_dark": "#141414", "steel_black_pvd": "#2a2c30",
    "satin_graphite": "#55585e", "light_warm": "#ffd28a", "light_off": "#e6e2d8", "cell": "#2c64b8", "halo": "#ffa64d", "pan_iron": "#555555", "food": "#8a4a2a",
}


def main():
    src, dst = sys.argv[1], sys.argv[2]
    zoom = "--zoom" in sys.argv
    data = json.load(open(src))
    fig, ax = plt.subplots(figsize=(16, 9 if not zoom else 12), dpi=150)
    ROLE = {"fresh_air": "#2f5fc0", "fume": "#c0452a", "filter": "#d8c27e", "fan": "#6e4ca0", "electronics": "#2a8a4a",
            "body": "#6a6560", "dome": None, "context": "#9a9a9a"}
    sheet = []                                          # thin sheet-metal parts: drawn last with a >= 1 mm stroke
    SHEET = ("basket", "mesh_sleeve", "rim_trim", "guard")
    for p in data["parts"]:
        if zoom and p["group"] == "context":
            continue
        if "outlines_rz" in p and p["name"] in SHEET:
            sheet += p["outlines_rz"]
            continue
        if "outlines_rz" in p:                          # V3 format: right-half r-z outlines, mirrored
            col = ROLE.get(p.get("role")) or COL.get(p["material"], "#888888")
            if p["name"] == "cart_honeycomb":
                col = "#222222"
            for lp in p["outlines_rz"] + p.get("features_rz", []):
                for sgn in (1, -1):
                    ax.add_patch(Polygon([(sgn * r, z) for r, z in lp], closed=True, facecolor=col, edgecolor="k", linewidth=0.25,
                                         alpha=0.6 if lp in p.get("features_rz", []) else 1.0))
            continue
        for lp in p["cut_xz"]:
            ax.add_patch(Polygon(lp, closed=True, facecolor=COL.get(p["material"], "#888888"), edgecolor="k", linewidth=0.25))
    ax.set_aspect("equal")
    if zoom:
        ax.set_xlim(-80, 80)
        ax.set_ylim(-46, 64)
    else:
        ax.set_xlim(-175, 175)
        ax.set_ylim(-135, 70)
    # 1 mm at drawing scale, in points
    fig.canvas.draw()
    bb = ax.get_window_extent()
    pt_per_mm = bb.width / (ax.get_xlim()[1] - ax.get_xlim()[0]) * 72.0 / fig.dpi
    for lp in sheet:
        for sgn in (1, -1):
            ax.add_patch(Polygon([(sgn * r, z) for r, z in lp], closed=True, facecolor="#46607f", edgecolor="#46607f",
                                 linewidth=max(1.0, pt_per_mm * 1.0), joinstyle="round"))
    ax.axhline(0, color="r", lw=0.3, ls=":")
    ax.axvline(0, color="r", lw=0.3, ls="-.")
    ax.grid(True, lw=0.2, alpha=0.5)
    ax.set_xlabel("x (mm)")
    ax.set_ylabel("z (mm), 0 = glass top at hole edge")
    ax.set_title("%s - section y = 0" % data.get("model", "PanHalo V2 (%s handle)" % data.get("handle", "?")))
    fig.tight_layout()
    fig.savefig(dst)
    print("wrote", dst)


if __name__ == "__main__":
    main()
