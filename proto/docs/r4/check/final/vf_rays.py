"""V-final ray tests on the READ-BACK shapes of the released assembly STEP (cache of vf_readback.py).

A. Fasteners seen from outside. For every fastener solid (screws, washers, inserts, set screw, plungers, steel sleeves and
   spacers): points on its surface (mesh triangle centres), lines out in 160 directions (only those leaving the surface);
   a line that meets no other part (the glass counts as see-through) escapes = that point can be seen from outside.
   Scenario 1: the lid as exported (USB cover in). Scenario 2: the USB cover out (head fasteners only).
B. The open USB port (cover out): parallel lines on a 0.2 mm grid over the opening from 25 directions; the first part met.

    python3 vf_rays.py <cache dir> [A|B|AB]        -> vf_rays.txt (here)
"""
import json
import math
import os
import sys
import time
from collections import Counter

from OCP.BRep import BRep_Builder, BRep_Tool
from OCP.BRepBndLib import BRepBndLib
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.BRepTools import BRepTools
from OCP.Bnd import Bnd_Box
from OCP.IntCurvesFace import IntCurvesFace_ShapeIntersector
from OCP.TopAbs import TopAbs_FACE, TopAbs_REVERSED, TopAbs_SOLID
from OCP.TopExp import TopExp_Explorer
from OCP.TopLoc import TopLoc_Location
from OCP.TopoDS import TopoDS, TopoDS_Shape
from OCP.gp import gp_Dir, gp_Lin, gp_Pnt

HERE = os.path.dirname(os.path.abspath(__file__))
OUTF = os.path.join(HERE, "vf_rays.txt")
L = []


def log(s):
    print(s, flush=True)
    L.append(s)
    open(OUTF, "w").write("\n".join(L) + "\n")


def load(cache, fn):
    s = TopoDS_Shape()
    BRepTools.Read_s(s, os.path.join(cache, fn), BRep_Builder())
    return s


def solids(s):
    ex, out = TopExp_Explorer(s, TopAbs_SOLID), []
    while ex.More():
        out.append(TopoDS.Solid_s(ex.Current()))
        ex.Next()
    return out


def bbox(s, pad=0.05):
    b = Bnd_Box()
    BRepBndLib.Add_s(s, b)
    x0, y0, z0, x1, y1, z1 = b.Get()
    return (x0 - pad, x1 + pad, y0 - pad, y1 + pad, z0 - pad, z1 + pad)


def box_hit(p, d, b, tmax=1e9):
    tmin = 0.0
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


def triangles(shape, defl=0.15):
    BRepMesh_IncrementalMesh(shape, defl, False, 0.3, True)
    out = []
    ex = TopExp_Explorer(shape, TopAbs_FACE)
    while ex.More():
        f = TopoDS.Face_s(ex.Current())
        ex.Next()
        loc = TopLoc_Location()
        tri = BRep_Tool.Triangulation_s(f, loc)
        if tri is None:
            continue
        trsf = loc.Transformation()
        rev = f.Orientation() == TopAbs_REVERSED
        nodes = [tri.Node(i).Transformed(trsf) for i in range(1, tri.NbNodes() + 1)]
        for i in range(1, tri.NbTriangles() + 1):
            a, b, c = tri.Triangle(i).Get()
            p1, p2, p3 = nodes[a - 1], nodes[b - 1], nodes[c - 1]
            u = (p2.X() - p1.X(), p2.Y() - p1.Y(), p2.Z() - p1.Z())
            v = (p3.X() - p1.X(), p3.Y() - p1.Y(), p3.Z() - p1.Z())
            n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
            ln = math.sqrt(sum(x * x for x in n))
            if ln < 1e-12:
                continue
            n = tuple((-x if rev else x) / ln for x in n)
            out.append((((p1.X() + p2.X() + p3.X()) / 3, (p1.Y() + p2.Y() + p3.Y()) / 3, (p1.Z() + p2.Z() + p3.Z()) / 3), n, 0.5 * ln))
    return out


class Scene:
    """Every part as its own intersector (one per solid for multi-solid parts), with a box pre-test."""

    def __init__(self, cache, rows, skip_names=()):
        self.items = []
        for r in rows:
            if r["name"].startswith("M-D01") or any(k in r["name"] for k in skip_names):
                continue
            s = load(cache, r["file"])
            for k, so in enumerate(solids(s)):
                X = IntCurvesFace_ShapeIntersector()
                X.Load(so, 1e-6)
                self.items.append(["%s#%d" % (r["name"], k), X, bbox(so), 0])

    def any_hit(self, p, d, skip, tmax=800.0):
        ln = None
        for it in self.items:
            if it[0] in skip or not box_hit(p, d, it[2], tmax):
                continue
            if ln is None:
                ln = gp_Lin(gp_Pnt(*p), gp_Dir(*d))
            it[1].Perform(ln, 1e-4, tmax)
            if it[1].IsDone() and it[1].NbPnt() > 0:
                it[3] += 1
                return it[0]
        return None

    def first_hit(self, p, d, tmax=800.0):
        best = (tmax, None, None)
        ln = gp_Lin(gp_Pnt(*p), gp_Dir(*d))
        for it in self.items:
            if not box_hit(p, d, it[2], best[0]):
                continue
            it[1].Perform(ln, 1e-4, best[0])
            if it[1].IsDone():
                for i in range(1, it[1].NbPnt() + 1):
                    w = it[1].WParameter(i)
                    if w < best[0]:
                        q = it[1].Pnt(i)
                        best = (w, it[0], (q.X(), q.Y(), q.Z()))
        return best

    def reorder(self):
        self.items.sort(key=lambda it: -it[3])


