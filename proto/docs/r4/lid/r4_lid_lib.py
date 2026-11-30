"""P1 round r4, lower lid definition: helpers for the two check scripts in this folder (rim_r4_check.py, cartridge_r4_check.py).

They import the r3 model modules from proto/cad/p1 (nothing there is changed) and draw section sketches as PNG with matplotlib.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CAD = os.path.normpath(os.path.join(HERE, "..", "..", "..", "cad", "p1"))
if CAD not in sys.path:
    sys.path.insert(0, CAD)

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from lib import box, rot  # noqa: E402

Z0, ZAX = V(0, 0, 0), V(0, 0, 1)


def section_polys(shape, deg=0.0, size=400.0):
    """Cut a solid with the half plane at angle deg (r >= 0). Returns a list of outlines [(r, z), ...] (outer wires only,
    plus inner wires as separate outlines flagged), taken from the faces of a 0.02 thick slab."""
    slab = box(0.0, size, -0.01, 0.01, -size, size)
    s = shape.rotate(Z0, ZAX, -deg) if deg else shape
    try:
        cut = s.intersect(slab)
    except Exception:  # noqa
        return []
    out = []
    for f in cut.Faces():
        n = f.normalAt()
        if abs(abs(n.y) - 1.0) > 1e-3 or f.Center().y < 0:      # keep the +y faces of the slab pieces
            continue
        for w, hole in [(f.outerWire(), False)] + [(iw, True) for iw in f.innerWires()]:
            pts = []
            for e in w.Edges():                                  # ordered edges of the wire
                k = max(2, min(60, int(e.Length() / 0.15) + 2))
                seg = [e.positionAt(i / (k - 1.0)) for i in range(k)]
                pts.append([(p.x, p.z) for p in seg])
            # chain the edge polylines into one loop
            loop = pts.pop(0)
            while pts:
                last = loop[-1]
                best, bi, rev = 1e9, -1, False
                for i, sg in enumerate(pts):
                    d0 = (sg[0][0] - last[0]) ** 2 + (sg[0][1] - last[1]) ** 2
                    d1 = (sg[-1][0] - last[0]) ** 2 + (sg[-1][1] - last[1]) ** 2
                    if d0 < best:
                        best, bi, rev = d0, i, False
                    if d1 < best:
                        best, bi, rev = d1, i, True
                sg = pts.pop(bi)
                loop += (sg[::-1] if rev else sg)
            out.append((loop, hole))
    return out


def cyl_section_polys(shape, r, a0, a1, z0, z1):
    """Cut a solid with a thin cylindrical shell of radius r between the angles a0 and a1 (deg): the developed section along a
    circle. Returns outlines [(s, z), ...] with s = arc length from a0 (mm)."""
    from math import atan2, degrees, radians
    shell = cq.Solid.makeCylinder(r + 0.01, z1 - z0, V(0, 0, z0), ZAX, a1 - a0).cut(
        cq.Solid.makeCylinder(r - 0.01, z1 - z0 + 2, V(0, 0, z0 - 1), ZAX, 360.0))
    shell = shell.rotate(Z0, ZAX, a0)
    try:
        cut = shape.intersect(shell)
    except Exception:  # noqa
        return []
    out = []
    for f in cut.Faces():
        vr = [(v.X ** 2 + v.Y ** 2) ** 0.5 for v in f.Vertices()]
        if f.geomType() != "CYLINDER" or not vr or sum(vr) / len(vr) < r + 0.005:    # the shell's outer cylindrical faces only
            continue
        if sum(1 for x in vr if abs(x - (r + 0.01)) < 2e-3) < 0.7 * len(vr):       # (a hole whose axis lies on the circle adds a corner or two off it)
            continue
        for w, hole in [(f.outerWire(), False)] + [(iw, True) for iw in f.innerWires()]:
            pts = []
            for e in w.Edges():
                k = max(2, min(80, int(e.Length() / 0.15) + 2))
                seg = [e.positionAt(i / (k - 1.0)) for i in range(k)]
                pts.append([((degrees(atan2(p.y, p.x)) - a0) % 360.0 * radians(1.0) * r, p.z) for p in seg])
            loop = pts.pop(0)
            while pts:
                last = loop[-1]
                best, bi, rev = 1e9, -1, False
                for i, sg in enumerate(pts):
                    d0 = (sg[0][0] - last[0]) ** 2 + (sg[0][1] - last[1]) ** 2
                    d1 = (sg[-1][0] - last[0]) ** 2 + (sg[-1][1] - last[1]) ** 2
                    if d0 < best:
                        best, bi, rev = d0, i, False
                    if d1 < best:
                        best, bi, rev = d1, i, True
                sg = pts.pop(bi)
                loop += (sg[::-1] if rev else sg)
            out.append((loop, hole))
    return out


def plan_polys(shape, z, deg=0.0, size=400.0):
    """Cut a solid with the horizontal plane at height z (a 0.02 slab); the solid is first turned by -deg about the axis, so that
    the place of interest lies on +x. Returns outlines [(x, y), ...]."""
    slab = box(-size, size, -size, size, z - 0.01, z + 0.01)
    s = shape.rotate(Z0, ZAX, -deg) if deg else shape
    try:
        cut = s.intersect(slab)
    except Exception:  # noqa
        return []
    out = []
    for f in cut.Faces():
        n = f.normalAt()
        if abs(n.z - 1.0) > 1e-3:
            continue
        for w, hole in [(f.outerWire(), False)] + [(iw, True) for iw in f.innerWires()]:
            pts = []
            for e in w.Edges():
                k = max(2, min(400, int(e.Length() / 0.15) + 2))
                seg = [e.positionAt(i / (k - 1.0)) for i in range(k)]
                pts.append([(q.x, q.y) for q in seg])
            loop = pts.pop(0)
            while pts:
                last = loop[-1]
                best, bi, rev = 1e9, -1, False
                for i, sg in enumerate(pts):
                    d0 = (sg[0][0] - last[0]) ** 2 + (sg[0][1] - last[1]) ** 2
                    d1 = (sg[-1][0] - last[0]) ** 2 + (sg[-1][1] - last[1]) ** 2
                    if d0 < best:
                        best, bi, rev = d0, i, False
                    if d1 < best:
                        best, bi, rev = d1, i, True
                sg = pts.pop(bi)
                loop += (sg[::-1] if rev else sg)
            out.append((loop, hole))
    return out


def draw(ax, polys, colour, alpha=1.0, edge="#222222", lw=0.6, zorder=1):
    """Fill section outlines; holes are painted white on top."""
    from matplotlib.patches import Polygon
    for loop, hole in polys:
        if not hole:
            ax.add_patch(Polygon(loop, closed=True, facecolor=colour, edgecolor=edge, linewidth=lw, alpha=alpha, zorder=zorder))
    for loop, hole in polys:
        if hole:
            ax.add_patch(Polygon(loop, closed=True, facecolor="white", edgecolor=edge, linewidth=lw, zorder=zorder + 0.1))


def note(ax, xy, text, xytext, size=7.5, colour="#000000"):
    ax.annotate(text, xy=xy, xytext=xytext, fontsize=size, color=colour, arrowprops=dict(arrowstyle="-", lw=0.5, color=colour), zorder=20)


def finish(fig, ax, window, title, path, xlabel="r (mm)", ylabel="z (mm)"):
    x0, x1, z0, z1 = window
    ax.set_xlim(x0, x1)
    ax.set_ylim(z0, z1)
    ax.set_aspect("equal")
    ax.set_xlabel(xlabel, fontsize=8)
    ax.set_ylabel(ylabel, fontsize=8)
    ax.tick_params(labelsize=7)
    ax.grid(True, lw=0.3, color="#cccccc", zorder=0)
    ax.set_title(title, fontsize=9)
    fig.savefig(path, dpi=170, bbox_inches="tight")
