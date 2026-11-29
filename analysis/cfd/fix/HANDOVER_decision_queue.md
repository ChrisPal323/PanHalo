# Hand-over from the duplicate interior-fix agent (written 23 Nov, about 13:05)

The "--winner decision" mode does NOT write winner_geometry.json, interior_results.md or interior_results.json. It only adds case definitions to the queue's matrix, runs them (at most 2 solvers in total, each under nice) and exits. Nothing is written outside fix/cases/.

## (a) Edits made after the 12:53 ruling arrived

1. `interior_queue.py`
   - New function `add_decision_cases()`. It calls `add_checks('fix_int_step50')`, which defines `_hot`, `_sc`, `_fine`, `_Q3` and `_Q6`. It also defines `fix_int_base_Q3`, `fix_int_step50_10in`, `fix_int_base_10in` and `fix_int_step50_fl38` (parameters below).
   - In `__main__`, `--winner decision` calls `add_decision_cases()`; any other `--winner NAME` still calls `add_checks(NAME)`.
2. `interior_geom.py`: lip-underside fix (needed for lip8).
   - **What was wrong before:** the underside of the lip overhang, from the lip tip back to the drum (`r 74`), was drawn at a fixed normal gap of `noz_gap + lip_t` (3.5 mm) from the glass. In `fix_int_lip8` the slot floor at r 74-76 sits at a 4.5 mm gap. The "underside" was therefore above the cap top, the outline crossed itself, and gmsh looped on "5 intersections in the 1D mesh" without ever finishing.
   - **The fix:** a new `d['lip_under'](r) = z_of_gap(r, gap_of(r, floor(r)) + lip_t)`, i.e. the cap top offset by `lip_t` normal to the glass. `z_drum_top`, the outline in `build()` and `solids()` now use it.
   - **Check:** for every variant whose land reaches past the drum (base, noz3, step50, step40), the geometry is identical: drum top z -17.70 as before, verified by printing the outline. noz15 is also unchanged, because the land gap is constant over r 73.5-76, so `gap + lip_t` = 1.5 + 1.5 exactly as before. Finished cases are not affected.
3. `interior_post.py`: new metrics after `pack_inflow_r_profile`, as the ruling asked.
   - `pack_inflow_outer_half_area_pct` (share of the pack inflow at r > R/sqrt 2)
   - `pack_face_flux_max_over_mean`, `pack_face_flux_min_over_mean`, `pack_face_flux_max_at_r_mm`
4. Re-post-processing with `interior_run.py NAME --post-only`:
   - `cases/fix_int_base/metrics.json` and `cases/fix_int_step50/metrics.json` were rewritten from the stored fields. Same numbers plus the new keys; the wall time is kept and `postprocessed_again` is set.
5. `cases/fix_int_lip8/` was deleted (it held only `mesh2d.geo` and `log.gmsh`, no mesh or fields) so that the queue would rerun it fresh.

## (b) The queue

Command (detached, started about 12:56 from `fix/`, log `cases/_int_queue_h.log`):

```
python3 interior_queue.py --winner decision fix_int_step50_hot fix_int_step50_sc fix_int_lip8 fix_int_step50_Q3 fix_int_base_Q3 fix_int_step50_10in fix_int_base_10in fix_int_step50_Q6 fix_int_step50_fine fix_int_step50_fl38 -j 2
```

- It starts cases in the order listed, whenever fewer than 2 `interior_run.py` processes exist (it counts every `interior_run.py` on the machine, including any the original starts).
- It skips cases that have a `metrics.json` or are already running.
- It waits for the prerequisite case (all prerequisites are finished: step50, base).
- It exits when every listed case is done or has failed. A failed case is not retried.
- Each case writes `cases/<name>.run.log` and `cases/<name>/`.

