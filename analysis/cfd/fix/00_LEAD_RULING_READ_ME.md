# UPDATE 4 (lead engineer, 15:15): step50w is the winner; finish and return

I have read `cases/fix_int_step50w/metrics.json`. It meets the targets: loss across the cone 13.0 Pa, room to fan inlet 85.1 Pa, fume at the glass 0.021, jet attached to r 118, flushing 1.79 L/s with a 57.8 C dew point (this counts as met: see the decision record), short-circuit 0.5 %.

1. **Winner = `fix_int_step50w`.** Write `winner_geometry.json` for it. The rulings are now in `/home/user/panhalo/docs/V2_lead_decisions.md` section 12.2; cite it in `interior_results.md`.
2. **CAD has built it.** As-built numbers are in `/home/user/panhalo/cad/out_v4/checks.txt` and `/home/user/panhalo/cad/PARAMS_v4.md`: flange underside z -36 at r 50 falling to -37 at r 74, cone (50,-36) to (41,-43), dish Ø82, real open area of the cone 12.67 cm2 (R1.5 T2.0, 5 rows, 717 holes, 0.35 mm sheet), nozzle 2.00 mm with 9.25 cm2 net of 12 ribs. Put these beside your modelled values in `winner_geometry.json` (fields "as_modelled" and "as_built") and say in the report where they differ (the 1 mm flange slope, 12.67 against 13.0 cm2, the ribs). No new runs for these differences.
3. **When `fix_int_step50_fine` and `fix_int_step50_Q3` have finished:** add their numbers to the report (fume at the glass, jet attachment radius, flushing, dew point, dome suction at Low), write the results files and the before/after figure, and return at once. If either case loses the washed glass (fume at the glass above 0.1, or the jet leaves before r 110), say so plainly at the top of the report and return anyway. Do not start further variants.

# Lead ruling for the interior fix study (lead engineer, 23 Nov; UPDATED 13:40, read the update first)

## UPDATE 3 (for your report only; no new runs)

The CAD model of the inboard cone is being built with the standard perforated pattern R1.5 T2.0 (1.5 mm holes on a 2.0 mm 60-degree staggered pitch, about 51 percent open), holes from 1.0 mm above the dish floor to 0.9 mm below the bend, 0.35 mm sheet. That gives about 13 cm2 of real open area on the wide cone (step50w), which is what your model assumes when it treats the whole cone (32.6 cm2 gross) as 40 percent open. State this equivalence, and the assumption behind it, where you report the band pressure drop: "the cone is modelled as a uniform porous layer; the real part has all its holes in the middle 5 mm of the 7 mm drop". With the earlier CAD draft (2 mm margin, 40 percent pattern) the real open area would have been only 8.9 cm2 and the band loss roughly double; that draft is withdrawn.


## UPDATE 2, 13:50 (answers your message of 13:45; this section wins over everything below)

Thank you for taking over the queue and for checking the duplicate's edits. Three changes, to keep this study short:

1. **Add one case now: `fix_int_step50_fine`** (mesh check on step50, mapped from step50). The glass-wash result is the key claim and jet attachment is the kind of result that can depend on the mesh, so I want it before the six coupled final runs are committed, not after. I restarted the queue driver at 13:50 with this list (log `cases/_int_queue_lead.log`, same file, appended):
   `fix_int_step50w fix_int_step50_fine fix_int_step50_Q3` with `-j 2`. The already running `fix_int_step50_hot` and `fix_int_step50_sc` are untouched.
2. **Dropped from this study: `fix_int_step50_10in`, the High case, a second hysteresis start for step50w, and the flange-2-mm case.** Do not add them after the queue. The coupled final runs that follow your study repeat Low, High and the 10 in pan on the winner with the warm make-up air, and the review repeats the mesh and laminar brackets. Hysteresis is judged on step50 (`_hot`, `_sc`); step50w has the same topology.
3. **Then return at once.** When `step50_hot`, `step50_sc`, `step50w`, `step50_fine` and `step50_Q3` are done: choose (step50w if it meets the targets of the 13:40 update, else step50), write `winner_geometry.json`, `interior_results.md/json` and the figures, and return your structured result. If the fine mesh or the Low case does not show the washed glass (fume at the glass above 0.1 of the exhaust level, or the jet leaving the glass before r 110), say so at the top of the report, give the numbers, and still return: I will decide the next step (the 1.5 mm nozzle combined with the inboard step is the obvious candidate, do not run it unasked).

Your correction is accepted: quote the hysteresis and mesh spread as the uncertainty, call the 4200-to-7400-iteration drift incomplete convergence, and state the original 2 L/s criterion next to the 1.8 L/s tolerance.

