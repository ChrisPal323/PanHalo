#!/usr/bin/env python3
"""P1 on a gas hob: what the heat does to every part, and how the battery survives it.

Run:  python3 proto/docs/P1_gas_thermal.py            (prints every table, writes P1_gas_thermal.json and fills the
                                                       marked tables of P1_gas_thermal.md)
      python3 proto/docs/P1_gas_thermal.py --quiet    (checks only)

EVERY NUMBER IS AN ESTIMATE. Nothing here has been built, heated or measured.

Sections (the same numbers as the report):
  G1  the thermal environments: induction, gas medium flame (1.8 kW), gas high flame (3.5 kW), by fan speed, and with the
      fan stopped; the air-path temperatures (intake + the inside heat pick-up of the lead's basis)
  G2  the rim: a ring-node heat balance of the machined aluminium seat ring with its silicone (the polycarbonate question)
  G3  the fan on gas: what High really delivers at the 2.0 A battery cap; motor, hat and fan-board temperatures
  G4  every part against its rating (the table of section 1 of the report)
  G5  the changes that make each failing part survive, with cost, mass and assembly effort (section 2)
  G6  the battery: the grip head's heat balance on gas, options alone and combined, cell temperature against time
  G7  the firmware's temperature rules on gas (section 4)

Inputs (read, never written):
  analysis/cfd/gas/gas_exterior_cases.json      the exterior gas study (every case's numbers)
  analysis/cfd/gas/gas_head_ht.json             heat transfer into the P1 r2 head (cases gas_hd_*, gas_head_ht.py)
  analysis/cfd/fix/fix_final.json               the induction coupled runs (interior part temperatures)
  proto/docs/P1_r2_checks.py                    the r2 power tree, the hat node and the head floor variants
  firmware/host_test/e1_rev3_calcs.py           (through P1_r2_checks) the head model of docs/electronics.md B7
"""
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
_argv = sys.argv
sys.argv = [sys.argv[0], '--quiet']
import P1_r2_checks as R2          # noqa: E402  (its main() is not run on import)
sys.argv = _argv

QUIET = '--quiet' in sys.argv
GAS = os.path.join(ROOT, 'analysis', 'cfd', 'gas')
FIX = os.path.join(ROOT, 'analysis', 'cfd', 'fix')
OUT_JSON = os.path.join(HERE, 'P1_gas_thermal.json')
REPORT = os.path.join(HERE, 'P1_gas_thermal.md')
SIGMA = 5.670e-8
pi = math.pi
CHECKS = []
TABLES = {}          # name -> markdown text, pasted into the report between <!-- T:name --> markers
J = {}               # key numbers -> json


def out(*a):
    if not QUIET:
        print(*a)


def check(name, value, ok, req=''):
    CHECKS.append((name, value, req, bool(ok)))


def md_table(name, header, rows, title=None):
    lines = []
    if title:
        lines.append('*' + title + '*')
        lines.append('')
    lines.append('| ' + ' | '.join(header) + ' |')
    lines.append('| ' + ' | '.join('---' for _ in header) + ' |')
    for r in rows:
        lines.append('| ' + ' | '.join(str(x) for x in r) + ' |')
    TABLES[name] = '\n'.join(lines)
    if not QUIET:
        print('\n' + (title or name))
        w = [max(len(str(x)) for x in col) for col in zip(header, *rows)] if rows else [len(h) for h in header]
        print('  ' + ' | '.join(str(h).ljust(n) for h, n in zip(header, w)))
        print('  ' + '-+-'.join('-' * n for n in w))
        for r in rows:
            print('  ' + ' | '.join(str(x).ljust(n) for x, n in zip(r, w)))


def f0(x):
    return '-' if x is None else f'{x:.0f}'


def f1(x):
    return '-' if x is None else f'{x:.1f}'


# =====================================================================================================================
# G1. ENVIRONMENTS
# =====================================================================================================================
EXT = json.load(open(os.path.join(GAS, 'gas_exterior_cases.json')))['cases']
FIXF = json.load(open(os.path.join(FIX, 'fix_final.json')))['cases']


def ext(name, key):
    return EXT[name][key]


def fixT(case, key):
    return FIXF[case]['temperature'][key]['value']


# The lead's basis for the inside heat pick-up (task): exhaust = intake + 45 / 35 / 24 K at Low / Medium / High.
# The exterior study's own estimate of the exhaust (its section 2 formula) is kept as the upper value.
PICKUP = {'Low': 45.0, 'Medium': 35.0, 'High': 24.0}
Q_OF = {'Low': 3.0, 'Medium': 4.0, 'High': 6.0}

# induction interior (coupled fix-study runs; 230 C pan, 25 C room) at Low / Medium / High
IND_INT = {sp: dict(intake=fixT(c, 'makeup_air'), exhaust=fixT(c, 'exhaust_massavg'), pack_in=fixT(c, 'cartridge_inlet_massavg'),
                    pack_in_max=fixT(c, 'cartridge_inlet_local_max'), dish=fixT(c, 'dish_mean'), dish_max=fixT(c, 'dish_max'),
                    cap_max=fixT(c, 'cartridge_cap_max'), hub=fixT(c, 'hub_mean'), glass_in_max=fixT(c, 'glass_inner_max'),
                    dome_air=fixT(c, 'dome_air_mean'), rim_sil=fixT(c, 'rim_silicone_mean'), rim_sil_max=fixT(c, 'rim_silicone_max'),
                    flange_max=fixT(c, 'flange_max'))
           for sp, c in (('Low', 'fix_cpl_Q3'), ('Medium', 'fix_cpl_Q4'), ('High', 'fix_cpl_Q6'))}


def env_from_ext(name, sp, hob, flame):
    c = EXT[name]
    e = dict(case=name, sp=sp, hob=hob, flame=flame, intake=c['makeup_T_C'], intake_max=c['makeup_T_max_C'],
             exh_ext=c.get('T_exh_est_C'), pocket=c['head_shell_T_mean_C'], under_head=c['under_head_T_mean_C'],
             glass_max=c['glass_outer_T_max_C'], glass_mean=c['glass_outer_T_mean_C'],
             lip_max=c.get('rim_lip_T_max_C'), lip_mean=c.get('rim_lip_T_mean_C'), brim_max=c.get('rim_brim_T_max_C'),
             brim_gas_mean=c.get('rim_brim_T_gas3_mean_C'), brim_gas_max=c.get('rim_brim_T_gas3_max_C'),
             edge_gas_max=c.get('dome_edge_T_gas3_max_C'), edge_glass_max=c.get('dome_edge_T_outer_max_C'),
             flamegas=c.get('makeup_flamegas_pct'), dew=c.get('makeup_dew_point_C'))
    return e


ENV = {}
for key, name, sp, hob, fl in (('IND-M', 'gas_ind_Q4', 'Medium', 'induction', None),
                               ('GM-L', 'gas_M_Q3', 'Low', 'gas', 'M'), ('GM-M', 'gas_M_Q4', 'Medium', 'gas', 'M'),
                               ('GM-H', 'gas_M_Q6', 'High', 'gas', 'M'), ('GH-M', 'gas_H_Q4', 'Medium', 'gas', 'H'),
                               ('GMV-M', 'gas_M_visor2', 'Medium', 'gas', 'M'), ('GMV-H', 'gas_M_visor2_Q6', 'High', 'gas', 'M'),
                               ('GHV-M', 'gas_H_visor2', 'Medium', 'gas', 'H')):
    ENV[key] = env_from_ext(name, sp, hob, fl)
# induction Low and High from the fix study's coupled runs (the exterior gas study ran induction at Medium only)
ENV['IND-L'] = dict(case='fix_cpl_Q3', sp='Low', hob='induction', flame=None, intake=IND_INT['Low']['intake'], intake_max=None,
                    exh_ext=IND_INT['Low']['exhaust'], pocket=54.6, under_head=55.5, glass_max=89.3, glass_mean=63.6,
                    lip_max=None, lip_mean=None, brim_max=None, brim_gas_mean=None, brim_gas_max=None, edge_gas_max=None,
                    edge_glass_max=None, flamegas=0.0, dew=13.9)
ENV['IND-H'] = dict(case='fix_cpl_Q6', sp='High', hob='induction', flame=None, intake=IND_INT['High']['intake'], intake_max=None,
                    exh_ext=IND_INT['High']['exhaust'], pocket=39.0, under_head=39.0, glass_max=76.9, glass_mean=51.9,
                    lip_max=None, lip_mean=None, brim_max=None, brim_gas_mean=None, brim_gas_max=None, edge_gas_max=None,
                    edge_glass_max=None, flamegas=0.0, dew=13.9)


def rim_values(name):
    """Nested rim and dome-edge numbers of an exterior case."""
    c = EXT[name]
    rim, de = c.get('rim', {}), c.get('dome_edge', {})
    lip, brim = rim.get('rim_lip', {}), rim.get('rim_brim', {})
    return dict(lip_max=lip.get('T_max_C'), lip_mean=lip.get('T_mean_C'), brim_max=brim.get('T_max_C'),
                brim_gas_mean=brim.get('T_gas3_mean_C'), brim_gas_max=brim.get('T_gas3_max_C'),
                edge_gas_max=de.get('T_gas3_max_C'), edge_glass_max=de.get('T_outer_max_C'))


for key, e in ENV.items():
    if e['case'].startswith('gas_'):
        e.update({k: v for k, v in rim_values(e['case']).items() if v is not None})

# The exhaust on the lead's basis, and the air-path temperatures that follow
for key, e in ENV.items():
    if e['hob'] == 'induction':
        e['exhaust'] = IND_INT[e['sp']]['exhaust']
        e['pickup'] = e['exhaust'] - IND_INT[e['sp']]['intake']
    else:
        e['pickup'] = PICKUP[e['sp']]
        e['exhaust'] = e['intake'] + e['pickup']
    if e['exh_ext'] is None:
        e['exh_ext'] = e['exhaust']

# pan temperatures (the exterior study's burner boundary condition, section 1; induction: the fix study's 230 / 180 C)
PAN = {'induction': dict(floor=230.0, wall=180.0), 'M': dict(floor=230.0, wall=230.0), 'H': dict(floor=250.0, wall=250.0)}


def pan(e):
    return PAN['induction'] if e['hob'] == 'induction' else PAN[e['flame']]


def interior(e, ind_key, ref):
    """Transfer an induction interior temperature to gas: same offset from its reference air (intake or exhaust)."""
    ii = IND_INT[e['sp']]
    t_ind = ii[ind_key]
    if ref == 'intake':
        return t_ind + (e['intake'] - ii['intake'])
    return t_ind + (e['exhaust'] - ii['exhaust'])


def sec_env():
    rows = []
    for key in ('IND-L', 'IND-M', 'IND-H', 'GM-L', 'GM-M', 'GM-H', 'GH-M', 'GMV-M', 'GMV-H', 'GHV-M'):
        e = ENV[key]
        rows.append((key, 'induction' if e['hob'] == 'induction' else ('medium flame 1.8 kW' if e['flame'] == 'M' else 'high flame 3.5 kW')
                     + (', visor intake (d2b)' if 'V' in key else ''), e['sp'], f1(e['intake']), f0(e['pickup']), f1(e['exhaust']),
                     f1(e['exh_ext']), f1(e['pocket']), f0(e['glass_max']), f0(e['brim_max']), e['case']))
    md_table('env', ['Code', 'Hob', 'Fan', 'Air into the lid (C)', 'Pick-up inside (K)', 'Exhaust, lead basis (C)',
                     'Exhaust, exterior estimate (C)', 'Air round the head (C)', 'Outer glass max (C)', 'Silicone brim max (C)', 'Source'],
             rows, 'G1. Thermal environments (exterior study, still air, 25 C room; estimates)')
    J['environments'] = {k: {kk: (round(v, 2) if isinstance(v, float) else v) for kk, v in e.items()} for k, e in ENV.items()}


# =====================================================================================================================
# G2. THE RIM: RING-NODE HEAT BALANCE (machined 6061 seat ring + top ring, pan silicone S1 bonded under it)
# =====================================================================================================================
# Geometry of P1 r2 (P1_r2_lid_group.md section 4.1): web r 123.0-164.5, 1.0 mm; gland wall r 143.1-144.3, 8.5 high;
# S1 2.0 mm silicone r 124.2-163.3; the glass rests on its inner corner (r 138) on S2 (1.6 mm); 12 in pan rim at r 149.
K_AL, T_WEB = 167.0, 1.0e-3
K_SIL = 0.22                      # W/mK, platinum silicone sheet (est. 0.2-0.25)
RIM = dict(r_pan=0.149, r_in=0.1242, r_out=0.1633, r_web_out=0.1645, r_glass=0.138, t_s1=2.0e-3, t_s2=1.6e-3,
           w_contact=3.0e-3, w_glass=2.5e-3, r_top_out=0.150)


def strip_G(k, w, t, r):
    """Conductance (W/K) of a ring-shaped contact strip of width w pressing into a layer of thickness t over a
    near-isothermal plate: shape factor per length w/t + 0.88 (strip on a slab, est.), times the circumference."""
    return k * (w / t + 0.88) * 2 * pi * r


def h_rad_lin(t1, t2, eps):
    a, b = t1 + 273.15, t2 + 273.15
    return eps * SIGMA * (a * a + b * b) * (a + b)


