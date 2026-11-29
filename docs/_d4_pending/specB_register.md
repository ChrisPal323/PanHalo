# Register of pending markers: `docs/V2_design_spec.md`, revision D4 (closed)

Agent: spec closing pass. Date: 23 November 2026, evening. This file replaces the final-pass register of the same name (18:50), which listed 42 `[pending review]` value markers and 13 mentions of the marker.

**No marker remains.** The specification carries no `[pending review]`, `[pending D4 model]` or `[pending D4 cost]` marker, and no other string beginning `[pending`, anywhere in its text (history sections included). There is no open row in this register. `python3 analysis/spec_v2/v4_spec_sizing.py --check` now fails if a pending marker reappears in the spec or a marker row reappears here (all three flag files are present).

**Review status.** The independent review of the airflow simulation had not reported when the specification was closed. The specification says so once, in its status lines at the top, and says that a dated review section at the end of `analysis/cfd/fix/fix_final.md`, if present, wins over the simulation values it quotes. No dated review section was present at the end of `fix_final.md` when the values below were read.

How to read this table: one row per flag file, the state found when the document was closed, and what the specification did with the source it releases.

| Flag file (`docs/_d4_pending/`) | Source it releases | State when closed | In the spec |
|---|---|---|---|
| `DONE_cad.txt` | CAD's last details and the mass total | Present (18:09) | Every CAD value final (1,094.7 g complete; groups; areas; the fan board, plate, shield, tail, magnets, service strut, ledge and mesh band); unchanged by this pass |
| `DONE_cost.txt` | `cost_canonical.json`, `BOM_and_cost.md`, `bom_prototype.csv` | Present (18:43) | Every cost value final (lead 12.7); re-checked against `cost_canonical.json` in this pass, none changed |
| `DONE_cfd.txt` | `analysis/cfd/fix/fix_final.md` and `fix_final.json` | Present (19:39); report written 19:38, no review section at its end | Every one of the 42 value markers resolved from the report; marker removed |

**How the 42 value markers were resolved.** How to read this table: one row per former value marker (V01 to V42, in the order of the final-pass register rows 1 to 42), the spec section, the value as it stood under the marker, the released value from `fix_final.md` / `fix_final.json`, and whether it changed. Case names are those of `fix_final.json` (the 260 °C pan, 10 in pan and leaky-seat cases there are the second coupling pass, `_i2`).

