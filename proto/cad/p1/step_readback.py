"""Read an assembly STEP back the way a CAD viewer does (OCCT XCAF reader) and list what it holds: the tree of named
components, each leaf part's name, its colour (r, g, b and alpha) and its volume and box.

    python3 step_readback.py <file.step> <out.json> [--novolume]

Used for the release of revision 3 (integration job, 29 Nov 2026):
  * on out/P1_assembly_r3.step: proof that every part has a plain name and a true colour and that only the glass is
    see-through (the listing goes to out/P1_assembly_r3_readback.txt via export.py);
  * on out/P1_assembly_r2.step: the volumes and boxes of the released r2 parts, to find which parts changed in r3.
"""
import json
import os
import sys
import time

from OCP.BRepBndLib import BRepBndLib
from OCP.BRepGProp import BRepGProp
from OCP.Bnd import Bnd_Box
from OCP.GProp import GProp_GProps
from OCP.IFSelect import IFSelect_RetDone
from OCP.Quantity import Quantity_ColorRGBA
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TCollection import TCollection_ExtendedString
from OCP.TDataStd import TDataStd_Name
from OCP.TDF import TDF_Label, TDF_LabelSequence
from OCP.TDocStd import TDocStd_Document
from OCP.XCAFDoc import XCAFDoc_ColorTool, XCAFDoc_ColorType, XCAFDoc_DocumentTool, XCAFDoc_ShapeTool


def _name(label):
    attr = TDataStd_Name()
    return attr.Get().ToExtString() if label.FindAttribute(TDataStd_Name.GetID_s(), attr) else ""


def _colour(ctool, label, shape=None):
    """Colour of a label (surface colour first, then generic), as (r, g, b, alpha), sRGB 0..1 (the numbers written in the file; OCCT keeps linear RGB inside), or None."""
    c = Quantity_ColorRGBA()
    for typ in (XCAFDoc_ColorType.XCAFDoc_ColorSurf, XCAFDoc_ColorType.XCAFDoc_ColorGen):
        if XCAFDoc_ColorTool.GetColor_s(label, typ, c):
            from OCP.Quantity import Quantity_TypeOfColor
            rgb = c.GetRGB()
            r, g, b = rgb.Values(Quantity_TypeOfColor.Quantity_TOC_sRGB)
            return (round(r, 3), round(g, 3), round(b, 3), round(c.Alpha(), 3))
    if shape is not None:
        for typ in (XCAFDoc_ColorType.XCAFDoc_ColorSurf, XCAFDoc_ColorType.XCAFDoc_ColorGen):
            if ctool.GetColor(shape, typ, c):
                from OCP.Quantity import Quantity_TypeOfColor
                rgb = c.GetRGB()
                r, g, b = rgb.Values(Quantity_TypeOfColor.Quantity_TOC_sRGB)
                return (round(r, 3), round(g, 3), round(b, 3), round(c.Alpha(), 3))
    return None


def _first_face_colour(ctool, stool, label):
    """Colour set on a sub-shape (a face) of the part, if the part itself has none."""
    subs = TDF_LabelSequence()
    XCAFDoc_ShapeTool.GetSubShapes_s(label, subs)
    for i in range(1, subs.Length() + 1):
        col = _colour(ctool, subs.Value(i))
        if col:
            return col
    return None


def read(path, volume=True):
    t0 = time.time()
    doc = TDocStd_Document(TCollection_ExtendedString("XmlOcaf"))
    rd = STEPCAFControl_Reader()
    rd.SetColorMode(True)
    rd.SetNameMode(True)
    rd.SetLayerMode(True)
    assert rd.ReadFile(path) == IFSelect_RetDone, "cannot read %s" % path
    rd.Transfer(doc)
    stool = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
    ctool = XCAFDoc_DocumentTool.ColorTool_s(doc.Main())
    leaves, tree = [], []

    def walk(label, path_names, inherited, depth):
        comps = TDF_LabelSequence()
        XCAFDoc_ShapeTool.GetComponents_s(label, comps, False)
        for i in range(1, comps.Length() + 1):
            c = comps.Value(i)
            ref = TDF_Label()
            XCAFDoc_ShapeTool.GetReferredShape_s(c, ref)
            inst_name, prod_name = _name(c), _name(ref)
            col = _colour(ctool, c) or _colour(ctool, ref) or inherited
            if XCAFDoc_ShapeTool.IsAssembly_s(ref):
                tree.append(dict(depth=depth, instance=inst_name, product=prod_name, kind="group"))
                walk(ref, path_names + [inst_name or prod_name], col, depth + 1)
            else:
                shape = XCAFDoc_ShapeTool.GetShape_s(ref)
                col = col or _first_face_colour(ctool, stool, ref)
                row = dict(depth=depth, instance=inst_name, product=prod_name, kind="part", path=path_names, colour=col)
                if volume:
                    loc_shape = XCAFDoc_ShapeTool.GetShape_s(c)
                    g = GProp_GProps()
                    BRepGProp.VolumeProperties_s(loc_shape, g)
                    ga = GProp_GProps()
                    BRepGProp.SurfaceProperties_s(loc_shape, ga)
                    cm = g.CentreOfMass()
                    bb = Bnd_Box()
                    BRepBndLib.Add_s(loc_shape, bb)
                    x0, y0, z0, x1, y1, z1 = bb.Get()
                    from OCP.TopExp import TopExp_Explorer
                    from OCP.TopAbs import TopAbs_SOLID
                    ex, ns = TopExp_Explorer(loc_shape, TopAbs_SOLID), 0
                    while ex.More():
                        ns += 1
                        ex.Next()
                    row.update(volume=round(g.Mass(), 3), area=round(ga.Mass(), 3), com=[round(cm.X(), 3), round(cm.Y(), 3), round(cm.Z(), 3)], bbox=[round(v, 3) for v in (x0, y0, z0, x1, y1, z1)], solids=ns)
                leaves.append(row)
                tree.append(dict(depth=depth, instance=inst_name, product=prod_name, kind="part", colour=col))
    free = TDF_LabelSequence()
    stool.GetFreeShapes(free)
    roots = []
    for i in range(1, free.Length() + 1):
        lab = free.Value(i)
        roots.append(_name(lab))
        tree.append(dict(depth=0, instance="", product=_name(lab), kind="root"))
        walk(lab, [_name(lab)], _colour(ctool, lab), 1)
    return dict(file=os.path.basename(path), size_mb=round(os.path.getsize(path) / 1e6, 1), roots=roots, parts=leaves, tree=tree,
                read_s=round(time.time() - t0, 1))


if __name__ == "__main__":
    res = read(sys.argv[1], volume="--novolume" not in sys.argv)
    json.dump(res, open(sys.argv[2], "w"), indent=1)
    print("%s: %d roots, %d parts, %.0f s" % (res["file"], len(res["roots"]), len(res["parts"]), res["read_s"]))
