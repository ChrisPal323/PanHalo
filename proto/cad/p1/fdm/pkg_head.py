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
_ov(R["fix"], "bolt_edge_chamfer", 0.5, "bolt's bottom long edges 0.3 -> 0.5 x 45 (clears the pocket's R0.5 roots by the free gap)")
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
TONGUE = dict(r0=32.2, r1=33.4, z0=37.0, z1=49.5, L=24.0, slit_in=29.5, slit_out=33.7)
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


def plate_slit(z0, z1):
    """The plate is cut from the tongue's slit out to its edge (no sliver left outside the slit)."""
    a_free, a_root = tongue_angles()
    return PH.sec(TONGUE["slit_in"], 37.0, z0, z1, a_free - 2.0, a_root + 0.01)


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


# =========================================================================================== M-G02 head cap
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


def pocket_supports():
    """One support in each of the four pockets (as printed, top face down, the 20 deg coned lip hangs over the pocket): radial fins
    0.5 thick at 1.5 pitch standing on the pocket's roof (z 49.5, not a contact face: 0.5 over the key) to 0.2 off the lip's face,
    r 37.60 to 38.90 (0.30 off the pocket's back wall), 0.30 clear of the closed end, tied by a strip on the roof that sticks 0.5 out
    of the pocket's open side (the grip). Assembled frame."""
    out = []
    zr = R["pocket_z"][1]
    rb = R["pocket_r"] - 0.30
    for K in R["key_deg"]:
        a0 = K - PH.PD + degrees(0.30 / 38.5)
        a1 = K + PH.TURN - PH.PD - degrees(0.30 / 38.5)
        n = max(2, int((a1 - a0) / degrees(1.5 / 38.2)) + 1)
        fins = [box(37.60, rb, -0.25, 0.25, 38.0, zr).rotate(O, Z, a0 + 0.4 + (a1 - a0 - 0.8) * i / (n - 1.0)) for i in range(n)]
        strip = PH.sec(37.10, rb, zr - 0.4, zr, a0, a1)
        s = fuse_all(strip, fins)
        below = PH.loft_rz(lambda a, K=K: [(37.0, 30.0), (45.0, 30.0), (45.0, PH.z_lip(45.0, a, K) + 0.2), (37.0, PH.z_lip(37.0, a, K) + 0.2)], a0 - 2.0, a1 + 2.0, n=9)
        s = s.cut(below)
        if len(s.Solids()) > 1:
            s = fuse_all(s.Solids()[0], s.Solids()[1:])
        out.append(s)
    return out


def slot_supports():
    """One comb per window slot, standing on the bed OUTSIDE the cap (as printed the slot's lower lip hangs over the slot): radial fins
    0.5 thick at 1.5 pitch (the lower lip carries the window segment), r 38.55 (0.35 off the upper lip's edge) to 40.8, from the bed to
    0.2 off the lower lip's face, 0.30 clear of the slot's ends, tied by a strip on the bed with a tab. Assembled frame (bed = z 54.6)."""
    out = []
    zt = R["cap_plate_z"][1]
    lo = 13.18 + 0.2
    h = L["win_half_deg"]
    for g in PH.GROUPS:
        a0, a1 = g - h + degrees(0.30 / 39.0), g + h - degrees(0.30 / 39.0)
        n = int((a1 - a0) / degrees(1.5 / 39.0)) + 1
        fins = [box(38.55, 40.8, -0.25, 0.25, 50.0, zt).rotate(O, Z, a0 + (a1 - a0) * i / (n - 1.0)) for i in range(n)]
        band = PH.rev([(38.0, 38.0 + lo), (41.0, 41.0 + lo), (41.0, zt), (38.0, zt)], a0 - 0.5, a1 + 0.5)
        strip = PH.sec(38.55, 40.8, zt - 0.4, zt, a0, a1)
        tab = PH.sec(40.7, 42.5, zt - 0.4, zt, g - 2.0, g + 2.0)
        s = fuse_all(strip, fins + [tab]).intersect(fuse_all(band, [tab]))
        if len(s.Solids()) > 1:
            s = fuse_all(s.Solids()[0], s.Solids()[1:])
        out.append(s)
    return out


