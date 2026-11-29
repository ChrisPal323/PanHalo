#!/usr/bin/env python3
"""Independent check of fit, assembly and manufacture for proto/docs/P1_architecture_r2.md.

Written by the checker. It does NOT import the author's P1_r2_checks.py: every input below was read from the
sources named beside it (brief, research reports R1/R6/R7/R8, the lower-lid definition, CAD V4) or from the
architecture text itself (tag [arch x.y]) when the point is to test the architecture's own numbers.

Run:  python3 proto/docs/review/P1_r2_check_fit.py          (prints every check; writes P1_r2_check_fit.json beside it)

Tolerance model (stated once, used everywhere):
  MJF PA12 print          +-0.3 mm on every dimension and position (R1 1.1 and 6.1; the task's 0.3 mm)
  machined, toleranced     +-0.05 (class C / L of the architecture)        machined, untoleranced: ISO 2768-m
  laser-cut sheet          +-0.1 (est.)                                     board outline +-0.2, board thickness +-10 % (TOOLING)
  bought parts             as stated per item; spreads that no source gives are marked (est.)
"Worst" = every tolerance at its bad limit at once.  "RSS" = root sum of squares (a likely spread, est.).
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RES = []          # (id, group, what, value_text, verdict, note)


def rec(cid, group, what, value, verdict, note=''):
    RES.append(dict(id=cid, group=group, what=what, value=value, verdict=verdict, note=note))
    print(f'{cid:6s} {verdict:7s} {what}: {value}' + (f'  [{note}]' if note else ''))


def rss(*t):
    return math.sqrt(sum(x * x for x in t))


def deg(a):
    return math.radians(a)


MJF = 0.3
MACH = 0.05

# ======================================================================================================
# 1. HEIGHT STACK, SEAT PLANE TO HEAD TOP  (layers: [arch 3.1]; tolerances: my model above)
# ======================================================================================================
print('\n=== 1. Height stack ===')
layers = [  # name, thickness, z_to
    ('seat plane to the dome top at the hole edge [lid]', 73.0),
    ('drum, z 0 to 27.0', 27.0),
    ('neck', 10.0),
    ('head floor', 1.5),
    ('silicone sheet / aerogel layer', 0.5),
    ('spreader plate', 0.5),
    ('pack', 10.0),
    ('room to swell', 1.4),
    ('head board', 1.0),
    ('switch TS-1187A', 1.5),
    ('button cap', 1.2),
]
z = -73.0
for n, t in layers:
    z += t
h_nom = z + 73.0
rec('H1', 'height', 'nominal seat plane to head top (sum of layers)', f'{h_nom:.1f} mm', 'OK' if abs(h_nom - 127.6) < 1e-6 else 'DIFF',
    'arch 127.6; target 128, limit 133.0')
# drum working height: sponge pushes the hook feet (top 2.95) up to the lug undersides (3.0)
lift = 3.0 - 2.95
rec('H2', 'height', 'drum rides up until the hook feet meet the lugs', f'+{lift:.2f} mm above the nominal stack', 'INFO',
    'hook top z 2.95 [arch 3.2] vs lug underside 3.0 [lid 10]')
# worst-case chain: author's list vs mine
author = dict(lid=4.1, hub=0.2, lower_drum=0.3, drum_top=0.3, head_shell=0.3, board_switch_cap=0.2)
mine = dict(lid=4.1, hub=0.2, lower_drum=MJF, drum_top=MJF, head_shell=MJF, board=0.1, switch=0.1, cap=MJF)
w_author = h_nom + sum(author.values())
w_mine = h_nom + lift + sum(mine.values())
w_mine_nohub = w_mine - 0.2
w_mine_design_glass = w_mine - 4.1 + 3.5
rec('H3', 'height', 'worst case, author\'s chain', f'{w_author:.1f} mm', 'OK' if w_author <= 133.0 + 1e-9 else 'OVER', 'arch 133.0')
rec('H4', 'height', 'worst case with the printed button cap at +-0.3 (MJF), board +-0.1, switch +-0.1 (est.)',
    f'{w_mine:.2f} mm ({w_mine_nohub:.2f} if the lid\'s 4.1 already holds the hub\'s 0.2)', 'OVER' if w_mine_nohub > 133.0 else 'OK',
    'limit 133.0 [brief 10.1]; the author takes board+switch+cap together as 0.2')
rec('H5', 'height', 'worst case with the design glass 3.0 to 3.2 mm (lid adds 3.5)', f'{w_mine_design_glass:.2f} mm',
    'OK' if w_mine_design_glass <= 133.0 else 'OVER', 'arch 132.4')
w_ring = h_nom + lift + 4.1 + 0.2 + MJF + MJF + MJF + 0.05
rec('H7', 'height', 'worst case if the head top is the ring (cap held by the ring, FIT-08 fix): wall top +-0.3, ring +-0.05', f'{w_ring:.2f} mm ({w_ring - 0.2:.2f} without the hub 0.2)', 'OK' if w_ring <= 133.0 else 'OVER', '')
rss_h = rss(2.05, 0.1, MJF, MJF, MJF, 0.05, 0.05, MJF)   # lid's 4.1 treated as +-2.05 band
rec('H6', 'height', 'likely spread (RSS) of the head top', f'+-{rss_h:.1f} mm', 'INFO', 'arch +-4.1 (that is the sum of the lid alone)')

# ======================================================================================================
# 2. HEAD: stack, pack pocket, swell room, sensor pad, button, ring
# ======================================================================================================
print('\n=== 2. Head ===')
z_floor_top, z_post_top = 38.5, 50.9          # [arch 3.6]
sil, plate, tape = 0.5, 0.5, 0.06             # silicone ring, spreader plate, polyimide tape (est. 0.06)
aerogel, recess = 1.0, 0.5
packs = {'USE-104060 (R7: 62.0 x 40.5 x 10.0 max)': (62.0, 40.5, 10.0, 1.5),
         'Jauch LP103450JH (R7: 54.0 x 34.5 x 10.5, UNCONFIRMED)': (54.0, 34.5, 10.5, 1.575)}
for name, (L, W, T, grow15) in packs.items():
    room = z_post_top - z_floor_top - sil - plate - tape - T
    # worst: posts 0.3 low; aerogel 0.1 thick in a recess printed 0.3 shallow lifts the plate 0.3 above the silicone; silicone +0.05
    lift_plate = max(0.0, (aerogel + 0.1) - (recess - MJF) - sil)
    worst = room - MJF - 0.05 - lift_plate - 0.03
    rec('P1' if 'USE' in name else 'P2', 'pack', f'room to swell, {name}', f'{room:.2f} nominal, {worst:.2f} worst; 15 % growth = {grow15:.2f}',
        'SHORT' if worst < 1.0 else 'OK', 'brief 10.7: 1.5; brief 10.3: 1.0; R7 9.1 15 %')
# pocket corners and the pack in plan
r_wall = 38.5
for name, (L, W, T, g) in packs.items():
    c = r_wall - math.hypot(L / 2, W / 2)
    rec('P3' if 'USE' in name else 'P4', 'pack', f'pack corner to the shell wall, {name}', f'{c:.2f} mm', 'OK' if c >= 1.0 else 'TIGHT', 'R7: 1 mm spare')
c_pocket = r_wall - math.hypot(31.5, 20.75)
rec('P5', 'pack', 'pocket corner (63.0 x 41.5) to the wall', f'{c_pocket:.2f} mm', 'INFO', 'ribs on the sides only, as R7 5 asks')
L_max = 2 * math.sqrt((r_wall - 1.0) ** 2 - 20.25 ** 2)
rec('P6', 'pack', 'longest 40.5-wide pack with 1 mm to the wall', f'{L_max:.1f} mm', 'INFO', 'R7: 63.1 (77 mm wall); arch wall is 77.0 too')
# cell sensor pad stack (RT2 at (18,0), three 0.5 pads)  [arch 5.2]
rt2_h = 0.35
for name, (L, W, T, g) in packs.items():
    gap = z_post_top - rt2_h - (z_floor_top + sil + plate + tape + T)
    comp = (1.5 - gap) / 1.5 * 100
    rec('P7' if 'USE' in name else 'P8', 'pack', f'RT2 pad stack 3 x 0.5 in a gap of {gap:.2f} ({name})', f'{comp:.0f} % compression',
        'PRESSES' if comp > 0 else 'OK', 'brief 10.3 / R7 9.2: nothing presses on the pack')
# button cap: rests on the switch AND is captive under the ring with zero vertical gap  [arch 3.6]
cap_t, sw_h, board_t = 1.2, 1.5, 1.0
ring_under = 53.4
cap_under = z_post_top + board_t + sw_h            # 53.4
flange_top = cap_under                              # flange is under the ring's inner edge, flush with the cap underside
gap_nom = ring_under - flange_top
spread = MJF + 0.1 + 0.1 + MJF                      # cap print, board, switch, shell posts vs wall top (same part)
rec('B1', 'button', 'vertical gap flange-to-ring with the cap resting on the switch', f'{gap_nom:.2f} nominal, -{spread:.1f} to +{spread:.1f} with tolerance',
    'CONFLICT', 'switch travel 0.25 [arch] or 0.15+-0.05 [R8 3.5, UNCONFIRMED]: a stack 0.15 high holds the button pressed')
rec('B2', 'button', 'feet stop 0.5 down vs switch travel 0.25', 'switch bottoms first; the 10 N press goes through the switch', 'MINOR',
    'feet do nothing; set them 0.05 under the travel end or delete')
# ring overconstraint: ring rests on the wall top and its bosses clamp onto the board on the posts
boss_len = 54.6 - 51.9
wall_minus_board = 53.4 - (z_post_top + board_t)
mis = MJF + 0.1
E_pc, t_ring, L_cant = 2300.0, 1.2, 4.5
sig = 3 * E_pc * t_ring * mis / (2 * L_cant ** 2)
rec('B3', 'ring', 'top ring: boss length vs wall-top-to-board, both must touch', f'{boss_len:.2f} vs {wall_minus_board + 1.2:.2f}+-{mis:.1f}',
    'OVERCON', f'a 0.4 mismatch either leaves a 0.4 gap at the wall or bends the 1.2 PC ring about {sig:.0f} MPa at the boss (est.)')
# ring and cap made-part rules
rec('B4', 'rules', 'top ring PC machined 1.2 thick, bosses 0.9 wall (Dia 8 with Dia 6.2 counterbore), spigot 0.6', '1.2 / 0.9 / 0.6 mm',
    'RULE', 'R1 6.3: machined plastic wall >= 1.5; brief 10.9 last line of the cartridge list repeats it')
rec('B5', 'rules', 'button cap: pocket roof 1.2 - 0.7 = 0.5, rim flange 0.5', '0.5 / 0.5 mm', 'RULE', 'R1 6.1: MJF wall >= 1.0')
# head-post nut slots
post_d, slot_af = 7.0, 5.8
rec('B6', 'rules', 'head post Dia 7.0 with a 5.8 nut slot: side walls', f'{(post_d - slot_af) / 2:.2f} mm', 'RULE', 'R1 6.1: >= 1.0')
col_w = (7.8 - 5.8) / 2
rec('B7', 'rules', 'column head 7.8 wide with a 5.8 nut slot: side walls', f'{col_w:.2f} nominal, {col_w - MJF:.2f} worst', 'LIMIT', 'R1 6.1: >= 1.0')
# USB-C opening
ovm_h, ovm_w = 6.5, 12.5
usb_c = z_post_top - 3.31 / 2          # receptacle centre line hangs under the board (USB4105 3.31 tall, R8)
ovm_lo = usb_c - ovm_h / 2
rec('B8', 'usb', 'USB-C overmould bottom vs notch bottom z 45.7', f'{ovm_lo - 45.7:.2f} nominal, {ovm_lo - 45.7 - MJF:.2f} worst', 'TIGHT',
    'width 13.1 vs 12.5: 0.30/side nominal, 0.15 worst')
x_c = 4.47
y_wall = math.sqrt(38.5 ** 2 - x_c ** 2)
rec('B9', 'usb', 'USB-C socket corners vs shell wall where there is no notch', f'mouth corner r {math.hypot(x_c, 38.0):.2f} vs wall 38.5', 'OK',
    'the corners are inside the 13.1 notch, so they never meet the wall')
# head board: J1 PH plug toward the wall
for x in (12.05, 18.05):
    room = math.sqrt(38.5 ** 2 - x ** 2) - 29.8
    rec('B10' if x < 15 else 'B11', 'headboard', f'room in front of the PH socket mouth (y -29.8) at x {x}', f'{room:.1f} mm', 'TIGHT' if room < 6.0 else 'OK',
        'mated PHR-2 (about 4.5 deep, R7 recalled) plus the bend of 26 AWG leads')
# J5 inside the antenna keep-out
rec('B12', 'headboard', 'J5 at x -13.0 to -8.8 inside the stated keep-out x -11 to -0.5, y < -21.9', 'overlap 2.2 mm', 'CONTRA', 'arch 5.2 table contradicts itself')
# collar screw heads under the head board parts
for nm, x0, y0, x1, y1, hgt in (('J2 WAGO', -18.6, 22.2, -5.5, 30.1, 4.5), ('J3 WAGO', 5.5, 22.2, 18.6, 30.1, 4.5), ('J1 PH', 11.1, -29.8, 19.0, -22.2, 5.5)):
    rec('B13', 'headboard', f'collar screw head (top z 43.5) under {nm}', f'{z_post_top - hgt - 43.5:.1f} mm vertical', 'OK', '')

# ======================================================================================================
# 3. FAN BOARD IN THE NECK: heights (z), plan (pilasters, notches, posts), pad
# ======================================================================================================
print('\n=== 3. Fan board ===')
# z chain: head floor underside = collar top; hat flange top = pilaster underside (both on M-T01, 10.0 apart, +-0.3)
pil_to_collar = 37.0 - 27.0
post_h = 31.0 - 27.0           # hat, machined
foil = 0.1                     # foil tape on the floor underside (est. 0.08 to 0.13)
wago = 4.5
g_nom = pil_to_collar - post_h - board_t - wago - foil
g_worst = g_nom - MJF - MACH - 0.1 - 0.1
g_rss = g_nom - rss(MJF, MACH, 0.1, 0.1)
rec('F1', 'fanboard', 'WAGO tops to the head floor (foil 0.1 counted)', f'{g_nom:.2f} nominal, {g_worst:.2f} worst, {g_rss:.2f} at RSS',
    'TOUCH' if g_worst < 0 else 'OK', 'arch 0.5 (no tolerance, no foil); a touch pushes the hat down off the pilasters')
pad_gap = 31.0 - 30.5
rec('F2', 'fanboard', 'thermal pad 0.5 in a gap of', f'{pad_gap:.2f} mm: {100 * (0.5 - pad_gap) / 0.5:.0f} % squeeze nominal, -10 to +10 % with tolerance',
    'NO SQUEEZE', 'gap pads need about 10 to 30 % to make contact; the 0.26 K/W of arch 5.7 assumes contact')
# sockets under the board: straight bodies 4.2 deep centred on r 20.8 (inner face 18.7, outer 22.9)  [arch 5.3]
widths = {2: 7.65, 5: 11.4, 6: 12.65}   # R8: 3-pole 8.9 -> 1.25 per pole
socks = {'J7 (2)': (152.5, 173.6, 2), 'J4 (6)': (192.0, 226.8, 6), 'J5 (5)': (286.6, 318.0, 5), 'J6 (2)': (337.9, 359.0, 2)}
pil = {35.5: (25.5, 45.5), 114.5: (104.5, 124.5), 205.0: (195.0, 215.0), 350.0: (340.0, 360.0)}
r_out = 22.9
for nm, (a0, a1, n) in socks.items():
    ac = (a0 + a1) / 2
    half = widths[n] / 2
    worst_pen = -9.0
    for pa, (p0, p1) in pil.items():
        # sample the outer face of the straight body
        for k in range(0, 201):
            s = -half + 2 * half * k / 200
            r = math.hypot(r_out, s)
            th = ac + math.degrees(math.atan2(s, r_out))
            thn = th % 360
            if p0 <= thn <= p1 or (p1 == 360.0 and thn < 1e-6):
                worst_pen = max(worst_pen, r - 23.3)
    if worst_pen > -9.0:
        rec('F3', 'fanboard', f'{nm} socket outer corner vs pilaster inner face r 23.3', f'{worst_pen:+.2f} mm ({"overlap" if worst_pen > 0 else "clear"})',
            'CLASH' if worst_pen > 0 else ('TIGHT' if worst_pen > -0.5 else 'OK'), 'board float 0.2 + pilaster print 0.3 not yet counted')
# J7 corner against notch N1 (151 deg, 4.5 wide, 2.2 deep: bottom at r 22.8)
ac, half = (152.5 + 173.6) / 2, widths[2] / 2
corner_r = math.hypot(r_out, half)
corner_a = ac - math.degrees(math.atan2(half, r_out))
off = corner_a - 151.0
tang = corner_r * math.sin(deg(off))
rad = corner_r * math.cos(deg(off))
rec('F4', 'fanboard', 'J7 outer corner vs notch N1', f'corner at {corner_a:.1f} deg r {corner_r:.2f}: {tang:.2f} off the notch centre line (half width 2.25), '
    f'{rad - 22.8:.2f} past its bottom', 'CLASH' if (abs(tang) < 2.25 and rad > 22.8) else 'OK', 'a socket pad over a board cut-out')
# proposed fix: notch N1 moved to 146 deg
n1 = 146.0
off_b = corner_a - n1
tang_b, rad_b = corner_r * math.sin(deg(off_b)), corner_r * math.cos(deg(off_b))
half_ang = math.degrees(2.25 / 23.9)
post_edge = 135.0 + math.degrees(math.acos((21.0 ** 2 + 24.0 ** 2 - 3.25 ** 2) / (2 * 21.0 * 24.0)))
rec('F4b', 'fanboard', 'fix check: N1 at 146 deg', f'J7 corner {abs(tang_b) - 2.25:.2f} outside the notch side; notch side at {n1 - half_ang:.1f} deg vs post edge {post_edge:.1f} deg at r 24 '
    f'({(n1 - half_ang - post_edge) * math.pi / 180 * 24.0:.1f} mm)', 'OK', '')
# washers on the post at 255 deg vs the terminal row (y >= -16.5)
px, py = 21.0 * math.cos(deg(255)), 21.0 * math.sin(deg(255))
rec('F5', 'fanboard', 'washer Dia 7 on the 255 deg post to the terminal row', f'{-16.5 - (py + 3.5):.2f} mm (board float 0.2 in Dia 3.4 holes)', 'TIGHT', '')
# terminal row corner in the board
rc = math.hypot(17.85, 16.5)
rec('F6', 'fanboard', 'terminal row corner radius vs board r 25.0', f'{rc:.2f} ({25.0 - rc:.2f} to the edge)', 'OK', '')
# thermostat envelope vs its seat (R8 CAD envelope 20.5 x 10.0 x 4.2)
th_top_arch = 27.0 - 0.4 + 3.8
th_top_r8 = 27.0 - 0.4 + 4.2
rin = 19.2 - 10.0 / 2
outer_corner = math.hypot(19.2 + 5.0, 10.25)
rec('F7', 'thermostat', 'KSD9700 in the R8 CAD envelope 20.5 x 10.0 x 4.2 on the 0.4 seat', f'top z {th_top_r8:.1f} vs board underside 31.0; inner face r {rin:.1f} vs boss r 15.0; '
    f'outer corner r {outer_corner:.1f} vs bore r 26.0', 'NO FIT', 'the 7.4-wide metal can of arch BP-12 fits (top z 30.2 to 30.4); any other body does not')
# hat flange in the printed opening; hat key
rec('F8', 'fits', 'hat flange Dia 51.8 in the printed skin opening Dia 52.1', f'{(52.1 - 51.8) / 2:.2f}/side nominal; hole -0.3 gives {(52.1 - MJF - 51.8) / 2:.2f}',
    'NO FIT AT -0.3', 'class L is for machined pairs; a printed hole needs class S (0.3/side)')
rec('F9', 'fits', 'hat key: printed key 3.0 in a machined notch 3.2', f'{(3.2 - 3.0) / 2:.2f}/side; key +0.3 gives {(3.2 - 3.3) / 2:.2f}', 'NO FIT AT +0.3', '')
# posts' threads: 5.5 deep in a 4.0 post on a 1.5 flange = through
rec('F10', 'hat', 'post thread 5.5 deep in post 4.0 + flange 1.5', 'through the flange into the fan chamber', 'LEAK', 'seal with threadlocker, or blind 4.5')
# M3x6 into the posts
eng = 6.0 - 0.5 - board_t
rec('F11', 'screws', 'fan board M3 x 6: engagement in the post', f'{eng:.1f} mm (5.5 tapped)', 'OK', '')
# sponge pads on the pilasters
sq = [(3.2 + d1 - (2.0 + d2)) / (3.2 + d1) * 100 for d1, d2 in ((-0.3, 0.3), (0, 0), (0.3, -0.3))]
rec('F12', 'fanboard', 'pilaster sponge 3.2 (+-0.3 sheet, est.) to 2.0 (+-0.3 print)', f'{sq[0]:.0f} to {sq[2]:.0f} % ({sq[1]:.0f} nominal)', 'OK', 'arch 28 to 47 %')

# ======================================================================================================
# 4. DRUM, MOTOR, HAT, CUP, WHEEL: axial and radial clearances
# ======================================================================================================
print('\n=== 4. Drum, wheel and motor ===')
# V4 crown: sphere through (0, 27.0) and (57.5, 26.5)
Rc = (57.5 ** 2 + 0.5 ** 2) / (2 * 0.5)
cz = 27.0 - Rc
skin_under = lambda r: cz + math.sqrt((Rc - 1.5) ** 2 - r * r)  # noqa: E731
skin_top = lambda r: cz + math.sqrt(Rc ** 2 - r * r)  # noqa: E731
rec('W0', 'drum', 'V4 crown: skin underside at r 26 / r 40 / r 59, skin top at r 26', f'{skin_under(26):.2f} / {skin_under(40):.2f} / {skin_under(59):.2f}; {skin_top(26):.2f}',
    'NOTE', 'arch 3.2 says underside 25.5 at r 26 and the flange flush at 25.5-27.0')
bp_top = 24.5
g_flange = 25.5 - bp_top
g_r40 = skin_under(40.0) - bp_top
ax_stack_wheel = [MACH, 0.1, 0.05, MACH, MJF, 0.25]   # seat, motor H spread (est.), bearing play (est.), cup, wheel hub-ring-to-plate print, plate run-out at r 40 (est.)
ax_skin = MJF                                          # skin underside vs pilaster underside, same print
w_flange = g_flange - sum(ax_stack_wheel[:5])
w_r40 = g_r40 - sum(ax_stack_wheel) - ax_skin
rec('W1', 'wheel', 'back plate to the hat flange underside (r < 25.9)', f'{g_flange:.2f} nominal, {w_flange:.2f} worst', 'LOW' if w_flange < 0.5 else 'OK',
    'arch 1.00 / 0.55 (stack 0.45 omits the printed wheel\'s +-0.3)')
rec('W2', 'wheel', 'back plate to the skin underside at the wheel rim r 40 (crowned skin)', f'{g_r40:.2f} nominal, {w_r40:.2f} worst, {g_r40 - rss(*ax_stack_wheel, ax_skin):.2f} RSS',
    'RUB RISK' if w_r40 < 0 else 'OK', 'not checked in the arch; V4 with a 0.8 plate had 0.96 here')
# shroud lip to bellmouth: true (diagonal) clearance  [V4 deck_profile: top surface R4 about (31, 16)]
def lip_clear(r_lip, z_lip=13.8):
    pts = [(r_lip, z_lip), (r_lip + 1.0, z_lip), (r_lip, z_lip + 1.0)]
    return min(4.0 - math.hypot(31.0 - r, 16.0 - zz) for r, zz in pts if r < 31.0 and zz < 16.0)
c_p1, c_v4 = lip_clear(29.6), lip_clear(29.1)
hor = 29.6 - (31.0 - math.sqrt(16.0 - (16.0 - 13.8) ** 2))
rec('W3', 'wheel', 'shroud lip to bellmouth, true least distance (P1 lip r 29.6 / V4 r 29.1)', f'{c_p1:.2f} / {c_v4:.2f}', 'NUMBER',
    f'arch 1.94 is the horizontal distance at z 13.8 ({hor:.2f}); it compares it with V4\'s true 1.09')
rad_stack = [0.15, 0.25 + MJF, 0.15 + 0.15, 0.05, 0.15, 0.15 + 0.15]   # bellmouth radius, drum halves (screw float + hole position), hat in opening, motor run-out, lip radius, wheel on spigot
rec('W4', 'wheel', 'shroud lip clearance, worst with the two drum halves free to shift', f'{c_p1 - sum(rad_stack):.2f} worst, {c_p1 - rss(*rad_stack):.2f} RSS',
    'LOW' if c_p1 - sum(rad_stack) < 0.5 else 'OK', 'rule 0.5 [arch 3.4]; no spigot between M-FW01 and M-T01 (R1 6.6 asks for one)')
# shroud underside to deck / Hall board
def shroud_under(r):
    return 13.8 + (r - 30.6) * (14.0 - 13.8) / (40.0 - 30.6)
pairs = [('deck top z 12.0 at r 31', shroud_under(31.0) - 12.0), ('M-E03 parts (to z 12.0) at r 32.75', shroud_under(32.75) - 12.0),
         ('deck top z 11.5 at the tip r 40', shroud_under(40.0) - 11.5)]
for nm, v in pairs:
    rec('W5', 'wheel', f'shroud underside to {nm}', f'{v:.2f} nominal, {v - (MJF + MJF + 0.1 + MACH + MJF + 0.05):.2f} worst', 'OK' if v - 1.15 >= 0.5 else 'LOW',
        'arch quotes 2.50 (tip only)')
# nose and shaft tip
rec('W6', 'wheel', 'cup nose z 14.0 / shaft tip 12.2 to the guard top 10.0', f'{14.0 - 10.0:.1f} / {12.2 - 10.0:.1f}', 'OK', 'R6 nose >= 13.5, tip >= 11.0')
# wheel bore on the cup spigot
rec('W7', 'fits', 'wheel hub-ring bore Dia 30.3 (printed) on the cup spigot Dia 30.0', f'{0.15:.2f}/side; bore -0.3 gives {(30.3 - MJF - 30.0) / 2:.2f}', 'NO FIT AT -0.3',
    'arch calls it class S, which it defines as 0.3/side')
# guard in its recess
rec('W8', 'fits', 'guard Dia 73.9 laser cut in the printed recess r 37.0', f'{37.0 - 36.95:.2f}/side; recess -0.3 gives {(74.0 - MJF - 73.9) / 2:.2f}', 'NO FIT AT -0.3',
    'V4 moulded value kept')
rec('W9', 'fits', 'guard 0.5 trapped between pips (z 10.0) and sleeve flange (z 9.5)', '0.0 nominal, +-0.6 with two prints', 'RATTLE/JAM', 'arch D1 check: "held without rattle"')
rec('W10', 'fits', 'Hall board 26 x 12 (+-0.2 outline) in pocket 26.4 x 12.4 (printed)', f'{0.2:.1f}/side; worst {0.2 - 0.2 / 2 - MJF / 2:.2f}', 'TIGHT', '')
# anodise on the H7 bore
grow = (0.008 * 0.5 * 2, 0.015 * 0.5 * 2)   # Type II grows about half its thickness outward, on both sides of a bore
rec('W11', 'fits', 'hub cup bore Dia 1.50 H7 (+0.010/0) after Type II anodise 8-15 um (brief 10.8)', f'bore shrinks {grow[0]:.3f} to {grow[1]:.3f}: Dia {1.500 - grow[1]:.3f} to {1.510 - grow[0]:.3f}',
    'NO FIT', 'the 1.50 stub may not enter; mask the bore and the threads, or bore after anodising')
# countersinks in the cup floor vs the bore
cs_r, c_off, bore_r = 2.0, 2.5, 0.75
rec('W12', 'hat', 'cup floor: M2 countersinks Dia 4.0 on 5.0 centres vs the Dia 1.5 bore', f'countersink edge {c_off - cs_r:.2f} from the axis, bore wall at {bore_r:.2f}: '
    f'{cs_r - (c_off - bore_r):.2f} deep notch into the bore', 'MINOR', 'the H7 bore keeps 0.95 of its 1.2 length (0.65 with the 0.3 recess)')
# skin hole / groove leak path
rec('W13', 'drum', 'skin hole round the two cables: open area to the taped groove (est.)', f'{9.6 * 4.3 - (8.75 * 0.0 + 5 * 0.5 + 2 * 0.5):.0f} mm2 open', 'LEAK',
    'the groove runs to the neck foot under the head: hot exhaust into the finger room and the neck (not in R-14)')

# ======================================================================================================
# 5. SEAM WIDTH AT PRINT TOLERANCE
# ======================================================================================================
print('\n=== 5. Seam ===')
dz = 22.87 - 18.58
wn = dz * math.cos(deg(30))
A = lambda w: 2 * math.pi * 55.87 * w / 100  # noqa: E731
rec('S1', 'seam', 'normal width / entry area', f'{wn:.3f} mm / {A(wn):.2f} cm2', 'OK', 'V4 3.715 / 13.04')
w_min_rule = 13.0 / (2 * math.pi * 55.87 / 100)
rec('S2', 'seam', 'normal width the 13.0 cm2 rule needs', f'{w_min_rule:.3f} mm (margin {wn - w_min_rule:.3f})', 'TIGHT', 'one MJF tolerance is 0.3')
lo, hi = (dz - 0.3) * math.cos(deg(30)), (dz + 0.3) * math.cos(deg(30))
rec('S3', 'seam', 'arrival check accepts 4.29 +-0.3 vertical (arch 6.2)', f'entry area {A(lo):.2f} to {A(hi):.2f} cm2', 'RULE', 'brief 10.7: 13.0 or more')
w2 = (dz - 2 * MJF) * math.cos(deg(30))
rec('S4', 'seam', 'two prints at their limits (roof -0.3, floor +0.3)', f'{A(w2):.2f} cm2', 'RULE', '')

# ======================================================================================================
# 6. LOWER LID INTERFACE (lid 10, brief 10.8 item 2)
# ======================================================================================================
print('\n=== 6. Lower-lid interface ===')
rim = (35.45, 36.6)
seal = (35.6, 37.2)
tube = (36.0, 37.2)
supported = (max(rim[0], tube[0]), min(rim[1], tube[1]))
rec('L1', 'lid', 'sponge ring r 35.6-37.2 under a sleeve foot r 36.0-37.2 on the rim r 35.45-36.6',
    f'sponge on rim {min(rim[1], seal[1]) - max(rim[0], seal[0]):.2f} wide, of which backed by the foot {supported[1] - supported[0]:.2f}', 'NARROW',
    'brief 10.8: foot and sponge cover r 35.5 to 37.0')
# radial float of the drum on the hub: nothing centres it; it stops on the chimney through the sleeve tube
float_r = 36.0 - 35.25
rec('L2', 'lid', 'drum radial float on the hub (no centring face; sleeve tube r 36.0 meets the chimney r 35.25)', f'up to {float_r:.2f} mm', 'UNDEF',
    'hook legs sit beside the lugs, not outside them (V4 build_puck_hooks)')
far = rim[1] - (tube[0] + float_r)
rec('L3', 'lid', 'backed seal width on the far side at full float', f'{far:.2f} mm', 'LEAK RISK', 'and the sponge (0.35 from the chimney) rubs the cartridge at the near side')
# sponge squeeze range
sq_nom = 3.2 - (5.9 - 3.7)
sq_w = [sq_nom - (MJF + MJF + MACH + 0.3), sq_nom + (MJF + MJF + MACH + 0.3)]
sq_r = [sq_nom - rss(MJF, MJF, MACH, 0.3), sq_nom + rss(MJF, MJF, MACH, 0.3)]
rec('L4', 'lid', 'fresh-air sponge squeeze (hook-to-land print, sleeve print, hub, sheet +-0.3 est.)',
    f'{sq_nom:.2f} nominal ({100 * sq_nom / 3.2:.0f} %); worst {sq_w[0]:.2f} to {sq_w[1]:.2f} ({100 * sq_w[0] / 3.2:.0f} to {100 * sq_w[1] / 3.2:.0f} %); RSS {100 * sq_r[0] / 3.2:.0f} to {100 * sq_r[1] / 3.2:.0f} %',
    'WIDE', 'arch 22 to 41 %')
# guard holes
rec('L5', 'lid', 'guard holes over r 31 to 35', 'Dia 4.0 [arch M-F01, V4]', 'RULE', 'brief 10.8: 2.5 or smaller (a Dia 3.18 magnet passes a 4.0 hole)')
# bayonet direction and the sweep of the lugs over the drum's underside
lugs = (90.0, 205.0, 330.0)
probe = (230.7, 254.7)          # intake probe and rails, t -36 to -14 at r 52.5
def sweeps(sign):
    out = []
    for a in lugs:
        a0, a1 = a - 10.0, a + 10.0
        if sign < 0:   # lock clockwise (arch): lug enters 30 deg CW of its locked place in drum frame
            out.append((a0 - 30.0, a1))
        else:          # lock counter-clockwise (brief 10.8)
            out.append((a0, a1 + 30.0))
    return out
for nm, sgn in (('clockwise (arch 3.2, D6)', -1), ('counter-clockwise (brief 10.8)', +1)):
    sw = sweeps(sgn)
    hit = [s for s in sw if s[0] < probe[1] and s[1] > probe[0]]
    rec('L6', 'lid', f'lug sweep with the drum locked {nm}', ', '.join(f'{a:.0f}-{b:.0f}' for a, b in sw) + (f'; overlaps the intake probe {probe[0]:.0f}-{probe[1]:.0f}' if hit else '; clear of the probe'),
        'CLASH' if hit else 'OK', 'probe rails hang to z 4.5 (4.0 pressed), lug tops z 4.2')
# hook foot when pressed
rec('L7', 'lid', 'hook foot underside when pressed 0.5 to turn', f'z {1.95 - 0.5:.2f}', 'MINOR', 'lid 10: hook feet above z 1.5 inside r 54')
# hook load case (brief 10.8: 45 N, shock included)
for nm, s15 in (('top skin ring plate', 2.22), ('hook foot', 2.12), ('cap band', 1.62)):
    s45 = s15 * 3
    rec('L8', 'lid', f'{nm} at the 45 N load case of brief 10.8 (arch stress at 15 N x 3)', f'{s45:.1f} MPa, factor {10.0 / s45:.1f} on 10 MPa at 130 C', 'INFO', 'arch reports factors 4.5 / 4.7 / 6.2 at 15 N')

# ======================================================================================================
# 7. SCREWS: lengths, engagement, blind holes
# ======================================================================================================
print('\n=== 7. Screws ===')
# columns: M3x14 button head from below, under-head at the deck underside z 10.2
for L in (14.0, 12.0):
    tip = 10.2 + L
    nut = (19.0, 19.0 + 2.4)           # nut pulled down onto the slot floor
    margin = 24.5 - tip
    worst = margin - 0.35 - MJF - MJF   # screw +js15, hole depth print, deck thickness print
    rec('C1', 'screws', f'column M3 x {L:.0f}: tip z {tip:.1f}, beyond the nut {tip - nut[1]:.1f}, to the blind end z 24.5',
        f'{margin:.2f} nominal, {worst:.2f} worst', 'BOTTOMS' if worst < 0 else 'OK', 'ISO 7380 length +-0.35 (est. js15)')
rec('C2', 'screws', 'column screws carry the lid while hot with no metal spacer', '4 x M3 through 6.8 mm of nylon', 'RULE', 'brief 10.5 item 4; R1 6.1 hot parts')
# head shell M3x8 socket cap: washer on the spacer top z 40.0
tip = 40.0 + 0.5 - 8.0
rec('C3', 'screws', 'head shell M3 x 8: tip z vs nut (33.0-35.4) and boss bottom 32.5', f'tip {tip:.1f}: full nut, flush with the boss bottom', 'OK', '')
rec('C4', 'screws', 'head-floor spacer 3.0 (bought) vs printed boss 3.0 +-0.3', 'boss 2.7: head floor free to lift 0.3; boss 3.3: spacer loose, nylon clamped', 'RATTLE/CREEP', '')
# top ring M3x10
seat = 54.6 - 1.75
tip = seat - 10.0
rec('C5', 'screws', 'top ring M3 x 10: head seat z 52.85, tip z', f'{tip:.2f}: through the nut (44.3-46.7) by {44.3 - tip:.2f}, {tip - 41.9:.2f} above the hole bottom', 'OK', '')
rec('C6', 'screws', 'head-post nuts: insertion step', 'none in 6.4 (B1 lists column and collar nuts only)', 'MISSING', '12 nuts in the count, 8 in the steps')
rec('C7', 'screws', 'M2 x 3 bell-face screws: reach into the bell', f'{3.0 - 1.2:.1f} mm vs R6 limit "depth - 0.3" (depth about 2, est.)', 'RISK', 'choose at G1 as for the base screws')
rec('C8', 'screws', 'M2 countersunk lengths 3.5 and 4.5 (arch 3.4)', 'not standard lengths', 'BUY', 'DIN 7991 / ISO 10642 list 3, 4, 5, 6; ISO 10642 starts at M3')
rec('C9', 'screws', 'wheel to cup: 3 x M2 countersunk heads in the printed hub ring', 'cone in nylon, hot, 12,000 rpm', 'CREEP', 'brief 10.5 item 4: metal under screws loaded hot; balance 8 mg')

# ======================================================================================================
# 8. CABLES, PLUGS AND HOLES
# ======================================================================================================
print('\n=== 8. Cables and holes ===')
plug6, plug5, plug2, plug_t, cab2 = 10.0, 8.75, 4.25, 3.6, 0.8 * 2     # PicoBlade plug widths: 5-circuit from arch U-5, + 1.25 per circuit (est.)
d = 21.75
for nm, w in (('6-circuit plug (5-circuit 8.75 + 1.25, est.)', plug6), ('6-circuit plug as the arch says (9.2)', 9.2)):
    sw = math.sqrt(26.0 ** 2 - (w / 2) ** 2) - d
    rec('K1', 'cables', f'front kidney slot width at the ends of a {nm}', f'{sw:.2f} nominal, {sw - MJF:.2f} with the slot printed small, plug {plug_t}', 'TIGHT' if sw - MJF < plug_t else 'OK', '')
hole_w, hole_h = 9.6, 4.3
for nm, wdt in (('nominal', hole_w), ('printed -0.3', hole_w - MJF)):
    side = wdt - plug5
    rec('K2', 'cables', f'skin hole / neck hole ({nm}): 5-circuit plug past the 2-wire exhaust cable already in it', f'{side:.2f} beside the plug; the cable needs 1.6 flat or 0.8 on edge',
        'JAM' if side < 0.8 else 'TIGHT', 'D4 and B6 push the plug past the other cable')
# service channel interior r 50.5-54.5 vs the plugs that point into it
for nm, rc, w in (('M-E03 J1 (5-circuit) plug, header r 43.0-54.4', (43.0 + 54.4) / 2, plug5), ('exhaust probe plug, header r 47.2-54.85', (47.2 + 54.85) / 2, plug2)):
    lo_, hi_ = rc - w / 2, rc + w / 2
    rec('K3', 'cables', f'{nm}: plug r {lo_:.1f}-{hi_:.1f} vs channel inner wall r 49.5-50.5', f'{min(hi_, 50.5) - max(lo_, 49.5):.1f} mm overlap', 'CLASH?',
        'plug bodies stand about 4.6 beyond the mouth (est.) and the mouths are 0.5 and 3.5 from the open end t +9.5')
# cable lengths (paths: my estimate from the arch's coordinates)
drum_path = 6 + (50.4 - 28.0) + 2.5 + (25.0 - 11.5) + (14.5 - 6.0) + 4.6
rec('K4', 'cables', 'drum cable path J5 -> neck hole -> groove -> skin hole -> channel -> M-E03 J1', f'{drum_path:.0f} mm of 100 (arch 64)', 'OK',
    'slack 36 must let the halves open about 30 mm to plug J1, then go back through the neck hole into a neck closed by the head')
rec('K5', 'cables', '300 mm spare-probe cable in J7 in the normal build', 'no stated stowage of 300 mm and the free plug', 'MISSING', 'it is a 10th plug in step B7')
rec('K6', 'cables', 'pack leads: USE 153 mm to J1 in the front D-space (path about 35)', 'about 118 mm slack to fold; not in arch 3.8', 'MISSING', 'R7 3.2')
rec('K7', 'cables', 'Jauch leads 70 mm, gauge UNCONFIRMED, into WAGO 2060 (24-18 AWG only)', '26 AWG would not hold (R8 3.1)', 'RISK', '')
rec('K8', 'cables', 'motor leads up through the board slot into J1 entries 1.0 from the slot edge', 'bend radius up to 5.3 if the leads use the +y side of the slot', 'OK', 'fiddly; say it in the guide')

# supply wires 110 mm: path 66 [arch 3.8]; to push them into E1-J3 the board is held beside the head (about 40 mm away, est.)
rec('K9', 'cables', 'supply wires: path 66 + about 40 to hold the board beside the head while pushing them in', f'{66 + 40} of 110 mm', 'TIGHT', 'the 44 mm of slack is used up by the step itself')
jauch_path = math.hypot(23.5 - 0.5, 26.0) + 5.0 + 5.0 + 5.0
rec('K10', 'cables', 'Jauch 70 mm leads: pack end (x -23.5) round to the E1-J2 entries at x -5.5 (entries face +x)', f'about {jauch_path:.0f} mm: {70 - jauch_path:.0f} mm left to lift the board', 'TIGHT', 'est.; the board can only be tilted, not held beside the head')

# ======================================================================================================
# 8b. ZONE HEIGHTS ON THE BOARDS AGAINST R8 PART HEIGHTS
# ======================================================================================================
print('\n=== 8b. Board zone heights vs R8 ===')
for zn, lim, parts in (('fan board Z1 "motor driver with its capacitors"', 1.0, [('MCF8316A VQFN', 1.0), ('VM bulk 10 uF 25 V 1206 X7R', 1.8), ('0805 X5R 10 uF', 1.25)]),
                       ('fan board Z3 "fuse chip, monitor, converters, isolator"', 1.2, [('TPS259621 HSOIC-8', 1.7), ('INA219 SOT-23-8', 1.45), ('ADS1115 VSSOP-10', 1.1), ('2N7002 SOT-23', 1.1)]),
                       ('head board top "1.0 elsewhere"', 1.0, [('USBLC6-2SC6 SOT-23-6', 1.45), ('AO3401A SOT-23', 1.45), ('2N7002 SOT-23', 1.1), ('LIS2DH12 LGA', 1.0)])):
    over = [f'{n} {h}' for n, h in parts if h > lim + 1e-9]
    rec('Z1', 'zones', f'{zn}: limit {lim}', ', '.join(over) if over else 'all inside', 'OVER' if over else 'OK', 'R8 3.10 heights (several recalled); physical room exists (floor 5.0 above the fan board, ring 1.5 above the head board)')
# head board deflection under 10 N at the centre, four posts on a 49 mm square (FR-4 1.0, E 18 to 24 GPa est.)
for nm, coef in (('edges simply supported (lower bound)', 0.0116), ('four corner points (upper bound, est.)', 0.025)):
    for E in (18000.0, 24000.0):
        D = E * 1.0 ** 3 / (12 * (1 - 0.15 ** 2))
        w = coef * 10.0 * 49.0 ** 2 / D
        rec('D1', 'button', f'board deflection, {nm}, E {E / 1000:.0f} GPa', f'{w:.2f} mm', 'INFO', 'arch 0.22')
rec('D2', 'fits', 'button cap Dia 48.0 (printed) in the ring bore Dia 48.6 (machined): a moving part', f'0.30/side nominal, {0.3 - MJF / 2:.2f} worst', 'RULE', 'R1 6.1 and arch 2.2 class M: 0.6/side for a button')
rec('D3', 'hall', 'M-E03 inboard end r 30.5 to 31 sits in the bellmouth root (top surface z 12.03, lip surface z 11.03 at r 30.5)', 'board z 10.7 to 11.5', 'NOTE',
    'the window joins the fan chamber to the inlet plenum: vias on M-E03 must be tented or filled, sealant all round')
rec('D4', 'hat', 'thermostat pocket inner edge r 15.2 vs boss r 15.0', '0.2 mm land, cutter corner R >= 0.5 (R1 6.3)', 'MINOR', 'the boss foot fillet enters the pocket')
rec('D5', 'tools', 'tools the steps need that 6.1 or BP-22 do not list', '1.3 mm key (BP-22 lists 2.0 and 2.5), small flat screwdriver for the WAGO buttons, pin for re-pinning a PH plug (R7 11), 3.3 ohm 5 W resistor (R7 11)', 'MISSING', '')

# ======================================================================================================
# 9. COUNTS
# ======================================================================================================
print('\n=== 9. Counts ===')
made = ['M-FW01', 'M-F01', 'M-F02', 'M-T01', 'M-T02', 'M-FW02', 'M-FW02b', 'M-FW03', 'M-G01', 'M-G02', 'M-G03', 'M-G05', 'M-E01', 'M-E02', 'M-E03', 'M-E04']
tools = ['M-X08', 'M-X09', 'M-X10']
m3 = dict(columns=4, fan_board=3, head_shell=4, top_ring=4)
m2 = dict(motor=4, bell=2, wheel=3)
nuts = 4 + 4 + 4
plugs = dict(pack=1, head_cable=2, drum_cable=2, exhaust=2, intake=2, probe_cable_J7=1)
wires = dict(motor=3, thermostat=2, supply=4)
rec('N1', 'counts', 'made designs / fitted pieces / tools', f'{len(made)} / {len(made) - 1 + 1} / {len(tools)}', 'OK', 'arch 16 / 16 / 3')
rec('N2', 'counts', 'M3 screws / nuts / M2 screws / washers / spacers', f'{sum(m3.values())} / {nuts} / {sum(m2.values())} / 7 / 4', 'OK', 'arch 15 / 12 / 9')
rec('N3', 'counts', 'plugs pushed in by the steps', f'{sum(plugs.values())} (the arch counts 9; B7 also fits the 300 mm probe cable)', 'DIFF', '')
rec('N4', 'counts', 'wire ends into push-in terminals', f'{sum(wires.values())} (+2 with the Jauch pack, +2 bench supply)', 'OK', 'arch 9')

# ======================================================================================================
summary = {}
for r in RES:
    summary[r['verdict']] = summary.get(r['verdict'], 0) + 1
print('\nverdicts:', ', '.join(f'{k} {v}' for k, v in sorted(summary.items())))
with open(os.path.join(HERE, 'P1_r2_check_fit.json'), 'w') as f:
    json.dump(dict(results=RES, summary=summary), f, indent=1)
print('wrote P1_r2_check_fit.json;', len(RES), 'checks')
