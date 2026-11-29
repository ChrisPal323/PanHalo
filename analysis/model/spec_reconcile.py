"""
Reconciliation of the V2 final 1-D model (v2_final.py) with the spec's sizing script
(analysis/spec_v2/v2_spec_sizing.py) so that there is ONE set of numbers.  The spec script models the
lead-8.3 radial pleat pack, so it is compared with v2_final's 'radial_8_3' variant; the lead-9.2 flat
mini-pleat baseline has no spec-script counterpart.

The spec script still holds the D1 geometry; docs/V2_design_spec.md (D2) Appendix B lists the
overrides with which D2's numbers were produced.  spec_d2_rerun() applies exactly those
overrides IN MEMORY (no project file is edited) and reproduces the D2 document values
(Medium 109.2 Pa, dome 13.5 Pa, 4,550 rpm, 2.45 W, 45.9 dBA).  compare() then lists every
quantity at Low / Medium / High, the relative difference, whether it exceeds 10 %, and which
value is right and why.
"""
from __future__ import annotations

import importlib
import math
import os
import sys

import numpy as np

import panhalo_model as m
import v2_final as v

SPEC_DIR = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "spec_v2"))
D2_OVERRIDES = dict(r_slot_out=0.072, r_basket=0.0725, band_h=0.015, r_mesh=0.0718, cyl_od=0.140, cyl_H=0.018)
D2_POSTS = dict(r=0.062, h=0.0055)          # "slot posts at r 0.062 (assumed), 5.5 mm" (D2 App. B)
D2_DOC = {   # values printed in docs/V2_design_spec.md (D2), for the record
    "total_Pa": {"Low": 81.7, "Medium": 109.2, "High": 171.7},
    "dome_Pa": {"Low": 8.6, "Medium": 13.5, "High": 27.8},
    "rpm": {"Low": 3850, "Medium": 4550, "High": 5900},
    "P_fan_W": {"Low": 1.48, "Medium": 2.45, "High": 5.37},
    "dBA_duty_BC": {"Low": 42.3, "Medium": 45.9, "High": 51.4},
    "media_x2_Pa": {"Low": 136, "Medium": 178, "High": 268},
    "cold_Pa": {"Low": 57, "Medium": 80, "High": 135},
    "T_exh_budget_C": {"Low": 78, "Medium": 74, "High": 68},
    "T_exh_reviewed_C": {"Low": 75, "Medium": 70, "High": 64},
    "runtime_h": {"Low": 4.3, "Medium": 2.6, "High": 1.2},
    "cooks_typical": 9.1, "cbm7530_150_max_Lps": 4.9, "v1_on_v2_cold_Lps": 4.0,
}


def _load_spec():
    if SPEC_DIR not in sys.path:
        sys.path.insert(0, SPEC_DIR)
    S = importlib.import_module("v2_spec_sizing")
    return importlib.reload(S)          # fresh module state (D1 geometry) every call


def spec_d2_rerun():
    """Spec script with the D2 Appendix B overrides applied in memory.  Returns the module."""
    S = _load_spec()
    G, A = S.G, S.A
    G.update(D2_OVERRIDES)
    A["slot at posts r58 (net)"] = 2 * math.pi * D2_POSTS["r"] * D2_POSTS["h"] - G["posts"] * G["post_d"] * D2_POSTS["h"]
    A["slot exit r66"] = 2 * math.pi * G["r_slot_out"] * 0.0045
    A["basket band gross"] = 2 * math.pi * G["r_basket"] * G["band_h"]
    A["basket band open"] = A["basket band gross"] * G["band_open"]
    A["mesh sleeve face"] = 2 * math.pi * G["r_mesh"] * G["band_h"]
    A["cartridge outer face"] = math.pi * G["cyl_od"] * G["cyl_H"]
    cart = {"type": "cylinder", "cyl_od_m": G["cyl_od"], "cyl_height_m": G["cyl_H"],
            "pleat_depth_m": (G["cyl_od"] - G["cyl_id"]) / 2, "pleat_pitch_m": G["pitch_id"],
            "usable_frac": 0.95, "tip_width_m": 0.0002, "diameter_m": 0.0, "frame_margin_m": 0.0}
    geo = m.pleat_geometry(cart, G["t_media"])
    A["media (net)"] = geo["A_media"]
    n = 160
    x = np.linspace(0, 1, n + 1)
    w_od = math.pi * G["cyl_od"] / geo["n_pleats"] - 2 * G["t_media"]
    w_id = math.pi * G["cyl_id"] / geo["n_pleats"] - 2 * G["t_media"]
    R_over_mu = S.med["dp_ref_Pa"] / S.meta["v_ref_mps"] / S.mu_ref
    S.geo, S.cart = geo, cart
    S.pf = m.pleat_channel_factor(cart["pleat_depth_m"], geo["flank_m"], np.maximum(w_od * (1 - x), 0.0002),
                                  np.maximum(w_id * x, 0.0002), R_over_mu)
    return S


