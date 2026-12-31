"""Numbers behind concept_D.md. Run: python3 concept_D_numbers.py
SI units, lengths in mm unless said. Frame: r from the axis, z up, z = 0 at the glass top at the hole edge.
Everything here is hand-calculation level: estimates, not simulation."""
from math import pi, sqrt, log
SEAT = 73.0
def P(*a): print(*a)

P("== 1 STACK")
stack = [("head underside", 39.4), ("floor 1.6", 1.6), ("cell pocket 7.0", 7.0), ("board 1.0", 1.0),
         ("room for parts 3.0", 3.0), ("skin 0.8", 0.8), ("top cap 1.4", 1.4)]
z = 0
for n, t in stack:
    z += t; P(f"  {n:22s} top z {z:5.1f}   above pan rim {z+SEAT:6.1f}")
top = z
P(f"  on a 12.5 in pan the lid sits 3.6 lower: {top+SEAT-3.6:.1f}")
P(f"  cell: pocket 7.0 - 5.4 as delivered = {7-5.4:.1f}; - 5.8 maker's cycled maximum = {7-5.8:.1f}; foam 1.6 squeezes to 0.4: usable {7-5.4-0.4:.1f} / {7-5.8-0.4:.1f}")
P(f"  cell corner radius: {sqrt(36**2+26.75**2):.2f} (bowl inside 45.3)")
P(f"  finger gap: general {39.4-26.8:.1f}, in the two scoops {46.0-26.4:.1f}; overhang {47-22}")

P("== 2 FLOW AREAS cm2")
hole = pi*(44.5**2-39.6**2)/100
house = 3*8*1.6/100; fins = 3*1.6*3.3/100
P(f"  hole ring gross {hole:.2f}, lug housings {house:.2f}, fins {fins:.2f}, net {hole-house-fins:.2f} (keep 12.4)")
P(f"  under the drum foot r61.5, 5.1 high {2*pi*61.5*5.1/100:.1f}; under deck at r50, 9.4 high less 6 feet x 5 wide {(2*pi*50-30)*9.4/100:.1f}")
nz = (2*pi*75.5-12*1.5)*2.0/100
P(f"  nozzle 2.0 at r75.5 less 12 ribs x 1.5: {nz:.2f} (r4 9.13)")
v = 2*pi*55.87*4.18/100; vb = 24*1.4/(2*pi*52.9*1.0)
P(f"  vent entry gross at width 4.18: {2*pi*55.87*4.18/100:.2f}; vanes 24 x 1.4 set back 3 at r 52.9..58.5: blocks {24*1.4/(2*pi*55.87)*100:.1f} %, net {2*pi*55.87*4.18/100*(1-24*1.4/(2*pi*55.87)):.2f}, (keep 13.0)")
P(f"  chimney inside r34.4 {pi*34.4**2/100:.1f}; wheel eye {pi*(26**2-15**2)/100:.2f}; grille r35 at 60 % open {pi*35**2/100*0.6:.1f}")
h = 6.4; full = 2*pi*34.4*h/100; pad = 2*14*h/100; frac = 1-(34.4/67)**2
P(f"  clean entry at r34.4: {full:.2f} less two paddles {pad:.2f} = {full-pad:.2f}; only {frac*100:.0f} % of the air crosses it, so it acts like {(full-pad)/frac:.1f} (r4 14.4-15.0)")
P(f"  basket slots 12.9 open (unchanged)")

P("== 3 FILTER (combined carbon media, maker's sheet: 1000 L/m2/s at 200 Pa)")
for name, t, c in (("340 grade", 1.9, 187), ("440 grade", 2.1, 310)):
  for pitch in (5.0, 6.0, 7.0):
    field = pi*0.067**2*0.96
    A = field*2*(10-t)/pitch*1.0 + field*2*t/pitch*0.5
    for lab, Q in (("Medium", 5.1), ("High", 5.8)):
        u = Q/1000/A; dpm = u*200.0
        ch = (pitch-2*t)/2
        uch = Q/1000/field*pitch/ch
        dpc = 2*12*2.1e-5*0.010*uch/(ch*1e-3)**2/2 if ch > 0 else 9e9
        if lab == "Medium" or pitch == 6.0:
            P(f"  {name} pitch {pitch}: area {A:.3f} m2, carbon {A*c:.1f} g, {lab}: {u*100:.1f} cm/s, media {dpm:.0f} + channels {dpc:.0f} = {dpm+dpc:.0f} Pa")
