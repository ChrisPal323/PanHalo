"""Tests of the fixed geometry (docs/V2_lead_decisions.md sections 10 and 12, CAD V4; data/v2_fix.json): areas against
the CAD, the cone and net-media arithmetic by hand, the calibration against the interior fix CFD, the heat pickup
against the coupled and interior runs, the make-up temperature against the exterior study, balances, the speed-cap
rule and the page export (every D3 series id kept).  Run with:  pytest -q tests/test_v2_fix.py   (from analysis/model)"""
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

CAD = os.path.normpath(os.path.join(HERE, "..", "..", "cad", "out_v4", "checks.txt"))


@pytest.fixture(scope="module")
def P():
    return v.load_v2()


@pytest.fixture(scope="module")
def S(P):
    return v.systems(P)


@pytest.fixture(scope="module")
def REPORT():
    import v2_final_report as rep
    R = rep.compute()
    return R, rep.build_page(R)


# ------------------------------------------------------------------- configuration and geometry
def test_baseline_is_the_fix_and_d3_stays_selectable(P):
    assert P["variant"] == "fix_10_12" and v.is_fix(P)
    p3 = v.load_v2(variant="d3_radial_band")
    assert not v.is_fix(p3) and p3["basket"]["band_z_m"] == [-0.034, -0.0225]
    assert v.load_v2(variant="flat_9_2")["variant"] == "d3_radial_band"
    assert set(P["rim_seats"]["z_plane_m"]) == {-0.073}                               # lead 10.2 item 1: one seat plane


def test_areas_match_cad_v4(P):
    """Every area the model computes from the dimensions against cad/out_v4/checks.txt (cm2)."""
    A = {k: x * 1e4 for k, x in v.areas(P).items()}
    cad = {"shadow gap": 18.93, "skirt path (narrowest)": 17.90, "under-deck channel at r_in": 17.15, "annulus net": 13.17,
           "slot inlet": 17.15, "slot at posts net": 21.98, "slot upstream of the lip": 19.08, "nozzle net": 9.25,
           "cone open": 12.67, "mesh face": 28.68, "flange ring plenum entry": 14.61, "dish plenum at the cone foot": 30.01,
           "media gross": 1082.0, "chimney entry": 15.03, "honeycomb face": 34.21, "fan eye": 13.19, "exhaust seam net": 13.48}
    for k, x in cad.items():
        assert A[k] == pytest.approx(x, rel=0.01), k
    # slot heights by hand: roof (sleeve end, nut line, glass underside) minus the straight cap cone (42, -13.5) -> (74, -17.9)
    assert v.slot_height(0.042, P) == pytest.approx(0.0065, abs=1e-6)
    roof58 = -0.007 + (-0.009 + 0.007) / (0.056 - 0.04475) * (0.058 - 0.04475)
    assert v.slot_height(0.058, P) == pytest.approx(roof58 - (-0.0135 - 0.0044 * 16 / 32), abs=1e-9)
    assert v.slot_height(0.058, P) == pytest.approx(0.00634, abs=2e-5) and v.slot_height(0.074, P) == pytest.approx(0.0041, abs=3e-5)
    # nozzle: (2 pi r - 12 ribs x 1 mm) x 2.0 mm = 9.25 cm2 (lead 12.2 item 4)
    nz = P["makeup"]["nozzle"]
    assert (2 * math.pi * nz["r_m"] - nz["ribs"] * nz["rib_w_m"]) * nz["gap_m"] == pytest.approx(nz["A_net_m2"], rel=0.002)
    if os.path.exists(CAD):
        txt = open(CAD, encoding="utf-8").read()
        assert "AREA air-wash nozzle at the lip r 75.5 (2.00 mm, net of 12 ribs)" in txt and "9.25 cm2" in txt


