"""PanHalo P1 - lower lid: 2D drawings for the order (PDF, A3) and flat patterns (DXF) of the sheet parts.

    python3 lid_drawings.py            every drawing into drawings/ (and DXF of the sheet parts)
    python3 lid_drawings.py M-H02      one part

A drawing for the machining shop must state every thread in full (tapped holes are modelled at tap-drill size), the tolerances that are tighter
than ISO 2768-m, the finish and the remark "NO bead blasting" [brief 10.8 item 4; R9 1, 7; lid 2.1]. The machining shop programs from the STEP
file; the drawing carries what the STEP cannot: tolerances, threads, finish, inspection. Each drawing has: a section through the
part (cut where its local features are), a plan view (hidden lines removed), the critical dimensions drawn on the section with
letters that point to the table, the table of toleranced features, the notes and the title block.
"""
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Polygon as MPoly  # noqa: E402

import cadquery as cq  # noqa: E402

from lib import section_rz  # noqa: E402
from params import P  # noqa: E402

OUT = os.path.join(HERE, "drawings")
DATE = "1 Dec 2026"
ISSUE = "drawing issue C (release r4, brief 10.15 to 10.45)"


def _issue(pn, name):
    """Title-block text: the part's release revision (revision.py) and the drawing issue."""
    import revision
    r = revision.rev(pn, name)
    if r == "r4":
        return "release r4 (part changed or new in r4), drawing issue C"
    return "release r4 (part unchanged since %s), drawing issue %s" % (r, "B" if r == "r3" else "A")
REMARK_AL = "Anodise only (Type II), NO bead blasting. Please do not blast: thin walls and small threads. Colour: %s. Coating 8 to 12 um wanted; the shop's standard film for the colour is accepted."
GENERAL = ["Units mm. Sizes without a tolerance: ISO 2768-m. Break every outside edge 0.2 to 0.3; inside corners R0.5 unless stated. Where a "
           "cutter's own radius decides a corner (deep pockets, undercut slots), that radius is in the STEP file and in the table.",
           "The STEP file is the geometry; this drawing adds tolerances, threads, finish and inspection.",
           "Tapped holes are modelled at tap-drill size in the STEP file; the thread is stated here."]


# ============================================================================================ geometry to 2D
def _edges_xy(shape, n=24):
    out = []
    for e in shape.Edges():
        try:
            k = 1 if e.geomType() == "LINE" else max(n, int(e.Length() / 0.8))
            pts = [e.positionAt(i / float(k)) for i in range(k + 1)]
        except Exception:  # noqa
            continue
        out.append(pts)
    return out


def plot_section(ax, shape, deg, mirror=False, fc="#d8dde3", ec="#222222", lw=0.6):
    """Half section of the solid at angle deg, plotted in (r, z); mirror draws it at -r (the other half of a full section)."""
    s = section_rz(shape, deg)
    c, sn = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    sg = -1.0 if mirror else 1.0
    for f in s.Faces():
        w = f.outerWire()
        xy = [(sg * (p.x * c + p.y * sn), p.z) for p in _ordered(w, 16)]         # in order round the wire, so that the hatch fills the cut face
        ax.add_patch(MPoly(xy, closed=True, facecolor=fc, edgecolor="none", hatch="////", lw=0.0, zorder=1))
        for iw in list(f.innerWires()):
            ax.add_patch(MPoly([(sg * (p.x * c + p.y * sn), p.z) for p in _ordered(iw, 16)], closed=True, facecolor="white", edgecolor="none", lw=0.0, zorder=1.5))
        for iw in [f.outerWire()] + list(f.innerWires()):
            for e in iw.Edges():
                k = 16 if e.geomType() != "LINE" else 1
                q = [e.positionAt(i / float(k)) for i in range(k + 1)]
                ax.plot([sg * (p.x * c + p.y * sn) for p in q], [p.z for p in q], color=ec, lw=lw, zorder=2)


def plot_cut(ax, shape, kind, at, fc="#d8dde3", ec="#222222", lw=0.6):
    """Flat cut of the solid: kind 'z' = horizontal cut at height at (drawn in x, y, seen from above); kind 'y' = cut by the vertical
    plane y = at (drawn in x, z). The cut faces are hatched."""
    from lib import box as _box
    if kind == "z":
        slab = _box(-400, 400, -400, 400, at - 0.005, at + 0.005)
        get = lambda q: (q.x, q.y)  # noqa: E731
        keep = lambda f: abs(f.normalAt().z) > 0.9 and abs(f.Center().z - at - 0.005) < 1e-4  # noqa: E731
    else:
        slab = _box(-400, 400, at - 0.005, at + 0.005, -400, 400)
        get = lambda q: (q.x, q.z)  # noqa: E731
        keep = lambda f: abs(f.normalAt().y) > 0.9 and abs(f.Center().y - at - 0.005) < 1e-4  # noqa: E731
    s = shape.intersect(slab)
    for f in s.Faces():
        try:
            if not keep(f):
                continue
        except Exception:  # noqa
            continue
        w = f.outerWire()
        pts = []
        for e in w.Edges():
            k = 24 if e.geomType() != "LINE" else 1
            pts += [e.positionAt(i / float(k)) for i in range(k + 1)]
        ax.add_patch(MPoly([get(q) for q in _ordered(w)], closed=True, facecolor=fc, edgecolor="none", hatch="////", lw=0.0, zorder=1))
        for iw in list(f.innerWires()):
            ax.add_patch(MPoly([get(q) for q in _ordered(iw)], closed=True, facecolor="white", edgecolor="none", lw=0.0, zorder=1.5))
        for iw in [f.outerWire()] + list(f.innerWires()):
            for e in iw.Edges():
                k = 24 if e.geomType() != "LINE" else 1
                q = [e.positionAt(i / float(k)) for i in range(k + 1)]
                ax.plot([get(u)[0] for u in q], [get(u)[1] for u in q], color=ec, lw=lw, zorder=2)


def _ordered(wire, n=24):
    """Points round a wire in order (edges of a face's wire come unordered)."""
    try:
        w = cq.Wire.assembleEdges(wire.Edges())
        edges = w.Edges()
    except Exception:  # noqa
        edges = wire.Edges()
    segs = []
    for e in edges:
        k = n if e.geomType() != "LINE" else 1
        segs.append([e.positionAt(i / float(k)) for i in range(k + 1)])
    out = list(segs.pop(0))
    while segs:
        tail = out[-1]
        best, bi, rev = 1e9, 0, False
        for i, sg in enumerate(segs):
            d0 = (sg[0] - tail).Length
            d1 = (sg[-1] - tail).Length
            if d0 < best:
                best, bi, rev = d0, i, False
            if d1 < best:
                best, bi, rev = d1, i, True
        sg = segs.pop(bi)
        out += (sg[::-1] if rev else sg)[1:]
    return out


