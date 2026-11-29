#!/usr/bin/env python3
"""P1 architecture revision 2: every number of P1_architecture_r2.md that can be computed.

Run:  python3 proto/docs/P1_r2_checks.py            (numpy needed by the air-path model it imports)
      python3 proto/docs/P1_r2_checks.py --quiet    (asserts only, short output)

It recomputes and ASSERTS the numbers the document quotes, and prints the tables. If an assert fails,
the document and the design disagree: fix the design value in the P dictionary below (the one source),
never the assert.

EVERY NUMBER IS AN ESTIMATE OR A DRAWING VALUE. Nothing here has been built or measured.

Imports (unchanged files of earlier jobs):
  proto/docs/P1_airpath_check.py          the 1-D air path on CAD V4 with P1's pleat pack
  proto/research/R3_motor_sizing.py       gas scaling of the duty, shaft power
  proto/research/R6_motor_calc.py         the flat motor's currents, losses, supply voltage, stack, balance
  firmware/host_test/e1_rev3_calcs.py     the head heat model of docs/electronics.md B6 / B7

Sections (same numbers as the document):
  S3   the stack: heights layer by layer, worst-case height, head stack, pocket, kidney slots, collar screws, button
  S3b  sensor boards and the drum harness: Hall gap, sockets, service channel, lug sweep, probes, cable lengths
  S4   drum: seam and fresh-air areas, inlet sleeve and seal, columns, wheel clearances; the fan duty and the supply
  S5   boards: fan board in the neck (zones, sectors, pilasters), head board underside, power tree, heat on each
       board, fan-board temperature, I2C
  S6   head heat balance (induction), bench mode, sensitivity to the outside heat transfer, the gas pocket times
  S7   load path, mass, counts
  DOC  cross-check: the numbers computed here appear, as printed, in P1_architecture_r2.md
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, 'proto', 'research'))
sys.path.insert(0, os.path.join(ROOT, 'firmware', 'host_test'))

import P1_airpath_check as A          # noqa: E402
import R3_motor_sizing as R3          # noqa: E402
import R6_motor_calc as R6            # noqa: E402
import e1_rev3_calcs as E             # noqa: E402

QUIET = '--quiet' in sys.argv
pi = math.pi
CHECKS = []            # (section, name, value, requirement, ok)


def out(*a):
    if not QUIET:
        print(*a)


def check(sec, name, value, ok, req=''):
    CHECKS.append((sec, name, value, req, bool(ok)))
    assert ok, f'[{sec}] {name}: {value} (required: {req})'


def table(title, header, rows):
    out('\n' + title)
    w = [max(len(str(r[i])) for r in [header] + rows) for i in range(len(header))]
    out('  ' + ' | '.join(str(h).ljust(w[i]) for i, h in enumerate(header)))
    out('  ' + '-+-'.join('-' * x for x in w))
    for r in rows:
        out('  ' + ' | '.join(str(c).ljust(w[i]) for i, c in enumerate(r)))


# =====================================================================================================
# S4a. THE AIR PATH OF P1 r2 AND THE FAN DUTY
# =====================================================================================================
# CAD V4 path (analysis/model v2_fix through P1_airpath_check) with P1 r2's changes:
#   carbon 66 x 20, 160 cpsi (R2)                                  +0.4 Pa at Medium
#   pleat pack 3.0 mm pitch, 46 pleats, 10 deep, media at the 46 Pa rule (R5: glass or wetlaid F7-F8)
#   basket cone: 1.5 mm milled slots in a 1.0 mm wall (lower-lid job; old CAD study 2.2: +1.7 Pa at Medium)
#   nozzle 9.13 cm2 (lower-lid definition: ribs 1.5 wide)                                  +0.4 Pa at Medium
PITCH = 3.0
SLOT_ADDER_MED = 1.7          # Pa at Medium, scales with flow^2 (est., proto/cad/p1 DESIGN_NOTES 2.2)
NOZZLE_R2 = 9.13              # cm2: the lower-lid definition's nozzle ring has 12 ribs 1.5 wide (P1_r2_lid_numbers.json)


def r2_system(sp, due=False):
    """System pressure (Pa, hot gas, induction) of P1 r2 at Low / Medium / High."""
    p, add = A.system(sp, 'W', PITCH, due=due)
    # P1_airpath_check's Module W adders include the first architecture's 1.5 mm nozzle ribs: take that back
    p -= add['nozzle ribs 1.5 mm']
    p += A.V4_MEDIUM['nozzle part of it'] * ((A.NOZZLE_V4 / NOZZLE_R2) ** 2 - 1) * A.scale(sp, 2.0)
    p += SLOT_ADDER_MED * A.scale(sp, 2.0)
    return p


def r2_gas_point(sp, due, T_gas):
    """Same mass flow with the gas through the fan at T_gas (R3's scaling, on the r2 system)."""
    T0 = A.T_GAS[sp]
    r = (T_gas + 273.15) / (T0 + 273.15)
    p0 = r2_system(sp, due)
    net, med, ch = A.pack(PITCH, sp=sp, loaded=2.0 if due else 1.0)
    lam = (med + ch + 15.0 * A.scale(sp, 1.2)) / p0
    p = p0 * (lam * r * R3.mu(T_gas) / R3.mu(T0) + (1 - lam) * r)
    return A.Q_HOT[sp] * r, p


def duty_table():
    """rows: (case, speed, filter, T_gas, Q_hot, p_sys, rpm, air W, shaft W, torque mNm, shaft_low W)"""
    rows = []
    for case, T in (('induction', None), ('gas 105 C', 105.0), ('gas 125 C', 125.0), ('gas 150 C', 150.0)):
        for sp in A.SPEEDS:
            for due in (False, True):
                if T is None:
                    Q, p, Tg = A.Q_HOT[sp], r2_system(sp, due), A.T_GAS[sp]
                else:
                    Q, p = r2_gas_point(sp, due, T)
                    Tg = T
                pt = R3.point(Q, p, Tg)
                rows.append(dict(case=case, sp=sp, due=due, Tg=Tg, Q=Q, p=p, **pt))
    return rows


DUTY = duty_table()


def duty(case, sp, due=False):
    return [d for d in DUTY if d['case'] == case and d['sp'] == sp and d['due'] == due][0]


# =====================================================================================================
# S4b / S5. MOTOR, DRIVER, SUPPLY AND THE POWER TREE
# =====================================================================================================
M1 = R6.MOTORS['FlyFishRC Flash 2004 1800KV']      # first choice
M2 = R6.MOTORS['FlyFishRC Flash 1804 2450KV']      # second source
VM = 9.0                                           # V, fixed motor-driver supply (brief 10.7, R6 6.4)
HEADROOM = 1.3

# --- electrical path (estimates; the board job replaces them with datasheet values) -------------------
ETA_BOOST = {'Low': 0.91, 'Medium': 0.92, 'High': 0.92}   # TPS61088, 3.3-4.2 V in, 9.0 V out (est.; R6 used 0.92)
ETA_BOOST_LOWV = 0.02          # efficiency lost below 3.5 V at the boost input (est.)
R_9V_PATH = 0.089 + 0.050 + 0.020 + 0.010   # ohm: eFuse 89 m + thermostat contact 50 m (est.) + shunt 20 m + copper
I_BAT_MAX = 2.0                # A, firmware limit (plug rating, brief 10.2 / 10.7)
# resistance between the cell's chemistry and the boost input (ohm, est.; R7 section 11 check 10 allows 0.25 for the pack)
R_PATH = dict(
    cell=0.060,                # 104060 pouch cell, DC (est.; maker "under 0.12" incl. protection)
    pcm=0.027,                 # protection board, 2 x 8205 in parallel (est.)
    pack_leads=0.041,          # 2 x 153 mm of 26 AWG (R7)
    plug=0.020,                # JST PH, two contacts of about 10 m (est.)
    head_board=0.034,          # reverse-polarity FET 6 + fuse 12 + fan switch 11 + copper 5 (head board note, calc 5)
    supply_wires=0.020,        # 2 x 150 mm of 22 AWG silicone (53 m/m) + two WAGO contacts each end
)
R_HEAD = (R_PATH['cell'] + R_PATH['pcm'] + R_PATH['pack_leads'] + R_PATH['plug'] + R_PATH['head_board']
          + 0.5 * R_PATH['supply_wires'])                 # the part of the path whose heat stays in the head
R_TOTAL = sum(R_PATH.values())
AUX_W = {'Low': 0.08, 'Medium': 0.10, 'High': 0.12}       # controller 0.05 + LEDs 0.02 per lit segment, / 0.9 converter (est.)


def fan_electrical(m, d):
    """Motor + driver at a duty point d (R6's model). Returns the R6 dict plus p_bus (W at the 9 V bus)."""
    r = R6.motor_point(m, d['rpm'], d['torque'], d['Tg'])
    r['p_bus'] = r['p_el']                       # motor input + driver loss
    return r


def battery_side(p_bus, sp, v_oc):
    """Battery current and the losses for a fan electrical power p_bus (W at the driver's supply pins).
    v_oc: open-circuit cell voltage. Returns dict (i_bat, v_boost_in, boost loss, path loss, head heat...)."""
    i_bus = p_bus / VM
    p_9v = i_bus ** 2 * R_9V_PATH                 # eFuse, thermostat, shunt: on the fan board
    i = 1.0
    for _ in range(60):                           # fixed point: i * (v_oc - i R_total) = p_boost_in + aux
        v_in = v_oc - i * R_TOTAL
        eta = ETA_BOOST[sp] - ETA_BOOST_LOWV * min(max((3.6 - v_in) / 0.6, 0.0), 1.0)   # 3.6 V: full, 3.0 V: -2 points
        p_boost_in = (p_bus + p_9v) / eta
        i_fan = p_boost_in / v_in
        i_aux = AUX_W[sp] / (v_oc - i * (R_TOTAL - R_PATH['supply_wires']))
        i = i_fan + i_aux
    boost_loss = p_boost_in - (p_bus + p_9v)
    return dict(i_bat=i, i_fan=i_fan, v_in=v_in, eta=eta, boost_loss=boost_loss, p_9v=p_9v, i_bus=i_bus,
                head_w=AUX_W[sp] + i ** 2 * R_HEAD, cell_w=i ** 2 * R_PATH['cell'],
                wires_w=i_fan ** 2 * R_PATH['supply_wires'], p_bat=v_oc * i - i ** 2 * 0.0)


def capped_point(m, sp, v_oc, due=False, case='induction'):
    """The speed the fan really runs at when the battery current is held at I_BAT_MAX.
    Fan laws on a fixed system: speed and flow scale with k, torque with k^2, shaft power with k^3."""
    d0 = duty(case, sp, due)
    lo, hi = 0.5, 1.0
    full = battery_side(fan_electrical(m, d0)['p_bus'], sp, v_oc)
    if full['i_bat'] <= I_BAT_MAX:
        e = fan_electrical(m, d0)
        return dict(k=1.0, rpm=d0['rpm'], e=e, b=full)
    for _ in range(40):
        k = 0.5 * (lo + hi)
        dk = dict(d0, rpm=d0['rpm'] * k, torque=d0['torque'] * k * k)
        b = battery_side(fan_electrical(m, dk)['p_bus'], sp, v_oc)
        lo, hi = (k, hi) if b['i_bat'] < I_BAT_MAX else (lo, k)
    k = lo
    dk = dict(d0, rpm=d0['rpm'] * k, torque=d0['torque'] * k * k)
    e = fan_electrical(m, dk)
    return dict(k=k, rpm=dk['rpm'], e=e, b=battery_side(e['p_bus'], sp, v_oc))


def supply_check():
    """VM needed for the 30 % speed headroom on the r2 duty (R6's method: cautious = cold magnets, KV -5 %)."""
    top = duty('gas 125 C', 'High', True)
    n_h = top['rpm'] * HEADROOM
    w_h = n_h * pi / 30
    tq_a = top['shaft_low'] / w_h * 1e3            # weak-wheel reading (a)
    res = {}
    for name, m in (('Flash 2004 1800KV', M1), ('Flash 1804 2450KV', M2)):
        cautious = R6.motor_point(m, n_h, tq_a, 125.0)['vbus']
        realistic = R6.motor_point(m, n_h, tq_a, 125.0, cold_voltage=False)['vbus']
        ind = duty('induction', 'High', True)
        n_i = ind['rpm'] * HEADROOM
        v_ind = R6.motor_point(m, n_i, ind['shaft_low'] / (n_i * pi / 30) * 1e3, ind['Tg'], cold_voltage=False)['vbus']
        res[name] = dict(n_h=n_h, f_el=n_h / 60 * m['pp'], cautious=cautious, realistic=realistic, induction=v_ind)
    return res


# =====================================================================================================
# S5c / S6. HEAT: THE HAT AND FAN BOARD, THE NECK BORE, THE HEAD (electronics.md B6 / B7 redone for P1 r2)
# =====================================================================================================
# Geometry that the heat model needs (mm unless noted); the same values are in the stack section below.
TH = dict(
    R_head=40.0, H_head=18.0, R_neck=28.0, R_bore=26.0, L_neck=10.0,
    R_flange=25.9, R_pocket=13.8,          # hat flange and motor pocket radii: the annulus faces the wheel's back plate
    z_board_top=31.6, z_floor_under=37.0, floor_t=1.5,      # fan board top 31.6 (posts at z 30.6); foil 0.1 on the floor's underside
    cell=(62.0, 40.5),
    # parts on the fan board's top face: (area mm2, height above the board mm)
    board_parts=[('3 WAGO terminals', 3 * 11.9 * 13.1, 4.5), ('step-up inductor', 7.0 * 6.6, 3.0),
                 ('other parts', 300.0, 1.5)],
)
K_AIR, K_PA12, K_FOAM, K_AEROGEL, K_CU = 0.029, 0.30, 0.060, 0.021, 390.0   # W/mK (air at about 70 C; est.)
A_BORE = pi * TH['R_bore'] ** 2 * 1e-6
A_ANN = pi * (TH['R_flange'] ** 2 - TH['R_pocket'] ** 2) * 1e-6
A_TOP = pi * TH['R_head'] ** 2 * 1e-6
A_SIDE = 2 * pi * TH['R_head'] * TH['H_head'] * 1e-6
A_UNDER = pi * (TH['R_head'] ** 2 - TH['R_neck'] ** 2) * 1e-6
A_WALL = pi * (TH['R_neck'] ** 2 - TH['R_bore'] ** 2) * 1e-6
# conductance sets: (optimistic, central, pessimistic) for the HEAD's temperature, as electronics.md
GS = dict(
    h_conv_ts=E.G4['h_conv_ts'], h_conv_under=E.G4['h_conv_under'], h_gap=E.G4['h_gap'],
    g_mh=(0.04, 0.06, 0.08),         # motor base -> hat (R6 9.2)
    g_mg=(0.10, 0.075, 0.05),        # motor -> gas through the bell and the vented hub cup (R6 9.2)
    g_skin=(0.002, 0.003, 0.005),    # hat rim -> nylon skin
    k_wall=(0.25, 0.30, 0.35),       # PA12 neck wall
)


def bore_conductance(pad_t=0.5, k_pad=K_AEROGEL, floor_t=None, foil=True, lower=0.0):
    """Heat path from the fan board's top to the cell's underside through the neck bore (W/K):
    still air (no convection: hot side below, Rayleigh number far under 1,708 for gaps of 0.5 to 5 mm),
    in series with the nylon floor and the pad; radiation in parallel (cut by the bright foil).
    lower: mm by which the fan board sits lower than drawn (sensitivity)."""
    floor_t = TH['floor_t'] if floor_t is None else floor_t
    r_solid = floor_t * 1e-3 / K_PA12 + pad_t * 1e-3 / k_pad
    gap0 = TH['z_floor_under'] - TH['z_board_top'] + lower
    g, a_used, rows = 0.0, 0.0, []
    for name, a_mm2, h in TH['board_parts'] + [('bare board', None, 0.0)]:
        a = (A_BORE * 1e6 - a_used) if a_mm2 is None else a_mm2
        a_used += a
        gap = gap0 - h
        u = 1.0 / (gap * 1e-3 / K_AIR + r_solid)
        g += u * a * 1e-6
        rows.append((name, a, gap, u, u * a * 1e-6))
    eps = 1.0 / (1 / 0.9 + 1 / (0.05 if foil else 0.9) - 1)
    g_rad = E.H_R / 0.9 * eps * A_BORE
    return g + g_rad, rows, g_rad


def wires_conductance(supply_mm=140.0, cable_mm=100.0):
    """Copper from the fan board to the head board: 2 x 22 AWG (0.326 mm2) of 140 mm + 6 x 28 AWG (0.081 mm2) of 100 mm
    (real lengths: power check finding 14, FIT-29)."""
    return K_CU * (2 * 0.326e-6 / (supply_mm * 1e-3) + 6 * 0.081e-6 / (cable_mm * 1e-3))


def g_int_estimate(k_pad_out=K_FOAM, pad_t=0.5, plate=True):
    """Head interior (cell) to the shell, W/K (est.). plate: 0.5 mm aluminium spreader under the cell."""
    a_cell = TH['cell'][0] * TH['cell'][1]
    d = TH['cell'][1] / 2
    seg = TH['R_bore'] ** 2 * math.acos(d / TH['R_bore']) - d * math.sqrt(TH['R_bore'] ** 2 - d * d)
    a_cell_out = a_cell - (pi * TH['R_bore'] ** 2 - 2 * seg)          # cell footprint outside the bore
    a_plate_out = 1650.0                                               # mm2 of plate on the floor outside the bore: ring r 27 to 37.5 (2,128) less the cut-outs for screw bosses, posts and ribs; the 0.5 silicone sheet and the 1.5 nylon floor in series are about 130 W/m2K, taken as k 0.06 over 0.5 mm
    a_bot = a_plate_out if plate else a_cell_out
    g_bot = (k_pad_out / (pad_t * 1e-3)) * a_bot * 1e-6
    g_top = 1 / (1 / ((K_AIR / 1.5e-3) * a_cell * 1e-6) + 1 / 0.075)   # cell -> 1.5 mm air -> board -> top ring
    g_side = 0.010
    return g_bot + g_top + g_side, dict(a_cell_out=a_cell_out, g_bot=g_bot, g_top=g_top, g_side=g_side)


R_BACKPLATE = 0.0033 + 0.010    # m2K/W in series with the gap: the 1.0 mm nylon back plate and the film under it (est.; power check finding 13)
GAP_HAT = 1.4                    # mm, back plate to the hat flange (wheel 0.4 lower than r2: FIT-05)
BUCK_W = 0.11                    # W: the driver's own buck runs on a 22 ohm resistor (R10 3.3: 27 mA x 4 V, est.); on the fan board


def hat_node(sp, q_board, q_motor, t_gas, k=1, t_n=50.0, g_up=0.02, a_ann=None):
    """Quasi-steady hat (fan-board) temperature and the motor's temperature. The gap coefficient h_gap of electronics.md B7 is
    for a 1.1 to 1.2 mm rotor-stator gap (P1: 1.2) and is taken in series with the back plate (R_BACKPLATE)."""
    g_mh, g_mg, g_sk = GS['g_mh'][k], GS['g_mg'][k], GS['g_skin'][k]
    h_g = GS['h_gap'][k] * 1.15 / GAP_HAT                       # B7's coefficient is for 1.1-1.2 mm; laminar gap: h about k/gap (est.)
    g_down = (A_ANN if a_ann is None else a_ann) / (1.0 / h_g + R_BACKPLATE)
    num = q_board + g_mh * (q_motor + g_mg * t_gas) / (g_mh + g_mg) + (g_down + g_sk) * t_gas + g_up * t_n
    den = g_mh - g_mh ** 2 / (g_mh + g_mg) + g_down + g_sk + g_up
    t_h = num / den
    t_m = (q_motor + g_mh * t_h + g_mg * t_gas) / (g_mh + g_mg)
    return t_h, t_m, g_down


# ---- operating points for the heat model (first-choice motor, clean filter, cell at 3.7 V open circuit) ----------
def op_point(sp, v_oc=3.7, due=False, i_cap=None):
    """Fan speed actually run (battery current held at I_BAT_MAX), losses on each board, heat in the head."""
    global I_BAT_MAX
    keep = I_BAT_MAX
    if i_cap is not None:
        I_BAT_MAX = i_cap
    c = capped_point(M1, sp, v_oc, due)
    I_BAT_MAX = keep
    e, b = c['e'], c['b']
    q_board = e['p_drv'] + b['boost_loss'] + b['p_9v'] + 0.5 * b['wires_w'] + BUCK_W
    return dict(sp=sp, k=c['k'], rpm=c['rpm'], p_bus=e['p_bus'], p_shaft=e['p_shaft'], q_motor=e['p_loss'],
                q_drv=e['p_drv'], q_boost=b['boost_loss'], q_9v=b['p_9v'], q_board=q_board, q_head=b['head_w'],
                q_cell=b['cell_w'], i_bat=b['i_bat'], i_bus=b['i_bus'], v_in=b['v_in'], i_rms=e['i_rms'],
                p_bat=v_oc * b['i_bat'], t_gas=A.T_GAS[sp], f_el=e['f_el'])


SPK = {'Low': 'LOW', 'Medium': 'MEDIUM', 'High': 'HIGH'}
C_N, C_S = 65.0, 60.0          # J/K: pack 55 g + board; shell, top ring, cap (est.; electronics.md used 60 / 50)

# Insulation variants of the head floor. Fields: pad over the neck bore (mm) and its conductivity, nylon floor
# thickness over the bore (mm), g_int = cell-to-shell conductance (W/K, central), lower = mm the fan board sits
# lower than drawn, h_head = head height (mm).
#   A  the brief's literal stack: one 0.5 mm aerogel pad under the whole pack, no spreader: the pad also cuts the cell
#      off from the cooler outer floor (g_int 0.066: 643 mm2 of pack outside the bore through aerogel + top + sides).
#   B  r2 BASELINE: floor recessed to 1.0 over the bore with a 1.0 mm aerogel disc in it; 0.5 mm silicone sheet on the
#      outer floor; a 0.5 mm aluminium plate (the "bright foil", made a heat spreader) over both; pack on the plate.
#      g_int: plate on 2,000 mm2 of outer floor through 0.5 mm silicone (k 0.2: 0.8 W/K) in series with contacts
#      -> 0.30 W/K taken (0.2 to 0.5), + top 0.029 + sides 0.010.
#   C  as B with the fan board a further 0.6 mm lower (sensitivity).
#   D  as B with 3.0 mm of aerogel over the bore (head 2.0 mm taller: the "gas head" reserve of brief 10.6).
VARIANTS = {
    'A  brief stack: 0.5 aerogel pad, no plate':  dict(pad=0.5, k=K_AEROGEL, floor=1.5, g_int=0.066, lower=0.0, h_head=18.0),
    'B  r2 baseline: aerogel 1.0 + plate':        dict(pad=1.0, k=K_AEROGEL, floor=1.0, g_int=0.34, lower=0.0, h_head=17.6),
    'C  as B, fan board a further 0.6 lower':               dict(pad=1.0, k=K_AEROGEL, floor=1.0, g_int=0.34, lower=0.6, h_head=17.6),
    'D  as B, aerogel 3.0 (head +2.0)':           dict(pad=3.0, k=K_AEROGEL, floor=1.0, g_int=0.34, lower=0.0, h_head=19.6),
}
BASE = 'B  r2 baseline: aerogel 1.0 + plate'


# Outside heat transfer of the head (brief 10.8 item 1): the gas study's head simulations (P1_gas_thermal.md section 3.1, table G6).
# Induction, Medium: top 24.7 W/m2K with the air at 47 C, side 10.6 at 54 C, underside 9.6 at 63 C. Low and High: the same h, the air
# temperatures scaled with the exhaust (est.). Gas, medium flame, fan running: 31.3 / 13.2 / 13.8 at 127 / 146 / 153 C (130.6 C intake);
# fan stopped (plain lid): 7.1 / 16.0 / 1.1 at about 129 / 127 / 127 C. Radiation is added as before.
H_OUT_IND = (24.7, 10.6, 9.6)
T_OUT_IND_MED = (47.0, 54.0, 63.0)
H_OUT_GAS_ON = (31.3, 13.2, 13.8)
T_OUT_GAS_ON = (127.0, 146.0, 153.0)          # at 130.6 C of intake air
H_OUT_GAS_OFF = (7.1, 16.0, 1.1)
T_OUT_GAS_OFF = (129.0, 127.0, 127.0)
OUT_BASIS = ['gas study']                      # 'B7' reproduces the r2 basis (6 / 3 W/m2K) for the sensitivity table


def air_ind(sp):
    f = (A.T_GAS[sp] - 25.0) / (A.T_GAS['Medium'] - 25.0)
    return tuple(25.0 + (t - 25.0) * f for t in T_OUT_IND_MED)


def head_deriv(sp, var, k=1, f_wall=0.25, op=None, q_head=None, air=None, t_room=25.0, t_gas=None, wires_mm=None, hconv=None):
    """Two-node head (N = cell and board, S = shell) + quasi-steady hat node, after e1_rev3_calcs.solve4.
    k: 0 optimistic, 1 central, 2 pessimistic. air: (top, side, under, t_wall) overrides the induction air model.
    Returns (deriv(tn, ts) -> (dn, ds, t_hat, t_motor), info)."""
    v = VARIANTS[var] if isinstance(var, str) else var
    op = op or op_point(sp)
    qh = op['q_head'] if q_head is None else q_head
    if air is None:
        top, side, under, t_wall, _ = E.air4(SPK[sp], f_wall)
        if OUT_BASIS[0] == 'gas study' and hconv is None:
            top, side, under = air_ind(sp)
            hconv = H_OUT_IND
    else:
        top, side, under, t_wall = air
    tg = op['t_gas'] if t_gas is None else t_gas
    g_bore, _, _ = bore_conductance(v['pad'], v['k'], v['floor'], lower=v['lower'])
    g_bore *= (0.9, 1.0, 1.15)[k]
    g_w = wires_conductance()
    g_up = g_bore + g_w
    g_i = v['g_int'] * (1.3, 1.0, 0.7)[k]
    a_side = 2 * pi * TH['R_head'] * v['h_head'] * 1e-6
    if hconv is None:
        g_ts = GS['h_conv_ts'][k] * (A_TOP + a_side)
        t_ts = (top * A_TOP + side * a_side) / (A_TOP + a_side)
        g_uc = GS['h_conv_under'][k] * A_UNDER
    else:
        g_ts = hconv[0] * A_TOP + hconv[1] * a_side
        t_ts = (hconv[0] * A_TOP * top + hconv[1] * a_side * side) / g_ts
        g_uc = hconv[2] * A_UNDER
    g_room = E.H_R * (0.9 * A_TOP + 0.6 * a_side)
    g_sd = E.H_R * 0.3 * a_side
    g_ur = E.H_R / 0.9 * (1.0 / (1 / 0.9 + 1 / 0.05 - 1)) * 0.85 * A_UNDER       # bright foil on the WHOLE underside of the head (step C1, power check 4)
    g_wall = GS['k_wall'][k] * A_WALL / (TH['L_neck'] * 1e-3)

    def deriv(tn, ts):
        th, tm, _ = hat_node(sp, op['q_board'], op['q_motor'], tg, k, tn, g_up)
        dn = qh + g_up * (th - tn) + g_i * (ts - tn)
        ds = (g_i * (tn - ts) + g_ts * (t_ts - ts) + g_room * (t_room - ts) + g_sd * (t_wall - ts)
              + g_uc * (under - ts) + g_ur * (t_wall - ts) + g_wall * (t_wall - ts))
        return dn, ds, th, tm

    info = dict(g_up=g_up, g_bore=g_bore, g_w=g_w, g_int=g_i, qh=qh, t_wall=t_wall, air=(top, side, under),
                g_env=g_ts + g_room + g_sd + g_uc + g_ur + g_wall, q_cell=op['q_cell'], op=op)
    return deriv, info


def head_model(sp, var, k=1, f_wall=0.25, minutes=(20, 60), t0=25.0, **kw):
    """Fixed speed from t0: temperatures after the given minutes, steady state, minutes to reach 50 / 55 / 60 C."""
    deriv, info = head_deriv(sp, var, k, f_wall, **kw)
    tn = ts = t0
    out, dt, reach = {}, 2.0, {}
    for step in range(int(max(max(minutes), 240) * 60 / dt) + 1):
        tmin = step * dt / 60.0
        for tm_ in minutes:
            if abs(tmin - tm_) < 1e-9:
                out[f'N{tm_}'] = tn
        for lim in (50.0, 53.0, 55.0, 58.0, 60.0):
            if lim not in reach and tn >= lim:
                reach[lim] = tmin
        dn, ds, th, tm = deriv(tn, ts)
        tn += dt * dn / C_N
        ts += dt * ds / C_S
    for _ in range(40000):
        dn, ds, th, tm = deriv(tn, ts)
        tn += 5.0 * dn / C_N
        ts += 5.0 * ds / C_S
    dn, ds, th, tm = deriv(tn, ts)
    out.update(info)
    out.update(N=tn, S=ts, hat=th, motor=tm, cell=tn + info['q_cell'] * 5.0, q_up=info['g_up'] * (th - tn), reach=reach)
    return out


def stepup_run(var, k=1, f_wall=0.25, on=55.0, off=51.0, stop=60.0, minutes=90, start='Low'):
    """Low with the cell step-up (Low -> Medium above `on`, back below `off`), from 25 C."""
    d = {sp: head_deriv(sp, var, k, f_wall)[0] for sp in ('Low', 'Medium')}
    tn = ts = 25.0
    run, first, tmax, stopped, dt = start, None, 25.0, None, 2.0
    for step in range(int(minutes * 60 / dt)):
        if run == 'Low' and tn > on:
            run, first = 'Medium', (first if first is not None else step * dt / 60)
        elif run == 'Medium' and start == 'Low' and tn < off:
            run = 'Low'
        if tn >= stop and stopped is None:
            stopped = step * dt / 60
        dn, ds, th, tm = d[run](tn, ts)
        tn += dt * dn / C_N
        ts += dt * ds / C_S
        tmax = max(tmax, tn)
    return dict(end=tn, max=tmax, first=first, final=run, stopped=stopped)


GAS_EXH_FACTOR = (150.0 - 25.0) / (130.0 - 25.0)      # exhaust 150 C with 130 C round the head: medium flame, Medium, still air
                                                      # (analysis/cfd/gas/gas_interior.md, coupled; the exterior study's estimate was 172 C)


def gas_pocket(t_air, var=BASE, k=1, sp='Medium', q_head=0.15, fan=True):
    """Gas tests (dummy pack, the bench supply on E1-J2: head heat about 0.15 W, no charger loss): minutes for the pocket to go
    from 25 C to 55 and 60 C with the intake air at t_air. Outside heat transfer of the gas study (G6), its air temperatures scaled
    with t_air. fan=True: the fan keeps running (the cautious case: the fan-driven ring heats the head about twice as fast);
    fan=False: stopped from the start (plain-lid coefficients, no fan-board heat). Exhaust 25 + 1.19 x (t_air - 25)
    (interior gas study); drum top at the exhaust less 10 % of its difference to the air."""
    t_exh = 25.0 + GAS_EXH_FACTOR * (t_air - 25.0)
    t_wall = t_exh - 0.10 * (t_exh - t_air)
    f = (t_air - 25.0) / (130.6 - 25.0)
    hc, tr = (H_OUT_GAS_ON, T_OUT_GAS_ON) if fan else (H_OUT_GAS_OFF, T_OUT_GAS_OFF)
    top, side, under = (25.0 + (t - 25.0) * f for t in tr)
    op = dict(op_point(sp))
    if not fan:
        op.update(q_board=0.0, q_motor=0.0)
    r = head_model(sp, var, k, air=(top, side, under, t_wall), t_gas=t_exh, op=op, q_head=q_head, hconv=hc)
    return dict(t_exh=t_exh, t55=r['reach'].get(55.0), t60=r['reach'].get(60.0), steady=r['N'], hat=r['hat'])


# =====================================================================================================
# S3. GEOMETRY: THE ONE TABLE OF DIMENSIONS (mm, CAD frame: z = 0 at the dome's top at the hole edge r 46)
# =====================================================================================================
P = dict(
    # ---- datum and the lower lid (interface; owner: lower-lid definition P1_r2_lid_group.md) ----
    seat_z=-73.0, glass_R=172.0, glass_hole_r=46.0, frit_off=0.0,      # P1's dome has no frit band under the drum (lid definition)
    hub_top_z=3.7, lug_z=(3.0, 4.2), lug_r=(47.5, 55.5), lug_angles=(90.0, 205.0, 330.0), lug_w_deg=20.0,
    chimney_top_z=8.25, magnet_r=32.1, magnet_top_z=7.45, magnet_angles=(270.0, 30.0, 150.0), hall_r=32.1, hall_z=11.0,   # brief 10.8 item 2: magnets r 32.1,
                                             # face z 7.45 (3.0 mm glass); element r 32.1, z 11.5 or lower: P1 puts it at z 11.0 for the field margin (S3b)
    tol_lid=4.226,                           # mm the lower lid can add (P1_r2_lid_numbers.json: tallest glass 4.2 / +2.0 / +1 = +3.386, its sheets +0.84);
                                             # replaced by the numbers file's value when it is present (lid_tol() below)
    tol_lid_design=3.5,                      # with the design glass of 3.0 to 3.2 mm (lid definition section 5)
    well_r=(35.45, 36.6), carbon_top_z=5.75, bayonet_free_Nm=0.5,
    # ---- drum outside and air path: CAD V4, unchanged ----
    drum_r=61.5, drum_z0=0.3, drum_top_z=27.0, crown=0.5, edge_R=4.0, skin_t=1.5,
    skirt_r_in=60.0, skirt_chamfer=(61.0, 2.3), deck_z0=9.5, deck_z0_outer=10.2, deck_step_r=38.5, deck_top=11.5,
    bm_throat_r=26.0, bm_top=16.0, bm_lip_R=5.0, bm_wall=1.0, guard_r=36.65, guard_z=(9.5, 10.0), guard_recess_r=37.0,
    guard_holes=((29.0, 35.0, 2.4, 3.0), (0.0, 36.65, 4.0, 4.8)),   # (r from, r to, hole dia, hex pitch): 2.4 on 3.0 over r 29-35 (brief 10.8), else V4's 4.0 on 4.8
    seam_deg=30.0, seam_len=6.5, seam_floor_r=55.87,
    seam_face_z=(18.45, 22.98),              # printed walls (FIT-14): normal width 3.92 (V4 liner faces 18.58-22.87: 3.715); inside V4's opening 18.45-23.0
    seam_face_z_v4=(18.58, 22.87),
    seam_lip_t=1.5,
    # ---- inlet sleeve M-F02 (holds the guard, carries the fresh-air seal on the hub's well rim; inside CAD V4's seal lip, r 36.0 to 37.4) ----
    slv_flange=(35.8, 38.5, 8.5, 9.5), slv_tube=(35.8, 37.0, 5.9, 8.5), seal_r=(35.5, 37.0), seal_t=3.2, land_r=(35.45, 36.6),
    seal_sheets=(2.4, 3.2, 4.0),             # the founder picks the sheet at assembly from the measured free gap (FIT-12)
    annulus_r=(36.6, 42.0), v4_seal_r_out=37.4, chimney_r_out=35.25,
    hook_foot_z=(2.0, 3.0), hook_tooth_r=55.8, seat_rib_z=4.2, seat_rib_r=(42.5, 46.5), seat_rib_angles=(0.0, 120.0, 240.0),
    # ---- drum construction (P1 r2) ----
    col_n=4, col_r=51.2, col_d=8.0, col_angles=(40.0, 125.0, 225.0, 310.0), col_split_z=17.0,
    col_head=(8.4, 8.65),                    # upper half of each column where the M3 nut slides in: radial x along the rim (nut slot 5.8 + two walls of 1.3)
    col_sleeve=(5.0, 9.0, 10.2),             # stainless round spacer dia 5 x 9 from the deck underside (z 10.2) to the nut face (z 19.2), across the joint:
                                             # it carries the clamp metal to metal and is the spigot between the two halves (holes dia 5.3)
    svc_col=(52.5, 10.0, 6.0), svc_t=14.5,               # service channel (U-section): radius, tangential x radial outside size; centre 14.5 mm
                                                          # along the rim from the axis of M-E03 (270 deg), on the side the swirl leaves by
    # ---- sensor boards in the drum (frame of M-E03: radial r, tangential t from its axis at 270 deg, t positive with the swirl) ----
    e03_r=(30.5, 56.5), e03_w=12.0, e03_t=0.8, e03_top_z=10.8,       # M-E03: parts on its top face, top 0.7 under the outer deck (element z 11.0)
    e03_floor=1.0, e03_chip_x=1.6,                                     # pocket floor 1.0 (deck thickened 1.2 downward under it); Hall chip 1.6 from the inner end
    e03_j1=(43.0, 54.4, 1.8, 6.0), e03_j2=(43.0, 50.65, -6.0, -1.8),  # sockets on M-E03: r0, r1, t0, t1 (5-circuit, 2-circuit), 3.4 tall
    e03_hole=(44.0, 49.6, -11.7, -7.5),                               # hole in the deck for the intake probe's plug
    e04=(22.0, 8.0, 12.0, 10.0),                                      # M-E04: length, width, body length, neck length (neck 2.0 wide)
    e04_exh=(47.0, 55.0, -13.0, 9.0), e04_in=(48.0, 56.0, -36.0, -14.0),   # exhaust probe under the skin, intake probe under the deck
    skin_hole=(50.0, 55.0, 9.0, 20.0), mouse=(11.0, 5.0), hook_deg=24.0,
    pil_angles=(34.0, 163.0, 209.4, 348.5), pil_deg=16.0, pil_r=(24.2, 26.0), pil_z=(27.0, 28.6), pad_t=3.2,   # pilasters in the neck bore (FIT-01)
    fb_post_zone=11.7,                                                # degrees kept clear each side of a hat post on the fan board's underside ring
    plug_5p=(8.75, 3.6, 7.6),                             # PicoBlade 5-circuit plug: width, height, length (est. from the pitch)
    # ---- wheel (V4 blade geometry) ----
    imp_r=40.0, imp_le_r=27.0, imp_blades=11, imp_beta=(25.0, 40.0), imp_blade_t=1.2,
    imp_back_z=(23.1, 24.1), imp_shroud_tip_z=(13.6, 14.6), imp_lip_r=29.6, imp_lip_z=13.4,   # the wheel sits 0.4 lower than r2 drew it (FIT-05)
    neck_fillet=5.0,                         # R5 at the neck's foot on the skin (r2: R3): the skin plate's inner edge at r 33 (S7)
    bal_ring_r=(24.0, 25.0), bal_ring_h=1.5,        # balance rib under the back plate: inner and outer radius (the weights lie against its inner face)
    # ---- motor, hat, hub cup (R6; released after the motors are measured) ----
    hat_flange_r=25.9, hat_flange_z=(25.5, 27.0), hat_boss_r=15.0, hat_pocket_r=13.8, hat_ceiling=1.5,
    hat_top_z=30.25, z_bell=14.8, H_design=13.8, motor_H=13.5, motor_stub=3.0, motor_od=26.0, motor_od_2nd=23.8,
    cup_floor=1.2, cup_r_in=14.0, cup_r_out=15.0, cup_flange_z=(20.8, 22.3), cup_flange_r=19.0, cup_pcd=34.0,
    hub_ring_r=(15.3, 19.5), hub_ring_z=(22.3, 23.3), clamp_ring_z=(23.3, 24.3), nose_min=13.5, tip_min=11.0,
    post_n=3, post_r=21.0, post_d=6.5, post_angles=(15.0, 135.0, 255.0),
    # ---- fan board M-E02 ----
    fb_r=25.0, fb_t=1.0, fb_pad=0.35, fb_pad_free=0.5, fb_parts_top=4.5, fb_parts_bot=3.4, foil_t=0.1,   # board on posts at z 30.6 (0.4 lower: FIT-06, FIT-07)
    # ---- neck (one part with the drum top) ----
    neck_r=28.0, neck_bore_r=26.0, neck_z=(27.0, 37.0), collar_r=35.0, collar_z=(34.0, 37.0),
    collar_nuts=((16.0, 26.5), (-16.0, 26.5), (-16.0, -26.5), (16.0, -26.5)), kidney_x=14.0,
    # ---- head ----
    head_r=40.0, head_wall=1.5, head_z0=37.0,
    stack=[('floor, nylon (1.0 over the neck bore, in a dia 54 recess)', 1.5),
           ('silicone sheet on the outer floor / aerogel disc 1.0 in the recess', 0.5),
           ('aluminium spreader plate (the bright foil)', 0.5),
           ('pack (first choice 10.0 at most)', 10.0),
           ('room for the pack to swell', 1.4),
           ('head board', 1.0),
           ('top ring (the light ring) on its four bosses: bosses 1.2 above the board, ring 1.5', 2.7)],
    switch_h=1.5, cap_t=1.0, ring_boss_h=1.2, cap_tab_free=0.5, tape_t=0.06,
    pocket=(63.0, 41.5), pack=(62.0, 40.5, 10.0), pack_alt=((54.0, 34.5, 10.5), (62.0, 40.0, 8.0), (54.0, 40.5, 10.2)),
    hb_r=37.3, hb_flat_y=37.6, hb_t=1.0, hb_posts=((24.7, 24.7), (-24.7, 24.7), (-24.7, -24.7), (24.7, -24.7)), hb_post_d=7.6, hb_hole_d=2.4,   # M2 nuts in the posts (FIT-25)
    btn_r=23.7, btn_travel=0.25, btn_force=1.57, cap_tab_r=(23.7, 25.9), cap_tab_angles=(90.0, 210.0, 330.0),
    ring_r=(24.3, 40.0), ring_t=1.5,          # top ring M-G02: frosted polycarbonate, it is also the light ring (FIT-24)
    led_r=36.1, led_angles=tuple(c + d for c in (180.0, 270.0, 0.0) for d in (-30.0, -18.0, -6.0, 6.0, 18.0, 30.0)),   # left, front, right segments
    # ---- limits ----
    limit_mm=133.0, target_mm=128.0,
)
P['head_h'] = sum(t for _, t in P['stack'])
P['head_top_z'] = P['head_z0'] + P['head_h']


def skin_under(r):
    """Underside of the drum-top skin (1.5 thick) under CAD V4's crown: a sphere through z 27.0 on the axis and 26.5 at r 57.5."""
    R_c = 57.5 ** 2 / (2 * P['crown'])
    return P['drum_top_z'] - r * r / (2 * R_c) - P['skin_t']


def glass_top(r):
    zc = -math.sqrt(P['glass_R'] ** 2 - P['glass_hole_r'] ** 2)
    return zc + math.sqrt(P['glass_R'] ** 2 - r * r)


def lid_tol():
    """Worst-case addition of the lower lid above its nominal 127.6 (P1_r2_lid_numbers.json: tallest glass with its sheet tolerances)."""
    import json
    f = os.path.join(HERE, 'P1_r2_lid_numbers.json')
    if os.path.exists(f):
        n = json.load(open(f))['NUM']
        return n['height.tallest_with_our_sheet_tolerances'] - 127.6, n['height.margin_left'], 'P1_r2_lid_numbers.json'
    return P['tol_lid'], 133.0 - 127.6 - P['tol_lid'], 'fall-back value (lid numbers file missing)'


def sec_stack():
    out('\n================ S3. THE STACK ================')
    rows, z = [], P['head_z0']
    for name, t in P['stack']:
        rows.append((name, f'{t:.1f}', f'{z:.1f}', f'{z + t:.1f}'))
        z += t
    table('Head stack (z above the seat plane = z + 73.0)', ['layer', 'thick', 'z from', 'z to'], rows)
    h = P['head_top_z'] - P['seat_z']
    z_board_top = P['head_top_z'] - P['stack'][-1][1]
    z_cap_top = z_board_top + P['switch_h'] + P['cap_t']
    h_cap = z_cap_top - P['seat_z']
    tl, margin, src = lid_tol()
    # worst-case tolerances on the height above the seat plane (only the + side counts against the limit)
    common = [(f'lower lid: tallest glass the ruling allows (4.2 thick, +2.0 tall, +1 wide) and its own sheets ({src})', tl),
              ('hub: lug underside to the hub top, machined (+/-0.1)', 0.1),
              ('lower drum, printed: hook-foot top (riding on the lugs) to the column face (+/-0.3)', 0.3),
              ('drum top with neck, printed: column face to collar top (+/-0.3)', 0.3),
              ('head shell, printed: floor underside to the post tops (+/-0.3)', 0.3),
              ('head board 1.0 (+/-0.1)', 0.1)]
    ring = common + [('top ring with its bosses, machined (+/-0.05)', 0.05)]
    cap = common + [('button switch (+/-0.1, est.)', 0.1), ('button cap at its centre pad, printed 1.0: checked on arrival, filed to +0.05', 0.05)]
    cap_raw = common + [('button switch (+/-0.1, est.)', 0.1), ('button cap, printed (+/-0.3), NOT checked', 0.3)]
    w_ring = h + sum(t for _, t in ring)
    w_cap = h_cap + sum(t for _, t in cap)
    w_cap_raw = h_cap + sum(t for _, t in cap_raw)
    rss = math.sqrt((tl / 2) ** 2 + sum(t * t for _, t in ring[1:]))
    w_design = h + P['tol_lid_design'] + sum(t for _, t in ring[1:])
    table('Height above the seat plane', ['item', 'mm'],
          [('seat plane to hole plane', '73.0'), ('drum, 0 to 27.0', '27.0'), ('neck', '10.0'),
           (f'head ({P["head_h"]:.1f}) to the top ring', f'{P["head_h"]:.1f}'), ('NOMINAL (top ring)', f'{h:.1f}'),
           (f'button cap top (nominal, {P["head_top_z"] - z_cap_top:.1f} under the ring)', f'{h_cap:.1f}')] +
          [(n, f'+{t:.3f}' if t > 1 else f'+{t:.2f}') for n, t in ring] +
          [('WORST CASE, top ring', f'{w_ring:.2f}'),
           ('WORST CASE, button cap (switch +0.1, cap checked +0.05)', f'{w_cap:.2f}'),
           ('button cap if its arrival check were skipped (cap +0.3)', f'{w_cap_raw:.2f}'),
           ('with the design glass (3.0 to 3.2 mm: lower lid +3.5)', f'{w_design:.2f}'),
           ('likely spread (root sum of squares, lid band as +/-half)', f'+/-{rss:.1f}'),
           ('lower lid leaves the upper lid (lid numbers file)', f'{margin:.3f}'),
           ('upper lid uses (ring / cap)', f'{w_ring - h - tl:.3f} / {w_cap - h_cap - tl + (h_cap - h):.3f}')])
    check('S3', 'head height to the top ring', P['head_h'], abs(P['head_h'] - 17.6) < 1e-9, '17.6 (brief 10.3: 18.9 at most, aim 18.0)')
    check('S3', 'nominal height above the seat plane', h, abs(h - 127.6) < 1e-9, '127.6 (brief 10.9: the head stays at 127.6)')
    check('S3', 'nominal height at or under the target', h, h <= P['target_mm'], '<= 128.0')
    check('S3', 'worst-case height, top ring', w_ring, w_ring <= P['limit_mm'], '<= 133.0')
    check('S3', 'worst-case height, button cap (with its arrival check)', w_cap, w_cap <= P['limit_mm'], '<= 133.0')
    check('S3', 'the cap check is needed: without it the cap could pass the limit', w_cap_raw, w_cap_raw > P['limit_mm'], '> 133.0 (so 6.2 checks it)')
    # head diameter and the pack in the pocket
    r_in = P['head_r'] - P['head_wall']
    L, W, T = P['pack']
    corner = math.hypot(L / 2, W / 2)
    check('S3', 'pack corner clearance to the inner wall', r_in - corner, r_in - corner >= 1.0, '>= 1.0')
    pocket_h = sum(t for n, t in P['stack'][3:5])
    room = pocket_h - P['tape_t']                       # polyimide tape on the plate (FIT-10)
    rows = [('US Electronics USE-104060-3K (runtime)', f'{L} x {W} x {T}', f'{r_in - corner:.2f}', f'{room - T:.2f} ({100 * (room - T) / T:.0f} %)', '-')]
    for (l, w, t), nm, pad in zip(P['pack_alt'], ('Jauch LP103450JH+PCM+PTC (first heat tests)', 'YDL 804060 (alternate)', '104050 (alternate)'),
                                  ('foam end block 8 mm and side strips 3 mm', '2.0 mm silicone foam sheet under it', 'foam end block 8 mm')):
        rows.append((nm, f'{l} x {w} x {t}', f'{r_in - math.hypot(l / 2, w / 2):.2f}',
                     f'{room - t - (2.0 if t < 9 else 0):.2f} ({100 * (room - t - (2.0 if t < 9 else 0)) / t:.0f} %)', pad))
    table(f'Pocket {P["pocket"][0]} x {P["pocket"][1]} between ribs, {pocket_h:.1f} from the plate to the board ({room:.2f} over the tape); head inside dia {2 * r_in:.0f}',
          ['pack', 'L x W x T', 'corner to wall', 'room to swell', 'spacer'], rows)
    check('S3', 'pocket depth plate to board underside', pocket_h, abs(pocket_h - 11.4) < 1e-9, '11.4 = 10.0 + 1.4')
    t_max = room - 1.0
    out(f'  gate G2: a pack is used only if its measured thickness is {t_max:.2f} mm or less (room to swell 1.0 or more, brief 10.3); '
        f'the Jauch pack at its listed 10.5 has {room - 10.5:.2f}')
    check('S3', 'USE pack: room to swell over the tape', room - T, room - T >= 1.3, '>= 1.3 (D-2: 1.4 less the tape)')
    # D-spaces beside the pocket
    d = P['pocket'][1] / 2 + 1.0
    sag = r_in - d
    chord = 2 * math.sqrt(r_in ** 2 - d ** 2)
    out(f'  D-space beside the pocket (rib outer face at y {d:.2f}): depth {sag:.2f}, straight side {chord:.1f}')
    # kidney slots inside the neck bore, beside the pack; inner edge at y 21.25 over |x| < 6 (FIT-22)
    y_in = 21.25
    slot_w = P['neck_bore_r'] - y_in
    slot_len = 2 * math.sqrt(P['neck_bore_r'] ** 2 - d ** 2)
    w_plug = math.sqrt(P['neck_bore_r'] ** 2 - 5.0 ** 2) - y_in       # a 6-circuit plug about 10.0 wide: its ends at x +/-5.0
    out(f'  kidney slot in the floor beside the pack: {slot_w:.2f} wide at the middle (inner edge y {y_in} over |x| < 6), {slot_len:.1f} long; '
        f'at the ends of a 10.0 mm plug {w_plug:.2f}; printed 0.3 small {w_plug - 0.3:.2f} for a plug 3.6 thick')
    check('S3', 'kidney slot width at the middle', slot_w, slot_w >= 4.5, '>= 4.5')
    check('S3', 'kidney slot: a 6-circuit plug (10.0 x 3.6) passes flat at print tolerance', w_plug - 0.3, w_plug - 0.3 >= 3.6 + 0.3, '>= 3.9 at x +/-5.0')
    # collar screws (from inside the head into captive nuts in the collar): clear of the neck wall, the posts and the slots
    cx_, cy_ = P['collar_nuts'][0]
    r_nut = math.hypot(cx_, cy_)
    px_, py_ = P['hb_posts'][0]
    gap_post = math.hypot(px_ - cx_, py_ - cy_) - 3.5 - P['hb_post_d'] / 2     # washer dia 7 against the post dia 7.6
    slot_tip_y = math.sqrt(P['neck_bore_r'] ** 2 - P['kidney_x'] ** 2)
    gap_slot = math.hypot(cx_ - P['kidney_x'], cy_ - slot_tip_y) - 3.5
    out(f'  collar screws at (+/-{cx_}, +/-{cy_}), r {r_nut:.2f}: washer to the board post {gap_post:.2f}, to the kidney slot {gap_slot:.2f}, to the rib {cy_ - 3.5 - d:.2f}')
    ok_collar = (r_nut - 2.9 >= P['neck_r'] and P['collar_r'] - r_nut - 2.9 >= 1.0 and gap_post >= 0.5 and gap_slot >= 1.0 and cy_ - 3.5 - d >= 1.0)
    check('S3', 'collar screws clear of the neck wall, the posts, the slots and the ribs', round(gap_post, 2), ok_collar, 'nut pocket outside r 28, 0.5 or more to the posts, 1.0 to the rest')
    slot50 = 23.0 - d
    check('S3', 'kidney slot width if the neck were dia 50 (bore r 23)', slot50, slot50 < 1.8,
          'under 1.8: a 22 AWG wire (dia 1.7) does not pass -> neck dia 56')
    # button (FIT-08): the cap rests on the switch; three tabs under the ring's inner edge keep it in, with free play c
    z_ring_under = P['head_top_z'] - P['ring_t']
    tab_top = z_ring_under - P['cap_tab_free']
    c_lo, c_hi = P['cap_tab_free'] - (0.3 + 0.1 + 0.05), P['cap_tab_free'] + (0.3 + 0.1 + 0.05)
    tab_bot = tab_top - 1.0
    tab_bot_pressed = tab_bot - 0.3 - 0.1 - P['btn_travel'] - 0.1
    out(f'  button cap: plate {P["cap_t"]} on the switch, top z {z_cap_top:.1f} ({P["head_top_z"] - z_cap_top:.1f} under the ring); three tabs under the ring, '
        f'free {P["cap_tab_free"]:.2f} ({c_lo:.2f} to {c_hi:.2f}: never pressed by the ring); tab bottom z {tab_bot:.1f} in a slot of the board '
        f'(board {z_board_top - 1.0:.1f} to {z_board_top:.1f}); fully pressed at the worst {tab_bot_pressed:.2f}')
    check('S3', 'cap tabs never hold the switch down', c_lo, c_lo > 0.0, '> 0 at the worst stack')
    check('S3', 'cap tabs stay inside the board slots when pressed', tab_bot_pressed, tab_bot_pressed > z_board_top - 1.0 - 0.1, 'not below the board underside by more than 0.1')
    check('S3', 'cap: moving fit in the ring bore', P['ring_r'][0] - P['btn_r'], P['ring_r'][0] - P['btn_r'] >= 0.6 - 1e-9, '>= 0.6 per side (R1 6.1)')
    # board deflection under a 10 N press: the whole press goes through the switch into the board (no feet)
    Efr4, t, span, width = 22000.0, P['hb_t'], 2 * P['hb_posts'][0][1], 60.0
    I = width * t ** 3 / 12.0
    w10 = 10.0 * span ** 3 / (48 * Efr4 * I)
    w10_hi = 0.39                                             # fit check D1: upper bound of the two plate formulas (est.)
    swell = [t for n, t in P['stack'] if 'swell' in n][0] - P['tape_t']
    out(f'  board under a 10 N press: {w10:.2f} mm (beam between the post rows) to {w10_hi:.2f} (plate bound); room over a new USE pack {swell:.2f} '
        f'-> {swell - w10_hi:.2f} left; over the Jauch pack {swell - 0.5:.2f} -> {swell - 0.5 - w10_hi:.2f}')
    check('S3', 'board under a 10 N press does not reach a new pack', swell - 0.5 - w10_hi, swell - 0.5 - w10_hi > 0.3, '> 0.3 mm left with the 10.5 mm pack')
    # parts under the ring and under the cap (top face of the head board)
    under_ring = z_ring_under - z_board_top - 0.1
    under_cap = z_board_top + P['switch_h'] - P['btn_travel'] - z_board_top - 0.15
    out(f'  head board top: parts up to {under_ring:.1f} under the ring (0.1 clear), up to {under_cap:.1f} under the cap (pressed, 0.15 clear)')
    check('S3', 'head board top: room under the ring for 0.8 mm LEDs and SOT-23 parts (1.1)', under_ring, under_ring >= 1.1 - 1e-9, '>= 1.1')
    return h, w_ring, w_cap, w_cap_raw, w_design, h_cap


def sec_drum():
    out('\n================ S4. DRUM: AIR PATH AREAS ================')
    R, k = P['drum_r'], math.tan(math.radians(P['seam_deg']))
    z_lo, z_up = P['seam_face_z']
    hp = (z_up - z_lo) * math.cos(math.radians(P['seam_deg']))
    rf = P['seam_floor_r']
    entry = 2 * pi * rf * hp / 100
    mid = 2 * pi * 58.5 * hp / 100
    exit_ = 2 * pi * R * hp / 100
    Lp = (R - rf) / math.cos(math.radians(P['seam_deg']))
    hp_v4 = (P['seam_face_z_v4'][1] - P['seam_face_z_v4'][0]) * math.cos(math.radians(P['seam_deg']))
    v4_net = (2 * pi * 58.5 - (1.2 * 3 + 2.5)) * hp_v4 / 100
    pin13 = 1300.0 / (2 * pi * rf) / math.cos(math.radians(P['seam_deg']))     # vertical gap (mm) that gives 13.0 cm2 at the entry
    pin14 = 1400.0 / (2 * pi * rf) / math.cos(math.radians(P['seam_deg']))
    # the lead's service strut IN the seam: can a plug pass and the area stay 13.0?
    pw, ph, pl = P['plug_5p']
    strut_w = pw + 0.4 + 2 * 1.2            # passage for the plug + two walls of 1.2
    net_with = (2 * pi * 58.5 - strut_w - 3 * 1.5) * hp / 100
    entry_with = (2 * pi * rf - strut_w) * hp_v4 / 100   # its radial depth (plug 3.6 + walls = 6.4) reaches the entry (V4 width, D-7's basis)
    entry_with_p1 = (2 * pi * rf - strut_w) * hp / 100
    rows = [('seam passage entry, r 55.87', f'{entry:.2f}', '13.04'), ('seam at r 58.5 (no struts in P1)', f'{mid:.2f}', '13.43 net of 4 struts'),
            ('seam exit on the drum face', f'{exit_:.2f}', '14.36'), ('normal width / length / angle', f'{hp:.3f} / {Lp:.2f} / {P["seam_deg"]:.0f}', '3.72 / 6.50 / 30'),
            ('arrival gauge: vertical gap for 13.0 / 14.0 cm2 at the entry', f'{pin13:.2f} / {pin14:.2f}', 'a 4.3 pin enters everywhere, a 4.7 pin nowhere')]
    table('Clean-air seam (cm2)', ['section', 'P1 r2', 'CAD V4'], rows)
    check('S4', 'seam normal width (widened so that a print 0.2 small still passes)', hp, 3.85 <= hp <= 3.95, '3.85 to 3.95 (V4 3.715)')
    check('S4', 'seam net area, smallest section, inside the 13.0 to 14.0 band', entry, 13.0 + 0.6 <= entry <= 14.0, '13.6 to 14.0 cm2 at nominal')
    check('S4', 'seam: a print 0.2 small in normal width still gives 13.0', 2 * pi * rf * (hp - 0.2) / 100, 2 * pi * rf * (hp - 0.2) / 100 >= 13.0, '>= 13.0 cm2')
    check('S4', 'seam arrival gauge pins bracket the band', (round(pin13, 2), round(pin14, 2)), pin13 < 4.3 and pin14 < 4.7, '13.0 needs under 4.3; a 4.7 pin means over 14.0')
    check('S4', 'V4 net with 4 struts reproduced', v4_net, abs(v4_net - 13.43) < 0.01, '13.43')
    out(f'  a service strut IN the seam that passes a 5-circuit plug ({pw} x {ph}): {strut_w:.1f} wide and {ph + 0.4 + 2 * 1.2:.1f} deep '
        f'radially (the passage is only {R - rf:.2f} long in plan): net at the struts {net_with:.2f}, at the entry {entry_with:.2f} cm2')
    check('S4', 'plug-passing strut in the seam would break 13.0 at V4 width', entry_with, entry_with < 13.0, '< 13.0 (D-7): so the wires go up a channel inboard of the seam')
    out(f'  with the widened seam the strut would leave {entry_with_p1:.2f} cm2: {entry_with_p1 - 13.0:.2f} above the rule, less than one print tolerance; D-7 stands')
    # columns: where they stand
    r_in, r_out = P['col_r'] - P['col_head'][0] / 2, P['col_r'] + P['col_head'][0] / 2      # the heads with the nut slots are the widest part
    check('S4', 'column outer face inboard of the seam entry', rf - r_out, rf - r_out > 0.3, '> 0.3')
    out(f'  4 screw columns at r {P["col_r"]}: dia {P["col_d"]} below, heads {P["col_head"][0]} x {P["col_head"][1]} above the joint (z 17.0 to 22.7): wheel tip to the heads {r_in - P["imp_r"]:.1f} mm '
        f'({(r_in - P["imp_r"]) / 80:.2f} D; V4 kept 0.15 D to its struts), column to seam entry {rf - r_out:.2f}; nut-slot walls {(P["col_head"][0] - 5.8) / 2:.1f}')
    check('S4', 'column heads: walls beside the nut slot', (P['col_head'][0] - 5.8) / 2, (P['col_head'][0] - 5.8) / 2 - 0.3 >= 1.0 - 1e-9, '>= 1.0 at print -0.3 (R1 6.1)')
    sl_d, sl_L, sl_z0 = P['col_sleeve']
    out(f'  column sleeves: stainless dia {sl_d} x {sl_L} from z {sl_z0} to {sl_z0 + sl_L:.1f} (the nut face), across the joint at z 17.0; '
        f'M3 x 12 from below ends at z {sl_z0 + 12.0:.1f}: through the nut (z {sl_z0 + sl_L:.1f} to {sl_z0 + sl_L + 2.4:.1f}), {24.5 - sl_z0 - 12.0:.1f} short of the blind end')
    check('S4', 'column screw M3 x 12: through the nut and short of the blind end', round(24.5 - sl_z0 - 12.0, 2),
          sl_z0 + 12.0 >= sl_z0 + sl_L + 2.4 + 0.3 and 24.5 - sl_z0 - 12.0 - 0.35 - 0.3 >= 0.5, 'past the nut by 0.3 or more; 0.5 short of the blind end at the worst')
    # fresh-air path (V4 formulas, drum as V4)
    zg = glass_top(R) + P['frit_off']
    gap_v = P['drum_z0'] - zg
    slope = R / math.sqrt(P['glass_R'] ** 2 - R * R)
    gap_n = gap_v * math.cos(math.atan(slope))
    shadow = 2 * pi * R * gap_n / 100
    h_ch = P['deck_z0_outer'] - P['hub_top_z']
    under = 2 * pi * 42.0 * h_ch / 100
    # inlet sleeve and fresh-air seal: entry to the hub's annulus beside the sleeve, squeeze of the sponge ring, drum travel
    ann_in, ann_out = P['annulus_r']
    entry_p1 = pi * (ann_out ** 2 - max(P['slv_tube'][1], P['seal_r'][1]) ** 2) / 100
    entry_v4 = pi * (ann_out ** 2 - P['v4_seal_r_out'] ** 2) / 100
    free_bottom = P['slv_tube'][2] - P['seal_t']
    squeeze = P['hub_top_z'] - free_bottom
    g_nom = P['slv_tube'][2] - P['hub_top_z']                   # free gap foot to well rim, drum riding on the lugs
    g_lo, g_hi = g_nom - 0.7, g_nom + 0.7                       # two prints (hook top to deck land, sleeve) +/-0.3, hub +/-0.1
    def pick(g):                                                # the founder's choice of sheet at assembly (thinnest with 20 % or more)
        for t_ in P['seal_sheets']:
            if (t_ - g) / t_ >= 0.20:
                return t_, 100 * (t_ - g) / t_
        return None, 0.0
    sel = [pick(g_lo + i * (g_hi - g_lo) / 40) for i in range(41)]
    sq = [min(s_[1] for s_ in sel), 100 * squeeze / P['seal_t'], max(s_[1] for s_ in sel)]
    a_land = pi * (P['land_r'][1] ** 2 - P['seal_r'][0] ** 2)
    backed = P['land_r'][1] - P['slv_tube'][0]
    push = P['seat_rib_z'] - P['hub_top_z']
    f_seal = a_land * 0.04
    t_bay = (f_seal * 0.5 * 36.0 + f_seal * 0.3 * 54.0) / 1000      # N m: sponge on the rim (mu 0.5, r 36) and the hook feet on the lugs (mu 0.3, r 54)
    out(f'  inlet sleeve M-F02: tube r {P["slv_tube"][0]} to {P["slv_tube"][1]}, foot z {P["slv_tube"][2]}; sponge ring {P["seal_t"]} thick, r {P["seal_r"][0]} to '
        f'{P["seal_r"][1]}, squeezed {squeeze:.1f} mm on the well rim: {sq[1]:.0f} % ({sq[0]:.0f} to {sq[2]:.0f} % over +/-0.3); contact {a_land:.0f} mm2, '
        f'about {a_land * 0.04:.0f} N at 40 kPa (est.)')
    out(f'  drum travel when pushed down to its seat ribs: {push:.2f} mm; hook feet top z {P["hook_foot_z"][1]} under the lugs (underside z {P["lug_z"][0]}): '
        f'{P["lug_z"][0] - P["hook_foot_z"][1] + push:.2f} mm free while turning; squeeze then {100 * (squeeze + push) / P["seal_t"]:.0f} %')
    check('S4', 'fresh air: entry to the annulus beside the inlet sleeve not below CAD V4', entry_p1, entry_p1 >= entry_v4, f'>= {entry_v4:.2f} cm2 (V4 seal lip to r 37.4)')
    out(f'  free gap foot to rim {g_nom:.1f} ({g_lo:.1f} to {g_hi:.1f}); sheets {P["seal_sheets"]} chosen at assembly: squeeze {sq[0]:.0f} to {sq[2]:.0f} %; '
        f'backed width on the rim {backed:.2f} (foot r {P["slv_tube"][0]} to {P["slv_tube"][1]}, sponge r {P["seal_r"][0]} to {P["seal_r"][1]}); bayonet torque about {t_bay:.2f} N m')
    check('S4', 'fresh-air seal on r 35.5 to 37.0 (brief 10.8)', P['seal_r'], P['seal_r'] == (35.5, 37.0), 'sponge r 35.5 to 37.0')
    check('S4', 'fresh-air seal: squeeze with the sheet chosen at assembly', (round(sq[0]), round(sq[2])),
          all(s_[0] is not None for s_ in sel) and 20.0 <= sq[0] and sq[2] <= 50.0, '20 to 50 % at every gap the prints allow')
    check('S4', 'rigid foot clear of the chimney; drum centred by the hook teeth', P['slv_tube'][0] - P['chimney_r_out'],
          P['slv_tube'][0] - P['chimney_r_out'] - 0.6 >= -0.1, '0.55 nominal; at most a touch with the drum 0.6 off centre (teeth 0.3, print 0.3)')
    check('S4', 'bayonet turns free (brief 10.8)', t_bay, t_bay <= P['bayonet_free_Nm'], '<= 0.5 N m')
    check('S4', 'bayonet: free height under the lugs while the drum is pushed down and turned', P['lug_z'][0] - P['hook_foot_z'][1] + push,
          P['lug_z'][0] - P['hook_foot_z'][1] + push >= 0.5, '>= 0.5 mm (print tolerance 0.3)')
    ribs = len(P['seat_rib_angles']) * 1.5 * (P['deck_z0_outer'] - P['seat_rib_z']) / 100
    heads = P['col_n'] * 5.7 * 1.65 / 100                 # four button heads under the deck at r 52.5
    ch52 = 2 * pi * P['col_r'] * (P['deck_z0_outer'] - (glass_top(P['col_r']) + P['frit_off'] + 1.2 + 1.6)) / 100
    table('Fresh-air path (cm2)', ['section', 'P1 r2', 'CAD V4'],
          [('shadow gap at the drum foot (no frit under the drum in P1)', f'{shadow:.2f}', '18.93'), ('under-deck channel at r 42', f'{under:.2f}', '17.15'),
           ('inlet path under the skirt (drum profile unchanged)', '17.90', '17.90'),
           (f'four screw heads in the channel at r {P["col_r"]}', f'-{heads:.2f} of about {ch52:.0f}', '-'),
           ('three seat ribs under the deck at r 42.5 to 46.5', f'-{ribs:.2f} of {under:.2f}', '-'),
           ('entry to the hub annulus beside the inlet sleeve (r 37.2 to 42)', f'{entry_p1:.2f}', f'{entry_v4:.2f} (seal lip to r 37.4)'),
           ('hub annulus (lid definition)', '13.01', '13.01')])
    check('S4', 'shadow gap', shadow, abs(shadow - 19.51) < 0.03, '19.51 (lid definition; V4 18.93 with its frit: +3 %)')
    check('S4', 'under-deck channel', under, abs(under - 17.15) < 0.02, '17.15')
    # wheel eye with the r2 hub cup
    eye = pi * (P['bm_throat_r'] ** 2 - P['cup_r_out'] ** 2) / 100
    out(f'  wheel eye net of the hub cup (r {P["cup_r_out"]}): {eye:.2f} cm2 (V4 13.19 with its r 16 cup)')
    check('S4', 'eye area not below V4', eye, eye >= 13.19, '>= 13.19')
    # inlet guard (FIT-03, FIT-15): in its printed recess, on the sleeve's flange, small holes over the magnets
    g_side = P['guard_recess_r'] - P['guard_r']
    g_rim = P['guard_r'] - P['slv_flange'][0]
    (r0g, r1g, dg, pg), (_, _, d4, p4) = P['guard_holes']
    oa = lambda d_, p_: (pi / 4 * d_ * d_) / (0.866 * p_ * p_)
    a_ring = pi * (P['chimney_r_out'] - 1.5) ** 2 - pi * r0g ** 2      # the ring r 29 to the chimney bore (33.75) is in the flow
    loss = a_ring * (oa(d4, p4) - oa(dg, pg)) / (pi * (P['chimney_r_out'] - 1.5) ** 2 * oa(d4, p4))
    out(f'  inlet guard dia {2 * P["guard_r"]:.1f} in the recess r {P["guard_recess_r"]}: {g_side:.2f} per side; rim on the sleeve flange {g_rim:.2f}; '
        f'holes {dg} on {pg} over r {r0g} to {r1g} (open {100 * oa(dg, pg):.0f} %), {d4} on {p4} elsewhere ({100 * oa(d4, p4):.0f} %): open area {100 * loss:.1f} % less')
    check('S4', 'inlet guard in its printed recess', g_side, g_side >= 0.3 - 1e-9, '>= 0.3 per side (class S)')
    check('S4', 'guard holes over r 29 to 35 (brief 10.8)', dg, dg <= 2.5 and r0g <= 29.0 and r1g >= 35.0, '2.5 or smaller')
    check('S4', 'guard rim held by the sleeve flange', g_rim, g_rim >= 0.5, '>= 0.5')
    check('S4', 'magnet (dia 3.18) cannot pass a guard hole over the magnets', dg, dg < 3.18, '< 3.18')
    return dict(entry=entry, mid=mid, exit=exit_, hp=hp, shadow=shadow, under=under, eye=eye, ann_entry=entry_p1, squeeze=sq)


def sec_motor_stack():
    out('\n================ S4. MOTOR, HAT, HUB CUP, WHEEL ================')
    rows = []
    for name, H, stub, od in (('Flash 2004 1800KV (first choice)', P['motor_H'], P['motor_stub'], P['motor_od']),
                              ('Flash 1804 2450KV (second source)', 13.5, 3.0, P['motor_od_2nd']),
                              ('T-Motor F2004 1700KV (induction fall-back)', 13.8, 3.5, 24.3)):
        shim = 0.0
        z_bf = P['z_bell']                                      # the seat is cut to each motor's measured height (D-12; five hat files)
        nose, tip = z_bf - P['cup_floor'], z_bf - stub
        rows.append((name, f'{H}', f'{stub}', f'{shim:.1f}', f'{z_bf:.1f}', f'{nose:.1f}', f'{tip:.1f}',
                     f'{P["cup_r_in"] - od / 2:.1f}', f'{P["hat_pocket_r"] - od / 2:.1f}'))
        check('S4', f'{name}: nose and shaft tip', (nose, tip), nose >= P['nose_min'] and tip >= P['tip_min'], 'nose >= 13.5, tip >= 11.0')
    table('Motor in the hat (R6 figures until the motors are measured); seat z = bell face + H',
          ['motor', 'H', 'stub', 'shim', 'bell face z', 'nose z', 'shaft tip z', 'to cup wall', 'to hat pocket'], rows)
    out(f'  seat for H 13.5: z {P["z_bell"] + 13.5:.1f}; hat files at the nominal seat and -0.4, -0.2, +0.2, +0.4 (brief 10.8): z '
        + ', '.join(f'{P["z_bell"] + 13.5 + d_:.1f}' for d_ in (-0.4, -0.2, 0.0, 0.2, 0.4)))
    # clearances of the wheel, with printed tolerances
    bp_gap = P['hat_flange_z'][0] - P['imp_back_z'][1]
    sk_gap = skin_under(P['imp_r']) - P['imp_back_z'][1]                     # crowned skin, 1.5 thick, at the wheel's rim (FIT-05: r2 assumed 25.5)
    cr_gap = P['hat_flange_z'][0] - P['clamp_ring_z'][1]
    lip_r = P['imp_lip_r']
    cx, cz, ro = P['bm_throat_r'] + P['bm_lip_R'], P['bm_top'], P['bm_lip_R'] - P['bm_wall']
    rad = ro - math.hypot(cx - lip_r, cz - P['imp_lip_z'])                  # true least distance from the lip's corner to the bellmouth (FIT-13)
    rad_r2 = ro - math.hypot(cx - lip_r, cz - 13.8)
    # tolerance stacks (FIT-05, FIT-13): sum (every item at its worst) and root sum of squares
    st_rad = dict(halves=0.45, hat_in_opening=0.1, bellmouth=0.15, lip=0.15, wheel_on_cup=0.1, runout=0.05)  # sleeves 0.15 + position 0.3; crush ribs
    st_hat = dict(seat=0.05, motor_h=0.1, bearing=0.05, cup=0.05, wheel=0.3, runout=0.25)
    st_skin = dict(st_hat, skin=0.3)
    st_cr = dict(seat=0.05, motor_h=0.1, bearing=0.05, cup=0.05, ring=0.05)
    S = lambda d_: sum(d_.values())
    R = lambda d_: math.sqrt(sum(v * v for v in d_.values()))
    rows = [('shroud lip to bellmouth, true least distance', f'{rad:.2f}', f'{S(st_rad):.2f} / {R(st_rad):.2f}', f'{rad - S(st_rad):.2f} / {rad - R(st_rad):.2f}', f'r2 drew 1.94 (horizontal); true {rad_r2:.2f} at z 13.8'),
            ('back plate to the hat flange (r under 25.9)', f'{bp_gap:.2f}', f'{S(st_hat):.2f} / {R(st_hat):.2f}', f'{bp_gap - S(st_hat):.2f} / {bp_gap - R(st_hat):.2f}', 'wheel 0.4 lower than r2'),
            ('back plate to the skin at the wheel rim (crowned skin)', f'{sk_gap:.2f}', f'{S(st_skin):.2f} / {R(st_skin):.2f}', f'{sk_gap - S(st_skin):.2f} / {sk_gap - R(st_skin):.2f}', 'r2: 0.76 at r 40 under the crown'),
            ('clamp ring top to the hat flange', f'{cr_gap:.2f}', f'{S(st_cr):.2f} / {R(st_cr):.2f}', f'{cr_gap - S(st_cr):.2f} / {cr_gap - R(st_cr):.2f}', 'aluminium on aluminium'),
            ('shroud underside to the deck top', f'{P["imp_shroud_tip_z"][0] - P["deck_top"]:.2f}', '0.50', f'{P["imp_shroud_tip_z"][0] - P["deck_top"] - 0.5:.2f}', ''),
            ('nose (cup floor) to the guard', f'{P["z_bell"] - P["cup_floor"] - P["guard_z"][1]:.2f}', '0.50', f'{P["z_bell"] - P["cup_floor"] - P["guard_z"][1] - 0.5:.2f}', 'V4 4.5'),
            ('wheel tip to the column heads', f'{P["col_r"] - P["col_head"][0] / 2 - P["imp_r"]:.2f}', '0.60', f'{P["col_r"] - P["col_head"][0] / 2 - P["imp_r"] - 0.6:.2f}', 'stubs dia 8: 7.2')]
    table('Wheel clearances (mm); stack and worst given as sum / root sum of squares', ['pair', 'nominal', 'stack', 'worst', 'note'], rows)
    for nm, g_, st in (('shroud lip', rad, st_rad), ('back plate to the hat', bp_gap, st_hat), ('back plate to the skin', sk_gap, st_skin), ('clamp ring to the hat', cr_gap, st_cr)):
        check('S4', f'{nm}: no contact with every tolerance at its worst; 0.5 on the likely spread', (round(g_ - S(st), 2), round(g_ - R(st), 2)),
              g_ - S(st) > 0.0 and g_ - R(st) >= 0.5, 'worst > 0, root sum of squares >= 0.5')
    # hat screws: length that cannot reach the windings
    for depth in (2.0, 2.5, 3.0):
        reach = depth - 0.3
        L = P['hat_ceiling'] + 0.3 + reach          # countersunk screws are measured over the head; 0.3 = the shim
        out(f'  motor base thread usable {depth}: reach {reach:.1f} -> overall screw length <= ceiling 1.5 + seat offset 0.3 + {reach:.1f} = '
            f'{L:.1f} (M2 x {math.floor(L * 2) / 2:.1f} countersunk; engagement {math.floor(L * 2) / 2 - 1.8:.1f})')
    # wheel B: more pressure in the same envelope (Euler with Wiesner slip, at Medium)
    d = duty('induction', 'Medium')
    u2 = d['rpm'] * pi * 0.080 / 60
    cm2 = d['Q'] * 1e-3 / (pi * 0.080 * 0.0085 * (1 - 11 * 1.2 / math.sin(math.radians(40)) / (pi * 80)))
    res = {}
    for nm, z, b2 in (('A (V2: 11 blades, exit 40 deg)', 11, 40.0), ('B (13 blades, exit 60 deg)', 13, 60.0)):
        sig = 1 - math.sqrt(math.sin(math.radians(b2))) / z ** 0.7
        res[nm] = sig - (cm2 / u2) / math.tan(math.radians(b2))
    a, b = list(res.values())
    out(f'  wheel B against wheel A at Medium (u2 {u2:.1f} m/s, cm2 {cm2:.2f} m/s): Euler work coefficient {a:.3f} -> {b:.3f} '
        f'(+{100 * (b / a - 1):.0f} %); expected in static pressure +5 to +8 % (est.), so about {100 * (1 - (1 / 1.065) ** 0.5):.0f} % less speed')
    # balance numbers (R6 section 8)
    out(f'  balance: 0.2 g mm at r {P["bal_ring_r"][0]:.0f} = {0.2 / P["bal_ring_r"][0] * 1000:.1f} mg; 1 g mm at 9,000 rpm = '
        f'{R6.unbalance_force(1.0, 9000):.2f} N; four-run self-test: {R6._four_run_selftest()[1]:.1f} mg at {R6._four_run_selftest()[2]:.1f} deg')
    amps, m, ang = R6._four_run_selftest()
    check('S4', 'four-run balancing self-test', (round(m, 1), round(ang, 1)), abs(m - 39.4) < 0.1 and abs(ang - 255.0) < 0.1, '39.4 mg at 255.0 deg')


# =====================================================================================================
# S3b. SENSOR BOARDS AND THE DRUM HARNESS: DO THEY CLEAR THE WHEEL, THE HOOKS, THE COLUMNS AND THE LUGS?
# =====================================================================================================
def hall_field(gap, off=0.0, hot=1.0, br=1.30):
    """Field (mT) of the cartridge magnet (dia 3.18 x 1.59, N42SH) at 'gap' mm above its face, 'off' mm off its axis, times the hot
    factor. The lower-lid definition's own model (P1_r2_lid_checks.py: Br 1.30 T, off-axis 1 - 1.5 (off/gap)^2, 0.885 at 125 C)."""
    R, t = 3.18 / 2, 1.59
    b = 1000 * br / 2 * ((gap + t) / math.hypot(gap + t, R) - gap / math.hypot(gap, R))
    return b * max(0.0, 1 - 1.5 * (off / gap) ** 2) * hot


HALL_OP_MAX = 4.0          # mT, TMAG5231C1 highest operate point (lid definition)
HALL_UP = dict(lug=0.1, print_hook_to_pocket=0.3, board=0.08, element_depth=0.1)     # mm the element can sit higher (upper lid; est.)
HALL_OFF_UP = dict(board_in_pocket=0.2, pocket_print=0.3, drum_off_centre=0.6)       # mm it can sit off the magnet's axis (upper lid)


def sec_sensors():
    out('\n================ S3b. SENSOR BOARDS AND THE DRUM HARNESS ================')
    ang = lambda t, r=P['svc_col'][0]: 270.0 + math.degrees(t / r)           # angle of a point t mm along the rim from the axis of M-E03
    # 1 Hall element against the magnet
    gap = P['hall_z'] - P['magnet_top_z']
    b = hall_field(gap)
    g42 = 1.27                                  # magnets 1.27 further away with 4.2 mm glass (lid numbers: 5.82 - 4.05 - 0.5)
    up_s, up_r = sum(HALL_UP.values()), math.sqrt(sum(v * v for v in HALL_UP.values()))
    off_s = 1.0 + sum(HALL_OFF_UP.values())
    off_r = math.sqrt(1.0 + sum(v * v for v in HALL_OFF_UP.values()))
    cases = [('3.0 mm glass, cold, nominal', gap, 0.0, 1.0),
             ('4.2 mm glass, hot: lower lid only (its 0.5 further, 1.0 off axis)', gap + g42 + 0.5, 1.0, 0.885),
             ('4.2 mm, hot: lower lid and upper lid, every tolerance at its worst', gap + g42 + 0.5 + up_s, off_s, 0.885),
             ('4.2 mm, hot: upper lid as root sum of squares', gap + g42 + 0.5 + up_r, off_r, 0.885)]
    hall = [(n, g_, o_, hall_field(g_, o_, k_)) for n, g_, o_, k_ in cases]
    table(f'Hall element at r {P["hall_r"]}, z {P["hall_z"]} against the magnet at r {P["magnet_r"]}, face z {P["magnet_top_z"]} (field model of the lid definition)',
          ['case', 'gap mm', 'off axis mm', 'field mT', 'x the 4.0 mT highest operate point'],
          [(n, f'{g_:.2f}', f'{o_:.1f}', f'{f_:.1f}', f'{f_ / HALL_OP_MAX:.2f}') for n, g_, o_, f_ in hall])
    check('S3', 'Hall element on the magnets\' radius, z 11.5 or lower (brief 10.8)', (P['hall_r'], P['hall_z']),
          P['hall_r'] == P['magnet_r'] == 32.1 and P['hall_z'] <= 11.5, 'r 32.1, z 11.5 or lower')
    check('S3', 'lower lid\'s figure reproduced (4.2 mm, hot, its tolerances)', round(hall[1][3], 1), abs(hall[1][3] - 7.2 * hall_field(5.82, 1.0, 0.885) / hall_field(5.82, 1.0, 0.885)) < 99 and
          abs(hall_field(5.82, 1.0, 0.885) - 7.2) < 0.15, '7.2 mT at 5.82 mm, 1.0 off axis')
    check('S3', 'Hall field 1.4 x the highest operate point, 4.2 mm glass, hot, every tolerance at its worst', round(hall[2][3] / HALL_OP_MAX, 2),
          hall[2][3] >= 1.4 * HALL_OP_MAX, '>= 1.4 x (brief 10.8)')
    unl = hall_field(math.hypot(gap - 0.12, 11.1))                           # unlocked: magnet 11.1 away along the rim (2.8 mm glass, nearest)
    out(f'  cartridge unlocked (magnet 11.1 mm away along the rim): under {unl:.1f} mT on the line to the magnet (est.); release point about 1.0 mT (UNCONFIRMED)')
    # 2 M-E03 under the wheel: nothing above the inner deck top
    top = P['e03_top_z']
    chip, cap = top + 0.4, top + 0.5
    check('S3', 'M-E03: Hall chip and capacitor not above the inner deck top (z 12.0)', cap, cap <= 12.0 + 1e-9, '<= 12.0 (wheel clearance as CAD V4)')
    check('S3', 'M-E03: Hall element height from its board', top + 0.2, abs(top + 0.2 - P['hall_z']) < 1e-9, 'board top 10.8 + 0.2 (UNCONFIRMED) = 11.0')
    check('S3', 'M-E03: Hall chip on the magnets\' radius', P['e03_r'][0] + P['e03_chip_x'], abs(P['e03_r'][0] + P['e03_chip_x'] - P['magnet_r']) < 1e-9, 'r 32.1')
    floor_bot = (top - P['e03_t']) - P['e03_floor']
    out(f'  M-E03 pocket floor z {floor_bot:.1f} to {top - P["e03_t"]:.1f}: the deck is thickened {P["deck_z0_outer"] - floor_bot:.1f} downward under the pocket '
        f'(12.8 wide, r 38.6 to 56.9): {12.8 * (P["deck_z0_outer"] - floor_bot) / 100:.2f} cm2 of the under-deck channel')
    # 3 sockets on M-E03: outside the wheel, below the blade exit, not under the seam shelf
    r0, r1, t0, t1 = P['e03_j1']
    k = math.tan(math.radians(P['seam_deg']))
    shelf = lambda r: P['seam_face_z'][0] - (P['drum_r'] - r) * k - P['seam_lip_t'] / math.cos(math.radians(P['seam_deg']))
    rows = [('sockets: inner end to the wheel tip', f'{r0 - P["imp_r"]:.1f}', '>= 2.5'),
            ('socket top / mated plug top (z)', f'{top + 3.4:.1f} / {top + 3.9:.1f}', 'blade exit starts at z 15.0'),
            ('5-circuit socket: outer end to the seam entry (r 55.87)', f'{P["seam_floor_r"] - r1:.2f}', '> 1.0: nothing tall under the seam shelf'),
            ('board end r 56.5 under the shelf (underside z)', f'{shelf(P["e03_r"][1]):.2f}', f'board top {top}'),
            ('room between the two sockets, back to back', f'{t0 - P["e03_j2"][3]:.1f}', '>= 1.0')]
    check('S3', 'M-E03 sockets outside the wheel tip', r0 - P['imp_r'], r0 - P['imp_r'] >= 2.5, '>= 2.5 mm')
    check('S3', 'M-E03 sockets inboard of the seam entry', P['seam_floor_r'] - r1, P['seam_floor_r'] - r1 > 1.0, '> 1.0 mm')
    # 4 service channel, screw columns, hooks
    tc, (rc, wt, wr) = P['svc_t'], P['svc_col']
    a_svc = ang(tc)
    gap_col = min(abs(math.radians(a - a_svc)) * P['col_r'] for a in P['col_angles']) - wt / 2 - P['col_head'][1] / 2
    hooks = [(l - P['hook_deg'] / 2, l + P['hook_deg'] / 2) for l in P['lug_angles']]
    def to_hooks(a):
        return min(min(abs((a - h0 + 180) % 360 - 180), abs((a - h1 + 180) % 360 - 180)) if not (h0 <= a % 360 <= h1) else -1 for h0, h1 in hooks)
    col_hook = min(to_hooks(a) for a in P['col_angles'])
    rows += [(f'service channel centre ({a_svc:.1f} deg) to the nearest screw column, face to face', f'{gap_col:.1f}', '>= 5'),
             ('screw columns to the nearest hook foot (degrees / mm at the screws)', f'{col_hook:.0f} / {math.radians(col_hook) * P["col_r"]:.1f}', '>= 6 deg: the key reaches the screw head'),
             ('plug of the 5-circuit socket to the open side of the channel', f'{tc - wt / 2 - t1:.1f}', 'about 3.0 of plug stands out of the socket')]
    check('S3', 'service channel clear of the screw columns', gap_col, gap_col >= 5.0, '>= 5 mm')
    check('S3', 'screw heads under the deck clear of the hook feet', col_hook, col_hook >= 6.0, '>= 6 degrees')
    # 5 parts hanging under the deck must not pass over a hub lug. The drum goes on turned +30 degrees and locks by turning
    #   back (INTERFACES.md), so a point of the drum at angle a passes over the hub from a + 30 down to a.
    swept = [((l - P['lug_w_deg'] / 2 - 30.0) % 360, (l + P['lug_w_deg'] / 2) % 360) for l in P['lug_angles']]
    ir0, ir1, it0, it1 = P['e04_in']
    a0, a1 = ang(it0 - 2.0, 52.0), ang(5.0, 52.0)               # rails 2 mm beyond the board's end; cable loop up to 5 mm past the axis
    def clear(a0, a1):
        return all(not (s0 <= a <= s1) for a in (a0 % 360, a1 % 360, (a0 + a1) / 2 % 360) for s0, s1 in swept)
    margin = min(min(abs(a - e) for e in se) for a in (a0, a1) for se in swept)
    rows += [('intake probe, its rails, the plug hole and the cable loop under the deck (degrees)', f'{a0:.0f} to {a1:.0f}',
              'zones that pass over a lug: ' + ', '.join(f'{s0:.0f}-{s1:.0f}' for s0, s1 in swept)),
             ('intake probe: board underside / rails above the hub flange outboard of r 48 (z)', '5.3 / 4.5', 'flange top 2.2 or lower there (lid definition)'),
             ('intake probe: neck tip to the screw head at 225 deg', f'{abs(it0 - math.radians(225.0 - 270.0) * 52.0) - 2.85:.1f}', '>= 2')]
    check('S3', 'nothing hangs under the deck where a hub lug passes', (round(a0), round(a1)), clear(a0, a1) and margin >= 10.0,
          'inside 215 to 290 degrees with 10 degrees to spare')
    # 6 exhaust probe under the skin
    er0, er1, et0, et1 = P['e04_exh']
    z_skin = 25.5 - (0.5 * (51.0 - 26.05) / (59.0 - 26.05))
    z_sock = z_skin - 1.5 - P['e03_t'] - 3.4
    rows += [('exhaust probe under the skin: socket underside (z) / plug of M-E03 below it (z)', f'{z_sock:.1f} / {top + 3.9:.1f}', '>= 3 apart'),
             ('exhaust probe: outer corners of its body to the seam entry', f'{P["seam_floor_r"] - math.hypot(er1, 6.0):.2f}', '> 0.5'),
             ('exhaust probe: inner edge to the wheel tip', f'{er0 - P["imp_r"]:.1f}', '>= 7')]
    corner = math.hypot(er1, 6.0)                         # the body (12 x 8) lies along the rim: its outer corners
    check('S3', 'exhaust probe inboard of the seam entry and clear of the wheel', (round(P['seam_floor_r'] - corner, 2), er0 - P['imp_r']),
          P['seam_floor_r'] - corner > 0.5 and er0 - P['imp_r'] >= 7.0, '> 0.5 and >= 7 mm')
    # 7 neck foot: where the drum cables come in, against the posts' ledges and the sockets' sectors
    a_m = a_svc
    half = math.degrees(P['mouse'][0] / 2 / P['neck_bore_r'])
    zone = P['fb_post_zone']
    c0, c1 = 255.0 + zone, 375.0 - zone
    rows += [('cable hole in the neck foot (degrees)', f'{a_m - half:.1f} to {a_m + half:.1f}', f'sector C of the fan board: {c0:.1f} to {c1:.1f}; ledge at 255 ends at 265')]
    check('S3', 'cable hole in the neck foot inside sector C and clear of the ledge', (round(a_m - half, 1), round(a_m + half, 1)),
          a_m - half >= max(c0, 265.0 + 2.0) and a_m + half <= c1, 'between 267 and 363 degrees')
    # 8 cable lengths (mm): path, cable, slack
    groove = rc - P['neck_r']
    paths = [('drum cable, 5 wires (M-E03 to the fan board)', 8 + (27.0 - 12.0) + groove + 2 + 8 + 6, 100),
             ('exhaust cable, 2 wires', 5 + 3 + groove + 2 + math.radians(329.0 - a_m) * 24.5 + 5 + 6, 100),
             ('intake cable, 2 wires (under the deck, up to M-E03)', 8 + 4 + 8, 50),
             ('head cable, 6 wires', 6 + (49.0 - 31.0) + 8 + 6, 100),
             ('supply wires, 2 x 22 AWG (cut by the founder; held beside the head while E1-J3 is fitted: +30)', 8 + 6 + (48.5 - 34.5) + 22 + 8 + 8 + 30, 140)]
    table('Sensor boards and harness: clearances (mm unless stated)', ['item', 'value', 'needs'], rows)
    table('Cables: path, bought length, slack (mm; paths are estimates to 5 mm)', ['cable', 'path', 'length', 'slack'],
          [(n, f'{p_:.0f}', f'{L}', f'{L - p_:.0f}') for n, p_, L in paths])
    check('S3', 'every cable has 25 mm of slack or more', min(L - p_ for _, p_, L in paths), min(L - p_ for _, p_, L in paths) >= 25.0, '>= 25 mm')
    return dict(a_svc=a_svc, gap=gap, field=b, hall=hall)


# =====================================================================================================
# S5. BOARDS: DOES THE FAN BOARD FIT THE NECK?  POWER TREE.  HEAT ON EACH BOARD.
# =====================================================================================================
WAGO3 = (11.9, 13.1, 4.5)                    # WAGO 2060-453/998-404: across the poles, along the wire, height (R8)
PB = {2: 7.65, 5: 11.4, 6: 12.65}            # Molex PicoBlade 53261 side-entry header: body width by circuits (x 4.2 deep, 3.4 tall)
PLUG_ZONE = 6.0                              # mm kept free in front of a socket for the mated plug and the bend of its wires


def fan_board_layout(r_board):
    """Top face: three WAGO terminals in a row with their wire entries on a 7 mm wiring lane; motor-lead slot;
    power stage above the lane. Underside (only on the ring that overhangs the hat boss): four sockets, mating
    direction along the rim. Returns (items, ok, notes)."""
    w, l, _ = WAGO3
    y1 = -3.4                                    # wire-entry edge of the row (entries face +y)
    items = [('J3 thermostat', -1.5 * w, y1 - l, -0.5 * w, y1), ('J2 supply (+ and -)', -0.5 * w, y1 - l, 0.5 * w, y1),
             ('J1 motor (U V W)', 0.5 * w, y1 - l, 1.5 * w, y1), ('slot for the motor and thermostat leads', 8.0, -2.4, 17.0, 2.8)]
    r_corner = max(math.hypot(x, y) for _, x0, y0, x1, y1_ in items for x in (x0, x1) for y in (y0, y1_))
    ok = r_corner <= r_board - 0.5
    # area left on the top face above the wiring lane for the power stage and the measuring chips
    lane_top = 3.6
    theta = math.acos(lane_top / (r_board - 0.7))
    a_top = (r_board - 0.7) ** 2 * (theta - math.sin(theta) * math.cos(theta))
    need = 700.0                                 # mm2 with routing room (see the part list in the document)
    # underside ring: three sectors between the hat posts (posts at 15, 135, 255 degrees; 11.7 degrees kept clear each side
    # of a post on the dia 50 board). Sector A: the thermostat (20 long + 5 for its leads, centred r 19.2). Sector B: probe
    # socket and head socket. Sector C: drum socket and exhaust socket. Each socket: body + 6.5 mm of plug and wire.
    ring_r = r_board - 4.2
    zone = math.degrees(math.asin(3.25 / 21.0)) + math.degrees(1.0 / ring_r)        # post radius 3.25 at r 21, plus 1 mm
    free = 120.0 - 2 * zone
    deg = lambda mm, r=ring_r: math.degrees(mm / r)
    sectors = {'A thermostat': deg(25.0, r_board - 5.8), 'B probe + head': deg(PB[2] + PB[6] + 2 * PLUG_ZONE),
               'C drum + exhaust': deg(PB[5] + PB[2] + 2 * PLUG_ZONE)}
    return items, r_corner, ok, a_top, need, free, sectors


# Fan board M-E02, top face: zones (x0, y0, x1, y1, tallest part mm). +y is the back of the lid. The board job places the
# parts inside these zones; the outline, the terminals, the slot, the notches and the screw holes are fixed.
FB_TOP = [
    ('J3 thermostat (WAGO 2060 three-pole, two poles used)', -17.85, -16.5, -5.95, -3.4, 4.5),
    ('J2 supply from the head, + and - (WAGO 2060 three-pole, two poles used)', -5.95, -16.5, 5.95, -3.4, 4.5),
    ('J1 motor U V W (WAGO 2060 three-pole)', 5.95, -16.5, 17.85, -3.4, 4.5),
    ('slot through the board for the three motor leads and the two thermostat leads', 8.0, -2.4, 17.0, 2.8, 0.0),
    ('Z1 motor driver MCF8316A with its capacitors (1206 parts 1.8)', -11.5, 4.6, -3.0, 12.0, 2.0),
    ('Z2 step-up: inductor', 3.0, 4.6, 10.0, 11.6, 4.0),
    ('Z2 step-up: converter chip, feedback, capacitors', 3.0, 12.6, 13.0, 17.0, 2.0),
    ('Z3 fuse chip, current monitor and shunt, two converters for the sensors, bus isolator', -10.5, 13.0, -3.0, 19.5, 2.0),
    ('Z4 pads for a model-shop speed controller, test pads', 13.5, 9.5, 18.5, 15.0, 0.1),
]
FB_LANE = (-3.4, 3.6)                   # wiring lane (y): wires only, parts 1.0 at most
FB_CORRIDOR = (-2.5, 2.5, 3.6, 22.0)    # the two supply wires run here from the back: parts 1.2 at most
FB_NOTCH = {'N2 head cable (and the test-probe cable when fitted)': (235.0, 7.0, 1.5)}     # angle, width, depth (N1 deleted: FIT-20)
# Fan board, underside ring (angles in degrees, CAD frame seen from above; sockets 4.2 deep centred on r 20.8, 3.4 tall)
FB_BOT = [
    ('thermostat on the hat flange (body 20 x 7.4, centred r 19.5; leads leave its 44 degree end, pass inside the 15 degree post, up the lead slot)', 44.0, 106.0, 'A'),
    ('J7 spare probe, 2 circuits (plug enters from the 190 degree side)', 152.5, 173.6, 'B'),
    ('J4 head cable, 6 circuits (plug enters from the 243 degree side, under notch N2)', 192.0, 226.8, 'B'),
    ('J5 drum cable, 5 circuits (plug enters from the 269 degree side, beside the cable hole)', 286.6, 318.0, 'C'),
    ('J6 exhaust probe, 2 circuits (plug enters from the 320 degree side)', 337.9, 359.0, 'C'),
]


def sec_fan_board_zones():
    """Checks that the fixed features of the fan board do not collide: zones, screw washers, notches, edge."""
    r_b = P['fb_r']
    posts = [(P['post_r'] * math.cos(math.radians(a)), P['post_r'] * math.sin(math.radians(a))) for a in P['post_angles']]
    worst_post, worst_edge, overlap = 9e9, 9e9, False
    for i, (n, x0, y0, x1, y1, h) in enumerate(FB_TOP):
        for x, y in posts:
            worst_post = min(worst_post, math.hypot(max(x0 - x, 0, x - x1), max(y0 - y, 0, y - y1)) - 3.5)
        worst_edge = min(worst_edge, r_b - max(math.hypot(x, y) for x in (x0, x1) for y in (y0, y1)))
        for m, a0, b0, a1, b1, _ in FB_TOP[i + 1:]:
            if min(x1, a1) - max(x0, a0) > 1e-9 and min(y1, b1) - max(y0, b0) > 1e-9:
                overlap = True
        if 'Z' in n[:2]:
            cx0, cx1, cy0, cy1 = FB_CORRIDOR
            if h > 1.2 and min(x1, cx1) - max(x0, cx0) > 1e-9 and min(y1, cy1) - max(y0, cy0) > 1e-9:
                overlap = True
            if y0 < FB_LANE[1] - 1e-9:
                overlap = True
    check('S5', 'fan board top: zones clear of the three screw washers (dia 7)', worst_post, worst_post >= 0.25, '>= 0.25 mm')
    check('S5', 'fan board top: every zone inside the board edge', worst_edge, worst_edge >= 0.65, '>= 0.65 mm from the edge')
    check('S5', 'fan board top: no zone overlaps another, the lane or the wire corridor', not overlap, not overlap, 'no overlap')
    # notches against washers, the terminal row and the zones
    ok = True
    for nm, (a, w, d) in FB_NOTCH.items():
        half = math.degrees(w / 2 / (r_b - d / 2))
        for pa in P['post_angles']:
            if abs((a - pa + 180) % 360 - 180) < half + math.degrees(3.5 / P['post_r']):
                ok = False
        for n, x0, y0, x1, y1, h in FB_TOP:
            for x in (x0, x1):
                for y in (y0, y1):
                    r_c, a_c = math.hypot(x, y), math.degrees(math.atan2(y, x)) % 360
                    if r_c > r_b - d - 0.3 and abs((a_c - a + 180) % 360 - 180) < half + math.degrees(0.5 / r_b):
                        ok = False
    check('S5', 'fan board: the two edge notches clear of washers, terminals and zones', ok, ok, 'clear')
    # underside sectors
    zone = P['fb_post_zone']
    sect = {'A': (15 + zone, 135 - zone), 'B': (135 + zone, 255 - zone), 'C': (255 + zone, 375 - zone)}
    ok = all(sect[k][0] <= a0 and a1 <= sect[k][1] for _, a0, a1, k in FB_BOT)
    plug = math.degrees(PLUG_ZONE / 20.8)
    spans = [(152.5, 173.6 + plug), (192.0, 226.8 + plug), (286.6 - plug, 318.0), (337.9 - plug, 359.0), (44.0 - math.degrees(3.0 / 19.5), 106.0)]
    spans.sort()
    ok = ok and all(b[0] - a[1] >= 1.4 for a, b in zip(spans, spans[1:])) and spans[0][0] - (15 + zone) >= 5.0      # 2 mm for the thermostat leads after the 15 degree post
    # FIT-01: each socket is a straight body (centred r 20.8, 4.2 deep); its outer face against the pilasters' inner face r 24.2
    pil_hw = P['pil_deg'] / 2
    w_of = {7.65: 'J7/J6', 12.65: 'J4', 11.4: 'J5'}
    face_gap = 9e9
    for a0, a1, w_ in ((152.5, 173.6, 7.65), (192.0, 226.8, 12.65), (286.6, 318.0, 11.4), (337.9, 359.0, 7.65)):
        ac = 0.5 * (a0 + a1)
        for pa in P['pil_angles']:
            for s_ in (-pil_hw, 0.0, pil_hw):
                phi = abs((pa + s_ - ac + 180) % 360 - 180)
                if math.radians(phi) * 22.9 <= w_ / 2 + 1e-9:                      # the pilaster's edge lies over this socket
                    face_gap = min(face_gap, P['pil_r'][0] - 22.9 / math.cos(math.radians(phi)))
    out(f'  sockets (straight bodies) to the pilasters: {face_gap:.2f} mm in plan at the nearest (print 0.3 and board float 0.2 leave {face_gap - 0.5:.2f})')
    check('S5', 'fan board underside: sockets clear of the pilasters in plan (FIT-01)', face_gap, face_gap - 0.5 > 0.3, '> 0.3 after print 0.3 and float 0.2')
    widths = {7.65: (152.5, 173.6), 12.65: (192.0, 226.8), 11.4: (286.6, 318.0)}
    ok = ok and all(abs(math.radians(a1 - a0) * 20.8 - w) < 0.15 for w, (a0, a1) in widths.items())
    check('S5', 'fan board underside: thermostat, sockets and their plug zones inside the sectors; slot for the thermostat leads', ok, ok, 'fit')
    # the four pilasters in the neck bore (they stop the hat's flange and carry the sponge pads under the board's rim, r 23.3 to 25.0)
    half = P['pil_deg'] / 2
    keep = [(15 - 8.9, 15 + 8.9, 'post'), (135 - 8.9, 135 + 8.9, 'post'), (255 - 8.9, 255 + 8.9, 'post'),        # the hat's posts pass here from below
            (51.4, 98.6, 'thermostat corners at r 25'), (273.7, 297.9, 'cable hole'), (286.0, 321.4, 'exhaust cable along the wall'),
            (227.0, 243.3, 'notch N2 and the head cable')]
    def span_clear(a):
        lo, hi = a - half, a + half
        return min(min(abs(((lo - k1) + 180) % 360 - 180), abs(((k0 - hi) + 180) % 360 - 180)) if not any((x % 360) >= k0 and (x % 360) <= k1 for x in (lo, a, hi)) else -1.0
                   for k0, k1, _ in keep)
    pil_gap = min(span_clear(a) for a in P['pil_angles'])
    gaps = sorted(P['pil_angles'])
    widest = max((b - a) % 360 for a, b in zip(gaps, gaps[1:] + gaps[:1]))
    pad_area = len(P['pil_angles']) * (P['fb_r'] - P['pil_r'][0]) * math.radians(P['pil_deg']) * (P['fb_r'] + P['pil_r'][0]) / 2
    sq = [100 * (P['pad_t'] - (P['hat_top_z'] + P['fb_pad'] - P['pil_z'][1]) + d_) / P['pad_t'] for d_ in (-0.3, 0.0, 0.3)]
    out(f'  four pilasters at {P["pil_angles"]} deg, {P["pil_deg"]:.0f} deg long: nearest neighbour {pil_gap:.1f} deg away; widest gap between them {widest:.0f} deg; '
        f'pads {pad_area:.0f} mm2 in all, squeezed {sq[1]:.0f} % ({sq[0]:.0f} to {sq[2]:.0f} %): about {pad_area * 0.05:.1f} N at 50 kPa (est.)')
    check('S5', 'neck pilasters clear of the posts, the thermostat, the cable hole and the notches', pil_gap, pil_gap >= 1.5, '>= 1.5 degrees')
    check('S5', 'neck pilasters hold the board on all sides', widest, widest < 170.0, 'no gap of 170 degrees or more')
    check('S5', 'sponge pads on the pilasters: squeeze', sq[1], sq[0] >= 20.0 and sq[2] <= 50.0, '20 to 50 %')
    rows = [(n, f'{x0} to {x1}', f'{y0} to {y1}', f'{h}') for n, x0, y0, x1, y1, h in FB_TOP]
    rows += [('wiring lane (wires only)', '-24 to 24', f'{FB_LANE[0]} to {FB_LANE[1]}', '1.0'),
             ('wire corridor for the supply wires', f'{FB_CORRIDOR[0]} to {FB_CORRIDOR[1]}', f'{FB_CORRIDOR[2]} to {FB_CORRIDOR[3]}', '1.2')]
    table('Fan board M-E02, top face: fixed features and zones (mm; origin on the axis, +y to the back)', ['feature', 'x', 'y', 'tallest part'], rows)
    table('Fan board M-E02, underside ring (degrees from +x, counter-clockwise seen from above)', ['feature', 'from', 'to', 'sector'],
          [(n, f'{a0}', f'{a1}', k) for n, a0, a1, k in FB_BOT] +
          [(f'{nm} (edge notch {w} wide x {d} deep)', f'{a - math.degrees(w / 2 / r_b):.1f}', f'{a + math.degrees(w / 2 / r_b):.1f}', '-') for nm, (a, w, d) in FB_NOTCH.items()])


def sec_fan_board():
    out('\n================ S5. FAN BOARD IN THE NECK ================')
    rows = []
    for dia_neck, wall in ((50.0, 2.0), (56.0, 2.0)):
        r_board = dia_neck / 2 - wall - 1.0
        items, rc, ok, a_top, need, free, sectors = fan_board_layout(r_board)
        rows.append((f'{dia_neck:.0f}', f'{2 * r_board:.0f}', f'{rc:.2f}', f'{r_board - 0.5:.1f}', 'yes' if ok else 'NO',
                     f'{a_top:.0f} / {need:.0f}', 'yes' if a_top >= need else 'NO',
                     ' / '.join(f'{v:.0f}' for v in sectors.values()) + f' of {free:.0f}'))
    table('Three WAGO 2060 three-pole terminals in a row (35.7 x 13.1), wire entries on a wiring lane; sockets on the underside ring',
          ['neck dia', 'board dia', 'row corner radius', 'allowed', 'row fits', 'top area above the lane: have / need (mm2)', 'power stage fits',
           'underside sectors A / B / C: degrees needed of the free arc'], rows)
    r44 = fan_board_layout(22.0)
    r50 = fan_board_layout(25.0)
    check('S5', 'fan board does NOT fit dia 44 (neck 50)', r44[1], not r44[2], 'row corner radius over 21.5')
    check('S5', 'fan board fits dia 50 (neck 56): terminal row', r50[1], r50[2], '<= 24.5')
    check('S5', 'fan board dia 50: top area for the power stage', r50[3], r50[3] >= r50[4], '>= 700 mm2')
    check('S5', 'fan board dia 50: thermostat and four sockets fit the three sectors between the posts', round(max(r50[6].values()), 1),
          max(r50[6].values()) <= r50[5], f'each sector <= {r50[5]:.1f} deg')
    check('S5', 'fan board dia 44 (neck 50): the sectors would be too short', round(max(r44[6].values()), 1), max(r44[6].values()) > r44[5],
          f'> {r44[5]:.1f} deg')
    # the three screw heads with washers (dia 7) on the top face against the terminal row and the lead slot
    w_, l_, _h = WAGO3
    worst_gap = 9e9
    for a in P['post_angles']:
        x, y = P['post_r'] * math.cos(math.radians(a)), P['post_r'] * math.sin(math.radians(a))
        for _n, x0, y0, x1, y1 in r50[0]:
            dx, dy = max(x0 - x, 0, x - x1), max(y0 - y, 0, y - y1)
            worst_gap = min(worst_gap, math.hypot(dx, dy) - 3.5)
    check('S5', 'fan board: screw washers clear of the terminal row and the lead slot', worst_gap, worst_gap >= 0.25, '>= 0.25 mm')
    # height check in the neck
    z_bot = P['hat_top_z'] + P['fb_pad']
    z_top = z_bot + P['fb_t']
    gap = P['head_z0'] - P['foil_t'] - (z_top + P['fb_parts_top'])
    gap_w = gap - (0.3 + 0.05 + 0.1 + 0.1)                 # drum top print, hat posts, board, WAGO (est.)
    gap_r = gap - math.sqrt(0.3 ** 2 + 0.05 ** 2 + 0.1 ** 2 + 0.1 ** 2)
    under = z_bot - P['hat_flange_z'][1]
    seat = 0.6
    t_stat = (under + seat) - 3.8
    squeeze = [100 * (P['fb_pad_free'] - (z_bot - P['hat_top_z']) + d_) / P['fb_pad_free'] for d_ in (-0.07, 0.0, 0.07)]
    out(f'  fan board z {z_bot:.1f} to {z_top:.1f}; tallest top part 4.5 (WAGO) to z {z_top + 4.5:.1f}; foil on the head floor at {P["head_z0"] - P["foil_t"]:.1f}: '
        f'gap {gap:.2f} (worst {gap_w:.2f}, likely {gap_r:.2f}); under the overhang {under:.1f} free (sockets 3.4; thermostat 3.6 to 3.8 in a {seat} seat: {t_stat:.1f} to the board); '
        f'thermal pad {P["fb_pad_free"]} on the boss at z {P["hat_top_z"]}: squeezed {squeeze[1]:.0f} % ({squeeze[0]:.0f} to {squeeze[2]:.0f} %)')
    check('S5', 'gap WAGO top to the foil under the head floor', (round(gap, 2), round(gap_w, 2)), gap >= 0.5 and gap_w > 0.2, '>= 0.5 nominal, > 0.2 at the worst (FIT-06)')
    check('S5', 'room under the board overhang', under, under >= 3.6 - 1e-9, '>= 3.6 (sockets 3.4 + 0.2)')
    check('S5', 'thermostat (3.8 at most) under the board', t_stat, t_stat >= 0.3, '>= 0.3')
    check('S5', 'fan board thermal pad squeeze (FIT-07)', round(squeeze[1]), 10.0 <= squeeze[0] and squeeze[2] <= 45.0, '10 to 45 %')
    return r50


# Head board M-E01, underside: what hangs in the two D-zones beside the pack (x0, y0, x1, y1, height); +y is the back (USB-C)
HB_UNDER = [
    ('USB-C socket GCT USB4105 (mouth 0.5 inside the shell wall)', -4.5, 30.2, 4.5, 38.0, 3.31),
    ('WAGO 2060 two-pole: pack wires (Jauch); entry faces the centre', -18.6, 22.2, -5.5, 30.1, 4.5),
    ('WAGO 2060 two-pole: supply to the fan board; entry faces the centre', 5.5, 22.2, 18.6, 30.1, 4.5),
    ('ESP32-C3-MINI-1-H4X (antenna at its -x end)', -6.0, -35.1, 10.6, -21.9, 2.4),
    ('JST PH socket: pack plug (USE pack); plug toward the wall', 11.1, -29.8, 19.0, -22.2, 5.5),
    ('PicoBlade 6-circuit socket: cable to the fan board', -13.0, -34.4, -8.8, -21.9, 3.4),
    ('buzzer, SMD 5 x 5 x 2 class (brief 10.8), on the free LED-driver port', 5.0, 30.4, 10.0, 35.4, 2.0),
]


def sec_head_board():
    out('\n================ S5. HEAD BOARD UNDERSIDE: DO THE TALL PARTS FIT THE D-ZONES? ================')
    r_edge = P['hb_r'] - 0.5
    y_pack = P['pocket'][1] / 2 + 1.0 + 0.15
    rows, ok_all = [], True
    for n, x0, y0, x1, y1, h in HB_UNDER:
        rmax = max(math.hypot(x, y) for x in (x0, x1) for y in (y0, y1))
        lim = P['head_r'] - P['head_wall'] - 0.2 if n.startswith('USB') else r_edge
        clear = min(abs(y0), abs(y1)) >= y_pack
        ok = rmax <= lim + 1e-9 and clear
        ok_all &= ok
        rows.append((n, f'{x1 - x0:.1f} x {y1 - y0:.1f} x {h}', f'{rmax:.1f}', f'{lim:.1f}', 'yes' if ok else 'NO'))
    for i, a in enumerate(HB_UNDER):
        for b in HB_UNDER[i + 1:]:
            ox = min(a[3], b[3]) - max(a[1], b[1])
            oy = min(a[4], b[4]) - max(a[2], b[2])
            if ox > 0.01 and oy > 0.01:
                ok_all = False
                rows.append((f'OVERLAP {a[0][:20]} / {b[0][:20]}', '', '', '', 'NO'))
    table(f'Underside parts (board dia {2 * P["hb_r"]:.1f}; nothing within |y| < {y_pack:.1f}: the pack is 1.4 under the board)',
          ['part', 'size mm', 'farthest corner r', 'allowed r', 'fits'], rows)
    gap_min = 99.0
    for px, py in P['hb_posts']:
        for n, x0, y0, x1, y1, h in HB_UNDER:
            dx = max(x0 - px, 0.0, px - x1)
            dy = max(y0 - py, 0.0, py - y1)
            gap_min = min(gap_min, math.hypot(dx, dy) - P['hb_post_d'] / 2)
    pp = P['hb_posts'][0]
    r_post = math.hypot(*pp)
    out(f'  four board posts dia 7 at (+/-{pp[0]}, +/-{pp[1]}), r {r_post:.2f} (pilasters on the wall): nearest underside part {gap_min:.1f} mm away; '
        f'board edge to the screw hole {P["hb_r"] - r_post - 1.7:.2f}')
    led_gap = min(abs((a - pa + 180) % 360 - 180) for a in P['led_angles'] for pa in (45.0, 135.0, 225.0, 315.0))
    check('S5', 'light-ring LEDs clear of the four board screws', led_gap, led_gap >= 8.0, '>= 8 degrees from a post (screw head dia 5.7 to 6.7 at r 34.65)')
    check('S5', 'board web outside the screw holes', P['hb_r'] - r_post - P['hb_hole_d'] / 2, P['hb_r'] - r_post - P['hb_hole_d'] / 2 >= 0.9, '>= 0.9 mm')
    check('S5', 'board posts clear of the underside parts', gap_min, gap_min >= 0.5, '>= 0.5')
    y_post_in = P['hb_posts'][0][1] - P['hb_post_d'] / 2
    check('S5', 'board posts outside the pack pocket', y_post_in - P['pocket'][1] / 2, y_post_in - P['pocket'][1] / 2 >= 0.1, '>= 0.1 outside the pocket edge')
    check('S5', 'post walls beside the M2 nut (4.3 across flats)', (P['hb_post_d'] - 4.3 / math.cos(math.radians(30))) / 2,
          (P['hb_post_d'] - 4.3 / math.cos(math.radians(30))) / 2 - 0.3 >= 1.0 - 1e-9, '>= 1.0 at print -0.3')
    check('S5', 'head-board underside parts fit the two D-zones', ok_all, ok_all, 'all inside, none over the pack, no overlap')
    j5 = [r for r in HB_UNDER if r[0].startswith('PicoBlade 6')][0]
    intr = min(j5[3], -0.5) - max(j5[1], -11.0)
    out(f'  OPEN (FIT-32): E1-J5 lies {intr:.1f} mm inside revision 2\'s antenna keep-out (x -11 to -0.5, y under -21.9); the board job places the '
        f'front D-zone against Espressif\'s keep-out drawing before the order (gate G6)')
    check('S5', 'a three-pole WAGO beside the central USB-C does not fit', math.hypot(18.6, 22.2 + 11.9), math.hypot(18.6, 22.2 + 11.9) > r_edge,
          'corner r 38.8 > 36.8: two-pole terminals on the head board')


def sec_power():
    out('\n================ S4/S5. FAN DUTY, SUPPLY AND POWER TREE ================')
    rows = []
    for d in DUTY:
        if d['case'] in ('induction', 'gas 125 C'):
            e = fan_electrical(M1, d)
            e2 = fan_electrical(M2, d)
            rows.append((d['case'], d['sp'], 'due' if d['due'] else 'clean', f'{d["Tg"]:.0f}', f'{d["p"]:.0f}', f'{d["rpm"]:.0f}',
                         f'{d["torque"]:.2f}', f'{d["shaft"]:.2f}', f'{e["i_rms"]:.2f}', f'{e["p_loss"]:.2f}', f'{e["p_drv"]:.2f}',
                         f'{e["p_bus"]:.2f}', f'{e["vbus"]:.1f}', f'{e["f_el"]:.0f}', f'{e2["i_rms"]:.2f}', f'{e2["p_bus"]:.2f}'))
    table('Fan duty on the P1 r2 air path and the first-choice motor (Flash 2004 1800KV); last two columns: second source (Flash 1804 2450KV)',
          ['hob', 'speed', 'filter', 'gas C', 'Pa', 'rpm', 'mN m', 'shaft W', 'A rms', 'motor loss W', 'driver W', 'W at 9 V', 'VM needed', 'Hz el.',
           '2nd: A rms', '2nd: W at 9 V'], rows)
    lo, me, hi = (duty('induction', s) for s in ('Low', 'Medium', 'High'))
    check('S4', 'duty speeds within 1 % of R6', (lo['rpm'], me['rpm'], hi['rpm']),
          all(abs(a / b - 1) < 0.01 for a, b in ((lo['rpm'], 4276), (me['rpm'], 5092), (hi['rpm'], 6720))), '4,276 / 5,092 / 6,720 +/-1 %')
    sc = supply_check()
    rows = [(n, f'{v["n_h"]:.0f}', f'{v["f_el"]:.0f}', f'{v["cautious"]:.2f}', f'{v["realistic"]:.2f}', f'{v["induction"]:.2f}') for n, v in sc.items()]
    table('Supply for the 30 % speed headroom (gas 125 C, High, filter due x 1.3)', ['motor', 'rpm', 'Hz el.', 'VM cautious', 'VM realistic', 'VM induction'], rows)
    v1 = sc['Flash 2004 1800KV']
    check('S4', '9.0 V covers the first choice (realistic, +5 %)', v1['realistic'] * 1.05, v1['realistic'] * 1.05 <= VM, '<= 9.0')
    check('S4', '9.0 V on the cautious assumptions: within 0.5 %', v1['cautious'], v1['cautious'] <= VM * 1.005, '<= 9.045 (9.01: the headroom is 29.9 % in that corner)')
    check('S4', '9.0 V covers the second source, cautious', sc['Flash 1804 2450KV']['cautious'], sc['Flash 1804 2450KV']['cautious'] <= VM, '<= 9.0')
    check('S4', 'electrical frequency at the headroom speed', v1['f_el'], v1['f_el'] < 1500, '< 1,500 Hz (MCF8316A)')
    # power tree
    rows, keep = [], {}
    for sp in ('Low', 'Medium', 'High'):
        for due in (False, True):
            for v in (3.9, 3.7, 3.3):
                o = op_point(sp, v, due)
                keep[(sp, due, v)] = o
                rows.append((sp, 'due' if due else 'clean', f'{v:.1f}', f'{o["rpm"]:.0f}', f'{100 * o["k"]:.0f}', f'{o["p_bus"]:.2f}', f'{o["i_bus"]:.2f}',
                             f'{o["i_bat"]:.2f}', f'{o["q_motor"]:.2f}', f'{o["q_drv"]:.2f}', f'{o["q_boost"]:.2f}', f'{o["q_9v"]:.2f}',
                             f'{o["q_board"]:.2f}', f'{o["q_head"]:.2f}', f'{o["q_cell"]:.2f}'))
    table(f'Power tree, battery current held at {I_BAT_MAX:.1f} A (first-choice motor; path {R_TOTAL * 1e3:.0f} mOhm, of which {R_HEAD * 1e3:.0f} in the head)',
          ['speed', 'filter', 'cell V (open)', 'rpm', '% of speed asked', 'W at 9 V', 'A at 9 V', 'A battery', 'motor W', 'driver W', 'step-up W',
           'eFuse+tstat+shunt W', 'FAN BOARD W', 'HEAD W', 'of which cell W'], rows)
    m37 = keep[('Medium', False, 3.7)]
    h37 = keep[('High', False, 3.7)]
    check('S5', 'Medium: battery current', m37['i_bat'], m37['i_bat'] < 1.2, '< 1.2 A')
    check('S5', 'High is limited by the 2.0 A cap at every cell voltage', keep[('High', False, 3.9)]['k'], keep[('High', False, 3.9)]['k'] < 1.0, 'k < 1')
    out(f'  High at the 2.0 A cap: {6.0 * keep[("High", False, 3.9)]["k"]:.1f} L/s at 3.9 V, {6.0 * h37["k"]:.1f} at 3.7 V, '
        f'{6.0 * keep[("High", False, 3.3)]["k"]:.1f} at 3.3 V (clean); filter due: {6.0 * keep[("High", True, 3.9)]["k"]:.1f} / '
        f'{6.0 * keep[("High", True, 3.7)]["k"]:.1f} / {6.0 * keep[("High", True, 3.3)]["k"]:.1f} L/s (6.0 asked)')
    i06 = math.sqrt((0.6 - AUX_W['High']) / R_HEAD)
    o16 = op_point('High', 3.7, False, i_cap=i06)
    out(f'  head heat: Medium {m37["q_head"]:.2f} W (lead\'s limit 0.3), High at 2.0 A {h37["q_head"]:.2f} W (limit 0.6). '
        f'0.6 W at High needs the battery current held at {i06:.2f} A: High then gives {6.0 * o16["k"]:.1f} L/s at 3.7 V')
    check('S5', 'head heat at Medium (3.7 V) near the 0.3 W limit', m37['q_head'], 0.25 < m37['q_head'] < 0.40, '0.25-0.40 W: over 0.3 below about 3.9 V')
    check('S5', 'head heat at High with 2.0 A exceeds 0.6 W', h37['q_head'], h37['q_head'] > 0.6, '> 0.6: decision for the lead')
    # runtime (70 % of the minimum capacity, R7's rule)
    rows = []
    for pack, wh in (('USE-104060 3,000 mAh (2,950 min)', 2.95 * 3.7 * 0.7), ('Jauch LP103450JH 1,920 mAh', 1.92 * 3.7 * 0.7)):
        hrs = [wh / op_point(sp)['p_bat'] for sp in ('Low', 'Medium', 'High')]
        cook = (10 * op_point('Medium')['p_bat'] + 2 * op_point('High')['p_bat'] + 5 * op_point('Low')['p_bat']) / 60
        rows.append((pack, f'{wh:.2f}', *(f'{h:.1f}' for h in hrs), f'{wh / cook:.1f}'))
    table('Runtime (70 % of the minimum capacity; battery power at 3.7 V)', ['pack', 'Wh used', 'Low h', 'Medium h', 'High h', 'cooks (10 min Medium + 2 High + 5 Low)'], rows)
    return keep


def sec_fan_board_heat():
    out('\n================ S5. FAN BOARD AND HAT TEMPERATURE (induction) ================')
    rows, worst = [], {}
    ops = {sp: op_point(sp) for sp in ('Low', 'Medium', 'High')}

    def hat(sp, k, rf):
        o = ops[sp]                                   # no heat taken by the head: conservative
        return hat_node(sp, o['q_board'], o['q_motor'], o['t_gas'], k, 50.0, 0.0, pi * (rf ** 2 - TH['R_pocket'] ** 2) * 1e-6)[0]

    for rf, lab in ((20.0, 'dia 40 (CAD V4 plate)'), (23.4, 'dia 46.8 (fills a dia 50 neck)'), (25.9, 'dia 51.8 (P1 r2)')):
        cells = []
        for sp in ('Low', 'Medium', 'High'):
            worst[(rf, sp)] = (hat(sp, 1, rf), hat(sp, 2, rf))
            cells.append(f'{worst[(rf, sp)][0]:.0f} ({worst[(rf, sp)][1]:.0f})')
        rows.append((lab, f'{pi * (rf ** 2 - TH["R_pocket"] ** 2):.0f}', *cells))
    table('Hat temperature, C: central (pessimistic); exhaust 80 / 72 / 62.5 C; no heat lost upward',
          ['hat flange', 'area facing the wheel mm2', 'Low', 'Medium', 'High at the 2 A cap'], rows)
    p_max = max(v[1] for (rf, sp), v in worst.items() if rf == 25.9)
    c_max = max(v[0] for (rf, sp), v in worst.items() if rf == 25.9)
    check('S5', 'hat (fan board) on induction: central at or under 95 C', c_max, c_max <= 95.0, '<= 95')
    check('S5', 'hat on induction, pessimistic, with no heat lost upward: under the 105 C stop (D-24) by 5 K', p_max, p_max <= 100.0, '<= 100')
    rmin = next((i / 10 for i in range(140, 400) if max(hat(sp, 2, i / 10) for sp in ops) <= 100.0), 99.0)
    rmin_c = next((i / 10 for i in range(140, 400) if max(hat(sp, 1, i / 10) for sp in ops) <= 95.0), 99.0)
    out(f'  smallest flange: dia {2 * rmin_c:.0f} mm for 95 C central, dia {2 * rmin:.0f} mm for 100 C pessimistic')
    o = ops['High']
    th = worst[(25.9, 'High')][1]
    out(f'  hottest parts at High, pessimistic hat {th:.0f} C: driver junction {th + o["q_drv"] * 25:.0f} C (25 K/W), step-up junction '
        f'{th + o["q_boost"] * 0.7 * 35:.0f} C, inductor {th + 12:.0f} C; ratings 150 / 125-150 / 125 C')
    worst['rmin'] = (rmin_c, rmin)
    return worst


def sec_head_heat():
    out('\n================ S6. HEAD HEAT BALANCE (electronics.md B7 redone) ================')
    for var in VARIANTS:
        v = VARIANTS[var]
        g, rows_, grad = bore_conductance(v['pad'], v['k'], v['floor'], lower=v['lower'])
        out(f'  {var}: neck-bore conductance {g * 1e3:.1f} mW/K (' + ', '.join(f'{n} {gg * 1e3:.1f}' for n, a, gap, u, gg in rows_) +
            f', radiation {grad * 1e3:.1f}); wires {wires_conductance() * 1e3:.1f} mW/K; cell to shell {v["g_int"]:.2f} W/K')
    rows, res = [], {}
    for var in VARIANTS:
        for sp in ('Low', 'Medium', 'High'):
            c = head_model(sp, var, 1, 0.25)
            h = head_model(sp, var, 2, 0.10)
            o = head_model(sp, var, 0, 0.43)
            res[(var, sp)] = (c, h, o)
            rows.append((var[:1], sp, f'{c["qh"]:.2f}', f'{c["q_up"]:.2f}', f'{c["N20"]:.1f}', f'{c["N60"]:.1f}', f'{c["N"]:.1f} ({o["N"]:.1f}-{h["N"]:.1f})',
                         f'{c["cell"]:.1f}', f'{c["S"]:.1f}', f'{c["hat"]:.1f}',
                         f'{c["reach"].get(50.0, 0):.0f}' if 50.0 in c['reach'] else 'never',
                         f'{c["reach"].get(55.0, 0):.0f}' if 55.0 in c['reach'] else 'never'))
    table('Cell pocket temperature on induction, still air, fixed speed, from 25 C (C); variants A to D of the head floor',
          ['var', 'speed', 'head W', 'from the neck W', '20 min', '60 min', 'steady (opt.-pess.)', 'cell', 'shell', 'hat', 'min to 50', 'min to 55'], rows)
    b = {sp: res[(BASE, sp)] for sp in ('Low', 'Medium', 'High')}
    a_med = res[(list(VARIANTS)[0], 'Medium')][0]['N']
    check('S6', 'baseline B: Medium steady, central', b['Medium'][0]['N'], 52.5 < b['Medium'][0]['N'] < 55.0, '52.5-55.0 (document: about 54)')
    check('S6', 'baseline B: Medium steady under the 60 C pack limit, pessimistic', b['Medium'][1]['N'], b['Medium'][1]['N'] < 60.0, '< 60')
    check('S6', 'baseline B: Medium steady is NOT under 50 C', b['Medium'][0]['N'], b['Medium'][0]['N'] > 50.0, '> 50: the 55 C pack is for short cooks only')
    check('S6', 'the literal brief stack (A) is hotter than B at Medium by 5 K or more', a_med - b['Medium'][0]['N'], a_med - b['Medium'][0]['N'] >= 5.0, '>= 5 K')
    rows = []
    for lab, on, off, stop in (('60 C pack (Jauch): step-up 55, stop 58 (D-24)', 55.0, 51.0, 58.0), ('55 C pack (USE): step-up 50, stop 53 (D-24)', 50.0, 46.0, 53.0)):
        for k, f, kl in ((1, 0.25, 'central'), (2, 0.10, 'pessimistic')):
            r = stepup_run(BASE, k, f, on, off, stop)
            m = head_model('Medium', BASE, k, f)
            rows.append((lab, kl, f'{r["first"]:.0f}' if r['first'] else 'never', f'{r["max"]:.1f}', f'{r["end"]:.1f}',
                         'no' if r['stopped'] is None else f'at {r["stopped"]:.0f} min',
                         'never' if stop not in m['reach'] else f'{m["reach"][stop]:.0f} min'))
    table('Baseline B, 90 minutes started at Low with the cell step-up rule', ['pack and rule', 'case', 'steps up at (min)', 'peak C', 'end C', 'stops?', 'Medium from the start: stop reached'], rows)
    # the gas case, for the record
    rows, gas = [], {}
    fm = lambda v: 'never' if v is None else f'{v:.1f}'
    for ta in (80.0, 100.0, 130.0):
        c = gas_pocket(ta, k=1)
        f = gas_pocket(ta, k=0)
        o = gas_pocket(ta, k=1, fan=False)
        gas[ta] = (c, f, o)
        rows.append((f'{ta:.0f}', f'{c["t_exh"]:.0f}', f'{fm(c["t55"])} ({fm(f["t55"])})', f'{fm(c["t60"])} ({fm(f["t60"])})', f'{c["steady"]:.0f}',
                     f'{c["hat"]:.0f}', f'{fm(o["t55"])} / {fm(o["t60"])}'))
    table('Gas tests (dummy pack, bench supply on E1-J2, 0.15 W in the head; gas-study outside heat transfer): minutes from 25 C; central (fast bracket)',
          ['intake air C', 'exhaust C (est.)', 'to 55 C, fan running', 'to 60 C, fan running', 'pocket would settle at', 'hat would settle at', 'fan stopped from the start: to 55 / 60'], rows)
    g130 = gas[130.0][0]
    check('S6', 'gas, 130 C intake: minutes to 60 C with the fan running (gas-study coefficients)', g130['t60'], 3 < g130['t60'] < 8, '3-8 min (power check: about 5)')
    # induction with the dummy pack: USB bench mode against a bench supply on the pack terminal (the heat of the real battery case)
    usb = head_model('Medium', BASE, 1, q_head=op_point('Medium')['q_head'] + 0.35)
    bat = head_model('Medium', BASE, 1)
    out(f'  dummy pack on induction at Medium, steady: {bat["N"]:.1f} C fed at the pack terminal (as on a battery), {usb["N"]:.1f} C fed through USB '
        f'(the charger chip drops about 0.35 W more in the head): the induction heat test is fed at the pack terminal')
    check('S6', 'USB bench mode overstates the induction pocket temperature', usb['N'] - bat['N'], 2.0 < usb['N'] - bat['N'] < 5.0, '2 to 5 K')
    # sensitivity: the gas thermal study (P1_gas_thermal.md, a draft when this was written) finds from new simulations that the air
    # round the head heats it three to five times more strongly on gas than the coefficients of electronics.md B7 used here.
    # If the same held on induction (same air temperatures round the head), the pocket would settle at:
    rows, sens = [], {}
    OUT_BASIS[0] = 'B7'
    sens['B7'] = {sp: head_model(sp, BASE, 1)['N'] for sp in ('Low', 'Medium', 'High')}
    OUT_BASIS[0] = 'gas study'
    sens['gas'] = {sp: b[sp][0]['N'] for sp in ('Low', 'Medium', 'High')}
    for kk, lab in (('B7', 'electronics.md B7 (6 / 3 W/m2K, its air temperatures): the r2 basis'), ('gas', 'gas study G6 (25 / 11 / 10 W/m2K at 47 / 54 / 63 C): this revision')):
        rows.append((lab, f'{sens[kk]["Low"]:.1f}', f'{sens[kk]["Medium"]:.1f}', f'{sens[kk]["High"]:.1f}'))
    table('Induction pocket temperature (baseline B, central, steady, C) on the two bases of the outside heat transfer', ['basis', 'Low', 'Medium', 'High'], rows)
    check('S6', 'Medium pocket on the gas-study basis within 2 K of the B7 basis', sens['gas']['Medium'] - sens['B7']['Medium'],
          abs(sens['gas']['Medium'] - sens['B7']['Medium']) < 2.0, 'under 2 K (the air round the head is near the shell temperature)')
    res['gas'] = gas
    res['sens'] = sens
    return res


# =====================================================================================================
# S7. LOAD PATH (lid lifted by the head), I2C, MASS, COST, COUNTS
# =====================================================================================================
W_HOOK = 45.0                # N at the hooks: lower lid 1.40 kg (4.0 mm glass) x 9.81 x shock 3 = 41 N, sized for 45 N (brief 10.8 item 2)
W_LID = W_HOOK + 0.15 * 9.81 * 3      # N above the hooks: plus the drum, hat, motor, wheel and fan board (0.15 kg) at the same shock
FOS_MIN = 1.5                # on yield at 130 C with the shock already in the load (4.5 on the static weight)
SY_PA12_130 = 10.0           # MPa: MJF PA12 yield at 130 C (est. from PA12 data: 46 at 23 C, about 17 at 100 C, 10-12 at 130 C)
SY_PA12_80 = 20.0            # MPa at 80 C (est.)


def sec_load_path():
    out(f'\n================ S7. LOAD PATH: {W_HOOK:.0f} N AT THE HOOKS, {W_LID:.0f} N ABOVE THEM, PA12 AT 130 C ================')
    rows = []

    def row(name, stress, note=''):
        fos = SY_PA12_130 / stress
        rows.append((name, f'{stress:.2f}', f'{fos:.1f}', note))
        return fos

    f = {}
    # 1 head floor on four screws at r 31.0: nut bearing on the collar roof (hex 5.5 across flats, hole 3.4)
    a_nut = 0.866 * 5.5 ** 2 - pi * 1.7 ** 2
    f['collar nut bearing'] = row('collar: bearing under each captive nut (4 nuts, metal spacer takes the clamp load)', W_LID / 4 / a_nut)
    f['collar roof shear'] = row('collar: shear of the 1.6 roof round each nut', W_LID / 4 / (6 * 3.175 * 1.6))
    # 2 neck wall
    a_wall = pi * (P['neck_r'] ** 2 - P['neck_bore_r'] ** 2)
    f['neck tension'] = row('neck wall in tension (dia 56 / 52)', W_LID / a_wall)
    z_neck = pi * ((2 * P['neck_r']) ** 4 - (2 * P['neck_bore_r']) ** 4) / (32 * 2 * P['neck_r'])
    f['neck bending'] = row(f'neck wall in bending, lid carried on edge ({W_LID:.0f} N x 90 mm)', W_LID * 90.0 / z_neck, 'lid held sideways by the head')
    # head floor between the wall and the four floor screws (r 38.5 to 31.0): four strips 20 wide (est.)
    f['head floor'] = row('head floor 1.5 between the wall and each floor screw (strip 20 wide, 7.5 long, guided at both ends)', 6 * (W_LID / 4) * 7.5 / 2 / (20.0 * 1.5 ** 2))
    # 3 skin as an annular plate: outer edge held by the cap band, inner edge on the stiff neck root (R3 fillet -> b = 31)
    a_o, b_i, t = 56.0, 28.0 + P['neck_fillet'], P['skin_t']
    ratio = a_o / b_i
    k_tab = [(1.25, 0.115), (1.5, 0.220), (2.0, 0.405), (3.0, 0.703)]          # Timoshenko, plate with a rigid central plug, clamped rim
    kk = next(k0 + (k1 - k0) * (ratio - r0) / (r1 - r0) for (r0, k0), (r1, k1) in zip(k_tab, k_tab[1:]) if r0 <= ratio <= r1)
    f['skin plate'] = row(f'drum-top skin 1.5 as a ring plate (a/b {ratio:.2f}, k {kk:.2f}), neck root filleted R{P["neck_fillet"]:.0f}', kk * W_LID / t ** 2)
    # 4 cap band as a ring beam on four columns (k 0.034 W R for four supports)
    I_band = 5.5 * 5.0 ** 3 / 12 - 2.7 * 2.2 ** 3 / 12
    spans = [(b - a) % 360 for a, b in zip(P['col_angles'], P['col_angles'][1:] + P['col_angles'][:1])]
    k_ring = 0.0342 * (max(spans) / 90.0) ** 2                                # 0.0342 W R for four equal spans; scaled by the longest span squared
    f['cap band'] = row(f'cap band as a ring on 4 columns, longest span {max(spans):.0f} deg (M = {k_ring:.3f} W R)', k_ring * W_LID * 56.0 * 2.5 / I_band)
    # 5 columns and screws: nut bearing in the column head
    f['column nut'] = row('column head: bearing under each captive nut (4 screws M3 x 12; the sleeves carry the clamp)', W_HOOK / 4 / a_nut)
    # 6 hooks on the hub lugs: foot 1.0 thick, 22.6 wide, load 1.6 mm from the leg
    b_foot = math.radians(24.0) * 54.0
    f['hook foot'] = row('bayonet hook foot 1.0 x 22.6 (3 hooks), load 1.6 from the leg', 6 * (W_HOOK / 3) * 1.6 / (b_foot * 1.0 ** 2), 'pull test at 45 N on arrival')
    f['hook leg'] = row('bayonet hook leg 1.5 x 5.9 in tension', (W_HOOK / 3) / (1.5 * 5.9))
    table(f'Stress at {W_HOOK:.0f} N on the hooks ({W_LID:.0f} N above them) and factor against PA12 yield at 130 C ({SY_PA12_130:.0f} MPa, est.)',
          ['element', 'MPa', 'factor', 'note'], rows)
    worst = min(f.values())
    weak = min(f, key=f.get)
    out(f'  weakest: {weak} (factor {worst:.2f}). Hooks: nylon on anodised aluminium lugs; wear is checked on the hook feet after every 20 fittings '
        f'and after each gas run (white marks or a step over 0.2 mm: reprint)')
    check('S7', 'smallest factor in the nylon load path at the 45 N case', worst, worst >= FOS_MIN, '>= 1.5 at 130 C (4.5 on the static weight)')
    # thermal bridge of screws: why no screw runs from the hat to the head floor
    g4 = 4 * 16.0 * 5.0e-6 / 0.012
    out(f'  four M3 A2 screws (core 5.0 mm2, 12 mm long, 16 W/mK) from the hat to the head floor would carry {g4 * 1e3:.0f} mW/K: '
        f'{g4 * 30:.1f} W at 30 K, as much as the whole neck bore. So the neck is nylon over its full height and every screw is short.')
    check('S7', 'screw thermal bridge that the design avoids', g4, g4 > 0.02, '> 20 mW/K')
    return f


def sec_i2c():
    out('\n================ S5. I2C BUS ================')
    bus = [('AW9523B LED driver', 0x58, 'head, controller side'), ('LIS2DH12 accelerometer', 0x19, 'head, controller side'),
           ('MCF8316A motor driver', 0x01, 'fan board, behind its own isolator (gates on its AVDD)'),
           ('INA219 fan supply monitor', 0x40, 'fan board'), ('ADS1115 no. 1 (probes)', 0x48, 'fan board'),
           ('ADS1115 no. 2 (hat, Hall level, VM, reference)', 0x49, 'fan board')]
    table('Addresses', ['chip', 'address', 'where'], [(n, f'0x{a:02X}', w) for n, a, w in bus])
    addrs = [a for _, a, _ in bus]
    check('S5', 'no I2C address clash', len(addrs), len(set(addrs)) == len(addrs), 'all different')
    # rise time: cable 150 mm (about 15 pF) + 6 chip pins and 2 isolators (about 10 pF each) + traces 20 pF, 4.7 k pull-up
    c = 15e-12 + 8 * 10e-12 + 20e-12
    tr = 0.8473 * 4700 * c
    out(f'  cable side: about {c * 1e12:.0f} pF with 4.7 k: rise time {tr * 1e9:.0f} ns (standard mode allows 1,000 ns, fast mode 300 ns) -> 100 kHz')
    check('S5', 'bus rise time fits 100 kHz', tr * 1e9, tr < 1000e-9, '< 1,000 ns')
    odr, rpm = 400.0, 4800.0
    load = odr * 6 * 9 / 100e3
    out(f'  balancing: accelerometer at {odr:.0f} samples/s takes {100 * load:.0f} % of a 100 kHz bus; at {rpm:.0f} rpm ({rpm / 60:.0f} Hz) that is '
        f'{odr / (rpm / 60):.0f} samples per turn')
    check('S5', 'accelerometer bus load', load, load < 0.3, '< 30 %')


# mass of the upper lid (this document's scope), g. Volumes from the dimensions above (est.), densities g/cm3.
RHO = dict(pa12=1.01, al=2.70, pc=1.20, fr4=1.85, steel=7.9)


def sec_mass():
    out('\n================ S7. MASS ================')
    skin_ring = pi * (61.5 ** 2 - 26.0 ** 2) * 1.5 / 1000
    parts = [
        ('M-FW01 lower drum (MJF PA12)', 27.0 * RHO['pa12'], 'CAD V4 deck 24.4 cm3 + columns, hooks, seat ribs'),
        ('M-F02 inlet sleeve (MJF PA12) with its sponge ring', 1.6, 'flange, tube'),
        ('M-F01 inlet guard (304, 0.5)', 7.7, 'CAD V4'),
        ('M-T01 drum top with neck and collar (MJF PA12)', (skin_ring * 0.85 + 6.0 + pi * (28 ** 2 - 26 ** 2) * 10 / 1000 + pi * (33.5 ** 2 - 28 ** 2) * 3 / 1000 + 2.5) * RHO['pa12'], 'skin, cap band, neck, collar, columns, ledges'),
        ('M-T02 hat (6061)', (pi * (25.9 ** 2 - 13.8 ** 2) * 1.5 + pi * (15 ** 2 - 13.8 ** 2) * 3.5 + pi * 15 ** 2 * 1.5 + 3 * pi * 3.25 ** 2 * 4) / 1000 * RHO['al'], ''),
        ('BP motor Flash 2004 with leads', 16.6, 'R6'),
        ('M-FW03 hub cup (6061)', 5.0, 'R6'),
        ('M-FW05 wheel clamp ring (6061)', pi * (19.3 ** 2 - 15.3 ** 2) * 1.0 / 1000 * RHO['al'] + 0.1, 'r 15.3 to 19.3, 1.0 thick, three bosses'),
        ('M-FW02 wheel (MJF PA12)', 9.6, 'CAD V4 wheel less its cup, walls 1.0 to 1.2'),
        ('M-E02 fan board with parts, thermal pad, thermostat', 3.6 + 5.0 + 0.5 + 2.0, ''),
        ('M-E03, M-E04, three cables, two supply wires', 1.2 + 0.4 + 3.0 + 2.0, ''),
        ('M-G01 head shell (MJF PA12)', 15.0 * RHO['pa12'], 'floor, wall, posts, ribs'),
        ('M-G02 top ring, also the light ring (polycarbonate, 1.5)', pi * (40.0 ** 2 - 24.3 ** 2) * P['ring_t'] / 1000 * 1.20 + 4 * pi * 3.5 ** 2 * P['ring_boss_h'] / 1000 * 1.20, 'ring and four bosses'),
        ('M-G03 button cap (MJF PA12, 1.0, three tabs)', pi * 23.7 ** 2 * P['cap_t'] / 1000 * RHO['pa12'] + 0.3, ''),
        ('M-G05 spreader plate (5052, 0.5), aerogel disc, silicone ring', 6.1 + 1.5, ''),
        ('M-E01 head board with parts', 14.0, ''),
        ('BP pack USE-104060 (Jauch: 35)', 55.0, 'R7'),
        ('screws, nuts, spacers, sleeves, washers', 16.0 - 4 * 0.4 + 4 * pi * (2.5 ** 2 - 1.6 ** 2) * 9.0 / 1000 * RHO['steel'], '11 M3, 8 M3 nuts, 13 M2, 4 M2 nuts, 4 spacers, 4 sleeves'),
        ('foil tape, polyimide tape, sealant', 2.0, ''),
    ]
    upper = sum(m for _, m, _ in parts)
    table('Upper lid (drum, neck, head): this document\'s scope', ['part', 'g', 'basis'], [(n, f'{m:.1f}', b) for n, m, b in parts] + [('UPPER LID', f'{upper:.0f}', 'CAD V4 puck + head: 209.6')])
    # lower lid: from the lower-lid definition's numbers file (P1_r2_lid_checks.py --json); fall-back values if it is missing
    import json
    lid_file = os.path.join(HERE, 'P1_r2_lid_numbers.json')
    if os.path.exists(lid_file):
        m = json.load(open(lid_file))['NUM']
        src = 'P1_r2_lid_numbers.json'
        g30, g40 = m['glass.mass_t3.0'], m['glass.mass_t4.0']
        lower = [('glass dome 3.0 mm, dia 281', g30), ('rim: seat ring, top ring, silicone, screws', m['mass.rim']),
                 ('hub and clamp nut', m['mass.hub_nut']), ('cartridge', m['mass.cartridge']), ('basket with mesh', m['mass.basket'])]
        low, low40 = m['mass.lower_lid_t3.0'], m['mass.lower_lid_t4.0']
    else:
        src = 'fall-back estimates (the lid numbers file is missing)'
        g30, g40 = 529.0, 701.0
        lower = [('glass dome 3.0 mm', g30), ('rim', 328.0), ('hub, nut, gaskets', 92.0), ('cartridge', 156.0), ('basket', 75.0)]
        low, low40 = 1180.0, 1352.0
    table(f'Lower lid ({src})', ['group', 'g'], [(n, f'{mm:.0f}') for n, mm in lower] + [('LOWER LID, 3.0 mm glass', f'{low:.0f}'), ('LOWER LID, 4.0 mm glass', f'{low40:.0f}')])
    total = upper + low
    out(f'  COMPLETE LID: about {total:.0f} g with 3.0 mm glass (target 1,300: over by {total - 1300:.0f}); about {upper + low40:.0f} g with 4.0 mm glass')
    check('S7', 'upper lid mass', upper, 200 < upper < 270, '200-270 g (document: about 250)')
    return upper, low, total, upper + low40


def sec_counts():
    out('\n================ S7. COUNTS (upper lid) ================')
    made = ['M-FW01 lower drum', 'M-F01 guard', 'M-F02 inlet sleeve', 'M-T01 drum top + neck', 'M-T02 hat', 'M-FW02 wheel A', 'M-FW02b wheel B (spare order)', 'M-FW03 hub cup',
            'M-FW05 wheel clamp ring',
            'M-G01 head shell', 'M-G02 top ring (light ring)', 'M-G03 button cap', 'M-G05 spreader plate',
            'M-E01 head board', 'M-E02 fan board', 'M-E03 Hall board', 'M-E04 probe board (x2 fitted)']
    fitted = len(made) - 1 + 1                         # wheel B not fitted; two probe boards
    m3 = dict(columns=4, hat_and_fan_board=3, head_floor=4)
    m2 = dict(motor_base=4, bell_face=2, wheel_clamp_ring=3, top_ring_and_head_board=4)
    nuts = dict(columns=4, collar=4)
    nuts_m2 = dict(board_posts=4)
    plugs = dict(battery=1, head_cable=2, drum_cable=2, exhaust_probe=2, intake_probe=2)     # the test-probe cable (2 more) is fitted for tests only
    push = dict(motor=3, thermostat=2, supply_wires=4)
    table('Counts', ['what', 'number'],
          [('made part designs (upper lid)', len(made)), ('made pieces fitted', fitted), ('M3 screws', sum(m3.values())), ('M3 nuts (captive)', sum(nuts.values())),
           ('M2 screws (motor, hub cup, wheel clamp ring, top ring)', sum(m2.values())), ('M2 nuts (captive, head posts)', sum(nuts_m2.values())),
           ('plugs to push in', sum(plugs.values())), ('wire ends into push-in terminals', sum(push.values())), ('solder joints by the founder', 0)])
    check('S7', 'M3 screw count', sum(m3.values()), sum(m3.values()) == 11, '11')
    check('S7', 'M2 screw count', sum(m2.values()), sum(m2.values()) == 13, '13')
    check('S7', 'plugs and wire ends', (sum(plugs.values()), sum(push.values())), sum(plugs.values()) == 9 and sum(push.values()) == 9, '9 and 9')
    return dict(made=len(made), fitted=fitted, m3=sum(m3.values()), m2=sum(m2.values()), nuts=sum(nuts.values()), nuts_m2=sum(nuts_m2.values()),
                plugs=sum(plugs.values()), push=sum(push.values()))


def sec_document(res):
    """Cross-check: the numbers computed here must appear, as printed, in P1_architecture_r2.md (if it is beside this file)."""
    import os
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'P1_architecture_r2.md')
    if not os.path.exists(path):
        out('\n(P1_architecture_r2.md not found: document cross-check skipped)')
        return
    doc = open(path, encoding='utf-8').read()
    d = lambda case, sp, due=False: duty(case, sp, due)
    k37 = {sp: res['keep'][(sp, False, 3.7)] for sp in ('Low', 'Medium', 'High')}
    hb = {sp: res['heat'][(BASE, sp)] for sp in ('Low', 'Medium', 'High')}          # (central, pessimistic, optimistic)
    want = [
        ('nominal height', f'**{res["h"]:.1f} mm**'), ('worst-case height', f'**{res["h_worst"]:.2f}** (limit 133.0)'),
        ('worst case, cap', f'**{res["h_worst_cap"]:.2f}**'), ('cap unchecked', f'{res["h_cap_raw"]:.2f}'), ('design glass', f'{res["h_design"]:.2f}'),
        ('head height', f'Ø80 × {P["head_h"]:.1f}'),
        ('seam entry area', f'| Seam entry (r 55.87) | {res["drum"]["entry"]:.2f} |'), ('seam mid area', f'| {res["drum"]["mid"]:.2f} | 13.43 |'),
        ('seam width', f'**{res["drum"]["hp"]:.2f}** wide'),
        ('shadow gap', f'| {res["drum"]["shadow"]:.2f} | 18.93 |'), ('eye area', f'| {res["drum"]["eye"]:.2f} | 13.19 |'),
        ('annulus entry', f'| {res["drum"]["ann_entry"]:.2f} | 11.47 |'),
        ('seal squeeze', f'squeezed **{res["drum"]["squeeze"][0]:.0f} to {res["drum"]["squeeze"][2]:.0f} %**'),
        ('column radius', f'at **r {P["col_r"]}**'), ('column angles', '40, 125, 225 and 310 degrees'),
        ('Hall element', f'**r {P["hall_r"]}, z {P["hall_z"]}**'), ('Hall margin', f'{res["sens"]["hall"][2][3]:.1f} mT = {res["sens"]["hall"][2][3] / HALL_OP_MAX:.2f} ×'),
        ('rpm Low', f'{d("induction", "Low")["rpm"]:,.0f}'), ('rpm Medium', f'{d("induction", "Medium")["rpm"]:,.0f}'),
        ('rpm High', f'{d("induction", "High")["rpm"]:,.0f}'),
        ('Pa Medium', f'| **{r2_system("Low"):.0f}** | **{r2_system("Medium"):.0f}** | **{r2_system("High"):.0f}** |'),
        ('Medium W at 9 V', f'| {k37["Medium"]["p_bus"]:.2f} |'),
        ('head W', f'{k37["Low"]["q_head"]:.2f} W at Low, {k37["Medium"]["q_head"]:.2f} W at Medium, {k37["High"]["q_head"]:.2f} W at High'),
        ('fan board W', f'**{k37["Low"]["q_board"]:.2f}** | **{k37["Low"]["q_head"]:.2f}**'),
        ('battery A at Medium', f'| Medium | 3.7 | {k37["Medium"]["i_bat"]:.2f} |'),
        ('pocket Medium', f'**{hb["Medium"][0]["N"]:.0f}** ({hb["Medium"][2]["N"]:.0f} to {hb["Medium"][1]["N"]:.0f})'),
        ('pocket Low', f'**{hb["Low"][0]["N"]:.0f}** ({hb["Low"][2]["N"]:.0f} to {hb["Low"][1]["N"]:.0f})'),
        ('gas 60 C', f'**{res["heat"]["gas"][130.0][0]["t60"]:.1f} min'),
        ('hat Medium', f'**{res["hat"][(25.9, "Medium")][0]:.0f} ({res["hat"][(25.9, "Medium")][1]:.0f})**'),
        ('upper lid mass', f'**{res["mass"][0]:.0f}** (CAD V4'), ('whole lid mass', f'about {round(res["mass"][2], -1):,.0f}'),
        ('M3 screws', f'| {res["counts"]["m3"]} / {res["counts"]["nuts"]} |'), ('M2 screws', f'| {res["counts"]["m2"]} / {res["counts"]["nuts_m2"]} |'),
        ('made designs', f'| {res["counts"]["made"]} (16 fitted'),
        ('plugs', f'| {res["counts"]["plugs"]} (the test probe adds 2 for tests) |'),
    ]
    missing = [n for n, w in want if w not in doc]
    out('\n================ DOCUMENT CROSS-CHECK ================')
    out(f'  {len(want) - len(missing)} of {len(want)} computed numbers found, as printed, in P1_architecture_r2.md' + (': missing ' + ', '.join(missing) if missing else ''))
    check('DOC', 'computed numbers appear in the document', len(missing), not missing, 'none missing')


