"""PanHalo P1 - simple shaded pictures (no ray tracing): flat-shaded triangles in a small numpy z-buffer; the glass is a
see-through layer. Colours: part_style.py (the same true colours as the assembly STEP); parts darker than 0.22 (black nylon,
black anodise, black acetal) are drawn 0.10 lighter so that their shape can be seen; they still read black.

    python3 renders_simple.py [lid section lower upper closeups]

renders/P1_lid.png            the whole lid, from above the cook's side
renders/P1_section.png        section through the axis (the half y > 0, seen along +y), every part cut
renders/P1_lower_exploded.png the lower lid pulled apart along the axis
renders/P1_upper_exploded.png the upper lid (drum, fan group, head, boards) pulled apart along the axis
renders/P1_close_*.png        close-ups (release r3): head from above; head from the USB side, cover closed and open; the collar
                              from below; the rim band from a low angle
"""
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from cadquery import Vector as V  # noqa: E402

import assembly  # noqa: E402
from lib import box  # noqa: E402

OUT = os.path.join(HERE, "renders")


def colour(p):
    """True colour of a part as ordered or bought, from the one table part_style.py (also used by export.py) [audit L-13].
    The glass is drawn lighter here than in the STEP, because this renderer blends one see-through layer."""
    import part_style
    c = part_style.colour_of(p)
    if p.pn == "M-D01":
        return (0.75, 0.88, 0.95, 0.22)
    if max(c[:3]) < 0.22:                     # black parts: drawn a little lighter so that their edges and shapes show
        return (c[0] + 0.10, c[1] + 0.10, c[2] + 0.11, 1.0)
    return c


def _shade(c):
    if max(c[:3]) < 0.22:                     # black parts: drawn a little lighter so that their edges and shapes show
        return (c[0] + 0.10, c[1] + 0.10, c[2] + 0.11, c[3] if len(c) > 3 else 1.0)
    return c


def part_items(p):
    """(shape, rgba) items of one part: its coloured pieces when it carries sub-shapes (r4 boards, lib.Part.subs), else
    the part in its one colour."""
    if getattr(p, "subs", None):
        return [(s, _shade(c)) for sub in p.subs for s, c in sub["pieces"]]
    return [(p.shape, colour(p))]


def parts_items(parts):
    return [it for p in parts if p.shape is not None for it in part_items(p)]


def tris(shape, tol=0.08, ang=0.12):
    vs, ts = shape.tessellate(tol, ang)
    if not ts:
        return np.zeros((0, 3, 3))
    v = np.array([(q.x, q.y, q.z) for q in vs])
    return v[np.array(ts)]


def _raster(T, C, W, H, zbuf, img):
    """Z-buffer fill of projected triangles T (n, 3, 3: px, py, depth towards the viewer) with flat colours C (n, 3)."""
    x0 = np.floor(T[:, :, 0].min(1)).astype(int)
    x1 = np.ceil(T[:, :, 0].max(1)).astype(int)
    y0 = np.floor(T[:, :, 1].min(1)).astype(int)
    y1 = np.ceil(T[:, :, 1].max(1)).astype(int)
    keep = (x1 >= 0) & (x0 < W) & (y1 >= 0) & (y0 < H)
    small = keep & ((x1 - x0) <= 1) & ((y1 - y0) <= 1)
    # tiny triangles: splat the centroid (far first, so the nearest one is written last)
    if small.any():
        c = T[small].mean(1)
        o = np.argsort(c[:, 2])
        xi = np.clip(np.round(c[o, 0]).astype(int), 0, W - 1)
        yi = np.clip(np.round(c[o, 1]).astype(int), 0, H - 1)
        z = c[o, 2]
        ok = z > zbuf[yi, xi]
        # duplicates: the last write wins and o is sorted far to near
        zbuf[yi[ok], xi[ok]] = z[ok]
        img[yi[ok], xi[ok]] = C[small][o][ok]
    for i in np.nonzero(keep & ~small)[0]:
        ax, ay = max(x0[i], 0), max(y0[i], 0)
        bx, by = min(x1[i], W - 1), min(y1[i], H - 1)
        if bx < ax or by < ay:
            continue
        (p0, p1, p2) = T[i]
        xs, ys = np.meshgrid(np.arange(ax, bx + 1) + 0.0, np.arange(ay, by + 1) + 0.0)
        d = (p1[1] - p2[1]) * (p0[0] - p2[0]) + (p2[0] - p1[0]) * (p0[1] - p2[1])
        if abs(d) < 1e-12:
            continue
        l0 = ((p1[1] - p2[1]) * (xs - p2[0]) + (p2[0] - p1[0]) * (ys - p2[1])) / d
        l1 = ((p2[1] - p0[1]) * (xs - p2[0]) + (p0[0] - p2[0]) * (ys - p2[1])) / d
        l2 = 1.0 - l0 - l1
        m = (l0 >= -1e-6) & (l1 >= -1e-6) & (l2 >= -1e-6)
        if not m.any():
            continue
        z = l0 * p0[2] + l1 * p1[2] + l2 * p2[2]
        sub = zbuf[ay:by + 1, ax:bx + 1]
        m &= z > sub
        sub[m] = z[m]
        img[ay:by + 1, ax:bx + 1][m] = C[i]


