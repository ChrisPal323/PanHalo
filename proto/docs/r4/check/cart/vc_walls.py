"""V-cart independent check: where the frame M-C10 and the grid M-C11 read under 1.0 mm by the ray method, grouped by place,
with the ray's start face type (a ray that starts on a round edge break reads short: not a wall).

    cd proto/docs/r4/check/cart && python3 vc_walls.py      -> vc_walls.txt
"""
import collections
import os

from vc_common import OUT, build_retry, log, rot, rza, triangles, wall_thickness

f = open(os.path.join(OUT, "vc_walls.txt"), "w")
parts, D = build_retry(["lid_cartridge"])
from params import P  # noqa: E402
for pn in ("M-C10", "M-C11"):
    s = rot([p for p in parts if p.pn == pn][0].shape, -P["nut_rot"])
    for defl in (0.03,):
        w = wall_thickness(s, defl=defl)
        below = [(t, rza(c)) for t, c in w if t < 0.995]
        g = collections.defaultdict(list)
        for t, (r, a, z) in below:
            g[(round(r * 2) / 2, round(z * 2) / 2)].append((t, a))
        log(f, "%s deflection %.2f: rays %d, min %.3f, under 0.995: %d" % (pn, defl, len(w), min(t for t, _ in w), len(below)))
        for k in sorted(g, key=lambda k: min(t for t, _ in g[k])):
            ts = g[k]
            angs = sorted(a for _, a in ts)
            log(f, "   r %.1f z %.1f: %d rays, min %.3f, angles %.0f..%.0f" % (k[0], k[1], len(ts), min(t for t, _ in ts), angs[0], angs[-1]))
