# D4 notes from the electronics pass (electronics.md revision 3, firmware 0.4)

Date: 23 November 2026, updated the same day after the lead revised 12.1 item 5. For the D4 documentation pass (lead 11 item 6). Not binding; not edited in the target files. Line numbers are as of this date. Each entry: file and line, what is stale, corrected wording. Source of every change: `V2_lead_decisions.md` 12.1 items 5 (revised wording) and 6 as implemented in `firmware/panhalo_proto/panhalo_proto.ino` 0.4 and `docs/electronics.md` revision 3 (with its extension).

**Superseded wordings that must not reappear anywhere:** the first S1 wording ("under 45 °C after a 20-minute cook at Medium and under 52 °C after 60 minutes at any speed"); the 0.5 W head-dissipation limit at Medium; "the motor driver in the drum, the boost in the head" (the first split). The current ones: S1 with a 0.3 W heater, under 48 °C after 20 minutes at Medium and under 55 °C after 60 minutes at any speed with the step-up applied by hand at 52 °C; head heat at most 0.3 W at Medium (filter due included) and 0.6 W at High; boost, driver and current sense on a deck board in the drum, the flex carrying the switched battery rail (2.6 A); charge current folded back to 0.5 A above 38 °C (back below 36 °C).

## A. Made stale by firmware 0.4 and electronics revision 3

### docs/V2_design_spec.md

1. **Line 180, R13 (Cell temperature).** "≤ 45 °C in normal use" no longer matches the restated S1. Corrected requirement column: "Charging only at 5 to 43 °C (a lid put on charge outside it waits and starts by itself, lead 12.1 item 6); firmware discharge cut-off 65 °C; firmware cell step-up one speed above 52 °C, back below 48 °C (provisional, lead 12.1 item 5); hardware resettable cut-off 72 to 77 °C (lead 9.5). Charge current folded back to 0.5 A above 38 °C (back below 36 °C). Dummy cell with a 0.3 W heater, still air: ≤ 48 °C after a 20-minute cook at Medium and ≤ 55 °C after 60 minutes at any speed with the step-up applied by hand at 52 °C (S1, lead 12.1); ≤ 60 °C in a 60-min fan-off boil (goal); never above 75 °C." Design column: "K08/K09 grip-head estimates 30 to 46 °C predate lead 12.1: the air round the head is about 47 °C at Medium, 40 °C at High, 54 °C at Low in still air (exterior CFD). With the power stage in the drum the head settles at about 55 °C at Low, 48-49 °C at Medium and 42-45 °C at High (est., `electronics.md` B7); S1 estimate 41-45 °C after 20 min at Medium, peak about 52 °C at Low with the step-up (`electronics.md` A10)."
2. **Line 582 (lithium SAFETY list).** "Never charge a cell that is below 2.5 V, above 43 °C, dented, …" Corrected: "Never charge a cell that is below 2.5 V, dented, or has a damaged wrap: take it to a battery drop-off point. Charge only at 5 to 43 °C: with the charger's CE wire the firmware waits by itself (one white segment breathing); without it, unplug when one segment blinks red."
3. **Line 695 (5.3.1, first sentence).** "an FPC through the neck to the puck (3 motor phases, Hall, exhaust NTC, thermostat loop)". Corrected: "an FPC through the neck to a small deck board in the drum that carries the 5 V boost, the motor driver, the fan current sense and the Hall switch (lead 12.1 item 5). The flex carries the switched battery rail and its return (up to 2.6 A, 3 mm traces at 1 oz), FAN_EN, Hall, exhaust NTC, PWM, FG and the fan current signal. The head keeps the cell and its protection, the charger, the MCU, the LEDs and the button, and releases at most 0.3 W at Medium (filter due included) and 0.6 W at High."
3a. **Line 703 (Fan rail row).** "TI TPS61022 synchronous boost to 5 V …, then a **load switch** driven by the hardware interlock chain" → "TI TPS61022 synchronous boost to 5 V on the deck board in the drum (lead 12.1), fed from the battery through a switch at the head end of the battery rail (`electronics.md` B2.4, proposed; lead to confirm the switch position, Issue 34) driven by the hardware interlock chain …". Reason column unchanged, plus "the fan current no longer passes through the charger".
3b. **Lines 722-723 (5.3.2 items 7 and 8).** "Load switch in the fan supply" → "Battery-rail switch (head) and the boost and driver enables (deck board), all opened by VBUS/PGOOD"; item 8: "Hall cartridge interlock (Hall switch on the deck board, its output up the flex) on the same switch and enables".
3c. **Line 1064 (7.6 Grip-head contents).** Add: "The fan's boost, driver and current sense are not in the head: they sit on a deck board in the drum (lead 12.1 item 5)." And line 1018 area (7.6 Thermal measures, line 1067): see item 14.
3d. **Line 476 (part 16, PCBA).** "load switch in the fan supply" → "battery-rail switch; plus a small deck board in the drum with the boost, driver, current sense and Hall switch (125 °C-rated parts)".
4. **Line 701 (Charger row).** Add after "stops at 4.10 V (lead 9.5)": "; outside the window a lid on the charger shows 'waiting to charge' (one white segment breathing slowly) and starts charging by itself inside 7 to 41 °C (lead 12.1 item 6)".
5. **Line 704 (Motor drive row).** Add: "On the deck board in the drum, next to the boost (lead 12.1 item 5); its parts must run at 125 °C ambient (`electronics.md` B6)."
6. **Line 726.** "The MCU adds the firmware layer in 5.3.4: the exhaust step-up, run-on, …" Corrected: "… the exhaust step-up, the cell step-up (52 °C on, 48 °C off), run-on, guardian, fire-stop latch, sensor-fault rule, cell cut-offs, waiting to charge, the charge fold-back above 38 °C, derating and warnings."
7. **Line 735 (5.3.3, Cell bullet).** "Dummy-cell thermal tests first; live-cell tests abort at 55 °C." Corrected: "Dummy-cell thermal tests first, to S1 as restated by lead 12.1 (0.3 W heater beside the dummy, still air: ≤ 48 °C after 20 min at Medium, ≤ 55 °C after 60 min at any speed with the step-up applied by hand at 52 °C); live-cell tests abort at 55 °C."
8. **After line 763 (5.3.4 protective table), add a row:** "| Cell step-up (lead 12.1, provisional) | Cell NTC above **52 °C** for 10 s | One step above what would otherwise run (Low → Medium, Medium → High, High stays High); adds to the hot-exhaust step-up, High at most; also in run-on; not with the cell sensor faulty | Cell below 48 °C for 10 s, after at least 60 s stepped up |". In the hot-exhaust row, "one step only" stays true for that rule; add "(with the cell step-up, Low can run High)".
9. **Line 774 (Precedence).** Replace "the protection floor (step-up, run-on, guardian, cell hold at > 60 °C)" by "the protection floor (exhaust step-up, cell step-up, run-on, guardian, cell hold at > 60 °C)", and "(firmware 0.3; Issue 29)" by "(firmware 0.3 and 0.4; Issue 29)". The derating limit stays above both step-ups.
10. **Line 792 (state table, USB cable in).** "Charging (fan off in hardware; moving segment)" → "Charging (fan off in hardware; moving segment), or Waiting to charge if the cell is outside 5 to 43 °C (one white segment breathing; starts by itself)".
10a. **Line 701 (Charger row), in addition to item 4:** "1.0 A" → "1.0 A, folded back to 0.5 A while the cell is above 38 °C (back below 36 °C; second ISET resistor switched by the MCU, 0.5 A by default)".
11. **Line 807 (Cell rules table).** "Outside 5 to 43 °C | No charging (firmware; the charger's NTC window backs it up in hardware)" → "Outside 5 to 43 °C on the charger | Waiting to charge: charging held off through CE, one white segment breathing slowly, no red; starts by itself inside 7 to 41 °C (lead 12.1 item 6). The charger's NTC window backs it up in hardware". Add a row above "55 °C": "| Above 52 °C (back below 48 °C) | Fan one speed faster (cell step-up, provisional, lead 12.1) |".
12. **Line 830 (ring table, Protective step-up).** "Shows the speed actually running (for example 3 segments when stepped up to High)" → add "(exhaust or cell step-up)".
13. **After line 836 (ring table), add:** "| Waiting to charge (cable in, cell outside 5 to 43 °C) | One white segment breathing slowly (about 8 s), no red; becomes the moving segment by itself when charging starts *(lead 12.1)* |". Line 831 (Run-on): add "(two segments if a step-up is active)".
14. **Line 1067 (7.6 Thermal measures).** Add a bullet: "Heat released in the head at most 0.3 W at Medium (filter due included) and 0.6 W at High (lead 12.1 item 5): boost, driver and current sense on the deck board in the drum. Estimate 0.16 W at Medium 3.65 L/s, 0.24 W at Medium 4.0 with the filter due, 0.43 W at High; 0.69 W at High at the 8 W derating limit with the filter due, over the limit (`electronics.md` B7, Issue 31)."
14a. **Line 184 (R17 Charging) and line 1106 (user text).** Design column "1.0 A linear, about 3.3 h" → "1.0 A linear, folded back to 0.5 A above 38 °C: about 3.3-3.6 h from cool, 3.4-4.0 h after cooking, up to about 6 h in a 30 °C kitchen (est., `electronics.md` B7): **No** after a warm start or in a warm room". User text: "about 3.3 h" → "about 3.5 h, longer straight after cooking".
15. **Line 1106 (user text, Charging), continued.** "never charge while the lid is on a pan or still warm: take the puck off first, or wait until the lid is cool (K08 §8.7). … Charging waits if the cell is outside 5 to 43 °C." Corrected: "never charge while the lid is on a pan. If you plug in a lid that is still warm, it waits: one white segment breathes slowly until the battery has cooled, then charging starts by itself."
16. **Line 1234 (S1 test row).** "3 normal cooks back to back … | Cell ≤ 45 °C; grip head ≤ 50 °C" → "Dummy cell in the head with a 0.3 W heater resistor beside it (82 Ω at 4.95 V), still air: a 20-minute cook at Medium, and 60 minutes at Low, Medium and High (one run each) with the step-up applied by hand (one speed up when the dummy reads 52 °C); then a live cell; live test aborted at 55 °C (lead 9.5). Optional if marginal: three seam sectors taped shut | Dummy cell ≤ 48 °C after the 20-minute Medium cook and ≤ 55 °C in each 60-minute run (lead 12.1 item 5); grip head ≤ 50 °C". (The 3-cooks-back-to-back run can stay as an extra.)
17. **Line 1322 (decisions table, Temperatures).** Add "; cell step-up one speed above 52 °C cell, back below 48 °C (lead 12.1, provisional)".

