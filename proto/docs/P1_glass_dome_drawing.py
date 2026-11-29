#!/usr/bin/env python3
"""Drawing of the glass dome P1_M-D01 for a pan-lid factory: SVG, PDF and DXF.

Run:  python3 P1_glass_dome_drawing.py      writes fig/P1_M-D01_glass_dome.svg, .pdf and .dxf
      (set the environment variable P1_PREVIEW to a folder to get a PNG preview as well)

All numbers are computed here from five inputs (mm): outer sphere R 172.0, thickness 3.0, largest diameter 281.0,
smallest hole diameter 92.0 (at the inner face), and the fact that the edge and the hole are cut in the flat blank,
so that after bending their walls are square to the glass (they point at the sphere's centre).
"""
import os
import textwrap
from math import asin, cos, degrees, pi, sin, sqrt

import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams["svg.fonttype"] = "none"
matplotlib.rcParams["font.family"] = "DejaVu Sans"
import matplotlib.pyplot as plt                                  # noqa: E402
from matplotlib.patches import Polygon                           # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(HERE, "fig")
os.makedirs(FIG, exist_ok=True)

R, T, OD, HOLE = 172.0, 3.0, 281.0, 92.0
RI = R - T
TH_E = asin(OD / 2 / R)                      # polar angle of the edge face
TH_H = asin(HOLE / 2 / RI)                   # polar angle of the hole wall (smallest diameter at the inner face)
PLATE = RI * cos(TH_E)                       # the lid stands on its inner edge corner: plate level below the sphere centre
zo = lambda r: sqrt(R * R - r * r) - PLATE   # noqa: E731  outer surface above the plate
zi = lambda r: sqrt(RI * RI - r * r) - PLATE  # noqa: E731  inner surface above the plate
R_EO, R_EI = R * sin(TH_E), RI * sin(TH_E)   # edge: outer corner (largest diameter), inner corner (on the plate)
R_HO, R_HI = R * sin(TH_H), RI * sin(TH_H)   # hole: at the outer face, at the inner face (smallest)
C_DIM = zo(R_HO)                             # plate to the top face at the upper edge of the hole
H100 = zo(100.0)
APEX = R - PLATE
GEOM = dict(R=R, t=T, OD=OD, hole_inner=2 * R_HI, hole_outer=2 * R_HO, edge_slope_deg=degrees(TH_E), hole_slope_deg=degrees(TH_H),
            C=C_DIM, H100=H100, apex_height=APEX, rise_over_outer_circle=R - R * cos(TH_E), inner_corner_r=R_EI)


def mass(t, rho=2.5):
    ri = R - t
    return 2 * pi / 3 * (R ** 3 - ri ** 3) * (cos(asin(HOLE / 2 / ri)) - cos(TH_E)) * rho / 1000.0


def arc(f, r0, r1, n=60):
    return [(r0 + (r1 - r0) * i / n, f(r0 + (r1 - r0) * i / n)) for i in range(n + 1)]


def glass_poly(r_cut_in=None):
    """Right half of the section; r_cut_in cuts it for a detail view."""
    a = R_HO if r_cut_in is None else r_cut_in
    b = R_HI if r_cut_in is None else r_cut_in
    return arc(zo, a, R_EO) + [(R_EI, 0.0)] + arc(zi, R_EI, b)


