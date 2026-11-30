"""Independent check of the r4 rim (V-rim): pictures of the parts READ BACK from STEP, as the founder would look at the STEP.

    cd proto/cad/p1 && python3 ../../docs/r4/check/rim/vr_pictures.py [name ...]

PNGs go to proto/docs/r4/check/rim/vr_*.png. Nothing in the model is changed.
"""
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", "cad", "p1"))
sys.path.insert(0, P1)
os.chdir(P1)

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

import lid_glass  # noqa: E402
import lid_rim as M  # noqa: E402
import renders_simple as RS  # noqa: E402
from review.r4_tools import picture  # noqa: E402

only = set(sys.argv[1:])
g = lid_glass.build()[0][0]
parts = list(M.build(glass=g.shape)[0]) + [g]
tmp = tempfile.mkdtemp(prefix="vr_rim_pic_")
back = {}
col = {}
for p in parts:
    f = os.path.join(tmp, "%s.step" % p.pn)
    cq.exporters.export(cq.Workplane("XY").add(p.shape), f)
    back[p.pn] = cq.importers.importStep(f).val()
    col[p.pn] = RS.colour(p)
TINT = (0.60, 0.70, 0.86, 1.0)
A0 = M.BOSS_ANG[0]          # screw at 15 deg


def loc(shape, ang, box6):
    s = shape.rotate(V(0, 0, 0), V(0, 0, 1), -ang)
    if box6 is None:
        return s
    x0, x1, y0, y1, z0, z1 = box6
    c = s.intersect(cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0)))
    return c if c.Volume() > 1e-6 else None


def its(ang, box6, hide=(), tint=False, keep=None):
    out = []
    for pn, s in back.items():
        if pn in hide or (keep and pn not in keep):
            continue
        x = loc(s, ang, box6)
        if x is not None:
            out.append((x, TINT if (tint and pn == "M-D05") else col[pn]))
    return out


FULL = None
CLOSE = (118, 172, -40, 40, -80, -50)
VIEWS = [
    # name, items-args, elev, azim, title, centre, half_w, below
    ("vr_01_above_full", (0.0, FULL), 50, -60, "Whole rim with the glass, from above at 50 deg (as the founder turns the STEP)", None, None, False),
    ("vr_02_side_eye", (0.0, FULL, ("M-D01",)), 4, -90, "Rim from the side at eye level (glass hidden for clarity)", None, None, False),
    ("vr_03_below_full", (0.0, FULL), -55, -60, "Whole rim from below at 55 deg, pan silicone S1 in place", None, None, True),
    ("vr_04_below_close", (A0, CLOSE), -85, 0, "From straight below at a screw place (15 deg), S1 in place", (148, 0, -72), 14, True),
    ("vr_05_joint_low", (A0, CLOSE), 2, 0, "Joint line from outside at 2 deg elevation, screw place at the centre, a breather slot left", (152, 0, -62), 12, False),
    ("vr_06_top_close", (A0, CLOSE), 35, 20, "Top ring's upper face over a screw place, raking light (no hole, no mark)", (148, 0, -60), 12, False),
    ("vr_07_section_screw", (A0, (118, 172, 0, 40, -80, -50), (), True), 0, -90, "Section through a screw axis (top ring tinted blue)", (147, 0, -66), 11, False),
    ("vr_08_section_stopweb", (A0 - 5.0 * M.DPM, (118, 172, 0, 40, -80, -50), (), True), 0, -90, "Section through the middle of a stop web (top ring tinted blue)",
     (147, 0, -66), 11, False),
    ("vr_09_seat_bay", (A0, CLOSE, ("M-D05", "BP-17", "S1", "S2", "S3", "M-D01")), 50, 35, "Seat ring alone at a bay: pad, stop web, edge breaks 0.5 / 0.2 meeting",
     (148, -2, -63), 9, False),
    ("vr_10_top_boss", (A0, CLOSE, ("M-D02", "BP-17", "S1", "S2", "S3", "M-D01")), -35, 25, "Top ring alone from below: stadium boss, root R0.5, blind hole",
     (148, 0, -64), 8, True),
    ("vr_11_through_glass", (A0, (100, 172, -40, 40, -80, -40)), 70, 180, "Looking down through the glass at the rim from inside the dome's edge", (142, 0, -64), 14,
     False),
    ("vr_13_bay_plan", (A0, CLOSE, ("M-D05", "BP-17", "S1", "S2", "S3", "M-D01")), 89, -90, "Seat ring alone, straight from above at a screw place: stop web, bay, pad with the hole, step to the pocket",
     (148, 2, -66), 9, False),
    ("vr_14_developed", (A0, (118, 148.15, -30, 30, -80, -50), (), True), 0, 0, "Cut along the screw circle (outer half removed), seen from outside: stop web, boss, pad, screw, pocket floors",
     (148, 0, -66), 11, False),
    ("vr_15_bay_low", (A0, CLOSE, ("M-D05", "BP-17", "S1", "S2", "S3", "M-D01")), 25, -60, "Seat ring alone at a bay, low angle along the channel: pad, step to the pocket, floor fillets",
     (148, 2, -67), 6, False),
    ("vr_12_below_noS1", (A0, CLOSE, ("S1",)), -60, 10, "From below with S1 removed (service view): heads 0.2 under the underside", (148, 0, -71), 12, True),
]
for name, a, elev, azim, title, centre, hw, below in VIEWS:
    if only and name not in only:
        continue
    path = os.path.join(HERE, name + ".png")
    kw = dict(centre=centre, half_w=hw) if centre else {}
    picture(its(*a), path, elev, azim, title + " (r4, read back from STEP)", tol=0.02 if centre else 0.05, ang=0.05 if centre else 0.1, below=below, **kw)
    print("wrote", path)
