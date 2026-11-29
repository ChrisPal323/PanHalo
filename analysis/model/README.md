# PanHalo V2 - 1-D engineering model

A tested Python model for sizing the fan, filter cartridge and battery of the PanHalo V2
"coaxial air-wash puck", and for generating the design-review charts.

**Status.** Concept-phase model, independently reviewed on 23 November 2026 (section 13). It has
not been compared with a measurement or with a converged CFD run (the CFD cases were still running
at review time). Fan data are recalled catalog ratings (research/K04), corrected to web-checked
datasheet values where research/P01 found them, plus one design target; filter-media data are
representative values, because no filter research file exists yet. Every such input is listed in
section 8. The physics is checked by 68 unit tests against hand calculations, a published example,
analytic limits and independent correlations (section 10). Formulas and constants were written from
standard references without web access; the source of each is named in section 5.

**Update 23 November 2026, evening: airflow fix (current baseline).** After the final-geometry CFD failed
(100 % short-circuit inside, 91 % of the exhaust drawn back outside), docs/V2_lead_decisions.md sections 10
and 12 changed the geometry: a 2.0 mm air-wash nozzle, a stepped basket that takes the fumes in through a
perforated cone under a solid flange, a 138 mm pleat field without the down-gap, a drum with a 30-degree
exhaust seam, and warm make-up air. CAD V4 has built it. **The section "V2 fix" directly below is now the
model of the product** (`data/v2_fix.json`, configuration `fix_10_12`, the default of `v2_final.load_v2()`);
the D3 configuration of the section "V2 final" stays selectable as `load_v2(variant='d3_radial_band')` and
its results stay as the record (`results/v2_final.md`, `results/v2_final.json`, `results/page_data_D3.json`).

**Update 23 November 2026, morning: V2 final (now the D3 record).** The design is now final: docs/V2_lead_decisions.md section 8
(geometry) and section 9 (rulings of 08:10, which override section 8 where they differ; section 9.2
replaces the radial pleat cylinder by a flat mini-pleat disc in up-flow and removes the check-skirt
from the baseline). The section "V2 final" below was the model of the product until the airflow fix
(the D3 configuration); its data file (`data/v2_final.json`), tests (`tests/test_v2_final.py`) and
results (`results/v2_final.md`, `results/v2_final.json`, the page export now kept as
`results/page_data_D3.json`, the charts now in `figs/D3/`) stay as the record. Sections 1 to 13 further down describe the older provisional geometry
("brief default" and "Variant B") and are kept for the record; their element models are reused by
the V2 final code.

**Key finding after the airflow fix (read first; generated numbers in V2F.4 and `results/v2_fix.md`).** On the fixed geometry Medium at 4.0 L/s needs 125 Pa (D3: 113 Pa): the 2 mm air-wash nozzle doubles the dome suction (23.7 Pa mean) and the narrower 30-degree seam and the eye net of the hub cup add about 4.5 Pa, while the cartridge path without the down-gap is about 3 Pa lower. The custom wheel then runs 4741 rpm, 2.77 W and **46.9 dBA at 1 m (band 42.7-51.1)**; at the bottom of the tuning range, 3.6 L/s, 45.4 dBA. **Medium does not meet 45 dBA on the central estimate anywhere in 3.6-4.0 L/s; it does only within the stated +/-4 dB uncertainty.** The central estimate reaches 45 dBA at 3.49 L/s, where the exhaust would pass the 75 C limit (R11). The lid breathes air warmed by the pan wall (36.7 C at Medium, exterior fix CFD) and takes its heat pickup from the coupled fix CFD: exhaust 72 C at Medium, 80 C at Low (5 K under the 85 C step-up). Continuous runtime at Medium 2.68 h (3.26 h at 3.6 L/s) on one 3.0 Ah 18650, 80 % window. The model reproduces the interior fix CFD's room-to-carbon losses within 2 % after two calibrated coefficients.

**Key finding of the D3 configuration (record; revised by the independent review of 23 Nov, section V2.12).** The dome suction
holds (about 13 Pa at Medium; the final-geometry CFD gives 11 Pa) and every gap leaks inward. The fan budget
is tighter than first reported: with the down-gap taken clear of the flame-trap sleeve, Medium at 4.0 L/s
needs 113 Pa and 46.1 dBA (spec D3: 99 Pa / 45 dBA); the D3 prototype set-point of 3.65 L/s needs 101 Pa
and 44.8 dBA. The air-wash does not work as drawn: the final-geometry CFD
(`analysis/cfd/final/final_results.json`) sends 100 % of the fresh air from the slot exit straight into the
basket band at Low, Medium and High. The fan then breathes cool gas while the dome air averages about
156 C, the glass 103 C (118 C peak) and the dome-air dew point 96 C, as bad as a plain lid; a 10 mm
separator lip, a shorter band and a leaky seat help only partly. The same CFD finds 73 % of the exhaust
drawn straight back into the fresh-air gap in still air. This model's humidity and exhaust numbers are
therefore given twice: **design intent** (air-wash flushing the dome, no recirculation; the basis of all
budgets) and **as drawn** (final-geometry CFD). The short-circuit and the outlet-to-inlet recirculation have
to be fixed before the "steam cannot build up" claim can be made to the founder.

## V2 fix: the 1-D system model on the fixed geometry (baseline since 23 Nov, evening)

### V2F.1 Run it

```bash
cd /home/user/panhalo/analysis/model
python3 v2_final.py                 # one-screen summary: calibration, Low / Medium / High with the custom wheel
python3 v2_final_report.py          # results/v2_fix.json, results/page_data.json, results/v2_fix.md and the block in V2F.4
python3 make_figures.py fig13 fig14 fig15 fig16 fig17 fig18 fig19 fig20    # charts of the fixed geometry
python3 -m pytest -q tests/test_v2_final.py tests/test_v2_fix.py
```

```python
import v2_final as v
p   = v.load_v2()                                  # fixed geometry (data/v2_fix.json)
p3  = v.load_v2(variant="d3_radial_band")          # the D3 configuration, for the record
s   = v.SystemV2Final(p)                           # cooking state: 230 C pan, 0.3 g/s, warm make-up air, clean
bd  = s.breakdown(4e-3)                            # Medium: 16 elements, make-up split, gas state, velocities
r   = v.duty_point(v.fan("custom_bc80_v2"), s, 4.0, p)
cap = v.speed_cap(v.fan("custom_bc80_v2"), p, 3.6)  # spec rule: 90 % of the set-point at media x2
```

### V2F.2 What changed in the model

* **Geometry** (lead 10.2, 12.1, 12.2; CAD V4 as built, `cad/out_v4/checks.txt`): every area of the path is the
  CAD's (shadow gap 18.93 cm2, skirt path 17.90, deck channel 17.15, hub annulus 13.17 net, slot 6.50 / 6.34 /
  4.10 mm at r 42 / 58 / 74, nozzle 9.25 cm2 net of 12 ribs, cone 12.67 cm2 open in its 25.1 cm2 holed band,
  mesh face 28.68, ring plenum 14.61, chimney mouth 15.03, honeycomb 34.21, eye 13.19 net of the hub cup,
  seam 13.48 net). The model recomputes them from the dimensions and the tests compare them with the CAD.
* **Make-up path**: shadow gap (K 0.5) -> under the drum skirt and over the R3 hub step (K 0.3, estimate) ->
  deck channel (friction) -> turn into the annulus (K 0.5) + annulus friction -> turn under the sleeve end
  (K 0.7) + slot friction + posts (K 0.3) -> nozzle contraction (0.05), ribs (0.05) and exit (1.0) + friction
  in the contraction. The air is at the make-up temperature (density and viscosity), not 25 C.
