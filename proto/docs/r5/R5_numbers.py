"""Numbers behind R5_DESIGN.md, revision B (after the challenge). Run: python3 R5_numbers.py
Section 11 holds the checks added to close the challenge (R5_challenge.md); several formulas there are the challenger's own, re-run on the corrected sizes.
Hand-calculation level (calc / est.), not simulation. Sizes come from R5_geom.py.
The battery balance and the fire-stop delay use the same small models as judge_air_checks.py, so the figures compare with the judges' tables."""
from math import pi, sqrt, cos, sin, tan, radians, hypot, log
from R5_geom import *
def P(*a): print(*a)

P("== 1 STACK (z from the glass top at the hole; + 73.0 = above the rim of a 10 in pan)")
rows = [("glass top at the hole", 0.0), ("drum top", Z_DRUM_TOP), ("underside of the head", Z_HEAD_UNDER), ("head floor, top", Z_FLOOR),
        ("pack pocket, top = board underside", Z_BOARD0), ("board, top", Z_BOARD1), ("room for board parts, top", Z_SEAL0), ("glow seal web, top", Z_CAP0), ("top cap, top", Z_TOP)]
for n, z in rows: P(f"  {n:38s} z {z:5.1f}   {z+SEAT:6.1f}")
for (a, b, zs), pan in zip(SEATS, PANS): P(f"  on a {pan:7s} pan: top {Z_TOP - zs:.1f} above the pan rim, room under the basket {Z_BK_DISH - zs:.1f}")
WORST = 3.7 + 0.3 + 0.3 + 0.3 + 0.2
P(f"  worst case: {Z_TOP+SEAT:.1f} + glass at its tallest 3.7 (thickness now 3.4 at most, was 4.2: about 0.5 less, est.) + lower body 0.3 + upper body 0.3 + cap and lugs 0.3 + top cap and seal 0.2 = {Z_TOP+SEAT+WORST:.1f} (limit 133.0)")
P(f"  finger gap: {Z_HEAD_UNDER-Z_DRUM_TOP:.1f} all round, {SCOOP_ROOF-Z_DRUM_TOP:.1f} at the two raised sides (open saddle, rise {SCOOP_EDGE_RISE}); overhang {R_HEAD-R_NECK:.0f}; roof {ROOF_T} thick")
P(f"  pack: pocket {POCKET} - pad squeezed {PAD_SQ} - cell {CELL_T_NEW} = {POCKET-PAD_SQ-CELL_T_NEW:.1f} free when new ({(POCKET-PAD_SQ-CELL_T_NEW)/CELL_T_NEW*100:.0f} %), {POCKET-PAD_SQ-CELL_T_OLD:.1f} at the maker's cycled maximum {CELL_T_OLD} ({(POCKET-PAD_SQ-CELL_T_OLD)/CELL_T_NEW*100:.0f} %); maker's rule 15 % = {0.15*CELL_T_NEW:.2f}")
P(f"  pack corner circle: two cells 34.5 wide side by side, 53 + 3 long: dia {2*hypot(34.75, 28):.1f} in a bowl of dia {2*R_BOWL}")
P(f"  nozzle lip top z {Z_NOZ_LIP:.2f}; glass underside there {gu(R_NOZ):.2f}; glass slope {GL_SLOPE*180/pi:.1f} deg")

