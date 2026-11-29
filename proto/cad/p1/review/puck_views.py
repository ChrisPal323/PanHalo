"""P1 upper lid: before-and-after pictures for brief 10.14 items 1 to 3 (head cap with light slits, USB-C port and cover,
drum-top collar, LOCK text).

    python3 review/puck_views.py save-before   writes today's upper-lid solids to review/after_png/before_brep_puck/ (run once, before the change)
    python3 review/puck_views.py before        pictures of the saved 'before' solids   -> review/after_png/puck_before_*.png
    python3 review/puck_views.py after         pictures of the model as it stands now  -> review/after_png/puck_after_*.png
    python3 review/puck_views.py after P01 P05 only the views whose name starts with P01 or P05

Flat-shaded orthographic pictures (renders_simple's z-buffer; no ray tracing), true colours from part_style.py.
Views from below are lit from below. Only the upper lid's modules and the boards are built.
"""
import json
import os
import sys
import time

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
from lib import box, cylinder  # noqa: E402

OUT = os.path.join(HERE, "after_png")
BREP = os.path.join(OUT, "before_brep_puck")
MODULES = ["puck_drum", "puck_top", "puck_fan", "puck_head", "harness", "boards"]


class Rec:
    def __init__(self, pn, name, material, process, group, shape, bought=False):
        self.pn, self.name, self.material, self.process, self.group, self.shape, self.bought = pn, name, material, process, group, shape, bought


def build_now():
    import importlib
    from params import P
    out = []
    for m in MODULES:
        ps, D = importlib.import_module(m).build(P)
        for p in ps:
            out.append(Rec(p.pn, p.name, p.material, p.process, p.group, p.shape, p.bought))
        for v in (D or {}).get("show", {}).values():              # e.g. the USB cover drawn open (not in the assembly, not exported)
            out.append(Rec(v.pn, v.name + "@variant", v.material, v.process, v.group, v.shape, v.bought))
    return out


def save_before():
    os.makedirs(BREP, exist_ok=True)
    idx = []
    for r in build_now():
        fn = "%s__%s.brep" % (r.pn.replace("/", "-"), r.name)
        r.shape.exportBrep(os.path.join(BREP, fn))
        idx.append(dict(pn=r.pn, name=r.name, material=r.material, process=r.process, group=r.group, bought=r.bought, file=fn))
        print("  saved", fn)
    json.dump(idx, open(os.path.join(BREP, "index.json"), "w"), indent=1)


def load_before():
    out = []
    for d in json.load(open(os.path.join(BREP, "index.json"))):
        out.append(Rec(d["pn"], d["name"], d["material"], d["process"], d["group"], cq.Shape.importBrep(os.path.join(BREP, d["file"])), d["bought"]))
    return out


def colour(r, before):
    """True colours (part_style.py); black parts are drawn dark grey so that their edges can be seen."""
    try:
        import part_style
        c = part_style.colour_of(r)
    except Exception:  # noqa
        c = rs.colour(r)
    if r.process == "PCB" and r.pn == "M-E01":
        c = (0.08, 0.08, 0.08, 1.0)
    return c



def tris(shape, tol, ang):
    vs, ts = shape.tessellate(tol, ang)
    if not ts:
        return np.zeros((0, 3, 3))
    v = np.array([(q.x, q.y, q.z) for q in vs])
    return v[np.array(ts)]


