#!/usr/bin/env python3
"""Concept B, "Four lines": the numbers behind concept_B.md. All results are calculations or estimates, nothing measured.
Frame as in the r4 model: r from the axis, z = 0 at the glass's outer surface at r 46, mm.   python3 concept_B_calc.py"""
from math import pi, sqrt, cos, sin, atan, tan, radians, log, degrees

ZC = -(sqrt(172**2 - 46**2))                      # centre height of the glass spheres
def go(r): return sqrt(172**2 - r*r) + ZC         # outer glass surface
def gi(r, t=3.0): return sqrt((172-t)**2 - r*r) + ZC  # inner glass surface
P = print
P("== 1. Glass and stack")
P(f"glass outer z: r46 {go(46):.2f}  r52 {go(52):.2f}  r61.5 {go(61.5):.2f}  r140.5 {go(140.5):.2f}")
P(f"glass inner z: r46 {gi(46):.2f}  r62 {gi(62):.2f}  r70 {gi(70):.2f}  r76 {gi(76):.2f}  r139 {gi(139):.2f}")
stack = [("head underside", 40.0), ("tray floor 1.8", 41.8), ("clearance, pad edge 0.4", 42.2), ("cell 5.2", 47.4),
         ("room to swell 1.1", 48.5), ("board 1.0", 49.5), ("switch 1.5 / glow seal", 52.0), ("cap 1.6 (top)", 53.6)]
for n, z in stack: P(f"   {n:26s} z {z:6.2f}")
top = 53.6
for pan, seat, dish in (("10 in", -75, -43), ("11 in", -73, -43), ("12 in", -71, -43), ("12.5 in", -69, -43)):
    P(f"   {pan:8s} step z {seat}: head top {top-seat:.1f} above the pan rim (limit 133); room under the dish {dish-seat:.0f}")
P(f"   finger room: under the head {40-27:.1f} at the neck, overhang {47-33:.1f}")
P(f"   swelling: 1.1 on 5.2 = {1.1/5.2*100:.0f} % (cell maker's rule 15 %)")
P(f"   cell corner r = {sqrt(35.1**2+26**2):.1f} in a tray of r 45.2; D-shaped space beside the cells {45.2-26.3:.1f} deep")

P("\n== 2. Air: areas (cm2) and speeds")
def cm2(x): return x/100
# intake gap at the drum foot, 12 ribs do not reach it
a_gap = 2*pi*61.5*(0.3-go(61.5))*cos(atan(61.5/(go(61.5)-ZC)))
P(f"fresh-air gap at the foot, r 61.5: height {0.3-go(61.5):.2f}, normal area {cm2(a_gap):.1f} (r4 19.5)")
a_under = (2*pi*52-12*4.0)*(10.2-1.6)     # above the O-ring, rib feet 4 wide
P(f"way in under the drum at r 52, above the O-ring, 12 rib feet x 4: {cm2(a_under):.1f} (17.7 or more)")
a_ann = pi*(46**2-41**2) - 12*1.6*(46-41)
P(f"ring between tube (r 41) and glass hole (r 46), 12 ribs: {cm2(a_ann):.1f} (12.4 in r4: kept, it makes the suction)")
capline = [(41, -9.3), (62, -13.4), (72.5, -17.2), (74, -18.0), (75.5, -16.77), (76, -17.03)]
def cap_z(r):
    for (r0, z0), (r1, z1) in zip(capline, capline[1:]):
        if r0 <= r <= r1: return z0+(z1-z0)*(r-r0)/(r1-r0)
for r in (47, 54, 62, 68, 72.5):
    gap = 169 - sqrt(r*r + (cap_z(r)-ZC)**2)
    P(f"   air slot at r {r}: gap {gap:.2f}, area {cm2(2*pi*r*gap):.1f}")