P("== 2 FLOW AREAS cm2 (keep = audit 3.1 / fix_final)")
A = {}
slope61 = radians(20.9)
A['foot'] = 2*pi*R_DRUM*(Z_FOOT - go(R_DRUM))*cos(slope61)/100
A['deck'] = (2*pi*R_FEET - N_FEET*D_FOOT)*(Z_DECK0 - (go(R_FEET)+GK_T))/100
ring_gross = pi*(GK_RIN**2 - R_SPIG_O**2)/100; fins = N_FIN*FIN_T*(GK_RIN-R_SPIG_O)/100
A['ring'] = ring_gross - fins
A['slot_in'] = (2*pi*R_FLANGE*((gu(46)-GK_T) - (Z_SPIG_END+FLANGE_H)) + pi*(GK_RIN**2-R_FLANGE**2))/100   # turn above the tube-end flange: cylinder r 42 from the flange top to the gasket, plus the part of the ring already outside r 42
A['slot_out'] = 2*pi*GK_RIN*((gu(46)-GK_T) - slot_floor(GK_RIN))/100          # cylinder r 44.5 from the slot floor to the gasket
A['noz'] = (2*pi*R_NOZ - N_RIB*RIB_T)*NOZ_GAP/100
slot1 = SLOT_W*SLOT_L - (4-pi)/4*SLOT_W**2
A['basket'] = N_SLOT*slot1/100
web_in = 2*pi*(R_CONE_I+0.9)/N_SLOT - SLOT_W
MESH_OPEN = ((25.4/40-0.25)/(25.4/40))**2                                    # 40 mesh, wire 0.25
A['mesh'] = pi*R_CONE_O**2*MESH_OPEN/100                                      # only the mesh inside r 50 lies over the slots
A['under'] = 2*pi*R_CONE_O*(-31.6+34.3)/100/(1-(R_CONE_O/R_PACK)**2)           # spreading under the filter: cylinder r 50, 2.7 high, carries 44 % of the air
gap_clean = (-(13.5+CAP_FLOOR_T)) - Z_PACK_TOP
ent = (2*pi*R_CHIM_I*gap_clean - 2*POST_W*gap_clean)/100; frac = 1-(R_CHIM_I/R_PACK)**2      # the cross beam lies in the shadow of the posts
A['clean'] = ent/frac
A['chimney'] = (pi*R_CHIM_I**2 - 2*(POST_W*POST_T+POST_RIB_T*POST_RIB_D) - 2*6*EAR - 2*POST_W*LEDGE)/100
R_GR_IN = 24.0; N_GR_RIB = 36                                                 # inside r 24: rings and spokes, 60 % open; r 24 to 35: 36 radial ribs 1.5 thick joined to the bellmouth
A['grille'] = (pi*R_GR_IN**2*GRILLE_OPEN + pi*(R_GRILLE**2-R_GR_IN**2) - N_GR_RIB*1.5*(R_GRILLE-R_GR_IN))/100
A['eye'] = pi*(R_EYE**2 - 15**2)/100
A['vent'] = 22*(2*pi*LIP_IN[0]/N_VANE - VANE_T)*VENT_W/100       # revision C: 22 of 36 passages open
KEEP = dict(foot=19.5, deck=17.7, ring=12.4, slot_in=16.8, slot_out=16.8, noz=9.1, basket=12.9, mesh=26, under=12.9, clean=14.4, chimney=None, grille=23.1, eye=14.2, vent=13.0)
for k, v in A.items(): P(f"  {k:9s} {v:6.2f}   keep {KEEP[k]}")
P(f"  ring: gross {ring_gross:.2f} less {N_FIN} fins {fins:.2f}; clean entry {ent:.2f} for {frac*100:.0f} % of the air, gap {gap_clean:.1f} high")
P(f"  basket: {N_SLOT} slots {SLOT_W} x {SLOT_L}, {slot1:.1f} mm2 each; web at the inner end {web_in:.2f} (steel print needs 1.5)")
P(f"  vent: face height {DZ_VENT:.2f}; lips {hypot(LIP_OUT[0]-LIP_IN[0], LIP_OUT[1]-LIP_IN[1]):.1f} long; vane pitch at the face {2*pi*R_DRUM/N_VANE:.1f}; blocked {N_VANE*VANE_T/(2*pi*LIP_IN[0])*100:.0f} %")
P(f"  vent lower lip is {LIP_OUT[1]-Z_FOOT:.1f} above the fresh-air gap (r4 18.2)")
for Q, lab in ((3, 'Low'), (4, 'Medium'), (6, 'High')): P(f"  {lab}: nozzle {Q/1000/(A['noz']/1e4):.1f} m/s, vent {Q*1.25/1000/(A['vent']/1e4):.1f} m/s (fume flow x 1.25 with the fresh air), ring {Q*0.9/1000/(A['ring']/1e4):.1f} m/s (est.)")

P("== 3 FILTER")
field = pi*(R_PACK/1000)**2*0.96
for name, t, c, perm in (("carbon cloth, maker's sheet (1000 L/m2s at 200 Pa, 310 g/m2)", 2.1, 310, 200/1.0), ):
    Am = field*2*(PACK_H-t)/PLEAT_PITCH + field*2*t/PLEAT_PITCH*0.5
    for lab, Q in (("Medium", 5.1), ("High", 5.8)):
        u = Q/1000/Am; ch = (PLEAT_PITCH-2*t)/2; uch = Q/1000/field*PLEAT_PITCH/ch
        dpc = 2*12*2.1e-5*0.010*uch/(ch*1e-3)**2/2
        P(f"  {name}: {N_PLEAT} pleats, {Am*1e4:.0f} cm2, carbon {Am*c:.1f} g, {lab}: cloth {u*perm:.0f} + channels {dpc:.0f} = {u*perm+dpc:.0f} Pa (r4 model: 56.7 at Medium)")
P("  fallback: r4's own polyester pleat pack, dia 134 x 10, 878 cm2, fits the same frame (no carbon): 43.8 Pa at Medium (r4 model)")

P("== 4 LEAKS (flat gap, laminar)")
def leak(w, g, L, dp): return w*1e-3*(g*1e-3)**3*dp/(12*2.1e-5*L*1e-3)*1000
for g in (0.3, 0.4, 0.5): P(f"  chimney in spigot without the small ring, 8 long, 75 Pa, gap {g}: {leak(2*pi*36.9,g,8,75):.2f} L/s of 4")

