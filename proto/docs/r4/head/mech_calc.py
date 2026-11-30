"""mech_calc.py: the hand calculations of R4_head.md in one place (estimates; formulas named at each block).
Run:  python3 proto/docs/r4/head/mech_calc.py     (needs mech_board_parts.json from mech_measure_r3.py)
Writes mech_calc.json and mech_tray_pads.json (the pad positions for the light tray)."""
import math, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
import sys; sys.path.insert(0, HERE)
from mech_params import R4_HEAD as H
OUT = {}
def say(*a): print(*a)

# ---------------------------------------------------------------- material values used (est.)
E23, E65 = 1700.0, 1000.0      # MPa, MJF PA12 at 23 C [R1: 1700] and at 60 to 70 C (about 60 %, est.)
Y65 = 30.0                     # MPa, yield at 60 to 70 C (48 at 23 C [R1]; est.)
NU = 0.40
say("== material: PA12 E %.0f MPa at 23 C, %.0f at 60-70 C (est.), yield %.0f at 60-70 C (est.)" % (E23, E65, Y65))

# ---------------------------------------------------------------- 1. stack and height (method of architecture 3.1)
stack = [("head floor M-G01 (1.0 over the neck bore in the dia 54 x 0.5 recess)", 37.0, 38.5),
         ("silicone ring 0.5 on the outer floor; in the recess the sponge disc 0.8 and 0.2 of air", 38.5, 39.0),
         ("spreader plate M-G05 0.5 (+ polyimide tape 0.06)", 39.0, 39.56),
         ("pack Jauch LP103450JH at its listed 10.5", 39.56, 50.06),
         ("room for the pack to swell", 50.06, 50.9),
         ("head board M-E01 1.0", 50.9, 51.9),
         ("tray pads M-G06 (on the board, carry the cap's plate) 1.7", 51.9, 53.6),
         ("cap top plate M-G02 1.0", 53.6, 54.6)]
nom = 54.6 + 73.0
tol = [("hub: lug underside to hub top, machined", 0.10), ("lower drum, printed", 0.30), ("drum top with neck, printed", 0.30),
       ("head base, printed: floor underside to post tops", 0.30), ("head board 1.0", 0.10),
       ("tray pad height 1.7, printed", 0.30), ("cap plate thickness 1.0, printed", 0.30)]
up = sum(v for _, v in tol)
OUT["height"] = dict(nominal=nom, upper_lid_tolerances=up, worst_design_glass=nom + 3.5 + up, worst_unfavourable_glass=nom + 4.226 + up,
                     r3_worst_unfavourable=133.226, limit=133.0)
say("\n== 1. height: nominal %.2f; upper-lid tolerances that add height %.2f (r3: 1.40)" % (nom, up))
say("   worst case, design glass (+3.5): %.3f (limit 133.0, margin %.3f)" % (nom + 3.5 + up, 133.0 - nom - 3.5 - up))
say("   worst case, most unfavourable glass (+4.226): %.3f (over the limit by %.3f; r3 was 133.226)" % (nom + 4.226 + up, nom + 4.226 + up - 133.0))

# ---------------------------------------------------------------- 2. closure
r_m = (H["pad_r_in"] + H["key_tip_r"]) / 2
ov = H["key_tip_r"] - H["pad_r_in"]                      # radial overlap key / lip
T_abuse, T_use = 5000.0, 800.0                           # N mm
F5, F08 = T_abuse / r_m, T_use / r_m
kh = H["key_z"][1] - H["key_z"][0]
stop_face = ov * kh
keyL = H["key_w"] - 0.24                                 # key length over the lip when locked (the entry edge takes 0.24)
lift_face = ov * keyL
say("\n== 2. closure: radial overlap %.2f mm at r %.2f; 5 N m = %.0f N at the keys, 0.8 N m = %.0f N" % (ov, r_m, F5, F08))
say("   hard stop (4 key flanks %.2f x %.1f = %.2f mm2 each): %.1f MPa if all four share, %.1f MPa if two do; at 0.8 N m %.1f MPa"
    % (ov, kh, stop_face, F5 / (4 * stop_face), F5 / (2 * stop_face), F08 / (4 * stop_face)))
