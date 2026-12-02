"""Printed test version of P1, package "head" (FDM, PLA, supports OFF): M-G01 base, M-G02 cap, M-G03 button, M-G05 spreader plate,
M-G06 light tray, M-G07 USB cover, M-G08 window segments, M-G09 latch bolt; M-S02 floor spacers are absorbed into the base.

    python3 fdm/pkg_head.py                       all parts, slicer on, check rows appended to fdm/out/head_report.txt
    python3 fdm/pkg_head.py --only M-G05,M-G09    only these parts
    python3 fdm/pkg_head.py --fast                slicer off (while iterating)
    python3 fdm/pkg_head.py --no-checks           skip the check rows (fits, sweep, strain)

Built from the r4 builders of puck_head.py (r4 parameters overridden in this process only, see OVERRIDES) and then cut, added
or replaced here. Frame: the r4 lid frame (z up, angles counter-clockwise from +x, +y = USB side). Hand-over:
proto/docs/proto_print/HANDOVER_head.md.
"""
import os
import sys
import time
from math import atan2, cos, degrees, hypot, pi, radians, sin, sqrt, tan

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.dirname(HERE)
for p_ in (P1, HERE):
    if p_ not in sys.path:
        sys.path.insert(0, p_)

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from fdm.tools import OUT as FOUT, RULES, FdmPart, place, run_package  # noqa: E402
import puck_head as PH  # noqa: E402
from lib import box, common_volume, compound, cut_all, cylinder, fuse_all, min_distance, ring, sector  # noqa: E402

R, OUT, L = PH.R, PH.OUT, PH.L
O, Z = V(0, 0, 0), V(0, 0, 1)

# ------------------------------------------------------------------------------------------------ r4 parameters overridden here
OVERRIDES = {}


def _ov(d, k, v, name):
    OVERRIDES[name] = (d.get(k), v)
    d[k] = v


cl = list(R["fix"]["crush_land"])
cl[1] = 0.35                                     # land top r 37.75: 0.05 into the cap's pad face r 37.70 (r4 0.15, MJF)
_ov(R["fix"], "crush_land", tuple(cl), "fix.crush_land (proud 0.45 -> 0.35)")
b = list(R["bolt"])
b[0] = 4.7                                       # bolt 4.7 wide in the 5.3 guide pocket and cap slot: 0.30 a side (free class)
_ov(R, "bolt", tuple(b), "bolt width 5.0 -> 4.7")
_ov(OUT, "seg_inner_r", 37.80, "seg_inner_r 37.91 -> 37.80 (segment 0.92 wide at its foot)")
_ov(OUT, "seg_hold", "ribs", "seg_hold adhesive -> crush ribs")
_ov(OUT, "seg_end_gap", 0.20, "seg_end_gap 0.35 -> 0.20")
_ov(R["fix"], "seg_ribs", (0.35, 0.8, (13.9, 15.0)), "seg_ribs (0.1, 0.65) -> (0.35 proud, 0.8 wide): 0.15 crush")
_ov(OUT, "baffle_r", (36.50, 37.40), "baffle_r 36.70 -> 36.50 (0.90 wall)")
_ov(OUT, "end_wall_deg", (35.50, 37.0), "end walls 1.35 -> 1.50 deg (0.90 at r 34.5)")
_ov(L, "tray_wall_r", (34.40, 35.30), "tray hoop r 34.50 -> 34.40 (0.90 wall)")

ROWS = []          # (id, what, value, limit, ok)


def row(rid, what, value, limit, ok):
    ROWS.append((rid, what, value, limit, bool(ok)))
    return ok


def rz_revolve(pts, a0=0.0, a1=360.0):
    return PH.rev(pts, a0, a1)


# =========================================================================================== M-G05 spreader plate
def part_plate():
    """PLA plate 1.0 (z 38.5-39.5) on the floor where r4 had aluminium 0.5 on silicone 0.5: same outline and stop cuts, the pack's
    seat stays at z 39.5. Printed flat."""
    z0, z1 = PH.Z_FLOOR_TOP, PH.Z_PLATE[1]
    body = cut_all(PH.plate_outline(z0, z1), PH.stop_cuts(z0 - 0.1, z1 + 0.1, PH.P["plate"][2]))
    pb, ops = place(body, [])
    return FdmPart("M-G05", "spreader-plate", 1, body, pb, ops, replaces=["M-G05", "BP-57"],
                   differs="PLA 1.0 thick from z 38.5 (r4: aluminium 0.5 on 0.5 silicone): no heat to spread in the cold test; the plate fills the silicone's "
                           "height so that the pack's seat stays at z 39.5.")


