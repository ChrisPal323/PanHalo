#!/usr/bin/env python3
"""Mechanical layout checks of M-E01 r2 from reports/board_dump.json (host Python; matplotlib for the plot).
    python3 check_layout.py [--plot]
Checks (each a line in reports/layout_check.txt): courtyards inside the board, no same-face courtyard overlap,
underside parts out of the pack zone (|y| < 21.9) but RT2/TH1, posts (top bosses dia 7, pilasters dia 7.6) and
slots clear, the antenna keep-out, heights per face against the definition's limits (top 1.1, switch 1.5;
underside 9, 6.1 over the collar screws), and the fixed positions of the definition 5.2 (as moved by DESIGN.md)."""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "reports", "board_dump.json")))
P = D["parts"]
R_BOARD = 37.3
POSTS = [(24.7, 24.7), (-24.7, 24.7), (-24.7, -24.7), (24.7, -24.7)]
COLLAR = [(16.0, 26.5), (-16.0, 26.5), (-16.0, -26.5), (16.0, -26.5)]
Y_PACK = 21.9
# heights above the board face each part sits on (mm): maker or library figure; (est.) where marked in DESIGN.md
H = {"WAGO": 4.5, "JST_PH_S2B": 5.5, "PicoBlade_53398": 4.4, "USB_C": 3.31, "ESP32-C3-MINI-1": 2.4, "Buzzer_5020": 2.3,
     "D_SMA": 2.3, "SOT-23-6": 1.45, "SOT-23-5": 1.45, "R_0402": 0.4, "TestPoint": 0.05, "SW_Push": 1.5,
     "LED_0603": 0.8, "R_0603": 0.55, "C_0603": 0.9, "Fuse_1206": 0.75, "NexFET": 1.05, "SOT-323": 1.0,
     "VQFN-16": 1.0, "DRC0010J": 1.0, "QFN-24": 0.75, "LGA-12": 1.0, "L_1008": 1.0, "SOD-323": 1.1,
     "MountingHole": 0.0}


def height(fpid):
    for k, v in H.items():
        if k in fpid:
            return v
    raise KeyError(fpid)


def axes(poly):
    out = []
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % len(poly)]
        ex, ey = x2 - x1, y2 - y1
        n = math.hypot(ex, ey)
        if n > 1e-9:
            out.append((-ey / n, ex / n))
    return out


def overlap(a, b, gap=0.0):
    """Polygons a, b share area (exact, shapely)."""
    from shapely.geometry import Polygon
    pa, pb = Polygon(a).buffer(0), Polygon(b).buffer(0)
    return pa.intersection(pb).area > 1e-6


def dist_pt_poly(p, poly):
    best = 1e9
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % len(poly)]
        dx, dy = x2 - x1, y2 - y1
        L = dx * dx + dy * dy
        t = 0 if L == 0 else max(0, min(1, ((p[0] - x1) * dx + (p[1] - y1) * dy) / L))
        best = min(best, math.hypot(p[0] - x1 - t * dx, p[1] - y1 - t * dy))
    # inside?
    inside = False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % len(poly)]
        if (y1 > p[1]) != (y2 > p[1]) and p[0] < x1 + (p[1] - y1) * (x2 - x1) / (y2 - y1):
            inside = not inside
    return -best if inside else best


def body(ref):
    return P[ref]["crt"] or [tuple(q["xy"]) for q in P[ref]["pads"]]


def fabbox(ref):
    f = P[ref].get("fab") or []
    if not f:
        return body(ref)
    xs = [x for x, y in f]
    ys = [y for x, y in f]
    return [(min(xs), min(ys)), (max(xs), min(ys)), (max(xs), max(ys)), (min(xs), max(ys))]


lines, fails = [], 0


def rep(ok, text):
    global fails
    lines.append(("PASS " if ok else "FAIL ") + text)
    if not ok:
        fails += 1


