"""rh_calc.py: review of R4_head.md / R4_head_light_port.md: own recomputation of the key numbers.
Run:  python3 proto/docs/r4/review/R4_head/rh_calc.py   (a few seconds; numpy only)
Writes rh_calc.txt next to this file. Every input is typed from the definitions; nothing is imported from their scripts."""
import math, os
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rh_calc.txt")
L = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s); L.append(s)

# ------------------------------------------------------------------ A. height
say("== A. height (R4_head 2)")
tol = dict(glass=3.5, hub=0.10, lower_drum=0.30, drum_top=0.30, base=0.30, board=0.10, tray_pad=0.30, plate=0.30)
wc = 127.6 + sum(tol.values())
say("  worst case, design glass: 127.6 + %.2f = %.2f mm (limit 133.0, margin %.2f)" % (sum(tol.values()), wc, 133.0 - wc))
say("  with the most unfavourable glass (+4.226 instead of +3.5): %.2f mm" % (wc - 3.5 + 4.226))
say("  note: the TPU button rim is printed 0.1 large on a cone of 0.8 radial per 1.0 height: it sits up to %.3f proud unless the lips pull it down" % (0.1 * 1.0 / 0.8))

# ------------------------------------------------------------------ B. hooked overlap with tolerances (brief 10.31 item 1: 0.8 or more)
say("\n== B. hooked overlap key over lip (R4_head 3.2; brief 10.31 item 1 asks 0.8 or more with both prints at their worst)")
nom = 38.85 - 37.7
say("  nominal %.2f mm" % nom)
for label, dr in (("MJF +-0.3 on a diameter (+-0.15 on each radius)", 0.15), ("MJF +-0.3 on the radius itself", 0.30)):
    worst = nom - 2 * dr
    say("  %s: both prints worst %.2f mm" % (label, worst))
    for shift, why in ((0.3 * math.cos(math.radians(54.5)), "cap pushed 0.3 to the left by the latch (keys at 54.5/305.5 deg)"),
                       (0.3, "cap shifted 0.3 straight away from one key"), (0.6, "pinch with the worst fit (definition 3.8)")):
        say("      + %s: %.2f mm" % (why, worst - shift))

# ------------------------------------------------------------------ C. latch: does the tooth hold the cap against an opening twist?
say("\n== C. latch (R4_head 3.5): curved spring bar r 35.7-37.3 from 218.4 to 180 deg, tooth in the cap's slot at 180 deg")
def curved_compliance(E, rc=36.5, t=1.6, h=10.0, a_root=218.4, a_tip=180.0, P=(-38.45, 0.0), n=400):
    """2x2 compliance at the contact point P (x, y) of a curved cantilever (centreline radius rc) fixed at a_root.
    In-plane bending (I = h t^3/12) and axial (A = h t); Castigliano, numeric."""
    I, A = h * t ** 3 / 12.0, h * t
    th = np.radians(np.linspace(a_tip, a_root, n)); ds = rc * abs(np.radians(a_root - a_tip)) / (n - 1)
    C = np.zeros((2, 2))
    for k in range(n):
        cx, cy = rc * math.cos(th[k]), rc * math.sin(th[k])
        tx, ty = -math.sin(th[k]), math.cos(th[k])                     # tangent
        m = np.array([-(P[1] - cy), (P[0] - cx)])                      # moment per unit force (Fx, Fy)
        nrm = np.array([tx, ty])                                       # axial force per unit force
        w = 0.5 if k in (0, n - 1) else 1.0
        C += w * ds * (np.outer(m, m) / (E * I) + np.outer(nrm, nrm) / (E * A))
    return C
P = (-38.45, -2.0)          # contact on the tooth's counter-clockwise flank: r 38.45 (middle of 37.7..39.2), 2 mm from the tooth's centre
say("  contact point (x, y) = (%.2f, %.2f); root of the bar at (%.2f, %.2f): the cap's push (+y) passes %.1f mm outboard of the root"
    % (P[0], P[1], 36.5 * math.cos(math.radians(218.4)), 36.5 * math.sin(math.radians(218.4)), abs(P[0] - 36.5 * math.cos(math.radians(218.4)))))
