"""Printed test version of P1, package "head" (FDM, PLA, supports OFF): M-G01 base, M-G02 cap, M-G03 button, M-G05 spreader plate,
M-G06 light tray, M-G07 USB cover, M-G08 window segments, M-G09 latch bolt; M-S02 floor spacers are absorbed into the base.

    python3 fdm/pkg_head.py                       all parts, slicer on, check rows appended to fdm/out/head_report.txt
    python3 fdm/pkg_head.py --only M-G05,M-G09    only these parts
    python3 fdm/pkg_head.py --fast                slicer off (while iterating)
    python3 fdm/pkg_head.py --no-checks           skip the check rows (fits, sweep, strain)
    python3 fdm/pkg_head.py --only M-G02 --keep   these parts (slicer on); the other parts' table rows and report lines of the last
                                                  run are kept (their STL and BREP files are not touched); check rows need a full run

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
cl[1] = 0.28                                     # land top r 37.68: 0.02 nominal gap to the cap's pad face r 37.70 (ruling 26: 0.00 to 0.05, no interference; r4 0.15 into it)
_ov(R["fix"], "crush_land", tuple(cl), "fix.crush_land (proud 0.45 -> 0.28: centring lands with 0.02 gap, ruling 26)")
b = list(R["bolt"])
b[0] = 4.7                                       # bolt 4.7 wide in the 5.3 guide pocket and cap slot: 0.30 a side (free class)
_ov(R, "bolt", tuple(b), "bolt width 5.0 -> 4.7")
_ov(R["fix"], "bolt_edge_chamfer", 0.5, "bolt's bottom long edges 0.3 -> 0.5 x 45 (clears the pocket's R0.5 roots by the free gap)")
_ov(OUT, "seg_inner_r", 37.80, "seg_inner_r 37.91 -> 37.80 (segment 0.92 wide at its foot)")
_ov(OUT, "seg_hold", "ribs", "seg_hold adhesive -> crush ribs")
_ov(OUT, "seg_end_gap", 0.20, "seg_end_gap 0.35 -> 0.20")
_ov(R["fix"], "seg_ribs", (0.35, 0.8, (13.9, 15.0)), "seg_ribs (0.1, 0.65) -> (0.35 proud, 0.8 wide): 0.15 crush")
_ov(OUT, "baffle_r", (36.81, 37.40), "baffle_r 36.70 -> 36.81 (0.30 off the LEDs' outer face r 36.51; baffle 0.59, under the 0.9 rule: lead to rule; C-head-1)")
_ov(OUT, "end_wall_deg", (35.50, 37.0), "end walls 1.35 -> 1.50 deg (0.90 at r 34.5)")
_ov(L, "tray_wall_r", (34.40, 35.30), "tray hoop r 34.50 -> 34.40 (0.90 wall)")
_ov(L, "shell_clear", 0.30, "USB shroud: channel and window 0.30 round the socket's shell (r4 0.15)")
_ov(L, "brow_z0", 51.199, "USB shroud brow 50.95 -> 51.199 (0.30 over the socket's shell, was 0.05; print z 14.2 on the layer grid; 0.001 under it because the r4 lead-in helper needs the brow inside its arc)")
_ov(L, "brow_leadin", 0.05, "brow lead-in 0.3 -> 0.05 (the 0.30 gap is the lead-in; the bevel left a one-sided ledge)")
_ov(R, "btn_hole_r", (11.6, 11.6), "button hole: straight r 11.6 (the cone of the TPU button gone), 45 deg seat chamfer under it")
_ov(R, "latch_slot", (5.3, 38.9, 50.1), "cap's bolt slot open at its bottom (floor 40.2 -> through): the floor would print as a one-sided ledge; the slot's flanks are the stop")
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
    body = cut_all(PH.plate_outline(z0, z1), PH.stop_cuts(z0 - 0.1, z1 + 0.1, PH.P["plate"][2]) + [plate_slit(z0 - 0.1, z1 + 0.1)])
    pb, ops = place(body, [])
    return FdmPart("M-G05", "spreader-plate", 1, body, pb, ops, replaces=["M-G05", "BP-57"],
                   differs="PLA 1.0 thick from z 38.5 (r4: aluminium 0.5 on 0.5 silicone): no heat to spread in the cold test; the plate fills the silicone's "
                           "height so that the pack's seat stays at z 39.5; cut where the latch's spring tongue stands.")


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
    allp = []
    for g in PH.GROUPS:
        sg = PH.build_segment(g)
        allp.append(fuse_all(sg.Solids()[0], sg.Solids()[1:]) if len(sg.Solids()) > 1 else sg)
    return FdmPart("M-G08", "window-segment", 3, body, pb, ops, replaces=["M-G08"], asm=compound(allp),
                   differs="White PLA (r4 sintered nylon); inner face r 37.80 so that the foot is 0.92 wide; held by four crush ribs (0.15) on its ends instead of "
                           "silicone adhesive.", notes="Print in white or natural PLA (the light shows through). Print the three pieces together on one plate (a single piece of 48 mm2 does not cool); a 3 mm brim helps the thin foot stay down.")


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
TONGUE = dict(r0=32.45, r1=33.35, z0=37.0, z1=49.5, L=25.0, slit_in=29.5, slit_out=33.7, R=0.8, ch=0.3, ch_in=0.15, ch_out=0.65, ch_top=0.6, root_deg=2.0)
# 0.9 thick, 25 long; outer face r 33.35: 0.35 into the bolt's flat inner face (x -33.0) as printed (ruling 76; was r 33.2, 0.2). Bed
# chamfers 0.15 inside / 0.65 outside so that its bottom stays the line r 32.6-32.7 at z 37.0 as before (0.21 square to the neck's
# trench edge r 33.0); a 0.6 x 45 chamfer on its top outer edge so that the bolt, put in from above, cams it inward (ch: the slit's edges)
BLOCK_DEG = (28.8, 33.3)                         # the step outside the rim wall (r 37.40-38.20) whose top was z 38.98 (C-head-11), measured 28.7-33.1 deg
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
    """Spring tongue: an upright PLA plate 0.9 thick (radial) x 12.5 tall, 25 long round the axis, standing on the bed in a slit through
    the floor; it bends in the plane of the layers. Rooted in a block that joins the floor and the rim wall."""
    a_free, a_root = tongue_angles()
    T = TONGUE
    arm = PH.sec(T["r0"], T["r1"], T["z0"], T["z1"], a_free, a_root)
    c = T["ch_in"]                                                                 # 0.15 x 45 inside: the bottom starts at r 32.6 (first-layer squash)
    arm = arm.cut(PH.rev([(T["r0"] - 0.1, T["z0"] - 0.1), (T["r0"] + c + 0.1, T["z0"] - 0.1), (T["r0"] - 0.1, T["z0"] + c + 0.1)], a_free - 1.0, a_root + 0.3))
    co = T["ch_out"]                                                               # 0.65 outside: at the neck's trench edge r 33.0 the tongue is 0.2 off it square to the face (ruling 25)
    arm = arm.cut(PH.rev([(T["r1"] + 0.1, T["z0"] - 0.1), (T["r1"] - co - 0.1, T["z0"] - 0.1), (T["r1"] + 0.1, T["z0"] + co + 0.1)], a_free - 1.0, a_root + 0.3))
    ct = T["ch_top"]                                                               # 0.6 x 45 on the top outer edge: the bolt's bottom edge lands on it and pushes the tongue in
    arm = arm.cut(PH.rev([(T["r1"] + 0.1, T["z1"] + 0.1), (T["r1"] - ct - 0.1, T["z1"] + 0.1), (T["r1"] + 0.1, T["z1"] - ct - 0.1)], a_free - 1.0, a_root + 0.3))
    root = PH.sec(T["r0"] - 1.2, R["base_rim_r_pad"] - 0.2, T["z0"], T["z1"], a_root - 0.01, a_root + T["root_deg"])
    Rf = T["R"]                                                                    # R0.8 (ruling 25) in both inside corners where the tongue meets its root (rule 2.3)
    for r_, sgn in ((T["r1"], 1.0), (T["r0"], -1.0)):
        x0, x1 = sorted((r_ - sgn * 0.05, r_ + sgn * Rf))
        fill = box(x0, x1, -Rf, 0.05, T["z0"], T["z1"]).cut(cylinder(Rf, T["z0"] - 1.0, T["z1"] + 1.0, r_ + sgn * Rf, -Rf))
        root = root.fuse(fill.rotate(O, Z, a_root))
    return arm, root


def tongue_slit(z0=36.9, z1=PH.Z_PLATE[1] + 0.1):
    """The slit through the floor round the tongue, with 0.4 x 45 on its bed edges."""
    a_free, a_root = tongue_angles()
    T, c = TONGUE, TONGUE["ch"]
    s = PH.sec(T["slit_in"], T["slit_out"], z0, z1, a_free - 2.0, a_root + 0.01)
    s = s.fuse(PH.rev([(T["slit_out"] - 0.1, z0), (T["slit_out"] + c + 0.1, z0), (T["slit_out"] - 0.1, T["z0"] + c + 0.1)], a_free - 2.0, a_root + 0.01))
    s = s.fuse(PH.rev([(T["slit_in"] + 0.1, z0), (T["slit_in"] - c - 0.1, z0), (T["slit_in"] + 0.1, T["z0"] + c + 0.1)], a_free - 2.0, a_root + 0.01))
    return s


def plate_slit(z0, z1):
    """The plate is cut from the tongue's slit out to its edge (no sliver left outside the slit)."""
    a_free, a_root = tongue_angles()
    return PH.sec(TONGUE["slit_in"], 37.0, z0, z1, a_free - 2.0, a_root + 0.01)


