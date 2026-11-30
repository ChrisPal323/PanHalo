"""PanHalo P1 (revision 2 design) - geometry helpers and the part record shared by every module.

Copied from the first revision (proto/cad/p1_r1/lib.py) and brought up to date: the Part record carries the owner
(lid / puck / board engineer), the half, the sub-assembly for the sweeps and the declared process-rule sizes.

Profile (lines, arcs, fillets in the r-z plane) is the CAD V4 helper (cad/panhalo_v4.py), trimmed.
Every part module returns a list of Part records; assembly.py collects them.
"""
import math
import os
from dataclasses import dataclass, field
from math import atan2, cos, hypot, pi, radians, sin, sqrt, tan

import cadquery as cq
from cadquery import Vector as V

Z0, ZAX = V(0, 0, 0), V(0, 0, 1)
HERE = os.path.dirname(os.path.abspath(__file__))


# ============================================================================================ the part record
@dataclass
class Part:
    pn: str                       # part number (M-xx made, BP-xx bought, SR-xx cut by hand from bought sheet, E-xx boards)
    name: str                     # short file-friendly name
    title: str                    # what it is
    group: str                    # 'lid' | 'puck' | 'board' | 'context' (the half that owns it)
    process: str                  # key of fits.PROCESS
    material: str
    shape: object = None          # cq.Shape (solid or compound) in the assembled, locked position
    density: object = None        # g/cm3 (mass from the CAD volume)
    fixed_mass: object = None     # g (bought parts, boards)
    envelope: object = None       # solid used for interference / sweeps when the shape is perforated or detailed
    profiles: list = field(default_factory=list)   # r-z Profiles of a revolved part (wall check)
    level: str = "real"           # 'real' (ready to detail), 'skeleton' (main shape right, details to add), 'envelope' (space only)
    owner: str = ""               # who builds it: 'lid' engineer, 'puck' engineer, 'skeleton' (this package), 'board' (board job STEP)
    bought: bool = False          # True for a bought part (its model lives in bought/)
    variant: str = ""             # e.g. 'seat+0.2' for the hat files (export writes one STEP per variant)
    order: int = 1                # 1 = first order; 0 = tool or test part; 2 = optional (PEEK ring, visor)
    qty: int = 1                  # how many of this record in one lid (the shape already holds all of them)
    asm_step: str = ""            # assembly step that fits it (lid 11.2 'L<n>', architecture 6.4 e.g. 'A3', 'D5')
    asm_dir: tuple = (0.0, 0.0, 0.0)   # direction it moves IN when fitted (unit vector); (0,0,0) = not swept
    asm_turn: float = 0.0         # turn (deg about z) at the end of the move in (bayonets), applied before the move out
    asm_with: str = ""            # name of the sub-assembly it moves with ('' = itself)
    notes: str = ""
    unconfirmed: list = field(default_factory=list)
    rules: dict = field(default_factory=dict)      # declared feature sizes for the process-rule check: {"wall": 1.5, "hole": 3.5, ...}
    subs: list = field(default_factory=list)       # r4 (boards): named, coloured sub-shapes, each dict(name, shape, colour, pieces=[(solid, rgba)]);
                                                   # when given, shape is their compound and the STEP / pictures show each in its own colours

    def mass(self):
        if self.fixed_mass is not None:
            return float(self.fixed_mass)
        if self.density is None or self.shape is None:
            return 0.0
        return self.shape.Volume() / 1000.0 * self.density

    def test_shape(self):
        return self.envelope if self.envelope is not None else self.shape


# ============================================================================================ 2-D profile
def _unit(v):
    L = hypot(v[0], v[1])
    return (v[0] / L, v[1] / L)


def _dist(a, b):
    return hypot(a[0] - b[0], a[1] - b[1])


def _circle_from_3(a, m, b):
    ax, ay = a
    bx, by = m
    cx, cy = b
    d = 2.0 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / d
    uy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / d
    return (ux, uy), hypot(ax - ux, ay - uy)


