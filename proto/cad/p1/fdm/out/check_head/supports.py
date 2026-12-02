"""P-head check: designed supports measured on the STL files (own code, trimesh only).
For every support body: where it stands (z min, on bed?), how it touches the part (area of its faces within 0.02 of the part =
fused contact), the gap over its up-facing faces to the part (should be 0.2), the plan gap of its side faces (should be >= 0.3)."""
import json
import sys

import numpy as np
import trimesh

STL = "fdm/out/stl/%s.stl"


def bodies(path):
    m = trimesh.load(path)
    parts = m.split(only_watertight=False)
    parts = sorted(parts, key=lambda b: -abs(b.volume))
    return parts


def dist_to(mesh, pts):
    _, d, _ = trimesh.proximity.closest_point(mesh, pts)
    return d


def analyse(key, n=6000):
    bs = bodies(STL % key)
    part, sups = bs[0], bs[1:]
    out = dict(key=key, part_vol=round(part.volume, 1), n_bodies=len(bs), supports=[])
    for i, s in enumerate(sups):
        bb = s.bounds
        pts, fi = trimesh.sample.sample_surface_even(s, n)
        nrm = s.face_normals[fi]
        d = dist_to(part, pts)
        area_per_pt = s.area / len(pts)
        up = nrm[:, 2] > 0.5
        dn = nrm[:, 2] < -0.5
        side = np.abs(nrm[:, 2]) < 0.3
        r = dict(i=i, zmin=round(bb[0][2], 3), zmax=round(bb[1][2], 3), x=(round(bb[0][0], 1), round(bb[1][0], 1)), y=(round(bb[0][1], 1), round(bb[1][1], 1)),
                 vol=round(s.volume, 2), watertight=bool(s.is_watertight),
                 min_d=round(float(d.min()), 3),
                 fused_mm2=round(float((d < 0.02).sum() * area_per_pt), 2),
                 fused_bottom_mm2=round(float(((d < 0.02) & dn).sum() * area_per_pt), 2),
                 fused_side_mm2=round(float(((d < 0.02) & side).sum() * area_per_pt), 2),
                 fused_top_mm2=round(float(((d < 0.02) & up).sum() * area_per_pt), 2),
                 near_0_15_side_mm2=round(float(((d < 0.29) & (d >= 0.02) & side).sum() * area_per_pt), 2),
                 side_gap_min=round(float(d[side & (d >= 0.02)].min()) if (side & (d >= 0.02)).any() else -1, 3),
                 top_gap_hist={})
        # gap over the up-facing faces: only those that are within 0.6 of the part (the carried faces)
        tg = d[up & (d < 0.6)]
        if len(tg):
            h = np.histogram(tg, bins=[0, 0.02, 0.15, 0.19, 0.21, 0.25, 0.35, 0.6])[0]
            r["top_gap_hist"] = dict(zip(["<0.02", "0.02-0.15", "0.15-0.19", "0.19-0.21", "0.21-0.25", "0.25-0.35", "0.35-0.6"], [round(float(x * area_per_pt), 2) for x in h]))
        out["supports"].append(r)
    return out


if __name__ == "__main__":
    res = [analyse(k) for k in sys.argv[1:]]
    json.dump(res, open("fdm/out/check_head/supports.json", "w"), indent=1)
    for o in res:
        print(o["key"], "bodies", o["n_bodies"], "part vol", o["part_vol"])
        for r in o["supports"]:
            print("  ", r)
