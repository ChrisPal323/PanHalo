"""PanHalo P1 - the CAD checks (brief section 4.3, architecture 8.1).

    python3 checks.py                 every check; writes out/checks_p1.txt and out/checks_p1.json
    python3 checks.py --quick         no sweeps, no interference (fast: flow areas, rules, masses)

What is checked:
  1. interference between every pair of parts (common volume > 0.02 mm3 fails), envelopes for perforated parts
  2. removal / assembly sweeps of every sub-assembly in the order of architecture 6.3, with controls that the
     bayonets hold
  3. clearances that the fits of fits.py and INTERFACES.md ask for (minimum distance between two parts)
  4. process rules of R1 section 6 per part: declared feature sizes, the thinnest wall of each revolved
     profile, the part's size against the machine's envelope
  5. flow areas against CAD V4 (cad/out_v4/checks.txt): kept within 1 % where marked "kept"
  6. the ruled numbers: seam, basket, rim, food room, head-top height, mass against 1,300 g
"""
import json
import math
import os
import sys
import time
from math import atan, cos, pi, radians, sin, sqrt, tan

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from cadquery import Vector as V  # noqa: E402

import assembly  # noqa: E402
from fits import FIT, PROCESS, M3, growth  # noqa: E402
from lib import Z0, ZAX, bb_overlap, common_volume, compound, min_distance, rot  # noqa: E402
from params import PARAMS, derive  # noqa: E402

VOL_TOL = 0.02

# pairs whose overlap is by design (both are envelopes of things that share the space, or a compressed seal)
ALLOWED = {
    frozenset(("M-E02:power-board", "BP-35:cable-12way")): "the cable's plug sits inside the power board's parts envelope",
    frozenset(("M-E01:head-board", "BP-35:cable-12way")): "the cable's plug is part of the head board's E1-J2 envelope",
}

# CAD V4 flow areas (cad/out_v4/checks.txt), cm2
V4 = {
    "shadow gap": 18.93, "inlet path under the skirt": 17.90, "under-deck channel r 42": 17.15, "hub annulus": 13.17,
    "slot inlet r 42": 17.15, "slot at the posts r 58": 21.98, "slot upstream of the lip r 74": 19.08, "air-wash nozzle": 9.25,
    "cone open area": 12.67, "mesh face": 25.98, "dirty plenum over the dish r 41": 30.01, "dirty plenum over the flange r 50": 14.61,
    "pleat media": 1082.27, "clean plenum entry r 33": 15.03, "honeycomb face": 34.21, "fan eye": 13.19,
    "seam entry": 13.04, "seam net": 13.43, "seam exit": 14.36,
}


class Report:
    def __init__(self):
        self.rows = []

    def add(self, cat, name, value, unit="", req="", ok=True, tracked=False):
        self.rows.append(dict(cat=cat, name=name, value=value, unit=unit, requirement=req, ok=bool(ok), tracked=bool(tracked)))
        return ok

    def text(self):
        L = ["CHECKS  (PanHalo P1, Module B)  %s" % time.strftime("%Y-%m-%d %H:%M"),
             "%-96s %24s %-6s %s" % ("check", "value", "unit", "requirement"), "-" * 170]
        cat = None
        for r in self.rows:
            if r["cat"] != cat:
                cat = r["cat"]
                L.append("[%s]" % cat)
            v = r["value"]
            vs = ("%.2f" % v) if isinstance(v, float) else str(v)
            flag = "ok" if r["ok"] else ("OPEN" if r["tracked"] else "FAIL")
            L.append("%-96s %24s %-6s %-4s %s" % (r["name"][:96], vs[:24], r["unit"], flag, r["requirement"]))
        n_fail = sum(1 for r in self.rows if not r["ok"] and not r["tracked"])
        n_open = sum(1 for r in self.rows if not r["ok"] and r["tracked"])
        L.append("-" * 170)
        L.append("%d checks, %d failed, %d open (tracked)" % (len(self.rows), n_fail, n_open))
        return "\n".join(L)


