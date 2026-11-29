"""Power board M-E02 revision C: silkscreen (called by make_board.py after the copper stage).

Every footprint's reference text is hidden (the fabrication layer keeps them for the assembly drawing); instead the
board carries plain labels: each connector's name and its pins, the test pads' numbers (README table), the board's
name, revision and date (top and bottom). Text 1.0 mm high, 0.15 mm stroke (JLC minimum, TOOLING section 5).
"""
import pcbnew

MM = pcbnew.FromMM
FS, BS = pcbnew.F_SilkS, pcbnew.B_SilkS

LABELS_TOP = [
    # (text, x, y, rotation, justify): preferred spots; place_text() moves a label to the nearest free spot
    ("CABLE", 0.5, 17.1, 0, None), ("1", 15.8, 17.1, 0, None),
    ("TSTAT", -8.3, -12.6, 0, None),
    ("MOTOR", 9.4, -14.0, 90, None), ("U", -0.43, -12.4, 0, None), ("V", 3.07, -12.4, 0, None),
    ("W", 6.57, -12.4, 0, None),
    ("BLOWER", -15.0, -4.6, 0, None), ("+12", -12.4, 6.0, 0, None), ("G", -12.4, 3.46, 0, None),
    ("T", -12.4, 0.92, 0, None), ("P", -12.4, -1.62, 0, None),
    ("ESC", -15.6, 18.3, 0, None), ("S", -11.48, 20.6, 0, None), ("G", -6.40, 20.6, 0, None),
    ("HALL", 22.0, -5.6, 90, None),
    ("3V", 15.9, -7.6, 0, None), ("G", 17.9, -7.6, 0, None), ("O", 19.9, -7.6, 0, None),
    ("PROBE", -20.4, -2.8, 0, None),
    ("M-E02 C", -7.0, 21.4, 0, None),
]
LABELS_BOTTOM = [
    # on the bottom over the boost's plate island (no parts there): the board's name, revision and date
    ("PanHalo P1", 16.0, 6.8, 0),
    ("power board M-E02", 16.8, 4.8, 0),
    ("rev C 2026-11-28", 16.6, 2.8, 0),
    ("PLATE SIDE", 13.5, -18.5, 0),
]


def add_text(b, page, s, x, y, layer, rot=0, size=1.0, thick=0.15, justify=None):
    t = pcbnew.PCB_TEXT(b)
    t.SetText(s)
    t.SetPosition(page(x, y))
    t.SetLayer(layer)
    t.SetTextSize(pcbnew.VECTOR2I(MM(size), MM(size)))
    t.SetTextThickness(MM(thick))
    t.SetTextAngleDegrees(rot)
    if layer == BS:
        t.SetMirrored(True)
    b.Add(t)
    return t


def _poly_of_box(bb, cad):
    from shapely.geometry import box
    (x0, y0), (x1, y1) = cad(pcbnew.VECTOR2I(bb.GetLeft(), bb.GetBottom())), cad(pcbnew.VECTOR2I(bb.GetRight(), bb.GetTop()))
    return box(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))


def _shape_of(item, layer, cad):
    """The item's real outline on the layer (stroke font, line widths) as a shapely geometry, CAD frame."""
    from shapely.geometry import Polygon
    from shapely.ops import unary_union
    sh = pcbnew.SHAPE_POLY_SET()
    item.TransformShapeToPolygon(sh, layer, 0, pcbnew.FromMM(0.005), pcbnew.ERROR_INSIDE)
    polys = []
    for i in range(sh.OutlineCount()):
        ol = sh.Outline(i)
        pts = [cad(ol.CPoint(k)) for k in range(ol.PointCount())]
        if len(pts) < 3:
            continue
        holes = []
        for h in range(sh.HoleCount(i)):
            hl = sh.Hole(i, h)
            hp = [cad(hl.CPoint(k)) for k in range(hl.PointCount())]
            if len(hp) >= 3:
                holes.append(hp)
        polys.append(Polygon(pts, holes).buffer(0))
    return unary_union(polys) if polys else None


