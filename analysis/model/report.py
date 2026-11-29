"""
PanHalo V2 - results report generated from panhalo_model.py.

    python3 report.py      # writes results/summary.json, results/summary.md and
                           # refreshes the block between the RESULTS markers in README.md

Every number in the tables is computed here from the model; nothing is typed in.
"""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import panhalo_model as m  # noqa: E402

RES = os.path.join(HERE, "results")
FLOWS = (3.0, 5.0, 7.5)


def table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "|" + "|".join(["---"] * len(headers)) + "|"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def f1(x):
    return "%.1f" % x


def f0(x):
    return "%.0f" % x


def band(t):
    return "%.0f (%.0f-%.0f)" % (t[0], t[1], t[2])


def config(preset):
    p = m.load_params(preset=preset)
    s = m.System(p)
    fid, ok = m.select_fan(p, s)
    fid_cat, ok_cat = m.select_fan(p, s, kinds=("catalog",))
    return dict(p=p, sys=s, fan=m.Fan(fid), reaches=ok, fan_catalog=m.Fan(fid_cat), reaches_catalog=ok_cat)


def modes_rows(c, fan, cell):
    rows, data = [], {}
    for mode, q in c["p"]["modes_Lps"].items():
        r = m.evaluate_mode(c["sys"], fan, q * 1e-3, cell)
        data[mode] = {k: v for k, v in r.items() if k not in ("dp_parts",)}
        rows.append([mode, f1(q), ("%.1f" % r["Q_Lps"]) + ("" if r["reached"] else " (max)"), f1(r["Q_gas_Lps"]),
                     f0(r["speed_rpm"]), f0(r["dp_Pa"]), f1(r["P_fan_W"]), "%.0f %%" % (100 * r["eta_total"]),
                     f0(r["T_gas_C"]), f0(r["T_glass_in_C"]), f0(r["T_dew_C"]), "%.0f %%" % (100 * r["RH"]),
                     band(r["noise_1m"]), band(r["noise_05m"]), f0(r["noise_duty_law_1m"]),
                     f0(r["battery"]["runtime_min"]), f1(r["battery"]["sessions"])])
    return rows, data


MODE_HEAD = ["mode", "target L/s", "achieved L/s", "hot gas L/s", "rpm", "dP Pa", "fan W", "wire-to-air",
             "T filter C", "T glass C", "dew pt C", "RH", "dBA 1 m (band)", "dBA 0.5 m (band)",
             "duty-law dBA 1 m", "runtime min", "12-min cooks"]


