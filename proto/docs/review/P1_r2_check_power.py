#!/usr/bin/env python3
"""Independent check of P1_architecture_r2.md: power, heat, air and control.

Run:  python3 proto/docs/review/P1_r2_check_power.py          (standard library only)

This script does NOT import the author's P1_r2_checks.py or the models it imports. It re-implements, from the
sources named at each step, the air path, the fan duty, the motor and driver, the power tree, the hat and fan-board
node, a four-node head heat model, the gas minutes, the pin map and the firmware arithmetic, and prints each number
next to the architecture's own figure.

EVERY NUMBER IS AN ESTIMATE. Nothing here has been built or measured. Sources:
  [V4fix]  analysis/model/results/v2_fix.md (system pressure 89 / 125.4 / 216 Pa clean, 128 / 174 / 283 Pa media x2;
           hot flow 4.03 / 5.10 / 7.21 L/s; gas at the fan 79.7 / 71.9 / 62.5 C; Medium element budget)
  [fans]   analysis/model/data/fans.json custom_bc80_v2 (DESIGN TARGET: 9.286 L/s free, 200.833 Pa shut-off, 4,500 rpm,
           'bc' shape)
  [R6]     proto/research/R6_flat_motor.md (KV 1800, 12N14P, Rm 0.18 ohm est., iron-loss coefficient 2.1e-6 W/rpm^1.5 est.,
           L 30 uH x (2000/KV)^2 est., driver 0.07 ohm per switch hot, 0.15 W standing, 2 % switching)
  [R7]     proto/research/R7_flat_battery.md (USE-104060: 26 AWG 153 mm leads, PCM trip 2-5 A, max discharge UNCONFIRMED,
           discharge to 55 C; Jauch LP103450JH: PCM + PTC, 70 mm wires, discharge to 60 C)
  [R10]    proto/research/R10_mcf8316a_open_designs.md (MCF8316A: I2C rules, buck, registers)
  [PB]     proto/pcb/power_board/DESIGN.md (TPS259621 limit = about 910 ohm.A / R_ILM, +-10.5 %; ratings)
  [HB]     proto/pcb/head_board/DESIGN.md rev B2 (BQ24075 TS current 75 uA, window 0.30-2.10 V [DS-recalled there])
  [B7]     docs/electronics.md B7 and firmware/host_test/e1_rev3_calcs.py (air round the head, surface coefficients)
  [gasI]   analysis/cfd/gas/gas_interior.md (medium flame, Medium: intake 130.5 C, exhaust 149.7 C)
  [gasT]   proto/docs/P1_gas_thermal.md (head convection about x4 on gas with the fan on, x1.7 with it off)
  [arch]   proto/docs/P1_architecture_r2.md (the numbers under check)
"""
import math

PI = math.pi
OUT = []


def p(*a):
    s = ' '.join(str(x) for x in a)
    OUT.append(s)
    print(s)


def head(t):
    p('\n' + '=' * 100 + '\n' + t + '\n' + '=' * 100)


def interp(x, xs, ys):
    if x <= xs[0]:
        return ys[0] + (ys[1] - ys[0]) * (x - xs[0]) / (xs[1] - xs[0])
    for i in range(1, len(xs)):
        if x <= xs[i]:
            return ys[i - 1] + (ys[i] - ys[i - 1]) * (x - xs[i - 1]) / (xs[i] - xs[i - 1])
    return ys[-1] + (ys[-1] - ys[-2]) * (x - xs[-1]) / (xs[-1] - xs[-2])


def bisect(f, lo, hi, n=80):
    flo = f(lo)
    for _ in range(n):
        m = 0.5 * (lo + hi)
        fm = f(m)
        if (fm > 0) == (flo > 0):
            lo, flo = m, fm
        else:
            hi = m
    return 0.5 * (lo + hi)


COMPARE = []      # (what, mine, theirs, verdict)


def cmp(what, mine, theirs, tol_rel=0.05, fmt='{:.2f}', note='', tol_abs=None):
    ok = abs(mine - theirs) <= (tol_abs if tol_abs is not None else tol_rel * max(abs(theirs), 1e-9))
    COMPARE.append((what, fmt.format(mine), fmt.format(theirs), 'agrees' if ok else 'DIFFERS', note))
    return ok


# =====================================================================================================================
# A. AIR PATH AND FAN DUTY
# =====================================================================================================================
SP = ('Low', 'Medium', 'High')
Q_HOT = {'Low': 4.03, 'Medium': 5.10, 'High': 7.21}          # L/s at the fan [V4fix]
T_FAN = {'Low': 79.7, 'Medium': 71.9, 'High': 62.5}          # C gas at the fan [V4fix]
P_V4 = {'Low': 89.0, 'Medium': 125.4, 'High': 216.0}         # Pa clean [V4fix]
P_V4_DUE = {'Low': 128.0, 'Medium': 174.0, 'High': 283.0}    # Pa media x2 [V4fix]
V4_MEDIA, V4_CH, V4_NOZ, V4_CARBON = 48.60, 4.09, 15.01, 14.60   # Pa at Medium [V4fix element budget]
V4_MEDIA_AREA = 0.1023                                       # m2 net [V4fix: 0.102]


def flow_scale(sp, n):
    return (Q_HOT[sp] / Q_HOT['Medium']) ** n


def pleat_area(pitch=3.0, depth=10.0, field_r=69.0, k_fold=0.897, k_net=0.945):
    """Net media area (m2) of straight pleats in a round field (same construction as V4: fold and potting factors)."""
    flank = math.hypot(depth, pitch / 2)
    return PI * (field_r * 1e-3) ** 2 * 2 * flank / pitch * k_fold * k_net


def system_p(sp, due=False, pitch=3.0, media_t=0.45):
    """P1 r2 system pressure, hot gas, induction (Pa). Built up from the V4 total: media scales with 1/area (laminar),
    pleat channels with (mouth width)^-3 (lubrication), nozzle with 1/area^2, carbon +0.4 Pa (20 mm vs V4 block),
    basket slots +1.7 Pa at Medium (old CAD study, flow^2)."""
    a = pleat_area(pitch)
    media = V4_MEDIA * V4_MEDIA_AREA / a                    # Pa at Medium, media at the 46 Pa rule
    g, g_ref = pitch - 2 * media_t, 2.5 - 2 * 0.40
    ch = media * (V4_CH / V4_MEDIA) * (g_ref / g) ** 3
    d_pack = (media + ch) - (V4_MEDIA + V4_CH)
    d_noz = V4_NOZ * ((9.25 / 9.13) ** 2 - 1)
    d_carb = 0.4
    d_slot = 1.7
    base = (P_V4_DUE if due else P_V4)[sp]
    pres = base + d_pack * flow_scale(sp, 1.0) + d_noz * flow_scale(sp, 2.0) + d_carb * flow_scale(sp, 1.2) \
        + d_slot * flow_scale(sp, 2.0)
    if due:      # media doubles: V4 'due' already doubles its own media; add the P1 pack's extra media share once more
        pres += (media - V4_MEDIA) * flow_scale(sp, 1.0)
    return pres, dict(area=a, media=media, ch=ch, d_pack=d_pack, d_noz=d_noz, d_slot=d_slot)


# Wheel: custom_bc80_v2 target, 'bc' shape, at 4,500 rpm, catalogue air 1.20 kg/m3 at 20 C [fans]; printed wheel 0.85
PHI = [0.0, 0.2, 0.4, 0.5, 0.6, 0.8, 1.0]
PSI = [1.0, 0.93, 0.8, 0.71, 0.6, 0.33, 0.0]
Q0, P0, N0 = 9.286, 200.833, 4500.0
DERATE = 0.85


def wheel_rpm(Q, p_hot, T, derate=DERATE):
    rho_ratio = (T + 273.15) / 293.15             # p at catalogue density = p_hot x rho_cat / rho_hot
    f = lambda n: n * n * P0 * derate * interp(Q / (n * Q0), PHI, PSI) - p_hot * rho_ratio
    return N0 * bisect(f, 0.3, 4.0)


ETA_FAN, ETA_FAN_ROUGH = 0.35, 0.28        # static efficiency [R3/R6]


def mu_air(Tc):
    T = Tc + 273.15
    return 1.716e-5 * (T / 273.15) ** 1.5 * (273.15 + 110.4) / (T + 110.4)


def gas_point(sp, T_gas, due=False):
    """Same mass flow with hotter gas at the fan: laminar share (media, channels, carbon) ~ mu x volume flow,
    the rest ~ rho v^2 at fixed mass flow ~ absolute temperature [R3 method, re-derived]."""
    p0, d = system_p(sp, due)
    a = d['area']
    media = d['media'] * (2.0 if due else 1.0)
    lam = (media + d['ch']) * flow_scale(sp, 1.0) + 15.0 * flow_scale(sp, 1.2)   # channels do not change with loading
    r = (T_gas + 273.15) / (T_FAN[sp] + 273.15)
    share = lam / p0
    pg = p0 * (share * r * mu_air(T_gas) / mu_air(T_FAN[sp]) + (1 - share) * r)
    return Q_HOT[sp] * r, pg


def duty(sp, due=False, T_gas=None):
    if T_gas is None:
        Q, pr, T = Q_HOT[sp], system_p(sp, due)[0], T_FAN[sp]
    else:
        Q, pr = gas_point(sp, T_gas, due)
        T = T_gas
    n = wheel_rpm(Q, pr, T)
    air = pr * Q * 1e-3
    w = n * PI / 30
    return dict(sp=sp, due=due, T=T, Q=Q, p=pr, rpm=n, air=air, shaft=air / ETA_FAN, shaft_rough=air / ETA_FAN_ROUGH,
                torque=air / ETA_FAN / w * 1e3)


