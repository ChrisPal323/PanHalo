"""A-pla audit: every declared press fit, measured on the assembled solids in fdm/out/brep.
For each pair: the overlap pieces (count, volume, extent in r / tangential / z, place), and the material of the RECEIVING part
behind each piece along the radial line through the piece's centre (wall thickness), and the material of the PRESSED part behind it.
Run from proto/cad/p1:  bash -c "ulimit -v 4500000; timeout 900 python3 fdm/out/audit_pla/press.py"
"""
import math, os, sys
sys.path.insert(0, os.getcwd())
import cadquery as cq

B = "fdm/out/brep/"
PAIRS = [  # (pressed part, receiving part)
    ("M-F02_pilot-sleeve", "M-FW01_lower-drum"),
    ("M-F05_screw-caps", "M-FW01_lower-drum"),
    ("M-F04_plunger-plugs", "M-FW01_lower-drum"),
    ("M-T02_hat", "M-T01_drum-top"),
    ("M-FW02b_fan-shroud", "M-FW02_fan-wheel"),
    ("M-C11_top-grid", "M-C10_filter-frame"),
    ("M-G08_window-segment", "M-G02_head-cap"),
    ("M-G07_usb-plug", "M-G02_head-cap"),
    ("M-G03b_button-keeper", "M-G02_head-cap"),
    ("M-G09_latch-bolt", "M-G01_head-base"),
]


def load(n):
    return cq.Shape.importBrep(B + n + ".brep")


def chord(shape, p, d, L=12.0):
    """Material of shape along the line p + t d, t in [-L, L]: list of (t0, t1) intervals."""
    a = cq.Vector(p[0] - d[0] * L, p[1] - d[1] * L, p[2] - d[2] * L)
    w = 0.02
    # thin square bar along the line
    import OCP
    e = cq.Solid.makeBox(2 * L, w, w).translate(cq.Vector(-L, -w / 2, -w / 2))
    ang = math.degrees(math.atan2(d[1], d[0]))
    e = e.rotate(cq.Vector(0, 0, 0), cq.Vector(0, 0, 1), ang).translate(cq.Vector(*p))
    c = shape.intersect(e)
    out = []
    for s in c.Solids():
        bb = s.BoundingBox()
        # project the box corners on d
        ts = []
        for x in (bb.xmin, bb.xmax):
            for y in (bb.ymin, bb.ymax):
                ts.append((x - p[0]) * d[0] + (y - p[1]) * d[1])
        out.append((round(min(ts), 2), round(max(ts), 2)))
    return sorted(out)


cache = {}
for pa, pb in PAIRS:
    A = cache.setdefault(pa, load(pa)); Bs = cache.setdefault(pb, load(pb))
    c = A.intersect(Bs)
    sols = c.Solids()
    print("\n== %s x %s: %d pieces, %.3f mm3" % (pa, pb, len(sols), c.Volume()))
    for i, s in enumerate(sols[:14]):
        cg = s.Center(); bb = s.BoundingBox()
        r = math.hypot(cg.x, cg.y); ang = math.degrees(math.atan2(cg.y, cg.x)) % 360
        # extents: radial and tangential from the box corners
        ur = (cg.x / r, cg.y / r) if r > 1e-6 else (1, 0)
        ut = (-ur[1], ur[0])
        rs, ts = [], []
        for x in (bb.xmin, bb.xmax):
            for y in (bb.ymin, bb.ymax):
                rs.append(x * ur[0] + y * ur[1]); ts.append(x * ut[0] + y * ut[1])
        line = "  %2d vol %.4f  r %.2f ang %.1f z %.2f | box dr %.2f dt %.2f dz %.2f (z %.2f..%.2f)" % (
            i, s.Volume(), r, ang, cg.z, max(rs) - min(rs), max(ts) - min(ts), bb.zlen, bb.zmin, bb.zmax)
        print(line)
        if i < 3:
            p = (cg.x, cg.y, cg.z)
            for nm, sh in ((pb, Bs), (pa, A)):
                try:
                    print("       %-24s radial %s" % (nm[:24], chord(sh, p, (ur[0], ur[1], 0))))
                    print("       %-24s tangent %s" % (nm[:24], chord(sh, p, (ut[0], ut[1], 0))))
                except Exception as ex:
                    print("       chord failed", ex)
    sys.stdout.flush()