def test_cone_geometry_by_hand(P):
    cg = v.cone_geometry(P)
    L = math.hypot(0.009, 0.007)
    assert cg["slant_m"] == pytest.approx(L) and cg["slant_m"] == pytest.approx(0.0114, abs=1e-5)          # CAD 11.40 mm
    assert cg["angle_deg"] == pytest.approx(math.degrees(math.atan2(7, 9)))                                # 38 deg
    assert cg["A_gross_m2"] == pytest.approx(math.pi * (0.050 + 0.041) * L) and cg["A_gross_m2"] * 1e4 == pytest.approx(32.6, abs=0.05)
    assert cg["A_open_m2"] == pytest.approx(717 * math.pi / 4 * 0.0015 ** 2)                               # 12.67 cm2
    c = 9.0 / (L * 1e3)
    ra, rb = 0.050 - 0.00106 * c, 0.050 - (0.00106 + 0.00875) * c
    assert cg["A_band_m2"] == pytest.approx(math.pi * (ra + rb) * 0.00875)
    assert cg["f_band"] == pytest.approx(cg["A_open_m2"] / cg["A_band_m2"]) and 0.49 < cg["f_band"] < cg["f_field"] <= 0.511
    assert cg["f_field"] == pytest.approx(math.pi / (2 * math.sqrt(3)) * 0.75 ** 2)                       # R1.5 T2.0: 51 %


def test_net_media_by_hand(P):
    pk = v.cartridge_geometry(P)
    R = 0.069
    f_pot = 1 - ((R - 0.0015) / R) ** 2
    f_comb = 0.5 * 2 * 0.0014 * 2 * math.sqrt(R ** 2 - 0.03 ** 2) / (math.pi * R ** 2)
    assert pk["f_potting"] == pytest.approx(f_pot) and pk["f_comb"] == pytest.approx(f_comb)
    assert pk["A_net_m2"] == pytest.approx(0.1082 * (1 - f_pot - f_comb))
    assert pk["A_net_m2"] == pytest.approx(0.1023, abs=2e-4)
    lo, hi = pk["A_net_range_m2"]
    assert lo < pk["A_net_m2"] < hi < pk["A_gross_m2"] < pk["A_sharp_fold_m2"]
    # the fold construction: tends to the sharp-fold flank pair for a thin media, reproduces CAD's 0.1082 m2 within 1 % at 0.40 mm
    assert v.folded_media_length(0.0025, 0.010, 1e-6) == pytest.approx(2 * math.hypot(0.010, 0.00125), rel=2e-3)
    A04 = math.pi * R ** 2 / 0.0025 * v.folded_media_length(0.0025, 0.010, 0.0004)
    assert A04 == pytest.approx(0.1082, rel=0.01)
    assert pk["k_laminate_055"] < 1.0
    assert pk["A_sharp_fold_m2"] == pytest.approx(math.pi * R ** 2 * 2 * math.hypot(0.010, 0.00125) / 0.0025)


def test_basket_underside_and_dome_volume(P):
    assert v.basket_underside_z(0.0, P) == -0.043 and v.basket_underside_z(0.050, P) == pytest.approx(-0.036)
    assert v.basket_underside_z(0.074, P) == pytest.approx(-0.037) and v.basket_underside_z(0.0455, P) == pytest.approx(-0.0395)
    vols = [v.dome_volume_L(P, i)["V_L"] for i in range(4)]
    assert np.all(np.diff(vols) > 0)
    # the interior fix CFD: 4.86 L on its 12 in pan, 50 mm deep, floor r 125 (the model assumes 52 mm, floor r 120)
    assert v.dome_volume_L(P, 2, depth_m=0.050, floor_r_m=0.125)["V_L"] == pytest.approx(4.86, rel=0.04)