def draw(items, path, elev, azim, title, size=(11, 8), dpi=110, xlim=None, ylim=None, tol=0.02, ang=0.05, light_from=None):
    """Flat-shaded orthographic picture (renders_simple's z-buffer): light from below for views from below, finer mesh."""
    e, a = np.radians(elev), np.radians(azim)
    d = np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
    up = np.array([0, 0, 1.0]) - d * d[2]
    up /= np.linalg.norm(up)
    right = np.cross(up, d)
    light = 0.55 * d + 0.45 * np.array(light_from or [0.3, -0.4, 0.85 if elev >= 0 else -0.85])
    light /= np.linalg.norm(light)
    Ts, Cs = [], []
    for it in items:
        shape, rgba = it[0], it[1]
        T = tris(shape, it[2] if len(it) > 2 else tol, ang)
        if len(T) == 0:
            continue
        n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])
        ln = np.linalg.norm(n, axis=1)
        ok = ln > 1e-12
        T, n = T[ok], n[ok] / ln[ok][:, None]
        n[(n @ d) < 0] *= -1
        sh = 0.30 + 0.70 * np.clip(n @ light, 0, 1)
        Ts.append(np.stack([T @ right, T @ up, T @ d], axis=-1))
        Cs.append(np.array(rgba[:3])[None, :] * sh[:, None])
    allp = np.concatenate(Ts).reshape(-1, 3)
    xa = xlim or (allp[:, 0].min() - 3, allp[:, 0].max() + 3)
    ya = ylim or (allp[:, 1].min() - 3, allp[:, 1].max() + 3)
    W = int(size[0] * dpi)
    s = W / (xa[1] - xa[0])
    H = int((ya[1] - ya[0]) * s) + 1
    img = np.ones((H, W, 3))
    zbuf = np.full((H, W), -1e9)
    Q = np.concatenate(Ts)
    Q[:, :, 0] = (Q[:, :, 0] - xa[0]) * s
    Q[:, :, 1] = (ya[1] - Q[:, :, 1]) * s
    rs._raster(Q, np.concatenate(Cs), W, H, zbuf, img)
    fig = plt.figure(figsize=(W / dpi, H / dpi + 0.4), dpi=dpi)
    ax = fig.add_axes([0, 0, 1, H / (H + 0.4 * dpi)])
    ax.imshow(np.clip(img, 0, 1), interpolation="bilinear")
    ax.axis("off")
    fig.text(0.01, 1 - 0.2 * dpi / (H + 0.4 * dpi), title, fontsize=10, va="center")
    fig.savefig(path, facecolor="white")
    plt.close(fig)
    return path


HEAD = {"M-G01", "M-G02", "M-G03", "M-G05", "M-G06", "M-G07", "M-E01", "BP-52", "BP-56", "BP-57", "BP-59", "BP-16", "M-S02", "BP-55", "BP-54"}
DRUM = {"M-T01", "M-FW01"}