SUP = dict(fin=0.5, pitch=1.5, gap=0.2, strip=0.4, foot_gap=0.2, notch=0.6, plan=0.3)   # designed supports: rulings 14, 20, 21


def key_comb_span(K):
    return K - PH.KW - 0.3, K + PH.KW + 0.3


def key_foot_cuts():
    """Under each key comb the foot's top face (z 38.5 = print z 1.5, off the layer grid) is cut to z 38.4 (print z 1.4) over the comb's
    footprint + 0.3 (r 37.45 to 39.55, across the moat r 38.5-39.0): the comb's foot strip starts at z 38.6, one empty layer over it
    (ruling 14)."""
    return [PH.sec(37.45, 39.55, 38.4, 38.55, key_comb_span(K)[0] - 0.7, key_comb_span(K)[1] + 0.7) for K in R["key_deg"]]


def key_supports():
    """One comb per key (ruling 14: it stands on the foot, a hidden face, with one empty layer under its foot strip): radial fins 0.5
    thick at 1.5 pitch (the key's coned underside is the bayonet's bearing face) from the foot strip to 0.2 under the key's underside
    (cone 20 deg and helix: the fin top follows it one layer below), r 37.90 (outside the key's R0.5 root fillet r 37.40-37.90, which
    a fin from r 37.70 touched within 0.036) to the key tip 38.85; toothed tops: each fin has two teeth, r 37.90-38.20 and
    38.55-38.85 (0.60 of its 0.95 = 63 %; a fin this short has no room for 1.0 teeth 1.5 apart, and one tooth in the middle left the
    key's tip a 0.68 ledge), between them it ends 0.8 under the face. Foot strip
    1.5 wide (r 37.75-39.25), z 38.6-39.0 (print 1.6-2.0), and a grip block r 38.90-39.25 to
    z 40.2 for flat pliers. In the r4 frame (assembled position, bed = z 37.0)."""
    out = []
    tip = R["key_tip_r"]
    for K in R["key_deg"]:
        kd = PH.key_solid(K).translate(V(0, 0, -SUP["gap"]))
        a0, a1 = key_comb_span(K)
        n = int((a1 - a0) / degrees(SUP["pitch"] / 38.2)) + 1
        fins = [box(37.90, tip, -0.25, 0.25, 38.9, 48.0).rotate(O, Z, a0 + (a1 - a0) * i / (n - 1.0)) for i in range(n)]
        base = PH.sec(37.75, 39.25, 38.6, 39.0, a0 - 0.2, a1 + 0.2)
        tab = PH.sec(38.90, 39.25, 38.6, 40.2, K - 2.0, K + 2.0)
        s_ = fuse_all(base, fins + [tab])
        above = PH.loft_rz(lambda a, K=K: [(37.0, PH.z_key(37.0, a, K) - 0.2), (45.0, PH.z_key(45.0, a, K) - 0.2), (45.0, 60.0), (37.0, 60.0)], a0 - 3.0, a1 + 3.0, n=9)
        notch = PH.loft_rz(lambda a, K=K: [(37.0, PH.z_key(37.0, a, K) - 0.8), (45.0, PH.z_key(45.0, a, K) - 0.8), (45.0, 60.0), (37.0, 60.0)], a0 - 3.0, a1 + 3.0, n=9)
        notch = notch.intersect(ring(38.20, 38.55, 38.0, 60.0))
        s_ = s_.cut(above).cut(kd).cut(notch)
        if len(s_.Solids()) > 1:
            s_ = fuse_all(s_.Solids()[0], s_.Solids()[1:])
        out.append(s_)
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


BROW = dict(x=(-2.4, -1.2, 0.0, 1.2, 2.4), y=(36.95, 38.15), tooth=(37.55, 38.05), strip_y=(36.70, 38.20), z_floor=47.2)


def brow_floor_cut():
    """The window floor under the brow comb (z 47.29 = print z 10.29, off the grid) is cut to z 47.2 (print z 10.2) over the comb's
    footprint + 0.3: the comb's foot strip starts at z 47.4, one empty layer over it (ruling 14)."""
    return box(-2.95, 2.95, BROW["strip_y"][0] - 0.3, BROW["strip_y"][1] + 0.3, BROW["z_floor"], 47.4)


def brow_support():
    """A comb under the USB shroud's brow (flat at z 51.20 = print 14.2 between x -3.0 and 3.0, the band over the shell's window):
    five fins 0.5 thick at 1.2 pitch, tops at z 51.00 (one layer under the brow) only on the band y 37.55-38.05 under the brow
    (0.50 of the fin's 1.20 = 42 %), elsewhere 0.6 lower; foot strip 1.5 wide (y 36.70-38.20) z 47.4-47.8 (print 10.4-10.8), one
    empty layer over the floor cut to 47.2; a tab out of the window for pliers. Assembled frame."""
    z0, z1 = BROW["z_floor"] + SUP["foot_gap"], L["brow_z0"] - SUP["gap"]
    y0, y1 = BROW["y"]
    fins = []
    for x in BROW["x"]:
        f = box(x - 0.25, x + 0.25, y0, y1, z0, z1)
        f = f.cut(box(x - 0.3, x + 0.3, y0 - 0.1, BROW["tooth"][0], z1 - SUP["notch"], z1 + 0.1)).cut(box(x - 0.3, x + 0.3, BROW["tooth"][1], y1 + 0.1, z1 - SUP["notch"], z1 + 0.1))
        fins.append(f)
    strip = box(-2.65, 2.65, BROW["strip_y"][0], BROW["strip_y"][1], z0, z0 + SUP["strip"])
    tab = box(-1.5, 1.5, BROW["strip_y"][1] - 0.01, 38.7, z0, z0 + 1.2)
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
    base = cut_all(base, key_foot_cuts() + [brow_floor_cut()])
    base = base.cut(PH.sec(37.40, 38.35, 38.8, 39.1, BLOCK_DEG[0], BLOCK_DEG[1]))      # C-head-11: the block at 30-33 deg (top z 38.98) lowered to z 38.8 (print 1.8): 0.2 under the cap's pad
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
                           "dia 3.5 passes, 0.8 higher in place of the silicone washers); the spring tongue redrawn 25 long x 12.5 tall x 0.9 standing in a slit through the floor, 0.35 into the bolt as printed "
                           "(bends in the layers' plane); centring lands 0.02 short of the cap's pads (a gap, no interference: ruling 26; r4 0.15 into them).",
                   remove="Pull the four small fin combs out from under the four keys by their tabs (outward, pliers) and the comb out of the USB window (outward), then clean the faces they stood on.",
                   fasteners=[("91292A112", 4, "M3 x 8 through the bosses into the neck's inserts, with 93475A210 washers"),
                              ("94459A120", 4, "M2 heat-set inserts in the posts")],
                   notes="Heat-set the four M2 inserts flush in the posts before anything else. The four M3 x 8 into the neck's inserts and the four M2 x 6 of the board: "
                         "turn each in until the head sits and the screw stops turning easily, then stop; the next day, if one has gone slack, until its head sits again, then stop. "
                         "Put the bolt in from above (it pushes the tongue back on the tongue's top chamfer) before the board. The pack lies loose in its pocket; lay a small "
                         "folded piece of paper towel on top of it before the board goes on, so that it cannot rattle. Never clamp or squeeze the pack.")


# =========================================================================================== M-G02 head cap
BTN_EDGE = 0.2           # chamfer on the button hole's seen edge (the cap's bed face): C-head-7
BTN_SEAT = 65.9          # r + z of the 45 deg seat under the button hole: from (11.6, 54.3) to (12.3, 53.6)
USB = dict(w=13.2, h=7.3, zc=L["port_open"][2])