# antenna area from the module's pads: the module outline 13.2 x 16.6 about its origin, antenna = the 5.4 mm end
u1 = P["U1"]
cx, cy = u1["xy"]
row_far = [q["xy"] for q in u1["pads"] if q["num"] in ("36", "48")]      # the pad row next to the antenna
row_near = [q["xy"] for q in u1["pads"] if q["num"] in ("12", "24")]     # the row at the far end
vx = (row_far[0][0] + row_far[1][0]) / 2 - (row_near[0][0] + row_near[1][0]) / 2
vy = (row_far[0][1] + row_far[1][1]) / 2 - (row_near[0][1] + row_near[1][1]) / 2
n = math.hypot(vx, vy)
ux, uy = vx / n, vy / n                       # unit vector from the module centre toward the antenna end
ant_end = (cx + 8.3 * ux, cy + 8.3 * uy)
ant_start = (cx + 2.9 * ux, cy + 2.9 * uy)
lines.append(f"INFO module centre ({cx:.2f}, {cy:.2f}); antenna toward ({ux:+.0f}, {uy:+.0f}); antenna end at x {ant_end[0]:.2f}")
rep(ux < -0.99, "U1 antenna at the module's -x end")
x_lo, x_hi = min(ant_end[0], ant_start[0]), max(ant_end[0], ant_start[0])
KO_EXT = 3.4      # x -14.3..-10.9: as far as the buzzer (held by the post on its other side) allows
y_mod = cy - 6.6                                  # the module's outer long edge (toward the board edge)
ko_antenna = [(x_lo, -21.9), (x_hi, -21.9), (x_hi, y_mod), (x_lo, y_mod)]
ko_ext = [(x_lo - KO_EXT, -21.9), (x_lo, -21.9), (x_lo, y_mod), (x_hi, y_mod), (x_hi, -40), (x_lo - KO_EXT, -40)]
lines.append(f"INFO antenna area x {x_lo:.2f}..{x_hi:.2f}, y {y_mod:.2f}..-21.9; keep-out extension: x {x_lo - KO_EXT:.2f}..{x_lo:.2f} "
             f"and the strip from the antenna to the board edge (the light-ring LEDs may sit in the extension on the top face)")

for ref, p in sorted(P.items()):
    if p["fpid"].endswith("MountingHole_2.4mm_NPTH"):
        continue
    crt = body(ref)
    fb = fabbox(ref)
    rmax = max(math.hypot(x, y) for x, y in fb)
    lim = 38.5 if ref == "J4" else R_BOARD     # J4 sits in the shell's 13.7 wide USB-C notch
    if rmax > lim + 1e-6:
        rep(False, f"{ref} body reaches r {rmax:.2f} (limit {lim})")
    if ref == "J4":
        lines.append(f"INFO J4 mouth at y {max(y for x, y in fb):.2f} (definition: 38.0, 0.5 inside the shell wall)")
    padr = max((math.hypot(x, y) for q in p["pads"] for x, y in q["poly"]), default=0)
    if padr > R_BOARD - 0.3 + 1e-6 and ref != "J4":
        rep(False, f"{ref} copper at r {padr:.2f}: under 0.3 to the edge")
    h = height(p["fpid"])
    if p["side"] == "F":
        lim_h = 1.5 if ref == "SW1" else 1.1
        if h > lim_h:
            rep(False, f"{ref} {h} mm tall on the top face (limit {lim_h})")
        for (px, py) in POSTS:      # top ring's boss dia 7
            dd = dist_pt_poly((px, py), crt)
            if dd < 3.5 + 0.2 and not ref.startswith("H"):
                rep(False, f"{ref} top courtyard {dd:.2f} from a post centre (boss r 3.5)")
    else:
        if h > 9.0:
            rep(False, f"{ref} {h} mm under the board (limit 9)")
        ys = [y for x, y in fb]
        tp_flat = ref.startswith("TP")
        if ref not in ("RT2", "TH1") and not tp_flat and min(abs(y) for y in ys) < Y_PACK - 0.06 and \
                not (min(ys) >= Y_PACK or max(ys) <= -Y_PACK):
            rep(False, f"{ref} underside part inside the pack zone |y| < 21.9")
        for (px, py) in POSTS:      # pilasters dia 7.6
            dd = dist_pt_poly((px, py), fb)
            if dd < 3.8 + 0.5:
                rep(False, f"{ref} underside body {dd:.2f} from a post centre (pilaster r 3.8 + 0.5)")
        for (px, py) in COLLAR:
            dd = dist_pt_poly((px, py), crt)
            if dd < 3.5 and h > 6.1:
                rep(False, f"{ref} {h} mm tall over a collar screw head (limit 6.1)")
    # antenna keep-out: nothing of any part's copper or courtyard (U1 itself excepted)
    if ref != "U1":
        for q in p["pads"]:
            if q["poly"] and overlap(q["poly"], ko_antenna):
                rep(False, f"{ref} pad {q['num']} inside the antenna area")
            if q["poly"] and overlap(q["poly"], ko_ext) and not (p["side"] == "F" and ref.startswith("D")):
                rep(False, f"{ref} pad {q['num']} inside the antenna keep-out extension")
    # slots: no courtyard within 0.3 of a slot (top and bottom)
    for a in D["slots"]:
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        sl = [(rr * ca - v * sa, rr * sa + v * ca) for rr, v in ((23.1 - 0.3, -2.0), (26.8, -2.0), (26.8, 2.0), (23.1 - 0.3, 2.0))]
        if overlap(crt, sl):
            rep(False, f"{ref} courtyard within 0.3 of the slot at {a:.0f} degrees")