def obstacles(b, cad, layer):
    """Exposed copper (pads) on the side, the footprints' own silkscreen, as shapely shapes in the CAD frame."""
    from shapely.geometry import LineString
    cu = pcbnew.F_Cu if layer == FS else pcbnew.B_Cu
    out = []
    for fp in b.GetFootprints():
        for p in fp.Pads():
            if p.IsOnLayer(cu):
                out.append(_poly_of_box(p.GetBoundingBox(), cad).buffer(0.12))
        for g in fp.GraphicalItems():
            if g.GetLayer() != layer or not isinstance(g, pcbnew.PCB_SHAPE):
                continue
            g_shape = _shape_of(g, layer, cad)
            if g_shape is not None:
                out.append(g_shape.buffer(0.05))
    return out


def place_text(b, page, cad, s, x, y, layer, rot, obs, inside, log, size=1.0, reach=4.0, alts=()):
    """Put a label at (x, y) or, if it would touch exposed copper, other silkscreen or come within 0.4 mm of the
    outline, at the nearest free spot (spiral search, 0.2 mm steps, up to `reach` mm away)."""
    import math
    from shapely.ops import unary_union
    t = add_text(b, page, s, x, y, layer, rot, size)
    blocked = unary_union(obs) if obs else None
    ring = [(0.0, 0.0)]
    r = 0.2
    while r <= reach + 1e-9:
        n = max(8, int(2 * math.pi * r / 0.2))
        ring += [(r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n)) for k in range(n)]
        r += 0.2
    cands = [(dx, dy) for dx, dy in ring]
    for ax, ay in alts:                       # other preferred spots, each with its own small search
        cands += [(ax - x + dx, ay - y + dy) for dx, dy in ring]
    for dx, dy in cands:
        t.SetPosition(page(x + dx, y + dy))
        box = _shape_of(t, layer, cad).envelope
        if (inside is None or inside.contains(box)) and (blocked is None or not blocked.intersects(box)):
            obs.append(box.buffer(0.08))
            if dx or dy:
                log.append(f"{s!r}: moved {math.hypot(dx, dy):.1f} mm to ({x + dx:.2f}, {y + dy:.2f})")
            return t
    t.SetPosition(page(x, y))
    log.append(f"{s!r}: NO FREE SPOT within {reach} mm, left at ({x}, {y})")
    obs.append(_shape_of(t, layer, cad).envelope.buffer(0.08))
    return t


def run(bb, page, cad, pad_xy, here, inside_top=None, inside_bottom=None):
    """inside_*: shapely area the labels must stay inside (board outline inset 0.4 mm, minus the slot and the
    screw-head areas), passed by make_board.py."""
    import os
    b = bb.board
    for fp in b.GetFootprints():
        fp.Reference().SetVisible(False)
        fp.Value().SetVisible(False)
    log = []
    obs_t, obs_b = obstacles(b, cad, FS), obstacles(b, cad, BS)
    # test pads first (their numbers must sit right beside them), then the connector pin labels, then names
    for fp in sorted(b.GetFootprints(), key=lambda f: f.GetReference()):
        ref = fp.GetReference()
        if ref.startswith("TP"):
            x, y = cad(fp.GetPosition())
            # beside the pad: right, above, below or left, whichever is free first
            place_text(b, page, cad, ref[2:], x + 1.25, y, FS, 0, obs_t, inside_top, log, reach=0.5,
                       alts=((x, y + 1.4), (x, y - 1.4), (x - 1.25, y)))
    for s, x, y, rot, _j in LABELS_TOP:
        place_text(b, page, cad, s, x, y, FS, rot, obs_t, inside_top, log, reach=3.0 if len(s) > 2 else 1.5)
    for s, x, y, rot in LABELS_BOTTOM:
        place_text(b, page, cad, s, x, y, BS, rot, obs_b, inside_bottom, log)
    open(os.path.join(here, "reports", "silk.txt"), "w").write("\n".join(log) + "\n")
    print(f"silkscreen: {len(log)} labels moved or not placed (reports/silk.txt)")
