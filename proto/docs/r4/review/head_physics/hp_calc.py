"""hp_calc.py: my own recomputation of the head's mechanical numbers (review of R4_head.md and R4_head_light_port.md).
Run:  python3 proto/docs/r4/review/head_physics/hp_calc.py      Writes hp_calc.txt / hp_calc.json next to this file.
Every block names its method. "(est.)" values are mine; inputs are the definition's parameter block (R4_head.md 10.2).

Materials used (sources):
- MJF PA12: E 1700 MPa and yield 48 MPa at 23 C (R1 1.2 / HP data as quoted in R1); at 60-70 C E 1000, yield 30 (est.,
  the definition's values, kept); at 110 C E 600 MPa and yield about 24 MPa (est.: PA12 keeps about half its strength
  at 110-130 C, as the task states). Brief 10.15 limits: 3 MPa long-term, 12 MPa in a shock (factor 3, 110 C).
- TPU 95A: E 26-70 MPa (the definition's range), elongation several hundred %.
- PETG (home print): E 2000 MPa at 23 C, glass transition about 78-80 C, HDT about 70 C at 0.45 MPa (est., general data).
- Friction nylon on nylon: 0.2-0.4 dry, 0.1 greasy (est.).
"""
import math, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
LOG, OUT = [], {}
def say(s=""): print(s); LOG.append(s)

# ------------------------------------------------------------------ 1. latch: a curved bar loaded at its tooth
say("== 1. LATCH (R4_head 3.5): curved bar r 35.7-37.3 (1.6 thick), z 39.5-49.5 (10 high), from 218.4 deg (root) to 180 deg (tooth)")
E, h, t = 1000.0, 10.0, 1.6
I, A = h * t ** 3 / 12, h * t
rm, th0, th1 = 36.5, math.radians(218.4), math.radians(180.0)
Q = np.array([-38.45, 0.0])                    # tooth bearing face centre (r 37.7 to 39.2 in the slot)
phis = np.linspace(th1, th0, 4001)             # sections from the tooth end to the root
ds = rm * abs(phis[1] - phis[0])
def internal(F, M0):
    """moment (N mm) and axial force (N) at every section for tip load F=(Fx,Fy) at Q and tip moment M0."""
    xs, ys = rm * np.cos(phis), rm * np.sin(phis)
    M = (Q[0] - xs) * F[1] - (Q[1] - ys) * F[0] + M0
    tx, ty = -np.sin(phis), np.cos(phis)
    N = F[0] * tx + F[1] * ty
    return M, N
def flex():
    """3x3 flexibility at Q for (Fx, Fy, M0): unit-load method with bending and axial energy."""
    units = [((1, 0), 0), ((0, 1), 0), ((0, 0), 1)]
    mn = [internal(np.array(u, float), m0) for u, m0 in units]
    C = np.zeros((3, 3))
    for i in range(3):
        for j in range(3):
            C[i, j] = np.sum(mn[i][0] * mn[j][0] / (E * I) + mn[i][1] * mn[j][1] / (E * A)) * ds
    return C
C = flex()
# (a) tooth free to rotate (it sits in a 4.6 slot with 0.3 play): load Fy only
ux_per_N = C[0, 1]; uy_per_N = C[1, 1]
say("   flexibility at 60-70 C, tooth free to turn: radial (x) motion %.3f mm per N of tangential push, tangential %.3f mm/N" % (ux_per_N, uy_per_N))
say("   sign: + x is INWARD at 180 deg (toward the axis): the bar straightens and pulls the tooth out of its 1.5 deep slot")
F_pop_free = 1.5 / abs(ux_per_N)
say("   with no grip on the flank the tooth leaves the slot at %.1f N of push = %.2f N m (the drum's lock needs up to 1.0-1.3 N m, abuse 5 N m)" % (F_pop_free, F_pop_free * 38.45 / 1000))
# (b) the flank holds the tooth: radial force needed to keep x fixed, as a share of the push
Cxx, Cxy = C[0, 0], C[0, 1]
ratio_free = abs(Cxy / Cxx)
Cr = C[np.ix_([0, 1], [0, 1])]
say("   to hold the tooth at its depth the flank must give a radial force of %.2f x the push (tooth free to turn)" % ratio_free)
# tooth rotation also held (best case): solve for Fx, M0 with ux = 0, rot = 0
sub = C[np.ix_([0, 2], [0, 2])]; rhs = -C[np.ix_([0, 2], [1])].ravel()
fx_m = np.linalg.solve(sub, rhs)
say("   ... and %.2f x the push if the slot also stops the tooth turning (best case), with a moment %.1f N mm per N" % (abs(fx_m[0]), fx_m[1]))
for mu in (0.1, 0.3):
    cap = math.tan(math.radians(5.0) + math.atan(mu))
    say("   flank's grip with a 5 deg back rake and friction %.1f: up to %.2f x the push -> tooth %s" % (mu, cap, "HOLDS" if cap >= ratio_free else "SLIPS OUT"))