def view_axes(elev, azim):
    """Unit vectors (towards the viewer d, screen right, screen up) of an orthographic view from (elev, azim) degrees."""
    e, a = np.radians(elev), np.radians(azim)
    d = np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
    up = np.array([0, 0, 1.0]) - d * d[2]
    up /= np.linalg.norm(up)
    return d, np.cross(up, d), up


def frame(elev, azim, centre, half_w, aspect=0.75):
    """xlim, ylim of a picture of width 2 half_w (mm) centred on the 3D point centre, for draw()."""
    d, right, up = view_axes(elev, azim)
    c = np.array(centre, dtype=float)
    x, y = c @ right, c @ up
    return (x - half_w, x + half_w), (y - half_w * aspect, y + half_w * aspect)


def draw(items, path, elev, azim, title, size=(12, 9), dpi=110, xlim=None, ylim=None, tol=0.08, ang=0.12, light_from=None):
    """items: list of (shape, rgba); alpha < 1 is drawn as a see-through layer over the opaque picture.
    Orthographic view from (elev, azim) degrees; z-buffered flat shading. tol, ang: tessellation (smaller for close-ups);
    light_from: direction of the second light (default from above; give a negative z for views from below)."""
    d, right, up = view_axes(elev, azim)
    light = 0.55 * d + 0.45 * np.array(light_from or [0.3, -0.4, 0.85])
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
        n[(n @ d) < 0] *= -1                                                          # two-sided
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
        _raster(px(np.concatenate(layers["opaque"][0])), np.concatenate(layers["opaque"][1]), W, H, zbuf, img)
    if layers["clear"][0]:
        gimg = np.ones((H, W, 3))
        gz = np.full((H, W), -1e9)
        _raster(px(np.concatenate(layers["clear"][0])), np.concatenate(layers["clear"][1]), W, H, gz, gimg)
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


LOWER_DZ = {"M-D05": 30, "BP-17": 45, "S3": 15, "S2": -12, "M-D02": -25, "S1": -40, "M-H01": 40, "G1": 20, "S7": 20,
            "M-H02": -45, "G2": -32, "G6": -45, "BP-50(lid)": -60, "M-C01": -95, "S4": -95, "S5": -95, "M-C02": -80,
            "BP-06": -125, "G8": -125, "M-C04": -150, "BP-05": -150, "G7": -150, "M-K01": -185, "BP-28": -185}
UPPER_DZ = {"drum": 0, "wheel": 40, "fan": 70, "fan-board": 95, "drum-top": 120, "head": 150, "pack": 170, "head-board": 195, "top": 215}


