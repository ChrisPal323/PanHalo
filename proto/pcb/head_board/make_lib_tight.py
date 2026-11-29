"""kpython make_lib_tight.py: project copies of two connector footprints with courtyards 0.25 mm round their copper
(KiCad's library uses 0.5), so that the module, the head-cable socket and the pack socket fit side by side in the
front D-zone (DESIGN.md, layout). Pads, fab outline, silk and 3D model are unchanged."""
import os
import pcbnew

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "lib", "e1r2.pretty")
JOBS = [
    (os.path.join(HERE, "..", "lib", "panhalo_p1.pretty"), "JST_PH_S2B-PH-SM4-TB_1x02-1MP_P2.00mm_Horizontal",
     "JST_PH_S2B-PH-SM4-TB_Horizontal_TightCrtYd", (-4.35, -4.85, 4.35, 4.85),
     "${KIPRJMOD}/lib/3d/JST_PH_S2B-PH-SM4-TB_env5.5.step"),
    ("/usr/share/kicad/footprints/Connector_Molex.pretty", "Molex_PicoBlade_53398-0671_1x06-1MP_P1.25mm_Vertical",
     "Molex_PicoBlade_53398-0671_Vertical_TightCrtYd", (-6.975, -2.15, 6.975, 3.25), None),
]
KEEP = []   # pcbnew must not free removed items (segfault otherwise; TOOLING 12)
for src, name, new, (x0, y0, x1, y1), model in JOBS:
    fp = pcbnew.FootprintLoad(src, name)
    for g in list(fp.GraphicalItems()):
        if g.GetLayer() == pcbnew.F_CrtYd:
            fp.Remove(g)
            KEEP.append(g)
    r = pcbnew.PCB_SHAPE(fp, pcbnew.SHAPE_T_RECT)
    r.SetStart(pcbnew.VECTOR2I(pcbnew.FromMM(x0), pcbnew.FromMM(y0)))
    r.SetEnd(pcbnew.VECTOR2I(pcbnew.FromMM(x1), pcbnew.FromMM(y1)))
    r.SetLayer(pcbnew.F_CrtYd)
    r.SetWidth(pcbnew.FromMM(0.05))
    fp.Add(r)
    fp.SetFPID(pcbnew.LIB_ID("e1r2", new))
    fp.SetLibDescription("PanHalo M-E01 r2 copy of " + name + ", courtyard 0.25 mm round the copper. " + fp.GetLibDescription())
    KEEP.append(fp)
    pcbnew.FootprintSave(OUT, fp)
    if model:                       # SWIG returns copies of the model list: set the path in the file instead
        f = os.path.join(OUT, new + ".kicad_mod")
        txt = open(f).read()
        old = txt[txt.index('(model "') + 8:]
        old = old[:old.index('"')]
        open(f, "w").write(txt.replace(old, model))
    print("wrote", new)