### docs/build_and_test_plan.md

18. **Line 15.** Add after "discharge cut-off 65 °C": "; cell step-up at 52 °C (back below 48 °C); a hot lid on the charger waits to charge (lead 12.1)".
19. **Line 76 (Firmware).** "Version 0.3 already follows …" → "Version 0.4 follows lead §3, 9.3-9.7 and 12.1 (adds the cell step-up and waiting to charge) …". "It has never been compiled for the XIAO" stays true.
20. **Line 365.** "firmware 0.3 has no third NTC channel" → "firmware 0.4 has no third NTC channel".
21. **Line 395.** "Load firmware 0.3" → "Load firmware 0.4"; and add "set `USE_CE_PIN = true` if the CE wire W20 is fitted".
22. **Line 397.** "at the 0.3 thresholds" → "at the 0.4 thresholds, plus the cell step-up with the 3.16 kΩ and 4.12 kΩ plugs (electronics A9 stage 8, step 9a)".
23. **Line 602.** "after the dummy cell has passed S1 and S2" → add "(S1 as restated by lead 12.1: 0.3 W heater beside the dummy, still air, ≤ 48 °C after 20 min at Medium, ≤ 55 °C after 60 min at any speed with the step-up applied by hand at 52 °C)". Same paragraph: the in-head board follows the head/deck split (`electronics.md` Part B), so its first spin needs a deck board and a flex for 2.6 A.
24. **Line 672.** CSV header: insert `cell_stepup` after `stepup` and `chg_fold` after `ce_inhibit`; "Firmware 0.3 writes" → "Firmware 0.4 writes".
25. **Line 677.** "Version 0.3 has:" → "Version 0.4 has:"; line 678 "`t<duty>`: a fixed duty with no automatic step-up" stays true (neither step-up acts in TEST).
26. **Line 967 (T10 step 6, S1).** "Three normal cooks in a row with the live cell" → "S1 first with the dummy cell and the 0.3 W heater RH in still air (`electronics.md` A10): a 20-minute cook at Medium, then 60 minutes at Low, Medium and High, pressing once to go up one speed when the dummy reads 52 °C; if marginal, repeat with three seam sectors taped shut (lead 12.1); the live cell only after it passes; then three normal cooks in a row with the live cell".
27. **Line 977 (T10 pass).** "Cell ≤ 45 °C in use (R13)" → "Dummy cell ≤ 48 °C after 20 min at Medium and ≤ 55 °C in each 60-min run with the hand step-up (S1, lead 12.1); note when the step-up was pressed".
27a. **Line 304 area (instrument and parts list) and line 610 (head).** Add the S1 heater: 82 Ω 2 W resistor on an FR-4 scrap beside the dummy cell, 26 AWG silicone pair, 4.95 V from the bench supply's second channel.
28. **Line 991 (E1 list).** "charging refused outside 5-43 °C (test plug on the cell NTC)" → "charging held off outside 5-43 °C and restarted by itself on cooling, with the 3.9 kΩ and 33 kΩ plugs on the cell NTC (with CE: one white breathing segment, no red); fold-back to half rate with the 5.23 kΩ plug (CE: 30 s on, 30 s off) (electronics A9 stage 7 step 5)".
28a. **Line 998 (E2 record) / any charge-time expectation.** Expect about 3.3 h from cool; record the cell temperature at plug-in and the time spent waiting and folded back.
29. **Line 1193 (week 0).** "compile firmware 0.3" → "compile firmware 0.4".

### docs/design_facts.json

30. **Lines 1451-1456 (`temp_stepup_trigger`).** Source "firmware 0.3 T_STEPUP_ON_C / T_STEPUP_OFF_C" → "firmware 0.3 and 0.4 …". Label could say "exhaust step-up".
31. **New fact (next to it):** `{"id": "temp_cell_stepup", "label": "Cell step-up: cell above this for 10 s gives one more speed step (back below 48 C for 10 s, after at least 60 s); capped at High and by the derating", "value": "52 / 48", "unit": "C", "basis": "decision", "source": "lead decisions 12.1 item 5 (provisional); firmware 0.4 T_CELL_STEPUP_ON_C / OFF_C"}`.
32. **Lines 1555-1560 (`temp_cell_charge_window`).** Label "Cell charging allowed (firmware)" → "Cell charging allowed (firmware); outside it a lid on the charger waits and starts by itself (CE wired, lead 12.1 item 6)"; source add "12.1".
33. **New facts:** `head_heat_limit` = "0.3 W at Medium (filter due included), 0.6 W at High" (lead 12.1 item 5, revised); `head_heat_est` = "0.16 W Medium 3.65, 0.24 W Medium 4.0 filter due, 0.43 W High, 0.69 W High filter due at 8 W" (basis calc, `firmware/host_test/e1_rev3_calcs.py`); `deck_board_heat_est` = "0.46 W Medium, 1.11 W High"; `head_steady_still_air` = "Low 55-56, Medium 48-49, High 42-45 C" (est.); `s1_dummy_cell_limits` = "0.3 W heater; 48 C after 20 min Medium; 55 C after 60 min any speed with the step-up by hand at 52 C; still air" (lead 12.1); `charge_foldback` = "0.5 A above 38 C, 1.0 A below 36 C" (lead 12.1).
33a. **Lines 2451-2456 (`charge_time`).** Label → "Charge time at 1.0 A from cool (USB-C 5 V)"; add a fact `charge_time_warm_start` = "3.4-4.0 h from 50 C in a 25 C room; up to about 6 h in a 30 C kitchen" (est., `electronics.md` B7).

### docs/materials_cleaning_assembly.md

34. **Line 112 (Cell pack row).** "Targets: ≤ 45 °C in use, ≤ 60 °C fan-off (R13)" → "Targets: dummy cell with a 0.3 W heater ≤ 48 °C after 20 min at Medium and ≤ 55 °C after 60 min at any speed with the step-up by hand, still air (S1, lead 12.1); ≤ 60 °C fan-off (R13)"; and "Charging only at 5 to 43 °C (firmware)" → add "(a lid on the charger outside it waits and starts by itself)"; add "firmware cell step-up above 52 °C".
35. **Line 293.** "charging waits if the cell is outside 5 to 43 °C." Correct as is; add "(one white segment breathes slowly; charging starts by itself)".

### docs/BOM_and_cost.md and docs/bom_prototype.csv

