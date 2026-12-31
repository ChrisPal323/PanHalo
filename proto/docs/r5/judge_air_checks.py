#!/usr/bin/env python3
"""Judge 'air, heat and safety': flow areas, vent aim, battery heat and rim landing of concepts A to E, one method for all.
Coordinates are copied from each concept's own section script (r, z in mm; z 0 = glass top at the hole edge).
Area of a ring passage = smallest cone frustum between its two walls, pi*(r1+r2)*distance, less the ribs that stand in it."""
from math import pi, sqrt, hypot, atan2, degrees, cos, tan, radians, exp, log
import numpy as np

def sphere(RO, T):
    zc = -sqrt(RO**2-46.0**2)
    return (lambda r: zc+sqrt(RO**2-r*r)), (lambda r, off=0.0: zc+sqrt((RO-T-off)**2-r*r))
go, gu = sphere(172.0, 3.0)
eo, eu = sphere(216.1, 4.0)
def pts(poly, step=0.1):
    out = []
    for (a, b), (c, d) in zip(poly, poly[1:]):
        n = max(1, int(hypot(c-a, d-b)/step)); out += [(a+(c-a)*i/n, b+(d-b)*i/n) for i in range(n)]
    return np.array(out+[poly[-1]], float)
def frustum(w1, w2, rib=0.0, n=0):
    """smallest passage between two walls, cm2; rib = rib thickness, n = number of ribs. returns area net, gap, mean r"""
    a, b = pts(w1), pts(w2)
    d = np.hypot(a[:, None, 0]-b[None, :, 0], a[:, None, 1]-b[None, :, 1]); rm = (a[:, None, 0]+b[None, :, 0])/2
    A = (2*pi*rm-n*rib)*d; i, j = np.unravel_index(np.argmin(A), A.shape)
    return A[i, j]/100, d[i, j], rm[i, j]
curve = lambda f, r0, r1, n=60: [(r0+(r1-r0)*i/n, f(r0+(r1-r0)*i/n)) for i in range(n+1)]
line4 = lambda r: -13.5-(r-42)*4.4/32 if r > 42 else -13.5
def efloor(r):
    if r <= 35: return -10.6
    ln = -10.6-0.118*(r-35)
    if r < 66: return ln
    t = min(1, (r-66)/8.0); s = t*t*(3-2*t); return ln*(1-s)+(eu(r)-2*1.08)*s

C = {}
C['A'] = dict(foot=([(61.0, .3), (61.5, .3)], curve(go, 56, 70)), deck=([(47, 10.2), (60, 10.2)], [(44, go(46)+1.8), (53, go(53)+1.8), (53, go(53)), (60, go(60))], 5, 12*0+6),
  ring=(37, 44, 0.58), slot=([(44, gu(44)-1.7), (51.8, gu(51.8)-1.7), (52.2, gu(52.2))]+curve(gu, 52.3, 68), [(41.2, -13.4), (68, -13.4-(68-41.2)*4.5/32.8)], 1.5, 12),
  noz=([(74, -17.9), (75.5, -16.54), (76, -17.14)], curve(gu, 73, 80), 1.5, 12),
  clean=([(34, -15.6), (42, -15.6)], [(33, -21.2), (44, -21.2)]), chim=(34.0, 'tube 35.4 / cap 34'),
  seam=([(54.4, 14.35), (61.5, 18.45)], [(59, 21.54), (61.5, 22.98)], 2.0, 12), low=((54.4, 14.35), (61.5, 18.45)), up=((59, 21.54), (61.5, 22.98)))
C['B'] = dict(foot=([(60.4, .3), (61.5, .3)], curve(go, 56, 70)), deck=([(41, 10.2), (60, 10.2)], [(46, 0), (50, 1.6), (52.4, 1.9), (54.5, -.5), (60, go(60))], 1.6, 12),
  ring=(41, 46, 1.0), slot=([(46, 0), (46, gu(46))]+curve(gu, 46.1, 68), [(38.7, -9), (41, -9.3), (62, -13.4), (68, -15.57)], 0, 0),
  noz=([(74, -18), (75.3, -16.8), (76, -17.03)], curve(gu, 73, 80), 1.5, 12),
  clean=([(37.2, -9.5), (39, -10.9), (44, -11.8)], [(33, -19.8), (44, -19.8)]), chim=(37.2, 'cap 37.2'),
  seam=([(50.3, 12), (61.5, 18.45)], [(56, 20.47), (61.5, 23.65)], 1.2, 36), low=((50.3, 12), (61.5, 18.45)), up=((56, 20.47), (61.5, 23.65)))