P("== 5 CAP AS A BEAM: glass, rim and gasket hang on the 12 rib tips at r 75.5")
def defl(F, t, E, a=75.5, b=36.7, nu=0.4, n=4000):
    D = E*t**3/12/(1-nu**2); k = F/(4*pi*D)
    part = lambda r: k*r*log(r); dpart = lambda r: k*(log(r)+1)
    a11, a12, b1 = b, 1/b, -part(b)
    a21, a22, b2 = 1+nu, (-1/a**2)+nu/a**2, -(dpart(a)+nu*part(a)/a)
    det = a11*a22-a12*a21; C1 = (b1*a22-a12*b2)/det; C2 = (a11*b2-b1*a21)/det
    w = 0; dr = (a-b)/n
    for i in range(n):
        r = b+(i+.5)*dr; w += (C1*r+C2/r+part(r))*dr
    return abs(w)
# 12 ribs 1.6 x 4.0 under a 2.2 floor: equivalent plate thickness from the T-section stiffness per rib pitch at mid radius
pitch = 2*pi*56/12; tf, tw, hw = CAP_FLOOR_T, 1.6, 4.0
Aa = pitch*tf + tw*hw; yb = (pitch*tf*tf/2 + tw*hw*(tf+hw/2))/Aa
I = pitch*tf**3/12 + pitch*tf*(yb-tf/2)**2 + tw*hw**3/12 + tw*hw*(tf+hw/2-yb)**2
teq = (12*I/pitch)**(1/3)
P(f"  floor {tf} with 12 ribs {tw} x {hw}: equal to a plain plate {teq:.2f} thick in the radial direction")

P("== 6 MASS g")
def shell(a, t, rho): return a*t*rho/1000
def revolve(poly, rho):
    a = cx = 0
    for (x1, y1), (x2, y2) in zip(poly, poly[1:]+poly[:1]):
        c = x1*y2-x2*y1; a += c/2; cx += (x1+x2)*c/6
    cx /= a; return 2*pi*cx*abs(a)*rho/1000, abs(a)
m = {}
capA = 2*pi*(RO-TG/2)*(sqrt((RO-TG/2)**2-R_HOLE**2) - sqrt((RO-TG/2)**2-R_EDGE**2))
m['1 glass'] = shell(capA, TG, 2.5)
m['2 rim'], rimA = revolve(RIM, 1.15)
m['3 hole gasket'] = (2*pi*49*1.5*18 + N_COL*pi/4*(COL_OD**2-COL_ID**2)*COL_H)*1.1/1000
m['4 cap'] = (pi*(75.5**2-R_CHIM_I**2)*CAP_FLOOR_T + 2*pi*35.5*2.5*21 + 2*pi*72*2.1*8 + 12*1.6*4*29 + 12*1.5*1.2*4)*1.01/1000
bk_area = 2*pi*74.6*14.2 + pi*(74.6**2-50**2) + pi*(50+41)*11.4*(1-A['basket']*100/(pi*(50+41)*11.4)) + pi*41**2
m['5 basket, printed 316L 1.2'] = bk_area*BK_T*7.9/1000
m['6 flame mesh'] = pi*70**2*0.36*7.9*0.55/1000
m['7+8+9 cartridge'] = 0.040*440 + 30 + 4
m['10 seal tube'] = 2*pi*40.4*pi/4*(9-4)*1.2/1000
m['11 lower body'] = (2*pi*60.7*1.5*18 + pi*(60**2-31**2)*1.5 + 2*pi*38.3*2.4*22.5 + pi*35**2*1.2*0.4 + 2*pi*28*1.2*8 + 6*pi*4.75**2*9.5 + N_VANE*VANE_T*5.6*5.2 + 3*26*2*6)*1.01/1000
m['12 upper body'] = (pi*(61.5**2-22**2)*1.6 + 2*pi*21*2.0*12 + pi*47**2*1.6 + 2*pi*46.2*1.7*10.6 + 3*pi*3.5**2*13 + 2*pi*58.5*3*3)*1.01/1000
m['13 wheel'] = 9.0; m['14 motor'] = 16.5; m['18 pack'] = 40.0; m['20 board with parts'] = pi*44**2*1.0*1.9/1000 + 6
m['22 glow seal'] = 9.0; m['23 top cap'] = pi*43.6**2*1.4*1.01/1000 + 1; m['screws, pad, bead'] = 5.0
for k, v in m.items(): P(f"  {k:30s} {v:6.0f}")
tot = sum(m.values()); bk_prod = bk_area*0.4*7.9/1000
P(f"  prototype total {tot:.0f} g; product with a drawn 0.4 basket ({bk_prod:.0f} g) {tot - m['5 basket, printed 316L 1.2'] + bk_prod:.0f} g; r4 1,456 g; rim section {rimA:.0f} mm2")
hang = m['1 glass'] + m['2 rim'] + m['3 hole gasket']
P(f"  hangs on the cap ribs when lifted: {hang:.0f} g = {hang*9.81/1000:.1f} N")
for E, lab in ((1500, "cold"), (700, "about 75 C (est.)")):
    P(f"  cap edge drops under that load, {lab}: plain 1.6 plate {defl(hang*9.81/1000, 1.6, E):.2f}; this cap ({teq:.1f} equal) {defl(hang*9.81/1000, teq, E):.2f}; times 3 for a jerk {3*defl(hang*9.81/1000, teq, E):.2f}")
