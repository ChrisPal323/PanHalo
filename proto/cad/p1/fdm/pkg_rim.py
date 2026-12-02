"""Printed test version of P1, package "rim": M-D01 dome (printed stand-in for the glass), M-D02 seat ring, M-D05 top ring.

    python3 fdm/pkg_rim.py [--only M-D02,M-D05] [--fast] [--nochecks]

--fast: slicer off (printcheck only). --only: these part numbers only (the report then holds only them).
The r4 builders of lid_rim.py are used with r4 parameters overridden in THIS process only (section OVERRIDES below);
the r4 hub, nut and glass solids (lid_hub_nut.py, lid_glass.py) are the masters at the dome's hole and are not changed.
After run_package the package's own check rows are appended to fdm/out/rim_report.txt.
"""
import os
import sys
import time
from math import asin, atan, ceil, cos, degrees, floor, pi, radians, sin, sqrt, tan

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.dirname(HERE)
if P1 not in sys.path:
    sys.path.insert(0, P1)

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from fdm.tools import OUT, RULES, FdmPart, place, run_package  # noqa: E402
from params import GL_CZ, P  # noqa: E402

# ----------------------------------------------------------------------------------------------------------- OVERRIDES
# Only in this process, before lid_rim is imported (its module constants are read from P at import).
R4 = P["r4_rim"]
Z_STOP = -61.40          # clamp plane (wall tops = top ring underside): r4 -61.32 moved 0.08 down so that it is 11.6 above the seat plane (layer grid)
WALL_T = 0.9             # gland wall and outer wall 1.2 -> 0.9 (two lines): channel 5.3 -> 5.9 so that the boss can be 5.3 wide with 0.30 a side
P["wall_top_z"] = Z_STOP
P["wall_r"] = (144.3, 144.3 + WALL_T)              # gland wall inner face dia 288.6 kept (the dome's locating face)
P["rim_outer_wall_t"] = WALL_T                     # outer face dia 304.0 kept
RE_CH = 0.5 * ((152.0 - WALL_T) - (144.3 + WALL_T)) # 2.95: round ends of pockets and bays = half the channel
P["rim_pocket_end_R"] = RE_CH
P["rim_pocket_break"] = 0.4                        # every channel top edge 0.4 x 45 (the boss's root R0.5 passes over pockets too): root to break (0.3 + 0.4 - 0.5) / sqrt 2 = 0.14
R4["bay_break"] = 0.4                              # bays the same (r4 0.5): with 0.9 walls a 0.5 break leaves too little flat wall top
n_v, w_v, _d_v, a_v = P["rim_vent"]
P["rim_vent"] = (n_v, w_v, 0.4, a_v)                # breather slots 0.4 deep (two layers)
BOSS_W, BOSS_H = 5.3, 7.0
R4["boss"] = (BOSS_W, BOSS_W + 2.2, BOSS_H, 0.3, 0.5)   # stadium boss 5.3 x 7.5 (round ends R2.65 centred 1.10 either side of the screw), 7.0 high
R4["pad_h"] = 1.2                                  # pad top z -68.6 = 4.4 above the seat plane (layer grid); boss end -68.40: 0.20 above it
R4["pocket_ends"] = (R4["bay_len"] + RE_CH, 1.10 + 2 * RE_CH + R4["stop_web"])

import lid_rim  # noqa: E402  (after the overrides)
from lib import box, common_volume, cut_all, cylinder, fuse_all, min_distance, polar_xy, ring  # noqa: E402

Z_SEAT = P["seat_z"]                 # -73.0: the pan's seat plane = the seat ring's underside (S1's recess filled)
Z_WEB_BOT = lid_rim.Z_WEB_BOT        # -71.0 (r4 web underside: the countersink's mouth stays here)
Z_WEB_TOP = lid_rim.Z_WEB_TOP        # -69.8
Z_PAD = lid_rim.Z_PAD                # -68.6
Z_ROOF = lid_rim.Z_ROOF              # -61.40
Z_TOP = lid_rim.Z_TOP                # -59.40
Z_BOSS = lid_rim.Z_BOSS              # -68.40
RS = lid_rim.RS                      # 148.15
ANG = lid_rim.BOSS_ANG               # 15 + 30k
SCREW_PN = R4["screw_pn"]            # 92125A128, M3 x 8 flat head (BUILD.md BP-17)
CB_D = 7.0                           # counterbore for the head and the 2.0 key, from the underside to the r4 countersink mouth
HOLE_PASS = RULES["hole_M3_clear"]   # 3.5
HOLE_FORM = RULES["hole_M3_form"]    # 2.7: the screw cuts its own thread
FLOOR_SEEN = 2.8                     # solid PLA left between the blind hole's floor and the top ring's seen face

T0 = time.time()


def log(msg):
    print("[%5.1f s] %s" % (time.time() - T0, msg), flush=True)


def revolve(pts):
    """Closed (r, z) polygon revolved about z."""
    return cq.Workplane("XZ").polyline(pts).close().revolve(360.0, (0, 0, 0), (0, 1, 0)).val()


# =========================================================================================================== M-D05 top ring
def top_hole(a):
    """Blind dia 2.7 hole from the boss end, 0.4 x 45 lead-in, floor FLOOR_SEEN under the seen face."""
    x, y = polar_xy(RS, a)
    z_floor = Z_TOP - FLOOR_SEEN
    h = cylinder(HOLE_FORM / 2, Z_BOSS - 0.5, z_floor, x, y)
    lead = cq.Solid.makeCone(HOLE_FORM / 2 + 0.4 + 0.5, HOLE_FORM / 2, 0.4 + 0.5, V(x, y, Z_BOSS - 0.5), V(0, 0, 1))
    return h.fuse(lead)