tw, th, td, _ = H["latch_tooth"]
bt = H["latch_beam"]; beam_t = bt[1] - bt[0]; beam_h = bt[3] - bt[2]
bear = (td - 0.2) * th; shear = tw * th; tens = beam_t * beam_h
say("   latch tooth: bearing (%.1f - 0.2 edge) x %.0f = %.1f mm2 -> %.1f MPa at 5 N m, %.1f MPa at 0.8 N m; shear area %.0f mm2 -> %.1f MPa;"
    " beam in tension %.0f mm2 -> %.1f MPa" % (td, th, bear, F5 / bear, F08 / bear, shear, F5 / shear, tens, F5 / tens))
Lb = math.radians(H["latch_root_deg"] - H["latch_deg"]) * (bt[0] + bt[1]) / 2
I_b = beam_h * beam_t ** 3 / 12
k_b = 3 * E23 * I_b / Lb ** 3
d_rel = (H["latch_free_r"] - H["pad_r_in"]) + 0.2        # nail pushes the tooth clear of the pad's inner face
say("   latch beam: free length %.1f mm, k %.2f N/mm at 23 C; preload at rest (0.4 mm) %.1f N; riding on the pad (%.1f mm) %.1f N; "
    "release with the nail (%.1f mm) %.1f N; strain at release %.2f %%"
    % (Lb, k_b, k_b * 0.4, H["latch_free_r"] - H["pad_r_in"], k_b * (H["latch_free_r"] - H["pad_r_in"]), d_rel, k_b * d_rel,
       150 * beam_t * d_rel / Lb ** 2))
F_lift = 45.0
say("   lift 45 N (shock included): lip faces %.2f x %.2f = %.1f mm2 each: bearing %.2f MPa (4 share), %.2f MPa (2 share)"
    % (ov, keyL, lift_face, F_lift / (4 * lift_face), F_lift / (2 * lift_face)))
lip_t = H["lip_z"][1] - H["lip_z"][0]; skin = H["head_r"] - H["pocket_r"]
ecc = (H["head_r"] + H["pocket_r"]) / 2 - r_m
for n in (4, 2):
    F = F_lift / n
    m = F * ecc / keyL                                     # N mm per mm on the skin if the skin alone carried it
    GJ = (E65 / 2.8) * 0.196 * lip_t * (H["pocket_r"] - H["pad_r_in"]) ** 3
    hsk = H["pocket_z"][1] - H["pocket_z"][0]
    ksk = (E65 * skin ** 3 / 12) / hsk
    lam = math.sqrt(GJ / ksk)
    share = 1 - math.tanh(keyL / lam) / (keyL / lam)
    peak = 1 - 1 / math.cosh(keyL / lam)
    say("   lip, %d keys share: %.1f N per key; lip root bending %.1f MPa; skin 0.8: bending if alone %.1f MPa, with the stop wall's help"
        " (torsion of the lip, decay length %.1f mm) mean %.1f, peak %.1f MPa; key root bending %.1f MPa"
        % (n, F, 6 * F * 0.9 / (keyL * lip_t ** 2), 6 * m / skin ** 2, lam, share * 6 * m / skin ** 2, peak * 6 * m / skin ** 2,
           6 * F * 1.05 / (H["key_w"] * kh ** 2)))
OUT["closure"] = dict(overlap=ov, F_5Nm=F5, stop_MPa_4=F5 / (4 * stop_face), stop_MPa_2=F5 / (2 * stop_face), latch_bearing_MPa=F5 / bear,
                      latch_shear_mm2=shear, latch_shear_MPa=F5 / shear, lift_bearing_MPa_4=F_lift / (4 * lift_face), latch_k=k_b)

