"""
PanHalo V2 - INTERIOR airflow fix study (docs/V2_lead_decisions.md section 10.2 / 10.4): parametric
axisymmetric geometry of the dome interior with the stepped basket, the air-wash nozzle and the flat
mini-pleat cartridge.

Document frame: r, z in mm, z = 0 at the glass top surface at the hole edge (r 46), z up.

The fluid domain is one closed loop (counter-clockwise, fluid on the left).  Porous parts (pleat pack,
carbon honeycomb, perforated basket cone with its mesh sleeve, make-up entry loss) are fluid cell zones
bounded by embedded lines, so the zones are cell-exact.

Outline, from the axis at the pan floor:
  pan floor, pan wall, pan rim (seat slit), rim silicone (flat underside at the seat plane, 10 in fin face),
  glass underside (optional hole ring), nut, hub sleeve, make-up inlet (top of the hub annulus),
  annulus inner wall, well, cap top (cone, nozzle taper, land), lip tip, lip underside, basket drum (solid),
  flange underside, flange end, flange top, drum inner wall, frame ring, clean-plenum outer wall,
  cap underside, chimney inner wall, outlet (top of the honeycomb), axis, dish top, dish end, dish
  underside, axis.
"""
import copy
import math

import numpy as np

import phgeom

# --------------------------------------------------------------------------------------------------------
# parameters (mm, deg C).  Every key of phgeom.DEFAULTS / phgeom.FINAL stays available (the reviewed solver,
# radiation and post-processing code reads them); the keys below are the interior-fix geometry.
# --------------------------------------------------------------------------------------------------------
FIXDEF = dict(
    variant='baseline',
    seat_z=-73.0,          # 10.2.1: one seat plane for all pans (12 in pan of the final runs, seat moved from -73.4)
    fin_z=-73.0,           # 10 in fin extended to the seat plane; rim underside flat from the pan rim to the fin
    # ---- air-wash slot and nozzle (10.2.4) ----
    cap_z=-13.5,           # cap top inside r 42 (slot inlet floor)
    cone_slope=-0.125,     # cap top cone from (42, -13.5): slope of section 9.2 (-4 mm over 32 mm)
    g_up=4.5,              # smallest normal slot gap allowed upstream of the nozzle taper (10.2.4: 4 mm or more)
    taper_r0=68.0,         # nozzle contraction starts (Hermite taper of the normal gap)
    taper_r1=73.5,         # parallel land starts
    lip_r=76.0,            # lip tip = jet exit radius
    noz_gap=2.0,           # exit gap normal to the glass
    lip_t=1.5,             # lip thickness normal to the glass at the tip
    t_cap=1.0,             # cap shell (clean plenum roof = cap top - t_cap)
    # ---- stepped basket (10.2.2) ----
    drum_r=74.0,           # upper drum outer radius (148 mm), solid wall
    drum_t=0.5,
    flange_z=-36.0,        # flange underside
    flange_t=1.0,          # flange (outer tray) plate, z -36 / -35
    step_r=64.0,           # perforated cone: top-outer corner (r 64, z -36)
    step_dr=4.0,           # ... to (r 60, z -43)
    step_dz=7.0,
    layer_a=0.6,           # radial offset of the cone layer's inner face (layer about 1.0 mm thick normal to the cone)
    dish_z=-43.0,          # dish underside
    dish_t=1.0,            # dish top z -42
    # ---- cartridge (10.2.3) ----
    pack_r=69.0,           # pleat field 138 mm
    pack_top_z=-21.0, pack_bot_z=-31.0,
    frame_ri=73.5,         # frame ring + basket ledge, solid from r pack_r to the drum
    chim_ri=33.0,          # chimney inside (honeycomb 66 mm)
    chim_ro=35.0,
    hc_top=6.5,            # top of the honeycomb = outlet
    hc_L=22.0,             # physical honeycomb plug length (resistance basis)
    # ---- resistances (computed in interior_run.resistances unless given) ----
    media_area_m2=0.108,   # net media of the 138 mm field (10.2.3)
    media_pf=1.082,        # pleat-channel factor, clean (analysis/spec_v2/v3_spec_results.json, pack.pf_clean)
    pack_trans=100.0,      # transverse / axial Darcy ratio in the pack (flow vertical only)
    hc_trans=100.0,
    entry_K=0.94,          # lumped make-up entry loss on the annulus velocity (new shadow-gap inlet, see README)
    pack_dax=None, hc_d=None, hc_f=None, band_d=None, band_f=None,   # porous coefficients, set by interior_run.resistances
    band_K_inertial=None, band_K_perforated=None,
    # ---- fallback: hole ring through the glass (10.4.4), modelled as an annular opening of the vena-contracta area ----
    ring_r=0.0,            # 0 = no ring
    ring_n=16, ring_d=11.0, ring_cd=0.65,
    # ---- mesh ----
    noz_cells=14,          # cells across the nozzle exit
)


