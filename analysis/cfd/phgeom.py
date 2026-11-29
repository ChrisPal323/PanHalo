"""
PanHalo V2 - parametric axisymmetric geometry of the dome interior (fluid domain).

All lengths in the parameter dictionary are in millimetres, temperatures in deg C.
The fluid domain is described as closed polylines in the (r, z) half-plane:
one outer loop (counter-clockwise, fluid on the left) plus rectangular "islands"
(the solid lands between the slots of the basket band).

Every polyline segment carries a patch name.  Segments on the axis carry "axis".

Coordinate system: z up, origin at the centre of the pan floor.
"""
import copy
import math

import numpy as np

DEFAULTS = dict(
    # ---------------- pan ----------------
    R_floor=120.0,      # pan floor radius
    R_rim=140.0,        # pan rim (inner) radius
    H_pan=50.0,         # pan wall height
    # ---------------- lid / dome ----------------
    lift=0.75,          # rim leak gap = uniform lift of the lid above the rim
    rim_land=4.0,       # radial length of the rim contact land (= glass thickness)
    H_dome=65.0,        # rise of the dome inner surface from rim to flat ceiling
    r_flat=66.0,        # radius where the flat ceiling ends and the dome arc starts
    dome_exp=2.0,       # super-ellipse exponent of the arc (2 = ellipse)
    n_arc=48,           # number of straight segments used for the dome arc
    t_glass=4.0,        # glass thickness (thermal BC + rim land only)
    R_hole=52.0,        # radius of central hole in the glass
    # ---------------- central module ----------------
    R_basket_o=45.0,    # basket outer radius
    t_wall=1.0,         # basket wall thickness
    basket_drop=50.0,   # tray underside is this far below the ceiling
    t_tray=1.0,         # tray thickness
    band_h=15.0,        # height of perforated band above tray top
    band_open=0.40,     # open-area fraction of band
    n_slots=3,          # band modelled as n annular slots of equal height
    cart_gap=16.0,      # cartridge inlet face height above tray top
    R_cart=42.0,        # radius of cartridge inlet face (CFD outlet)
    R_flange=64.0,      # deflector flange outer radius
    slot_h=4.0,         # air-wash slot height (flange top to glass ceiling)
    t_flange=1.0,       # flange thickness
    L_ann=10.0,         # length of air-wash annulus above the ceiling plane
    scheme='T',         # 'T' = air-wash annulus + rim leak ; 'R' = rim make-up only
    # ---------------- operating point ----------------
    Q_Ls=5.0,           # exhaust flow through the cartridge face, L/s at T_amb
    T_amb=25.0,
    T_floor=230.0,      # pan floor temperature
    T_wall=180.0,       # pan side wall temperature
    p_amb=101325.0,     # Pa
    h_ext=12.0,         # W/m2K outside of glass (convection + radiation)
    k_glass=1.0,        # W/mK
    eps_pan=0.8, eps_glass=0.9, eps_ss=0.3, eps_cart=0.9,
    radiation=True,
    # ---------------- fume scalar ----------------
    Sc=1.0, Sct=0.85,
    water_gs=0.3,       # g/s water vapour released by the pan floor (post-processing only)
    RH_amb=0.5,         # ambient relative humidity (post-processing only)
    # ---------------- mesh ----------------
    wedge_deg=5.0,
    h_wall=0.20,        # cell size at walls (mm)
    wall_d0=0.4,        # distance over which h_wall is held (mm)
    growth=0.18,        # d(size)/d(distance) away from walls
    h_core=2.0,         # max cell size
    h_jet=0.10,         # growth rate of size with distance from the glass (wall jet zone)
    gap_cells=6,        # min cells across the rim gap
    slot_cells=8,       # min cells across a band slot
    aw_cells=14,        # min cells across the air-wash slot
    refine=1.0,         # global refinement factor (divides all sizes)
    # ---------------- numerics ----------------
    ramp_iters=200,     # outlet mass flow ramped from 0 over this many SIMPLE iterations
    laminar=False,      # True: no turbulence model
    second_order=True,  # False: first-order upwind convection
    relax={},           # override under-relaxation factors: U, h, p_rgh, turb, rho
    # ---------------- geometry preset ----------------
    geom='provisional',  # 'provisional' (cases T_*, R_*) or 'final' (V2 final geometry, cases final_*)
    # ---------------- final geometry only (document frame: z = 0 at the glass top at the hole edge, mm) --------
    gR_out=172.0,       # glass outer sphere radius (lead decisions 8.2)
    g_hole=46.0,        # glass hole radius
    g_edge=140.0,       # glass edge radius
    seat_z=-73.4,       # 12 in seat plane = underside of the silicone land at r 149 (CAD v3: -73.0 - 7.5 tan 3 deg)
    pan_rim_r=149.0,    # pan wall centre at the rim (12 in seat)
    pan_t=3.0,          # pan wall thickness at the rim
    pan_depth=50.0,     # pan rim top to pan floor
    fin_r=124.33,       # inner face of the 10 in seal fin / foot (rim silicone, CAD v3)
    fin_z=-66.0,        # 10 in seat foot underside
    block_r=135.0,      # inner face of the silicone corner block under the glass edge
    ann_ri=36.5, ann_ro=42.0,   # make-up annulus (well outer wall / sleeve inner wall)
    ann_top=3.7,        # top of the annulus = make-up inlet face (under-deck channel floor)
    sleeve_z=-7.0,      # sleeve end (slot inlet roof)
    sleeve_ro=44.75,    # sleeve outer radius (nut starts here)
    sleeve_round=2.4,   # inner bottom round of the sleeve
    nut_z56=-9.0,       # nut underside at r 56 (straight roof line from the sleeve end)
    nut_gap=0.3,        # nut lip below the glass
    nut_lip_t=0.4,      # nut lip ends where it is this thin
    well_z=-12.0,       # well bottom
    chim_r=35.0,        # chimney outer face (cartridge)
    cap_z=-13.5,        # top cap = slot floor at the slot inlet (flat inside r 42)
    floor_mid=(56.0, -14.6),    # shaping point of the quadratic slot floor (CAD v3)
    slot_h_in=6.5, slot_h_exit=4.5,
    cap_r=72.0,         # cap outer radius = slot exit radius
    cap_lip=0.0,        # extra radial overhang of the cap lip beyond cap_r (short-circuit fix study), mm
    cap_lip_drop=0.0,   # (unused; kept for parameter-file compatibility)
    basket_r=72.5,      # basket outer radius
    basket_t=0.5,       # basket wall (incl. flame-trap sleeve) in the model
    band_top=-18.0, band_bot=-33.0,  # perforated band (lead decisions 8.3)
    band_rows=4,        # band modelled as this many annular slots with the same open area
    tray_z=-36.0,       # tray underside
    pack_ri=31.0, pack_ro=70.0,      # pleat pack ID / OD radius
    pack_top=-15.5, pack_bot=-33.5,  # pleat pack z extent (bottom cap top at -33.5)
    gap_top=-18.0,      # top of the annular gap between band and pack (cap skirt + G5 bead)
    pack_d=8.9565e7,    # Darcy coefficient (1/m2) of the radial pleat pack (README "Final geometry")
    pack_axial=100.0,   # axial / radial resistance ratio in the pack (vertical pleats potted top and bottom)
    entry_K=0.90,       # lumped loss of puck foot gap + under-deck channel + turn + posts, on the annulus velocity
    entry_L=4.0,        # length of the porous entry-loss zone at the top of the annulus (mm)
    seep_mode='fixed',  # 'fixed': seated rim, fixed seepage inflow seep_Ls ; 'gap': open gap of height lift to ambient
    seep_Ls=0.10,       # seated-rim seepage (L/s at 25 C)
    U_rim=9.0,          # silicone rim (about 5 mm, k 0.25) + outside film, W/m2K
    vf_ng=4, vf_nphi=192,       # view-factor quadrature (Gauss points per element, azimuth samples); fix studies use 3 / 96
    eps_sil=0.9, eps_pps=0.9,
    T_makeup=None,      # make-up air temperature at the hub annulus inlet (C); None = T_amb (review coupling check only)
)

