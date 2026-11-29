"""P1 air-path check: system pressure of prototype P1 against the two fan modules.

Run: python3 P1_airpath_check.py      (numpy only)

EVERY NUMBER IS AN ESTIMATE. Nothing here is measured.

Basis
- CAD V4 system curve and its element budget at Medium from analysis/model/results/v2_fix.md
  (1-D model calibrated to the fix CFD; 230 C pan; warm make-up air):
    hot flow at the fan 4.03 / 5.10 / 7.21 L/s at Low / Medium / High (room air 3 / 4 / 6 L/s),
    fan static pressure 89 / 125 / 216 Pa clean, 128 / 174 / 283 Pa filter due (media x2).
- P1 changes added on top of it (each one listed in ADDERS below, with its source).
- Module B fan: Same Sky CBM-7530BF-160-540-22, described exactly as proto/research/R2_fan_check.py
  does (free air 9.5 L/s, shut-off 398.5 Pa, 6,000 rpm, 11.64 W, K04 forward-curved shape).
- Module W fan: the V2 80 mm backward-curved wheel, target curve custom_bc80_v2 of
  analysis/model/data/fans.json (DESIGN TARGET, NOT DATA), derated for a printed wheel.
"""
import math
import numpy as np

# ---------------------------------------------------------------- V4 basis (v2_fix.md)
SPEEDS = ['Low', 'Medium', 'High']
Q_ROOM = {'Low': 3.0, 'Medium': 4.0, 'High': 6.0}
Q_HOT = {'Low': 4.03, 'Medium': 5.10, 'High': 7.21}
T_GAS = {'Low': 79.7, 'Medium': 71.9, 'High': 62.5}
P_V4_CLEAN = {'Low': 89.0, 'Medium': 125.4, 'High': 216.0}
P_V4_DUE = {'Low': 128.0, 'Medium': 174.0, 'High': 283.0}
V4_MEDIUM = {  # element budget at Medium, clean (Pa), v2_fix.md table
    'make-up path (dome suction)': 23.72, 'nozzle part of it': 15.01,
    'cone + mesh': 16.85, 'dirty plenum': 0.37, 'media': 48.60, 'pleat channels': 4.09,
    'clean plenum': 5.98, 'carbon': 14.60, 'guard': 1.23, 'eye': 1.10, 'collector + seam': 8.87,
}
RHO = lambda T: 1.204 * 293.15 / (T + 273.15)


def scale(sp, n):
    """Element scaling from Medium to another speed with flow exponent n (hot flow)."""
    return (Q_HOT[sp] / Q_HOT['Medium']) ** n


# ---------------------------------------------------------------- pleat pack
FIELD_R = 69.0e-3            # m, pleat field radius (CAD V4, kept)
A_FIELD = math.pi * FIELD_R ** 2
K_FOLD = 0.897               # CAD V4 gross 0.1082 m2 / sharp-fold 0.1206 m2 at 2.5 mm, 10 mm
K_NET = 0.945                # potting band and comb teeth (v2_fix.md "gross to net")
RT_MEDIA_MED = 48.60 * 0.1023   # Pa m2 at Medium for the 46 Pa @ 5.3 cm/s media (v2_fix.md)
CH_REF = 4.09 / 48.60        # channel loss / media loss at 2.5 mm pitch, 10 mm deep, 0.40 mm media
G_REF = 2.5 - 2 * 0.40       # pleat-mouth width of that reference (mm)


def pack(pitch_mm, depth_mm=10.0, media_t=0.45, media_pa=46.0, sp='Medium', loaded=1.0):
    """Media area (m2 net) and pack loss (Pa) for straight parallel pleats in the 138 mm field."""
    flank = math.sqrt(depth_mm ** 2 + (pitch_mm / 2) ** 2)
    gross = A_FIELD * 2 * flank / pitch_mm * K_FOLD
    net = gross * K_NET
    media = RT_MEDIA_MED * (media_pa / 46.0) * loaded / net * scale(sp, 1.0)
    g = pitch_mm - 2 * media_t
    # lubrication scaling of the V-channel loss: ~ depth^2 / (media resistance x mouth^3)
    ch_ratio = CH_REF * (depth_mm / 10.0) ** 2 * (G_REF / g) ** 3 * (46.0 / (media_pa * loaded))
    return net, media, media * ch_ratio


V4_PACK_MED = 48.60 + 4.09

# ---------------------------------------------------------------- P1 adders against V4 (Medium values, Pa)
NOZZLE_V4, NOZZLE_P1 = 9.25, 9.13      # cm2: ribs 1.0 -> 1.5 mm wide (R1 section 6.6, est.)