NOTES = [
    "Material: clear soda-lime float glass, fully tempered AFTER cutting, edging and drilling (GB 15763.2 or EN 12150-1). "
    "Thickness 3.0 or 3.2 preferred, 4.0 accepted (state which you propose), tolerance ±0.2. We cannot use 5 mm.",
    "Shape: one spherical surface. Mould reference (theoretical): outer (convex) surface R 172.0; see the table of heights. "
    "A lid of 3.0 mm standing on a plate is %.1f high to the apex of that sphere." % APEX,
    "A: largest diameter of the finished outer edge, 281.0 ±1.0.",
    "B: ONE centre hole. Smallest diameter of the hole (at the inner, concave face) 92.0 +0.5 / 0: a Ø92.0 plug must pass "
    "(tell us what you can hold; we can accept up to 93.0). The hole wall is as cut in the flat blank (square to the glass). "
    "Round within 0.5, centred on diameter A within 1.0, ground, both edges chamfered or rounded 0.5 to 1.0, no chip over 0.5.",
    "C: lid standing on a flat plate; from the plate to the top face at the upper edge of the hole: %.1f ±2.0. "
    "Checked on the same set-up: height of the outer surface at radius 100 from the axis, %.1f ±2.0." % (C_DIM, H100),
    "Surface: no flat, kink or wave deeper than 0.3 on any 50 mm between radius 50 and radius 90 (the zone round the hole carries our seals).",
    "Outer edge: ground on the flat blank; C-edge (pencil) preferred, flat edge with both corners chamfered or rounded 0.5 to 1.0 accepted; "
    "no chip over 0.5. NO metal band, NO silicone rim, NO knob hole, NO vent hole.",
    "Flatness: lid on a flat plate, no gap over 0.5 under the edge (please confirm in writing, or state what you can hold).",
    "Tests per lot: fragmentation, with one count square placed next to the hole; thermal shock 180 K or more (your standard method: "
    "please name it). Please state the highest service temperature in writing.",
    "No printing, no logo. Please number each sample (a sticker is enough; a small fired mark within 10 of the outer edge is accepted; "
    "no engraving).",
    "With the samples, and before shipping: a sheet with A, B (smallest), C, thickness and flatness measured on each numbered piece.",
    "Packing: each lid in its own carton, convex side up, nothing resting on the hole's edge.",
    "If you offer an existing mould: send its section (heights of the outer surface at the radii of the table, the standing height "
    "and the diameter) BEFORE making samples. It can be used only if every height is within 1.5 of the table and the slope at the hole "
    "is within 0.5° of 15.8°. We check it against our metal parts and confirm in writing before samples are made.",
]


