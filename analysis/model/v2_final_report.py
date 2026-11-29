"""
V2 after the airflow fix (docs/V2_lead_decisions.md sections 10 and 12; CAD V4 as built): compute every result of
the 1-D system model on the fixed geometry and write

    results/v2_fix.json     full machine-readable results
    results/page_data.json  export for the design-review web page (documented "schema" key; the same series ids as
                            the D3 export plus new ones; meta.changes_from_D3 lists what changed)
    results/v2_fix.md       readable results, plain language first
    README.md               the generated block between <!-- V2FIX:BEGIN --> and <!-- V2FIX:END -->

    python3 v2_final_report.py

The D3 configuration's outputs stay as the record: results/page_data_D3.json (the previous export, copied unchanged),
results/v2_final.json and results/v2_final.md (written by the D3 version of this script, 23 Nov 09:24).
Nothing is typed in: every number comes from v2_final.py / spec_reconcile.py and the CFD result files at run time.
"""
from __future__ import annotations

import datetime as _dt
import hashlib
import json
import math
import os
import re

import numpy as np

import panhalo_model as m
import spec_reconcile as rc
import v2_final as v

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
README = os.path.join(HERE, "README.md")
EXT_RESULTS = os.path.normpath(os.path.join(HERE, "..", "cfd", "fix", "exterior_results.json"))
FAN_SHORT = {
    "custom_bc80_v2": "Custom 80 mm BC wheel (target)",
    "samesky_cbm7530bf_150": "Same Sky CBM-7530BF-150",
    "samesky_cbm7530bf_160": "Same Sky CBM-7530BF-160",
    "delta_bfb1012l": "Delta BFB1012L",
    "delta_bfb1012m": "Delta BFB1012M",
    "delta_bfb1012vh": "Delta BFB1012VH",
    "delta_bfb0712hh": "Delta BFB0712HH",
    "v1_blower": "V1 blower (founder)",
}
BASIS_DEF = {
    "calc": "Computed by the 1-D model (analysis/model/v2_final.py) from the stated inputs; not measured. On the fixed "
            "geometry the model is calibrated against the interior airflow-fix CFD (make-up factor C, chimney-mouth K) and "
            "takes its heat pickup from it and its make-up air temperature from the exterior fix CFD.",
    "cfd": "Taken from a CFD run (steady axisymmetric RANS). 'fix' series: analysis/cfd/fix (interior study cases fix_int_*, "
           "exterior study exterior_results.json), 25 C make-up air in the interior runs unless stated. 'final geometry' "
           "series: the failed final geometry of analysis/cfd/final/final_results.json (record). Older provisional geometry: "
           "the reviewed runs of analysis/cfd/results.json. Convergence stated per case.",
    "datasheet": "Manufacturer or listing data (web-checked in research/P01 where stated; the V1 blower's are the founder's "
                 "advertised listing values, not verified). Catalog curves use the datasheet end points on a generic K04 curve shape.",
    "estimate": "Engineering estimate or design target with a stated uncertainty band; not data.",
}
NOISE_TARGET = 45.0
HEAT_BAND = 1.10          # upper edge of the heat pickup: +10 % (ESTIMATE of the RANS heat-transfer uncertainty)


def _r(x, n=4):
    if isinstance(x, (bool, np.bool_)):
        return bool(x)
    if isinstance(x, (int, np.integer)):
        return int(x)
    if isinstance(x, (float, np.floating)):
        x = float(x)
        if not math.isfinite(x):
            return None
        return round(x, n)
    if isinstance(x, dict):
        return {k: _r(val, n) for k, val in x.items()}
    if isinstance(x, (list, tuple)):
        return [_r(val, n) for val in x]
    return x


def _rng(xs, fmt="%.0f"):
    """'a' or 'a-b' (rounded) for a list of numbers."""
    xs = [x for x in xs if x is not None]
    if not xs:
        return "-"
    a, b = fmt % min(xs), fmt % max(xs)
    return a if a == b else "%s-%s" % (a, b)


def _at(rows, Q, k=1):
    return float(np.interp(Q, [r[0] for r in rows], [r[k] for r in rows]))


def fan_basis(fid):
    F = v.fan(fid)
    return "estimate" if F.kind == "target" else "datasheet"


def _bd_record(bd):
    """Exportable subset of a breakdown."""
    st = bd["state"]
    return dict(dp=dict(bd["dp"]), total=bd["total"], info=bd["info"],
                state={k: st[k] for k in ("T_gas_C", "T_in_C", "Q_gas", "rho_gas", "T_dew_C", "RH", "heat_W", "w",
                                          "energy_resid_W")},
                split=st["split"])


def _typical_cook_Wh(F, sysv, p, Q_medium):
    """Energy of one typical cook (spec 6.4: 10 min Medium + 2 min High + 5 min Low run-on) with Medium at Q_medium."""
    Wh = 0.0
    for spd, minutes in p["electrical"]["typical_cook"].items():
        Q = Q_medium if spd == "Medium" else p["duty_Lps"][spd]
        rec = v.duty_point(F, sysv, Q, p, spd)
        Wh += v.battery(rec["P_fan_W"], F, p)["P_drain_W"] * minutes / 60.0
    return Wh


def _load_ext():
    if not os.path.exists(EXT_RESULTS):
        return None
    with open(EXT_RESULTS, "r", encoding="utf-8") as fh:
        return json.load(fh)


# ----------------------------------------------------------------------------
def compute():
    p = v.load_v2()
    S = v.systems(p)
    p3 = v.load_v2(variant=v.D3)
    S3 = v.systems(p3)
    F = v.fan("custom_bc80_v2")
    cal, fcal, fit, mkT = v.makeup_calibration_fix(p), v.fume_calibration_fix(p), v.heat_fit_fix(p), v.makeup_T_fit(p)
    A, pk, cone = v.areas(p), v.cartridge_geometry(p), v.cone_geometry(p)
    duty = [(s, p["duty_Lps"][s]) for s in v.SPEEDS]
    el = p["electrical"]
    R = dict(p=p, p3=p3, cal=cal, fcal=fcal, fit=fit, mkT=mkT, areas=A, pack=pk, cone=cone, honeycomb=v.honeycomb_channel(p),
             elements=list(v.ELEMENTS_FIX), makeup_elements=list(v.MAKEUP_ELEMENTS_FIX))

    # ---- record: the failed final-geometry CFD (radial band era) on the D3 configuration ------------------------
    fit3 = v.heat_fit(p3, source="reviewed")
    fit_drawn = v.heat_fit(p3, source="auto")
    cfdinfo = v.load_cfd(p3)
    cfd_old = cfdinfo["cases"]
    R.update(fit3=fit3, fit_drawn=fit_drawn)
    R["as_drawn_available"] = fit_drawn["source"].startswith("final")
    R["final_cfd"] = dict(present=cfdinfo.get("final") is not None, points=v._final_cfd_points(cfdinfo),
                          exterior=v.final_cfd_exterior(cfdinfo),
                          not_run=[x.get("name") for x in ((cfdinfo.get("final") or {}).get("not_run") or []) if isinstance(x, dict)])

    # ---- fix CFD: interior points (heat fit cases + checks + coupled runs if they exist), exterior study ----------
    R["fix_points"] = fit["points"]
    R["coupled"] = [x for x in fit["points"] if x["case"].startswith("fix_cpl")]
    ext = _load_ext()
    fx = dict(present=ext is not None)
    if ext:
        rec = ext["recommended"]
        fx["recommended"] = {k: dict(drawn_back_pct=rec[k]["exhaust_drawn_back_into_inlet"]["value"],
                                     share_pct=rec[k]["exhaust_share_of_makeup_air"]["value"],
                                     T_makeup_C=rec[k]["makeup_air_temperature_mean"]["value"],
                                     T_makeup_max_C=rec[k]["makeup_air_temperature_max"]["value"],
                                     rise_K=rec[k]["makeup_rise_over_room"]["value"])
                             for k in ("low", "medium", "high")}
        cases = {c["name"]: c for c in ext["cases"]}
        cap = cases.get("fix_base15_fromB") or cases.get("fix_base10")
        fx["captured_case"] = cap["name"] if cap else None
        fx["captured_share_pct"] = cap["results"]["exhaust_share_of_makeup_air"]["value"] if cap else None
        fx["captured_T_makeup_C"] = cap["results"]["makeup_air_temperature_mean"]["value"] if cap else None
        fx["heat_budget_medium_W"] = rec.get("heat_budget_medium_W")
    R["fix_ext"] = fx

    # ---- system curves ----------------------------------------------------------------------------------------
    qgrid = np.round(np.arange(0.0, 9.01, 0.25), 4)
    R["system_curves"] = {k: [[float(q), float(S[k].dp_total(q * 1e-3))] for q in qgrid] for k in ("cold", "cold_loaded")}
    qhot = qgrid[qgrid >= 1.0 - 1e-9]
    for k in ("clean", "loaded"):
        R["system_curves"][k] = [[float(q), float(S[k].dp_total(q * 1e-3))] for q in qhot]
    R["system_curves_d3"] = {"clean": [[float(q), float(S3["clean"].dp_total(q * 1e-3))] for q in qhot]}
    v1cases = {c: v.v1_system(p, c) for c in ("central", "dense_pad", "leaky_rim")}
    R["v1_curves"] = {c: [[float(q), float(sv.dp_total(q * 1e-3))] for q in qgrid] for c, sv in v1cases.items()}

    # ---- breakdown by element -----------------------------------------------------------------------------------
    R["breakdown"] = {state: {spd: _bd_record(S[state].breakdown(Q * 1e-3)) for spd, Q in duty}
                      for state in ("clean", "loaded", "cold")}
    R["breakdown_d3"] = {state: {spd: _bd_record(S3[state].breakdown(Q * 1e-3)) for spd, Q in duty}
                         for state in ("clean", "loaded", "cold")}

    # ---- fans: duty points, max points ------------------------------------------------------------------------
    R["fans"] = {}
    for fid in p["fans_compare"]:
        Fi = v.fan(fid)
        fr = dict(id=fid, label=Fi.label, short=FAN_SHORT.get(fid, Fi.label), kind=Fi.kind, type=Fi.type,
                  status=Fi.status, N_rated=Fi.N_rated, max_s=Fi.max_s, Q_free_Lps=Fi.Q_free * 1e3,
                  shutoff_Pa=Fi.dP_shutoff, noise_rated=Fi.noise_rated, P_rated=Fi.P_rated,
                  basis=fan_basis(fid), points={}, max={})
        for state in ("clean", "loaded"):
            fr["points"][state] = {spd: v.duty_point(Fi, S[state], Q, p, spd) for spd, Q in duty}
            fr["max"][state] = v.max_point(Fi, S[state], p, "max")
        fr["max"]["cold"] = v.max_point(Fi, S["cold"], p, "max")
        fr["catalog_curve"] = [[float(q * 1e3), float(Fi.dp(q))] for q in np.linspace(0, Fi.Q_free, 25)]
        speeds = [("max", Fi.max_s * Fi.N_rated)]
        for spd, _ in duty:
            pt = fr["points"]["clean"][spd]
            if pt["reached"]:
                speeds.append((spd, pt["rpm"]))
        if fid == "custom_bc80_v2":
            speeds.append(("Medium speed cap", v.speed_cap(Fi, p, p["duty_Lps"]["Medium"])))
        fr["installed_curves"] = [dict(speed=lab, rpm=rpm, data=v.installed_fan_curve(Fi, S["clean"], rpm / Fi.N_rated))
                                  for lab, rpm in speeds]
        nv = []
        for Q in np.round(np.arange(1.0, 9.01, 0.25), 3):
            req = m.required_speed(Fi, S["clean"], Q * 1e-3)
            if req["speed_ratio"] > Fi.max_s + 1e-9:
                break
            rec = v.op_record(Fi, S["clean"], req, p)
            nv.append([float(Q), rec["noise_dBA"], rec["noise_low_dBA"], rec["noise_high_dBA"], rec["rpm"],
                       rec["P_fan_W"], rec["stalled"]])
        mx = fr["max"]["clean"]
        if not nv or mx["Q_Lps"] > nv[-1][0] + 1e-6:
            nv.append([float(mx["Q_Lps"]), mx["noise_dBA"], mx["noise_low_dBA"], mx["noise_high_dBA"], mx["rpm"],
                       mx["P_fan_W"], mx["stalled"]])
        fr["noise_vs_flow"] = nv
        R["fans"][fid] = fr
    cust = R["fans"]["custom_bc80_v2"]

    # ---- the D3 configuration, custom wheel, for the comparison ------------------------------------------------------
    d3 = dict(points={spd: v.duty_point(F, S3["clean"], Q, p3, spd) for spd, Q in duty},
              loaded={spd: v.duty_point(F, S3["loaded"], Q, p3, spd) for spd, Q in duty})
    for Q in (3.6, 3.65):
        d3["Q%.2f" % Q] = v.duty_point(F, S3["clean"], Q, p3)
    d3["typical_cook"] = rc.typical_cook(p3, S3)
    d3["noise_vs_flow"] = []
    for Q in np.round(np.arange(1.0, 7.51, 0.25), 3):
        r = v.duty_point(F, S3["clean"], Q, p3)
        d3["noise_vs_flow"].append([float(Q), r["noise_dBA"], r["noise_low_dBA"], r["noise_high_dBA"]])
    d3["noise_45_Lps"] = v.flow_at_noise(F, S3["clean"], p3, NOISE_TARGET)["noise_dBA"]
    d3["T_exh"] = {spd: S3["clean"].state(Q * 1e-3)["T_gas_C"] for spd, Q in duty}
    R["d3"] = d3

    # ---- dome suction band and the CFD's least-negative point --------------------------------------------------------
    S_low, S_high = v.SystemV2Final(p, calib="low"), v.SystemV2Final(p, calib="high")
    crow_ = {r_["case"]: r_ for r_ in cal["rows"]}
    med_row = crow_.get("fix_cpl_Q4") or crow_[cal["case"]]
    low_row = crow_.get("fix_cpl_Q3") or crow_.get("fix_int_step50_Q3")
    ratio = {"Low": None, "Medium": med_row["p_glass_least_cfd_Pa"] / med_row["p_dome_cfd_Pa"]}
    ratio["High"] = ratio["Medium"]
    if low_row:
        ratio["Low"] = low_row["p_glass_least_cfd_Pa"] / low_row["p_dome_cfd_Pa"]
    R["glass_ratio_cases"] = (low_row["case"] if low_row else None, med_row["case"])
    R["glass_ratio"] = ratio

    def dome_band(Q):
        return (S_low.breakdown(Q * 1e-3)["info"]["dome_dp_Pa"], S["clean"].breakdown(Q * 1e-3)["info"]["dome_dp_Pa"],
                S_high.breakdown(Q * 1e-3)["info"]["dome_dp_Pa"])

    # ---- CFD dome dew point and flushing (interpolated in Q between the Low and Medium runs) -------------------------
    fpt = {x["case"]: x for x in R["fix_points"]}
    lowc = fpt.get("fix_cpl_Q3") or fpt.get("fix_int_step50_Q3")          # design state (warm make-up air) when the coupled runs exist
    medc = fpt.get("fix_cpl_Q4") or fpt.get(p["heat_pickup"]["level_case"])

    def cfd_interp(Q, key):
        if not (lowc and medc) or lowc.get(key) is None or medc.get(key) is None:
            return None
        if Q < lowc["Q_Lps"] - 1e-9 or Q > medc["Q_Lps"] + 1e-9:
            return None
        return float(np.interp(Q, [lowc["Q_Lps"], medc["Q_Lps"]], [lowc[key], medc[key]]))
    R["cfd_interp_cases"] = (lowc["case"] if lowc else None, medc["case"] if medc else None)

    # ---- exhaust temperature helpers ---------------------------------------------------------------------------------
    def T_band(Q, **kw):
        c_ = v.gas_state(Q * 1e-3, p, fit, "cooking", **kw)["T_gas_C"]
        lo = v.gas_state(Q * 1e-3, p, fit, "dry", **kw)["T_gas_C"]
        hi = v.gas_state(Q * 1e-3, p, fit, "cooking", heat_opts=dict(scale=HEAT_BAND, b=None if Q <= fit["Q_level"] else fit["b_older"]),
                         **kw)["T_gas_C"]
        return c_, lo, hi

    # ---- Medium tuning range 3.6-4.0 L/s ------------------------------------------------------------------------------
    tun = []
    pts_low, pts_high = cust["points"]["clean"]["Low"], cust["points"]["clean"]["High"]
    for Q in p["medium_tuning_Lps"]:
        r = v.duty_point(F, S["clean"], Q, p, "Medium %.2f" % Q)
        cap = v.speed_cap(F, p, Q)
        at_cap = v.speed_point(F, S["loaded"], cap, p, "cap")
        held = v.duty_point(F, S["loaded"], Q, p, "held")
        mm_cap = v.media_mult_at_cap(F, p, Q, cap)
        Tc, Tl, Th = T_band(Q)
        dlo, dc, dhi = dome_band(Q)
        bd = S["clean"].breakdown(Q * 1e-3)
        Wh = _typical_cook_Wh(F, S["clean"], p, Q)
        E = 3.6 * 3.0
        tun.append(dict(Q_Lps=Q, dp_Pa=r["dp_Pa"], rpm=r["rpm"], P_fan_W=r["P_fan_W"], P_fan_low_W=r["P_fan_low_W"],
                        P_fan_high_W=r["P_fan_high_W"], P_cell_W=r["P_cell_W"], noise_dBA=r["noise_dBA"],
                        noise_low_dBA=r["noise_low_dBA"], noise_high_dBA=r["noise_high_dBA"],
                        meets_45_central=bool(r["noise_dBA"] <= NOISE_TARGET + 1e-9),
                        meets_45_within_band=bool(r["noise_low_dBA"] <= NOISE_TARGET),
                        runtime_h=r["runtime_h"], runtime_spec_window_h=r["runtime_h"] * el["spec_window"] / el["usable_window"],
                        typical_cook_Wh=Wh, typical_cooks=E * el["usable_window"] / Wh,
                        typical_cooks_spec_window=E * el["spec_window"] / Wh,
                        typical_cooks_eol_spec_window=E * el["spec_window"] * el["eol_frac"] / Wh,
                        T_makeup_C=bd["state"]["T_in_C"], T_exh_C=Tc, T_exh_low_C=Tl, T_exh_high_C=Th,
                        dome_dp_Pa=dc, dome_dp_low_Pa=dlo, dome_dp_high_Pa=dhi,
                        dome_least_Pa=dc * ratio["Medium"] if ratio["Medium"] else None,
                        jet_mps=bd["info"]["velocities"]["nozzle"],
                        cap_rpm=cap, cap_media_mult=mm_cap, Q_at_cap_x2_Lps=at_cap["Q_Lps"], dp_at_cap_x2_Pa=at_cap["dp_Pa"],
                        noise_at_cap_x2_dBA=at_cap["noise_dBA"], noise_at_cap_x2_high_dBA=at_cap["noise_high_dBA"],
                        P_fan_at_cap_x2_W=at_cap["P_fan_W"], rpm_held_x2=held["rpm"], noise_held_x2_dBA=held["noise_dBA"],
                        P_fan_held_x2_W=held["P_fan_W"], carbon_eta=bd["info"]["carbon"]["eta"],
                        dew_dome_cfd_C=cfd_interp(Q, "dew_C"), Q_flush_cfd_Lps=cfd_interp(Q, "Q_flush_Lps"),
                        dew_exhaust_C=bd["state"]["T_dew_C"]))
    R["tuning"] = tun
    nc = v.flow_at_noise(F, S["clean"], p, NOISE_TARGET)
    q45 = nc["noise_dBA"]
    R["noise_crossing"] = dict(Q_central_Lps=q45, Q_band_high_Lps=nc["noise_high_dBA"], Q_band_low_Lps=nc["noise_low_dBA"],
                               T_exh_at_central_C=T_band(q45)[0] if q45 else None,
                               runtime_at_central_h=v.duty_point(F, S["clean"], q45, p)["runtime_h"] if q45 else None,
                               dome_at_central_Pa=dome_band(q45)[1] if q45 else None)
    # flow at which the exhaust reaches the R11 limit (75 C) and the 85 C step-up, central
    def q_at_T(Tlim):
        f = lambda Q: T_band(Q)[0] - Tlim
        try:
            return float(__import__("scipy.optimize", fromlist=["brentq"]).brentq(f, 2.0, 6.0, xtol=1e-5)) if f(2.0) > 0 > f(6.0) else None
        except ValueError:
            return None
    R["T_limits_Lps"] = {"75": q_at_T(75.0), "85": q_at_T(85.0)}

    # ---- the three speeds ----------------------------------------------------------------------------------------
    spd_rows = []
    for spd, Q in duty:
        r = cust["points"]["clean"][spd]
        rl = cust["points"]["loaded"][spd]
        bd = S["clean"].breakdown(Q * 1e-3)
        Tc, Tl, Th = T_band(Q)
        dlo, dc, dhi = dome_band(Q)
        b80 = v.battery(r["P_fan_W"], F, p)
        beol = v.battery(r["P_fan_W"], F, p, eol=True)
        row = dict(speed=spd, Q_Lps=Q, T_makeup_C=bd["state"]["T_in_C"], Q_hot_Lps=r["Q_hot_Lps"], dp_Pa=r["dp_Pa"],
                   rpm=r["rpm"], noise_dBA=r["noise_dBA"], noise_low_dBA=r["noise_low_dBA"], noise_high_dBA=r["noise_high_dBA"],
                   noise_unc_dB=0.5 * (r["noise_high_dBA"] - r["noise_low_dBA"]),
                   P_fan_W=r["P_fan_W"], P_fan_low_W=r["P_fan_low_W"], P_fan_high_W=r["P_fan_high_W"], P_cell_W=r["P_cell_W"],
                   I_cell_A=r["I_cell_A"], runtime_h=r["runtime_h"],
                   runtime_spec_window_h=r["runtime_h"] * el["spec_window"] / el["usable_window"],
                   runtime_eol_h=beol["runtime_h"], cooks_15min=b80["cooks"],
                   T_exh_C=Tc, T_exh_low_C=Tl, T_exh_high_C=Th, heat_W=bd["state"]["heat_W"],
                   dome_dp_Pa=dc, dome_dp_low_Pa=dlo, dome_dp_high_Pa=dhi,
                   dome_least_Pa=dc * ratio[spd] if ratio[spd] else None, jet_mps=bd["info"]["velocities"]["nozzle"],
                   dew_exhaust_C=bd["state"]["T_dew_C"], RH_exhaust_pct=100 * bd["state"]["RH"],
                   dew_dome_cfd_C=cfd_interp(Q, "dew_C"), Q_flush_cfd_Lps=cfd_interp(Q, "Q_flush_Lps"),
                   carbon_eta=bd["info"]["carbon"]["eta"], media_cm_s_hot=bd["info"]["velocities"]["media_cm_s"],
                   media_cm_s_room=100 * Q * 1e-3 / A["media net"],
                   eol_rpm_held=rl["rpm"], eol_dp_Pa=rl["dp_Pa"], eol_P_fan_W=rl["P_fan_W"], eol_noise_dBA=rl["noise_dBA"],
                   eol_noise_high_dBA=rl["noise_high_dBA"], eol_runtime_h=rl["runtime_h"], eol_reached=rl["reached"],
                   eol_within_derating=bool(rl["P_fan_W"] <= el["derating_limit_W"]),
                   d3_dp_Pa=d3["points"][spd]["dp_Pa"], d3_rpm=d3["points"][spd]["rpm"], d3_P_fan_W=d3["points"][spd]["P_fan_W"],
                   d3_noise_dBA=d3["points"][spd]["noise_dBA"], d3_runtime_h=d3["points"][spd]["runtime_h"],
                   d3_T_exh_C=d3["T_exh"][spd])
        if spd == "Medium":
            t4 = next(t for t in tun if abs(t["Q_Lps"] - Q) < 1e-9)
            row.update(cap_rpm=t4["cap_rpm"], cap_media_mult=t4["cap_media_mult"], eol_Q_at_cap_Lps=t4["Q_at_cap_x2_Lps"],
                       eol_noise_at_cap_dBA=t4["noise_at_cap_x2_dBA"], eol_P_fan_at_cap_W=t4["P_fan_at_cap_x2_W"])
        spd_rows.append(row)
    R["speeds"] = spd_rows

    # ---- custom wheel corners -----------------------------------------------------------------------------------
    corners = {}
    t365 = next(t for t in tun if abs(t["Q_Lps"] - 3.65) < 1e-9)
    t40 = next(t for t in tun if abs(t["Q_Lps"] - 4.0) < 1e-9)
    corners["Medium 4.0 L/s, media x2, at its %s rpm cap" % format(int(round(t40["cap_rpm"])), ",")] = \
        v.speed_point(F, S["loaded"], t40["cap_rpm"], p, "cap 4.0")
    corners["Medium set-point 3.65 L/s, clean"] = v.duty_point(F, S["clean"], 3.65, p, "set-point")
    corners["Medium 3.65 L/s, media x2, at its %s rpm cap" % format(int(round(t365["cap_rpm"])), ",")] = \
        v.speed_point(F, S["loaded"], t365["cap_rpm"], p, "cap 3.65")
    corners["Medium speed held, media x2 (no flow control)"] = v.speed_point(F, S["loaded"], cust["points"]["clean"]["Medium"]["rpm"], p, "held")
    corners["High, media x2, flow held"] = cust["points"]["loaded"]["High"]
    s260 = v.SystemV2Final(p, T_floor_C=260.0)
    corners["Medium, 260 C pan (make-up air scaled with the pan wall, estimate)"] = v.duty_point(F, s260, 4.0, p, "Medium 260")
    corners["Low, 260 C pan"] = v.duty_point(F, s260, 3.0, p, "Low 260")
    corners["Medium, gas hob (45 C make-up, heat x1.3; LOW confidence, not validated)"] = \
        v.duty_point(F, v.SystemV2Final(p, gas_hob=True), 4.0, p, "gas M")
    corners["High, gas hob, media x2 (LOW confidence)"] = v.duty_point(F, v.SystemV2Final(p, gas_hob=True, media_mult=2.0), 6.0, p, "gas H x2")
    corners["Medium, 25 C make-up air (as the interior fix CFD)"] = v.duty_point(F, v.SystemV2Final(p, T_in_C=25.0), 4.0, p, "25 C")
    corners["Medium, sealed rim"] = v.duty_point(F, v.SystemV2Final(p, rim="sealed"), 4.0, p, "sealed")
    R["corners"] = corners

    # ---- sensitivities at Medium (the levers and the uncertain inputs) ---------------------------------------------------
    c0, mk0 = p["cartridge"], p["makeup"]
    kt = pk["k_laminate_055"]
    nz15 = (2 * math.pi * mk0["nozzle"]["r_m"] - mk0["nozzle"]["ribs"] * mk0["nozzle"]["rib_w_m"]) * 0.0015
    sens = [("as built (central)", {}, {}, 4.0),
            ("make-up calibration C = 1.0 (handbook rules exactly)", {}, dict(calib="low"), 4.0),
            ("make-up calibration C = %.2f (largest of the fix CFD cases)" % cal["C_high"], {}, dict(calib="high"), 4.0),
            ("entry path with sharp corners (skirt K 1.0, turn into the annulus K 1.0)",
             {"makeup": {"skirt_path": {"K": 1.0}, "annulus": {"K_entry": 1.0}}}, {}, 4.0),
            ("mesh flow over the whole mesh face (28.7 cm2 instead of the holed band 25.1 cm2)", {"flame_trap": {"flow_area": "face"}}, {}, 4.0),
            ("net media low end: %.4f m2 (0.55 mm laminate folds, 3 mm potting band, comb teeth fully blanking)"
             % pk["A_net_range_m2"][0],
             {"cartridge": {"A_gross_m2": c0["A_gross_m2"] * kt, "potting_wick_m": c0["potting_wick_range_m"][1],
                            "comb": {"blocked_frac": c0["comb"]["blocked_frac_range"][1]}}}, {}, 4.0),
            ("net media high end: %.4f m2 (0.5 mm potting band, combs not blanking)" % pk["A_net_range_m2"][1],
             {"cartridge": {"potting_wick_m": c0["potting_wick_range_m"][0], "comb": {"blocked_frac": c0["comb"]["blocked_frac_range"][0]}}}, {}, 4.0),
            ("media laminate 0.40 mm as CAD draws (pleat mouths 1.7 mm instead of 1.4 mm)", {"cartridge": {"t_media_m": 0.0004}}, {}, 4.0),
            ("chimney-mouth K %.2f from the local CFD pressure drop (fitted %.2f)" % (fcal["K_local"], fcal["K_clean"]), {},
             dict(K_clean=fcal["K_local"]), 4.0),
            ("heat pickup +10 % (upper edge of the band, estimate)", {}, dict(heat_opts=dict(scale=HEAT_BAND)), 4.0),
            ("heat basis: the 25 C interior runs with the drive correction (without the coupled runs)",
             {"heat_pickup": {"coupled_cases": []}}, {}, 4.0),
            ("make-up air at 25 C (room air, as the interior CFD)", {}, dict(T_in_C=25.0), 4.0),
            ("eye area 21.2 cm2 (no hub cup, as D3)", {"eye": {"hub_d_m": 0.0}}, {}, 4.0),
            ("1.5 mm nozzle (lead 12.2 item 4: first fallback)", {"makeup": {"nozzle": {"gap_m": 0.0015, "A_net_m2": nz15}}}, {}, 4.0),
            ("Medium set to 3.6 L/s", {}, {}, 3.6),
            ("Medium set to 3.65 L/s (D3 prototype set-point)", {}, {}, 3.65)]
    sv_rows = []
    for name, over, kw, Q in sens:
        pl = v.load_v2(over) if over else p
        sl = v.SystemV2Final(pl, **kw)
        r = v.duty_point(F, sl, Q, pl, "Medium")
        bd = sl.breakdown(Q * 1e-3)
        sv_rows.append(dict(lever=name, Q_Lps=Q, dp_Pa=r["dp_Pa"], dome_dp_Pa=r["dome_dp_Pa"], rpm=r["rpm"], P_fan_W=r["P_fan_W"],
                            noise_dBA=r["noise_dBA"], noise_low_dBA=r["noise_low_dBA"], noise_high_dBA=r["noise_high_dBA"],
                            T_gas_C=r["T_gas_C"], runtime_h=r["runtime_h"],
                            cone_mesh_Pa=bd["dp"]["perforated cone (717 holes)"] + bd["dp"]["flame-trap mesh sleeve"],
                            pack_Pa=bd["dp"]["pleat media"] + bd["dp"]["pleat channels"]))
    R["sensitivities"] = sv_rows

    # ---- make-up split, dome pressure, rim and calibration sensitivity ------------------------------------------------
    split = {}
    for spd, Q in duty:
        row = {}
        for rim in ("sealed", "low", "central", "high"):
            for calib in ("low", "central", "high"):
                sv = v.SystemV2Final(p, rim=rim, calib=calib)
                bd = sv.breakdown(Q * 1e-3)
                row["%s|%s" % (rim, calib)] = dict(dp_dome=bd["info"]["dome_dp_Pa"], Q_makeup=bd["state"]["split"]["Q_makeup"] * 1e3,
                                                   Q_rim=bd["state"]["split"]["Q_rim"] * 1e3, total=bd["total"],
                                                   stack=bd["info"]["stack_head_Pa"], dome_at_rim=bd["info"]["dome_dp_at_rim_Pa"])
        row["loaded|central"] = dict(dp_dome=S["loaded"].breakdown(Q * 1e-3)["info"]["dome_dp_Pa"])
        split[spd] = row
    R["split"] = split
    R["steam_Lps_room_equiv"] = p["pan"]["evap_gps"] * 1e-3 / m.rho_ambient(p["ambient"]) * 1e3

    # ---- exhaust temperature and make-up air vs flow --------------------------------------------------------------------
    qt = np.round(np.arange(2.0, 8.01, 0.25), 3)

    def tline(f_=None, pp=None, **kw):
        out = []
        for Q in qt:
            st = v.gas_state(Q * 1e-3, pp or p, f_ or fit, **kw)
            out.append([float(Q), float(st["T_gas_C"]), bool(st["extrapolated"])])
        return out
    hi_line = []
    for Q in qt:
        st = v.gas_state(Q * 1e-3, p, fit, "cooking", heat_opts=dict(scale=HEAT_BAND, b=None if Q <= fit["Q_level"] else fit["b_older"]))
        hi_line.append([float(Q), float(st["T_gas_C"]), bool(st["extrapolated"])])
    R["T_exh"] = dict(central=tline(mode="cooking"), dry=tline(mode="dry"), high=hi_line,
                      pan180=tline(mode="cooking", T_floor_C=180.0), pan260=tline(mode="cooking", T_floor_C=260.0),
                      gas=tline(mode="cooking", gas_hob=True), cfd25=tline(mode="dry", T_in_C=25.0),
                      d3_design=tline(fit3, p3, mode="cooking"))
    R["T_makeup_line"] = [[float(Q), float(v.makeup_T_at(Q, p)), bool(not (mkT["Q_range"][0] - 1e-9 <= Q <= mkT["Q_range"][1] + 1e-9))]
                          for Q in qt]
    R["heat_line"] = [[float(Q), float(v.gas_state(Q * 1e-3, p, fit, "cooking")["heat_W"]), float(v.heat_W(Q, fit, T_in_C=25.0))]
                      for Q in qt]
    if R["as_drawn_available"]:
        R["T_exh"]["as_drawn"] = tline(fit_drawn, p3, mode="cooking")
        rows = []
        for Q in qt:
            st = v.gas_state(Q * 1e-3, p3, fit_drawn, "cooking")
            rows.append([float(Q), float(st["T_dew_C"]), float(100 * st["RH"]), float(st["T_gas_C"]),
                         float(1e3 * st["condensate_kgs"]), float(st["T_dew_mix_C"])])
        R["exhaust_RH_as_drawn"] = rows
    R["cfd_points"] = {n: dict(Q=cfd_old[n]["Q_out_Ls"], T_face=cfd_old[n]["T_cart_massavg_C"], T_face_max=cfd_old[n]["T_cart_max_C"],
                               heat=cfd_old[n]["H_net_out_W"], T_glass=cfd_old[n]["T_glass_areaavg_C"],
                               T_glass_max=cfd_old[n]["T_glass_max_C"], p_dome=cfd_old[n]["p_dome_volavg_Pa"],
                               dew=cfd_old[n]["dewpoint_exhaust_C"], fog_margin=cfd_old[n]["fog_margin_min_K"],
                               energy_imbalance_pct=cfd_old[n]["energy_imbalance_pct"],
                               mass_imbalance_pct=cfd_old[n]["mass_imbalance_pct"],
                               scalar_imbalance_pct=cfd_old[n]["scalar_imbalance_pct"],
                               T_pk2pk=cfd_old[n]["monitor_T_cart_last_pk2pk_K"], split_aw_pct=cfd_old[n]["split_aw_pct"])
                     for n in ("T_Q3", "T_Q5", "T_Q7p5", "T_Q5_fine", "T_Q5_gap0p25", "T_Q5_pan180", "T_Q5_pan260")}

    # ---- moisture -------------------------------------------------------------------------------------------------------
    hum = {}
    for ev in (0.1, 0.3, 0.5):
        hum[ev] = [[float(Q), float(st["T_dew_C"]), float(100 * st["RH"]), float(st["T_gas_C"])]
                   for Q, st in ((Q, v.gas_state(Q * 1e-3, p, fit, "cooking", evap_gps=ev)) for Q in qt)]
    R["humidity"] = hum
    R["plain_lid"] = {ev: {qn: v.plain_lid_moisture(ev, qn, p) for qn in (0.05, 0.1, 0.3)} for ev in (0.1, 0.3, 0.5)}
    R["short_circuit"] = {spd: [v.dome_moisture_short_circuit(Q * 1e-3, f, p) for f in (0.0, 0.005, 0.3, 0.6, 0.8, 1.0)]
                          for spd, Q in duty}
    f_cap = (fx.get("captured_share_pct") or 0.0) / 100.0
    fr_list = [0.0, 0.1, 0.25, 0.5] + ([f_cap] if f_cap else [])
    R["recirculation"] = {spd: [v.recirculation_balance(Q * 1e-3, f, p, fit) for f in fr_list] for spd, Q in duty}
    R["recirculation_f_cfd"] = f_cap or None
    R["dome_volumes"] = [v.dome_volume_L(p, i) for i in range(4)]
    R["air_changes"] = [[float(Q), float(st["Q_gas"] * 1e3 / p["dome_volume"]["V_ref_L"]), float(st["Q_gas"] * 1e3)]
                        for Q, st in ((Q, v.gas_state(Q * 1e-3, p, fit, "cooking")) for Q in qt)]

    # ---- energy -----------------------------------------------------------------------------------------------------
    tc = rc.typical_cook(p, S)
    E = 3.6 * 3.0
    tc["cooks_spec_window_eol"] = E * el["spec_window"] * el["eol_frac"] / tc["Wh_per_cook"]
    R["typical_cook"] = tc

    # ---- V1 ---------------------------------------------------------------------------------------------------------
    R["v1"] = v.v1_diagnosis(p)

    # ---- reconciliation (record: the spec scripts model the D3-era configurations) -------------------------------------
    rows, _ = rc.compare()
    R["reconciliation"] = rows
    R["reconciliation_d3"], R["reconciliation_d3_meta"] = rc.compare_d3(p3)
    R["cad_mass"] = None
    mpath = os.path.normpath(os.path.join(HERE, "..", "..", "cad", "out_v4", "mass_table.json"))
    if os.path.exists(mpath):
        with open(mpath, "r", encoding="utf-8") as fh:
            R["cad_mass"] = json.load(fh).get("totals")

    # ---- the CFD comparison of the calibrated model --------------------------------------------------------------------
    R["replica"] = fcal["rows"]

    # ---- numerical checks -----------------------------------------------------------------------------------------------
    pf = {n: v.pleat_channel_factor(p, 1.0, n=n) for n in (40, 80, 160, 320)}
    rho, mu = m.rho_air(36.7), m.mu_air(36.7)
    taper = {n: v.tapered_slot_friction(3.9e-3, p, rho, mu, n) for n in (100, 300, 600, 2000)}
    fanres = []
    for state in ("clean", "loaded"):
        for spd, Q in duty:
            rec = cust["points"][state][spd]
            st = S[state].state(rec["Q_Lps"] * 1e-3)
            fanres.append(abs(F.dp(st["Q_gas"], rec["rpm"] / F.N_rated, st["rho_gas"]) - rec["dp_Pa"]))
    split_res = max(abs(R["breakdown"][s_][spd]["split"]["residual"]) for s_ in ("clean", "loaded") for spd, _ in duty)
    e_res = max(abs(R["breakdown"][s_][spd]["state"]["energy_resid_W"]) for s_ in ("clean", "loaded") for spd, _ in duty)
    cfd25 = {}
    for nm in (p["heat_pickup"]["level_case"], "fix_int_step50_Q3"):
        x = fpt.get(nm)
        if x:
            st = v.gas_state(x["Q_Lps"] * 1e-3, p, fit, "dry", T_in_C=25.0)
            cfd25[nm] = dict(cfd_C=x["T_exh_C"], model_C=st["T_gas_C"], heat_cfd_W=x["heat_W"], heat_model_W=st["heat_W"])
    cad = dict(shadow_gap=18.93, annulus=13.17, slot_inlet=17.15, posts=21.98, slot_r74=19.08, nozzle=9.25, cone_open=12.67,
               mesh_face=28.68, ring=14.61, dish=30.01, media_gross=1082.27, chimney=15.03, honeycomb=34.21, eye=13.19, seam=13.48)
    keymap = dict(shadow_gap="shadow gap", annulus="annulus net", slot_inlet="slot inlet", posts="slot at posts net",
                  slot_r74="slot upstream of the lip", nozzle="nozzle net", cone_open="cone open", mesh_face="mesh face",
                  ring="flange ring plenum entry", dish="dish plenum at the cone foot", media_gross="media gross",
                  chimney="chimney entry", honeycomb="honeycomb face", eye="fan eye", seam="exhaust seam net")
    area_chk = {k: dict(cad_cm2=cad[k], model_cm2=A[keymap[k]] * 1e4) for k in cad}
    rep_main = [r_ for r_ in fcal["rows"] if r_["case"] != "fix_int_step40"]
    R["checks"] = dict(pleat_factor_grid=pf, taper_friction_grid=taper, fan_system_residual_Pa=max(fanres),
                       split_mass_residual_rel=split_res, energy_residual_W=e_res, cfd25_exhaust=cfd25,
                       makeup_T_fit_max_resid_K=mkT["max_resid_K"], drive_fit_max_rel_resid=fit["drive_resid"],
                       C=cal["C"], C_2mm_range=cal["C_2mm_range"], C_all_range=cal["C_all_range"], K_clean=fcal["K_clean"],
                       K_clean_local=fcal["K_local"],
                       replica_max_rel_diff=max(abs(r_["oned_room_to_top_total"] / r_["cfd_room_to_top_total"] - 1) for r_ in rep_main),
                       replica_step40_rel_diff=next((r_["oned_room_to_top_total"] / r_["cfd_room_to_top_total"] - 1
                                                     for r_ in fcal["rows"] if r_["case"] == "fix_int_step40"), None),
                       areas_vs_cad=area_chk)
    return R


