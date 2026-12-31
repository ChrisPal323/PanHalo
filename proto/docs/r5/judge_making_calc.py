#!/usr/bin/env python3
"""Numbers behind judge_making.md: one common yardstick for concepts A to E (making and cost).
Reads the concepts' own drawing scripts (geometry only, nothing is written or changed). All prices are ESTIMATES in USD.
Run: python3 judge_making_calc.py"""
import os, re, sys, math, types
from math import pi, sqrt
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
def vol(p):                                            # ring volume of an (r,z) polygon, cm3 (Pappus)
    A = C = 0
    for (a, b), (c, d) in zip(p, p[1:]+p[:1]):
        k = a*d-c*b; A += k; C += (a+c)*k
    return abs(2*pi*C/6)/1000
def capture(fn, cut):                                  # run a drawing script up to its output line, keep every polygon
    src = open(os.path.join(HERE, fn)).read(); src = src[:src.index(cut)]
    got = []; ns = {'__file__': os.path.join(HERE, fn), '__name__': 'x', '_got': got}
    src = re.sub(r'(?m)^def poly\((\w+)(.*)\n', lambda m: f'def poly({m.group(1)}{m.group(2)}\n    _got.append([tuple(q) for q in {m.group(1)}])\n', src, count=1)
    exec(compile(src, fn, 'exec'), ns); return got
near = lambda polys, pt: min(polys, key=lambda p: min(math.dist(q, pt) for q in p) + (0 if any(math.dist(q, pt) < .02 for q in p) else 99))

A = capture('concept_A_section.py', '# air\n'); B = capture('concept_B_section.py', '# axis\n'); D = capture('concept_D_draw.py', '# ---- air\n')
import concept_C_geom as G
import concept_E_section as E
Eg = []; op = E.poly
def rec(pts, *a, **k): Eg.append([tuple(q) for q in pts]); return op(pts, *a, **k)
E.poly = rec
class _Sink:                                           # draw() ends by saving its SVG: throw that away, so E's drawing file stays as it is
    def write(self, *_): pass
