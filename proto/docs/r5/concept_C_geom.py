"""Concept C: the half section as polygons (r, z in mm; z 0 = glass top at the hole edge r 46; pan seat plane z -73).
One source for the checks (concept_C_checks.py) and for the drawing (concept_C_section.py)."""
import math
import numpy as np
from shapely.geometry import Polygon, box
from shapely.ops import unary_union

SEAT = -73.0
RG, TG = 172.0, 3.0
ZC = -math.sqrt(RG**2 - 46.0**2)            # centre of the glass sphere


def sph(r, off=0.0):
    """z on the sphere at radius r; off = distance outward from the glass's outer face (-3 = inner face)."""
    return math.sqrt((RG + off)**2 - r**2) + ZC


def on(theta, off):
    return ((RG + off) * math.sin(theta), (RG + off) * math.cos(theta) + ZC)


def band(t0, t1, o0, o1, n=40):
    a = [on(t, o1) for t in np.linspace(t0, t1, n)]
    b = [on(t, o0) for t in np.linspace(t1, t0, n)]
    return Polygon(a + b)


def P(*pts):
    p = Polygon(pts)
    return p if p.is_valid else p.buffer(0)


th_hole = math.asin(46.0 / (RG - TG))       # hole wall square to the glass, r 46.0 at the inner face
th_edge = math.asin(140.5 / RG)

# ---- numbers that carry the concept ---------------------------------------------------------------------------
NOZ_R, NOZ_GAP, NOZ_RIBS, NOZ_RIB_W = 75.5, 2.0, 12, 1.5
ANN_IN, ANN_OUT = 37.4, 42.8
GUSSETS, GUSSET_T = 6, 1.5
VANES, VANE_T = 24, 1.0
SEAM_W, SEAM_DEG = 4.21, 30.0
SEAM_LOW = 18.45
SEAM_RI = 55.87
DECK_Z = 10.2
HUB_TOP = 3.7
HEAD_Z0, FLOOR, PACK_T, FOAM, TAPE, BOARD, CHIP_GAP, DISC = 39.0, 1.5, 8.5, 1.5, 0.3, 1.0, 1.7, 1.5
Z_FLOOR = HEAD_Z0 + FLOOR                   # foam lies on the floor (keeps the neck's heat off), pack on the foam, board on the pack
Z_PACK = Z_FLOOR + FOAM
Z_BOARD = Z_PACK + PACK_T + TAPE
Z_BTOP = Z_BOARD + BOARD
Z_DISC = Z_BTOP + CHIP_GAP
Z_TOP = Z_DISC + DISC
HEAD_R, NECK_R = 41.0, 27.0

t30 = math.tan(math.radians(30))
dz = SEAM_W / math.cos(math.radians(30))
low = lambda r: SEAM_LOW - (61.5 - r) * t30
up = lambda r: SEAM_LOW + dz - (61.5 - r) * t30
crest_z = math.sqrt((RG - TG - NOZ_GAP)**2 - NOZ_R**2) + ZC

parts = {}
# 1 glass
parts['glass'] = band(th_hole, th_edge, -TG, 0.0, 80)
# 3 hole gasket: stock U strip, wall 1.5, legs 8
th8 = math.asin(54.2 / RG)
g = unary_union([band(th_hole, th8, 0.0, 1.5), band(th_hole, th8, -TG - 1.5, -TG),
                 band(th_hole - 1.5 / (RG - 1.5), th_hole, -TG - 1.5, 1.5, 4)])
parts['gasket'] = g.buffer(0)

# 4 base (lower drum + foot + ring), one print
arc = [(31 - 5 * math.cos(a), 16 - 5 * math.sin(a)) for a in np.linspace(0, math.pi / 2, 14)]
arc2 = [(31 - 4 * math.cos(a), 16 - 4 * math.sin(a)) for a in np.linspace(math.pi / 2, 0, 14)]
bell = P(*(arc + [(36.0, 11.0), (36.0, 12.0)] + arc2))
deck = P((36.0, DECK_Z), (60.2, DECK_Z), (60.2, DECK_Z + 1.5), (38.0, DECK_Z + 1.5), (37.4, 12.0), (34.5, 12.0), (34.5, 11.0), (35.0, 10.7))
skirt = P((60.0, 2.3), (61.0, 0.3), (61.5, 0.3), (61.5, SEAM_LOW), (SEAM_RI, low(SEAM_RI)), (SEAM_RI, low(SEAM_RI) - 1.2),
          (60.0, low(60.0) - 1.73))
