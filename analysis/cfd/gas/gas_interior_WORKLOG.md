# Work log: gas interior study (kept current; the machine can restart)

Job: the inside of the dome on gas, and the plain answer to the founder's question.
Outputs: `gas_interior.md`, `gas_interior.json` (this folder). Scripts: `gas_int.py` (interior runner, wraps
fix/final_int.py + interior_run.py), `gas_int_ext.py` (coupled exterior runner, wraps gas_ext.py with its own
registry `gas_int_ext_cases.json`), `gas_int_queue.py` (at most 2 solvers), `gas_int_report.py`.
Case names: interior `gas_i*`, coupled exterior `gas_cx_*`, all in `cases/`. Existing `gas_*` exterior cases are not touched.

If you are resuming: read this log, check `cases/gas_i*` and `cases/gas_cx_*` (metrics.json = finished), then continue
from the last line.

## Progress
- 28 Nov 04:30: started. No output files existed. Read inputs (README, decisions 10-12, fix_final, gas_exterior, tooling).
- 04:45: tools written and smoke-tested: gas_int.py (interior on gas: hot make-up air + flame water, hot seepage, glass
  outside from the exterior profile with h bands, rim outside reference), gas_int_cases.py (inputs from an exterior case),
  gas_int_ext.py (coupled exterior, own registry), gas_int_queue.py + gas_int_plan.json (phase 1: 12 interior first passes,
  5 new first-pass exteriors). Queue started: `nohup nice python3 gas_int_queue.py run > cases/_gas_int_queue.log &`.
  After a restart: just start the queue again (finished cases are skipped, unfinished restarted).
- 05:00: plan extended (gas_int_plan.json, 56 jobs): coupled exteriors gas_cx_<op>_c1 after each interior, conditional
  second interior pass gas_i<op>_c2 (only if make-up moved > 2 K or glass T_ref > 5 K), open-pan references
  gas_op_M/H/ind (gas_int_open.py: lid removed, food water carried by tracer s), decomposition sensitivities
  gas_iM_Q4_s1..s3, hysteresis check gas_iM_Q4_hx, 8 L/s option (gas_cx_M_Q8, gas_cx_Mv_Q8, gas_iM_Q8, gas_iMv_Q8).
  gas_int_fan.py: 1-D model with the CFD gas state (fan moves ~35 % less mass at the Medium rpm on a medium flame).
  gas_int_collect.py: collects all records into gas_interior_cases.json (incl. induction refs and food-top radiation).
  First look (not final): medium flame exhaust ~150 C, high flame ~219 C (barely above its 218 C make-up air).
- 05:55: first passes M_Q4 / H_Q4 done (exhaust 149.7 / 219.3 C; dome 160 / 223 C; dew 60 / 61 C; cartridge 149 / 219 C).
  Coupled exteriors moved the make-up air by +2.2 / +3.6 K -> pass 2 interiors running; pass-2 exterior checks
  added for the four Medium points. Fan-stopped proxies (gas_ioff_M/H/ind, 0.3 L/s) added as the CFD plain-lid
  reference (the 1-D plain lid is biased cool on gas: it lets 25 C air leak in). Report pipeline works
  (gas_int_collect.py -> gas_int_report.py -> gas_interior.md / .json; text in gas_int_words.py).
- 06:55: M_Q4 and H_Q4 coupled and checked (pass-2 exterior within 0.3 K). Visor Medium first passes done
  (medium flame: dome 134 C, cartridge 119 C, exhaust 120 C). Interim report written with an INTERIM banner
  (P1_gas_thermal.md already read an interim version: issue for the lead). Text: gas_int_words.py (plain words,
  founder tables, speed rule fit, costs, test logging, issues). Next: visor coupling, fan-stopped proxies, first-pass
  exteriors, open pans, Low/High points, uncompensated speed, 8 L/s, decomposition, hysteresis.
