"""V-final pictures of the released assembly STEP, from the READ-BACK shapes and colours (XCAF reader), not from the model's
code. Colours are those written in the STEP (per part, or per solid where the part carries sub-shape colours); black parts
are drawn 0.10 lighter so that their edges show (as renders_simple does); the glass is see-through.

    python3 vf_pictures.py <P1_assembly_r4.step> [names...]     -> png/*.png (here)

The renderer is proto/cad/p1/renders_simple.draw (numpy z-buffer, orthographic). elev / azim in degrees: azim -90 = from
the cook's side (-y), 90 = from the USB side (+y), 180 = from the cook's left (-x).
"""
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.abspath(os.path.join(HERE, "../../../../cad/p1"))
sys.path.insert(0, P1)
import cadquery as cq  # noqa: E402
import renders_simple as R  # noqa: E402
from OCP.IFSelect import IFSelect_RetDone  # noqa: E402
from OCP.Quantity import Quantity_ColorRGBA, Quantity_TypeOfColor  # noqa: E402
from OCP.STEPCAFControl import STEPCAFControl_Reader  # noqa: E402
from OCP.TCollection import TCollection_ExtendedString  # noqa: E402
from OCP.TDataStd import TDataStd_Name  # noqa: E402
from OCP.TDF import TDF_Label, TDF_LabelSequence  # noqa: E402
from OCP.TDocStd import TDocStd_Document  # noqa: E402
from OCP.XCAFDoc import XCAFDoc_ColorTool, XCAFDoc_ColorType, XCAFDoc_DocumentTool, XCAFDoc_ShapeTool  # noqa: E402

PNG = os.path.join(HERE, "png")
os.makedirs(PNG, exist_ok=True)


def _name(label):
    a = TDataStd_Name()
    return a.Get().ToExtString() if label.FindAttribute(TDataStd_Name.GetID_s(), a) else ""


def _col(label):
    c = Quantity_ColorRGBA()
    for t in (XCAFDoc_ColorType.XCAFDoc_ColorSurf, XCAFDoc_ColorType.XCAFDoc_ColorGen):
        if XCAFDoc_ColorTool.GetColor_s(label, t, c):
            r, g, b = c.GetRGB().Values(Quantity_TypeOfColor.Quantity_TOC_sRGB)
            return (r, g, b, c.Alpha())
    return None


def read_items(step):
    """[(name, cq.Shape, rgba)] of every coloured piece, in the assembly's coordinates."""
    doc = TDocStd_Document(TCollection_ExtendedString("XmlOcaf"))
    rd = STEPCAFControl_Reader()
    rd.SetColorMode(True)
    rd.SetNameMode(True)
    assert rd.ReadFile(step) == IFSelect_RetDone
    rd.Transfer(doc)
    stool = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
    out = []

    def walk(label, loc, inh):
        comps = TDF_LabelSequence()
        XCAFDoc_ShapeTool.GetComponents_s(label, comps, False)
        for i in range(1, comps.Length() + 1):
            c = comps.Value(i)
            ref = TDF_Label()
            XCAFDoc_ShapeTool.GetReferredShape_s(c, ref)
            cl = loc.Multiplied(XCAFDoc_ShapeTool.GetLocation_s(c))
            col = _col(c) or _col(ref) or inh
            nm = _name(c) or _name(ref)
            if XCAFDoc_ShapeTool.IsAssembly_s(ref):
                walk(ref, cl, col)
                continue
            subs = TDF_LabelSequence()
            XCAFDoc_ShapeTool.GetSubShapes_s(ref, subs)
            pieces = []
            for k in range(1, subs.Length() + 1):
                sc = _col(subs.Value(k))
                if sc:
                    pieces.append((XCAFDoc_ShapeTool.GetShape_s(subs.Value(k)).Moved(cl), sc))
            if pieces and not (_col(c) or _col(ref)):
                for s, sc in pieces:
                    out.append((nm, cq.Shape.cast(s), sc))
            else:
                out.append((nm, cq.Shape.cast(XCAFDoc_ShapeTool.GetShape_s(ref).Moved(cl)), col or (0.5, 0.5, 0.5, 1.0)))
    free = TDF_LabelSequence()
    stool.GetFreeShapes(free)
    from OCP.TopLoc import TopLoc_Location
    for i in range(1, free.Length() + 1):
        walk(free.Value(i), TopLoc_Location(), _col(free.Value(i)))
    return out


