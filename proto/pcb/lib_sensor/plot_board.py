#!/usr/bin/env python3
"""Close-up picture of a sensor board for checking by eye (not a release file).

    kpython plot_board.py <board.kicad_pcb> <out.png> <ox> <oy> [x0 y0 x1 y1]      (dumps <out.png>.json)
    python3 plot_board.py <board.kicad_pcb> <out.png> <ox> <oy> [x0 y0 x1 y1]      (draws it)

(ox, oy): the KiCad page point taken as the board frame's origin (board x = page x - ox, board y = oy - page y).
Draws the outline, the filled pours of both faces (pale), pads (top dark red, bottom dark blue), tracks, vias, holes
and the silkscreen text outlines, in the board frame."""
import json
import os
import sys

pcb, out, ox, oy = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
win = [float(v) for v in sys.argv[5:9]] if len(sys.argv) >= 9 else None
js = out + ".json"
try:
    import pcbnew
except ImportError:
    pcbnew = None

if pcbnew is not None:
    b = pcbnew.LoadBoard(pcb)
    T = lambda x, y: (round(pcbnew.ToMM(x) - ox, 4), round(oy - pcbnew.ToMM(y), 4))

    def polys(sps):
        res = []
        for i in range(sps.OutlineCount()):
            o = sps.Outline(i)
            res.append([T(o.CPoint(k).x, o.CPoint(k).y) for k in range(o.PointCount())])
        return res

    d = {"edge": [], "zones": [], "pads": [], "tracks": [], "vias": [], "text": [], "holes": []}
    for s in b.GetDrawings():
        if s.GetLayer() == pcbnew.Edge_Cuts:
            sp = pcbnew.SHAPE_POLY_SET()
            s.TransformShapeToPolygon(sp, pcbnew.Edge_Cuts, 0, pcbnew.FromMM(0.005), pcbnew.ERROR_INSIDE)
            d["edge"] += polys(sp)
        elif s.GetLayer() in (pcbnew.F_SilkS, pcbnew.B_SilkS):
            sp = pcbnew.SHAPE_POLY_SET()
            s.TransformShapeToPolygon(sp, s.GetLayer(), 0, pcbnew.FromMM(0.01), pcbnew.ERROR_INSIDE)
            d["text"] += [("F" if s.GetLayer() == pcbnew.F_SilkS else "B", p) for p in polys(sp)]
    for z in b.Zones():
        for lay, nm in ((pcbnew.F_Cu, "F"), (pcbnew.B_Cu, "B")):
            if z.IsOnLayer(lay) and z.HasFilledPolysForLayer(lay):
                d["zones"] += [(nm, p) for p in polys(z.GetFilledPolysList(lay))]
    for fp in b.GetFootprints():
        for p in fp.Pads():
            for lay, nm in ((pcbnew.F_Cu, "F"), (pcbnew.B_Cu, "B")):
                if p.IsOnLayer(lay):
                    sp = p.GetEffectivePolygon(lay, pcbnew.ERROR_INSIDE)
                    d["pads"] += [(nm, fp.GetReference() + "." + p.GetNumber(), p.GetNetname(), q) for q in polys(sp)]
            if p.HasHole():
                d["holes"].append(T(p.GetPosition().x, p.GetPosition().y) + (pcbnew.ToMM(p.GetDrillSize().x) / 2,))
    for t in b.GetTracks():
        if t.GetClass() == "PCB_VIA":
            d["vias"].append(T(t.GetPosition().x, t.GetPosition().y) + (pcbnew.ToMM(t.GetWidth(pcbnew.F_Cu)) / 2,
                                                                         pcbnew.ToMM(t.GetDrill()) / 2))
        else:
            d["tracks"].append(("F" if t.GetLayer() == pcbnew.F_Cu else "B", T(t.GetStart().x, t.GetStart().y),
                                T(t.GetEnd().x, t.GetEnd().y), pcbnew.ToMM(t.GetWidth()), t.GetNetname()))
    json.dump(d, open(js, "w"))
    print("dumped", js)
else:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, Polygon
    d = json.load(open(js))
    fig, axs = plt.subplots(1, 2, figsize=(16, 8))
    for ax, face in zip(axs, ("F", "B")):
        ax.set_aspect("equal")
        ax.set_title({"F": "top face (parts)", "B": "underside (seen from above)"}[face])
        for p in d["edge"]:
            ax.add_patch(Polygon(p, fill=False, ec="k", lw=0.8))
        for f, p in d["zones"]:
            if f == face:
                ax.add_patch(Polygon(p, fc="#f3d9a6" if f == "F" else "#c9dcf2", ec="none"))
        for f, ref, net, p in d["pads"]:
            if f == face:
                ax.add_patch(Polygon(p, fc="#a03030" if f == "F" else "#203080", ec="none", alpha=0.9))
                cx = sum(q[0] for q in p) / len(p)
                cy = sum(q[1] for q in p) / len(p)
                ax.text(cx, cy, ref + "\n" + net.lstrip("/"), fontsize=4, ha="center", va="center", color="w")
        for f, a, c, w, net in d["tracks"]:
            col = "#d04040" if f == "F" else "#3060d0"
            ax.plot([a[0], c[0]], [a[1], c[1]], color=col, lw=w * 18, alpha=0.9 if f == face else 0.25,
                    solid_capstyle="round")
        for x, y, r, dr in d["vias"]:
            ax.add_patch(Circle((x, y), r, fc="#606060"))
            ax.add_patch(Circle((x, y), dr, fc="w"))
        for x, y, r in d["holes"]:
            ax.add_patch(Circle((x, y), r, fc="w", ec="k", lw=0.3))
        for f, p in d["text"]:
            if f == face:
                ax.add_patch(Polygon(p, fc="#208020", ec="none", alpha=0.8))
        xs = [q[0] for p in d["edge"] for q in p]
        ys = [q[1] for p in d["edge"] for q in p]
        if win:
            ax.set_xlim(win[0], win[2]); ax.set_ylim(win[1], win[3])
        else:
            ax.set_xlim(min(xs) - 0.5, max(xs) + 0.5); ax.set_ylim(min(ys) - 0.5, max(ys) + 0.5)
        ax.grid(True, lw=0.2)
    fig.tight_layout()
    fig.savefig(out, dpi=150)
    print("wrote", out)
