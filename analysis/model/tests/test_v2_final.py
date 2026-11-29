"""Tests of the V2 final D3 configuration (variant 'd3_radial_band', the record since the airflow fix; the fixed
geometry is tested in tests/test_v2_fix.py) and of the shared code (v2_final.py, spec_reconcile.py, v2_final_report.py):
geometry by hand, limiting cases, mass and energy balances, CFD reproduction, fan data against the
cited datasheets, the noise band rules, the reconciliation with the spec's script and the page
export schema.  Run with:  pytest -q tests/test_v2_final.py   (from analysis/model)"""
import json
import math
import os
import sys

import numpy as np
import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import panhalo_model as m  # noqa: E402
import v2_final as v  # noqa: E402

CFM, INWG, MMWG = 0.47194745e-3, 249.0889, 9.80665


@pytest.fixture(scope="module")
def P():
    return v.load_v2(variant=v.D3)


@pytest.fixture(scope="module")
def PR():
    return v.load_v2(variant="radial_8_3")


@pytest.fixture(scope="module")
def S(P):
    return v.systems(P)


@pytest.fixture(scope="module")
def REPORT():
    import v2_final_report as rep
    R = rep.compute()
    return R, rep.build_page(R)


# ------------------------------------------------------------------- geometry
def test_glass_geometry_matches_lead_8_2(P):
    assert v.glass_z_top(0.046, P) == pytest.approx(0.0, abs=1e-12)
    assert v.glass_z_top(0.140, P) == pytest.approx(-0.0658, abs=2e-4)        # "glass edge at z = -66"
    # underside is the concentric sphere R - t: about t / cos(slope) below the top surface
    r = 0.100
    slope = math.asin(r / 0.172)
    assert v.glass_z_top(r, P) - v.glass_z_under(r, P) == pytest.approx(0.003 / math.cos(slope), rel=0.02)
    # at the slot exit r 72 the underside is at z -12.8 mm (README V2.8 note on the cap slope)
    assert v.glass_z_under(0.072, P) == pytest.approx(-0.01283, abs=5e-5)


def test_variants_load(P, PR):
    assert P["variant"] == "d3_radial_band" and P["cartridge"]["type"] == "flat_minipleat"
    assert v.load_v2(variant="flat_9_2")["variant"] == "d3_radial_band"                  # old name still accepted
    assert not P["makeup"]["check_skirt"]["fitted"]                                       # lead 9.2: skirt removed
    assert PR["variant"] == "radial_8_3" and PR["cartridge"]["type"] == "radial"
    assert PR["makeup"]["check_skirt"]["fitted"] and PR["basket"]["r_m"] == 0.0725
    assert "variants" not in P and "variants" not in PR


def test_flow_areas_by_hand(P, PR):
    A = v.areas(P)
    assert A["inlet gap"] == pytest.approx(2 * math.pi * 0.0615 * 0.0065)                  # 25.1 cm2 (spec row 16)
    assert A["inlet gap"] * 1e4 == pytest.approx(25.1, abs=0.05)
    assert A["under-deck channel at r_in"] * 1e4 == pytest.approx(15.3, abs=0.05)           # spec row 17 (5.8 mm)
    assert A["annulus net"] * 1e4 == pytest.approx(13.2, abs=0.05)                          # spec row 22
    assert A["slot inlet"] * 1e4 == pytest.approx(2 * math.pi * 4.2 * 0.65, rel=1e-9)
    assert A["slot exit"] == pytest.approx(2 * math.pi * 0.074 * v.slot_height(0.074, P), rel=1e-9)
    assert A["basket band gross"] * 1e4 == pytest.approx(2 * math.pi * 7.4 * 1.15, rel=1e-9)  # 148 mm, band -22.5..-34 (lead 9.2)
    assert A["basket band open"] == pytest.approx(0.40 * A["basket band gross"])
    # review fix: frame r 70 to the flame-trap sleeve (basket r 74 - 0.35 mm wall - 0.72 mm sleeve) = 2.93 mm clear
    assert v.down_gap_wall(P) == pytest.approx(0.00365) and v.down_gap_clear(P) == pytest.approx(0.00293)
    assert A["down-gap"] == pytest.approx(math.pi * (0.07293 ** 2 - 0.070 ** 2))
    assert A["down-gap"] * 1e4 == pytest.approx(13.16, abs=0.01)                             # D3 script: 13.16 cm2
    assert A["clean plenum at chimney"] == pytest.approx(2 * math.pi * 0.0335 * (-0.0155 + 0.021))  # honeycomb face z -15.5 to pack top z -21
    assert A["exhaust reveal net"] * 1e4 == pytest.approx(2 * math.pi * 6.15 * 0.5 * 0.9, rel=1e-9)
    Ar = v.areas(PR)
    assert Ar["slot exit"] * 1e4 == pytest.approx(2 * math.pi * 7.2 * 0.45, rel=1e-9)
    assert Ar["basket band gross"] * 1e4 == pytest.approx(2 * math.pi * 7.25 * 1.5, rel=1e-9)  # 15 mm band, lead 8.3
    assert v.slot_height(0.042, PR) == pytest.approx(0.0065) and v.slot_height(0.072, PR) == pytest.approx(0.0045)
    assert v.slot_height(0.057, PR) == pytest.approx(0.0055)


def test_slot_geometry_lead_9_2(P):
    """Roof = hub sleeve end z -7.0, nut line to z -9.0 at r 56 and on to the lip at r 65.7, then the
    glass; floor = cap cone (42, -13.5) -> (74, -17.5)."""
    assert v.slot_height(0.042, P) == pytest.approx(0.0065, abs=1e-9)
    assert v.slot_floor_z(0.074, P) == pytest.approx(-0.0175)
    assert v.slot_height(0.074, P) == pytest.approx(v.glass_z_under(0.074, P) + 0.0175, abs=1e-12)
    assert 0.0035 < v.slot_height(0.074, P) < 0.0042                                     # lead: "about 4 mm"
    assert v.slot_roof_z(0.056, P) == pytest.approx(-0.009)
    assert v.slot_roof_z(0.070, P) == pytest.approx(v.glass_z_under(0.070, P))
    h = v.slot_height(np.linspace(0.0458, 0.074, 40), P)
    assert np.all(h > 0.0035) and np.all(h < 0.0070)


