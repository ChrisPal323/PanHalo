"""reports/fan_board_labelled.png: the founder's picture of what plugs in where (top) and the underside pads."""
import json, math, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "reports", "board_dump.json")))
LAB = {"J1": "J1 MOTOR\n(3 leads, any order)", "J2": "J2 SUPPLY\nred +  black -", "J3": "J3 THERMOSTAT\n(2 leads)",
       "J4": "J4 HEAD CABLE (6)", "J5": "J5 DRUM CABLE (5)", "J6": "J6 EXHAUST\nPROBE (2)", "U1": "U1 motor\ndriver",
       "U2": "U2 step-up", "U3": "U3 e-fuse", "L1": "L1", "H1": "screw", "H2": "screw", "H3": "screw"}
ARROW = {"J1": ((10.35, 1.2), (10.35, 3.6)), "J2": ((-0.1, 23.0), (-0.1, 18.8)), "J3": ((-10.75, -1.0), (-10.75, -3.2)),
         "J4": ((3.8, -22.5), (3.8, -16.5)), "J5": ((15.3, -16.0), (15.3, -10.0)), "J6": ((-24.0, 0.0), (-18.9, 0.0))}
TP = {"TP1": "VBAT", "TP2": "9V", "TP3": "9VF", "TP4": "VM", "TP5": "GND", "TP6": "GND", "TP7": "3V3", "TP8": "AVDD",
      "TP9": "SDA", "TP10": "SCL", "TP11": "FG", "TP12": "SPD", "TP13": "DRVOFF", "TP14": "SOX", "TP15": "EFEN", "TP16": "HALL",
      "TP17": "BUCK", "TP18": "TEST", "P1": "ESC U", "P2": "ESC V", "P3": "ESC W", "P4": "ESC VM", "P5": "ESC GND", "P6": "ESC SPD"}
fig, axs = plt.subplots(1, 2, figsize=(16, 8.4))
for ax, face in zip(axs, "FB"):
    for k, ring in enumerate(d["outline"]):
        xs, ys = zip(*ring)
        if k == 0:
            ax.fill(xs, ys, fc="#2e7d32" if face == "F" else "#1b5e20", alpha=0.25, ec="k")
        else:
            ax.fill(xs, ys, fc="white", ec="k", zorder=3)         # the lead slot (a hole)
    if face == "F":
        ax.text(12.5, 0.2, "SLOT: motor and\nthermostat leads\ncome up here", ha="center", va="center", fontsize=6.5, zorder=4)
        ax.plot([16.5, 16.5, -8.75], [-2.4, -2.2, -2.2], ls="--", color="purple", lw=1.5, zorder=4)
        ax.annotate("", xy=(-8.75, -3.3), xytext=(-8.75, -2.2), arrowprops=dict(arrowstyle="-|>", color="purple", lw=1.5), zorder=4)
        ax.plot([-12.75, -12.75], [-2.2, -3.3], ls="--", color="purple", lw=1.5, zorder=4)
        ax.plot([-12.75, -8.75], [-2.2, -2.2], ls="--", color="purple", lw=1.5, zorder=4)
        ax.text(2.0, -1.4, "thermostat leads lie across the top (dashed)", fontsize=6.5, color="purple", ha="center", zorder=4)
    for ref, p in d["parts"].items():
        if p["side"] != face:
            continue
        if p["crt"]:
            xs, ys = zip(*p["crt"])
            big = ref in LAB
            ax.fill(xs, ys, fc="#ffcc80" if ref.startswith("J") else "#e0e0e0", ec="#555", lw=0.6, alpha=0.95 if big else 0.6)
        x, y = p["xy"]
        if ref in LAB and face == "F":
            ax.text(x, y, LAB[ref], ha="center", va="center", fontsize=8, weight="bold")
        if ref in TP:
            ax.plot([x], [y], "o", color="gold", ms=6, mec="k")
            ax.text(x, y + 1.1, TP[ref], ha="center", fontsize=6.5)
        if face == "F" and ref in ARROW:
            (x0, y0), (x1, y1) = ARROW[ref]
            ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", color="red", lw=2))
    ax.set_aspect("equal"); ax.set_xlim(-27, 27); ax.set_ylim(-27, 27); ax.axis("off")
    ax.set_title("TOP (as it sits in the neck; back of the lid at the top)" if face == "F" else
                 "UNDERSIDE, seen through the board from above (pads for tests and the fall-back speed controller)", fontsize=10)
axs[0].text(0, -26.5, "red arrows: where each wire or plug goes in", ha="center", fontsize=8, color="red")
plt.tight_layout()
plt.savefig(os.path.join(HERE, "reports", "fan_board_labelled.png"), dpi=100)
print("written")
