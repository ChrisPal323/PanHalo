"""mech_sketch.py (REVISION B): three sketches of the r4 head mechanics from mech_params.R4_HEAD -> mech_sketch.png
(1) section through a key (locked), (2) plan at z 42 (locked), (3) section of the button."""
import math, os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Wedge, Circle
from mech_params import R4_HEAD as H
fig, ax = plt.subplots(1, 3, figsize=(21, 7.5))
CAP, BASE, BRD, TRAY, TPU, COL = "#3a3a3a", "#8a8a8a", "#1d6b3a", "#e9e4d4", "#b5651d", "#c9c9c9"
# ---------- 1. section through a key (REVISION B): foot, rim wall, raised key with a 20 deg cone, lip, pocket, skin
a = ax[0]
def box(a, r0, r1, z0, z1, c, **k): a.add_patch(Rectangle((r0, z0), r1 - r0, z1 - z0, fc=c, ec="k", lw=0.5, **k))
cz = math.tan(math.radians(H["cone_deg"]))
box(a, 28.0, 35.2, 35.8, 37.0, COL); a.text(28.3, 36.2, "collar (drum top)", fontsize=7)
fz0, fz1 = H["foot_z"]
a.add_patch(Polygon([(28.0, 37.0), (H["foot_inner_r"], 37.0), (H["foot_inner_r"], fz0), (39.0, fz0), (40.0, fz0 + 1.0), (40.0, fz1), (28.0, fz1)], fc=BASE, ec="k", lw=0.5))
a.add_patch(Rectangle((H["moat"][0], fz1 - H["moat"][2]), H["moat"][1] - H["moat"][0], H["moat"][2], fc="w", ec="k", lw=0.4))
a.text(28.3, 37.5, "base floor and FOOT (fingers lift here)", fontsize=7)
rw = H["rim_wall"]; box(a, H["base_rim_r_pad"] - rw[0], H["base_rim_r_pad"], rw[1], rw[2], BASE)
kz0, kz1 = H["key_z"]; kr0, kt = H["key_root_r"], H["key_tip_r"]; rp = H["pad_r_in"]
a.add_patch(Polygon([(kr0, fz1), (H["key_foot_r"], fz1), (H["key_foot_r"], kz0 + (rp - H["key_foot_r"]) * cz), (rp, kz0), (kt, kz0 - (kt - rp) * cz), (kt, kz1), (H["key_step"][1], kz1), (H["key_step"][1], H["key_step"][0]), (kr0, H["key_step"][0])], fc=BASE, ec="k", lw=0.5))
a.text(34.2, 45.0, "KEY\n(base)", fontsize=8, color="w")
cb = H["cap_bottom_z"]; lz = H["lip_z"][1] + 0.6          # lip top at the stop
a.add_patch(Polygon([(rp, cb), (40.0, cb), (40.0, 52.4), (37.8, 54.6), (28.0, 54.6), (28.0, 53.6), (38.5, 53.6), (38.5, H["pad_top_z"] + 0.8), (rp, H["pad_top_z"]),
                     (rp, H["pocket_z"][1]), (H["pocket_r"], H["pocket_z"][1]), (H["pocket_r"], lz - (H["pocket_r"] - rp) * cz), (rp, lz)], fc=CAP, ec="k", lw=0.5))
