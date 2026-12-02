"""Printed test version, package "tools": M-X06a hub spanner, M-X06b nut key, M-X10 practice block, M-X20 fit test (new), PLA.

    python3 fdm/pkg_tools.py                        all parts, slicer on, check rows appended to fdm/out/tools_report.txt
    python3 fdm/pkg_tools.py --only M-X10 --fast    one part (M-X06a, M-X06b, M-X10, M-X20 = its three pieces), slicer off
    --nochecks                                      skip the check rows

The r4 tools (lid_tools.spanner, nut_key; puck_drum.practice_block) are steel sheet and MJF nylon; here every tool is redrawn
for PLA on the founder's FDM printer and shaped to the PRINTED hub and nut (fdm/out/brep/M-H01_hub.brep, M-H02_clamp-nut.brep).
The spanner and the key are modelled in the lid frame where they sit when used (spanner on the hub above the dome, key on the
nut's posts below it). The practice block and the fit test are in their own frames (z 0 = bed).
M-X20 is printed as three pieces (bolt, ring, plate): run_package takes one solid per file, so they are three files
(M-X20a, M-X20b, M-X20c) that the founder puts on one plate in the slicer.
"""
import os
import sys
import time
from math import cos, pi, radians, sin, sqrt, tan

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.dirname(HERE)
if P1 not in sys.path:
    sys.path.insert(0, P1)

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from fdm.tools import RULES, FdmPart, OUT, place, run_package  # noqa: E402
from lib import box, common_volume, compound, cut_all, cylinder, fuse_all, min_distance, polar_xy, ring, rot  # noqa: E402
from params import P  # noqa: E402

TH = RULES["thread"]
CH = RULES["foot_chamfer"]                               # 0.4 x 45 on the bed-face edge of every fit, bore and thread start


# ================================================================================================ small helpers
def _rev(pts):
    """Solid of revolution of a closed (r, z) polygon about the z axis."""
    w = cq.Workplane("XZ").polyline(pts).close().wires().val()
    return cq.Solid.revolve(cq.Face.makeFromWires(w), 360.0, V(0, 0, 0), V(0, 0, 1))


def hole(x, y, d, z0, z1, bed=0.0, top=0.0):
    """Cutter for an upright round hole dia d from z0 to z1 with a 45 deg chamfer 'bed' at z0 and 'top' at z1 (0 = none).
    The cutter runs 1.0 past each end."""
    r = d / 2.0
    pts = [(0.0, z0 - 1.0), (r + bed + 1.0, z0 - 1.0), (r + bed + 1.0, z0 - 0.0001)] if bed else [(0.0, z0 - 1.0), (r, z0 - 1.0)]
    if bed:
        pts = [(0.0, z0 - 1.0), (r + bed + 1.0, z0 - 1.0), (r + bed, z0), (r, z0 + bed)]
    if top:
        pts += [(r, z1 - top), (r + top, z1), (r + top + 1.0, z1 + 1.0), (0.0, z1 + 1.0)]
    else:
        pts += [(r, z1 + 1.0), (0.0, z1 + 1.0)]
    return _rev(pts).translate(V(x, y, 0))


def blind(x, y, d, depth, z_top, lead=0.0):
    """Cutter for a blind hole dia d, 'depth' down from the face z_top, flat bottom, 45 deg lead-in 'lead' at the face."""
    r = d / 2.0
    zb = z_top - depth
    pts = [(0.0, zb), (r, zb)]
    if lead:
        pts += [(r, z_top - lead), (r + lead + 1.0, z_top + 1.0)]
    else:
        pts += [(r, z_top + 1.0)]
    pts += [(0.0, z_top + 1.0)]
    return _rev(pts).translate(V(x, y, 0))


def rounded_box(x0, x1, y0, y1, z0, z1, R):
    b = box(x0, x1, y0, y1, z0, z1)
    return cq.Workplane("XY").add(b).edges("|Z").fillet(R).val() if R else b