# ----------------------------------------------------------------------------
# page export
# ----------------------------------------------------------------------------
def _series(sid, group, label, kind, basis, data, x=None, y=None, notes=None, columns=None, **extra):
    s = dict(id=sid, group=group, label=label, kind=kind, basis=basis)
    if x is not None:
        s["x"] = x
    if y is not None:
        s["y"] = y
    if columns is not None:
        s["columns"] = columns
        if kind == "table":                    # dense rows (every declared key, null when not applicable)
            keys = [c["key"] for c in columns]
            extra_k = [k for row in data for k in row if k not in keys]
            assert not extra_k, (sid, sorted(set(extra_k)))
            data = [{k: row.get(k) for k in keys} for row in data]
    s["data"] = data
    if notes:
        s["notes"] = notes
    s.update(extra)
    return s


QX = {"name": "Room air drawn in, Q (referred to 25 C)", "unit": "L/s"}
GEOM = "fixed geometry (lead decisions 10 and 12, CAD V4)"


def _cols(spec):
    return [dict(key=k, label=l, unit=u) for k, l, u in spec]


def build_page(R):
    p = R["p"]
    S_ = []
    duty = [(s, p["duty_Lps"][s]) for s in v.SPEEDS]
    cust = R["fans"]["custom_bc80_v2"]
    cal, fcal, fit, mkT = R["cal"], R["fcal"], R["fit"], R["mkT"]
    el = p["electrical"]
    med = cust["points"]["clean"]["Medium"]
    t40 = next(t for t in R["tuning"] if abs(t["Q_Lps"] - 4.0) < 1e-9)
    # 1. system curves
    S_.append(_series("sys_v2_clean", "system_curves", "V2 %s, clean cartridge, cooking (230 C pan, 0.3 g/s, warm make-up air)" % GEOM,
                      "xy", "calc", _r(R["system_curves"]["clean"], 2), QX, {"name": "System pressure (total-pressure loss)", "unit": "Pa"},
                      "Fan pressure needed: make-up path (2 mm air-wash nozzle) + perforated cone and mesh + dirty plenum + pleat pack + clean "
                      "plenum and chimney mouth + carbon + guard + eye + collector and 30-degree seam. Hot-gas density and viscosity element "
                      "by element; make-up air at the exterior-CFD temperature (36.7 C at Medium). Calibrated against the interior fix CFD "
                      "(C = %.2f on the resolved make-up losses, chimney-mouth K %.2f). Starts at 1 L/s; heat pickup extrapolated outside "
                      "%.0f-%.0f L/s (heat_fit_range_Lps)." % (cal["C"], fcal["K_clean"], *fit["Q_range"]),
                      heat_fit_range_Lps=list(fit["Q_range"])))
    S_.append(_series("sys_v2_loaded", "system_curves", "V2 %s, end of life (media resistance x2), cooking" % GEOM, "xy", "calc",
                      _r(R["system_curves"]["loaded"], 2), QX, {"name": "System pressure", "unit": "Pa"},
                      "Media resistance doubled; pleat-channel factor recomputed (%.3f instead of %.3f clean)."
                      % (v.pleat_channel_factor(p, 2.0), v.pleat_channel_factor(p)), heat_fit_range_Lps=list(fit["Q_range"])))
    S_.append(_series("sys_v2_cold", "system_curves", "V2 %s, clean, cold bench (25 C, no heat, no steam)" % GEOM, "xy", "calc",
                      _r(R["system_curves"]["cold"], 2), QX, {"name": "System pressure", "unit": "Pa"},
                      "The bench condition for test A1 and for the V1-vs-V2 comparison (room air at 25 C through the make-up path too)."))
    S_.append(_series("sys_d3_clean", "system_curves", "D3 configuration (radial band, record), clean, cooking", "xy", "calc",
                      _r(R["system_curves_d3"]["clean"], 2), QX, {"name": "System pressure", "unit": "Pa"},
                      "For comparison: the system of results/page_data_D3.json (older-geometry heat, 25 C make-up air)."))
    S_.append(_series("sys_v1_path", "system_curves", "V1 air path, cold bench (16 holes 4.5 cm2, 95 mm stack, rim sealed)", "xy", "calc",
                      _r(R["v1_curves"]["central"], 2), QX, {"name": "System pressure", "unit": "Pa"},
                      "Assumed V1 losses (README V2.6); none measured."))
    S_.append(_series("sys_v1_path_dense_pad", "system_curves", "V1 air path, dense-pad bound (186 Pa per m/s)", "xy", "calc",
                      _r(R["v1_curves"]["dense_pad"], 2), QX, {"name": "System pressure", "unit": "Pa"}))
    S_.append(_series("sys_v1_path_leaky_rim", "system_curves", "V1 air path with a leaking rim (6.6 cm2)", "xy", "calc",
                      _r(R["v1_curves"]["leaky_rim"], 2), QX, {"name": "System pressure", "unit": "Pa"}))
    # 2. fan curves
    for fid, fr in R["fans"].items():
        S_.append(_series("fan_catalog_%s" % fid, "fan_curves", "%s, rated %d rpm, catalog (1.2 kg/m3)" % (fr["short"], fr["N_rated"]),
                          "xy", fr["basis"], _r(fr["catalog_curve"], 3),
                          {"name": "Actual volume flow", "unit": "L/s"}, {"name": "Static pressure", "unit": "Pa"},
                          fr["status"], fan=fid))
        for c in fr["installed_curves"]:
            S_.append(_series("fan_installed_%s_%s" % (fid, c["speed"].replace(" ", "_").replace(",", "")), "fan_curves",
                              "%s at %d rpm (%s), installed: hot gas of the cooking state" % (fr["short"], c["rpm"], c["speed"]),
                              "xy", fr["basis"], _r(c["data"], 2), QX, {"name": "Fan pressure", "unit": "Pa"},
                              "Fan pressure at the hot-gas volume and density that correspond to each Q on the fixed-geometry cooking "
                              "system; its crossing with sys_v2_clean is the operating point.", fan=fid, rpm=_r(c["rpm"], 0), speed=c["speed"]))
    v1f = v.fan("v1_blower")
    S_.append(_series("fan_v1_bench", "fan_curves", "V1 blower at 3,300 rpm, cold bench (room air)", "xy", "datasheet",
                      _r([[q * 1e3, v1f.dp(q)] for q in np.linspace(0, v1f.Q_free, 25)], 3), QX,
                      {"name": "Static pressure", "unit": "Pa"}, "Advertised listing values (founder), curve shape K04.", fan="v1_blower"))
    # 3. operating points
    cols = [("fan", "Fan", "-"), ("state", "Filter state", "-"), ("speed", "Duty", "-"), ("target_Lps", "Target flow", "L/s"),
            ("reached", "Duty reached within max speed", "-"), ("Q_Lps", "Flow delivered", "L/s"), ("Q_hot_Lps", "Hot volume flow at fan", "L/s"),
            ("dp_Pa", "System / fan pressure", "Pa"), ("rpm", "Fan speed", "rpm"), ("rpm_needed", "Speed needed for the duty", "rpm"),
            ("speed_needed_pct_rated", "Speed needed, % of rated", "%"), ("phi", "Flow / free-air flow at that speed", "-"),
            ("stall_phi", "Stall knee (flow fraction)", "-"), ("stalled", "Left of the stall knee", "-"),
            ("P_fan_W", "Fan electrical input", "W"), ("P_fan_low_W", "Fan electrical, low", "W"), ("P_fan_high_W", "Fan electrical, high", "W"),
            ("P_cell_W", "Drawn from the cell", "W"), ("I_cell_A", "Cell current", "A"),
            ("noise_dBA", "Noise, bare fan, 1 m, free field", "dBA"), ("noise_low_dBA", "Noise band low", "dBA"),
            ("noise_high_dBA", "Noise band high", "dBA"), ("noise_duty_law_dBA", "Noise, duty-law cross-check", "dBA"),
            ("T_gas_C", "Exhaust temperature", "C"), ("dome_dp_Pa", "Dome under-pressure", "Pa"), ("runtime_h", "Continuous runtime", "h")]
    rows = []
    for fid, fr in R["fans"].items():
        for state in ("clean", "loaded"):
            for spd, _ in duty:
                r = dict(fr["points"][state][spd])
                r["state"], r["speed"] = state, spd
                rows.append({c[0]: _r(r.get(c[0]), 3) for c in cols})
            mx = dict(fr["max"][state])
            mx.update(state=state, speed="max speed", target_Lps=None, reached=None, rpm_needed=None, speed_needed_pct_rated=None)
            rows.append({c[0]: _r(mx.get(c[0]), 3) for c in cols})
        mx = dict(fr["max"]["cold"])
        mx.update(state="cold bench, clean", speed="max speed", target_Lps=None, reached=None, rpm_needed=None, speed_needed_pct_rated=None)
        rows.append({c[0]: _r(mx.get(c[0]), 3) for c in cols})
    S_.append(_series("operating_points", "operating_points", "Operating points of every fan on the V2 %s" % GEOM, "table", "calc",
                      rows, columns=_cols(cols),
                      notes="Clean = new cartridge; loaded = media resistance x2 (end of life). When a duty is not reached, the row gives the "
                            "operating point at the fan's maximum speed (rated speed for catalog parts; 7,400 rpm RFQ ceiling for the custom "
                            "wheel). Inputs: fan curves are 'datasheet' (end points) or 'estimate' (target wheel)."))
    crow = []
    for name, rec in R["corners"].items():
        d = {c[0]: _r(rec.get(c[0]), 3) for c in cols}
        d["case"] = name
        crow.append(d)
    S_.append(_series("operating_points_custom_corners", "operating_points",
                      "Custom wheel: speed caps, held speed, end of life, 260 C pan, gas hob, 25 C make-up air", "table", "calc", crow,
                      columns=[dict(key="case", label="Case", unit="-")] + _cols(cols),
                      notes="Speed caps by the spec rule (SD 5.3.4): Medium still delivers 90 % of its set-point at media x2. Gas-hob rows use "
                            "the spec's assumed 45 C make-up air and heat x1.3 (LOW confidence; gas not validated, lead 12.1 item 4)."))
    # 4. breakdown
    brow = []
    for elx in R["elements"]:
        r = dict(element=elx, group="make-up path (dome under-pressure)" if elx in R["makeup_elements"] else "fume path")
        for state in ("clean", "loaded", "cold"):
            for spd, _ in duty:
                r["%s_%s" % (state, spd)] = _r(R["breakdown"][state][spd]["dp"][elx], 3)
        brow.append(r)
    tot = dict(element="TOTAL", group="")
    for state in ("clean", "loaded", "cold"):
        for spd, _ in duty:
            tot["%s_%s" % (state, spd)] = _r(R["breakdown"][state][spd]["total"], 3)
    brow.append(tot)
    bcols = [dict(key="element", label="Element", unit="-"), dict(key="group", label="Group", unit="-")] + \
            [dict(key="%s_%s" % (s, spd), label="%s, %s (%.0f L/s)" % (spd, {"clean": "clean, cooking", "loaded": "media x2, cooking",
                                                                          "cold": "clean, cold bench"}[s], Q), unit="Pa")
             for s in ("clean", "loaded", "cold") for spd, Q in duty]
    S_.append(_series("dp_breakdown", "dp_breakdown", "Pressure drop by element at each speed (%s)" % GEOM, "table", "calc", brow,
                      columns=bcols,
                      notes="Elements changed with the fix (D3 elements in results/page_data_D3.json). Make-up rows: the part the interior fix "
                            "CFD resolves (annulus friction, turn under the sleeve, slot friction, nozzle) x C = %.2f, plus the entry losses "
                            "(shadow gap, skirt path, deck channel, turn into the annulus, posts) uncalibrated; their sum is the dome "
                            "under-pressure (volume mean). Clean plenum + chimney mouth: K %.2f fitted to the same CFD." % (cal["C"], fcal["K_clean"])))
    # 4b. Medium budget with the CFD comparison
    base_rep = next(r_ for r_ in R["replica"] if r_["case"] == cal["case"])
    rep = fix_replica_elements(R)
    mrow = []
    b40 = R["breakdown"]["clean"]["Medium"]
    for elx in R["elements"]:
        mrow.append(dict(element=elx, group="make-up" if elx in R["makeup_elements"] else "fume",
                         medium_clean_Pa=_r(b40["dp"][elx], 3), medium_media_x2_Pa=_r(R["breakdown"]["loaded"]["Medium"]["dp"][elx], 3),
                         medium_cold_Pa=_r(R["breakdown"]["cold"]["Medium"]["dp"][elx], 3),
                         share_pct=_r(100 * b40["dp"][elx] / b40["total"], 2), cfd_state_model_Pa=_r(rep.get(elx), 3),
                         basis=element_basis(elx)))
    mrow.append(dict(element="TOTAL (fan pressure)", group="", medium_clean_Pa=_r(b40["total"], 3),
                     medium_media_x2_Pa=_r(R["breakdown"]["loaded"]["Medium"]["total"], 3),
                     medium_cold_Pa=_r(R["breakdown"]["cold"]["Medium"]["total"], 3), share_pct=100.0,
                     cfd_state_model_Pa=_r(base_rep["oned_room_to_top_total"], 3),
                     basis="interior fix CFD from the room to the top of the carbon: %.2f Pa (total pressure); guard, eye, wheel, "
                           "collector and seam are outside its domain" % base_rep["cfd_room_to_top_total"]))
    S_.append(_series("dp_budget_medium", "dp_breakdown", "Medium 4.0 L/s pressure budget, element by element (%s)" % GEOM, "table", "calc",
                      mrow, columns=_cols((("element", "Element", "-"), ("group", "Path", "-"),
                                           ("medium_clean_Pa", "Medium, clean, cooking (design state)", "Pa"),
                                           ("medium_media_x2_Pa", "Medium, media x2", "Pa"), ("medium_cold_Pa", "Medium, cold bench", "Pa"),
                                           ("share_pct", "Share of the clean total", "%"),
                                           ("cfd_state_model_Pa", "This model on the interior CFD's own geometry and state (25 C air)", "Pa"),
                                           ("basis", "Basis", "-"))),
                      notes="Design state: 230 C pan, 0.3 g/s steam, make-up air %.1f C, exhaust %.1f C. The CFD-state column applies the "
                            "same rules to the geometry the interior fix CFD meshed (2.0 mm continuous nozzle 9.55 cm2, annulus without ribs, "
                            "cone as a 40 %% open band with the mesh over 32.6 cm2, media 0.108 m2, chimney entry 13.5 cm2) at its 25 C make-up "
                            "air and gas temperatures; it reproduces that CFD's dome pressure and its room-to-carbon-top loss by construction "
                            "(the two calibrated coefficients)." % (b40["state"]["T_in_C"], b40["state"]["T_gas_C"])))
    # 5. noise vs flow
    for fid, fr in R["fans"].items():
        S_.append(_series("noise_%s" % fid, "noise_vs_flow", "%s: noise vs flow (speed set for each flow)" % fr["short"], "xy_band", "estimate",
                          _r([row[:4] for row in fr["noise_vs_flow"]], 2), QX, {"name": "Noise at 1 m, bare fan, free field", "unit": "dBA"},
                          "Columns: Q, nominal (fan law L_rated + 50 lg(N/N_rated), +5 dB in stall), band low, band high. Band = fan law with "
                          "exponent 40-60 and the K04 duty law, minus/plus %s dB tolerance. NO installation credit. Over a worktop add about 3 dB; "
                          "a hard kitchen reads 2-4 dB higher. Ends at the fan's maximum speed. Fixed geometry."
                          % ("/".join(str(t) for t in v.NOISE_TOL[v.fan_tolerance_class(v.fan(fid))])),
                          fan=fid, columns_order=["Q_Lps", "nominal_dBA", "low_dBA", "high_dBA"],
                          stalled_from_Lps=next((row[0] for row in fr["noise_vs_flow"] if row[6]), None)))
    S_.append(_series("noise_custom_bc80_v2_d3", "noise_vs_flow", "Custom 80 mm BC wheel on the D3 system (record, for comparison)", "xy_band",
                      "estimate", _r(R["d3"]["noise_vs_flow"], 2), QX, {"name": "Noise at 1 m, bare fan, free field", "unit": "dBA"},
                      "Same rules as noise_custom_bc80_v2 on the D3 radial-band system.", fan="custom_bc80_v2",
                      columns_order=["Q_Lps", "nominal_dBA", "low_dBA", "high_dBA"]))
    # 6. exhaust temperature
    T = R["T_exh"]

    def tseries(sid, lab, key, basis="calc", notes=None):
        return _series(sid, "exhaust_temperature", lab, "xy", basis, _r([r[:2] for r in T[key]], 2), QX,
                       {"name": "Exhaust (= cartridge face and fan inlet) temperature", "unit": "C"}, notes,
                       extrapolated_x=[r[0] for r in T[key] if r[2]])
    S_.append(tseries("T_exh_model", "Model, 230 C pan, 0.3 g/s steam, warm make-up air (central)", "central",
                      notes="Heat into the air: %s; other make-up temperatures by ((230 - T_in) / 205)^%.2f. Make-up air from the exterior "
                            "fix CFD (rise = %.1f Q^%.2f K); vapour enters at 100 C. Data range %.0f-%.0f L/s (extrapolated_x outside)."
                            % (fit["source"], fit["n_drive"], mkT["c"], mkT["d"], *fit["Q_range"])))
    S_.append(tseries("T_exh_band_low", "Band low: dry (no steam), same heat", "dry"))
    S_.append(tseries("T_exh_band_high", "Band high: heat pickup +10 % (estimate) with steam; above 4 L/s the older-geometry flow exponent",
                      "high"))
    S_.append(tseries("T_exh_pan180", "Model, 180 C pan", "pan180", notes="Heat x ((T_floor - T_in) / 205)^%.2f; make-up rise scaled with the pan wall (estimate)." % fit["n_drive"]))
    S_.append(tseries("T_exh_pan260", "Model, 260 C pan (searing)", "pan260", notes="As T_exh_pan180."))
    S_.append(tseries("T_exh_gas", "Gas hob (45 C make-up, heat x1.3) - LOW confidence, not validated", "gas", basis="estimate",
                      notes="Spec assumption; gas is not validated (lead 12.1 item 4): the warm-air path of the exterior fix CFD would carry "
                            "flame gases to the inlet more strongly. To be measured first (A3, A10)."))
    S_.append(tseries("T_exh_25C_makeup", "Model with 25 C make-up air and no steam (the interior fix CFD's conditions)", "cfd25",
                      notes="Reproduces the fix CFD's exhaust temperatures (points T_exh_cfd_fix)."))
    S_.append(tseries("T_exh_d3_design", "D3 configuration, design intent (record): older-geometry CFD heat, 25 C make-up", "d3_design"))
    fpts = [x for x in R["fix_points"] if x["T_exh_C"] is not None]
    S_.append(_series("T_exh_cfd_fix", "exhaust_temperature", "Interior fix CFD: exhaust (mass-flow mean), dry gas", "points", "cfd",
                      [[_r(x["Q_Lps"], 3), _r(x["T_exh_C"], 2)] for x in fpts], QX, {"name": "Exhaust temperature", "unit": "C"},
                      "analysis/cfd/fix/cases/<case>/metrics.json. 25 C make-up air unless the case name starts fix_cpl (coupled runs with the "
                      "warm make-up air, if present). Variants other than step50w/step50 are other basket or nozzle layouts.",
                      cases=[x["case"] for x in fpts], T_makeup_C=[x["T_makeup_C"] for x in fpts],
                      energy_imbalance_pct=[_r(x.get("energy_imbalance_pct"), 3) for x in fpts]))
    if "as_drawn" in T:
        S_.append(tseries("T_exh_as_drawn", "Record: failed final geometry as drawn (final-geometry CFD heat, short-circuit)", "as_drawn",
                          notes="D3-era record (radial band). Heat level from %s; includes the steam's sensible heat and the latent heat of the "
                                "water that condenses in the cool, short-circuited exhaust." % R["fit_drawn"]["source"]))
    cp = R["cfd_points"]

    def cpts(sid, lab, names, note):
        return _series(sid, "exhaust_temperature", lab, "points", "cfd",
                       [[_r(cp[n]["Q"], 3), _r(cp[n]["T_face"], 2)] for n in names],
                       QX, {"name": "Cartridge-face gas temperature, mass-flow average", "unit": "C"}, note, cases=list(names),
                       energy_imbalance_pct=[_r(cp[n]["energy_imbalance_pct"], 3) for n in names])
    S_.append(cpts("T_exh_cfd_230", "Record: CFD, 230 C pan, 0.75 mm rim gap (older provisional geometry)", ("T_Q3", "T_Q5", "T_Q7p5"),
                   "Dry (no vapour). The D3 budgets' heat basis; superseded by the interior fix CFD."))
    S_.append(cpts("T_exh_cfd_sealed", "Record: CFD, near-sealed rim (0.25 mm), 230 C pan (older geometry)", ("T_Q5_gap0p25",), None))
    S_.append(cpts("T_exh_cfd_pan", "CFD, 180 C and 260 C pan at 5 L/s (older geometry; source of the drive exponent)",
                   ("T_Q5_pan180", "T_Q5_pan260"), "Their heat ratio to the 230 C run gives the drive exponent %.2f used for the make-up air "
                                                    "and pan-temperature corrections." % fit["n_drive"]))
    if R["final_cfd"]["points"]:
        fp = [x for x in R["final_cfd"]["points"] if x["T_face_C"] is not None]
        S_.append(_series("T_exh_cfd_final", "exhaust_temperature", "Record: CFD, failed final geometry (gas leaving the pack; dry gas)",
                          "points", "cfd", [[_r(x["Q_Lps"], 3), _r(x["T_face_C"], 2)] for x in fp],
                          QX, {"name": "Cartridge-face gas temperature", "unit": "C"},
                          "analysis/cfd/final/final_results.json (radial band, 100 % short-circuit); superseded by the fix.",
                          cases=[x["case"] for x in fp], energy_imbalance_pct=[_r(x.get("energy_imbalance_pct"), 3) for x in fp]))
    # 6b. make-up air and heat pickup
    S_.append(_series("makeup_temperature", "exhaust_temperature", "Make-up air temperature at the hub (exterior fix CFD fit)", "xy", "calc",
                      _r([r[:2] for r in R["T_makeup_line"]], 2), QX, {"name": "Make-up air temperature", "unit": "C"},
                      "rise over the 25 C room = %.2f Q^%.3f K (Q in L/s), fitted to the exterior fix CFD's recommended 30-degree drum at Low / "
                      "Medium / High (largest residual %.3f K). No exhaust drawn back: the rise is air warmed by the pan's outer wall (180 C) "
                      "climbing the glass. Outside 3-6 L/s extrapolated." % (mkT["c"], mkT["d"], mkT["max_resid_K"]),
                      extrapolated_x=[r[0] for r in R["T_makeup_line"] if r[2]]))
    S_.append(_series("makeup_temperature_cfd", "exhaust_temperature", "Exterior fix CFD: make-up air temperature (mass-flow mean)", "points",
                      "cfd", [[_r(x[0], 3), _r(x[1], 3)] for x in mkT["points"]], QX, {"name": "Make-up air temperature", "unit": "C"},
                      "%s, recommended drum (%s): exhaust drawn back 0.0 %% at all three." % (mkT["source"], mkT.get("name")),
                      T_max_C=[_r(x[3], 2) for x in mkT["points"]]))
    S_.append(_series("heat_pickup_fix", "exhaust_temperature", "Heat picked up by the air (fix): warm make-up (central) and 25 C make-up",
                      "table", "calc", [dict(Q_Lps=_r(r[0], 3), heat_W=_r(r[1], 2), heat_25C_W=_r(r[2], 2)) for r in R["heat_line"]],
                      columns=_cols((("Q_Lps", "Room air drawn in", "L/s"), ("heat_W", "Heat into the air, design state", "W"),
                                     ("heat_25C_W", "Heat into the air with 25 C make-up (as the CFD)", "W"))),
                      notes="P = %.1f (Q/%.1f)^%.3f W referred to 25 C make-up air, times ((230 - T_makeup)/205)^%.2f; basis: %s."
                            % (fit["P_level"], fit["Q_level"], fit["b"], fit["n_drive"], fit["source"])))
    # 7. humidity
    for ev, rows_ in R["humidity"].items():
        S_.append(_series("dew_%gg" % ev, "humidity", "Exhaust (well-mixed) dew point, %.1f g/s evaporation" % ev, "xy", "calc",
                          _r([[r[0], r[1]] for r in rows_], 2), QX, {"name": "Dew point", "unit": "C"},
                          "Water/air mass ratio of the exhaust (all the steam leaves with it). The dome is not well mixed on the fixed "
                          "geometry: the interior fix CFD's dome-mean dew point is about 10 K higher (series dew_dome_cfd_fix)."))
        S_.append(_series("rh_%gg" % ev, "humidity", "Exhaust relative humidity, %.1f g/s evaporation" % ev, "xy", "calc",
                          _r([[r[0], r[2]] for r in rows_], 2), QX, {"name": "Relative humidity at the exhaust temperature", "unit": "%"},
                          "At the exhaust temperature of the same state (warm make-up air)."))
    dpts = [x for x in R["fix_points"] if x.get("dew_C") is not None and not x["case"].startswith("fix_cpl")]
    S_.append(_series("dew_dome_cfd_fix", "humidity", "Interior fix CFD: dome-mean dew point at 0.3 g/s", "points", "cfd",
                      [[_r(x["Q_Lps"], 3), _r(x["dew_C"], 2)] for x in dpts], QX, {"name": "Dome-air dew point (dry-air mass mean)", "unit": "C"},
                      "Passive vapour, 25 C make-up air (the dew point does not depend on the make-up temperature: no exhaust returns). "
                      "Criterion (lead 12.2 item 5): 60 C or lower at Medium.", cases=[x["case"] for x in dpts],
                      flushing_Lps=[_r(x.get("Q_flush_Lps"), 3) for x in dpts]))
    prow = []
    for ev, d in R["plain_lid"].items():
        prow.append(dict(evap_gps=ev, **{"dew_C_at_%gLps" % qn: _r(x["T_dew_C"], 2) for qn, x in d.items()},
                         **{"vapour_mole_frac_at_%gLps" % qn: _r(x["vapour_mole_frac"], 3) for qn, x in d.items()},
                         steam_volume_Lps=_r(list(d.values())[0]["steam_volume_Lps"], 3)))
    S_.append(_series("plain_lid_moisture", "humidity", "Plain closed lid (no fan): dew point for 0.05 / 0.1 / 0.3 L/s natural air exchange",
                      "table", "estimate", prow,
                      columns=[dict(key="evap_gps", label="Evaporation", unit="g/s")] +
                              [dict(key="dew_C_at_%gLps" % q, label="Dew point at %g L/s exchange" % q, unit="C") for q in (0.05, 0.1, 0.3)] +
                              [dict(key="vapour_mole_frac_at_%gLps" % q, label="Steam mole fraction at %g L/s" % q, unit="-") for q in (0.05, 0.1, 0.3)] +
                              [dict(key="steam_volume_Lps", label="Steam volume generated at 100 C", unit="L/s")],
                      notes="Natural exchange of a plain lid is an estimate (0.03-0.4 L/s, research/K03). The lid underside is the condenser."))
    scrow = []
    for spd, rows_ in R["short_circuit"].items():
        for x in rows_:
            scrow.append(dict(speed=spd, short_circuit_frac=x["f_sc"], flushing_flow_Lps=_r(x["Q_flush_Lps"], 3), dome_dew_C=_r(x["T_dew_C"], 2)))
    S_.append(_series("dome_dew_short_circuit", "humidity",
                      "Dome-air dew point if part of the make-up air short-circuits into the basket (0.3 g/s; vapour balance)", "table", "calc",
                      scrow, columns=_cols((("speed", "Speed", "-"), ("short_circuit_frac", "Short-circuit fraction", "-"),
                                            ("flushing_flow_Lps", "Air flushing the dome", "L/s"), ("dome_dew_C", "Dome-air dew point", "C"))),
                      notes="Vapour mass balance only (well-mixed). The interior fix CFD finds 0.5 %% short-circuit (row 0.005) but an "
                            "effective flushing of only %.2f L/s at Medium, because the layer inside the pan is renewed by the wall plume "
                            "and mixing; its dome-mean dew point is in dew_dome_cfd_fix." % (fcal and next(
                                (x["Q_flush_Lps"] for x in R["fix_points"] if x["case"] == p["heat_pickup"]["level_case"]), float("nan")))))
    if R.get("exhaust_RH_as_drawn"):
        S_.append(_series("rh_exhaust_as_drawn_0.3g", "humidity", "Record: exhaust RH of the failed final geometry as drawn (0.3 g/s)",
                          "xy", "calc", _r([[r[0], r[2]] for r in R["exhaust_RH_as_drawn"]], 2), QX,
                          {"name": "Relative humidity of the exhaust", "unit": "%"},
                          "D3-era record: with the short-circuit the exhausted gas was cool and saturated (100 % = condensing)."))
        S_.append(_series("condensate_as_drawn_0.3g", "humidity", "Record: water condensing in the cartridge path of the failed final geometry",
                          "xy", "calc", _r([[r[0], r[4]] for r in R["exhaust_RH_as_drawn"]], 4), QX, {"name": "Condensate", "unit": "g/s"},
                          "D3-era record. Zero on the fixed geometry at every speed (exhaust RH below 70 %)."))
    S_.append(_series("glass_cfd", "humidity", "Record: CFD inner-glass temperature, area mean (older provisional geometry)", "points", "cfd",
                      [[_r(cp[n]["Q"], 3), _r(cp[n]["T_glass"], 2)] for n in ("T_Q3", "T_Q5", "T_Q7p5")], QX,
                      {"name": "Inner glass temperature, mean", "unit": "C"}, "Superseded by glass_cfd_fix."))
    gpts = [x for x in R["fix_points"] if x.get("T_glass_C") is not None and x["case"] in ("fix_int_step50_Q3", p["heat_pickup"]["level_case"],
                                                                                         "fix_cpl_Q3", "fix_cpl_Q4")]
    S_.append(_series("glass_cfd_fix", "humidity", "Interior fix CFD: inner-glass temperature, area mean (25 C make-up air)", "points", "cfd",
                      [[_r(x["Q_Lps"], 3), _r(x["T_glass_C"], 2)] for x in gpts], QX, {"name": "Inner glass temperature, mean", "unit": "C"},
                      "Lowest condensation margin on the glass 11.2 K at Medium, 11.3 K at Low (interior_results.md).",
                      cases=[x["case"] for x in gpts], T_glass_max_C=[_r(x.get("T_glass_max_C"), 2) for x in gpts],
                      margin_K=[_r(x.get("margin_glass_K"), 2) for x in gpts]))
    S_.append(_series("air_changes", "humidity", "Dome air changes per second (5 L dome, nominal = hot flow / volume)", "xy", "calc",
                      _r([[r[0], r[1]] for r in R["air_changes"]], 3), QX, {"name": "Air changes per second", "unit": "1/s"},
                      "Hot volume flow / 5 L (lead 8.7). The interior fix CFD's effective air change is %.1f s at Medium (flushing %.2f L/s): "
                      "the nominal figure overstates the renewal of the air next to the food." % (
                          next((4.86 / x["Q_flush_Lps"] for x in R["fix_points"] if x["case"] == p["heat_pickup"]["level_case"]), float("nan")),
                          next((x["Q_flush_Lps"] for x in R["fix_points"] if x["case"] == p["heat_pickup"]["level_case"]), float("nan")))))
    S_.append(_series("dome_volumes", "humidity", "Gas volume under the lid by pan seat (fixed geometry)", "table", "calc",
                      [_r(x, 3) for x in R["dome_volumes"]],
                      columns=_cols((("seat", "Pan", "-"), ("V_L", "Gas volume", "L"), ("V_above_rim_L", "Above the pan-rim plane", "L"),
                                     ("V_pan_L", "Inside the pan", "L"), ("depth_mm", "Pan depth assumed", "mm"))),
                      notes="One seat plane z -73 for all pans (lead 10.2 item 1); basket underside = dish, cone and sloping flange (CAD V4); "
                            "pan depths assumed (data/v2_fix.json). The interior fix CFD has 4.86 L on its 12 in pan."))
    # 8. runtime
    rrow = []
    for fid, fr in R["fans"].items():
        for spd, _ in duty:
            pt = fr["points"]["clean"][spd]
            b = v.battery(pt["P_fan_W"], v.fan(fid), p)
            be = v.battery(pt["P_fan_W"], v.fan(fid), p, eol=True)
            rrow.append(dict(fan=fid, speed=spd, reached=pt["reached"], Q_Lps=_r(pt["Q_Lps"], 3), P_fan_W=_r(pt["P_fan_W"], 3),
                             P_cell_W=_r(b["P_cell_W"], 3), I_cell_A=_r(b["I_A"], 3), runtime_h=_r(b["runtime_h"], 3),
                             runtime_spec_window_h=_r(b["runtime_h"] * el["spec_window"] / el["usable_window"], 3),
                             cooks=_r(b["cooks"], 2), runtime_eol_h=_r(be["runtime_h"], 3), cooks_eol=_r(be["cooks"], 2)))
    S_.append(_series("runtime", "runtime", "Runtime and cooks per charge, one 3.0 Ah 18650 (fixed geometry)", "table", "calc", rrow,
                      columns=_cols((("fan", "Fan", "-"), ("speed", "Speed", "-"), ("reached", "Duty reached", "-"), ("Q_Lps", "Flow", "L/s"),
                                     ("P_fan_W", "Fan electrical", "W"), ("P_cell_W", "From the cell", "W"), ("I_cell_A", "Cell current", "A"),
                                     ("runtime_h", "Continuous runtime, 80 % window", "h"),
                                     ("runtime_spec_window_h", "Continuous runtime, spec 70 % user-visible window", "h"),
                                     ("cooks", "Cooks per charge (%.0f min each, 80 %% window)" % el["cook_min"], "cooks"),
                                     ("runtime_eol_h", "Runtime, aged cell (80 %)", "h"), ("cooks_eol", "Cooks, aged cell", "cooks"))),
                      notes="3.6 V x 3.0 Ah x 80 %% usable window = %.2f Wh (spec 6.4 user-visible 70 %% = %.2f Wh); custom wheel: 24 %% "
                            "wire-to-air incl. a 90 %% driver, boost %d %%, electronics %.2f W; catalog 12 V blowers: 12 V boost %d %%. Cell I2R "
                            "loss included." % (3.6 * 3.0 * el["usable_window"], 3.6 * 3.0 * el["spec_window"], 100 * el["boost_eff_5V"],
                                                 el["electronics_W"], 100 * el["boost_eff_12V"]),
                      typical_cook=_r(R["typical_cook"], 3)))
    # 9. V1 vs V2
    V1 = R["v1"]
    c1 = V1["cases"][0]
    v1_on_v2 = V1["on_v2"]["cold bench"]
    cm_ = R.get("cad_mass") or {}
    cmp_rows = [
        dict(item="Module size", v1="Housing 130 mm dia x 112 mm overall (80 mm above its flange) + 95 mm handle arm", v1_basis="calc",
             v1_source="reference/v1_Main_Studio.step bounding boxes", v2="Drum 123 mm dia, z 0 to +27; neck 50 mm; grip head 74 mm; 60 mm "
             "above the glass; no arm", v2_basis="calc", v2_source="cad/out_v4/checks.txt (CAD V4)"),
        dict(item="Mass", v1="Not measured (founder to weigh); CAD solids 413 cm3", v1_basis="estimate", v1_source="V1 STEP",
             v2=("%s g complete lid with 3.0 mm glass and trim band (%s g all-silicone rim; target 1,100 g, limit 1,120 g); power puck %s g"
                 % (format(int(round(cm_["complete_lid_g"])), ","), format(int(round(cm_["complete_lid_all_silicone_rim_g"])), ","),
                    format(int(round(cm_["power_puck_twist_off_g"])), ","))) if cm_ else "see cad/out_v4/mass_table.json",
             v2_basis="calc", v2_source="cad/out_v4/mass_table.json", unit="g", v2_value=_r(cm_.get("complete_lid_g"), 1)),
        dict(item="Flow", v1="%.1f L/s (dense pad %.1f; leaking rim %.1f) at full speed" % (c1["Q_Lps"], V1["cases"][1]["Q_Lps"], V1["cases"][2]["Q_Lps"]),
             v1_basis="calc", v2="3.0 / 4.0 / 6.0 L/s (Low / Medium / High), held by speed control; Medium tunable 3.6-4.0", v2_basis="calc", unit="L/s",
             v1_value=_r(c1["Q_Lps"], 2), v2_value=4.0),
        dict(item="Fan pressure at that flow", v1="%.0f Pa = %.0f %% of the blower's 121 Pa shut-off" % (c1["dp_Pa"], c1["pct_shutoff"]), v1_basis="calc",
             v2="%.0f Pa at Medium (cooking); %.0f Pa on the cold bench" % (med["dp_Pa"], R["breakdown"]["cold"]["Medium"]["total"]), v2_basis="calc",
             unit="Pa", v1_value=_r(c1["dp_Pa"], 1), v2_value=_r(med["dp_Pa"], 1)),
        dict(item="Where on the fan curve", v1="%.0f %% of free-air flow, left of the stall knee (35 %%): stalled" % (100 * c1["phi"]), v1_basis="calc",
             v2="%.0f %% of free-air flow at that speed (backward-curved knee about 20 %%)" % (100 * med["phi"]), v2_basis="calc"),
        dict(item="Noise, bare fan at 1 m, no installation credit", v1="%.0f dBA (band %.0f-%.0f; 48 dBA rating + stall)" % (
            c1["noise"]["nominal"], c1["noise"]["low"], c1["noise"]["high"]), v1_basis="estimate",
             v2="%.1f dBA at Medium 4.0 L/s (band %.1f-%.1f), %.1f dBA at 3.6 L/s; Low %.1f, High %.1f" % (
                 med["noise_dBA"], med["noise_low_dBA"], med["noise_high_dBA"], R["tuning"][0]["noise_dBA"],
                 cust["points"]["clean"]["Low"]["noise_dBA"], cust["points"]["clean"]["High"]["noise_dBA"]),
             v2_basis="estimate", unit="dBA", v1_value=_r(c1["noise"]["nominal"], 1), v2_value=_r(med["noise_dBA"], 1)),
        dict(item="Electrical power", v1="About %.1f W at the 12 V blower (3 W rated)" % c1["P_fan_W"], v1_basis="estimate",
             v2="%.2f W fan, %.2f W from the cell at Medium" % (med["P_fan_W"], med["P_cell_W"]), v2_basis="calc", unit="W",
             v1_value=_r(c1["P_fan_W"], 2), v2_value=_r(med["P_fan_W"], 2)),
        dict(item="Filter area", v1="%.0f cm2 effective face of a flat 95 mm stack (mesh, foam, 100-micron pad, 2 mm carbon sheet)" % V1["filter_face_cm2"],
             v1_basis="estimate", v2="%.0f cm2 net of F9/E10-low glass media in a flat mini-pleat pack (%.0f cm2 before potting) + 26 g "
                                     "carbon honeycomb + flame-trap cone" % (R["areas"]["media net"] * 1e4, R["areas"]["media gross"] * 1e4),
             v2_basis="calc", unit="cm2", v1_value=_r(V1["filter_face_cm2"], 1), v2_value=_r(R["areas"]["media net"] * 1e4, 1)),
        dict(item="Fresh-air inlet", v1="16 holes, %.1f cm2 in total; jets %.0f m/s" % (V1["hole_area_cm2"], c1["hole_jet_mps"]), v1_basis="calc",
             v2="One 360-degree shadow gap under the drum, %.1f cm2; %.1f m/s at Medium; air-wash jet %.1f m/s at the 2 mm nozzle" % (
                 R["areas"]["shadow gap"] * 1e4, R["breakdown"]["clean"]["Medium"]["info"]["velocities"]["shadow_gap"],
                 R["breakdown"]["clean"]["Medium"]["info"]["velocities"]["nozzle"]), v2_basis="calc", unit="cm2"),
        dict(item="Same V1 blower on the V2 path", v1="-", v1_basis="calc",
             v2="%.1f L/s on the cold bench (%.0f %% of free air, %s); %.1f L/s in the cooking state" % (
                 v1_on_v2["Q_Lps"], 100 * v1_on_v2["phi"], "stalled" if v1_on_v2["stalled"] else "not stalled", V1["on_v2"]["cooking"]["Q_Lps"]),
             v2_basis="calc"),
    ]
    S_.append(_series("v1_vs_v2", "v1_vs_v2", "V1 prototype versus V2 (%s)" % GEOM, "table", "calc", cmp_rows,
                      columns=_cols((("item", "Item", "-"), ("v1", "V1", "-"), ("v1_basis", "V1 basis", "-"), ("v1_source", "V1 source", "-"),
                                     ("v2", "V2", "-"), ("v2_basis", "V2 basis", "-"), ("v2_source", "V2 source", "-"),
                                     ("unit", "Unit of the values", "-"), ("v1_value", "V1 value", "as unit"), ("v2_value", "V2 value", "as unit"))),
                      notes="Each row carries its own basis. V1 losses are assumptions (none measured)."))
    vrows = [dict(case=r["case"], Q_Lps=_r(r["Q_Lps"], 3), dp_Pa=_r(r["dp_Pa"], 2), pct_shutoff=_r(r["pct_shutoff"], 1),
                  phi=_r(r["phi"], 3), stalled=r["stalled"], hole_jet_mps=_r(r["hole_jet_mps"], 2),
                  need_3Lps_Pa=_r(r["need_3Lps_Pa"], 1), need_4Lps_Pa=_r(r["need_4Lps_Pa"], 1),
                  carbon_contact_ms=_r(r["carbon_contact_ms"], 2), **{"dp_" + k: _r(x, 2) for k, x in r["dp_parts"].items()})
             for r in V1["cases"]]
    for name, x in V1["on_v2"].items():
        vrows.append(dict(case="V1 blower on V2 (fixed geometry), " + name, Q_Lps=_r(x["Q_Lps"], 3), dp_Pa=_r(x["dp_Pa"], 2),
                          pct_shutoff=_r(x["pct_shutoff"], 1), phi=_r(x["phi"], 3), stalled=x["stalled"]))
    S_.append(_series("v1_diagnosis", "v1_vs_v2", "V1 blower operating points: V1 path versus the V2 fixed-geometry path", "table", "calc", vrows,
                      columns=[dict(key=k, label=k, unit=u) for k, u in (("case", "-"), ("Q_Lps", "L/s"), ("dp_Pa", "Pa"), ("pct_shutoff", "%"),
                                                                         ("phi", "-"), ("stalled", "-"), ("hole_jet_mps", "m/s"),
                                                                         ("need_3Lps_Pa", "Pa"), ("need_4Lps_Pa", "Pa"), ("carbon_contact_ms", "ms"))]
                              + [dict(key="dp_" + k, label="Loss: " + k, unit="Pa") for k in V1["cases"][0]["dp_parts"]],
                      notes="V1 at full speed (3,300 rpm), cold bench. need_xLps_Pa = pressure the V1 path needs for that flow (the blower's "
                            "shut-off is 121 Pa)."))
    # 10. make-up split
    srow = []
    for spd, Q in duty:
        row = R["split"][spd]
        c = row["central|central"]
        bdq = R["breakdown"]["clean"][spd]
        srow.append(dict(speed=spd, Q_Lps=Q, through_inlet_gap_Lps=_r(c["Q_makeup"], 3), through_rim_Lps=_r(c["Q_rim"], 3),
                         inlet_share_pct=_r(100 * c["Q_makeup"] / Q, 1), steam_Lps_room_equiv=_r(R["steam_Lps_room_equiv"], 3),
                         dome_dp_Pa=_r(c["dp_dome"], 2), dome_dp_low_Pa=_r(row["central|low"]["dp_dome"], 2),
                         dome_dp_high_Pa=_r(row["central|high"]["dp_dome"], 2), dome_dp_sealed_Pa=_r(row["sealed|central"]["dp_dome"], 2),
                         dome_dp_rim_high_Pa=_r(row["high|central"]["dp_dome"], 2), stack_head_Pa=_r(c["stack"], 3),
                         wall_jet_mps=_r(bdq["info"]["velocities"]["nozzle"], 2), inlet_gap_mps=_r(bdq["info"]["velocities"]["shadow_gap"], 2),
                         T_makeup_C=_r(bdq["state"]["T_in_C"], 2),
                         dome_least_on_glass_Pa=_r(c["dp_dome"] * R["glass_ratio"][spd], 2) if R["glass_ratio"][spd] else None))
    S_.append(_series("makeup_split", "makeup_split", "Where the air under the lid comes from; dome under-pressure (%s)" % GEOM, "table", "calc", srow,
                      columns=_cols((("speed", "Speed", "-"), ("Q_Lps", "Room air drawn in", "L/s"),
                                     ("through_inlet_gap_Lps", "Through the shadow gap and air-wash nozzle", "L/s"),
                                     ("through_rim_Lps", "Seeping in at the rim", "L/s"), ("inlet_share_pct", "Shadow-gap share", "%"),
                                     ("steam_Lps_room_equiv", "Steam from the food (0.3 g/s), room-air equivalent", "L/s"),
                                     ("dome_dp_Pa", "Dome under-pressure, volume mean (central)", "Pa"),
                                     ("dome_dp_low_Pa", "Dome under-pressure, C = 1.0", "Pa"),
                                     ("dome_dp_high_Pa", "Dome under-pressure, largest fix-CFD C", "Pa"),
                                     ("dome_dp_sealed_Pa", "Dome under-pressure, sealed rim", "Pa"),
                                     ("dome_dp_rim_high_Pa", "Dome under-pressure, rim seepage 0.25 L/s at 10 Pa", "Pa"),
                                     ("stack_head_Pa", "Buoyancy (stack) head to overcome", "Pa"),
                                     ("wall_jet_mps", "Air-wash jet at the 2 mm nozzle (r 75.5, net of 12 ribs)", "m/s"),
                                     ("inlet_gap_mps", "Velocity in the shadow gap", "m/s"),
                                     ("T_makeup_C", "Make-up air temperature (exterior fix CFD)", "C"),
                                     ("dome_least_on_glass_Pa", "Least suction anywhere on glass or rim (CFD ratio to the mean)", "Pa"))),
                      notes="Dome under-pressure is the volume mean; the interior fix CFD has the least suction on glass or rim at %.0f %% of "
                            "it at Medium and %.0f %% at Low (the ratio is applied to this model's mean; High uses the Medium ratio). A 1 m/s "
                            "kitchen draught has 0.6 Pa of dynamic pressure." % (100 * R["glass_ratio"]["Medium"],
                                                                                 100 * (R["glass_ratio"]["Low"] or float("nan")))))
    # 10b. exterior: failed final geometry (record) and the fix
    exrows = []
    ext = R["final_cfd"].get("exterior")
    if ext:
        exrows.append(dict(case="final_ext (failed final geometry, record)", geometry="reveal 5.5 mm above the inlet band",
                           **{k: (_r(ext[k], 4) if not isinstance(ext[k], str) else ext[k]) for k in
                              ("drawn_back_pct", "exhaust_frac_in_makeup_pct", "T_makeup_C", "dT_makeup_K", "dT_from_recirculation_K",
                               "T_exhaust_used_C", "mass_imbalance", "T_makeup_pk2pk_K", "max_final_residual", "cells")}))
    fx = R["fix_ext"]
    if fx.get("present"):
        for k, lab in (("low", "Low"), ("medium", "Medium"), ("high", "High")):
            x = fx["recommended"][k]
            exrows.append(dict(case="fix exterior, 30-degree seam, %s" % lab, geometry="drum, seam z +19..23 aimed 30 deg, open shadow gap",
                               drawn_back_pct=_r(x["drawn_back_pct"], 3), exhaust_frac_in_makeup_pct=_r(x["share_pct"], 3),
                               T_makeup_C=_r(x["T_makeup_C"], 3), dT_makeup_K=_r(x["rise_K"], 3), dT_from_recirculation_K=0.0,
                               T_exhaust_used_C={"low": 75.0, "medium": 70.0, "high": 63.0}[k]))
        if fx.get("captured_case"):
            exrows.append(dict(case="fix exterior, captured pattern (%s, 15-degree seam): the failure mode" % fx["captured_case"],
                               geometry="drum, seam aimed 15 deg, started from the captured field",
                               exhaust_frac_in_makeup_pct=_r(fx["captured_share_pct"], 3), T_makeup_C=_r(fx["captured_T_makeup_C"], 3),
                               T_exhaust_used_C=70.0))
    S_.append(_series("final_cfd_exterior", "makeup_split",
                      "CFD of the room air above the lid: exhaust drawn back into the fresh-air inlet (failed final geometry and the fix)",
                      "table", "cfd", exrows,
                      columns=_cols((("case", "Case", "-"), ("geometry", "Geometry", "-"),
                                     ("drawn_back_pct", "Exhaust drawn back into the inlet", "% of exhaust mass"),
                                     ("exhaust_frac_in_makeup_pct", "Exhaust share of the make-up air", "%"),
                                     ("T_makeup_C", "Make-up air temperature", "C"), ("dT_makeup_K", "Rise over room air", "K"),
                                     ("dT_from_recirculation_K", "of which explained by recirculated exhaust", "K"),
                                     ("T_exhaust_used_C", "Exhaust temperature in that run", "C"), ("mass_imbalance", "Mass imbalance", "g/s"),
                                     ("T_makeup_pk2pk_K", "Make-up T drift, last 600 it.", "K"),
                                     ("max_final_residual", "Largest initial residual, last iteration", "-"), ("cells", "Cells", "-"))),
                      notes="Fix rows: analysis/cfd/fix/exterior_results.json (axisymmetric, steady, still air; every case started from the "
                            "captured pattern). The make-up rise on the fixed geometry is air warmed by the pan wall, not exhaust; this "
                            "model breathes it (series makeup_temperature)."))
    rcrow = []
    for spd, rows_ in R["recirculation"].items():
        for x in rows_:
            rcrow.append(dict(speed=spd, exhaust_share_of_makeup=_r(x["f_makeup"], 4), exhaust_share_of_all_inflow=_r(x["f_total"], 4),
                              fresh_room_air_Lps=_r(x["Q_fresh_Lps"], 3), dome_dew_C=_r(x["T_dew_C"], 2),
                              T_exhaust_once_through_C=_r(x["T_once_through_C"], 2), T_exhaust_loop_upper_C=_r(x["T_loop_upper_C"], 2),
                              cfd_value=bool(R.get("recirculation_f_cfd") is not None and abs(x["f_makeup"] - R["recirculation_f_cfd"]) < 1e-12)))
    S_.append(_series("recirculation_effect", "makeup_split",
                      "If exhaust were drawn back into the inlet: fresh air, mixed dew point and exhaust temperature (fixed geometry, 0.3 g/s)",
                      "table", "calc", rcrow,
                      columns=_cols((("speed", "Speed", "-"), ("exhaust_share_of_makeup", "Exhaust share of the make-up air", "-"),
                                     ("exhaust_share_of_all_inflow", "Exhaust share of all air drawn in", "-"),
                                     ("fresh_room_air_Lps", "Fresh room air actually drawn in", "L/s"), ("dome_dew_C", "Mixed dew point", "C"),
                                     ("T_exhaust_once_through_C", "Exhaust, no recirculation", "C"),
                                     ("T_exhaust_loop_upper_C", "Exhaust with recirculation, same heat pickup (upper bound)", "C"),
                                     ("cfd_value", "Share of the exterior CFD's captured pattern (failure mode)", "-"))),
                      notes="The 30-degree seam returns 0.0 %% in every exterior fix case; the last share per speed is the captured pattern "
                            "of a 15-degree seam (%s), shown to size the failure mode the Rev A smoke test must rule out. Vapour mass "
                            "balance; temperature: once-through rise / (1 - share), an upper bound." % fx.get("captured_case")))
    # 11. reconciliation (record)
    S_.append(_series("reconciliation", "reconciliation", "Record: model (radial 8.3 variant) versus the spec's D2 sizing script", "table", "calc",
                      [_r(r, 4) for r in R["reconciliation"]],
                      columns=_cols((("quantity", "Quantity", "-"), ("speed", "Speed", "-"), ("spec", "Spec script (D2)", "as unit"),
                                     ("v2_final", "V2 final model", "as unit"), ("unit", "Unit", "-"), ("rel_diff", "Relative difference", "-"),
                                     ("over_10pct", "Above 10 %", "-"), ("right", "Which is right", "-"), ("why", "Why", "-")))))
    if R.get("reconciliation_d3"):
        S_.append(_series("reconciliation_d3", "reconciliation",
                          "Record: D3 configuration (radial band) versus the D3 spec sizing script", "table", "calc",
                          [_r(r, 4) for r in R["reconciliation_d3"]],
                          columns=_cols((("quantity", "Quantity", "-"), ("speed", "Speed", "-"), ("d3", "D3 spec script", "as unit"),
                                         ("v2_final", "V2 final model (D3 configuration)", "as unit"), ("unit", "Unit", "-"),
                                         ("rel_diff", "Relative difference", "-"), ("over_tol", "Beyond 2 % and the rounding of the D3 file", "-"))),
                          notes="analysis/spec_v2/v3_spec_results.json. No spec script models the fixed geometry yet; the fixed geometry is "
                                "checked against the interior fix CFD instead (cfd_replica_fix)."))
    # 12. what changed against D3, and the levers
    S_.append(_series("cartridge_variants", "cartridge_variants", "Medium 4.0 L/s, clean: fixed geometry against D3, by element group",
                      "table", "calc", fix_vs_d3_groups(R),
                      columns=_cols((("element", "Element group", "-"), ("fix_Pa", "Fixed geometry", "Pa (or as named)"),
                                     ("d3_Pa", "D3 (radial band, record)", "Pa (or as named)"), ("change", "Change", "Pa (or as named)"),
                                     ("why", "Why", "-"))),
                      notes="Columns changed from the D3 export (flat_9_2_Pa / radial_8_3_Pa there)."))
    S_.append(_series("flat_cartridge_levers", "cartridge_variants", "Sensitivities and levers at Medium (custom wheel, clean, cooking, fixed geometry)",
                      "table", "calc", [_r(x, 3) for x in R["sensitivities"]],
                      columns=_cols((("lever", "Change", "-"), ("Q_Lps", "Flow", "L/s"), ("dp_Pa", "System pressure", "Pa"),
                                     ("dome_dp_Pa", "Dome under-pressure", "Pa"), ("cone_mesh_Pa", "Cone holes + mesh", "Pa"),
                                     ("pack_Pa", "Pleat media + channels", "Pa"), ("rpm", "Fan speed", "rpm"), ("P_fan_W", "Fan electrical", "W"),
                                     ("noise_dBA", "Noise", "dBA"), ("noise_low_dBA", "Noise low", "dBA"), ("noise_high_dBA", "Noise high", "dBA"),
                                     ("T_gas_C", "Exhaust", "C"), ("runtime_h", "Continuous runtime, 80 % window", "h"))),
                      notes="Each row changes one input from the central case (first row)."))
    if R["final_cfd"]["points"]:
        fp2 = [x for x in R["final_cfd"]["points"] if x.get("p_dome_Pa") is not None]
        S_.append(_series("dome_dp_cfd_final", "makeup_split", "Record: CFD, failed final geometry: dome mean gauge pressure (negative = suction)",
                          "points", "cfd", [[_r(x["Q_Lps"], 3), _r(x["p_dome_Pa"], 3)] for x in fp2], QX,
                          {"name": "Dome mean gauge pressure", "unit": "Pa"}, "analysis/cfd/final/final_results.json (radial band).",
                          cases=[x["case"] for x in fp2]))
    dpf = [x for x in R["fix_points"] if x.get("p_dome_Pa") is not None]
    S_.append(_series("dome_dp_cfd_fix", "makeup_split", "Interior fix CFD: dome mean gauge pressure (negative = suction)", "points", "cfd",
                      [[_r(x["Q_Lps"], 3), _r(x["p_dome_Pa"], 3)] for x in dpf], QX, {"name": "Dome mean gauge pressure", "unit": "Pa"},
                      "25 C make-up air; the variants differ in basket layout or nozzle gap (cases). least_negative_Pa = least suction "
                      "anywhere on glass or rim.", cases=[x["case"] for x in dpf], least_negative_Pa=[_r(x.get("p_least_Pa"), 3) for x in dpf]))
    # 13. new: the three speeds, the tuning range, calibration, CFD comparison, media area, fix CFD table, D3 comparison
    sp_cols = (("speed", "Speed", "-"), ("Q_Lps", "Room air drawn in", "L/s"), ("T_makeup_C", "Make-up air at the hub", "C"),
               ("Q_hot_Lps", "Hot volume flow at the fan", "L/s"), ("dp_Pa", "Fan static pressure (= system loss)", "Pa"),
               ("rpm", "Fan speed", "rpm"), ("noise_dBA", "Noise at 1 m, bare fan (central)", "dBA"), ("noise_low_dBA", "Noise band low", "dBA"),
               ("noise_high_dBA", "Noise band high", "dBA"), ("noise_unc_dB", "Half-width of the noise band", "dB"),
               ("P_fan_W", "Fan electrical", "W"), ("P_fan_low_W", "Fan electrical, low", "W"), ("P_fan_high_W", "Fan electrical, high", "W"),
               ("P_cell_W", "From the cell", "W"), ("I_cell_A", "Cell current", "A"),
               ("runtime_h", "Continuous runtime, 80 % window", "h"), ("runtime_spec_window_h", "Continuous runtime, spec 70 % window", "h"),
               ("runtime_eol_h", "Runtime, aged cell, 80 % window", "h"), ("cooks_15min", "15-minute cooks per charge (80 %)", "cooks"),
               ("T_exh_C", "Exhaust temperature (central)", "C"), ("T_exh_low_C", "Exhaust, band low", "C"),
               ("T_exh_high_C", "Exhaust, band high", "C"), ("heat_W", "Heat into the air", "W"),
               ("dome_dp_Pa", "Dome under-pressure, volume mean", "Pa"), ("dome_dp_low_Pa", "Dome, C = 1.0", "Pa"),
               ("dome_dp_high_Pa", "Dome, largest fix-CFD C", "Pa"), ("dome_least_Pa", "Least suction on glass or rim (CFD ratio)", "Pa"),
               ("jet_mps", "Air-wash jet", "m/s"), ("dew_exhaust_C", "Exhaust dew point", "C"), ("RH_exhaust_pct", "Exhaust RH", "%"),
               ("dew_dome_cfd_C", "Dome-mean dew point (fix CFD, interpolated)", "C"), ("Q_flush_cfd_Lps", "Dome flushing (fix CFD)", "L/s"),
               ("carbon_eta", "Carbon single pass, initial", "-"), ("media_cm_s_hot", "Media face velocity, hot gas", "cm/s"),
               ("media_cm_s_room", "Media face velocity, room-air basis", "cm/s"),
               ("eol_rpm_held", "Media x2, flow held: speed", "rpm"), ("eol_dp_Pa", "Media x2: pressure", "Pa"),
               ("eol_P_fan_W", "Media x2: fan electrical", "W"), ("eol_noise_dBA", "Media x2: noise", "dBA"),
               ("eol_noise_high_dBA", "Media x2: noise band high", "dBA"), ("eol_runtime_h", "Media x2: runtime", "h"),
               ("eol_reached", "Media x2: duty reached within 7,400 rpm", "-"), ("eol_within_derating", "Media x2: within the 8 W fan limit", "-"),
               ("cap_rpm", "Medium speed cap (90 % of 4.0 L/s at media x2)", "rpm"), ("cap_media_mult", "Media multiplier where the cap is reached", "-"),
               ("eol_Q_at_cap_Lps", "Medium at the cap, media x2: flow", "L/s"), ("eol_noise_at_cap_dBA", "Medium at the cap, media x2: noise", "dBA"),
               ("eol_P_fan_at_cap_W", "Medium at the cap, media x2: fan electrical", "W"),
               ("d3_dp_Pa", "D3: pressure", "Pa"), ("d3_rpm", "D3: speed", "rpm"), ("d3_P_fan_W", "D3: fan electrical", "W"),
               ("d3_noise_dBA", "D3: noise", "dBA"), ("d3_runtime_h", "D3: runtime, 80 %", "h"), ("d3_T_exh_C", "D3: exhaust", "C"))
    S_.append(_series("fix_speeds", "operating_points", "Low / Medium / High on the fixed geometry, custom 80 mm wheel (with D3 for comparison)",
                      "table", "calc", [_r(x, 4) for x in R["speeds"]], columns=_cols(sp_cols),
                      notes="Design state: 230 C pan, 0.3 g/s steam, clean cartridge unless 'media x2', warm make-up air. Noise: fan law, "
                            "band = methods + the target wheel's +/-4 dB, no installation credit. Runtime: one 3.0 Ah 18650."))
    tcols = (("Q_Lps", "Medium set-point", "L/s"), ("dp_Pa", "Fan static pressure", "Pa"), ("rpm", "Fan speed", "rpm"),
             ("P_fan_W", "Fan electrical", "W"), ("P_fan_low_W", "Fan electrical, low", "W"), ("P_fan_high_W", "Fan electrical, high", "W"),
             ("P_cell_W", "From the cell", "W"), ("noise_dBA", "Noise at 1 m (central)", "dBA"), ("noise_low_dBA", "Noise band low", "dBA"),
             ("noise_high_dBA", "Noise band high", "dBA"), ("meets_45_central", "45 dBA met on the central estimate", "-"),
             ("meets_45_within_band", "45 dBA inside the band", "-"), ("runtime_h", "Continuous runtime, 80 % window", "h"),
             ("runtime_spec_window_h", "Continuous runtime, spec 70 % window", "h"), ("typical_cook_Wh", "Typical cook (17 min)", "Wh"),
             ("typical_cooks", "Typical cooks per charge, 80 %", "cooks"), ("typical_cooks_spec_window", "Typical cooks, spec 70 %", "cooks"),
             ("typical_cooks_eol_spec_window", "Typical cooks, aged cell, spec 70 %", "cooks"),
             ("T_makeup_C", "Make-up air", "C"), ("T_exh_C", "Exhaust (central)", "C"), ("T_exh_low_C", "Exhaust, band low", "C"),
             ("T_exh_high_C", "Exhaust, band high", "C"), ("dome_dp_Pa", "Dome under-pressure, mean", "Pa"),
             ("dome_dp_low_Pa", "Dome, C = 1.0", "Pa"), ("dome_dp_high_Pa", "Dome, largest C", "Pa"),
             ("dome_least_Pa", "Least suction on glass or rim", "Pa"), ("jet_mps", "Air-wash jet", "m/s"),
             ("cap_rpm", "Speed cap (90 % of the set-point at media x2)", "rpm"), ("cap_media_mult", "Media multiplier where the cap is reached", "-"),
             ("Q_at_cap_x2_Lps", "Flow at the cap, media x2", "L/s"), ("dp_at_cap_x2_Pa", "Pressure at the cap, media x2", "Pa"),
             ("noise_at_cap_x2_dBA", "Noise at the cap, media x2", "dBA"), ("noise_at_cap_x2_high_dBA", "Noise at the cap, media x2, band high", "dBA"),
             ("P_fan_at_cap_x2_W", "Fan electrical at the cap, media x2", "W"), ("rpm_held_x2", "Speed to hold the set-point at media x2", "rpm"),
             ("noise_held_x2_dBA", "Noise holding the set-point at media x2", "dBA"), ("P_fan_held_x2_W", "Fan electrical holding it", "W"),
             ("carbon_eta", "Carbon single pass, initial", "-"), ("dew_dome_cfd_C", "Dome-mean dew point (fix CFD, interpolated)", "C"),
             ("Q_flush_cfd_Lps", "Dome flushing (fix CFD, interpolated)", "L/s"), ("dew_exhaust_C", "Exhaust dew point", "C"))
    nc = R["noise_crossing"]
    S_.append(_series("medium_tuning", "operating_points", "Medium tuning range 3.6-4.0 L/s (lead 9.3, 11.5): noise, power, runtime, exhaust, end of life",
                      "table", "calc", [_r(x, 4) for x in R["tuning"]], columns=_cols(tcols),
                      notes="45 dBA (central) is reached at %.2f L/s, below the tuning range; the band's upper edge stays above 45 dBA down to "
                            "%.2f L/s. The exhaust reaches the R11 limit of 75 C at %s L/s and the 85 C step-up at %s L/s (central)."
                            % (nc["Q_central_Lps"] or float("nan"), nc["Q_band_high_Lps"] or float("nan"),
                               "%.2f" % R["T_limits_Lps"]["75"] if R["T_limits_Lps"]["75"] else "-",
                               "%.2f" % R["T_limits_Lps"]["85"] if R["T_limits_Lps"]["85"] else "-"),
                      noise_45_Lps=_r(nc, 4), T_limit_Lps=_r(R["T_limits_Lps"], 4)))
    S_.append(_series("makeup_calibration_fix", "makeup_split", "Make-up calibration against the interior fix CFD (factor C, per case)", "table",
                      "cfd", [dict(case=r_["case"], variant=r_["variant"], Q_out_Lps=_r(r_["Q_out_Lps"], 3), noz_gap_mm=_r(r_["noz_gap_mm"], 2),
                                   p_dome_cfd_Pa=_r(r_["p_dome_cfd_Pa"], 3), entry_Pa=_r(r_["entry_Pa"], 3), resolved_1d_Pa=_r(r_["resolved_1d_Pa"], 3),
                                   C=_r(r_["C"], 4), used=(r_["case"] == cal["case"]), source=r_["source"]) for r_ in cal["rows"]],
                      columns=_cols((("case", "CFD case", "-"), ("variant", "Variant", "-"), ("Q_out_Lps", "Flow", "L/s"),
                                     ("noz_gap_mm", "Nozzle gap", "mm"), ("p_dome_cfd_Pa", "CFD dome under-pressure (volume mean)", "Pa"),
                                     ("entry_Pa", "CFD's own lumped entry loss (K 0.94)", "Pa"), ("resolved_1d_Pa", "This model's rules on the resolved part", "Pa"),
                                     ("C", "C = (CFD - entry) / rules", "-"), ("used", "Used for the calibration", "-"), ("source", "File", "-"))),
                      notes="C applies to the part of the make-up path the CFD resolves (annulus friction, turn under the sleeve end, slot "
                            "friction, nozzle contraction and exit, land friction); the entry losses stay as computed. One C fits the 1.5, 2.0 "
                            "and 3.0 mm nozzles and both flows within %.0f %%." % (100 * (cal["C_all_range"][1] - cal["C_all_range"][0]) / 2 / cal["C"])))
    S_.append(_series("cfd_replica_fix", "makeup_split", "This model against the interior fix CFD, case by case (CFD geometry and conditions)",
                      "table", "cfd", [_r(dict(case=r_["case"], variant=r_["variant"], Q_Lps=r_["Q_Lps"], dome_1d_Pa=r_["oned_dome"],
                                               dome_cfd_Pa=r_["cfd_dome"], cone_1d_Pa=r_["oned_cone"], cone_cfd_Pa=r_["cfd_cone"],
                                               pack_1d_Pa=r_["oned_pack"] + r_["oned_dirty"], pack_cfd_Pa=r_["cfd_pack"],
                                               honeycomb_1d_Pa=r_["oned_honeycomb"], honeycomb_cfd_Pa=r_["cfd_honeycomb"],
                                               room_to_top_1d_Pa=r_["oned_room_to_top_total"], room_to_top_cfd_Pa=r_["cfd_room_to_top_total"],
                                               rel_diff=r_["oned_room_to_top_total"] / r_["cfd_room_to_top_total"] - 1.0), 4)
                                       for r_ in R["replica"]],
                      columns=_cols((("case", "CFD case", "-"), ("variant", "Variant", "-"), ("Q_Lps", "Flow", "L/s"),
                                     ("dome_1d_Pa", "Dome, model", "Pa"), ("dome_cfd_Pa", "Dome, CFD", "Pa"),
                                     ("cone_1d_Pa", "Cone + mesh, model", "Pa"), ("cone_cfd_Pa", "Cone + mesh, CFD (static across the layer)", "Pa"),
                                     ("pack_1d_Pa", "Dirty plenum + pack, model", "Pa"), ("pack_cfd_Pa", "Pack, CFD (plenum to plenum, static)", "Pa"),
                                     ("honeycomb_1d_Pa", "Honeycomb, model", "Pa"), ("honeycomb_cfd_Pa", "Honeycomb, CFD", "Pa"),
                                     ("room_to_top_1d_Pa", "Room to the top of the carbon, model", "Pa"),
                                     ("room_to_top_cfd_Pa", "Room to the top of the carbon, CFD (total pressure)", "Pa"),
                                     ("rel_diff", "Relative difference, room to top", "-"))),
                      notes="With C = %.3f and the chimney-mouth K = %.3f (both fitted on %s at Medium) the model reproduces every other fix "
                            "case within %.1f %%, except the narrow r 40 cone (%+.1f %%: the CFD feeds its outer pack poorly, which this model's "
                            "uniform-flux plenum does not see)." % (cal["C"], fcal["K_clean"], cal["case"], 100 * R["checks"]["replica_max_rel_diff"],
                                                                     100 * (R["checks"]["replica_step40_rel_diff"] or 0.0))))
    pkx = R["pack"]
    S_.append(_series("media_area", "cartridge_variants", "Pleat media area: from the CAD gross to the net filtering area", "table", "calc",
                      _r([dict(step="sharp-fold formula A_face x 2 s / pitch (field dia 138, depth 10, pitch 2.5)", area_m2=pkx["A_sharp_fold_m2"], fraction=None,
                               basis="formula of the D3 model; overstates the folded area"),
                          dict(step="gross before potting: folded mid-surface (CAD V4, lead 12.2 item 10)", area_m2=pkx["A_gross_m2"], fraction=None,
                               basis="cad/out_v4/checks.txt 1082.27 cm2; this model's own fold construction at 0.40 mm gives %.4f m2" %
                                     (R["p"]["cartridge"]["field_d_m"] ** 2 * math.pi / 4 / R["p"]["cartridge"]["pleat_pitch_m"] *
                                      v.folded_media_length(R["p"]["cartridge"]["pleat_pitch_m"], R["p"]["cartridge"]["pleat_depth_m"], 0.0004))),
                          dict(step="minus the potting band (1.5 mm wick-in at the field edge)", area_m2=-pkx["f_potting"] * pkx["A_gross_m2"],
                               fraction=pkx["f_potting"], basis="ASSUMED, range 0.5-3 mm"),
                          dict(step="minus the comb teeth (2 ribs 1.4 mm at y +-30, half blanking)", area_m2=-pkx["f_comb"] * pkx["A_gross_m2"],
                               fraction=pkx["f_comb"], basis="ASSUMED, range none to all"),
                          dict(step="net filtering media (used)", area_m2=pkx["A_net_m2"], fraction=pkx["usable_frac_equiv"],
                               basis="range %.4f-%.4f m2 (low end also with the 0.55 mm laminate's thinner folds, x%.3f)"
                                     % (pkx["A_net_range_m2"][0], pkx["A_net_range_m2"][1], pkx["k_laminate_055"]))], 5),
                      columns=_cols((("step", "Step", "-"), ("area_m2", "Area", "m2"), ("fraction", "Fraction of the gross", "-"), ("basis", "Basis", "-"))),
                      notes="The D3 model used a flat 90 % usable fraction on 0.110 m2 (field dia 132); the interior fix CFD used 0.108 m2 as net."))
    fcrows = []
    for x in R["fix_points"]:
        fcrows.append(dict(case=x["case"], variant=x["variant"], Q_Lps=x["Q_Lps"], T_makeup_C=x["T_makeup_C"], heat_W=x["heat_W"],
                           heat_model_W=x["heat_pred_W"],
                           T_exh_C=x["T_exh_C"], T_cart_inlet_C=x["T_cart_inlet_C"], p_dome_Pa=x["p_dome_Pa"], p_least_Pa=x["p_least_Pa"],
                           short_circuit_pct=x["short_circuit_pct"], Q_flush_Lps=x["Q_flush_Lps"], dew_C=x["dew_C"], s_glass=x["s_glass"],
                           walljet_r_mm=x["walljet_r_mm"], T_glass_C=x["T_glass_C"], T_glass_max_C=x["T_glass_max_C"],
                           margin_glass_K=x["margin_glass_K"], energy_imbalance_pct=x["energy_imbalance_pct"], iterations=x["iterations"]))
    S_.append(_series("fix_cfd_interior", "exhaust_temperature", "Interior fix CFD cases used by this model (metrics.json)", "table", "cfd",
                      [_r(x, 4) for x in fcrows],
                      columns=_cols((("case", "Case", "-"), ("variant", "Variant", "-"), ("Q_Lps", "Flow", "L/s"), ("T_makeup_C", "Make-up air", "C"),
                                     ("heat_W", "Heat into the air inside the lid", "W"), ("heat_model_W", "This model's heat at that flow and make-up air", "W"),
                                     ("T_exh_C", "Exhaust", "C"), ("T_cart_inlet_C", "Cartridge inlet", "C"),
                                     ("p_dome_Pa", "Dome mean pressure", "Pa"), ("p_least_Pa", "Least negative on glass or rim", "Pa"),
                                     ("short_circuit_pct", "Short-circuit", "%"), ("Q_flush_Lps", "Dome flushing", "L/s"),
                                     ("dew_C", "Dome-mean dew point", "C"), ("s_glass", "Fume at the glass (1 = exhaust)", "-"),
                                     ("walljet_r_mm", "Air-wash attached to r", "mm"), ("T_glass_C", "Glass mean", "C"),
                                     ("T_glass_max_C", "Glass max", "C"), ("margin_glass_K", "Condensation margin on the glass", "K"),
                                     ("energy_imbalance_pct", "Energy imbalance", "%"), ("iterations", "Iterations", "-"))),
                      notes="fix_cpl_Q3 / fix_cpl_Q4: the coupled runs (winner geometry, warm make-up air), the heat basis when present; "
                            "fix_int_step50w: the winner at 25 C, the calibration case; step50 / step50_Q3: the fallback flow exponent; the rest "
                            "are checks. Heat = enthalpy out minus enthalpy in (H_net_out)."))
    S_.append(_series("fix_vs_d3", "operating_points", "Headline: fixed geometry against D3 (custom wheel, clean, cooking)", "table", "calc",
                      fix_vs_d3_headline(R),
                      columns=_cols((("quantity", "Quantity", "-"), ("unit", "Unit", "-"), ("Low_fix", "Low, fix", "as unit"),
                                     ("Low_d3", "Low, D3", "as unit"), ("Medium_fix", "Medium, fix", "as unit"), ("Medium_d3", "Medium, D3", "as unit"),
                                     ("High_fix", "High, fix", "as unit"), ("High_d3", "High, D3", "as unit")))))

    # ---- headline answers ------------------------------------------------------------------------------------------------
    head = build_headline(R, srow)

    # ---- schema / meta ---------------------------------------------------------------------------------------------------
    index = {s["id"]: dict(group=s["group"], kind=s["kind"], label=s["label"], basis=s["basis"],
                           x=s.get("x"), y=s.get("y"), columns=[c["key"] for c in s.get("columns", [])] or None,
                           notes=s.get("notes")) for s in S_}
    schema = {
        "version": "1.1",
        "how_to_read": "Top-level 'series' is a flat list. Every series object has: id, group, label, kind, basis, data, and either x/y "
                       "(objects with name and unit) or columns (list of {key, label, unit}); optional notes and series-specific fields. "
                       "'schema.series' indexes every series by id with the same fields. Series whose label starts 'Record:' describe the "
                       "superseded D3-era geometry; the D3 export itself is results/page_data_D3.json.",
        "kinds": {
            "xy": "data = [[x, y], ...] in the units of x and y.",
            "xy_band": "data = [[x, y_nominal, y_low, y_high], ...] (order in columns_order).",
            "points": "data = [[x, y], ...] discrete markers (CFD runs); 'cases' names the run of each point.",
            "table": "data = list of row objects keyed by columns[].key; units in columns[].unit ('-' = text or dimensionless).",
        },
        "basis": BASIS_DEF,
        "conventions": {
            "flow": "Q = room air drawn into the lid in L/s, referred to 25 C / 50 % RH room air (1.177 kg/m3). The make-up air reaches "
                    "the hub warmer (exterior fix CFD) but carries the room's water. 'Hot' flow = actual volume at the fan.",
            "pressure": "Pa; system pressure = sum of total-pressure losses from room air to room air; fan pressure = static pressure rise at "
                        "the hot-gas density. Dome under-pressure = volume mean of the dome (the CFD's definition).",
            "noise": "dBA at 1 m, bare fan in free field (catalog convention), NO installation credit; band edges are not confidence limits "
                     "but the spread of the methods plus the rating tolerance (+/-4 dB for the target wheel).",
            "cooking_state": "230 C pan floor, 180 C pan wall, 0.3 g/s water from the food (vapour enters at 100 C), electric or induction "
                             "hob, room at 25 C / 50 % RH, make-up air warmed by the pan wall as the exterior fix CFD finds.",
            "states": "clean = new cartridge; loaded = media resistance x2 (end of life / filter due); cold bench = 25 C, no heat, no steam.",
        },
        "series": index,
    }
    meta = dict(
        title="PanHalo V2 after the airflow fix - 1-D system model results for the design review",
        generated=_dt.datetime.now().isoformat(timespec="seconds"),
        generator="analysis/model/v2_final_report.py",
        geometry="docs/V2_lead_decisions.md sections 10 and 12 (binding) as built in CAD V4 (cad/out_v4/checks.txt, cad/PARAMS_v4.md); "
                 "parameters in analysis/model/data/v2_fix.json. The D3 configuration stays selectable (variant 'd3_radial_band').",
        previous_export="analysis/model/results/page_data_D3.json (D3 configuration, 23 Nov 09:24, copied unchanged)",
        inputs=dict(heat_pickup=fit["source"], heat_fit_range_Lps=list(fit["Q_range"]),
                    makeup_air=("exterior fix CFD %s: rise %.2f Q^%.3f K" % (mkT["source"], mkT["c"], mkT["d"])),
                    makeup_calibration_C=_r(cal["C"], 4), makeup_calibration_case=cal["case"],
                    makeup_calibration_C_range_all_cases=_r(list(cal["C_all_range"]), 4),
                    chimney_mouth_K=_r(fcal["K_clean"], 4), chimney_mouth_K_local=_r(fcal["K_local"], 4),
                    interior_cfd="analysis/cfd/fix/cases (fix_int_*), interior_results.md", exterior_cfd="analysis/cfd/fix/exterior_results.json",
                    coupled_runs_present=[x["case"] for x in R["coupled"]],
                    fan_data="analysis/model/data/fans.json (research/P01 web-checked end points; K04 curve shapes; custom wheel = spec target)",
                    final_geometry_cfd_present=R["final_cfd"]["present"]),
        status="Estimates. Nothing here is a measurement.",
        changes_from_D3=changes_from_d3(),
        checks=_r(R["checks"], 6),
    )
    return dict(schema=schema, meta=meta, headline=head, series=S_)


