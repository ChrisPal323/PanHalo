#!/usr/bin/env python3
"""Draws concept_B_section.svg (half section through the axis, to scale) from the concept's coordinates (mm, r4 frame)."""
from math import sqrt, pi, cos, sin, radians
ZC = -(sqrt(172**2-46**2))
go = lambda r: sqrt(172**2-r*r)+ZC
gi = lambda r: sqrt(169**2-r*r)+ZC
S, X0, ZT = 6.2, 330, 66.0
W, H = 1500, 1130
X = lambda r: X0+S*r
Y = lambda z: 44+S*(ZT-z)
o = []
def poly(p, fill, st="#222", w=0.8, op=1, dash=None):
    d = " ".join(f"{X(r):.1f},{Y(z):.1f}" for r, z in p)
    o.append(f'<polygon points="{d}" fill="{fill}" stroke="{st}" stroke-width="{w}" fill-opacity="{op}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
def rect(r0, r1, z0, z1, *a, **k): poly([(r0,z0),(r1,z0),(r1,z1),(r0,z1)], *a, **k)
def line(p, c, w=1, dash=None, arrow=None):
    d = " ".join(f"{X(r):.1f},{Y(z):.1f}" for r, z in p)
    o.append(f'<polyline points="{d}" fill="none" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{dash}"' if dash else '') + (f' marker-end="url(#{arrow})"' if arrow else '') + ' stroke-linejoin="round"/>')