def _row(rows, id_, what, value, limit, ok):
    rows.append("%-8s %-100s %12s  %-28s %s" % (id_, what, value if isinstance(value, str) else "%.3f" % value, limit, "ok" if ok else "FAILED"))
    return ok


def _brep(name):
    f = os.path.join(OUT, "brep", name + ".brep")
    return cq.Shape.importBrep(f) if os.path.exists(f) else None


def probe_radius(shape, x, y, z):
    """Radius of a round hole measured on the solid: distance from a short axis segment at height z to the solid."""
    e = cq.Edge.makeLine(V(x, y, z - 0.05), V(x, y, z + 0.05))
    return min_distance(e, shape)


def probe_floor(shape, x, y, z_top):
    """Highest material under the hole axis below z_top (None if the hole goes through)."""
    c = cylinder(0.2, -50.0, z_top - 0.01, x, y)
    s = shape.intersect(c)
    return None if s.Volume() < 1e-6 else s.BoundingBox().zmax


def wall_round(shape, x, y, r, z0, z1, R_out=60.0):
    """Thinnest wall round a hole of radius r (axis x, y, from z0 to z1): distance from the hole's surface to the outside air
    in plan, measured on the solid: the air = a big box minus the shape, minus the hole itself."""
    air = box(x - R_out, x + R_out, y - R_out, y + R_out, z0, z1).cut(shape).cut(cylinder(r + 0.05, z0 - 1.0, z1 + 1.0, x, y))
    return min_distance(cq.Edge.makeLine(V(x, y, z0), V(x, y, z1)), air) - r


# ================================================================================================ M-X10 practice block
BLK = dict(size=(40.0, 20.0, 10.0), R=1.5,
           ins_m3=[(-14.0, 4.5), (-5.0, 4.5)], ins_m2=[(4.0, 4.5), (12.5, 4.5)],
           self_m3=(-12.0, -4.5), self_m2=(-2.0, -4.5), plunger=(9.0, -4.5))


def build_block():
    L_, W_, H_ = BLK["size"]
    blk = rounded_box(-L_ / 2, L_ / 2, -W_ / 2, W_ / 2, 0.0, H_, BLK["R"])
    d3, h3 = RULES["insert_M3"]
    d2, h2 = RULES["insert_M2"]
    cuts = [blind(x, y, d3, h3, H_, lead=0.5) for x, y in BLK["ins_m3"]]
    cuts += [blind(x, y, d2, h2, H_, lead=0.5) for x, y in BLK["ins_m2"]]
    cuts += [hole(*BLK["self_m3"], RULES["hole_M3_form"], 0.0, H_, bed=CH, top=0.3),
             hole(*BLK["self_m2"], RULES["hole_M2_form"], 0.0, H_, bed=CH, top=0.3),
             hole(*BLK["plunger"], RULES["hole_M4_form"], 0.0, H_, bed=CH, top=0.3)]
    b = cut_all(blk, cuts)
    assert b.isValid() and len(b.Solids()) == 1
    return b


def block_part():
    b = build_block()
    pb, ops = place(b, [])
    return FdmPart("M-X10", "practice-block", 1, b, pb, ops, replaces=["M-X10"],
                   differs="PLA instead of MJF nylon; 40 x 20 x 10 (r4 20 x 15 x 10) to hold the printed version's holes: two M3 and two M2 insert holes "
                           "of definition 2.6 (dia 4.1 x 5.8, dia 3.3 x 4.0, 0.5 x 45 lead-in), one M3 (dia 2.7) and one M2 (dia 1.75) self-cut hole and "
                           "one dia 3.6 hole for the M4 ball plunger, all through 10.",
                   fasteners=[("94459A130 (BUILD 5g)", 2, "M3 inserts, practice"), ("94459A120 (BUILD 5h)", 2, "M2 inserts, practice"),
                              ("91292A112 (BUILD 5c)", 1, "M3 x 8 cuts its thread in the dia 2.7 hole, practice"),
                              ("92125A052 (BUILD 5f)", 1, "M2 x 6 cuts its thread in the dia 1.75 hole, practice"),
                              ("85015A46 (BUILD 5i)", 1, "ball plunger cuts its thread in the dia 3.6 hole, then out again")],
                   notes="Holes seen from the top, the long side towards you: back row (left to right) M3 insert, M3 insert, M2 insert, M2 insert; "
                         "front row: M3 self-cut (dia 2.7), M2 self-cut (dia 1.75), ball plunger (dia 3.6).")


