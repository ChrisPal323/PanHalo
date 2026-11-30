"""mech_sketch.py: three sketches of the r4 head mechanics from mech_params.R4_HEAD -> mech_sketch.png
(1) section through a key (locked), (2) plan at z 42 (locked), (3) section of the button."""
import math, os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Wedge, Circle
from mech_params import R4_HEAD as H
fig, ax = plt.subplots(1, 3, figsize=(21, 7.5))
CAP, BASE, BRD, TRAY, TPU, COL = "#3a3a3a", "#8a8a8a", "#1d6b3a", "#e9e4d4", "#b5651d", "#c9c9c9"
# ---------- 1. section through a key
a = ax[0]
def box(a, r0, r1, z0, z1, c, **k): a.add_patch(Rectangle((r0, z0), r1 - r0, z1 - z0, fc=c, ec="k", lw=0.5, **k))
box(a, 28.0, 35.2, 35.8, 37.0, COL); a.text(29.0, 36.2, "collar (drum top)", fontsize=7)
box(a, 28.0, H["base_rim_r_pad"], 37.0, 38.5, BASE)                                   # base floor
box(a, H["key_root_r"], H["key_foot_r"], 38.5, 39.9, BASE); box(a, H["key_root_r"], H["key_tip_r"], 39.9, 44.9, BASE)
a.text(34.3, 42.2, "KEY\n(base)", fontsize=8, color="w")
box(a, H["pocket_r"], 40.0, 37.0, 53.6, CAP)                                          # skin / wall outer part
box(a, 38.5, H["pocket_r"], 45.6, 53.6, CAP); box(a, H["pad_r_in"], 38.5, 45.6, 47.1, CAP)   # roof
box(a, H["pad_r_in"], H["pocket_r"], 37.0, 39.9, CAP)                                 # lip (at the stop wall)
a.text(37.75, 38.2, "LIP", fontsize=7, color="w"); a.text(39.25, 49.5, "cap wall", fontsize=7, color="w", rotation=90)
a.add_patch(Polygon([(28.0, 53.6), (40.0 - 2.2, 54.6), (28.0, 54.6)], fc=CAP, ec="k", lw=0.5))
a.add_patch(Polygon([(28.0, 53.6), (40.0, 53.6), (40.0, 52.4), (37.8, 54.6), (28.0, 54.6)], fc=CAP, ec="k", lw=0.5))
box(a, 28.0, H["board_r"], 50.9, 51.9, BRD); a.text(29, 51.2, "board r 37.3", fontsize=7, color="w")
box(a, 30.0, 32.0, 51.9, 53.6, TRAY); a.text(28.2, 52.5, "tray pad", fontsize=7)
a.plot([H["pass_r"]] * 2, [36.5, 51.9], "r--", lw=0.8); a.text(37.75, 48.3, "r 37.7: nothing of the cap\ninside this line below the board", fontsize=7, color="r", rotation=90)
a.annotate("overlap 1.15", (38.3, 39.95), (35.2, 45.8), fontsize=8, arrowprops=dict(arrowstyle="->"))
a.annotate("skin 0.8", (39.6, 42.5), (40.3, 43.5), fontsize=8, arrowprops=dict(arrowstyle="->"))
a.set_xlim(28, 41.5); a.set_ylim(35, 55.2); a.set_aspect("equal"); a.set_xlabel("r (mm)"); a.set_ylabel("z (mm)")
a.set_title("1. Section through a key, cap locked (lip shown at the stop wall)")
# ---------- 2. plan at z 42
a = ax[1]
def mm2deg(mm, r=38.45): return math.degrees(mm / r)
T = H["turn_deg"]; hw = mm2deg(H["entry_w"] / 2); sw = mm2deg(H["stop_wall"]); ew = mm2deg(H["end_wall"]); kw = mm2deg(H["key_w"] / 2, 38.3)
a.add_patch(Wedge((0, 0), 40.0, 0, 360, width=1.5, fc=CAP, ec="k", lw=0.4))
a.add_patch(Circle((0, 0), H["board_r"], fc="none", ec=BRD, lw=1.2, ls="--")); a.text(-9, -3, "board r 37.3\n(above)", fontsize=8, color=BRD)
a.add_patch(Rectangle((-20.5, -17.25), 54.0, 34.5, fc="#f3d9a4", ec="k", lw=0.5)); a.text(0, 8, "pack", fontsize=9)
for K in H["key_deg"]:
    a.add_patch(Wedge((0, 0), 38.5, K - hw - sw, K + T + hw + ew, width=0.8, fc=CAP, ec="k", lw=0.4))
    a.add_patch(Wedge((0, 0), H["pocket_r"], K - hw, K + T + hw, width=H["pocket_r"] - H["pad_r_in"], fc="w", ec="k", lw=0.4))
    a.add_patch(Wedge((0, 0), H["key_tip_r"], K - kw, K + kw, width=H["key_tip_r"] - H["key_root_r"], fc=BASE, ec="k", lw=0.4))
    a.text(31 * math.cos(math.radians(K)), 31 * math.sin(math.radians(K)), "key %.1f" % K, fontsize=8, ha="center")
