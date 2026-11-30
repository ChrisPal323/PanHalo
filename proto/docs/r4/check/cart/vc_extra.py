"""V-cart independent check: extra looks.

1. The pack's edge notches at the three webs: is the strip between the notch's bottom (r 64.0) and the potting's inner edge
   (r 64.5) closed (media, potting or frame) or an open path through the pack's full depth?
2. The colours the shared style file (part_style.py) gives the package's parts today, i.e. what the founder's STEP shows
   until the integration engineer adds the rows of HANDOVER_cart.md section 7.
3. Close-up pictures from below at a web notch, and the tab's free end.

    cd proto/docs/r4/check/cart && python3 vc_extra.py      -> vc_extra.txt, png/vc_26*, vc_27*
"""
import math
import os

from vc_common import OUT, V, box, build_retry, log, ring, rot, vol

f = open(os.path.join(OUT, "vc_extra.txt"), "w")
parts, D = build_retry(["lid_cartridge"])
from params import P  # noqa: E402
import part_style  # noqa: E402
rd = P["nut_rot"]
by = {p.pn + " " + p.name: p for p in parts if p.shape is not None}
c10 = rot(by["M-C10 cartridge-frame"].shape, -rd)
pack = rot(by["BP-05 pleat-pack"].shape, -rd)
log(f, "== 1. strip r 64.0..64.5 at each web (9 wide, z -31.0..-21.0): empty volume (not media, potting or frame)")
for a in P["r4_lid"]["c10_spoke_ang"]:
    reg = rot(ring(64.0, 64.5, -31.0, -21.0).intersect(box(60, 70, -4.5, 4.5, -32, -20)), a)
    full = reg.Volume()
    occ = vol(reg, pack) + vol(reg, c10)
    log(f, "  web at %5.1f deg: region %.2f mm3, filled %.2f mm3, empty %.2f mm3 (%.0f %%)" % (a, full, occ, full - occ, 100 * (full - occ) / full))
    # is it open from face to face? sample thin slabs through the depth
    opens = []
    for z in (-30.9, -28.0, -26.0, -24.0, -21.1):
        sl = rot(ring(64.0, 64.5, z - 0.05, z + 0.05).intersect(box(60, 70, -4.5, 4.5, -32, -20)), a)
        opens.append(round(1 - (vol(sl, pack) + vol(sl, c10)) / sl.Volume(), 2))
    log(f, "     open fraction of the strip at z -30.9, -28, -26, -24, -21.1: %s" % opens)
log(f, "\n== 2. colours from part_style.py today")
for k, p in by.items():
    log(f, "  %-28s %-30s material %-60s -> rgba %s" % (k, part_style.label_of(p), p.material[:60], tuple(round(x, 2) for x in part_style.colour_of(p))))
log(f, "done")

from review.r4_tools import picture  # noqa: E402
COL = {"M-C10": (0.60, 0.60, 0.58, 1.0), "M-C11": (0.60, 0.60, 0.58, 1.0), "G11": (0.86, 0.84, 0.78, 1.0), "BP-05": (0.93, 0.90, 0.80, 1.0),
       "BP-06": (0.12, 0.12, 0.12, 1.0)}
cart = [(rot(p.shape, -rd), COL.get(p.pn, (0.5, 0.5, 0.5, 1))) for p in parts if p.pn in ("M-C10", "M-C11", "G11", "BP-05", "BP-06")]
picture(cart, os.path.join(OUT, "png", "vc_26_web_notch_below.png"), -60, -20, "cartridge from below (dirty side) at the 0 deg web: notch, potting, web",
        centre=(65.5, 0, -31), half_w=7, below=True, tol=0.005, ang=0.03)
picture(cart, os.path.join(OUT, "png", "vc_27_web_notch_above.png"), 60, -20, "cartridge from above (clean side) at the 0 deg web: spoke on the web, notch",
        centre=(65.5, 0, -21), half_w=7, tol=0.005, ang=0.03)
picture([(rot(by["M-C10 cartridge-frame"].shape, -rd), COL["M-C10"])], os.path.join(OUT, "png", "vc_28_tab_end.png"), -20, 20,
        "frame alone: a tab's free end and its hook lip (edges as drawn)", centre=(0, 67, -33), half_w=10, below=True, tol=0.005, ang=0.03)
print("pictures done")