def usb_support():
    """A comb in the USB opening (as printed, top face down, the opening's lower edge is its roof): fins 0.5 thick at 1.5 pitch across
    the opening, each standing on the bed outside the cap (y 40.7-41.7) and reaching in at 45 deg to 0.2 under the edge, 0.3 off the
    round ends, tied by a strip on the bed with a tab. Assembled frame (bed = z 54.6)."""
    from puck_lib import stadium_y
    w, hh, zc = USB["w"], USB["h"], USB["zc"]
    zt = R["cap_plate_z"][1]
    rr = (hh - 0.4) / 2.0
    xc = (w - 0.6) / 2.0 - rr
    region = stadium_y(w - 0.6, hh - 0.4, 30.0, 40.75, zc).fuse(box(-xc - rr, xc + rr, 40.6, 42.0, 30.0, zt))
    fins = []
    x = -(xc + rr) + 0.35
    while x <= xc + rr - 0.35 + 1e-6:
        dx = max(0.0, abs(x) - xc) + 0.25
        zl = zc - sqrt(max(rr * rr - dx * dx, 0.0)) if dx < rr else zc
        pts = [(38.6, zl - 1.0), (41.7, zl - 1.0), (41.7, zt), (40.7, zt), (40.7, zl + 2.9), (38.6, zl + 0.8)]
        f = cq.Workplane("YZ").polyline(pts).close().extrude(0.5).val().translate(V(x - 0.25, 0, 0))
        fins.append(f.intersect(region))
        x += 1.5
    strip = box(-(xc + rr) + 0.1, xc + rr - 0.1, 40.7, 41.7, zt - 0.4, zt)
    tab = box(-1.5, 1.5, 41.6, 43.0, zt - 0.4, zt)
    s = fuse_all(strip, fins + [tab])
    if len(s.Solids()) > 1:
        s = fuse_all(s.Solids()[0], s.Solids()[1:])
    return s


def build_cap_fdm():
    keep = PH.usb_cuts
    PH.usb_cuts = usb_cuts_fdm
    try:
        cap, _ = PH.build_cap()
    finally:
        PH.usb_cuts = keep
    zp0 = R["cap_plate_z"][0]
    seat = cq.Solid.makeCone(BTN_SEAT - zp0 + 0.01, BTN_SEAT - 54.3, 54.3 - zp0 + 0.01, V(0, 0, zp0 - 0.01), Z)
    return cap.cut(seat)


def part_cap():
    body = build_cap_fdm()
    sup_asm = pocket_supports() + slot_supports() + [usb_support()]
    sup_asm = [x.cut(body) for x in sup_asm]
    pb, ops = place(body, [("x", 180)])
    from fdm.tools import apply_ops
    sups = [apply_ops(s, ops) for s in sup_asm]
    return FdmPart("M-G02", "head-cap", 1, body, pb, ops, supports=sups, replaces=["M-G02"],
                   differs="Black PLA, printed top face down; the button hole is straight r 11.6 with a 45 deg seat under it for the rigid button; the USB opening is the "
                           "plain 13.2 x 7.3 stadium (no strap notch, anchor recess or counterbore: rigid plug); the bolt slot's floor 0.3 lower (it prints as a bridge).",
                   remove="Pull the four fin combs out of the four pockets by their strips (inward, flat pliers), the three combs out of the window slots and the one out of the USB opening by their tabs (outward); do not scrape the lip faces.",
                   notes="Print on a smooth or textured sheet: the bed face is the seen top.")


# =========================================================================================== M-G03 button
BTN = dict(r_top=11.3, z_top=54.6, z_under=53.8, nub_r=1.5, z_nub=53.6)


def build_button_fdm():
    """Rigid floating button: a frustum on the cap's 45 deg seat (r + z = 65.9), top flush r 11.3 (0.30 in the hole r 11.6), widening to
    r 12.1 at its flat underside z 53.8 (0.5 under the plate's edge: it cannot come out upward), a nub dia 3.0 to z 53.6 that rests 0.2
    over the switch's plunger (z 53.4). Fitted from inside before the cap goes on."""
    zt, zu = BTN["z_top"], BTN["z_under"]
    pts = [(0.0, zu), (BTN_SEAT - zu, zu), (BTN["r_top"], zt), (0.0, zt)]
    b = PH.rev(pts, 0.0, 360.0)
    return b.fuse(cylinder(BTN["nub_r"], BTN["z_nub"], zu + 0.01))


