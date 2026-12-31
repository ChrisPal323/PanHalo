#!/usr/bin/env python3
"""Concept E: geometry (r, z in mm; z = 0 = outer glass surface at r 46, the project's frame) and the half-section drawing.
Run:  python3 concept_E_section.py   -> concept_E_section.svg"""
import math, os
HERE = os.path.dirname(os.path.abspath(__file__))

# ------------------------------------------------------------------ geometry
RO, TG, R_HOLE, R_EDGE = 216.1, 4.0, 37.0, 132.0          # glass: outer sphere radius, thickness, hole, edge
ZC = -math.sqrt(RO**2 - 46.0**2)
top = lambda r: ZC + math.sqrt(RO**2 - r*r)
und = lambda r: ZC + math.sqrt((RO-TG)**2 - r*r)
ZS = -43.5                                                 # rim of a 12 in pan
SEATS = [('10 in', 128, ZS-4), ('11 in', 139, ZS-2), ('12 in', 149, ZS), ('12.5 in', 158, ZS+2)]
R_WEB = 35.0                                               # grommet bore
CH_RI, CH_RO = 26.0, 27.8                                  # chimney of the core
LIP_R, NOZ = 76.0, 2.0
T_CAP = 1.6
PACK_R, PACK_T, PACK_B, PITCH = 69.0, -17.8, -31.8, 6.0
PL_T, PL_B = -36.8, -37.6                                  # grease plate
SK_RI, SK_RO = 72.2, 73.7
FL_B, FL_T = 13.0, 15.0                                    # base floor
DR_R, DR_FOOT = 61.5, 1.4
SEAM_B, SEAM_T = 21.3, 26.1
ROOF_B, ROOF_T = 27.9, 29.8
NK_RI, NK_RO = 24.0, 26.5
HD_B, HD_R, HD_T = 43.0, 40.0, 63.0
MOT_R, MOT_B, MOT_T = 13.0, 17.6, 31.1


def slot_floor(r):
    """top face of the core's cap: flat to r 35, then sloping, closing to the 2.0 mm nozzle at r 74-76"""
    if r <= 35: return -10.6
    ln = -10.6 - 0.118*(r-35)
    lim = und(r) - NOZ*1.08
    if r < 66: return ln
    t = min(1, (r-66)/8.0); s = t*t*(3-2*t)
    return ln*(1-s) + lim*s


# ------------------------------------------------------------------ drawing
S = 5.0; X0, Z0 = 240, 420                                  # px per mm, axis x, z=0 y
W, H = 1400, 1000
P = lambda r, z: (X0 + r*S, Z0 - z*S)
out = []
def poly(pts, fill, stroke='#222', sw=0.8, extra=''):
    d = 'M' + ' L'.join('%.1f %.1f' % P(*p) for p in pts) + ' Z'
    out.append('<path d="%s" fill="%s" stroke="%s" stroke-width="%s" %s/>' % (d, fill, stroke, sw, extra))
def line(pts, stroke, sw=1.0, extra=''):
    d = 'M' + ' L'.join('%.1f %.1f' % P(*p) for p in pts)
    out.append('<path d="%s" fill="none" stroke="%s" stroke-width="%s" %s/>' % (d, stroke, sw, extra))
def curve(pts, stroke, sw, extra=''):
    q = [P(*p) for p in pts]; q = [q[0]] + q + [q[-1]]
    d = 'M%.1f %.1f' % q[1]
    for i in range(1, len(q)-2):
        a, b, c, e = q[i-1], q[i], q[i+1], q[i+2]
        d += ' C%.1f %.1f %.1f %.1f %.1f %.1f' % (b[0]+(c[0]-a[0])/6, b[1]+(c[1]-a[1])/6, c[0]-(e[0]-b[0])/6, c[1]-(e[1]-b[1])/6, c[0], c[1])
    out.append('<path d="%s" fill="none" stroke="%s" stroke-width="%s" %s/>' % (d, stroke, sw, extra))
def text(x, y, s, size=13, anchor='start', fill='#111', weight='normal'):
    out.append('<text x="%.1f" y="%.1f" font-size="%s" text-anchor="%s" fill="%s" font-weight="%s">%s</text>' % (x, y, size, anchor, fill, weight, s))