# =====================================================================================================================
# B. MOTOR AND DRIVER (formulas re-derived; motor data from R6, all estimates)
# =====================================================================================================================
MOT = {
    'Flash 2004 1800KV': dict(kv=1800.0, rm=0.18, c=2.1e-6, L=30e-6 * (2000 / 1800) ** 2, pp=7),
    'Flash 1804 2450KV': dict(kv=2450.0, rm=0.12, c=0.81 * 2.1e-6, L=0.85 * 30e-6 * (2000 / 2450) ** 2, pp=7),
}
R_SW, DRV_FIX, DRV_SW = 0.07, 0.15, 0.02


def motor(m, rpm, tq_mNm, T_gas, x=1.5, cold=True, kv_tol=0.95, m_max=0.95, drv_fix=DRV_FIX):
    """Sinusoidal FOC with Id = 0.
    Back-EMF: a hobby KV is the no-load speed per volt with a 6-step drive, where the mean of the line-line back-EMF
    over the 60 degree window equals the bus: E_ll,pk = (pi/3) rpm / KV = 1.0472 rpm / KV.
    Torque: T = 1.5 p lambda Iq with lambda = E_ph,pk / omega_e -> T = 0.9069 (60/(2 pi KV)) Iq,pk."""
    w = rpm * PI / 30
    t_mag = T_gas + (20.0 if T_gas > 90 else 15.0)
    br = 1 - 0.0012 * (t_mag - 25)
    rcu = 1 + 0.00393 * (t_mag - 25)
    n_nl = m['kv'] * 10.0
    p_fe = m['c'] * n_nl ** 1.5 * (rpm / n_nl) ** x
    kt = (PI / 3) / math.sqrt(3) * 1.5 * (60 / (2 * PI * m['kv']))        # = 0.9069 x hobby Kt  (N m per A peak)
    T_tot = tq_mNm * 1e-3 + p_fe / w
    iq = T_tot / (kt * br)
    rph = m['rm'] / 2 * rcu
    p_cu = 1.5 * iq * iq * rph
    p_sh = tq_mNm * 1e-3 * w
    p_in = p_sh + p_fe + p_cu
    p_drv = drv_fix + 1.5 * iq * iq * R_SW + DRV_SW * p_in
    e_ph = (PI / 3) * rpm / (m['kv'] * kv_tol) * (1.0 if cold else br) / math.sqrt(3)
    we = w * m['pp']
    v_ph = math.hypot(e_ph + iq * (rph + R_SW), we * m['L'] / 2 * iq)
    vbus = math.sqrt(3) * v_ph / m_max
    vbus += (p_in + p_drv) / vbus * 0.08          # thermostat, eFuse, shunt, copper between boost and VM (est.)
    return dict(iq=iq, irms=iq / math.sqrt(2), p_fe=p_fe, p_cu=p_cu, p_loss=p_fe + p_cu, p_drv=p_drv,
                p_bus=p_in + p_drv, vbus=vbus, f_el=rpm / 60 * m['pp'], eta=p_sh / p_in, p_sh=p_sh, t_mag=t_mag)


# =====================================================================================================================
# C. POWER TREE (battery side)
# =====================================================================================================================
VM = 9.0
R_PATH = dict(cell=0.060, pcm=0.027, leads=0.041, plug=0.020, board=0.034, wires=0.020)  # ohm [arch 4.3]; checked below
R_9V = 0.089 + 0.050 + 0.020 + 0.010     # eFuse (TPS259621 89 mohm [PB]), thermostat contact, shunt, copper (est.)


def eta_boost(sp, v_in):
    base = {'Low': 0.91, 'Medium': 0.92, 'High': 0.92}[sp]
    return base - 0.02 * min(max((3.6 - v_in) / 0.6, 0.0), 1.0)


def battery(p_bus, sp, v_oc, aux=None, r=None):
    r = R_PATH if r is None else r
    rt = sum(r.values())
    aux = {'Low': 0.08, 'Medium': 0.10, 'High': 0.12}[sp] if aux is None else aux
    i_bus = p_bus / VM
    p9 = i_bus ** 2 * R_9V
    i = 1.0
    for _ in range(100):
        v_in = v_oc - i * rt
        eta = eta_boost(sp, v_in)
        p_in = (p_bus + p9) / eta
        i_new = p_in / v_in + aux / (v_oc - i * (rt - r['wires']))
        i = 0.5 * (i + i_new)
    r_head = r['cell'] + r['pcm'] + r['leads'] + r['plug'] + r['board'] + 0.5 * r['wires']
    return dict(i=i, v_in=v_in, eta=eta, boost_loss=p_in - p_bus - p9, p9=p9, i_bus=i_bus,
                head=aux + i * i * r_head, cell=i * i * r['cell'], aux=aux, r_head=r_head,
                v_term_board=v_oc - i * (r['cell'] + r['pcm'] + r['leads'] + r['plug']))


def capped(m, sp, v_oc, due=False, i_max=2.0, T_gas=None):
    d0 = duty(sp, due, T_gas)
    e0 = motor(m, d0['rpm'], d0['torque'], d0['T'])
    b0 = battery(e0['p_bus'], sp, v_oc)
    if b0['i'] <= i_max:
        return dict(k=1.0, d=d0, e=e0, b=b0)

    def f(k):
        e = motor(m, d0['rpm'] * k, d0['torque'] * k * k, d0['T'])
        return battery(e['p_bus'], sp, v_oc)['i'] - i_max
    k = bisect(f, 0.3, 1.0, 60)
    e = motor(m, d0['rpm'] * k, d0['torque'] * k * k, d0['T'])
    return dict(k=k, d=d0, e=e, b=battery(e['p_bus'], sp, v_oc))


def sec_air():
    head('A. AIR PATH AND FAN DUTY (induction; hot gas at the fan)')
    arch_p = {'Low': (97, 144), 'Medium': (136, 194), 'High': (232, 313)}
    arch_rpm = {('Low', False): 4295, ('Low', True): 5037, ('Medium', False): 5116, ('Medium', True): 5887,
                ('High', False): 6756, ('High', True): 7557}
    p(f'  pleat pack 3.0 mm pitch, 10 deep: net media {pleat_area():.4f} m2 (V4 0.1023 at 2.5 mm)')
    for sp in SP:
        for due in (False, True):
            pr, d = system_p(sp, due)
            dd = duty(sp, due)
            p(f'  {sp:6s} {"due  " if due else "clean"}: system {pr:6.1f} Pa (arch {arch_p[sp][due]})  wheel {dd["rpm"]:6.0f} rpm '
              f'(arch {arch_rpm[(sp, due)]})  air {dd["air"]:.2f} W  shaft {dd["shaft"]:.2f} W  torque {dd["torque"]:.2f} mN m')
            cmp(f'system pressure {sp} {"due" if due else "clean"} (Pa)', pr, arch_p[sp][due], 0.02, '{:.1f}')
            cmp(f'wheel speed {sp} {"due" if due else "clean"} (rpm)', dd['rpm'], arch_rpm[(sp, due)], 0.01, '{:.0f}')
    _, dm = system_p('Medium')
    p(f'  Medium adders: pack {dm["d_pack"]:+.1f} Pa (media {dm["media"]:.1f} + channels {dm["ch"]:.1f}), nozzle {dm["d_noz"]:+.2f}, '
      f'slots {dm["d_slot"]:+.1f}, carbon +0.4')
    # gas rows
    for T in (125.0, 150.0):
        for sp in ('Low', 'Medium', 'High'):
            for due in (False, True):
                Q, pg = gas_point(sp, T, due)
                dd = duty(sp, due, T)
                p(f'  gas {T:.0f} C {sp:6s} {"due  " if due else "clean"}: {pg:5.0f} Pa at {Q:.2f} L/s hot, {dd["rpm"]:6.0f} rpm, shaft {dd["shaft"]:.2f} W')
    # sensitivity of speed to the wheel derate
    for der in (0.75, 0.85, 0.95):
        n = wheel_rpm(Q_HOT['High'], system_p('High')[0], T_FAN['High'], der)
        p(f'  wheel at {der:.2f} of the target curve: High clean {n:6.0f} rpm')
    # check: the R5 46 Pa @ 5.3 cm/s rule against the media loss used (flat-sheet resistance x viscosity ratio)
    a = pleat_area()
    v = Q_HOT['Medium'] * 1e-3 / a
    p(f'  media check: face velocity at Medium {v * 100:.2f} cm/s -> 46 Pa x {v / 0.053:.3f} x mu(72 C)/mu(20 C) '
      f'{mu_air(71.9) / mu_air(20.0):.3f} = {46 * v / 0.053 * mu_air(71.9) / mu_air(20.0):.1f} Pa (model {dm["media"]:.1f} Pa)')