a_noz = 2*pi*75.7*2.0 - 12*1.5*2.0
P(f"nozzle: 2.0 at r 76, 12 ribs x 1.5: {cm2(a_noz):.2f} (r4 9.2); speed at Medium {3.9e-3/(a_noz*1e-6):.1f} m/s")
a_slots = 116*1.5*7.4
P(f"basket cone: 116 slots 1.5 x 7.4 = {cm2(a_slots):.1f} (r4 12.9); with 1.5 holes at 40 % open {0.40*pi*(50+41)*sqrt(81+49)/100:.1f}")
P(f"flat mesh disc, free part r < 50: {pi*50**2/100:.0f} (r4 mesh face 26)")
pl = pi*65**2/100
for depth, pitch in ((13, 5.0),):
    f = 2*depth/pitch; A = pl*f*0.95
    P(f"filter: disc r 65 = {pl:.0f}, pleats {depth} deep, pitch {pitch}: media {A:.0f} cm2 (r4 881); at 4.6 L/s hot: {4600/A:.1f} cm/s")
    v = 4.6e-3/(A*1e-4)*1000   # L/m2/s
    P(f"   carbon sheet 1,900 L/m2s at 200 Pa (maker's sheet): {200*v/1900:.0f} Pa; nanofibre polyester 11 Pa at 5.3 cm/s: {11*(4600/A)/5.3:.0f} Pa; together {200*v/1900+11*(4600/A)/5.3:.0f} Pa (r4 pack 45.8 + honeycomb 13.4)")
    P(f"   carbon: 167 g/m2 x {A/1e4:.3f} m2 = {167*A/1e4:.1f} g (r4 honeycomb block 14.0 g with its binder)")
P(f"lower plenum at r 50, 2.3 high: {cm2(2*pi*50*2.3):.1f} cm2; share of the flow that crosses it {(65**2-50**2)/65**2*100:.0f} %, {0.41*4.6e-3/(2*pi*50*2.3e-6):.1f} m/s")
P(f"chimney r 37.2: {pi*37.2**2/100:.1f}")
rings = [(6.0, 1.0), (12.0, 1.0), (18.0, 1.0), (24.0, 1.0), (30.0, 1.0)]
a_g = pi*31**2 - sum(2*pi*r*w for r, w in rings) - 3*1.6*(31-6) - 0
P(f"moulded finger grille r 31, 5 rings 1.0 wide with 5.0 gaps, 3 spokes: {cm2(a_g):.1f} open (r4 23.1)")
for n, w, h in ((36, 1.2, 4.5),):
    a = (2*pi*56 - n*w)*h
    P(f"exhaust seam: {n} vanes x {w}, gap {h} square to the flow, mid r 56: {cm2(a):.1f} (r4 13.8); vanes block {n*w/(2*pi*56)*100:.0f} %; {4.6e-3/(a*1e-6):.1f} m/s at Medium")
    P(f"   height of the opening on the face {h/cos(radians(30)):.1f}: z 18.45 to {18.45+h/cos(radians(30)):.2f}; pitch of the vanes {2*pi*58.5/n:.1f}")
P(f"leak of fresh air past the chimney (gap 0.3, 14 long, 85 Pa): {2*pi*0.0389*(0.3e-3)**3*85/(12*2.0e-5*0.014)*1000:.2f} L/s of 4")