# operating point / pan of the final geometry (overrides of shared keys)
FINAL = dict(geom='final', Q_Ls=4.0, R_floor=125.0, t_glass=3.0, lift=0.75, H_pan=50.0, T_floor=230.0, T_wall=180.0)


def params(**over):
    p = copy.deepcopy(DEFAULTS)
    if over.get('geom') == 'final':
        p.update(copy.deepcopy(FINAL))
    for k, v in over.items():
        if k not in p:
            raise KeyError("unknown parameter %r" % k)
        p[k] = v
    return p


def is_final(p):
    return p.get('geom', 'provisional') == 'final'


# ============================================================================================
# FINAL geometry (lead decisions section 8, CAD v3 detail for the slot roof / floor and rim)
# document frame: z = 0 at the glass top surface at the hole edge (r 46), z up, mm
# ============================================================================================
class FinalGlass(object):
    def __init__(self, p):
        self.R = p['gR_out']
        self.Ri = p['gR_out'] - p['t_glass']
        self.zc = -math.sqrt(self.R ** 2 - p['g_hole'] ** 2)

    def top(self, r):
        return self.zc + math.sqrt(self.R ** 2 - r * r)

    def under(self, r):
        return self.zc + math.sqrt(self.Ri ** 2 - r * r)


def final_derived(p):
    G = FinalGlass(p)
    d = dict(G=G)
    d['z_pr'] = p['seat_z'] - p['lift']                    # pan rim top
    d['z_floor'] = d['z_pr'] - p['pan_depth']             # pan floor
    d['r_pan_in'] = p['pan_rim_r'] - 0.5 * p['pan_t']
    d['r_pan_out'] = p['pan_rim_r'] + 0.5 * p['pan_t']
    k = (p['sleeve_z'] - p['nut_z56']) / (56.0 - p['sleeve_ro'])
    d['nut_line'] = lambda r: p['sleeve_z'] - (r - p['sleeve_ro']) * k
    r = 56.0
    while G.under(r) - p['nut_gap'] - d['nut_line'](r) > p['nut_lip_t']:
        r += 0.05
    d['r_lip'] = r
    ri, re = p['ann_ro'], p['cap_r']
    f0 = p['sleeve_z'] - p['slot_h_in']
    rm, zm = p['floor_mid']
    f1 = G.under(re) - p['slot_h_exit']
    x1, x2 = rm - ri, re - ri
    c2 = ((f1 - f0) - (zm - f0) * x2 / x1) / (x2 * x2 - x1 * x2)
    c1 = (zm - f0 - c2 * x1 * x1) / x1
    d['floor'] = lambda rr: f0 if rr <= ri else f0 + c1 * (rr - ri) + c2 * (rr - ri) ** 2
    d['z_exit_floor'] = f1
    d['z_exit_roof'] = G.under(re)
    d['r_exit'] = re
    # band slots (equal pitch, slot centred in each pitch)
    n = int(p['band_rows'])
    H = p['band_top'] - p['band_bot']
    pitch = H / n
    hs = H * p['band_open'] / n
    zt, zb = [], []
    for i in range(n):
        zc = p['band_top'] - pitch * (i + 0.5)
        zt.append(zc + 0.5 * hs)
        zb.append(zc - 0.5 * hs)
    d['slot_zt'], d['slot_zb'], d['slot_hgt'] = zt, zb, hs
    d['R_bi'] = p['basket_r'] - p['basket_t']
    d['pack_top'] = lambda rr: min(p['pack_top'], d['floor'](rr) - 2.0)
    return d