def plan_edges(shape, top=True):
    """Visible edges seen from above (or below), by OCC hidden-line removal."""
    from OCP.gp import gp_Ax2, gp_Dir, gp_Pnt
    from OCP.HLRAlgo import HLRAlgo_Projector
    from OCP.HLRBRep import HLRBRep_Algo, HLRBRep_HLRToShape
    algo = HLRBRep_Algo()
    algo.Add(shape.wrapped)
    algo.Projector(HLRAlgo_Projector(gp_Ax2(gp_Pnt(0, 0, 0), gp_Dir(0, 0, 1 if top else -1))))
    algo.Update()
    algo.Hide()
    h = HLRBRep_HLRToShape(algo)
    out = []
    for comp in (h.VCompound(), h.OutLineVCompound()):
        if comp is None or comp.IsNull():
            continue
        out += _edges_xy(cq.Shape.cast(comp), 20)
    return out


def plot_plan(ax, shape, top=True, lw=0.35):
    for pts in plan_edges(shape, top):
        ax.plot([p.x for p in pts], [p.y for p in pts], color="#222222", lw=lw)
    ax.set_aspect("equal")
    ax.axis("off")


# ============================================================================================ annotation helpers
def dim(ax, p1, p2, off, text, ori="h", fs=6.5):
    """Linear dimension between p1 and p2 (data coordinates), offset off, horizontal ('h') or vertical ('v')."""
    (x1, y1), (x2, y2) = p1, p2
    kw = dict(color="#0b3d91", lw=0.45)
    if ori == "h":
        y = max(y1, y2) + off if off > 0 else min(y1, y2) + off
        ax.plot([x1, x1], [y1, y], **kw)
        ax.plot([x2, x2], [y2, y], **kw)
        ax.annotate("", xy=(x1, y), xytext=(x2, y), arrowprops=dict(arrowstyle="<|-|>", lw=0.45, color="#0b3d91", mutation_scale=6))
        ax.text(0.5 * (x1 + x2), y, text, ha="center", va="bottom", fontsize=fs, color="#0b3d91",
                bbox=dict(boxstyle="square,pad=0.05", fc="white", ec="none", alpha=0.8))
    else:
        x = max(x1, x2) + off if off > 0 else min(x1, x2) + off
        ax.plot([x1, x], [y1, y1], **kw)
        ax.plot([x2, x], [y2, y2], **kw)
        ax.annotate("", xy=(x, y1), xytext=(x, y2), arrowprops=dict(arrowstyle="<|-|>", lw=0.45, color="#0b3d91", mutation_scale=6))
        ax.text(x, 0.5 * (y1 + y2), text, ha="left", va="center", fontsize=fs, color="#0b3d91", rotation=90,
                bbox=dict(boxstyle="square,pad=0.05", fc="white", ec="none", alpha=0.8))


def balloon(ax, xy, label, dxy=(16, 16), fs=7):
    ax.annotate(label, xy=xy, xytext=dxy, textcoords="offset points", fontsize=fs, ha="center", va="center", color="#8b0000",
                arrowprops=dict(arrowstyle="-", lw=0.4, color="#8b0000"),
                bbox=dict(boxstyle="circle,pad=0.15", fc="white", ec="#8b0000", lw=0.5), zorder=5)


def table(ax, rows, col_w=(0.05, 0.36, 0.25, 0.34), fs=6.8, title="Toleranced features"):
    """Table of toleranced features. A long table is set a little smaller so that every row stays on the sheet."""
    ax.axis("off")
    ax.text(0.0, 1.0, title, fontsize=7.5, weight="bold", va="top", transform=ax.transAxes)
    xs = [sum(col_w[:i]) for i in range(len(col_w))]
    # the axes box is about 6.4 in wide and its height is known: wrap by characters per column at the font size
    bb = ax.get_position()
    fig_w, fig_h = ax.figure.get_size_inches()
    w_in, h_in = bb.width * fig_w, bb.height * fig_h

    def layout(fs_):
        per_in = 72.0 / (0.52 * fs_)                       # characters per inch at this size (est., sans serif)
        wrapped, lines = [], 0
        for r in rows:
            cells = [_wrap(str(c), max(6, int(w * w_in * per_in))) for w, c in zip(col_w, r)]
            n = max(c.count("\n") + 1 for c in cells)
            wrapped.append((cells, n))
            lines += n
        line_h = 1.25 * fs_ / 72.0 / h_in                   # one text line in axes units
        need = 0.05 + 0.045 + lines * line_h + len(rows) * 0.35 * line_h
        return wrapped, line_h, need
    for fs_ in (fs, 6.4, 6.0, 5.6, 5.2, 4.8, 4.4):
        wrapped, line_h, need = layout(fs_)
        if need <= 0.99:
            break
    y = 0.95
    for x, h in zip(xs, ("", "Feature", "Size", "Tolerance / note")):
        ax.text(x, y, h, fontsize=fs_, weight="bold", va="top", transform=ax.transAxes)
    y -= 0.045
    for cells, n in wrapped:
        for x, c in zip(xs, cells):
            ax.text(x, y, c, fontsize=fs_, va="top", transform=ax.transAxes)
        y -= (n + 0.35) * line_h


def _wrap(s, n):
    import textwrap
    return "\n".join(textwrap.wrap(s, max(n, 10))) or s


def notes_box(ax, notes, fs=7.0, wrap=150):
    """Numbered notes; wrap = characters per line that fit the box (150 for the 0.58 wide box, 100 for a sheet drawing's 0.33)."""
    ax.axis("off")
    ax.text(0.0, 1.0, "Notes", fontsize=7.5, weight="bold", va="top", transform=ax.transAxes)
    y = 0.90
    for i, n in enumerate(notes, 1):
        t = _wrap("%d. %s" % (i, n), wrap)
        ax.text(0.0, y, t, fontsize=fs, va="top", transform=ax.transAxes)
        y -= 0.085 * (t.count("\n") + 1) + 0.01


def title_block(fig, pn, name, material, finish, qty, process, mass, extra=""):
    ax = fig.add_axes([0.62, 0.015, 0.37, 0.13])
    ax.axis("off")
    ax.add_patch(plt.Rectangle((0, 0), 1, 1, fill=False, lw=0.8, transform=ax.transAxes))
    rows = [("Part", "%s  %s" % (pn, name)), ("Process", process), ("Material", material), ("Finish", finish),
            ("Quantity", str(qty)), ("Mass (CAD)", "%.1f g" % mass), ("Project", "PanHalo P1, %s, %s" % (_issue(pn, name), DATE)),
            ("Units / views", "mm; section and plan view; first-angle not used (views labelled)")]
    if extra:
        rows.append(("Gate", extra))
    for i, (k, v) in enumerate(rows):
        y = 0.94 - i * 0.105
        ax.text(0.01, y, k, fontsize=6.5, weight="bold", va="top", transform=ax.transAxes)
        ax.text(0.17, y, _wrap(v, 95), fontsize=6.5, va="top", transform=ax.transAxes)