def rim_ring(e, k_contact=1.0, h_out=15.0, h_in=6.0, h_top=10.0, eps_top=0.8, f_room=0.5):
    """Ring temperature (C) and the silicone temperatures. Every conductance in W/K (est.)."""
    p = pan(e)
    T_pan = p['wall']
    gas_brim = e['brim_gas_mean'] if e['brim_gas_mean'] is not None else e['pocket'] + 40.0
    gas_brim_max = e['brim_gas_max'] if e['brim_gas_max'] is not None else gas_brim
    dome_air = interior(e, 'dome_air', 'exhaust')                 # dome air near the rim (est.: induction offset)
    dome_air = min(dome_air, p['floor'])
    t_lip = e['lip_mean'] if e['lip_mean'] is not None else e['pocket']
    t_glass_edge = e['edge_glass_max'] if e['edge_glass_max'] is not None else e['glass_max']
    r_s = RIM['t_s1'] / K_SIL
    G = {}
    G['pan rim contact through S1'] = (strip_G(K_SIL, RIM['w_contact'], RIM['t_s1'], RIM['r_pan']) * k_contact, T_pan)
    a_out = pi * (RIM['r_out'] ** 2 - RIM['r_pan'] ** 2)
    G['S1 underside outside the pan: flue gas'] = (a_out / (1 / h_out + r_s), gas_brim)
    hr_pan = h_rad_lin(T_pan, 150.0, 0.9) * 0.3
    G['S1 underside outside the pan: pan wall radiation'] = (a_out / (1 / hr_pan + r_s), T_pan)
    a_in = pi * (RIM['r_pan'] ** 2 - RIM['r_in'] ** 2)
    G['S1 underside inside the pan: dome air'] = (a_in / (1 / h_in + r_s), dome_air)
    a_web_in = pi * (RIM['r_glass'] ** 2 - 0.123 ** 2)
    G['web top inside the glass edge: dome air'] = (a_web_in * h_in, dome_air)
    a_top = pi * (RIM['r_web_out'] ** 2 - 0.1443 ** 2) + 2 * pi * 0.1443 * 0.0085 * 0.5 + pi * (RIM['r_top_out'] ** 2 - 0.1443 ** 2)
    G['outside faces: gas above the rim'] = (a_top * h_top, t_lip)
    G['outside faces: radiation to the room'] = (a_top * h_rad_lin(150.0, 25.0, eps_top) * f_room, 25.0)
    G['glass edge through S2 and the tube'] = (strip_G(K_SIL, RIM['w_glass'], RIM['t_s2'], RIM['r_glass']) * 1.2, t_glass_edge)
    gsum = sum(g for g, _ in G.values())
    T = sum(g * t for g, t in G.values()) / gsum
    # fin check: is the 1.0 mm web isothermal across its 41.5 mm width?
    h_both = sum(g for g, _ in G.values()) / (2 * pi * 0.144 * 0.0415)
    m = math.sqrt(h_both / (K_AL * T_WEB))
    eff = math.tanh(m * 0.0207) / (m * 0.0207)
    # silicone: at the pan contact it sits at the pan rim; its outer edge between the ring and the flue gas
    f_si = r_s / (r_s + 1 / h_out)
    s1_edge = T + (gas_brim_max - T) * f_si
    s1_mid = 0.5 * (T_pan + T)
    q = {k: g * (t - T) for k, (g, t) in G.items()}
    return dict(T=T, G=G, gsum=gsum, q=q, fin_eff=eff, s1_contact=T_pan, s1_mid=s1_mid, s1_edge=s1_edge, bond=T,
                pc_flange=T - 3.0, dome_air=dome_air, glass_edge=t_glass_edge)


def sec_rim():
    rows, res = [], {}
    for key in ('IND-M', 'GM-M', 'GM-H', 'GH-M'):
        e = ENV[key]
        c = rim_ring(e)
        lo = rim_ring(e, k_contact=0.6, h_out=10.0, h_top=14.0, eps_top=0.85, f_room=0.6)
        hi = rim_ring(e, k_contact=1.6, h_out=20.0, h_top=7.0, eps_top=0.7, f_room=0.4)
        res[key] = dict(c=c, lo=lo, hi=hi)
        rows.append((key, f0(c['T']), f'{lo["T"]:.0f}-{hi["T"]:.0f}', f0(c['s1_contact']), f0(c['s1_edge']), f0(c['bond']),
                     f0(c['pc_flange']), f'{c["fin_eff"]:.2f}', f'{c["gsum"]:.2f}'))
    md_table('rim', ['Case', 'Seat and top ring (C)', 'Range (C)', 'S1 at the pan contact (C)', 'S1 outer edge, hottest (C)',
                     'RTV bond S1 to ring (C)', 'A polycarbonate flange bolted on it (C)', 'Web fin efficiency', 'Ring conductance (W/K)'],
             rows, 'G2. The rim on gas: ring-node heat balance (12 in pan; est.)')
    cm = res['GM-M']['c']
    rows = [(k, f'{g:.3f}', f0(t), f'{cm["q"][k]:+.1f}') for k, (g, t) in cm['G'].items()]
    md_table('rim_paths', ['Path (medium flame, Medium fan)', 'W/K', 'Far-side temperature (C)', 'Heat into the ring (W)'], rows,
             'G2. Where the ring gets its heat (medium flame)')
    check('rim: aluminium web nearly isothermal (fin efficiency)', cm['fin_eff'], cm['fin_eff'] > 0.85, '> 0.85')
    check('rim: ring heat balance closes', sum(cm['q'].values()), abs(sum(cm['q'].values())) < 1e-6, '0 W')
    J['rim'] = {k: dict(ring=round(v['c']['T'], 1), ring_range=[round(v['lo']['T'], 1), round(v['hi']['T'], 1)],
                        s1_contact=v['c']['s1_contact'], s1_edge=round(v['c']['s1_edge'], 1), pc_flange=round(v['c']['pc_flange'], 1))
                for k, v in res.items()}
    return res



# =====================================================================================================================
# G3. THE FAN ON GAS: HIGH AT THE 2.0 A BATTERY CAP, MOTOR, HAT AND FAN BOARD
# =====================================================================================================================
M1 = R2.M1
G_MOTOR = (0.20, 0.15, 0.10)      # W/K motor to the gas (R6 9.2: 0.10-0.20): optimistic, central, pessimistic


def gas_capped(sp, T_gas, v_oc=3.7, due=False):
    """r2's capped_point with the duty taken on gas at T_gas (R3's hot-gas scaling of the r2 system, same mass flow)."""
    Q, p = R2.r2_gas_point(sp, due, T_gas)
    pt = R2.R3.point(Q, p, T_gas)
    d0 = dict(case='gas', sp=sp, due=due, Tg=T_gas, Q=Q, p=p, **pt)
    full = R2.battery_side(R2.fan_electrical(M1, d0)['p_bus'], sp, v_oc)

    def over(b):          # the fixed point of battery_side diverges (negative current) far over the cap: count it as over
        return b['i_bat'] >= R2.I_BAT_MAX or b['i_bat'] < 0 or b['v_in'] < 2.5
    if not over(full):
        e = R2.fan_electrical(M1, d0)
        return dict(k=1.0, rpm=d0['rpm'], e=e, b=full, p=p)
    lo, hi = 0.4, 1.0
    for _ in range(40):
        k = 0.5 * (lo + hi)
        dk = dict(d0, rpm=d0['rpm'] * k, torque=d0['torque'] * k * k)
        b = R2.battery_side(R2.fan_electrical(M1, dk)['p_bus'], sp, v_oc)
        lo, hi = (lo, k) if over(b) else (k, hi)
    k = lo
    dk = dict(d0, rpm=d0['rpm'] * k, torque=d0['torque'] * k * k)
    e = R2.fan_electrical(M1, dk)
    return dict(k=k, rpm=dk['rpm'], e=e, b=R2.battery_side(e['p_bus'], sp, v_oc), p=p)


def interp(x, xs, ys):
    if x <= xs[0]:
        return ys[0] + (ys[1] - ys[0]) * (x - xs[0]) / (xs[1] - xs[0])
    for i in range(len(xs) - 1):
        if xs[i] <= x <= xs[i + 1]:
            return ys[i] + (ys[i + 1] - ys[i]) * (x - xs[i]) / (xs[i + 1] - xs[i])
    return ys[-2] + (ys[-1] - ys[-2]) * (x - xs[-2]) / (xs[-1] - xs[-2])


def intake_of_flow(flame, q, visor=False):
    """Air into the lid against the flow (L/s, room equivalent), from the exterior cases at 3 / 4 / 6 L/s."""
    if flame == 'M' and not visor:
        return interp(q, [3.0, 4.0, 6.0], [ENV['GM-L']['intake'], ENV['GM-M']['intake'], ENV['GM-H']['intake']])
    if flame == 'M' and visor:
        return interp(q, [4.0, 6.0], [ENV['GMV-M']['intake'], ENV['GMV-H']['intake']])
    if flame == 'H':
        # High fan at the high flame was not in the exterior study: the head-transfer cases gas_hd_H6_* give it if run
        h6 = HD_POINTS.get('H6', {}).get('makeup')
        if h6 is None:
            r = (ENV['GM-H']['intake'] - 25.0) / (ENV['GM-M']['intake'] - 25.0)
            h6 = 25.0 + r * (ENV['GH-M']['intake'] - 25.0)
        return interp(q, [4.0, 6.0], [ENV['GH-M']['intake'], h6])
    raise ValueError(flame)


def pocket_of_flow(flame, q, visor=False):
    if flame == 'M' and not visor:
        return interp(q, [3.0, 4.0, 6.0], [ENV['GM-L']['pocket'], ENV['GM-M']['pocket'], ENV['GM-H']['pocket']])
    if flame == 'M' and visor:
        return interp(q, [4.0, 6.0], [ENV['GMV-M']['pocket'], ENV['GMV-H']['pocket']])
    h6 = HD_POINTS.get('H6', {}).get('pocket')
    if h6 is None:
        r = (ENV['GM-H']['pocket'] - 25.0) / (ENV['GM-M']['pocket'] - 25.0)
        h6 = 25.0 + r * (ENV['GH-M']['pocket'] - 25.0)
    return interp(q, [4.0, 6.0], [ENV['GH-M']['pocket'], h6])


def pickup_of_flow(q):
    return interp(q, [3.0, 4.0, 6.0], [PICKUP['Low'], PICKUP['Medium'], PICKUP['High']])


def high_on_gas(flame, visor=False, v_oc=3.7, due=False):
    """Fixed point: flow (capped at 2 A) <-> air into the lid <-> gas at the fan."""
    lo, hi = 0.3, 1.0          # bisection on k: the capped speed falls as the gas warms, the gas warms as the flow falls
    for _ in range(50):
        k = 0.5 * (lo + hi)
        q = 6.0 * k
        t_in = intake_of_flow(flame, q, visor)
        t_gas = t_in + pickup_of_flow(q)
        c = gas_capped('High', t_gas, v_oc, due)
        lo, hi = (k, hi) if c['k'] > k else (lo, k)
    k = 0.5 * (lo + hi)
    q = 6.0 * k
    t_in = intake_of_flow(flame, q, visor)
    t_gas = t_in + pickup_of_flow(q)
    c = gas_capped('High', t_gas, v_oc, due)
    return dict(k=k, q=q, intake=t_in, t_gas=t_gas, pocket=pocket_of_flow(flame, q, visor), c=c)


def motor_and_hat(sp, t_gas, q_motor, q_board, k=1, t_head=55.0):
    """Motor temperature (gas + loss / G) and the hat (fan board) node of P1_r2_checks (no heat lost upward)."""
    t_m = t_gas + q_motor / G_MOTOR[k]
    t_h, t_mot, g_down = R2.hat_node(sp, q_board, q_motor, t_gas, k, t_head, 0.0)
    return t_m, t_h


def sec_fan():
    rows, res = [], {}
    for flame, visor, lab in (('M', False, 'medium flame'), ('M', True, 'medium flame, visor intake'), ('H', False, 'high flame')):
        for v in (3.9, 3.7, 3.3):
            r = high_on_gas(flame, visor, v)
            res[(flame, visor, v)] = r
            b, e = r['c']['b'], r['c']['e']
            rows.append((lab, f'{v:.1f}', f'{r["k"] * 100:.0f}', f'{r["q"]:.1f}', f0(r['intake']), f0(r['t_gas']), f0(r['pocket']),
                         f'{r["c"]["rpm"]:.0f}', f'{b["i_bat"]:.2f}', f'{e["p_loss"]:.2f}'))
    md_table('fan_high', ['Hob', 'Cell V (open)', 'Speed reached (% of High)', 'Flow (L/s, room equiv.)', 'Air into the lid (C)',
                          'Gas at the fan (C)', 'Air round the head (C)', 'rpm', 'Battery A', 'Motor loss (W)'], rows,
             'G3. "High" on gas with the battery held at 2.0 A (first-choice motor, clean filter; est.)')
    # Medium on gas: does it stay under the cap?
    rows = []
    for key in ('GM-M', 'GH-M', 'GMV-M'):
        e = ENV[key]
        for v in (3.7, 3.3):
            c = gas_capped('Medium', e['exhaust'], v)
            rows.append((key, f'{v:.1f}', f'{c["k"] * 100:.0f}', f0(e['exhaust']), f'{c["b"]["i_bat"]:.2f}', f'{c["e"]["p_bus"]:.2f}'))
    md_table('fan_medium', ['Case', 'Cell V', 'Speed reached (% of Medium)', 'Gas at the fan (C)', 'Battery A', 'W at 9 V'], rows,
             'G3. Medium on gas (est.)')
    # motor, hat and fan board by case (fan running)
    rows, mh = [], {}
    cases = [('IND-M', 'Medium', ENV['IND-M']['exhaust'], None), ('IND-H', 'High', ENV['IND-H']['exhaust'], None),
             ('GM-M', 'Medium', ENV['GM-M']['exhaust'], None), ('GM-High@2A', 'High', res[('M', False, 3.7)]['t_gas'], res[('M', False, 3.7)]),
             ('GMV-High@2A', 'High', res[('M', True, 3.7)]['t_gas'], res[('M', True, 3.7)]), ('GH-M', 'Medium', ENV['GH-M']['exhaust'], None),
             ('GH-High@2A', 'High', res[('H', False, 3.7)]['t_gas'], res[('H', False, 3.7)])]
    for lab, sp, tg, hr in cases:
        if hr is None:
            o = R2.op_point(sp) if lab.startswith('IND') else None
            if o is None:
                c = gas_capped(sp, tg)
                qm, qb = c['e']['p_loss'], c['e']['p_drv'] + c['b']['boost_loss'] + c['b']['p_9v'] + 0.5 * c['b']['wires_w']
            else:
                qm, qb = o['q_motor'], o['q_board']
        else:
            c = hr['c']
            qm, qb = c['e']['p_loss'], c['e']['p_drv'] + c['b']['boost_loss'] + c['b']['p_9v'] + 0.5 * c['b']['wires_w']
        tm_c, th_c = motor_and_hat(sp, tg, qm, qb, 1)
        tm_p, th_p = motor_and_hat(sp, tg, qm, qb, 2)
        mh[lab] = dict(t_gas=tg, q_motor=qm, q_board=qb, motor=tm_c, motor_p=tm_p, hat=th_c, hat_p=th_p)
        rows.append((lab, f0(tg), f'{qm:.2f}', f'{qb:.2f}', f'{tm_c:.0f} ({tm_p:.0f})', f'{th_c:.0f} ({th_p:.0f})'))
    md_table('motor_hat', ['Case', 'Gas at the fan (C)', 'Motor loss (W)', 'Fan-board loss (W)', 'Motor, magnets (C)',
                           'Hat and fan board (C)'], rows, 'G3. Motor and fan board with the fan running: central (pessimistic); est.')
    J['fan'] = {f'{k[0]}{"V" if k[1] else ""}_{k[2]}': dict(k=round(v['k'], 3), q=round(v['q'], 2), intake=round(v['intake'], 1),
                                                           t_gas=round(v['t_gas'], 1), pocket=round(v['pocket'], 1))
                for k, v in res.items()}
    J['motor_hat'] = {k: {kk: round(vv, 2) for kk, vv in v.items()} for k, v in mh.items()}
    check('fan: High is capped on gas at 3.7 V', res[('M', False, 3.7)]['k'], res[('M', False, 3.7)]['k'] < 1.0, '< 1')
    return res, mh


