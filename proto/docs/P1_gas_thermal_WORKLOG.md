# Work log: P1 gas thermal study (kept current; the machine can restart)

Job: write `P1_gas_thermal.md` and its calculation script `P1_gas_thermal.py` (beside it, in proto/docs/).
If you are resuming: read this log, then the files named above if they exist, and continue from the last line.

## Progress
- 28 Nov: started. Output files did not exist. Reading inputs.
- 28 Nov ~04:50: inputs read (brief all, arch r1 sec 1-2, r2 lid group 1-4.8, 8-10, r2 checks heat model (S5/S6 run), e1 B6/B7 + calcs,
  R1 0-3, 5; R2 temps; R5 0-5; R6 6.5-6.6, 9; R7 1, 7-9; R8 plain words + temps; hall board temps; gas_exterior.md all + json).
- Key findings so far: pocket round the head = exhaust-dominated (s 0.55-0.62): M Low/Med/High fan 161/130/84 C; H 218 C; room air 25 C
  exists at r >= 110 for z 20-60 (outside the jet ring), none inside it. Head TOP radiates to the room: a black top settles far below
  the pocket air (est. 80-90 C in 130 C air). High on gas is capped by 2 A -> about 4.8 L/s, not 6 (to compute).
- Plan: (1) CFD driver analysis/cfd/gas/gas_head_ht.py -> cases gas_hd_* (head held at two temperatures, drum top at its estimated
  temperature, P1 r2 head geometry r 40, z 37-54.6, neck r 28) -> h and T_ref per head face (as the glass fit). (2) proto/docs/
  P1_gas_thermal.py: environments, rim fin model, air-path temps, part table, fixes, head transient with options, firmware rules,
  writes P1_gas_thermal.json and fills tables in P1_gas_thermal.md. (3) the report.
- 04:55: CFD queue running (nohup python3 gas_head_ht.py queue, log cases/_queue_hd.log; restart-safe: re-run the same command).
  P1_gas_thermal.py written through G1 env, G2 rim (ring 111/171/214 C ind/M/H), G3 fan (High on gas capped at 2 A: 4.4 L/s M,
  3.6 L/s H; hat 180-186 C on M with the board on it; motor 171-177 C), G6 head model (4 nodes, verified vs r2: +0.13 K) with the
  option matrix and the stop timeline (fallback coefficients until gas_head_ht.json exists). NEXT: G4 part table, G5 fixes,
  G7 firmware, report md with <!-- T:name --> blocks, then re-run with CFD coefficients.
- 04:58: CFD M4 fit: h top 31 / side 13 / under 14 W/m2K, T_ref 127 / 146 / 153 C (4x the r2/e1 h of 6/3!). gas_head_ht.py post
  area bug fixed (f_area already full revolution). Script now has G4 part table, G5 fixes, G7 timing (hat 105 C reached in
  2.4-5.2 min on a medium flame at High; 3.9-8.5 min with the visor). NEXT: wait for M6/H4/Mp/I4/Hp/H6, run `python3
  gas_head_ht.py post` (recomputes all head_ht.json + fit), re-run P1_gas_thermal.py, then write the report.
- 05:12: M6 fit in (top 35/82, side 14/101, under 13/120). Battery results with CFD h (ramp 2 min): r2 head 60 C at 7 min on a
  medium flame at High; best in-envelope S+I+N+J+P 10 min; +3.5 mm height 12 min. Thermometer table: recommended head 39 / 30 / 17
  min to 60 C at 70 / 80 / 90 C pocket. Hat rule (105 C) stops the fan at 2.4-5.2 min anyway. NEXT: write the report md while
  H4/Mp/I4/Hp/H6 run; then final post+fit, re-run, fill tables, check prose numbers against P1_gas_thermal.json.
- 05:25: report draft written (P1_gas_thermal.md) with table markers; numbers in prose to verify after final CFD.
- 05:27 (clock): H4 fit in (top 34/212, side 15/235, under 16/243). Queue restarted with MACHINE_MAX 4 (own limit 2 kept); Mp running, then I4, Hp, H6. faces_at uses one point + pocket shift when the pair is incomplete. Report draft prose needs final numbers (sections plain words 6-7, 3.3-3.9, 5).
- 05:50: plain words, sections 1-6 prose rewritten with final numbers (I4, Hp, H6 pending: induction check, high-flame after-stop). REC = S+I+P+J.
- 06:20: I4 in (induction steady 52.8 C as designed with CFD h, vs 53.2 r2 coefficients). Brief 10.8 read (accepts my firmware table, buzzer; paraffin/tray deferred; JLCCNC no PEEK -> brass ring). gas_interior.md compared (exhaust 150/219 vs 166/253). Hp running, H6 queued.
- 06:30: COMPLETE. All 12 head-transfer cases run (H6 defined, not run: not needed at the 2 A cap). Final run: 9 of 9 checks pass,
  22 report tables filled, figure fig/P1_gas_cell_vs_time.svg/.png. Prose numbers checked against the final tables.