# (c) stress at the root if it holds (best case: x and rotation held)
for T_Nm in (1.0, 1.3, 5.0):
    Fy = T_Nm * 1000 / 38.45
    Fx, M0 = fx_m[0] * Fy, fx_m[1] * Fy
    M, N = internal(np.array([Fx, Fy]), M0)
    s = np.max(np.abs(M) / (h * t ** 2 / 6) + np.abs(N) / A)
    Mf, Nf = internal(np.array([0.0, Fy]), 0.0)
    sf = np.max(np.abs(Mf) / (h * t ** 2 / 6) + np.abs(Nf) / A)
    say("   %.1f N m (push %.0f N): largest stress in the bar %.0f MPa if the slot holds the tooth fully; %.0f MPa if the tooth is free to turn (definition: 8.2 MPa, pure tension)"
        % (T_Nm, Fy, s, sf))
    OUT["latch_%.1fNm" % T_Nm] = dict(push=Fy, stress_held=float(s), stress_free=float(sf))
OUT["latch"] = dict(ux_per_N=float(ux_per_N), F_pop_free=F_pop_free, ratio_free=ratio_free)
# preload and release (definition: k 1.19 N/mm at 23 C, straight-cantilever formula)
k_rad = 1 / C[0, 0] * (1700 / 1000)
say("   radial stiffness of the tooth (23 C, my curved-bar value): %.2f N/mm; riding on the pad 1.9 mm: %.1f N; nail release 2.1 mm: %.1f N, strain %.2f %%"
    % (k_rad, 1.9 * k_rad, 2.1 * k_rad, 100 * 1.5 * t * 2.1 / 24.5 ** 2 * 2))

# ------------------------------------------------------------------ 2. hard stop with print tolerances
say("\n== 2. HARD STOP (3.4): 4 key flanks on 4 stop walls; overlap 1.15 x 5.0 = 5.75 mm2 nominal")
F5 = 5000 / 38.28
for ov in (1.15, 0.85, 0.55):
    a = ov * 5.0
    say("   overlap %.2f: 5 N m -> %.0f N: one stop alone %.1f MPa, two %.1f, four %.1f" % (ov, F5, F5 / a, F5 / 2 / a, F5 / 4 / a))
k_stop = 1000 * 5.75 / 4.0
say("   a stop's stiffness about %.0f N/mm (bearing on 4 mm of nylon, est.): 131 N closes only %.2f mm; key and stop positions scatter +-0.3 each (MJF),"
    " so up to 0.6 mm between stops: ONE stop carries first, a second only after the cap shifts in its 0.3 play" % (k_stop, F5 / k_stop))
OUT["stop_one_MPa"] = (F5 / 5.75, F5 / 2.75)

# ------------------------------------------------------------------ 3. hooked overlap: tolerances, offset, pinch
say("\n== 3. OVERLAP key over lip (3.2, 3.8): nominal 1.15 = key tip r 38.85 - pad r 37.7")
keys = (54.5, 131.0, 229.0, 305.5)
def min_overlap(tol_r, play, bulge):
    worst = 9
    for psi in range(0, 180, 1):                  # pinch axis
        for ecc_dir in range(0, 360, 5):          # cap offset direction (in its play)
            for k in keys:
                bul = -bulge * math.cos(2 * math.radians(k - psi))     # + = wall moves in at the key
                off = play * math.cos(math.radians(k - ecc_dir))         # + = cap moved toward the key: pad moves out
                worst = min(worst, 1.15 - 2 * tol_r - off + bul)
    return worst
for label, tol_r, play, bul in (("nominal sizes, centred, no pinch", 0, 0, 0),
                                 ("radii +-0.15 (diameter +-0.3), cap in its 0.3 play", 0.15, 0.3, 0),
                                 ("same + 30 N pinch (wall in 0.3, out 0.3 at 90 deg)", 0.15, 0.3, 0.3),
                                 ("radii +-0.15, play grows to 0.6 (rim and wall at tolerance), pinch out 0.6", 0.15, 0.6, 0.6),
                                 ("every surface +-0.3 (the task's rule), play 0.9, pinch out 0.6", 0.3, 0.9, 0.6)):
    say("   %-78s smallest overlap %.2f mm" % (label, min_overlap(tol_r, play, bul)))
