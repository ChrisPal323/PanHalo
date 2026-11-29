"""PanHalo P1 - section and plan sketches (SVG) cut from the CAD, for DESIGN_NOTES.md and the engineers.

    python3 sketches.py          writes drawings/sketch_*.svg

Each section is the exact cut of every part with a half plane through the axis (BRepAlgoAPI_Section), drawn
to scale with labels. No rendering: light files, modest CPU.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from OCP.BRepAlgoAPI import BRepAlgoAPI_Section  # noqa: E402
from OCP.gp import gp_Dir, gp_Pln, gp_Pnt  # noqa: E402
import cadquery as cq  # noqa: E402

import assembly  # noqa: E402
from params import PARAMS, derive  # noqa: E402
from lib import rot  # noqa: E402

OUTD = os.path.join(HERE, "drawings")
COL = {"lid": "#3b6ea5", "puck": "#222222", "board": "#1e7b34", "silicone": "#b07d2a", "bought": "#8a2be2", "dome": "#5fa8d3"}


def colour(p):
    if p.pn == "M-D01":
        return COL["dome"]
    if p.process == "CUT":
        return COL["silicone"]
    if p.process == "BOUGHT":
        return COL["bought"]
    return COL.get(p.group, "#555")


def section_lines(shape, deg, window):
    s = rot(shape, -deg) if deg else shape
    sec = BRepAlgoAPI_Section(s.wrapped, gp_Pln(gp_Pnt(0, 0, 0), gp_Dir(0, 1, 0)), False)
    sec.Build()
    if not sec.IsDone():
        return []
    out = []
    x0, x1, z0, z1 = window
    for e in cq.Shape.cast(sec.Shape()).Edges():
        try:
            n = max(2, min(80, int(e.Length() / 0.4) + 2))
            pts = [e.positionAt(i / (n - 1)) for i in range(n)]
        except Exception:  # noqa
            continue
        seg = [(p.x, p.z) for p in pts]
        if max(x for x, z in seg) < -0.01:
            continue
        seg = [(max(x, 0.0), z) for x, z in seg]
        if all(not (x0 - 1 <= x <= x1 + 1 and z0 - 1 <= z <= z1 + 1) for x, z in seg):
            continue
        out.append(seg)
    return out


class SVG:
    def __init__(self, window, scale, title, w_extra=230):
        self.x0, self.x1, self.z0, self.z1 = window
        self.k = scale
        self.W = (self.x1 - self.x0) * scale + w_extra
        self.H = (self.z1 - self.z0) * scale + 60
        self.items = []
        self.title = title

    def X(self, x):
        return 20 + (x - self.x0) * self.k

    def Y(self, z):
        return 40 + (self.z1 - z) * self.k

    def poly(self, pts, col, w=1.0, dash=None):
        d = " ".join("%.1f,%.1f" % (self.X(x), self.Y(z)) for x, z in pts)
        self.items.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="%.2f"%s/>' % (d, col, w, ' stroke-dasharray="%s"' % dash if dash else ""))

    def text(self, x, z, s, col="#000", size=10, anchor="start"):
        self.items.append('<text x="%.1f" y="%.1f" font-family="Helvetica,Arial,sans-serif" font-size="%d" fill="%s" text-anchor="%s">%s</text>' % (
            self.X(x), self.Y(z), size, col, anchor, s.replace("&", "&amp;").replace("<", "&lt;")))

    def label(self, x, z, s, col="#000", dx=12, dz=6):
        self.items.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="0.6"/>' % (
            self.X(x), self.Y(z), self.X(x + dx), self.Y(z + dz), col))
        self.text(x + dx + 0.5, z + dz, s, col, 9)

    def hline(self, z, s, col="#999"):
        self.poly([(self.x0, z), (self.x1, z)], col, 0.5, "3,3")
        self.text(self.x1 + 1, z - 0.3, s, col, 9)

    def save(self, path):
        head = '<svg xmlns="http://www.w3.org/2000/svg" width="%.0f" height="%.0f" viewBox="0 0 %.0f %.0f">' % (self.W, self.H, self.W, self.H)
        bg = '<rect width="100%" height="100%" fill="#ffffff"/>'
        t = '<text x="20" y="22" font-family="Helvetica,Arial,sans-serif" font-size="13" font-weight="bold">%s</text>' % self.title
        open(path, "w").write("\n".join([head, bg, t] + self.items + ["</svg>"]))


def section_sketch(parts, deg, window, scale, title, path, labels=(), hlines=()):
    svg = SVG(window, scale, title)
    for p in parts:
        bb = p.shape.BoundingBox()
        if bb.zmax < window[2] - 2 or bb.zmin > window[3] + 2:
            continue
        for seg in section_lines(p.test_shape() if p.pn in ("M-K01",) and False else p.shape, deg, window):
            svg.poly(seg, colour(p), 0.9)
    for z, s in hlines:
        svg.hline(z, s)
    for x, z, s, dx, dz in labels:
        svg.label(x, z, s, dx=dx, dz=dz)
    svg.save(path)


def plan_sketch(parts, P, D, path):
    from math import cos, radians, sin
    R = 70.0
    svg = SVG((-R, R, -R, R), 4.0, "Module B drum, plan (seen from above; +x = pan handle side)", w_extra=40)

    def circ(r, col, w=0.8, dash=None, a0=0, a1=360):
        n = max(8, int((a1 - a0) / 2))
        svg.poly([(r * cos(radians(a0 + (a1 - a0) * i / n)), r * sin(radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)], col, w, dash)
    circ(P["puck_r"], "#222", 1.2)
    circ(P["puck_r"] - P["drum_wall"], "#222", 0.6)
    a0, a1 = P["seam_arc"]
    circ(P["puck_r"] + 1.5, "#d35400", 3.0, None, a0, a1)
    svg.text(-P["puck_r"] - 9, 0, "seam 120 deg", "#d35400", 10, "end")
    s, h, tol = P["blower_body"]
    a = s / 2
    svg.poly([(-a, -a), (a, -a), (a, a), (-a, a), (-a, -a)], COL["bought"], 1.2)
    svg.poly([(-a, -a + 1.5), (-a - 3, -a + 1.5), (-a - 3, -a + 31.5), (-a, -a + 31.5)], COL["bought"], 1.0, "2,2")
    svg.text(-a + 2, -a + 33, "outlet (one end, UNCONFIRMED)", COL["bought"], 8)
    svg.text(0, a - 6, "blower 75.7 x 75.7 (body located on +x and +y ribs)", COL["bought"], 9, "middle")
    for ang in P["diffuser_walls"]:
        r0 = (s / 2 + tol) / abs(sin(radians(ang))) + P["blower_side_clear"]
        svg.poly([(r0 * cos(radians(ang)), r0 * sin(radians(ang))), (60 * cos(radians(ang)), 60 * sin(radians(ang)))], "#222", 2.0)
    for ang in P["struts"][0]:
        svg.poly([(57 * cos(radians(ang)), 57 * sin(radians(ang))), (59.5 * cos(radians(ang)), 59.5 * sin(radians(ang)))], "#222", 2.5)
    for ang, rr in P["drum_top_screws"]:
        x, y = rr * cos(radians(ang)), rr * sin(radians(ang))
        circ_pts = [(x + 4.85 * cos(radians(t)), y + 4.85 * sin(radians(t))) for t in range(0, 361, 20)]
        svg.poly(circ_pts, "#222", 0.8)
    ta = P["tab_angle"]
    tr0, tr1 = P["tab_r"]
    c, s_ = cos(radians(ta)), sin(radians(ta))
    svg.poly([(tr0 * c - 4 * -s_, tr0 * s_ - 4 * c), (tr1 * c - 4 * -s_, tr1 * s_ - 4 * c), (tr1 * c + 4 * -s_, tr1 * s_ + 4 * c), (tr0 * c + 4 * -s_, tr0 * s_ + 4 * c),
              (tr0 * c - 4 * -s_, tr0 * s_ - 4 * c)], COL["board"], 1.2)
    svg.text(10, -50, "sensor tab M-E03 (Hall at r 33.25)", COL["board"], 9)
    circ(P["neck_r"][1], "#555", 0.8, "4,2")
    circ(P["plate"][0], "#777", 0.6, "1,2")
    circ(P["deck_hole_r"], "#222", 0.6, "3,3")
    svg.text(0, -P["deck_hole_r"] + 3, "deck hole r 30.5", "#222", 8, "middle")
    ta, tr = P["tstat_pos"]
    svg.text(tr * cos(radians(ta)) - 3, tr * sin(radians(ta)), "thermostat", "#8a2be2", 8, "end")
    pa, pr_ = P["probe_pos"]
    svg.text(pr_ * cos(radians(pa)) + 2, pr_ * sin(radians(pa)) + 2, "probe", "#8a2be2", 8)
    svg.text(62, 2, "-> pan handle", "#999", 9)
    svg.save(path)


def main():
    os.makedirs(OUTD, exist_ok=True)
    P = PARAMS
    parts, D = assembly.build(P, verbose=False)
    zr = P["seat_plane_z"]
    hl = [(zr, "seat plane z -73.0 (pan rim)"), (P["top_edge_z"], "drum edge z %.1f (V4 27.0)" % P["top_edge_z"]),
          (D["head_top"], "head top z %.1f = %.1f above the rim" % (D["head_top"], D["head_top_above_rim"])), (0.0, "z 0 (dome at r 46)")]
    lab = [(40, D["blower_z"][1] - 6, "blower", 25, 8), (P["puck_r"], D["seam_lip_z"], "seam 30 deg (sharp lower lip)", 8, 4),
           (25, D["pb_z"][1] + 3, "power board on the plate", 30, 6), (30, D["hb_z"][0] + 1, "head board", 25, 6), (20, 72, "battery", 40, 2),
           (120, D["dome"].top(120), "PC dome", 10, 10), (70, -40, "basket", 10, -6), (60, -26, "pleat pack", 10, -6), (25, -5, "carbon", 15, 4)]
    section_sketch(parts, 180.0, (0, 172, -80, 92), 3.2, "P1 Module B, half section at 180 deg (seam side, away from the pan handle)",
                   os.path.join(OUTD, "sketch_moduleB_section_180.svg"), lab, hl)
    section_sketch(parts, 30.0, (0, 172, -80, 92), 3.2, "P1 Module B, half section at 30 deg (closed side; through a light-ring segment)",
                   os.path.join(OUTD, "sketch_moduleB_section_30.svg"), [], hl)
    section_sketch(parts, 180.0, (25, 66, 0, 62), 9.0, "Module B drum and neck at 180 deg: blower, diffuser ramp, seam, plate, power board",
                   os.path.join(OUTD, "sketch_moduleB_drum_180.svg"),
                   [(P["puck_r"], D["seam_lip_z"], "lower lip z %.1f" % D["seam_lip_z"], 3, -3), (P["puck_r"], P["seam_top_z"], "seam top z %.1f" % P["seam_top_z"], 3, 2),
                    (45, D["seam_lo"](45.0), "30-deg ramp (lower drum)", -16, -6), (35, 44.5, "crawl space 2.0 for wires", 2, 9)],
                   [(P["deck_top"], "deck z 11.7"), (D["blower_z"][0], "blower z 13.5 (on 3.2 sponge)"), (D["blower_z"][1], "blower top z 43.5"),
                    (P["top_edge_z"], "edge z 45.0"), (P["neck_top_z"], "neck top z 60.0")])
    section_sketch(parts, 11.25, (108, 172, -80, -54), 10.0, "Rim stack at an outer screw (11.25 deg): 1.0 seat ring, 2.0 silicone, 1.0 bands and clamp ring",
                   os.path.join(OUTD, "sketch_rim_section.svg"),
                   [(150, D["flange_z"][1], "PC dome flange 3.0", 3, 6), (140, D["sil_z"][0] + 1, "silicone 2.0 (seat plane under it)", -26, -5),
                    (165.5, D["clamp_z"][1] + 2, "nylock, spacer 6 x 5, washer", -24, 5), (117.5, D["seat_ring_z"][1] + 1, "inner screw, nut", 2, 6)],
                   [(P["seat_plane_z"], "seat plane -73.0"), (D["seat_ring_z"][1], "seat ring top %.1f" % D["seat_ring_z"][1])])
    section_sketch(parts, 1.0 + 180.0 / 116 * 0, (36, 78, -45, -14), 12.0, "Basket M-K01 (6061, wall 1.0) through a slot: cone r 41-50, 116 radial slots 1.5 wide",
                   os.path.join(OUTD, "sketch_basket_section.svg"),
                   [(45, -39.0, "slot (vertical cutter dia 1.5)", -8, -4), (73.65, -22.6, "detent bead", 2, 2), (72, -31.05, "ledge (G10)", 2, -3)],
                   [(P["bk_dish_under_z"], "dish underside -43.0 (food room 30.0)"), (P["pack_z"][0], "pack bottom -31.0")])
    plan_sketch(parts, P, D, os.path.join(OUTD, "sketch_moduleB_plan.svg"))
    print("sketches written to", OUTD)


if __name__ == "__main__":
    main()