P("  r4 airflow model: pack 43.8 + honeycomb 12.9 = 56.7 Pa at Medium")
P(f"  R12 check: 0.09 m2 x 250 g/m2 x 0.5 = {0.09*250*0.5:.1f} g (R12 wrote 'about 1 g')")

P("== 4 LEAKS (flat gap, laminar)")
def leak(w, g, L, dp): return w*1e-3*(g*1e-3)**3*dp/(12*2.1e-5*L*1e-3)*1000
for g in (0.1, 0.2, 0.3): P(f"  deck seat r58.5 width 3, 40 Pa, gap {g}: {leak(2*pi*58.5,g,3,40):.3f} L/s")
for g in (0.2, 0.3): P(f"  spigot foot without its ring, 8 long, 75 Pa, gap {g}: {leak(2*pi*38.4,g,8,75):.2f} L/s")

P("== 5 CAP FLANGE AS A SPRING (flat ring, clamped at r 38.5, load at r 75.5; the skirt is ignored, so real stiffness is higher)")
def defl(F, t, E, a=75.5, b=38.5, nu=0.4, n=4000):
    D = E*t**3/12/(1-nu**2)
    # phi = C1 r + C2/r + F r ln r /(4 pi D);  dphi/dr + nu phi/r = 0 at a, phi = 0 at b
    k = F/(4*pi*D)
    part = lambda r: k*r*log(r); dpart = lambda r: k*(log(r)+1)
    a11, a12, b1 = b, 1/b, -part(b)
    a21, a22, b2 = 1+nu, (-1/a**2)+nu/a**2, -(dpart(a)+nu*part(a)/a)
    det = a11*a22-a12*a21; C1 = (b1*a22-a12*b2)/det; C2 = (a11*b2-b1*a21)/det
    w = 0; dr = (a-b)/n
    for i in range(n):
        r = b+(i+.5)*dr; w += (C1*r+C2/r+part(r))*dr
    m = D*((C1-C2/b**2+dpart(b))+0)          # radial moment at b, phi(b)=0
    return abs(w), abs(6*m/t**2)
for E, lab in ((1500, "cold"), (700, "about 70 C (est.)")):
    for F in (7.0, 21.0, 30.0):
        w, s = defl(F, 1.6, E); P(f"  E {E} MPa {lab}: {F:4.0f} N -> {w:.2f} mm, {s:.1f} MPa")

P("== 6 LOCK LOADS")
P(f"  3 lugs 8 x 1.5 bearing: 3 g on 0.95 kg = {0.95*9.81*3:.0f} N -> {0.95*9.81*3/36:.2f} MPa; 45 N on one lug {45/12:.1f} MPa, shear of the 3 high lug {45/24:.1f} MPa")
P(f"  tab tooth at r 37: 5 N m on two teeth = {5000/37/1:.0f} N total, {5000/37/2:.0f} N each, tooth 12 x 2 shear {5000/37/2/24:.1f} MPa")

P("== 7 BATTERY AND HEAT")
Wh = 2*3.7*0.95; P(f"  energy {Wh:.2f} Wh (minimum capacity), {2*3.7*1.0:.2f} typical")
for lab, Pm, ctl in (("Medium", 3.32, 0.10), ("High", 7.16, 0.12)):
    I = Pm/7.4; P(f"  {lab}: {Pm} W motor and driver, {I:.2f} A from the pack, cells {I*I*0.36:.2f} W, run {Wh*0.70/(Pm+ctl+I*I*0.36)*60:.0f} min on 70 % of the charge, as r4 counts it")