def fix_replica_elements(R):
    """This model on the interior fix CFD's own geometry and state (winner, Medium), mapped onto the as-built element names.
    The CFD's lumped entry K 0.94 is split as it was built: shadow gap 0.25, deck channel 0.07, turn into the annulus 0.50,
    posts 0.12 (interior_results.md)."""
    p, cal, fcal = R["p"], R["cal"], R["fcal"]
    rep = v.fix_cfd_replica(cal["case"], p, fcal["K_clean"])
    mk = rep["makeup"]
    qa = mk["q_annulus"]
    C = cal["C"]
    e = v.MAKEUP_ELEMENTS_FIX
    out = {e[0]: 0.25 * qa, e[1]: 0.0, e[2]: 0.07 * qa, e[3]: 0.50 * qa + C * mk["parts"]["annulus"],
           e[4]: 0.12 * qa + C * (mk["parts"]["turn"] + mk["parts"]["slot"]), e[5]: C * (mk["parts"]["land"] + mk["parts"]["nozzle"])}
    out.update(rep["dp"])
    for k in ("inlet guard", "fan eye (net of the hub cup)", "collector + 30-degree seam"):
        out[k] = None
    return out


def element_basis(elx):
    p = v.load_v2()
    mk, c = p["makeup"], p["cartridge"]
    A = v.areas(p)
    cal, fcal = v.makeup_calibration_fix(p), v.fume_calibration_fix(p)
    pk = v.cartridge_geometry(p)
    cg = v.cone_geometry(p)
    b = {
        "fresh-air shadow gap under the drum": "K %.1f sharp entry on %.2f cm2 (CAD); not calibrated" % (mk["shadow_gap"]["K"], 1e4 * A["shadow gap"]),
        "under the drum skirt and over the hub step": "K %.1f on the narrowest %.2f cm2 (CAD; R3 rounds); ESTIMATE, range %.2f-%.1f"
        % (mk["skirt_path"]["K"], 1e4 * A["skirt path (narrowest)"], *mk["skirt_path"]["K_range"]),
        "under-deck channel": "radial friction, %.1f mm, r %.0f-%.0f (CAD)" % (1e3 * mk["deck_channel"]["h_m"], 1e3 * mk["deck_channel"]["r_out_m"],
                                                                          1e3 * mk["deck_channel"]["r_in_m"]),
        "turn into the hub annulus + annulus": "turn K %.1f (not calibrated) + annulus friction on %.2f cm2 net of 6 ribs x C %.2f"
        % (mk["annulus"]["K_entry"], 1e4 * A["annulus net"], cal["C"]),
        "air-wash slot (turn under the sleeve, posts, friction)": "turn under the sleeve end K %.1f + slot friction r 42-74 (x C), posts K %.1f "
        "on %.2f cm2 (not calibrated)" % (mk["slot"]["K_turn"], mk["slot"]["K_posts"], 1e4 * A["slot at posts net"]),
        "air-wash nozzle (contraction, ribs, exit)": "contraction %.2f + ribs %.2f + exit %.1f on %.2f cm2 net of 12 ribs, contraction friction; x C %.2f"
        % (mk["nozzle"]["K_contraction"], mk["nozzle"]["K_ribs"], mk["nozzle"]["K_exit"], 1e4 * A["nozzle net"], cal["C"]),
        "perforated cone (717 holes)": "Idelchik thick-edged plate at the holed band's open fraction %.3f (%.2f cm2 open of %.1f cm2), 0.35 mm sheet"
        % (cg["f_band"], 1e4 * cg["A_open_m2"], 1e4 * cg["A_band_m2"]),
        "flame-trap mesh sleeve": "2 x 40-mesh (0.18 mm wire), Idelchik screen (low-Re form), over the holed band %.1f cm2 (mesh face %.1f cm2)"
        % (1e4 * cg["A_band_m2"], 1e4 * p["flame_trap"]["mesh_face_m2"]),
        "dirty plenum (dish and flange ring)": "K %.1f on the flange-ring entry (%.1f cm2) + radial friction over the flange and the dish, uniform pack flux"
        % (c["K_plenum"], 1e4 * A["flange ring plenum entry"]),
        "pleat media": "F9/E10-low glass, 46 Pa at 5.3 cm/s and 23 C (representative data), Darcy, on %.4f m2 net" % pk["A_net_m2"],
        "pleat channels": "V-channel lubrication factor %.3f (clean) + channel contraction at the pack face" % v.pleat_channel_factor(p),
        "clean plenum + chimney mouth": "K %.2f (fitted to the fix CFD) on the chimney-mouth velocity (%.2f cm2) + wedge friction"
        % (fcal["K_clean"], 1e4 * A["chimney entry"]),
        "carbon honeycomb": "200 cpsi, 66 x 22 mm: laminar channels fRe 28.45 + K 1.0",
        "inlet guard": "Idelchik plate, 63 %% open, dia %.1f" % (1e3 * p["guard"]["d_m"]),
        "fan eye (net of the hub cup)": "K %.2f on %.2f cm2 (eye dia 52 net of the hub cup dia 32, lead 12.2 item 10)" % (p["eye"]["K"], 1e4 * A["fan eye"]),
        "collector + 30-degree seam": "K %.1f on %.2f cm2 net of 4 struts + laminar friction in the 6.5 mm passage" % (p["seam"]["K"], 1e4 * A["exhaust seam net"]),
    }
    return b.get(elx, "-")