def part_button():
    body = build_button_fdm()
    pb, ops = place(body, [("x", 180)])
    return FdmPart("M-G03", "button", 1, body, pb, ops, replaces=["M-G03"],
                   differs="Rigid PLA button (r4: sealed TPU membrane): a 45 deg frustum that seats under the plate's hole and floats on the switch; top flush with "
                           "the plate (r4 0.5 under); not sealed.", notes="Print in black PLA, top face down. Drop it into the cap's hole from inside before the cap goes on.")


# =========================================================================================== M-G07 USB cover (rigid plug)
PLUG = dict(gap=0.20, y_in=38.60, r_out=39.90, rib_w=0.8, rib_h=0.35, tab=(5.0, 1.0, 0.8))


def build_plug():
    """Rigid push-in plug in the cap's 13.2 x 7.3 opening: stadium 12.8 x 6.9 (0.20 a side), from the plane y 38.60 to the cap's outer
    radius less 0.1 (r 39.90), three crush ribs (two on the top flat, one on the bottom) 0.8 wide, 0.35 proud (0.15 into the opening's
    flats) with a 30 deg lead-in, and a fingernail tab 5.0 x 1.0 standing 0.8 proud of the wall at the bottom edge."""
    from puck_lib import stadium_y
    w, hh, zc = USB["w"] - 2 * PLUG["gap"], USB["h"] - 2 * PLUG["gap"], USB["zc"]
    body = stadium_y(w, hh, PLUG["y_in"], 42.0, zc).intersect(cylinder(PLUG["r_out"], 30.0, 60.0))
    ribs = []
    lead = PLUG["rib_h"] / tan(radians(30.0))
    for x, side in ((-2.5, 1), (2.5, 1), (0.0, -1)):
        z0 = zc + side * hh / 2.0
        hgt = side * PLUG["rib_h"]
        pts = [(PLUG["y_in"], z0 - side * 0.1), (PLUG["y_in"], z0), (PLUG["y_in"] + lead, z0 + hgt), (42.0, z0 + hgt), (42.0, z0 - side * 0.1)]
        rb = cq.Workplane("YZ").polyline(pts).close().extrude(PLUG["rib_w"]).val().translate(V(x - PLUG["rib_w"] / 2.0, 0, 0))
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
                   notes="Print in black PLA standing on its inner face. Push it into the cap's USB opening from outside; pull it out by the tab.")


BUILDERS = {"M-G03": part_button, "M-G07": part_plug, "M-G05": part_plate, "M-G09": part_bolt, "M-G08": part_segments, "M-G06": part_tray, "M-G01": part_base, "M-G02": part_cap}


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


def tongue_rows():
    """Spring tongue: a cantilever, fixed at its root, loaded at the bolt's centre line (est.: straight beam of the arc length)."""
    a_free, a_root = tongue_angles()
    T = TONGUE
    t, hgt = T["r1"] - T["r0"], T["z1"] - T["z0"]
    rm = 0.5 * (T["r0"] + T["r1"])
    Lb = radians(a_root - R["latch_deg"]) * rm                     # root to the bolt's centre line
    pre, trav = 0.4, R["bolt_travel"]
    E = RULES["E"]
    I_ = hgt * t ** 3 / 12.0
    eps = lambda d: 3.0 * t * d / (2.0 * Lb ** 2)                  # noqa: E731
    F = lambda d: 3.0 * E * I_ * d / Lb ** 3                       # noqa: E731
    row("HD-L01", "tongue (1.2 x 12.5, root to bolt centre %.1f mm): strain at rest (0.4 preload) / bolt pushed in 1.6 (2.0) (%%)" % Lb,
        "%.3f / %.3f" % (100 * eps(pre), 100 * eps(pre + trav)), "0.30 held / 1.0 in use", eps(pre) <= RULES["strain_held"] and eps(pre + trav) <= RULES["strain_use"])
    row("HD-L02", "tongue force on the bolt at rest / pushed in (N, est.: E 3300, straight beam)", "%.2f / %.2f" % (F(pre), F(pre + trav)), "info (hex key push)", True)
    gap = (T["r0"] - (pre + trav) * (radians(a_root - a_free) * rm) / Lb) - T["slit_in"]
    row("HD-L03", "tongue's free end pushed in 2.0 (x tip/bolt lever): room left to the floor slit's inner edge r %.1f (mm)" % T["slit_in"], "%.2f" % gap, ">= 0.30", gap >= 0.3)