def head(R, H, Rn, q, air=(47.0, 54.0, 63.0), under=10.6):
    """top, side, underside; W/m2K 30 / 16.6 / 10.6 (gas study's head runs plus radiation, foil under the head)"""
    A = (pi*R*R/1e6, 2*pi*R*H/1e6, pi*(R*R-Rn*Rn)/1e6); k = (30.0, 16.6, under)
    G = sum(a*b for a, b in zip(A, k)); t0 = sum(a*b*t for a, b, t in zip(A, k, air))/G
    return G, t0, t0+q/G
G, t0, t = head(40.0, 17.6, 25.0, 0.32+0.51); P(f"  r4 check: {G:.3f} W/K, no-load {t0:.1f}, loaded {t:.1f} C; report says 53, so this model reads {t-53:+.1f}")
bias = t-53
for lab, q, air, un in (("Medium", 0.55+0.33, (47, 54, 63), 15.6), ("Medium, neck heat doubled", 0.55+0.66, (47, 54, 63), 15.6),
                    ("Medium with bright foil under the head as r4", 0.55+0.33, (47, 54, 63), 10.6), ("Low", 0.35+0.35, (49.8, 57.3, 67.0), 15.6), ("High", 1.15+0.35, (45.5, 52.2, 60.8), 15.6)):
    G, t0, t = head(47.0, 14.8, 22.0, q, air, un); P(f"  concept D {lab}: {G:.3f} W/K, {t0:.1f} -> {t:.1f}, corrected {t-bias:.1f} C (pack limit 60, stop at 58)")

P("== 8 MASS g (rough)")
def shell(area_mm2, t, rho): return area_mm2*t*rho/1000
capA = 2*pi*170.5*((sqrt(170.5**2-46**2))-(sqrt(170.5**2-140.5**2)))
m = {}
m["glass"] = shell(capA, 3.0, 2.5)
rim = [(123.5,-74.5),(124.8,-74.5),(126.0,-73.0),(134.5,-73.0),(135.7,-71.8),(144.5,-71.8),(145.7,-70.6),(153.8,-70.6),(155.0,-69.4),(162,-69.4),(163.4,-68.0),(162.8,-66.2),(152,-65.2),(145,-64.2),(138.6,-60.6),(138.0,-63.1),(140.5,-66.5),(138.7,-69.2),(136.0,-65.4),(134.3,-66.4),(134.8,-70.4),(123.5,-70.7)]
A = 0; Cx = 0
for (x1, y1), (x2, y2) in zip(rim, rim[1:]+rim[:1]):
    c = x1*y2-x2*y1; A += c/2; Cx += (x1+x2)*c/6
Cx /= A; A = abs(A)
m["silicone rim"] = 2*pi*Cx*A*1.15/1000
m["hole gasket"] = 2*pi*49*1.5*18*1.2/1000
m["cap"] = (pi*(75.5**2-34.4**2)*1.6+2*pi*35.7*2.6*21+2*pi*72*2.1*8)*1.01/1000
m["basket, 0.4 mm product"] = (2*pi*74*14+pi*(74**2-50**2)+pi*(50+41)*11.4*0.6+pi*41**2)*0.4*7.9/1000
m["flame mesh"] = pi*70**2*0.36*7.9*0.55/1000
m["cartridge"] = 0.040*440+28
m["2 O-rings"] = (2*pi*71.9*7.07+2*pi*38.4*3.14)*1.2/1000
m["body"] = (2*pi*60.7*2.0*13+pi*(61.5**2-22**2)*1.5+2*pi*21*2*12+pi*47**2*1.6+2*pi*46*1.7*12+2*pi*58*4*4)*1.01/1000
m["grille plate"] = (pi*(60**2-31**2)*1.5+2*pi*38.4*2.4*22+pi*36**2*1.2*0.4+2*pi*28*1.2*8+6*5*5*10)*1.01/1000
m["wheel"] = 9.0; m["motor"] = 16.5; m["cells"] = 36+2; m["board with parts"] = pi*44**2*1.0*1.9/1000+5
m["skin"] = 8.0; m["top cap"] = pi*47**2*1.4*1.01/1000; m["screws, pad, bead"] = 4.0
for k, v in m.items(): P(f"  {k:26s} {v:6.0f}")
P(f"  total product {sum(m.values()):.0f}; prototype with a printed 1.2 mm steel basket {sum(m.values())+m['basket, 0.4 mm product']*2:.0f}; r4 1456; rim section {A:.0f} mm2")
P(f"  hangs on the cap ribs when lifted: glass, rim, gasket {m['glass']+m['silicone rim']+m['hole gasket']:.0f} g = {(m['glass']+m['silicone rim']+m['hole gasket'])*9.81/1000:.1f} N")