def sec_motor():
    head('B. MOTOR, DRIVER, SUPPLY VOLTAGE, ELECTRICAL FREQUENCY')
    m1, m2 = MOT['Flash 2004 1800KV'], MOT['Flash 1804 2450KV']
    arch = {('Low', False): (0.61, 0.72, 0.26, 2.10), ('Medium', False): (0.81, 0.99, 0.35, 3.32),
            ('High', False): (1.32, 1.73, 0.65, 7.16), ('Low', True): (0.73, 0.93, 0.31, 2.90),
            ('Medium', True): (0.97, 1.27, 0.43, 4.53), ('High', True): (1.55, 2.16, 0.83, 9.43)}
    for sp in SP:
        for due in (False, True):
            d = duty(sp, due)
            e = motor(m1, d['rpm'], d['torque'], d['T'])
            e2 = motor(m2, d['rpm'], d['torque'], d['T'])
            a = arch[(sp, due)]
            p(f'  {sp:6s} {"due  " if due else "clean"}: {e["irms"]:.2f} A rms (arch {a[0]}), motor loss {e["p_loss"]:.2f} W (arch {a[1]}), '
              f'driver {e["p_drv"]:.2f} W (arch {a[2]}), at 9 V {e["p_bus"]:.2f} W (arch {a[3]}), {e["f_el"]:.0f} Hz el.; '
              f'2nd source {e2["irms"]:.2f} A rms, {e2["p_bus"]:.2f} W')
            cmp(f'motor current {sp} {"due" if due else "clean"} (A rms)', e['irms'], a[0], 0.03)
            cmp(f'W at 9 V {sp} {"due" if due else "clean"}', e['p_bus'], a[3], 0.03)
    # driver standing loss with the buck as R10 says it must be built (22 ohm: 25-28 mA; 47 uH: 11 mA running, at 24 V)
    for lab, i_q in (('47 uH buck (11 mA, TI typ. at 24 V)', 0.011), ('22 ohm resistor (27.5 mA)', 0.0275)):
        p(f'  MCF8316A standing loss with {lab}: about {i_q * VM:.2f} W at 9 V (R6 used 0.15 W)')
    # 30 % headroom on the hardest duty: gas 125 C, High, filter due (R6 reading (a): weak wheel, rough efficiency)
    top = duty('High', True, 125.0)
    n_h = top['rpm'] * 1.3
    tq_a = top['shaft_rough'] / (n_h * PI / 30) * 1e3
    for name, m in MOT.items():
        caut = motor(m, n_h, tq_a, 125.0)['vbus']
        real = motor(m, n_h, tq_a, 125.0, cold=False)['vbus']
        p(f'  {name}: headroom speed {n_h:6.0f} rpm, {n_h / 60 * 7:5.0f} Hz el.; VM needed cautious {caut:.2f} V, realistic {real:.2f} V '
          f'(+5 %: {real * 1.05:.2f})')
        if name.startswith('Flash 2004'):
            cmp('headroom speed (rpm)', n_h, 12016, 0.01, '{:.0f}')
            cmp('VM cautious, first choice (V)', caut, 9.02, 0.02)
            cmp('electrical Hz at headroom', n_h / 60 * 7, 1402, 0.01, '{:.0f}')
            v_lo = 1.204 * 0.98 * (1 + 200 / 30.9)
            p(f'  boost output with FB 200 k / 30.9 k: {1.204 * (1 + 200 / 30.9):.3f} V nominal; with VREF -2 % (UNCONFIRMED tolerance) '
              f'{v_lo:.2f} V -> headroom in the cautious corner {((v_lo / caut) * 1.3 - 1) * 100:.1f} % instead of 30 %')
    # max speed register
    p(f'  MAX_SPEED 8,404 -> {8404 / 6:.1f} Hz el. = {8404 / 6 * 60 / 7:.0f} rpm; TI range ends at 9,000 (1,500 Hz) [R10]')
    # PWM current ripple at 60 kHz (phase inductance = half the line-line value)
    Lph = m1['L'] / 2
    for f in (40e3, 60e3, 75e3):
        dI = VM / (8 * Lph * f)
        p(f'  PWM {f / 1e3:.0f} kHz, L_ph {Lph * 1e6:.1f} uH: worst ripple about {dI:.2f} A pk-pk (VM/(8 L f), est.), '
          f'rms {dI / (2 * math.sqrt(3)):.2f} A -> extra copper {3 * (dI / (2 * math.sqrt(3))) ** 2 * m1["rm"] / 2:.3f} W')
    # gas points the doc lists
    for T, sp, due in ((125.0, 'High', False), (125.0, 'High', True), (150.0, 'High', False), (150.0, 'Medium', False)):
        d = duty(sp, due, T)
        e = motor(m1, d['rpm'], d['torque'], d['T'])
        p(f'  gas {T:.0f} C {sp} {"due" if due else "clean"}: {d["rpm"]:.0f} rpm, {e["irms"]:.2f} A rms, {e["p_bus"]:.2f} W at 9 V, '
          f'{e["f_el"]:.0f} Hz')
    # wheel acceleration energy against the eFuse window
    J = 10e-3 * 0.030 ** 2 * 0.7 + 5e-3 * 0.015 ** 2 + 8e-3 * 0.012 ** 2      # wheel, cup, bell (est.)
    for rpm in (6756, 9000, 12000):
        w = rpm * PI / 30
        p(f'  rotor J about {J * 1e7:.0f} g cm2 (est.): kinetic energy at {rpm} rpm {0.5 * J * w * w:.2f} J: a 2 s linear ramp needs '
          f'up to {J * w * w / 2.0:.2f} W at the top of the ramp, on top of the steady power')
    return J


def sec_power():
    head('C. POWER TREE: CURRENTS, LOSSES, EFFICIENCY (first-choice motor, clean filter unless stated)')
    m1 = MOT['Flash 2004 1800KV']
    p(f'  path resistance {sum(R_PATH.values()) * 1e3:.0f} mohm: ' + ', '.join(f'{k} {v * 1e3:.0f}' for k, v in R_PATH.items()))
    p(f'  check: pack leads 2 x 153 mm of 26 AWG (133.9 mohm/m) = {2 * 0.153 * 0.1339 * 1e3:.0f} mohm; supply wires '
      f'2 x 110 mm of 22 AWG (52.9 mohm/m) = {2 * 0.110 * 0.0529 * 1e3:.1f} mohm + 4 WAGO contacts')
    arch = {('Low', 3.7): (0.67, 0.49, 0.17), ('Medium', 3.9): (1.01, 0.67, 0.30), ('Medium', 3.7): (1.08, 0.69, 0.32),
            ('Medium', 3.3): (1.25, 0.75, 0.40), ('High', 3.7): (2.00, 1.23, 0.89)}
    rows = {}
    for sp in SP:
        for v in (3.9, 3.7, 3.3):
            c = capped(m1, sp, v)
            e, b = c['e'], c['b']
            fb = e['p_drv'] + b['boost_loss'] + b['p9'] + 0.5 * (b['i'] ** 2 * R_PATH['wires'])
            rows[(sp, v)] = dict(c=c, fan_board=fb)
            eff = e['p_sh'] / (v * b['i'])
            q_room = {'Low': 3.0, 'Medium': 4.0, 'High': 6.0}[sp] * c['k']
            p(f'  {sp:6s} {v:.1f} V: speed {100 * c["k"]:5.1f} % ({c["d"]["rpm"] * c["k"]:5.0f} rpm, {q_room:.1f} L/s room air)  battery '
              f'{b["i"]:.2f} A  at 9 V {e["p_bus"]:.2f} W  boost eta {b["eta"]:.3f} loss {b["boost_loss"]:.2f} W  9 V path {b["p9"]:.3f} W  '
              f'FAN BOARD {fb:.2f} W  HEAD {b["head"]:.2f} W (cell {b["cell"]:.3f})  battery-to-shaft {eff * 100:.0f} %')
            if (sp, v) in arch:
                a = arch[(sp, v)]
                cmp(f'battery current {sp} {v} V (A)', b['i'], a[0], 0.03)
                cmp(f'fan-board heat {sp} {v} V (W)', fb, a[1], 0.06)
                cmp(f'head heat {sp} {v} V (W)', b['head'], a[2], 0.06)
    # High at the cap: flows
    for due in (False, True):
        for v in (3.9, 3.7, 3.3):
            c = capped(m1, 'High', v, due)
            p(f'  High {"due  " if due else "clean"} at 2.0 A, {v} V: {6.0 * c["k"]:.2f} L/s room air ({100 * c["k"]:.0f} % of the speed asked)')
    for v in (3.9, 3.6, 3.4, 3.3):
        c = capped(m1, 'Medium', v, T_gas=150.0)
        ch = capped(m1, 'High', v, T_gas=150.0)
        p(f'  gas 150 C at the fan, cell {v} V: Medium at {100 * c["k"]:.0f} % ({c["b"]["i"]:.2f} A); High at 2.0 A gives '
          f'{6.0 * ch["k"]:.2f} L/s room-air equivalent')
    # what the head limit of 0.6 W at High means for the current
    rh = battery(5.0, 'High', 3.7)['r_head']
    i06 = math.sqrt((0.6 - 0.12) / rh)
    c = capped(m1, 'High', 3.7, i_max=i06)
    p(f'  0.6 W in the head at High needs {i06:.2f} A -> High gives {6.0 * c["k"]:.2f} L/s at 3.7 V (arch: 1.58 A, 5.1 L/s)')
    # runtime (70 % of the minimum capacity, battery power at 3.7 V)
    pw = {sp: 3.7 * capped(m1, sp, 3.7)['b']['i'] for sp in SP}
    for name, wh in (('USE-104060 (2,950 mAh min)', 2.95 * 3.7 * 0.7), ('Jauch LP103450JH (1,920 mAh)', 1.92 * 3.7 * 0.7)):
        cook = (10 * pw['Medium'] + 2 * pw['High'] + 5 * pw['Low']) / 60
        p(f'  runtime {name}: {wh:.2f} Wh -> Low {wh / pw["Low"]:.1f} h, Medium {wh / pw["Medium"]:.1f} h, High {wh / pw["High"]:.1f} h, '
          f'{wh / cook:.1f} cooks (arch: 3.1 / 1.9 / 1.0 h, 6.8 cooks; Jauch 2.0 / 1.2 / 0.7 h, 4.4)')
    # pack low-voltage stops: what the cell sees when BATSENSE (at the board) reads the firmware's thresholds
    for v_stop, sp in ((3.10, 'High'), (3.10, 'Low'), (3.00, 'Low')):
        i = 2.0 if sp == 'High' else 0.70
        p(f'  BATSENSE {v_stop:.2f} V at {i:.1f} A ({sp}): the cell terminal (before PCM, leads, plug) is at '
          f'{v_stop + i * (R_PATH["pcm"] + R_PATH["leads"] + R_PATH["plug"]):.2f} V; USE PCM over-discharge 3.0 V typical [R7]')
    # the 8 W limit (task) and what the hardware lets through
    head('C2. THE 8 W POINT AND THE HARDWARE CURRENT CAPS')
    for pw in (8.0, 8.3):
        for v in (4.1, 3.7, 3.5, 3.3, 3.1):
            b = battery(pw, 'High', v)
            p(f'  {pw:.1f} W at 9 V, cell {v:.1f} V (open): battery {b["i"]:.2f} A, boost input {b["v_in"]:.2f} V, head heat {b["head"]:.2f} W, '
              f'cell I2R {b["cell"]:.2f} W, boost loss {b["boost_loss"]:.2f} W')
    i_lim_nom = 0.92
    for k, lab in ((0.895, 'eFuse limit at -10.5 %'), (1.0, 'nominal'), (1.105, 'eFuse limit at +10.5 %')):
        i9 = i_lim_nom * k
        p(f'  {lab}: {i9:.2f} A at 9 V = {i9 * VM:.2f} W; battery current that lets through at 3.3 V open: '
          f'{battery(i9 * VM, "High", 3.3)["i"]:.2f} A, at 3.1 V: {battery(i9 * VM, "High", 3.1)["i"]:.2f} A')
    p(f'  R_ILM for 0.92 A from [PB]\'s points (909 ohm -> 1.01 A, 453 ohm -> 2.01 A): about {910 / 0.92:.0f} ohm')
    return rows


