"""Measuring helpers for the geometry audit (review/audit_geometry.py). Read-only: nothing here changes a model file.

Per solid: sliver edges and faces, knife edges (convex edges whose material wedge is sharper than a limit), sharp inside
corners, wall thickness along the inward normal (ray cast from sample points of every face) and the free gap along the
outward normal (slot, hole or space between ribs inside one part), and which faces a cutter can reach from the set-up
directions. All lengths in mm, angles in degrees.
"""
import math

import numpy as np
from OCP.BRep import BRep_Tool
from OCP.BRepAdaptor import BRepAdaptor_Curve, BRepAdaptor_Curve2d, BRepAdaptor_Surface
from OCP.BRepClass import BRepClass_FaceClassifier
from OCP.BRepGProp import BRepGProp, BRepGProp_Face
from OCP.BRepTools import BRepTools
from OCP.GCPnts import GCPnts_AbscissaPoint
from OCP.GeomAbs import GeomAbs_Cylinder, GeomAbs_Plane, GeomAbs_Line, GeomAbs_Circle
from OCP.GProp import GProp_GProps
from OCP.IntCurvesFace import IntCurvesFace_ShapeIntersector
from OCP.TopAbs import TopAbs_EDGE, TopAbs_FACE, TopAbs_IN, TopAbs_ON, TopAbs_REVERSED
from OCP.TopExp import TopExp, TopExp_Explorer
from OCP.TopTools import TopTools_IndexedDataMapOfShapeListOfShape
from OCP.TopoDS import TopoDS
from OCP.gp import gp_Dir, gp_Lin, gp_Pnt, gp_Pnt2d, gp_Vec

SURF = {0: "plane", 1: "cylinder", 2: "cone", 3: "sphere", 4: "torus", 5: "bezier", 6: "bspline", 7: "revolution",
        8: "extrusion", 9: "offset", 10: "other"}


def faces_of(shape):
    out = []
    ex = TopExp_Explorer(shape.wrapped, TopAbs_FACE)
    while ex.More():
        out.append(TopoDS.Face_s(ex.Current()))
        ex.Next()
    return out


def face_area(f):
    g = GProp_GProps()
    BRepGProp.SurfaceProperties_s(f, g)
    return g.Mass()


def face_perimeter(f):
    L = 0.0
    ex = TopExp_Explorer(f, TopAbs_EDGE)
    while ex.More():
        e = TopoDS.Edge_s(ex.Current())
        if not BRep_Tool.Degenerated_s(e):
            L += edge_length(e)
        ex.Next()
    return L


def edge_length(e):
    try:
        return GCPnts_AbscissaPoint.Length_s(BRepAdaptor_Curve(e))
    except Exception:  # noqa
        return float("nan")


def surf_type(f):
    return SURF.get(int(BRepAdaptor_Surface(f).GetType()), "other")


def face_samples(f, n=5, margin=0.08):
    """UV grid points inside the face (classified), with the outward normal. Returns list of (P, N, (u, v))."""
    u0, u1, v0, v1 = BRepTools.UVBounds_s(f)
    bg = BRepGProp_Face(f)
    out = []
    for i in range(n):
        for j in range(n):
            u = u0 + (u1 - u0) * (margin + (1 - 2 * margin) * (i + 0.5) / n)
            v = v0 + (v1 - v0) * (margin + (1 - 2 * margin) * (j + 0.5) / n)
            c = BRepClass_FaceClassifier(f, gp_Pnt2d(u, v), 1e-7)
            if c.State() != TopAbs_IN:
                continue
            P, N = gp_Pnt(), gp_Vec()
            bg.Normal(u, v, P, N)
            if N.Magnitude() < 1e-12:
                continue
            N.Normalize()
            out.append((np.array([P.X(), P.Y(), P.Z()]), np.array([N.X(), N.Y(), N.Z()]), (u, v)))
    return out