class Profile:
    """Closed outline of lines and three-point arcs with optional fillets at line-line corners.
    Profile().pt(r, z, f=fillet).arc(mid, end). Closes with a straight line to the first node."""

    def __init__(self, name=""):
        self.name = name
        self.nodes = []

    def pt(self, r, z, f=0.0):
        self.nodes.append(((float(r), float(z)), float(f), None))
        return self

    def arc(self, mid, end):
        self.nodes.append(((float(end[0]), float(end[1])), 0.0, ("A", (float(mid[0]), float(mid[1])))))
        return self

    def pts(self, seq):
        for p in seq:
            self.pt(*p)
        return self

    def prims(self):
        nd = self.nodes
        n = len(nd)
        ent, ext, fil, tl = [None] * n, [None] * n, [None] * n, [0.0] * n
        for i, (p, f, ex) in enumerate(nd):
            if f > 0:
                pp, pn = nd[i - 1][0], nd[(i + 1) % n][0]
                v1 = _unit((pp[0] - p[0], pp[1] - p[1]))
                v2 = _unit((pn[0] - p[0], pn[1] - p[1]))
                ang = math.acos(max(-1.0, min(1.0, v1[0] * v2[0] + v1[1] * v2[1])))
                d = f / tan(ang / 2)
                bis = _unit((v1[0] + v2[0], v1[1] + v2[1]))
                cc = (p[0] + bis[0] * f / sin(ang / 2), p[1] + bis[1] * f / sin(ang / 2))
                ent[i] = (p[0] + v1[0] * d, p[1] + v1[1] * d)
                ext[i] = (p[0] + v2[0] * d, p[1] + v2[1] * d)
                fil[i] = (cc[0] - bis[0] * f, cc[1] - bis[1] * f)
                tl[i] = d
            else:
                ent[i] = ext[i] = p
        out = []
        for i in range(n):
            j = (i + 1) % n
            a, b = ext[i], ent[j]
            ex = nd[j][2]
            if ex is not None and ex[0] == "A":
                out.append(("A", a, ex[1], b))
            else:
                L = _dist(nd[i][0], nd[j][0])
                assert tl[i] + tl[j] <= L + 1e-6, "%s: fillets do not fit on edge %s -> %s" % (self.name, nd[i][0], nd[j][0])
                if _dist(a, b) > 1e-7:
                    out.append(("L", a, b))
            if fil[j] is not None:
                out.append(("A", ent[j], fil[j], ext[j]))
        return out

    def polyline(self, step_deg=3.0):
        pts = []
        for pr in self.prims():
            if pr[0] == "L":
                pts.append(pr[1])
            else:
                a, m, b = pr[1], pr[2], pr[3]
                c, rad = _circle_from_3(a, m, b)
                a0, am, a1 = (atan2(q[1] - c[1], q[0] - c[0]) for q in (a, m, b))
                d1, d2 = (am - a0) % (2 * pi), (a1 - a0) % (2 * pi)
                sweep = d2 if d1 < d2 else d2 - 2 * pi
                k = max(2, int(abs(math.degrees(sweep)) / step_deg) + 1)
                for q in range(k):
                    t = a0 + sweep * q / k
                    pts.append((c[0] + rad * cos(t), c[1] + rad * sin(t)))
        return pts

    def wire(self, plane="RZ", offset=0.0):
        P3 = (lambda p: V(p[0], 0, p[1])) if plane == "RZ" else (lambda p: V(p[0], p[1], offset))
        edges = []
        for pr in self.prims():
            if pr[0] == "L":
                edges.append(cq.Edge.makeLine(P3(pr[1]), P3(pr[2])))
            else:
                edges.append(cq.Edge.makeThreePointArc(P3(pr[1]), P3(pr[2]), P3(pr[3])))
        return cq.Wire.assembleEdges(edges)

    def revolve(self, angle=360.0, start=0.0):
        s = cq.Solid.revolve(self.wire("RZ"), [], angle, Z0, ZAX)
        return s.rotate(Z0, ZAX, start) if start else s

    def extrude(self, z0, z1):
        return cq.Solid.extrudeLinear(self.wire("XY", z0), [], V(0, 0, z1 - z0))

    def area_centroid(self):
        p = self.polyline(0.5)
        A = cx = 0.0
        for i in range(len(p)):
            x0, y0 = p[i]
            x1, y1 = p[(i + 1) % len(p)]
            w = x0 * y1 - x1 * y0
            A += w
            cx += (x0 + x1) * w
        A *= 0.5
        return abs(A), cx / (6 * A)