# =====================================================================================================================
# D. THE HAT AND THE FAN BOARD (induction; own node formulation)
# =====================================================================================================================
K_AIR, K_PA12, K_AERO, K_SPONGE, K_CU = 0.029, 0.30, 0.021, 0.07, 390.0
A_ANN = PI * (25.9 ** 2 - 13.8 ** 2) * 1e-6       # hat flange annulus facing the wheel (r 13.8 to 25.9) [arch 3.4]
SET = {  # optimistic, central, pessimistic (for the HAT and the CELL)
    'h_gap': (60.0, 41.0, 31.0),          # hat to the rotating back plate across 1.0 mm [B7: 41 (31-60)]
    'h_bp': (200.0, 100.0, 60.0),         # back plate underside to the gas (rotating disc in the eye flow; est. here)
    'g_mh': (0.04, 0.06, 0.08),           # motor base to hat [R6 9.2]
    'g_mg': (0.10, 0.075, 0.05),          # motor to gas through bell and cup [R6 9.2]
    'g_sk': (0.002, 0.003, 0.005),        # hat rim to nylon skin
    'r_pad': (0.20, 0.30, 0.45),          # K/W, fan board to hat boss through the 0.5 mm pad (580 mm2, 3 W/mK + contacts)
}


def hat_steady(q_board, q_motor, t_gas, k=1, series_bp=True, t_up=50.0, g_up=0.0, a_ann=A_ANN, h_gap=None,
               g_mg=None):
    hg = SET['h_gap'][k] if h_gap is None else h_gap
    h = 1.0 / (1.0 / hg + 0.001 / K_PA12 + 1.0 / SET['h_bp'][k]) if series_bp else hg
    g_down = h * a_ann
    gmh = SET['g_mh'][k]
    gmg = SET['g_mg'][k] if g_mg is None else g_mg
    gsk = SET['g_sk'][k]
    # unknowns TH, TM:  q_board + gmh (TM - TH) + (g_down + gsk)(tg - TH) + g_up (t_up - TH) = 0
    #                   q_motor + gmh (TH - TM) + gmg (tg - TM) = 0
    a11 = gmh + g_down + gsk + g_up
    a12 = -gmh
    b1 = q_board + (g_down + gsk) * t_gas + g_up * t_up
    a21 = -gmh
    a22 = gmh + gmg
    b2 = q_motor + gmg * t_gas
    det = a11 * a22 - a12 * a21
    TH = (b1 * a22 - a12 * b2) / det
    TM = (a11 * b2 - a21 * b1) / det
    return TH, TM, g_down


def sec_hat(power_rows):
    head('D. HAT AND FAN BOARD TEMPERATURE ON INDUCTION (no heat taken upward, as the document)')
    m1 = MOT['Flash 2004 1800KV']
    arch = {'Low': (88, 91), 'Medium': (83, 88), 'High': (82, 88)}
    res = {}
    for sp in SP:
        c = power_rows[(sp, 3.7)]['c']
        qb = power_rows[(sp, 3.7)]['fan_board']
        qm = c['e']['p_loss']
        tg = T_FAN[sp] if sp != 'Low' else 80.0
        tg = {'Low': 80.0, 'Medium': 72.0, 'High': 62.5}[sp]
        row = {}
        for k, lab in ((1, 'central'), (2, 'pessimistic')):
            th_doc, tm_doc, _ = hat_steady(qb, qm, tg, k, series_bp=False)
            th_me, tm_me, _ = hat_steady(qb, qm, tg, k, series_bp=True)
            row[lab] = (th_doc, th_me, tm_me)
        res[sp] = (qb, qm, tg, row)
        p(f'  {sp:6s}: fan board {qb:.2f} W, motor {qm:.2f} W, gas {tg:.1f} C | hat with the back plate taken at gas temperature '
          f'(document method): {row["central"][0]:.1f} ({row["pessimistic"][0]:.1f}) | with the back plate and its underside film in series: '
          f'{row["central"][1]:.1f} ({row["pessimistic"][1]:.1f}) C | motor {row["central"][2]:.1f} ({row["pessimistic"][2]:.1f}) C')
        cmp(f'hat {sp} central, document method (C)', row['central'][0], arch[sp][0], 0.02, '{:.1f}')
        cmp(f'hat {sp} pessimistic, document method (C)', row['pessimistic'][0], arch[sp][1], 0.02, '{:.1f}')
    worst = max(v[3]['pessimistic'][1] for v in res.values())
    p(f'  hottest hat, pessimistic, back plate in series: {worst:.1f} C against the 95 C ruling limit [brief 10.7: 90-97 C expected]')
    # hottest parts on the board at High, pessimistic hat with the series back plate
    qb, qm, tg, row = res['High']
    th = row['pessimistic'][1]
    c = power_rows[('High', 3.7)]['c']
    q_drv, q_boost = c['e']['p_drv'], c['b']['boost_loss']
    tb = th + qb * SET['r_pad'][2]
    p(f'  fan board over the hat at High: +{qb * SET["r_pad"][2]:.1f} K (pad, pessimistic) -> board {tb:.1f} C; MCF8316A junction about '
      f'{tb + q_drv * 10:.0f} C (10 K/W to the board, est.), TPS61088 junction about {tb + q_boost * 0.7 * 20:.0f} C '
      f'(70 % of the converter loss in the chip, 20 K/W, est.), inductor about {tb + 6:.0f} C')
    # RT1 'hat sensor' placement: between driver zone Z1 (x -11.5..-3) and inductor (x 3..10) at (0, 8)
    p(f'  RT1 (the "hat" sensor) sits at (0, 8) between the driver (x -3) and the inductor (x +3): it reads the board between its two '
      f'hottest parts, est. {qb * SET["r_pad"][1] + 2:.0f} to {qb * SET["r_pad"][2] + 5:.0f} K above the hat at High')
    # thermostat margin
    p(f'  thermostat 130 C +-5 on the hat: margin to its lowest opening (125 C) from the hottest induction hat ({worst:.0f} C): '
      f'{125 - worst:.0f} K; its reset (closes 30-45 K lower, UNCONFIRMED) at 85-100 C')
    # firmware hat stop and what it means for the fan board's 105 C parts
    p(f'  firmware hat stop 115 C: board then about {115 + qb * SET["r_pad"][1]:.0f} C, i.e. {115 + qb * SET["r_pad"][1] - 105:.0f} K over the '
      f'105 C rating of WAGO 2060 and PicoBlade; the commercial TPS61088RHLR (C87357, TJ 125 C [PB]) junction about '
      f'{115 + qb * SET["r_pad"][1] + q_boost * 0.7 * 20:.0f} C at High')
    # smallest flange for 95 C, pessimistic, with the series back plate
    for r_f in (20.0, 23.4, 25.9):
        a = PI * (r_f ** 2 - 13.8 ** 2) * 1e-6
        t = max(hat_steady(res[sp][0], res[sp][1], res[sp][2], 2, True, a_ann=a)[0] for sp in SP)
        p(f'  flange r {r_f:.1f} ({a * 1e6:.0f} mm2): hottest pessimistic hat {t:.1f} C (series back plate)')
    return res


# =====================================================================================================================
# E. THE HEAD: FOUR-NODE MODEL (cell+plate C, head board B, shell S, hat H) with B7's air and surface coefficients
# =====================================================================================================================
CFD_ADIA = {'Low': (75.0, 52.3, 54.3, 54.5), 'Medium': (70.0, 46.2, 47.3, 47.4), 'High': (63.0, 40.2, 40.7, 40.7)}
EXH = {'Low': 80.0, 'Medium': 72.0, 'High': 62.5}
SLOPE = (0.025, 0.48, 0.82)
H_R = 6.1
HEAD = dict(R=40.0, H=17.6, R_neck=28.0, R_bore=26.0)
A_TOP = PI * HEAD['R'] ** 2 * 1e-6
A_SIDE = 2 * PI * HEAD['R'] * HEAD['H'] * 1e-6
A_UNDER = PI * (HEAD['R'] ** 2 - HEAD['R_neck'] ** 2) * 1e-6
A_BORE = PI * HEAD['R_bore'] ** 2 * 1e-6
A_WALL = PI * (28.0 ** 2 - 26.0 ** 2) * 1e-6


