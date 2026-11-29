import sys, pcbnew
b = pcbnew.LoadBoard(sys.argv[1])
shapes = [d for d in b.GetDrawings() if d.GetLayer() == pcbnew.B_Mask]
zones = [z for z in b.Zones() if z.IsOnLayer(pcbnew.B_Mask)]
print('B.Mask drawings', len(shapes), 'zones', len(zones))
def inside(pt, r):
    for s in shapes:
        # test the hole circle (4 points + centre) against the drawn shape's polygon
        poly = pcbnew.SHAPE_POLY_SET(); s.TransformShapeToPolygon(poly, pcbnew.B_Mask, 0, 10000, pcbnew.ERROR_INSIDE)
        if poly.Collide(pcbnew.VECTOR2I(pt.x, pt.y), int(r)): return True
    return False
holes = []
for t in b.GetTracks():
    if t.GetClass() == 'PCB_VIA': holes.append(('via', t.GetPosition(), t.GetDrill(), t.GetNetname()))
for fp in b.GetFootprints():
    for p in fp.Pads():
        if p.GetDrillSize().x > 0: holes.append((fp.GetReference()+'.'+p.GetNumber(), p.GetPosition(), p.GetDrillSize().x, p.GetNetname()))
bad = [h for h in holes if inside(h[1], h[2]/2)]
print('holes', len(holes), 'holes touching a B.Mask opening:', len(bad))
for h in bad[:40]: print(' ', h[0], h[3], round(h[1].x/1e6,2), round(h[1].y/1e6,2))