a.text(37.75, 39.6, "LIP", fontsize=7, color="w"); a.text(39.3, 46.5, "skin 0.8", fontsize=7, color="w", rotation=90)
box(a, 28.0, H["board_r"], 50.9, 51.9, BRD); a.text(29, 51.2, "board r 37.3", fontsize=7, color="w")
box(a, 30.0, 32.0, 51.9, 53.6, TRAY); a.text(28.2, 52.5, "tray pad", fontsize=7)
a.plot([H["pass_r"]] * 2, [36.5, 51.9], "r--", lw=0.8)
a.annotate("overlap 1.15\n(0.85 at the worst prints)", (38.3, kz0 - 0.2), (33.0, 40.2), fontsize=7, arrowprops=dict(arrowstyle="->"))
a.annotate("20 deg cone: a lift pulls\nthe lip inward (centres the cap)", (38.6, kz0 - 0.33), (30.0, 47.6), fontsize=7, arrowprops=dict(arrowstyle="->"))
a.annotate("shadow line 0.5", (39.5, 38.75), (40.3, 41.0), fontsize=7, arrowprops=dict(arrowstyle="->"))
a.annotate("rim wall", (H["base_rim_r_pad"] - 0.5, 43.5), (33.5, 49.2), fontsize=7, arrowprops=dict(arrowstyle="->"))
a.set_xlim(28, 41.8); a.set_ylim(35, 55.2); a.set_aspect("equal"); a.set_xlabel("r (mm)"); a.set_ylabel("z (mm)")
a.set_title("1. Section through a key, cap locked (revision B)")
# ---------- 2. plan at z 42
a = ax[1]
def mm2deg(mm, r=38.45): return math.degrees(mm / r)
T = H["turn_deg"]; hw = mm2deg(H["entry_w"] / 2); sw = mm2deg(H["stop_wall"]); ew = mm2deg(H["end_wall"]); kw = mm2deg(H["key_w"] / 2, 38.3)
a.add_patch(Wedge((0, 0), 40.0, 0, 360, width=1.5, fc=CAP, ec="k", lw=0.4))
a.add_patch(Circle((0, 0), H["board_r"], fc="none", ec=BRD, lw=1.2, ls="--")); a.text(-9, -3, "board r 37.3\n(above)", fontsize=8, color=BRD)
a.add_patch(Rectangle((-20.5, -17.25), 54.0, 34.5, fc="#f3d9a4", ec="k", lw=0.5)); a.text(0, 8, "pack", fontsize=9)
for K in H["key_deg"]:
    a.add_patch(Wedge((0, 0), 38.5, K - hw - sw, K + T + hw + ew, width=0.8, fc=CAP, ec="k", lw=0.4))
    a.add_patch(Wedge((0, 0), H["base_rim_r_pad"], K - T - hw - sw, K + T + hw + ew, width=1.0, fc="#aaa", ec="k", lw=0.3))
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
g = H["guide"]
a.add_patch(Wedge((0, 0), g[1], g[2], g[3], width=g[1] - g[0], fc=BASE, ec="k", lw=0.4))
bw_ = mm2deg(H["bolt"][0] / 2, 38.0)
a.add_patch(Wedge((0, 0), H["bolt"][3], 180 - bw_, 180 + bw_, width=H["bolt"][3] - H["bolt"][2], fc="#d0453a", ec="k", lw=0.4))
a.add_patch(Rectangle((-32.8, -1.0 - 20.0), 1.2, 20.0, fc="#e07a6e", ec="k", lw=0.3))
a.text(-30.5, -8, "bolt M-G09\nin its guide;\nspring tongue", fontsize=7, color="#d0453a")
a.add_patch(Circle((-37.0, 0), 1.0, fc="none", ec="b", lw=0.8)); a.text(-44.5, -4.5, "release hole\n(from below)", fontsize=6, color="b")
a.add_patch(Wedge((0, 0), 40.0, 33.0, 327.0, width=0.0, fc="none", ec="none"))
a.add_patch(Rectangle((-9, 28), 18, 12, fc="none", ec="b", lw=0.8, ls=":")); a.text(-8, 29, "port zone", fontsize=7, color="b")
a.annotate("", (36 * math.cos(math.radians(20)), 36 * math.sin(math.radians(20))), (36, 0), arrowprops=dict(arrowstyle="->", connectionstyle="arc3,rad=0.25", color="r"))
a.text(27, 3, "cap turns\n12 deg\nto lock", fontsize=7, color="r")
a.text(-6, 41.5, "+y: USB (back)", fontsize=8); a.text(-8, -44, "-y: the cook", fontsize=8)
a.set_xlim(-45, 45); a.set_ylim(-46, 44.5); a.set_aspect("equal"); a.set_title("2. Plan at z 45, cap locked (white = pockets; grey = rim wall cut-backs; posts with M2 inserts; M3 collar screws)")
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
a.annotate("flexing ring 0.45", (-9, 54.0), (-17, 55.1), fontsize=7, arrowprops=dict(arrowstyle="->"))
a.annotate("stiff centre r 4.5", (-3.5, 53.8), (-12, 50.8), fontsize=7, arrowprops=dict(arrowstyle="->"))
a.set_xlim(-19, 19); a.set_ylim(50.5, 55.5); a.set_aspect(3.0); a.set_xlabel("mm (section along y; z stretched 3 times)"); a.set_title("3. Button M-G03, revision B (z stretched 3 times)")
fig.tight_layout(); fig.savefig(os.path.join(HERE, "mech_sketch.png"), dpi=110)
print("written")