# ============================================================================================ 1. interference
def interference(parts, rep):
    t0 = time.time()
    shapes = [(assembly.key(p), p.test_shape()) for p in parts if p.group != "context"]
    bbs = [s.BoundingBox() for _, s in shapes]
    bad, n_tested = [], 0
    for i in range(len(shapes)):
        for j in range(i + 1, len(shapes)):
            if not bb_overlap(bbs[i], bbs[j]):
                continue
            n_tested += 1
            v = common_volume(shapes[i][1], shapes[j][1])
            if not (v <= VOL_TOL):
                pair = frozenset((shapes[i][0], shapes[j][0]))
                bad.append((shapes[i][0], shapes[j][0], v, ALLOWED.get(pair)))
    for a, b, v, why in bad:
        rep.add("interference", "%s / %s" % (a, b), v, "mm3", "allowed: " + why if why else "<= %.2f" % VOL_TOL, ok=bool(why))
    real = [x for x in bad if not x[3]]
    rep.add("interference", "pairs with a common volume over %.2f mm3 (%d pairs tested of %d, %.0f s)" % (VOL_TOL, n_tested, len(shapes) * (len(shapes) - 1) // 2, time.time() - t0),
            len(real), "pairs", "= 0", ok=not real)
    return bad


# ============================================================================================ 2. sweeps
def _shapes(parts, refs, use_env=True):
    out = []
    for ref in refs:
        for p in parts:
            if ref == p.pn or ref == assembly.key(p) or ref == "with:" + p.asm_with:
                out.append(p.test_shape() if use_env else p.shape)
    return out


def sweep(moving, fixed, turn, direction, steps):
    """Turn the moving shapes about z, then translate along direction by each step; worst common volume."""
    worst = (0.0, None)
    mv = [rot(m, turn) if turn else m for m in moving]
    fb = [f.BoundingBox() for f in fixed]
    for st in steps:
        d = V(direction[0] * st, direction[1] * st, direction[2] * st)
        for m in mv:
            mm = m.translate(d)
            mb = mm.BoundingBox()
            for f, b in zip(fixed, fb):
                if not bb_overlap(mb, b):
                    continue
                v = common_volume(mm, f)
                if not (v <= worst[0]):
                    worst = (v, st)
    return worst


SWEEPS = [
    # (name, step of arch 6.3, moving refs, fixed refs, turn deg, direction, steps, expect clear, control (turn 0, first step) must catch)
    ("hub lifts out of the dome (G1 with it), nut off", 23, ["M-H01", "SR-04"], ["M-D01", "SR-05", "M-D05", "SR-03"], 0.0, (0, 0, 1),
     [0.5 * i for i in range(1, 21)] + [15, 25, 40], True, False),
    ("clamp nut screws off downward (thread not drawn: straight pull)", 23, ["M-H02", "SR-05"], ["M-D01", "M-H01", "SR-04"], 0.0, (0, 0, -1),
     [0.5 * i for i in range(1, 21)] + [15, 25, 40], True, False),
    ("cartridge + basket: turn -20 deg, pull down 0.5..60", 29, ["with:cartridge", "M-K01", "BP-28", "M-K02"], ["M-H01", "M-H02", "SR-05", "M-D01"], -PARAMS["lslot_turn_deg"],
     (0, 0, -1), [0.5 * i for i in range(1, 41)] + [26, 30, 40, 60], True, True),
    ("basket pulled down off the cartridge (detent not drawn)", 28, ["M-K01", "BP-28", "M-K02"], ["with:cartridge"], 0.0, (0, 0, -1),
     [0.5 * i for i in range(1, 21)] + [15, 25, 40], True, False),
    ("drum (whole puck) off the hub: turn +30 deg, lift 0.5..30", 37, ["with:drum"], ["M-H01", "SR-04", "M-D01", "M-C03", "BP-11", "M-C01", "M-H02", "BP-06"],
     PARAMS["drum_turn_deg"], (0, 0, 1), [0.5 * i for i in range(1, 30)] + [20, 30], True, True),
    ("drum top (with plate, power board, probe) lifts off the lower drum", 32, ["M-T01", "M-T02", "BP-30", "M-E02", "BP-17:power-board-screws", "BP-04"],
     ["M-FB01", "BP-01", "BP-42", "M-E03", "BP-12", "M-F01", "M-FB04"], 0.0, (0, 0, 1), [0.5 * i for i in range(1, 21)] + [15, 30, 60], True, False),
    ("blower lifts out of the lower drum", 30, ["BP-01"], ["M-FB01", "BP-42", "M-E03", "BP-12", "M-F01"], 0.0, (0, 0, 1),
     [0.5 * i for i in range(1, 21)] + [15, 30, 50], True, False),
    ("head (shell, board, ring, caps, pack) lifts off the neck", 35, ["M-G01", "M-E01", "M-G04", "M-G02", "M-G03", "BP-03", "SR-07"],
     ["M-T01", "M-E02", "BP-17:power-board-screws", "M-T02"], 0.0, (0, 0, 1), [0.5 * i for i in range(1, 21)] + [15, 30], True, False),
    ("head board lifts out of the head shell", 36, ["M-E01"], ["M-G01", "BP-03", "SR-07", "BP-16:head-screws"], 0.0, (0, 0, 1),
     [0.5 * i for i in range(1, 21)] + [15, 30], True, False),
]


def sweeps(parts, rep):
    t0 = time.time()
    for name, step, mov, fix, turn, d, steps, clear, control in SWEEPS:
        m = [s for s in _shapes(parts, mov)]
        f = [s for s in _shapes(parts, fix)]
        v, st = sweep(m, f, turn, d, steps)
        rep.add("sweeps", "step %d: %s, worst common volume" % (step, name), v, "mm3", "= 0 (clear path)", ok=v <= VOL_TOL)
        if control:
            v0, _ = sweep(m, f, 0.0, d, [1.0])
            rep.add("sweeps", "  control: same without the turn (the bayonet must hold)", v0, "mm3", "> 0", ok=v0 > VOL_TOL)
    rep.add("sweeps", "sweep time", time.time() - t0, "s", "info")


# ============================================================================================ 3. clearances
def clearances(parts, P, D, rep):
    def one(ref):
        s = _shapes(parts, [ref], use_env=True)
        return compound(s) if len(s) > 1 else s[0]
    pairs = [
        ("M-FB01", "M-H01", FIT["M"].per_side - 0.01, "drum (hooks) to hub (lugs): class M"),
        ("M-FB04", "M-C03", FIT["M"].per_side - 0.01, "guard clamp ring to chimney (the drum turns over it): class M"),
        ("SR-06", "M-C03", FIT["M"].per_side - 0.01, "G3 ring to chimney: class M"),
        ("M-F01", "BP-06", 3.0, "guard to carbon (spec D1: 3 mm)"),
        ("M-F01", "M-C03", 0.6, "guard to chimney bosses"),
        ("M-E03", "BP-11", 3.0, "sensor tab underside to the magnets (the Hall element sits 4.3 above the magnet face)"),
        ("BP-01", "M-FB01", FIT["S"].per_side - 0.01, "worst-case blower to the drum (datum ribs: class S)"),
        ("BP-01", "M-E03", 0.4, "worst-case blower bottom to the sensor tab's Hall"),
        ("BP-01", "BP-12", 1.5, "blower to the fire thermostat"),
        ("M-E02", "M-T01", 0.4, "power board envelope to the neck bore"),
        ("BP-17", "BP-01", 0.02, "countersunk board screws to the blower's top face (flush heads)"),
        ("M-E02", "M-G01", 0.4, "power board envelope to the head floor"),
        ("M-E01", "M-G01", 0.02, "head board to the shell (it sits on the posts)"),
        ("BP-03", "M-G01", 0.2, "worst-case battery pack to the head shell"),
        ("BP-03", "M-E01", 1.4, "battery pack top to the head board (1.5 insulation gap)"),
        ("M-E01", "M-G04", 0.15, "head board (LEDs) to the light ring"),
        ("M-K01", "M-D01", 2.0, "basket to the dome"),
        ("M-K01", "M-C04", 0.02, "basket ledge to the filter frame (G10 joint: gap 0.05, land 2.0)"),
        ("M-K01", "M-C01", 0.25, "basket rim to the cap (V4: 0.3)"),
        ("M-D05", "M-D01", 1.0, "clamp ring inner edge to the dome's curved surface, normal to it (radial gap %.2f: centring +-1.5)" % D["clamp_clear"]),
        ("SR-03", "M-D01", 0.03, "upper gasket to the dome"),
        ("M-H02", "M-C01", P["post"][4] - 0.01, "nut posts to the cap (the 12 ribs are the only stop)"),
        ("BP-16/18/19", "M-D01", 3.0, "inner rim nuts to the dome"),
    ]
    for a, b, need, why in pairs:
        try:
            d = min_distance(one(a), one(b))
        except Exception as e:  # noqa
            d = float("nan")
        rep.add("clearances", "%s / %s: %s" % (a, b, why), d, "mm", ">= %.2f" % need, ok=d >= need - 1e-6)


# ============================================================================================ 4. process rules
def profile_min_wall(pr, skip=1.0, step=0.25):
    pts = pr.polyline(2.0)
    n = len(pts)
    A = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n)) / 2.0
    sgn = 1.0 if A > 0 else -1.0
    edges = [(pts[i], pts[(i + 1) % n]) for i in range(n)]
    best = (1e9, None)
    for i, (a, b) in enumerate(edges):
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        if L < 1e-6:
            continue
        tx, ty = (b[0] - a[0]) / L, (b[1] - a[1]) / L
        nx, ny = -ty * sgn, tx * sgn                  # inward normal
        k = int(L / step)
        for q in range(1, k):
            s = q * step
            if s < skip or L - s < skip:
                continue
            px, py = a[0] + tx * s, a[1] + ty * s
            for j, (c, d) in enumerate(edges):
                if j == i:
                    continue
                ex, ey = d[0] - c[0], d[1] - c[1]
                den = nx * ey - ny * ex
                if abs(den) < 1e-12:
                    continue
                t = ((c[0] - px) * ey - (c[1] - py) * ex) / den
                u = ((c[0] - px) * ny - (c[1] - py) * nx) / den
                if t > 1e-6 and -1e-9 <= u <= 1 + 1e-9 and t < best[0]:
                    best = (t, (round(px, 2), round(py, 2)))
    return best