lift = tot/1000*9.81*3
P(f"  lifting load 3 x weight = {lift:.0f} N: 3 lugs {LUG_W} x {LUG_PROUD} bearing {lift/(3*LUG_W*(LUG_PROUD-0.4)):.2f} MPa, lug shear {lift/(3*LUG_W*LUG_H):.2f} MPa (lug {LUG_H} high); 3 screws PT 3 x 14: {lift/3:.0f} N each (pull-out in nylon > 300 N, est.)")
P(f"  twist 5 N m: two lock teeth at r 36.9: {5000/36.9/2:.0f} N each, tooth 12 x 3 shear {5000/36.9/2/36:.1f} MPa (nylon 12 short, 3 long); three body screws at r {R_FEET}: {5000/R_FEET/3:.0f} N each in shear")

P("== 7 BATTERY POCKET (judge_air_checks.py model, r4 set to 56 / 53 / 53)")
def pocket(q, texh, R, H, rn, Gneck, foil=True, room=25.0):
    s = (texh-room)/(68.3-room); air = [room+(t-room)*s for t in (47, 54, 63)]
    Ar = [pi*R*R*1e-6, 2*pi*R*H*1e-6, pi*(R*R-rn*rn)*1e-6]; h = [24.7, 10.6, 9.6]; sg = 5.67e-8; e = .1 if foil else .9
    f = lambda t: sum(x*a*(t-y) for x, a, y in zip(h, Ar, air))+.9*sg*((t+273.15)**4-(room+273.15)**4)*(Ar[0]+.8*Ar[1])+e*sg*((t+273.15)**4-330.**4)*Ar[2]-q-Gneck*(texh+6-t)
    lo, hi = 20., 150.
    for _ in range(60):
        mm = (lo+hi)/2; lo, hi = (mm, hi) if f(mm) < 0 else (lo, mm)
    return lo
TE = (76.6, 68.3, 59.9); G4 = 0.0263
base = [pocket(q, t, 40, 17.6, 28, G4) for q, t in zip((.17, .32, .89), TE)]; off = [a-b for a, b in zip((56, 53, 53), base)]
CL = 0.0113/(pi*12**2)
H = Z_TOP - Z_HEAD_UNDER
Q = (.35, .55, 1.15)
d = [pocket(a, t, 47, 14.8, 22, CL*pi*11**2, False)+o for a, t, o in zip(Q, TE, off)]
r5 = [pocket(a, t, R_HEAD, H, R_NECK, CL*pi*11**2, False)+o for a, t, o in zip(Q, TE, off)]
r5w = [pocket(a*1.3, t+5, R_HEAD, H, R_NECK, CL*pi*R_FLOOR_HOLE**2*0.5*1.5, False)+o for a, t, o in zip(Q, TE, off)]
r5f = [pocket(a, t, R_HEAD, H, R_NECK, CL*pi*11**2*0.5, False)+o for a, t, o in zip(Q, TE, off)]
P("  concept D as judged     ", " / ".join(f"{x:.1f}" for x in d))
P("  ALL FOR A 25 C KITCHEN unless said. Head floor closed except a dia 22 hole (first issue):", " / ".join(f"{x:.1f}" for x in r5), " (Low / Medium / High; fan stops at 58, cells rated 60)")
def room(q, texh, R, H, rn, Gneck, T):          # challenger's variant: head air warmer by the same step as the kitchen, exhaust unchanged
    air = [t+(T-25) for t in [25+(t-25)*(texh-25)/(68.3-25) for t in (47, 54, 63)]]
    Ar = [pi*R*R*1e-6, 2*pi*R*H*1e-6, pi*(R*R-rn*rn)*1e-6]; h = [24.7, 10.6, 9.6]; sg = 5.67e-8
    f = lambda t: sum(x*a*(t-y) for x, a, y in zip(h, Ar, air))+.9*sg*((t+273.15)**4-(T+273.15)**4)*(Ar[0]+.8*Ar[1])+.9*sg*((t+273.15)**4-330.**4)*Ar[2]-q-Gneck*(texh+6-t)
    lo, hi = 20., 150.
    for _ in range(60):
        mm = (lo+hi)/2; lo, hi = (mm, hi) if f(mm) < 0 else (lo, mm)
    return lo