def usb_cuts_fdm():
    """The cap's USB opening for the rigid plug: the plain 13.2 x 7.3 stadium through the wall and the r4 bore relief (no strap notch,
    no anchor recess, no counterbore: there is no TPU cover)."""
    from puck_lib import stadium_y
    cuts = [stadium_y(USB["w"], USB["h"], 30.0, 42.0, USB["zc"])]
    ur, ua0, ua1, uz0, uz1 = R["usb_relief"]
    cuts.append(PH.sec(R["cap_wall_r"][0] - 0.2, ur, uz0 - 0.1, uz1, ua0, ua1))
    return cuts


def pocket_span(K):
    return K - PH.PD + degrees(0.30 / 38.5), K + PH.TURN - PH.PD - degrees(0.30 / 38.5)


POCKET_ROOF = 49.6       # under each pocket comb the roof (z 49.5 = print z 5.1, off the grid) is cut to z 49.6 (print z 5.0)


def pocket_roof_cuts():
    return [PH.sec(37.10, R["pocket_r"], R["pocket_z"][1] - 0.05, POCKET_ROOF, *pocket_span(K)) for K in R["key_deg"]]


def pocket_supports():
    """One comb in each of the four pockets (as printed, top face down, the 20 deg coned lip hangs over the pocket). Ruling 14: it
    stands on the pocket's roof (a hidden face 0.6 over the key's top, cut to print z 5.0) with one empty layer under its foot
    strip (z 49.4-49.0 = print 5.2-5.6, r 37.10-38.90: 1.8 wide, 0.45 of it sticks out of the pocket's open side: the grip for
    flat pliers). Radial fins 0.5 at 1.5 pitch from the strip to 0.2 off the lip's face, r 37.60 to 38.90 (0.30 off the pocket's
    back wall r 39.20), 0.30 clear of the closed end and of the entry; toothed tops: two teeth per fin, r 37.60-38.00 and 38.50-38.90
    (0.80 of 1.30 = 62 %; with 0.7 between the teeth the lip's entry end hung 0.70), between them the fin ends 0.8 off the lip. Assembled frame."""
    out = []
    rb = R["pocket_r"] - SUP["plan"]
    zs0 = POCKET_ROOF - SUP["foot_gap"]
    for K in R["key_deg"]:
        a0, a1 = pocket_span(K)
        n = max(2, int((a1 - a0) / degrees(SUP["pitch"] / 38.2)) + 1)
        fins = [box(37.60, rb, -0.25, 0.25, 38.0, zs0 - SUP["strip"] + 0.01).rotate(O, Z, a0 + 0.4 + (a1 - a0 - 0.8) * i / (n - 1.0)) for i in range(n)]
        da = degrees(0.30 / 38.0)                                                     # 0.30 in plan off the roof left uncut at the ends
        strip = PH.sec(37.10, rb, zs0 - SUP["strip"], zs0, a0 + da, a1 - da)
        s_ = fuse_all(strip, fins)
        below = PH.loft_rz(lambda a, K=K: [(37.0, 30.0), (45.0, 30.0), (45.0, PH.z_lip(45.0, a, K) + 0.2), (37.0, PH.z_lip(37.0, a, K) + 0.2)], a0 - 2.0, a1 + 2.0, n=9)
        notch = PH.loft_rz(lambda a, K=K: [(37.0, 30.0), (45.0, 30.0), (45.0, PH.z_lip(45.0, a, K) + 0.8), (37.0, PH.z_lip(37.0, a, K) + 0.8)], a0 - 2.0, a1 + 2.0, n=9)
        notch = notch.intersect(ring(38.00, 38.50, 30.0, 50.0))
        s_ = s_.cut(below).cut(notch)
        if len(s_.Solids()) > 1:
            s_ = fuse_all(s_.Solids()[0], s_.Solids()[1:])
        out.append(s_)
    return out


SLOT_OFF = 0.32           # ruling 85: the slot combs' tops 0.32 under the lower lip along its 45 deg face (0.30 in plan + 0.02 for the facets)


def slot_supports():
    """One comb per window slot. As printed (top face down) the slot's lower lip (z - r = 13.18, the window segment's seat) is a
    45 deg face, but it meets the outer chamfer in a ridge 23.5 mm long that starts in mid-air at print z 1.81, r 39.61 (printcheck
    without these combs: ledge 23.52 mm at print z 1.8 in all three slots). The comb stands on the BED outside the cap: radial fins
    0.5 thick at 1.5 pitch (a functional face: 1.5 pitch), r 38.55 (0.35 off the upper lip's edge r 38.20) to 40.8, from the bed to
    one layer (0.2 in z) under the lower lip; 0.30 clear of the slot's ends; toothed tops: teeth r 38.55-38.85 and 39.30-39.70 (the
    ridge), 0.8 under the lip between them; tied by a strip on the bed with a tab. Assembled frame (bed = z 54.6).
    Ruling 85 (A-print-4): the comb's top follows the 45 deg lip SLOT_OFF (0.32) under it, not 0.2: in every layer the comb then keeps
    0.30 or more in plan from the lip and its chamfer (0.2 gave 0.188 and about 0.33 mm2 of lip directly on each comb, because a 45 deg
    face 0.2 over a support touches it layer by layer); the ridge's first layer (print z 1.8) still lies over the outer tooth with
    one empty layer under it."""
    out = []
    zt = R["cap_plate_z"][1]
    lo = 13.18 + SLOT_OFF
    h = L["win_half_deg"]
    for g in PH.GROUPS:
        a0, a1 = g - h + degrees(0.55 / 38.55), g + h - degrees(0.55 / 38.55)     # fin's side face 0.30 off the slot's end at r 38.55
        n = int((a1 - a0) / degrees(SUP["pitch"] / 39.0)) + 1
        fins = [box(38.55, 40.8, -0.25, 0.25, 50.0, zt).rotate(O, Z, a0 + (a1 - a0) * i / (n - 1.0)) for i in range(n)]
        band = PH.rev([(38.0, 38.0 + lo), (41.0, 41.0 + lo), (41.0, zt), (38.0, zt)], a0 - 0.5, a1 + 0.5)
        notch = PH.rev([(38.85, 38.0 + lo), (39.30, 38.0 + lo), (39.30, 39.30 + lo + 0.6), (38.85, 38.85 + lo + 0.6)], a0 - 0.5, a1 + 0.5)
        strip = PH.sec(38.55, 40.8, zt - 0.4, zt, a0, a1)
        tab = PH.sec(40.7, 42.5, zt - 0.4, zt, g - 2.0, g + 2.0)
        s_ = fuse_all(strip, fins + [tab]).intersect(fuse_all(band, [tab])).cut(notch)
        if len(s_.Solids()) > 1:
            s_ = fuse_all(s_.Solids()[0], s_.Solids()[1:])
        out.append(s_)
    return out


def usb_support():
    """A comb in the USB opening (as printed, top face down, the opening's lower flat z 45.6 = print z 9.0 is its roof): fins 0.5
    thick at 1.5 pitch across the opening, each standing on the bed outside the cap (y 40.7-41.7) and reaching in at 45 deg to 0.2
    under the opening's edge (print z 8.8), kept 0.30 in plan from the opening's round ends (the fin region is the opening moved
    0.3 each way in x and 0.2 each way in z, intersected); toothed tops: within the wall (y 38.5-40.0) each fin ends 0.8 under the
    edge on y 39.00-39.50 and touches on both sides of it (about 0.6 of the 1.1 under the wall); tied by a strip on the bed with a tab. Assembled frame
    (bed = z 54.6)."""
    from puck_lib import stadium_y
    w, hh, zc = USB["w"], USB["h"], USB["zc"]
    zt = R["cap_plate_z"][1]
    S = stadium_y(w, hh, 30.0, 40.75, zc)
    sh = lambda s_, dx, dz: s_.translate(V(dx, 0, dz))                                  # noqa: E731
    reg_in = sh(S, 0.3, 0).intersect(sh(S, -0.3, 0)).intersect(sh(S, 0, 0.2)).intersect(sh(S, 0, -0.2))
    rr = hh / 2.0
    xe = w / 2.0 - 0.3 - 0.25
    region = reg_in.fuse(box(-xe - 0.25, xe + 0.25, 40.6, 42.0, 30.0, zt))
    deep = sh(S, 0, 0.8).intersect(sh(S, 0, -0.8))
    band = sh(S, 0, 0.2).intersect(sh(S, 0, -0.2)).cut(deep)                           # the 0.6 under the carried edge
    notch = band.intersect(box(-8, 8, 39.00, 39.50, 30, 60))
    fins = []
    x = -xe
    while x <= xe + 1e-6:
        dx = max(0.0, abs(x) - (w / 2.0 - rr)) + 0.25
        zl = zc - sqrt(max(rr * rr - dx * dx, 0.0)) if dx < rr else zc
        pts = [(38.6, zl - 1.0), (41.7, zl - 1.0), (41.7, zt), (40.7, zt), (40.7, zl + 2.9), (38.6, zl + 0.8)]
        f = cq.Workplane("YZ").polyline(pts).close().extrude(0.5).val().translate(V(x - 0.25, 0, 0))
        f = f.intersect(region).cut(notch)
        if f.Volume() > 0.05:
            fins.append(f)
        x += 1.5
    strip = box(-xe - 0.25, xe + 0.25, 40.7, 41.7, zt - 0.4, zt)
    tab = box(-1.5, 1.5, 41.6, 43.0, zt - 0.4, zt)
    s_ = fuse_all(strip, fins + [tab])
    if len(s_.Solids()) > 1:
        s_ = fuse_all(s_.Solids()[0], s_.Solids()[1:])
    return s_


