"""python3 plot_labelled.py -> fab/plots/connectors_labelled.png: what plugs in where, for the founder.
Left: top face seen from above. Right: underside seen from BELOW (as you hold the board to plug things in), so left
and right are swapped against the left picture. Data: reports/board_dump.json (written by build_board.py place)."""
import json
import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Circle, Polygon as MPoly  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "reports", "board_dump.json")))
LAB = {"J1": "J1\nPACK\nPH plug", "J2": "J2 PACK WIRES\n(Jauch / bench)", "J3": "J3 FAN SUPPLY\nto fan board",
       "J4": "J4 USB-C", "J5": "J5\nHEAD\nCABLE", "U1": "U1 controller\n(ESP32-C3)",
       "BZ1": "BZ1\nbuzzer", "SW1": "SW1\nbutton", "RT2": "RT2", "TH1": "TH1"}
# arrows: where the plug or wire comes from (board frame, seen from above)
ARROW = {"J1": ((15.7, -36.0), (15.7, -30.2)), "J2": ((-1.5, 26.2), (-5.8, 26.2)), "J3": ((1.5, 26.2), (5.8, 26.2)),
         "J4": ((0.0, 44.0), (0.0, 38.4))}
POLE = {"J2": [("+", -8.65, 24.15), ("-", -8.65, 28.15)], "J3": [("+", 8.65, 28.15), ("-", 8.65, 24.15)],
        "J1": [("+", 16.69, -20.9), ("-", 14.69, -20.9)], "J5": [("1", 11.6, -31.42), ("6", 11.6, -25.17)]}
TP = {"TP1": "GND", "TP2": "GND", "TP3": "VBAT", "TP4": "VSYS", "TP5": "3V3", "TP6": "VBUS", "TP7": "3V3SW",
      "TP8": "VBSW", "TP9": "FANEN", "TP10": "SDA", "TP11": "SCL", "TP12": "SPD", "TP13": "FG", "TP14": "EN",
      "TP15": "IO9", "TP16": "BOOT", "TP17": "GND", "TP18": "EN", "TP19": "GND"}

fig, axs = plt.subplots(1, 2, figsize=(16, 8.2))
for ax, face in zip(axs, "FB"):
    m = -1.0 if face == "B" else 1.0           # underside seen from below: mirror x

    def X(x):
        return m * x
    ax.add_patch(Circle((0, 0), 37.3, fc="#263238" if face == "F" else "#37474f", alpha=0.18, ec="k"))
    for a in d["slots"]:
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        pts = [(X(r * ca - v * sa), r * sa + v * ca) for r, v in ((23.1, -1.7), (26.5, -1.7), (26.5, 1.7), (23.1, 1.7))]
        ax.add_patch(MPoly(pts, fc="white", ec="k"))
    if face == "B":
        band = MPoly([(-37.3, -21.9), (37.3, -21.9), (37.3, 21.9), (-37.3, 21.9)], fc="#90caf9", alpha=0.35, ec="none")
        ax.add_patch(band)
        band.set_clip_path(Circle((0, 0), 37.3, transform=ax.transData))
        ax.text(0, 12.0, "over the battery pack: no parts\n(only the two flat sensors RT2, TH1)", ha="center", fontsize=8,
                color="#0d47a1")
        ax.add_patch(MPoly([(X(-14.3), -21.9), (X(-5.5), -21.9), (X(-5.5), -37.5), (X(-14.3), -37.5)], fc="none",
                           ec="red", ls=":", lw=1.2))
        ax.text(X(-9.9), -37.0, "antenna:\nno metal", ha="center", fontsize=6.5, color="red")
    for ref, p in d["parts"].items():
        if p["side"] != face or not p["crt"]:
            continue
        xs, ys = zip(*p["crt"])
        big = ref in LAB or ref.startswith("H")
        ax.add_patch(MPoly([(X(x), y) for x, y in zip(xs, ys)], fc="#ffcc80" if ref.startswith(("J", "BZ")) else "#e0e0e0",
                           ec="#555", lw=0.6, alpha=0.95 if big else 0.5))
        x, y = p["xy"]
        if ref in LAB:
            ax.text(X(x), y, LAB[ref], ha="center", va="center", fontsize=7.5 if ref.startswith("J") else 6.5,
                    weight="bold" if ref.startswith("J") else "normal")
        if ref in TP:
            ax.plot([X(x)], [y], "o", color="gold", ms=6, mec="k")
            ax.text(X(x), y + 1.2, TP[ref], ha="center", fontsize=6.5)
        if face == "B" and ref in ARROW:
            (x0, y0), (x1, y1) = ARROW[ref]
            ax.annotate("", xy=(X(x1), y1), xytext=(X(x0), y0), arrowprops=dict(arrowstyle="-|>", color="red", lw=2))
        if face == "B" and ref in POLE:
            for t, px, py in POLE[ref]:
                ax.text(X(px), py, t, ha="center", va="center", fontsize=8, color="darkred", weight="bold")

    for hx, hy in ((24.7, 24.7), (-24.7, 24.7), (-24.7, -24.7), (24.7, -24.7)):
        ax.add_patch(Circle((hx, hy), 1.2, fc="white", ec="k"))
    if face == "B":
        ax.text(X(9.2), -39.5, "J5: plug pushed in from below\n(straight at you in this view)", ha="center", fontsize=7,
                color="red")
    ax.text(0, -41.5, "FRONT of the head (toward the cook)", ha="center", fontsize=9)
    ax.text(0, 41.0, "BACK of the head (USB-C side)", ha="center", fontsize=9)
    ax.set_aspect("equal")
    ax.set_xlim(-44, 44)
    ax.set_ylim(-44, 46)
    ax.axis("off")
    ax.set_title("TOP FACE, seen from above (light ring, button cap)" if face == "F" else
                 "UNDERSIDE, seen from BELOW, as you hold it to plug in (left and right swapped)", fontsize=10)
fig.text(0.5, 0.02, "red arrows: where each plug or wire goes in. Gold dots: test pads with their labels on the board. "
         "ONE PACK ONLY: J1 or J2, never both.", ha="center", fontsize=9)
os.makedirs(os.path.join(HERE, "fab", "plots"), exist_ok=True)
plt.savefig(os.path.join(HERE, "fab", "plots", "connectors_labelled.png"), dpi=90, bbox_inches="tight")
print("written")