def air(sp, f_wall, exh=None, t_air=None):
    """[B7] air at the head top / side / underside and the drum-top skin temperature (C); induction."""
    t_cfd, top, side, und = CFD_ADIA[sp]
    e = EXH[sp] if exh is None else exh
    sc = (e - 25.0) / (t_cfd - 25.0)
    top0, side0, und0 = (25 + (x - 25) * sc for x in (top, side, und))
    tw = e - f_wall * (e - und0)
    dw = tw - und0
    return top0 + SLOPE[0] * dw, side0 + SLOPE[1] * dw, und0 + SLOPE[2] * dw, tw


def eps(e1, e2):
    return 1.0 / (1.0 / e1 + 1.0 / e2 - 1.0)


def kidney_area():
    d, r = 21.75, HEAD['R_bore']
    seg = r * r * math.acos(d / r) - d * math.sqrt(r * r - d * d)
    return 2 * seg * 1e-6


_AREA_CACHE = {}


def area_outside(L, W, r, n=400):
    """Area of an L x W rectangle (centred) that lies outside radius r (mm2), numerically."""
    key = (L, W, r, n)
    if key in _AREA_CACHE:
        return _AREA_CACHE[key]
    tot = 0.0
    dx, dy = L / n, W / n
    for i in range(n):
        x = -L / 2 + (i + 0.5) * dx
        for j in range(n):
            y = -W / 2 + (j + 0.5) * dy
            if x * x + y * y > r * r:
                tot += dx * dy
    _AREA_CACHE[key] = tot
    return tot


def bore_g(gap_top=0.5 - 0.08, pad=1.0, k_pad=K_AERO, floor=1.0, gap_extra=0.0):
    """Fan board top -> plate (W/K), conduction through still air (Ra far below 1,708) in series with floor and aerogel;
    radiation board (0.9) to bright foil (0.05) in parallel. Kidney slots handled separately (sponge plugs, no aerogel).
    gap_top: air over the 4.5 mm terminals (0.5 nominal less 0.08 of foil tape)."""
    a_k = kidney_area()
    a_net = A_BORE - a_k
    gap0 = gap_top + 4.5 + gap_extra     # board top to the floor's foil
    parts = [('3 WAGO 2060-453 (35.7 x 13.1)', 35.7 * 13.1e-6, 4.5), ('inductor 7.0 x 6.6', 7.0 * 6.6e-6, 3.0),
             ('driver, step-up chip, Z3 chips, 3 screw heads, wires in the corridor', 300e-6, 1.5)]
    r_sol = floor * 1e-3 / K_PA12 + pad * 1e-3 / k_pad
    g, used, rows = 0.0, 0.0, []
    for name, a, h in parts + [('bare board and the ring outside it', None, 0.0)]:
        a = a_net - used if a is None else a
        used += a
        u = 1.0 / ((gap0 - h) * 1e-3 / K_AIR + r_sol)
        g += u * a
        rows.append((name, a * 1e6, gap0 - h, u * a))
    h_r = 4 * 5.67e-8 * (273.15 + 70) ** 3
    g_rad = h_r * eps(0.9, 0.05) * A_BORE
    g_slot = a_k / ((gap0 - 1.0) * 1e-3 / K_AIR + 3.2e-3 / K_SPONGE)
    return g + g_rad, g_slot, rows, g_rad


def wires_g(l_supply=0.110, l_cable=0.100):
    return K_CU * (2 * 0.3255e-6) / l_supply + K_CU * (6 * 0.081e-6) / l_cable


PACKS = {
    'USE-104060 (runtime pack)': dict(L=62.0, W=40.5, T=10.0, m=55.0, r_pack=0.060 + 0.027 + 0.041, r_board=0.020 + 0.034),
    'Jauch LP103450JH (first heat tests)': dict(L=54.0, W=34.5, T=10.5, m=35.0, r_pack=0.090 + 0.060 + 0.019,
                                                 r_board=0.005 + 0.034),
    'dummy pack M-X09 (aluminium)': dict(L=62.0, W=40.5, T=8.0, m=54.0 * 0.9 / 1.0, r_pack=0.0, r_board=0.034),
}


def g_cell_shell(pack, k=1):
    """Cell (with the 0.5 mm aluminium plate) to shell through the 0.5 silicone ring and the 1.5 nylon floor (W/K)."""
    k_sil = (0.25, 0.20, 0.15)[k]
    r_c = (0.0002, 0.0005, 0.001)[k]
    u = 1.0 / (0.5e-3 / k_sil + 1.5e-3 / K_PA12 + 2 * r_c)
    a_under = area_outside(pack['L'], pack['W'], 27.0) * 1e-6            # pack directly over the silicone ring
    a_ring_free = max(1650e-6 - a_under, 0.0)                            # ring beyond the pack, reached through the plate
    m_fin = math.sqrt(u / (138.0 * 0.5e-3))
    L_fin = 0.012
    eff = math.tanh(m_fin * L_fin) / (m_fin * L_fin)
    return u * (a_under + eff * a_ring_free), dict(u=u, a_under=a_under * 1e6, a_free=a_ring_free * 1e6, fin=eff)


def g_cell_board(pack, k=1):
    gap = 51.9 - 1.0 - (39.5 + pack['T'])          # board underside z 50.9; pack bottom z 39.5
    a = pack['L'] * pack['W'] * 1e-6
    g_air = K_AIR / (gap * 1e-3) * a
    g_pad = (0.20, 0.15, 0.10)[k] if gap <= 1.5 + 0.05 else 0.0            # RT2's 1.5 mm pad stack reaches the pack
    g_rad = H_R * eps(0.9, 0.9 if pack['r_pack'] > 0 else 0.1) * a
    return g_air + g_pad + g_rad, dict(gap=gap, air=g_air, pad=g_pad, rad=g_rad)


def g_board_shell(k=1):
    a_b = PI * 37.3 ** 2 * 1e-6
    g_air = K_AIR / 1.5e-3 * a_b + H_R * eps(0.9, 0.9) * a_b              # board top to cap and ring
    g_boss = 4 * 0.20 * 20e-6 / 1.5e-3
    g_posts = (0.25, 0.17, 0.10)[k]                                       # four clamped post tops, 116 mm2 at 1,000-2,000 W/m2K
    return g_air + g_boss + g_posts


def head_model(sp, k=1, f_wall=None, pack_name='USE-104060 (runtime pack)', foil_under=False, i_bat=None, aux=None,
               q_board_fan=None, q_motor=None, t_gas=None, wires=(0.110, 0.100), conv_mult=1.0, air_override=None,
               minutes=90, t0=25.0, stepup=None, stop=None, gap_top=0.42, series_bp=True, gas=None, dt=1.0):
    """Returns steady and transient results. stepup=(on, off): Low -> Medium above `on`; stop: temperature at which the
    fan stops (reported only). gas: dict(t_air, t_exh, hat_stop, conv_on, conv_off, q_head_bench) runs the gas case."""
    pk = PACKS[pack_name]
    fw = (0.43, 0.25, 0.10)[k] if f_wall is None else f_wall
    m1 = MOT['Flash 2004 1800KV']

    def op(s):
        c = capped(m1, s, 3.7)
        b = c['b']
        qb = c['e']['p_drv'] + b['boost_loss'] + b['p9'] + 0.5 * b['i'] ** 2 * R_PATH['wires']
        return dict(i=b['i'], qb=qb, qm=c['e']['p_loss'], aux=b['aux'])
    ops = {s: op(s) for s in SP}
    g_b, g_slot, _, _ = bore_g(gap_top=gap_top)
    g_b *= (0.9, 1.0, 1.15)[k]
    g_w = wires_g(*wires)
    g_cs, _ = g_cell_shell(pk, k)
    g_cb, _ = g_cell_board(pk, k)
    g_bs = g_board_shell(k)
    h_ts = (8.0, 6.0, 4.0)[k]
    h_un = (4.0, 3.0, 2.0)[k]
    g_room = H_R * (0.9 * A_TOP + 0.6 * A_SIDE)
    g_sd = H_R * 0.3 * A_SIDE
    g_ur = H_R / 0.9 * eps(0.9, 0.05 if foil_under else 0.9) * 0.85 * A_UNDER
    g_wall = (0.35, 0.30, 0.25)[k] * A_WALL / 0.010
    C_C = pk['m'] * 1.0 + 5.4
    C_B, C_S, C_H = 14.0, 40.0, 11.1 * 0.90 + 9.0 * 1.0 + 8.0

    def state(s, fan_on, tc):
        o = ops[s]
        if gas is not None:
            t_air = gas['t_air']
            tex = gas['t_exh']
            top = side = und = t_air
            tw = tex - 0.10 * (tex - t_air)
            mult = gas['conv_on'] if fan_on else gas['conv_off']
            qh_c = 0.0
            qh_b = gas['q_head_bench'] if fan_on else (o['aux'] if gas.get('aux_off') is None else gas['aux_off'])
            tg = tex if fan_on else gas.get('t_soak', tex)
        else:
            top, side, und, tw = air(s, fw) if air_override is None else air_override
            mult = conv_mult
            i = o['i'] if i_bat is None else i_bat
            qh_c = i * i * pk['r_pack']
            qh_b = (o['aux'] if aux is None else aux) + i * i * (pk['r_board'] + 0.5 * R_PATH['wires'])
            tg = EXH[s] if t_gas is None else t_gas
        qb = (o['qb'] if q_board_fan is None else q_board_fan) if fan_on else 0.0
        qm = (o['qm'] if q_motor is None else q_motor) if fan_on else 0.0
        return dict(top=top, side=side, und=und, tw=tw, mult=mult, qh_c=qh_c, qh_b=qh_b, tg=tg, qb=qb, qm=qm)

    def derivs(st, fan_on, T):
        tc, tb, ts, th, tm = T
        t_ts = (st['top'] * A_TOP + st['side'] * A_SIDE) / (A_TOP + A_SIDE)
        g_ts = h_ts * st['mult'] * (A_TOP + A_SIDE)
        g_uc = h_un * st['mult'] * A_UNDER
        hg = SET['h_gap'][k]
        hbp = SET['h_bp'][k] if fan_on else 8.0
        h_eff = 1.0 / (1.0 / hg + 0.001 / K_PA12 + 1.0 / hbp) if (series_bp or not fan_on) else hg
        g_dn = h_eff * A_ANN
        gmg = SET['g_mg'][k] if fan_on else 0.02
        gmh, gsk = SET['g_mh'][k], SET['g_sk'][k]
        dc = st['qh_c'] + g_b * (th - tc) + g_cb * (tb - tc) + g_cs * (ts - tc)
        db = st['qh_b'] + g_w * (th - tb) + g_slot * (th - tb) + g_cb * (tc - tb) + g_bs * (ts - tb)
        ds = (g_cs * (tc - ts) + g_bs * (tb - ts) + g_ts * (t_ts - ts) + g_room * (25.0 - ts) + g_sd * (st['tw'] - ts)
              + g_uc * (st['und'] - ts) + g_ur * (st['tw'] - ts) + g_wall * (st['tw'] - ts))
        dh = (st['qb'] + gmh * (tm - th) + (g_dn + gsk) * (st['tg'] - th) + g_b * (tc - th) + (g_w + g_slot) * (tb - th))
        dmm = st['qm'] + gmh * (th - tm) + gmg * (st['tg'] - tm)
        return (dc / C_C, db / C_B, ds / C_S, dh / C_H, dmm / 8.0)

    T = [t0] * 5
    s_run = sp
    fan_on = True
    first_step, stop_t, hat_stop_t = None, None, None
    reach, peak = {}, t0
    n = int(minutes * 60 / dt)
    hist = {}
    for i in range(n + 1):
        tmin = i * dt / 60.0
        if stepup and s_run == 'Low' and T[0] > stepup[0]:
            s_run = 'Medium'
            first_step = tmin if first_step is None else first_step
        if stepup and sp == 'Low' and s_run == 'Medium' and T[0] < stepup[1]:
            s_run = 'Low'
        if stop is not None and stop_t is None and T[0] >= stop:
            stop_t = tmin
        if gas is not None and fan_on and T[3] + ops['Medium']['qb'] * SET['r_pad'][k] + 2.0 >= gas['hat_stop']:
            fan_on, hat_stop_t = False, tmin
        for lim in (43.0, 50.0, 55.0, 58.0, 60.0, 70.0):
            if lim not in reach and T[0] >= lim:
                reach[lim] = tmin
        for mk in (20, 60):
            if abs(tmin - mk) < 1e-9:
                hist[mk] = T[0]
        peak = max(peak, T[0])
        st = state(s_run, fan_on, T[0])
        d = derivs(st, fan_on, T)
        T = [T[j] + dt * d[j] for j in range(5)]
    # steady state at the starting speed (fan on)
    Ts = list(T) if gas is not None else [t0] * 5
    if gas is None:
        st = state(sp, True, 0)
        for _ in range(400000):
            d = derivs(st, True, Ts)
            Ts = [Ts[j] + 2.0 * d[j] for j in range(5)]
            if max(abs(x) for x in d) < 1e-9:
                break
    st = state(sp, True, 0) if gas is None else state(s_run, fan_on, T[0])
    q_up = g_b * (Ts[3] - Ts[0]) + (g_w + g_slot) * (Ts[3] - Ts[1])
    return dict(steady=Ts, end=T, reach=reach, peak=peak, first_step=first_step, stop_t=stop_t, hat_stop=hat_stop_t,
                hist=hist, g=dict(bore=g_b, slot=g_slot, wires=g_w, cs=g_cs, cb=g_cb, bs=g_bs, ur=g_ur,
                                  room=g_room, sd=g_sd, wall=g_wall), q_up=q_up, st=st, final_speed=s_run)


