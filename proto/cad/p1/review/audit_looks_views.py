"""P1 looks audit: re-make the audit pictures (review/audit_png/) from the model as it stands, same angles and zooms.

    python3 review/audit_looks_views.py                    all views into review/audit_png/
    python3 review/audit_looks_views.py --out DIR H N      only the views whose file name starts with H or N, into DIR

Flat-shaded orthographic pictures (renders_simple's z-buffer, no ray tracing). Colours: the parts' true colours as
ordered (est. where a maker's colour is not stated; silicones red as in the model); scheme "step" copies export.py's
colours. Parts are picked by part number and name, so the views still work after the fix job renumbers nothing.
Written for review/AUDIT_looks.md (29 Nov 2026). Changes no model file.
"""
import os
import sys
import time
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

import assembly  # noqa: E402
import renders_simple as rs  # noqa: E402

META, SHAPES = [], []


def load():
    parts, _, _ = assembly.build(verbose=False)
    for p in parts:
        if p.pn.startswith("KO-"):
            continue
        bb = p.shape.BoundingBox()
        META.append(dict(i=len(META), pn=p.pn, name=p.name, group=p.group, material=p.material, bought=p.bought,
                         asm_with=p.asm_with, bb=[bb.xmin, bb.xmax, bb.ymin, bb.ymax, bb.zmin, bb.zmax]))
        SHAPES.append(p.shape)


def pick(*keys):
    """indices of parts by 'PN' or 'PN:name'"""
    out = []
    for m in META:
        for k in keys:
            if (":" in k and k == m["pn"] + ":" + m["name"]) or k == m["pn"]:
                out.append(m["i"])
    return out


def where(f):
    return [m["i"] for m in META if f(m)]


TRUE = {   # true (as-ordered) colours; est. where the maker's colour is not stated
    "M-D01": (0.75, 0.88, 0.95, 0.22),
    "M-D02": (0.80, 0.81, 0.83, 1), "M-D05": (0.84, 0.85, 0.87, 1), "M-C04": (0.80, 0.81, 0.83, 1), "M-K01": (0.80, 0.81, 0.83, 1),
    "M-FW03": (0.80, 0.81, 0.83, 1), "M-FW05": (0.80, 0.81, 0.83, 1), "M-G05": (0.85, 0.86, 0.88, 1),
    "M-H01": (0.14, 0.14, 0.15, 1), "M-H02": (0.14, 0.14, 0.15, 1), "M-C01": (0.14, 0.14, 0.15, 1), "M-T02": (0.14, 0.14, 0.15, 1),
    "M-C02": (0.10, 0.10, 0.10, 1),
    "M-FW01": (0.25, 0.25, 0.27, 1), "M-F02": (0.25, 0.25, 0.27, 1), "M-T01": (0.25, 0.25, 0.27, 1), "M-G01": (0.25, 0.25, 0.27, 1),
    "M-G03": (0.25, 0.25, 0.27, 1), "M-FW02": (0.25, 0.25, 0.27, 1),
    "M-G02": (0.93, 0.93, 0.90, 1),
    "M-F01": (0.70, 0.71, 0.73, 1), "M-S01": (0.70, 0.71, 0.73, 1), "M-S02": (0.70, 0.71, 0.73, 1),
    "M-E01": (0.08, 0.08, 0.09, 1), "M-E02": (0.10, 0.40, 0.18, 1),
    "BP-05": (0.95, 0.95, 0.92, 1), "BP-06": (0.12, 0.12, 0.12, 1), "BP-28": (0.66, 0.67, 0.69, 1),
    "BP-50": (0.30, 0.30, 0.33, 1), "BP-52": (0.55, 0.60, 0.75, 1), "BP-30": (0.55, 0.55, 0.60, 1), "BP-56": (0.85, 0.85, 0.88, 1),
    "BP-54": (0.92, 0.92, 0.88, 1), "BP-55": (0.75, 0.15, 0.12, 1),
}