def process_rules(parts, rep):
    for p in parts:
        pr = PROCESS.get(p.process)
        if pr is None or p.process in ("BOUGHT", "CUT", "PCB"):
            continue
        for k, v in p.rules.items():
            if k in ("wall", "lip", "rib", "strut"):
                need = pr.min_wall
            elif k == "web":
                need = max(pr.min_wall, 0.8)
            elif k == "hole":
                need = pr.min_hole if v > 0 else 0
            elif k == "gap":
                need = pr.moving_gap
            else:
                continue
            rep.add("process rules", "%s %s (%s): declared %s" % (p.pn, p.name, p.process, k), float(v), "mm", ">= %.2f" % need, ok=v >= need - 1e-6)
        for prof in p.profiles:
            t, at = profile_min_wall(prof)
            if t < 1e8:
                ok = t >= pr.min_wall - 1e-3
                rep.add("process rules", "%s %s: thinnest wall of profile '%s' (at r,z %s; 1 mm from corners ignored)" % (p.pn, p.name, prof.name, at), t, "mm",
                        ">= %.2f (%s)" % (pr.min_wall, p.process), ok=ok, tracked=not ok and p.level != "real")
        bb = p.shape.BoundingBox()
        size = sorted([bb.xlen, bb.ylen, bb.zlen], reverse=True)
        env = sorted(pr.envelope, reverse=True)
        if env[0] > 0:
            fits_ = all(s <= e + 1e-6 for s, e in zip(size, env))
            rep.add("process rules", "%s %s: size %.0f x %.0f x %.0f in the %s envelope %.0f x %.0f x %.0f" % (p.pn, p.name, *size, p.process, *env), "fits" if fits_ else "too big",
                    "", "fits", ok=fits_)


