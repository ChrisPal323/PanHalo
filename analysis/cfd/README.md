# PanHalo V2 - axisymmetric CFD of the dome interior ("coaxial air-wash puck")

Concept-phase airflow and thermal evidence for the fume-capturing pan lid. Steady RANS (k-omega SST)
of buoyant, variable-density air in the dome between a hot pan and the glass lid, with
surface-to-surface radiation and a passive "fume" scalar. The model is a 2-D axisymmetric
5-degree wedge, fully parametric. Every number below comes from the runs in `cases/` and is tabulated in
`results.md` / `results.json`.

> **Final V2 geometry:** sections 1-13 cover the provisional geometry. The runs on the final geometry
> (lead decisions section 8) are in **section 14** and `final/` (`final_results.md`, `final_results.json`,
> figures, streamlines). Headline: on the final geometry the make-up air short-circuits from the slot exit
> straight into the basket band, so the dome is barely ventilated; a 10 mm cap lip does not fix it.
> An independent review (14.9) corrected the exterior case (now about 91 % of the exhaust is re-ingested at
> the inlet gap) and the humidity post-processing; its notes are appended to `final/final_results.md`.
>
> **Airflow fix (current result, 23 Nov 2026):** section 15 and `fix/`. The coupled final runs of the fix
> (inboard perforated cone, 2 mm air-wash nozzle, drum with the seam aimed 30 degrees up) are in
> `fix/fix_final.md` and `fix/fix_final.json`; they supersede the final-geometry results of section 14.

## 1. Bottom line

*Numbers in this section were revised by the independent review (section 13): the energy and fume-scalar
equations of the original runs had not converged, which over-predicted the cartridge-face temperature by
2-5 K and the glass fume exposure by up to 3.5x. All cases were re-converged with a corrected scheme.*

| Question | Answer from the runs (scheme T = air-wash + 0.75 mm rim leak, pan floor 230 C, wall 180 C) |
|---|---|
| Does the air-wash attach and circulate? | **Yes, partly as intended.** The 4 mm radial jet (about 2.2 m/s bulk at 5 L/s) attaches to the glass ceiling, follows the dome down to the rim (every air-wash streamline reaches r >= 128-133 mm), meets the rim-leak jet, and turns inward. But the through-flow turns at **z = 31-37 mm** above the pan floor (32 mm at 5 L/s), not across the food. The lower ~30 mm over the pan is a separate, hot, buoyancy-driven recirculation cell. Fresh air does **not** sweep the food surface, and fumes reach the through-flow by mixing across that interface. |
| Short-circuit from slot to basket band? | **None found for the air-wash** (0 % of air-wash streamlines turn back before 80 % of the rim radius, in every scheme-T case run). With a 2 mm rim gap the rim jet (60 % of the make-up air) does cross straight to the band. Scheme R (rim make-up only) **does** short-circuit: its rim jet crosses at rim height straight into the band and leaves the upper dome stagnant. |
| Dome under negative pressure everywhere at the rim? | **Yes**, at every Q and in every case: gauge pressure on the glass is at most -3.6 Pa (3 L/s), -9.0 Pa (5 L/s), -18.7 Pa (7.5 L/s), and -3.0 Pa with a 2 mm rim gap at 5 L/s. Inflow through the whole rim gap (minimum inward velocity 0.85 / 1.81 / 3.11 m/s; 0.38 m/s with a 0.25 mm gap), zero backflow at either opening, zero fume escape through the openings. *Axisymmetric and draught-free; see limitations.* |
| Q for cartridge-face gas < ~70 C (pan 230 C)? | Mass-flow-averaged face temperature: **74.6 C at 3 L/s, 66.5 C at 5 L/s, 60.5 C at 7.5 L/s** (energy balance closed to < 0.1 %). The mean face reaches 70 C at **about 4.0 L/s** (3.9-4.1 L/s, fit / interpolation). Local peaks on the face are about 8-9 K higher (75.8 C at 5 L/s); keeping the **local maximum** below 70 C needs about 6.9 L/s. **At 5 L/s the face is below 70 C with about 3.5 K margin at a 230 C pan, but not at a 260 C pan (75.3 C);** about 6.6-6.9 L/s is estimated for 260 C (extrapolated, not run). |
| Glass | With the air-wash, mean inner glass is 62.4 C (max 84.5 C, near the rim). The fume scalar on the glass is 0.044 of the mixed exhaust concentration. **Scheme R: glass 86.4 C (max 98.3 C), fume on glass 0.46. The air-wash cuts glass fume exposure by about 10x and the mean glass temperature by about 24 K.** |
| Fan system curve (dome + inlets only) | Static pressure drop from ambient to cartridge face: **7.6 Pa at 3 L/s, 20.1 Pa at 5 L/s, 43.6 Pa at 7.5 L/s** (about 0.8 x Q^2 Pa with Q in L/s). The air-wash takes 67-73 % of the make-up air and the rim leak 27-33 %. Scheme R: 16.2 Pa at 5 L/s. |

**Caveats.** After the review fix the energy balance closes to within 0.1 % and the fume-scalar balance to
within 0.25 % in all 11 cases. Steady RANS of this buoyant enclosure still does not reach an exact fixed
point; the reported fields are averages over the last 600 iterations, over which the face temperature
varies by only 0.02-0.27 K peak-to-peak (0.72 K in the 2 mm rim-gap case). A from-scratch re-run of the
baseline reproduces the re-converged result to 0.05 K. Model limitations (axisymmetric, draught-free,
no food, rim land at pan-wall temperature) are in section 8.

## 2. Geometry (baseline parameters, half section, z up, mm)

```
 z (mm)
 125.8 ........ air-wash inlet (ambient, p0) between basket r=45 and collar r=52
          |  |::|   <- annulus 7 mm wide, 10 mm long
 115.8 ===+  |::|  +=========================  glass ceiling (flat to r=66, hole r=52)
          |  |  ===== deflector flange r=45..64, top 4 mm below glass (= air-wash slot)
          |  |cartridge face r<42 at z=82.8  (CFD OUTLET, fixed mass flow Q)       \  glass dome,
          |  |   (16 mm plenum)                                                     \ elliptical,
  80.3    |  |] band: 3 open annular slots of 2 mm (40 % of 15 mm), r=44..45         \ 65 mm rise
  66.8 ---+--+  solid tray (1 mm, both faces coupled)                                 |
  65.8                                                                                 |
  50.8 .......................................... rim leak gap 0.75 mm, r=140..144 -> ambient
  50.0                                                               /  pan rim land (T_wall)
                                                                   /  pan wall (T_wall, flares 120 -> 140)
   0.0 ===========================================================/   pan floor (T_floor), r <= 120
       r=0 (axis)                     r=120   r=140 r=144
```

Everything is generated from the parameter dictionary `DEFAULTS` in `phgeom.py` (all lengths in mm,
temperatures in deg C). `lift` raises the whole lid and module, so the rim leak is an annular gap of
height `lift` between the pan-rim land and the glass edge. The default 0.75 mm gives 6.8 cm2 at r = 144 mm
(6.6 cm2 at r = 140 mm). The perforated band (40 % open over 15 mm) is modelled as three open annular
slots of 2 mm, an equivalent open area without a porous loss. Scheme R closes the air-wash annulus (no
flange; the glass hole is sealed to the basket) and uses a 1.82 mm rim gap (16.0 cm2 at r = 140 mm).

## 3. Mesh

* gmsh 2-D quad-dominant mesh of the half section with distance-based size fields: walls 0.2 mm held
  for 0.4 mm, growth 0.18, core 2 mm, plus extra refinement along the glass for the wall jet. `phmesh.py`
  converts it in Python to a one-cell 5-degree wedge (`wedge` front/back patches).
* Thin gaps: rim gap 6 cells across (0.125 mm cells at 0.75 mm), air-wash slot 14 cells across (4 mm),
  each band slot >= 8 cells.
* Tray and flange are 1 mm solid stainless plates. Each is modelled as a pair of mappedWall patches with
  conjugate conduction between its two faces (`turbulentTemperatureRadCoupledMixed`).

| Mesh (checkMesh "Mesh OK" for all) | cells | max non-orthogonality | max skewness | max aspect ratio | wall y+ avg / max |
|---|---|---|---|---|---|
| baseline scheme T (`T_Q5`) | 26 613 | 35.9 deg | 1.47 | 3.26 | 0.77 / 5.9 |
| refined, all sizes / 1.5 (`T_Q5_fine`) | 42 699 | 32.6 deg | 1.30 | 2.94 | 0.53 / 4.8 |
| scheme R (`R_Q5`) | 24 816 | 36.0 deg | 1.15 | 3.10 | see results.md |

The refined mesh divides every size-field length by 1.5. The minimum cell counts across the rim
gap and air-wash slot are not scaled, so inside those two gaps the refined mesh is only slightly finer
(rim gap unchanged at 0.125 mm, slot 0.27 vs 0.29 mm). The mesh study therefore tests the dome and
boundary layers, not the gap resolution.

## 4. Physics, boundary conditions, solver