def build_top_ring():
    body, _ = lid_rim.build_top_ring_body(holes=False)
    body = cut_all(body, [top_hole(a) for a in ANG], sequential=True)
    return body


# =========================================================================================================== M-D02 seat ring
def seat_tool(a, d_cb=CB_D):
    """From the underside (z -73.0): counterbore dia 7.0 with a 0.4 x 45 bed chamfer up to z -71.0, the r4 90 deg countersink
    (dia 6.8 at z -71.0) as a 45 deg roof, the dia 3.5 pass through pad and web."""
    x, y = polar_xy(RS, a)
    cb = cylinder(d_cb / 2, Z_SEAT - 0.5, Z_WEB_BOT, x, y)
    ch = cq.Solid.makeCone(d_cb / 2 + 0.4 + 0.5, d_cb / 2, 0.4 + 0.5, V(x, y, Z_SEAT - 0.5), V(0, 0, 1))
    d0 = lid_rim.CSK_D
    cone = cq.Solid.makeCone(d0 / 2, HOLE_PASS / 2, (d0 - HOLE_PASS) / 2, V(x, y, Z_WEB_BOT), V(0, 0, 1))
    hole = cylinder(HOLE_PASS / 2, Z_WEB_BOT - 0.1, Z_PAD + 0.5, x, y)
    return cb.fuse(ch).fuse(cone).fuse(hole)


def filler(r_out=164.5):
    """The recess of S1 filled: the underside flat at the seat plane z -73.0 from r 123.0 to r_out, 0.4 x 45 on both bed edges."""
    r0 = P["ring_r"][0]
    c = 0.4
    return revolve([(r0 + c, Z_SEAT), (r_out - c, Z_SEAT), (r_out, Z_SEAT + c), (r_out, Z_WEB_BOT + 0.1), (r0, Z_WEB_BOT + 0.1), (r0, Z_SEAT + c)])


def build_seat_ring():
    body, _ = lid_rim.build_seat_ring_body()
    body = body.fuse(filler()).clean()
    body = cut_all(body, [seat_tool(a) for a in ANG], sequential=True)
    return body


def trim_318(body):
    """The seat ring trimmed to dia 318 (r 159.0): brim edge 0.4 x 45 below, 0.8 x 45 above."""
    r = 159.0
    cutter = revolve([(r - 1.4, Z_SEAT - 1.0), (220.0, Z_SEAT - 1.0), (220.0, Z_WEB_TOP + 1.0), (r - 1.8, Z_WEB_TOP + 1.0),
                      (r, Z_WEB_TOP - 0.8), (r, Z_SEAT + 0.4)])
    return body.cut(cutter).clean()


# =========================================================================================================== parts
def rim_parts(only=None):
    parts = []
    want = lambda pn: only is None or pn in only  # noqa: E731
    fast = [(SCREW_PN, 12, "rim: from below through M-D02 into the bosses of M-D05 (BP-17, as BUILD.md)")]
    if want("M-D05"):
        log("top ring")
        tr = build_top_ring()
        pb, ops = place(tr, [("x", 180)])
        parts.append(FdmPart(
            "M-D05", "top-ring", 1, tr, pb, ops, replaces=["M-D05"],
            differs="PLA, printed seen face down. Bosses 5.3 wide (r4 4.8) with a dia 2.7 hole in which the M3 cuts its own thread (r4: tapped M3); "
                    "the seat ring's channel walls are 0.9 thick (r4 1.2) so that the bosses keep 0.30 a side. Clamp plane 0.08 lower (layer grid).",
            settings=dict(brim=5), fasteners=fast,
            notes="Brim 5 mm on the bed face (thin 2.0 plate, 304 across: its edge lifts without one); trim the brim off the seen edge with a knife."))
    if want("M-D02") or want("M-D02b"):
        log("seat ring")
        sr = build_seat_ring()
        if want("M-D02"):
            pb, ops = place(sr)
            parts.append(FdmPart(
                "M-D02", "seat-ring", 1, sr, pb, ops, replaces=["M-D02", "S1", "S2"],
                differs="PLA, printed underside down. The pan seal's recess is filled (underside flat at the seat plane); the 12 screw heads sit in "
                        "dia 7.0 counterbores 2.0 deep from below, then the r4 countersink as a 45 deg roof, pass dia 3.5. Channel walls 0.9 thick "
                        "(r4 1.2), channel 5.9 wide; clamp plane 0.08 lower; pad 1.20 high.",
                fasteners=fast,
                notes="No brim: 37,000 mm2 on the bed (est. enough); clean the bed with alcohol and let the part cool on the bed before taking it off."))
        if want("M-D02b"):
            st = trim_318(sr)
            pb, ops = place(st)
            parts.append(FdmPart(
                "M-D02", "seat-ring_for-320-bed", 1, st, pb, ops, replaces=["M-D02", "S1", "S2"],
                differs="As M-D02 seat-ring, brim trimmed from dia 329 to dia 318 for printers with a 320 mm bed (print this OR the full ring).",
                fasteners=fast, notes="Alternative file: print only one of the two seat rings."))
    return parts


if __name__ == "__main__":
    a = sys.argv[1:]
    only = None
    if "--only" in a:
        only = set(a[a.index("--only") + 1].split(","))
    ps = rim_parts(only)
    log("run_package")
    rc = run_package("rim", ps, slicer="--fast" not in a)
    log("done rc %d" % rc)
    sys.exit(rc)