def adders(sp, module, pitch, depth=10.0, plenum_K=2.0):
    a = {}
    a['nozzle ribs 1.5 mm'] = V4_MEDIUM['nozzle part of it'] * ((NOZZLE_V4 / NOZZLE_P1) ** 2 - 1) * scale(sp, 2.0)
    a['carbon 20 mm, 160 cpsi'] = (15.0 - 14.6) * scale(sp, 1.2)          # R2 issue 7
    net, med, ch = pack(pitch, depth, sp=sp)
    a['pleat pack at this pitch'] = (med + ch) - V4_PACK_MED * scale(sp, 1.0)
    if module == 'B':
        a['no wheel eye (in the blower curve)'] = -V4_MEDIUM['eye'] * scale(sp, 2.0)
        # top plenum over the blower: half the flow crosses a 2 x 56 mm x 10.9 mm section
        v = (Q_HOT[sp] / 2) * 1e-3 / (2 * 0.056 * 0.0109)
        a['plenum over the blower (K %.1f)' % plenum_K] = plenum_K * 0.5 * RHO(T_GAS[sp]) * v ** 2
    return a


def system(sp, module, pitch, depth=10.0, due=False, plenum_K=2.0):
    base = P_V4_DUE[sp] if due else P_V4_CLEAN[sp]
    add = adders(sp, module, pitch, depth, plenum_K)
    p = base + sum(add.values())
    if due:  # the media share doubles: add the difference of the P1 pack's media part
        net, med, ch = pack(pitch, depth, sp=sp)
        p += med - 48.60 * scale(sp, 1.0)
    return p, add


# ---------------------------------------------------------------- fans
PHI_FC = [0.0, 0.15, 0.3, 0.45, 0.6, 0.75, 0.9, 1.0]
PSI_FC = [1.0, 0.9, 0.8, 0.68, 0.52, 0.34, 0.14, 0.0]
PWR_FC = [0.55, 0.6175, 0.685, 0.7525, 0.82, 0.8875, 0.955, 1.0]
B_FAN = (9.5, 398.5, 6000.0, 11.64, 58.0)  # free L/s, shut-off Pa, rpm, W, dBA (R2_fan_check.py)

PHI_BC = [0.0, 0.2, 0.4, 0.5, 0.6, 0.8, 1.0]
PSI_BC = [1.0, 0.93, 0.8, 0.71, 0.6, 0.33, 0.0]
W_FAN = (9.286, 200.833, 4500.0)           # custom_bc80_v2 target at 4,500 rpm (catalogue air)
W_WIRE_TO_AIR = 0.24                        # V2 spec assumption (K04 range 0.18-0.28)


def b_speed(Q, p_hot, T):
    Q0, p0, N, P, dB = B_FAN
    rr = (T + 273.15) / 293.15
    f = lambda n: n * n * p0 * float(np.interp(Q / (n * Q0), PHI_FC, PSI_FC)) - p_hot * rr
    lo, hi = 0.05, 2.0
    for _ in range(80):
        m = 0.5 * (lo + hi)
        lo, hi = (lo, m) if f(m) > 0 else (m, hi)
    n = hi
    p_el = P * n ** 3 * float(np.interp(Q / (n * Q0), PHI_FC, PWR_FC)) / rr
    return n, p_el, dB + 50 * math.log10(n)


def w_speed(Q, p_hot, T, derate=0.85):
    Q0, p0, N = W_FAN
    rr = (T + 273.15) / 293.15
    f = lambda n: n * n * p0 * derate * float(np.interp(Q / (n * Q0), PHI_BC, PSI_BC)) - p_hot * rr
    lo, hi = 0.05, 3.0
    for _ in range(80):
        m = 0.5 * (lo + hi)
        lo, hi = (lo, m) if f(m) > 0 else (m, hi)
    n = hi
    air_w = p_hot * Q * 1e-3
    return n * N, air_w / W_WIRE_TO_AIR + 0.10


def b_full_speed_flow(module_pitch, due=False, ncap=1.0):
    """Hot flow at which the blower at speed ratio ncap meets the P1-B system (bisection on flow)."""
    pts = [(Q_HOT[s], system(s, 'B', module_pitch, due=due)[0]) for s in SPEEDS]
    lq, lp = np.log([q for q, _ in pts]), np.log([p for _, p in pts])
    b, a = np.polyfit(lq, lp, 1)
    Q0, p0, N, P, dB = B_FAN
    lo, hi = 0.5, Q0 * ncap * 0.999
    for _ in range(100):
        m = 0.5 * (lo + hi)
        T = float(np.interp(m, [4.03, 5.10, 7.21], [79.7, 71.9, 62.5]))
        rr = (T + 273.15) / 293.15
        fan = ncap ** 2 * p0 * float(np.interp(m / (ncap * Q0), PHI_FC, PSI_FC)) / rr
        sysp = math.exp(a) * m ** b
        lo, hi = (m, hi) if fan > sysp else (lo, m)
    Q = lo
    T = float(np.interp(Q, [4.03, 5.10, 7.21], [79.7, 71.9, 62.5]))
    rr = (T + 273.15) / 293.15
    p_el = P * ncap ** 3 * float(np.interp(Q / (ncap * Q0), PHI_FC, PWR_FC)) / rr
    q_room = float(np.interp(Q, [4.03, 5.10, 7.21], [3.0, 4.0, 6.0])) if Q >= 4.03 else 3.0 * Q / 4.03
    return Q, q_room, p_el


