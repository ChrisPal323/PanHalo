#!/usr/bin/env python3
"""Numbers behind concept_A.md (fewest parts). Run: python3 proto/docs/r5/concept_A_checks.py
Reads the r4 heat and motor model (proto/docs/P1_r2_checks.py) and changes nothing in it.
Everything printed is a calculation or an estimate; nothing has been measured."""
import os, sys
from math import pi, sqrt, log
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.argv = [sys.argv[0], '--quiet']
import P1_r2_checks as K   # noqa: E402

R, CZ, T = 172.0, -165.735, 3.0
gt = lambda r: CZ + sqrt(R*R - r*r)             # glass outer face
gu = lambda r: CZ + sqrt((R-T)**2 - r*r)        # glass inner face
cm2 = lambda a: a/100.0
def h(t): print('\n== ' + t)

# ---------------------------------------------------------------- 1 air path
h('1 air path (cm2); r4 value to keep in brackets')
foot_z, deck = 0.3, 10.2
slope = lambda r: sqrt(R*R-r*r)/R                 # cos of glass slope
print('foot gap at r 61.5 (19.5):', round(cm2(2*pi*60.9*(foot_z-gt(61.5))*slope(61.5)), 1))
rib = 6*2.5
print('over the grommet under the deck r 46 (17.7):', round(cm2((2*pi*46-rib)*(deck-2.0)), 1))
g_in, tube_o, tube_i = 44.0, 37.0, 35.4
print('ring between tube and grommet (12.4):', round(cm2(pi*(g_in**2-tube_o**2) - 3*12*1.8), 1))
from math import hypot
low, high = hypot(44-41.2, -4.9+11.5), hypot(44-41.2, -4.9+8.5)      # grommet's lower corner to the collar's top edge
circ = 2*pi*42.6
print('turn into the slot, collar low between three 15 mm hooks (16.8):', round(cm2((circ-45)*low + 45*high - 6*2.0*low), 1))
fl = lambda r: -13.5 - (r-42)*4.4/32              # slot floor, same line as r4
for r in (46, 52, 60, 70):
    roof = gu(r) - (1.7 if r < 53 else 0)
    print(f'slot r {r}: height {roof-fl(r):.1f}, area {cm2((2*pi*r-(6*2.0 if r<57 else 0))*(roof-fl(r))*0.98):.1f} (16.8 in, 18.5 before the nozzle)')
print('nozzle 2.0 at r 76, 12 ribs 1.5 (9.2):', round(cm2((2*pi*76-12*1.5)*2.0), 2))
hole, pitch, slant = 1.0, 1.40, sqrt(9**2+7**2)
A_cone = 2*pi*45.5*(slant-1.4)
opn = 0.9069*(hole/pitch)**2
print(f'basket cone: usable {cm2(A_cone):.1f}, open share {opn:.2f}, open {cm2(A_cone*opn):.1f} (12.9), holes {A_cone*opn/(pi/4*hole**2):.0f}')
A_tube = pi*tube_i**2
print('tube bore:', round(cm2(A_tube), 1), ' grille hex 5.2 / web 1.2 open (23.1):', round(cm2(pi*34.4**2*(5.2/6.4)**2), 1))
fins, tf, rf = 12, 1.5, 56.0
seam_n, r_face = 3.92, 60.2
q_hot = 5.10e-3
for name, area, m0 in (('r4: 881 cm2, media held to 46 Pa at 5.33 cm/s', 881, 46.0), ('carbon cloth at 4 mm pitch, 660 cm2, 11 + 15 Pa (est.)', 660, 26.0)):
    v = q_hot/(area*1e-4)*100
    print(f'filter, {name}: {v:.1f} cm/s, media {m0*v/5.33:.0f} Pa at Medium')
print('room for it: r4 pack 45.8 + honeycomb 13.4 =', round(45.8+13.4, 1), 'Pa;  carbon at 250 g/m2:', round(0.066*250, 1), 'g (r4 plug 15 to 25 g);  air in a 0.5 mm layer:', round(0.5e-3/(q_hot/0.066)*1000, 1), 'ms (r4 12 ms)')
print('exhaust slot, no fins:', round(cm2(2*pi*r_face*seam_n), 1), ' at the fins r 56:', round(cm2((2*pi*rf-fins*tf)*4.1), 1), '(13.8)')