def colour(m, scheme="true"):
    if scheme == "step":
        mat = m["material"].lower()
        for k, c in {"glass": (0.80, 0.92, 1.0, 0.35), "silicone": (0.85, 0.30, 0.20, 1.0), "polycarbonate": (0.95, 0.95, 0.95, 0.8)}.items():
            if k in mat:
                return c
        if m["bought"]:
            return (0.55, 0.35, 0.75, 1.0)
        return {"lid": (0.78, 0.80, 0.84, 1.0), "puck": (0.16, 0.16, 0.18, 1.0), "board": (0.10, 0.45, 0.20, 1.0)}[m["group"]]
    if m["pn"] in TRUE:
        return TRUE[m["pn"]]
    mat = m["material"].lower()
    if "silicone" in mat:
        return (0.72, 0.32, 0.24, 1)
    if "a2" in mat or "stainless" in mat:
        return (0.70, 0.71, 0.73, 1)
    return (0.6, 0.6, 0.6, 1)


def draw(items, path, elev, azim, title, size=(12, 9), dpi=110, xlim=None, ylim=None):
    from renders_simple import _raster, tris as _t
    import renders_simple as _rs
    """items: list of (shape, rgba); alpha < 1 is drawn as a see-through layer over the opaque picture.
    Orthographic view from (elev, azim) degrees; z-buffered flat shading."""
    e, a = np.radians(elev), np.radians(azim)
    d = np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])         # towards the viewer
    up = np.array([0, 0, 1.0]) - d * d[2]
    up /= np.linalg.norm(up)
    right = np.cross(up, d)
    light = 0.55 * d + 0.45 * np.array([0.3, -0.4, 0.85 if elev >= 0 else -0.85])
    light /= np.linalg.norm(light)
    layers = {"opaque": ([], []), "clear": ([], [])}
    for shape, rgba in items:
        T = _rs.tris(shape)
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




_T, _C = {}, {}
TOL = [0.08]
_orig_tris = rs.tris


def _tris(s, tol=0.08):
    k = (id(s), TOL[0])
    if k not in _T:
        _T[k] = _orig_tris(s, TOL[0])
    return _T[k]


rs.tris = _tris


def clipped(i, clip):
    k = (i, clip)
    if k not in _C:
        s = SHAPES[i]
        if clip is None:
            _C[k] = s
        else:
            ang, box6 = (clip[0], clip[1:]) if len(clip) == 7 else (0.0, clip)
            x0, x1, y0, y1, z0, z1 = box6
            b = cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))
            if ang:
                b = b.rotate(V(0, 0, 0), V(0, 0, 1), ang)
            try:
                _C[k] = s.intersect(b)
            except Exception:  # noqa
                _C[k] = None
    return _C[k]


def proj(elev, azim, pt):
    e, a = np.radians(elev), np.radians(azim)
    d = np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
    up = np.array([0, 0, 1.0]) - d * d[2]
    up /= np.linalg.norm(up)
    right = np.cross(up, d)
    p = np.array(pt, float)
    return p @ right, p @ up


def view(out, fn, elev, azim, title, sel=None, focus=None, hw=None, aspect=0.75, clip=None, scheme="true", tol=0.05,
         size=(12, 9), dpi=110, alpha=None, rbox=None):
    TOL[0] = tol
    items = []
    for i in (sel if sel is not None else range(len(META))):
        m = META[i]
        if rbox is not None:
            b = m["bb"]
            if b[1] < rbox[0] or b[0] > rbox[1] or b[3] < rbox[2] or b[2] > rbox[3] or b[5] < rbox[4] or b[4] > rbox[5]:
                continue
        s = clipped(i, clip)
        if s is None:
            continue
        try:
            if s.Volume() < 1e-6 and m["pn"] != "M-D01":
                continue
        except Exception:  # noqa
            pass
        c = list(colour(m, scheme))
        if alpha and m["pn"] in alpha:
            c[3] = alpha[m["pn"]]
        items.append((s, tuple(c)))
    xlim = ylim = None
    if focus is not None:
        fx, fy = proj(elev, azim, focus)
        xlim, ylim = (fx - hw, fx + hw), (fy - hw * aspect, fy + hw * aspect)
    draw(items, os.path.join(out, fn), elev, azim, title, size=size, dpi=dpi, xlim=xlim, ylim=ylim)
    print("  wrote", fn, flush=True)


def pol(r, a, z):
    return (r * cos(radians(a)), r * sin(radians(a)), z)