* **Fume path**: perforated cone (Idelchik thick-edged plate at the holed band's own open fraction 0.504) ->
  2 x 40-mesh sleeve (over the holed band) -> dirty plenum (K 0.5 on the flange-ring entry + radial friction
  over the flange and the dish, uniform pack flux) -> media (Darcy on the net area) -> pleat channels
  (lubrication factor 1.082 + channel contraction) -> clean plenum and chimney mouth (fitted K + wedge friction
  under the as-built cap) -> honeycomb -> guard -> eye net of the hub cup -> collector + 30-degree seam
  (K 1.2 on the net seam area + passage friction). No down-gap or U-turn.
* **Net media** (lead 12.2 item 10 gives 0.108 m2 before potting): net = 0.1082 x (1 - potting band 4.3 % -
  comb teeth 1.2 %) = 0.1023 m2, replacing the flat 90 % of D3 (`flat_pack_fix`; range 0.093-0.107 m2).
* **Make-up air temperature** (lead 12.1 item 3): rise over the room = c Q^d fitted to the exterior fix CFD
  (41.0 / 36.7 / 32.5 C at 3 / 4 / 6 L/s; `makeup_T_fit`, `makeup_T_at`); scaled with the pan wall for other pans.
* **Heat pickup** (`heat_fit_fix`): the coupled fix CFD runs `fix_cpl_Q3` / `fix_cpl_Q4` (winner geometry, warm
  make-up air) when present and closed, otherwise the interior runs at 25 C; other make-up temperatures and pans
  through ((T_floor - T_makeup) / 205)^1.40, the drive exponent of the reviewed older-geometry 180 / 230 / 260 C
  runs. The interior 25 C runs are reproduced within 1.5 % of heat that way.
* **Calibration** (`makeup_calibration_fix`, `fume_calibration_fix`, `fix_cfd_replica`): the model's rules applied
  to the CFD's own geometry at the CFD's own conditions. C multiplies the make-up losses the CFD resolves
  (C = 1.333 from the winner at Medium; 1.26-1.37 across all ten fix cases, nozzles 1.5 / 2.0 / 3.0 mm, Low and
  Medium, 25 C and warm air); the CFD's lumped entry loss is its own assumption and is not calibrated. K of the
  turn up into the chimney mouth (1.73; a local reading gives 1.84) closes the dome-to-carbon-top loss. With
  both, every other fix case is reproduced within 1.7 % from the room to the top of the carbon (narrow r 40
  cone: -4.2 %; coupled runs: 0.0 and -0.3 %).
* **Speed caps** (`speed_cap`, `media_mult_at_cap`): recomputed with the spec rule (90 % of the set-point at
  media x2) instead of the D3 values; `flow_at_noise` finds the flow at a noise level.
* Unchanged: fan curves and the noise rules (fan law, band = methods + the target wheel's +/-4 dB, no
  installation credit), the power chain and battery (one 3.0 Ah 18650, 80 % window; the spec's 70 % reported
  alongside), the psychrometrics, the V1 diagnosis.

### V2F.3 What is estimated, assumed or extrapolated (fixed geometry)

* Nothing is measured. The custom wheel is a target curve; the media are representative values.
* Assumed (with their effect at Medium in `results/v2_fix.md`, sensitivities): the skirt-path K (sharp corners
  add about 4 Pa), the mesh flow area (the whole sleeve instead of the holed band saves about 2 Pa), the potting
  band and comb blanking (net media range: +5 / -2 Pa), the dirty-plenum K, the seam's K, the rim seepage.
* Heat above 4 L/s is extrapolated; the band on the exhaust is dry (no steam) to +10 % heat (estimate).
* The dome-mean dew point and flushing are the CFD's (axisymmetric, steady RANS, passive vapour).
* Not modelled: the ribs' wakes and the cone's discrete rows (the 1-D model adds their loss), draughts, food,
  gas flames (not validated, lead 12.1 item 4), transients.

### V2F.4 Results (generated by `v2_final_report.py`; do not edit by hand)

<!-- V2FIX:BEGIN -->

Generated by `analysis/model/v2_final_report.py` (2026-11-23T16:44:30) from `v2_final.py` with `data/v2_fix.json`: the geometry of docs/V2_lead_decisions.md sections 10 and 12 as built in CAD V4. Calibrated against the interior airflow-fix CFD (analysis/cfd/fix, winner fix_int_step50w) and breathing the make-up air of the exterior fix CFD. **Every number is an estimate from the 1-D model; nothing is measured.** The D3 results stay in `results/v2_final.md` and `results/page_data_D3.json`.

## In plain words

* **What changed against D3, and why.** Against D3 the lid now has (lead decisions 10 and 12, CAD V4 as built): a 2.0 mm air-wash nozzle at r 76 (12 ribs, 9.25 cm2); a stepped basket that takes the fumes in through a perforated cone (r 50 to 41, 717 holes, 12.67 cm2 open) lined with the mesh sleeve, instead of the radial band, the 2.9 mm down-gap and the U-turn; a 138 mm pleat field; a drum with a 30-degree exhaust seam (13.48 cm2); an eye net of the hub cup (13.19 cm2). It also breathes air the pan wall has warmed to 41 / 37 / 32 C at Low / Medium / High (exterior fix CFD), not 25 C. At Medium 4.0 L/s the fan now needs 125 Pa instead of 113 Pa (+13 Pa): the nozzle raises the dome suction from 12.9 to 23.7 Pa (+10.9 Pa, as lead 10.2 item 4 expected), the narrower seam and the eye add 4.5 Pa, and the cartridge path is 2.7 Pa lower (no down-gap or U-turn, more media, a fitted chimney-mouth loss). Fan speed +164 rpm, electrical +0.26 W, noise +0.8 dB (46.9 dBA), continuous runtime 9 % shorter (2.68 h instead of 2.94 h on an 80 % window). The heat picked up by the air now comes from the fix CFD and is lower than the older basis, so the exhaust is 72 C instead of 73 C at Medium despite the warmer inlet air.
* **Does Medium still meet 45 dBA at 1 m?** Medium does not meet 45 dBA at 1 m on the central estimate anywhere in its 3.6-4.0 L/s tuning range: 46.9 dBA at 4.0 L/s and 45.4 dBA at 3.6 L/s (bare fan, no installation credit; band 42.7-51.1 dBA at 4.0 and 41.4-49.5 dBA at 3.6 L/s, about +/-4 dB). It meets 45 dBA only within the stated uncertainty: the band's low edge is about 42 dBA, so a measured 45 dBA is possible, but the central estimate misses by 0.4 dB at 3.6 L/s and 1.9 dB at 4.0 L/s. The central estimate reaches 45.0 dBA at 3.49 L/s, below the range; there the exhaust would be 75.6 C, over the R11 limit of 75 C (reached at 3.56 L/s). D3 reached 45.0 dBA at 3.69 L/s. Under lead 11.5 the exhaust limit wins, so the noise estimate is stated as it is: Medium about 45.4 dBA at 3.6 L/s; only a measurement (A5) can settle it.
* **Where to set Medium (lead 9.3, 11.5).** Across the tuning range (lead 9.3): 3.6 L/s needs 110 Pa, 4435 rpm, 2.25 W, 45.4 dBA, exhaust 74.7 C, runtime 3.26 h (2.86 h on the spec's 70 % window); 3.65 L/s (the D3 prototype start) 112 Pa, 45.6 dBA, 74.3 C, 3.18 h; 4.0 L/s 125 Pa, 46.9 dBA, 71.9 C, 2.68 h. Lower flow is quieter and runs longer but hotter and with less dome suction (19.6 Pa mean at 3.6 against 23.7 Pa at 4.0 L/s) and flushing (fix CFD, interpolated: 1.60 against 1.80 L/s, dome dew point 59.9 against 57.9 C). Speed caps by the spec rule (90 % of the set-point at media x2): 4773 rpm for 3.6 L/s (reached at media x1.53; at filter due 3.24 L/s and 47.0 dBA), 5053 rpm for 4.0 L/s (x1.49; 3.60 L/s, 48.3 dBA); R6 asks 48 dBA or less.
* **Where the air under the lid comes from.** At Medium the lid draws 4.0 L/s of room air: 3.76 L/s (94 %) through the shadow gap under the drum, down the hub and out of the 2 mm nozzle along the glass at 4.2 m/s; 0.24 L/s (6 %) seeps in at the rim seal (estimate). The food adds 0.25 L/s of steam. The air reaches the hub at 36.7 C, not 25 C: the pan's outer wall warms the air that climbs the glass to the gap (exterior fix CFD; none of it is exhaust, 0.0 % drawn back with the 30-degree seam). Inside, the interior fix CFD sends 0.5 % of the fresh air straight into the basket (the failed final geometry: 100 %); the jet stays on the glass to r 118 and flushes the dome at about 1.80 L/s (1.70 L/s on a finer mesh, estimate).
* **Does the dome stay under suction.** Dome under-pressure (volume mean) 14.1 / 23.7 / 49.5 Pa at Low / Medium / High (Medium 19.5-24.2 Pa from C = 1.0 to the largest fix-CFD C; 26.7 Pa with a fully sealed rim). The least suction anywhere on glass or rim is about 53 % of the mean in the fix CFD: about 7.3 / 12.6 / 26.3 Pa, against 0.14 Pa of buoyancy and 0.6 Pa for a 1 m/s draught: every gap leaks inward. Lead 10.5 asks for 5 Pa or more at Low everywhere: met (estimate 7.3 Pa; the fix CFD gives 7.2 Pa with the warm make-up air).
* **Does steam build up.** The exhaust carries all the steam: at 0.3 g/s its dew point is 52 / 47 / 41 C at Low / Medium / High and its relative humidity 29 / 32 / 35 %, so nothing condenses in the cartridge or fan. The dome is not well mixed: the fix CFD (coupled runs with the warm make-up air) gives a dome-mean dew point of 57.9 C at Medium (58.3 C for the narrow cone on a finer mesh, 25 C air) and 63.0 C at Low, against the 60 C of lead 12.2 item 5 (set at Medium), with the glass 19.5 K above the dew point of the air next to it; the effective air change is 2.7 s at Medium, not the nominal 1.2 s. A plain closed lid reaches 86-97 C: steam condenses on the lid and drips back.
* **How hot the exhaust gets.** With the warm make-up air and the fix CFD's heat pickup: 80 / 72 / 63 C at Low / Medium / High over a 230 C pan with 0.3 g/s of steam (Medium band 69-75 C: dry to +10 % heat); 74.7 C at Medium 3.6 L/s. Low is 5 K under the 85 C step-up; a 260 C searing pan gives 89 C at Low and 80 C at Medium (estimate). Gas: about 91 C at Medium (LOW confidence, not validated, lead 12.1 item 4). Make-up air 41.0 / 36.7 / 32.5 C. D3 gave 78 / 73 / 66 C with 25 C make-up air and the older heat basis. The coupled fix CFD with the warm make-up air gives 68.3 C (dry gas) at Medium; this model's dry value is 68.7 C.
* **Fan.** Custom 80 mm wheel (target curve): 3976 / 4741 / 6277 rpm, 1.60 / 2.77 / 6.58 W, 43.1 / 46.9 / 53.0 dBA bare at 1 m at Low / Medium / High (Medium band 42.7-51.1, no installation credit). Fan static pressure 89 / 125 / 216 Pa. At 3.6 L/s: 4435 rpm, 2.25 W, 45.4 dBA. Filter due (media x2), flow held: 4585 / 5363 / 6904 rpm, 46.2 / 49.6 / 55.0 dBA, High at 8.61 W (8 W derating limit).
* **Cartridge.** Flat mini-pleat pack, field 138 mm: 0.1082 m2 of media before potting (CAD V4), 0.1023 m2 net after the potting band (4.3 %) and the comb teeth (1.2 %), range 0.093-0.107 m2. At Medium the media and pleat channels take 52.7 Pa (42 % of the fan pressure), the cone holes 8.0 Pa and the mesh sleeve 8.8 Pa (mesh over the holed band, 25.1 cm2; over the whole sleeve the pair would be 15.1 Pa), the dirty plenum 0.4 Pa, the clean plenum and chimney mouth 6.0 Pa, the carbon 14.6 Pa. Media face velocity 5.0 cm/s on the hot gas (3.9 cm/s on the room-air basis); carbon single pass at Medium 48 %.
* **Battery.** One 3.0 Ah 18650: 4.51 / 2.68 / 1.14 h continuous at Low / Medium / High on an 80 % window (3.94 / 2.34 / 1.00 h on the spec's 70 % user-visible window); 18 / 11 / 5 cooks of 15 min; 9.1 typical mixed cooks of 17 min (8.0 on the spec window, 6.4 with an aged cell). Medium at 3.6 L/s: 3.26 h (2.86 h). D3: 4.92 / 2.94 / 1.28 h.
* **How the model was tied to the fix CFD.** Calibrated against the interior fix CFD (winner fix_int_step50w, Medium, 25 C make-up air): C = 1.333 on the make-up losses it resolves (one value fits every fix case within 1.26-1.37: 1.5, 2.0 and 3.0 mm nozzles, Low and Medium, four basket layouts, 25 C and warm make-up air) and K = 1.73 on the turn up into the chimney mouth (a local reading of the CFD gives 1.84). With them the model reproduces the CFD's room-to-carbon-top loss within 1.7 % on every other case except the narrow r 40 cone (-4.2 %); coupled runs with the warm make-up air: fix_cpl_Q4 -0.0 %; fix_cpl_Q3 -0.3 %. Heat pickup: the coupled fix CFD with the warm make-up air (fix_cpl_Q3, fix_cpl_Q4); its in-lid heat is reproduced exactly, its dry exhaust within 0.6 K: 76.6 C at 3 L/s (CFD 76.0 C); 68.7 C at 4 L/s (CFD 68.3 C) (the CFD lets the 0.1 L/s rim seepage in at 25 C, this model takes all inflow at the make-up temperature, so it is slightly warm). The interior runs with 25 C air are reproduced through the drive exponent 1.40: fix_int_step50w 59.8 C against 59.4 C (heat +0.9 %); fix_int_step50_Q3 64.9 C against 65.4 C (heat -1.5 %).
* **Why V1 struggled.** V1: the air path was the problem. With the rim sealed, 16 small holes and a flat 57 cm2 stack let the V1 blower deliver about 2.4 L/s (1.8 L/s with a denser pad) at 80 % of its shut-off pressure and 28 % of its free-air flow, in its stall region. 3 L/s through that path needs 137-210 Pa, more than the blower's 121 Pa shut-off. The same blower moves 3.7 L/s through the fixed V2 path on the bench (out of stall) and 2.3 L/s with hot gas: too weak for V2 in use.
* **Record.** Record (superseded by the fix): the final-geometry CFD with the radial band sent 100 % of the fresh air from the slot exit straight into the band at Medium; the dome air averaged 156 C, the glass 103 C and the dome dew point 90 C (effective air change 28 s). Its exterior run drew 91 % of the exhaust back into the inlet. Lead decisions 10 and 12 fixed both; see fix_cfd.

## Medium and 45 dBA, the short answer

| Medium set-point | Noise at 1 m, central | Band (about +/-4 dB) | 45 dBA, central | 45 dBA inside the band | Exhaust | Runtime, 80 % / 70 % window |
|---|---|---|---|---|---|---|
| 3.60 L/s | 45.4 dBA | 41.4-49.5 | **not met** | yes | 74.7 C | 3.26 / 2.86 h |
| 3.65 L/s | 45.6 dBA | 41.6-49.7 | **not met** | yes | 74.3 C | 3.18 / 2.78 h |
| 3.70 L/s | 45.8 dBA | 41.8-49.9 | **not met** | yes | 74.0 C | 3.10 / 2.71 h |
| 3.75 L/s | 46.0 dBA | 41.9-50.1 | **not met** | yes | 73.6 C | 3.02 / 2.65 h |
| 3.80 L/s | 46.2 dBA | 42.1-50.3 | **not met** | yes | 73.3 C | 2.95 / 2.58 h |
| 3.85 L/s | 46.4 dBA | 42.2-50.5 | **not met** | yes | 72.9 C | 2.88 / 2.52 h |
| 3.90 L/s | 46.5 dBA | 42.4-50.7 | **not met** | yes | 72.6 C | 2.81 / 2.46 h |
| 3.95 L/s | 46.7 dBA | 42.5-50.9 | **not met** | yes | 72.3 C | 2.74 / 2.40 h |
| 4.00 L/s | 46.9 dBA | 42.7-51.1 | **not met** | yes | 71.9 C | 2.68 / 2.34 h |

Central estimate equals 45.0 dBA at **3.49 L/s** (outside the 3.6-4.0 L/s range; exhaust 75.6 C there, R11 limit 75 C reached at 3.56 L/s). The upper band edge stays above 45 dBA down to 2.28 L/s. D3 reached 45.0 dBA at 3.69 L/s.

## Low / Medium / High (custom 80 mm wheel, clean cartridge, 230 C pan, 0.3 g/s steam)

| | Low | Medium | High |
|---|---|---|---|
| Room air drawn in (L/s) | 3.0 | 4.0 | 6.0 |
| Make-up air at the hub (C), exterior fix CFD | 41.0 | 36.7 | 32.5 |
| Hot volume flow at the fan (L/s) | 4.03 | 5.10 | 7.21 |
| Fan static pressure, clean / media x2 (Pa) | 89 / 128 | 125 / 174 | 216 / 283 |
| Fan speed, clean / media x2 flow held (rpm) | 3976 / 4585 | 4741 / 5363 | 6277 / 6904 |
| Noise at 1 m, bare fan, central (band) (dBA) | 43.1 (38.5-47.6) | 46.9 (42.7-51.1) | 53.0 (47.5-58.4) |
| Noise, media x2 flow held (dBA) | 46.2 | 49.6 | 55.0 |
| Fan electrical, clean (band) (W) | 1.60 (1.38-2.10) | 2.77 (2.38-3.65) | 6.58 (5.65-8.74) |
| Fan electrical, media x2 flow held (W) | 2.26 | 3.80 | 8.61 (over 8 W) |
| From the cell / cell current | 1.91 W / 0.53 A | 3.21 W / 0.89 A | 7.44 W / 2.07 A |
| Continuous runtime, 80 % / spec 70 % window (h) | 4.51 / 3.94 | 2.68 / 2.34 | 1.14 / 1.00 |
| Runtime, media x2, 80 % (h) | 3.25 | 1.96 | 0.87 |
| 15-minute cooks per charge (80 %) | 18.0 | 10.7 | 4.6 |
| Exhaust temperature, central (band) (C) | 79.7 (76.6-82.8) | 71.9 (68.7-74.8) | 62.5 (59.6-66.4) |
| Heat into the air (W) | 127 | 153 | 195 |
| Dome under-pressure, mean (band) (Pa) | 14.1 (11.5-14.4) | 23.7 (19.5-24.2) | 49.5 (41.1-50.5) |
| Least suction on glass or rim (Pa, CFD ratio) | 7.3 | 12.6 | 26.3 |
| Air-wash jet at the nozzle (m/s) | 3.26 | 4.23 | 6.10 |
| Exhaust dew point / RH at 0.3 g/s | 52 C / 29 % | 47 C / 32 % | 41 C / 35 % |
| Dome-mean dew point, fix CFD (C) | 63.0 | 57.9 | - |
| Carbon single pass, initial (%) | 58 | 48 | 36 |
| D3: pressure / rpm / W / dBA | 81 / 3826 / 1.45 / 42.2 | 113 / 4578 / 2.50 / 46.1 | 189 / 6051 / 5.85 / 52.2 |
| D3: runtime 80 % (h) / exhaust (C) | 4.92 / 78 | 2.94 / 73 | 1.28 / 66 |

Medium filter due: speed cap 5053 rpm by the spec rule (90 % of 4.0 L/s at media x2), reached at media x1.49; at filter due Medium then gives 3.60 L/s at 48.3 dBA and 3.12 W. Typical mixed cook (10 min Medium + 2 min High + 5 min Low run-on): 0.951 Wh, 9.1 cooks per charge (80 %), 8.0 on the spec's 70 % window, 6.4 with an aged cell on that window.

## Medium tuning range 3.6-4.0 L/s

| Set-point L/s | Pa | rpm | Fan W (band) | dBA (band) | Exhaust C (band) | Dome Pa mean / least | Runtime h 80 % / 70 % | Typical cooks 80 % / 70 % | Cap rpm | At filter due: L/s, dBA, W | Dome dew point C (CFD) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3.60 | 110 | 4435 | 2.25 (1.94-2.96) | 45.4 (41.4-49.5) | 74.7 (71.4-77.6) | 19.6 / 10.4 | 3.26 / 2.86 | 10.1 / 8.9 | 4773 | 3.24, 47.0, 2.58 | 59.9 |
| 3.65 | 112 | 4473 | 2.31 (1.99-3.05) | 45.6 (41.6-49.7) | 74.3 (71.0-77.3) | 20.1 / 10.7 | 3.18 / 2.78 | 10.0 / 8.7 | 4808 | 3.29, 47.2, 2.65 | 59.7 |
| 3.70 | 114 | 4512 | 2.37 (2.05-3.13) | 45.8 (41.8-49.9) | 74.0 (70.7-76.9) | 20.6 / 11.0 | 3.10 / 2.71 | 9.9 / 8.6 | 4843 | 3.33, 47.3, 2.71 | 59.4 |
| 3.75 | 116 | 4550 | 2.43 (2.10-3.21) | 46.0 (41.9-50.1) | 73.6 (70.3-76.5) | 21.1 / 11.2 | 3.02 / 2.65 | 9.7 / 8.5 | 4878 | 3.38, 47.5, 2.78 | 59.2 |
| 3.80 | 118 | 4588 | 2.50 (2.16-3.30) | 46.2 (42.1-50.3) | 73.3 (70.0-76.2) | 21.6 / 11.5 | 2.95 / 2.58 | 9.6 / 8.4 | 4913 | 3.42, 47.7, 2.84 | 58.9 |
| 3.85 | 120 | 4627 | 2.56 (2.21-3.38) | 46.4 (42.2-50.5) | 72.9 (69.6-75.8) | 22.1 / 11.8 | 2.88 / 2.52 | 9.5 / 8.3 | 4949 | 3.47, 47.8, 2.91 | 58.6 |
| 3.90 | 122 | 4665 | 2.63 (2.27-3.47) | 46.5 (42.4-50.7) | 72.6 (69.3-75.5) | 22.7 / 12.0 | 2.81 / 2.46 | 9.3 / 8.2 | 4984 | 3.51, 48.0, 2.98 | 58.4 |
| 3.95 | 123 | 4703 | 2.70 (2.33-3.56) | 46.7 (42.5-50.9) | 72.3 (69.0-75.1) | 23.2 / 12.3 | 2.74 / 2.40 | 9.2 / 8.1 | 5018 | 3.56, 48.1, 3.05 | 58.1 |
| 4.00 | 125 | 4741 | 2.77 (2.38-3.65) | 46.9 (42.7-51.1) | 71.9 (68.7-74.8) | 23.7 / 12.6 | 2.68 / 2.34 | 9.1 / 8.0 | 5053 | 3.60, 48.3, 3.12 | 57.9 |

## Medium 4.0 L/s pressure budget, element by element

| Element | Pa, clean, cooking | Share | Pa, media x2 | Pa, cold bench | Same rules on the CFD's geometry and 25 C state | Basis |
|---|---|---|---|---|---|---|
| fresh-air shadow gap under the drum (make-up) | 1.21 | 1.0 % | 1.21 | 1.17 | 1.22 | K 0.5 sharp entry on 18.93 cm2 (CAD); not calibrated |
| under the drum skirt and over the hub step (make-up) | 0.81 | 0.6 % | 0.81 | 0.78 | 0.00 | K 0.3 on the narrowest 17.90 cm2 (CAD; R3 rounds); ESTIMATE, range 0.15-1.0 |
| under-deck channel (make-up) | 0.13 | 0.1 % | 0.13 | 0.12 | 0.34 | radial friction, 6.5 mm, r 54-42 (CAD) |
| turn into the hub annulus + annulus (make-up) | 2.81 | 2.2 % | 2.81 | 2.71 | 2.75 | turn K 0.5 (not calibrated) + annulus friction on 13.17 cm2 net of 6 ribs x C 1.33 |
| air-wash slot (turn under the sleeve, posts, friction) (make-up) | 3.74 | 3.0 % | 3.74 | 3.61 | 3.92 | turn under the sleeve end K 0.7 + slot friction r 42-74 (x C), posts K 0.3 on 21.98 cm2 (not calibrated) |
| air-wash nozzle (contraction, ribs, exit) (make-up) | 15.01 | 12.0 % | 15.01 | 14.50 | 14.57 | contraction 0.05 + ribs 0.05 + exit 1.0 on 9.25 cm2 net of 12 ribs, contraction friction; x C 1.33 |
| perforated cone (717 holes) | 8.04 | 6.4 % | 8.04 | 5.92 | 8.31 | Idelchik thick-edged plate at the holed band's open fraction 0.504 (12.67 cm2 open of 25.1 cm2), 0.35 mm sheet |
| flame-trap mesh sleeve | 8.81 | 7.0 % | 8.81 | 6.40 | 4.75 | 2 x 40-mesh (0.18 mm wire), Idelchik screen (low-Re form), over the holed band 25.1 cm2 (mesh face 28.7 cm2) |
| dirty plenum (dish and flange ring) | 0.37 | 0.3 % | 0.37 | 0.27 | 0.44 | K 0.5 on the flange-ring entry (14.6 cm2) + radial friction over the flange and the dish, uniform pack flux |
| pleat media | 48.60 | 38.8 % | 97.19 | 34.12 | 39.08 | F9/E10-low glass, 46 Pa at 5.3 cm/s and 23 C (representative data), Darcy, on 0.1023 m2 net |
| pleat channels | 4.09 | 3.3 % | 4.14 | 2.87 | 3.20 | V-channel lubrication factor 1.082 (clean) + channel contraction at the pack face |
| clean plenum + chimney mouth | 5.98 | 4.8 % | 5.98 | 4.40 | 6.11 | K 1.73 (fitted to the fix CFD) on the chimney-mouth velocity (15.03 cm2) + wedge friction |
| carbon honeycomb | 14.60 | 11.6 % | 14.60 | 10.33 | 12.34 | 200 cpsi, 66 x 22 mm: laminar channels fRe 28.45 + K 1.0 |
| inlet guard | 1.23 | 1.0 % | 1.23 | 0.91 | - | Idelchik plate, 63 % open, dia 73.9 |
| fan eye (net of the hub cup) | 1.10 | 0.9 % | 1.10 | 0.81 | - | K 0.15 on 13.19 cm2 (eye dia 52 net of the hub cup dia 32, lead 12.2 item 10) |
| collector + 30-degree seam | 8.87 | 7.1 % | 8.87 | 6.53 | - | K 1.2 on 13.48 cm2 net of 4 struts + laminar friction in the 6.5 mm passage |
| **Total (fan static pressure)** | **125.4** | 100 % | **174.0** | **95.4** | 97.0 to the top of the carbon (CFD 97.0) | |

Dome under-pressure (sum of the make-up rows) 23.7 Pa. Design state: make-up air 36.7 C, exhaust 71.9 C, hot flow 5.10 L/s.

**Against D3, by element group (Medium 4.0 L/s, clean):**

| Group | Fixed geometry | D3 | Change | Why |
|---|---|---|---|---|
| Make-up path (= dome suction) | 23.72 | 12.86 | +10.86 | 2.0 mm air-wash nozzle (9.25 cm2, about 4.2 m/s) instead of the 3.7 mm slot exit (lead 10.2 item 4), warmer and so lighter make-up air, the skirt path of the drum |
| Into the cartridge: openings, flame trap, plenum turns | 17.22 | 18.57 | -1.35 | perforated cone and mesh instead of the radial band; no 2.9 mm down-gap and U-turn (the frame seals on a ledge) |
| Pleat media + pleat channels | 52.68 | 54.57 | -1.89 | net media 0.102 instead of 0.099 m2 (field 138 instead of 132 mm, computed potting and combs instead of 90 %), a little cooler and so less voluminous gas |
| Clean plenum + turn into the chimney | 5.98 | 5.40 | +0.58 | flared 15.0 cm2 mouth, but K fitted to the fix CFD (1.7) instead of the handbook 1.0 |
| Carbon honeycomb | 14.60 | 14.67 | -0.07 | unchanged part; gas volume |
| Guard + fan eye | 2.33 | 1.65 | +0.68 | eye net of the hub cup (13.2 instead of 21.2 cm2, lead 12.2 item 10) |
| Collector + outlet | 8.87 | 5.08 | +3.79 | 30-degree seam 13.48 cm2 net instead of the 5 mm reveal 17.4 cm2 (lead 12.1 item 1) |
| TOTAL, clean | 125.40 | 112.80 | +12.60 |  |
| TOTAL, media x2 | 174.05 | 163.18 | +10.87 |  |
| Medium fan speed, rpm | 4741 | 4578 | +164 |  |
| Medium fan electrical, W | 2.77 | 2.50 | +0.26 |  |
| Medium noise, dBA | 46.88 | 46.12 | +0.76 |  |
| Medium runtime (80 % window), h | 2.67 | 2.94 | -0.27 |  |
| Medium exhaust, C | 71.94 | 72.99 | -1.05 |  |

## Calibration against the interior fix CFD

The CFD resolves the annulus, the turn under the sleeve end, the slot and the nozzle; it lumps the shadow gap, the deck channel, the turn into the annulus and the posts into one assumed entry loss (K 0.94 on the annulus velocity). This model applies its rules to the CFD's own geometry at the CFD's 25 C make-up air and takes **C = (CFD dome under-pressure - that entry loss) / (rules on the resolved part) = 1.333** from the winner at Medium; C multiplies the resolved part of the as-built path. **K = 1.73** on the turn up into the chimney mouth is then fitted so that the loss from the dome to the top of the carbon equals the CFD's (total pressure).

| CFD case | Variant | Q L/s | Nozzle mm | CFD dome Pa | Entry Pa | Rules, resolved Pa | C |
|---|---|---|---|---|---|---|---|
| fix_int_step50w | step_at_r_50,_wide_cone | 4.0 | 2.0 | 22.80 | 4.60 | 13.65 | 1.333 |
| fix_int_step50_Q3 | step_at_r_50 | 3.0 | 2.0 | 13.17 | 2.54 | 7.77 | 1.369 |
| fix_int_step50 | step_at_r_50 | 4.0 | 2.0 | 22.86 | 4.60 | 13.65 | 1.337 |
| fix_int_base | baseline | 4.0 | 2.0 | 22.15 | 4.60 | 13.65 | 1.285 |
| fix_int_step40 | step_at_r_40 | 4.0 | 2.0 | 22.73 | 4.60 | 13.65 | 1.328 |
| fix_int_step50_fine | step_at_r_50 | 4.0 | 2.0 | 22.83 | 4.60 | 13.65 | 1.335 |
| fix_int_noz15 | nozzle_1.5_mm | 4.0 | 1.5 | 34.15 | 4.60 | 22.49 | 1.314 |
| fix_int_noz3 | nozzle_3.0_mm | 4.0 | 3.0 | 14.08 | 4.60 | 7.50 | 1.264 |
| fix_cpl_Q4 | step_at_r_50,_wide_cone | 4.0 | 2.0 | 23.80 | 4.78 | 14.22 | 1.337 |
| fix_cpl_Q3 | step_at_r_50,_wide_cone | 3.0 | 2.0 | 13.96 | 2.68 | 8.22 | 1.372 |

| CFD case | Room to the top of the carbon: model / CFD (Pa) | Difference | Cone + mesh model / CFD | Dirty plenum + pack model / CFD pack | Honeycomb model / CFD |
|---|---|---|---|---|---|
| fix_int_step50w | 97.0 / 97.0 | +0.0 % | 13.1 / 13.0 | 42.7 / 43.8 | 12.3 / 12.9 |
| fix_int_step50_Q3 | 72.1 / 73.0 | -1.2 % | 13.5 / 13.9 | 33.0 / 33.7 | 9.2 / 9.5 |
| fix_int_step50 | 106.7 / 108.0 | -1.3 % | 22.7 / 23.6 | 42.7 / 44.0 | 12.3 / 12.9 |
| fix_int_base | 97.8 / 96.8 | +1.0 % | 14.0 / 15.0 | 42.4 / 40.9 | 12.4 / 12.9 |
| fix_int_step40 | 121.0 / 126.3 | -4.2 % | 35.5 / 36.5 | 44.2 / 55.6 | 12.4 / 12.8 |
| fix_int_step50_fine | 106.6 / 108.4 | -1.7 % | 22.7 / 24.0 | 42.7 / 44.0 | 12.3 / 12.8 |
| fix_int_noz15 | 110.5 / 109.4 | +1.0 % | 14.2 / 15.1 | 43.0 / 41.4 | 12.5 / 13.1 |
| fix_int_noz3 | 87.8 / 87.1 | +0.8 % | 13.8 / 14.6 | 41.3 / 39.8 | 12.1 / 12.7 |
| fix_cpl_Q4 | 101.1 / 101.1 | -0.0 % | 13.4 / 13.4 | 44.7 / 45.8 | 12.9 / 13.4 |
| fix_cpl_Q3 | 69.8 / 70.0 | -0.3 % | 8.1 / 8.1 | 34.8 / 35.4 | 9.7 / 10.0 |

The CFD's pack and cone figures are static differences between probe regions; the dome-to-carbon total is a total-pressure difference. The narrow r 40 cone (step40) is the one case the uniform-flux plenum of this model does not follow: the CFD feeds its outer pack poorly (its pack loss is 13 Pa higher). The as-built cone (r 50 to 41) is the calibration case.

## Exhaust, make-up air and heat

Heat into the air: coupled fix CFD with the warm make-up air (fix_cpl_Q3, fix_cpl_Q4: analysis/cfd/fix/cases; in-lid heat 127.5 / 152.9 W at 3 / 4 L/s, make-up 41.0 / 36.7 C), flow exponent 0.521 after converting both to 25 C make-up with the drive exponent 1.40 of the reviewed older-geometry pan runs. Make-up air: rise over the room = 53.89 Q^-1.104 K, fitted to the exterior fix CFD (analysis/cfd/fix/exterior_results.json; largest residual 0.004 K). Other make-up temperatures and pans change the heat by ((T_floor - T_makeup) / 205)^1.40 (the drive exponent of the reviewed older-geometry runs at 180 / 230 / 260 C, fitted within 0.03 %). Band: dry (no steam) to +10 % heat with steam (estimate); above 4 L/s the older geometry's flow exponent 0.63 instead of 0.52.

| Case | Flow L/s | Make-up air C | Exhaust C | rpm | Fan W | dBA |
|---|---|---|---|---|---|---|
| Medium 4.0 L/s, media x2, at its 5,053 rpm cap | 3.60 | 38.1 | 74.7 | 5053 | 3.12 | 48.3 |
| Medium set-point 3.65 L/s, clean | 3.65 | 37.9 | 74.3 | 4473 | 2.31 | 45.6 |
| Medium 3.65 L/s, media x2, at its 4,808 rpm cap | 3.29 | 39.5 | 77.2 | 4808 | 2.65 | 47.2 |
| Medium speed held, media x2 (no flow control) | 3.20 | 39.9 | 77.9 | 4741 | 2.52 | 46.9 |
| High, media x2, flow held | 6.00 | 32.5 | 62.5 | 6904 | 8.61 | 55.0 |
| Medium, 260 C pan (make-up air scaled with the pan wall, estimate) | 4.00 | 39.8 | 80.4 | 4870 | 2.92 | 47.5 |
| Low, 260 C pan | 3.00 | 45.3 | 89.4 | 4101 | 1.70 | 43.7 |
| Medium, gas hob (45 C make-up, heat x1.3; LOW confidence, not validated) | 4.00 | 45.0 | 91.1 | 5034 | 3.12 | 48.2 |
| High, gas hob, media x2 (LOW confidence) | 6.00 | 45.0 | 83.4 | 7372 | 9.84 | 56.5 |
| Medium, 25 C make-up air (as the interior fix CFD) | 4.00 | 25.0 | 64.0 | 4613 | 2.61 | 46.3 |
| Medium, sealed rim | 4.00 | 36.7 | 71.9 | 4781 | 2.83 | 47.1 |

Check against the interior runs with 25 C make-up air (no steam): fix_int_step50w 59.75 C model against 59.41 C CFD (heat 166.0 against 164.6 W); fix_int_step50_Q3 64.89 C model against 65.45 C CFD (heat 142.9 against 145.1 W).

Coupled runs with the warm make-up air (analysis/cfd/fix/cases/fix_cpl_*; the heat basis, reproduced): fix_cpl_Q3: make-up 41.0 C, CFD exhaust 76.0 C (heat 127.5 W), this model dry 76.6 C (heat 127.5 W); fix_cpl_Q4: make-up 36.7 C, CFD exhaust 68.3 C (heat 152.9 W), this model dry 68.7 C (heat 152.9 W).

## Sensitivities at Medium (one input changed at a time)

| Change | Flow L/s | System Pa | Dome Pa | Cone + mesh Pa | Pack Pa | rpm | Fan W | dBA (band) | Exhaust C | Runtime h |
|---|---|---|---|---|---|---|---|---|---|---|
| as built (central) | 4.00 | 125.4 | 23.7 | 16.8 | 52.7 | 4741 | 2.77 | 46.9 (42.7-51.1) | 71.9 | 2.68 |
| make-up calibration C = 1.0 (handbook rules exactly) | 4.00 | 121.2 | 19.5 | 16.8 | 52.7 | 4685 | 2.68 | 46.6 (42.4-50.8) | 71.9 | 2.76 |
| make-up calibration C = 1.37 (largest of the fix CFD cases) | 4.00 | 125.9 | 24.2 | 16.8 | 52.7 | 4748 | 2.78 | 46.9 (42.7-51.1) | 71.9 | 2.67 |
| entry path with sharp corners (skirt K 1.0, turn into the annulus K 1.0) | 4.00 | 129.2 | 27.5 | 16.8 | 52.7 | 4792 | 2.85 | 47.1 (42.8-51.4) | 71.9 | 2.60 |
| mesh flow over the whole mesh face (28.7 cm2 instead of the holed band 25.1 cm2) | 4.00 | 123.6 | 23.7 | 15.1 | 52.7 | 4718 | 2.73 | 46.8 (42.6-51.0) | 71.9 | 2.71 |
| net media low end: 0.0928 m2 (0.55 mm laminate folds, 3 mm potting band, comb teeth fully blanking) | 4.00 | 130.8 | 23.7 | 16.8 | 58.1 | 4812 | 2.88 | 47.2 (42.9-51.5) | 71.9 | 2.57 |
| net media high end: 0.1066 m2 (0.5 mm potting band, combs not blanking) | 4.00 | 123.3 | 23.7 | 16.8 | 50.5 | 4713 | 2.72 | 46.8 (42.6-51.0) | 71.9 | 2.72 |
| media laminate 0.40 mm as CAD draws (pleat mouths 1.7 mm instead of 1.4 mm) | 4.00 | 123.8 | 23.7 | 16.8 | 51.1 | 4720 | 2.73 | 46.8 (42.6-51.0) | 71.9 | 2.71 |
| chimney-mouth K 1.84 from the local CFD pressure drop (fitted 1.73) | 4.00 | 125.8 | 23.7 | 16.8 | 52.7 | 4746 | 2.77 | 46.9 (42.7-51.1) | 71.9 | 2.67 |
| heat pickup +10 % (upper edge of the band, estimate) | 4.00 | 126.7 | 23.7 | 17.0 | 53.4 | 4784 | 2.81 | 47.1 (42.8-51.3) | 74.8 | 2.63 |
| heat basis: the 25 C interior runs with the drive correction (without the coupled runs) | 4.00 | 125.3 | 23.7 | 16.8 | 52.6 | 4738 | 2.76 | 46.9 (42.6-51.1) | 71.7 | 2.68 |
| make-up air at 25 C (room air, as the interior CFD) | 4.00 | 121.1 | 22.9 | 16.4 | 50.6 | 4613 | 2.61 | 46.3 (42.2-50.6) | 64.0 | 2.82 |
| eye area 21.2 cm2 (no hub cup, as D3) | 4.00 | 124.7 | 23.7 | 16.8 | 52.7 | 4732 | 2.75 | 46.8 (42.6-51.1) | 71.9 | 2.69 |
| 1.5 mm nozzle (lead 12.2 item 4: first fallback) | 4.00 | 135.3 | 33.6 | 16.8 | 52.7 | 4871 | 2.98 | 47.5 (43.1-51.8) | 71.9 | 2.49 |
| Medium set to 3.6 L/s | 3.60 | 110.3 | 19.6 | 14.2 | 48.6 | 4435 | 2.25 | 45.4 (41.4-49.5) | 74.7 | 3.26 |
| Medium set to 3.65 L/s (D3 prototype set-point) | 3.65 | 112.1 | 20.1 | 14.5 | 49.1 | 4473 | 2.31 | 45.6 (41.6-49.7) | 74.3 | 3.18 |

## Pleat media: gross to net

Gross before potting 0.1082 m2 (CAD V4: mid-surface of the folded media in the 138 mm field = solid volume / thickness; this model's own fold construction at CAD's 0.40 mm gives 0.1091 m2; the sharp-fold formula would give 0.1206 m2). Net = gross x (1 - 0.0430 potting band - 0.0116 comb teeth) = **0.1023 m2** (94.5 % of the gross). Potting: a 1.5 mm band inside the field edge blanked by the compound that wicks into the pleat ends (assumed, 0.5-3 mm); combs: two 1.4 mm ribs across the pleats at y = +-30 mm in the dirty grooves, half of the media they cover blanked (assumed, none to all). Range 0.0928-0.1066 m2 (the low end also with the 0.55 mm laminate's thinner folds, x0.962). The D3 model used a flat 90 % of 0.110 m2; the interior fix CFD used 0.108 m2 as net.

## Against the spec's numeric requirements (docs/V2_design_spec.md R-table; fixed geometry, custom wheel)

| Requirement | Target | This model | Met (central) |
|---|---|---|---|
| R1 flow held within 10 % to filter due (Medium 4.0 L/s, cap by the spec rule) | 3.6-4.4 L/s | 3.60 L/s at the 5053 rpm cap (3.6 L/s set-point: 3.24 L/s at 4773 rpm) | at the limit (-10 %, by construction of the cap) |
| R2 system pressure at Medium, clean, hot | <= 99 Pa at 4.0 L/s (D3 target) | 125 Pa (110 Pa at 3.6 L/s) | **no** |
| R3 dome suction at Low, everywhere on glass and rim | >= 5 Pa | 14.1 Pa mean, about 7.3 Pa least (CFD ratio) | yes |
| R3 dome suction at Medium | about 20 Pa accepted (lead 10.2 item 4) | 23.7 Pa (19.5-24.2) | yes |
| R5 noise at Medium (requirement) | <= 45 dBA | 46.9 dBA (42.7-51.1) at 4.0 L/s; 45.4 dBA at 3.6 L/s | **no** on the central estimate in 3.6-4.0 L/s; inside the +/-4 dB band |
| R5 noise at Low (goal) | <= 41 dBA | 43.1 dBA (38.5-47.6) | **no** |
| R5 noise at High (goal) | <= 52 dBA | 53.0 dBA (47.5-58.4) | **no** |
| R6 noise at Medium as the filter loads (at the cap) | <= 48 dBA | 48.3 dBA (4.0 L/s cap); 47.0 dBA (3.6 L/s cap) | **no** at 4.0 L/s, yes at 3.6 L/s |
| R8 carbon initial single pass at Medium | >= 45 % | 48 % (52 % at 3.6 L/s) | yes |
| R11 exhaust at Medium, 230 C pan, electric / induction | <= 75 C | 71.9 C at 4.0 L/s (band 68.7-74.8); 74.7 C at 3.6 L/s | yes (3.6 L/s: yes, marginal) |
| R12 step-up threshold (85 C) at Low | below 85 C | 79.7 C (band to 82.8 C) | yes |
| R16 typical cooks per charge, new cell (spec 70 % window) | >= 8 | 7.95 with Medium at 4.0 L/s (9.1 on 80 %); 8.86 with Medium at 3.6 L/s | **no** at 4.0 L/s (just under), yes at 3.6 L/s |
| R16 typical cooks, end-of-life cell (spec window) | >= 6 | 6.36 (Medium 4.0 L/s); 7.09 (3.6 L/s) | yes |
| R16 continuous Medium | >= 3 h | 2.68 h at 4.0 L/s (2.34 h on the spec window); 3.26 h at 3.6 L/s (2.86 h) | **no** at 4.0 L/s on either window; 3.6 L/s: yes on 80 %, no on 70 % |
| R29 short-circuit (interior fix CFD, Medium) | <= 20 % | 0.5 % (CFD) | yes (simulation) |
| R30 exhaust drawn back (exterior fix CFD) | <= 10 % | 0.0 % at Low, Medium, High (CFD) | yes (simulation) |

## What is estimated, assumed or extrapolated

* Nothing is measured. The custom wheel is a target curve (K04 scaled to 80 mm); the filter media are representative values; the noise is a bare-fan, free-field estimate with no installation credit (over a worktop add about 3 dB).
* The heat pickup is the fix CFD's at 3 and 4 L/s (coupled runs with the warm make-up air); High (6 L/s) is extrapolated with that pair's exponent (band: the older geometry's). Make-up temperatures other than the runs' and other pans use the older CFD's pan-temperature exponent (estimate).
* The make-up air temperature is the exterior fix CFD's (still air, 180 C pan wall, adiabatic drum); for 180 / 260 C pans its rise is scaled with the pan wall's natural-convection heat (estimate).
* Calibration: C and the chimney-mouth K come from one CFD case each; every other fix case is reproduced within 1.7 % (room to the top of the carbon), the narrow r 40 cone within 4.2 %.
* Assumed: the skirt-path K (0.3; 1.0 for sharp corners, about +3.8 Pa), the mesh flow area (holed band; whole sleeve 1.8 Pa less), the potting band (1.5 mm) and comb blanking (half), the dirty-plenum K (0.5), the seam's collector + exit K (1.2), rim seepage (0.10 L/s at 10 Pa).
* The dome-mean dew point and the flushing are the interior CFD's (passive vapour, steady RANS); the model's own humidity is the exhaust's, well mixed.
* Speed caps follow the spec rule (90 % of the set-point at media x2) and are recomputed here; the firmware values are a lead decision.
* Not modelled: the 12 nozzle ribs' wakes and the cone's discrete hole rows (axisymmetric CFD; the 1-D model adds their loss), draughts, food on the pan, gas flames, transients.

## Numerical checks

* Areas against CAD V4 (cm2, model / CAD): shadow_gap 18.93 / 18.93; annulus 13.17 / 13.17; slot_inlet 17.15 / 17.15; posts 21.98 / 21.98; slot_r74 19.08 / 19.08; nozzle 9.25 / 9.25; cone_open 12.67 / 12.67; mesh_face 28.68 / 28.68; ring 14.61 / 14.61; dish 30.01 / 30.01; media_gross 1082.00 / 1082.27; chimney 15.03 / 15.03; honeycomb 34.21 / 34.21; eye 13.19 / 13.19; seam 13.48 / 13.48.
* Make-up / rim mass balance residual 0.0e+00; gas energy balance residual 2.8e-14 W; fan/system intersection residual 6.9e-08 Pa.
* Pleat-channel solver grid: n=40: 1.08226, n=80: 1.08229, n=160: 1.08233, n=320: 1.08232; tapered-slot friction (3.9 L/s, 36.7 C): n=100: 0.34522 Pa, n=300: 0.34487 Pa, n=600: 0.34479 Pa, n=2000: 0.34478 Pa.
* Make-up temperature fit: largest residual 0.0036 K; drive-exponent fit: largest residual 0.027 %; C over all fix cases 1.264-1.372 (2 mm cases 1.285-1.372).

<!-- V2FIX:END -->

## V2 final: the 1-D system model on the final geometry (D3 configuration, record)

### V2.1 Run it

```bash
cd /home/user/panhalo/analysis/model
python3 v2_final.py                 # one-screen summary: Low / Medium / High with the custom wheel
python3 spec_reconcile.py           # the spec's sizing script against this model, line by line
python3 v2_final_report.py          # results/v2_final.json, results/page_data.json, results/v2_final.md and the block in V2.10
python3 make_figures.py fig13 fig14 fig15 fig16 fig17 fig18 fig19    # V2 final charts
python3 -m pytest -q tests/test_v2_final.py
```

```python
import v2_final as v
p   = v.load_v2()                              # baseline, lead 9.2 (every value in data/v2_final.json carries its source)
pr  = v.load_v2(variant="radial_8_3")          # the superseded lead 8.3 radial pack (spec D1/D2, spec scripts, final CFD)
s   = v.SystemV2Final(p)                       # cooking state: 230 C pan, 0.3 g/s, clean cartridge
sl  = v.SystemV2Final(p, media_mult=2.0)       # end of life: media resistance x2
bd  = s.breakdown(4e-3)                        # Medium: loss by element, gas state, make-up split, velocities
fan = v.fan("custom_bc80_v2")
r   = v.duty_point(fan, s, 4.0, p)             # speed, power, noise band, runtime for 4 L/s
```

`SystemV2Final` has the interface of `panhalo_model.System`, so `operating_point` and
`required_speed` of the older module work on it unchanged.

### V2.2 What is modelled

Flow is the room air drawn into the lid (L/s referred to 25 C / 50 % RH room air), as in the spec;
the exhaust also carries the steam from the food. Pressure losses are total-pressure losses; every
hot-side element uses the local gas density and viscosity. Baseline = lead 9.2.

| # | Element (flow order) | Geometry (source) | Loss model |
|---|---|---|---|
| 1 | Fresh-air inlet gap at the puck foot | r 61.5, 6.5 mm effective, 25.1 cm2 (spec row 16; lead 8.3 "unchanged") | K 0.5 on the gap velocity |
| 2 | Under-deck channel | r 61.5 -> 42, 5.8 mm (spec row 17) | radial-slot friction |
| 3 | Hub annulus | r 36.5-42, 10.7 mm, 6 ribs, 13.2 cm2 net (row 22) | entry turn K 0.5 + laminar/Blasius friction |
| 4 | Air-wash slot | roof: hub sleeve end z -7.0, clamp-nut underside to z -9.0 at r 56 and on to its lip at r 65.7, then the glass; floor: cap cone (r 42, z -13.5) -> (r 74, z -17.5) (lead 9.2). Vertical gap 6.5 mm at r 42, 3.7 mm at the exit r 74 (lead: "about 4 mm"); 6 posts at r 58 | R4 turn K 0.7, friction integrated over the local gap, posts K 0.3, exit K 1.0 |
| - | Check-skirt | removed from the baseline (lead 9.2); option +1.5 Pa | - |
| - | Rim seepage (parallel) | stepped silicone seal | laminar, 0.10 L/s at 10 Pa (range 0.05-0.25; sealed = 0) |
| 5 | Basket band | Ø148, z -22.5 to -34 (11.5 mm), 40 % open, 3 mm holes, 0.35 mm sheet (lead 9.2, row 32) | Idelchik perforated plate |
| 6 | Flame trap | 2 x 40-mesh, 0.18 mm wire, r 73.3 x 11.5 mm | Idelchik screen (low-Re form) |
| 7 | Down-gap + U-turn | annular gap between the filter frame (r 70) and the flame-trap sleeve inside the basket wall: 3.65 mm wall to frame (lead "3.6 mm"), 2.93 mm clear of the 0.72 mm sleeve, 13.2 cm2 (74 % of the band feeds it); 90-degree turn into the 4 mm dirty plenum under the pack (lead 9.2) | K 1.0 + 1.2 on the gap velocity, K 0.5 on the plenum entry velocity (handbook, ASSUMED) + laminar friction in the gap and the plenum (flow-weighted) |
| 8-9 | Flat mini-pleat pack | pleat field Ø132 in a Ø140 frame, 10 mm deep, 2.5 mm pitch, 0.55 mm laminate: 0.110 m2 gross, 0.099 m2 at 90 % usable (lead: "about 0.10 m2") | F9/E10-low glass (46 Pa at 5.3 cm/s, Darcy) + V-channel lubrication model (factor 1.08 clean, 1.04 at media x2) + channel contraction |
| 10 | Clean plenum + turn into the chimney | wedge under the cone cap; 5.5 mm under the chimney foot at r 33.5 (honeycomb face z -15.5 to pack top z -21); 74 % of the flow converges radially to the Ø66 chimney | K 1.0 on that radial velocity (handbook, ASSUMED) + laminar wedge friction |
| 11 | Carbon honeycomb | 200 cpsi, Ø66 x 22 mm, 26 g (row 29, unchanged) | laminar square channels 28.45 mu L u / D_h^2 + 1.0 q; NTU with Sh 3.5 |
| 12 | Inlet guard | Ø74, 63 % open, 4 mm holes | Idelchik perforated plate |
| 13 | Bellmouth eye | Ø52 | K 0.15 |
| 14 | Collector + 5 mm reveal | r 61.5, 360 degrees, 10 % struts (lead 4) | K 1.2 on the reveal velocity |

Elements 1 to 4 add up to the dome under-pressure (the make-up path sets it). One system curve is
used for every fan; a catalog blower on an adapter deck would replace element 13 by its own sharper
inlet (about +1 to 2 Pa at Medium, under 0.2 dB, not included).

**The superseded lead 8.3 radial pack** is kept as `variant="radial_8_3"`: slot tapering linearly
6.5 -> 4.5 mm to r 72, posts at r 62, check-skirt fitted, Ø145 basket with a 15 mm band z -18 to -33 and
a K 0.5 turn, radial pleat cylinder OD 140 / ID 62 x 18 mm, 77 pleats (0.108 m2 gross, 0.103 m2 net,
channel factor 1.40), clean core K 0.6. It is the geometry of spec D1/D2, of the spec sizing scripts
and of the final-geometry CFD (lead 9.2: "the dome-side flow is the same").

**What lead 9.2 changes in the numbers** (generated table in V2.10; corrected by the review, V2.12):
Medium needs 113 Pa against 108 Pa for the radial pack. The shallow pleats save 15 Pa of pleat-channel
loss and the skirt 1.5 Pa, but the new down-gap (2.9 mm clear of the flame-trap sleeve) and U-turn
(12 Pa), the clean plenum and chimney foot (+4.6 Pa) and the shorter band and mesh (+2 Pa) more than
take it back. Because those new losses grow with the square of the flow, the flat cartridge equals the
radial pack at Low (81.0 vs 80.9 Pa) and is worse at High (189 vs 169 Pa). Its new coefficients are
handbook estimates without CFD; x0.5 / x1.5 on them moves Medium to 105 / 121 Pa. Levers: a 4.3 mm clear
down-gap (frame 137.2 mm), a 7.0 mm chimney foot and a 15 mm band together give 104 Pa (45.5 dBA); Medium
at the D3 set-point 3.65 L/s gives 101 Pa and 44.8 dBA (3.6 L/s: 100 Pa, 44.7 dBA). This model now
reproduces the D3 spec sizing script (`analysis/spec_v2/v3_spec_sizing.py`) to the rounding of its
results file (V2.9).

### V2.3 Make-up path: calibrated against the reviewed CFD

The spec multiplied the make-up K-sum by a fixed 1.25 from one CFD run. Here the factor C is
computed (`makeup_calibration`): the same element rules are applied to the air-wash path of the
CFD geometry (annulus r 45-52, sharp 90-degree turn into a 4 mm slot, exit at r 64; total-pressure
inlet, so no entry loss) at the air-wash flow of each reviewed run (T_Q3, T_Q5, T_Q7p5), and the
CFD's volume-mean dome pressure is divided by that K-sum. With the sharp-turn coefficient 1.2
(Idelchik) C is 1.28 / 1.32 / 1.34 at 3 / 5 / 7.5 L/s, mean 1.32: the rules are consistent across
flows. The band reported for the dome under-pressure runs from C = 1.0 (handbook values exact) to
C = 1.76 (the CFD's sharp corner credited with the same 0.7 as V2's R4 radius, so the whole
shortfall is carried over). The CFD shows the least suction anywhere on the glass at 82 % of the
volume mean. When the final-geometry CFD results exist, their dome pressures are exported next to
this model's (series `dome_dp_cfd_final`) for comparison; the calibration itself is not switched.

### V2.4 Heat, exhaust temperature, moisture

* **Heat picked up by the air: two bases.**
  *Design intent* (`heat_source="reviewed"`, the default of `SystemV2Final` and the basis of every
  pressure, speed, power, noise and energy number): power-law fit P = a Q^b of the three reviewed
  older-geometry CFD runs (178 / 248 / 318 W at 3 / 5 / 7.5 L/s, 230 C pan, energy balance < 0.1 %),
  b = 0.63, largest residual 0.6 %; it reproduces the CFD face temperatures within 0.2 K in the dry
  state. It describes an air-wash that flushes the dome, and it is the conservative basis for the fan
  (hotter gas = more volume) and for the hot-side rating.
  *As drawn* (`heat_source="auto"`): `heat_fit` reads the final-geometry CFD
  (`analysis/cfd/final/final_results.json`, nested `{"value", "unit"}` schema). With three or more
  closed-balance 230 C seated-rim runs it refits a and b over their own flow range (the case at the
  review's export: `final_Q3`, `final_Q4`, `final_Q6`, P = 17.2 Q^0.51 W, about 35 W at 4 L/s); with one
  or two it keeps b and rescales a; fix-study variants (`_lip`, `_band...`), the leaky seat and the 260 C
  pan are not used. Used for the as-drawn exhaust temperature and exhaust humidity series.
  Outside 3-7.5 L/s the values are extrapolated and flagged in the export. 180 C and 260 C pans scale
  the heat by the older CFD's ratios at 5 L/s (0.68 and 1.21).
* **Exhaust temperature** (= cartridge face and fan inlet) from a closed energy balance with
  0.3 g/s of steam entering at 100 C (adds about +3 K against the dry CFD basis). If the mixture would be
  supersaturated (only the cool, short-circuited as-drawn exhaust), water condenses until the gas is
  saturated and the latent heat goes into the gas (review fix): at Medium as drawn about 47 C, 100 % RH,
  0.016 g/s of condensate in the cartridge and fan path, against the CFD's dry 32 C. Band: low = dry
  CFD basis; high = the CFD's near-sealed-rim heat (+6.2 % at 5 L/s, the closest CFD analogue of the
  sealed V2 rim) with steam. Wet food covering the pan floor would lower it by several kelvin
  (older model: about 7 K for 60 % cover), not credited. Below the fitted range the gas temperature
  is bounded (dry state capped at 150 C; with steam it stays below about 120 C at any flow).
* **Moisture.** Dome air treated as well mixed (= exhaust); dew point from the water-to-air mass
  ratio, relative humidity at the mixed gas temperature, for 0.1 / 0.3 / 0.5 g/s. Near the food
  the air is hotter and more humid (the CFD shows a separate lower cell). The fog check compares
  the dew point with the CFD's inner-glass temperature (older geometry).
* **Plain closed lid** for comparison: steam generation displaces the gas and room air enters only
  by a small natural exchange (estimate 0.05-0.3 L/s); the vapour content follows from the
  water/air ratio, and the lid underside is the condenser (100 % RH there).
* **Air changes per second** = hot volume flow / 5 L (lead 8.7). The computed gas volume under the
  lid is 3.5 / 4.4 / 5.1 / 5.7 L on the 10 / 11 / 12 / 12.5 in pans (assumed pan depths; rim planes per
  seat from D3 R20, CAD v3; the final CFD has 5.0 L on its 12 in seat), so 5 L is the larger-pan figure;
  on the 10 in pan the air is replaced about 40 % faster.
* **Recirculation** (lead 8.8, review addition): `recirculation_balance` gives the dome dew point when a
  share of the make-up air is the lid's own exhaust (vapour mass balance) and an upper bound on the
  exhaust temperature at the same heat pickup (once-through rise / (1 - share)). The CFD's 75 % share
  would put the design-intent Medium dew point at 68 C instead of 47 C.

### V2.5 Fans: data, power, noise

* **Custom 80 mm backward-curved wheel** (`custom_bc80_v2`): K04's 82 mm design-target curve scaled
  to 80 mm by the fan laws, exactly as the spec. It is a target, not data. Electrical input = air
  power / 24 % wire-to-air + 0.10 W (spec; the 24 % includes a 90 % sine/FOC driver; K04 range 18-28 %
  gives the power band). Maximum speed 7,400 rpm (D2 RFQ point 3); Medium speed caps from spec D3: 4,930 rpm
  at 4.0 L/s and 4,690 rpm at the 3.65 L/s prototype set-point (the builder's 5,150 rpm was D2's).
* **Catalog parts** with web-checked end points (research/P01): Same Sky CBM-7530BF-150 and -160,
  Delta BFB1012L / M / VH, BFB0712HH, and the founder's V1 blower (advertised listing values). The
  P-Q curve between free air and shut-off is K04's generic forward-curved shape (15-25 % mid-range
  error); power = datasheet free-air input scaled with speed cubed and a normalised power-vs-flow shape
  (band +/-15 %). BFB0712HH power is still K04 recall; the BFB1012 L/M figures come from OCR mirrors
  of the Delta table (column alignment flagged as uncertain by P01).
* **Operating points**: speed needed for each duty, clean and with the media resistance doubled; if
  the speed exceeds the fan's maximum, the point at maximum speed is reported (`reached = false`).
  Stall = flow below 35 % (forward-curved) or 20 % (backward-curved) of free air at that speed.
* **Noise**: bare fan, 1 m, free field (catalog convention), **no installation credit**. Nominal = fan
  law L_rated + 50 lg(N/N_rated), +5 dB in stall. Band = the lower and upper of (fan law with exponent
  40 and 60, K04 duty law 1 + 10 lg Q + 20 lg dp, -3 dB for the backward-curved wheel), widened by the
  rating tolerance (target wheel +/-4 dB; web-checked catalog -3/+4 dB, P01 notes rated dBA often
  understates measured noise; V1's advertised rating -3/+5 dB), +3/+8 dB at the edges in stall. The
  band is a spread of methods, not a confidence interval. Over a worktop add about 3 dB; a hard
  kitchen reads 2-4 dB higher. Regenerated flow noise of the openings (reveal, gap, slot, band; VDI 2081-type
  estimate) is about 3 dBA at Medium and 12 dBA at High, and is ignored.

### V2.6 V1 diagnosis

`SystemV1` of the older module with: 16 holes of 6.0 mm (4.52 cm2, the task's "about 4.5 cm2"),
Cd 0.62; the 95 x 12.5 mm stack (20-mesh screen, 40 PPI foam 4 mm, "100 micron" pad 3 mm, carbon
sheet 2 mm, support grid) on the 57 cm2 effective face of K04; rim sealed. Two brackets: a dense pad
(186 Pa per m/s, K04's Davies estimate, instead of 48 from the pad's flow rating) and a leaking rim
(6.6 cm2 of extra inlet). The V1 blower runs at its rated 3,300 rpm on the cold bench. The generic
forward-curved shape has no stall dip, so operating points left of the knee are less certain than
shown (K04 audit); the conclusion does not depend on that, because the sealed V1 path needs more than
the blower's shut-off pressure for 3 L/s.

### V2.7 Energy

One 3.0 Ah 18650 (3.6 V, 10.8 Wh), 80 % usable window (8.64 Wh); custom wheel on a 5 V rail (boost
90 %, electronics 0.12 W); catalog 12 V blowers through a 12 V boost (88 %); cell I2R loss included.
Cooks per charge are quoted for **15 minutes of fan time per cook** at one speed, and for the spec's
typical mixed cook (10 min Medium + 2 min High + 5 min Low run-on). The spec's own runtime figures
use a 70 % user-visible window (85 % usable minus a 15 % protected reserve); with that window this
model gives the spec's numbers within 4 % (typical cooks 9.2 against 9.1).

### V2.8 Assumptions, limits, and what is extrapolated or not run

* Nothing is measured. The custom wheel is a target curve; catalog curves are generic shapes on
  datasheet end points; filter media are representative values (no supplier datasheet).
* **The lead 9.2 cartridge has no CFD.** Its down-gap, U-turn, dirty-plenum and clean-plenum losses
  (about 18 Pa of the 113 Pa at Medium) are handbook coefficients; x0.5 to x1.5 on them spans 105 to
  121 Pa. The 90 % usable media fraction (combs, potting) is assumed. Gate F1 / A1 should measure the
  cartridge's pressure drop on the bench rig before the fan RFQ is fixed.
* **Short-circuit of make-up air into the basket band (main open problem).** The design-intent
  dome-air numbers assume the make-up air flushes the dome and mixes (the older-geometry CFD found no
  short-circuit, but its band sat 29 mm below the slot; in V2 final it starts a few millimetres below
  the slot exit). The final-geometry CFD (at the review's export 8 of 9 planned cases compiled, only
  `final_Q4_band205` missing; energy balances within 0.13 %, exhaust temperature steady within 0.5 K)
  finds 100 % short-circuit at Low, Medium and High and in every fix study, an effective dome air-change
  time of 28 s at Medium instead of 1.3 s, a 156 C dome, a 96 C dome dew point and a passive-scalar
  exhaust humidity of 237 % RH (i.e. condensation in the cartridge and fan path). With the 10 mm cap lip:
  41 C exhaust, 136 C dome, 86 C dew point; a leaky 0.75 mm seat flushes the dome better (125 C, 68 C dew
  point) at half the suction. The vapour mass balance of this model gives the
  dome dew point at Medium as 47 / 53 / 61 / 71 / 93 C for 0 / 30 / 60 / 80 / 100 % short-circuit (table
  in V2.10, series `dome_dew_short_circuit`), consistent with the CFD. The final CFD used the lead 8.3
  radial pack and band (z -18 to -33); lead 9.2's band starts lower (z -22.5) behind a cap skirt to
  z -21, in the direction of the pending CFD fix study `final_Q4_band205`, but no run of the 9.2
  cartridge exists. Glass at 103 C mean and 118 C peak is also a touch-safety question.
* The heat pickup and the make-up calibration come from CFD of the **older provisional geometry**
  (104 mm hole instead of 92 mm; 90 mm basket whose band sits about 29 mm below the slot, where V2's
  basket starts its band a few millimetres below the slot exit; 0.75 mm rim gap; elliptical 65 mm dome).
  V2 final's 66 mm dome rise is close; the rest is not. The final-geometry CFD (lead 8.8) replaces the
  heat pickup automatically when its results file exists.
* Extrapolated: heat pickup below 3 and above 7.5 L/s; the 180 / 260 C scaling at flows other than
  5 L/s; the gas-hob case (spec assumption: 45 C make-up air, heat x1.3, LOW confidence).
* **Exhaust recirculation** (lead 8.8): the final-geometry CFD of the room air above the lid (still air,
  axisymmetric, as-drawn 32 C exhaust) draws 73 % of the exhaust back into the fresh-air gap (75 % of the
  make-up air; make-up at 41 C). Not in the budgets; quantified as a sensitivity (V2.10). A hotter,
  design-intent exhaust is more buoyant and may recirculate less; no run of that exists.
* Assumed and listed in `data/v2_final.json`: the slot roof line between the sleeve and the nut lip;
  posts at r 58; rim seepage 0.10 L/s at 10 Pa; steam enters at 100 C; dome volumes use assumed pan
  depths; the flame-trap sleeve thickness 0.72 mm (2 x 2 wire diameters). The exit gap is the vertical gap (3.7 mm); at the lead's "about
  4 mm" the exit loss would be about 0.6 Pa lower at Medium.
* Not included: the developing-flow increment in the honeycomb channels (up to about +0.4 dynamic
  heads, about +1 Pa at Medium); the low-Reynolds reduction of the perforated-plate loss (conservative
  by up to 25 % on 2-5 Pa); food on the pan; draughts; tilt; fan-off behaviour; transients.
* No CFD solver was run for this work (1-D model only).

### V2.9 Reconciliation with the spec's sizing scripts

The spec scripts model the lead 8.3 radial pack, so they are compared with this model's
`radial_8_3` variant; the lead 9.2 baseline has no spec-script counterpart and is compared with the
radial variant element by element instead (V2.2 and the table in V2.10).

`spec_reconcile.py` re-runs `analysis/spec_v2/v2_spec_sizing.py` in memory with the overrides listed
in D2 Appendix B (no project file is edited); it reproduces the D2 document values exactly (Medium
109.2 Pa, dome 13.5 Pa, 4,549 rpm, 2.45 W, 45.9 dBA). It then compares 89 quantities. With a clean
cartridge every pressure element agrees within 3.2 %, the total within 1.6 %, speed, power and noise
within 2.5 %. The differences above 10 % and the verdicts are in the generated table in V2.10; in
short:

* **Pleat channels at media x2** (spec 39 Pa, this model 23 Pa at Medium; total 178 vs 160 Pa). The
  spec keeps the clean pleat factor (1.40) when the media resistance doubles; the lubrication model
  gives 1.23, because a more resistive media spreads the flow along the pleat. This model is right for
  "media resistance doubled"; the spec figure would apply only if grease also narrowed the channels.
  Consequence (radial variant): at "filter due" Medium needs 5,200 rpm (spec 5,440). For the flat
  baseline it needs 5,240 rpm, above the D3 cap of 4,930 rpm, where the flow sags to 3.60 L/s (-10 %).
* **Runtime and cooks per charge** (+14 to +19 %): the energy window (80 % here, by instruction; 70 %
  user-visible in the spec). Not a physics difference.
* **CBM-7530BF-150 maximum flow**: the spec's "about 4.9 L/s" matches neither state: 5.4 L/s on the
  cold bench, 4.0 L/s in the cooking state.
* Below 10 % but worth knowing: the spec's budgets use the pre-review CFD heat (233 W at 4 L/s instead
  of 214 W, -8 %) and omit the steam's sensible heat; the two errors nearly cancel in the exhaust
  temperature (73.9 vs 73.0 C at Medium). The spec script's dew point is 1-1.4 K high because its
  humidity call counts the steam inside Q while its flow convention adds it. Its under-deck channel is
  6.5 mm (17.2 cm2) against the dimension table's 5.8 mm (15.3 cm2), with no effect on the budget.
  The lead's "about 0.108 m2" for the radial pack is the gross area; the spec budgets use 0.103 m2 net.

**Against the D3 spec script (review addition).** `spec_reconcile.compare_d3()` reads
`analysis/spec_v2/v3_spec_results.json` (it does not import the script) and compares the baseline element
by element at Low / Medium / High, plus totals at media x2, exhaust temperature, dew point, hot flow,
speed, power and duty-law noise. Before the review the model was 5.8 Pa below D3 at Medium (107.0 vs
112.8 Pa) because of the down-gap and chimney-foot readings and the missing plenum friction (V2.12); now
every compared quantity agrees within the rounding of the D3 file.

### V2.10 Results of the D3 configuration (generated by the D3 version of `v2_final_report.py` on 23 Nov 09:24; record, no longer regenerated)

<!-- V2FINAL:BEGIN -->

### V2 final: answers in plain numbers (generated by `v2_final_report.py`)

* **Where the air under the lid comes from.** At Medium the lid draws 4.0 L/s of room air: 3.87 L/s (97 %) through the fresh-air gap under the puck, down the hub and out along the glass; 0.13 L/s (3 %) seeps in at the rim seal. The food adds 0.25 L/s of steam. Nothing flows outward anywhere. Where it goes next is the open question: the final-geometry CFD shows the fresh air turning straight into the basket band instead of sweeping the dome (100 % short-circuit at Medium). And where the gap's air comes from: the final-geometry CFD of the room air above the lid (still air, Medium) finds 73 % of the exhaust drawn straight back into the fresh-air gap, so 75 % of the 'fresh' air is the lid's own filtered exhaust (make-up air at 41 C instead of 25 C) and only about 1.1 L/s is new room air. The spec (D3 R30) asks for 10 % or less.
* **Does the dome stay under suction.** Dome under-pressure 7.5 / 12.9 / 27.5 Pa at Low / Medium / High (band 9.9-16.9 Pa at Medium; 13.7 Pa with a fully sealed rim), against 0.14 Pa of buoyancy and 0.6 Pa for a 1 m/s draught: every gap leaks inward.
* **Does steam build up.** Design intent (air-wash flushing the dome): With 0.3 g/s of water from the food the dome air has a dew point of 52 / 47 / 41 C and 31 / 30 / 30 % RH at Low / Medium / High; the 5 L of dome air is replaced 1.0 times a second at Medium. The inner glass runs at 57-71 C on average (CFD, 7.5-3 L/s, older geometry), above the dew point, so it stays clear. A plain closed lid reaches a dew point of 86-97 C: steam condenses on the lid and drips back, and food steams instead of searing. These numbers assume the make-up air flushes the dome; if 60 % of it short-circuited into the basket band, the Medium dew point would be 61 C (vapour balance). As drawn, the final-geometry CFD gives a dome-air dew point of 96 C at Medium because of that short-circuit: steam does build up. The cool exhaust cannot hold the steam (mixture dew point 47 C), so about 0.016 g/s of water condenses in the cartridge and fan path (the CFD's passive-scalar 237 % RH means the same thing). Recirculated exhaust also carries its steam back in: at the CFD's 75 % share the design-intent dew point at Medium would be 68 C instead of 47 C (vapour balance).
* **How hot the exhaust gets.** Design intent (air-wash flushing the dome): Exhaust 78 / 73 / 66 C at Low / Medium / High over a 230 C pan with steam (band 70-75 C at Medium); 81 C at Medium over a 260 C searing pan; about 103 C on gas (assumed 45 C make-up air, LOW confidence). As drawn, the final-geometry CFD gives only 32 C at the fan at Medium (dry gas, no latent heat), because the fan breathes mostly fresh air; with the steam condensing in the cartridge path the 1-D balance gives about 47 C, saturated. The dome air is 156 C and the glass 103 C (max 118 C). Recirculation heats the make-up air: if a quarter of it were the lid's own exhaust, the same heat pickup would give up to 88 C at Medium (above the 85 C step-up); the CFD's 75 % share has no credible 1-D answer, so the outlet-to-inlet separation must be fixed and measured.
* **Fan.** Custom 80 mm wheel (target curve): 3826 / 4578 / 6051 rpm, 1.45 / 2.50 / 5.85 W, 42.2 / 46.1 / 52.2 dBA bare at 1 m (Medium band 42.0-50.2, no installation credit). At the 3.65 L/s Medium set-point: 4316 rpm, 2.10 W, 44.8 dBA.
* **Cartridge.** Lead 9.2 flat mini-pleat pack, up-flow: Medium needs 113 Pa against 108 Pa for the radial pack it replaces. The shallow pleats save 15 Pa in the pleat channels, but the 2.9 mm down-gap (clear of the flame-trap sleeve) and U-turn (12 Pa) and the clean plenum and chimney foot (5 Pa) more than take it back (handbook coefficients, no CFD of this cartridge). A 4.3 mm down-gap, a 7.0 mm chimney foot and a 15 mm band together would give 104 Pa (45.5 dBA); Medium at the 3.65 L/s set-point needs 101 Pa (44.8 dBA).
* **Final-geometry CFD (latest evidence).** Final-geometry CFD at Medium (analysis/cfd/final/final_results.json; energy balance -0.05 %; radial pack, which lead 9.2 says has the same dome-side flow, and the section-8 slot): dome under-pressure 11.2 Pa, inside this model's band, BUT 100 % of the fresh air short-circuits from the slot exit straight into the basket band. The exhausted air picks up only 35 W, so the fan breathes 32 C gas, while the dome air averages 156 C, the glass 103 C, and the dome-air dew point is 96 C (effective air-change time 28 s instead of the nominal 1.3 s). The dome then behaves almost like a plain closed lid. Low (3 L/s) is the same: 100 % short-circuit, dome 6.5 Pa, dome air 159 C, dew point 97 C. High (6 L/s) is the same: 100 % short-circuit, dome 24.7 Pa, dome air 150 C, dew point 95 C. A leaky seat (0.75 mm gap all round) lets 1.2 L/s in at the rim, which flushes the dome better (dome air 125 C, dew point 68 C) but halves the suction (6.1 Pa). Fix studies at Medium (lip, lipband) still short-circuit 100 % of the make-up air; they only cool the dome to 136 C (dew point 85-86 C, effective air change 9-10 s). The air-wash as drawn does not work; the well-mixed numbers of this model hold only once it does.
* **Battery.** One 3.0 Ah 18650 (80 % window): 4.9 / 2.9 / 1.3 h continuous at Low / Medium / High, 20 / 12 / 5 cooks of 15 min; 10.0 typical mixed cooks (17 min).
* **Why V1 struggled.** V1: the air path was the problem. With the rim sealed, 16 small holes and a flat 57 cm2 stack let the V1 blower deliver about 2.4 L/s (1.8 L/s with a denser pad) at 80 % of its shut-off pressure and 28 % of its free-air flow, in its stall region. 3 L/s through that path needs 137-210 Pa, more than the blower's 121 Pa shut-off; only a leaking rim (6.6 cm2 of extra inlet) lifts it to 3.2 L/s. The same blower moves 3.9 L/s through the V2 path on the bench, out of stall. It is still too weak for V2 in use: 2.5 L/s with hot gas, and it cannot reach High.

All values are estimates from the 1-D model. Heat pickup from: reviewed CFD, older geometry (analysis/cfd/results.json). Final-geometry CFD file (`analysis/cfd/final/final_results.json`) present when this ran: yes.

#### Against the spec's numeric requirements (docs/V2_design_spec.md revision D3, 1.3), custom wheel

| Requirement | Target | This model | Met (central) |
|---|---|---|---|
| R1 flow held within 10 % to filter due (Medium 4.0 L/s, media x2, at the 4,930 rpm cap) | 3.6-4.4 L/s | 3.60 L/s (set-point 3.65 L/s at its 4,690 rpm cap: 3.29 L/s) | at the limit (-10 %) |
| R2 system pressure at Medium, clean, hot | <= 99 Pa at 4.0 L/s | 113 Pa (101 Pa at the 3.65 L/s set-point) | **no** |
| R3 dome under-pressure at Low | >= 5 Pa | 7.5 Pa (5.8-9.9) | yes |
| R3 dome under-pressure at Medium | 8-15 Pa | 12.9 Pa (9.9-16.9) | yes (band reaches 16.9) |
| R5 noise at Medium (requirement), bare fan, no credit | <= 45 dBA | 46.1 dBA (42.0-50.2) at 4.0 L/s; 44.8 dBA at 3.65 L/s | **no** at 4.0, yes at the set-point |
| R5 noise at Low (goal) | <= 41 dBA | 42.2 dBA (37.5-46.9) | **no** |
| R5 noise at High (goal) | <= 52 dBA | 52.2 dBA (46.9-57.5) | **no** |
| R6 noise at Medium as the filter loads (media x2 at the speed cap) | <= 48 dBA | 47.7 dBA at 4.0 L/s; 46.6 dBA at the set-point | yes |
| R8 carbon initial single pass at Medium | >= 45 % | 48 % | yes |
| R11 exhaust at Medium, 230 C pan (air-wash working, no recirculation) | <= 75 C | 73 C (band top 75) | yes (marginal) |
| R16 typical cooks per charge, new cell | >= 8 | 10.0 (8.8 with the spec's 70 % window) | yes |
| R16 typical cooks, end-of-life cell | >= 6 | 8.0 (7.0) | yes |
| R16 continuous Medium | >= 3 h | 2.94 h (2.57 h with the spec's 70 % window) | **no** |
| R29 make-up air short-circuiting into the band (final CFD) | <= 20 % | 100 / 100 % | **no** |
| R30 exhaust drawn back into the fresh-air gap (final CFD, still air) | <= 10 % | 72.7 % | **no** |

#### Headline table: custom 80 mm wheel on the V2 final system (230 C pan, 0.3 g/s, clean cartridge unless stated)

| | Low | Medium | High |
|---|---|---|---|
| Room air drawn in (L/s) | 3.0 | 4.0 | 6.0 |
| through the inlet gap / at the rim (L/s) | 2.92 / 0.08 | 3.87 / 0.13 | 5.72 / 0.28 |
| Hot volume flow at the fan (L/s) | 4.02 | 5.12 | 7.29 |
| System pressure, clean / media x2 (Pa) | 81 / 121 | 113 / 163 | 189 / 260 |
| Dome under-pressure (Pa), band | 7.5 (5.8-9.9) | 12.9 (9.9-16.9) | 27.5 (21.4-35.8) |
| Fan speed, clean / media x2 (rpm) | 3826 / 4467 | 4578 / 5239 | 6051 / 6745 |
| Fan electrical, clean (W), band | 1.45 (1.26-1.91) | 2.50 (2.16-3.31) | 5.85 (5.02-7.76) |
| Noise, bare fan 1 m, clean (dBA), band | 42.2 (37.5-46.9) | 46.1 (42.0-50.2) | 52.2 (46.9-57.5) |
| Noise, media x2 at full flow (dBA) | 45.6 | 49.1 | 54.5 |
| Exhaust temperature (C), band | 78 (75-81) | 73 (70-75) | 66 (64-69) |
| Dew point / RH of dome air at 0.3 g/s | 52 C / 31 % | 47 C / 30 % | 41 C / 30 % |
| Dome air changes per second (5 L) | 0.80 | 1.02 | 1.46 |
| Carbon single pass, initial (%) | 58 | 48 | 36 |
| Runtime, one 18650, 80 % window (h) | 4.92 | 2.94 | 1.28 |
| Cooks per charge (15 min) | 19.7 | 11.8 | 5.1 |

Typical mixed cook (10 min Medium + 2 min High + 5 min Low run-on, spec 6.4): 0.860 Wh from the cell, 10.0 cooks per charge (8.0 with an aged cell; 8.8 with the spec's 70 % user-visible window).

#### All fans on the V2 final system (cooking state)

Speed needed / power at the fan / bare-fan noise at 1 m with band, for each duty; `max x.x` = duty not reached, flow at the fan's maximum speed; `stall` = left of the stall knee.

| Fan | State | Low 3 L/s | Medium 4 L/s | High 6 L/s | Max flow |
|---|---|---|---|---|---|
| Custom 80 mm BC wheel (target) | clean | 3826 rpm, 1.5 W, 42 dBA (38-47) | 4578 rpm, 2.5 W, 46 dBA (42-50) | 6051 rpm, 5.8 W, 52 dBA (47-57) | 7.8 L/s at 7400 rpm |
| Custom 80 mm BC wheel (target) | media x2 | 4467 rpm, 2.1 W, 46 dBA (42-50) | 5239 rpm, 3.6 W, 49 dBA (44-54) | 6745 rpm, 8.0 W, 55 dBA (49-60) | 6.9 L/s at 7400 rpm |
| Same Sky CBM-7530BF-150 | clean | 4221 rpm, 3.2 W, 50 dBA (42-55) | max 3.9 L/s, 5.5 W, 54 dBA (46-58) | max 3.9 L/s, 5.5 W, 54 dBA (46-58) | 3.9 L/s at 5000 rpm |
| Same Sky CBM-7530BF-150 | media x2 | 4837 rpm, 4.6 W, 53 dBA (46-57) | max 3.2 L/s, 5.1 W, 54 dBA (46-58) | max 3.2 L/s, 5.1 W, 54 dBA (46-58) | 3.2 L/s at 5000 rpm |
| Same Sky CBM-7530BF-160 | clean | 4215 rpm, 2.7 W, 50 dBA (42-56) | 5102 rpm, 5.0 W, 54 dBA (46-59) | max 5.0 L/s, 8.2 W, 58 dBA (49-62) | 5.0 L/s at 6000 rpm |
| Same Sky CBM-7530BF-160 | media x2 | 4800 rpm, 3.8 W, 53 dBA (46-58) | 5704 rpm, 6.6 W, 57 dBA (49-61) | max 4.3 L/s, 7.8 W, 58 dBA (50-62) | 4.3 L/s at 6000 rpm |
| Delta BFB1012L | clean | max 2.6 L/s, 2.3 W, 45 dBA (41-49) | max 2.6 L/s, 2.3 W, 45 dBA (41-49) | max 2.6 L/s, 2.3 W, 45 dBA (41-49) | 2.6 L/s at 2700 rpm |
| Delta BFB1012L | media x2 | max 1.8 L/s, 2.1 W, 50 dBA (43-57), stall | max 1.8 L/s, 2.1 W, 50 dBA (43-57), stall | max 1.8 L/s, 2.1 W, 50 dBA (43-57), stall | 1.8 L/s at 2700 rpm |
| Delta BFB1012M | clean | 2829 rpm, 2.9 W, 46 dBA (42-51) | max 3.7 L/s, 4.2 W, 49 dBA (45-53) | max 3.7 L/s, 4.2 W, 49 dBA (45-53) | 3.7 L/s at 3200 rpm |
| Delta BFB1012M | media x2 | max 2.8 L/s, 3.9 W, 49 dBA (45-53) | max 2.8 L/s, 3.9 W, 49 dBA (45-53) | max 2.8 L/s, 3.9 W, 49 dBA (45-53) | 2.8 L/s at 3200 rpm |
| Delta BFB1012VH | clean | 2444 rpm, 1.8 W, 47 dBA (41-53) | 2899 rpm, 3.1 W, 50 dBA (46-56) | 3805 rpm, 7.1 W, 56 dBA (52-61) | 7.6 L/s at 4500 rpm |
| Delta BFB1012VH | media x2 | 2886 rpm, 2.8 W, 55 dBA (48-64), stall | 3368 rpm, 4.6 W, 54 dBA (49-59) | 4292 rpm, 9.8 W, 59 dBA (55-63) | 6.5 L/s at 4500 rpm |
| Delta BFB0712HH | clean | 3997 rpm, 4.2 W, 49 dBA (42-53) | max 3.5 L/s, 5.7 W, 51 dBA (44-55) | max 3.5 L/s, 5.7 W, 51 dBA (44-55) | 3.5 L/s at 4400 rpm |
| Delta BFB0712HH | media x2 | max 2.8 L/s, 5.3 W, 51 dBA (45-55) | max 2.8 L/s, 5.3 W, 51 dBA (45-55) | max 2.8 L/s, 5.3 W, 51 dBA (45-55) | 2.8 L/s at 4400 rpm |
| V1 blower (founder) | clean | max 2.5 L/s, 1.8 W, 48 dBA (40-53) | max 2.5 L/s, 1.8 W, 48 dBA (40-53) | max 2.5 L/s, 1.8 W, 48 dBA (40-53) | 2.5 L/s at 3300 rpm |
| V1 blower (founder) | media x2 | max 1.7 L/s, 1.6 W, 53 dBA (42-61), stall | max 1.7 L/s, 1.6 W, 53 dBA (42-61), stall | max 1.7 L/s, 1.6 W, 53 dBA (42-61), stall | 1.7 L/s at 3300 rpm |

Cold bench maximum flow (clean): Custom 80 mm BC wheel (target) 9.5 L/s; Same Sky CBM-7530BF-150 5.2 L/s; Same Sky CBM-7530BF-160 6.4 L/s; Delta BFB1012L 4.0 L/s; Delta BFB1012M 5.1 L/s; Delta BFB1012VH 9.2 L/s; Delta BFB0712HH 4.8 L/s; V1 blower (founder) 3.9 L/s.

#### Pressure drop by element (Pa), clean cartridge, cooking state

| Element | Low 3 L/s | Medium 4 L/s | High 6 L/s | Medium, media x2 | Medium, cold bench |
|---|---|---|---|---|---|
| inlet gap (make-up) | 0.52 | 0.92 | 2.01 | 0.92 | 0.92 |
| under-deck channel (make-up) | 0.26 | 0.35 | 0.57 | 0.35 | 0.35 |
| annulus (entry turn + friction) (make-up) | 2.14 | 3.65 | 7.92 | 3.65 | 3.65 |
| air-wash slot (R4 turn, taper, posts, exit) (make-up) | 4.62 | 7.94 | 17.04 | 7.94 | 7.94 |
| check-skirt (make-up) | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| basket band + turn | 2.25 | 3.75 | 7.86 | 3.75 | 2.76 |
| flame-trap mesh | 1.83 | 2.64 | 4.68 | 2.64 | 1.90 |
| down-gap + U-turn into the dirty plenum | 7.54 | 12.17 | 24.67 | 12.17 | 8.90 |
| pleat media | 39.93 | 50.33 | 70.71 | 100.65 | 35.14 |
| pleat channels | 3.35 | 4.24 | 6.03 | 4.30 | 2.97 |
| clean core / plenum + turn into the chimney | 3.27 | 5.40 | 11.23 | 5.40 | 3.96 |
| carbon honeycomb | 11.20 | 14.67 | 22.18 | 14.67 | 10.33 |
| inlet guard | 0.74 | 1.23 | 2.57 | 1.23 | 0.90 |
| fan eye (bellmouth) | 0.26 | 0.43 | 0.89 | 0.43 | 0.31 |
| collector + reveal | 3.05 | 5.08 | 10.66 | 5.08 | 3.74 |
| **Total** | **81.0** | **112.8** | **189.0** | **163.2** | **83.8** |

Make-up rows include the factor C = 1.32 (CFD-derived, README V2.3); their sum is the dome under-pressure.

#### Custom wheel: corners

| Case | Flow L/s | Pressure Pa | rpm | Fan W | dBA (band) | Exhaust C |
|---|---|---|---|---|---|---|
| Medium, media x2, at the 4,930 rpm cap | 3.60 | 146 | 4930 | 2.94 | 47.7 (43.3-52.1) | 75 |
| Medium set-point 3.65 L/s, clean (D3 prototype start) | 3.65 | 101 | 4316 | 2.10 | 44.8 (40.7-49.0) | 75 |
| Medium set-point 3.65 L/s, media x2, at the 4,690 rpm cap | 3.29 | 133 | 4690 | 2.49 | 46.6 (42.5-50.8) | 77 |
| Medium speed held, media x2 (no flow control) | 3.14 | 127 | 4578 | 2.30 | 46.1 (42.0-50.3) | 77 |
| Medium, 260 C pan | 4.00 | 117 | 4703 | 2.64 | 46.7 (42.5-50.9) | 81 |
| Medium, gas hob (45 C make-up, heat x1.3; LOW confidence) | 4.00 | 126 | 5023 | 3.02 | 48.1 (43.5-52.6) | 103 |
| High, gas hob, media x2 (LOW confidence) | 5.99 | 291 | 7400 | 9.68 | 56.6 (50.4-62.7) | 96 |
| High, sealed-rim heat (+6 %) | 6.00 | 191 | 6094 | 5.93 | 52.3 (47.0-57.6) | 69 |

#### Final-geometry CFD (analysis/cfd/final/final_results.json): every compiled case

Not run when this was generated: final_Q4_band205.

| Case | Q L/s | Heat into air W | Gas leaving the pack C | Dome air mean C | Glass mean C | Dome p Pa | Short-circuit % | Dome dew point C | Energy imbalance % |
|---|---|---|---|---|---|---|---|---|---|
| final_Q4 | 4.0 | 35 | 32.3 | 155.6 | 103.3 | -11.2 | 100 | 96.4 | -0.05 |
| final_Q3 | 3.0 | 30 | 33.5 | 158.9 | 106.6 | -6.5 | 100 | 96.7 | -0.03 |
| final_Q6 | 6.0 | 43 | 31.0 | 149.7 | 99.1 | -24.7 | 100 | 94.9 | -0.13 |
| final_Q4_leaky | 4.0 | 151 | 56.5 | 124.7 | 102.7 | -6.1 | 100 | 68.1 | -0.01 |
| final_Q4_pan260 | 4.0 | 43 | 33.9 | 180.8 | 123.1 | -11.3 | 100 | 96.5 | -0.06 |
| final_Q4_lip | 4.0 | 75 | 40.6 | 135.9 | 99.5 | -11.4 | 100 | 85.9 | -0.04 |
| final_Q4_lipband | 4.0 | 76 | 40.9 | 135.8 | 99.7 | -11.4 | 100 | 85.3 | -0.02 |

Radial pack inside the basket; lead 9.2 says the dome-side flow is the same for the flat cartridge. The budgets of this model stay on the design-intent basis (air-wash flushing the dome; older-geometry CFD heat), which is also the conservative one for the fan and the hot-side rating; the as-drawn exhaust temperature and exhaust humidity use these runs (series `T_exh_as_drawn`, `rh_exhaust_as_drawn_0.3g`).

#### Cartridge: lead 9.2 flat mini-pleat (baseline) against the lead 8.3 radial pack (superseded), Medium, clean

| Element (Pa) | 9.2 flat | 8.3 radial |
|---|---|---|
| inlet gap | 0.92 | 0.92 |
| under-deck channel | 0.35 | 0.35 |
| annulus (entry turn + friction) | 3.65 | 3.64 |
| air-wash slot (R4 turn, taper, posts, exit) | 7.94 | 7.07 |
| check-skirt | 0.00 | 1.50 |
| basket band + turn | 3.75 | 2.43 |
| flame-trap mesh | 2.64 | 1.83 |
| down-gap + U-turn into the dirty plenum | 12.17 | 0.00 |
| pleat media | 50.33 | 48.60 |
| pleat channels | 4.24 | 19.34 |
| clean core / plenum + turn into the chimney | 5.40 | 0.84 |
| carbon honeycomb | 14.67 | 14.67 |
| inlet guard | 1.23 | 1.23 |
| fan eye (bellmouth) | 0.43 | 0.43 |
| collector + reveal | 5.08 | 5.08 |
| **Total, clean** | **112.8** | **107.9** |
| Total, media x2 | 163.2 | 160.1 |
| Medium fan speed (rpm) | 4578 | 4509 |
| Medium fan electrical (W) | 2.50 | 2.40 |
| Medium noise (dBA) | 46.1 | 45.8 |
| Medium runtime (h) | 2.94 | 3.06 |

Media 993 vs 1028 cm2 net; pleat-channel factor 1.08 vs 1.40 (clean) and 1.04 vs 1.23 (media x2). The flat cartridge's down-gap, U-turn and clean-plenum coefficients are handbook estimates; no CFD of this cartridge exists.

**Levers on the flat cartridge** (custom wheel, Medium, clean, cooking state):

| Change | Flow L/s | System Pa | of which down-gap + U-turn + clean plenum | rpm | Fan W | dBA (band) |
|---|---|---|---|---|---|---|
| baseline (LD 9.2 as drawn) | 4.00 | 113 | 17.6 | 4578 | 2.50 | 46.1 (42.0-50.2) |
| down-gap 2.9 -> 4.3 mm clear of the sleeve (frame 137.2 mm in diameter) | 4.00 | 108 | 12.7 | 4509 | 2.40 | 45.8 (41.8-49.8) |
| chimney foot 5.5 -> 7.0 mm above the pack (honeycomb face raised 1.5 mm) | 4.00 | 111 | 15.6 | 4549 | 2.46 | 46.0 (41.9-50.0) |
| band z -34 to -19 (15 mm instead of 11.5) | 4.00 | 112 | 19.2 | 4567 | 2.49 | 46.1 (42.0-50.1) |
| all three above | 4.00 | 104 | 11.4 | 4455 | 2.32 | 45.5 (41.5-49.6) |
| U-turn and clean-plenum coefficients x0.5 | 4.00 | 105 | 9.5 | 4462 | 2.33 | 45.6 (41.5-49.6) |
| U-turn and clean-plenum coefficients x1.5 | 4.00 | 121 | 25.7 | 4690 | 2.68 | 46.6 (42.5-50.8) |
| Medium set to 3.6 L/s (lead 9.3 tuning range) | 3.60 | 100 | 14.7 | 4279 | 2.04 | 44.7 (40.4-48.9) |
| Medium set to 3.65 L/s (D3 prototype set-point) | 3.65 | 101 | 15.0 | 4316 | 2.10 | 44.8 (40.7-49.0) |

#### Dome-air dew point if make-up air short-circuits into the band (0.3 g/s; vapour mass balance)

| Speed | 0 % short-circuit | 30 % short-circuit | 60 % short-circuit | 80 % short-circuit | 100 % short-circuit |
|---|---|---|---|---|---|
| Low | 52 C (3.0 L/s) | 57 C (2.1 L/s) | 66 C (1.2 L/s) | 76 C (0.7 L/s) | 95 C (0.1 L/s) |
| Medium | 47 C (4.0 L/s) | 53 C (2.8 L/s) | 61 C (1.7 L/s) | 71 C (0.9 L/s) | 93 C (0.1 L/s) |
| High | 41 C (6.0 L/s) | 46 C (4.3 L/s) | 54 C (2.6 L/s) | 64 C (1.4 L/s) | 86 C (0.3 L/s) |

In brackets: the air that actually flushes the dome. The well-mixed numbers above assume 0 %; the glass stays clear as long as it is warmer than the dew point, but a large short-circuit makes the dome air more humid near the food.

#### Exhaust drawn back into the fresh-air gap (lead 8.8; design intent otherwise, 0.3 g/s)

Final-geometry CFD, room air above the lid at Medium (still air, axisymmetric, as-drawn 32 C exhaust): 72.7 % of the exhaust is drawn back into the gap; it is 74.6 % of the make-up air, which arrives at 41.1 C (+16.1 K, of which 5.4 K from the recirculated exhaust, the rest from the warm glass and pan). Convergence: mass imbalance 3.8e-07 g/s, make-up temperature drift 0.025 K over the last 600 iterations, largest initial residual 0.019.

| Speed | 0 % of the make-up air | 10 % of the make-up air | 25 % of the make-up air | 50 % of the make-up air | 75 % of the make-up air (CFD) |
|---|---|---|---|---|---|
| Low | dew 52 C, fresh 3.0 L/s, exhaust <= 78 C | dew 53 C, fresh 2.7 L/s, exhaust <= 84 C | dew 56 C, fresh 2.3 L/s, exhaust <= 95 C | dew 63 C, fresh 1.5 L/s, exhaust <= 129 C | dew 72 C, fresh 0.8 L/s, exhaust <= 220 C |
| Medium | dew 47 C, fresh 4.0 L/s, exhaust <= 73 C | dew 49 C, fresh 3.6 L/s, exhaust <= 78 C | dew 52 C, fresh 3.0 L/s, exhaust <= 88 C | dew 58 C, fresh 2.1 L/s, exhaust <= 118 C | dew 68 C, fresh 1.1 L/s, exhaust <= 198 C |
| High | dew 41 C, fresh 6.0 L/s, exhaust <= 66 C | dew 43 C, fresh 5.4 L/s, exhaust <= 71 C | dew 45 C, fresh 4.6 L/s, exhaust <= 79 C | dew 51 C, fresh 3.1 L/s, exhaust <= 104 C | dew 61 C, fresh 1.7 L/s, exhaust <= 168 C |

Dew point: vapour mass balance (only the room-air part dilutes the steam). Exhaust: the once-through rise divided by (1 - share), an upper bound at the same heat pickup; at large shares it is not a prediction, it sizes the risk (the 85 C step-up and the 150 C fire trip of lead 9.4 sit inside that range).

#### V1 diagnosis (cold bench, V1 blower at full speed)

| Case | Flow L/s | Fan Pa | % of shut-off | % of free air | Stalled | Hole jets m/s | Path needs for 3 / 4 L/s (Pa) |
|---|---|---|---|---|---|---|---|
| V1 path, central | 2.42 | 97 | 80 | 28 | yes | 8.6 | 137 / 222 |
| V1 path, dense pad | 1.77 | 103 | 85 | 20 | yes | 6.3 | 210 / 319 |
| V1 path, leaky rim | 3.19 | 89 | 73 | 37 | no | 4.7 | 81 / 123 |
| V2 final path, cold bench | 3.90 | 81 | 67 | 45 | no | - | - |
| V2 final path, cooking | 2.55 | 68 | 56 | 40 | no | - | - |

#### Reconciliation with the spec's D2 sizing script (radial 8.3 variant; D2 overrides): differences above 10 %

| Quantity | Speed | Spec | V2 final | Diff | Which is right | Why |
|---|---|---|---|---|---|---|
| pleat channels, media x2 | Low | 30.90 Pa | 18.15 Pa | -41 % | v2_final | The spec scales the channel term with the media (pleat factor 1.40 kept at media x2). In the lubrication model the factor falls to 1.23 when the media resistance doubles, because a more resistive media spreads the flow along the pleat. v2_final is right for 'media resistance doubled'; the spec value is an upper bound that would apply only if grease also narrowed the channels. |
| total, media x2 | Low | 136.02 Pa | 122.32 Pa | -10 % | v2_final | Follows from the pleat-channel item above (the media term itself agrees). |
| continuous runtime | Low | 4.30 h | 4.92 h | +14 % | both | Definition, not physics: the task fixes an 80 % usable window; the spec uses 85 % usable minus a 15 % protected reserve (70 % user-visible). With the spec's window v2_final gives the spec's figure (reported alongside). |
| pleat channels, media x2 | Medium | 39.09 Pa | 22.89 Pa | -41 % | v2_final | The spec scales the channel term with the media (pleat factor 1.40 kept at media x2). In the lubrication model the factor falls to 1.23 when the media resistance doubles, because a more resistive media spreads the flow along the pleat. v2_final is right for 'media resistance doubled'; the spec value is an upper bound that would apply only if grease also narrowed the channels. |
| total, media x2 | Medium | 177.95 Pa | 160.08 Pa | -10 % | v2_final | Follows from the pleat-channel item above (the media term itself agrees). |
| continuous runtime | Medium | 2.60 h | 3.06 h | +18 % | both | Definition, not physics: the task fixes an 80 % usable window; the spec uses 85 % usable minus a 15 % protected reserve (70 % user-visible). With the spec's window v2_final gives the spec's figure (reported alongside). |
| pleat channels, media x2 | High | 55.00 Pa | 32.20 Pa | -41 % | v2_final | The spec scales the channel term with the media (pleat factor 1.40 kept at media x2). In the lubrication model the factor falls to 1.23 when the media resistance doubles, because a more resistive media spreads the flow along the pleat. v2_final is right for 'media resistance doubled'; the spec value is an upper bound that would apply only if grease also narrowed the channels. |
| continuous runtime | High | 1.20 h | 1.43 h | +19 % | both | Definition, not physics: the task fixes an 80 % usable window; the spec uses 85 % usable minus a 15 % protected reserve (70 % user-visible). With the spec's window v2_final gives the spec's figure (reported alongside). |
| CBM-7530BF-150 maximum flow (cold bench) | max | 4.90 L/s | 5.42 L/s | +11 % | v2_final | The spec's 'about 4.9 L/s at most' is not tied to a gas state. On the V2 final system the CBM-7530BF-150 reaches 5.4 L/s on the cold bench and 4.0 L/s in the cooking state (hot gas is lighter and larger in volume). Both are given; 4.9 is neither. |
| CBM-7530BF-150 maximum flow (cooking) | max | 4.90 L/s | 3.98 L/s | -19 % | v2_final | The spec's 'about 4.9 L/s at most' is not tied to a gas state. On the V2 final system the CBM-7530BF-150 reaches 5.4 L/s on the cold bench and 4.0 L/s in the cooking state (hot gas is lighter and larger in volume). Both are given; 4.9 is neither. |
| typical cooks per charge (new cell) | mixed | 9.10 cooks | 10.57 cooks | +16 % | both | Same window difference as runtime. |

11 of 89 compared quantities differ by more than 10 %. Every clean-cartridge pressure element agrees within 3.2 %. Full list in `results/v2_final.json` (`reconciliation`).


#### Reconciliation with the D3 spec sizing script (same lead 9.2 cartridge; `analysis/spec_v2/v3_spec_results.json`)

57 quantities compared (every pressure element, total clean and media x2, exhaust temperature, dew point, hot flow, speed, power, duty-law noise at Low / Medium / High); 0 differ beyond 2 % and the rounding of the D3 file. Totals: Low 81.0 vs 81.0 Pa; Medium 112.8 vs 112.8 Pa; High 189.0 vs 189.0 Pa. Largest relative difference 1.6 % (bellmouth eye K0.15, Low).

#### Numerical checks and balances

* Pleat-channel solver grid: n=40: 1.08226, n=80: 1.08229, n=160: 1.08233, n=320: 1.08232.
* Tapered-slot friction integral (3.9 L/s): n=100: 0.37992 Pa, n=300: 0.37949 Pa, n=600: 0.37940 Pa, n=2000: 0.37939 Pa.
* Make-up / rim mass balance residual 0.0e+00 (relative); gas energy balance residual 8.5e-14 W (as-drawn condensing states 1.9e-09 W); fan/system intersection residual 1.1e-08 Pa.
* Heat-pickup power-law fit P = 88.98 Q^0.634 W (Q in L/s): largest residual 0.57 % of the CFD value.
* Make-up calibration C per CFD run: T_Q3 1.281, T_Q5 1.323, T_Q7p5 1.341 (mean 1.315; upper 1.760).
* CFD inputs used (reviewed runs): energy imbalance T_Q3 +0.013 %, T_Q5 -0.017 %, T_Q7p5 -0.019 %; face-temperature drift over the averaging window 0.27 K, 0.06 K, 0.05 K; mesh refinement changes the 5 L/s face temperature by -0.3 K.

<!-- V2FINAL:END -->

### V2.11 Page export `results/page_data.json`

*Since the airflow fix the export holds the fixed geometry, with every series id below kept and new ones added;
`meta.changes_from_D3` lists what changed and the D3 export is `results/page_data_D3.json`.*

One JSON file for the design-review web page. Keys: `schema` (format of every series, units
conventions, basis definitions, and an index of every series by id), `meta` (generator, inputs, the
numerical checks), `headline` (the founder's questions answered in plain numbers, with basis) and
`series` (a flat list). Every series has `id`, `group`, `label`, `kind` (`xy`, `xy_band`, `points`,
`table`), `basis` (`calc`, `cfd`, `datasheet`, `estimate`), `data`, and either `x`/`y` with name and
unit or `columns` with key, label and unit. Groups: `system_curves` (V2 final clean, loaded, cold
bench; V1 path), `fan_curves` (catalog and installed at the relevant speeds), `operating_points`,
`dp_breakdown`, `noise_vs_flow` (nominal, low, high per fan), `exhaust_temperature` (model line, band,
pan 180 / 260 C, gas, CFD points), `humidity` (dew point and RH for 0.1 / 0.3 / 0.5 g/s, plain lid,
CFD glass, air changes, dome volumes), `runtime`, `v1_vs_v2`, `makeup_split` (with `final_cfd_exterior`
and `recirculation_effect`), `cartridge_variants` (lead 9.2 against lead 8.3, and the levers on the flat
cartridge), `reconciliation` (D2 script, radial variant) and `reconciliation_d3` (D3 script, baseline). The
as-drawn evidence is in `T_exh_as_drawn`, `T_exh_cfd_final`, `rh_exhaust_as_drawn_0.3g`,
`condensate_as_drawn_0.3g`, `dome_dew_short_circuit`, `dome_dp_cfd_final`, `final_cfd_exterior` and the
headline entry `final_cfd`. Every table row carries exactly the keys declared in its `columns` (null where
not applicable).

### V2.12 Independent review of the V2 final additions (23 Nov 2026)

Scope: `v2_final.py`, `spec_reconcile.py`, `v2_final_report.py`, `data/v2_final.json`, the new `fans.json`
entries, `tests/test_v2_final.py`, fig13-fig19 and `results/page_data.json`, against
docs/V2_lead_decisions.md sections 8 and 9, the spec draft sections 2.2, 2.3, 3, 5.1, 5.2, 6, the current
spec revision D3 (`docs/V2_design_spec.md`, edited in parallel at 08:50) and research/P01. No CFD solver
was run (two solver processes of another task were running); `cad/` and `docs/` were not touched. The
export in V2.10 and `results/` was produced from `analysis/cfd/final/final_results.json` as written at
09:15 UTC (8 of 9 planned cases; `final_Q4_band205` not run). That file is still being extended: re-run
`v2_final_report.py` and `make_figures.py fig13 ... fig19` when it changes.

**Ran.** Full test suite (101 before, 106 after; all pass), `v2_final_report.py`, `spec_reconcile.py`,
`make_figures.py` fig13-fig19 (looked at fig14, fig16, fig17 after the changes). An independent script
(own IAPWS-IF97 saturation pressure, own property, loss, fan and battery code, no model import)
recomputed 20 values of `page_data.json`; all agree within rounding (dome under-pressure Low / Medium,
make-up split, total system pressure, down-gap and clean-plenum elements, custom-wheel rpm, power and
noise, runtime, exhaust temperature, dew point, RH, the as-drawn condensing exhaust, the dew point at
the CFD recirculation share, the CBM-7530BF-150 end points in L/s and Pa, the V1 hole loss and jet
velocity, the 12 in dome volume). A schema check of `page_data.json` against its own `schema` key now
passes for all 81 series.

**Checked and sound.** Unit conversions of every new fan entry against P01 (1 CFM = 0.47195 L/s,
1 inH2O = 249.09 Pa, 1 mmH2O = 9.807 Pa; including P01's own 243 Pa correction for the BFB0712HH); the
K04 82 -> 80 mm fan-law scaling (Q x D^3, dp x D^2, P x D^5, noise +70 lg D: 45.75 dBA at 4,500 rpm);
the operating-point solver (highest-flow intersection = stable branch; `required_speed` monotone in
speed); noise arithmetic (fan law 50 lg N, duty law 1 + 10 lg Q + 20 lg dp, -3 dB for the backward-
curved wheel, +/-4 dB tolerance consistent with lead 9.3's "about 4 dB"); psychrometrics (Hyland-Wexler
equals IAPWS-IF97 to 0.01 % at 25 / 60 / 100 C; humidity ratio, RH and dew point by hand); the pleat-
channel lubrication factor (an independent BVP solve gives 1.0823 / 1.0417 for the flat pack and
1.3966 / 1.2348 for the radial pack, clean / media x2, as the model); the honeycomb (square-duct fRe
56.9, i.e. 28.45 mu L u / D_h^2, OFA 0.694, as spec 3.3); Idelchik perforated-plate and screen forms;
the make-up calibration (C = 1.323 at T_Q5 by hand); flow areas against spec 3.3 rows 16, 17, 22 and the
lead 9.2 slot (6.5 mm at r 42, 3.7 mm vertical at r 74); the gas energy balance; runtime and cooks
arithmetic; the D2 reproduction in `spec_reconcile`. The V1 conclusion follows: at 3 L/s the 16 holes
alone take 67 Pa of the blower's 91 Pa available at that flow, so the sealed V1 path reaches 3 L/s only
if the pad and the carbon sheet together cost less than about 12 Pa there (assumed 58 Pa).

**Defects found and fixed.**

1. (major) Down-gap flow area. The model used an annulus r 70.4-74.0 mm (16.3 cm2): 3.6 mm in from the
   basket's outside radius, ignoring the 0.35 mm wall and the two-layer flame-trap sleeve that its own
   data file places inside the band. The gap runs from the frame (r 70) to the sleeve: 2.93 mm clear,
   13.2 cm2. Down-gap + U-turn at Medium 7.8 -> 12.2 Pa (with item 3).
2. (major) Chimney-foot section. The clean-plenum velocity was taken through 6.5 mm at r 33, a height
   the honeycomb plug occupies; the flow turning up into the chimney passes between the pack top (z -21)
   and the honeycomb face (z -15.5): 5.5 mm at the chimney bore r 33.5 (spec row 29). 4.0 -> 5.4 Pa.
3. (minor) Laminar friction in the down-gap and both plenums was omitted although the slot and channel
   carry theirs; added, flow-weighted (about 1.3 Pa at Medium). Items 1-3 together: Medium 107.0 ->
   112.8 Pa, Low 77.2 -> 81.0, High 177.9 -> 189.0. The model now reproduces the D3 spec script to the
   rounding of its results file (`compare_d3`, 57 quantities, none beyond 2 %). Consequences: Medium
   4,578 rpm, 2.50 W, 46.1 dBA (was 4,496 rpm, 2.38 W, 45.7 dBA); the flat cartridge is now 5 Pa worse
   than the radial pack at Medium, not 1 Pa better; continuous Medium runtime 2.94 h (misses R16's 3 h
   even at the 80 % window); typical cooks 10.0 (was 10.6).
4. (major) Supersaturated exhaust treated as a physical state. `gas_state` let the vapour exceed
   saturation without condensing (the as-drawn RH series ran up to 175 %, the as-drawn exhaust 39 C).
   It now condenses to saturation with the latent heat in the gas: as drawn at Medium about 47 C,
   100 % RH, 0.016 g/s of condensate in the cartridge and fan path. The CFD's 32 C and 237 % RH are a
   dry, passive-scalar result and are now labelled as such. Design-intent states never condense.
5. (major, completeness) Exhaust recirculation not reported. The compiled final CFD has an `exterior`
   run (lead 8.8's fourth item): 72.7 % of the exhaust is drawn back into the fresh-air gap (74.6 % of
   the make-up air; make-up at 41 C). The founder's "where does the air come from" answer said room air
   only. Added `final_cfd_exterior`, `recirculation_balance` (dew point by vapour balance; exhaust
   temperature as an explicit upper bound) and the headline text: at the CFD share the design-intent
   Medium dew point would be 68 C instead of 47 C; a 25 % share alone could lift the exhaust to 88 C.
6. (minor) `page_data.json` violated its own schema: rows of `v1_vs_v2` and `v1_diagnosis` carried keys
   not declared in `columns` (sources, values, the V1 loss parts). Columns added, rows made dense (null
   where not applicable), and the export test now requires rows to carry exactly the declared keys.
7. (minor) Stale or wrong labels in the export: `sys_v2_loaded` quoted the radial pack's pleat factors
   (1.23 / 1.40) for the flat baseline (1.04 / 1.08); the wall-jet column said r 72 (baseline exit r 74);
   `meta.geometry` named section 8 only; the `cfd` basis called every CFD run "reviewed" (the final-
   geometry runs are compiled, not independently reviewed); the V1-vs-V2 mass row quoted D2's 1,078 g
   allocation (now read from the D3 results: 1,098 g, CAD v3); the final-CFD table was titled "Medium"
   but lists Low, High, leaky and 260 C cases; "fix studies" included the leaky seat.
8. (minor) Requirement check against superseded targets. It cited "docs/V2_design_spec.md 1.3" but used
   D2's R2 (<= 95 Pa) and treated Low/High noise as requirements; spec D3 has R2 <= 99 Pa at 4.0 L/s,
   Medium 45 dBA as the requirement (Low 41 / High 52 as goals), speed caps of 4,930 rpm (4.0 L/s) and
   4,690 rpm (3.65 L/s set-point) instead of 5,150, and new R29 (short-circuit <= 20 %) and R30
   (recirculation <= 10 %). Updated; the D3 set-point (3.65 L/s: 101 Pa, 4,316 rpm, 2.10 W, 44.8 dBA) is
   now reported. Fig14's R2 tick and fig15/fig16 reference lines updated (fig16 had the superseded
   "85 C continuous / 100 C excursion" instead of lead 9.4's 85 C step-up and 120 C rating).
9. (minor) The as-drawn heat refit on three final-CFD runs (3 / 4 / 6 L/s) declared a 3-7.5 L/s range;
   it now declares its own range, so the extrapolation flags are right.
10. (minor) Rim planes: all four seats were at z -66; D3 R20 (CAD v3) puts the 11 / 12 / 12.5 in planes
    at z -73.0 / -73.4 / -73.9. Dome volumes 3.5 / 4.4 / 5.1 / 5.7 L (12 in: 5.1 L against the CFD's 5.0).
11. (no numerical effect) `panhalo_model.K_perforated`: Idelchik's thick-plate term has l^8 in numerator
    and denominator; the code had l^7 in the denominator. Below 1e-4 relative at the plate thicknesses
    used (l/d 0.12), so the older `report.py` outputs were not regenerated.
12. The builder's summary quoted the BFB1012VH at "8.1 L/s max, 55 dBA at High", which matched neither
    its own README (7.8 L/s, 56 dBA) nor now (7.6 L/s, 56 dBA, after item 3).

**Not fixed; for the reader to weigh.**

* The flat cartridge's down-gap, U-turn and clean-plenum coefficients remain handbook estimates
  (x0.5 / x1.5: 105 / 121 Pa at Medium); the sleeve thickness (0.72 mm here, 0.6 mm drawn in spec row 33)
  moves Medium by about 0.5 Pa. Measure the cartridge on the filter rig before the fan RFQ.
* The recirculation numbers rest on one CFD run with the as-drawn 32 C exhaust (still air,
  axisymmetric, largest final initial residual 0.019); a hotter design-intent exhaust is more buoyant. The
  loop temperature is an upper bound, not a prediction.
* The gas-hob corners take the make-up air at 45 C in the energy balance but at room density in the
  make-up losses (dome pressure about 6 % low in that LOW-confidence case).
* The make-up calibration and the design-intent heat pickup still come from the older geometry; the
  as-drawn basis is not a design state but a symptom of the short-circuit.
* The 80 % energy window is the task's; the spec's 70 % user-visible window is reported alongside.
* The final-geometry CFD itself was not reviewed here; its numbers are quoted with its stated
  convergence.

## 1. Quick start

```bash
cd /home/user/panhalo/analysis/model
python3 -m pytest -q          # all tests (older model + V2 final)
python3 report.py             # results/summary.json, results/summary.md, refreshes this README
python3 v2_final_report.py    # V2 final results and results/page_data.json (section "V2 final")
python3 make_figures.py       # 19 PNG charts (200 dpi) in figs/   (about 1-2 min)
python3 make_figures.py fig02 fig10     # only some charts
```

```python
import panhalo_model as m

p   = m.load_params()                         # brief default; nested dict, SI units
p2  = m.load_params({"cartridge": {"media": "E10_glass", "pleat_depth_m": 0.030}},
                    preset="variant_B")       # preset first, then overrides
s   = m.System(p2)                            # cooking state: gas temperature from the thermal model
bd  = s.breakdown(5e-3)                       # 5 L/s: pressure loss by element + supporting numbers
fan = m.Fan("custom_bc80_target")
req = m.required_speed(fan, s, 5e-3)          # speed, power, stall flag for 5 L/s
op  = m.operating_point(fan, s, speed_rpm=4500)
n   = m.system_noise(fan, req, s, distance_m=0.5)
res = m.evaluate_config(p2)                   # low / normal / boost with the auto-selected fan
th  = m.thermal_steady(p2, 5e-3)              # gas, glass and tray temperatures, heat flows
tr  = m.transient_module(p2, soak="off")      # 15 min cook + 20 min heat-soak
```

## 2. Files

| File | Content |
|---|---|
| `panhalo_model.py` | The model (one module, about 1,750 lines) |
| `data/params_default.json` | Every geometric and physical parameter of the provisional architecture |
| `data/fans.json` | Fan curves and ratings (research/K04, corrected from research/P01 where cited) and the normalised curve shapes |
| `data/filter_media.json` | Filter-media grades: pressure drop at 5.3 cm/s, MPPS efficiency, thickness |
| `data/batteries.json` | Cell classes |
| `tests/test_model.py` | 68 pytest tests (4 added by the review) |
| `report.py` | Computes all summary tables; writes `results/` and the generated blocks below |
| `make_figures.py` | The charts in `figs/` |
| `results/summary.json`, `results/summary.md` | Machine-readable and readable results of the last `report.py` run |
| `v2_final.py` | V2 final configuration: `SystemV2Final`, make-up calibration, heat pickup and gas state, fans (power, noise band, operating points), battery, plain-lid moisture, V1 diagnosis |
| `data/v2_final.json` | Every V2 final dimension and assumption, each with its source (lead decisions 8, spec rows) |
| `spec_reconcile.py` | Re-runs the spec's sizing script with the D2 overrides in memory and compares it line by line |
| `v2_final_report.py` | Writes `results/v2_final.json`, `results/page_data.json`, `results/v2_final.md` and the V2.10 block |
| `tests/test_v2_final.py` | Tests of the V2 final code on the D3 configuration (hand calculations, limits, balances, export schema) |
| `data/v2_fix.json` | The fixed geometry (lead decisions 10 and 12, CAD V4), every value with its source; the baseline |
| `tests/test_v2_fix.py` | Tests of the fixed geometry: areas against CAD V4, cone and net media by hand, calibration and heat against the fix CFD, balances, speed-cap rule, page export |
| `results/v2_fix.md`, `results/v2_fix.json` | Results of the fixed geometry (plain language first); `results/page_data_D3.json` = the D3 page export, kept |

## 3. What the model says (short version)

The numbers are in section 12 (generated). In words:

1. **The provisional cartridge cannot be driven.** E11 glass-fibre media with a carbon layer in a
   92 mm disc with 20 mm x 3 mm pleats has about 700 cm2 of media. At 5 L/s the media runs at
   8.3 cm/s and the cartridge alone needs about 280 Pa; the whole system needs about 320 to 325 Pa
   (the fan-inlet loss depends on the fan's eye diameter). That is four times the 70 Pa cartridge
   budget assumed in research/K03 and twice the 150 Pa duty assumed in research/K04. Nothing that
   fits the puck reaches 5 L/s (custom wheel at its assumed 6,300 rpm limit: 4.4 L/s). Only the
   97 x 33 mm Delta BFB1012VH, whose web-checked 486 Pa shut-off is far above K04's recalled value,
   reaches 5.0 L/s, at full speed, 10.6 W and 65 dBA, left of its stall knee, in a frame that does
   not fit the puck (a bench tool).
2. **The carbon layer is the reason the pleats are coarse.** A carbon-loaded combi media is about
   1 mm thick, so at 3 mm pitch the pleat channels are under 1 mm wide and add 32 % to the media
   loss. Plain 0.4 mm media can be pleated at 2 to 2.5 mm pitch (fig12). Splitting carbon from the
   pleat pack, or accepting a coarser grade, is worth more than any fan change.
3. **Media area is the lever.** About 1,800 cm2 of plain E11 media (for example a 110 mm disc with
   30 mm x 2.5 mm pleats, or a 92 mm disc with 40 mm deep pleats) brings the cartridge to about 90 to
   105 Pa at 5 L/s. With the cheap losses removed (taller, more open intake band, bell-mouth fan inlet,
   8 mm exhaust slot) the system needs about 108 Pa without carbon and about 154 Pa with an 8 mm
   granular-carbon bed ("Variant B", fig02, fig10).
4. **The duty suits a small backward-curved wheel.** On Variant B the K04 design-target wheel
   (80 mm) reaches low and normal at about 3,700 and 5,000 rpm with about 1.4 and 3.4 W; boost
   stops at about 7 L/s at 6,300 rpm. Of the forward-curved scroll blowers, the 75 mm frames that
   fit the puck run out of pressure (Delta BFB0712HH: 3.6 L/s at full speed; Same Sky
   CBM-7530BF-160: normal at about 5,800 rpm, 7.5 W, 57 dBA, but only 5.2 L/s in boost). The
   97 x 33 mm Delta BFB1012VH covers all three modes (normal at 3,300 rpm, 4.6 W, 53 dBA, about 19 %
   wire-to-air) and is the natural bench and test-rig blower, not a product part.
5. **Noise follows the duty.** Bare-fan level at 1 m is about 42 / 49 / 54 dBA at low / normal /
   boost on Variant B, with a band of about -10 / +8 dB. The 45 dBA target at normal is not met by
   the bare-fan estimate. It comes within 1 dB at 4 L/s (120 Pa, 46 dBA) or at 5 L/s without the
   carbon bed (109 Pa, 46 dBA); otherwise it relies on the installation credit that K04 estimates
   (about -6 dB for a contained inlet and a lined exhaust).
6. **Containment is not the constraint.** The dome under-pressure is 3.5 / 9 / 21 Pa against a
   buoyant stack head of 0.1 to 0.2 Pa. About two thirds of the make-up air takes the air-wash path.
7. **Temperatures are moderate on electric and induction, not on gas.** 53 to 75 C at the filter
   and 80 to 93 C mean glass over an empty 230 C pan. With 90 C make-up air (gas-burner plume) the
   filter sees more than 100 C. With the fan off over a hot pan the tray reaches about 155 C.
8. **One 18650 cell is enough** for about 11 twelve-minute cooks at normal on Variant B with the
   target wheel; the Delta BFB1012VH scroll blower at the same duty gives about 8.

## 4. Conventions

* SI units inside the module. Parameter keys carry a suffix when they are not SI
  (`_C`, `_Lps`, `_gps`, `_rpm`, `_mm` in the fan file).
* **Q_ref** (all "L/s" figures unless stated) is the exhaust flow referred to room air
  (25 C, 50 % RH, 1.177 kg/m3). It is a mass flow in disguise: m = rho_room x Q_ref.
  Each element is evaluated with its local density and viscosity, so the hot volume flow at
  the filter and fan ("hot gas L/s") is 15 to 25 % larger.
* Pressure losses are total-pressure losses: sum of K x (rho V^2 / 2), with V the local velocity
  named for each element.
* "Cooking state" = pan floor 230 C, wall 180 C, 0.3 g/s vapour, gas temperature from the thermal
  model. "Cold" = everything at room temperature (bench test): `System(p, thermal="cold")`.
* The fan handles the hot humid gas: pressure and shaft power scale with gas density.

## 5. Equations and sources

### 5.1 Flow network (`inlet_split`, `System.breakdown`)

| Element | Model | Source |
|---|---|---|
| Rim leak | Orifice m = Cd A sqrt(2 rho dp), Cd = 0.61 (default). Option `rim_leak.model = "slot"`: dp = 12 mu L V / h^2 + K (rho V^2 / 2), K = 1.5 | Orifice equation; plane Poiseuille flow |
| Air-wash path | Entry gap K = 0.5 on the gap velocity; turn into the annulus K = 1.0; annulus friction f L / D_h with D_h = 2 x gap, f = max(96/Re, 0.316 Re^-0.25); turn on the flange K = 1.0 on the slot-inlet velocity; radial slot friction = max(6 mu Q ln(r2/r1) / (pi h^3), Blasius integral); exit K = 1.0 on the slot-exit velocity | Idelchik, Handbook of Hydraulic Resistance (entrances, elbows); radial Poiseuille flow |
| Parallel split | Solve dp_rim such that m_leak(dp_rim) + m_airwash(dp_rim - dp_stack) = m_total, with dp_stack = (rho_in - rho_dome) g H between the rim and the slot. With m_total = 0 this gives the fan-off chimney flow | Mass conservation; hydrostatics |
| Perforated intake band | zeta = [0.5 (1-f)^0.75 + tau (1-f)^1.375 + (1-f)^2 + lambda l/d] / f^2 on the approach velocity, tau(l/d) per Idelchik; reduces to [0.707 (1-f)^0.375 + 1 - f]^2 / f^2 for a thin plate. Plus K = 1.0 for the turn inside the basket | Idelchik, Diagrams 8-1 and 8-3 |
| Grease mesh | Per layer zeta = k_Re [1.3 (1-f) + (1/f - 1)^2]; for Re < 50: 22/Re + quadratic term; Re on wire diameter and open-area velocity. Flooding check v_max = 0.107 sqrt((rho_oil - rho)/rho) | Idelchik, Diagram 8-6; Wieghardt (1953) as cross-check; Souders-Brown form via research/K03 |
| Pleated media | dp = dp_ref (v_media / 5.3 cm/s) (mu(T) / mu_ref) x loading multiplier, v_media = Q_hot / A_media | Darcy flow through fibrous media; flat-sheet test velocity of EN 1822-3 / ISO 29463-3 |
| Pleat geometry | Disc: A = A_face x 2 s / pitch, s = sqrt(depth^2 + (pitch/2)^2). Cylinder: n = pi D_i / pitch, A = 2 n s H. Feasible only if pitch > 2 x media thickness | Geometry |
| Pleat channels | 1-D lubrication model: channel flow per flank q = -(w^3 / 24 mu) dp/dx, flux through the media (p_up - p_down) / R_m, V-shaped channels of width (pitch - 2 t)(1 - x/L) and (pitch - 2 t) x/L. Linear problem solved by finite differences; gives a factor >= 1 on the media loss. Plus contraction/expansion [0.5 (1-s)^0.75 + (1-s)^2] on the channel-mouth velocity | Model written for this package; verified against the closed-form solution for parallel channels (test) |
| Loading | Multiplier 1 + (m / m_double)^n on the media term, m = collected mass per media area | Placeholder form |
| Carbon, granular bed | Ergun: dp/L = 150 mu (1-e)^2 v / (e^3 d^2) + 1.75 rho (1-e) v^2 / (e^3 d), d = sphericity x granule diameter | Ergun (1952); checked against Geankoplis, Example 3.1-4 |
| Carbon, combi media | Extra dp_ref (default 8 Pa at 5.3 cm/s), linear in velocity; adds 0.63 mm to the media thickness | Placeholder |
| Carbon removal | eta = (1 - bypass)(1 - exp(-NTU)), NTU = k_m a L / v, a = 6 (1-e) / (psi d), Sh = k_m d / D = 2 + 1.1 Sc^(1/3) Re^0.6 | Wakao and Funazkri (1978) |
| Fan inlet | K_eye on the eye velocity (0.5 sharp, 0.1 bell-mouth) + K = 1.0 on the "curtain" velocity Q / (pi d_eye gap) | Idelchik (entrances) |
| Exhaust slot | K = 1.5 (sharp entry 0.5 + exit 1.0) on the slot velocity, slot area x open fraction 0.85 | Idelchik |
| Temperature | Every element uses rho(T, humidity) and mu(T) (Sutherland). At fixed mass flow inertial losses scale with 1/rho and viscous losses with mu/rho | Ideal gas; Sutherland law |

The carbon efficiency is the **initial efficiency for a well-adsorbed vapour on fresh carbon**. It
ignores pore diffusion, capacity, humidity and competitive adsorption. Beds shallower than about
five granule diameters (`flag_shallow`) and Reynolds numbers below 3 (`flag_low_Re`) are outside the
range of the correlation; both flags are set for the combi media.

### 5.2 Fans (`Fan`, `operating_point`, `required_speed`, `select_fan`, `fan_sizing`)

* Curve at rated speed from `data/fans.json`, linear interpolation.
* Affinity laws: Q ~ N, dp ~ N^2 rho, shaft power ~ N^3 rho.
* Operating point: highest-flow intersection of fan pressure (at the hot-gas volume flow and
  density) with the system curve; the number of intersections is returned.
* Electrical power: P = P_fixed + (P_rated - P_fixed) s^3 (rho / 1.2) g(phi). g is a normalised
  power-versus-flow shape (forward-curved: rising linearly from 0.55 at shut-off to 1 at free
  air; backward-curved: peaking near 85 % of free air). P_fixed = 0.15 W. These shapes are
  assumptions; the resulting wire-to-air efficiency is reported so it can be judged (3 to 20 % for
  the scroll blowers, 10 to 19 % for the off-the-shelf backward-curved fan, 23 to 26 % for the
  target wheel, in line with K04).
* Stall flag: operating flow below `stall_q_frac` x free-air flow at that speed (0.35 for
  forward-curved, 0.20 for backward-curved), or left of an interior pressure maximum if the
  curve has one.
* `fan_sizing`: tip speed u = sqrt(2 dp / (rho psi)), diameter for a given speed, specific speed.

### 5.3 Noise (`fan_noise`, `system_noise`, `duty_noise`, `ashrae_fan_lwa`, `flow_noise_lw`)

* **Fan law.** L(N) = L_catalog + 50 log10(N / N_rated). Small fans measure 40 to 60 on the speed
  term. The nominal value is the bare fan at 1 m in free field (catalog convention).
* **Band.** Exponent 40 to 60, +/-3 dB catalog tolerance, installation effect from -6 dB (inlet side
  contained by the filter and dome plus a lined exhaust, K04 section 10.4) to +5 dB (untreated
  housing, inlet distortion, structure-borne noise), +5 dB when the stall flag is set.
* **Distance.** Free-field point source: L(r) = L(1 m) - 20 log10(r). 0.5 m is +6 dB.
  A hard table adds about 3 dB and a reverberant kitchen 2 to 4 dB more (K04); not included.
* **Duty law (cross-check).** L_p(1 m) = L_s + 10 log Q[m3/s] + 20 log dp[Pa] - 11, L_s = 42 dB(A)
  (K04's fit to free-field catalog ratings of scroll blowers, LpA = 1 + 10 lg Q[L/s] + 20 lg dp;
  the Delta blowers in the fan table give 40 to 43). Catalog levels are free-field (spherical,
  L_W = L_p + 11 dB at 1 m); over a table add 3 dB.
* **ASHRAE specific sound power (cross-check).** Per octave band L_w = K_w + 10 log Q[m3/s] +
  20 log P[kPa] (+ blade-frequency increment), K_w = the I-P handbook table (as recalled in K04)
  + 45.33 dB, A-weighted and summed, inlet + outlet (+3 dB). Built on large fans: a lower bound here.
* **Flow noise.** L_w = 10 + 60 log v + 30 log zeta + 10 log S (VDI 2081 form) for the band, exhaust
  slot, air-wash slot and rim leak, +/-8 dB. Negligible in V2 (velocities of 2 to 4 m/s).
* **Sum.** Energetic sum of incoherent sources.

### 5.4 Thermal and moisture (`thermal_steady`, `fan_off_state`, `transient_module`, `moist_state`)

* **Nodes.** Well-mixed dome gas (= gas at the filter), mean inner glass, lower module (tray and
  basket). Pan floor and wall temperatures are prescribed.
* **Radiation.** Four gray-diffuse surfaces (floor, wall, glass, module) solved by radiosity. View
  factors from the floor and the wall by Monte-Carlo ray casting (300,000 rays, fixed seed), the
  rest by reciprocity and closure. Emissivities 0.8 / 0.9 / 0.3 (pan / glass / stainless), as in
  the CFD case.
* **Convection.** Hot plate facing up: Nu = 0.54 Ra^1/4 (0.15 Ra^1/3 above Ra = 1e7); vertical
  plate: Nu = 0.59 Ra^1/4; laminar forced plate: Nu = 0.664 Re^1/2 Pr^1/3; combined as
  (h_n^3 + h_f^3)^(1/3) (McAdams; Incropera and DeWitt).
* **Glass.** Net radiation absorbed = h_in A (T_glass - T_film) + A (T_glass - T_room) / (t/k + 1/h_ext).
  Without air-wash h_in = 6 W/m2K and T_film = T_gas. With air-wash h_in = 12 W/m2K at 4 L/s of
  wash air (scaled with the square root of the flow) and T_film = T_gas - 0.5 (T_gas - T_makeup).
  The two air-wash numbers are placeholders to be calibrated with the CFD.
* **Vapour.** Evaporated water enters at 100 C; its sensible heat is added to the gas.
* **Psychrometrics.** Saturation pressure by Hyland-Wexler (ASHRAE Fundamentals), humidity ratio
  w = 0.622 p_v / (p - p_v), dew point by numerical inversion. `fog_on_mixing` tests whether the
  straight mixing line between exhaust and room air crosses saturation.
* **Fan off.** Fixed point between the buoyancy-driven chimney flow of the inlet network and the
  energy balance.
* **Transient.** Three lumped nodes (lower module, upper housing, battery) with the gas and
  radiative-equilibrium temperatures tabulated from the steady model against pan temperature.
  The pan cools exponentially (time constant 20 min) after the burner is turned off.

### 5.5 Plume and containment (`plume_flow_vdi`, `plume_flow_mtt`, `stack_head`, ...)

* q = k Phi^(1/3) (z + 1.26 D)^(5/3), k = 0.005 (m3/s, W, m): ASHRAE Handbook - HVAC Applications
  (kitchen ventilation); VDI 2052 uses the same k (18 in m^(4/3) W^(-1/3) h^-1) with an offset of
  1.7 D (`offset=1.7`).
* Morton, Taylor and Turner (1956) point source: Q = (6a/5)(9a/10)^(1/3) pi^(2/3) B^(1/3) z^(5/3),
  B = g Phi / (rho cp T). With a = 0.13 it reproduces k = 0.005 within 3 % (test).
* Stack head dp = (rho_room - rho_gas) g h; densimetric velocity sqrt(2 dp / rho_room);
  `min_flow_for_top_inflow` finds the exhaust flow at which the under-pressure at the air-wash
  slot falls to zero; `steam_burst_capacity_gps` is the evaporation rate whose steam volume equals
  the exhaust flow.

### 5.6 Battery (`battery_runtime`)

Runtime = V_nom x Ah x usable fraction x end-of-life fraction / (P_load / eta_converter + I^2 R).
Defaults: usable 85 %, converter 88 %, electronics 0.15 W, 12-minute cooks.

## 6. Assumptions and limits

* Steady, one-dimensional, well-mixed. The model cannot say whether the wash jet stays attached,
  whether fumes short-circuit from the slot to the band, or how well smoke is captured. Those are
  CFD and test questions.
* The loss coefficients of the air-wash path set the dome under-pressure. Changing the flange-turn
  coefficient from 0.6 to 1.4 moves it from 8.2 to 10.4 Pa at 5 L/s; research/K03, with sharper
  corners and a 2 cm2 rim leak, obtains about 15 Pa. Calibrate against the CFD.
* The perforated-band formula is the fully turbulent one. Hole Reynolds numbers are about 500; in
  that range the handbook correction lowers the coefficient by up to about 25 %, so the band loss is
  conservative.
* Mesh, band, fan-inlet and exhaust losses assume clean, dry surfaces.
* The thermal model is for electric and induction hobs. On gas the make-up air and the outside of
  the glass sit in the burner plume; only the make-up temperature can be changed (`gas_hob` preset).
* The empty 230 C pan is the hot extreme for a given pan temperature. Food at 100 C on 60 % of
  the floor lowers the filter temperature by about 7 K and the glass by about 18 K at 5 L/s.
* Moisture results are steady state. A cold cartridge condenses during warm-up.
* Noise: nothing here is a measurement; tonal content, motor noise and resonances of the dome are
  not modelled.
* The transient thermal network uses pre-CAD guesses for masses and conductances.

## 7. Parameters

Change a value in `data/params_default.json`, or pass a nested override:
`m.load_params({"airwash": {"slot_h_m": 0.005}, "pan": {"T_floor_C": 260}})`.

Presets (`m.load_params(preset=...)`, may be combined in a list):

| Preset | Effect |
|---|---|
| `variant_B` | 110 mm disc, 30 x 2.5 mm pleats of plain E11 media, separate 8 mm bed of 3 mm carbon pellets on 85 cm2, intake band 25 mm at 50 % open, bell-mouth fan inlet with a 15 mm plenum gap, 8 mm exhaust slot at r = 60 mm. An illustration of what the model says is needed; it is not part of the brief |
| `merv15` | The brief's alternative media (MERV 15 class) |
| `scheme_R` | No air-wash; all make-up air through a 16 cm2 rim gap |
| `cfd_like` | Geometry as meshed in `analysis/cfd`: no entry gap above the annulus, rim leak as a 0.75 mm x 4 mm slot |
| `gas_hob` | Make-up air at 90 C |

To use another fan, add an entry to `data/fans.json` with a `curve` (see `_meta.how_to_replace`).
To use another media grade, add an entry to `data/filter_media.json` and set `cartridge.media`.

Defaults (generated from `data/params_default.json`):

<!-- PARAMS:BEGIN -->

| parameter | default | note |
|---|---|---|
| `ambient.T_C` | 25.0 |  |
| `ambient.p_Pa` | 101325.0 |  |
| `ambient.RH` | 0.5 |  |
| `ambient.T_makeup_C` | null | null = room air. On a gas hob the make-up air is drawn from the burner plume (research/K03: 60-125 C, LOW confidence) - use preset 'gas_hob'. |
| `modes_Lps.low` | 3.0 |  |
| `modes_Lps.normal` | 5.0 |  |
| `modes_Lps.boost` | 7.5 |  |
| `pan.r_floor_m` | 0.12 |  |
| `pan.r_rim_m` | 0.14 |  |
| `pan.height_m` | 0.05 |  |
| `pan.T_floor_C` | 230.0 |  |
| `pan.T_wall_C` | 180.0 |  |
| `pan.emissivity` | 0.8 | 0.80 matches the CFD case (eps_pan). Seasoned cast iron / carbon steel / dark non-stick 0.8-0.95; bright stainless 0.2-0.4. |
| `pan.food_cover_frac` | 0.0 |  |
| `pan.T_food_C` | 100.0 |  |
| `pan.food_emissivity` | 0.95 |  |
| `pan.h_enhance` | 1.0 |  |
| `pan.evap_gps` | 0.3 |  |
| `pan.T_vapour_C` | 100.0 |  |
| `pan.cooldown_tau_s` | 1200.0 |  |
| `dome.rise_m` | 0.065 |  |
| `dome.r_hole_m` | 0.052 |  |
| `dome.r_flat_m` | 0.066 |  |
| `dome.profile_exp` | 2.0 |  |
| `dome.glass_t_m` | 0.004 |  |
| `dome.glass_k_WmK` | 1.0 |  |
| `dome.glass_emissivity` | 0.9 |  |
| `dome.h_ext_Wm2K` | 12.0 |  |
| `dome.h_in_natural_Wm2K` | 6.0 |  |
| `dome.h_in_airwash_Wm2K` | 12.0 | PLACEHOLDER (12 W/m2K at 4 L/s air-wash, scaled with sqrt(flow)): laminar/transitional wall-jet estimate. Calibrate against CFD. |
| `dome.h_in_airwash_ref_Lps` | 4.0 |  |
| `dome.airwash_film_effectiveness` | 0.5 | PLACEHOLDER (0.5): area-mean cooling effectiveness of the air-wash wall jet on the glass. Calibrate against the CFD glass temperature. |
| `basket.r_outer_m` | 0.045 |  |
| `basket.r_inner_m` | 0.044 | Geometry record only (wall thickness 1 mm); the model uses r_outer for the band approach area. |
| `basket.drop_m` | 0.05 |  |
| `basket.emissivity` | 0.3 |  |
| `basket.band_height_m` | 0.015 |  |
| `basket.band_open_frac` | 0.4 |  |
| `basket.band_hole_d_m` | 0.003 |  |
| `basket.band_sheet_t_m` | 0.0006 |  |
| `basket.K_turn_inside` | 1.0 |  |
| `basket.cart_gap_m` | 0.016 | Geometry record only: height of the cartridge inlet face above the tray (the CFD outlet). Not used by the 1-D model. |
| `basket.r_cart_face_m` | 0.042 |  |
| `basket.hA_gas_WK` | 0.35 |  |
| `airwash.enabled` | true |  |
| `airwash.entry_gap_h_m` | 0.006 | PLACEHOLDER geometry of the gap between the upper housing and the glass (not yet in CAD). The CFD case has no entry gap: use preset 'cfd_like'. |
| `airwash.entry_r_m` | 0.058 | PLACEHOLDER geometry of the gap between the upper housing and the glass (not yet in CAD). The CFD case has no entry gap: use preset 'cfd_like'. |
| `airwash.K_entry` | 0.5 |  |
| `airwash.K_turn_in` | 1.0 |  |
| `airwash.annulus_len_m` | 0.014 |  |
| `airwash.K_turn_out` | 1.0 | PLACEHOLDER (1.0, range 0.6-1.4): 90-degree turn on the deflector flange referenced to the slot-inlet velocity at r_hole. Calibrate against CFD dome under-pressure. |
| `airwash.slot_h_m` | 0.004 |  |
| `airwash.r_flange_m` | 0.064 |  |
| `airwash.flange_t_m` | 0.001 |  |
| `airwash.K_exit` | 1.0 |  |
| `rim_leak.gap_h_m` | 0.00075 |  |
| `rim_leak.circumference_m` | 0.88 |  |
| `rim_leak.Cd` | 0.61 |  |
| `rim_leak.model` | "orifice" | 'orifice' (Cd*A, default per brief) or 'slot' (laminar Poiseuille land + minor losses; matches the CFD geometry lift=0.75 mm, land=4 mm). |
| `rim_leak.land_m` | 0.004 |  |
| `rim_leak.K_slot_minor` | 1.5 |  |
| `scheme` | "T" |  |
| `scheme_R.rim_area_m2` | 0.0016 |  |
| `scheme_R.Cd` | 0.61 |  |
| `mesh_pad.n_layers` | 3 | PLACEHOLDER mesh (20 mesh x 0.25 mm wire, 3 layers) - replace with the selected grease mesh. |
| `mesh_pad.wire_d_m` | 0.00025 | PLACEHOLDER mesh (20 mesh x 0.25 mm wire, 3 layers) - replace with the selected grease mesh. |
| `mesh_pad.mesh_per_inch` | 20.0 | PLACEHOLDER mesh (20 mesh x 0.25 mm wire, 3 layers) - replace with the selected grease mesh. |
| `mesh_pad.face_area_m2` | null | PLACEHOLDER mesh (20 mesh x 0.25 mm wire, 3 layers) - replace with the selected grease mesh. |
| `mesh_pad.K_per_layer_override` | null | PLACEHOLDER mesh (20 mesh x 0.25 mm wire, 3 layers) - replace with the selected grease mesh. |
| `mesh_pad.oil_density_kgm3` | 900.0 | PLACEHOLDER mesh (20 mesh x 0.25 mm wire, 3 layers) - replace with the selected grease mesh. |
| `cartridge.type` | "disc" |  |
| `cartridge.diameter_m` | 0.092 |  |
| `cartridge.frame_margin_m` | 0.003 |  |
| `cartridge.pleat_depth_m` | 0.02 |  |
| `cartridge.pleat_pitch_m` | 0.003 |  |
| `cartridge.usable_frac` | 0.9 |  |
| `cartridge.tip_width_m` | 0.0002 |  |
| `cartridge.cyl_od_m` | 0.088 |  |
| `cartridge.cyl_height_m` | 0.04 |  |
| `cartridge.media` | "E11_glass" |  |
| `cartridge.loading_gm2` | 0.0 |  |
| `cartridge.loading_double_gm2` | 10.0 | PLACEHOLDER (10 g/m2; plausible range 3-30): areal grease/smoke mass at which media dP doubles. Needs a loading test. |
| `cartridge.loading_exponent` | 1.0 |  |
| `carbon.mode` | "combi" |  |
| `carbon.combi_areal_mass_kgm2` | 0.2 | PLACEHOLDER combi-media properties (TODO R06): 200 g/m2 carbon, 0.4 mm granules, +8 Pa at 5.3 cm/s, 10 % bypass. |
| `carbon.combi_bulk_density_kgm3` | 420.0 | PLACEHOLDER combi-media properties (TODO R06): 200 g/m2 carbon, 0.4 mm granules, +8 Pa at 5.3 cm/s, 10 % bypass. |
| `carbon.combi_granule_d_m` | 0.0004 | PLACEHOLDER combi-media properties (TODO R06): 200 g/m2 carbon, 0.4 mm granules, +8 Pa at 5.3 cm/s, 10 % bypass. |
| `carbon.combi_void` | 0.45 | PLACEHOLDER combi-media properties (TODO R06): 200 g/m2 carbon, 0.4 mm granules, +8 Pa at 5.3 cm/s, 10 % bypass. |
| `carbon.combi_dp_ref_Pa` | 8.0 | PLACEHOLDER combi-media properties (TODO R06): 200 g/m2 carbon, 0.4 mm granules, +8 Pa at 5.3 cm/s, 10 % bypass. |
| `carbon.combi_scrim_t_m` | 0.00015 | PLACEHOLDER combi-media properties (TODO R06): 200 g/m2 carbon, 0.4 mm granules, +8 Pa at 5.3 cm/s, 10 % bypass. |
| `carbon.combi_bypass_frac` | 0.1 | PLACEHOLDER combi-media properties (TODO R06): 200 g/m2 carbon, 0.4 mm granules, +8 Pa at 5.3 cm/s, 10 % bypass. |
| `carbon.bed_granule_d_m` | 0.002 |  |
| `carbon.bed_void` | 0.4 |  |
| `carbon.bed_sphericity` | 0.75 |  |
| `carbon.bed_depth_m` | 0.01 |  |
| `carbon.bed_face_area_m2` | null |  |
| `carbon.bed_bulk_density_kgm3` | 480.0 |  |
| `carbon.bed_bypass_frac` | 0.0 |  |
| `carbon.D_ab_25C_m2s` | 8e-06 |  |
| `fan_inlet.eye_d_m` | 0.05 | PLACEHOLDER geometry (50 mm eye, 10 mm plenum gap) - depends on the selected blower. |
| `fan_inlet.plenum_gap_m` | 0.01 | PLACEHOLDER geometry (50 mm eye, 10 mm plenum gap) - depends on the selected blower. |
| `fan_inlet.K_eye` | 0.5 | PLACEHOLDER geometry (50 mm eye, 10 mm plenum gap) - depends on the selected blower. |
| `fan_inlet.K_curtain` | 1.0 | PLACEHOLDER geometry (50 mm eye, 10 mm plenum gap) - depends on the selected blower. |
| `exhaust.slot_h_m` | 0.005 |  |
| `exhaust.slot_r_m` | 0.054 |  |
| `exhaust.open_frac` | 0.85 |  |
| `exhaust.K_slot` | 1.5 |  |
| `exhaust.grille_open_frac` | null |  |
| `fan.id` | "auto" | 'auto' = pick with select_fan(): quietest candidate that reaches the normal mode, else the one with the highest flow at rated speed. |
| `fan.P_fixed_W` | 0.15 |  |
| `fan.install_noise_dB` | 0.0 |  |
| `electronics.standby_W` | 0.15 |  |
| `electronics.boost_eff` | 0.88 |  |
| `battery.id` | "liion_18650_3000" |  |
| `battery.usable_frac` | 0.85 |  |
| `battery.eol_frac` | 0.8 | Capacity fraction of an aged cell; evaluate_mode() reports the end-of-life runtime with it. |
| `battery.session_min` | 12.0 |  |
| `module_thermal.C_lower_JK` | 120.0 | PLACEHOLDER lumped capacities/conductances (pre-CAD estimates). Update from CAD masses and contact areas. |
| `module_thermal.C_upper_JK` | 250.0 | PLACEHOLDER lumped capacities/conductances (pre-CAD estimates). Update from CAD masses and contact areas. |
| `module_thermal.G_lower_upper_WK` | 0.08 | PLACEHOLDER lumped capacities/conductances (pre-CAD estimates). Update from CAD masses and contact areas. |
| `module_thermal.hA_upper_gas_on_WK` | 0.3 | PLACEHOLDER lumped capacities/conductances (pre-CAD estimates). Update from CAD masses and contact areas. |
| `module_thermal.hA_upper_gas_off_WK` | 0.09 | PLACEHOLDER lumped capacities/conductances (pre-CAD estimates). Update from CAD masses and contact areas. |
| `module_thermal.hA_upper_amb_WK` | 0.35 | PLACEHOLDER lumped capacities/conductances (pre-CAD estimates). Update from CAD masses and contact areas. |
| `module_thermal.G_upper_batt_WK` | 0.15 | PLACEHOLDER lumped capacities/conductances (pre-CAD estimates). Update from CAD masses and contact areas. |
| `module_thermal.G_batt_amb_WK` | 0.05 | PLACEHOLDER lumped capacities/conductances (pre-CAD estimates). Update from CAD masses and contact areas. |
| `module_thermal.heat_electronics_W` | 0.6 | PLACEHOLDER lumped capacities/conductances (pre-CAD estimates). Update from CAD masses and contact areas. |
| `module_thermal.heat_batt_W` | 0.08 | PLACEHOLDER lumped capacities/conductances (pre-CAD estimates). Update from CAD masses and contact areas. |
| `module_thermal.T_batt_limit_discharge_C` | 60.0 | PLACEHOLDER lumped capacities/conductances (pre-CAD estimates). Update from CAD masses and contact areas. |
| `module_thermal.T_batt_limit_charge_C` | 45.0 | PLACEHOLDER lumped capacities/conductances (pre-CAD estimates). Update from CAD masses and contact areas. |
| `module_thermal.C_batt_JK` | 45.0 | PLACEHOLDER lumped capacities/conductances (pre-CAD estimates). Update from CAD masses and contact areas. |
| `cooking.pm_fine_emission_mg_min` | 10.0 | Design number from research/K03 table 2.9 (10 mg/min fine smoke nominal, 100 mg/min worst case; confidence LOW-MED). |
| `cooking.coarse_grease_mg_min` | 10.0 | research/K03 table 2.9: coarse grease aerosol (1-20 um) reaching the intake, 10 mg/min nominal, 100 mg/min worst case (LOW confidence). Used for the grease load on the mesh per cook. |
| `cooking.voc_mg_min` | 6.0 | research/K03 table 2.9: 6 mg/min adsorbable organic vapour nominal (50 mg/min worst case; LOW confidence). |
| `cooking.session_min` | 12.0 |  |
| `cooking.phi_conv_open_W` | 250.0 | research/K03: equivalent convective plume power of the open 28 cm pan, 250 W electric/induction (400 W worst), 1.0-2.4 kW on gas. |
| `cooking.phi_conv_gas_W` | 1500.0 |  |
| `cooking.carbon_capacity_frac` | 0.1 | PLACEHOLDER (0.10 g/g): working capacity of activated carbon for cooking VOC at high humidity; 0.05-0.25 plausible. |

<!-- PARAMS:END -->

## 8. Placeholders and TODO (everything that awaits research data or a measurement)

| # | Item | Where | Current value | What replaces it |
|---|---|---|---|---|
| 1 | Fan P-Q curves, power, noise | `data/fans.json` | End points of Delta BFB0712HH-AF00, BFB1012VH-AF00 and Same Sky CBM-7530BF-160-540-22 from datasheets seen in research/P01 (the Same Sky shut-off and noise only partly confirmed; the HH power still recalled); all other fans are K04 recall. All curves are a generic shape between free air and shut-off; expect 15-25 % mid-range error. The K04 "EH" entry is a fan-law extrapolation and is excluded from selection | Digitised datasheet curves or a bench P-Q measurement. `research/R04_fans.md` named in the brief does not exist; K04 and P01 were used |
| 2 | Custom 80 mm backward-curved wheel | `data/fans.json`, `custom_bc80_target` | K04 design target, not data. Power back-calculated to K04's 2.9 W at 5 L/s / 150 Pa; maximum speed 1.4 x 4,500 rpm assumed | Measured curve of the printed prototype wheel |
| 3 | Fan power-versus-flow shape, stall knee (35 % / 20 % of free air), +5 dB in stall | `data/fans.json` shapes, `fan_noise` | Assumptions | Datasheet power curve; measured noise against throttling |
| 4 | Filter media dP and efficiency | `data/filter_media.json` | Representative: one quality factor 0.026 1/Pa for all glass grades; electret and ePTFE entries are guesses. `research/R06_particulate_filters.md` does not exist | Supplier datasheets (dP at 5.3 cm/s, MPPS efficiency, thickness, temperature limit) |
| 5 | Efficiency versus velocity exponent (0.35) | `data/filter_media.json` | Assumption | Supplier curve |
| 6 | Combi-media properties: 200 g/m2 carbon, 0.4 mm granules, +8 Pa at 5.3 cm/s, 0.63 mm extra thickness, 10 % bypass | `carbon.combi_*` | Placeholder | Supplier datasheet of a real combi media |
| 7 | Loading constant: media dP doubles at 10 g/m2 | `cartridge.loading_double_gm2` | Placeholder (plausible 3-30) | Loading test with cooking fume |
| 8 | Carbon working capacity 10 % by mass | `cooking.carbon_capacity_frac` | Placeholder (0.05-0.25) | Breakthrough test at cooking humidity |
| 9 | Odorant diffusivity 8e-6 m2/s; granule sphericity 0.75; bed void 0.40 | `carbon.*` | Typical values | Selected carbon grade |
| 10 | Emission rates: fine smoke 10 mg/min, vapour 6 mg/min, evaporation 0.3 g/s | `cooking.*`, `pan.evap_gps` | research/K03 design numbers, low to medium confidence | Measurements on the prototype |
| 11 | Air-wash film effectiveness 0.5 and wall-jet h 12 W/m2K | `dome.*` | Placeholder | CFD glass temperature |
| 12 | Loss coefficients of the air-wash path (0.5 / 1.0 / 1.0 / 1.0) and of the basket turn | `airwash.K_*`, `basket.K_turn_inside` | Handbook values for sharp geometry | CFD dome under-pressure and split; bench manometer |
| 13 | Entry gap between the upper housing and the glass (6 mm at r = 58 mm) | `airwash.entry_*` | Not in CAD yet | CAD |
| 14 | Rim leak 0.75 mm x 0.88 m as an orifice | `rim_leak.*` | Brief value; research/K03 suggests 2 cm2 nominal, 6-10 cm2 worst case | Leak test on real pans |
| 15 | Grease mesh: 3 layers of 20-mesh, 0.25 mm wire, on the basket cross-section | `mesh_pad.*` | Placeholder | Selected mesh |
| 16 | Fan-inlet geometry (plenum gap 10 mm, sharp eye) and exhaust open fraction 0.85 | `fan_inlet.*`, `exhaust.*` | Placeholder | CAD |
| 17 | Module thermal network (heat capacities, conductances, heat sources) | `module_thermal.*` | Pre-CAD guesses | CAD masses and contact areas; thermocouple test |
| 18 | Module-to-gas conductance 0.35 W/K | `basket.hA_gas_WK` | Estimate | CFD or test |
| 19 | Make-up air temperature on gas (90 C in the `gas_hob` preset) | `ambient.T_makeup_C` | research/K03, low confidence | Thermal survey on a gas hob |
| 20 | Cell data | `data/batteries.json` | Generic cell classes; temperature windows of the 30Q and 35E classes from research/P03 | Datasheet of the selected cell (capacity, internal resistance) |
| 21 | ASHRAE specific sound power table; VDI 2081-type flow-noise constant | `_KW`, `flow_noise_lw` | Written from memory of the handbooks | Check against the printed tables |
| 22 | Low-Reynolds correction of the perforated-plate coefficient | `K_perforated` | Not implemented (result conservative by up to about 25 %) | Idelchik Diagram 8-5 |
| 23 | V1 losses | `V1_ASSUMPTIONS` | Assumed (section 9) | Bench measurement of the V1 prototype |
| 24 | Calibration against CFD | whole model | None done | Compare `preset="cfd_like"` with the CFD dome under-pressure, split and temperatures |

## 9. V1 model (the founder's current prototype)

`SystemV1` uses the same solver with these assumed losses (`V1_ASSUMPTIONS`); none has been measured.

| Element | Assumption |
|---|---|
| Make-up air | 16 holes of 5.5 mm, Cd = 0.62, in parallel with a rim leak of 6.6 cm2 (Cd = 0.61). Two cases: rim leaking, rim sealed |
| Filter face | 95 mm disc, 90 mm exposed |
| 20-mesh screen and support grid | Screen coefficient as in section 5.1 (0.4 mm wire) + K = 1.0 |
| 40 PPI foam, 4 mm | Darcy-Forchheimer, permeability 5e-8 m2, inertial coefficient 300 1/m |
| "100 micron" pad, 3 mm | Linear resistance 48 Pa.s/m (about 2,500 L/dm2/min at 200 Pa) |
| Carbon sheet, 2 mm | Ergun with 0.5 mm granules, void 0.5 |
| Fan inlet | 60 mm eye, 6 mm plenum gap |
| Exhaust | 24 slots of about 3 x 16 mm (from the prototype photograph), K = 1.5 |
| Fan | Founder's catalog ratings on the K04 curve shape |

Result (section 12): 2.3 to 3.3 L/s at 72 to 81 % of the blower's shut-off pressure, at full
speed. With the rim sealed, more than half of the fan pressure is spent in the sixteen make-up
holes (jets of about 10 m/s) and the blower sits in its stall region. The rest is spent in a pad and
a carbon sheet that do little for fine smoke (carbon contact time 4 to 6 ms). Other estimates of the
same quantity: research/K04 1.7 L/s (0.9 to 2.3), research/K03 4.1 L/s (2.7 to 5.4). The spread
comes from the assumed stack resistance, rim leak and curve shape; a bench measurement would settle it.

## 10. Tests and verification

`python3 -m pytest -q` runs 64 tests. What each group checks:

| Group | Check |
|---|---|
| Properties | Density, viscosity, conductivity, cp, Pr of air against table values (0.2-2 %) |
| Psychrometrics | Saturation pressure at seven temperatures against steam tables (0.2 %); dew point 13.9 C and 9.9 g/kg at 25 C / 50 % RH; mass balance of the humid stream; fog test |
| Orifice, slot | Hand calculation; quadratic and Poiseuille limits; inverse functions |
| Ergun | Geankoplis Example 3.1-4 (4,970 Pa) within 1 %; viscous and inertial limits |
| Perforated plate, screen | Thin-plate value 8.76 at 40 % open; monotonic trends; thick-plate limit; Idelchik screen formula against Wieghardt within 30 % |
| Inlet network | Mass conservation at four flows; each branch consistent with its own pressure difference; stack head between the two openings; limits (air-wash closed, scheme R, slot height); fan-off chimney flow |
| Pleated filter | Area formulas by hand; pleat-channel solver against the closed-form solution (1e-4); linearity in velocity; viscosity and density correction; loading multiplier |
| Carbon | NTU limits, proportionality to depth, Sherwood limits, hand calculation |
| Radiation | Monte-Carlo view factor against the coaxial-disc formula (0.004); reciprocity; row sums; radiosity against the parallel-plate formula |
| Thermal | Energy-balance closure below 1e-6 W; trends with flow, pan temperature and food cover; no heat source gives room temperature; air-wash cools the glass; fan-off state; transient limits |
| Plume | The 9.65 L/s value used in research/R01; MTT against the ASHRAE form within 3 %; scaling laws |
| Battery | Hand calculation (160.3 min at 3 W) |
| Fans | Data integrity; affinity laws; density scaling; explicit curve override; operating point and required speed are inverse; similarity sizing |
| Noise | 50 log law, distance law, level addition, sixth-power flow noise, duty law in K04's form |
| V1, presets, data files | Hand calculation of the hole loss; every preset runs; media table consistent with its stated quality factor |

Cross-checks against the two research reports that derived parts of the same problem independently:

| Quantity | This model | research/K03 | research/K04 |
|---|---|---|---|
| Sensible heat picked up at 5 L/s | 205 W | 205 W | - |
| Exhaust temperature at 3 / 5 / 7.5 L/s | 75 / 61 / 53 C | 67 / 59 / 54 C | - |
| Dew point at 5 L/s, 0.3 g/s | 45 C | 44 C | - |
| Intake band at 5 L/s | 8.7 Pa, 3.4 m/s in the holes | 9.4 Pa, 3.6 m/s | - |
| Dome under-pressure at 5 L/s | 9.4 Pa (15.3 Pa with a 2 cm2 rim leak) | 15.1 Pa as drawn, 8.6 Pa optimised | - |
| Fan-off chimney flow | 0.19 L/s | 0.03-0.4 L/s | - |
| Specific sound power level of tier-1 scroll blowers (free-field convention) | 40-43 dB(A) | 38-42 dB(A) (sound power; K03's audit: probably at or above the top) | 42 dB(A) (implied by its fit) |
| Bare fan at 5 L/s, about 150 Pa, free field 1 m | 49 dBA (target wheel), 52 dBA (duty law) | 47-51 dBA at 92 Pa, on a table | 45.5 dBA (42-49); 48.5 dBA on a table |
| Target wheel at 5 L/s, about 150 Pa | 5,020 rpm, 3.4 W | - | 4,500 rpm, 2.9 W (cold curve, 150 Pa) |
| Cartridge at 5 L/s | 282 Pa (brief default), 88 Pa (Variant B, no carbon) | 70 Pa assumed as a budget | 110-120 Pa requested for the system |

The last row is the main disagreement, and it is not a modelling difference: the two reports
assumed a cartridge budget, and this model computes what the specified cartridge needs.

CFD: no converged, mesh-checked case existed at review time (the 5 L/s fine mesh and 7.5 L/s
cases were still running). The figures this paragraph used to quote from the `_test1` log
(3.68 / 1.32 L/s, 66 C, 83 C mean glass) are superseded: that test case has since been re-run and
its log now ends with an air-wash / rim split of 3.49 / 1.51 L/s, 70 C at the cartridge face, 63 C
mean glass, 93.4 W absorbed by the glass and an energy-balance error of -8.7 %, so it is not a
calibration point either. The model with `preset="cfd_like"` gives 3.38 / 1.37 L/s (the model
subtracts the 0.3 g/s of vapour from the make-up air; the CFD does not), 61 C, 86 C and 90.5 W.
The split agrees (71 % vs 70 % air-wash); the mean glass temperature does not (86 C vs 63 C), which
points at the placeholder air-wash film parameters (TODO 11) or at the unconverged CFD. Repeat the
comparison with converged, mesh-checked CFD results (TODO 24).

Numbers quoted in sections 3, 6, 9 and 10 are from the run of 23 November 2026 with the default
data files. Section 12 and the parameter table are regenerated by `report.py`; if the data
change, trust those.

## 11. Figures (`figs/`)

| File | Shows |
|---|---|
| `fig01_fan_vs_system.png` | System curves (clean, loaded) and fan curves at the speeds for low / normal / boost, both configurations |
| `fig02_dp_breakdown.png` | Pressure loss by element at 3 / 5 / 7.5 L/s, both configurations |
| `fig03_temperatures.png` | Gas temperature at the filter against flow for pan 180 / 230 / 260 C and for 90 C make-up air; glass temperature with and without air-wash |
| `fig04_moisture.png` | Dew point and relative humidity at the filter against flow for 0.1 to 1.0 g/s evaporation |
| `fig05_noise_vs_flow.png` | Bare-fan noise at 1 m against flow for seven fans, both configurations, with the uncertainty band of the selected fan |
| `fig06_runtime.png` | Runtime and twelve-minute cooks per charge by mode for five cell options |
| `fig07_plume.png` | Open-pan plume flow against height, with the normal and boost fan flows |
| `fig08_carbon_ntu.png` | Granular carbon: initial single-pass removal and Ergun pressure drop against granule size and bed depth |
| `fig09_v1_vs_v2.png` | V1 and V2 operating points on their fan curves, and where each spends its fan pressure |
| `fig10_design_map.png` | System pressure at 5 L/s against media area for five media grades, with fan limits |
| `fig11_transient.png` | Lower-module and battery temperature during a cook and three heat-soak scenarios |
| `fig12_pleat_pitch.png` | Cartridge pressure drop against pleat pitch for plain and carbon-loaded media |
| `fig13_v2_fan_vs_system.png` | V2 final: custom 80 mm wheel against the system curves (clean, media x2, cold bench) with the duty points; top-speed flow of every fan, cooking and cold bench |
| `fig14_v2_dp_breakdown.png` | V2 final: pressure by element group at Low / Medium / High, media x2, cold bench, and the superseded radial pack |
| `fig15_v2_noise_vs_flow.png` | V2 final: bare-fan noise against flow with the band, one panel per fan, spec targets marked |
| `fig16_v2_exhaust_temperature.png` | V2 final: exhaust temperature against flow (model, band, 180 / 260 C pans, gas assumption) with the CFD points |
| `fig17_v2_moisture.png` | V2 final: dome-air dew point (with the plain-lid band and CFD glass temperature), relative humidity, air changes per second |
| `fig18_v2_runtime.png` | V2 final: runtime and cooks per charge by speed, new and aged cell |
| `fig19_v1_vs_v2_final.png` | V1 blower on the V1 path (three assumption sets) and on the V2 final path; where the fan pressure goes |

Chart colours come from a colour-blind-checked palette (validated with the palette checker of the
charting guideline: adjacent series separation, lightness band, single-hue ramps for ordered
series). Every plotted value is also in section 12 or in `results/summary.json`.

## 12. Results (generated by `report.py`; do not edit by hand)

<!-- RESULTS:BEGIN -->

### Headline numbers (generated)

1. **Brief default cartridge is the bottleneck.** The system needs 199 / 320 / 486 Pa at 3 / 5 / 7.5 L/s (clean, cooking state); the cartridge (E11 media + pleat channels + in-media carbon) is 282 Pa of the 320 Pa at 5 L/s (88 %). With a loaded filter (media dP x 2) the 5 L/s point needs about 197 Pa more.
2. **No selectable fan (catalog part or design target) reaches the normal mode on the brief default without stalling.** Selected fan: the 97 x 33 mm scroll blower, VH grade (Delta BFB1012VH-AF00) (envelope 97 x 94 x 33 mm) gives 5.0 L/s at 4485 rpm, 10.6 W, 65 dBA at 1 m (bare), left of its stall knee. It is also the best off-the-shelf part.
3. **Variant B (larger cartridge, low-loss passages) needs 88 / 154 / 256 Pa.** With the custom 80 mm backward-curved wheel (K04 design target): low 3.0 L/s at 3731 rpm, 1.4 W, 42 dBA; normal 5.0 L/s at 5024 rpm, 3.4 W, 49 dBA (band 39-57); boost 7.0 L/s (max, target 7.5) at 6300 rpm, 6.9 W, 54 dBA. All dBA are bare-fan levels at 1 m; an installed, treated unit is estimated about 6 dB lower (K04), i.e. about 43 dBA at normal.
4. **Off-the-shelf blowers on Variant B:** the 97 x 33 mm scroll blower, VH grade (Delta BFB1012VH-AF00) reaches 5.0 L/s at normal with 4.6 W and 53 dBA (wire-to-air efficiency 19 %; operating left of its stall knee: no).
5. **Dome under-pressure and make-up split (scheme T):** 3.5 / 9.4 / 20.7 Pa at 3 / 5 / 7.5 L/s with 68 % of the make-up air through the air-wash slot (slot exit 2.1 m/s at 5 L/s). Stack head to overcome: 0.08-0.22 Pa. Scheme R needs 15.4 Pa at 5 L/s.
6. **Temperatures over an empty 230 C pan (electric/induction):** gas at the filter 75 / 61 / 53 C, mean glass 93 / 86 / 80 C at 3 / 5 / 7.5 L/s (rim-only make-up: 98 C glass at 5 L/s). Fan off: dome gas 148 C, tray 155 C. With 90 C make-up air (gas hob) the filter sees about 107 C.
7. **Moisture at 0.3 g/s evaporation:** dew point 53 / 45 / 39 C and RH at the filter 38 / 45 / 49 % at 3 / 5 / 7.5 L/s - no steady-state condensation in the filter; at 1 g/s the filter reaches 94 % RH at 7.5 L/s and the exhaust fogs.
8. **Runtime, one 18650 3000 mAh, Variant B:** 320 / 134 / 67 min = 27 / 11 / 6 twelve-minute cooks in low / normal / boost (fresh cell).
9. **V1 (assumed losses, bench):** 2.3-3.3 L/s at 87-98 Pa, i.e. 72-81 % of the blower's shut-off pressure at full speed, with 5-10 m/s jets in the 16 make-up holes.

Fan data are recalled catalog ratings (research/K04), partly corrected to web-checked datasheet values (research/P01), and a design target; filter-media data are representative values; none of the numbers above is a measurement.

### Brief default - operating points

Cartridge: E11 (>=95 % MPPS) glass, 92 mm disc, 20 x 3.0 mm pleats, media area 699 cm2, carbon mode `combi` (14 g carbon).  

**Selected fan: 97 x 33 mm scroll blower, VH grade (Delta BFB1012VH-AF00)** (`delta_bfb1012vh`; Datasheet values via research/P01 [WEB: DigiKey BFB1012VH-AF00, manualsonline]: 4,500 rpm, 37.97 CFM, 1.952 inH2O (49.58 mmH2O = 486 Pa), 1.50 A at 12 V (18 W), 60 dBA. Replaces K04's fan-law extrapolation (4,200 rpm, 257 Pa, 17 W, 54.5 dBA). Curve = K04 forward-curved shape on these end points.). Reaches the normal mode: **NO**.

| mode | target L/s | achieved L/s | hot gas L/s | rpm | dP Pa | fan W | wire-to-air | T filter C | T glass C | dew pt C | RH | dBA 1 m (band) | dBA 0.5 m (band) | duty-law dBA 1 m | runtime min | 12-min cooks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| low | 3.0 | 3.0 | 3.7 | 3541 | 199 | 4.8 | 15 % | 75 | 93 | 53 | 38 % | 60 (50-69) | 66 (56-75) | 53 | 97 | 8.1 |
| normal | 5.0 | 5.0 | 5.8 | 4485 | 320 | 10.6 | 17 % | 61 | 86 | 45 | 45 % | 65 (56-73) | 71 (62-79) | 59 | 44 | 3.7 |
| boost | 7.5 | 5.0 (max) | 5.8 | 4500 | 322 | 10.7 | 18 % | 61 | 86 | 45 | 45 % | 65 (56-73) | 71 (62-79) | 59 | 43 | 3.6 |

**Best off-the-shelf fan: 97 x 33 mm scroll blower, VH grade (Delta BFB1012VH-AF00)** (`delta_bfb1012vh`; Datasheet values via research/P01 [WEB: DigiKey BFB1012VH-AF00, manualsonline]: 4,500 rpm, 37.97 CFM, 1.952 inH2O (49.58 mmH2O = 486 Pa), 1.50 A at 12 V (18 W), 60 dBA. Replaces K04's fan-law extrapolation (4,200 rpm, 257 Pa, 17 W, 54.5 dBA). Curve = K04 forward-curved shape on these end points.). Reaches the normal mode: **NO**.

| mode | target L/s | achieved L/s | hot gas L/s | rpm | dP Pa | fan W | wire-to-air | T filter C | T glass C | dew pt C | RH | dBA 1 m (band) | dBA 0.5 m (band) | duty-law dBA 1 m | runtime min | 12-min cooks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| low | 3.0 | 3.0 | 3.7 | 3541 | 199 | 4.8 | 15 % | 75 | 93 | 53 | 38 % | 60 (50-69) | 66 (56-75) | 53 | 97 | 8.1 |
| normal | 5.0 | 5.0 | 5.8 | 4485 | 320 | 10.6 | 17 % | 61 | 86 | 45 | 45 % | 65 (56-73) | 71 (62-79) | 59 | 44 | 3.7 |
| boost | 7.5 | 5.0 (max) | 5.8 | 4500 | 322 | 10.7 | 18 % | 61 | 86 | 45 | 45 % | 65 (56-73) | 71 (62-79) | 59 | 43 | 3.6 |

### Variant B - operating points

Cartridge: E11 (>=95 % MPPS) glass, 110 mm disc, 30 x 2.5 mm pleats, media area 1836 cm2, carbon mode `bed` (33 g carbon).  

**Selected fan: Custom 80 mm backward-curved wheel (K04 design target)** (`custom_bc80_target`; K04 row 12: DESIGN TARGET, NOT DATA. P_rated back-calculated so that the model gives K04's 2.9 W at 5 L/s / 150 Pa; noise = middle of K04's 45-48 dBA bare estimate at 4500 rpm). Reaches the normal mode: **yes**.

| mode | target L/s | achieved L/s | hot gas L/s | rpm | dP Pa | fan W | wire-to-air | T filter C | T glass C | dew pt C | RH | dBA 1 m (band) | dBA 0.5 m (band) | duty-law dBA 1 m | runtime min | 12-min cooks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| low | 3.0 | 3.0 | 3.7 | 3731 | 88 | 1.4 | 24 % | 75 | 93 | 53 | 38 % | 42 (33-51) | 48 (39-57) | 46 | 320 | 26.7 |
| normal | 5.0 | 5.0 | 5.8 | 5024 | 154 | 3.4 | 26 % | 61 | 86 | 45 | 45 % | 49 (39-57) | 55 (45-63) | 52 | 134 | 11.2 |
| boost | 7.5 | 7.0 (max) | 7.8 | 6300 | 234 | 6.9 | 26 % | 54 | 81 | 40 | 49 % | 54 (43-63) | 60 (49-69) | 57 | 67 | 5.6 |

**Best off-the-shelf fan: 97 x 33 mm scroll blower, VH grade (Delta BFB1012VH-AF00)** (`delta_bfb1012vh`; Datasheet values via research/P01 [WEB: DigiKey BFB1012VH-AF00, manualsonline]: 4,500 rpm, 37.97 CFM, 1.952 inH2O (49.58 mmH2O = 486 Pa), 1.50 A at 12 V (18 W), 60 dBA. Replaces K04's fan-law extrapolation (4,200 rpm, 257 Pa, 17 W, 54.5 dBA). Curve = K04 forward-curved shape on these end points.). Reaches the normal mode: **yes**.

| mode | target L/s | achieved L/s | hot gas L/s | rpm | dP Pa | fan W | wire-to-air | T filter C | T glass C | dew pt C | RH | dBA 1 m (band) | dBA 0.5 m (band) | duty-law dBA 1 m | runtime min | 12-min cooks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| low | 3.0 | 3.0 | 3.7 | 2480 | 88 | 1.9 | 17 % | 75 | 93 | 53 | 38 % | 47 (35-58) | 53 (41-64) | 46 | 239 | 19.9 |
| normal | 5.0 | 5.0 | 5.8 | 3300 | 153 | 4.6 | 19 % | 61 | 86 | 45 | 45 % | 53 (43-63) | 59 (49-69) | 52 | 100 | 8.4 |
| boost | 7.5 | 7.5 | 8.4 | 4313 | 252 | 10.8 | 20 % | 53 | 80 | 39 | 49 % | 59 (50-67) | 65 (56-73) | 58 | 43 | 3.6 |

### All fan candidates (clean filter, cooking state)

Flow reached at each mode (L/s), speed, electrical power and bare-fan noise at 1 m. `max` = fan at its maximum speed; `st` = operating left of the stall knee.

| fan | Brief default: low / normal / boost | Variant B: low / normal / boost |
|---|---|---|
| V1 blower (founder): 12 V 0.25 A, 3300 rpm | 0.7 max @ 3300 rpm, 1.2 W, 53 dBA st<br>0.7 max @ 3300 rpm, 1.2 W, 53 dBA st<br>0.7 max @ 3300 rpm, 1.2 W, 53 dBA st | 2.4 max @ 3300 rpm, 1.7 W, 48 dBA<br>2.4 max @ 3300 rpm, 1.7 W, 48 dBA<br>2.4 max @ 3300 rpm, 1.7 W, 48 dBA |
| 50 x 15 mm scroll blower (Delta BFB0512HH class) | 0.8 max @ 6000 rpm, 1.9 W, 45 dBA<br>0.8 max @ 6000 rpm, 1.9 W, 45 dBA<br>0.8 max @ 6000 rpm, 1.9 W, 45 dBA | 1.3 max @ 6000 rpm, 2.4 W, 45 dBA<br>1.3 max @ 6000 rpm, 2.4 W, 45 dBA<br>1.3 max @ 6000 rpm, 2.4 W, 45 dBA |
| 60 x 25/28 mm scroll blower (class-typical) | 1.0 max @ 4800 rpm, 1.5 W, 44 dBA<br>1.0 max @ 4800 rpm, 1.5 W, 44 dBA<br>1.0 max @ 4800 rpm, 1.5 W, 44 dBA | 2.0 max @ 4800 rpm, 1.9 W, 44 dBA<br>2.0 max @ 4800 rpm, 1.9 W, 44 dBA<br>2.0 max @ 4800 rpm, 1.9 W, 44 dBA |
| 75 x 30 mm scroll blower, H grade (Delta BFB0712H) | 1.0 max @ 3400 rpm, 2.0 W, 49 dBA st<br>1.0 max @ 3400 rpm, 2.0 W, 49 dBA st<br>1.0 max @ 3400 rpm, 2.0 W, 49 dBA st | 2.4 max @ 3400 rpm, 2.7 W, 44 dBA<br>2.4 max @ 3400 rpm, 2.7 W, 44 dBA<br>2.4 max @ 3400 rpm, 2.7 W, 44 dBA |
| 75 x 30 mm scroll blower, HH grade (Delta BFB0712HH-AF00) | 1.9 max @ 4400 rpm, 4.5 W, 51 dBA<br>1.9 max @ 4400 rpm, 4.5 W, 51 dBA<br>1.9 max @ 4400 rpm, 4.5 W, 51 dBA | 3.0 @ 3967 rpm, 4.0 W, 49 dBA<br>3.6 max @ 4400 rpm, 5.6 W, 51 dBA<br>3.6 max @ 4400 rpm, 5.6 W, 51 dBA |
| 75 x 30 mm scroll blower, Same Sky CBM-7530BF-160-540-22 (PWM) | 3.0 @ 5648 rpm, 5.8 W, 57 dBA<br>3.4 max @ 6000 rpm, 7.1 W, 58 dBA<br>3.4 max @ 6000 rpm, 7.1 W, 58 dBA | 3.0 @ 4190 rpm, 2.7 W, 50 dBA<br>5.0 @ 5812 rpm, 7.5 W, 57 dBA<br>5.2 max @ 6000 rpm, 8.3 W, 58 dBA |
| 97 x 33 mm scroll blower, H grade (Delta BFB1012H) | 1.7 max @ 3600 rpm, 5.0 W, 56 dBA st<br>1.7 max @ 3600 rpm, 5.0 W, 56 dBA st<br>1.7 max @ 3600 rpm, 5.0 W, 56 dBA st | 3.0 @ 3053 rpm, 3.7 W, 52 dBA st<br>4.1 max @ 3600 rpm, 6.3 W, 56 dBA st<br>4.1 max @ 3600 rpm, 6.3 W, 56 dBA st |
| 97 x 33 mm scroll blower, VH grade (Delta BFB1012VH-AF00) | 3.0 @ 3541 rpm, 4.8 W, 60 dBA st<br>5.0 @ 4485 rpm, 10.6 W, 65 dBA st<br>5.0 max @ 4500 rpm, 10.7 W, 65 dBA st | 3.0 @ 2480 rpm, 1.9 W, 47 dBA<br>5.0 @ 3300 rpm, 4.6 W, 53 dBA<br>7.5 @ 4313 rpm, 10.8 W, 59 dBA |
| 97 x 33 mm scroll blower, K04 'EH' extrapolation (not a confirmed part) | 3.0 @ 4437 rpm, 10.2 W, 61 dBA st<br>4.1 max @ 5100 rpm, 16.4 W, 64 dBA st<br>4.1 max @ 5100 rpm, 16.4 W, 64 dBA st | 3.0 @ 3053 rpm, 3.6 W, 52 dBA st<br>5.0 @ 4019 rpm, 8.9 W, 58 dBA st<br>7.3 max @ 5100 rpm, 19.1 W, 59 dBA |
| 120 x 32 mm scroll blower (Delta BFB1212H class) | 2.8 max @ 2900 rpm, 6.9 W, 57 dBA st<br>2.8 max @ 2900 rpm, 6.9 W, 57 dBA st<br>2.8 max @ 2900 rpm, 6.9 W, 57 dBA st | 3.0 @ 2048 rpm, 2.7 W, 49 dBA st<br>5.0 @ 2673 rpm, 6.4 W, 55 dBA st<br>5.8 max @ 2900 rpm, 8.3 W, 57 dBA st |
| 100 x 25 mm backward-curved plug fan (off-the-shelf class) | 1.4 max @ 3000 rpm, 2.1 W, 51 dBA st<br>1.4 max @ 3000 rpm, 2.1 W, 51 dBA st<br>1.4 max @ 3000 rpm, 2.1 W, 51 dBA st | 3.0 @ 2601 rpm, 1.9 W, 47 dBA st<br>4.0 max @ 3000 rpm, 3.0 W, 51 dBA st<br>4.0 max @ 3000 rpm, 3.0 W, 51 dBA st |
| Custom 80 mm backward-curved wheel (K04 design target) | 3.0 @ 5302 rpm, 3.3 W, 50 dBA<br>4.4 max @ 6300 rpm, 5.9 W, 54 dBA<br>4.4 max @ 6300 rpm, 5.9 W, 54 dBA | 3.0 @ 3731 rpm, 1.4 W, 42 dBA<br>5.0 @ 5024 rpm, 3.4 W, 49 dBA<br>7.0 max @ 6300 rpm, 6.9 W, 54 dBA |
| Custom 80 mm backward-curved wheel (V2 spec target curve) | 3.0 @ 5452 rpm, 3.2 W, 50 dBA<br>5.0 @ 6932 rpm, 7.2 W, 55 dBA<br>5.6 max @ 7400 rpm, 8.9 W, 57 dBA | 3.0 @ 3859 rpm, 1.3 W, 42 dBA<br>5.0 @ 5216 rpm, 3.4 W, 49 dBA<br>7.5 @ 6881 rpm, 8.1 W, 55 dBA |
| 75 x 30 mm scroll blower, Same Sky CBM-7530BF-150-493-22 (PWM) | 2.2 max @ 5000 rpm, 4.4 W, 59 dBA st<br>2.2 max @ 5000 rpm, 4.4 W, 59 dBA st<br>2.2 max @ 5000 rpm, 4.4 W, 59 dBA st | 3.0 @ 4213 rpm, 3.2 W, 50 dBA<br>4.0 max @ 5000 rpm, 5.5 W, 54 dBA<br>4.0 max @ 5000 rpm, 5.5 W, 54 dBA |
| 97 x 33 mm scroll blower, Delta BFB1012L | 0.8 max @ 2700 rpm, 1.5 W, 50 dBA st<br>0.8 max @ 2700 rpm, 1.5 W, 50 dBA st<br>0.8 max @ 2700 rpm, 1.5 W, 50 dBA st | 2.5 max @ 2700 rpm, 2.2 W, 45 dBA<br>2.5 max @ 2700 rpm, 2.2 W, 45 dBA<br>2.5 max @ 2700 rpm, 2.2 W, 45 dBA |
| 97 x 33 mm scroll blower, Delta BFB1012M | 1.6 max @ 3200 rpm, 3.2 W, 54 dBA st<br>1.6 max @ 3200 rpm, 3.2 W, 54 dBA st<br>1.6 max @ 3200 rpm, 3.2 W, 54 dBA st | 3.0 @ 2869 rpm, 2.9 W, 47 dBA<br>3.7 max @ 3200 rpm, 4.2 W, 49 dBA<br>3.7 max @ 3200 rpm, 4.2 W, 49 dBA |

### Noise cross-checks at the Variant B operating points (dBA at 1 m)

| mode | duty (hot gas) | bare fan, fan-law scaling of the K04 target | band used in this model | duty law of K04 (catalog scroll blowers, bare) | ASHRAE Kw method (large-fan data: lower bound) | installed estimate = bare - 6 dB (K04 10.4: contained inlet + lined exhaust) |
|---|---|---|---|---|---|---|
| low | 3.7 L/s, 88 Pa | 42 | 33-51 | 46 | 34 | 36 |
| normal | 5.8 L/s, 154 Pa | 49 | 39-57 | 52 | 40 | 43 |
| boost | 7.8 L/s, 234 Pa | 54 | 43-63 | 57 | 45 | 48 |

All columns are bare-fan levels in the catalog convention: free field (spherical spreading), 1 m from the fan in free air (the duty law is K04's fit to free-field catalog ratings; the ASHRAE column sums inlet and outlet and converts with L_p = L_W - 11 dB). Over a table add about 3 dB; a hard-surfaced kitchen reads a further 2-4 dB higher (K04 10.3-10.4). None of these is a measurement.

### Pressure-loss breakdown (Pa, clean filter, cooking state, selected fan's inlet diameter)

**Brief default** - media velocity at 5 L/s 8.3 cm/s, pleat-channel factor 1.32, MPPS efficiency at that velocity 92.3 %, mesh face velocity at 7.5 L/s 48 % of the flooding velocity.

| element | 3 L/s | 5 L/s | 7.5 L/s | share at 5 L/s |
|---|---|---|---|---|
| Make-up inlet | 2.9 | 8.4 | 19.3 | 3 % |
| Intake band + turn | 3.3 | 8.7 | 18.9 | 3 % |
| Grease mesh | 1.7 | 3.0 | 5.3 | 1 % |
| Particulate media | 129.1 | 196.6 | 279.0 | 61 % |
| Pleat channels | 45.9 | 71.6 | 104.9 | 22 % |
| Carbon | 9.0 | 13.7 | 19.4 | 4 % |
| Fan inlet | 2.2 | 5.8 | 12.7 | 2 % |
| Exhaust slot | 4.7 | 12.3 | 26.6 | 4 % |
| **Total** | **199** | **320** | **486** | 100 % |
| Total, loaded filter (media dP x 2) | 328 | 517 | 765 |  |
| Total, cold bench (25 C, no pan heat) | 147 | 259 | 416 |  |

**Variant B** - media velocity at 5 L/s 3.1 cm/s, pleat-channel factor 1.17, MPPS efficiency at that velocity 97.3 %, mesh face velocity at 7.5 L/s 48 % of the flooding velocity.

| element | 3 L/s | 5 L/s | 7.5 L/s | share at 5 L/s |
|---|---|---|---|---|
| Make-up inlet | 2.9 | 8.4 | 19.3 | 5 % |
| Intake band + turn | 0.7 | 1.7 | 3.8 | 1 % |
| Grease mesh | 1.7 | 3.0 | 5.3 | 2 % |
| Particulate media | 49.1 | 74.8 | 106.2 | 48 % |
| Pleat channels | 8.4 | 12.9 | 18.5 | 8 % |
| Carbon | 22.4 | 45.6 | 85.3 | 30 % |
| Fan inlet | 1.5 | 4.0 | 8.7 | 3 % |
| Exhaust slot | 1.5 | 3.9 | 8.4 | 3 % |
| **Total** | **88** | **154** | **256** | 100 % |
| Total, loaded filter (media dP x 2) | 137 | 229 | 362 |  |
| Total, cold bench (25 C, no pan heat) | 67 | 128 | 224 |  |

### Make-up air split and dome under-pressure (cold inflow, dome gas 60 C, make-up air = the whole exhaust flow, no vapour source)

The operating-point tables above subtract the 0.3 g/s of vapour from the make-up air and use the computed dome-gas temperature, so their dome under-pressure is lower (8.4 Pa at 5 L/s on the brief default).

| case | 3 L/s | 5 L/s | 7.5 L/s |
|---|---|---|---|
| Scheme T, brief default (rim leak = Cd 0.61 orifice, 6.6 cm2) | 3.5 Pa, 67 % air-wash, slot 1.3 m/s, rim 1.5 m/s | 9.4 Pa, 68 % air-wash, slot 2.1 m/s, rim 2.4 m/s | 20.7 Pa, 68 % air-wash, slot 3.2 m/s, rim 3.6 m/s |
| Scheme T, rim leak 2 cm2 (K03 nominal) | 5.7 Pa, 87 % air-wash, slot 1.6 m/s, rim 1.9 m/s | 15.3 Pa, 88 % air-wash, slot 2.7 m/s, rim 3.1 m/s | 34.1 Pa, 88 % air-wash, slot 4.1 m/s, rim 4.6 m/s |
| Scheme T, CFD-like geometry (slot rim leak 0.75 x 4 mm, no entry losses) | 3.2 Pa, 74 % air-wash, slot 1.4 m/s, rim 1.2 m/s | 7.7 Pa, 71 % air-wash, slot 2.2 m/s, rim 2.2 m/s | 16.2 Pa, 69 % air-wash, slot 3.2 m/s, rim 3.5 m/s |
| Scheme T, air-wash slot 6 mm | 2.4 Pa, 73 % air-wash, slot 0.9 m/s, rim 1.2 m/s | 6.3 Pa, 74 % air-wash, slot 1.5 m/s, rim 2.0 m/s | 14.1 Pa, 74 % air-wash, slot 2.3 m/s, rim 3.0 m/s |
| Scheme R (no air-wash, 16 cm2 rim gap) | 5.6 Pa, 0 % air-wash, slot 0.0 m/s, rim 1.9 m/s | 15.4 Pa, 0 % air-wash, slot 0.0 m/s, rim 3.1 m/s | 34.7 Pa, 0 % air-wash, slot 0.0 m/s, rim 4.7 m/s |

Air-wash path loss parts at 5 L/s (brief default), Pa: entry gap 0.71, turn into annulus 1.49, annulus friction 0.10, turn on flange 3.97, slot friction 0.39, slot exit 2.62.

Containment: stack head of the 65 mm dome 0.08 Pa (gas 60 C) to 0.22 Pa (150 C); the inflow velocity whose dynamic head equals it is 0.37-0.61 m/s; the under-pressure at the air-wash slot stays positive for any exhaust flow above 0.15 L/s (60 C) / 0.24 L/s (150 C).

### Temperatures (steady, empty pan, 0.3 g/s vapour, electric/induction hob)

| case (temperatures in C) | 3 L/s | 5 L/s | 7.5 L/s |
|---|---|---|---|
| pan floor 180 C (wall 141 C) | gas 63, glass 69, tray 75 | gas 52, glass 64, tray 66 | gas 46, glass 61, tray 60 |
| pan floor 230 C (wall 180 C) | gas 75, glass 93, tray 96 | gas 61, glass 86, tray 84 | gas 53, glass 80, tray 77 |
| pan floor 260 C (wall 203 C) | gas 83, glass 110, tray 111 | gas 67, glass 102, tray 97 | gas 57, glass 95, tray 89 |
| pan 230 C, make-up air 90 C (gas hob sensitivity) | gas 114, glass 109, tray 128 | gas 107, glass 107, tray 123 | gas 103, glass 106, tray 120 |
| pan 230 C, 60 % of the floor covered by wet food at 100 C | gas 65, glass 73, tray 79 | gas 54, glass 68, tray 69 | gas 47, glass 64, tray 63 |

Glass (mean inner surface) with air-wash vs rim-only make-up: 3.0 L/s: 93 C vs 102 C; 5.0 L/s: 86 C vs 98 C; 7.5 L/s: 80 C vs 96 C. Fan off over a 230 C pan: chimney flow 0.19 L/s, dome gas 148 C, glass 122 C, tray 155 C.

Heat balance at 5 L/s, 230 C pan (W): floor convection 77, wall convection 62, radiation from the pan 98 (to glass 90, to tray/basket 8), vapour sensible 22; carried away by the exhaust 205, lost through the glass 54. Closure error 5.8e-13 W.

### Moisture (room 25 C / 50 % RH, pan 230 C)

| evaporation | 3 L/s | 5 L/s | 7.5 L/s |
|---|---|---|---|
| 0.1 g/s | dew 36 C, RH 18 %, gas 71 C | dew 30 C, RH 23 %, gas 58 C | dew 26 C, RH 27 %, gas 50 C |
| 0.3 g/s | dew 53 C, RH 38 %, gas 75 C | dew 45 C, RH 45 %, gas 61 C | dew 39 C, RH 49 %, gas 53 C |
| 0.6 g/s | dew 66 C, RH 55 %, gas 80 C, exhaust fogs | dew 56 C, RH 67 %, gas 65 C, exhaust fogs | dew 49 C, RH 74 %, gas 56 C |
| 1.0 g/s | dew 76 C, RH 66 %, gas 86 C, exhaust fogs | dew 66 C, RH 83 %, gas 70 C, exhaust fogs | dew 58 C, RH 94 %, gas 60 C, exhaust fogs |

Steam-burst capacity (evaporation rate at which the steam volume equals the exhaust flow): 2.1 g/s at 3.0 L/s, 3.3 g/s at 5.0 L/s, 4.8 g/s at 7.5 L/s.

### Battery runtime - Variant B with Custom 80 mm backward-curved wheel (K04 design target)

| cell | Wh nominal | low (3.0 L/s, 1.5 W load) | normal (5.0 L/s, 3.6 W load) | boost (7.0 L/s, 7.1 W load) |
|---|---|---|---|---|
| 1x 18650 Li-ion 3000 mAh (Samsung 30Q class) | 10.8 | 320 min / 26.7 cooks (0.16 C) | 134 min / 11.2 cooks (0.38 C) | 67 min / 5.6 cooks (0.75 C) |
| 1x 18650 Li-ion 3500 mAh (Samsung 35E class; 3.4 Ah used) | 12.2 | 362 min / 30.2 cooks (0.14 C) | 152 min / 12.7 cooks (0.33 C) | 76 min / 6.3 cooks (0.66 C) |
| 1x 21700 Li-ion 5000 mAh | 17.6 | 523 min / 43.6 cooks (0.10 C) | 220 min / 18.3 cooks (0.23 C) | 110 min / 9.2 cooks (0.46 C) |
| 1x 18650 LiFePO4 1500 mAh | 4.8 | 142 min / 11.8 cooks (0.36 C) | 59 min / 5.0 cooks (0.85 C) | 30 min / 2.5 cooks (1.68 C) |
| 1x 26650 LiFePO4 3300 mAh | 10.6 | 313 min / 26.1 cooks (0.16 C) | 132 min / 11.0 cooks (0.38 C) | 66 min / 5.5 cooks (0.76 C) |
| 2S 18650 Li-ion 3000 mAh (7.2 V) | 21.6 | 642 min / 53.5 cooks (0.08 C) | 270 min / 22.5 cooks (0.19 C) | 136 min / 11.3 cooks (0.37 C) |

Fresh cell, 85 % usable capacity, 88 % converter efficiency, 12-minute cooks, no run-on. End of life (80 % capacity): multiply by 0.8.

### Filter loading and carbon life (placeholder constants - order of magnitude only)

| configuration | fine smoke on media g/m2 per cook | cooks until media dP doubles | carbon g | carbon initial single-pass (upper bound) | empty-bed contact ms | cooks to carbon capacity |
|---|---|---|---|---|---|---|
| Brief default | 1.63 | 6 | 14 | 89 % | 5.8 | 22 |
| Variant B | 0.62 | 16 | 33 | 78 % | 11.8 | 58 |

Assumes 10 mg/min fine smoke (K03), dP doubling at 10 g/m2 (placeholder), 6 mg/min adsorbable vapour (K03), 10 % carbon working capacity (placeholder), 12-minute cooks. Coarse grease reaching the mesh: 0.12 g per cook (K03, 10 mg/min).

### Cartridge options (system pressure in Pa at 3 / 5 / 7.5 L/s, clean, cooking state)

| cartridge | media cm2 | MPPS eff. at 5 L/s | brief passages | low-loss passages (Variant B) |
|---|---|---|---|---|
| E11 glass combi, 92 mm, 20 x 3.0 (brief default) | 699 | 92.3 % | 200 / 323 / 493 | 192 / 301 / 445 |
| MERV 15 combi, 92 mm, 20 x 3.0 (brief alternative) | 699 | 64.3 % | 116 / 196 / 311 | 108 / 174 / 263 |
| E11 glass combi, 92 mm, 20 x 3.5 | 600 | 91.2 % | 196 / 316 / 481 | 187 / 294 / 433 |
| E11 glass plain, 92 mm, 20 x 2.5, no carbon | 838 | 93.5 % | 132 / 219 / 342 | 124 / 197 / 294 |
| E11 glass plain, 92 mm, 40 x 2.5, no carbon | 1674 | 96.9 % | 86 / 148 / 241 | 77 / 126 / 193 |
| E11 glass plain, 110 mm, 30 x 2.5, no carbon | 1836 | 97.3 % | 74 / 129 / 215 | 65 / 107 / 167 |
| E10 glass plain, 110 mm, 30 x 2.5, no carbon | 1836 | 89.7 % | 55 / 102 / 175 | 47 / 79 / 127 |
| E11 electret PP plain, 110 mm, 30 x 2.5, no carbon | 1836 | 97.3 % | 43 / 83 / 149 | 35 / 61 / 101 |
| E11 glass plain, 110 mm, 30 x 2.5 + 8 mm bed of 3 mm pellets on 85 cm2 (Variant B) | 1836 | 97.3 % | 96 / 175 / 300 | 88 / 153 / 252 |
| E11 glass plain, 110 mm, 30 x 2.5 + 8 mm bed of 2 mm granules on 150 cm2 | 1836 | 97.3 % | 94 / 166 / 276 | 85 / 144 / 228 |

### V1 prototype (bench condition, assumed losses)

| case | flow L/s | fan pressure Pa | in stall region | lost in make-up holes Pa | pad + carbon sheet Pa | hole jet m/s | carbon contact ms | bare-fan dBA 1 m |
|---|---|---|---|---|---|---|---|---|
| rim sealed | 2.3 (26 % of free air) | 98 (81 % of shut-off) | yes | 54 | 37 | 9.6 | 5.6 | 53 |
| rim leaking 6.6 cm2 | 3.3 (38 % of free air) | 87 (72 % of shut-off) | no | 16 | 57 | 5.2 | 3.8 | 48 |

The same V1 blower on the brief-default V2 cartridge would deliver only 0.7 L/s (67 Pa).

### Module / battery transient (15 min cook at 5 L/s over a 230 C pan, then 20 min; placeholder thermal network)

| soak scenario | tray/basket max C | upper housing max C | battery max C | battery at 35 min C |
|---|---|---|---|---|
| fan runs on at 3 L/s | 79 | 46 | 40 | 37 |
| fan off, burner off | 110 | 49 | 42 | 41 |
| fan off, pan stays at 230 C | 141 | 59 | 49 | 49 |

### Open-pan plume (lid off or tilted)

| convective power | at rim height (50 mm) L/s | at dome-ceiling height (115 mm) L/s | at 300 mm L/s | MTT form at 115 mm L/s |
|---|---|---|---|---|
| 163 W | 6.0 | 7.7 | 13.4 | 7.6 |
| 250 W | 6.9 | 8.9 | 15.5 | 8.8 |
| 400 W | 8.1 | 10.4 | 18.1 | 10.3 |
| 1500 W | 12.6 | 16.1 | 28.1 | 16.0 |

First row = natural convection of the bare pan surfaces alone (model); 250 / 400 W = electric/induction nominal / worst case, 1500 W = gas (research/K03).

### Numerical checks

- Pleat-channel solver grid convergence (factor for the brief default): n=40: 1.3202, n=80: 1.3205, n=160: 1.3205, n=320: 1.3205.
- Monte-Carlo view factors: floor-to-opening 0.7727 vs analytic 0.7723; independent floor/wall estimates agree to 0.43 %. Effect of ray count/seed on (gas, glass, tray) temperature at 5 L/s: 100000 rays, seed 1: 61.13 / 85.94 / 84.42 C; 300000 rays, seed 7: 61.13 / 86.01 / 84.36 C; 300000 rays, seed 11: 61.13 / 85.96 / 84.33 C; 1000000 rays, seed 3: 61.13 / 85.94 / 84.44 C.
- Energy-balance closure of the thermal solver: 5.8e-13 W (of about 250 W). Inlet-network mass residual: 0.0e+00 kg/s. Fan/system intersection residual: 5.5e-07 Pa.


<!-- RESULTS:END -->

## 13. Review log

Independent thermo-fluids review, 23 November 2026. The reviewer read the module, data, tests and
research files K03, K04, P01 and P03, ran the tests, `report.py` and `make_figures.py`, and looked
at every chart. `research/R04_fans.md`, `R06_particulate_filters.md` and `R07_odor_carbon.md` did
not exist. `research/P01_fans_web.md` (web-checked fan datasheets) and `P03_power_electronics_web.md`
(cell datasheets) had appeared, and the data files were updated from them.

**Defects found and fixed** (each has a regression test in `tests/test_model.py`, names starting with `test_review_`):

| # | Severity | Defect | Fix |
|---|---|---|---|
| 1 | major | Fan data contradicted by datasheets in P01. Delta BFB1012VH: model had 4,200 rpm, 257 Pa shut-off, 17 W, 54.5 dBA (K04 fan-law extrapolation); the datasheet gives 4,500 rpm, 37.97 CFM, 1.952 inH2O = 486 Pa, 1.5 A (18 W), 60 dBA. Delta BFB0712HH-AF00: 4,400 rpm, 15.33 CFM, 0.977 inH2O, 51.0 dBA instead of 4,300 rpm, 15.63 CFM, about 1.0 inH2O, 49.5 dBA | `data/fans.json` updated, with part numbers and sources in `status` |
| 2 | major | A placeholder was presented as real data. The "EH grade (Delta BFB1012EH)" entry was the H grade scaled to 5,100 rpm by the fan laws, with no datasheet behind it (P01 lists EH as the PWM variant), yet headlines 2 and 4 named it as the best off-the-shelf part | Relabelled as a K04 extrapolation, `kind: "extrapolated"`, never auto-selected |
| 3 | major | Generated headline 2 ("No fan in the candidate table reaches the normal mode") and parts of headline 7 ("no steady-state condensation", "the exhaust fogs") were fixed text. With the corrected data the VH blower does reach 5.0 L/s on the brief default (in stall), so the fixed sentence would have been false. The V1 shut-off pressure was also hard-coded | Sentences now follow the results; V1 shut-off is read from the fan data |
| 4 | minor | Noise convention. Catalog dBA is a free-field level (K04 10.2), but `specific_sound_level` and `duty_noise` converted with the hemispherical +/-8 dB and L_s = 39. The duty-law dBA values were right only because the two errors cancelled. The specific levels were 3 dB low, and the report labelled the duty-law and ASHRAE columns as on-a-table levels. Section 10 compared the model's free-field 49 dBA with K04's on-a-table 48.5 dBA (K04's free-field figure is 45.5 dBA) | Spherical +/-11 dB, L_s = 42 dB(A) (duty-law dBA unchanged); labels and section 10 corrected |
| 5 | minor | ASHRAE Kw converted to SI with +45 dB while the comment said +45.3 (the exact value is 45.33). The handbook Kw is for one side only | Kw stored in I-P form and converted exactly; inlet + outlet summed (+0.3 dB in that column) |
| 6 | minor | research/P01 converts 0.977 inH2O to "248 Pa"; it is 243 Pa (24.8 mmH2O) | 243 Pa used; P01 itself left unedited (another agent's file) |
| 7 | minor | Stale text. The README CFD paragraph quoted `_test1` log values that the re-run test case no longer prints, and several figure footnotes said all fan data were recalled | Updated (section 10, figure notes) |
| 8 | minor | Charts. fig01 overprinted "normal" and "max" when the two points coincide. fig10 hard-coded "about 46 Pa", and its legend covered a fan-limit label | Merged labels; value computed; axis range and labels adjusted; fig05 and fig10 now show the web-checked fans |
| 9 | minor | Cell data. The 3000 mAh (Samsung 30Q class) cell was given a 60 C discharge limit; its datasheet (P03) says 75 C, with charging to 50 C | `data/batteries.json` updated (the transient check keeps its 60 C limit, which is conservative) |

**Checked and found correct** (no change): Idelchik perforated plate (Diagram 8-3, including
tau = (2.4 - l)10^-phi with phi = 0.25 + 0.535 l^8 / (0.05 + l^7), which reproduces the tabulated tau
values), screen and orifice coefficients; Ergun; radial-slot Poiseuille and Blasius integrals;
Hyland-Wexler constants and humidity ratio; Sutherland viscosity; VDI 2052 / ASHRAE plume constant
(18 m^(4/3) W^(-1/3) h^-1 = 0.005 in SI) and the MTT equivalent; affinity laws with density; the
operating-point solver (takes the highest-flow intersection, which is the stable one; fan and system
are inverse-consistent, residual 5e-7 Pa); conservation in the parallel inlet network; the thermal
balance (no double counting of the vapour or of the air-wash film, closure 1e-12 W); dB sums and
distance law; battery arithmetic; every K04 conversion from CFM and inH2O/mmH2O to SI.

**Independent hand calculations** (separate script, own property routines, no import of the model),
model value in brackets: media area 699.0 cm2 (699); media velocity 8.26 cm/s and media dP 195 Pa
(8.3, 196.6); dome under-pressure 9.35 Pa and 67.9 % air-wash (9.35, 67.9 %); intake band 8.68 Pa
(8.73); target wheel on Variant B at 5 L/s: 5,023 rpm, 3.42 W, 26 % wire-to-air, 48.9 dBA bare,
52.4 dBA duty law (5,024 rpm, 3.4 W, 26 %, 48.9, 52.4); runtime 134.5 min (134.4); dew point
44.8 C and RH 45 % (44.8, 45 %); exhaust temperature from 205 W: 61.2 C (61.1); plume at 115 mm,
250 W: 8.88 L/s (8.88); Ergun bed 45.5 Pa (45.6); battery at 3 W 160.3 min (160.3); Delta BFB1012VH
on the brief default: 4,486 rpm, 10.6 W, 64.9 dBA, in stall (4,485, 10.6, 64.9, in stall). The
steam-burst capacity is 3.40 g/s by hand against 3.3 in the model, because the model takes the gas
density at ambient humidity. That difference is not corrected; the 3 % is inside the meaning of the
number.

**Not fixed, for the reader to weigh:**

* The glass is treated as an opaque grey body. Soda-lime and borosilicate glass transmit part of
  the pan's emission below about 4.5 um (roughly a quarter of the 230 C black-body spectrum), so
  the glass absorbs less than modelled and some radiation reaches the room. The model therefore
  over-predicts the glass temperature. The CFD case makes the same assumption.
* Filter-loading life uses the media's MPPS efficiency at the reference velocity for the fine-smoke
  mass. This is order-of-magnitude only, like the 10 g/m2 doubling constant behind it.
* Fan sound is not corrected for gas density. The hot gas is about 13 % lighter, which is worth
  roughly -1 dB, so the estimate is slightly conservative.
* Every fan curve is still a generic shape between free air and shut-off. Even the web-checked
  entries have only their end points confirmed, and the Same Sky CBM-7530BF-160 shut-off and noise
  are only partly confirmed (P01 quotes 58 dBA, while the part code suggests 54).
* The model is not calibrated. Against the unconverged `_test1` CFD log the make-up split agrees
  (71 % vs 70 % air-wash), but the mean glass temperature does not (86 C vs 63 C).

**23 Nov 2026, V2 final additions.** Independently reviewed; findings, fixes and open points are in
section V2.12 near the top of this file.
