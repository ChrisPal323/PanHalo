"""A-print audit: zoomed layer plots of chosen places (part grey, supports orange), with the plan gaps measured.

    python3 fdm/out/audit_print/zoom.py
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..", "..")))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import trimesh
from shapely.geometry import Point, box
from shapely.ops import unary_union
from fdm.printcheck import layers_of, _polys

STL = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", "..", "..", "build_proto", "stl"))
H = 0.2
CACHE = {}


def load(f):
    if f in CACHE:
        return CACHE[f]
    m = trimesh.load(os.path.join(STL, f), force="mesh")
    m.merge_vertices()
    b = sorted(m.split(only_watertight=False), key=lambda x: -abs(x.volume))
    _, PP, _ = layers_of(b[0], H)
    PS = [layers_of(s, H)[1] for s in b[1:]]
    CACHE[f] = (PP, PS)
    return CACHE[f]


def L(P, k):
    return P[k] if 0 <= k < len(P) else None


def zoom(f, r, ang, half, ks, tag):
    PP, PS = load(f)
    cx, cy = r * math.cos(math.radians(ang)), r * math.sin(math.radians(ang))
    win = box(cx - half, cy - half, cx + half, cy + half)
    fig, axs = plt.subplots(1, len(ks), figsize=(4.2 * len(ks), 4.4))
    if len(ks) == 1:
        axs = [axs]
    for ax, k in zip(axs, ks):
        p = L(PP, k)
        pw = p.intersection(win) if p is not None and not p.is_empty else None
        sw = [s[k].intersection(win) for s in PS if k < len(s) and not s[k].is_empty]
        sw = [g for g in sw if not g.is_empty]
        su = unary_union(sw) if sw else None
        for g, col in ((pw, "0.55"), (su, "tab:orange")):
            if g is None or g.is_empty:
                continue
            for q in _polys(g):
                xs, ys = q.exterior.xy
                ax.fill(xs, ys, color=col, alpha=0.8, lw=0.3, ec="k")
                for i in q.interiors:
                    xs, ys = i.xy
                    ax.fill(xs, ys, color="white", lw=0)
        gap = pw.distance(su) if (pw is not None and su is not None and not pw.is_empty) else None
        # also gaps inside the part (slits)
        ax.set_title("z %.1f-%.1f  part-sup gap %s" % (k * H, k * H + H, "%.3f" % gap if gap is not None else "-"), fontsize=8)
        ax.set_xlim(cx - half, cx + half); ax.set_ylim(cy - half, cy + half); ax.set_aspect("equal")
        print(tag, "layer z %.1f: part area %.2f, support area %.2f, part-support gap %s" % (k * H, pw.area if pw is not None else 0,
              su.area if su is not None else 0, "%.3f" % gap if gap is not None else "-"))
    fig.suptitle("%s  %s  (r %.1f, %.1f deg, window %.1f mm)" % (f, tag, r, ang, 2 * half), fontsize=9)
    fig.savefig(os.path.join(HERE, "png", "zoom_%s.png" % tag), dpi=110)
    plt.close(fig)


if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "png"), exist_ok=True)
    zoom("23_M-G01_head-base.stl", 33.0, 210.0, 8.0, [0, 1, 2, 5], "base_tongue")
    zoom("10_M-C10_filter-frame.stl", 63.9, 5.0, 4.0, [25, 50, 70], "frame_spoke_sup")
    zoom("10_M-C10_filter-frame.stl", 30.0, 60.0, 30.0, [10, 70], "frame_spokes_overview")
    zoom("09_M-K01_basket.stl", 74.2, 97.3, 5.0, [70, 74, 76], "basket_arm")
    zoom("07_M-C01_cartridge-cap.stl", 36.3, 50.0, 4.0, [70, 71, 72, 73], "cap_ear_foot")
    zoom("28_M-G02_head-cap.stl", 39.4, 195.0, 5.0, [9, 10, 11, 12], "headcap_slotcomb")
    zoom("28_M-G02_head-cap.stl", 38.0, 228.0, 4.0, [26, 40, 55, 66], "headcap_pocketcomb")
    zoom("12_M-FW01_lower-drum.stl", 43.0, 254.8, 4.0, [47, 48, 49], "drum_piece0")
    zoom("12_M-FW01_lower-drum.stl", 55.9, 310.2, 3.0, [65, 70], "drum_slit")
    # cap: top face height under each ear foot (part's highest layer under the foot strips)
    PP, PS = load("07_M-C01_cartridge-cap.stl")
    for s in PS[-3:]:
        ks = [k for k, g in enumerate(s) if not g.is_empty]
        foot = s[ks[0]]
        for k in range(ks[0] - 3, ks[0] + 1):
            a = PP[k].intersection(foot).area if not PP[k].is_empty else 0
            print("cap ear foot (layers %d..): part under the foot strip in layer z %.1f-%.1f: %.2f mm2 (foot %.2f mm2)" % (ks[0], k * H, k * H + H, a, foot.area))
    # cap: exact top-face height there, from the mesh (vertex z near the foot)
    import numpy as np
    m = trimesh.load(os.path.join(STL, "07_M-C01_cartridge-cap.stl"), force="mesh")
    for c in ((23.4, 27.9), (-35.9, 6.3), (12.5, -34.3)):
        o = np.array([[c[0], c[1], 40.0]]); d = np.array([[0, 0, -1.0]])
        loc, ri, ti = m.ray.intersects_location(o, d)
        zs = sorted(set(round(float(z), 3) for z in loc[:, 2]), reverse=True)
        print("cap: ray down at", c, "hits z", zs[:8])
    # frame: support thin places
    PP, PS = load("10_M-C10_filter-frame.stl")
    for i, s in enumerate(PS):
        t = 0.0
        for g in s:
            if g.is_empty:
                continue
            t += g.difference(g.buffer(-0.2).buffer(0.2, join_style="mitre", mitre_limit=8.0)).area
        if t > 1:
            print("frame support piece %d: thinner than 0.40 summed over layers %.1f mm2 (piece volume share)" % (i, t))
    # head cap pocket comb: layer with the smallest area
    PP, PS = load("28_M-G02_head-cap.stl")
    for i, s in enumerate(PS):
        ks = [k for k, g in enumerate(s) if not g.is_empty]
        if not ks:
            continue
        a = [(s[k].area, k, len(_polys(s[k]))) for k in ks]
        mn = min(a)
        jumps = [k for k in ks[1:] if not s[k - 1].is_empty and s[k].intersection(s[k - 1].buffer(0.25)).area < 0.5 * s[k].area]
        print("head cap support %d: layers %.1f to %.1f, smallest layer area %.3f at z %.1f (%d pieces); layers resting less than half on the one below: %s"
              % (i, ks[0] * H, ks[-1] * H + H, mn[0], mn[1] * H, mn[2], [round(k * H, 1) for k in jumps]))
    PP, PS = load("23_M-G01_head-base.stl")
    for i, s in enumerate(PS):
        ks = [k for k, g in enumerate(s) if not g.is_empty]
        a = [(s[k].area, k, len(_polys(s[k]))) for k in ks]
        mn = min(a)
        jumps = [k for k in ks[1:] if not s[k - 1].is_empty and s[k].intersection(s[k - 1].buffer(0.25)).area < 0.5 * s[k].area]
        print("head base support %d: layers %.1f to %.1f, smallest layer area %.3f at z %.1f (%d pieces); layers resting less than half on the one below: %s"
              % (i, ks[0] * H, ks[-1] * H + H, mn[0], mn[1] * H, mn[2], [round(k * H, 1) for k in jumps]))