def block_rows(b):
    rows = []
    H_ = BLK["size"][2]
    items = [("BLK-01", "M3 insert hole", x, y, RULES["insert_M3"], 1.6) for x, y in BLK["ins_m3"]]
    items += [("BLK-02", "M2 insert hole", x, y, RULES["insert_M2"], 1.6) for x, y in BLK["ins_m2"]]
    items += [("BLK-03", "M3 self-cut hole", *BLK["self_m3"], (RULES["hole_M3_form"], 6.0), 1.35),
              ("BLK-04", "M2 self-cut hole", *BLK["self_m2"], (RULES["hole_M2_form"], 5.0), 1.35),
              ("BLK-05", "M4 plunger hole", *BLK["plunger"], (RULES["hole_M4_form"], 9.0), 1.35)]
    for id_, nm, x, y, (d, dep), wmin in items:
        r = probe_radius(b, x, y, H_ - min(dep, H_) / 2.0)
        fl = probe_floor(b, x, y, H_)
        depth = H_ - fl if fl is not None else H_
        insert = "insert" in nm
        ok_d = abs(2 * r - d) <= 0.02
        ok_h = abs(depth - dep) <= 0.02 if insert else depth >= dep - 1e-6
        _row(rows, id_ + "d", "%s at (%.1f, %.1f): diameter measured at mid-depth (definition 2.6: %.2f)" % (nm, x, y, d), 2 * r, "%.2f +-0.02" % d, ok_d)
        _row(rows, id_ + "h", "%s at (%.1f, %.1f): depth from the top face (%s)" % (nm, x, y, "blind" if fl is not None else "through"), depth,
             ("%.1f" % dep) if insert else ">= %.1f" % dep, ok_h)
        w = wall_round(b, x, y, r, 0.5, H_ - 1.0)
        _row(rows, id_ + "w", "%s at (%.1f, %.1f): thinnest wall round it in plan" % (nm, x, y), w, ">= %.2f" % wmin, w >= wmin - 1e-3)
    return rows


# ================================================================================================ main
def build_parts(only=None):
    parts = []
    if only in (None, "M-X10"):
        parts.append(block_part())
    return parts


def check_rows(parts):
    rows = []
    by = {p.pn: p for p in parts}
    if "M-X10" in by:
        rows += block_rows(by["M-X10"].body)
    return rows


if __name__ == "__main__":
    args = sys.argv[1:]
    only = args[args.index("--only") + 1] if "--only" in args else None
    t0 = time.time()
    parts = build_parts(only)
    print("built %d parts in %.0f s" % (len(parts), time.time() - t0), flush=True)
    rc = run_package("tools", parts, slicer="--fast" not in args)
    if "--nochecks" not in args:
        rows = check_rows(parts)
        bad = sum(1 for r_ in rows if r_.endswith("FAILED"))
        txt = "\ncheck rows of package tools (id, what is measured, value, limit, ok)\n" + "\n".join(rows) + "\ncheck rows: %d FAILED\n" % bad
        open(os.path.join(OUT, "tools_report.txt"), "a").write(txt)
        print(txt)
        rc = rc or (1 if bad else 0)
    print("total %.0f s" % (time.time() - t0))
    sys.exit(rc)
