## Independent review (2026-11-23)

Adversarial review of the airflow fix by an engineer who did not do the work. The aim was to break two claims: that the fixed interior sweeps the dome, and that the exhaust no longer returns to the inlet. Scope: lead decisions 8, 9, 10 and 12; this report; `interior_results.md`, `exterior_results.md`, `winner_geometry.json`; the `fix_*` cases; `analysis/model/results/v2_fix.md`. Every check below was made from the stored fields or from new runs, not from the reports. New runs are the cases `cases/fix_rev_*` (drivers `review_chain_A.sh`, `review_chain_B2.sh`, `review_chain_C.sh`; exterior definitions in `cases_extra.json`; at most two solvers at a time, all under nice). Review scripts and their outputs are in `review/` (`review/README.md`). All numbers are model estimates, not measurements.

### Verdict in plain words

PENDING_VERDICT

### 1. Geometry as meshed (`review/rev_geometry.py`, `review/geometry_fix_cpl_Q4.json`)

Measured from the mesh of `fix_cpl_Q4` (boundary edges and cell zones), against 10.2 / 12.2 and `winner_geometry.json`:

| Item | Required (10.2, 12.2, winner_geometry.json) | Meshed | Verdict |
| --- | --- | --- | --- |
| Glass | R 172 outer, 3.0 mm, z 0 at the hole edge r 46, edge r 140 | top z 0.000 at r 46, -65.81 at r 140; inner-surface nodes within 0.002 mm of R 169 | matches |
| Air-wash nozzle | 2.0 mm normal to the glass at the lip r 76 | 2.000 mm normal from r 73.5 to the lip tip at r 76.0 (5.14 mm at r 68, 3.87 at r 70) | matches the model; CAD has a crest at r 75.5 after a shorter contraction (4.10 mm at r 74), listed in "as built" |
| Drum | r 74, solid to z -36 | r 74.0 from z -17.7 (under the lip) to -36.0 | matches |
| Flange | r 50 to 74, underside z -36 | r 50.0-74.0, underside -36.0, top -35.0, flat | matches the model; as built it falls 1 mm outward (not re-run) |
| Perforated cone | (50, -36) to (41, -43) | porous zone centroids r 40.5-49.9, z -42.9 to -35.1, 1.16 mm normal thickness, 404 cells (about 7 across) | matches |
| Dish | r < 41, underside z -43 | r 0-41.0, z -43.0 / -42.0 | matches |
| Pleat pack, honeycomb | r <= 69, z -31 to -21; r < 33, z -14.5 to +6.5 | zones r 0.5-68.8, z -30.8 to -21.2; r < 32.9, z -14.4 to +6.1 (centroids) | matches |
| Seat, pan | seat plane z -73; 12 in pan | rim underside -73.0, seat slit 0.75 mm, pan rim r 147.5-150.5, floor z -123.75, r 125 | matches |
| Make-up inlet | top of the hub annulus r 36.5-42 | r 36.5-42.0 at z +3.7 | matches |

Resolution: 14-16 cells across the 2 mm nozzle (first cell 0.06 mm), wall y+ on the glass 1.5 mean, 3.1 max; across the wall jet the first cell is 0.07-0.09 mm and the spacing grows to about 0.25 mm at 0.25 mm from the glass. No geometry error was found.

### 2. Convergence and balances of every reported case

Read from each case's `metrics.json`, `system/controlDict` and `log.solver`. Every reported value is an average over the last 600 iterations (fieldAverage `timeStart` checked in each controlDict).