for E in (1700.0, 1000.0):
    C = curved_compliance(E); K = np.linalg.inv(C)
    u = np.array([0.0, 1.0])                 # tooth carried with the slot, purely in +y (the cap's opening direction at 180 deg)
    F = K @ u                                # force the slot flank must give to carry it there
    say("  E %.0f MPa: to move the tooth with the slot the flank must push (Fx %.1f, Fy %.1f) N per mm: outward share Fx/Fy %.3f"
        % (E, F[0], F[1], -F[0] / F[1]))
    need = math.degrees(math.atan(-F[0] / F[1]))
    say("     a flank tilted back by alpha with friction angle phi holds only if alpha + phi >= %.1f deg" % need)
    for mu in (0.10, 0.20, 0.30):
        phi = math.degrees(math.atan(mu))
        say("       mu %.2f (phi %.1f deg): with the drawn 5 deg rake alpha + phi = %.1f deg -> %s" % (mu, phi, 5 + phi,
            "holds" if 5 + phi >= need else "SLIPS: the tooth is pulled out of the slot"))
# torque at which the tooth has slid out (slip mode, quasi-static): tooth on the flank, flank pushes N n + friction
def escape_torque(E, mu, alpha_deg=5.0, depth=1.5, pre=0.4):
    C = curved_compliance(E); K = np.linalg.inv(C)
    a = math.radians(alpha_deg)
    n_f = np.array([-math.sin(a), math.cos(a)])          # flank normal on the tooth: +y with an outward (-x) tilt
    t_in = np.array([math.cos(a), math.sin(a)])          # along the flank, inward (+x)
    # tooth displaced inward by xi along the flank (plus the slot's motion s along +y); bar force on the tooth = -K u
    # equilibrium on the tooth: N n_f - mu N t_in(friction opposes inward slip) + preload pushes outward = K u
    # slip just reaching 'depth + pre': solve for N with u = s e_y + (depth+pre) t_in, s free
    xi = depth + pre
    # unknowns s, N:  K (s e_y + xi t_in) = N (n_f - mu t_in)
    A = np.column_stack([K @ np.array([0.0, 1.0]), -(n_f - mu * t_in)])
    b = -K @ (xi * t_in)
    s, N = np.linalg.solve(A, b)
    return N, s
for E in (1700.0, 1000.0):
    for mu in (0.10, 0.30):
        N, s = escape_torque(E, mu)
        if N > 0:
            say("  E %.0f, mu %.2f: tooth leaves the slot at flank force %.1f N = %.2f N m on the cap (cap turned %.2f mm)"
                % (E, mu, N, N * 0.03845, s))
        else:
            say("  E %.0f, mu %.2f: tooth cannot be pulled out by the twist (self-locking)" % (E, mu))
for alpha in (20.0, 25.0, 30.0):
    C = curved_compliance(1000.0); F = np.linalg.inv(C) @ np.array([0.0, 1.0]); need = math.degrees(math.atan(-F[0] / F[1]))
    say("  rake %.0f deg: holds with no friction at all: %s (needs %.1f)" % (alpha, alpha >= need, need))
say("  requirement: 5 N m without damage either way (10.19 item 1); the drum is locked with up to 1.0 N m (1.3 hot) by a hand on the cap (10.28)")

# ------------------------------------------------------------------ D. stops and tooth stress at 5 N m (definition 3.7)
say("\n== D. stop faces and tooth at 5 N m")
F5 = 5000.0 / 38.3
say("  5 N m at r 38.3 = %.1f N; stop faces 4 x 1.15 x 5.0: %.1f MPa (four), %.1f MPa (two)" % (F5, F5 / (4 * 5.75), F5 / (2 * 5.75)))
say("  tooth bearing 1.3 x 10: %.1f MPa; bar section 16 mm2 at the root, with the %.1f mm offset of the push: bending %.0f MPa (not tension only)"
    % (F5 / 13.0, 9.85, F5 * 9.85 / (10 * 1.6 ** 2 / 6)))

