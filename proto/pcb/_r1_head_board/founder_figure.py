#!/usr/bin/env python3
"""The founder's picture of the head board: what plugs in where, the buttons, and every test pad, on both
sides, from reports/board_dump.json (host Python with matplotlib).

    kpython board_dump.py; python3 founder_figure.py       -> docs/head_board_connections.png
"""
import json
import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Circle, Polygon, Rectangle  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "reports", "board_dump.json")))
FP = {f["ref"]: f for f in d["footprints"]}
OUT = os.path.join(HERE, "docs", "head_board_connections.png")


def pad(ref, num):
    return next(p["xy"] for p in FP[ref]["pads"] if p["num"] == str(num))


TP = {"TP1": "GND", "TP2": "GND", "TP3": "BAT_P (cell after fuse)", "TP4": "VSYS", "TP5": "+3V3",
      "TP6": "VBUS (USB 5 V)", "TP11": "CHG_CE", "TP12": "PGOOD", "TP13": "CHG", "TP14": "TS (charger NTC)",
      "TP20": "GND"}

fig, axes = plt.subplots(1, 2, figsize=(17, 8.8))
for ax, side, title in ((axes[0], "F", "TOP side (under the top cap), seen from above"),
                        (axes[1], "B", "BOTTOM side (faces the battery), seen from BELOW")):
    mir = -1 if side == "B" else 1        # the bottom is drawn as seen from below (mirrored in x)
    ax.set_aspect("equal")
    ax.set_xlim(-47, 47)
    ax.set_ylim(-47, 47)
    ax.axis("off")
    ax.set_title(title, fontsize=12)
    th = [math.radians(a) for a in range(0, 361)]
    ax.fill([41 * math.cos(a) for a in th], [min(41 * math.sin(a), 40.6) for a in th], color="#1f5f3a", alpha=0.18)
    ax.plot([41 * math.cos(a) for a in th], [min(41 * math.sin(a), 40.6) for a in th], color="k", lw=1.2)
    for t in (60, 120, 240, 300):
        hx, hy = 37 * math.cos(math.radians(t)), 37 * math.sin(math.radians(t))
        ax.add_patch(Circle((mir * hx, hy), 1.6, color="k"))
    ax.annotate("BACK of the lid (USB-C)", (0, 44.5), ha="center", fontsize=9)
    ax.annotate("FRONT (toward the cook)", (0, -45.5), ha="center", fontsize=9)
    for f in d["footprints"]:
        on = f["side"] == side
        for p in f["pads"]:
            if on or p["hole"]:
                for poly in p["poly"]:
                    ax.add_patch(Polygon([(mir * x, y) for x, y in poly], closed=True,
                                         color="#c9a227" if on else "#aaa", lw=0))
        if on:
            for poly in f["courtyard"]:
                ax.add_patch(Polygon([(mir * x, y) for x, y in poly], closed=True, fill=False, lw=0.4, color="#333"))

    def label(xy, s, dx, dy, color="navy", fs=8.5):
        x, y = xy
        ax.annotate(s, (mir * x, y), (mir * x + dx, y + dy), fontsize=fs, color=color, ha="center", va="center",
                    arrowprops=dict(arrowstyle="-", lw=0.6, color=color),
                    bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=color, lw=0.6))
    if side == "F":
        label(FP["SW1"]["xy"], "USER BUTTON (SW1)", 0, -30, "darkred", 10)
        label(FP["SW2"]["xy"], "BOOT (SW2)", -14, 12, "darkred")
        label(FP["SW3"]["xy"], "RESET (SW3)", 8, 13, "darkred")
        for ref, lab in TP.items():
            if ref == "TP3":
                continue
            x, y = FP[ref]["xy"]
            ax.text(x, y + 1.3, f"{ref}\n{lab}", fontsize=5.6, ha="center", va="bottom", color="#003")
        ax.add_patch(Circle((0, 0), 22.6, fill=False, ls="--", lw=0.8, color="g"))
        ax.text(-21, 21, "button cap Ø44", fontsize=7, color="g")
        for f in d["footprints"]:
            if f["ref"].startswith("D") and f["ref"] != "D20":
                x, y = f["xy"]
                ax.add_patch(Circle((x, y), 0.9, color={"WHITE": "#bbb", "AMBER": "orange", "RED": "red"}.get(
                    f["value"], "#bbb"), zorder=5))
        ax.text(-44, -40, "18 light-ring LEDs at r 39.5 (white, amber, red)", fontsize=7.5)
        label(pad("J2", 1), "J2 pins 1-12 show here\n(test points of the cable;\npin 1 = VBAT_SW at the right)", 19, 15, "purple", 7.5)
        label(pad("J1", 1), "J1 pins: 1 BAT+, 2 BAT-", 9, -12, "purple", 7.5)
        label(FP["TP3"]["xy"], "TP3 BAT_P", 13, 8, "#003", 7)
    else:
        x, y = pad("J1", 1)
        label((x, y), "J1 BATTERY (screw plug)\npin 1 = + RED, pin 2 = - BLACK\nplug pushes in toward the centre",
              -2, -21, "darkred", 8.5)
        x, y = pad("J2", 1)
        label((x, y), "J2 12-way cable to the power board\nPIN 1 HERE (VBAT_SW); pin 1 to pin 1",
              4, 9, "darkred", 8.5)
        x, y = pad("J3", 1)
        label((x, y), "J3 cell temperature probe\n(either way round)", 2, -12, "darkred", 8.5)
        label(FP["J4"]["xy"], "J4 USB-C: charge and flash", -16, 5, "darkred", 8.5)
        x, y = pad("JP1", 1)
        label((x, y), "JP1 BENCH ONLY\n(no shunt for cooking)", 10, -11, "darkred", 8)
        label(FP["U1"]["xy"], "ESP32-C3 module\n(antenna at the front edge)", -20, -6, "navy", 8)
        label(FP["TH1"]["xy"], "TH1 charger thermistor:\nfaces the pack through a gap pad", 8, -15, "navy", 8)
        ax.add_patch(Rectangle((-41, -11), 82, 22, fill=False, ls="--", lw=0.8, color="b"))
        ax.text(mir * 0 - 30, 12.0, "battery pack lies here (strip |y| < 11)", fontsize=7.5, color="b")
plt.tight_layout()
os.makedirs(os.path.dirname(OUT), exist_ok=True)
plt.savefig(OUT, dpi=110)
print("wrote", OUT)
