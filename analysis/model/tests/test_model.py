"""Unit tests for panhalo_model: units, hand calculations, published examples and
limiting cases.  Run with:  pytest -q   (from analysis/model)"""
import copy
import json
import math
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import panhalo_model as m  # noqa: E402


@pytest.fixture(scope="module")
def P():
    return m.load_params()


@pytest.fixture(scope="module")
def SYS(P):
    return m.System(P)


# ------------------------------------------------------------------ properties
def test_air_properties_against_tables():
    assert m.rho_air(25.0) == pytest.approx(1.184, rel=2e-3)          # kg/m3
    assert m.rho_air(100.0) == pytest.approx(0.946, rel=3e-3)
    assert m.mu_air(25.0) == pytest.approx(1.849e-5, rel=1e-2)        # Pa.s
    assert m.mu_air(100.0) == pytest.approx(2.181e-5, rel=1.5e-2)
    assert m.k_air(26.85) == pytest.approx(0.0263, rel=1.5e-2)        # W/mK at 300 K
    assert m.cp_air(26.85) == pytest.approx(1007.0, rel=5e-3)
    assert m.pr_air(26.85) == pytest.approx(0.707, rel=2e-2)


def test_moist_air_is_lighter_than_dry_air():
    assert m.rho_air(60.0, w=0.06) < m.rho_air(60.0)
    # w = 0.622 p_v/(p - p_v) and rho = p_da/(R_da T) + p_v/(R_v T)
    w = 0.05
    pv = m.vapour_pressure(w)
    rho = (m.P_STD - pv) / (m.R_DA * 333.15) + pv / (m.R_WV * 333.15)
    assert m.rho_air(60.0, w=w) == pytest.approx(rho, rel=1e-4)


# ------------------------------------------------------------- psychrometrics
@pytest.mark.parametrize("T_C, p_kPa", [(0.01, 0.6117), (20.0, 2.339), (25.0, 3.169),
                                        (50.0, 12.35), (60.0, 19.95), (80.0, 47.41),
                                        (100.0, 101.42)])
def test_saturation_pressure_vs_steam_table(T_C, p_kPa):
    assert float(m.p_sat(T_C)) / 1000.0 == pytest.approx(p_kPa, rel=2e-3)


def test_dew_point_vs_table_values():
    # 25 C / 50 % RH -> dew point 13.9 C, humidity ratio 9.9 g/kg (ASHRAE psychrometric chart)
    pv = 0.5 * float(m.p_sat(25.0))
    assert m.dew_point(pv) == pytest.approx(13.87, abs=0.1)
    assert m.humidity_ratio(pv) == pytest.approx(0.00988, rel=1e-2)
    # inverse consistency over the range of interest
    for t in (5.0, 30.0, 45.0, 70.0, 95.0):
        assert m.dew_point(float(m.p_sat(t))) == pytest.approx(t, abs=1e-4)
    assert m.vapour_pressure(m.humidity_ratio(5000.0)) == pytest.approx(5000.0, rel=1e-12)


def test_moist_state_mass_balance_and_dew_point(P):
    Q, evap = 5e-3, 0.3e-3
    ms = m.moist_state(Q, evap, 60.0, P["ambient"])
    assert ms["m_da"] + ms["m_v"] == pytest.approx(m.rho_ambient(P["ambient"]) * Q, rel=1e-12)
    # hand calculation: w = w_amb + evap / m_da
    assert ms["w"] == pytest.approx(ms["w_amb"] + evap / ms["m_da"], rel=1e-9)
    assert 40.0 < ms["T_dew_C"] < 50.0 and 0.0 < ms["RH"] < 1.0
    dry = m.moist_state(Q, 0.0, 25.0, P["ambient"])
    assert dry["RH"] == pytest.approx(P["ambient"]["RH"], rel=1e-9)
    assert dry["T_dew_C"] == pytest.approx(13.87, abs=0.1)
    # more evaporation or less flow -> higher dew point
    assert m.moist_state(3e-3, evap, 60.0, P["ambient"])["T_dew_C"] > ms["T_dew_C"]
    assert m.moist_state(Q, 1e-3, 60.0, P["ambient"])["T_dew_C"] > ms["T_dew_C"]


def test_fog_on_mixing(P):
    assert m.fog_on_mixing(25.0, m.humidity_ratio(0.5 * float(m.p_sat(25.0))), P["ambient"])[0] is False
    # saturated 80 C exhaust into 25 C room air must fog
    assert m.fog_on_mixing(80.0, m.humidity_ratio(float(m.p_sat(80.0))), P["ambient"])[0] is True


# ------------------------------------------------------------ elementary losses
def test_orifice_equation_hand_calc():
    A, Cd, rho, dp = 6.6e-4, 0.61, 1.184, 10.0
    mdot = Cd * A * math.sqrt(2.0 * rho * dp)                      # 1.959e-3 kg/s
    assert mdot == pytest.approx(1.959e-3, rel=1e-3)
    assert m.orifice_mdot(dp, A, Cd, rho) == pytest.approx(mdot, rel=1e-12)
    assert m.orifice_dp(mdot, A, Cd, rho) == pytest.approx(dp, rel=1e-12)
    assert m.orifice_mdot(-dp, A, Cd, rho) == pytest.approx(-mdot, rel=1e-12)
    # quadratic law
    assert m.orifice_dp(2 * mdot, A, Cd, rho) == pytest.approx(4 * dp, rel=1e-12)


def test_slot_model_limits_and_inverse():
    h, w, L, rho, mu = 0.75e-3, 0.88, 4e-3, 1.184, 1.84e-5
    mdot = 1e-3
    dp = m.slot_dp(mdot, h, w, L, rho, mu, 1.5)
    assert m.slot_mdot(dp, h, w, L, rho, mu, 1.5) == pytest.approx(mdot, rel=1e-10)
    V = mdot / (rho * h * w)
    # zero land -> pure minor loss; zero minor loss -> plane Poiseuille 12 mu L V / h^2
    assert m.slot_dp(mdot, h, w, 0.0, rho, mu, 1.5) == pytest.approx(1.5 * 0.5 * rho * V ** 2)
    assert m.slot_dp(mdot, h, w, L, rho, mu, 0.0) == pytest.approx(12 * mu * L * V / h ** 2)


def test_ergun_against_published_example():
    """Geankoplis, Transport Processes and Unit Operations (3rd ed.), Example 3.1-4:
    air at 311 K through a 2.44 m bed of 12.7 mm spheres, eps = 0.38, G' = 1.225 kg/m2s,
    mu = 1.90e-5 Pa.s, mean density 1.221 kg/m3 -> dp = 0.0497e5 Pa."""
    rho, mu = 1.221, 1.90e-5
    v = 1.225 / rho
    dp = m.ergun_dp(v, 2.44, 0.0127, 0.38, rho, mu)
    assert dp == pytest.approx(0.0497e5, rel=0.01)


