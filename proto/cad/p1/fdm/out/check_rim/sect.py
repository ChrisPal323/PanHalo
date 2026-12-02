"""P-rim check, scratch: (r, z) sections of solids by a half plane at angle a (deg), as shapely polygons. Own code, not the package's."""
import os
import sys
from math import cos, radians, sin

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
if P1 not in sys.path:
    sys.path.insert(0, P1)

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402
from shapely.geometry import Polygon  # noqa: E402
from shapely.ops import unary_union  # noqa: E402

BREP = os.path.join(P1, "fdm", "out", "brep")


def load(name):
    return cq.Shape.importBrep(os.path.join(BREP, name + ".brep"))


def half_plane(a, r0=0.0, r1=220.0, z0=-120.0, z1=60.0):
    """A planar face in the half plane at angle a (deg), r from r0 to r1, z from z0 to z1."""
    c, s = cos(radians(a)), sin(radians(a))
    pts = [V(r0 * c, r0 * s, z0), V(r1 * c, r1 * s, z0), V(r1 * c, r1 * s, z1), V(r0 * c, r0 * s, z1)]
    w = cq.Wire.makePolygon(pts + [pts[0]])
    return cq.Face.makeFromWires(w)


def section(shape, a, tol=0.004, **kw):
    """(r, z) polygon of shape cut by the half plane at angle a."""
    f = half_plane(a, **kw)
    x = shape.intersect(f)
    c, s = cos(radians(a)), sin(radians(a))
    polys = []
    for face in x.Faces():
        vs, tris = face.tessellate(tol, 0.05)
        P = [(v.x * c + v.y * s, v.z) for v in vs]
        for t in tris:
            p = Polygon([P[t[0]], P[t[1]], P[t[2]]])
            if p.area > 1e-12:
                polys.append(p.buffer(1e-6))
    return unary_union(polys).buffer(-1e-6) if polys else Polygon()