def poly_profile(points, name=""):
    pr = Profile(name)
    last = None
    for p in points:
        if last is None or _dist(p, last) > 1e-4:
            pr.pt(*p)
            last = p
    if _dist(pr.nodes[0][0], pr.nodes[-1][0]) < 1e-4:
        pr.nodes.pop()
    return pr


def rect_profile(r0, r1, z0, z1, f=0.0, name=""):
    return Profile(name).pt(r0, z0, f).pt(r1, z0, f).pt(r1, z1, f).pt(r0, z1, f)


# ============================================================================================ solids
def sector(r0, r1, z0, z1, a_mid, width_deg):
    w = cq.Wire.makePolygon([V(r0, 0, z0), V(r1, 0, z0), V(r1, 0, z1), V(r0, 0, z1)], close=True)
    s = cq.Solid.revolve(w, [], width_deg, Z0, ZAX)
    return s.rotate(Z0, ZAX, a_mid - width_deg / 2.0)


def ring(r0, r1, z0, z1):
    return rect_profile(r0, r1, z0, z1).revolve()


def cylinder(r, z0, z1, x=0.0, y=0.0):
    return cq.Solid.makeCylinder(r, z1 - z0, V(x, y, z0), ZAX)


def box(x0, x1, y0, y1, z0, z1):
    return cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))


def polar_xy(r, deg):
    return r * cos(radians(deg)), r * sin(radians(deg))


def rot(shape, deg):
    return shape.rotate(Z0, ZAX, deg)


def fuse_all(base, others):
    """Fuse; if the one-shot fuse gives an invalid solid, fuse one by one (OCC is more robust that way)."""
    if not others:
        return base
    f = base.fuse(*others)
    try:
        c = f.clean()
        if c.isValid():
            return c
    except Exception:  # noqa  (clean() can fail on tangent curves)
        pass
    if f.isValid():
        return f
    acc = base
    for o in others:
        r = acc.fuse(o)
        try:
            rc = r.clean()
            acc = rc if rc.isValid() else r
        except Exception:  # noqa  (clean() can fail on tangent curves; keep the raw fuse)
            acc = r
    return acc


def cut_all(base, tools, sequential=None):
    """Cut every tool. Few tools (or tools that may overlap each other): one by one, because a compound of
    overlapping cutters can make OCC skip the cut silently. Many disjoint tools (slots, holes): one compound."""
    if not tools:
        return base
    if sequential is None:
        sequential = len(tools) <= 24
    if not sequential:
        return base.cut(compound(tools))
    acc = base
    for t in tools:
        acc = acc.cut(t)
    return acc


def compound(shapes):
    return cq.Compound.makeCompound(list(shapes))


def bb_overlap(a, b, tol=1e-6):
    return not (a.xmin > b.xmax - tol or b.xmin > a.xmax - tol or a.ymin > b.ymax - tol or b.ymin > a.ymax - tol
                or a.zmin > b.zmax - tol or b.zmin > a.zmax - tol)


def common_volume(a, b):
    if not bb_overlap(a.BoundingBox(), b.BoundingBox()):
        return 0.0
    try:
        return a.intersect(b).Volume()
    except Exception:  # noqa
        return float("nan")


def min_distance(a, b):
    from OCP.BRepExtrema import BRepExtrema_DistShapeShape
    d = BRepExtrema_DistShapeShape(a.wrapped, b.wrapped)
    d.Perform()
    return d.Value() if d.IsDone() else float("nan")


def section_rz(shape, deg=0.0, size=400.0):
    """Cut a shape with the half plane at angle deg (r >= 0): returns the faces in that plane."""
    pl = box(0, size, -0.005, 0.005, -size, size)
    return rot(shape.rotate(Z0, ZAX, -deg).intersect(pl), deg)
