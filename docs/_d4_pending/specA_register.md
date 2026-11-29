# specA register of pending markers (D4 pass)

Agent: specA. File: `docs/V2_design_spec.md` (specA's sections: title block, 0, 1, 2, 3, 4.1, 4.2, 9, Issues). Date: 23 November 2026.

Rules (D4 brief section 4): each marker sits directly after a D3 value kept until the 1-D model re-run (`analysis/model/results/v2_fix.md`, with `page_data.json`) or the coupled final CFD (`analysis/cfd/fix/fix_final.md`) lands, or until `docs/BOM_and_cost.md` is re-costed for D4. The later pass replaces each value from its source and removes the marker. Neither `v2_fix.md` nor `fix_final.md` existed when this register was written (checked by `analysis/spec_v2/v4_spec_sizing.py`, which reports them under `pending_inputs`).

Counts: 39 marker strings in specA's sections = 37 value markers (31 `[pending D4 model]`, 6 `[pending D4 cost]`, lines 3 to 39 below) + 2 marker definitions in the Tags list (lines 1 and 2). Search the spec for the literal marker; each row quotes enough text to find it.

How to read this table: one row per marker, in the order they appear in the file. "Replaced by" names the result that supplies the D4 value.

| # | Heading | Quantity | D3 value kept | Replaced by |
|---|---|---|---|---|
| 1 | Tags (title block) | Definition of `[pending D4 model]` | (definition, no value) | Delete the tag line once the last model marker is gone |
| 2 | Tags (title block) | Definition of `[pending D4 cost]` | (definition, no value) | Delete the tag line once the last cost marker is gone |
| 3 | 0.1 The lid in plain words (cleaning, item 2) | Cartridge life, "fit a new cartridge about every N cooks" | about 30 cooks | `v2_fix.md` cartridge life (particulate and carbon) |
| 4 | 0.3 Headline numbers, row Speeds | Medium firmware set-point to start | 3.65 L/s | `v2_fix.md` Medium set-point for 45 dBA (lead 9.3, 11.5: the exhaust limit wins) |
| 5 | 0.3 Headline numbers, row Noise | Noise at 1 m, bare fan | Low 42.2; Medium 46.1 at 4.0 L/s, 44.9 at 3.65 L/s; High 52.2 dBA | `v2_fix.md` noise at each speed |
| 6 | 0.3 Headline numbers, row Odour | Carbon single-pass removal (well-adsorbed probe) | 48 % at 4.0 L/s, 51 % at 3.65 L/s | `v2_fix.md` carbon NTU / single pass at the D4 hot flow |
| 7 | 0.3 Headline numbers, row Cartridge life | Cartridge life | about 30 cooks (19 to 37) | `v2_fix.md` life |
| 8 | 0.3 Headline numbers, row Cooks per charge | Cooks per charge, new / end of life | 9.7 (7.4) at 3.65 L/s; 8.9 (6.7) at 4.0 L/s | `v2_fix.md` energy / runtime |
| 9 | 0.3 Headline numbers, row Exhaust at Medium | Exhaust temperature at Medium, 230 °C pan | 73 °C at 4.0 L/s; 75 °C at 3.65 L/s | `fix_final.md` coupled exhaust (37 °C make-up air) and `v2_fix.md`; also update the "68 to 71 °C" estimate sentence in the same cell |
| 10 | 0.3 Headline numbers, row Ex-works cost | Ex-works per lid and tooling | $49.3 / $37.9 / $33.6 at 1k / 5k / 10k; tooling about $94k | `docs/BOM_and_cost.md` D4 re-cost |
| 11 | 0.3 Read this plainly, bullet "$79 price" | Landed cost at the 25 % tariff floor | about $70 at 1k and $52 at 5k | `docs/BOM_and_cost.md` D4 re-cost (section 2) |
| 12 | 0.4 What to do this week, item 6 Firmware | Medium set-point for the prototype firmware | 3.65 L/s | `v2_fix.md` Medium set-point |
| 13 | 1.1 Definition, table row 2 (Cartridge) | Cartridge replacement interval | about every 30 cooks | `v2_fix.md` life |
| 14 | 1.2 Speeds, row Low | Hot flow at the fan, Low | 4.02 L/s | `v2_fix.md` hot volume flow at the fan (coupled exhaust temperature) |
| 15 | 1.2 Speeds, row Medium (flow column) | Medium firmware set-point | 3.65 (7.7 CFM) | `v2_fix.md` Medium set-point |
| 16 | 1.2 Speeds, row Medium (hot flow column) | Hot flow at the fan, Medium | 5.12 L/s at 4.0; 4.73 L/s at 3.65 | `v2_fix.md` hot volume flow |
| 17 | 1.2 Speeds, row High | Hot flow at the fan, High | 7.29 L/s | `v2_fix.md` hot volume flow |
| 18 | 1.2 Speeds, bullet "Medium is a firmware set-point" | Flow at which the noise estimate reaches 45.0 dBA | 3.69 L/s | `v2_fix.md` |
| 19 | 1.3 Requirements, R1 | Speed cap and flow at "filter due" | Medium 3.65 L/s held to media ×1.56 at a 4,690 rpm cap; 3.29 L/s (−10 %) at filter due | `v2_fix.md` speed caps |
| 20 | 1.3 Requirements, R2 | System pressure at Medium, clean, hot | 113 Pa at 4.0 L/s; 101 Pa at 3.65 L/s | `v2_fix.md` pressure budget (also re-judge the R2 status "No") |
| 21 | 1.3 Requirements, R5 | Noise at 1 m | Low 42.2; Medium 46.1 at 4.0, 44.9 at 3.65; High 52.2 dBA | `v2_fix.md` noise |
| 22 | 1.3 Requirements, R6 | Noise at the speed cap, filter loading | 46.8 dBA at 4,690 rpm (3.65 set-point); 48.0 dBA at 4,930 rpm (4.0) | `v2_fix.md` |
| 23 | 1.3 Requirements, R8 | Odour single pass | 48 % at 4.0, 51 % at 3.65, 58 % at Low | `v2_fix.md` carbon |
| 24 | 1.3 Requirements, R9 | Cartridge life | 19 to 37 cooks; carbon 18 to 36 | `v2_fix.md` life |
| 25 | 1.3 Requirements, R10 | Cartridge cost of goods | $2.83 / $2.00 at 1k / 10k | `docs/BOM_and_cost.md` D4 re-cost (status "No" to re-judge) |
| 26 | 1.3 Requirements, R11 | Exhaust at Medium | 73 °C at 4.0 L/s; 74.6 °C at 3.65 L/s | `fix_final.md` and `v2_fix.md` (status "at risk" to re-judge) |
| 27 | 1.3 Requirements, R12 (first) | Hot-side temperatures, electric / induction, 230 °C pan | 66 to 78 °C | `fix_final.md` (cartridge face, cap, deck, drum) and `v2_fix.md` |
| 28 | 1.3 Requirements, R12 (second) | Gas estimate (LOW confidence) | about 103 °C at Medium, 95.5 °C at High | `v2_fix.md` gas case (still not validated: R32) |
| 29 | 1.3 Requirements, R16 | Runtime | 9.7 / 7.4 cooks, 3.1 h continuous at 3.65 L/s; 8.9 / 6.7 cooks, 2.6 h at 4.0 L/s; reserve 56 min | `v2_fix.md` energy (status "No" at 4.0 L/s to re-judge) |
| 30 | 1.3 Requirements, R25 | Ex-works cost and tooling | $49.26 / $33.58 / $30.42; tooling about $94k | `docs/BOM_and_cost.md` D4 re-cost |
| 31 | 1.4 V1 and V2 compared, row Fan | Fan speed and electrical power at Medium | 4,320 rpm, about 2.1 W at 3.65 L/s; 4,580 rpm, 2.5 W at 4.0 L/s | `v2_fix.md` operating points |
| 32 | 1.4 V1 and V2 compared, row Noise | Noise at Medium | 44.9 dBA at 3.65 L/s; 46.1 dBA at 4.0 L/s | `v2_fix.md` |
| 33 | 9.3 Prototype tests, F1 pass column | Pack and basket + cartridge path Δp limits at 4.0 L/s cold | pack ≤ 42 Pa; path ≤ 72 Pa (D3 design 38 / 66 Pa plus margin) | `v2_fix.md` cold budget of the D4 pack and path (cone, mesh, plenums, pack, carbon); keep a similar margin |
| 34 | Issues, open issue 39 | Exhaust at Medium on the D3 budget | 73 °C at 4.0 L/s, 74.6 °C at 3.65 L/s | `fix_final.md` / `v2_fix.md`; re-judge whether Issue 39 stays open |
| 35 | Issues, open issue 3 (Issue column) | Medium pressure, noise and the 45 dBA flow | 113 Pa and 46.1 dBA at 4.0 L/s; 45.0 dBA at 3.69 L/s | `v2_fix.md` |
| 36 | Issues, open issue 3 (What D4 does column) | Prototype Medium set-point | 3.65 L/s | `v2_fix.md` Medium set-point |
| 37 | Issues, open issue 11 | Cartridge cost | $2.83 at 1k, $2.00 at 10k | `docs/BOM_and_cost.md` D4 re-cost |
| 38 | Issues, open issue 14 | Low and High noise against their goals | Low 42.2 dBA, High 52.2 dBA | `v2_fix.md` noise |
| 39 | Issues, open issue 18 | Exhaust the 7530 mule fan breathes, Low and Medium | 73 to 78 °C | `fix_final.md` / `v2_fix.md` (expect higher with the warm make-up air) |

Values deliberately left without a marker (not in the brief's pending list, or taken from documents that are already at the D4 state); the later pass should still check them when the model lands:
- R13, R14, R17, R31 and 0.1 (battery): head and cell temperatures, head heat (0.16 / 0.24 / 0.43 / 0.69 W) and charge times are `docs/electronics.md` B7 estimates. They rest on the D3 power budget and on the exterior study's assumed exhaust temperatures; `electronics.md` Issue 28 already asks for B7 to be re-run from the D4 numbers.
- Every [CFD fix] number (comparison runs with 25 °C make-up air) is quoted as a simulation result with its condition. When `fix_final.md` lands, the statements about glass, exhaust and cartridge-inlet temperature in 0.2, 0.3, R11, 9.1 and Issues 32 and 39 should be updated to the coupled values.