OUT["overlap_worst"] = min_overlap(0.15, 0.6, 0.6)
say("   (the play and the pinch are not both at full value in one direction: a pinch centres the cap along its own axis; the scan still allows it -> pessimistic)")
rss = math.sqrt(2 * 0.15 ** 2 + (0.3 * 0.58) ** 2 + (0.3 * 0.33) ** 2)
say("   likely (RSS of radii 0.15+0.15, offset 0.3 x 0.58, grip-side pinch 0.3 x 0.33): 1.15 - %.2f = %.2f mm" % (rss, 1.15 - rss))

# ------------------------------------------------------------------ 4. lift play: the vertical chain
say("\n== 4. LIFT PLAY (3.6): lip top (cap) against key underside (base) when the plate sits on the tray pads")
chain = [("base: key underside to post top, 11.0 mm, MJF", 0.3), ("board 1.0, FR-4 +-10 %", 0.1), ("tray pads 1.7, home FDM PETG (0.2 layers)", 0.1),
         ("cap: plate underside to lip top, 13.7 mm, MJF", 0.3)]
wc = sum(v for _, v in chain); rs = math.sqrt(sum(v * v for _, v in chain))
for n_, v in chain: say("   +-%.2f  %s" % (v, n_))
say("   worst case +-%.2f mm, likely (RSS) +-%.2f mm; definition: +-0.3 (est.)" % (wc, rs))
say("   tight side: %.2f mm interference -> at the definition's 50 N/mm, %.0f N on the pads and the board, cap torque about %.1f N m (0.3 N m per 0.3 mm)"
    % (rs, 50 * rs, 0.3 * rs / 0.3))
say("   loose side: %.2f mm of lift play -> the cap (14 g) can tick when shaken; a button press first pushes the whole cap down" % rs)
OUT["lift_play"] = dict(worst=wc, rss=rs)

# ------------------------------------------------------------------ 5. button: stack and force with every tolerance
say("\n== 5. BUTTON (5): pre-travel = pad bottom - switch top, nominal 0.15")
bt = [("cap plate thickness 1.0 (the insert hangs from the top face by its cone), MJF", 0.30),
      ("cap cone radius +-0.15 over a cone slope 0.8 mm per mm -> axial", 0.15 / 0.8),
      ("insert cone (TPU FDM) +-0.1 radius -> axial", 0.1 / 0.8), ("insert pad length, TPU FDM", 0.10),
      ("tray seat pads 1.7, PETG FDM", 0.10), ("switch height 1.5 (TS-1187A class, est.)", 0.10), ("switch solder joint", 0.05)]
wc = sum(v for _, v in bt); rs = math.sqrt(sum(v * v for _, v in bt))
for n_, v in bt: say("   +-%.2f  %s" % (v, n_))
say("   pre-travel worst %.2f to %.2f mm; likely (RSS) %.2f to %.2f mm; definition: -0.3 to +0.6 worst, -0.1 to +0.4 likely; task window 0.05 to 0.3"
    % (0.15 - wc, 0.15 + wc, 0.15 - rs, 0.15 + rs))
def ring_k(Em, tm, a=11.5, b=6.0, nu=0.48, clamped=True):
    D = Em * tm ** 3 / (12 * (1 - nu ** 2)); be = b / a
    w = a * a / (16 * math.pi * D) * (1 - be ** 2 - 4 * be ** 2 * math.log(be) ** 2 / (1 - be ** 2))
    return 1 / w
kn = ring_k(45, 0.6); klo = ring_k(26, 0.5); khi = ring_k(70, 0.7)
say("   ring stiffness (clamped annular plate with a rigid boss, my evaluation): %.1f N/mm nominal, %.1f to %.1f over E 26-70 and t 0.5-0.7 (definition 4.2; 1.4-10.5)" % (kn, klo, khi))
def dome(x, Fpk=1.6, xpk=0.12):                 # tactile dome force against its travel before the snap (est.)
    return Fpk * min(x, xpk) / xpk if x > 0 else 0.0
