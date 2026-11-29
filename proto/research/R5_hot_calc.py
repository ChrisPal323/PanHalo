"""R5: filter media, pleat pack, carbon and fan numbers for hot gas (gas hobs).

Run: python3 R5_hot_calc.py        (numpy only; imports proto/docs/P1_airpath_check.py)

EVERY NUMBER IS AN ESTIMATE. Nothing here is measured.

Basis
- Pleat pack, system curve and Module W fan model: proto/docs/P1_airpath_check.py unchanged
  (3.0 mm pitch, 46 pleats, 10 mm deep, the architecture's choice; Module W printed wheel at 0.85).
- Gas scaling exactly as proto/research/R3_motor_sizing.py: same mass flow as on induction, gas at
  85 / 105 / 125 C; laminar losses (media, pleat channels, carbon) scale with viscosity x volume flow,
  all other losses with absolute temperature.
- Flat-sheet media ratings are at the test standard (5.3 cm/s, room air). The 1-D model's media loss
  (48.6 Pa at Medium for 46 Pa media) already includes the viscosity of the 72 C gas.
- Carbon: Dubinin-Radushkevich (DR) equilibrium capacity, W = W0 exp(-(A / (beta E0))^2),
  A = R T ln(Ps / p). W0 cancels in every ratio shown. E0 and beta are typical textbook values
  (recalled, UNCONFIRMED); the vapour pressures are Antoine (toluene) or Clausius-Clapeyron fits to
  recalled boiling points and 20-25 C vapour pressures (UNCONFIRMED). Use the ratios, not the absolutes.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs'))
import P1_airpath_check as A  # noqa: E402

PITCH = 3.0
R = 8.314


def mu(T_c):
    """Air viscosity, Sutherland (Pa s)."""
    T = T_c + 273.15
    return 1.716e-5 * (T / 273.15) ** 1.5 * (273.15 + 110.4) / (T + 110.4)


# ---------------------------------------------------------------- 1. media candidates
# name, flat dP at 5.3 cm/s (Pa), thickness (mm), class, temperature limit text, source tag
MEDIA = [
    ('Charged PP/PET composite "H13" (round 1)', 25.0, 0.33, 'H13 charged (fresh)', 'about 70 C for the charge; PP melts 160-165 C', 'P02'),
    ('Charged PP/PET composite, 33 Pa grade', 33.0, 0.33, 'H13 charged (fresh)', 'as above', 'P02'),
    ('Ahlstrom Trinitex P2S-F7 (synthetic, wetlaid)', 27.0, 0.50, 'F7, ePM1 50 %', 'not stated (ask)', 'S2'),
    ('Ahlstrom Trinitex P2S-F8 (synthetic, wetlaid)', 44.0, 0.45, 'F8, ePM1 70 %', 'not stated (ask)', 'S2'),
    ('Rule limit (any media)', 46.0, 0.45, '-', '-', 'brief 7.2'),
    ('Ahlstrom GT glass F9 HWRDF901', 57.0, 0.50, 'F9, ePM1 80 %', 'glass; binder sets it (ask)', 'S1'),
    ('Anya glass F8 (table garbled)', 69.0, 0.45, 'F8', 'glass (ask)', 'S7'),
    ('Generic glass F9 (Made-in-China)', 80.0, 0.33, 'F9', 'glass (ask)', 'S1'),
    ('Ahlstrom HEA glass E10', 80.0, 0.43, 'E10', 'glass (ask)', 'S1'),
    ('Ahlstrom GT glass E10 HWRH1001', 95.0, 0.46, 'E10', 'glass (ask)', 'S1'),
    ('Ahlstrom HEA glass E11', 100.0, 0.43, 'E11', 'glass (ask)', 'S1'),
    ('Nitto TEMISH ePTFE NTF9310-H13', 100.0, 0.32, 'H13', 'PTFE 250 C+, PET backing about 130 C', 'P02'),
    ('Meta-aramid nanofibre (research)', 189.5, 0.10, '99.92 % at 0.3 um', '250 C', 'S4'),
    ('Glass H13 (never: ruling 7.2)', 290.0, 0.40, 'H13', '260 C+', 'P02'),
]


def frazier_to_pa(cfm_per_ft2, v_cm_s=5.3):
    """Flat dP at v from a Frazier permeability (cfm/ft2 at 0.5 inH2O = 124.5 Pa), linear (Darcy)."""
    v_frazier = cfm_per_ft2 * 0.3048 / 60.0      # m/s
    return 124.5 * (v_cm_s / 100.0) / v_frazier


def pack_loss(media_pa, media_t, sp='Medium', due=False):
    net, med, ch = A.pack(PITCH, 10.0, media_t, media_pa, sp=sp, loaded=2.0 if due else 1.0)
    return med + ch


def gas_factor_laminar(sp, T_gas):
    T0 = A.T_GAS[sp]
    r = (T_gas + 273.15) / (T0 + 273.15)
    return r * mu(T_gas) / mu(T0), r


def system_with_media(sp, due, media_pa, media_t, T_gas=None):
    """Module W system pressure with a given media, on induction (T_gas None) or gas."""
    p_base, _ = A.system(sp, 'W', PITCH, due=due)
    d_pack = pack_loss(media_pa, media_t, sp, due) - pack_loss(46.0, 0.45, sp, due)
    p_ind = p_base + d_pack
    if T_gas is None:
        return A.Q_HOT[sp], p_ind, A.T_GAS[sp]
    lam = pack_loss(media_pa, media_t, sp, due) + 15.0 * A.scale(sp, 1.2)   # pack + carbon
    f_lam, r = gas_factor_laminar(sp, T_gas)
    p = lam * f_lam + (p_ind - lam) * r
    return A.Q_HOT[sp] * r, p, T_gas


# ---------------------------------------------------------------- 2. efficiency per pascal (mechanical media)
# Quality factor on an ePM1 basis, q = -ln(1 - ePM1) / dP, from the three graded sheets found.
Q_POINTS = [('Trinitex P2S-F7', 27.0, 0.50), ('Trinitex P2S-F8', 44.0, 0.70), ('Ahlstrom GT glass F9', 57.0, 0.80)]


def epm1_at(dp, q):
    return 1.0 - math.exp(-q * dp)


# ---------------------------------------------------------------- 3. carbon (DR)
def ps_toluene_kpa(T_c):
    return 10 ** (6.95464 - 1344.8 / (T_c + 219.482)) * 0.133322   # Antoine, mmHg -> kPa (recalled)


def ps_cc_kpa(T_c, tb_c, dh_kj):
    """Clausius-Clapeyron through the normal boiling point."""
    return 101.325 * math.exp(-dh_kj * 1e3 / R * (1.0 / (T_c + 273.15) - 1.0 / (tb_c + 273.15)))


ODOURS = {
    # name: (vapour pressure function, beta, liquid density g/cm3 at 20 C, note)
    'acrolein (light, burnt oil)': (lambda T: ps_cc_kpa(T, 52.7, 30.0), 0.75, 0.84, 'bp 53 C'),
    'toluene (reference VOC)': (ps_toluene_kpa, 1.25, 0.867, 'bp 111 C'),
    'hexanal (mid, oxidised fat)': (lambda T: ps_cc_kpa(T, 131.0, 40.0), 1.38, 0.814, 'bp 131 C'),
    'nonanal (heavy, frying)': (lambda T: ps_cc_kpa(T, 195.0, 52.0), 1.80, 0.827, 'bp 195 C'),
}


def dr_capacity(name, T_c, ppm=1.0, E0=20.0, W0=0.40):
    ps_f, beta, rho20, _ = ODOURS[name]
    p_kpa = ppm * 1e-6 * 101.325
    Ps = ps_f(T_c)
    if Ps <= p_kpa:
        return W0 * rho20
    Aff = R * (T_c + 273.15) * math.log(Ps / p_kpa) / 1e3       # kJ/mol
    rho = rho20 * (1.0 - 1.1e-3 * (T_c - 20.0))                 # adsorbed phase ~ liquid (est.)
    return W0 * math.exp(-(Aff / (beta * E0)) ** 2) * rho        # g/g


if __name__ == '__main__':
    print('0. Air viscosity (Sutherland) and the laminar scaling factor at Medium (from 71.9 C)')
    for T in (20, 71.9, 85, 105, 125):
        f, r = gas_factor_laminar('Medium', T)
        print(f'   {T:5.1f} C: mu {mu(T)*1e6:5.2f} uPa s, volume ratio {r:5.3f}, laminar loss factor {f:5.3f}')

    print('\n1. ePTFE pleatable media of US 8,333,826 (3-10 cfm/ft2 at 0.5 inH2O) at 5.3 cm/s:')
    for c in (3, 5, 10):
        print(f'   {c:2d} cfm/ft2 -> {frazier_to_pa(c):5.0f} Pa flat')

    print('\n2. Media candidates: flat rating, rule, pack loss (Pa) at Medium, and Module W speed on gas 125 C')
    print('   media                                         flat Pa  rule  t mm | pack Medium: induction / gas 85 / 105 / 125 C (clean) | 125 C due | W rpm Medium 125 C clean / due | W rpm High 125 C due')
    for name, dp, t, cls, tl, src in MEDIA:
        rule = 'pass' if dp <= 46.0 else 'FAIL'
        ind = pack_loss(dp, t)
        g = [pack_loss(dp, t) * gas_factor_laminar('Medium', T)[0] for T in (85, 105, 125)]
        due125 = pack_loss(dp, t, due=True) * gas_factor_laminar('Medium', 125)[0]
        Qm, pm, _ = system_with_media('Medium', False, dp, t, 125)
        Qd, pd, _ = system_with_media('Medium', True, dp, t, 125)
        Qh, ph, _ = system_with_media('High', True, dp, t, 125)
        rpm_m = A.w_speed(Qm, pm, 125)[0]
        rpm_d = A.w_speed(Qd, pd, 125)[0]
        rpm_h = A.w_speed(Qh, ph, 125)[0]
        print(f'   {name:46s} {dp:6.1f}  {rule}  {t:4.2f} | {ind:6.1f} / {g[0]:6.1f} / {g[1]:6.1f} / {g[2]:6.1f}'
              f'                         | {due125:6.1f}    | {rpm_m:5.0f} / {rpm_d:5.0f} (sys {pm:5.1f} / {pd:5.1f} Pa) | {rpm_h:5.0f} (sys {ph:5.1f} Pa)')

    print('\n3. Quality factor (ePM1 basis) of the graded mechanical sheets, and ePM1 expected at other pressures')
    qs = []
    for n, dp, e in Q_POINTS:
        q = -math.log(1 - e) / dp
        qs.append(q)
        print(f'   {n:22s}: {dp:4.0f} Pa, ePM1 {e*100:3.0f} % -> q = {q:6.4f} per Pa')
    qlo, qhi = min(qs), max(qs)
    for dp in (16, 25, 33, 44, 46, 57):
        print(f'   mechanical media at {dp:3d} Pa -> ePM1 about {epm1_at(dp, qlo)*100:3.0f} to {epm1_at(dp, qhi)*100:3.0f} %')
    print('   (a charged PP sheet of 16-33 Pa that has lost its charge falls to about its mechanical value: same formula,'
          ' and its coarser fibres put q at or below the low end: est.)')

    print('\n4. Carbon: DR equilibrium capacity (g/g) at 1 ppm, E0 20 kJ/mol, W0 0.40 cm3/g; ratio to 72 C (induction)')
    temps = (25, 72, 85, 105, 125)
    print('   odorant                         ' + ''.join(f'{T:>9d} C' for T in temps) + '   | ratio 85 / 105 / 125 to 72 C')
    for name in ODOURS:
        w = [dr_capacity(name, T) for T in temps]
        rat = [w[i] / w[1] for i in (2, 3, 4)]
        print(f'   {name:31s} ' + ''.join(f'{x:11.4f}' for x in w) + f'   | {rat[0]:4.2f} / {rat[1]:4.2f} / {rat[2]:4.2f}')
    print('   sensitivity of the 125 C / 72 C ratio to E0 and concentration:')
    for name in ODOURS:
        cells = []
        for E0 in (16.0, 20.0, 24.0):
            for ppm in (0.2, 1.0, 10.0):
                cells.append(f'E0 {E0:.0f}/{ppm:g} ppm {dr_capacity(name, 125, ppm, E0)/dr_capacity(name, 72, ppm, E0):4.2f}')
        print(f'   {name:31s} ' + '; '.join(cells))
    print('   room (25 C) capacity as a multiple of the induction (72 C) capacity:')
    for name in ODOURS:
        print(f'   {name:31s} {dr_capacity(name, 25)/dr_capacity(name, 72):5.2f} x')
    print('   share of a 72 C equilibrium load pushed off when the same carbon is heated to 125 C (1 ppm, E0 20):')
    for name in ODOURS:
        print(f'   {name:31s} {100*(1 - dr_capacity(name, 125)/dr_capacity(name, 72)):5.1f} %')

    print('\n5. Carbon block pressure loss on gas (laminar, 15.0 Pa at Medium on induction, R2 issue 7)')
    for T in (85, 105, 125):
        print(f'   {T} C: {15.0*gas_factor_laminar("Medium", T)[0]:5.1f} Pa')

    print('\n6. Bearing-grease life of a 70 C-rated blower run hotter (halving every 10-15 K, P01/K04 rule, est.)')
    L70 = 70000 / 2 ** ((70 - 40) / 12.5)
    for T in (70, 85, 105, 125):
        lo = 70000 / 2 ** ((T - 40) / 10.0)
        hi = 70000 / 2 ** ((T - 40) / 15.0)
        print(f'   {T:3d} C: L10 about {lo:7.0f} to {hi:7.0f} h (from 70,000 h at 40 C; Same Sky CBM-75BF rating)')
