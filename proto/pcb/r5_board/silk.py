"""Board 20 silkscreen, copied from head_board/silk.py (only the centre and the outline changed)
 (called after routing): hide part references (the plots and the README name the parts), keep
the footprints' own outlines and pin-1 marks, and place the labels the founder needs: every connector and its pin 1
or polarity, every test pad, ONE PACK ONLY, the board's name, revision and date. Each label is put at the nearest
spot (spiral search from its wanted place) where its real outline keeps 0.2 mm from pads, holes, the edge, slots
and other silk. Text 1.0 mm high, 0.15 mm stroke (JLC's minimum, TOOLING 5)."""
import math

import pcbnew
import shapely
from shapely.affinity import translate
from shapely.geometry import Point, Polygon
from shapely.ops import unary_union

MM = pcbnew.FromMM
CX, CY = 100.0, 100.0


def P(x, y):
    return pcbnew.VECTOR2I(MM(CX + x), MM(CY - y))


def BF(p):
    return pcbnew.ToMM(p.x) - CX, CY - pcbnew.ToMM(p.y)


def poly_of(shape_set):
    out = []
    for i in range(shape_set.OutlineCount()):
        o = shape_set.Outline(i)
        pts = [BF(o.CPoint(k)) for k in range(o.PointCount())]
        if len(pts) >= 3:
            out.append(Polygon(pts).buffer(0))
    return unary_union(out) if out else None


def obstacles(b, side):
    cu = pcbnew.F_Cu if side == "F" else pcbnew.B_Cu
    silk = pcbnew.F_SilkS if side == "F" else pcbnew.B_SilkS
    g = []
    for fp in b.GetFootprints():
        for p in fp.Pads():
            if p.IsOnLayer(cu) or p.GetAttribute() in (pcbnew.PAD_ATTRIB_PTH, pcbnew.PAD_ATTRIB_NPTH):
                s = pcbnew.SHAPE_POLY_SET()
                p.TransformShapeToPolygon(s, cu, 0, MM(0.01), pcbnew.ERROR_OUTSIDE)
                q = poly_of(s)
                if q is not None:
                    g.append(q.buffer(0.25))
        for it in fp.GraphicalItems():
            if it.GetLayer() == silk and it.IsVisible() if hasattr(it, "IsVisible") else it.GetLayer() == silk:
                s = pcbnew.SHAPE_POLY_SET()
                it.TransformShapeToPolygon(s, silk, 0, MM(0.01), pcbnew.ERROR_OUTSIDE)
                q = poly_of(s)
                if q is not None:
                    g.append(q.buffer(0.2))
    for fp in b.GetFootprints():          # part bodies: a label under a body cannot be read after assembly
        if (fp.GetLayer() == pcbnew.B_Cu) != (side == "B") or fp.GetReference().startswith(("TP", "H")):
            continue
        cy = fp.GetCourtyard(pcbnew.B_CrtYd if side == "B" else pcbnew.F_CrtYd)
        q = poly_of(cy) if cy.OutlineCount() else None
        if q is not None:
            g.append(q.buffer(0.05))
    for t in b.GetTracks():
        if t.GetClass() == "PCB_VIA":
            g.append(Point(BF(t.GetPosition())).buffer(pcbnew.ToMM(t.GetWidth(pcbnew.F_Cu)) / 2 + 0.05))
    for d in b.GetDrawings():
        if d.GetLayer() == pcbnew.Edge_Cuts:
            s = pcbnew.SHAPE_POLY_SET()
            d.TransformShapeToPolygon(s, pcbnew.Edge_Cuts, 0, MM(0.01), pcbnew.ERROR_OUTSIDE)
            q = poly_of(s)
            if q is not None:
                g.append(q.buffer(0.4))
    return unary_union(g)


def text_poly(t):
    s = pcbnew.SHAPE_POLY_SET()
    t.TransformShapeToPolygon(s, t.GetLayer(), 0, MM(0.01), pcbnew.ERROR_OUTSIDE)
    return poly_of(s)


def place_labels(b, labels):
    """labels: (text, x, y, side, rot). Returns log lines."""
    log = []
    global spots
    spots = []            # outlines of the placed labels, stitching keeps clear of them
    obs = {"F": obstacles(b, "F"), "B": obstacles(b, "B")}
    from build_board import SHAPE
    board = SHAPE.buffer(-0.5)
    for text, x0, y0, side, rot, size, *how in labels:
        t = pcbnew.PCB_TEXT(b)
        t.SetText(text)
        t.SetLayer(pcbnew.F_SilkS if side == "F" else pcbnew.B_SilkS)
        t.SetTextSize(pcbnew.VECTOR2I(MM(size), MM(size)))
        t.SetTextThickness(MM(0.15 * size))
        t.SetTextAngleDegrees(rot)
        if side == "B":
            t.SetMirrored(True)
        placed = False
        t.SetPosition(P(0, 0))
        q0 = text_poly(t)
        shapely.prepare(obs[side])
        if "exact" in how:                # polarity and pin-1 marks: never moved, DRC still checks them
            t.SetPosition(P(x0, y0))
            b.Add(t)
            q = translate(q0, x0, y0)
            spots.append(q)
            obs[side] = obs[side].union(q.buffer(0.35))
            log.append(f"label '{text}' ({side}) at ({x0:.2f}, {y0:.2f}), 0.00 from its wanted place")
            continue
        for k in range(0, 7 if "ref" in how else 100):
            d = k * 0.25
            n = max(1, int(2 * math.pi * d / 0.25))
            for j in range(n):
                th = 2 * math.pi * j / n
                x, y = x0 + d * math.cos(th), y0 + d * math.sin(th)
                q = translate(q0, x, y)
                if q.intersects(obs[side]) or not board.contains(q):
                    continue
                t.SetPosition(P(x, y))
                spots.append(q)
                b.Add(t)
                obs[side] = obs[side].union(q.buffer(0.35))
                log.append(f"label '{text}' ({side}) at ({x:.2f}, {y:.2f}), {d:.2f} from its wanted place")
                placed = True
                break
            if placed:
                break
        if not placed:
            log.append(f"part name '{text}' left out: no room beside its part" if "ref" in how else f"LABEL NOT PLACED: '{text}' ({side}) near ({x0}, {y0})")
    return log


