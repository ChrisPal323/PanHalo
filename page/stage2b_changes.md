# Page stage 2b: numbers and wording brought to the final design state

Page: `page/panhalo_v2_design_review.html`. Date: 23 November 2026, evening. Authority: `docs/V2_lead_decisions.md` 12.1 to 12.6.

Counts: DATA.f values changed 41, keys removed 9, keys added 47, values unchanged but re-cited to a current source 41. Plus DATA.fix (11 rows filled, was 8 rows pending), DATA.series (13 series rewritten: see section B), DATA.schedule (rewritten), DATA.notes (rewritten).

Source availability: `analysis/cfd/fix/fix_final.md` and `fix_final.json` did **not** exist while the page was built (they appeared at 18:51; the page was then checked against them and the Low dome dew point changed to 62 °C, see A3); the airflow numbers are read from the coupled runs' own `metrics.json` (`analysis/cfd/fix/cases/fix_cpl_Q4`, `_Q6`, `_Q4_10in`, `_Q4_pan260`, `_Q4_leaky`, `_Q4_sc`, `fix_cpl_ext_*`). `fix_cpl_Q3` (Low) was being extended; its numbers come from `metrics_before_extension_it11900.json`. `docs/_d4_pending/DONE_cost.txt` did **not** exist when the cost section was done (it appeared at 18:43; every cost value used was re-checked against cost_canonical.json and is unchanged); the cost numbers are `docs/_d4_pending/cost_canonical.json` and `docs/cost_model.json` as they stood at about 18:20 (both written 18:18).

## A. DATA.f

### A1. Values changed

