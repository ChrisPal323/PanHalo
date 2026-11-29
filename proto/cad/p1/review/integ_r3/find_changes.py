"""Which parts changed between release r2 (out/P1_assembly_r2.step, 28 Nov 2026) and the model as it stands (release r3).

    python3 review/integ_r3/find_changes.py      -> review/integ_r3/changes.json and a table on screen

A part is UNCHANGED when its volume, surface area, centre of mass and matrix of inertia agree (0.01 %, 0.005 mm, 0.05 %) with
the r2 part of the same part number and name, both measured the same way (the r2 file's names are '<pn>_<name>_<index>'). Everything else is CHANGED; a part that r2 does not hold is
NEW; an r2 part that the model no longer holds is REPLACED. revision.py holds the frozen result (it decides the _r2 / _r3 file names).
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, P1)

from OCP.BRepGProp import BRepGProp  # noqa: E402
from OCP.GProp import GProp_GProps  # noqa: E402

import assembly  # noqa: E402


def props(shape):
    """volume, area, centre of mass, inertia matrix (about the centre of mass), number of solids, of a TopoDS_Shape."""
    from OCP.TopAbs import TopAbs_SOLID
    from OCP.TopExp import TopExp_Explorer
    g, a = GProp_GProps(), GProp_GProps()
    BRepGProp.VolumeProperties_s(shape, g)
    BRepGProp.SurfaceProperties_s(shape, a)
    c = g.CentreOfMass()
    m = g.MatrixOfInertia()
    inertia = [m.Value(i, j) for i in (1, 2, 3) for j in (1, 2, 3)]
    ex, ns = TopExp_Explorer(shape, TopAbs_SOLID), 0
    while ex.More():
        ns += 1
        ex.Next()
    return g.Mass(), a.Mass(), [c.X(), c.Y(), c.Z()], inertia, ns


def read_r2(path):
    """{pn:name: TopoDS_Shape in its assembled place} from the r2 assembly STEP."""
    from OCP.IFSelect import IFSelect_RetDone
    from OCP.STEPCAFControl import STEPCAFControl_Reader
    from OCP.TCollection import TCollection_ExtendedString
    from OCP.TDataStd import TDataStd_Name
    from OCP.TDF import TDF_Label, TDF_LabelSequence
    from OCP.TDocStd import TDocStd_Document
    from OCP.XCAFDoc import XCAFDoc_DocumentTool, XCAFDoc_ShapeTool
    doc = TDocStd_Document(TCollection_ExtendedString("XmlOcaf"))
    rd = STEPCAFControl_Reader()
    rd.SetNameMode(True)
    assert rd.ReadFile(path) == IFSelect_RetDone
    rd.Transfer(doc)
    st = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
    out = {}

    def nm(label):
        attr = TDataStd_Name()
        return attr.Get().ToExtString() if label.FindAttribute(TDataStd_Name.GetID_s(), attr) else ""

    def walk(label):
        comps = TDF_LabelSequence()
        XCAFDoc_ShapeTool.GetComponents_s(label, comps, False)
        for i in range(1, comps.Length() + 1):
            c = comps.Value(i)
            ref = TDF_Label()
            XCAFDoc_ShapeTool.GetReferredShape_s(c, ref)
            if XCAFDoc_ShapeTool.IsAssembly_s(ref):
                walk(ref)
            else:
                k = re.sub(r"_\d+$", "", nm(ref))
                pn, name = k.split("_", 1)
                out["%s:%s" % (pn, name)] = XCAFDoc_ShapeTool.GetShape_s(c)
    free = TDF_LabelSequence()
    st.GetFreeShapes(free)
    for i in range(1, free.Length() + 1):
        walk(free.Value(i))
    return out


if __name__ == "__main__":
    old = {k: props(s) for k, s in read_r2(os.path.join(P1, "out", "P1_assembly_r2.step")).items()}
    parts, derived, pending = assembly.build(verbose=False)
    res, seen = [], set()
    for p in parts:
        k = assembly.key(p)
        v, a, cm, inr, ns = props(p.shape.wrapped)
        o = old.get(k)
        if o is None:
            res.append(dict(key=k, status="new", volume=round(v, 3), area=round(a, 3), solids=ns))
            continue
        seen.add(k)
        ov, oa, ocm, oinr, ons = o
        dv = abs(v - ov) / max(ov, 1e-9)
        da = abs(a - oa) / max(oa, 1e-9)
        dc = max(abs(x - y) for x, y in zip(cm, ocm))
        di = max(abs(x - y) for x, y in zip(inr, oinr)) / max(max(abs(x) for x in oinr), 1e-9)
        same = dv < 1e-4 and da < 1e-4 and dc < 0.005 and di < 5e-4
        res.append(dict(key=k, status="unchanged" if same else "changed", volume=round(v, 3), volume_r2=round(ov, 3), dvol_pct=round(100 * dv, 4),
                        area=round(a, 3), area_r2=round(oa, 3), darea_pct=round(100 * da, 4), dcom=round(dc, 4), dinertia_pct=round(100 * di, 4),
                        solids=ns, solids_r2=ons))
    for k in sorted(set(old) - seen):
        res.append(dict(key=k, status="replaced", volume_r2=round(old[k][0], 3)))
    json.dump(res, open(os.path.join(HERE, "changes.json"), "w"), indent=1)
    for r in res:
        print("%-28s %-9s dvol %8s %%  darea %8s %%  dcom %7s  dinertia %8s %%  solids %s/%s" % (
            r["key"], r["status"], r.get("dvol_pct", "-"), r.get("darea_pct", "-"), r.get("dcom", "-"), r.get("dinertia_pct", "-"), r.get("solids", "-"), r.get("solids_r2", "-")))
    n = {}
    for r in res:
        n[r["status"]] = n.get(r["status"], 0) + 1
    print(n)