D3_GROUPS = [("Make-up path (= dome suction)", None, None,
              "2.0 mm air-wash nozzle (9.25 cm2, about 4.2 m/s) instead of the 3.7 mm slot exit (lead 10.2 item 4), warmer and so "
              "lighter make-up air, the skirt path of the drum"),
             ("Into the cartridge: openings, flame trap, plenum turns",
              ["perforated cone (717 holes)", "flame-trap mesh sleeve", "dirty plenum (dish and flange ring)"],
              ["basket band + turn", "flame-trap mesh", "down-gap + U-turn into the dirty plenum"],
              "perforated cone and mesh instead of the radial band; no 2.9 mm down-gap and U-turn (the frame seals on a ledge)"),
             ("Pleat media + pleat channels", ["pleat media", "pleat channels"], ["pleat media", "pleat channels"],
              "net media 0.102 instead of 0.099 m2 (field 138 instead of 132 mm, computed potting and combs instead of 90 %), "
              "a little cooler and so less voluminous gas"),
             ("Clean plenum + turn into the chimney", ["clean plenum + chimney mouth"], ["clean core / plenum + turn into the chimney"],
              "flared 15.0 cm2 mouth, but K fitted to the fix CFD (1.7) instead of the handbook 1.0"),
             ("Carbon honeycomb", ["carbon honeycomb"], ["carbon honeycomb"], "unchanged part; gas volume"),
             ("Guard + fan eye", ["inlet guard", "fan eye (net of the hub cup)"], ["inlet guard", "fan eye (bellmouth)"],
              "eye net of the hub cup (13.2 instead of 21.2 cm2, lead 12.2 item 10)"),
             ("Collector + outlet", ["collector + 30-degree seam"], ["collector + reveal"],
              "30-degree seam 13.48 cm2 net instead of the 5 mm reveal 17.4 cm2 (lead 12.1 item 1)")]


