"""V-final (final independent check of release r4), step 1: read the STEP the founder opens.

Unzipped proto/cad/p1/out/P1_assembly_r4_step.zip is read with the OCCT XCAF reader (as a CAD viewer does). For every
leaf part: its path of group names, instance and product name, colour (sRGB + alpha), number of solids, whether every
solid is valid (BRepCheck_Analyzer), volume, box. Each located part shape is written as a BREP file into a cache folder
so that the pictures and ray tests use the read-back shapes, not the model's code.

    python3 vf_readback.py <P1_assembly_r4.step> <cache dir>     -> <cache dir>/index.json, vf_readback.txt (here)
"""
import json
import os
import re
import sys
import time

from OCP.BRepBndLib import BRepBndLib
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRepGProp import BRepGProp
from OCP.BRepTools import BRepTools
from OCP.Bnd import Bnd_Box
from OCP.GProp import GProp_GProps
from OCP.IFSelect import IFSelect_RetDone
from OCP.Quantity import Quantity_ColorRGBA, Quantity_TypeOfColor
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TCollection import TCollection_ExtendedString
from OCP.TDataStd import TDataStd_Name
from OCP.TDF import TDF_Label, TDF_LabelSequence
from OCP.TDocStd import TDocStd_Document
from OCP.TopAbs import TopAbs_SOLID
from OCP.TopExp import TopExp_Explorer
from OCP.TopoDS import TopoDS
from OCP.XCAFDoc import XCAFDoc_ColorTool, XCAFDoc_ColorType, XCAFDoc_DocumentTool, XCAFDoc_ShapeTool

HERE = os.path.dirname(os.path.abspath(__file__))


def _name(label):
    a = TDataStd_Name()
    return a.Get().ToExtString() if label.FindAttribute(TDataStd_Name.GetID_s(), a) else ""


def _col(label):
    c = Quantity_ColorRGBA()
    for t in (XCAFDoc_ColorType.XCAFDoc_ColorSurf, XCAFDoc_ColorType.XCAFDoc_ColorGen):
        if XCAFDoc_ColorTool.GetColor_s(label, t, c):
            r, g, b = c.GetRGB().Values(Quantity_TypeOfColor.Quantity_TOC_sRGB)
            return [round(r, 3), round(g, 3), round(b, 3), round(c.Alpha(), 3)]
    return None


def _sub_cols(label):
    subs = TDF_LabelSequence()
    XCAFDoc_ShapeTool.GetSubShapes_s(label, subs)
    cols = {}
    for i in range(1, subs.Length() + 1):
        c = _col(subs.Value(i))
        if c:
            cols[tuple(c)] = cols.get(tuple(c), 0) + 1
    return cols


def main(step, cache):
    os.makedirs(cache, exist_ok=True)
    t0 = time.time()
    doc = TDocStd_Document(TCollection_ExtendedString("XmlOcaf"))
    rd = STEPCAFControl_Reader()
    rd.SetColorMode(True)
    rd.SetNameMode(True)
    assert rd.ReadFile(step) == IFSelect_RetDone
    rd.Transfer(doc)
    print("read in %.0f s" % (time.time() - t0), flush=True)
    stool = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
    rows = []

    def walk(label, path, inh):
        comps = TDF_LabelSequence()
        XCAFDoc_ShapeTool.GetComponents_s(label, comps, False)
        for i in range(1, comps.Length() + 1):
            c = comps.Value(i)
            ref = TDF_Label()
            XCAFDoc_ShapeTool.GetReferredShape_s(c, ref)
            col = _col(c) or _col(ref) or inh
            nm = _name(c) or _name(ref)
            if XCAFDoc_ShapeTool.IsAssembly_s(ref):
                walk(ref, path + [nm], col)
                continue
            shp = XCAFDoc_ShapeTool.GetShape_s(c)
            subcols = _sub_cols(ref)
            ex, ns, nbad = TopExp_Explorer(shp, TopAbs_SOLID), 0, 0
            while ex.More():
                ns += 1
                if not BRepCheck_Analyzer(TopoDS.Solid_s(ex.Current())).IsValid():
                    nbad += 1
                ex.Next()
            g = GProp_GProps()
            BRepGProp.VolumeProperties_s(shp, g)
            bb = Bnd_Box()
            BRepBndLib.AddOptimal_s(shp, bb, True, False)
            k = len(rows)
            fn = "%03d_%s.brep" % (k, re.sub(r"[^A-Za-z0-9]+", "_", nm)[:40])
            BRepTools.Write_s(shp, os.path.join(cache, fn))
            rows.append(dict(i=k, path=path, name=nm, product=_name(ref), colour=col, sub_colours={"%s" % list(a): n for a, n in subcols.items()},
                             solids=ns, invalid=nbad, volume=round(g.Mass(), 2), bbox=[round(v, 3) for v in bb.Get()], file=fn))
    free = TDF_LabelSequence()
    stool.GetFreeShapes(free)
    for i in range(1, free.Length() + 1):
        walk(free.Value(i), [_name(free.Value(i))], _col(free.Value(i)))
    json.dump(rows, open(os.path.join(cache, "index.json"), "w"), indent=1)
    L = ["V-final read-back of %s (%.1f MB) with the XCAF reader, %d leaf parts, %.0f s" % (os.path.basename(step), os.path.getsize(step) / 1e6, len(rows), time.time() - t0)]
    for r in rows:
        L.append("%-22s %-70s col %-26s sub %-3d solids %3d invalid %d vol %11.1f z %8.2f..%8.2f" % (
            "/".join(r["path"][1:])[:22], r["name"][:70], r["colour"], sum(r["sub_colours"].values()), r["solids"], r["invalid"], r["volume"], r["bbox"][2], r["bbox"][5]))
    zmax = max(r["bbox"][5] for r in rows)
    zmin = min(r["bbox"][2] for r in rows)
    L.append("highest point of the model z %.3f, lowest z %.3f; parts with an invalid solid: %d; solids total %d" % (
        zmax, zmin, sum(1 for r in rows if r["invalid"]), sum(r["solids"] for r in rows)))
    open(os.path.join(HERE, "vf_readback.txt"), "w").write("\n".join(L) + "\n")
    print(L[0])
    print(L[-1])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