if __name__ == '__main__':
    print('1. Pleat pitch options (10 mm deep, 0.45 mm media, 46 Pa @ 5.3 cm/s flat; Medium hot flow 5.10 L/s)')
    print('   pitch  pleats  media net m2  media Pa  channels Pa  pack Pa  pack due Pa  vs V4 pack (52.7 Pa)')
    for p in (2.5, 3.0, 3.5, 4.0, 5.0):
        net, med, ch = pack(p)
        netd, medd, chd = pack(p, loaded=2.0)
        print(f'   {p:4.1f}  {138/p:6.0f}  {net:12.4f}  {med:8.1f}  {ch:11.1f}  {med+ch:7.1f}  {medd+chd:11.1f}  {med+ch-V4_PACK_MED:+6.1f}')
    print('   12 mm deep:', ', '.join(f'{p} mm -> {sum(pack(p, 12.0)[1:]):.1f} Pa' for p in (2.5, 3.0, 3.5, 4.0)))

    for module in ('B', 'W'):
        print(f'\n2{module}. Module {module}: system pressure (hot gas, Pa) and fan speed needed')
        for p in (2.5, 3.0, 3.5, 4.0):
            row = []
            for sp in SPEEDS:
                for due in (False, True):
                    P, add = system(sp, module, p, due=due)
                    if module == 'B':
                        n, pel, dB = b_speed(Q_HOT[sp], P, T_GAS[sp])
                        row.append(f'{sp[0]}{"-due" if due else ""} {P:5.1f} Pa {n*100:5.1f} % {pel:4.1f} W')
                    else:
                        rpm, pel = w_speed(Q_HOT[sp], P, T_GAS[sp])
                        row.append(f'{sp[0]}{"-due" if due else ""} {P:5.1f} Pa {rpm:5.0f} rpm {pel:4.1f} W')
            print(f'   pitch {p}: ' + ' | '.join(row))
        print('   adders at Medium, pitch 3.0 (Pa):', {k: round(v, 2) for k, v in adders('Medium', module, 3.0).items()})

    print('\n3. Module B at 100 % speed and at the 8 W cap on the P1-B system')
    for p in (2.5, 3.0):
        for due in (False, True):
            Q, qr, pel = b_full_speed_flow(p, due)
            ncap = 1.0
            if pel > 8.0:
                lo, hi = 0.5, 1.0
                for _ in range(50):
                    m = 0.5 * (lo + hi)
                    lo, hi = (m, hi) if b_full_speed_flow(p, due, m)[2] < 8.0 else (lo, m)
                ncap = lo
            Qc, qrc, pelc = b_full_speed_flow(p, due, ncap)
            print(f'   pitch {p} {"filter due" if due else "clean     "}: 100 %: {qr:4.2f} L/s room air, {pel:4.1f} W'
                  f' | 8 W cap at {ncap*100:4.0f} %: {qrc:4.2f} L/s room air')

    print('\n4. Sensitivities at Medium, pitch 3.0, Module B (speed %)')
    for label, kw in (('plenum K 1', dict(plenum_K=1.0)), ('plenum K 4', dict(plenum_K=4.0))):
        P, _ = system('Medium', 'B', 3.0, **kw)
        print(f'   {label}: {P:5.1f} Pa -> {b_speed(5.10, P, 71.9)[0]*100:5.1f} %')
    cone_small = 8.04 * ((12.67 / (12.67 * (1.2 / 1.5) ** 2)) ** 2 - 1)
    P, _ = system('Medium', 'B', 3.0)
    print(f'   printed cone holes 1.2 mm instead of 1.5 (open area 8.1 cm2): +{cone_small:4.1f} Pa -> '
          f'{b_speed(5.10, P + cone_small, 71.9)[0]*100:5.1f} %')
    for f in (0.75, 0.85, 0.95):
        P, _ = system('High', 'W', 3.0)
        rpm, pel = w_speed(7.21, P, 62.5, derate=f)
        Pd, _ = system('High', 'W', 3.0, due=True)
        rpmd, peld = w_speed(7.21, Pd, 62.5, derate=f)
        print(f'   Module W printed wheel at {f:.2f} of the target pressure: High {rpm:5.0f} rpm ({pel:4.1f} W), '
              f'High filter due {rpmd:5.0f} rpm ({peld:4.1f} W); x1.3 headroom {rpm*1.3:5.0f} rpm')
