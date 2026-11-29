"""Pack STL parts into one compact binary + JSON manifest for the web 3D viewer.

Usage: python3 export_viewer_meshes.py parts.json out_dir
parts.json: {"parts": [{"name": "glass", "stl": "path.stl", "material": "glass", "group": "dome",
                        "explode": [0, 0, 40]}, ...],
             "translate": [0, 0, 98.8]}     # optional: added to every vertex (mm), recorded in the manifest
Output: out_dir/model.bin, out_dir/model.json

"translate" lets the CAD keep its own origin (PanHalo V2: z = 0 at the glass top at the hole edge)
while the viewer gets the frame it expects (z = 0 at the pan floor, shadow plane just below).

Binary layout per part (little endian), concatenated:
  positions: uint16[3 * nverts]   quantised to the part bbox (non-indexed triangles)
  normals:   int8[3 * nverts]     creased vertex normals (smooth below crease angle)
The manifest stores byte offsets, vertex counts and bbox for de-quantisation.
"""
import json
import os
import struct
import sys

import numpy as np


def read_stl(path):
    with open(path, "rb") as f:
        data = f.read()
    n = struct.unpack_from("<I", data, 80)[0]
    if len(data) == 84 + 50 * n:
        rec = np.frombuffer(data, dtype=np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]), count=n, offset=84)
        return rec["v"].astype(np.float64)
    # ascii fallback
    verts = []
    for line in data.decode("ascii", "ignore").splitlines():
        s = line.strip().split()
        if len(s) == 4 and s[0] == "vertex":
            verts.append([float(s[1]), float(s[2]), float(s[3])])
    return np.array(verts, dtype=np.float64).reshape(-1, 3, 3)


def creased_normals(tris, crease_deg=35.0):
    """Per-corner normals: average of face normals of faces sharing the vertex whose normal is within the crease angle."""
    e1 = tris[:, 1] - tris[:, 0]
    e2 = tris[:, 2] - tris[:, 0]
    fn = np.cross(e1, e2)
    area = np.linalg.norm(fn, axis=1)
    good = area > 1e-12
    tris, fn, area = tris[good], fn[good], area[good]
    fnu = fn / area[:, None]
    nt = len(tris)
    corners = tris.reshape(-1, 3)
    key = np.round(corners / 1e-3).astype(np.int64)
    _, inv = np.unique(key, axis=0, return_inverse=True)
    inv = inv.reshape(-1)
    order = np.argsort(inv, kind="stable")
    sorted_inv = inv[order]
    starts = np.flatnonzero(np.r_[True, sorted_inv[1:] != sorted_inv[:-1]])
    ends = np.r_[starts[1:], len(order)]
    cosc = np.cos(np.radians(crease_deg))
    out = np.zeros((nt * 3, 3))
    face_of_corner = np.repeat(np.arange(nt), 3)
    for s, e in zip(starts, ends):
        idx = order[s:e]
        faces = face_of_corner[idx]
        nrm = fnu[faces]
        w = fn[faces]  # area weighted
        if len(idx) == 1:
            out[idx[0]] = nrm[0]
            continue
        dots = nrm @ nrm.T
        for k, ci in enumerate(idx):
            m = dots[k] >= cosc
            v = w[m].sum(axis=0)
            ln = np.linalg.norm(v)
            out[ci] = v / ln if ln > 0 else nrm[k]
    return tris, out


def main():
    cfg = json.load(open(sys.argv[1]))
    out_dir = sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    blob = bytearray()
    manifest = {"parts": [], "units": "mm"}
    total_tris = 0
    shift = np.array(cfg.get("translate", [0.0, 0.0, 0.0]), dtype=np.float64)
    if np.any(shift):
        manifest["translate"] = [float(x) for x in shift]
    for p in cfg["parts"]:
        tris = read_stl(p["stl"]) + shift
        tris, normals = creased_normals(tris, p.get("crease", 35.0))
        pos = tris.reshape(-1, 3)
        lo = pos.min(axis=0)
        hi = pos.max(axis=0)
        span = np.where(hi - lo > 1e-9, hi - lo, 1.0)
        q = np.round((pos - lo) / span * 65535.0).astype("<u2")
        nq = np.clip(np.round(normals * 127.0), -127, 127).astype("i1")
        off_p = len(blob)
        blob += q.tobytes()
        off_n = len(blob)
        blob += nq.tobytes()
        while len(blob) % 4:
            blob += b"\0"
        entry = {k: v for k, v in p.items() if k != "stl"}
        entry.update({"nverts": int(len(pos)), "pos_offset": off_p, "nrm_offset": off_n,
                      "bbox_min": [float(x) for x in lo], "bbox_span": [float(x) for x in span]})
        manifest["parts"].append(entry)
        total_tris += len(tris)
        print(f"{p['name']}: {len(tris)} tris")
    for k in ("views", "explode_scale", "notes"):
        if k in cfg:
            manifest[k] = cfg[k]
    open(os.path.join(out_dir, "model.bin"), "wb").write(bytes(blob))
    json.dump(manifest, open(os.path.join(out_dir, "model.json"), "w"))
    print(f"total {total_tris} tris, {len(blob) / 1e6:.2f} MB")


if __name__ == "__main__":
    main()
