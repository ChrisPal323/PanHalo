"""V-cart independent check: the frame and its grid lifted out of the cap 0.45 mm off centre (inside the cup's 0.5 gap),
1 mm steps to 45 mm, against the cap (the pack, carbon and cloth sit inside the frame's ring and cup and move with it).

    cd proto/docs/r4/check/cart && python3 vc_lift_off.py <dx> <dy>      -> vc_lift_off_<dx>_<dy>.txt
"""
import os
import sys

from vc_common import OUT, V, build_retry, log, vol

dx, dy = float(sys.argv[1]), float(sys.argv[2])
f = open(os.path.join(OUT, "vc_lift_off_%s_%s.txt" % (sys.argv[1], sys.argv[2])), "w")
parts, D = build_retry(["lid_cartridge"])
by = {p.pn: p.shape for p in parts if p.shape is not None}
cap = by["M-C01"]
worst = (0.0, None)
for i in range(0, 46):
    dz = -1.0 * i
    for pn in ("M-C10", "M-C11"):
        v = vol(by[pn].translate(V(dx, dy, dz)), cap)
        if v > worst[0]:
            worst = (v, (pn, dz))
log(f, "offset (%.2f, %.2f), frame and grid lifted 0 to 45 mm in 1 mm steps: largest overlap with the cap %.4f mm3 %s" % (dx, dy, worst[0], worst[1] or ""))