| Key | Old | New | Source now |
|---|---|---|---|
| mass_total | 1106.7 g | 1094.7 g | cad/out_v4/mass_table.json totals.complete_lid_g |
| mass_power_puck | 205.1 g | 209.6 g | cad/out_v4/mass_table.json totals.power_puck_twist_off_g |
| mass_all_silicone | 1061.6 g | 1084.8 g | cad/out_v4/mass_table.json totals.complete_lid_all_silicone_rim_g |
| mass_trim_saving | 45.1 g | 10 g | docs/V2_lead_decisions.md 12.4 item 13; cad/out_v4/mass_table.json (1,094.7 − 1,084.8 g) |
| mass_dishwasher | 817.9 g | 800.7 g | cad/out_v4/mass_table.json totals.dishwasher_load_dome_plus_basket_g |
| headroom_flange_s10 | 37 mm | 36–37 mm | cad/out_v4/checks.txt [headroom] (37.0 at r 50 to 36.0 at r 74 on every seat; lead 12.2 item 7) |
| outlet_sep_v4 | 18.2 mm | 18.15 mm | cad/out_v4/checks.txt (outlet seam bottom above the inlet gap, 18.15) |
| noise_med | 46.1 dBA | 46.9 dBA | analysis/model/results/v2_fix.md (Medium 4.0 L/s, bare fan at 1 m); lead 12.4 item 3 |
| proto_fan_max_flow | 3.9 L/s | 3.7 L/s | analysis/model/results/page_data.json runtime (Same Sky 7530, flat out, hot: 3.72 L/s); docs/bom_prototype.csv RA-05 |
| dp_total_med | 112.8 Pa | 125.4 Pa | analysis/model/results/page_data.json dp_budget_medium TOTAL; lead 12.4 item 3 (R2 restated to 125 Pa) |
| cooks_charge | 9.7 | 9 | analysis/model/results/v2_fix.md (9.1 typical mixed cooks, 80 % window); lead 12.4 item 2 |
| proto_total | 4623.48 USD | 5613.98 USD | docs/bom_prototype.csv OVERALL TOTAL; docs/_d4_pending/cost_canonical.json numbers.prototype_total |
| v2_media | 993 cm² | 0.1 m² | docs/V2_lead_decisions.md 12.4 item 6 (about 0.10 m² active); analysis/model/results/v2_fix.md (0.1023 m² net) |
| media_ratio | 17 × | 18 × | analysis/model/results/page_data.json v1_vs_v2 (1,023 cm² against 57 cm²; ratio on this page) |
| cfd_dome_p_med | -11.2 Pa | -23.8 Pa | analysis/cfd/fix/cases/fix_cpl_Q4/metrics.json p_dome_volavg_Pa |
| cfd_dome_p_low | -6.5 Pa | -13.9 Pa | analysis/cfd/fix/cases/fix_cpl_Q3/metrics_before_extension_it11900.json p_dome_volavg_Pa |
| cfd_dome_p_high | -24.7 Pa | -51 Pa | analysis/cfd/fix/cases/fix_cpl_Q6/metrics.json p_dome_volavg_Pa |
| exh_med | 73 °C | 72 °C | analysis/model/results/v2_fix.md (Medium); lead 12.4 item 2 |
| exh_260 | 81 °C | 80 °C | analysis/model/results/v2_fix.md (Medium, 260 °C pan) |
| exh_gas | 103 °C | 91 °C | analysis/model/results/v2_fix.md (Medium, gas hob: LOW confidence, not validated) |
| fix_jet | 4 m/s | 4.2 m/s | analysis/model/results/v2_fix.md (air-wash jet at Medium, 4.23 m/s) |
| fix_outlet_angle | 10–20 ° | 30 ° | docs/V2_lead_decisions.md 12.1 item 1; cad/out_v4/checks.txt (30.00 deg) |
| fix_outlet_z | 19–23 mm | 18.4–23 mm | cad/out_v4/checks.txt (seam face z 18.4 to 23.0, 4.55 mm tall) |
| fix_dp_add | 9 Pa | 12 Pa | docs/V2_lead_decisions.md 12.4 item 3 (the airflow fix cost about 12 Pa of fan pressure) |
| fix_dome_p | 20 Pa | 24 Pa | analysis/model/results/v2_fix.md (dome under-pressure at Medium 23.7 Pa) |
| thermostat | 170 °C | 150 °C | docs/V2_lead_decisions.md 12.6 item 8 (strip bimetal on the fan board, 150 ± 5 °C) |
| puck_air | 70–85 °C | 72–80 °C | analysis/model/results/v2_fix.md (exhaust at Medium and Low, 230 °C pan) |
| exw_1k | 49.26 USD | 54.31 USD | docs/_d4_pending/cost_canonical.json numbers.exworks_1k |
| exw_5k | 37.9 USD | 42.14 USD | docs/_d4_pending/cost_canonical.json numbers.exworks_5k |
| exw_10k | 33.58 USD | 37.5 USD | docs/_d4_pending/cost_canonical.json numbers.exworks_10k |
| landed_1k | 69.6 USD | 77.07 USD | docs/_d4_pending/cost_canonical.json numbers.landed_25pct_1k |
| landed_10k | 45.97 USD | 51.3 USD | docs/_d4_pending/cost_canonical.json numbers.landed_25pct_10k |
| fulfil | 15.61 USD | 16.58 USD | docs/_d4_pending/cost_canonical.json numbers.fulfilment_per_order (K12, recalled) |
| one_time_total | 202204 USD | 210506 USD | docs/_d4_pending/cost_canonical.json numbers.one_time_total (contract-manufacturer route) |
| one_time_pre | 39899 USD | 41821 USD | docs/_d4_pending/cost_canonical.json numbers.one_time_before_campaign |
| one_time_post | 162305 USD | 168685 USD | docs/_d4_pending/cost_canonical.json numbers.one_time_after_campaign |
| tooling | 94000 USD | 99800 USD | docs/_d4_pending/cost_canonical.json numbers.hard_tooling (±30 %) |
| pilot_300 | 156.54 USD | 160.69 USD | docs/cost_model.json waterfall S2 300 (landed) |
| floor_5k | 100 USD | 109 USD | docs/_d4_pending/cost_canonical.json numbers.price_floor_crowdfund_5k ($109.23: $20 left per backer at 5k, 25 %) |
| dome_p_1d | 11 Pa | 13 Pa | analysis/model/results/v2_fix.md (D3 dome suction 12.9 Pa) |
| runtime_req | 3 h | 2.3 h | docs/V2_lead_decisions.md 12.5 item 1 (R16: 2.3 h or more of continuous Medium on the 70 % window) |

### A2. Keys removed (and every place that used them)

