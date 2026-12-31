#!/usr/bin/env python3
"""Draws concept_A_section.svg: half section through the axis, to scale, front (button) side. Units mm; r right, z up."""
import os
from math import sqrt, pi, cos, sin, radians, atan2
HERE = os.path.dirname(os.path.abspath(__file__))
S, X0, Z0 = 6.0, 340.0, 62.0                       # px per mm, axis x, z at the picture's top edge line
TOPPX = 92.0
W, H = 1500, 1096
X = lambda r: X0 + S*r
Y = lambda z: TOPPX + S*(Z0 - z)
R, CZ, T = 172.0, -165.735, 3.0
gt = lambda r: CZ + sqrt(R*R - r*r)
gu = lambda r: CZ + sqrt((R-T)**2 - r*r)
o = []
def poly(pts, fill, stroke='#1b1b1b', w=0.8, op=1, extra=''):
    o.append('<polygon points="%s" fill="%s" stroke="%s" stroke-width="%s" opacity="%s" %s/>' % (' '.join(f'{X(r):.1f},{Y(z):.1f}' for r, z in pts), fill, stroke, w, op, extra))
def path(pts, col, w=2.4, mark=None, dash='', smooth=True):
    P = [(X(r), Y(z)) for r, z in pts]
    d = f'M{P[0][0]:.1f},{P[0][1]:.1f} '
    if smooth and len(P) > 2:                        # Catmull-Rom to Bezier
        for i in range(len(P)-1):
            p0, p1, p2, p3 = P[max(i-1, 0)], P[i], P[i+1], P[min(i+2, len(P)-1)]
            d += f'C{p1[0]+(p2[0]-p0[0])/6:.1f},{p1[1]+(p2[1]-p0[1])/6:.1f} {p2[0]-(p3[0]-p1[0])/6:.1f},{p2[1]-(p3[1]-p1[1])/6:.1f} {p2[0]:.1f},{p2[1]:.1f} '
    else:
        d += ' '.join(f'L{x:.1f},{y:.1f}' for x, y in P[1:])
    o.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-dasharray="{dash}"' + (f' marker-end="url(#{mark})"' if mark else '') + '/>')
def text(x, y, s, size=14, anchor='start', col='#1b1b1b', weight='400', bg=False):
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{col}" font-weight="{weight}">{s}</text>')

C = dict(glass='#bfe0ee', rubber='#5b5f66', floor='#3f4650', body='#23272e', wheel='#8d939c', motor='#7a5aa6', top='#f3e3b0', board='#3c8f4f',
         batt='#6f9bd1', cap='#d9793b', filt='#efe3c2', ring='#a89a72', steel='#8fa1ad', tape='#e6b7c6', cut='#c62828')
BL, RD, GR = '#1f78c8', '#c23a22', '#d18a00'

# pan and food, for scale
poly([(149.5, -73), (151.5, -73), (146.8, -94), (145.8, -92.6), (144.8, -94)], '#c9c9c9', '#9a9a9a')
# glass
n = 40
a0, a1 = 46.0, 140.5
rs = [a0+(a1-a0)*i/n for i in range(n+1)]
outer = [(r, gt(r)) for r in rs]
inner = [(r*(R-T)/R, CZ+(gt(r)-CZ)*(R-T)/R) for r in reversed(rs)]
poly(outer+inner, C['glass'], '#3b7c97')
# rim
RIM = [(122,-73),(122,-71.4),(129,-70.8),(132.6,-65.3),(134.4,-63.4),(138.05,-68.25),(140.5,-66.5),(135.6,-59.95),(137.6,-58.5),(143.6,-66.2),(147.5,-68.6),(163.2,-70.4),(164.5,-71.4),(164.5,-76),(163,-76),(163,-73)]
poly(RIM, C['rubber'])
for rf in (132, 143.5, 154.5):
    poly([(rf, -73), (rf+1.4, -73), (rf+1.1, -76), (rf+0.3, -76)], C['rubber'])
