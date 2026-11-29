"""R3: what the Module W motor must deliver (speed, shaft power, torque) on induction and on gas.

Run: python3 R3_motor_sizing.py        (numpy only; imports proto/docs/P1_airpath_check.py)

EVERY NUMBER IS AN ESTIMATE. Nothing here is measured.

Basis
- P1 system pressures and the printed-wheel model (0.85 of the custom_bc80_v2 target curve) are taken
  unchanged from proto/docs/P1_airpath_check.py (3.0 mm pleat pitch, the architecture's choice).
- Induction: hot gas at the fan 79.7 / 71.9 / 62.5 C at Low / Medium / High (v2_fix.md).
- Gas (new): the same room-air-equivalent MASS flow, but the gas through the fan at 85, 105 or 125 C
  (the range the lead gave; the gas study will replace it). Volume flow grows with absolute temperature.
  Losses that are laminar (pleat media, pleat channels, carbon honeycomb) scale with viscosity x volume
  flow; every other loss scales with density x velocity^2, i.e. with absolute temperature at a fixed
  mass flow. Fan pressure at a given speed falls with density (handled in w_speed).
- Shaft power = air power (static pressure x hot volume flow) / fan static efficiency.
  Central fan static efficiency ETA_FAN = 0.35 (K04: 38-40 % is the optimistic end for an 80 mm wheel;
  the 1-D model's 24 % wire-to-air implies about 0.35-0.37 with a 65-70 % motor and drive).
  Sizing case ETA_FAN_LOW = 0.28 (a rough printed wheel). Torque = shaft power / angular speed.
- Headroom: ruling 7.1 asks for 1.3 x the design speed at High (8,737 rpm on induction). The same
  factor is applied to the gas High point here.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs'))
import P1_airpath_check as A  # noqa: E402

ETA_FAN = 0.35
ETA_FAN_LOW = 0.28
PITCH = 3.0
LAMINAR = ('media', 'pleat channels', 'carbon')


def mu(T_c):
    """Air viscosity, Sutherland (Pa s)."""
    T = T_c + 273.15
    return 1.716e-5 * (T / 273.15) ** 1.5 * (273.15 + 110.4) / (T + 110.4)


def laminar_share(sp, due):
    """Share of the P1-W system pressure that is laminar, from the V4 Medium budget plus the P1 pack."""
    p_total, _ = A.system(sp, 'W', PITCH, due=due)
    net, med, ch = A.pack(PITCH, sp=sp, loaded=2.0 if due else 1.0)
    carbon = (15.0) * A.scale(sp, 1.2)
    lam = med + ch + carbon
    return lam / p_total, p_total


def gas_point(sp, due, T_gas):
    """System pressure and hot flow at the fan with gas at T_gas, same mass flow as induction."""
    T0 = A.T_GAS[sp]
    r = (T_gas + 273.15) / (T0 + 273.15)
    share, p0 = laminar_share(sp, due)
    p = p0 * (share * r * mu(T_gas) / mu(T0) + (1 - share) * r)
    return A.Q_HOT[sp] * r, p


def point(Q, p, T):
    rpm, p_el = A.w_speed(Q, p, T)
    air = p * Q * 1e-3
    w = rpm * 2 * math.pi / 60
    shaft = air / ETA_FAN
    shaft_low = air / ETA_FAN_LOW
    return dict(rpm=rpm, air=air, shaft=shaft, shaft_low=shaft_low,
                torque=shaft / w * 1e3, torque_low=shaft_low / w * 1e3, p_el=p_el)


def headroom(pt, factor=1.3):
    """Same system curve, speed x factor: power x factor^3, torque x factor^2."""
    return dict(rpm=pt['rpm'] * factor, shaft=pt['shaft'] * factor ** 3, shaft_low=pt['shaft_low'] * factor ** 3,
                torque=pt['torque'] * factor ** 2, torque_low=pt['torque_low'] * factor ** 2)


def table():
    rows = []
    for case, T in (('induction', None), ('gas 85 C', 85.0), ('gas 105 C', 105.0), ('gas 125 C', 125.0)):
        for sp in A.SPEEDS:
            for due in (False, True):
                if T is None:
                    p, _ = A.system(sp, 'W', PITCH, due=due)
                    Q, Tg = A.Q_HOT[sp], A.T_GAS[sp]
                else:
                    Q, p = gas_point(sp, due, T)
                    Tg = T
                pt = point(Q, p, Tg)
                rows.append((case, sp, 'due' if due else 'clean', Tg, Q, p, pt))
    return rows


if __name__ == '__main__':
    print(f'Fan static efficiency: central {ETA_FAN}, sizing {ETA_FAN_LOW}. Pleat pitch {PITCH} mm. Printed wheel 0.85.')
    print('case        speed  filter  T_gas  Q_hot   p_sys  rpm    air W  shaft W (central / low eff.)  torque mN m (central / low)  el. W (model)')
    rows = table()
    for case, sp, f, Tg, Q, p, pt in rows:
        print(f'{case:11s} {sp:6s} {f:6s} {Tg:5.1f}  {Q:5.2f}  {p:6.1f}  {pt["rpm"]:5.0f}  {pt["air"]:5.2f}  '
              f'{pt["shaft"]:5.2f} / {pt["shaft_low"]:5.2f}                 {pt["torque"]:5.2f} / {pt["torque_low"]:5.2f}'
              f'                  {pt["p_el"]:5.2f}')
    print('\nHeadroom x1.3 on the High point (same system curve; power x2.197, torque x1.69):')
    for case, sp, f, Tg, Q, p, pt in rows:
        if sp == 'High':
            h = headroom(pt)
            print(f'  {case:11s} High {f:5s}: {h["rpm"]:6.0f} rpm, shaft {h["shaft"]:5.2f} / {h["shaft_low"]:5.2f} W, '
                  f'torque {h["torque"]:5.2f} / {h["torque_low"]:5.2f} mN m')
    # what the 8 W electrical cap allows at the headroom speed (motor+drive 0.65)
    print('\nShaft power the 8 W electrical cap allows: 8 W x 0.65 (motor + drive, est.) = 5.2 W;'
          ' x 0.75 = 6.0 W')


# ---------------------------------------------------------------- motor losses for the candidates (estimates)
# Each motor: KV (rpm/V), Rm (ohm, line-to-line as the makers quote it), no-load loss P0 at the speed n0
# (the makers' Io x 10 V at KV x 10 V), loss exponent (iron + bearings + windage ~ n^1.5, est. 1.3-1.8).
MOTORS = {
    # Scorpion SII-2205-1585KV (V2): Rm 0.182, Io 0.47 A at 10 V (web). The 1490 KV version: same stator,
    # Rm scaled with (1585/1490)^2 and the same iron loss at a given speed (est.).
    'Scorpion SII-2205-1490 (est. from 1585)': dict(kv=1490, rm=0.182 * (1585 / 1490) ** 2, p0=4.7, n0=15850),
    'Scorpion SII-2205-1585': dict(kv=1585, rm=0.182, p0=4.7, n0=15850),
    'Scorpion SII-2208-1280': dict(kv=1280, rm=0.150, p0=4.7, n0=12800),
    # FPV 2207 at about 1,750 KV: Rm about 0.05-0.07, Io about 1.2-1.6 A at 10 V (recalled, UNCONFIRMED)
    'FPV 2207 about 1750 KV (recalled)': dict(kv=1750, rm=0.06, p0=14.0, n0=17500),
}
LOSS_EXP = 1.5
DRIVER_FIXED_W = 0.15     # MCF8316A quiescent + buck, est.
DRIVER_RDS = 0.14         # ohm, HS + LS at about 110 C (95 mOhm at 25 C, est. x1.45)
V_BUS = 12.0


def motor_point(m, rpm, shaft_w):
    w = rpm * 2 * math.pi / 60
    T = shaft_w / w
    kt = 60 / (2 * math.pi * m['kv'])          # N m per A (DC-equivalent)
    p_fe = m['p0'] * (rpm / m['n0']) ** LOSS_EXP
    i = (T + p_fe / w) / kt                    # current that also covers the drag torque
    p_cu = i * i * m['rm']
    p_motor_in = shaft_w + p_fe + p_cu
    p_drv = DRIVER_FIXED_W + 1.5 * i * i * DRIVER_RDS + 0.02 * p_motor_in   # conduction + switching (est.)
    p_el = p_motor_in + p_drv
    v_needed = rpm / m['kv'] + i * m['rm']     # line-line voltage the drive must apply (DC-equivalent)
    return dict(T=T * 1e3, i=i, p_fe=p_fe, p_cu=p_cu, eta_m=shaft_w / p_motor_in, p_drv=p_drv, p_el=p_el,
                v=v_needed, f_el=rpm / 60 * 7)


if __name__ == '__main__':
    print('\nMotor and driver losses at each point (central fan efficiency 0.35; estimates):')
    pts = [(c, sp, f, Tg, Q, p, pt) for (c, sp, f, Tg, Q, p, pt) in table()
           if c in ('induction', 'gas 125 C')]
    for name, m in MOTORS.items():
        print(f'  {name}: KV {m["kv"]}, Rm {m["rm"]:.3f} Ohm, no-load loss {m["p0"]} W at {m["n0"]} rpm')
        for c, sp, f, Tg, Q, p, pt in pts:
            r = motor_point(m, pt['rpm'], pt['shaft'])
            print(f'    {c:10s} {sp:6s} {f:5s} {pt["rpm"]:5.0f} rpm  f_el {r["f_el"]:5.0f} Hz  T {r["T"]:5.2f} mN m  '
                  f'I {r["i"]:4.2f} A  iron {r["p_fe"]:4.2f} W  copper {r["p_cu"]:4.2f} W  motor eff {r["eta_m"]*100:3.0f} %  '
                  f'driver {r["p_drv"]:4.2f} W  electrical {r["p_el"]:5.2f} W  wire-to-air {pt["air"]/r["p_el"]*100:3.0f} %  '
                  f'V needed {r["v"]:4.1f}')
        for rpm in (8737, 10592, 11968):
            print(f'    speed check: {rpm} rpm needs {rpm / m["kv"]:4.1f} V of back-EMF at no load '
                  f'({V_BUS:.0f} V bus); electrical frequency {rpm / 60 * 7:5.0f} Hz (MCF8316A limit 1,500 Hz)')


# ---------------------------------------------------------------- what the 8 W electrical cap leaves on gas
def capped(el_w, cap=8.0):
    """Fan laws on a fixed system curve: electrical power ~ n^3, so speed and flow ~ (cap / P)^(1/3)."""
    return min(1.0, (cap / el_w) ** (1 / 3))


# ---------------------------------------------------------------- drum height for each motor (estimates)
# Distances in mm measured DOWN from the underside of the aluminium plate M-T02 (the motor hangs from it).
# V4 reference: plate underside z 25.5, guard top z 10.0 -> 15.5 mm.
V4_PLATE_TO_GUARD = 15.5
GUARD_T, GUARD_TO_CARBON = 0.5, 3.25
CLEAR_GUARD, CLEAR_CARBON = 2.0, 1.0


def drum_growth(lowest_solid, shaft_tip, through_guard):
    """lowest_solid: lowest rotating part that must stay above the guard; shaft_tip: end of the shaft."""
    need = lowest_solid + CLEAR_GUARD
    if through_guard:
        need = max(need, shaft_tip + CLEAR_CARBON - GUARD_T - GUARD_TO_CARBON)
    else:
        need = max(need, shaft_tip + CLEAR_GUARD)
    return need - V4_PLATE_TO_GUARD


STACKS = {
    # name: (body to bell face, adapter flange + wheel nose below the bell face, shaft tip below the plate)
    'Scorpion SII-2205 V2, shaft as delivered (front shaft about 16, UNCONFIRMED)': (23.0, 5.0, 23.0 + 16.0),
    'Scorpion SII-2205 V2, shaft shortened to end 1 mm below the wheel nose': (23.0, 5.0, 23.0 + 6.0),
    'FPV 2207 (recalled: body 19.5, M5 shaft 12.5; adapter 3 + nut 4.5)': (19.5, 7.5, 19.5 + 12.5),
    'FPV 2205 (recalled: body 17.0, M5 shaft 11.5; adapter 3 + nut 4.5)': (17.0, 7.5, 17.0 + 11.5),
}

if __name__ == '__main__':
    print('\nWhat the 8 W electrical cap leaves (Scorpion SII-2205-1490, estimates):')
    m = MOTORS['Scorpion SII-2205-1490 (est. from 1585)']
    for c, sp, f, Tg, Q, p, pt in table():
        if sp == 'High':
            el = motor_point(m, pt['rpm'], pt['shaft'])['p_el']
            k = capped(el)
            print(f'  {c:10s} High {f:5s}: needs {el:5.2f} W; at 8 W the speed and flow fall to {k*100:3.0f} % '
                  f'({pt["rpm"]*k:5.0f} rpm, about {6.0*k:3.1f} L/s of room air)')
    print('\nDrum growth against V4 (mm, estimates; the CAD job sets it from the motor in hand):')
    for name, (body, below, tip) in STACKS.items():
        low = body + below
        print(f'  {name}: through a hole in the guard {drum_growth(low, tip, True):+5.1f}; '
              f'guard left whole {drum_growth(low, tip, False):+5.1f}')