lo30 = lambda r: 18.45-(61.5-r)*tan(radians(30))
C['C'] = dict(foot=([(61.0, .3), (61.5, .3)], curve(go, 56, 70)), deck=([(42.8, 10.2), (60, 10.2)], [(43.3, 3.25), (44.3, 3.7), (47.2, 3.7), (51, 2), (54.5, .75), (54.6, go(54.6)), (60, go(60))], 1.5, 6),
  ring=(37.4, 42.8, 0.49), slot=([(42.8, -4.6), (44.2, -4.6), (49, gu(49, 1.5)), (53.8, gu(53.8, 1.5))]+curve(gu, 54.2, 68), [(36.3, -13.5), (42, -13.5), (68, line4(68))], 0, 0),
  noz=([(74.2, -17.6), (75.5, gu(75.5, 2.0)), (76, gu(75.5, 2.0)-.5)], curve(gu, 73, 80), 1.5, 12),
  clean=([(33.6, -14.9), (35, -15.6), (42, -15.3)], [(32, -21.2), (44, -21.2)]), chim=(33.05, 'cap 33'),
  seam=([(55.87, lo30(55.87)), (61.5, lo30(61.5))], [(55.87, lo30(55.87)+4.861), (61.5, lo30(61.5)+4.861)], 1.0, 24),
  low=((55.87, lo30(55.87)), (61.5, 18.45)), up=((55.87, lo30(55.87)+4.861), (61.5, 18.45+4.861)))
C['D'] = dict(foot=([(60.8, .3), (61.5, .3)], curve(go, 56, 70)), deck=([(44.5, 10.2), (60, 10.2)], [(44.5, 1.5), (54, go(54)+1.5), (54, go(54)), (60, go(60))], 5, 6),
  ring=(39.6, 44.5, 0.54), slot=([(44.5, 1.5), (44.5, gu(46, 1.5)), (49, gu(49, 1.5)), (53.6, gu(53.6, 1.5))]+curve(gu, 54, 68), [(39.8, -13.3), (42, -13.5), (68, line4(68))], 0, 0),
  noz=([(74, -17.9), (75.5, -16.9), (76.2, -17.3)], curve(gu, 73, 80), 1.5, 12),
  clean=([(34.4, -14.5), (38, -15.0), (42, -15.1), (62, -17.8)], [(33, -21.3), (44, -21.3)], 14, 2), chim=(34.4, 'cap 34.4'),
  seam=([(55.87, 15.2), (61.5, 18.45)], [(55.87, 19.73), (61.5, 22.98)], 1.4, 24), low=((55.87, 15.2), (61.5, 18.45)), up=((55.87, 19.73), (61.5, 22.98)))
C['E'] = dict(foot=([(60.9, 1.4), (61.5, 2.2)], curve(eo, 55, 70)), deck=([(35, 13), (59, 13)], [(35, eo(36)+1.2), (36, eo(36)+2), (42.5, eo(42.5)+2), (43.5, eo(43.5)), (59, eo(59))], 5, 6),
  ring=(27.8, 35, 0), slot=([(35, 0), (35, eu(36)-1.2), (36, eu(36)-2), (42.5, eu(42.5)-2), (43.5, eu(43.5))]+curve(eu, 43.6, 66), curve(efloor, 30, 66), 1.2, 6),
  noz=(curve(efloor, 73, 76), curve(eu, 73, 80), 1.5, 12),
  clean=([(26, -12.2), (35, -12.2), (45, efloor(45)-1.6)], [(25, -17.8), (45, -17.8)]), chim=(26.0, 'core 26'),
  seam=([(50.4, 15), (60.9, 21.3), (61.5, 20.8)], [(54.5, 26.8), (56, 26.1), (61.5, 26.1)], 1.2, 24), low=((50.4, 15), (60.9, 21.3)), up=((56, 26.1), (61.5, 26.1)))
C = {'r4': dict(foot=C['C']['foot'], deck=None, ring=(37.4, 42.9, 1.1), slot=([(42, -4.6), (44.75, -7), (56, -9), (66, -10.6)], [(36.5, -13.5), (42, -13.5), (66, line4(66))], 0, 0),
  noz=C['C']['noz'], clean=([(34, -15.6), (42, -15.6)], [(33, -22.0), (44, -22.0)]), chim=(33.0, ''), seam=C['C']['seam'], low=C['C']['low'], up=C['C']['up']), **C}
