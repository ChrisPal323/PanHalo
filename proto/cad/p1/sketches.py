"""PanHalo P1 (revision 2 design) - section sketches (SVG) cut from the CAD, for DESIGN_NOTES.md and the engineers.

Copied from the first revision and brought up to date (colours by half and owner; no rendering, light files).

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
from params import P, glass_top  # noqa: E402
from lib import rot  # noqa: E402

OUTD = os.path.join(HERE, "drawings")
COL = {"lid": "#3b6ea5", "puck": "#222222", "board": "#1e7b34", "silicone": "#b07d2a", "bought": "#8a2be2", "dome": "#5fa8d3"}


def colour(p):
    if p.pn == "M-D01":
        return COL["dome"]
    if p.process == "CUT" and not p.bought:
        return COL["silicone"]
    if p.bought or p.process == "BOUGHT":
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
        for seg in section_lines(p.shape, deg, window):
            svg.poly(seg, colour(p), 0.9)
    for z, s in hlines:
        svg.hline(z, s)
    for x, z, s, dx, dz in labels:
        svg.label(x, z, s, dx=dx, dz=dz)
    svg.save(path)



def main():
    os.makedirs(OUTD, exist_ok=True)
    parts, derived, pending = assembly.build(verbose=False)
    hl = [(P["seat_z"], "seat plane z -73.0"), (0.0, "z 0: glass top at r 46"), (P["hub_top_z"], "hub top z 3.7"),
          (P["drum_top_z"], "drum top z 27.0"), (37.0, "head underside z 37.0"), (54.6, "head top z 54.6 = 127.6 above the rim")]
    for deg in (270.0, 0.0):
        section_sketch(parts, deg, (0.0, 165.0, -76.0, 58.0), 4.0,
                       "P1 r2 (simplified, brief 10.12): half section at %.0f deg" % deg,
                       os.path.join(OUTD, "sketch_section_%03d.svg" % int(deg)), hlines=hl)
    section_sketch(parts, 270.0, (0.0, 62.0, 0.0, 40.0), 12.0, "P1 r2: the joint and the fan, half section at 270 deg",
                   os.path.join(OUTD, "sketch_joint_270.svg"),
                   hlines=[(P["hub_top_z"], "hub top 3.7"), (P["guard_z"][0], "guard 9.5"), (P["chim_z"][1], "chimney top 8.25"),
                           (30.6, "fan board 30.6"), (37.0, "head floor 37.0")])
    print("wrote drawings/sketch_section_270.svg, sketch_section_000.svg, sketch_joint_270.svg")


if __name__ == "__main__":
    main()
