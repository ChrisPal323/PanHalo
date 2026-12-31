#!/usr/bin/env python3
"""Concept E: battery pocket temperature, one-mass balance of the head.  Outside values from P1_architecture_r2.md 5.9:
W/m2K 24.7 top / 10.6 side / 9.6 under; air at 47 / 54 / 63 C for 68 C exhaust and a 25 C room; air scales with the exhaust."""
import math
def pocket(q, texh, r, hs, rn, qn, eps_under=0.1, room=25.0):
    s = (texh-room)/(68.3-room); air = [room+(t-room)*s for t in (47, 54, 63)]
    A = [math.pi*r*r*1e-6, 2*math.pi*r*hs*1e-6, math.pi*(r*r-rn*rn)*1e-6]; h = [24.7, 10.6, 9.6]
    sg = 5.67e-8; lo, hi = 20.0, 150.0
    for _ in range(60):
        t = (lo+hi)/2
        out = sum(hh*a*(t-ta) for hh, a, ta in zip(h, A, air)) + 0.9*sg*((t+273.15)**4-(room+273.15)**4)*(A[0]+A[1]*0.8)+eps_under*sg*((t+273.15)**4-330.0**4)*A[2]
        lo, hi = (t, hi) if out < q+qn(t) else (lo, t)
    return t
r4n = lambda tb, g: (lambda t: g*(tb-t))
print('check on r4 (project: Low 56, Medium 53, High 53)')
off = {}
for n, q, te, qn, ref in (('Low', .17, 80, .52, 56), ('Medium', .32, 68.3, .51, 53), ('High', .89, 62, .54, 53)):
    t = pocket(q, te, 40, 17.6, 28, lambda x, k=qn: k); off[n] = ref-t; print('  %-6s %.1f  project minus model %+.1f' % (n, t, off[n]))
# E: neck floor (motor plate, about exhaust + 6 C) seen through a 24 mm bore, 9.9 mm air + 2 mm foam/plastic; wires; neck wall
G = 0.0113
def e(q, te, n): return pocket(q, te, 40, 18.5, 26.5, r4n(te+6, G)) + off[n]
for name, tx in (('exhaust as r4', (80, 68.3, 62)), ('exhaust as simulated for concept E, 82.5 at Medium', (98, 82.5, 74.5)), ('the same with the 28 cooling holes, 77', (91, 77, 70))):
    G = 0.0113; a = {n: round(e(q, t, n), 1) for n, q, t in zip(('Low', 'Medium', 'High'), (.42, .55, .95), tx)}
    G = 0.0056; b = {n: round(e(q, t, n), 1) for n, q, t in zip(('Low', 'Medium', 'High'), (.42, .55, .95), tx)}
    print(name, tx, '\n   0.5 foam', a, '\n   2.0 foil-faced foam', b)
q, A = 0.6e-3, 28*math.pi*1e-6; v = q/A/0.62
print('cooling holes: 28 of 2.0 mm, %.2f cm2, 0.6 L/s needs %.0f Pa' % (A*1e4, 0.55*v*v), '; exhaust', round((4.0*82.5+0.6*40)/4.6, 1))
