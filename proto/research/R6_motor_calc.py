"""R6: the flat fan motor that sits inside the wheel's hub cup (low-profile P1, brief section 10).

Run:  python3 R6_motor_calc.py        (numpy not needed; imports R3_motor_sizing, which imports
                                       proto/docs/P1_airpath_check.py, so the duty is exactly R3's)

EVERY NUMBER IS AN ESTIMATE unless a source is named. Nothing here has been measured.
Sources: [web] = a web search result (see R6_search_log.txt); [R3] = R3_fan_motor_driver.md and
R3_motor_sizing.py; [V4] = cad/PARAMS_v4.md; (est.) = my estimate, method given in the comment.

What it does
1. Duty: speed and shaft torque at Low / Medium / High on induction, the highest design speed
   (gas 125 C, High, filter due) and the 30 % speed headroom, taken from R3_motor_sizing.table().
2. For each candidate motor: torque constant, phase current, copper loss, iron + friction loss
   (scaled from the maker's no-load current), motor efficiency, driver loss, the lowest driver
   supply voltage for the headroom speed, the electrical frequency, the heat the motor leaves in
   the drum.
3. The height stack inside the hub cup for every motor looked at (what clears, what does not).
4. Balance: the force of the target unbalance, and the four-run (magnitude-only) balancing
   solution the firmware can use with the board's accelerometer, with a self-test.
5. Magnet temperature: the gas temperature at the fan each magnet grade allows.
"""
import cmath
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import R3_motor_sizing as R3  # noqa: E402

SQ3 = math.sqrt(3.0)

# ------------------------------------------------------------------------------------------ 1. duty
# R3 central fan efficiency 0.35; "rough wheel" 0.28 (sizing case). Torque in mN m.
HEADROOM = 1.3


def duty_points():
    """Return the operating points used below: (label, rpm, torque_mNm, gas_C)."""
    rows = R3.table()
    d = {(c, sp, f): (Tg, pt) for c, sp, f, Tg, Q, p, pt in rows}
    pts = []
    for sp in ('Low', 'Medium', 'High'):
        for f in ('clean', 'due'):
            Tg, pt = d[('induction', sp, f)]
            pts.append((f'induction {sp} {f}', pt['rpm'], pt['torque'], Tg))
    Tg, top = d[('gas 125 C', 'High', 'due')]
    pts.append(('HIGHEST DESIGN: gas 125 C High due', top['rpm'], top['torque'], Tg))
    # Headroom (ruling 7.1, brief 10.2): 1.3 x the highest design speed. Two readings of the torque:
    #  (a) weak wheel: the real wheel needs 1.3 x the speed for the same air. Air power is the same;
    #      with the rough-wheel efficiency 0.28 the shaft power is the design point's 'shaft_low'
    #      (1.25 x central) and the torque = shaft_low / (1.3 omega) (= 0.96 x the central design
    #      torque). Used to size the supply.
    #  (b) same system curve: the expected wheel simply run 1.3 x faster (more air): torque x 1.69,
    #      shaft power x 2.2 (21 W). The fan power cap never allows it; shown as an upper bound.
    n_h = top['rpm'] * HEADROOM
    w_h = n_h * math.pi / 30
    pts.append(('HEADROOM (a) weak wheel, gas 125 C', n_h, top['shaft_low'] / w_h * 1e3, Tg))
    pts.append(('HEADROOM (b) same curve, gas 125 C', n_h, top['torque'] * HEADROOM ** 2, Tg))
    Tg, hi = d[('induction', 'High', 'due')]
    n_i = hi['rpm'] * HEADROOM
    pts.append(('headroom induction only (a), High due', n_i, hi['shaft_low'] / (n_i * math.pi / 30) * 1e3, Tg))
    Tg, hc = d[('induction', 'High', 'clean')]
    n_c = hc['rpm'] * HEADROOM
    pts.append(('headroom induction (a), High clean (8,737)', n_c, hc['shaft_low'] / (n_c * math.pi / 30) * 1e3, Tg))
    return pts


