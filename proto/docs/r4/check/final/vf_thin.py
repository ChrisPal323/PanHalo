"""V-final: thinnest places of the made parts, measured on the READ-BACK solids (cache of vf_readback.py).
From each mesh triangle's centre a line goes inward (against the face normal); the first face it meets on the same part,
if that face looks back at it (normals within 30 degrees of opposite), gives the local wall. Lists the 1st percentile and
the five thinnest places with their position. Edge breaks and fillets are excluded by the opposite-normal rule.

    python3 vf_thin.py <cache dir> [part prefixes...]      -> vf_thin.txt (here)
"""
import json
import math
import os
import sys

from OCP.BRep import BRep_Builder
from OCP.BRepAdaptor import BRepAdaptor_Surface
from OCP.BRepLProp import BRepLProp_SLProps
from OCP.BRepTools import BRepTools
from OCP.IntCurvesFace import IntCurvesFace_ShapeIntersector
from OCP.TopAbs import TopAbs_REVERSED
from OCP.TopoDS import TopoDS_Shape
from OCP.gp import gp_Dir, gp_Lin, gp_Pnt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vf_rays import solids, triangles  # noqa: E402

PARTS = ("M-F05", "M-F04", "M-G07", "M-G08", "M-G06", "M-G03", "M-G09", "M-G02", "M-G01", "M-C11", "M-C10", "M-FW01",
         "M-T01", "M-F02", "M-H01", "M-C01", "M-K01", "M-D05", "M-D02", "M-H02", "M-T02", "M-FW02")


def normal_at(face, u, v):
    s = BRepAdaptor_Surface(face, True)
    pr = BRepLProp_SLProps(s, u, v, 1, 1e-6)
    if not pr.IsNormalDefined():
        return None
    n = pr.Normal()
    n = (n.X(), n.Y(), n.Z())
    return tuple(-x for x in n) if face.Orientation() == TopAbs_REVERSED else n


def main(cache, prefixes):
    rows = json.load(open(os.path.join(cache, "index.json")))
    out = []
    for r in rows:
        if not r["name"].startswith(prefixes):
            continue
        s = TopoDS_Shape()
        BRepTools.Read_s(s, os.path.join(cache, r["file"]), BRep_Builder())
        so = solids(s)[0]
        X = IntCurvesFace_ShapeIntersector()
        X.Load(so, 1e-7)
        tris = triangles(so, 0.05)
        if len(tris) > 30000:
            tris = tris[:: len(tris) // 30000 + 1]
        res = []
        for cen, n, a in tris:
            d = (-n[0], -n[1], -n[2])
            p = (cen[0] + d[0] * 1e-3, cen[1] + d[1] * 1e-3, cen[2] + d[2] * 1e-3)
            X.Perform(gp_Lin(gp_Pnt(*p), gp_Dir(*d)), 1e-4, 50.0)
            if not X.IsDone() or X.NbPnt() == 0:
                continue
            i = min(range(1, X.NbPnt() + 1), key=lambda k: X.WParameter(k))
            m = normal_at(X.Face(i), X.UParameter(i), X.VParameter(i))
            if m is None or (m[0] * n[0] + m[1] * n[1] + m[2] * n[2]) > -math.cos(math.radians(30)):
                continue
            res.append((X.WParameter(i) + 1e-3, cen))
        res.sort()
        if not res:
            out.append("%-40s no opposite-face pairs" % r["name"][:40])
            continue
        p1 = res[max(0, len(res) // 100 - 1)][0]
        out.append("%-44s samples %5d  thinnest %.2f  1st percentile %.2f  at: %s" % (r["name"][:44], len(res), res[0][0], p1,
                   "; ".join("%.2f (%.1f, %.1f, %.1f)" % ((w,) + c) for w, c in res[:5])))
        print(out[-1], flush=True)
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "vf_thin.txt"), "w").write("\n".join(out) + "\n")


if __name__ == "__main__":
    main(sys.argv[1], tuple(sys.argv[2:]) or PARTS)
