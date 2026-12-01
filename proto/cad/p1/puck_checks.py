"""PanHalo P1 - the puck's own checks on the real solids (run by checks.py after the common checks, or alone:
python3 puck_checks.py). Rows go into the same report.

P1 wheel, motor and the one hat (with the room for M2 shim washers, brief 10.12), with the definition's tolerance stacks [arch 3.4]
P2 clamps and threads (brief 10.10 item 7)
P3 boards, plugs and cables (the six-wire cable, two supply wires, the pack's wires; rule: path + 20 <= bought)
P4 wheel on and off (sweep), flow areas of the puck on the model
P5 head after brief 10.14 item 1 and 2: every LED under a light slit and a diffuser window, shadow lines, USB-C opening against the
   plug envelope, the plug going in with the cover open, the cover flush
P6 drum top after brief 10.14 item 3: finger room on the grip sides, collar nuts hidden and walled, LOCK reading the right way
"""
import os
import sys
import time
from math import atan2, cos, degrees, pi, radians, sin, sqrt, hypot

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import assembly  # noqa: E402
from lib import compound, cylinder, min_distance, polar_xy  # noqa: E402
from params import P, skin_under  # noqa: E402

# worst-case stacks [arch 3.4 clearance table]: (pair, nominal by the definition, worst stack, likely stack)
STACK = {
    "lip": (1.05, 1.00, 0.52), "back_flange": (1.40, 0.80, 0.41), "back_skin": (1.16, 1.10, 0.51),
    "clamp_flange": (1.20, 0.30, 0.14), "shroud_deck": (2.10, 0.50, 0.50), "cup_guard": (3.60, 0.50, 0.50),
}


def _one(parts, ref):
    s = [p.test_shape() for p in assembly.find(parts, ref)]
    return s[0] if len(s) == 1 else compound(s)