def views(recs, tag, only=None, grey=False):
    """recs: list of Rec. tag: 'before' or 'after'."""
    before = tag == "before"

    def col(r):
        c = colour(r, before)
        if grey and c[0] < 0.3 and c[1] < 0.3:                       # lighter nylon for checking shapes (not a true-colour picture)
            c = (0.50 + c[0], 0.50 + c[1], 0.52 + c[2], 1.0)
        elif max(c[:3]) < 0.22:                                      # black parts are drawn dark grey so that their edges can be seen
            c = (c[0] + 0.10, c[1] + 0.10, c[2] + 0.11, 1.0)
        return (c[0], c[1], c[2], 1.0)

    def pick(pred):
        return [(r.shape, col(r), 0.08 if r.pn in ("M-E01", "BP-54", "BP-55", "BP-52") else 0.02) for r in recs if pred(r) and "@variant" not in r.name
                and not (r.pn == "BP-59" and r.name not in ("top-ring-screws", "cap-screws", "post-nuts")) and not (r.pn == "BP-16" and r.name != "collar-screws")
                and not (r.pn == "BP-57" and "head" not in r.name and "floor" not in r.name) and not (r.pn in ("BP-54", "BP-55") and "fan" in r.name)]

    def cut(items, tool):
        out = []
        for it in items:
            try:
                x = it[0].intersect(tool)
                if x.Volume() > 1e-6:
                    out.append((x,) + tuple(it[1:]))
            except Exception:  # noqa
                pass
        return out
    head = pick(lambda r: r.pn in HEAD)
    EXT = {"M-G01", "M-G02", "M-G03", "M-G06", "M-G07"}
    ext = pick(lambda r: r.pn in EXT or (r.pn == "BP-59" and r.name in ("top-ring-screws", "cap-screws")))      # what is seen from outside
    top = pick(lambda r: r.pn == "M-T01")
    drum = pick(lambda r: r.pn in DRUM)
    nuts = pick(lambda r: r.pn == "BP-18" and r.name == "collar-nuts")
    var = {r.name: r for r in recs if "@variant" in r.name}
    T = "%s: " % ("BEFORE (28 Nov)" if before else "AFTER (brief 10.14)")
    pre = "puck_%s_" % tag + ("grey_" if grey else "")
    V_ = [
        ("P01_head_top_cook_side", lambda: draw(ext + drum, os.path.join(OUT, pre + "P01_head_top_cook_side.png"), 38, -90,
                                                 T + "head from above, cook's side (-y): cap, light slits, screws, button", xlim=(-52, 52), ylim=(-2, 72))),
        ("P02_head_top_plan", lambda: draw(ext + pick(lambda r: r.pn == "M-E01"), os.path.join(OUT, pre + "P02_head_top_plan.png"), 89.9, -90,
                                           T + "head in plan (up = the USB side, +y), with the head board under it", xlim=(-43, 43), ylim=(-43, 43), size=(9, 9))),
        ("P03_head_usb_side", lambda: draw(head + drum + nuts, os.path.join(OUT, pre + "P03_head_usb_side.png"), 4, 90,
                                           T + "head from the USB side (+y), eye level", xlim=(-48, 48), ylim=(22, 60))),
        ("P04_usb_close", lambda: draw(head, os.path.join(OUT, pre + "P04_usb_close.png"), 12, 68,
                                       T + "USB-C port, close", xlim=(-24, 24), ylim=(28, 62), tol=0.01)),
        ("P06_head_underside_grip", lambda: draw(ext + drum + nuts, os.path.join(OUT, pre + "P06_head_underside_grip.png"), -14, 0,
                                                 T + "under the head from a grip side (+x), from below: collar, finger room", xlim=(-50, 50), ylim=(14, 54))),
        ("P07_collar_side_grip", lambda: draw(ext + drum + nuts, os.path.join(OUT, pre + "P07_collar_side_grip.png"), 0, 0,
                                              T + "side elevation from a grip side (+x): neck, collar, head", xlim=(-48, 48), ylim=(22, 58))),
        ("P08_collar_side_front", lambda: draw(ext + drum + nuts, os.path.join(OUT, pre + "P08_collar_side_front.png"), 0, -90,
                                               T + "side elevation from the cook's side (-y): neck, collar, head", xlim=(-48, 48), ylim=(22, 58))),
        ("P09_collar_underside", lambda: draw(cut(top + nuts, box(-60, 60, -60, 60, 29.0, 60)), os.path.join(OUT, pre + "P09_collar_underside.png"), -32, -62,
                                              T + "collar from below (drum top cut away below z 29)", tol=0.01)),
        ("P10_drum_top_cook_side", lambda: draw(drum + ext, os.path.join(OUT, pre + "P10_drum_top_cook_side.png"), 42, -90,
                                                T + "drum top from the cook's side: LOCK and arrow", xlim=(-66, 66), ylim=(-45, 60))),
        ("P11_lock_plan", lambda: draw(cut(top, box(-30, 30, -62, -34, 20, 30)), os.path.join(OUT, pre + "P11_lock_plan.png"), 89.9, -90,
                                       T + "LOCK and arrow in plan (the cook stands at the bottom of the picture)", tol=0.01, size=(10, 6), light_from=[0.6, 0.5, 0.6])),
        ("P12_section_x0", lambda: draw(cut(head + top + nuts, box(-60, 0.0, -60, 60, 20, 60)), os.path.join(OUT, pre + "P12_section_x0.png"), 0, 0,
                                        T + "section x = 0 (through the USB socket at the right), half x < 0, seen from +x", xlim=(-45, 45), ylim=(24, 58), size=(13, 6))),
        ("P13_section_y0", lambda: draw(cut(head + top + nuts, box(-60, 60, 0.0, 60, 20, 60)), os.path.join(OUT, pre + "P13_section_y0.png"), 0, -90,
                                        T + "section y = 0 (through the grip sides), half y > 0, seen from -y", xlim=(-45, 45), ylim=(24, 58), size=(13, 6))),
        ("P14_head_below", lambda: draw(ext + top + nuts, os.path.join(OUT, pre + "P14_head_below.png"), -55, -90,
                                        T + "head and collar from below, cook's side (drum top shown)", xlim=(-66, 66), ylim=(-62, 40))),
        ("P16_slit_section", lambda: draw(cut(head, box(30.0, 42.0, 3.774, 12.0, 49.0, 56.0)),
                                          os.path.join(OUT, pre + "P16_slit_section.png"), 0, -90, T + "section y = 3.77 through the LED D4 (6 deg) and its slit, seen from -y: "
                                          "board, LED, diffuser arc with its window, the slit in the cap", tol=0.004, size=(12, 6))),
        ("P18_head_collar_from_below", lambda: draw(ext + cut(top + nuts, box(-60, 60, -60, 60, 29.0, 60)), os.path.join(OUT, pre + "P18_head_collar_from_below.png"),
                                                    -30, -60, T + "head and collar from below (drum top cut away below z 29): the head's underside, the collar ring and its lobes",
                                                    tol=0.01, light_from=[0.3, -0.4, -0.85])),
        ("P17_cap_underside", lambda: draw(pick(lambda r: r.pn in ("M-G02", "M-G06", "M-G03")), os.path.join(OUT, pre + "P17_cap_underside.png"), -60, -90,
                                           T + "head cap from below (board, base and pack left out): light arcs in their pockets, bosses, button cap", tol=0.01, light_from=[0.3, -0.4, -0.85])),
    ]
    if not before and "usb-cover-open@variant" in var:
        import puck_head
        boot, shell = puck_head.usb_plug_envelope()
        op = var["usb-cover-open@variant"]
        head_no_cover = pick(lambda r: r.pn in HEAD and r.pn != "M-G07")
        V_ += [
            ("P05_usb_open", lambda: draw(head_no_cover + [(op.shape, col(op))], os.path.join(OUT, pre + "P05_usb_open.png"), 12, 68,
                                          T + "USB-C port with the cover open (hanging on its strap)", xlim=(-24, 24), ylim=(28, 62), tol=0.01)),
            ("P05b_usb_open_plug", lambda: draw(head_no_cover + [(op.shape, col(op)), (boot, (0.75, 0.75, 0.78, 1.0)), (shell, (0.8, 0.8, 0.82, 1.0))],
                                                os.path.join(OUT, pre + "P05b_usb_open_plug.png"), 12, 68,
                                                T + "the same with a plug of the largest overmould (12.35 x 6.5) in the socket", xlim=(-24, 30), ylim=(24, 62), tol=0.01)),
            ("P15_port_inside", lambda: draw(cut(head_no_cover, box(-12, 12, -45, 45, 38, 56)), os.path.join(OUT, pre + "P15_port_inside.png"), 0, 90,
                                             T + "looking straight into the open port (cover not drawn; the head behind it drawn)", xlim=(-11, 11), ylim=(43, 56), tol=0.008, size=(10, 6))),
        ]
    done = []
    for name, f in V_:
        if only and not any(name.startswith(o) for o in only):
            continue
        t = time.time()
        try:
            done.append(f())
            print("  %-28s %.0f s" % (name, time.time() - t))
        except Exception as ex:  # noqa
            print("  %-28s FAILED: %s" % (name, ex))
    return done


if __name__ == "__main__":
    args = sys.argv[1:]
    grey = "--grey" in args
    args = [a for a in args if a != "--grey"]
    if args and args[0] == "save-before":
        t = time.time()
        save_before()
        print("saved in %.0f s" % (time.time() - t))
    elif args and args[0] in ("before", "after"):
        recs = load_before() if args[0] == "before" else build_now()
        views(recs, args[0], args[1:] or None, grey)
    else:
        print(__doc__)
