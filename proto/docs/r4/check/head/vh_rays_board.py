"""V-head: where the lines of sight through the open USB port meet the bare head board (which face, x, z), to compare with
the strips the founder blackens with a marker (light-port B2: underside 6 mm each side of the socket, edge 8 mm wide)."""
import math
from collections import Counter

from OCP.IntCurvesFace import IntCurvesFace_ShapeIntersector
from OCP.gp import gp_Dir, gp_Lin, gp_Pnt

import os  # noqa: E402
from vh_common import OUT  # noqa: E402
from vh_common import index, load, log

FN = "vh_rays_board.txt"
open(os.path.join(OUT, FN), "w").close()
idx = index()
K = {r["key"]: r for r in idx}
hb = K["M-E01:head-board"]
subs = [(n, load(k)) for n, k in hb["sub_names"]]
shapes = [(n, load(n)) for n in ("M-G02:head-cap", "M-G01:head-base")] + subs
XS = []
for n, s in shapes:
    X = IntCurvesFace_ShapeIntersector()
    X.Load(s.wrapped, 1e-6)
    XS.append((n, X))
where = Counter()
pts = []
for el in (0, 30, -30, 60, -60):
    for az in (0, 30, -30, 60, -60):
        a, e = math.radians(az), math.radians(el)
        d = (math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), -math.sin(e))
        for ix in range(-34, 35):
            for iz in range(0, 52):
                q = (0.2 * ix, 40.6, 42.9 + 0.2 * iz)
                p = (q[0] - 30 * d[0], q[1] - 30 * d[1], q[2] - 30 * d[2])
                ln = gp_Lin(gp_Pnt(*p), gp_Dir(*d))
                best = (1e9, None, None)
                for n, X in XS:
                    X.Perform(ln, 1e-3, best[0])
                    for i in range(1, X.NbPnt() + 1):
                        w = X.WParameter(i)
                        if w < best[0]:
                            pp = X.Pnt(i)
                            best = (w, n, (pp.X(), pp.Y(), pp.Z()))
                if best[1] and best[1] not in ("M-G02:head-cap", "M-G01:head-base") and "J4" not in best[1] and best[0] > 29.0:
                    x, y, z = best[2]
                    face = ("underside" if abs(z - 50.9) < 0.02 else ("top" if abs(z - 51.9) < 0.02 else "edge")) if "board" in best[1] else best[1]
                    blk = (face == "underside" and abs(x) <= 4.47 + 6.0) or (face == "edge" and abs(x) <= 4.0)
                    where["%s, %s" % (face, "inside the marker strip" if blk else "OUTSIDE the marker strip")] += 1
                    pts.append((el, az, round(x, 2), round(y, 2), round(z, 2), face, blk))
log(FN, "lines meeting the bare board: %s" % dict(where))
for p in pts[:400:8]:
    log(FN, "  el %+d az %+d at x %.2f y %.2f z %.2f (%s, marker: %s)" % p)
xs = [p[2] for p in pts]
if xs:
    log(FN, "  x range of the hits %.2f .. %.2f; z range %.2f .. %.2f" % (min(xs), max(xs), min(p[4] for p in pts), max(p[4] for p in pts)))