| Key | Old | New | Source now |
|---|---|---|---|
| flow_med_set | 3.65 L/s | removed | (was docs/V2_design_spec.md 1.2 (prototype firmware set-point)) |
| noise_med_set | 44.9 dBA | removed | (was docs/design_facts.json noise_medium_setpoint) |
| dp_limit_med | 99 Pa | removed | (was docs/V2_design_spec.md R2) |
| dp_over_limit | 14 Pa | removed | (was 112.8 - 99 (this page)) |
| runtime_med_set | 3.1 h | removed | (was docs/electronics.md B7) |
| cfd_glass_old_mean | 57–71 °C | removed | (was analysis/cfd/results.md (older geometry, 7.5 to 3 L/s)) |
| dew_med | 47 °C | removed | (was docs/design_facts.json temp_dewpoint_medium (47.3)) |
| rh_med | 30 % | removed | (was docs/design_facts.json rh_dome_air) |
| backers_99 | 7225 | removed | (was docs/cost_model.json min_viable_campaign 0.25 / 99) |

### A3. Keys added

| Key | Old | New | Source now |
|---|---|---|---|
| mass_asbuilt | — | 1100–1108 g | docs/V2_lead_decisions.md 12.6 item 9 (with thicker gaskets and the trim detail) |
| dish_dia | — | 82 mm | docs/V2_lead_decisions.md 12.2 item 1 (solid dish r < 41); cad/PARAMS_v4.md |
| cone_holes | — | 717 | cad/out_v4/checks.txt (perforations only on the step cone r 50 to 41) |
| cone_hole_dia | — | 1.5 mm | cad/out_v4/checks.txt (R1.5 T2.0 staggered); lead 12.2 item 2 |
| noise_low | — | 43.1 dBA | analysis/model/results/v2_fix.md (Low 3 L/s, bare fan at 1 m) |
| noise_med_band | — | 42.7–51.1 dBA | analysis/model/results/v2_fix.md (Medium band) |
| noise_high | — | 53 dBA | analysis/model/results/v2_fix.md (High 6 L/s) |
| noise_due | — | 48.3 dBA | analysis/model/results/v2_fix.md (Medium with the filter due, at its speed cap); lead 12.4 item 3 |
| dp_due_med | — | 174 Pa | analysis/model/results/v2_fix.md (Medium, filter due); docs/V2_design_spec.md R2 |
| media_share | — | 42 % | docs/V2_lead_decisions.md 12.4 item 3 (the media takes 42 % of the fan pressure) |
| runtime_med | — | 2.7 h | analysis/model/results/v2_fix.md (80 % window); lead 12.4 item 2 |
| runtime_med_spec | — | 2.3 h | docs/electronics.md B7 (70 % user-visible window); analysis/model/results/v2_fix.md 2.34 h |
| cooks_spec | — | 8 | docs/electronics.md B7 (8.0 on the 70 % window; 7.95 before rounding, v2_fix.md) |
| cooks_eol | — | 6 | docs/electronics.md B7 (6.4 with an aged cell on the 70 % window) |
| cooks_req | — | 8 | docs/V2_lead_decisions.md 12.5 item 1 (R16) |
| cell_stepup | — | 52 °C | docs/V2_lead_decisions.md 12.1 item 5, 12.6 item 5 (provisional; Low to Medium only) |
| cell_release | — | 48 °C | docs/V2_lead_decisions.md 12.1 item 5 |
| cell_stop | — | 65 °C | docs/V2_lead_decisions.md 9.5, 12.1 item 5 |
| charge_window | — | 5–43 °C | docs/V2_lead_decisions.md 9.5, 12.1 items 5 and 6 |
| rec_retail | — | 109 USD | docs/V2_lead_decisions.md 12.3 item 14 (recommended, not yet confirmed by the founder); cost_canonical.json price_ladder_recommended |
| rec_launch | — | 99 USD | docs/V2_lead_decisions.md 12.3 item 14 (recommended, not yet confirmed by the founder) |
| rec_early | — | 89 USD | docs/V2_lead_decisions.md 12.3 item 14 (recommended, capped early bird) |
| fix_least_low | — | 7.2 Pa | analysis/cfd/fix/cases/fix_cpl_Q3/metrics_before_extension_it11900.json p_least_negative_glass_or_rim_Pa |
| fix_short_circuit | — | 0.5 % | analysis/cfd/fix/cases/fix_cpl_Q4/metrics.json short_circuit_pct (Low, High, 10 in and 260 °C pan the same) |
| fix_recirc | — | 0 % | analysis/cfd/fix/cases/fix_cpl_ext_Q4/metrics.json recirc_pct_of_exhaust (Low, Medium, High: 0.0 %; exterior_results.md) |
| fix_flush_med | — | 1.7–1.8 L/s | analysis/cfd/fix/cases/fix_cpl_Q4/metrics.json Q_effective_dome_Ls 1.80; 1.70 on the finer mesh (lead 12.3 item 1) |
| fix_flush_target | — | 2 L/s | docs/V2_lead_decisions.md 10.5; withdrawn in 12.3 item 1 |
| fix_dew_med | — | 58 °C | analysis/cfd/fix/cases/fix_cpl_Q4/metrics.json dewpoint_dome_mean_C (57.9) |
| fix_dew_low | — | 62 °C | analysis/cfd/fix/fix_final.md (62.1 °C after the Low run was extended; lead 12.5 item 2 quotes 63.0 °C) |
| fix_dew_target | — | 60 °C | docs/V2_lead_decisions.md 12.3 item 1 (target at Medium; hard limit 65 °C at any speed) |
| fix_dew_limit | — | 65 °C | docs/V2_lead_decisions.md 12.3 item 1 |
| fix_glass_fume | — | 2 % | analysis/cfd/fix/cases/fix_cpl_Q4/metrics.json s_glass_areaavg 0.021 (Low 0.019, High 0.023) |
| fix_glass_margin | — | 19.5 K | analysis/cfd/fix/cases/fix_cpl_Q4/metrics.json condensation_margin_glass_K |
| fix_glass_mean | — | 60 °C | analysis/cfd/fix/cases/fix_cpl_Q4/metrics.json T_glass_areaavg_C (59.5) |
| fix_glass_max | — | 87 °C | analysis/cfd/fix/cases/fix_cpl_Q4/metrics.json T_glass_max_C (86.6) |
| makeup_med | — | 37 °C | docs/V2_lead_decisions.md 12.1 (about 37 °C at Medium in a 25 °C room); fix_cpl_ext_Q4 36.5 °C |
| makeup_low | — | 41 °C | docs/V2_lead_decisions.md 12.1; analysis/cfd/fix/exterior_results.md |
| exh_low | — | 80 °C | analysis/model/results/v2_fix.md (Low, 230 °C pan, 0.3 g/s steam); lead 12.4 item 2 |
| exh_high | — | 63 °C | analysis/model/results/v2_fix.md (High); lead 12.4 item 2 |
| fire_fast | — | 3 s | docs/V2_lead_decisions.md 12.6 item 8 (fan stopped within 3 s of a flare); spec R15 |
| thermostat_time | — | 1.7–2.8 min | docs/V2_lead_decisions.md 12.6 item 8 (time to open at a 250 °C exhaust) |
| delivered_5k | — | 77.5 USD | docs/_d4_pending/cost_canonical.json numbers.delivered_25pct_5k (landed + fulfilment + 4 % replacement reserve) |
| backers_lead | — | 15825 | docs/_d4_pending/cost_canonical.json numbers.backers_to_fund_delivery_lead_mix_25pct (current ladder) |
| backers_rec | — | 9400 | docs/_d4_pending/cost_canonical.json numbers.backers_to_fund_delivery_ladder_up_25pct (recommended ladder) |
| contrib_rec_5k | — | 11.87 USD | docs/_d4_pending/cost_canonical.json numbers.contribution_5k_25pct_99 |
| contrib_89_5k | — | 3.92 USD | docs/_d4_pending/cost_canonical.json numbers.contribution_5k_25pct_89 |
| contrib_79_5k | — | -4.03 USD | docs/_d4_pending/cost_canonical.json numbers.contribution_5k_25pct_79 |