def test_ergun_limits():
    # creeping flow -> Kozeny-Carman-type viscous term only, linear in v
    a = m.ergun_dp(1e-4, 0.01, 1e-3, 0.4, 1.2, 1.8e-5)
    b = m.ergun_dp(2e-4, 0.01, 1e-3, 0.4, 1.2, 1.8e-5)
    assert b / a == pytest.approx(2.0, rel=1e-3)
    # high Re -> quadratic
    a = m.ergun_dp(50.0, 0.01, 5e-3, 0.4, 1.2, 1.8e-5)
    b = m.ergun_dp(100.0, 0.01, 5e-3, 0.4, 1.2, 1.8e-5)
    assert b / a == pytest.approx(4.0, rel=0.02)
    # proportional to depth; sphericity reduces the effective diameter
    assert m.ergun_dp(1.0, 0.02, 2e-3, 0.4, 1.0, 2e-5) == pytest.approx(
        2 * m.ergun_dp(1.0, 0.01, 2e-3, 0.4, 1.0, 2e-5))
    assert m.ergun_dp(1.0, 0.01, 2e-3, 0.4, 1.0, 2e-5, 0.75) > m.ergun_dp(1.0, 0.01, 2e-3, 0.4, 1.0, 2e-5)


def test_perforated_plate_coefficient():
    f = 0.4
    thin_81 = (0.707 * (1 - f) ** 0.375 + 1 - f) ** 2 / f ** 2          # Idelchik 8-1: 8.76
    assert thin_81 == pytest.approx(8.76, abs=0.02)
    assert m.K_perforated(f) == pytest.approx(thin_81, rel=0.03)         # tau 1.35 vs 1.414
    # fully open plate has no loss, K falls monotonically with open area and thickness
    assert m.K_perforated(1.0) == pytest.approx(0.0, abs=1e-12)
    ks = [m.K_perforated(x) for x in (0.2, 0.3, 0.4, 0.5, 0.6, 0.8)]
    assert all(a > b for a, b in zip(ks, ks[1:]))
    assert m.K_perforated(0.4, 0.8) < m.K_perforated(0.4, 0.2) < m.K_perforated(0.4, 0.0)
    # thick plate limit (tau -> 0): sudden contraction + sudden expansion + friction
    f, lb = 0.5, 3.0
    assert m.K_perforated(f, lb) == pytest.approx((0.5 * 0.5 ** 0.75 + 0.25 + 0.02 * lb) / 0.25)


def test_screen_coefficient_and_cross_check():
    f = m.screen_open_fraction(0.25e-3, 20.0)
    assert f == pytest.approx((1 - 0.25 / 1.27) ** 2)
    zq = 1.3 * (1 - f) + (1 / f - 1) ** 2
    assert m.K_screen(f, 5000.0) == pytest.approx(zq)
    assert m.K_screen(f, 20.0) == pytest.approx(22.0 / 20.0 + zq)
    # independent correlation (Wieghardt) agrees within 30 % in its range of validity
    for Re in (100.0, 200.0, 400.0):
        assert m.K_screen(f, Re) == pytest.approx(m.K_screen_wieghardt(f, Re), rel=0.30)


def test_radial_slot_friction_laminar_formula():
    Q, h, r1, r2, rho, mu = 1e-4, 4e-3, 0.052, 0.064, 1.184, 1.84e-5
    lam = 6 * mu * Q * math.log(r2 / r1) / (math.pi * h ** 3)
    assert m.radial_slot_friction(Q, h, r1, r2, rho, mu) == pytest.approx(lam, rel=1e-12)
    assert m.radial_slot_friction(2 * Q, h, r1, r2, rho, mu) >= 2 * lam * (1 - 1e-12)


# ------------------------------------------------------------- inlet network
@pytest.mark.parametrize("Q_Lps", [1.0, 3.0, 5.0, 7.5])
def test_parallel_branch_flow_conservation(P, Q_Lps):
    g = m.geom(P)
    rho_a = m.rho_ambient(P["ambient"])
    mt = rho_a * Q_Lps * 1e-3
    sp = m.inlet_split(mt, P, g, T_dome_C=60.0)
    # mass conservation
    assert sp["m_airwash"] + sp["m_leak"] == pytest.approx(mt, rel=1e-8)
    # each branch is consistent with its own pressure difference
    assert m.orifice_dp(sp["m_leak"], g["A_rim_leak"], P["rim_leak"]["Cd"], rho_a) == \
        pytest.approx(sp["dp_rim"], rel=1e-6)
    assert m.airwash_dp(sp["m_airwash"], P, g, 25.0) == pytest.approx(sp["dp_top"], rel=1e-6)
    assert sum(sp["parts_airwash"].values()) == pytest.approx(sp["dp_top"], rel=1e-6)
    # the two openings differ by the buoyant stack head
    H = g["z_ceil"] - 0.5 * P["airwash"]["slot_h_m"] - g["z_rim"]
    w_a = m.w_ambient(P["ambient"])
    assert sp["dp_rim"] - sp["dp_top"] == pytest.approx(m.stack_head(60.0, 25.0, H, w=w_a), rel=1e-9)
    assert 0.0 < sp["frac_airwash"] < 1.0


def test_inlet_limits(P):
    rho = m.rho_ambient(P["ambient"])
    mt = rho * 5e-3
    # air-wash closed -> everything through the rim orifice (hand calc)
    p2 = m.load_params({"airwash": {"enabled": False}})
    sp = m.inlet_split(mt, p2)
    A = P["rim_leak"]["gap_h_m"] * P["rim_leak"]["circumference_m"]
    assert sp["dp_rim"] == pytest.approx((mt / (0.61 * A)) ** 2 / (2 * rho), rel=1e-6)
    assert sp["m_airwash"] == 0.0
    # scheme R: 16 cm2 rim gap, Cd 0.61 -> 15.5 Pa at 5 L/s
    sp = m.inlet_split(mt, m.load_params(preset="scheme_R"))
    assert sp["dp_rim"] == pytest.approx((mt / (0.61 * 1.6e-3)) ** 2 / (2 * rho), rel=1e-6)
    assert sp["dp_rim"] == pytest.approx(15.5, abs=0.2)
    # wider air-wash slot -> lower under-pressure and larger air-wash share
    a = m.inlet_split(mt, m.load_params({"airwash": {"slot_h_m": 0.003}}))
    b = m.inlet_split(mt, m.load_params({"airwash": {"slot_h_m": 0.006}}))
    assert b["dp_rim"] < a["dp_rim"] and b["frac_airwash"] > a["frac_airwash"]
    # slot model (0.75 mm x 4 mm land): viscous-limited at small under-pressure (leaks
    # less than the Cd = 0.61 orifice), inertia-limited at large under-pressure where
    # its minor-loss coefficient 1.5 is equivalent to Cd = 0.816 (leaks more)
    ps = m.load_params({"rim_leak": {"model": "slot"}})
    g = m.geom(P)
    assert m.rim_leak_mdot(0.2, ps, g, 25.0) < m.rim_leak_mdot(0.2, P, g, 25.0)
    assert m.rim_leak_mdot(200.0, ps, g, 25.0) > m.rim_leak_mdot(200.0, P, g, 25.0)
    assert m.rim_leak_mdot(1e5, ps, g, 25.0) / m.rim_leak_mdot(1e5, P, g, 25.0) == \
        pytest.approx(1.0 / math.sqrt(1.5) / 0.61, rel=0.01)