36. No line names the NTC test plug. If the interface resistor kit is itemised in D4, add four 1 % (E96) resistors, **3.16 kΩ, 4.12 kΩ, 5.23 kΩ and 5.9 kΩ**, and the S1 heater (**82 Ω 2 W**, two pieces) (cost negligible).
36a. **`BOM_and_cost.md` line 378 (PCBA, part 16) and line 432.** "load switch in the fan supply" → "battery-rail switch in the head; second ISET resistor and FET (charge fold-back)"; add a **deck-board line** (small 2-layer high-Tg board in the drum with the TPS61022, inductor, driver, shunt, amplifier and a 125 °C micropower Hall switch, silicone-coated) and the flex with 3 mm power traces soldered at the deck end. Re-cost in D4 (`electronics.md` B3, Issue 35).
36b. **`BOM_and_cost.md` line 272 and `bom_prototype.csv` line 70 (RB-04, the in-head board).** "load switch in the fan supply" → "battery-rail switch; with a separate deck board for the boost (12 V for the Rev B fan, or 5 V) and driver in the drum (lead 12.1 item 5)". Note also `electronics.md` Issue 24: what the in-head board drives is still open.

### analysis/model

37. **analysis/model/README.md line 351** (typical cook energy, 10 min Medium + 2 min High + 5 min Low run-on): assumes no cell step-up. In still air at Low the step-up may move part of a long Low session to Medium (`electronics.md` B7 note). No change to the typical cook (Medium, short); add the caveat if Low sessions are quoted.

## B. Related, from lead 12.1 directly (not caused by the electronics change), for awareness

- `docs/V2_design_spec.md` line 181 (R14): design column "Head in room air, neck thermal break (K09: 30 to 37 °C)" is stale after the exterior study: the head sits in a pocket of about 47 °C air at Medium (54 °C at Low). R14's "Grip head ≤ 50 °C" is at risk at Low.
- `docs/design_facts.json` lines 1539-1544 (`temp_cell_normal`, "30-46" C from K08/K09): predates the 47 / 54 °C pocket.
- `docs/V2_design_spec.md` line 699 (Cell row of 5.3.1: "Stays in the coolest place, the grip head (K09: never above 46 °C on electric)"): the head is no longer the coolest place at Low in still air.
- `docs/build_and_test_plan.md`: lead 12.1 item 7 (thermocouple in the inlet gap, 15- and 30-degree seam inserts, 20-minute sear log of make-up air, exhaust and head) and item 4 (gas test log on a medium flame with the 12 in and 10 in pans) need steps in T10 and the Rev A list; not added here.
- `docs/V2_design_spec_draft.md` and `docs/concepts/*.md` are superseded documents; they carry older charging and step-up wording and were not listed line by line.
- `page/*.html` was not edited (out of scope); a grep found no charge-window or step-up wording there that this change contradicts.

## Lead rulings after the second pass (23 Nov; lead decisions 12.1 item 5, last bullet)

- Issue 34 (fan supply switch at the head end of the battery rail): ACCEPTED. Wherever electronics.md Part B says "proposed" for this switch, the D4 pass changes it to "accepted (lead 12.1)".
- Issue 31: 0.6 W head limit applies to High with a filter not yet due; the filter-due worst case (about 0.7 W) is accepted.
- Issue 35: tracked open item (125 C deck-board parts); carry it into the spec's open-items list and the RFQ notes.
- Issue 32: charge time requirement is 3.5 h from a cool lid at 25 C; up to about 6 h after cooking or in a warm kitchen is accepted. Correct the spec, design_facts.json and the page where they state 3.3 h or 3.5 h without the condition.
- The prototype's 8 h charging limit in firmware 0.4 is accepted.

## Revision 4 changes for the other documents

Date: 23 November 2026. Source: `docs/electronics.md` revision 4 (B1, B6, B7, A10, Issues 37-43), `docs/_d4_pending/fan_board_for_cad.md`, CAD's `docs/_d4_pending/hub_space_from_cad.md`, lead 12.3 and 12.4. Line numbers are as of this date and refer to the D4 texts, which already carry the revision 3 wording. **This block supersedes the earlier items above wherever they disagree** (in particular every "deck board in the drum", the 3 mm / soldered-at-the-deck-end flex, the Hall switch "on the deck board", the exhaust NTC "under the inlet guard", the head temperatures "48-49 °C at Medium, about 55 °C at Low", R31's figures, and "Medium starts at 3.65 L/s").

**Terms to use everywhere:**
- **fan board** (not "deck board"): a Ø33 board on an aluminium plate Ø40 × 1.5 that is insert-moulded as the centre of the cap-band skin, inside the foot of the neck (CAD variant C2);
- **main flex:** 12 mm wide, two 2.5 mm power traces, about 30 mm with an S-fold, soldered at both ends;
- **five-trace tail** (lead 12.6 item 8, revised at 18:00; replaces "Hall tail" and the earlier seven-trace tail): one polyimide flex, signals only, about 1.8 mm wide after the cavity and about 80 mm long: the Hall switch 3 × 0.2 mm (VDD, OUT, GND) from the deck flange pocket, joined in the cap band's cavity by the exhaust NTC's 2 leads; along a potted deck groove (2.0 × 0.3), up the hollow service strut in a 2.0 × 0.4 slot, through the cap band's cavity, along a potted groove (2.0 × 0.5) in the cap-band skin underside to r 21.5 and up a 2.0 × 0.4 skin slot to the fan board's tongue. **No thermostat loop and no power cross the seam**;
- **fire thermostat:** in production a standard strip-type NC bimetal on the fan board, its can clamped to the aluminium plate through a board window, in series between the boost output and the driver (150 ± 5 °C provisional, auto-reset, differential 30 K or more; lead 12.6 item 8, revised at 18:00; `docs/electronics.md` B6). Fallback: a thermostat on the collector floor after the wheel, its loop through a second hollow strut. Prototypes: Rev A keeps the KSD-class part on the inlet guard; Rev B tries the plate position;
- **Hall switch:** in a pocket in the deck's inner flange at 289 degrees, 3.5 mm above one of **three** magnets;
- **exhaust NTC:** a bead hanging from the seam roof at 295 degrees;
- **neck heat shield:** aluminised polyimide film across the neck bore;
- **low-emissivity head underside.**

### R4-A. docs/V2_design_spec.md