def test_flat_pack_matches_lead_9_2(P):
    pk = v.flat_pack(P)
    A_face = 0.25 * math.pi * 0.132 ** 2
    s = math.hypot(0.010, 0.00125)
    assert pk["A_face_m2"] == pytest.approx(A_face)
    assert pk["A_gross_m2"] == pytest.approx(A_face * 2 * s / 0.0025)
    assert pk["A_net_m2"] == pytest.approx(0.10, abs=0.002)                              # lead: "about 0.10 m2"
    assert pk["w_open_m"] == pytest.approx(0.0025 - 0.0011) and pk["feasible"]


def test_pleat_pack_matches_lead_8_3(PR):
    pk = v.pleat_pack(PR)
    ro, ri, n = 0.070, 0.031, 77
    s = math.sqrt(ro ** 2 + ri ** 2 - 2 * ro * ri * math.cos(math.pi / n))
    assert pk["flank_m"] == pytest.approx(s) and pk["depth_m"] == pytest.approx(0.039)
    assert pk["A_gross_m2"] == pytest.approx(2 * n * s * 0.018)
    assert pk["A_gross_m2"] == pytest.approx(0.108, abs=5e-4)                               # lead: "about 0.108 m2"
    assert pk["A_net_m2"] == pytest.approx(0.95 * pk["A_gross_m2"])
    assert pk["w_od_m"] == pytest.approx(math.pi * 0.140 / 77 - 0.0011)
    assert pk["w_id_m"] == pytest.approx(math.pi * 0.062 / 77 - 0.0011)


def test_honeycomb_by_hand(P):
    hc = v.honeycomb_channel(P)
    pitch = 0.0254 / math.sqrt(200.0)
    assert hc["pitch_m"] == pytest.approx(pitch) and hc["OFA"] == pytest.approx(((pitch - 0.0003) / pitch) ** 2)
    assert hc["OFA"] == pytest.approx(0.69, abs=0.01)                                      # spec 3.3: 69 %
    assert hc["mass_g"] == pytest.approx(26.0, abs=1.0)                                    # spec 5.2: 26 g


def test_dome_volume_10in_by_hand(P):
    d = v.dome_volume_L(P, 0)
    v_pan = math.pi * 0.045 / 3 * (0.128 ** 2 + 0.128 * 0.100 + 0.100 ** 2) * 1e3
    assert d["V_pan_L"] == pytest.approx(v_pan, rel=1e-9)
    assert 1.2 < d["V_above_rim_L"] < 2.2 and 3.0 < d["V_L"] < 4.0
    # larger pans seat lower (D3 R20, CAD v3): the 12 in plane at z -73.4, as in the final CFD (dome 5.0 L there)
    assert v.dome_volume_L(P, 2)["V_L"] == pytest.approx(5.0, abs=0.3)
    vols = [v.dome_volume_L(P, i)["V_L"] for i in range(4)]
    assert np.all(np.diff(vols) > 0) and 4.5 < vols[-1] < 6.5                               # lead 8.7 "about 5 litres"


# ------------------------------------------------------------------ make-up path
def test_tapered_slot_friction_reduces_to_constant_height(P, PR):
    rho, mu = m.rho_air(25.0), m.mu_air(25.0)
    Q = 2.0e-3
    for h in (0.0045, 0.0065):
        pc = v.load_v2(variant=v.D3, overrides={"makeup": {"slot": {"profile": "linear", "r_out_m": 0.072, "h_in_m": h, "h_out_m": h}}})
        ref = m.radial_slot_friction(Q, h, 0.042, 0.072, rho, mu)
        assert v.tapered_slot_friction(Q, pc, rho, mu, n=2000) == pytest.approx(ref, rel=2e-3)
    lo = m.radial_slot_friction(Q, 0.0065, 0.042, 0.072, rho, mu)
    hi = m.radial_slot_friction(Q, 0.0045, 0.042, 0.072, rho, mu)
    assert lo < v.tapered_slot_friction(Q, PR, rho, mu) < hi
    # geometric profile: between the constant-height bounds of its own extremes
    lo2 = m.radial_slot_friction(Q, 0.0070, 0.042, 0.074, rho, mu)
    hi2 = m.radial_slot_friction(Q, 0.0037, 0.042, 0.074, rho, mu)
    assert lo2 < v.tapered_slot_friction(Q, P, rho, mu) < hi2


def test_makeup_parts_hand_calc_and_scaling(P, PR):
    parts, skirt, vel = v.makeup_parts(3.0e-3, P)
    rho = m.rho_ambient(P["ambient"])
    A = v.areas(P)
    assert parts["inlet gap"] == pytest.approx(0.5 * 0.5 * rho * (3e-3 / A["inlet gap"]) ** 2)
    assert skirt == 0.0                                                                   # lead 9.2 baseline: no skirt
    assert v.makeup_parts(3.0e-3, PR)[1] == pytest.approx(1.5) and v.makeup_parts(0.25e-3, PR)[1] == pytest.approx(0.75)
    assert vel["slot_exit"] == pytest.approx(3e-3 / A["slot exit"])
    p2, _, _ = v.makeup_parts(6.0e-3, P)
    # dynamic-head dominated: close to Q^2 (friction terms make it slightly less)
    r = sum(p2.values()) / sum(parts.values())
    assert 3.6 < r <= 4.0
    pn = v.load_v2(variant=v.D3, overrides={"makeup": {"check_skirt": {"fitted": True}}})
    assert v.makeup_parts(3.0e-3, pn)[1] == pytest.approx(1.5)