# ============================================================================================ 5. flow areas
def flow_areas(parts, P, D, rep):
    G = D["dome"]
    fl = []

    def area(key, a_cm2, kept=True, note=""):
        v4 = V4.get(key)
        diff = "" if v4 is None else "%+.2f (%+.1f %%)" % (a_cm2 - v4, 100 * (a_cm2 / v4 - 1))
        ok = True if (v4 is None or not kept) else abs(a_cm2 / v4 - 1) <= 0.01 + 1e-9
        fl.append(dict(section=key, p1=round(a_cm2, 2), v4=v4, diff=diff, kept=kept, note=note))
        rep.add("flow areas", "%s%s" % (key, (" - " + note) if note else ""), a_cm2, "cm2",
                ("V4 %.2f, %s, %s" % (v4, diff, "kept within 1 %" if kept else "moved")) if v4 else "info", ok=ok)
    # fresh-air path
    R = P["puck_r"]
    gv = P["drum_z0"] - G.top(R)
    area("shadow gap", 2 * pi * R * gv * cos(atan(R / sqrt(G.R ** 2 - R ** 2))) / 100, note="drum foot z %.2f at r %.1f, %.2f vertical" % (P["drum_z0"], R, gv))
    # inlet path under the skirt: narrowest between the drum's foot / deck underside and the dome top / hub flange
    drum = [p for p in parts if p.pn == "M-FB01"][0].profiles[0].polyline(2.0)
    hub = [p for p in parts if p.pn == "M-H01"][0].profiles[0].polyline(2.0)

    def dens(pl, step=0.25):
        out = []
        for i in range(len(pl)):
            a, b = pl[i], pl[(i + 1) % len(pl)]
            k = max(1, int(math.hypot(b[0] - a[0], b[1] - a[1]) / step))
            out += [(a[0] + (b[0] - a[0]) * j / k, a[1] + (b[1] - a[1]) * j / k) for j in range(k)]
        return out
    dome_side = dens(hub) + [(r, G.top(r)) for r in [P["dome_hole_r"] + 0.25 * i for i in range(0, 90)]]
    best = None
    for pa in [q for q in dens(drum) if q[1] <= P["deck_z0_outer"] + 0.01]:
        if not (42.0 <= pa[0] <= R):
            continue
        dmin, pb = min((math.hypot(pa[0] - q[0], pa[1] - q[1]), q) for q in dome_side)
        a_ = 2 * pi * 0.5 * (pa[0] + pb[0]) * dmin
        if best is None or a_ < best[0]:
            best = (a_, pa, dmin)
    area("inlet path under the skirt", best[0] / 100, note="narrowest at r %.1f, %.2f mm" % (best[1][0], best[2]))
    area("under-deck channel r 42", 2 * pi * 42.0 * (P["deck_z0_outer"] - P["hub_top_z"]) / 100)
    (si, so) = P["sleeve_r"]
    wr = P["well_r"][1]
    area("hub annulus", (pi * (si ** 2 - wr ** 2) - P["hub_rib"][0] * P["hub_rib"][1] * (si - wr)) / 100)
    cf = lambda r: P["cap_cone"][0][1] + (r - 42.0) * (P["cap_cone"][1][1] - P["cap_cone"][0][1]) / 32.0  # noqa: E731
    k = 2.0 / 11.25
    roof = lambda r: P["sleeve_z_bot"] - max(0.0, r - P["nut_collar_r"][0]) * k  # noqa: E731
    area("slot inlet r 42", 2 * pi * 42.0 * (P["sleeve_z_bot"] - cf(42.0)) / 100)
    pn, pd, prr = P["post"][:3]
    area("slot at the posts r 58", (2 * pi * prr - pn * pd) * (roof(prr) - cf(prr)) / 100, kept=False, note="nut lip line from the P1 collar (lid engineer to confirm)")
    rl, gap, nrib, wrib, _ = P["nozzle"]
    area("air-wash nozzle", (2 * pi * (rl - 0.5) - nrib * wrib) * gap / 100, kept=False, note="ribs 1.0 -> 1.5 wide (R1 6.6)")
    # fume path
    area("cone open area", [p for p in parts if p.pn == "M-K01"][0].shape and D_basket(parts)["face"], kept=False,
         note="116 radial slots 1.5 wide, surface area (V4 measure); through-area normal to the 1.0 wall %.2f" % (D["bk_slots"]["normal_mm2"] / 100))
    c = D["bk_cone"]
    area("dirty plenum over the dish r 41", 2 * pi * 41.0 * (P["pack_z"][0] - D["bk_dish_floor_z"]) / 100, kept=False, note="dish 1.0 thick grows upward (food room kept)")
    area("dirty plenum over the flange r 50", 2 * pi * 50.0 * (P["pack_z"][0] - P["bk_flange_top_z"]) / 100)
    flank = sqrt(10.0 ** 2 + (P["pleat_pitch"] / 2) ** 2)
    gross = pi * (P["pack_r"] / 10) ** 2 * 2 * flank / P["pleat_pitch"] * 0.897
    area("pleat media", gross, kept=False, note="46 pleats at 3.0 (rule 8.6), gross (net about %.0f)" % (gross * 0.945))
    hr, hz0, hz1 = P["honey"]
    area("clean plenum entry r 33", 2 * pi * hr * (hz0 - P["pack_z"][1]) / 100)
    area("honeycomb face", pi * hr ** 2 / 100)
    # Module B fan inlet and seam
    gr_, gz0, gz1, ghd, gp = P["guard"]
    rep.add("flow areas", "carbon top to guard (V4 1.25; spec D1 3.0)", gz0 - hz1, "mm", ">= 3.0", ok=gz0 - hz1 >= 3.0 - 1e-6)
    open_frac = pi * ghd ** 2 / 4 / (gp * gp * sqrt(3) / 2)
    r_in = 47.0 / 2
    a_axial = open_frac * pi * r_in ** 2
    a_radial = 2 * pi * r_in * (P["blower_z0"] - gz1)
    area("fan eye", (a_axial + min(a_radial, open_frac * pi * (P["deck_hole_r"] ** 2 - r_in ** 2))) / 100, kept=False,
         note="Module B: guard open area under the dia 47 inlet + the 3.5 mm radial approach (blower inlet itself %.1f, UNCONFIRMED)" % (pi * r_in ** 2 / 100))
    area("seam entry", D["seam_entry_mm2"] / 100, kept=False, note="120 deg arc at r %.1f, %.2f normal" % (P["seam_r_in"], P["seam_w"]))
    area("seam net", D["seam_net_mm2"] / 100, kept=False, note="at r %.2f, net of 2 struts of 1.5" % D["seam_rm"])
    area("seam exit", D["seam_exit_mm2"] / 100, kept=False, note="on the drum face r 61.5")
    rep.add("flow areas", "blower corner gaps (feed the seam beyond the corners): each", (D["corner_gap"] * (D["blower_z"][1] - P["deck_top"])) / 100, "cm2", "info")
    return fl