def sec_head():
    head('E. HEAD HEAT BALANCE ON INDUCTION, STILL AIR (four-node model, B7 air and coefficients)')
    g, g_slot, rows, g_rad = bore_g()
    p(f'  neck bore, fan board top -> plate: {g * 1e3:.1f} mW/K (' + ', '.join(f'{n} {gg * 1e3:.1f}' for n, a, gap, gg in rows) +
      f'; radiation {g_rad * 1e3:.2f}); kidney slots with sponge plugs {g_slot * 1e3:.2f} mW/K into the board side')
    p(f'  arch 5.9: bore 15.6 mW/K (terminals 6.9, inductor 0.4, others 1.7, bare 5.9, radiation 0.7)')
    cmp('neck-bore conductance (mW/K)', (g + g_slot) * 1e3, 15.6, 0.10, '{:.1f}')
    g0, gs0, _, _ = bore_g(gap_top=0.0)
    p(f'  if the terminal tops touch the floor (tolerance stack 0.4 -0.5): bore {(g0 + gs0) * 1e3:.1f} mW/K')
    gw = wires_g()
    gw150 = wires_g(0.150, 0.150)
    p(f'  wires: 2 x 22 AWG over 110 mm + 6 x 28 AWG over 100 mm = {gw * 1e3:.1f} mW/K (the document takes 150 mm: {gw150 * 1e3:.1f})')
    for pn, pk in PACKS.items():
        gcs, info = g_cell_shell(pk)
        gcb, i2 = g_cell_board(pk)
        p(f'  {pn}: cell->shell {gcs:.3f} W/K (over the ring {info["a_under"]:.0f} mm2, free ring {info["a_free"]:.0f} mm2 at fin '
          f'efficiency {info["fin"]:.2f}, U {info["u"]:.0f} W/m2K); cell->board {gcb:.3f} W/K (gap {i2["gap"]:.1f} mm: air {i2["air"]:.3f}, '
          f'RT2 pad {i2["pad"]:.2f}, radiation {i2["rad"]:.3f}); board->shell {g_board_shell():.3f} W/K')
    p(f'  head underside to the drum top by radiation: black (as the document builds it: foil only over the bore) '
      f'{H_R / 0.9 * eps(0.9, 0.9) * 0.85 * A_UNDER * 1e3:.1f} mW/K; bright foil (as the document\'s model assumes) '
      f'{H_R / 0.9 * eps(0.9, 0.05) * 0.85 * A_UNDER * 1e3:.2f} mW/K')
    arch = {'Low': 57.7, 'Medium': 53.9, 'High': 54.3}
    res = {}
    for sp in SP:
        r_doc = head_model(sp, 1, foil_under=True, wires=(0.150, 0.150), series_bp=False)
        r_c = head_model(sp, 1)
        r_p = head_model(sp, 2)
        r_o = head_model(sp, 0)
        r_cf = head_model(sp, 1, foil_under=True)
        r_j = head_model(sp, 1, pack_name='Jauch LP103450JH (first heat tests)')
        r_jp = head_model(sp, 2, pack_name='Jauch LP103450JH (first heat tests)')
        res[sp] = dict(doc=r_doc, c=r_c, p=r_p, o=r_o, cf=r_cf, j=r_j, jp=r_jp)
        p(f'\n  {sp}: steady cell (USE pack), C:')
        p(f'    as the document models it (foil under the head, 150 mm wires, back plate at gas temperature): {r_doc["steady"][0]:.1f}; '
          f'hat {r_doc["steady"][3]:.1f}')
        p(f'    as the document builds it (black underside, real wire lengths, back plate in series): central {r_c["steady"][0]:.1f} '
          f'(optimistic {r_o["steady"][0]:.1f}, pessimistic {r_p["steady"][0]:.1f}); board {r_c["steady"][1]:.1f}; shell {r_c["steady"][2]:.1f}; '
          f'hat {r_c["steady"][3]:.1f} ({r_p["steady"][3]:.1f}); motor {r_c["steady"][4]:.1f} ({r_p["steady"][4]:.1f}); '
          f'heat up the bore and wires {r_c["q_up"]:.2f} W')
        p(f'    same with foil added on the whole underside (r 28-40): {r_cf["steady"][0]:.1f}')
        p(f'    Jauch pack (smaller footprint, PTC, 70 mm wires): central {r_j["steady"][0]:.1f}, pessimistic {r_jp["steady"][0]:.1f}')
        p(f'    after 20 / 60 min (central, USE): {r_c["hist"].get(20, float("nan")):.1f} / {r_c["hist"].get(60, float("nan")):.1f}; '
          f'minutes to 50 C {r_c["reach"].get(50.0, "never")}, to 55 C {r_c["reach"].get(55.0, "never")}')
        cmp(f'cell steady {sp}, document model rebuilt (C)', r_doc['steady'][0], arch[sp], 0.03, '{:.1f}', tol_abs=0.5)
        cmp(f'cell steady {sp}, as built, central (C)', r_c['steady'][0], arch[sp], 0.03, '{:.1f}', 'four-node, black underside',
            tol_abs=0.5)
    # step-up runs
    p('\n  90 minutes started at Low with the cell step-up rule (Low -> Medium):')
    for pn, on, off, stop in (('Jauch LP103450JH (first heat tests)', 55.0, 51.0, 60.0), ('USE-104060 (runtime pack)', 50.0, 46.0, 55.0)):
        for k, lab in ((1, 'central'), (2, 'pessimistic')):
            r = head_model('Low', k, pack_name=pn, stepup=(on, off), stop=stop, minutes=90)
            p(f'    {pn}, {lab}: steps up at {r["first_step"] if r["first_step"] is None else round(r["first_step"])} min, '
              f'peak {r["peak"]:.1f} C, end {r["end"][0]:.1f} C at {r["final_speed"]}, stop ({stop:.0f} C) '
              f'{"never" if r["stop_t"] is None else "at %.0f min" % r["stop_t"]}')
    for pn, on, off, stop in (('USE-104060 (runtime pack)', 50.0, 46.0, 55.0), ('Jauch LP103450JH (first heat tests)', 55.0, 51.0, 60.0)):
        r = head_model('Low', 1, pack_name=pn, stepup=(on, off), stop=stop, minutes=90, foil_under=True)
        p(f'    {pn}, central, with foil on the whole underside: steps up at {round(r["first_step"]) if r["first_step"] else None} min, '
          f'peak {r["peak"]:.1f} C, stop {"never" if r["stop_t"] is None else "at %.0f min" % r["stop_t"]}')
    # sensitivity to stronger outside convection (gas study finding) on induction
    p('\n  outside convection x3 / x5 on induction (central, as built):')
    for mlt in (3.0, 5.0):
        p('    x%.0f: ' % mlt + ', '.join(f'{sp} {head_model(sp, 1, conv_mult=mlt)["steady"][0]:.1f}' for sp in SP))
    return res