HD_POINTS = {}      # filled in G6 from gas_head_ht.json



# =====================================================================================================================
# G6. THE BATTERY: THE GRIP HEAD'S HEAT BALANCE ON GAS
# =====================================================================================================================
# Head of P1 r2: dia 80, z 37.0-54.6; neck dia 56 (bore r 26), 10 high. Four nodes:
#   T  top ring, button cap, light ring (and the aluminium top cap with the fan electronics in option FB)
#   S  side wall and floor of the shell
#   N  the cell pack and the head board (lumped as P1_r2_checks does)
#   P  a phase-change pack (option P), coupled to N
# Outside: per face (top -> T; side, underside -> S) convection q = h (T_ref - T) with h and T_ref from the head-transfer
# CFD (gas_head_ht.json), radiation (nonlinear) to the room and to the drum top. Neck wall (PA12) conducts from the
# drum top to S. The neck bore conducts from the hat (fan board) to N (P1_r2_checks.bore_conductance).
A_TOP = pi * 0.040 ** 2
A_SIDE = 2 * pi * 0.040 * 0.0176
A_UNDER = pi * (0.040 ** 2 - 0.028 ** 2)
G_WALL = R2.GS['k_wall'][1] * R2.A_WALL / (R2.TH['L_neck'] * 1e-3)
F_SIDE_DRUM = 0.20        # view factor head side -> drum top (geometry: lines steeper than 41 deg below the horizon; est.)
F_TOP_ROOM = 0.95
HD_JSON = os.path.join(GAS, 'gas_head_ht.json')
HD_FACES = ('top', 'side', 'under')


def load_hd():
    """h and T_ref per face and operating point from the head-transfer CFD (top and chamfer merged by area)."""
    if not os.path.exists(HD_JSON):
        return {}
    d = json.load(open(HD_JSON))
    res = {}
    for key, pt in d['points'].items():
        f = pt['faces']
        if not all(k in f for k in ('top', 'side', 'under')):
            continue
        a_t, a_c = f['top']['area_m2'], f.get('chamfer', {}).get('area_m2', 0.0)
        ht = (f['top']['h_Wm2K'] * a_t + (f['chamfer']['h_Wm2K'] * a_c if a_c else 0.0)) / (a_t + a_c)
        qt = (f['top']['h_Wm2K'] * f['top']['T_ref_C'] * a_t + (f['chamfer']['h_Wm2K'] * f['chamfer']['T_ref_C'] * a_c if a_c else 0.0))
        res[key] = dict(h=dict(top=ht, side=f['side']['h_Wm2K'], under=f['under']['h_Wm2K']),
                        Tref=dict(top=qt / ((a_t + a_c) * ht), side=f['side']['T_ref_C'], under=f['under']['T_ref_C']),
                        makeup=(None if pt['makeup_T_C'][0] is None else 0.5 * (pt['makeup_T_C'][0] + pt['makeup_T_C'][1])),
                        pocket=(None if pt['air_beside'][0] is None else 0.5 * (pt['air_beside'][1] + pt['air_above'][1])),
                        T_cap=pt['T_cap_C'], T_exh=pt.get('T_exh_C'), src=pt['src'])
    return res


HD_POINTS.update(load_hd())


def faces_fallback(pocket, under=None, h=(8.0, 6.0, 3.0)):
    """Without the CFD: r2's convection coefficients (electronics.md B7) round an adiabatic-wall pocket."""
    return dict(h=dict(top=h[0], side=h[1], under=h[2]), Tref=dict(top=pocket, side=pocket, under=under or pocket))


def faces_at(code, q=None, visor_shift=0.0):
    """Face coefficients for a state: 'I4', 'M', 'H' (interpolated in flow between the 4 and 6 L/s points), 'Mp', 'Hp'."""
    if code in ('I4', 'Mp', 'Hp'):
        p = HD_POINTS.get(code)
        if p is None:
            pk = {'I4': ENV['IND-M']['pocket'], 'Mp': 129.0, 'Hp': 206.0}[code]
            return faces_fallback(pk)
        return dict(h=dict(p['h']), Tref=dict(p['Tref']))
    lo, hi = (code + '4', code + '6')
    plo, phi_ = HD_POINTS.get(lo), HD_POINTS.get(hi)
    if plo is None and phi_ is None:
        out_ = faces_fallback(pocket_of_flow(code, q))
    elif plo is None or phi_ is None:
        # one point only: its coefficients, with its air shifted by the pocket's change with flow (exterior cases)
        p1, q1 = (plo, 4.0) if phi_ is None else (phi_, 6.0)
        d = pocket_of_flow(code, q) - pocket_of_flow(code, q1)
        out_ = dict(h=dict(p1['h']), Tref={f: p1['Tref'][f] + d for f in HD_FACES})
    else:
        w = (q - 4.0) / 2.0
        out_ = dict(h={f: plo['h'][f] + w * (phi_['h'][f] - plo['h'][f]) for f in HD_FACES},
                    Tref={f: plo['Tref'][f] + w * (phi_['Tref'][f] - plo['Tref'][f]) for f in HD_FACES})
    for f in HD_FACES:
        out_['Tref'][f] += visor_shift
    return out_


# --- configurations of the head -------------------------------------------------------------------------------------
G_BORE = {}
for _v, _lab in (('B  r2 baseline: aerogel 1.0 + plate', 'r2'), ('D  as B, aerogel 3.0 (head +2.0)', 'aerogel3')):
    _var = R2.VARIANTS[_v]
    G_BORE[_lab] = R2.bore_conductance(_var['pad'], _var['k'], _var['floor'], lower=_var['lower'])[0] + R2.wires_conductance()
# fan board moved off the hat (option FB): the hat's top (z 30.5) faces the head floor (z 37.0) across 6.5 mm, less the
# thermostat (3 mm tall, 100 mm2) ; floor 1.0 + aerogel 1.0 over the bore; foil radiation as r2; the thermostat's and
# motor's leads go up to the head board (they no longer end in the bore), 100 mm long
_r_solid = 1.0e-3 / R2.K_PA12 + 1.0e-3 / R2.K_AEROGEL
_g_air = (R2.A_BORE - 100e-6) / (6.5e-3 / R2.K_AIR + _r_solid) + 100e-6 / (3.5e-3 / R2.K_AIR + _r_solid)
G_BORE['no board on the hat'] = _g_air + 0.72e-3 + R2.K_CU * (3 * 0.326 + 2 * 0.205) * 1e-6 / 0.100 * 0.25
# (only a quarter of the leads' copper heat reaches the cell node: they end at the board's edge terminals, est.)

K_AERO_HOT = 0.025        # W/mK, silica aerogel blanket or paper at 50-100 C (est.; 0.020-0.030)
A_PACK = 0.062 * 0.0405   # m2, one face of the USE-104060 pack (R7)
A_BOARD = pi * 0.036 ** 2 # m2, head board dia 72 (R8)
H_R_IN = 7.5              # W/m2K, radiation across an internal gap at 50-110 C, both faces eps 0.9 (est.)
# internal paths of P1 r2 as designed (W/K, est.):
#   cell -> board: 1.4 mm air (swell room) over the pack face, radiation across it, the pack leads
#   board -> top ring and cap: 4 M3 A2 screws through the board posts (16 W/mK, about 6 mm), 1.5 mm air over the board,
#   radiation across it
#   cell -> floor: 0.5 mm silicone pad on 0.5 mm aluminium spreader (P1_r2_checks variant B: 0.30) + sides 0.010
G_NB0 = R2.K_AIR / 1.4e-3 * A_PACK + H_R_IN * A_PACK + 390.0 * 2 * 0.128e-6 / 0.15
G_SCREWS = 4 * 16.0 * pi / 4 * 3.0e-3 ** 2 / 6.0e-3
G_BT0 = G_SCREWS + R2.K_AIR / 1.5e-3 * 0.6 * A_BOARD + H_R_IN * A_BOARD
BASE_CFG = dict(name='r2 as designed', C_N=57.0, C_B=10.0, C_T=25.0, C_S=35.0,
                g_NB=G_NB0, g_BT=G_BT0, g_BS=0.010, g_NS=0.31, g_TS=0.10,
                g_bore=G_BORE['r2'], g_wires=R2.wires_conductance(), eps_top=0.90, eps_side=0.90, eps_under=0.05, eps_drum=0.90,
                board_on_hat=True, power_on_top=False, pcm_g=0.0, pcm_Tm=50.0, pcm_L=180.0, g_NP=0.0, height=0.0, cost=0.0, mass=0.0)

OPTIONS = {
    # reflective shields: bright foil (silicone-adhesive aluminium tape, eps 0.05) on the drum top under and round the head
    # (the hot drum top no longer radiates onto the head's side; the underside is already bright in r2), and on the
    # underside of the top cap (the hot cap no longer radiates onto the head board)
    'S': dict(eps_drum=0.05, g_BT=G_BT0 - H_R_IN * A_BOARD * (1 - 0.05 / 0.9),
              label='reflective shields: foil on the drum top and under the top cap', cost=5.0, mass=2.0),
    # insulated pocket: 1.0 mm aerogel paper under the whole pack instead of the 0.5 mm silicone pad and 0.5 mm
    # aluminium spreader plate (same height), 0.5 mm aerogel strips on the four sides, aluminised polyimide tape on the
    # pack's top face (the 1.4 mm swell room stays air: nothing may press on the pouch)
    'I': dict(g_NS=1.0 / (1.0 / (K_AERO_HOT / 1.0e-3 * A_PACK) + 1.0 / (R2.K_PA12 / 1.5e-3 * A_PACK)) + 0.006,
              g_NB=R2.K_AIR / 1.4e-3 * A_PACK + 0.06 * H_R_IN * A_PACK + 390.0 * 2 * 0.128e-6 / 0.15,
              label='insulated pocket: 1.0 mm aerogel under and round the pack, foil on its top', cost=20.0, mass=-2.0),
    # the four screws that clamp the top ring and the board into the board posts in PEEK instead of A2 steel
    'N': dict(g_BT_minus=G_SCREWS * (1 - 0.25 / 16.0), label='PEEK screws for the top ring and the board', cost=6.0, mass=-1.0),
    # thermal mass: a 2.0 mm aluminium plate (20 g) under the pack (needs 1.5 mm more head height: the gas head of brief 10.6)
    'M': dict(C_N_add=18.0, label='thermal mass: 20 g aluminium plate under the pack (+1.5 mm head height)', cost=10.0, mass=20.0,
              height=1.5),
    # phase-change pack: 8 g paraffin (melting at 50 C) in two sealed aluminium sachets in the D-spaces beside the pack,
    # bonded to the pocket's side ribs (weak coupling to the pack)
    'P': dict(pcm_g_add=8.0, g_NP_add=0.06, label='phase-change pack: 8 g paraffin (50 C) in the D-spaces', cost=12.0, mass=11.0),
    # bore: 3.0 mm aerogel over the neck bore (P1_r2_checks variant D; head +2.0 mm)
    'B3': dict(g_bore=G_BORE['aerogel3'], label='3.0 mm aerogel over the neck bore (+2.0 mm head height)', cost=3.0, mass=0.5,
               height=2.0),
    # fan electronics from the hat to the head board's top face, bonded by a thermal pad to a black anodised aluminium top
    # cap that radiates to the room (brief 10.2 / 10.3); the head board then runs at the cap's temperature
    'FB': dict(board_on_hat=False, power_on_top=True, g_bore=G_BORE['no board on the hat'], g_wires=0.0, C_T_add=16.0, eps_top=0.85,
               g_BT=0.60, label='fan electronics on the head board under a black aluminium top cap', cost=25.0, mass=10.0),
    # the smaller 60 C pack (Jauch LP103450, 1,920 mAh, 35 g) in an aluminium tray with 7 g of paraffin round it
    # (pack 35 g against 55 g: -21 J/K; the 6061 tray, about 9 g, is bonded to the pack: +8 J/K; paraffin 7 g)
    'J': dict(C_N_add=-13.0, pcm_g_add=7.0, g_NP_add=0.25, label='Jauch 1,920 mAh pack (35 g) in a tray with 7 g paraffin round it',
              cost=8.0, mass=-4.0),
}


def make_cfg(codes):
    c = dict(BASE_CFG)
    c['codes'] = list(codes)
    add = dict(C_N=0.0, C_T=0.0, pcm_g=0.0, g_NP=0.0, g_BT=0.0)
    names = []
    for k in ('FB', 'S', 'I', 'N', 'M', 'P', 'B3', 'J'):
        if k not in codes:
            continue
        for kk, v in OPTIONS[k].items():
            if kk == 'label':
                continue
            if kk in ('cost', 'mass', 'height'):
                c[kk] = c.get(kk, 0.0) + v
            elif kk.endswith('_add'):
                add[kk[:-4]] += v
            elif kk == 'g_BT_minus':
                add['g_BT'] -= v
            elif kk == 'g_BT' and 'FB' in codes and k != 'FB':
                continue                     # with FB the board is bonded to the cap: the shields do not change that path
            else:
                c[kk] = v
        names.append(k)
    for kk, v in add.items():
        c[kk] += v
    if c['g_BT'] < 0.02:
        c['g_BT'] = 0.02
    c['name'] = '+'.join(n for n in names) if names else 'r2 as designed'
    return c