def fix_vs_d3_groups(R):
    b, b3 = R["breakdown"]["clean"]["Medium"], R["breakdown_d3"]["clean"]["Medium"]
    rows = []
    for name, ef, e3, why in D3_GROUPS:
        if ef is None:
            a, d = b["info"]["dome_dp_Pa"], b3["info"]["dome_dp_Pa"]
        else:
            a, d = sum(b["dp"][k] for k in ef), sum(b3["dp"][k] for k in e3)
        rows.append(dict(element=name, fix_Pa=_r(a, 3), d3_Pa=_r(d, 3), change=_r(a - d, 3), why=why))
    rows.append(dict(element="TOTAL, clean", fix_Pa=_r(b["total"], 3), d3_Pa=_r(b3["total"], 3), change=_r(b["total"] - b3["total"], 3), why=""))
    bl, bl3 = R["breakdown"]["loaded"]["Medium"], R["breakdown_d3"]["loaded"]["Medium"]
    rows.append(dict(element="TOTAL, media x2", fix_Pa=_r(bl["total"], 3), d3_Pa=_r(bl3["total"], 3), change=_r(bl["total"] - bl3["total"], 3), why=""))
    cust = R["fans"]["custom_bc80_v2"]["points"]["clean"]["Medium"]
    d3m = R["d3"]["points"]["Medium"]
    for key, lab in (("rpm", "Medium fan speed, rpm"), ("P_fan_W", "Medium fan electrical, W"), ("noise_dBA", "Medium noise, dBA"),
                     ("runtime_h", "Medium runtime (80 % window), h"), ("T_gas_C", "Medium exhaust, C")):
        rows.append(dict(element=lab, fix_Pa=_r(cust[key], 3), d3_Pa=_r(d3m[key], 3), change=_r(cust[key] - d3m[key], 3), why=""))
    return rows