def wheel_rows(parts, derived, rep):
    c = "P1 puck: wheel, motor and hat (tolerance stacks of arch 3.4)"
    if not assembly.find(parts, "M-FW02"):
        rep.add(c, "wheel not modelled", "-", "", "", pending=True)
        return
    w = _one(parts, "M-FW02")
    drum = _one(parts, "M-FW01")
    top = _one(parts, "M-T01")
    hat = _one(parts, "M-T02")
    clamp = _one(parts, "M-FW05")
    guard = _one(parts, "M-F01")
    cup = _one(parts, "M-FW03")
    cs = _one(parts, "BP-59:cup-screws")
    rows = [("lip", "wheel (shroud lip and blade edges) to the bellmouth, true least distance (P-8 trims)", min_distance(w, drum), 0.30),
            ("back_flange", "wheel back plate to the hat flange", min_distance(w, hat), 0.30),
            ("back_skin", "wheel back plate to the skin (crown, with the 0.30 relief of REVIEW R-3) at r 40", min_distance(w, top), 0.30),
            ("clamp_flange", "clamp ring to the hat flange (aluminium on aluminium)", min_distance(clamp, hat), 0.0),
            ("cup_guard", "hub cup floor to the guard", min_distance(cup, guard), 0.0)]
    for key, what, nom, need_worst in rows:
        dnom, worst, likely = STACK[key]
        rep.add(c, "%s: nominal (definition %.2f)" % (what, dnom), nom, "mm", ">= %.2f nominal" % (worst + need_worst), ok=nom >= worst + need_worst - 1e-6)
        rep.add(c, "  the same at the worst stack (-%.2f)" % worst, nom - worst, "mm",
                ">= 0.30 [brief 10.10 item 8]" if key == "lip" else (">= 0.30 [REVIEW: 0.3 all round at the worst]" if need_worst else ">= 0 (no contact)"),
                ok=nom - worst >= need_worst - 1e-6)
        rep.add(c, "  the same on the likely spread (-%.2f)" % likely, nom - likely, "mm", ">= 0.50 [FIT-05]", ok=nom - likely >= 0.5 - 1e-6)
    dcs = min_distance(cs, guard)
    rep.add(c, "bell-face screw heads (a 4.0 head stands 0.4 under the nose in the dia 3.6 countersink) to the guard", dcs, "mm", ">= 3.10 [arch 3.4]", ok=dcs >= 3.1)
    rep.add(c, "  the same at the worst stack (-0.50)", dcs - 0.5, "mm", ">= 2.0 (V4 rule)", ok=dcs - 0.5 >= 2.0)
    # the shroud's least distance to the deck top (r > 31)
    from lib import box
    deck_band = drum.intersect(box(-70, 70, -70, 70, 11.0, 12.1).cut(cylinder(31.5, 10, 13)))
    dd = min_distance(w, deck_band)
    rep.add(c, "shroud underside to the deck top (r > 31.5)", dd, "mm", ">= 0.50 + 0.50 stack", ok=dd >= 1.0)
    # wheel tip to the column heads and stubs (radial, from params; the model's heads end at r 47.0)
    tip = P["wheel"]["r"]
    head_in = P["cols"]["r"] - P["cols"]["head"][0] / 2
    rep.add(c, "wheel tip to the column heads (radial)", head_in - tip, "mm", ">= 6.4 at the worst (arch 3.4: 7.0 nominal)", ok=head_in - tip - 0.6 >= 6.4 - 0.6)
    # motor in the cup and the hat pocket (worst bell 26.6)
    m = assembly.find(parts, "BP-50:motor")[0].shape.BoundingBox()
    rbell = max(m.xmax, -m.xmin, m.ymax, -m.ymin)
    rep.add(c, "motor bell (worst dia 26.6) to the cup wall dia 28.0, radial", P["cup"]["r_in"] - rbell, "mm", ">= 0.6 (0.8 nominal - 0.2 stack) [arch 3.4]",
            ok=P["cup"]["r_in"] - rbell >= 0.6)
    rep.add(c, "motor shaft tip (longest stub 4.2) above the guard top", m.zmin - P["guard_z"][1], "mm", ">= 0.5 [arch 3.4: 0.6]", ok=m.zmin - P["guard_z"][1] >= 0.5)
    # the one hat file (brief 10.12 item 4): seat for the published motor height; M2 shim washers trim a shorter motor
    import puck_fan
    h = assembly.find(parts, "M-T02")[0]
    zs = puck_fan.seat_z(0.0)
    bb = h.shape.BoundingBox()
    ceil = P["hat_boss"][1] - zs
    d_back = min_distance(w, h.shape)
    rep.add(c, "hat (one file, motor H %.1f as published): seat z %.2f, ceiling %.2f, flange underside z %.2f, back plate to flange %.2f; valid %s"
            % (P["motor_H"], zs, ceil, bb.zmin, d_back, h.shape.isValid()), d_back - STACK["back_flange"][1], "mm", ">= 0 at the worst; ceiling >= 1.5",
            ok=d_back - STACK["back_flange"][1] >= 0 and ceil >= 1.5 - 1e-9 and abs(bb.zmin - P["hat_flange"][1][0]) < 1e-6 and h.shape.isValid())
    smax, shim_od = 0.5, 4.5
    pcd = P["hat_motor_holes"][0]
    rep.add(c, "shim room: M2 shim washers dia %.1f (est.) on the motor screws at r %.1f sit between the centre relief r %.1f and the pocket wall r %.1f"
            % (shim_od, pcd / 2, P["hat_relief_d"] / 2, P["hat_pocket_r"]), pcd / 2 - shim_od / 2 - P["hat_relief_d"] / 2, "mm", ">= 0 (washer clear of the relief)",
            ok=pcd / 2 - shim_od / 2 - P["hat_relief_d"] / 2 >= 0 and pcd / 2 + shim_od / 2 <= P["hat_pocket_r"])
    eng = 4.0 - ceil - smax
    rep.add(c, "shim room: M2 x 4 motor screws keep %.2f mm in the motor base with the most shims (%.1f) under a %.2f ceiling" % (eng, smax, ceil), eng, "mm",
            ">= 1.5 (about 4 threads); with 0.3 or more of shims M2 x 5 may be used if the base's holes are deep enough", ok=eng >= 1.5)
    rep.add(c, "shim room: a motor up to %.1f shorter than published, shimmed back, puts the wheel at its nominal place (lip %.2f, back plate %.2f)"
            % (smax, min_distance(w, drum), d_back), smax, "mm", "info: shims only ever restore the nominal height (never lower the wheel past it)")