def test_fan_off_chimney_flow(P):
    g = m.geom(P)
    sp = m.inlet_split(0.0, P, g, T_dome_C=140.0)
    # in at the rim, out through the top, zero net
    assert sp["m_leak"] > 0.0 and sp["m_airwash"] < 0.0
    assert sp["m_leak"] + sp["m_airwash"] == pytest.approx(0.0, abs=1e-9)
    assert 0.0 < sp["dp_rim"] < sp["dp_stack"]
    # no temperature difference -> no flow
    sp0 = m.inlet_split(0.0, P, g, T_dome_C=25.0)
    assert abs(sp0["m_leak"]) < 1e-9


def test_stack_head_hand_calc(P):
    # (1.184 - 0.946) * 9.80665 * 0.065 = 0.152 Pa for 100 C gas
    assert m.stack_head(100.0, 25.0, 0.065) == pytest.approx(0.152, abs=0.003)
    v = m.min_inflow_velocity(100.0, 25.0, 0.065)
    assert 0.5 * m.rho_air(25.0) * v ** 2 == pytest.approx(m.stack_head(100.0, 25.0, 0.065))
    q = m.min_flow_for_top_inflow(P, 100.0)
    assert m.inlet_split(m.rho_ambient(P["ambient"]) * q, P, None, 100.0)["dp_top"] == \
        pytest.approx(0.0, abs=1e-5)


# ------------------------------------------------------------- pleated filter
def test_pleat_geometry_hand_calc(P):
    geo = m.pleat_geometry(P["cartridge"], 0.0004)
    A_face = 0.25 * math.pi * 0.086 ** 2                                # 92 mm - 2 x 3 mm frame
    s = math.hypot(0.020, 0.0015)
    assert geo["A_face"] == pytest.approx(A_face)
    assert geo["A_media_gross"] == pytest.approx(A_face * 2 * s / 0.003)
    assert geo["A_media_gross"] == pytest.approx(0.0777, rel=2e-3)
    assert geo["A_media"] == pytest.approx(0.9 * geo["A_media_gross"])
    assert geo["w_open_m"] == pytest.approx(0.003 - 0.0008)
    # halving the pitch doubles the area (for depth >> pitch); media thicker than half
    # the pitch cannot be pleated
    c2 = dict(P["cartridge"], pleat_pitch_m=0.0015)
    assert m.pleat_geometry(c2, 0.0004)["A_media_gross"] == pytest.approx(2 * geo["A_media_gross"], rel=5e-3)
    assert m.pleat_geometry(P["cartridge"], 0.0016)["feasible"] is False


def test_cylinder_pleat_geometry(P):
    c = dict(P["cartridge"], type="cylinder", cyl_od_m=0.088, cyl_height_m=0.040,
             pleat_depth_m=0.012, pleat_pitch_m=0.003)
    geo = m.pleat_geometry(c, 0.0004)
    n = math.floor(math.pi * 0.064 / 0.003)
    assert geo["n_pleats"] == n
    # flank length is within 3 % of the radial depth; area = 2 n s H
    assert geo["flank_m"] == pytest.approx(0.012, rel=0.03)
    assert geo["A_media_gross"] == pytest.approx(2 * n * geo["flank_m"] * 0.040)
    assert geo["A_face"] == pytest.approx(math.pi * 0.088 * 0.040)


def test_pleat_channel_solver_vs_analytic_solution():
    """Rectangular channels of constant width have a closed-form solution:
    dp = q0/(C m) coth(m L / 2) + q0 L / (2 C),  C = w^3/(24 mu), m^2 = 2 k / C."""
    depth, flank, w = 0.020, 0.020, 0.001
    R = 115.0 / 0.053 / m.mu_air(23.0)            # media resistance / viscosity [1/m]
    N = 400
    num = m.pleat_channel_factor(depth, flank, np.full(N + 1, w), np.full(N + 1, w), R)
    C, k = w ** 3 / 24.0, (flank / depth) / R
    mm = math.sqrt(2 * k / C)
    ana = (1.0 / (C * mm) / math.tanh(mm * depth / 2) + depth / (2 * C)) / (R / flank)
    assert num == pytest.approx(ana, rel=1e-4)
    # wide channels -> ideal media-only pressure drop
    wide = m.pleat_channel_factor(depth, flank, np.full(N + 1, 0.02), np.full(N + 1, 0.02), R)
    assert wide == pytest.approx(1.0, abs=1e-3)
    # narrower channels always cost more
    narrow = m.pleat_channel_factor(depth, flank, np.full(N + 1, 5e-4), np.full(N + 1, 5e-4), R)
    assert narrow > num > wide


def test_media_pressure_drop_is_linear_and_viscosity_corrected(P):
    cold = m.System(m.load_params({"carbon": {"mode": "none"}}), thermal="cold")
    a = cold.breakdown(2e-3)["dp"]["Particulate media"]
    b = cold.breakdown(4e-3)["dp"]["Particulate media"]
    assert b / a == pytest.approx(2.0, rel=1e-9)
    # hand calc at 25 C: dP_ref * (v / 5.3 cm/s) * mu(25)/mu(23)
    bd = cold.breakdown(4e-3)
    v = 4e-3 / bd["info"]["filter"]["A_media"]
    assert bd["info"]["filter"]["v_media"] == pytest.approx(v)
    assert b == pytest.approx(115.0 * v / 0.053 * m.mu_air(25.0) / m.mu_air(23.0), rel=1e-9)
    # same MASS flow, hotter gas: velocity up by the density ratio, viscosity up
    hot = m.System(m.load_params({"carbon": {"mode": "none"}}), thermal=80.0)
    c = hot.breakdown(4e-3)["dp"]["Particulate media"]
    expect = b * (m.rho_air(25.0) / m.rho_air(80.0)) * (m.mu_air(80.0) / m.mu_air(25.0))
    # (density ratio at equal humidity ratio equals the dry-air ratio)
    assert c == pytest.approx(expect, rel=1e-6)