def build_final(p):
    d = final_derived(p)
    G = d['G']
    L = []
    zf, zpr = d['z_floor'], d['z_pr']
    L.append((0.0, zf, 'pan_floor'))
    L.append((p['R_floor'], zf, 'pan_wall'))
    L.append((d['r_pan_in'], zpr, 'pan_rim'))
    L.append((d['r_pan_out'], zpr, 'rim_inlet'))
    L.append((d['r_pan_out'], p['seat_z'], 'rim_seal'))
    L.append((p['block_r'], p['seat_z'], 'rim_seal'))
    L.append((p['block_r'], p['fin_z'], 'rim_seal'))
    L.append((p['fin_r'], p['fin_z'], 'rim_seal'))
    # glass underside from the fin inward to the nut lip
    r0, r1 = p['fin_r'], d['r_lip']
    n = 40
    for i in range(n):
        r = r0 + (r1 - r0) * i / n
        L.append((r, G.under(r), 'glass'))
    L.append((r1, G.under(r1), 'nut'))
    L.append((r1, d['nut_line'](r1), 'nut'))
    L.append((p['sleeve_ro'], p['sleeve_z'], 'hub'))
    rr = p['sleeve_round']
    L.append((p['ann_ro'] + rr, p['sleeve_z'], 'hub'))
    for a in (30.0, 60.0):
        L.append((p['ann_ro'] + rr - rr * math.sin(math.radians(a)), p['sleeve_z'] + rr - rr * math.cos(math.radians(a)), 'hub'))
    L.append((p['ann_ro'], p['sleeve_z'] + rr, 'hub'))
    L.append((p['ann_ro'], p['ann_top'] - p['entry_L'], 'hub'))     # vertex for the entry-zone line
    L.append((p['ann_ro'], p['ann_top'], 'makeup_inlet'))
    L.append((p['ann_ri'], p['ann_top'], 'hub'))
    L.append((p['ann_ri'], p['ann_top'] - p['entry_L'], 'hub'))
    L.append((p['ann_ri'], p['well_z'], 'hub'))
    L.append((p['chim_r'], p['well_z'], 'cap'))
    L.append((p['chim_r'], p['cap_z'], 'cap'))
    L.append((p['ann_ro'], p['cap_z'], 'cap'))
    m = 16
    for i in range(1, m):
        r = p['ann_ro'] + (p['cap_r'] - p['ann_ro']) * i / m
        L.append((r, d['floor'](r), 'cap'))
    zx = d['z_exit_floor']
    if p['cap_lip'] > 0:
        # longer cap lip (fix study): the slot floor is extended beyond r 72 parallel to the glass (constant
        # exit height), so the jet leaves at r 72 + cap_lip and the lip (1 mm thick) overhangs the band top
        tip = p['cap_r'] + p['cap_lip']
        for i in range(0, 7):
            r = p['cap_r'] + p['cap_lip'] * i / 6
            L.append((r, G.under(r) - p['slot_h_exit'], 'cap'))
        L.append((tip, G.under(tip) - p['slot_h_exit'] - 1.0, 'cap'))
        zu = G.under(p['basket_r']) - p['slot_h_exit'] - 1.0
        L.append((p['basket_r'], zu, 'basket_out'))
        if zu <= d['slot_zt'][0] + 0.2:
            raise ValueError('cap lip underside reaches the top band slot')
        d['z_exit_floor'] = G.under(tip) - p['slot_h_exit']
        d['z_exit_roof'] = G.under(tip)
        d['r_exit'] = tip
    else:
        L.append((p['cap_r'], zx, 'cap'))
        L.append((p['cap_r'], p['band_top'], 'basket_out'))            # cap edge + rolled rim
        L.append((p['basket_r'], p['band_top'], 'basket_out'))
    zt, zb = d['slot_zt'], d['slot_zb']
    nb = len(zt)
    Rbo, Rbi = p['basket_r'], d['R_bi']
    L.append((Rbo, zt[0], 'band'))                    # roof of the top slot, going inward
    L.append((Rbi, zt[0], 'band'))                    # basket inner face up to the gap top
    L.append((Rbi, p['gap_top'], 'cart_wall'))
    L.append((p['pack_ro'], p['gap_top'], 'cart_wall'))
    # pack top follows the conical cap underside (cap 1.2 + potting 0.8 below the slot floor)
    for i in range(12):
        r = p['pack_ro'] - (p['pack_ro'] - p['ann_ro']) * i / 12
        L.append((r, d['pack_top'](r), 'cart_wall'))
    L.append((p['ann_ro'], p['pack_top'], 'cart_wall'))
    L.append((p['pack_ri'], p['pack_top'], 'outlet'))
    L.append((0.0, p['pack_top'], 'axis'))
    L.append((0.0, p['pack_bot'], 'cart_wall'))
    L.append((p['pack_ri'], p['pack_bot'], 'cart_wall'))           # vertices for the pack-zone lines
    L.append((p['pack_ro'], p['pack_bot'], 'cart_wall'))
    L.append((Rbi, p['pack_bot'], 'band'))
    L.append((Rbi, zb[nb - 1], 'band'))               # floor of the bottom slot, going outward
    L.append((Rbo, zb[nb - 1], 'basket_out'))
    L.append((Rbo, p['tray_z'], 'tray'))
    L.append((0.0, p['tray_z'], 'axis'))
    loops = [L]
    for i in range(nb - 1):
        z_up, z_lo = zb[i], zt[i + 1]                 # land between slot i (above) and slot i+1 (below)
        loops.append([(Rbi, z_lo, 'band'), (Rbi, z_up, 'band'), (Rbo, z_up, 'basket_out'), (Rbo, z_lo, 'band')])
    # internal lines embedded in the mesh (zone boundaries), (r1, z1, r2, z2)
    emb = [(p['pack_ri'], p['pack_bot'], p['pack_ri'], p['pack_top']),
           (p['pack_ro'], p['pack_bot'], p['pack_ro'], min(d['pack_top'](p['pack_ro']), p['gap_top'])),
           (p['ann_ri'], p['ann_top'] - p['entry_L'], p['ann_ro'], p['ann_top'] - p['entry_L'])]
    return dict(loops=loops, d=d, embedded=emb)