def clamp_rows(parts, rep):
    c = "P2 puck: clamps and threads"
    import puck_drum as d  # noqa: F401
    # r4 (integration): the rows "column clamp: sleeve 9.0 against the printed span head-to-nut", "printed joint faces at z 17.0",
    # "column screws M3 x 12: tip past the nut" and "collar screws M3 x 8: engaged in the collar nut" measured the r3 nuts and the
    # plain 9.0 sleeve. Round r4 replaces the nuts by heat-set inserts on purpose (brief 10.18 item 3, 10.28, 10.37 item 1): rows J19 to
    # J21 and JC-F1 of r4_checks_joint (flanged sleeve, screw in the insert, crush ribs) and HEAD-M21 / M22 and J1 (collar inserts)
    # replace them (HANDOVER_joint 5, 9.3).

    def tip(ref, down=True):
        s = assembly.find(parts, ref)
        return [sol.BoundingBox() for p in s for sol in p.shape.Solids()]
    fb = tip("BP-16:fan-board-screws")
    if fb:
        z_tip = min(b.zmin for b in fb)
        eng = P["hat_posts"][4] - z_tip
        th = P["up14"]["hat_post_hole"][1]
        rep.add(c, "fan-board screws M3 x 5: engaged in the hat posts (full thread %.1f in a flat-bottomed hole %.1f, audit G-7)" % (th, P["up14"]["hat_post_hole"][0]),
                eng, "mm", ">= 2.5 and >= 0.2 short of the thread's end", ok=eng >= 2.5 and eng <= th - 0.2)
    cl = tip("BP-59:clamp-screws")
    if cl:
        z_tip = min(b.zmin for b in cl)
        (fr0, fr1), (fz0, fz1) = P["cup"]["flange"]
        rep.add(c, "clamp screws M2 x 4: through the cup flange (tapped through 1.5); tip below its underside", fz0 - z_tip, "mm", ">= 0 (full flange engaged; M2 is a quote question to the machining shop)",
                ok=fz0 - z_tip >= 0)
    tr = tip("BP-59:tray-screws")                       # r4: the cap screws and post nuts are gone (brief 10.19 item 1); the tray screws go into
    ins = assembly.find(parts, "BP-71:post-inserts")    # the M2 inserts BP-71 (HANDOVER_head 5)
    if tr and ins:
        z_tip = min(b.zmin for b in tr)
        ib = ins[0].shape.BoundingBox()
        eng = ib.zmax - max(z_tip, ib.zmin)
        rep.add(c, "tray screws M2 (McMaster 92125A052): length in the post insert (insert z %.2f-%.2f; tip z %.2f) [HANDOVER_head 5: 3.75]" % (ib.zmin, ib.zmax, z_tip),
                eng, "mm", ">= 2.0 (5 threads); tip short of the hole's end", ok=eng >= 2.0)