def collect():
    R, md = {}, []
    cells = m.load_batteries()["cells"]
    cfgs = {"Brief default": config(None), "Variant B": config("variant_B")}
    cell = cells[cfgs["Brief default"]["p"]["battery"]["id"]]

    # ---- 1. operating points --------------------------------------------------------
    for name, c in cfgs.items():
        geo = c["sys"].pleats()
        md.append("### %s - operating points\n" % name)
        md.append("Cartridge: %s, %.0f mm disc, %.0f x %.1f mm pleats, media area %.0f cm2, carbon mode `%s` "
                  "(%.0f g carbon).  " % (c["sys"].media["label"], c["p"]["cartridge"]["diameter_m"] * 1e3,
                                         c["p"]["cartridge"]["pleat_depth_m"] * 1e3,
                                         c["p"]["cartridge"]["pleat_pitch_m"] * 1e3, geo["A_media"] * 1e4,
                                         c["p"]["carbon"]["mode"], 1e3 * c["sys"].carbon_mass()))
        R[name] = {}
        for tag, fan, ok in (("selected fan", c["fan"], c["reaches"]),
                             ("best off-the-shelf fan", c["fan_catalog"], c["reaches_catalog"])):
            rows, data = modes_rows(c, fan, cell)
            R[name][tag] = dict(fan=fan.id, reaches_normal=ok, modes=data)
            md.append("\n**%s: %s** (`%s`; %s). Reaches the normal mode: **%s**.\n"
                      % (tag.capitalize(), fan.label, fan.id, fan.status, "yes" if ok else "NO"))
            md.append(table(MODE_HEAD, rows))
        md.append("")

    # ---- 2. every fan against both systems -------------------------------------------
    md.append("### All fan candidates (clean filter, cooking state)\n")
    md.append("Flow reached at each mode (L/s), speed, electrical power and bare-fan noise at 1 m. "
              "`max` = fan at its maximum speed; `st` = operating left of the stall knee.\n")
    rows = []
    R["fans"] = {}
    for fid in m.load_fans()["fans"]:
        fan = m.Fan(fid)
        row = [fan.label]
        R["fans"][fid] = {}
        for name, c in cfgs.items():
            cellt = []
            for mode, q in c["p"]["modes_Lps"].items():
                r = m.evaluate_mode(c["sys"], fan, q * 1e-3)
                R["fans"][fid].setdefault(name, {})[mode] = dict(Q_Lps=r["Q_Lps"], rpm=r["speed_rpm"], P_W=r["P_fan_W"],
                                                                 dBA=r["noise_1m"][0], reached=r["reached"],
                                                                 stalled=r["stalled"])
                cellt.append("%.1f%s @ %.0f rpm, %.1f W, %.0f dBA%s" % (
                    r["Q_Lps"], "" if r["reached"] else " max", r["speed_rpm"], r["P_fan_W"], r["noise_1m"][0],
                    " st" if r["stalled"] else ""))
            row.append("<br>".join(cellt))
        rows.append(row)
    md.append(table(["fan", "Brief default: low / normal / boost", "Variant B: low / normal / boost"], rows))
    md.append("")

    # ---- 2b. noise cross-checks ------------------------------------------------------------
    md.append("### Noise cross-checks at the Variant B operating points (dBA at 1 m)\n")
    cB_ = cfgs["Variant B"]
    rows = []
    R["noise_crosscheck"] = {}
    for mode, q in cB_["p"]["modes_Lps"].items():
        r = m.evaluate_mode(cB_["sys"], cB_["fan"], q * 1e-3)
        lwa = m.ashrae_fan_lwa(r["Q_gas_Lps"] * 1e-3, r["dp_Pa"], cB_["fan"].type)
        row = dict(bare_fan_law=r["noise_1m"][0], band=r["noise_1m"][1:], duty_law=r["noise_duty_law_1m"],
                   ashrae_lower_bound=lwa - 11.0, installed_k04=r["noise_1m"][0] - 6.0)   # inlet + outlet, free field
        R["noise_crosscheck"][mode] = row
        rows.append([mode, "%.1f L/s, %.0f Pa" % (r["Q_gas_Lps"], r["dp_Pa"]), f0(row["bare_fan_law"]),
                     "%.0f-%.0f" % tuple(row["band"]), f0(row["duty_law"]), f0(row["ashrae_lower_bound"]),
                     f0(row["installed_k04"])])
    md.append(table(["mode", "duty (hot gas)", "bare fan, fan-law scaling of the K04 target",
                     "band used in this model", "duty law of K04 (catalog scroll blowers, bare)",
                     "ASHRAE Kw method (large-fan data: lower bound)",
                     "installed estimate = bare - 6 dB (K04 10.4: contained inlet + lined exhaust)"], rows))
    md.append("\nAll columns are bare-fan levels in the catalog convention: free field (spherical spreading), 1 m from the fan "
              "in free air (the duty law is K04's fit to free-field catalog ratings; the ASHRAE column sums inlet and outlet and "
              "converts with L_p = L_W - 11 dB). Over a table add about 3 dB; a hard-surfaced kitchen reads a further 2-4 dB "
              "higher (K04 10.3-10.4). None of these is a measurement.")
    md.append("")

    # ---- 3. pressure breakdown ----------------------------------------------------------
    md.append("### Pressure-loss breakdown (Pa, clean filter, cooking state, selected fan's inlet diameter)\n")
    for name, c in cfgs.items():
        rows = []
        R.setdefault("breakdown", {})[name] = {}
        bds = [c["sys"].breakdown(q * 1e-3, c["fan"].inlet_d) for q in FLOWS]
        for g in m.GROUPS:
            rows.append([g] + [f1(b["dp"][g]) for b in bds] + ["%.0f %%" % (100 * bds[1]["dp"][g] / bds[1]["total"])])
        rows.append(["**Total**"] + ["**%.0f**" % b["total"] for b in bds] + ["100 %"])
        loaded = [c["sys"].dp_total(q * 1e-3, c["fan"].inlet_d, c["p"]["cartridge"]["loading_double_gm2"]) for q in FLOWS]
        rows.append(["Total, loaded filter (media dP x 2)"] + [f0(x) for x in loaded] + [""])
        cold = m.System(c["p"], thermal="cold")
        rows.append(["Total, cold bench (25 C, no pan heat)"] + [f0(cold.dp_total(q * 1e-3, c["fan"].inlet_d)) for q in FLOWS] + [""])
        for q, b in zip(FLOWS, bds):
            R["breakdown"][name]["%.1f" % q] = dict(b["dp"], total=b["total"])
        fi = bds[1]["info"]["filter"]
        md.append("**%s** - media velocity at 5 L/s %.1f cm/s, pleat-channel factor %.2f, MPPS efficiency at that velocity "
                  "%.1f %%, mesh face velocity at 7.5 L/s %.0f %% of the flooding velocity.\n"
                  % (name, 100 * fi["v_media"], fi["pleat_factor"], 100 * fi["eta_mpps"],
                     100 * bds[2]["info"]["mesh"]["flood_frac"]))
        md.append(table(["element", "3 L/s", "5 L/s", "7.5 L/s", "share at 5 L/s"], rows))
        md.append("")

    # ---- 4. make-up split and dome under-pressure ---------------------------------------
    md.append("### Make-up air split and dome under-pressure (cold inflow, dome gas 60 C, make-up air = the whole exhaust flow, no vapour source)\n")
    md.append("The operating-point tables above subtract the 0.3 g/s of vapour from the make-up air and use the computed dome-gas "
              "temperature, so their dome under-pressure is lower (%.1f Pa at 5 L/s on the brief default).\n"
              % R["Brief default"]["selected fan"]["modes"]["normal"]["dp_dome_Pa"])
    rows = []
    R["inlet"] = {}
    variants = [("Scheme T, brief default (rim leak = Cd 0.61 orifice, 6.6 cm2)", {}, None),
                ("Scheme T, rim leak 2 cm2 (K03 nominal)", {"rim_leak": {"gap_h_m": 2.0e-4 / 0.88}}, None),
                ("Scheme T, CFD-like geometry (slot rim leak 0.75 x 4 mm, no entry losses)", {}, "cfd_like"),
                ("Scheme T, air-wash slot 6 mm", {"airwash": {"slot_h_m": 0.006}}, None),
                ("Scheme R (no air-wash, 16 cm2 rim gap)", {}, "scheme_R")]
    for lab, over, preset in variants:
        p = m.load_params(over, preset=preset)
        g = m.geom(p)
        cells_ = []
        R["inlet"][lab] = {}
        for q in FLOWS:
            sp = m.inlet_split(m.rho_ambient(p["ambient"]) * q * 1e-3, p, g, 60.0)
            R["inlet"][lab]["%.1f" % q] = dict(dp_rim=sp["dp_rim"], frac_airwash=sp["frac_airwash"],
                                               V_slot=sp["V_slot_exit"], V_leak=sp["V_leak"])
            cells_.append("%.1f Pa, %.0f %% air-wash, slot %.1f m/s, rim %.1f m/s" % (
                sp["dp_rim"], 100 * (sp["frac_airwash"] if sp["frac_airwash"] == sp["frac_airwash"] else 0.0),
                sp["V_slot_exit"], sp["V_leak"]))
        rows.append([lab] + cells_)
    md.append(table(["case", "3 L/s", "5 L/s", "7.5 L/s"], rows))
    p0 = cfgs["Brief default"]["p"]
    sp5 = m.inlet_split(m.rho_ambient(p0["ambient"]) * 5e-3, p0, None, 60.0)
    md.append("\nAir-wash path loss parts at 5 L/s (brief default), Pa: "
              + ", ".join("%s %.2f" % kv for kv in sp5["parts_airwash"].items()) + ".")
    H = 0.065
    R["containment"] = dict(stack_head_60C=m.stack_head(60, 25, H), stack_head_150C=m.stack_head(150, 25, H),
                            v_min_60C=m.min_inflow_velocity(60, 25, H), v_min_150C=m.min_inflow_velocity(150, 25, H),
                            Q_min_top_inflow_60C_Lps=1e3 * m.min_flow_for_top_inflow(p0, 60.0),
                            Q_min_top_inflow_150C_Lps=1e3 * m.min_flow_for_top_inflow(p0, 150.0))
    cn = R["containment"]
    md.append("\nContainment: stack head of the 65 mm dome %.2f Pa (gas 60 C) to %.2f Pa (150 C); the inflow velocity "
              "whose dynamic head equals it is %.2f-%.2f m/s; the under-pressure at the air-wash slot stays positive "
              "for any exhaust flow above %.2f L/s (60 C) / %.2f L/s (150 C)."
              % (cn["stack_head_60C"], cn["stack_head_150C"], cn["v_min_60C"], cn["v_min_150C"],
                 cn["Q_min_top_inflow_60C_Lps"], cn["Q_min_top_inflow_150C_Lps"]))
    md.append("")

    # ---- 5. thermal ------------------------------------------------------------------------
    md.append("### Temperatures (steady, empty pan, 0.3 g/s vapour, electric/induction hob)\n")
    rows = []
    R["thermal"] = {}
    for Tf in (180.0, 230.0, 260.0):
        Tw = p0["pan"]["T_wall_C"] * Tf / p0["pan"]["T_floor_C"]
        cells_ = []
        for q in FLOWS:
            th = m.thermal_steady(p0, q * 1e-3, T_floor_C=Tf, T_wall_C=Tw)
            R["thermal"]["pan%.0f_Q%.1f" % (Tf, q)] = {k: th[k] for k in ("T_gas_C", "T_glass_in_C", "T_glass_out_C",
                                                                         "T_module_C", "pan_heat_W", "closure_W")}
            cells_.append("gas %.0f, glass %.0f, tray %.0f" % (th["T_gas_C"], th["T_glass_in_C"], th["T_module_C"]))
        rows.append(["pan floor %.0f C (wall %.0f C)" % (Tf, Tw)] + cells_)
    pg = m.load_params(preset="gas_hob")
    R["gas_hob_T_gas_5"] = m.thermal_steady(pg, 5e-3)["T_gas_C"]
    rows.append(["pan 230 C, make-up air 90 C (gas hob sensitivity)"] + [
        "gas %.0f, glass %.0f, tray %.0f" % (t["T_gas_C"], t["T_glass_in_C"], t["T_module_C"])
        for t in (m.thermal_steady(pg, q * 1e-3) for q in FLOWS)])
    pf = m.load_params({"pan": {"food_cover_frac": 0.6}})
    rows.append(["pan 230 C, 60 % of the floor covered by wet food at 100 C"] + [
        "gas %.0f, glass %.0f, tray %.0f" % (t["T_gas_C"], t["T_glass_in_C"], t["T_module_C"])
        for t in (m.thermal_steady(pf, q * 1e-3) for q in FLOWS)])
    md.append(table(["case (temperatures in C)", "3 L/s", "5 L/s", "7.5 L/s"], rows))
    gc = {q: m.glass_temperature_compare(p0, q * 1e-3) for q in FLOWS}
    off = m.fan_off_state(p0)
    th5 = m.thermal_steady(p0, 5e-3)
    R["thermal"]["glass_compare"] = {str(q): gc[q] for q in FLOWS}
    R["thermal"]["fan_off"] = {k: off[k] for k in ("T_gas_C", "T_glass_in_C", "T_module_C", "Q_chimney")}
    R["thermal"]["heat_flows_5Lps"] = {k: float(v) for k, v in th5["q_W"].items()}
    md.append("\nGlass (mean inner surface) with air-wash vs rim-only make-up: "
              + "; ".join("%.1f L/s: %.0f C vs %.0f C" % (q, gc[q]["T"]["T_glass_in_C"], gc[q]["R"]["T_glass_in_C"])
                          for q in FLOWS)
              + ". Fan off over a 230 C pan: chimney flow %.2f L/s, dome gas %.0f C, glass %.0f C, tray %.0f C."
              % (1e3 * off["Q_chimney"], off["T_gas_C"], off["T_glass_in_C"], off["T_module_C"]))
    q = th5["q_W"]
    md.append("\nHeat balance at 5 L/s, 230 C pan (W): floor convection %.0f, wall convection %.0f, radiation from the pan "
              "%.0f (to glass %.0f, to tray/basket %.0f), vapour sensible %.0f; carried away by the exhaust %.0f, "
              "lost through the glass %.0f. Closure error %.1e W."
              % (q["floor_conv"], q["wall_conv"], q["rad_floor"] + q["rad_wall"], q["rad_to_glass"], q["rad_to_module"],
                 q["vapour_sensible"], q["exhaust_sensible"], q["loss_to_room"], abs(th5["closure_W"])))
    md.append("")

    # ---- 6. moisture -----------------------------------------------------------------------
    md.append("### Moisture (room 25 C / 50 % RH, pan 230 C)\n")
    rows = []
    R["moisture"] = {}
    for ev in (0.1, 0.3, 0.6, 1.0):
        cells_ = []
        for qf in FLOWS:
            th = m.thermal_steady(p0, qf * 1e-3, evap_gps=ev)
            ms = m.moist_state(qf * 1e-3, ev * 1e-3, th["T_gas_C"], p0["ambient"])
            fog, sat = m.fog_on_mixing(th["T_gas_C"], ms["w"], p0["ambient"])
            R["moisture"]["evap%.1f_Q%.1f" % (ev, qf)] = dict(T_dew_C=ms["T_dew_C"], RH=ms["RH"], T_gas_C=th["T_gas_C"],
                                                             fog=fog, peak_saturation=sat)
            cells_.append("dew %.0f C, RH %.0f %%, gas %.0f C%s" % (ms["T_dew_C"], 100 * ms["RH"], th["T_gas_C"],
                                                                    ", exhaust fogs" if fog else ""))
        rows.append(["%.1f g/s" % ev] + cells_)
    md.append(table(["evaporation", "3 L/s", "5 L/s", "7.5 L/s"], rows))
    R["moisture"]["steam_burst_capacity_gps"] = {str(qf): m.steam_burst_capacity_gps(
        qf * 1e-3, m.thermal_steady(p0, qf * 1e-3)["T_gas_C"], p0["ambient"]) for qf in FLOWS}
    md.append("\nSteam-burst capacity (evaporation rate at which the steam volume equals the exhaust flow): "
              + ", ".join("%.1f g/s at %s L/s" % (v, k) for k, v in R["moisture"]["steam_burst_capacity_gps"].items()) + ".")
    md.append("")

    # ---- 7. battery -------------------------------------------------------------------------
    cB = cfgs["Variant B"]
    md.append("### Battery runtime - Variant B with %s\n" % cB["fan"].label)
    res = {mode: m.evaluate_mode(cB["sys"], cB["fan"], qm * 1e-3) for mode, qm in cB["p"]["modes_Lps"].items()}
    rows = []
    R["battery"] = {}
    pb = cB["p"]
    for cid, cl in cells.items():
        row = [cl["label"], "%.1f" % (cl["V_nom"] * cl["capacity_Ah"])]
        R["battery"][cid] = {}
        for mode in res:
            b = m.battery_runtime(cl, res[mode]["P_load_W"], pb["electronics"]["boost_eff"], pb["battery"]["usable_frac"],
                                  1.0, pb["battery"]["session_min"])
            R["battery"][cid][mode] = b
            row.append("%.0f min / %.1f cooks (%.2f C)" % (b["runtime_min"], b["sessions"], b["C_rate"]))
        rows.append(row)
    md.append(table(["cell", "Wh nominal"] + ["%s (%.1f L/s, %.1f W load)" % (k, v["Q_Lps"], v["P_load_W"])
                                             for k, v in res.items()], rows))
    md.append("\nFresh cell, %.0f %% usable capacity, %.0f %% converter efficiency, %.0f-minute cooks, no run-on. "
              "End of life (%.0f %% capacity): multiply by %.1f."
              % (100 * pb["battery"]["usable_frac"], 100 * pb["electronics"]["boost_eff"], pb["battery"]["session_min"],
                 100 * pb["battery"]["eol_frac"], pb["battery"]["eol_frac"]))
    md.append("")

    # ---- 8. filter and carbon life ------------------------------------------------------------
    md.append("### Filter loading and carbon life (placeholder constants - order of magnitude only)\n")
    rows = []
    R["life"] = {}
    for name, c in cfgs.items():
        lo = m.cooks_to_loading(c["p"], c["sys"])
        ca = m.carbon_life_cooks(c["p"], c["sys"])
        bd = c["sys"].breakdown(5e-3, c["fan"].inlet_d)
        R["life"][name] = dict(loading=lo, carbon=ca, eta_carbon=(bd["info"]["carbon"] or {}).get("eta"),
                               carbon_flags={k: (bd["info"]["carbon"] or {}).get(k) for k in ("flag_low_Re", "flag_shallow")},
                               ebct_ms=1e3 * (bd["info"]["carbon"] or {}).get("ebct_s", float("nan")))
        rows.append([name, "%.2f" % lo["gm2_per_cook"], f0(lo["cooks"]), "%.0f" % ca["carbon_g"],
                     "%.0f %%" % (100 * R["life"][name]["eta_carbon"]), "%.1f" % R["life"][name]["ebct_ms"],
                     f0(ca["cooks"])])
    md.append(table(["configuration", "fine smoke on media g/m2 per cook", "cooks until media dP doubles",
                     "carbon g", "carbon initial single-pass (upper bound)", "empty-bed contact ms",
                     "cooks to carbon capacity"], rows))
    ck = p0["cooking"]
    md.append("\nAssumes %.0f mg/min fine smoke (K03), dP doubling at %.0f g/m2 (placeholder), %.0f mg/min adsorbable vapour "
              "(K03), %.0f %% carbon working capacity (placeholder), %.0f-minute cooks. Coarse grease reaching the mesh: "
              "%.2f g per cook (K03, %.0f mg/min)."
              % (ck["pm_fine_emission_mg_min"], p0["cartridge"]["loading_double_gm2"], ck["voc_mg_min"],
                 100 * ck["carbon_capacity_frac"], ck["session_min"],
                 m.cooks_to_loading(p0, cfgs["Brief default"]["sys"])["mesh_g_per_cook"], ck["coarse_grease_mg_min"]))
    md.append("")

    # ---- 9. cartridge options ---------------------------------------------------------------------
    md.append("### Cartridge options (system pressure in Pa at 3 / 5 / 7.5 L/s, clean, cooking state)\n")
    opts = [("E11 glass combi, 92 mm, 20 x 3.0 (brief default)", {}),
            ("MERV 15 combi, 92 mm, 20 x 3.0 (brief alternative)", {"cartridge": {"media": "MERV15_glass"}}),
            ("E11 glass combi, 92 mm, 20 x 3.5", {"cartridge": {"pleat_pitch_m": 0.0035}}),
            ("E11 glass plain, 92 mm, 20 x 2.5, no carbon", {"cartridge": {"pleat_pitch_m": 0.0025}, "carbon": {"mode": "none"}}),
            ("E11 glass plain, 92 mm, 40 x 2.5, no carbon", {"cartridge": {"pleat_pitch_m": 0.0025, "pleat_depth_m": 0.040},
                                                              "carbon": {"mode": "none"}}),
            ("E11 glass plain, 110 mm, 30 x 2.5, no carbon", {"cartridge": {"pleat_pitch_m": 0.0025, "pleat_depth_m": 0.030,
                                                                             "diameter_m": 0.110}, "carbon": {"mode": "none"}}),
            ("E10 glass plain, 110 mm, 30 x 2.5, no carbon", {"cartridge": {"media": "E10_glass", "pleat_pitch_m": 0.0025,
                                                                             "pleat_depth_m": 0.030, "diameter_m": 0.110},
                                                              "carbon": {"mode": "none"}}),
            ("E11 electret PP plain, 110 mm, 30 x 2.5, no carbon", {"cartridge": {"media": "E11_electret_PP", "pleat_pitch_m": 0.0025,
                                                                                   "pleat_depth_m": 0.030, "diameter_m": 0.110},
                                                                    "carbon": {"mode": "none"}}),
            ("E11 glass plain, 110 mm, 30 x 2.5 + 8 mm bed of 3 mm pellets on 85 cm2 (Variant B)",
             {"cartridge": {"pleat_pitch_m": 0.0025, "pleat_depth_m": 0.030, "diameter_m": 0.110},
              "carbon": {"mode": "bed", "bed_granule_d_m": 0.003, "bed_depth_m": 0.008, "bed_face_area_m2": 0.0085}}),
            ("E11 glass plain, 110 mm, 30 x 2.5 + 8 mm bed of 2 mm granules on 150 cm2",
             {"cartridge": {"pleat_pitch_m": 0.0025, "pleat_depth_m": 0.030, "diameter_m": 0.110},
              "carbon": {"mode": "bed", "bed_granule_d_m": 0.002, "bed_depth_m": 0.008, "bed_face_area_m2": 0.0150}})]
    rows = []
    R["cartridge_options"] = {}
    for lab, over in opts:
        cells_ = [lab]
        for pres in (None, "variant_B"):
            base = m.load_params(preset=pres)
            ov = json.loads(json.dumps(over))
            if pres == "variant_B":
                ov.setdefault("cartridge", {}).setdefault("diameter_m", 0.092)
                ov["cartridge"].setdefault("pleat_depth_m", 0.020)
                ov["cartridge"].setdefault("pleat_pitch_m", 0.003)
                ov["cartridge"].setdefault("media", "E11_glass")
                ov.setdefault("carbon", {"mode": "combi"})
            p = m.load_params(ov, preset=pres)
            s = m.System(p)
            dps = [s.dp_total(q * 1e-3) for q in FLOWS]
            bd = s.breakdown(5e-3)
            R["cartridge_options"].setdefault(lab, {})[pres or "brief"] = dict(
                dp=dps, A_media_cm2=bd["info"]["filter"]["A_media"] * 1e4, eta_mpps=bd["info"]["filter"]["eta_mpps"])
            cells_.append("%.0f / %.0f / %.0f" % tuple(dps))
            if pres is None:
                cells_.insert(1, "%.0f" % (bd["info"]["filter"]["A_media"] * 1e4))
                cells_.insert(2, "%.1f %%" % (100 * bd["info"]["filter"]["eta_mpps"]))
        rows.append(cells_)
    md.append(table(["cartridge", "media cm2", "MPPS eff. at 5 L/s", "brief passages", "low-loss passages (Variant B)"], rows))
    md.append("")

    # ---- 10. V1 ---------------------------------------------------------------------------------------
    md.append("### V1 prototype (bench condition, assumed losses)\n")
    fan = m.Fan("v1_blower")
    rows = []
    R["V1"] = {}
    for sealed in (True, False):
        s1 = m.SystemV1(sealed_rim=sealed)
        op = m.operating_point(fan, s1)
        n = s1.noise(fan, op)
        d = op["breakdown"]["dp"]
        key = "rim sealed" if sealed else "rim leaking 6.6 cm2"
        R["V1"][key] = dict(Q_Lps=op["Q_ref"] * 1e3, dp=op["dp"], stalled=op["stalled"], dp_parts=d,
                            V_hole=op["breakdown"]["info"]["V_hole"], noise=n["total_dBA"],
                            ebct_carbon_ms=1e3 * op["breakdown"]["info"]["ebct_carbon_s"])
        rows.append([key, "%.1f (%.0f %% of free air)" % (op["Q_ref"] * 1e3, 100 * op["Q_ref"] / fan.Q_free),
                     "%.0f (%.0f %% of shut-off)" % (op["dp"], 100 * op["dp"] / fan.dP_shutoff),
                     "yes" if op["stalled"] else "no", "%.0f" % d["Make-up holes + rim"],
                     "%.0f" % (d["100-micron pad"] + d["Carbon sheet"]), "%.1f" % op["breakdown"]["info"]["V_hole"],
                     "%.1f" % (1e3 * op["breakdown"]["info"]["ebct_carbon_s"]), "%.0f" % n["total_dBA"]])
    md.append(table(["case", "flow L/s", "fan pressure Pa", "in stall region", "lost in make-up holes Pa",
                     "pad + carbon sheet Pa", "hole jet m/s", "carbon contact ms", "bare-fan dBA 1 m"], rows))
    v2fan = m.operating_point(fan, cfgs["Brief default"]["sys"])
    R["V1"]["v1_blower_on_brief_default"] = dict(Q_Lps=v2fan["Q_ref"] * 1e3, dp=v2fan["dp"])
    md.append("\nThe same V1 blower on the brief-default V2 cartridge would deliver only %.1f L/s (%.0f Pa)."
              % (v2fan["Q_ref"] * 1e3, v2fan["dp"]))
    md.append("")

    # ---- 11. transient ------------------------------------------------------------------------------------
    md.append("### Module / battery transient (15 min cook at 5 L/s over a 230 C pan, then 20 min; placeholder thermal network)\n")
    rows = []
    R["transient"] = {}
    for key, lab in (("run_on", "fan runs on at 3 L/s"), ("off", "fan off, burner off"),
                     ("burner_on", "fan off, pan stays at 230 C")):
        tr = m.transient_module(p0, soak=key)
        R["transient"][key] = {k: tr[k] for k in ("T_batt_max_C", "T_upper_max_C", "T_lower_max_C", "ok_discharge")}
        R["transient"][key]["T_batt_end_C"] = float(tr["T_batt_C"][-1])
        rows.append([lab, f0(tr["T_lower_max_C"]), f0(tr["T_upper_max_C"]), f0(tr["T_batt_max_C"]),
                     f0(tr["T_batt_C"][-1])])
    md.append(table(["soak scenario", "tray/basket max C", "upper housing max C", "battery max C", "battery at 35 min C"], rows))
    md.append("")

    # ---- 12. plume ----------------------------------------------------------------------------------------
    md.append("### Open-pan plume (lid off or tilted)\n")
    D = 2 * p0["pan"]["r_rim_m"]
    rows = []
    R["plume"] = {}
    for phi in (m.open_pan_convective_power(p0), 250.0, 400.0, 1500.0):
        R["plume"]["%.0f W" % phi] = {str(z): 1e3 * m.plume_flow_vdi(phi, z, D) for z in (0.05, 0.115, 0.3)}
        rows.append(["%.0f W" % phi] + ["%.1f" % (1e3 * m.plume_flow_vdi(phi, z, D)) for z in (0.05, 0.115, 0.3)]
                    + ["%.1f" % (1e3 * m.plume_flow_mtt(phi, 0.115 + 1.26 * D))])
    md.append(table(["convective power", "at rim height (50 mm) L/s", "at dome-ceiling height (115 mm) L/s",
                     "at 300 mm L/s", "MTT form at 115 mm L/s"], rows))
    md.append("\nFirst row = natural convection of the bare pan surfaces alone (model); 250 / 400 W = electric/induction "
              "nominal / worst case, 1500 W = gas (research/K03).")
    md.append("")

    # ---- 13. numerical checks -------------------------------------------------------------------------------
    md.append("### Numerical checks\n")
    chk = {}
    s0 = cfgs["Brief default"]["sys"]
    geo = s0.pleats()
    meta = s0.media_db["_meta"]
    chk["pleat_factor_n"] = {n: m.pleat_factor(p0["cartridge"], geo, s0.media, meta, p0["carbon"]["combi_dp_ref_Pa"], n=n)
                             for n in (40, 80, 160, 320)}
    base = (m.VF_RAYS, m.VF_SEED)
    tg = {}
    for rays, seed in ((100000, 1), (300000, 7), (300000, 11), (1000000, 3)):
        m.VF_RAYS, m.VF_SEED = rays, seed
        th = m.thermal_steady(p0, 5e-3)
        tg["%d rays, seed %d" % (rays, seed)] = (th["T_gas_C"], th["T_glass_in_C"], th["T_module_C"])
    m.VF_RAYS, m.VF_SEED = base
    chk["view_factor_sensitivity"] = tg
    chk["thermal_closure_W"] = max(abs(m.thermal_steady(p0, q * 1e-3)["closure_W"]) for q in FLOWS)
    sp = m.inlet_split(m.rho_ambient(p0["ambient"]) * 5e-3, p0, None, 60.0)
    chk["inlet_mass_residual"] = abs(sp["m_airwash"] + sp["m_leak"] - m.rho_ambient(p0["ambient"]) * 5e-3)
    cBf = cfgs["Variant B"]
    op = m.operating_point(cBf["fan"], cBf["sys"])
    st = op["breakdown"]["state"]
    chk["operating_point_residual_Pa"] = abs(cBf["fan"].dp(st["Q_gas"], 1.0, st["rho_gas"]) - op["dp"])
    A, F, rec = m.view_factors(p0)
    chk["view_factor_reciprocity_mc"] = rec
    chk["view_factor_floor_to_opening"] = dict(mc=1 - F[0, 1], analytic=m.view_factor_coaxial_discs(0.12, 0.14, 0.05))
    R["numerical_checks"] = chk
    md.append("- Pleat-channel solver grid convergence (factor for the brief default): "
              + ", ".join("n=%d: %.4f" % kv for kv in chk["pleat_factor_n"].items()) + ".")
    md.append("- Monte-Carlo view factors: floor-to-opening %.4f vs analytic %.4f; independent floor/wall estimates agree to "
              "%.2f %%. Effect of ray count/seed on (gas, glass, tray) temperature at 5 L/s: "
              % (chk["view_factor_floor_to_opening"]["mc"], chk["view_factor_floor_to_opening"]["analytic"], 100 * rec)
              + "; ".join("%s: %.2f / %.2f / %.2f C" % ((k,) + v) for k, v in tg.items()) + ".")
    md.append("- Energy-balance closure of the thermal solver: %.1e W (of about 250 W). Inlet-network mass residual: %.1e kg/s. "
              "Fan/system intersection residual: %.1e Pa."
              % (chk["thermal_closure_W"], chk["inlet_mass_residual"], chk["operating_point_residual_Pa"]))
    md.append("")
    return R, "\n".join(md)