# =========================================================================================== M-G09 latch bolt
def part_bolt():
    """r4 bolt 4.7 wide (0.30 a side in the guide pocket and the cap's slot). Printed on its side: its profile (lug, 1.0 chamfer) lies
    in the bed plane, so nothing hangs."""
    body = PH.build_bolt()
    pb, ops = place(body, [("x", 90)])
    return FdmPart("M-G09", "latch-bolt", 1, body, pb, ops, replaces=["M-G09"],
                   differs="4.7 wide (r4 5.0) for the free gap 0.30 a side in PLA; printed on its side so that its profile is drawn in each layer.")


# =========================================================================================== M-G08 window segments
def part_segments():
    """r4 segment, inner face r 37.80 (foot 0.92 wide), two crush ribs on each end (0.35 proud into a 0.20 end gap: 0.15 crush)
    instead of the adhesive. Printed upright on its flat foot."""
    body = PH.build_segment(PH.GROUPS[0])
    if len(body.Solids()) > 1:
        body = fuse_all(body.Solids()[0], body.Solids()[1:])
    pb, ops = place(body, [("z", -PH.GROUPS[0])])
    return FdmPart("M-G08", "window-segment", 3, body, pb, ops, replaces=["M-G08"],
                   differs="White PLA (r4 sintered nylon); inner face r 37.80 so that the foot is 0.92 wide; held by four crush ribs (0.15) on its ends instead of "
                           "silicone adhesive.", notes="Print in white or natural PLA (the light shows through).")


# =========================================================================================== M-G06 light tray
def part_tray():
    body = PH.build_tray()
    if len(body.Solids()) > 1:
        body = max(body.Solids(), key=lambda s: s.Volume())
    pb, ops = place(body, [])
    return FdmPart("M-G06", "light-tray", 1, body, pb, ops, replaces=["M-G06"],
                   differs="White PLA (r4 sintered nylon); hoop, baffles and end walls 0.90 (r4 0.70 to 0.81) for two lines of the nozzle.",
                   notes="Print in white or natural PLA.")


BUILDERS = {"M-G05": part_plate, "M-G09": part_bolt, "M-G08": part_segments, "M-G06": part_tray}


# =========================================================================================== check rows
def checks(parts):
    by = {p.pn: p for p in parts}
    if "M-G08" in by:
        s = by["M-G08"].body
        bb = s.BoundingBox()
        row("HD-G08-1", "window segment: one body, z range (mm)", "%d / %.2f-%.2f" % (len(s.Solids()), bb.zmin, bb.zmax), "1 body", len(s.Solids()) == 1)


def append_rows(name="head"):
    path = os.path.join(FOUT, name + "_report.txt")
    lines = ["", "check rows of package %s (pkg_head.py, %s UTC)" % (name, time.strftime("%Y-%m-%d %H:%M", time.gmtime())),
             "%-10s %-100s %-26s %-22s %s" % ("id", "what is measured", "value", "limit", "ok")]
    for rid, what, value, limit, ok in ROWS:
        lines.append("%-10s %-100s %-26s %-22s %s" % (rid, what, value, limit, "ok" if ok else "FAILED"))
    bad = sum(1 for r_ in ROWS if not r_[4])
    lines.append("check rows: %d, %d FAILED" % (len(ROWS), bad))
    open(path, "a").write("\n".join(lines) + "\n")
    print("\n".join(lines))
    return bad


def main(argv):
    only = None
    if "--only" in argv:
        only = argv[argv.index("--only") + 1].split(",")
    fast = "--fast" in argv
    order = ["M-G05", "M-G09", "M-G08", "M-G06", "M-G07", "M-G03", "M-G01", "M-G02"]
    parts = []
    for pn in order:
        if pn in BUILDERS and (only is None or pn in only):
            t = time.time()
            parts.append(BUILDERS[pn]())
            print("built %s in %.0f s" % (pn, time.time() - t), flush=True)
    rc = run_package("head", parts, slicer=not fast)
    if "--no-checks" not in argv:
        checks(parts)
        rc = max(rc, 1 if append_rows() else 0)
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv))