def final_zones(p):
    """Cell zones (by centroid, mm): name -> function(r, z) -> bool."""
    d = final_derived(p)
    ptop = np.vectorize(d['pack_top'])
    return {
        'pack': lambda r, z: (r > p['pack_ri']) & (r < p['pack_ro']) & (z > p['pack_bot']) & (z < ptop(np.clip(r, 0, p['pack_ro']))),
        'entry': lambda r, z: (r > p['ann_ri']) & (r < p['ann_ro']) & (z > p['ann_top'] - p['entry_L']),
    }


def final_solids(p):
    """Closed polygons (document frame, mm) of solid parts for figures."""
    d = final_derived(p)
    G = d['G']
    polys = {}
    rs = [p['g_hole'] + (p['g_edge'] - p['g_hole']) * i / 80 for i in range(81)]
    polys['glass'] = [(r, G.top(r)) for r in rs] + [(r * G.Ri / G.R, G.zc + (G.top(r) - G.zc) * G.Ri / G.R) for r in rs[::-1]]
    zf, zpr = d['z_floor'], d['z_pr']
    t = p['pan_t']
    polys['pan'] = [(0, zf), (p['R_floor'], zf), (d['r_pan_in'], zpr), (d['r_pan_out'], zpr),
                    (d['r_pan_out'] - 0.6, zpr - 6), (p['R_floor'] + 2.5, zf - t), (0, zf - t)]
    ge = (p['g_edge'], G.top(p['g_edge']))
    polys['rim'] = [(p['fin_r'], G.under(p['fin_r'])), (p['fin_r'], p['fin_z']), (p['block_r'], p['fin_z']),
                    (p['block_r'], p['seat_z']), (166.0, p['seat_z'] - 1.0), (166.0, p['seat_z'] + 0.6),
                    (ge[0] + 1.2, p['seat_z'] + 2.0), (ge[0] + 1.2, ge[1] + 1.0), (ge[0] - 3.0, ge[1] + 1.2),
                    (p['g_edge'] - 3.0, G.top(p['g_edge'] - 3.0))] + \
        [(r, G.under(r)) for r in np.linspace(p['g_edge'] - 3.0, p['fin_r'], 12)]
    polys['hub'] = [(p['ann_ro'], p['ann_top']), (56.0, p['ann_top']), (56.0, 1.2), (p['sleeve_ro'], 1.2),
                    (p['sleeve_ro'], p['sleeve_z']), (p['ann_ro'], p['sleeve_z'])]
    polys['well'] = [(p['chim_r'], p['ann_top']), (p['ann_ri'], p['ann_top']), (p['ann_ri'], p['well_z']), (p['chim_r'], p['well_z'])]
    rl = d['r_lip']
    polys['nut'] = [(p['sleeve_ro'], p['sleeve_z'])] + [(r, d['nut_line'](r)) for r in np.linspace(p['sleeve_ro'], rl, 10)] + \
        [(rl, G.under(rl) - p['nut_gap'])] + [(r, G.under(r) - p['nut_gap']) for r in np.linspace(rl, 56.0, 6)] + \
        [(56.0, G.under(p['g_hole']) - 1.2), (p['sleeve_ro'], G.under(p['g_hole']) - 1.2)]
    fl = [(r, d['floor'](r)) for r in np.linspace(p['ann_ro'], p['cap_r'], 20)]
    polys['cap'] = [(p['chim_r'], p['cap_z']), (p['ann_ro'], p['cap_z'])] + fl + \
        [(p['cap_r'], p['band_top']), (p['pack_ro'], p['gap_top'])] + \
        [(r, d['pack_top'](r)) for r in np.linspace(p['pack_ro'], p['ann_ro'], 12)] + [(p['chim_r'], p['pack_top'])]
    polys['chimney'] = [(p['chim_r'] - 1.5, p['pack_top']), (p['chim_r'], p['pack_top']), (p['chim_r'], 6.5), (p['chim_r'] - 1.5, 6.5)]
    zt, zb = d['slot_zt'], d['slot_zb']
    Rbo, Rbi = p['basket_r'], d['R_bi']
    pieces = [[(Rbi, zt[0]), (Rbo, zt[0]), (Rbo, p['band_top']), (Rbi, p['band_top'])]]
    for i in range(len(zt) - 1):
        pieces.append([(Rbi, zt[i + 1]), (Rbo, zt[i + 1]), (Rbo, zb[i]), (Rbi, zb[i])])
    pieces.append([(0.0, p['tray_z']), (Rbo, p['tray_z']), (Rbo, zb[-1]), (Rbi, zb[-1]), (Rbi, p['pack_bot']), (0.0, p['pack_bot'])])
    polys['basket'] = pieces
    polys['pack'] = [(p['pack_ri'], p['pack_bot']), (p['pack_ro'], p['pack_bot'])] + \
        [(r, d['pack_top'](r)) for r in np.linspace(p['pack_ro'], p['pack_ri'], 16)]
    return polys