E.open = lambda *a, **k: _Sink(); E.draw(); del E.open
V = {}
V['A'] = {'cap': vol(near(A, (34, -14)))+3.5, 'floor': vol(near(A, (35.4, -14)))-vol(near(A, (60, 15.9)))+5, 'body': vol(near(A, (0, 28.3)))+4, 'wheel': vol(near(A, (0, 13.3)))+4.5, 'top': vol(near(A, (0, 54.1))), 'rim': vol(near(A, (122, -73)))}
V['B'] = {'cap': vol(near(B, (37.2, 6)))+1, 'floor': vol(near(B, (61.5, 18.45)))+10, 'body': vol(near(B, (16.5, 30.8)))+4, 'wheel': vol(near(B, (15.5, 13.3)))+4.5, 'top cap': vol(near(B, (7.7, 52.05))), 'rim': vol(near(B, (122, -77))), 'filter ring': vol(near(B, (65.5, -19))), 'glow seal': vol(near(B, (0, 51.1)))}
V['C'] = {'cap': G.vol(G.parts['cap'])+1, 'floor': G.vol(G.parts['base'])+6, 'body': G.vol(G.parts['body'])+4, 'wheel': G.vol(G.parts['wheel'])+3.6, 'frame': G.vol(G.parts['frame'])+1.5, 'light ring': G.vol(G.parts['light ring'])+1.5, 'rim': G.vol(G.parts['rim'])}
V['D'] = {'cap': vol(near(D, (34.4, 7.5)))+1.5, 'floor': vol(near(D, (37.2, 10.2)))+6, 'body': vol(near(D, (61.5, 0.3)))+vol(near(D, (55.87, 19.73)))+4, 'wheel': vol(near(D, (40, 23.5)))+4.5, 'frame': vol(near(D, (67.3, -21)))+3, 'top cap': vol(near(D, (9.0, 52.8))), 'skin': vol(near(D, (0, 50.6))), 'rim': vol(near(D, (123.5, -74.5)))}
V['E'] = {'cap': vol(near(Eg, (26, 15.6)))+6, 'floor': vol(near(Eg, (28.2, 11.4)))+8, 'body': vol(near(Eg, (0, 31.1)))+4, 'wheel': vol(near(Eg, (0, 15.9)))+4.5, 'frame': vol(near(Eg, (69, -17.4))), 'light ring': vol(near(Eg, (37.2, 59.1))), 'top cap': vol(near(Eg, (0, 62.4))), 'rim': vol(E.RIM)}
if __name__ == '__main__':
    print('1 VOLUMES, cm3 (ring sections from each drawing + my allowance for ribs, vanes, blades)')
    for k, d in V.items(): print('  ', k, {n: round(v, 1) for n, v in d.items()}, '| nylon prints', round(sum(v for n, v in d.items() if n not in ('rim', 'glow seal', 'skin', 'filter ring')), 0))

    print('\n2 COUNTS (kinds, pieces; as written, then with the same things counted for all)')
    cnt = {'A': (16, 21, 1, 1, 'filter needs a ring and a cloth in a prototype (as B, D, E)'), 'B': (21, 29, 0, 0, '-'), 'C': (24, 30, 1, 1, 'battery tape 0.3, in its stack but not in its list'),
           'D': (22, 27, 0, 0, '-'), 'E': (20, 24, 0, 0, 'rim arrives on the glass: 19 / 23 in the hand')}
    for k, (a, b, c, d, w) in cnt.items(): print(f'   {k}: {a}/{b} -> {a+c}/{b+d}  ({w})')

    print('\n3 HOLES AND WEBS OF THE BASKET (cone r 41 to 50; inside r 41 the web is thinnest)')
    slant = sqrt(81+49); cone = pi*91*slant/100
    print(f'   cone face {cone:.1f} cm2; 12.9 open = {12.9/cone*100:.0f} %')
    print(f'   A: 1.0 holes at pitch 1.40: web 0.40; printed steel at -0.5 on inner features: hole 0.5, open area x{(0.5/1.0)**2:.2f} = {13.2*.25:.1f} cm2; at -0.3: {13.2*.49:.1f}')
    print(f'   B: 116 slots 1.5: web at r 41 {2*pi*41/116-1.5:.2f} mm (JLC: 0.8 machined, 1.0 to 1.5 printed steel)')
    print(f'   C: 49 slots 3.0: web at r 41.8 {2*pi*41.8/49-3:.2f} mm; at -0.5 on the slot the area is x{2.5/3*8.9/9.4:.2f}')
    d = 0.664; print(f'   D: hole size not given; 40 % open with a 1.0 web needs holes of {d/(1-d):.1f} mm, with a 1.5 web {1.5*d/(1-d):.1f} mm')
    laser = lambda n, t: (n*t+15)*1.20/87
    book = 3.88
    a_b = book+(laser(1700, .1)-1.20)*1.25-.25*1.25
    print(f'   product, cost book route (717 holes, 0.1 s each = 1.20; line 3.88): A with 1,700 holes: laser step {laser(1700,.1):.2f}, basket {a_b:.2f} (A says 3.30)')
    mat = .15*.15*.0008*7930*3.0
    for nm, s in (('laser, flat bed 0.04 s a hole', laser(1702, .04)), ('perforating die (tool about 8,000 to 12,000)', .15)):
        print(f'   E plate: steel {mat:.2f}, blank 0.10, holes {s:.2f} ({nm}), deburr and passivate 0.25, inspect 0.08, margin 25 %: {(mat+.10+s+.25+.08)*1.25:.2f} (E says 0.90)')

    print('\n4 EXHAUST OF A with its own snap legs counted (its strength check has six legs 8 wide, its area check twelve fins 1.5)')
    for nm, bl in (('12 fins x 1.5', 18), ('6 legs x 8 + 6 fins x 1.5', 57)): print(f'   {nm}: {(2*pi*56-bl)*4.1/100:.1f} cm2 (keep 13.8)')
    print('\n5 BUTTONS made as a thin skin of nylon (plate clamped at its edge, load in the middle, E 1500)')
    for nm, a, t in (('E as drawn', 13, 1.2), ('E at 1.0, the thinnest wall JLC recommends', 13, 1.0), ('E at 0.8', 13, .8)):
        Dp = 1500*t**3/12/(1-.16); print(f'   {nm}, {t}: {16*pi*Dp*.25/a**2:.0f} N for 0.25 mm, plus about 2.5 N of the switch')
    print("   A: its own calculation says 8 N at 0.6 mm (JLC's recommended least wall for nylon is 1.0)")
    print('\n6 VANES IN ONE BODY (D): a radial vane 5.6 long, tool slide pulling along x; undercut = 5.6 x sin(angle)')
    print('  ', {ang: round(5.6*math.sin(math.radians(ang)), 1) for ang in (7.5, 22.5, 45, 90)}, 'mm: only 2 of 24 vanes can lie in line with a pair of slides')

    # ------------------------------------------------------------------ prototype, one yardstick
    print('\n7 PROTOTYPE ORDER, one yardstick (two of each print, two boards, two motors, one spare-free basket, three filters)')
    lo = lambda v: 1+.30*v; hi = lambda v: 3+.55*v
    P = {}
    skip = ('rim', 'glow seal', 'skin', 'filter ring', 'frame')
    for k in 'ABCDE':
        n = [v for m, v in V[k].items() if m not in skip]
        P[k] = {'prints x2': (2*sum(map(lo, n)), 2*sum(map(hi, n)))}
    same = {'motor x2': (38, 44), 'screws, wire, small bits': (15, 35), 'shipping': (100, 200)}
    for k in P: P[k].update(same)
    P['A'].update({'glass': (60, 750), 'rim + grommet, cast': (70, 180), 'basket: spun, laser holes': (250, 600), 'filters x3': (50, 200), 'boards x2': (230, 330), 'battery': (17, 34), 'cut-off, tape': (12, 20)})
    P['B'].update({'glass': (60, 750), 'rim + glow seal, cast': (80, 200), 'basket: milled plate': (90, 250), 'filters x3 with ring, mesh': (55, 120), 'boards x2': (210, 310), 'cells, pads': (30, 50), 'O-ring, bead': (12, 25)})
    P['C'].update({'glass': (60, 750), 'rim, cast': (70, 180), 'basket: printed steel': (60, 200), 'filters x3, frames, carbon, mesh': (135, 215), 'boards x2': (230, 320), 'battery': (17, 34), 'strip, cord, foam, pad, bead': (37, 82), 'top disc': (25, 60)})
    P['D'].update({'glass': (60, 750), 'rim, cast': (70, 180), 'basket: printed steel': (60, 200), 'filters x3, frames, mesh': (60, 130), 'boards x2': (170, 260), 'cells x2 (+2)': (30, 60), 'strip, O-rings, foam, bead, skin': (30, 75)})
    P['E'].update({'glass with rim': (100, 850), 'grommet, cast': (15, 40), 'grease plate': (15, 50), 'filters x3, frames': (50, 110), 'boards x2': (210, 310), 'pack': (20, 50), 'bead, cut-off, foam': (18, 35)})
    said = {'A': (620, 2020), 'B': (567, 1859), 'C': (890, 2450), 'D': (560, 2300), 'E': (655, 1780)}
    for k, d in P.items():
        a, b = (sum(x[i] for x in d.values()) for i in (0, 1)); g = d.get('glass', d.get('glass with rim'))
        print(f'   {k}: {a:.0f} to {b:.0f}, middle {(a+b)/2:.0f}; without glass {a-g[0]:.0f} to {b-g[1]:.0f}, middle {(a+b-sum(g))/2:.0f}; concept says {said[k][0]} to {said[k][1]};  prints {d["prints x2"][0]:.0f} to {d["prints x2"][1]:.0f}')
    print('   own glass mould, if no stock shape fits: +300 to 1,500 for ANY concept [R4]; only E names it')

    # ------------------------------------------------------------------ product, one yardstick
    print('\n8 PRODUCT MATERIAL at 1,000, one yardstick (cost-book lines; plastics by weight; est.)')
    RES = {'PBT': (1.31, 4.0), 'PPSU': (1.29, 24.0), 'PC': (1.20, 4.0)}
    def mould(v, res, mach):
        rho, kg = RES[res]; return (v*rho/1000*kg*1.05+mach)*1.25
    print('   check of the rule: r4 product drum 38 g PBT ->', round((.038*4*1.05+.60)*1.25, 2), '(book 1.01)')
    Q = {k: {'fan': 4.50, 'packaging': 3.40 if k != 'E' else 3.10} for k in 'ABCDE'}
    Q['A'].update(glass=3.35, rim=3.20, grommet=.20, basket=a_b, filt=1.80, cap=mould(V['A']['cap'], 'PPSU', .6), floor=mould(V['A']['floor'], 'PBT', .6), body=mould(V['A']['body'], 'PBT', .8), top=mould(V['A']['top'], 'PC', .4), board=6.30, battery=3.40, small=.36)
    Q['B'].update(glass=3.35, rim=3.30, oring=.12, basket=2.90, filt=1.80, cap=mould(V['B']['cap'], 'PPSU', .6), floor=mould(V['B']['floor'], 'PBT', .6), body=mould(V['B']['body'], 'PBT', .8), top=mould(V['B']['top cap'], 'PBT', .25), glow=.60, board=6.00, battery=3.40, small=.48)
    Q['C'].update(glass=3.35, rim=3.00, seals=.37, basket=3.95, filt=2.20, cap=mould(V['C']['cap'], 'PPSU', .7), floor=mould(V['C']['floor'], 'PBT', .6)+.60, body=mould(V['C']['body'], 'PBT', .8), top=.55+.45+.12, board=6.30, battery=3.60, small=.65)
    Q['D'].update(glass=3.35, rim=3.30, seals=.45, basket=4.20, filt=2.00, cap=mould(V['D']['cap'], 'PPSU', .6), floor=mould(V['D']['floor'], 'PBT', .6), body=mould(V['D']['body'], 'PBT', 1.0), top=mould(V['D']['top cap'], 'PBT', .25)+.60, board=6.00, battery=3.40, small=.40)
    Q['E'].update(glass=3.10, rim=2.60, grommet=.25, basket=1.60, filt=2.10, cap=mould(V['E']['cap'], 'PPSU', .8), floor=mould(V['E']['floor'], 'PBT', .6), body=mould(V['E']['body'], 'PBT', .8), top=mould(V['E']['top cap'], 'PBT', .25)+.35, board=6.00, battery=3.40, small=.65)
    RIMG = {k: V[k]['rim']*1.15 for k in V}
    rimp = lambda g: (g/1000*8*1.05+.90)*1.20             # silicone 6 to 10 USD/kg [K12]; press and post-cure 0.90, margin 20 % (est.)
    for k in Q: Q[k]['rim'] = rimp(RIMG[k])
    print('   check of the rim rule: earlier product rim 108 g ->', round(rimp(108), 2), '(book 2.69, four seats)')
    print('   rims as drawn:', {k: f'{g:.0f} g, {rimp(g):.2f}' for k, g in RIMG.items()}, "| E states 210 g and 2.40; at 210 g:", round(rimp(210), 2))
    ps = {'A': 33.56, 'B': 32.76, 'C': 37.33, 'D': 37.0, 'E': 29.85}
    labour = {'A': 1.8, 'B': 2.1, 'C': 2.4, 'D': 2.1, 'E': 1.8}
    for k, d in Q.items():
        m = sum(d.values()); print(f'   {k}: material {m:.1f} (concept says {ps[k]}); factory price {(m*1.035+labour[k])*1.15+.5:.1f} with labour {labour[k]};  cap {d["cap"]:.2f}, floor {d["floor"]:.2f}, body {d["body"]:.2f}')

    print('\n8b TOOLS at 1,000 a year, thousand USD, from the cost book tool list (+-30 %)')
    base = {'fan wheel': 5, 'motor': 3, 'test rigs': 3.5, 'packaging': 3, 'samples and corrections': 3, 'glass jig': 2, 'rim': 3.5, 'cap (ribs, lock)': 8.5, 'fan floor': 9.8}
    T = {'A': {'body with side slides': 14, 'clear top': 3, 'basket': 9.5, 'filter': 4, 'grommet': 1},
         'B': {'body, straight pull': 11, 'top cap': 2, 'glow seal': 3, 'basket stamp and pierce': 9, 'filter': 4},
         'C': {'body': 11, 'second floor moulding': 4, 'top disc': 2, 'light ring': 3, 'basket': 9.5, 'filter, honeycomb': 6, 'seals': 1},
         'D': {'body (vanes moved to the floor)': 13, 'top cap': 2, 'skin': 2, 'frame 2K': 4, 'basket': 9.5, 'filter': 2},
         'E': {'floor: 28 side holes (0 if notches)': 4, 'body, straight pull': 11, 'top cap, light ring': 5, 'frame 2K, filter': 5, 'plate blank and pierce die': 9, 'grommet': 1}}
    tc = {'A': '70', 'B': '85 to 90', 'C': 'not given', 'D': '75', 'E': 'not given'}
    for k, d in T.items(): print(f'   {k}: {sum(base.values())+sum(d.values()):.0f} (concept says {tc[k]}); own items {d}')
    print('\n8c REPAIRED: A with C-type printed basket and a flat mesh: prototype without glass', end=' ')
    a0, a1 = (sum(x[i] for m, x in P['A'].items() if m != 'glass') for i in (0, 1)); a0 += 70-250; a1 += 215-600
    print(f'{a0:.0f} to {a1:.0f}, middle {(a0+a1)/2:.0f}')
    print('\n9 HAND OPERATIONS IN THE PROTOTYPE BUILD (each part placed, screw turned, wire pushed in, piece cut, bead of glue = 1)')
    ops = {'A': dict(sensor=2, motor=6, wheel=3, floor=1, tape_batt=3, wires=6, board_top=2, test=1, lid=7, filter_made=3, rim_cast=2), 'B': dict(sensor=2, motor=6, wheel=3, floor=4, pads_cells=6, wires=9, board_top=3, test=1, lid=7, mesh=2, filter_made=3, rim_cast=2),
           'C': dict(cutting=5, sensor=3, motor=6, wheel=4, floor=4, foam_batt_tape=3, wires=6, board_top=4, test=1, lid=7, gauge=1, mesh=1, filter_made=5, rim_cast=2), 'D': dict(cutting=3, sensor=2, motor=6, wire_seal=1, wheel=3, floor=1, foam_cells=3, wires=9, board_top=3, test_charge=2, lid=9, filter_made=3, rim_cast=2),
           'E': dict(sensor=3, motor=6, wheel=3, floor=1, pad_batt=3, wires=6, board_top=3, test=1, lid=5, filter_made=3, grommet_cast=1)}
    waits = {'A': 'filter glue, rim', 'B': 'filter 24 h, rim', 'C': 'filter overnight, rim 16 h', 'D': 'filter, wire seal, rim', 'E': 'filter edge, grommet'}
    for k, d in ops.items(): print(f'   {k}: {sum(d.values())} operations; waits: {waits[k]}')