refs = sorted(P)
for i, a in enumerate(refs):
    for b in refs[i + 1:]:
        if P[a]["side"] != P[b]["side"] or not P[a]["crt"] or not P[b]["crt"]:
            continue
        if overlap(P[a]["crt"], P[b]["crt"], gap=0.0):
            rep(False, f"courtyards overlap: {a} / {b} ({P[a]['side']})")
n_fail = fails
u6 = P["U6"]
r6 = math.hypot(*u6["xy"])
rep(15.0 <= r6 <= 30.0 and round(u6["rot"]) % 180 == 0 and u6["side"] == "F",
    f"U6 accelerometer on top at r {r6:.2f} (definition: 15 to 30), rotation {u6['rot']:.0f} (x axis along the board's x)")
n_fail += 0 if (15.0 <= r6 <= 30.0) else 1
rep(n_fail == 0, f"all parts: board edge, faces, heights, pack zone, posts, slots, antenna keep-out, courtyards ({n_fail} findings above)")

# tallest part on each face
for side in "FB":
    hs = sorted(((height(p["fpid"]), r) for r, p in P.items() if p["side"] == side), reverse=True)[:3]
    lines.append(f"INFO tallest on {'top' if side == 'F' else 'underside'}: " + ", ".join(f"{r} {h}" for h, r in hs))
open(os.path.join(HERE, "reports", "layout_check.txt"), "w").write("\n".join(lines) + "\n")
print("\n".join(l for l in lines if not l.startswith("PASS")))
print(f"{fails} findings")

if "--plot" in sys.argv:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, Polygon
    fig, axs = plt.subplots(1, 2, figsize=(22, 11))
    for ax, side in zip(axs, "FB"):
        ax.set_aspect("equal"); ax.set_xlim(-39, 39); ax.set_ylim(-39, 39)
        ax.add_patch(Circle((0, 0), R_BOARD, fill=False, lw=1))
        ax.add_patch(Circle((0, 0), 38.5, fill=False, lw=0.5, ls=":"))
        ax.axhspan(-Y_PACK, Y_PACK, color="#ddeeff", alpha=0.5 if side == "B" else 0.15)
        ax.add_patch(Polygon(ko_antenna, color="#ffcccc", alpha=0.6))
        ax.add_patch(Polygon(ko_ext, color="#ffe5cc", alpha=0.6))
        for (px, py) in POSTS:
            ax.add_patch(Circle((px, py), 3.8 if side == "B" else 3.5, color="#cccccc"))
        for (px, py) in COLLAR:
            ax.add_patch(Circle((px, py), 3.5, fill=False, ls="--", lw=0.6))
        for ref, p in P.items():
            if p["side"] != side:
                continue
            if p["crt"]:
                ax.add_patch(Polygon(p["crt"], fill=False, lw=0.5, color="#555"))
            for q in p["pads"]:
                if q["poly"]:
                    ax.add_patch(Polygon(q["poly"], color="#c87533" if not q["net"] == "GND" else "#3a7d44", alpha=0.8))
            ax.text(p["xy"][0], p["xy"][1], ref, fontsize=5, ha="center", va="center")
        ax.set_title("TOP face (from above)" if side == "F" else "UNDERSIDE (seen from above, through the board)")
        ax.grid(True, lw=0.2)
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, "reports", "layout_check.png"), dpi=90)
    print("plot written")
