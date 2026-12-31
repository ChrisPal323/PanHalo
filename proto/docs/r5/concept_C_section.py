"""Draws concept_C_section.svg from concept_C_geom.py (half section through the axis, to scale)."""
import math
import numpy as np
import concept_C_geom as G

S, X0, Z0 = 6.0, 560.0, 440.0                 # px per mm, axis x, z = 0 line
W, H = 1700, 1080
X = lambda r: X0 + S * r
Y = lambda z: Z0 - S * z
out = []
FONT = "font-family='Helvetica,Arial,sans-serif'"


def path(poly):
    d = ''
    for g in getattr(poly, 'geoms', [poly]):
        for ring in [g.exterior] + list(g.interiors):
            d += 'M' + 'L'.join(f'{X(a):.1f},{Y(b):.1f}' for a, b in ring.coords) + 'Z'
    return d


def text(x, y, t, size=15, anchor='start', col='#1b1f24', w='normal'):
    t = t.replace('&', '&amp;').replace('<', '&lt;')
    out.append(f"<text x='{x:.1f}' y='{y:.1f}' {FONT} font-size='{size}' text-anchor='{anchor}' fill='{col}' font-weight='{w}'>{t}</text>")


COL = dict(glass='#bfe3ee', gasket='#8c6bb1', rim='#8c6bb1', base='#3f4954', body='#3f4954', cap='#5d6b78', wheel='#7b8894', motor='#c98b2b',
           basket='#9aa3ab', mesh='#5b636a', frame='#6f8f5a', pleats='#dfe8cf', carbon='#2b2b2b', pack='#e0a73a', foam='#d9c7ea', board='#2f8f5b',
           disc='#b4bcc4', button='#f6f1dc')