def draw():
    fig = plt.figure(figsize=(16.54, 11.69))       # A3 landscape
    fig.text(0.03, 0.965, "P1_M-D01   TEMPERED GLASS LID WITH ONE CENTRE HOLE", fontsize=14, weight="bold", va="center")
    fig.text(0.97, 0.965, "drawing r4, 28 Nov 2026   all dimensions in mm   glass shown 3.0 thick", fontsize=9.5, va="center", ha="right")
    blue = "#cfe9f3"
    # ---------------------------------------------------------------- section
    ax = fig.add_axes([0.03, 0.555, 0.615, 0.375])
    for sgn in (1, -1):
        ax.add_patch(Polygon([(sgn * r, z) for r, z in glass_poly()], closed=True, facecolor=blue, edgecolor="black", lw=0.9))
    ax.plot([0, 0], [-8, 75], color="black", lw=0.5, ls="-.")
    ax.plot([-172, 172], [0, 0], color="black", lw=0.5)
    ax.text(-171, 1.2, "flat plate", fontsize=8, va="bottom")
    ar = dict(arrowstyle="<->", lw=0.6, shrinkA=0, shrinkB=0)
    # A
    for sgn in (1, -1):
        ax.plot([sgn * R_EO, sgn * R_EO], [zo(R_EO) - 0.5, -13], color="black", lw=0.4)
    ax.annotate("", xy=(-R_EO, -11), xytext=(R_EO, -11), arrowprops=ar)
    ax.text(0, -12.5, "A = 281.0 ±1.0   largest diameter of the outer edge", ha="center", va="top", fontsize=9.5)
    # B
    for sgn in (1, -1):
        ax.plot([sgn * R_HI, sgn * R_HI], [zi(R_HI), 80], color="black", lw=0.4)
    ax.annotate("", xy=(-R_HI, 78), xytext=(R_HI, 78), arrowprops=ar)
    ax.text(0, 79.5, "B = Ø92.0 +0.5 / 0   smallest diameter", ha="center", va="bottom", fontsize=9.5)
    # C
    ax.plot([R_HO, 163], [C_DIM, C_DIM], color="black", lw=0.4)
    ax.annotate("", xy=(160, 0), xytext=(160, C_DIM), arrowprops=ar)
    ax.text(162, C_DIM / 2, "C = %.1f ±2.0" % C_DIM, rotation=90, ha="left", va="center", fontsize=9.5)
    # height at radius 100
    ax.plot([100, 100], [0, -7], color="black", lw=0.4)
    ax.annotate("", xy=(100, 0), xytext=(100, H100), arrowprops=ar)
    ax.text(98.3, 15, "%.1f ±2.0\nat radius 100" % H100, rotation=90, ha="right", va="center", fontsize=8.5)
    ax.annotate("", xy=(0, -6), xytext=(100, -6), arrowprops=ar)
    ax.text(50, -5.5, "100", ha="center", va="bottom", fontsize=8.5)
    # sphere and thickness
    ax.annotate("outer surface: sphere R 172.0 (mould reference)", xy=(-96, zo(96.0)), xytext=(-171, 84), fontsize=9.5,
                arrowprops=dict(arrowstyle="->", lw=0.6))
    ax.annotate("thickness 3.0 (3.2 or 4.0), ±0.2", xy=(84, (zo(84.0) + zi(84.0)) / 2), xytext=(58, 84), fontsize=9.5,
                arrowprops=dict(arrowstyle="->", lw=0.6))
    ax.annotate("X", xy=(-R_HI - 1.5, zi(R_HI) + 1.5), xytext=(-36, 50), fontsize=11, weight="bold", arrowprops=dict(arrowstyle="->", lw=0.6))
    ax.annotate("Y", xy=(-R_EI - 1.0, 1.6), xytext=(-118, 10), fontsize=11, weight="bold", arrowprops=dict(arrowstyle="->", lw=0.6))
    ax.text(-171, -19, "SECTION through the axis", fontsize=10.5, weight="bold", va="bottom")
    ax.set_xlim(-174, 174)
    ax.set_ylim(-21, 91)
    ax.set_aspect("equal")
    ax.axis("off")
    # ---------------------------------------------------------------- plan
    ax2 = fig.add_axes([0.03, 0.045, 0.21, 0.44])
    th = [2 * pi * k / 240 for k in range(241)]
    ax2.plot([R_EO * cos(a) for a in th], [R_EO * sin(a) for a in th], color="black", lw=0.9)
    ax2.plot([R_HI * cos(a) for a in th], [R_HI * sin(a) for a in th], color="black", lw=0.9)
    ax2.plot([R_HO * cos(a) for a in th], [R_HO * sin(a) for a in th], color="black", lw=0.4)
    ax2.plot([-150, 150], [0, 0], color="black", lw=0.4, ls="-.")
    ax2.plot([0, 0], [-150, 150], color="black", lw=0.4, ls="-.")
    ax2.text(0, -166, "ONE hole, centred within 1.0.", ha="center", va="center", fontsize=9)
    ax2.text(0, -183, "No other hole, no band, no print.", ha="center", va="center", fontsize=9)
    ax2.text(-150, 163, "PLAN", fontsize=10.5, weight="bold", va="bottom")
    ax2.set_xlim(-152, 152)
    ax2.set_ylim(-195, 175)
    ax2.set_aspect("equal")
    ax2.axis("off")
    # ---------------------------------------------------------------- detail X: the hole
    ax3 = fig.add_axes([0.255, 0.045, 0.19, 0.44])
    cut = 60.0
    g = arc(zo, R_HO, cut, 20) + [(cut + 0.5, (zo(cut) + zi(cut)) / 2 + 0.4), (cut - 0.4, (zo(cut) + zi(cut)) / 2 - 0.3)] + arc(zi, cut, R_HI, 20)
    ax3.add_patch(Polygon(g, closed=True, facecolor=blue, edgecolor="black", lw=0.9))
    la = dict(arrowstyle="->", lw=0.6)
    ax3.annotate("upper edge of the hole:\nC is measured to here", xy=(R_HO, zo(R_HO)), xytext=(38.6, 75.5), fontsize=8.5, arrowprops=la, va="center")
    ax3.annotate("hole wall square\nto the glass (as cut\nin the flat blank),\nground; about 15.8°\nfrom the axis", xy=((R_HO + R_HI) / 2, (zo(R_HO) + zi(R_HI)) / 2),
                 xytext=(53.4, 55.5), fontsize=8.5, arrowprops=la, va="center")
    ax3.annotate("B is measured here:\nthe smallest diameter,\nat the inner (concave)\nface. A Ø92.0 plug\npasses.", xy=(R_HI, zi(R_HI)), xytext=(38.6, 54.5),
                 fontsize=8.5, arrowprops=la, va="center")
    ax3.text(54.0, 73.0, "both edges chamfered\nor rounded 0.5 to 1.0,\nno chip over 0.5", fontsize=8.5, va="center")
    ax3.text(38.6, 79.5, "DETAIL X: the hole (enlarged)", fontsize=10.5, weight="bold", va="bottom")
    ax3.set_xlim(38, 66)
    ax3.set_ylim(46, 84)
    ax3.set_aspect("equal")
    ax3.axis("off")
    # ---------------------------------------------------------------- detail Y: the outer edge
    ax4 = fig.add_axes([0.455, 0.045, 0.19, 0.44])
    cut = 129.0
    g = [(cut - 0.3, (zo(cut) + zi(cut)) / 2 + 0.5), (cut + 0.4, (zo(cut) + zi(cut)) / 2 - 0.3)] + arc(zo, cut, R_EO, 20) + [(R_EI, 0.0)] + arc(zi, R_EI, cut, 20)
    ax4.add_patch(Polygon(g, closed=True, facecolor=blue, edgecolor="black", lw=0.9))
    ax4.plot([125, 151], [0, 0], color="black", lw=0.5)
    ax4.text(125.2, -0.4, "flat plate", fontsize=7.5, va="top")
    ax4.annotate("A is the largest\ndiameter of the\nfinished edge", xy=(R_EO, zo(R_EO)), xytext=(141.5, 9.5), fontsize=8.5, arrowprops=la, va="center")
    ax4.annotate("edge ground on the\nflat blank: C-edge\n(pencil) preferred;\nflat edge with both\ncorners chamfered or\nrounded 0.5 to 1.0\naccepted", xy=((R_EO + R_EI) / 2 + 0.1, zo(R_EO) / 2),
                 xytext=(140.8, -6.0), fontsize=8.5, arrowprops=la, va="center")
    ax4.annotate("the lid stands on\nthis inner corner", xy=(R_EI, 0.0), xytext=(126, -5.2), fontsize=8.5, arrowprops=la, va="center")
    ax4.text(125.2, 20.3, "DETAIL Y: the outer edge (enlarged)", fontsize=10.5, weight="bold", va="bottom")
    ax4.set_xlim(125, 152.5)
    ax4.set_ylim(-10.5, 22.3)
    ax4.set_aspect("equal")
    ax4.axis("off")
    # ---------------------------------------------------------------- table
    axt = fig.add_axes([0.665, 0.655, 0.31, 0.275])
    axt.axis("off")
    axt.text(0.0, 1.0, "MOULD REFERENCE (theoretical): lid standing on a flat plate", fontsize=10, weight="bold", va="top", transform=axt.transAxes)
    rows = []
    for r, tag in ((R_HO, "upper edge of the hole"), (60.0, ""), (70.0, ""), (80.0, ""), (100.0, ""), (120.0, ""), (130.0, ""), (R_EI, "inner corner, on the plate"), (R_EO, "outer corner")):
        rows.append(("%.1f%s" % (r, ("   " + tag) if tag else ""), "%.1f" % zo(r), ("%.1f" % zi(r)) if r <= R_EI + 1e-6 and r >= R_HI else "-"))
    tb = axt.table(cellText=rows, colLabels=("radius from the axis", "height of the outer\nsurface above the plate", "height of the inner\nsurface (3.0 mm glass)"),
                   bbox=[0.0, 0.0, 1.0, 0.9], cellLoc="center", colWidths=[0.42, 0.29, 0.29])
    tb.auto_set_font_size(False)
    tb.set_fontsize(8.5)
    for k in range(3):
        tb[0, k].set_height(tb[0, k].get_height() * 1.7)
    # ---------------------------------------------------------------- notes
    axn = fig.add_axes([0.665, 0.045, 0.31, 0.59])
    axn.axis("off")
    lines = ["NOTES"]
    for k, n in enumerate(NOTES, 1):
        w = textwrap.wrap(n, 78)
        lines.append("%2d. %s" % (k, w[0]))
        lines += ["      " + x for x in w[1:]]
    lines += ["", "For information: mass about %.0f g at 3.0, %.0f g at 3.2, %.0f g at 4.0." % (mass(3.0), mass(3.2), mass(4.0)),
              "Slope of the glass from horizontal: %.1f° at the hole, %.1f° at the edge." % (degrees(TH_H), degrees(TH_E)),
              "Hole diameter at the outer face: about %.1f (3.0 mm glass), %.1f (4.0 mm)." % (2 * R_HO, 2 * R * (HOLE / 2 / (R - 4.0))),
              "Drawing size A3. Do not measure from a print: use the numbers.", "The same section is supplied as a DXF file."]
    axn.text(0.0, 1.0, "\n".join(lines), fontsize=8.2, va="top", transform=axn.transAxes, linespacing=1.38)
    return fig


