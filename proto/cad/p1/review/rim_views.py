"""P1 rim: before-and-after pictures for brief 10.14 item 4 (the rim as one clean band).

    python3 review/rim_views.py save-before     writes today's rim solids to review/after_png/before_brep/ (run once, before the change)
    python3 review/rim_views.py before          pictures of the saved 'before' solids   -> review/after_png/before_*.png
    python3 review/rim_views.py after           pictures of the model as it stands now  -> review/after_png/after_*.png
    python3 review/rim_views.py after V1 V4     only the views whose name starts with V1 or V4

Flat-shaded orthographic pictures (renders_simple's z-buffer; no ray tracing). Colours from part_style.py when it exists
(true colours as ordered), else plain aluminium / steel / silicone. Views from below are lit from below.
Only the lower lid's own modules are built (lid_glass, lid_rim), so the script does not depend on the upper lid's state.
"""
import os
import sys
from math import cos, radians, sin

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.dirname(HERE)
sys.path.insert(0, P1)
import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

import renders_simple as rs  # noqa: E402

OUT = os.path.join(HERE, "after_png")
BREP = os.path.join(OUT, "before_brep")
KEYS = ["M-D01", "M-D02", "M-D05", "BP-17", "S1", "S2", "S3"]
FALLBACK = {"M-D01": (0.75, 0.88, 0.95, 0.22), "M-D02": (0.80, 0.81, 0.83, 1), "M-D05": (0.80, 0.81, 0.83, 1), "BP-17": (0.66, 0.67, 0.69, 1),
            "S1": (0.72, 0.20, 0.16, 1), "S2": (0.88, 0.86, 0.82, 1), "S3": (0.88, 0.86, 0.82, 1)}


def colours():
    try:
        import part_style
        return {k: part_style.colour_of_pn(k) for k in KEYS}
    except Exception:  # noqa  (table not written yet)
        return dict(FALLBACK)


def build_now():
    import lid_glass
    import lid_rim
    g = lid_glass.build()[0][0]
    parts, _ = lid_rim.build(glass=g.shape)
    d = {p.pn: p.shape for p in parts}
    d["M-D01"] = g.shape
    return d


def save_before():
    os.makedirs(BREP, exist_ok=True)
    for k, s in build_now().items():
        s.exportBrep(os.path.join(BREP, k + ".brep"))
        print("  saved", k)


def load_before():
    return {k: cq.Shape.importBrep(os.path.join(BREP, k + ".brep")) for k in KEYS}


def tris(shape, tol, ang):
    vs, ts = shape.tessellate(tol, ang)
    if not ts:
        return np.zeros((0, 3, 3))
    v = np.array([(q.x, q.y, q.z) for q in vs])
    return v[np.array(ts)]


def draw(items, path, elev, azim, title, size=(12, 9), dpi=110, xlim=None, ylim=None, tol=0.03, ang=0.03):
    """renders_simple.draw with the light from below for views from below and a finer mesh for close-ups."""
    e, a = np.radians(elev), np.radians(azim)
    d = np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
    up = np.array([0, 0, 1.0]) - d * d[2]
    up /= np.linalg.norm(up)
    right = np.cross(up, d)
    light = 0.55 * d + 0.45 * np.array([0.3, -0.4, 0.85 if elev >= 0 else -0.85])
    light /= np.linalg.norm(light)
    layers = {"opaque": ([], []), "clear": ([], [])}
    for shape, rgba in items:
        T = tris(shape, tol, ang)
        if len(T) == 0:
            continue
        n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])
        ln = np.linalg.norm(n, axis=1)
        ok = ln > 1e-12
        T, n = T[ok], n[ok] / ln[ok][:, None]
        n[(n @ d) < 0] *= -1
        sh = 0.28 + 0.72 * np.clip(n @ light, 0, 1)
        P3 = np.stack([T @ right, T @ up, T @ d], axis=-1)
        c = np.array(rgba[:3])[None, :] * sh[:, None]
        L = layers["clear" if rgba[3] < 0.99 else "opaque"]
        L[0].append(P3)
        L[1].append(c)
    allp = np.concatenate([np.concatenate(v[0]) for v in layers.values() if v[0]]).reshape(-1, 3)
    xa = xlim or (allp[:, 0].min() - 4, allp[:, 0].max() + 4)
    ya = ylim or (allp[:, 1].min() - 4, allp[:, 1].max() + 4)
    W = int(size[0] * dpi)
    s = W / (xa[1] - xa[0])
    H = int((ya[1] - ya[0]) * s) + 1
    img = np.ones((H, W, 3))
    zbuf = np.full((H, W), -1e9)

    def px(P3):
        Q = P3.copy()
        Q[:, :, 0] = (P3[:, :, 0] - xa[0]) * s
        Q[:, :, 1] = (ya[1] - P3[:, :, 1]) * s
        return Q
    if layers["opaque"][0]:
        rs._raster(px(np.concatenate(layers["opaque"][0])), np.concatenate(layers["opaque"][1]), W, H, zbuf, img)
    if layers["clear"][0]:
        gimg = np.ones((H, W, 3))
        gz = np.full((H, W), -1e9)
        rs._raster(px(np.concatenate(layers["clear"][0])), np.concatenate(layers["clear"][1]), W, H, gz, gimg)
        m = gz > zbuf
        img[m] = 0.72 * img[m] + 0.28 * gimg[m]
    fig = plt.figure(figsize=(W / dpi, H / dpi + 0.4), dpi=dpi)
    ax = fig.add_axes([0, 0, 1, H / (H + 0.4 * dpi)])
    ax.imshow(np.clip(img, 0, 1), interpolation="bilinear")
    ax.axis("off")
    fig.text(0.01, 1 - 0.2 * dpi / (H + 0.4 * dpi), title, fontsize=10, va="center")
    fig.savefig(path, facecolor="white")
    plt.close(fig)
    return path