def params(**over):
    p = phgeom.params(geom='final')
    p.update(copy.deepcopy(FIXDEF))
    for k, v in over.items():
        if k not in p:
            raise KeyError('unknown parameter %r' % k)
        p[k] = v
    return p


# --------------------------------------------------------------------------------------------------------
def derived(p):
    G = phgeom.FinalGlass(p)
    d = dict(G=G)
    d['z_pr'] = p['seat_z'] - p['lift']                    # pan rim top
    d['z_floor'] = d['z_pr'] - p['pan_depth']              # pan floor
    d['r_pan_in'] = p['pan_rim_r'] - 0.5 * p['pan_t']
    d['r_pan_out'] = p['pan_rim_r'] + 0.5 * p['pan_t']
    k = (p['sleeve_z'] - p['nut_z56']) / (56.0 - p['sleeve_ro'])
    d['nut_line'] = lambda r: p['sleeve_z'] - (r - p['sleeve_ro']) * k
    r = 56.0
    while G.under(r) - p['nut_gap'] - d['nut_line'](r) > p['nut_lip_t']:
        r += 0.05
    d['r_lip'] = r
    Ri, zc = G.Ri, G.zc

    def gap_of(r, z):
        return Ri - math.hypot(r, z - zc)

    def z_of_gap(r, g):
        return zc + math.sqrt((Ri - g) ** 2 - r * r)

    d['gap_of'], d['z_of_gap'] = gap_of, z_of_gap
    r0, z0, s = p['ann_ro'], p['cap_z'], p['cone_slope']

    def cone(r):
        return z0 + s * (r - r0)
    # radius where the cone's normal gap falls to g_up
    rc = None
    rr = 60.0
    while rr < p['lip_r'] + 20:
        if gap_of(rr, cone(rr)) <= p['g_up']:
            rc = rr
            break
        rr += 0.01
    d['r_cone_end'] = rc if rc is not None else 1e9

    def pre(r):
        """floor before the taper: cone, then constant gap g_up"""
        if r <= r0:
            return z0
        if r <= d['r_cone_end']:
            return cone(r)
        return z_of_gap(r, p['g_up'])
    ta, tb = p['taper_r0'], p['taper_r1']
    ga = gap_of(ta, pre(ta))
    ha = 1e-4
    dga = (gap_of(ta, pre(ta)) - gap_of(ta - ha, pre(ta - ha))) / ha
    gn = p['noz_gap']
    D = tb - ta

    def gtaper(r):
        t_ = (r - ta) / D
        h00 = 2 * t_ ** 3 - 3 * t_ ** 2 + 1
        h10 = t_ ** 3 - 2 * t_ ** 2 + t_
        h01 = -2 * t_ ** 3 + 3 * t_ ** 2
        return ga * h00 + D * dga * h10 + gn * h01

    def floor(r):
        if r <= ta:
            return pre(r)
        if r <= tb:
            return z_of_gap(r, gtaper(r))
        return z_of_gap(r, gn)
    d['floor'] = floor
    d['gap_taper_start'] = ga
    # nozzle exit / lip
    d['r_exit'] = p['lip_r']
    d['z_exit_floor'] = floor(p['lip_r'])
    d['z_exit_roof'] = G.under(p['lip_r'])
    sth = p['lip_r'] / (Ri - gn)
    cth = math.sqrt(1 - sth * sth)
    rho2 = Ri - gn - p['lip_t']
    d['lip_tip_bot'] = (rho2 * sth, zc + rho2 * cth)
    d['g_lip_under'] = gn + p['lip_t']

    def lip_under(r):
        # cap underside under the lip overhang: cap top offset by lip_t (normal to the glass)
        return z_of_gap(r, gap_of(r, floor(r)) + p['lip_t'])
    d['lip_under'] = lip_under
    d['z_drum_top'] = lip_under(p['drum_r'])

    def cap_under(r):
        return floor(r) - p['t_cap']
    d['cap_under'] = cap_under
    # perforated cone layer (parallelogram)
    a = p['layer_a']
    o_top = (p['step_r'], p['flange_z'])
    o_bot = (p['step_r'] - p['step_dr'], p['flange_z'] - p['step_dz'])
    i_top = (p['step_r'] - a, p['flange_z'] + p['flange_t'])
    i_bot = (p['step_r'] - p['step_dr'] - a, p['flange_z'] - p['step_dz'] + p['dish_t'])
    d['layer'] = [o_top, o_bot, i_bot, i_top]
    L = math.hypot(p['step_dr'], p['step_dz'])
    d['layer_t'] = abs((-a) * p['step_dz'] - p['flange_t'] * p['step_dr']) / L     # normal thickness
    d['cone_len'] = L
    d['cone_area_cm2'] = math.pi * (o_top[0] + o_bot[0]) * L * 1e-2
    d['dish_top'] = p['dish_z'] + p['dish_t']
    d['flange_top'] = p['flange_z'] + p['flange_t']
    d['hc_bot'] = cap_under(p['chim_ro'])
    # glass hole ring
    if p['ring_r'] > 0:
        A = p['ring_n'] * math.pi * (0.5 * p['ring_d']) ** 2 * p['ring_cd']
        d['ring_w'] = A / (2 * math.pi * p['ring_r'])
        d['ring_area_cm2'] = p['ring_n'] * math.pi * (0.5 * p['ring_d']) ** 2 * 1e-2
    return d