| Marker | Section | Value under the marker | Released value (`fix_final`) | Changed? |
|---|---|---|---|---|
| V01 | 0.1, smoke | Dome suction 24 / 14 / 51 Pa; at least 7 Pa at Low | -23.8 / -13.94 / -50.95 Pa; least -7.25 Pa | No (rounded the same) |
| V02 | 0.1, steam | Effective replacement 2.7 s Medium / 3.7 s Low | 2.695 / 3.493 s | Yes: Low 3.5 s |
| V03 | 0.1, steam | Dew point about 58 / 63 °C | 57.86 / 62.13 °C | Yes: Low 62 °C; margin to 65 °C "about 3 degrees" (was 2); glass margin "at least 16 K in every case (19.5 K at Medium)" (was "at least 19") |
| V04 | 0.2 | Medium: 57.9 °C, 19.5 K, 59.5 / 86.6 °C, 1.80 L/s, 23.8 Pa | 57.86, 19.53, 59.52 / 86.57, 1.802, -23.8 | No |
| V05 | 0.2 | Low dew point 63.0 °C, 2 K to spare | 62.13 °C | Yes: 62.1 °C, about 3 K |
| V06 | 0.3, air-wash | 57.9 °C (63.0 at Low); 19.5 K; 1.80 L/s; 2.7 s | 57.86 (62.13); 19.53; 1.802; 2.695 | Yes: Low 62.1 |
| V07 | 0.3, containment | 23.8 / 14.0 / 51.0 Pa; 7.2 Pa | -23.8 / -13.94 / -50.95; -7.25 | Yes: Low 13.9 Pa |
| V08 | 0.3, exhaust | 68.3 °C dry gas | 68.35 °C | No |
| V09 | 0.3, read plainly | Coupled 4 to 12 K above the comparison runs | Medium: exhaust +8.9, glass mean +7.7, glass max +4.1, hub +11.5 K; Low drum +12.2 K | No |
| V10 | 1.3 R3 | Low 14.0 / 7.2; Medium 23.8 / 12.7; High 51.0 Pa | 13.94 / 7.25; 23.8 / 12.66; 50.95 | Yes: Low 13.9 Pa |
| V11 | 1.3 R11 | 68.3 °C | 68.35 °C | No |
| V12 | 1.3 R12 | Cartridge inlet up to 86.9 Low / 77.2 Medium | 88.05 / 77.16 °C; leaky seat 116.39 °C | Yes: Low 88.1 °C; the leaky seat (116 °C, 4 K under the 120 °C rating) added to the value and the status |
| V13 | 1.3 R29 | 57.9 / 63.0 °C; 19.5 K; 1.80 L/s | 57.86 / 62.13; 19.53; 1.802 | Yes: Low 62.1 °C, "about 3 K" in the status |
| V14 | 4.4 PC dome | Glass 60 / 87 °C Medium; 65 / 92 °C Low | 59.52 / 86.57; 64.98 / 91.62 | No |
| V15 | 6.3 bases | Comparison 4 to 12 K under coupled | as V09 | No |
| V16 | 6.3 table | Exhaust dry 76.0 / 68.3 / 59.9 °C | 76.55 / 68.35 / 59.89 | Yes: Low 76.6 °C |
| V17 | 6.3 table | Cartridge inlet 75.1 / 86.9; 67.6 / 77.2; 59.4 / 66.9 °C | 75.59 / 88.05; 67.61 / 77.16; 59.4 / 66.91 | Yes: Low 75.6 / 88.1 |
| V18 | 6.3 table | Dome air 95.3 / 87.1 / 77.1 °C | 94.71 / 87.07 / 77.06 | Yes: Low 94.7 |
| V19 | 6.3 table | Glass 65.0 / 91.6; 89.3 \| 59.5 / 86.6; 84.4 \| 52.9 / 78.8; 76.9 °C | 64.98 / 91.62; 89.31 \| 59.52 / 86.57; 84.43 \| 52.86 / 78.79; 76.92 | No |
| V20 | 6.3 table | Flange underside 76.4 / 69.2 °C; High not reported | 76.31 / 69.24 / 60.56 | Yes: Low 76.3; High 60.6 added |
| V21 | 6.3 table | Dish 102.8 / 109.8; 91.8 / 99.7; 79.4 / 85.8 °C | 103.84 / 110.38; 91.79 / 99.67; 79.45 / 85.84 (report table 79.5) | Yes: Low 103.8 / 110.4; High 79.5 |
| V22 | 6.3 table | Drum 65.3 / 59.3 °C; High not reported | 65.15 / 59.25 / 51.97 (report table 65.1 / 59.2 / 52.0) | Yes: 65.1 / 59.2; High 52.0 added |
| V23 | 6.3 table | Rim 153.8 / 153.8 / 153.7 °C | 153.8 / 153.78 / 153.74 | No |
| V24 | 6.3 table | Dew point 63.0 / 57.9 / 50.3 °C | 62.13 / 57.86 / 50.34 | Yes: Low 62.1 |
| V25 | 6.3 table | Glass margin 22.2 / 19.5 / 16.8 K | 22.24 / 19.53 / 16.79 | No |
| V26 | 6.3 table | Flushing / replacement 1.31 / 3.7; 1.80 / 2.7; 2.91 / 1.7 | 1.391 / 3.493; 1.802 / 2.695; 2.906 / 1.672 | Yes: Low 1.39 / 3.5 |
| V27 | 6.3 table | Suction 14.0 / 7.2; 23.8 / 12.7; 51.0 / 28.0 Pa | 13.94 / 7.25; 23.8 / 12.66; 50.95 / 27.96 | Yes: Low 13.9 |
| V28 | 6.3, other cases | First coupling pass of the 260 °C pan, 10 in pan and leaky seat | Second pass (`_i2`): make-up 39.7 / 33.9 / 32.1; dew point 58.0 / 53.4 / 62.3; glass 69.6 / 104.2; 101.4 \| 55.9 / 81.8; 79.8 \| 65.4 / 98.5; 96.0; cartridge inlet 77.0 / 88.7 \| 65.2 / 74.5 \| 82.9 / 116.4; dish 107.5 / 117.3 \| 88.6 / 96.9 \| 126.8 / 128.4; rim 181.5 / 150.2 / 124.6; suction 24.1 / 12.8 \| 23.7 / 12.5 \| 9.8 / 5.2; fume and jet unchanged | Yes: every column; rows for the exhaust (77.9 / 65.9 / 83.7 °C) and the air round the head (51.4 / 44.4 / 54.8 °C) added |
| V29 | 6.3, leaky seat | Cartridge inlet about 117 °C | 116.39 °C | Yes: about 116 °C; the paragraph restated (jet to r 113 short of r 115; dew point 62.3 °C; exhaust 83.7 °C) |
| V30 | 6.3, humidity | Medium 57.9 °C | 57.86 °C | No (Low in the same paragraph: 62.1 °C, about 3 K) |
| V31 | 6.3, fogging | Glass 19.5 to 22 K above the dew point | 16.2 to 22.2 K over all coupled cases (19.53 at Medium) | Yes: 16 to 22 K (19.5 K at Medium) |
| V32 | 6.3, SAFETY | 260 °C pan glass 104 / 101 °C | 104.17 / 101.42 °C | No |
| V33 | 6.3, SAFETY | 87 / 84 °C Medium; 92 / 89 °C Low | 86.57 / 84.43; 91.62 / 89.31 | No |
| V34 | 6.3, SAFETY | Rim about 182 °C on the 260 °C pan | 181.47 °C | No |
| V35 | 6.3, SAFETY | Flange / dish 69 / 92 (100) Medium; 76 / 103 (110) Low; dish 116 on the 260 °C pan | 69.24 / 91.79 (99.67); 76.31 / 103.84 (110.38); 117.27 | Yes: Low dish 104; 260 °C pan dish 117; leaky-seat dish 128 °C added |
| V36 | 7.5, glass | 11 to 20 K | 11.2 to 22.2 K (comparison and coupled) | Yes: 11 to 22 K |
| V37 | 8, SAFETY | Glass about 105 °C | 104.17 °C | No |
| V38 | 9.1 criteria table | 57.9 / 63.0 °C; 19.5 K | 57.86 / 62.13; 19.53 | Yes: Low 62.1 |
| V39 | 9.1 criteria table | 68.3 °C dry gas | 68.35 °C | No |
| V40 | 9.1 limits | 68.3 °C; 67.6 / 77.2 °C; 59.5 / 86.6 °C | 68.35; 67.61 / 77.16; 59.52 / 86.57 | No |
| V41 | 9.1 limits | 57.9 °C | 57.86 °C | No |
| V42 | 9.2 CFD-1 | 63.0 / 57.9 / 50.3 °C; 19.5 K; 67.6 / 77.2 °C; 86.6 °C; 104 °C; leaky 9.9 / 5.2 Pa, about 117 °C | 62.13 / 57.86 / 50.34; 19.53; 67.61 / 77.16; 86.57; 104.17; 9.84 / 5.2, 116.39 | Yes: status rewritten as run and reported, Low 62.1, leaky 9.8 Pa and 116 °C, jet to r 113 |