def proj(elev, azim, pt):
    e, a = np.radians(elev), np.radians(azim)
    d = np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
    up = np.array([0, 0, 1.0]) - d * d[2]
    up /= np.linalg.norm(up)
    right = np.cross(up, d)
    p = np.array(pt, float)
    return p @ right, p @ up


def pol(r, a, z):
    return (r * cos(radians(a)), r * sin(radians(a)), z)


def clip_box(shape, box6, ang=0.0):
    x0, x1, y0, y1, z0, z1 = box6
    b = cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))
    if ang:
        b = b.rotate(V(0, 0, 0), V(0, 0, 1), ang)
    try:
        return shape.intersect(b)
    except Exception:  # noqa
        return None


def near(r, a, d, z0=-80.0, z1=-50.0):
    x, y, _ = pol(r, a, 0)
    return (x - d, x + d, y - d, y + d, z0, z1)


# name, elev, azim, title, focus, half width, aspect, parts shown, clip (None | box6 | (angle, box6) = section), size
VIEWS = [
    ("V1_outside_low_angle", 12, 252, "Rim from outside at a low angle (cook's side)", pol(150, 252, -66), 32, 0.75, KEYS, near(150, 252, 48), (12, 9)),
    ("V2_side_elevation", 1, 255, "Rim side elevation at a screw (255 deg)", pol(152, 255, -66), 22, 0.75, KEYS, near(150, 255, 40), (12, 9)),
    ("V3_from_above", 55, 252, "Rim from above (cook's side): top ring, screws, band, brim", pol(150, 252, -62), 36, 0.75, KEYS, near(150, 252, 55), (12, 9)),
    ("V4_section_at_screw", 0, 165, "Section through a screw (255 deg): seat ring, top ring, screw, glass edge, tube, gaskets", pol(148, 255, -66), 16, 0.75, KEYS,
     (255, (-300, 300, 0, 300, -200, 200)), (12, 9)),
    ("V5_section_between_screws", 0, 150, "Section between two screws (240 deg)", pol(148, 240, -66), 16, 0.75, KEYS,
     (240, (-300, 300, 0, 300, -200, 200)), (12, 9)),
    ("V6_underside", -45, 252, "Rim underside: pan silicone S1, the two lips, the brim's edge", pol(150, 252, -71), 30, 0.75, KEYS, near(150, 252, 48), (12, 9)),
    ("V7_whole_rim", 22, 252, "The rim with the glass, from the cook's side", (0, 0, -64), 172, 0.42, KEYS, None, (14, 6)),
    ("V8_seat_ring_alone", 40, 252, "Seat ring M-D02 alone (top ring off): what the machinist cuts", pol(150, 252, -66), 34, 0.75, ["M-D02"], near(150, 252, 50), (12, 9)),
    ("V9_joint_close_up", 8, 240, "Joint between top ring and seat ring, close-up at 240 deg (mid-way between two screws, where a breather slot is)",
     pol(152, 240, -61.3), 7, 0.75, ["M-D02", "M-D05", "BP-17"], near(150, 240, 14), (12, 9)),
    ("V10_brim_edge_close_up", 4, 252, "Brim edge and root, close-up", pol(158, 252, -68), 12, 0.75, KEYS, near(155, 252, 20), (12, 9)),
]


def render(which, shapes, only=()):
    col = colours()
    os.makedirs(OUT, exist_ok=True)
    for name, elev, azim, title, focus, hw, aspect, keys, clip, size in VIEWS:
        if only and not any(name.startswith(o) for o in only):
            continue
        items = []
        for k in keys:
            s = shapes.get(k)
            if s is None:
                continue
            if clip is not None:
                if len(clip) == 2:
                    s = clip_box(s, clip[1], clip[0])
                    if s is not None and name.startswith(("V4", "V5")):
                        s2 = clip_box(s, (-300, 300, 0, 2.0, -200, 200), clip[0])      # a 2 mm slab behind the cut plane
                        s3 = clip_box(s2, near(150, clip[0], 30)) if s2 is not None else None
                        s = s3 if s3 is not None else s
                else:
                    s = clip_box(s, clip)
            if s is None:
                continue
            try:
                if s.Volume() < 1e-6:
                    continue
            except Exception:  # noqa
                pass
            c = col[k]
            if k == "M-D01" and clip is not None and len(clip) == 2:
                c = (c[0], c[1], c[2], 0.6)
            items.append((s, c))
        fx, fy = proj(elev, azim, focus)
        path = os.path.join(OUT, "%s_%s.png" % (which, name))
        draw(items, path, elev, azim, "%s: %s" % (which.upper(), title), size=size, xlim=(fx - hw, fx + hw), ylim=(fy - hw * aspect, fy + hw * aspect),
             tol=0.15 if hw > 100 else 0.02, ang=0.06 if hw > 100 else (0.012 if hw <= 12 else 0.025))
        print("  wrote", os.path.basename(path), flush=True)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] == "save-before":
        save_before()
    elif a[0] == "before":
        render("before", load_before(), a[1:])
    else:
        render("after", build_now(), a[1:])