ELEMENT_MAP = [   # (spec key, v2_final element(s))
    ("make-up path (= dome under-pressure)", v.MAKEUP_ELEMENTS),
    ("basket band + turn", ["basket band + turn"]),
    ("flame-trap mesh (2 x 40-mesh)", ["flame-trap mesh"]),
    ("particulate media (F9/E10-low glass)", ["pleat media"]),
    ("pleat channels", ["pleat channels"]),
    ("core turn + diffuser", ["clean core / plenum + turn into the chimney"]),
    ("carbon honeycomb", ["carbon honeycomb"]),
    ("inlet guard (perforated, 63 %)", ["inlet guard"]),
    ("bellmouth eye K0.15", ["fan eye (bellmouth)"]),
    ("collector + reveal exit K1.2", ["collector + reveal"]),
]

# Why the two numbers differ, and which one is right (keyed by quantity).
VERDICTS = {
    "make-up path (= dome under-pressure)": (
        "both", "Within a few per cent. The spec multiplies the whole K-sum (skirt included) by 1.25 from T_Q5 alone, "
        "uses a constant 4.5 mm slot for the friction over r 42-72 and a fixed 0.10 L/s rim seepage; v2_final "
        "integrates the 6.5 -> 4.5 mm taper, adds the under-deck channel friction, takes C = 1.32 from all three "
        "reviewed CFD runs (skirt uncalibrated) and solves a laminar rim seepage in parallel. v2_final is the more "
        "complete model; the band 1.0 x to 1.76 x the K-sum (README V2.8) covers both."),
    "pleat channels@loaded": (
        "v2_final", "The spec scales the channel term with the media (pleat factor 1.40 kept at media x2). In the "
        "lubrication model the factor falls to 1.23 when the media resistance doubles, because a more resistive "
        "media spreads the flow along the pleat. v2_final is right for 'media resistance doubled'; the spec value "
        "is an upper bound that would apply only if grease also narrowed the channels."),
    "total@loaded": (
        "v2_final", "Follows from the pleat-channel item above (the media term itself agrees)."),
    "heat_W": (
        "v2_final", "The spec budgets use a quadratic through the PRE-review CFD heat (190 / 271 / 344 W, energy "
        "equation unconverged); v2_final fits the reviewed runs (178 / 248 / 318 W, balance closed < 0.1 %). "
        "D2 6.3 itself calls the reviewed values the best estimate."),
    "T_exh_C": (
        "v2_final", "Two effects of opposite sign: reviewed CFD heat (-3.8 K at Medium) and the sensible heat of "
        "0.3 g/s of steam entering at 100 C, which the spec omits (+2.9 K). D2 6.3's 'reviewed CFD' 70 C is the "
        "dry value; v2_final's dry value is 70.2 C."),
    "RH": ("v2_final", "Follows the gas temperature; the dew point (vapour content) agrees."),
    "runtime_h": (
        "both", "Definition, not physics: the task fixes an 80 % usable window; the spec uses 85 % usable minus a "
        "15 % protected reserve (70 % user-visible). With the spec's window v2_final gives the spec's figure "
        "(reported alongside)."),
    "cooks_typical": ("both", "Same window difference as runtime."),
    "cbm7530_150_max_Lps": (
        "v2_final", "The spec's 'about 4.9 L/s at most' is not tied to a gas state. On the V2 final system the "
        "CBM-7530BF-150 reaches 5.4 L/s on the cold bench and 4.0 L/s in the cooking state (hot gas is lighter "
        "and larger in volume). Both are given; 4.9 is neither."),
    "dBA": ("both", "Same duty law; follows the system pressure."),
    "rpm": ("both", "Follows the system pressure and hot volume flow."),
    "P_fan_W": ("both", "Same 24 % wire-to-air; follows the air power."),
}