# ============================================================================================ the drawings
GATE = "G3: order only after a lid factory has confirmed the dome's section in writing (brief 10.9)"



def rim_notes(pn):
    """Notes of the rim's two drawings, issue C (round r4; R4_rim.md section 7; rim_check F1, F5; geometry audit GR-1, GR-2). Short, because
    the notes box holds about ten lines; every size and tolerance is in the table."""
    if pn == "M-D02":
        return ["Drawing issue C (round r4) replaces issue B. Screws now come from BELOW: 12 plain holes countersunk in the underside, NO THREADS. "
                "PAIR WITH M-D05: both screw circles dia 296.30 +-0.05, not negotiable (if not held, measure both circles and send the values).",
                "Before shipping: M-D05 drops into the channel and turns clockwise to its stop. Keep the 1.2 walls flat. Add one anodised offcut 40 x 40."]
    if pn == "M-D05":
        return ["Drawing issue C (round r4) replaces issue B: NO HOLES IN THE TOP FACE; screws come from below into blind threads in 12 bosses. "
                "PAIR WITH M-D02: both screw circles dia 296.30 +-0.05, not negotiable (if not held, measure both circles and send the values).",
                "TAPER AND PLUG TAPS ARE NOT ACCEPTABLE (thread mill or bottoming tap). Quote: confirm the method and the 0.80 least wall."]
    return []

def cart_notes(pn):
    """Notes of the cartridge package's two machined parts, issue C (round r4; R4_cartridge.md rev B; brief 10.32 item 7, 10.34 item 3,
    10.39 item 1; cart_check F5)."""
    if pn == "M-C01":
        return ["Drawing issue C (round r4) replaces issue B: chimney top outer edge chamfer 1.0 x 30 deg (row A); chimney bore dia 67.50 +0.10/0 (row A); "
                "neck under the shoulder thickened on the outside to dia 143.0 (row E). Nothing else changes.",
                "Thin ring, intended (r3 shape): the roof over the cartridge is 0.60 thick between the flat z -20.4 and the roof z -21.0, from r 68.55 to 69.2. "
                "Please confirm you can turn it (both faces carry a function and cannot move)."]
    if pn == "M-K01":
        return ["Drawing issue C (round r4) replaces issue B: a turned hook band dia 150.60 0/-0.1 x 2.0 on the rim's outside, z -25.2 to -27.2 (row F). "
                "Nothing else changes; the basket has no notch at its rim top other than the three key notches."]
    return []


