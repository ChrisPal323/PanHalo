#!/usr/bin/env python3
"""python3 plot_copper.py [--drc reports/drc.json] -> reports/copper.png (four layers, DRC markers)."""
import json, os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "reports", "copper_dump.json")))
drc = None
if "--drc" in sys.argv:
    drc = json.load(open(sys.argv[sys.argv.index("--drc") + 1]))
cols = {"F.Cu": "#c0392b", "In1.Cu": "#27ae60", "In2.Cu": "#8e44ad", "B.Cu": "#2980b9"}
fig, axs = plt.subplots(2, 2, figsize=(16, 16))
for ax, layer in zip(axs.flat, ("F.Cu", "In2.Cu", "B.Cu", "In1.Cu")):
    ax.set_aspect("equal"); ax.set_xlim(-26, 26); ax.set_ylim(-26, 26)
    ax.add_patch(Circle((0, 0), 25.0, fill=False))
    for (a, b, w, l, n, lk) in d["tracks"]:
        if l == layer:
            ax.plot([a[0], b[0]], [a[1], b[1]], color=cols[l], lw=max(0.3, w * 3), alpha=0.8 if lk else 0.6, solid_capstyle="round")
    for x, y, n in d["vias"]:
        ax.add_patch(Circle((x, y), 0.3, color="k"))
    for x, y, ref, n, side in d["pads"]:
        if (side == "F") == (layer == "F.Cu") or layer in ("In1.Cu", "In2.Cu"):
            ax.plot(x, y, ".", ms=1.5, color="#999")
    if drc:
        for v in drc["unconnected_items"]:
            pts = [(it["pos"]["x"] - 50, 50 - it["pos"]["y"]) for it in v["items"]]
            if len(pts) == 2:
                ax.plot([pts[0][0], pts[1][0]], [pts[0][1], pts[1][1]], color="orange", lw=1.2)
        for v in drc["violations"]:
            if v["type"] in ("clearance", "shorting_items", "annular_width", "hole_to_hole", "items_not_allowed", "connection_width"):
                p = v["items"][0]["pos"]
                ax.plot(p["x"] - 50, 50 - p["y"], "x", color="red", ms=8)
    ax.set_title(layer); ax.grid(True, lw=0.2)
fig.tight_layout(); fig.savefig(os.path.join(HERE, "reports", "copper.png"), dpi=55)
print("written")
