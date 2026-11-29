"""R2 fan check: which bought blower meets the P1 duty points.

Run: python3 R2_fan_check.py   (numpy only)

Every result is an ESTIMATE. Method (the same as research/P01 section 3.0 and
analysis/model/data/fans.json): each catalogue blower is described by its rated
free-air flow, shut-off pressure, speed, electrical input and noise, and the K04
normalised forward-curved scroll-blower curve shape. Fan laws: flow ~ n,
pressure ~ n^2 * rho, power ~ n^3 * rho, noise ~ +50 log10(n).
Duty points (hot volume flow and static pressure at the fan, gas temperature) are
from analysis/model/results/v2_fix.md, table "Low / Medium / High":
  Low 4.03 L/s, 89 Pa clean / 128 Pa filter due, 79.7 C
  Medium 5.10 L/s, 125 / 174 Pa, 71.9 C
  High 7.21 L/s, 216 / 283 Pa, 62.5 C
Catalogue curves are for air at about 20 C (1.20 kg/m3), so the fan must give
p_hot x (T_hot / 293.15 K) on its catalogue curve at the same flow.
Cell power assumes a 12 V boost at 88 % efficiency (estimate).
The curve-shape error is about 15-25 % in mid-range (fans.json _meta); the
'sensitivity' block shifts the whole curve by -15 % / +15 %.
"""
import math
import numpy as np

PHI = [0.0, 0.15, 0.3, 0.45, 0.6, 0.75, 0.9, 1.0]
PSI = [1.0, 0.9, 0.8, 0.68, 0.52, 0.34, 0.14, 0.0]
PWR = [0.55, 0.6175, 0.685, 0.7525, 0.82, 0.8875, 0.955, 1.0]
T_CAT = 293.15
BOOST_EFF = 0.88


def psi(phi):
    return float(np.interp(phi, PHI, PSI))


def pwr(phi):
    return float(np.interp(phi, PHI, PWR))


DUTY = {  # name: (hot L/s, Pa clean, Pa filter due, gas C)
    'Low': (4.03, 89, 128, 79.7),
    'Medium': (5.10, 125, 174, 71.9),
    'High': (7.21, 216, 283, 62.5),
}
ROOM = {'Low': 3.0, 'Medium': 4.0, 'High': 6.0}

# name: (free-air L/s, shut-off Pa, rated rpm, rated input W at 12 V, rated dBA); source
FANS = {
    'Same Sky CBM-7530BF-160-540-22 (75.7x75.7x30)': (9.5, 398.5, 6000, 11.64, 58.0),   # P01 [WEB]; 1.16 A max (Same Sky page)
    'Same Sky CBM-7530BF-150-493-22 (75.7x75.7x30)': (8.41, 256.6, 5000, 8.16, 53.5),   # P01 [WEB]
    'Same Sky CBM-7530BF-140-454-22 (75.7x75.7x30)': (6.42, 159.0, 4000, 4.44, 48.1),   # P01 [WEB]
    'Delta BFB0712HH-AF00 (75x75x30)': (7.235, 243.4, 4400, 8.4, 51.0),                # P01 [WEB]; power recalled
    'Delta BFB1012VH-AF00 (97.2x94.4x33, 3-wire)': (17.92, 486.2, 4500, 18.0, 60.0),   # P01 [WEB]
    'Delta BFB1012M (97.2x94.4x33, 2-wire)': (10.666, 186.3, 3200, 6.84, 49.0),        # P01 [WEB]
    'Sunon PMB1297PYB1-AY (97.2x94.4x33, 2-wire)': (14.4, 229.0, 3600, 8.64, 55.8),    # P01 [WEB]
    'San Ace B97 9BMB12P2K01 (97x97x33, PWM)': (26.8, 1280.0, 6850, 40.8, 66.0),       # P01 [WEB], R2 search
}


def solve(fan, Q, p_hot, T, scale=1.0):
    """Speed ratio n at which the fan gives p_hot at hot flow Q; None if > 2.0."""
    Q0, p0, N, P, dB = fan
    p0 = p0 * scale
    rr = (T + 273.15) / T_CAT
    p_std = p_hot * rr
    f = lambda n: n * n * p0 * psi(Q / (n * Q0)) - p_std
    lo, hi = 0.05, 2.0
    if f(hi) < 0:
        return None
    for _ in range(80):
        m = 0.5 * (lo + hi)
        if f(m) > 0:
            hi = m
        else:
            lo = m
    n = hi
    phi = Q / (n * Q0)
    p_el = P * n ** 3 * pwr(phi) / rr
    return n, phi, p_el, dB + 50 * math.log10(n), p_std