def eps_pair(e1, e2):
    return 1.0 / (1.0 / e1 + 1.0 / e2 - 1.0)


def rad(eps, F, A, t_sink, t):
    return eps * F * A * SIGMA * ((t_sink + 273.15) ** 4 - (t + 273.15) ** 4)


# --- PCM: enthalpy method ------------------------------------------------------------------------------------------------
CP_PCM_S, CP_PCM_L, DT_MELT = 2.0, 2.2, 2.0      # J/gK solid / liquid; melting band (K), paraffin (est.)


def pcm_T(H, cfg):
    """Temperature (C) of the PCM from its enthalpy above 25 C (J)."""
    m, Tm, L = cfg['pcm_g'], cfg['pcm_Tm'], cfg['pcm_L']
    H1 = m * CP_PCM_S * (Tm - DT_MELT / 2 - 25.0)
    H2 = H1 + m * L
    if H <= H1:
        return 25.0 + H / (m * CP_PCM_S)
    if H <= H2:
        return Tm - DT_MELT / 2 + DT_MELT * (H - H1) / (m * L)
    return Tm + DT_MELT / 2 + (H - H2) / (m * CP_PCM_L)


def pcm_H(T, cfg):
    m, Tm, L = cfg['pcm_g'], cfg['pcm_Tm'], cfg['pcm_L']
    if T <= Tm - DT_MELT / 2:
        return m * CP_PCM_S * (T - 25.0)
    H1 = m * CP_PCM_S * (Tm - DT_MELT / 2 - 25.0)
    if T <= Tm + DT_MELT / 2:
        return H1 + m * L * (T - Tm + DT_MELT / 2) / DT_MELT
    return H1 + m * L + m * CP_PCM_L * (T - Tm - DT_MELT / 2)


# --- states of the lid round the head ---------------------------------------------------------------------------------
def state(kind, flame=None, visor=False, cfg=None, t_room=25.0, kset=1):
    """Boundary conditions of the head for one operating state.
    kind: 'ind' (induction Medium), 'run' (gas, fan at High held at 2.0 A), 'runM' (gas, Medium), 'off' (gas, fan stopped:
    the plain-lid plume; the drum and hat soak at the last gas temperature at the fan)."""
    cfg = cfg or BASE_CFG
    if kind == 'ind':
        fc = faces_at('I4')
        o = R2.op_point('Medium')
        t_gas, pocket = ENV['IND-M']['exhaust'], ENV['IND-M']['pocket']
        qm, qb, q_head, q_cell = o['q_motor'], o['q_board'], o['q_head'], o['q_cell']
        sp = 'Medium'
    elif kind in ('run', 'runM'):
        if kind == 'run':
            hr = high_on_gas(flame, visor)
            q, t_gas, pocket = hr['q'], hr['t_gas'], hr['pocket']
            c = hr['c']
            sp = 'High'
        else:
            key = {'M': 'GMV-M' if visor else 'GM-M', 'H': 'GHV-M' if visor else 'GH-M'}[flame]
            q, t_gas, pocket = 4.0, ENV[key]['exhaust'], ENV[key]['pocket']
            c = gas_capped('Medium', t_gas)
            q = 4.0 * c['k']
            sp = 'Medium'
        shift = 0.0
        if visor:
            shift = pocket - pocket_of_flow(flame, q, False)
        fc = faces_at(flame, q, shift)
        qm = c['e']['p_loss']
        qb = c['e']['p_drv'] + c['b']['boost_loss'] + c['b']['p_9v'] + 0.5 * c['b']['wires_w']
        q_head, q_cell = c['b']['head_w'], c['b']['cell_w']
    elif kind == 'off':
        fc = faces_at({'M': 'Mp', 'H': 'Hp'}[flame])
        t_gas = None
        pocket = None
        qm = qb = 0.0
        q_head, q_cell = R2.AUX_W['Low'] * 0.6, 0.0       # controller and the red ring only (est.)
        sp = 'Low'
    else:
        raise ValueError(kind)
    return dict(kind=kind, flame=flame, visor=visor, fc=fc, t_gas=t_gas, pocket=pocket, q_motor=qm, q_board=qb,
                q_head=q_head, q_cell=q_cell, sp=sp, t_room=t_room, kset=kset)


def hat_temperature(st, cfg, t_n, t_soak=None):
    if st['kind'] == 'off':
        return t_soak
    qb = st['q_board'] if cfg['board_on_hat'] else 0.0
    t_h, _, _ = R2.hat_node(st['sp'], qb, st['q_motor'], st['t_gas'], st['kset'], t_n, cfg['g_bore'] + cfg['g_wires'])
    return t_h


def drum_top(st, t_soak=None):
    if st.get('t_drum') is not None:
        return st['t_drum']
    if st['kind'] == 'off':
        return t_soak
    pk = st['pocket'] if st['pocket'] is not None else st['t_gas']
    return st['t_gas'] - 0.25 * (st['t_gas'] - pk)


RAMP_TAU = 3.0     # min: the gas round the lid and in it builds up after the flame is lit (pan, dome warming; est. 2-5; = TAU_LID)


def ramped(st, t_min):
    """The state's temperatures building up from the room's after the flame is lit (first order, st['ramp_tau'] min)."""
    f = 1.0 - math.exp(-max(t_min, 0.0) / st['ramp_tau'])
    s2 = dict(st)
    s2['fc'] = dict(h=st['fc']['h'], Tref={k: 25.0 + (v - 25.0) * f for k, v in st['fc']['Tref'].items()})
    if st.get('t_gas') is not None:
        s2['t_gas'] = 25.0 + (st['t_gas'] - 25.0) * f
    if st.get('pocket') is not None:
        s2['pocket'] = 25.0 + (st['pocket'] - 25.0) * f
    return s2


def with_ramp(st, tau=None):
    s2 = dict(st)
    s2['ramp_tau'] = RAMP_TAU if tau is None else tau
    return s2


def scale_pocket(st, target):
    """The same state with every gas temperature's rise above the room scaled so that the air round the head is
    `target` (the founder's thermometer reading 2-3 cm above the knob stands for it)."""
    k = (target - 25.0) / (st['pocket'] - 25.0)
    s2 = dict(st)
    s2['fc'] = dict(h=st['fc']['h'], Tref={f: 25.0 + (v - 25.0) * k for f, v in st['fc']['Tref'].items()})
    s2['t_gas'] = 25.0 + (st['t_gas'] - 25.0) * k
    s2['pocket'] = target
    return s2


def simulate(cfg, phases, t0=25.0, dt=2.0, record=(10, 20, 40, 60), stop_at=None, t_soak=None, t0_cell=None, stop_after=None):
    """Five nodes: T top ring and cap, S side wall and floor, B head board, N cell pack, P phase-change pack.
    phases: list of (minutes, state). stop_at: cell temperature at which the fan stops (the rest of the time in the 'off'
    state of the same flame: plain-lid plume, drum and hat soaking at the last gas temperature at the fan).
    Returns the cell temperature at the recorded minutes, the minutes to each limit and the end state."""
    g_max = max((cfg['g_BT'] + cfg['g_TS'] + 0.25) / cfg['C_T'], (cfg['g_NS'] + cfg['g_TS'] + cfg['g_BS'] + 0.15) / cfg['C_S'],
                (cfg['g_NB'] + cfg['g_BT'] + cfg['g_BS'] + cfg['g_wires']) / cfg['C_B'],
                (cfg['g_NS'] + cfg['g_NB'] + cfg['g_bore'] + cfg['g_NP']) / cfg['C_N'])
    dt = min(dt, 0.5 / g_max)
    dt = 60.0 / math.ceil(60.0 / dt)          # whole steps per minute
    tT = tS = tB = t0
    tN = t0 if t0_cell is None else t0_cell
    H = pcm_H(tN, cfg) if cfg['pcm_g'] > 0 else 0.0
    tP = tN
    rec, reach = {}, {}
    total = sum(m for m, _ in phases)
    t, i_ph, t_ph_end = 0.0, 0, phases[0][0] * 60.0
    st = phases[0][1]
    stopped, t_stop = False, None
    soak = t_soak
    hist, peak_board = [], t0
    F_tr = cfg.get('F_top_room', F_TOP_ROOM)
    F_sd = cfg.get('F_side_drum', F_SIDE_DRUM)
    F_sr = cfg.get('F_side_room', 1.0 - F_sd)
    F_ud = cfg.get('F_under_drum', 1.0)
    e_sd = eps_pair(cfg['eps_side'], cfg['eps_drum'])
    e_ud = eps_pair(cfg['eps_under'], cfg['eps_drum'])
    while t <= total * 60.0 + 1e-9:
        while t > t_ph_end and i_ph < len(phases) - 1:
            i_ph += 1
            t_ph_end += phases[i_ph][0] * 60.0
            if not stopped:
                st = phases[i_ph][1]
        if (((stop_at is not None and tN >= stop_at) or (stop_after is not None and t >= stop_after * 60.0))
                and not stopped and st['kind'] != 'off'):
            stopped, t_stop = True, t / 60.0
            soak = st['t_gas'] if soak is None else soak
            st = state('off', st['flame'], cfg=cfg)
        if st['kind'] != 'off' and st['t_gas'] is not None:
            soak = st['t_gas'] if t_soak is None else t_soak
        mins = t / 60.0
        for r_ in record:
            if abs(mins - r_) < dt / 120.0:
                rec[r_] = tN
        for lim in (43.0, 50.0, 55.0, 60.0, 70.0, 80.0):
            if lim not in reach and tN >= lim:
                reach[lim] = mins
        for lim in (85.0, 105.0):
            if ('B', lim) not in reach and tB >= lim:
                reach[('B', lim)] = mins
        if abs(t / 60.0 - round(t / 60.0)) < 1e-9:
            hist.append((round(mins), tN, tB, tT, tS))
        peak_board = max(peak_board, tB)
        ste = ramped(st, t / 60.0 - st.get('_t_on', 0.0)) if st.get('ramp_tau') else st
        fc = ste['fc']
        t_room = ste['t_room']
        t_hat = hat_temperature(ste, cfg, tN, soak)
        t_drum = drum_top(ste, soak)
        q_cell = st['q_cell']
        q_board = st['q_head'] - q_cell
        # top ring and cap
        qT = fc['h']['top'] * A_TOP * (fc['Tref']['top'] - tT) + rad(cfg['eps_top'], F_tr, A_TOP, t_room, tT)
        qT += cfg['g_BT'] * (tB - tT) + cfg['g_TS'] * (tS - tT)
        # side wall and floor
        qS = fc['h']['side'] * A_SIDE * (fc['Tref']['side'] - tS) + fc['h']['under'] * A_UNDER * (fc['Tref']['under'] - tS)
        qS += rad(cfg['eps_side'], F_sr, A_SIDE, t_room, tS) + rad(e_sd, F_sd, A_SIDE, t_drum, tS)
        qS += rad(e_ud, F_ud, A_UNDER, t_drum, tS) + G_WALL * (t_drum - tS)
        qS += cfg['g_NS'] * (tN - tS) + cfg['g_TS'] * (tT - tS) + cfg['g_BS'] * (tB - tS)
        # head board (with the fan's power stage on it in option FB)
        qB = q_board + cfg['g_NB'] * (tN - tB) + cfg['g_BT'] * (tT - tB) + cfg['g_BS'] * (tS - tB)
        qB += cfg['g_wires'] * (t_hat - tB)
        if cfg['power_on_top'] and st['kind'] != 'off':
            qB += st['q_board']
        # cell
        qN = q_cell + cfg['g_bore'] * (t_hat - tN) + cfg['g_NB'] * (tB - tN) + cfg['g_NS'] * (tS - tN)
        if cfg['pcm_g'] > 0:
            tP = pcm_T(H, cfg)
            qP = cfg['g_NP'] * (tN - tP)
            qN -= qP
            H += qP * dt
        tN += dt * qN / cfg['C_N']
        tB += dt * qB / cfg['C_B']
        tT += dt * qT / cfg['C_T']
        tS += dt * qS / cfg['C_S']
        t += dt
    return dict(rec=rec, reach=reach, t_stop=t_stop, end=tN, board=tB, top=tT, shell=tS, pcm=tP, hist=hist, peak_board=peak_board)


def replica_state():
    """The induction Medium state exactly as P1_r2_checks.head_deriv sets it (electronics.md B7 air model, r2's h)."""
    top, side, under, t_wall, _ = R2.E.air4('MEDIUM', 0.25)
    o = R2.op_point('Medium')
    return dict(kind='ind', flame=None, visor=False, fc=dict(h=dict(top=R2.GS['h_conv_ts'][1], side=R2.GS['h_conv_ts'][1],
                under=R2.GS['h_conv_under'][1]), Tref=dict(top=top, side=side, under=under)), t_gas=o['t_gas'], pocket=None,
                q_motor=o['q_motor'], q_board=o['q_board'], q_head=o['q_head'], q_cell=o['q_cell'], sp='Medium', t_room=25.0,
                kset=1, t_drum=t_wall)


def sec_verify():
    """The four-node model, set up as P1_r2_checks' two-node model, must give r2's induction result."""
    rep = dict(BASE_CFG, g_TS=2.0, C_T=20.0, C_S=40.0, C_N=55.0, C_B=10.0, F_top_room=0.9, F_side_room=0.6, F_side_drum=0.3,
               F_under_drum=0.85, g_NS=0.31, g_NB=1.0, g_BT=0.029, g_BS=0.0, g_wires=0.0)
    n, _, _ = steady(rep, replica_state())
    r2 = R2.head_model('Medium', R2.BASE, 1, 0.25)
    r20 = simulate(rep, [(60, replica_state())], record=(20, 60))
    rows = [('steady, Medium, central', f1(n), f1(r2['N']), f'{n - r2["N"]:+.2f}'),
            ('after 20 min', f1(r20['rec'][20]), f1(r2['N20']), f'{r20["rec"][20] - r2["N20"]:+.2f}'),
            ('after 60 min', f1(r20['rec'][60]), f1(r2['N60']), f'{r20["rec"][60] - r2["N60"]:+.2f}')]
    md_table('verify', ['Induction, r2 baseline B, r2 coefficients', 'This model (C)', 'P1_r2_checks (C)', 'Difference (K)'], rows,
             'G6. Check: this model set up as P1_r2_checks reproduces its head temperatures')
    check('head model reproduces P1_r2_checks (steady, Medium)', n - r2['N'], abs(n - r2['N']) < 1.0, 'within 1 K')
    check('head model reproduces P1_r2_checks (20 min)', r20['rec'][20] - r2['N20'], abs(r20['rec'][20] - r2['N20']) < 1.5, 'within 1.5 K')
    J['verify'] = dict(steady=n, r2_steady=r2['N'], m20=r20['rec'][20], r2_20=r2['N20'])