def specs():
    th = P["thread"]
    from math import cos as _c, radians as _r, sin as _s
    import lid_rim
    pe = lid_rim.pocket_end_angles()                              # r4: the pocket's two ends differ (2.572 / 3.442 deg)
    rs = lid_rim.RS                                               # 148.15: the screw circle
    sx, sy = rs * _c(_r(15.0)), rs * _s(_r(15.0))                 # the screw at 15 deg, for the cuts and zooms of the rim parts
    sw_deg = 15.0 - math.degrees(5.0 / rs)                        # middle of the stop web (5.0 mm clockwise of the screw axis)
    swx, swy = rs * _c(_r(sw_deg)), rs * _s(_r(sw_deg))
    pk = 15.0 + math.degrees(9.0 / rs)                            # in the pocket after the screw
    pkx, pky = rs * _c(_r(pk)), rs * _s(_r(pk))
    kd, kt, ktr = P["keyseat"]
    txt = P["cart_lock_text"]
    return {
        "M-D02": dict(views=[(15.0, (138, 158), (-73.0, -58.5)), (sw_deg, (138, 158), (-73.0, -58.5)),
                             (("z", -65.0, "Cut at z -65 seen from above: the bay at the screw at 15 deg, its stop web (clockwise side) and the pockets"),
                              (sx - 11, sx + 11), (sy - 9, sy + 9)),
                             (("p", None, "Plan view from above, zoom at the screw at 15 deg: bay, pad, hole, stop web with its 0.7 break"),
                              (sx - 11, sx + 11), (sy - 9, sy + 9))],
                      plan=True, qty=2, colour="clear", gate=True, widths=[1.0, 1.0, 1.0, 1.0],
                      material="aluminium 6061-T651 plate 340 x 340 x 12", process="CNC milling, two set-ups (top; underside and recess from below)",
                      dims=[("v", (152.0, -69.8), (152.0, -61.32), 3.0, "8.48 +-0.05 (A)"),
                            ("v", (146.2, -69.8), (146.2, -68.55), -3.2, "1.25 (L)"),
                            ("h", (144.75, -71.0), (151.55, -71.0), -1.0, "dia 6.8 +0.1/0 (D)"),
                            ("h", (145.5, -61.32), (150.8, -61.32), 1.0, "5.3 (P)"),
                            ],
                      balloons=[("A", (144.9, -61.32), 0, (-22, 16)), ("B", (140.0, -70.4), 0, (-6, 26)), ("C", (144.3, -65.0), 0, (-24, 8)),
                                ("D", (148.15, -70.2), 0, (34, -12)), ("E", (141.5, -71.0), 0, (0, -22)), ("F", (152.0, -65.0), 0, (24, 10)),
                                ("G", (152.6, -69.2), 0, (24, -10)), ("L", (147.0, -68.55), 0, (-8, 22)), ("M", (145.6, -61.5), 0, (12, 26)),
                                ("N", (148.15, -65.0), 1, (0, 0)), ("A", (148.15, -61.32), 1, (0, 22)),
                                ("L", (sx, sy), 2, (20, 20)), ("N", (swx, swy), 2, (-26, -18)), ("J", (pkx, pky), 2, (18, -20)),
                                ("M", (sx - 0.9, sy + 2.9), 3, (-22, 18))],
                      rows=[("A", "Tops of the gland wall, the 12 stop webs and the outer wall, all in ONE plane (one facing cut): height above the web top", "8.48",
                             "+-0.05: the clamp's hard stop; the top ring M-D05 sits on all three"),
                            ("B", "Web, one plane with the land", "1.2", "+-0.1; underside z -71.0"),
                            ("C", "Gland wall r 144.3 to 145.5: inner face", "dia 288.6", "+-0.1, Ra 1.6"),
                            ("D", "12 holes THRU pad and web on dia 296.30 at 15 + 30k deg, countersunk 90 deg from the UNDERSIDE (recess side). NO THREADS",
                             "dia 3.4 / csk dia 6.8", "hole +0.1 / 0, circle dia 296.30 +-0.05 concentric with A within 0.05, each hole within dia 0.05 of "
                             "true position; countersink 90 +-1 deg to dia 6.8 +0.1 / 0, concentric with its hole within 0.05 (pick up on the holes). For the "
                             "bought McMaster-Carr 92125A128 (head dia 6.0 x 1.7): it sits 0.07 to 0.26 under the underside"),
                            ("E", "Underside", "flat 0.3", "restrained: pressed on a flat plate by 12 loads of 10 N on the stop webs (ISO 10579-NR)"),
                            ("F", "Band outside (outer wall r 150.8 to 152.0): DATUM A", "dia 304.00", "+-0.05, Ra 1.6: flush with M-D05; top outer edge 0.3 x 45 +-0.05"),
                            ("G", "Root where the band meets the brim", "R2.0", "+-0.3"),
                            ("H", "Brim's outer edge (a hand goes there)", "R1.0 above, R0.7 below", "+-0.2; blend, no step"),
                            ("P", "Channel faces between the two walls", "dia 291.00 / 301.60", "+-0.05 each, concentric with A within 0.05"),
                            ("L", "12 bays over pads: channel at full width from the stop web to the pocket; round end R2.65 centred on dia 296.30 at "
                                  "14.5746 + 30k deg (1.10 before each hole) within dia 0.05", "pad 1.25", "pad top 1.25 0 / -0.10 above the web top, from the "
                             "stop web to 4.0 past the hole's axis; bay floor R0.5"),
                            ("M", "Top edges of each bay (on both walls)", "0.5 x 45", "+0.1 / 0 (the top ring's boss root clears them); other channel edges 0.2"),
                            ("N", "12 stop webs at mid-channel, full height, on the clockwise side of each bay", "2.5", "+-0.2; the bay face's top edge 0.7 x 45 "
                             "+0.1 / 0 at its middle, running out to the bay's 0.5 at 80 deg either side"),
                            ("J", "12 pockets on r 148.15 to the web top; round-end centres 6.65 after and 8.90 before each screw axis (%.3f / %.3f deg)" % pe,
                             "5.3 x 8.48 deep", "ends R2.65 (full round), floor R0.5, top edges 0.2; cutter dia 5 or less"),
                            ("K", "12 breather slots across the outer wall's top at 0 + 30k deg", "3.0 x 0.3", "+-0.1; inside the joint's V"),
                            ("", "Edge lips; deburr", "1.2 x 1.0", "lips r 123.0-124.2 and 163.3-164.5; break pad steps and hole mouths on the pads 0.1 to 0.2"),
                            ("", "Rack marks", "-", "in the recess between the lips only")]),
        "M-D05": dict(views=[(15.0, (139, 155), (-69.2, -58.4)), (30.0, (137, 155), (-62.6, -58.4)),
                             (("z", -65.0, "Cut at z -65 seen from above: a stadium boss 4.80 x 7.00 with its blind M3 (screw at 15 deg)"),
                              (sx - 6, sx + 6), (sy - 5, sy + 5)),
                             (("p", None, "Plan view from below, zoom at the boss at 15 deg: root R0.5 all round, end chamfer, lead-in"),
                              (sx - 7, sx + 7), (sy - 6, sy + 6))],
                      plan=True, plan_top=False, qty=2, colour="clear", gate=True, widths=[1.0, 1.0, 1.0, 1.0],
                      material="aluminium 6061-T651 plate 320 x 320 x 10 (not laser-cut sheet)", process="CNC milling, two set-ups (underside; top)",
                      dims=[("v", (152.0, -61.32), (152.0, -59.32), 1.6, "2.00 +-0.05 (F)"),
                            ("v", (150.55, -68.32), (150.55, -61.32), 2.2, "7.00 0/-0.10 (C)"),
                            ("h", (145.75, -68.32), (150.55, -68.32), -0.6, "4.80 0/-0.05 (C)"),
                            ("v", (152.0, -61.32), (152.0, -59.32), 1.2, "2.00 (F)", 1)],
                      balloons=[("A", (139.0, -60.3), 0, (-10, 22)), ("B", (143.0, -59.32), 0, (0, 20)), ("C", (146.2, -66.0), 0, (-26, 6)),
                                ("R", (145.6, -61.45), 0, (-24, -14)), ("T", (148.15, -64.0), 0, (22, 26)), ("D", (152.0, -60.2), 0, (16, 18)),
                                ("E", (151.85, -61.17), 0, (16, -14)), ("B", (146.0, -59.32), 1, (0, 18)), ("T", (sx, sy), 2, (20, 18)),
                                ("C", (sx + 1.9, sy - 1.6), 2, (18, -18)), ("R", (sx - 2.6, sy - 0.8), 3, (-20, -16))],
                      rows=[("A", "Bore", "dia 278.0", "+0.2 / 0; lower inner edge R0.5, upper 0.6 x 45"),
                            ("B", "TOP FACE: THE SEEN FACE", "Ra 1.6", "no holes, no marks, no witness of the blind holes below; even machined finish"),
                            ("C", "12 bosses on the underside, slot shape (round ends R2.40), on dia 296.30 at 15 + 30k deg", "4.80 x 7.00 x 7.00 high",
                             "width 4.80 0 / -0.05 (radial), length 7.00 +-0.10, height 7.00 0 / -0.10; circle dia 296.30 +-0.05 concentric with A within "
                             "0.05, each within dia 0.05 of true position; end chamfer 0.3 x 45"),
                            ("R", "Root radius, all round every boss", "R0.5", "R0.5 +0.1 / 0 all round: no sharp corner"),
                            ("T", "12 x M3-6H blind at the centre of each boss (within dia 0.05)", "M3 x 0.5", "FULL THREAD 6.5 MIN from the boss end; tap drill "
                             "dia 2.5 118 deg: full diameter 0.30 MAX past the plate's underside (or flat-bottomed dia 2.5, 0.90 MAX); 0.85 MIN of metal "
                             "under the top face; lead-in 0.4 x 45. Gauge after anodising (plug or re-tap); acceptance: a McMaster-Carr 92125A128 (M3 x 8 flat "
                             "head) runs in by hand to the boss end at every boss. Rinse the holes after anodising"),
                            ("D", "Outside: DATUM A", "dia 304.00", "+-0.05: flush with the band of M-D02; Ra 1.6"),
                            ("E", "Lower outer edge", "0.3 x 45", "+-0.05: the joint's V-line with M-D02; upper outer edge R0.3"),
                            ("F", "Plate thickness", "2.00", "+-0.05; flat within 0.5")]),
        "M-H01": dict(views=[(240.0, (30, 60), (-9, 9.5)), (90.0, (30, 60), (-9, 9.5)), (30.0, (30, 60), (-9, 9.5)),
                             (("z", -2.0, "Cut at z -2 seen from above: annulus windows, corners R%.1f" % P["hub_window_R"]), (22, 46), (8, 32))],
                      plan=True, qty=2, colour="black", gate=True,
                      material="aluminium 6061-T6 bar", process="CNC turning and milling (thread milled)",
                      dims=[("v", (35.45, -7.0), (35.45, 3.7), -2.5, "10.7"), ("h", (36.25, 3.7), (44.2, 3.7), 1.6, "top flat r 36.25 to 44.2")],
                      balloons=[("A", (43.8, -3.0), 0, (26, -8)), ("B", (45.5, 3.7), 0, (30, 14)), ("C", (35.45, -2.0), 0, (-22, 10)), ("D", (43.0, -6.4), 0, (20, -14)),
                                ("E", (51.5, 3.6), 1), ("F", (48.0, 1.6), 0, (22, -24)),
                                ("G", (39.3, -1.0), 2), ("G", (39.3 * _c(_r(30.0)) + 2.2, 39.3 * _s(_r(30.0)) + 3.0), 3, (22, 18))],
                      rows=[("A", "Thread, custom: M87.6 x 1.5 external, 6g less 0.10 for anodising, z -7.0 to 0.5", "M87.6 x 1.5",
                             "major dia 87.57 0 / -0.24; pitch dia %.2f 0 / -0.16; root dia 85.76 max; relief groove dia 85.8 z 0.5-1.5. Please confirm you can thread-mill it. Fitted pair with M-H02: the nut must run on by hand over the full length after anodising" % th["ext_pitch"][0]),
                            ("B", "Hub top (the plungers' track and down-stop land), r 36.25 to 44.2 and the three tongues to r 51.6", "z 3.70",
                             "+-0.05 to the lugs' undersides (1.60 +-0.05 below them); ball track r 46.3-48.9 Ra 0.8; detent flank 15 +-1 deg x 1.5; ramp 9.4 deg"),
                            ("C", "Well bore; well rim turned outside as the pilot's register, z 0.9 to 3.70, 0.4 x 45 at its top", "dia 70.90; dia 72.50",
                             "+0.07 / 0; register 0 / -0.05, concentric with the thread within 0.05"),
                            ("D", "12 lock notches across the sleeve's end, every 30 deg from 0 deg", "2.2 x 1.2", "+0.1 / 0 wide; deburr (they cut the first thread turn)"),
                            ("E", "3 solid blocks at 90 (key, 22 deg wide), 205 and 330 deg (16 deg): post r 51.6-54.0, lug r 54.0-58.5, z 5.3-8.3",
                             "lug 3.00", "+-0.05 thick; root R1.0; outer top edge R1.5, outer lower edge 0.6 x 45 (turned); plan corners R1.0; flank edges R0.3; "
                             "R3.0 at the blocks' feet (dia 6 ball-nose); THE STEP FILE IS THE ORDER FILE for these shapes"),
                            ("F", "Spring groove in the flange underside, r 45.8-50.2 (it lies under the flange's cone: turn it from below with a face-grooving tool)",
                             "0.2 deep", "flange underside cone form within 0.1"),
                            ("G", "6 ribs 1.0 thick at 30 + 60k deg, z %.1f to 3.2 (underside level with the lock notches' roof); the six annulus windows between "
                                  "them go right through, r 36.6 to 42.0" % P["hub_rib_z0"], "corners R%.1f" % P["hub_window_R"],
                             "cutter dia %.0f or less, 10.7 deep; the ribs run on into the R3 mouth of the sleeve and blend with the same radius (no step, no groove)"
                             % (2 * P["hub_window_R"]))]),
        "M-H02": dict(views=[(235.0, (30, 66), (-16, 1)), (45.0, (30, 66), (-16, 1)), (25.0, (30, 66), (-16, 1)),
                             (("z", -10.0, "Cut at z -10.0 seen from above (nut's own frame): L-slot 25 to 45 deg"), (19, 39), (9, 31)),
                             (("z", -10.95, "Cut at z -10.95: the dip at 45 deg"), (19, 39), (9, 31))],
                      plan=True, plan_top=False, qty=2,
                      colour="black", gate=True, material="aluminium 6061-T6 bar", process="CNC turning, milling from below, one keyseat cutter",
                      dims=[],
                      balloons=[("A", (43.4, -3.5)), ("B", (37.0, -10.0), 1), ("C", (42.9, -9.5)), ("D", (58.0, -12.5)), ("E", (50.0, -5.6)), ("F", (62.0, -9.6)),
                                ("B", (36.2 * _c(_r(35.0)), 36.2 * _s(_r(35.0))), 3, (24, 18)), ("B", (36.2 * _c(_r(45.0)), 36.2 * _s(_r(45.0))), 4, (24, 18)),
                                ("G", (40.3, -9.3), 0, (-14, -30))],
                      rows=[("A", "Thread, custom: M87.6 x 1.5 internal, 6H plus 0.10, from the collar top (z -0.6) to z -7.0", "M87.6 x 1.5",
                             "minor dia 85.98 +0.30 / 0; pitch dia 86.73 +0.21 / 0; 0.3 x 45 lead chamfer. Fitted pair with M-H01"),
                            ("B", "3 L-slots in the bayonet ring's bore (r 35.5), modelled as the cutters leave them. ENTRY LEGS at 25/145/265 deg: end mill from below, "
                                  "R1.1, its axis on r 35.5: 10 deg wide at the mouth, up to z -9.2. HORIZONTAL LEGS: dia %.1f x %.1f keyseat cutter through the entry "
                                  "leg, axis on r 33.60: upper pass floor z -10.8 / roof -9.2 from the entry leg to %.1f deg beyond the locked angle (45/165/285); "
                                  "then %.1f down over 0.83 deg of travel (a 30 deg ramp) into the DIP: floor z -11.1 from %.1f deg before to %.1f deg beyond the "
                                  "locked angle" % (kd, kt, ktr, P["bay_slot"]["dip"], ktr, ktr), "slot bottom r 36.60",
                             "+-0.05; slot floor to the top cone at r 46: +-0.1. The slot's end and the dip's ends are the cutter's own R3.0. Please confirm the "
                             "keyseat cut (fall-back: windows 1.6 high through the ring's wall)"),
                            ("C", "3 x M3-6H in the lumps at r 42.9 (105, 235, 5 deg) from below: thread to z -5.8, tap drill dia 2.5 on to z -4.4 (it goes on through the nut's thread)",
                             "M3 x 0.5", "to gauge after coating"),
                            ("D", "6 posts dia 3.0 at r 58, 30 + 60k deg, tips z -14.79", "dia 3.0", "0 / -0.1; R0.5 at the root"),
                            ("E", "Top face cone (under G2) through (46.0, -3.87) and (62.0, -9.27)", "-", "form within 0.1; roof underside Ra 3.2"),
                            ("F", "Lip edge at r 62 with 3 V-notches 1.5 x 1.0 at 60/180/300 deg (apex R0.3 max); 3 sight notches 2.2 wide x 0.5 deep at "
                                  "135/265/35 deg, from the thread out to r 44.75 with a round end R1.1", "0.8 edge", "-"),
                            ("G", "3 spokes 3.0 wide with lock lumps dia 6 (milled from below); the spokes' inner ends stand on the bayonet ring's flat top at r 36.3",
                             "-", "upright inside corners R0.5 to R1.5, as the cutter leaves them")]),
        "M-C01": dict(views=[(45.0, (28, 78), (-29, 10)), (30.0, (28, 78), (-29, 10)),
                             (("p", None, "Plan at the engraving (seen from above): 180 deg line, LOCK, arrow"), (-70.5, -51.5), (-36.0, 4.0))],
                      plan=True, qty=2, colour="black", gate=True,
                      material="aluminium 6061-T6 bar dia 155 x 40 (or plate)", process="CNC turning and milling, four set-ups",
                      dims=[("h", (33.75, 8.25), (35.25, 8.25), 1.2, "1.5")], widths=[1.15, 1.15, 0.9],
                      balloons=[("A", (35.25, 2.0)), ("B", (36.0, -10.5)), ("C", (32.1, 6.6), 1), ("D", (68.8, -18.5)), ("E", (73.0, -26.5), 0, (20, -16)), ("F", (71.9, -25.2), 0, (-26, -14)),
                                ("G", (74.0, -23.2), 1), ("H", (65.0, -16.6)), ("H", (-62.5, -18.0), 2, (-30, 10))],
                      rows=[("A", "Chimney outside, r 33.75-35.25, z -13.75 to 8.25; its top outer edge chamfered 1.0 (along the axis) x 30 deg to the axis "
                                  "(0.58 on the radius; top land r 33.75 to 34.67) for the drum's pilot sleeve (r4); chimney BORE dia 67.50 +0.10 / 0, same set-up",
                             "dia 70.50", "0 / -0.05; chamfer +-0.1 x +-1 deg"),
                            ("B", "3 ears machined at 45/165/285 deg: 2.0 wide x 1.3 high (z -11.1 to -9.8) x 1.1 proud (to r 36.35), lower corners R0.3", "-",
                             "ear underside to the pad ledge (z -21.4): +-0.05; flank-to-chimney corners R%.1f max (cutter dia %.0f)" % (
                                 P["cap_root_R"]["ear"], 2 * P["cap_root_R"]["ear"])),
                            ("C", "3 plug stops inside the chimney top at 30/150/270 deg: 5.5 wide, from r 29.6 to the chimney wall, z 5.75-8.25 (they back up the cartridge's top grid)", "5.5 wide",
                             "underside z 5.75 +-0.1; milled from above; corners to the wall R%.1f" % P["cap_root_R"]["stop"]),
                            ("D", "Land (ring seat) from the slot floor down to z -17.9; below it a turned relief 0.25 deep down to the flat at z -20.4", "dia 137.60", "0 / -0.05"),
                            ("E", "Skirt outside, down to z -27.0; skirt bore dia 141.7 +0.1/0. Neck (r4): the body's outer face between the flat (z -20.4) and the "
                                  "pad ledge (z -21.4) is dia 143.0 (r3 142.4), root R0.5: 0.82 of metal over the bore's top corner. Roof over the frame: 0.60 "
                                  "between the flat and the roof z -21.0 (r 68.55 to 69.2): please confirm", "dia 146.0", "0 / -0.1; dia 143.0 +-0.05"),
                            ("F", "Cord groove 2.2 wide, centre z -25.2, turned right across the key ring", "bottom dia 143.3", "+-0.05"),
                            ("G", "3 keys 1.0 wide out to r 74.2, z %.1f to -22.2 (their underside is the cord groove's top face), at 30/150/270 deg (milled from below)"
                             % (P["cord_groove"][2] + P["cord_groove"][0] / 2), "-", "flank-to-skirt corners R%.1f, R1.0 at most" % P["cap_root_R"]["key"]),
                            ("H", "Engraved %.1f deep with a dia %.1f cutter on the slot floor (visible through the glass): 3 lines 5 long (r 63-68) at 60/180/300 deg; "
                                  "LOCK in single-line letters %.1f high on r %.2f from %.0f deg, tops towards the axis, reading counter-clockwise seen from above; "
                                  "an arrow after it on the same radius, pointing counter-clockwise" % (txt[2], P["cap_engrave"][0], txt[1], txt[4], txt[3]),
                             "-", "the cutter's centre-lines are in the STEP file (every stroke is one cutter width); engrave before anodising")]),
        "M-C02": dict(views=[(45.0, (66, 78), (-20.5, -12.5)), (60.0, (66, 78), (-20.5, -12.5))], plan=True, qty=2, colour=None, gate=True,
                      material="acetal copolymer POM-C, black (or natural)", process="CNC turning and milling (plastic)",
                      dims=[("v", (75.5, -16.54), (75.5, -14.54), 1.6, "2.00 +-0.05 (A)")],
                      balloons=[("A", (75.6, -15.5)), ("B", (68.84, -18.3)), ("C", (68.65, -19.25)), ("D", (73.0, -19.4))],
                      rows=[("A", "Rib height above the lip crest, all 12 ribs (1.5 wide at 15 + 30k deg, r 72.5 to 75.5: the outer end stands upright on the crest's own "
                                  "radius; tops on a sphere R 169.0 centred 165.735 below the frame zero, top edges R0.5)",
                             "2.00", "+-0.05: please include it in the inspection report (12 ribs)"),
                            ("B", "Bore", "dia 137.68", "+0.05 / 0 (sized for acetal at 15 C, brief 10.10)"),
                            ("C", "Snap bead at the bore's lower edge, 0.3 tall", "inside dia 137.30", "+-0.05"),
                            ("D", "Bottom flat to the rib tips", "-", "+-0.1")]),
        "M-K01": dict(views=[(90.0, (0, 78), (-45, -17)), (90.0, (66, 77), (-39, -20.5)), (30.0, (66, 77), (-39, -20.5))], widths=[1.5, 0.75, 0.75],
                      plan=True, qty=2, colour="clear", gate=False,
                      material="aluminium 6061-T6", process="CNC turning, 116 slots milled from above",
                      dims=[("h", (73.65, -22.5), (74.65, -22.5), 0.8, "1.0", 1)],
                      balloons=[("A", (73.65, -28.0), 0, (-30, 10)), ("B", (45.0, -40.0)), ("A", (73.65, -28.0), 1, (-34, 6)), ("C", (73.4, -23.9), 1, (-34, 4)),
                                ("E", (72.3, -33.5), 1, (-26, -22)), ("D", (74.2, -24.0), 2, (-34, 16)), ("E", (72.3, -33.5), 2, (-26, -22)),
                                ("F", (75.3, -26.2), 1, (16, -10))],
                      rows=[("A", "Bore (plain, line to line with the cord)", "dia 147.3", "+0.1 / 0"),
                            ("B", "116 radial slots in the cone, milled from above", "1.5 wide", "+-0.1; 1.0 above the dish floor, 0.9 below the bend"),
                            ("C", "Detent bead on 3 arcs of 10 mm at 90/210/330 deg, 0.4 high, 45 deg flanks, z -24.4 to -23.4", "-",
                             "the arcs' ends may run out with the cutter's radius (R3 max) beyond the 10 mm"),
                            ("D", "3 key notches through the wall at 30/150/270 deg, from the rim top", "1.3 x 2.0", "+0.1 / 0 wide"),
                            ("E", "Ledge lip r 71.0 to 73.65, z -32.05 to -31.05; the space under it down to the flange is a turned undercut", "-",
                             "internal grooving tool (lathe)"),
                            ("F", "Hook band on the rim's outside (r4), turned in the rim's set-up: z -25.2 to -27.2 (2.0 wide), 0.65 proud; upper (pull) edge "
                                  "broken 0.1, lower edge 0.2", "dia 150.60", "0 / -0.1; width +-0.1"),
                            ("", "Wall 1.0; rim top z -22.5; dish underside z -43.0", "-", "-")]),
    }