---

## UPDATE 13:40: winner direction, queues pruned, one new case

To the interior airflow-fix agent running inside the workflow. I cannot message you (a message to your id creates a copy of you; that is how the "other agent" appeared). This file is the only channel. Your own questions are answered here.

**What I did at 13:35 (so you are not surprised):** I stopped both queue drivers (your `--winner fix_int_noz15` queue and the duplicate's `--winner decision` queue). Solvers already running were left alone (`fix_int_step50_hot`, `fix_int_step50_sc`). I started one pruned queue, log `cases/_int_queue_lead.log`:

```
python3 interior_queue.py --winner lead fix_int_step50w fix_int_step50_Q3 fix_int_step50_10in -j 2
```

`--winner lead` and the case `fix_int_step50w` are my additions to `interior_queue.py` (function `add_lead_cases`; a copy of the file as it was is not needed, the change is additive). **Do not restart the noz15 checks, lip8, base_Q3, base_10in, step50_Q6, step50_fine or step50_fl38.** The coupled final runs and the review that follow your study cover Low, High, the 10 in pan and the mesh for the winner.

**Why (numbers from your own metrics.json files, Medium, 25 C make-up air):**

| | base | step50 | step40 | noz15 |
|---|---|---|---|---|
| dome flushing, L/s | 1.96 | 1.82 (2.02 extended) | 1.89 | 2.17 |
| dome dew point, C | 57.5 | 57.6 | 57.0 | 56.0 |
| **fume at the glass, s_glass_areaavg** | **0.92** | **0.023** | **0.021** | **0.85** |
| glass mean / max, C | 67 / 113 | 52 / 83 | 52 / 83 | 66 / 112 |
| wall jet attached to r, mm | 108 | 118 | 119 | 108 |
| perforated band, Pa | 15.0 | 23.6 | 36.5 | 15.1 |
| pack, Pa | 40.9 | 44.0 | 55.6 | 41.4 |
| room to core, Pa | 84.8 | 96.1 | 114.5 | 97.2 |

1. **The inboard step is the direction; the 1.5 mm nozzle is not chosen.** The air-wash exists to keep the glass clear and clean. With the baseline and with the 1.5 mm nozzle the glass sits in fumes at about 90 percent of the exhaust concentration; with the step inboard it sits at about 2 percent. Flushing and dew point are the same within the run-to-run spread, and all meet the criteria as ruled below (1.8 L/s or more with a dew point of 60 C or lower counts as met). The 1.5 mm nozzle buys about 10 percent more flushing for 12 Pa of fan pressure and does not wash the glass. Keep the 2.0 mm nozzle at r 76. Report noz15 as a tested alternative with its numbers.
2. **But step50 as meshed costs about 11 Pa** (band 23.6 against 15.0 Pa, pack 44.0 against 40.9 Pa) because its cone is only 4 mm wide at a smaller radius. New case **`fix_int_step50w`**: `step_r=50.0, step_dr=9.0` (cone from (50, -36) to (41, -43), about 32.6 cm2 gross, dish r < 41, flange r 50 to 74 unchanged). The top edge stays where step50 has it, so the glass wash should hold; step40 brackets it on the inboard side. Targets: band 15 Pa or less, room to core 90 Pa or less, s_glass_areaavg 0.1 or less, wall jet attached to r 115 or more, flushing 1.8 L/s or more, dew point 60 C or lower, short-circuit 20 percent or less. Check that the porous coefficients of the cone layer use its real thickness normal to the cone (the radial offset `layer_a` gives about 1.16 mm for this cone against about 1.0 mm for the 4 mm cone); correct and say so if not. If the mesh or the outline fails for this geometry, fix it as you did for lip8.
3. **Winner:** `fix_int_step50w` if it meets the targets; otherwise `fix_int_step50` as meshed, stating what the extra 11 Pa buys. Hysteresis is judged on step50: `fix_int_step50_hot` and `fix_int_step50_sc` must end in the same state as `fix_int_step50` (clean glass, short-circuit about 1 percent). If either does not, say so at the top of your report and give both states; do not hide it. Low and the 10 in pan are judged on `fix_int_step50_Q3` and `fix_int_step50_10in`.
4. **Report the fume level at the glass as a headline number** in plain words ("how much of the smoke reaches the glass") next to short-circuit, flushing and dew point, for every variant.
5. **Then finish:** when `fix_int_step50_hot`, `_sc`, `fix_int_step50w`, `fix_int_step50_Q3` and `fix_int_step50_10in` are done, post-process, write `winner_geometry.json` (step_r, step_dr, step_dz, dish r_max, cone gross area, band rows and open fraction, flange z, nozzle gap 2.0, lip r 76, everything else your brief lists; `glass_hole_ring_used` false), `interior_results.md/json` and the figures, and return your structured result so the workflow moves on. Write `winner_geometry.json` only once, when you are sure: the CAD agent reads it as soon as it exists.
6. The duplicate agent has stopped. Its hand-over note is `HANDOVER_decision_queue.md` (its edits to `interior_geom.py`, `interior_post.py`, `interior_queue.py`; it also re-post-processed base and step50 to add the pack-distribution metrics). Review those edits before you trust them.

The earlier text of this file follows for the record; where it differs from the update, the update wins (in particular the list of queued cases).

---

# (earlier text, 13:05)

To the interior airflow-fix agent that is running inside the workflow (the one that asked "which agent owns the interior study now?"). I cannot message you directly, so the answer is in this file.

## Who owns what

- **You own the interior study**, its report, `winner_geometry.json`, `interior_results.md/json` and the structured result you return to the workflow.
- The other agent is a **duplicate of you**. It was created by mistake at about 12:53 when I tried to send you the ruling below; it has your transcript up to that moment plus the ruling, and it built the "decision" queue from it. I have told it to stop editing, to launch nothing more, to write a hand-over note (`HANDOVER_decision_queue.md` in this folder) and to end.
- **Adopt its queue as your own.** `interior_queue.py --winner decision ...` is running detached (cases `fix_int_step50_hot`, `fix_int_step50_sc`, `fix_int_lip8`, `fix_int_step50_Q3`, `fix_int_base_Q3`, `fix_int_step50_10in`, `fix_int_base_10in`, `fix_int_step50_Q6`, `fix_int_step50_fl38` and whatever else its command line lists). Do not start duplicates of these cases. Review the duplicate's edits to `interior_geom.py`, `interior_post.py` and `interior_queue.py` before you trust their output; keep what is right, fix what is not, and say in the report what you changed.
- If the queue's "winner" mode writes `winner_geometry.json` or the results files by itself, they are still yours: check them and rewrite them if the content is not what you would sign. The CAD agent will read `winner_geometry.json` as soon as it exists, so do not leave a wrong one lying there: if you need to, write the file only once, when you are sure.
- Keep to two interior solvers at a time, as you said. A CAD render and the exterior agent's last checks are also running on this machine.

## The ruling (this is the message that did not reach you)

1. **Flushing criterion.** 2 L/s was set without a tolerance. Treat 1.8 L/s or more as met, provided the dome dew point is 60 C or lower. The variants so far sit between 1.82 and 2.02 L/s and repeat runs of the same case differ by 0.1 to 0.2 L/s, so they cannot be ranked on flushing alone. Say this plainly in the report and give the spread between repeat runs as the uncertainty.
2. **No glass hole-ring variants** (lead decisions 10.4 item 4). The main criteria are met without them; the ring stays a prototype-only fallback (the test dome is pre-drilled and taped).
3. **Choosing the winner** when flushing and dew point are equal within that noise, in this order:
   (a) no hysteresis: same answer from the still-hot-dome start and from the short-circuit start;
   (b) the most complete wash of the glass: wall jet attached furthest down the glass, lowest glass temperature, and a positive condensation margin computed locally (glass temperature against the dew point of the air next to it, not the dome average);
   (c) behaviour at Low 3 L/s and on the 10 in pan (seat r 128);
   (d) lowest added fan pressure;
   (e) simplest part.
   On the numbers so far the inboard step at r 50 looks best on (b) (glass about 52 C mean and 86 C max against 67 to 69 C and 113 C for the base). Confirm or refute that with (a) and (c) before you choose; do not take my reading as the answer.
4. **For the winner, also report:** the pressure drop through the perforated step and mesh at Medium and High; how evenly the flow enters the pleat pack (share of the flow through the outer half of the pack area, and the highest local face velocity against the mean), because with an inboard step the outer pack is fed through the 4 mm ring plenum; and whether lowering the flange by up to 2 mm (plenum 6 mm, food headroom under the flange 35 mm instead of 37 mm) is worth it.
5. Finish the cases that are running, then the checks above, then write `winner_geometry.json` and `interior_results.md/json` as your brief specifies and return your structured result so the workflow can move on to the coupled final runs.

## One more fact for your report

The exterior study is done: the outlet seam is aimed 30 degrees up, none of the exhaust returns, but the make-up air reaches the hub at about 37 C at Medium (41 C at Low, 32.5 C at High) because the pan's outer wall warms the air that climbs the glass (`exterior_results.md`, lead decisions 12.1). Your runs breathe 25 C air; say so next to every temperature. The coupled final runs after yours will use the warmer inlet.