def smooth(p, c, w, arrow):   # Catmull-Rom through the points
    q = [(X(r), Y(z)) for r, z in p]; q = [q[0]]+q+[q[-1]]
    d = f"M{q[1][0]:.1f},{q[1][1]:.1f}"
    for i in range(1, len(q)-2):
        a, b, c1, e = q[i-1], q[i], q[i+1], q[i+2]
        d += f" C{b[0]+(c1[0]-a[0])/6:.1f},{b[1]+(c1[1]-a[1])/6:.1f} {c1[0]-(e[0]-b[0])/6:.1f},{c1[1]-(e[1]-b[1])/6:.1f} {c1[0]:.1f},{c1[1]:.1f}"
    o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" marker-end="url(#{arrow})"/>')
def txt(x, y, s, size=13, c="#111", anchor="start", weight="normal", halo=False):
    h = ' paint-order="stroke" stroke="#fff" stroke-width="4"' if halo else ''
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{c}" text-anchor="{anchor}" font-weight="{weight}"{h}>{s}</text>')
def arc(cx, cz, R, a0, a1, n=8): return [(cx+R*cos(radians(a0+(a1-a0)*i/n)), cz+R*sin(radians(a0+(a1-a0)*i/n))) for i in range(n+1)]

UP, LO, CA, SI, ME, GL, WH = "#3d4852", "#7d8b99", "#a9c3d9", "#d9734e", "#b9bcc0", "#d8eef7", "#c9b6dd"
# pans
for r, z, main in ((128,-75,0), (139,-73,1), (149,-71,0), (158,-69,0)):
    p = [(r-1.6,z),(r+1.6,z),(r+0.2,z-9),(r-4.5,z-20),(r-7.2,z-20),(r-3,z-9)]
    poly(p, "#8b8f94" if main else "none", "#8b8f94", 1, 1, None if main else "4 3")
# glass
N = 60
outer = [(46.8+(140.5-46.8)*i/N) for i in range(N+1)]
inner = [(139-(139-46)*i/N) for i in range(N+1)]
poly([(r,go(r)) for r in outer]+[(r,gi(r)) for r in inner], GL, "#5b8ba3", 1)
# rim
poly([(122,-77),(124.5,-77),(124.5,-75),(135.5,-75),(135.5,-73),(145.5,-73),(145.5,-71),(154.5,-71),(154.5,-69),(163.7,-69),(164.5,-68.2),
      (164.5,-66.4),(155,-65.6),(146,-65.0),(143,-63.4),(137.6,-62.4),(140.5,go(140.5)),(139,gi(139)),(136.6,gi(136.6)),(134.5,-70.6),(124,-73.0),(122,-74.2)], SI)
# lower body
poly([(26.2,16.2)]+[(31-4.8*cos(radians(t)), 12+4.2*(1-sin(radians(t)))) for t in range(0,91,15)][1:]+[(50.3,12),(61.5,18.45),(61.5,0.3),(60.4,0.3),(60,1.6),(60,15.6),(50.8,10.2),(41,10.2),(41,-7),(39,-7),(39,10.2),(31,10.2),(28.6,11.2),(25.4,15.6)], LO)
for r in (6,12,18,24,30): rect(r-.5, r+.5, 8.7, 10.5, LO)
poly([(41,10.2),(58,10.2),(56.6,3.2),(55,1.0),(49.6,1.0),(47,1.6),(45.4,-0.4),(45.4,-4),(41,-4)], LO, LO, .6, .35)      # rib
poly([(54,14.13),(59.5,17.3),(59.5,22.5),(56,20.47),(54,19.3)], LO, "#4e5a66", .6, .6)                                 # vane
# screw post (upper body), turned into the plane
poly([(44.2,12.1),(50.8,12.3),(50.8,25),(44.2,25)], UP, UP, 1, .18, "5 3")
poly([(44.8,8.3),(50.2,8.3),(50.2,10.2),(49,10.2),(49,19),(46,19),(46,10.2),(44.8,10.2)], "#e8e8e8", "#444", .8, .9, "3 2")
# upper body
poly([(0,30.8),(16.5,30.8),(16.5,27),(31,27),(31,41.8),(45.2,41.8),(45.2,50.2),(47,50.2)]+arc(43,44,4,0,-90)+arc(39,34,6,90,180)+arc(39,33,6,180,270)
     +[(45,27)]+[(57.5,26.6)]+arc(57.5,22.6,4,75,15)[1:]+[(61.5,23.65),(56,20.47),(55.2,21.86),(57.4,23.13),(57.4,24.8),(55.5,25),(14.5,25),(14.5,28.3),(0,28.3)], UP)
rect(0,31,30.8,39.2,"#eef1f4","none",0,.0)
poly([(0,30.8),(0.8,30.8),(0.8,48.5),(0,48.5)], UP)                    # spine
poly([(16.5,27),(31,27),(31,39.2),(0.8,39.2),(0.8,30.8),(16.5,30.8)], UP, UP, .5, .13)     # cross rib behind
# fan
rect(0,13,14.8,28.3,"#a9835d"); rect(0,.9,13.3,14.8,"#a9835d")
poly([(0,13.3),(15.5,13.3),(15.5,22.6),(40,22.6),(40,24),(14,24),(14,14.8),(0,14.8)], WH)
poly([(28.8,17.2),(33,13.7),(40,13.7),(40,22.6),(27.4,22.6)], WH, "#7a5fa0", .6, .55)
rect(4.5,6.5,25.4,31.9,"#e8e8e8","#444",.7)                             # motor screw
# head
rect(0.8,30.5,39.2,42.2,"#f3d98b"); rect(1.1,35.1,42.2,47.4,"#79b07c"); rect(0,44.6,48.5,49.5,"#1f7a45")
rect(0,3,49.5,51.0,"#444"); rect(40.6,42.4,49.5,50.2,"#fff7c2","#a88b00")
poly([(0,51.1),(39,51.1),(39.6,50.5),(43.2,50.5),(43.2,49.6),(44.8,49.6),(44.8,50.25),(47,50.25),(45.4,52.0),(7.0,52.0),(7.0,53.1),(0,53.1)], "#ffe9a6", "#a88b00")
poly([(7.7,52.05),(45.3,52.05),(45.1,52.7),(44,53.35),(30,53.6),(9,53.6),(7.7,53.2)], UP)
# fire sensor
line([(26,33),(31,29.2),(42.6,25.0)], "#c00000", 1.6); o.append(f'<circle cx="{X(43.4)}" cy="{Y(24.2)}" r="4.2" fill="#c00000"/>')
# O-ring
o.append(f'<ellipse cx="{X(52.45)}" cy="{Y(-0.2)}" rx="{2.15*S}" ry="{1.7*S}" fill="{SI}" stroke="#222" stroke-width="0.8" transform="rotate(17 {X(52.45)} {Y(-0.2)})"/>')
# filter cap
poly([(37.2,6),(38.7,6),(38.7,-9),(41,-9.3),(62,-13.4),(72.5,-17.2),(74,-18),(75.3,-16.8),(76,-17.03),(76,-18.6),(75,-20),(75,-37.2),(73.4,-37.2),(73.4,-19),(66.5,-19),(66.5,-17.6),(62,-15),(39,-10.9),(37.2,-9.5)], CA)
poly([(73.6,-17.8),(75.3,-16.8),(76,-17.03),(76,-14.9),(74.6,-14.1)], CA, "#46657e", .6, .55)
rect(37.9,39,-4.6,-1.8,CA)                                               # lug
# cartridge
poly([(65.5,-19),(73,-19),(73,-35.1),(65.5,-35.1),(65.5,-33.2),(71,-33.2),(71,-19.8),(65.5,-19.8)], "#4b4f54")
pts=[]; r=0
n=28
for i in range(n+1):
    pts.append((71*i/n, -19.9 if i%2 else -32.7))
poly([(0,-19.8),(71,-19.8),(71,-32.8),(0,-32.8)], "#efe3c8", "#b59b63", .8)
line(pts, "#8b6f33", 1.6)
line([(0,-35.3),(72.8,-35.3)], "#555", 2.4, "2 1.5")
poly([(73.2,-35.65),(50.3,-35.65),(50,-36.65),(73.2,-36.65)], ME); poly([(0,-42),(41.3,-42),(41,-43),(0,-43)], ME)
line([(50.1,-36.1),(41.2,-42.5)], "#6b6f75", 5.5, "7 5")
# axis
line([(0,62),(0,-52)], "#999", 1, "14 4 3 4")

# air
BL, OR, RD = "#1769c2", "#d97a00", "#c23b22"
smooth([(80,-4),(70,-3.5),(60,-1.8),(55,5.6),(47,5.4),(43.4,0),(44.5,-5.5),(56,-8.6),(70,-14.0),(78,-17.6),(95,-28.2),(112,-42),(122,-56),(120,-70)], BL, 2.6, "ab")
smooth([(118,-76),(95,-74),(70,-62),(52,-47),(46.5,-41.2),(42,-37.5),(30,-34),(26,-26),(22,-15),(24,-2),(21,9),(24.5,17),(33,18.6),(45,16.0),(55,17.0),(66,23.4),(80,31.5)], OR, 2.6, "ao")
smooth([(60,-37),(58,-34),(57,-26),(50,-15.8),(36,-9),(31,2)], OR, 1.8, "ao")

# labels on the left
def L(n, y, s, r, z, sub=None):
    x = 316
    o.append(f'<line x1="{x+3}" y1="{y-4}" x2="{X(r):.1f}" y2="{Y(z):.1f}" stroke="#555" stroke-width="0.8"/><circle cx="{X(r):.1f}" cy="{Y(z):.1f}" r="2" fill="#111"/>')
    txt(x, y, f'<tspan font-weight="bold">{n}</tspan>  {s}', 13, anchor="end")
    if sub: txt(x, y+15, sub, 11, "#555", "end")
L(21, 78, "Top cap, 4 snaps", 12, 53.0, "opens for the battery only")
L(20, 116, "Glow seal: button + light + splash seal", 4, 52.4, "one soft translucent silicone part")
L(19, 154, "The one circuit board", 14, 49.0)
L(17, 184, "Battery: two flat cells, 5.2 thick", 6, 45, "1.1 mm free above for swelling")
L(18, 226, "Battery pad, foil side down", 6, 40.6, "heat shield and glue in one")
L(13, 268, "Motor screws, 4 x M2 (hidden)", 5.5, 31.4)
L(12, 302, "Motor", 4, 22)
L(14, 336, "Wheel screws, 2 x M2 (hidden)", 3, 14.2)
L(11, 370, "Fan wheel, dia 80, straight on the motor", 15, 13.7)
L(9, 408, "Finger grille, part of the lower body", 12, 9.4)
L(4, 452, "Chimney of the filter cap", 37.6, 3, "turns into the tube: 3 lugs, click latch inside")
L(6, 590, "Filter: pleats 13 deep, carbon inside", 5, -24, "dia 130 open, about 650 cm2 of cloth")
L(5, 640, "Soft filter ring, seals on both faces", 66.5, -34.0, "carries the filter as one unit")
L(7, 688, "Flame mesh, flat disc", 5, -35.3)
L(8, 726, "Basket: shallow steel or aluminium plate", 8, -42.6, "slots only in the cone r 41 to 50")

# labels on the right
def R(n, r, z, s, tr, tz, sub=None):
    x, y = X(r), Y(z)
    o.append(f'<line x1="{x-4:.1f}" y1="{y-4:.1f}" x2="{X(tr):.1f}" y2="{Y(tz):.1f}" stroke="#555" stroke-width="0.8"/><circle cx="{X(tr):.1f}" cy="{Y(tz):.1f}" r="2" fill="#111"/>')
    txt(x, y, (f'<tspan font-weight="bold">{n}</tspan>  ' if n else '')+s, 13, halo=True)
    if sub: txt(x, y+15, sub, 11, "#555", halo=True)
R("", 57, 54.5, "Line 4, LIGHT: the lit 45 degree edge of the glow seal", 46.4, 51.2, "it is also the joint between cap and body")
R(10, 57, 46.5, "Upper body: drum top, neck and head in one part", 46, 45.5, "dia 94 head, dia 66 neck")
R("", 57, 38.5, "Line 3, HAND: 13 high, 14 deep; fingers go round the neck", 42, 35)
R("", 88, 29.5, "Line 2, AIR OUT: 36 vanes, 30 degrees up, 13.9 cm2", 61.3, 21.2, "the joint of the two bodies hides in it")
R(16, 88, 20.5, "Fire sensor bead in the exhaust, stops the fan", 43.6, 24.4)
R(15, 88, 13.5, "Body screws, 3 x M3, from below (hidden)", 48.6, 9.2, "post and screw drawn turned into this plane")
R(9, 88, 5, "Lower body: shell, vanes, 12 ribs, tube, grille", 61.0, 6.5, "one part, comes straight out of the mould")
R("", 88, -3.5, "Line 1, AIR IN: 5.4 high, 19.5 cm2", 61.6, -2.4)
R(3, 104, -11, "O-ring 100 x 4 under the 12 ribs", 53.8, 0.3, "the only gasket at the glass hole")
R(4, 114, -19.5, "Filter cap = nut, nozzle and drum wall", 75.3, -27)
R("", 118, -26.5, "Nozzle 2.0 at r 76, 9.2 cm2", 76.2, -16.2, "its 12 small ribs touch the glass")
R(1, 124, -36, "Glass, dia 281, hole 92 (as r4)", 113, -36.0)
R(2, 146, -50, "Rim: one silicone part", 141.5, -63.2, "four steps, each 2.0 high")
for r, z, s in ((128,-97,"10 in"),(139,-95,"11 in"),(149.5,-93,"12 in"),(161.5,-91,"12.5 in")):
    txt(X(r-4), Y(z), s, 12, "#444", "middle")

# dimensions
zz = 60
line([(125,60),(182,60)], "#c00000", 1.2, "7 4"); txt(X(182), Y(60)-6, "limit 133 above the pan rim (11 in step)", 12, "#c00000", "end")
line([(48,53.6),(57,53.6)], "#777", .7); line([(122,53.6),(182,53.6)], "#777", .7)
line([(180,53.6),(180,-73)], "#111", 1); line([(166,-73),(182,-73)], "#777", .7)
o.append(f'<path d="M{X(180)},{Y(53.6)} l-4,10 l8,0 z M{X(180)},{Y(-73)} l-4,-10 l8,0 z" fill="#111"/>')
o.append(f'<text transform="translate({X(180)+17},{Y(5)}) rotate(-90)" font-size="13" text-anchor="middle" fill="#111">126.6 on an 11 in pan (128.6 on 10 in, 122.6 on 12.5 in)</text>')
line([(8,-43),(8,-73)], "#111", 1); line([(2,-73),(60,-73)], "#777", .7, "5 4")
o.append(f'<path d="M{X(8)},{Y(-43)} l-4,10 l8,0 z M{X(8)},{Y(-73)} l-4,-10 l8,0 z" fill="#111"/>')
txt(X(10), Y(-60), "30 free over the 11 in pan rim", 12)
txt(X(62), Y(-73)+4, "pan rim, 11 in", 11, "#555")

# title and legend
txt(20, 30, "Concept B, half section through the axis (to scale, mm; numbers = part list in concept_B.md)", 17, weight="bold")
yb = 1092
for x, c, m, s in ((20,BL,"ab","fresh room air: in at the foot, down the ring, out of the 2.0 nozzle, along the glass"),(620,OR,"ao","fume: basket, mesh, filter with carbon, chimney, fan, out through the vanes")):
    o.append(f'<line x1="{x}" y1="{yb-4}" x2="{x+38}" y2="{yb-4}" stroke="{c}" stroke-width="2.6" marker-end="url(#{m})"/>'); txt(x+52, yb, s, 13)
txt(20, 1116, "Scale bar 20 mm:", 12); o.append(f'<line x1="130" y1="1112" x2="{130+20*S}" y2="1112" stroke="#111" stroke-width="3"/>')
txt(300, 1116, "Paler tones: ribs, vanes and posts that stand behind or beside the cut. Not in this plane: USB-C port (back of the head), wires.", 12, "#555")
mk = "".join(f'<marker id="{i}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4.2" markerHeight="4.2" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>' for i, c in (("ab",BL),("ao",OR)))
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Arial, sans-serif"><defs>{mk}</defs><rect width="{W}" height="{H}" fill="#fff"/>'+"\n".join(o)+"</svg>"
open("concept_B_section.svg","w").write(svg)
