# plan register of pending markers (D4, closed)

Agent: plan, closing pass. File: `docs/build_and_test_plan.md` (revision D4, closed). Date: 23 November 2026, late evening. This register replaces the one written at the end of the final pass (18:29), which listed 8 `[pending review]` value markers (rows 1 to 8), the tag definition (row 0) and 4 prose mentions of the marker.

**No marker remains.** The plan contains no `[pending` string of any kind (`[pending review]`, `[pending D4 model]`, `[pending D4 cost]`), history sections included: checked by search after the last edit, 0 occurrences (14 before this pass). Nothing was left unresolved. There is no open row in this register.

**Review status.** The independent review of the airflow simulation had not reported when the plan was closed. The plan says so once, in its status lines at the top, together with the rule that a dated review section at the end of `analysis/cfd/fix/fix_final.md`, if present, wins over the simulation values it quotes. No dated review section was present at the end of `fix_final.md` when the values below were read (the report ends with its "Files" list and the re-run commands). Per `DONE_cfd.txt`, no per-value marker is used for this.

**State of the sources when the plan was closed.** How to read this table: one row per flag file in `docs/_d4_pending/`, the state found, and what the plan did with the source it releases.

| Flag file | Source it releases | State when closed | In the plan |
|---|---|---|---|
| `DONE_cad.txt` | CAD's last details and the mass total (`cad/out_v4/mass_table.json`, `checks.txt`, `parts.json`, `cad/PARAMS_v4.md`) | Present (CAD final 18:35) | Already final at the final pass; re-checked: complete lid 1,094.7 g, all-silicone rim 1,084.8 g, the six non-glass groups 552.3 g, seam 13.43 cm² net, open mesh face 25.98 cm², food room 30.0 / 37.0 to 36.0 mm. Added from CAD: the hem's 0.32 mm interference, the struts standing in the mould-pull direction (`strut_lean_deg` 0.0) with three of 1.2 mm and the 2.5 mm service strut |
| `DONE_cost.txt` | `cost_canonical.json`, `BOM_and_cost.md` 3.4, `bom_prototype.csv` | Present (18:43); the independent check moved no canonical value | Every total re-checked and unchanged; markers removed |
| `DONE_cfd.txt` | `analysis/cfd/fix/fix_final.md` and `fix_final.json` | Present (19:39); report written 19:38, no review section at its end | Every simulation marker resolved from the report; marker removed |

**How the markers were resolved.** How to read this table: one row per former marker, in the numbering of the final-pass register (row 0 the tag definition, rows 1 to 8 the value markers), the value as it stood under the marker, the released value and its source, and whether the value changed.

| # | Where (heading) | Value under the marker | Released value and source | Changed? |
|---|---|---|---|---|
| 0 | Start here / Tags | Definition of the review tag | Tag line deleted; a [CFD fix, coupled] tag added; the status lines at the top carry the review status | Removed |
| 1 | Start here / What changed in D4 | $5,613.98 all stages | $5,613.98 (`bom_prototype.csv` OVERALL TOTAL; `cost_canonical.json` `prototype_total`; lead 12.7 item 1); the stage totals added beside it | No |
| 2 | Start here / What to do this week, item 3 | Gate 0 $707.39; Rev A $1,454.17 | $707.39 and $1,454.17 (csv stage totals; `prototype_gate0`, `prototype_revA`) | No |
| 3 | 3.2 step 1, "Print the frame and the cap" | Cap about 74 to 81 °C in use (a D3 figure) | Cap up to 85.6 °C at Medium, 91.0 °C at Low, 101.7 °C at Medium over a 260 °C pan (`fix_final.json`, `cartridge_cap_max`); gas entering the pack up to 77.2 / 88.1 °C at Medium / Low (`cartridge_inlet_local_max`) | **Yes**: up to about 86 °C at Medium and 91 °C at Low |
| 4 | 3.11 D, row "Cartridge cap, chimney, frame" | 74 to 81 °C in use | As row 3, plus the chimney's exhaust 68.3 / 76.6 °C and the leaky-seat local maximum of 116.4 °C at the pack (`fix_cpl_Q4_leaky`) | **Yes** |
| 5 | 4.3 A3, Expected | "The other part temperatures wait for the coupled CFD report" (no number) | A table by thermocouple position at Low / Medium / High over a 230 °C pan and Medium over a 260 °C pan (inlet air, exhaust, pack inlet, cap, glass inside and outside, flange, dish, basket drum, rim, hub and nut), with the leaky-seat case and the glass-outside sensitivity, all from `fix_final.md` / `fix_final.json`. As the register asked, the coupled glass is also put beside the PC-dome note of section 1 (59.5 / 86.6 °C at Medium, 91.6 °C hottest at Low, 104.2 °C over a 260 °C pan) and in the hub row of 3.11 D | **Yes**: values added |
| 6 | 5.4 Spend, introduction | Totals of the final cost reconcile ($707.39 / $1,454.17 / $3,452.42 / $5,613.98; splits $350 / $325 / $32, $766 / $688 / $0, $2,559 / $107 / $786, $3,675 / $1,120 / $818; optional $747) | Identical in `BOM_and_cost.md` 3.4 (`proto_totals`), `bom_prototype.csv` and `cost_canonical.json`; the authority is now cited as lead 12.7 item 1; optional rows split $100 / $145 / $502 | No |
| 7 | 5.4 Spend, "Eight weeks in all" | About $6,100 to 6,900; $7,300 to 8,300 with 20 % contingency | Recomputed: $5,613.98 + $20 (RB-25 only) to $347 (RB-25, RA-27, RB-23, RA-45 and RB-33) of optional rows + $150 to 300 + $100 to 250 + $200 to 400 = $6,084 to $6,911; × 1.2 = $7,301 to $8,293 | No (the arithmetic is now shown) |
| 8 | Appendix A, Spend | $4,623 to $5,613.98 | $5,613.98 (lead 12.7 item 1) | No |

