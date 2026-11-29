# Work log: closing P1 architecture revision 2 after the two independent checks (kept current; the machine can restart)

Job: take every finding of `review/P1_r2_check_fit.md` (43) and `review/P1_r2_check_power.md` (26), correct
`P1_architecture_r2.md`, `P1_r2_checks.py`, `P1_r2_figs.py` + figures, bring the interface with `P1_r2_lid_group.md` into
agreement, add a "Revision record" section, write `review/P1_r2_reply.md`.
If you are resuming: read this log, then continue from the last line. Backups of the files as they were before this job:
`review/_before_close/` (made at the start).

## Progress
- 06:40 started. Read: brief (all, incl. 10.8 and 10.9, which are newer than the architecture), architecture r2 (all).
- 07:10 read both check reports (all), lid group md (old text of 04:25: sections 4.3, 4.4, 5, 6, 7.6, 10) and the lid's NEW numbers file
  r3 (06:33): magnets r 32.1 top z 7.45, Hall r 32.1 z 11.5, head top 54.6, lid masses 1,202 / 1,237 / 1,374 / 1,407 g, tallest glass
  +3.386, lid's own stack tolerance 0.84 (S1 0.3, web 0.1, S2 0.28, G1 0.16) -> lid adds 4.226 (was 4.1). Key 'mass.hub_nut_gaskets'
  is gone (now mass.hub_nut): my script crashed on it -> must be fixed.
- BRIEF AS IT STANDS NOW (06:12) differs from what the fit checker quoted: 10.8 item 2 says the drum locks CLOCKWISE seen from above
  ("turn directions stay as drawn") -> FIT-02 (counter-clockwise) is refuted by the brief's current text. Magnets r 32.1 z 7.45, Hall
  element r 32.1 z 11.5 or lower, guard holes <= 2.5 over r 29 to 35 (checker quoted r 31-35), seal foot + sponge r 35.5-37.0.
- R8 (3.1-3.11), R1 (1, 2.1, 6), R9 (JLC facts), R10 (0, 3, 4, 5.5, T4-T19) read.
- Design thoughts so far: ring M-G02 1.5 thick on its bosses (board referenced to the ring), shadow gap to the wall; hat and hub cup
  ordered AS MACHINED (no anodise) -> FIT-04 gone; Hall board 0.2 lower (element z 11.5), chip at x 1.6 (r 32.1).
- 07:06 RESUMED by a new pass (second close job). Doc not yet edited (same size as backup). Starting from reading brief s10.
- 07:07 read brief s10 (all), fit report (all), power report (all), architecture (all). Next: lid s10 r3, lid numbers json, R10 s2-5, gas_thermal 3.1, check script.
- DECISIONS (second pass, binding for the edits; restart: apply these):
  HEAD TOP: ring PC 1.5 (z53.1-54.6) on 4 bosses dia7 to board top 51.9, 0.3 shadow gap over wall top (52.8); fixed by 4 x M2 countersunk
   hex (DIN7991-type M2x8) into M2 nuts in posts dia8 (countersink floor 1.5). Cap MJF plate 1.0 resting on switch, top 54.4 (0.2 below
   ring), 3 tabs under ring (0.5 free, 0.05-0.95), tabs into 3 board slots at 90/210/330; no feet; BOOT/RESET to underside D-zone;
   arrival check: cap pad 1.0 +0.05 (file). Height worst: ring 127.6+4.226+1.15=132.98; cap 127.4+4.226+1.25=132.88 (unfiled 133.13).
  FAN BOARD 0.4 lower: posts top z30.6, boss top 30.2, pad 0.5 -> 0.4 (20 %); pilasters z27.0-28.6, r24.2-26.0; sockets centred r20.0;
   N1 at 146 deg; thermostat seat 0.6 deep centred r19.5. WAGO top 36.1, 0.8 to floor (0.25 worst with foil).
  DRUM: hook feet z2.0-3.0 (+ centring tooth inner face r55.8); sleeve foot r35.8-37.0 rigid + sponge r35.5-37.0 (sheets 2.4/3.2/4.0 chosen at
   assembly for 20-50 %); guard dia73.3, holes 2.4 on 3.0 pitch over r29-35; seam faces 18.45/22.95 (normal 3.897, 13.68 cm2), pin gauge 4.3/4.7;
   columns r51.2, heads 8.4 radial, stubs dia8, stainless sleeves dia5x9 across the joint (also the spigot), M3x12; skin underside flat z25.5
   over r26-41; hat opening dia52.4 + 3 crush ribs; wheel bore dia30.6 + crush ribs; key notch 3.8; skin hole & neck hole 11x5 sealed DOWSIL;
   Hall board top z10.8, element z11.0 at r32.1 (chip x1.6); pocket 26.8x12.8 crush ribs.
  WHEEL: hub ring 1.0 (z22.7-23.7) + Al clamp ring M-FW05 (z23.7-24.7, 3 bosses 0.95 through hub ring), 3 x M2x4 countersunk in Al.
  HEAD: floor bosses with spacer 2.5 + M3 shims chosen to boss-0.05; foil on whole underside; supply wires 140; TH1 for charger TS; RT2,TH1 one
   0.5 pad not touching; JP1 deleted (bench = supply on E1-J2); 2 fuses (one per pack branch); buzzer under board back zone x5-10 y30.4-35.4.
  CABLE 6: 1 +3V3_SW 2 GND 3 SDA 4 SCL 5 SPEED/WAKE PWM 5 kHz 6 FG wired-AND nFAULT (open drain, 10k to +3V3_SW).
  FIRMWARE: D-24 table; bus to driver at standstill only (bit-bang 50 kHz, 100 us/byte, CRC, readback, 5 retries, never burn EEPROM);
   balance 4,500 rpm; accel >=5 s; anti-surge, coast; jauch 1.5 A until G2; run-on stop 3.15 V use; hat stop 105 C.
  POWER: Hall also holds eFuse EN off (N-FET); buck 22 ohm 1206 + 22 uF (0.11 W more on fan board); TPS61088QRHLRQ1 first; ILIM ~3 A.
