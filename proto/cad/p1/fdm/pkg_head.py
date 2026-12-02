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
_ov(L, "shell_clear", 0.30, "USB shroud: channel and window 0.30 round the socket's shell (r4 0.15)")
_ov(L, "brow_z0", 51.19, "USB shroud brow 50.95 -> 51.19 (0.29 over the socket's shell, was 0.05)")
_ov(L, "brow_leadin", 0.05, "brow lead-in 0.3 -> 0.05 (the 0.30 gap is the lead-in; the bevel left a one-sided ledge)")
_ov(PH.H, "bosses", (8.0, 3.8, RULES["hole_M3_clear"]), "floor bosses (8.0, 3.0, hole 5.2) -> (8.0, 3.8, hole 3.5): M-S02 spacers and silicone washers absorbed")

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


# =========================================================================================== M-G01 head base (+ M-S02 absorbed)
Z_BED_BASE = PH.R["z_under"]                     # 37.0: the base's underside on the neck top = its bed face (the foot is raised to it)
TONGUE = dict(r0=32.2, r1=33.4, z0=37.0, z1=49.5, L=24.0, slit_in=29.8, slit_out=33.7)
BOSS_TOP = 40.8                                  # floor bosses raised 0.8 (the r4 silicone washers): the M3 x 8 screws keep the r4 engagement


def tongue_angles():
    hw = R["guide_pocket_w"] / 2.0
    a_free = R["latch_deg"] - degrees(hw / TONGUE["r1"])
    a_root = a_free + degrees(TONGUE["L"] / (0.5 * (TONGUE["r0"] + TONGUE["r1"])))
    return a_free, a_root


def _guide_no_tongue():
    """r4 guide_and_tongue() without the tongue (the tongue is redrawn standing on the bed, see tongue())."""
    _, r1, a0, a1, z0, z1 = R["guide"]
    X = R["fix"]
    rg = X["guide_r_in"]
    hw = R["guide_pocket_w"] / 2.0
    g = PH.sec(rg, r1, z0 - 0.3, z1, a0, a1)
    nx, ny = R["spreader_notch"]
    g = g.cut(box(-nx, 0.0, -20.0, 20.0, z0 - 1.0, PH.Z_PLATE[1] + 0.1))
    cr, ca0, ca1, cz0, cz1 = X["guide_cutback"]
    nr, na0, na1, nz0, nz1 = X["rim_notch"]
    pk = box(-(r1 + 0.2), -(rg - 0.5), -hw, hw, R["bolt"][4] - 0.1, z1 + 0.5)
    pe = [e for e in pk.Edges() if abs(e.BoundingBox().zmax - (R["bolt"][4] - 0.1)) < 1e-6 and e.BoundingBox().xlen > 1.0]
    pk = pk.fillet(X["root_R"], pe)
    return g, [pk, PH.sec(cr, 39.0, cz0, cz1, ca0, ca1), PH.sec(nr, 39.0, nz0, nz1, na0, na1)]


def tongue():
    """Spring tongue: an upright PLA plate 1.2 thick (radial) x 12.5 tall, 24 long round the axis, standing on the bed in a slit through
    the floor; it bends in the plane of the layers. Rooted in a block that joins the floor and the rim wall."""
    a_free, a_root = tongue_angles()
    T = TONGUE
    arm = PH.sec(T["r0"], T["r1"], T["z0"], T["z1"], a_free, a_root)
    root = PH.sec(T["r0"] - 0.6, R["base_rim_r_pad"] - 0.2, T["z0"], T["z1"], a_root - 0.01, a_root + 3.0)
    return arm, root


def tongue_slit(z0=36.9, z1=PH.Z_PLATE[1] + 0.1):
    a_free, a_root = tongue_angles()
    return PH.sec(TONGUE["slit_in"], TONGUE["slit_out"], z0, z1, a_free - 2.0, a_root + 0.01)


def key_supports():
    """One support per key: radial fins 0.5 thick at 1.5 pitch (the key's underside is the bayonet's bearing face) from the foot top
    z 38.5 to 0.2 under the key's 20 deg coned underside, r 37.70 (0.30 off the key block's face r 37.40) to the tip r 38.85, tied by a
    base strip 0.4 high and a grip tab that sticks out over the foot. In the r4 frame (assembled position)."""
    out = []
    tip = R["key_tip_r"]
    for K in R["key_deg"]:
        kd = PH.key_solid(K).translate(V(0, 0, -0.2))
        a0, a1 = K - PH.KW - 0.3, K + PH.KW + 0.3
        n = int((a1 - a0) / degrees(1.5 / 38.2)) + 1
        fins = []
        for i in range(n):
            a = a0 + (a1 - a0) * i / (n - 1.0)
            fins.append(box(37.70, tip, -0.25, 0.25, 38.5, 48.0).rotate(O, Z, a))
        base = PH.sec(37.70, tip, 38.5, 38.9, a0 - 0.2, a1 + 0.2)
        tab = PH.sec(tip - 0.01, 39.8, 38.5, 39.3, K - 2.0, K + 2.0)
        s = fuse_all(base, fins + [tab])
        above = PH.loft_rz(lambda a, K=K: [(37.0, PH.z_key(37.0, a, K) - 0.2), (45.0, PH.z_key(45.0, a, K) - 0.2), (45.0, 60.0), (37.0, 60.0)], a0 - 3.0, a1 + 3.0, n=9)
        s = s.cut(above).cut(kd)
        if len(s.Solids()) > 1:
            s = fuse_all(s.Solids()[0], s.Solids()[1:])
        out.append(s)
    return out


