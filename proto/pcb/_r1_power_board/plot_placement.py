#!/usr/bin/env python3
"""Draw reports/placement.json (written by `PANHALO_STUDY=1 kpython make_board.py`) in the lid's CAD frame (board
centre 0,0; x right; y to the back of the lid), top side and bottom side (bottom seen FROM ABOVE, through the board),
and list the findings:
  - courtyard overlaps between parts on the same side;
  - courtyards outside the board (r 25, the wire notch, the motor-lead slot);
  - top parts inside the nut-driver keep-out (INTERFACES B3, r 5.0) and bottom parts inside the plate's screw islands
    (r 4.5);
  - bottom parts outside the plate's pockets (i.e. on an ISLAND, where the plate touches the board: PB-3);
  - the plugs of J3/J7 outside r 25.5 (INTERFACES B1);
  - bottom parts closer than 1.0 mm to a through-hole pad (hand soldering).

    python3 plot_placement.py [out.png]
"""
import json
import math
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Circle, Rectangle  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "reports", "placement.json")))
R = d["board"]["r"]
HW, R0 = d["board"]["notch_hw"], d["board"]["notch_r0"]
HPR = d["board"].get("hole_part_r", 5.0)
(SX, SY), SW, SL = d["board"]["slot"]
ISL = {}
isl_path = os.path.join(HERE, "islands.json")
if os.path.exists(isl_path):
    ISL = json.load(open(isl_path))          # name: [x0, y0, x1, y1] rectangles, CAD frame
PLUGS = {"J3": 2, "J7": 3}
fig, axs = plt.subplots(1, 2, figsize=(22, 11))
problems = []
th = [math.radians(a / 2) for a in range(0, 721)]


def in_notch(x, y):
    return abs(x) < HW and y < -R0


def in_slot(x0, y0, x1, y1):
    return x0 < SX + SW / 2 and x1 > SX - SW / 2 and y0 < SY + SL / 2 and y1 > SY - SL / 2


tht = []
for ref, f in d["fps"].items():
    for p in f["pads"]:
        if p.get("tht") and ref.startswith("J"):
            tht.append((ref, p["x"], p["y"], p["w"], p["h"]))

