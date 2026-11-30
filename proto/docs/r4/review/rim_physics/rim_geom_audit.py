"""Independent geometry audit of the r4 rim definition (proto/docs/r4/R4_rim.md), lens: strength, physics, tolerances.

Builds the r4 seat ring and top ring a SECOND way (not with the definition's script): plain annular sectors plus round
ends for pockets and bays, plain cones and cylinders for the countersinks, bosses and blind holes. The r3 section profiles
are taken from proto/cad/p1/lid_rim.py (imported, not changed). A mock of r3 is built the same way, so that r4 - r3 is
compared like for like, and the mock r3 is compared with the real r3 parts to show the method's own error.

Measures: sections r3 vs r4 at three angles outside the channel (what holds the glass, tube and pan range), boss gaps,
the closing turn to the stop web, metal round the countersink, section second moments taken from the real cut faces,
masses. Writes rim_geom_audit.json beside this file.

    cd proto/docs/r4/review/rim_physics && python3 rim_geom_audit.py        (about 1 to 2 minutes)
"""
import json
import os
import sys
from math import cos, degrees, pi, radians, sin, tan

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", "cad", "p1"))
sys.path.insert(0, P1)

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402
from OCP.BRepGProp import BRepGProp  # noqa: E402
from OCP.GProp import GProp_GProps  # noqa: E402

import lid_rim  # noqa: E402
from params import P  # noqa: E402

# ---------------------------------------------------------------- values from R4_rim.md (sections 2, 3, 8.2), read by hand
RS = 148.15                      # screw / boss circle
R_IN, R_OUT_CH = 145.5, 150.8    # channel faces (gland wall outside, outer wall inside)
RE = 2.65                        # round ends of pockets and bays
PAD_H = 1.25
BAY_LEN = 4.0                    # pad to 4.0 past the axis, i.e. pocket end centre at 4.0 + 2.65
STOP = 2.5
BOSS_D, BOSS_L, BOSS_CH = 4.8, 7.0, 0.3
TAP_D, TAP_DEPTH = 2.5, 7.3
CSK_D, HOLE_D = 6.8, 3.4

Z_WB, Z_WT, Z_ROOF = -71.0, -69.8, -61.32
Z_TOP = Z_ROOF + 2.0
Z_PAD = Z_WT + PAD_H
Z_BOSS = Z_ROOF - BOSS_L
ANG = [15.0 + 30.0 * k for k in range(12)]
out = {}


def say(k, v, note=""):
    out[k] = v
    print("  %-70s %s %s" % (k, ("%.4f" % v) if isinstance(v, float) else v, note))


def sector(r0, r1, a0, a1, z0, z1):
    """Annular sector r0..r1, angles a0..a1 (deg, ccw), z0..z1."""
    w = cq.Workplane("XZ").moveTo(r0, z0).lineTo(r1, z0).lineTo(r1, z1).lineTo(r0, z1).close()
    s = w.revolve(a1 - a0, (0, 0, 0), (0, 1, 0)).val()          # XZ plane: revolving about the Y axis of the workplane = global Z
    return s.rotate(V(0, 0, 0), V(0, 0, 1), a0)


def cyl(r, x, y, z0, z1):
    return cq.Solid.makeCylinder(r, z1 - z0, V(x, y, z0), V(0, 0, 1))


def pxy(r, a):
    return r * cos(radians(a)), r * sin(radians(a))


def slot(a0, a1, z0, z1):
    """Channel slot: sector between the two channel faces from end centre a0 to end centre a1, round ends R2.65."""
    s = sector(R_IN, R_OUT_CH, a0, a1, z0, z1)
    for a in (a0, a1):
        s = s.fuse(cyl(RE, *pxy(RS, a), z0, z1))
    return s