# ------------------------------------------------------------------------------------------ 2. motors
# kv: rpm/V (maker); rm: line-to-line ohm at 25 C; p0, n0: no-load loss (Io x 10 V) at the no-load
# speed KV x 10 V; l_ll: line-to-line inductance, H (est.); pp: pole pairs (12N14P -> 7).
#
# Iron + bearing + windage loss scaled from the no-load point: P_fe(n) = p0 * (n / n0) ** x,
# x = 1.5 central (R3), 1.3 (more loss at our low speeds) to 1.8 (less). Anchored at n0, which is
# 2 to 4 times our speeds, so the spread is wide (about a factor of 2 at 5,000 rpm).
#
# Where a maker gives no Io or Rm, they are estimated from the same-size motors that do:
#   loss coefficient c = p0 / n0^1.5: EMAX ECO II 2004 2.47e-6 (1600 / 2000 / 2400 KV) [web S3, S4],
#   T-Motor F2004 1.71e-6 (1700 KV) / 1.69e-6 (3000 KV) [web S2]; Scorpion SII-2205 2.36e-6 [R3].
#   Rm * KV^2: EMAX 2004 1600 KV 5.1e5, T-Motor F2004 1700 KV 6.4e5, 3000 KV 8.1e5 [web].
#   Inductance: no maker figure found; 30 uH line-to-line at 2,000 KV for a 20 x 4 mm stator (est.),
#   scaled with (2000/KV)^2; 0.85 x that for an 18 x 4 stator. The MCF8316A's MPET measures it.
def c_from(io_10v, kv):
    """Loss coefficient c (W / rpm^1.5) from the no-load current at 10 V."""
    return io_10v * 10.0 / (kv * 10.0) ** 1.5


C_FLASH2004 = 2.1e-6     # (est.) between EMAX (2.47e-6) and T-Motor (1.70e-6); no Io published
C_FLASH1804 = 0.81 * C_FLASH2004   # (est.) iron volume (18/20)^2 of the 2004
MOTORS = {
    # FIRST CHOICE. KV 1800, 12N14P, N52SH on the maker page [web S26-S28]. Rm, Io not published.
    'FlyFishRC Flash 2004 1800KV': dict(kv=1800, rm=0.18, c=C_FLASH2004, l_ll=30e-6 * (2000 / 1800) ** 2,
                                        pp=7, src='KV, 12N14P [web]; Rm est. 0.15-0.22 (from EMAX/T-Motor 2004); Io est.'),
    # SECOND SOURCE. KV 2450, 12N14P, N52SH per resellers [web S9, S20].
    'FlyFishRC Flash 1804 2450KV': dict(kv=2450, rm=0.12, c=C_FLASH1804, l_ll=0.85 * 30e-6 * (2000 / 2450) ** 2,
                                        pp=7, src='KV, 12N14P [web]; Rm est. 0.09-0.16; Io est.'),
    # Different maker, fits the envelope, magnet grade NOT stated (induction / bench fallback).
    'T-Motor F2004 1700KV': dict(kv=1700, rm=0.221, c=c_from(0.38, 1700), l_ll=30e-6 * (2000 / 1700) ** 2,
                                 pp=7, src='Rm 0.221, Io 0.38 A at 10 V, 12N14P [web S2]'),
    # SH magnets stated by the maker, but probably too tall (19.2 mm overall, body not known).
    'EMAX ECO II 2004 2000KV': dict(kv=2000, rm=0.200 * (1600 / 2000) ** 2, c=c_from(0.7, 2000),
                                    l_ll=30e-6, pp=7, src='Io 0.7 A at 10 V [web S3]; Rm est. from the 1600KV'),
    'EMAX ECO II 2004 1600KV': dict(kv=1600, rm=0.200, c=c_from(0.5, 1600), l_ll=30e-6 * (2000 / 1600) ** 2,
                                    pp=7, src='Rm 0.200, Io 0.5 A at 10 V, 12N14P [web S4]'),
    # Same body as the first choice, 4S winding: lowest voltage, highest current.
    'FlyFishRC Flash 2004 2900KV': dict(kv=2900, rm=0.18 * (1800 / 2900) ** 2, c=C_FLASH2004,
                                        l_ll=30e-6 * (2000 / 2900) ** 2, pp=7, src='KV [web]; Rm, Io est.'),
}