# ------------------------------------------------------------------- make-up path and calibration
def test_makeup_parts_hand_calc_and_temperature(P):
    T = 36.67
    ent, res, vel = v.makeup_parts_fix(3.9e-3, P, T)
    rho = m.rho_at(P["ambient"], T)
    Q = 3.9e-3 * m.rho_ambient(P["ambient"]) / rho                       # volume flow at the make-up temperature
    A = v.areas(P)
    assert ent["fresh-air shadow gap under the drum"] == pytest.approx(0.5 * 0.5 * rho * (Q / A["shadow gap"]) ** 2)
    assert vel["nozzle"] == pytest.approx(Q / A["nozzle net"])
    nz = P["makeup"]["nozzle"]
    rn = res["air-wash nozzle (contraction, ribs, exit)"]
    assert rn > (nz["K_contraction"] + nz["K_ribs"] + nz["K_exit"]) * 0.5 * rho * vel["nozzle"] ** 2
    # same mass flow, warmer air: the dynamic-head losses rise with rho_cold / rho_warm
    e25, r25, _ = v.makeup_parts_fix(3.9e-3, P, 25.0)
    ratio = sum(ent.values()) / sum(e25.values())
    assert ratio == pytest.approx(m.rho_at(P["ambient"], 25.0) / rho, rel=0.02)
    C = v.makeup_calibration_fix(P)["C"]
    tot, dp, _, _, _ = v.makeup_dp_fix(3.9e-3, P, C, T)
    assert tot == pytest.approx(sum(ent.values()) + C * sum(res.values()))


def test_calibration_reproduces_the_fix_cfd(P):
    cal = v.makeup_calibration_fix(P)
    rows = {r["case"]: r for r in cal["rows"]}
    w = rows["fix_int_step50w"]
    assert cal["case"] == "fix_int_step50w" and cal["C"] == pytest.approx(w["C"])
    assert w["entry_Pa"] + cal["C"] * w["resolved_1d_Pa"] == pytest.approx(w["p_dome_cfd_Pa"], rel=1e-12)
    assert w["p_dome_cfd_Pa"] == pytest.approx(22.80, abs=0.01)
    # the CFD's lumped entry: K 0.94 on the annulus velocity at 3.9 L/s, 25 C, 13.56 cm2
    q_an = 0.5 * m.rho_air(25.0) * (3.9e-3 / (math.pi * (0.042 ** 2 - 0.0365 ** 2))) ** 2
    assert w["entry_Pa"] == pytest.approx(0.94 * q_an, rel=1e-9)
    # one C fits every case (nozzle 1.5 / 2.0 / 3.0 mm, Low and Medium, 25 C and warm make-up air)
    Cs = [r["C"] for r in cal["rows"]]
    assert 1.2 < min(Cs) and max(Cs) < 1.45 and max(Cs) - min(Cs) < 0.12
    for c in ("fix_cpl_Q4", "fix_cpl_Q3"):
        if c in rows:
            assert rows[c]["T_makeup_C"] > 30 and abs(rows[c]["C"] - cal["C"]) < 0.05


def test_fume_calibration_and_replica(P):
    fc = v.fume_calibration_fix(P)
    rows = {r["case"]: r for r in fc["rows"]}
    w = rows["fix_int_step50w"]
    assert w["oned_dome_to_top_total"] == pytest.approx(w["cfd_dome_to_top_total"], rel=1e-9)
    assert w["oned_room_to_top_total"] == pytest.approx(w["cfd_room_to_top_total"], rel=1e-9)
    assert 1.0 < fc["K_clean"] < 2.5 and abs(fc["K_clean"] - fc["K_local"]) < 0.3
    for name, r in rows.items():
        tol = 0.05 if name == "fix_int_step40" else 0.02
        assert abs(r["oned_room_to_top_total"] / r["cfd_room_to_top_total"] - 1) < tol, name
    # the cone rule reproduces the CFD's porous cone (both built on Idelchik plate + screen) within 7 %
    for name, r in rows.items():
        assert r["oned_cone"] == pytest.approx(r["cfd_cone"], rel=0.07), name


