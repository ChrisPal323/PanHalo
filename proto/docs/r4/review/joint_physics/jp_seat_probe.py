"""Probe: why the seat contact of the 20 deg blocks measures 43 mm2 (not 53). Faces at z 5.30 of hub blocks and drum feet."""
import os, sys
from math import atan2, degrees
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "cad", "p1")))
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "joint")))
import r4_joint_mock as M
hub, base, blk, _ = M.build_hub_r4()
drum, _, joint, bosses = M.build_drum_r4(with_cols=False)
def faces_at(shape, z, tag):
    for f in shape.Faces():
        bb = f.BoundingBox()
        if abs(bb.zmin - z) < 1e-3 and abs(bb.zmax - z) < 1e-3:
            angs = [degrees(atan2(v.toTuple()[1], v.toTuple()[0])) % 360 for v in f.Vertices()]
            rs = [(v.toTuple()[0] ** 2 + v.toTuple()[1] ** 2) ** 0.5 for v in f.Vertices()]
            print("  %s face z %.2f area %.2f mm2, angles %.1f..%.1f, r %.2f..%.2f" % (tag, z, f.Area(), min(angs), max(angs), min(rs), max(rs)))
for i, b in enumerate(blk.Solids()):
    faces_at(b, 5.3, "hub block %d lug underside" % i)
faces_at(joint, 5.3, "drum foot top")
from lib import ring
import cadquery as cq
print("angular extent of each hub block (vertices of a slice r 55.5-57.5) and of each drum web:")
for z0, z1 in ((5.32, 5.6), (6.5, 7.0), (7.9, 8.2)):
    sl = ring(55.5, 57.5, z0, z1)
    for i, b in enumerate(blk.Solids()):
        c = b.intersect(sl)
        angs = sorted(degrees(atan2(v.toTuple()[1], v.toTuple()[0])) % 360 for v in c.Vertices())
        print("  z %.2f-%.2f block %d: %.2f .. %.2f deg" % (z0, z1, i, angs[0], angs[-1]))
for z0, z1 in ((5.4, 5.6), (7.0, 7.5)):
    sl = ring(55.5, 57.5, z0, z1)
    c = joint.intersect(sl)
    for s in c.Solids():
        angs = sorted(degrees(atan2(v.toTuple()[1], v.toTuple()[0])) % 360 for v in s.Vertices())
        if angs[-1] - angs[0] < 20:
            print("  z %.1f-%.1f drum piece %.2f .. %.2f deg" % (z0, z1, angs[0], angs[-1]))
# contact areas by a finite overlap (OCC booleans on exactly touching faces return 0 or partial volumes; see jp_geom.out 1-2)
from lib import compound, common_volume
from cadquery import Vector as V
from math import radians
feat = compound([joint, bosses])
for dphi in (1.0,):
    vols = [common_volume(feat.rotate(V(0, 0, 0), V(0, 0, 1), -dphi), b) for b in blk.Solids()]
    print("stop contact by a %.1f deg overlap: volumes %s -> areas %s mm2 (arc at r 56.5)" % (
        dphi, [round(v, 2) for v in vols], [round(v / (radians(dphi) * 56.5), 1) for v in vols]))
for dz in (0.2,):
    vols = [common_volume(feat.translate(V(0, 0, dz)), b) for b in blk.Solids()]
    print("seat contact by a %.1f mm overlap: areas %s mm2" % (dz, [round(v / dz, 1) for v in vols]))
