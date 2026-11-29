"""PanHalo P1 - lower lid: small geometry helpers shared by the lid_*.py modules (owner: lid engineer).

arc_slot      the volume a vertical cutter of radius half_w sweeps when its axis runs along a circle about the lid's axis:
              a slot bent round the axis with full-round ends. Used for every feature whose corners are a cutter's own
              radius (rim pockets, the nut's L-slots cut with the keyseat cutter, the entry legs).
stroke        the volume an engraving cutter sweeps along a polyline or an arc: single-line letters and marks.
All angles in degrees about z, counter-clockwise from +x seen from above.
"""
import os
import sys
from math import cos, radians, sin

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402


def _pxy(r, a):
    return r * cos(radians(a)), r * sin(radians(a))


def arc_slot_wire(r_mid, half_w, a0, a1, grow=0.0):
    """Outline (a closed wire in the XY plane) of a slot of half width half_w along the circle r_mid from a0 to a1 (the centres of
    its round ends). grow > 0 offsets the whole outline outward."""
    assert a1 > a0
    ro, ri, re = r_mid + half_w + grow, r_mid - half_w - grow, half_w + grow
    am = 0.5 * (a0 + a1)
    t0 = (-sin(radians(a0)), cos(radians(a0)))
    t1 = (-sin(radians(a1)), cos(radians(a1)))
    c0, c1 = _pxy(r_mid, a0), _pxy(r_mid, a1)
    w = (cq.Workplane("XY").moveTo(*_pxy(ro, a0)).threePointArc(_pxy(ro, am), _pxy(ro, a1))
         .threePointArc((c1[0] + re * t1[0], c1[1] + re * t1[1]), _pxy(ri, a1))
         .threePointArc(_pxy(ri, am), _pxy(ri, a0))
         .threePointArc((c0[0] - re * t0[0], c0[1] - re * t0[1]), _pxy(ro, a0)).close())
    return w


def arc_slot(r_mid, half_w, a0, a1, z0, z1, grow=0.0):
    """Solid of the slot from z0 to z1. With a1 == a0 it is a plain cylinder (one plunge of the cutter)."""
    if abs(a1 - a0) < 1e-9:
        x, y = _pxy(r_mid, a0)
        return cq.Solid.makeCylinder(half_w + grow, z1 - z0, V(x, y, z0), V(0, 0, 1))
    return arc_slot_wire(r_mid, half_w, a0, a1, grow).extrude(z1 - z0).val().translate(V(0, 0, z0))


def stroke(points, width, z0, z1, closed=False, filled=False):
    """Volume swept by a vertical cutter of diameter width along the polyline points [(x, y), ...]: one clean outline (2D offset
    with round ends and round joints), extruded. closed: the path returns to its start (a ring-shaped groove);
    filled: the path is a closed outline and the cutter clears its inside too (a pocket whose corners are the cutter's radius)."""
    if len(points) == 2 and not (closed or filled):       # a straight stroke: the 2D offset needs a wire that spans a plane
        (x0, y0), (x1, y1) = points
        dx, dy = x1 - x0, y1 - y0
        ln = (dx * dx + dy * dy) ** 0.5
        ux, uy = dx / ln, dy / ln
        r = width / 2.0
        nx, ny = -uy * r, ux * r
        wp = (cq.Workplane("XY").moveTo(x0 + nx, y0 + ny).lineTo(x1 + nx, y1 + ny).threePointArc((x1 + ux * r, y1 + uy * r), (x1 - nx, y1 - ny))
              .lineTo(x0 - nx, y0 - ny).threePointArc((x0 - ux * r, y0 - uy * r), (x0 + nx, y0 + ny)).close())
        return wp.extrude(z1 - z0).val().translate(V(0, 0, z0))
    w = cq.Wire.makePolygon([V(p[0], p[1], 0.0) for p in points], close=closed or filled)
    outer = w.offset2D(width / 2.0, "arc")[0]
    if closed and not filled:
        face = cq.Face.makeFromWires(outer, [w.offset2D(-width / 2.0, "arc")[0]])
    else:
        face = cq.Face.makeFromWires(outer)
    return cq.Solid.extrudeLinear(face, V(0, 0, z1 - z0)).translate(V(0, 0, z0))


def tab_solid(r_wall, r_tip, half_w, R, z0, z1, overlap=0.35):
    """A radial tab (ear, key, stop) standing on a cylindrical wall of radius r_wall, pointing along +x to r_tip, 2 * half_w wide,
    from z0 to z1, with the radius R a cutter leaves where each flank meets the wall (plan view). r_tip > r_wall: the tab stands
    on the outside of the wall; r_tip < r_wall: on the inside of a bore. The outline runs `overlap` into the wall for the fuse."""
    from math import atan2, sqrt
    outside = r_tip > r_wall
    rc = r_wall + R if outside else r_wall - R              # the corner radius' centre circle
    cy = half_w + R
    cx = sqrt(rc * rc - cy * cy)
    t1 = (cx, half_w)                                      # tangent point on the flank
    k = r_wall / rc
    t2 = (cx * k, cy * k)                                  # tangent point on the wall
    f1 = atan2(t1[1] - cy, t1[0] - cx)
    f2 = atan2(t2[1] - cy, t2[0] - cx)
    if f2 - f1 > 3.141592653589793:
        f2 -= 2 * 3.141592653589793
    if f1 - f2 > 3.141592653589793:
        f2 += 2 * 3.141592653589793
    fm = 0.5 * (f1 + f2)
    mid = (cx + R * cos(fm), cy + R * sin(fm))
    a2 = atan2(t2[1], t2[0])
    ro = (r_wall - overlap) if outside else (r_wall + overlap)
    q = (ro * cos(a2), ro * sin(a2))                       # a point inside the wall beside t2
    w = (cq.Workplane("XY").moveTo(r_tip, -half_w).lineTo(r_tip, half_w).lineTo(*t1).threePointArc(mid, t2).lineTo(*q)
         .lineTo(q[0], -q[1]).lineTo(t2[0], -t2[1]).threePointArc((mid[0], -mid[1]), (t1[0], -t1[1])).close())
    return w.extrude(z1 - z0).val().translate(V(0, 0, z0))