def test_loading_model_and_efficiency_helper():
    assert m.loading_multiplier(0.0, 10.0) == 1.0
    assert m.loading_multiplier(10.0, 10.0) == pytest.approx(2.0)
    assert m.loading_multiplier(20.0, 10.0, 2.0) == pytest.approx(5.0)
    assert m.media_efficiency(0.95, 0.053) == pytest.approx(0.95)
    assert m.media_efficiency(0.95, 0.03) > 0.95 > m.media_efficiency(0.95, 0.10)


def test_loaded_filter_raises_only_the_media_term(SYS):
    clean = SYS.breakdown(5e-3)
    loaded = SYS.breakdown(5e-3, loading_gm2=10.0)
    assert loaded["dp"]["Particulate media"] == pytest.approx(2 * clean["dp"]["Particulate media"])
    for k in m.GROUPS:
        if k != "Particulate media":
            assert loaded["dp"][k] == pytest.approx(clean["dp"][k])


# -------------------------------------------------------------------- carbon
def test_carbon_ntu_limits():
    r = m.carbon_ntu(0.5, 0.01, 0.002, 0.4, 40.0)
    assert r["eta"] == pytest.approx(1 - math.exp(-r["NTU"]))
    assert m.carbon_ntu(0.5, 1e-9, 0.002, 0.4, 40.0)["eta"] == pytest.approx(0.0, abs=1e-5)
    assert m.carbon_ntu(0.5, 1.0, 0.002, 0.4, 40.0)["eta"] == pytest.approx(1.0, abs=1e-9)
    # NTU proportional to depth; finer granules -> higher NTU; bypass caps efficiency
    assert m.carbon_ntu(0.5, 0.02, 0.002, 0.4, 40.0)["NTU"] == pytest.approx(2 * r["NTU"])
    assert m.carbon_ntu(0.5, 0.01, 0.001, 0.4, 40.0)["NTU"] > r["NTU"]
    assert m.carbon_ntu(0.5, 1.0, 0.002, 0.4, 40.0, bypass=0.1)["eta"] == pytest.approx(0.9)
    # Sherwood number: stagnant limit 2, and the published form at Re = 100, Sc = 1
    assert m.sherwood_wakao_funazkri(0.0, 1.0) == 2.0
    assert m.sherwood_wakao_funazkri(100.0, 1.0) == pytest.approx(2 + 1.1 * 100 ** 0.6)
    # hand calc of the external area: 6 (1 - eps) / d
    D = 8e-6 * (313.15 / 298.15) ** 1.75
    assert r["k_m"] == pytest.approx(r["Sh"] * D / 0.002)
    assert r["NTU"] == pytest.approx(r["k_m"] * 6 * 0.6 / 0.002 * 0.01 / 0.5)
    assert r["flag_shallow"] is False and m.carbon_ntu(0.5, 0.005, 0.002, 0.4, 40.0)["flag_shallow"] is True


# ---------------------------------------------------------------- system curve
def test_system_breakdown_is_complete_and_monotonic(SYS):
    bd = SYS.breakdown(5e-3)
    assert set(bd["dp"]) == set(m.GROUPS)
    assert all(v >= 0.0 for v in bd["dp"].values())
    assert bd["total"] == pytest.approx(sum(bd["dp"].values()))
    qs = [1e-3, 2e-3, 3e-3, 5e-3, 7.5e-3, 10e-3]
    dps = [SYS.dp_total(q) for q in qs]
    assert all(b > a for a, b in zip(dps, dps[1:]))
    assert SYS.dp_total(0.0) == 0.0


def test_hot_gas_volume_flow_exceeds_reference_flow(SYS, P):
    st = SYS.state(5e-3)
    assert st["Q_gas"] > 5e-3
    assert st["Q_gas"] * st["rho_gas"] == pytest.approx(m.rho_ambient(P["ambient"]) * 5e-3)
    cold = m.System(P, thermal="cold").state(5e-3)
    assert cold["Q_gas"] == pytest.approx(5e-3, rel=1e-9) and cold["T_gas_C"] == 25.0


def test_band_hand_calc_cold(P):
    cold = m.System(P, thermal="cold")
    bd = cold.breakdown(5e-3)
    V = 5e-3 / (2 * math.pi * 0.045 * 0.015)
    K = m.K_perforated(0.40, 0.0006 / 0.003) + 1.0
    rho = m.rho_ambient(P["ambient"])
    assert bd["dp"]["Intake band + turn"] == pytest.approx(K * 0.5 * rho * V ** 2, rel=1e-9)
    V_ex = 5e-3 / (2 * math.pi * 0.054 * 0.005 * 0.85)
    assert bd["dp"]["Exhaust slot"] == pytest.approx(1.5 * 0.5 * rho * V_ex ** 2, rel=1e-9)


# ------------------------------------------------------------------ radiation
def test_view_factors_vs_analytic_and_closure(P):
    A, F, recip_err = m.view_factors(P)
    assert np.allclose(F.sum(axis=1), 1.0, atol=1e-12)
    assert np.all(F >= -1e-12)
    # reciprocity A_i F_ij = A_j F_ji
    AF = A[:, None] * F
    assert np.allclose(AF, AF.T, rtol=1e-9, atol=1e-12)
    # two independent Monte-Carlo estimates of the floor<->wall exchange agree
    assert recip_err < 0.02
    # floor -> rim opening (analytic coaxial discs) = 1 - F(floor -> wall)
    ana = m.view_factor_coaxial_discs(0.120, 0.140, 0.050)
    assert ana == pytest.approx(0.7723, abs=2e-4)
    assert 1.0 - F[0, 1] == pytest.approx(ana, abs=0.004)
    # the module (tray + basket side + flange) intercepts at least what the tray disc alone would
    tray = m.view_factor_coaxial_discs(0.120, 0.045, 0.065)
    assert F[0, 3] > tray and F[0, 3] < 3 * tray


def test_coaxial_disc_view_factor_limits():
    # equal discs very close together see only each other; far apart nothing
    assert m.view_factor_coaxial_discs(1.0, 1.0, 1e-4) == pytest.approx(1.0, abs=1e-3)
    assert m.view_factor_coaxial_discs(1.0, 1.0, 1e3) == pytest.approx(0.0, abs=1e-5)
    # textbook value: equal discs, h = r -> F = 0.382
    assert m.view_factor_coaxial_discs(1.0, 1.0, 1.0) == pytest.approx(0.382, abs=1e-3)