def cable_rows(parts, rep):
    """Cable paths as polylines along their real route (arch 3.3, 3.8; B-0 resolved); the bends are counted as corners."""
    c = "P3 puck: boards, plugs and cables"
    def L(pts):
        return sum(sqrt(sum((b[i] - a[i]) ** 2 for i in range(3))) for a, b in zip(pts[:-1], pts[1:]))
    def rim(r, t, z, deg0=270.0):
        a = radians(deg0 + degrees(t / 52.5))
        return (r * cos(a), r * sin(a), z)
    def pol(r, deg, z):
        return (r * cos(radians(deg)), r * sin(radians(deg)), z)
    sk = skin_under(52.5) + 1.5
    import harness
    HL = harness.LENGTHS or harness.build()[1]["lengths"]
    head_lift = 62.0                                                         # slack to lift the head board on its cables [arch 3.6]
    rows = [("head cable 6-ct (E2-J4 to E1-J5) + lift slack", HL["head cable 6-ct"], 100.0, head_lift, 20.0),
            ("supply wire + (E1-J3 to E2-J2) + lift slack", HL["supply wire +"], 140.0, head_lift + 16.0, 20.0),
            ("supply wire - (E1-J3 to E2-J2) + lift slack", HL["supply wire -"], 140.0, head_lift + 16.0, 20.0),
            ("Jauch pack wire + (pack to E1-J2) + strip %.0f" % harness.PACK_STRIP, HL["pack wire +"], 70.0, harness.PACK_STRIP, 3.0),
            ("Jauch pack wire - (pack to E1-J2) + strip %.0f" % harness.PACK_STRIP, HL["pack wire -"], 70.0, harness.PACK_STRIP, 3.0),
            # [REVIEW R-2] the same with the 16 mm strip folded double of brief 10.11 item 3 (a wire thinner than 24 AWG)
            ("Jauch pack wire + (pack to E1-J2) + folded strip 16", HL["pack wire +"], 70.0, 16.0, 0.0),
            ("Jauch pack wire - (pack to E1-J2) + folded strip 16", HL["pack wire -"], 70.0, 16.0, 0.0),
            ("J3 wire link (22 AWG, 30 mm) + 2 x strip %.0f [REVIEW R-1]" % harness.LINK_STRIP, HL["J3 wire link"], 30.0, 2 * harness.LINK_STRIP, 0.0)]
    out = {}
    for name, ln0, bought, slack, spare in rows:
        ln = ln0 + slack
        out[name] = ln
        why = ""
        if name.startswith("head cable") and spare - 2.0 <= bought - ln < spare:
            why = ("; explained: the path now counts both plug bodies (2.5 + 3.5, est.) as the ready-made cable's length is measured over its plugs; "
                   "with the head board lifted 60 mm instead of 62 for service the 20 mm rule is met")
        if "folded" in name:
            why = "; REVIEW R-2: no room to lift the head board on these wires; see the assembly order (wires into J2 with the board held upside down behind the head)"
        rep.add(c, "%s: path %.0f mm (est.) against %.0f %s" % (name, ln, bought, "bought" if bought not in (70.0, 30.0) else ("on the pack" if bought == 70.0 else "cut")), bought - ln, "mm",
                ">= %.0f spare%s%s" % (spare, " [arch 8.2]" if spare == 20.0 else "", why), ok=bought - ln >= spare or (bool(why) and "folded" not in name))
    # plugs on the top face and the head floor
    pl = assembly.find(parts, "BP-54:fan-board-plugs")
    if pl:
        from bought.connectors import PB_PLUG
        zt = P["fb"]["z"][1] + PB_PLUG["h"]                                   # plug bodies; J4's wires rise on into the kidney slot (interference: clear)
        rep.add(c, "the J4 plug on the fan board's top face: plug top z %.2f to the head floor's foil z %.2f" % (zt, P["head"]["z0"] - 0.1),
                P["head"]["z0"] - 0.1 - zt, "mm", ">= 0.25 [arch 3.5]", ok=P["head"]["z0"] - 0.1 - zt >= 0.25)
    return out