def run(b, extra_labels):
    for fp in b.GetFootprints():
        fp.Reference().SetVisible(False)
        fp.Value().SetVisible(False)
    return place_labels(b, extra_labels)


TP = {"TP1": "3V3", "TP2": "GND", "TP3": "VBAT", "TP4": "VBUS", "TP5": "BOOT", "TP6": "EN", "TP7": "SDA", "TP8": "SCL", "TP9": "OFF",
      "TP10": "FG", "TP11": "WAKE", "TP12": "GND"}


def labels():
    import placement as PL
    o = [("-", 6.0, 38.1, "F", 0, 1.2, "exact"), ("MID", -6.8, 34.25, "F", 0, 1.0, "exact"), ("+", 13.3, 36.3, "F", 0, 1.4, "exact"),
         ("-", 5.9, 34.2, "B", 0, 1.8, "exact"), ("MID", -6.8, 34.4, "B", 0, 1.2, "exact"), ("+", 11.0, 34.0, "B", 0, 1.8, "exact"),
         ("7.4 V: solder -, then MID, then +", 0, 22.0, "B", 0, 1.2), ("MID = plus of cell 1 and minus of cell 2", 0, 5.4, "B", 0, 1.2),
         ("1", -11.8, 21.5, "F", 0, 1.0, "exact"), ("MOTOR", -9.9, 34.6, "F", 0, 1.0),
         ("PanHalo R5 board 20 rev 4", 12.0, -6.5, "F", 0, 1.2), ("2027-01-02", 12.0, -8.6, "F", 0, 1.0),
         ("PanHalo R5 board 20 rev 4", 0, -26.0, "B", 0, 1.2), ("THIS SIDE TO THE CELLS", 0, -23.5, "B", 0, 1.2),
         ("CELL SENSORS", 0, -10.2, "F", 0, 1.0), ("LOAD: BOOT to GND, tap EN", -6.7, -5.1, "F", 0, 1.0)]
    for r, t in TP.items():
        x, y, _ = PL.P[r]
        o.append((t, x, y - 1.75, "F", 0, 1.0))
    for r, dx, dy in (("U1", 1.2, -2.5), ("U2", -3.0, -1.6), ("U3", -4.2, 3.4), ("U4", 0.5, 2.4), ("U5", 0, 9.8), ("U6", -4.8, 4.0), ("F1", 2.2, 0),
                      ("Q1", 0, -3.0), ("Q2", -3.0, -0.6), ("Q3", -3.0, 0), ("Q4", 0, 2.6), ("Q5", 0, -2.6), ("Q6", 3.2, 0), ("Q7", -2.9, -0.8), ("Q8", -3.0, 0.4),
                      ("D1", 0, -2.1), ("D2", 2.8, 0), ("L1", 3.0, 0.8), ("L2", 0, -2.5), ("L3", 3.4, 0)):
        x, y, _ = PL.P[r]
        o.append((r, x + dx, y + dy, "F", 0, 1.0, "ref"))
    return o


def finish(pcb, first_log):
    """footprint silk that DRC finds over pads, over other silk or at the edge goes to the Fab layer"""
    import json
    import os
    import subprocess
    here = os.path.dirname(os.path.abspath(__file__))
    b = pcbnew.LoadBoard(pcb)
    log = list(first_log)
    for rnd in range(4):
        out = os.path.join(here, "reports", "drc_silk.json")
        subprocess.run(["kicad-cli", "pcb", "drc", "--format", "json", "--severity-all", "-o", out, pcb], capture_output=True)
        d = json.load(open(out))
        os.remove(out)
        b = pcbnew.LoadBoard(pcb)
        n = 0
        for v in d["violations"]:
            if not v["type"].startswith("silk"):
                continue
            for it in v["items"]:
                q = b.GetItem(pcbnew.KIID(it["uuid"]))
                if q is None or q.GetLayer() not in (pcbnew.F_SilkS, pcbnew.B_SilkS) or q.GetParentFootprint() is None:
                    continue
                q.SetLayer(pcbnew.F_Fab)
                n += 1
                log.append(f"round {rnd}: silk of {q.GetParentFootprint().GetReference()} moved to Fab ({v['type']})")
        pcbnew.SaveBoard(pcb, b)
        if not n:
            break
    open(os.path.join(here, "reports", "silk_log.txt"), "w").write("\n".join(log) + "\n")
    print("\n".join(l for l in log if "NOT PLACED" in l or "moved" in l or float((l.split("), ")[-1].split(" ") or ["0"])[0] if "from its" in l else 0) > 1.2))