def rest(p, k, Fpk=1.6):
    """the pad stands p into the switch (p<0 = into it): equilibrium of the ring against the dome"""
    if p >= 0: return 0.0, 0.0
    lo, hi = 0.0, -p
    for _ in range(60):
        d = (lo + hi) / 2
        if k * d > dome(-p - d, Fpk): hi = d
        else: lo = d
    x = -p - lo
    return x, dome(x, Fpk)
rows = []
for p in (0.15 - wc, 0.15 - rs, 0.05, 0.15, 0.30, 0.15 + rs, 0.15 + wc):
    for k in (klo, kn, khi):
        for Fsw in (1.6, 2.5):
            if p < 0:
                x, f = rest(p, k, Fsw); held = f >= Fsw * 0.999
                Ff = Fsw + k * 0.25 if not held else 0.0
                rows.append((p, k, Fsw, Ff, "rests %.2f into the switch with %.1f N%s" % (x, f, ": HELD DOWN" if held else "")))
            else:
                Ff = Fsw + k * (p + 0.25)
                rows.append((p, k, Fsw, Ff, ""))
for p, k, Fsw, Ff, note in rows:
    if Fsw == 1.6 or Ff > 4:
        say("   pre-travel %+.2f, ring %.1f N/mm, switch %.1f N: finger force at the click %.1f N %s%s" % (p, k, Fsw, Ff, note, "  (over 4 N)" if Ff > 4 else ""))
kt = 2.0
say("   with a softer ring of %.1f N/mm (t 0.47 at E 45): RSS window %.2f..%.2f gives %.1f..%.1f N (1.6 N switch); at -%.2f it rests %.2f into the switch with %.1f N (not held)"
    % (kt, 0.15 - rs, 0.15 + rs, 1.6 + kt * 0.25, 1.6 + kt * (0.15 + rs + 0.25), rs - 0.15, *rest(0.15 - rs, kt)))
eps = lambda d, tm: 3 * tm * d / (11.5 - 6.0) ** 2 * 1.5
say("   ring strain at the clamp (est., 1.5 x the mean): %.1f %% at 0.4 mm of travel, %.1f %% at 1.0 mm: TPU fatigue no issue (several hundred %% at break)" % (100 * eps(0.4, 0.6), 100 * eps(1.0, 0.6)))
say("   creep at 60 C: the ring is loaded only while pressed (or while it rests on the switch, < 1.6 N): relaxation moves it OFF the switch: safe direction")
say("   30 N press: pad on the switch (switch stop rating UNCONFIRMED), board bends 0.4-0.7 mm (my plate formula), pad stress 30/12.6 = 2.4 MPa in TPU")
OUT["button"] = dict(pre_worst=(0.15 - wc, 0.15 + wc), pre_rss=(0.15 - rs, 0.15 + rs), k=(klo, kn, khi))

# ------------------------------------------------------------------ 6. plate edge over the lit arcs
say("\n== 6. TOP PLATE over the lit arcs: with the light definition's slots (M-1) the plate is NOT joined to the wall over 3 x 70 deg")
a_, Fp, wid = 36.0 - 31.5, 30.0, 10.0 + 2 * (36.0 - 31.5)
Ip = wid * 1.0 ** 3 / 12
d_ = Fp * a_ ** 3 / (3 * 1000 * Ip)
say("   30 N with a finger at r 36 (last pads at r 31.5): plate cantilever %.1f mm, width %.0f mm -> %.2f mm down at 60-70 C (definition: 'spans 5.5 mm, stiff')" % (a_, wid, d_))
say("   it lands on the tray's inner wall and baffles after 0.3 (foil 0.1 + 0.2): LEDs (top 53.0) keep about 0.5 - 0.3 = 0.2 mm under the press; nothing breaks")
OUT["plate_edge_mm"] = d_

# ------------------------------------------------------------------ 7. 45 N lift with the worst overlap: lip and skin
say("\n== 7. LIFT 45 N (shock included) through the cap (3.7)")
for ov in (1.15, 0.55):
    for n_ in (4, 2):
        F = 45.0 / n_
        ecc = (40.0 + 39.2) / 2 - (37.7 + ov / 2)
        m = F * ecc / 7.76
        sk = 6 * m / 0.8 ** 2
        say("   overlap %.2f, %d keys: %.1f N per key, lever to the skin %.2f mm; skin bending if it alone carried it %.0f MPa; with the definition's"
            " stop-wall help (peak 0.28 of it, decay 9 mm) %.1f MPa; bearing %.1f MPa" % (ov, n_, F, ecc, sk, 0.28 * sk, F / (ov * 7.76)))