def test_makeup_calibration_against_reviewed_cfd(P):
    cal = v.makeup_calibration(P)
    cfd = v.load_cfd(P)["cases"]
    for r in cal["rows"]:
        assert r["C_central"] == pytest.approx(-cfd[r["case"]]["p_dome_volavg_Pa"] / r["ksum_sharp_Pa"])
        assert r["C_high"] > r["C_central"] > 1.0
    assert cal["C_spread"] < 0.1                      # the same rule set holds at 3, 5 and 7.5 L/s
    assert 1.2 < cal["C"] < 1.45 and cal["C_low"] == 1.0
    # hand calculation of the CFD-geometry K-sum at T_Q5 (3.485 L/s through the air-wash)
    Q = cfd["T_Q5"]["Q_aw_Ls"] * 1e-3
    rho, mu = m.rho_air(25.0), m.mu_air(25.0)
    q = lambda V: 0.5 * rho * V * V
    V_an = Q / (math.pi * (0.052 ** 2 - 0.045 ** 2))
    f = max(96.0 / (rho * V_an * 0.014 / mu), 0.316 * (rho * V_an * 0.014 / mu) ** -0.25)
    hand = (f * 0.010 / 0.014 * q(V_an) + 1.2 * q(Q / (2 * math.pi * 0.052 * 0.004))
            + m.radial_slot_friction(Q, 0.004, 0.052, 0.064, rho, mu) + q(Q / (2 * math.pi * 0.064 * 0.004)))
    assert v.cfd_airwash_ksum(Q, P, 1.2) == pytest.approx(hand, rel=1e-12)


def test_inlet_split_mass_balance_and_limits(P):
    C = v.makeup_calibration(P)["C"]
    for Q in (0.5e-3, 3e-3, 6e-3):
        sp = v.inlet_split(Q, P, C, v.rim_conductance(P))
        assert sp["Q_makeup"] + sp["Q_rim"] == pytest.approx(Q, rel=1e-12)
        assert sp["Q_rim"] == pytest.approx(v.rim_conductance(P) * sp["dp_dome"], rel=1e-9)
        parts, skirt, _ = v.makeup_parts(sp["Q_makeup"], P)
        assert C * sum(parts.values()) + skirt == pytest.approx(sp["dp_dome"], rel=1e-8)
    sealed = v.inlet_split(4e-3, P, C, 0.0)
    leaky = v.inlet_split(4e-3, P, C, v.rim_conductance(P, "high"))
    central = v.inlet_split(4e-3, P, C, v.rim_conductance(P))
    assert sealed["Q_rim"] == 0.0 and sealed["dp_dome"] > central["dp_dome"] > leaky["dp_dome"] > 0
    assert v.rim_conductance(P) == pytest.approx(0.10e-3 / 10.0)
    assert v.inlet_split(0.0, P, C, 1e-5)["dp_dome"] == 0.0


# ------------------------------------------------------------------ heat and moisture
def test_heat_fit_reproduces_reviewed_cfd(P):
    fit = v.heat_fit(P, source="reviewed")
    cfd = v.load_cfd(P)["cases"]
    for n in ("T_Q3", "T_Q5", "T_Q7p5"):
        Q = cfd[n]["Q_out_Ls"]
        assert v.heat_W(Q, fit) == pytest.approx(cfd[n]["H_net_out_W"], rel=0.01)
        st = v.gas_state(Q * 1e-3, P, fit, "dry")
        assert st["T_gas_C"] == pytest.approx(cfd[n]["T_cart_massavg_C"], abs=0.3)     # CFD-basis temperature
        # dew point: the CFD post-processing adds the water to the outlet mass fraction; within 1.5 K
        assert v.gas_state(Q * 1e-3, P, fit, "cooking")["T_dew_C"] == pytest.approx(cfd[n]["dewpoint_exhaust_C"], abs=1.5)
    assert 0.55 < fit["b"] < 0.7 and fit["max_rel_resid"] < 0.01
    assert fit["k_sealed"] == pytest.approx(cfd["T_Q5_gap0p25"]["H_net_out_W"] / cfd["T_Q5"]["H_net_out_W"])
    assert v.heat_W(5.0, fit, T_floor_C=260.0) == pytest.approx(cfd["T_Q5_pan260"]["H_net_out_W"], rel=0.01)
    assert v.heat_W(5.0, fit, T_floor_C=180.0) == pytest.approx(cfd["T_Q5_pan180"]["H_net_out_W"], rel=0.01)


def test_gas_state_energy_and_mass_balance(P):
    fit = v.heat_fit(P, source="reviewed")
    st = v.gas_state(4e-3, P, fit, "cooking")
    assert abs(st["energy_resid_W"]) < 1e-9
    assert st["m_total"] == pytest.approx(m.rho_ambient(P["ambient"]) * 4e-3 + 0.3e-3)     # spec flow convention
    assert st["Q_gas"] == pytest.approx(st["m_total"] / st["rho_gas"])
    # steam entering at 100 C into gas below 100 C warms it; the dew point does not depend on the heat
    dry = v.gas_state(4e-3, P, fit, "dry")
    assert 1.5 < st["T_gas_C"] - dry["T_gas_C"] < 4.5
    cold = v.gas_state(4e-3, P, fit, "cold")
    assert cold["T_gas_C"] == 25.0 and cold["heat_W"] == 0.0 and cold["evap_kgs"] == 0.0
    w_hand = (st["m_air"] - st["m_da"] + 0.3e-3) / st["m_da"]
    assert st["w"] == pytest.approx(w_hand)
    assert v.gas_state(4e-3, P, fit, "fixed", T_fixed_C=90.0)["T_dew_C"] == pytest.approx(st["T_dew_C"], abs=1e-9)
    # extrapolation flag outside the fitted 3-7.5 L/s
    assert v.gas_state(2e-3, P, fit)["extrapolated"] and not v.gas_state(4e-3, P, fit)["extrapolated"]


