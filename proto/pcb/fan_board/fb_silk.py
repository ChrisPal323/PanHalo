"""Silk helpers copied from the head board job (head_board/silk.py, 28 Nov 2026); the board outline is set by the caller
(BOARD). Original header follows.
M-E01 r2 silkscreen (called after routing): hide part references (the plots and the README name the parts), keep
the footprints' own outlines and pin-1 marks, and place the labels the founder needs: every connector and its pin 1
or polarity, every test pad, ONE PACK ONLY, the board's name, revision and date. Each label is put at the nearest
spot (spiral search from its wanted place) where its real outline keeps 0.2 mm from pads, holes, the edge, slots
and other silk. Text 1.0 mm high, 0.15 mm stroke (JLC's minimum, TOOLING 5)."""
import math

import pcbnew
from shapely.geometry import Point, Polygon
from shapely.ops import unary_union

MM = pcbnew.FromMM
CX, CY = 50.0, 50.0
BOARD = Point(0, 0).buffer(24.5, 180)   # replaced by fb_finish with the real outline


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
    for t in b.GetTracks():
        if t.GetClass() == "PCB_VIA":
            g.append(Point(BF(t.GetPosition())).buffer(pcbnew.ToMM(t.GetWidth()) / 2 + 0.1))
    mask = pcbnew.F_Mask if side == "F" else pcbnew.B_Mask
    for d in b.GetDrawings():
        if d.GetLayer() == mask:                 # mask openings drawn on the board (the bare ring): copper shows there
            s = pcbnew.SHAPE_POLY_SET()
            d.TransformShapeToPolygon(s, mask, 0, MM(0.01), pcbnew.ERROR_OUTSIDE)
            q = poly_of(s)
            if q is not None:
                g.append(q.buffer(0.25))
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


MAX_D = 4.0   # a label further than this from its spot would point at the wrong part: it is dropped (logged)


def place_labels(b, labels):
    """labels: (text, x, y, side, rot) or (text, [(x, y), ...], None, side, rot). For each wanted spot and for
    rot and rot + 90 the nearest free spot (spiral search, at most MAX_D away) is found; the nearest one wins."""
    log = []
    obs = {"F": obstacles(b, "F"), "B": obstacles(b, "B")}
    board = BOARD.buffer(-0.5)
    for text, x0, y0, side, rot in labels:
        spots = x0 if isinstance(x0, list) else [(x0, y0)]
        t = pcbnew.PCB_TEXT(b)
        t.SetText(text)
        t.SetLayer(pcbnew.F_SilkS if side == "F" else pcbnew.B_SilkS)
        t.SetTextSize(pcbnew.VECTOR2I(MM(1.0), MM(1.0)))
        t.SetTextThickness(MM(0.15))
        if side == "B":
            t.SetMirrored(True)
        best = None
        for (sx, sy) in spots:
            for ang in (rot, rot + 90):
                t.SetTextAngleDegrees(ang)
                found = None
                for k in range(0, int(MAX_D / 0.25) + 1):
                    d = k * 0.25
                    if best is not None and d >= best[0]:
                        break
                    n = max(1, int(2 * math.pi * d / 0.25))
                    for j in range(n):
                        th = 2 * math.pi * j / n
                        x, y = sx + d * math.cos(th), sy + d * math.sin(th)
                        t.SetPosition(P(x, y))
                        q = text_poly(t)
                        if q is None or not board.contains(q) or q.intersects(obs[side]):
                            continue
                        found = (d, x, y, ang, q)
                        break
                    if found:
                        break
                if found and (best is None or found[0] < best[0]):
                    best = found
        if best is None:
            log.append(f"LABEL NOT PLACED (no free spot within {MAX_D} mm): '{text}' ({side}) near {spots[0]}")
            continue
        d, x, y, ang, q = best
        t.SetTextAngleDegrees(ang)
        t.SetPosition(P(x, y))
        b.Add(t)
        obs[side] = obs[side].union(q.buffer(0.25))
        log.append(f"label '{text}' ({side}) at ({x:.2f}, {y:.2f}) rot {ang}, {d:.2f} from its wanted place")
    return log


def run(b, extra_labels):
    for fp in b.GetFootprints():
        fp.Reference().SetVisible(False)
        fp.Value().SetVisible(False)
    return place_labels(b, extra_labels)