for sx in (1, -1):
    for sy in (1, -1):
        a.add_patch(Circle((sx * 24.7, sy * 24.7), 4.0, fc=BASE, ec="k", lw=0.4)); a.add_patch(Circle((sx * 24.7, sy * 24.7), 1.65, fc="#c9a227", ec="k", lw=0.4))
for sx in (1, -1):
    for sy in (1, -1):
        a.add_patch(Circle((sx * 16.0, sy * 26.5), 4.0, fc="none", ec="k", lw=0.4)); a.add_patch(Circle((sx * 16.0, sy * 26.5), 1.6, fc="#777", ec="k", lw=0.4))
la0, la1 = H["latch_pad_deg"]
a.add_patch(Wedge((0, 0), 38.5, la0, la1, width=0.8, fc=CAP, ec="k", lw=0.4))
b = H["latch_beam"]
a.add_patch(Wedge((0, 0), b[1], H["latch_deg"] - 3, H["latch_root_deg"], width=b[1] - b[0], fc="#d0453a", ec="k", lw=0.4))
a.add_patch(Wedge((0, 0), H["pocket_r"], 180 - mm2deg(2.0), 180 + mm2deg(2.0), width=H["pocket_r"] - b[1], fc="#d0453a", ec="k", lw=0.4))
a.text(-34, -9, "latch", fontsize=8, color="#d0453a")
a.add_patch(Rectangle((-9, 28), 18, 12, fc="none", ec="b", lw=0.8, ls=":")); a.text(-8, 29, "port zone", fontsize=7, color="b")
a.annotate("", (36 * math.cos(math.radians(20)), 36 * math.sin(math.radians(20))), (36, 0), arrowprops=dict(arrowstyle="->", connectionstyle="arc3,rad=0.25", color="r"))
a.text(27, 3, "cap turns\n12 deg\nto lock", fontsize=7, color="r")
a.text(-6, 41.5, "+y: USB (back)", fontsize=8); a.text(-8, -44, "-y: the cook", fontsize=8)
a.set_xlim(-45, 45); a.set_ylim(-46, 44.5); a.set_aspect("equal"); a.set_title("2. Plan at z 42, seen from above, cap locked (white = pockets; posts with M2 inserts; M3 collar screws)")
# ---------- 3. button section
a = ax[2]
sec = list(H["btn_section"])
a.add_patch(Polygon(sec + [(-r, z) for r, z in reversed(sec)], fc=TPU, ec="k", lw=0.5))
for sgn in (1, -1):
    a.add_patch(Polygon([(sgn * 11.6, 53.6), (sgn * 12.4, 54.6), (sgn * 19, 54.6), (sgn * 19, 53.6)], fc=CAP, ec="k", lw=0.5))
    a.add_patch(Rectangle((sgn * 14.4 - 1.0, 51.9), 2.0, 1.7, fc=TRAY, ec="k", lw=0.5))
a.add_patch(Rectangle((-19, 50.9), 38, 1.0, fc=BRD, ec="k", lw=0.5))
a.add_patch(Rectangle((-2.55, 51.9), 5.1, 1.2, fc="#bbb", ec="k", lw=0.5)); a.add_patch(Rectangle((-1.5, 53.1), 3.0, 0.3, fc="#444", ec="k", lw=0.5))
a.add_patch(Rectangle((4.85, 51.9), 3.3, 1.0, fc="#222", ec="k", lw=0.5)); a.text(4.9, 51.55, "Q2 (1.0)", fontsize=7, color="w")
a.text(-2.4, 52.3, "SW1 1.5", fontsize=7); a.text(-17.5, 51.25, "board", fontsize=7, color="w"); a.text(13.2, 52.4, "seat\npad", fontsize=7)
a.text(-9.5, 54.33, "TPU 95A insert M-G03", fontsize=8); a.text(13.5, 54.0, "cap plate", fontsize=7, color="w")
a.plot([-19, 19], [54.6, 54.6], "k:", lw=0.5)
a.annotate("pad 0.15 above the switch", (1.0, 53.5), (3.5, 55.1), fontsize=7, arrowprops=dict(arrowstyle="->"))
a.annotate("flexing ring 0.6", (-9, 53.95), (-17, 55.1), fontsize=7, arrowprops=dict(arrowstyle="->"))
a.set_xlim(-19, 19); a.set_ylim(50.5, 55.5); a.set_aspect(3.0); a.set_xlabel("mm (section along y; z stretched 3 times)"); a.set_title("3. Button: section (z stretched 3 times)")
fig.tight_layout(); fig.savefig(os.path.join(HERE, "mech_sketch.png"), dpi=110)
print("written")
