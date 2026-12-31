#!/usr/bin/env python3
"""Concept E: every number that decides the design, worked out from the geometry in concept_E_section.py.
Run: python3 concept_E_checks.py.  Units mm, cm2, g, N, W.  'est' = my estimate, not a measured or quoted value."""
import math
from concept_E_section import *
pi = math.pi
def rev_vol(poly):                       # volume of a closed r-z polygon turned round the axis, cm3 (Pappus)
    A = Cx = 0
    for (r1, z1), (r2, z2) in zip(poly, poly[1:]+poly[:1]):
        k = r1*z2 - r2*z1; A += k; Cx += (r1+r2)*k
    return abs(2*pi*Cx/6)/1000
print('1 GLASS'); h = top(R_HOLE)-top(R_EDGE); full = RO-math.sqrt(RO**2-R_EDGE**2)
A = 2*pi*RO*h/100; m_gl = A*TG/10*2.5
print('  cap height over %.0f mm: %.1f; hole share of width %.2f (rule 1/3); outer area %.0f cm2; mass %.0f g (3.2 mm: %.0f)' % (2*R_EDGE, full, 2*R_HOLE/(2*R_EDGE), A, m_gl, m_gl*.8))
print('  slope at r 37 / 46 / 76: %s deg (r4 at 46: 15.5)' % [round(math.degrees(math.asin(r/RO)), 1) for r in (37, 46, 76)])
print('2 HEIGHT'); [print('  head top above a %s pan rim: %.1f' % (n, HD_T-z)) for n, r, z in SEATS]
print('  grease plate above a 12 in pan rim: %.1f (r4 30); above a 50 mm deep pan floor: %.1f (r4 80)' % (PL_B-ZS, PL_B-ZS+50))
print('3 AIR PATH, cm2')
gapv = DR_FOOT - top(DR_R); print('  fresh-air gap at the drum foot: %.1f mm vertical, %.1f cm2 (keep 19.5)' % (gapv, 2*pi*DR_R*gapv*math.cos(math.asin(DR_R/RO))/100))
hh = FL_B-(top(37)+2); g_ = (2*pi*37*hh - 6*5.5*hh)/100; print('  under the floor over the grommet, 6 feet of 5.5: %.1f mm, %.1f (keep 17.7)' % (hh, g_))
print('  down the hole, r %.1f to %.1f: %.1f (keep 12.4)' % (CH_RO, R_WEB, pi*(R_WEB**2-CH_RO**2)/100))
sl = (und(36)-2) - slot_floor(36); sl2 = (und(43)-2)-slot_floor(43)
print('  slot at the grommet: r 36 %.1f mm %.1f; at the posts r 43, 6 of 5.5: %.1f mm %.1f (r4 17.2)' % (sl, 2*pi*36*sl/100, sl2, (2*pi*43-33)*sl2/100))
print('  nozzle r 75, 12 ribs of 1.5: %.2f (r4 9.25)' % ((2*pi*75-18)*NOZ/100))
gross = pi*(50**2-38**2)/100; frac = pi/(2*math.sqrt(3))*(1/1.5)**2
print('  grease plate r 38 to 50, 1.0 holes at 1.5 pitch: gross %.1f, open %.1f %%, %.1f cm2, %d holes (keep 12.9)' % (gross, 100*frac, gross*frac, gross*frac/(pi*.05**2)))
pit = PITCH; fa = pi*6.9**2*2*(PACK_T-PACK_B)/pit
print('  filter cloth, %.0f deep, %.0f pitch: %.0f cm2 (r4 881); speed at 4 L/s %.1f cm/s; carbon at 133 to 300 g/m2: %.0f to %.0f g' % (PACK_T-PACK_B, pit, fa, 4000/fa, fa/1e4*133, fa/1e4*300))
print('  chimney bore %.1f, less 2 pinch tabs and finger guard (6 spokes, 1 ring of 1.2) %.1f; wheel eye net of hub %.1f (keep 14.2)' % (pi*CH_RI**2/100, pi*CH_RI**2/100-2*3*8/100-(6*1.2*26+2*pi*13*1.2)/100, pi*(CH_RI**2-14.6**2)/100))
v = SEAM_T-SEAM_B; n = v*math.cos(math.radians(30)); s_ = 2*pi*DR_R*n/100
print('  exhaust slot %.1f vertical, %.2f square to the flow: %.1f gross, net of 18 vanes 1.2 + 6 of 5.0: %.1f (keep 13.8)' % (v, n, s_, s_*(1-(18*1.2+6*5)/(2*pi*DR_R))))
print('  exhaust slot is %.1f above the fresh-air gap (r4 19)' % (SEAM_B-DR_FOOT))
print('4 GRIP: gap %.1f under the head (r4 9.8), overhang %.1f (r4 4.8), neck dia %.0f, head dia %.0f' % (HD_B-ROOF_T, HD_R-NK_RO, 2*NK_RO, 2*HD_R))
print('5 CLAMP and LOCK')
for sq in (0.2, 0.4, 0.7):
    Sh = 5.5*7.5/(2*13*2); Ec = 1.7*(1+2*Sh**2); F = Ec*sq/4*6*5.5*7.5
    print('  squeeze %.1f of the two 2 mm lips, 40 Shore: clamp force %.0f N, twist to close %.1f N m (friction 0.3 at r 29)' % (sq, F, F*.3*.029+F*1.5/60*.03))
F = 5.0/.028/2; print('  5 N m on the closed lock: %.0f N on each of 2 hooks, %.1f MPa on 8 x 2 mm' % (F, F/16))
Mx = 50*(HD_T-2)/1000; fr = Mx/(3*.0405); print('  50 N sideways at the head top: %.2f N m, %.0f N at the worst foot' % (Mx, fr))
print('6 MASS, g (est)')
import concept_E_section as CS; CS.draw(); rim = CS.RIM
m = {'glass': m_gl, 'silicone rim, cored (drawn solid it would be %.0f)' % (rev_vol(rim)*1.15): 210, 'grommet': 10, 'core (PA12, 65 cm3)': 65*1.01, 'grease plate 0.8': (pi*7.37**2-gross*frac)*.08*7.9, 'cartridge': 45,
     'base': 45, 'body': 70, 'wheel': 12, 'motor and screws': 21, 'battery': 45, 'board, sensors': 20, 'light ring, cap, foam': 22}
for k, x in m.items(): print('  %-62s %4.0f' % (k, x))
print('  total %.0f (r4 1456)' % sum(m.values()))
print('7 COUNT')
P_ = [('glass dome', 1, 'made'), ('silicone rim', 1, 'factory stock'), ('hole grommet', 1, 'made'), ('core', 1, 'made'), ('grease plate', 1, 'made'), ('cartridge frame', 1, 'made'), ('filter disc', 1, 'cut'), ('fan base', 1, 'made'),
      ('body', 1, 'made'), ('fan wheel', 1, 'made'), ('motor', 1, 'bought'), ('motor screw', 4, 'fastener'), ('wheel screw', 2, 'fastener'), ('temperature bead', 1, 'bought'), ('thermal cut-off', 1, 'bought'),
      ('battery pack', 1, 'bought'), ('foam pad', 1, 'cut'), ('circuit board', 1, 'made'), ('light ring', 1, 'made'), ('cap with button', 1, 'made')]
print('  kinds %d, pieces %d' % (len(P_), sum(n for _, n, _ in P_)), {w: sum(n for _, n, x in P_ if x == w) for w in ('made', 'factory stock', 'bought', 'cut', 'fastener')})
