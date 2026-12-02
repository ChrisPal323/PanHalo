"""P-drum check: pictures of the print files from above and below (my own), and the air sections printed vs r4.
    python3 fdm/out/check_drum/pics.py"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, P1)
os.chdir(P1)
import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402
import trimesh  # noqa: E402
import numpy as np  # noqa: E402
import renders_simple as R  # noqa: E402
from lib import ring, box, cylinder, common_volume  # noqa: E402
from params import P  # noqa: E402

STL = os.path.join(P1, "fdm", "out", "stl")


def shapes_of(stl):
    """STL bodies as cq solids (via a polyhedral solid would be slow): draw with trimesh -> cq through an exported STEP is heavy, so
    rebuild from the BREP for the part and take the support from the STL faces."""
    m = trimesh.load(stl, process=True)
    return sorted(m.split(only_watertight=False), key=lambda b: -abs(b.volume))


def tm_to_cq(tm):
    vs = [V(*map(float, v)) for v in tm.vertices]
    faces = []
    for f in tm.faces:
        w = cq.Wire.makePolygon([vs[f[0]], vs[f[1]], vs[f[2]]], close=True)
        faces.append(cq.Face.makeFromWires(w))
    sh = cq.Shell.makeShell(faces)
    return cq.Solid.makeSolid(sh)


grey, orange = (0.62, 0.64, 0.66, 1.0), (0.95, 0.55, 0.10, 1.0)
# the drum: part from the brep (print position = assembled - 0.3), support from the STL (decimated by trimesh)
drum = cq.Shape.importBrep(os.path.join(P1, "fdm", "out", "brep", "M-FW01_lower-drum.brep")).translate(V(0, 0, -0.3))
bods = shapes_of(os.path.join(STL, "M-FW01_lower-drum.stl"))
sup_tm = bods[1]
print("support faces", len(sup_tm.faces))
sup_tm = sup_tm.simplify_quadric_decimation(face_count=min(len(sup_tm.faces), 12000)) if len(sup_tm.faces) > 12000 else sup_tm
sup = tm_to_cq(sup_tm)
print("support as cq: valid", sup.isValid())
out = os.path.join(HERE, "png")
os.makedirs(out, exist_ok=True)
R.draw([(drum, grey), (sup, orange)], os.path.join(out, "drum_from_below.png"), -60, -55, "M-FW01 as printed, seen from below (orange = web)", tol=0.05, ang=0.2)
R.draw([(sup, orange)], os.path.join(out, "drum_web_alone.png"), 35, -55, "M-FW01 web alone, from above", tol=0.05, ang=0.2)
half = drum.intersect(box(-70, 70, 0, 70, -1, 30))
R.draw([(half, grey), (sup.intersect(box(-70, 70, 0, 70, -1, 30)), orange)], os.path.join(out, "drum_section.png"), 0, -90, "M-FW01 cut at y 0, print position", tol=0.05, ang=0.2)
# key foot zone close up, cut at 90 deg plane x = 0 ... section through the key foot: half space x > 0 seen from -x
q = drum.intersect(box(0, 70, 30, 70, -1, 30))
R.draw([(q, grey), (sup.intersect(box(0, 70, 30, 70, -1, 30)), orange)], os.path.join(out, "drum_keyfoot_section.png"), 0, 180, "M-FW01 cut at x 0 through the key foot (90 deg), print position", tol=0.03, ang=0.1)
for n in ("M-F02_pilot-sleeve", "M-F01_inlet-guard", "M-F04_plunger-plugs", "M-F05_screw-caps"):
    b = cq.Shape.importBrep(os.path.join(P1, "fdm", "out", "brep", n + ".brep"))
    R.draw([(b, grey)], os.path.join(out, n + "_below.png"), -45, -55, n + " (assembled position) from below", tol=0.02, ang=0.1)
# sleeve and guard in the drum, section
slv = cq.Shape.importBrep(os.path.join(P1, "fdm", "out", "brep", "M-F02_pilot-sleeve.brep"))
grd = cq.Shape.importBrep(os.path.join(P1, "fdm", "out", "brep", "M-F01_inlet-guard.brep"))
d0 = cq.Shape.importBrep(os.path.join(P1, "fdm", "out", "brep", "M-FW01_lower-drum.brep"))
cut = box(-70, 70, -0.5, 70, -5, 30)
R.draw([(d0.intersect(cut), grey), (slv.intersect(cut), (0.3, 0.5, 0.9, 1.0)), (grd.intersect(cut), (0.2, 0.7, 0.3, 1.0))], os.path.join(out, "sleeve_guard_section.png"), 0, -90,
       "drum (grey), sleeve (blue), guard (green), cut at y 0, assembled", tol=0.02, ang=0.1)
print("pictures done")
# ---- air: free plan area between r 36.3 and 44.9 (outside the register wall, inside the hub's outer ring) at heights, printed vs r4
import lid_hub_nut  # noqa: E402
import puck_drum  # noqa: E402
h = lid_hub_nut.build_hub()
HUB = getattr(h, "shape", h)
r4s, _ = puck_drum.pilot_sleeve()
r4d = cq.Shape.importBrep(os.path.join(HERE, "r4_drum.brep"))
for z in (1.5, 2.5, 4.0, 5.0, 6.5, 8.0):
    sl = ring(36.26, 44.9, z - 0.01, z + 0.01)
    a = sl.Volume() / 0.02

    def free(parts):
        v = sl
        for p in parts:
            v = v.cut(p)
        return v.Volume() / 0.02
    print("z %.1f: free area r 36.26-44.9: printed %.0f mm2, r4 %.0f mm2 (ring %.0f)" % (z, free([HUB, slv, d0]), free([HUB, r4s, r4d]), a))
# guard open area
for nm, g in (("printed", grd),):
    s = g.intersect(cylinder(36.0, 9.2, 9.4))
    print("guard %s: solid area inside r 36 %.0f mm2 of %.0f" % (nm, s.Volume() / 0.2, math.pi * 36.0 ** 2))