def sec_gas():
    head('F. GAS: MINUTES TO THE CELL LIMITS (dummy pack in the pocket, fan at Medium until the hat rule stops it)')
    p('  exhaust from the air round the head as [gasI] (130.5 C in -> 149.7 C out): t_exh = t_air + 19.2 x (t_air - 25) / 105.5')
    arch = {80.0: (15, 20), 100.0: (10, 13), 130.0: (7, 9)}
    out = {}
    for t_air in (80.0, 100.0, 130.0):
        t_exh = t_air + 19.2 * (t_air - 25.0) / 105.5
        line = []
        for lab, qb, con, coff, pk in (
                ('document basis: x1 outside, 0.70 W in the head (USB bench), cell-size pack', 0.70, 1.0, 1.0, 'USE-104060 (runtime pack)'),
                ('x1 outside, supply at E1-J2 (0.15 W), dummy pack', 0.15, 1.0, 1.0, 'dummy pack M-X09 (aluminium)'),
                ('x4 / x1.7 outside [gasT], supply at E1-J2 (0.15 W), dummy pack', 0.15, 4.0, 1.7, 'dummy pack M-X09 (aluminium)'),
                ('x4 / x1.7 outside, live USE cell at 0.32 W (NOT allowed on gas; for scale)', 0.32, 4.0, 1.7, 'USE-104060 (runtime pack)')):
            gas = dict(t_air=t_air, t_exh=t_exh, hat_stop=115.0, conv_on=con, conv_off=coff, q_head_bench=qb, t_soak=t_exh)
            r = head_model('Medium', 1, pack_name=pk, gas=gas, minutes=60)
            out[(t_air, lab)] = r
            line.append((lab, r))
            p(f'  air {t_air:.0f} C, exhaust {t_exh:.0f} C | {lab}: fan stopped by the hat rule at '
              f'{"never" if r["hat_stop"] is None else "%.1f min" % r["hat_stop"]}; pocket 55 C at {r["reach"].get(55.0, "never")} min, '
              f'60 C at {r["reach"].get(60.0, "never")} min; hat after 60 min {r["end"][3]:.0f} C')
        r0 = line[0][1]
        if r0['reach'].get(60.0) is not None:
            cmp(f'gas {t_air:.0f} C air: minutes to 60 C, document basis', r0['reach'][60.0], arch[t_air][1], 0.25, '{:.1f}')
    return out


# =====================================================================================================================
# G. CONTROLLER PINS, I2C, CHARGER TEMPERATURE WINDOW, INTERLOCK
# =====================================================================================================================
PINMAP = {0: 'NTC_BOARD (analogue)', 1: 'NTC_CELL (analogue)', 2: 'SCL', 3: 'BATSENSE (analogue)', 4: 'BTN', 5: 'PGOOD_N',
          6: 'CHG_CE', 7: 'FG_IN', 8: 'SDA', 9: 'BOOT', 10: 'FAN_EN', 18: 'USB D-', 19: 'USB D+', 20: 'ACC_INT',
          21: 'SPEED_PWM'}                                                                     # [arch 5.6]
C3 = dict(available=set(range(0, 11)) | {18, 19, 20, 21}, adc1=set(range(0, 5)), adc2={5}, strap={2, 8, 9},
          usb={18: 'USB D-', 19: 'USB D+'}, uart0={20: 'U0RXD', 21: 'U0TXD (boot ROM prints here)'})


def r_ntc(t, beta=3380.0, r25=10e3):
    return r25 * math.exp(beta * (1 / (t + 273.15) - 1 / 298.15))


def ts_window(beta, pullup=10e3, v_pu=3.3, i_ts=75e-6, lo=0.30, hi=2.10):
    """BQ24075 TS pin: internal 75 uA source into the NTC, window 0.30-2.10 V [HB, DS-recalled there]. With an extra
    pull-up to 3.3 V (the architecture's 'RT1 ... 10 k to 3.3 V ... to GPIO0' on the same NTC) the pin sits at
    V = (i_ts + v_pu / Rp) / (1 / R + 1 / Rp)."""
    def v(t):
        r = r_ntc(t, beta)
        if pullup is None:
            return i_ts * r
        return (i_ts + v_pu / pullup) / (1 / r + 1 / pullup)
    t_cold = bisect(lambda t: v(t) - hi, -40.0, 150.0)
    t_hot = bisect(lambda t: v(t) - lo, -40.0, 200.0)
    return t_cold, t_hot, v(25.0)


def sec_pins():
    head('G. ESP32-C3 PIN MAP, I2C BUS, CHARGER WINDOW, INTERLOCK')
    used = list(PINMAP)
    p(f'  pins used: {len(used)} of the {len(C3["available"])} the MINI-1 brings out; duplicates: '
      f'{len(used) - len(set(used))}; not available on the module: {sorted(set(used) - C3["available"]) or "none"}')
    for g_, net in PINMAP.items():
        notes = []
        if 'analogue' in net:
            notes.append('ADC1 ok' if g_ in C3['adc1'] else 'NOT ADC1 (ADC2 unreliable on the C3 with radio/USB use)')
        if g_ in C3['strap']:
            notes.append({2: 'strapping: needs high at reset; the SCL pull-up gives it (no slave holds SCL)',
                          8: 'strapping: must be high for download mode; a slave stuck mid-read can hold SDA low '
                             '(clock 9 pulses at start; SPI boot is not affected)',
                          9: 'strapping: BOOT button with pull-up'}[g_])
        if g_ in C3['usb']:
            notes.append('built-in USB: correct pin')
        if g_ in C3['uart0']:
            notes.append(C3['uart0'][g_] + ('; toggles the SPEED wire at reset while the driver is unpowered (harmless; '
                                             '10 k series on the fan board limits the current to 0.3 mA)' if g_ == 21 else ''))
        if g_ == 7:
            notes.append('FG up to 1,400 Hz: the ESP32-C3 has no pulse-counter unit: count by GPIO interrupt (1.4 k/s) or RMT')
        p(f'    GPIO{g_:<2d} {net:22s} ' + '; '.join(notes))
    addrs = {'AW9523B': 0x58, 'LIS2DH12': 0x19, 'INA219': 0x40, 'ADS1115 #1': 0x48, 'ADS1115 #2': 0x49, 'MCF8316A': 0x01}
    p(f'  I2C addresses: ' + ', '.join(f'{k} 0x{v:02X}' for k, v in addrs.items()) +
      f'; clash: {"none" if len(set(addrs.values())) == len(addrs) else "YES"}; 0x01 lies in the reserved block 0x00-0x07: '
      f'most scanners skip it, so `i2c scan` must probe it explicitly')
    # bus capacitance with four 2N7002 on the cable side (two at the head, two at the fan board's driver isolator)
    c_bus = 10e-12 + 8e-12 + 4 * 20e-12 + 3 * 8e-12 + 10e-12
    p(f'  cable-side bus: cable 100 mm about 10 pF, tracks 8, four 2N7002 about 20 pF each at low Vds, INA219 + 2 x ADS1115 about 8 each, '
      f'connectors 10 -> {c_bus * 1e12:.0f} pF; rise 0.8473 x 4.7 k x C = {0.8473 * 4700 * c_bus * 1e9:.0f} ns (standard mode 1,000 ns): 100 kHz ok')
    p('  MCF8316A (A variant) [R10 4.3]: no clock stretching, TI asks 100 us between bytes; I2C traffic while the motor turns is '
      'reported to stop the A variant -> configure only while stopped, command by PWM on SPEED, read speed from FG')
    # TS window
    head('G2. CHARGER TEMPERATURE WINDOW (BQ24075 TS)')
    for beta in (3380.0, 3950.0):
        c0, h0, v0 = ts_window(beta, pullup=None)
        c1, h1, v1 = ts_window(beta)
        p(f'  NTC B {beta:.0f}: TS alone (B2 design, TH1 under the pack): charges {c0:.1f} to {h0:.1f} C (V_TS at 25 C {v0:.2f} V) | '
          f'TS shared with a 10 k pull-up to 3.3 V for GPIO0 (as the architecture writes RT1): charges {c1:.1f} to {h1:.1f} C '
          f'(V_TS at 25 C {v1:.2f} V)')
    p('  RT1 sits on the board\'s top face beside the charger (charger loss 0.6-1.25 W while charging [HB 3.2]); B2 had the TS '
      'thermistor TH1 under the pack on a gap pad. The hardware window should read the cell, not the charger.')
    # interlock
    head('G3. INTERLOCK AND FALL-BACK')
    p('  Hall output (push-pull, low = magnet) -> 1 k -> DRVOFF with 10 k to AVDD: cartridge in 3.3 x 1/11 = '
      f'{3.3 / 11:.2f} V (low); out: 3.3 V (high, bridge off). Drum cable unplugged: DRVOFF pulled high: off. Good.')
    p('  Fall-back ESC on pads P1-P6 takes 9 V after the thermostat and drives the motor directly: DRVOFF does not act on it, '
      'so the hardware cartridge interlock of brief 10.7 is lost in the fall-back.')
    p('  With +3V3_SW on and VM off (fan off), the Hall output high drives 3.3 V through 1 k into DRVOFF of an unpowered MCF8316A; '
      'whether DRVOFF has a clamp to AVDD (which would back-power AVDD and the isolator gates) is UNCONFIRMED [R10 pins: '
      'internal pull-down unconfirmed]: 2.7 mA at most through the 1 k.')