# out-of-plane ribs (light)
poly([(47, 10.2), (54, 10.2), (54, gt(54)+1.8), (47, gt(47)+1.8)], '#aab2bd', '#6b7480', .8, 1)
poly([(41.2, -13.4), (52, -14.9), (52, gu(52)-1.7), (47, gu(47)-1.7), (41.2, -10)], '#f0b48f', '#a05a2b', .8, 1)
poly([(72.5, -17.7), (75.45, -16.6), (75.45, gu(75.45)), (72.5, gu(72.5))], '#f0b48f', '#a05a2b', .8, 1)
# grommet
poly([(44, gt(46)+1.8), (53, gt(53)+1.8), (53, gt(53)), (46, gt(46)), (45.2, gu(45.2)), (52.2, gu(52.2)), (51.8, gu(51.8)-1.7), (44, gu(44)-1.7)], C['rubber'])
# fan floor (lower body)
poly([(35.4,-14),(37,-14),(37,-13.5),(38.8,-13.5),(38.8,-10.5),(37,-10.5),(37,10.2),(60,10.2),(60,2.3),(61,0.3),(61.5,0.3),(61.5,18.45),(54.4,14.35),(54.4,11.7),(31,12),(28.6,13.1),(27.1,16),(26,16),(27.3,12.3),(31,10.5),(35.4,10.2)], C['floor'])
poly([(60,11.6),(60,15.9),(55.9,13.5),(55.9,11.6)], '#ffffff', '#3f4650', .8)
for r in [2.6+6.4*i for i in range(6)]:
    poly([(r,8.2),(r+1.2,8.2),(r+1.2,10.2),(r,10.2)], C['floor'], C['floor'])
# fin and snap leg behind
poly([(52.6,25.2),(57.4,25.2),(57.4,20.6),(57.4,16.1),(54.6,14.4),(54.6,10.2),(55.4,9.2),(52.6,9.2)], '#7d8692', '#4b535e', .8, 1)
# body
poly([(0,28.3),(14.2,28.3),(14.2,25.5),(59,25.0),(59,21.54),(61.5,22.98),(61.5,23.6),(60.3,25.9),(57.6,27.0),(25,27.5),(22.7,28.4),(22,30),(22,37.3),(22.9,39.0),(24.5,39.5),(39.7,39.5),(41,40.8),(41,52.6),(39.5,52.6),(39.5,41),(19.2,41),(19.2,39.5),(20.4,38.4),(20.4,28),(16.2,28),(16.2,31.3),(0,31.3)], C['body'])
poly([(9,39.5),(11.5,39.5),(11.5,41),(9,41)], C['body'])
# wheel
poly([(0,13.3),(15.5,13.3),(15.5,23.1),(40,23.1),(40,24.1),(14,24.1),(14,14.8),(0,14.8)], C['wheel'])
poly([(27.2,23.1),(40,23.1),(40,14.6),(30.6,14.6)], '#c9ced6', '#7c838d', .8)
poly([(29.6,13.4),(30.6,13.4),(31.2,13.8),(40,13.6),(40,14.6),(30.8,14.8)], C['wheel'])
# motor
poly([(0,14.8),(13,14.8),(13,28.3),(0,28.3)], C['motor'])
for r in (6.0, 2.5):
    z = (28.6, 31.0) if r == 6.0 else (13.5, 16.3)
    poly([(r-1,z[0]-(1.6 if r==6 else 0)),(r+1,z[0]-(1.6 if r==6 else 0)),(r+1,z[1]),(r-1,z[1])], '#e9e9e9')
# cut-off and leads
poly([(44,21.0),(51,21.0),(51,24.6),(44,24.6)], C['cut'])
path([(44,25.9),(22,26.1),(18.5,28.8),(17.5,38),(15.5,46.3)], C['cut'], 1.6)
path([(12.6,29.9),(14.6,34),(14,39),(13.8,46.3)], '#7a5aa6', 1.8)
# battery, tape
poly([(0,41),(9.2,41),(9.2,42),(0,42)], C['tape'])
poly([(0,42),(9.2,42),(9.2,52.5),(0,52.5)], C['batt'])
# board and parts
poly([(10.7,51),(36.4,51),(36.4,52),(10.7,52)], C['board'])
poly([(12,46.3),(19,46.3),(19,51),(12,51)], '#d8d8d8')
poly([(25,47.5),(31.5,47.5),(31.5,51),(25,51)], '#55595f')
poly([(18.5,52),(23.5,52),(23.5,53.4),(18.5,53.4)], '#bdbdbd')
poly([(34.6,49.8),(36.4,49.8),(36.4,51),(34.6,51)], '#ffd23f')
# top: light, button and lid of the head in one
poly([(0,54.1),(6.8,54.1),(6.8,54.0),(17,54.0),(17,53.4),(25,53.4),(25,54.0),(35.2,54.0),(36.8,53.6),(36.8,46.8),(39.3,46.8),(39.3,52.6),(41,52.6),(41,52.9),(38.6,55.3),(35.2,55.3),(35.2,54.6),(6.8,54.6),(6.8,55.3),(0,55.3)], C['top'], '#7d6a24')
# filter cap
poly([(34,-14),(39.2,-14),(39.2,-11.5),(41.2,-11.5),(41.2,-13.4),(74,-17.9),(75.5,-16.54),(76,-17.14),(75.5,-17.74),(74.9,-19.6),(73.1,-20.4),(73.1,-27),(71.7,-27),(71.7,-20.4),(68.5,-20.4),(67.5,-19.2),(42,-15.6),(34,-15.6)], C['cap'], '#8a4315')
poly([(39.2,-11.5),(41.2,-11.5),(41.2,-8.5),(37.3,-8.5),(37.3,-10.4),(39.2,-10.4)], '#f0b48f', '#a05a2b', .8)
# filter
poly([(68.5,-20.4),(71.5,-20.4),(71.5,-31),(68.5,-31)], C['ring'])
z = []
r = 0.0; up = True
while r <= 68.5:
    z.append((r, -21.2 if up else -30.8)); r += 2.0; up = not up