COMBOS = ['', 'S', 'I', 'N', 'M', 'P', 'B3', 'FB', 'J', 'S+I', 'S+I+P', 'S+I+J', 'S+I+J+P', 'S+I+N+J+P', 'S+I+J+P+B3',
          'S+I+M+J+P+B3', 'FB+S+I', 'FB+S+I+J+P']


def cfg_of(combo):
    return make_cfg([c for c in combo.split('+') if c])


def sec_hd():
    """The head-transfer CFD: h and T_ref by face, and what the head would take in if held at 60 C."""
    rows = []
    lab = {'I4': 'induction, Medium', 'M4': 'gas medium flame, Medium', 'M6': 'gas medium flame, High 6 L/s', 'H4': 'gas high flame, Medium',
           'H6': 'gas high flame, High 6 L/s', 'Mp': 'gas medium flame, fan stopped (plain lid)', 'Hp': 'gas high flame, fan stopped (plain lid)'}
    for key in ('I4', 'M4', 'M6', 'H4', 'H6', 'Mp', 'Hp'):
        p_ = HD_POINTS.get(key)
        if p_ is None:
            rows.append((lab[key], 'not run', '', '', '', '', '', '', ''))
            continue
        q60 = sum(p_['h'][f] * a * (p_['Tref'][f] - 60.0) for f, a in (('top', A_TOP), ('side', A_SIDE), ('under', A_UNDER)))
        g = sum(p_['h'][f] * a for f, a in (('top', A_TOP), ('side', A_SIDE), ('under', A_UNDER)))
        rows.append((lab[key], f0(p_['T_cap']) if p_['T_cap'] is not None else 'adiabatic',
                     *(f'{p_["h"][f]:.1f} / {p_["Tref"][f]:.0f}' for f in HD_FACES), f'{g:.3f}', f'{q60:.1f}',
                     f1(p_['makeup']) if p_['makeup'] is not None else '-', p_['src']))
    md_table('hd', ['Operating point', 'Drum top held at (C)', 'Top: h (W/m2K) / T_ref (C)', 'Side: h / T_ref', 'Underside: h / T_ref',
                    'Convective conductance of the head (W/K)', 'Heat into a head held at 60 C (W)', 'Air into the lid (C)', 'Source case'],
             rows, 'G6. How strongly the air round the head heats it (head-transfer CFD, P1 r2 head; convection only; est.)')


INT_JSON = os.path.join(GAS, 'gas_interior.json')


def sec_interior_compare():
    """The gas interior study (finished while this report was written) against the lead's pick-up basis used here."""
    if not os.path.exists(INT_JSON):
        return None
    d = json.load(open(INT_JSON))['operating_points']
    rows, res = [], {}
    for key, ek, lab in (('M_Q4', 'GM-M', 'medium flame, Medium'), ('H_Q4', 'GH-M', 'high flame, Medium')):
        o = d[key]
        e = ENV[ek]
        mine = dict(exhaust=e['exhaust'], cart=interior(e, 'pack_in', 'exhaust'), cart_max=interior(e, 'pack_in_max', 'exhaust'),
                    dish=min(interior(e, 'dish_max', 'exhaust'), pan(e)['floor']), glass_in=e['glass_max'],
                    rim=pan(e)['wall'])
        theirs = dict(exhaust=o['exhaust_C'], cart=o['cartridge_in_C']['mean'], cart_max=o['cartridge_in_C']['max'], dish=o['dish_max_C'],
                      glass_in=o['glass']['inner_max_C'], rim=o['rim_silicone_max_C'])
        res[key] = dict(mine=mine, theirs=theirs, pickup=o['heat_W']['air_picks_up_inside'])
        for k, lab2 in (('exhaust', 'exhaust (gas to the fan)'), ('cart', 'gas entering the pleat pack, mean'), ('cart_max', 'gas entering the pleat pack, hottest'),
                        ('dish', 'drip dish, hottest'), ('glass_in', 'glass, hottest'), ('rim', 'pan silicone at the pan, hottest')):
            rows.append((lab, lab2, f0(mine[k]), f0(theirs[k]), f'{theirs[k] - mine[k]:+.0f}'))
    md_table('interior', ['Hob', 'Where', 'This report, lead\'s basis (C)', 'Gas interior study (C)', 'Difference (K)'], rows,
             'G1. The air path: the lead\'s pick-up basis used here against the gas interior study (gas_interior.json; est.)')
    J['interior_compare'] = res
    return res


def sec_model_checks():
    """Self-checks of the head model: settled state is steady, the paraffin's enthalpy is consistent, timeline consistent."""
    cfg = cfg_of(REC)
    st = state('run', 'M')
    r1 = simulate(cfg, [(600, st)], dt=5.0, record=())
    r2 = simulate(cfg, [(660, st)], dt=5.0, record=())
    check('head model: settled cell steady over the last hour (recommended head, medium flame)', r2['end'] - r1['end'],
          abs(r2['end'] - r1['end']) < 0.05, 'under 0.05 K')
    errs = [abs(pcm_T(pcm_H(T, cfg), cfg) - T) for T in (30.0, 45.0, 49.5, 50.0, 50.5, 55.0, 80.0)]
    check('paraffin enthalpy and temperature round-trip', max(errs), max(errs) < 1e-6, 'exact')
    m = cfg['pcm_g'] * cfg['pcm_L']
    check('paraffin latent heat in the recommended head (J)', m, 2500 < m < 3000, '15 g x 180 J/g = 2,700 J')
    # a head with no heat sources in still 25 C surroundings stays at 25 C
    st0 = dict(state('off', 'M'))
    st0['fc'] = dict(h={f: 10.0 for f in HD_FACES}, Tref={f: 25.0 for f in HD_FACES})
    st0['q_head'] = st0['q_cell'] = 0.0
    r0 = simulate(cfg, [(60, st0)], record=(), t_soak=25.0)
    check('head model: no source, 25 C everywhere -> stays 25 C', r0['end'] - 25.0, abs(r0['end'] - 25.0) < 1e-6, 'exact')


def sec_ind_check():
    """Induction, Medium: the head as designed and the recommended head, with r2's coefficients and with the CFD's."""
    rows = []
    r2 = R2.head_model('Medium', R2.BASE, 1, 0.25)
    rows.append(('P1_r2_checks (its own model, baseline B)', 'r2 h: 6 / 6 / 3 W/m2K, air from electronics.md B7', f1(r2['N20']), f1(r2['N60']), f1(r2['N'])))
    for combo in ('', REC):
        cfg = cfg_of(combo)
        for lab, st in (('r2 coefficients (h 6 / 6 / 3, B7 air)', replica_state()), ('head-transfer CFD (induction run)' if 'I4' in HD_POINTS
                        else 'fallback (h 8 / 6 / 3 round 47 C air; induction CFD not run)', state('ind'))):
            r = simulate(cfg, [(60, st)], record=(20, 60))
            n, _, _ = steady(cfg, st)
            rows.append((cfg['name'], lab, f1(r['rec'].get(20)), f1(r['rec'].get(60)), f1(n)))
    md_table('ind_check', ['Head', 'Outside coefficients', 'Cell after 20 min (C)', 'after 60 min (C)', 'steady (C)'], rows,
             'Induction, Medium, still air: the cell with the earlier and the new outside coefficients (est.)')
    J['ind_check'] = rows


def sec_cfd_checks():
    """The head-transfer cases: energy balance, air into the lid against the exterior study."""
    import glob
    rows = []
    ref = {'M4': ENV['GM-M']['intake'], 'M6': ENV['GM-H']['intake'], 'H4': ENV['GH-M']['intake'], 'I4': ENV['IND-M']['intake']}
    for d in sorted(glob.glob(os.path.join(GAS, 'cases', 'gas_hd_*'))):
        fm = os.path.join(d, 'metrics.json')
        if not os.path.exists(fm):
            continue
        m = json.load(open(fm))
        nm = os.path.basename(d)
        key = nm.split('_')[2]
        bal = m.get('heat_budget_W', {}).get('balance_W')
        mu = m.get('T_makeup_C')
        rows.append((nm, f'{m.get("ncells", 0)}', f1(bal) if bal is not None else '-', f1(mu) if mu is not None else 'plain lid',
                     f1(ref.get(key)) if ref.get(key) is not None else '-', f'{m.get("mass_imbalance_gs", 0.0):.1e}',
                     f'{m.get("wall_time_s", 0.0) / 60:.0f}'))
    md_table('cfd_checks', ['Case', 'Cells', 'Energy balance (W)', 'Air into the lid (C)', 'Exterior study, same point (C)',
                            'Mass imbalance (g/s)', 'Wall time (min)'], rows, 'Head-transfer CFD: checks of every case')


def sec_battery():
    """Cell temperature against time on gas, every option alone and combined."""
    res = {}
    st_ind = state('ind')
    for flame in ('M', 'H'):
        st_run = with_ramp(state('run', flame))
        rows = []
        for combo in COMBOS:
            cfg = cfg_of(combo)
            r = simulate(cfg, [(60, st_run)])
            n_ind, _, _ = steady(cfg, st_ind)
            res[(flame, combo)] = dict(run=r, ind=n_ind, cfg=cfg)
            rows.append((cfg['name'], *(f1(r['rec'].get(m)) for m in (10, 20, 40, 60)),
                         f0(r['reach'].get(55.0)) if 55.0 in r['reach'] else '> 60',
                         f0(r['reach'].get(60.0)) if 60.0 in r['reach'] else '> 60',
                         f0(r['reach'].get(('B', 85.0))) if ('B', 85.0) in r['reach'] else '> 60', f1(n_ind),
                         f'{cfg["height"]:+.1f}' if cfg['height'] else '0', f'{cfg["mass"]:+.0f}', f'{cfg["cost"]:.0f}'))
        md_table('bat_' + flame, ['Options', '10 min', '20 min', '40 min', '60 min', 'Minutes to 55 C', 'Minutes to 60 C',
                                  'Head board reaches 85 C (min)', 'Induction Medium, steady (C)', 'Head height (mm)', 'Mass (g)', 'Cost ($)'], rows,
                 'G6. Cell temperature (C) on gas, %s, fan at High held at 2.0 A, lid and cell at 25 C when the flame is lit, still air (est.)'
                 % ('medium flame 1.8 kW' if flame == 'M' else 'high flame 3.5 kW'))
    J['battery'] = {f'{k[0]}:{k[1] or "r2"}': dict(rec={str(m): round(v, 1) for m, v in d['run']['rec'].items()},
                                                    reach={str(kk): round(vv, 1) for kk, vv in d['run']['reach'].items()
                                                           if not isinstance(kk, tuple)},
                                                    board85=d['run']['reach'].get(('B', 85.0)),
                                                    ind=round(d['ind'], 1)) for k, d in res.items()}
    return res


def after_stop(cfg, flame, stop, visor=False, t0=25.0, minutes=90):
    """The fan runs at High until the cell reaches `stop`, then stops (the lid is a plain lid in the flame's plume, the drum
    and hat soak at the last gas temperature at the fan). Minutes to the stop, and from the stop to 70 and 80 C."""
    r = simulate(cfg, [(minutes, with_ramp(state('run', flame, visor)))], t0=t0, stop_at=stop, record=(10, 20, 40, 60))
    ts = r['t_stop']
    to70 = None if 70.0 not in r['reach'] or ts is None else r['reach'][70.0] - ts
    to80 = None if 80.0 not in r['reach'] or ts is None else r['reach'][80.0] - ts
    return dict(r=r, t_stop=ts, to70=to70, to80=to80)


def sec_battery_stop(res):
    """What happens after the cell's stop: the lid keeps heating it, so the user has minutes, not hours.
    The stop is the firmware's gas value: 58 C for the Jauch 60 C pack (option J), 53 C for the USE 55 C pack."""
    rows, keep = [], {}
    for combo in ('', 'S+I+P', 'S+I+J+P', 'S+I+J+P+B3', 'FB+S+I+J+P'):
        cfg = cfg_of(combo)
        stop = 58.0 if 'J' in combo else 53.0
        pack = 'Jauch 60 C' if 'J' in combo else 'USE 55 C'
        for flame, visor, lab in (('M', False, 'medium flame'), ('M', True, 'medium flame, visor intake'), ('H', False, 'high flame')):
            a = after_stop(cfg, flame, stop, visor)
            keep[(combo, flame, visor, stop)] = a
            t65 = None
            rows.append((cfg['name'], pack, lab, f0(stop), f1(a['t_stop']), f1(a['to70']), f1(a['to80'])))
    md_table('bat_stop', ['Options', 'Pack', 'Hob', 'Cell stop (C)', 'Minutes of fan at High before the stop', 'Then minutes to 70 C',
                          'Then minutes to 80 C'], rows,
             'G6. The fan stops at the cell limit; the lid stays on the flame (plain-lid plume; est.)')
    J['battery_stop'] = {f'{k[0] or "r2"}:{k[1]}{"V" if k[2] else ""}:{k[3]:.0f}': dict(t_stop=a['t_stop'], to70=a['to70'], to80=a['to80'])
                         for k, a in keep.items()}
    return keep


REC = 'S+I+J+P'          # the recommended in-envelope head (section 3 of the report)


def scaled_state(st, h_factor=1.0, t_room=None, fallback=False):
    """A copy of a state with the convection scaled (or replaced by r2's coefficients) and another room temperature."""
    s2 = dict(st)
    fc = st['fc']
    if fallback:
        fc = dict(h=dict(top=8.0, side=6.0, under=3.0), Tref=dict(fc['Tref']))
    s2['fc'] = dict(h={f: v * h_factor for f, v in fc['h'].items()}, Tref=dict(fc['Tref']))
    if t_room is not None:
        s2['t_room'] = t_room
    return s2