class Rays:
    def __init__(self, shape, tol=1e-6):
        self.I = IntCurvesFace_ShapeIntersector()
        self.I.Load(shape.wrapped, tol)

    def hits(self, P, D, tmax=1e4, tmin=2e-3):
        self.I.Perform(gp_Lin(gp_Pnt(*P), gp_Dir(*D)), tmin, tmax)
        if not self.I.IsDone():
            return []
        return sorted(self.I.WParameter(i + 1) for i in range(self.I.NbPnt()))

    def first(self, P, D, tmax=1e4, tmin=2e-3):
        h = self.hits(P, D, tmax, tmin)
        return h[0] if h else None


def edge_face_map(shape):
    m = TopTools_IndexedDataMapOfShapeListOfShape()
    TopExp.MapShapesAndAncestors_s(shape.wrapped, TopAbs_EDGE, TopAbs_FACE, m)
    return m


def _into_face(e, f, t):
    """uv of the edge point at parameter t on face f, a uv a little inside f, the 3-D point there."""
    try:
        c2 = BRepAdaptor_Curve2d(e, f)
    except Exception:  # noqa
        return None
    p2 = c2.Value(t)
    d2 = c2.DN(t, 1)
    L = math.hypot(d2.X(), d2.Y())
    if L < 1e-14:
        return None
    nx, ny = -d2.Y() / L, d2.X() / L
    u0, u1, v0, v1 = BRepTools.UVBounds_s(f)
    span = max(u1 - u0, v1 - v0, 1e-9)
    S = BRepAdaptor_Surface(f)
    for eps in (1e-4 * span, 1e-3 * span, 1e-2 * span):
        for s in (1, -1):
            q = gp_Pnt2d(p2.X() + s * eps * nx, p2.Y() + s * eps * ny)
            if BRepClass_FaceClassifier(f, q, 1e-9).State() == TopAbs_IN:
                Q = S.Value(q.X(), q.Y())
                return (p2.X(), p2.Y()), np.array([Q.X(), Q.Y(), Q.Z()])
    return None


def edge_dihedral(e, f1, f2):
    """Material angle at the edge midpoint between faces f1 and f2 (deg): 90 a cube edge, 270 an inside corner,
    180 tangent. Returns (angle, P, T) or None."""
    C = BRepAdaptor_Curve(e)
    t = 0.5 * (C.FirstParameter() + C.LastParameter())
    P = C.Value(t)
    Pn = np.array([P.X(), P.Y(), P.Z()])
    dT = C.DN(t, 1)
    T = np.array([dT.X(), dT.Y(), dT.Z()])
    if np.linalg.norm(T) < 1e-12:
        return None
    T /= np.linalg.norm(T)
    r1, r2 = _into_face(e, f1, t), _into_face(e, f2, t)
    if r1 is None or r2 is None:
        return None
    N = []
    tv = []
    for f, (uv, Q) in ((f1, r1), (f2, r2)):
        Pp, Nv = gp_Pnt(), gp_Vec()
        BRepGProp_Face(f).Normal(uv[0], uv[1], Pp, Nv)
        if Nv.Magnitude() < 1e-12:
            return None
        n = np.array([Nv.X(), Nv.Y(), Nv.Z()])
        N.append(n / np.linalg.norm(n))
        d = Q - Pn
        d -= T * (d @ T)
        if np.linalg.norm(d) < 1e-14:
            return None
        tv.append(d / np.linalg.norm(d))
    ang = math.degrees(math.acos(max(-1.0, min(1.0, float(tv[0] @ tv[1])))))
    convex = float(tv[1] @ N[0]) < 0.0
    return (ang if convex else 360.0 - ang), Pn, T


def edges_with_faces(shape):
    m = edge_face_map(shape)
    out = []
    for i in range(1, m.Extent() + 1):
        e = TopoDS.Edge_s(m.FindKey(i))
        if BRep_Tool.Degenerated_s(e):
            continue
        fl = m.FindFromIndex(i)
        fs = []
        it = fl.cbegin() if hasattr(fl, "cbegin") else None
        for f in fl:
            fs.append(TopoDS.Face_s(f))
        # unique faces (a seam edge has the same face twice)
        uniq = []
        for f in fs:
            if not any(f.IsSame(g) for g in uniq):
                uniq.append(f)
        out.append((e, uniq, fs))
    return out