def test_radiosity_two_parallel_plates():
    # infinite parallel gray plates: q = sigma (T1^4 - T2^4) / (1/e1 + 1/e2 - 1)
    A = np.array([1.0, 1.0])
    F = np.array([[0.0, 1.0], [1.0, 0.0]])
    e1, e2, T1, T2 = 0.8, 0.5, 230.0, 60.0
    q = m.radiosity_net(A, F, [e1, e2], [T1, T2])
    ana = m.SIGMA * ((T1 + 273.15) ** 4 - (T2 + 273.15) ** 4) / (1 / e1 + 1 / e2 - 1)
    assert q[0] == pytest.approx(ana, rel=1e-10) and q[1] == pytest.approx(-ana, rel=1e-10)
    # isothermal enclosure exchanges nothing
    assert np.allclose(m.radiosity_net(A, F, [e1, e2], [100.0, 100.0]), 0.0, atol=1e-9)


# -------------------------------------------------------------------- thermal
def test_convection_correlations_order_of_magnitude():
    # hot plate facing up, 230 C in 60 C air, L = 6 cm: 8-11 W/m2K
    assert 8.0 < m.h_natural_plate_up(230.0, 60.0, 0.06) < 11.0
    assert m.h_natural_plate_up(60.0, 60.0, 0.06) == 0.0
    assert m.h_mixed(3.0, 4.0) == pytest.approx((27 + 64) ** (1 / 3))
    # laminar flat plate hand calc
    Re = 1.0 * 0.1 / m.nu_air(50.0)
    assert m.h_forced_plate(1.0, 0.1, 50.0) == pytest.approx(
        0.664 * math.sqrt(Re) * m.pr_air(50.0) ** (1 / 3) * m.k_air(50.0) / 0.1)


@pytest.mark.parametrize("Q_Lps", [3.0, 5.0, 7.5])
def test_thermal_energy_balance_closes(P, Q_Lps):
    th = m.thermal_steady(P, Q_Lps * 1e-3)
    assert th["converged"]
    assert th["residual_W"] < 1e-6
    # heat leaving the pan (convection + net radiation + vapour sensible heat)
    # = sensible heat carried by the exhaust + loss through the glass
    assert abs(th["closure_W"]) < 1e-6 * max(th["pan_heat_W"], 1.0)
    q = th["q_W"]
    assert q["rad_floor"] + q["rad_wall"] == pytest.approx(q["rad_to_glass"] + q["rad_to_module"], rel=1e-9)
    assert P["ambient"]["T_C"] < th["T_gas_C"] < P["pan"]["T_floor_C"]
    assert th["T_glass_out_C"] < th["T_glass_in_C"]


def test_thermal_trends(P):
    t3, t5, t75 = (m.thermal_steady(P, q)["T_gas_C"] for q in (3e-3, 5e-3, 7.5e-3))
    assert t3 > t5 > t75                                   # more flow -> cooler gas
    hot = m.thermal_steady(P, 5e-3, T_floor_C=260.0, T_wall_C=205.0)["T_gas_C"]
    cool = m.thermal_steady(P, 5e-3, T_floor_C=180.0, T_wall_C=140.0)["T_gas_C"]
    assert hot > t5 > cool                                 # hotter pan -> hotter gas
    # no heat source: everything stays at room temperature
    off = m.thermal_steady(P, 5e-3, T_floor_C=25.0, T_wall_C=25.0, evap_gps=0.0)
    for key in ("T_gas_C", "T_glass_in_C", "T_module_C"):
        assert off[key] == pytest.approx(25.0, abs=1e-6)
    # food covering the pan (100 C wet surface) cools everything
    wet = m.thermal_steady(m.load_params({"pan": {"food_cover_frac": 0.6}}), 5e-3)
    assert wet["T_gas_C"] < t5 and wet["T_glass_in_C"] < m.thermal_steady(P, 5e-3)["T_glass_in_C"]


def test_air_wash_cools_the_glass(P):
    cmp_ = m.glass_temperature_compare(P, 5e-3)
    assert cmp_["T"]["T_glass_in_C"] < cmp_["R"]["T_glass_in_C"]


def test_fan_off_state_is_hotter_and_balanced(P):
    on = m.thermal_steady(P, 5e-3)
    off = m.fan_off_state(P)
    assert off["converged"] and abs(off["closure_W"]) < 1e-6
    assert off["T_gas_C"] > on["T_gas_C"] and off["T_module_C"] > on["T_module_C"]
    assert 0.0 < off["Q_chimney"] < 1e-3


def test_transient_module_limits(P):
    # no heat source -> the module only warms by its own electronics (a few kelvin)
    cold = m.load_params({"pan": {"T_floor_C": 25.0, "T_wall_C": 25.0, "evap_gps": 0.0}})
    tr = m.transient_module(cold, t_cook_s=300.0, t_soak_s=300.0, soak="off")
    assert tr["T_lower_max_C"] == pytest.approx(25.0, abs=1.0)
    assert 25.0 <= tr["T_batt_max_C"] < 30.0
    # hot pan: fan run-on leaves the module cooler than fan-off; a hot pan with the
    # fan off is the worst case
    off = m.transient_module(P, soak="off")
    run = m.transient_module(P, soak="run_on")
    worst = m.transient_module(P, soak="burner_on")
    assert run["T_lower_C"][-1] < off["T_lower_C"][-1] < worst["T_lower_C"][-1]
    assert run["T_batt_max_C"] <= off["T_batt_max_C"] <= worst["T_batt_max_C"]
    assert len(off["t_s"]) == len(off["T_batt_C"]) and off["t_s"][-1] == pytest.approx(2100.0)


# ---------------------------------------------------------------------- plume
def test_plume_correlations(P):
    # ASHRAE / VDI form, value quoted in research/R01: 500 W, D = 0.30 m, z = 0.05 m -> 9.7 L/s
    assert m.plume_flow_vdi(500.0, 0.05, 0.30) * 1e3 == pytest.approx(9.65, abs=0.05)
    # hand calc: 0.005 * 1000^(1/3) * (0.3 + 1.26*0.3)^(5/3)
    assert m.plume_flow_vdi(1000.0, 0.3, 0.3) == pytest.approx(0.005 * 10.0 * 0.678 ** (5 / 3), rel=1e-12)
    # MTT point-source plume with alpha = 0.13 reproduces k = 0.005 within 3 %
    z_eff = 0.05 + 1.26 * 0.30
    assert m.plume_flow_mtt(500.0, z_eff) == pytest.approx(m.plume_flow_vdi(500.0, 0.05, 0.30), rel=0.03)
    # scaling laws: Q ~ Phi^(1/3) z^(5/3)
    assert m.plume_flow_mtt(8000.0, 1.0) / m.plume_flow_mtt(1000.0, 1.0) == pytest.approx(2.0)
    assert m.plume_flow_mtt(500.0, 2.0) / m.plume_flow_mtt(500.0, 1.0) == pytest.approx(2 ** (5 / 3))
    assert 100.0 < m.open_pan_convective_power(P) < 250.0