def derived(p):
    """Derived heights (mm)."""
    d = {}
    d['z_lid'] = p['H_pan'] + p['lift']
    d['z_ceil'] = d['z_lid'] + p['H_dome']
    d['z_tray'] = d['z_ceil'] - p['basket_drop']
    d['z_tt'] = d['z_tray'] + p['t_tray']
    d['z_out'] = d['z_tt'] + p['cart_gap']
    d['z_fl_top'] = d['z_ceil'] - p['slot_h']
    d['z_fl_bot'] = d['z_fl_top'] - p['t_flange']
    d['z_top'] = d['z_ceil'] + p['L_ann']
    d['R_bi'] = p['R_basket_o'] - p['t_wall']
    d['R_out'] = p['R_rim'] + p['rim_land']
    # band slots
    n = int(p['n_slots'])
    hs = p['band_h'] * p['band_open'] / n          # slot height
    hl = p['band_h'] * (1 - p['band_open']) / n    # land height
    zb, zt = [], []
    z = d['z_tt'] + 0.5 * hl
    for i in range(n):
        zb.append(z)
        zt.append(z + hs)
        z += hs + hl
    d['slot_zb'], d['slot_zt'], d['slot_hgt'], d['land_hgt'] = zb, zt, hs, hl
    return d


def dome_arc(p, d):
    """Points of the dome arc from the rim (R_rim, z_lid) to (r_flat, z_ceil)."""
    a = p['R_rim'] - p['r_flat']
    b = p['H_dome']
    n = int(p['n_arc'])
    e = 2.0 / p['dome_exp']
    pts = []
    for i in range(n + 1):
        t = 0.5 * math.pi * i / n
        c, s = math.cos(t), math.sin(t)
        c = 0.0 if abs(c) < 1e-15 else c
        pts.append((p['r_flat'] + a * (c ** e), d['z_lid'] + b * (s ** e)))
    pts[0] = (p['R_rim'], d['z_lid'])
    pts[-1] = (p['r_flat'], d['z_ceil'])
    return pts