# ---------------------------------------------------------------- 2 height
h('2 stack above z 27.5 (drum top at the neck; r4 27.0, skin 0.5 thicker)')
st = [('finger gap', 12.0), ('head floor', 1.5), ('battery tape', 1.0), ('battery', 10.5), ('room to swell', 1.6), ('top skin', 1.2)]
z = 27.5
for n, t in st:
    z += t; print(f'  {n:16s}{t:5.1f}  -> z {z:.1f}')
print('above the pan rim:', round(z+73, 1), ' limit 133; plain sum of the worst cases: +2.0 glass height +0.5 rim +0.6 prints =', round(z+73+3.1, 1))
print('overhang', 41-22, 'mm; r4 4.8; finger gap', 12.0, '; r4 9.8')

# ---------------------------------------------------------------- 3 heat of the head with ONE board in it
h('3 battery, board and motor temperature, one board in the head')
RH, HH, RN, RB = 41e-3, 16.3e-3, 22e-3, 20.4e-3
At, As, Au = pi*RH**2, 2*pi*RH*HH, pi*(RH**2-RN**2)
HR = K.E.H_R
def solve(sp, due=False, k=1, one=True, q_b=None):
    op = K.op_point(sp, due=due)
    air = K.air_ind(sp); hc = K.H_OUT_IND
    f = (1.15, 1.0, 0.8)[k]
    ge = [f*hc[0]*At, f*hc[1]*As, f*hc[2]*Au]
    g_room = HR*(0.9*At+0.6*As)
    genv = sum(ge)+g_room
    tenv = (ge[0]*air[0]+ge[1]*air[1]+ge[2]*air[2]+g_room*25)/genv
    tg = op['t_gas']; tm = tg + op['q_motor']/K.GS['g_mg'][k]            # motor cooled by the gas only (no hat)
    qB = op['q_head']-op['q_cell'] + (op['q_board'] if q_b is None else q_b); qN = op['q_cell']
    ab = 1.33e-3                                                          # D-shaped board beside the battery
    gBS = ab*(0.029/2.0e-3+6) + ab*(0.029/10e-3+6) + 0.015                # board -> top skin, floor, ledge
    gBN = 0.57e-3*(0.029/1.5e-3+6) + 390*2*0.326e-6/0.05                  # board -> battery: one long side face, two wires
    gNS = 1.863e-3/(1e-3/0.08+1.5e-3/0.3) + 0.010 + 1.863e-3*(0.029/1.6e-3+6)*0.8   # battery -> floor (tape), sides, top skin
    gNK = pi*RB**2*(0.029/8e-3+6)                                         # neck floor -> head floor through 8 mm of still air, no foil
    gW = 390*5*0.326e-6/0.10                                              # 5 wires up the neck, to the board
    gwall = 0.3*pi*(RN**2-RB**2)/12.0e-3                                  # neck wall
    tk = 0.5*(tg+tm)                                                      # neck floor: between gas and motor
    tB = tN = tS = 50.0
    for _ in range(4000):
        tB = (qB+gBS*tS+gBN*tN+gW*tk)/(gBS+gBN+gW)
        tN = (qN+gBN*tB+gNS*tS)/(gBN+gNS)
        tS = (gBS*tB+gNS*tN+(gNK+gwall)*tk+genv*tenv)/(gBS+gNS+gNK+gwall+genv)
    return dict(sp=sp, tN=tN, tB=tB, tS=tS, tm=tm, tg=tg, q=qB+qN, neck=(gNK+gwall)*(tk-tS)+gW*(tk-tB), genv=genv, tenv=tenv, qfan=op['q_board'], qhead=op['q_head'], pbat=op['p_bat'])
print('r4 (project model): ', {sp: round(K.head_model(sp, K.BASE)['N'], 1) for sp in ('Low', 'Medium', 'High')})
for due in (False, True):
    for sp in ('Low', 'Medium', 'High'):
        s = solve(sp, due); a = solve(sp, due, 0)['tN']; b = solve(sp, due, 2)['tN']
        print(f"{sp:7s}{'due  ' if due else 'clean'} heat made in the head {s['q']:.2f} W, from the neck {s['neck']:.2f} W; battery {s['tN']:.1f} ({a:.0f} to {b:.0f}) C, board mean {s['tB']:.0f}, shell {s['tS']:.0f}, motor {s['tm']:.0f}")
