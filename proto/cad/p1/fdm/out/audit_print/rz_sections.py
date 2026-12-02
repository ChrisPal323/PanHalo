"""A-print audit: r-z sections through the axis (part grey, supports orange) to judge which way each support piece comes out.

    python3 fdm/out/audit_print/rz_sections.py
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..", "..")))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import trimesh

STL = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", "..", "..", "build_proto", "stl"))


def sec(f, ang, rlim, zlim, tag):
    m = trimesh.load(os.path.join(STL, f), force="mesh")
    m.merge_vertices()
    b = sorted(m.split(only_watertight=False), key=lambda x: -abs(x.volume))
    a = math.radians(ang)
    n = np.array([-math.sin(a), math.cos(a), 0.0])
    u = np.array([math.cos(a), math.sin(a), 0.0])
    fig, ax = plt.subplots(figsize=(11, 4.5))
    for i, body in enumerate(b):
        s = body.section(plane_origin=[0, 0, 0], plane_normal=n)
        if s is None:
            continue
        for ent in s.discrete:
            P = np.asarray(ent)
            r = P @ u
            if np.all(r < 0):
                continue
            ax.plot(r, P[:, 2], color=("0.35" if i == 0 else "tab:orange"), lw=0.8)
    ax.set_xlim(*rlim); ax.set_ylim(*zlim); ax.set_aspect("equal"); ax.grid(True, lw=0.3)
    ax.set_xlabel("r (mm) at %.1f deg" % ang); ax.set_ylabel("print z (mm)")
    ax.set_title("%s: r-z section at %.1f deg (grey part, orange support)" % (f, ang), fontsize=9)
    fig.savefig(os.path.join(HERE, "png", "rz_%s.png" % tag), dpi=120, bbox_inches="tight")
    plt.close(fig)
    print("drawn", tag)


if __name__ == "__main__":
    sec("09_M-K01_basket.stl", 15.0, (44, 80), (0, 10), "basket_15")
    sec("10_M-C10_filter-frame.stl", 5.0, (0, 76), (0, 42), "frame_5")
    sec("10_M-C10_filter-frame.stl", 60.0, (0, 76), (0, 42), "frame_60")
    sec("07_M-C01_cartridge-cap.stl", 50.0, (30, 78), (0, 20), "cap_50")
    sec("12_M-FW01_lower-drum.stl", 15.0, (25, 63), (0, 19), "drum_15")
    sec("04_M-D01_dome.stl", 15.0, (40, 110), (0, 71), "dome_15")