say("   limit 12 MPa (shock, 110 C). The 0.8 skin is under R1's 1.0 mm MJF wall (brief 10.15: no wall under the process minimum)")

# ------------------------------------------------------------------ 8. height
say("\n== 8. HEIGHT (2): nominal 54.6 + 73.0 = 127.6")
tol = [0.10, 0.30, 0.30, 0.30, 0.10, 0.30, 0.30]
say("   upper-lid tolerances that add height: %s = %.2f; with the design glass +3.5: %.2f mm (limit 133.0); with the PETG tray at +-0.1: %.2f"
    % (tol, sum(tol), 127.6 + 3.5 + sum(tol), 127.6 + 3.5 + sum(tol) - 0.2))
say("   not in the definition's sum: bow of the 80 mm MJF plate (R1: flats over about 100 mm bow 0.3-0.8; an 80 mm cup much less, est. 0.1): 132.9")

# ------------------------------------------------------------------ 9. heat: pocket temperature with the sponge (architecture 5.9)
say("\n== 9. POCKET HEAT: architecture 5.9 Medium: 53 C, 0.32 W own + 0.51 W from the neck (13.9 mW/K from a 90 C fan board)")
A_b = math.pi * 0.026 ** 2
R_aer = 0.001 / 0.021 / A_b
Gout = (0.32 + 0.51) / (53.0 - 49.7)
for k_s, air in ((0.05, 0.2), (0.08, 0.2), (0.10, 0.2), (0.10, 0.0)):
    R_new = 0.0008 / k_s / A_b + air * 1e-3 / 0.028 / A_b
    G1 = 1 / (1 / 13.9e-3 - R_aer + R_new)
    for T0, Tfb, lab in ((53.0, 90.0, "Medium"), (56.0, 90.0, "Low")):
        dT = (G1 - 13.9e-3) * (Tfb - T0) / (0.25 + G1 + 3.7e-3)
        say("   sponge k %.2f W/m K, air %.1f mm: layer %.1f K/W (aerogel %.1f), path %.1f mW/K -> %s %.1f C (+%.2f K)" % (k_s, air, R_new, R_aer, G1 * 1e3, lab, T0 + dT, dT))
say("   head's loss to the air 0.25 W/K checked: top 5.0e-3 m2 x 24.7 + side 4.4e-3 x 10.6 + radiation 9.4e-3 x 7.3 = %.2f W/K" % (5.0e-3 * 24.7 + 4.4e-3 * 10.6 + 9.4e-3 * 7.3))

# ------------------------------------------------------------------ 10. thermal growth to 70 C
say("\n== 10. THERMAL GROWTH 20 -> 70 C (CTE PA12 1.0e-4, PETG 0.65e-4, FR-4 0.16e-4, TPU 1.8e-4 /K, est.)")
dT = 50
for lab, r, a1, a2 in (("cap bore r 38.5 vs board edge r 37.3", 37.9, 1.0e-4, 0.16e-4), ("cap bore vs USB socket (metal on FR-4)", 38.2, 1.0e-4, 0.16e-4),
                       ("cap bore vs PETG tray floor r 38.2", 38.3, 1.0e-4, 0.65e-4), ("TPU insert rim r 12 in the PA12 cone", 12.0, 1.8e-4, 1.0e-4)):
    say("   %-42s gap grows by %+.3f mm" % (lab, r * (a1 - a2) * dT * (1 if "TPU" not in lab else -1)))
say("   cap and base are the same nylon at nearly the same temperature: their fits do not change. Every radial gap to the board, socket and tray OPENS when hot.")
say("   TPU insert: 0.04 mm tighter in its cone; misfit strain 0.75 % against a buckling strain of the ring about 3.9 %: no snap-through, pre-travel shift < 0.02")

# ------------------------------------------------------------------ 11. M2 insert in the post with a flat
say("\n== 11. M2 INSERT next to the post's flat (6): hole 3.3, flat leaves 0.82 mm of nylon")
say("   the knurl of an M2 heat-set insert stands about 0.25-0.35 proud of the hole radius (est.: knurl dia about 3.9 for a 3.3 hole):"
    " the melt zone reaches 0.82 - 0.3 = about 0.5 mm from the flat: the flat bulges 0.1-0.3 (est.) into the 0.3 path of the cap's pads")
open(os.path.join(HERE, "hp_calc.txt"), "w").write("\n".join(LOG) + "\n")
json.dump(OUT, open(os.path.join(HERE, "hp_calc.json"), "w"), indent=1, default=float)