print('with half the fan-electronics heat (motor run straight from the battery):', {sp: round(solve(sp, q_b=0.5*K.op_point(sp)['q_board'])['tN'], 1) for sp in ('Low','Medium','High')})

# ---------------------------------------------------------------- 4 fire
h('4 thermal cut-off in the exhaust: 20 x 7.4 x 3.6 can, about 2.0 g (est.)')
m, c = 2.0, 0.6
Ac = 2*(20*7.4+20*3.6+7.4*3.6)*1e-6
tau = m*c/(80*Ac)
for tgas in (160, 200, 250, 300):
    print(f'  exhaust jumps to {tgas} C: opens at 115 C after {tau*log((tgas-75)/(tgas-115)):.0f} s (tau {tau:.0f} s, h 80)')
for t in (110, 150, 200, 250):
    print(f'  gas at the fan {t} C: torque at the same speed {100*((273+72)/(273+t)-1):+.0f} %')

# ---------------------------------------------------------------- 5 strength
h('5 loads')
F = 45.0; pre = 40.0
q = (F+pre)/3
print(f'three lugs 12 x 1.8 x 3.0: {q:.0f} N each, shear {q/(12*3):.2f} MPa, bending {q*0.9/(12*9/6):.2f} MPa (limits 12 short, 3 long)')
t, L, y = 2.0, 13.0, 1.0
print(f'six snap legs 8 x 2 x 13, catch 1.0: strain {100*1.5*t*y/L**2:.2f} % (limit 3); lift {F/6:.1f} N each, 50 N push on the head {2*50*0.040/(6*0.050):.0f} N on the worst, shear {(F/6+2*50*0.04/(6*.05))/(8*1.5):.1f} MPa')
print(f'grip on the glass: clamp 40 N x 0.5 x 2 faces x r 0.050 = {40*0.5*2*0.05:.1f} N m, against 1.1 N m at which the lid turns on the pan')
print(f'torque to close the filter cap: {40*0.5*0.05+40*0.3*0.037:.1f} N m')
print(f'most torque the glass can put on the cap lock: {40*0.5*0.05:.1f} N m -> {40*0.5*0.05/0.038:.0f} N on the finger 6 x 2.5: {40*0.5*0.05/0.038/15:.1f} MPa')
# button: membrane, outer edge held, centre boss guided (one-dimensional plate ring, numerical)
def ring(a, b, t, E, F=5.0, nu=0.4, n=4000):
    D = E*t**3/(12*(1-nu*nu))
    # w' = phi ; d/dr(1/r d/dr(r phi)) = F/(2 pi D r) ; phi(a)=phi(b)=0
    c = F/(2*pi*D)
    # phi = c*(r/2)*(ln r) + A r + B/r  (particular r ln r /2)
    from math import log as ln
    f = lambda r: c*r*ln(r)/2
    A = (f(b)*b - f(a)*a)/(a*a-b*b); B = -(f(a)+A*a)*a
    w = 0.0; dr = (a-b)/n
    for i in range(n):
        r = b+(i+.5)*dr; w += (f(r)+A*r+B/r)*dr
    return abs(w)
for a_, b_, tt in ((13, 5, 0.8), (14, 5, 0.6), (14, 4, 0.5)):
    w = ring(a_, b_, tt, 1500.0)
    print(f'button dish dia {2*a_}, boss dia {2*b_}, skin {tt}: {5/w*0.25:.1f} N to move 0.25 mm (plus the switch, about 2.5 N)')
E, tr, arm = 4.0e6, 6e-3, 0.018
W = 1.1*9.81/(2*pi*0.158)
print(f'silicone rim 6 mm at the glass edge, 12.5 in pan: droop {1e3*W*arm**3/(3*E*tr**3/12):.2f} mm as a plain beam (E 4 MPa, est.)')

