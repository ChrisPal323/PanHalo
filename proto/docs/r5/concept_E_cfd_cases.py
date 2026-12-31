"""Concept E: inputs and results of the air simulations (31 December 2026), so that they can be repeated.
Tool: the project's own `analysis/cfd/fix/interior_run.py` with OpenFOAM v1912 rebuilt by `analysis/cfd/tools`.
  python3 interior_run.py NAME key=value ... --fresh --it-main 2400 --n-rad 6            (start from rest)
  ... --map-from OTHER_CASE --skip-first-order --it-main 2000 --n-rad 5 --it-final 400   (start from another flow)
One line of interior_geom.py was changed in a copy: the seal foot may lie below the seat plane
(`if p['fin_z'] > p['seat_z'] + 1e-6` became `if abs(p['fin_z'] - p['seat_z']) > 1e-6`).
All: 12 in pan, 50 deep, dry floor at 230 C, Medium 4.0 L/s, fresh air entering at 36.7 C, filter resistance as r4.
Not simulated: cooling holes, posts and feet, the stepped rim's inner lip, Low and High, other pans, food, gas hobs.
E_shal14 is the chosen shape.  E_*_hyst start from the other dome's finished flow."""
BASE=dict(T_makeup=36.7, step_r=50.0, step_dr=9.0)
E=dict(BASE, gR_out=193.5, t_glass=4.0, g_edge=132.0, seat_z=-50.5, fin_z=-54.5, block_r=136.0, fin_r=124.33,
  ann_ri=28.2, ann_ro=35.0, chim_ro=27.8, chim_ri=26.0, ann_top=4.5, sleeve_z=-4.6, sleeve_ro=37.0, sleeve_round=1.5, nut_z56=-8.4, well_z=-9.5,
  cap_z=-11.1, cone_slope=-0.145, t_cap=1.6, pack_top_z=-19.0, pack_bot_z=-39.0, flange_z=-44.0, step_dz=0.5, layer_a=0.02, dish_z=-44.5, hc_top=9.5, hc_L=0.5)
S=dict(E, gR_out=216.1, seat_z=-43.5, fin_z=-47.5, cap_z=-10.6, cone_slope=-0.118, pack_top_z=-17.8, pack_bot_z=-37.8, flange_z=-42.8, dish_z=-43.3, nut_z56=-8.0)
S14=dict(S, pack_bot_z=-31.8, flange_z=-36.8, dish_z=-37.3)
N14=dict(E, gR_out=203.9, seat_z=-47.0, fin_z=-51.0, cap_z=-10.85, cone_slope=-0.131, nut_z56=-8.2, pack_top_z=-18.4, pack_bot_z=-32.4, flange_z=-37.4, dish_z=-37.9)
M14=dict(E, pack_bot_z=-33.0, flange_z=-38.0, dish_z=-38.5)
CASES={'E_485_14':N14,'E_mid14':M14,'E_shal14':S14,'E_shal_hyst':S,'E_mid_hyst':E,'E_base_r4':BASE,'E_mid':E,'E_shal':S}

