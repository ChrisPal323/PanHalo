"""
PanHalo V2 - INTERIOR fix study: fixed text blocks of interior_results.md (set-up, method, limits).  The numbers in
these blocks are inputs of the model (geometry, resistances), not results; results are filled in by
interior_report.py from the metrics files.
"""

SETUP = """\
### What is reused from the reviewed final-geometry set-up (unchanged)

OpenFOAM v1912 `buoyantSimpleFoam` (the rebuilt binaries of `tools/`), steady, axisymmetric 5-degree wedge, perfect-gas
air with Sutherland viscosity, k-omega SST with low-Re wall treatment, the review-corrected schemes (`linearUpwind` for U,
h and the fume scalar, no under-relaxation of h and s), the same relaxation factors and solver settings
(`phcase.write_system`), the ring view-factor surface radiation with explicit coupling every 400 iterations
(`phrad`, `run_case.radiation_update`, all outline segments as blockers, 4 x 192 quadrature), the passive fume scalar
(fixed flux from the pan floor, s = 1 is the fully mixed exhaust) and water vapour (0.3 g/s from the pan floor as a
passive mixing ratio, IAPWS-IF97 saturation line), fields averaged over the last 600 iterations, the same post-processing
definitions as `final_results.md` (short-circuit by stream-function pathlines, 200 equal mass slices; flushing flow
Q / s_dome; effective air change V_dome s_dome / Q; condensation margin = wall temperature minus the dew point of the
gas next to it). Thermal boundaries as in the final runs: pan floor 230 C, wall and rim land 180 C, glass 3.0 mm
(U = 11.6 W/m2K to a 25 C room), silicone rim U = 9 W/m2K, hub, nut, cap, drum and cartridge walls adiabatic and
re-radiating, room 25 C and 50 % RH. Seated rim: fixed seepage 0.10 L/s at 25 C through the 0.75 mm seat slit.
Make-up air enters the top of the hub annulus at the hydrostatic ambient total pressure, at 25 C.

### What is new (fix/interior_geom.py, interior_mesh.py, interior_run.py, interior_post.py)

* **Seat plane** z -73.0 for all pans (10.2.1); the 12 in pan of the final runs (rim r 149, 50 mm deep, floor r 125)
  is moved up 0.4 mm with it. The 10 in fin is extended to the seat plane, so the silicone rim underside is flat from the
  pan rim to the fin face (r 124.3); the pocket behind the fin is filled, as before.
* **Slot and nozzle** (10.2.4): cap top flat at z -13.5 inside r 42, then the cone of section 9.2 (slope -4 mm in 32 mm)
  to r 68 (normal gap to the glass 5.2 mm; the slot is 5.2 to 11 mm everywhere upstream, so "4 mm or more" holds), a
  smooth (cubic) contraction of the gap normal to the glass from 5.2 mm at r 68 to the nozzle gap at r 73.5, a land
  parallel to the glass at the nozzle gap from r 73.5 to the lip tip at r 76, a lip 1.5 mm thick (normal to the glass)
  overhanging the drum (r 74) by 2 mm. The 12 gap-setting ribs are not modelled (3.8 % of the exit circumference).
* **Basket** (10.2.2): drum r 74, solid from the lip down to z -36; flange (outer tray) 1 mm plate z -36/-35 from the
  cone to the drum; perforated cone from (step_r, -36) down to (step_r - step_dr, -43); dish 1 mm plate z -43/-42
  inside the cone. Flange and dish are thin stainless plates with their two faces thermally coupled (mappedWall,
  as the tray and flange of the provisional geometry). The perforated cone (40 % open, 0.35 mm sheet, 3 mm holes, lined
  with the 2 x 40-mesh sleeve) is a porous layer about 1 mm thick normal to the cone (its real normal thickness is used
  for the coefficients) with a Darcy-Forchheimer resistance: perforated plate K = 8.37 on the gross approach velocity
  (Idelchik, `panhalo_model.K_perforated`, as `v3_spec_sizing.py`) plus two layers of 40-mesh (wire 0.18 mm, open 51 %,
  `K_screen` in its Re_wire < 50 branch: 22 / Re_wire + 1.53 per layer, i.e. a viscous and an inertial part). This
  replaces the open annular slots of the final runs; the layer draws evenly over the cone as the real hole pattern with
  its mesh sleeve does.
* **Cartridge** (10.2.3, flat mini-pleat disc, flow upward only): porous zone r <= 69 (138 mm field), z -31 to -21,
  Darcy resistance from the flat-pack numbers of `analysis/spec_v2/v3_spec_results.json` and
  `analysis/model/data/filter_media.json`: F9/E10-low glass media 46 Pa at 5.3 cm/s and 23 C, on 0.108 m2 of net
  media (10.2.3), times the clean pleat-channel factor 1.082 (`pack.pf_clean`); d_axial = 7.11e8 1/m2, transverse
  resistance 100 times higher (vertical flow only); the viscosity follows the gas temperature. Frame ring r 69 to 73.5
  solid, sealed on the basket ledge (no down-gap). Dirty plenum 4 mm over the flange and 11 mm over the dish. Clean
  plenum between the pack top (z -21) and the cap underside (cap 1.0 mm thick, as `v3_spec_sizing.py`), 3.3 mm high at
  r 69 and 6.5 mm at r 42.
* **Chimney and honeycomb**: chimney r 33 to 35 down to the cap underside (z -14.5), 200 cpsi carbon honeycomb in
  r < 33 from z -14.5 to +6.5 as a porous zone (laminar square channels fRe 28.45 plus K 1.0 on the channel velocity,
  as `v3_spec_sizing.py`; resistance of the 22 mm plug spread over the 21 mm modelled), outlet with the fixed exhaust
  mass flow (rho(25 C) x Q) at the top of the honeycomb. The entry to the chimney (curtain at r 33 under the chimney
  foot) is 13.5 cm2 in the model; 10.2 item 5 asks CAD for 15 cm2 or more, which needs the cap raised locally near the
  chimney. It only affects the core pressure drop (about 1 Pa).
* **Make-up path upstream of the annulus** (10.3: inlet = the shadow gap between the drum foot, r 61.5, z 0, and the
  glass, about 5 mm and 19.3 cm2; path 17 cm2 or more): as in the final runs it is a lumped Forchheimer loss in the top
  4 mm of the hub annulus, now K = 0.94 on the annulus velocity = shadow gap K 0.5 on 19.3 cm2 (0.25) + under-deck
  friction (0.07) + turn down into the annulus K 0.5 (0.50) + 6 slot posts K 0.3 on 21.3 cm2 (0.12).
* **Mesh**: same method (gmsh quad-dominant, distance-based sizes, wall cells 0.2 mm), 14 cells across the nozzle
  exit (0.14 mm), at least 5 across the cone layer, 6 across the seat slit; 33 000 to 36 000 cells. The finer mesh divides
  every size by 1.5 and multiplies the cell counts across the nozzle and the seat slit by 1.5.
* **Schedules**: fresh cases 300 first-order + 1300 + 5 x (radiation + 400) + 600 averaged (4200 iterations), as the
  final runs, extended where the dome fume was still drifting (the baseline and step50 to 7400 iterations); later ladder
  variants started from the converged baseline fields mapped onto their mesh, second order from the start, 1500 +
  5 x 400 + 600 iterations; hysteresis checks 6800 iterations (see the table).
"""

