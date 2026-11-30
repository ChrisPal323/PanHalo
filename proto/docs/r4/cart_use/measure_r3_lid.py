"""D-cart making and use: measure the r3 lower lid where the cook's hands and the cleaning brush go.
Run from proto/cad/p1:  python3 ../../docs/r4/cart_use/measure_r3_lid.py
Writes cart_use/measure_r3_lid.txt and two pictures in cart_use/."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.abspath(os.path.join(HERE, "..", "..", "..", "cad", "p1"))
sys.path.insert(0, P1); os.chdir(P1)
import assembly
from review.r4_tools import picture, section_items, items
import cadquery as cq

parts, D, _ = assembly.build(verbose=False, only=["lid_glass", "lid_hub_nut", "lid_cartridge", "lid_basket"])
out = []
def bb(s):
    b = s.BoundingBox(); return (round(b.xmin, 2), round(b.xmax, 2), round(b.ymin, 2), round(b.ymax, 2), round(b.zmin, 2), round(b.zmax, 2))
for p in parts:
    if p.shape is None: continue
    try:
        v = p.shape.Volume()
    except Exception:
        v = float("nan")
    out.append("%-10s %-40s bbox x %s..%s y %s..%s z %s..%s  vol %.0f mm3" % ((p.pn, p.name[:40]) + bb(p.shape) + (v,)))

# radial profile: in the plane y = 0, x > 0, which parts occupy which (r, z) - sample a grid
from OCP.BRepClass3d import BRepClass3d_SolidClassifier
from OCP.gp import gp_Pnt
from OCP.TopAbs import TopAbs_IN
def inside(shape, x, y, z):
    for so in shape.Solids():
        c = BRepClass3d_SolidClassifier(so.wrapped, gp_Pnt(x, y, z), 1e-4)
        if c.State() == TopAbs_IN:
            return True
    return False
want = [p for p in parts if p.shape is not None and p.pn in ("M-C01", "M-C04", "M-K01", "BP-05", "BP-06", "M-H02", "M-H01", "BP-28", "M-C02")]
out.append("\nwho is at (x=r, y=0.37 deg off-axis, z): sampled along z at chosen radii (angle 15 deg to miss keys)")
import math
ang = math.radians(15)
for r in (20, 30, 34.5, 40, 50, 60, 66, 68, 69.6, 70.6, 71.5, 72.5, 73.3, 74.5):
    col = []
    z = 10.0
    while z >= -60:
        x, y = r * math.cos(ang), r * math.sin(ang)
        who = [p.pn for p in want if inside(p.shape, x, y, z)]
        col.append((round(z, 1), "+".join(who) if who else "."))
        z -= 0.5
    # compress runs
    runs, last = [], None
    for z, w in col:
        if last and last[2] == w:
            last[1] = z
        else:
            last = [z, z, w]; runs.append(last)
    out.append("r %5.1f: " % r + "; ".join("%s..%s %s" % (a, b, w) for a, b, w in runs))
open(os.path.join(HERE, "measure_r3_lid.txt"), "w").write("\n".join(out) + "\n")
print("\n".join(out))
# pictures: section, and view from below with the basket off
picture(section_items([p for p in parts]), os.path.join(HERE, "r3_lid_section_cartridge.png"), 0, -90,
        "r3 lower lid, section y=0: cap, frame, pack, basket (lid frame, z up)", centre=(60, 0, -20), half_w=45)
nb = [p for p in parts if p.pn not in ("M-K01", "BP-28", "S5")]
picture(items(nb), os.path.join(HERE, "r3_lid_below_basket_off.png"), -60, -60,
        "r3 lower lid seen from below with the basket off: what the cook sees", centre=(0, 0, -25), half_w=110, below=True)
