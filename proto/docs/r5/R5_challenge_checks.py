"""Independent checks behind R5_challenge.md. Run: python3 R5_challenge_checks.py
Hand-calculation level. Sizes come from R5_geom.py and from the dimension table (section 4) of R5_DESIGN.md.
E of printed nylon as in R5_numbers.py: 1500 MPa cold, 700 at about 75 C (est.). Silicone 60 A: E 3.6 MPa (est.)."""
from math import *
from R5_geom import *
P = print
E_COLD, E_WARM, E_SIL = 1500., 700., 3.6

P("== A  MAIN JOINT: foot on top of the glass (r 49.6) to rib tip under it (r 75.5)")
def dome(t, dh=0.0):
    """glass top/under with thickness t; dh = change of dome height between r 46 and r 140.5 (outer radius re-solved)"""
    H0 = sqrt(RO**2-46**2)-sqrt(RO**2-140.5**2)
    lo, hi = 141., 400.
    for _ in range(80):
        m = (lo+hi)/2; h = sqrt(m*m-46**2)-sqrt(m*m-140.5**2)
        lo, hi = (m, hi) if h > H0+dh else (lo, m)
    R = lo; zc = -sqrt(R*R-46**2)
    return (lambda r: zc+sqrt(R*R-r*r)), (lambda r: zc+sqrt((R-t)**2-r*r))
o0, u0 = dome(3.0); span0 = o0(49.6)-u0(75.5)
for lab, t, dh in (("3.0 nominal", 3.0, 0), ("2.8 thick", 2.8, 0), ("3.2 thick", 3.2, 0), ("4.0 thick", 4.0, 0), ("4.2 thick", 4.2, 0), ("dome 2 too tall", 3.0, 2), ("dome 2 too low", 3.0, -2)):
    o, u = dome(t, dh); P(f"  {lab:16s} foot-to-rib distance changes by {o(49.6)-u(75.5)-span0:+.2f}")
def defl(F, t, E, a=75.5, b=36.7, nu=0.4, n=4000):   # same plate formula as R5_numbers.py
    D = E*t**3/12/(1-nu**2); k = F/(4*pi*D); part = lambda r: k*r*log(r); dpart = lambda r: k*(log(r)+1)
    a11, a12, b1 = b, 1/b, -part(b); a21, a22, b2 = 1+nu, (-1/a**2)+nu/a**2, -(dpart(a)+nu*part(a)/a)
    det = a11*a22-a12*a21; C1 = (b1*a22-a12*b2)/det; C2 = (a11*b2-b1*a21)/det
    w = 0; dr = (a-b)/n
    for i in range(n):
        r = b+(i+.5)*dr; w += (C1*r+C2/r+part(r))*dr
    return abs(w)
TEQ = 3.33
foot_area = 6*pi*4.75**2 - 3*pi*3.1**2
k_gask = foot_area*E_SIL/1.5
for E, lab in ((E_COLD, 'cold'), (E_WARM, 'about 75 C')):
    kc = 1/defl(1.0, TEQ, E); ks = 1/(1/kc+1/k_gask); F = 0.3*ks
    P(f"  {lab}: cap edge {kc:.0f} N/mm, gasket under six feet {k_gask:.0f} N/mm (area {foot_area:.0f} mm2); 0.3 of interference gives {F:.0f} N: gasket squeezed {F/k_gask:.2f}, cap bent {F/kc:.2f}")
kc = 1/defl(1.0, TEQ, E_COLD); ks = 1/(1/kc+1/k_gask)
P(f"  interference with 4.2 glass {0.3+1.34:.2f}: {1.64*ks:.0f} N to turn against; lost clamp with 2.8 glass and prints 0.3 off: {0.3-0.22-0.3:+.2f} (negative = loose)")
st = [.3, .3, .3, .16, .2, .17, .15]
P(f"  stack, 3.0 +-0.2 glass: lower body 0.3, cap 0.3, cap bow 0.3 (R1: 0.3 to 0.8), strip 0.16, glass 0.2, dome form 0.17, wave 0.15: statistical {sqrt(sum(x*x for x in st)):.2f}, worst {sum(st):.2f}; designed squeeze 0.30. r4 needed +-0.32 / +-1.10 with machined parts and had 1.2 up, 1.0 down")
P(f"  flat foot on a slope: glass slope at r 49.6 {degrees(asin(49.6/RO)):.1f} deg; gasket top z {go(46)+1.5:.2f} at the hole edge, {go(49.6)+1.5:.2f} mid, {go(54.0)+1.5:.2f} at r 54: a flat foot at z 0.16 digs {go(46)+1.5-0.16:.2f} into a 1.5 leg right at the hole edge")
P(f"  U-strip bent round the hole: strip cut 289 long, leg tips at r 54 need {2*pi*54:.0f}: {100*(2*pi*54/289-1):.0f} % stretch")