Qh = np.array([4.03, 5.10, 7.21])
pc = np.array([89, 125, 216.0])
px = np.array([128, 174, 283.0])
Th = np.array([79.7, 71.9, 62.5])
Qr = np.array([3.0, 4.0, 6.0])
bc, ac = np.polyfit(np.log(Qh), np.log(pc), 1)
bx, ax = np.polyfit(np.log(Qh), np.log(px), 1)


def q_room(Qhot):
    if Qhot < 4.03:
        return 3.0 * Qhot / 4.03
    if Qhot > 7.21:
        return 6.0 * Qhot / 7.21
    return float(np.interp(Qhot, Qh, Qr))


def operating_point(fan, n, a, b):
    Q0, p0, N, P, dB = fan
    lo, hi = 0.01, Q0 * n * 0.999
    for _ in range(100):
        m = 0.5 * (lo + hi)
        T = float(np.interp(m, Qh, Th))
        rr = (T + 273.15) / T_CAT
        fp = n * n * p0 * psi(m / (n * Q0)) / rr
        sp = math.exp(a) * m ** b
        if fp > sp:
            lo = m
        else:
            hi = m
    Q = lo
    T = float(np.interp(Q, Qh, Th))
    rr = (T + 273.15) / T_CAT
    return Q, math.exp(a) * Q ** b, P * n ** 3 * pwr(Q / (n * Q0)) / rr, dB + 50 * math.log10(n)


if __name__ == '__main__':
    print('density hot/catalogue:', {k: round(T_CAT / (v[3] + 273.15), 3) for k, v in DUTY.items()})
    for name, fan in FANS.items():
        print('\n' + name)
        for sp, (Q, p_c, p_x, T) in DUTY.items():
            for lab, p in (('clean', p_c), ('filter due', p_x)):
                r = solve(fan, Q, p, T)
                if r is None:
                    print(f'  {sp:6s} {lab:10s}: not reached')
                    continue
                n, phi, p_el, dB, p_std = r
                flag = '' if n <= 1.0 else '   NOT REACHED (needs more than 100 % speed)'
                cell = p_el / BOOST_EFF
                print(f'  {sp:6s} {lab:10s}: {n*100:5.1f} % speed ({n*fan[2]:5.0f} rpm), catalogue-air {p_std:4.0f} Pa, '
                      f'fan {p_el:5.2f} W, cell {cell:5.2f} W = {cell/3.6:4.2f} A at 3.6 V / {cell/3.2:4.2f} A at 3.2 V, '
                      f'{dB:4.1f} dBA (rated, scaled){flag}')
    print(f'\nSystem fit (hot): clean p = {math.exp(ac):.2f} Q^{bc:.3f}; filter due p = {math.exp(ax):.2f} Q^{bx:.3f}')
    print('Full speed and 8 W fan-power cap on the system curve:')
    for name, fan in FANS.items():
        for lab, a, b in (('clean', ac, bc), ('filter due', ax, bx)):
            Q, p, p_el, dB = operating_point(fan, 1.0, a, b)
            ncap = 1.0
            if p_el > 8.0:
                lo, hi = 0.1, 1.0
                for _ in range(60):
                    m = 0.5 * (lo + hi)
                    if operating_point(fan, m, a, b)[2] > 8.0:
                        hi = m
                    else:
                        lo = m
                ncap = lo
            Qc, _, _, dBc = operating_point(fan, ncap, a, b)
            print(f'  {name[:44]:44s} {lab:10s}: 100 %: {Q:4.2f} L/s hot = {q_room(Q):4.2f} L/s room air, {p:4.0f} Pa, '
                  f'{p_el:5.2f} W | at 8 W: {ncap*100:4.0f} % speed, {q_room(Qc):4.2f} L/s room air, {dBc:4.1f} dBA')
    print('\nSensitivity: whole curve x0.85 / x1.00 / x1.15 (speed %, fan W)')
    for name in ('Same Sky CBM-7530BF-160-540-22 (75.7x75.7x30)', 'San Ace B97 9BMB12P2K01 (97x97x33, PWM)'):
        fan = FANS[name]
        print(' ', name)
        for s in (0.85, 1.0, 1.15):
            cells = []
            for sp, (Q, p_c, p_x, T) in DUTY.items():
                for lab, p in (('c', p_c), ('due', p_x)):
                    r = solve(fan, Q, p, T, s)
                    cells.append(f'{sp[0]}-{lab} {r[0]*100:5.1f}% {r[2]:5.2f}W' if r else f'{sp[0]}-{lab} --')
            print(f'    x{s:.2f}: ' + ' | '.join(cells))