def layer_mask(p, rr, zz, d=None):
    from matplotlib.path import Path
    d = d or derived(p)
    P = Path(np.array(d['layer']))
    pts = np.column_stack([np.ravel(rr), np.ravel(zz)])
    return P.contains_points(pts).reshape(np.shape(rr))


# --------------------------------------------------------------------------------------------------------
def build(p):
    d = derived(p)
    G = d['G']
    L = []
    zf, zpr = d['z_floor'], d['z_pr']
    L.append((0.0, zf, 'pan_floor'))
    L.append((p['R_floor'], zf, 'pan_wall'))
    L.append((d['r_pan_in'], zpr, 'pan_rim'))
    L.append((d['r_pan_out'], zpr, 'rim_inlet'))
    L.append((d['r_pan_out'], p['seat_z'], 'rim_seal'))
    if p['fin_z'] > p['seat_z'] + 1e-6:
        L.append((p['block_r'], p['seat_z'], 'rim_seal'))
        L.append((p['block_r'], p['fin_z'], 'rim_seal'))
    L.append((p['fin_r'], p['fin_z'], 'rim_seal'))
    # glass underside from the fin inward to the nut lip (optional hole ring)
    r0, r1 = p['fin_r'], d['r_lip']
    n = 48
    rs = [r0 + (r1 - r0) * i / n for i in range(n)]
    if p['ring_r'] > 0:
        w = d['ring_w']
        ro_, ri_ = p['ring_r'] + 0.5 * w, p['ring_r'] - 0.5 * w
        rs = [x for x in rs if not (ri_ - 1.0 < x < ro_ + 1.0)]
        rs = sorted(rs + [ro_ + 1.0, ro_, ri_, ri_ - 1.0], reverse=True)
    for r in rs:
        name = 'glass'
        if p['ring_r'] > 0 and abs(r - (p['ring_r'] + 0.5 * d['ring_w'])) < 1e-9:
            name = 'ring_inlet'
        L.append((r, G.under(r), name))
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
    L.append((p['chim_ro'], p['well_z'], 'cap'))
    L.append((p['chim_ro'], p['cap_z'], 'cap'))
    # cap top: flat to r 42, cone, (constant gap), taper, land
    fl = d['floor']
    pts = [p['ann_ro']]
    a_, b_ = p['ann_ro'], p['taper_r0']
    m = max(4, int(math.ceil((b_ - a_) / 2.0)))
    pts += [a_ + (b_ - a_) * i / m for i in range(1, m + 1)]
    if d['r_cone_end'] < p['taper_r0']:
        pts.append(d['r_cone_end'])
    a_, b_ = p['taper_r0'], p['taper_r1']
    m = 12
    pts += [a_ + (b_ - a_) * i / m for i in range(1, m + 1)]
    a_, b_ = p['taper_r1'], p['lip_r']
    m = max(2, int(math.ceil((b_ - a_) / 1.0)))
    pts += [a_ + (b_ - a_) * i / m for i in range(1, m + 1)]
    pts = sorted(set(round(x, 9) for x in pts))
    for r in pts:
        L.append((r, fl(r), 'cap'))
    # lip tip face, lip underside back to the drum
    tb = d['lip_tip_bot']
    L.append((tb[0], tb[1], 'cap'))
    m = max(1, int(math.ceil((tb[0] - p['drum_r']) / 1.5)))
    for i in range(1, m):
        r = tb[0] - (tb[0] - p['drum_r']) * i / m
        L.append((r, d['lip_under'](r), 'cap'))
    L.append((p['drum_r'], d['z_drum_top'], 'basket_out'))
    # drum down to the flange underside, flange underside to the perforated cone
    L.append((p['drum_r'], p['flange_z'], 'flange_bottom'))
    o_top, o_bot, i_bot, i_top = d['layer']
    L.append((o_top[0], o_top[1], 'band'))                      # flange end face (borders the cone layer)
    L.append((i_top[0], i_top[1], 'flange_top'))
    L.append((p['frame_ri'], d['flange_top'], 'cart_wall'))      # drum inner wall (dirty plenum)
    L.append((p['frame_ri'], p['pack_bot_z'], 'cart_wall'))      # frame ring underside (sealed on the basket ledge)
    L.append((p['pack_r'], p['pack_bot_z'], 'cart_wall'))        # frame ring inner face (vertex for the pack lines)
    L.append((p['pack_r'], p['pack_top_z'], 'cart_wall'))
    L.append((p['pack_r'], d['cap_under'](p['pack_r']), 'cap'))  # clean plenum roof = cap underside
    m = 16
    for i in range(1, m):
        r = p['pack_r'] - (p['pack_r'] - p['ann_ro']) * i / m
        L.append((r, d['cap_under'](r), 'cap'))
    L.append((p['ann_ro'], d['cap_under'](p['ann_ro']), 'cap'))
    L.append((p['chim_ri'], d['hc_bot'], 'cart_wall'))           # chimney foot corner (vertex for the honeycomb line)
    L.append((p['chim_ri'], p['hc_top'], 'outlet'))
    L.append((0.0, p['hc_top'], 'axis'))
    L.append((0.0, d['hc_bot'], 'axis'))
    L.append((0.0, p['pack_top_z'], 'axis'))
    L.append((0.0, p['pack_bot_z'], 'axis'))
    L.append((0.0, d['dish_top'], 'tray_top'))
    L.append((i_bot[0], i_bot[1], 'band'))                       # dish end face (borders the cone layer)
    L.append((o_bot[0], o_bot[1], 'tray_bottom'))
    L.append((0.0, p['dish_z'], 'axis'))
    # sanity
    if not (d['z_drum_top'] > p['flange_z'] + 5):
        raise ValueError('drum top below the flange')
    if not (tb[0] > p['drum_r'] + 0.2):
        raise ValueError('lip does not overhang the drum')
    if not (d['cap_under'](p['pack_r']) > p['pack_top_z'] + 1.0):
        raise ValueError('cap underside meets the pack')
    loops = [L]
    emb = [(p['ann_ri'], p['ann_top'] - p['entry_L'], p['ann_ro'], p['ann_top'] - p['entry_L']),
           (0.0, p['pack_bot_z'], p['pack_r'], p['pack_bot_z']),
           (0.0, p['pack_top_z'], p['pack_r'], p['pack_top_z']),
           (0.0, d['hc_bot'], p['chim_ri'], d['hc_bot']),
           (o_top[0], o_top[1], o_bot[0], o_bot[1]),
           (i_top[0], i_top[1], i_bot[0], i_bot[1])]
    return dict(loops=loops, d=d, embedded=emb)


