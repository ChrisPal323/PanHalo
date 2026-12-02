"""P-top check (independent): the designed supports in the STL files, measured on the mesh.
    bash -c "ulimit -v 4500000; timeout 900 python3 fdm/out/check_top/supports.py M-T02_hat [radial]"
Per support piece: foot (on the bed or on the part), gaps in z over its top faces (area at 0.2 / 0.4 / 0 / other),
plan clearance to the part layer by layer, contact area, whether it can be drawn straight out (-z in print, or radially).
"""
import math
import os
import sys

import numpy as np
import trimesh
from shapely.affinity import translate
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, P1)
from fdm.printcheck import layers_of  # noqa: E402  (the lead's layer cutter: mid-plane of every layer)

H = 0.2


def main(key, mode):
    m = trimesh.load(os.path.join(P1, "fdm", "out", "stl", key + ".stl"), force="mesh")
    m.merge_vertices()
    bodies = m.split(only_watertight=False)
    bodies = sorted(bodies, key=lambda b: -b.volume)
    part, sups = bodies[0], bodies[1:]
    print("%s: %d bodies; part %.2f cm3, z %.2f..%.2f; supports %d, %.2f cm3" % (key, len(bodies), part.volume / 1e3, part.bounds[0][2], part.bounds[1][2], len(sups), sum(s.volume for s in sups) / 1e3), flush=True)
    _, PL, _ = layers_of(part, H)
    nl = len(PL)
    print("part layers", nl, flush=True)
    # part's first layer
    print("part on the bed (first layer area) %.1f mm2" % (PL[0].area if not PL[0].is_empty else 0.0), flush=True)
    rmi = trimesh.proximity.ProximityQuery(part)
    for i, s in enumerate(sups):
        lo, hi = s.bounds
        # faces of the support that look up: z gap to the part along +z
        up = s.face_normals[:, 2] > 0.9
        cen = s.triangles_center[up]
        ar = s.area_faces[up]
        gaps = np.full(len(cen), 99.0)
        if len(cen):
            locs, ri, ti = part.ray.intersects_location(cen + np.array([0, 0, 1e-4]), np.tile([0, 0, 1.0], (len(cen), 1)), multiple_hits=False)
            for loc, r in zip(locs, ri):
                gaps[r] = loc[2] - cen[r][2]
        dn = s.face_normals[:, 2] < -0.9
        cd = s.triangles_center[dn]
        ad = s.area_faces[dn]
        fg = np.full(len(cd), 99.0)
        if len(cd):
            locs, ri, ti = part.ray.intersects_location(cd - np.array([0, 0, 1e-4]), np.tile([0, 0, -1.0], (len(cd), 1)), multiple_hits=False)
            for loc, r in zip(locs, ri):
                fg[r] = cd[r][2] - loc[2]
        onbed = ad[np.abs(cd[:, 2]) < 1e-3].sum() if len(cd) else 0.0

        def band(g, a, lo_, hi_):
            k = (g >= lo_) & (g < hi_)
            return a[k].sum()
        top02 = band(gaps, ar, 0.15, 0.25)
        top04 = band(gaps, ar, 0.35, 0.45)
        top0 = band(gaps, ar, -1, 0.15)
        topoth = band(gaps, ar, 0.25, 0.35) + band(gaps, ar, 0.45, 1.0)
        foot02 = band(fg, ad, 0.15, 0.25)
        foot0 = band(fg, ad, -1, 0.15)
        foototh = band(fg, ad, 0.25, 1.0)
        c = s.centroid
        print("piece %2d: %.2f cm3, at r %.1f a %.0f, x %.1f..%.1f y %.1f..%.1f z %.2f..%.2f | on bed %.0f mm2, foot on part at 0.2: %.0f, at <0.15: %.1f, other: %.1f | "
              "under the part: 0.2 gap %.0f mm2, 0.4 gap %.1f, <0.15 gap %.1f, other <1.0 %.1f"
              % (i, s.volume / 1e3, math.hypot(c[0], c[1]), math.degrees(math.atan2(c[1], c[0])), lo[0], hi[0], lo[1], hi[1], lo[2], hi[2], onbed, foot02, foot0, foototh, top02, top04, top0, topoth), flush=True)
        if top0 > 0.5 or topoth > 2.0:
            bad = (gaps < 0.15) | ((gaps >= 0.25) & (gaps < 0.35)) | ((gaps >= 0.45) & (gaps < 1.0))
            pts = cen[bad][:6]
            print("      odd gaps at", [(round(p[0], 1), round(p[1], 1), round(p[2], 2), round(gaps[bad][j], 2)) for j, p in enumerate(pts)], flush=True)
        # plan clearance, layer by layer
        _, SL, _ = layers_of(s, H)
        k0 = 0
        worst = (99.0, None)
        for j, sp in enumerate(SL):
            k = k0 + j
            if sp is None or sp.is_empty or k >= nl or PL[k] is None or PL[k].is_empty:
                continue
            if sp.intersects(PL[k]):
                ia = sp.intersection(PL[k]).area
                if ia > 0.01:
                    worst = min(worst, (-ia, (k * H + H / 2, "OVERLAP %.2f mm2" % ia)))
                    continue
            d = sp.distance(PL[k])
            if d < worst[0]:
                worst = (d, (k * H + H / 2,))
        print("      plan clearance to the part: least %.3f at layer z %s" % (worst[0], worst[1]), flush=True)
        # straight out
        if mode == "down":
            hit = 0.0
            where = None
            for j, sp in enumerate(SL):
                k = k0 + j
                if sp is None or sp.is_empty:
                    continue
                below = [PL[q] for q in range(0, min(k, nl)) if PL[q] is not None and not PL[q].is_empty]
                if not below:
                    continue
                u = unary_union(below)
                a = sp.intersection(u).area
                if a > hit:
                    hit, where = a, k * H + H / 2
            print("      drawn straight down (out of the open side): blocked area %.2f mm2 (worst layer z %s)" % (hit, where), flush=True)
        if mode == "radial":
            ang = math.atan2(c[1], c[0])
            best = None
            for da in range(-40, 41, 5):
                a = ang + math.radians(da)
                ok = True
                for step in np.arange(0.5, 16.0, 0.5):
                    dx, dy = step * math.cos(a), step * math.sin(a)
                    for j, sp in enumerate(SL):
                        k = k0 + j
                        if sp is None or sp.is_empty or k >= nl or PL[k] is None or PL[k].is_empty:
                            continue
                        if translate(sp, dx, dy).intersection(PL[k]).area > 0.05:
                            ok = False
                            break
                    if not ok:
                        break
                if ok:
                    best = da
                    break
            print("      drawn out sideways in a straight line (radial +-40 deg in 5 deg steps, 15.5 mm): %s" % ("free at %+d deg from radial" % best if best is not None else "BLOCKED in every direction"), flush=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "down")