P("== B  LUG SHELF (tube end z -12.3; lug z -11.5 to -8.5 when home; ramp 0.6 over 20 deg)")
run = radians(20)*37.7; tail = 0.8-0.6*(10/run)
P(f"  shelf under the lug: 0.8 at the front, {tail:.2f} at the tail, {0.8-0.6:.1f} at the start of the ramp (own rule: 1.2 min; JLC 1.0)")
n = 100; W = sum(10/n*((tail+(0.8-tail)*(i+.5)/n)**2)/6 for i in range(n)); arm = 38.7-37.7
for F, lab in ((38, "3 x weight"), (45, "audit 3.5"), (200, "K14 design load")): P(f"  {lab} {F} N: bending {F/3*arm/W:.0f} MPa in the shelf root (limit 12 short, 3 long)")
W2 = 10*2.0**2/6; P(f"  same with a 2.0 shelf: {38/3*arm/W2:.1f} / {200/3*arm/W2:.1f} MPa at 38 / 200 N")

P("== C  FILTER POSTS AS LOCK CHECK")
sag = 12**2/(8*33.15); I = 12*1.5**3/12 + 18*sag**2*4/45; L = 6.0+21.6-1.5
k = 3*E_COLD*I/L**3
L_t = 14.5; u = 0
while (3*u*u-u**3)/2*1.2 < 0.5: u += .001
slope = 1.2/(2*L_t)*(6*u-3*u*u)
P(f"  post 12 x 1.5, {L:.0f} long: sideways stiffness {k:.2f} N/mm at its tip (its foot on 0.8 spokes not counted: softer still)")
P(f"  leaning tab (1.2 in): post tip touches it at z {-12+u*L_t:.1f}, {6.0-(-12+u*L_t):.1f} before home, on a slope of {degrees(atan(slope)):.0f} deg; it must bend in {1.2-0.5:.1f}: {k*0.7:.1f} N sideways, {k*0.7*(slope+0.3):.1f} N of push per post")
P(f"  tab spring itself 3.6 N at 1.2 travel; the post adds {k*0.7:.1f} N ({100*k*0.7/3.6:.0f} %)")
P("  3 lugs at 120 deg, 2 teeth at 180 deg: the cap goes in 3 ways, the teeth then stand at 90/270, 210/30 or 330/150; only the first meets the windows at 90/270")
for off in (0, 120, 240): P(f"    turned {off}: tabs at {sorted(((90+off)%360, (270+off)%360))} -> {'click' if sorted(((90+off)%360, (270+off)%360)) == [90, 270] else 'no click, teeth ride on the bore'}")

P("== D  FILTER SEAL ZONE")
ri = R_BK_O-BK_T
P(f"  pip tips at r {ri-1.3:.1f}; filter flange out to r 73.2: overlap {73.2-(ri-1.3):.1f}. ring seal 9 fills r {72.1-1.5:.1f} to {72.1+1.5:.1f}, z -29.85 to -26.85; the keys (skirt notch r {R_SKIRT_I} to {R_SKIRT_O}, z -29.7 to -23.2) stand in the same place")
P(f"  ring 9: gap {-27.0+29.7:.1f} for a 3.0 cord = 10 % = 0.3; stack cap 0.3, frame 0.3, ledge 0.3, pip/groove 0.3: statistical {sqrt(4*.09):.1f}")
lind = lambda d, L, E, x: d*L*E*(1.25*x**1.5+50*x**6)
for sh, E in ((50, 2.2), (60, 3.6)):
    F9 = lind(3, 2*pi*72.1, E, .10); P(f"  ring 9, {sh} A: {F9:.0f} N to squeeze 10 % (r4 limit for a push by hand 40 N); turning torque, friction 0.1 to 0.2 on ledge and pips: {F9*.1*2*.0725:.1f} to {F9*.2*2*.0725:.1f} N m")
g, dp = 0.2, 40; q = 0.6*sqrt(2*dp/1.0)*2*pi*72.1*g*1e-6*1000; P(f"  if a 0.2 gap opens at ring 9: {q:.2f} L/s past the filter of 5.1 = {100*q/5.1:.0f} %; the two key notches 6.6 x 4.5 open: {0.6*sqrt(80)*2*6.6*4.5e-6*1000*1:.2f} L/s")
P(f"  ring 10: cord 2.0 centred at z -13.3 has its top at {-13.3+1.0:.1f}; tube end {Z_SPIG_END}: squeeze {-13.3+1.0-Z_SPIG_END:.1f}")
P(f"  lock windows 12.6 x 3.4 round a tooth 12 x 3: open {2*(12.6*3.4-36):.0f} mm2, leak from the fresh-air ring {0.6*sqrt(2*75/1.1)*2*(12.6*3.4-36)*1e-6*1000:.2f} L/s at 75 Pa")