def outline_segments(p):
    g = build(p)
    segs = []
    for L in g['loops']:
        mm_ = len(L)
        for i in range(mm_):
            r1, z1, name = L[i]
            r2, z2, _ = L[(i + 1) % mm_]
            segs.append((r1, z1, r2, z2, name))
    return segs


def zones(p):
    """Cell zones (by centroid, mm): name -> function(r, z) -> bool."""
    d = derived(p)
    return {
        'pack': lambda r, z: (r < p['pack_r']) & (z > p['pack_bot_z']) & (z < p['pack_top_z']),
        'honeycomb': lambda r, z: (r < p['chim_ri']) & (z > d['hc_bot']),
        'entry': lambda r, z: (r > p['ann_ri']) & (r < p['ann_ro']) & (z > p['ann_top'] - p['entry_L']),
        'band': lambda r, z: layer_mask(p, r, z, d),
    }


def regions(p, rr, zz):
    """Masks (mm cell centroids): make-up path (annulus + slot), module (inside the basket incl. the cone layer,
    pack, plenums, chimney), seat gap, dome (the rest)."""
    d = derived(p)
    fl = np.vectorize(d['floor'])(np.clip(rr, 0, p['lip_r']))
    makeup = (rr > p['chim_ro']) & (rr < p['lip_r'] + 0.01) & (zz > fl)
    ro = np.where(zz >= p['flange_z'], p['drum_r'],
                  p['step_r'] - (p['flange_z'] - zz) * p['step_dr'] / p['step_dz'])
    module = (rr < ro) & (zz > p['dish_z']) & ~makeup & (zz < np.where(rr < p['chim_ro'], 1e9, fl))
    gap = (rr > d['r_pan_in'] - 1e-6) & (zz < p['seat_z'])
    dome = ~makeup & ~module & ~gap
    return dict(dome=dome, makeup=makeup, module=module, gap=gap, layer=layer_mask(p, rr, zz, d))