GO = CL*pi*R_FLOOR_HOLE**2
r5o = [pocket(a, t, R_HEAD, H, R_NECK, GO, False)+o for a, t, o in zip(Q, TE, off)]
r5of = [pocket(a, t, R_HEAD, H, R_NECK, GO*0.5, False)+o for a, t, o in zip(Q, TE, off)]
P("  REVISION B, head floor open to dia 40, pad counted as plain:", " / ".join(f"{x:.1f}" for x in r5o))
P("  REVISION B, same, if the foil of the pad halves the heat through the opening (est.):", " / ".join(f"{x:.1f}" for x in r5of))
for T in (30, 35):
    v = [room(a, t, R_HEAD, H, R_NECK, GO*0.5, T)+o for a, t, o in zip(Q, TE, off)]
    P(f"  REVISION B with foil, kitchen at {T} C:", " / ".join(f"{x:.1f}" for x in v))
v25 = r5of[1]; v30 = room(Q[1], TE[1], R_HEAD, H, R_NECK, GO*0.5, 30)+off[1]
P(f"  kitchen temperature at which Medium reaches the 58 C stop: {25+(58-v25)/((v30-v25)/5):.0f} C; at which Low reaches its 55 C step-up: {25+(55-r5of[0])/((room(Q[0], TE[0], R_HEAD, H, R_NECK, GO*0.5, 30)+off[0]-r5of[0])/5):.0f} C")
P(f"  motor makes the neck 15 K hotter than assumed (challenge M7): pocket +{GO*0.5*15/ (sum(x*a for x, a in zip([24.7, 10.6, 9.6], [pi*R_HEAD**2*1e-6, 2*pi*R_HEAD*H*1e-6, pi*(R_HEAD**2-R_NECK**2)*1e-6]))+0.02):.1f} K (est.)")
P("  first issue, foil pad halves the heat through the floor hole", " / ".join(f"{x:.1f}" for x in r5f))
P("  REVISION B with foil, worn filter: losses +30 %, exhaust +5 K, neck heat x 1.5", " / ".join(f"{x:.1f}" for x in r5w))
Wh = 2*3.7*0.95
for lab, Pm, ctl in (("Low", 2.10, 0.08), ("Medium", 3.32, 0.10), ("High", 7.16, 0.12)):
    I = Pm/7.4; P(f"  {lab}: {Pm} W, {I:.2f} A from the pack at 7.4 V, {Pm/6.4:.2f} A at 6.4 V; run {Wh*0.70/(Pm+ctl+I*I*0.2)*60:.0f} min on 70 % of the charge")

P("== 8 FIRE STOP: seconds from hot gas at the basket to fan off (filter delay 9 s first order, then the bead, 3 s, trip 110 C; from judge_air_checks.py)")
def trip(Tg, tau, Ttrip, lag, T0=68.0, dt=.01, rate=None, gate=85.0):
    g = s = T0; t = 0.0
    while t < 300:
        g += (Tg-g)*dt/lag; ds = (g-s)*dt/tau; s += ds; t += dt
        if s >= Ttrip or (rate and s >= gate and ds/dt >= rate): return t
    return float('nan')
for T in (160, 200, 300): P(f"  gas {T} C: comparator alone (110 C) {trip(T, 3, 110, 9):.1f} s; with the software rule 'above 85 C and rising faster than 2 K/s' {trip(T, 3, 110, 9, rate=2.0):.1f} s; a bead in front of the filter would need {trip(T, 3, 110, .02):.1f} s")
P("  the software rule is gated at 85 C because a cold lid put on a hot pan also warms its exhaust at about 4 K/s (43 K over the 9 s delay) without any fire")

P("== 9 RIM: how far the lid can shift before a step meets the pan (true pan sizes over the rim; rim width 3.0 assumed, est.)")
for pan, d in PANS_ALL.items():
    s0, s1, zs = SEATS[SEAT_OF[pan]]; a, b = d/2-RIM_W, d/2
    P(f"  {pan:8s} dia {d:5.1f}: band r {a:.1f} to {b:.1f} on seat r {s0} to {s1}: {a-s0:.1f} inward, {s1-b:.1f} outward: free shift {min(a-s0, s1-b):.1f}")
mu = 0.3; from math import atan
P(f"  force to push the lid up a 45 degree step, friction 0.3: {tan(radians(45)+atan(mu)):.2f} x weight = {tan(radians(45)+atan(mu))*tot/1000*9.81:.0f} N; flat sliding {mu*tot/1000*9.81:.1f} N")
for pan, hpush in (('10 in', Z_TOP+SEAT-8), ('12.5 in', Z_TOP+SEATS[3][2]*-1-8)):
    r = PANS_ALL[pan]/2-1.5; P(f"  pushed at the head ({hpush:.0f} above the rim) on a {pan} pan the lid tips first, at {tot/1000*9.81*r/hpush:.0f} N; pushed at rim height it must climb the step")
P(f"  stood on its head (dia {2*R_CHAMF_TOP:.0f} flat): a push down of {tot/1000*9.81*R_CHAMF_TOP/(163.4-R_CHAMF_TOP):.1f} N at the rim tips it")