def drawing(pn, parts_by_pn, spec, frames=None):
    p = parts_by_pn[pn]
    shape = (frames or {}).get("%s:%s" % (p.pn, p.name), p.shape)
    fig = plt.figure(figsize=(16.54, 11.69))
    fig.text(0.01, 0.985, "%s  %s" % (pn, p.title), fontsize=10, weight="bold", va="top")
    nv = len(spec["views"])
    n1 = nv if nv <= 3 else (nv + 1) // 2                  # views in the first row (two rows when there are more than three)
    rows_ = [list(range(0, n1)), list(range(n1, nv))] if nv > 3 else [list(range(nv))]
    wsp = spec.get("widths") or [1.0] * nv                  # relative widths within a row
    boxes = {}
    for ri, row in enumerate(rows_):
        tot = sum(wsp[j] for j in row)
        x0 = 0.01
        for j in row:
            wj = 0.58 * wsp[j] / tot
            if len(rows_) == 1:
                boxes[j] = [x0 + 0.012, 0.40, wj - 0.022, 0.53]
            else:
                boxes[j] = [x0 + 0.012, 0.685 if ri == 0 else 0.405, wj - 0.022, 0.235]
            x0 += wj
    plan_cache = {}
    for i, (deg, xl, yl) in enumerate(spec["views"]):
        w = boxes[i][2] + 0.022
        ax = fig.add_axes(boxes[i])
        nch = max(24, int(w * 16.54 * 72 / 3.7))            # characters of a 7 pt title that fit this view's width
        if isinstance(deg, tuple) and deg[0] == "p":       # ("p", None, title): a zoom of the plan view
            pe = plan_cache.setdefault("e", plan_edges(shape, spec.get("plan_top", True)))
            for pts in pe:
                ax.plot([q.x for q in pts], [q.y for q in pts], color="#222222", lw=0.45)
            ax.set_title(_wrap(deg[2], nch), fontsize=7)
        elif isinstance(deg, tuple):                       # ("z", height, title) horizontal cut; ("y", offset, title) vertical cut off the axis
            plot_cut(ax, shape, deg[0], deg[1])
            ax.set_title(_wrap(deg[2], nch), fontsize=7)
        else:
            plot_section(ax, shape, deg)
            ax.set_title(_wrap("Section at %.0f deg (r, z in the lid frame: z 0 = glass top at r 46)" % deg, nch), fontsize=7)
        ax.set_xlim(*xl)
        ax.set_ylim(*yl)
        ax.set_aspect("equal")
        ax.grid(True, lw=0.2, color="#bbbbbb")
        ax.tick_params(labelsize=6)
        for d in spec["dims"]:                              # (ori, p1, p2, offset, text[, view index])
            if d[4] and (d[5] if len(d) > 5 else 0) == i:
                dim(ax, d[1], d[2], d[3], d[4], d[0])
        for b in spec["balloons"]:                          # (label, xy[, view index[, offset in points]])
            if (b[2] if len(b) > 2 else 0) == i:
                balloon(ax, b[1], b[0], *( [b[3]] if len(b) > 3 else []))
    if spec.get("plan"):
        ax = fig.add_axes([0.60, 0.49, 0.39, 0.44])
        try:
            pe = plan_cache.setdefault("e", plan_edges(shape, spec.get("plan_top", True)))
            for pts in pe:
                ax.plot([q.x for q in pts], [q.y for q in pts], color="#222222", lw=0.35)
            ax.set_aspect("equal")
            ax.axis("off")
            ax.set_title("Plan view from %s (angles counter-clockwise from +x seen from above)" % ("above" if spec.get("plan_top", True) else "below"), fontsize=7)
        except Exception as e:  # noqa
            ax.text(0.5, 0.5, "plan view failed: %s" % e, ha="center")
    ta = fig.add_axes([0.60, 0.16, 0.39, 0.33] if spec.get("plan") else [0.60, 0.40, 0.39, 0.55])
    table(ta, spec["rows"])
    na = fig.add_axes([0.01, 0.015, 0.58, 0.36])
    notes = list(GENERAL)
    if spec["colour"]:
        notes.append("CNC remark: " + REMARK_AL % spec["colour"])
    else:
        notes.append("As machined, edges broken 0.2.")
    if pn in ("M-H01", "M-H02"):
        notes.append("Custom thread M87.6 x 1.5, external 6g / internal 6H, pitch diameter reduced (external) / enlarged (internal) by 0.10 mm before anodising. "
                     "Please confirm you can thread-mill this diameter and pitch. Type II anodise, not hardcoat. Thread grease on assembly: silicone-free PTFE.")
    notes += rim_notes(pn)                                 # M-D02, M-D05: drawing issue C (round r4)
    notes += cart_notes(pn)                                # M-C01, M-K01: drawing issue C (round r4, cartridge package)
    if pn == "M-H02":
        notes.append("CAD corrections L-1 (the spokes rise into the underside outboard of r 43.95) and L-2 (the lumps' holes go on through the thread) are in the STEP file.")
        notes.append("The L-slots in the STEP file are the volumes the cutters sweep (keyseat cutter dia %.1f x %.1f, entry end mill R1.1): "
                     "cut them as modelled; do not square their ends." % (P["keyseat"][0], P["keyseat"][1]))
    if pn == "M-C01":
        notes.append("No pockets and no magnets (simplified design): the three plug stops are plain.")
        notes.append("Engraving: the lines, the letters and the arrow are single passes of a dia %.1f cutter, %.1f deep, before anodising "
                     "(we fill them with paint ourselves)." % (P["cap_engrave"][0], P["cart_lock_text"][2]))
    if pn.startswith("M-C02"):
        notes.append("Rib height above the lip crest on all 12 ribs: please include it in an inspection report if you offer one.")
        notes.append("THIN SECTION, INTENDED: the lip's root (between its upper slope and the outer face r 75.5 under the nose) is 1.13 thick, "
                     "the nose tip thinner, below the 1.5 plastic guide. The nose shape is the nozzle's exit edge: please machine as drawn "
                     "(no thickening) and confirm in the quote that you can hold it.")
    notes.append("Files: STEP out/step/%s; this drawing drawings/%s." % (os.path.basename(_step_name(p)), _dname(pn, p.name, "pdf")))
    notes_box(na, notes)
    title_block(fig, pn, p.name, spec["material"], (REMARK_AL % spec["colour"]).split(".")[0] if spec["colour"] else "as machined",
                spec["qty"], spec["process"], p.mass(), GATE if spec.get("gate") else "")
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, _dname(pn, p.name, "pdf"))
    fig.savefig(path)
    plt.close(fig)
    _drop_stale(path)
    return path