def sec_paths():
    """Where the cell's heat comes from on a medium flame at High, at the moment the cell passes 45 C."""
    rows = []
    st = with_ramp(state('run', 'M'))
    for combo in ('', REC):
        cfg = cfg_of(combo)
        r = simulate(cfg, [(30, st)], record=())
        m, tN, tB, tT, tS = next(h for h in r['hist'] if h[1] >= 45.0)
        ste = ramped(st, m)
        th = hat_temperature(ste, cfg, tN, None)
        rows.append((cfg['name'], f'{m:.0f}', f0(tS), f0(tB), f0(tT), f0(th), f'{cfg["g_NS"] * (tS - tN):.1f}',
                     f'{cfg["g_bore"] * (th - tN):.1f}', f'{cfg["g_NB"] * (tB - tN):.1f}', f'{st["q_cell"]:.2f}'))
    md_table('paths', ['Head', 'Minute', 'Shell (C)', 'Head board (C)', 'Top (C)', 'Hat (C)', 'From the shell (W)', 'Up the neck bore (W)',
                       'From the board (W)', 'Own current (W)'], rows,
             'G6. Where the cell\'s heat comes from when it passes 45 C (medium flame, High at 2 A; est.)')


def sec_battery_sens():
    """Sensitivity of the recommended head on a medium flame at High: convection, room, paraffin, start temperature."""
    rows = []
    base = cfg_of(REC)
    st = with_ramp(state('run', 'M'))

    def row(lab, cfg, stt, t0_cell=None):
        r = simulate(cfg, [(60, stt)], t0_cell=t0_cell)
        rows.append((lab, *(f1(r['rec'].get(m)) for m in (10, 20, 40, 60)),
                     f1(r['reach'].get(55.0)) if 55.0 in r['reach'] else '> 60', f1(r['reach'].get(60.0)) if 60.0 in r['reach'] else '> 60',
                     f0(r['peak_board'])))
        return r
    row('recommended head, central', base, st)
    row('convection as r2 assumed (h 8 / 6 / 3 W/m2K)', base, scaled_state(st, fallback=True))
    row('convection 30 % higher than the CFD', base, scaled_state(st, 1.3))
    row('convection 30 % lower than the CFD', base, scaled_state(st, 0.7))
    row('warm range hood above: the top sees 45 C, not 25 C', base, scaled_state(st, t_room=45.0))
    row('paraffin 160 J/g (low end)', dict(base, pcm_L=160.0), st)
    row('paraffin 210 J/g (high end)', dict(base, pcm_L=210.0), st)
    row('paraffin melting at 46 C', dict(base, pcm_Tm=46.0), st)
    row('paraffin melting at 54 C', dict(base, pcm_Tm=54.0), st)
    row('aerogel 0.030 W/mK (compressed or hot)', dict(base, g_NS=base['g_NS'] * 0.030 / K_AERO_HOT), st)
    row('cell already at 40 C at the start (second cook)', base, st, t0_cell=40.0)
    row('gas at full temperature from the first second (no build-up)', base, state('run', 'M'))
    row('fast build-up (2 min)', base, with_ramp(state('run', 'M'), 2.0))
    row('slow build-up (5 min)', base, with_ramp(state('run', 'M'), 5.0))
    row('visor intake (d2b) fitted', base, with_ramp(state('run', 'M', visor=True)))
    if os.path.exists(INT_JSON):
        dlt = ENV['GM-M']['exhaust'] - json.load(open(INT_JSON))['operating_points']['M_Q4']['exhaust_C']
        st_i = dict(st)
        st_i['t_gas'] = st['t_gas'] - dlt
        st_i['pocket'] = st['pocket'] - 0.6 * dlt
        st_i['fc'] = dict(h=st['fc']['h'], Tref={f: v - 0.6 * dlt for f, v in st['fc']['Tref'].items()})
        row(f'gas at the fan {dlt:.0f} K cooler, as the interior study finds (air round the head {0.6 * dlt:.0f} K cooler)', base, st_i)
    row('Medium instead of High (no gas step-up)', base, with_ramp(state('runM', 'M')))
    md_table('bat_sens', ['Recommended head, medium flame, High at 2 A', '10 min', '20 min', '40 min', '60 min', 'Minutes to 55 C',
                          'Minutes to 60 C', 'Head board peak (C)'], rows, 'G6. How sure: the recommended head under other assumptions (est.)')


def hat_stop_time(flame, visor=False):
    """Minutes from lighting until the hat rule stops the fan (105 C held 30 s), central time constants."""
    t_inf = FAN_RES[(flame, visor, 3.7)]['t_gas']
    t = time_to(105.0, t_inf, TAU_LID[1], TAU_HAT[1], J.get('fw_lag_hat', 20.0))
    return None if t is None else t + 0.5


def sec_p1_timeline():
    """P1 as it would behave with the fan board on the hat: the hat rule stops the fan first (section 4), then the lid sits
    on the flame with its fan off. Cell temperature against time, and the minutes to the cell's warnings."""
    rows, keep = [], {}
    gm = FAN_RES[('M', False, 3.7)]
    lag = J.get('fw_lag_hat', 20.0)
    for flame, visor, lab in (('M', False, 'medium flame'), ('M', True, 'medium flame, visor intake'), ('H', False, 'high flame')):
        t_stop = hat_stop_time(flame, visor) or 60.0
        for combo in ('', 'S', REC):
            cfg = cfg_of(combo)
            r = simulate(cfg, [(60, with_ramp(state('run', flame, visor)))], stop_after=t_stop, record=(10, 20, 40, 60))
            keep[(combo, flame, visor)] = dict(t_stop=t_stop, r=r)
            rows.append((lab, cfg['name'], f1(t_stop), f1(r['rec'].get(10)), f1(r['rec'].get(20)),
                         *(f1(r['reach'].get(x)) if x in r['reach'] else '> 60' for x in (43.0, 50.0, 55.0, 60.0, 70.0))))
    md_table('p1_timeline', ['Hob', 'Head', 'Fan stopped by the hat rule at (min)', 'Cell at 10 min', 'Cell at 20 min', 'Minutes to 43 C',
                             'to 50 C', 'to 55 C', 'to 60 C', 'to 70 C'], rows,
             'G6. P1 as it would run: the hat rule stops the fan, the lid stays on the flame (cold start; est.)')
    J['p1_timeline'] = {f'{k[0] or "r2"}:{k[1]}{"V" if k[2] else ""}': dict(t_stop=v['t_stop'], reach={str(a): b for a, b in v['r']['reach'].items()
                                                                                                       if not isinstance(a, tuple)})
                        for k, v in keep.items()}


def sec_thermometer():
    """Session length against the air round the head: what the founder's plain-lid thermometer test (brief 10.5 item 11)
    would mean for the battery. The flow pattern and h are the model's; every gas temperature is scaled."""
    rows, keep = [], {}
    st0 = state('run', 'M')
    for target in (60.0, 70.0, 80.0, 90.0, 100.0, 110.0, st0['pocket']):
        st = with_ramp(scale_pocket(st0, target))
        cells = []
        for combo in ('', REC):
            r = simulate(cfg_of(combo), [(90, st)], record=(20, 40, 60))
            keep[(combo, round(target))] = r
            cells += [f1(r['rec'].get(20)), f0(r['reach'].get(55.0)) if 55.0 in r['reach'] else '> 90',
                      f0(r['reach'].get(60.0)) if 60.0 in r['reach'] else '> 90']
        rows.append((f0(target), f0(st['t_gas']), *cells))
    md_table('thermometer', ['Air round the head (C)', 'Gas at the fan (C)', 'r2 head: cell at 20 min', 'r2: min to 55 C', 'r2: min to 60 C',
                             'Recommended head: cell at 20 min', 'Recommended: min to 55 C', 'Recommended: min to 60 C'], rows,
             'G6. Session length against the air round the head (medium-flame flow pattern, fan at High; gas temperatures scaled; est.)')
    J['thermometer'] = {f'{k[0] or "r2"}:{k[1]}': dict(t55=v['reach'].get(55.0), t60=v['reach'].get(60.0), c20=v['rec'].get(20))
                        for k, v in keep.items()}


def fig_cell():
    """Figure: cell temperature after a medium flame is lit, fan at High until the cell's stop, then off."""
    try:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
    except Exception:      # noqa: BLE001
        return None
    series = [('Head as designed (USE pack, stop 53 C)', '', 53.0, False, '#257de0', 'As designed'),
              ('Recommended head (Jauch pack, stop 58 C)', REC, 58.0, False, '#f47230', 'Recommended'),
              ('Recommended head with the visor intake', REC, 58.0, True, '#00b894', 'Recommended + visor')]
    ink, ink2, grid = '#191919', '#666666', '#e6e6e6'
    fig, ax = plt.subplots(figsize=(7.2, 4.2), dpi=100)
    for side in ('top', 'right'):
        ax.spines[side].set_visible(False)
    for side in ('left', 'bottom'):
        ax.spines[side].set_color(ink2)
    ax.tick_params(colors=ink2, labelsize=9)
    ax.grid(axis='y', color=grid, linewidth=0.8)
    ax.set_axisbelow(True)
    for y, lab, dy in ((55.0, '55 C: USE pack rating', -1.2), (60.0, '60 C: Jauch pack rating', 1.2)):
        ax.axhline(y, color=ink2, linewidth=0.8, linestyle=(0, (4, 3)))
        ax.text(40.6, y + dy, lab, color=ink2, fontsize=8, va='center')
    for lab, combo, stop, visor, col, short_lab in series:
        a = after_stop(cfg_of(combo), 'M', stop, visor, minutes=40)
        xs = [h[0] for h in a['r']['hist']]
        ys = [h[1] for h in a['r']['hist']]
        ax.plot(xs, ys, color=col, linewidth=2.0, label=lab, solid_capstyle='round')
        if a['t_stop'] is not None:
            ys_stop = stop
            ax.plot([a['t_stop']], [ys_stop], marker='o', markersize=8, color=col, markeredgecolor='white', markeredgewidth=2, zorder=5)
        ax.text(40.6, ys[-1], short_lab, color=ink, fontsize=8, va='center')
    ax.set_xlim(0, 40)
    ax.set_ylim(20, 110)
    ax.set_xlabel('Minutes after a medium gas flame (1.8 kW) is lit', color=ink, fontsize=9)
    ax.set_ylabel('Cell temperature (C)', color=ink, fontsize=9)
    ax.set_title('Cell temperature on gas: fan at High until the cell\'s stop (dot), then off; model worst case, est.',
                 color=ink, fontsize=9.5, loc='left')
    leg = ax.legend(loc='upper left', fontsize=8, frameon=False)
    for t in leg.get_texts():
        t.set_color(ink)
    fig.subplots_adjust(right=0.76, left=0.09, bottom=0.12, top=0.9)
    os.makedirs(os.path.join(HERE, 'fig'), exist_ok=True)
    out_ = os.path.join(HERE, 'fig', 'P1_gas_cell_vs_time.svg')
    fig.savefig(out_, facecolor='#ffffff')
    fig.savefig(out_.replace('.svg', '.png'), facecolor='#ffffff', dpi=150)
    plt.close(fig)
    return out_


def sec_bench():
    """Bench mode (no lithium cell: a dummy of the same heat capacity, power from a supply on the counter): what the head
    board sees on gas, and the dummy as a recorder."""
    rows = []
    for combo in ('', REC):
        cfg = dict(cfg_of(combo))
        for flame in ('M', 'H'):
            st = dict(with_ramp(state('run', flame)))
            st['q_cell'] = 0.0
            st['q_head'] = R2.AUX_W['High']
            r = simulate(cfg, [(60, st)], stop_after=hat_stop_time(flame))
            b85 = r['reach'].get(('B', 85.0))
            rows.append((cfg['name'], 'medium' if flame == 'M' else 'high', *(f1(r['rec'].get(m)) for m in (10, 20, 40, 60)), f0(r['peak_board']),
                         f1(b85) if b85 is not None else '> 60'))
    md_table('bench', ['Head', 'Flame', 'Dummy 10 min', '20 min', '40 min', '60 min', 'Head board peak (C)', 'Head board reaches 85 C (min)'], rows,
             'G6. Bench mode on gas: the dummy cell and the head board (fan at High until the hat rule stops it, then off, lid left on; est.)')


def steady(cfg, st, t_soak=None):
    """Steady state of a configuration in one state (long integration)."""
    r = simulate(cfg, [(600, st)], dt=5.0, record=(), t_soak=t_soak)
    return r['end'], r['top'], r['shell']


# =====================================================================================================================
# G4. EVERY PART AGAINST ITS RATING
# =====================================================================================================================
# Ratings: [R1] R1_jlc_processes.md, [R2] R2_bought_parts.md, [R4] R4_dome_sources.md, [R5] R5_hot_filter_and_fan.md,
# [R6] R6_flat_motor.md, [R7] R7_flat_battery.md, [R8] R8_low_profile_board_parts.md, [LG] P1_r2_lid_group.md,
# [B6] docs/electronics.md B6, (rec.) recalled engineering value, UNCONFIRMED where nobody has checked it.
def part_temps(key, rim, mh, head):
    """Temperatures of every part in one environment (C). rim: G2 results; mh: G3 motor/hat; head: G6 steady head."""
    e = ENV[key]
    ii = IND_INT[e['sp']]
    p = pan(e)
    ind = e['hob'] == 'induction'
    t = {}
    t['glass'] = max(e['glass_max'], interior(e, 'glass_in_max', 'intake') if ind else e['glass_max'])
    t['pc_dome'] = max(t['glass'], rim['pc_flange'])
    t['ring'] = rim['T']
    t['s1'] = ii['rim_sil_max'] if ind else rim['s1_contact']
    t['s1_edge'] = rim['s1_edge']
    t['rtv_bond'] = rim['bond']
    t['s2_s3'] = rim['T']
    t['hub'] = ii['hub'] if ind else e['intake_max']
    t['g1g2'] = t['hub']
    t['cap'] = interior(e, 'cap_max', 'exhaust')
    # nozzle ring: its top in the fresh air, its lip in the dome air at the cap's hottest point: midway (est.)
    t['nozzle'] = 0.5 * ((ii['hub'] if ind else e['intake_max']) + t['cap'])
    t['frame'] = interior(e, 'pack_in_max', 'exhaust')
    t['media'] = interior(e, 'pack_in_max', 'exhaust')
    t['sealant'] = t['media']
    t['carbon'] = e['exhaust']
    t['magnets'] = e['exhaust']
    t['retainer_compound'] = e['exhaust']
    t['dish'] = min(interior(e, 'dish_max', 'exhaust'), p['floor'])
    t['basket'] = interior(e, 'dish', 'exhaust') if ind else min(interior(e, 'dish', 'exhaust'), p['floor'])
    t['pads_cords'] = e['exhaust']
    t['drum'] = e['exhaust']
    t['drum_top'] = e['exhaust'] - 0.25 * (e['exhaust'] - e['pocket'])
    t['wheel'] = e['exhaust']
    t['blower'] = e['exhaust']
    t['motor'] = mh['motor']
    t['hat'] = mh['hat']
    t['thermostat'] = mh['hat']
    t['hall'] = e['exhaust']
    t['probe_exh'] = e['exhaust']
    t['cables_drum'] = e['exhaust']
    t['neck'] = t['drum_top']
    t['head_shell'] = max(head['S'], head['T'])
    t['light_ring'] = head['T']
    t['head_board'] = head['N']
    t['cell'] = head['N']
    t['underside_foil'] = head['S']
    return t