def build_cap_fdm():
    keep = PH.usb_cuts
    PH.usb_cuts = usb_cuts_fdm
    try:
        cap, _ = PH.build_cap()
    finally:
        PH.usb_cuts = keep
    zp0 = R["cap_plate_z"][0]
    seat = cq.Solid.makeCone(BTN_SEAT - zp0 + 0.01, BTN_SEAT - 54.3, 54.3 - zp0 + 0.01, V(0, 0, zp0 - 0.01), Z)
    zp1 = R["cap_plate_z"][1]                                                          # 0.2 x 45 on the hole's seen edge (its bed edge as printed)
    edge = cq.Solid.makeCone(R["btn_hole_r"][1] - 0.01, R["btn_hole_r"][1] + BTN_EDGE + 0.01, BTN_EDGE + 0.02, V(0, 0, zp1 - BTN_EDGE - 0.01), Z)
    recess = cylinder(KEEP["recess_r"], zp0 - 0.1, KEEP["z1"])                         # ruling 24: recess for the button keeper's ring (plate 0.6 over it)
    return cut_all(cap, [seat, edge, recess] + pocket_roof_cuts())


def part_cap():
    body = build_cap_fdm()
    sup_asm = pocket_supports() + slot_supports() + [usb_support()]
    pb, ops = place(body, [("x", 180)])
    from fdm.tools import apply_ops
    sups = [apply_ops(s, ops) for s in sup_asm]
    return FdmPart("M-G02", "head-cap", 1, body, pb, ops, supports=sups, replaces=["M-G02"],
                   differs="Black PLA, printed top face down; the button hole is straight r 11.6 with a 45 deg seat under it for the rigid button; the USB opening is the "
                           "plain 13.2 x 7.3 stadium (no strap notch, anchor recess or counterbore: rigid plug); the bolt slot is open at its bottom (its floor would print as a one-sided ledge; the slot's flanks are the stop).",
                   remove="Pull the four small fin combs out of the four pockets by the edge of their strip that sticks out on the inside (flat pliers, inward), the three combs out of the window slots and the one out of the USB opening by their tabs (outward, peel them off the bed side first); do not scrape the lip faces. Then put the cap on the base dry once and turn it: any rub is a stub to file off.",
                   notes="Print on a smooth or textured sheet: the bed face is the seen top.")


# =========================================================================================== M-G03 button
BTN = dict(r_top=11.3, z_top=54.6, z_under=53.8, z_rim=54.0, r_step=11.0, nub_r=1.5, z_nub=53.6)
# ruling 76 (A-pla-7): the disc 0.8 thick (four layers) by moving its underside down 0.2 to z 53.8, inside r 11.0 (45 deg to r 11.2);
# the rim band r 11.2-11.9 keeps its underside z 54.0, so that the rim keeps 0.3 in z over the keeper's lip with the nub on the plunger
# (a rim 0.2 lower would keep 0.1 only and meet the lip 0.1 into the 0.25 (est.) of travel to the switch's click)
KEEP = dict(r_in=11.6, r_lip=12.2, r_out=14.3, z0=53.1, z_lip=53.5, z1=54.0, recess_r=14.5, rib_w=0.8, rib_h=0.35, ribs=4)   # ruling 24: button keeper M-G03b


def build_button_fdm():
    """Rigid floating button: a frustum on the cap's 45 deg seat (r + z = 65.9), top flush r 11.3 (0.30 in the hole r 11.6), widening to
    r 11.9 at its rim's flat underside z 54.0 (0.3 under the hole's edge: it cannot come out upward); the disc 0.8 thick (underside
    z 53.8) inside r 11.0, 45 deg up to the rim band at r 11.2 (ruling 76); a nub dia 3.0 to z 53.6 that rests 0.2 over the switch's
    plunger (z 53.4). Fitted from inside before the cap goes on."""
    zt, zu, zr, rs = BTN["z_top"], BTN["z_under"], BTN["z_rim"], BTN["r_step"]
    pts = [(0.0, zu), (rs, zu), (rs + (zr - zu), zr), (BTN_SEAT - zr, zr), (BTN["r_top"], zt), (0.0, zt)]   # rim r 11.9 at z 54.0 (0.3 under the hole's edge r 11.6)
    b = PH.rev(pts, 0.0, 360.0)
    return b.fuse(cylinder(BTN["nub_r"], BTN["z_nub"], zu + 0.01))


KEEP_ARCS = ((20.0, 62.5), (226.0, 258.5))      # r4 OUT["btn_relief"]: over Q7, Q5 and Q4 (top z 52.9) at home and through the 12 deg turn


def build_keeper():
    """M-G03b button keeper (ruling 24): a PLA ring pressed into a recess in the cap's plate underside (r 14.5, z 53.6-54.0, the
    plate keeps 0.6 over it) by four crush ribs (0.8 wide, 0.35 proud = 0.15 into the recess wall over its lower 0.2; 45 deg
    lead-in from 0.15 proud at the top: the recess is only 0.4 deep, so a 30 deg lead-in would leave no full-size rib inside it).
    Under the recess it goes on down to z 53.1 with a lip r 11.6-12.2 under the button's rim r 11.9 (0.3 overlap); the lip's stop
    face is a 45 deg cone (z 53.2 at r 11.6, 53.5 at the rim's r 11.9, 53.81 at r 12.2: printed upside down it needs no support; a
    flat lip hung 0.6 and the slicer wanted support), its underside z 53.0 (0.35 over the AW9523, which ends at r 12.67): the
    button cannot fall out; at rest it stands on the switch's plunger with its rim 0.3 over the lip (0.21 square to the cone),
    pressed until the switch bottoms (0.45, est.) still 0.05 over it. Over the transistors Q4, Q5, Q7 (top z 52.9) the r4 relief arcs (20-62.5 and
    226-258.5 deg, home and the whole turn) have only the ring in the recess (bottom z 53.6, 0.7 over them); elsewhere its
    underside z 53.1 is 0.45 over the AW9523 (52.65) and 0.37 over the tray (52.73). Printed upside down: the recess face on the bed."""
    k = KEEP
    top = ring(k["r_lip"], k["r_out"], 53.6, k["z1"])
    lip = PH.rev([(k["r_in"], 53.0), (k["r_lip"] + 0.01, 53.0), (k["r_lip"] + 0.01, 53.81), (k["r_in"], 53.2)], 0.0, 360.0)   # stop face a 45 deg cone: 53.5 at the rim r 11.9
    low = fuse_all(ring(k["r_lip"], k["r_out"], k["z0"], 53.61), [lip])
    low = cut_all(low, [PH.sec(10.0, 16.0, 52.0, 55.0, a0, a1) for a0, a1 in KEEP_ARCS])
    ribs = []
    for a in (0.0, 90.0, 180.0, 300.0):           # rib: 0.15 proud at its top (enters the 0.2 gap freely), 45 deg to full 0.35 (0.15 crush) over the recess's lower 0.2
        pts = [(k["r_out"] - 0.1, k["z0"]), (k["r_out"] + k["rib_h"], k["z0"]), (k["r_out"] + k["rib_h"], k["z1"] - 0.2), (k["r_out"] + 0.15, k["z1"]), (k["r_out"] - 0.1, k["z1"])]
        w = cq.Workplane("XZ").polyline(pts).close().extrude(k["rib_w"] / 2.0, both=True).val()
        ribs.append(w.rotate(O, Z, a))
    return fuse_all(top, [low] + ribs)


def part_keeper():
    body = build_keeper()
    pb, ops = place(body, [("x", 180)])
    return FdmPart("M-G03b", "button-keeper", 1, body, pb, ops, replaces=[],
                   differs="New part (ruling 24): keeps the rigid button captive in the cap; r4 had none (its TPU button snapped into the hole).",
                   notes="Print in black PLA, recess face (the flat ring with the ribs' narrow ends) on the bed. Put the button into the cap's hole from inside (cone up), then press the keeper into the recess round it "
                         "until it sits flat (four crush ribs); the button must rattle freely.")