def headline(R):
    """Headline bullets built from the computed results."""
    bd, bv = R["breakdown"]["Brief default"], R["breakdown"]["Variant B"]
    d5, v5 = bd["5.0"], bv["5.0"]
    cart_d = d5["Particulate media"] + d5["Pleat channels"] + d5["Carbon"]
    sd, sv = R["Brief default"]["selected fan"], R["Variant B"]["selected fan"]
    cd, cv = R["Brief default"]["best off-the-shelf fan"], R["Variant B"]["best off-the-shelf fan"]
    md_, mv = sd["modes"], sv["modes"]
    inl = R["inlet"]["Scheme T, brief default (rim leak = Cd 0.61 orifice, 6.6 cm2)"]
    th = R["thermal"]
    mo = R["moisture"]
    v1 = R["V1"]
    b = R["battery"]["liion_18650_3000"]
    nx = R["noise_crosscheck"]
    lab = lambda fid: "the " + m.Fan(fid).label[0].lower() + m.Fan(fid).label[1:]
    out = ["### Headline numbers (generated)\n"]
    out.append("1. **Brief default cartridge is the bottleneck.** The system needs %.0f / %.0f / %.0f Pa at 3 / 5 / 7.5 L/s "
               "(clean, cooking state); the cartridge (E11 media + pleat channels + in-media carbon) is %.0f Pa of the %.0f Pa "
               "at 5 L/s (%.0f %%). With a loaded filter (media dP x 2) the 5 L/s point needs about %.0f Pa more."
               % (bd["3.0"]["total"], d5["total"], bd["7.5"]["total"], cart_d, d5["total"], 100 * cart_d / d5["total"],
                  d5["Particulate media"]))
    # (review fix: this sentence used to be fixed text, true only for the data it was written with)
    if sd["reaches_normal"]:
        lead2 = "2. **%s reaches the normal mode on the brief default.**" % lab(sd["fan"]).capitalize()
    else:
        lead2 = ("2. **No selectable fan (catalog part or design target) reaches the normal mode on the brief default "
                 "without stalling.**")
    env = lambda fid: m.Fan(fid).d.get("envelope_mm", "?")
    txt2 = (" Selected fan: %s (envelope %s mm) gives %.1f L/s%s at %.0f rpm, %.1f W, %.0f dBA at 1 m (bare)%s."
            % (lab(sd["fan"]), env(sd["fan"]), md_["normal"]["Q_Lps"], "" if md_["normal"]["reached"] else " (max)",
               md_["normal"]["speed_rpm"], md_["normal"]["P_fan_W"], md_["normal"]["noise_1m"][0],
               ", left of its stall knee" if md_["normal"]["stalled"] else ""))
    if cd["fan"] == sd["fan"]:
        txt2 += " It is also the best off-the-shelf part."
    else:
        txt2 += (" Best off-the-shelf part (%s, envelope %s mm): %.1f L/s%s at %.0f rpm, %.1f W, %.0f dBA%s."
                 % (lab(cd["fan"]), env(cd["fan"]), cd["modes"]["normal"]["Q_Lps"],
                    "" if cd["modes"]["normal"]["reached"] else " (max)", cd["modes"]["normal"]["speed_rpm"],
                    cd["modes"]["normal"]["P_fan_W"], cd["modes"]["normal"]["noise_1m"][0],
                    ", left of its stall knee" if cd["modes"]["normal"]["stalled"] else ""))
    out.append(lead2 + txt2)
    out.append("3. **Variant B (larger cartridge, low-loss passages) needs %.0f / %.0f / %.0f Pa.** With %s: low %.1f L/s at "
               "%.0f rpm, %.1f W, %.0f dBA; normal %.1f L/s at %.0f rpm, %.1f W, %.0f dBA (band %.0f-%.0f); boost %.1f L/s%s at "
               "%.0f rpm, %.1f W, %.0f dBA. All dBA are bare-fan levels at 1 m; an installed, treated unit is estimated about "
               "6 dB lower (K04), i.e. about %.0f dBA at normal."
               % (bv["3.0"]["total"], v5["total"], bv["7.5"]["total"], lab(sv["fan"]), mv["low"]["Q_Lps"], mv["low"]["speed_rpm"],
                  mv["low"]["P_fan_W"], mv["low"]["noise_1m"][0], mv["normal"]["Q_Lps"], mv["normal"]["speed_rpm"],
                  mv["normal"]["P_fan_W"], mv["normal"]["noise_1m"][0], mv["normal"]["noise_1m"][1],
                  mv["normal"]["noise_1m"][2], mv["boost"]["Q_Lps"], "" if mv["boost"]["reached"] else " (max, target 7.5)",
                  mv["boost"]["speed_rpm"], mv["boost"]["P_fan_W"], mv["boost"]["noise_1m"][0],
                  nx["normal"]["installed_k04"]))
    out.append("4. **Off-the-shelf blowers on Variant B:** %s %s %.1f L/s at normal with %.1f W and %.0f dBA "
               "(wire-to-air efficiency %.0f %%; operating left of its stall knee: %s)."
               % (lab(cv["fan"]), "reaches" if cv["modes"]["normal"]["reached"] else "reaches only (at maximum speed)",
                  cv["modes"]["normal"]["Q_Lps"], cv["modes"]["normal"]["P_fan_W"],
                  cv["modes"]["normal"]["noise_1m"][0], 100 * cv["modes"]["normal"]["eta_total"],
                  "yes" if cv["modes"]["normal"]["stalled"] else "no"))
    out.append("5. **Dome under-pressure and make-up split (scheme T):** %.1f / %.1f / %.1f Pa at 3 / 5 / 7.5 L/s with %.0f %% of "
               "the make-up air through the air-wash slot (slot exit %.1f m/s at 5 L/s). Stack head to overcome: %.2f-%.2f Pa. "
               "Scheme R needs %.1f Pa at 5 L/s."
               % (inl["3.0"]["dp_rim"], inl["5.0"]["dp_rim"], inl["7.5"]["dp_rim"], 100 * inl["5.0"]["frac_airwash"],
                  inl["5.0"]["V_slot"], R["containment"]["stack_head_60C"], R["containment"]["stack_head_150C"],
                  R["inlet"]["Scheme R (no air-wash, 16 cm2 rim gap)"]["5.0"]["dp_rim"]))
    out.append("6. **Temperatures over an empty 230 C pan (electric/induction):** gas at the filter %.0f / %.0f / %.0f C, mean glass "
               "%.0f / %.0f / %.0f C at 3 / 5 / 7.5 L/s (rim-only make-up: %.0f C glass at 5 L/s). Fan off: dome gas %.0f C, "
               "tray %.0f C. With 90 C make-up air (gas hob) the filter sees about %.0f C."
               % (th["pan230_Q3.0"]["T_gas_C"], th["pan230_Q5.0"]["T_gas_C"], th["pan230_Q7.5"]["T_gas_C"],
                  th["pan230_Q3.0"]["T_glass_in_C"], th["pan230_Q5.0"]["T_glass_in_C"], th["pan230_Q7.5"]["T_glass_in_C"],
                  th["glass_compare"]["5.0"]["R"]["T_glass_in_C"], th["fan_off"]["T_gas_C"], th["fan_off"]["T_module_C"],
                  R["gas_hob_T_gas_5"]))
    cond03 = any(mo["evap0.3_Q%s" % q]["RH"] >= 1.0 for q in ("3.0", "5.0", "7.5"))
    out.append("7. **Moisture at 0.3 g/s evaporation:** dew point %.0f / %.0f / %.0f C and RH at the filter %.0f / %.0f / %.0f %% "
               "at 3 / 5 / 7.5 L/s - %s; at 1 g/s the filter reaches %.0f %% RH at 7.5 L/s%s."
               % (mo["evap0.3_Q3.0"]["T_dew_C"], mo["evap0.3_Q5.0"]["T_dew_C"], mo["evap0.3_Q7.5"]["T_dew_C"],
                  100 * mo["evap0.3_Q3.0"]["RH"], 100 * mo["evap0.3_Q5.0"]["RH"], 100 * mo["evap0.3_Q7.5"]["RH"],
                  "steady-state condensation in the filter" if cond03 else "no steady-state condensation in the filter",
                  100 * mo["evap1.0_Q7.5"]["RH"],
                  " and the exhaust fogs" if mo["evap1.0_Q7.5"]["fog"] else " (the exhaust does not fog)"))
    out.append("8. **Runtime, one 18650 3000 mAh, Variant B:** %.0f / %.0f / %.0f min = %.0f / %.0f / %.0f twelve-minute cooks "
               "in low / normal / boost (fresh cell)."
               % (b["low"]["runtime_min"], b["normal"]["runtime_min"], b["boost"]["runtime_min"], b["low"]["sessions"],
                  b["normal"]["sessions"], b["boost"]["sessions"]))
    v1so = m.Fan("v1_blower").dP_shutoff
    out.append("9. **V1 (assumed losses, bench):** %.1f-%.1f L/s at %.0f-%.0f Pa, i.e. %.0f-%.0f %% of the blower's shut-off "
               "pressure at full speed, with %.0f-%.0f m/s jets in the 16 make-up holes."
               % (v1["rim sealed"]["Q_Lps"], v1["rim leaking 6.6 cm2"]["Q_Lps"], v1["rim leaking 6.6 cm2"]["dp"],
                  v1["rim sealed"]["dp"], 100 * v1["rim leaking 6.6 cm2"]["dp"] / v1so, 100 * v1["rim sealed"]["dp"] / v1so,
                  v1["rim leaking 6.6 cm2"]["V_hole"], v1["rim sealed"]["V_hole"]))
    out.append("\nFan data are recalled catalog ratings (research/K04), partly corrected to web-checked datasheet values "
               "(research/P01), and a design target; filter-media data are representative values; none of the numbers above "
               "is a measurement.\n")
    return "\n".join(out)