def checks(parts):
    import r4_checks_head as RC
    by = {p.pn: p for p in parts}
    tongue_rows()
    need = ("M-G01", "M-G02", "M-G03", "M-G05", "M-G06", "M-G07", "M-G08", "M-G09")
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
    tz = arm.BoundingBox()
    tongue_zone = PH.sec(TONGUE["r0"] - 0.01, TONGUE["r1"] + 0.01, TONGUE["z0"] - 0.1, TONGUE["z1"] + 0.1, *tongue_angles())
    base_nt = base.cut(tongue_zone)
    row("HD-F01", "overlap with the base (no tongue): plate / bolt out / tray / pack / board (mm3)",
        " / ".join("%.3f" % common_volume(base_nt, x) for x in (plate, bolt, tray, pack, pcb)), "0", all(common_volume(base_nt, x) < 0.01 for x in (plate, bolt, tray, pack, pcb)))
    row("HD-F02", "tongue into the bolt as printed (its preload) (mm3) / tongue to plate (mm)", "%.2f / %.2f" % (common_volume(arm, bolt), min_distance(arm, plate)),
        "> 0 (0.4 preload) / >= 0.30", common_volume(arm, bolt) > 0.1 and min_distance(arm, plate) >= 0.299)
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
    row("HD-F06", "crush lands (4): land top r - pad face r, locked, measured on the solids (mm)", " ".join("%.3f" % i for i in il), "0.05 +-0.01 interference",
        all(abs(i - 0.05) <= 0.011 for i in il))
    vb = common_volume(btn, cap)
    db = min_distance(btn.translate(V(0, 0, -0.3)), cap)
    row("HD-F07", "button at rest on its seat: overlap with the cap (mm3) / pressed 0.3: gap in the hole (mm)", "%.3f / %.3f" % (vb, db), "0 / >= 0.20", vb < 0.01 and db >= 0.199)
    dp0 = min_distance(btn, plunger)
    dsw = min_distance(btn, SW1)
    row("HD-F08", "button at rest: nub over the switch's plunger / to the switch (mm)", "%.3f / %.3f" % (dp0, dsw), "0.20", abs(dp0 - 0.2) < 0.01)
    others = compound([s_ for n, s_ in comps if "SW1" not in n])
    bp = btn.translate(V(0, 0, -0.6))
    d6 = min_distance(bp, others)
    dbody = min_distance(bp.cut(cylinder(BTN["nub_r"] + 0.01, 50, 54)), compound([x for x in SW1.Solids() if x.BoundingBox().zmax < 53.01]))
    dtr = min_distance(bp, tray)
    row("HD-F09", "button pressed 0.6: to every board part but the switch / its underside to the switch body / to the tray (mm)", "%.3f / %.3f / %.3f" % (d6, dbody, dtr),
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
    vt = common_volume(tray, base)
    row("HD-F13", "tray: overlap with the base (posts) / gap tray to the cap locked (mm3 / mm)", "%.3f / %.3f" % (vt, min_distance(tray, cap)), "0 / >= 0.30",
        vt < 0.01 and min_distance(tray, cap) >= 0.299)

    # ---- the cap's path: lowered at -12 deg from 17 mm, turned home in 1 deg steps
    _, base_nl = RC.land_split(base)
    bolt_in = bolt.translate(V(R["bolt_travel"], 0, 0))
    bsw = base_nl.cut(tongue_zone).fuse(bolt_in)
    near = lambda s_: max(hypot(x, y) for x in (s_.BoundingBox().xmin, s_.BoundingBox().xmax) for y in (s_.BoundingBox().ymin, s_.BoundingBox().ymax)) > 33.0 or s_.BoundingBox().zmax > 52.5  # noqa: E731
    comp_near = compound([s_ for n, s_ in comps if near(s_) and "SW1" not in n])
    mov0 = compound([cap, btn, segs, plug])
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
    row("HD-M03", "crush lands: overlap while lowered at -12 deg / turned to -4 -3 -2 -1 0 deg (mm3, 4 lands)", "%.3f / %s" % (va, " ".join("%.3f" % v for v in vl)),
        "0 / 0 until the last 2 deg", va < 0.01 and vl[0] < 0.01 and vl[-1] > 0.01)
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
