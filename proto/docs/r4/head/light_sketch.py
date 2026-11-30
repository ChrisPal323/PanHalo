"""R4 head: sketches of the definition's sections (matplotlib, numbers from R4_head_light_port.md).
light_sketch_section.png  the lit arc's section (r, z) at a white LED and at mid-gap
port_sketch.png           the port: section at x = 0 (y, z) and plan at z 49.25 (x, y)
Run: python3 light_sketch.py
"""
import math, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle
HERE = os.path.dirname(os.path.abspath(__file__))
S2 = math.sqrt(2.0)

def poly(ax, pts, fc, ec="k", lw=0.6, **kw):
    ax.add_patch(Polygon(pts, closed=True, fc=fc, ec=ec, lw=lw, **kw))

def section(ax, t, baffle, title):
    # board, LED, resistor
    poly(ax, [(31, 50.9), (37.3, 50.9), (37.3, 51.9), (31, 51.9)], "#1c1c22")
    poly(ax, [(35.62, 51.9), (36.58, 51.9), (36.58, 52.7), (35.62, 52.7)], "#f5e9a0")
    poly(ax, [(35.62, 52.7), (36.58, 52.7), (36.58, 53.0), (35.62, 53.0)], "none", ec="#b09000", lw=0.5, ls="--")
    poly(ax, [(32.82, 51.9), (33.78, 51.9), (33.78, 52.35), (32.82, 52.35)], "#555")
    # tray: wall, floor (outboard of the LED opening), baffle
    poly(ax, [(34.5, 51.9), (35.3, 51.9), (35.3, 53.2), (34.5, 53.2)], "white")
    poly(ax, [(36.9, 51.9), (38.2, 51.9), (38.2, 52.3), (36.9, 52.3)], "white")
    if baffle:
        poly(ax, [(36.9, 52.3), (37.5, 52.3), (37.5, 53.2), (36.9, 53.2)], "white")
    # cap: plate with its lip, wall with the relief and the lower black line
    poly(ax, [(31, 53.6), (37.6, 53.6), (38.197, 54.203), (37.8, 54.6), (31, 54.6)], "#333")
    poly(ax, [(38.5, 50.0), (38.5, 51.68), (39.611, 52.789), (40.0, 52.4), (40.0, 50.0)], "#333")
    ax.plot([31, 37.6], [53.5, 53.5], color="#c0c0c0", lw=2.0)                         # foil
    # window segment: slab between the lips, inner face at depth t, cut by the keep-out (r 37.8 below the roof, z 52.6)
    c = 92.4 - t * S2
    pts = [(39.611 - 0.1 / S2, 52.789 - 0.1 / S2), (38.197 - 0.1 / S2, 54.203 - 0.1 / S2)]      # outer face, 0.1 under flush
    up = [(c - 16.0) / 2.0, (c + 16.0) / 2.0]                                                   # inner plane on the upper lip line z = r + 16.006
    lo = [(c - 13.178) / 2.0, (c + 13.178) / 2.0]                                               # inner plane on the lower lip line z = r + 13.178
    inner = [tuple(up)]
    if up[0] < 37.8:                                                                             # keep-out inside r 38.5: r 37.8 or more, z 52.6 or more
        inner = [(37.6, 53.6), (37.8, 53.6), (37.8, max(52.6, c - 37.8))]
        if c - 38.5 < 52.6:
            inner += [(max(37.8, c - 52.6), 52.6), (38.5, 52.6), (38.5, c - 38.5)]
    inner += [tuple(lo)]
    poly(ax, pts + inner, "#f4f4ee", ec="#888")
    ax.set_xlim(32.3, 40.6); ax.set_ylim(50.6, 54.9); ax.set_aspect("equal"); ax.set_title(title, fontsize=9)
    ax.set_xlabel("r (mm)"); ax.set_ylabel("z (mm)"); ax.grid(alpha=0.25)
    ax.text(32.5, 54.05, "cap top plate (black)", color="w", fontsize=7)
    ax.text(32.5, 53.28, "foil roof z 53.5", fontsize=6)
    ax.text(32.5, 51.3, "head board", color="w", fontsize=7)
    ax.text(35.5, 52.2, "LED", fontsize=6)
    ax.text(32.8, 52.42, "ballast", fontsize=6)
    ax.text(34.45, 53.28, "tray wall", fontsize=6)

fig, axs = plt.subplots(1, 2, figsize=(11, 5.2))
section(axs[0], 1.2, True, "At a white LED: baffle r 36.9-37.5 to z 53.2; window wall 1.2")
section(axs[1], 0.45, False, "Mid-gap (amber / red LED): no baffle; window wall 0.45")
fig.suptitle("R4 head, lit arc: section (stationary: board, white tray M-G06; turning: cap, foil, window segment M-G08). Dashed: LED 1.1 tall", fontsize=9)
fig.tight_layout(); fig.savefig(os.path.join(HERE, "light_sketch_section.png"), dpi=120)