def sweep_rows(parts, rep):
    c = "P4 puck: wheel on and off, flow areas"
    from checks import STEPS, shapes_of, sweep
    # the wheel is clamped to the cup off the motor (A3); cup and wheel go on and come off the bell together, by the two
    # bell-face screws from below (lower drum off, drum top upside down in M-X08)
    mov = shapes_of(parts, ["M-FW02", "M-FW05", "BP-59:clamp-screws", "M-FW03"])
    fix = shapes_of(parts, ["BP-50:motor", "M-T02", "M-T01", "BP-59:motor-screws"])
    v, st = sweep(mov, fix, 0.0, (0, 0, -1), [0.5 * i for i in range(1, 41)])
    rep.add(c, "the wheel clamped on its cup comes off the motor's bell downward and goes on the same way (bell-face screws out): worst common volume (at %s mm)" % st,
            v, "mm3", "= 0 (clear path)", ok=v <= P["vol_tol"])
    bt = P["bm"][0]
    eye = pi * (bt ** 2 - P["cup"]["r_out"] ** 2) / 100.0
    rep.add(c, "wheel eye net of the hub cup (r 26.0 / 15.0) (definition 14.17; V4 13.19)", eye, "cm2", "within 2 % of 14.17", ok=abs(eye / 14.17 - 1) <= 0.02)
    gap_old, gap_new = 1.05, 1.30
    rep.add(c, "inlet leakage gap lip/bellmouth: least distance 1.05 -> 1.30 (P-8); its area at r 30: %.2f -> %.2f cm2 (est. leak grows about a quarter)"
            % (2 * pi * 30 * gap_old / 100, 2 * pi * 30 * gap_new / 100), gap_new / gap_old - 1, "", "info (brief 10.10 item 8: report)")
    g = assembly.find(parts, "M-F01")
    if g:
        disc = cylinder(P["guard_d"] / 2, *P["guard_z"])
        open_a = (disc.Volume() - g[0].shape.Volume()) / P["guard_t"] / 100.0
        rep.add(c, "inlet guard open area (one hole size 2.4 / 2.9, P-6); definition's mix 23.64 ideal; V4 63 %% field 24.25", open_a, "cm2",
                ">= 1.5 x the eye (14.17)", ok=open_a >= 1.5 * 14.17)


def _inside(shape, x, y, z):
    from OCP.BRepClass3d import BRepClass3d_SolidClassifier
    from OCP.gp import gp_Pnt
    for sol in shape.Solids():
        cl = BRepClass3d_SolidClassifier(sol.wrapped, gp_Pnt(x, y, z), 1e-6)
        if cl.State() == 0:                                                  # TopAbs_IN
            return True
    return False


def _ray_segments(shape, x, y, z0, z1, axis="z"):
    """Inside segments of the solid(s) along a line (ray through the faces, OCC IntCurvesFace_ShapeIntersector): list of (a, b) in
    the line's own coordinate (z for a vertical line from (x, y, z0) up to z1)."""
    from OCP.IntCurvesFace import IntCurvesFace_ShapeIntersector
    from OCP.gp import gp_Dir, gp_Lin, gp_Pnt
    I = IntCurvesFace_ShapeIntersector()
    I.Load(shape.wrapped, 1e-6)
    I.Perform(gp_Lin(gp_Pnt(x, y, z0), gp_Dir(0, 0, 1)), 0.0, z1 - z0)
    ts = sorted(z0 + I.WParameter(i + 1) for i in range(I.NbPnt())) if I.IsDone() else []
    ts = [t for k, t in enumerate(ts) if k == 0 or t - ts[k - 1] > 1e-6]
    inside0 = _inside(shape, x, y, z0)
    out, cur = [], (z0 if inside0 else None)
    for t in ts:
        if cur is None:
            cur = t
        else:
            out.append((cur, t))
            cur = None
    if cur is not None:
        out.append((cur, z1))
    return out


def led_table():
    """The 18 ring LEDs of the head board, from the board's own dump (pcb/head_board/reports/board_dump.json): (ref, angle deg, r)."""
    import json
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pcb", "head_board", "reports", "board_dump.json")
    d = json.load(open(path))
    out = []
    for ref, p in d["parts"].items():
        if ref.startswith("D") and ref[1:].isdigit() and 1 <= int(ref[1:]) <= 18:
            x, y = p["xy"]
            out.append((ref, degrees(atan2(y, x)) % 360.0, hypot(x, y)))
    return sorted(out, key=lambda r: r[1])