# =====================================================================================================================
# H. MATERIALS AND PARTS AGAINST THEIR LIMITS
# =====================================================================================================================
def hoop(rpm, r_mm, rho=1010.0):
    w = rpm * PI / 30
    return rho * (w * r_mm * 1e-3) ** 2 / 1e6        # thin rotating ring, MPa


def sec_materials(hat_res, head_res):
    head('H. MATERIALS AND PARTS AGAINST THEIR LIMITS (induction central / pessimistic; and at the firmware gas limits)')
    m1 = MOT['Flash 2004 1800KV']
    hp = max(head_res[sp]['p']['steady'][3] for sp in SP)
    hp_noup = max(v[3]['pessimistic'][1] for v in hat_res.values())
    mp = max(head_res[sp]['p']['steady'][4] for sp in SP)
    p(f'  hat on induction: {min(head_res[sp]["c"]["steady"][3] for sp in SP):.0f}-{max(head_res[sp]["c"]["steady"][3] for sp in SP):.0f} C '
      f'central, {hp:.0f} C pessimistic with the head taking heat, {hp_noup:.0f} C with none taken (the document\'s table method)')
    p(f'  motor (magnets N52SH 150 C, bearings and grease UNCONFIRMED): {mp:.0f} C pessimistic on induction')
    # gas: hat at its 115 C stop with the gas at the fan where that happens (Medium)
    c = capped(m1, 'Medium', 3.7)
    qb = c['e']['p_drv'] + c['b']['boost_loss'] + c['b']['p9']
    qm = c['e']['p_loss']
    tg_stop = bisect(lambda tg: hat_steady(qb, qm, tg, 1)[0] + qb * SET['r_pad'][1] + 2.0 - 115.0, 60.0, 160.0)
    th, tm_stop, _ = hat_steady(qb, qm, tg_stop, 1)
    tm = tm_stop
    p(f'  hat rule (115 C on RT1) fires at about {tg_stop:.0f} C of gas at the fan (Medium, central; the document says about 100 C); '
      f'motor then {tm:.0f} C')
    for tg in (120.0, 130.0, 150.0):
        th, tm, _ = hat_steady(qb, qm, tg, 1)
        p(f'  gas {tg:.0f} C at the fan with the fan running (if the hat rule did not fire): hat {th:.0f} C, motor {tm:.0f} C '
          f'(magnet limit 150 C, 145 C with 5 K margin)')
    # wheel
    for rpm, lab in ((6756, 'High, induction'), (9000, 'bench step P4'), (12000, 'headroom / bench E6 speed')):
        s_rim, s_lip = hoop(rpm, 40.0), hoop(rpm, 30.1)
        p(f'  wheel at {rpm} rpm ({lab}): hoop stress about {s_rim:.2f} MPa at the rim, {s_lip:.2f} MPa at the shroud lip '
          f'(PA12 48 MPa at 23 C, about 10 MPa at 130 C est.); radial growth at the lip with E 300 MPa (hot) '
          f'{s_lip / 300 * 30.1:.3f} mm against 1.09 mm worst clearance')
    p(f'  hub ring PA12 (CTE about 1.0e-4/K) on the aluminium spigot (2.3e-5/K): at +80 K the 0.15 mm side play grows by '
      f'{30.15 * (1.0e-4 - 2.3e-5) * 80 / 2:.2f} mm; the wheel is then centred only by the clamp of 3 x M2 countersunk heads in nylon')
    rows = [
        ('PA12 drum, drum top, wheel, seam (110 C continuous, 150 C minutes)', '62-80 C (exhaust)', 'exhaust 130 C rule: 130 C; '
         'after a stop the drum soaks at the air round it (130 C on a medium flame in still air)', 'minutes only on gas'),
        ('PA12 neck and pilasters round the hat', f'80-{hp:.0f} C', 'hat stop 115 C, soak above it after the stop',
         'over 110 C continuous at the hat stop'),
        ('WAGO 2060 and PicoBlade on the fan board (105 C)', f'about {hp:.0f}-{hp_noup:.0f} C at worst', '115 C at the hat stop; more in the soak',
         'margin 9-15 K on induction; over the rating on gas before the firmware stops'),
        ('TPS259621 eFuse, INA219, ADS1115 (125 C), commercial TPS61088RHLR (TJ 125 C)', 'about 95-105 C', 'about 120-130 C',
         'at or over the rating at the hat stop'),
        ('Thermostat 130 +-5 C (opens 125 C at the earliest)', f'{hp_noup:.0f} C worst', 'opens before the exhaust 130 C rule', '29 K or more on induction'),
        ('Motor magnets N52SH (150 C stated by seller)', f'{mp:.0f} C', f'{tm_stop:.0f} C at the hat stop; 144 C at 130 C gas if the '
         'hat rule were missing', 'ok if the hat rule works'),
        ('Head board 85 C parts (BQ24075, AW9523B, LIS2DH12, TPS63001, JST PH, switches)', '55-60 C', 'cell stop 60 C; a dummy pack '
         'has no stop: head settles 90-112 C on gas if the lid stays on', 'no rule on the board sensor RT1'),
        ('Ready-made PicoBlade cables 15134 (insulation rating UNCONFIRMED, often 80 C PVC)', 'slack in the neck at 80-95 C',
         'on gas: neck and drum above 100 C', 'check the wire rating; PTFE or silicone wire if 80 C'),
    ]
    for r in rows:
        p('  - ' + ' | '.join(r))


# =====================================================================================================================
# I. FIRMWARE ARITHMETIC
# =====================================================================================================================
def sec_firmware():
    head('I. FIRMWARE PLAN: ESTIMATES THE FIRMWARE DEPENDS ON')
    for u, rpm in ((1.0, 9000), (0.2, 9000)):
        w = rpm * PI / 30
        p(f'  unbalance {u} g mm at {rpm} rpm: {u * 1e-6 * w * w:.2f} N; {u} g mm at r 24 = {u / 24 * 1000:.1f} mg (arch 0.89 N, 8.3 mg)')
    m1 = MOT['Flash 2004 1800KV']
    # battery current estimate 'W at 9 V / (0.92 x cell voltage) + 0.03 A' against the model
    for v in (3.9, 3.5, 3.3):
        c = capped(m1, 'High', v)
        b = c['b']
        p9 = c['e']['p_bus']
        est_oc = p9 / (0.92 * v) + 0.03
        est_term = p9 / (0.92 * b['v_term_board']) + 0.03
        p(f'  High at {v} V open: true battery current {b["i"]:.2f} A; firmware estimate with the open-circuit voltage '
          f'{est_oc:.2f} A ({(est_oc / b["i"] - 1) * 100:+.0f} %), with the loaded voltage at the board {est_term:.2f} A '
          f'({(est_term / b["i"] - 1) * 100:+.0f} %)')
    # balancing: aliasing of blade-pass and electrical orders at 400 Hz output data rate
    for rpm in (4800.0, 6000.0):
        fr = rpm / 60
        for odr in (400.0, 1344.0):
            al = []
            for order, lab in ((7, '7x electrical'), (11, '11x blade pass'), (2, '2x')):
                f = order * fr
                fa = abs(f - round(f / odr) * odr)
                al.append(f'{lab} {f:.0f} Hz -> {fa:.0f} Hz')
            p(f'  balance at {rpm:.0f} rpm (1x = {fr:.0f} Hz), accelerometer ODR {odr:.0f} Hz: ' + '; '.join(al))
    p('  LIS2DH12 output data rate is a nominal value (internal oscillator; tolerance about +-10 %, recalled): an alias that '
      'lands near 1x moves with it, so choose a speed and rate where no order falls within 15 % of 1x')
    # heat rules on gas: the order in which they fire, from section H
    p('  heat-rule order on a medium flame (Medium, central): the hat rule (115 C) fires first at about 100 C of gas at the fan; '
      'the exhaust 110 C "go to High" and 130 C stop, and the intake 120 C stop, can then only act on a stopped fan')
    c_m = capped(m1, 'Medium', 3.7)
    c_h = capped(m1, 'High', 3.7)
    for tg in (100.0, 110.0):
        thm = hat_steady(c_m['e']['p_drv'] + c_m['b']['boost_loss'], c_m['e']['p_loss'], tg, 1)[0]
        thh = hat_steady(c_h['e']['p_drv'] + c_h['b']['boost_loss'], c_h['e']['p_loss'], tg, 1)[0]
        p(f'  gas {tg:.0f} C at the fan: hat at Medium {thm:.0f} C, at High (2.0 A) {thh:.0f} C: "go to High" makes the hat '
          f'{thh - thm:+.0f} K hotter and adds {c_h["b"]["head"] - c_m["b"]["head"]:.2f} W in the head')


def main():
    sec_air()
    sec_motor()
    rows = sec_power()
    hat_res = sec_hat(rows)
    head_res = sec_head()
    sec_gas()
    sec_pins()
    sec_materials(hat_res, head_res)
    sec_firmware()
    head('SUMMARY: MY NUMBER AGAINST THE DOCUMENT\'S')
    for w, a, b, v, n in COMPARE:
        p(f'  {v:8s} {w}: mine {a}, document {b}' + (f'  ({n})' if n else ''))
    nd = sum(1 for c in COMPARE if c[3] != 'agrees')
    p(f'\n  {len(COMPARE)} comparisons, {len(COMPARE) - nd} agree, {nd} differ')
    with open(__file__.replace('.py', '.out'), 'w') as f:
        f.write('\n'.join(OUT) + '\n')


if __name__ == '__main__':
    main()