def _rel(a, b):
    return (a - b) / b if b else float("nan")


def compare(p=None):
    """Rows: quantity, speed, spec value, v2_final value, relative difference, flag > 10 %, verdict.
    The spec scripts model the LD 8.3 radial pack, so the comparison is made on the v2_final variant
    'radial_8_3' (the LD 9.2 baseline is compared with it separately in v2_final_report)."""
    p = p or v.load_v2(variant="radial_8_3")
    S = spec_d2_rerun()
    sysv = v.systems(p)
    F = v.fan("custom_bc80_v2")
    rows = []

    def add(q, spd, a_spec, a_v2, unit, vkey=None, note=None):
        r = _rel(a_v2, a_spec)
        who, why = VERDICTS.get(vkey or q, ("both", note or "Same method and inputs; difference below 10 %."))
        rows.append(dict(quantity=q, speed=spd, spec=a_spec, v2_final=a_v2, unit=unit, rel_diff=r,
                         over_10pct=bool(abs(r) > 0.10), right=who if abs(r) > 0.10 else
                         ("both (difference below 10 %)" if who == "both" else who), why=why))

    for spd, Q in zip(v.SPEEDS, (3.0, 4.0, 6.0)):
        b = S.budget(Q)
        bd = sysv["clean"].breakdown(Q * 1e-3)
        for sk, els in ELEMENT_MAP:
            add(sk, spd, b["dp"][sk], sum(bd["dp"][e] for e in els), "Pa")
        add("total, clean", spd, b["total"], bd["total"], "Pa")
        bl = S.budget(Q, load_mult=2.0)
        bdl = sysv["loaded"].breakdown(Q * 1e-3)
        add("pleat channels, media x2", spd, bl["dp"]["pleat channels"], bdl["dp"]["pleat channels"], "Pa",
            vkey="pleat channels@loaded")
        add("total, media x2", spd, bl["total"], bdl["total"], "Pa", vkey="total@loaded")
        add("total, cold bench", spd, S.budget(Q, cold=True)["total"], sysv["cold"].breakdown(Q * 1e-3)["total"], "Pa")
        st = bd["state"]
        add("heat picked up by the air", spd, b["st"]["P"], st["heat_W"], "W", vkey="heat_W")
        add("exhaust temperature", spd, b["st"]["T"], st["T_gas_C"], "C", vkey="T_exh_C")
        add("exhaust temperature rise", spd, b["st"]["T"] - 25.0, st["T_gas_C"] - 25.0, "K", vkey="T_exh_C")
        add("hot volume flow", spd, b["st"]["Qg"] * 1e3, st["Q_gas"] * 1e3, "L/s")
        add("dew point", spd, b["st"]["dew"], st["T_dew_C"], "C")
        add("relative humidity at the carbon", spd, 100 * b["st"]["RH"], 100 * st["RH"], "%", vkey="RH")
        md = S.mode(Q, spd)
        rec = v.duty_point(F, sysv["clean"], Q, p, spd)
        add("fan speed", spd, md["rpm"], rec["rpm"], "rpm", vkey="rpm")
        add("fan electrical power", spd, md["P_el"], rec["P_fan_W"], "W", vkey="P_fan_W")
        add("noise, duty law BC", spd, md["L_bc"], rec["noise_duty_law_dBA"], "dBA", vkey="dBA")
        add("noise, fan law", spd, md["L_law"], rec["noise_dBA"], "dBA", vkey="dBA")
        rt_spec = D2_DOC["runtime_h"][spd]
        add("continuous runtime", spd, rt_spec, rec["runtime_h"], "h", vkey="runtime_h")
        add("carbon single-pass (initial)", spd, 100 * b["eta_c"], 100 * bd["info"]["carbon"]["eta"], "%")
        add("media velocity", spd, b["vel"]["media_cm_s"], bd["info"]["velocities"]["media_cm_s"], "cm/s")
        add("air-wash wall jet at the exit", spd, b["vel"]["slot_exit"], bd["info"]["velocities"]["slot_exit"], "m/s")
    # single-valued items from the D2 document
    cbm = v.fan("samesky_cbm7530bf_150")
    for state in ("cold", "clean"):
        mx = v.max_point(cbm, sysv[state], p)
        add("CBM-7530BF-150 maximum flow (%s)" % ("cold bench" if state == "cold" else "cooking"), "max",
            D2_DOC["cbm7530_150_max_Lps"], mx["Q_Lps"], "L/s", vkey="cbm7530_150_max_Lps")
    v1 = m.operating_point(v.fan("v1_blower"), sysv["cold"])
    add("V1 blower on V2, cold bench", "max", D2_DOC["v1_on_v2_cold_Lps"], v1["Q_ref"] * 1e3, "L/s")
    tc = typical_cook(p, sysv)
    add("typical cooks per charge (new cell)", "mixed", D2_DOC["cooks_typical"], tc["cooks"], "cooks", vkey="cooks_typical")
    add("typical cooks per charge, spec 70 % window", "mixed", D2_DOC["cooks_typical"], tc["cooks_spec_window"], "cooks")
    return rows, S