# ------------------------------------------------------------------- heat, make-up air, gas state
def test_makeup_temperature_fit_reproduces_the_exterior_cfd(P):
    f = v.makeup_T_fit(P)
    for Q, T, drawn_back, Tmax in f["points"]:
        assert v.makeup_T_at(Q, P) == pytest.approx(T, abs=0.02)
        assert drawn_back == 0.0 and Tmax > T
    assert -1.3 < f["d"] < -0.9
    assert v.makeup_T_at(3.6, P) > v.makeup_T_at(4.0, P) > v.makeup_T_at(6.0, P) > 25.0
    assert v.makeup_T_at(4.0, P, T_floor_C=230.0) == pytest.approx(v.makeup_T_at(4.0, P))
    assert v.makeup_T_at(4.0, P, T_floor_C=260.0) > v.makeup_T_at(4.0, P) > v.makeup_T_at(4.0, P, T_floor_C=180.0)
    p25 = v.load_v2({"ambient": {"T_makeup_C": 25.0}})
    assert v.makeup_T_at(4.0, p25) == 25.0


def test_heat_fit_reproduces_the_fix_cfd(P):
    fit = v.heat_fit_fix(P)
    pts = {x["case"]: x for x in fit["points"]}
    assert 1.35 < fit["n_drive"] < 1.45 and fit["drive_resid"] < 0.01
    if fit["basis"] == "coupled":
        for c in ("fix_cpl_Q3", "fix_cpl_Q4"):
            x = pts[c]
            assert v.heat_W(x["Q_Lps"], fit, T_in_C=x["T_makeup_C"]) == pytest.approx(x["heat_W"], rel=1e-9)
    # the interior runs with 25 C make-up air through the drive exponent: heat within 3 %, dry exhaust within 0.6 K
    for c in ("fix_int_step50w", "fix_int_step50_Q3"):
        x = pts[c]
        assert v.heat_W(x["Q_Lps"], fit, T_in_C=25.0) == pytest.approx(x["heat_W"], rel=0.03)
        st = v.gas_state(x["Q_Lps"] * 1e-3, P, fit, "dry", T_in_C=25.0)
        assert st["T_gas_C"] == pytest.approx(x["T_exh_C"], abs=0.6)
    # warmer make-up air lowers the heat; the drive law is exact at 25 C
    assert v.heat_W(4.0, fit, T_in_C=40.0) < v.heat_W(4.0, fit, T_in_C=25.0) == pytest.approx(fit["P_level"] * (4.0 / fit["Q_level"]) ** fit["b"])
    assert v.heat_W(4.0, fit, T_in_C=36.67, scale=1.1) == pytest.approx(1.1 * v.heat_W(4.0, fit, T_in_C=36.67))


def test_gas_state_energy_balance_and_inlet_temperature(P):
    fit = v.heat_fit_fix(P)
    for Q in (3.0, 3.6, 4.0, 6.0):
        st = v.gas_state(Q * 1e-3, P, fit, "cooking")
        assert abs(st["energy_resid_W"]) < 1e-9 and st["condensate_kgs"] == 0.0 and st["RH"] < 0.7
        assert st["T_in_C"] == pytest.approx(v.makeup_T_at(Q, P))
        dry = v.gas_state(Q * 1e-3, P, fit, "dry")
        assert 1.0 < st["T_gas_C"] - dry["T_gas_C"] < 5.0                      # steam entering at 100 C warms the gas
    assert v.gas_state(4e-3, P, fit, "cold")["T_gas_C"] == 25.0                # bench: room air, no heat