# ---- port
fig, axs = plt.subplots(1, 2, figsize=(11, 5.2))
ax = axs[0]                                                    # section at x = 0: y horizontal, z vertical
poly(ax, [(38.5, 37.0), (40.0, 37.0), (40.0, 43.1), (38.5, 43.1)], "#333")                      # wall under the notch
poly(ax, [(38.5, 52.9), (39.5, 52.9), (37.8, 54.6), (28, 54.6), (28, 53.6), (37.39, 53.6), (38.5, 52.49)], "#333")   # lintel and plate
poly(ax, [(28, 50.9), (37.3, 50.9), (37.3, 51.9), (28, 51.9)], "#1c1c22")                        # board
poly(ax, [(30.6, 47.59), (37.95, 47.59), (37.95, 50.9), (30.6, 50.9)], "#c9ccd2")               # socket
poly(ax, [(34.5, 38.5), (38.2, 38.5), (38.2, 47.44), (28.0, 47.44), (28.0, 46.44), (34.5, 46.44)], "#555")   # block and shelf
poly(ax, [(28.0, 38.5), (29.0, 38.5), (29.0, 50.85), (28.0, 50.85)], "#555")                    # back web
poly(ax, [(37.45, 50.9), (38.2, 50.9), (38.2, 53.3), (37.45, 53.3)], "#777")                    # upper band with the brow
poly(ax, [(25, 37.0), (38.2, 37.0), (38.2, 38.5), (25, 38.5)], "#555")                          # base floor
poly(ax, [(38.5, 45.6), (39.9, 45.6), (39.9, 52.4), (39.4, 52.9), (38.5, 52.9)], "none", ec="#2a7", lw=1.0, ls="--")   # cover (closed), dashed
ax.annotate("plug body\n12.35 x 6.5\nstops here", (38.5, 49.25), (41.2, 49.6), fontsize=7, arrowprops=dict(arrowstyle="->", lw=0.6))
ax.text(30.8, 49.1, "socket J4", fontsize=7); ax.text(34.7, 42.5, "shroud\nblock", color="w", fontsize=7)
ax.text(36.3, 53.9, "cap", color="w", fontsize=7); ax.text(28.3, 51.25, "board", color="w", fontsize=7)
ax.annotate("brow: band r 37.45-38.2", (37.8, 52.3), (30.5, 52.6), fontsize=7, arrowprops=dict(arrowstyle="->", lw=0.6))
ax.annotate("strap notch 43.1-45.6", (39.2, 44.3), (41.0, 44.0), fontsize=7, arrowprops=dict(arrowstyle="->", lw=0.6))
ax.set_xlim(27, 45); ax.set_ylim(36.5, 55.2); ax.set_aspect("equal"); ax.set_xlabel("y (mm), outside to the right"); ax.set_ylabel("z (mm)")
ax.set_title("Port, section at x = 0 (cover dashed, open port drawn)", fontsize=9); ax.grid(alpha=0.25)
ax = axs[1]                                                    # plan at z 49.25
import numpy as np
th = np.radians(np.linspace(60, 120, 121))
for r0, r1, col in ((38.5, 40.0, "#333"),):
    for sgn in (1, -1):
        a = np.radians(np.linspace(90 - sgn * math.degrees(math.asin(6.6 / 39.2)), 90 - sgn * 30, 40))
        ax.fill(np.r_[r0 * np.cos(a), r1 * np.cos(a[::-1])], np.r_[r0 * np.sin(a), r1 * np.sin(a[::-1])], col, ec="k", lw=0.5)
for sgn in (1, -1):                                             # the front block, left and right of the channel
    xs_ = np.linspace(sgn * 4.62, sgn * 9.0, 30)
    ax.fill(np.r_[xs_, [sgn * 9.0, sgn * 4.62]], np.r_[np.sqrt(38.2 ** 2 - xs_ ** 2), [34.5, 34.5]], "#555", ec="k", lw=0.5)
for sgn in (1, -1):
    x0, x1 = sorted((sgn * 4.62, sgn * 5.62))
    ax.add_patch(Rectangle((x0, 28.0), x1 - x0, 6.5, fc="#555", ec="k", lw=0.5))
ax.add_patch(Rectangle((-5.62, 28.0), 11.24, 1.0, fc="#555", ec="k", lw=0.5))
ax.add_patch(Rectangle((-4.47, 30.6), 8.94, 7.35, fc="#c9ccd2", ec="k", lw=0.5))
ax.add_patch(Rectangle((-11.8, 31.15), 5.0, 2.6, fc="#a55", ec="k", lw=0.5)); ax.text(-11.6, 32.0, "D20", fontsize=6)
ax.add_patch(Rectangle((6.1, 31.15), 2.9, 2.8, fc="#a55", ec="k", lw=0.5)); ax.text(6.3, 32.2, "U5", fontsize=6)
bt = np.radians(np.linspace(60, 120, 80)); ax.plot(37.3 * np.cos(bt), 37.3 * np.sin(bt), "g-", lw=0.8)
ax.text(-18, 33.3, "board edge r 37.3", color="g", fontsize=7); ax.text(-3.5, 33.5, "socket J4", fontsize=7)
ax.text(-8.6, 35.6, "block", color="w", fontsize=7); ax.text(11.5, 37.9, "cap wall", color="k", fontsize=7)
ax.set_xlim(-21, 21); ax.set_ylim(27, 41.5); ax.set_aspect("equal"); ax.set_xlabel("x (mm)"); ax.set_ylabel("y (mm)")
ax.set_title("Port, plan at z 49.25: opening 13.2, shroud face r 38.2, channel 9.24", fontsize=9); ax.grid(alpha=0.25)
fig.tight_layout(); fig.savefig(os.path.join(HERE, "port_sketch.png"), dpi=120)
print("sketches written")