def line_or_circle(e):
    t = int(BRepAdaptor_Curve(e).GetType())
    return {0: "line", 1: "circle"}.get(t, "curve")


def analyse_solid(shape, n=5, gap_max=20.0, knife_deg=30.0, sliver=0.05, rays=True):
    """Everything the audit measures inside one part. Returns a dict of lists (location, value)."""
    R = dict(small_edges=[], sliver_faces=[], knife=[], inside_sharp=[], walls=[], gaps=[], nfaces=0, nedges=0)
    F = faces_of(shape)
    R["nfaces"] = len(F)
    for k, f in enumerate(F):
        A = face_area(f)
        L = face_perimeter(f)
        w = 2 * A / L if L > 0 else 0.0
        if A < sliver * sliver or w < sliver:
            g = GProp_GProps()
            BRepGProp.SurfaceProperties_s(f, g)
            c = g.CentreOfMass()
            R["sliver_faces"].append(dict(face=k, area=A, width=w, type=surf_type(f), at=(c.X(), c.Y(), c.Z())))
    E = edges_with_faces(shape)
    R["nedges"] = len(E)
    for e, uf, fs in E:
        L = edge_length(e)
        C = BRepAdaptor_Curve(e)
        pm = C.Value(0.5 * (C.FirstParameter() + C.LastParameter()))
        at = (pm.X(), pm.Y(), pm.Z())
        if L < sliver:
            R["small_edges"].append(dict(length=L, at=at))
        if len(uf) != 2:
            continue
        try:
            d = edge_dihedral(e, uf[0], uf[1])
        except Exception:  # noqa
            d = None
        if d is None:
            continue
        ang, P, T = d
        if ang < knife_deg and L > sliver:
            R["knife"].append(dict(angle=ang, length=L, at=at, kind=line_or_circle(e), tz=float(abs(T[2]))))
        if ang > 190.0:
            R["inside_sharp"].append(dict(angle=ang, length=L, at=at, kind=line_or_circle(e), tz=float(abs(T[2])),
                                          faces=(surf_type(uf[0]), surf_type(uf[1]))))
    if rays:
        ray = Rays(shape)
        bgs = {}
        for k, f in enumerate(F):
            for P, N, uv in face_samples(f, n):
                ray.I.Perform(gp_Lin(gp_Pnt(*P), gp_Dir(*(-N))), 2e-3, 1e4)
                best = None
                if ray.I.IsDone():
                    for i in range(1, ray.I.NbPnt() + 1):
                        t = ray.I.WParameter(i)
                        if best is None or t < best[0]:
                            best = (t, i)
                if best is not None:
                    t, i = best
                    hf = ray.I.Face(i)
                    Pp, Nv = gp_Pnt(), gp_Vec()
                    BRepGProp_Face(hf).Normal(ray.I.UParameter(i), ray.I.VParameter(i), Pp, Nv)
                    dot = float(np.dot(N, [Nv.X(), Nv.Y(), Nv.Z()]) / max(Nv.Magnitude(), 1e-12))
                    R["walls"].append(dict(face=k, t=t, at=tuple(P), n=tuple(N), opp=dot, type=surf_type(f)))
                g = ray.first(P, N, gap_max)
                if g is not None:
                    R["gaps"].append(dict(face=k, g=g, at=tuple(P), n=tuple(N), type=surf_type(f)))
    return R