def test_steam_burst_capacity(P):
    # 5 L/s of 61 C gas = 5.6 L/s actual; steam at 100 C has 0.588 kg/m3 -> ~3.3 g/s
    cap = m.steam_burst_capacity_gps(5e-3, 61.0, P["ambient"])
    assert cap == pytest.approx(5e-3 * (334.15 / 298.15) * 101325 / (461.52 * 373.15) * 1e3, rel=1e-6)


# -------------------------------------------------------------------- battery
def test_battery_runtime_hand_calc():
    cell = m.load_batteries()["cells"]["liion_18650_3000"]
    r = m.battery_runtime(cell, 3.0, boost_eff=0.88, usable_frac=0.85)
    E = 3.6 * 3.0 * 0.85                                   # 9.18 Wh
    P_cell = 3.0 / 0.88
    I = P_cell / 3.6
    assert r["E_usable_Wh"] == pytest.approx(E)
    assert r["I_A"] == pytest.approx(I)
    assert r["runtime_min"] == pytest.approx(60 * E / (P_cell + I * I * 0.030))
    assert r["runtime_min"] == pytest.approx(160.3, abs=0.2)
    assert r["sessions"] == pytest.approx(r["runtime_min"] / 12.0)
    # twice the load -> slightly less than half the runtime; aged cell -> 80 %
    assert m.battery_runtime(cell, 6.0)["runtime_min"] < 0.5 * r["runtime_min"]
    assert m.battery_runtime(cell, 3.0, eol_frac=0.8)["runtime_min"] == pytest.approx(0.8 * r["runtime_min"])


# ----------------------------------------------------------------------- fans
def test_fan_data_integrity():
    db = m.load_fans()
    for fid in db["fans"]:
        fan = m.Fan(fid, db)
        assert fan.Q[0] == 0.0 and fan.dP[-1] == 0.0
        assert np.all(np.diff(fan.Q) > 0) and np.all(np.diff(fan.dP) <= 0)
        assert fan.dP_shutoff > 0 and fan.Q_free > 0 and 0 < fan.stall_frac < 1
    f = m.Fan("v1_blower")
    assert f.Q_free == pytest.approx(18.5 * 0.4719474e-3, rel=1e-3)        # 18.5 CFM
    assert f.dP_shutoff == pytest.approx(12.35 * 9.80665, rel=1e-3)        # 12.35 mmH2O


def test_fan_affinity_laws():
    f = m.Fan("delta_bfb1012h")
    Q = 0.4 * f.Q_free
    for s in (0.5, 0.8, 1.2):
        assert f.dp(Q * s, s) == pytest.approx(s ** 2 * f.dp(Q, 1.0), rel=1e-12)       # dP ~ N^2 at Q ~ N
        assert f.power(Q * s, s, P_fixed=0.0) == pytest.approx(s ** 3 * f.power(Q, 1.0, P_fixed=0.0), rel=1e-12)
    # density: pressure and power scale with rho at the same volume flow
    assert f.dp(Q, 1.0, rho=0.9) == pytest.approx(0.75 * f.dp(Q, 1.0, rho=1.2))
    assert f.power(Q, 1.0, rho=0.9, P_fixed=0.0) == pytest.approx(0.75 * f.power(Q, 1.0, rho=1.2, P_fixed=0.0))
    # shut-off and free-air limits, rated power at free air
    assert f.dp(0.0) == pytest.approx(f.dP_shutoff) and f.dp(f.Q_free) == pytest.approx(0.0, abs=1e-9)
    assert f.power(f.Q_free, 1.0, P_fixed=0.0) == pytest.approx(f.P_rated)
    assert f.stalled(0.1 * f.Q_free) and not f.stalled(0.6 * f.Q_free)
    assert f.stalled(0.6 * f.Q_free, s=2.0)                               # same flow at twice the speed


def test_explicit_datasheet_curve_overrides_shape():
    db = m.load_fans()
    db["fans"]["x"] = dict(db["fans"]["delta_bfb0712h"], curve={"Q_Lps": [0, 2, 4, 6], "dP_Pa": [100, 110, 60, 0]})
    f = m.Fan("x", db)
    assert f.Q_free == pytest.approx(6e-3) and f.dp(2e-3) == pytest.approx(110.0)
    assert f.stall_frac == pytest.approx(2.0 / 6.0)                        # interior pressure peak
    assert f.stalled(1e-3) and not f.stalled(3e-3)


def test_operating_point_and_required_speed_are_consistent():
    p = m.load_params(preset="variant_B")
    s = m.System(p)
    fan = m.Fan("custom_bc80_target")
    op = m.operating_point(fan, s)
    st = op["breakdown"]["state"]
    assert fan.dp(st["Q_gas"], 1.0, st["rho_gas"]) == pytest.approx(op["dp"], rel=1e-5)
    req = m.required_speed(fan, s, 3e-3)
    assert req["speed_ratio"] < 1.0 and req["feasible"]
    back = m.operating_point(fan, s, speed_rpm=req["speed_rpm"])
    assert back["Q_ref"] == pytest.approx(3e-3, rel=1e-4)
    # a loaded filter needs more speed for the same flow
    assert m.required_speed(fan, s, 3e-3, loading_gm2=10.0)["speed_rpm"] > req["speed_rpm"]
    # electrical power can never be below the delivered air power
    assert 0.0 < op["eta_total"] < 0.6


def test_fan_sizing_similarity():
    r = m.fan_sizing(5e-3, 200.0, rho=1.0, psi=1.0)
    assert r["tip_speed"] == pytest.approx(20.0)
    assert r["air_power_W"] == pytest.approx(1.0)
    row = [x for x in r["rows"] if x["rpm"] == 3000][0]
    assert row["D_mm"] == pytest.approx(2e3 * 20.0 / (2 * math.pi * 50.0))


