"""Very simple supplier drawings: one landscape page per machined part that has threads (and the two size-only pages of
brief 10.54 item 5). Each page: the part's outline from its STEP file, one plain leader arrow per thread (or key size), the
callout text, and one title line. Nothing else.

    python3 build/threads/make_thread_drawings.py            all pages
    python3 build/threads/make_thread_drawings.py M-H01      one page

Reads one STEP file at a time (proto/cad/p1/out/step/) and the callout texts from threads.csv next to this script.
Does not build the CAD model.
"""
import csv
import math
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Arc, Polygon  # noqa: E402

import cadquery as cq  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
STEP = os.path.join(ROOT, "proto", "cad", "p1", "out", "step")
DATE = "1 Dec 2026"
INK = "#000000"
FS = 10.5          # callout text size (pt)

AL = "Aluminium 6061-T6, %s anodise (Type II, no bead blasting)"
AL651 = "Aluminium 6061-T651, %s anodise (Type II, no bead blasting)"


def P(deg, r):
    return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))


def to_view(direction, xy):
    x, y = xy
    return (x, -y) if direction == "bottom" else (x, y)


# --------------------------------------------------------------------------------------------- the pages
# view: (direction, title, (xmin, xmax), (ymin, ymax)); direction "top" (x, y), "bottom" (x, -y), "front" (x, z),
#       "section" (x, z: the faces cut by the plane y = 0); optional boxes: the views' places on the page (figure fractions)
# callout: (view index, id in threads.csv, arrow tip, text position (x, y) in the view, text alignment); the tip is (x, y) in the view,
#          ("r", R): on the circle of radius R round the axis, on the line from the axis to the text (a radial leader),
#          or None: on the drill circle of the first tapped hole, towards the text
# dim: (view index, id, (x_part, x, y1, y2): vertical size y1 to y2 measured at x, extension lines from x_part, text position, alignment)
# hdim: (view index, id, (x1, x2, y): a size across from x1 to x2 at height y, text position (centred))
# marks: thread symbols. ("hole", view, [(x, y)...], r_major): 3/4 thin arc at the major diameter round a tapped hole;
#        ("ext", view, x_minor, z0, z1): thin lines at the minor diameter of an external thread seen from the side;
#        ("int", view, r_major): 3/4 thin arc at the major diameter of an internal thread seen along its axis;
#        ("circle", view, r): thin chain line of a hole circle.
_hd = P(-15.0, 148.15)                          # M-D05 / M-D02 hole at -15 deg (world); seen from below its y flips
_hb = (_hd[0], -_hd[1])
PAGES = {
    "M-D05": dict(name="top-ring", title="Top ring", step="P1_M-D05_top-ring_r4.step", mat=AL651 % "clear", file="M-D05_top-ring_threads.pdf",
                  views=[("bottom", "Seen from below", (-215, 215), (-170, 170)),
                         ("bottom", "Detail: one boss, seen from below", (_hb[0] - 9, _hb[0] + 9), (_hb[1] - 7, _hb[1] + 7))],
                  callouts=[(1, "T", (_hb[0] - 1.25 * math.cos(math.radians(40)), _hb[1] + 1.25 * math.sin(math.radians(40))),
                             (_hb[0] - 8.5, _hb[1] + 5.0), "left"),
                            (0, "C", ("r", 148.15), (95, -165), "left")],
                  marks=[("hole", 1, [_hb], 1.5), ("hole", 0, [to_view("bottom", P(-15 + 30 * k, 148.15)) for k in range(12)], 1.5), ("circle", 0, 148.15)]),
    "M-H01": dict(name="hub", title="Hub", step="P1_M-H01_hub_r4.step", mat=AL % "black", file="M-H01_hub_threads.pdf",
                  views=[("front", "Side view", (-160, 160), (-45, 31)), ("top", "Seen from above", (-75, 75), (-78, 72))],
                  boxes=[[0.02, 0.62, 0.96, 0.32], [0.02, 0.08, 0.96, 0.50]],
                  callouts=[(0, "A", (43.785, -4.5), (55, -25), "left"),
                            (1, "C", ("r", 36.25), (-38, -74), "left")],
                  dims=[(0, "E", (-56.2, -62.0, 5.3, 8.3), (-66.0, 6.8), "right")],
                  marks=[("ext", 0, 42.88, -7.0, 0.5)]),
    "M-H02": dict(name="clamp-nut", title="Clamp nut", step="P1_M-H02_clamp-nut_r3.step", mat=AL % "black", file="M-H02_clamp-nut_threads.pdf",
                  views=[("bottom", "Seen from below", (-125, 125), (-80, 80))],
                  callouts=[(0, "A", ("r", 42.99), (-122, 72), "left"),
                            (0, "C", None, (40, -72), "left")],
                  marks=[("int", 0, 43.8)], holes_bottom=[P(5, 42.9), P(105, 42.9), P(235, 42.9)], hole_mark=1.5, hole_callout=(1, 0)),
    "M-T02": dict(name="hat", title="Hat", step="P1_M-T02_hat_r3.step", mat=AL % "black" + "; threads masked", file="M-T02_hat_threads.pdf",
                  views=[("top", "Seen from above", (-52, 52), (-34, 34))],
                  callouts=[(0, "D", None, (28, 26), "left")],
                  holes_top=[P(15, 21.0), P(135, 21.0), P(255, 21.0)], hole_mark=1.5, hole_callout=(0, 0)),
    "M-FW03": dict(name="hub-cup", title="Hub cup", step="P1_M-FW03_hub-cup_r3.step", mat=AL % "black" + "; bore and threads masked",
                   file="M-FW03_hub-cup_threads.pdf",
                   views=[("top", "Seen from above", (-38, 38), (-25, 25))],
                   callouts=[(0, "D", None, (20, 19), "left")],
                   holes_top=[P(0, 17.0), P(120, 17.0), P(240, 17.0)], hole_mark=1.0, hole_callout=(0, 0)),
    "M-D02": dict(name="seat-ring", title="Seat ring (no threads)", step="P1_M-D02_seat-ring_r4.step", mat=AL651 % "clear",
                  file="M-D02_seat-ring_size.pdf",
                  views=[("top", "Seen from above", (-230, 230), (-180, 180))],
                  callouts=[(0, "D", ("r", 148.15), (104, -180), "left")],
                  marks=[("circle", 0, 148.15)]),
    "M-F02": dict(name="pilot-sleeve", title="Pilot sleeve (no threads)", step="P1_M-F02_pilot-sleeve_r4.step", mat=AL % "black",
                  file="M-F02_pilot-sleeve_size.pdf",
                  views=[("section", "Cut through the middle (side view)", (-50, 50), (-2, 14)), ("top", "Seen from above", (-50, 50), (-44, 44))],
                  boxes=[[0.04, 0.55, 0.92, 0.38], [0.30, 0.13, 0.40, 0.36]],
                  hdims=[(0, "A", (-36.3, 36.3, 3.5), (0, 6.2))]),
}


