"""V-head ray tests on the built solids.
A. LP-16: the open USB port (cover out): 25 directions (azimuth 0, +-30, +-60 about the port's axis; elevation 0, +-30,
   +-60), parallel lines on a 0.2 mm grid over the opening and the strap notch; the first solid met is counted.
B. HEAD-M23: can any screw, insert or the bolt be seen from outside? From points on each fastener's surface, lines go out
   in 200 directions; a line that meets no other solid of the head, the drum top and the board escapes = visible.
"""
import math
import time
from collections import Counter

from OCP.IntCurvesFace import IntCurvesFace_ShapeIntersector
from OCP.gp import gp_Dir, gp_Lin, gp_Pnt

import os  # noqa: E402
from vh_common import OUT  # noqa: E402
from vh_common import index, load, log, triangles

FN = "vh_rays.txt"
open(os.path.join(OUT, FN), "w").close()
t0 = time.time()
idx = index()
K = {r["key"]: r for r in idx}
hb = K["M-E01:head-board"]
subs = [(n, load(k)) for n, k in hb["sub_names"]]
names = ["M-G02:head-cap", "M-G01:head-base", "M-G09:latch-bolt", "M-G06:light-tray", "M-G08:window-segments", "M-G03:button", "M-G05:spreader-plate",
         "BP-56:sponge-disc", "BP-57:head-silicone-ring", "BP-52:pack", "BP-52:pack-wires", "BP-55:supply-wires", "BP-54:head-cable", "BP-55:J3-wire-link",
         "BP-16:collar-screws", "BP-71:post-inserts", "BP-59:tray-screws", "M-S02:floor-spacer", "BP-57:floor-washers", "M-T01:drum-top", "BP-70:collar-inserts"]
shapes = [(n, load(n)) for n in names] + [(("BOARD " + n) if "board" in n else n, s) for n, s in subs]


def make_X(s):
    X = IntCurvesFace_ShapeIntersector()
    X.Load(s.wrapped, 1e-6)
    return X


XS = []
for n, s in shapes:
    bb = s.BoundingBox()
    XS.append((n, make_X(s), (bb.xmin - 0.05, bb.xmax + 0.05, bb.ymin - 0.05, bb.ymax + 0.05, bb.zmin - 0.05, bb.zmax + 0.05)))
log(FN, "loaded %d shapes in %.0f s" % (len(XS), time.time() - t0))


def box_hit(p, d, b):
    tmin, tmax = 0.0, 1e9
    for i in range(3):
        lo, hi = b[2 * i], b[2 * i + 1]
        if abs(d[i]) < 1e-12:
            if p[i] < lo or p[i] > hi:
                return False
        else:
            t1, t2 = (lo - p[i]) / d[i], (hi - p[i]) / d[i]
            if t1 > t2:
                t1, t2 = t2, t1
            tmin, tmax = max(tmin, t1), min(tmax, t2)
            if tmin > tmax:
                return False
    return True


def first_hit(p, d, skip=None, tmin=1e-3):
    best = (1e9, None)
    ln = gp_Lin(gp_Pnt(*p), gp_Dir(*d))
    for n, X, b in XS:
        if n == skip or not box_hit(p, d, b):
            continue
        X.Perform(ln, tmin, best[0])
        if X.IsDone():
            for i in range(1, X.NbPnt() + 1):
                w = X.WParameter(i)
                if tmin < w < best[0]:
                    best = (w, n)
    return best


# ---------------------------------------------------------------- A. open USB port
log(FN, "A. OPEN USB PORT (cover out): first solid met, by direction")
tot = Counter()
for el in (0, 30, -30, 60, -60):
    for az in (0, 30, -30, 60, -60):
        # direction INTO the head: -y, turned by az about z and tilted by el (el > 0 = looking down from above)
        a, e = math.radians(az), math.radians(el)
        d = (math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), -math.sin(e))
        c = Counter()
        for ix in range(-34, 35):
            for iz in range(0, 52):
                x, z = 0.2 * ix, 42.9 + 0.2 * iz
                q = (x, 40.6, z)                                   # a point on the opening's outer plane
                p = (q[0] - 30 * d[0], q[1] - 30 * d[1], q[2] - 30 * d[2])
                w, n = first_hit(p, d)
                if n is None:
                    c["nothing"] += 1
                    continue
                if w < 29.0:                                         # met before the opening's plane: the outside of the head
                    c["outside (before the opening)"] += 1
                    continue
                key = n
                if n.startswith("E1-") and "J4" not in n:
                    key = "BOARD PART " + n
                c[key] += 1
        bad = {k: v for k, v in c.items() if k.startswith(("BOARD", "BOARD PART", "BP-52", "BP-5", "BP-16", "BP-71", "BP-59", "M-G05", "M-G06"))}
        log(FN, "  el %+3d az %+3d: %s %s" % (el, az, dict(c.most_common()), ("  <-- " + str(bad)) if bad else ""))
        tot.update(c)
log(FN, "  ALL: %s" % dict(tot.most_common()))
log(FN, "  (%.0f s)" % (time.time() - t0))

# ---------------------------------------------------------------- B. fasteners seen from outside
log(FN, "B. FASTENERS AND BOLT SEEN FROM OUTSIDE (points on each part's surface; 200 directions; escape = visible)")
N = 200
dirs = []
ga = math.pi * (3 - math.sqrt(5))
for i in range(N):
    zz = 1 - 2 * (i + 0.5) / N
    r = math.sqrt(1 - zz * zz)
    dirs.append((r * math.cos(ga * i), r * math.sin(ga * i), zz))
for tgt in ("BP-16:collar-screws", "BP-71:post-inserts", "BP-59:tray-screws", "M-G09:latch-bolt", "BP-70:collar-inserts", "M-S02:floor-spacer"):
    s = load(tgt)
    tris = triangles(s, 0.2)
    step = max(1, len(tris) // 300)
    vis = []
    for cen, n, a in tris[::step]:
        p = (cen[0] + n[0] * 0.01, cen[1] + n[1] * 0.01, cen[2] + n[2] * 0.01)
        for d in dirs:
            if d[0] * n[0] + d[1] * n[1] + d[2] * n[2] <= 0.05:
                continue
            w, hit = first_hit(p, d, skip=tgt)
            if hit is None:
                vis.append((p, d))
                break
    log(FN, "  %-24s %d of %d surface points can be seen from outside%s" % (tgt, len(vis), len(tris[::step]),
                                                                          ("; e.g. point (%.2f, %.2f, %.2f) along (%.2f, %.2f, %.2f)" % (vis[0][0] + vis[0][1])) if vis else ""))
log(FN, "done in %.0f s" % (time.time() - t0))