# Driver (MCF8316A, R3): HS + LS 95 mOhm at 25 C [R3 web]; 0.14 ohm hot (R3 est.) -> 0.07 ohm per
# switch in each phase path. Switching 2 % of motor input, standing loss 0.15 W (R3 est.).
R_SW_HOT = 0.07
DRV_FIXED_W = 0.15
DRV_SW_FRAC = 0.02
R_SUPPLY = 0.08       # (est.) fire thermostat + e-fuse + shunt + traces between boost and driver
M_MAX = 0.95          # (est., UNCONFIRMED) usable line-line peak / VM: dead time and current-sense windows
KV_TOL = 0.95         # (est.) a motor 5 % slower than its label needs 5 % more voltage
# Temperatures (est.): magnets and copper about 20 K over the gas on gas, 15 K over it on induction.
BR_TC = -0.0012       # NdFeB reversible Br coefficient, about -0.11 to -0.12 %/K (recalled)
CU_TC = 0.00393       # copper resistance, per K


def kt_dc(kv):
    """Hobby 'DC' torque constant, N m per A of 6-step current (R3 used this): 60 / (2 pi KV)."""
    return 60.0 / (2 * math.pi * kv)


def motor_point(m, rpm, torque_mNm, gas_C, x=1.5, cold_voltage=True):
    """Field-oriented drive, Id = 0, sinusoidal back-EMF.

    Hobby KV is measured with a 6-step drive at no load: the line-line back-EMF averaged over a
    60 degree window equals the DC bus, so its peak is E_ll = 1.047 n / KV. With FOC the torque is
    T = 1.5 p lambda Iq = 0.907 Kt_dc Iq_pk, and the copper loss 1.5 Iq_pk^2 (Rm / 2).
    """
    w = rpm * 2 * math.pi / 60
    t_mag = gas_C + 20.0 if gas_C > 90 else gas_C + 15.0
    br = 1 + BR_TC * (t_mag - 25.0)                # back-EMF and torque per amp, hot
    rcu = 1 + CU_TC * (t_mag - 25.0)
    n0 = m['kv'] * 10.0
    p0 = m['c'] * n0 ** 1.5
    p_fe = p0 * (rpm / n0) ** x
    T = torque_mNm * 1e-3 + p_fe / w               # shaft + drag torque that the current must make
    kt = kt_dc(m['kv'])
    iq_pk = T / (0.907 * kt * br)
    i_rms = iq_pk / math.sqrt(2)
    rph = m['rm'] / 2 * rcu
    p_cu = 1.5 * iq_pk ** 2 * rph
    p_shaft = torque_mNm * 1e-3 * w
    p_in_motor = p_shaft + p_fe + p_cu
    p_drv = DRV_FIXED_W + 1.5 * iq_pk ** 2 * R_SW_HOT + DRV_SW_FRAC * p_in_motor
    # voltage: cold magnets (worst for voltage) and a 5 % slow motor, hot copper (worst drop)
    br_v = 1.0 if cold_voltage else br
    e_ph = 1.047 * rpm / (m['kv'] * KV_TOL) * br_v / SQ3
    we = w * m['pp']
    v_ph = abs(complex(e_ph + iq_pk * (rph + R_SW_HOT), we * m['l_ll'] / 2 * iq_pk))
    vbus_drv = SQ3 * v_ph / M_MAX
    i_bus = (p_in_motor + p_drv) / vbus_drv
    vbus = vbus_drv + i_bus * R_SUPPLY
    return dict(kt=kt * 1e3, iq_pk=iq_pk, i_rms=i_rms, p_fe=p_fe, p_cu=p_cu, p_loss=p_fe + p_cu,
                eta=p_shaft / p_in_motor, p_drv=p_drv, p_el=p_in_motor + p_drv, vbus=vbus,
                f_el=rpm / 60 * m['pp'], t_mag=t_mag, p_shaft=p_shaft, p0=p0, io=p0 / 10.0)


