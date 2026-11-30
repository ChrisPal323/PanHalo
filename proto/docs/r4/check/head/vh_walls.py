"""V-head: smallest wall of every changed or new made part (ray method on the mesh: from each surface triangle along the
inward normal to the opposite face). Reports the smallest values with where they are (r, angle, z)."""
import time

import os  # noqa: E402
from vh_common import OUT  # noqa: E402
from vh_common import load, log, rza, wall_thickness

FN = "vh_walls.txt"
open(os.path.join(OUT, FN), "w").close()
LIM = {"M-G02:head-cap": 1.0, "M-G01:head-base": 1.0, "M-G09:latch-bolt": 1.0, "M-G03:button": 0.45, "M-G06:light-tray": 0.4,
       "M-G08:window-segments": 0.45, "M-G07:usb-cover": 0.45, "M-G05:spreader-plate": 0.5}
for k, lim in LIM.items():
    t = time.time()
    s = load(k)
    res = wall_thickness(s, defl=0.08)
    res.sort(key=lambda x: x[0])
    # cluster: report distinct places (more than 1.5 mm apart)
    shown = []
    for w, c in res:
        if w >= lim * 0.999 and len(shown) >= 3:
            break
        if all(((c[0] - p[0]) ** 2 + (c[1] - p[1]) ** 2 + (c[2] - p[2]) ** 2) ** 0.5 > 1.5 for _, p in shown):
            shown.append((w, c))
        if len(shown) >= 12:
            break
    n_under = sum(1 for w, c in res if w < lim * 0.999)
    log(FN, "%s (process minimum used %.2f): %d wall samples, %d under the minimum; smallest places:" % (k, lim, len(res), n_under))
    for w, c in shown:
        r, a, z = rza(c)
        log(FN, "     %.3f mm at r %.2f, %.1f deg, z %.2f   (x %.2f y %.2f)" % (w, r, a, z, c[0], c[1]))
    log(FN, "   (%.0f s)" % (time.time() - t))
