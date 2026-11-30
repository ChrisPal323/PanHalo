"""Lens review of the head (founder's eye, user's hands): mock-up solids of what the founder will see in the STEP.

Built only from the numbers of R4_head.md (section 10.2) and R4_head_light_port.md (section C2); nothing is taken from
the model modules except the r3 drum and drum top as context (read from BREP files that hh_context.py writes, if present).
Variants:
  r4    : the definitions as written (2.2 chamfer, band 2.0 on three 70 deg arcs, black back, TPU button, port)
  v2like: the change this review proposes (3.0 chamfer, band 2.6, one continuous white ring with three 4 deg gaps)
Run: python3 hh_mockup.py            -> hh_*.png next to this file and hh_mockup.log
"""
import os
import sys
from math import radians, cos, sin, sqrt

import cadquery as cq

HERE = os.path.dirname(os.path.abspath(__file__))
CAD = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", "cad", "p1"))
sys.path[:0] = [CAD, os.path.join(CAD, "review")]
import r4_tools as T  # noqa: E402

BLACK = (0.13, 0.13, 0.14, 1.0)      # MJF PA12 black (dark grey in reality)
TPU = (0.07, 0.07, 0.07, 1.0)        # black TPU (deeper black)
WHITE = (0.93, 0.93, 0.90, 1.0)      # white PETG window
DRUM = (0.20, 0.20, 0.21, 1.0)
METAL = (0.75, 0.75, 0.78, 1.0)
GREEN = (0.05, 0.05, 0.06, 1.0)      # head board: black mask
import tempfile  # noqa: E402
CTX = os.path.join(tempfile.gettempdir(), "hh_ctx")   # written by hh_context.py
LOG = []


def log(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    LOG.append(s)


def revolve(pts, a0=0.0, a1=360.0):
    """Revolve an (r, z) polygon about z from angle a0 to a1 (deg, ccw from +x)."""
    w = cq.Workplane("XZ").polyline(pts).close().revolve(a1 - a0, (0, 0, 0), (0, 1, 0))
    s = w.val()
    # XZ workplane revolve about its local y (= global z): starts at +x and turns ... rotate to a0
    return s.rotate(cq.Vector(0, 0, 0), cq.Vector(0, 0, 1), a0)


def cyl(r, z0, z1):
    return cq.Solid.makeCylinder(r, z1 - z0, cq.Vector(0, 0, z0))


def box(x0, x1, y0, y1, z0, z1):
    return cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, cq.Vector(x0, y0, z0))


def stadium_y(w, h, zc, y0, y1):
    """Horizontal stadium (w wide in x, h tall in z, round ends left and right) as a prism from y0 to y1."""
    r = h / 2.0
    s = cq.Workplane("XZ", origin=(0, y0, 0)).center(0, zc).slot2D(w, h, 0).extrude(-(y1 - y0)).val()
    return s


def cap(var):
    """The cap M-G02 as a cup, with the chamfer, the button's conical hole, the window slots (filled by white segments)."""
    if var == "r4":
        ch = 2.2
    else:
        ch = 3.0
    zt, zp, rb = 54.6, 53.6, 38.5
    prof = [(12.4, zt), (40.0 - ch, zt), (40.0, zt - ch), (40.0, 37.0), (rb, 37.0), (rb, zp), (11.6, zp)]
    c = revolve(prof)
    # slot band on the chamfer: from s0 to s1 mm along the chamfer from its lower edge, square-cut lips
    if var == "r4":
        s0, s1 = 0.55, 2.55
        arcs = [(g - 35.0, g + 35.0) for g in (0.0, 180.0, 270.0)]
    else:
        s0, s1 = 0.55, 0.55 + 2.6
        arcs = [(100.0, 208.0), (212.0, 328.0), (332.0, 359.99), (0.0, 80.0)]   # (332 to 80 split at 0 for the kernel) 4 deg gaps at 210 and 330; the port's 20 deg gap at 90
    k = 1 / sqrt(2)
    lo = (40.0 - s0 * k, zt - ch + s0 * k)
    hi = (40.0 - s1 * k, zt - ch + s1 * k)
    depth = 1.8
    slot = [lo, hi, (hi[0] - depth * k, hi[1] - depth * k), (lo[0] - depth * k, lo[1] - depth * k)]
    seg_prof = [(lo[0] - 0.1 * k, lo[1] - 0.1 * k), (hi[0] - 0.1 * k, hi[1] - 0.1 * k),
                (hi[0] - 1.2 * k, hi[1] - 1.2 * k), (lo[0] - 1.2 * k, lo[1] - 1.2 * k)]
    segs = []
    for a0, a1 in arcs:
        sl = revolve(slot, a0, a1)
        c = c.cut(sl)
        segs.append(revolve(seg_prof, a0 + 0.05, a1 - 0.05))
    log(var, "band corners (r,z):", [tuple(round(v, 2) for v in lo), tuple(round(v, 2) for v in hi)],
        "band width on the chamfer", round(s1 - s0, 2), "seen from above", round((s1 - s0) * k, 2),
        "white length per arc at r", round((lo[0] + hi[0]) / 2, 1), "=", [round(radians(a1 - a0) * (lo[0] + hi[0]) / 2, 1) for a0, a1 in arcs], "mm;",
        "white share of the circumference", round(sum(a1 - a0 for a0, a1 in arcs) / 360.0, 2))
    # USB opening at +y: stadium 13.2 x 7.3 centred z 49.25 through the wall, strap notch 4.4 x 2.5 under it
    op = stadium_y(13.2, 7.3, 49.25, 36.0, 41.0)
    notch = box(-2.2, 2.2, 36.0, 41.0, 45.6 - 2.5, 45.9)
    c = c.cut(op).cut(notch)
    # nail groove under the latch at 180 deg: 8 wide, r 37.7 to 39.0, z 37.0 to 38.5 (latch pad thickening left out)
    g = box(-39.0, -37.7, -4.0, 4.0, 36.9, 38.5)
    c = c.cut(g)
    return c, segs