def callout_texts():
    t = {}
    with open(os.path.join(HERE, "threads.csv"), newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            t[(r["pn"], r["id"])] = r["callout"].replace("|", "\n")
    return t


# --------------------------------------------------------------------------------------------- outline (hidden lines removed)
def view_edges(shape, direction):
    """Visible edges and silhouettes, projected with OCC's hidden-line removal (as lid_drawings.plan_edges does)."""
    from OCP.gp import gp_Ax2, gp_Dir, gp_Pnt
    from OCP.HLRAlgo import HLRAlgo_Projector
    from OCP.HLRBRep import HLRBRep_Algo, HLRBRep_HLRToShape
    n = {"top": (0, 0, 1), "bottom": (0, 0, -1), "front": (0, -1, 0)}[direction]
    ax2 = gp_Ax2(gp_Pnt(0, 0, 0), gp_Dir(*n), gp_Dir(1, 0, 0))   # x stays x; top: y = y; bottom: y = -y; front: y = z
    algo = HLRBRep_Algo()
    algo.Add(shape.wrapped)
    algo.Projector(HLRAlgo_Projector(ax2))
    algo.Update()
    algo.Hide()
    h = HLRBRep_HLRToShape(algo)
    out = []
    for comp in (h.VCompound(), h.OutLineVCompound()):
        if comp is None or comp.IsNull():
            continue
        for e in cq.Shape.cast(comp).Edges():
            try:
                k = 1 if e.geomType() == "LINE" else max(24, int(e.Length() / 0.5))
                out.append([e.positionAt(i / float(k)) for i in range(k + 1)])
            except Exception:  # noqa
                continue
    return out


def section_polys(shape):
    """Faces cut by the plane y = 0 (a turned part's profile on both sides of the axis), as (x, z) polygons."""
    slab = cq.Solid.makeBox(800, 0.01, 800, pnt=cq.Vector(-400, -0.005, -400))
    out = []
    for f in shape.intersect(slab).Faces():
        try:
            if abs(f.normalAt().y) < 0.9 or abs(abs(f.Center().y) - 0.005) > 1e-4 or f.Center().y < 0:
                continue
        except Exception:  # noqa
            continue
        segs = []
        for e in f.outerWire().Edges():
            k = 1 if e.geomType() == "LINE" else 16
            segs.append([e.positionAt(i / float(k)) for i in range(k + 1)])
        pts = list(segs.pop(0))
        while segs:                                   # chain the edges end to end (a face's edges come in no order)
            best = min(range(len(segs)), key=lambda i: min((segs[i][0] - pts[-1]).Length, (segs[i][-1] - pts[-1]).Length))
            q = segs.pop(best)
            pts += (q if (q[0] - pts[-1]).Length <= (q[-1] - pts[-1]).Length else q[::-1])[1:]
        out.append([(p.x, p.z) for p in pts])
    return out


# --------------------------------------------------------------------------------------------- one page
def page(pn, texts, outdir):
    sp = PAGES[pn]
    shape = cq.importers.importStep(os.path.join(STEP, sp["step"])).val()
    fig = plt.figure(figsize=(11.69, 8.27))                       # A4 landscape
    nv = len(sp["views"])
    if "boxes" in sp:
        boxes = sp["boxes"]
    elif nv == 1:
        boxes = [[0.04, 0.12, 0.92, 0.82]]
    else:
        boxes = [[0.02, 0.12, 0.55, 0.82], [0.60, 0.12, 0.38, 0.82]]
    axes = []
    cache = {}
    for i, (d, ttl, xl, yl) in enumerate(sp["views"]):
        ax = fig.add_axes(boxes[i])
        if d == "section":
            for poly in section_polys(shape):
                ax.add_patch(Polygon(poly, closed=True, facecolor="#e6e6e6", edgecolor=INK, lw=0.6))
        else:
            ed = cache.setdefault(d, view_edges(shape, d))
            for pts in ed:
                ax.plot([q.x for q in pts], [q.y for q in pts], color=INK, lw=0.5)
        ax.set_xlim(*xl)
        ax.set_ylim(*yl)
        ax.set_aspect("equal", adjustable="box")
        ax.axis("off")
        ax.patch.set_visible(False)
        ax.set_title(ttl, fontsize=10, loc="left")
        axes.append((ax, d))

    # thread symbols (standard: thin 3/4 circle at the major diameter round a tapped hole; thin lines at the root of an outside thread)
    marks = list(sp.get("marks", []))
    for key, d in (("holes_top", "top"), ("holes_bottom", "bottom")):
        if key in sp:
            for vi in range(nv):
                marks.append(("hole", vi, [to_view(d, c) for c in sp[key]], sp["hole_mark"]))
    for m in marks:
        ax, d = axes[m[1]]
        if m[0] == "hole":
            for c in m[2]:
                ax.add_patch(Arc(c, 2 * m[3], 2 * m[3], theta1=0, theta2=270, color=INK, lw=0.4))
        elif m[0] == "ext":
            for sx in (-1, 1):
                ax.plot([sx * m[2]] * 2, [m[3], m[4]], color=INK, lw=0.35)
        elif m[0] == "int":
            ax.add_patch(Arc((0, 0), 2 * m[2], 2 * m[2], theta1=0, theta2=270, color=INK, lw=0.4))
        elif m[0] == "circle":
            ax.add_patch(Arc((0, 0), 2 * m[2], 2 * m[2], theta1=0, theta2=360, color=INK, lw=0.35, ls=(0, (12, 3, 2, 3))))

    arrow = dict(arrowstyle="-|>", color=INK, lw=0.7, mutation_scale=11, shrinkA=2, shrinkB=0)
    for vi, cid, tip, txt_xy, ha in sp.get("callouts", []):
        ax, d = axes[vi]
        if tip is None:                                           # first tapped hole of the list: tip on its drill circle, towards the text
            src = sp.get("holes_top") or sp.get("holes_bottom")
            dd = "top" if "holes_top" in sp else "bottom"
            c = to_view(dd, src[sp["hole_callout"][1]])
            r = {"M-FW03": 0.8}.get(pn, 1.25)
            a = math.atan2(txt_xy[1] - c[1], txt_xy[0] - c[0])
            tip = (c[0] + r * math.cos(a), c[1] + r * math.sin(a))
        elif tip[0] == "r":
            a = math.atan2(txt_xy[1], txt_xy[0])
            tip = (tip[1] * math.cos(a), tip[1] * math.sin(a))
        ax.annotate(texts[(pn, cid)], xy=tip, xytext=txt_xy, fontsize=FS, ha=ha, va="center", color=INK,
                    arrowprops=dict(arrow, relpos=(0.0 if ha == "left" else 1.0, 0.5)))
    small = dict(arrowstyle="-|>", color=INK, lw=0.6, mutation_scale=9, shrinkA=0, shrinkB=0)
    for vi, cid, (xe, x, y1, y2), txt_xy, ha in sp.get("dims", []):          # small vertical size: arrows from outside
        ax, d = axes[vi]
        for y in (y1, y2):
            ax.plot([xe, x - 1.5], [y, y], color=INK, lw=0.4)               # extension lines from the part
        ax.annotate("", xy=(x, y1), xytext=(x, y1 - 6), arrowprops=small)
        ax.annotate("", xy=(x, y2), xytext=(x, y2 + 6), arrowprops=small)
        ax.text(txt_xy[0], txt_xy[1], texts[(pn, cid)], fontsize=FS, ha=ha, va="center", color=INK)
    for vi, cid, (x1, x2, y), txt_xy in sp.get("hdims", []):               # diameter across a cut: arrows to both faces
        ax, d = axes[vi]
        ax.annotate("", xy=(x1, y), xytext=(x2, y), arrowprops=dict(arrowstyle="<|-|>", color=INK, lw=0.6, mutation_scale=11, shrinkA=0, shrinkB=0))
        ax.text(txt_xy[0], txt_xy[1], texts[(pn, cid)], fontsize=FS, ha="center", va="center", color=INK)

    fig.text(0.03, 0.04, "%s  %s    |    %s    |    Units: mm. Everything else as the STEP file.    |    %s"
             % (pn, sp["title"], sp["mat"], DATE), fontsize=9, ha="left", va="bottom")
    out = os.path.join(outdir, sp["file"])
    fig.savefig(out, format="pdf", metadata={"CreationDate": None})   # same bytes on every run
    plt.close(fig)
    del shape
    return out


def write_index(outdir):
    whats = {"M-D05": "12x M3x0.5 - 6H blind (full thread 6.5 min); screw circle dia 296.30 +-0.05",
             "M-H01": "M87.6x1.5 - 6g external (pitch dia 86.49 0/-0.16); register dia 72.50 0/-0.05; lugs 3.00 +-0.05 thick",
             "M-H02": "M87.6x1.5 - 6H internal (pitch dia 86.73 +0.21/0); 3x M3x0.5 - 6H from below",
             "M-T02": "3x M3x0.5 - 6H blind (full thread 3.7)",
             "M-FW03": "3x M2x0.4 - 6H through",
             "M-D02": "no threads; screw circle dia 296.30 +-0.05 (pair with M-D05)",
             "M-F02": "no threads; bore dia 72.60 +0.05/0 after anodising"}
    with open(os.path.join(outdir, "index.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["pn", "name", "file", "what"])
        for pn, sp in PAGES.items():
            w.writerow([pn, sp["name"], sp["file"], whats[pn]])


def main(only=None):
    texts = callout_texts()
    for pn in (only or PAGES):
        print(page(pn, texts, HERE))
    write_index(HERE)


if __name__ == "__main__":
    main(sys.argv[1:] or None)