def solids(p):
    """Closed polygons (document frame, mm) of solid parts for figures; 'pack', 'honeycomb', 'layer' are porous."""
    d = derived(p)
    G = d['G']
    polys = {}
    rs = [p['g_hole'] + (p['g_edge'] - p['g_hole']) * i / 80 for i in range(81)]
    polys['glass'] = [(r, G.top(r)) for r in rs] + [(r * G.Ri / G.R, G.zc + (G.top(r) - G.zc) * G.Ri / G.R) for r in rs[::-1]]
    zf, zpr = d['z_floor'], d['z_pr']
    t = p['pan_t']
    polys['pan'] = [(0, zf), (p['R_floor'], zf), (d['r_pan_in'], zpr), (d['r_pan_out'], zpr),
                    (d['r_pan_out'] - 0.6, zpr - 6), (p['R_floor'] + 2.5, zf - t), (0, zf - t)]
    ge = (p['g_edge'], G.top(p['g_edge']))
    ge_u = G.under(p['g_edge'] * G.Ri / G.R) if p['g_edge'] * G.Ri / G.R < G.Ri else ge[1] - 3.0
    re_i = p['g_edge'] * G.Ri / G.R
    polys['rim'] = [(p['fin_r'], G.under(p['fin_r'])), (p['fin_r'], p['fin_z']), (166.0, p['seat_z']), (166.0, p['seat_z'] + 2.5),
                    (ge[0] + 1.5, ge[1] + 1.2), (ge[0] - 4.0, G.top(ge[0] - 4.0) + 1.2)] + \
        [(r, G.top(r)) for r in np.linspace(ge[0] - 4.0, ge[0], 5)] + [(re_i, ge_u)] + \
        [(r, G.under(r)) for r in np.linspace(re_i, p['fin_r'], 12)]
    polys['hub'] = [(p['ann_ro'], p['ann_top']), (56.0, p['ann_top']), (56.0, 1.2), (p['sleeve_ro'], 1.2),
                    (p['sleeve_ro'], p['sleeve_z']), (p['ann_ro'], p['sleeve_z'])]
    rl = d['r_lip']
    polys['nut'] = [(p['sleeve_ro'], p['sleeve_z'])] + [(r, d['nut_line'](r)) for r in np.linspace(p['sleeve_ro'], rl, 10)] + \
        [(rl, G.under(rl) - p['nut_gap'])] + [(r, G.under(r) - p['nut_gap']) for r in np.linspace(rl, 56.0, 6)] + \
        [(56.0, G.under(p['g_hole']) - 1.2), (p['sleeve_ro'], G.under(p['g_hole']) - 1.2)]
    o_top, o_bot, i_bot, i_top = d['layer']
    tb = d['lip_tip_bot']
    fl = [(r, d['floor'](r)) for r in np.linspace(p['ann_ro'], p['lip_r'], 60)]
    under = [(r, d['lip_under'](r)) for r in np.linspace(tb[0], p['drum_r'], 6)]
    cu = [(r, d['cap_under'](r)) for r in np.linspace(p['pack_r'], p['ann_ro'], 16)]
    polys['cap'] = [(p['chim_ri'], p['hc_top']), (p['chim_ri'], d['hc_bot'])] + cu[::-1] + \
        [(p['pack_r'], d['cap_under'](p['pack_r'])), (p['pack_r'], p['pack_bot_z']), (p['frame_ri'], p['pack_bot_z']),
         (p['frame_ri'], d['flange_top']), i_top, o_top, (p['drum_r'], p['flange_z'])] + under[::-1] + [tb] + fl[::-1] + \
        [(p['chim_ro'], p['cap_z']), (p['chim_ro'], p['well_z']), (p['ann_ri'], p['well_z']), (p['ann_ri'], p['ann_top']),
         (p['chim_ro'], p['ann_top']), (p['chim_ro'], p['hc_top'])]
    polys['dish'] = [(0.0, p['dish_z']), (o_bot[0], o_bot[1]), i_bot, (0.0, d['dish_top'])]
    polys['layer'] = [o_top, o_bot, i_bot, i_top]
    polys['pack'] = [(0, p['pack_bot_z']), (p['pack_r'], p['pack_bot_z']), (p['pack_r'], p['pack_top_z']), (0, p['pack_top_z'])]
    polys['honeycomb'] = [(0, d['hc_bot']), (p['chim_ri'], d['hc_bot']), (p['chim_ri'], p['hc_top']), (0, p['hc_top'])]
    if p['ring_r'] > 0:
        polys['ring'] = [(p['ring_r'] - 0.5 * d['ring_w'], G.under(p['ring_r'])), (p['ring_r'] + 0.5 * d['ring_w'], G.under(p['ring_r']))]
    return polys