# ------------------------------------------------------------------ E. button membrane, axisymmetric stepped plate (finite differences)
say("\n== E. TPU button insert: stiffness of the section as drawn (R4_head 5) against the definition's rigid-centre model")
def plate_k(sections, a, E, nu=0.48, load_r=None, rigid_r=0.0, n=2400):
    """Clamped circular plate (outer radius a), thickness by sections [(r_to, t)], point load at the centre (load_r None)
    or uniform pressure over r < load_r. rigid_r: a rigid centre of that radius (slope 0 inside). Returns centre deflection per N.
    Solves the slope psi(r) from  d/dr( D (psi' + nu psi/r) ) + (dD/dr) * 0 ... via the exact first-integral form:
       D (psi'' + psi'/r - psi/r^2) + D' (psi' + nu psi/r) = Q(r)   with Q = -P_enclosed / (2 pi r)."""
    r = np.linspace(1e-4, a, n); h = r[1] - r[0]
    def thick(x):
        for rt, t in sections:
            if x <= rt + 1e-9: return t
        return sections[-1][1]
    Dv = np.array([E * thick(x) ** 3 / (12 * (1 - nu * nu)) for x in r])
    dD = np.gradient(Dv, h)
    def Penc(x):
        if load_r is None: return 1.0
        return min(1.0, (x / load_r) ** 2)
    Q = np.array([-Penc(x) / (2 * math.pi * x) for x in r])
    M = np.zeros((n, n)); b = np.zeros(n)
    for i in range(n):
        if i == 0 or i == n - 1 or r[i] <= rigid_r:
            M[i, i] = 1.0; b[i] = 0.0; continue
        D_, d_ = Dv[i], dD[i]; x = r[i]
        M[i, i - 1] += D_ * (1 / h ** 2 - 1 / (2 * h * x)) - d_ / (2 * h)
        M[i, i] += D_ * (-2 / h ** 2 - 1 / x ** 2) + d_ * nu / x
        M[i, i + 1] += D_ * (1 / h ** 2 + 1 / (2 * h * x)) + d_ / (2 * h)
        b[i] = Q[i]
    psi = np.linalg.solve(M, b)
    w = np.cumsum(psi[::-1])[::-1] * h          # w(r) = integral from r to a of psi
    return abs(w[0])
a = 11.5
drawn = [(2.0, 0.55), (6.0, 0.45), (11.5, 0.60)]
for E in (26.0, 45.0, 70.0):
    c_rigid = plate_k([(11.5, 0.6)], a, E, rigid_r=6.0)
    c_pt = plate_k(drawn, a, E)
    c_fing = plate_k(drawn, a, E, load_r=5.0)
    say("  E %2.0f MPa: rigid centre r 6 (definition's model) k %.2f N/mm | section as drawn, point load k %.2f | finger over r 5 k %.2f N/mm"
        % (E, 1 / c_rigid, 1 / c_pt, 1 / c_fing))
for E, t_ring, sw in ((26.0, 0.5, 1.6), (45.0, 0.6, 1.6), (70.0, 0.7, 1.6), (26.0, 0.5, 2.5), (70.0, 0.7, 2.5)):
    sec = [(2.0, t_ring - 0.05), (6.0, t_ring - 0.15), (11.5, t_ring)]
    k = 1 / plate_k(sec, a, E, load_r=5.0)
    say("  ring %.1f thick, E %2.0f, switch %.1f N: membrane k %.2f N/mm, force at the click (0.40 travel) %.2f N" % (t_ring, E, sw, k, sw + 0.4 * k))
say("  requirement 2 to 4 N (10.19 item 2)")