| Case | Iterations | Averaging window | Mass imbalance (%) | Energy imbalance (%) | Fume imbalance (%) | Exhaust / glass T pk-pk in the window (K) | Dome fume change over the last 2 radiation stages (%) | Final residuals Ux / h / p_rgh |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| fix_cpl_Q4 | 8700 | 8100-8700 | -0.0000 | -0.009 | 0.000 | 0.004 / 0.0013 | -0.00 | 4e-07 / 1e-04 / 2e-04 |
| fix_cpl_Q3 | 16300 | 15700-16300 | -0.0000 | -0.001 | -0.009 | 0.011 / 0.0005 | -0.26 | 1e-07 / 8e-05 / 1e-04 |
| fix_cpl_Q6 | 8700 | 8100-8700 | -0.0000 | -0.024 | 0.001 | 0.005 / 0.0009 | -0.01 | 4e-07 / 2e-04 / 2e-04 |
| fix_cpl_Q4_leaky_i2 | 16100 | 15500-16100 | -0.0000 | -0.001 | 0.001 | 0.004 / 0.0028 | 0.01 | 3e-07 / 6e-05 / 1e-04 |
| fix_cpl_Q4_pan260_i2 | 16100 | 15500-16100 | 0.0000 | -0.008 | -0.000 | 0.007 / 0.0020 | -0.00 | 5e-07 / 1e-04 / 2e-04 |
| fix_cpl_Q4_10in_i2 | 8700 | 8100-8700 | 0.0000 | -0.009 | -0.000 | 0.003 / 0.0008 | -0.00 | 2e-07 / 1e-04 / 2e-04 |
| fix_cpl_Q4_sc | 5600 | 5000-5600 | 0.0000 | -0.008 | 0.002 | 0.003 / 0.0012 | 0.10 | 3e-07 / 1e-04 / 2e-04 |
| fix_cpl_Q4_glassout | 11900 | 11300-11900 | -0.0000 | -0.009 | -0.000 | 0.004 / 0.0012 | -0.00 | 4e-07 / 1e-04 / 2e-04 |
| fix_int_step50w | 5000 | 4400-5000 | -0.0000 | -0.007 | 0.000 | 0.002 / 0.0006 | 0.01 | 2e-07 / 1e-04 / 2e-04 |
| fix_int_step50 | 7400 | 6800-7400 | -0.0000 | -0.009 | 0.001 | 0.002 / 0.0007 | 0.04 | 2e-07 / 1e-04 / 2e-04 |
| fix_int_step50_hot | 6800 | 6200-6800 | -0.0000 | -0.008 | 0.005 | 0.005 / 0.0005 | 0.11 | 2e-07 / 1e-04 / 2e-04 |
| fix_int_step50_sc | 6800 | 6200-6800 | -0.0000 | -0.008 | 0.001 | 0.003 / 0.0007 | 0.06 | 2e-07 / 1e-04 / 2e-04 |
| fix_int_step50_fine | 5000 | 4400-5000 | 0.0000 | -0.006 | -0.001 | 0.006 / 0.0004 | -0.03 | 1e-07 / 4e-05 / 8e-05 |
| fix_int_step50_Q3 | 11100 | 10500-11100 | -0.0000 | -0.003 | -0.006 | 0.004 / 0.0005 | -0.20 | 1e-07 / 5e-05 / 1e-04 |
| fix_int_base | 7400 | 6800-7400 | -0.0000 | -0.018 | -0.021 | 0.033 / 0.122 | -0.63 | 4e-07 / 1e-04 / 2e-04 |
| fix_int_noz3 | 4200 | 3600-4200 | -0.0000 | -0.037 | -0.062 | 0.170 / 0.374 | -2.25 | 5e-07 / 1e-04 / 3e-04 |
| fix_int_noz15 | 4100 | 3500-4100 | -0.0000 | -0.020 | -0.023 | 0.103 / 0.363 | -1.18 | 5e-07 / 1e-04 / 2e-04 |
| fix_int_step40 | 4100 | 3500-4100 | -0.0000 | -0.006 | 0.010 | 0.048 / 0.001 | 0.74 | 2e-07 / 2e-04 / 2e-04 |

The winner and every coupled case are converged to a fixed point (window variation of a few mK, balances 0.03 % or better), unlike the failed geometry (3-4 K swings). Two exceptions, neither affecting a pass/fail call: **Low (`fix_cpl_Q3`) is still drifting.** Its flushing went 1.307 / 1.347 / 1.391 L/s at 8,700 / 11,900 / 16,300 iterations (dew point 63.0 / 62.6 / 62.1 C); the drift is slowing (0.26 % of the dome fume over the last 800 iterations) but not finished, so Low's flushing may end a few per cent higher and its dew point 0.3-0.5 K lower (estimate). The rejected 1.5 and 3.0 mm nozzle variants were stopped while still drifting by 1-2 % per 800 iterations; their rank does not depend on it. Exterior: in the escaped cases the make-up tracer varies by less than 1e-6 over the window; final residuals 1e-3 to 1e-4.

### 3. Short-circuit recomputed independently (`review/rev_shortcircuit.py`)