ring = P((34.95, 10.4), (34.95, -2.0), (ANN_IN - .4, -2.0), (ANN_IN, -1.4), (ANN_IN, DECK_Z), (ANN_IN, 11.0), (35.2, 11.0))
gap = 0.05
under = [(r, sph(r, 1.5) + gap) for r in np.linspace(46.0, 54.5, 12)]
foot = P(*([(ANN_OUT, 2.2), (ANN_OUT, -4.6), (44.2, -4.6), (44.2, 1.75)] + under + [(54.5, 0.75), (51.0, 2.0), (47.2, HUB_TOP), (44.3, HUB_TOP), (43.3, 3.25)]))
grille = [box(a, 9.2, a + 1.2, 10.7) for a in (0.0, 6.2, 12.8, 19.4, 26.0)]
grille_rim = P((32.4, 9.2), (35.1, 9.2), (35.1, 11.05), (33.6, 11.05), (32.4, 10.7))
parts['base'] = unary_union([bell, deck, skirt, ring, foot, grille_rim]).buffer(0)
light = {}
light['grille'] = unary_union(grille)
light['gusset'] = P((ANN_IN, DECK_Z), (52.5, DECK_Z), (50.0, 2.45), (47.2, HUB_TOP), (44.3, HUB_TOP), (ANN_OUT, 2.4), (ANN_OUT, -0.5), (ANN_IN, -0.5))
# 11 body (drum top + neck + head cup), one print
a4 = [(57.5 + 4 * math.cos(a), 22.9 + 3.6 * math.sin(a)) for a in np.linspace(0.12, math.pi / 2, 12)]
body_pts = [(61.5, up(61.5))] + a4 + [(40.0, 26.85), (30.5, 27.0), (28.6, 27.5), (27.4, 28.7), (NECK_R, 30.5),
            (NECK_R, 36.0), (27.6, 37.8), (29.2, HEAD_Z0), (40.2, HEAD_Z0), (HEAD_R, HEAD_Z0 + .8), (HEAD_R, Z_BTOP), (39.0, Z_BTOP),
            (39.0, Z_BOARD), (37.0, Z_BOARD), (37.0, Z_BOARD - 1.6), (38.6, Z_BOARD - 3.2), (39.0, Z_BOARD - 3.4), (39.0, Z_FLOOR), (17.0, Z_FLOOR), (17.0, HEAD_Z0),
            (24.0, HEAD_Z0), (25.0, 38.0), (25.0, 27.6), (24.4, 27.0), (15.2, 27.0), (15.2, 30.3), (0.0, 30.3), (0.0, 28.3), (13.7, 28.3), (13.7, 25.4),
            (26.0, 25.4), (40.0, 25.26), (55.2, 25.05), (56.0, 24.4), (SEAM_RI, up(SEAM_RI))]
parts['body'] = P(*body_pts)
light['vane'] = P((SEAM_RI, low(SEAM_RI)), (59.2, low(59.2)), (59.2, up(59.2)), (SEAM_RI, up(SEAM_RI)))
light['post'] = box(47.9, DECK_Z + 1.55, 54.4, 25.0)
# 12 wheel, one print, with its own cup
wheel = unary_union([box(14.0, 23.1, 40.0, 24.1), box(0.0, 12.8, 15.4, 14.8), box(14.0, 14.8, 15.4, 23.1),
                     P((40.0, 13.6), (40.0, 14.6), (30.6, 14.4), (30.6, 13.4), (31.5, 13.5))])
parts['wheel'] = wheel
light['blade'] = P((27.0, 23.1), (30.6, 14.4), (40.0, 14.6), (40.0, 23.1))
# 13 motor
parts['motor'] = unary_union([box(0.0, 14.8, 13.0, 27.4), box(0.0, 27.4, 11.0, 28.3)])
# 5 cap (chimney + cone + nozzle lip + skirt), one print
cone = lambda r: -13.5 if r <= 42 else -13.5 - (r - 42.0) * 4.4 / 32.0
CAP_T = 1.8
cap_pts = [(33.05, 8.0), (34.0, 8.0), (34.65, 7.0), (34.65, -12.0), (35.4, -13.1), (36.3, -13.5), (42.0, -13.5), (73.2, cone(73.2)), (74.2, cone(74.0) + .3),
           (NOZ_R, crest_z), (76.0, crest_z - .5), (75.6, crest_z - 1.3), (72.5, -20.6), (72.5, -27.0), (70.2, -27.0), (70.2, -20.2)] + \
          [(r, cone(r) - CAP_T) for r in (68.0, 55.0, 42.0, 37.0)] + [(35.0, -15.6), (33.6, -14.9), (33.05, -13.8)]
parts['cap'] = P(*cap_pts)
thr = [box(34.6, z, 35.6, z + 1.2) for z in (0.2, 3.2, 6.0)]
light['thread'] = unary_union(thr)
light['nozzle rib'] = P((72.6, cone(72.6)), (74.2, cone(74.0) + .3), (NOZ_R, crest_z), (NOZ_R, sph(NOZ_R, -TG) - .02), (73.4, sph(73.4, -TG) - .02), (72.6, sph(72.6, -TG) - 1.0))
# 6 ring seal
parts['ring seal'] = P((69.95, -30.15), (72.95, -30.15), (72.95, -27.9), (72.4, -27.05), (69.95, -27.05))
# 7 basket, 1.2 mm
B = 1.2
fl = lambda r: -36.0 - (r - 50.0) / 24.0
parts['basket'] = unary_union([
    P((73.0, -22.5), (74.2, -22.5), (74.2, fl(74.2)), (50.0, -36.0), (41.0, -43.0), (0.0, -43.0), (0.0, -43.0 + B), (40.6, -43.0 + B), (49.6, -36.0 + B),
      (73.0, fl(73.0) + B)), box(70.6, -33.6, 73.1, -32.4)])