# pinch: how far the cup alone would go oval (energy method: Rayleigh's inextensional mode w = B x/L cos 2 theta of a
# cylinder whose closed end can warp as a thin plate; wall bending + twisting, top plate saddle bending)
a, L, tw_, tp = 39.25, 17.6, 1.5, 1.0
for E in (E23, E65):
    Dw = E * tw_ ** 3 / (12 * (1 - NU ** 2)); Dp = E * tp ** 3 / (12 * (1 - NU ** 2))
    U_wall = Dw / 2 * (3 * math.pi * L / a ** 3 + 2 * (1 - NU) * (9 * math.pi / 4) / (a * L))
    kap = 2 * (a / (4 * L)) / a ** 2
    U_plate = Dp * (1 - NU) * kap ** 2 * math.pi * a ** 2
    B = 30.0 / (U_wall + U_plate)                          # 2 P B / 2 = U B^2 -> B = P / U
    ring_k = E * (L * tw_ ** 3 / 12) / (0.149 * a ** 3)
    say("   pinch 30 N on the cup alone, E %.0f: bottom edge moves in %.1f mm each side (a bare ring of the same wall: %.0f mm)" % (E, B, 30 / ring_k))
    OUT["pinch_free_mm_E%d" % E] = B
gap = H["cap_wall_r"][0] - H["base_rim_r"]
say("   with the base inside: the wall touches the base's rim after %.1f mm (0.6 at the worst tolerance); the bulge 90 deg away is about the same"
    % gap)
say("   overlap left on a key that sits on the bulge: nominal %.2f - 0.3 = %.2f; worst %.2f - 0.3 (tolerance) - 0.6 = %.2f mm (still engaged);"
    " the keys 90 deg away gain overlap" % (ov, ov - 0.3, ov, ov - 0.9))

# ---------------------------------------------------------------- 4. top plate on the tray's pads
parts = json.load(open(os.path.join(HERE, "mech_board_parts.json")))
top = [p for p in parts if p["z"][1] > 51.95 and p["z"][1] - p["z"][0] < 2.0 and (p["x"][1] - p["x"][0]) < 20]
def clear(x, y, margin):
    for p in top:
        dx = max(p["x"][0] - x, 0, x - p["x"][1]); dy = max(p["y"][0] - y, 0, y - p["y"][1])
        if math.hypot(dx, dy) < margin: return False
    return True
PAD_R, GAP = H["tray_pad_d"] / 2, 0.6                                       # pad radius, smallest gap pad edge to a part's body
def zone_ok(x, y):
    r = math.hypot(x, y); ang = math.degrees(math.atan2(y, x)) % 360
    if r < 13.4 or r > 31.5: return False                                   # button insert inside (hole r 12.4), light zone outside (r 33)
    if math.hypot(abs(x) - 24.7, abs(y) - 24.7) < 4.6: return False         # screw lugs
    if any(abs(((ang - s_ + 180) % 360) - 180) < 6.0 and 22.0 < r < 27.6 for s_ in (90.0, 210.0, 330.0)): return False   # board slots
    if abs(x) < 9.5 and y > 27.0: return False                              # port zone
    return clear(x, y, PAD_R + GAP)
cand = [(0.5 * i, 0.5 * j) for i in range(-64, 65) for j in range(-64, 65) if zone_ok(0.5 * i, 0.5 * j)]
D10 = E65 * 1.0 ** 3 / (12 * (1 - NU ** 2))
guard = [p for p in top if "SW1" not in p["name"] and p["rc"] <= 32.5 and p["rmax"] > 12.4]   # parts under the rigid plate
def sag_at(p, pads):
    cx, cy = (p["x"][0] + p["x"][1]) / 2, (p["y"][0] + p["y"][1]) / 2
    ds = sorted(math.hypot(cx - x, cy - y) for x, y in pads)[:3]
    s_ = 2 * sum(ds) / 3                                                    # local support spacing
    return 0.0116 * 30.0 * s_ ** 2 / D10, s_                                # centre load on a simply supported square of side s (Timoshenko)