The reported metric follows contours of the Stokes stream function. The review traced pathlines instead: RK4 in arc length through the iteration-averaged velocity, interpolated linearly on the mesh's own triangulation (so no interpolation across the lip or the cap), no-slip wall nodes, 200 seeds at equal mass shares just below the hub-annulus inlet (from the inlet face mass fluxes), each followed until it enters the cone layer or the basket.

| Case | Short-circuit, reported / review trace (%) | Passes r 120 or goes below the dish, reported / trace (%) | Lowest fresh-air path above the pan floor, trace (mm) |
| --- | --- | --- | --- |
| fix_cpl_Q4 (Medium) | 0.5 / 0.0 | 99.5 / 100 (r 120: 100, below the dish: 100) | 33.2 |
| fix_cpl_Q4_sc | 0.5 / 0.0 | 99.5 / 100 | 33.2 |
| fix_cpl_Q3 (Low) | 0.5 / 0.0 | 99.5 / 100 | 33.9 |
| fix_cpl_Q6 (High) | 0.5 / 0.0 | 99.5 / 100 | 32.8 |
| fix_cpl_Q4_pan260_i2 | 0.5 / 0.0 | 99.5 / 100 | 33.2 |
| fix_cpl_Q4_10in_i2 | 0.5 / 0.0 | 99.5 / 100 | 31.5 |
| fix_cpl_Q4_leaky_i2 | 0.5 / 0.0 | 99.5 / 100 (r 120: 0: the jet leaves the glass at r 113; below the dish: 100) | 47.4 |
| fix_int_step50w (25 C) | 0.5 / 0.0 | 99.5 / 100 | 33.4 |
| fix_int_base (cone at r 64) | 0.5 / 0.0 | 99.5 / 100 (r 120: 0) | 53.2 |

All 200 paths reach the basket in every case, none stalls. The reported 0.5 % is one slice of 200: the contour level nearest the annulus wall, whose polyline runs along the wall and into the cap (entry point (72.3, -15.6), inside the slot). It is an artefact of the contour method; the true mean-flow short-circuit is 0.0 % (to one slice in 200). The claim stands, with margin, against the 20 % criterion. This is a mean-flow measure; the turbulent exchange it ignores is what the flushing number (section 6) measures.

### 4. Hysteresis on the chosen wide cone, coupled Medium (10.5: "same result from a still hot dome and from the short-circuit solution")

The interior study ran both starts only on the narrow cone (step50); on the chosen wide cone (step50w) only the short-circuit start was run (`fix_cpl_Q4_sc`). The review ran the still-hot-dome start on the coupled winner (`fix_rev_Q4_hot`: fresh case, gas at 150 C and at rest, then the schedule of `fix_int_step50_hot`, 6,800 iterations) and, as a harder test of the two-state jet question, a start from the fully separated jet of the outboard-cone baseline (`fix_rev_Q4_sep`: fields of `fix_int_base`, jet off the glass at r 108 and the outer glass in fume, mapped onto the winner mesh).

| Quantity | Warm start (reported `fix_cpl_Q4`) | Short-circuit start (reported `fix_cpl_Q4_sc`) | Still hot dome (review `fix_rev_Q4_hot`) | Separated-jet start (review `fix_rev_Q4_sep`) |
| --- | --- | --- | --- | --- |
PENDING_HYST_TABLE

PENDING_HYST_TEXT

### 5. Mesh, the jet's Reynolds number and the turbulence model (`review/rev_jet.py`)

**What Reynolds number means here.** With 3.9 L/s through a 2.0 mm gap at r 76 and 36.7 C air, the nozzle runs at Re = U h / nu = 510 on the gap (1,020 on the hydraulic diameter 2h; 380 / 760 at Low / High). Re on the gap equals Q / (2 pi r nu), so it does not depend on the gap: a 1.5 or 3 mm nozzle has the same Re. That is laminar channel flow in the nozzle. The wall jet that leaves it runs at Re = u_max y_half / nu = 590-640 from the lip to r 100 (y_half = outer half-width, 1.8-3.0 mm). A plane wall jet is unstable from a Reynolds number of the order of 50 on that scale, so the real jet will roll up and become transitional within a short distance; it is neither the laminar flow a laminar model gives nor the fully turbulent flow RANS models are calibrated for. The dome is a natural-convection enclosure at Ra about 3e5 (pan cell) to 5e6 (whole dome): laminar to transitional, with unsteady plumes. The k-omega SST model has no transition model; in the winner it puts only 1-10 times the molecular viscosity into the jet (1.3 in the nozzle on average, coming from the 3 % intensity imposed at the make-up inlet) and 11 times on average into the dome (35 at most). So the RANS answer sits close to its laminar limit and depends on the closure and on the inflow turbulence, not only on the mesh. Steady RANS also cannot represent transition, jet flapping or the unsteady pan plume. Trust in it therefore rests on brackets, and the brackets disagree on the key claim:

| Quantity | Reported `fix_cpl_Q4` (35,719 cells) | Finer mesh, all sizes / 1.5 (`fix_rev_Q4_fine`, 64,006 cells) | Nozzle 28 cells across, wall-jet cells about half (`fix_rev_Q4_jet`) | Laminar, no turbulence model (`fix_rev_Q4_lam`): 600-iteration mean (range over 4 snapshots) | More turbulent make-up inflow, 10 % intensity, 1 mm mixing length (`fix_rev_Q4_turb`) |
| --- | --- | --- | --- | --- | --- |
PENDING_MESH_TABLE

PENDING_MESH_TEXT

### 6. Humidity: passive-scalar limits and the basis of the dome dew point (`review/rev_humidity.py`)

**(a) Two averages are mixed.** The flushing flow is Q / s_dome with s_dome the *volume* mean of the fume in the dome. The reported dome dew point (57.9 C at Medium) is the dew point of the *dry-air-mass* mean mixing ratio, which weights the cool, clean upper dome more. Both are legitimate averages, but they are not the same basis, and the criteria of 12.2 item 5 and 12.3 item 1 pair them:

| Case | Flushing, volume basis / mass basis (L/s) | Dome dew point, mass basis as reported / volume basis (C) | Dew point 10-20 / 20-33 mm above the pan floor (C) | Dome volume with a local dew point above 60 C (%) |
| --- | --- | --- | --- | --- |
| Medium `fix_cpl_Q4` | 1.80 / 2.03 | 57.9 / 59.8 | 66.9 / 64.2 | 27 |
| Low `fix_cpl_Q3` | 1.39 / 1.56 | 62.1 / 64.0 | 69.4 / 68.8 | 50 |
| High `fix_cpl_Q6` | 2.91 / 3.24 | 50.3 / 52.1 | 58.6 / 56.4 | 21 |
| Leaky seat `fix_cpl_Q4_leaky_i2` | 1.39 / 1.54 | 62.3 / 64.0 | 69.5 / 69.5 | 63 |
| 260 C pan `fix_cpl_Q4_pan260_i2` | 1.76 / 2.01 | 58.0 / 60.2 | 67.3 / 64.5 | 27 |
| 10 in pan `fix_cpl_Q4_10in_i2` | 2.37 / 2.67 | 53.4 / 55.3 | 64.3 / 61.5 | 15 |
| step50, standard mesh (25 C air) | 1.82 / 2.06 | 57.6 / 59.6 | 66.3 / 64.1 | 26 |
| step50, finer mesh (25 C air) | 1.73 / 1.97 | 58.3 / 60.4 | 67.8 / 65.1 | 28 |

With one consistent basis (s = Q / Q_flush, 0.3 g/s, w_room 0.0099), a 60 C dome dew point corresponds to 1.78 L/s of flushing and 65 C to 1.30 L/s, not the 1.67 and 1.25 L/s quoted in 12.3 item 1 (those pair the mass-basis dew point with the volume-basis flushing). Consequences: **the Medium target (60 C) is met on the reported basis with 2.1 K to spare, but on the volume basis it is met by only 0.2 K (59.8 C), and on the finer mesh it would be about 60.4 C, over the target** (step50 fine mesh; PENDING_FINE_DEW). **Low is 64.0 C on the volume basis, 1 K under the 65 C hard limit** (the "about 3 K to spare" of 12.5 item 2 holds only on the mass basis). The leaky seat is 64.0 C on the volume basis. The criterion needs one stated basis; whichever is chosen, the margin at Medium and Low is small.