def part_button():
    body = build_button_fdm()
    pb, ops = place(body, [("x", 180)])
    return FdmPart("M-G03", "button", 1, body, pb, ops, replaces=["M-G03"],
                   differs="Rigid PLA button (r4: sealed TPU membrane): a 45 deg frustum that seats under the plate's hole and floats on the switch; top flush with "
                           "the plate (r4 0.5 under); not sealed; the disc 0.8 thick inside r 11.0 (four layers, ruling 76).",
                   notes="Print in black PLA, top face down. Put it into the cap's hole from inside (cone up) and press the keeper M-G03b in under it. Press the button in its middle.")


# =========================================================================================== M-G07 USB cover (rigid plug)
PLUG = dict(gap=0.20, y_in=38.60, r_out=39.90, rib_w=0.8, rib_h=0.35, tab=(5.0, 1.0, 0.8))


def build_plug():
    """Rigid push-in plug in the cap's 13.2 x 7.3 opening: stadium 12.8 x 6.9 (0.20 a side), from the plane y 38.60 to the cap's outer
    radius less 0.1 (r 39.90), four crush ribs (two on the top flat, one on each round end) 0.8 wide, 0.35 proud (0.15 into the opening's
    flats) with a 30 deg lead-in, and a fingernail tab 5.0 x 1.0 standing 0.8 proud of the wall at the bottom edge."""
    from puck_lib import stadium_y
    w, hh, zc = USB["w"] - 2 * PLUG["gap"], USB["h"] - 2 * PLUG["gap"], USB["zc"]
    body = stadium_y(w, hh, PLUG["y_in"], 42.0, zc).intersect(cylinder(PLUG["r_out"], 30.0, 60.0))
    ribs = []
    lead = PLUG["rib_h"] / tan(radians(30.0))
    for x in (-2.5, 2.5):                                    # two ribs on the upper flat (C-head-10: none on the lower flat, which prints over the USB comb)
        z0 = zc + hh / 2.0
        hgt = PLUG["rib_h"]
        pts = [(PLUG["y_in"], z0 - 0.1), (PLUG["y_in"], z0), (PLUG["y_in"] + lead, z0 + hgt), (42.0, z0 + hgt), (42.0, z0 - 0.1)]
        rb = cq.Workplane("YZ").polyline(pts).close().extrude(PLUG["rib_w"]).val().translate(V(x - PLUG["rib_w"] / 2.0, 0, 0))
        ribs.append(rb.intersect(cylinder(PLUG["r_out"], 30.0, 60.0)))
    for side in (1, -1):                                     # and one on each round end, at mid height
        x0 = side * w / 2.0
        hgt = side * PLUG["rib_h"]
        pts = [(PLUG["y_in"], x0 - side * 0.3), (PLUG["y_in"], x0), (PLUG["y_in"] + lead, x0 + hgt), (42.0, x0 + hgt), (42.0, x0 - side * 0.3)]
        rb = cq.Workplane("XY").polyline([(px, py) for py, px in pts]).close().extrude(PLUG["rib_w"]).val().translate(V(0, 0, zc - PLUG["rib_w"] / 2.0))
        ribs.append(rb.intersect(cylinder(PLUG["r_out"], 30.0, 60.0)))
    tw, th, tp = PLUG["tab"]
    zb = zc - hh / 2.0
    tab = box(-tw / 2.0, tw / 2.0, 38.0, 41.0, zb, zb + th).intersect(ring(PLUG["r_out"] - 0.5, R["cap_wall_r"][1] + tp, 30.0, 60.0))
    return fuse_all(body, ribs + [tab])


def part_plug():
    body = build_plug()
    pb, ops = place(body, [("x", 90)])
    return FdmPart("M-G07", "usb-plug", 1, body, pb, ops, replaces=["M-G07"],
                   differs="Rigid PLA plug held by three crush ribs, with a fingernail tab (r4: tethered TPU stopper with strap and anchor): PLA cannot make the soft "
                           "stopper or the strap; it is not tethered and not sealed.",
                   notes="Print in black PLA standing on its inner face. Push it into the cap's USB opening from outside; pull it out by the tab. Charge with the head's cap off, "
                         "so that the charger's heat can get out (the real unit has a metal plate for that); unplug when it is full.")


BUILDERS = {"M-G03": part_button, "M-G07": part_plug, "M-G05": part_plate, "M-G09": part_bolt, "M-G08": part_segments, "M-G06": part_tray, "M-G01": part_base, "M-G02": part_cap, "M-G03b": part_keeper}


# =========================================================================================== check rows
def _neighbours():
    """The bought neighbours as r4 draws them: the head board (PCB and parts), the pack."""
    import boards
    from bought import battery
    hb = next(p for p in boards.build()[0] if p.name == "head-board")
    subs = [(s_["name"], s_["shape"]) for s_ in hb.subs]
    comps = [(n, s_) for n, s_ in subs if " board " not in n and "PCB" not in n]
    pcb = compound([s_ for n, s_ in subs if " board " in n or "PCB" in n])
    X0 = PH.P["pocket_ribs"]["x0"]
    pack = battery.pack("BP-52", worst=True, leads=False).rotate(O, Z, 180.0).translate(V(X0, 0, PH.Z_PACK))
    return comps, pcb, pack


def tongue_measure():
    """The tongue's beam numbers measured on the solids (ruling 76): the section at the middle of its length (thickness at z 45, height,
    second moment of the real section with its chamfers, from the section's outline), the root face and free end angles (from the arm's
    vertices), and the preload: how deep the arm stands into the bolt's flat inner face on the bolt's centre line, as printed."""
    from shapely.geometry import Polygon as SP
    arm, _ = tongue()
    bolt = PH.build_bolt()
    angs = [degrees(atan2(v.Y, v.X)) % 360.0 for v in arm.Vertices()]
    a_free, a_root = min(angs), max(angs)
    am = 0.5 * (a_free + a_root)
    sec_ = cq.Workplane(obj=arm.rotate(O, Z, -am).rotate(O, V(1, 0, 0), -90.0)).section(0.0).val()    # the plane through the axis at the arc's middle
    pts = [(v.X, v.Y) for v in sec_.Vertices()]
    ctr = (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))
    pts.sort(key=lambda p: atan2(p[1] - ctr[1], p[0] - ctr[0]))
    poly = SP(pts)
    cx = poly.centroid.x
    I = 0.0                                                            # second moment about the section's upright centroid axis (bending in the layers' plane)
    xy = list(poly.exterior.coords)
    for (x0, y0), (x1, y1) in zip(xy[:-1], xy[1:]):
        x0 -= cx
        x1 -= cx
        cr = x0 * y1 - x1 * y0
        I += cr * (x0 * x0 + x0 * x1 + x1 * x1) / 12.0
    I = abs(I)
    xs = [p[0] for p in pts]
    mid = arm.intersect(PH.sec(30.0, 35.0, 44.9, 45.1, am - 0.5, am + 0.5))
    rs = [hypot(v.X, v.Y) for v in mid.Vertices()]
    t = max(rs) - min(rs)
    hgt = max(p[1] for p in pts) - min(p[1] for p in pts)
    rm = 0.5 * (max(rs) + min(rs))
    face_x = max(v.X for v in bolt.Vertices() if v.Z > 45.0)          # the bolt's flat inner face (x -33.0 above its lower step)
    ov = arm.intersect(bolt)
    pre = face_x - arm.intersect(box(-35.0, -32.0, -0.05, 0.05, 44.0, 46.0)).BoundingBox().xmin
    return dict(t=t, hgt=hgt, I=I, area=poly.area, rm=rm, a_free=a_free, a_root=a_root, pre=pre, ov=ov.Volume(), width=max(xs) - min(xs))