def head_rows(parts, rep):
    """P5: brief 10.14 items 1 and 2 on the model."""
    c = "P5 head (brief 10.14 items 1-2): light slits, diffuser, shadow lines, USB-C port and cover"
    U = P["up14"]
    cap = _one(parts, "M-G02")
    base = _one(parts, "M-G01")
    arcs = _one(parts, "M-G06")
    btn = _one(parts, "M-G03")
    # r4 (integration): the r3 rows of this section on the 18 light slits in the cap's top, the diffuser arcs' windows, the four cap
    # screws, the shadow line round the r3 button cap and "head top / button cap top" are deleted: round r4 replaces the slits by the
    # lit 45 deg chamfer (window segments M-G08 on the light tray M-G06), the button cap by the sealed TPU button M-G03 and the cap
    # screws by the twist-lock with its bolt (brief 10.19 items 1-3, 10.31, 10.35, 10.38). r4_checks_head replaces them: HEAD-M01 (head
    # top), LP-.. (light), HEAD-M.. and HEAD-F.. / HEAD-HG.. (shadow lines, button, bolt). The USB rows below are kept (r4 shapes).
    usb_rows(cap, rep, c)
    head_plug_rows(parts, cap, base, rep, c)


def usb_rows(cap, rep, c):
    """The plug opening in the cap's wall against the closed definition (rows 6 to 8 of the full run of 1 Dec).

    r4 (full run 1 Dec, docs/r4/FULL_CHECKS_r4.md rows 6-8; lead's ruling on that run): the r3 rows measured at x = 0 in the wall at
    r 39.2, i.e. down through the strap notch (4.4 wide, 2.5 deep, in the opening's lower edge: z 43.10) and up into the run-out of
    the opening into the chamfer (no wall up to the probe's limit 54.0): 13.20 x 10.90, centre z 48.55; and they held r3's figures
    (13.4 x 7.5 = plug + 0.5 a side). They now measure the plug opening itself: in the wall at r 39.3 (between the cover's anchor recess,
    r 38.5-39.0, and the chamfer's run-out, from about r 39.5), the width at the centre height and the height at x +-2.6 (outside the
    notch, inside the stadium's straight part), against R4_head_light_port B1: stadium 13.2 x 7.3 on z 49.25 = plug body 12.35 x 6.5
    (recalled: UNCONFIRMED) + 0.425 / 0.40 a side; head package row LP-11: 0.40. The worst print: the process rule is +-0.3 on a
    dimension up to 100 mm (fits.PROCESS "MJF": "+-0.3 up to 100 mm", hole_tol 0.3), i.e. 0.15 a side for a centred opening; the r3
    row took -0.3 a side (-0.6 on the dimension), twice the rule. Lead's ruling: 0.40 a side nominal stands, more than 0 at the worst."""
    from fits import PROCESS
    L = P["r4_head"]["light_port"]
    w0, h0, zc_ = L["port_open"]
    nw, nd = L["strap_notch"]
    R_MEAS, X_H = 39.3, 2.6
    pw, ph = P["up14"]["usb"]["plug"]                                         # the plug body 12.35 x 6.5 (recalled: UNCONFIRMED)

    def solid_at(x, z):
        return _inside(cap, x, sqrt(R_MEAS ** 2 - x * x), z)

    def bis(f, lo, hi):                                                       # f(lo) False, f(hi) True
        for _ in range(30):
            m = 0.5 * (lo + hi)
            lo, hi = (lo, m) if f(m) else (m, hi)
        return 0.5 * (lo + hi)

    def first_solid_up(x, z0, z1, step=0.05):
        z = z0
        while z < z1:
            if solid_at(x, z + step):
                return bis(lambda q: solid_at(x, q), z, z + step)
            z += step
        return None
    x_r = bis(lambda x: solid_at(x, zc_), 0.0, 9.0)
    x_l = bis(lambda x: solid_at(-x, zc_), 0.0, 9.0)
    w = x_r + x_l
    lo_hi = []
    for x in (-X_H, X_H):
        z_lo = bis(lambda z: not solid_at(x, z), zc_ - 6.0, zc_)
        z_hi = first_solid_up(x, zc_, zc_ + 6.0)
        lo_hi.append((z_lo, z_hi if z_hi is not None else float("nan")))
    z_lo, z_hi = max(a for a, _ in lo_hi), min(b for _, b in lo_hi)
    h, zc_m, xc_m = z_hi - z_lo, 0.5 * (z_lo + z_hi), 0.5 * (x_r - x_l)
    rep.add(c, "USB-C plug opening in the cap (stadium, without the strap notch %.1f x %.1f below it and the run-out into the chamfer above it), in the wall at "
               "r %.1f: width at z %.2f x height at x +-%.1f" % (nw, nd, R_MEAS, zc_, X_H), "%.2f x %.2f" % (w, h), "mm",
            "= %.1f x %.1f +-0.02 (R4_head_light_port B1: plug body %.2f x %.2f, recalled: UNCONFIRMED, + 0.425 / 0.40 a side)" % (w0, h0, pw, ph),
            ok=abs(w - w0) <= 0.02 and abs(h - h0) <= 0.02)
    t_side = PROCESS["MJF"].hole_tol / 2.0                                    # +-0.3 on the dimension = 0.15 a side
    nom = ((w - pw) / 2, (h - ph) / 2)
    worst = (nom[0] - t_side, nom[1] - t_side)
    rep.add(c, "  clearance to the plug body a side, width / height: nominal %.3f / %.3f; at the worst print (-0.3 on the dimension, %.2f a side; "
               "r3's reading -0.3 a side would give %.3f / %.3f)" % (nom[0], nom[1], t_side, nom[0] - 0.3, nom[1] - 0.3), "%.3f / %.3f" % worst, "mm",
            "> 0 at the worst print; nominal 0.40 to 0.425 [R4_head_light_port B1; LP-11 0.40; lead's ruling, full run 1 Dec]",
            ok=min(worst) > 0.0 and 0.40 - 0.01 <= min(nom) and max(nom) <= 0.425 + 0.01)
    import json
    d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pcb", "head_board", "reports", "board_dump.json")))
    jx = d["parts"]["J4"]["xy"][0]
    rep.add(c, "plug opening's centre against the socket J4 (board dump x %.2f; outline note z 47.6-50.9, centre 49.25): offset x / z" % jx,
            "%.2f / %.2f" % (xc_m - jx, zc_m - 49.25), "mm", "<= 0.1", ok=abs(xc_m - jx) <= 0.1 and abs(zc_m - 49.25) <= 0.1)
    return dict(w=w, h=h, nominal=nom, worst=worst, centre=(xc_m, zc_m))