# ------------------------------------------------------------------- system
def test_breakdown_consistency(S, P):
    for key in ("clean", "loaded", "cold"):
        bd = S[key].breakdown(4e-3)
        assert list(bd["dp"]) == v.ELEMENTS_FIX and S[key].elements == v.ELEMENTS_FIX
        assert sum(bd["dp"].values()) == pytest.approx(bd["total"])
        assert sum(bd["dp"][k] for k in v.MAKEUP_ELEMENTS_FIX) == pytest.approx(bd["info"]["dome_dp_Pa"])
        assert bd["info"]["dome_dp_Pa"] == pytest.approx(bd["state"]["split"]["dp_dome"], rel=1e-9)
        assert bd["state"]["split"]["Q_makeup"] + bd["state"]["split"]["Q_rim"] == pytest.approx(4e-3, rel=1e-12)
    c, l, cold = (S[k].breakdown(4e-3) for k in ("clean", "loaded", "cold"))
    assert l["dp"]["pleat media"] == pytest.approx(2.0 * c["dp"]["pleat media"])
    assert l["info"]["dome_dp_Pa"] == pytest.approx(c["info"]["dome_dp_Pa"])
    assert l["total"] > c["total"] > cold["total"]
    y = [S["clean"].dp_total(q * 1e-3) for q in np.arange(0.5, 9.0, 0.5)]
    assert np.all(np.diff(y) > 0) and S["clean"].dp_total(0.0) == 0.0
    assert c["info"]["media_velocity"] == pytest.approx(c["state"]["Q_gas"] / v.cartridge_geometry(P)["A_net_m2"])
    assert 0.40 < c["info"]["carbon"]["eta"] < 0.55


def test_fume_elements_by_hand(S, P):
    bd = S["clean"].breakdown(4e-3)
    st, A = bd["state"], v.areas(P)
    rho, mu, Q = st["rho_gas"], st["mu_gas"], st["Q_gas"]
    q = lambda V: 0.5 * rho * V * V
    cg = v.cone_geometry(P)
    K = m.K_perforated(cg["f_band"], 0.35 / 1.5)
    assert bd["dp"]["perforated cone (717 holes)"] == pytest.approx(K * q(Q / cg["A_band_m2"]))
    f = m.screen_open_fraction(0.00018, 40.0)
    Vm = Q / cg["A_band_m2"]
    assert bd["dp"]["flame-trap mesh sleeve"] == pytest.approx(2 * m.K_screen(f, rho * Vm / f * 0.00018 / mu) * q(Vm))
    assert bd["dp"]["fan eye (net of the hub cup)"] == pytest.approx(0.15 * q(Q / (math.pi / 4 * (0.052 ** 2 - 0.032 ** 2))))
    Vs = Q / 0.001348
    assert bd["dp"]["collector + 30-degree seam"] == pytest.approx(1.2 * q(Vs) + 12 * mu * Vs * 0.0065 / 0.00372 ** 2)
    K_c = v.fume_calibration_fix(P)["K_clean"]
    Vc = (1 - (0.033 / 0.069) ** 2) * Q / 0.001503
    fr = bd["info"]["cartridge_friction_Pa"]["clean"]
    assert bd["dp"]["clean plenum + chimney mouth"] == pytest.approx(K_c * q(Vc) + fr)
    media = 46.0 * (Q / v.cartridge_geometry(P)["A_net_m2"] / 0.053) * (mu / m.mu_air(23.0))
    assert bd["dp"]["pleat media"] == pytest.approx(media)


def test_duty_points_speed_cap_and_noise_crossing(S, P):
    F = v.fan("custom_bc80_v2")
    r = v.duty_point(F, S["clean"], 4.0, P)
    st = S["clean"].state(4e-3)
    assert r["reached"] and F.dp(st["Q_gas"], r["rpm"] / F.N_rated, st["rho_gas"]) == pytest.approx(r["dp_Pa"], rel=1e-6)
    assert r["P_fan_W"] == pytest.approx(r["Q_hot_Lps"] * 1e-3 * r["dp_Pa"] / 0.24 + 0.10)
    assert r["noise_dBA"] == pytest.approx(F.noise_rated + 50 * math.log10(r["rpm"] / F.N_rated))
    for Qs in (3.6, 4.0):
        cap = v.speed_cap(F, P, Qs)
        at = v.speed_point(F, S["loaded"], cap, P)
        assert at["Q_Lps"] == pytest.approx(0.9 * Qs, rel=1e-4)
        mm = v.media_mult_at_cap(F, P, Qs, cap)
        assert 1.0 < mm < 2.0
        need = m.required_speed(F, v.SystemV2Final(P, media_mult=mm), Qs * 1e-3)["speed_rpm"]
        assert need == pytest.approx(cap, rel=1e-3)
    nc = v.flow_at_noise(F, S["clean"], P, 45.0)
    assert v.duty_point(F, S["clean"], nc["noise_dBA"], P)["noise_dBA"] == pytest.approx(45.0, abs=1e-3)
    assert nc["noise_high_dBA"] < nc["noise_dBA"] < nc["noise_low_dBA"]


