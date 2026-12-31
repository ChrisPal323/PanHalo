"""Draws R5_section.svg (half section, to scale) and R5_outside.svg (outside views, to scale) from R5_geom.py.
Run: python3 R5_draw.py   then render with a browser (see the end of this file)."""
from math import sqrt, pi, cos, sin, tan, radians, degrees
from R5_geom import *
HERE = __file__.rsplit('/', 1)[0] if '/' in __file__ else '.'
INK = "#1d2a33"
LOW, UPP, CAPC, GLASS, SIL, STEEL, ELEC, CELL, FRAME, PLEAT, GLOW, WHEEL = "#5d6b78", "#39434d", "#b98a5a", "#cfe6ee", "#d99a9a", "#9aa3a8", "#3f8f5f", "#e8c95a", "#8a6fb0", "#f4ecd2", "#ffd28a", "#6db3c9"
BLUE, ORANGE = "#1f6fd0", "#d8561b"
def zlow(r): return LIP_OUT[1] - (LIP_OUT[0]-r)*tan(radians(VENT_ANG))

class Page:
    def __init__(s, W, H, S, X0, Y0):
        s.W, s.H, s.S, s.X0, s.Y0 = W, H, S, X0, Y0
        s.o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Helvetica, Arial, sans-serif">',
               '<defs><marker id="b" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#1f6fd0"/></marker>'
               '<marker id="o" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L7,3 L0,6 Z" fill="#d8561b"/></marker></defs>',
               f'<rect width="{W}" height="{H}" fill="#ffffff"/>']
    def x(s, r): return s.X0 + r*s.S
    def y(s, z): return s.Y0 - z*s.S
    def poly(s, pts, fill, stroke=INK, sw=1.0, op=1, close=True, dash=None):
        d = "M" + " L".join(f"{s.x(r):.1f},{s.y(z):.1f}" for r, z in pts) + (" Z" if close else "")
        s.o.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" fill-opacity="{op}"' + (f' stroke-dasharray="{dash}"' if dash else "") + '/>')
    def box(s, r1, r2, z1, z2, fill, **k): s.poly([(r1, z1), (r2, z1), (r2, z2), (r1, z2)], fill, **k)
    def circ(s, r, z, rad, fill, stroke=INK): s.o.append(f'<circle cx="{s.x(r):.1f}" cy="{s.y(z):.1f}" r="{rad*s.S:.1f}" fill="{fill}" stroke="{stroke}"/>')
    def text(s, px, py, t, size=15, anchor="start", col=INK, w="normal"):
        s.o.append(f'<text x="{px:.1f}" y="{py:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{col}" font-weight="{w}">{t}</text>')
    def line(s, x1, y1, x2, y2, col="#444", sw=1, dash=None):
        s.o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}"' if dash else "") + '/>')
    def flow(s, pts, col, mk, sw=2.6):
        d = f"M{s.x(pts[0][0]):.1f},{s.y(pts[0][1]):.1f}"; p = pts[1:]
        for i in range(0, len(p)-1, 2): d += f" Q{s.x(p[i][0]):.1f},{s.y(p[i][1]):.1f} {s.x(p[i+1][0]):.1f},{s.y(p[i+1][1]):.1f}"
        s.o.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" marker-end="url(#{mk})"/>')
    def column(s, items, px, anchor, lo, hi, gap=27, size=14.5):
        items = sorted(items, key=lambda t: -t[2]); ys = [s.y(t[2]) for t in items]
        for _ in range(600):
            for i in range(len(ys)-1):
                d = gap - (ys[i+1]-ys[i])
                if d > 0: ys[i] -= d/2; ys[i+1] += d/2
            ys[0] = max(ys[0], lo); ys[-1] = min(ys[-1], hi)
        for (t, r, z), yy in zip(items, ys):
            s.text(px, yy+5, t, size, anchor)
            ex = px + (8 if anchor == "end" else -8)
            s.o.append(f'<polyline points="{ex:.1f},{yy:.1f} {ex + (26 if anchor == "end" else -26):.1f},{yy:.1f} {s.x(r):.1f},{s.y(z):.1f}" fill="none" stroke="{INK}" stroke-width="0.8"/><circle cx="{s.x(r):.1f}" cy="{s.y(z):.1f}" r="2.2" fill="{INK}"/>')
    def save(s, name):
        s.o.append("</svg>"); open(f"{HERE}/{name}", "w").write("\n".join(s.o))

# ======================================================================== SECTION
def section():
    p = Page(1900, 1420, 5.6, 470, 470)
    p.text(40, 44, "R5 design, revision B: half section through the axis, to scale", 25, w="bold")
    p.text(40, 70, "Sizes in mm, from R5_geom.py. Numbers in brackets are the part numbers of the part list in R5_DESIGN.md. Paler shapes stand beside the cutting plane.", 15)
    # pans
    for (pan, (a, b)), (s0, s1, zs) in list(zip(PANS.items(), SEATS))[::3]:
        p.poly([(a, zs), (b, zs), (b, -90), (a, -90)], "none", stroke="#8a8a8a", dash="5 4")
        p.text(p.x((a+b)/2), p.y(-90)+18, pan + " pan", 13, "middle", "#666")
    # glass, gasket, rim
    p.poly(arc(go, R_HOLE, R_EDGE) + [(138.7, gu(138.7))] + arc(gu, 138.7, R_HOLE), GLASS)
    p.poly([(GK_ROUT, go(GK_ROUT)), (R_HOLE, 0), (R_HOLE, gu(R_HOLE)), (GK_ROUT, gu(GK_ROUT)), (GK_ROUT, gu(GK_ROUT)-GK_T), (GK_RIN, gu(R_HOLE)-GK_T), (GK_RIN, GK_T), (GK_ROUT, go(GK_ROUT)+GK_T)], SIL)
    zbf = go(R_FEET) + GK_T + COL_H - COL_SQ                                                                                  # boss face = top of the squeezed spring column
    p.box(R_FEET-COL_OD/2, R_FEET+COL_OD/2, go(R_FEET)+GK_T-0.2, zbf, SIL, op=.75, dash="3 2")                                # spring column of the gasket, 3 places
    p.box(R_FEET-COL_ID/2, R_FEET+COL_ID/2, go(R_FEET)+GK_T+1.0, zbf, "#ffffff", op=.8, stroke="none")
    p.poly(RIM, SIL)
    # cap (4)
    zu = lambda r: slot_floor(r) - CAP_FLOOR_T
    cap = [(R_CHIM_I, Z_CHIM_TOP), (R_CHIM_O, Z_CHIM_TOP), (R_CHIM_O, -13.5), (38.9, -13.5), (38.9, -14.7), (41.9, -14.7), (41.9, -13.5), (42, -13.5), (74, slot_floor(74)), (R_NOZ, Z_NOZ_LIP), (76.2, -17.2), (76.2, -19.6),
           (R_SKIRT_O, -20.4), (R_SKIRT_O, Z_SKIRT_END), (R_SKIRT_I, Z_SKIRT_END), (R_SKIRT_I, zu(R_SKIRT_I)), (44, zu(44)), (44, -16.5), (36.6, -16.5), (R_CHIM_I, -15.7)]
    p.poly([(44, zu(44)), (67, zu(67)), (67, zu(67)-2.0), (46, zu(46)-4.0), (44, zu(44)-4.0)], CAPC, op=.35, dash="3 2")       # stiffening rib
    p.poly(cap, CAPC)
    p.poly([(74.8, -17.25), (76.0, -17.1), (76.0, gu(76.0)), (74.8, gu(74.8))], CAPC, op=.4, dash="3 2")                      # nozzle rib
    p.box(R_CHIM_O, R_CHIM_O+LUG_PROUD, Z_SPIG_END+SHELF, Z_SPIG_END+SHELF+LUG_H, CAPC)                                                                   # bayonet lug
    p.box(R_CHIM_O-0.2, R_CHIM_O+TOOTH_PROUD, 1.0, 4.0, CAPC, op=.6)                                                         # lock tooth
    p.box(R_CHIM_I-LEDGE, R_CHIM_I, 0.0, 1.5, CAPC, op=.6)                                                                   # ledge on the tab: the post's end meets it if the tab leans in
    p.box(R_CHIM_I-EAR, R_CHIM_I, 4.5, 7.5, CAPC, op=.45, dash="3 2")                                                        # ear to pull the tab
    p.box(R_SKIRT_O, R_SKIRT_O+1.3, -25.6, -24.2, CAPC, op=.7)                                                               # pip of the cap in the basket's slot
    # basket (5), mesh (6)
    ri = R_BK_O - BK_T
    p.poly([(R_BK_O, Z_BK_TOP), (R_BK_O, -36.9), (R_CONE_O, -36.2), (R_CONE_I, Z_CONE_END-0.2), (R_CONE_I, Z_BK_DISH), (0, Z_BK_DISH), (0, Z_BK_DISH+BK_T), (R_CONE_I-BK_T, Z_BK_DISH+BK_T), (R_CONE_I-BK_T, Z_CONE_END+0.9), (R_CONE_O-0.5, -35.0), (ri, -35.7), (ri, Z_BK_TOP)], STEEL)
    for i in range(1, 6):
        a = i/6; r, z = 50.0-9*a, -36.0-7*a
        p.poly([(r-.5, z+1.4), (r+.6, z+2.0), (r+1.0, z-.8), (r, z-1.4)], "#ffffff", stroke="none")
    p.box(71.4, ri, -32.8, -31.75, STEEL)
    p.box(ri, R_BK_O, -26.0, -23.8, "#ffffff", op=.85, stroke="none")                                                         # slot through the basket wall
    p.poly([(0, -34.3), (70, -34.3), (70, -34.9), (0, -34.9)], "#5c666c", stroke="none", op=.9)
    # cartridge (7, 8)
    z2, z1 = Z_PACK_TOP, Z_PACK_TOP - PACK_H
    pts = []
    for i in range(12): pts += [(i*6.0, z1), (min(i*6.0+3, R_PACK), z2)]
    p.box(0, R_PACK, z1, z2, PLEAT, stroke="none")
    p.poly([q for q in pts if q[0] <= R_PACK], "none", stroke="#a08a45", sw=5, close=False)
    p.poly([(67.3, z2+0.3), (70.4, z2+0.3), (70.4, Z_FRAME_FLANGE_TOP), (73.2, Z_FRAME_FLANGE_TOP), (73.2, z1), (67.3, z1)], FRAME)
    p.box(0, 67.3, z2, z2+BEAM_H, FRAME, op=.3, dash="3 2")                                                                 # cross beam
    p.poly([(POST_R, Z_POST_TOP), (POST_R-POST_T, Z_POST_TOP), (POST_R-POST_T, z2), (POST_R, z2)], FRAME, op=.75)
    p.poly([(POST_R-POST_T, Z_POST_TOP-1.0), (POST_R-POST_T-POST_RIB_D, Z_POST_TOP-5.0), (POST_R-POST_T-POST_RIB_D, z2), (POST_R-POST_T, z2)], FRAME, op=.45)
    p.circ(72.2, -28.5, 1.55, "#c23b3b"); p.circ(72.2, -28.5, 0.95, "#ffffff", "#c23b3b"); p.circ(40.4, -13.5, 1.2, "#c23b3b"); p.circ(40.4, -13.5, 0.7, "#ffffff", "#c23b3b")
    # lower body (10)
    a4 = [(R_BELL-4*sin(radians(a)), 16-4*cos(radians(a))) for a in range(0, 91, 10)]
    a5 = [(R_BELL-5*sin(radians(a)), 16-5*cos(radians(a))) for a in range(90, -1, -10)]
    low = [(R_DRUM, Z_FOOT), LIP_OUT, LIP_IN, (56.2, Z_DECK1), (38, Z_DECK1), (38, 12.0)] + a4 + a5 + [(36.0, 11.0), (36.0, Z_GR0), (R_SPIG_I, Z_GR0), (R_SPIG_I, Z_SPIG_END), (R_FLANGE, Z_SPIG_END), (R_FLANGE, Z_SPIG_END+FLANGE_H), (R_SPIG_O, Z_SPIG_END+FLANGE_H+1.0), (R_SPIG_O, Z_DECK0), (60, Z_DECK0), (60, 2.0), (60.8, Z_FOOT)]
    zf = zbf
    p.poly([(R_FEET-D_FOOT/2, zf-1.0), (R_FEET-4.5, zf-1.0), (R_FEET-4.5, zf), (R_FEET+4.5, zf), (R_FEET+4.5, zf-1.0), (R_FEET+D_FOOT/2, zf-1.0), (R_FEET+D_FOOT/2, Z_DECK0), (R_FEET-D_FOOT/2, Z_DECK0)], LOW, op=.4, dash="3 2")       # boss with a recess for the column
    p.poly([(24, Z_GR0), (36, Z_GR0), (36, 11.0), (27.2, 11.0), (24, Z_GR1)], LOW, op=.4, dash="3 2")                         # outer grille band: 36 radial ribs joined to the bellmouth
    p.poly([(R_SPIG_O, -12.3), (R_SPIG_O+1.2, -12.3), (R_SPIG_O+1.2, -6.5), (R_SPIG_O, -6.5)], LOW, op=.4, dash="3 2")                           # lug housing
    p.poly([(VANE_R0, zlow(VANE_R0)), (VANE_R1, zlow(VANE_R1)), (VANE_R1, zlow(VANE_R1)+DZ_VENT+0.8), (VANE_R0, zlow(VANE_R0)+DZ_VENT+0.8)], LOW, op=.45, dash="3 2")   # vane
    p.poly(low, LOW)
    for i in range(6): p.box(i*4.4, i*4.4+1.5, Z_GR0, Z_GR1, LOW)
    p.box(35.0, 36.0, Z_GR0, Z_GR1, LOW, stroke="none")
    # upper body (11)
    upp = [UP_IN, UP_OUT, (61.3, 24.7), (59.5, 25.8), (56, 26.5), (50, 27.5), (44, Z_DRUM_TOP), (28, Z_DRUM_TOP), (24.6, 28.8), (22.4, 31.0), (R_NECK, 33.5), (22.3, 37.1), (24, Z_HEAD_UNDER), (26.5, Z_HEAD_UNDER+0.3), (30, Z_HEAD_UNDER+2.2), (33, SCOOP_ROOF-0.9), (36, SCOOP_ROOF), (45.2, SCOOP_ROOF),
           (R_HEAD, SCOOP_ROOF+1.6), (R_HEAD, Z_WALL_TOP),
           (R_BOWL, Z_WALL_TOP), (R_BOWL, Z_BOARD0), (43.6, Z_BOARD0), (43.6, SCOOP_ROOF+1.6), (36, SCOOP_ROOF+1.6), (32.5, SCOOP_ROOF+0.6), (29.4, Z_FLOOR), (R_FLOOR_HOLE, Z_FLOOR), (20, 31.3), (0, 31.3), (0, Z_MOT1), (14.4, Z_MOT1), (14.4, 25.4), (26, 25.4), (40, 25.3), (52, 25.0)]
    p.poly([(24, Z_HEAD_UNDER), (43, Z_HEAD_UNDER), (46, 40.2), (R_HEAD, 43.1)], "none", stroke="#c2185b", dash="6 4", close=False, sw=1.8)     # head underside at front and back
    p.poly([(R_FLOOR_HOLE, Z_FLOOR), (36.5, Z_FLOOR), (36.5, Z_FLOOR-1.6), (R_FLOOR_HOLE+1, Z_FLOOR-1.6)], "none", stroke="#c2185b", dash="2 3", close=False, sw=1.4)   # wire trench at the back
    p.poly([(R_FEET-3.5, Z_DECK1), (R_FEET+3.5, Z_DECK1), (R_FEET+3.5, 25.0), (R_FEET-3.5, 25.0)], UPP, op=.3, dash="3 2")                       # post
    p.box(R_FEET-1.3, R_FEET+1.3, zf+2.5, zf+16.5, "#222", op=.55, stroke="none"); p.box(R_FEET-2.8, R_FEET+2.8, zf+0.3, zf+2.5, "#222", op=.55, stroke="none")   # body screw, head sunk in the boss
    p.poly(upp, UPP)
    # wheel (12), motor (13), screws
    p.poly([(R_WHEEL, 23.5), (R_WHEEL, Z_WH1), (13.7, Z_WH1), (13.7, Z_MOT0), (3.6, Z_MOT0), (3.6, Z_WH0), (15, Z_WH0), (15, 23.5)], WHEEL)
    p.poly([(R_WHEEL, 23.5), (R_WHEEL, 14.6), (30.6, 14.4), (27.0, 18.5), (27.0, 23.5)], WHEEL, op=.4)
    p.poly([(R_WHEEL, 14.6), (R_WHEEL, 13.6), (30.6, 13.4), (29.6, 13.4), (29.6, 14.4)], WHEEL)
    p.box(0, R_MOTOR, Z_MOT0, Z_MOT1, "#c9ced2"); p.box(0, 11, 16.5, 26.0, "#a9754a", op=.55)
    p.box(5, 7, 24.5, 31.3, "#222"); p.box(4.1, 7.9, 31.3, 32.7, "#222")
    p.box(1.7, 3.3, 12.6, 16.5, "#222"); p.box(1.0, 3.6, 11.9, 13.6, "#222")
    # head contents
    p.box(0.6, 28.4, Z_FLOOR, Z_FLOOR+PAD_SQ, "#d9d9d9"); p.box(0.6, 28.0, Z_FLOOR+PAD_SQ, Z_FLOOR+PAD_SQ+CELL_T_NEW, CELL)
    p.box(0, 44.0, Z_BOARD0, Z_BOARD1, ELEC)
    p.box(0, 2.6, Z_BOARD1, Z_BOARD1+1.5, "#222"); p.box(40.4, 42.4, Z_BOARD1, Z_BOARD1+0.8, "#ffef9a"); p.box(17, 28, Z_BOARD1, Z_BOARD1+2.7, "#dfe3e6")
    p.box(44.0, 45.0, 49.3, Z_SEAL0+0.0, UPP, op=.35, dash="3 2"); p.box(45.0, 45.8, 49.3, 50.3, UPP, op=.35, dash="3 2")     # cap leg and pocket
    zb = Z_TOP - BUTTON_RECESS
    seal = [(0, zb), (5.0, zb), (5.0, Z_SEAL0+0.6), (7.0, Z_SEAL0+0.6), (7.2, Z_CAP0), (R_TOPCAP, Z_CAP0), (R_TOPCAP, Z_TOP), (R_CHAMF_TOP, Z_TOP), (R_HEAD, Z_WALL_TOP), (R_BOWL, Z_WALL_TOP), (R_BOWL, Z_SEAL0), (7.0, Z_SEAL0), (5.0, Z_SEAL0), (5.0, Z_SEAL0+0.2), (2.6, Z_SEAL0+0.2), (2.6, Z_BOARD1+1.6), (0, Z_BOARD1+1.6)]
    p.poly(seal, GLOW)
    p.poly([(7.2, Z_CAP0), (R_TOPCAP, Z_CAP0), (R_TOPCAP, Z_TOP), (7.6, Z_TOP)], UPP)
    # bead (21)
    p.circ(43.3, 22.9, 1.0, "#e02020"); p.poly([(43.3, 23.9), (43.3, 25.7), (17.0, 26.1), (17.0, 33.5)], "none", stroke="#e02020", sw=1.6, close=False)
    # axis
    p.line(p.x(0), p.y(62), p.x(0), p.y(-52), "#777", 1, "14 4 3 4"); p.text(p.x(0)-6, p.y(-52)+16, "axis", 13, "end", "#777")
    # air
    B, O = BLUE, ORANGE
    p.flow([(80, -3.5), (69, -1.0), (57, 3.2)], B, "b"); p.flow([(57, 5.4), (43.5, 7.6), (42.1, -3.5)], B, "b"); p.flow([(42.1, -6.0), (43, -10.6), (54, -10.9)], B, "b")
    p.flow([(58, -11.6), (74, -14.4), (93, -23.5)], B, "b"); p.flow([(95, -25), (113, -36), (126, -54)], B, "b")
    p.flow([(118, -62), (90, -64), (62, -47.5)], O, "o"); p.flow([(57, -50.5), (50, -45), (45.5, -37.6)], O, "o"); p.flow([(20, -38.8), (20, -36.5), (20, -33.0)], O, "o")
    p.flow([(58, -19.6), (42, -18.9), (30.5, -14)], O, "o"); p.flow([(20, -18), (20, -5), (20, 6.6)], O, "o"); p.flow([(21.5, 11.5), (22.5, 19.5), (28.5, 20.2)], O, "o"); p.flow([(41.5, 19.6), (50, 16.2), (67.5, 26.3)], O, "o")
    p.flow([(69.5, 27.5), (76, 31.2), (84, 35.8)], O, "o")
    # labels
    L = [("Soft button, 0.6 below the top (22)", 3, 53.3), ("Top cap, hooked, no screw (23)", 20, 53.6), ("Press switch on the board", 1.3, 50.0), ("One board, parts on top only (20)", 12, 48.5),
         ("Two-cell pack, 7.4 V, 1.4 free to swell (18)", 9, 44.5), ("Foil-faced pad, sticky both sides (19)", 6, 40.9), ("4 motor screws, under the pack (15)", 6, 32.2), ("Motor (14)", 4, 21),
         ("Fan wheel dia 80 (13)", 14.3, 18.5), ("2 wheel screws (16)", 2.5, 12.4), ("Finger grille, part of the lower body", 9.6, 9.6),
         ("Ear to pull the lock tab, 2 places", 32.2, 6.0), ("Ledge on the tab: stops the post if the lock is open", 33.6, 0.8), ("T-shaped filter post behind the lock tab (7)", 31.7, -6), ("Lug of the cap on a 2.0 shelf, 3 places", 37.5, -9.2), ("Cross beam of the frame: carries the posts, is the handle (7)", 12, -19.5),
         ("Pleated filter with carbon (8)", 9, -27), ("Flame mesh, clipped into the basket (6)", 14, -34.6), ("Steel basket: 48 slots in its slope; fat dish 10 ml (5)", 18, -43.9)]
    R = [("Lit 45 degree edge: glow seal (22)", 45.6, 52.6), ("USB-C: at the back, under the lit edge", 46.9, 49.6), ("Upper body: roof, neck, head (12)", 46.5, 46.0), ("Raised side of the head, left and right: 16.2 for the fingers", 40, 44.0), ("Pink dashes: head underside at front and back (11.2); wire trench", 45.2, 39.8),
         ("Roof 2.4 thick; bead wires sealed in a groove under it", 34, 26.6), ("Heat bead: stops the fan in a fire (21)", 43.3, 22.9), ("Exhaust: 4.5 wide, 30 degrees up, 36 vanes", 60.6, 21.2), ("Body screw, head sunk in a boss, 3 places (17)", 49.6, 9.0), ("Hollow spring column of the gasket, 3 places", 53.6, 4.0), ("Lower body: skirt, deck, vanes, tube (11)", 61.0, 8.0), ("Fresh air in: gap 5 under the drum", 63, -2.6),
         ("Hole gasket: one cast silicone ring (3)", 53, -1.9), ("Seal tube 3 x 2 under the tube-end flange (10)", 40.4, -13.5), ("Glass dome, r4 drawing (1)", 100, -26.8), ("Cap: chimney, slot floor, 12 ribs (4)", 62, -17.0), ("Air nozzle 2.0 on the glass", 76.1, -16.0),
         ("Seal tube 4 x 3 on the cartridge (9)", 72.2, -28.5), ("Basket turns onto 3 pips of the cap", 74.3, -24.9), ("Silicone rim, four seats (2)", 150, -67.2)]
    p.column(L, p.X0-70, "end", 100, 800)
    p.column(R, 1385, "start", 140, 830, 36)
    # dimensions
    def vdim(r, za, zb, lines, side=1):
        p.line(p.x(r), p.y(za), p.x(r), p.y(zb))
        for zz in (za, zb): p.line(p.x(r)-5, p.y(zz), p.x(r)+5, p.y(zz))
        for i, t in enumerate(lines): p.text(p.x(r)+9*side, p.y((za+zb)/2)+5+18*i, t, 14, "start" if side > 0 else "end", "#444")
    vdim(112, -73, Z_TOP, [])
    p.text(p.x(112)-10, p.y(-73)-26, f"{Z_TOP+SEAT:.1f} above the rim of a 10 in pan", 14, "end", "#444"); p.text(p.x(112)-10, p.y(-73)-8, "123.6 on a 12.5 in pan; limit 133", 14, "end", "#444")
    p.line(p.x(47), p.y(Z_TOP), p.x(113), p.y(Z_TOP), "#999", 1, "3 3")
    p.line(p.x(124), p.y(-73), p.x(113), p.y(-73), "#999", 1, "3 3")
    def hdim(ra, rb, z, t):
        p.line(p.x(ra), p.y(z), p.x(rb), p.y(z))
        for rr in (ra, rb): p.line(p.x(rr), p.y(z)-5, p.x(rr), p.y(z)+5)
        p.text(p.x((ra+rb)/2), p.y(z)-6, t, 14, "middle", "#444")
    hdim(0, R_HEAD, 58.0, "head r 47"); hdim(0, R_DRUM, -52.5, "drum r 61.5"); hdim(0, 163.4, -97, "rim r 163.4"); hdim(R_NECK, R_HEAD, 33.6, "overhang 25")
    # key and scale
    kx, ky = 40, 1040
    p.text(kx, ky, "Air", 16, w="bold")
    p.o.append(f'<line x1="{kx}" y1="{ky+22}" x2="{kx+50}" y2="{ky+22}" stroke="{B}" stroke-width="2.6" marker-end="url(#b)"/>'); p.text(kx+62, ky+27, "fresh room air: in under the drum, down the ring round the tube,", 15); p.text(kx+62, ky+46, "out of the 2.0 nozzle, along the inside of the glass", 15)
    p.o.append(f'<line x1="{kx}" y1="{ky+74}" x2="{kx+50}" y2="{ky+74}" stroke="{O}" stroke-width="2.6" marker-end="url(#o)"/>'); p.text(kx+62, ky+79, "fumes: basket slots, mesh, filter, chimney, fan, out through the vanes", 15)
    p.o.append(f'<rect x="{kx}" y="{ky+112}" width="{50*p.S}" height="5" fill="{INK}"/>'); p.text(kx, ky+137, "50 mm", 14)
    p.text(kx, ky+175, "Colours: dark grey = upper body, mid grey = lower body, brown = cap, steel grey = basket,", 14); p.text(kx, ky+194, "violet = filter frame, pink = silicone, green = board, yellow = cells, orange = glow seal, red = seal tubes and heat bead.", 14)
    # inset: head from below
    cx, cy, k = 900, 1215, 2.3
    p.text(cx, cy-47*k-30, "Head from below (scale 0.41 of the main view)", 15, "middle", w="bold")
    p.o.append(f'<circle cx="{cx}" cy="{cy}" r="{47*k}" fill="{UPP}" stroke="{INK}"/>')
    for sg in (1, -1):
        A0 = radians(48)
        ptsA = [(sg*44.4*cos(a), 44.4*sin(a)) for a in [-A0+2*A0*i/30 for i in range(31)]]
        ptsB = [(sg*30, 33.0), (sg*30, -33.0)]
        p.o.append('<path d="M' + " L".join(f"{cx+px*k:.1f},{cy-py*k:.1f}" for px, py in ptsA+ptsB) + f' Z" fill="#8d9aa5" stroke="{INK}"/>')
    p.o.append(f'<rect x="{cx-28*k:.1f}" y="{cy-34.5*k:.1f}" width="{56*k:.1f}" height="{69*k:.1f}" fill="none" stroke="{CELL}" stroke-width="1.8" stroke-dasharray="6 4"/>')
    p.line(cx-28*k, cy, cx+28*k, cy, CELL, 1.4, "6 4")
    p.o.append(f'<circle cx="{cx}" cy="{cy}" r="{R_NECK*k}" fill="#66727d" stroke="{INK}"/>'); p.text(cx, cy+5, "neck", 13, "middle", "#ffffff")
    p.o.append(f'<rect x="{cx-6.5*k:.1f}" y="{cy-36.5*k:.1f}" width="{13*k:.1f}" height="{16*k:.1f}" fill="#66727d" stroke="{INK}"/>')
    p.o.append(f'<rect x="{cx+9*k:.1f}" y="{cy-42.2*k:.1f}" width="{3.2*k:.1f}" height="{1.6*k:.1f}" fill="#111"/>')
    p.line(cx-10, cy-30*k, cx-47*k-10, cy-52, INK, .8); p.text(cx-47*k-14, cy-56, "swell 1.6 for the wire trench", 13, "end")
    p.line(cx+10.6*k, cy-41.4*k, cx+47*k+10, cy-74, INK, .8); p.text(cx+47*k+14, cy-70, "slot for the latch tool", 13)
    p.text(cx-47*k-14, cy+5, "raised side", 13, "end"); p.line(cx-47*k-10, cy, cx-38*k, cy, INK, .8); p.line(cx+47*k+10, cy+24, cx+38*k, cy+8, INK, .8); p.text(cx+47*k+14, cy+30, "raised side", 13)
    p.o.append(f'<rect x="{cx-4.7*k:.1f}" y="{cy-47*k-3:.1f}" width="{9.4*k:.1f}" height="7" fill="#111"/>'); p.text(cx+16, cy-47*k-8, "USB-C (back)", 13)
    p.text(cx+47*k+16, cy-30, "yellow dashes: the two", 13); p.text(cx+47*k+16, cy-13, "cells above the floor", 13)
    # inset: lock
    lx, ly = 1250, 1090
    p.text(lx, ly, "Why the lock cannot be left open unnoticed", 15, w="bold")
    for i, t in enumerate(["1. The cap goes into the tube one way only (3 lugs, unevenly spaced)", "   and turns 20 degrees. The lugs carry the load.", "2. At the end of the turn two teeth on spring tabs click outward",
                           "   into windows of the tube. Now the tabs stand flush.", "3. The filter's two T-shaped posts slide up 0.5 behind the tabs.", "   A tab needs 2.0 to open and has 0.5: the lock stays shut.",
                           "4. Cap not fully turned: each tab leans 1.9 inward and its ledge", "   stands 1.4 over the end of the post. The filter stays 4.2 proud", "   and the basket cannot go on. To open: filter out, pull both ears."]):
        p.text(lx, ly+26+19*i, t, 14)
    p.save("R5_section.svg")

# ======================================================================== OUTSIDE
def outside():
    p = Page(1900, 1560, 3.6, 1010, 500)
    GR, GR2, DARK, RIMC, LIT = "#4a4f55", "#3d4247", "#15181b", "#43474c", "#ffd9a0"
    p.text(40, 44, "R5 design, revision B: outside, to scale", 25, w="bold")
    p.text(40, 70, "Front view on an 11 in pan, top view, and the exhaust band enlarged. Graphite bodies and rim, clear glass, warm-white lit edge. No screw, cap or plug on any outside face.", 15)
    X = p.x; Y = p.y
    # pan (11 in), dashed
    zs = SEATS[1][2]
    p.poly([(-140.5, zs), (-140.5, zs-50), (-118, zs-55), (118, zs-55), (140.5, zs-50), (140.5, zs)], "#f1f1f1", stroke="#9a9a9a", dash="6 4")
    p.poly([(140.5, zs-8), (212, zs-3), (214, zs-10), (140.5, zs-17)], "#f1f1f1", stroke="#9a9a9a", dash="6 4")
    p.text(X(0), Y(zs-55)+18, "11 in pan, dashed (not part of the lid)", 13, "middle", "#777")
    # things seen through the glass
    p.poly([(-76.2, -17.2), (76.2, -17.2), (76.2, -20), (75.2, -22.5), (75.2, -36.9), (50, -36.2), (41, -43), (41, -44.5), (-41, -44.5), (-41, -43), (-50, -36.2), (-75.2, -36.9), (-75.2, -22.5), (-76.2, -20)], "#9aa3a8", stroke="#7d868b", op=.55)
    p.poly([(-76.2, -17.2), (76.2, -17.2), (73.6, -22.5), (-73.6, -22.5)], GR, stroke="none", op=.55)
    # glass
    g = arc(go, -R_EDGE, R_EDGE, 120)
    p.poly(g + [(R_EDGE, -66.5), (-R_EDGE, -66.5)], GLASS, stroke="#8fb3c0", op=.55)
    p.poly(arc(go, -120, -70, 30), "none", stroke="#ffffff", sw=3, close=False)
    # rim
    half = [(138.6, -60.6), (145, -64.2), (152, -65.2), (162.8, -66.2), (163.4, -68.0), (162.5, -69.4), (154.7, -69.4), (153.5, -70.6), (145.0, -70.6), (143.8, -71.8), (134.0, -71.8), (132.8, -73.0), (120.5, -73.0), (120.3, -74.5), (119.0, -74.5)]
    p.poly(half + [(-r, z) for r, z in half[::-1]], RIMC)
    p.poly([(-140.5, zs), (-140.5, zs-6), (140.5, zs-6), (140.5, zs)], "#f1f1f1", stroke="none", op=.75)      # the inner steps sit inside the pan
    p.line(X(-140.5), Y(zs), X(140.5), Y(zs), "#9a9a9a", 1, "6 4")
    # drum
    p.poly([(-R_DRUM, Z_FOOT), (R_DRUM, Z_FOOT), (R_DRUM, LIP_OUT[1]), (-R_DRUM, LIP_OUT[1])], GR)
    p.poly([(-R_DRUM, LIP_OUT[1]), (R_DRUM, LIP_OUT[1]), (R_DRUM, UP_OUT[1]), (-R_DRUM, UP_OUT[1])], DARK)
    for i in range(-8, 9):
        th = radians(i*10); xx = VANE_R1*sin(th); w = max(0.5, VANE_T*abs(cos(th)))
        p.box(xx-w/2, xx+w/2, LIP_OUT[1]+0.9, UP_OUT[1]-0.4, "#5a6068", stroke="none")
    sh = [(R_DRUM, UP_OUT[1]), (61.3, 24.7), (59.5, 25.8), (56, 26.5), (50, 27.5), (44, Z_DRUM_TOP), (28, Z_DRUM_TOP), (24.6, 28.8), (22.4, 31.0), (R_NECK, 33.5), (22.3, 37.1), (24, Z_HEAD_UNDER)]
    p.poly(sh + [(-r, z) for r, z in sh[::-1]], GR)
    # head with raised edges at the two scoops (left and right)
    def edge(xv):
        ph = degrees(__import__('math').acos(min(1, abs(xv)/R_HEAD)))
        return Z_HEAD_UNDER + (SCOOP_EDGE_RISE*cos(radians(ph*90/48))**2 if ph < 48 else 0)
    xs = [-R_HEAD + i*2*R_HEAD/80 for i in range(81)]
    p.poly([(xv, edge(xv)+ (1.2 if abs(xv) > 46.5 else 0)) for xv in xs] + [(R_HEAD, Z_WALL_TOP), (-R_HEAD, Z_WALL_TOP)], GR2)
    p.poly([(-R_HEAD, Z_WALL_TOP), (R_HEAD, Z_WALL_TOP), (R_CHAMF_TOP, Z_TOP), (-R_CHAMF_TOP, Z_TOP)], LIT, stroke="#c9a56a")
    p.poly([(-R_HEAD, 0.3-go(R_DRUM)*0), (-R_HEAD, 0.3)], "none")
    # dimension lines
    p.line(X(190), Y(zs), X(190), Y(Z_TOP)); p.line(X(185), Y(zs), X(195), Y(zs)); p.line(X(185), Y(Z_TOP), X(195), Y(Z_TOP)); p.line(X(48), Y(Z_TOP), X(190), Y(Z_TOP), "#999", 1, "3 3")
    p.text(X(190)+10, Y(20), f"{Z_TOP-zs:.1f} above the pan rim", 14, col="#444"); p.text(X(190)+10, Y(20)+18, "(r4: 127.6; limit 133)", 14, col="#444")
    for (a, b, z, t) in ((-R_HEAD, R_HEAD, 62, "head dia 94"), (-163.4, 163.4, -88, "rim dia 326.8")):
        p.line(X(a), Y(z), X(b), Y(z)); p.line(X(a), Y(z)-5, X(a), Y(z)+5); p.line(X(b), Y(z)-5, X(b), Y(z)+5); p.text(X(0), Y(z)-6, t, 14, "middle", "#444")
    p.line(X(-R_DRUM), Y(-10), X(R_DRUM), Y(-10), "#444"); p.line(X(-R_DRUM), Y(-10)-5, X(-R_DRUM), Y(-10)+5); p.line(X(R_DRUM), Y(-10)-5, X(R_DRUM), Y(-10)+5); p.text(X(0), Y(-10)+18, "drum dia 123", 14, "middle", "#444")
    # callouts, left column
    C = [(["LIGHT: the 45 degree edge glows all round.", "One third, two thirds, full ring = Low, Medium, High."], -45.5, 52.7),
         (["GRIP: the underside of the head rises 5 at left and", "right: 16 of finger height there, 11 elsewhere."], -44.5, 43.6),
         (["Slim neck, dia 44: 25 of overhang for the fingers."], -22.2, 34),
         (["AIR OUT: one dark band, 5.2 high, with 36 equal", "vanes set back 3. The body joint hides in it."], -61.3, 21.0),
         (["AIR IN: an even gap of 5 between drum and glass."], -62.5, -2.6),
         (["Basket in plain steel, seen through the glass."], -70, -30),
         (["RIM: one graphite silicone part with four seats,", "for pans of 10 to 12.5 in."], -160, -67.5)]
    ys = [150, 225, 300, 360, 470, 560, 650]
    for (lines, r, z), yy in zip(C, ys):
        for i, t in enumerate(lines): p.text(40, yy+5+18*i, t, 14.5)
        yl = yy + 18*(len(lines)-1) + 12
        p.o.append(f'<polyline points="{X(r):.1f},{Y(z):.1f} 400,{yl:.1f} 40,{yl:.1f}" fill="none" stroke="{INK}" stroke-width="0.8"/><circle cx="{X(r):.1f}" cy="{Y(z):.1f}" r="2.4" fill="{INK}"/>')
    p.o.append(f'<rect x="1640" y="150" width="{50*p.S}" height="5" fill="{INK}"/>'); p.text(1640, 176, "50 mm (front view)", 14)
    # ---- top view
    cx, cy, k = 330, 1270, 1.2
    p.text(cx+40, cy-163.4*k-32, "Top view", 16, "middle", w="bold")
    def c(r, fill, stroke=INK, op=1, sw=1): p.o.append(f'<circle cx="{cx}" cy="{cy}" r="{r*k:.1f}" fill="{fill}" stroke="{stroke}" fill-opacity="{op}" stroke-width="{sw}"/>')
    c(163.4, RIMC); c(138.6, "#ffffff", "none"); c(138.6, GLASS, "#8fb3c0", .6); c(76.2, "#9aa3a8", "#7d868b", .45); c(R_DRUM, GR); c(R_HEAD, GR2)
    # lit ring: two thirds lit (Medium)
    def ring_seg(a0, a1, col):
        ro, ri = R_HEAD, R_CHAMF_TOP
        f = lambda r, a: f"{cx + r*k*sin(radians(a)):.1f},{cy - r*k*cos(radians(a)):.1f}"
        large = 1 if a1-a0 > 180 else 0
        p.o.append(f'<path d="M{f(ro,a0)} A{ro*k:.1f},{ro*k:.1f} 0 {large} 1 {f(ro,a1)} L{f(ri,a1)} A{ri*k:.1f},{ri*k:.1f} 0 {large} 0 {f(ri,a0)} Z" fill="{col}" stroke="#c9a56a" stroke-width="0.6"/>')
    ring_seg(-178, 62, LIT); ring_seg(62, 182, "#8a8378")
    c(R_TOPCAP, GR2); c(BUTTON_D/2, "#6a7078"); 
    p.text(cx, cy+4, "button", 11, "middle", "#ffffff")
    p.text(cx, cy+163.4*k+24, "Light shown at Medium (two thirds). Button dia 14, soft,", 13.5, "middle"); p.text(cx, cy+163.4*k+42, "0.6 below the top. USB-C: a notch in the wall at the back, under the lit edge.", 13.5, "middle")
    p.o.append(f'<rect x="{cx-4.7*k:.1f}" y="{cy-R_HEAD*k-2:.1f}" width="{9.4*k:.1f}" height="4" fill="#000"/>')
    p.line(cx, cy-R_HEAD*k-4, cx+150, cy-R_HEAD*k-110, INK, .8); p.text(cx+154, cy-R_HEAD*k-110, "USB-C", 13)
    p.o.append(f'<rect x="{cx-163.4*k:.1f}" y="{cy-163.4*k-30:.1f}" width="{50*k:.1f}" height="4" fill="{INK}"/>'); p.text(cx-163.4*k, cy-163.4*k-36, "50 mm (top view)", 13)
    # ---- exhaust detail, 4 x
    q = Page(0, 0, 14.4, 1260, 1530)
    q.o = p.o
    p.text(1260, 1090, "Exhaust band, enlarged 4 times (front view, middle part)", 16, "middle", w="bold")
    xa, xb = -27, 27
    q.poly([(xa, 9), (xb, 9), (xb, LIP_OUT[1]), (xa, LIP_OUT[1])], GR, stroke="none")
    q.poly([(xa, LIP_OUT[1]), (xb, LIP_OUT[1]), (xb, UP_OUT[1]), (xa, UP_OUT[1])], DARK, stroke="none")
    for i in range(-2, 3):
        th = radians(i*10); xx = VANE_R1*sin(th); w = VANE_T*abs(cos(th))
        q.box(xx-w/2, xx+w/2, LIP_OUT[1]+0.9, UP_OUT[1]-0.4, "#5a6068", stroke="none")
    q.poly([(xa, UP_OUT[1]), (xb, UP_OUT[1]), (xb, 24.7), (xb, 28.5), (xa, 28.5)], GR, stroke="none")
    q.line(q.x(xa), q.y(LIP_OUT[1]), q.x(xb), q.y(LIP_OUT[1]), "#000", .8); q.line(q.x(xa), q.y(UP_OUT[1]), q.x(xb), q.y(UP_OUT[1]), "#000", .8)
    q.line(q.x(xb)+14, q.y(LIP_OUT[1]), q.x(xb)+14, q.y(UP_OUT[1])); q.line(q.x(xb)+9, q.y(LIP_OUT[1]), q.x(xb)+19, q.y(LIP_OUT[1])); q.line(q.x(xb)+9, q.y(UP_OUT[1]), q.x(xb)+19, q.y(UP_OUT[1]))
    p.text(q.x(xb)+26, q.y(21)+5, "5.2", 14, col="#444")
    p.text(q.x(0), q.y(9)+24, "Vanes 1.2 thick, one every 10 degrees (10.2 apart here), all equal, 3 behind the face.", 14, "middle")
    p.text(q.x(0), q.y(9)+43, "The lower lip belongs to the lower body, the upper lip to the upper body: their joint is inside this shadow.", 14, "middle")
    p.text(q.x(0), q.y(9)+62, "The air leaves 30 degrees upward, away from the fresh-air gap 18 below.", 14, "middle")
    p.save("R5_outside.svg")

section(); outside()
# render: google-chrome --headless --no-sandbox --hide-scrollbars --screenshot=R5_section.png --window-size=1900,1420 R5_section.svg ; the outside view is 1900 x 1560
