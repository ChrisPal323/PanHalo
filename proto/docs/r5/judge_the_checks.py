#!/usr/bin/env python3
"""Checks behind judge_the.md: finger room, view into the exhaust, visible glass, tipping, button force, counts. mm, N, degrees."""
from math import pi, tan, sin, cos, radians, sqrt, atan, degrees
import re, os
cos_ = lambda a: cos(radians(a)); sin_ = lambda a: sin(radians(a))
from judge_the_geom import C, HERE
from shapely.geometry import Polygon, LineString, Point
from shapely.ops import unary_union
fix = lambda p: Polygon(p).buffer(0)

print('== 1 HEIGHT and head')
for k, c in C.items():
    lo = min(z for r, z in c['rim'])
    print(f"{k}: head top {c['top']-c['seat']:.1f} above its drawn pan seat; {c['top']-lo:.1f} high standing on the counter; head dia {2*c['head_r']}, neck dia {2*c['neck_r']}")

print('\n== 2 FINGER ROOM: vertical gap between head and drum roof, read from the drawn outline')
for k, c in C.items():
    b = fix(c['body']); R = c['head_r']; prof = []
    r = R-0.25
    while r > c['neck_r']:
        seg = LineString([(r, 0), (r, 70)]).difference(b)
        # free pieces between drum roof and head underside
        gaps = [g for g in getattr(seg, 'geoms', [seg]) if g.bounds[1] > 20 and g.bounds[3] < 48]
        prof.append((r, max((g.length for g in gaps), default=0))); r -= 0.25
    out = []
    for t in (12, 13, 15):
        d = 0
        for r, g in prof:
            if g >= t-0.05: d = R-r
            elif R-r > 3: break
        out.append(f'{t} mm finger goes {d:.0f} deep')
    mid = [g for r, g in prof if R-r > 3]
    print(f"{k}: gap {min(mid[:20]):.1f} to {max(mid):.1f}; " + '; '.join(out))
print('D in its two scoops: 46.0 - 26.8 = 19.2 at r 33 to 47 (drawn), 14 deep; width of a scoop at r 31: %.0f long' % (2*sqrt(47**2-31**2)))
print('K14: fingertip depth 10-12 (small hand) to 14-16 (large); middle joint 15-17 to 21-24; comfortable disc 45-75, weak above 85-90 for small hands')

print('\n== 3 INTO THE EXHAUST: how high the band looks, and the first thing a ray under the upper lip hits')
for k, c in C.items():
    (r_in, z_in), (r_u, z_u), (r_l, z_l), (r_f, z_f) = c['slot']; v = c['vanes']; rv = max(r for r, z in v['z'])
    parts = dict(floor=unary_union([fix(c['base'])]+([fix(c['base2'])] if c.get('base2') else [])), roof=fix(c['body']), wheel=Polygon([(0,c['wheel'][0]),(40,c['wheel'][0]),(40,c['wheel'][1]),(0,c['wheel'][1])]))
    res = []
    for a in (15, 36, 50, 64):
        best = None
        for f in (.05, .35, .65, .95):         # rays through the opening, bottom to top
            r0, z0 = r_l+(r_u-r_l)*f, z_l+(z_u-z_l)*f; ray = LineString([(r0+.02, z0+.02*tan(radians(a))), (0, z0-r0*tan(radians(a)))])
            hits = [(max(p[0] for g in getattr(q, 'geoms', [q]) for p in g.coords), n) for n, P in parts.items() if not (q := ray.intersection(P)).is_empty]
            h = max(hits) if hits else (0, 'nothing'); best = min(best, h) if best else h
        res.append(f"{a} deg: deepest {best[1]} at r {best[0]:.0f}, band looks {(z_u-z_l)*cos_(a) + (r_l-r_u)*sin_(a):.1f} high")
    w = v.get('wide'); wide = f", {v['n']//w[0]} of them {w[1]} wide" if w else ''
    print(f"{k}: {z_u-z_l:.1f} high on the face; {v['n']} vanes of {v['t']}{wide}; gap between vane centres {2*pi*rv/v['n']:.0f}; set back {r_u-rv:.1f} | " + ' | '.join(res))