D3_RESULTS = os.path.join(SPEC_DIR, "v3_spec_results.json")
D3_ELEMENT_MAP = [   # (D3 key, v2_final element(s)) - D3 models the LD 9.2 flat cartridge, i.e. this model's baseline
    ("make-up path (= dome under-pressure)", v.MAKEUP_ELEMENTS),
    ("basket band", ["basket band + turn"]),
    ("flame-trap mesh (2 x 40-mesh)", ["flame-trap mesh"]),
    ("down-gap + U-turn into the dirty plenum", ["down-gap + U-turn into the dirty plenum"]),
    ("particulate media (F9/E10-low glass)", ["pleat media"]),
    ("pleat channels (10 mm mini-pleat)", ["pleat channels"]),
    ("clean plenum + turn into the chimney", ["clean core / plenum + turn into the chimney"]),
    ("carbon honeycomb", ["carbon honeycomb"]),
    ("inlet guard (63 % open)", ["inlet guard"]),
    ("bellmouth eye K0.15", ["fan eye (bellmouth)"]),
    ("collector + clean-air outlet K1.2", ["collector + reveal"]),
    ("TOTAL", None),
]


def compare_d3(p=None, tol=0.02):
    """The D3 configuration (LD 9.2 flat cartridge, variant 'd3_radial_band'; the baseline until the airflow fix)
    against the D3 spec sizing script's saved results
    (analysis/spec_v2/v3_spec_results.json, written by v3_spec_sizing.py for docs/V2_design_spec.md D3).
    Read-only: the JSON is loaded, the script is not imported.  Returns (rows, meta) or ([], None) if absent.
    Rows flag relative differences above tol (2 %)."""
    import json
    if not os.path.exists(D3_RESULTS):
        return [], None
    with open(D3_RESULTS, "r", encoding="utf-8") as fh:
        d3 = json.load(fh)
    p = p or v.load_v2(variant=v.D3)          # the D3 script models the D3 configuration (record since the airflow fix)
    sysv = v.systems(p)
    F = v.fan("custom_bc80_v2")
    rows = []

    def add(q, spd, a_d3, a_v2, unit):
        if a_d3 is None or a_v2 is None:
            return
        r = _rel(a_v2, a_d3) if a_d3 else float("nan")
        # the D3 file is rounded (2 decimals for Pa, C, W, dBA; whole rpm): a difference is flagged only beyond
        # both the tolerance and the rounding of the stored value
        rows.append(dict(quantity=q, speed=spd, d3=a_d3, v2_final=a_v2, unit=unit, rel_diff=r,
                         over_tol=bool(abs(a_v2 - a_d3) > max(tol * abs(a_d3), 0.51 if unit == "rpm" else 0.0051))))

    for spd, Q, mkey in (("Low", 3.0, "Low"), ("Medium", 4.0, "Medium 4.0"), ("High", 6.0, "High")):
        dq = d3.get("dp", {}).get("%.1f" % Q) or {}
        bd = sysv["clean"].breakdown(Q * 1e-3)
        for k3, els in D3_ELEMENT_MAP:
            add(k3 if els else "total, clean", spd, dq.get(k3), bd["total"] if els is None else sum(bd["dp"][e] for e in els), "Pa")
        st3 = (d3.get("state") or {}).get("%.1f" % Q) or {}
        st = bd["state"]
        add("exhaust temperature", spd, st3.get("T"), st["T_gas_C"], "C")
        add("dew point", spd, st3.get("dew"), st["T_dew_C"], "C")
        add("hot volume flow", spd, st3.get("Qhot"), st["Q_gas"] * 1e3, "L/s")
        md = (d3.get("modes") or {}).get(mkey) or {}
        rec = v.duty_point(F, sysv["clean"], Q, p, spd)
        add("fan speed", spd, md.get("rpm"), rec["rpm"], "rpm")
        add("fan electrical power", spd, md.get("P_el"), rec["P_fan_W"], "W")
        add("noise, duty law BC", spd, md.get("dBA"), rec["noise_duty_law_dBA"], "dBA")
    for k, mult in (("dp_total_media_x2.0", 2.0),):
        x2 = d3.get(k) or {}
        sl = v.SystemV2Final(p, media_mult=mult)
        for spd, Q in (("Low", 3.0), ("Medium", 4.0), ("High", 6.0)):
            add("total, media x%.1f" % mult, spd, x2.get("%.1f" % Q), sl.breakdown(Q * 1e-3)["total"], "Pa")
    meta = dict(source="analysis/spec_v2/v3_spec_results.json", note=d3.get("_note"),
                mtime=os.path.getmtime(D3_RESULTS), tol=tol)
    return rows, meta