def dxf(path):
    import ezdxf
    doc = ezdxf.new("R2010")
    doc.units = 4                                  # millimetres
    msp = doc.modelspace()
    cy = -PLATE                                    # sphere centre in the drawing (plate at y = 0)
    a0, a1 = 90 - degrees(TH_E), 90 - degrees(TH_H)
    for rad in (R, RI):
        msp.add_arc((0, cy), rad, a0, a1)
        msp.add_arc((0, cy), rad, 180 - a1, 180 - a0)
    for sgn in (1, -1):
        msp.add_line((sgn * R_EO, zo(R_EO)), (sgn * R_EI, 0.0))
        msp.add_line((sgn * R_HO, zo(R_HO)), (sgn * R_HI, zi(R_HI)))
    msp.add_line((-175, 0), (175, 0), dxfattribs={"linetype": "CONTINUOUS"})
    msp.add_line((0, -15), (0, 85))
    for k, s in enumerate(("P1_M-D01 tempered glass lid, section through the axis, mm, glass 3.0",
                           "outer surface: sphere R 172.0; largest diameter 281.0; smallest hole diameter 92.0 (inner face)",
                           "standing height to the upper edge of the hole %.1f; see the PDF drawing for tolerances and notes" % C_DIM)):
        msp.add_text(s, dxfattribs={"height": 3.0}).set_placement((-170, -25 - 6 * k))
    doc.saveas(path)


if __name__ == "__main__":
    f = draw()
    f.savefig(os.path.join(FIG, "P1_M-D01_glass_dome.svg"))
    f.savefig(os.path.join(FIG, "P1_M-D01_glass_dome.pdf"))
    prev = os.environ.get("P1_PREVIEW")
    if prev:
        f.savefig(os.path.join(prev, "P1_M-D01_glass_dome.png"), dpi=150)
    plt.close(f)
    dxf(os.path.join(FIG, "P1_M-D01_glass_dome.dxf"))
    for k, v in GEOM.items():
        print("%-26s %9.3f" % (k, v))