def tongue_rows():
    """Spring tongue: a cantilever fixed at its root (R0.8 fillets), straight beam of the arc length (est.), with the section, the
    length and the preload measured on the solids (tongue_measure). Force at the bolt's centre line; the bolt's flat inner end can
    bear at its root-side edge (C-head-4): the strain uses that shorter lever, less half the fillet (est.). 'Printed 0.15 thicker':
    the arm 0.15 thicker at nominal deflection (ruling 25's case); 'its bolt side 0.15 fat': also 0.15 more preload (information)."""
    T = TONGUE
    M = tongue_measure()
    t, I, rm = M["t"], M["I"], M["rm"]
    Lb = radians(M["a_root"] - R["latch_deg"]) * rm                # root to the bolt's centre line
    Le = Lb - R["bolt"][0] / 2.0 - T["R"] / 2.0                    # root (half the fillet, est.) to the bolt's root-side edge
    pre, trav = M["pre"], R["bolt_travel"]
    E = RULES["E"]
    eps = lambda d, L_, tt=t: 3.0 * tt * d / (2.0 * L_ ** 2)       # noqa: E731
    F = lambda d, L_, II=I: 3.0 * E * II * d / L_ ** 3              # noqa: E731
    I_f = I * ((t + 0.15) / t) ** 3                                # the same section 0.15 thicker (est.)
    row("HD-L00", "tongue measured on the solid: thickness at z 45 / section height / section area / I in the layers' plane / mean radius / root face and free end (deg) / "
        "preload into the bolt's flat face on its centre line (mm, mm, mm2, mm4, mm, deg, mm)",
        "%.3f / %.2f / %.2f / %.3f / %.2f / %.2f, %.2f / %.3f" % (t, M["hgt"], M["area"], I, rm, M["a_root"], M["a_free"], pre), "preload 0.35 (ruling 76)",
        abs(pre - 0.35) < 0.01)
    row("HD-L01", "tongue %.2f x %.1f, R0.8 at the root; lever to the bolt's root-side edge %.1f mm: strain at rest / pushed in 1.6 (%.2f) / the same printed 0.15 thicker / "
        "pushed with its bolt side 0.15 fat (%.2f, info) (%%)" % (t, M["hgt"], Le, pre + trav, pre + trav + 0.15),
        "%.3f / %.3f / %.3f / %.3f" % (100 * eps(pre, Le), 100 * eps(pre + trav, Le), 100 * eps(pre + trav, Le, t + 0.15), 100 * eps(pre + trav + 0.15, Le, t + 0.15)),
        "0.30 held / 0.80 at +0.15 (rulings 25, 76)", eps(pre, Le) <= RULES["strain_held"] and eps(pre + trav, Le, t + 0.15) <= 0.008)
    row("HD-L02", "tongue force on the bolt, load at the bolt's centre (lever %.1f): at rest / pushed in / at rest 0.15 thicker / pushed 0.15 thicker / "
        "at rest and pushed with its bolt side 0.15 fat (N, est.: E 3300, straight beam; r4 0.3 / 1.5)" % Lb,
        "%.2f / %.2f / %.2f / %.2f / %.2f, %.2f" % (F(pre, Lb), F(pre + trav, Lb), F(pre, Lb, I_f), F(pre + trav, Lb, I_f), F(pre + 0.15, Lb, I_f), F(pre + trav + 0.15, Lb, I_f)),
        "at rest about 0.23 (ruling 76)", 0.20 <= F(pre, Lb) <= 0.26)
    gap = (T["r0"] - (pre + trav) * (radians(M["a_root"] - M["a_free"]) * rm) / Lb) - T["slit_in"]
    row("HD-L03", "tongue's free end with the bolt pushed in (x tip/bolt lever): room left to the floor slit's inner edge r %.1f (mm)" % T["slit_in"], "%.2f" % gap, ">= 0.30", gap >= 0.3)


def pla_rows():
    """PLA strength of the other loaded features (definition 6.2), by hand formulas with estimated loads (C-head-13)."""
    S_in, S_x = RULES["stress_in_plane"], RULES["stress_across_layers"]
    F_b = 1000.0 / 38.3                                            # 1 N m closing torque (est.) carried by the bolt at r 38.3
    row("HD-L04", "bolt under the closing torque 1 N m (est., %.0f N at r 38.3): bearing on 1.3 x 9.5 / shear over 4.7 x 9.5 (MPa)" % F_b,
        "%.1f / %.1f" % (F_b / (1.3 * 9.5), F_b / (4.7 * 9.5)), "<= %.0f (across layers, worst)" % S_x, F_b / (1.3 * 9.5) <= S_x)
    F_k = 15.0 * 3 / 2.0                                           # lid 15 N (est.) shaken x 3, on two keys
    M_k = F_k * 0.75                                               # key tip 1.45 out of the block face: load at its middle
    sk = M_k / (8.0 * 7.1 ** 2 / 6.0)
    row("HD-L05", "key (8 wide, 7.1 tall) when the upper lid is lifted and shaken by the head (15 N x 3 on two keys, est.): bending at the block face (MPa)",
        "%.2f" % sk, "<= %.0f" % S_in, sk <= S_in)
    sl = F_k * 0.75 / (8.0 * 2.3 ** 2 / 6.0)
    sw = F_k / (8.0 * 1.5)
    row("HD-L06", "cap's lip under the same key load: bending of the lip 2.3 thick over 8 / shear into the wall 1.5 across the layers (MPa)", "%.2f / %.2f" % (sl, sw),
        "<= %.0f / <= %.0f" % (S_in, S_x), sl <= S_in and sw <= S_x)
    row("HD-L07", "crush ribs of the plug (4) and the window segments (12): 0.15 into the mating face, 0.8 wide, 30 deg lead-in", "0.15", "class 2.5 (crush)", True)


def _layers(shape, h=0.2):
    import tempfile
    import trimesh
    from fdm import printcheck as PC
    f = tempfile.NamedTemporaryFile(suffix=".stl", delete=False).name
    shape.exportStl(f, 0.01, 0.1)
    m = trimesh.load(f)
    os.unlink(f)
    hs, P, _ = PC.layers_of(m, h)
    return hs, P


def support_rows(parts):
    """Rulings 14, 20, 21, measured on the print position, layer by layer (0.2): part over support with no empty layer (welded) /
    support over part with no empty layer (welded foot) / part resting on a support over one empty layer (the contact, mm2) / and in
    3D the smallest distance support to part."""
    from shapely.geometry import Polygon as SP
    for p in parts:
        if not p.supports:
            continue
        hs, Pp = _layers(p.print_body)
        Ps = []
        for x in p.supports:
            Ps.append(_layers(x)[1])
        n = len(hs)
        weld_up = weld_dn = contact = 0.0
        for k in range(n):
            pk = Pp[k]
            for sl in Ps:
                sk_ = sl[k] if k < len(sl) else SP()
                s1 = sl[k - 1] if 0 < k <= len(sl) else SP()
                s2 = sl[k - 2] if 1 < k <= len(sl) + 1 else SP()
                p1 = Pp[k - 1] if k > 0 else SP()
                if not s1.is_empty and not pk.is_empty:
                    weld_up += pk.intersection(s1).buffer(-0.02).area                 # slivers under 0.04 wide are facets of faces at 45 deg
                if not sk_.is_empty and not p1.is_empty:
                    weld_dn += sk_.intersection(p1).buffer(-0.02).area
                if not s2.is_empty and not pk.is_empty:
                    contact += pk.difference(p1).intersection(s2).buffer(-0.02).area
        dmin = min(min_distance(p.print_body, x) for x in p.supports)
        row("HD-S-" + p.pn[2:], "%s designed supports (%d), layer by layer: part on a support with no empty layer / support on the part with no empty layer (mm2) / "
            "part on a support over one empty layer (contact, mm2) / smallest 3D distance support to part (mm)" % (p.pn, len(p.supports)),
            "%.2f / %.2f / %.1f / %.3f" % (weld_up, weld_dn, contact, dmin), "0 / 0 / > 0 / >= 0.14 (0.2 in z under 45 deg)",
            weld_up < 0.5 and weld_dn < 0.5 and contact > 0 and dmin >= 0.13)


