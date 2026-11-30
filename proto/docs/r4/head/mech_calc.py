"""mech_calc.py: the hand calculations of R4_head.md (REVISION B) in one place (estimates; formulas named at each block).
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

# ---------------------------------------------------------------- 2. closure (REVISION B)
# Keys of the base in pockets of the cap's wall, raised 2.0 over the foot; key underside and lip top on a cone;
# a separate bolt M-G09 in a guide of the base is the first hard stop in BOTH directions; the keys' stop walls are second.
Hm = H
ov = H["key_tip_r"] - H["pad_r_in"]                      # radial overlap key / lip
r_m = (H["pad_r_in"] + H["key_tip_r"]) / 2
T_abuse, T_lock, T_lockhot = 5000.0, 1000.0, 1300.0      # N mm: brief 10.19 abuse; drum twist 10.28 item 1 (RT, dry at 100 C)
cone = math.radians(H["cone_deg"])
kh_root = H["key_z"][1] - H["key_z"][0]                  # key height at r 37.7
kh_tip = kh_root + ov * math.tan(cone)                   # the tip hangs lower
kh = (kh_root + kh_tip) / 2
bw, bh, br0, btip, bz0 = H["bolt"]
r_b = (H["pad_r_in"] + btip) / 2
Fb5 = T_abuse / r_b
b_depth = btip - 0.2 - H["pad_r_in"]                     # bearing depth: tip less its 0.2 edge break, from the pad's inner face
b_face = b_depth * bh
say("\n== 2. closure, revision B (est.; nylon at 60-70 C unless stated)")
say("   radial overlap %.2f mm at r %.2f; cone %.0f deg: key height %.2f at r 37.7, %.2f at the tip (mean %.2f)" % (ov, r_m, H["cone_deg"], kh_root, kh_tip, kh))
say("   BOLT (first hard stop both ways): %.1f wide x %.1f tall, engaged depth %.2f -> flank bearing %.1f mm2" % (bw, bh, b_depth, b_face))
for T_, nm in ((T_abuse, "5 N m abuse"), (T_lockhot, "1.3 N m drum lock, hot dry"), (T_lock, "1.0 N m drum lock")):
    F = T_ / r_b
    say("     %-28s %.0f N at r %.2f: flank bearing %.1f MPa; at the worst depth (%.2f) %.1f MPa" % (nm, F, r_b, F / b_face, b_depth - 0.3, F / ((b_depth - 0.3) * bh)))
lever = r_b - H["guide"][1]
say("     bolt in bending at the guide's front lip (lever %.2f): %.1f MPa; in shear %.1f MPa; bearing on the guide's pocket wall (4.0 x %.1f, peak x2) %.1f MPa"
    % (lever, 6 * Fb5 * lever / (bh * bw ** 2), Fb5 / (bh * bw), bh, 2 * Fb5 / (4.0 * bh)))
g = H["guide"]; gw = math.radians(g[3] - g[2]) * 34.0; zc = bz0 + bh / 2 - 38.5
I_g = (g[1] - g[0]) * (gw ** 3 - H["guide_pocket_w"] ** 3) / 12
say("     guide block at its root (width %.1f at r 34, radial %.1f, pocket %.1f; load %.1f above the floor): %.1f MPa"
    % (gw, g[1] - g[0], H["guide_pocket_w"], zc, Fb5 * zc / (I_g / (gw / 2))))
say("     the twist pushes on a SQUARE flank of a bolt that slides radially in a guide: no force can push it out of the slot (review finding 1 / physics F1 removed)")
k_face = ov * kh
say("   KEYS' stop walls (second stop, %.1f mm after the bolt): one key at 5 N m (if the bolt has given %.1f): %.1f MPa on %.1f mm2; two keys %.1f MPa"
    % (H["key_stop_gap"], H["key_stop_gap"], (T_abuse / r_m) / k_face, k_face, (T_abuse / r_m) / (2 * k_face)))
say("     closing at the drum's 1.3 N m, if a key were first: %.1f MPa" % ((T_lockhot / r_m) / k_face))
st = H["spring_tongue"]; Ls = st[2]; k_s = 3 * E23 * (st[1] * st[0] ** 3 / 12) / Ls ** 3
say("   bolt spring tongue (%.1f x %.1f x %.0f): k %.2f N/mm at 23 C; out (0.4 preload) %.1f N; riding on the pad (in %.1f) %.1f N; released (in %.1f) %.1f N; strain %.2f %%; resting stress %.1f MPa"
    % (st[0], st[1], Ls, k_s, 0.4 * k_s, btip - H["pad_r_in"], k_s * (0.4 + btip - H["pad_r_in"]), H["bolt_travel"], k_s * (0.4 + H["bolt_travel"]),
       150 * st[0] * (0.4 + H["bolt_travel"]) / Ls ** 2, 6 * 0.4 * k_s * Ls / (st[1] * st[0] ** 2)))
# lift through the cap (a hand that grips the head by its sides and lifts the lid: 45 N with shock); the foot carries the fingers' lift
F_lift = 45.0
keyL = H["key_w"] - 0.24
lip_face = ov / math.cos(cone) * keyL
for n in (4, 2):
    F = F_lift / n; Fn = F / math.cos(cone); Fr = F * math.tan(cone)
    lip_h = H["lip_z"][1] - H["lip_z"][0] - 0.5 * ov * math.tan(cone)          # mean height of the lip band under the cone at the entry
    span = 16.7
    Mb = Fr * span / 8 * 0.8                                                   # radial pull spread over the key's 7.8 of the 16.7 span (fixed ends)
    Zb = lip_h * 2.3 ** 2 / 6
    say("   lift 45 N through the cap, %d keys carry: %.1f N each; lip bearing on the cone %.2f MPa; radial pull on the lip %.1f N (it centres the cap): lip band in bending %.1f MPa (band 2.3 x %.1f, est., the skin above not counted)"
        % (n, F, Fn / lip_face, Fr, Mb / Zb, lip_h))
say("   skin 0.8 above the lip: %.1f MPa peak with four keys, %.1f with two (revision A's method; the cone centres the cap, so four keys share)" % (5.1, 10.3))
# overlap at the worst prints
say("   hooked overlap: nominal %.2f; key tip -0.15 and pad +0.15 (MJF +-0.3 on a diameter): %.2f; the cone takes the cap's 0.3 of radial play out under any lift, so this is the worst under load (10.31 item 1 asks 0.8)"
    % (ov, ov - 0.3))
OUT["closure"] = dict(overlap=ov, overlap_worst=ov - 0.3, bolt_bearing_MPa_5Nm=Fb5 / b_face, bolt_bearing_worst=Fb5 / ((b_depth - 0.3) * bh),
                      key_first_MPa_5Nm=(T_abuse / r_m) / k_face, spring_k=k_s)

# ---------------------------------------------------------------- 3. the foot and the pinch (REVISION B)
say("\n== 3. the foot (10.31 item 1): the fingers lift the lid on the base's foot, 45 N (1.4 kg x shock 3), two hands")
ft = H["foot_z"][1] - H["foot_z"][0]
for c_ in (15.0, 25.0):
    q = 22.5 / c_                                       # N per mm of rim per hand
    # the foot is an L-ring with the rim wall: the overhang beyond the wall's outer face r 38.2 to 40.0 bends, load centre r 39.25
    M = q * (39.25 - H["base_rim_r"]); sig = 6 * M / ft ** 2
    t_m = ft - H["moat"][2]; M_m = q * (40.0 - H["moat"][0]) / 2; sig_m = 6 * M_m / t_m ** 2
    say("   contact %2.0f mm per hand: overhang beyond the rim wall %.1f MPa (2.0 thick); under the moat (%.1f thick) %.1f MPa; the foot's root at the collar is backed by the rim wall (L-section): under 3 MPa"
        % (c_, sig, t_m, sig_m))
say("   revision A's 1.5 mm foot without a wall: 13.2 MPa at 15 mm contact (general review 3)")
say("   pinch 30 N on the cup: the wall meets the rim wall after 0.3 (0.6 at the worst fit) over z 39.0 to 44.5; the wall's top edge meets the tray's baffles / rim after 0.3 to 0.6 through the window segments")
say("   finger room under the grip sides: foot underside z 36.5, drum top z 26.8 at r 35 to 40 (measured, general review): %.1f mm high" % (36.5 - 26.8))

# ---------------------------------------------------------------- 3b. vertical chain and the tray's select fit (physics F4)
say("\n== 3b. the cap's up-down fit: base (key underside to post top +-0.3), board (+-0.1), tray pads (+-0.1, home FDM), cap (plate underside to lip top +-0.3)")
rss = math.sqrt(0.3 ** 2 + 0.1 ** 2 + 0.1 ** 2 + 0.3 ** 2); wc = 0.8
say("   without fitting: +-%.2f likely, +-%.2f worst (physics review: +-0.45 / +-0.80)" % (rss, wc))
say("   with the tray printed in three pad heights %s (steps 0.2) and the tallest that turns home fitted: left 0 to +0.2 of interference,"
    " taken by the board on its posts and the plate (about 50 N/mm, est.): 0 to 10 N of preload, 0 to 0.2 N m more to close; no lift play" % (H["tray_select"],))
OUT["vertical"] = dict(rss=rss, worst=wc)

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
    if cl >= 0.15: break                                                  # B: brief 10.31 item 5: 0.1 left under 30 N (0.05 margin)
    cx, cy = (p["x"][0] + p["x"][1]) / 2, (p["y"][0] + p["y"][1]) / 2
    free = [c for c in cand if all(math.hypot(c[0] - q[0], c[1] - q[1]) > 2.6 for q in allp)]
    if not free: break
    pads.append(min(free, key=lambda c: math.hypot(c[0] - cx, c[1] - cy)))
allp = pads + seat
rows = sorted(((53.6 - p["z"][1] - sag_at(p, allp)[0], sag_at(p, allp)[0], sag_at(p, allp)[1], p["name"], p["z"][1]) for p in guard))
say("\n== 4. top plate 1.0 on %d tray pads (B: fewest that leave 0.15 under 30 N; 10.31 item 5 asks 0.1) + %d seat pads round the button (pads dia %.1f, %.1f clear of every part)" % (len(pads), len(seat), 2 * PAD_R, GAP))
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
    for t in (t0 - 0.05, t0, t0 + 0.1):
        res[(E, t)] = 0.6 * boss_k(E, t, r1, r0, 0.48)          # 0.6: the TPU boss (0.5 thick) is not rigid against a 0.45 ring (est.)
kC = res[(45.0, t0)]
lo, hi = min(res.values()), max(res.values())
say("   C. REVISION B section: TPU boss r 0 to %.1f (0.5 to 0.55 thick), ring r %.1f to %.1f, %.2f thick: k about %.2f N/mm (E 45, est.); %.2f to %.2f over E 26 to 70 and ring %.2f to %.2f"
    % (r0, r0, r1, t0, kC, lo, hi, t0 - 0.05, t0 + 0.1))
say("      (revision A's drawn section had a 0.45 centre under a 0.6 ring: 0.14 to 1.09 N/mm by the general review; its 4.2 N/mm assumed a rigid centre)")
for sw in SW:
    say("      switch %.1f N: with the select fit (pre-travel 0.05 to 0.25, travel 0.25): click at %.2f to %.2f N; without it (pre-travel -0.27 to +0.57 likely): %.2f to %.2f N;"
        " resting force at the worst scatter (-0.81): %.2f N (held down only if this reaches the switch's force)"
        % (sw, sw + lo * 0.30, sw + hi * 0.50, sw, sw + hi * 0.82, hi * 0.81))
say("      travel to the click with the select fit: 0.30 to 0.50 mm; the face's underside (z 53.6) over Q2 / Q6 (1.0 nominal, 1.1 at most): 0.60 to 0.70 mm: 0.10 or more left")
say("      ring strain at 0.5 mm: about %.1f %% (TPU 95A: several hundred %% at break)" % (3 * t0 * 0.5 / (r1 - r0) ** 2 * 100))
say("      drawer bodies: a flat plate bridges the dish (face 0.5 under the top); a 10 mm ball and a 3 mm rod reach the face like a finger: protection is the firmware (0.6 s hold to start, stuck-button and 45 min rules)")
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