P("\n== 3. Heat in the head (three-node balance; checked on r4 first)")
def head(R_top, h_side, R_neck, Q, Gneck, Tneck, foil, sp, G_int, extra_shell=0.0, Tn2=70.):
    s = {"Low": 55/47, "Medium": 1.0, "High": 37/47}[sp]
    Ta = [25+(t-25)*s for t in (47, 54, 63)]
    At, As, Au = pi*R_top**2*1e-6, 2*pi*R_top*h_side*1e-6, pi*(R_top**2-R_neck**2)*1e-6
    G = [(24.7*At, Ta[0]), (10.6*As, Ta[1]), (9.6*Au, Ta[2]), (0.9*6.6*(At+As), 27.), ((0.1 if foil else 0.9)*7.3*Au*0.8, 25+(60-25)*s),
         (extra_shell, Tn2)]
    Gs = sum(g for g, _ in G); GT = sum(g*t for g, t in G)
    # pack: Q + Gneck (Tneck-Tp) = Gint (Tp-Ts); shell: Gint (Tp-Ts) = Gs Ts - GT
    # solve
    a = Gneck+G_int
    # Tp = (Q+Gneck*Tn+Gint*Ts)/a ; Gint*Tp + GT = (Gs+Gint) Ts
    Ts = (G_int*(Q+Gneck*Tneck)/a + GT)/(Gs+G_int-G_int**2/a)
    Tp = (Q+Gneck*Tneck+G_int*Ts)/a
    return Tp, Ts, Gneck*(Tneck-Tp)
ref = {"Low": (0.17, 93, 56), "Medium": (0.32, 89, 53), "High": (0.89, 90, 53)}
P("   r4 check (project's own answer in brackets):")
off = {}
for sp, (q, tn, want) in ref.items():
    tp, ts, qn = head(41, 17.6, 28, q, 0.0176, tn, True, sp, 0.34)
    off[sp] = want-tp
    P(f"   {sp:7s} pocket {tp:.1f} ({want}); shell {ts:.1f}; heat from below {qn:.2f} W")
def b_case(sp, texh, drv, w9, tmot, pad, stepup=0.0, buckr=0.0):
    I = w9/7.4
    i2r = I*I*0.31                      # two cells 2x75, two protection boards 2x27, leads, plugs, tracks (est., mOhm)
    q = drv + i2r + 0.10 + 0.03 + stepup + buckr   # + controller and light + 3.3 V step-down
    A = pi*31**2*1e-6
    U = 1/(1/3.7 + 0.003/0.045) if pad else 1/(1/11.0 + 0.0004/0.2)   # still air 11-13 mm: 2.7-3.5 + radiation 7 (0.7 with foil)
    g = U*A + 0.0085                    # + three motor leads of copper, 0.33 mm2, 45 mm
    tn = (22*(texh-2)+8*tmot)/30
    tp, ts, qn = head(47, 13.6, 33, q, g, tn, False, sp, 0.30, 0.008, texh-4)
    P(f"   {sp:7s} board {q:.2f} W (battery {I:.2f} A); pocket {tp:.1f}, with r4's offset {tp+off[sp]:.1f}; shell {ts:.1f}; from below {qn:.2f} W")
rows = (("Low", 80, 0.26, 2.10, 82), ("Medium", 72, 0.35, 3.32, 77), ("High", 62, 0.65, 7.16, 72))
P("   concept B, one board, two cells in series, no step-up, foil-faced pad under the cells:")
for r in rows: b_case(*r, True)
P("   the same without the pad (only 0.4 mm of glue):")
for r in rows: b_case(*r, False)
P("   the same with the pad, but with r4's 9 V step-up on the one board:")
b_case("Medium", 72, 0.35, 3.32, 77, True, 0.31, 0.11); b_case("Low", 80, 0.26, 2.10, 82, True, 0.21, 0.11)

P("\n== 4. Energy")
E = 2*1.0*3.7
for sp, w9, r4 in (("Low", 2.10, 2.0), ("Medium", 3.32, 1.2), ("High", 7.16, 0.7)):
    pb4 = {"Low": 0.67*3.7, "Medium": 1.08*3.7, "High": 2.0*3.7}[sp]
    I = w9/7.4; pb = w9 - (0.11 if sp else 0) + I*I*0.31 + 0.13
    P(f"   {sp:7s} from the battery {pb:.2f} W (r4 {pb4:.2f}); run time about {r4*pb4/pb*E/(1.92*3.7):.1f} h (r4 {r4}); {I*1000/1000:.2f} C")