# 8 mesh, 9 frame, 10 pleats, 11 carbon
parts['mesh'] = box(0.0, -32.38, 72.7, -32.02)
parts['frame'] = unary_union([P((69.0, -32.0), (72.7, -32.0), (72.7, -30.2), (69.9, -30.2), (69.9, -21.2), (69.0, -21.2)),
                              box(32.0, -14.6, 32.8, 6.9), box(0.0, 5.9, 32.8, 6.9)])
light['spoke'] = P((32.0, -14.6), (32.8, -14.6), (36.0, -18.2), (69.4, -19.9), (69.4, -21.2), (32.0, -21.0))
parts['pleats'] = box(0.0, -31.0, 68.9, -21.2)
parts['carbon'] = box(0.0, -13.7, 31.95, 5.85)
# head
parts['pack'] = box(0.0, Z_PACK + .02, 31.0, Z_PACK + PACK_T)
parts['foam'] = box(0.0, Z_FLOOR + .02, 31.0, Z_PACK - .02)
parts['board'] = box(0.0, Z_BOARD + .02, 37.8, Z_BTOP - .02)
z0 = Z_BTOP
parts['light ring'] = P((36.8, z0 + .02), (41.0, z0 + .02), (41.0, z0 + .75), (38.65, Z_TOP - .1), (37.6, Z_TOP - .1), (37.6, z0 + 2.45), (38.5, z0 + 2.45), (38.5, z0 + 1.6), (36.8, z0 + 1.6))
parts['button'] = unary_union([box(0.0, Z_DISC - .2, 7.0, Z_TOP - .6), box(0.0, z0 + 1.52, 1.6, Z_DISC)])
light['arm'] = box(7.0, z0 + .75, 36.8, z0 + 1.45)
parts['disc'] = P((7.45, Z_DISC), (38.4, Z_DISC), (38.4, z0 + 2.4), (37.5, z0 + 2.4), (37.5, Z_TOP), (7.45, Z_TOP))
parts['gap pad'] = box(9.0, z0 + .85, 34.5, Z_DISC - .02)
# 2 rim: one silicone part, one seat plane, four ridges
e_out = on(th_edge, 0.0)
e_in = on(th_edge, -TG)
lip = [on(t, 1.4) for t in np.linspace(th_edge, math.asin(134.5 / RG), 8)]
lipin = [on(t, 0.02) for t in np.linspace(math.asin(134.5 / RG), th_edge, 8)]
gin = [on(t, -TG - .02) for t in np.linspace(th_edge, math.asin(132.5 / (RG - TG)), 8)]
gin2 = [on(t, -TG - 1.4) for t in np.linspace(math.asin(132.2 / (RG - TG)), math.asin(133.8 / (RG - TG)), 5)]
rim = [(164.5, -71.7), (163.4, -70.6), (158.0, -69.8), (147.5, -68.0), (144.0, -66.6), (142.9, -65.6)] + lip + lipin + [e_out, e_in] + gin + gin2 + \
      [(127.6, -70.7), (122.6, -71.3), (122.6, SEAT), (164.0, SEAT)]
rim_p = Polygon(rim).buffer(0)
ridges = [P((rr - 2.6, SEAT + .1), (rr, SEAT + .1), (rr - .15, SEAT - 2.0), (rr - 1.15, SEAT - 2.0)) for rr in (126.0, 137.0, 147.0, 156.0)]
parts['rim'] = unary_union([rim_p.difference(parts['glass'].buffer(.01))] + ridges)
if parts['rim'].geom_type != 'Polygon':
    parts['rim'] = max(parts['rim'].geoms, key=lambda q: q.area)


def vol(poly):
    """volume of the full ring (cm3): 2 pi r_centroid A"""
    return 2 * math.pi * poly.centroid.x * poly.area / 1000.0


if __name__ == '__main__':
    names = list(parts)
    bad = 0
    for i, a in enumerate(names):
        assert parts[a].is_valid, a
        for b in names[i + 1:]:
            x = parts[a].intersection(parts[b]).area
            if x > 0.05:
                bad += 1
                print('OVERLAP', a, b, round(x, 2), [round(v, 1) for v in parts[a].intersection(parts[b]).bounds])
    print('overlaps:', bad, '| top z', round(Z_TOP, 2), 'height', round(Z_TOP - SEAT, 2), '| nozzle crest z', round(crest_z, 2))
    for n in names:
        print(f'{n:11s} vol {vol(parts[n]):7.2f} cm3  type {parts[n].geom_type}')
