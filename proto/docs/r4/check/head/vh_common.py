"""V-head independent check: shared helpers. Only reads the model (proto/cad/p1); writes only under check/head/.

vh_build.py builds the package's modules once and stores every part (and every head-board component) as BREP files in
cache/ with an index; the other scripts load from there (fast, and the same solids for every measurement).
"""
import json
import math
import os
import sys
import time

CAD = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../cad/p1"))
OUT = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(OUT, "cache")
PNG = os.path.join(OUT, "png")
sys.path.insert(0, CAD)
os.chdir(CAD)

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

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


def load(key):
    s = cq.Shape.importBrep(os.path.join(CACHE, key.replace(":", "__").replace("/", "_") + ".brep"))
    return s


def index():
    return json.load(open(os.path.join(CACHE, "index.json")))


def vol(a, b):
    try:
        c = a.intersect(b)
        return c.Volume()
    except Exception:  # noqa
        return float("nan")


def dist(a, b):
    from OCP.BRepExtrema import BRepExtrema_DistShapeShape
    d = BRepExtrema_DistShapeShape(a.wrapped, b.wrapped)
    d.Perform()
    return d.Value()


def mv(s, dz=0.0, ang=0.0, dx=0.0, dy=0.0):
    r = s.rotate(O, Z, ang) if ang else s
    return r.translate(V(dx, dy, dz)) if (dz or dx or dy) else r


def sector(r0, r1, z0, z1, a0, a1):
    """Annular sector from angle a0 to a1 (deg, ccw)."""
    w = cq.Wire.makePolygon([V(r0, 0, z0), V(r1, 0, z0), V(r1, 0, z1), V(r0, 0, z1)], close=True)
    s = cq.Solid.revolve(cq.Face.makeFromWires(w), a1 - a0, O, Z)
    return s.rotate(O, Z, a0)


def box(x0, x1, y0, y1, z0, z1):
    return cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))


def cyl(r, z0, z1, x=0.0, y=0.0):
    return cq.Solid.makeCylinder(r, z1 - z0, V(x, y, z0), Z)


def section_area(shape, z):
    """Area of the shape's cut by the plane z (mm2)."""
    sl = shape.intersect(box(-60, 60, -60, 60, z - 0.005, z + 0.005))
    return sl.Volume() / 0.01


def log(fn, *lines):
    with open(os.path.join(OUT, fn), "a") as f:
        for ln in lines:
            f.write(ln + "\n")
    for ln in lines:
        print(ln, flush=True)


# ---------------------------------------------------------------- geometry probes (OCP)
from OCP.BRepClass3d import BRepClass3d_SolidClassifier  # noqa: E402
from OCP.TopAbs import TopAbs_IN, TopAbs_REVERSED  # noqa: E402
from OCP.gp import gp_Pnt, gp_Lin, gp_Dir  # noqa: E402
from OCP.BRepMesh import BRepMesh_IncrementalMesh  # noqa: E402
from OCP.BRep import BRep_Tool  # noqa: E402
from OCP.TopLoc import TopLoc_Location  # noqa: E402
from OCP.IntCurvesFace import IntCurvesFace_ShapeIntersector  # noqa: E402
from OCP.BRepAdaptor import BRepAdaptor_Surface  # noqa: E402
from OCP.BRepLProp import BRepLProp_SLProps  # noqa: E402


def inside(shape, x, y, z):
    c = BRepClass3d_SolidClassifier(shape.wrapped, gp_Pnt(x, y, z), 1e-6)
    return c.State() == TopAbs_IN


def pol(r, a_deg, z):
    a = math.radians(a_deg)
    return r * math.cos(a), r * math.sin(a), z


def _walk(f, t0, t1, step, want):
    """First t from t0 toward t1 where f(t) is inside (want='first_in') or outside: coarse steps of 0.05, then bisection to step."""
    sgn = 1 if t1 > t0 else -1
    coarse = 0.05
    n = int(abs(t1 - t0) / coarse) + 1
    hit = lambda t: f(t) if want == "first_in" else (not f(t))  # noqa: E731
    if hit(t0):
        return t0
    prev = t0
    for i in range(1, n + 1):
        t = t0 + sgn * min(i * coarse, abs(t1 - t0))
        if hit(t):
            lo, hi = prev, t
            while abs(hi - lo) > step:
                mid = 0.5 * (lo + hi)
                if hit(mid):
                    hi = mid
                else:
                    lo = mid
            return hi
        prev = t
    return None


def radial_extent(shape, a_deg, z, r0, r1, step=0.005, want="first_in"):
    """Walk r from r0 to r1 at angle a, height z; return the first r that is inside (want='first_in') or outside."""
    return _walk(lambda r: inside(shape, *pol(r, a_deg, z)), r0, r1, step, want)


def vertical_extent(shape, r, a_deg, z0, z1, step=0.005, want="first_in"):
    return _walk(lambda z: inside(shape, *pol(r, a_deg, z)), z0, z1, step, want)


def triangles(shape, defl=0.1):
    BRepMesh_IncrementalMesh(shape.wrapped, defl, False, 0.3, True)
    out = []
    for f in shape.Faces():
        loc = TopLoc_Location()
        tri = BRep_Tool.Triangulation_s(f.wrapped, loc)
        if tri is None:
            continue
        trsf = loc.Transformation()
        rev_ = f.wrapped.Orientation() == TopAbs_REVERSED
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
            if rev_:
                n = tuple(-x for x in n)
            cen = ((p1.X() + p2.X() + p3.X()) / 3, (p1.Y() + p2.Y() + p3.Y()) / 3, (p1.Z() + p2.Z() + p3.Z()) / 3)
            out.append((cen, n, 0.5 * ln))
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


def wall_thickness(shape, defl=0.1, opp_deg=150.0):
    """From each mesh triangle go along the inward normal to the next face; keep hits whose exit normal is roughly opposite
    (a wall, not a corner). Returns [(t, centroid)]."""
    tris = triangles(shape, defl)
    X = IntCurvesFace_ShapeIntersector()
    X.Load(shape.wrapped, 1e-6)
    cos_lim = math.cos(math.radians(opp_deg))
    res = []
    for cen, n, a in tris:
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
        if ne[0] * n[0] + ne[1] * n[1] + ne[2] * n[2] <= cos_lim:
            res.append((w + 1e-4, cen))
    return res


def rza(p):
    return math.hypot(p[0], p[1]), math.degrees(math.atan2(p[1], p[0])) % 360.0, p[2]


def face_inertia(shape, plane_pt, plane_n):
    """Section of a solid by a plane: (area, centroid, matrix of inertia about the centroid) of the cut face(s)."""
    from OCP.BRepAlgoAPI import BRepAlgoAPI_Section  # noqa
    from OCP.GProp import GProp_GProps
    from OCP.BRepGProp import BRepGProp
    pl = cq.Face.makePlane(400, 400, V(*plane_pt), V(*plane_n))
    big = cq.Solid.extrudeLinear(pl, V(*plane_n) * 0.001)
    sec = shape.intersect(big)
    faces = [f for f in sec.Faces() if abs(f.normalAt().dot(V(*plane_n))) > 0.99 and f.Center().sub(V(*plane_pt)).dot(V(*plane_n)) < 0.0005]
    props = GProp_GProps()
    for f in faces:
        BRepGProp.SurfaceProperties_s(f.wrapped, props)
    c = props.CentreOfMass()
    return props.Mass(), (c.X(), c.Y(), c.Z()), props.MatrixOfInertia(), faces