for ax, side in zip(axs, ("F", "B")):
    ax.plot([R * math.cos(t) for t in th], [R * math.sin(t) for t in th], "k-", lw=1.2)
    ax.add_patch(Rectangle((-HW, -R - 1), 2 * HW, R + 1 - R0, color="lightgrey", zorder=0))
    ax.add_patch(Rectangle((SX - SW / 2, SY - SL / 2), SW, SL, color="lightgrey", zorder=0))
    ax.add_patch(Circle((0, 0), 25.5, fill=False, ls=":", color="grey", lw=0.8))
    for name, (x0, y0, x1, y1) in ISL.items():
        ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, color="khaki", alpha=0.5, zorder=0))
        ax.text(x0 + 0.3, y1 - 0.8, name, fontsize=6, color="olive")
    for hn, (hx, hy) in d["holes"].items():
        ax.add_patch(Circle((hx, hy), 1.6, color="k"))
        ax.add_patch(Circle((hx, hy), 2.6, fill=False, color="orange", lw=0.8))
        ax.add_patch(Circle((hx, hy), HPR if side == "F" else 4.5, fill=False, color="red", lw=0.8, ls="--"))
    boxes = {}
    for ref, f in d["fps"].items():
        if not f["placed"] or ref.startswith("H") or ref.startswith("NT"):
            continue                       # net ties are copper only (no courtyard by design)
        is_j = ref.startswith("J")
        fside = f.get("side", "F")
        if fside != side and not is_j:
            continue
        x0, y0, x1, y1 = f["box"]
        if fside == side:
            boxes[ref] = (x0, y0, x1, y1)
        col = "tab:green" if is_j else ("tab:purple" if ref.startswith("TP") else "tab:blue")
        ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, lw=0.7, color=col,
                               ls="-" if fside == side else ":"))
        ax.text((x0 + x1) / 2, (y0 + y1) / 2, ref, ha="center", va="center", fontsize=6)
        for p in f["pads"]:
            ax.add_patch(Rectangle((p["x"] - p["w"] / 2, p["y"] - p["h"] / 2), p["w"], p["h"], color="orange",
                                   alpha=0.45))
        if fside != side:
            continue
        for (px, py) in ((x0, y0), (x1, y0), (x0, y1), (x1, y1)):
            if math.hypot(px, py) > R + 1e-6:
                problems.append(f"{side} {ref} courtyard corner ({px:.2f},{py:.2f}) at r {math.hypot(px, py):.2f}")
        if x0 < HW and x1 > -HW and y0 < -R0:
            problems.append(f"{side} {ref} courtyard reaches into the notch")
        if in_slot(x0, y0, x1, y1):
            problems.append(f"{side} {ref} courtyard reaches into the motor-lead slot")
        for hn, (hx, hy) in d["holes"].items():
            nx, ny = min(max(hx, x0), x1), min(max(hy, y0), y1)
            dist = math.hypot(nx - hx, ny - hy)
            lim = HPR if side == "F" else 4.5
            if dist < lim and not (side == "F" and False):
                problems.append(f"{side} {ref} courtyard {dist:.2f} mm from {hn} (keep-out r {lim})")
        if side == "B":
            for name, (ix0, iy0, ix1, iy1) in ISL.items():
                if x0 < ix1 and x1 > ix0 and y0 < iy1 and y1 > iy0:
                    problems.append(f"B {ref} lies on plate island {name} (no pocket there)")
            for (tr, tx, ty, tw, th_) in tht:
                # gap between the courtyard and the pad's box (bottom-side soldering of the through-hole pin)
                gx = max(0.0, max(tx - tw / 2 - x1, x0 - (tx + tw / 2)))
                gy = max(0.0, max(ty - th_ / 2 - y1, y0 - (ty + th_ / 2)))
                if math.hypot(gx, gy) < 1.0 and tr != ref:
                    problems.append(f"B {ref} within 1 mm of {tr}'s through-hole pad at ({tx:.1f},{ty:.1f})")
    refs = sorted(boxes)
    for i, a in enumerate(refs):
        for b in refs[i + 1:]:
            A, Bb = boxes[a], boxes[b]
            if A[0] < Bb[2] - 1e-6 and Bb[0] < A[2] - 1e-6 and A[1] < Bb[3] - 1e-6 and Bb[1] < A[3] - 1e-6:
                problems.append(f"{side} overlap {a} / {b}")
    if side == "F":
        for ref, n in PLUGS.items():
            f = d["fps"].get(ref)
            if f and f["placed"]:
                p1 = [p for p in f["pads"] if p["num"] == "1"][0]
                ex0, ex1, ey0, ey1 = p1["x"] - 1.75, p1["x"] - 1.75 + n * 3.5, p1["y"] - 17.6, p1["y"] - 1.5
                ax.add_patch(Rectangle((ex0, ey0), ex1 - ex0, ey1 - ey0, fill=False, ls="--", color="green"))
                for (px, py) in ((ex0, ey0), (ex1, ey0)):
                    if math.hypot(px, py) > 25.5:
                        problems.append(f"{ref} plug corner at r {math.hypot(px, py):.2f} (> 25.5)")
                # parts under the plug overhang (beyond the header) must be flat: only test pads allowed
                for r2, (x0, y0, x1, y1) in boxes.items():
                    if r2 == ref or r2.startswith("TP") or r2 in PLUGS:
                        continue
                    if x0 < ex1 and x1 > ex0 and y0 < p1["y"] - 8.5 and y1 > ey0:
                        problems.append(f"F {r2} under the plug of {ref} (only flat test pads allowed there)")
    ax.set_xlim(-28, 28)
    ax.set_ylim(-28, 28)
    ax.set_aspect("equal")
    ax.grid(True, lw=0.2)
    ax.set_title(("TOP side" if side == "F" else "BOTTOM side, seen from above through the board") +
                 " (CAD frame; khaki = plate islands)")
fig.suptitle(f"power board rev C placement study: {len(problems)} findings")
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "reports", "placement.png")
fig.savefig(out, dpi=90, bbox_inches="tight")
print("\n".join(problems) or "no findings")
print("wrote", out)