P("\n== 5. Loads")
m = dict(glass=528, rim=0, lower=0)
rim = [(122,-77),(124.5,-77),(124.5,-75),(135.5,-75),(135.5,-73),(145.5,-73),(145.5,-71),(154.5,-71),(154.5,-69),(163.7,-69),(164.5,-68.2),
       (164.5,-66.4),(155,-65.6),(146,-65.0),(143,-63.4),(137.6,-62.4),(140.5,go(140.5)),(139,gi(139)),(136.6,gi(136.6)),(134.5,-70.6),(124,-73.0),(122,-74.2)]
A2 = 0; Mr = 0
for (x0,y0),(x1,y1) in zip(rim, rim[1:]+rim[:1]):
    c = x0*y1-x1*y0; A2 += c; Mr += c*(x0+x1)
A = abs(A2)/2; rc = abs(Mr/6)/A
V = 2*pi*rc*A/1000
P(f"rim section {A:.0f} mm2 at r {rc:.0f}: {V:.0f} cm3, {V*1.12:.0f} g of silicone (r4 rim with its silicone 372 g)")
W = 1.15*9.81 + 24*pi*0.150**2
q = W/(2*pi*0.158); EI = 2.8e6*(4.6e-3)**3/12
P(f"droop of the brim on a 12.5 in pan (cantilever 17, mean 4.6 thick, 2.8 MPa, no hoop help): {q*0.017**3/(3*EI)*1000:.2f} mm")
F0 = 60.
P(f"clamp {F0:.0f} N: body slips on the glass at {0.4*F0*0.052+0.25*F0*0.0755:.1f} N m; the lid slips on the pan at about 1.1 (audit) x {1.15/1.456:.2f} = {1.1*1.15/1.456:.1f}")
tq = 0.25*F0*0.0755
P(f"drag of the glass on the cap {tq:.1f} N m = {tq/0.0385:.0f} N on the latch at r 38.5; 5 N m on it: {5/0.0385:.0f} N")
P(f"bayonet: 3 lugs 14 x 3.0, 1.6 proud, load {F0+45*0.8:.0f} N: bearing {(F0+36)/(3*14*1.3):.1f} MPa, shear {(F0+36)/(3*14*3.0):.1f} MPa (limit 3 long, 12 short)")
P(f"latch tongue 14 long, 1.6 thick, 1.6 travel: strain {1.5*1.6*1.6/14**2*100:.1f} %; force {3*1700*(12*1.6**3/12)*1.6/14**3:.1f} N")
P(f"three M3 screws in nylon, 8 engaged: load each {45*0.8/3:.0f} N")
P("\n== 6. Mass (g)")
mass = dict(glass=528, rim=round(V*1.12), o_ring=round(2*pi**2*52*4/1000*1.2,1), filter_cap=42, basket=46, mesh=9, filter=46, lower=44, upper=62, wheel=10.5,
            motor=16.6, screws=3.5, cells=2*20, pad=2, board=17, glow_seal=11, top_cap=10, sensor=1)
P("   prototype:", mass, "total", round(sum(mass.values())), "(r4 1,456)")
P("\n== 7. Fire stop")
P(f"filter as a heat store: 24 g x 1.3 J/gK = {24*1.3:.0f} J/K against {4.6*1.0:.1f} W/K of gas flow: time constant {24*1.3/4.6:.0f} s")
for dT in (150, 300):
    # gas after filter 70 + dT(1-exp(-t/7)), bead tau 4 s; time to 110 C
    t = 0; Tb = 70.; dt = 0.01
    from math import exp
    while Tb < 110 and t < 60:
        Tg = 70 + dT*(1-exp(-t/6.8)); Tb += (Tg-Tb)*dt/4.0; t += dt
    P(f"   fire gas {dT} K hotter at the filter: bead at 110 C after {t:.1f} s (bead 4 s time constant, est.)")