P("== E  FLOW AREAS RECOMPUTED (cm2)")
foot = 2*pi*61.5*(0.3-go(61.5))*cos(asin(61.5/RO))/100
ring = (pi*(44.5**2-39.5**2)-3*1.6*5)/100
d_h = hypot(44.5-40.7, -4.6+6.5); housing = 3*(radians(20)*40.7+11+2.4)
ring_low = ((2*pi*42.0-housing)*hypot(5.0, 0)+housing*d_h)/100
noz = (2*pi*75.5-18)*2.0/100; slot = 48*(3*9.6-(4-pi)/4*9)/100; vent = (2*pi*55.87-36*1.2)*4.5/100
P(f"  foot {foot:.1f}  ring {ring:.2f} (past the lug housings about {ring_low:.1f})  nozzle {noz:.2f}  basket {slot:.2f}  vent {vent:.2f}")
P(f"  basket if the print closes slots by 0.5: {48*(2.5*9.1-(4-pi)/4*6.25)/100:.1f}; with 3.4 slots closing 0.5: {48*(2.9*9.1-(4-pi)/4*8.4)/100:.1f}, web {2*pi*41.9/48-3.4:.2f}")
for w in (0.2, 0.25): P(f"  40 mesh, wire {w}: opening {25.4/40-w:.2f}, open {100*((25.4/40-w)/(25.4/40))**2:.0f} %; only r < 50 is over the slots (closed flange outside): {pi*50**2*((25.4/40-w)/(25.4/40))**2/100:.1f} cm2 (document 55.4, r4 26.0)")
P(f"  under the filter, r 50 cylinder 2.7 high: {2*pi*50*2.7/100:.1f} cm2 for {100*(1-(50/67)**2):.0f} % of the air")
sl = hypot(9, 7); start = (sl-9.6)/2
P(f"  dish: slots begin {start:.2f} up a {sl:.1f} slope = {start*7/sl:.2f} above the dish floor; holds {pi*41.5**2*start*7/sl/1000:.1f} ml level; at 5 deg of tilt the fat level differs by {82*tan(radians(5)):.0f} across the dish")

P("== F  STACK AND HEAD")
s = 73+39.0+1.6+7.4+1.0+3.0+0.8+1.4; P(f"  stack 73.0 + 39.0 + 1.6 + 7.4 + 1.0 + 3.0 + 0.8 + 1.4 = {s:.1f}; worst {s+5.2:.1f}")
P(f"  motor leads 22 AWG about 1.4 over the insulation (R6): under the pack they leave {7.4-0.6-5.4-1.4:.1f} of the 1.4 swelling room. Sides: pack half-length 28, scoop wall inside at about r 28.4: no way up there; at the back 45 - 34.75 = {45-34.75:.1f}")
P(f"  stranded-wire terminal WAGO 2060: 4.5 tall against 3.0 of room: +1.5. Both fixes by height: {s+1.4+1.5:.1f}, worst {s+5.2+2.9:.1f} (limit 133.0); one of them: {s+5.2+1.4:.1f}")
P(f"  USB opening top z 51.1, wall top z 51.2: {51.2-51.1:.1f} of plastic over the opening. Opening 9.6 x 3.4, socket shell about 8.94 x 3.2 (standard size, recalled): {(9.6-8.94)/2:.2f} beside it, {(3.4-3.2)/2:.1f} above it; tool 2.5 wide")
P(f"  filter flange, mesh, bars: finger bars end z {-31.6-2.5:.1f}, mesh top -34.3: {0.2:.1f} clear; bars 2.5 high to grip")

P("== G  HEAT")
def pocket(q, texh, R=47.0, H=15.2, rn=22.0, Gneck=0.0113/(pi*12**2)*pi*11**2, room=25.0, e=.9):
    s = (texh-room)/(68.3-room); air = [room+(t-room)*s for t in (47, 54, 63)] if room == 25 else [t+(room-25) for t in [25+(t-25)*(texh-25)/(68.3-25) for t in (47, 54, 63)]]
    Ar = [pi*R*R*1e-6, 2*pi*R*H*1e-6, pi*(R*R-rn*rn)*1e-6]; h = [24.7, 10.6, 9.6]; sg = 5.67e-8
    f = lambda t: sum(x*a*(t-y) for x, a, y in zip(h, Ar, air))+.9*sg*((t+273.15)**4-(room+273.15)**4)*(Ar[0]+.8*Ar[1])+e*sg*((t+273.15)**4-330.**4)*Ar[2]-q-Gneck*(texh+6-t)
    lo, hi = 20., 150.
    for _ in range(60):
        m = (lo+hi)/2; lo, hi = (m, hi) if f(m) < 0 else (lo, m)
    return lo
