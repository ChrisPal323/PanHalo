"""Pictures and probes made from the EXPORTED files (not from the built model), so that what the founder opens is what was checked.

    python3 review/export_view.py            pictures of out/P1_upper_lid_r4.step (read with the XCAF reader a CAD viewer uses: names and
                                             colours as written) into review/r4_png/export_*.png, and the probes below on the exported
                                             part file out/step/P1_M-T01_drum-top_r4.step -> out/export_view_r4.txt

Probes (brief 10.54 items 3 and 4, on the exported drum top):
  neck      outer radius of the neck at 72 angles x 5 heights, z 33.0 to 36.5 (a ray from r 60 towards the axis): one round cylinder r 35.20
  triangle  the engraved index triangle was at 60 deg, r 57.0, 3.0 long: the top face there, on a grid of 13 x 17 points, against the
            same radii 15 deg to either side (a face of revolution has the same height at every angle)
One heavy python job at a time on this machine.
"""
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.dirname(HERE)
sys.path.insert(0, P1)
os.chdir(P1)

import cadquery as cq  # noqa: E402
from OCP.IFSelect import IFSelect_RetDone  # noqa: E402
from OCP.IntCurvesFace import IntCurvesFace_ShapeIntersector  # noqa: E402
from OCP.STEPCAFControl import STEPCAFControl_Reader  # noqa: E402
from OCP.TCollection import TCollection_ExtendedString  # noqa: E402
from OCP.TDF import TDF_Label, TDF_LabelSequence  # noqa: E402
from OCP.TDocStd import TDocStd_Document  # noqa: E402
from OCP.XCAFDoc import XCAFDoc_DocumentTool, XCAFDoc_ShapeTool  # noqa: E402
from OCP.gp import gp_Dir, gp_Lin, gp_Pnt  # noqa: E402

import renders_simple as R  # noqa: E402
import step_readback as SR  # noqa: E402


def leaves(path):
    """(instance name, shape in place, colour) of every leaf part of an assembly STEP, read with the XCAF reader."""
    doc = TDocStd_Document(TCollection_ExtendedString("XmlOcaf"))
    rd = STEPCAFControl_Reader()
    rd.SetColorMode(True)
    rd.SetNameMode(True)
    assert rd.ReadFile(path) == IFSelect_RetDone, "cannot read %s" % path
    rd.Transfer(doc)
    stool = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
    ctool = XCAFDoc_DocumentTool.ColorTool_s(doc.Main())
    out = []

    def walk(label, inherited, loc):
        comps = TDF_LabelSequence()
        XCAFDoc_ShapeTool.GetComponents_s(label, comps, False)
        for i in range(1, comps.Length() + 1):
            c = comps.Value(i)
            ref = TDF_Label()
            XCAFDoc_ShapeTool.GetReferredShape_s(c, ref)
            col = SR._colour(ctool, c) or SR._colour(ctool, ref) or inherited
            here = loc * XCAFDoc_ShapeTool.GetLocation_s(c)
            if XCAFDoc_ShapeTool.IsAssembly_s(ref):
                walk(ref, col, here)
            else:
                col = col or SR._first_face_colour(ctool, stool, ref)
                shape = XCAFDoc_ShapeTool.GetShape_s(ref).Moved(here)
                out.append((SR._name(c) or SR._name(ref), cq.Shape.cast(shape), col))
    free = TDF_LabelSequence()
    stool.GetFreeShapes(free)
    from OCP.TopLoc import TopLoc_Location
    for i in range(1, free.Length() + 1):
        walk(free.Value(i), SR._colour(ctool, free.Value(i)), TopLoc_Location())
    return out


def first_hit(shape, p, d):
    """Distance along the ray from point p in direction d to the first face of the shape (None: no face)."""
    it = IntCurvesFace_ShapeIntersector()
    it.Load(shape.wrapped, 1e-7)
    it.Perform(gp_Lin(gp_Pnt(*p), gp_Dir(*d)), 0.0, 1e6)
    w = [it.WParameter(i) for i in range(1, it.NbPnt() + 1)]
    return min(w) if w else None