**(b) The air over the food is not swept.** The fresh-air loop turns 33 mm above the pan floor. Below it the pan holds about 1.8 L of recirculating air (the pan below the seat plane is 3.0 L, 61 % of the 4.86 L dome), renewed only by the plume along the hot pan wall and by mixing. Its humidity is well above the dome mean: dew point 81 C in the first 5 mm over the floor, 71 C at 5-10 mm, 67 C at 10-20 mm and 64 C at 20-33 mm (vapour mole fraction 0.49 / 0.32 / 0.27 / 0.24). The lowest 20 mm are above the 65 C hard limit if it were applied locally. The dome mean hides this. The founder answer "food should sear rather than steam" rests on the mean; the layer that touches the food is more humid. Relative humidity stays low there (7-21 %) because the air is 100-165 C, so nothing condenses on the food side, but the fog test should time the clearance near the food, not only under the glass (the interior study already says so).

**(c) Passive-scalar limits.** At the volume-mean state the vapour mole fraction is 0.19 (0.49-0.74 next to the floor). Water vapour is lighter than air: at 0.19 it lowers the density by 7.4 %, the buoyancy of about 29 K of extra temperature; the model ignores it (the pan plume would be stronger; direction of the effect on flushing not known). The steam's own volume (0.3 g/s is 0.51 L/s at 100 C, 9.2 % of the molar exhaust flow) is not in the CFD: its outlet condition holds the dry-air mass flow, which matches the 1-D model's convention (it sizes the fan for 4.0 L/s of air plus the steam, 5.10 L/s at the fan). If the fan were instead held at the dry-air volume, the dry air would fall 9 % and the dew points would rise by about 1.5 K (estimate). No condensation or latent heat is needed in steady state: every wall is 15 K or more above the local dew point, and the glass minimum (19.5 K) sits at the hole edge, where the glass is washed by make-up air and the margin is simply make-up temperature minus the room dew point (13.9 C). The start-up transient (cold glass under a steaming pan) is not modelled.

### 7. Exterior: does the exhaust come back?

**Tracer balance recomputed from the fields** (iteration-averaged `phiMean`, `sMean`; seam source against the sink and the room boundaries):

| Case | Tracer in at the seam (g/s) | Into the make-up sink (% of the exhaust) | Out through the room boundaries (g/s) | Imbalance (%) | Largest tracer in any cell within r 75, z -10 to +15 |
| --- | --- | --- | --- | --- | --- |
| `fix_cpl_ext_Q4` (Medium, coupled) | 4.7348 | 0.0000 (5e-11 kg/s) | 4.7369 | -0.044 | 4e-07 |
| `fix_a30_fromB` (Medium, study) | 4.7348 | 0.0000 | 4.7371 | -0.048 | 2e-06 |
| `fix_cpl_ext_Q3` (Low, coupled) | 3.5511 | 0.0000 | 3.5554 | -0.121 | 6e-07 |
| `fix_cpl_ext_leaky_v2` (leaky seat) | 4.7348 | 0.0000 (seat sink 2e-12 kg/s) | 4.7340 | 0.018 | 4e-08 |
| `fix_base10` (10 deg, captured) | 4.7348 | 83.75 | 0.7691 | 0.003 | 0.97 |
| `fix_base15_fromB` (15 deg, captured) | 4.7348 | 81.78 | 0.8628 | -0.006 | 0.93 |

The balances close and the reported shares are reproduced (83.75 % and 81.78 % captured; 0.0000 % escaped). In the escaped pattern no exhaust tracer comes within reach of the inlet at all (largest value 1e-6 near the drum foot): the 0.0 % is not a rounding of a small number. Every coupled exterior run was confirmed to start from the captured field of `fix_base10` (`ext_setup.json`: `init_from`, same mesh). Mass imbalance 1e-7 to 1e-6 kg/s.

**Attacks on the 30-degree seam.** The ruling allows 30 -3 / +3 degrees, but 27 degrees was never run, and 25 degrees fell back once into the captured pattern at switch-on (fix_a25_T30_fromB: one excursion to 38 % before letting go). The weakest jet (Low at switch-on, 3 L/s with a 30 C exhaust) was not run either. The review ran all three from the captured field:

| Case | Seam (deg) | Flow (L/s) | Exhaust (C) | Start | Excursions into the captured pattern (inlet tracer up through 0.2) | Highest inlet tracer after iteration 100 | Exhaust drawn back at the end (%) |
| --- | --- | --- | --- | --- | --- | --- | --- |
PENDING_EXT_TABLE