def near(r, a, d, z0, z1):
    x, y, _ = pol(r, a, 0)
    return (x - d, x + d, y - d, y + d, z0, z1)


def views():
    UP = (-75, 75, -75, 75, -10, 60)
    HEAD = (-50, 50, -50, 50, 25, 60)
    CEN = (-110, 110, -110, 110, -80, 60)
    RIMB = near(150, 252, 40, -80, -50)
    LOWER = where(lambda m: m["group"] == "lid")
    CART = where(lambda m: m["group"] == "lid" and m["asm_with"] not in ("rim", "rim-tube"))
    PUCK_NO_HEAD = where(lambda m: m["group"] != "lid" and m["asm_with"] not in ("head", "head-board", "cables"))
    T01, CNUTS = pick("M-T01"), pick("BP-18:collar-nuts")
    return [
        ("A01_lid_front_cook_side.png", 18, 252, "Whole lid from the cook's side (azim 252 deg, LOCK side), true colours", dict(tol=0.2)),
        ("A02_lid_right.png", 18, 342, "Whole lid from azim 342 deg, true colours", dict(tol=0.2)),
        ("A03_lid_back_usb_side.png", 18, 72, "Whole lid from azim 72 deg (USB side, +y at 90 deg), true colours", dict(tol=0.2)),
        ("A04_lid_left.png", 18, 162, "Whole lid from azim 162 deg, true colours", dict(tol=0.2)),
        ("A05_lid_below.png", -55, 252, "Whole lid from below (elev -55), true colours, lit from below: S1, rim lips, glass, cartridge cap, basket", dict(tol=0.2)),
        ("A06_lid_STEP_colours.png", 28, 252, "Whole lid in the colours and see-through settings of the exported STEP (as the founder sees it)", dict(tol=0.2, scheme="step")),
        ("A07_lid_side_elev0.png", 0, 252, "Whole lid, side elevation (elev 0) from the cook's side: proportion and line", dict(tol=0.2)),
        ("H01_head_top_cook_side.png", 50, 252, "Head from above, cook's side: top ring, button cap, 4 M2 screws", dict(focus=(0, 0, 46), hw=50, rbox=HEAD)),
        ("H02_head_top_plan.png", 88, 252, "Head in plan (from above)", dict(focus=(0, 0, 50), hw=46, rbox=HEAD, aspect=1.0, size=(9, 9))),
        ("H03_head_side_usb.png", 4, 90, "Head side at +y (90 deg): the USB-C opening in the shell M-G01", dict(focus=(0, 40, 46), hw=26, rbox=HEAD)),
        ("H04_usb_close_angle.png", 14, 62, "USB-C opening close-up, from 62 deg / elev 14", dict(focus=(0, 40, 49), hw=12, rbox=HEAD)),
        ("H05_usb_section.png", 0, 180, "Section x = 0 through the USB-C socket (seen from -x): shell, ring, board, socket", dict(focus=(0, 36, 48), hw=12, rbox=HEAD, clip=(0, 100, -100, 100, -100, 100))),
        ("H06_head_underside_gap.png", -22, 252, "Finger gap under the head from below (elev -22), cook's side", dict(focus=(0, 0, 34), hw=50, rbox=UP)),
        ("H07_head_section_axis.png", 0, 270, "Section y = 0 through the head, neck and drum (half y > 0, seen from -y)", dict(focus=(0, 0, 33), hw=66, rbox=UP, clip=(-100, 100, 0, 100, -100, 100), aspect=0.5, size=(14, 7))),
        ("H08_ring_screw_close.png", 40, 252, "Top-ring screw and ring edge close-up at (-24.7, -24.7)", dict(focus=(-24.7, -24.7, 54.0), hw=10, rbox=HEAD)),
        ("H09_head_shadow_line.png", 14, 300, "Lines between shell, top ring and button cap at 300 deg, elev 14", dict(focus=pol(33, 300, 53.0), hw=12, rbox=HEAD)),
        ("H10_head_STEP_colours.png", 40, 252, "Head in the exported STEP's colours", dict(scheme="step", focus=(0, 0, 47), hw=48, rbox=HEAD)),
        ("H11_usb_plan_section.png", 88, 270, "Plan section at z 49.25 (USB-C centre), shell and head board only, +y up", dict(sel=pick("M-G01", "M-E01"), focus=(0, 37, 49.25), hw=12, clip=(-100, 100, -100, 100, -100, 49.25), tol=0.03)),
        ("N01_finger_gap_side.png", 0, 252, "Neck and collar in the finger gap, side elevation from the cook's side", dict(focus=(0, 0, 32), hw=48, rbox=UP)),
        ("N02_collar_underside_cutaway.png", -35, 290, "Collar underside: drum top M-T01 with the skin cut away below z 29 (bosses, pockets, nuts)", dict(sel=T01 + CNUTS, focus=(0, 0, 34), hw=40, clip=(-100, 100, -100, 100, 29, 100))),
        ("N03_collar_top_head_off.png", 35, 252, "Collar top with the head lifted off", dict(sel=PUCK_NO_HEAD, focus=(0, 0, 30), hw=45)),
        ("N04_collar_boss_section.png", 0, 0, "Section x = 16 through the collar boss at (16, 26.5), seen from +x", dict(focus=(16, 27, 34), hw=12, rbox=(0, 40, 0, 45, 20, 50), clip=(-100, 16, -100, 100, -100, 100))),
        ("N05_collar_boss_low_angle.png", -8, 59, "Collar boss at 59 deg from a low angle (elev -8)", dict(focus=pol(31, 59, 33.5), hw=12, rbox=UP)),
        ("N06_drum_top_alone_below.png", -50, 252, "Drum top M-T01 alone from below", dict(sel=T01, focus=(0, 0, 25), hw=66)),
        ("N07_drum_top_alone_below_collar.png", -40, 300, "Drum top M-T01 alone from below, close on the collar", dict(sel=T01 + CNUTS, focus=(0, 0, 32), hw=40, tol=0.04)),
        ("D01_puck_cook_side.png", 30, 252, "Drum, drum top and head from the cook's side", dict(focus=(0, 0, 25), hw=70, rbox=UP)),
        ("D02_lock_text.png", 55, 252, "LOCK text and arrow on the drum top as seen from the cook's side", dict(focus=pol(48, 252, 26.6), hw=14, rbox=UP)),
        ("D03_lock_text_plan.png", 88, 252, "LOCK text in plan, image 'up' = away from the cook", dict(focus=pol(48, 252, 26.6), hw=14, rbox=UP, aspect=1.0, size=(9, 9))),
        ("D04_seam_outside.png", 3, 252, "Seam between drum top M-T01 and lower drum M-FW01, outside, elev 3", dict(focus=pol(61.5, 252, 16), hw=12, rbox=UP)),
        ("D05_seam_section.png", 0, 270, "Section y = 0 at r 50-65: seam, column, foot", dict(focus=(56, 0, 12), hw=16, rbox=UP, clip=(-100, 100, 0, 100, -100, 100))),
        ("D06_drum_edge_top.png", 25, 200, "Drum top edge R4 and crown, from 200 deg", dict(focus=pol(56, 200, 24), hw=16, rbox=UP)),
        ("F01_drum_foot.png", 8, 252, "Lower drum's foot on the glass, outside, elev 8", dict(focus=pol(60, 252, 2), hw=14, rbox=(-80, 80, -80, 80, -20, 30))),
        ("F02_foot_section.png", 0, 270, "Section y = 0 at the foot: drum skirt, glass, hub (seen from -y)", dict(focus=(56, 0, 0), hw=14, rbox=(-80, 80, -80, 80, -20, 30), clip=(-100, 100, 0, 100, -100, 100))),
        ("F03_puck_underside_through_glass.png", -60, 252, "Underside of the puck through the glass hole (everything below the glass hidden)", dict(sel=pick("M-D01") + PUCK_NO_HEAD, focus=(0, 0, 5), hw=70, alpha={"M-D01": 0.15})),
        ("R01_rim_outside.png", 12, 252, "Rim outside from the cook's side", dict(focus=pol(150, 252, -66), hw=32, rbox=RIMB)),
        ("R02_rim_side_elev0.png", 1, 255, "Rim side elevation at a boss (255 deg)", dict(focus=pol(152, 255, -66), hw=22, rbox=RIMB)),
        ("R03_rim_inside_through_glass.png", 30, 72, "Rim from inside, through the glass (looking out at 252 deg)", dict(focus=pol(143, 252, -64), hw=26, rbox=RIMB)),
        ("R04_rim_underside.png", -45, 252, "Rim underside: S1 pan silicone, lips, web", dict(focus=pol(150, 252, -71), hw=30, rbox=RIMB)),
        ("R05_rim_section_boss.png", 0, 165, "Rim section through the boss at 255 deg", dict(focus=pol(148, 255, -66), hw=16, rbox=near(150, 255, 30, -80, -50), clip=(255, -300, 300, 0, 300, -200, 200))),
        ("R06_rim_section_between.png", 0, 150, "Rim section between bosses at 240 deg", dict(focus=pol(148, 240, -66), hw=16, rbox=near(150, 240, 30, -80, -50), clip=(240, -300, 300, 0, 300, -200, 200))),
        ("R07_rim_screw_close.png", 45, 252, "Rim screw head in the top ring at 255 deg", dict(focus=pol(148, 255, -59.3), hw=8, rbox=near(148, 255, 20, -80, -50))),
        ("U01_hub_through_glass.png", 40, 252, "Centre through the glass from above, puck in place", dict(focus=(0, 0, -8), hw=95, rbox=CEN, tol=0.08)),
        ("U02_hub_puck_off.png", 40, 252, "Centre with the puck lifted off: glass hole, hub and lugs, nut, cap", dict(sel=LOWER, focus=(0, 0, -8), hw=95, rbox=CEN, tol=0.08)),
        ("U03_hub_close_through_glass.png", 25, 252, "Hub, nut and cap edge through the glass, close-up at 252 deg", dict(focus=pol(62, 252, -6), hw=22, rbox=CEN)),
        ("U04_hub_lug_close.png", 35, 252, "Hub top and glass hole edge with the puck off, close-up", dict(sel=LOWER, focus=pol(46, 252, 0), hw=16, rbox=CEN)),
        ("U05_cap_lock_text_puck_off.png", 60, 180, "Cartridge cap's LOCK text at 180 deg through the glass, puck off", dict(sel=LOWER, focus=(-58, 0, -12), hw=16, tol=0.04)),
        ("U06_cap_lock_text_alone.png", 60, 180, "Cartridge cap M-C01 alone at 180 deg", dict(sel=pick("M-C01"), focus=(-58, 0, -12), hw=16, tol=0.04)),
        ("U07_cap_lock_text_plan.png", 88, 180, "Cartridge cap M-C01 alone in plan at 180 deg; image up = towards the axis", dict(sel=pick("M-C01"), focus=(-58, 0, -15), hw=12, tol=0.03)),
        ("K01_cartridge_below.png", -75, 252, "Cartridge and basket from below (elev -75)", dict(focus=(0, 0, -35), hw=95, rbox=CEN, tol=0.08)),
        ("K02_cartridge_below_side.png", -18, 252, "Cartridge and basket from below the side (elev -18)", dict(sel=CART, focus=(0, 0, -22), hw=90, tol=0.08)),
        ("K03_lower_section_axis.png", 0, 270, "Section y = 0 of the whole lid (half y > 0, seen from -y)", dict(focus=(0, 0, -20), hw=170, clip=(-400, 400, 0, 400, -200, 200), aspect=0.5, size=(16, 8), tol=0.08)),
        ("K04_basket_close_below.png", -35, 252, "Basket and cap edge close-up from below", dict(sel=CART, focus=pol(70, 252, -30), hw=25)),
        ("K05_cap_edge_through_glass.png", 20, 180, "Cartridge cap edge features seen through the glass at 180 deg", dict(focus=pol(72, 180, -15), hw=20, rbox=CEN)),
    ]


def main(argv):
    out = os.path.join(HERE, "audit_png")
    if "--out" in argv:
        k = argv.index("--out")
        out = argv[k + 1]
        argv = argv[:k] + argv[k + 2:]
    os.makedirs(out, exist_ok=True)
    t0 = time.time()
    load()
    for fn, e, a, ti, kw in views():
        if argv and not any(fn.startswith(w) for w in argv):
            continue
        view(out, fn, e, a, ti, **kw)
    print("  done in %.0f s" % (time.time() - t0))


if __name__ == "__main__":
    main(sys.argv[1:])