FASTENERS = ("BP-17", "BP-50(lid)", "BP-72", "M-S01", "BP-16", "BP-70", "BP-59", "BP-71", "M-S02")
HEAD_FASTENERS = ("BP-16 collar", "BP-70 collar", "BP-71", "BP-59 tray", "M-S02", "M-G09")


def dirs_sphere(n):
    ga, out = math.pi * (3 - math.sqrt(5)), []
    for i in range(n):
        zz = 1 - 2 * (i + 0.5) / n
        r = math.sqrt(1 - zz * zz)
        out.append((r * math.cos(ga * i), r * math.sin(ga * i), zz))
    return out


def test_fasteners(cache, rows, scene, targets, label, pts_per_solid=40, ndir=160):
    D = dirs_sphere(ndir)
    log("A. %s: fasteners seen from outside (points on each solid, %d directions, glass see-through)" % (label, ndir))
    tot_vis = 0
    for r in rows:
        if not r["name"].startswith(targets):
            continue
        s = load(cache, r["file"])
        for k, so in enumerate(solids(s)):
            key = "%s#%d" % (r["name"], k)
            tris = triangles(so)
            tris.sort(key=lambda t: -t[2])
            step = max(1, len(tris) // pts_per_solid)
            sample = tris[::step][:pts_per_solid]
            vis = []
            for cen, n, a in sample:
                p = (cen[0] + n[0] * 0.02, cen[1] + n[1] * 0.02, cen[2] + n[2] * 0.02)
                for d in D:
                    if d[0] * n[0] + d[1] * n[1] + d[2] * n[2] <= 0.05:
                        continue
                    if scene.any_hit(p, d, {key}) is None:
                        vis.append((p, d))
                        break
            tot_vis += len(vis)
            c = r["bbox"]
            log("  %-62s solid %2d: %2d of %2d points visible%s" % (r["name"][:62], k, len(vis), len(sample),
                ("  e.g. at (%.1f, %.1f, %.1f) looking along (%.2f, %.2f, %.2f) back to it" % (vis[0][0] + vis[0][1])) if vis else ""))
        scene.reorder()
    log("  TOTAL visible points (%s): %d" % (label, tot_vis))


def test_usb(cache, rows, scene):
    log("B. OPEN USB PORT (cover M-G07 out): first part met by parallel lines through the opening, 25 directions")
    tot = Counter()
    board_pts = []
    for el in (0, 30, -30, 60, -60):
        for az in (0, 30, -30, 60, -60):
            a, e = math.radians(az), math.radians(el)
            d = (math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), -math.sin(e))
            c = Counter()
            for ix in range(-35, 36):
                for iz in range(0, 54):
                    q = (0.2 * ix, 40.8, 42.7 + 0.2 * iz)
                    p = (q[0] - 30 * d[0], q[1] - 30 * d[1], q[2] - 30 * d[2])
                    w, n, hp = scene.first_hit(p, d)
                    if n is None:
                        c["nothing"] += 1
                        continue
                    if w < 29.5:
                        c["outside of the head"] += 1
                        continue
                    base = n.split("#")[0]
                    if base.startswith("E1 board"):
                        board_pts.append(hp)
                    c[base] += 1
            bad = {k: v for k, v in c.items() if k.startswith(("E1", "BP-52", "BP-54", "BP-55", "BP-16", "BP-71", "BP-59", "M-G05", "M-G06")) and not k.startswith("E1-J4")}
            log("  el %+3d az %+3d: %s%s" % (el, az, dict(c.most_common()), ("   <-- NOT BLACK PLASTIC / SOCKET: %s" % bad) if bad else ""))
            tot.update(c)
    log("  ALL: %s" % dict(tot.most_common()))
    if board_pts:
        xs = [p[0] for p in board_pts]
        log("  bare-board hits: %d, x from %.2f to %.2f mm (marker strip x -5.0 to 5.0), z %.2f to %.2f" % (
            len(board_pts), min(xs), max(xs), min(p[2] for p in board_pts), max(p[2] for p in board_pts)))


if __name__ == "__main__":
    cache = sys.argv[1]
    mode = sys.argv[2] if len(sys.argv) > 2 else "AB"
    rows = json.load(open(os.path.join(cache, "index.json")))
    t0 = time.time()
    if "A" in mode:
        sc = Scene(cache, rows)
        log("scene: %d solids (glass left out as see-through), %.0f s" % (len(sc.items), time.time() - t0))
        test_fasteners(cache, rows, sc, FASTENERS, "scenario 1, lid as exported (USB cover in)")
        log("  (%.0f s)" % (time.time() - t0))
    if "B" in mode or "A" in mode:
        sc2 = Scene(cache, rows, skip_names=("M-G07",))
        if "A" in mode:
            test_fasteners(cache, rows, sc2, HEAD_FASTENERS, "scenario 2, USB cover out")
        if "B" in mode:
            test_usb(cache, rows, sc2)
    log("done in %.0f s" % (time.time() - t0))