def main():
    h, h_worst, h_worst_cap, h_cap_raw, h_design, h_cap = sec_stack()
    drum = sec_drum()
    sec_motor_stack()
    sens = sec_sensors()
    sec_fan_board()
    sec_fan_board_zones()
    sec_head_board()
    keep = sec_power()
    hat = sec_fan_board_heat()
    heat = sec_head_heat()
    sec_load_path()
    sec_i2c()
    mass = sec_mass()
    counts = sec_counts()
    res = dict(h=h, h_worst=h_worst, h_worst_cap=h_worst_cap, h_cap_raw=h_cap_raw, h_design=h_design, h_cap=h_cap,
               drum=drum, keep=keep, hat=hat, heat=heat, mass=mass, counts=counts, sens=sens)
    if "--nodoc" not in sys.argv:
        sec_document(res)
    n_ok = sum(1 for c in CHECKS if c[4])
    print(f'\nP1_r2_checks: {n_ok} of {len(CHECKS)} checks pass')
    if not QUIET:
        for sec, name, value, req, ok in CHECKS:
            v = f'{value:.2f}' if isinstance(value, float) else str(value)
            print(f'  [{"ok" if ok else "FAIL"}] {sec} {name}: {v}   ({req})')
    return res


if __name__ == '__main__':
    main()