1. **Line 72.** "...sit on a small board inside the drum (the **deck board**), where the outgoing air cools them." → "...sit on a small board at the foot of the neck (the **fan board**), on an aluminium plate moulded into the top of the drum; the plate passes their heat down into the fan chamber, and a reflective heat shield across the neck keeps it out of the head."
2. **Line 75 (honest caveat).** "The cell is estimated to settle at 48 to 49 °C at Medium; on a long Low cook it would reach about 55 °C ... with about 3 K to spare (Issue 38)." → "The top of the drum also warms (about 62-70 °C at Medium) and heats the head from below. With the neck heat shield and a reflective head underside the cell is estimated to settle at about 50-51 °C at Medium (49-53) and about 55.5 °C at Low (54.5-57), and the rule moves a long Low cook up to Medium at 52 °C (est., `docs/electronics.md` B7). It is rated 75 °C. **Before a live cell goes in the head, a dummy cell must pass rule S1** in the production heat configuration (a 0.3 W heater in the head, a fan-board stand-in at the neck foot, the shield and the reflective underside): about 43 °C after 20 minutes at Medium against 48 °C, and a peak of about 52.6 °C at Low with the step-up against 55 °C: about 2.5 K to spare, under 1 K in the pessimistic case."
3. **Line 87.** "the fan's power stage on a deck board in the drum" → "the fan's power stage on a fan board at the foot of the neck".
4. **Line 99.** "...the Hall switch sit on a deck board in the drum..." → "The fan's boost converter, motor driver and current sense sit on a fan board at the foot of the neck (aluminium plate in the cap band, heat shield above); the Hall switch sits in the deck's inner flange over one of three magnets; ..." Keep the rest. Add: "Prototype firmware Medium default 4.0 L/s (lead 12.4)."
5. **Line 119 (Speeds).** "the prototype firmware starts at 3.65 L/s, and the lead sets the value (lead 11.5; Issue 3)" → "Medium is 4.0 L/s (lead 12.4) and the prototype firmware starts there; the 3.6 to 4.0 L/s window is used only on measured data (12.4 item 1)". Lines 120, 125, 127, 128 may keep the 3.65 L/s figures as a comparison, labelled "(3.65 L/s: former prototype start)".
6. **Line 149.** "Electronics parts for the deck board: ... run at 125 °C ambient" → "Electronics parts for the fan board: ... run at 125 °C ambient (the fan board's plate runs at 79-92 °C, up to about 108 °C at the 8 W limit in the pessimistic case and 110-120 °C at a hot wake; `electronics.md` B6)". Add: "Ask the fan maker for a hollow stator stem for the motor leads (`electronics.md` Issue 42), and quote the integrated-driver option (B9) for comparison."
7. **Line 153.** "start the prototype firmware 0.4 with Medium at 3.65 L/s (its default; the lead sets the value under 11.5)" → "start the prototype firmware 0.4 with Medium at 4.0 L/s (its default, lead 12.4)".
8. **Line 175.** "fan, deck board, battery, electronics" → "fan, fan board, battery, electronics".
9. **Line 189.** "the prototype starts at **3.65 (7.7)**" → "the prototype starts at **4.0 (8.5)**"; "5.10; 4.73 at 3.65 L/s" may stay as a comparison.
10. **Line 213 (R12).** "deck and deck board" → "deck, and the fan board's plate in the cap band"; "deck-board parts run at 125 °C ambient" → "fan-board parts run at 125 °C ambient"; "the fan, deck and deck board are not in that model" → "the fan, deck and fan board are not in that model".
11. **Line 214 (R13), design column.** Replace "With the power stage in the drum the head settles at about 55 °C at Low, 48-49 °C at Medium and 42-45 °C at High (est., `docs/electronics.md` B7); S1 estimate 41-45 °C after 20 min at Medium, peak about 52 °C at Low with the step-up" with "The warm drum top (about 62-70 °C at Medium) also heats the head from below; with the fan board at the neck foot under the heat shield and a reflective head underside the head settles at about 55.5 °C at Low, 50.7 °C at Medium and 49.6 °C at High (ranges 54.5-56.8 / 49.0-53.1 / 46.2-54.6; est., `docs/electronics.md` B7). S1 in the production heat configuration: about 43 °C after 20 min at Medium; peak about 52.6 °C (54.4) at Low with the step-up." Status column: "Met (est.) at Medium; at Low only with the step-up, about 2.5 K margin (under 1 K pessimistic; Issues 29, 37)".
12. **Line 215 (R14).** "the head settles at 48-49 °C at Medium and about 55 °C at Low" → "the head settles at about 50-51 °C at Medium and about 55-56 °C at Low with the heat shield and reflective underside (est., `electronics.md` B7)". Status: "**No** at Medium in the pessimistic case (53 °C) and on a long Low cook; Issues 37, 38".
13. **Line 232 (R31).** Design column → "0.14 / 0.18 / 0.42 W at Low / Medium / High with Medium at 4.0 L/s; about 0.19 W at Medium with the filter due; 0.59 W at the 8 W limit (est., `docs/electronics.md` B7, 1-D model powers, short soldered flex)". Status "Met (est.)". Add a sentence: "Heat entering the head from the warm drum top (about 0.6-0.9 W at Medium) is not in this limit but dominates the head temperature (`electronics.md` Issue 37)." The requirement text may drop the "(about 0.7 W ... accepted, 12.1 item 5 (b))" clause, because the estimate now meets 0.6 W at the 8 W limit.
14. **Line 247.** "the fan's power stage on a deck board in the drum" → "the fan's power stage on a fan board at the foot of the neck".
15. **Line 288 (section diagram, NECK).** "flex with the switched battery rail" → "main flex (switched battery rail), heat shield at +35; fan board on the Al plate at +27". **Line 293:** "DECK + deck board" → "DECK + Hall pocket".
16. **Lines 381-382 (table).**
    - Neck row: "Flex carrying the switched battery rail..." → "Main flex (12 mm, two 2.5 mm power traces, about 30 mm with an S-fold, soldered at both ends) carrying the switched battery rail and the signals; neck heat shield (aluminised polyimide) at z +35; at the foot, the fan board on its aluminium plate".
    - Drum row: "Drum (deck board on the fan deck) | 5 V boost converter, motor driver, fan current sense, Hall switch, exhaust-sensor pads; 170 °C thermostat on the guard ring" → "Drum | Hall switch in the deck flange over one of three magnets; exhaust NTC in the seam roof; motor (its leads up a hollow stator stem to the fan board); the five-trace tail (Hall, exhaust NTC) through the service strut to the fan board; no thermostat in the drum in production (lead 12.6 item 8, revised at 18:00)". The power-stage cell moves to the neck row: "fan board at the neck foot: 5 V boost, motor driver, fan current sense; heat down through the plate into the fan chamber; the 150 °C strip fire thermostat clamped to the plate".
    - "(a hot-lid wake can start the fan with the deck still at 100 to 110 °C)" stays true with "the plate" for "the deck".
17. **Line 384.** "the flex and the deck board carry no supply" → "the flex and the fan board carry no supply".
18. **Line 423 (part 6, Neck).** Add: "heat shield ring in a groove at z +35.0 to +36.1; the fan board below it".
19. **Line 567 (part 17).** "flex (switched battery rail, 3 mm power traces, soldered at the deck end)" → "main flex (switched battery rail, 2.5 mm power traces, 12 mm wide, about 30 mm, soldered at both ends), five-trace tail (about 80 mm, signals only, through the service strut: Hall switch, exhaust NTC), three magnets".
20. **Line 569 (part 19).** "**Deck board PCBA (new)**: small 2-layer board on the fan deck with the 5 V boost converter, inductor, motor driver, current-sense shunt and amplifier, micropower Hall switch, exhaust-NTC pads" → "**Fan board PCBA (new)**: Ø33 2-layer board on an aluminium plate Ø40 × 1.5 insert-moulded in the cap-band skin, inside the neck foot, with the 5 V boost converter, inductor, motor driver, current-sense shunt and amplifier, the 150 °C strip fire thermostat clamped to the plate through a board window, and the pads for the five-trace tail (Hall switch, exhaust NTC)"; mass "board and parts about 2.4 g, plate +2.4 g net, shield 0.4 g (est.)". Add part 19a: neck heat shield (PPS ring + aluminised polyimide film), and the low-emissivity head underside finish.
21. **Lines 587 and 591.** "The deck board is being added ... about 3 to 5 g more" → "The fan board, its plate, the shield and the flex add about 5.5 g (est.; `fan_board_for_cad.md`)"; "+ deck board 3 to 5 g" → "+ fan board, plate, shield and flex about 5.5 g".
22. **Lines 606-607.** "the deck board with parts rated for 125 °C" → "the fan board with parts rated for 125 °C and its aluminium plate, the neck heat shield"; "the flex that carries 2.6 A through the neck" → "the main flex that carries 2.6 A through the neck, soldered at both ends, and the Hall tail".
23. **Line 665.** "Deck boards and power flexes" → "Fan boards, plates and main flexes".
24. **Line 700 (S1).** Append: "in the production heat configuration: a fan-board stand-in heater at the neck foot (0.3 / 0.5 / 1.35 W at Low / Medium / High), the neck heat shield and the reflective head underside fitted (`electronics.md` A10)."
25. **Line 825.** "drives the Hall switch on the deck board" → "**Three** N42SH magnets (2.0 × 1.0 × 1.5 mm, at 49, 169 and 289 degrees in the chimney rim, one for each locking position) drive the Hall switch in the deck's inner flange, 3.5 mm above".
26. **Line 832 heading.** "head board, flex and deck board" → "head board, main flex and fan board".
27. **Line 836 (Flex).** Add "12 mm wide, two 2.5 mm traces, about 30 mm with an S-fold, soldered at both ends; the five-trace tail joins the fan board".
28. **Line 837 (Deck board).** Replace with: "**Fan board** (at the foot of the neck, on an aluminium plate Ø40 × 1.5 moulded flush into the cap-band skin; CAD variant C2): the TPS61022 5 V boost with its inductor and capacitors, the motor driver, the shunt and current-sense amplifier, the strip fire thermostat clamped to the plate through a board window, 8 mm or more from the boost, the pads for the five-trace tail (the Hall switch, the exhaust NTC). Its heat goes down through the plate into the fan chamber across the 1.1 to 1.2 mm gap over the wheel's back plate; a heat shield across the neck bore keeps it out of the head. Plate 79 to 92 °C running (est.), up to about 108 °C at the 8 W limit (pessimistic), 110 to 120 °C at a hot wake; every part must run at 125 °C ambient (`docs/electronics.md` B6, Issue 35). High-Tg FR-4, ENIG, silicone conformal coat."
29. **Lines 848-849.** "(deck board)" → "(fan board)"; "pull-down on the deck board" → "pull-down on the fan board"; "Its loss (about 0.25 W at Medium, est.)" → "Its loss (about 0.17 to 0.33 W at Medium, est.)".
30. **Line 851 (Sensors).** "Glass-bead exhaust NTC ... on leads from the deck board, under the inlet guard in the clean air leaving the carbon, 5 to 10 mm from the boost's heat (its place ... not yet drawn, Issue 37)" → "Glass-bead exhaust NTC hanging from the seam roof at 295 degrees, in the mixed stream leaving the wheel (CAD hub study), its leads joined to the five-trace tail"; "Hall switch on the deck board, rated 125 °C, 2 to 4 mm from the magnet" → "Hall switch in a pocket in the deck's inner flange, rated 125 °C, 3.5 mm above one of three magnets; field margin to be measured (`electronics.md` Issue 41)".
31. **Line 852 (Fire cut).** "between the boost output and the driver on the deck board" → "a strip-type NC bimetal (150 ± 5 °C provisional, auto-reset) on the fan board between the boost output and the driver, its can clamped to the aluminium plate through a board window (lead 12.6 item 8, revised at 18:00; `electronics.md` B6)".
32. **Line 856.** "the deck board in silicone" → "the fan board in silicone"; "the flex and the deck board are unpowered" → "the flex and the fan board are unpowered".
33. **Lines 866-868.** "thermostat in the motor supply on the deck board" → "thermostat in the motor-supply loop of the fan board"; "enables on the deck board" → "enables on the fan board"; "the Hall switch on the deck board, its output up the flex" → "the Hall switch in the deck flange, its output through the five-trace tail, the fan board and the main flex".
34. **Line 880.** Append the S1 production heat configuration as in item 24.
35. **Line 882.** "a deck board with the boost and driver" → "a fan board at the neck foot with the boost and driver, under a heat shield".
36. **Spec 7.6 (line about 1067, thermal measures).** "Low-emissivity foil under the head and on the puck top inside the neck" → "Low-emissivity finish on the head's underside (r 25 to 37) and an aluminised-polyimide heat shield across the neck bore at z +35 (not foil on the puck top: the fan board is there now); the neck bore's still air does not convect, so radiation is the path to block (`electronics.md` B6)".

