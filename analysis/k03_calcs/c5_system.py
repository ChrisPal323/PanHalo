"""System curve of the provisional architecture at 3 / 5 / 7.5 std L/s, V1 operating-point estimate, formulas."""
import math
from props import *

Ta = 25.0
rho_a = rho_air(Ta)


def idelchik_perf(sigma):
    """Thin sharp-edged perforated plate, zeta on approach (gross) velocity."""
    return (0.707 * (1 - sigma) ** 0.375 + 1 - sigma) ** 2 / sigma ** 2


def wieghardt_screen(beta, U, d, nu):
    Re = U * d / (beta * nu)
    return 6.5 * (1 - beta) / beta ** 2 * Re ** (-1 / 3), Re


def ergun(v, L, dp, eps, T):
    mu, rho = mu_air(T), rho_air(T)
    a = 150 * mu * (1 - eps) ** 2 * v / (eps ** 3 * dp ** 2)
    b = 1.75 * rho * (1 - eps) * v ** 2 / (eps ** 3 * dp)
    return (a + b) * L, a * L, b * L


print("Idelchik perforated plate zeta(sigma):", {s: round(idelchik_perf(s), 2) for s in (0.2, 0.3, 0.4, 0.5, 0.6)})
print("\n=== Ergun examples for carbon beds (60 C) ===")
for (A, L, dp_) in ((55e-4, 0.010, 0.003), (55e-4, 0.008, 0.0034), (60e-4, 0.008, 0.002), (100e-4, 0.008, 0.003), (150e-4, 0.008, 0.002), (150e-4, 0.010, 0.003), (250e-4, 0.006, 0.0015), (60e-4, 0.006, 0.004)):
    for Qa in (3.8e-3, 6.0e-3, 8.8e-3):
        v = Qa / A
        tot, a, b = ergun(v, L, dp_, 0.40, 60)
        print(f"A={A*1e4:.0f}cm2 L={L*1e3:.0f}mm dp={dp_*1e3:.1f}mm Q={Qa*1e3:.1f}: v={v:.2f} m/s dP={tot:.0f} Pa (visc {a:.0f} + inert {b:.0f}) tau={L/v*1e3:.1f} ms mass~{A*L*500*1e3:.0f} g")
    print()


def system(Qstd, Tex, mv=0.3e-3, T_in=25.0, geom='asdrawn', cart_ref=70.0, cart_visc_frac=0.65, A_rim=2e-4, verbose=True):
    """Return dict of pressure losses (Pa). Qstd = make-up air as std L/s (25 C density)."""
    m_air = rho_a * Qstd * 1e-3
    out = {}
    # ---- make-up path
    if geom == 'asdrawn':
        r0, b, K_aw = 0.064, 0.004, 3.5
    else:
        r0, b, K_aw = 0.068, 0.004, 2.1
    rho_in = rho_air(T_in)
    A_slot = 2 * math.pi * r0 * b
    CdA_aw = A_slot / math.sqrt(K_aw)
    CdA_r = 0.65 * A_rim
    Vin = m_air / rho_in
    v = Vin / (CdA_aw + CdA_r)
    dp_dome = 0.5 * rho_in * v * v
    Q_aw = CdA_aw * v
    out['dome under-pressure (make-up path)'] = dp_dome
    out['_U0'] = Q_aw / A_slot
    out['_rimfrac'] = CdA_r / (CdA_aw + CdA_r)
    # ---- fume path, hot
    rho_h = rho_air(Tex) * (1 - 0.0)  # vapour lowers density slightly; neglect
    mu_h = mu_air(Tex)
    Vh = m_air / rho_air(Tex) + mv / M_H2O * R_U * (Tex + 273.15) / P_ATM
    out['_Vhot'] = Vh
    if geom == 'asdrawn':
        A_band, sigma = 2 * math.pi * 0.045 * 0.015, 0.40
    else:
        A_band, sigma = 2 * math.pi * 0.045 * 0.024, 0.50
    va = Vh / A_band
    out['perforated band'] = idelchik_perf(sigma) * 0.5 * rho_h * va ** 2
    out['_v_band_hole'] = va / sigma
    # grease mesh: 3 layers 20-mesh 0.4 mm wire behind the band (same gross area)
    Kl, Re = wieghardt_screen(0.469, va, 0.0004, mu_h / rho_h)
    out['grease mesh (3 layers 20-mesh)'] = 3 * Kl * 0.5 * rho_h * va ** 2
    # turn up into cartridge face (84 mm)
    A_face = math.pi * 0.042 ** 2
    vf = Vh / A_face
    out['turn into cartridge'] = 1.0 * 0.5 * rho_h * vf ** 2
    # cartridge: reference cart_ref Pa at 5 std L/s, 59 C, 0.3 g/s (6.03 L/s actual)
    V_ref = rho_a * 5e-3 / rho_air(59.3) + 0.3e-3 / M_H2O * R_U * (59.3 + 273.15) / P_ATM
    visc = cart_ref * cart_visc_frac * (mu_h / mu_air(59.3)) * (Vh / V_ref)
    inert = cart_ref * (1 - cart_visc_frac) * (rho_h / rho_air(59.3)) * (Vh / V_ref) ** 2
    out['cartridge (clean)'] = visc + inert
    # fan inlet contraction to 45 mm eye
    A_eye = math.pi * 0.0225 ** 2
    ve = Vh / A_eye
    out['fan inlet contraction'] = 0.3 * 0.5 * rho_h * ve ** 2
    # exhaust slot 30 cm2 (as drawn 20 cm2)
    A_ex = 20e-4 if geom == 'asdrawn' else 32e-4
    vx = Vh / A_ex
    out['exhaust plenum + slot'] = 1.5 * 0.5 * rho_h * vx ** 2
    out['_v_exh'] = vx
    tot = sum(v_ for k, v_ in out.items() if not k.startswith('_'))
    out['TOTAL'] = tot
    out['_air_power_W'] = tot * Vh
    return out


