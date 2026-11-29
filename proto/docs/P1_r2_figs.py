#!/usr/bin/env python3
"""Section sketches of P1 architecture revision 2, drawn to scale from the dimensions in P1_r2_checks.py.

Run:  python3 proto/docs/P1_r2_figs.py      -> proto/docs/fig/arch_*.svg
Sketches, not drawings: they show where things sit and how big they are. The CAD job makes the drawings.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.argv = [sys.argv[0], '--quiet']
import P1_r2_checks as C          # noqa: E402

P = C.P
FIG = os.path.join(HERE, 'fig')
os.makedirs(FIG, exist_ok=True)
COL = dict(nylon='#4a4f57', alu='#b9c2cc', steel='#8a8f96', pcb='#2e7d4f', cell='#e8c96a', wheel='#6f7fa8', motor='#c98a4b',
           glass='#bfe3ee', pad='#f2b7a0', sil='#e9e2d0', pc='#f7f3e3', part='#222', wire='#c0392b', air='#ffffff', dim='#1565c0')


class Svg:
    def __init__(self, x0, x1, y0, y1, scale=6.0, title=''):
        self.s, self.x0, self.y1 = scale, x0, y1
        self.w, self.h = (x1 - x0) * scale + 20, (y1 - y0) * scale + 50
        self.b = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w:.0f}" height="{self.h:.0f}" viewBox="0 0 {self.w:.0f} {self.h:.0f}" '
                  f'font-family="Helvetica,Arial,sans-serif" font-size="11">',
                  f'<rect width="100%" height="100%" fill="white"/>',
                  f'<text x="10" y="18" font-size="14" font-weight="bold">{title}</text>']

    def X(self, x):
        return 10 + (x - self.x0) * self.s

    def Y(self, y):
        return 40 + (self.y1 - y) * self.s

    def poly(self, pts, fill, stroke='#111', sw=0.8, op=1.0, dash=None):
        d = ' '.join(f'{self.X(x):.1f},{self.Y(y):.1f}' for x, y in pts)
        da = f' stroke-dasharray="{dash}"' if dash else ''
        self.b.append(f'<polygon points="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" fill-opacity="{op}"{da}/>')

    def rect(self, x0, y0, x1, y1, fill, **kw):
        self.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill, **kw)

    def mrect(self, r0, z0, r1, z1, fill, **kw):          # both sides of the axis
        self.rect(r0, z0, r1, z1, fill, **kw)
        self.rect(-r1, z0, -r0, z1, fill, **kw)

    def mpoly(self, pts, fill, **kw):
        self.poly(pts, fill, **kw)
        self.poly([(-x, y) for x, y in pts], fill, **kw)

    def line(self, x0, y0, x1, y1, stroke='#111', sw=0.8, dash=None):
        da = f' stroke-dasharray="{dash}"' if dash else ''
        self.b.append(f'<line x1="{self.X(x0):.1f}" y1="{self.Y(y0):.1f}" x2="{self.X(x1):.1f}" y2="{self.Y(y1):.1f}" stroke="{stroke}" stroke-width="{sw}"{da}/>')

    def circle(self, x, y, r, fill='none', stroke='#111', sw=0.8, dash=None):
        da = f' stroke-dasharray="{dash}"' if dash else ''
        self.b.append(f'<circle cx="{self.X(x):.1f}" cy="{self.Y(y):.1f}" r="{r * self.s:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>')

    def text(self, x, y, t, size=11, anchor='start', fill='#111', bold=False):
        fw = ' font-weight="bold"' if bold else ''
        self.b.append(f'<text x="{self.X(x):.1f}" y="{self.Y(y):.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"{fw}>{t}</text>')

    def label(self, x, y, tx, ty, t, anchor='start'):      # leader from (x, y) to the text at (tx, ty)
        self.line(x, y, tx, ty, stroke='#555', sw=0.5)
        self.text(tx + (0.4 if anchor == 'start' else -0.4), ty - 0.2, t, anchor=anchor)

    def zmark(self, x, z, t=None, length=6.0):
        self.line(x, z, x + length, z, stroke=COL['dim'], sw=0.6, dash='3,2')
        self.text(x + length + 0.5, z - 0.3, t or f'z {z:.1f}', size=10, fill=COL['dim'])

    def save(self, name):
        self.b.append('</svg>')
        path = os.path.join(FIG, name)
        open(path, 'w').write('\n'.join(self.b))
        return path


def arc(cx, cz, r, a0, a1, n=10):
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cz + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


# ------------------------------------------------------------------------------------------ profiles (r, z)
K = math.tan(math.radians(P['seam_deg']))
ZL, ZU = P['seam_face_z']
RF, R = P['seam_floor_r'], P['drum_r']


def prof_lower_drum():
    bt, bR, bw, zt = P['bm_throat_r'], P['bm_lip_R'], P['bm_wall'], P['bm_top']
    cx = bt + bR
    ltv = P['seam_lip_t'] / math.cos(math.radians(P['seam_deg']))
    pts = arc(cx, zt, bR, 180, 270, 8)
    pts += [(37.0, 11.0), (37.0, 9.5), (38.6, 9.5), (38.6, 4.3), (37.1, 4.3), (37.1, 8.5), (36.0, 8.5), (36.0, 9.5)]     # guard tube with its lip (drawn inside-out for a simple outline)
    pts = arc(cx, zt, bR, 180, 270, 8) + [(37.0, 11.0), (37.0, 9.5), (38.6, 9.5)]
    pts += [(38.6, 10.2), (60.0, 10.2), (60.0, 2.3), (61.0, 0.3), (R, 0.3), (R, ZL), (RF, ZL - (R - RF) * K), (RF, ZL - (R - RF) * K - ltv),
            (60.0, ZL - 1.5 * K - ltv), (60.0, 11.5), (38.0, 11.5), (38.0, 12.0), (31.0, 12.0)]
    pts += arc(cx, zt, bR - bw, 270, 180, 8)
    return pts


def prof_drum_top():
    rs = R - P['edge_R']
    zc = 27.0 - 0.5                                    # crown 0.5 at the edge radius
    pts = [(26.05, 27.0), (40.0, 26.76), (rs, zc)] + arc(rs, zc - P['edge_R'], P['edge_R'], 90, 20, 6)
    pts += [(R, ZU), (RF, ZU - (R - RF) * K), (RF, ZU - (R - RF) * K + 1.5), (59.0, ZU - 2.5 * K + 1.5), (59.0, 25.0), (26.05, 25.5)]
    return pts


DZ = P['z_bell'] - 15.2                     # the wheel group sits this much lower than r2 drew it (-0.4)


def prof_shroud():
    z = P['imp_lip_z']
    return [(P['imp_lip_r'], z), (P['imp_lip_r'] + 1.0, z), (40.0, z + 0.2), (40.0, z + 1.2), (P['imp_lip_r'], z + 1.0)]


def draw_lower_lid_hint(s, rmax=64.0):
    """Glass top, hub top and chimney: the interface owned by the lower-lid definition (shown light)."""
    g = [(r, C.glass_top(r)) for r in [46 + i for i in range(0, int(rmax) - 45)]]
    s.mpoly(g + [(r, z - 3.0) for r, z in reversed(g)], COL['glass'], sw=0.5)
    s.mpoly([(35.45, 3.7), (47.0, 3.7), (51.0, 1.23), (54.0, 0.27), (54.0, -0.9), (46.0, -0.9), (46.0, -6.0), (35.45, -6.0)], '#dfe6ee', sw=0.5, op=0.7)
    s.mrect(33.75, -6.0, 35.25, 8.25, '#dfe6ee', sw=0.5, op=0.7)
    s.rect(-33.0, -6.0, 33.0, P['carbon_top_z'], '#3b3b3b', sw=0.5, op=0.35)
    s.mrect(P['magnet_r'] - 1.59, P['magnet_top_z'] - 1.59, P['magnet_r'] + 1.59, P['magnet_top_z'], '#c62828', sw=0.3)   # magnet (r 32.1, face z 7.45)


def draw_drum(s, detail=True):
    s.mpoly(prof_lower_drum(), COL['nylon'])
    f0, f1, fz0, fz1 = P['slv_flange']
    t0, t1, tz0, tz1 = P['slv_tube']
    s.mrect(f0, fz0, f1, fz1, '#6b7280', sw=0.5)                 # inlet sleeve M-F02: flange under the deck land
    s.mrect(t0, tz0, t1, tz1, '#6b7280', sw=0.5)                 # its tube
    s.rect(-P['guard_r'], 9.5, P['guard_r'], 10.0, COL['steel'], sw=0.4)
    s.mrect(P['seal_r'][0], P['hub_top_z'], P['seal_r'][1], tz0, COL['sil'], sw=0.4)   # sponge ring, squeezed on the well rim
    s.mpoly(prof_drum_top(), COL['nylon'])
    # hat
    seat = P['z_bell'] + P['motor_H']
    s.mrect(P['hat_pocket_r'], 25.5, P['hat_flange_r'], 27.0, COL['alu'])
    s.mrect(P['hat_pocket_r'], 27.0, P['hat_boss_r'], seat, COL['alu'])
    s.rect(-P['hat_boss_r'], seat, P['hat_boss_r'], P['hat_top_z'], COL['alu'])
    s.rect(-3.5, seat, 3.5, P['hat_top_z'], 'white', sw=0.4)
    # motor: base on its seat, bell, shaft
    s.rect(-9.5, seat - 1.9, 9.5, seat, COL['motor'], sw=0.5)
    s.rect(-13.0, P['z_bell'], 13.0, seat - 2.1, COL['motor'], sw=0.5)
    s.rect(-0.75, P['z_bell'] - P['motor_stub'], 0.75, P['z_bell'], COL['steel'], sw=0.4)
    # hub cup
    s.rect(-15.0, P['z_bell'] - 1.2, 15.0, P['z_bell'], COL['alu'])
    s.mrect(14.0, P['z_bell'], 15.0, P['cup_flange_z'][0], COL['alu'])
    s.mrect(15.0, P['cup_flange_z'][0], 19.0, P['cup_flange_z'][1], COL['alu'])
    # wheel: hub ring and the aluminium clamp ring M-FW05 on it
    s.mrect(15.3, P['hub_ring_z'][0], 19.5, P['hub_ring_z'][1], COL['wheel'])
    s.mrect(15.3, P['clamp_ring_z'][0], 19.3, P['clamp_ring_z'][1], COL['alu'], sw=0.4)
    s.mrect(19.5, P['imp_back_z'][0], 40.0, P['imp_back_z'][1], COL['wheel'])
    s.mpoly(prof_shroud(), COL['wheel'])
    s.mrect(27.0, 15.0 + DZ, 40.0, P['imp_back_z'][0], COL['wheel'], op=0.25, sw=0.3)
    s.mrect(P['bal_ring_r'][0], P['imp_back_z'][0] - 1.5, P['bal_ring_r'][1], P['imp_back_z'][0], COL['wheel'])
    # Hall board M-E03 in its pocket (r 30.5 to 56.5), element at z 11.0
    s.mrect(P['e03_r'][0], P['e03_top_z'] - P['e03_t'], P['e03_r'][1], P['e03_top_z'], COL['pcb'], sw=0.4)
    s.mrect(P['hall_r'] - 0.55, P['e03_top_z'], P['hall_r'] + 0.55, P['e03_top_z'] + 0.4, COL['part'], sw=0.3)
    # columns (not in the section plane)
    s.mrect(P['col_r'] - P['col_d'] / 2, 11.5, P['col_r'] + P['col_d'] / 2, 17.0, 'none', dash='4,2', sw=0.7)
    s.mrect(P['col_r'] - 2.5, P['col_sleeve'][2], P['col_r'] + 2.5, P['col_sleeve'][2] + P['col_sleeve'][1], 'none', stroke=COL['steel'], dash='2,1', sw=0.7)
    s.mrect(P['col_r'] - P['col_head'][0] / 2, 17.0, P['col_r'] + P['col_head'][0] / 2, 25.1, 'none', dash='4,2', sw=0.7)
    # neck, collar, ledge
    s.mrect(P['neck_bore_r'], 27.0, P['neck_r'], 37.0, COL['nylon'])
    s.mpoly([(28.0, 33.0), (P['collar_r'], 35.0), (P['collar_r'], 37.0), (28.0, 37.0)], COL['nylon'])
    zb = P['hat_top_z'] + P['fb_pad']
    s.mrect(P['pil_r'][0], P['pil_z'][0], P['pil_r'][1], P['pil_z'][1], COL['nylon'], sw=0.5)
    s.mrect(P['pil_r'][0], P['pil_z'][1], P['fb_r'], zb, COL['sil'], sw=0.3)
    # fan board with pad and parts
    s.rect(-15.0, P['hat_top_z'], 15.0, zb, COL['pad'], sw=0.3)
    s.rect(-P['fb_r'], zb, P['fb_r'], zb + 1.0, COL['pcb'], sw=0.5)
    s.rect(-17.85, zb + 1.0, 17.85, zb + 5.5, '#d9d9d9', sw=0.5)
    s.mrect(18.7, zb - 3.4, 22.9, zb, '#d9d9d9', sw=0.5)


def fig_stack():
    s = Svg(-150, 250, -80, 64, scale=3.4, title='P1 r2: the whole stack (section through the axis). Heights above the pan-rim seat plane on the right.')
    # lower lid, light: glass sphere and seat plane
    g = [(r, C.glass_top(r)) for r in range(46, 141, 2)]
    s.mpoly(g + [(r, z - 3.0) for r, z in reversed(g)], COL['glass'], sw=0.5)
    s.mrect(123.0, -73.0, 164.5, -71.0, COL['sil'], sw=0.5)
    s.mrect(123.0, -71.0, 164.5, -69.8, COL['alu'], sw=0.5)
    s.mpoly([(74.0, -22.3), (74.0, -37.0), (50.0, -36.0), (41.0, -43.0), (0, -43.0), (0, -42.0), (41.0, -42.0), (50.0, -35.0), (73.0, -36.0), (73.0, -22.3)], '#dfe6ee', sw=0.5)
    s.text(-60, -30, 'cartridge and basket (lower-lid definition)', size=10, fill='#555')
    draw_lower_lid_hint(s, 62)
    draw_drum(s)
    draw_head(s, 'x', small=True)
    for z, t in ((-73.0, 'seat plane  0'), (0.0, 'hole plane  73.0'), (27.0, 'drum top  100.0'), (37.0, 'head underside  110.0'),
                 (P['head_top_z'], f'head top  {P["head_top_z"] + 73:.1f} (worst case {C.sec_cache["h_worst"]:.2f})')):
        s.line(70, z, 168, z, stroke=COL['dim'], sw=0.6, dash='3,2')
        s.text(170, z - 0.5, f'z {z:.1f}: {t}', size=10, fill=COL['dim'])
    s.line(70, 60.0, 168, 60.0, stroke='#c62828', sw=0.8, dash='6,3')
    s.text(170, 59.5, 'z 60.0: LIMIT 133.0', size=10, fill='#c62828')
    s.text(-148, -76, 'pan rim sits on the silicone here', size=10, fill='#555')
    s.text(66, 13, 'drum dia 123', size=10)
    s.text(30, 31, 'neck dia 56', size=10)
    s.text(42, 46, 'head dia 80', size=10)
    return s.save('arch_stack.svg')


def draw_head(s, plane='x', small=False):
    z0, hr, w = P['head_z0'], P['head_r'], P['head_wall']
    zs = {}
    z = z0
    for name, t in P['stack']:
        zs[name[:5]] = (z, z + t)
        z += t
    zpl, zpk = zs['alumi'], zs['pack ']
    z_board0, z_board1 = zs['head ']
    z_sw1 = z_board1 + P['switch_h']
    ztop = P['head_top_z']
    zr0 = ztop - P['ring_t']
    # floor with the recess over the bore
    s.mpoly([(27.0, z0), (hr - 1.0, z0), (hr, z0 + 1.0), (hr, zr0 - 0.3), (hr - w, zr0 - 0.3), (hr - w, z0 + 1.5), (27.0, z0 + 1.5)], COL['nylon'])
    s.rect(-hr, z0 - 0.1, hr, z0, '#cfd8dc', sw=0.2)                                  # bright foil on the whole underside
    s.rect(-27.0, z0, 27.0, z0 + 1.0, COL['nylon'])
    s.rect(-26.5, z0 + 1.0, 26.5, z0 + 2.0, COL['pad'], sw=0.3)                       # aerogel disc 1.0 in the recess
    s.mrect(27.0, z0 + 1.5, 37.5, z0 + 2.0, COL['sil'], sw=0.3)                       # silicone sheet on the outer floor
    s.rect(-37.5, zpl[0], 37.5, zpl[1], COL['alu'], sw=0.4)                           # spreader plate
    L, W, T = P['pack']
    half = L / 2 if plane == 'x' else W / 2
    s.rect(-half, zpk[0], half, zpk[1], COL['cell'])
    s.rect(-half, zpk[1], half, z_board0, 'none', dash='2,2', sw=0.5)
    s.rect(-P['hb_r'], z_board0, P['hb_r'], z_board1, COL['pcb'], sw=0.5)
    s.rect(-2.55, z_board1, 2.55, z_sw1, COL['part'], sw=0.3)
    s.rect(-P['btn_r'], z_sw1, P['btn_r'], z_sw1 + P['cap_t'], COL['nylon'])          # cap 1.0, resting on the switch, 0.2 under the ring
    tab_top = zr0 - P['cap_tab_free']
    s.mpoly([(P['btn_r'] - 1.0, z_sw1), (P['btn_r'], z_sw1), (P['btn_r'], tab_top), (P['cap_tab_r'][1], tab_top), (P['cap_tab_r'][1], tab_top - 1.0),
             (P['btn_r'] - 1.0, tab_top - 1.0)], COL['nylon'], sw=0.4)                 # one of the three tabs (in a board slot)
    s.mpoly([(P['ring_r'][0], zr0), (hr, zr0), (hr, ztop - 0.8), (hr - 0.8, ztop), (P['ring_r'][0], ztop)], '#fff3b0', sw=0.7)
    pb = math.hypot(*P['hb_posts'][0])
    s.mrect(pb - 3.5, z_board1, pb + 3.5, zr0, '#fff3b0', sw=0.5)                      # ring boss on the board
    s.mrect(35.3, z_board1, 36.9, z_board1 + 0.8, '#ffd54f', sw=0.3)                  # LEDs (0.8)
    if small:
        return
    if plane == 'y':
        d = P['pocket'][1] / 2
        s.mrect(d, z0 + 2.5, d + 1.0, z0 + 6.0, COL['nylon'], sw=0.4)                 # pocket ribs
        # underside parts in the D-spaces
        s.rect(29.9, z_board0 - 3.31, 38.2, z_board0, '#9e9e9e', sw=0.4)              # USB-C at +y
        s.rect(22.5, z_board0 - 4.5, 29.5, z_board0, '#d9d9d9', sw=0.4)               # WAGO (supply out / pack wires)
        s.rect(-37.0, z_board0 - 2.4, -22.5, z_board0, '#607d8b', sw=0.4)             # ESP32-C3-MINI-1 at -y
        s.mrect(21.75, z0 - 0.2, 26.0, z0 + 2.2, 'white', sw=0.3)                     # kidney slots through floor, sheet and plate
        s.line(23.5, 33.5, 23.5, z_board0 - 4.6, stroke=COL['wire'], sw=1.4)
        s.line(-23.5, 33.5, -23.5, z_board0 - 6.0, stroke=COL['wire'], sw=1.0)


def column_labels(s, lab, x_col, y_top, y_bot):
    """Labels in one column at x_col, ordered by the height of what they point at (no crossing leaders)."""
    lab = sorted(lab, key=lambda a: -a[0][1])
    n = len(lab)
    for i, ((x, y), t) in enumerate(lab):
        ty = y_top - (y_top - y_bot) * i / max(n - 1, 1)
        s.label(x, y, x_col, ty, t)


def fig_drum():
    s = Svg(-4, 142, -8, 40, scale=9.5, title='P1 r2: drum with motor, hat, hub cup and wheel (right half; mm)')
    draw_lower_lid_hint(s, 64)
    draw_drum(s)
    s.rect(-4, -8, 0, 40, 'white', stroke='none')
    s.line(0, -8, 0, 40, stroke='#888', sw=0.6, dash='8,3,2,3')
    d = C.sec_cache['drum']
    lab = [((27, 35.0), 'neck dia 56 x 10, wall 2.0 (one part with the drum top); collar with 4 captive nuts'),
           ((10, 34.0), 'three WAGO terminals on the fan board, top at z 36.1 (0.8 under the foil)'),
           ((24, 31.5), 'fan board M-E02 dia 50, z 30.6 to 31.6, on a 0.5 thermal pad squeezed 30 %'),
           ((20, 29.5), 'sockets and the thermostat under the board overhang (3.6 free)'),
           ((8, 29.8), 'hat boss top z 30.25; seat cut to the measured motor (five hat files); 4 x M2'),
           ((24.8, 27.7), 'nylon pilasters (four, r 24.2 to 26, clear of the sockets): the hat flange bears up on them'),
           ((45, 26.2), 'drum top M-T01 (MJF PA12): skin 1.5 (crowned), cap band, seam roof; R5 at the neck foot'),
           ((20, 26.2), 'hat M-T02 (6061): flange dia 51.8 in a dia 52.4 opening with crush ribs'),
           ((33, 24.0), 'wheel M-FW02: back plate z 23.1 to 24.1; 1.4 to the hat, 1.16 to the skin at r 40'),
           ((24.5, 22.6), 'balance rib r 24 to 25 under the back plate (foil-tape weights inside it)'),
           ((17, 22.0), 'hub cup flange and clamp ring M-FW05: 3 x M2 countersunk in aluminium'),
           ((58.5, 20.2), f'seam: 30 deg, {d["hp"]:.2f} wide, no struts; smallest section {d["entry"]:.2f} cm2'),
           ((61.5, 18.58), 'sharp lower lip, z 18.45 (as printed); seam widened to 3.92 (FIT-14)'),
           ((P['col_r'], 17.0), '4 screw columns at r 51.2 (dashed): M3 x 12 from below through a steel sleeve 5 x 9 across the joint'),
           ((12.8, 20.0), 'motor Flash 2004 (bell dia 26): bell face z 14.8; seat z 28.3 for a motor 13.5 tall'),
           ((14.5, 17.0), 'hub cup M-FW03 (6061): bore 1.50 H7 (masked from the anodise), 2 x M2 in the bell face'),
           ((29.8, 14.3), 'shroud lip r 29.6: 1.05 to the bellmouth (true least distance)'),
           ((45, 10.9), 'lower drum M-FW01 (MJF PA12): deck, bellmouth, skirt, seam floor, hooks'),
           ((20, 9.75), 'inlet guard dia 73.3 (304), holes 2.4 over r 29 to 35; Hall element z 11.0; magnet at r 32.1'),
           ((36.6, 7.0), 'inlet sleeve M-F02: foot r 35.8 to 37.0, sponge r 35.5 to 37.0 on the well rim (z 3.7)'),
           ((61.2, 0.6), 'drum foot z 0.3: fresh-air gap to the glass')]
    column_labels(s, lab, 68.0, 38.5, -6.5)
    for z in (0.3, 10.2, 11.5, 16.0, 24.1, 25.5, 27.0, 30.6, 37.0):
        s.zmark(-3.5, z, length=2.5)
    return s.save('arch_drum.svg')


def fig_neck():
    s = Svg(-46, 128, 22, 57, scale=10.0, title='P1 r2: the neck (section; mm). The fan board is wired on the neck rim, then lowered onto the hat.')
    draw_drum(s)
    draw_head(s, 'y')
    lab = [((0, 44.0), 'pack 10.0 on the spreader plate (pocket 11.4 high)'),
           ((32, 39.25), 'aluminium spreader plate 0.5 on a 0.5 silicone sheet'),
           ((0, 38.5), 'aerogel disc 1.0 in a recess of the floor: the heat break over the fan board'),
           ((0, 37.5), 'head floor 1.5 (1.0 over the bore); bright foil tape over its whole underside'),
           ((23.8, 36.5), 'kidney slots 4.75 x 28: supply wires through the back one, head cable through the front one; closed with foam'),
           ((31, 35.8), 'collar: 4 captive M3 nuts at (+/-16, +/-26.5); M3 x 8, spacer 2.5 + shims, silicone washer'),
           ((-10, 34.5), 'three WAGO 2060 terminals, 4.5 tall: 0.8 under the foil on the head floor'),
           ((27, 32.5), 'neck wall: nylon over the full 10 mm (no screw runs from the hat to the head)'),
           ((22, 31.5), 'fan board dia 50 x 1.0, held by 3 x M3 x 6 into the hat posts'),
           ((0, 30.75), 'thermal pad 0.5 on the boss top (z 30.25), squeezed to 0.35'),
           ((20, 29.3), 'under the overhang: PicoBlade sockets 3.4, thermostat on the flange'),
           ((24.6, 27.7), 'four nylon pilasters: the hat flange bears up on them; sponge pads under the board rim'),
           ((20, 26.2), 'hat flange dia 51.8 x 1.5, underside 1.4 above the wheel back plate')]
    column_labels(s, lab, 46.0, 53.0, 23.5)
    for z in (27.0, 30.25, 30.6, 31.6, 36.1, 37.0, 39.5):
        s.zmark(-45.5, z, length=3.0)
    return s.save('arch_neck.svg')


def fig_head(plane):
    s = Svg(-58, 128, 30, 58, scale=10.0, title='P1 r2: the head, section along ' + ("x (the pack's length)" if plane == 'x' else 'y (USB-C at +y, on the right)') + '; mm')
    s.mrect(P['neck_bore_r'], 30.0, P['neck_r'], 37.0, COL['nylon'])
    s.mpoly([(28.0, 33.0), (P['collar_r'], 35.0), (P['collar_r'], 37.0), (28.0, 37.0)], COL['nylon'])
    draw_head(s, plane)
    zt = P['head_top_z']
    lab = [((39.2, 47.0), f'wall dia 80; head top z {zt:.1f} = {zt + 73:.1f} mm above the pan rim'),
           ((36.1, 52.5), '18 LEDs (0.8 tall) at r 36.1 under the ring'),
           ((32, 54.0), 'top ring = light ring (frosted PC, 1.5) on 4 bosses on the board; 4 x M2 countersunk into nuts in the posts'),
           ((10, 54.0), 'button cap dia 47.4 (nylon, 1.0): rests on the switch, 0.2 under the ring; 3 tabs under the ring'),
           ((0, 52.6), 'button switch 1.5 at the centre (BOOT and RESET are pads under the board)'),
           ((30, 51.4), 'head board dia 74.6 x 1.0 on 4 posts at the wall'),
           ((0, 45.0), 'pack 62 x 40.5 x 10.0 in a pocket 63 x 41.5; 1.34 free above (tape counted)'),
           ((34, 39.25), 'spreader plate 0.5 (5052) under the pack'),
           ((33, 38.75), 'silicone sheet 0.5 on the outer floor'),
           ((0, 38.5), 'aerogel disc 1.0 in the floor recess over the neck'),
           ((38, 37.6), 'floor 1.5 (1.0 over the neck bore); bright foil tape over the whole underside')]
    if plane == 'y':
        lab += [((34, 49.3), 'USB-C socket under the board edge (+y)'), ((26, 48.6), 'WAGO terminals and sockets hang in the D-spaces'),
                ((-30, 49.7), 'ESP32-C3-MINI-1 (left), antenna at the -y edge')]
    column_labels(s, lab, 50.0, 57.0, 31.0)
    for z in (37.0, 38.5, 39.5, 49.5, 50.9, 51.9, 53.1, 53.4, zt):
        s.zmark(-57.5, z, length=3.0)
    return s.save(f'arch_head_{plane}.svg')


def rot_rect(s, r_c, ang, w_tan, d_rad, fill, **kw):
    a = math.radians(ang)
    ux, uy = math.cos(a), math.sin(a)
    tx, ty = -uy, ux
    pts = [(r_c * ux + i * d_rad / 2 * ux + j * w_tan / 2 * tx, r_c * uy + i * d_rad / 2 * uy + j * w_tan / 2 * ty) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    return pts


def fig_boards():
    s = Svg(-45, 280, -72, 45, scale=4.6, title='P1 r2: the four boards, faces and zones (to scale, mm). +y is the back of the lid (USB-C).')
    o = {}

    def at(name, cx, cy):
        o[name] = (cx, cy)

    def R_(n, x0, y0, x1, y1, fill, **kw):
        cx, cy = o[n]
        s.rect(cx + x0, cy + y0, cx + x1, cy + y1, fill, **kw)

    def T_(n, x, y, t, **kw):
        cx, cy = o[n]
        s.text(cx + x, cy + y, t, **kw)

    def Cc(n, x, y, r, **kw):
        cx, cy = o[n]
        s.circle(cx + x, cy + y, r, **kw)

    # ---------------- M-E01 head board
    at('h_top', 0, 0)
    at('h_bot', 82, 0)
    for n, face in (('h_top', 'M-E01 head board, TOP face (parts 1.5 at most)'), ('h_bot', 'M-E01, UNDERSIDE seen through the board (tall parts only in the two D-zones)')):
        cx, cy = o[n]
        th = math.degrees(math.asin(P['hb_flat_y'] / P['hb_r'])) if P['hb_flat_y'] < P['hb_r'] else 90.0
        pts = [(cx + P['hb_r'] * math.cos(math.radians(a)), cy + P['hb_r'] * math.sin(math.radians(a))) for a in range(-270 + 0, 91, 3)]
        s.circle(cx, cy, P['hb_r'], fill='#e6f2ea')
        s.text(cx - 36, cy + 41, face, size=10, bold=True)
        for px, py in P['hb_posts']:
            s.circle(cx + px, cy + py, 1.6, fill='white')
            s.circle(cx + px, cy + py, 3.5, dash='2,2', sw=0.5)
    R_('h_top', -2.55, -2.55, 2.55, 2.55, COL['part'])
    T_('h_top', 4, -1, 'user button (centre)', size=9)
    R_('h_top', -12, -3, -7, 2, COL['part'])
    R_('h_top', 7.5, -9, 12.5, -4, COL['part'])
    T_('h_top', -24, -8, 'three slots for the cap tabs at r 24 to 26', size=9)
    Cc('h_top', 0, 0, P['btn_r'], dash='5,3', stroke='#1565c0')
    T_('h_top', -10, 20, 'button cap dia 47.4', size=9, fill='#1565c0')
    for a_ in P['led_angles']:
        a = math.radians(a_)
        s.rect(o['h_top'][0] + P['led_r'] * math.cos(a) - 0.8, o['h_top'][1] + P['led_r'] * math.sin(a) - 0.5, o['h_top'][0] + P['led_r'] * math.cos(a) + 0.8, o['h_top'][1] + P['led_r'] * math.sin(a) + 0.5, '#ffd54f', sw=0.3)
    T_('h_top', -37, -44, '18 LEDs at r 36.1 in three groups: left, front, right; chips on top between r 25 and r 33', size=9)
    R_('h_top', 26, -6, 31, -1, '#90a4ae')
    T_('h_top', 20, -10, 'charger', size=8)
    R_('h_top', -31, 6, -27, 10, '#90a4ae')
    T_('h_top', -35, 12.5, 'accel.', size=8)
    # underside zones
    d = P['pocket'][1] / 2 + 1.0
    R_('h_bot', -31.5, -d, 31.5, d, '#fff3c4', dash='4,2')
    T_('h_bot', -29, 0, 'over the pack: no parts (one NTC, flat)', size=9)
    cols = ['#9e9e9e', '#d9d9d9', '#d9d9d9', '#607d8b', '#bdbdbd', '#bdbdbd', '#ef9a9a']
    names = ['USB-C', 'WAGO 2-pole: pack wires (Jauch)', 'WAGO 2-pole: supply to the fan board', 'ESP32-C3-MINI-1 (antenna end -x)',
             'PH socket: pack plug', '6-pin socket: cable to the fan board', 'buzzer']
    tpos = [(-13, 36.5), (-37, 33), (20, 30), (-37, -39.5), (20.5, -29), (-41, -27), (12.5, 34)]
    for (n, x0, y0, x1, y1, h), c, nm, (tx, ty) in zip(C.HB_UNDER, cols, names, tpos):
        R_('h_bot', x0, y0, x1, y1, c)
        T_('h_bot', tx, ty, nm, size=8)
    T_('h_bot', -37, -44, 'D-zones: parts to 9 mm; converter, fuse and switches in the gaps; kidney slots in the floor under y 21.75 to 26', size=9)
    # ---------------- M-E02 fan board (data: C.FB_TOP, C.FB_BOT, C.FB_NOTCH)
    at('f_top', 176, 8)
    at('f_bot', 240, 8)
    for n, face in (('f_top', 'M-E02 fan board, TOP (4.5 at most)'), ('f_bot', 'M-E02, UNDERSIDE seen through the board')):
        cx, cy = o[n]
        s.circle(cx, cy, 26.0, dash='6,3', stroke='#888')
        s.circle(cx, cy, P['fb_r'], fill='#e6f2ea')
        s.text(cx - 26, cy + 35, face, size=10, bold=True)
        for nm, (a, w, d) in C.FB_NOTCH.items():
            s.poly([(cx + x, cy + y) for x, y in rot_rect(s, P['fb_r'] - d / 2 + 0.3, a, w, d + 0.6, '')], 'white', sw=0.5)
        for a in P['post_angles']:
            px, py = cx + P['post_r'] * math.cos(math.radians(a)), cy + P['post_r'] * math.sin(math.radians(a))
            s.circle(px, py, 1.6, fill='white')
            s.circle(px, py, 3.5, dash='2,2', sw=0.5)
    R_('f_top', -24.0, C.FB_LANE[0], 24.0, C.FB_LANE[1], '#fdecea', dash='3,2', sw=0.4)
    R_('f_top', C.FB_CORRIDOR[0], C.FB_CORRIDOR[2], C.FB_CORRIDOR[1], C.FB_CORRIDOR[3], '#fdecea', dash='3,2', sw=0.4)
    fcol = ['#d9d9d9', '#d9d9d9', '#d9d9d9', 'white', '#455a64', '#795548', '#607d8b', '#78909c', '#ffe082']
    short = ['J3 tstat', 'J2 supply', 'J1 motor', '', 'Z1', 'L', 'Z2', 'Z3', 'Z4']
    for (nm, x0, y0, x1, y1, h), c, t in zip(C.FB_TOP, fcol, short):
        R_('f_top', x0, y0, x1, y1, c)
        if t:
            T_('f_top', x0 + 0.6, (y0 + y1) / 2 - 0.8, t, size=8, fill='white' if c in ('#455a64', '#795548', '#607d8b', '#78909c') else '#111')
    T_('f_top', -23, -1.0, 'wiring lane', size=8)
    T_('f_top', 16.5, -1.0, 'lead slot', size=8)
    T_('f_top', -26, -30, 'Z1 motor driver; L and Z2 step-up to 9.0 V; Z3 fuse chip, monitor,', size=9)
    T_('f_top', -26, -33.5, 'sensor converters, bus isolator; Z4 pads. Dashed strip: supply wires.', size=9)
    T_('f_top', -26, -37, 'Screws with washers at 15, 135, 255 deg. Notch N2 (235 deg). Lead slot also takes the thermostat leads.', size=9)
    cx, cy = o['f_bot']
    s.circle(cx, cy, 15.5, fill='#fbe9e7', dash='3,2', sw=0.5)
    s.text(cx - 9, cy - 1, 'on the boss:', size=8)
    s.text(cx - 9, cy - 4.5, 'thermal pad', size=8)
    for nm, a0, a1, k in C.FB_BOT:
        mid, wd = (a0 + a1) / 2, math.radians(a1 - a0)
        if nm.startswith('thermostat'):
            s.poly([(cx + x, cy + y) for x, y in rot_rect(s, 19.5, mid, 20.0, 7.4, '')], '#ffcc80', dash='3,2')
            s.text(cx + 30 * math.cos(math.radians(mid)) - 4, cy + 30 * math.sin(math.radians(mid)), 'thermostat', size=8)
        else:
            s.poly([(cx + x, cy + y) for x, y in rot_rect(s, 20.8, mid, wd * 20.8, 4.2, '')], '#bdbdbd')
            s.text(cx + 30 * math.cos(math.radians(mid)) - (9 if math.cos(math.radians(mid)) < 0 else 2), cy + 30 * math.sin(math.radians(mid)), nm[:2] + ' ' + nm.split(',')[0][3:], size=8)
    # the cable hole in the neck foot (drum cables come in here)
    for pa in P['pil_angles']:                                   # the four pilasters under the board rim (FIT-01)
        s.poly([(cx + x, cy + y) for x, y in rot_rect(s, 0.5 * (P['pil_r'][0] + P['pil_r'][1]), pa, math.radians(P['pil_deg']) * 25.0, P['pil_r'][1] - P['pil_r'][0], '')], COL['nylon'], op=0.5, sw=0.4)
    am = 270.0 + math.degrees(P['svc_t'] / P['svc_col'][0])
    s.poly([(cx + x, cy + y) for x, y in rot_rect(s, 27.0, am, P['mouse'][0], 2.0, '')], '#c0392b', sw=0.4)
    s.text(cx + 8, cy - 33, 'cable hole in the neck foot', size=8, fill='#c0392b')
    T_('f_bot', -26, -37, 'Sockets: plug enters along the rim. Sectors between the posts: A, B, C.', size=9)
    # ---------------- M-E03 and M-E04
    at('e3', 0, -66)
    r0 = P['e03_r'][0]
    R_('e3', 0, -6, P['e03_r'][1] - r0, 6, '#e6f2ea')
    T_('e3', 0, 12, 'M-E03 Hall board, 26 x 12, parts on top', size=10, bold=True)
    T_('e3', 0, 8.5, 'left end at r 30.5, right end at r 56.5; the swirl runs upward', size=9)
    R_('e3', P['hall_r'] - r0 - 0.7, -0.55, P['hall_r'] - r0 + 0.7, 0.55, COL['part'])
    T_('e3', 0.3, -4.5, 'Hall r 32.1 (x 1.6)', size=8)
    R_('e3', 5.0, -0.5, 6.0, 0.0, COL['part'], sw=0.3)
    Cc('e3', 9.5, 0.0, 0.6, fill='#ef6c00')
    T_('e3', 1.5, 2.6, 'deck sensor', size=8)
    j1, j2 = P['e03_j1'], P['e03_j2']
    R_('e3', j1[0] - r0, j1[2], j1[1] - r0, j1[3], '#bdbdbd')
    R_('e3', j2[0] - r0, j2[2], j2[1] - r0, j2[3], '#bdbdbd')
    T_('e3', j1[0] - r0 + 0.5, 3.2, 'J1, 5 circuits', size=8)
    T_('e3', j2[0] - r0 + 0.5, -4.6, 'J2 intake', size=8)
    s.line(o['e3'][0] + 40.0 - r0, o['e3'][1] - 7.5, o['e3'][0] + 40.0 - r0, o['e3'][1] + 7.5, stroke='#6f7fa8', sw=0.8, dash='4,2')
    T_('e3', 40.0 - r0 - 9.5, -9.5, 'wheel tip r 40', size=8, fill='#6f7fa8')
    at('e4', 70, -66)
    L, W, body, neck = P['e04']
    s.poly([(o['e4'][0] + x, o['e4'][1] + y) for x, y in ((0, -W / 2), (body, -W / 2), (body, -1.0), (L, -1.0), (L, 1.0), (body, 1.0), (body, W / 2), (0, W / 2))], '#e6f2ea')
    T_('e4', 0, 12, 'M-E04 probe board, 22 x 8', size=10, bold=True)
    T_('e4', 0, 8.5, 'socket, and the sensor at the end of a 2 x 10 neck', size=9)
    Cc('e4', L - 1.2, 0.0, 0.6, fill='#ef6c00')
    R_('e4', 0.3, -3.83, 4.5, 3.83, '#bdbdbd')
    T_('e4', 5.2, -3.6, 'J1, 2 circuits', size=8)
    return s.save('arch_boards.svg')


def fig_harness():
    """Plan view of the drum near 270 degrees: where the sensor boards, the service channel and the cable route sit."""
    s = Svg(-50, 96, -66, -14, scale=9.0, title='P1 r2: sensor boards and cable route in the drum, seen from above (mm; the cook stands at the bottom)')
    pol = lambda r, a: (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))
    ang = lambda t, r=P['svc_col'][0]: 270.0 + math.degrees(t / r)

    def ring(r, a0, a1, **kw):
        pts = [pol(r, a0 + (a1 - a0) * i / 60) for i in range(61)]
        for p0, p1 in zip(pts, pts[1:]):
            s.line(p0[0], p0[1], p1[0], p1[1], **kw)

    def sector(r0, r1, a0, a1, fill, **kw):
        n = 16
        s.poly([pol(r1, a0 + (a1 - a0) * i / n) for i in range(n + 1)] + [pol(r0, a1 - (a1 - a0) * i / n) for i in range(n + 1)], fill, **kw)

    def tbox(r0, r1, t0, t1, fill, **kw):                 # box in the frame of M-E03: radial r, along the rim t
        s.poly([(t0, -r0), (t1, -r0), (t1, -r1), (t0, -r1)], fill, **kw)

    ring(P['drum_r'], 205, 335, sw=1.2)
    ring(P['seam_floor_r'], 205, 335, stroke='#1565c0', sw=0.6, dash='5,3')
    ring(P['imp_r'], 205, 335, stroke='#6f7fa8', sw=0.9, dash='6,3')
    ring(P['neck_r'], 205, 335, sw=1.0)
    ring(P['neck_bore_r'], 205, 335, sw=0.6)
    ring(38.6, 205, 335, stroke='#888', sw=0.5, dash='2,2')
    # hook feet (under the deck) and screw columns
    for l in P['lug_angles']:
        if 200 < l < 340:
            sector(52.0, 57.5, l - P['hook_deg'] / 2, l + P['hook_deg'] / 2, '#d7ccc8', sw=0.4, dash='3,2')
    for a in P['col_angles']:
        if 210 < a < 330:
            x, y = pol(P['col_r'], a)
            s.circle(x, y, 3.0, fill=COL['nylon'])
            s.circle(x, y, 1.6, fill='white', sw=0.4)
    # M-E03 with sockets, plug hole, intake probe, exhaust probe, service channel, skin hole, groove, cable hole
    r0, r1 = P['e03_r']
    tbox(r0, r1, -6.0, 6.0, '#a5d6a7')
    tbox(P['hall_r'] - 0.7, P['hall_r'] + 0.7, -0.55, 0.55, COL['part'])
    for j in (P['e03_j1'], P['e03_j2']):
        tbox(j[0], j[1], j[2], j[3], '#bdbdbd')
    h = P['e03_hole']
    tbox(h[0], h[1], h[2], h[3], 'white', dash='2,2', sw=0.6)
    def probe(r_mid, t_sock_end, t_neck_end, fill, **kw):
        """M-E04 lying along the rim: its body (12 x 8) centred on radius r_mid, socket end at t_sock_end, neck toward t_neck_end."""
        sgn = 1.0 if t_sock_end > t_neck_end else -1.0
        t_body = t_sock_end - sgn * 6.0
        a_c = math.radians(ang(t_body, r_mid))
        ux, uy = math.cos(a_c), math.sin(a_c)                 # radial unit vector at the body centre
        tx, ty = -uy, ux                                      # along the rim, with the swirl
        loc = [(6.0, -4.0), (-6.0, -4.0), (-6.0, -1.0), (-16.0, -1.0), (-16.0, 1.0), (-6.0, 1.0), (-6.0, 4.0), (6.0, 4.0)]
        s.poly([(r_mid * ux + sgn * lt * tx + lr * ux, r_mid * uy + sgn * lt * ty + lr * uy) for lt, lr in loc], fill, **kw)
        return r_mid * ux, r_mid * uy

    ir0, ir1, it0, it1 = P['e04_in']
    p_in = probe((ir0 + ir1) / 2, it1, it0, '#fff59d', dash='3,2', sw=0.6)
    er0, er1, et0, et1 = P['e04_exh']
    p_ex = probe((er0 + er1) / 2, et1, et0, '#ffcc80', op=0.75, sw=0.6)
    tc, (rc, wt, wr) = P['svc_t'], P['svc_col']
    tbox(rc - wr / 2, rc + wr / 2, tc - wt / 2, tc + wt / 2, COL['nylon'])
    tbox(rc - wr / 2 + 1.0, rc + wr / 2 - 1.0, tc - wt / 2, tc + wt / 2 - 1.0, 'white', sw=0.4)
    sh = P['skin_hole']
    tbox(sh[0], sh[1], sh[2], sh[3], 'none', stroke='#c0392b', sw=1.0)
    am = ang(tc)
    g0, g1 = pol(P['neck_r'], am), pol(sh[0], am)
    ux, uy = math.cos(math.radians(am)), math.sin(math.radians(am))
    s.poly([(g0[0] - 3.5 * uy, g0[1] + 3.5 * ux), (g1[0] - 3.5 * uy, g1[1] + 3.5 * ux), (g1[0] + 3.5 * uy, g1[1] - 3.5 * ux), (g0[0] + 3.5 * uy, g0[1] - 3.5 * ux)], '#f8d7da', stroke='#c0392b', sw=0.6)
    s.poly([pol(26.0, am - 10.6), pol(28.0, am - 10.6), pol(28.0, am + 10.6), pol(26.0, am + 10.6)], '#c0392b', sw=0.4)
    lab = [((0.0, -P['hall_r']), 'Hall chip on M-E03, r 32.1, element z 11.0, over a cartridge magnet (270 deg)'),
           ((0.0, -40.5), 'M-E03 in a pocket of the deck, top face flush (z 11.5); inboard of r 38 it bridges a window'),
           ((3.9, -47.0), 'J1, 5 circuits: plug enters with the swirl side; cable into the service channel'),
           ((-3.9, -46.0), 'J2, 2 circuits: the intake probe plugs in here'),
           ((-9.6, -46.8), 'hole in the deck 4.2 x 5.6 for that plug (closed with a foam plug)'),
           (p_in, 'intake probe M-E04 UNDER the deck in two rails (dashed), sensor at the far end of its neck'),
           (p_ex, 'exhaust probe M-E04 UNDER the skin, 1.5 off it, socket toward the skin hole'),
           ((tc, -rc), 'service channel, U-section 10 x 6, open toward M-E03, deck to skin'),
           ((tc, -sh[1] + 0.5), 'hole in the skin 11 x 5 (red): both cables go up through it; sealed round them'),
           (pol(40.0, am), 'groove on top of the skin, 7 wide x 1 deep, covered with foil tape'),
           (pol(27.0, am), 'cable hole in the neck foot, 11 x 5, sealed round the cables'),
           (pol(P['col_r'], 310.0), 'screw column (4 in all, at 40, 125, 225, 310 deg)'),
           (pol(54.75, 330.0 - 8), 'bayonet hook foot under the deck (dashed)'),
           (pol(P['imp_r'], 300.0), 'wheel tip r 40 (turns counter-clockwise)'),
           (pol(P['seam_floor_r'], 318.0), 'seam entry r 55.87'),
           (pol(38.6, 312.0), 'guard tube r 38.6 (under the deck): fresh air outside it')]
    column_labels(s, lab, 44.0, -16.0, -64.5)
    return s.save('arch_harness.svg')


if __name__ == '__main__':
    C.QUIET = True
    C.sec_cache = dict(drum=C.sec_drum(), h_worst=C.sec_stack()[1])
    for f in (fig_stack, fig_drum, fig_neck, lambda: fig_head('x'), lambda: fig_head('y'), fig_boards, fig_harness):
        print('wrote', f())