def button():
    sec = [(0, 53.55), (2.0, 53.55), (2.0, 53.65), (11.5, 53.65), (11.5, 53.6), (11.6, 53.6), (12.4, 54.6), (11.85, 54.6),
           (11.5, 54.25), (6.0, 54.25), (6.0, 54.1), (0.001, 54.1)]
    sec[0] = (0.001, 53.55)
    return revolve(sec)


def port_inside():
    """What stands behind the opening: the shroud's front block (face on r 38.2, x +-9) with the channel and brow,
    the socket shell 8.94 x 3.31 (front y 37.95) and its mouth; the board edge (r 37.3) above."""
    blk = cyl(38.2, 38.5, 53.3).intersect(box(-9.0, 9.0, 34.5, 39.0, 38.5, 53.3))
    blk = blk.cut(cyl(37.45, 50.9, 53.4))                 # band above the board is r 37.45 to 38.2
    blk = blk.cut(box(-4.62, 4.62, 29.0, 39.0, 47.44, 50.9))   # channel for the shell
    shell = box(-4.47, 4.47, 30.6, 37.95, 47.59, 50.90)
    mouth = box(-3.4, 3.4, 33.0, 38.1, 48.25, 50.25)
    shell = shell.cut(mouth)
    tongue = box(-3.3, 3.3, 33.0, 37.2, 49.05, 49.45)
    board = cyl(37.3, 50.9, 51.9)
    return [(blk, BLACK), (shell, METAL), (tongue, (0.9, 0.8, 0.4, 1.0)), (board, GREEN)]


def cover_in():
    """The TPU cover closed: the opening's stadium, 1.5 deep (r 38.5 to the outer face 0.1 under flush)."""
    op = stadium_y(13.0, 7.1, 49.25, 36.0, 41.0)
    shell = cyl(39.9, 37.0, 54.0).cut(cyl(38.5, 36.0, 55.0))
    ch = revolve([(40.0, 52.4), (37.8, 54.6), (45, 54.6), (45, 52.4)])
    return op.intersect(shell).cut(ch.translate(cq.Vector(0, 0, -0.1)))


def context():
    its = []
    if os.path.isdir(CTX):
        for f in sorted(os.listdir(CTX)):
            if f.split(".")[0] in ("M-T01", "M-FW01"):
                try:
                    s = cq.Shape.importBrep(os.path.join(CTX, f))
                    its.append((s, DRUM))
                except Exception as e:  # noqa
                    log("context skip", f, e)
    if not its:
        its.append((cyl(61.5, 0.3, 27.0), DRUM))
        its.append((cyl(31.5, 27.0, 37.0), DRUM))
    return its


def scene(var, cover=True):
    c, segs = cap(var)
    its = [(c, BLACK), (button(), TPU)] + [(s, WHITE) for s in segs]
    if cover:
        its.append((cover_in(), TPU))
    else:
        its += port_inside()
    return its


if __name__ == "__main__":
    ctx = context()
    jobs = sys.argv[1:] or ["cook", "top", "back_open", "back_closed", "v2like_cook", "v2like_top", "below"]
    for j in jobs:
        if j == "cook":
            T.picture(ctx + scene("r4"), os.path.join(HERE, "hh_01_r4_cook_30deg.png"), 30, -90,
                      "r4 head as defined, unlit, from the cook's side, 30 deg above (mock-up from the definitions' numbers)",
                      centre=(0, 0, 40), half_w=75)
        elif j == "top":
            T.picture(ctx + scene("r4"), os.path.join(HERE, "hh_02_r4_top.png"), 89, -90,
                      "r4 head from above (cook at the bottom): three white arcs, black back over the port, TPU button disc",
                      centre=(0, 0, 54), half_w=62)
        elif j == "back_open":
            T.picture(ctx + scene("r4", cover=False), os.path.join(HERE, "hh_03_r4_port_open.png"), 10, 90,
                      "r4 USB port, cover out, from the back 10 deg above: shroud, brow, socket mouth",
                      centre=(0, 40, 48), half_w=14)
        elif j == "back_closed":
            T.picture(ctx + scene("r4"), os.path.join(HERE, "hh_04_r4_back_closed.png"), 20, 90,
                      "r4 head from the back, cover in: the port's bite in the chamfer, the black back quarter",
                      centre=(0, 30, 45), half_w=48)
        elif j == "v2like_cook":
            T.picture(ctx + scene("v2like"), os.path.join(HERE, "hh_05_proposed_cook_30deg.png"), 30, -90,
                      "PROPOSED: chamfer 3.0, band 2.6, one white ring with three 4 deg gaps (as the V2 review), unlit",
                      centre=(0, 0, 40), half_w=75)
        elif j == "v2like_top":
            T.picture(ctx + scene("v2like"), os.path.join(HERE, "hh_06_proposed_top.png"), 89, -90,
                      "PROPOSED from above: one white ring: 4 deg gaps at 210 and 330 deg, a 20 deg gap at the port (90 deg)",
                      centre=(0, 0, 54), half_w=62)
        elif j == "below":
            T.picture(ctx + scene("r4"), os.path.join(HERE, "hh_07_r4_left_low.png"), 5, 180,
                      "r4 head from the cook's left, 5 deg above: latch side (no mark shows where the nail goes)",
                      centre=(0, 0, 42), half_w=48)
    open(os.path.join(HERE, "hh_mockup.log"), "w").write("\n".join(LOG) + "\n")