def seat_ring(kind):
    body = lid_rim.seat_ring_profile().revolve()
    tools = []
    if kind == "r3":
        da = degrees(__import__("math").asin((6.5 / 2 + RE) / RS))
        for a in ANG:
            tools.append(slot(a + da, a + 30.0 - da, Z_WT, Z_ROOF + 1.0))
    else:
        d0 = degrees((BAY_LEN + RE) / RS)          # arc length, as the definition
        d1 = degrees((2 * RE + STOP) / RS)
        for a in ANG:
            tools.append(slot(a + d0, a + 30.0 - d1, Z_WT, Z_ROOF + 1.0))        # pocket
            tools.append(slot(a, a + d0, Z_PAD, Z_ROOF + 1.0))                   # bay over the pad
    for t in tools:
        body = body.cut(t)
    if kind == "r3":
        for a in ANG:
            body = body.cut(cyl(1.25, *pxy(148.0, a), Z_WB - 0.5, Z_ROOF + 0.5))  # r3 tapped hole at tap drill
    else:
        for a in ANG:
            x, y = pxy(RS, a)
            cone = cq.Solid.makeCone(CSK_D / 2, HOLE_D / 2, (CSK_D - HOLE_D) / 2, V(x, y, Z_WB), V(0, 0, 1))
            body = body.cut(cone.fuse(cyl(CSK_D / 2, x, y, Z_WB - 1.0, Z_WB)).fuse(cyl(HOLE_D / 2, x, y, Z_WB - 0.5, Z_PAD + 0.5)))
    for k in range(12):
        body = body.cut(lid_rim.vent_tool(k))
    return body.clean()


def top_ring(kind):
    body = lid_rim.top_ring_profile().revolve()
    if kind == "r3":
        for a in ANG:
            x, y = pxy(148.0, a)
            h = (6.5 - 3.4) / 2
            cut = cq.Solid.makeCone(6.5 / 2, 3.4 / 2, h, V(x, y, Z_TOP), V(0, 0, -1)).fuse(cyl(3.25, x, y, Z_TOP, Z_TOP + 1)).fuse(cyl(1.7, x, y, Z_ROOF - 0.5, Z_TOP))
            body = body.cut(cut)
        return body.clean()
    for a in ANG:
        x, y = pxy(RS, a)
        b = cyl(BOSS_D / 2, x, y, Z_BOSS + BOSS_CH, Z_ROOF + 0.5).fuse(
            cq.Solid.makeCone(BOSS_D / 2 - BOSS_CH, BOSS_D / 2, BOSS_CH, V(x, y, Z_BOSS), V(0, 0, 1)))
        body = body.fuse(b)
    for a in ANG:
        x, y = pxy(RS, a)
        tip = (TAP_D / 2) / tan(radians(59.0))
        h = cyl(TAP_D / 2, x, y, Z_BOSS - 0.2, Z_BOSS + TAP_DEPTH).fuse(cq.Solid.makeCone(TAP_D / 2, 0.0, tip, V(x, y, Z_BOSS + TAP_DEPTH), V(0, 0, 1)))
        body = body.cut(h)
    return body.clean()


def section(shape, a):
    """Cut face of shape in the half-plane at angle a (deg): area, centroid (r, z), I about the horizontal radial axis
    through the centroid (out-of-plane bending of the ring), I about the vertical axis through the centroid (in-plane)."""
    n = V(-sin(radians(a)), cos(radians(a)), 0)
    base = V(*pxy(150.0, a), -65.0)
    face = cq.Face.makePlane(60.0, 60.0, base, n)
    sec = shape.intersect(face)
    props = GProp_GProps()
    BRepGProp.SurfaceProperties_s(sec.wrapped, props)
    A = props.Mass()
    c = props.CentreOfMass()
    M = props.MatrixOfInertia()
    u = (cos(radians(a)), sin(radians(a)), 0.0)
    Iu = sum(u[i] * u[j] * M.Value(i + 1, j + 1) for i in range(3) for j in range(3))   # about the radial axis = int z'^2 dA
    Izz = M.Value(3, 3)                                                                  # about the vertical axis = int r'^2 dA
    rc = (c.X() ** 2 + c.Y() ** 2) ** 0.5
    return sec, dict(A=A, rc=rc, zc=c.Z(), I_out=Iu, I_in=Izz)


