"""Draws concept_D_section.svg: half section through the axis, to scale, from the sizes in concept_D.md."""
from math import sqrt, pi, cos, sin, radians
S = 5.6                     # px per mm
X0, Y0 = 420, 420           # page position of r = 0, z = 0
W, H = 1760, 1330
out = []
def x(r): return X0+r*S
def y(z): return Y0-z*S
def poly(pts, fill, stroke="#1d2a33", sw=1.0, op=1, close=True, dash=None):
    d = "M"+" L".join(f"{x(r):.1f},{y(z):.1f}" for r, z in pts)+(" Z" if close else "")
    out.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" fill-opacity="{op}"'+(f' stroke-dasharray="{dash}"' if dash else "")+'/>')
def box(r1, r2, z1, z2, fill, **k): poly([(r1, z1), (r2, z1), (r2, z2), (r1, z2)], fill, **k)
def circ(r, z, rad, fill, stroke="#1d2a33"): out.append(f'<circle cx="{x(r):.1f}" cy="{y(z):.1f}" r="{rad*S:.1f}" fill="{fill}" stroke="{stroke}"/>')
def text(px, py, s, size=15, anchor="start", col="#1d2a33", w="normal"):
    out.append(f'<text x="{px:.1f}" y="{py:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{col}" font-weight="{w}">{s}</text>')
def go(R, r): return sqrt(R*R-r*r)-165.74
def arc(R, a, b, n=60): return [(a+(b-a)*i/n, go(R, a+(b-a)*i/n)) for i in range(n+1)]
BODY, PLATE, CAP, GLASS, SIL, STEEL, ELEC, CELL, FRAME, PLEAT, SKIN = "#4a5560", "#7d8d99", "#b98a5a", "#cfe6ee", "#e0a0a0", "#9aa3a8", "#3f8f5f", "#e8c95a", "#8a6fb0", "#f4ecd2", "#ffd9a0"
out.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Helvetica, Arial, sans-serif">')
out.append('<defs><marker id="b" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#1f6fd0"/></marker>'
           '<marker id="o" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#d8561b"/></marker></defs>')
