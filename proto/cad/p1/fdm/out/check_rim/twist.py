"""P-rim check, scratch: the top ring's twist path, own stepping. The boss at 15 deg and the seat ring round it (local pieces),
the boss turned about z along the screw circle from +6 mm (ccw) to the stop in 0.05 mm steps; nominal, then the top ring
the stop position; the boss's hole axis against the seat ring's hole axis at the stop."""
import os
import sys
from math import cos, degrees, radians, sin

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sect import load  # noqa: E402

from cadquery import Vector as V  # noqa: E402
from OCP.BRepExtrema import BRepExtrema_DistShapeShape  # noqa: E402

from lib import box  # noqa: E402

RS = 148.15
A0 = 15.0


def dist(a, b):
    d = BRepExtrema_DistShapeShape(a.wrapped, b.wrapped)
    d.Perform()
    return d.Value()


def local(shape, a0, half_deg, z0, z1):
    w = box(130, 160, -30, 30, z0, z1).rotate(V(0, 0, 0), V(0, 0, 1), a0)
    return shape.intersect(w)


seat, top = load("M-D02_seat-ring"), load("M-D05_top-ring")
S = local(seat, A0, 12, -75, -61.0)
B = local(top, A0, 12, -69, -61.39)         # the boss (and root) below the plate's underside
print("pieces: seat %.0f mm3, boss %.1f mm3" % (S.Volume(), B.Volume()))
u = V(cos(radians(A0)), sin(radians(A0)), 0)


def run(label, Bx, s_from=6.0, s_to=-0.7, step=0.05):
    stop = None
    least = 9.0
    s = s_from
    rows = []
    while s >= s_to - 1e-9:
        b = Bx.rotate(V(0, 0, 0), V(0, 0, 1), degrees(s / RS))
        o = S.intersect(b).Volume()
        d = dist(S, b)
        rows.append((round(s, 2), round(o, 4), round(d, 3)))
        if o > 0.001 and stop is None:
            stop = s
        if stop is None:
            least = min(least, d)
        s -= step
    # last position with no overlap
    free = [r for r in rows if r[1] <= 0.001]
    last = min(r[0] for r in free)
    print("%-38s least distance on the way %.3f; first overlap at %s mm; last free position %.2f mm (distance there %.3f)"
          % (label, least, stop, last, [r for r in rows if r[0] == last][0][2]))
    return rows


r0 = run("nominal", B)
print("  distance at 3.0 / 1.0 / 0.0 / -0.2 / -0.35 / -0.40 / -0.45 mm:", [r for r in r0 if r[0] in (3.0, 1.0, 0.0, -0.2, -0.35, -0.4, -0.45)])
run("top ring 0.15 outward", B.translate(u * 0.15))
run("top ring 0.15 inward", B.translate(u * -0.15))