def test_moisture_trends_and_plain_lid(P):
    fit = v.heat_fit(P, source="reviewed")
    d = [v.gas_state(4e-3, P, fit, evap_gps=e)["T_dew_C"] for e in (0.1, 0.3, 0.5)]
    assert d[0] < d[1] < d[2]
    assert v.gas_state(6e-3, P, fit)["T_dew_C"] < v.gas_state(3e-3, P, fit)["T_dew_C"]
    pl = v.plain_lid_moisture(0.3, 0.05, P)
    assert pl["T_dew_C"] > 95.0
    assert v.plain_lid_moisture(0.3, 0.3, P)["T_dew_C"] < pl["T_dew_C"]
    # 0.3 g/s of steam at 100 C, 1 atm is about 0.51 L/s
    assert pl["steam_volume_Lps"] == pytest.approx(0.3e-3 * m.R_WV * 373.15 / 101325.0 * 1e3, rel=1e-9)
    # PanHalo at Medium keeps the dew point some 40 K below the plain lid's
    assert pl["T_dew_C"] - v.gas_state(4e-3, P, fit)["T_dew_C"] > 40.0


def test_short_circuit_dew_point(P):
    fit = v.heat_fit(P, source="reviewed")
    base = v.dome_moisture_short_circuit(4e-3, 0.0, P)
    # zero short-circuit = the well-mixed state (same water/air ratio)
    assert base["T_dew_C"] == pytest.approx(v.gas_state(4e-3, P, fit)["T_dew_C"], abs=1e-6)
    assert base["Q_flush_Lps"] == pytest.approx(4.0, rel=1e-9)
    d = [v.dome_moisture_short_circuit(4e-3, f, P)["T_dew_C"] for f in (0.0, 0.3, 0.6, 0.8)]
    assert np.all(np.diff(d) > 0)
    full = v.dome_moisture_short_circuit(4e-3, 1.0, P)
    assert full["Q_flush_Lps"] == pytest.approx(v.inlet_split(4e-3, P, v.makeup_calibration(P)["C"], v.rim_conductance(P))["Q_rim"] * 1e3)


# ------------------------------------------------------------------ pleats and system
def test_pleat_factor_clean_loaded_and_grid(P, PR):
    f1 = v.pleat_channel_factor(PR)
    f2 = v.pleat_channel_factor(PR, 2.0)
    assert f1 == pytest.approx(1.3966, abs=2e-3)               # D2 App. B: 1.397 (radial pack)
    assert 1.0 < f2 < f1
    assert v.pleat_channel_factor(PR, n=320) == pytest.approx(f1, rel=1e-3)
    g1, g2 = v.pleat_channel_factor(P), v.pleat_channel_factor(P, 2.0)
    assert 1.0 < g2 < g1 < 1.15                                 # 10 mm deep flat pleats: short channels
    assert v.pleat_channel_factor(P, n=320) == pytest.approx(g1, rel=1e-3)


def test_flat_cartridge_elements_by_hand(S):
    p = S["clean"].p
    bd = S["clean"].breakdown(4e-3)
    st, A, c = bd["state"], S["clean"].A, p["cartridge"]
    rho, Q = st["rho_gas"], st["Q_gas"]
    q = lambda V: 0.5 * rho * V * V
    f_gap = (-0.0225 + 0.031) / 0.0115
    fr = bd["info"]["cartridge_friction_Pa"]
    hand = 2.2 * q(f_gap * Q / A["down-gap"]) + 0.5 * q(Q / A["dirty plenum entry"])
    assert bd["dp"]["down-gap + U-turn into the dirty plenum"] == pytest.approx(hand + fr["gap"] + fr["dirty"])
    hand2 = 1.0 * q((1 - (0.0335 / 0.066) ** 2) * Q / A["clean plenum at chimney"])
    assert bd["dp"]["clean core / plenum + turn into the chimney"] == pytest.approx(hand2 + fr["clean"])
    # laminar down-gap friction by hand: 4 mu Q L / (W g^3), flow entering uniformly along L
    g, L = 0.00293, -0.0225 + 0.031
    W = 2 * math.pi * (0.070 + 0.5 * g)
    assert fr["gap"] == pytest.approx(4 * st["mu_gas"] * f_gap * Q * L / (W * g ** 3), rel=1e-9)
    assert 0.5 < fr["gap"] + fr["dirty"] + fr["clean"] < 3.0                              # about 1.3 Pa at Medium
    # without the distributed friction the element is the K-sum alone
    p0 = v.load_v2(variant=v.D3, overrides={"cartridge": {"distributed_friction": False}})
    b0 = v.SystemV2Final(p0).breakdown(4e-3)
    assert b0["dp"]["down-gap + U-turn into the dirty plenum"] == pytest.approx(hand, rel=1e-9)
    assert bd["dp"]["check-skirt"] == 0.0
    # the radial variant has no U-turn element and keeps the skirt
    br = v.SystemV2Final(v.load_v2(variant="radial_8_3")).breakdown(4e-3)
    assert br["dp"]["down-gap + U-turn into the dirty plenum"] == 0.0 and br["dp"]["check-skirt"] == pytest.approx(1.5)


def test_system_breakdown_consistency(S):
    for key in ("clean", "loaded", "cold"):
        bd = S[key].breakdown(4e-3)
        assert list(bd["dp"]) == v.ELEMENTS
        assert sum(bd["dp"].values()) == pytest.approx(bd["total"])
        assert sum(bd["dp"][k] for k in v.MAKEUP_ELEMENTS) == pytest.approx(bd["info"]["dome_dp_Pa"])
        assert bd["info"]["dome_dp_Pa"] == pytest.approx(bd["state"]["split"]["dp_dome"], rel=1e-9)
    c, l, cold = (S[k].breakdown(4e-3) for k in ("clean", "loaded", "cold"))
    assert l["dp"]["pleat media"] == pytest.approx(2.0 * c["dp"]["pleat media"])
    assert l["total"] > c["total"] > cold["total"]
    assert l["info"]["dome_dp_Pa"] == pytest.approx(c["info"]["dome_dp_Pa"])         # cartridge load does not touch the make-up path
    y = [S["clean"].dp_total(q * 1e-3) for q in np.arange(0.5, 9.0, 0.5)]
    assert np.all(np.diff(y) > 0) and S["clean"].dp_total(0.0) == 0.0
    # media velocity and carbon contact time by hand
    st = c["state"]
    assert c["info"]["media_velocity"] == pytest.approx(st["Q_gas"] / v.cartridge_geometry(S["clean"].p)["A_net_m2"])
    assert 0.40 < c["info"]["carbon"]["eta"] < 0.55          # spec 5.2: 48 % at Medium