def params_markdown():
    p = m.load_params()
    notes = p.get("_notes", {})
    rows = []
    for grp, val in p.items():
        if grp.startswith("_"):
            continue
        if isinstance(val, dict):
            for k, v in val.items():
                note = notes.get("%s.%s" % (grp, k), "")
                if not note:
                    for nk, nv in notes.items():
                        if nk.endswith("*") and ("%s.%s" % (grp, k)).startswith(nk[:-1]):
                            note = nv
                        elif nk == grp:
                            note = nv
                rows.append(["`%s.%s`" % (grp, k), json.dumps(v), note])
        else:
            rows.append(["`%s`" % grp, json.dumps(val), notes.get(grp, "")])
    return table(["parameter", "default", "note"], rows)


def clean(o):
    if isinstance(o, dict):
        return {str(k): clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [clean(v) for v in o]
    if isinstance(o, (np.floating, np.integer)):
        return float(o)
    if isinstance(o, np.bool_):
        return bool(o)
    if isinstance(o, np.ndarray):
        return o.tolist()
    if isinstance(o, float) and (math.isnan(o) or math.isinf(o)):
        return None
    return o


def main():
    os.makedirs(RES, exist_ok=True)
    R, md = collect()
    md = headline(R) + "\n" + md
    with open(os.path.join(RES, "summary.json"), "w") as fh:
        json.dump(clean(R), fh, indent=1)
    with open(os.path.join(RES, "summary.md"), "w") as fh:
        fh.write(md + "\n")
    readme = os.path.join(HERE, "README.md")
    if os.path.exists(readme):
        txt = open(readme).read()
        a, b = "<!-- RESULTS:BEGIN -->", "<!-- RESULTS:END -->"
        if a in txt and b in txt:
            txt = txt[:txt.index(a) + len(a)] + "\n\n" + md + "\n\n" + txt[txt.index(b):]
        a, b = "<!-- PARAMS:BEGIN -->", "<!-- PARAMS:END -->"
        if a in txt and b in txt:
            txt = txt[:txt.index(a) + len(a)] + "\n\n" + params_markdown() + "\n\n" + txt[txt.index(b):]
        open(readme, "w").write(txt)
        print("README.md generated blocks refreshed")
    print("wrote results/summary.json and results/summary.md")


if __name__ == "__main__":
    main()