P("== 9 COST, all estimates, USD")
proto = [("Glass dome, 1 to 3 samples", 60, 750), ("Silicone rim: fitted by the glass factory, or cast at home in a printed mould", 40, 500), ("U-gasket strip, 1 m", 8, 25),
 ("Six MJF nylon parts, two of each (cap, frame, body, grille plate, wheel, top cap)", 90, 220), ("Steel basket, one, laser-sintered 316L", 60, 200), ("Light skin, printed TPU", 5, 25),
 ("Board, two assembled", 110, 200), ("Motors, two", 22, 44), ("Cells, four (two spare)", 40, 60), ("Filter media, carbon media, mesh, foam", 40, 90), ("O-rings, screws, heat beads, wire", 20, 45), ("Shipping of the JLC and shop orders", 60, 140)]
for n, a, b in proto: P(f"  {n:82s} {a:5d} {b:5d}")
P(f"  TOTAL prototype {sum(a for _, a, _ in proto)} to {sum(b for *_, b in proto)}; r4 2,500 to 4,900")
prod = [("Glass", 3.35, 3.35, "same glass"), ("Rim (with its trim band before)", 3.64, 3.80, "about twice the silicone, no steel band"), ("Hub, nut, gaskets", 2.26, 0.20, "one U-strip"),
 ("Cap", 0.0, 1.10, "new: takes the hub's, nut's and cartridge cap's jobs"), ("Basket and mesh", 4.73, 4.20, "mesh is a flat disc, not a welded cone"), ("Cartridge", 3.06, 2.10, "no cap, no chimney, no honeycomb, no magnets"),
 ("Drum, cap band, guard", 2.68, 1.70, "body: one moulding with side slides"), ("Grille plate", 0.0, 0.80, "guard, deck, bellmouth, spigot in one"), ("Fan", 4.50, 4.20, "ordinary motor, cooler place, no hollow shaft"),
 ("Head shell, light ring", 1.76, 1.05, "top cap 0.35, soft skin 0.70"), ("Electronics and wiring", 9.01, 7.00, "one board, no step-up, no flexes; 2-cell charger dearer"), ("Cells", 3.92, 4.00, "two small cells"), ("O-rings, screws, foam, bead", 0.0, 0.55, ""), ("Packaging", 3.40, 3.10, "flatter kit")]
a = sum(p[1] for p in prod); b = sum(p[2] for p in prod)
for n, x, y, w in prod: P(f"  {n:34s} {x:5.2f} {y:5.2f}  {w}")
ex = lambda mat, lab: (mat*1.035+lab)*1.15+0.5
P(f"  materials at 1,000: {a:.2f} (cost book says 42.31) -> {b:.2f}; factory price {ex(a,3.0):.2f} -> {ex(b,1.8):.2f} (labour 3.00 -> 1.80 est.)")
P(f"  worst-case height: {top+SEAT:.1f} + lower lid 4.2 + body 0.3 + grille plate 0.3 + gasket 0.2 + cap 0.2 = {top+SEAT+5.2:.1f} (limit 133)")
tool_old = 99.8
gone = {"hub and nut": 11, "LSR gaskets": 3, "mesh cone fixture": 1, "cartridge family": 8.5, "second-shot seals": 4, "honeycomb die": 2, "lower drum": 9.8, "cap band": 8, "guard die": 1.5, "rim trim band": 2.5, "head family": 11, "light guide": 3}
new = {"cap": 7, "cartridge frame": 3, "body with side slides": 16, "grille plate": 6, "top cap": 4, "light skin": 4, "mesh disc weld fixture": 0.5}
P(f"  hard tooling, thousand USD: {tool_old} - {sum(gone.values()):.1f} + {sum(new.values()):.1f} = {tool_old-sum(gone.values())+sum(new.values()):.0f}")