| Item | Setting |
|---|---|
| Solver | `buoyantSimpleFoam` (OpenFOAM v1912, steady SIMPLE). Perfect-gas air, Sutherland viscosity, cp = 1010 J/kgK, gravity -z |
| Turbulence | k-omega SST with low-Re wall treatment (`kLowReWallFunction`, `nutLowReWallFunction`); wall y+ area-average 0.5-1.1, maximum 4-8 (highest at 7.5 L/s) |
| Inlets (top of air-wash annulus; outer edge of rim gap) | `prghTotalPressure`: p0 = hydrostatic ambient at the face height, so the flow split and dome pressure are results. `pressureInletOutletVelocity`, T = 25 C and fume s = 0 on inflow |
| Outlet (cartridge inlet face, r < 42 mm) | `flowRateInletVelocity` with prescribed mass flow = rho(25 C) x Q and a uniform face velocity (as imposed by the filter's resistance). T zero-gradient |
| Pan floor / pan wall + rim land | Fixed T: floor 230 C, wall 180 C in the baseline. The pan-rim land under the leak gap is at wall temperature |
| Glass inner surface | `externalWallHeatFluxTemperature`: 4 mm glass (k = 1.0 W/mK) in series with h_ext = 12 W/m2K to 25 C (U = 11.5 W/m2K), plus the absorbed net radiation |
| Basket wall, band, flange tip, collar | Adiabatic for conduction, re-radiating (absorbed = emitted) |
| Tray, flange | 1 mm stainless plates: conduction between their two faces, plus radiation |
| Radiation | Diffuse-grey surface-to-surface, transparent air. Own axisymmetric ring view-factor model with shadowing (`phrad.py`, verified in section 9). Emissivity: pan 0.8, glass 0.9, stainless 0.3, cartridge face 0.9; openings radiate as black bodies at 25 C. Coupled explicitly: the radiosity is re-solved from the CFD wall temperatures every 300 iterations (relaxation 0.7; 3-4 updates in the original runs plus 2 in the review re-run) and imposed as a linearised wall flux. The enclosure balance closes to 1e-12 W |
| Fume | Passive scalar `s` (`scalarTransport` function object, Sc = 1, Sc_t = 0.85). Fixed flux from the pan floor, scaled so that s = 1 is the fully mixed exhaust concentration (s at the outlet = captured fraction) |
| Water vapour / fog | Post-processing only: 0.3 g/s from the pan floor carried like the fume scalar; dew point at the glass and at the exhaust |
| Discretisation | linearUpwind (U, h, s: implicit upwind matrix + explicit second-order correction), limitedLinear (k, omega), Gauss linear corrected laplacians. h and s are solved without under-relaxation (factor 1). *Review fix, section 13: h and s were limitedLinear with relaxation 0.7 / 0.95, which left both equations unconverged* |
| Iteration schedule (fresh case) | 300 it first order, heavily relaxed -> 1300 it second order -> 5 x (radiation update + 400 it) -> **600 it with iteration averaging (fieldAverage); reported fields are these means** (`run_all.py`, lengthened by the review from 300/700/3 x 300/600, see section 5) |
| Warm-started cases | Cases that change only Q or pan temperature (identical mesh) start from the converged baseline: 400 it + 3 x (radiation + 300 it) + 600 it averaging (`run_case.py --init-from T_Q5`) |
| Review re-run (all 11 reported cases) | Each case continued from its own previous fields with the corrected h/s scheme: 600 it + 2 x (radiation update + 300 it) + 600 it averaging (`review_rerun.py`). The fields in `cases/` and every number in this README are from this re-run |

Why the built-in OpenFOAM radiation models are not used: `viewFactor` ray-traces the 5-degree wedge
faces, not the body of revolution, and `fvDOM` on a one-cell wedge solves the planar 2-D problem. The ring
model gives the axisymmetric exchange directly.

Hand check of the radiation level: a pan floor at 230 C (eps 0.8) facing glass at 62 C (eps 0.9) as
parallel plates gives at most 2.1 kW/m2, or 97 W over the floor area. The model's net emission from the whole pan
is 110 W, of which the glass absorbs 94 W (baseline). Radiation is the largest single heat load on
the glass: it absorbs 94 W, gives 59 W to the air-wash air and loses 35 W to the room.

**OpenFOAM build.** The Ubuntu 24.04 package of v1912 has two defects that make it unusable here (a
SHA1 stream bug that kills every function object, and an aliasing miscompilation in
`fvc::reconstruct` that returns 10^6 m/s velocities). The previous engineer rebuilt the same v1912 sources
with two small patches (`tools/README.md`, `tools/build_of1912fix.py`). `run_case.py` uses those
binaries. Verification is summarised in section 9.

## 5. Convergence

Per-case convergence plots: `figs/<case>_convergence.png` (residuals, monitored face and glass
temperatures, flow split; the curves show the original run and the review re-run, which starts at the
iteration where the review continuation begins). After the review fix (section 13):

* Initial residuals plateau at U 3e-4 - 1.6e-3, h 1e-4 - 9e-4 and p_rgh 0.8-2.3e-2 (slot 6 mm: 1.5e-5 /
  1e-4 / 2.4e-4; 2 mm rim gap: 3.6e-3 / 3.3e-3 / 3.3e-2). The h residual is now the true residual of the energy equation (no
  under-relaxation). Before the fix the logged h residual (4e-4) was that of the relaxed,
  diagonally-modified matrix; the true residual of the unmodified equation was 0.026 (section 13).
  The p_rgh plateau is the pressure-correction residual of the pseudo-unsteady buoyant flow; the
  earlier explanation as a round-off floor of the absolute pressure was not verified and is withdrawn.
* Over the 600 averaging iterations the cartridge-face temperature varies by 0.02-0.27 K peak-to-peak
  (0.72 K for the 2 mm rim gap) and the mean glass temperature by 0.003-0.37 K (0.51 K for the 2 mm gap).
  Before the fix the face temperature "oscillated" by 0.8-4 K (10.7 K for the 2 mm gap); most of that was
  the stagnating energy iteration, not flow unsteadiness. The final 600 iterations are still averaged.
  A transient (buoyantPimpleFoam) run was **not** done.
* Balances: mass < 1e-3 %, energy < 0.1 % (< 0.2 W), fume scalar < 0.25 % in every case.
* History independence: the baseline recomputed from scratch with the corrected scheme
  (`cases/_review_T_Q5_fresh`, 4300 iterations) matches the re-converged `T_Q5` (5400 iterations) to
  0.05 K at the face, 0.03 K on the glass, 0.01 Pa in the dome and 0.03 % in the flow split; the glass fume
  scalar agrees to 4 %. The same from-scratch check with the original scheme had given 72.1 C instead of
  the reported 70.3 C. A from-scratch run stopped at 2500 iterations was still drifting (65.6 C), so
  `run_all.py` now gives fresh cases about 4200 iterations.

## 6. Results

The tables below are copied verbatim from `results.md`, which `phsummary.py` generates from `cases/*/metrics.json`.
All pressures are gauge pressures relative to the hydrostatic ambient at the same height. Flows are in
L/s at 25 C. Fume s = 1 is the fully mixed exhaust concentration.

<!-- RESULTS_TABLES_START -->
#### Flow, pressure, temperature, fume

| Case | Q out (L/s) | Dome gauge p (Pa) | Air-wash (L/s, %) | Rim (L/s, %) | Rim gap u mean / min (m/s) | dp ambient to cartridge, static / total (Pa) | T cartridge face (C): enthalpy / from wall heat | T glass inner avg / max (C) | Heat into air (W) | Fume on glass, s avg | Fume escape via inlets (%) | Fume s at cartridge (mixed = 1) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T_Q5 | 5.00 | -10.98 | 3.49 (70 %) | 1.51 (30 %) | 2.23 / 1.81 | 20.06 / 19.52 | 66.5 / 66.5 | 62.4 / 84.5 | 248 | 0.044 | 8.3e-26 | 1.000 |
| T_Q5_fine | 5.00 | -10.76 | 3.49 (70 %) | 1.51 (30 %) | 2.22 / 1.78 | 19.21 / 18.67 | 66.2 / 66.2 | 61.9 / 83.3 | 246 | 0.038 | 1.5e-25 | 1.000 |
| T_Q7p5 | 7.50 | -23.07 | 5.06 (67 %) | 2.44 (33 %) | 3.59 / 3.11 | 43.56 / 42.35 | 60.5 / 60.5 | 56.8 / 78.0 | 318 | 0.044 | -1.3e-27 | 1.000 |
| T_Q3 | 3.00 | -4.39 | 2.20 (73 %) | 0.80 (27 %) | 1.17 / 0.85 | 7.57 / 7.37 | 74.6 / 74.6 | 71.5 / 93.4 | 178 | 0.064 | 3.6e-24 | 0.999 |
| R_Q5 | 5.00 | -9.63 | 0.00 (0 %) | 5.00 (100 %) | 3.04 / 2.52 | 16.19 / 15.65 | 66.2 / 66.2 | 86.4 / 98.3 | 246 | 0.464 | 2.4e-20 | 1.000 |
| T_Q5_slot3 | 5.00 | -14.09 | 3.20 (64 %) | 1.80 (36 %) | 2.65 / 2.20 | 22.99 / 22.44 | 68.6 / 68.6 | 62.4 / 84.9 | 260 | 0.062 | -9.2e-26 | 1.000 |
| T_Q5_slot6 | 5.00 | -7.92 | 3.80 (76 %) | 1.20 (24 %) | 1.77 / 1.38 | 16.99 / 16.45 | 64.0 / 64.0 | 63.5 / 85.5 | 233 | 0.035 | -1.3e-25 | 1.000 |
| T_Q5_pan180 | 5.00 | -10.69 | 3.44 (69 %) | 1.56 (31 %) | 2.30 / 1.94 | 19.56 / 19.04 | 53.0 / 53.0 | 47.3 / 60.8 | 168 | 0.045 | 8.3e-26 | 1.000 |
| T_Q5_pan260 | 5.00 | -11.16 | 3.51 (70 %) | 1.49 (30 %) | 2.19 / 1.73 | 20.50 / 19.95 | 75.3 / 75.2 | 73.8 / 102.2 | 300 | 0.043 | 3.7e-25 | 1.000 |
| T_Q5_gap0p25 | 5.00 | -21.83 | 4.83 (97 %) | 0.17 (3 %) | 0.74 / 0.38 | 32.23 / 31.68 | 69.1 / 69.1 | 57.5 / 168.0 | 264 | 0.054 | -1.9e-33 | 1.000 |
| T_Q5_gap2 | 5.00 | -3.35 | 1.99 (40 %) | 3.01 (60 %) | 1.67 / 1.26 | 11.13 / 10.61 | 59.4 / 59.5 | 71.1 / 93.2 | 206 | 0.025 | -3.5e-18 | 1.002 |

#### Containment and flow topology

| Case | Max gauge p on glass (Pa) | Gauge p inside rim (Pa) | Backflow at openings (L/s) | Air-wash slot exit bulk u (m/s) | Air-wash streamlines short-circuiting (%) | Air-wash streamlines: min of max r (mm) | Lowest z of any through-flow streamline (mm above pan floor) | Fume s glass max | Fume s dome vol-avg | Radiation absorbed by cartridge face (W) |
|---|---|---|---|---|---|---|---|---|---|---|
| T_Q5 | -8.96 | -10.32 | 0.000 | 2.17 | 0 | 132 | 32 | 0.117 | 1.54 | 0.8 |
| T_Q5_fine | -8.79 | -10.04 | 0.000 | 2.17 | 0 | 132 | 31 | 0.098 | 1.53 | 0.9 |
| T_Q7p5 | -18.68 | -21.41 | 0.000 | 3.15 | 0 | 133 | 31 | 0.113 | 1.46 | 0.8 |
| T_Q3 | -3.64 | -4.17 | 0.000 | 1.37 | 0 | 128 | 37 | 0.181 | 1.77 | 1.0 |
| R_Q5 | -8.65 | -9.46 | 0.000 | - | - | - | 50 | 0.515 | 1.88 | 0.9 |
| T_Q5_slot3 | -12.28 | -13.39 | 0.000 | 2.65 | 0 | 132 | 34 | 0.142 | 1.48 | 0.8 |
| T_Q5_slot6 | -5.97 | -7.35 | 0.000 | 1.57 | 0 | 131 | 31 | 0.102 | 1.60 | 0.9 |
| T_Q5_pan180 | -8.72 | -10.03 | 0.000 | 2.14 | 0 | 132 | 32 | 0.118 | 1.50 | 0.5 |
| T_Q5_pan260 | -9.10 | -10.50 | 0.000 | 2.18 | 0 | 132 | 32 | 0.116 | 1.57 | 1.2 |
| T_Q5_gap0p25 | -17.21 | -20.78 | 0.000 | 3.00 | 0 | 137 | 15 | 0.134 | 1.00 | 0.8 |
| T_Q5_gap2 | -2.95 | -3.19 | 0.000 | 1.23 | 0 | 123 | 50 | 0.055 | 2.56 | 1.0 |

#### Heat budget and wall temperatures

| Case | Pan floor conv (W) | Pan wall conv (W) | Glass conv to air (W) | Basket conv (W) | Pan net radiation (W) | Glass absorbs (W) | Glass to room (W) | T tray (C) | T glass outside avg (C) | Fog margin min (K) | Exhaust dew point (C) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| T_Q5 | 79 | 98 | +59 | +14 | 110 | 94 | 35 | 87 | 61 | 13 | 45 |
| T_Q5_fine | 79 | 95 | +60 | +14 | 110 | 94 | 35 | 87 | 60 | 12 | 45 |
| T_Q7p5 | 108 | 130 | +67 | +14 | 112 | 96 | 30 | 77 | 55 | 12 | 39 |
| T_Q3 | 53 | 67 | +47 | +13 | 106 | 91 | 44 | 103 | 69 | 13 | 53 |
| R_Q5 | 99 | 106 | +30 | +12 | 103 | 88 | 58 | 87 | 84 | 26 | 45 |
| T_Q5_slot3 | 83 | 106 | +59 | +14 | 110 | 94 | 35 | 88 | 61 | 12 | 45 |
| T_Q5_slot6 | 75 | 89 | +57 | +14 | 109 | 94 | 36 | 85 | 62 | 16 | 45 |
| T_Q5_pan180 | 63 | 63 | +35 | +8 | 64 | 56 | 21 | 66 | 46 | 12 | 45 |
| T_Q5_pan260 | 88 | 118 | +78 | +18 | 144 | 124 | 46 | 101 | 72 | 13 | 45 |
| T_Q5_gap0p25 | 99 | 94 | +65 | +10 | 107 | 96 | 31 | 85 | 56 | 13 | 45 |
| T_Q5_gap2 | 74 | 73 | +47 | +14 | 106 | 90 | 43 | 89 | 69 | 12 | 45 |

#### Convergence and balances

| Case | Cells | Iterations | Final residual U / h / p | T cart drift, last stage pk-pk (K) | T glass drift (K) | Mass imbalance (%) | Energy imbalance (% / W) | Scalar imbalance (%) | y+ avg / max | nut/nu max |
|---|---|---|---|---|---|---|---|---|---|---|
| T_Q5 | 26613 | 5400 | 4.8e-04 / 3.2e-04 / 1.2e-02 | 0.056 | 0.008 | -0.0002 | -0.02 / -0.04 | -0.02 | 0.77 / 5.88 | 162.0 |
| T_Q5_fine | 42699 | 5100 | 3.9e-04 / 2.6e-04 / 1.5e-02 | 0.038 | 0.005 | -0.0000 | -0.01 / -0.02 | -0.04 | 0.53 / 4.84 | 197.9 |
| T_Q7p5 | 26613 | 7300 | 3.2e-04 / 3.3e-04 / 8.4e-03 | 0.055 | 0.012 | +0.0000 | -0.02 / -0.06 | -0.02 | 1.06 / 7.61 | 250.7 |
| T_Q3 | 26613 | 7300 | 8.2e-04 / 6.2e-04 / 1.7e-02 | 0.269 | 0.366 | -0.0002 | +0.01 / +0.02 | +0.08 | 0.51 / 4.05 | 91.1 |
| R_Q5 | 24816 | 4300 | 1.6e-03 / 5.0e-04 / 2.3e-02 | 0.023 | 0.009 | -0.0000 | -0.02 / -0.04 | -0.05 | 0.55 / 5.78 | 159.9 |
| T_Q5_slot3 | 26774 | 4300 | 8.0e-04 / 8.6e-04 / 1.8e-02 | 0.063 | 0.019 | +0.0002 | -0.01 / -0.02 | -0.02 | 0.80 / 5.88 | 162.0 |
| T_Q5_slot6 | 26594 | 4300 | 1.5e-05 / 1.0e-04 / 2.4e-04 | 0.070 | 0.157 | +0.0000 | -0.02 / -0.05 | -0.04 | 0.70 / 5.87 | 161.6 |
| T_Q5_pan180 | 26613 | 7300 | 4.5e-04 / 3.3e-04 / 1.1e-02 | 0.042 | 0.003 | -0.0002 | -0.00 / -0.01 | +0.02 | 0.80 / 6.06 | 168.9 |
| T_Q5_pan260 | 26613 | 7300 | 5.2e-04 / 4.1e-04 / 1.3e-02 | 0.077 | 0.010 | -0.0001 | -0.01 / -0.03 | +0.01 | 0.75 / 5.77 | 157.5 |
| T_Q5_gap0p25 | 27997 | 4300 | 5.4e-04 / 4.8e-04 / 1.5e-02 | 0.157 | 0.023 | +0.0001 | +0.02 / +0.04 | -0.02 | 0.96 / 5.91 | 163.4 |
| T_Q5_gap2 | 26677 | 4300 | 3.6e-03 / 3.3e-03 / 3.3e-02 | 0.723 | 0.513 | -0.0005 | +0.08 / +0.16 | -0.21 | 0.54 / 5.81 | 159.0 |

#### Cases

- `T_Q5` - baseline: scheme T, 5 L/s, pan 230 C, slot 4 mm, rim gap 0.75 mm
- `T_Q5_fine` - mesh refinement repeat of the baseline (all cell sizes / 1.5)
- `T_Q7p5` - scheme T, 7.5 L/s
- `T_Q3` - scheme T, 3 L/s
- `R_Q5` - scheme R: no air-wash, 16 cm2 rim gap, 5 L/s
- `T_Q5_slot3` - scheme T, air-wash slot 3 mm
- `T_Q5_slot6` - scheme T, air-wash slot 6 mm
- `T_Q5_pan180` - scheme T, pan floor 180 C (wall 130 C)
- `T_Q5_pan260` - scheme T, pan floor 260 C (wall 210 C)
- `T_Q5_gap0p25` - scheme T, rim leak gap 0.25 mm
- `T_Q5_gap2` - scheme T, rim leak gap 2 mm
<!-- RESULTS_TABLES_END -->

### Figures (`figs/`)

* `<case>_section.png`: half section of speed with stream-function streamlines, temperature (with the 70 C
  isotherm) and fume scalar (log scale), solid parts outlined, mm axes, equal aspect.
* `<case>_zoom.png`: air-wash slot and ceiling jet, rim gap, basket band and cartridge plenum (speed +
  direction vectors).
* `<case>_convergence.png`: residuals and monitors.
* `summary_temperature_vs_Q.png`: exhaust and glass temperature vs Q. (The shaded energy-balance band
  of the original version is no longer drawn: the balance now closes.)
* `summary_pressure_and_split_vs_Q.png`: dome pressure, inlet pressure drop and flow split vs Q.
* `summary_scheme_T_vs_R.png`, `summary_glass_profiles.png`: scheme T vs scheme R (glass fume scalar and
  temperature).
* `summary_sensitivity.png`: slot height, pan temperature, rim gap.
* `summary_heat_budget.png`, `summary_mesh_and_model_sensitivity.png`.

<!-- SENSITIVITY_START -->
### Sensitivity (all at Q = 5 L/s, scheme T, one parameter changed from the baseline)

| Change | Cartridge face, mean (max) C | Glass in avg / max C | Glass fume s | Dome p (Pa) | dp to cartridge (Pa) | Air-wash share |
|---|---|---|---|---|---|---|
| baseline (slot 4 mm, gap 0.75 mm, pan 230/180 C) | 66.5 (75.8) | 62.4 / 84.5 | 0.044 | -11.0 | 20.1 | 70 % |
| mesh refined (sizes / 1.5) | 66.2 (76.0) | 61.9 / 83.3 | 0.038 | -10.8 | 19.2 | 70 % |
| air-wash slot 3 mm | 68.6 (77.1) | 62.4 / 84.9 | 0.062 | -14.1 | 23.0 | 64 % |
| air-wash slot 6 mm | 64.0 (73.9) | 63.5 / 85.5 | 0.035 | -7.9 | 17.0 | 76 % |
| pan floor 180 C (wall 130 C) | 53.0 (59.4) | 47.3 / 60.8 | 0.045 | -10.7 | 19.6 | 69 % |
| pan floor 260 C (wall 210 C) | 75.3 (86.5) | 73.8 / 102.2 | 0.043 | -11.2 | 20.5 | 70 % |
| rim leak gap 0.25 mm (2.3 cm2) | 69.1 (76.1) | 57.5 / 168.0 * | 0.054 | -21.8 | 32.2 | 97 % |
| rim leak gap 2 mm (18 cm2) | 59.4 (73.9) | 71.1 / 93.2 | 0.025 | -3.4 | 11.1 | 40 % |

* **Mesh**: refining all sizes by 1.5 changes the face temperature by -0.3 K, the mean glass temperature by
  -0.5 K, the dome pressure by -2 %, the inlet pressure drop by -4 % and the flow split by < 0.3 %. Those
  results are mesh-converged to engineering accuracy. The glass fume scalar changes by -12 % (0.044 to
  0.038), so use it comparatively (section 7). The gap resolution itself was not refined (section 3).
* **Slot height**: a 3 mm slot gives a faster jet (2.65 m/s), a stronger dome under-pressure (-14.1 Pa) and
  a higher inlet loss (23.0 Pa); it pushes more make-up through the hot rim gap (36 %), which raises the
  face temperature by 2.1 K, and the glass fume rises to 0.062 (+42 %). A 6 mm slot gives a lower loss
  (17.0 Pa), a cooler face (-2.5 K), glass fume 0.035 (-20 %, comparable to the mesh uncertainty of this
  number) and a 1.1 K warmer glass. **On these runs 4-6 mm are both acceptable and 3 mm is the worst of the
  three for the glass.** (The original report's finding that 6 mm doubles the glass fume was an artefact
  of the unconverged scalar equation; see section 13.) The jet attaches and no case short-circuits.
* **Pan temperature** dominates the exhaust temperature. At 5 L/s the face is 53.0 / 66.5 / 75.3 C for
  a 180 / 230 / 260 C floor. The flow field (split, pressures, topology) is almost unchanged. At a 260 C searing
  floor the inner glass maximum reaches 102 C (outer surface 98.7 C, a touch hazard) and 5.4 % of the inner
  glass area is above 100 C.
* **Q needed for a face temperature < 70 C** (mean over the face) at 230 C: about 4.0 L/s (power-law fit of
  the three Q runs, rise ~ Q^-0.37: 3.9 L/s; linear interpolation between 3 and 5 L/s: 4.1 L/s). To keep the
  **local maximum** on the face below 70 C at 230 C needs about 6.9 L/s (interpolated: 75.8 C at 5 L/s,
  68.3 C at 7.5 L/s). At 260 C no run below 70 C was made: the same power law applied to the 260 C point
  *estimates* 6.6-6.9 L/s. With the energy balance closed, the face values carry about +-0.5 K of numerical
  uncertainty (mesh -0.3 K, k-omega convection scheme +0.4 K, section 13), i.e. about +-0.2 L/s in Q; the
  model-form uncertainty (food, rim temperature, draughts, section 8) is larger and not quantified.
* **Rim leak gap.** At 0.25 mm the rim still flows inward everywhere (mean 0.74, min 0.38 m/s), the
  dome is at -21.8 Pa and the air-wash carries 97 % of the make-up air; the through-flow then reaches down to
  15 mm above the pan floor. \* The 168 C glass maximum is a local contact-line effect: the glass edge sits
  0.25 mm above the 180 C rim land, and 0.9 % of the glass area exceeds 100 C (outer surface up to 162 C).
  A real lid touching a hot rim will see this, so the rim seal or land material matters. At 2 mm the rim
  takes 60 % of the make-up air, the dome under-pressure falls to -3.4 Pa (glass at most -3.0 Pa), still with inflow
  everywhere (min 1.26 m/s) and no backflow. As in scheme R, the rim jet then crosses at rim height straight into
  the basket band (lowest through-flow streamline 50 mm above the floor). The air-wash part still attaches.
  With the corrected scheme the 2 mm case converges acceptably (face 0.72 K peak-to-peak, residuals 3-10x
  the baseline, scalar balance -0.2 %); the original "capture 78 %" was balance error.
<!-- SENSITIVITY_END -->

## 7. Balances and known numerical issues (read before using the numbers)

* **Energy balance closes** in every case to within 0.1 % (< 0.2 W): the convective heat entering the air at
  all walls (`wallHeatFlux`) equals the enthalpy leaving minus entering through the openings plus the
  conduction through the openings (about 1.4 W). The two face temperatures in the results table
  ("enthalpy / from wall heat") therefore agree to 0.1 K. In the original runs this balance was open by
  -1 % to -18 % (2-41 W) and the cause had not been found; the review traced it to the energy-equation
  discretisation (limitedLinear + `fvMatrix::relax`), see section 13. The original report's bracket
  ("enthalpy value upper, wall-heat value lower") is withdrawn: the wall-heat value was the closer one.
* **Fume scalar balance closes** to within 0.25 % (0.1 % except the 2 mm rim gap, -0.2 %). Escape through the
  openings is zero in all cases (no backflow faces; diffusive escape against 0.4-3.6 m/s inflow is
  < 1e-17 of the emission), so the capture fraction is 100 % within the balance error. In the original runs
  the scalar balance was open by up to 9 % (22 % for the 2 mm gap) for the same reason as the energy balance.
* **Glass fume scalar is mesh- and scheme-sensitive**: 0.044 (baseline) vs 0.038 (refined mesh), -12 %; and
  +20 % when k and omega are also convected with linearUpwind (section 13). It is a small number set by
  turbulent diffusion across the air-wash jet. Use it comparatively (T vs R 0.044 vs 0.46, trends), not as
  an absolute fouling rate.
* **Turbulence convection scheme**: k and omega still use limitedLinear with relaxation 0.6 (unchanged from
  the original setup). A 400-iteration test with linearUpwind for k and omega as well moved the baseline face
  temperature by +0.4 K, the mean glass by -0.7 K, the dome pressure by 0.7 % and the glass fume by +20 %.

## 8. Limitations - what this model can and cannot support

* **Axisymmetric and steady.** No cross-draughts, no tilted or off-centre pan, no azimuthal
  non-uniformity of the rim leak (a real lid seats unevenly), no discrete perforation jets, no
  time-dependent puffs. The real plume over a searing pan is unsteady. RANS steady-state with iteration
  averaging gives the mean pattern only. A dome under-pressure of 4-19 Pa (3 Pa with a 2 mm rim gap) is small against a kitchen
  draught (a 1 m/s draught has 0.6 Pa dynamic pressure, so the margin is real, but local gusts at the
  rim are not modelled).
* **The food is not modelled.** The pan floor is a uniform 230 C emitting surface. Real food is
  cooler (about 100 C while wet), lumpy, and releases steam and fumes as jets.
* **Pan-rim land at full wall temperature.** The 4 mm land under the leak gap is held at 180 C, so the leak
  air is preheated strongly: 76 W of the 249 W wall heat at 5 L/s comes from that land. A cooler rim
  or a gasket would lower the exhaust temperature. The underside of the glass rim land (`glass_edge`) is
  modelled as adiabatic and re-radiating (it passes the 4-5 W of radiation it absorbs to the gap air) instead
  of conducting into the glass.
* **Perforated band** = three open slots at the same open area, with no porous pressure loss. **Cartridge face** =
  uniform outflow. The filter and fan pressure drop is outside the domain: section 1 gives only the
  "dome + openings" part of the system curve.
* **Water vapour** is a passive post-processed scalar: no condensation, no latent heat, no buoyancy
  effect of the vapour. Fogging is therefore only an indicator, and it ignores the cold-glass start-up transient.
* **Turbulence model**: SST in a transitional buoyant flow (dome Rayleigh number about 5e6). No laminar or
  alternative-model comparison was run (see section 10).
* **Numerics**: the energy and scalar balances close (section 7); the remaining numerical sensitivities are
  the mesh (-0.3 K face, -12 % glass fume) and the k/omega convection scheme (+0.4 K face, +20 % glass fume).

## 9. Verification of the toolchain (`cases/_verification/verification.json`, by `verify.py`)

| Check | Result |
|---|---|
| Velocity reconstruction, stock vs rebuilt binaries vs Python | stock: max error 1.7e6 m/s (defect); rebuilt: 1.6e-8 m/s |
| Hagen-Poiseuille flow in a wedge (Re 126) | pressure gradient error 0.34 %, profile rms error 0.08 % |
| Buoyant square cavity, Ra 1e5 / 1e6 (laminar) | Nu 4.513 vs 4.519 benchmark (-0.13 %), 8.815 vs 8.80 (+0.17 %); hot/cold wall balance 1e-6 % |
| Ring view factors vs analytic (disc-disc, cylinder, annulus with shadowing) | max error 0.22 % (row-sum error 1.8 % before enforcement) |
| Grey enclosure radiation (cylinder) vs analytic | max error 0.49 % |

## 10. Case matrix: what was run and what was not

Run (all with the full staged schedule and 600-iteration averaging): `T_Q5` (baseline), `T_Q5_fine` (mesh
refinement), `T_Q3`, `T_Q7p5`, `R_Q5`, and the sensitivity cases listed in section 6.

* `T_Q5` was computed by the previous engineer as `cases/_test1` with the same parameters and solver
  settings (schedule 300/700/4x300/800 iterations). It was renamed and then continued with the
  600-iteration averaging stage (`cases/T_Q5/provenance.txt`). `T_Q5_fine`, `T_Q7p5` and `T_Q3` also
  received their averaging stage as a continuation (`--avg-only`).
* `T_Q3`, `T_Q7p5` and the pan-temperature cases are warm-started from the baseline fields (same mesh).
* **Not run, because of the 60-75 min time box:** the optional "lid lifted 40 mm" cases at 7.5 and 10 L/s
  (`T_Q7p5_lift40`, `T_Q10_lift40`) and the model-sensitivity cases without radiation (`T_Q5_norad`) and
  without a turbulence model (`T_Q5_laminar`). They are defined in `run_all.py` and run with one command
  (below). Expect the lifted-lid cases to need a transient solver.
* No transient (buoyantPimpleFoam) confirmation run was made.
* **Review re-run:** all 11 cases above were re-converged with the corrected h/s scheme by
  `review_rerun.py` (continuation from each case's own fields, 1800 further iterations), and the baseline
  was additionally recomputed from scratch (`cases/_review_T_Q5_fresh`). The original metrics are kept in
  `cases/<NAME>/metrics_prereview.json` and `results_prereview.json`. `cases/_review_T_Q5_oldscheme` is the
  reviewer's from-scratch reproduction with the original scheme (section 13).

## 11. How to re-run

```bash
cd /home/user/panhalo/analysis/cfd
# one case with any parameters of phgeom.DEFAULTS (mm, deg C, L/s):
python3 run_case.py MYCASE Q_Ls=6 slot_h=5 lift=1.0 T_floor=250 T_wall=200 R_hole=55 H_dome=60 --fresh
# the whole matrix (skips finished cases, at most 2 solver processes at a time):
python3 run_all.py
python3 run_all.py --only T_Q7p5_lift40 T_Q10_lift40 T_Q5_norad T_Q5_laminar   # the cases not run here
# re-post-process finished cases and rebuild results.json / results.md / figures:
python3 postall.py
# review: re-converge the finished cases with the corrected scheme (3 solver processes), hand checks:
python3 review_rerun.py
python3 review_checks.py
```

`run_case.py` does everything for one case: gmsh mesh -> wedge polyMesh -> checkMesh -> OpenFOAM case ->
staged solve with radiation updates -> averaging -> `cases/NAME/metrics.json` -> figures. One case
takes 8-11 min on one core (about 26k cells); the refined mesh takes about 20 min. Schemes: `scheme=T` or
`scheme=R`.

## 12. Files

| Path | Content |
|---|---|
| `phgeom.py` | parameter dictionary and axisymmetric geometry |
| `phmesh.py` | gmsh mesh and wedge polyMesh writer |
| `phcase.py` | OpenFOAM dictionaries and fields |
| `phrad.py` | axisymmetric surface-to-surface radiation |
| `phfoam.py` | OpenFOAM field file reader and writer |
| `phpost.py` | metrics (balances, pressures, temperatures, fume, stream function, flow topology) |
| `phplot.py`, `phcharts.py` | per-case figures, summary charts |
| `phsummary.py` | `results.json`, `results.md` |
| `run_case.py`, `run_all.py`, `postall.py` | drivers |
| `review_rerun.py`, `review_checks.py` | review re-run driver; reviewer's hand calculations (`cases/_review_checks.json`) |
| `results_prereview.json`, `cases/*/metrics_prereview.json` | the original (superseded) results, kept for traceability |
| `cases/_review_scheme_tests.json` | reviewer's one-iteration diagnostic tests of the energy-equation discretisation |
| `verify.py`, `tools/` | toolchain verification, rebuilt OpenFOAM v1912 (see `tools/README.md`) |
| `cases/<NAME>/` | case directories (mesh, final time with averaged fields, logs, `metrics.json`), `cases/<NAME>.run.log` |
| `figs/` | figures |

## 13. Review log (independent CFD review, 2026-11-23)

Scope: README, results, case generator (`phgeom`, `phmesh`, `phcase`, `run_case`), dictionaries and logs of
`T_Q5`, figures; reproduction of the baseline from the generator; hand checks; fixes; re-run of all cases.

### Defect found and fixed: energy and fume-scalar equations were not converged (major)

* **Symptom.** Energy balance open by -1 % to -18 % (2-41 W, always more enthalpy out than wall heat in), fume
  balance open by up to 9 % (22 %), face temperature "oscillating" by 0.8-4 K, root cause listed as unknown.
* **Reproducibility check.** Re-running the baseline from scratch with the unchanged generator and the
  `run_all.py` schedule (`cases/_review_T_Q5_oldscheme`) gave a face temperature of **72.1 C** (reported 70.3 C)
  and an energy imbalance of -17.5 % (reported -10.4 %): the original result depended on the iteration history.
  The first 1900 iterations reproduced the original log digit for digit, so the generator itself is deterministic.
* **Diagnosis** (`cases/_review_scheme_tests.json`). From the original `T_Q5` fields at iteration 3600, one
  iteration with the energy equation solved to 1e-16 (relaxation factor 1) still left -21.0 W (-8.5 %) open. With
  upwind for h the balance closed (-0.06 W), and with "bounded" removed but limitedLinear kept it stayed open,
  so the `bounded` term is not the cause. Removing the `h` relaxation entry altogether (so that
  `fvMatrix::relax()` is not called) with limitedLinear kept closed it too (-0.14 W) and moved the face temperature
  from 69.7 to 67.1 C in that single iteration; the true initial residual of the unmodified equation was 0.026,
  against the 4e-4 shown in the log.
  **Cause:** limitedLinear produces convection matrices that are not diagonally dominant where the cell Peclet
  number is high (jets under the cartridge face, wall jets). `fvMatrix::relax(alpha)`, which OpenFOAM calls
  even for alpha = 1, raises such diagonals to the sum of the off-diagonal magnitudes and adds the deferred
  source (D - D0) * h_old. In those cells each SIMPLE iteration then removes only a small fraction of the error.
  The iteration stagnated away from the discrete solution, and the logged residual (of the modified matrix)
  hid it. The same applies to the fume scalar (relaxation 0.95). The original report's check "relaxation
  0.7 -> 1.0 leaves it unchanged" was correct, but its conclusion was not: relax(1) is not a no-op.
* **Fix** (`phcase.py`). h and s are convected with `bounded Gauss linearUpwind limited` (implicit upwind matrix,
  which is diagonally dominant, plus an explicit, conservative second-order correction) and are not
  under-relaxed (factor 1). A 400-iteration test closed the energy balance at every 50-iteration snapshot
  (|imbalance| < 0.15 W) and reduced the face-temperature oscillation to 0.07 K. k and omega were left
  unchanged; switching them as well changes the face by +0.4 K, the glass by -0.7 K and the glass fume by +20 %
  (reported as a sensitivity, section 7). The fresh-case schedule in `run_all.py` was lengthened to about 4200
  iterations because a 2500-iteration from-scratch run was still drifting.
* **Re-run.** All 11 cases were re-converged (`review_rerun.py`). The from-scratch corrected baseline
  (`_review_T_Q5_fresh`, 4300 it) agrees with the continued `T_Q5` to 0.05 K (face), 0.03 K (glass), 0.01 Pa (dome).

### Effect on the headline results (original -> corrected)

| Quantity | Original | Corrected |
|---|---|---|
| Face temperature 3 / 5 / 7.5 L/s (mean, C) | 77.8 / 70.3 / 63.4 | 74.6 / 66.5 / 60.5 |
| Face local max at 5 L/s (C) | 78.7 | 75.8 |
| Q for mean face 70 C at 230 C | about 5.1 L/s ("5 L/s marginal, about 6 L/s or more") | about 4.0 L/s |
| Q for local face max 70 C at 230 C | about 7.5 L/s | about 6.9 L/s |
| Face at 260 C pan, 5 L/s; Q for 70 C | 77.1 C; about 7 L/s (extrapolated) | 75.3 C; about 6.6-6.9 L/s (extrapolated) |
| Pan 180 C face at 5 L/s | 57.6 C | 53.0 C |
| Glass mean / max, T at 5 L/s | 63.0 / 85.5 C | 62.4 / 84.5 C |
| Glass fume T vs R | 0.058 vs 0.80 (14x) | 0.044 vs 0.46 (about 10x) |
| Glass mean T vs R | 63 vs 91 C | 62.4 vs 86.4 C |
| Slot 6 mm, glass fume and glass mean vs baseline | 0.124 (2x worse), +4.3 K | 0.035 (20 % lower), +1.1 K |
| Heat into the air, baseline | 247-271 W (open balance) | 248-249 W (closed) |
| Mesh sensitivity (face / glass fume) | +0.2 K / -24 % | -0.3 K / -12 % |
| 2 mm rim gap: face; convergence | 63.9 C; 10.7 K oscillation, scalar balance 22 % open | 59.4 C; 0.72 K, balance -0.2 % |

Unchanged within 1-3 %: dome pressures, inlet pressure drops, flow splits, rim-gap velocities, containment
(no backflow, no escape in any case), air-wash attachment and turning height, the radiation load on the glass.

### Items checked and found correct

* **Wedge normalisation.** `full = pi / tan(2.5 deg)` matches the wedge face geometry (points at r * tan(+-2.5 deg)):
  Q out = 5.000 L/s, and the bulk velocities Q / A at the annulus, rim gap and cartridge face agree with the
  CFD face values to 3 digits (`review_checks.py`; a consistency check of the normalisation, not of the physics).
  Front and back wedge fluxes cancel to 1e-17 and the swirl velocity is 2e-15 m/s.
* **Outlet.** `flowRateInletVelocity` with `massFlowRate` = rho(25 C) x Q per wedge; OpenFOAM uses the local
  patch density for the face velocity, so the mass flow (and Q at 25 C reference) is exact. Cartridge-face
  velocity 1.03 m/s = mdot / (rho_gas A).
* **Inlets.** `prghTotalPressure` with p0 = p_amb - rho_amb g z gives static p = p0 - 0.5 rho U^2 on inflow, i.e.
  ambient total pressure at the same height; T = 25 C and s = 0 on inflow; gravity (0 0 -9.81), z up. Gauge
  pressures are taken relative to the same hydrostatic ambient.
* **Orifice equation.** At 5 L/s the air-wash carries 3.49 L/s through its narrowest section (2 pi x 52 mm x
  4 mm = 13.1 cm2, 2.67 m/s): 0.5 rho v^2 / Cd^2 = 8.6-11.7 Pa for Cd = 0.7-0.6, against the CFD dome
  pressure of -11.0 Pa (effective Cd 0.62, the same at 3 and 7.5 L/s). The rim leak (1.51 L/s, 0.75 mm x 4 mm
  laminar slot, entry + Poiseuille + exit loss) gives 7.9 Pa with cold air and 10.7 Pa with air at 100 C,
  against 10.3 Pa from the CFD just inside the rim. Scheme R: 9.0-11.5 Pa vs 9.5 Pa. With the 0.25 mm gap the
  simple slot model under-predicts (11-16 vs 21 Pa) because the gap air is heated strongly by the 180 C land.
* **Energy hand check.** T_face = 25 C + Q_wall / (mdot cp) = 25 + 248.1 W / (5.92 g/s x 1010 J/kgK) = 66.5 C,
  identical to the CFD mass-flow average in every case after the fix (before: 4.3 K apart at the baseline).
* **Wall-jet velocity** Q_aw / (2 pi R_flange h_slot) = 2.17 m/s at 5 L/s, as stated.
* **Radiation.** Grey parallel plates (floor 230 C, eps 0.8, glass 62 C, eps 0.9) give 97 W; the model's
  glass absorbs 94 W of the 110 W net pan emission. The enclosure balance closes to 1e-12 W; the glass surface
  balance (absorbed + convective = conducted to room) to 0.002 W.
* **Averaging.** Face temperature is mass-flow (phi) weighted, glass area weighted, dome pressure volume
  weighted, total pressure phi weighted. Averaging phi and T separately is exact at the outlet (fixed flux)
  and at the inlets (T fixed on inflow).
* **Mesh / wall treatment.** 6 cells across the rim gap, 14 across the air-wash slot, >= 8 per band slot; y+
  average 0.5-1.1, maximum 4-8 with low-Re wall functions (the original "y+ ~ 1 everywhere" was
  corrected). Gap resolution itself was not refined (stated in section 3).
* **Scalar boundary conditions.** `inletOutlet` with s = 0 on inflow could hide escape only through
  backflow faces; there are none, and the diffusive leakage against the inflow is counted separately (< 1e-17).
* **Figures.** Labels, units and the 70 C isotherm are consistent with the data; all per-case and summary
  figures were regenerated from the re-run (the energy-bracket band in `summary_temperature_vs_Q.png` is drawn
  only when the balance is open, so it no longer appears).

### Remaining caveats (not fixed)

* k and omega convection scheme sensitivity (+0.4 K face, +20 % glass fume), mesh sensitivity of the glass
  fume (-12 %); no transient confirmation; the 260 C flow requirement is an extrapolation.
* The explicit radiation coupling had changed the glass absorption by at most 1 W (1.5 W for the 0.25 mm gap)
  at its last update; the glass temperatures carry that small coupling error.
* All model-form limitations of section 8 remain (axisymmetric, no draughts, no food, rim land at pan-wall
  temperature, band without porous loss, passive water vapour). They are larger than the numerical
  uncertainties above and are not quantified by these runs.

## 14. Final geometry (V2 final design, cases `final_*`, outputs in `final/`)

Sections 1-13 above describe the **provisional** geometry and stay as they were (cases `T_*`, `R_*`,
`results.md`, `results.json` untouched). This section covers the runs on the **final** geometry of
`docs/V2_lead_decisions.md` section 8 (with `docs/V2_design_spec_draft.md` sections 2.2, 2.3, 3, 5.1, 5.2 and 6
where section 8 is silent). Results: `final/final_results.md` and `final/final_results.json`.

<!-- FINAL_SUMMARY_START -->
*Generated by `final_report.py` from `final/final_results.json`; details, convergence and the plain-language answers are in `final/final_results.md`.*

| Case | Dome p mean / least neg. glass (Pa) | Make-up / seep (L/s) | Short-circuit (%) | Effective air change (s) | Dome air (C) | Exhaust mean / outlet-face max* (C) | Glass in mean / max (C) | Dome dew point (C) | Energy / fume balance (%) |
|---|---|---|---|---|---|---|---|---|---|
| Medium 4 L/s (baseline) | -11.2 / -11.0 | 3.90 / 0.100 | 100 | 27.8 | 156 | 32.3 / 47.2 | 103.3 / 118.1 | 90 | -0.05 / -0.09 |
| Low 3 L/s | -6.5 / -6.3 | 2.90 / 0.100 | 100 | 31.3 | 159 | 33.5 / 49.2 | 106.6 / 122.2 | 91 | -0.03 / 0.00 |
| High 6 L/s | -24.7 / -24.4 | 5.90 / 0.100 | 100 | 22.4 | 150 | 31.0 / 45.0 | 99.1 / 113.4 | 88 | -0.13 / -0.10 |
| Medium, leaky seat | -6.1 / -5.8 | 2.78 / 1.225 | 100 | 4.0 | 125 | 56.5 / 107.8 | 102.7 / 115.2 | 65 | -0.01 / 0.01 |
| Medium, 260 C pan | -11.3 / -11.1 | 3.90 / 0.100 | 100 | 28.1 | 181 | 33.9 / 52.3 | 123.1 / 141.7 | 90 | -0.06 / 0.02 |
| Medium, cap lip +10 mm | -11.4 / -11.2 | 3.90 / 0.100 | 100 | 9.7 | 136 | 40.6 / 55.6 | 99.5 / 126.3 | 79 | -0.04 / -0.04 |
| Medium, lip +10 mm and band z -26..-33 | -11.4 / -11.2 | 3.90 / 0.100 | 100 | 9.4 | 136 | 40.9 / 53.8 | 99.7 / 126.9 | 78 | -0.02 / 0.00 |

Exterior (Medium, corrected sink condition): 90.6 % of the exhaust is drawn back into the inlet gap (93.0 % of the make-up air is exhaust); make-up air 35.6 C (+10.6 K over the room) one-way, with the 32 C exhaust of the 25 C-inlet interior case.
Closed loop in still air (review estimate, extrapolated, order of magnitude only): make-up air about 97 C, exhaust about 100 C.

\* Outlet-face maximum: boundary-condition artefact, not usable (14.9). Humidity values in this table use the review-corrected post-processing (mixing ratio, IAPWS-IF97); review notes: `final/final_results.md`, section "Independent review", and 14.9 below.

Not run: `final_Q4_band205` (reasons in `final/final_results.md`).
<!-- FINAL_SUMMARY_END -->

### 14.1 Geometry preset `geom=final` (`phgeom.py`: `params(geom='final')`, `build_final`, `final_solids`)

Document frame: z = 0 at the glass top surface at the hole edge (r 46), z up, mm. Half section, axisymmetric.

| Part | Model (mm) | Source |
|---|---|---|
| Glass | 3.0 mm, spherical, outer R 172 (centre z -165.73), inner R 169; inner surface from the nut lip (r 65.7) to the silicone fin (r 124.3); top edge at z -65.8 | lead 8.2 |
| Make-up inlet | top of the hub annulus, r 36.5-42 at z +3.7, ambient total pressure (hydrostatic) | spec 3.2 rows 17, 22 |
| Under-deck entry loss | porous zone (Forchheimer, f = K/L) in the top 4 mm of the annulus, K = 0.90 on the annulus velocity: puck-foot gap K0.5, under-deck channel friction, turn into the annulus K0.5, slot posts K0.3 (4.4 Pa at Medium, same K-set as `analysis/spec_v2`). The 6 hub ribs and the check-skirt (experimental, opens at about 1.5 Pa) are not modelled | spec 2.3, 6.1 |
| Annulus | r 36.5 (well) to 42 (sleeve), z +3.7 to -7.0; sleeve end with R2.4 inner round (CAD v3); well bottom z -12, chimney face r 35 | spec 3.2, CAD v3 |
| Slot roof | sleeve end z -7.0 (r 42-44.75), nut underside straight to z -9.0 at r 56 and on until the nut lip meets the glass (r 65.7, 0.7 mm step), then the glass | CAD v3 `derive()` |
| Slot floor = cartridge top cap | z -13.5 flat to r 42, then the CAD v3 quadratic through (56, -14.6) to the exit at r 72; slot 6.5 mm at r 42, 4.5 mm at r 72 (exit floor z -17.34, roof -12.84) | lead 8.3, CAD v3 |
| Cap edge / basket rim | cap edge r 72 down to z -18, basket rim to r 72.5 | lead 8.3 |
| Basket band | r 72.5, z -18 to -33, 40 % open: 4 annular slots of 1.5 mm (one per 3.75 mm pitch), through a 0.5 mm wall (basket + flame-trap sleeve), no extra porous loss. The cap skirt / G5 bead is assumed not to cover the top of the band (CAD v3 instead moves the band top to -20.5) | lead 8.3 |
| Pleat pack | porous zone r 31-70, from the bottom cap (z -33.5) to 2 mm under the cap (z -15.5 inside r 42, -18.9 at r 70: the pack is potted under the conical cap). Darcy d = 8.96e7 1/m^2 radially and azimuthally (axisymmetric tensor), x100 axially: F9/E10-low glass media 46 Pa at 5.3 cm/s and 23 C (`model/data/filter_media.json`), 0.103 m^2 net (77 pleats, 95 % usable), pleat-channel factor 1.40 (`panhalo_model.pleat_channel_factor` for OD 140 / ID 62); viscosity follows the gas temperature. About 53-61 Pa at Medium | lead 8.3, spec 5.2 |
| Outlet | clean core r < 31 at z -15.5, fixed mass flow (rho(25 C) x Q), uniform | task |
| Tray | solid, underside z -36 (module interior below the pack filled) | lead 8.3 |
| Pan | 30 cm (12 in seat): floor r 0-125, wall inner face flared to r 147.5 at the rim, 3 mm wall, 50 mm deep; rim top 0.75 mm below the silicone land | task |
| Rim | silicone land underside z -73.4 (12 in seat plane, CAD v3: -73.0 - 7.5 tan 3 deg) from the pan rim to r 135; corner block face r 135 up to z -66; 10 in foot underside z -66 to r 124.3; fin face r 124.3 up to the glass. The pocket between fin and corner block, the locating ribs and the 10 in rib are filled / omitted | lead 8.4, CAD v3 |
| Seat opening | annular slit between pan rim top and land, 0.75 mm x 3 mm (pan wall), patch `rim_inlet` at r 150.5. Seated rim (`seep_mode=fixed`, baseline): fixed inflow 0.10 L/s at 25 C (lead note 3f: 0.05-0.25 L/s). Leaky seat (`seep_mode=gap`): the same slit open to the room at ambient total pressure. Both use the same mesh | task |

Thermal boundaries as in section 4 except: glass 3.0 mm (U = 11.6 W/m2K to the room); silicone rim loses heat
with U = 9 W/m2K (about 5 mm silicone + outside film); every module surface (hub, nut, cap, basket, band,
tray, cartridge walls) is adiabatic and re-radiating; emissivity silicone and PPS / PP-GF30 0.9, stainless 0.3,
pan 0.8, glass 0.9. Pan floor 230 C, wall and rim land 180 C (260 / 210 C in `final_Q4_pan260`). The
radiation model (`phrad.py`) uses every outline segment as a potential blocker on this geometry (the rim and
seat pocket lie outside the glass sphere), 269 ring elements.

### 14.2 Mesh and solver

27 032 cells (lip variant 29 346), quad-dominant, wall cells 0.2 mm, 6 cells across the 0.75 mm seat slit,
at least 14 across the slot exit, 8 per band slot; zone boundaries (pack r 31 / r 70, entry-loss plane)
are embedded lines so the porous zones are cell-exact; `cellZones` written by `phmesh.write_cell_zones`,
porosity by `phcase.write_fvoptions` (`explicitPorositySource`, DarcyForchheimer). Solver settings, schemes
(review-corrected linearUpwind for h and s, no h/s relaxation), radiation coupling and 600-iteration averaging
exactly as in sections 4-5. Schedules (`run_final.py`): baseline and fix studies from scratch, 300 + 1300 +
5 x 400 + 600 = 4200 iterations; Low, High, 260 C pan warm-started from the baseline (same mesh), 600 +
3 x 300 + 600; leaky seat warm-started, 900 + 3 x 300 + 600.

### 14.3 Post-processing (`finalpost.py`, `final_report.py`)

* Short-circuit: the make-up inlet's mass flow is cut into 200 equal slices; each slice's mean-flow
  streamline (contour of the Stokes stream function) is followed from the inlet until it enters the basket
  band. A slice that never gets beyond r 90 mm (18 mm past the slot exit) counts as short-circuiting; the
  fractions that never pass r 80 / 100 / 110 / 120 mm and that dip below the tray (z -36) or into the pan
  (below z -73.4) are also reported. This is a mean-flow measure: turbulent mixing across the stream edge
  still exchanges air with the dome.
* Wall jet: the near-glass (first cell) tangential velocity; "attached to r" is the first radius past the
  slot exit where it turns back towards the hub.
* Water vapour: 0.3 g/s from the pan floor carried like the fume scalar (s = 1 = mixed exhaust). *Review fix
  (14.9):* the added water is read as a mixing ratio, w = w_room + s x 0.3 g/s / mdot (kg water per kg dry air,
  because the CFD carrier is dry air), x_v = w / (w + 0.622), with the IAPWS-IF97 saturation line; the
  original code added it to the mass fraction, capped at 0.9, and used a Magnus fit outside its range.
  Room 25 C, 50 % RH; relative humidity, dew point, and the condensation margin (wall temperature minus the
  dew point of the adjacent gas) on every wall; a water mass balance at the exhaust (how much of the 0.3 g/s
  the exhaust can carry as vapour). No condensation, latent heat or vapour buoyancy is modelled, so RH above
  100 % means "would condense".
* Air-change time: dome volume (dome air outside the module, slot and seat slit) / exhaust flow, at 25 C and
  at the dome's mean density.
* Exterior (`ext_case.py`, case `final_ext`): see 14.5.
* Streamlines (`final/streamlines_medium.json`): RK4 through the iteration-averaged velocity of `final_Q4`
  (linear interpolation on the mesh, no-slip walls), 15 make-up seeds at equal mass shares across the hub
  annulus and 15 fume seeds 1.5 mm above the pan floor, resampled to at most 120 points. Each line carries
  `end`: `outlet` (reached the clean core), `recirculating` (more than two turns in a closed mean-flow cell:
  the mean flow alone does not carry it out, turbulent mixing does), `boundary`, `max_time`, `stagnation`.
* Figures (`final/medium_velocity.png`, `medium_temperature.png`, `medium_fume.png`, 1800 px wide):
  viridis (speed, with the traced streamlines), inferno (temperature), magma on a log scale (fume),
  solid parts filled grey, the porous pleat pack outlined dashed, the puck dashed for context.

### 14.4 What the final-geometry runs show (read with 14.6)

* **Short-circuit (the main open risk of lead decision 8.8) is confirmed.** In the baseline (`final_Q4`) every
  make-up streamline leaves the slot at r 72 and turns straight down into the basket band, which starts
  0.66 mm below the slot exit floor; none gets beyond r 80 mm. The jet does not stay on the glass. The dome
  (5.0 L) is then a set of closed, hot, buoyant cells that exchange air with the through-flow only by
  turbulent mixing: judged by the fume scalar the dome is flushed by about 0.2 L/s instead of 4 L/s
  (contaminant-removal effectiveness about 0.05), i.e. an effective air-change time of about half a minute
  instead of 1.25 s. Consequences in this model: dome air about 156 C, glass about 103 C mean (outer surface
  up to about 115 C), exhaust only about 32 C (the fresh air bypasses the dome; the heat leaves through the
  glass and rim), and, with 0.3 g/s of water, a dome that fills with steam (passive-vapour limit reached;
  dome dew point about 90 C after the review fix of 14.9), condensation on the glass next to the hub and on the
  basket, and a supersaturated cartridge inlet (224 % RH, dew point 47 C). Water mass balance: at a 32 C exhaust
  only 0.10 g/s of the 0.3 g/s can leave as vapour; about 0.20 g/s must condense inside the lid, releasing
  about 480 W of latent heat that this dry model does not contain.
  The exhaust figure assumes 25 C air at the inlet; see the exterior bullet below.
* **The dome stays under suction** in every case: the under-pressure comes from the make-up path loss
  (entry loss + annulus + slot), not from the sweep, and is uniform over the dome to within a fraction of a pascal.
* **Same topology at every speed.** Low / Medium / High (`final_Q3`, `final_Q4`, `final_Q6`): 100 % short-circuit,
  dome under-pressure about -6.5 / -11.2 / -24.7 Pa, effective air change about 31 / 28 / 22 s, dome air about
  159 / 156 / 150 C, exhaust about 34 / 32 / 31 C.
* **260 C pan (`final_Q4_pan260`).** Same flow; glass about 123 C mean and 142 C maximum (outer surface up to
  about 138 C), dome air about 181 C, exhaust about 34 C.
* **Leaky seat (0.75 mm all round, `final_Q4_leaky`).** The rim gap takes about 1.2 L/s (31 %), inward everywhere
  (minimum 1.4 m/s), and the dome stays at about -6 Pa. That rim inflow, entering far from the band, is what
  actually ventilates the dome here (effective air change about 4 s, dome about 125 C, exhaust about 57 C mean,
  dome dew point about 65 C after the review fix; the 108 C "local maximum" of the exhaust sits in an outlet
  boundary-condition artefact, 14.9), while the air-wash still short-circuits. It shows that
  make-up air entering away from the band does reach the dome; the air-wash exit does not.
* **A 10 mm cap lip alone does not fix it** (`final_Q4_lip`): the jet now leaves at r 82 and follows the glass
  to about r 84-88, then curls back under the lip into the band. It improves the dome flushing about
  threefold (dome about 136 C, exhaust about 41 C) but every make-up streamline still turns back before r 100.
* **Lip plus a band moved down to z -26..-33 does not fix it either** (`final_Q4_lipband`): the result is
  practically the same as the lip alone (jet curls back at r 83-87, dome about 136 C, exhaust about 41 C).
  (This variant also closed the gap behind the band above z -26, which halves the pleat area in use, so its
  room-to-core pressure drop of about 122 Pa is not representative.)
* **Exterior: the exhaust is largely re-ingested** (`final_ext`, re-run by the review with a corrected sink
  condition, 14.9). About 91 % of the exhaust leaving the reveal is drawn back into the inlet gap 10 mm below it
  (93 % of the make-up air is recirculated exhaust): the 15-degree annular jet curls down into a trapped vortex
  beside the puck and the inlet draws from it. One-way (32 C exhaust, 25 C interior inlet) the make-up air
  arrives at about 36 C (+11 K), 7 K of it from the recirculated exhaust. The recirculated air has been
  filtered, but it brings its heat and all its water vapour back, and the loop amplifies both about 13-14
  times: with the exhaust imposed at 70 C the share stays at 93 %, and with 70 C make-up air the interior
  still adds 4.4 K, so a closed-loop estimate in still air puts the make-up air and the exhaust near 100 C
  (extrapolated, order of magnitude only). *(Pre-review text: 73 % / 75 % / 41 C / "another 28 K"; superseded.)*
* **Design implication.** The band must not draw air right beside the slot exit. In the provisional
  geometry (sections 1-13) the slot exit (r 64) sat radially outside the band (r 45) and 15-20 mm above it,
  behind a deflector flange, and no short-circuit occurred. Candidate remedies, none yet verified here:
  a deflector flange or shroud between the slot exit and the band (dirty air enters from below the flange
  or from the basket underside), a band restricted to the lower basket together with a longer lip, or a
  thinner, faster slot jet. Each needs a CFD run like these and a smoke test on the Rev A mule before the
  basket and cap are frozen. Outside the lid the same applies to the reveal and the inlet gap: as drawn the
  inlet breathes the lid's own exhaust; they need more separation or a deflecting lip between them, and the
  inlet-gap temperature should be measured on the mule (review addition).

### 14.5 Exterior case (`ext_case.py`, `cases/final_ext`)

Room air above the lid, axisymmetric wedge, 13 057 cells, domain r 0-420 mm, z from the pan-floor level
(cooktop plane, adiabatic) to +420 mm, open side and top at hydrostatic ambient total pressure (25 C, tracer 0).
Puck (r 61.5, top +27), neck (r 25) and grip head (r 37, +37 to +60) adiabatic. Exhaust reveal r 61.5,
z +19 to +24: fixed velocity 15 degrees up carrying the Medium mass flow (4 L/s at 25 C) at the Medium
exhaust temperature of `final_Q4`, tracer s = 1; the 2-D model spreads it over the full 360-degree band,
so the jet speed is about 10 % below the strut-blocked real reveal. Make-up inlet gap r 61.5, z +3.7 to +9.5:
sink with the Medium make-up mass flow (`flowRateOutletVelocity` since the review; the original
`flowRateInletVelocity` with a negative flow trapped tangential momentum at the sink face, see 14.9); the region
below it down to the glass is a solid face (a review variant opens it down to the glass). Glass top
surface at the outer-surface temperature profile of `final_Q4`; silicone rim top at its mean interior
temperature; pan outer wall at 180 C. Same solver and schemes as the interior (k-omega SST, buoyant, no
radiation), 300 iterations first-order + 2100 second-order + 600 averaged; jet and sink ramped over the
first 200 iterations. Reported: the tracer fraction in the make-up air (= share of the make-up air that is
recirculated exhaust), the share of the exhaust drawn back, and the make-up air temperature rise (with the
part explained by the recirculated exhaust alone).

### 14.6 Limitations specific to the final-geometry runs

* All limitations of section 8 apply (axisymmetric, steady RANS with iteration averaging, no food, no
  draughts, passive water vapour without condensation, latent heat or steam buoyancy).
* **Annular band slots and a continuous slot exit.** The 4 annular slots draw uniformly round the
  circumference, as a 2-D model must; the real band is a hex pattern of 2.5-3 mm holes and the slot has 6
  posts. The short-circuit is a strong, robust result of this model (every one of 200 streamline slices,
  and unchanged by a 10 mm lip), but a jet that switches between two walls can be bistable (Coanda); this
  steady model found only the basket-attached state from a cold start. A transient run and a smoke test are
  the checks.
* **Convergence.** Mass, energy and fume balances close to within 0.1 % in every final case. The stagnant, hot
  dome of the baseline geometry does not settle to a fixed point: over the 600 averaging iterations the mean
  glass temperature varies by 3-4 K peak-to-peak (exhaust 0.4-0.5 K) in `final_Q4` and `final_Q3`; with the
  lip the variation drops below 0.2 K. Reported values are the iteration averages. No transient run was made.
* **Seated-rim seepage is prescribed** (0.10 L/s); the leaky-seat case computes it.
* Silicone rim simplified (pocket between the 10 in fin and the corner block filled, ribs omitted); check-skirt
  and hub ribs not modelled; the cap skirt / G5 bead assumed not to block the band top.
* The pleat pack is a homogeneous porous zone; the flame-trap mesh (about 1 Pa) is not modelled.
* `final_Q4_lipband` used coarser view-factor quadrature (3 x 96 instead of 4 x 192) to fit the time box.
* **Interior and exterior are separate models (review).** The interior cases breathe 25 C room air; the exterior
  case is fed the interior exhaust. With about 93 % of the make-up air being exhaust this one-way reading
  understates every inlet-side temperature (hub, nut, cap, deck, exhaust); see 14.9 for the closed-loop estimate.
* **Outlet boundary artefact (review).** The clean-core outlet forces a purely axial face velocity; the radial
  inflow from the pack piles up in the first cell layer (10-16 m/s). Means are exact; the outlet-face maximum
  exhaust temperature is not usable.
* **Seepage face (review).** The fixed 25 C seepage face beside the 180 C pan rim conducts 5.8 W out of the
  domain in the seated-rim cases (counted in the energy balance; exhaust up to 1.2 K low).
* **Passive vapour limit.** Where the dome vapour mass fraction exceeds about 0.3 the passive-scalar water
  model is outside its validity (no steam volume, buoyancy, condensation or latent heat) and the humidity
  numbers of such cases are qualitative (the dome fills with steam). Since the review the values are no longer
  capped (mixing-ratio reading, 14.9).

* **Geometry status (lead decisions section 9).** These runs use `docs/V2_lead_decisions.md` section 8 (the binding geometry when this work started). Section 9 of that file, added while the runs were in progress, replaces the radial pleat pack with a flat mini-pleat disc and also changes the dome side: cap cone to r 74 at z -17.5 (exit about 4 mm), cap skirt down to about z -21, basket 148 mm with the perforated band at z -22.5 to -34. That layout was **not** run. Its band starts about 5 mm below the slot exit, behind a short skirt. The variants run here with the band further from the exit (10 mm lip; lip plus band from z -26) still short-circuit completely. That suggests, but does not prove, that the section-9 layout will too. The section-9 remark that the dome-side flow is the same should not be relied on for the short-circuit question; it needs its own run.

### 14.7 Provenance

* The first baseline run (07:46-08:17) converged but crashed in post-processing (a parameter added to
  `phgeom.final_derived` after the solver had imported the module), and the matrix driver then restarted it
  from scratch, deleting the fields. `cases/final_Q4` is that from-scratch re-run (4200 iterations, identical
  settings); the first run's monitors (exhaust 32.2 C, glass 102.6 C at 3600 iterations) agree with it.
  `run_final.py` now never deletes an unfinished case directory, and `run_case.py --post-only` works without
  a previous `metrics.json`.
* A fix study with the band top lowered to z -20.5 (`final_Q4_band205`, the CAD v3 position) was started and
  stopped during its view-factor computation in favour of the cap-lip study; it was not run.
* The exterior case's first `checkMesh` ran before `system/controlDict` existed (log kept as
  `log.checkMesh.first_attempt_no_controlDict`); `checkMesh` was re-run on the same mesh afterwards: Mesh OK.

### 14.8 How to re-run

```bash
cd /home/user/panhalo/analysis/cfd
python3 run_final.py                                   # matrix in priority order, at most 2 solver processes
python3 run_final.py --fixes final_Q4_band205          # optional fix studies (see FIXES in run_final.py)
python3 run_case.py final_Q4 geom=final --post-only    # recompute metrics.json of a finished case
python3 ext_case.py final_ext --from final_Q4 --fresh  # exterior case
python3 final_report.py --stream --figs                # final/ outputs + README summary block
# review checks (14.9)
python3 run_case.py _review_final_Q4_fresh geom=final --fresh --it-start 300 --it-main 1300 --n-rad 5 --it-rad 400 --it-final 600 --no-figs
python3 ext_case.py _review_final_ext_hot --from final_Q4 --fresh --T-exh 70            # exterior with a 70 C exhaust
python3 run_case.py _review_final_Q4_makeup70 geom=final T_makeup=70 --init-from final_Q4 --it-main 400 --n-rad 3 --it-rad 300 --it-final 600 --no-figs
```

### 14.9 Independent review (2026-11-23)

Full notes, with tables, are generated into `final/final_results.md` ("Independent review"). Summary:

* **Reproduction.** The baseline re-run from an empty directory (`cases/_review_final_Q4_fresh`, 4200 iterations)
  reproduced `final_Q4` digit for digit (the solver is deterministic here), so the lost first run does not matter.
* **Geometry** checked item by item against lead decisions section 8 and spec section 3: matches, except the
  pleat pack top, which has to follow the sloping slot floor (14.6 mm tall at r 70 instead of 18 mm); that is a
  conflict inside section 8 itself (and the reason section 9 replaced the pack), not a modelling error.
* **Fixed, exterior sink condition (major).** `flowRateInletVelocity` with a negative flow on the make-up sink
  forced a purely normal face velocity; tangential momentum piled up into a 7.7 m/s sheet along the gap face
  and a 3-4 m/s up-flow along the puck wall. Now `flowRateOutletVelocity`; `final_ext` re-run (old case kept as
  `cases/_prereview_final_ext`): exhaust re-ingested 72.7 % -> 90.6 %, exhaust share of the make-up air
  74.6 % -> 93.0 %, make-up air (one-way) 41.1 -> 35.6 C.
* **Fixed, humidity post-processing (moderate).** The passive scalar was added to the vapour mass fraction
  (capped at 0.9) instead of being read as a mixing ratio, and the Magnus saturation fit was used up to 230 C
  (15 % high there). Now mixing ratio + IAPWS-IF97, no cap; all final cases re-post-processed (fields
  unchanged). Medium: cartridge-inlet RH 240 -> 224 %, dew point 48.4 -> 47.1 C; dome dew point 96 (set by
  the cap) -> 90 C; glass condensation margin -24 -> -18 K. A water mass balance was added: at the 32 C
  exhaust about 0.20 g/s of the 0.3 g/s must condense inside the lid (about 480 W of latent heat, not modelled).
* **Added, closed-loop reading of the exterior result (major for "how hot does the exhaust get").** With 93 %
  of the make-up air being exhaust, heat and water come back about 13-14 times. Two check runs (exterior with
  a 70 C exhaust: share still 92.6 %; interior with 70 C make-up air: exhaust 74.4 C) give a closed-loop
  estimate near 100 C for the make-up air and exhaust in still air (extrapolated; order of magnitude). A
  sensitivity run with the inlet opening extended down to the glass diverged at start-up three times and is
  not available.
* **Documented, not fixed (minor):** the fixed-temperature seepage face beside the 180 C pan rim conducts
  5.8 W out of the domain (exhaust up to 1.2 K low); the interior outlet uses the same inflow-type condition,
  which leaves a 10-16 m/s artefact in the first cell layer of the clean core, so the reported *local
  maximum* exhaust temperatures (47 C baseline, 108 C leaky seat) are not usable (means are exact); the
  leaky-seat fume field was still drifting by about 1-2 % per 300 iterations; hub, nut and cap temperatures
  are adiabatic walls in 25 C make-up air (69-70 C with 70 C make-up air).
* **Checked and correct:** wedge normalisation, porous coefficients (OpenFOAM's 0.5 factor on f; d = 8.96e7
  reproduces 46 Pa x 1.40 on 0.103 m2), inlet/outlet/seepage conditions, gauge-pressure reference, gap
  resolution, short-circuit metric, streamline export (frame, units, direction, seeds), balances. Hand checks
  agree: dome under-pressure 11.2 Pa (hand 10.9-14.4), pack 53.7 Pa (49.5-51.7), band 4.0 Pa (2.6-3.5),
  exhaust 32.26 C (energy balance 32.26), pan radiation 80 W (79-90), exhaust dew point 47.1 C (47.1).

## 15. Airflow fix study (lead decisions sections 10 and 12; cases `fix/cases/fix_*`, outputs in `fix/`)

Section 14 found two defects on the final geometry, both with the same cause (a suction opening right beside
the jet that should carry air away from it): inside, 100 % of the make-up air short-circuited from the slot
exit into the basket band; outside, about 91 % of the exhaust was drawn back into the inlet gap. The fix study
(lead decisions section 10, rulings in section 12) has three parts, each with its own report in `fix/`.
Sections 1-14 and `final/` are unchanged and remain the record of the provisional and failed geometries.

### 15.1 Interior fix (`fix/interior_results.md`, `interior_results.json`, `winner_geometry.json`)

A ladder of the variants of lead decisions 10.2 / 10.4 at Medium with 25 C make-up air, on the reviewed set-up
of section 14 (buoyantSimpleFoam, k-omega SST, ring view-factor radiation, passive fume and water, reviewed
schemes and relaxation) with a new parametric geometry (`interior_geom.py`, `interior_mesh.py`): one seat plane
z -73 for all pans, a 2.0 mm air-wash nozzle at r 76, a solid basket drum down to z -36, a solid flange and a
perforated cone (porous layer: 40 % open plate plus the 2 x 40-mesh sleeve) under it, a solid dish, the flat
mini-pleat pack, the chimney with the carbon honeycomb. Result: every variant ends the short-circuit (0 to
0.5 %). With the cone at r 64-60 (10.2 as written) the jet leaves the glass at r 108 and the outer glass sits in
fume (0.92 of the exhaust level); with the cone moved inboard to r 50 the jet stays on the glass to the rim
(r 118, fume at the glass about 0.02). Winner `fix_int_step50w` (cone (50, -36) to (41, -43), 32.6 cm2 gross,
cone loss 13.0 Pa, room to core 85.1 Pa, flushing 1.79 L/s, dew point 57.8 C). Hysteresis (still hot dome,
short-circuit start) and a finer mesh were run on `fix_int_step50` (same pattern): no hysteresis, flushing
-5 % on the finer mesh. Lead decisions 12.2 adopt it; CAD V4 is built to it.

### 15.2 Exterior fix (`fix/exterior_results.md`, `exterior_results.json`, `exterior_geometry.json`)

`ext_fix.py` reuses `ext_case.py` (14.5) with the drum geometry of 10.3 (open shadow-gap inlet at the drum foot,
4 mm seam). The room flow is bistable (escaped / captured exhaust jet); every candidate was started from a
captured field. A seam aimed 30 degrees up let go of the captured pattern in every test (Low, Medium, High,
30 to 75 C exhaust, finer mesh, seam as a passage): 0.0 % of the exhaust drawn back. The make-up air is still
warm (36.7 C at Medium in a 25 C room) because the 180 C pan wall heats the air that climbs the glass to the
inlet. A start-up defect of `ext_case.py` (uniform initial p, about 5 Pa out of hydrostatic balance) was found
and fixed with a hydrostatic initial p; it does not change the reviewed `final_ext` result. Lead decisions 12.1
adopt the 30-degree seam.

### 15.3 Coupled final runs (`fix/fix_final.md`, `fix/fix_final.json`, page figures)

The interior winner and the recommended exterior, coupled at the fresh-air inlet: the exterior gives the make-up
air temperature and the exhaust share of the make-up air (its water vapour would return with it), and for the
leaky seat the temperature of the air drawn in at the seat; the interior gives the exhaust temperature, the
outer glass temperature profile and the rim temperature. Each operating point was iterated until both sides
agreed within 2 K; every exterior run started from the captured pattern. Six operating points (Medium, Low,
High, leaky seat, 260 C pan, 10 in pan), a hysteresis check of the coupled winner from the short-circuited field
of `final_Q4`, and a sensitivity run with the warm air outside the glass.

<!-- FIX_FINAL_START -->
*Generated by `fix/fix_final_report.py` from `fix/fix_final.json`; answers, coupling, convergence and limits are in `fix/fix_final.md`.*

| Case | Make-up air (C) | Dome p mean / least neg. glass or rim (Pa) | Short-circuit (%) | Jet on the glass to r (mm) | Fume at the glass | Dome flushing (L/s) | Dome dew point (C) | Exhaust (C) | Glass in mean / max (C) | Glass condensation margin (K) | Exhaust drawn back (%) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Medium 4 L/s | 36.7 | -23.8 / -12.7 | 0.5 | 118 | 0.021 | 1.80 | 57.9 | 68.3 | 59.5 / 86.6 | 19.5 | 0.0 |
| Low 3 L/s | 41.0 | -13.9 / -7.2 | 0.5 | 119 | 0.018 | 1.39 | 62.1 | 76.6 | 65.0 / 91.6 | 22.2 | 0.0 |
| High 6 L/s | 32.5 | -51.0 / -28.0 | 0.5 | 118 | 0.023 | 2.91 | 50.3 | 59.9 | 52.9 / 78.8 | 16.8 | 0.0 |
| Medium, leaky seat | 32.1 | -9.8 / -5.2 | 0.5 | 113 | 0.052 | 1.39 | 62.3 | 83.7 | 65.4 / 98.5 | 16.2 | 0.0 |
| Medium, 260 C pan | 39.7 | -24.1 / -12.8 | 0.5 | 118 | 0.021 | 1.76 | 58.0 | 77.9 | 69.6 / 104.2 | 21.8 | 0.0 |
| Medium, 10 in pan | 33.9 | -23.7 / -12.5 | 0.5 | 119 | 0.021 | 2.37 | 53.4 | 65.9 | 55.9 / 81.8 | 17.6 | 0.0 |

Coupling check (exterior result minus interior input after the last iteration): Medium 4 L/s: make-up -0.16 K, exhaust 0.00 K; Low 3 L/s: make-up 0.67 K, exhaust 0.00 K; High 6 L/s: make-up -0.64 K, exhaust 0.00 K; Medium, 260 C pan: make-up 0.15 K, exhaust 0.00 K; Medium, 10 in pan: make-up -0.19 K, exhaust 0.00 K; Medium, leaky seat: make-up 0.03 K, exhaust 0.00 K, seat air -0.22 K.

Not met / read first: Dome flushing at Medium: 1.80 L/s against the 2 L/s of 10.5 as written: not met. Decision 12.2 item 5 counts 1.8 L/s or more as met when the dome dew point is 60 C or lower and the glass keeps a 5 K condensation margin: met as ruled (dew point 57.9 C, glass margin 19.5 K). The finer mesh of the interior study gave about 5 % less flushing on the same pattern (step50: 1.82 to 1.73 L/s), so on a finer mesh this case would be at about 1.71 L/s (estimate), below the 1.8 L/s of 12.2 as well; the dew point and the glass margin, which the flushing is for, keep a wide margin. Low 3 L/s: dome dew point 62.1 C, above the 60 C of 12.2 item 5 (which is set at Medium; 10.5 sets 65 C). Low has 25 % less air for the same 0.3 g/s of steam. Leaky seat: the air-wash does not keep the glass clean (fume at the glass 0.052, jet attached to r 113 mm; 12.2 item 5 asks for 0.1 or less and r 115 or beyond at Medium). Leaky seat: the gas entering the pleat pack reaches 116 C locally (mean 83 C), close to the 120 C continuous rating of the cartridge cap and potting (9.4); exhaust 83.7 C. Low: air round the grip head 54.6 C on average and 55.5 C in the still recess under it (exterior model, still air, adiabatic head; before the cell's own heat): at or above the 55 C live-cell test abort of 9.5; the cell-temperature step-up of 12.1 item 5 (one speed up above 52 C) is what limits it. Leaky seat: air round the grip head 54.8 C on average and 55.5 C in the still recess under it (exterior model, still air, adiabatic head; before the cell's own heat): at or above the 55 C live-cell test abort of 9.5; the cell-temperature step-up of 12.1 item 5 (one speed up above 52 C) is what limits it.
<!-- FIX_FINAL_END -->

Figures for the design-review page (`fix/`): `medium_velocity.png`, `medium_temperature.png`,
`medium_fume.png` (coupled Medium case, same style and pixel frame as `final/medium_*.png`), pathlines
`streamlines_medium.json` (same format as `final/streamlines_medium.json`: fresh-air and fume lines, document
frame r, z in mm) and `failed_streamlines_medium.json` (copy of `final/streamlines_medium.json`, for a before /
after toggle).

Tools (`fix/`): `final_int.py` runs `interior_run.py` unchanged plus a settable seat-inflow temperature and the
glass-outside sensitivity; `final_ext.py` runs `ext_fix.py` unchanged plus interior-fed glass and rim
temperatures, pan overrides and a seat-gap sink; `final_couple.py` registers exterior cases from interior
results and prints the coupling status; `final_queue.py` runs the jobs with at most two solvers on the machine;
`fix_final_figs.py`, `fix_final_report.py`, `fix_final_text.py` write the figures, pathlines, report and this
block.

```bash
cd /home/user/panhalo/analysis/cfd/fix
nice python3 final_int.py fix_cpl_Q4 step_r=50.0 step_dr=9.0 variant=step_at_r_50,_wide_cone T_makeup=36.67 \
    --init-from fix_int_step50w --it-main 1500 --n-rad 4 --it-rad 400 --it-final 600      # coupled Medium, interior
python3 final_couple.py register-ext fix_cpl_ext_Q4 --src fix_cpl_Q4                       # exterior fed by it
nice python3 final_ext.py run fix_cpl_ext_Q4
python3 final_couple.py status
python3 fix_final_figs.py fix_cpl_Q4 && python3 fix_final_report.py
```

### 15.4 Limits of the fix study

Axisymmetric, steady RANS, still air, no gas flame (12.1 item 4: simulated for induction, ceramic and electric
hobs only). Nozzle ribs, cone hole pattern and seam struts are not represented; the as-built differences of
12.2 were not re-run. The interior glass keeps the reviewed outside boundary condition (U to a 25 C room) except
in the sensitivity run. Dome flushing converges slowly and moves by about 5 % with the mesh. The smoke, fog and
switch-on tests of the Rev A mule (10.7, 12.1 item 7) are the real checks. Full list: `fix/fix_final.md`.
