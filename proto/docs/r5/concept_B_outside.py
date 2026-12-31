#!/usr/bin/env python3
"""Draws concept_B_outside.svg: front view and top view of the outside (to scale, mm, r4 frame)."""
from math import sqrt, pi, cos, sin, radians
ZC = -(sqrt(172**2-46**2)); go = lambda r: sqrt(172**2-r*r)+ZC; gi = lambda r: sqrt(169**2-r*r)+ZC
S, CX, ZT = 3.1, 600, 66.0
W, H = 1570, 600
X = lambda r: CX+S*r
Y = lambda z: 70+S*(ZT-z)
o = []
def poly(p, fill, st="none", w=.8, op=1): o.append('<polygon points="'+" ".join(f"{X(r):.1f},{Y(z):.1f}" for r,z in p)+f'" fill="{fill}" stroke="{st}" stroke-width="{w}" fill-opacity="{op}"/>')
def sym(p, *a, **k): poly(p+[(-r,z) for r,z in reversed(p)], *a, **k)
def arc(cx,cz,R,a0,a1,n=8): return [(cx+R*cos(radians(a0+(a1-a0)*i/n)), cz+R*sin(radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
def txt(x,y,s,size=13,c="#111",a="start",b="normal"): o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{c}" text-anchor="{a}" font-weight="{b}">{s}</text>')
def lead(x0,y0,x1,y1): o.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="#555" stroke-width=".9"/><circle cx="{x1:.1f}" cy="{y1:.1f}" r="2.2" fill="#111"/>')
# things seen through the glass
sym([(76,-17),(76,-19),(75,-20),(75,-37.2)], "url(#g)", op=.55)
sym([(50,-37.2),(41,-43)], "#b9bcc0", "#888", .6, .7)
for i in range(-19,20):
    r0, r1 = 50*sin(i*pi/40), 41*sin(i*pi/40)
    o.append(f'<line x1="{X(r0*.97):.1f}" y1="{Y(-37.9):.1f}" x2="{X(r1*1.03):.1f}" y2="{Y(-42.2):.1f}" stroke="#444" stroke-width="1.4" stroke-opacity=".65"/>')
# glass
n=60; pr=[46+(140.5-46)*i/n for i in range(n+1)]
sym([(r,go(r)) for r in pr], "url(#gl)", "#7ba3b8", 1.2, .55)
o.append(f'<path d="M{X(-118)},{Y(-34)} Q{X(-92)},{Y(-13)} {X(-72)},{Y(-6.5)}" stroke="#fff" stroke-width="7" fill="none" stroke-opacity=".75" stroke-linecap="round"/>')
# rim
sym([(137.6,-62.4),(143,-63.4),(146,-65),(155,-65.6),(164.5,-66.4),(164.5,-68.2),(163.7,-69),(154.5,-69),(154.5,-71),(145.5,-71),(145.5,-73),(135.5,-73),(135.5,-75),(124.5,-75),(124.5,-77)], "url(#g)")
# lower body
sym([(56,0.3),(56,go(56)-1.5)], "#14171a")                 # intake shadow
for k in range(12):
    a = radians(15+30*k)
    if cos(a) > 0: r = 56*sin(a); poly([(r-1.1,.3),(r+1.1,.3),(r+1.1,go(54)),(r-1.1,go(54))], "#2c3237")
sym([(61.5,18.45),(61.5,0.9),(60.9,0.3)], "url(#g)")
# exhaust with vanes
sym([(59.5,23.65),(59.5,18.45)], "#0c0e10")
for k in range(36):
    a = radians(5+10*k)
    if cos(a) > 0.02:
        r = 59.5*sin(a); h = max(.35, .6*cos(a))
        poly([(r-h,18.45),(r+h,18.45),(r+h,23.65),(r-h,23.65)], "#5d666f")
# upper body
sym([(33,34)]+arc(39,33,6,180,265)[1:]+[(45,26.95),(57.5,26.6)]+arc(57.5,22.6,4,85,15)+[(61.5,23.65)], "url(#g)")
sym([(39,40)]+arc(39,34,6,90,180)+arc(39,33,6,180,265), "url(#g)")
sym(arc(43,44,4,-90,0)+[(47,50.2)], "url(#g)")
sym([(39,40),(39,40.05),(43,40.05)], "url(#g)")
sym([(47,50.2),(45.4,52.0)], "url(#lit)")
sym([(45.3,52.0),(45.1,52.7),(44,53.35),(30,53.6)], "url(#g)")
# counter line
o.append(f'<line x1="{X(-172)}" y1="{Y(-77)+1}" x2="{X(172)}" y2="{Y(-77)+1}" stroke="#bbb" stroke-width="1.5"/>')
# labels, left and right
for y, s, r, z in ((112,"Light: the glowing edge",-46,51.2),(158,"Hand: 13 mm all round the neck",-40,36),(204,"Air out: ring of 36 fine vanes",-56,21),(250,"Air in: one even shadow gap",-58,-2.3)):
    txt(290, y, s, 14, a="end", b="bold"); lead(296, y-5, X(r), Y(z))
for y, s, sub, r, z in ((112,"Top cap, flush, no screw","button in the middle, 0.5 below the face",30,53.0),(162,"USB-C port at the back of the head","sealed socket, no plug to lose",47,46),(212,"No joint on the drum: both bodies","meet inside the vane ring",61,12)):
    txt(912, y, s, 14, b="bold"); txt(912, y+16, sub, 12, "#555"); lead(906, y-5, X(r), Y(z))
txt(912, 286, "Clear glass; steel basket and", 14, b="bold"); txt(912, 303, "graphite cassette show through", 14, b="bold"); lead(906, 288, X(70), Y(-30))
txt(X(0), Y(-77)+34, "Front view on a table: 131 high, dia 329. On an 11 in pan the head stands 126.6 above the pan rim.", 13, a="middle")
# top view
TX, TY, T = 1372, 290, 1.05
def circ(r, f, st="none", w=1, op=1): o.append(f'<circle cx="{TX}" cy="{TY}" r="{r*T:.1f}" fill="{f}" stroke="{st}" stroke-width="{w}" fill-opacity="{op}"/>')
circ(164.5,"#2f353a"); circ(137.6,"#d8eef7"); circ(76,"#7d8894","#66707a",1,.75); circ(61.5,"#2b3035"); circ(57.5,"#3a4148")
circ(47,"#2b3035")
def ring(a0,a1,c):
    r=46.2*T; p=lambda a:(TX+r*sin(radians(a)), TY-r*cos(radians(a)))
    (x0,y0),(x1,y1)=p(a0),p(a1); o.append(f'<path d="M{x0:.1f},{y0:.1f} A{r:.1f},{r:.1f} 0 {1 if (a1-a0)%360>180 else 0} 1 {x1:.1f},{y1:.1f}" stroke="{c}" stroke-width="2.4" fill="none"/>')
ring(62,298,"#ffdc7a"); ring(302,58,"#6d6a5e")
circ(45.3,"#343a40"); circ(7.6,"#1d2124"); circ(7,"#ffe9a6","none",1,.85)
txt(TX, TY+164.5*T+28, "Top view at Medium: two thirds of the ring lit", 13, a="middle"); txt(TX, TY+164.5*T+46, "(Low one third, High the whole ring)", 13, "#555", "middle")
txt(20, 34, "Concept B from outside (to scale): every line you see does a job", 18, b="bold")
defs = ('<linearGradient id="g" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#1d2125"/><stop offset=".22" stop-color="#4a525a"/><stop offset=".45" stop-color="#363c42"/><stop offset="1" stop-color="#16191c"/></linearGradient>'
 '<linearGradient id="gl" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#b9d9e8"/><stop offset=".3" stop-color="#eef8fc"/><stop offset="1" stop-color="#a9cbdc"/></linearGradient>'
 '<linearGradient id="lit" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#ffd878"/><stop offset=".5" stop-color="#fff3c4"/><stop offset="1" stop-color="#ffd878"/></linearGradient>')
open("concept_B_outside.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="DejaVu Sans, Arial, sans-serif"><defs>{defs}</defs><rect width="{W}" height="{H}" fill="#fff"/>'+"\n".join(x for x in o if x)+"</svg>")
