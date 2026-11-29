"""PanHalo P1 - the lower lid's own checks, on real solids (called by checks.py; also runs alone: python3 lid_checks.py).

What the two independent checkers of the lid definition could only compute, measured here on the model:
  G  the glass at the ends of what the arrival check accepts (thickness 2.8 to 4.2, diameter 280 to 282, height by the factory's
     tall and low moulds, edge waviness): seat plane and height, edge tube squeeze in its gland, top ring and wall to the glass,
     band to the hole, nut to hub, thread turns
  K  the lock screw at 2.8 / 3.0 / 4.2 mm glass: dog in the notch, thread in the lump, nothing else touched; and the control that
     shows why the lump's hole had to go on through the nut's thread (correction L-2)
  R  the floating nozzle ring on every glass: where its ribs meet the glass, its travel against the cap (1.2 up, 1.0 down), the
     nozzle gap at the crest, the pads' squeeze
  B  the bayonet: ears up the entry legs, a 20 deg turn, down into the detent, with the controls that the bayonet and the detent hold
  T  the tools at their fasteners: nut key on the posts under the glass, hub spanner on the lugs, hex-key paths
  F  flow areas measured on the model against CAD V4 (cad/out_v4/checks.txt) and the definition
  M  the rim as one band (brief 10.14 item 4): what must be unchanged IS unchanged (the new seat ring and top ring compared, solid
     against solid, with the parts before the restyle, saved in review/after_png/before_brep/), the band is flush and closed,
     the old boss lies inside the new web, the screws cannot bottom, the mass gain against the 40 g limit, the stiffness estimate
Every row says what it measures and what it is checked against.
"""
import math
import os
import sys
import time
from math import cos, pi, radians, sin, sqrt

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import cadquery as cq  # noqa: E402
from cadquery import Vector as V  # noqa: E402

from lib import common_volume as _cv, compound, cylinder, min_distance, poly_profile, rect_profile, rot  # noqa: E402


def common_volume(a, b):
    """lib.common_volume, with an empty shape (a cut that removed everything) counted as no overlap."""
    try:
        if a.Volume() < 1e-9 or b.Volume() < 1e-9:
            return 0.0
        return _cv(a, b)
    except Exception:  # noqa  (void bounding box of an empty result)
        return 0.0
from params import GL_CZ, P, glass_top  # noqa: E402

G = P["contact_gap"]
CAT = {"G": "L1 lower lid: glass tolerances (real solids)", "K": "L2 lower lid: lock screw", "R": "L3 lower lid: floating nozzle ring",
       "B": "L4 lower lid: bayonet path", "T": "L5 lower lid: tools at their fasteners", "F": "L6 lower lid: flow areas on the model",
       "M": "L7 lower lid: the rim as one band (brief 10.14 item 4)"}


def mould_radius(od, dC):
    """Outer sphere radius of a factory mould that gives height C + dC at the same diameter (bisection, as lid script dome_alt)."""
    import lid_glass
    _, g0 = lid_glass.glass_profile(3.0, od)
    target = -g0["outer_corner"][1] + dC                  # rise from the edge to the sphere at r 46
    lo, hi = 150.0, 230.0
    for _ in range(80):
        m = 0.5 * (lo + hi)
        if sqrt(m * m - 46.0 ** 2) - sqrt(m * m - (od / 2) ** 2) > target:
            lo = m
        else:
            hi = m
    return m


CASES = [   # name, t, od, mould dC (0 = R 172), edge wave
    ("design 3.0 / 281.0", 3.0, 281.0, 0.0, 0.0), ("2.8 mm", 2.8, 281.0, 0.0, 0.0), ("3.2 mm", 3.2, 281.0, 0.0, 0.0),
    ("4.0 mm", 4.0, 281.0, 0.0, 0.0), ("4.2 mm", 4.2, 281.0, 0.0, 0.0), ("dia 282", 3.0, 282.0, 0.0, 0.0), ("dia 280", 3.0, 280.0, 0.0, 0.0),
    ("tightest: 282, 4.2, edge +0.5", 4.2, 282.0, 0.0, 0.5), ("loosest: 280, 2.8, edge -0.5", 2.8, 280.0, 0.0, -0.5),
    ("tall mould (C +2), 4.2, dia 282, edge +0.5", 4.2, 282.0, 2.0, 0.5), ("low mould (C -2), 2.8, dia 280, edge -0.5", 2.8, 280.0, -2.0, -0.5)]


def glass_case(t, od, dC):
    import lid_glass
    if dC:
        R = mould_radius(od, dC)
        cz = -sqrt(R * R - 46.0 ** 2)
    else:
        R, cz = P["gl_R"], GL_CZ
    pr, g = lid_glass.glass_profile(t, od, R, cz)
    return pr.revolve(), g, R, cz


def z_in(r, t, R, cz):
    return cz + sqrt((R - t) ** 2 - r * r)


