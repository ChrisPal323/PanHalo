# materials register of pending markers (D4, closed)

Agent: materials, closing pass. File: `docs/materials_cleaning_assembly.md` (revision D4, closed). Date: 23 November 2026, late evening. This register replaces the one written at the end of the final pass (18:31), which listed 112 occurrences of `[pending review]` (6 explanatory mentions M1 to M6, 24 simulation values C1 to C24, 82 prices P1 to P82).

**No marker remains.** The document contains no `[pending` string of any kind (`[pending review]`, `[pending D4 model]`, `[pending D4 cost]`): checked by search after the last edit, 0 occurrences. Nothing was left unresolved.

**State of the sources when the document was closed** (all three flag files read):
- `DONE_cad.txt` (18:35): present. CAD values were already final at the final pass; masses re-checked against `cad/out_v4/mass_table.json` (complete lid 1,094.7 g, all-silicone rim 1,084.8 g, groups and every body row of table 1.1 unchanged).
- `DONE_cost.txt` (18:43): present. Every price checked against `docs/_d4_pending/cost_canonical.json`, `docs/BOM_and_cost.md` (tables `bom_lines`, `tooling`, `basket_routes`, `waterfall_ref`) and `docs/bom_prototype.csv`.
- `DONE_cfd.txt` (19:40): present. `analysis/cfd/fix/fix_final.md` and `fix_final.json` (19:08) exist. **They have no dated review section**: the independent review of the airflow simulation had not reported when the document was closed. The document says so once, in its status line at the top, together with the rule that a dated review section at the end of `fix_final.md`, if one appears, wins over the simulation values quoted. Per the flag, no per-value marker is used for this.

**Line numbers** below are as the document stood when this register was closed (1,447 lines); search for the quoted text if they have moved.

### Explanatory mentions (M1 to M6)

How to read this table: each former mention of the tag and what it became.

| # | Where now (line) | What was done |
|---|---|---|
| M1 | Plain words, "How final the numbers are" (20) | Rewritten: every source was released at closing; nothing waits for a later pass; the outstanding airflow review is named in the status line (3) |
| M2 | Tags table (37 to 52) | The `[pending review]` row deleted. The `[CFD coupled]` row now names the report and its final cases |
| M3 | 1.3 sources (179) | Rewritten to cite `fix_final.md`, the warm-glass sensitivity run, and why the report's exhaust sits below the 1-D model's design value |
| M4 | Appendix A, "Opening" (1348) | "the only pending tag left is [pending review]" became "no pending tag is left"; basis now "decision record 1 to 12.7" |
| M5 | Appendix A, final-pass changes (1363) | The parenthesis about the tag removed; a new block "Changes in the closing pass" (1368) lists what moved |
| M6 | Revision notes, final-pass entry (1437) | Reworded as history; a new "closing pass" entry (1431) added above it |

### Simulation values (C1 to C24): released by `DONE_cfd.txt`

How to read this table: one row per former marker, with the value kept at the final pass, the final value now in the document, and the source. Cases are the final ones of `fix_final.md`: Medium `fix_cpl_Q4`, Low `fix_cpl_Q3` (extended run, metrics of 18:29), High `fix_cpl_Q6`, 260 °C pan `fix_cpl_Q4_pan260_i2` (second coupling step), leaking seat `fix_cpl_Q4_leaky_i2` (second coupling step). Values the report does not tabulate (basket drum outside maximum, perforated cone, cartridge frame) are read from the same cases' `metrics.json`. Temperatures in °C.