for geom in ('asdrawn', 'optimised'):
    for label, temps, T_in in (("electric/induction", {3.0: 67.0, 5.0: 59.3, 7.5: 54.1}, 25.0), ("gas medium", {3.0: 105.5, 5.0: 95.6, 7.5: 89.2}, 60.0)):
        for cart in (50.0, 70.0, 110.0):
            print(f"\n--- geometry {geom}, {label}, cartridge {cart:.0f} Pa clean at 5 std L/s ---")
            res = {Q: system(Q, T, geom=geom, cart_ref=cart, T_in=T_in) for Q, T in temps.items()}
            keys = [k for k in res[5.0].keys()]
            for k in keys:
                print(f"{k:38s} " + "  ".join(f"{res[Q][k]:8.2f}" for Q in (3.0, 5.0, 7.5)))

print("\n=== Loaded cartridge (viscous part x2) at geometry optimised, electric ===")
for cart in (50.0, 70.0, 110.0):
    for Q, T in ((3.0, 67.0), (5.0, 59.3), (7.5, 54.1)):
        r = system(Q, T, geom='optimised', cart_ref=cart)
        clean = r['cartridge (clean)']
        # doubled viscous part
        V_ref = rho_a * 5e-3 / rho_air(59.3) + 0.3e-3 / M_H2O * R_U * (59.3 + 273.15) / P_ATM
        visc = cart * 0.65 * (mu_air(T) / mu_air(59.3)) * (r['_Vhot'] / V_ref)
        tot_loaded = r['TOTAL'] + visc
        print(f"cart {cart:.0f}: Q={Q}: total clean {r['TOTAL']:.0f} Pa, loaded {tot_loaded:.0f} Pa, V_hot={r['_Vhot']*1e3:.2f} L/s, air power clean {r['_air_power_W']:.2f} W loaded {tot_loaded*r['_Vhot']:.2f} W")

print("\n=== Tip speed / rpm for backward-curved impeller, psi_static = 0.6-0.8 on 0.5 rho u^2 ===")
for dp in (50, 75, 100, 150, 200, 260):
    for psi in (0.6, 0.8):
        u = math.sqrt(2 * dp / (rho_air(60) * psi))
        print(f"dp={dp} psi={psi}: u2={u:.1f} m/s -> rpm D=75: {u/(math.pi*0.075)*60:.0f}, D=85: {u/(math.pi*0.085)*60:.0f}", end=" | ")
    print()

print("\n=== V1 estimate: 16 x 5 mm holes + rim leak + filter stack vs fan curve ===")
A_holes = 16 * math.pi * 0.0025 ** 2
print(f"hole area {A_holes*1e4:.2f} cm2")
def v1(Q, A_rim=4e-4, filt45=45.0):
    CdA = 0.62 * A_holes + 0.65 * A_rim
    inlet = 0.5 * rho_a * (Q / CdA) ** 2
    filt = filt45 * Q / 4e-3
    fan = 121.0 * (1 - (Q / 8.73e-3) ** 2)
    return inlet, filt, fan, CdA
for A_rim in (1e-4, 4e-4, 8e-4):
    for filt in (30.0, 45.0, 70.0):
        lo, hi = 1e-4, 8.7e-3
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            i, f, fn, CdA = v1(mid, A_rim, filt)
            if i + f > fn:
                hi = mid
            else:
                lo = mid
        i, f, fn, CdA = v1(lo, A_rim, filt)
        vh = lo * (0.62 * A_holes / CdA) / A_holes
        print(f"A_rim={A_rim*1e4:.0f}cm2 filter {filt:.0f} Pa@4L/s: Q={lo*1e3:.2f} L/s ({lo/0.47195e-3:.1f} cfm) lid dP={i:.0f} Pa filter={f:.0f} Pa hole mean v={vh:.1f} m/s jet v={vh/0.62:.1f} m/s")