### R4-B. docs/BOM_and_cost.md and docs/bom_prototype.csv

1. **Line 17.** "a small deck board in the drum whose parts must work at 125 °C. A flex through the neck that carries 2.6 A joins them." → "a small fan board at the foot of the neck, on an aluminium plate moulded into the cap band, whose parts must work at 125 °C, under a heat shield; a short flex that carries 2.6 A joins them". Re-cost: plate insert about $0.20-0.40, shield about $0.05-0.15, low-emissivity underside about $0.02-0.05, five-trace tail with the main flex about $0.15-0.30, strip thermostat about $0.5-1.5, two more magnets about $0.04-0.08 per cartridge [all unverified].
2. **Line 68.** "`docs/electronics.md` revision 3" → "revision 4".
3. **Line 89.** "the head board and the deck board ... every deck-board part ... and the flex with 3 mm power traces, soldered at the deck end" → "the head board and the fan board of `docs/electronics.md` Part B, every fan-board part rated for 125 °C ambient, the main flex (12 mm, 2.5 mm power traces, soldered at both ends) and the Hall tail".
4. **Line 93, 345, 441, 447.** "deck boards" → "fan boards (with plates)".
5. **Line 172 (S1).** Append: "S1 runs in the production heat configuration (`electronics.md` A10): a fan-board stand-in RF (22 Ω 5 W on an aluminium disc, 0.3 / 0.5 / 1.35 W from a second bench supply), the neck heat shield SH and the low-emissivity film UF on the head underside." **Add Rev A lines:** RF 22 Ω 5 W wirewound with an aluminium disc Ø33 × 1.5, about $3 [recalled]; SH aluminised polyimide film (both sides), small sheet, about $10-15 [unverified]; UF aluminised polyimide or aluminium tape, about $8 [unverified]; a second small bench supply if the lab has only one channel spare.
6. **Line 311.** Same S1 addition as item 5.
7. **Line 352 and line 363 (RB-04).** "a deck board in the drum with the boost and the driver (RB-27)" → "a fan board at the neck foot with the boost and the driver, on an aluminium plate, under a heat shield (RB-27)".
8. **Line 385 (RB-27).** "Deck boards and power flexes ... Small 2-layer deck board ... with ... the Hall switch; flex for the neck with 3 mm power traces (1 oz) and stiffeners, soldered at the deck end" → "Fan boards, plates and flexes for the in-head board, 5 of each: Ø33 2-layer fan board (high-Tg FR-4, ENIG) with the boost for the Rev B fan, the driver and the shunt; aluminium plates Ø40 × 1.5 (for Rev B on top of the printed skin, CAD variant C1); main flex 12 mm with 2.5 mm power traces, soldered at both ends; five-trace tails (about 80 × 1.8 mm, signals only); strip thermostats (about 150 °C) for the plate; heat shields". The Hall switch moves to its own line (deck flange, on the tail).
9. **Line 457.** "The deck board of `docs/electronics.md` B6 is not in CAD V4" → "The fan board, plate and shield of `docs/electronics.md` B6 are drawn by CAD from `docs/_d4_pending/fan_board_for_cad.md`".
10. **Line 479 (part 16).** "and a deck board in the drum (boost, driver, shunt and amplifier, Hall switch; every part rated 125 C ambient)" → "and a fan board at the foot of the neck on an aluminium plate (boost, driver, shunt and amplifier; every part rated 125 C ambient); the Hall switch in the deck flange on its tail"; "silicone coat (deck)" → "silicone coat (fan board)".
11. **Cartridge BOM:** **three** magnets per cartridge (was one).
12. **bom_prototype.csv:** the same changes to RB-04 and RB-27, and the new RA lines RF, SH, UF.

### R4-C. docs/build_and_test_plan.md

1. **Line 14.** Append: "S1 now runs with the production heat sources in place: a second heater standing in for the fan board at the foot of the neck, a reflective heat shield in the neck and a reflective film under the head."
2. **Line 60 (glossary).** "the deck board in the drum (fan power stage)" → "the fan board at the foot of the neck (fan power stage, on an aluminium plate in the cap band, under a heat shield)".
3. **Line 68.** "the prototype firmware starts at 3.65 L/s ... so the lead sets the value with your A5 measurement" → "Medium is 4.0 L/s (lead 12.4) and the prototype firmware starts there; go toward 3.6 L/s only on measured data: noise at Medium above 45 dBA, and at the lower flow exhaust 73 °C or less, S1 with 3 K or more to spare and the fog test passing". Note: on the 7530 (Rev A) Medium and High are then both full speed.
4. **Line 82.** "Deck-board parts" → "Fan-board parts".
5. **Line 129.** "until the head and deck boards arrive" → "until the head and fan boards arrive".
6. **Line 460.** "the Hall switch (RA-19) on the deck, 2 to 4 mm from the chimney magnet" → "the Hall switch (RA-19) in a pocket in the deck's inner flange, about 3.5 mm above the magnet (three magnets in the production cartridge; Rev A may use one). Measure the field there with a gaussmeter (`electronics.md` Issue 41)".
7. **Line 507.** "a deck board in the drum with the boost and the motor driver, and a flex sized for 2.6 A, soldered at the deck end (no ZIF connector on the power pair)" → "a fan board at the foot of the neck with the boost and the motor driver, on an aluminium plate on the printed cap band (variant C1 for Rev B), under the neck heat shield, joined by a 12 mm flex soldered at both ends; the Hall switch in the deck flange on its tail".
8. **Line 511.** "Medium starting at 3.65 L/s (until the lead sets it)" → "Medium starting at 4.0 L/s (lead 12.4)".
9. **Line 548 / 692.** "head with the dummy cell and the heater" → "head with the dummy cell and the 0.3 W heater; the fan-board stand-in RF at the neck foot; the neck heat shield; the reflective film under the head".
10. **Line 585.** "about 75 Hz at the model's 4,473 rpm for Medium at 3.65 L/s" → "about 79 Hz at the model's 4,741 rpm for Medium at 4.0 L/s [model D4]".
11. **Line 612.** "Leave room on the deck for the deck board" → "The fan board is drawn at the neck foot (`docs/_d4_pending/fan_board_for_cad.md`); on the deck only the Hall pocket and the tail grooves".
12. **Line 641.** "Head boards (5) and deck boards with power flexes (5)" → "Head boards (5), fan boards with plates, main flexes and five-trace tails (5)".
13. **Line 664 (materials table, head).** Add: "plus heat from the warm drum top below (the cap band runs at about 62-70 °C at Medium)".
14. **Line 699.** "Hall, exhaust NTC and thermostat on the deck; wiring up the neck" → "Hall switch in the deck flange pocket, exhaust NTC bead in the seam roof; the five-trace tail (Hall, exhaust NTC) through the service strut; the fan board on its plate at the neck foot, with the strip thermostat clamped to the plate; the main flex up the neck; the heat shield; cap band onto the lower drum".
15. **Line 783 (thermocouple EX).** Production position of the firmware's exhaust NTC is now in the seam roof: "a second junction 2 mm inside the seam passage" becomes the primary comparison for Rev B.
16. **T10 (S1 steps, line 967 and the pass line 977, as in items 26 and 27 above).** Add: the fan-board stand-in heater powered per speed (0.3 / 0.5 / 1.35 W; change it with the speed), the shield and the underside film fitted, and thermocouples on the drum top beside the neck and in the air under the head rim. Expected values as in `electronics.md` A10 step 5.

