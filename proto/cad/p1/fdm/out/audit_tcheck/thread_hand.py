"""T-check: which way the printed hub thread winds (measured on the assembled hub BREP): crest angle at two heights."""
import sys, math
import cadquery as cq
import numpy as np
B = '/home/user/PanHalo/proto/cad/p1/fdm/out/brep/'
hub = cq.importers.importBrep(B + 'M-H01_hub.brep').val()
def crest(z):
    sec = hub.intersect(cq.Solid.makeBox(200, 200, 0.001, cq.Vector(-100, -100, z)))
    pts = []
    for e in sec.Edges():
        for t in np.linspace(0, 1, 60):
            p = e.positionAt(t); r = math.hypot(p.x, p.y)
            if 42.5 < r < 44.5: pts.append((math.degrees(math.atan2(p.y, p.x)) % 360, r))
    pts.sort()
    rmax = max(r for a, r in pts)
    near = [a for a, r in pts if r > rmax - 0.02]
    # circular mean of crest angles
    m = math.degrees(math.atan2(sum(math.sin(math.radians(a)) for a in near), sum(math.cos(math.radians(a)) for a in near))) % 360
    return rmax, m, len(near)
for z in (-4.0, -3.75, -3.5):
    print('z', z, 'crest r %.2f at %.1f deg (%d pts)' % crest(z))
