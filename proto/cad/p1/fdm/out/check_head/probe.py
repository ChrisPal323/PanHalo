import os, sys
sys.path.insert(0, os.getcwd())
import cadquery as cq
from cadquery import Vector as V
from lib import box
O, Z = V(0,0,0), V(0,0,1)
b = cq.Shape.importBrep("fdm/out/brep/M-G01_head-base.brep")
c = cq.Shape.importBrep("fdm/out/brep/M-G02_head-cap.brep")
for a in (25.0, 30.0, 31.5, 33.0, 36.0, 40.0):
    p = b.rotate(O, Z, -a).intersect(box(38.18, 38.22, -0.02, 0.02, 36.0, 50.0))
    print("base at r 38.2, %.1f deg: z" % a, sorted((round(q.BoundingBox().zmin, 2), round(q.BoundingBox().zmax, 2)) for q in p.Solids()))
for a in (40.0, 42.0, 44.0, 45.0, 60.0):
    p = c.rotate(O, Z, -a).intersect(box(36.0, 41.0, -0.02, 0.02, 38.98, 39.02))
    print("cap at z 39.0, %.1f deg: r" % a, sorted((round(q.BoundingBox().xmin, 2), round(q.BoundingBox().xmax, 2)) for q in p.Solids()))