### R4-D. docs/materials_cleaning_assembly.md

1. **Line 12.** "moved into the drum on a small **deck board**, joined to the grip head by a flexible circuit (the **flex**)" → "moved to a small **fan board** at the foot of the neck, on an aluminium plate moulded into the top of the drum, joined to the grip head by a short flexible circuit (the **flex**), with a reflective heat shield above it".
2. **Line 27.** "`docs/electronics.md` revision 3" → "revision 4".
3. **Line 28.** "19 is the new deck board" → "19 is the new fan board".
4. **Line 69.** "the board-set fixture that tests the head and deck boards through the flex" → "the board-set fixture that tests the head and fan boards through the flex, with the five-trace tail (Hall and NTC) and the plate thermostat".
5. **Line 111 (part 17).** Main flex 12 mm, 2.5 mm traces, soldered both ends; add the five-trace tail (adhesiveless polyimide, about 80 × 1.8 mm, potted in 2.0 mm grooves, potting rated 150 °C or more).
6. **Line 113 (part 19).** "**Deck board** PCBA ... on the fan deck in the drum | not in CAD; about 3 to 5 (est.)" → "**Fan board** PCBA ... Ø33 on an aluminium plate Ø40 × 1.5 (6061 or 1050, anodised) insert-moulded in the PBT-GF20 cap-band skin, inside the neck foot | board about 2.4 g, plate +2.4 g net (est.)". Add the shield (PPS ring and aluminised polyimide film, 0.4 g) and the head-underside low-emissivity finish.
7. **Line 141 (row 11, head).** Add: "plus heat from the warm drum top (cap band about 62-70 °C at Medium, 70-78 °C at Low); the head settles at about 50-51 °C at Medium, 55-56 °C at Low (est., `electronics.md` B7)".
8. **Line 145 (row 15, cell pack).** "about 26 mW at Medium, 0.19 W at High" → "about 28 mW at Medium, 0.15 W at High (35 mΩ cell; 1-D model currents)".
9. **Line 147 (row 17).** "Flex deck end in the drum: exhaust 72 at Medium, 80 at Low" → "Main flex: neck air between the head (about 50 °C) and the fan board (79-92 °C); five-trace tail: exhaust 72 to 80 running, 120 in a soak (signals only, no self-heating)".
10. **Line 148 (row 19).** "Deck board | Exhaust 72 at Medium and 80 at Low ... plus its own heat: about 0.46 W at Medium, 1.1 W at High, 1.5 W at the 8 W limit" → "Fan board | Plate 79-92 °C running (est.), up to about 108 °C at the 8 W limit in the pessimistic case, 110-120 °C at a hot wake; its own heat 0.38-0.55 W at Medium, 1.1-1.5 W at High, 1.5-2.0 W at the 8 W limit (`electronics.md` B6)".
11. **Line 163.** "Cell pack, head board, flex, wiring" → add "fan board, heat shield".
12. **Line 296 (magnet, 8g).** "N42SH, mechanically captured in the chimney rim, 2 to 4 mm from the Hall switch on the deck board" → "**Three** N42SH blocks 2.0 × 1.0 × 1.5 mm at 49, 169 and 289 degrees, mechanically captured in the chimney rim (the 0.25 mm pocket walls need insert-moulding or a lug), 3.5 mm below the Hall switch in the deck flange".
13. **Section 2.4 (lines 341 to 352), "The deck board and the flex".** Rewrite as "**The fan board and the flex**":
    - **Plain words:** the converter and the motor driver sit on a small round board at the foot of the neck, on an aluminium disc moulded into the top of the drum. The disc passes their heat down into the fan chamber, and a reflective film across the neck keeps it out of the grip head.
    - **Carries:** the boost, inductor, driver, shunt and amplifier; the strip fire thermostat on the plate; the pads for the five-trace tail, which carries the Hall switch and the exhaust NTC. The Hall switch is no longer on it: it is in the deck flange.
    - **Environment:** the numbers of item 10.
    - **Grades:** unchanged (125 °C ambient, 120 °C unpowered); the Hall switch needs 125 °C in its new place too.
    - **Board and coating:** unchanged; the plate is anodised, with a 0.2 mm insulating gap pad.
    - **Sealing:** the fan board is in the neck air, on the dry side of the cap-band skin. The skin, its insert, the potted motor-lead hole and the potted tail slot are the barrier against damp drum air. The heat shield is not a seal.
    - **Layout:** the exhaust NTC is about 35 mm from the board, so the 5-10 mm rule is met by placement.
    - **Mass:** about 5.5 g with the plate, shield and flex.
    - **Cost line:** as R4-B item 1.

### R4-E. Amendments after revision 4 was accepted (lead 12.5 and 12.6): items for the spec, the BOM, the build plan and the materials document

These complete the revision 4 block. Where an item above says something different about the thermostat, the exhaust NTC's position, S5 or the step-up, **this section wins**. The rulings applied:
- the cell step-up capped at Medium (12.6 item 5);
- the exhaust NTC on the seam roof, top-skin side; **the fire thermostat on the fan board, clamped to the aluminium plate**, a strip-type bimetal at about 150 °C, so the tail stays at five signal traces and no power crosses the seam (12.6 item 8, revised at 18:00; this replaces route T1 on the inlet guard and the seven-trace tail; fallback: the collector floor through a second hollow strut);
- S5 run on Rev A in any case (12.6 item 6; 12.5 item 5: under 3 K is marginal);
- two more Rev B thermocouples (12.6 item 12);
- the bright head underside accepted (12.6 item 3);
- E1 at each speed's lowest allowed voltage (12.5 item 7);
- one E2 warm start as an exception (12.5 item 8);
- "under the inlet guard", not "clean plenum", for the Rev A sensor spot;
- the build plan's lab section is 4.9, not 4.20.

#### docs/V2_design_spec.md

E1. **Line 194.** "the exhaust step-up above 85 °C and the cell step-up above 52 °C" → "the exhaust step-up above 85 °C (up to High) and the cell step-up above 52 °C (Low to Medium only, lead 12.6 item 5)".

E2. **Line 214 (R13), requirement column.** "firmware cell step-up one speed above 52 °C, back below 48 °C" → "firmware cell step-up from Low to Medium above 52 °C (never above Medium, lead 12.6 item 5), back below 48 °C". Design column, add: "S1 expected with the cap: Low 52.6 °C (54.4 pessimistic), Medium 51.4 (53.1), High 47 (50.5) against 55 °C; 43 °C after 20 min at Medium against 48 °C (`electronics.md` A10)."

E3. **Line 903.** "if the cell is still above the cell step-up threshold, the fan starts stepped up (Medium runs as High, three segments) rather than starting at Medium and jumping 10 s later (firmware 0.4)" → "the first press always gives Medium, which the capped cell step-up leaves alone; if the cook then chooses Low while the cell is still above 52 °C, the fan runs Medium at once rather than Low and then jumping 10 s later (firmware 0.4, lead 12.6 item 5)".

E4. **Line 912 (Cell step-up row).** "One step above what would otherwise run (Low → Medium, Medium → High, High stays High); adds to the hot-exhaust step-up, High at most;" → "Low → Medium (also in run-on); Medium and High unchanged: the cell step-up never lifts above Medium (lead 12.6 item 5), because a step from Medium to High does not reliably cool the cell (`electronics.md` B7); the hot-exhaust step-up adds one speed on top and may reach High (Low with both runs High);". Line 911 (hot-exhaust row): "one step for this rule (with the ..." stays; add "the cell step-up stops at Medium".

E5. **Line 923 (precedence).** "the protection floor (exhaust step-up, cell step-up, ...)" → "the protection floor (exhaust step-up, up to High; cell step-up, Low to Medium only; ...)".