TE = (76.6, 68.3, 59.9); Q = (.35, .55, 1.15); G4 = .0263
def r4p(q, t): return pocket(q, t, 40, 17.6, 28, G4, e=.1)
off = [a-r4p(q, t) for a, q, t in zip((56, 53, 53), (.17, .32, .89), TE)]
CL = 0.0113/(pi*12**2)
show = lambda lab, v: P(f"  {lab:62s}", " / ".join(f"{x:.1f}" for x in v))
show("document's case (Low / Medium / High)", [pocket(q, t)+o for q, t, o in zip(Q, TE, off)])
show("neck opened to dia 40 so that it can be moulded", [pocket(q, t, Gneck=CL*pi*20**2)+o for q, t, o in zip(Q, TE, off)])
show("kitchen at 30 C (air path only, exhaust unchanged)", [pocket(q, t, room=30)+o for q, t, o in zip(Q, TE, off)])
show("kitchen at 35 C (air path only, exhaust unchanged)", [pocket(q, t, room=35)+o for q, t, o in zip(Q, TE, off)])
# motor: losses R6 / architecture 4.2; enclosed in a nylon cup (gap 0.7, wall 1.3) and on a 3.0 nylon plate
kN, kA, h = .25, .028, 60.
Rb = .0013/(kN*pi*.013**2)+1/(h*pi*.015**2); As = 2*pi*.0134*.011
Rs = .0007/(kA*As)+.0013/(kN*2*pi*.0143*.011)+1/(h*2*pi*.015*.011); Rt = .003/(kN*pi*.013**2)+1/(10*pi*.020**2*2)
Rm = 1/(1/Rb+1/Rs+1/Rt)
for lab, q, t in (("Low", .72, 76.6), ("Medium", .99, 68.3), ("High", 1.73, 59.9), ("Medium, filter due, worst exhaust 84", 1.27, 84)): P(f"  motor {lab}: {q} W through {Rm:.0f} K/W = +{q*Rm:.0f} K -> bell and hub screws about {t+q*Rm:.0f} C (est., +-40 %)")
show("pocket if the motor makes the neck 15 K hotter than assumed", [pocket(q+CL*pi*11**2*15, t)+o for q, t, o in zip(Q, TE, off)])
P("== H  FIRE STOP TEST AND RIM")
for T in (90, 110, 120, 140): 
    t110 = 3*log((T-25)/(T-110)) if T > 110 else float('nan'); P(f"  hair dryer air {T} C at the bead: 110 C after {t110:.1f} s; software line of 85 C after {3*log((T-25)/(T-85)):.1f} s")
W = 1.297*9.81
for r, pan in ((128, '10 in'), (157.5, '12.5 in')): P(f"  push at head height on a {pan} pan: lid tips over at {W*r/((127 if r==128 else 123)-8):.0f} N; climbing a step needs 24 N (document)")
for d, n_ in ((254.0, '10.0 in'), (279.4, '11.0 in'), (304.8, '12.0 in'), (317.5, '12.5 in'), (260, '26 cm'), (280, '28 cm'), (300, '30 cm'), (320, '32 cm')):
    ro, ri_ = d/2, d/2-3; s = max((s0 for s0, s1, z in SEATS if s0 <= ri_+.01), default=None)
    P(f"  pan {n_} ({d} over the rim, rim 3 wide): inner edge r {ri_:.1f}, free shift {ri_-s if s else float('nan'):.1f}")