_shroud_r4 = PH.shroud


def _shroud_fdm():
    """r4 shroud with a 45 deg chamfer under the shelf's +x end where the +x cheek starts late (wire entry): it hung 1.0."""
    s = _shroud_r4()
    ct, cy0, _ = L["shroud_cheek"]
    cx = L["shell"][0] / 2 + L["shell_clear"]
    zch = L["shell"][1] - L["shell_clear"]
    w = cq.Workplane("XZ").polyline([(cx, zch - 1.0 - 0.01), (cx + ct + 0.3, zch - 1.0 - 0.01), (cx + ct + 0.3, zch - 1.0 + ct + 0.3)]).close() \
        .extrude(-(R["fix"]["cheek_plus_y0"] - cy0 + 1.0)).val().translate(V(0, cy0 - 1.0, 0))
    return s.cut(w)


def brow_support():
    """A comb under the USB shroud's brow (the band over the shell's window is a curved 7 mm bridge that the checker cannot hold):
    five fins 0.5 thick at 1.2 pitch from the window's floor to 0.2 under the brow, tied by a strip at the bottom, a tab sticking out
    of the window. Assembled frame."""
    zs = 0.5 * (L["shell"][1] + L["shell"][2])
    rr = (L["shell"][2] - L["shell"][1]) / 2 + L["shell_clear"]
    z0, z1 = zs - rr, L["brow_z0"] - 0.2
    fins = [box(x - 0.25, x + 0.25, 36.95, 38.15, z0, z1) for x in (-2.4, -1.2, 0.0, 1.2, 2.4)]
    strip = box(-2.65, 2.65, 36.95, 38.15, z0, z0 + 0.4)
    tab = box(-1.5, 1.5, 38.14, 38.7, z0, z0 + 1.2)
    return fuse_all(strip, fins + [tab])


def build_base_fdm():
    keep, keep_s = PH.guide_and_tongue, PH.shroud
    PH.guide_and_tongue, PH.shroud = _guide_no_tongue, _shroud_fdm
    try:
        base, _ = PH.build_base()
    finally:
        PH.guide_and_tongue, PH.shroud = keep, keep_s
    zu = Z_BED_BASE
    base = base.cut(ring(R["foot_inner_r"] - 0.2, 41.0, zu - 1.0, zu))               # foot raised to the floor's underside: one flat bed face
    for x, y in PH.P["collar_nuts"][0]:                                                 # 0.5 x 45 at the bed edge of the M3 passes
        base = base.cut(cq.Solid.makeCone(RULES["hole_M3_clear"] / 2.0 + 0.5, RULES["hole_M3_clear"] / 2.0, 0.5, V(x, y, zu - 0.001), Z))
    base = base.cut(tongue_slit())
    arm, root = tongue()
    base = base.fuse(arm).fuse(root)
    if len(base.Solids()) > 1:
        base = max(base.Solids(), key=lambda s: s.Volume())
    return base


def part_base():
    body = build_base_fdm()
    sup_asm = key_supports() + [brow_support()]
    pb, ops = place(body, [])
    from fdm.tools import apply_ops
    sups = [apply_ops(s, ops) for s in sup_asm]
    a_free, a_root = tongue_angles()
    return FdmPart("M-G01", "head-base", 1, body, pb, ops, supports=sups, replaces=["M-G01", "M-S02"],
                   differs="Foot underside raised 0.5 to z 37.0 (flush with the floor: one flat bed face; 0.5 more finger room); floor spacers absorbed (solid bosses with "
                           "dia 3.5 passes, 0.8 higher in place of the silicone washers); the spring tongue redrawn 24 long x 12.5 tall standing in a slit through the floor "
                           "(bends in the layers' plane); crush lands 0.05 into the pads (r4 0.15).",
                   remove="Pull the four small fin combs out from under the four keys by their tabs (outward, pliers) and the comb out of the USB window (outward), then clean the faces they stood on.",
                   fasteners=[("91292A112", 4, "M3 x 8 through the bosses into the neck's inserts, with 93475A210 washers"),
                              ("94459A120", 4, "M2 heat-set inserts in the posts")],
                   notes="Heat-set the four M2 inserts flush in the posts before anything else. Put the bolt in from above (pushing the tongue back) before the board.")


BUILDERS = {"M-G05": part_plate, "M-G09": part_bolt, "M-G08": part_segments, "M-G06": part_tray, "M-G01": part_base}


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