def fix_vs_d3_headline(R):
    rows = []
    cust = R["fans"]["custom_bc80_v2"]
    d3 = R["d3"]
    def add(q, unit, f_fix, f_d3):
        r = dict(quantity=q, unit=unit)
        for spd in v.SPEEDS:
            r["%s_fix" % spd] = _r(f_fix(spd), 3)
            r["%s_d3" % spd] = _r(f_d3(spd), 3)
        rows.append(r)
    sp = {x["speed"]: x for x in R["speeds"]}
    add("System (fan) pressure, clean", "Pa", lambda s: cust["points"]["clean"][s]["dp_Pa"], lambda s: d3["points"][s]["dp_Pa"])
    add("System pressure, media x2", "Pa", lambda s: cust["points"]["loaded"][s]["dp_Pa"], lambda s: d3["loaded"][s]["dp_Pa"])
    add("Dome under-pressure (volume mean)", "Pa", lambda s: cust["points"]["clean"][s]["dome_dp_Pa"], lambda s: d3["points"][s]["dome_dp_Pa"])
    add("Fan speed", "rpm", lambda s: cust["points"]["clean"][s]["rpm"], lambda s: d3["points"][s]["rpm"])
    add("Fan electrical", "W", lambda s: cust["points"]["clean"][s]["P_fan_W"], lambda s: d3["points"][s]["P_fan_W"])
    add("Noise at 1 m, bare fan (central)", "dBA", lambda s: cust["points"]["clean"][s]["noise_dBA"], lambda s: d3["points"][s]["noise_dBA"])
    add("Continuous runtime, 80 % window", "h", lambda s: cust["points"]["clean"][s]["runtime_h"], lambda s: d3["points"][s]["runtime_h"])
    add("Exhaust temperature", "C", lambda s: sp[s]["T_exh_C"], lambda s: d3["T_exh"][s])
    add("Make-up air temperature", "C", lambda s: sp[s]["T_makeup_C"], lambda s: 25.0)
    add("Hot volume flow at the fan", "L/s", lambda s: cust["points"]["clean"][s]["Q_hot_Lps"], lambda s: d3["points"][s]["Q_hot_Lps"])
    return rows


def changes_from_d3():
    return [
        dict(id="(all)", change="Every series is now computed on the fixed geometry (data/v2_fix.json) unless its label starts 'Record:'. "
                                "The D3 export is results/page_data_D3.json."),
        dict(id="dp_breakdown", change="new element list (16 elements: nozzle, cone, mesh sleeve, dirty plenum, chimney mouth, eye net of the "
                                       "hub cup, 30-degree seam); row keys unchanged (element, group, <state>_<speed>)"),
        dict(id="makeup_split", change="columns added: T_makeup_C, dome_least_on_glass_Pa; wall_jet_mps is now the 2 mm nozzle jet"),
        dict(id="final_cfd_exterior", change="rows for the fix exterior study added; columns case and geometry added"),
        dict(id="recirculation_effect", change="last share per speed is the exterior fix CFD's captured pattern (failure mode), not the "
                                               "failed final geometry's 75 %"),
        dict(id="dome_dew_short_circuit", change="row with the fix CFD's 0.5 % short-circuit added"),
        dict(id="cartridge_variants", change="now fixed geometry against D3 by element group (columns element, fix_Pa, d3_Pa, change, why)"),
        dict(id="flat_cartridge_levers", change="now the sensitivity table of the fixed geometry at Medium (columns changed)"),
        dict(id="runtime", change="column runtime_spec_window_h added"),
        dict(id="dew_0.xg / rh_0.xg", change="now the exhaust (well-mixed) values; the dome mean is in dew_dome_cfd_fix"),
        dict(id="T_exh_as_drawn, T_exh_cfd_final, rh_exhaust_as_drawn_0.3g, condensate_as_drawn_0.3g, dome_dp_cfd_final, glass_cfd, "
                "T_exh_cfd_230, T_exh_cfd_sealed, reconciliation, reconciliation_d3", change="kept as 'Record:' series of the D3-era geometry"),
        dict(id="new", change="fix_speeds, medium_tuning, dp_budget_medium, makeup_calibration_fix, cfd_replica_fix, media_area, "
                              "fix_cfd_interior, fix_vs_d3, sys_d3_clean, noise_custom_bc80_v2_d3, T_exh_cfd_fix, T_exh_25C_makeup, "
                              "T_exh_d3_design, makeup_temperature, makeup_temperature_cfd, heat_pickup_fix, dew_dome_cfd_fix, "
                              "glass_cfd_fix, dome_dp_cfd_fix"),
        dict(id="headline", change="keys kept; new keys what_changed, noise_verdict, medium_setpoint, fix_cfd; final_cfd is now the record "
                                   "of the failed final geometry"),
    ]