def test_stack_head_small_against_dome_suction(S):
    bd = S["clean"].breakdown(3e-3)
    assert 0.05 < bd["info"]["stack_head_Pa"] < 0.3
    assert bd["info"]["dome_dp_at_rim_Pa"] > 10 * bd["info"]["stack_head_Pa"]


# ------------------------------------------------------------------ fans
def test_new_fan_entries_match_p01_datasheets():
    s150 = m.Fan("samesky_cbm7530bf_150")
    assert s150.Q_free == pytest.approx(17.82 * CFM, rel=1e-3) and s150.dP_shutoff == pytest.approx(1.03 * INWG, rel=1e-3)
    assert s150.N_rated == 5000 and s150.noise_rated == 53.5 and s150.P_rated == pytest.approx(0.68 * 12)
    lo = m.Fan("delta_bfb1012l")
    assert lo.Q_free == pytest.approx(19.07 * CFM, rel=1e-3) and lo.dP_shutoff == pytest.approx(12.70 * MMWG, rel=1e-3)
    assert lo.N_rated == 2700 and lo.noise_rated == 45.0 and lo.P_rated == pytest.approx(0.32 * 12)
    mm = m.Fan("delta_bfb1012m")
    assert mm.Q_free == pytest.approx(22.60 * CFM, rel=1e-3) and mm.dP_shutoff == pytest.approx(19.0 * MMWG, rel=1e-3)
    assert mm.N_rated == 3200 and mm.noise_rated == 49.0 and mm.P_rated == pytest.approx(0.57 * 12)


def test_custom_wheel_is_the_k04_target_scaled_to_80mm():
    a, b = m.Fan("custom_bc80_v2"), m.Fan("custom_bc80_target")
    Dr = 80.0 / 82.0
    assert a.N_rated == b.N_rated
    assert np.allclose(a.Q, b.Q * Dr ** 3, rtol=1e-4) and np.allclose(a.dP, b.dP * Dr ** 2, rtol=1e-4)
    assert a.noise_rated == pytest.approx(46.5 + 70 * math.log10(Dr), abs=0.01)
    assert a.max_s * a.N_rated == pytest.approx(7400.0, abs=1.0)                       # D2 RFQ point 3
    # not a candidate for the older configurations' auto-selection
    for preset in (None, "variant_B"):
        p = m.load_params(preset=preset)
        assert m.select_fan(p, m.System(p))[0] != "custom_bc80_v2"


def test_duty_points_consistent_and_reported_honestly(P, S):
    F = v.fan("custom_bc80_v2")
    r = v.duty_point(F, S["clean"], 4.0, P)
    st = S["clean"].state(4e-3)
    assert r["reached"] and r["Q_Lps"] == pytest.approx(4.0, rel=1e-6)
    assert F.dp(st["Q_gas"], r["rpm"] / F.N_rated, st["rho_gas"]) == pytest.approx(r["dp_Pa"], rel=1e-6)
    assert r["P_fan_W"] == pytest.approx(r["Q_hot_Lps"] * 1e-3 * r["dp_Pa"] / 0.24 + 0.10)
    assert r["P_fan_low_W"] < r["P_fan_W"] < r["P_fan_high_W"]
    back = v.speed_point(F, S["clean"], r["rpm"], P)
    assert back["Q_Lps"] == pytest.approx(4.0, rel=1e-4)
    # a duty beyond the fan's maximum speed returns the maximum-speed point, flagged
    lo = v.duty_point(v.fan("delta_bfb1012l"), S["clean"], 6.0, P)
    assert not lo["reached"] and lo["Q_Lps"] < 6.0 and lo["rpm"] == pytest.approx(2700.0)
    assert lo["rpm_needed"] > 2700.0
    # constant-flow control: the loaded filter needs more speed than the clean one
    assert v.duty_point(F, S["loaded"], 4.0, P)["rpm"] > r["rpm"]


def test_noise_band_rules_no_installation_credit():
    F = v.fan("delta_bfb1012vh")
    n = v.noise_estimate(F, 0.6, 5e-3, 110.0, False)
    assert n["nominal"] == pytest.approx(F.noise_rated + 50 * math.log10(0.6))
    duty = 1 + 10 * math.log10(5.0) + 20 * math.log10(110.0)
    assert n["duty_law"] == pytest.approx(duty)
    tl, th = v.NOISE_TOL["catalog"]
    assert n["low"] == pytest.approx(min(F.noise_rated + 60 * math.log10(0.6), duty) - tl)
    assert n["high"] == pytest.approx(max(F.noise_rated + 40 * math.log10(0.6), duty) + th)
    assert n["low"] < n["nominal"] < n["high"]
    st = v.noise_estimate(F, 0.6, 5e-3, 110.0, True)
    assert st["nominal"] - n["nominal"] == pytest.approx(5.0) and st["high"] - n["high"] == pytest.approx(8.0)
    # backward-curved wheel: duty law minus 3 dB; target tolerance +/-4 dB
    c = v.noise_estimate(v.fan("custom_bc80_v2"), 1.0, 5e-3, 110.0, False)
    assert c["duty_law"] == pytest.approx(duty - 3.0) and c["tol"] == (4.0, 4.0)
    # no installation credit: the low edge is never further than the tolerance below the lowest method
    assert c["low"] >= min(c["fan_law"], c["duty_law"]) - 4.0 - 1e-9