KEEP = dict(foot=19.5, deck=17.7, ring=12.4, slot=16.8, noz=9.1, clean=14.4, seam=13.0)
print('1 FLOW AREAS, cm2 net (smallest place; gap mm at radius)')
print('%-3s' % '', *('%-22s' % k for k in KEEP)); print('%-3s' % 'r4', *('%-22s' % ('keep %.1f' % v) for v in KEEP.values()))
for k, c in C.items():
    row = []
    for n in KEEP:
        if n == 'ring': a = pi*(c['ring'][1]**2-c['ring'][0]**2)/100-c['ring'][2]; row.append('%5.1f (%.1f wide)' % (a, c['ring'][1]-c['ring'][0]))
        elif n == 'clean':
            a, g, r = frustum(c[n][0], c[n][1], *(c[n][2:] or (0, 0))); row.append('%5.1f (%.1f at %.0f)' % (a, g, r))
        elif c[n] is None: row.append('-')
        else:
            w = c[n]; a, g, r = frustum(w[0], w[1], *(w[2:] if len(w) > 2 else (0, 0))); row.append('%5.1f (%.2f at %.0f)' % (a, g, r))
    print('%-3s' % k, *('%-22s' % x for x in row))
print('chimney bores cm2:', {k: (c['chim'][1], round(pi*c['chim'][0]**2/100, 1)) for k, c in C.items()})
print('\n2 VENT AIM (needs 30 -3/+3 deg, both lips facing over 6.0 mm)')
ang = lambda s: degrees(atan2(s[1][1]-s[0][1], s[1][0]-s[0][0]))
for k, c in C.items():
    a, b = ang(c['low']), ang(c['up']); al = radians(a); u = (cos(al), np.sin(al))
    s = [((p[0]-c['low'][0][0])*u[0]+(p[1]-c['low'][0][1])*u[1]) for p in (c['low']+c['up'])]
    face = min(s[1], s[3])-max(s[0], s[2])
    print('  %s lower %.1f deg, upper %.1f deg, mean %.1f; upper lip %.1f long; lips face each other over %.1f mm' % (k, a, b, (a+b)/2, hypot(c['up'][1][0]-c['up'][0][0], c['up'][1][1]-c['up'][0][1]), face))

print('\n3 BATTERY POCKET, one-mass balance, same coefficients for all; offset set so that r4 = 56 / 53 / 53 (Low/Medium/High)')
def pocket(q, texh, R, H, rn, Gneck, foil=True, room=25.0):
    s = (texh-room)/(68.3-room); air = [room+(t-room)*s for t in (47, 54, 63)]
    A = [pi*R*R*1e-6, 2*pi*R*H*1e-6, pi*(R*R-rn*rn)*1e-6]; h = [24.7, 10.6, 9.6]; sg = 5.67e-8; e = .1 if foil else .9
    f = lambda t: sum(x*a*(t-y) for x, a, y in zip(h, A, air))+.9*sg*((t+273.15)**4-(room+273.15)**4)*(A[0]+.8*A[1])+e*sg*((t+273.15)**4-330.**4)*A[2]-q-Gneck*(texh+6-t)
    lo, hi = 20., 150.
    for _ in range(60):
        m = (lo+hi)/2; lo, hi = (m, hi) if f(m) < 0 else (lo, m)
    return lo
TE = (76.6, 68.3, 59.9); G4 = 0.0263
base = [pocket(q, t, 40, 17.6, 28, G4) for q, t in zip((.17, .32, .89), TE)]; off = [a-b for a, b in zip((56, 53, 53), base)]
print('   r4 model', [round(x, 1) for x in base], 'offset', [round(x, 1) for x in off])
CL = 0.0113/(pi*12**2)            # neck path per mm2 of open floor (E's air gap + 2 mm), W/K/mm2
H = {'A': (41, 16.3, 22, (.65, 1.10, 2.20), TE, False, CL*pi*19.2**2, '1 cell + step-up (r4 head + fan board heat), bare floor'),
     'B': (47, 13.6, 33, (.41, .54, 1.07), TE, True, CL*pi*31**2*.5, '2 cells, foil pad'),
     'C': (41, 12.8, 27, (.70, 1.01, 1.95), TE, False, CL*pi*17**2, '1 cell + step-up and driver, metal top'),
     'D': (47, 14.8, 22, (.35, .55, 1.15), TE, False, CL*pi*11**2, '2 cells, thick floor'),
     'E': (40, 18.5, 26.5, (.42, .55, .95), (94, 82.5, 72), False, CL*pi*12**2, '2 cells, exhaust as E simulated, holes closed')}