### A4. Values unchanged, source or status re-cited

| Key | Old | New | Source now |
|---|---|---|---|
| mass_target | 1100 g | same (source or status re-cited) | docs/V2_lead_decisions.md 10.6, 12.6 item 9 |
| mass_limit | 1120 g | same (source or status re-cited) | docs/V2_lead_decisions.md 10.6, 12.6 item 9 |
| mass_ppsu_light | 760 g | same (source or status re-cited) | docs/V2_lead_decisions.md 8.6 (set before the CAD v4 masses; not re-estimated) |
| lid_height_cad | 135.3 mm | same (source or status re-cited) | cad/out_v4/checks.txt (rim underside to head top, 135.31) |
| ratio_rule | 0.38 | same (source or status re-cited) | docs/V2_lead_decisions.md 8.5 (superseded by 10.2: cad/out_v4/checks.txt) |
| puck_dia | 123 mm | same (source or status re-cited) | cad/PARAMS_v4.md puck_r 61.5 (dia 123) |
| head_dia | 74 mm | same (source or status re-cited) | cad/PARAMS_v4.md (grip head r 0 to 37) |
| glass_thk | 3 mm | same (source or status re-cited) | docs/V2_lead_decisions.md 8.2, 12.4 item 14 |
| headroom_dish_s10 | 30 mm | same (source or status re-cited) | cad/out_v4/checks.txt [headroom] (30.0 on every seat; lead 12.2 item 7) |
| outlet_sep_v3 | 5.5 mm | same (source or status re-cited) | docs/V2_lead_decisions.md 10.1; cad/out_v4/checks.txt |
| flows_all | 3 / 4 / 6 L/s | same (source or status re-cited) | docs/V2_lead_decisions.md 12.4 items 1 and 2 |
| flow_low | 3 L/s | same (source or status re-cited) | docs/V2_lead_decisions.md 12.4 item 2 |
| flow_med | 4 L/s | same (source or status re-cited) | docs/V2_lead_decisions.md 12.4 item 1 (one number for design, documents, prototype firmware) |
| flow_high | 6 L/s | same (source or status re-cited) | docs/V2_lead_decisions.md 12.4 item 2 |
| noise_target | 45 dBA | same (source or status re-cited) | docs/V2_lead_decisions.md 5, 12.4 item 3 (stays the target) |
| noise_unc | 4 dB | same (source or status re-cited) | docs/V2_lead_decisions.md 12.4 item 2 (uncertainty about 4 dB) |
| runon_exit | 45 °C | same (source or status re-cited) | docs/electronics.md A12.2 (hold 1 s: run-on if the exhaust is at or above 45 °C) |
| stepup | 85 °C | same (source or status re-cited) | docs/V2_lead_decisions.md 9.4, 12.4 item 4 |
| price_retail | 99 USD | same (source or status re-cited) | docs/V2_lead_decisions.md D8 (current ladder) |
| price_launch | 89 USD | same (source or status re-cited) | docs/V2_lead_decisions.md D8 (current ladder) |
| price_early | 79 USD | same (source or status re-cited) | docs/V2_lead_decisions.md D8 (current ladder) |
| early_cap | 300 | same (source or status re-cited) | docs/V2_lead_decisions.md D8, 12.3 item 14 (capped at about 300 units) |
| price_cart | 9.99 USD | same (source or status re-cited) | docs/_d4_pending/cost_canonical.json numbers.cartridge_retail_single (lead D8; holds in D4) |
| price_cart3 | 24.99 USD | same (source or status re-cited) | docs/_d4_pending/cost_canonical.json numbers.cartridge_retail_3pack (lead D8) |
| cost_per_cook | 0.28–0.33 USD | same (source or status re-cited) | docs/BOM_and_cost.md (cost per cook at 30 cooks: $24.99 / 90 and $9.99 / 30) |
| v1_filter_face | 57 cm² | same (source or status re-cited) | analysis/model/results/page_data.json v1_vs_v2 |
| cfd_makeup_med | 3.9 L/s | same (source or status re-cited) | analysis/cfd/fix/cases/fix_cpl_Q4/metrics.json Q_makeup_Ls |
| cfd_seep_med | 0.1 L/s | same (source or status re-cited) | analysis/cfd/fix/cases/fix_cpl_Q4/metrics.json Q_seep_Ls |
| cfd_escape | 0.001 % | same (source or status re-cited) | analysis/cfd/final/final_results.md; analysis/cfd/fix/cases/fix_cpl_*/metrics.json (escape about 1e-11 %) |
| draught_dp | 0.6 Pa | same (source or status re-cited) | analysis/model/results/v2_fix.md (1 m/s draught) |
| dew_plain_lid | 86–97 °C | same (source or status re-cited) | analysis/model/results/v2_fix.md (plain closed lid) |
| hot_rating | 120 °C | same (source or status re-cited) | docs/V2_lead_decisions.md 9.4; docs/V2_design_spec.md R12 |
| fix_nozzle_gap | 2 mm | same (source or status re-cited) | docs/V2_lead_decisions.md 12.2 item 4; cad/out_v4/checks.txt |
| fire_level | 150 °C | same (source or status re-cited) | docs/V2_lead_decisions.md 9.4 (provisional); docs/electronics.md A12.3 |
| cfd_pan_temp | 230 °C | same (source or status re-cited) | analysis/cfd/fix/cases/fix_cpl_Q4/metrics.json params T_floor (pan floor in every case but the 260 °C one) |
| pan_sear | 260 °C | same (source or status re-cited) | analysis/cfd/fix/cases/fix_cpl_Q4_pan260; analysis/model/results/v2_fix.md (searing case) |
| noise_table_add | 3 dB | same (source or status re-cited) | analysis/model/results/v2_fix.md (over a worktop add about 3 dB) |
| noise_room_add | 2–4 dB | same (source or status re-cited) | analysis/model/results/page_data.json noise_custom_bc80_v2 notes (a hard kitchen reads 2 to 4 dB higher) |
| draught_speed | 1 m/s | same (source or status re-cited) | analysis/model/results/v2_fix.md |
| fire_clear | 60 °C | same (source or status re-cited) | docs/electronics.md A12.2 (a press with the exhaust below 60 °C clears the fire stop) |
| cartridge_life | 30 cooks | same (source or status re-cited) | docs/V2_lead_decisions.md 12.5 item 9 (range 19 to 37, estimate) |

