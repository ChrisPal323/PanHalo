"""T-check: measure on the assembled BREPs what the BUILD_PROTO steps claim (hole counts, thread hand, lock alignment)."""
import sys, math, collections
sys.path.insert(0, '/home/user/PanHalo/proto/cad/p1')
import cadquery as cq
B = '/home/user/PanHalo/proto/cad/p1/fdm/out/brep/'
def load(n):
    w = cq.importers.importBrep(B + n + '.brep')
    return w.val() if hasattr(w, 'val') else w

def cyls(shape, rmin, rmax, inner=None):
    out = []
    for f in shape.Faces():
        if f.geomType() != 'CYLINDER': continue
        from OCP.BRepAdaptor import BRepAdaptor_Surface
        s = BRepAdaptor_Surface(f.wrapped).Cylinder()
        r = s.Radius()
        if not (rmin - 1e-3 <= r <= rmax + 1e-3): continue
        ax = s.Axis(); loc = ax.Location(); d = ax.Direction()
        bb = f.BoundingBox()
        if abs(abs(d.Z()) - 1) > 1e-3: continue
        out.append((round(r, 3), round(loc.X(), 2), round(loc.Y(), 2), round(bb.zmin, 2), round(bb.zmax, 2)))
    # merge faces of one hole (same axis, radius)
    g = collections.defaultdict(list)
    for r, x, y, z0, z1 in out: g[(r, round(x, 1), round(y, 1))].append((z0, z1))
    return {k: (min(a for a, b in v), max(b for a, b in v)) for k, v in g.items()}

def show(name, shape, rmin, rmax, label):
    c = cyls(shape, rmin, rmax)
    print(f'{name} {label}: {len(c)} axes')
    for (r, x, y), (z0, z1) in sorted(c.items(), key=lambda kv: math.atan2(kv[0][2], kv[0][1])):
        print(f'   d {2*r:.2f} at r {math.hypot(x,y):6.2f} ang {math.degrees(math.atan2(y,x))%360:6.1f}  z {z0:.2f}..{z1:.2f}')

which = sys.argv[1:]
if 'top' in which:
    t = load('M-T01_drum-top'); show('drum top', t, 2.0, 2.1, 'insert holes dia 4.1')
    h = load('M-T02_hat'); show('hat', h, 1.3, 1.36, 'self-cut M3 dia 2.7'); show('hat', h, 1.2, 1.26, 'M2 pass dia 2.5')
if 'head' in which:
    g = load('M-G01_head-base'); show('head base', g, 1.6, 1.7, 'M2 insert dia 3.3'); show('head base', g, 1.7, 1.8, 'M3 pass dia 3.5')
if 'drum' in which:
    d = load('M-FW01_lower-drum'); show('lower drum', d, 1.75, 1.85, 'plunger dia 3.6'); show('lower drum', d, 1.7, 1.76, 'pass 3.5'); show('lower drum', d, 3.45, 3.55, 'pocket 7.0')
if 'lock' in which:
    n = load('M-H02_clamp-nut'); show('nut', n, 1.3, 1.4, 'lock hole 2.7')
if 'block' in which:
    b = load('M-X10_practice-block'); show('block', b, 0.8, 2.1, 'all holes')
