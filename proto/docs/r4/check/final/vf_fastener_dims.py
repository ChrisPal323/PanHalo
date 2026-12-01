"""V-final: sizes of the fastener solids as read back from the STEP (cache of vf_readback.py): for each solid, its
extent along its own axis (the box's longest side for screws standing upright: z) and across (the head's diameter is
the largest width). Compared by eye with the McMaster sizes of brief 10.23.  python3 vf_fastener_dims.py <cache>"""
import json, os, sys
from OCP.BRep import BRep_Builder
from OCP.BRepBndLib import BRepBndLib
from OCP.BRepTools import BRepTools
from OCP.Bnd import Bnd_Box
from OCP.TopAbs import TopAbs_SOLID
from OCP.TopExp import TopExp_Explorer
from OCP.TopoDS import TopoDS_Shape
from OCP.BRepGProp import BRepGProp
from OCP.GProp import GProp_GProps
cache = sys.argv[1]
rows = json.load(open(os.path.join(cache, "index.json")))
L = []
for r in rows:
    if not r["name"].startswith(("BP-17", "BP-50(lid)", "BP-72", "M-S01", "BP-16", "BP-70", "BP-59", "BP-71", "M-S02", "M-F05", "M-F04")):
        continue
    s = TopoDS_Shape(); BRepTools.Read_s(s, os.path.join(cache, r["file"]), BRep_Builder())
    ex = TopExp_Explorer(s, TopAbs_SOLID); k = 0
    while ex.More():
        so = ex.Current(); ex.Next()
        b = Bnd_Box(); BRepBndLib.AddOptimal_s(so, b, True, False)
        x0, y0, z0, x1, y1, z1 = b.Get()
        g = GProp_GProps(); BRepGProp.VolumeProperties_s(so, g)
        L.append("%-66s #%d  dx %6.2f dy %6.2f dz %6.2f  z %7.2f..%7.2f  vol %7.2f" % (r["name"][:66], k, x1 - x0, y1 - y0, z1 - z0, z0, z1, g.Mass()))
        k += 1
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "vf_fastener_dims.txt"), "w").write("\n".join(L) + "\n")
print("\n".join(L))