def _dname(pn, name, ext):
    import revision
    return revision.drawing_name(pn, name, ext)


def _drop_stale(path):
    """A drawing written under its release name replaces the files of the same part under the older release names (r2, r3, r4)."""
    for r in ("_r2.", "_r3.", "_r4."):
        for cur in ("_r2.", "_r3.", "_r4."):
            if cur in path:
                old = path.replace(cur, r)
                if old != path and os.path.exists(old):
                    os.remove(old)


def _step_name(p):
    import revision
    return revision.step_name(p.pn, p.name, p.variant)


def full_flat(shape, wp2d=None):
    """The whole flat outline of a sheet part for its DXF (release r4, order job): every planar face at the part's lowest z, fused
    into one face with the seam edges removed. faces('<Z').val() kept only the FIRST of several bottom faces: the hub spanner's DXF
    of r2 / r3 held the ring without its handle, the nut key's the disc without its tongue. The fused face's area times the
    thickness is checked against the part's volume (0.5 %)."""
    from OCP.ShapeUpgrade import ShapeUpgrade_UnifySameDomain
    bb = shape.BoundingBox()
    fs = [f for f in shape.Faces() if f.geomType() == "PLANE" and abs(f.Center().z - bb.zmin) < 1e-4
          and abs(f.normalAt().z) > 0.999]
    if not fs:
        return wp2d
    face = fs[0] if len(fs) == 1 else fs[0].fuse(*fs[1:])
    u = ShapeUpgrade_UnifySameDomain(face.wrapped, True, True, True)
    u.Build()
    faces = cq.Shape.cast(u.Shape()).Faces()
    area = sum(f.Area() for f in faces)
    t = bb.zlen
    vol = shape.Volume()
    if abs(area * t - vol) > 0.005 * vol:
        print("  WARNING full_flat: area %.1f x thickness %.2f = %.1f, volume %.1f (a bent or stepped part?)" % (area, t, area * t, vol))
    return cq.Workplane("XY").add(faces)