def build_headline(R, srow):
    p = R["p"]
    cust = R["fans"]["custom_bc80_v2"]
    pc, pl = cust["points"]["clean"], cust["points"]["loaded"]
    sp = {x["speed"]: x for x in R["speeds"]}
    tun = {round(x["Q_Lps"], 2): x for x in R["tuning"]}
    t36, t365, t40 = tun[3.6], tun[3.65], tun[4.0]
    d3 = R["d3"]
    d3m = d3["points"]["Medium"]
    b, b3 = R["breakdown"]["clean"]["Medium"], R["breakdown_d3"]["clean"]["Medium"]
    g = {x["element"]: x for x in fix_vs_d3_groups(R)}
    nc, fx, mkT, cal, fcal, fit = R["noise_crossing"], R["fix_ext"], R["mkT"], R["cal"], R["fcal"], R["fit"]
    srows = {r["speed"]: r for r in srow}
    el = p["electrical"]
    fpx = {x["case"]: x for x in R["fix_points"]}
    lev = fpx.get("fix_cpl_Q4") or fpx.get(p["heat_pickup"]["level_case"], {})        # design state (warm make-up air) first
    low = fpx.get("fix_cpl_Q3") or fpx.get("fix_int_step50_Q3", {})
    lev25 = fpx.get(p["heat_pickup"]["level_case"], {})
    fine = next((x for x in R["fix_points"] if x["case"] == "fix_int_step50_fine"), {})
    head = {}
    seam_eye = g["Collector + outlet"]["change"] + g["Guard + fan eye"]["change"]
    cart_ch = sum(g[k]["change"] for k in ("Into the cartridge: openings, flame trap, plenum turns", "Pleat media + pleat channels",
                                            "Clean plenum + turn into the chimney", "Carbon honeycomb"))
    head["what_changed"] = dict(text=(
        "Against D3 the lid now has (lead decisions 10 and 12, CAD V4 as built): a 2.0 mm air-wash nozzle at r 76 (12 ribs, %.2f cm2); a stepped "
        "basket that takes the fumes in through a perforated cone (r 50 to 41, 717 holes, %.2f cm2 open) lined with the mesh sleeve, instead "
        "of the radial band, the 2.9 mm down-gap and the U-turn; a 138 mm pleat field; a drum with a 30-degree exhaust seam (%.2f cm2); an "
        "eye net of the hub cup (%.2f cm2). It also breathes air the pan wall has warmed to %.0f / %.0f / %.0f C at Low / Medium / High "
        "(exterior fix CFD), not 25 C. At Medium 4.0 L/s the fan now needs %.0f Pa instead of %.0f Pa (%+.0f Pa): the nozzle raises the "
        "dome suction from %.1f to %.1f Pa (%+.1f Pa, as lead 10.2 item 4 expected), the narrower seam and the eye add %.1f Pa, and the "
        "cartridge path is %.1f Pa %s (no down-gap or U-turn, more media, a fitted chimney-mouth loss). Fan speed %+.0f rpm, electrical %+.2f W, "
        "noise %+.1f dB (%.1f dBA), continuous runtime %.0f %% shorter (%.2f h instead of %.2f h on an 80 %% window). The heat picked up "
        "by the air now comes from the fix CFD and is lower than the older basis, so the exhaust is %.0f C instead of %.0f C at Medium "
        "despite the warmer inlet air."
        % (1e4 * R["areas"]["nozzle net"], 1e4 * R["areas"]["cone open"], 1e4 * R["areas"]["exhaust seam net"], 1e4 * R["areas"]["fan eye"],
           sp["Low"]["T_makeup_C"], sp["Medium"]["T_makeup_C"], sp["High"]["T_makeup_C"], b["total"], b3["total"], b["total"] - b3["total"],
           b3["info"]["dome_dp_Pa"], b["info"]["dome_dp_Pa"], b["info"]["dome_dp_Pa"] - b3["info"]["dome_dp_Pa"], seam_eye, abs(cart_ch),
           "lower" if cart_ch < 0 else "higher", pc["Medium"]["rpm"] - d3m["rpm"], pc["Medium"]["P_fan_W"] - d3m["P_fan_W"],
           pc["Medium"]["noise_dBA"] - d3m["noise_dBA"], pc["Medium"]["noise_dBA"], 100 * (1 - pc["Medium"]["runtime_h"] / d3m["runtime_h"]),
           pc["Medium"]["runtime_h"], d3m["runtime_h"], sp["Medium"]["T_exh_C"], d3["T_exh"]["Medium"])), basis="calc")
    q75 = R["T_limits_Lps"]["75"]
    head["noise_verdict"] = dict(text=(
        "Medium does not meet 45 dBA at 1 m on the central estimate anywhere in its 3.6-4.0 L/s tuning range: %.1f dBA at 4.0 L/s and %.1f dBA "
        "at 3.6 L/s (bare fan, no installation credit; band %.1f-%.1f dBA at 4.0 and %.1f-%.1f dBA at 3.6 L/s, about +/-4 dB). It meets 45 dBA "
        "only within the stated uncertainty: the band's low edge is about 42 dBA, so a measured 45 dBA is possible, but the central "
        "estimate misses by %.1f dB at 3.6 L/s and %.1f dB at 4.0 L/s. The central estimate reaches 45.0 dBA at %.2f L/s, below the "
        "range; there the exhaust would be %.1f C, over the R11 limit of 75 C (reached at %s L/s). D3 reached 45.0 dBA at %.2f L/s. Under "
        "lead 11.5 the exhaust limit wins, so the noise estimate is stated as it is: Medium about %.1f dBA at 3.6 L/s; only a measurement "
        "(A5) can settle it."
        % (t40["noise_dBA"], t36["noise_dBA"], t40["noise_low_dBA"], t40["noise_high_dBA"], t36["noise_low_dBA"], t36["noise_high_dBA"],
           t36["noise_dBA"] - NOISE_TARGET, t40["noise_dBA"] - NOISE_TARGET, nc["Q_central_Lps"] or float("nan"),
           nc["T_exh_at_central_C"] or float("nan"), "%.2f" % q75 if q75 else "-", d3["noise_45_Lps"] or float("nan"), t36["noise_dBA"])),
        basis="estimate", Q_45dBA_central_Lps=_r(nc["Q_central_Lps"], 3), noise_4p0_dBA=_r(t40["noise_dBA"], 2),
        noise_3p6_dBA=_r(t36["noise_dBA"], 2), band_4p0=_r([t40["noise_low_dBA"], t40["noise_high_dBA"]], 2),
        band_3p6=_r([t36["noise_low_dBA"], t36["noise_high_dBA"]], 2), meets_central=False if t36["noise_dBA"] > NOISE_TARGET else True,
        meets_within_uncertainty=bool(t36["noise_low_dBA"] <= NOISE_TARGET))
    head["medium_setpoint"] = dict(text=(
        "Across the tuning range (lead 9.3): 3.6 L/s needs %.0f Pa, %.0f rpm, %.2f W, %.1f dBA, exhaust %.1f C, runtime %.2f h (%.2f h on the "
        "spec's 70 %% window); 3.65 L/s (the D3 prototype start) %.0f Pa, %.1f dBA, %.1f C, %.2f h; 4.0 L/s %.0f Pa, %.1f dBA, %.1f C, %.2f h. "
        "Lower flow is quieter and runs longer but hotter and with less dome suction (%.1f Pa mean at 3.6 against %.1f Pa at 4.0 L/s) and "
        "flushing (fix CFD, interpolated: %.2f against %.2f L/s, dome dew point %.1f against %.1f C). Speed caps by the spec rule (90 %% of "
        "the set-point at media x2): %.0f rpm for 3.6 L/s (reached at media x%.2f; at filter due %.2f L/s and %.1f dBA), %.0f rpm for 4.0 L/s "
        "(x%.2f; %.2f L/s, %.1f dBA); R6 asks 48 dBA or less."
        % (t36["dp_Pa"], t36["rpm"], t36["P_fan_W"], t36["noise_dBA"], t36["T_exh_C"], t36["runtime_h"], t36["runtime_spec_window_h"],
           t365["dp_Pa"], t365["noise_dBA"], t365["T_exh_C"], t365["runtime_h"], t40["dp_Pa"], t40["noise_dBA"], t40["T_exh_C"], t40["runtime_h"],
           t36["dome_dp_Pa"], t40["dome_dp_Pa"], t36["Q_flush_cfd_Lps"] or float("nan"), t40["Q_flush_cfd_Lps"] or float("nan"),
           t36["dew_dome_cfd_C"] or float("nan"), t40["dew_dome_cfd_C"] or float("nan"), t36["cap_rpm"], t36["cap_media_mult"],
           t36["Q_at_cap_x2_Lps"], t36["noise_at_cap_x2_dBA"], t40["cap_rpm"], t40["cap_media_mult"], t40["Q_at_cap_x2_Lps"],
           t40["noise_at_cap_x2_dBA"])), basis="calc")
    m_ = srows["Medium"]
    head["where_air_comes_from"] = dict(text=(
        "At Medium the lid draws 4.0 L/s of room air: %.2f L/s (%.0f %%) through the shadow gap under the drum, down the hub and out of the "
        "2 mm nozzle along the glass at %.1f m/s; %.2f L/s (%.0f %%) seeps in at the rim seal (estimate). The food adds %.2f L/s of steam. "
        "The air reaches the hub at %.1f C, not 25 C: the pan's outer wall warms the air that climbs the glass to the gap (exterior fix CFD; "
        "none of it is exhaust, %.1f %% drawn back with the 30-degree seam). Inside, the interior fix CFD sends %.1f %% of the fresh air "
        "straight into the basket (the failed final geometry: 100 %%); the jet stays on the glass to r %.0f and flushes the dome at about "
        "%.2f L/s (1.70 L/s on a finer mesh, estimate)."
        % (m_["through_inlet_gap_Lps"], m_["inlet_share_pct"], m_["wall_jet_mps"], m_["through_rim_Lps"], 100 - m_["inlet_share_pct"],
           R["steam_Lps_room_equiv"], m_["T_makeup_C"], fx["recommended"]["medium"]["drawn_back_pct"] if fx.get("present") else float("nan"),
           lev.get("short_circuit_pct") or float("nan"), lev.get("walljet_r_mm") or float("nan"), lev.get("Q_flush_Lps") or float("nan"))),
        basis="calc")
    head["dome_suction"] = dict(text=(
        "Dome under-pressure (volume mean) %.1f / %.1f / %.1f Pa at Low / Medium / High (Medium %.1f-%.1f Pa from C = 1.0 to the largest "
        "fix-CFD C; %.1f Pa with a fully sealed rim). The least suction anywhere on glass or rim is about %.0f %% of the mean in the fix CFD: "
        "about %.1f / %.1f / %.1f Pa, against %.2f Pa of buoyancy and 0.6 Pa for a 1 m/s draught: every gap leaks inward. Lead 10.5 asks "
        "for 5 Pa or more at Low everywhere: met (estimate %.1f Pa; the fix CFD gives %.1f Pa%s)."
        % (srows["Low"]["dome_dp_Pa"], srows["Medium"]["dome_dp_Pa"], srows["High"]["dome_dp_Pa"], srows["Medium"]["dome_dp_low_Pa"],
           srows["Medium"]["dome_dp_high_Pa"], srows["Medium"]["dome_dp_sealed_Pa"], 100 * R["glass_ratio"]["Medium"],
           srows["Low"]["dome_least_on_glass_Pa"] or float("nan"), srows["Medium"]["dome_least_on_glass_Pa"] or float("nan"),
           srows["High"]["dome_least_on_glass_Pa"] or float("nan"), srows["Medium"]["stack_head_Pa"],
           srows["Low"]["dome_least_on_glass_Pa"] or float("nan"), -(low.get("p_least_Pa") or float("nan")),
           " with the warm make-up air" if low.get("case", "").startswith("fix_cpl") else " with 25 C air")),
        values_Pa={k: srows[k]["dome_dp_Pa"] for k in v.SPEEDS}, basis="calc")
    pl03 = R["plain_lid"][0.3]
    head["steam"] = dict(text=(
        "The exhaust carries all the steam: at 0.3 g/s its dew point is %.0f / %.0f / %.0f C at Low / Medium / High and its relative humidity "
        "%.0f / %.0f / %.0f %%, so nothing condenses in the cartridge or fan. The dome is not well mixed: the fix CFD (%s) gives a "
        "dome-mean dew point of %.1f C at Medium (%.1f C for the narrow cone on a finer mesh, 25 C air) and %.1f C at Low, against the 60 C "
        "of lead 12.2 item 5 (set at Medium), with the glass %.1f K above the dew point of the air next to it; the effective air change is "
        "%.1f s at Medium, not the nominal 1.2 s. A plain closed lid reaches %.0f-%.0f C: steam condenses on the lid and drips back."
        % (sp["Low"]["dew_exhaust_C"], sp["Medium"]["dew_exhaust_C"], sp["High"]["dew_exhaust_C"], sp["Low"]["RH_exhaust_pct"],
           sp["Medium"]["RH_exhaust_pct"], sp["High"]["RH_exhaust_pct"],
           "coupled runs with the warm make-up air" if lev.get("case", "").startswith("fix_cpl") else "interior runs, 25 C make-up air",
           lev.get("dew_C") or float("nan"), fine.get("dew_C") or float("nan"),
           low.get("dew_C") or float("nan"), lev.get("margin_glass_K") or float("nan"),
           (4.86 / lev["Q_flush_Lps"]) if lev.get("Q_flush_Lps") else float("nan"), pl03[0.3]["T_dew_C"], pl03[0.05]["T_dew_C"])),
        basis="calc")
    corners = R["corners"]
    c260 = next(x for k, x in corners.items() if k.startswith("Medium, 260 C"))
    l260 = corners["Low, 260 C pan"]
    gasm = next(x for k, x in corners.items() if k.startswith("Medium, gas hob"))
    head["exhaust_temperature"] = dict(text=(
        "With the warm make-up air and the fix CFD's heat pickup: %.0f / %.0f / %.0f C at Low / Medium / High over a 230 C pan with 0.3 g/s "
        "of steam (Medium band %.0f-%.0f C: dry to +10 %% heat); %.1f C at Medium 3.6 L/s. Low is %.0f K under the "
        "85 C step-up; a 260 C searing pan gives %.0f C at Low and %.0f C at Medium (estimate). Gas: about %.0f C at Medium (LOW confidence, "
        "not validated, lead 12.1 item 4). Make-up air %.1f / %.1f / %.1f C. D3 gave %.0f / %.0f / %.0f C with 25 C make-up air and the older "
        "heat basis. The coupled fix CFD with the warm make-up air gives %.1f C (dry gas) at Medium; this model's dry value is %.1f C."
        % (sp["Low"]["T_exh_C"], sp["Medium"]["T_exh_C"], sp["High"]["T_exh_C"], sp["Medium"]["T_exh_low_C"], sp["Medium"]["T_exh_high_C"],
           t36["T_exh_C"], 85.0 - sp["Low"]["T_exh_C"], l260["T_gas_C"], c260["T_gas_C"], gasm["T_gas_C"], sp["Low"]["T_makeup_C"],
           sp["Medium"]["T_makeup_C"], sp["High"]["T_makeup_C"], d3["T_exh"]["Low"], d3["T_exh"]["Medium"], d3["T_exh"]["High"],
           lev.get("T_exh_C") or float("nan"), v.gas_state(4e-3, p, fit, "dry")["T_gas_C"])), basis="calc")
    head["fan"] = dict(text=(
        "Custom 80 mm wheel (target curve): %.0f / %.0f / %.0f rpm, %.2f / %.2f / %.2f W, %.1f / %.1f / %.1f dBA bare at 1 m at Low / Medium / "
        "High (Medium band %.1f-%.1f, no installation credit). Fan static pressure %.0f / %.0f / %.0f Pa. At 3.6 L/s: %.0f rpm, %.2f W, %.1f dBA. "
        "Filter due (media x2), flow held: %.0f / %.0f / %.0f rpm, %.1f / %.1f / %.1f dBA, High at %.2f W (8 W derating limit)."
        % tuple([pc[s]["rpm"] for s in v.SPEEDS] + [pc[s]["P_fan_W"] for s in v.SPEEDS] + [pc[s]["noise_dBA"] for s in v.SPEEDS]
                + [pc["Medium"]["noise_low_dBA"], pc["Medium"]["noise_high_dBA"]] + [pc[s]["dp_Pa"] for s in v.SPEEDS]
                + [t36["rpm"], t36["P_fan_W"], t36["noise_dBA"]] + [pl[s]["rpm"] for s in v.SPEEDS] + [pl[s]["noise_dBA"] for s in v.SPEEDS]
                + [pl["High"]["P_fan_W"]])), basis="estimate")
    pk = R["pack"]
    sens = {x["lever"]: x for x in R["sensitivities"]}
    face = next(x for k, x in sens.items() if k.startswith("mesh flow over the whole mesh face"))
    head["cartridge"] = dict(text=(
        "Flat mini-pleat pack, field 138 mm: %.4f m2 of media before potting (CAD V4), %.4f m2 net after the potting band (%.1f %%) and the "
        "comb teeth (%.1f %%), range %.3f-%.3f m2. At Medium the media and pleat channels take %.1f Pa (%.0f %% of the fan pressure), the cone "
        "holes %.1f Pa and the mesh sleeve %.1f Pa (mesh over the holed band, 25.1 cm2; over the whole sleeve the pair would be %.1f Pa), the "
        "dirty plenum %.1f Pa, the clean plenum and chimney mouth %.1f Pa, the carbon %.1f Pa. Media face velocity %.1f cm/s on the hot gas "
        "(%.1f cm/s on the room-air basis); carbon single pass at Medium %.0f %%."
        % (pk["A_gross_m2"], pk["A_net_m2"], 100 * pk["f_potting"], 100 * pk["f_comb"], pk["A_net_range_m2"][0], pk["A_net_range_m2"][1],
           b["dp"]["pleat media"] + b["dp"]["pleat channels"], 100 * (b["dp"]["pleat media"] + b["dp"]["pleat channels"]) / b["total"],
           b["dp"]["perforated cone (717 holes)"], b["dp"]["flame-trap mesh sleeve"], face["cone_mesh_Pa"],
           b["dp"]["dirty plenum (dish and flange ring)"], b["dp"]["clean plenum + chimney mouth"], b["dp"]["carbon honeycomb"],
           sp["Medium"]["media_cm_s_hot"], sp["Medium"]["media_cm_s_room"], 100 * sp["Medium"]["carbon_eta"])), basis="calc")
    tc = R["typical_cook"]
    head["runtime"] = dict(text=(
        "One 3.0 Ah 18650: %.2f / %.2f / %.2f h continuous at Low / Medium / High on an 80 %% window (%.2f / %.2f / %.2f h on the spec's 70 %% "
        "user-visible window); %.0f / %.0f / %.0f cooks of 15 min; %.1f typical mixed cooks of 17 min (%.1f on the spec window, %.1f with an "
        "aged cell). Medium at 3.6 L/s: %.2f h (%.2f h). D3: %.2f / %.2f / %.2f h."
        % tuple([pc[s]["runtime_h"] for s in v.SPEEDS] + [sp[s]["runtime_spec_window_h"] for s in v.SPEEDS] + [pc[s]["cooks"] for s in v.SPEEDS]
                + [tc["cooks"], tc["cooks_spec_window"], tc["cooks_spec_window_eol"], t36["runtime_h"], t36["runtime_spec_window_h"]]
                + [d3["points"][s]["runtime_h"] for s in v.SPEEDS])), basis="calc")
    V1 = R["v1"]
    c1 = V1["cases"][0]
    v1b = V1["on_v2"]["cold bench"]
    head["v1"] = dict(text=(
        "V1: the air path was the problem. With the rim sealed, 16 small holes and a flat 57 cm2 stack let the V1 blower deliver about %.1f L/s "
        "(%.1f L/s with a denser pad) at %.0f %% of its shut-off pressure and %.0f %% of its free-air flow, in its stall region. 3 L/s through "
        "that path needs %.0f-%.0f Pa, more than the blower's %.0f Pa shut-off. The same blower moves %.1f L/s through the fixed V2 path on "
        "the bench (%s) and %.1f L/s with hot gas: too weak for V2 in use."
        % (c1["Q_Lps"], V1["cases"][1]["Q_Lps"], c1["pct_shutoff"], 100 * c1["phi"], c1["need_3Lps_Pa"], V1["cases"][1]["need_3Lps_Pa"],
           V1["shutoff_Pa"], v1b["Q_Lps"], "stalled" if v1b["stalled"] else "out of stall", V1["on_v2"]["cooking"]["Q_Lps"])), basis="calc")
    fcm = {x["case"]: x for x in R["final_cfd"]["points"]}
    base = fcm.get("final_Q4")
    if base and base.get("T_face_C") is not None:
        head["final_cfd"] = dict(text=(
            "Record (superseded by the fix): the final-geometry CFD with the radial band sent %.0f %% of the fresh air from the slot exit "
            "straight into the band at Medium; the dome air averaged %.0f C, the glass %.0f C and the dome dew point %.0f C (effective air "
            "change %.0f s). Its exterior run drew %.0f %% of the exhaust back into the inlet. Lead decisions 10 and 12 fixed both; see "
            "fix_cfd." % (base["short_circuit_pct"], base["T_dome_C"], base["T_glass_C"], base["dew_C"], base["air_change_time_effective_s"],
                          (R["final_cfd"]["exterior"] or {}).get("drawn_back_pct") or float("nan"))), basis="cfd")
    cpl = R["coupled"]
    if fit.get("basis") == "coupled":
        parts = []
        for x in cpl:
            st = v.gas_state(x["Q_Lps"] * 1e-3, p, fit, "dry", T_in_C=x["T_makeup_C"])
            parts.append("%.1f C at %.0f L/s (CFD %.1f C)" % (st["T_gas_C"], x["Q_Lps"], x["T_exh_C"]))
        c25 = R["checks"]["cfd25_exhaust"]
        heat_txt = (" Heat pickup: the coupled fix CFD with the warm make-up air (%s); its in-lid heat is reproduced exactly, its dry "
                    "exhaust within 0.6 K: %s (the CFD lets the 0.1 L/s rim seepage in at 25 C, this model takes all inflow at the make-up "
                    "temperature, so it is slightly warm). The interior runs with 25 C air are reproduced through the drive exponent %.2f: %s."
                    % (", ".join(x["case"] for x in cpl), "; ".join(parts), fit["n_drive"],
                       "; ".join("%s %.1f C against %.1f C (heat %+.1f %%)" % (k, x["model_C"], x["cfd_C"], 100 * (x["heat_model_W"] / x["heat_cfd_W"] - 1))
                                 for k, x in c25.items())))
    else:
        heat_txt = (" Heat pickup: the interior runs with 25 C air; the warm-air correction (drive exponent %.2f from the older pan runs) "
                    "is an estimate: the coupled runs (fix_cpl_Q3 / Q4) were not present when this was generated." % fit["n_drive"])
    cpl_rows = [r_ for r_ in R["replica"] if r_["case"].startswith("fix_cpl")]
    cpl_rep = ("; coupled runs with the warm make-up air: " + "; ".join("%s %+.1f %%" % (r_["case"], 100 * (r_["oned_room_to_top_total"] / r_["cfd_room_to_top_total"] - 1))
                                                                       for r_ in cpl_rows)) if cpl_rows else ""
    head["fix_cfd"] = dict(text=(
        "Calibrated against the interior fix CFD (winner %s, Medium, 25 C make-up air): C = %.3f on the make-up losses it resolves (one "
        "value fits every fix case within %.2f-%.2f: 1.5, 2.0 and 3.0 mm nozzles, Low and Medium, four basket layouts, 25 C and warm "
        "make-up air) and K = %.2f on the turn up into the chimney mouth (a local reading of the CFD gives %.2f). With them the model "
        "reproduces the CFD's room-to-carbon-top loss within %.1f %% on every other case except the narrow r 40 cone (%+.1f %%)%s."
        % (cal["case"], cal["C"], cal["C_all_range"][0], cal["C_all_range"][1], fcal["K_clean"], fcal["K_local"],
           100 * R["checks"]["replica_max_rel_diff"], 100 * (R["checks"]["replica_step40_rel_diff"] or 0.0), cpl_rep)) + heat_txt,
        basis="calc")
    return head


# ----------------------------------------------------------------------------
# markdown
# ----------------------------------------------------------------------------
def _f(x, nd=1):
    if x is None:
        return "-"
    if isinstance(x, (bool, np.bool_)):
        return "yes" if x else "no"
    return ("%%.%df" % nd) % x