LOWER = ("M-D0", "BP-17", "S1 ", "S2 ", "S3 ", "S4 ", "S5 ", "S7 ", "M-H0", "G1 ", "G2 ", "G6 ", "BP-50(lid)", "M-C0", "M-C1", "G11", "BP-05", "BP-06", "M-K01", "BP-28")
HIGHLIGHT = (0.0, 0.95, 0.0, 1.0)   # bright green: no part of the lid has this colour (S1, S5 and BP-42 are red)
FAST = ("BP-17", "BP-50(lid)", "BP-72", "M-S01", "BP-16", "BP-70", "BP-59", "BP-71", "M-S02")


def view(items, red_fasteners=False, drop=(), keep_box=None):
    its = []
    for nm, s, c in items:
        if any(nm.startswith(d) for d in drop):
            continue
        if keep_box is not None:
            bb = s.BoundingBox()
            x0, x1, y0, y1, z0, z1 = keep_box
            if bb.xmax < x0 or bb.xmin > x1 or bb.ymax < y0 or bb.ymin > y1 or bb.zmax < z0 or bb.zmin > z1:
                continue
        if red_fasteners and nm.startswith(FAST):
            c = HIGHLIGHT
        if nm.startswith("M-D01"):
            c = (0.75, 0.88, 0.95, 0.22)
        its.append((s, R._shade(c)))
    return its


def pic(items, name, elev, azim, title, centre=None, half_w=None, aspect=0.75, tol=0.1, ang=0.15, below=False, size=(12, 9), **kw):
    path = os.path.join(PNG, name + ".png")
    k = {}
    if centre is not None:
        k["xlim"], k["ylim"] = R.frame(elev, azim, centre, half_w, aspect)
    if below:
        k["light_from"] = [0.3, -0.4, -0.85]
    t = time.time()
    R.draw(view(items, **kw), path, elev, azim, title, tol=tol, ang=ang, size=size, **k)
    print("%-34s %4.0f s" % (name, time.time() - t), flush=True)