# ------------------------------------------------------------------------------------------ 3. stack
# Frame [V4]: z = 0 at the dome top at the hole edge. Wheel back plate z 23.5-24.3; guard z 9.5-10.0;
# plate z 25.5-27.0. Brief 10.2: the hat rises at most 3.5 mm above the drum top -> hat top 30.5;
# ceiling 1.5 thick -> motor mounting face z 29.0 at most. Adapter floor 1.2 under the bell face
# (countersunk M2 heads flush). Rules from the task: hub nose >= 13.5 (V4 14.5), shaft tip >= 11.0.
Z_HAT_TOP_MAX = 30.5
HAT_CEILING = 1.5
Z_MOUNT = Z_HAT_TOP_MAX - HAT_CEILING      # 29.0
ADAPTER_FLOOR = 1.2
Z_NOSE_MIN, Z_TIP_MIN = 13.5, 11.0
Z_BACKPLATE_LOW = 23.5
# Design choice (this report): one hat for every motor that fits. The hat is made for the tallest
# body that still fits with no shim (13.8, T-Motor F2004), so the bell face sits at z 15.2; shorter
# motors get shim rings (0.1 to 1.0 mm) between their base and the hat ceiling to bring their bell
# face down to the same z 15.2. Shims only lower a motor, so the tallest body sets the hat.
H_DESIGN = 13.8
Z_BELL_NOM = Z_MOUNT - H_DESIGN            # 15.2

# name: (OD, H mount face -> bell face, stub beyond the bell face, source note)
STACK = {
    'FlyFishRC Flash 2004 (1800 / 2900 KV)': (26.0, 13.5, 3.0,
        '16.5 overall [web S27]; H and stub split NOT published: taken as the Flash 1804 split (est.)'),
    'FlyFishRC Flash 1804 (2450 KV)': (23.8, 13.5, 3.0,
        '16.5 overall [web S10, S15]; body 13.5 [web S10, one listing]; stub = difference'),
    'T-Motor F2004 (1700 / 3000 KV)': (24.3, 13.8, 3.5,
        '17.25 overall [web S2]; body 13.8 [web S24]; shaft 3.5 [web S12]: 13.8 + 3.5 = 17.3 checks'),
    'BETAFPV 2004 (1700 / 3000 KV)': (24.6, 13.4, 3.8,
        '17.2 overall, shaft 3.8 [web S1]; body = difference IF 17.2 includes the shaft (as T-Motor)'),
    'EMAX ECO II 2004, stub 3.5 (est.)': (24.7, 15.7, 3.5, '19.2 overall [web S3]; split unknown'),
    'EMAX ECO II 2004, stub 4.5 (est.)': (24.7, 14.7, 4.5, '19.2 overall [web S3]; split unknown'),
    'iFlight XING 2005': (26.8, 15.0, 4.0, '19 overall, shaft protrusion 4 [web S7]'),
    'BrotherHobby Avenger LR 2004 (M5)': (24.6, 15.9, 8.0, 'body 15.9 [web S5]; M5 shaft about 8 (recalled)'),
    'Scorpion SII-2205 (R3, withdrawn)': (27.9, 23.0, 16.0, '[R3]'),
}


def stack(H, stub, OD):
    shim = max(0.0, H_DESIGN - H)
    z_bf = Z_MOUNT - shim - H
    nose = z_bf - ADAPTER_FLOOR
    tip = z_bf - stub
    ok_nose = nose >= Z_NOSE_MIN - 1e-9
    ok_tip = tip >= Z_TIP_MIN - 1e-9
    ok_od = OD <= 28.0
    wheel_drop = max(0.0, Z_BELL_NOM - z_bf)      # mm the whole wheel sits lower than designed
    return dict(shim=shim, z_bf=z_bf, nose=nose, tip=tip, ok=ok_nose and ok_tip and ok_od and H <= 14.5,
                ok_nose=ok_nose, ok_tip=ok_tip, ok_od=ok_od, drop=wheel_drop,
                cup=Z_BACKPLATE_LOW - Z_BELL_NOM)