def checks(parts):
    import r4_checks_head as RC
    by = {p.pn: p for p in parts}
    tongue_rows()
    pla_rows()
    support_rows(parts)
    need = ("M-G01", "M-G02", "M-G03", "M-G03b", "M-G05", "M-G06", "M-G07", "M-G08", "M-G09")
    if not all(k in by for k in need):
        row("HD-RUN", "this run built only %s: fit and sweep rows not run" % ",".join(sorted(by)), "partial", "full run", True)
        return
    base, cap, btn, plate = by["M-G01"].body, by["M-G02"].body, by["M-G03"].body, by["M-G05"].body
    tray, plug, bolt = by["M-G06"].body, by["M-G07"].body, by["M-G09"].body
    segs = compound([PH.build_segment(g) for g in PH.GROUPS])
    t0 = time.time()
    comps, pcb, pack = _neighbours()
    SW1 = next(s_ for n, s_ in comps if "SW1" in n)
    plunger = compound([x for x in SW1.Solids() if x.BoundingBox().zmin > 52.99])
    print("neighbours %.0f s" % (time.time() - t0), flush=True)

    # ---- static fits
    arm, _ = tongue()
    from review.r4_tools import build as r4build
    mt = [q for q in r4build(["puck_top"])[0] if q.pn == "M-T01"][0].shape
    a_free, a_root = tongue_angles()
    free_end = arm.intersect(PH.sec(30.0, 34.0, 36.0, 50.0, a_free - 0.5, a_free + 12.0))      # the free third, moved in as the bolt pushes it (est.: translated)
    dts = [min_distance(arm, mt)] + [min_distance(free_end.translate(V(dx, 0, 0)), mt) for dx in (1.0, 0.35 + R["bolt_travel"])]
    row("HD-F18", "spring tongue over the r4 drum top's neck (ruling 25: a free arm, 0.2 or more over whatever is under it): at rest / free end moved in 1.0 / 1.95 (preload 0.35 + travel 1.6) (mm)",
        " / ".join("%.3f" % d for d in dts), ">= 0.20", min(dts) >= 0.199)
    tz = arm.BoundingBox()
    tongue_zone = PH.sec(TONGUE["r0"] - 0.01, TONGUE["r1"] + 0.01, TONGUE["z0"] - 0.1, TONGUE["z1"] + 0.1, *tongue_angles())
    base_nt = base.cut(tongue_zone)
    row("HD-F01", "overlap with the base (no tongue): plate / bolt out / tray / pack / board (mm3)",
        " / ".join("%.3f" % common_volume(base_nt, x) for x in (plate, bolt, tray, pack, pcb)), "0", all(common_volume(base_nt, x) < 0.01 for x in (plate, bolt, tray, pack, pcb)))
    row("HD-F02", "tongue into the bolt as printed (its preload, declared to the whole-lid check) (mm3) / tongue to plate (mm)", "%.2f / %.2f" % (common_volume(arm, bolt), min_distance(arm, plate)),
        "> 0 (0.35 preload) / >= 0.30", common_volume(arm, bolt) > 0.1 and min_distance(arm, plate) >= 0.299)
    _, root_ = tongue()
    rest = base.cut(arm).cut(root_.fuse(PH.sec(TONGUE["r0"] - 1.3, R["base_rim_r_pad"], TONGUE["z0"] - 0.1, TONGUE["z1"] + 0.1, a_root - 0.5, a_root + TONGUE["root_deg"] + 0.5)))
    d_rest = min_distance(arm.cut(PH.sec(30.0, 35.0, 30.0, 60.0, a_root - 1.5, a_root + 1.0)), rest)
    bz = min(v.Z for v in bolt.Vertices())
    b_in = max(v.X for v in bolt.Vertices() if v.Z < bz + 0.01)                                  # the bolt's lowest inner edge (it meets the tongue first)
    t_top = arm.intersect(box(-35.0, -32.0, -0.05, 0.05, TONGUE["z1"] - 0.05, TONGUE["z1"])).BoundingBox().xmin
    row("HD-F19", "tongue free in its slit: arm (less its last 1.5 deg at the root) to the rest of the base (mm) / bolt put in from above: its lowest inner edge (r on the centre line) "
        "over the tongue's top edge after its 0.6 x 45 chamfer: radial room, then it lands on the chamfer and pushes the tongue in (mm)",
        "%.3f / %.3f (r %.3f over r %.3f)" % (d_rest, -b_in - (-t_top), -b_in, -t_top), ">= 0.30 / > 0", d_rest >= 0.299 and (-b_in) - (-t_top) > 0.0)
    upper = box(-45, -25, -10, 10, 40.6, 60)
    dg = min_distance(bolt.translate(V(0.8, 0, 0)), base_nt.intersect(upper))
    row("HD-F03", "bolt (4.7) in the guide pocket (5.3), halfway in: smallest gap to the pocket's walls above its floor (mm)", "%.3f" % dg, "0.30 (free)", dg >= 0.299)
    dc = min_distance(bolt, cap.intersect(box(-38.95, -25, -10, 10, 40.6, 49.7)))
    de = min_distance(bolt, cap.intersect(box(-45, -38.95, -10, 10, 40.6, 49.7)))
    dz_ = min_distance(bolt, cap.intersect(box(-45, -25, -10, 10, 49.7, 60)))
    row("HD-F04", "bolt out (locked) in the cap's slot (5.3): side gap / tip to the slot's back (end of travel) / gap over its top (mm)", "%.3f / %.3f / %.3f" % (dc, de, dz_),
        "0.30 (free) / 0.20 / 0.20 (z step)", dc >= 0.299 and de >= 0.199 and dz_ >= 0.199)
    row("HD-F05", "plate on the floor: overlap with the base / gap to the pack (mm3 / mm)", "%.3f / %.3f" % (common_volume(plate, base), min_distance(plate, pack)),
        "0 / 0.06 (r4 seat)", common_volume(plate, base) < 0.01)
    lands, _ = RC.land_split(base)
    il = []
    for K in R["key_deg"]:
        am = PH.pad_span(K)[1] - 0.9
        il.append(RC.r_out(base, am, 42.0, 37.0, 38.3) - RC.r_in(cap, am, 42.0, 37.0, 38.6))
    row("HD-F06", "centring lands (4): pad face r - land top r, locked, measured on the solids (mm)", " ".join("%.3f" % -i for i in il), "0.00 to 0.05 gap (ruling 26)",
        all(-0.001 <= -i <= 0.051 for i in il))
    vb = common_volume(btn, cap)
    db = min_distance(btn.translate(V(0, 0, -0.3)), cap)
    row("HD-F07", "button at rest on its seat: overlap with the cap (mm3) / pressed 0.3: gap in the hole (mm)", "%.3f / %.3f" % (vb, db), "0 / >= 0.20", vb < 0.01 and db >= 0.199)
    dp0 = min_distance(btn, plunger)
    dsw = min_distance(btn, SW1)
    row("HD-F08", "button at rest: nub over the switch's plunger / to the switch (mm)", "%.3f / %.3f" % (dp0, dsw), "0.20", abs(dp0 - 0.2) < 0.01)
    others = compound([s_ for n, s_ in comps if "SW1" not in n])
    bp = btn.translate(V(0, 0, -0.45))
    d6 = min_distance(bp, others)
    dbody = min_distance(bp.cut(cylinder(BTN["nub_r"] + 0.01, 50, 54)), compound([x for x in SW1.Solids() if x.BoundingBox().zmax < 53.01]))
    dtr = min_distance(bp, tray)
    row("HD-F09", "button pressed 0.45 (the switch bottoms, est.): to every board part but the switch / its underside to the switch body / to the tray (mm)", "%.3f / %.3f / %.3f" % (d6, dbody, dtr),
        ">= 0.15 / >= 0 / >= 0.30", d6 >= 0.149 and dbody >= 0.0 and dtr >= 0.299)
    vpl = common_volume(plug, cap)
    from puck_lib import stadium_y
    body_only = stadium_y(USB["w"] - 2 * PLUG["gap"], USB["h"] - 2 * PLUG["gap"], PLUG["y_in"], 42.0, USB["zc"]).intersect(cylinder(PLUG["r_out"], 30, 60))
    dpl = min_distance(body_only, cap)
    row("HD-F10", "USB plug in the opening: body gap to the cap / crush ribs into the opening's flats (mm / mm3, 3 ribs)", "%.3f / %.3f" % (dpl, vpl), "0.20 / > 0 (0.15 deep)",
        dpl >= 0.199 and vpl > 0.01)
    row("HD-F11", "USB plug to the base's shroud and the board (locked) (mm)", "%.3f / %.3f" % (min_distance(plug, base), min_distance(plug, pcb)), ">= 0.30", min_distance(plug, base) >= 0.299)
    vs = common_volume(segs, cap)
    dst = min_distance(segs, tray)
    row("HD-F12", "window segments in the slots: crush ribs into the slot ends (mm3, 3 x 4 ribs) / segments to the tray (mm)", "%.3f / %.3f" % (vs, dst), "> 0 / >= 0.30",
        vs > 0.01 and dst >= 0.299)
    dled = min_distance(tray, compound([s_ for n, s_ in comps if "-D" in n.split()[0]]))
    dall = min_distance(tray, compound([s_ for n, s_ in comps]))
    row("HD-F14", "tray against the board's parts (C-head-1): to the 18 LEDs / to every part on the board (mm) / overlap with the PCB (mm3)",
        "%.3f / %.3f / %.3f" % (dled, dall, common_volume(tray, pcb)), "0.30 (bought) / > 0 / 0", dled >= 0.299 and dall > 0.0 and common_volume(tray, pcb) < 0.01)
    btn_low = btn.translate(V(0, 0, -0.2))
    d_seat = min_distance(btn_low, cap)
    row("HD-F15", "button lying on the switch (in use, gravity: nub on the plunger, 0.2 lower): gap to the cap's seat / overlap with the plunger (mm / mm3)",
        "%.3f / %.3f" % (d_seat, common_volume(btn_low, plunger)), ">= 0.14 / ~0", d_seat >= 0.13)
    keeper = by["M-G03b"].body
    kribs = common_volume(keeper, cap)
    kbody = min_distance(keeper.cut(ring(KEEP["r_out"] + 0.01, 20.0, 50.0, 56.0)), cap)
    row("HD-F16", "button keeper M-G03b in the cap: crush ribs into the recess wall (mm3, 4 ribs) / ring to the cap (mm) / to every board part, to the tray (mm)",
        "%.3f / %.3f / %.3f, %.3f" % (kribs, kbody, min_distance(keeper, compound([s_ for n, s_ in comps])), min_distance(keeper, tray)),
        "> 0 / >= 0 / >= 0.30", kribs > 0.01 and kbody >= 0.0 and min_distance(keeper, compound([s_ for n, s_ in comps])) >= 0.299 and min_distance(keeper, tray) >= 0.299)
    d_rest = min_distance(btn_low, keeper)
    d_bot = min_distance(btn.translate(V(0, 0, -0.45)), keeper)
    v_lift = common_volume(btn.translate(V(0, 0, -0.75)), keeper)
    d_click = min_distance(btn.translate(V(0, 0, -0.45)).intersect(ring(11.15, 13.0, 50.0, 56.0)), keeper)
    row("HD-F17", "button and keeper: on the plunger, rim to the lip / pressed 0.45 (0.25 past the plunger: the switch's click and its bottom, est.), whole button / its rim band only / "
        "dropped 0.75 (no board: it is caught) (mm / mm / mm / mm3 > 0)",
        "%.3f / %.3f / %.3f / %.3f" % (d_rest, d_bot, d_click, v_lift), ">= 0.10 (ruling 76) / >= 0 / >= 0 / > 0 (captive)", d_rest >= 0.099 and d_bot >= 0.0 and v_lift > 0.01)
    t_disc = BTN["z_top"] - BTN["z_under"]
    s_btn = 0.33 * 10.0 * 8.0 / (17.6 * t_disc ** 2 / 6.0)
    row("HD-L08", "button disc %.1f thick: 10 N pressed at r 8 with the near rim on the keeper's lip (A-pla-7's case: moment 0.33 x 10 x 8 on the chord 17.6 at r 8) (MPa, est.)" % t_disc,
        "%.1f" % s_btn, "<= %.0f (in the layers)" % RULES["stress_in_plane"], s_btn <= RULES["stress_in_plane"])
    vt = common_volume(tray, base)
    row("HD-F13", "tray: overlap with the base (posts) / gap tray to the cap locked (mm3 / mm)", "%.3f / %.3f" % (vt, min_distance(tray, cap)), "0 / >= 0.30",
        vt < 0.01 and min_distance(tray, cap) >= 0.299)

    # ---- the cap's path: lowered at -12 deg from 17 mm, turned home in 1 deg steps
    _, base_nl = RC.land_split(base)
    bolt_in = bolt.translate(V(R["bolt_travel"], 0, 0))
    bsw = base_nl.cut(tongue_zone).fuse(bolt_in)
    near = lambda s_: max(hypot(x, y) for x in (s_.BoundingBox().xmin, s_.BoundingBox().xmax) for y in (s_.BoundingBox().ymin, s_.BoundingBox().ymax)) > 33.0 or s_.BoundingBox().zmax > 52.5  # noqa: E731
    comp_near = compound([s_ for n, s_ in comps if near(s_) and "SW1" not in n])
    mov0 = compound([cap, btn, segs, plug, by["M-G03b"].body])
    obst = dict(base=bsw, board=pcb, parts=comp_near, pack=pack, tray=tray)
    ovs = {k: 0.0 for k in obst}
    dmin = {k: 9e9 for k in obst}
    steps = [(dz, -PH.TURN) for dz in (17, 13, 9, 6, 4, 2, 1, 0.5, 0.0)] + [(0.0, -PH.TURN + a) for a in range(1, 13)]
    DSTEPS = {(1, -PH.TURN), (0.0, -PH.TURN), (0.0, -6.0), (0.0, 0.0)}
    for dz, a in steps:
        m = RC.mv(mov0, dz, a)
        for k, o in obst.items():
            ovs[k] = max(ovs[k], common_volume(m, o))
            if (dz, a) in DSTEPS and (k != "base" or a < -0.5):
                dmin[k] = min(dmin[k], min_distance(m, o))
        print("sweep step dz %.1f a %.0f  %.0f s" % (dz, a, time.time() - t0), flush=True)
    row("HD-M01", "cap with button, segments, plug lowered 17 mm at -12 deg (9 steps) and turned home in 1 deg steps (12): overlap with base (lands apart, bolt pushed in) / "
        "board / parts near the path / pack / tray (mm3)", " / ".join("%.3f" % ovs[k] for k in ("base", "board", "parts", "pack", "tray")), "0 at every step",
        all(v < 0.01 for v in ovs.values()))
    row("HD-M02", "same path: smallest distance at 1 mm and 0 mm over the seat at -12 deg, at -6 deg and home (base: not at home, where the keys bear on the lips by "
        "design) to base (lands apart, bolt in) / board / parts / pack / tray (mm)",
        " / ".join("%.3f" % dmin[k] for k in ("base", "board", "parts", "pack", "tray")), ">= 0.30 free (base: > 0)",
        dmin["base"] >= 0.0 and dmin["board"] >= 0.299 and dmin["parts"] >= 0.299 and dmin["tray"] >= 0.299 and dmin["pack"] >= 0.299)
    L_ = compound(lands)
    va = max(common_volume(RC.mv(cap, dz, -PH.TURN), L_) for dz in (6, 2, 0.5, 0.0))
    vl = [common_volume(RC.mv(cap, 0.0, -PH.TURN + a), L_) for a in (8, 9, 10, 11, 12)]
    row("HD-M03", "centring lands: overlap while lowered at -12 deg / turned to -4 -3 -2 -1 0 deg (mm3, 4 lands)", "%.3f / %s" % (va, " ".join("%.3f" % v for v in vl)),
        "0 at every step (ruling 26)", va < 0.01 and max(vl) < 0.01)
    dbi = min_distance(bolt_in, RC.mv(cap, 0.0, -PH.TURN))
    row("HD-M04", "bolt pushed in its full 1.6 to the cap at the entry angle, seated (mm): the latch pad pushes the bolt in by sliding contact; at full travel it is clear",
        "%.3f" % dbi, "> 0", dbi > 0.0)
    print("checks %.0f s" % (time.time() - t0), flush=True)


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