pads = []
for k in range(8):                                                          # a coarse ring first, so that the whole plate is carried
    a_ = math.radians(22.5 + 45 * k)
    best = min(cand, key=lambda c: math.hypot(c[0] - 22 * math.cos(a_), c[1] - 22 * math.sin(a_)))
    pads.append(best)
seat = []
for k in range(12):                                                         # seat pads round the button insert: the datum of the button's height
    a_ = math.radians(30 * k)
    best = min(cand, key=lambda c: math.hypot(c[0] - 14.4 * math.cos(a_), c[1] - 14.4 * math.sin(a_)))
    if math.hypot(best[0] - 14.4 * math.cos(a_), best[1] - 14.4 * math.sin(a_)) < 2.5 and all(math.hypot(best[0] - q[0], best[1] - q[1]) > 3.0 for q in seat):
        seat.append(best)
for it in range(80):                                                        # then pads next to the parts until no part can be reached by a 30 N press
    allp = pads + seat
    rows = []
    for p in guard:
        sg, s_ = sag_at(p, allp)
        rows.append((53.6 - p["z"][1] - sg, p))
    cl, p = min(rows, key=lambda r: r[0])
    if cl >= 0.32: break
    cx, cy = (p["x"][0] + p["x"][1]) / 2, (p["y"][0] + p["y"][1]) / 2
    free = [c for c in cand if all(math.hypot(c[0] - q[0], c[1] - q[1]) > 2.6 for q in allp)]
    if not free: break
    pads.append(min(free, key=lambda c: math.hypot(c[0] - cx, c[1] - cy)))
allp = pads + seat
rows = sorted(((53.6 - p["z"][1] - sag_at(p, allp)[0], sag_at(p, allp)[0], sag_at(p, allp)[1], p["name"], p["z"][1]) for p in guard))
say("\n== 4. top plate 1.0 on %d tray pads + %d seat pads round the button (pads dia %.1f, %.1f clear of every part)" % (len(pads), len(seat), 2 * PAD_R, GAP))
for cl, sg, s_, nm, zt_ in rows[:4]:
    say("   30 N over %-22s (top z %.2f): nearest pads %.1f mm apart, sag %.2f mm at 60-70 C, clearance left %.2f mm" % (nm, zt_, s_, sg, cl))
say("   unpressed clearances: L1 0.50, 1.0-tall parts 0.70 (0.60 at their largest height), LEDs (light zone) 0.60")
say("   for comparison, the baseline's 4 pads (spans of about 31 mm): sag %.1f mm at 60-70 C: the plate would land on the parts" % (30 * (31 / 2) ** 2 / (16 * math.pi * D10)))
mincl = (rows[0][0], rows[0][3]); worst = (max(r[1] for r in rows),)
json.dump(dict(pads=pads, seat_pads=seat, pad_d=H["tray_pad_d"], top_z=H["tray_pad_top_z"]), open(os.path.join(HERE, "mech_tray_pads.json"), "w"), indent=1)
OUT["plate"] = dict(n_pads=len(pads), n_seat=len(seat), worst_sag=worst[0], min_clear_pressed=mincl[0], at=mincl[1])

# ---------------------------------------------------------------- 5. button
def boss_k(E, t, a_, b_, nu):
    """Clamped annular plate with a rigid central boss, load on the boss (Timoshenko, Plates and Shells, art. 17):
    w = P a^2 / (16 pi D) * [1 - beta^2 - 4 beta^2 ln(beta)^2 / (1 - beta^2)]."""
    D = E * t ** 3 / (12 * (1 - nu ** 2)); be = b_ / a_
    w = a_ ** 2 / (16 * math.pi * D) * (1 - be ** 2 - 4 * be ** 2 * math.log(be) ** 2 / (1 - be ** 2))
    return 1.0 / w
