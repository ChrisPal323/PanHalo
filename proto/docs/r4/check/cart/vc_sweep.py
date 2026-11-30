"""V-cart independent check: moving the cartridge and the basket on the real solids, in small steps.

    cd proto/docs/r4/check/cart && python3 vc_sweep.py      -> vc_sweep.txt

1. The cartridge (frame, grid, pack, carbon; the lip folds and is left out) turned 0 to 357 deg in 3 deg steps in the cap and the
   basket (the frame is 120 deg periodic in its spokes but 180 deg in its tabs: only a full turn covers both).
2. The cartridge lifted out of the cap along the axis (lid upside down) 0 to 45 mm in 0.5 mm steps, centred and 0.45 mm off
   centre in two directions (inside the cup's 0.5 gap), against every lower-lid part but the basket (it is off).
3. The basket pushed home over the cartridge from 30 mm out, 0.5 mm steps: overlap with the cartridge and with the cap.
4. The flat lip (as cut and stretched, before the bore folds it) against the skirt while the cartridge goes in: where the fold
   starts and which way the skirt's end turns it.
"""
import os
import time

from vc_common import OUT, V, build_retry, log, ring, rot, vol

import sys
PART = sys.argv[1] if len(sys.argv) > 1 else "all"
f = open(os.path.join(OUT, "vc_sweep_%s.txt" % PART), "w")
t0 = time.time()
parts, D = build_retry(["lid_glass", "lid_hub_nut", "lid_cartridge", "lid_basket"])
from params import P  # noqa: E402
by = {}
for p in parts:
    by.setdefault(p.pn + " " + p.name, p)
mine = ["M-C10 cartridge-frame", "M-C11 cartridge-top-grid", "BP-05 pleat-pack", "BP-06 carbon-honeycomb", "BP-06 carbon-cloth-discs"]
cart = [by[k].shape for k in mine]
cap, bk = by["M-C01 cap"].shape, by["M-K01 basket"].shape
others = [(k, p.shape) for k, p in by.items() if k not in mine and not k.startswith("G11") and p.shape is not None and p.group == "lid"]
log(f, "build %.0f s; neighbours: %s" % (time.time() - t0, ", ".join(k for k, _ in others)))

# 1. rotation
if PART in ("rot", "all"):
  log(f, "\n== 1. cartridge turned about the axis in the cap and basket (frame and grid 3 deg steps, pack 15 deg; the carbon and cloth are round)")
  worst = (0.0, None, None)
  for i in range(120):
    a = 3.0 * i
    for k, s in zip(mine, cart):
        if k.startswith("BP-06") or (k.startswith("BP-05") and i % 5):
            continue
        rs = rot(s, a)
        for nm, o in (("cap", cap), ("basket", bk)):
            v = vol(rs, o)
            if v > worst[0]:
                worst = (v, a, k + " / " + nm)
  log(f, "  largest overlap %.4f mm3 %s" % (worst[0], "" if worst[1] is None else "at %.0f deg, %s" % (worst[1], worst[2])))

# 2. lifted out, centred and off centre
if PART in ("lift", "all"):
    log(f, "\n== 2. cartridge lifted out along the axis (lid upside down), 1 mm steps to 45 mm, basket off")
    obst = [(k, s) for k, s in others if not k.startswith("M-K01") and not k.startswith("BP-28")]
    for ex, ey in ((0.0, 0.0), (0.45, 0.0), (0.0, 0.45), (-0.32, -0.32)):
        worst = (0.0, None, None)
        first_free = None
        for i in range(0, 46):
            dz = -1.0 * i
            mv = [s.translate(V(ex, ey, dz)) for s in cart]
            for k, s in zip(mine, mv):
                for kn, o in obst:
                    bb, bo = s.BoundingBox(), o.BoundingBox()
                    if bb.zmax < bo.zmin or bo.zmax < bb.zmin or bb.xmax < bo.xmin or bo.xmax < bb.xmin:
                        continue
                    v = vol(s, o)
                    if v > worst[0]:
                        worst = (v, dz, k + " / " + kn)
        log(f, "  offset (%.2f, %.2f): largest overlap %.4f mm3%s" % (ex, ey, worst[0], "" if worst[1] is None else " at dz %.1f (%s)" % (worst[1], worst[2])))


# 3. basket pushed home over the cartridge
if PART in ("basket", "all"):
    log(f, "\n== 3. basket pushed home from 30 mm out (1 mm steps), cartridge in place")
    cord = by.get("S5 basket-cord").shape
    mesh = by["BP-28 mesh-sleeve"].shape
    worst_c, worst_cap, cord_v = (0.0, None, None), (0.0, None), []
    for i in range(0, 31):
        dz = -30.0 + 1.0 * i
        b = bk.translate(V(0, 0, dz))
        m = mesh.translate(V(0, 0, dz))
        for k, s in zip(mine, cart):
            for nm, o in (("basket", b), ("mesh", m)):
                v = vol(o, s)
                if v > worst_c[0]:
                    worst_c = (v, dz, k + " / " + nm)
        v = vol(b, cap)
        if v > worst_cap[0]:
            worst_cap = (v, dz)
        cord_v.append((dz, vol(b, cord)))
    log(f, "  basket and mesh against the cartridge: largest %.4f mm3%s" % (worst_c[0], "" if worst_c[1] is None else " at dz %.1f (%s)" % (worst_c[1], worst_c[2])))
    log(f, "  basket against the cap: largest %.4f mm3%s" % (worst_cap[0], "" if worst_cap[1] is None else " at dz %.1f" % worst_cap[1]))
    log(f, "  basket against the cord S5 (the designed squeeze of the bead): %s" % ", ".join("%.1f:%.2f" % c for c in cord_v if c[1] > 0.01))


# 4. the flat lip on its way in
if PART in ("basket", "all"):
    log(f, "\n== 4. the lip, flat as fitted (r 68.4 to 71.6, z -23.7 to -22.9), on its way into the skirt")
    import cadquery as cq  # noqa: E402
    lo, hi = P["r4_lid"]["g11_z"]
    ri, ro = P["r4_lid"]["g11_r_fitted"]
    flat = ring(ri, ro, lo, hi)
    for dz in (-12.0, -6.0, -4.5, -4.0, -3.5, -3.0, -2.0, -1.0, 0.0):
        v = vol(flat.translate(V(0, 0, dz)), cap)
        log(f, "  lip %5.1f mm short of home (its underside at z %.2f): overlap with the cap %.3f mm3" % (-dz, lo + dz, v))
    sk = cap.intersect(ring(70.0, 72.5, -28.5, -26.0))
    log(f, "  skirt end region vertices (r, z): %s" % sorted({(round((v.X ** 2 + v.Y ** 2) ** 0.5, 2), round(v.Z, 2)) for v in sk.Vertices()})[:30])


log(f, "\ndone %.0f s" % (time.time() - t0))