def sheet_drawing(pn, prt, wp2d, notes):
    """Sheet part: the flat outline (DXF) and a PDF with the outline and its notes."""
    os.makedirs(OUT, exist_ok=True)
    dxf = os.path.join(OUT, _dname(pn, prt.name, "dxf"))
    if pn == "M-X06b":                                     # the bent key: draw its flat pattern
        import lid_tools
        shape = lid_tools.nut_key(False)[0]
    else:
        shape = prt.shape
    cq.exporters.export(full_flat(shape, wp2d), dxf, exportType="DXF")
    _drop_stale(dxf)
    fig = plt.figure(figsize=(16.54, 11.69))
    fig.text(0.01, 0.985, "%s  %s" % (pn, prt.title), fontsize=10, weight="bold", va="top")
    ax = fig.add_axes([0.02, 0.18, 0.62, 0.76])
    try:
        plot_plan(ax, shape, True, 0.5)
    except Exception:  # noqa
        pass
    bb = shape.BoundingBox()
    ax.set_title("Flat outline, %.1f x %.1f (DXF: %s)" % (bb.xlen, bb.ylen, os.path.basename(dxf)), fontsize=7)
    na = fig.add_axes([0.66, 0.30, 0.33, 0.64])
    notes_box(na, ["Units mm. Laser cut to +-0.1 [R9 2]; deburr all edges.", "Material and thickness: " + prt.material + "."] + notes, wrap=100)
    title_block(fig, pn, prt.name, prt.material, "deburred", SHEET_QTY.get(pn, 1), "sheet metal: laser cut" + (", one bend" if "bend" in prt.material else ""), prt.mass())
    path = os.path.join(OUT, _dname(pn, prt.name, "pdf"))
    fig.savefig(path)
    plt.close(fig)
    _drop_stale(path)
    return path, dxf