**The 13 mentions of the marker (M1 to M13 of the final-pass register).** M1 (What D4 changes) and M2 (the Tags definition) deleted; M3 (0.3, how to read) deleted; M4 (6.3 bases), M5 (9.1) and M6 (9.2 CFD-1) reworded to the released report; M7 (11, Still open) replaced by a pointer to the review status at the top; M8 (Appendix B) rewritten as "Sources released when D4 was closed"; M9 (Appendix B, the sizing script) reworded without the marker string; M10 (Appendix D, Tags) reworded; M11 (Issue 31) reworded; M12 and M13 (revision notes of the final pass) reworded as history without the marker string. A new revision note records this closing.

**Rulings brought in by the closing pass.** Lead 12.5 item 2 (Low dew point 62.1 °C) in 0.1, 0.2, 0.3, R29, 6.3, 9.1, CFD-1, 11 and Issue 49. Lead 12.6 item 7 in its final wording (now agrees with item 8): Issue 55 closed. Lead 12.6 item 8 (final): the plate temperatures (up to about 97 °C in use, 108 °C at the 8 W limit, 100 to 120 °C in a hot soak) added to the fire-cut row of 5.3.1. Lead 12.6 items 9 and 13 (final) were already in and were re-read. Lead 12.7 item 5: the thermostat's drawn envelope stated as a maximum, with the specified part size, in 3.2 and 4.1 as well as 11.1 and Appendix B. Lead 12.7 items 1 to 4: already in; re-checked against `cost_canonical.json`.

**Values deliberately left as they are (no marker, not from `fix_final`).**
- The 1-D model (`analysis/model/results/v2_fix.md`, 16:44, not regenerated): fan pressure, speed, power, noise, runtime, cooks, the exhaust 71.9 °C and the heat pick-up 127 / 153 / 195 W. The report gives 129 / 153 / 198 W after the Low run was extended; the spec notes the difference in 6.3 and Appendix B and does not rescale the model.
- The fix-study comparison runs and the exterior study (ruled on in lead 12.1 to 12.3), including "about 47 / 54 / 40 °C" round the head in the plain-words sections; 6.3 and CFD-3 now also give the coupled values (46.1 / 54.6 / 39.0 °C).
- CAD values, electronics values (`docs/electronics.md` revision 4) and the cost values (final, lead 12.7).