def build(p):
    """Return dict(loops=[[(r, z, patch_of_segment_starting_here), ...], ...], d=derived).

    loops[0] is the outer loop (CCW), further loops are islands (CW seen from the
    fluid, i.e. also 'fluid on the left').
    """
    if is_final(p):
        return build_final(p)
    d = derived(p)
    T = (p['scheme'].upper() == 'T')
    Rf, Rr, Hp = p['R_floor'], p['R_rim'], p['H_pan']
    Ro, Rbo, Rbi = d['R_out'], p['R_basket_o'], d['R_bi']
    zl, zc, ztr, ztt, zo = d['z_lid'], d['z_ceil'], d['z_tray'], d['z_tt'], d['z_out']
    zb, zt = d['slot_zb'], d['slot_zt']
    n = len(zb)

    if not (ztr > 5.0):
        raise ValueError("tray too low")
    if T and not (d['z_fl_bot'] > zt[-1] + 1.0):
        raise ValueError("flange collides with band")
    if not (p['r_flat'] >= (p['R_flange'] if T else Rbo)):
        raise ValueError("r_flat must be >= flange radius")
    if not (zo >= zt[-1]):
        raise ValueError("cartridge face below band top")

    L = []  # (r, z, patch for segment starting at this point)
    L.append((0.0, 0.0, 'pan_floor'))
    L.append((Rf, 0.0, 'pan_wall'))
    L.append((Rr, Hp, 'pan_rim'))
    L.append((Ro, Hp, 'rim_inlet'))
    L.append((Ro, zl, 'glass_edge'))
    arc = dome_arc(p, d)
    for (r, z) in arc[:-1]:
        L.append((r, z, 'glass'))
    if T:
        L.append((p['r_flat'], zc, 'glass'))          # flat ceiling to hole
        L.append((p['R_hole'], zc, 'hole_edge'))
        L.append((p['R_hole'], d['z_top'], 'airwash_inlet'))
        L.append((Rbo, d['z_top'], 'basket_ann'))
        L.append((Rbo, d['z_fl_top'], 'flange_top'))
        L.append((p['R_flange'], d['z_fl_top'], 'flange_tip'))
        L.append((p['R_flange'], d['z_fl_bot'], 'flange_bottom'))
        L.append((Rbo, d['z_fl_bot'], 'basket_out'))
    else:
        L.append((p['r_flat'], zc, 'glass'))
        L.append((p['R_hole'], zc, 'seal'))           # ceiling ring between hole and basket
        L.append((Rbo, zc, 'basket_out'))
    # down the basket outer wall to the roof of the top slot
    L.append((Rbo, zt[n - 1], 'band'))                # slot roof (going inward)
    L.append((Rbi, zt[n - 1], 'band'))                # inner wall up to cartridge plane
    L.append((Rbi, zo, 'cart_rim'))
    L.append((p['R_cart'], zo, 'outlet'))
    L.append((0.0, zo, 'axis'))
    L.append((0.0, ztt, 'tray_top'))
    L.append((Rbi, ztt, 'band'))                      # inner face of bottom half-land
    L.append((Rbi, zb[0], 'band'))                    # slot 1 floor (going outward)
    L.append((Rbo, zb[0], 'basket_out'))              # outer face of bottom half-land + tray edge
    L.append((Rbo, ztr, 'tray_bottom'))
    L.append((0.0, ztr, 'axis'))
    loops = [L]
    # islands: lands between slot i and slot i+1 (fluid on the left => clockwise)
    for i in range(n - 1):
        z0, z1 = zt[i], zb[i + 1]
        isl = [(Rbi, z0, 'band'),         # inner face, going up
               (Rbi, z1, 'band'),         # top face (floor of slot i+1), going outward
               (Rbo, z1, 'basket_out'),   # outer face, going down
               (Rbo, z0, 'band')]         # bottom face (roof of slot i), going inward
        loops.append(isl)
    return dict(loops=loops, d=d)