P("== 10 LOCK TABS, COUNTS, COST")
t, L, w, dfl = 1.4, 16.0, 12.0, TOOTH_PROUD - FIT_GAP
P(f"  spring tab {w} x {L} x {t}, tooth travel {dfl:.1f}: strain {1.5*t*dfl/L**2*100:.2f} %, pinch force {3*1500*(w*t**3/12)*dfl/L**3:.1f} N each")
kinds = 23; pieces = 20 + 4 + 2 + 3
P(f"  kinds {kinds}, pieces {pieces}, fasteners 9, made to drawing 11; r4 kinds 73 - 52 gone + 2 new = {73-52+2}")
proto = [("glass", 60, 750), ("rim", 60, 300), ("gasket: mould and silicone", 10, 30), ("six nylon prints x 2", 110, 240), ("glow seal", 15, 50), ("steel basket", 60, 200), ("boards x 2", 170, 260),
         ("motors x 2", 22, 44), ("packs x 2", 40, 70), ("filter cloth, mesh, pad", 40, 90), ("seal tubes, screws, beads, wire, sealant", 30, 60), ("shipping", 100, 200)]
lo = sum(a for _, a, _ in proto); hi = sum(b for *_, b in proto)
P(f"  prototype order, est. USD: {lo} to {hi}; without glass {lo-60} to {hi-750}; r4 2,500 to 4,900 on the same basis")
P(f"  if the glass factory needs its own mould (300 to 1,500, est.): R5 {lo+300:,} to {hi+1500:,}; r4 {2500+300:,} to {4900+1500:,}; the tests of section 14 add about {45+100+150+60}")
prod = dict(glass=3.35, rim=3.90, gasket=0.30, cap=1.60, basket=4.00, cartridge=(2.5, 4.0), bodies=2.60, fan=4.20, head=1.05, electronics=7.25, battery=4.30, small=0.65, packaging=3.10)
mlo = sum(v[0] if isinstance(v, tuple) else v for v in prod.values()); mhi = sum(v[1] if isinstance(v, tuple) else v for v in prod.values())
fp = lambda m_: (m_*1.035+2.0)*1.15+0.5
P(f"  product material at 1,000, est. USD: {mlo:.1f} to {mhi:.1f} (earlier product design 42.31: {100*(mlo/42.31-1):+.0f} to {100*(mhi/42.31-1):+.0f} %); factory price {fp(mlo):.1f} to {fp(mhi):.1f} (54.31: {100*(fp(mlo)/54.31-1):+.0f} to {100*(fp(mhi)/54.31-1):+.0f} %), labour 2.00")
P("  tools, est. +-30 %: 80,000 to 92,000 (challenger's figure, accepted: cap with three slides, upper body with two) against 99,800: -8 to -20 %")

P("== 11 CHECKS ADDED IN REVISION B (to close R5_challenge.md)")
P("-- B1 glass joint: three hollow silicone columns are the spring; the 12 ribs of the cap stay hard on the glass")
Acol = pi/4*(COL_OD**2-COL_ID**2); kcol = N_COL*E_SIL40*Acol/COL_H
P(f"  column {COL_OD} / {COL_ID} x {COL_H}: wall area {Acol:.1f} mm2; three columns {kcol:.1f} N/mm (E {E_SIL40} MPa est.; {N_COL*1.1*Acol/COL_H:.1f} to {N_COL*1.9*Acol/COL_H:.1f} for E 1.1 to 1.9)")
hang_mod = sum(v for k, v in m.items() if k not in ('1 glass', '2 rim', '3 hole gasket'))   # everything that hangs on the module side when the lid sits on a pan
P(f"  weight of module, cap, basket and filter (it rests on the columns when the lid sits on a pan): {hang_mod:.0f} g = {hang_mod*9.81/1000:.1f} N; product basket: {(hang_mod-m['5 basket, printed 316L 1.2']+bk_prod)*9.81/1000:.1f} N")
for lab, d in (("loosest likely (-0.8)", COL_SQ-COL_TRAVEL), ("nominal", COL_SQ), ("tightest likely (+0.8)", COL_SQ+COL_TRAVEL), ("worst loose (-1.58)", COL_SQ-1.58), ("worst tight (+1.58)", COL_SQ+1.58)):
    F = kcol*d; P(f"  {lab:24s} squeeze {d:.2f} ({100*d/COL_H:.0f} %): {F:.0f} N; ribs press on the glass with {F-hang_mod*9.81/1000:.0f} N when the lid sits on a pan")