| # | Line | Quantity | Kept at the final pass | Final (now in the document) | Moved? | Source |
|---|---|---|---|---|---|---|
| C1 | 91 | Glass inner max, Medium / Low (1.1) | 87 / 92 | 87 / 92 | no | fix_final.md case table: 86.6 / 91.6 |
| C2 | 94 | Rim silicone at the pan contact (1.1) | 154 | 154 | no (wording: "the same at Low, Medium and High"; the 10 in pan gives 150.2) | 153.8 |
| C3 | 100 | Dish max Medium / Low; flange (1.1) | 100 / 110; 71 | 100 / 110; 71 (78 at Low added) | no | 99.7 / 110.4; flange max 70.6 / 77.9 |
| C4 | 190 | Glass inner mean / max at Medium, Low, High; outer max Medium (1.3) | 59.5 / 86.6; 65.0 / 91.6; 52.9 / 78.8; 84.4 | same | no | fix_final.json glass_inner_mean, glass_inner_max, glass_outer_max |
| C5 | 190 | Glass, 260 °C pan: mean / max, outer max (1.3) | 68.5 / 103.7; 101.0 | **69.6 / 104.2; 101.4** | yes (second coupling step) | pan260_i2 |
| C6 | 190 | Glass margin to 250 (1.3) | about 160 (92 at Low) | same | no | from C4 |
| C7 | 191 | Rim, normal use (1.3) | 154 | 154 | no | as C2 |
| C8 | 191 | Rim over a 260 °C pan (1.3) | 181.5 | 181.5 | no | pan260_i2: 181.47 |
| C9 | 191 | Rim margin to 200 (1.3) | about 45 | about 45 | no | from C7 |
| C10 | 196 | Basket at Medium and Low (1.3) | ... Low dish 103.3 / 110.1 | Medium unchanged (59.2 / 84.8; 69.2 / 70.6; 71.4 / 76.4; 91.8 / 99.7); Low flange 76.3 / 77.9, **dish 103.8 / 110.4** | yes (Low dish; extended run) | fix_final.json dish_mean, dish_max, flange_*; Q4 metrics T_basket_out_max_C 84.81, T_band_* 71.37 / 76.41 |
| C11 | 196 | Dish over a 260 °C pan (1.3) | 106.4 / 116.3 | **107.5 / 117.3** | yes | pan260_i2 |
| C12 | 196 | Dish with a leaking seat (1.3) | about 127 | **126.8 / 128.4** (mean / max) | stated in full | leaky_i2 |
| C13 | 196 | Basket margin (1.3) | about 180 (110 at Low) | same | no | from C10 |
| C14 | 197 | Cone wall under the sleeve (1.3) | 71.4 / 76.4 | 71.4 / 76.4 (80.0 / 87.2 at Low added) | no | Q4, Q3 metrics T_band_areaavg_C, T_band_max_C |
| C15 | 198 | Cartridge local values, Medium and Low (1.3) | Low inlet 75.3 / 87.5; frame Low 81.1 | Medium unchanged (67.6 / 77.2; frame 73.3; cap 85.6); **Low inlet 75.6 / 88.1, frame 81.2**, cap 91.0 | yes (Low; extended run) | fix_final.md case table; Q3 metrics T_cart_wall_max_C 81.19 |
| C16 | 198 | 260 °C pan: inlet max; cap max (1.3) | 87.5; 100.5 | **88.7; 101.7** | yes | pan260_i2 |
| C17 | 198 | Leaking seat: inlet mean / max (1.3) | 83 / 117 | **83 / 116** | yes | leaky_i2: 82.92 / 116.39 |
| C18 | 198 | Cartridge margin on the hottest local gas (1.3) | 32 (87.5) | 32 (**88.1**) | value in brackets | from C15 |
| C19 | 466 | Rim at the pan contact (2.5) | about 154 | about 154 | no | as C2 |
| C20 | 466 | Rim over a 260 °C pan (2.5) | about 182 | **about 181** | yes (181.47 rounds to 181) | pan260_i2 |
| C21 | 524 | SAFETY: glass max Medium, Low, 260 °C pan (3.2) | about 87, 92, 104 | about 87, 92, 104 | no | 86.6, 91.6, 104.2 |
| C22 | 525 | SAFETY: dish max Medium, Low (3.2) | about 100, 110 | about 100, 110 (and about 117 over a 260 °C pan, added) | no | 99.7, 110.4, 117.3 |
| C23 | 1115 | Cartridge RFQ: local maxima at Low (6.3) | about 88, 91 | about 88, 91 (leaking-seat 116 added) | no | Q3: 88.05, 91.01 |
| C24 | 1321 | Issue 11: flange in normal use, Medium | about 70 | about 70 (78 at Low added) | no | flange mean 69.2, max 70.6 |