def outline_segments(p):
    """List of (r1, z1, r2, z2, patch) for all boundary segments (mm)."""
    g = build(p)
    segs = []
    for L in g['loops']:
        m = len(L)
        for i in range(m):
            r1, z1, name = L[i]
            r2, z2, _ = L[(i + 1) % m]
            segs.append((r1, z1, r2, z2, name))
    return segs


WALL_PATCHES = ['pan_floor', 'pan_wall', 'pan_rim', 'glass_edge', 'glass', 'hole_edge', 'seal',
                'basket_ann', 'flange_top', 'flange_tip', 'flange_bottom', 'basket_out',
                'band', 'cart_rim', 'tray_top', 'tray_bottom',
                # final geometry
                'rim_seal', 'nut', 'hub', 'cap', 'tray', 'cart_wall']
OPEN_PATCHES = ['rim_inlet', 'airwash_inlet', 'outlet', 'makeup_inlet']


def solids_for_plot(p):
    """Closed polygons (mm) of the solid parts, for drawing outlines in figures."""
    d = derived(p)
    T = (p['scheme'].upper() == 'T')
    tg = p['t_glass']
    polys = {}
    # pan (3 mm thick, drawn outside the fluid)
    tp = 3.0
    Rf, Rr, Hp, Ro = p['R_floor'], p['R_rim'], p['H_pan'], d['R_out']
    polys['pan'] = [(0, 0), (Rf, 0), (Rr, Hp), (Ro, Hp), (Ro, Hp - tp), (Rr + tp * 0.9, Hp - tp),
                    (Rf + tp * 0.9, -tp), (0, -tp)]
    # glass: inner arc + offset outer arc
    arc = dome_arc(p, d)
    inner = [(d['R_out'], d['z_lid'])] + arc + [(p['R_hole'], d['z_ceil'])]
    # outer surface: offset by normal (approximate): build from arc normals
    outer = []
    pts = arc + [(p['R_hole'], d['z_ceil'])]
    for i, (r, z) in enumerate(pts):
        if i == 0:
            tr, tz = pts[1][0] - r, pts[1][1] - z
        elif i == len(pts) - 1:
            tr, tz = r - pts[i - 1][0], z - pts[i - 1][1]
        else:
            tr, tz = pts[i + 1][0] - pts[i - 1][0], pts[i + 1][1] - pts[i - 1][1]
        nn = math.hypot(tr, tz)
        # arc runs CCW (fluid on left) => outward (solid) normal is to the right: (tz, -tr)
        outer.append((r + tg * tz / nn, z - tg * tr / nn))
    polys['glass'] = inner + outer[::-1]
    Rbo, Rbi = p['R_basket_o'], d['R_bi']
    # basket wall pieces
    zb, zt = d['slot_zb'], d['slot_zt']
    pieces = []
    top = d['z_top'] if T else d['z_ceil'] + tg
    zlo = d['z_tray']
    for i in range(len(zb)):
        pieces.append([(Rbi, zlo), (Rbo, zlo), (Rbo, zb[i]), (Rbi, zb[i])])
        zlo = zt[i]
    pieces.append([(Rbi, zlo), (Rbo, zlo), (Rbo, top), (Rbi, top)])
    polys['basket_wall'] = pieces
    polys['tray'] = [(0, d['z_tray']), (Rbo, d['z_tray']), (Rbo, d['z_tt']), (0, d['z_tt'])]
    if T:
        polys['flange'] = [(Rbo, d['z_fl_bot']), (p['R_flange'], d['z_fl_bot']),
                           (p['R_flange'], d['z_fl_top']), (Rbo, d['z_fl_top'])]
        polys['collar'] = [(p['R_hole'], d['z_ceil'] + tg), (p['R_hole'] + 3.0, d['z_ceil'] + tg),
                           (p['R_hole'] + 3.0, d['z_top']), (p['R_hole'], d['z_top'])]
    # cartridge body (above the outlet face)
    polys['cartridge'] = [(0, d['z_out']), (Rbi, d['z_out']), (Rbi, top), (0, top)]
    return polys


if __name__ == '__main__':
    p = params()
    g = build(p)
    for k, v in g['d'].items():
        print(k, v)
    for L in g['loops']:
        print(len(L), L[:3])