def holes(shape, rmax=8.0):
    """Concave cylindrical faces (holes, slot ends, bores) of radius <= rmax, grouped by axis and radius.
    Each: axis point, direction, radius, axial range, angular span (deg, summed over the faces of the group)."""
    from OCP.BRepAdaptor import BRepAdaptor_Surface as BAS
    groups = []
    for f in faces_of(shape):
        S = BAS(f)
        if S.GetType() != GeomAbs_Cylinder:
            continue
        cyl = S.Cylinder()
        r = cyl.Radius()
        if r > rmax:
            continue
        ax = cyl.Axis()
        O = np.array([ax.Location().X(), ax.Location().Y(), ax.Location().Z()])
        D = np.array([ax.Direction().X(), ax.Direction().Y(), ax.Direction().Z()])
        u0, u1, v0, v1 = BRepTools.UVBounds_s(f)
        sm = face_samples(f, 3, 0.2)
        if not sm:
            continue
        P, N, _ = sm[0]
        radial = (P - O) - D * ((P - O) @ D)
        if radial @ N >= 0:          # convex (a pin or boss), not a hole
            continue
        span = math.degrees(u1 - u0)
        # axial range from the face's vertices
        vs = []
        ex = TopExp_Explorer(f, TopAbs_EDGE)
        from OCP.BRepGProp import BRepGProp as _B
        g = GProp_GProps()
        BRepGProp.LinearProperties_s(f, g)
        tvals = []
        from OCP.BRepBndLib import BRepBndLib
        from OCP.Bnd import Bnd_Box
        for (uu, vv) in ((u0, v0), (u0, v1), (u1, v0), (u1, v1)):
            p = S.Value(uu, vv)
            tvals.append((np.array([p.X(), p.Y(), p.Z()]) - O) @ D)
        t0, t1 = min(tvals), max(tvals)
        c = O + D * 0.5 * (t0 + t1)
        hit = None
        for g_ in groups:
            if abs(g_["r"] - r) < 1e-4 and abs(abs(g_["d"] @ D) - 1) < 1e-6:
                w = (c - g_["o"]) - g_["d"] * ((c - g_["o"]) @ g_["d"])
                if np.linalg.norm(w) < 1e-3:
                    hit = g_
                    break
        if hit is None:
            groups.append(dict(o=O, d=D, r=r, t=[t0, t1], span=span, n=1))
        else:
            tt = [((O + D * t) - hit["o"]) @ hit["d"] for t in (t0, t1)]
            hit["t"] = [min(hit["t"][0], *tt), max(hit["t"][1], *tt)]
            hit["span"] += span
            hit["n"] += 1
    out = []
    for g_ in groups:
        o, d = g_["o"], g_["d"]
        c = o + d * 0.5 * (g_["t"][0] + g_["t"][1])
        out.append(dict(centre=tuple(float(x) for x in c), dir=tuple(float(x) for x in d), r=g_["r"], length=g_["t"][1] - g_["t"][0],
                        t=g_["t"], o=tuple(float(x) for x in o), span=g_["span"], faces=g_["n"]))
    return out


def section_png(items, deg, window, path, title, size=(7, 5)):
    """Section of each (shape, rgba, label) by the half plane at angle deg (r >= 0), drawn in the r-z plane inside
    window (r0, r1, z0, z1). Faces are filled; mm grid."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon
    import cadquery as cq
    from cadquery import Vector as V
    r0, r1, z0, z1 = window
    fig, ax = plt.subplots(figsize=size, dpi=120)
    for shape, rgba, label in items:
        s = shape.rotate(V(0, 0, 0), V(0, 0, 1), -deg)
        pl = cq.Face.makePlane(4 * max(abs(r0), abs(r1)) + 10, 4 * (z1 - z0) + 10, V(0.5 * (r0 + r1), 0, 0.5 * (z0 + z1)), V(0, 1, 0))
        try:
            sec = s.intersect(cq.Solid.makeBox(r1 - r0 + 2, 0.002, z1 - z0 + 2, V(r0 - 1, -0.001, z0 - 1)))
        except Exception:  # noqa
            continue
        first = True
        for f in sec.Faces():
            n = f.normalAt(f.Center())
            if abs(n.y) < 0.99:
                continue
            vs, ts = f.tessellate(0.005, 0.1)
            for t in ts:
                pts = [(vs[i].x, vs[i].z) for i in t]
                ax.add_patch(Polygon(pts, closed=True, facecolor=rgba, edgecolor=rgba, lw=0.2, label=label if first else None))
                first = False
    ax.set_xlim(r0, r1)
    ax.set_ylim(z0, z1)
    ax.set_aspect("equal")
    ax.grid(True, lw=0.3)
    ax.set_xlabel("r (mm) at %.1f deg" % deg)
    ax.set_ylabel("z (mm)")
    ax.set_title(title, fontsize=8)
    h, l = ax.get_legend_handles_labels()
    if h:
        ax.legend(fontsize=6, loc="best")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)
    return path