Margins re-checked after the changes (as the final-pass register asked): glass 250 − 91.6 = 158 (about 160); rim 200 − 154 = 46 (about 45); basket 290 − 110.4 = 180; cartridge 120 − 88.1 = 32. The safety lines of 3.2 hold.

**Related values that were not marked but changed in the closing pass** (simulation values the flag says to take from `fix_final.md`):
- Low dome-mean dew point **62.1 °C** (was 63.0, from `v2_fix.md`, which quotes the run before it was extended); decision record 12.5 item 2 now says the same (3.3, line 552).
- Glass condensation margin 19.5 K at Medium, 22.2 K at Low, now tagged [CFD coupled] (was tagged [model D4]).
- Outlet jet a few centimetres from the drum: about 60 °C at Medium, about 69 °C at Low from the coupled exterior runs (was 61 / 67 from the exterior study; 3.2, line 527).
- Dome suction at Medium 23.8 Pa (coupled) beside the 1-D model's 23.7 Pa (4.5); exhaust dew point about 47 °C tagged [CFD coupled] (2.4, 5.4).

### Prices (P1 to P82): released by `DONE_cost.txt`

How to read this table: one row per group of former markers in section 6.0, with its lines, the source table and the result. Every value in each row was compared, not only the one that carried the tag.

| Rows | Lines | 6.0 table | Source | Result |
|---|---|---|---|---|
| P1 to P17 | 929 to 945 | BOM lines (15 lines, labour, materials total), three volumes each | `bom_lines` final D4 columns; labour from `waterfall_ref`; total from `materials_1k/_5k/_10k` | all unchanged |
| P18 to P36 | 951 to 969 | Tooling (18 tools and the total), production and bridge, and the five "first D4 costing" notes | `tooling` | all unchanged |
| P37 to P42 | 975 to 980 | Perforation routes: step cost, basket line change, extra tooling | `basket_routes` | all unchanged |
| P43 to P46 | 986 to 991 | Materials, ex-works, landed at 25 %, cartridge factory price | `cost_canonical.json` | all unchanged |
| P47 to P50 | 1000 to 1001 | Left per backer at 5k (both ladders); backers to fund delivery | `contribution_5k_25pct_*`, `backers_to_fund_delivery_lead_mix_25pct`, `_ladder_up_25pct` | all unchanged |
| P51 to P81 | 1010 to 1040 | 31 prototype rows: unit price, quantity, subtotal | `bom_prototype.csv` | all unchanged |
| P82 | 1041 | Prototype totals Gate 0 / Rev A / Rev B / together | `prototype_gate0`, `_revA`, `_revB`, `_total` | unchanged; "optional items, $747, not included" added |

A script compared 113 values of section 6.0 with the three cost files: 0 differences. Added from decision record 12.7 (and the canonical file): landed at 10 % duty $67.35 / $50.05 / $44.12; delivered to the backer at 25 % $97.40 / $77.50 / $70.59; one-time costs $210,506 ($41,821 before a campaign, $168,685 after); optional prototype items $747; the reading of 12.7 items 3 and 4.

### Other rulings brought in at closing

- Decision record 12.7 item 5: magnets 2 × 1 × 2 mm (2.2, section 9 item 12); bright ring r 25 to 35 mm (1.1, 2.4, 5.2; Issue 36 closed as ruled); thermostat envelope 20 × 7.3 × 3.8 mm is a maximum, part specified 15 to 20 × 5 to 7.3 × 2.5 to 3.8 mm (1.1, 2.4, section 9 item 14); struts three of 1.2 mm and one service strut of 2.5 mm (2.3).
- Decision record 12.6 item 8, final wording: the fallback (thermostat on the collector floor, second hollow strut, seam 13.38 cm²) and the plain statement that the thermostat is a slow backup sensing the same mixed gas, the firmware's stop the only fast cut (2.4).
- Decision record 12.6 items 7, 9 and 13 and 12.5 item 2: checked against the final wording; 7, 9 and 13 were already carried, 12.5 item 2 applied (Low 62.1 °C).

### If the airflow review reports later

Not a marker, a watch item. If a dated review section appears at the end of `analysis/cfd/fix/fix_final.md`, re-check the values it changes against rows C1 to C24 and the related values above, and the margins of table 1.3 (glass, rim, basket, cartridge) and the SAFETY lines of 3.2.