# ------------------------------------------------------------------------------------------ 4. balance
def unbalance_force(u_gmm, rpm):
    w = rpm * 2 * math.pi / 60
    return u_gmm * 1e-6 * w * w


def four_run(a0, a1, a2, a3, m_trial_mg, angles=(0.0, 120.0, 240.0)):
    """Four-run balancing without a phase reference (magnitudes of the 1x vibration only).

    a0: 1x amplitude as found; a1..a3: with the trial mass at angles[0..2] (degrees from mark 0, in
    the direction of rotation). Model: A_k = |V0 + T e^{j th_k}|, V0 the original vector, T the
    trial mass's effect. Returns (correction mass mg, correction angle deg, |T|, residual check).
    """
    T2 = (a1 ** 2 + a2 ** 2 + a3 ** 2) / 3.0 - a0 ** 2
    if T2 <= 0:
        raise ValueError('trial mass too small to see: use a bigger one')
    T = math.sqrt(T2)
    # a_k^2 = a0^2 + T^2 + 2 a0 T cos(phi - th_k), phi = angle of V0 relative to T's direction
    cs = sn = 0.0
    for a, th in zip((a1, a2, a3), angles):
        k = (a ** 2 - a0 ** 2 - T2) / (2 * a0 * T)
        cs += k * math.cos(math.radians(th))
        sn += k * math.sin(math.radians(th))
    phi = math.degrees(math.atan2(sn, cs))           # where the unbalance 'points', in trial terms
    m_corr = m_trial_mg * a0 / T
    ang_corr = (phi + 180.0) % 360.0
    return m_corr, ang_corr, T


def _four_run_selftest():
    # synthetic rotor: unbalance 1.30 g mm at 75 deg; trial 20 mg at r 33 = 0.66 g mm; sensitivity
    # 2.0 mg (of acceleration) per g mm (arbitrary); no phase available to the solver.
    s = 2.0
    v0 = cmath.rect(1.30 * s, math.radians(75))
    t = 0.66 * s
    amps = [abs(v0)] + [abs(v0 + cmath.rect(t, math.radians(th))) for th in (0, 120, 240)]
    m, ang, T = four_run(*amps, m_trial_mg=20.0)
    # exact answer: 1.30 / 0.66 * 20 = 39.4 mg at 255 deg
    return amps, m, ang


# ------------------------------------------------------------------------------------------ 5. heat
# Motor wholly inside the hub cup. Paths (est.): stator -> base -> hat -> plate -> gas under the plate
# and neck air (about 0.04-0.08 W/K); bell -> aluminium hub-cup floor and wall -> inflow at the eye
# (about 0.05-0.10 W/K with the cup's vent holes); enclosed air -> printed parts (small). Total
# 0.10 to 0.20 W/K; R3 had 0.10-0.15 W/K for a bell open to the eye.
G_MOTOR = (0.10, 0.20)
GRADES = {'N52 (80 C)': 80, 'N52H (120 C)': 120, 'N52SH (150 C)': 150, 'UH (180 C)': 180}
MARGIN_K = 5.0