def typical_cook(p, sysv=None):
    """Spec 6.4 typical cook (10 min Medium + 2 min High + 5 min run-on at Low) with the custom wheel."""
    sysv = sysv or v.systems(p)
    F = v.fan("custom_bc80_v2")
    tc = p["electrical"]["typical_cook"]
    Wh = 0.0
    for spd, minutes in tc.items():
        Q = p["duty_Lps"][spd]
        rec = v.duty_point(F, sysv["clean"], Q, p, spd)
        Wh += v.battery(rec["P_fan_W"], F, p)["P_drain_W"] * minutes / 60.0
    cell = m.load_batteries()["cells"][p["electrical"]["cell"]]
    E = cell["V_nom"] * cell["capacity_Ah"]
    return dict(Wh_per_cook=Wh, minutes=sum(tc.values()), cooks=E * p["electrical"]["usable_window"] / Wh,
                cooks_eol=E * p["electrical"]["usable_window"] * p["electrical"]["eol_frac"] / Wh,
                cooks_spec_window=E * 0.70 / Wh)


if __name__ == "__main__":
    rows, _ = compare()
    for r in rows:
        flag = "  >10 %" if r["over_10pct"] else ""
        print("%-44s %-7s spec %9.2f  v2_final %9.2f %-6s %+6.1f %%%s" % (
            r["quantity"], r["speed"], r["spec"], r["v2_final"], r["unit"], 100 * r["rel_diff"], flag))
