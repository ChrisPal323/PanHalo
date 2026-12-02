"""P-rim check, scratch: fits and overlaps measured on fdm/out/brep/ with own code (sections and booleans).
Run from proto/cad/p1:  bash -c "ulimit -v 4500000; timeout 900 python3 fdm/out/check_rim/fits.py" """
import os
import sys
import time
from math import cos, degrees, pi, radians, sin, sqrt

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sect import P1, load, section  # noqa: E402

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402
from shapely.geometry import LineString, box as sbox  # noqa: E402

T0 = time.time()


def say(*a):
    print("[%5.0f s]" % (time.time() - T0), *a, flush=True)


def ov(a, b):
    try:
        return a.intersect(b).Volume()
    except Exception as e:  # noqa
        return float("nan")


def dist(a, b):
    from OCP.BRepExtrema import BRepExtrema_DistShapeShape
    d = BRepExtrema_DistShapeShape(a.wrapped, b.wrapped)
    d.Perform()
    return d.Value()


def band(poly, r0, r1, z0, z1):
    return poly.intersection(sbox(r0, z0, r1, z1))


def hline(poly, z, r0=0, r1=220):
    """Intervals of r where the horizontal line at z lies in poly."""
    g = poly.intersection(LineString([(r0, z), (r1, z)]))
    out = []
    for s in getattr(g, "geoms", [g]):
        if s.is_empty:
            continue
        xs = [c[0] for c in s.coords]
        out.append((round(min(xs), 3), round(max(xs), 3)))
    return sorted(out)


def vline(poly, r, z0=-120, z1=60):
    g = poly.intersection(LineString([(r, z0), (r, z1)]))
    out = []
    for s in getattr(g, "geoms", [g]):
        if s.is_empty:
            continue
        zs = [c[1] for c in s.coords]
        out.append((round(min(zs), 3), round(max(zs), 3)))
    return sorted(out)


dome, seat, top = load("M-D01_dome"), load("M-D02_seat-ring"), load("M-D05_top-ring")
seat318 = load("M-D02_seat-ring_for-320-bed")
for n, s in (("dome", dome), ("seat", seat), ("top", top), ("seat318", seat318)):
    bb = s.BoundingBox()
    say("%-8s valid %s solids %d vol %.1f cm3 box r %.2f z %.3f..%.3f" % (n, s.isValid(), len(s.Solids()), s.Volume() / 1000, bb.xmax, bb.zmin, bb.zmax))

import lid_glass  # noqa: E402
import lid_hub_nut  # noqa: E402
import lid_rim as r4rim  # noqa: E402  (NOT overridden in this process: the r4 rim)
from bought import fasteners as FAST  # noqa: E402

hp, _ = lid_hub_nut.build()
hub, nut = hp[0].shape, hp[1].shape
say("r4 hub/nut parts:", [(p.pn, p.name) for p in hp])
glass = lid_glass.build()[0][0].shape
seat_r4, _ = r4rim.build_seat_ring_body()
top_r4, _ = r4rim.build_top_ring_body()
RS = r4rim.RS
ANG = r4rim.BOSS_ANG
zf = r4rim.Z_HEAD_TOP - r4rim.HEAD_OFF
screws = [FAST.solid("92125A128", RS * cos(radians(a)), RS * sin(radians(a)), zf, up=True) for a in ANG]
sc0 = screws[0]
bb = sc0.BoundingBox()
say("screw 0: z %.3f .. %.3f, dia %.3f, head flat face z %.3f" % (bb.zmin, bb.zmax, bb.xlen, zf))

# ------------------------------------------------------------------ 3D overlaps
say("OVERLAPS mm3")
pairs = [("dome", dome, "seat", seat), ("dome", dome, "top", top), ("seat", seat, "top", top), ("dome", dome, "r4 hub", hub),
         ("dome", dome, "r4 nut", nut), ("seat", seat, "r4 nut", nut), ("top", top, "r4 hub", hub), ("dome", dome, "seat318", seat318),
         ("seat318", seat318, "top", top)]
for a, A, b, B in pairs:
    say("  %-8s / %-8s overlap %.4f  distance %.4f" % (a, b, ov(A, B), dist(A, B)))
for k, s in enumerate(screws[:3]):
    say("  screw %d / seat %.4f (dist %.4f) / top %.3f / dome %.4f" % (k, ov(s, seat), dist(s, seat), ov(s, top), ov(s, dome)))
try:
    hubp = load("M-H01_hub")
    say("  dome / PRINTED hub M-H01 (hubnut, in progress) overlap %.3f distance %.3f" % (ov(dome, hubp), dist(dome, hubp)))
except Exception as e:  # noqa
    say("  printed hub not loaded", e)