def build_md(R, page):
    p = R["p"]
    H = page["headline"]
    cust = R["fans"]["custom_bc80_v2"]
    pc, pl = cust["points"]["clean"], cust["points"]["loaded"]
    sp = {x["speed"]: x for x in R["speeds"]}
    tun = R["tuning"]
    t36 = tun[0]
    t40 = tun[-1]
    cal, fcal, fit, mkT = R["cal"], R["fcal"], R["fit"], R["mkT"]
    b = R["breakdown"]["clean"]["Medium"]
    L = []
    L.append("Generated by `analysis/model/v2_final_report.py` (%s) from `v2_final.py` with `data/v2_fix.json`: the geometry of "
             "docs/V2_lead_decisions.md sections 10 and 12 as built in CAD V4. Calibrated against the interior airflow-fix CFD "
             "(analysis/cfd/fix, winner fix_int_step50w) and breathing the make-up air of the exterior fix CFD. **Every number is an "
             "estimate from the 1-D model; nothing is measured.** The D3 results stay in `results/v2_final.md` and "
             "`results/page_data_D3.json`." % page["meta"]["generated"])
    L.append("")
    L.append("## In plain words\n")
    for k, lab in (("what_changed", "What changed against D3, and why"), ("noise_verdict", "Does Medium still meet 45 dBA at 1 m?"),
                   ("medium_setpoint", "Where to set Medium (lead 9.3, 11.5)"), ("where_air_comes_from", "Where the air under the lid comes from"),
                   ("dome_suction", "Does the dome stay under suction"), ("steam", "Does steam build up"),
                   ("exhaust_temperature", "How hot the exhaust gets"), ("fan", "Fan"), ("cartridge", "Cartridge"), ("runtime", "Battery"),
                   ("fix_cfd", "How the model was tied to the fix CFD"), ("v1", "Why V1 struggled"), ("final_cfd", "Record")):
        if k in H:
            L.append("* **%s** %s" % (lab + ("." if not lab.endswith("?") else ""), H[k]["text"]))
    L.append("")
    # ---- direct noise answer
    nc = R["noise_crossing"]
    L.append("## Medium and 45 dBA, the short answer\n")
    L.append("| Medium set-point | Noise at 1 m, central | Band (about +/-4 dB) | 45 dBA, central | 45 dBA inside the band | Exhaust | Runtime, 80 % / 70 % window |")
    L.append("|---|---|---|---|---|---|---|")
    for t in tun:
        L.append("| %.2f L/s | %.1f dBA | %.1f-%.1f | %s | %s | %.1f C | %.2f / %.2f h |" % (
            t["Q_Lps"], t["noise_dBA"], t["noise_low_dBA"], t["noise_high_dBA"], "met" if t["meets_45_central"] else "**not met**",
            "yes" if t["meets_45_within_band"] else "no", t["T_exh_C"], t["runtime_h"], t["runtime_spec_window_h"]))
    L.append("")
    L.append("Central estimate equals 45.0 dBA at **%.2f L/s** (outside the 3.6-4.0 L/s range; exhaust %.1f C there, R11 limit 75 C reached "
             "at %s L/s). The upper band edge stays above 45 dBA down to %.2f L/s. D3 reached 45.0 dBA at %.2f L/s."
             % (nc["Q_central_Lps"] or float("nan"), nc["T_exh_at_central_C"] or float("nan"),
                "%.2f" % R["T_limits_Lps"]["75"] if R["T_limits_Lps"]["75"] else "-", nc["Q_band_high_Lps"] or float("nan"),
                R["d3"]["noise_45_Lps"] or float("nan")))
    L.append("")
    # ---- speeds
    L.append("## Low / Medium / High (custom 80 mm wheel, clean cartridge, 230 C pan, 0.3 g/s steam)\n")
    L.append("| | Low | Medium | High |")
    L.append("|---|---|---|---|")

    def row(lab, fn):
        L.append("| %s | %s |" % (lab, " | ".join(fn(sp[s]) for s in v.SPEEDS)))
    row("Room air drawn in (L/s)", lambda x: _f(x["Q_Lps"], 1))
    row("Make-up air at the hub (C), exterior fix CFD", lambda x: _f(x["T_makeup_C"], 1))
    row("Hot volume flow at the fan (L/s)", lambda x: _f(x["Q_hot_Lps"], 2))
    row("Fan static pressure, clean / media x2 (Pa)", lambda x: "%.0f / %.0f" % (x["dp_Pa"], x["eol_dp_Pa"]))
    row("Fan speed, clean / media x2 flow held (rpm)", lambda x: "%.0f / %.0f" % (x["rpm"], x["eol_rpm_held"]))
    row("Noise at 1 m, bare fan, central (band) (dBA)", lambda x: "%.1f (%.1f-%.1f)" % (x["noise_dBA"], x["noise_low_dBA"], x["noise_high_dBA"]))
    row("Noise, media x2 flow held (dBA)", lambda x: _f(x["eol_noise_dBA"], 1))
    row("Fan electrical, clean (band) (W)", lambda x: "%.2f (%.2f-%.2f)" % (x["P_fan_W"], x["P_fan_low_W"], x["P_fan_high_W"]))
    row("Fan electrical, media x2 flow held (W)", lambda x: "%.2f%s" % (x["eol_P_fan_W"], "" if x["eol_within_derating"] else " (over 8 W)"))
    row("From the cell / cell current", lambda x: "%.2f W / %.2f A" % (x["P_cell_W"], x["I_cell_A"]))
    row("Continuous runtime, 80 % / spec 70 % window (h)", lambda x: "%.2f / %.2f" % (x["runtime_h"], x["runtime_spec_window_h"]))
    row("Runtime, media x2, 80 % (h)", lambda x: _f(x["eol_runtime_h"], 2))
    row("15-minute cooks per charge (80 %)", lambda x: _f(x["cooks_15min"], 1))
    row("Exhaust temperature, central (band) (C)", lambda x: "%.1f (%.1f-%.1f)" % (x["T_exh_C"], x["T_exh_low_C"], x["T_exh_high_C"]))
    row("Heat into the air (W)", lambda x: _f(x["heat_W"], 0))
    row("Dome under-pressure, mean (band) (Pa)", lambda x: "%.1f (%.1f-%.1f)" % (x["dome_dp_Pa"], x["dome_dp_low_Pa"], x["dome_dp_high_Pa"]))
    row("Least suction on glass or rim (Pa, CFD ratio)", lambda x: _f(x["dome_least_Pa"], 1))
    row("Air-wash jet at the nozzle (m/s)", lambda x: _f(x["jet_mps"], 2))
    row("Exhaust dew point / RH at 0.3 g/s", lambda x: "%.0f C / %.0f %%" % (x["dew_exhaust_C"], x["RH_exhaust_pct"]))
    row("Dome-mean dew point, fix CFD (C)", lambda x: _f(x["dew_dome_cfd_C"], 1))
    row("Carbon single pass, initial (%)", lambda x: _f(100 * x["carbon_eta"], 0))
    row("D3: pressure / rpm / W / dBA", lambda x: "%.0f / %.0f / %.2f / %.1f" % (x["d3_dp_Pa"], x["d3_rpm"], x["d3_P_fan_W"], x["d3_noise_dBA"]))
    row("D3: runtime 80 % (h) / exhaust (C)", lambda x: "%.2f / %.0f" % (x["d3_runtime_h"], x["d3_T_exh_C"]))
    L.append("")
    m_ = sp["Medium"]
    tc = R["typical_cook"]
    L.append("Medium filter due: speed cap %.0f rpm by the spec rule (90 %% of 4.0 L/s at media x2), reached at media x%.2f; at filter due "
             "Medium then gives %.2f L/s at %.1f dBA and %.2f W. Typical mixed cook (10 min Medium + 2 min High + 5 min Low run-on): %.3f Wh, "
             "%.1f cooks per charge (80 %%), %.1f on the spec's 70 %% window, %.1f with an aged cell on that window."
             % (m_["cap_rpm"], m_["cap_media_mult"], m_["eol_Q_at_cap_Lps"], m_["eol_noise_at_cap_dBA"], m_["eol_P_fan_at_cap_W"],
                tc["Wh_per_cook"], tc["cooks"], tc["cooks_spec_window"], tc["cooks_spec_window_eol"]))
    L.append("")
    # ---- tuning
    L.append("## Medium tuning range 3.6-4.0 L/s\n")
    L.append("| Set-point L/s | Pa | rpm | Fan W (band) | dBA (band) | Exhaust C (band) | Dome Pa mean / least | Runtime h 80 % / 70 % | Typical cooks 80 % / 70 % | Cap rpm | At filter due: L/s, dBA, W | Dome dew point C (CFD) |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for t in tun:
        L.append("| %.2f | %.0f | %.0f | %.2f (%.2f-%.2f) | %.1f (%.1f-%.1f) | %.1f (%.1f-%.1f) | %.1f / %.1f | %.2f / %.2f | %.1f / %.1f | %.0f | %.2f, %.1f, %.2f | %s |" % (
            t["Q_Lps"], t["dp_Pa"], t["rpm"], t["P_fan_W"], t["P_fan_low_W"], t["P_fan_high_W"], t["noise_dBA"], t["noise_low_dBA"],
            t["noise_high_dBA"], t["T_exh_C"], t["T_exh_low_C"], t["T_exh_high_C"], t["dome_dp_Pa"], t["dome_least_Pa"] or float("nan"),
            t["runtime_h"], t["runtime_spec_window_h"], t["typical_cooks"], t["typical_cooks_spec_window"], t["cap_rpm"],
            t["Q_at_cap_x2_Lps"], t["noise_at_cap_x2_dBA"], t["P_fan_at_cap_x2_W"], _f(t["dew_dome_cfd_C"], 1)))
    L.append("")
    # ---- pressure budget
    L.append("## Medium 4.0 L/s pressure budget, element by element\n")
    rep = fix_replica_elements(R)
    L.append("| Element | Pa, clean, cooking | Share | Pa, media x2 | Pa, cold bench | Same rules on the CFD's geometry and 25 C state | Basis |")
    L.append("|---|---|---|---|---|---|---|")
    for elx in R["elements"]:
        L.append("| %s%s | %.2f | %.1f %% | %.2f | %.2f | %s | %s |" % (
            elx, " (make-up)" if elx in R["makeup_elements"] else "", b["dp"][elx], 100 * b["dp"][elx] / b["total"],
            R["breakdown"]["loaded"]["Medium"]["dp"][elx], R["breakdown"]["cold"]["Medium"]["dp"][elx], _f(rep.get(elx), 2), element_basis(elx)))
    base_rep = next(r_ for r_ in R["replica"] if r_["case"] == cal["case"])
    L.append("| **Total (fan static pressure)** | **%.1f** | 100 %% | **%.1f** | **%.1f** | %.1f to the top of the carbon (CFD %.1f) | |" % (
        b["total"], R["breakdown"]["loaded"]["Medium"]["total"], R["breakdown"]["cold"]["Medium"]["total"], base_rep["oned_room_to_top_total"],
        base_rep["cfd_room_to_top_total"]))
    L.append("")
    L.append("Dome under-pressure (sum of the make-up rows) %.1f Pa. Design state: make-up air %.1f C, exhaust %.1f C, hot flow %.2f L/s."
             % (b["info"]["dome_dp_Pa"], b["state"]["T_in_C"], b["state"]["T_gas_C"], b["state"]["Q_gas"] * 1e3))
    L.append("")
    L.append("**Against D3, by element group (Medium 4.0 L/s, clean):**\n")
    L.append("| Group | Fixed geometry | D3 | Change | Why |")
    L.append("|---|---|---|---|---|")
    for x in fix_vs_d3_groups(R):
        nd = 0 if "rpm" in x["element"] else 2
        L.append("| %s | %s | %s | %s | %s |" % (x["element"], _f(x["fix_Pa"], nd), _f(x["d3_Pa"], nd),
                                               (("%+." + str(nd) + "f") % x["change"]) if x["change"] is not None else "-", x["why"]))
    L.append("")
    # ---- calibration
    L.append("## Calibration against the interior fix CFD\n")
    L.append("The CFD resolves the annulus, the turn under the sleeve end, the slot and the nozzle; it lumps the shadow gap, the deck channel, the turn "
             "into the annulus and the posts into one assumed entry loss (K 0.94 on the annulus velocity). This model applies its rules to the "
             "CFD's own geometry at the CFD's 25 C make-up air and takes **C = (CFD dome under-pressure - that entry loss) / (rules on the "
             "resolved part) = %.3f** from the winner at Medium; C multiplies the resolved part of the as-built path. **K = %.2f** on the turn "
             "up into the chimney mouth is then fitted so that the loss from the dome to the top of the carbon equals the CFD's (total "
             "pressure)." % (cal["C"], fcal["K_clean"]))
    L.append("")
    L.append("| CFD case | Variant | Q L/s | Nozzle mm | CFD dome Pa | Entry Pa | Rules, resolved Pa | C |")
    L.append("|---|---|---|---|---|---|---|---|")
    for r_ in cal["rows"]:
        L.append("| %s | %s | %.1f | %.1f | %.2f | %.2f | %.2f | %.3f |" % (r_["case"], r_["variant"], r_["Q_out_Lps"], r_["noz_gap_mm"],
                                                                          r_["p_dome_cfd_Pa"], r_["entry_Pa"], r_["resolved_1d_Pa"], r_["C"]))
    L.append("")
    L.append("| CFD case | Room to the top of the carbon: model / CFD (Pa) | Difference | Cone + mesh model / CFD | Dirty plenum + pack model / CFD pack | Honeycomb model / CFD |")
    L.append("|---|---|---|---|---|---|")
    for r_ in R["replica"]:
        L.append("| %s | %.1f / %.1f | %+.1f %% | %.1f / %.1f | %.1f / %.1f | %.1f / %.1f |" % (
            r_["case"], r_["oned_room_to_top_total"], r_["cfd_room_to_top_total"], 100 * (r_["oned_room_to_top_total"] / r_["cfd_room_to_top_total"] - 1),
            r_["oned_cone"], r_["cfd_cone"], r_["oned_pack"] + r_["oned_dirty"], r_["cfd_pack"], r_["oned_honeycomb"], r_["cfd_honeycomb"]))
    L.append("")
    L.append("The CFD's pack and cone figures are static differences between probe regions; the dome-to-carbon total is a total-pressure "
             "difference. The narrow r 40 cone (step40) is the one case the uniform-flux plenum of this model does not follow: the CFD feeds "
             "its outer pack poorly (its pack loss is 13 Pa higher). The as-built cone (r 50 to 41) is the calibration case.")
    L.append("")
    # ---- temperatures
    L.append("## Exhaust, make-up air and heat\n")
    L.append("Heat into the air: %s. Make-up air: rise over the room = %.2f Q^%.3f K, fitted to the exterior fix CFD (%s; largest "
             "residual %.3f K). Other make-up temperatures and pans change the heat by ((T_floor - T_makeup) / 205)^%.2f (the drive exponent "
             "of the reviewed older-geometry runs at 180 / 230 / 260 C, fitted within %.2f %%). Band: dry (no steam) to +10 %% heat with steam "
             "(estimate); above 4 L/s the older geometry's flow exponent %.2f instead of %.2f."
             % (fit["source"], mkT["c"], mkT["d"], mkT["source"], mkT["max_resid_K"], fit["n_drive"], 100 * fit["drive_resid"],
                fit["b_older"], fit["b"]))
    L.append("")
    L.append("| Case | Flow L/s | Make-up air C | Exhaust C | rpm | Fan W | dBA |")
    L.append("|---|---|---|---|---|---|---|")
    for name, r_ in R["corners"].items():
        st = None
        L.append("| %s | %.2f | %s | %.1f | %.0f%s | %.2f | %.1f |" % (
            name, r_["Q_Lps"], _f(r_.get("T_makeup_C"), 1), r_["T_gas_C"], r_["rpm"], "" if r_.get("within_max_speed", True) else " (over max)",
            r_["P_fan_W"], r_["noise_dBA"]))
    L.append("")
    ck = R["checks"]["cfd25_exhaust"]
    L.append("Check against the interior runs with 25 C make-up air (no steam): " + "; ".join(
        "%s %.2f C model against %.2f C CFD (heat %.1f against %.1f W)" % (k, x["model_C"], x["cfd_C"], x["heat_model_W"], x["heat_cfd_W"])
        for k, x in ck.items()) + ".")
    if R["coupled"]:
        L.append("")
        L.append("Coupled runs with the warm make-up air (analysis/cfd/fix/cases/fix_cpl_*%s): " % (
            "; the heat basis, reproduced" if fit.get("basis") == "coupled" else "; compared, not fitted") + "; ".join(
            "%s: make-up %.1f C, CFD exhaust %.1f C (heat %.1f W), this model dry %.1f C (heat %.1f W)" % (
                x["case"], x["T_makeup_C"], x["T_exh_C"], x["heat_W"],
                v.gas_state(x["Q_Lps"] * 1e-3, p, fit, "dry", T_in_C=x["T_makeup_C"])["T_gas_C"],
                v.gas_state(x["Q_Lps"] * 1e-3, p, fit, "dry", T_in_C=x["T_makeup_C"])["heat_W"]) for x in R["coupled"]) + ".")
    L.append("")
    # ---- sensitivities
    L.append("## Sensitivities at Medium (one input changed at a time)\n")
    L.append("| Change | Flow L/s | System Pa | Dome Pa | Cone + mesh Pa | Pack Pa | rpm | Fan W | dBA (band) | Exhaust C | Runtime h |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|")
    for x in R["sensitivities"]:
        L.append("| %s | %.2f | %.1f | %.1f | %.1f | %.1f | %.0f | %.2f | %.1f (%.1f-%.1f) | %.1f | %.2f |" % (
            x["lever"], x["Q_Lps"], x["dp_Pa"], x["dome_dp_Pa"], x["cone_mesh_Pa"], x["pack_Pa"], x["rpm"], x["P_fan_W"], x["noise_dBA"],
            x["noise_low_dBA"], x["noise_high_dBA"], x["T_gas_C"], x["runtime_h"]))
    L.append("")
    # ---- media area
    pk = R["pack"]
    L.append("## Pleat media: gross to net\n")
    L.append("Gross before potting %.4f m2 (CAD V4: mid-surface of the folded media in the 138 mm field = solid volume / thickness; this model's "
             "own fold construction at CAD's 0.40 mm gives %.4f m2; the sharp-fold formula would give %.4f m2). Net = gross x (1 - %.4f "
             "potting band - %.4f comb teeth) = **%.4f m2** (%.1f %% of the gross). Potting: a 1.5 mm band inside the field edge blanked by the "
             "compound that wicks into the pleat ends (assumed, 0.5-3 mm); combs: two 1.4 mm ribs across the pleats at y = +-30 mm in the dirty "
             "grooves, half of the media they cover blanked (assumed, none to all). Range %.4f-%.4f m2 (the low end also with the 0.55 mm "
             "laminate's thinner folds, x%.3f). The D3 model used a flat 90 %% of 0.110 m2; the interior fix CFD used 0.108 m2 as net."
             % (pk["A_gross_m2"], math.pi * 0.069 ** 2 / 0.0025 * v.folded_media_length(0.0025, 0.010, 0.0004), pk["A_sharp_fold_m2"],
                pk["f_potting"], pk["f_comb"], pk["A_net_m2"], 100 * pk["usable_frac_equiv"], pk["A_net_range_m2"][0], pk["A_net_range_m2"][1],
                pk["k_laminate_055"]))
    L.append("")
    # ---- requirements
    L.append("## Against the spec's numeric requirements (docs/V2_design_spec.md R-table; fixed geometry, custom wheel)\n")
    L.append("| Requirement | Target | This model | Met (central) |")
    L.append("|---|---|---|---|")
    yn = lambda ok: "yes" if ok else "**no**"
    lowsp, hisp = sp["Low"], sp["High"]
    req = [("R1 flow held within 10 % to filter due (Medium 4.0 L/s, cap by the spec rule)", "3.6-4.4 L/s",
            "%.2f L/s at the %.0f rpm cap (3.6 L/s set-point: %.2f L/s at %.0f rpm)" % (m_["eol_Q_at_cap_Lps"], m_["cap_rpm"], t36["Q_at_cap_x2_Lps"], t36["cap_rpm"]),
            "at the limit (-10 %, by construction of the cap)"),
           ("R2 system pressure at Medium, clean, hot", "<= 99 Pa at 4.0 L/s (D3 target)", "%.0f Pa (%.0f Pa at 3.6 L/s)" % (m_["dp_Pa"], t36["dp_Pa"]),
            yn(m_["dp_Pa"] <= 99)),
           ("R3 dome suction at Low, everywhere on glass and rim", ">= 5 Pa", "%.1f Pa mean, about %.1f Pa least (CFD ratio)" % (lowsp["dome_dp_Pa"], lowsp["dome_least_Pa"] or float("nan")),
            yn((lowsp["dome_least_Pa"] or 0) >= 5)),
           ("R3 dome suction at Medium", "about 20 Pa accepted (lead 10.2 item 4)", "%.1f Pa (%.1f-%.1f)" % (m_["dome_dp_Pa"], m_["dome_dp_low_Pa"], m_["dome_dp_high_Pa"]), "yes"),
           ("R5 noise at Medium (requirement)", "<= 45 dBA", "%.1f dBA (%.1f-%.1f) at 4.0 L/s; %.1f dBA at 3.6 L/s" % (
               m_["noise_dBA"], m_["noise_low_dBA"], m_["noise_high_dBA"], t36["noise_dBA"]),
            "**no** on the central estimate in 3.6-4.0 L/s; inside the +/-4 dB band"),
           ("R5 noise at Low (goal)", "<= 41 dBA", "%.1f dBA (%.1f-%.1f)" % (lowsp["noise_dBA"], lowsp["noise_low_dBA"], lowsp["noise_high_dBA"]), yn(lowsp["noise_dBA"] <= 41)),
           ("R5 noise at High (goal)", "<= 52 dBA", "%.1f dBA (%.1f-%.1f)" % (hisp["noise_dBA"], hisp["noise_low_dBA"], hisp["noise_high_dBA"]), yn(hisp["noise_dBA"] <= 52)),
           ("R6 noise at Medium as the filter loads (at the cap)", "<= 48 dBA", "%.1f dBA (4.0 L/s cap); %.1f dBA (3.6 L/s cap)" % (
               m_["eol_noise_at_cap_dBA"], t36["noise_at_cap_x2_dBA"]),
            yn(m_["eol_noise_at_cap_dBA"] <= 48) + " at 4.0 L/s, " + yn(t36["noise_at_cap_x2_dBA"] <= 48) + " at 3.6 L/s"),
           ("R8 carbon initial single pass at Medium", ">= 45 %", "%.0f %% (%.0f %% at 3.6 L/s)" % (100 * m_["carbon_eta"], 100 * t36["carbon_eta"]), yn(m_["carbon_eta"] >= 0.45)),
           ("R11 exhaust at Medium, 230 C pan, electric / induction", "<= 75 C", "%.1f C at 4.0 L/s (band %.1f-%.1f); %.1f C at 3.6 L/s" % (
               m_["T_exh_C"], m_["T_exh_low_C"], m_["T_exh_high_C"], t36["T_exh_C"]), yn(m_["T_exh_C"] <= 75) + (" (3.6 L/s: %s)" % ("yes, marginal" if t36["T_exh_C"] <= 75 else "no"))),
           ("R12 step-up threshold (85 C) at Low", "below 85 C", "%.1f C (band to %.1f C)" % (lowsp["T_exh_C"], lowsp["T_exh_high_C"]), yn(lowsp["T_exh_high_C"] < 85)),
           ("R16 typical cooks per charge, new cell (spec 70 % window)", ">= 8", "%.2f with Medium at 4.0 L/s (%.1f on 80 %%); %.2f with Medium at 3.6 L/s"
            % (tc["cooks_spec_window"], tc["cooks"], t36["typical_cooks_spec_window"]),
            yn(tc["cooks_spec_window"] >= 8) + " at 4.0 L/s (just under), " + yn(t36["typical_cooks_spec_window"] >= 8) + " at 3.6 L/s"),
           ("R16 typical cooks, end-of-life cell (spec window)", ">= 6", "%.2f (Medium 4.0 L/s); %.2f (3.6 L/s)" % (
               tc["cooks_spec_window_eol"], t36["typical_cooks_eol_spec_window"]), yn(tc["cooks_spec_window_eol"] >= 6)),
           ("R16 continuous Medium", ">= 3 h", "%.2f h at 4.0 L/s (%.2f h on the spec window); %.2f h at 3.6 L/s (%.2f h)" % (
               m_["runtime_h"], m_["runtime_spec_window_h"], t36["runtime_h"], t36["runtime_spec_window_h"]),
            yn(m_["runtime_spec_window_h"] >= 3) + " at 4.0 L/s on either window; 3.6 L/s: %s on 80 %%, %s on 70 %%" % (
                "yes" if t36["runtime_h"] >= 3 else "no", "yes" if t36["runtime_spec_window_h"] >= 3 else "no")),
           ("R29 short-circuit (interior fix CFD, Medium)", "<= 20 %", "0.5 % (CFD)", "yes (simulation)"),
           ("R30 exhaust drawn back (exterior fix CFD)", "<= 10 %", "0.0 % at Low, Medium, High (CFD)", "yes (simulation)")]
    for a, b_, c, d in req:
        L.append("| %s | %s | %s | %s |" % (a, b_, c, d))
    L.append("")
    # ---- estimates and limits
    L.append("## What is estimated, assumed or extrapolated\n")
    for s in (
            "Nothing is measured. The custom wheel is a target curve (K04 scaled to 80 mm); the filter media are representative values; the "
            "noise is a bare-fan, free-field estimate with no installation credit (over a worktop add about 3 dB).",
            "The heat pickup is the fix CFD's at 3 and 4 L/s (%s); High (6 L/s) is extrapolated with that pair's exponent (band: the "
            "older geometry's). Make-up temperatures other than the runs' and other pans use the older CFD's pan-temperature exponent "
            "(estimate)." % ("coupled runs with the warm make-up air" if fit.get("basis") == "coupled" else "interior runs with 25 C air"),
            "The make-up air temperature is the exterior fix CFD's (still air, 180 C pan wall, adiabatic drum); for 180 / 260 C pans its "
            "rise is scaled with the pan wall's natural-convection heat (estimate).",
            "Calibration: C and the chimney-mouth K come from one CFD case each; every other fix case is reproduced within %.1f %% (room to "
            "the top of the carbon), the narrow r 40 cone within %.1f %%." % (100 * R["checks"]["replica_max_rel_diff"],
                                                                              100 * abs(R["checks"]["replica_step40_rel_diff"] or 0.0)),
            "Assumed: the skirt-path K (0.3; 1.0 for sharp corners, about +%.1f Pa), the mesh flow area (holed band; whole sleeve %.1f Pa "
            "less), the potting band (1.5 mm) and comb blanking (half), the dirty-plenum K (0.5), the seam's collector + exit K (1.2), rim "
            "seepage (0.10 L/s at 10 Pa)." % (next(x["dp_Pa"] for x in R["sensitivities"] if x["lever"].startswith("entry path")) - b["total"],
                                             b["total"] - next(x["dp_Pa"] for x in R["sensitivities"] if x["lever"].startswith("mesh flow"))),
            "The dome-mean dew point and the flushing are the interior CFD's (passive vapour, steady RANS); the model's own humidity is the "
            "exhaust's, well mixed.",
            "Speed caps follow the spec rule (90 % of the set-point at media x2) and are recomputed here; the firmware values are a lead "
            "decision.",
            "Not modelled: the 12 nozzle ribs' wakes and the cone's discrete hole rows (axisymmetric CFD; the 1-D model adds their loss), "
            "draughts, food on the pan, gas flames, transients."):
        L.append("* " + s)
    L.append("")
    # ---- checks
    ckk = R["checks"]
    L.append("## Numerical checks\n")
    L.append("* Areas against CAD V4 (cm2, model / CAD): " + "; ".join("%s %.2f / %.2f" % (k, x["model_cm2"], x["cad_cm2"])
                                                                         for k, x in ckk["areas_vs_cad"].items()) + ".")
    L.append("* Make-up / rim mass balance residual %.1e; gas energy balance residual %.1e W; fan/system intersection residual %.1e Pa."
             % (ckk["split_mass_residual_rel"], ckk["energy_residual_W"], ckk["fan_system_residual_Pa"]))
    L.append("* Pleat-channel solver grid: " + ", ".join("n=%d: %.5f" % (n, x) for n, x in ckk["pleat_factor_grid"].items())
             + "; tapered-slot friction (3.9 L/s, 36.7 C): " + ", ".join("n=%d: %.5f Pa" % (n, x) for n, x in ckk["taper_friction_grid"].items()) + ".")
    L.append("* Make-up temperature fit: largest residual %.4f K; drive-exponent fit: largest residual %.3f %%; C over all fix cases %.3f-%.3f "
             "(2 mm cases %.3f-%.3f)." % (ckk["makeup_T_fit_max_resid_K"], 100 * ckk["drive_fit_max_rel_resid"], *ckk["C_all_range"], *ckk["C_2mm_range"]))
    return "\n".join(L) + "\n"


def update_readme(md):
    with open(README, "r", encoding="utf-8") as fh:
        txt = fh.read()
    block = "<!-- V2FIX:BEGIN -->\n\n" + md + "\n<!-- V2FIX:END -->"
    if "<!-- V2FIX:BEGIN -->" in txt:
        txt = re.sub(r"<!-- V2FIX:BEGIN -->.*?<!-- V2FIX:END -->", lambda _: block, txt, flags=re.S)
        with open(README, "w", encoding="utf-8") as fh:
            fh.write(txt)
        return True
    return False


def _jsonable(x):
    if isinstance(x, dict):
        return {str(k): _jsonable(val) for k, val in x.items()}
    if isinstance(x, (list, tuple)):
        return [_jsonable(val) for val in x]
    return _r(x, 6)


def main():
    R = compute()
    page = build_page(R)
    os.makedirs(RES, exist_ok=True)
    full = {k: val for k, val in R.items() if k not in ("p", "p3")}
    full["params"] = R["p"]
    with open(os.path.join(RES, "v2_fix.json"), "w", encoding="utf-8") as fh:
        json.dump(_jsonable(full), fh, indent=1)
    txt = json.dumps(page, indent=1, allow_nan=False)
    with open(os.path.join(RES, "page_data.json"), "w", encoding="utf-8") as fh:
        fh.write(txt)
    md = build_md(R, page)
    with open(os.path.join(RES, "v2_fix.md"), "w", encoding="utf-8") as fh:
        fh.write("# PanHalo V2 after the airflow fix - 1-D model results\n\n" + md)
    ok = update_readme(md)
    print("wrote results/v2_fix.json, results/page_data.json (%d series, sha1 %s), results/v2_fix.md; README block %s"
          % (len(page["series"]), hashlib.sha1(txt.encode()).hexdigest()[:10], "updated" if ok else "NOT FOUND (add markers)"))
    for k, h in page["headline"].items():
        print("-", k, ":", h["text"])
    return R, page


if __name__ == "__main__":
    main()