def describe(p):
    """Geometry numbers for the CAD hand-over (mm, cm2)."""
    d = derived(p)
    G = d['G']
    out = dict(
        frame='r, z in mm; z = 0 at the glass top surface at the hole edge (r 46), z up; axisymmetric',
        seat_plane_z=p['seat_z'],
        slot=dict(inlet_floor_z_inside_r42=p['cap_z'], cone_from=[p['ann_ro'], p['cap_z']], cone_slope=p['cone_slope'],
                  cone_to=[p['taper_r0'] if d['r_cone_end'] > p['taper_r0'] else d['r_cone_end'],
                           d['floor'](min(p['taper_r0'], d['r_cone_end']))],
                  constant_gap_mm=(p['g_up'] if d['r_cone_end'] < p['taper_r0'] else None),
                  taper_r0=p['taper_r0'], taper_r1=p['taper_r1'], gap_at_taper_start_normal_mm=d['gap_taper_start'],
                  land_r=[p['taper_r1'], p['lip_r']], exit_gap_normal_mm=p['noz_gap'],
                  lip_tip_r=p['lip_r'], lip_tip_top_z=d['z_exit_floor'], lip_tip_bottom=list(d['lip_tip_bot']),
                  lip_thickness_normal_mm=p['lip_t'], glass_underside_at_lip_z=d['z_exit_roof'],
                  exit_area_cm2=2 * math.pi * p['lip_r'] * p['noz_gap'] * 1e-2,
                  cap_top_profile=[[round(r, 2), round(d['floor'](r), 3), round(d['gap_of'](r, d['floor'](r)), 3)]
                                   for r in np.arange(p['ann_ro'], p['lip_r'] + 1e-6, 1.0)]),
        basket=dict(drum_outer_r=p['drum_r'], drum_top_z=d['z_drum_top'], drum_solid_to_z=p['flange_z'],
                    flange=dict(r=[p['step_r'], p['drum_r']], z=[p['flange_z'], d['flange_top']]),
                    perforated_cone=dict(top=[p['step_r'], p['flange_z']], bottom=[p['step_r'] - p['step_dr'], p['flange_z'] - p['step_dz']],
                                         slant_mm=d['cone_len'], gross_area_cm2=d['cone_area_cm2'],
                                         open_fraction=0.40, sleeve='2 x 40-mesh'),
                    dish=dict(r_max=p['step_r'] - p['step_dr'], top_z=d['dish_top'], underside_z=p['dish_z']),
                    headroom_under_dish_mm=p['dish_z'] - p['seat_z'], headroom_under_flange_mm=p['flange_z'] - p['seat_z']),
        cartridge=dict(pleat_field_r=p['pack_r'], pack_z=[p['pack_bot_z'], p['pack_top_z']], frame_ring_r=[p['pack_r'], p['frame_ri']],
                       dirty_plenum_over_flange_mm=p['pack_bot_z'] - d['flange_top'],
                       dirty_plenum_over_dish_mm=p['pack_bot_z'] - d['dish_top'],
                       cap_thickness_mm=p['t_cap'], clean_plenum_height_at_r=[[r, round(d['cap_under'](r) - p['pack_top_z'], 2)] for r in (35, 42, 50, 60, 69)],
                       chimney_r=[p['chim_ri'], p['chim_ro']], honeycomb_z=[d['hc_bot'], p['hc_top']],
                       chimney_entry_area_cm2=2 * math.pi * p['chim_ri'] * (d['hc_bot'] - p['pack_top_z']) * 1e-2),
    )
    if p['ring_r'] > 0:
        out['glass_hole_ring'] = dict(r=p['ring_r'], n=p['ring_n'], d=p['ring_d'], area_cm2=d['ring_area_cm2'], cd=p['ring_cd'])
    return out


if __name__ == '__main__':
    import json
    p = params()
    d = derived(p)
    print('cone end r', d['r_cone_end'], 'gap at taper start', d['gap_taper_start'])
    for r in np.arange(42, 77, 1.0):
        print('r %5.1f floor %8.3f gap %6.3f' % (r, d['floor'](r), d['gap_of'](r, d['floor'](r))))
    print(json.dumps(describe(p), indent=1, default=float)[:3000])