def label(x, y, lines, target, anchor='start', side=None):
    """text block at px (x,y) with a leader to (r,z)"""
    for i, l in enumerate(lines):
        text(x, y + 15*i, l, 13 if i == 0 else 11.5, anchor, '#111' if i == 0 else '#555', 'bold' if i == 0 else 'normal')
    tx, ty = P(*target)
    lx = x - 4 if anchor == 'start' else x + 4
    ly = y - 4
    if side == 'top': lx, ly = x + 10, y - 14
    if side == 'bottom': lx, ly = x + 10, y + 15*(len(lines)-1) + 5
    out.append('<path d="M%.1f %.1f L%.1f %.1f" stroke="#666" stroke-width="0.8" fill="none"/><circle cx="%.1f" cy="%.1f" r="2.2" fill="#444"/>' % (lx, ly, tx, ty, tx, ty))
rng = lambda a, b, n: [a + (b-a)*i/n for i in range(n+1)]

GL, SI, CO, ST, FI, BA, BO, WH, MO, PC, PK, LT, CP = '#bfe3ea', '#6d6f78', '#d9b27a', '#8f9aa5', '#e9e3b4', '#7f8fa8', '#4e5a6e', '#c9cdd6', '#9a6f4e', '#2f8f5b', '#b9a7d6', '#ffd257', '#39424f'