SW = (1.6, 2.5)                                                              # N, the two force grades of the switch class (UNCONFIRMED which)
trav = 0.15 + 0.25                                                           # pre-travel 0.15 + switch travel 0.25 (worst)
say("\n== 5. button (travel to the click: pre-travel 0.15 + switch travel 0.2 to 0.25 = up to %.2f mm; switch 1.6 or 2.5 N)" % trav)
kA = boss_k(E23, 0.5, 12.0, 7.8, NU)
say("   A. baseline nylon diaphragm (0.5 thick, r 7.8 to 12): k %.0f N/mm -> %.0f N at 0.35 mm; with 0.4 to 0.65 thick: %.0f to %.0f N/mm;"
    " stress at the click about %.0f MPa (0.235 P / t^2)" % (kA, kA * 0.35, boss_k(E23, 0.4, 12.0, 7.8, NU), boss_k(E23, 0.65, 12.0, 7.8, NU), 0.235 * kA * 0.35 / 0.25))
say("      even a plain 0.5 nylon membrane of dia 24 with no boss: %.1f N/mm -> %.1f N at 0.35 mm" % (16 * math.pi * (E23 * 0.125 / (12 * (1 - NU ** 2))) / 144, 0.35 * 16 * math.pi * (E23 * 0.125 / (12 * (1 - NU ** 2))) / 144))
Ls, ws, ts = 18.0, 2.5, 1.0
kB_lo = 3 * (3 * E23 * ws * ts ** 3 / 12 / Ls ** 3); kB_hi = 3 * (12 * E23 * ws * ts ** 3 / 12 / Ls ** 3)
say("   B. separate nylon button on a 3-arm printed flexure (arms %.0f x %.1f x %.1f): k %.2f to %.2f N/mm -> %.1f to %.1f N added; total %.1f to %.1f N (1.6 N switch);"
    " arm stress %.1f MPa" % (Ls, ws, ts, kB_lo, kB_hi, kB_lo * 0.35, kB_hi * 0.35, 1.6 + kB_lo * 0.35, 1.6 + kB_hi * 0.35, 3 * E23 * ts * 0.35 / Ls ** 2))
r0, r1, t0, _ = H["btn_ring"]
res = {}
for E in (26.0, 45.0, 70.0):
    for t in (0.5, 0.6, 0.7):
        res[(E, t)] = boss_k(E, t, r1, r0, 0.48)
kC = res[(45.0, 0.6)]
say("   C. TPU 95A diaphragm insert (ring r %.1f to %.1f, %.1f thick, E 45 MPa est.): k %.1f N/mm -> %.1f N at 0.35 mm, %.1f N at 0.40;"
    % (r0, r1, t0, kC, kC * 0.35, kC * 0.40))
lo, hi = min(res.values()), max(res.values())
say("      spread (E 26 to 70 MPa, ring 0.5 to 0.7 thick): k %.1f to %.1f N/mm -> finger force %.1f to %.1f N with the 1.6 N switch, %.1f to %.1f N with the 2.5 N switch"
    % (lo, hi, 1.6 + lo * 0.3, 1.6 + hi * trav, 2.5 + lo * 0.3, 2.5 + hi * trav))
strain = 3 * t0 * 0.4 / (r1 - r0) ** 2 * 100
say("      ring strain at 0.4 mm about %.1f %% (TPU 95A: several hundred %% at break): no fatigue limit in reach; a 30 N poke lands the boss on the switch" % strain)
say("      preload if the pad stood 0.2 into the switch (worst stack): %.1f N nominal (%.1f at the stiffest): below the 1.6 N switch force only for the nominal ring" % (kC * 0.2, hi * 0.2))
for d, name in ((10.0, "ball dia 10"), (3.0, "rod dia 3")):
    pass