The four prose mentions of the marker (Start here, "Two kinds of number are not final"; 5.2, "The coupled CFD report replaces the values marked ..."; Appendix A, "Numbers"; the final-pass revision note) were rewritten to say that the values are in and the review has not reported. The final-pass revision note also named the model marker by its bracketed name; it now says "the model markers" so that no `[pending` string remains.

**Other simulation values brought to the released report** (no marker sat on them; `DONE_cfd.txt` says every temperature, humidity and pressure inside the lid is taken from the report). How to read this table: where the value is, what it was (25 °C comparison run or exterior study), and the coupled value now quoted; the comparison value stays beside it, labelled, where it helps.

| Where | Was | Now [CFD fix, coupled] |
|---|---|---|
| A2 Why | Low dome dew point 63.0 °C | 62.1 °C, about 3 K under the 65 °C limit (lead 12.5 item 2); glass margin 19.5 K at Medium |
| A2 Expected | Least suction 7.2 Pa (model) | 23.8 / 13.9 Pa mean, 12.7 / 7.2 Pa least at Medium / Low; flushing 1.80 L/s, effective air change 2.7 s (3.5 s at Low) beside the 6.5 s fog estimate of lead 12.3 item 2 |
| A4 Pass | Glass 11.2 K above the dew point | 19.5 K at Medium, 22.2 K at Low |
| A6 Expected | 0.021, r 118 (comparison run) | 0.021 and r 118 at Medium, 0.018 and r 119 at Low |
| A7 Expected | Inlet air 37 / 41 / 32.5 °C (exterior study) | Kept as the design basis (lead 12.1 item 3); coupled 36.5 / 41.7 / 31.8 °C, up to about 46 °C locally |
| A1 Expected | 85.1 and 97.9 Pa (comparison run) | 88.6 Pa to the chimney foot and 102.1 Pa to the top of the carbon |
| F1 Expected; 3.3 | Cone 13.0, pack 43.8, carbon 12.9 Pa | 13.4, 45.8, 13.4 Pa |
| Section 1 (PC dome); 3.11 D hub | Glass 52 / 82.5 °C (comparison run) | 59.5 / 86.6 °C at Medium (65.0 / 91.6 °C at Low) |
| S1, A9, U1, 3.11 D neck and head | Air round the head 47 / 54 / 40 °C (exterior study) | 46 / 55 / 39 °C; at Low about 55.5 °C in the still recess under the head (S1 Why; risk 3) |
| 5.5 watch list | (not listed) | A leaky rim seat: jet to r 113, fume at the glass 0.052, pack inlet 116 °C locally |

**Rulings brought in by this pass.** Lead 12.7: the spend cites 12.7 item 1; item 5 applied (the cartridge magnet is the 2 × 1 × 2 mm block of RA-62; the bright ring and the film UF are r 25 to 35 mm; `tstat.stl` is the largest envelope, the part 15 to 20 × 5 to 7.3 × 2.5 to 3.8 mm; the Rev A seam insert has three 1.2 mm struts and one 2.5 mm service strut). Lead 12.6 item 8: the plate up to 108 °C at the 8 W limit (A3), the collector-floor fallback with a second hollow strut, 13.38 cm² (S3). Lead 12.6 item 13: the hem's soft snap and 0.32 mm interference; the ramp, detent and spring travel as tooling-phase detail. Lead 12.5 item 2: Low dew point 62.1 °C. Lead 12.6 items 7 and 9 were already in their final wording.

**Test IDs.** Spec 9.3, read again at close: F0 to F3, A1 to A14, S1 to S7, E1, E2, U1, G1; no ID beyond A13, A14, S6 and S7 was added. Every one has its method in the plan (4.0 now says where each is); T16, T17, T18 and T7 stay plan-only checks.

**For other owners (not edited here):** `docs/electronics.md` still gives the magnets as 2.0 × 1.0 × 1.5 mm and the bright ring as r 25-37; the RA-58 note of `docs/bom_prototype.csv` and `docs/BOM_and_cost.md` 4.1 still say r 25 to 37 (lead 12.7 item 5 settles r 25 to 35).