gross = 2*pi*56*4.1/100
print(f"A's exhaust: its own area sum takes 12 fins of 1.5 = {(2*pi*56-18)*4.1/100:.1f} cm2; its own strength sum needs six legs 8 wide = {(2*pi*56-9-48)*4.1/100:.1f} cm2 (to keep 13.8)")

print('\n== 3b LIT EDGE: width as the cook sees it at 50 deg')
for k, (dr, dz) in dict(A=(2.4,2.4), B=(1.6,1.75), C=(2.35,2.35), D=(0,1.2), E=(2.5,2.5)).items(): print(f"{k}: {dz*cos_(50)+dr*sin_(50):.1f} mm{' (front half only)' if k=='A' else ''}{' (upright strip on the side, no 45 deg edge)' if k=='D' else ''}")

print('\n== 3c HEIGHT above the rim of each pan (10 / 11 / 12 / 12.5 in)')
for k, st in dict(A=(0,0,0,0), B=(2,0,-2,-4), C=(0,0,0,0), D=(0,-1.2,-2.4,-3.6), E=(4,2,0,-2)).items(): print(f"{k}: " + ' / '.join(f"{C[k]['top']-C[k]['seat']+x:.1f}" for x in st))

print('\n== 4 GLASS YOU CAN SEE THROUGH from straight above (between the cap or drum and the rim)')
for k, c in C.items():
    rc = max(r for r, z in c['cap']); g = c['glass_vis']
    rtop = min(r for r, z in c['rim'])
    print(f"{k}: clear ring r {rc:.0f} to {min(g, rtop if k=='E' else g):.0f} = {pi*(g**2-rc**2)/100:.0f} cm2; black rim {164.5-g:.0f} wide")

print('\n== 5 STANDING UPSIDE DOWN ON ITS HEAD: push down at the rim edge that tips it')
M = dict(A=1100, B=1102, C=1312, D=1273, E=1233)
for k, c in C.items():
    foot = max(r for p in (c['topcap'], c.get('light') or []) for r, z in p if z > c['top']-0.35)
    print(f"{k}: foot dia {2*foot:.0f}, mass {M[k]} g: {M[k]*9.81e-3*foot/(164.5-foot):.1f} N")

print('\n== 6 BUTTON FORCE where the button is a thin nylon skin (A, E); same plate sum as concept A')
def ring(a, b, t, E=1500., F=5.0, nu=0.4, n=4000):
    D = E*t**3/(12*(1-nu**2)); from math import log
    # clamped outside at a, guided boss b: solve slope phi = c1 r + c2/r - F r/(8 pi D)(2 ln r - 1)
    p = lambda r: F*r/(8*pi*D)*(2*log(r)-1)
    import numpy as np
    c1, c2 = np.linalg.solve([[a, 1/a], [b, 1/b]], [p(a), p(b)])
    rs = np.linspace(b, a, n); ph = c1*rs + c2/rs - np.array([p(r) for r in rs])
    return abs(np.trapezoid(ph, rs))
for name, a, b, t in (('A as costed, dia 28, boss 10, 0.6', 14, 5, .6), ('A thinnest, dia 28, boss 8, 0.5', 14, 4, .5), ('E as drawn, dia 24 to 26, thinnest 0.8 at the edge, boss 4.4', 12.8, 2.2, .8), ('E if thinned to 0.6', 12.8, 2.2, .6)):
    f = 5/ring(a, b, t)*0.25
    print(f'{name}: {f:.1f} N to move 0.25, with the switch about {f+2.5:.0f} N (ruling 10.56: 2.5 to 4 N; 12 N was refused)')

print('\n== 7 COUNT the numbered rows of each part table')
for k in 'ABCDE':
    n = 0; pcs = 0; t = open(os.path.join(HERE, f'concept_{k}.md')).read()
    for l in t.splitlines():
        m = re.match(r'\| (\d+) \| ([^|]*)\|([^|]*)\|([^|]*)\|', l)
        if m and int(m[1]) == n+1:
            n += 1; q = [x.strip() for x in (m[2], m[3], m[4])]
            pc_ = next((int(x) for x in q[1:] if re.fullmatch(r'\d+', x)), None); pcs += pc_
    print(f'{k}: {n} kinds, {pcs} pieces')