# ---------------------------------------------------------------------- noise
def test_noise_laws():
    f = m.Fan("delta_bfb1012h")
    nom, lo, hi = m.fan_noise(f, 1.0)
    assert nom == pytest.approx(f.noise_rated) and lo < nom < hi
    assert m.fan_noise(f, 0.5)[0] == pytest.approx(f.noise_rated - 50 * math.log10(2.0))   # -15.05 dB
    assert m.fan_noise(f, 1.0, distance_m=0.5)[0] == pytest.approx(f.noise_rated + 6.02, abs=0.01)
    assert m.spl_at_distance(50.0, 2.0) == pytest.approx(50.0 - 6.02, abs=0.01)
    assert m.combine_levels([40.0, 40.0]) == pytest.approx(43.01, abs=0.01)
    assert m.combine_levels([50.0, 30.0]) == pytest.approx(50.04, abs=0.01)
    assert m.lw_from_spl(48.0, 1.0) == pytest.approx(59.0)
    # flow-noise estimate: sixth power of velocity, proportional to area
    assert m.flow_noise_lw(4.0, 1.0, 1e-3) - m.flow_noise_lw(2.0, 1.0, 1e-3) == pytest.approx(60 * math.log10(2))
    assert m.flow_noise_lw(2.0, 1.0, 2e-3) - m.flow_noise_lw(2.0, 1.0, 1e-3) == pytest.approx(10 * math.log10(2))
    # ASHRAE specific sound power: +10 dB per decade of flow, +20 dB per decade of pressure
    a = m.ashrae_fan_lwa(0.005, 100.0)
    assert m.ashrae_fan_lwa(0.05, 100.0) - a == pytest.approx(10.0, abs=1e-9)
    assert m.ashrae_fan_lwa(0.005, 1000.0) - a == pytest.approx(20.0, abs=1e-9)


def test_system_noise_combines_sources():
    p = m.load_params(preset="variant_B")
    s = m.System(p)
    fan = m.Fan("custom_bc80_target")
    op = m.required_speed(fan, s, 5e-3)
    n1, n05 = m.system_noise(fan, op, s, 1.0), m.system_noise(fan, op, s, 0.5)
    assert n1["total_lo"] < n1["total_dBA"] < n1["total_hi"]
    assert n1["total_dBA"] >= n1["fan_dBA"]
    assert n05["total_dBA"] - n1["total_dBA"] == pytest.approx(6.02, abs=0.01)


# ------------------------------------------------------------------------- V1
def test_v1_model_hand_calc_and_choking():
    v1 = m.SystemV1(sealed_rim=True)
    Q = 3e-3
    bd = v1.breakdown(Q)
    rho = m.rho_ambient(v1.amb)
    A = 16 * 0.25 * math.pi * 0.0055 ** 2
    assert bd["dp"]["Make-up holes + rim"] == pytest.approx((rho * Q / (0.62 * A)) ** 2 / (2 * rho), rel=1e-9)
    assert bd["total"] == pytest.approx(sum(bd["dp"].values()))
    leaky = m.SystemV1(sealed_rim=False)
    assert leaky.dp_total(Q) < v1.dp_total(Q)
    fan = m.Fan("v1_blower")
    op = m.operating_point(fan, v1)
    assert op["Q_ref"] < 0.5 * fan.Q_free          # far below free-air flow
    assert op["breakdown"]["info"]["V_hole"] > 5.0  # jets through the make-up holes


# ------------------------------------------------------------ data / presets
def test_data_files_are_flagged_and_complete():
    media = m.load_media()
    for grade in ("MERV13_glass", "MERV14_glass", "MERV15_glass", "E10_glass", "E11_glass",
                  "E12_glass", "H13_glass"):
        d = media["media"][grade]
        assert d["dp_ref_Pa"] > 0 and 0 < d["eta_mpps"] < 1 and d["thickness_m"] > 0
        # consistent with the stated quality factor (transparent generation rule)
        assert -math.log(1 - d["eta_mpps"]) / d["dp_ref_Pa"] == pytest.approx(0.026, rel=0.03)
    grades = ["MERV13_glass", "MERV14_glass", "MERV15_glass", "E10_glass", "E11_glass", "E12_glass", "H13_glass"]
    dps = [media["media"][x]["dp_ref_Pa"] for x in grades]
    assert dps == sorted(dps)
    for cid, c in m.load_batteries()["cells"].items():
        assert c["V_nom"] > 0 and c["capacity_Ah"] > 0 and c["R_int_ohm"] > 0
    for name in m.PRESETS:
        p = m.load_params(preset=name)
        assert m.System(p).dp_total(3e-3) > 0.0


def test_overrides_do_not_mutate_defaults():
    a = m.load_params({"pan": {"T_floor_C": 999.0}})
    b = m.load_params()
    assert a["pan"]["T_floor_C"] == 999.0 and b["pan"]["T_floor_C"] == 230.0
    assert a["pan"]["r_floor_m"] == b["pan"]["r_floor_m"]


def test_evaluate_config_reports_all_modes():
    res = m.evaluate_config(m.load_params(preset="variant_B"), fan_id="custom_bc80_target")
    assert set(res) == {"low", "normal", "boost"}
    for r in res.values():
        assert r["Q_Lps"] <= r["Q_target_Lps"] + 1e-6
        assert r["noise_05m"][0] - r["noise_1m"][0] == pytest.approx(6.02, abs=0.01)
        assert r["battery"]["runtime_min"] > 0 and 0.0 < r["RH"] < 1.0
        assert r["battery_eol"]["runtime_min"] == pytest.approx(0.8 * r["battery"]["runtime_min"])
        assert r["T_dew_C"] < r["T_gas_C"]          # no condensation in the filter at steady state


def test_cylinder_cartridge_and_scheme_r_run_end_to_end():
    cyl = m.load_params({"cartridge": {"type": "cylinder", "cyl_od_m": 0.086, "cyl_height_m": 0.045,
                                       "pleat_depth_m": 0.014, "pleat_pitch_m": 0.0025},
                         "carbon": {"mode": "none"}})
    s = m.System(cyl)
    bd = s.breakdown(5e-3)
    assert bd["feasible"] and bd["total"] > 0 and bd["info"]["filter"]["A_media"] > 0.05
    r = m.System(m.load_params(preset="scheme_R"))
    bdr = r.breakdown(5e-3)
    assert bdr["state"]["split"]["m_airwash"] == 0.0 and bdr["dp"]["Make-up inlet"] > 10.0
    # hotter make-up air (gas hob preset) -> hotter filter and a higher system pressure
    g = m.System(m.load_params(preset="gas_hob"))
    base = m.System(m.load_params())
    assert g.state(5e-3)["T_gas_C"] > base.state(5e-3)["T_gas_C"] + 20.0
    assert g.dp_total(5e-3) > base.dp_total(5e-3)