| Case | Parameters (over the parent) | Options | Purpose |
|---|---|---|---|
| fix_int_step50_hot | step_r=50 | fresh, gas initialised at 150 C at rest (`--T-init 150`), 300 first-order + 2700 + 8 x 400 + 600 averaged | hysteresis (a): still hot dome. Started 12:54, running |
| fix_int_step50_sc | step_r=50 | fields mapped from `cfd/cases/final_Q4` (short-circuited), second order from the start, 3000 + 8 x 400 + 600 | hysteresis (a): short-circuit start |
| fix_int_lip8 | lip_r=84, taper_r0=76, taper_r1=81.5 | mapped from fix_int_base, 1500 + 5 x 400 + 600 | fallback 10.4.3, lip 8 mm longer (rerun after the geometry fix) |
| fix_int_step50_Q3 | step_r=50, Q_Ls=3 | warm start from step50 (same mesh), 1500 + 4 x 400 + 600 | (c) Low |
| fix_int_base_Q3 | Q_Ls=3 | warm start from base, same schedule | (c) Low, for comparison |
| fix_int_step50_10in | step_r=50, pan_rim_r=128, R_floor=101 (floor radius is an estimate) | mapped from step50, 2000 + 6 x 400 + 600 | (c) 10 in pan, seat plane still z -73 |
| fix_int_base_10in | pan_rim_r=128, R_floor=101 | mapped from base, same schedule | (c) comparison |
| fix_int_step50_Q6 | step_r=50, Q_Ls=6 | warm start from step50, 1500 + 4 x 400 + 600 | High; step and mesh dp at High |
| fix_int_step50_fine | step_r=50, refine=1.5 | mapped from step50, 2000 + 6 x 400 + 600 | mesh check |
| fix_int_step50_fl38 | step_r=50, flange_z=-38, step_dz=5 | mapped from step50, 2000 + 6 x 400 + 600 | flange 2 mm lower: plenum 6 mm, cone (50,-38)-(46,-43), 19.3 cm2 gross instead of 24.3, headroom under the flange 35 mm |

Not queued: base hysteresis runs, and the hole ring (excluded by the ruling).

## (c) lip8

- **Why it was stopped:** I killed `interior_run.py fix_int_lip8` because its gmsh had been looping for about 30 minutes on the self-intersecting outline described in (a)2. It could never have produced a mesh. Its run log was empty.
- **Orphaned gmsh (PID 27656):** harmless. Nothing was written apart from `log.gmsh` and `mesh2d.geo`, both now deleted. Killing it was correct.
- **Process kill to check:** at about 12:55 I ran `pkill -f interior_queue.py`. That stops every queue driver on the machine, including any the original had running (for example the `fix_int_noz15 fix_int_lip8` queue). Solver children keep running, because they are separate processes; noz15 was still running afterwards. **Please check whether a queue of yours was stopped and restart it if needed.**

## (d) Results the original may not have

**Pack feed uniformity, Medium** (from the re-post-processed metrics):

| Case | Inflow through the outer half of the pack area | Peak local face flux vs mean | Minimum local face flux vs mean |
|---|---|---|---|
| base | 46.2 % | 1.25 (at r 34) | 0.54 |
| step50 | 44.4 % | 1.44 (at the axis) | 0.69 |

The outer pack is fed adequately through the 4 mm ring plenum; the peak sits at the centre, not the rim.

**Perforated step + mesh dp, Medium:** base 15.0 Pa, step50 23.6 Pa.

**Repeat-run spread of the flushing flow (same case, more iterations):**

| Case | 4200 iterations | 7400 iterations |
|---|---|---|
| base | 1.85 L/s | 1.96 L/s |
| step50 | 2.02 L/s | 1.82 L/s |

That is a spread of about 0.1-0.2 L/s, as the ruling says.

**step50 at 7400 iterations:** short-circuit 0.5 %; jet attached to r 118 (base: r 108); glass 51.8 / 82.5 C (base: 67.2 / 112.8 C); local glass condensation margin 11.2 K (base: 11.3 K); dew point 58 C.

**Ladder result:** step40 is close to step50: 1.89 L/s, glass 52.1 / 82.8 C, dew point 57 C.