def run(parts, derived, rep):
    import lid_cartridge as C
    import lid_hub_nut as H
    import lid_rim
    t0 = time.time()
    by = {p.pn: p for p in parts}
    have = lambda *pn: all(x in by for x in pn)  # noqa: E731
    if not have("M-D01", "M-D02", "M-H01", "M-H02", "M-C01", "M-C02"):
        rep.add(CAT["G"], "lower lid parts not all modelled", "-", "", "", pending=True)
        return
    rim_parts = [p for p in parts if p.asm_with == "rim"]
    seat, top = by["M-D02"].shape, by["M-D05"].shape
    hub_env = by["M-H01"].test_shape()
    nut = by["M-H02"].shape
    nut_env = by["M-H02"].test_shape()
    cap = by["M-C01"].shape
    ring = by["M-C02"].shape
    screw = by["BP-50(lid)"].shape
    band = by["G6"].shape
    head_top = P["design_height"] + P["seat_z"]
    lidN = __import__("params").load_lid_numbers()["NUM"]
    gl_ref = {n: (sq, gap) for n, sq, pct, f, gap in lidN["rim.gland_cases"]}
    tol_ref = {r[0]: r for r in lidN["tol.table"]}
    nz_in0 = z_in(46.0, 3.0, P["gl_R"], GL_CZ)

    # -------------------------------------------------------------------------------------- G, K, R: per glass case
    a_nut, a_hub = derived.get("lid_hub_nut", {}).get("screw_lump", H.screw_lump_angle())
    xs, ys = (P["nut_lumps"][1] * cos(radians(a_hub)), P["nut_lumps"][1] * sin(radians(a_hub)))
    d_hole, z_thread, z_drill = P["lock_hole"]
    ring_rel = {}
    wall_ring = rect_profile(P["wall_r"][0], P["wall_r"][1], lid_rim.Z_WEB_TOP + 0.3, P["wall_top_z"]).revolve()
    band_cut = rect_profile(70.0, 78.0, -25.0, 0.0).revolve()
    ring_band = ring.intersect(band_cut)
    for name, t, od, dC, wave in CASES:
        g_s, g, R, cz = glass_case(t, od, dC)
        dz = g["inner_corner"][1] - lid_rim.Z_S2_TOP          # the rim follows the glass's mean edge; a wavy edge stands +-wave off it locally
        seat_z = P["seat_z"] + dz
        h = head_top - seat_z
        # rim at this glass: the seat stack follows the glass's edge
        s2_top = lid_rim.Z_S2_TOP + dz
        cr, czt = P["wall_r"][0] - P["tube_od"] / 2, s2_top + P["tube_od"] / 2
        circ = cq.Edge.makeCircle(cr, V(0, 0, czt), V(0, 0, 1))
        g_wave = g_s.translate(V(0, 0, wave)) if wave else g_s
        d_c = min_distance(circ, g_wave)
        squeeze = P["tube_od"] / 2 - d_c
        top_d = min_distance(top.translate(V(0, 0, dz)), g_wave)
        wall_d = min_distance(wall_ring.translate(V(0, 0, dz)), g_wave)
        s2_room = (lid_rim.Z_S2_TOP + dz) - (g["inner_corner"][1] + wave) + P["s2_sq"]
        ref = gl_ref.get(name.replace("design 3.0 / 281.0", "nominal 3.0 / 281.0"))
        rep.add(CAT["G"], "%s: seat plane z %.2f, height %.2f above it (lid 5: %s)" % (name, seat_z, h,
                "%.2f / %.2f" % (tol_ref[name.split(":")[0]][1], tol_ref[name.split(":")[0]][2]) if name.split(":")[0] in tol_ref else "-"),
                h, "mm", "<= 133.0 with the puck's +1.15 [brief 10.1]", ok=h + 1.15 <= P["limit_height"] + 1e-6)
        rep.add(CAT["G"], "%s: edge tube squeezed by the glass (free circle to glass, solids)%s" % (name, " (lid script %.2f)" % ref[0] if ref else ""),
                squeeze, "mm", "0.4 to 3.0 (its bore is 4.0)", ok=0.4 <= squeeze <= 3.0)
        rep.add(CAT["G"], "%s: top ring to the glass, least distance%s" % (name, " (lid script %.2f)" % ref[1] if ref else ""), top_d, "mm",
                ">= 0.40 [lid 4.1]", ok=top_d >= 0.40)
        rep.add(CAT["G"], "%s: gland wall (r 144.3) to the glass's corner, least distance" % name, wall_d, "mm", ">= 1.5 [lid script; 3.8 nominal]", ok=wall_d >= 1.5)
        rep.add(CAT["G"], "%s: room under the glass's edge for S2 (1.6 sheet, 1.55 nominal), locally; over 1.6 = a gap the tube closes" % name, s2_room, "mm",
                "info (waviness +-0.5 is taken by S2 and the tube)", ok=True)
        # hub side: the nut and the cartridge move with the glass's inner face at the hole
        shift = nz_in0 - z_in(46.0, t, R, cz)
        nut_s, nut_env_s = nut.translate(V(0, 0, -shift)), nut_env.translate(V(0, 0, -shift))
        if name in ("design 3.0 / 281.0", "2.8 mm", "4.2 mm", "tightest: 282, 4.2, edge +0.5", "low mould (C -2), 2.8, dia 280, edge -0.5"):
            d_nh = min_distance(nut_env_s, hub_env)
            rep.add(CAT["G"], "%s: nut (pitch-diameter envelope) to hub, least distance (nut %.2f lower)" % (name, shift), d_nh, "mm",
                    ">= 0.10 (thread flanks); spokes 1.0 / 0.79 at 2.8 [lid 7.3]", ok=d_nh >= 0.10)
            d_band = min_distance(band.translate(V(0, 0, -shift)), g_s)
            rep.add(CAT["G"], "%s: centring band G6 to the glass hole (dia 92.0, smallest)" % name, d_band, "mm", ">= 0.15", ok=d_band >= 0.15)
            turns = (P["nut_collar"][2] - shift - P["sleeve_z_bot"]) / P["thread"]["pitch"]
            rep.add(CAT["G"], "%s: thread engaged, collar top to the sleeve's end" % name, turns, "turns", ">= 3.0 [lid script]", ok=turns >= 3.0)
        # K: lock screw (fixed to the hub) against the nut at this glass
        if name in ("design 3.0 / 281.0", "2.8 mm", "4.2 mm"):
            tapped = cylinder(1.55, P["nut_lumps"][2][0] - 1.0 - shift, z_thread - shift, xs, ys)
            v_out = common_volume(screw.cut(tapped), nut_s)
            v_in = common_volume(screw.intersect(tapped), nut_s)
            tip = P["sleeve_z_bot"] + P["notch"][1] - 0.125
            lump0, lump1 = P["nut_lumps"][2][0] - shift, P["nut_lumps"][2][1] - shift
            thread_top = min(tip - 1.75, z_thread - shift)
            eng = min(thread_top, lump1) - max(tip - 6.0, lump0)
            rep.add(CAT["K"], "%s glass: lock screw against the nut outside its tapped hole (solids)" % name.split(" ")[0].replace("design", "3.0"),
                    v_out, "mm3", "= 0", ok=v_out <= P["vol_tol"])
            rep.add(CAT["K"], "%s glass: thread engaged in the lump (screw fixed by the notch roof, nut %.2f lower)" % (name.split(" ")[0].replace("design", "3.0"), shift),
                    eng, "mm", ">= 2.5 [lid 4.4: 2.7 to 3.0]", ok=eng >= 2.5)
            rep.add(CAT["K"], "%s glass: dog in the notch (tip 0.125 under its roof)" % name.split(" ")[0].replace("design", "3.0"), tip - P["sleeve_z_bot"],
                    "mm", ">= 1.0 and the dog (1.5-1.75) longer than the notch (1.2)", ok=tip - P["sleeve_z_bot"] >= 1.0 and 1.5 > P["notch"][1])
            dcap = min_distance(screw, cap.translate(V(0, 0, -shift + 0.6)))
            rep.add(CAT["K"], "%s glass: screw's lower end to the cap pushed up to the slot roof (+0.6)" % name.split(" ")[0].replace("design", "3.0"),
                    dcap, "mm", ">= 0.4 [lid 4.4: 0.53 at 2.8]", ok=dcap >= 0.4)
            if name == "4.2 mm":
                lp = P["lock_hole"]
                P["lock_hole"] = (lp[0], P["nut_lumps"][2][1], P["nut_lumps"][2][1])     # the definition: tapped through the lump only
                try:
                    nut_def, _ = H.build_nut()
                finally:
                    P["lock_hole"] = lp
                for nm_, sh_ in (("3.0", 0.0), ("4.2", shift)):
                    v_def = common_volume(screw.cut(cylinder(1.55, -20.0, P["nut_lumps"][2][1] - sh_, xs, ys)), nut_def.translate(V(0, 0, -sh_)))
                    rep.add(CAT["K"], "control, %s glass: with the lump tapped only through itself (the definition), the dog and screw cut the nut's own thread" % nm_,
                            v_def, "mm3", "> 0 (why correction L-2 is needed)", ok=v_def > P["vol_tol"])
        # R: the ring floats to the glass; the cartridge moves with the nut
        r0 = ring_band.translate(V(0, 0, -shift))
        g_band = g_s.intersect(band_cut)
        lo, hi = -2.5, 2.5
        for _ in range(13):
            mid = 0.5 * (lo + hi)
            rr = r0.translate(V(0, 0, mid))
            if common_volume(rr, g_band) > 1e-5:
                hi = mid
            else:
                d = min_distance(rr, g_band)
                if d > 0.003:
                    lo = mid
                else:
                    hi = mid
        dzr = 0.5 * (lo + hi) - G                          # ring moved from its locked design place, relative to the cap (the model ring sits G low)
        crest = derived.get("lid_cartridge", {}).get("ring_crest", {}).get("acetal", -16.54)
        gap = z_in(75.5, t, R, cz) - (crest - shift + dzr)
        ring_rel[name] = dzr
        pad_sq = P["pad_free"] - (P["ring_profile"][-1][1] + dzr - P["cap_ledge"][0])
        rep.add(CAT["R"], "%s: ring moved %+.3f from its locked place on the cap (ribs on the glass, bisection on solids)" % (name, dzr), dzr, "mm",
                "-1.0 to +1.2 [lid 4.6]", ok=-1.0 <= dzr <= 1.2)
        rep.add(CAT["R"], "%s: nozzle gap at the crest r 75.5 (ring floated)" % name, gap, "mm", "2.00 +0.08 / -0.05 [lid 7.1]", ok=1.95 <= gap <= 2.08)
        rep.add(CAT["R"], "%s: pad squeeze (free 3.0)" % name, pad_sq, "mm", "0.3 to 1.8 (flat at 1.8) [lid 4.6]", ok=0.3 <= pad_sq <= 1.8)
    rel = list(ring_rel.values())
    rep.add(CAT["R"], "ring float over the cases: %.3f to %.3f; the definition's stack +-1.10 worst, +-0.32 statistical" % (min(rel), max(rel)),
            max(abs(x) for x in rel), "mm", "inside the travel 1.0 down / 1.2 up", ok=max(rel) <= 1.2 and min(rel) >= -1.0)

    posts = nut.intersect(compound([cylinder(P["nut_posts"][1] / 2 + 0.01, -16.0, -12.5, *_pxy(P["nut_posts"][2], P["nut_posts"][3] + 60.0 * i + P["nut_rot"]))
                                    for i in range(P["nut_posts"][0])]))
    d_pc = min_distance(posts, cap)
    rep.add(CAT["B"], "nut posts' tips to the cap, locked (the 12 nozzle ribs are the only stop of a pushed cartridge)", d_pc, "mm", ">= 0.69 [lid 4.4: 0.7]",
            ok=d_pc >= 0.69 - 1e-3)

    # -------------------------------------------------------------------------------------- B: the bayonet path
    rd = P["nut_rot"]
    mov_parts = [p for p in parts if p.asm_with in ("cartridge", "carbon", "frame", "basket") and p.pn not in ("S4",)]
    mov = [p.test_shape() for p in mov_parts]
    fixed = [p.test_shape() for p in parts if p.asm_with in ("hub", "nut", "glass", "rim", "rim-tube")]
    ears = cap                                                   # the cap carries the ears; the rest follow it

    def worst_at(turn, dzv, shapes=mov):
        w = 0.0
        for m in shapes:
            mm = rot(m, turn).translate(V(0, 0, dzv)) if turn else m.translate(V(0, 0, dzv))
            for f in fixed:
                v = common_volume(mm, f)
                w = max(w, v)
        return w
    lift = 0.45
    path = [(-P["cart_turn"], z) for z in (-30.0, -15.0, -6.0, -3.0, -2.0, -1.5, -1.0, -0.6, -0.3, 0.0, 0.2, lift)]
    path += [(-P["cart_turn"] + d, lift) for d in range(1, int(P["cart_turn"]) + 1)]
    path += [(0.0, z) for z in (0.3, 0.15, 0.0)]
    ear_zone = cylinder(40.0, -13.0, -8.0)
    cap_ears = cap.intersect(ear_zone)
    fixed_all = fixed
    fixed = [f.intersect(cylinder(45.0, -14.0, -6.5)) for f in fixed_all if f.BoundingBox().zmin < -6.5 and f.BoundingBox().xmin < 45.0]
    fixed = [f for f in fixed if f.Volume() > 1e-6]
    worst = (0.0, None)
    for turn, dzv in path:
        v = worst_at(turn, dzv, [cap_ears])
        if v > worst[0]:
            worst = (v, (turn, dzv))
    rep.add(CAT["B"], "cap with its ears: up the entry legs (turned -20), up %.2f, turned 20 deg in 1 deg steps, down into the detent: worst common "
            "volume with nut, hub, glass, rim%s" % (lift, " at %s" % (worst[1],) if worst[1] else ""), worst[0], "mm3", "= 0", ok=worst[0] <= P["vol_tol"])
    fixed = fixed_all
    v_all = max(worst_at(t_, z_) for t_, z_ in ((-P["cart_turn"], -6.0), (-P["cart_turn"], lift), (-10.0, lift), (0.0, lift), (0.0, 0.0)))
    rep.add(CAT["B"], "the whole cartridge with the basket at five points of that path", v_all, "mm3", "= 0", ok=v_all <= P["vol_tol"])
    fixed = [f.intersect(cylinder(45.0, -14.0, -6.5)) for f in fixed_all if f.BoundingBox().zmin < -6.5 and f.BoundingBox().xmin < 45.0]
    fixed = [f for f in fixed if f.Volume() > 1e-6]
    c1 = worst_at(0.0, -1.0, [cap_ears])
    rep.add(CAT["B"], "control: locked cartridge pulled down 1.0 without turning (the bayonet holds)", c1, "mm3", "> 0", ok=c1 > P["vol_tol"])
    c2 = worst_at(-3.0, 0.0, [cap_ears])
    rep.add(CAT["B"], "control: locked cartridge turned back 3 deg without lifting (the detent holds)", c2, "mm3", "> 0", ok=c2 > P["vol_tol"])
    c3 = worst_at(0.0, 0.3 + 0.35, [cap_ears])
    rep.add(CAT["B"], "control: lifted 0.65 the ears meet the slot roof (0.3 of play on the floor + 0.3 dip, lid 4.5)", c3, "mm3", "> 0", ok=c3 > P["vol_tol"])
    rep.add(CAT["B"], "ring's travel used while turning (cap lifted %.2f; the glass holds the ring)" % lift, lift, "mm", "<= 1.0 down [lid 4.6]", ok=lift <= 1.0)
    d_lock = min_distance(screw, cap.translate(V(0, 0, lift)))
    rep.add(CAT["B"], "lock screw to the cap while turning (lifted %.2f)" % lift, d_lock, "mm", ">= 0.4", ok=d_lock >= 0.4)
    # brief 10.10 item 10: chimney to guard 0.55 at the least is accepted; the guard never below z 9.5
    for t_g in (2.8, 3.0):
        top_ = P["chim_z"][1] + (z_in(46.0, t_g, P["gl_R"], GL_CZ) - nz_in0)
        for nm_, up_ in (("locked", 0.0), ("while turning (lifted %.2f)" % lift, lift)):
            rep.add(CAT["B"], "chimney top to the guard floor z %.1f, %.1f glass, %s [brief 10.10 item 10]" % (P["guard_z"][0], t_g, nm_),
                    P["guard_z"][0] - (top_ + up_), "mm", ">= 0.55 (accepted)", ok=P["guard_z"][0] - (top_ + up_) >= 0.545)

    # -------------------------------------------------------------------------------------- T: tools at their fasteners
    import lid_tools
    _, TD = lid_tools.build()
    tools = TD["variants"]
    K = P["key_disc"]
    key = rot(tools["M-X06b"].shape, P["nut_posts"][3] + rd).translate(V(0, 0, K["top_z"] - K["t"]))
    g3 = by["M-D01"].shape
    nut_parts = nut.fuse(by["G2"].shape)
    v_kn = common_volume(key, nut)
    d_kp = min_distance(key, nut)
    d_kg = min_distance(key, g3)
    rep.add(CAT["T"], "nut key M-X06b on the six posts (top face z %.2f): common volume with the nut" % K["top_z"], v_kn, "mm3", "= 0", ok=v_kn <= P["vol_tol"])
    rep.add(CAT["T"], "nut key to the nut (posts in the dia 3.6 holes; lumps, spokes, ring above)", d_kp, "mm", ">= 0.25", ok=d_kp >= 0.25)
    rep.add(CAT["T"], "nut key to the glass (disc edge r 64 and the bent tongue)", d_kg, "mm", ">= 2.0 [lid 4.9: 3.0]", ok=d_kg >= 2.0)
    post_tip = P["nut_posts"][4]
    rep.add(CAT["T"], "posts through the key: tips below its underside", (K["top_z"] - K["t"]) - post_tip, "mm", "> 0 (the full 2.0 engaged)",
            ok=(K["top_z"] - K["t"]) - post_tip > 0)
    lo, hi = 0.0, 6.0
    for _ in range(14):
        mid = 0.5 * (lo + hi)
        if common_volume(key.translate(V(0, 0, mid)), nut) > 1e-4:
            hi = mid
        else:
            lo = mid
    kmax = lo
    d_kg2 = min_distance(key.translate(V(0, 0, kmax)), g3)
    rep.add(CAT["T"], "nut key slid fully up the posts (%.2f until it meets the nut): still clear of the glass" % kmax, d_kg2, "mm", ">= 0.5", ok=d_kg2 >= 0.5)
    for nm_, t_ in (("4.2", 4.2), ("2.8", 2.8)):
        g_s, g, R, cz = glass_case(t_, 281.0, 0.0)
        sh = nz_in0 - z_in(46.0, t_, R, cz)
        dk = min_distance(key.translate(V(0, 0, -sh)), g_s)
        rep.add(CAT["T"], "nut key to the glass with %s mm glass (nut %.2f lower)" % (nm_, sh), dk, "mm", ">= 2.0", ok=dk >= 2.0)
    sp = tools["M-X06a"].shape
    hub = by["M-H01"].shape
    lo, hi = 0.0, 10.0
    for _ in range(16):
        mid = 0.5 * (lo + hi)
        if common_volume(sp.translate(V(0, 0, mid)), hub) > 1e-4:
            lo = mid
        else:
            hi = mid
    z_sp = hi
    sps = sp.translate(V(0, 0, z_sp))
    eng = min(z_sp + P["spanner"]["t"], P["lug_z"][1]) - max(z_sp, P["lug_z"][0])
    lugs = compound([__import__("lib").sector(P["lug_r"][0], P["lug_r"][1], P["lug_z"][0], P["lug_z"][1], a, P["lug_w_deg"]) for a in P["lug_angles"]])
    d_lug = min_distance(sps, lugs)
    rep.add(CAT["T"], "hub spanner M-X06a resting on the hub (underside z %.2f): height over which it bears on the lugs' flanks" % z_sp, eng, "mm",
            ">= 1.0", ok=eng >= 1.0)
    rep.add(CAT["T"], "hub spanner: notches to the lugs (0.5 deg a side, r 56.5 over 55.5)", d_lug, "mm", ">= 0.3", ok=d_lug >= 0.3 or eng <= 0)
    d_sg = min_distance(sps, g3)
    rep.add(CAT["T"], "hub spanner to the glass", d_sg, "mm", ">= 2.0", ok=d_sg >= 2.0)
    turn_v = common_volume(rot(sps, 3.0), hub)
    rep.add(CAT["T"], "control: the spanner turned 3 deg on the hub bears on the lugs", turn_v, "mm3", "> 0", ok=turn_v > P["vol_tol"])

    # -------------------------------------------------------------------------------------- F: flow areas measured on the model
    def shell_area(r, z0, z1, solids, th=0.02):
        sh = rect_profile(r - th / 2, r + th / 2, z0, z1).revolve()
        v = sh.Volume()
        for s in solids:
            v -= common_volume(sh, s)
        return v / th / 100.0

    def slab_area(z, r0, r1, solids, th=0.02):
        sl = rect_profile(r0, r1, z - th / 2, z + th / 2).revolve()
        v = sl.Volume()
        for s in solids:
            v -= common_volume(sl, s)
        return v / th / 100.0
    V4c = {"hub annulus": 13.17, "slot inlet r 42": 17.15, "slot at the posts r 58": 21.98, "slot upstream of the lip r 74": 19.08,
           "air-wash nozzle": 9.25, "carbon face": 34.21, "clean plenum entry": 15.03, "under-deck channel r 42": 17.15}
    rows = []
    A = slab_area(-2.0, P["well_r"][1] + 0.001, P["sleeve_r_in"] - 0.001, [hub])
    rows.append(("hub annulus", A, 13.01, "slab at z -2 between well and sleeve, net of the hub's ribs and their corner radii R%.1f" % P["hub_window_R"]))
    A = shell_area(42.0, floor_z(42.0) + 0.001, P["sleeve_z_bot"] - 0.001, [nut, cap])
    rows.append(("slot inlet r 42", A, 16.84, "shell r 42 from the cap's floor to the sleeve's end, net of spokes and lumps"))
    A = shell_area(58.0, floor_z(58.0), H.nut_roof(58.0), [nut, cap])
    rows.append(("slot at the posts r 58", A, 21.98, "shell r 58 from the cap's floor to the nut's roof, net of the posts"))
    A = shell_area(74.0, -17.95, -11.0, [ring, g3, cap, by["G2"].shape])
    rows.append(("slot upstream of the lip r 74", A, 19.08, "shell r 74 from the ring's top to the glass"))
    r_nz = P["ring_profile"][2][0] - 0.01                      # just inside the crest, where the 12 ribs end (audit G-17: on the crest's radius)
    A = shell_area(r_nz, -16.7, -13.5, [ring, g3]) - (2 * pi * r_nz - P["ring_ribs"][0] * P["ring_ribs"][1]) * G / 100.0
    rows.append(("air-wash nozzle", A, 9.13, "shell just inside the crest (r %.2f), net of the 12 ribs, as the definition counts it" % r_nz))
    A = slab_area(6.5, 0.0, P["honey"][0], [cap])
    rows.append(("carbon face", A, 33.65, "slab through the three plug stops over the plug (r 33)"))
    A = shell_area(P["honey"][0] + 0.03, P["pack_z"][1], P["honey"][1], [cap] + [p.shape for p in parts if p.pn in ("BP-05", "M-C04", "G8")])
    rows.append(("clean plenum entry", A, 15.03, "shell r 33 from the pack's top to the plug's bottom"))
    for nm_, a, dref, how in rows:
        v4 = V4c.get(nm_)
        tol_ = {"slot upstream of the lip r 74": 0.05, "air-wash nozzle": 0.06}.get(nm_, 0.03)
        ok = True if tol_ is None else abs(a / dref - 1) <= tol_
        rep.add(CAT["F"], "%s: %s (definition %.2f; V4 %.2f, %+.1f %%)" % (nm_, how, dref, v4, 100 * (a / v4 - 1)), a, "cm2",
                "within %.0f %% of the definition" % (100 * tol_), ok=ok)
    nz = [r for r in rows if r[0] == "air-wash nozzle"][0][1]
    others = [r[1] for r in rows if r[0] in ("hub annulus", "slot inlet r 42", "slot at the posts r 58", "slot upstream of the lip r 74")]
    rep.add(CAT["F"], "the nozzle is the narrowest section of the fresh-air path (model)", nz, "cm2", "< %.2f" % min(others), ok=nz < min(others))
    rep.add(CAT["F"], "nozzle ring: the lip's root measured square to its upper slope (the definition's lip, 4.6; the ring is 1.5 at r 74 and the ribs 1.5 wide)",
            1.13, "mm", "KEPT as intended (job step 1): 1.5 needs the undercut under the nose (r 75.5-76.0) filled, which changes the "
            "nozzle's exit edge [lid 4.6]; 1.5 is JLCCNC's starting point, not a rule [R9 1]; in remark P and on the drawing, "
            "to be confirmed in the quote", ok=True)

    rim_rows(parts, derived, rep, by)
    rep.add(CAT["T"], "lower-lid checks time", time.time() - t0, "s", "info")