z.append((68.5, -26))
path(z, '#b59a4c', 3.4, smooth=False)
# basket
B = [(73.8,-22.5),(73.8,-31.2),(70.3,-31.2),(70.3,-36.5),(50,-36),(41,-43),(0,-43)]
path(B, C['steel'], 3.0, smooth=False)
path([(49,-36.8),(42,-42.2)], '#ffffff', 1.6, dash='2.2 3.0', smooth=False)
# axis
o.append(f'<line x1="{X0}" y1="{Y(59)}" x2="{X0}" y2="{Y(-77)}" stroke="#777" stroke-width="1" stroke-dasharray="14 4 3 4"/>')

# air
path([(92,-7),(76,-1),(63,-1.6),(56,4.2),(44.5,5.4),(40.6,0),(41.2,-5.6),(46.5,-9.5),(60,-12.2),(70,-14.8),(77,-17.2)], BL, 3, 'b')
path([(78.5,-17.4),(95,-28.5),(112,-41.5),(123,-52.5),(128.5,-61)], BL, 3, 'b')
path([(128,-63),(121,-78),(95,-86),(66,-74),(52,-58),(48.6,-43)], RD, 3, 'r')
path([(80,-94),(68,-88),(56,-71)], RD, 2.2, 'r')
path([(45,-38.2),(36,-34),(27,-26),(23,-17),(21,-4),(20.5,5)], RD, 3, 'r')
path([(20.5,11.2),(24,15.2),(29,19),(41,19.2),(51,17.9),(57,18.1),(66,23.3),(80,31.4)], GR, 3, 'g')

# labels: right column
def lab(x, y, num, s, tip, side='l', sub=None):
    """number balloon at (x,y), text to its right (side l) or left (side r), leader to tip (r,z)"""
    tx, ty = X(tip[0]), Y(tip[1])
    o.append(f'<line x1="{x}" y1="{y}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="#444" stroke-width="0.9"/><circle cx="{tx:.1f}" cy="{ty:.1f}" r="2.4" fill="#111" stroke="#fff" stroke-width=".7"/>')
    o.append(f'<circle cx="{x}" cy="{y}" r="11" fill="#fff" stroke="#111" stroke-width="1.2"/>')
    text(x, y+4.6, num, 13, 'middle', weight='700')
    if side == 'l':
        text(x+18, y+(0 if sub else 5), s, 14.5, weight='600')
        if sub: text(x+18, y+16, sub, 12.5, col='#444')
    else:
        text(x-18, y+(0 if sub else 5), s, 14.5, 'end', weight='600')
        if sub: text(x-18, y+16, sub, 12.5, 'end', col='#444')
