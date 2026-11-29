"""kpython zoom.py board.kicad_pcb x0 y0 x1 y1 out.png [F|B]; then python3 zoom.py <same>  -> a close-up of one face: pads with net names,
tracks of every layer (F red, In2 purple, B blue, In1 green), vias, courtyards. Board frame (mm, +y back)."""
import sys, os, json, subprocess
pcb, x0, y0, x1, y1, out = sys.argv[1], *map(float, sys.argv[2:6]), sys.argv[6]
face = sys.argv[7] if len(sys.argv) > 7 else "F"
js = out + ".json"
try:
    import pcbnew
except ImportError:
    pcbnew = None
if pcbnew is not None:
    b = pcbnew.LoadBoard(pcb)
    CX, CY = 50.0, 50.0
    def BF(p): return pcbnew.ToMM(p.x) - CX, CY - pcbnew.ToMM(p.y)
    L = pcbnew.F_Cu if face == "F" else pcbnew.B_Cu
    d = {"pads": [], "tracks": [], "vias": [], "crt": []}
    for fp in b.GetFootprints():
        if (fp.GetLayer() == pcbnew.B_Cu) == (face == "B"):
            cy = fp.GetCourtyard(pcbnew.B_CrtYd if face == "B" else pcbnew.F_CrtYd)
            for i in range(cy.OutlineCount()):
                o = cy.Outline(i)
                d["crt"].append([BF(o.CPoint(k)) for k in range(o.PointCount())])
        for p in fp.Pads():
            if not p.IsOnLayer(L):
                continue
            poly = pcbnew.SHAPE_POLY_SET()
            p.TransformShapeToPolygon(poly, L, 0, pcbnew.FromMM(0.005), pcbnew.ERROR_INSIDE)
            if not poly.OutlineCount():
                continue
            o = poly.Outline(0)
            d["pads"].append([[BF(o.CPoint(i)) for i in range(o.PointCount())], BF(p.GetPosition()),
                              fp.GetReference() + "." + p.GetNumber(), p.GetNetname().lstrip("/")])
    for t in b.GetTracks():
        if t.GetClass() == "PCB_VIA":
            d["vias"].append([BF(t.GetPosition()), pcbnew.ToMM(t.GetWidth(pcbnew.F_Cu)), t.GetNetname().lstrip("/")])
        else:
            d["tracks"].append([BF(t.GetStart()), BF(t.GetEnd()), pcbnew.ToMM(t.GetWidth()), b.GetLayerName(t.GetLayer())])
    json.dump(d, open(js, "w"))
    sys.exit(0)                     # then: python3 zoom.py (same arguments) draws it
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MP, Circle
d = json.load(open(js))
fig, ax = plt.subplots(figsize=(14, 14 * (y1 - y0) / (x1 - x0)))
ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_aspect("equal")
cols = {"F.Cu": "#e74c3c", "In1.Cu": "#27ae60", "In2.Cu": "#8e44ad", "B.Cu": "#2980b9"}
for pts in d.get("crt", []):
    ax.add_patch(MP(pts, closed=True, fc="none", ec="#16a085", lw=0.6, ls="--"))
for pts, (x, y), name, n in d["pads"]:
    ax.add_patch(MP(pts, closed=True, fc="#f1c40f" if n == "GND" else "#bbb", ec="k", lw=0.3, alpha=0.7))
    if x0 < x < x1 and y0 < y < y1:
        ax.text(x, y, f"{name}\n{n[:10]}", fontsize=4.5, ha="center", va="center")
for a, c, w, ln in d["tracks"]:
    ax.plot([a[0], c[0]], [a[1], c[1]], color=cols.get(ln, "k"), lw=w * 72 * 14 / (x1 - x0), alpha=0.45,
            solid_capstyle="round")
for (x, y), w, n in d["vias"]:
    ax.add_patch(Circle((x, y), w / 2, fc="none", ec="k", lw=0.6))
    if x0 < x < x1 and y0 < y < y1:
        ax.text(x, y + 0.35, n[:8], fontsize=3.5, ha="center")
ax.grid(True, lw=0.2)
fig.savefig(out, dpi=110, bbox_inches="tight")
os.remove(js)
print("written", out)
