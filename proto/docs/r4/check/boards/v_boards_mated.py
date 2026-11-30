"""Where exactly the mated plug and the wire ends overlap the drawn sockets and terminals (head board J2, J3, J5; fan board J1-J5).
    cd proto/cad/p1 && python3 ../../docs/r4/check/boards/v_boards_mated.py"""
import os, sys
P1 = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "cad", "p1"))
sys.path.insert(0, P1); os.chdir(P1)
import boards
from review.r4_tools import build
from OCP.BRepExtrema import BRepExtrema_DistShapeShape
nb, _ = build(["harness"])
nb += [q for q in boards.build()[0] if q.pn == "BP-54"]
for p in (boards.head_board(), boards.fan_board()):
    for s in p.subs:
        ref = s["info"]["ref"]
        if not ref.startswith("J"):
            continue
        sb = s["shape"].BoundingBox()
        for q in nb:
            bq = q.shape.BoundingBox()
            if bq.xmax < sb.xmin - 2 or bq.xmin > sb.xmax + 2 or bq.ymax < sb.ymin - 2 or bq.ymin > sb.ymax + 2 or bq.zmax < sb.zmin - 2 or bq.zmin > sb.zmax + 2:
                continue
            for k, sol in enumerate(q.shape.Solids()):
                bs = sol.BoundingBox()
                if bs.xmax < sb.xmin - 2 or bs.xmin > sb.xmax + 2 or bs.ymax < sb.ymin - 2 or bs.ymin > sb.ymax + 2 or bs.zmax < sb.zmin - 2 or bs.zmin > sb.zmax + 2:
                    continue
                x = s["shape"].intersect(sol)
                v = x.Volume()
                d = BRepExtrema_DistShapeShape(s["shape"].wrapped, sol.wrapped); d.Perform()
                if v > 1e-4 or d.Value() < 1.0:
                    b = x.BoundingBox() if v > 1e-4 else None
                    # how deep the wire / plug goes into the part's bounding box
                    print("%s %-4s x %-22s solid %2d: overlap %.3f mm3 %s; clearance %.3f; solid box x %.2f..%.2f y %.2f..%.2f z %.2f..%.2f; part box x %.2f..%.2f y %.2f..%.2f z %.2f..%.2f" % (
                        p.pn, ref, q.pn + ":" + q.name, k, v, ("in x %.2f..%.2f y %.2f..%.2f z %.2f..%.2f" % (b.xmin, b.xmax, b.ymin, b.ymax, b.zmin, b.zmax)) if b else "",
                        d.Value(), bs.xmin, bs.xmax, bs.ymin, bs.ymax, bs.zmin, bs.zmax, sb.xmin, sb.xmax, sb.ymin, sb.ymax, sb.zmin, sb.zmax))