def test_power_chain_and_battery_by_hand(P):
    ch = v.custom_fan_power_chain(5.0e-3, 108.0, P)
    assert ch["P_air_W"] == pytest.approx(0.54)
    assert ch["P_driver_in_W"] == pytest.approx(0.54 / 0.24 + 0.10)            # 24 % wire-to-air incl. the driver
    assert ch["P_cell_W"] == pytest.approx((0.54 / 0.24 + 0.10 + 0.12) / 0.90)
    F = v.fan("custom_bc80_v2")
    b = v.battery(2.4, F, P)
    assert b["E_usable_Wh"] == pytest.approx(3.6 * 3.0 * 0.80)
    P_cell = (2.4 + 0.12) / 0.90
    I = P_cell / 3.6
    assert b["runtime_h"] == pytest.approx(8.64 / (P_cell + I * I * 0.03))
    assert b["cooks"] == pytest.approx(60 * b["runtime_h"] / 15.0)
    assert v.battery(2.4, F, P, eol=True)["runtime_h"] == pytest.approx(0.8 * b["runtime_h"])
    bc = v.battery(4.0, v.fan("delta_bfb1012vh"), P)
    assert bc["P_cell_W"] == pytest.approx(4.0 / 0.88 + 0.12 / 0.90)


# ------------------------------------------------------------------ V1
def test_v1_path_diagnosis(P):
    d = v.v1_diagnosis(P)
    assert d["hole_area_cm2"] == pytest.approx(4.52, abs=0.01)                   # "about 4.5 cm2"
    c = {r["case"]: r for r in d["cases"]}
    for k in ("central", "dense_pad"):
        assert c[k]["stalled"] and c[k]["pct_shutoff"] > 75.0
        assert c[k]["need_3Lps_Pa"] > d["shutoff_Pa"]                           # the sealed V1 path cannot pass 3 L/s
    assert c["dense_pad"]["Q_Lps"] < c["central"]["Q_Lps"] < c["leaky_rim"]["Q_Lps"]
    bench = d["on_v2"]["cold bench"]
    assert bench["Q_Lps"] > 3.8 and not bench["stalled"]
    assert d["on_v2"]["cooking"]["Q_Lps"] < bench["Q_Lps"]
    # the operating point lies on the fan curve
    sv = v.v1_system(P, "central")
    op = m.operating_point(m.Fan("v1_blower"), sv)
    rho = op["breakdown"]["state"]["rho_gas"]
    assert m.Fan("v1_blower").dp(op["Q_gas"], 1.0, rho) == pytest.approx(op["dp"], rel=1e-5)


# ------------------------------------------------------------------ reconciliation
def test_spec_rerun_reproduces_d2_document():
    import spec_reconcile as rc
    S2 = rc.spec_d2_rerun()
    for spd, Q in (("Low", 3.0), ("Medium", 4.0), ("High", 6.0)):
        b = S2.budget(Q)
        assert b["total"] == pytest.approx(rc.D2_DOC["total_Pa"][spd], abs=0.06)
        assert b["dome"] == pytest.approx(rc.D2_DOC["dome_Pa"][spd], abs=0.06)
        md = S2.mode(Q, spd)
        assert md["P_el"] == pytest.approx(rc.D2_DOC["P_fan_W"][spd], abs=0.006)
        assert md["L_bc"] == pytest.approx(rc.D2_DOC["dBA_duty_BC"][spd], abs=0.06)
        assert md["rpm"] == pytest.approx(rc.D2_DOC["rpm"][spd], abs=25)
    assert S2.pf == pytest.approx(1.397, abs=1e-3)


def test_reconciliation_flags():
    import spec_reconcile as rc
    rows, _ = rc.compare()                    # on the radial_8_3 variant, which is what the spec scripts model
    els = [e[0] for e in rc.ELEMENT_MAP] + ["total, clean", "total, cold bench", "fan speed", "fan electrical power",
                                           "noise, duty law BC", "noise, fan law", "dew point", "media velocity"]
    for r in rows:
        if r["quantity"] in els:
            assert abs(r["rel_diff"]) < 0.05, r
    flagged = {r["quantity"] for r in rows if r["over_10pct"]}
    assert flagged <= {"pleat channels, media x2", "total, media x2", "continuous runtime",
                       "CBM-7530BF-150 maximum flow (cold bench)", "CBM-7530BF-150 maximum flow (cooking)",
                       "typical cooks per charge (new cell)"}
    assert all(r["right"] and r["why"] for r in rows if r["over_10pct"])


# ------------------------------------------------------------------ export
def test_page_export_schema_complete(REPORT):
    R, page = REPORT
    assert {"schema", "meta", "headline", "series"} <= set(page)
    ids = [s["id"] for s in page["series"]]
    assert len(ids) == len(set(ids)) and set(page["schema"]["series"]) == set(ids)
    allowed = set(page["schema"]["basis"])
    assert allowed == {"calc", "cfd", "datasheet", "estimate"}
    for s in page["series"]:
        assert s["basis"] in allowed and s["kind"] in page["schema"]["kinds"]
        if s["kind"] == "table":
            assert s["columns"] and all("unit" in c for c in s["columns"])
            keys = {c["key"] for c in s["columns"]}
            for row in s["data"]:                                  # review fix: rows carry exactly the declared keys
                assert set(row) == keys, (s["id"], set(row) ^ keys)
        else:
            assert s["x"]["unit"] and s["y"]["unit"]
            for row in s["data"]:
                assert all(isinstance(x, (int, float)) and math.isfinite(x) for x in row[:2])
        if s["kind"] == "xy_band":
            for q, nom, lo, hi in s["data"]:
                assert lo <= nom <= hi
    json.dumps(page, allow_nan=False)
    groups = {s["group"] for s in page["series"]}
    assert {"system_curves", "fan_curves", "operating_points", "dp_breakdown", "noise_vs_flow", "exhaust_temperature",
            "humidity", "runtime", "v1_vs_v2"} <= groups
    sysc = {s["id"]: s for s in page["series"] if s["group"] == "system_curves"}
    assert {"sys_v2_clean", "sys_v2_loaded", "sys_v1_path"} <= set(sysc)
    noise = [s for s in page["series"] if s["group"] == "noise_vs_flow"]
    assert {s["fan"] for s in noise} == set(R["p"]["fans_compare"])
    v1v2 = next(s for s in page["series"] if s["id"] == "v1_vs_v2")
    items = " ".join(r["item"].lower() for r in v1v2["data"])
    for word in ("size", "mass", "flow", "pressure", "noise", "power", "filter area"):
        assert word in items