# ------------------------------------------------------------------ sections
say("SECTIONS")
for a in (0.0, 15.0, 7.0):
    D, S, T, H, N, G = (section(x, a) for x in (dome, seat, top, hub, nut, glass))
    S4, T4 = section(seat_r4, a), section(top_r4, a)
    say("angle %.1f" % a)
    # dome foot
    for z in (-69.6, -69.0, -67.0, -65.0, -63.0, -62.0, -61.7):
        say("   z %.2f dome %s  seat %s  top %s" % (z, hline(D, z, 120, 170), hline(S, z, 120, 170), hline(T, z, 120, 170)))
    for r in (139.6, 141.0, 143.0, 144.0, 146.0, 148.15, 150.0, 151.5):
        say("   r %.2f dome %s seat %s top %s" % (r, vline(D, r, -80, -50), vline(S, r, -80, -50), vline(T, r, -80, -50)))
    say("   foot/gland wall (z -69.4..-61.8) gap %.3f" % band(D, 130, 160, -69.4, -61.8).distance(band(S, 144.0, 146.0, -69.4, -61.8)))
    say("   dome/seat dist %.3f, dome/top dist %.3f, top/seat dist %.3f" % (D.distance(S), D.distance(T), T.distance(S)))
    say("   seat vs r4 seat: r4 gland wall %s printed %s (z -65)" % (hline(S4, -65.0, 140, 160), hline(S, -65.0, 140, 160)))
    say("   top vs r4 top: z -60.4 r4 %s printed %s; r 145 r4 %s printed %s" % (hline(T4, -60.4, 130, 160), hline(T, -60.4, 130, 160), vline(T4, 145), vline(T, 145)))
    # hole
    for z in (2.0, 1.0, 0.5, 0.2, 0.0, -0.5, -1.0, -2.0, -3.0, -3.5, -3.9, -4.5):
        say("   z %5.2f dome %s hub %s nut %s glass %s" % (z, hline(D, z, 30, 80), hline(H, z, 30, 80), hline(N, z, 30, 80), hline(G, z, 30, 80)))
    say("   dome/hub dist %.3f  dome/nut dist %.3f" % (D.distance(H), D.distance(N)))
    say("   dome hole / nut collar: dist with dome lifted 1.0 = %.3f" % (
        __import__("shapely.affinity", fromlist=["translate"]).translate(D, 0, 1.0).distance(N)))
    for r in (45.5, 46.0, 48.0, 50.3, 51.0, 53.0, 53.8, 55.0, 60.0, 62.5, 66.0, 70.0, 72.0):
        say("   r %.1f dome %s hub %s nut %s glass %s" % (r, vline(D, r, -20, 10), vline(H, r, -20, 10), vline(N, r, -20, 10), vline(G, r, -20, 10)))
    if a == 15.0:
        Bs = band(T, 140, 160, -69, -61.45)
        say("   boss r intervals at z -64: %s; channel (seat) %s" % (hline(T, -64.0, 140, 160), hline(S, -64.0, 140, 160)))
        say("   boss to seat dist %.3f; boss end z %s; pad %s" % (Bs.distance(S), vline(T, RS, -75, -55), vline(S, RS, -75, -55)))
        Sc = section(sc0, a)
        say("   screw r intervals: z -70.5 %s, z -70 %s, z -69 %s, z -66 %s, z -63 %s" % tuple(hline(Sc, z, 140, 160) for z in (-70.5, -70.0, -69.0, -66.0, -63.0)))
        say("   seat holes: z -72 %s, z -70.9 %s, z -70 %s, z -69.5 %s, z -69.0 %s" % tuple(hline(S, z, 140, 160) for z in (-72.0, -70.9, -70.0, -69.5, -69.0)))
        say("   top hole: z -68.3 %s, -68.0 %s, -66 %s, -63 %s, -62.4 %s, -62.1 %s" % tuple(hline(T, z, 140, 160) for z in (-68.3, -68.0, -66.0, -63.0, -62.4, -62.1)))
        say("   top along r=RS: %s" % vline(T, RS, -75, -55))

# ------------------------------------------------------------------ dome against the glass (master faces for the cart)
say("DOME vs r4 GLASS")
gd = glass.cut(dome)
say("  glass outside the dome %.3f mm3" % gd.Volume())
outer = cq.Solid.makeSphere(172.0, V(0, 0, -165.735), angleDegrees1=-90, angleDegrees2=90)
ex = dome.cut(outer)
for s in ex.Solids():
    b = s.BoundingBox()
    rr = sqrt(max(b.xmax ** 2, b.ymax ** 2))
    say("  dome above the glass's outer sphere: %.1f mm3, r to %.2f, z %.2f..%.2f" % (s.Volume(), rr, b.zmin, b.zmax))
say("done")
