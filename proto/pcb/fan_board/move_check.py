"""kpython move_check.py in.kicad_pcb out.kicad_pcb  -- quick placement check for hand-placed parts.
Moves the parts listed in placement.FIXED (only those named in MOVE below, or all FIXED if MOVE is empty) on a copy
of a placed board, then reports courtyard overlaps and pad-to-pad gaps under 0.15 mm (different nets, same copper
layer) that involve a moved part. Used while placing the step-up block by hand (DESIGN.md 11)."""
import sys, os, math
import pcbnew
from shapely.geometry import Polygon
from shapely.ops import unary_union
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import placement as PL
CX, CY = 50.0, 50.0
MM = pcbnew.FromMM
def BF(p): return pcbnew.ToMM(p.x) - CX, CY - pcbnew.ToMM(p.y)
src, dst = sys.argv[1], sys.argv[2]
only = sys.argv[3].split(",") if len(sys.argv) > 3 else None
b = pcbnew.LoadBoard(src)
moved = set()
for ref, (x, y, rot, side) in PL.FIXED.items():
    if only and ref not in only:
        continue
    fp = b.FindFootprintByReference(ref)
    if fp is None:
        continue
    want_b = side == "B"
    if (fp.GetLayer() == pcbnew.B_Cu) != want_b:
        fp.Flip(fp.GetPosition(), False)
    fp.SetPosition(pcbnew.VECTOR2I(MM(CX + x), MM(CY - y)))
    fp.SetOrientationDegrees(rot)
    moved.add(ref)
def crt(fp):
    lay = pcbnew.B_CrtYd if fp.GetLayer() == pcbnew.B_Cu else pcbnew.F_CrtYd
    cy = fp.GetCourtyard(lay)
    ps = []
    for i in range(cy.OutlineCount()):
        o = cy.Outline(i)
        ps.append(Polygon([BF(o.CPoint(k)) for k in range(o.PointCount())]).buffer(0))
    return unary_union(ps) if ps else None
def pads(fp):
    out = []
    for p in fp.Pads():
        for L in (pcbnew.F_Cu, pcbnew.B_Cu):
            if not p.IsOnLayer(L):
                continue
            poly = pcbnew.SHAPE_POLY_SET()
            p.TransformShapeToPolygon(poly, L, 0, MM(0.005), pcbnew.ERROR_INSIDE)
            if poly.OutlineCount():
                o = poly.Outline(0)
                out.append((L, p.GetNetname(), p.GetNumber(), Polygon([BF(o.CPoint(k)) for k in range(o.PointCount())]).buffer(0)))
    return out
fps = {fp.GetReference(): fp for fp in b.GetFootprints()}
C = {r: crt(f) for r, f in fps.items()}
PADS = {r: pads(f) for r, f in fps.items()}
side = {r: f.GetLayer() for r, f in fps.items()}
bad = 0
refs = sorted(fps)
for i, a in enumerate(refs):
    for c in refs[i + 1:]:
        if a not in moved and c not in moved:
            continue
        if side[a] == side[c] and C[a] is not None and C[c] is not None and C[a].intersection(C[c]).area > 1e-4:
            print(f"COURTYARD {a} x {c}: {C[a].intersection(C[c]).area:.3f} mm2"); bad += 1
        for (la, na, pa, ga) in PADS[a]:
            for (lc, nc, pc, gc) in PADS[c]:
                if la != lc or (na == nc and na != ""):
                    continue
                d = ga.distance(gc)
                if d < 0.15:
                    print(f"PADS {a}.{pa}({na}) x {c}.{pc}({nc}): gap {d:.3f}"); bad += 1
# moved parts against the hole keep-outs (washer r 3.6 on top)
for r in moved:
    for h in PL.HOLES:
        hx, hy = PL.FIXED[h][:2]
        from shapely.geometry import Point
        if C[r] is not None and side[r] == pcbnew.F_Cu and C[r].distance(Point(hx, hy)) < 3.6:
            print(f"WASHER {r} within {C[r].distance(Point(hx, hy)):.2f} of {h}"); bad += 1
print("problems:", bad)
pcbnew.SaveBoard(dst, b)
