"""PanHalo P1, round r4 - checks of the work package "rim" (brief 10.18 item 2, 10.30; definition proto/docs/r4/R4_rim.md
revision B), measured on the model's own solids (lid_rim.build) and compared with the r3 rim (lid_rim.build_r3_reference).

    python3 r4_checks_rim.py                  all rows -> out/r4_checks_rim.txt / .json (exit code 1 on a FAIL)
    python3 r4_checks_rim.py pictures before  pictures of the r3 rim  -> review/r4_png/rim_before_*.png
    python3 r4_checks_rim.py pictures after   pictures of the r4 rim  -> review/r4_png/rim_after_*.png (and the sections)

Row ids RIM-nn follow the numbers of the definition's list "Checks the model must pass" (section 8.3); RIM-Nx are the
overlap rows against every neighbour; RIM-Hx the height; RIM-Kx the rows that prove the r3 sizes are kept.
"""
import os
import sys
from math import degrees, pi, radians, tan

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

PNG = os.path.join(HERE, "review", "r4_png")


# ------------------------------------------------------------------------------------------------ pictures
def _local(shape, ang, box6):
    """The shape turned by -ang about z (the feature at ang comes to +x), clipped to box6 (x0, x1, y0, y1, z0, z1)."""
    x0, x1, y0, y1, z0, z1 = box6
    s = shape.rotate(V(0, 0, 0), V(0, 0, 1), -ang)
    b = cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))
    try:
        c = s.intersect(b)
        return c if c.Volume() > 1e-6 else None
    except Exception:  # noqa
        return None


def _items(parts, ang, box6, hide=()):
    import renders_simple as R
    out = []
    for p in parts:
        if p.shape is None or p.pn in hide:
            continue
        s = _local(p.shape, ang, box6)
        if s is not None:
            out.append((s, R.colour(p)))
    return out


# name, elev, azim, title, centre (local: the screw at +x), half width, clip box, parts hidden, lit from below
VIEWS = [
    ("above", 62, 15, "Rim from above at a screw place (15 deg): the top ring's upper face", (148, 0, -60), 26,
     (118, 172, -40, 40, -80, -50), (), False),
    ("low_outside", 10, 12, "Rim from outside at a low angle, at a screw place", (150, 0, -66), 24, (118, 172, -40, 40, -80, -50), (), False),
    ("below_S1", -50, 15, "Rim from below with the pan silicone S1 in place (as the founder sees the STEP)", (150, 0, -72), 26,
     (118, 172, -40, 40, -80, -50), (), True),
    ("below_noS1", -50, 15, "Rim from below with S1 hidden: the seat ring's underside and the screw heads", (150, 0, -72), 26,
     (118, 172, -40, 40, -80, -50), ("S1",), True),
    ("below_close_noS1", -88, 0, "Straight from below, S1 hidden, close-up of one screw place", (148, 0, -71), 9,
     (130, 166, -14, 14, -80, -55), ("S1",), True),
    ("section_screw", 0, -90, "Section through a screw (plane through the axis and the screw), seen along +y", (147, 0, -66), 11,
     (118, 172, 0, 40, -80, -50), (), False),
]
VIEWS_AFTER = [
    ("section_pocket", 0, -90, "Section between two screws (30 deg after the screw, through a pocket), seen along +y", (147, 0, -66), 11,
     (118, 172, 0, 40, -80, -50), (), False),
    ("plan_z65", 90, -90, "Plan cut at z -65 seen from above: stadium boss in its bay, stop web, pocket (screw at +x)", (148, 0, -65), 10,
     (130, 166, -25, 25, -80, -65), (), False),
    ("seat_ring_bay", 45, 30, "Seat ring alone at a screw place: bay with its pad, stop web, pockets, hole", (148, 0, -66), 14,
     (118, 172, -40, 40, -80, -50), ("M-D05", "BP-17", "S1", "S2", "S3", "M-D01"), False),
    ("top_ring_boss", -40, 20, "Top ring alone from below: stadium boss with its blind hole and root radius", (148, 0, -64), 10,
     (130, 166, -25, 25, -80, -50), ("M-D02", "BP-17", "S1", "S2", "S3", "M-D01"), True),
    ("developed_cut", 0, 0, "Cut along the screw circle (outer half removed): stop web, boss, pad, screw, pocket floors", (148, 0, -66), 11,
     (118, 148.15, -30, 30, -80, -50), (), False),
]


def pictures(which):
    import renders_simple  # noqa: F401
    from review.r4_tools import picture
    import lid_glass
    import lid_rim
    g = lid_glass.build()[0][0]
    if which == "before":
        parts = lid_rim.build_r3_reference(glass=g.shape) if hasattr(lid_rim, "build_r3_reference") else lid_rim.build(glass=g.shape)[0]
        views, ang = VIEWS, 15.0
    else:
        parts = lid_rim.build(glass=g.shape)[0]
        views, ang = VIEWS + VIEWS_AFTER, 15.0
    parts = list(parts) + [g]
    os.makedirs(PNG, exist_ok=True)
    out = []
    for name, elev, azim, title, centre, hw, box6, hide, below in views:
        a = ang + (15.0 if name == "section_pocket" else 0.0)
        its = _items(parts, a, box6, hide)
        path = os.path.join(PNG, "rim_%s_%s.png" % (which, name))
        picture(its, path, elev, azim, "%s (%s)" % (title, "r3" if which == "before" else "r4"), centre=centre, half_w=hw,
                tol=0.01, ang=0.05, below=below)
        out.append(path)
        print("  wrote", os.path.relpath(path, HERE))
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "pictures":
        pictures(a[1] if len(a) > 1 else "after")
        sys.exit(0)
    sys.exit(run().report())  # noqa: F821  (defined below once the rows are written)