def test_select_fan_and_speed_limits():
    p = m.load_params(preset="variant_B")
    s = m.System(p)
    fid, ok = m.select_fan(p, s)
    fan = m.Fan(fid)
    req = m.required_speed(fan, s, p["modes_Lps"]["normal"] * 1e-3)
    assert ok and req["feasible"] and req["speed_ratio"] <= fan.max_s
    # an impossible duty is reported as not reached, at the fan's maximum speed
    r = m.evaluate_mode(s, m.Fan("class_6025"), 7.5e-3)
    assert not r["reached"] and r["Q_Lps"] < 7.5 and r["speed_rpm"] == pytest.approx(4800.0)
    # specific sound power levels of the tier-1 scroll blowers sit near K04's fit, which is
    # L_s = 42 dB(A) with the free-field catalog convention (review fix: was 39 with +8 dB)
    for f_ in ("delta_bfb0712h", "delta_bfb0712hh", "delta_bfb1012h"):
        assert m.specific_sound_level(m.Fan(f_)) == pytest.approx(42.0, abs=2.5)
    # duty law: +10 dB per decade of flow, +20 dB per decade of pressure, K04 form
    assert m.duty_noise(5e-3, 150.0) == pytest.approx(1.0 + 10 * math.log10(5.0) + 20 * math.log10(150.0), abs=0.05)


def test_mesh_flooding_and_life_helpers(P, SYS):
    bd = SYS.breakdown(7.5e-3)
    mesh = bd["info"]["mesh"]
    rho = bd["state"]["rho_gas"]
    assert mesh["v_flood"] == pytest.approx(0.107 * math.sqrt((900.0 - rho) / rho))
    assert 0.0 < mesh["flood_frac"] < 1.0
    lo = m.cooks_to_loading(P, SYS)
    assert lo["cooks"] == pytest.approx(P["cartridge"]["loading_double_gm2"] / lo["gm2_per_cook"])
    ca = m.carbon_life_cooks(P, SYS)
    assert ca["cooks"] == pytest.approx(ca["carbon_g"] * P["cooking"]["carbon_capacity_frac"] / ca["voc_g_per_cook"])


# ------------------------------------------------- regression tests added by the review
def test_review_noise_convention_is_free_field():
    """Catalog dBA is a free-field (spherical) level: L_W = L_p + 11 dB at 1 m.  The duty law
    must round-trip a fan's own rating at the duty where its specific level is evaluated,
    and K04's fit LpA = 1 + 10 lg Q[L/s] + 20 lg dp must come out with the free-field defaults."""
    f = m.Fan("delta_bfb1012h")
    Q = 0.5 * f.Q_free
    Ls = m.specific_sound_level(f)
    assert m.lw_from_spl(50.0, 1.0) - 50.0 == pytest.approx(10 * math.log10(4 * math.pi), abs=0.01)
    assert m.duty_noise(Q, f.dp(Q), L_s=Ls) == pytest.approx(f.noise_rated, abs=1e-9)
    assert m.duty_noise(5e-3, 150.0) == pytest.approx(1.0 + 10 * math.log10(5.0) + 20 * math.log10(150.0), abs=0.01)
    # a level over a reflecting plane is 3 dB above the free-field level of the same source
    assert (m.duty_noise(5e-3, 150.0, hemispherical=True) - m.duty_noise(5e-3, 150.0)) == pytest.approx(3.0)


def test_review_ashrae_kw_conversion_and_two_sides():
    """Kw in SI (Q m3/s, P kPa) = I-P Kw (cfm, in.wg) + 45.33 dB; inlet + outlet = +3 dB."""
    off = 10 * math.log10(1.0 / (0.3048 ** 3 / 60.0)) + 20 * math.log10(1000.0 / 249.0889)
    assert m._KW_SI_OFFSET == pytest.approx(off, abs=0.01) and off == pytest.approx(45.33, abs=0.01)
    assert m._KW["scroll_fc"][0] == pytest.approx(53.0 + off)
    a1 = m.ashrae_fan_lwa(5e-3, 150.0, sides=1)
    assert m.ashrae_fan_lwa(5e-3, 150.0) - a1 == pytest.approx(10 * math.log10(2.0))


def test_review_fan_data_match_cited_datasheet_values():
    """Fan entries corrected from research/P01 reproduce the cited datasheet ratings
    (CFM -> L/s, inH2O -> Pa), and the K04 fan-law extrapolation is never auto-selected."""
    cfm, inwg = 0.4719474e-3, 249.0889
    hh = m.Fan("delta_bfb0712hh")
    assert hh.Q_free == pytest.approx(15.33 * cfm, rel=1e-3) and hh.N_rated == 4400.0
    assert hh.dP_shutoff == pytest.approx(0.977 * inwg, rel=1e-3)            # 243 Pa, not 248 Pa
    assert hh.dP_shutoff == pytest.approx(24.8 * 9.80665, rel=2e-3)
    vh = m.Fan("delta_bfb1012vh")
    assert vh.Q_free == pytest.approx(37.97 * cfm, rel=1e-3) and vh.N_rated == 4500.0
    assert vh.dP_shutoff == pytest.approx(1.952 * inwg, rel=1e-3) and vh.P_rated == pytest.approx(1.5 * 12.0)
    ss = m.Fan("samesky_cbm7530bf_160")
    assert ss.Q_free == pytest.approx(20.13 * cfm, rel=1e-3) and ss.dP_shutoff == pytest.approx(1.6 * inwg, rel=1e-3)
    assert m.Fan("delta_bfb1012eh").kind == "extrapolated"
    for preset in (None, "variant_B"):
        p = m.load_params(preset=preset)
        s = m.System(p)
        for kinds in (("catalog", "target"), ("catalog",)):
            fid, _ = m.select_fan(p, s, kinds=kinds)
            assert m.Fan(fid).kind != "extrapolated"


def test_review_headline_sentences_follow_the_results():
    """The generated headline must not assert a fixed conclusion: 'no fan reaches normal',
    'no condensation' and 'the exhaust fogs' are derived from the results."""
    import report
    R = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                                    "results", "summary.json")))
    R2 = copy.deepcopy(R)
    R2["Brief default"]["selected fan"]["reaches_normal"] = True
    R2["Brief default"]["selected fan"]["modes"]["normal"]["reached"] = True
    for q in ("3.0", "5.0", "7.5"):
        R2["moisture"]["evap0.3_Q%s" % q]["RH"] = 1.02
    R2["moisture"]["evap1.0_Q7.5"]["fog"] = False
    h1, h2 = report.headline(R), report.headline(R2)
    assert "No selectable fan" in h1 and "No selectable fan" not in h2 and "reaches the normal mode" in h2
    assert "no steady-state condensation" in h1 and "no steady-state condensation" not in h2
    assert "does not fog" in h2