JOBS = {
    "01_above": lambda I: pic(I, "01_above", 89.9, -90, "V-final: whole lid from above (cook's side at the bottom)", tol=0.35, ang=0.35, size=(10, 7.5)),
    "02_cook_side": lambda I: pic(I, "02_cook_side", 8, -90, "V-final: from the cook's side, 8 deg up", tol=0.35, ang=0.35, size=(10, 7.5)),
    "03_usb_side": lambda I: pic(I, "03_usb_side", 8, 90, "V-final: from the USB side, 8 deg up (cover in)", tol=0.35, ang=0.35, size=(10, 7.5)),
    "04_low_0": lambda I: pic(I, "04_low_0", 2, 0, "V-final: low angle (2 deg) from +x (cook's right)", tol=0.35, ang=0.35, size=(10, 7.5)),
    "05_low_135": lambda I: pic(I, "05_low_135", 2, 135, "V-final: low angle (2 deg) from azim 135", tol=0.35, ang=0.35, size=(10, 7.5)),
    "06_low_180": lambda I: pic(I, "06_low_180", 2, 180, "V-final: low angle (2 deg) from the cook's left", tol=0.35, ang=0.35, size=(10, 7.5)),
    "07_low_m45": lambda I: pic(I, "07_low_m45", 2, -45, "V-final: low angle (2 deg) from azim -45", tol=0.35, ang=0.35, size=(10, 7.5)),
    "08_below": lambda I: pic(I, "08_below", -89.9, -90, "V-final: from straight below (glass see-through)", below=True, tol=0.35, ang=0.35, size=(10, 7.5)),
    "09_below_red": lambda I: pic(I, "09_below_red", -89.9, -90, "V-final: from below, every fastener drawn GREEN (green = visible)", below=True, red_fasteners=True, tol=0.35, ang=0.35, size=(10, 7.5)),
    "10_below45_red": lambda I: pic(I, "10_below45_red", -40, -60, "V-final: from 40 deg below, fasteners GREEN", below=True, red_fasteners=True, tol=0.35, ang=0.35, size=(10, 7.5)),
    "11_above_red": lambda I: pic(I, "11_above_red", 60, -120, "V-final: from 60 deg above, fasteners GREEN", red_fasteners=True, tol=0.35, ang=0.35, size=(10, 7.5)),
    "12_head_top": lambda I: pic(I, "12_head_top", 89.9, -90, "V-final close-up: head from above", centre=(0, 0, 54), half_w=46, tol=0.03, ang=0.08, keep_box=(-70, 70, -70, 70, 20, 60)),
    "13_head_left": lambda I: pic(I, "13_head_left", 4, 180, "V-final close-up: head from the cook's left (pinhole, grip ribs)", centre=(-40, 0, 45), half_w=30, tol=0.02, ang=0.06, keep_box=(-70, 70, -70, 70, 20, 60)),
    "14_head_front": lambda I: pic(I, "14_head_front", 15, -90, "V-final close-up: head from the cook's side, 15 deg up (button, lit chamfer)", centre=(0, -40, 46), half_w=45, tol=0.03, ang=0.08, keep_box=(-70, 70, -70, 70, -1, 60)),
    "15_usb_open": lambda I: pic(I, "15_usb_open", 5, 90, "V-final close-up: USB port with the cover OUT, straight on", centre=(0, 40, 48), half_w=11, tol=0.01, ang=0.05, drop=("M-G07",), keep_box=(-30, 30, 0, 60, 30, 60)),
    "16_usb_open_side": lambda I: pic(I, "16_usb_open_side", 25, 50, "V-final close-up: USB port with the cover OUT, from 40 deg right, 25 deg up", centre=(0, 40, 48), half_w=11, tol=0.01, ang=0.05, drop=("M-G07",), keep_box=(-30, 30, 0, 60, 30, 60)),
    "17_usb_closed": lambda I: pic(I, "17_usb_closed", 5, 90, "V-final close-up: USB port with the cover IN", centre=(0, 40, 48), half_w=14, tol=0.02, ang=0.05, keep_box=(-30, 30, 0, 60, 30, 60)),
    "18_inlet_glass": lambda I: pic(I, "18_inlet_glass", 1, -90, "V-final close-up: fresh-air inlet from glass level (1 deg up)", centre=(0, -60, 5), half_w=30, tol=0.03, ang=0.08, keep_box=(-150, 150, -150, 150, -20, 40)),
    "19_inlet_20": lambda I: pic(I, "19_inlet_20", 20, -60, "V-final close-up: fresh-air inlet from 20 deg up (glass not drawn)", centre=(30, -52, 5), half_w=30, tol=0.06, ang=0.1, keep_box=(-90, 120, -150, 40, -20, 40), drop=("M-D01",)),
    "20_rim_low": lambda I: pic(I, "20_rim_low", 3, -90, "V-final close-up: rim band, 3 deg up", centre=(0, -155, -66), half_w=30, tol=0.06, ang=0.1, keep_box=(-170, 170, -170, -100, -80, -50)),
    "21_rim_below": lambda I: pic(I, "21_rim_below", -60, -90, "V-final close-up: rim from 60 deg below, fasteners GREEN", centre=(0, -150, -70), half_w=35, tol=0.06, ang=0.1, keep_box=(-170, 170, -170, -100, -80, -50), red_fasteners=True, below=True),
    "22_seam": lambda I: pic(I, "22_seam", 8, -50, "V-final close-up: exhaust seam round the drum, 8 deg up, fasteners GREEN", centre=(39, -47, 22), half_w=22, tol=0.05, ang=0.1, keep_box=(0, 80, -80, 0, 5, 40), red_fasteners=True),
    "23_lower_alone": lambda I: pic(I, "23_lower_alone", 40, -60, "V-final: lower lid alone (upper lid off), fasteners GREEN", drop=("M-FW", "M-F0", "M-T0", "M-G", "BP-16", "BP-70", "BP-72", "M-S0", "BP-42", "BP-50 ", "BP-59", "BP-30", "BP-56", "BP-57", "BP-52", "BP-71", "BP-54", "BP-55", "E1", "E2"), red_fasteners=True, centre=(0, 0, -5), half_w=80),
    "24_upper_below_red": lambda I: pic(I, "24_upper_below_red", -70, -90, "V-final: upper lid alone from below, fasteners GREEN (only seen when twisted off)", drop=LOWER, red_fasteners=True, below=True, centre=(0, 0, 10), half_w=70),
    "25_lockscrew": lambda I: pic(I, "25_lockscrew", -5, -54, "V-final close-up: the clamp nut's lock screw (GREEN) as seen through the glass from the side (glass not drawn)", centre=(-22, -37, -10), half_w=18, tol=0.05, ang=0.1, red_fasteners=True, drop=("M-D01",), keep_box=(-80, 80, -90, 40, -45, 12)),
    "26_lockscrew_wide": lambda I: pic(I, "26_lockscrew_wide", -5, -54, "V-final: the same direction, whole lid (fasteners GREEN; glass see-through)", red_fasteners=True, below=True, tol=0.35, ang=0.35, size=(10, 7.5)),
    "27_head_top_full": lambda I: pic(I, "27_head_top_full", 89.9, -90, "V-final close-up: head from above (cook's side at the bottom)", centre=(0, 0, 54), half_w=46, aspect=0.95, tol=0.03, ang=0.08, keep_box=(-70, 70, -70, 70, 20, 60)),
    "28_lock_text": lambda I: pic(I, "28_lock_text", 89.9, -90, "V-final close-up: the drum top's engraving seen from above, cook's side at the bottom", centre=(0, -50, 37), half_w=16, tol=0.02, ang=0.06, keep_box=(-40, 40, -70, -20, 15, 40)),
    "29_rim_below_green": lambda I: pic(I, "29_rim_below_green", -60, -90, "V-final close-up: rim from 60 deg below, fasteners GREEN (none seen)", centre=(0, -150, -70), half_w=35, tol=0.06, ang=0.1, keep_box=(-170, 170, -170, -100, -80, -50), red_fasteners=True, below=True),
    "30_plunger_inlet": lambda I: pic(I, "30_plunger_inlet", -8, 60, "V-final close-up: into the fresh-air inlet from 8 deg below its level, fasteners GREEN (glass not drawn)", centre=(41.2, -23.8, 4.5), half_w=14, tol=0.05, ang=0.1, red_fasteners=True, drop=("M-D01",), keep_box=(-170, 170, -170, 170, -40, 25)),
    "31_plunger_inlet_wide": lambda I: pic(I, "31_plunger_inlet_wide", -8, 60, "V-final: the same view, wider (glass drawn), fasteners GREEN", centre=(30, 0, -5), half_w=90, tol=0.2, ang=0.2, red_fasteners=True, keep_box=(-170, 170, -170, 170, -75, 60)),
}

if __name__ == "__main__":
    t0 = time.time()
    I = read_items(sys.argv[1])
    print("read %d pieces in %.0f s" % (len(I), time.time() - t0), flush=True)
    names = sys.argv[2:] or list(JOBS)
    for n in names:
        try:
            JOBS[n](I)
        except Exception as e:  # noqa
            print("%s FAILED: %s" % (n, e), flush=True)
    print("done in %.0f s" % (time.time() - t0))
