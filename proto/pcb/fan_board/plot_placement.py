"""Draw reports/board_dump.json: top and bottom faces (bottom seen from above), pads coloured by net class."""
import json, math, os, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from shapely.geometry import Polygon
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
d = json.load(open(os.path.join(HERE, "reports", "board_dump.json")))
POW = {"VBAT_SW": "red", "GND": "#555", "+9V": "orange", "9V_FUSED": "orange", "TSTAT_OUT": "orange", "VM": "magenta",
       "MOT_U": "blue", "MOT_V": "blue", "MOT_W": "blue", "SW_STEPUP": "brown", "+3V3_SW": "green"}
fig, axs = plt.subplots(1, 2, figsize=(18, 9))
extra = json.load(open(os.path.join(HERE, "reports", "plot_extra.json"))) if os.path.exists(os.path.join(HERE, "reports", "plot_extra.json")) else {}
for ax, face in zip(axs, "FB"):
    for ring in d["outline"]:
        xs, ys = zip(*ring); ax.plot(xs, ys, "k-", lw=1)
    t = [math.radians(a) for a in range(361)]
    ax.plot([26 * math.cos(a) for a in t], [26 * math.sin(a) for a in t], "--", color="grey", lw=0.6)
    ax.plot([15 * math.cos(a) for a in t], [15 * math.sin(a) for a in t], ":", color="orange", lw=0.8)
    for ref, p in d["parts"].items():
        if p["side"] != face:
            continue
        if p["crt"]:
            xs, ys = zip(*p["crt"]); ax.fill(xs, ys, fc="#ffe9a8", ec="#c90", lw=0.5, alpha=0.6)
        for pd in p["pads"]:
            if len(pd["poly"]) > 2:
                xs, ys = zip(*pd["poly"]); ax.fill(xs, ys, fc=POW.get(pd["net"].lstrip("/"), "#9cf"), ec="none", alpha=0.9)
        x, y = p["xy"]
        ax.text(x, y, ref, fontsize=6, ha="center", va="center", color="k", weight="bold")
        if ref in ("U1", "U2", "U3", "U4", "U5", "U6") and "pins" in sys.argv:
            for pd in p["pads"]:
                if pd["num"] and not pd["tht"]:
                    ax.text(pd["xy"][0], pd["xy"][1], pd["num"], fontsize=3.5, ha="center", va="center")
    for poly in extra.get(face, []):
        xs, ys = zip(*poly); ax.fill(xs, ys, fc="none", ec="red", lw=0.6, ls="--")
    ax.set_aspect("equal"); ax.set_xlim(-27, 27); ax.set_ylim(-27, 27); ax.grid(alpha=0.3)
    ax.set_title("TOP" if face == "F" else "UNDERSIDE (seen from above, through the board)")
plt.tight_layout()
plt.savefig(os.path.join(HERE, "reports", "placement.png"), dpi=110)