## B. DATA.fix, DATA.series, DATA.schedule, DATA.notes

| Item | Old | New | Source now |
|---|---|---|---|
| fix.rows (section 3 table) | 8 rows, all "result pending" | 11 rows filled: short-circuit 0.5 % (was 100 %); 99.5 % of the fresh air passes r 120 or below the dish; smoke at the glass 2 % of the exhaust level; jet on the glass to r 118; dew point 58 °C Medium, 62 °C Low; glass margin 19.5 K; flushing 1.7 to 1.8 L/s against the withdrawn 2 L/s (not met); least suction at Low 7.2 Pa; exhaust drawn back 0.0 % (was about 91 %); escape below 0.001 % | analysis/cfd/fix/cases/fix_cpl_Q4, fix_cpl_Q3 (before extension), fix_cpl_ext_Q4 / _Q6 metrics.json; lead 12.3, 12.5 |
| series.dp_budget | 14 rows, D3 cartridge, total 112.8 Pa | 16 rows, CAD v4 path (2 mm nozzle 15.0 Pa, cone 8.0, mesh 8.8, pleats 48.6, carbon 14.6, 30° seam 8.9), total 125.4 Pa | analysis/model/results/page_data.json dp_budget_medium |
| series.noise_series | D3 curves; points Low 42.2, Medium 3.65 L/s 44.9, Medium 4.0 L/s 46.1, High 52.2 dBA | fix curves; points Low 43.1, Medium 46.9, High 53.0 dBA (the 3.65 L/s point removed); prototype 7530 curve ends at 3.72 L/s | page_data.json noise_custom_bc80_v2, noise_samesky_cbm7530bf_150; v2_fix.md |
| series.runtime_series | 4.3 / 3.1 (3.65 L/s) / 2.6 / 1.1 h, 3 h requirement line; cooks 9.7 / 7.4 / 8.9; reserve 56 min | 4.5 / 2.7 / 1.1 h (80 % window) with 3.9 / 2.3 / 1.0 h (70 % window); requirement line removed (R16 is now 2.3 h on the 70 % window, given in the caption); cooks 9.1 / 8.0 / 6.4; reserve 51 min | analysis/model/results/v2_fix.md; docs/electronics.md B7; lead 12.4 item 2, 12.5 item 1 |
| series.capture_series | smell 36 to 58 %, 48 % at Medium | same values, re-cited | v2_fix.md (carbon single pass 58 / 48 / 36 %) |
| series.cost_series | ex-works 49.26 / 37.90 / 33.58, landed 69.60 / 52.08 / 45.97, cost-down 42.02 | ex-works 54.31 / 42.14 / 37.50, landed 77.07 / 57.93 / 51.30, cost-down 47.35 (each component from waterfall S2) | docs/cost_model.json waterfall.S2; cost_canonical.json |
| series.backers_series | $79 17,250; $89 9,575; 300 at $79 + $89 9,650; $99 7,225 | $79 58,775; current ladder 15,825; $89 15,600; recommended ladder 9,400; $99 9,325; $109 7,175 | cost_canonical.json backers_to_fund_delivery_*_25pct |
| series.contrib | $79 -15.16 / 3.07; $89 -7.21 / 11.02; $99 0.74 / 18.97 | $79 -23.93 / -4.03; $89 -15.98 / 3.92; $99 -8.03 / 11.87; $109 -0.08 / 19.82 (1k / 5k) | cost_canonical.json contribution_*_25pct_* |
| series.proto | 660.39 / 1,014.17 / 2,948.92 = 4,623.48; optional 597 | 707.39 / 1,454.17 / 3,452.42 = 5,613.98; optional 747 | docs/bom_prototype.csv totals; cost_model.json prototype.totals |
| series.pans | flange 37 mm on every pan | flange 36–37 mm; header "Room under the flange" | cad/out_v4/checks.txt [headroom]; lead 12.2 item 7 |
| series.parts | basket "stainless cup"; puck without fan board | basket: drum, solid flange, perforated cone, solid dish, welded mesh sleeve; how it comes off per lead 12.6 item 13; puck lists the fan board and plate | lead 12.2, 12.4 item 7, 12.6 |
| series.heat | 7 rows, older CFD and D3 estimates (glass 57–93, rim 120–200, cartridge air 66–78, head 30–37, cell 30–46 °C) | 9 rows: glass 60–87, rim 111–154, basket 92–100 (simulated); cartridge air and fan 63–80 (1-D); fan board 79–97 against 125 °C; puck top 53–78 against 60 °C; grip head 50–56 against 50 °C; cell 42–55 against 65 °C | fix_cpl_* metrics.json; v2_fix.md; electronics.md B6, B7; spec D4 R12, R14; lead 12.6 |
| series.battery | runtime 4.3 / 3.1 or 2.6 / 1.1 h; 9.7 / 7.4 cooks; 56 min; charge 3.3 h; cell 30–46 °C | runtime 4.5 / 2.7 / 1.1 h (3.9 / 2.3 / 1.0 h); about 9 (8) cooks, about 6 aged; 51 min; charge about 3.5 h cool, up to about 6 h warm, waiting to charge; cell about 51 °C Medium, 55 °C Low | v2_fix.md; electronics.md B7; lead 12.1 item 5, 12.6 item 4 |
| series.safety | thermostat 170 °C in the motor supply; load switch | fire cut-out 150 °C on the fan board, slow (2 to 3 min); battery switch in the head; firmware row adds the 52 °C cell step-up and the 3 s fire stop | electronics.md B4; lead 12.1, 12.6 item 8 |
| series.blocks | booster "fan supply"; thermostat 170 °C; ring "12 white, 6 amber, 3 red" | booster and driver "fan board, neck foot"; fire cut-out 150 °C, slow backup; ring "three segments"; battery switch | electronics.md B1, B6; lead 12.6 |
| series.steps | costs 660.39 / 1,014.17 / 2,948.92; Rev A "ends with the basket entry and the Medium set-point" | costs 707.39 / 1,454.17 / 3,452.42; Rev A: seam inserts, 7530 reaches about 3.7 L/s hot, fog/fume/seam tests and S1; Rev B: High and final noise need a fan maker's sample | bom_prototype.csv; build_and_test_plan.md (D4) 2 to 5 |
| series.tests | 11 rows (D3 IDs, 99 Pa, 45 dBA "sets Medium 3.6 to 4.0", hole ring as fallback) | 13 rows (D4 IDs: A2 timed fog 8 s, A6 fume on glass, A7/A8 seam smoke, A11 hole ring as experiment only, A10 gas, S1, S3 3-minute cut-out) | spec D4 9.3; build plan D4 4, 5.3; lead 12.3, 12.5 |
| series.proof | calc: 113 Pa, 44.9–46.1 dBA, 3.1 h, 9.7 cooks, 1,107 g, 37 mm under the ledge, cost 49.26…; assumed: "fix CFD pending" | calc: fix CFD results, 125 Pa, 43 / 47 / 53 dBA (45 not met), 4.5 / 2.7 / 1.1 h, 9 cooks, cell 51 / 55 °C, 1,095 g (1,100–1,108 as built), 36–37 mm under the flange, 441 host checks, cost 54.31…; assumed: real-lid airflow, prototype fan 3.7 L/s, battery heat, firmware not compiled, rib spring/detent/snap, 125 °C parts and slow cut-out, mass target | as cited per item |
| series.risks | 8 rows (fix CFD pending; 1,107 g; trim saves 45 g; hole ring as last fallback) | 9 rows (real-lid airflow; captured pattern outside; head heat; 46.9 dBA; gas; glass hole; mass 1,095 / 1,100–1,108 g; firmware never on board; campaign size) | lead 12; build plan D4 5.5 |
| schedule | D3 plan (basket entry chosen in week 4; 20 % short-circuit freeze criterion) | D4 calendar: week 0 RFQs incl. 125 °C parts and first firmware compile; week 3 fog/fume/seam/S1; GA week 4; Rev B weeks 5–7; GB week 8 criteria | build_and_test_plan.md (D4) 5.1, 5.3 |
| notes | 12 notes (D3 conflicts, 1,106.7 g, cost 49.26, prototype $4,623, pending 1-D model) | 8 notes (D4 state, fix_final.md missing, Low run extended, 90.6 %, mass 1,094.7 g against page_data's 1,079 g, runtime windows, cost flag absent, gas) | as cited |

## C. Wording corrected (sections 1 to 13)

- Header: weight card adds "about 1,100–1,108 g as built"; speeds card no longer quotes 44.9 dBA at 3.65 L/s, states 46.9 dBA and that 45 dBA is not met; runtime card 2.7 h and about 9 cooks (was 3.1 h at 3.65 L/s, 9.7 cooks); price card shows both ladders.
- s2 callouts: battery callout mentions the fan board at the neck foot; puck callout says the seam is aimed 30° up; basket callout says smoke enters only through the perforated cone. V1/V2 table: noise 46.9 dBA (45 not met), weight 1,095 g with as-built range, filter about 0.10 m² (about 18× V1), both price ladders.
- s3: fix note rewritten as the story (what was caught, what changed, what the simulation shows now, what is unproven; review still running); "perforated step below a solid ledge" replaced by the cone; nozzle wording per stage2_text_todo B2; outlet "10–20°" replaced by 30°; fix table filled; Q1 names the shadow gap, the cap slot and the nozzle, and the warm 37 °C make-up air; Q2 gives the 18.4–23.0 mm seam at 30° and 0.0 % drawn back; Q3 uses the fix's dome suction (−23.8 / −13.9 / −51.0 Pa) and the 7.2 Pa least suction at Low; Q4 replaces "design intent 47 °C / 30 %" and "CFD pending" with 58 / 63 °C against the 60 / 65 °C limits, and "Low is for gentle cooking"; Q5 uses 72 / 80 / 63 °C and the fix's glass 60 / 87 °C; limits list adds "induction, ceramic and electric only", the coupled runs, the finer mesh and the review; cut-through stamp "coupled final run", source line and key no longer say interim.
- s5: "ledge" replaced by "flange" (36–37 mm, drain slope explained), dish Ø82 named; proportion rule described as set aside.
- s6: exploded caption names the fan board at the centre of the puck's cap; basket row per todo B9.
- s7: budget take and caption rewritten (125 Pa, +12 Pa from the fix, 174 Pa when due; "pending" and the 99 Pa limit removed); noise take rewritten (46.9 dBA, range 42.7–51.1, 45 not met; 3.65 L/s removed); noise chart labels three speed points; prototype blower about 3.7 L/s hot; runtime take/caption on 80 % and 70 % windows and R16 (2.3 h, 8 cooks).
- s8: firmware 0.4 named; prototype 3.65 L/s start removed (also from the button demo); waiting-to-charge state added; cell step-up Low→Medium at 52 °C (back below 48 °C) and the 65 °C stop added; electronics map paragraph rewritten for the fan board, plate, shield and bright ring.
- s9: lede notes the two rows over their touch limits; gas box retitled "not validated", fire cut-out 150 °C on the fan board and its 1.7–2.8 min response.
- s10: costs, backers, contributions, prototype totals; both price ladders side by side, recommended one labelled "not yet confirmed by you".
- s11: steps, tests, week plan from the D4 plan; hole ring as an experiment only; soldering note air 72–80 °C.
- s12: proof columns, top risks and the price box rewritten; three decisions kept (price ladder; glass or plastic dome; steel trim or all-silicone, 10 g lighter).
- s13: FILES entries for the spec (D4), electronics (rev 4), build plan (D4), cfd/fix, 1-D model (v2_fix.md), CAD (fan board), firmware 0.4 (441 host checks).