def upper_dz(p):
    if p.pn in ("M-FW02", "M-FW03", "M-FW05") or p.name in ("clamp-screws", "cup-screws"):
        return UPPER_DZ["wheel"]
    if p.pn in ("M-E02",) or p.name in ("fan-board-plugs", "fan-board-screws", "thermal-pad"):
        return UPPER_DZ["fan-board"]
    if p.name in ("head-cable", "supply-wires"):
        return UPPER_DZ["fan-board"]
    if p.pn in ("BP-52",):
        return UPPER_DZ["pack"]
    if p.pn in ("M-G02", "M-G03", "M-G06", "M-G07") or p.name in ("top-ring-screws", "cap-screws"):
        return UPPER_DZ["top"]
    if p.pn == "M-E01":
        return UPPER_DZ["head-board"]
    return UPPER_DZ.get(p.asm_with, 0)


def main(which):
    t0 = time.time()
    os.makedirs(OUT, exist_ok=True)
    parts, derived, _ = assembly.build(verbose=False)
    parts = [p for p in parts if not p.pn.startswith("KO-")]
    out = []
    if "lid" in which:
        out.append(draw(parts_items(parts), os.path.join(OUT, "P1_lid.png"), 28, -62,
                        "PanHalo P1, release r3 (29 Nov 2026): the whole lid, 3.0 mm glass, dia 329 x 127.6 mm, true colours"))
        print("  lid %.0f s" % (time.time() - t0))
    if "section" in which:
        cut = box(-400, 400, 0.0, 400, -200, 200)
        items = []
        for p in parts:
            try:
                s = p.shape.intersect(cut)
                if s.Volume() > 1e-6 or p.pn == "M-D01":
                    rgba = colour(p)
                    items.append((s, (rgba[0], rgba[1], rgba[2], 0.6 if p.pn == "M-D01" else 1.0)))
            except Exception:  # noqa
                pass
        out.append(draw(items, os.path.join(OUT, "P1_section.png"), 2, -90,
                        "Section through the axis (half y > 0, seen along +y): glass, rim, hub and nut, cartridge, drum, fan, head", size=(16, 8)))
        print("  section %.0f s" % (time.time() - t0))
    if "lower" in which:
        items = [(p.shape.translate(V(0, 0, LOWER_DZ.get(p.pn, 0))), colour(p)) for p in parts if p.group == "lid"]
        out.append(draw(items, os.path.join(OUT, "P1_lower_exploded.png"), 18, -62,
                        "Lower lid, exploded along the axis: top ring and screws, glass dome, seat ring and gaskets, hub, nut, nozzle ring, cap, carbon, filter, basket",
                        size=(12, 12)))
        print("  lower %.0f s" % (time.time() - t0))
    if "upper" in which:
        items = [(p.shape.translate(V(0, 0, upper_dz(p))), colour(p)) for p in parts if p.group != "lid"]
        out.append(draw(items, os.path.join(OUT, "P1_upper_exploded.png"), 15, -62,
                        "Upper lid, exploded: lower drum with guard and sleeves, wheel, motor and hat, fan board, drum top, head base, pack, head board, head cap with light arcs and USB cover",
                        size=(10, 14)))
        print("  upper %.0f s" % (time.time() - t0))
    if "closeups" in which or any(w.startswith("close_") for w in which):
        out += closeups(parts, derived, [w for w in which if w.startswith("close_")])
        print("  close-ups %.0f s" % (time.time() - t0))
    return out


HIDDEN_IN_HEAD = {"M-E02", "BP-50", "BP-30", "M-FW02", "M-FW03", "M-FW05", "M-T02", "BP-52", "M-G05", "BP-56", "M-S01", "M-S02"}


