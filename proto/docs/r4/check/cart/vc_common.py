"""V-cart independent check: shared helpers (build with retries, cap-frame placement, ray-cast wall thickness, planar
section properties, thin-shell flow areas). Only reads the model in proto/cad/p1; writes nothing there.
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
from OCP.TopAbs import TopAbs_REVERSED  # noqa: E402
from OCP.IntCurvesFace import IntCurvesFace_ShapeIntersector  # noqa: E402
from OCP.gp import gp_Lin, gp_Pnt, gp_Dir  # noqa: E402
from OCP.BRepAdaptor import BRepAdaptor_Surface  # noqa: E402
from OCP.BRepLProp import BRepLProp_SLProps  # noqa: E402
from OCP.GProp import GProp_GProps  # noqa: E402
from OCP.BRepGProp import BRepGProp  # noqa: E402

MODS = ["lid_glass", "lid_hub_nut", "lid_cartridge", "lid_basket", "lid_tools"]


def build_retry(mods=MODS, tries=5):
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


def rot(s, a):
    return s.rotate(V(0, 0, 0), V(0, 0, 1), a)


def ring(r0, r1, z0, z1):
    o = cq.Solid.makeCylinder(r1, z1 - z0, V(0, 0, z0))
    if r0 <= 0:
        return o
    return o.cut(cq.Solid.makeCylinder(r0, z1 - z0, V(0, 0, z0)))


def box(x0, x1, y0, y1, z0, z1):
    return cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))


def vol(a, b):
    try:
        x = a.intersect(b)
        return sum(s.Volume() for s in x.Solids()) if x.Solids() else 0.0
    except Exception:  # noqa
        return float("nan")


def triangles(shape, defl=0.08):
    """(centroid, outward unit normal) of every mesh triangle of the shape's faces."""
    BRepMesh_IncrementalMesh(shape.wrapped, defl, False, 0.2, True)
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
            out.append((cen, n))
    return out


def _normal(face, u, v):
    s = BRepAdaptor_Surface(face, True)
    pr = BRepLProp_SLProps(s, u, v, 1, 1e-6)
    if not pr.IsNormalDefined():
        return None
    n = pr.Normal()
    n = (n.X(), n.Y(), n.Z())
    if face.Orientation() == TopAbs_REVERSED:
        n = tuple(-x for x in n)
    return n


def wall_thickness(shape, defl=0.08, opp_deg=145.0):
    """Ray method: from each mesh triangle's centroid along the inward normal to the next face of the part; a hit counts as a
    wall only if the exit face's normal is roughly opposite (within 180 - opp_deg deg), so corners and edge breaks are not
    counted as thin walls. Returns [(t, (x, y, z))]."""
    X = IntCurvesFace_ShapeIntersector()
    X.Load(shape.wrapped, 1e-6)
    cl = math.cos(math.radians(opp_deg))
    res = []
    for cen, n in triangles(shape, defl):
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
        ne = _normal(X.Face(i), X.UParameter(i), X.VParameter(i))
        if ne is None:
            continue
        if ne[0] * n[0] + ne[1] * n[1] + ne[2] * n[2] <= cl:
            res.append((w + 1e-4, cen))
    return res


def rza(p):
    """(r, angle deg, z) of a point."""
    return math.hypot(p[0], p[1]), math.degrees(math.atan2(p[1], p[0])) % 360.0, p[2]


def plane_section(solid, x):
    """Section of a solid by the plane x = const (normal +x): faces, area, centroid (y, z), Iyy about the horizontal
    centroidal axis (bending by a load along z), Izz about the vertical axis, extreme fibres."""
    pl = cq.Face.makePlane(400, 400, V(x, 0, 0), V(1, 0, 0))
    sec = solid.intersect(pl)
    faces = sec.Faces()
    if not faces:
        return None
    gp = GProp_GProps()
    for f in faces:
        g = GProp_GProps()
        BRepGProp.SurfaceProperties_s(f.wrapped, g)
        gp.Add(g)
    A = gp.Mass()
    c = gp.CentreOfMass()
    M = gp.MatrixOfInertia()        # about the centroid: I_yy-axis etc. in global axes
    # inertia about the axis through the centroid parallel to global y (bending in z): integral of (z - zc)^2 dA = M(2,2) in the
    # plane x = const: M(2,2) = int (x^2 + z^2) = int (z - zc)^2 since x - xc = 0
    Iy = M.Value(2, 2)
    Iz = M.Value(3, 3)
    bb = sec.BoundingBox()
    return dict(A=A, yc=c.Y(), zc=c.Z(), Iy=Iy, Iz=Iz, zmin=bb.zmin, zmax=bb.zmax, ymin=bb.ymin, ymax=bb.ymax, n=len(faces))


def shell_free_area(obstacles, r, z0, z1, dr=0.05):
    """Free area (cm2) of the cylinder surface at radius r between z0 and z1, net of the obstacles' solids (thin shell method)."""
    sh = ring(r - dr / 2, r + dr / 2, z0, z1)
    gross = sh.Volume()
    occ = 0.0
    for o in obstacles:
        occ += vol(sh, o)
    return (gross - occ) / dr / 100.0, gross / dr / 100.0


def disc_free_area(obstacles, r, z, dz=0.05):
    """Free area (cm2) of the disc r < r at height z, net of the obstacles (thin slab)."""
    sl = cq.Solid.makeCylinder(r, dz, V(0, 0, z - dz / 2))
    gross = sl.Volume()
    occ = sum(vol(sl, o) for o in obstacles)
    return (gross - occ) / dz / 100.0, gross / dz / 100.0


def log(f, *a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    f.write(s + "\n")
    f.flush()
