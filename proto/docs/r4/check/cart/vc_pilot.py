"""V-cart independent check: does the chimney's new lead-in (brief 10.32 item 7; R4_joint.md risk R9) catch the drum's pilot
sleeve M-F02 when the drum is lowered off centre (up to 1.5 mm before the lugs centre it)?

    cd proto/docs/r4/check/cart && python3 vc_pilot.py      -> vc_pilot.txt

Only the sleeve and the cap are moved / looked at (the rest of the drum is the joint's check). For each offset and direction
the sleeve is lowered from 14 mm above home in 0.25 mm steps; the first contact with the cap is located: on the 30 degree
lead-in (z 7.25 to 8.25, r 34.6 to 35.25: it slides), on the chimney's flat top land (z 8.25, r < 34.67: it can stop there),
or elsewhere.
"""
import math
import os
import time

from vc_common import OUT, V, build_retry, log, vol

f = open(os.path.join(OUT, "vc_pilot.txt"), "w")
t0 = time.time()
parts, D = build_retry(["lid_glass", "lid_hub_nut", "lid_cartridge", "puck_drum"])
sl = [p for p in parts if p.pn == "M-F02"][0].shape
cap = [p for p in parts if p.pn == "M-C01"][0].shape
hub = [p for p in parts if p.pn == "M-H01"][0].shape
log(f, "build %.0f s; sleeve bbox %s" % (time.time() - t0, sl.BoundingBox().__dict__ if False else (round(sl.BoundingBox().zmin, 2), round(sl.BoundingBox().zmax, 2))))
for e in (1.0, 1.3, 1.5):
    for k in range(8):
        a = math.radians(45.0 * k)
        dx, dy = e * math.cos(a), e * math.sin(a)
        first = None
        for i in range(56, -1, -1):
            dz = 0.25 * i
            s = sl.translate(V(dx, dy, dz))
            v = vol(s, cap)
            if v > 1e-4:
                x = s.intersect(cap)
                bb = x.BoundingBox()
                rr = [math.hypot(vv.X, vv.Y) for vv in x.Vertices()]
                where = "lead-in" if bb.zmin < 8.2 and bb.zmax <= 8.26 and min(rr) > 34.5 else ("top land" if bb.zmin >= 8.2 else "other")
                first = (dz, v, bb.zmin, bb.zmax, min(rr), max(rr), where)
                break
        vh = vol(sl.translate(V(dx, dy, 3.0)), hub)
        log(f, "  offset %.1f toward %3d deg: %s; sleeve 3 mm above home vs hub %.3f mm3" % (
            e, 45 * k, ("first contact with the cap at %.2f above home, %.4f mm3, z %.2f..%.2f, r %.2f..%.2f: %s" % first) if first else "no contact with the cap", vh))
log(f, "done %.0f s" % (time.time() - t0))