def closeups(parts, derived, only=()):
    """Close-ups of release r3 (brief 10.14): the head, the USB-C port closed and open, the collar from below, the rim band."""
    from lib import box as _box
    show = {}
    for D in derived.values():
        show.update((D or {}).get("show", {}))
    up_parts = [p for p in parts if p.group != "lid"]
    outside = [p for p in up_parts if p.pn not in HIDDEN_IN_HEAD and p.pn not in ("BP-54", "BP-55") and not (p.pn == "BP-16" and p.name != "collar-screws")]
    BELOW = [0.3, -0.4, -0.85]
    T = "PanHalo P1 r3, close-up: "
    jobs = []

    def it(ps, tol=0.02):
        return parts_items(ps)

    xl, yl = frame(38, -90, (0, 0, 46.0), 50)
    jobs.append(("close_1_head_from_above", lambda xl=xl, yl=yl: draw(it(outside), os.path.join(OUT, "P1_close_1_head_from_above.png"), 38, -90,
                 T + "head from above, cook's side: black head cap with the 18 light slits (the light arcs show through them), flush black screws, button, collar",
                 xlim=xl, ylim=yl, tol=0.02, ang=0.08)))
    xl, yl = frame(6, 90, (0, 0, 44.0), 46, 0.5)
    jobs.append(("close_2_usb_closed", lambda xl=xl, yl=yl: draw(it(outside), os.path.join(OUT, "P1_close_2_usb_side_cover_closed.png"), 6, 90,
                 T + "head from the USB side (+y), cover closed: the TPU cover sits flush in the rounded opening", xlim=xl, ylim=yl, tol=0.015, ang=0.06, size=(12, 6.5))))
    if "usb-cover-open" in show:
        op = show["usb-cover-open"]
        board = [p for p in parts if p.pn == "M-E01"]
        no_cover = [p for p in outside if p.pn != "M-G07"]
        xl2, yl2 = frame(12, 72, (0, 37.0, 46.5), 20, 0.75)
        jobs.append(("close_3_usb_open", lambda xl2=xl2, yl2=yl2: draw(it(no_cover + board) + [(op.shape, colour(op))], os.path.join(OUT, "P1_close_3_usb_side_cover_open.png"), 12, 72,
                     T + "USB-C port, cover open: it hangs below the port on its strap; the socket sits in a black surround", xlim=xl2, ylim=yl2, tol=0.008, ang=0.05, size=(11, 8.5))))
    top = [p for p in up_parts if p.pn == "M-T01" or (p.pn == "BP-18" and p.name == "collar-nuts")]
    head_ext = [p for p in outside if p.pn not in ("M-T01", "M-FW01", "M-F01", "M-F02", "BP-18", "BP-16", "BP-42", "BP-57")]

    def cut_above(ps, z):
        out = []
        for p in ps:
            try:
                x = p.shape.intersect(_box(-80, 80, -80, 80, z, 80))
                if x.Volume() > 1e-6:
                    out.append((x, colour(p)))
            except Exception:  # noqa
                pass
        return out
    xl, yl = frame(-30, -60, (0, 0, 36.0), 48)
    jobs.append(("close_4_collar_from_below", lambda xl=xl, yl=yl: draw(it(head_ext) + cut_above(top, 29.0), os.path.join(OUT, "P1_close_4_collar_from_below.png"), -30, -60,
                 T + "the collar from below (drum top cut away under z 29 to see it): one smooth ring with two lobes, no nut pocket shows; head underside",
                 xlim=xl, ylim=yl, tol=0.015, ang=0.06, light_from=BELOW)))
    rim = [p for p in parts if p.pn in ("M-D01", "M-D02", "M-D05", "BP-17", "S1", "S2", "S3")]
    a = np.radians(-62.0)
    xl, yl = frame(7, -62, (152.0 * np.cos(a), 152.0 * np.sin(a), -64.0), 45, 0.55)
    jobs.append(("close_5_rim_low", lambda xl=xl, yl=yl: draw(it(rim), os.path.join(OUT, "P1_close_5_rim_low_angle.png"), 7, -62,
                 T + "the rim from a low angle: one closed metal band (seat ring and top ring flush, a fine V-line between them), rounded brim, red pan silicone",
                 xlim=xl, ylim=yl, tol=0.03, ang=0.06, size=(12, 6.6))))
    done = []
    for name, f in jobs:
        if only and name not in only:
            continue
        t = time.time()
        done.append(f())
        print("  %s %.0f s" % (name, time.time() - t))
    return done


if __name__ == "__main__":
    main(sys.argv[1:] or ["lid", "section", "lower", "upper", "closeups"])