E6. **Line 958 (cell rules table).** "Fan one speed faster (cell step-up, provisional, lead 12.1 item 5)" → "Fan at Low runs Medium (cell step-up, provisional, lead 12.1 item 5; capped at Medium, 12.6 item 5)".

E7. **Line 1082.** "The cell step-up (5.3.4) runs the fan one speed faster while the cell is above 52 °C." → "The cell step-up (5.3.4) runs a fan set to Low at Medium while the cell is above 52 °C (it never goes above Medium)." The rest stays.

E8. **Lines 851 and 852** (supersede items 30 and 31 of R4-A):
   - Sensors: "Glass-bead exhaust NTC hanging from the roof of the seam passage on the top-skin side at 295 degrees, in the mixed stream leaving the wheel; its leads up through the roof into the cap band's cavity, where they join the five-trace tail to the fan board".
   - Fire cut: "**NC strip bimetal thermostat, 150 ± 5 °C (provisional), auto-reset, differential 30 K or more**, on the fan board between the boost output and the driver, its can clamped to the aluminium plate through a board window, 8 mm or more from the boost (production; lead 12.6 item 8, revised at 18:00; `docs/electronics.md` B6). Rev A keeps a KSD-class 170 °C part on the inlet guard; Rev B has the plate position. Fallback: a thermostat on the collector floor after the wheel, its loop through a second hollow strut." Reason column, add: "The plate follows the fan-chamber gas with a time constant of about 1.2-2 minutes (est.), so this is a slow backup: about 1.2-2 minutes to open at a 350 °C exhaust, 1.7-2.8 at 250 °C, 3-5.5 at 180 °C. The firmware's fire stop on the exhaust NTC stays the fast cut. The two layers differ in mechanism but sense the same mixed gas after the wheel. Auto-reset is acceptable because the firmware latches a stall fault about 40 s after the fan stops. The trip is set from the prototypes' plate measurements (A3, A10, S2): at least 25 K above the highest (K11); the estimated margins are about 35 K at the 8 W limit and 25-45 K in a hot soak."

E9. **Line 382 (drum row, completes R4-A item 16).** "170 °C thermostat on the guard ring" → delete in production (Rev A keeps it); add "exhaust NTC on the seam roof (top-skin side); the Hall switch and the NTC share the five-trace tail through the service strut to the fan board". Neck row: add "150 °C strip fire thermostat on the fan board, clamped to the plate".

E10. **Line 866** (completes R4-A item 33). "thermostat in the motor supply on the deck board" → "150 °C strip thermostat on the fan board, clamped to the plate, in the motor supply between the boost and the driver".

E11. **Line 1480 (S5 row).** "(optional; only if S1 fails or is marginal; lead 12.1 item 5)" → "(**run on Rev A in any case**: lead 12.6 item 6; S1's expected Low margin is under 3 K, which 12.5 item 5 calls marginal)". "repeat the S1 run that failed" → "repeat the S1 Low run and the 20-minute Medium run, taped and untaped on the same day". Measured column: "As S1, plus the drum-top skin, the air under the head rim and beside the head, the inlet-gap air, the exhaust, smoke at the taped and open sectors".

E12. **Line 1479 (S1 row).**
   - Add to the method: "in the production heat configuration: a fan-board stand-in heater at the neck foot (0.3 / 0.5 / 1.35 W at Low / Medium / High), the neck heat shield and the bright head underside fitted (12.6 item 6)".
   - The hand step-up: "at Low only: go to Medium when the dummy reads 52 °C".
   - Expected: "43 °C after 20 min at Medium; peaks Low 52.6 (54.4), Medium 51.4 (53.1), High 47 (50.5) °C".
   - "If marginal": "S5 runs in any case".

E13. **Line 1484 (E1).** "High at a 3.0 V cell (no protection trip)" → "Each speed at the lowest cell voltage at which firmware 0.4 allows it: High at 3.52-3.55 V, Medium at 3.32-3.35 V, Low at 3.16-3.20 V (loaded `V_bat`), 5 minutes each, no protection or fuse trip and no logic brown-out (lead 12.5 item 7; `electronics.md` A9 stage 4 step 5a)". Also "(flex and deck board at 0 V)" → "(flex and fan board at 0 V)".

E14. **Line 1485 (E2).** Add: "The warm-start charge runs once as a controlled exception to the prototype rule 'never charge on a warm lid': power puck off the lid, in the charging bag, attended, only after S1 has passed (lead 12.5 item 8; `electronics.md` A11 rule 4)".

E15. **Line 1889 (Issue 38).** Add: "Lead 12.6: the cell step-up is capped at Medium (Medium to High does not reliably cool the cell); S1 is run in the production heat configuration; S5 runs on Rev A in any case. Expected with the cap: Low peak 52.6 °C (54.4 pessimistic)."

E16. **Spec 9.3 S3 (and any other place that cites "build plan 4.20").** "`docs/build_and_test_plan.md` 4.20" → "`docs/build_and_test_plan.md` S3 (section 4.5) and 4.9 (what the lab needs)".

E17. **Spec, anywhere the Rev A or prototype exhaust NTC is placed "in the clean plenum under the guard".** → "under the inlet guard" (Rev A, ahead of the 7530), and "on the seam roof" (Rev B printed drum and production). "Clean plenum" stays reserved for the wedge between the pack and the cap (lines 301, 332, 522, 1019, 1043 are correct).

E18. **Rev B thermal tests (9.3 table, A9 and S1 rows, and 9.4):** add "TD, drum-top skin beside the neck, and TU, air under the head rim, logged in every Rev B thermal test (lead 12.6 item 12; `electronics.md` A7)".

E19. **Bright head underside (7.6 and the part list):** "low-emissivity foil under the head" → "a low-emissivity bright metallic finish on the head's underside (r 25-37), accepted for styling (lead 12.6 item 3): seen only from below, a thin bright line".

#### docs/build_and_test_plan.md

E20. **Line 1079 (S1 step 2).** "**Apply the step-up by hand**: when the dummy reads 52 °C, press once to go up one speed (Low to Medium, Medium to High); if it then falls below 48 °C, go back to the run's speed (two presses, passing through the next speed)." → "**Apply the step-up by hand, as firmware 0.4 does it (capped at Medium, lead 12.6 item 5)**: in the Low run, when the dummy reads 52 °C, press once to go to Medium and set the fan-board stand-in to 0.5 W; if it then falls below 48 °C, go back to Low (two presses: Medium, High, Low) and set it to 0.3 W. In the Medium and High runs there is nothing to press." Add the production heat configuration (stand-in heater RF at the neck foot per speed, shield SH, bright underside UF) and the expected values of E12.

E21. **Line 1085.** "If it fails, or passes with less than 2 K to spare (plan reading of "marginal"): S5 the same week" → "S5 runs on Rev A in any case (lead 12.6 item 6; "marginal" is under 3 K, 12.5 item 5), the same week as S1; if S1 fails, the lead (the threshold, Low use, the head design)".

E22. **Line 1087 heading.** "S5. Taped seam sectors (only if S1 fails or is marginal)" → "S5. Taped seam sectors (run on Rev A in any case)".

E23. **Lines 1090-1091.**
   - Steps: "repeat the S1 run that failed" → "repeat the S1 Low run (60 min, hand step-up) and the 20-minute Medium run, taped and untaped on the same day, same pan and hob setting".
   - Record: "As S1, plus the air round the head, the flow and T_exh" → "As S1, plus TD (drum top), TU (air under the head rim), TB (air beside the head), the inlet-gap air, the flow and T_exh, the RF and RH voltages, smoke at the taped and open sectors, a photo of the taping; report the peak and 60-minute dummy temperature taped against untaped (a drop of 2 K or more goes to the lead)".

E24. **Line 815 (decision table).** "Rule S1 fails, or passes with less than 2 K to spare | The taped seam sectors (S5)" → "Rule S1 fails, or passes with less than 3 K to spare (12.5 item 5) | S5 has already run (12.6 item 6): the lead decides with both results".

E25. **Line 1285 (test table).** "S5 | S5 | As S1 | When needed" → "S5 | S5 | As S1 | Rev A, always (12.6 item 6)".

E26. **Line 1111 (E1 step 7, cell step-up).** Add after the 3.16 kΩ step: "press to Medium: still two segments (the step-up stops at Medium); press to High: three".

E27. **Line 1113 (E1 pass) and line 1417.** Replace the note that "High at a 3.0 V cell cannot be run" with the restated E1: each speed at its lowest allowed voltage (High 3.52-3.55 V, Medium 3.32-3.35 V, Low 3.16-3.20 V loaded), 5 minutes each, no trip, no `BOOT` (lead 12.5 item 7; `electronics.md` A9 stage 4 step 5a).