def test_report_checks_are_tight(REPORT):
    R, _ = REPORT
    ck = R["checks"]
    assert ck["split_mass_residual_rel"] < 1e-12 and ck["energy_residual_W"] < 1e-9
    assert ck["fan_system_residual_Pa"] < 1e-3
    g = list(ck["pleat_factor_grid"].values())
    assert abs(g[-1] - g[-2]) < 1e-3
    t = list(ck["taper_friction_grid"].values())
    assert abs(t[-1] - t[-2]) / t[-1] < 1e-3


def test_final_cfd_file_is_used_when_present(tmp_path, P):
    """heat_fit switches to the final-geometry CFD when a results file with three closed-balance
    230 C runs exists (same metric keys as analysis/cfd/results.json)."""
    cases = {}
    for i, (Q, H) in enumerate(((3.0, 170.0), (4.0, 200.0), (6.0, 250.0))):
        cases["F%d" % i] = {"Q_out_Ls": Q, "H_net_out_W": H, "T_cart_massavg_C": 70.0, "p_dome_volavg_Pa": -10.0,
                            "energy_imbalance_pct": 0.05, "params": {"T_floor": 230.0}}
    f = tmp_path / "final_results.json"
    f.write_text(json.dumps({"cases": cases}))
    p2 = v.load_v2(variant=v.D3, overrides={"heat_pickup": {"cfd_final_results": str(f)}})
    fit = v.heat_fit(p2)
    assert fit["source"].startswith("final-geometry CFD")
    assert v.heat_W(4.0, fit) == pytest.approx(200.0, rel=0.02)
    # an unconverged final run is not used: two runs left -> level from them, exponent from the reviewed fit
    cases["F1"]["energy_imbalance_pct"] = 5.0
    f.write_text(json.dumps({"cases": cases}))
    fit2 = v.heat_fit(v.load_v2(variant=v.D3, overrides={"heat_pickup": {"cfd_final_results": str(f)}}))
    assert "for the level" in fit2["source"] and fit2["b"] == pytest.approx(fit2["b_reviewed"])
    for k in cases:
        cases[k]["energy_imbalance_pct"] = 5.0
    f.write_text(json.dumps({"cases": cases}))
    assert v.heat_fit(v.load_v2(variant=v.D3, overrides={"heat_pickup": {"cfd_final_results": str(f)}}))["source"].startswith("reviewed CFD")


def test_final_cfd_nested_schema(tmp_path):
    """The schema written by analysis/cfd/final_report.py: every number is {"value": x, "unit": u}."""
    V = lambda x, u="": {"value": x, "unit": u}
    rec = {"label": "Medium", "operating_point": {"Q_exhaust": V(4.0), "pan_floor": V(230.0), "rim": "fixed"},
           "heat": {"picked_up_by_air": V(230.0)}, "temperature": {"exhaust_massavg": V(72.0)},
           "pressure": {"dome_mean_gauge": V(-12.0)}, "numerics": {"energy_imbalance": V(0.03)}}
    lip = json.loads(json.dumps(rec))
    lip["heat"]["picked_up_by_air"] = V(400.0)
    f = tmp_path / "final_results.json"
    f.write_text(json.dumps({"cases": {"final_Q4": rec, "final_Q4_lip": lip}}))
    p2 = v.load_v2(variant=v.D3, overrides={"heat_pickup": {"cfd_final_results": str(f)}})
    pts = v._final_cfd_points(v.load_cfd(p2))
    assert {x["case"] for x in pts} == {"final_Q4", "final_Q4_lip"}
    fit = v.heat_fit(p2)
    assert fit["cases"] == ["final_Q4"]                       # fix-study variants are not used for the level
    assert v.heat_W(4.0, fit) == pytest.approx(230.0, rel=1e-9)


def test_heat_basis_design_intent_vs_as_drawn(tmp_path, P):
    """SystemV2Final budgets stay on the reviewed (design-intent) heat pickup; 'auto' follows the final CFD file."""
    V = lambda x: {"value": x, "unit": ""}
    rec = {"operating_point": {"Q_exhaust": V(4.0), "pan_floor": V(230.0), "rim": "fixed"},
           "heat": {"picked_up_by_air": V(40.0)}, "numerics": {"energy_imbalance": V(0.05)}}
    f = tmp_path / "final_results.json"
    f.write_text(json.dumps({"cases": {"final_Q4": rec}}))
    p2 = v.load_v2(variant=v.D3, overrides={"heat_pickup": {"cfd_final_results": str(f)}})
    s_design = v.SystemV2Final(p2)
    s_drawn = v.SystemV2Final(p2, heat_source="auto")
    assert s_design.fit["source"].startswith("reviewed")
    assert v.heat_W(4.0, s_drawn.fit) == pytest.approx(40.0, rel=1e-9)
    assert s_drawn.state(4e-3)["T_gas_C"] < s_design.state(4e-3)["T_gas_C"] - 20.0
    # the vapour content of the mixture does not depend on the heat basis; the cool as-drawn exhaust then condenses
    # down to saturation (review fix: no RH above 100 %), the warm design-intent exhaust does not
    sd, sw = s_design.state(4e-3), s_drawn.state(4e-3)
    assert sw["T_dew_mix_C"] == pytest.approx(sd["T_dew_mix_C"], abs=1e-9) == pytest.approx(sd["T_dew_C"], abs=1e-9)
    assert sw["condensate_kgs"] > 0 and sw["RH"] == pytest.approx(1.0, abs=1e-6) and sd["condensate_kgs"] == 0.0