# ---------------------------------------------------------------- 6 leak at the tube joint
h('6 tube on the filter cap: leak of clean fresh air into the clean side')
for gap in (0.05, 0.10, 0.15):
    dp, Lr = 75.0, 4.0e-3; a = 12*2e-5*Lr/(gap*1e-3)**2; b = 1.5*1.1/2
    v = (-a+sqrt(a*a+4*b*dp))/(2*b)
    print(f'  mean gap {gap}: {v:.1f} m/s, {1000*v*2*pi*36.2e-3*gap*1e-3:.3f} L/s = {100*v*2*pi*36.2e-3*gap*1e-3/0.0051:.1f} % of the fan flow')

print(f'  slot 0.5 mm round the tongue, 34 mm long: {0.6*sqrt(2*75/1.1)*17e-6*1000:.2f} L/s = {0.6*sqrt(2*75/1.1)*17e-6/0.0051*100:.1f} %')
RIM = [(122,-73),(122,-71.4),(129,-70.8),(132.6,-65.3),(134.4,-63.4),(138.05,-68.25),(140.5,-66.5),(135.6,-59.95),(137.6,-58.5),(143.6,-66.2),(147.5,-68.6),(163.2,-70.4),(164.5,-71.4),(164.5,-76),(163,-76),(163,-73)]
a2 = sum(RIM[i][0]*RIM[(i+1)%len(RIM)][1]-RIM[(i+1)%len(RIM)][0]*RIM[i][1] for i in range(len(RIM)))/2
cx = sum((RIM[i][0]+RIM[(i+1)%len(RIM)][0])*(RIM[i][0]*RIM[(i+1)%len(RIM)][1]-RIM[(i+1)%len(RIM)][0]*RIM[i][1]) for i in range(len(RIM)))/(6*a2)
rim_g = abs(a2)*2*pi*cx/1000*1.15 + 3*1.2*3*2*pi*143/1000*1.15
print(f'\nrim section {abs(a2):.0f} mm2 at r {cx:.0f}: {rim_g:.0f} g')
# ---------------------------------------------------------------- 7 mass
h('7 mass, g (est.)')
m = {'glass 3.0': 528, 'rim': round(rim_g), 'hole grommet': 7, 'fan floor': 37, 'body': 40, 'wheel': 11, 'motor': 21, 'screws': 1, 'cut-off + leads': 4,
     'battery + tape': 37, 'board': 20, 'top': 9, 'filter cap': 55, 'filter': 24, 'basket 0.4 steel': 74}
print(m, 'sum', sum(m.values()), '(r4 1,456)')
low = sum(m[k] for k in ('glass 3.0', 'rim', 'hole grommet', 'filter cap', 'filter', 'basket 0.4 steel'))
print('hanging below the head:', low, 'g; three times that:', round(low*3*9.81/1000), 'N (r4 45 N)')

# ---------------------------------------------------------------- 8 cost
h('8 cost, USD (est.)')
proto = {'glass (r4 quote range)': (60, 750), 'rim: taken from a shop lid, or cast': (20, 120), 'hole grommet': (5, 15), 'five printed parts, two sets': (104, 264),
 'basket': (60, 250), 'filters, three': (60, 200), 'board, two assembled': (230, 330), 'motor, two': (44, 44), 'battery': (17, 17), 'cut-off': (6, 12), 'tape': (8, 8), 'screws': (8, 8)}
print('prototype order:', sum(a for a, b in proto.values()), 'to', sum(b for a, b in proto.values()), '; r4 2,500 to 4,900')
print('  without the glass:', sum(a for k, (a, b) in proto.items() if 'glass' not in k), 'to', sum(b for k, (a, b) in proto.items() if 'glass' not in k), '; r4 2,440 to 4,150')
prod = dict(glass=3.35, rim=3.20, grommet=0.20, fan_floor=1.30, body=1.30, top=0.55, fan=4.50, screws=0.06, cutoff=0.25, battery=2.90, tape=0.05, board=6.00, cap=1.40, filt=1.80, basket=3.30, packaging=3.40)
tot = sum(prod.values()); print('material at 1,000:', round(tot, 2), 'against 42.31;  leaves the factory at', round((tot*1.035+2.2)*1.15+0.5, 2), 'against 54.31')
tools = dict(rim=3.5, grommet=1.0, glass=2.0, basket=8.5, cap=7.0, filter=3.0, fan_floor=10.0, body=13.0, top=5.0, wheel=5.0, motor=3.0, test=3.0, box=3.0, trials=3.0)
print('tools, thousand USD:', sum(tools.values()), 'against 99.8')