def test_d3_record_unchanged():
    """The D3 configuration still gives the numbers of its export (results/page_data_D3.json)."""
    path = os.path.join(HERE, "results", "page_data_D3.json")
    if not os.path.exists(path):
        pytest.skip("page_data_D3.json not present")
    d3 = json.load(open(path, encoding="utf-8"))
    bd = next(s for s in d3["series"] if s["id"] == "dp_breakdown")
    tot = next(r for r in bd["data"] if r["element"] == "TOTAL")
    p3 = v.load_v2(variant="d3_radial_band")
    S3 = v.systems(p3)
    for spd, Q in (("Low", 3.0), ("Medium", 4.0), ("High", 6.0)):
        assert S3["clean"].breakdown(Q * 1e-3)["total"] == pytest.approx(tot["clean_%s" % spd], abs=2e-3)
    r = v.duty_point(v.fan("custom_bc80_v2"), S3["clean"], 4.0, p3)
    assert r["noise_dBA"] == pytest.approx(46.12, abs=0.01) and r["rpm"] == pytest.approx(4578, abs=1)


# ------------------------------------------------------------------- export
def test_page_export_keeps_every_d3_series_and_is_dense(REPORT):
    R, page = REPORT
    ids = [s["id"] for s in page["series"]]
    assert len(ids) == len(set(ids)) and set(page["schema"]["series"]) == set(ids)
    path = os.path.join(HERE, "results", "page_data_D3.json")
    if os.path.exists(path):
        old = json.load(open(path, encoding="utf-8"))
        assert {s["id"] for s in old["series"]} <= set(ids)
        assert set(old["headline"]) <= set(page["headline"]) and set(old) <= set(page)
    for new in ("fix_speeds", "medium_tuning", "dp_budget_medium", "makeup_calibration_fix", "cfd_replica_fix", "media_area"):
        assert new in ids
    for s in page["series"]:
        if s["kind"] == "table":
            keys = {c["key"] for c in s["columns"]}
            for row in s["data"]:
                assert set(row) == keys, s["id"]
        if s["kind"] == "xy_band":
            for q, nom, lo, hi in s["data"]:
                assert lo <= nom <= hi
    json.dumps(page, allow_nan=False)
    # the tuning table is internally consistent
    tun = next(s for s in page["series"] if s["id"] == "medium_tuning")["data"]
    for row in tun:
        assert row["meets_45_central"] == (row["noise_dBA"] <= 45.0)
        assert row["noise_low_dBA"] <= row["noise_dBA"] <= row["noise_high_dBA"]
        assert row["T_exh_low_C"] <= row["T_exh_C"] <= row["T_exh_high_C"]
    assert np.all(np.diff([r["noise_dBA"] for r in tun]) > 0) and np.all(np.diff([r["runtime_h"] for r in tun]) < 0)
    bud = next(s for s in page["series"] if s["id"] == "dp_budget_medium")["data"]
    assert sum(r["medium_clean_Pa"] for r in bud[:-1]) == pytest.approx(bud[-1]["medium_clean_Pa"], abs=0.01)
    ck = R["checks"]
    assert ck["split_mass_residual_rel"] < 1e-12 and ck["energy_residual_W"] < 1e-9 and ck["fan_system_residual_Pa"] < 1e-3
    for k, x in ck["areas_vs_cad"].items():
        assert x["model_cm2"] == pytest.approx(x["cad_cm2"], rel=0.01), k