for k, (R, h, rn, q, te, foil, g, note) in H.items():
    c = [pocket(a, t, R, h, rn, g, foil)+o for a, t, o in zip(q, te, off)]
    w = [pocket(a*1.3, t+5, R, h, rn, g*1.5, False)+o for a, t, o in zip(q, te, off)]
    print('   %s %-48s %s  | losses +30 %%, exhaust +5, no foil: %s' % (k, note, ' / '.join('%.1f' % x for x in c), ' / '.join('%.1f' % x for x in w)))
c = [pocket(a, t, 40, 18.5, 26.5, CL*pi*12**2, False)+o for a, t, o in zip(H['E'][3], (88, 77, 68), off)]; print('   E with its 28 cooling holes open (77 at Medium)', ' / '.join('%.1f' % x for x in c))

print('\n4 FIRE STOP: seconds from hot gas at the filter to the fan off; filter lag 9 s first order (concept A\'s own estimate), then the sensor')
def trip(Tg, tau, Ttrip, lag, T0=68.0, dt=.01):
    g = s = T0; t = 0.0
    while s < Ttrip and t < 300: g += (Tg-g)*dt/lag; s += (g-s)*dt/tau; t += dt
    return t if t < 300 else float('nan')
for n, tau, tt in (('A bimetal can 115 C, 30 s', 30, 115), ('B bead 110 C, 3.5 s (rise > 2 K/s not counted)', 3.5, 110), ('C bead 110 C, 3 s', 3, 110), ('D bead 120 C, 3 s', 3, 120), ('E bead 110 C, 3 s', 3, 110), ('E second stop 120 C, 30 s', 30, 120)):
    print('   %-50s' % n, ', '.join('%d C gas: %.0f s (without filter lag %.0f s)' % (T, trip(T, tau, tt, 9), trip(T, tau, tt, .02)) for T in (160, 200, 300)))

print('\n5 RIM: sideways shift (mm) from centred; pan wall 3 mm wide, mean radius 128 / 139 / 149 / 157.5 (assumed)')
seats = {'A': dict(edges=[122, 163], fins=[132, 143.5, 154.5], h=3.0, note='soft fins fold'), 'B': dict(edges=[124.5, 135.5, 145.5, 154.5, 163.7], fins=[], h=2.0, note='steps'),
         'C': dict(edges=[122.6, 164], fins=[124.7, 135.7, 145.7, 154.7], h=2.0, note='ridges 2.6 wide'), 'D': dict(edges=[126, 134.5, 144.5, 153.8, 162], fins=[], h=1.2, note='slanted steps'),
         'E': dict(edges=[122.8, 133, 143.5, 153.5, 165], fins=[], h=2.0, note='steps')}
pans = {'10 in': (126.5, 129.5), '11 in': (137.5, 140.5), '12 in': (147.5, 150.5), '12.5 in': (156, 159)}
for k, s in seats.items():
    if k == 'A': bands = [(122, 163)]
    elif k == 'C': bands = [(126.0, 134.4), (137.0, 144.4), (147.0, 153.4), (156.0, 164.0)]
    else: bands = list(zip(s['edges'], s['edges'][1:]))
    r = []
    for p, (a, b) in pans.items():
        if k == 'A': f = [a-(x+1.4) for x in [128-6.0]+s['fins'] if x+1.4 <= a]; r.append('%s %.1f' % (p, min(f)))
        else: f = [min(a-x, y-b) for x, y in bands if x <= a and b <= y]; r.append('%s %s' % (p, ('%.1f' % max(f)) if f else 'NOT on one flat'))
    print('   %s %-16s step %.1f; shift until %s: %s; if it is pushed on, the lid lifts up to %.1f on one side' % (k, s['note'], s['h'], 'a fin touches' if k == 'A' else 'a step or ridge touches', ', '.join(r), 0 if k == 'A' else s['h']))
