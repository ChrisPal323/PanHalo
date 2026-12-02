"""P-rim check, scratch: hand-over assembly line 1 (step 10 replaced): the rim screw run into a boss of the top ring ALONE until the
head touches. Where is the tip then, against the blind hole's floor? Also the wall tops' flat width (clamp plane) in section."""
import os, sys
from math import cos, radians, sin
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sect import load, section  # noqa
from cadquery import Vector as V  # noqa
from lib import cylinder  # noqa
from bought import fasteners as FAST  # noqa
RS, A = 148.15, 15.0
x, y = RS * cos(radians(A)), RS * sin(radians(A))
top = load("M-D05_top-ring")
seat = load("M-D02_seat-ring")
zf = -70.82
sc = FAST.solid("92125A128", x, y, zf, up=True)
S = section(sc, A)
from shapely.geometry import LineString
def width(P, z):
    g = P.intersection(LineString([(140, z), (160, z)]))
    xs = [c[0] for s in getattr(g, "geoms", [g]) for c in s.coords]
    return max(xs) - min(xs) if xs else 0
for z in (-70.8, -70.6, -70.0, -69.5, -69.2, -69.1, -69.0, -63.0, -62.9, -62.85):
    print("screw outer width at z %.2f: %.3f" % (z, width(S, z)))
head = sc.intersect(cylinder(5, zf - 1, -69.05, x, y)).cut(cylinder(1.49, zf - 1, -69.0, x, y))   # head ring outside the shank
tip0 = sc.BoundingBox().zmax
floor = -62.2
t = 0.0
while t < 5.0:
    if head.translate(V(0, 0, t)).intersect(top).Volume() > 0.0005:
        break
    t += 0.01
print("screw alone in the boss: head touches the boss after moving up %.2f; tip then at z %.2f; hole floor z %.2f: tip %s the floor by %.2f"
      % (t, tip0 + t, floor, "PAST" if tip0 + t > floor else "short of", abs(tip0 + t - floor)))
# wall tops: section at angle 0 (pocket) and 7
for a in (0.0, 7.0, 15.0):
    P = section(seat, a)
    for z in (-61.45, -61.55, -61.65, -61.75, -61.85):
        g = P.intersection(LineString([(140, z), (160, z)]))
        iv = [(round(min(c[0] for c in s.coords), 3), round(max(c[0] for c in s.coords), 3)) for s in getattr(g, "geoms", [g]) if not s.is_empty]
        print("seat at angle %4.1f z %.2f: %s" % (a, z, iv))