if __name__ == '__main__':
    pts = duty_points()
    print('R6 duty (from R3_motor_sizing.py; central fan efficiency 0.35, rough wheel 0.28):')
    for lab, rpm, tq, Tg in pts:
        print(f'  {lab:42s} {rpm:7.0f} rpm  {tq:6.2f} mN m  shaft {tq * 1e-3 * rpm * math.pi / 30:5.2f} W  gas {Tg:5.1f} C')

    print('\nMotor at each point (FOC, Id = 0; iron + friction from the no-load loss, speed^1.5 central,'
          ' [speed^1.3 .. speed^1.8] in brackets):')
    summary = {}
    for name, m in MOTORS.items():
        n0 = m['kv'] * 10
        print(f'\n  {name}: KV {m["kv"]}, Kt {kt_dc(m["kv"]) * 1e3:.2f} mN m/A (hobby DC), Rm {m["rm"]:.3f} ohm, '
              f'no-load loss {m["c"] * n0 ** 1.5:.2f} W at {n0} rpm (Io {m["c"] * n0 ** 1.5 / 10:.2f} A at 10 V), '
              f'L_ll {m["l_ll"] * 1e6:.0f} uH (est.)   [{m["src"]}]')
        rows = []
        for lab, rpm, tq, Tg in pts:
            r = motor_point(m, rpm, tq, Tg)
            lo = motor_point(m, rpm, tq, Tg, x=1.8)
            hi = motor_point(m, rpm, tq, Tg, x=1.3)
            rows.append((lab, r))
            print(f'    {lab:42s} Iq {r["iq_pk"]:4.2f} A pk ({r["i_rms"]:4.2f} A rms)  copper {r["p_cu"]:4.2f} W  '
                  f'iron+friction {r["p_fe"]:4.2f} W [{lo["p_fe"]:4.2f}..{hi["p_fe"]:4.2f}]  '
                  f'motor eff {r["eta"] * 100:3.0f} % [{hi["eta"] * 100:3.0f}..{lo["eta"] * 100:3.0f}]  '
                  f'heat in drum {r["p_loss"]:4.2f} W  driver {r["p_drv"]:4.2f} W  '
                  f'VM needed {r["vbus"]:4.1f} V  f_el {r["f_el"]:5.0f} Hz')
        summary[name] = rows

    print('\nLowest motor-driver supply (VM, at the boost output) for the 30 % headroom, cold magnets, '
          'KV -5 %, hot copper, m_max 0.95:')
    print('  (a) = weak-wheel torque (sizes the supply); (b) = same-curve torque (upper bound, 21 W shaft); '
          'L x0.5 / x2 shows the inductance spread')
    for name, m in MOTORS.items():
        out = []
        for lab, rpm, tq, Tg in pts:
            if lab.startswith('HEADROOM'):
                v = motor_point(m, rpm, tq, Tg)['vbus']
                m_lo = dict(m, l_ll=m['l_ll'] * 0.5)
                m_hi = dict(m, l_ll=m['l_ll'] * 2.0)
                out.append(f'{lab[:12]}: {v:4.1f} V [{motor_point(m_lo, rpm, tq, Tg)["vbus"]:4.1f}..'
                           f'{motor_point(m_hi, rpm, tq, Tg)["vbus"]:4.1f}]')
        print(f'  {name:30s} ' + '   '.join(out))

    print('\nSame, realistic: gas headroom with the magnets hot (gas + 20 K, back-EMF lower), induction headroom with'
          ' magnets at induction temperature; KV -5 %, m_max 0.95. RECOMMENDED VM = the larger, + about 5 %:')
    vm_rec = {}
    for name, m in MOTORS.items():
        ga = [p for p in pts if p[0].startswith('HEADROOM (a)')][0]
        ia = [p for p in pts if p[0].startswith('headroom induction')][0]
        v_gas = motor_point(m, ga[1], ga[2], ga[3], cold_voltage=False)['vbus']
        v_ind = motor_point(m, ia[1], ia[2], ia[3], cold_voltage=False)['vbus']
        v_gas_b = motor_point(m, ga[1], [p for p in pts if p[0].startswith('HEADROOM (b)')][0][2], ga[3],
                              cold_voltage=False)['vbus']
        rec = max(v_gas, v_ind) * 1.05
        vm_rec[name] = rec
        print(f'  {name:30s} gas headroom (a) {v_gas:4.1f} V, (b) {v_gas_b:4.1f} V; induction headroom {v_ind:4.1f} V '
              f'-> VM about {rec:4.1f} V')

    print('\nHead-board heat from the fan drive at Low and Medium on induction (brief 10.2: 0.45 / 0.60 W for'
          ' EVERYTHING in the head). Driver from this script; boost loss at an assumed 92 % (est., board job):')
    for name, m in MOTORS.items():
        out = []
        for lab in ('induction Low clean', 'induction Medium clean'):
            p = [q for q in pts if q[0] == lab][0]
            r = motor_point(m, p[1], p[2], p[3])
            boost = r['p_el'] / 0.92 - r['p_el']
            out.append(f'{lab.split()[1]}: driver {r["p_drv"]:4.2f} + boost {boost:4.2f} = {r["p_drv"] + boost:4.2f} W'
                       f' (fan electrical {r["p_el"]:4.2f} W)')
        print(f'  {name:30s} ' + ';  '.join(out))

    print('\nCup ventilation (option): centrifugal head between vents at r_in and r_out in the hub cup')
    for r_in, r_out in ((6.0, 15.5), (12.8, 15.0)):
        for rpm in (5092, 9206):
            w = rpm * math.pi / 30
            dp = 0.5 * 0.95 * w * w * ((r_out * 1e-3) ** 2 - (r_in * 1e-3) ** 2)
            print(f'  r {r_in:4.1f} -> {r_out:4.1f} mm at {rpm:5d} rpm: {dp:5.1f} Pa')

    print('\nElectrical frequency at the headroom speed (MCF8316A limit about 1,500 Hz [R3 web]):')
    n_h = [p for p in pts if p[0].startswith('HEADROOM (a)')][0][1]
    for pp, lab in ((7, '12N14P'), (6, '9N12P')):
        print(f'  {lab}: {n_h:6.0f} rpm -> {n_h / 60 * pp:5.0f} Hz; the limit is reached at {1500 * 60 / pp:6.0f} rpm')
    print(f'  R5 case (glass F9 57 Pa, headroom 12,590 rpm): {12590 / 60 * 7:5.0f} Hz on 12N14P')

    print(f'\nHeight stack: hat top z {Z_HAT_TOP_MAX} (3.5 above the drum top), ceiling {HAT_CEILING} -> mounting face '
          f'z {Z_MOUNT}; hat made for H = {H_DESIGN} -> bell face z {Z_BELL_NOM:.1f}; adapter floor {ADAPTER_FLOOR}; '
          f'nose >= {Z_NOSE_MIN}, shaft tip >= {Z_TIP_MIN}; cup from the bell face to the back plate '
          f'{Z_BACKPLATE_LOW - Z_BELL_NOM:.1f}')
    for name, (OD, H, stub, note) in STACK.items():
        s = stack(H, stub, OD)
        flags = []
        if H > 14.5:
            flags.append('H > 14.5')
        if not s['ok_nose']:
            flags.append(f'nose {Z_NOSE_MIN - s["nose"]:.1f} too low')
        if not s['ok_tip']:
            flags.append(f'tip {Z_TIP_MIN - s["tip"]:.1f} too low')
        if not s['ok_od']:
            flags.append('OD > 28')
        if s['drop'] > 0:
            flags.append(f'wheel {s["drop"]:.1f} lower than designed')
        print(f'  {name:36s} OD {OD:4.1f} H {H:4.1f} stub {stub:4.1f}: shim {s["shim"]:3.1f}  bell face z {s["z_bf"]:5.2f}  '
              f'nose z {s["nose"]:5.2f}  tip z {s["tip"]:5.2f}  -> {"FITS" if s["ok"] else "DOES NOT FIT"}'
              f'{"  (" + "; ".join(flags) + ")" if flags else ""}')
        print(f'      [{note}]')
    # what the one hat absorbs
    print(f'  The one hat takes any motor with H from {H_DESIGN - 1.0:.1f} to {H_DESIGN:.1f} at the design bell face '
          f'(shims 1.0 to 0); up to H {Z_MOUNT - (Z_NOSE_MIN + ADAPTER_FLOOR):.1f} if the wheel may sit lower '
          f'(nose limit); stub up to {Z_BELL_NOM - Z_TIP_MIN:.1f} at the design bell face')

    print('\nBalance:')
    for u in (0.2, 1.0, 2.0):
        print(f'  {u:3.1f} g mm at 9,000 rpm -> {unbalance_force(u, 9000):4.2f} N rotating force')
    m_rot = 16.0 + 5.0
    e = 0.2 / m_rot * 1e-3
    print(f'  0.2 g mm on a wheel + aluminium hub cup of about {m_rot:.0f} g: e = {e * 1e6:.1f} um; '
          f'G = e omega = {e * 9000 * math.pi / 30 * 1e3:.1f} mm/s at 9,000 rpm (between G6.3 and G16)')
    print(f'  eccentricity of a 1.5 mm H7 bore on the shaft (up to 0.010 mm) x {m_rot:.0f} g = '
          f'{0.010 * m_rot:.2f} g mm: balance in place, after the hub is fixed')
    # balance ring: on the EYE side of the back plate at r 24 (inside the blade roots at r 27); R3's lip on the
    # top face at r 33 does not fit: the back plate's top face is only 1.2 mm under the plate [V4].
    R_BAL = 24.0
    print(f'  balance ring at r {R_BAL:.0f} (eye side): 0.2 g mm = {0.2 / R_BAL * 1000:.1f} mg; 1 g mm = {1 / R_BAL * 1000:.0f} mg; '
          f'aluminium foil tape 10 x 15 mm (0.05 foil + 0.04 adhesive): about {2.7 * 150 * 0.05 + 1.0 * 150 * 0.04:.0f} mg '
          f'= {(2.7 * 150 * 0.05 + 1.0 * 150 * 0.04) * R_BAL / 1000:.2f} g mm')
    print(f'  centripetal acceleration at r {R_BAL:.0f}, 9,000 rpm: {(9000 * math.pi / 30) ** 2 * R_BAL * 1e-3 / 9.81:.0f} g')
    for rpm in (4500, 6000, 9000):
        a = unbalance_force(0.2, rpm) / 1.3 / 9.81 * 1000
        print(f'  0.2 g mm at {rpm} rpm shakes a 1.3 kg lid (free on a soft pad) by about {a:4.1f} mg at {rpm / 60:5.1f} Hz '
              f'(the head may see more through the neck)')
    amps, m, ang = _four_run_selftest()
    print(f'  four-run self-test: amplitudes {", ".join(f"{a:.3f}" for a in amps)} -> correction {m:.1f} mg at '
          f'{ang:.1f} deg (exact 39.4 mg at 255.0 deg)')

    print('\nMagnet grade and the gas at the fan (motor rise = loss / conductance, '
          f'G {G_MOTOR[0]}-{G_MOTOR[1]} W/K est., margin {MARGIN_K:.0f} K):')
    m1 = MOTORS['FlyFishRC Flash 2004 1800KV']
    top = [p for p in pts if p[0].startswith('HIGHEST')][0]
    med = [p for p in pts if p[0] == 'induction Medium clean'][0]
    for lab, (l, rpm, tq, Tg) in (('gas High due', top), ('induction Medium', med)):
        r = motor_point(m1, rpm, tq, Tg)
        rise = (r['p_loss'] / G_MOTOR[1], r['p_loss'] / G_MOTOR[0])
        print(f'  first choice at {lab}: loss {r["p_loss"]:.2f} W -> {rise[0]:.0f} to {rise[1]:.0f} K above the gas')
    for c, sp, f, Tg, Q, p, pt in R3.table():
        if c == 'gas 125 C' and sp in ('Low', 'Medium'):
            rg = motor_point(m1, pt['rpm'], pt['torque'], Tg)
            print(f'  first choice, gas {sp} {f}: loss {rg["p_loss"]:.2f} W -> rise {rg["p_loss"] / G_MOTOR[1]:.0f} to '
                  f'{rg["p_loss"] / G_MOTOR[0]:.0f} K; with N52SH the gas at the fan may reach '
                  f'{150 - MARGIN_K - rg["p_loss"] / G_MOTOR[0]:.0f} to {150 - MARGIN_K - rg["p_loss"] / G_MOTOR[1]:.0f} C')
    r = motor_point(m1, top[1], top[2], top[3])
    rise_hi = r['p_loss'] / G_MOTOR[0]
    rise_lo = r['p_loss'] / G_MOTOR[1]
    for g, tmax in GRADES.items():
        print(f'  {g:15s}: gas at the fan at most {tmax - rise_hi - MARGIN_K:4.0f} to {tmax - rise_lo - MARGIN_K:4.0f} C '
              f'while running High; {tmax - MARGIN_K:4.0f} C soaking with the fan stopped')