st = [.3, .3, .3, .16, .2, .17, .15]
P(f"  to take up (challenger's list, 3.0 or 3.2 +-0.2 glass): likely +-{sqrt(sum(x*x for x in st)):.2f}, worst +-{sum(st):.2f}; design travel +-{COL_TRAVEL}")
P(f"  boss face at z {go(R_FEET)+GK_T+COL_H-COL_SQ:.2f}; air under the deck past three bosses dia {D_FOOT}: {A['deck']:.1f} cm2 (a continuous bulb 5.4 high would leave {(2*pi*R_FEET-6*9.5)*(Z_DECK0-(go(R_FEET)+1.0+5.4))/100:.1f}: rejected)")
P(f"  cast ring: leg tips at r {GK_ROUT} are moulded at their own length, no stretch (the cut strip needed {100*(GK_ROUT/46-1):.0f} %)")
P("-- B4 / ring 10: hollow silicone tube instead of solid cord (ring squeezed between flats, E 3.6 MPa est. for 60 A tube)")
def tube(od, idd, L, d, E=3.6):
    t = (od-idd)/2; R = (od+idd)/4; return 0.559*E*d*(t/R)**3*L
lind = lambda d, L, E, x: d*L*E*(1.25*x**1.5+50*x**6)
L9 = 2*pi*72.2; L10 = 2*pi*40.4
P(f"  seal 9, tube 4 x 3 on the cartridge flange, {L9:.0f} long: {tube(4,3,L9,0.4):.0f} / {tube(4,3,L9,1.0):.0f} / {tube(4,3,L9,1.6):.0f} N at 0.4 / 1.0 / 1.6 of squeeze (solid 3.0 cord at 10 %: {lind(3,L9,3.6,.10):.0f} N)")
F9 = tube(4,3,L9,1.0); P(f"  basket turn against it, friction 0.2 on ledge and 0.2 on pips: {F9*0.4*0.073:.1f} N m nominal, {tube(4,3,L9,1.6)*0.4*0.073:.1f} at most")
P(f"  seal 10, tube 3 x 2 under the tube-end flange, {L10:.0f} long: {tube(3,2,L10,0.3):.0f} / {tube(3,2,L10,0.6):.0f} / {tube(3,2,L10,0.9):.0f} N at 0.3 / 0.6 / 0.9 (solid 2.0 cord at 15 %: {lind(2,L10,3.6,.15):.0f} N)")
Fc = kcol*COL_SQ + tube(3,2,L10,0.6); ramp = 0.6/(radians(20)*37.7)
P(f"  turning the cap home: {Fc:.0f} N up a ramp of {ramp:.3f} with friction 0.25 at r 37.7, plus 12 rib tips sliding on glass (friction 0.3, r 75.5): {Fc*(ramp+0.25)*0.0377 + kcol*COL_SQ*0.3*0.0755:.1f} N m; worst case {(kcol*(COL_SQ+1.58)+tube(3,2,L10,0.9))*(ramp+0.25)*0.0377 + kcol*(COL_SQ+1.58)*0.3*0.0755:.1f} N m")
P("-- B2 lock: tab with ledge and ear; T-shaped post")
tt, LL, ww = 1.4, 16.0, 12.0; trav = TOOTH_PROUD-FIT_GAP
P(f"  tab {ww} x {LL} x {tt}, travel {trav}: strain {1.5*tt*trav/LL**2*100:.2f} %, pull {3*1500*(ww*tt**3/12)*trav/LL**3:.1f} N on each ear")
A1, A2 = POST_W*POST_T, POST_RIB_T*POST_RIB_D; yb = (A1*POST_T/2 + A2*(POST_T+POST_RIB_D/2))/(A1+A2)
Ip = POST_W*POST_T**3/12 + A1*(yb-POST_T/2)**2 + POST_RIB_T*POST_RIB_D**3/12 + A2*(POST_T+POST_RIB_D/2-yb)**2
P(f"  T post: second moment {Ip:.0f} mm4 against {12*1.5**3/12:.1f} for the flat 12 x 1.5 strip: {Ip/(12*1.5**3/12):.0f} times stiffer; buckling load, 26 long, one end free: {pi**2*1500*Ip/(4*26**2)/1:.0f} N")
P(f"  home: ledge tip at r {R_CHIM_I-LEDGE:.1f}, post face at r {POST_R:.1f}: {R_CHIM_I-LEDGE-POST_R:.1f} clear; the tab can move {R_CHIM_I-LEDGE-POST_R:.1f} of the {trav} it needs: locked, {trav-(R_CHIM_I-LEDGE-POST_R):.1f} of tooth stays engaged")
lean = trav*0.93   # at ledge height, 1 below the tooth centre
P(f"  not home: the tab leans in {lean:.1f} at the ledge; ledge tip at r {R_CHIM_I-LEDGE-lean:.1f}: it overlaps the post's flange (r {POST_R-POST_T:.1f} to {POST_R:.1f}) by {POST_R-(R_CHIM_I-LEDGE-lean):.1f}, square face on square end; the filter stays {Z_POST_TOP-0.0:.1f} proud")
P("-- M2 lug shelf")
arm = 1.0
for F_ in (lift, 200):
    P(f"  load {F_:.0f} N on three lugs: bending in a {SHELF} shelf {F_/3*arm/(LUG_W*SHELF**2/6):.1f} MPa, in the 1.4 start of the ramp {F_/3*arm/(LUG_W*1.4**2/6):.1f} MPa (nylon 12 short-term)")