# ------------------------------------------------------------------ F. foot under the lift (brief 10.31 item 1)
say("\n== F. the base's foot carries the lift (10.31 item 1): 1.5 thick, overhang from the collar's edge r 35.2 to r 40.0")
for F_tot, label in ((45.0, "45 N (1.4 kg x shock 3, as the brief's lift case)"), (13.7, "1.4 kg static")):
    for b_fing in (15.0, 25.0):
        per_side = F_tot / 2
        lever = 38.5 - 35.2
        M = per_side * lever                              # N mm over a width b
        sig = 6 * M / (b_fing * 1.5 ** 2)
        say("  %s, two hands, load at r 38.5 over %.0f mm each side: %.1f MPa at the collar's edge" % (label, b_fing, sig))
say("  10.15: no nylon cantilever under 2.0 mm that carries a service load; 12 MPa in a shock; 3 MPa for long")
for t in (2.0, 2.5):
    say("  foot %.1f thick, 45 N over 15 mm a side: %.1f MPa" % (t, 6 * 22.5 * 3.3 / (15 * t * t)))

# ------------------------------------------------------------------ G. white LEDs in parallel on one current-sink port
say("\n== G. four white LEDs in parallel on one AW9523B port (10 mA), each with 33 ohm, anodes on +3.3 V (board DESIGN H)")
nVt = 3.5 * 0.0257          # InGaN ideality about 3 to 4 (est.)
for I_mean in (0.0025, 0.005):
    rd = nVt / I_mean + 10.0
    for dV in (0.05, 0.10, 0.15):
        dI = dV / (33.0 + rd)
        hi, lo = I_mean + dI / 2, I_mean - dI / 2
        say("  %.1f mA mean, Vf spread %.2f V: dynamic r %.0f ohm, current %.2f to %.2f mA: brightest/darkest LED %.2f to 1 (est.)"
            % (I_mean * 1000, dV, rd, lo * 1000, hi * 1000, hi / lo))
say("  plus the LEDs' own intensity spread within one bin (often 1.3 to 1.6 to 1, est.)")

# ------------------------------------------------------------------ H. brightness (light-port A4)
say("\n== H. brightness at 2.5 mA (light-port A4)")
I_led = 0.180; phi = math.pi * I_led; out = 4 * phi * 0.026; area = 47e-3 * 2.0e-3
say("  4 x %.3f lm x 2.6 %% = %.4f lm over %.0f mm2: %.0f cd/m2 (Lambertian)" % (phi, out, area * 1e6, out / (math.pi * area)))

# ------------------------------------------------------------------ I. M2 flat head in the PETG lug
say("\n== I. M2 x 6 flat head 92125A052 in a 1.3 mm PETG lug (light-port A6; R13: 0.15 to 0.2 N m into a brass insert)")
for T in (0.05, 0.10, 0.15):
    Fp = T / (0.2 * 0.002)
    A_csk = math.pi / 4 * (4.0 ** 2 - 2.4 ** 2)
    say("  %.2f N m: preload %.0f N on the countersink (projected %.1f mm2): %.0f MPa in PETG (yield about 50 at 23 C, est. 20 to 30 at 65 C)"
        % (T, Fp, A_csk, Fp / A_csk))

# ------------------------------------------------------------------ J. plate edge in the lit arcs
say("\n== J. top plate in the lit arcs: the window slot cuts the plate from the wall over 3 x 70 = 210 deg")
say("  plate joined to the wall over %.0f deg of 360 (two bridges of 20, the back 110)" % (20 + 20 + 110))
Lc = 37.6 - 31.3
for b in (10.0, 15.0):
    I_ = b * 1.0 ** 3 / 12
    say("  30 N at the plate's edge, segment NOT carrying it: cantilever %.1f mm from the outermost pad ring (r 31.3), width %.0f: %.1f mm (E 1000)"
        % (Lc, b, 30 * Lc ** 3 / (3 * 1000 * I_)))
    say("  30 N mid-way, plate resting on the segment at r 37.6: %.2f mm (clearance to baffles and the tray wall 0.3)" % (30 * Lc ** 3 / (48 * 1000 * I_)))

open(OUT, "w").write("\n".join(L) + "\n")
print("written", OUT)