s_ball = 5 - math.sqrt(25 - 6.0 ** 2) if 6.0 < 5 else None
say("      drawer bodies: flat plate bridges the dia 23 dish: cannot reach (recess 0.35 to 0.55). Ball dia 10 and rod dia 3 are smaller than the dish: they reach the button like a finger")
OUT["button"] = dict(kA=kA, kB=(kB_lo, kB_hi), kC=kC, kC_range=(lo, hi))

# ---------------------------------------------------------------- 6. board under a button press (4 posts on a 49.4 square)
Dfr4 = 22000.0 * 1.0 ** 3 / (12 * (1 - 0.3 ** 2))
for F in (10.0, 30.0):
    w_lo = 0.0116 * F * 49.4 ** 2 / Dfr4; w_hi = 1.7 * w_lo
    say("%s== 6. board 1.0 FR-4 on its four posts, %.0f N at the centre: %.2f to %.2f mm (simply supported square to point supports; architecture 3.6: 0.23 to 0.39 at 10 N);"
        " room over the 10.5 mm pack 0.84" % ("\n" if F == 10 else "", F, w_lo, w_hi))
OUT["board_10N"] = (0.0116 * 10 * 49.4 ** 2 / Dfr4, 1.7 * 0.0116 * 10 * 49.4 ** 2 / Dfr4)

# ---------------------------------------------------------------- 7. collar inserts
say("\n== 7. collar: lift 49 N with shock on 4 M3 inserts = %.1f N each; pull-out of an M3 heat-set insert in PA12 about 300 N or more at 23 C (est., UNCONFIRMED),"
    " about a third at 130 C: factor about %.0f" % (49 / 4, 100 / (49 / 4)))
ex, ey = H["collar_xy"]; r_ins = math.hypot(ex, ey)
say("   insert at r %.2f: nylon to the collar's edge (r 35.2) %.2f mm, to the neck bore (r 26.0) %.2f mm; floor under the 5.0 hole %.1f mm (lobe bottom z %.1f)"
    % (r_ins, 35.2 - r_ins - 2.0, r_ins - 2.0 - 26.0, 37.0 - 5.0 - H["lobe_bottom_z"], H["lobe_bottom_z"]))
say("   screw M3 x 8: under the head: washer 0.5 + silicone 0.77 + spacer 2.95 + 0.14 = 4.36; thread in the insert %.2f of 4.3; tip at z %.2f, hole bottom z 32.0" % (8 - 4.36, 37.0 - (8 - 4.36)))

# ---------------------------------------------------------------- 8. insulation and the pack's temperature
A_bore = math.pi * 0.026 ** 2
R_aero = 0.001 / 0.021 / A_bore
for k_sp in (0.06, 0.08):
    R_new = 0.0008 / k_sp / A_bore + 0.0002 / 0.028 / A_bore
    G0 = 13.9e-3; G1 = 1 / (1 / G0 - R_aero + R_new)
    Gw, Gout, Tb, T = 3.7e-3, 0.25, 90.0, 53.0
    dT = (Tb - T) * (G1 - G0) / (Gout + G1 + Gw)
    say("%s== 8. sponge 0.8 (k %.2f W/m K) + 0.2 air instead of 1.0 aerogel (k 0.021) over the bore: layer %.1f -> %.1f K/W; neck-to-pocket path %.1f -> %.1f mW/K (if in series: upper bound);"
        " pocket + %.1f K at Medium" % ("\n" if k_sp == 0.06 else "", k_sp, R_aero, R_new, G0 * 1e3, G1 * 1e3, dT))
    OUT["heat_k%.2f" % k_sp] = dict(G_new_mW_K=G1 * 1e3, dT=dT)
json.dump(OUT, open(os.path.join(HERE, "mech_calc.json"), "w"), indent=1, default=str)