def outside_channel(shape):
    """Remove the channel (r 145.5..150.8, above the web top), the countersink and hole zones and the old tapped holes:
    what is left must be the same solid in r3 and r4."""
    zone = sector(R_IN - 0.25, R_OUT_CH + 0.25, 0, 360, Z_WT - 0.001, Z_ROOF + 3.0)     # channel plus its 0.2 breaks
    for a in ANG:
        zone = zone.fuse(cyl(CSK_D / 2 + 0.1, *pxy(RS, a), Z_WB - 1.0, Z_WT + 0.01))
        zone = zone.fuse(cyl(1.3, *pxy(148.0, a), Z_WB - 1.0, Z_TOP + 1.0))
    return shape.cut(zone)


def main():
    print("building r3 (real parts), r3 mock, r4 mock ...")
    seat3_real, top3_real = lid_rim.build_seat_ring().shape, lid_rim.build_top_ring().shape
    seat3, seat4 = seat_ring("r3"), seat_ring("r4")
    top3, top4 = top_ring("r3"), top_ring("r4")
    rho = 2.70e-3
    for nm, s in (("seat3_real", seat3_real), ("seat3_mock", seat3), ("seat4_mock", seat4), ("top3_real", top3_real), ("top3_mock", top3), ("top4_mock", top4)):
        say("valid / mass g: " + nm, "%s / %.2f" % (s.isValid(), s.Volume() * rho))
    say("mass seat ring r4 - r3 (mock vs mock), g", (seat4.Volume() - seat3.Volume()) * rho)
    say("mass top ring r4 - r3 (mock vs mock), g", (top4.Volume() - top3.Volume()) * rho)
    say("method error: seat r3 mock - real, g", (seat3.Volume() - seat3_real.Volume()) * rho, "(floor radii and 0.2 breaks not modelled)")
    say("method error: top r3 mock - real, g", (top3.Volume() - top3_real.Volume()) * rho)

    print("\nA. sizes that hold the glass, the tube and the pan range: r3 vs r4 outside the channel")
    o3, o4 = outside_channel(seat3_real), outside_channel(seat4)
    sym = o3.Volume() + o4.Volume() - 2 * o3.intersect(o4).Volume()
    say("seat ring outside the channel and countersink zones: volume in one and not the other, mm3", sym)
    for a, nm in ((28.0, "pocket"), (15.0, "screw axis"), (15.0 - degrees(3.9 / RS), "stop web mid")):
        s3, p3 = section(seat3_real, a)
        s4, p4 = section(seat4, a)
        t3, q3 = section(top3_real, a)
        t4, q4 = section(top4, a)
        say("section at %.2f deg (%s): seat ring area r3 / r4, mm2" % (a, nm), "%.2f / %.2f" % (p3["A"], p4["A"]))
        say("section at %.2f deg (%s): top ring area r3 / r4, mm2" % (a, nm), "%.2f / %.2f" % (q3["A"], q4["A"]))
        bb3, bb4 = t3.BoundingBox(), t4.BoundingBox()
        say("  top ring section z range r3 / r4", "%.3f..%.3f / %.3f..%.3f" % (bb3.zmin, bb3.zmax, bb4.zmin, bb4.zmax))
        out["sec_%s" % nm.replace(" ", "_")] = dict(seat3=p3, seat4=p4, top3=q3, top4=q4)
    # bore of the top ring and gland face: nearest point to the axis on the solids
    ax = cq.Solid.makeCylinder(0.01, 200.0, V(0, 0, -100.0), V(0, 0, 1))
    say("top ring bore radius r3 / r4 (least distance to the axis)", "%.4f / %.4f" % (top3_real.distance(ax) + 0.01, top4.distance(ax) + 0.01))
    gland_probe = lambda s: s.cut(sector(0, 144.0, 0, 360, -80, -50)).intersect(sector(140.0, 146.0, 0, 360, -69.7, -61.5))  # noqa: E731
    g3, g4 = gland_probe(seat3_real), gland_probe(seat4)
    say("gland wall inner face radius r3 / r4", "%.4f / %.4f" % (g3.distance(ax) + 0.01, g4.distance(ax) + 0.01))
    for nm, s in (("r3", seat3_real), ("r4", seat4)):
        bb = s.BoundingBox()
        say("seat ring %s: z top (hard stop) / z bottom (lips) / outer radius" % nm, "%.3f / %.3f / %.3f" % (bb.zmax, bb.zmin, bb.xmax))

    print("\nB. bosses in the channel (r4 mock)")
    a = ANG[0]
    x, y = pxy(RS, a)
    boss = cyl(BOSS_D / 2, x, y, Z_BOSS + BOSS_CH, Z_ROOF).fuse(cq.Solid.makeCone(BOSS_D / 2 - BOSS_CH, BOSS_D / 2, BOSS_CH, V(x, y, Z_BOSS), V(0, 0, 1)))
    say("boss end to seat ring (pad), mm", boss.distance(seat4))
    mid = cyl(BOSS_D / 2, x, y, Z_PAD + 0.5, Z_ROOF - 0.5)
    say("boss side to walls / stop web, mm", mid.distance(seat4))
    # turn clockwise (seen from above: negative angle) until it touches
    lo, hi = 0.0, 1.0
    for _ in range(18):
        m = 0.5 * (lo + hi)
        d = mid.rotate(V(0, 0, 0), V(0, 0, 1), -degrees(m / RS)).distance(seat4)
        lo, hi = (m, hi) if d > 1e-4 else (lo, m)
    say("closing turn: boss travel past the screw axis to the stop web, mm", lo)
    out["boss_travel"] = lo

    print("\nC. metal round the countersink (dia 6.9, the largest the drawing allows)")
    cs = cq.Solid.makeCone(6.9 / 2, HOLE_D / 2, (6.9 - HOLE_D) / 2, V(x, y, Z_WB), V(0, 0, 1)).fuse(cyl(HOLE_D / 2, x, y, Z_WB, Z_PAD))
    d0 = degrees((BAY_LEN + RE) / RS)
    pocket = slot(a + d0, a + 30.0 - degrees((2 * RE + STOP) / RS), Z_WT, Z_ROOF + 1.0)
    prev = slot(a - 30.0 + d0, a - degrees((2 * RE + STOP) / RS), Z_WT, Z_ROOF + 1.0)
    say("countersink to the nearest lightening pocket, mm", min(cs.distance(pocket), cs.distance(prev)))
    gland_air = sector(123.0, 144.3, a - 10, a + 10, Z_WT, Z_ROOF)
    say("countersink to the gland floor (under S2 and the tube), mm", cs.distance(gland_air))
    brim_air = sector(152.0 + 2.0, 170.0, a - 10, a + 10, Z_WT, Z_ROOF)
    say("countersink to the brim's top outside the band, mm", cs.distance(brim_air))
    say("metal under the pad from cone to pad top at the channel face (r 2.65 from the axis), mm", Z_PAD - (Z_WB + (6.8 / 2 - RE)))

    print("\nD. section second moments from the cut faces (out-of-plane bending, about the horizontal radial axis)")
    for nm, shp, ang in (("r3 seat, pocket", seat3_real, 28.0), ("r3 seat, web at screw", seat3_real, 15.0 + degrees(2.0 / RS)),
                         ("r4 seat, pocket", seat4, 28.0), ("r4 seat, stop web", seat4, 15.0 - degrees(3.9 / RS)),
                         ("r4 seat, pad (bay, 2 mm ccw of the axis)", seat4, 15.0 + degrees(2.0 / RS)),
                         ("r3 top ring", top3_real, 28.0), ("r4 top ring at a boss (1.0 off its axis)", top4, 15.0 + degrees(1.0 / RS))):
        _, p = section(shp, ang)
        say("I_out / I_in / area: " + nm, "%.1f / %.1f / %.2f" % (p["I_out"], p["I_in"], p["A"]))
        out["I_" + nm] = p
    json.dump(out, open(os.path.join(HERE, "rim_geom_audit.json"), "w"), indent=1, default=str)
    print("wrote rim_geom_audit.json")


if __name__ == "__main__":
    main()