# (code, part, material or rating basis, continuous rating C, short-term rating C, what goes first)
PARTS = [
    ('glass', 'M-D01 dome, tempered soda-lime glass 3.0-4.2 mm', 'tempered glass about 250 C continuous; thermal shock 180-200 K [R4]', 250, None,
     'nothing at these temperatures; cold water on the hot dome is the risk (shock)'),
    ('pc_dome', 'M-D01 alternative: machined polycarbonate dome (first architecture; withdrawn by brief 10.5)',
     'PC 115-125 C continuous dry, heat deflection 137-142 C [R1/K09]', 120, 137,
     'softens and sags at the flange on the hot rim ring and in the hot layer on its outside; crazes with oil'),
    ('ring', 'M-D02 seat ring + M-D05 top ring, 6061-T6 clear anodised', '6061-T6: over-ages slowly above about 175 C; after 100 h at 205 C its yield is still over twice the 57 MPa lift stress (rec.)', 205, 260,
     'nothing structural in prototype hours; anodising crazes (cosmetic)'),
    ('s1', 'S1 pan silicone, 2 mm sheet (RS PRO class), at the pan contact', 'silicone sheet 230 C maximum [R2]; 250 C intermittent (one maker)', 230, 250,
     'hardens, darkens and cracks along the pan contact line; smells'),
    ('rtv_bond', 'RTV108 bond of S1 to the ring', '204 C continuous, 260 C short [R2]', 204, 260, 'bond weakens; S1 lifts at the outer edge'),
    ('s2_s3', 'S2 seat gasket and S3 edge tube (silicone)', 'tube rated 200 C or more (UNCONFIRMED listing) [LG]', 200, 230,
     'takes a compression set: the glass loses its hold-down'),
    ('hub', 'M-H01 hub, M-H02 nut, 6061 black anodised (fresh-air side)', 'aluminium (structure no limit here); black dye fades above about 200 C (rec.)', 250, None, 'colour only (cosmetic)'),
    ('g1g2', 'G1, G2, G6 silicone gaskets and band at the hole', 'silicone sheet 230 C (BP-08), 0.8 mm sheet rating UNCONFIRMED', 200, 230, 'compression set'),
    ('nozzle', 'M-C02 nozzle ring: PEEK (r2 first choice; JLCCNC offers no PEEK, brief 10.8)', 'PEEK 250 C continuous, glass transition 143 C [LG] (rec.)', 250, None,
     'nothing; but it cannot be ordered at JLCCNC'),
    ('nozzle_brass', 'M-C02 nozzle ring: machined brass (proposed for gas; JLCCNC brass UNCONFIRMED)', 'brass: no limit here; softer than glass, so its ribs cannot scratch it (rec.)', 300, None,
     'nothing'),
    ('nozzle_pom', 'M-C02 nozzle ring: acetal POM-C (second choice)', 'POM 100-110 C continuous, 140 C for minutes, melts about 165 C [LG] (rec.)', 105, 140,
     'ribs creep, the 2.0 mm nozzle closes; melts on a high flame'),
    ('cap', 'M-C01 cap with chimney, 6061 black anodised', 'aluminium (structure no limit here); black dye fades above about 200 C', 250, None, 'colour only (cosmetic)'),
    ('frame', 'M-C04 filter frame, 6061', 'aluminium', 250, None, 'nothing'),
    ('media', 'BP-05 pleat media, charged polypropylene (Amazon route)', 'charge stable under 70 C, drains 90-110 C; PP melts 160-165 C [R5]', 70, 110,
     'loses its charge (filtering falls to about half) from 90 C; melts and shrinks out of the frame near 160 C'),
    ('media_glass', 'BP-05 pleat media, glass-fibre F7-F8, 300 C grade (RT-HGF07/08 class)', '300 C continuous, 350 C peak (maker listing) [R5]', 300, 350,
     'nothing; its binder is the limit'),
    ('sealant', 'BP-20 pack edge sealant DOWSIL 748', '149 C (one distributor; R5 safe figure) / 177 C (Dow); 204 C short [R5]', 149, 204,
     'hardens and lets go of the pleat ends: air bypasses the pack'),
    ('carbon', 'BP-06 carbon honeycomb 20 mm', 'mineral-bonded: 300-400 C (binder UNCONFIRMED) [R5]; keep a greasy bed under 120 C (K06, low confidence)', 120, 300,
     'holds no smell above about 125 C and gives back what it held; grease-loaded carbon can smoulder at 200-300 C'),
    ('magnets', 'BP-11 magnets N42SH in the chimney rim', '150 C [R2]', 150, None,
     'lose field for good (a few % per excursion); the Hall switch then reads "no cartridge" and holds the fan off'),
    ('retainer_compound', 'BP-49 retaining compound (Loctite 648 class) on pins and magnets', '180 C [LG]', 180, None, 'lets go (the pins are trapped anyway)'),
    ('dish', 'M-K01 basket dish (6061) and the oil in it', 'aluminium; cooking oils smoke at 190-230 C, flash at about 300 C (rec.)', 190, 300,
     'oil in the dish smokes at the high flame (the 40-mesh sleeve is the flame trap)'),
    ('pads_cords', 'S4 pads, S5 cord, G7 band, G8 carbon wrap (silicone)', 'silicone 200 C or more [LG]', 200, 230, 'compression set'),
    ('drum', 'M-F01 lower drum and collector, MJF PA12', 'PA12: about 100-110 C long-term, 150 C for minutes, melts 187 C [R1]', 110, 150,
     'creeps and softens (seam lip, hooks and screw bosses under load); melts above 187 C'),
    ('drum_top', 'M-T01 drum top and neck, MJF PA12 (one part)', 'as PA12 above [R1]', 110, 150, 'creeps where the whole lower lid hangs from it'),
    ('wheel', 'M-FW02 printed fan wheel, MJF PA12, 5,000-7,000 rpm', 'as PA12 above [R1]', 110, 150,
     'creeps under spin load: the wheel goes out of balance and the blades open; melts above 187 C'),
    ('blower', 'BP-01 bought blower CBM-7530BF (Module B; withdrawn by brief 10.2, for comparison)', '-10 to +70 C (all blowers found, R2, R5)', 70, 85,
     'bearing grease life halves every 10-15 K (R5: 200-1,400 h at 125 C); its hub electronics are not rated there at all'),
    ('motor', 'Motor FlyFishRC Flash 2004 (magnets N52SH)', 'magnets 150 C [R6]; bearing grease and winding grade UNCONFIRMED', 150, None,
     'magnets lose strength for good (the fan gets weaker); bearing grease bleeds and dries'),
    ('hat', 'M-E02 fan board on the hat: WAGO 2060 and PicoBlade 105 C, ICs 125 C ambient [R8, brief 10.7]', 'connectors 105 C; ICs 125 C ambient, 150 C junction',
     105, 125, 'connector housings soften first; then the ICs go out of their rating (shutdown, drift)'),
    ('thermostat', 'Fire thermostat on the hat, 130 C normally closed (KSD9700 class, plastic body)', 'opens at 130 C by design; plastic body rating UNCONFIRMED', 130, None,
     'it opens and stops the fan (that is its job); a plastic body near 200 C deforms'),
    ('hall', 'M-E03 Hall board on the deck (TMAG5231 125 C, JST connector 85 C) [hall DESIGN]', 'connector 85 C; switch 125 C', 85, 125,
     'the connector housing first, then the Hall switch out of its rating'),
    ('probe_exh', 'Exhaust and intake probes, 100 k glass bead, PTFE leads', '-40 to +200 C (listing) [R2]', 200, 260, 'nothing on a medium flame'),
    ('cables_drum', 'Ready-made JST SH (Qwiic) cables in the drum and neck', 'PVC insulation, about 80 C (rec., UNCONFIRMED)', 80, 105,
     'insulation softens and can short'),
    ('head_shell', 'M-G01 head shell, top ring, button cap, MJF PA12', 'as PA12 above [R1]', 110, 150, 'creeps at the screw bosses; softens on a high flame'),
    ('light_ring', 'Light ring, frosted polycarbonate arcs', 'PC 115-125 C continuous [R1, R8]', 120, 137, 'softens and yellows'),
    ('head_board', 'M-E01 head board (charger, LED driver, accelerometer, JST, USB-C 85 C; ESP32-C3 105 C) [R8]', '85 C parts; ESP32-C3 105 C',
     85, 105, 'the 85 C parts go out of their rating (they survive storage to about 125-150 C, rec.)'),
    ('cell', 'Battery pack USE-104060 (55 C) or Jauch LP103450 (60 C) [R7]', 'discharge to 55 / 60 C; charge 0-45 C (firmware 5-43 C)', 60, None,
     'ages fast over 60 C; a charged pouch cell can start to heat itself at about 80-120 C (rec.): the real danger'),
    ('underside_foil', 'BP-31 aluminium foil tape under the head and in the neck', 'acrylic adhesive about 120 C (rec.); silicone-adhesive tape 260 C', 120, 150,
     'adhesive lets go; the bright face no longer shields'),
]


def sec_parts(rim_res, mh, head_states):
    rows, flags, J['parts'] = [], [], {}
    cols = ('IND-M', 'GM-M', 'GH-M', 'GM-High')
    temps = {}
    for key in cols:
        envk = 'GM-M' if key == 'GM-High' else key
        rim = rim_res['GM-H' if key == 'GM-High' else key]['c']
        mhk = {'IND-M': 'IND-M', 'GM-M': 'GM-M', 'GH-M': 'GH-M', 'GM-High': 'GM-High@2A'}[key]
        if key == 'GM-High':
            e0 = dict(ENV['GM-M'])
            hr = FAN_RES[('M', False, 3.7)]
            e0.update(intake=hr['intake'], intake_max=hr['intake'] + (ENV['GM-H']['intake_max'] - ENV['GM-H']['intake']),
                      exhaust=hr['t_gas'], pocket=hr['pocket'], sp='High', glass_max=ENV['GM-H']['glass_max'])
            ENV['_GMHC'] = e0
            temps[key] = part_temps('_GMHC', rim, mh[mhk], head_states[key])
        else:
            temps[key] = part_temps(envk, rim, mh[mhk], head_states[key])
    for code, name, basis, cont, short, fails in PARTS:
        base = code.replace('_pom', '').replace('_glass', '')
        base = {'nozzle_pom': 'nozzle', 'nozzle_brass': 'nozzle', 'media_glass': 'media'}.get(code, base)
        tv = [temps[k][base] for k in cols]
        m_gm = cont - tv[1]
        m_gh = cont - tv[2]
        def status(x):
            if x <= cont:
                return 'OK'
            if short is not None and x <= short:
                return 'over its continuous rating (minutes only)'
            return 'FAILS'
        sm, sh = status(tv[1]), status(tv[2])
        if sm == 'OK' and sh == 'OK':
            verdict = 'survives both flames'
        else:
            verdict = f'medium: {sm}; high: {sh}'
        if tv[0] > cont:
            verdict += '; over its rating on induction too'
        rows.append((name, *(f0(x) for x in tv), basis, f'{m_gm:+.0f}', f'{m_gh:+.0f}', verdict, fails))
        J['parts'][code] = dict(T=[round(x, 1) for x in tv], cont=cont, short=short, verdict=verdict)
        if sm != 'OK':
            flags.append(code)
    md_table('parts', ['Part', 'Induction (C)', 'Gas medium (C)', 'Gas high (C)', 'Gas medium, fan at High (C)', 'Rating',
                       'Margin, medium (K)', 'Margin, high (K)', 'Verdict', 'What goes first, and how'], rows,
             'G4. Every part of P1 against its rating (fan at Medium unless stated; still air; est.)')
    J['parts_failing'] = flags
    return temps, flags


def head_states():
    """Steady head of P1 r2 as designed in the four columns of the part table (fan running, no cell stop)."""
    cfg = BASE_CFG
    out_ = {}
    for key, st in (('IND-M', state('ind')), ('GM-M', state('runM', 'M')), ('GH-M', state('runM', 'H')), ('GM-High', state('run', 'M'))):
        n, tt, ss = steady(cfg, st)
        out_[key] = dict(N=n, T=tt, S=ss)
    return out_


FAN_RES = {}