SHEET_QTY = {"M-F01": 3, "M-G05": 2}   # with spares; the tools: 1 each

SHEET_NOTES = {
    "M-X03A": ["Template A for S1 (pan silicone 2.0 sheet): knife round both edges. Pin holes dia 3.2 pin it to the board."],
    "M-X03B": ["Template B for S2 (seat gasket 1.6) and the 0.8 shim ring."],
    "M-X03C": ["Template C for G1 (hub gasket 1.6). NO pin holes: the ring is only 4.0 wide (dia 3.2 holes would leave 0.4 webs). Hold it flat by hand "
               "while you run the knife round it."],
    "M-X03D": ["Template D for G2 (nut gasket 0.8, McMaster 86465K21 measured 0.70 to 0.90)."],
    "M-X03E": ["Template E: the mesh sleeve's development from the basket's cone, with a 5 mm overlap at the seam; cut two layers of 40-mesh 304."],
    "M-X06a": ["Hub spanner (r4): three stepped notches fit the hub's blocks (outer step 17 deg, 23 deg at the key block, to r 59.3; inner step from 12.5 deg "
               "(15.5 at the key) clockwise to 15 deg counter-clockwise of each block, to r 51.8); it lies on the hub's relieved flange and fits one way only; "
               "handle hole dia 6 at r 130 (a cord loop to hang it up)."],
    "M-X06b": ["Nut key. Flat pattern shown: the tongue (20 x 60 from the disc edge) is bent 50 deg DOWN along the disc edge (r 64), inside radius 2.0, +-0.3 deg "
               "[one bend by the sheet-metal shop], or by the customer in a vice. Six holes dia 3.6 on r 58 at 0 + 60k deg; centre opening dia 78."],
}


def build_all(only=None):
    import assembly
    import lid_cartridge
    import lid_tools
    parts, derived, _ = assembly.build(verbose=False, only=["lid_glass", "lid_rim", "lid_hub_nut", "lid_cartridge", "lid_basket"])
    by = {p.pn: p for p in parts}
    by.update(derived["lid_cartridge"]["variants"])
    frames = {}
    for D in derived.values():
        frames.update((D or {}).get("part_frame", {}))
    out = []
    S = specs()
    for pn, sp in S.items():
        if only and pn not in only:
            continue
        t = time.time()
        out.append(drawing(pn, by, sp, frames))
        print("  %-7s %s (%.0f s)" % (pn, os.path.basename(out[-1]), time.time() - t))
    _, TD = lid_tools.build()
    for pn, prt in TD["variants"].items():
        if only and pn not in only:
            continue
        if prt.process != "SHEET":
            continue
        path, dxf = sheet_drawing(pn, prt, TD["flats"][pn], SHEET_NOTES.get(pn, []))
        out += [path, dxf]
        print("  %-7s %s, %s" % (pn, os.path.basename(path), os.path.basename(dxf)))
    return out


if __name__ == "__main__":
    build_all(sys.argv[1:] or None)