# ------------------------------------------------------------------ review additions (23 Nov)
def test_baseline_reproduces_d3_spec_script(P):
    """The D3 spec sizing script models the same lead 9.2 cartridge from the same data file; after the review fixes
    (down-gap clear of the sleeve, 5.5 mm chimney foot, distributed friction) the two agree to the file's rounding."""
    import spec_reconcile as rc
    rows, meta = rc.compare_d3(P)
    if meta is None:
        pytest.skip("analysis/spec_v2/v3_spec_results.json not present")
    assert len(rows) > 40
    bad = [r for r in rows if r["over_tol"]]
    assert not bad, bad
    tot = {r["speed"]: r for r in rows if r["quantity"] == "total, clean"}
    assert tot["Medium"]["v2_final"] == pytest.approx(tot["Medium"]["d3"], abs=0.06)


def test_supersaturated_exhaust_condenses_with_latent_heat(P):
    """A cool, short-circuited exhaust cannot carry 0.3 g/s as vapour: the state is taken to saturation and the latent
    heat goes into the gas (energy balance closed), never RH > 100 %."""
    fit = v.heat_fit(P, source="reviewed")
    weak = dict(fit, a=fit["a"] * 0.15)                  # about the as-drawn heat level of the final CFD
    st = v.gas_state(4e-3, P, weak, "cooking")
    assert st["condensate_kgs"] > 0 and st["RH"] == pytest.approx(1.0, abs=1e-6)
    assert st["T_dew_C"] == pytest.approx(st["T_gas_C"], abs=1e-3)
    assert abs(st["energy_resid_W"]) < 1e-6
    assert st["m_total"] == pytest.approx(st["m_air"] + st["evap_kgs"] - st["condensate_kgs"])
    # without condensation the gas would be colder: the latent heat warms it
    m_da, m_va = st["m_da"], st["m_air"] - st["m_da"]
    C = m_da * m.cp_air(0.5 * (25.0 + 40.0)) + m_va * m.CP_WV
    T_dry = (st["heat_W"] + C * 25.0 + 0.3e-3 * m.CP_WV * 100.0) / (C + 0.3e-3 * m.CP_WV)
    assert st["T_gas_C"] > T_dry + 3.0
    assert st["T_dew_mix_C"] > st["T_gas_C"]
    # the design-intent state never condenses
    d = v.gas_state(4e-3, P, fit, "cooking")
    assert d["condensate_kgs"] == 0.0 and d["RH"] < 0.5


def test_recirculation_vapour_balance(P):
    r0 = v.recirculation_balance(4e-3, 0.0, P)
    assert r0["T_dew_C"] == pytest.approx(v.gas_state(4e-3, P, v.heat_fit(P, source="reviewed"))["T_dew_C"], abs=1e-6)
    assert r0["T_loop_upper_C"] == pytest.approx(r0["T_once_through_C"])
    r = v.recirculation_balance(4e-3, 0.5, P)
    sp = v.inlet_split(4e-3, P, v.makeup_calibration(P)["C"], v.rim_conductance(P))
    assert r["Q_fresh_Lps"] == pytest.approx(1e3 * (0.5 * sp["Q_makeup"] + sp["Q_rim"]))
    w_hand = m.w_ambient(P["ambient"]) + 0.3e-3 / (m.rho_ambient(P["ambient"]) * r["Q_fresh_Lps"] * 1e-3 / (1 + m.w_ambient(P["ambient"])))
    assert r["w"] == pytest.approx(w_hand, rel=1e-9)
    assert r["T_dew_C"] > r0["T_dew_C"] and r["T_loop_upper_C"] > r0["T_loop_upper_C"]
    f_tot = 0.5 * sp["Q_makeup"] / 4e-3
    assert r["T_loop_upper_C"] - 25.0 == pytest.approx((r0["T_once_through_C"] - 25.0) / (1 - f_tot))


def test_final_cfd_exterior_block_read(tmp_path, P):
    V = lambda x, u="": {"value": x, "unit": u}
    f = tmp_path / "final_results.json"
    f.write_text(json.dumps({"cases": {}, "exterior": {"exhaust_drawn_back_into_inlet": V(70.0), "exhaust_fraction_in_makeup_air": V(72.0),
                                                       "makeup_air_temperature": V(40.0)}}))
    ex = v.final_cfd_exterior(v.load_cfd(v.load_v2(variant=v.D3, overrides={"heat_pickup": {"cfd_final_results": str(f)}})))
    assert ex["drawn_back_pct"] == 70.0 and ex["exhaust_frac_in_makeup_pct"] == 72.0 and ex["T_makeup_C"] == 40.0
    f.write_text(json.dumps({"cases": {}}))
    assert v.final_cfd_exterior(v.load_cfd(v.load_v2(variant=v.D3, overrides={"heat_pickup": {"cfd_final_results": str(f)}}))) is None


def test_k_perforated_idelchik_form():
    """Idelchik thick-plate term: phi = 0.25 + 0.535 l^8 / (0.05 + l^8) (review fix of an l^7 typo)."""
    for lb in (0.1, 0.5, 0.8, 1.5):
        phi = 0.25 + 0.535 * lb ** 8 / (0.05 + lb ** 8)
        tau = (2.4 - lb) * 10 ** (-phi)
        f = 0.4
        hand = (0.5 * (1 - f) ** 0.75 + tau * (1 - f) ** 1.375 + (1 - f) ** 2 + 0.02 * lb) / f ** 2
        assert m.K_perforated(f, lb) == pytest.approx(hand, rel=1e-12)