# =====================================================================================================================
# G5. THE CHANGES THAT MAKE EACH FAILING PART SURVIVE (cost for the 2-piece prototype order, est.; mass per lid)
# =====================================================================================================================
FIXES = [
    ('Dome', 'polycarbonate fails at a medium flame (its flange sits on a 159-185 C ring)',
     'Tempered glass dome from a pan-lid factory (already the brief 10.5 choice; R4, P1_glass_dome_RFQ.md). A bought stainless pan lid with a 92 mm hole cut by a shop is a cheap opaque stand-in for heat tests only',
     'no change against the r2 plan (glass quoted separately); stand-in lid about $15-30 + $20-40 hole', '+254 g against polycarbonate (529 against 275 g)', 'none'),
    ('S1 pan silicone', 'at its 230 C rating on a medium flame, over it on a high flame (pan contact 250 C)',
     'Keep the RS PRO 230 C sheet as a consumable for gas tests (replace when it hardens; one sheet makes six rings) and buy one 260 C-class sheet to try (UNCONFIRMED listing)',
     '$20-40 for a 260 C sheet', '0', 'same cutting; S1 is re-glued with the RTV below'),
    ('RTV bond of S1', 'over its 204 C rating on a high flame', 'A 260 C silicone (DOWSIL 736 or Momentive RTV106 class, acetoxy: cure 48 h and bake 2 h at 150 C before use)',
     '$15-25', '0', 'same'),
    ('Nozzle ring', 'acetal fails at a medium flame (about 160 C); PEEK cannot be had at JLCCNC (brief 10.8)',
     'Machined brass ring, same drawing: brass is softer than glass (its ribs cannot scratch the tempered dome) and has no limit here. Acetal stays the induction ring. UNCONFIRMED: brass at JLCCNC (check the material list); fall-back Bakelite (phenolic, about 150 C: marginal)',
     '$30-80 for two (est.)', '+39 g (about 46 g against 7 g; the six pads carry 0.4 N more)', 'same'),
    ('Pleat media', 'charged polypropylene loses its charge on induction already and melts on gas',
     'Glass-fibre F7-F8 of the 300 C grade (RT Air Filtech RT-HGF07 or -08, sample request of R5 section 6.3): one cartridge for both hobs', 'samples free to about $50',
     '0', 'fold once firmly on the press; gloves and mask when cutting'),
    ('Pack edge sealant', 'DOWSIL 748 over its safe 149 C at a medium flame (174 C)',
     'The same 260 C silicone as the S1 bond, cured and baked before the pack goes near the boards (no food listing is needed: food cooked under P1 is not eaten, ruling 8.12)',
     '$0 (same tube)', '0', 'same; one more day of curing'),
    ('Carbon', 'holds almost no smell above 125 C; a greasy bed must not reach 200-300 C',
     'No material fix (physics, R5 4.2). Keep the gas at the carbon at or below about 125 C by the firmware, ask KLC to confirm a mineral binder, and fit a fresh block after every gas session with heavy frying',
     '$0 (one spare block per gas session, about $8)', '0', 'none'),
    ('Chimney magnets', 'N42SH over 150 C at a medium flame (166 C)',
     'Samarium-cobalt discs Sm2Co17 about 3 x 1.5 mm (300-350 C; about 80 % of the field of N42SH; UNCONFIRMED listing), or keep N42SH and the firmware exhaust stop below 130 C',
     '$10-30 for ten', '0', 'same press-in with the 180 C compound'),
    ('Drum, drum top with neck, printed wheel (PA12)', 'gas at 150-166 C against 110 C long-term, 150 C for minutes; melt at 187 C on a high flame',
     'Option A (first order): keep PA12 and hold the gas at the fan under 110 C by the firmware (that needs the visor intake and High; otherwise P1 stops). Option B (brief 10.6 reserve): drum top, lower drum and wheel machined in 6061 (wheel as an open wheel with a separate shroud ring)',
     'A: $0. B: about $250-600 for one set (drum top $80-200, lower drum $120-300, wheel $50-120; est.)', 'B: about +90 to +140 g', 'B: same screws into tapped aluminium; wheel balanced again'),
    ('Motor (N52SH magnets)', 'magnets at 171-177 C on a medium flame (150 C rating)',
     'No flat motor with 180 C magnets fits (R6). Keep the gas at the fan at or under about 125-130 C: visor intake and High, and the firmware stop; the hat thermostat (130 C) is the magnets\' backup',
     '$0', '0', 'none'),
    ('Fan board on the hat (M-E02)', 'hat at 180-186 C on a medium flame against 105 C connectors and 125 C parts',
     'P1 as designed cannot run it on a medium flame in this worst case: the hat rule stops the fan within minutes (section 4). Option FB: the power stage back on the head board\'s top face under a black anodised aluminium top cap that radiates to the room (the layout of brief 10.2 / 10.3); it then runs at the top cap\'s temperature (section 3)',
     'FB: aluminium top cap about $20-40 for two; one board fewer (about -$30); the head board grows by the power stage', 'FB: about +10 g', 'FB: simpler (one board, no fan-board cable)'),
    ('Fire thermostat', 'plastic body in a 180-280 C soak', 'Metal-can KSD9700 at 130 C (the same series in a metal body)', '$5-10 for five', '0', 'same'),
    ('Hall board connector and the drum cables', '85 C connector and PVC cables at 160-166 C',
     'Molex PicoBlade (105 C) on the Hall board and silicone- or PTFE-insulated ready-made leads (UNCONFIRMED listing); on a medium flame still over 105 C: induction, the visor at High, or the stop',
     '$10-20', '0', 'same plugs'),
    ('Head shell, top ring, light ring', 'shell near the pocket air (about 118-124 C settled on a medium flame); light ring PC 120 C',
     'Metal spacers under the loaded screws (brief 10.5 item 4), black finish kept (it radiates to the room); light ring in white MJF PA12 or PC kept with the visor at High',
     '$2-5', '+2 g', 'same'),
    ('Head board and cell', 'head interior over 60 C within minutes on a medium flame', 'Section 3: insulated pocket, phase-change pack, shields; the firmware rules of section 4; bench mode (no live cell) for the first gas tests',
     'section 3', 'section 3', 'section 3'),
    ('Visor intake (d2b) as a clip-on test part', 'not a fix for one part: it lowers the air the lid breathes on a medium flame from 131 to 90 C at Medium, 70 C at 6 L/s (about 81 C at High held at 2 A)',
     'Twin-skin aluminium disc r 85-125 (250 mm across), intake on its top face r 105-125, 23.5 mm chimney gap, drum foot closed; held by 3 to 6 ribs (brief 10.6 reserve)',
     'about $60-150 (two laser-cut 1.0 mm 5052 skins, spacers and ribs; est.)', '+80 to +100 g', 'one more part to clip on; a foot ring closes the shadow gap'),
]


def sec_fixes():
    rows = [(a, b, c, d, e, f) for a, b, c, d, e, f in FIXES]
    md_table('fixes', ['Part', 'Why it fails on gas', 'The change', 'Cost (2-piece order, est.)', 'Mass per lid', 'Assembly effort'], rows,
             'G5. What makes each failing part survive (estimates; prices before shipping)')


# =====================================================================================================================
# G7. THE FIRMWARE'S TEMPERATURE RULES ON GAS
# =====================================================================================================================
TAU_LID = (2.0, 3.0, 5.0)      # min: the gas at the fan rising after the flame is lit (pan, dome, basket warming; est.)
TAU_HAT = (1.2, 1.6, 2.1)      # min: hat and fan board following the gas (electronics.md B6: 1.2-2.1 min, 97 s central)


def time_to(limit, t_inf, tau_g, tau_h, lag=0.0, t0=25.0, dt=0.01, t_max=60.0):
    """Minutes until a first-order follower (tau_h) of a first-order rising gas (tau_g, to t_inf) reaches `limit`.
    lag: steady offset of the follower above the gas (K)."""
    t, g, h = 0.0, t0, t0
    if t_inf + lag < limit:
        return None
    while t < t_max:
        g = t0 + (t_inf - t0) * (1 - math.exp(-t / tau_g))
        h += dt * (g + lag - h) / tau_h
        t += dt
        if h >= limit:
            return t
    return None


def sec_firmware(mh):
    rows = []
    gm = FAN_RES[('M', False, 3.7)]
    lag_hat = mh['GM-High@2A']['hat'] - mh['GM-High@2A']['t_gas']
    for lab, t_inf in (('medium flame, V2 exterior, High at 2 A', gm['t_gas']),
                       ('medium flame, visor intake, High at 2 A', FAN_RES[('M', True, 3.7)]['t_gas']),
                       ('high flame, V2 exterior, High at 2 A', FAN_RES[('H', False, 3.7)]['t_gas'])):
        cells = []
        for lim, lag, tau_h in ((100.0, 0.0, 0.3), (110.0, 0.0, 0.3), (105.0, lag_hat, None), (115.0, lag_hat, None)):
            vals = []
            for k in range(3):
                vals.append(time_to(lim, t_inf, TAU_LID[k], TAU_HAT[k] if tau_h is None else tau_h, lag))
            vals = [v for v in vals if v is not None]
            cells.append('never' if not vals else f'{min(vals):.1f}-{max(vals):.1f}')
        rows.append((lab, f0(t_inf), f0(t_inf + lag_hat), *cells))
    md_table('fw_times', ['Hob and intake', 'Gas at the fan, settled (C)', 'Hat, settled (C)', 'Exhaust reaches 100 C (min)',
                          'Exhaust reaches 110 C (min)', 'Hat reaches 105 C (min)', 'Hat reaches 115 C (min)'], rows,
             'G7. How soon the rules act after a gas flame is lit (fan at High; est.)')
    J['fw_lag_hat'] = lag_hat
    # the rules, with what each protects and its margin to that part's rating
    ind_int_max = max(ENV['IND-L']['intake'], ENV['IND-M']['intake_max'] or 0.0)
    rules = [
        ('Gas detected', 'intake probe 55 C or more for 20 s', 'switch to gas mode: fan to High (the coolest air round the head), ring amber',
         f'induction never reaches it (warmest intake {ind_int_max:.0f} C)', 'every part: High gives the coolest pocket and exhaust on gas'),
        ('Exhaust step-up', 'exhaust 100 C or more', 'High (if not already), amber', 'induction exhaust 60-77 C (89 C on a 260 C pan at Low)', 'PA12 drum and wheel (110 C long-term)'),
        ('Exhaust stop', 'exhaust 110 C for 60 s, or 125 C at once', 'fan off, ring red ("lift the lid off the flame"), latched until a press',
         'PA12 110 C long-term / 150 C for minutes; motor magnets 150 C less 15-25 K of motor rise; carbon 125 C', 'drum, wheel, motor, carbon'),
        ('Hat step-up', 'hat sensor 100 C or more', 'High, amber', '', 'fan board'),
        ('Hat stop', 'hat 105 C for 30 s, or 110 C at once', 'fan off, red, latched', 'connectors 105 C, ICs 125 C ambient; magnets about 9 K under the hat',
         'fan board, motor magnets'),
        ('Fire backup (hardware)', 'thermostat on the hat opens at 130 C', 'fan supply cut', '25 K over the connectors\' rating: a backup, not the rule', 'everything'),
        ('Intake stop', 'intake 120 C or more', 'fan off, red, latched', 'kept from brief 10.5 as a backup', '-'),
        ('Cell, gas mode (60 C pack)', 'cell 45 C: amber flashing and the buzzer; 50 C: red flashing; 58 C: fan off, red steady',
         'lift the lid off the flame: the cell keeps warming after the stop', 'stop 2 K under the 60 C rating (Jauch); USE pack 40 / 45 / 53 C', 'cell'),
        ('Cell, induction', 'as r2: step Low up to Medium at the pack setting (55 / 50 C); stop at 60 / 55 C', 'unchanged', 'R7, brief 10.7', 'cell'),
        ('Head board', 'board sensor 80 C: red; 85 C: fan off, ring to a slow red blink', 'protects the 85 C parts (charger, LED driver, accelerometer)',
         'ESP32-C3 105 C keeps logging', 'head board'),
        ('Charging', 'only with the cell at 5-43 C and the intake under 40 C', '"waiting to charge" otherwise', 'unchanged window; the intake condition is new', 'cell'),
        ('Restart after a gas stop', 'only after a press, with the intake under 50 C and the cell under 45 C', 'no automatic restart', 'a hot soak must not be blown through the board', 'fan board'),
    ]
    md_table('fw_rules', ['Rule', 'Trigger', 'Action', 'Margin and basis', 'Protects'], rules, 'G7. The firmware temperature rules for gas (first values; the bench and gas tests adjust them)')
    return rows


# =====================================================================================================================
# OUTPUT
# =====================================================================================================================
def fill_report():
    """Replace every <!-- T:name --> ... <!-- /T:name --> block of the report by the table of that name."""
    if not os.path.exists(REPORT):
        return 0
    txt = open(REPORT).read()
    n = 0
    for name, tab in TABLES.items():
        pat = re.compile(r'(<!-- T:%s -->)(.*?)(<!-- /T:%s -->)' % (re.escape(name), re.escape(name)), re.S)
        if pat.search(txt):
            txt = pat.sub(lambda m_: m_.group(1) + '\n' + tab + '\n' + m_.group(3), txt)
            n += 1
    open(REPORT, 'w').write(txt)
    return n


def write_json():
    J['checks'] = [dict(name=a, value=(round(b, 3) if isinstance(b, float) else b), requirement=c, ok=d) for a, b, c, d in CHECKS]
    J['note'] = 'Every number is an estimate (models and the axisymmetric still-air CFD); nothing is measured.'
    J['head_transfer_points'] = {k: dict(h={f: round(v, 2) for f, v in p['h'].items()}, T_ref={f: round(v, 1) for f, v in p['Tref'].items()},
                                         src=p['src']) for k, p in HD_POINTS.items()}

    def clean(o):
        if isinstance(o, dict):
            return {str(k): clean(v) for k, v in o.items()}
        if isinstance(o, (list, tuple)):
            return [clean(v) for v in o]
        if isinstance(o, float):
            return round(o, 3)
        return o
    json.dump(clean(J), open(OUT_JSON, 'w'), indent=1)

if __name__ == '__main__':
    sec_env()
    RIM_RES = sec_rim()
    fr, MH = sec_fan()
    FAN_RES.update(fr)
    sec_verify()
    INTC = sec_interior_compare()
    sec_hd()
    sec_cfd_checks()
    sec_model_checks()
    sec_ind_check()
    HS = head_states()
    TEMPS, FLAGS = sec_parts(RIM_RES, MH, HS)
    bres = sec_battery()
    sec_battery_stop(bres)
    sec_paths()
    sec_firmware(MH)
    sec_p1_timeline()
    sec_battery_sens()
    sec_thermometer()
    sec_bench()
    fig_cell()
    sec_fixes()
    write_json()
    n = fill_report()
    n_ok = sum(1 for c in CHECKS if c[3])
    print(f'\nP1_gas_thermal: {n_ok} of {len(CHECKS)} checks pass; {n} report tables filled; '
          f'head-transfer points from the CFD: {sorted(HD_POINTS)}')
    for a, b, c, d in CHECKS:
        if not d or not QUIET:
            print(f'  [{"ok" if d else "FAIL"}] {a}: {b if not isinstance(b, float) else round(b, 3)} ({c})')