P("-- M3 roof (challenger's ring-plate formula, clamped at the neck r 22, load at the posts r 49.6, sag read at the wheel tip r 40)")
def ring_plate(F, t, E, a, b, r_at, guided, nu=0.4, n=4000):
    D = E*t**3/12/(1-nu**2); k = F/(4*pi*D); part = lambda r: k*r*log(r); dpart = lambda r: k*(log(r)+1)
    a11, a12, b1 = b, 1/b, -part(b)
    if guided: a21, a22, b2 = a, 1/a, -part(a)
    else: a21, a22, b2 = 1+nu, (-1/a**2)+nu/a**2, -(dpart(a)+nu*part(a)/a)
    det = a11*a22-a12*a21; C1 = (b1*a22-a12*b2)/det; C2 = (a11*b2-b1*a21)/det
    w = 0; dr = (r_at-b)/n
    for q in range(n): r = b+(q+.5)*dr; w += (C1*r+C2/r+part(r))*dr
    return abs(w)
below = (tot - sum(m[k] for k in ('12 upper body', '13 wheel', '14 motor', '18 pack', '20 board with parts', '22 glow seal', '23 top cap')))/1000*9.81
for tr in (1.6, ROOF_T):
    v = [ring_plate(below, tr, 700, 49.6, 22, 40, g) for g in (True, False)]
    P(f"  roof {tr}, about 75 C, {below:.1f} N hanging: {v[0]:.2f} to {v[1]:.2f} held still, {3*v[0]:.2f} to {3*v[1]:.2f} for a jerk of 3 times (gap to the wheel 1.0)")
P("-- B3 head: wires, terminals, swelling room")
P(f"  five wires side by side: 3 x 1.4 + 2 x 0.9 = {3*1.4+2*0.9:.1f} wide, 1.4 high, in a trench 10 wide and 1.6 deep: pack free height stays {POCKET-PAD_SQ-CELL_T_NEW:.1f}")
seg = R_BOWL - 34.75; y2 = 34.75+0.5+7.9
P(f"  space behind the pack under the board: {seg:.2f} deep at the middle. WAGO 2060 blocks (R8): 13.1 long, 7.9 wide (2 poles) or 11.9 wide (3 poles), 4.5 tall. Across: 13.1 > {seg:.1f}. Along the wall: a 2-pole block reaches y {y2:.2f}, where the board is {2*sqrt(44**2-y2**2):.1f} wide, so one block fits, in the middle only, and the sunk USB socket has its notch there; a 3-pole block would reach y {34.75+0.5+11.9:.2f}, beyond the board edge at 44.0. Five poles do not fit: five solder pads instead")
P("-- M10 dish, m3 slots")
sl = hypot(R_CONE_O-R_CONE_I, 7.0); start = (sl-SLOT_L)/2*7/sl
P(f"  slots begin {start:.2f} above the end of the slope; dish floor {Z_CONE_END-Z_BK_DISH:.1f} lower: holds {pi*(R_DISH-0.2)**2*(start+Z_CONE_END-Z_BK_DISH)/1000:.0f} ml level (was {pi*41.5**2*start/1000:.0f})")
for w_ in (3.0, 3.4, 3.6):
    P(f"  printed basket, slot drawn {w_}, closing by 0.5: {N_SLOT*((w_-.5)*(SLOT_L-.5)-(4-pi)/4*(w_-.5)**2)/100:.1f} cm2; web at the inner end {2*pi*(R_CONE_I+0.9)/N_SLOT-w_:.2f}")
P("-- M7 wheel")
P(f"  bore printed +-0.3: 0.15 off centre x 9 g = {9*.15:.2f} g mm, {9e-3*.15e-3*(6756*2*pi/60)**2:.2f} N at {6756/60:.0f} Hz; drilled 1.5 in a jig hole (+-0.05): {9*.05:.2f} g mm, {9e-3*.05e-3*(6756*2*pi/60)**2:.2f} N (r4 allowed 0.21 g mm: balancing with tape still needed)")
P("-- counts")
kinds = {1:1,2:1,3:1,4:1,5:1,6:1,7:1,8:1,9:1,10:1,11:1,12:1,13:1,14:1,15:4,16:2,17:3,18:1,19:1,20:1,21:1,22:1,23:1}
P(f"  kinds {len(kinds)}, pieces {sum(kinds.values())}, fasteners {kinds[15]+kinds[16]+kinds[17]}; made to our drawing: 1, 2, 3, 4, 5, 7, 11, 12, 13, 20, 22, 23 = 12; product: kinds {len(kinds)-3} (6 joins 5; 7, 8, 9 are one bought cartridge), pieces {sum(kinds.values())-3}, fasteners 9")