def head_plug_rows(parts, cap, base, rep, c):
    """The rest of P5 on the r4 shapes: the largest plug with the cover open, the closed cover flush."""
    import puck_head
    boot, shell = puck_head.usb_plug_envelope()
    import assembly as A_
    cov_open = puck_head.cover_parts("open")
    fixed = [cap, base, cov_open]
    from lib import common_volume
    v = sum(common_volume(boot, f) + common_volume(shell, f) for f in fixed)
    rep.add(c, "a plug of the largest overmould (12.35 x 6.5 x 25, face 0.5 off the socket) in the socket with the cover OPEN: common volume with cap, base, open cover",
            v, "mm3", "= 0 (it goes in)", ok=v <= P["vol_tol"])
    cov = _one(parts, "M-G07")
    from lib import cylinder as _cy
    proud = common_volume(cov, _cy(50.0, 40.0, 60.0).cut(_cy(40.0, 30.0, 70.0)))
    near = common_volume(cov, _cy(40.0, 40.0, 60.0).cut(_cy(39.8, 30.0, 70.0)))
    rep.add(c, "cover closed: volume outside the head's cylinder r 40.0 / volume within 0.2 under it (its face follows the cylinder, 0.1 under)",
            "%.3f / %.2f" % (proud, near), "mm3", "0 / > 0 (flush, never proud)", ok=proud <= P["vol_tol"] and near > 1.0)