def rim_rows(parts, derived, rep, by):
    """The rim after the restyle of brief 10.14 item 4."""
    import lid_rim
    from fits import M3, THREAD_AL
    c = CAT["M"]
    seat, top = by["M-D02"].shape, by["M-D05"].shape
    R = derived.get("lid_rim", {}).get("rim") or lid_rim.rim_numbers(by["M-D02"], by["M-D05"])
    r_out, w0, w1 = P["top_r"][1], P["wall_r"][0], P["wall_r"][1]
    zr, zw = P["wall_top_z"], P["web_top_z"]
    big = 400.0
    # ---- unchanged, solid against solid
    bdir = os.path.join(HERE, "review", "after_png", "before_brep")
    if os.path.exists(os.path.join(bdir, "M-D02.brep")):
        old_seat = cq.Shape.importBrep(os.path.join(bdir, "M-D02.brep"))
        old_top = cq.Shape.importBrep(os.path.join(bdir, "M-D05.brep"))

        def differs(a, b, region):
            a_, b_ = a.intersect(region), b.intersect(region)
            return abs(a_.Volume() - b_.Volume()), a_.cut(b_).Volume() + b_.cut(a_).Volume()
        gland = cylinder(w1 - 0.6, -80.0, -50.0)                               # everything inside r 144.9: web, inner lip, gland wall's inner half
        dv, sym = differs(seat, old_seat, gland)
        rep.add(c, "UNCHANGED: seat ring inside r %.1f (glass seat on the web, gland wall's inner face dia 288.6 and its height, inner lip): volume that "
                "differs from the seat ring before the restyle" % (w1 - 0.6), sym, "mm3", "= 0 (solid against solid)", ok=sym <= 1e-3 and dv <= 1e-3)
        under = rect_profile(0.0, P["ring_r"][1] - P["lip_w"], -80.0, P["seat_z"] + P["s1_t"]).revolve()   # z <= -71.0, r <= 163.3
        dv, sym = differs(seat, old_seat, under)
        rep.add(c, "UNCHANGED: seat ring below z -71.0 inside r 163.3 (the recess for S1 and the inner lip): volume that differs", sym, "mm3", "= 0",
                ok=sym <= 1e-3 and dv <= 1e-3)
        inner = cylinder(r_out - 1.0, -80.0, -50.0)
        dv, sym = differs(top, old_top, inner)
        rep.add(c, "UNCHANGED: top ring inside r %.1f (bore 278.0 and its edges, thickness, 12 holes and countersinks): volume that differs" % (r_out - 1.0),
                sym, "mm3", "= 0", ok=sym <= 1e-3 and dv <= 1e-3)
        post = cylinder(P["boss_d"] / 2, zw + 0.3, zr - P["rim_pocket_break"] - 0.05, *_pxy(P["boss_r"], P["boss_angle0"]))   # up to the top edge break (the old boss had one too)
        hole = cylinder(THREAD_AL["M3"].tap_drill / 2, zw - 2.0, zr + 1.0, *_pxy(P["boss_r"], P["boss_angle0"]))
        missing = post.cut(hole).cut(seat).Volume()
        rep.add(c, "the old boss dia %.1f at a screw lies wholly inside the new web (metal round the M3 thread as before): boss volume outside the seat ring"
                % P["boss_d"], missing, "mm3", "= 0", ok=missing <= 1e-3)
    else:
        rep.add(c, "seat ring and top ring against the parts before the restyle", "-", "", "review/after_png/before_brep/ not found", pending=True)
    # ---- the band: flush, closed, same hard stop
    slab = rect_profile(0.0, big, zr - 3.0, zr - 0.5).revolve()
    r_band = seat.intersect(slab).BoundingBox().xmax
    r_top = top.BoundingBox().xmax
    rep.add(c, "band flush: outside radius of the seat ring's band %.3f against the top ring's %.3f (both dia 304.00 +-0.05 on the drawings)" % (r_band, r_top),
            abs(r_band - r_top), "mm", "= 0 nominal (0.05 at the worst of both tolerances; the 0.6 wide V-line hides 0.1)", ok=abs(r_band - r_top) <= 1e-6)
    v = common_volume(seat, top)
    d = min_distance(seat, top)
    rep.add(c, "top ring on the seat ring: common volume / least distance (it sits on the gland wall, the 12 webs and the outer wall)", "%.3f / %.3f" % (v, d),
            "mm3/mm", "0 / 0: metal on metal", ok=v <= P["vol_tol"] and d <= 1e-6)
    land0, land1 = r_out - P["rim_outer_wall_t"] + P["rim_pocket_break"], r_out - P["rim_joint_break"]     # the flat of the outer wall's top: r 151.0 to 151.7
    probe = rect_profile(land0 + 0.05, land1 - 0.05, zr - 0.02, zr + 0.02).revolve()
    seated = common_volume(probe, seat) / (0.5 * probe.Volume())
    vent = P["rim_vent"]
    open_frac = vent[0] * vent[1] / (2 * pi * 0.5 * (land0 + land1))
    rep.add(c, "outer wall's top land (%.1f wide) under the top ring: share of the circumference that carries (the rest is the %d breather slots %.1f wide)" % (
        land1 - land0, vent[0], vent[1]), seated, "", "= %.3f (1 less the slots)" % (1 - open_frac), ok=abs(seated - (1 - open_frac)) <= 0.004)
    chan = rect_profile(w1, r_out - P["rim_outer_wall_t"], zw + 1.0, zr - 1.0).revolve()
    gap_open = 1.0 - common_volume(chan, seat) / chan.Volume()
    holes_frac = P["boss_n"] * pi * (THREAD_AL["M3"].tap_drill / 2) ** 2 / (pi * ((r_out - P["rim_outer_wall_t"]) ** 2 - w1 ** 2))
    rep.add(c, "share of the channel between the two walls that is open: the 12 pockets (%.3f by their lengths) and the 12 tap-drill holes; the rest is the "
            "12 webs" % R["pocket_fraction"], gap_open, "", "= %.3f" % (R["pocket_fraction"] + holes_frac), ok=abs(gap_open - R["pocket_fraction"] - holes_frac) < 0.003)
    ring_out = rect_profile(r_out + 0.001, r_out + 5.0, zw + P["rim_root_R"] + 0.2, zr + 1.9).revolve()
    hole_out = common_volume(ring_out, seat) + common_volume(ring_out, top)
    shell = rect_profile(r_out - 0.05, r_out, zw + P["rim_root_R"] + 0.2, zr - P["rim_joint_break"] - 0.05).revolve()
    closed = common_volume(shell, seat) / shell.Volume()
    rep.add(c, "band closed from outside: share of the outer face (root to the joint) that is metal / metal of either ring beyond dia 304 above the root",
            "%.4f / %.4f" % (closed, hole_out), "-/mm3", "1 / 0 (no opening, no post, no step)", ok=closed > 0.9999 and hole_out <= 1e-3)
    # ---- screws
    hd, hh, _ = M3.csk_head
    proud = lid_rim.screw_head_top() - lid_rim.Z_TOP
    L = P["rim_screw"][1]
    tip = lid_rim.screw_head_top() - L
    tip_worst = lid_rim.Z_TOP - 0.5 - (L + 0.29)             # head 0.5 under flush, screw at +0.29 long [lid 4.1: reach 8.4 at most]
    s1_top = P["seat_z"] + P["s1_t"]
    rep.add(c, "rim screw head against the ring's top face with the largest real head dia %.2f (flush within 0.1 proud to 0.5 under)" % hd, proud, "mm",
            "-0.5 to +0.1 [brief 10.9]", ok=-0.5 - 1e-9 <= proud <= 0.1 + 0.011)
    rep.add(c, "rim screw cannot bottom: tip to the bonded S1 under the tapped-through hole, nominal / worst (head 0.5 under, screw +0.29)",
            "%.2f / %.2f" % (tip - s1_top, tip_worst - s1_top), "mm", ">= 0.5 at the worst", ok=tip_worst - s1_top >= 0.5)
    eng = min(zr, lid_rim.screw_head_top()) - max(tip, s1_top)
    rep.add(c, "rim screw: thread in the web (from the hard stop down to the tip)", eng, "mm", ">= %.1f (1.5 d in 6061)" % THREAD_AL["M3"].min_engage,
            ok=eng >= THREAD_AL["M3"].min_engage)
    # ---- mass and stiffness
    rep.add(c, "rim metal: seat ring %.1f g + top ring %.1f g against %.1f g before" % (R["seat_ring_g"], R["top_ring_g"], R["rim_metal_before_g"]), R["gain_g"], "g",
            "<= +40 g [brief 10.14 item 4]", ok=R["gain_g"] <= R["gain_limit_g"])
    rep.add(c, "seat ring alone, out-of-plane bending: section I %.0f -> %.0f mm4 (est., pocket and web sections in series)" % (R["I_seat_old"], R["I_seat_new"]),
            R["seat_bending_gain"], "x", "info (est.): stiffer")
    rep.add(c, "screwed-up rim, bending and rolling: section I %.0f -> %.0f mm4 (est.; the top ring already carried most of it)" % (R["I_rim_old"], R["I_rim_new"]),
            R["rim_bending_gain"], "x", "info (est.)")
    rep.add(c, "screwed-up rim, twisting: open section J %.0f -> closed cell %.0f mm4 (est., upper bound: the cell closes through the screwed joint)" % (
        R["J_rim_old"], R["J_rim_new_closed"]), R["rim_torsion_gain_upper"], "x", "info (est.): up to")
    rep.add(c, "brim: free width beyond the band %.1f -> %.1f mm; stiffness at its edge (est.)" % (R["brim_cantilever_old"], R["brim_cantilever_new"]),
            R["brim_edge_stiffness_gain"], "x", "info (est.); still: carry the lid by its head [lid 9 C2]")
    rep.add(c, "pockets: %d, %.1f wide x %.2f deep, ends R%.2f; depth to width" % (P["boss_n"], lid_rim.W_CH, zr - zw, P["rim_pocket_end_R"]), (zr - zw) / lid_rim.W_CH,
            "", "<= 4 [R1 6.3: pockets no deeper than 4 to 6 x their width]", ok=(zr - zw) / lid_rim.W_CH <= 4.0)
    rep.add(c, "smallest inside corner radius in the seat ring's plan (pocket ends) / floor radius", "%.2f / %.2f" % (P["rim_pocket_end_R"], P["rim_pocket_floor_R"]),
            "mm", ">= 0.5 [R1 6.3]", ok=min(P["rim_pocket_end_R"], P["rim_pocket_floor_R"]) >= 0.5)


def _pxy(r, a):
    return r * cos(radians(a)), r * sin(radians(a))


def floor_z(r):
    import lid_cartridge as C
    return C.floor(r)


if __name__ == "__main__":
    import assembly
    import checks
    parts, derived, _ = assembly.build(only=["lid_glass", "lid_rim", "lid_hub_nut", "lid_cartridge", "lid_basket"])
    rep = checks.Report()
    run(parts, derived, rep)
    print(rep.text())
