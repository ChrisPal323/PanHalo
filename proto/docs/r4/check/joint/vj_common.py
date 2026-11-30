"""V-joint independent check: shared helpers (build with retries, ray casting, wall thickness, slices).

Only reads the model (proto/cad/p1); writes nothing there.
"""
import math
import os
import sys
import time

CAD = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../cad/p1"))
OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CAD)
os.chdir(CAD)

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402
from OCP.BRepMesh import BRepMesh_IncrementalMesh  # noqa: E402
from OCP.BRep import BRep_Tool  # noqa: E402
from OCP.TopLoc import TopLoc_Location  # noqa: E402
from OCP.TopAbs import TopAbs_REVERSED, TopAbs_IN, TopAbs_ON  # noqa: E402
from OCP.IntCurvesFace import IntCurvesFace_ShapeIntersector  # noqa: E402
from OCP.gp import gp_Lin, gp_Pnt, gp_Dir  # noqa: E402
from OCP.BRepAdaptor import BRepAdaptor_Surface  # noqa: E402
from OCP.BRepLProp import BRepLProp_SLProps  # noqa: E402

O, Z = V(0, 0, 0), V(0, 0, 1)


def build_retry(mods, tries=5):
    from review.r4_tools import build
    last = None
    for i in range(tries):
        try:
            return build(mods)
        except Exception as e:  # noqa  (a neighbour mid-edit: wait and retry)
            last = e
            print("build failed (%s), retry %d in 60 s" % (str(e)[:200], i + 1), flush=True)
            time.sleep(60)
    raise last


def triangles(shape, defl=0.15):
    """(centroid, outward unit normal, area) of every mesh triangle of the shape's faces."""
    BRepMesh_IncrementalMesh(shape.wrapped, defl, False, 0.3, True)
    out = []
    for f in shape.Faces():
        loc = TopLoc_Location()
        tri = BRep_Tool.Triangulation_s(f.wrapped, loc)
        if tri is None:
            continue
        trsf = loc.Transformation()
        rev = f.wrapped.Orientation() == TopAbs_REVERSED
        nodes = [tri.Node(i).Transformed(trsf) for i in range(1, tri.NbNodes() + 1)]
        for i in range(1, tri.NbTriangles() + 1):
            a, b, c = tri.Triangle(i).Get()
            p1, p2, p3 = nodes[a - 1], nodes[b - 1], nodes[c - 1]
            u = (p2.X() - p1.X(), p2.Y() - p1.Y(), p2.Z() - p1.Z())
            v = (p3.X() - p1.X(), p3.Y() - p1.Y(), p3.Z() - p1.Z())
            n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
            ln = math.sqrt(n[0] ** 2 + n[1] ** 2 + n[2] ** 2)
            if ln < 1e-12:
                continue
            n = tuple(x / ln for x in n)
            if rev:
                n = tuple(-x for x in n)
            cen = ((p1.X() + p2.X() + p3.X()) / 3, (p1.Y() + p2.Y() + p3.Y()) / 3, (p1.Z() + p2.Z() + p3.Z()) / 3)
            out.append((cen, n, 0.5 * ln, f))
    return out


def face_normal(face, u, v):
    s = BRepAdaptor_Surface(face, True)
    pr = BRepLProp_SLProps(s, u, v, 1, 1e-6)
    if not pr.IsNormalDefined():
        return None
    n = pr.Normal()
    n = (n.X(), n.Y(), n.Z())
    if face.Orientation() == TopAbs_REVERSED:
        n = tuple(-x for x in n)
    return n


def wall_thickness(shape, defl=0.15, max_tri=None, opp_deg=150.0):
    """Ray method: from each triangle centroid go along the inward normal to the next face; keep hits whose exit normal is
    within (180 - opp_deg) deg of the opposite direction (walls, not corners). Returns list of (t, centroid)."""
    tris = triangles(shape, defl)
    if max_tri and len(tris) > max_tri:
        step = len(tris) / float(max_tri)
        tris = [tris[int(i * step)] for i in range(max_tri)]
    X = IntCurvesFace_ShapeIntersector()
    X.Load(shape.wrapped, 1e-6)
    cos_lim = math.cos(math.radians(opp_deg))
    res = []
    for cen, n, a, f in tris:
        p = gp_Pnt(cen[0] - n[0] * 1e-4, cen[1] - n[1] * 1e-4, cen[2] - n[2] * 1e-4)
        X.Perform(gp_Lin(p, gp_Dir(-n[0], -n[1], -n[2])), 1e-4, 1e3)
        if not X.IsDone() or X.NbPnt() == 0:
            continue
        best = None
        for i in range(1, X.NbPnt() + 1):
            w = X.WParameter(i)
            if w > 2e-3 and (best is None or w < best[0]):
                best = (w, i)
        if best is None:
            continue
        w, i = best
        ne = face_normal(X.Face(i), X.UParameter(i), X.VParameter(i))
        if ne is None:
            continue
        dot = ne[0] * n[0] + ne[1] * n[1] + ne[2] * n[2]
        if dot <= cos_lim:            # exit normal roughly opposite: a wall
            res.append((w + 1e-4, cen))
    return res


def rz(p):
    return math.hypot(p[0], p[1]), math.degrees(math.atan2(p[1], p[0])) % 360.0, p[2]


def slice_area(shape, r0, r1, z0, z1):
    """Volume of the shape inside the ring r0..r1, z0..z1 (for areas: divide by the thin dimension)."""
    from lib import ring
    x = shape.intersect(ring(r0, r1, z0, z1))
    return sum(s.Volume() for s in x.Solids())