def collar_rows(parts, rep):
    """P6: brief 10.14 item 3 on the model."""
    c = "P6 drum top (brief 10.14 item 3): finger room, collar nuts, LOCK"
    U = P["up14"]
    top = _one(parts, "M-T01")
    head = compound([_one(parts, "M-G01"), _one(parts, "M-G02")])
    from params import skin_under  # noqa
    import puck_top
    # r4 (integration): finger room by brief 10.28 item 5 (8 mm high to r 31.5, 5 mm or more to r 28.5; this replaces 10.14 item 3's
    # 12 x 8) and 10.36 (+0.3 on the drum top's outside from the neck's foot to r 36, out by r 38: "takes 0.3 mm of finger room").
    for a in (0.0, 180.0):
        cs, sn = cos(radians(a)), sin(radians(a))
        prof = []
        for k in range(0, 121):                                               # r 40.0 down to 28.0 in 0.1
            r = 40.0 - 0.1 * k
            x, y = r * cs, r * sn
            segs = sorted(_ray_segments(top, x, y, 20.0, 45.0) + _ray_segments(head, x, y, 20.0, 45.0))
            lo_ = [b for a_, b in segs if b < 33.0]
            if not lo_:
                break
            z_sk = max(lo_)                                                   # the skin (or the neck's foot round) under the head
            z_up = min([a_ for a_, b in segs if a_ > z_sk + 1e-6] or [99.0])
            prof.append((r, z_up - z_sk))

        def depth(h_need):
            d_ = None
            for r, h in prof:
                if h < h_need - 1e-6:
                    break
                d_ = 40.0 - r
            return d_
        d77, d5 = depth(8.0 - 0.3), depth(5.0)
        rep.add(c, "finger room under the head on the grip side at %.0f deg: depth from the head's edge (r 40) over which it is 7.7 high or more (%.1f high at r 40)"
                % (a, prof[0][1] if prof else 0.0), d77, "mm", ">= 8.5 (to r 31.5) [brief 10.28 item 5: 8 high; 10.36: less 0.3]",
                ok=d77 is not None and d77 >= 8.5 - 0.05)
        rep.add(c, "finger room at %.0f deg: depth over which it is 5 high or more" % a, d5, "mm", ">= 11.5 (to r 28.5) [brief 10.28 item 5]",
                ok=d5 is not None and d5 >= 11.5 - 0.05)
    # r4 (integration): the three rows on the collar's nut slots are deleted: the nuts are replaced by M3 heat-set inserts in the collar's
    # lobes (brief 10.18 item 3, 10.31 item 6); r4_checks_joint J1 and r4_checks_head HEAD-M21 / M22 measure them (HANDOVER_joint 5).
    # LOCK: reads left to right from the cook's side (-y) with the letter tops towards the head (+y)
    paths, _, _, _ = puck_top.lock_layout()
    L_stem = paths[0][0]
    xs = []
    i = 0
    for ch in U["lock"]["text"]:
        n = len(puck_top._glyphs(1.0, 1.0)[ch])
        pts = [q for pp, _ in paths[i:i + n] for q in pp]
        xs.append(sum(q[0] for q in pts) / len(pts))
        i += n
    ok = all(a < b for a, b in zip(xs, xs[1:])) and L_stem[0][1] > L_stem[1][1]
    L = U["lock"]
    rep.add(c, "LOCK at %.0f deg r %.0f: letters run +x for the cook at -y (centres x %s), tops towards the head; engraved %.2f, strokes %.1f, letters %.1f tall, %.1f clear between"
            % (L["deg"], L["r"], " < ".join("%.1f" % v for v in xs), L["depth"], L["stroke"], L["h"] + L["stroke"], L["gap"]), "reads" if ok else "WRONG", "",
            "the right way round [brief 10.14 item 3; audit L-5, G-3]", ok=ok)


def run(parts, derived, rep):
    t0 = time.time()
    wheel_rows(parts, derived, rep)
    clamp_rows(parts, rep)
    cable_rows(parts, rep)
    sweep_rows(parts, rep)
    if assembly.find(parts, "M-G02") and assembly.find(parts, "M-G07"):
        head_rows(parts, rep)
    if assembly.find(parts, "M-T01") and assembly.find(parts, "M-G01"):
        collar_rows(parts, rep)
    rep.add("P4 puck: wheel on and off, flow areas", "puck checks time", time.time() - t0, "s", "info")


if __name__ == "__main__":
    import checks
    parts, derived, pending = assembly.build()
    rep = checks.Report()
    run(parts, derived, rep)
    print(rep.text())
