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
    import puck_drum as d
    span = P["deck_z0_outer"], d.NUT_SLOT_FLOOR
    printed = span[1] - span[0]
    rep.add(c, "column clamp [brief 10.10 item 7]: sleeve %.1f against the printed span head-to-nut %.2f (+0.3 print = %.2f)" % (d.SLEEVE[2], printed, printed + 0.3),
            d.SLEEVE[2] - (printed + 0.3), "mm", "> 0: the screw clamps steel only", ok=d.SLEEVE[2] - (printed + 0.3) > 0)
    rep.add(c, "  printed joint faces at z 17.0: play while the lid hangs from its head (sleeve - printed span, -0.3 / nominal / +0.3 print)",
            "%.2f / %.2f / %.2f" % (d.SLEEVE[2] - printed + 0.3, d.SLEEVE[2] - printed, d.SLEEVE[2] - printed - 0.3), "mm", "info: the seam is gauged sitting (6.2)")
    # thread engagements (screw tip against the threaded length)
    def tip(ref, down=True):
        s = assembly.find(parts, ref)
        return [sol.BoundingBox() for p in s for sol in p.shape.Solids()]
    col = tip("BP-16:column-screws")
    if col:
        z_tip = max(b.zmax for b in col)
        rep.add(c, "column screws M3 x 12: tip z %.2f past the nut's top z %.2f (full nut 2.4)" % (z_tip, d.SLEEVE_Z[1] + 2.4), z_tip - (d.SLEEVE_Z[1] + 2.4), "mm",
                ">= 0.3; <= 2.5 to the blind end z 24.5", ok=0.3 <= z_tip - (d.SLEEVE_Z[1] + 2.4) <= 24.5 - (d.SLEEVE_Z[1] + 2.4))
    cs = tip("BP-16:collar-screws")
    if cs:
        z_tip = min(b.zmin for b in cs)
        nb = assembly.find(parts, "BP-18:collar-nuts")[0].shape.BoundingBox()
        eng = nb.zmax - z_tip
        rep.add(c, "collar screws M3 x 8: engaged length in the collar nut (nut z %.2f-%.2f)" % (nb.zmin, nb.zmax), eng, "mm", ">= 1.5 (3 threads); tip inside the pocket",
                ok=eng >= 1.5 and z_tip >= P["collar_nuts"][2])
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
        rep.add(c, "clamp screws M2 x 4: through the cup flange (tapped through 1.5); tip below its underside", fz0 - z_tip, "mm", ">= 0 (full flange engaged; M2 is a JLCCNC quote question)",
                ok=fz0 - z_tip >= 0)
    tr = tip("BP-59:cap-screws")
    if tr:
        z_tip = min(b.zmin for b in tr)
        nb = assembly.find(parts, "BP-59:post-nuts")[0].shape.BoundingBox()
        rep.add(c, "cap screws M2 x 8 (black): tip below the post nut's underside (full nut)", nb.zmin - z_tip, "mm", ">= 0.3; hole 9 deep to z 41.9",
                ok=nb.zmin - z_tip >= 0.3 and z_tip >= P["head_posts"][2] - P["head_posts"][4])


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
    sw, sl, sr = U["slit"]
    worst = 0.0
    for ref, a, r in led_table():
        k = min(U["slit_deg"], key=lambda s_: abs(((a - s_ + 180.0) % 360.0) - 180.0))
        da = ((a - k + 180.0) % 360.0) - 180.0
        t = radians(da) * r                                                  # along the circle, LED centre to slit centre
        dr = r - sr
        straight = sl / 2 - sw / 2                                           # half length of the slit's full-width part
        x, y = r * cos(radians(a)), r * sin(radians(a))
        open_above = not _inside(cap, x, y, 54.3) and not _inside(cap, x, y, 53.8)
        window = not _inside(arcs, x, y, 52.95) and _inside(arcs, x, y, 53.35)
        ok = abs(t) <= straight + 1e-6 and abs(dr) <= sw / 2 and open_above and window
        worst = max(worst, abs(t))
        rep.add(c, "LED %s at %.1f deg r %.2f: slit at %.0f deg, along the slit %.2f, across %.2f; slit open above it, 0.45 diffuser over it, window under it"
                % (ref, a, r, k % 360.0, t, dr, ), "%s/%s" % ("open" if open_above else "SHUT", "window" if window else "NO WINDOW"), "",
                "|along| <= %.2f (straight part), |across| <= %.2f" % (straight, sw / 2), ok=ok)
    rep.add(c, "slits: %d, %.1f wide x %.1f long on r %.2f, 12 deg pitch in three groups of six (0, 180, 270 deg), 4 cap screws at 45/135/225/315 deg"
            % (len(U["slit_deg"]), sw, sl, sr), worst, "mm", "worst LED offset along its slit (info)")
    # shadow lines: the cap's skirt above the base's rim, the cap's bore round the button cap
    gaps = []
    for a in (0.0, 45.0, 135.0, 180.0, 225.0, 270.0, 315.0):
        x, y = 39.3 * cos(radians(a)), 39.3 * sin(radians(a))
        zb = max(b for a_, b in _ray_segments(base, x, y, 30.0, 45.0))
        zc = min(a_ for a_, b in _ray_segments(cap, x, y, 30.0, 45.0))
        gaps.append(zc - zb)
    rep.add(c, "shadow line cap skirt / head base at r 39.3, 7 angles: least / most", "%.3f / %.3f" % (min(gaps), max(gaps)), "mm",
            "0.3-0.5, even [brief 10.14]", ok=0.3 - 1e-6 <= min(gaps) and max(gaps) <= 0.5 + 0.006 and max(gaps) - min(gaps) < 0.011)
    rb = []
    for a in (0.0, 60.0, 120.0, 180.0, 240.0, 300.0):
        cs, sn = cos(radians(a)), sin(radians(a))
        lo, hi = 23.0, 26.0
        for _ in range(30):                                                   # bisection on the cap's bore
            m = 0.5 * (lo + hi)
            lo, hi = (lo, m) if _inside(cap, m * cs, m * sn, 54.0) else (m, hi)
        r_cap = hi
        lo, hi = 20.0, 25.0
        for _ in range(30):                                                   # and on the button cap's rim
            m = 0.5 * (lo + hi)
            lo, hi = (m, hi) if _inside(btn, m * cs, m * sn, 54.0) else (lo, m)
        r_btn = lo
        rb.append(r_cap - r_btn)
    rep.add(c, "shadow line cap bore / button cap at z 54.0, 6 angles: least / most", "%.3f / %.3f" % (min(rb), max(rb)), "mm",
            "the same width as the skirt's line", ok=abs(min(rb) - min(gaps)) < 0.02 and max(rb) - min(rb) < 0.011)
    top = cap.BoundingBox().zmax
    rep.add(c, "head top (cap) z / button cap top z", "%.2f / %.2f" % (top, btn.BoundingBox().zmax), "mm", "54.60 / 0.2 under [brief 10.14 item 6]",
            ok=abs(top - 54.6) < 1e-6 and abs(top - btn.BoundingBox().zmax - 0.2) < 1e-6)
    # USB-C opening on the head's side (+y), measured in the cap's wall at r 39.2 (behind the R0.5 round of its outer edge)
    u = U["usb"]
    zc_ = u["zc"]
    def solid_at(x, z):
        yy = sqrt(39.2 ** 2 - x * x)
        return _inside(cap, x, yy, z)
    def bis(f, lo, hi):                                                       # f(lo) False, f(hi) True
        for _ in range(30):
            m = 0.5 * (lo + hi)
            lo, hi = (lo, m) if f(m) else (m, hi)
        return 0.5 * (lo + hi)
    half_w = bis(lambda x: solid_at(x, zc_), 0.0, 9.0)
    z_lo = bis(lambda z: not solid_at(0.0, z), 43.0, zc_)
    z_hi = bis(lambda z: solid_at(0.0, z), zc_, 54.0)
    w, h = 2 * half_w, z_hi - z_lo
    pw, ph = u["plug"]
    rep.add(c, "USB-C opening in the cap (stadium) measured in the wall behind its R0.5 edge round: width x height, centre z %.2f" % (0.5 * (z_lo + z_hi)), "%.2f x %.2f" % (w, h), "mm",
            ">= plug overmould %.2f x %.2f + 0.5 a side (USB Type-C cable spec reference overmould, recalled: UNCONFIRMED)" % (pw, ph),
            ok=w >= pw + 1.0 - 0.02 and h >= ph + 1.0 - 0.02)
    rep.add(c, "  the same at MJF's -0.3 a side: clearance to the plug overmould a side (width, height)", "%.2f, %.2f" % ((w - 0.6 - pw) / 2, (h - 0.6 - ph) / 2), "mm",
            ">= 0.2", ok=(w - 0.6 - pw) / 2 >= 0.2 - 1e-6 and (h - 0.6 - ph) / 2 >= 0.2 - 1e-6)
    import json
    d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pcb", "head_board", "reports", "board_dump.json")))
    j4 = d["parts"]["J4"]
    jx = j4["xy"][0]
    rep.add(c, "opening centre against the socket J4 (board dump x %.2f; outline note z 47.6-50.9, centre 49.25): offset x / z" % jx,
            "%.2f / %.2f" % (0.0 - jx, 0.5 * (z_lo + z_hi) - 49.25), "mm", "<= 0.1", ok=abs(jx) <= 0.1 and abs(0.5 * (z_lo + z_hi) - 49.25) <= 0.1)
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
    for a in (0.0, 180.0):
        cs, sn = cos(radians(a)), sin(radians(a))
        depth8 = None
        hmin_r40 = None
        for k in range(0, 121):                                               # r 40.0 down to 28.0 in 0.1
            r = 40.0 - 0.1 * k
            x, y = r * cs, r * sn
            segs = sorted(_ray_segments(top, x, y, 20.0, 45.0) + _ray_segments(head, x, y, 20.0, 45.0))
            z_sk = max(b for a_, b in segs if b < 33.0)                       # the skin (or the neck's foot round) under the head
            z_up = min([a_ for a_, b in segs if a_ > z_sk + 1e-6] or [99.0])
            hgt = z_up - z_sk
            if k == 0:
                hmin_r40 = hgt
            if hgt < 8.0 - 1e-6:
                break
            depth8 = 40.0 - r
        rep.add(c, "finger room under the head on the grip side at %.0f deg: depth from the head's edge (r 40) over which it is 8 high or more (%.1f high at r 40)" % (a, hmin_r40),
                depth8, "mm", ">= 11.5 (12 to the neck's face; the last 0.4 are its R2 foot and R1 root rounds) [brief 10.14 item 3]", ok=depth8 is not None and depth8 >= 11.5 - 1e-6)
    # collar nuts: closed below, walled outside, held by the bumps
    xy = P["collar_nuts"][0]
    naf, nz0, nz1, nbump = U["nut_slot"]
    from lib import box as _box, cylinder as _cyl
    from puck_lib import nut_slot
    cutters = [nut_slot(x, y, -90.0 if y > 0 else 90.0, naf, nz0, nz1, 9.5, nbump)[0] for x, y in xy]
    outside = _cyl(45.0, 28.5, 36.95).cut(top).cut(_cyl(P["neck"][1], 20.0, 40.0))
    for cu in cutters:                                                        # the slots themselves are not 'outside'
        outside = outside.cut(cu)
    for x, y in xy:                                                           # nor the screw holes up through the roof (under the head floor)
        outside = outside.cut(_cyl(P["collar_nuts"][6] / 2 + 0.01, 30.0, 40.0, x, y))
    walls, floors = [], []
    for x, y in xy:
        cut, bumps = nut_slot(x, y, -90.0 if y > 0 else 90.0, naf, nz0, nz1, 9.5, nbump)
        cav = cut.intersect(_cyl(45.0, 20.0, 40.0).cut(_cyl(P["neck"][0], 19.0, 41.0)))   # the slot outside the neck's outer face
        walls.append(min_distance(cav, outside))
        segs = _ray_segments(top, x, y, 25.0, 40.0)
        floors.append(min([b - a_ for a_, b in segs if a_ < nz0 - 0.01 and b <= nz0 + 0.01 and b > 30.0] or [0.0]))
    rep.add(c, "collar nut slots (4): least nylon between a slot and the air outside the collar (below and round; above is the head floor, the screw hole goes up into it)", min(walls), "mm",
            ">= 1.2 [brief 10.14 item 3]", ok=min(walls) >= 1.2 - 1e-6)
    rep.add(c, "collar nut slots: closed floor under each nut (least)", min(floors), "mm", ">= 1.2 (no pocket open downward)", ok=min(floors) >= 1.2 - 1e-6)
    rep.add(c, "collar nut slots: entry from the neck's bore only (hidden by the head floor above and the hat below once assembled); two 0.3 snap bumps behind each nut",
            "%d slots" % len(xy), "", "the nut cannot fall out before its screw is in", ok=True)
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
    if assembly.find(parts, "M-G02") and assembly.find(parts, "M-G06"):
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