out.append(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
text(40, 44, "Concept D: one power module, dropped into a simple lid", 25, w="bold")
text(40, 70, "Half section through the axis, to scale (sizes in mm, from concept_D.md). Numbers in brackets are part numbers of the part list.", 15)
# ---- pans
for r, z in ((128, -73.0), (158, -69.4)):
    poly([(r-1.2, z), (r+1.2, z), (r+1.2, -88), (r-1.2, -88)], "none", stroke="#8a8a8a", dash="5 4")
# ---- glass, gasket, rim
poly(arc(172, 46, 140.5)+[(140.5, go(172, 140.5)), (138.7, go(169, 138.7))]+arc(169, 138.7, 46), GLASS)
poly([(54, go(172, 54)), (46, 0), (46, go(169, 46)), (54, go(169, 54)), (54, go(169, 54)-1.5), (44.5, go(169, 46)-1.5), (44.5, 1.5), (54, go(172, 54)+1.5)], SIL)
rim = [(123.5,-74.5),(124.8,-74.5),(126.0,-73.0),(134.5,-73.0),(135.7,-71.8),(144.5,-71.8),(145.7,-70.6),(153.8,-70.6),(155.0,-69.4),(162,-69.4),(163.4,-68.0),(162.8,-66.2),(152,-65.2),(145,-64.2),(138.6,-60.6),(138.0,-63.1),(140.5,-66.5),(138.7,-69.2),(136.0,-65.4),(134.3,-66.4),(134.8,-70.4),(123.5,-70.7)]
poly(rim, SIL)
# ---- cap (4)
cap = [(34.4, 7.5), (37.0, 7.5), (37.0, -13.2), (37.2, -14.0), (39.6, -14.0), (39.8, -13.3), (42, -13.5), (74, -17.9), (75.5, -16.9), (76.2, -17.3), (76.2, -18.8), (73.0, -19.6), (73.0, -27), (70.9, -27), (70.9, -19.2), (42, -15.1), (38, -14.9), (35.4, -13.6), (34.4, -11.5)]
poly(cap, CAP)
poly([(74.8, -17.2), (76.0, -17.1), (76.0, go(169, 76.0)), (74.8, go(169, 74.8))], CAP, op=.35, dash="3 2")
poly([(37.0, 1), (38.5, 1), (38.5, 4), (37.0, 4)], CAP)
# ---- basket (5), mesh (6)
poly([(74.65, -22.5), (74.65, -36.65), (50, -36), (41, -43), (0, -43), (0, -42), (40.6, -42), (49.6, -35), (73.65, -35.65), (73.65, -22.5)], STEEL)
for i in range(1, 6):
    a = i/6; r, z = 50.0-9*a, -36.0-7*a
    poly([(r-.5, z+1.6), (r+.5, z+2.2), (r+1.0, z-.6), (r, z-1.2)], "#ffffff", stroke="none")
box(71, 73.65, -32.0, -31.05, STEEL)
poly([(0, -34.3), (70, -34.3), (70, -34.9), (0, -34.9)], "#5c666c", stroke="none", op=.9)
# ---- cartridge (7, 8)
z1, z2, n = -31, -21.3, 11
pts = []
for i in range(n+1): pts += [(i*6.0, z1), (min(i*6.0+3, 67), z2)]
box(0, 67, z1, z2, PLEAT, stroke="none")
poly([p for p in pts if p[0] <= 67], "none", stroke="#a08a45", sw=5, close=False)
poly([(67.3, -21), (70.4, -21), (70.4, -29.5), (73.2, -29.5), (73.2, -31), (67.3, -31)], FRAME)
poly([(33.9, 0), (32.4, 0), (32.4, -21.3), (33.9, -21.3)], FRAME, op=.55)
box(0, 67.3, -21.3, -20.5, FRAME, op=.35, stroke="none")
circ(71.9, -28.25, 1.35, "#c23b3b"); circ(38.4, -13.15, .95, "#c23b3b")
# ---- grille plate (12)
bell = [(31-5*cos(radians(a)), 11+5*sin(radians(a))) for a in range(0, 91, 10)]
bell2 = [(31-3.8*cos(radians(a)), 11+3.8*sin(radians(a))) for a in range(90, -1, -10)]
poly([(37.2, 10.2), (37.2, -12.3), (39.6, -12.3), (39.6, 10.2), (60, 10.2), (60, 11.7), (31, 11.7)]+[(31, 14.8)]+[(31, 16)]+bell[::-1][1:]+[(26, 9.4), (37.2, 9.4)], PLATE)
for i in range(6): box(i*4.4, i*4.4+1.5, 9.4, 10.6, PLATE)
box(48, 53, 0.9, 10.2, PLATE, op=.45)
box(39.6, 44.3, -1.0, 8.5, PLATE, op=.25, dash="3 2")
# ---- body (11)
poly([(61.5, 0.3), (61.5, 18.45), (55.87, 15.2), (56.2, 11.7), (60, 11.7), (60, 2.0), (60.8, 0.3)], BODY)
poly([(55.87, 19.73), (61.5, 22.98), (61.3, 24.0), (59.5, 25.2), (56, 26.1), (40, 26.9), (28, 27.0), (24, 28.0), (22.3, 30.5), (22, 33), (22.3, 37.5), (24, 39.4), (43, 39.4), (46, 40.6), (47, 43.5), (47, 51.6), (45.3, 51.6), (45.3, 42.3), (44.2, 41.0), (11, 41.0), (11, 39.4), (20, 39.4), (20, 31.3), (0, 31.3), (0, 28.3), (14.4, 28.3), (14.4, 25.4), (26, 25.4), (40, 25.26), (52, 24.9)], BODY)
poly([(58.5, 16.72), (58.5, 21.25), (52.9+3.1, 19.8), (56, 15.27)], BODY, op=.35, dash="3 2")
# ---- wheel (13), motor (14)
poly([(40, 23.5), (40, 24.3), (13.7, 24.3), (13.7, 14.9), (3, 14.9), (3, 13.6), (15, 13.6), (15, 23.5)], "#6db3c9")
poly([(40, 23.5), (40, 17.0), (29, 17.0), (26.8, 19.5), (26.8, 23.5)], "#6db3c9", op=.4)
box(0, 13, 14.9, 28.3, "#c9ced2"); box(0, 11, 16.5, 26.0, "#a9754a", op=.55)
for r in (8.5,): box(r-1, r+1, 24.5, 31.3, "#222"); box(r-1.9, r+1.9, 31.3, 32.7, "#222")
box(5, 7, 12.5, 16.5, "#222"); box(4.2, 7.8, 11.9, 13.6, "#222")
# ---- head
box(1.2, 45, 41.0, 42.6, "#d9d9d9"); box(1.2, 35.7, 42.6, 48.0, CELL)
box(0, 1.0, 41.0, 48.0, BODY)
box(0, 44.2, 48.0, 49.0, ELEC)
box(0, 2.6, 49.0, 50.5, "#222"); box(41.6, 43.6, 49.0, 49.8, "#ffef9a"); box(17, 28, 49.0, 51.7, "#dfe3e6")
poly([(0, 50.6), (7.5, 50.6), (8.6, 52.0), (45.3, 52.0), (45.3, 51.6), (47, 51.6), (47, 52.8), (8.2, 52.8), (8.2, 54.0), (0, 54.0)], SKIN)
poly([(9.0, 52.8), (47, 52.8), (47, 53.4), (45.8, 54.2), (9.0, 54.2)], BODY)
poly([(30, 39.4), (31.5, 45.0), (33, 46.0), (47.0, 46.0)], "none", stroke="#c2185b", dash="6 4", close=False, sw=1.8)
# ---- bead (20)
circ(47.5, 22.4, 1.0, "#e02020")
poly([(47.5, 23.4), (47.5, 25.2)], "none", stroke="#e02020", sw=1.6, close=False)
# ---- axis
out.append(f'<line x1="{x(0)}" y1="{y(60)}" x2="{x(0)}" y2="{y(-50)}" stroke="#777" stroke-dasharray="14 4 3 4"/>')
text(x(0)-6, y(-50)+16, "axis", 13, "end", "#777")
# ---- air
def flow(pts, col, mk, sw=2.6):
    d = f"M{x(pts[0][0]):.1f},{y(pts[0][1]):.1f}"
    p = pts[1:]
    for i in range(0, len(p)-1, 2): d += f" Q{x(p[i][0]):.1f},{y(p[i][1]):.1f} {x(p[i+1][0]):.1f},{y(p[i+1][1]):.1f}"
    out.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" marker-end="url(#{mk})"/>')
B, O = "#1f6fd0", "#d8561b"
flow([(78, -3.0), (68, -0.5), (57, 3.5)], B, "b"); flow([(57, 5.5), (43, 7.5), (42.2, -4)], B, "b"); flow([(42.2, -6.5), (43, -11), (54, -11.2)], B, "b")
flow([(58, -12.0), (74, -14.8), (92, -23.5)], B, "b"); flow([(94, -25), (112, -36), (126, -54)], B, "b")
flow([(118, -62), (90, -64), (62, -47)], O, "o"); flow([(57, -50), (50, -44), (45.5, -37.2)], O, "o"); flow([(20, -38.5), (20, -36), (20, -32.2)], O, "o")
flow([(56, -20.2), (40, -18.2), (30.8, -14)], O, "o"); flow([(20, -18), (20, -5), (20, 7)], O, "o"); flow([(19.5, 12), (21, 19), (28, 20)], O, "o"); flow([(41.5, 19.5), (50, 16), (68, 26.0)], O, "o")
flow([(70, 27.2), (76, 30.6), (84, 35.2)], O, "o")
# ---- labels
L = [("Button and light: one soft skin (21)", 3, 53.6), ("Top cap (22)", 14, 53.9), ("Press switch on the board", 1.2, 49.8), ("One board (19)", 12, 48.5), ("Two flat cells in series (17)", 9, 45.5), ("Soft foam under the cells (18)", 5, 41.8),
     ("4 screws from above (15)", 8.5, 32.2), ("Motor (14)", 4, 21), ("Fan wheel, goes in from below (13)", 14.3, 17.5), ("2 wheel screws (16)", 6, 12.4), ("Grille plate with spigot (12)", 9.5, 10.0),
     ("Two filter posts: block the lock tabs (7)", 33.0, -4), ("Ring seal at the spigot foot (10)", 38.0, -13.2), ("Filter frame (7)", 10, -20.9), ("Pleated carbon filter (8)", 7, -26), ("Flame mesh disc (6)", 12, -34.6), ("Steel basket, holes in its slope (5)", 16, -42.6)]
R = [("Head and drum: one body (11)", 46.3, 47), ("Pink dashes: finger scoop, both sides", 45.5, 46.0), ("Exhaust heat bead, stops the fan (20)", 47.5, 22.4), ("Exhaust ring, 24 set-back vanes", 60.2, 21.9), ("Hole gasket: stock U-strip (3)", 53, -0.9),
     ("Glass dome (1)", 100, -26.8), ("Cap: chimney, slot floor, skirt (4)", 66, -17.4), ("Air slot 2.0, set by 12 ribs", 76.2, -16.1), ("Large ring seal (9)", 72.6, -28.3), ("Silicone rim with four steps (2)", 150, -67.5)]
def column(items, px, anchor, lo, hi, gap=29):
    items = sorted(items, key=lambda t: -t[2]); ys = [y(t[2]) for t in items]
    for _ in range(400):
        for i in range(len(ys)-1):
            d = gap-(ys[i+1]-ys[i])
            if d > 0: ys[i] -= d/2; ys[i+1] += d/2
        ys[0] = max(ys[0], lo); ys[-1] = min(ys[-1], hi)
    for (s, r, z), py in zip(items, ys):
        text(px, py+5, s, 15, anchor)
        kx = px+(8 if anchor == "end" else -8); bend = (X0-32) if anchor == "end" else px-30
        out.append(f'<polyline points="{kx:.1f},{py:.1f} {bend:.1f},{py:.1f} {x(r):.1f},{y(z):.1f}" fill="none" stroke="#1d2a33" stroke-width="0.8"/><circle cx="{x(r):.1f}" cy="{y(z):.1f}" r="2.2" fill="#1d2a33"/>')
column(L, X0-60, "end", 95, 720)
column(R, 1340, "start", 130, 760, 44)
# ---- dimensions
def vdim(r, za, zb, s, side=1):
    out.append(f'<line x1="{x(r)}" y1="{y(za)}" x2="{x(r)}" y2="{y(zb)}" stroke="#444" stroke-width="1"/>')
    for zz in (za, zb): out.append(f'<line x1="{x(r)-5}" y1="{y(zz)}" x2="{x(r)+5}" y2="{y(zz)}" stroke="#444"/>')
    text(x(r)+9*side, y((za+zb)/2)+5, s, 14, "start" if side > 0 else "end", "#444")
vdim(110, -73, 54.2, "")
text(x(110)+9, y(36), "127.2 above the rim of a 10 in pan", 14, col="#444"); text(x(110)+9, y(36)+18, "(123.6 on a 12.5 in pan; limit 133)", 14, col="#444")
out.append(f'<line x1="{x(47)}" y1="{y(54.2)}" x2="{x(111)}" y2="{y(54.2)}" stroke="#999" stroke-dasharray="3 3"/>')
text(x(128), y(-88)+18, "10 in pan", 13, "middle", "#666"); text(x(158), y(-88)+18, "12.5 in pan", 13, "middle", "#666")
def hdim(ra, rb, z, s):
    out.append(f'<line x1="{x(ra)}" y1="{y(z)}" x2="{x(rb)}" y2="{y(z)}" stroke="#444"/>')
    for rr in (ra, rb): out.append(f'<line x1="{x(rr)}" y1="{y(z)-5}" x2="{x(rr)}" y2="{y(z)+5}" stroke="#444"/>')
    text(x((ra+rb)/2), y(z)-6, s, 14, "middle", "#444")
hdim(0, 47, 57.5, "r 47")
hdim(0, 61.5, -52, "drum r 61.5"); hdim(0, 163.4, -94, "rim r 163.4")
# ---- key
kx, ky = 40, 960
text(kx, ky, "Air", 16, w="bold")
out.append(f'<line x1="{kx}" y1="{ky+22}" x2="{kx+50}" y2="{ky+22}" stroke="{B}" stroke-width="2.6" marker-end="url(#b)"/>'); text(kx+62, ky+27, "fresh air: under the drum, down the", 15); text(kx+62, ky+46, "centre, out of the 2 mm slot along the glass", 15)
out.append(f'<line x1="{kx}" y1="{ky+72}" x2="{kx+50}" y2="{ky+72}" stroke="{O}" stroke-width="2.6" marker-end="url(#o)"/>'); text(kx+62, ky+77, "fumes: basket, mesh, filter, fan, exhaust ring", 15)
# ---- insets
out.append(f'<rect x="{kx}" y="{ky+110}" width="{50*S}" height="5" fill="#1d2a33"/>'); text(kx, ky+135, "50 mm (main drawing)", 14)
# inset 1: head from below
cx, cy, k = 640, 1165, 2.35
def P2(px, py): return f"{cx+px*k:.1f},{cy-py*k:.1f}"
text(cx, cy-47*k-28, "Head from below", 16, "middle", w="bold")
out.append(f'<circle cx="{cx}" cy="{cy}" r="{47*k}" fill="#4a5560" stroke="#1d2a33"/>')
for sgn in (1, -1):
    a0 = radians(43)
    ptsA = [(30*cos(a)*1.0 if False else 45.6*cos(a), 45.6*sin(a)*sgn) for a in [a0+(pi-2*a0)*i/30 for i in range(31)]]
    ptsB = [(-33.3, 31.1*sgn), (-29, 30*sgn), (29, 30*sgn), (33.3, 31.1*sgn)]
    out.append('<path d="M'+" L".join(P2(*p) for p in ptsA+ptsB)+' Z" fill="#8d9aa5" stroke="#1d2a33"/>')
for sx in (-1, 1):
    x1 = 1 if sx > 0 else -35.7
    out.append(f'<rect x="{cx+x1*k:.1f}" y="{cy-26.5*k:.1f}" width="{34.7*k:.1f}" height="{53*k:.1f}" fill="none" stroke="#e8c95a" stroke-width="1.6" stroke-dasharray="6 4"/>')
out.append(f'<circle cx="{cx}" cy="{cy}" r="{22*k}" fill="#66727d" stroke="#1d2a33"/>'); text(cx, cy+5, "neck", 14, "middle", "#ffffff")
text(cx, cy-34.5*k, "scoop", 14, "middle"); text(cx, cy+38*k, "scoop", 14, "middle")
text(cx+47*k+14, cy-6, "yellow: the two", 14); text(cx+47*k+14, cy+12, "cells above", 14)
# inset 2: exhaust ring seen from the side
ex, ey, ek = 1130, 1180, 2.9
text(ex+62*ek, ey-54.2*ek+30, "Module from outside", 16, "middle", w="bold")
def E(px, py): return f"{ex+(px+62)*ek:.1f},{ey-(py)*ek:.1f}"
def ep(pts, fill, **kw): out.append('<path d="M'+" L".join(E(*p) for p in pts)+f' Z" fill="{fill}" stroke="#1d2a33" stroke-width="1"/>')
sh = 4
ep([(-61.5, .3-sh), (61.5, .3-sh), (61.5, 18.45-sh), (-61.5, 18.45-sh)], "#4a5560")
ep([(-61.5, 18.45-sh), (61.5, 18.45-sh), (61.5, 22.98-sh), (-61.5, 22.98-sh)], "#12181d")
for i in range(-11, 12):
    a = i*15/2*1.0; px = 59*sin(radians(i*15/2*1.0*1.0)) if False else 60.5*sin(radians(i*7.5))
    if i % 2 == 0: out.append(f'<line x1="{ex+(px+62)*ek:.1f}" y1="{ey-(18.6-sh)*ek:.1f}" x2="{ex+(px+62+1.2)*ek:.1f}" y2="{ey-(22.9-sh)*ek:.1f}" stroke="#7d8d99" stroke-width="{1.4*ek*max(.35,cos(radians(i*7.5))):.1f}"/>')
ep([(-61.5, 22.98-sh), (61.5, 22.98-sh), (59.5, 25.2-sh), (56, 26.1-sh), (26, 27-sh), (22, 31-sh), (22, 37-sh), (24, 39.4-sh), (43, 39.4-sh), (46, 40.6-sh), (47, 43.5-sh), (47, 51.6-sh), (-47, 51.6-sh), (-47, 43.5-sh), (-46, 40.6-sh), (-43, 39.4-sh), (-24, 39.4-sh), (-22, 37-sh), (-22, 31-sh), (-26, 27-sh), (-56, 26.1-sh), (-59.5, 25.2-sh)], "#4a5560")
ep([(-47, 51.6-sh), (47, 51.6-sh), (47, 52.8-sh), (-47, 52.8-sh)], "#ffd9a0"); ep([(-47, 52.8-sh), (47, 52.8-sh), (45.8, 54.2-sh), (-45.8, 54.2-sh)], "#4a5560")
text(ex+62*ek, ey+34, "lit line under the cap, dark exhaust ring with vanes, no screw and no other joint", 14, "middle")
out.append("</svg>")
open("/home/user/panhalo/proto/docs/r5/concept_D_section.svg", "w").write("\n".join(out))