PENDING_EXT_TEXT

### 8. The 1-D model against the CFD pressures it is calibrated to

Every CFD number quoted in `analysis/model/results/v2_fix.md` (dome under-pressure; room to the top of the carbon as a total-pressure difference; cone, pack and honeycomb) matches the stored metrics to the printed digit. C = 1.333 and the chimney-mouth K = 1.73 are fitted on `fix_int_step50w`, so that case agrees by construction; the coupled runs (0.0 % at Medium, -0.3 % at Low) and the other 2 mm cases (within 1.7 %, the narrow r 40 cone -4.2 %) are real checks. Dome suction mean / least: model 14.1 / 23.7 / 49.5 and 7.3 / 12.6 / 26.3 Pa against coupled CFD 13.9 / 23.8 / 51.0 and 7.2 / 12.7 / 28.0 Pa at Low / Medium / High. One stale input: the model was generated from `fix_cpl_Q3` at 8,700 iterations; with the final run its Low exhaust is 80.2 C (published 79.7 C) and High 62.0 C (published 62.5 C), recomputed in memory; Medium is unchanged. A dated note was added to `v2_fix.md`; its outputs were not regenerated (other authors are reading them; the changes are 0.5 K).

### 9. Corrections made in place

1. **This file** (`fix_final.md`) and `fix_final.json`: the criteria rows for short-circuit, dome flushing, dome dew point and hysteresis, the "Read first" block, the steam answer and two limits now carry the review's findings (each replacement is listed in `review/review.json` under `md_replacements`, so `fix_final_report.py` re-applies it, and appends this section, whenever the report is regenerated; `fix_final.json` gains the key `independent_review`). The previous wording "on a finer mesh it is about 1.71 L/s (estimate)" was an extrapolation from the narrow cone (-5 %); the finer-mesh run on the chosen wide cone gives 1.790 L/s (-0.7 %), so that estimate is withdrawn.
2. `interior_results.md`: the criteria table and the winner summary printed 99.5 % as "100 %" (lead decisions 12.3 item 17); now 99.5 % with the review's trace (100 %) beside it. The generators (`interior_report.py`, `interior_writeup.py`) print one decimal. The "Read first" note about the finer mesh carries the same correction as item 1.
3. `analysis/model/results/v2_fix.md`: dated review note (stale Low input, dew-point basis, make-up path loss); its numbers were not regenerated (section 8).
4. `analysis/cfd/README.md` section 15: a short review subsection pointing here.
5. `fix_final_report.py`: re-applies the review's corrections and appends this section on regeneration (no other change).

No CFD result of the study was changed: every review run is a new case `fix_rev_*`, and no provisional, `final_*` or reported `fix_*` case was modified.

### 10. Not fixed, and why

* **The laminar / turbulent question is not settled.** A steady laminar solve has no fixed point here, and a transient run (buoyantPimpleFoam) at the nozzle's cell size (0.06 mm, about 5.5 m/s) needs a time step near 1e-5 s, i.e. days of machine time for the 10-20 s a dome needs to settle; not feasible on this shared machine. The Rev A smoke test is the arbiter (section 12).
* **The basis of the dome dew point** is a criterion question for the lead: lead decisions 12.3 item 1 (60 C ~ 1.67 L/s, 65 C ~ 1.25 L/s) pairs two bases; on one basis the pairs are 1.78 and 1.30 L/s. The review did not edit the decision record.
* **1-D model outputs** not regenerated (stale Low input, 0.5 K; section 8).
* **Not run:** a leaky seat at Low (estimate: least suction about 3 Pa, still inflow everywhere at about 1.6 m/s, dew point probably over 65 C on the volume basis); the nozzle gap tolerance with the inboard cone (2.0 +- 0.2 mm; Re does not change with the gap); a cold start with cold glass under an already steaming pan (fogging transient); the as-built crest nozzle, the 12 ribs, the hole band and the flange slope (the ribs cannot be represented axisymmetrically); a gas flame; draughts, a cooker hood, a hand; the seam struts.
* The steam's own volume and buoyancy remain outside the model (section 6c, estimates).

### 11. Corrected headline numbers (Medium 4 L/s, 230 C pan, seated rim, 25 C kitchen, still air; estimates)

PENDING_HEADLINE

### 12. What the Rev A smoke and fog tests must settle

PENDING_RISKS