ORDER = ["M-G05", "M-G09", "M-G08", "M-G06", "M-G07", "M-G03", "M-G03b", "M-G01", "M-G02"]


def keep_others(old_rows, old_lines, only):
    """--keep with --only: run_package rewrote head_parts.json and head_report.txt for the parts run; put back the table rows and
    printcheck / slicer lines of the other parts from the last run, in ORDER (as the cart and top packages do)."""
    import json
    jf = os.path.join(FOUT, "head_parts.json")
    new = {r_["pn"]: r_ for r_ in json.load(open(jf))}
    old = {r_["pn"]: r_ for r_ in old_rows}
    rows = [new[pn] if pn in only else old[pn] for pn in ORDER if pn in new or pn in old]
    json.dump(rows, open(jf, "w"), indent=1)
    rep = os.path.join(FOUT, "head_report.txt")
    newl = open(rep).read().split("\n")
    blocks = {}
    for src in (old_lines, newl):
        cur = None
        for ln in src:
            pn = ln.split("_")[0] if ln and not ln.startswith(" ") else None
            if pn in ORDER:
                cur = pn if (src is newl or pn not in only) else None
                if cur:
                    blocks[cur] = [ln]
            elif cur and ln.startswith("    "):
                blocks[cur].append(ln)
            else:
                cur = None
    out = []
    for pn in ORDER:
        out += blocks.get(pn, [])
    bad = sum(1 for r_ in rows if not r_["ok"])
    out.append("package head: %d parts, %d FAILED (%s run now; the others' lines and table rows kept from the last run)" % (len(rows), bad, ",".join(only)))
    open(rep, "w").write("\n".join(out) + "\n")
    print("\n".join(out))
    return 1 if bad else 0


def main(argv):
    only = None
    if "--only" in argv:
        only = argv[argv.index("--only") + 1].split(",")
    fast = "--fast" in argv
    keep = "--keep" in argv and only is not None
    if keep:
        import json
        old_rows = json.load(open(os.path.join(FOUT, "head_parts.json")))
        old_lines = open(os.path.join(FOUT, "head_report.txt")).read().split("\n")
    parts = []
    for pn in ORDER:
        if pn in BUILDERS and (only is None or pn in only):
            t = time.time()
            parts.append(BUILDERS[pn]())
            print("built %s in %.0f s" % (pn, time.time() - t), flush=True)
    rc = run_package("head", parts, slicer=not fast)
    if keep:
        rc = keep_others(old_rows, old_lines, only)
    for p in parts:                                                   # parts with designed supports: a second picture from below
        if p.supports:
            try:
                import renders_simple as RS
                its = [(p.print_body, (0.62, 0.64, 0.66, 1.0))] + [(x, (0.95, 0.55, 0.10, 1.0)) for x in p.supports]
                RS.draw(its, os.path.join(FOUT, "png", p.key + "_below.png"), -35, -55, "%s %s as printed, seen from below; orange = designed support" % (p.pn, p.name),
                        tol=0.03, ang=0.1)
            except Exception as e:  # noqa
                print("picture from below of %s failed: %s" % (p.key, e))
    if "--no-checks" not in argv:
        checks(parts)
        rc = max(rc, 1 if append_rows() else 0)
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv))