COL.update({'ring seal': '#8c6bb1', 'light ring': '#f6f1dc', 'gap pad': '#d58fb0'})
LIGHT = {'grille': '#8792a0', 'gusset': '#c3cad1', 'vane': '#aab3bc', 'post': '#c3cad1', 'blade': '#cdd4da', 'thread': '#20262c', 'nozzle rib': '#aab3bc', 'spoke': '#b5c8a6', 'arm': '#efe7c4'}
out.append(f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {W} {H}' width='{W}' height='{H}'>")
out.append("<defs>" + ''.join(f"<marker id='{i}' viewBox='0 0 10 10' refX='7' refY='5' markerWidth='6' markerHeight='6' orient='auto-start-reverse'><path d='M0,0L10,5L0,10Z' fill='{c}'/></marker>"
                               for i, c in (('b', '#1f6fd0'), ('o', '#d9541e'), ('k', '#444'))) + "</defs>")
out.append(f"<rect width='{W}' height='{H}' fill='#ffffff'/>")
text(30, 44, 'Concept C: half section through the axis, to scale (1 mm = 6 px)', 24, w='bold')
text(30, 70, 'z = 0 is the glass top at the hole. Pan rim plane is z = -73. Light grey shapes are ribs and vanes seen behind the cut.', 15, col='#555')
for n, p in G.light.items():
    out.append(f"<path d='{path(p)}' fill='{LIGHT[n]}' stroke='#7a838c' stroke-width='0.5'/>")
for n, p in G.parts.items():
    out.append(f"<path d='{path(p)}' fill='{COL[n]}' stroke='#14181c' stroke-width='0.7' fill-rule='evenodd'/>")
b = 3.1                                            # bead in the exhaust, under the skin
out.append(f"<circle cx='{X(46.5):.1f}' cy='{Y(23.2):.1f}' r='{S*1.1:.1f}' fill='#e0232e' stroke='#14181c' stroke-width='0.7'/>")
for i in range(0, 34):                             # pleats
    r = 2 * i + 1
    out.append(f"<path d='M{X(r)},{Y(-30.8)}L{X(r+1)},{Y(-21.5)}L{X(min(r+2,68.8))},{Y(-30.8)}' fill='none' stroke='#9fb188' stroke-width='0.8'/>")
out.append(f"<line x1='{X0}' y1='{Y(58.5)}' x2='{X0}' y2='{Y(-79)}' stroke='#888' stroke-dasharray='14 4 3 4' stroke-width='1'/>")
# pan
out.append(f"<path d='M{X(149.2)},{Y(-73.2)}L{X(149.2)},{Y(-86)}M{X(152.2)},{Y(-73.2)}L{X(152.2)},{Y(-86)}M{X(149.2)},{Y(-73.2)}L{X(152.2)},{Y(-73.2)}' stroke='#777' stroke-width='1.4' fill='none'/>")


def flow(pts, c, m, w=2.6, dash=''):
    # Catmull-Rom to bezier
    q = [pts[0]] + list(pts) + [pts[-1]]
    d = f'M{X(q[1][0]):.1f},{Y(q[1][1]):.1f}'
    for i in range(1, len(q) - 2):
        a, p, n, e = map(np.array, (q[i - 1], q[i], q[i + 1], q[i + 2]))
        c1, c2 = p + (n - a) / 6, n - (e - p) / 6
        d += f'C{X(c1[0]):.1f},{Y(c1[1]):.1f} {X(c2[0]):.1f},{Y(c2[1]):.1f} {X(n[0]):.1f},{Y(n[1]):.1f}'
    out.append(f"<path d='{d}' fill='none' stroke='{c}' stroke-width='{w}' marker-end='url(#{m})' {dash}/>")


BL, OR = '#1f6fd0', '#d9541e'
gi = lambda r, off=-5.0: G.sph(r, off)
flow([(74, -1.5), (66, -.6), (58, 4.6), (48, 7.2), (41.5, 5.0), (40, -2), (40.4, -8.5), (46, -11.3), (58, -11.9), (69, -14.3), (75.3, -15.75), (84, gi(84, -4.6)), (100, gi(100)), (116, gi(116))], BL, 'b')
flow([(118, -52), (100, -62), (74, -56), (54, -47), (46.5, -40.2), (38, -36.8), (30, -34.5)], OR, 'o')
for r in (12, 26, 44, 58):
    flow([(r, -35.2), (r, -32.9)], OR, 'o', 2)
flow([(56, -20.2), (46, -18.9), (37, -17.8), (28, -16.4)], OR, 'o', 2)
flow([(20, -12.5), (20, 4.5)], '#ff9a6b', 'o', 2.2)
flow([(20, 8), (22, 12), (26, 17.0), (34, 19.6), (44, 19.6), (55, 17.8), (63, 22.2), (72, 27.4)], OR, 'o')


def lab(num, name, r, z, tx, ty, anchor='start', sub=None):
    x, y = X(r), Y(z)
    ex = tx - 6 if anchor == 'start' else tx + 6
    out.append(f"<path d='M{x:.1f},{y:.1f}L{ex:.1f},{ty-5:.1f}' stroke='#30363c' stroke-width='0.9' fill='none'/><circle cx='{x:.1f}' cy='{y:.1f}' r='2.6' fill='#fff' stroke='#30363c'/>")
    text(tx, ty, f'{num}  {name}' if anchor == 'start' else f'{name}  {num}', 15, anchor, w='bold')
    if sub:
        text(tx, ty + 17, sub, 13, anchor, '#555')


zt = G.Z_TOP
R = 1020
lab(24, 'Top disc, aluminium', 30, zt - .6, R, 112, sub='cools the board, no screws')
lab(22, 'Light ring with button, one part', 40, zt - 1.7, R, 158, sub='lit edge at the head rim; button in the centre')
lab(21, 'The one board', 36.5, G.Z_BOARD + .5, R, 204, sub='on the cool side of the battery')
lab(12, 'Body: drum top, neck and head in one', 40.6, 44, R, 250, sub='finger gap 12 mm, overhang 14 mm')
lab(18, 'Temperature bead', 46.5, 23.2, R, 296, sub='stops the fan in a pan fire')
lab('', 'Exhaust slot, 30 degrees up, 24 vanes', 57.5, 18.3, R, 342, sub='13.8 cm2')
lab(4, 'Base: drum, grille, foot and ring in one', 60.8, 10, R, 388, sub='5 mm above the glass: fresh air goes in here')
lab(3, 'Hole gasket (U strip)', 53.0, -1.5, R, 434, sub='seals, cushions, centres')
lab(1, 'Glass dome', 104, G.sph(104, -1.5), 1290, 540)
lab(2, 'Silicone rim, 4 ridges', 150, -69.5, 1458, 770, sub='10 to 12.5 in pans')
L = 520
lab(23, 'Gap pad', 24, G.Z_DISC - .3, L, 112, 'end')
lab(19, 'Battery, 8.5 thick', 12, G.Z_PACK + 4, L, 150, 'end')
lab(20, 'Foam: keeps heat off, room to swell', 8, G.Z_FLOOR + .7, L, 188, 'end')
lab(15, 'Motor screws (4), from above', 7.0, 30.0, L, 246, 'end')
lab(14, 'Motor', 6, 22, L, 294, 'end')
lab(13, 'Wheel, straight on the motor', 10, 13.8, L, 348, 'end')
lab(11, 'Carbon plug', 8, -3, L, 440, 'end')
lab(9, 'Cartridge frame', 32.4, -9.5, L, 494, 'end')
lab(10, 'Pleated filter, 878 cm2', 7, -26, L, 570, 'end')
lab(8, 'Mesh disc (flame trap)', 5, -32.2, L, 622, 'end')
lab(7, 'Basket (steel), slots on the cone', 9, -42.4, L, 704, 'end')
# labels under the basket (inside the pan)
lab(5, 'Cap: chimney, slot floor, nozzle, nut', 60, -16.8, 610, 836, sub='screws up into the ring of part 4 and clamps the glass')
lab('', 'Nozzle 2.0 mm, set by 12 ribs on the glass', 75.4, -15.8, 1130, 484)
lab(6, 'Ring seal', 71.4, -28.6, 1030, 694, sub='cartridge and basket, one cord')
lab('', 'Low inlet, 12.9 cm2', 46.8, -40.2, 1010, 836, sub='kept near the centre: proven place')
# dims
xd = 1650
for z in (zt, G.SEAT):
    out.append(f"<line x1='{1330 if z > 0 else X(166):.1f}' y1='{Y(z):.1f}' x2='{xd+8}' y2='{Y(z):.1f}' stroke='#999' stroke-width='0.7' stroke-dasharray='3 3'/>")
out.append(f"<line x1='{xd}' y1='{Y(zt)+2:.1f}' x2='{xd}' y2='{Y(G.SEAT)-2:.1f}' stroke='#444' stroke-width='1.2' marker-start='url(#k)' marker-end='url(#k)'/>")
out.append(f"<text transform='translate({xd-9},{(Y(zt)+Y(G.SEAT))/2:.0f}) rotate(-90)' {FONT} font-size='16' text-anchor='middle' font-weight='bold'>{zt-G.SEAT:.0f} mm above the pan rim (limit 133)</text>")
yb = 925
for r, t, y in ((G.HEAD_R, 'head dia 82', yb), (61.5, 'drum dia 123', yb + 26), (76.0, 'cap dia 152', yb + 52), (164.5, 'lid dia 329', yb + 78)):
    out.append(f"<line x1='{X0}' y1='{y}' x2='{X(r):.1f}' y2='{y}' stroke='#444' stroke-width='1' marker-end='url(#k)'/>")
    text(X(r) + 10, y + 5, t, 15)
# legend
lx, ly = 30, 868
for i, (c, t) in enumerate((('#3f4954', 'black nylon print (4, 5, 12, 13)'), ('#8c6bb1', 'silicone (2, 3, 6)'), ('#9aa3ab', 'metal (7, 8, 24)'), ('#6f8f5a', 'cartridge, changed by hand (9, 10, 11)'), ('#f6f1dc', 'white nylon, lit (22)'))):
    out.append(f"<rect x='{lx}' y='{ly+i*24-12}' width='18' height='14' fill='{c}' stroke='#333' stroke-width='0.6'/>")
    text(lx + 26, ly + i * 24, t, 14)
for i, (c, m, t) in enumerate(((BL, 'b', 'fresh air: in under the drum, washes the glass'), (OR, 'o', 'fume: basket, filter, fan, exhaust slot'))):
    y = ly + 124 + i * 24
    out.append(f"<line x1='{lx}' y1='{y-5}' x2='{lx+34}' y2='{y-5}' stroke='{c}' stroke-width='2.6' marker-end='url(#{m})'/>")
    text(lx + 44, y, t, 14)
text(30, 1062, 'Not in this cut: 16 wheel screws (2), 17 drum screws (3, from below, covered by the glass). Concept drawing, not a released part drawing.', 14, col='#555')
out.append('</svg>')
open(__file__.replace('.py', '.svg'), 'w').write('\n'.join(out))
