"""D-cart making and use: where the r3 lower lid's parts are along vertical lines at chosen radii (angle 0, between keys).
Run from anywhere: python3 measure_r3_lid_fast.py. Writes measure_r3_lid_fast.txt and two pictures next to it."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.abspath(os.path.join(HERE, "..", "..", "..", "cad", "p1"))
sys.path.insert(0, P1); os.chdir(P1)
import assembly
from lib import box
parts, D, _ = assembly.build(verbose=False, only=["lid_glass", "lid_hub_nut", "lid_cartridge", "lid_basket"])
out = ["parts: " + ", ".join("%s %s" % (p.pn, p.name) for p in parts if p.shape is not None)]
for r in (20, 30, 33.0, 34.5, 36.0, 40, 50, 60, 66, 68, 69.6, 70.6, 71.5, 72.5, 73.3, 74.5, 76):
    row = []
    col = box(r - 0.05, r + 0.05, -0.05, 0.05, -80, 20)
    for p in parts:
        if p.shape is None: continue
        try:
            x = p.shape.intersect(col)
            for s in x.Solids():
                b = s.BoundingBox()
                if b.zlen > 1e-3:
                    row.append((round(b.zmax, 2), round(b.zmin, 2), p.pn))
        except Exception as e:
            row.append((0, 0, p.pn + " ERR"))
    row.sort(reverse=True)
    out.append("r %5.1f: " % r + "; ".join("%s z %.2f..%.2f" % (pn, zmin, zmax) for zmax, zmin, pn in row))
open(os.path.join(HERE, "measure_r3_lid_fast.txt"), "w").write("\n".join(out) + "\n")
print("\n".join(out), flush=True)
from review.r4_tools import picture, section_items, items
picture(section_items(parts), os.path.join(HERE, "r3_lid_section_cartridge.png"), 0, -90,
        "r3 lower lid, section y=0 near the cartridge (lid frame, z up)", centre=(55, 0, -15), half_w=40)
nb = [p for p in parts if p.pn not in ("M-K01", "BP-28")]
picture(items(nb), os.path.join(HERE, "r3_lid_below_basket_off.png"), -65, -60,
        "r3 lower lid from below, basket off: what the cook sees", centre=(0, 0, -25), half_w=110, below=True)
print("pictures done", flush=True)