def probes(lines):
    top = cq.importers.importStep(os.path.join(P1, "out", "step", "P1_M-T01_drum-top_r4.step")).val()
    sol = top.Solids()
    lines.append("exported drum top out/step/P1_M-T01_drum-top_r4.step: %d solid(s), %d shell(s), valid %s, volume %.1f mm3"
                 % (len(sol), len(top.Shells()), top.isValid(), top.Volume()))
    ok = len(sol) == 1 and len(top.Shells()) == 1 and top.isValid()
    # neck: outer radius at 72 angles x 5 heights
    rs = []
    for z in (33.0, 34.0, 35.0, 36.0, 36.5):                    # the straight part (the top edge is rounded R0.4 from z 36.6 to 37.0)
        row = []
        for k in range(72):
            a = math.radians(5.0 * k)
            w = first_hit(top, (60.0 * math.cos(a), 60.0 * math.sin(a), z), (-math.cos(a), -math.sin(a), 0.0))
            row.append(60.0 - w if w is not None else float("nan"))
        lines.append("  neck at z %.1f: outer radius at 72 angles %.3f to %.3f mm" % (z, min(row), max(row)))
        rs += row
    lines.append("neck: outer radius at 72 angles x 5 heights (z 33.0 to 36.5): smallest %.3f, largest %.3f mm (wanted: 35.200 everywhere)" % (min(rs), max(rs)))
    ok = ok and abs(min(rs) - 35.2) <= 0.005 and abs(max(rs) - 35.2) <= 0.005
    # triangle: the top face round (60 deg, r 57) against the same radii at 45 and 75 deg
    worst, n = 0.0, 0
    for i in range(13):
        r = 54.0 + 0.5 * i
        ref = []
        for a0 in (45.0, 75.0):
            a = math.radians(a0)
            w = first_hit(top, (r * math.cos(a), r * math.sin(a), 60.0), (0.0, 0.0, -1.0))
            ref.append(60.0 - w)
        for j in range(17):
            a = math.radians(56.0 + 0.5 * j)
            w = first_hit(top, (r * math.cos(a), r * math.sin(a), 60.0), (0.0, 0.0, -1.0))
            worst = max(worst, abs((60.0 - w) - ref[0]), abs((60.0 - w) - ref[1]))
            n += 1
    lines.append("triangle: top face at %d points round 60 deg, r 54 to 60, against the same radii at 45 and 75 deg: largest difference %.4f mm "
                 "(wanted: 0, the engraving was 0.3 deep or more)" % (n, worst))
    ok = ok and worst <= 0.002
    return ok


def main():
    t0 = time.time()
    lines = ["Checks on the exported files, %s" % time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime())]
    ok = probes(lines)
    path = os.path.join(P1, "out", "P1_upper_lid_r4.step")
    L = leaves(path)
    lines.append("exported upper lid out/P1_upper_lid_r4.step: %d parts read with their names and colours (%.0f s)" % (len(L), time.time() - t0))
    shown = [(s, c or (0.5, 0.5, 0.5, 1.0)) for n, s, c in L if not n.startswith(("E1-", "E2-"))]     # the boards' placed parts are inside: not drawn
    lines.append("drawn: %d parts (the %d placed parts of the two boards are inside the head and the drum: not drawn)" % (len(shown), len(L) - len(shown)))
    png = os.path.join(P1, "review", "r4_png")
    R.draw(shown, os.path.join(png, "export_upper_lid_back_right.png"), 15, 55, "exported upper lid (P1_upper_lid_r4.step), from the back-right, 15 deg up",
           tol=0.03, ang=0.08)
    xl, yl = R.frame(15, 55, (0.0, 0.0, 34.0), 62.0)
    R.draw(shown, os.path.join(png, "export_neck_close.png"), 15, 55, "exported upper lid: the neck under the head, from the back-right, 15 deg up",
           xlim=xl, ylim=yl, tol=0.02, ang=0.06)
    xl, yl = R.frame(40, 60, (57.0 * math.cos(math.radians(60)), 57.0 * math.sin(math.radians(60)), 28.0), 24.0)
    R.draw(shown, os.path.join(png, "export_triangle_place.png"), 40, 60, "exported upper lid: where the triangle was (60 deg, r 57)",
           xlim=xl, ylim=yl, tol=0.01, ang=0.05)
    lines.append("pictures: review/r4_png/export_upper_lid_back_right.png, export_neck_close.png, export_triangle_place.png")
    lines.append("RESULT: %s (%.0f s)" % ("ok" if ok else "FAILED", time.time() - t0))
    open(os.path.join(P1, "out", "export_view_r4.txt"), "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