E28. **Line 1437 (E2 warm start note 25) and the E2 section (line 1125 area).** The warm start runs once: power puck off the lid, in the charging bag, attended, only after S1 has passed (lead 12.5 item 8). `electronics.md` A11 rule 4 now states this exception.

E29. **Line 1300 and line 1418 (the 4.20 notes).** "spec 9.3 S3 and `docs/electronics.md` A11 still point there" → "spec 9.3 S3 is corrected by E16; `docs/electronics.md` A11 rule 18 now points to S3 (4.5) and 4.9". Note 6 of line 1418 can be closed.

E30. **Line 699 (Rev A build, drum)** and the Rev B build list. Rev A keeps the KSD-class thermostat on the inlet guard (its drum is taller); Rev B has the strip thermostat on the neck-foot plate, the production position (lead 12.6 item 8, revised at 18:00). The exhaust NTC is under the inlet guard, ahead of the 7530, in Rev A, and on the seam roof in Rev B (`electronics.md` A7). Add TD and TU in every Rev B thermal test (12.6 item 12), TG on the guard in Rev A and TPL on the plate in Rev B (E44).

E31. **Thermocouple map (section 4.0, the TC table near line 711 and the EX row near line 783).**
   - Add: "TD: drum top beside the neck, r about 32 mm, −y side, under a 10 × 10 mm aluminium tape square".
   - Add: "TU: bare junction in the air 5 mm under the head rim, r about 31 mm, on a stiff wire".
   - Both are logged in every Rev B thermal test (A3, A9, S1, S5, S2).
   - EX: "in the clean air next to the exhaust NTC, under the inlet guard" stays for Rev A. For Rev B, "2 mm inside the seam passage, next to the exhaust NTC on the seam roof".

E32. **Wording "clean plenum" for the sensor spot.** Any place in the plan that puts the Rev A exhaust NTC "in the clean plenum" → "under the inlet guard". Lines 217, 218 and 261 use "clean plenum" for the wedge (pressure taps, pleat depth) and are correct.

#### docs/materials_cleaning_assembly.md

E33. **Line 147 (row 17).** "thermostat on the guard 70 to 110 (est.)" → "fire thermostat on the fan-board plate: 79 to 92 running, about 108 at the 8 W limit (pessimistic), 100 to 120 in a hot soak (est.)". Add: "exhaust NTC on the seam roof in the mixed exhaust: 63 to 80 running (89 at Low on a 260 °C pan), about 120 in a soak (est.); the five-trace tail carries signals only". The note "The deck-end solder joint cycles with every cook" → "The tail's joints at the Hall pocket, in the cap band and on the fan board, and the thermostat's joints on the fan board, cycle with every cook".

E34. **Line 629 (ST6).** "Inlet guard with the 170 °C thermostat clipped to it; exhaust NTC bead in the clean plenum under the guard (its place is not drawn yet, spec Issue 37); deck board onto the deck; motor leads to the deck board (solder or a small connector, proposed); thermostat to its tabs" → "Inlet guard (no thermostat in production); Hall switch potted in the flange pocket, soldered to the five-trace tail; the tail in its deck groove and on edge up the service strut's slot; lower felt; G3 lip". Move to the cap-band station:
   - the exhaust NTC bead into the seam roof, its leads soldered to the tail's pads in the cavity;
   - the tail in the skin-underside groove, potted;
   - the fan board on the plate at the neck foot, its strip thermostat clamped to the plate through the board window with thermal paste;
   - the motor leads up the hollow stem, soldered, the lead hole potted;
   - then the cap band onto the lower drum against its hard axial stop.
   Check column: "thermostat loop continuity" → "plate thermostat continuity at the fan board (+5V_FAN to +5V_MOTOR)"; add "Hall output in each of the three cartridge positions" and "exhaust NTC reading".

E35. **Line 161 (zones table) and any place that names the "clean plenum" as the exhaust sensor's spot.** Leave "clean plenum" for the cartridge wedge; the sensor is "on the seam roof".

E36. **Section 2.4 rewrite (R4-D item 13), Carries.** Add: "the fire thermostat, a 150 °C strip bimetal clamped to the plate through a board window, in series between the boost and the driver; no power or thermostat loop crosses the seam (lead 12.6 item 8, revised at 18:00)".

E37. **Line 713 (S1 rule).** Add the production heat configuration, the hand step-up at Low only, and "S5 runs on Rev A in any case".

E38. **Head underside finish (part list and 1.2 head row).** "a low-emissivity bright metallic finish on the head underside (r 25 to 37): aluminised film or metallised coating, accepted for styling (lead 12.6 item 3)". Cleaning: wipe only, no abrasive pad.

#### docs/BOM_and_cost.md and docs/bom_prototype.csv

E39. **Line 172 and line 311 (S1).** Add: "in the production heat configuration (stand-in RF, shield SH, bright underside UF; `electronics.md` A10); the hand step-up at Low only; S5 runs on Rev A in any case (RA-51 shims and RB-26 tape are no longer optional)".

E40. **Thermocouples for Rev B.** Add two fine type K thermocouples (0.13-0.25 mm junctions) per Rev B unit for TD and TU, about $10-20 for four [recalled], and logger channels for them (check that the logger has 2 spare channels per unit).

E41. **Fire thermostat lines.** Rev A "TH1": unchanged (KSD-class 170 °C on the guard). Rev B: replace the guard thermostat with a strip-type NC bimetal, about 150 °C, auto-reset, 2 A or more, 5 units plus spares, and add a few samples at 140 and 160 °C so the trip can be moved after A10 and S2 (about $0.5-1.5 each [unverified]). Production part 16 or 17: "170 °C KSD-class thermostat on the inlet guard" → "150 ± 5 °C strip bimetal thermostat on the fan-board plate" (lead 12.6 item 8, revised at 18:00). No slim-part samples are needed.

E42. **Production harness/flex line (part 17).** "Hall tail" → "five-trace tail, about 80 × 1.8 mm, signals only (Hall 3 × 0.2 mm, NTC 2 × 0.2 mm)"; cost about $0.15-0.30 with the main flex [unverified].

#### Note for the CAD brief (not edited here)

E43. `docs/_d4_pending/fan_board_for_cad.md` section 7 item 3 offered T1 to T3, and the lead then chose T1 (guard). Both are **superseded** (lead 12.6 item 8, revised at 18:00, after CAD installed the fan board): a standard thermostat body on the production guard blocks part of the inlet, and a 4.6 mm tail does not fit the 2.0 mm service strut. What CAD draws now:
- the strip thermostat (about 15-20 × 5-6 × 2.5-3 mm [recalled], under 3.0 mm tall) on the fan board, its can on the aluminium plate through a board window, on the side away from the boost IC and inductor, 8 mm or more from them;
- one five-trace tail (about 1.8 mm wide) in the 2.0 × 0.4 strut slot, as already drawn; the fan board's tongue (4.0 mm wide) is enough;
- no thermostat body on the production guard and no second power loop through a strut.
Fallback, if the lead calls it: a thermostat on the collector floor after the wheel, its loop through a second hollow strut (net seam area 13.38 cm²).

#### Fire-thermostat positions: tests and spec (lead 12.6 item 8, revised at 18:00)

E44. **Test plan, A10, S2 and S3 (spec test list and build plan).** Rev A times the guard thermostat, Rev B the plate. Record:
- in A10 (gas hob): T_exh, TG (guard, Rev A) or TPL (plate, Rev B), the make-up air, TD and TU, each thermostat's contact state (logger channel across the contacts with a 10 kΩ pull-up) and the fan's rpm; result: the highest guard and plate temperatures on gas;
- in S2 (hot soak, fan off): TG and TPL, for the soak margin;
- in S3 (lab fire test): after the normal run, one run per unit with the firmware's fire stop in log-only mode, so the thermostat is the only cut; the times from ignition and from T_exh passing 150 °C to the thermostat opening; TG or TPL, T_exh, rpm, current and video. Where both positions fit on one unit, wire the second sensing-only.
Add two thermocouples (TG, TPL) to the Rev A and Rev B lists (`electronics.md` A7, A10).

E45. **Proposed spec requirement (for the lead).** "The hardware fire cut opens within 3 minutes of a sustained 250 °C exhaust", so S3 has a pass number. Estimate for the plate: 1.7-2.8 minutes (`electronics.md` B6; calc script R4-9). Trip value: at least 25 K above the highest plate temperature measured in A3, A10 and S2 (K11); 150 °C is the starting value.