- 07:52 check script: P dict patched (pA). Changes beyond the decisions list: pilasters 34/163/209.4/348.5 16 deg r24.2-26 z27-28.6; N1 notch DELETED, thermostat leads up the motor-lead slot widened to x 8-17; wheel bell face z15.0 (0.2 lower), gaps 1.2; Hall element z11.0 (1.47x worst-sum). Next: patch models + sections (pB).
- 07:59 script runs: all checks pass with --nodoc (wheel 0.4 lower, crowned skin, R5 neck fillet; hat_top 30.25, pad 0.35)
- 08:00 figures regenerated (geometry + labels). Next: write the architecture document changes, then reply + revision record.
- 08:02 doc part p01 (header, plain words, s1) written to review/_close_parts/
- 08:03 doc part p02 (section 2) written
- 08:04 doc part p03a (3.1) written
- 08:04 doc part p03b (3.2) written
- 08:05 doc part p03c (3.3) written
- 08:06 doc part p03d (3.4) written
- 08:06 doc part p03e (3.5-3.8) written
- 08:07 doc part p03f (3.9 joint) written
- 08:08 doc part p05a (5, 5.1, 5.2) written
- 08:08 doc part p05b (5.3) written
- 08:09 doc part p05c (5.4-5.6) written
- 08:09 doc part p05d (5.7, 5.8) written
- 08:10 doc part p05e (5.9) written
- 08:11 doc part p05f (5.10, 5.11) written
- 08:11 doc part p06a (6.1-6.3) written
- 08:12 doc part p06b (6.4-6.7) written
- 08:13 doc part p07 written
- 08:14 doc parts p08 (patched original) and p09 written. Next: findings data -> revision record + reply; assemble doc.
- 08:16 DOCUMENT ASSEMBLED (P1_architecture_r2.md rewritten from parts; original in review/_before_close/). Next: doc cross-check strings, reply file.
- 08:16 review/P1_r2_reply.md written. Next: final checks (figs rerun, quiet run), worklog close, cleanup tmp parts?
- DONE (second pass). P1_architecture_r2.md = revision 2.1 (section 10 revision record); review/P1_r2_reply.md (69 rows);
  P1_r2_checks.py: 116 of 116 checks pass, 35 of 35 numbers found in the document; P1_r2_figs.py rerun (7 sketches; not visually inspected:
  no SVG renderer here). Height 127.6 nominal; worst 132.98 (ring), 132.88 cap with its arrival check. Open: FIT-32 (board job), PWR-1 wording (lead).
  Backups of the pre-close files: review/_before_close/.