RESULTS={
 "E_base_r4": {
  "s_glass_areaavg": 0.021,
  "s_glass_max": 0.086,
  "walljet_attached_to_r_mm": 117.917,
  "Q_effective_dome_Ls": 1.802,
  "dewpoint_dome_mean_C": 57.86,
  "T_exhaust_massavg_C": 68.36,
  "T_cart_inlet_massavg_C": 67.627,
  "T_cart_inlet_max_C": 77.172,
  "T_dish_areaavg_C": 91.8,
  "T_dish_max_C": 99.694,
  "T_cap_max_C": 85.503,
  "T_basket_out_max_C": 84.73,
  "T_glass_max_C": 86.542,
  "short_circuit_pct": 0.5,
  "p_least_negative_glass_or_rim_Pa": -12.659,
  "Q_air_heat_in_lid_W": 152.788,
  "monitor_T_exhaust_last_pk2pk": 0.007
 },
 "E_mid": {
  "s_glass_areaavg": 1.536,
  "s_glass_max": 3.172,
  "walljet_attached_to_r_mm": 98.503,
  "Q_effective_dome_Ls": 1.405,
  "dewpoint_dome_mean_C": 62.593,
  "T_exhaust_massavg_C": 65.841,
  "T_cart_inlet_massavg_C": 64.849,
  "T_cart_inlet_max_C": 94.332,
  "T_dish_areaavg_C": 86.04,
  "T_dish_max_C": 102.494,
  "T_cap_max_C": 96.132,
  "T_basket_out_max_C": 95.083,
  "T_glass_max_C": 116.398,
  "short_circuit_pct": 0.5,
  "p_least_negative_glass_or_rim_Pa": -13.367,
  "Q_air_heat_in_lid_W": 140.697,
  "monitor_T_exhaust_last_pk2pk": 0.343
 },
 "E_mid_hyst": {
  "s_glass_areaavg": 0.02,
  "s_glass_max": 0.082,
  "walljet_attached_to_r_mm": 117.529,
  "Q_effective_dome_Ls": 2.528,
  "dewpoint_dome_mean_C": 52.789,
  "T_exhaust_massavg_C": 72.497,
  "T_cart_inlet_massavg_C": 71.54,
  "T_cart_inlet_max_C": 103.284,
  "T_dish_areaavg_C": 91.964,
  "T_dish_max_C": 115.227,
  "T_cap_max_C": 95.154,
  "T_basket_out_max_C": 94.187,
  "T_glass_max_C": 91.723,
  "short_circuit_pct": 0.5,
  "p_least_negative_glass_or_rim_Pa": -13.368,
  "Q_air_heat_in_lid_W": 172.58,
  "monitor_T_exhaust_last_pk2pk": 0.023
 },
 "E_mid14": {
  "s_glass_areaavg": 0.01,
  "s_glass_max": 0.043,
  "walljet_attached_to_r_mm": 118.824,
  "Q_effective_dome_Ls": 3.881,
  "dewpoint_dome_mean_C": 45.744,
  "T_exhaust_massavg_C": 78.701,
  "T_cart_inlet_massavg_C": 77.738,
  "T_cart_inlet_max_C": 121.282,
  "T_dish_areaavg_C": 114.275,
  "T_dish_max_C": 133.708,
  "T_cap_max_C": 97.383,
  "T_basket_out_max_C": 96.462,
  "T_glass_max_C": 91.226,
  "short_circuit_pct": 0.5,
  "p_least_negative_glass_or_rim_Pa": -13.366,
  "Q_air_heat_in_lid_W": 202.217,
  "monitor_T_exhaust_last_pk2pk": 0.878
 },
 "E_485_14": {
  "s_glass_areaavg": 2.162,
  "s_glass_max": 3.582,
  "walljet_attached_to_r_mm": 91.134,
  "Q_effective_dome_Ls": 1.39,
  "dewpoint_dome_mean_C": 63.261,
  "T_exhaust_massavg_C": 65.862,
  "T_cart_inlet_massavg_C": 64.839,
  "T_cart_inlet_max_C": 96.524,
  "T_dish_areaavg_C": 91.113,
  "T_dish_max_C": 104.626,
  "T_cap_max_C": 92.558,
  "T_basket_out_max_C": 91.362,
  "T_glass_max_C": 123.723,
  "short_circuit_pct": 0.5,
  "p_least_negative_glass_or_rim_Pa": -13.462,
  "Q_air_heat_in_lid_W": 140.909,
  "monitor_T_exhaust_last_pk2pk": 0.466
 },
 "E_shal": {
  "s_glass_areaavg": 0.007,
  "s_glass_max": 0.03,
  "walljet_attached_to_r_mm": 118.453,
  "Q_effective_dome_Ls": 3.79,
  "dewpoint_dome_mean_C": 45.874,
  "T_exhaust_massavg_C": 81.7,
  "T_cart_inlet_massavg_C": 80.719,
  "T_cart_inlet_max_C": 125.378,
  "T_dish_areaavg_C": 121.764,
  "T_dish_max_C": 136.712,
  "T_cap_max_C": 99.264,
  "T_basket_out_max_C": 98.173,
  "T_glass_max_C": 91.765,
  "short_circuit_pct": 0.5,
  "p_least_negative_glass_or_rim_Pa": -13.443,
  "Q_air_heat_in_lid_W": 216.576,
  "monitor_T_exhaust_last_pk2pk": 0.429
 },
 "E_shal_hyst": {
  "s_glass_areaavg": 0.014,
  "s_glass_max": 0.058,
  "walljet_attached_to_r_mm": 117.809,
  "Q_effective_dome_Ls": 3.421,
  "dewpoint_dome_mean_C": 48.034,
  "T_exhaust_massavg_C": 77.789,
  "T_cart_inlet_massavg_C": 76.941,
  "T_cart_inlet_max_C": 118.522,
  "T_dish_areaavg_C": 108.603,
  "T_dish_max_C": 133.509,
  "T_cap_max_C": 100.823,
  "T_basket_out_max_C": 99.712,
  "T_glass_max_C": 97.434,
  "short_circuit_pct": 0.5,
  "p_least_negative_glass_or_rim_Pa": -13.443,
  "Q_air_heat_in_lid_W": 197.847,
  "monitor_T_exhaust_last_pk2pk": 6.223
 },
 "E_shal14": {
  "s_glass_areaavg": 0.008,
  "s_glass_max": 0.034,
  "walljet_attached_to_r_mm": 117.648,
  "Q_effective_dome_Ls": 4.006,
  "dewpoint_dome_mean_C": 45.135,
  "T_exhaust_massavg_C": 82.542,
  "T_cart_inlet_massavg_C": 81.505,
  "T_cart_inlet_max_C": 122.867,
  "T_dish_areaavg_C": 118.241,
  "T_dish_max_C": 133.66,
  "T_cap_max_C": 99.183,
  "T_basket_out_max_C": 98.193,
  "T_glass_max_C": 93.563,
  "short_circuit_pct": 0.5,
  "p_least_negative_glass_or_rim_Pa": -13.442,
  "Q_air_heat_in_lid_W": 220.616,
  "monitor_T_exhaust_last_pk2pk": 0.004
 }
}