LIMITS = """\
* All limitations of the final runs apply (README 8 and 14.6): axisymmetric and steady (RANS with iteration averaging),
  no draughts, no food, passive water vapour without condensation, latent heat or steam buoyancy, pan wall held at 180 C
  up to the rim. The pan wall plume, which decides where the fresh-air loop turns, depends on that wall temperature.
* **Jet attachment is a two-state question.** With the step inboard the wall jet stays on the glass down to the rim;
  with the step at r 64 (baseline, and with the 1.5 mm nozzle) it leaves the glass at r 108 to 112 and curls back. A
  steady model can find only one state per start; the hysteresis starts and the finer mesh test it, but a transient run
  and the Rev A smoke test (10.7) are the real checks. A real lid also has 12 ribs in the nozzle and a hole pattern in
  the cone, neither of which an axisymmetric model can represent.
* **Flushing is below its target and the dew point is close to its limit.** On the standard mesh the variants flush the
  dome by 1.5 to 2.2 L/s; the finer mesh gives about 5 % less. The dome volume (4.8 L) includes the pan below the rim
  (about half of it). The fresh-air loop turns 33 to 53 mm above the pan floor, and the layer next to the food is
  exchanged by the hot plume along the pan wall and by turbulent mixing, which a RANS model predicts with an uncertainty
  of the order of 10 to 20 % (mesh, turbulence model). The 2 L/s target was set without a tolerance; the lead ruled
  1.8 L/s with a dew point of 60 C or lower as met.
* **25 C make-up air.** The exterior study puts the make-up air at the hub at about 37 C at Medium (41 C at Low,
  32.5 C at High), none of it exhaust. Every temperature here is for 25 C make-up air; the estimate with the warmer air
  is given separately and the coupled final runs use it.
* Radiation passes through the porous cone layer, the pleat pack and the honeycomb (they are fluid cells); the
  radiation absorbed inside the basket is below 1 W in every case.
* The hub annulus ribs, the nozzle ribs, the posts and the bayonet ears are lumped into the entry loss or omitted.
"""