P(f"  stood on its head: a push down of {W*44/(163-44):.1f} N at the rim tips it")
P(f"  wheel bore 1.5 printed +-0.3 (R1): 0.15 off centre x 9 g at 6,756 rpm = {9e-3*.15e-3*(6756*2*pi/60)**2:.2f} N shaking at {6756/60:.0f} Hz; r4 allowed 0.21 g mm, here {9*.15:.2f} g mm")
P("== I  COST")
prod = [3.35, 3.80, 0.20, 1.60, 4.00, 2.10, 2.60, 4.20, 1.05, 7.15, 4.30, 0.60, 3.10]; m = sum(prod)
P(f"  material {m:.2f}; with R12's own cartridge figure 2.5 to 4.0: {m-2.10+2.5:.1f} to {m-2.10+4.0:.1f} = {100*((m+.4)/42.31-1):.0f} to {100*((m+1.9)/42.31-1):.0f} %")
P(f"  order 710 to 2,279; with an own glass mould (document's 300 to 1,500): {710+300} to {2279+1500:,}; three tests (100 + 150 + 60) and a sealant tube 20: +330")
P("== J  ROOF UNDER THE LIFTING LOAD (roof 1.6, no ribs given, clamped at the neck r 22, pulled down at the posts r 49.6; wheel 1.0 under it at r 40)")
def ring_plate(F, t, E, a, b, r_at, guided, nu=0.4, n=4000):
    """sag at r_at of a ring plate clamped at b and loaded at a; guided: the outer edge cannot tilt (stiff lip ring), else free to tilt"""
    D = E*t**3/12/(1-nu**2); k = F/(4*pi*D); part = lambda r: k*r*log(r); dpart = lambda r: k*(log(r)+1)
    a11, a12, b1 = b, 1/b, -part(b)
    if guided: a21, a22, b2 = a, 1/a, -part(a)
    else: a21, a22, b2 = 1+nu, (-1/a**2)+nu/a**2, -(dpart(a)+nu*part(a)/a)
    det = a11*a22-a12*a21; C1 = (b1*a22-a12*b2)/det; C2 = (a11*b2-b1*a21)/det
    w = 0; dr = (r_at-b)/n
    for q in range(n): r = b+(q+.5)*dr; w += (C1*r+C2/r+part(r))*dr
    return abs(w)
below = 1.297-0.147      # kg hanging under the posts: all but upper body, motor, wheel, pack, board, seal, top cap
for E, lab in ((E_COLD, 'cold'), (E_WARM, 'about 75 C')):
    v = [ring_plate(below*9.81, 1.6, E, 49.6, 22, 40, g) for g in (True, False)]
    P(f"  {lab}: roof comes down at the wheel tip by {v[0]:.2f} (edge kept level by the lip) to {v[1]:.2f} (edge free) when the lid is held; for a jerk of 3 times {3*v[0]:.2f} to {3*v[1]:.2f} of the 1.0 gap")
v = [ring_plate(below*9.81, 2.4, E_WARM, 49.6, 22, 40, g) for g in (True, False)]
P(f"  with a 2.4 roof, or 1.6 with ribs of the same stiffness, about 75 C, jerk: {3*v[0]:.2f} to {3*v[1]:.2f}")
P("== K  ONE BUDGET FOR HEIGHT")
P(f"  glass spec cut from 2.8-4.2 to 2.8-3.2: saves {1.34-0.22:.1f} at the joint and about 0.6 in the worst-case height (r4 table: 128.3 against 127.7)")
P("== L  RECOUNT")
kinds = {1:1,2:1,3:1,4:1,5:1,6:1,7:1,8:1,9:1,10:1,11:1,12:1,13:1,14:1,15:4,16:2,17:3,18:1,19:1,20:1,21:1,22:1,23:1}
P(f"  kinds {len(kinds)}, pieces {sum(kinds.values())}, fasteners {kinds[15]+kinds[16]+kinds[17]}; product kinds {23-3}, pieces {29-3-1-1}; product parts to our drawing: 11 of the list + moulded gasket 3 = 12")
P(f"  rows of section 12: {sum([5,1,4,3,1,0,4,2,3,3,5,3,4,4,2,2,2,1,1,2])} kinds gone")
P(f"  mass: glass {2*pi*(RO-1.5)*(sqrt((RO-1.5)**2-46**2)-sqrt((RO-1.5)**2-140.5**2))*3*2.5/1000:.0f} g")
P("== M  DISH, SLOTS, WIRE SLOT, T-POST")
P(f"  dish now about 3 ml; floor 1.5 deeper adds {pi*41**2*1.5/1000:.0f} ml")
P(f"  3.6 slots closing by 0.5: {48*(3.1*9.1-(4-pi)/4*3.1**2)/100:.1f} cm2, web {2*pi*41.9/48-3.6:.2f}")
o = 24-3*pi*.7**2-2*pi*.4**2; P(f"  wire slot 3 x 8 less five wires: {o:.0f} mm2, at 8 to 15 Pa (est.) {0.6*sqrt(16)*o*1e-3:.2f} to {0.6*sqrt(30)*o*1e-3:.2f} L/s")
P(f"  kitchen temperature at which Medium reaches 58 C: {25+(58-53.2)/((57.4-53.2)/5):.0f} C")