def draw():
    # pan (12 in) and hob side
    zf = ZS - 50.0
    poly([(0, zf), (120, zf), (147.5, ZS), (150.5, ZS), (123, zf-3), (0, zf-3)], '#d8d8d8', '#999')
    # glass
    poly([(r, top(r)) for r in rng(R_HOLE, R_EDGE, 50)] + [(r, und(r)) for r in rng(R_EDGE-2.8, R_HOLE, 50)], GL)
    # rim
    global RIM
    rim = RIM = [(119.5, ZS-7), (119.5, und(119.5))] + [(r, und(r)) for r in rng(119.5, R_EDGE-2.8, 8)] + [(R_EDGE, top(R_EDGE))] + \
          [(r, top(r)) for r in rng(R_EDGE, 126, 6)] + [(126.5, top(126)+1.8), (134, ZS+7.7), (150, ZS+5.9), (162, ZS+4.9), (165, ZS+3.5), (165, ZS+2)] + \
          [(154.5, ZS+2), (153.5, ZS), (144.5, ZS), (143.5, ZS-2), (134, ZS-2), (133, ZS-4), (122.8, ZS-4), (122.0, ZS-7)]
    poly(rim, SI)
    # hole grommet
    g = [(43.5, top(43.5)), (43.5, top(43.5)+1.4), (42.5, top(43)+2)] + [(r, top(r)+2) for r in rng(42.5, 36, 5)] + [(R_WEB, top(36)+1.2), (R_WEB, und(36)-1.2)] + \
        [(r, und(r)-2) for r in rng(36, 42.5, 5)] + [(43.5, und(43)-1.4), (43.5, und(43.5))] + [(r, und(r)) for r in rng(43.5, 37, 5)] + [(37, und(37)), (37, top(37))] + [(r, top(r)) for r in rng(37, 43.5, 5)]
    poly(g, '#55575f')
    # core: chimney + cap + lip + skirt + hooks
    core = [(CH_RI, 15.6), (CH_RI, slot_floor(20)-T_CAP)] + [(r, slot_floor(r)-T_CAP) for r in rng(CH_RI, 69, 16)] + \
           [(69, PACK_T+0.7), (SK_RI, PACK_T+0.7), (SK_RI, PL_B-1.4), (71.0, PL_B-1.4), (71.0, PL_B-2.6), (SK_RO, PL_B-2.6), (SK_RO, slot_floor(74)-1.6), (LIP_R, slot_floor(76)-1.0), (LIP_R, slot_floor(76))] + \
           [(r, slot_floor(r)) for r in rng(LIP_R, CH_RO, 44)] + [(CH_RO, 12.0), (30.2, 12.0), (30.2, 14.0), (CH_RO, 14.6), (CH_RO, 15.6)]
    poly(core, CO)
    # post (behind the cut) and nozzle rib
    poly([(38, und(38)-2), (43, und(43)-2), (43, slot_floor(43)), (38, slot_floor(38))], CO, '#777', 0.7, 'fill-opacity="0.45" stroke-dasharray="3 2"')
    # cartridge
    poly([(PACK_R, PACK_T+0.4), (71.9, PACK_T+0.4), (71.9, PL_T), (PACK_R, PL_T), (PACK_R, PACK_B-1), (67.5, PACK_B-1), (67.5, PACK_B), (PACK_R, PACK_B)], '#c77f7f')
    n = round(2*PACK_R/PITCH/2); pts = []
    poly([(0, PACK_T), (PACK_R, PACK_T), (PACK_R, PACK_B), (0, PACK_B)], '#f6f3da', '#aaa', 0.5)
    for i in range(n*2+1):
        r = PACK_R*i/(2*n); pts.append((r, PACK_T-0.5 if i % 2 else PACK_B+0.5))
    line(pts, '#3a3a2a', 2.2)
    # grease plate
    poly([(0, PL_T), (37.5, PL_T), (37.5, PL_B), (0, PL_B)], ST); poly([(50, PL_T), (73.7-1.7, PL_T), (72.0, PL_B), (50, PL_B)], ST)
    for i in range(8):
        a = 37.5 + 12.5*i/8; poly([(a+0.95, PL_T), (a+1.56, PL_T), (a+1.56, PL_B), (a+0.95, PL_B)], ST, '#222', 0.4)
    # base: floor, collar, feet, skirt, seam floor
    base = [(28.2, 11.4), (32.6, 11.4), (33.4, FL_B), (56.5, FL_B), (59.4, 10.0), (59.4, DR_FOOT), (DR_R-0.6, DR_FOOT), (DR_R, DR_FOOT+0.8), (DR_R, SEAM_B-0.5), (DR_R-0.6, SEAM_B),
            (50.4, FL_T), (33, FL_T), (32.4, 15.6), (28.2, 15.6), (28.2, 14.6), (30.6, 14.1), (30.6, 11.9), (28.2, 11.9)]
    poly(base, BA)
    poly([(38, top(38)+2), (43, top(43)+2), (43, FL_B), (38, FL_B)], BA, '#555', 0.7, 'fill-opacity="0.45" stroke-dasharray="3 2"')
    # vane across the seam (behind the cut)
    poly([(54.5, FL_T+2.4), (DR_R-1.2, SEAM_B-0.1), (DR_R-1.2, SEAM_T), (54.5, 26.4)], BA, '#555', 0.7, 'fill-opacity="0.45" stroke-dasharray="3 2"')
    # body: roof, neck, head cup in one
    body = [(0, MOT_T), (17, MOT_T), (17, 29.6), (22, ROOF_B), (52, ROOF_B), (56, SEAM_T), (DR_R, SEAM_T), (DR_R, 27.3)] + \
           [(DR_R-2.5+2.5*math.cos(a), 27.3+2.5*math.sin(a)) for a in rng(0, math.pi/2, 6)] + \
           [(NK_RO+4, ROOF_T)] + [(NK_RO+4-4*math.sin(a), ROOF_T+4-4*math.cos(a)) for a in rng(0, math.pi/2, 6)] + \
           [(NK_RO+2.5-2.5*math.cos(a), HD_B-2.5+2.5*math.sin(a)) for a in rng(0, math.pi/2, 6)] + \
           [(HD_R-2, HD_B), (HD_R, HD_B+2), (HD_R, 59.1), (38.2, 59.1), (38.2, 44.5), (12, 44.5), (12, HD_B), (NK_RI, HD_B), (NK_RI, 33.1), (0, 33.1)]
    poly(body, BO)
    # wheel
    poly([(0, 15.9), (14.6, 15.9), (15.2, 24.6), (18, 25.9), (40, 25.9), (40, 26.9), (14.0, 26.9), (13.4, 17.6), (0, 17.6)], WH)
    poly([(27.3, 16.6), (30, 16.4), (40, 16.4), (40, 17.4), (30.4, 17.4), (28.2, 17.6)], WH)
    poly([(24.5, 17.5), (40, 17.4), (40, 25.9), (21, 25.9)], WH, '#888', 0.6, 'fill-opacity="0.45" stroke-dasharray="3 2"')
    # motor
    poly([(0, MOT_B), (MOT_R, MOT_B), (MOT_R, 28.6), (9, 29.0), (9, MOT_T), (0, MOT_T)], MO)
    # screws (hidden)
    poly([(7.2, 34.7), (10.8, 34.7), (10.8, 33.1), (9.9, 33.1), (9.9, 28.6), (8.1, 28.6), (8.1, 33.1), (7.2, 33.1)], '#e8e8e8', '#222', 0.6)
    poly([(4.2, 14.6), (7.8, 14.6), (7.8, 15.9), (6.9, 15.9), (6.9, 20), (5.1, 20), (5.1, 15.9), (4.2, 15.9)], '#e8e8e8', '#222', 0.6)
    # fire sensors in the exhaust
    poly([(45, 26.4), (49, 26.4), (49, ROOF_B), (45, ROOF_B)], '#e0482f')
    up = lambda pts: [(r, z+1.5) for r, z in pts]          # 2.0 mm foil-faced foam lifts pack and board
    # head: foam, pack, board, switch, light ring, cap
    poly([(12, 44.5), (34.5, 44.5), (34.5, 46.5), (12, 46.5)], '#444')
    poly(up([(0, 45), (34.5, 45), (34.5, 56), (0, 56)]), PK)
    line(up([(0, 50.5), (34.5, 50.5)]), '#7a64a8', 1)
    poly(up([(0, 57.7), (37.2, 57.7), (37.2, 58.7), (0, 58.7)]), PC)
    poly(up([(0, 58.7), (2.2, 58.7), (2.2, 59.6), (0, 59.6)]), '#222')
    poly(up([(33.4, 58.7), (35.2, 58.7), (35.2, 59.7), (33.4, 59.7)]), '#fff3b0')
    poly(up([(37.2, 57.6), (HD_R, 57.6), (HD_R, 59.0), (37.5, 61.5), (35.8, 61.5), (35.8, 60.0), (37.2, 58.9)]), LT)
    poly(up([(0, 60.9), (12, 60.9), (12.8, 61.5), (35.8, 61.5), (35.8, 60.0), (14, 60.0), (13.2, 60.2), (0, 59.7)]), CP)
    # pinch tabs of the lock (one of two), inside the chimney
    poly(up([(CH_RI, -1.0), (23.0, -2.5), (23.0, -9.0), (CH_RI, -9.0)]), '#b98a45')
    poly([(CH_RI-0.05, 7.6), (CH_RO+0.05, 7.6), (CH_RO+0.05, 9.6), (CH_RI-0.05, 9.6)], '#ffffff', '#1266c9', 0.8)
    # finger guard: ring and spokes moulded into the chimney
    poly([(12.4, 4.0), (13.6, 4.0), (13.6, 7.0), (12.4, 7.0)], CO)
    poly([(13.6, 4.0), (CH_RI, 4.0), (CH_RI, 7.0), (13.6, 7.0)], CO, '#777', 0.7, 'fill-opacity="0.35" stroke-dasharray="3 2"')
    # air paths
    F = 'marker-end="url(#ab)"'; E_ = 'marker-end="url(#ar)"'
    curve([(82, 1.5), (72, -1.2), (62, -1.6), (55, 5.6), (47, 8.4), (38, 8.6), (32.6, 5.5), (31.3, 0), (31.8, -5), (36, -7.9), (48, -9.9), (60, -12.2), (68, -13.8)], '#1266c9', 2.4, F)
    curve([(r, und(r)-g) for r, g in [(77, 1.2), (88, 2.0), (100, 2.8), (111, 4.0)]], '#1266c9', 2.4, F)
    curve([(116, ZS+1), (114, ZS-10), (102, ZS-20), (80, ZS-23), (62, ZS-18), (50, ZS-9), (45, PL_B-2.5)], '#7a8b2a', 2.4, 'marker-end="url(#ag)" stroke-dasharray="7 4"')
    curve([(44, PL_T+1.2), (36, PL_T+2.4), (31, -30), (26.5, -18), (21, -11), (19.5, 0), (20.5, 12), (25, 20), (34, 21.6), (46, 21.4), (54, 21.2), (60, 23.4), (72, 30.4)], '#c8501e', 2.4, E_)
    # axis
    line([(0, 66), (0, zf-6)], '#999', 0.8, 'stroke-dasharray="10 3 2 3"')

    # labels, head
    lx = X0 + 240
    label(lx, 62, ['Top cap and button in one part', 'the button is a thin, slightly recessed disc'], (30, 62.3))
    label(lx, 104, ['Light ring', 'glowing chamfer round the head'], (38.9, 60.5))
    label(lx, 146, ['Body: roof, neck and head cup in one part', 'no seam and no screw to be seen'], (39.3, 57))
    label(lx, 188, ['Battery (2 thin cells), 1.7 mm free above it', 'one circuit board above; USB-C socket at the back, out of this cut'], (33, 52))
    # labels, right column
    cx = X0 + 560
    label(cx, 226, ['Fire sensors (bead and cut-off) in the exhaust'], (48.5, 27.2))
    label(cx, 262, ['Exhaust: one 360 degree slot with 24 fine vanes', '4.8 mm high, aimed 30 degrees up, 13.9 cm2 net'], (61.3, 24.5))
    label(cx, 312, ['Fan base: floor, feet and vanes in one part', 'snaps into the body; the user never opens it'], (61.2, 12))
    label(cx, 362, ['Fresh air goes in: 5.4 mm gap, 19.9 cm2'], (66, -2.2))
    label(cx, 400, ['Hole grommet, silicone U-ring', 'fan feet press from above, core posts from below'], (43.0, 1.0))
    label(cx, 460, ['Glass: pan-lid dome with one 74 mm hole', '4.0 thick, 264 across, 45 high'], (90, top(90)))
    label(X0+800, 560, ['Silicone rim, four steps', 'for 10, 11, 12, 12.5 in pans;', 'each step hangs into the pan'], (156, ZS+4.2))
    # labels, left column
    rx = X0 - 22
    label(rx, 268, ['Motor', '4 hidden screws up'], (4, 24), 'end')
    label(rx, 312, ['Fan wheel', '2 hidden screws'], (9, 16.7), 'end')
    label(rx, 351, ['Cooling holes, 28 of 2 mm', 'room air into the exhaust'], (25.8, 8.6), 'end')
    label(rx, 391, ['Finger guard'], (12.8, 5.4), 'end')
    label(rx, 432, ['Lock: two pinch tabs', 'inside the chimney, only', 'reachable with the', 'filter taken out'], (23.6, -6), 'end')
    label(rx, 545, ['Filter cartridge', 'one pleated cloth with', 'the carbon inside it'], (5, -26), 'end')
    label(rx, 640, ['Grease plate', 'flat stainless disc,', 'holes only at r 38-50'], (3, PL_B+0.4), 'end')
    label(X0+250, 818, ['Core: air cap, nozzle, chimney, filter housing', 'one part; replaces hub, nut, cap and nozzle ring'], (73.0, PL_T+3), side='top')
    ya, yb = P(12, PL_B)[1], P(12, zf)[1]; xx = P(12, 0)[0]
    out.append('<path d="M%.1f %.1f L%.1f %.1f" stroke="#333" marker-start="url(#d)" marker-end="url(#d)"/>' % (xx, ya, xx, yb))
    text(xx+8, 860, '%.0f mm over the pan floor (r4: 80)' % (PL_B-zf), 12, fill='#333')
    # dims
    def vdim(x, za, zb, s, r_from=None, fill='#333'):
        ya, yb = P(0, za)[1], P(0, zb)[1]
        out.append('<path d="M%.1f %.1f L%.1f %.1f" stroke="%s" stroke-width="1" marker-start="url(#d)" marker-end="url(#d)"/>' % (x, ya, x, yb, fill))
        out.append('<text x="%.1f" y="%.1f" font-size="12.5" fill="%s" text-anchor="middle" transform="rotate(-90 %.1f %.1f)">%s</text>' % (x-6, (ya+yb)/2, fill, x-6, (ya+yb)/2, s))
    x = W - 45
    line([(135, HD_T), ((x-X0)/S+2, HD_T)], '#bbb', 0.6)
    line([(151, ZS), ((x-X0)/S+2, ZS)], '#bbb', 0.6)
    vdim(x, HD_T, ZS, '%.1f mm above a 12 in pan (r4: 127.6; limit 133)' % (HD_T-ZS))
    # legend
    y = 958
    for i, (c, s) in enumerate([('#1266c9', 'fresh air'), ('#7a8b2a', 'mixed air and smoke over the food'), ('#c8501e', 'smoke through the filter and out')]):
        xx = X0 + [0, 130, 390][i]
        out.append('<path d="M%d %d L%d %d" stroke="%s" stroke-width="2.6"/>' % (xx, y-4, xx+28, y-4, c)); text(xx+34, y, s, 12)
    out.append('<path d="M%d %d L%d %d M%d %d L%d %d M%d %d L%d %d" stroke="#333" stroke-width="1.4"/>' % (1000, y-4, 1250, y-4, 1000, y-9, 1000, y+1, 1250, y-9, 1250, y+1)); text(1125, y+14, '50 mm', 12, 'middle')
    text(60, 34, 'Concept E, "the plug lid": half section through the axis, to scale (5 px = 1 mm), on a 12 in pan', 16, weight='bold')
    text(60, 988, 'z = 0 is the outer glass surface at r 46 (project frame). Dashed edges: feet, posts, vanes and blades that stand behind the cut.', 11.5, fill='#555')
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" font-family="DejaVu Sans, Arial, sans-serif">' % (W, H, W, H),
           '<defs>' + ''.join('<marker id="%s" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="%s"/></marker>' % (i, c) for i, c in [('ab', '#1266c9'), ('ar', '#c8501e'), ('ag', '#7a8b2a')]) +
           '<marker id="d" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M1 5 L9 1 M1 5 L9 9 M5 0 L5 10" stroke="#333" fill="none"/></marker></defs>',
           '<rect width="%d" height="%d" fill="white"/>' % (W, H)] + out + ['</svg>']
    open(os.path.join(HERE, 'concept_E_section.svg'), 'w').write('\n'.join(svg))


if __name__ == '__main__':
    draw()