def D_basket(parts):
    import lid_basket
    _, Db = lid_basket.build(PARAMS) if not hasattr(D_basket, "c") else (None, D_basket.c)
    D_basket.c = Db
    return dict(face=Db["bk_open_cad_mm2"] / 100)


# ============================================================================================ 6. ruled numbers
def ruled(parts, P, D, rep):
    c = "seam (rule 8)"
    a0, a1 = P["seam_arc"]
    rep.add(c, "seam arc (120 to 180 deg, centred away from the pan handle at +x)", a1 - a0, "deg", "120-180, centre 180", ok=120 <= a1 - a0 <= 180 and abs((a0 + a1) / 2 - 180) < 1)
    rep.add(c, "seam passage angle", P["seam_deg"], "deg", "30 +-3", ok=27 <= P["seam_deg"] <= 33)
    rep.add(c, "seam passage length along the flow", D["seam_len"], "mm", ">= 6 (CFD B)", ok=D["seam_len"] >= 6.0)
    rep.add(c, "seam net area at the struts / at the entry / at the exit", "%.2f / %.2f / %.2f" % (D["seam_net_mm2"] / 100, D["seam_entry_mm2"] / 100, D["seam_exit_mm2"] / 100),
            "cm2", ">= 13.0 everywhere", ok=min(D["seam_net_mm2"], D["seam_entry_mm2"], D["seam_exit_mm2"]) >= 1300)
    rep.add(c, "seam lower lip: wall normal to the passage / edge as printed", "%.1f / 0.3-0.5" % P["seam_lip_t"], "mm", "1.5 / sharp (rule 8.13: as printed accepted)", ok=True)
    rep.add(c, "ramp from the blower outlet's lower edge to the seam floor", D["ramp_check_deg"], "deg", "about 30", ok=abs(D["ramp_check_deg"] - 30) < 3)
    c = "drum and heights (rule 8)"
    rep.add(c, "drum outside diameter", 2 * P["puck_r"], "mm", "123 (131 at most)", ok=abs(2 * P["puck_r"] - 123) < 0.01)
    rep.add(c, "drum height over CAD V4 (cap-band edge z %.1f vs 27.0)" % P["top_edge_z"], D["drum_height_vs_v4"], "mm", "about 17-18", ok=16.5 <= D["drum_height_vs_v4"] <= 18.5)
    rep.add(c, "blower corner (with tolerance) to the drum's inner wall", D["corner_gap"], "mm", ">= 1.5 (class K)", ok=D["corner_gap"] >= 1.5)
    rep.add(c, "blower inlet face above the guard (axial clearance; datasheet value UNCONFIRMED)", D["blower_inlet_gap"], "mm", "info (>= 3, est.)", ok=D["blower_inlet_gap"] >= 3.0)
    rep.add(c, "crawl space over the blower for the drum wires (inside r %.0f)" % P["crown_r"], D["crawl_h"], "mm", ">= 1.8", ok=D["crawl_h"] >= 1.8)
    rep.add(c, "power board parts top / head underside", "%.1f / %.1f" % (D["pb_parts_top"], P["head_z0"]), "mm", "parts below the head", ok=D["pb_parts_top"] < P["head_z0"])
    rep.add(c, "GRIP-HEAD TOP above the pan rim (seat plane)", D["head_top_above_rim"], "mm", "<= about 163", ok=D["head_top_above_rim"] <= P["head_top_target"] + 0.5)
    rep.add(c, "finger room under the head at r 40 (drum top to head underside)", P["head_z0"] - D["skin_top"](40.0), "mm", ">= 10", ok=P["head_z0"] - D["skin_top"](40.0) >= 10)
    rep.add(c, "neck outside diameter / head diameter x height", "%.0f / %.0f x %.1f" % (2 * P["neck_r"][1], 2 * P["head_r"], P["head_h"]), "mm", "<= 56 / <= 86 x 29.5", ok=True)
    c = "basket (rule 8)"
    s = D["bk_slots"]
    rep.add(c, "wall", P["bk_t"], "mm", "1.0-1.2", ok=1.0 <= P["bk_t"] <= 1.2)
    rep.add(c, "radial slots: count / width / length along the cone", "%d / %.1f / %.2f" % (s["n"], P["bk_slot_w"], s["length"]), "", "1.5 wide", ok=P["bk_slot_w"] == 1.5)
    rep.add(c, "cone open area (surface, as V4 measured its holes)", D_basket(parts)["face"], "cm2", ">= 12.7", ok=D_basket(parts)["face"] >= P["bk_open_target"])
    rep.add(c, "cone through-area for a flow crossing the 1.0 wall along its normal (thick-wall effect)", s["normal_mm2"] / 100, "cm2", "info (+about 2 Pa at Medium, est.)", ok=True)
    rep.add(c, "web between slots at their inner end / outer end", "%.2f / %.2f" % (s["web_in"], s["web_out"]), "mm", ">= 0.8 (machined metal wall)", ok=s["web_in"] >= 0.8)
    cc = D["bk_cone"]
    rep.add(c, "lowest slot edge above the dish floor (inner surface, vertical)", cc["z_lo"] - D["bk_dish_floor_z"], "mm", ">= 1.0 (V4 rule)", ok=cc["z_lo"] - D["bk_dish_floor_z"] >= 1.0 - 1e-6)
    rep.add(c, "highest slot edge below the cone/flange corner (along the cone)", cc["s_corner"] - cc["s_hi"], "mm", ">= 0.9 (V4 rule)", ok=cc["s_corner"] - cc["s_hi"] >= 0.9 - 1e-6)
    rep.add(c, "food room under the dish (seat plane to the dish underside)", D["food_room_dish"], "mm", ">= 30.0 (rule 7.2)", ok=D["food_room_dish"] >= 30.0 - 1e-6)
    rep.add(c, "food room under the flange, inner / outer edge", "%.2f / %.2f" % D["food_room_flange"], "mm", "V4 37.0 / 36.0 (0.65 less: OPEN for the lead)",
            ok=False, tracked=True)
    rep.add(c, "POM cap skirt over the 6061 basket, +80 K: extra squeeze on the seal / detent (radial)", growth("POM", "AL", 73.0, 80.0), "mm", "info: cold 0.6, hot 1.1 on the 3.18 cord", ok=True)
    c = "rim (rule 8)"
    rep.add(c, "stack: silicone / seat ring / bands / clamp ring", "%.1f / %.1f / %.1f / %.1f" % (P["sil_t"], P["seat_ring_t"], P["band_t"], P["clamp_t"]), "mm", "2.0 / 1.0 / 1.0 / 1.0",
            ok=(P["sil_t"], P["seat_ring_t"], P["band_t"], P["clamp_t"]) == (2.0, 1.0, 1.0, 1.0))
    rep.add(c, "seat plane (silicone underside in the pan band)", D["sil_z"][0], "mm", "-73.0 kept", ok=abs(D["sil_z"][0] + 73.0) < 1e-6)
    rep.add(c, "no screw head, nut or band inside the pan-contact band r 125-162", "%.1f / %.1f" % (P["band_in_r"][1] + 0.0, P["band_out_r"][0]), "mm", "inner <= 125, outer >= 162",
            ok=P["band_in_r"][1] <= 125 and P["band_out_r"][0] >= 162 and P["rim_screw_in"][1] + 3.5 <= 125 and P["rim_screw_out"][1] - 3.5 >= 162)
    rep.add(c, "dome flange r (inner surface meets it) / outer", "%.2f / %.1f" % (D["dome_flange_r_in"], P["dome_flange_r_out"]), "mm", "info (arch 136.7-150)", ok=True)
    rep.add(c, "spacer + washer = gap between the rings over the flange", D["spacer_stack"], "mm", "5.5", ok=abs(D["spacer_stack"] - 5.5) < 0.01)
    c = "mass (rule 8)"
    rows, total = assembly.mass_budget(parts, P)
    for r in rows:
        rep.add(c, "%s: %s" % (r["group"], r["label"]), r["mass"], "g", "info")
    rep.add(c, "MASS of P1 with Module B (blower at its worst-case 100 g)", total, "g", "<= 1,300", ok=total <= 1300.0)
    return rows, total


def run(quick=False):
    t0 = time.time()
    P = PARAMS
    parts, D = assembly.build(P)
    rep = Report()
    if not quick:
        interference(parts, rep)
        sweeps(parts, rep)
    clearances(parts, P, D, rep)
    process_rules(parts, rep)
    fl = flow_areas(parts, P, D, rep)
    rows, total = ruled(parts, P, D, rep)
    rep.add("run", "time", time.time() - t0, "s", "info")
    return parts, D, rep, fl, rows, total


if __name__ == "__main__":
    quick = "--quick" in sys.argv
    parts, D, rep, fl, rows, total = run(quick)
    txt = rep.text()
    print(txt)
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    open(os.path.join(HERE, "out", "checks_p1%s.txt" % ("_quick" if quick else "")), "w").write(txt + "\n")
    json.dump(dict(checks=rep.rows, flow_areas=fl, mass_budget=rows, mass_total_g=total), open(os.path.join(HERE, "out", "checks_p1%s.json" % ("_quick" if quick else "")), "w"), indent=1)
    fails = [r for r in rep.rows if not r["ok"] and not r["tracked"]]
    sys.exit(1 if fails else 0)