rx = 868
lab(rx, 100, '16', 'Top', (40, 53.6), sub='one white part: lid of the head, lit edge, button dish')
lab(rx, 146, '15', 'Circuit board', (33.5, 51.5), sub='the only one; beside the battery, not over it')
lab(rx, 192, '8', 'Body', (40.3, 44.5), sub='drum roof, fins, neck and head tub in one piece')
lab(rx, 232, '12', 'Thermal cut-off', (48.5, 23), sub='opens at 115 C, cuts the fan supply')
lab(rx+64, 334, '7', 'Fan floor', (60.8, 9), sub='grille, inlet, skirt, feet and tube through the glass')
lab(rx+64, 380, '3', 'Hole grommet', (50.5, gt(50.5)+1), sub='silicone, over the edge of the glass hole')
lab(rx+64, 426, '4', 'Filter cap', (74.6, -18.9), sub='clamps the glass; floor of the air slot; 12 ribs set 2.0 mm')
lab(1088, 540, '1', 'Glass dome', (112, gt(112)-1.2), sub='r4 drawing, dia 281, hole 92')
lab(1118, 650, '2', 'Silicone rim', (146.5, -69.2), sub='on the glass edge; pan seal, 3 soft fins')
# left column
lx = 262
lab(lx, 112, '13', 'Battery', (4, 48), 'r', '1.6 mm of room to swell')
lab(lx, 168, '14', 'Battery tape', (3, 41.5), 'r', '1 mm foam, sticky both sides')
lab(lx, 226, '11', 'Screws M2 x 4', (6, 29.6), 'r', '4 motor + 2 wheel: the only ones')
lab(lx, 284, '10', 'Motor', (4, 24), 'r')
lab(lx, 340, '9', 'Fan wheel', (9, 14), 'r', 'screwed straight on the motor')
lab(lx, 610, '5', 'Filter', (3, -26), 'r', 'pleats, carbon and seal in one')
lab(lx, 676, '6', 'Basket', (6, -43), 'r', 'one steel cup, 1.0 mm holes')
# callouts of the air
text(X(82), Y(31.4)+9, 'exhaust slot, 30 degrees up', 13.5, col='#9a6500', weight='600')
text(X(94), Y(-7)+3, 'fresh room air', 13.5, col=BL, weight='600')
text(X(82), Y(-95)+2, 'fumes from the food', 13.5, col=RD, weight='600')
text(X(154), Y(-88), 'pan, 12 in', 13, col='#666')
# dimensions, far right
def dim(x, z1, z2, s):
    o.append(f'<line x1="{x}" y1="{Y(z1)}" x2="{x}" y2="{Y(z2)}" stroke="#111" stroke-width="1" marker-start="url(#d)" marker-end="url(#d)"/>')
    o.append(f'<text transform="translate({x-6},{(Y(z1)+Y(z2))/2}) rotate(-90)" font-size="13.5" text-anchor="middle" fill="#111" font-weight="600">{s}</text>')
for z, a in ((55.3, 41.5), (-73, 166)):
    o.append(f'<line x1="{X(a)}" y1="{Y(z)}" x2="1452" y2="{Y(z)}" stroke="#999" stroke-width="0.7"/>')
dim(1440, 55.3, -73, '128.3 mm above the pan rim (limit 133)')
o.append(f'<line x1="{X(22)}" y1="{Y(33.4)}" x2="{X(41)}" y2="{Y(33.4)}" stroke="#111" stroke-width="1" marker-start="url(#d)" marker-end="url(#d)"/>')
text(X(43.5), Y(33.4)+4.5, 'finger room 19 x 12', 12.5, weight='600')
o.append(f'<line x1="{X(41)}" y1="{Y(39.3)}" x2="{X(41)}" y2="{Y(32.2)}" stroke="#999" stroke-width="0.7"/>')
# half diameters under the drawing
zb = -112.5
for r, s in ((61.5, 'drum dia 123'), (164.5, 'rim dia 329')):
    pass
# legend
ly = Y(-73)+0
o.append('<g>')
yy = 1066
for x, c, s in ((360, BL, 'fresh room air: gap, tube ring, slot, 2.0 mm nozzle, glass'), (800, RD, 'fumes: basket, filter, fan'), (1040, GR, 'cleaned exhaust')):
    o.append(f'<line x1="{x}" y1="{yy}" x2="{x+34}" y2="{yy}" stroke="{c}" stroke-width="4"/>'); text(x+42, yy+5, s, 13.5)
o.append('</g>')
bar = X(0)
o.append(f'<line x1="60" y1="{yy}" x2="{60+50*S}" y2="{yy}" stroke="#111" stroke-width="3" opacity="0"/>')
o.append(f'<line x1="40" y1="{yy}" x2="{40+30*S}" y2="{yy}" stroke="#111" stroke-width="3"/>'); text(40+15*S, yy-9, '30 mm', 13, 'middle')

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Arial, sans-serif">
<defs>
<marker id="b" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0L10,5L0,10z" fill="{BL}"/></marker>
<marker id="r" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0L10,5L0,10z" fill="{RD}"/></marker>
<marker id="g" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0L10,5L0,10z" fill="{GR}"/></marker>
<marker id="d" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,1.5L9,5L0,8.5" fill="none" stroke="#111"/></marker>
</defs>
<rect width="{W}" height="{H}" fill="#fff"/>
<text x="40" y="34" font-size="20" font-weight="700" fill="#111">Concept A, fewest parts: half section through the axis, front (button) side</text>
<text x="40" y="57" font-size="13.5" fill="#444">16 kinds of part, 21 pieces, 6 hidden screws. To scale. Ribs, feet, fins and hooks that lie behind the cut are drawn lighter.</text>
''' + '\n'.join(x for x in o if x) + '\n</svg>\n'
open(os.path.join(HERE, 'concept_A_section.svg'), 'w').write(svg)
