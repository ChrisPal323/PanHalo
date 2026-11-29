# PanHalo V2: Design Specification, Revision D4

Document V2-SPEC-D4. Date: 23 November 2026. Author role: chief engineer, V2 programme. Status: **V2 specification for the prototype phase** (Gate 0, Rev A, Rev B, glass samples).

**What this document is.** The full description of the PanHalo V2 lid: what it must do, how it is built and why, its sizes and weights, and how each claim will be tested. Section 0 is the summary in plain words; read it first. It replaces revision D3 of the same day (D3 is kept in `docs/archive/V2_design_spec_D3.md`). **Nothing in this document has been measured yet.** Every performance figure is an estimate or a computer simulation until the tests of section 9 measure it.

### What D4 changes, in plain words

- **The airflow problem that D3 reported is fixed, on the computer.** In D3's shape the fresh air shot straight into the filter basket instead of sweeping the dome, and the warm clean air coming out was sucked back into the air inlet. The lead engineer ordered a fix (decision record sections 10 to 12), it was simulated, and the new shape works in the simulation: the fresh air now runs down the inside of the glass and keeps it clean, the dome air is replaced every few seconds, and none of the outgoing air comes back in.
- **The shape changed to do it.** The steel basket now takes the smoke in only through a small perforated cone at its bottom, well away from the glass. The fresh air leaves through a 2 mm slit at the edge of the orange filter cap. The part above the glass is one drum whose outlet seam is aimed 30 degrees upward.
- **One fit height.** The lid now sits at the same height on all four pan sizes: 133 mm above the pan rim. Food room: 30 mm under the lowest point.
- **The battery stays in the grip head**, but the electronics that make heat while the fan runs moved down into the drum, and the firmware got new heat rules.
- **The CAD model was rebuilt to all of this (CAD V4)** and every size and weight in this document now comes from it. The lid weighs 1,079 g.
- **Most numbers are now D4 numbers.** The 1-D model was re-run on the new shape while this revision was written (`analysis/model/results/v2_fix.md`): fan pressure, noise, battery life and the exhaust temperature come from it. Medium is a little louder than the 45 dBA target on the central estimate (45.4 dBA at the lowest Medium setting, about ±4 dB), so the lead has to choose the Medium setting (Issue 3). Still from D3 and marked as pending (see Tags below): the filter life, the energy of a hard cook, and the glass temperature in the safety notes. The other temperatures inside the lid come from the coupled simulation with the warm air, at Low and Medium; its report is still to be written.
- **The cost is up, and so is the recommended price.** With the new parts costed, one lid costs $52.79 to make at 1,000 units (D3: $49.26). At the prices of the decision record ($99 / $89 / $79) the campaign would need about 12,500 backers to pay for delivery. A ladder $10 higher ($109 / $99 / $89) is recommended; you decide (section 4.3).
- **The lead's newest rulings (decision record 12.3) are in:** what counts for steam under the lid is how humid the dome air gets (a dew point of 60 °C or lower at Medium), the pass numbers of the first prototype tests, the 5 mm steel trim band, and both price ladders side by side.
- **What you do next:** section 0.4 (this week: keep V2 private, send the quotation requests, order the Gate 0 and Rev A parts and the clear dome, build the filter rig, prepare the Rev A tests).

**Confidential.** Do not publish any V2 specific (this document, renders, dimensions, the design-review page) until a US provisional patent application is filed. A patent attorney must read the claims of US 12,185,869 B2 first (lead decisions §6; K11 §1 item 11).

**Basis, in order of authority.**
- The lead engineer's decisions (`docs/V2_lead_decisions.md`), sections 1 to 12; 12.3 is the newest ruling. Later sections win: 12 over 10 and 11, 10 over 8 and 9, 9 over 4 and 5 and over the earlier spec revisions.
- **CAD V4 as built** governs every dimension, area and mass (lead 12.2 item 10): `cad/PARAMS_v4.md`, `cad/out_v4/checks.txt` and `checks.json`, `mass_table.json`, `parts.json`, `params_used.json`. Pictures: `cad/renders/v4_section.png` (labelled cut-through) and `v4_exploded.png`.
- The airflow fix study of 23 November (`analysis/cfd/fix/`): the exterior study `exterior_results.md` and the interior study `interior_results.md` (with `winner_geometry.json` and the case metrics `cases/fix_int_*`), ruled on in lead 12.1 and 12.2. The failed final-geometry CFD of the D3 shape (`analysis/cfd/final/final_results.md`) and the older 11-case CFD are quoted only where they still support something (9.1).
- `docs/electronics.md` revision 3 and prototype firmware 0.4 (`firmware/panhalo_proto/panhalo_proto.ino`), which already carry lead 12.1.
- The D4 sizing script `analysis/spec_v2/v4_spec_sizing.py` (results in `v4_spec_results.json` next to it): geometry, areas, air speeds, food room and masses from CAD V4. It does not compute pressure, noise, power, runtime or temperatures.
- The reviewed 1-D model (`analysis/model/`), re-run for D4 on the CAD V4 path with the warm make-up air and calibrated against the fix CFD: `analysis/model/results/v2_fix.md` and `v2_fix.json` (landed at 16:23 on 23 November, while D4 was being written). Its numbers replace the D3 values for pressure, fan speed, power, noise, runtime, cooks per charge and the exhaust temperature.
- Cost: `docs/BOM_and_cost.md` at revision D4 is the cost authority (lead 12.3 item 13); its canonical numbers are in `docs/_d4_pending/cost_canonical.json`.
- Research: R01, R02, K03, K04, K06, K08, K09, K10, K11, K12, K14, and the web-checked parts reports P01 to P04.

**Tags.**
- *(est.)*: a calculation on representative or recalled inputs.
- [CAD V4]: from the CAD V4 model as built (23 November).
- [CFD fix]: from the airflow fix study of 23 November: axisymmetric, steady, still room air, steam carried as a passive tracer. The interior runs breathe 25 °C make-up air; the real make-up air is about 37 °C at Medium (lead 12.1 item 3), so their temperatures are comparison values. The coupled runs at Low and Medium (`analysis/cfd/fix/cases/fix_cpl_Q3`, `fix_cpl_Q4`) breathe the warm make-up air: [CFD fix, coupled].
- [CFD old]: from the 11 reviewed runs on the older, provisional geometry (9.1).
- **[pending D4 model]**: a D3 value kept because neither the 1-D model re-run (`analysis/model/results/v2_fix.md`, which has landed) nor the coupled final CFD report (`analysis/cfd/fix/fix_final.md`, not yet written) supplies its D4 value. Now used only for the cartridge life, the hard-cook energy and the glass temperature in the safety notes; the other temperatures inside the lid come from the coupled runs at Low and Medium (6.3), whose report is not yet written. The marker follows the value (or the group of values) it covers. Every marker is listed in the register `docs/_d4_pending/specB_register.md`, so a later pass can replace each value and remove its marker.
- [WEB Pxx] or [WEB Rxx]: a part or price seen on the web in that report (web-confirmed).
- [recalled]: from memory in a K-report, not checked on the web.
- [unverified]: a guess, or a price nobody has seen.
- **SAFETY**: a step with a lithium-cell, hot-surface, glass or fire risk.

The changes from D3 are listed in Appendix D (Appendix C keeps the D2 to D3 history). Errors, contradictions and open points found while writing D4 are in the section "Issues found in the spec", near the end.

---

## 0. Summary

### 0.1 The lid in plain words: your questions answered

Look at `cad/renders/v4_section.png` while you read this: it is a cut through the middle of the lid with each part labelled.

**What you are looking at.** A glass dome (Ø280 mm) in a silicone rim, with one module through a hole in its centre. Above the glass are three stacked pieces: the **drum** (Ø123 mm, 27 mm tall; it holds the fan), a narrow black **neck**, and the **grip head** (Ø74 mm; it holds the battery, the button and the light ring). Together they are the **power puck**, and they come off as one piece. Below the glass hang the **cartridge** (the replaceable filter, with an orange cap) and the stainless steel **basket** around it.

**Where does the air under the lid come from?** From the room. The fan pulls air out of the dome (about 4 litres a second at Medium) and the same amount of room air comes in to replace it. It comes in through **the lower gap on the centre module**: the dark shadow gap, about 5 mm tall, between the bottom edge of the drum and the glass, all the way round. **That lower gap is the fresh-air inlet**, and the room air coming in through it is the **fresh air** (engineers also call it make-up air: it makes up for the air the fan takes out). The inlet replaces V1's ring of holes: one inlet all the way round instead of 16 holes in the lid. Inside the drum the fresh air turns down through the hub in the glass hole, then is blown sideways under the glass through a 2 mm slit at the edge of the orange cap (the **air-wash nozzle**). It runs down the inside of the glass as a thin, fast layer (the **air-wash**, about 4 m/s) and keeps the glass clean: in the simulation only about 2 % of the smoke concentration of the outgoing air reaches the glass. It turns in over the pan near the rim and is drawn up into the basket from below, through a small perforated cone at the bottom of the basket. It then rises through the filter, the carbon block and the fan, and leaves through the upper seam.

**The two gaps on the drum.**
- **Lower gap = fresh-air inlet** (room air in).
- **Upper seam = clean-air outlet** (filtered air out; this outgoing air is the **exhaust**). It is the thin dark line round the drum, 18 mm above the inlet, aimed 30 degrees upward so the warm clean air rises away instead of curling back into the inlet. In the simulation none of it comes back (0.0 %, at Low, Medium and High).

**Why smoke does not escape.** The fan takes more air out of the dome than can leak in at the rim, so the air under the dome sits at a slightly lower pressure than the room (suction): about 23 Pa below it at Medium (a pascal, Pa, is a very small pressure: 23 Pa is the weight of a 2.3 mm layer of water) and 13 Pa at Low, and at least 6.9 Pa at every point of the glass and rim even at Low [CFD fix]. Every gap therefore leaks inward, and in the simulation no smoke leaves through any opening at Low or Medium (High was not run on this shape; it has more suction). The simulation is of still air; a kitchen draught, a tilted lid and lifting the lid are not in it (tests A2 and U1).

**Why the food is not steamed.** Food steams under a plain lid because its steam cannot get out. The **dew point** is the temperature below which the steam in the air turns back into water; the air under a closed lid reaches a dew point of 86 to 97 °C, so water condenses and drips back (1-D model). Under PanHalo the dome holds about 4.9 litres of air (12 in pan) and the fan draws 4 L/s through it. Not all of the dome takes part equally, so the useful measure is the **effective** replacement time: **about 2.7 seconds at Medium and 3.2 seconds at Low** [CFD fix] (a finer check of the same simulation gives about 5 % less flushing). What counts is how humid the dome air gets. With 0.3 g of steam per second from the food, the dome air's average dew point is **about 58 °C at Medium (61 to 63 °C at Low)** instead of 86 to 97 °C. The lead's rule (12.3 item 1) is 60 °C or lower at Medium and never above 65 °C at any speed: Medium meets it with a little to spare, and Low is accepted because gentle cooking makes less steam (with the warm incoming air Low has 2 degrees to spare, Issue 49). The glass stays at least 11 degrees (11 K) warmer than the dew point of the air next to it, so it does not fog once it is warm. The fresh air turns in over the pan below the rim, about 30 mm above the floor of a 50 mm deep pan; the steam from the food reaches it by mixing. Limits: a computer simulation (axisymmetric, steady, still air), with the steam carried as a tracer that never condenses and 25 °C incoming air (the real make-up air is warmer, see 0.3); nothing is measured yet. The first Rev A test, a timed fog test of the dome (A2), checks it.

**Will the basket hit tall food?** Not if the food stands less than 30 mm above the pan rim. The lowest point of the lid is the solid **drip dish** (Ø82 mm) in the centre of the basket: it is **30 mm above the rim of every pan**. Around it the flat steel **flange** (out to Ø148 mm) is **36 to 37 mm** above the rim. Beyond the basket the glass rises quickly: 59 mm above the rim at the basket's edge and 43.5 mm at a radius of 100 mm [CAD V4]. These are the same on all four pan sizes.

**What comes off for cleaning, and how.** Three groups, all without tools:
1. **Power puck: wipe clean only.** Push the grip head down slightly, turn the puck 30° and lift it off. It holds the fan, the battery and the electronics, so it is splash-proof (IPX4) but never goes in water or the dishwasher.
2. **Cartridge: replaced, never washed.** Turn the dome over, push the basket up and turn it about 20°, and the basket and cartridge come out together; then unhook the basket from the orange cap. Fit a new cartridge about every 30 cooks [pending D4 model], or when the light ring pulses amber at switch-on.
3. **Dome assembly and steel basket: dishwasher.** The dome assembly (glass, rim, hub and nut, Ø332 mm) goes on the bottom rack and the basket on the top rack. Check that your rack takes 332 mm (Issue 15).

**Where the battery sits, and what protects it from heat.** One 18650 cell lies across the inside of the grip head, the top piece, 37 to 60 mm above the glass and away from the hot air path. What protects it:
- **The parts that make heat while the fan runs are not in the head.** The converter that raises the battery voltage for the fan and the motor driver sit on a small board inside the drum (the **deck board**), where the outgoing air cools them. The head is allowed at most 0.3 W of heat at Medium (lead 12.1 item 5).
- The neck is a thermal break, and the cell keeps at least 1 mm of insulation from the circuit board.
- **Automatic rules in the firmware:** above 52 °C cell temperature the fan runs one speed faster, to cool it (back below 48 °C); at 65 °C the fan stops; a resettable cut-off in the pack opens at 72 to 77 °C in hardware. The cell charges only between 5 and 43 °C: a lid put on the charger warm shows "waiting to charge" (one white segment breathing slowly) and starts by itself when cool; the charge current halves above 38 °C.
- **Honest caveat.** The outlet jet closes over the top of the drum and holds a pocket of warm air round the neck and head: about 47 °C at Medium, 54 °C at Low and 40 °C at High in still air [CFD fix]. The cell is estimated to settle at 48 to 49 °C at Medium; on a long Low cook it would reach about 55 °C, so there the rule moves the fan up to Medium at 52 °C (est., `docs/electronics.md` B7). It is rated 75 °C. **Before a live cell goes in the head, a dummy cell with a small heater must pass rule S1** (under 48 °C after a 20-minute cook at Medium; under 55 °C after 60 minutes at any speed with the step-up). At Low it is expected to pass only with the step-up and with about 3 K to spare (Issue 38).

**What fits, and how tall it stands.** It seals pans of **10, 11, 12 and 12.5 in** (four seats on the rim, all on one level). The lid is Ø332 mm across, stands **133 mm above the pan rim** (60 mm of that above the glass at the centre) and weighs **1,079 g** [CAD V4].

**Hob types.** Simulated for induction, ceramic and electric hobs only. Gas is not validated until the Rev A gas test (A10): on gas, flame gases would climb the dome to the inlet more strongly, and that was not simulated (lead 12.1 item 4).

### 0.2 What is decided (engineering summary)

**Baseline (lead §1, 9.2, 10, 12).**
- C2 lid platform: PPS hub and clamp nut on the glass, the fresh-air annulus in the hub, the basket and cartridge fitted from below.
- A power puck whose drum holds a scroll-less Ø80 backward-curved wheel; one clean-air seam round the drum.
- One consumable: a flat round mini-pleat disc with up-flow, potted into a frame under a cap whose chimney holds a carbon honeycomb plug, loaded from below. The cap's top is the air-wash slot floor and ends in the nozzle lip.
- One protected 30Q-class 18650 cell in the grip head; the fan's power stage on a deck board in the drum.

**The airflow fix (lead 10, 12.1, 12.2), as built in CAD V4.**
1. **Fresh-air inlet:** the open shadow gap at the drum foot, 5.2 mm tall, 18.9 cm². No lip, skirt or shield (12.1 item 2). The path inside keeps 17 cm² or more up to the hub annulus, with R3 rounds at the hub step and at the turn into the annulus.
2. **Clean-air outlet:** one seam round the drum, 4.55 mm tall on the drum face (z +18.45 to +23.0), a passage 6.5 mm long inclined **30° upward (±3°)**, 13.48 cm² net of four thin recessed struts, sharp 1.5 mm lower lip (12.1 item 1). In the exterior simulation 0.0 % of the exhaust returns to the inlet at Low, Medium and High, from every start tried; 10° to 20° were on a knife edge and are not allowed.
3. **Air-wash nozzle:** the cartridge cap ends in a lip at r 76; 12 small ribs on the lip touch the glass and set a 2.0 mm gap (9.25 cm² net, about 4.3 m/s at Medium). The slot stays 4.1 mm deep just upstream of the lip (12.2 item 4).
4. **Stepped basket with an inboard perforated cone:** solid Ø148 drum; solid flange r 50 to 74 falling 1 mm outward to drain; **perforated cone r 50 to 41 at 38°, the only place fumes enter**, R1.5 T2.0 holes, 5 rows, 717 holes, 12.67 cm² open, lined with a 2 × 40-mesh flame-trap sleeve; solid drip dish Ø82; 0.35 mm 304 stainless (12.2 items 1 to 3).
5. **Wider cartridge sealed on a ledge:** frame Ø146, pleat field Ø138, about 0.108 m² of media; the frame's lower edge seals on a ledge ring welded in the basket, so there is no gap round the filter (10.2 item 3); flared chimney mouth 15.0 cm² (10.2 item 5).
6. **One seat plane** for all four pans (10.2 item 1): 133 mm from the pan rim to the top of the head, 0.40 of the lid diameter, accepted by the lead (11.1).

**What the simulation found for this shape** [CFD fix; Medium 4 L/s, 230 °C pan, 0.3 g/s steam, 25 °C make-up air]: under 1 % of the fresh air short-circuits into the basket (was 100 %); 99.5 % of it passes r 120 or goes below the dish first; effective dome flushing 1.79 L/s; dome dew point 57.8 °C; condensation margin on the glass 11.2 K; fume level at the glass 0.021 of the level in the exhaust; air-wash attached down to r 118; glass about 52 °C mean and 82.5 °C at its hottest (59.5 and 86.6 °C, with a 19.5 K margin, in the coupled run with the warm make-up air); dome suction 22.8 Pa. Every criterion of lead 12.2 item 5, with the humidity criterion of 12.3 item 1, is met in simulation: the dome dew point is 57.8 °C against the 60 °C target at Medium (58.3 °C on a finer mesh), with little to spare. The flushing flow is reported beside it but is not a pass/fail number: 1.79 L/s, about 1.70 L/s on the finer mesh (estimate); the original 2 L/s figure is not met and is withdrawn (12.3 item 1). At Low the dew point is 60.9 °C in the comparison run and 63.0 °C in the coupled run with the warm make-up air (quoted in `v2_fix.md`): inside the 65 °C hard limit, above the target, accepted by the lead at 60.9 °C (Issue 49). The same state was reached from a still hot dome and from the old short-circuit flow (no hysteresis, on the narrow-cone variant). Section 9.1 gives the details and the limits.

**Battery and electronics (lead 12.1 items 5 and 6; firmware 0.4; `docs/electronics.md` rev 3).** The fan's boost converter, motor driver, current sense and the Hall switch sit on a deck board in the drum; the head keeps the cell and its protection, the charger, the controller, the halo LEDs and the button. A battery-rail switch with soft start at the head end of the flex is the true "off" (accepted, 12.1 item 5 (a)). Heat released in the head: at most 0.3 W at Medium (filter due included) and 0.6 W at High. Firmware: cell step-up above 52 °C (back below 48 °C); 65 °C stop; charging 5 to 43 °C with "waiting to charge"; charge fold-back to 0.5 A above 38 °C.

**Controls (lead §3, 9.4 to 9.6, unchanged).** One button (the floating cap): first press Medium; short presses step Medium → High → Low → Medium; hold 1 s for off. A three-segment light ring shows the speed actually running; amber, red and breathing patterns show the states. Protection is automatic and silent: one step up above 85 °C exhaust, run-on to cool a hot lid, fan stop on the fire trip (provisional 150 °C; rate trip armed only above 120 °C).

**Mass (lead 10.6, 12.2 item 8):** 1,079 g complete [CAD V4] against a target of 1,100 g and a hard limit of 1,120 g; 1,069 g with the all-silicone rim.

The closed decisions are tabulated in section 11.

### 0.3 Headline numbers

How to read this table: each row is one property of the complete lid; the right column gives the value with its basis. Values marked as pending (see Tags) are D3 values that will be replaced.

| Property | Value |
|---|---|
| Height | 133 mm above the rim of every pan; 60 mm above the glass at the hole (drum to +27, neck 10 mm, head 23 mm) [CAD V4] |
| Size | Lid Ø332 mm; glass Ø280 × 3.0 mm, R 172, Ø92 hole; fits 10, 11, 12 and 12.5 in pans on one seat plane [CAD V4] |
| Food room | 30.0 mm under the drip dish (Ø82) and 36.0 to 37.0 mm under the flange (to Ø148), on every pan [CAD V4] |
| Form | Three bands above the glass: Ø123 drum with the fresh-air gap at its foot and the clean-air seam near its top, a recessed black Ø50 neck, a Ø74 × 23 mm grip head |
| Controls | One flush floating cap button; a three-segment light ring shows Low / Medium / High; colours and breathing show filter due, low battery, waiting to charge and faults |
| Mass | **1,079 g** with 3.0 mm glass and the steel trim band; 1,069 g all-silicone. Target 1,100 g, hard limit 1,120 g [CAD V4] |
| Speeds | Low 3.0, Medium 4.0, High 6.0 L/s (6.4 / 8.5 / 12.7 CFM). Medium is tunable between 3.6 and 4.0 L/s; the prototype firmware starts at 3.65 L/s, and the lead sets the value (lead 11.5; Issue 3) |
| Noise at 1 m *(est., bare fan, no installation credit, about ±4 dB)* | Low 43.1; Medium 46.9 at 4.0 L/s, 45.6 at 3.65 L/s and 45.4 at 3.6 L/s; High 53.0 dBA (`v2_fix.md`). Target Medium ≤ 45 dBA (to be measured): not met on the central estimate anywhere in the tuning range, possible inside the band |
| Air-wash and dome [CFD fix, Medium, 25 °C make-up air] | Short-circuit under 1 % of the fresh air; dome dew point 57.8 °C against the 60 °C target (lead 12.3 item 1; at Low 60.9 °C, and 63.0 °C in the coupled run with the warm make-up air, inside the 65 °C hard limit); glass 11.2 K above it; effective dome flushing 1.79 L/s (dome air replaced every 2.7 s; about 1.70 L/s on a finer mesh, est.; reported, not a pass/fail number); fume at the glass 2 % of the exhaust level; jet on the glass to r 118 |
| Containment [CFD fix] | Dome 22.8 Pa below the room at Medium, 13.2 Pa at Low (at least 6.9 Pa everywhere on the glass and rim at Low); no escape through any opening |
| Outlet back into the inlet [CFD fix, exterior] | 0.0 % at Low, Medium and High with the 30° seam. Make-up air about 37 °C at Medium in a 25 °C room (41 °C at Low, 32.5 °C at High), warmed by the pan wall, not by the exhaust |
| Smoke filtration *(est.)* | About 65 to 85 % of smoke mass per pass; mechanical glass media that oil does not degrade |
| Odour *(est.)* | About half per pass (48 % initial at 4.0 L/s, 51 % at 3.65 L/s, 58 % at Low, for a well-adsorbed probe; `v2_fix.md`) |
| Cartridge life *(est.)* | About 30 cooks (range 19 to 37) [pending D4 model] |
| Cooks per charge *(est.)* | 8.0 typical cooks with Medium at 4.0 L/s (6.4 at end of cell life); 8.7 (7.0) at 3.65 L/s; on the 70 % user-visible window (`v2_fix.md`) |
| Exhaust at Medium *(est., 230 °C pan, electric or induction)* | 71.9 °C at 4.0 L/s (band 68.7 to 74.8 °C); 74.3 °C at 3.65 L/s; the 75 °C limit is reached at 3.56 L/s (`v2_fix.md`, with the warm make-up air). The coupled simulation gives 68.3 °C for the dry gas at 4.0 L/s |
| Hob types | Simulated for induction, ceramic and electric hobs only; gas not validated until the Rev A gas test (A10) |
| Ex-works cost (`docs/BOM_and_cost.md` D4) | $52.79 / $40.88 / $36.34 at 1k / 5k / 10k units; landed at 25 % tariff $74.16 / $55.94 / $49.56; hard tooling about $99k; all one-time costs about $209k. Estimates, not quotes |
| Price (lead D8 and 12.3 item 14) | Lead's ladder: retail $99, launch $89, limited early bird $79. Beside it, the higher ladder: retail $109, launch $99, early bird $89 (about 300), **recommended, not yet confirmed by the founder** (4.3). Cartridge $9.99, three for $24.99 in both |

**Read this plainly.**
- **The fix works on the computer, not yet in your hands.** Every airflow number above is from an axisymmetric, steady simulation in still air. The first Rev A tests (A2, A6, A7) check it with fog and smoke before the basket and cap tools are frozen.
- **The air the lid breathes is warm.** Air heated by the pan's outer wall climbs the glass to the inlet, so the lid breathes about 37 °C air at Medium in a 25 °C room. Every temperature inside the lid is about 4 to 12 K higher than in the comparison runs that breathed 25 °C air (coupled runs at Low and Medium, 6.3). The 1-D model includes it: the exhaust at Medium is 71.9 °C at 4.0 L/s and 74.3 °C at 3.65 L/s, under the 75 °C limit (R11) but close to it at the bottom of the tuning range. The report of the coupled simulation, with High, the 10 in pan and the 260 °C pan, is still to come.
- **Medium misses 45 dBA on the central estimate.** Across the whole 3.6 to 4.0 L/s tuning range the model gives 45.4 to 46.9 dBA (about ±4 dB). Turning Medium down further would push the exhaust over its 75 °C limit, and the lead has ruled that the exhaust limit wins (lead 11.5). Only a measurement (A5) settles it.
- **The grip head sits in warm air** (about 47 °C at Medium, 54 °C at Low, in still air). The battery rules above and test S1 handle it; the margin at Low is about 3 K.
- **Gas hobs are not validated.**
- **A $79 price does not carry the landed cost at 1k to 5k units.** The landed cost is about $74 at 1k and $56 at 5k units at the 25 % tariff floor, so at 1k units even $89 and $99 do not cover each unit's own cost, and at the lead's prices a campaign must reach about 12,500 backers to pay for delivery (`docs/BOM_and_cost.md` sections 2 and 9). The $10 higher ladder brings that to about 8,475 (4.3).

### 0.4 What to do this week (week 0, 23 to 29 November)

1. **Keep V2 private.** Nothing about V2 goes public: no renders, no dimensions, not this document. Book the attorney's read of US 12,185,869 B2 and plan the provisional filing. K11: the US grace period for whatever the V1 landing page showed ends about 12 March 2027.
2. **Send the quotation requests (RFQs).** Every drawing can now come from CAD V4.
   - **Two lid-glass factories** (unchanged): Ø280 × 3.0 mm, spherical R 172 (66 mm rise) or a stock high-dome form with 62 to 68 mm rise, Ø92 hole, written confirmation of the hole; fallback Ø300 / Ø100. No holes other than the centre hole: there is no hole ring in the production design (lead 12.2 item 6).
   - **A stamping house: the stepped basket and the rim trim band.** Basket from the supplier notes in `cad/PARAMS_v4.md`: 0.35 mm 304 or 316; drum Ø148 with a rolled rim; flange r 50 to 74 falling 1.0 mm outward; perforated cone r 50 to 41 at 38°; solid drip dish Ø82; perforation R1.5 T2.0 (1.5 mm holes on a 2.0 mm 60° staggered pitch), 5 rows, 717 holes, 12.67 cm² open, lowest hole edge 1.0 mm above the dish floor and highest 0.9 mm below the bend; **quote both routes**, holes cut after forming (the costed baseline) and a flat blank perforated before forming, with the limits of lead 12.3 item 12 for either: open area 12.0 cm² or more after forming, no hole longer than 2.0 mm, no burr on the food side; burrs to the outside; a welded ledge ring (r 72.6 to 73.65, 0.4 mm, at z −31.05) that the cartridge frame seals on, with its flatness quoted; a formed 2 × 40-mesh 304 sleeve inside the cone; finish order bead-blast, weld, electropolish, passivate (lead 9.8). Trim band: 304, 0.3 × 5 mm, brushed #4, held by a rolled edge over a moulded bead, no adhesive.
   - **A filter OEM: the cartridge at the CAD V4 sizes.** Flat round mini-pleat disc, straight parallel pleats 10 mm deep at 2.5 mm pitch, F9/E10-low glass media, pleat field Ø138 in a Ø146 frame whose lower outer edge seals on the basket's ledge; perimeter potted with polyurethane or silicone rated 140 °C or more; ember-orange PP-GF30 cap whose top is the slot floor and ends in a nozzle lip at r 76 with 12 ribs (1.0 mm) that set a 2.0 mm gap to the glass; flared chimney mouth (15 cm² or more); carbon honeycomb Ø66 × 22 mm, 200 cpsi, in the chimney; LSR seals G4 and G5. Ask whether the frame must be flame-retardant or metal (lead 9.8). Ask for **a spare cap variant with a 1.5 mm nozzle** for the Rev A fallback test (lead 12.2 item 4).
   - **A fan OEM:** send the D4 acceptance points of 5.1 (from the 1-D model re-run: Medium 125 Pa at 5.10 L/s hot, High 216 Pa at 7.21 L/s, maximum speed 7,400 rpm) with the as-built inlet (eye 13.19 cm² net). The noise point waits for the lead's Medium set-point (Issue 3).
   - **Electronics parts for the deck board:** ask distributors and the fan OEM for a 5 V boost converter, a motor driver and a micropower Hall switch that **run at 125 °C ambient**; none is confirmed yet (lead 12.1 item 5 (c); `docs/electronics.md` Issue 35).
3. **Order the Gate 0 ($660) and Rev A ($1,269) lists** in `docs/BOM_and_cost.md` section 3, with the Delta BFB1012VH bench blower (required, lead 9.7), and **the clear PC dome (RB-01)** from the Rev B list: the Rev A fog test needs it. The Rev A list already carries what the new tests need (RA-47 to RA-55, 4.4): the S1 heater (82 Ω, 2 W resistor) and the NTC test plugs, a second thermocouple logger, a fog machine, the 15° and 30° seam inserts and tape shims, the spare 1.5 mm-nozzle cap, the stepped basket blanks, and a gas hob and CO alarm for the gas test.
4. **Build the filter rig and run it** (Gate 0: F0, F1). Cut the test cartridges from an off-the-shelf mini-pleat panel filter with 10 to 12 mm pleats, at least 146 × 146 mm, and pot them into a printed Ø146 ring (lead 9.2).
5. **Prepare Rev A** (tests in week 3, 9.3 and 9.4): drill the clear PC dome with the hole ring (12 to 16 holes Ø10 to 12 at about r 118) and tape it shut (lead 10.7); print the drum with an exchangeable seam insert; build the stainless basket to CAD V4. The first Rev A test is the timed fog test of the dome sweep (A2), then the fume-on-the-glass check (A6) and the smoke test at the seam (A7).
6. **Firmware:** start the prototype firmware 0.4 with Medium at 3.65 L/s (its default; the lead sets the value under 11.5). It has only been tested on the host harness; compile and load it on the XIAO board early (Issue 41).
7. **Do not cook on gas with the prototype** until the gas-stove tests (A3, A10) have run (lead 9.4, 12.1 item 4).

---

## 1. Product definition and requirements

### 1.1 Definition

PanHalo V2 is a universal, see-through, sealed lid for 10, 11, 12 and 12.5 in (25.4 to 31.8 cm) frying pans and sauté pans. A battery fan module draws fumes from under the dome through three stages:
- a washable stainless grease and flame stage (the perforated cone of the basket and its mesh sleeve);
- a pleated mechanical particulate filter;
- an activated-carbon stage.

It returns the filtered air to the room through the clean-air seam. Room air enters through the fresh-air inlet gap at the foot of the drum and is blown as a thin wall jet under the glass (the "air-wash"), which keeps the glass clean and replaces the dome air every few seconds. The suction keeps every rim gap flowing inward.

The product is not an air purifier or a range-hood replacement, and it is not "smokeless". Never say it "eliminates" smoke or odour (lead §6). **It is simulated for induction, ceramic and electric hobs only.** Gas hobs are not validated until the Rev A gas test (A10) (lead 12.1 item 4); on gas the flame must also stay within the pan base, and the fire-trip thresholds are set from the gas-stove test (A3) (lead 9.4).

How to read this table: one row per part the user handles; the last column says how it is cleaned.

| # | Part | What the user does | Cleaning group |
|---|---|---|---|
| 1 | **Power puck** (drum, neck and grip head: fan, deck board, battery, electronics, light ring) | Push the head down slightly, turn 30°, lift off | **Wipe clean only** (IPX4); never immersed |
| 2 | **Cartridge** (orange cap with the air-wash nozzle lip, pleated filter disc in its frame, carbon honeycomb in the chimney) | Comes out from below together with the basket (turn about 20°, pull down), then unhooks from it | **Replaced** about every 30 cooks [pending D4 model] or at the amber "filter due" signal; never washed |
| 3 | **Basket** (Ø148 stainless: drum, flange, perforated cone with its flame-trap sleeve, drip dish, ledge ring) | Hooks onto the cartridge cap; comes off with the cartridge | **Dishwasher** (top rack) |
| 4 | **Dome assembly** (glass, rim with trim band, hub, nut, gaskets), permanent | None | **Dishwasher** (bottom rack; Ø332 mm: check the rack, Issue 15) |

### 1.2 Speeds

All flows are referred to room air at 25 °C (a mass flow in disguise). "Hot flow at the fan" is the actual volume at the fan over a 230 °C pan with 0.3 g/s of steam (`v2_fix.md`).

How to read this table: one row per speed; the ring column is what the user sees.

| Speed | Ring | Flow (L/s, CFM in brackets) | Hot flow at the fan (L/s) | Used for |
|---|---|---|---|---|
| Low | 1 segment | 3.0 (6.4) | 4.03 | Gentle cooking. Also the run-on and guardian speed |
| **Medium** | 2 segments | **4.0 (8.5)**; tunable 3.6 to 4.0; the prototype starts at **3.65 (7.7)** | 5.10; 4.73 at 3.65 L/s | First press; everyday cooking; reference duty for noise |
| High | 3 segments | 6.0 (12.7) | 7.21 | Searing and steam. Also the top step of the automatic protection |

- First press: on at Medium. Each further short press: Medium → High → Low → Medium. Hold for 1 s: off (lead §3).
- **Medium is a firmware set-point**, tunable between 3.6 and 4.0 L/s on the prototype so that Medium meets 45 dBA at 1 m (lead 9.3). On the D4 estimate (`v2_fix.md`) it does not reach 45.0 dBA anywhere in that range: 45.4 dBA at 3.6 L/s and 46.9 dBA at 4.0 L/s (about ±4 dB). The central estimate reaches 45.0 dBA only at 3.49 L/s, where the exhaust would be 75.6 °C, over the 75 °C limit (reached at 3.56 L/s). If 45 dBA and the exhaust limit cannot both be met, the exhaust limit wins and the noise estimate is stated as it is (lead 11.5). The prototype starts at 3.65 L/s; test A5 and the lead set the final value (Issue 3).
- Protection can run the fan above the user's choice (5.3.4): the exhaust step-up above 85 °C and the cell step-up above 52 °C. The ring always shows the speed actually running.

### 1.3 Requirements

How to read this table: one row per requirement. "Target" is what must be met (goals are marked). "Design value" is this revision's estimate or simulation, with its basis. "Status" says where it stands: **Met (CAD)** checked on the CAD V4 model; **Met (simulation)** met in the airflow simulation, still to be measured; **Met (est.)** met on a calculation; **Pending** a D3 value still waiting for a D4 result (the cartridge life); **Open** not yet shown either way; **No** an estimate that misses its target (each is in the Issues list). "Verify" gives the test IDs of section 9. Conditions unless stated: CAD V4 geometry, clean cartridge, 230 °C empty pan, 0.3 g/s of steam, electric or induction hob.

| ID | Requirement | Target (must; goals marked) | Design value | Status | Verify |
|---|---|---|---|---|---|
| R1 | Through-flow, held within ±10 % until "filter due" | Low / Medium / High 3.0 / 4.0 (set-point 3.6 to 4.0) / 6.0 L/s | Constant-flow control (5.3.4). Medium at 4.0 L/s is held to media ×1.49 at its 5,053 rpm speed cap and delivers 3.60 L/s (−10 %) at "filter due"; at 3.65 L/s the cap is 4,808 rpm and 3.29 L/s is delivered (`v2_fix.md`) | Met (est.), at the limit by the cap rule | A1 |
| R2 | System pressure at Medium, clean, hot | ≤ 99 Pa at 4.0 L/s (the pressure at which the D3 noise estimate reached 45 dBA) | 125 Pa at 4.0 L/s, 112 Pa at 3.65 L/s, 110 Pa at 3.6 L/s (1-D model, `v2_fix.md`; 6.1). The air-wash nozzle costs about 11 Pa of dome suction (lead 12.3 item 5); D3's turn round the filter is gone. [CFD fix] at Medium, 25 °C make-up air: 85.1 Pa from the room to the foot of the chimney (below the carbon) and 97.9 Pa to the top of the carbon | **No**: 26 Pa over at 4.0 L/s. Lead 12.3 item 5 restates R2 once the model has landed; that ruling is still to come (Issue 3) | A1 |
| R3 | Dome under-pressure | ≥ 5 Pa at Low everywhere on the glass and rim (lead 10.5); about 20 Pa at Medium accepted (lead 10.2 item 4) | [CFD fix]: Low 13.2 Pa mean, at least 6.9 Pa everywhere on the glass and rim; Medium 22.8 Pa mean, at least 12.2 Pa. 1-D model with the warm make-up air: 14.1 / 23.7 / 49.5 Pa mean at Low / Medium / High, about 7.3 / 12.6 / 26.3 Pa at the least point | Met (simulation) | A1, A2 |
| R4 | Containment, lid seated | No visible smoke escape at Low to High on 10, 11, 12 and 12.5 in pans; inflow at every rim gap | [CFD fix]: inflow at every opening and no fume through any opening at Low and Medium (axisymmetric, still air, 12 in pan) | Met (simulation) | A2 |
| R5 | Noise at 1 m (free-field equivalent), clean | **Medium ≤ 45 dBA** (lead §5, 9.3; to be measured). Goals: Low ≤ 41, High ≤ 52 dBA. No tone more than 6 dB above the adjacent third-octaves | Low 43.1; Medium 46.9 at 4.0 L/s, 45.6 at 3.65 L/s, 45.4 at 3.6 L/s; High 53.0 dBA (`v2_fix.md`). Bare fan, no installation credit, about ±4 dB | **No** on the central estimate anywhere in the 3.6 to 4.0 L/s range; inside the ±4 dB band (Issues 3, 14) | A5 |
| R6 | Noise at Medium as the filter loads | ≤ 48 dBA | 48.3 dBA at the 5,053 rpm speed cap with Medium at 4.0 L/s; 47.2 dBA at the 4,808 rpm cap with Medium at 3.65 L/s; 47.0 dBA at 3.6 L/s (`v2_fix.md`) | **No** at 4.0 L/s (by 0.3 dB); met at 3.6 to 3.65 L/s (Issue 3) | A5, F3 |
| R7 | Particulate, single pass, after oil/IPA discharge | PM2.5 by mass ≥ 65 % (goal 75 %); PM1 ≥ 55 % | 65 to 85 % by smoke mass *(est.)*; the media face velocity is 3.7 cm/s at Medium on the room-air basis (D3: 4.0 cm/s on the same basis), which helps | Open | F1 |
| R8 | Odour stage, initial single-pass for a well-adsorbed probe (toluene) at Medium | ≥ 45 % | 48 % at 4.0 L/s, 51 % at 3.65 L/s, 52 % at 3.6 L/s (58 % at Low) (`v2_fix.md`) | Met (est.) | F2 |
| R9 | Cartridge life to "filter due" | ≥ 25 typical cooks (goal 35) | 19 to 37 cooks (grease-limited); carbon 18 to 36 [pending D4 model] | Pending | F3 |
| R10 | Consumable | Cost of goods ≤ $2.5 at 1k, ≤ $1.8 at 10k; retail ≤ $10 each, ≤ $0.35 per cook | $2.95 / $2.09 from the filter OEM at the 1k / 10k tiers, landed $3.82 / $2.74 [unverified] (`docs/BOM_and_cost.md` D4: the Ø138 disc, the cap with the nozzle lip and ribs). $0.28 to $0.33 per cook at about 30 cooks [pending D4 model] | **No** (Issue 11) | 4.3 |
| R11 | Exhaust temperature at Medium, 230 °C pan, electric or induction | ≤ 75 °C | 71.9 °C at 4.0 L/s (band 68.7 to 74.8 °C); 74.3 °C at 3.65 L/s; 74.7 °C at 3.6 L/s; the limit is reached at 3.56 L/s (1-D model with the warm make-up air, `v2_fix.md`). Coupled fix CFD, dry gas: 68.3 °C at 4.0 L/s | Met (est.) at 4.0 L/s; at the limit at the bottom of the tuning range (Issue 39) | A3, A9 |
| R12 | Hot side (fan, wheel, deck and deck board, hub, nut, cartridge cap and potting, seals) | Rated 120 °C continuous (lead 9.4); potting rated 140 °C or more (lead 9.2); 150 °C survival with the fan off; deck-board parts run at 125 °C ambient (lead 12.1 item 5 (c)). Control: one speed up when the exhaust passes 85 °C | Exhaust 62.5 °C at High to 79.7 °C at Low (band to 82.8 °C) on electric or induction over a 230 °C pan; 89 °C at Low on a 260 °C pan, where the step-up acts (`v2_fix.md`). The coupled fix CFD with the warm make-up air gives the cartridge inlet up to 86.9 °C at Low and 77.2 °C at Medium (6.3); the fan, deck and deck board are not in that model. Gas: about 91 °C at Medium, LOW confidence; gas not validated (R32) | Met (est.) for the exhaust temperatures; deck-board parts **Open** (Issue 40) | A3, A9, A10, S2 |
| R13 | Cell temperature | Charging only at 5 to 43 °C (a lid put on charge outside it waits and starts by itself, lead 12.1 item 6); firmware discharge cut-off 65 °C; firmware cell step-up one speed above 52 °C, back below 48 °C (provisional, lead 12.1 item 5); hardware resettable cut-off 72 to 77 °C (lead 9.5). Charge current folded back to 0.5 A above 38 °C (back below 36 °C). Dummy cell with a 0.3 W heater, still air: ≤ 48 °C after a 20-minute cook at Medium and ≤ 55 °C after 60 minutes at any speed with the step-up applied by hand at 52 °C (S1, lead 12.1); ≤ 60 °C in a 60-min fan-off boil (goal); never above 75 °C | K08/K09 grip-head estimates 30 to 46 °C predate lead 12.1: the air round the head is about 47 °C at Medium, 40 °C at High, 54 °C at Low in still air [CFD fix, exterior]. With the power stage in the drum the head settles at about 55 °C at Low, 48-49 °C at Medium and 42-45 °C at High (est., `docs/electronics.md` B7); S1 estimate 41-45 °C after 20 min at Medium, peak about 52 °C at Low with the step-up (`docs/electronics.md` A10) | Met (est.) at Medium; at Low only with the step-up, about 3 K margin (Issue 38) | S1, S2, A9 |
| R14 | Touch temperatures | Grip head ≤ 50 °C; puck top ≤ 60 °C in use. The glass and the rim trim band are not touch surfaces | Grip head: the air round it is about 47 °C at Medium, 54 °C at Low, 40 °C at High in still air [CFD fix, exterior]; the head settles at 48-49 °C at Medium and about 55 °C at Low (est., `docs/electronics.md` B7). A hand on the head feels warm air, not hot. A forearm crossing the outlet jet 25 to 60 mm from the drum meets up to about 61 °C at about 2 m/s at Medium (67 °C at Low). Puck top: not yet estimated; it follows the exhaust temperature | Grip head met (est.) at Medium and High, **No** on a long Low cook (Issue 38); puck top Open | S1, A9, U1 |
| R15 | Fan-off behaviour | Fan stops within 3 s of a flare; the lid smothers a pan fire; after "off" on a hot lid the run-on keeps the fan at Low until the lid cools | 5.3.4, 7.4. With no check-skirt, part of any fan-off stack flow can leave by the fresh-air path; S2 measures it | Open | S2, S3 |
| R16 | Runtime | ≥ 8 typical cooks per charge when new; ≥ 6 at end of cell life; ≥ 3 h continuous Medium; protected reserve ≥ 45 min Low | On the 70 % user-visible window (`v2_fix.md`): at 4.0 L/s 8.0 / 6.4 cooks, 2.34 h continuous; at 3.65 L/s 8.7 / 7.0 cooks, 2.78 h; at 3.6 L/s 8.9 / 7.1 cooks, 2.86 h. Reserve about 51 min of Low. A long Low cook in still air may run partly at Medium through the cell step-up | Cooks: at the limit at 4.0 L/s, met at 3.6 to 3.65 L/s; continuous Medium: **No** in the whole tuning range (Issue 3) | E2 |
| R17 | Charging | USB-C 5 V, any C-to-C or A-to-C source; ≤ 3.5 h from a cool lid in a 25 °C room; up to about 6 h after cooking or in a warm kitchen accepted (lead 12.1 item 5 (d)); no fan while VBUS is present (hardware) | 1.0 A linear, folded back to 0.5 A above 38 °C: about 3.3-3.6 h from cool, 3.4-4.0 h after cooking, up to about 6 h in a 30 °C kitchen (est., `docs/electronics.md` B7) | At the limit from cool (3.6 h at the low head conductance); longer cases accepted by the lead (Issue 44) | E1, E2 |
| R18 | Mass, complete lid (lead 10.6, 12.2 item 8) | Target 1,100 g; hard limit 1,120 g, with 3.0 mm glass | **1,079 g** [CAD V4]; 1,069 g all-silicone. Not in the CAD mass: the deck board, about 3 to 5 g *(est.; being added to CAD as a body outside the mass total, lead 12.3 item 16)*, and the thicker gaskets of lead 9.8, +2 to 6 g: about 1,090 g at worst. 3.2 mm glass with the trim band: about 1,115 g, over the target and inside the limit, accepted if it is the glass maker's stock thickness (lead 12.3 item 7) | Met (CAD) | 4.2, CAD, T18 |
| R19 | Size and proportion (lead 8.5, 11.1) | About 60 mm above the glass at the hole; puck ≤ Ø125; lid about Ø330; about 133 mm above the rim of every pan (0.40 of the lid diameter, accepted; the 0.38 rule is withdrawn); no part of the centre module may grow in height to pay for anything else | 60.0 mm; drum Ø123; lid Ø332; 133.0 mm on every pan = 0.401 × 332 [CAD V4] | Met (CAD) | CAD, renders |
| R20 | Food room (lead 8.1, 10.2, 12.2 item 7) | Dish underside ≥ 30 mm above the pan-rim plane on every pan; 36 to 37 mm under the flange; glass ≥ 38 mm above that plane between the basket and r 100 | 30.0 mm under the dish; 37.0 mm under the flange at r 50 falling to 36.0 mm at r 74 (its drain slope); glass underside 59.2 mm at r 74 and 43.5 mm at r 100; the same on all four pans [CAD V4] | Met (CAD) | CAD, U1, T18 |
| R21 | Cleaning | Dome assembly and basket dishwasher-safe for 300 cycles; no tools; puck off in 1 motion, basket + cartridge in 1 motion | Puck: push and turn 30°; basket + cartridge: turn 20° and pull (both checked in CAD V4 with zero interference along the path and the bayonets holding without the turn). Dishwasher load 790 g; the Ø332 dome must fit a standard rack (Issue 15) | Met (CAD); rack Open | S4, U1 |
| R22 | Lift and lock | Bayonet locked by the lid's own weight (push-and-twist); 200 N axial and 3 N·m bending without damage; hub-to-glass slip torque ≥ 3 N·m with a locking tab on the nut (lead 9.8); 10,000 oily lift cycles | 7.1, 7.2 (lid weight 10.6 N); the locking tab is still to be drawn | Open | S4 |
| R23 | Safety architecture | The hardware protection chain (5.3.2) works with the MCU erased (K11), including a true "off": the battery-rail switch at the head end of the flex, on the interlock net, with soft start (lead 9.6, 12.1 item 5 (a)), and the boost and driver enables on the deck board. The firmware protection in 5.3.4 is an extra layer on top | 5.3.2; `docs/electronics.md` B2.4, B4 | Open | S2, S3, E1 |
| R24 | Materials | Food-contact zone only glass, 304, platinum silicone (LSR for seals, lead 9.8), food-grade PPS, PP-GF (cartridge); cartridge potting polyurethane or silicone rated 140 °C or more; no BPA polymers; no PFAS in any specified part outside the cell | 4.1 | Open (declarations) | Declarations |
| R25 | Cost | Ex-works ≤ $47 at 1k, ≤ $32 at 10k, ≤ $28.5 at 10k after cost-down; tooling ≤ $85k | $52.79 / $36.34 / $33.19 ex-works; hard tooling about $99k (`docs/BOM_and_cost.md` D4) | **No** on all four | RFQs |
| R26 | Price (lead D8, 12.3 item 14) | Retail $99; launch $89; limited early-bird $79; cartridge $9.99, three for $24.99 | 4.3: shown beside the higher ladder ($109 / $99 / $89), recommended, not yet confirmed by the founder | Decided (D8); the founder decides on the recommendation | Commercial |
| R27 | Controls (lead §3, 9.6, 12.1 item 6) | One button; first press Medium; short press steps Medium → High → Low; hold 1 s off; three-segment ring shows the running speed; ring colours show filter due, low battery and faults (no icons); "waiting to charge" shown as one white segment breathing, never red; no user-visible Auto | 5.3.4 | Open | U1, E1 |
| R28 | Pan range (lead 8.4, 10.2 item 1) | Seals 10, 11, 12 and 12.5 in pans | Rim seats at r 128 / 139 / 149 / 158, all on one seat plane at z −73 [CAD V4] | Met (CAD); real pans to be tried | A2, U1, T18 |
| R29 | Air-wash sweeps the dome and keeps the glass clean (lead 10.5 as restated by 12.2 item 5 and 12.3 item 1) | Short-circuit into the basket ≤ 20 % of the fresh air, and half or more of it past r 120 or below the dish before it enters the basket; dome-mean dew point ≤ 60 °C at Medium (target) and ≤ 65 °C at any speed (hard limit), with a condensation margin on the glass ≥ 5 K; fume level at the glass ≤ 0.1 of the exhaust level; air-wash attached to r 115 or beyond; containment 100 %; the same result from a hot dome and from the short-circuit flow. The dome flushing is reported beside the dew point but is not a pass/fail number; the 2 L/s figure is withdrawn (12.3 item 1) | [CFD fix]: short-circuit 0.5 % (1 of 200 tracked paths); 99.5 % past r 120 or below the dish; dew point 57.8 °C at Medium (58.3 °C on a finer mesh; 57.9 °C in the coupled run with the warm make-up air) and 60.9 °C at Low (63.0 °C coupled); margin 11.2 K (19.5 K coupled); flushing 1.79 L/s (about 1.70 L/s on the finer mesh, est.); fume at the glass 0.021; attached to r 118; no escape; no hysteresis (narrow-cone variant) | Met (simulation), with little to spare at Medium; Low inside the hard limit, above the target, accepted (12.3 item 1) | A2, A6, CFD-1, CFD-2 |
| R30 | Outlet-to-inlet recirculation (lead 10.3 item 4, 12.1 item 1) | ≤ 10 % of the exhaust drawn back into the fresh-air inlet in still air | [CFD fix, exterior]: 0.0 % at Low, Medium and High with the 30° seam, every case started from the captured pattern; axisymmetric, steady, still air, struts not modelled | Met (simulation) | A7, A8, CFD-3 |
| R31 | Heat released inside the grip head (lead 12.1 item 5) | ≤ 0.3 W at Medium (filter due included); ≤ 0.6 W at High with a filter not yet due (the filter-due worst case at High, about 0.7 W, is accepted, 12.1 item 5 (b)) | 0.16 W at Medium 3.65 L/s, 0.24 W at Medium 4.0 L/s with the filter due, 0.43 W at High; 0.69 W at High at the 8 W limit with the filter due (est., `docs/electronics.md` B7, on the D3 power budget) | Met (est.) | S1, E1 |
| R32 | Hob types (lead 12.1 item 4) | Every document and listing says "simulated for induction, ceramic and electric hobs only" until the Rev A gas test has run; on gas, the flame within the pan base | Gas not simulated; the warm-air mechanism that heats the make-up air would carry flame gases up the dome to the inlet more strongly | Open (Issue 30) | A10, A3 |

### 1.4 V1 and V2 compared

How to read this table: the founder's V1 prototype on the left, the V2 of this specification on the right.

| | V1 (the founder's prototype) | V2 (this specification) |
|---|---|---|
| Module | 141 × 112 mm plus a 90 mm handle arm (figures from the programme brief). Measured from `reference/v1_Main_Studio.step` in review: housing Ø130 mm and 80 mm tall above its base flange (112 mm overall including the under-lid filter holder), with a 50 mm-wide handle arm reaching 95 mm past the housing edge | Ø123 drum, Ø50 neck and Ø74 grip head; 60 mm above the glass; no arm |
| Fan | Catalog blower. Advertised: 12 V, 0.25 A (3 W), 3,300 rpm, 18.5 CFM (8.7 L/s) free air, 12.35 mmH2O (121 Pa) shut-off, 48 dBA. P01 infers a 97 × 33 mm-class part; no exact listing was found | Custom Ø80 backward-curved wheel: 4,473 rpm and about 2.3 W at Medium 3.65 L/s; 4,741 rpm and 2.8 W at 4.0 L/s *(est., `v2_fix.md`)* |
| Filter | 95 mm disc stack, 12.5 mm tall: 20-mesh screen, gap, 40 PPI foam, "100 micron" pad, 2 mm carbon sheet, support grid. About 57 cm² effective face (K04) | About 0.108 m² of pleated glass media (about 19 × V1's face) + 26 g carbon honeycomb + washable stainless flame-trap basket |
| Fresh air in | A ring of 16 small (about 5 mm) holes in the panel, or rim gaps | One 360° shadow gap under the drum → hub annulus → 2 mm air-wash nozzle under the glass |
| Installed flow | About 1.7 L/s (range 0.9 to 2.3) by K04; 2.3 to 3.3 L/s by the 1-D model. Not measured | 3 / 3.65 to 4 / 6 L/s held by constant-flow control *(est.)* |
| Noise | 48 dBA catalog rating, bare fan; the prototype was "somewhat loud" | 45.6 dBA at Medium 3.65 L/s, 46.9 dBA at 4.0 L/s *(est., bare fan, about ±4 dB, `v2_fix.md`)*; target 45 |
| Power | 12 V blower; one or two 18650 cells were considered | One protected 18650 (10.8 Wh) in the grip head, USB-C charging; the fan's power stage on a deck board in the drum |

---

## 2. Architecture

### 2.1 What was taken from where

How to read this table: each row is a design element, where it came from, and what this specification changed.

| Element | Source | Change made here |
|---|---|---|
| Sealed clear dome, single centre hole, sealing stepped rim, fresh air from above, coaxial annulus, radial air-wash | Lead concept, C1, C2 | Hole Ø92 in Ø280 glass (one-third rule). The slot floor is the cartridge cap; it ends in a nozzle lip at r 76 with a 2.0 mm gap set by 12 ribs (lead 10.2 item 4, 12.2 item 4) |
| PPS-GF40 hub + threaded PPS nut clamping the glass between two gaskets; annulus moulded into the hub | C2 | Hub flange r 54 (opens the inlet path); R3 rounds at the hub step and the turn into the annulus (lead 12.1 item 2). The nut's 6 posts land on the cap at r 58 and set the slot height; a locking tab on the nut (lead 9.8) |
| Basket fitted from below, so it can be wider than the hole | C2 (judges) | **Stepped basket** (lead 10.2, 12.2): solid Ø148 drum, solid flange, perforated cone r 50 to 41 as the only fume entry, solid drip dish Ø82, welded ledge ring for the cartridge seal. The cartridge carries the bayonet; the basket hooks onto the cap skirt |
| Solid tray: radiation shield and drip catch | Lead, all | Split into the solid flange (r 50 to 74, falling 1 mm outward to drain) and the solid drip dish; the perforations sit only on the cone between them |
| Two layers of fine stainless mesh as a flame trap | C3, K06, K11 | 2 × 40-mesh (0.455 mm aperture) sleeve formed inside the perforated cone |
| Carbon out of the pleats; mechanical glass particulate media | C3, C4, K06 audit | Flat mini-pleat disc with up-flow, field Ø138 in a Ø146 frame, about 0.108 m² (lead 9.2, 10.2 item 3). The frame seals on the basket's ledge: no gap round the filter |
| Bypass seal on the consumable | C1 | Taken further: the dirty/clean boundary is the factory potting and the cap; the frame-to-ledge seal only decides where the fumes enter the pack |
| Ø80 scroll-less backward-curved wheel, sensorless sine/FOC drive, filtered air only, 360° exhaust | C1, C3, K04 | Vaneless gap 17.5 mm (0.22 D) to the struts; felt-lined collector; 4 thin struts, unevenly spaced |
| Puck exhaust | C1, lead §4 | **One seam round the drum aimed 30° up** with a sharp lower lip (exterior fix study; lead 12.1 item 1), 18 mm above the inlet |
| One flat lid/puck interface; catalog blower day-one | C2 | The same interface accepts the 7530 mule deck (Rev A) and the taller 7530 swap-in cap (Rev B fallback, lead 9.7) |
| Constant-flow control as a free filter gauge | C3 | Filter due at media resistance ×2 |
| Floating discs, one reveal, cap-as-button, three-segment halo | C4, lead designer, lead §4, §8.5, 10.3 | Three bands: drum, neck, grip head. The cap is a **flush floating** button inside the grip head (never the grip itself) |
| Cell kept out of the hot path by placement | C5, lead note 6, lead 12.1 item 5 | One protected 30Q-class 18650 across the grip head, at least 1 mm of insulation to the board (lead 9.5). **The heat-making power stage moved to a deck board in the drum** |
| One button, three speeds, silent automatic protection | Lead §3, 9.4, 12.1 | Replaces D1's "Auto plus Max" and tilt-boost. Adds the cell step-up and "waiting to charge" (firmware 0.4) |
| Hot-gas density correction; hot-lid run-on; A-series test table | C2 | Run-on and guardian at Low. The run-on replaces the check-skirt for fan-off heat soak (lead 9.2) |
| Hard fan stop on flare; hardware-only safety chain; removable connectorised pack | Judges, K11, lead 9.6, 12.1 | 170 °C NC thermostat + battery-rail switch at the head end + firmware trips; pack connector rated 3 A or more |
| Stepped universal rim | Lead concept, lead 8.4, 10.2 item 1 | Four seats on **one seat plane**; slim 5 mm brushed-stainless trim band at the outer edge [CAD V4] (baseline); all-silicone fallback |

There is no check-skirt in the baseline (lead 9.2); it stays an optional experiment for test S2. There is no hole ring through the glass in the production design (lead 12.2 item 6); it survives only as a taped-shut experiment on the prototype PC dome (A11).

### 2.2 Half-section

Right half of the lid, axis at the left. Schematic and not to scale: use `cad/renders/v4_section.png` for the true shape. z = 0 is the glass top surface at the hole edge (r 46); heights are in mm. Arrows: `<==` fresh air in, `==>` clean air out, `^` and `<<` the fumes below the glass. The rim (r about 124 to 166) is off the right edge.

```
 z mm   r=0               r25      r37                 r54     r61.5        r74 r76      (r ->)
+60.0  |___________________________.   GRIP HEAD Ø74 x 23: cell, charger, controller, LEDs, button
       | floating cap button Ø44   |\  <- HALO: 45° opal chamfer, r 33.5 to 37, 3 segments
       | [==== 18650 cell, across the head ====]   head board Ø66 in two halves beside the cell
+37.0  |__________      ___________|/  NECK Ø50 x 10, black: flex with the switched battery rail
+27.0  |_________|_____|__________________________________________.   DRUM Ø123, R4 top edge
       | motor in the hub of the Ø80 wheel   >> vaneless gap >> felt \
+23.0  |                                                    ________\ ==>  CLEAN-AIR OUTLET (upper seam):
+18.45 |  wheel: 11 blades, eye Ø52                         \_______/      30° up, 4.55 mm on the face,
+11.5  | ::guard:: | bellmouth R5 | DECK + deck board   |  wall |      sharp lower lip, 4 struts
+10.2  |           |   fresh-air channel 6.5 mm  <========== |       |
 +3.7  |-carbon----|WELL|annulus|=== HUB flange (r 54) ===  \_______|  <== FRESH-AIR INLET (lower gap):
 +0.3  |           |    |   v   |sleeve|G1|                           \     shadow gap 5.2 mm at the drum foot
  0.0 _| honeycomb |    |   v   |      |  GLASS 3.0 mm, R 172, Ø92 hole  \__________________________
 -7.0  | Ø66 x 22  |    |   v___|______|G2|  clamp nut, 6 posts on the cap at r 58      \_____ glass
       | 200 cpsi  |    |  AIR-WASH SLOT: 6.5 mm at r 42, 6.3 at the posts, 4.1 at r 74  ==> 2.0 mm NOZZLE
-13.5  |___________|____|___ CAP (ember orange) = slot floor, cone z -13.5 (r 42) to -17.9 (r 74) _/  at r 76:
-13.75 | flared chimney mouth ^  clean plenum (wedge) <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<< |skirt  air-wash
-21.0  |==== MINI-PLEAT DISC: field Ø138 in a Ø146 frame, pleats 10 mm deep at 2.5 mm pitch ===|   down the glass
       |    ^    ^    ^    ^   up through the media (about 0.108 m2)   ^    ^    ^    ^    ^  |fr
-31.0  |_______________________________________________________________________________________|__ ledge r 72.6
       |  DIRTY PLENUM: 11.6 mm over the dish        __ 4.65 mm (r 50) to 5.65 mm (r 74) <<  |  basket drum
-36.0  |                                       ____/=== SOLID FLANGE r 50 to 74, falls 1 mm =|  Ø148, solid
       |                                 _____/ PERFORATED CONE r 50 -> 41 at 38°: 717 holes Ø1.5,
-43.0  |=== SOLID DRIP DISH Ø82 ========/        2 x 40-mesh sleeve inside: the only fume entry
                                       ^  ^  ^   fumes from the pan rise into the cone, from below
       r=0                           r41  r50
```

### 2.3 The parts along the air path

This walk follows the air from the fresh-air inlet to the clean-air outlet. For each part: what it does, and why it has its shape. Areas and speeds are in 3.3.

**Fresh air in (room air: clean, about 37 °C at Medium in a 25 °C room).**
1. **Fresh-air inlet: the shadow gap at the drum foot.** The drum's bottom edge sits at z +0.3, 5.2 mm above the glass (4.9 mm measured square to the glass), all the way round: 18.9 cm². One inlet, no holes in the glass. It draws inward along the glass and hides in the shadow of the drum over the graphite frit band. Nothing is added at the gap (no proud lip, skirt or shield, lead 12.1 item 2): the air that climbs the glass simply enters.
2. **Under the drum skirt and over the hub flange.** The narrowest point is at r 61, 4.74 mm, 17.9 cm²; the hub flange was cut back to r 54 to open it, and the hub step is rounded R3. The rule is 17 cm² or more all the way to the annulus (lead 10.3 item 2, 12.1 item 2).
3. **Under-deck channel.** 6.5 mm high between the hub top (z +3.7) and the deck underside (z +10.2): 17.15 cm² at r 42.
4. **Hub annulus.** The air turns down through the glass hole in the ring between the hub's well and its outer sleeve (r 36.5 to 42), bridged by six 1.2 mm ribs: 13.17 cm². The turn into it is rounded R3.
5. **Air-wash slot.** Under the glass the air turns outward. The slot's roof is the sleeve end, then the clamp nut's underside, then the glass; its floor is the orange cap's cone (z −13.5 at r 42 to −17.9 at r 74). It is 6.5 mm deep at r 42, 6.3 mm at the six nut posts (r 58) and 4.1 mm just upstream of the lip. The posts land on the cap, so the slot depth is set by the nut, not by the cartridge.
6. **Air-wash nozzle.** The cap ends in a lip at r 76. Twelve 1 mm ribs on the lip touch the glass and set a **2.0 mm** gap, so glass tolerance does not change it: 9.25 cm² net, about 4.3 m/s at Medium. This is the narrowest point of the fresh-air path. A narrow, fast jet clings to the glass (a wall jet); a 1.5 mm nozzle flushed the dome slightly better in the simulation but did not keep the glass clean with the outboard cone, and a 3 mm nozzle was worse on every count (lead 12.2). The 1.5 mm nozzle is the first fallback if the Rev A fume test fails, because it changes only the cap (A12).
7. **The air-wash.** The jet runs down the inside of the glass and stays attached to about r 118, keeping the glass clean (fume at the glass about 2 % of the exhaust level) and warm enough not to fog. Near the rim it turns in over the pan below the rim plane, about 30 mm above the pan floor, and is drawn to the cone [CFD fix]. The rim seal leaks inward: about 0.1 L/s in the CFD, about 0.24 L/s at Medium in the 1-D model (estimates).

**Fumes out (dirty and hot).**
8. **Perforated cone: the only place fumes enter.** A short cone from (r 50, z −36) down to (r 41, z −43), 38° from horizontal and 11.4 mm along its slope, 32.6 cm² gross. Standard perforation R1.5 T2.0 (1.5 mm holes on a 2.0 mm staggered pitch), 5 rows, 717 holes, **12.67 cm² open** (39 % of the cone); 3.2 m/s through the holes at Medium. The holes stop at least 1.0 mm above the dish floor, so a grease film cannot bridge into them, and at least 0.9 mm below the bend. **Why here:** the suction opening sits low and close to the axis, far from the glass, so the flow returning to it no longer peels the air-wash off the glass, and fresh air cannot short-circuit into it (a suction opening right beside the jet swallows it, as the failed final-geometry simulation showed, 9.1 (b)). **Why this wide:** a 4 mm-wide cone at r 50 cost about 11 Pa more from the room to the chimney; the 9 mm-wide cone gives 13 Pa across the cone at Medium with the same clean glass (lead 12.2).
9. **Flame-trap sleeve.** Two layers of 40-mesh 304 on the inside of the cone (28.7 cm² of mesh face). A flame barrier for a clean, cool mesh and a brief flare only, and a droplet catcher; never claimed as a flame arrester in customer copy (K11).
10. **Drip dish and flange.** The solid dish (Ø82, underside z −43) and the solid flange (r 50 to 74, underside z −36 at r 50 falling to −37 at r 74) shield the filter from the pan's radiant heat (K09: a solid tray cuts it 4 to 13 times) and catch every drip from the pleats. The flange drains outward to the drum corner, away from the cone, with no lip at the top of the cone. The dish is the lowest point of the lid: 30 mm above the pan rim.
11. **Dirty plenum.** The space under the filter: 11.6 mm over the dish and 4.65 mm (r 50) to 5.65 mm (r 74) over the flange. The fumes spread out under the whole pack. In the simulation the pack's face flow is uneven: 0.71 to 1.42 times the mean, highest near the centre; the outer half of the pack area takes 45 % of the flow. At a mean of 3.7 cm/s that is still a low face velocity for this media, and a loaded area chokes itself, so the old ±15 % uniformity criterion is withdrawn; test F3 watches the loading pattern (lead 12.3 item 9).
12. **Pleated filter disc.** One flat round mini-pleat pack, straight parallel pleats 10 mm deep at 2.5 mm pitch, field Ø138 in a Ø146 frame: about 0.121 m² gross and **0.108 m² net** (90 % usable after the combs, folds and potting, assumed; CAD V4 models 1,082 cm²; the 1-D model reads 0.102 m² net, Issue 48). The media sees 3.7 cm/s at Medium. Flow goes **up** through it: the dirty face is the underside, so grease drips back onto the flange and dish. The pack is potted into its frame with polyurethane or silicone rated 140 °C or more (the factory dirty/clean seal). The frame's lower outer edge seals on the ledge ring welded inside the basket (r 72.6 to 73.65), so there is no gap round the filter.
13. **Clean plenum.** The wedge between the top of the pack and the underside of the cap; the air flows inward to the chimney.
14. **Flared chimney mouth.** The cap's underside flares into the chimney: 15.0 cm² at the rim of the carbon (r 33, 7.25 mm high; lead 10.2 item 5 asks 15 cm² or more), so the air turns into the chimney without a sharp, narrow corner.
15. **Carbon honeycomb.** Ø66 × 22 mm, 200 cpsi, in the chimney (34.2 cm² face, about 1.2 m/s at Medium): about half of the odour per pass *(est.)*. The chimney's lip seal G4 seals it in the hub's well; three bayonet ears hold the cartridge.
16. **Inlet guard.** Perforated 304, Ø4 holes, 63 % open, at z +9.5 to +10.0: finger protection with the power puck off, and the seat of the exhaust sensor. It is only 1.25 mm above the carbon (the spec asks 3 mm; Issue 37).
17. **Fan.** Ø80 backward-curved wheel, 11 blades, with its outer-rotor motor nested in the hub. The bellmouth (R5 lip) feeds the Ø52 eye; net of the motor's hub cup the eye is 13.19 cm². The wheel runs 1.09 mm from the deck.
18. **Collector.** The air leaves the wheel into a vaneless gap (wheel tip r 40 to the struts at r 57.5, 0.22 D) lined with PET felt; there is no line of sight to the wheel from outside for views more than about 20° above horizontal.
19. **Clean-air outlet: the upper seam.** One passage round the drum, inclined **30° upward**, 6.5 mm long and 3.72 mm wide square to the flow; on the drum face it opens from z +18.45 to +23.0 (4.55 mm). Four thin struts (1.2 mm, recessed 2 mm, unevenly spaced) leave **13.48 cm² net**; their end faces are drawn in the mould-pull direction, so the cap band needs no lifters, and the passage walls and struts are the graphite body colour with a fine matte texture, dark and not glossy (lead 12.3 items 10 and 11); about 3.0 m/s at Medium. The lower lip is a sharp 1.5 mm shelf with no round or chamfer below it, so the jet leaves cleanly; above it the 4 mm cap band ends in the R4 top edge. **Why 30°:** outside the lid the air can settle in two patterns. In the *escaped* pattern the warm jet rises away; in the *captured* pattern it curls down beside the drum and the inlet swallows it (about 82 % of the exhaust came back). Aimed 10° to 20° up the drum sat on a knife edge between them; aimed 30° up the captured pattern did not survive in any case run (lead 12.1). The seam bottom is 18.15 mm above the inlet.

**Fan off.** There is no check-skirt in the baseline (lead 9.2).
- After the user switches off on a hot lid, the run-on keeps the fan at Low until the exhaust is below 45 °C (5.3.4). This handles the heat soak.
- When the fan cannot run (fire stop, flat cell, cable in, no cartridge), the stack flow (about 0.2 L/s) and displaced vapour can leave through the filters and, unfiltered, up the fresh-air path. Steam can then reach the drum and the deck board. Test S2 measures how much leaves by each path.

**Fire mode.** The fan stops (5.3.4). The dome is then closed except for the flame-trapped, filtered path, the fresh-air path and rim seepage. Test S3 checks that the lid still smothers a flare.

### 2.4 External form: floating discs (lead §4, 8.4, 8.5, 10.3, 10.6)

**The idea.** Crisp coaxial discs. The drum floats above the glass on the fresh-air shadow gap; the grip head floats above the drum on a recessed black neck. It is not a bulbous pebble, and it reads as a lid with a low knob, not a tower.

How to read this table: one row per visible element, as built in CAD V4.

| Element | Form |
|---|---|
| Bands in side elevation above the glass | Three: (1) the drum, with the shadow gap at its foot and the clean-air seam near its top; (2) the recessed black neck; (3) the grip head |
| Height | 60 mm above the glass at the hole: drum top +27, neck 10 mm, grip head 23 mm (as low as the 18650 and its walls allow). 133 mm above the rim of every pan, 0.40 × the lid diameter (lead 11.1). No part of the centre module may grow in height |
| Drum | Ø123. Near-vertical sides, R4 top edge, 0.5 mm crown, no visible fasteners |
| Clean-air outlet | One seam, 4.55 mm on the face, aimed 30° up, read as a fine dark line. Four struts recessed 2 mm; the passage walls and struts in the graphite body colour with a fine matte texture, dark and not glossy, no paint (lead 12.3 item 11); sharp lower lip |
| Fresh-air inlet (float line) | The 360° shadow gap at the drum foot (5.2 mm) reads as a dark shadow, so the drum appears to hover over the glass |
| Neck | Ø50, 10 mm tall, recessed, black. Hook grip under the head: 12 mm radial undercut; 10.1 to 10.2 mm finger clearance [CAD V4] (K14 recommends 12 to 14 mm, Issue 16). USB-C at the back of the neck |
| Grip head | Ø74 × 23 mm disc, 2 mm bottom edge round |
| Halo | The 45° opal chamfer ring on the head's top edge (r 33.5 to 37), split into three segments by 4° dividers. Visible at 30 to 63° viewing angles, the cook's typical view (K14 §4.1). No light spill onto the neck |
| Button | A flush floating cap Ø44 in the centre of the head: press anywhere on it. No icons (lead 9.6): the ring's colours carry the battery and filter states |
| Glass | Ø280, R 172. Graphite ceramic frit on the outer glass: a 20 mm band round the hole (r 46 to 66) that hides the hub, gaskets and the nut lip beyond the drum; an 8 mm band at the edge; a lock-alignment dot |
| Basket | Ø148, bead-blasted 304, a plain solid drum like a tea strainer; seen from below, the perforated cone rings the drip dish. It reads as the drum's companion below the glass |
| Rim | Stepped platinum-silicone seal (warm grey), four seats on one plane, with a slim brushed-stainless trim band, 0.3 × 5 mm at r 157.4 to 162.4, as one bright line at the outer edge [CAD V4; lead 10.6]. The band is held by a rolled edge over a moulded bead, no adhesive (lead 9.8). All-silicone is the fallback, and what the first prototype uses (rim from a donor universal lid) |

**CMF (K14 palette A).**
- Warm graphite PBT, VDI 24 to 27 texture (not deep black), on the drum and the grip head.
- Black for the neck and the PPS parts in the shadows. The seam's passage walls and struts are the graphite body colour with a fine matte texture (lead 12.3 item 11).
- Opal white halo at 3,500 to 4,000 K, softly lit (not chrome).
- Warm-grey platinum-silicone rim with a brushed #4 stainless trim line.
- The cartridge cap is the only coloured part (ember orange), so seeing the colour means seeing the filter.

### 2.5 Battery and electronics: where they sit (lead 12.1 items 5 and 6)

How to read this table: where each block of electronics sits, and why there.

| Where | What | Why there |
|---|---|---|
| Grip head (top) | 18650 cell and its protection (≥ 5 A trip, resettable 72 to 77 °C cut-off, 5 A fuse, NTC), head board in two halves beside the cell (charger with fold-back, controller, 12 white + 6 amber + 3 red LEDs, button), battery-rail switch with soft start | Out of the fume path and away from the power stage; the cell lies across the head with at least 1 mm of insulation (1.15 mm in CAD V4). The head sits in a pocket of warm air (about 47 °C at Medium, 54 °C at Low in still air [CFD fix]), so the heat released here is limited: at most 0.3 W at Medium, 0.6 W at High |
| Neck | Flex carrying the switched battery rail (up to 2.6 A), the fan enable, Hall, exhaust-sensor and fan signals | The flex is the only path between head and drum; copper kept no thicker than the current needs, so little heat flows up it |
| Drum (deck board on the fan deck) | 5 V boost converter, motor driver, fan current sense, Hall switch, exhaust-sensor pads; 170 °C thermostat on the guard ring | The outgoing air cools the power stage. Every part must run at 125 °C ambient (a hot-lid wake can start the fan with the deck still at 100 to 110 °C); none is confirmed yet (Issue 40) |

With the battery-rail switch off, the flex and the deck board carry no supply at all: this is the true "off" (lead 9.6, 12.1 item 5 (a)). Details: `docs/electronics.md` Part B and section 5.3.

---

## 3. Dimensions

All dimensions are CAD V4 as built (lead 12.2 item 10), recomputed and cross-checked by `analysis/spec_v2/v4_spec_sizing.py` (65 checks, all agree with CAD V4).

### 3.1 Coordinates and glass geometry

z = 0 is the glass top surface at the hole edge (r 46); z is positive upward; r is the radius from the lid's axis. The glass is a sphere of R 172 (lead 8.2), so its edge is at z −65.8. A lid factory's stock high-dome form with a 62 to 68 mm rise is acceptable if the food room (R20) still holds.

How to read this table: the glass surfaces at each radius. r 61.5 is the drum edge, r 76 the nozzle lip, r 118 where the air-wash leaves the glass in the simulation, r 128 the 10 in seat.

| r (mm) | 46 | 50 | 56 | 61.5 | 66 | 74 | 76 | 80 | 100 | 118 | 128 | 140 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Glass top z (mm) | 0.00 | −1.16 | −3.11 | −5.11 | −6.90 | −10.47 | −11.44 | −13.47 | −25.79 | −40.59 | −50.84 | −65.81 |
| Glass underside z (mm) | −3.12 | −4.30 | −6.28 | −8.32 | −10.16 | −13.80 | −14.79 | −16.87 | −29.50 | −44.75 | −55.39 | −71.07 |
| Slope (°) | 15.5 | 16.9 | 19.0 | 21.0 | 22.6 | 25.5 | 26.2 | 27.7 | 35.5 | 43.3 | 48.1 | 54.5 |

The underside is the concentric inner sphere (R 169, 3.0 mm normal thickness).

**Glass data.**
- Mass 537 g at 3.0 mm, 542 g with the frit bands [CAD V4]; about 573 g at 3.2 mm.
- Hole Ø92 / Ø280 = 0.329, under the 1/3 limit of 93.3 mm.
- Hole-to-edge ligament 94 mm, more than 31 t.
- The glass slope at the clamp (r 46 to 56) is 15.5 to 19.0°. Gaskets G1 and G2 follow it (7.1).

### 3.2 Stack-up and dimension table

How to read this table: one row per element, from the top of the head down to the rim, with its radial extent and height in the frame of 3.1. Every value is CAD V4 as built unless a row says otherwise.

| # | Element | Radial extent (mm) | z range (mm) | Material | Notes |
|---|---|---|---|---|---|
| 1 | Grip head | r 0 to 37 | +37.0 to +60.0 | PBT V-0, non-PFAS, warm graphite | 1.5 mm walls; R2 bottom edge. The 18650 pack keeps at least 1.76 mm of wall (bare cell 2.15 mm) |
| 2 | Halo chamfer ring | r 33.5 to 37 | about +56.5 to +60.0 | Opal light guide (material and flammability class open, lead 9.8) | 45° face 3.5 mm; 0.6 mm shadow gaps; three segments with 4° opaque dividers |
| 3 | Floating cap button | r 0 to 22 | about +58.5 to +60.0 | PBT | Flush, 1.5 mm, 0.3 mm gap round it; 0.3 mm travel, snap dome 250 to 350 gf; 0.40 mm above the pack. No icons (lead 9.6) |
| 4 | Cell pack | 67 long across the head, Ø19.3 | about +38.5 to +58 | 18650 30Q-class + protection | Lies across the head. Removed through the service top cap: a side drawer does not fit (opening 17.4 mm for a 19.3 mm pack; Issue 12) |
| 5 | Head board | Ø66, two halves beside the cell (21.6 mm slot) | beside and above the cell | 4-layer 1.0 mm FR-4 | LEDs at the rim, snap dome at the centre; 1.15 mm insulation gap to the pack (lead 9.5: ≥ 1 mm) |
| 6 | Neck | r 0 to 25 | +27.0 to +37.0 | PBT V-0, black | 1.5 mm wall; flex duct; thermal break; foil at both ends; USB-C receptacle at the back |
| 7 | Cap band (upper shell) | r 0 to 61.5 | +23.0 to +27.0 at the face; motor boss inside | PBT-GF20 V-0, warm graphite | R4 top edge, 0.5 mm crown; forms the seam's upper lip |
| 8 | Clean-air seam (upper gap) | face at r 61.5; passage from r 55.87 | +18.45 to +23.0 on the face | (opening) | 30° ±3° up; 6.5 mm long; 3.72 mm square to the flow; 13.48 cm² net of 4 struts (1.2 mm, at 23 / 107 / 197 / 289°, recessed 2 mm, leaning 30° with the swirl, end faces drawn in the mould-pull direction, lead 12.3 item 10); fine matte texture on the passage walls, modelled in CAD as 0.1 mm liners counted in the net area; lower lip 1.5 mm, edge radius 0 |
| 9 | Collector | r 40 to 57.5 | between the deck (+11.5) and the cap band | PET felt 2.5 mm (lower on the deck r 44 to 50.5, upper under the skin r 44 to 54.5) | Vaneless gap 17.5 mm (0.22 D) |
| 10 | Wheel | r 0 to 40 (blade leading edge r 27) | shroud lip +13.8 to back plate +24.3 | PA66-GF30 or PPS-GF30 (prototype: high-temp SLA or MJF PA12-GF) | D2 80, D1 54, b2 8.5, 11 blades (7 on the prototype), 25° inlet and 40° exit angle |
| 11 | Motor (outer rotor) | r 0 to 14 (hub cup r 16) | from +14.5 | NdFeB SH, class F | Nested in the wheel hub; 0.51 mm to the wheel |
| 12 | Bellmouth | throat r 26 | up to +16.0 | (in the deck) | R5 lip; wheel-to-deck running gap 1.09 mm (lead 9.8: ≥ 1 mm allowing for grommet sag) |
| 13 | Inlet guard | r 0 to 36.95 | +9.5 to +10.0 | 304, 0.5 mm, Ø4 holes on a 4.8 mm hex pitch, 63 % open | 3.80 mm below the wheel; **1.25 mm above the carbon** (spec 3 mm; Issue 37) |
| 14 | Lower drum: deck, skirt, bellmouth, seam lower lip | r 36 to 61.5 | deck underside +9.5 (r < 38.5) and +10.2 outboard; top +11.5; skirt down to +0.3 | PBT-GF30 V-0, warm graphite; hooks in black PPS | 1.5 mm skirt with an inner chamfer at its bottom edge; carries the deck board; 3 bayonet hooks |
| 15 | Deck seal lip G3 | r 36.0 to 37.4 | +3.7 to +9.5 | LSR | Sits on the well rim: fresh air / clean air (benign if it leaks) |
| 16 | Fresh-air inlet (lower gap) | r 61.0 to 61.5 | drum edge +0.3 to the glass (−4.9) | (opening) | 5.2 mm vertical, 4.9 mm square to the glass, 18.93 cm² |
| 17 | Fresh-air channel | r 37 to 61 | +3.7 to +10.2 | (gap) | 6.5 mm, 17.15 cm² at r 42; narrowest 17.90 cm² at r 61 (4.74 mm) |
| 18 | Hub flange + lugs | r 44.75 to 54 (lugs r 47.5 to 55.5) | top +3.7 (lugs +3.0 to +4.2) | PPS-GF40, food-contact grade | Step at r 50 rounded R3; 3 lugs at 90 / 205 / 330°, 20° wide |
| 19 | Top gasket G1 | under the hub flange | above the glass (conical) | LSR, platinum-cure, 50A | 1.2 mm drawn; spec 1.5 to 2 mm to take glass waviness (lead 9.8; tracked) |
| 20 | Glass | r 46 to 140 | top 0 to −65.81; underside −3.12 to −71.07 | Tempered soda-lime 3.0, R 172 | Polished hole, arrised 0.5 to 1 mm |
| 21 | Hub outer sleeve | r 42.0 to 44.75 | +3.7 to −7.0 | PPS-GF40 | 4-start thread (z −5 to −6 in CAD); inner bottom round R2.4 (R4 asked; the wall is only 2.75 mm) |
| 22 | Fresh-air annulus | r 36.5 to 42.0 | +3.7 to −7.0 | (duct) | 13.17 cm² net of 6 ribs (1.2 mm); turn into it rounded R3 |
| 23 | Well | r 35.2 to 36.5 (37.0 below −6) | +3.7 to −12.0 | PPS-GF40 | Bore Ø70.4; 3 bayonet L-slots (horizontal leg z −9.6 to −8.0, 20° turn) |
| 24 | Bottom gasket G2 | under the glass | under the glass | LSR, platinum-cure, 50A | As G1 |
| 25 | Clamp nut + posts | r 44.8 to 65.7 | underside −7.0 at r 44.75 to −9.0 at r 56; lip meets the glass at r 65.7 | PPS-GF40 | 6 posts Ø3 land on the cap at r 58 and set the slot depth; a locking tab against the hub is still to be drawn (lead 9.8) |
| 26 | Air-wash slot | r 42 to 74 | roof: sleeve end, nut, glass; floor: cap cone | (gap) | 6.50 mm at r 42 → 6.34 mm at the posts → 4.10 mm at r 74 |
| 27 | Air-wash nozzle | lip at r 76 | lip crest −16.54; glass underside −14.79 at r 76 | (opening) | 2.0 mm gap set by 12 ribs (1.0 mm wide, r 72.5 to 76) that touch the glass; 9.25 cm² net |
| 28 | Cartridge cap | r 35 to 76 | top cone −13.5 at r 42 to −17.9 at r 74; −12.7 inside r 40; skirt r 72.0 to 73.2 down to −21 | PP-GF30, HDT ≥ 140 °C at 0.45 MPa, rated 120 °C continuous (lead 9.4), ember orange | 1.2 mm wall; slot floor; nozzle lip and ribs; flared chimney mouth underneath; the basket hooks onto the skirt (G5 bead) |
| 29 | Chimney + honeycomb | wall r 33.5 to 35.0; honeycomb Ø66 | −13.75 to +8.25 (22 mm) | PP-GF30; activated-carbon honeycomb 200 cpsi | Lip seal G4 at z +1 to +2; 3 bayonet ears (r 36); magnet in the rim for the Hall interlock |
| 30 | Pack frame | r 72.0 to 73.0 (Ø146) | −21 to −31 | PP-GF30 (flame-retardant or metal: open, lead 9.8) | Lower outer edge seals on the basket's ledge ring; two moulded comb ribs under the pack hold the pleat pitch (lowest cartridge point, 3.65 mm above the flange top) |
| 31 | Mini-pleat pack | field r 69 (Ø138) | −21 to −31 (10 mm deep) | F9/E10-low glass + 2 PET scrims (0.55 mm) | Straight parallel pleats, pitch 2.5 mm, about 55 across the field, mouths 1.4 mm; about 0.121 m² gross, 0.108 m² net *(est.)*; CAD models 1,082 cm² |
| 32 | Pleat-edge potting | 0.9 mm ring at the frame | −21 to −31 | Polyurethane or silicone rated ≥ 140 °C (lead 9.2) | The factory dirty / clean seal |
| 33 | Dirty plenum | r 0 to 73 | over the dish −31 to −42.65; over the flange −31 to −35.65 (r 50) / −36.65 (r 74) | (gap) | 11.6 mm over the dish; 4.65 mm at r 50 to 5.65 mm at r 74 over the flange |
| 34 | Basket drum | r 74 (Ø148) | rolled rim top −19.4 down to the flange | 304 or 316, 0.35 mm, bead-blasted | Solid; hooks onto the cap skirt (skirt r 73.2, drum inside r 73.65; the G5 bead on the skirt closes the gap); rolled rim tube r 0.7. Finish order: bead-blast, weld, electropolish, passivate (lead 9.8) |
| 35 | Ledge ring | r 72.6 to 73.65 | −31.05, 0.4 mm | 304 (welded) | The cartridge frame seals on it; the frame is 0.65 mm inside the drum, closed at the bottom by the ledge |
| 36 | Solid flange | r 50 to 74 | underside −36.0 at r 50 to −37.0 at r 74 | (part of the basket) | Falls 1.0 mm outward (2.4°) to drain grease to the drum corner; no lip at the top of the cone |
| 37 | Perforated cone | r 50 → 41 | −36 → −43 | (part of the basket) | 38° from horizontal, 11.4 mm slant, 32.6 cm² gross; R1.5 T2.0, 5 rows (8.43 mm of the 8.75 mm band; a 6th row needs 10.16 mm), 717 holes, 12.67 cm² open; lowest hole edge 1.10 mm above the dish floor, highest 1.06 mm below the bend |
| 38 | Flame-trap sleeve | inside the cone | −36 to −43 | 2 × 40-mesh 304, 0.18 mm wire | One formed ring; 28.7 cm² of mesh face |
| 39 | Drip dish | r 0 to 41 (Ø82) | underside −43.0 | (part of the basket) | Solid; the lowest point of the lid |
| 40 | Rim | r about 124 to 166 | seat plane −73.0 for all four pans | Platinum silicone 55A, heat-stabilised, warm grey; brushed 304 trim band 0.3 × 5 mm at r 157.4 to 162.4 | Seats at r 128 / 139 / 149 / 158 for 10 / 11 / 12 / 12.5 in pans; the 10 in fin (outer face r 131) is extended about 7 mm to reach the common plane; lid Ø332 |

**Fit checks** [CAD V4].

Head:
- Finger clearance under the head 10.1 mm at r 25 and 10.2 mm at r 37; radial undercut 12 mm (Issue 16).
- The pack lifts out through the shell opening once the service top cap is off (pack corner r 34.86, opening r 35.70); it passes between the board halves (21.6 mm slot for 19.3 mm).
- Pack to button underside 0.40 mm (button travel 0.3 mm); pack to halo 0.55 mm; pack to board 1.15 mm.

Hole, hub and cartridge:
- Hub passes the Ø92 hole (largest hub radius below the flange 44.75 mm); radial clearance hole to sleeve 1.25 mm, with no glass-to-plastic radial contact.
- The chimney (Ø70.0) clears the well bore (Ø70.4); the lip seal G4 interferes by 0.4 mm.
- **Cartridge and basket come out together** with a 20° turn and a straight pull down (no interference along a 60 mm path); without the turn the ears hold.
- **The power puck comes off** with a 30° turn and a lift (no interference along a 30 mm path); without the turn the hooks hold the lugs.
- The frame sits 0.65 mm inside the basket drum and seals on the ledge; there is no annular gap down the side of the filter.
- The lowest cartridge point (the comb ribs) is 3.65 mm above the flange top.

Fan and drum:
- Wheel to deck 1.09 mm; wheel to cap band 0.30 mm; wheel to motor 0.51 mm; wheel to felt 3.95 to 4.0 mm; wheel to guard 3.80 mm (the D2 value was 4.5 mm; 3.8 mm meets ISO 13857 for holes of 4 mm or less, K11).
- Guard to the carbon and to the chimney 1.25 mm (tracked: spec 3 mm, lead 12.2 item 9).
- Wheel tip (r 40) to the strut circle 17.5 mm (0.22 D; at least 0.15 D asked).
- No line of sight from outside to the wheel for views more than about 20° above horizontal; below that the interior is matte black.
- No part-to-part interference anywhere in the model; the volume check against the revolved profiles agrees to 0.03 %.

**Food room and pan fit** (lead 8.1, 10.2 item 1, 12.2 item 7). How to read this table: one row per pan size; heights are above the pan-rim plane, which is the same plane for all four pans.

| Pan | Seat radius (mm) | Seat Ø (mm) / nominal pan Ø (mm) | Under the dish (mm) | Under the flange, r 50 to r 74 (mm) | Glass underside at r 74 / r 100 (mm) | Lid top above the rim (mm) |
|---|---|---|---|---|---|---|
| 10 in | 128 | 256 / 254 | 30.0 | 37.0 to 36.0 | 59.2 / 43.5 | 133.0 |
| 11 in | 139 | 278 / 279 | 30.0 | 37.0 to 36.0 | 59.2 / 43.5 | 133.0 |
| 12 in | 149 | 298 / 305 | 30.0 | 37.0 to 36.0 | 59.2 / 43.5 | 133.0 |
| 12.5 in | 158 | 316 / 318 | 30.0 | 37.0 to 36.0 | 59.2 / 43.5 | 133.0 |

- The lid stands 133.0 mm above the pan rim on every pan (0.401 of the 332 mm lid); overall, from the underside of the rim to the top of the head, 135.3 mm.
- The dish underside is 43.0 mm below the glass top at the hole.
- The seat radius is where each pan's rim lands on the seal; the seat diameters sit within a few millimetres of the nominal pan sizes, and real pans vary: A2 and U1 try donor pans of each size.
- Resting rim-down on a counter, the basket is at least 30 mm clear.

### 3.3 Flow areas and air speeds

Speeds are the mean speed through each section: flow divided by area, with the flow referred to room air at 25 °C. The real speed is higher by the gas expansion, (273 + T) / 298 at the local temperature T, and on the fume side also by the steam: the hot flow at the fan is 4.03 / 5.10 / 7.21 L/s at Low / Medium / High (1.2). The fresh-air path carries less than the fan by the rim seepage (about 0.1 L/s in the CFD, 0.24 L/s in the 1-D model at Medium), which makes it 2.5 to 6 % slower; that is ignored here, as in the CAD. Areas are CAD V4 (`checks.txt`); rows without a CAD value are from the sizing script.

**Fresh-air path.** How to read this table: from the inlet gap to the nozzle, in order; speeds in m/s at each flow in L/s.

| Section | Area (cm²) | Low 3.0 | Medium 3.65 | Medium 4.0 | High 6.0 |
|---|---|---|---|---|---|
| Fresh-air inlet gap at the drum foot (5.2 mm vertical, 4.9 mm square to the glass) | 18.93 | 1.58 | 1.93 | 2.11 | 3.17 |
| Under the drum skirt, over the hub flange (narrowest at r 61, 4.74 mm) | 17.90 | 1.68 | 2.04 | 2.23 | 3.35 |
| Under-deck channel at r 42 (6.5 mm) | 17.15 | 1.75 | 2.13 | 2.33 | 3.50 |
| Hub annulus, net of 6 ribs (r 36.5 to 42) | 13.17 | 2.28 | 2.77 | 3.04 | 4.56 |
| Slot inlet at r 42 (6.50 mm) | 17.15 | 1.75 | 2.13 | 2.33 | 3.50 |
| Slot at the posts, r 58 (6.34 mm, net of 6 posts) | 21.98 | 1.36 | 1.66 | 1.82 | 2.73 |
| Slot just upstream of the lip, r 74 (4.10 mm) | 19.08 | 1.57 | 1.91 | 2.10 | 3.14 |
| **Air-wash nozzle at the lip, r 75.5 (2.00 mm, net of 12 ribs): narrowest** | **9.25** | **3.24** | **3.95** | **4.32** | **6.49** |

**Fume path.** How to read this table: from the perforated cone to the clean-air seam, in order; speeds in m/s (media in cm/s) at each flow in L/s.

| Section | Area (cm²) | Low 3.0 | Medium 3.65 | Medium 4.0 | High 6.0 |
|---|---|---|---|---|---|
| **Perforated cone, open area (717 holes Ø1.5; 39 % of 32.6 cm²): narrowest** | **12.67** | **2.37** | **2.88** | **3.16** | **4.74** |
| Flame-trap mesh face on the cone | 28.68 | 1.05 | 1.27 | 1.39 | 2.09 |
| Dirty plenum over the dish at the cone foot, r 41 (11.6 mm) | 30.01 | 1.00 | 1.22 | 1.33 | 2.00 |
| Dirty plenum over the flange at the cone top, r 50 (4.65 mm; feeds the pack outside r 50) | 14.61 | 2.05 | 2.50 | 2.74 | 4.11 |
| **Pleat media (CAD 1,082 cm², about the 0.108 m² net), cm/s** | 1,082 | **2.77** | **3.37** | **3.70** | **5.54** |
| Clean-plenum entry at the rim of the carbon, r 33 (7.25 mm, flared mouth) | 15.03 | 2.00 | 2.43 | 2.66 | 3.99 |
| Clean plenum under the flared mouth, narrowest at r 37.9 (6.53 mm) | 15.52 | 1.93 | 2.35 | 2.58 | 3.87 |
| Clean-plenum wedge, flow-weighted (narrowest at r 36, 6.95 mm) | 21.59 | 1.39 | 1.69 | 1.85 | 2.78 |
| Carbon honeycomb face Ø66 | 34.21 | 0.88 | 1.07 | 1.17 | 1.75 |
| Honeycomb channels (open-frontal area 69 %, script) | 23.74 | 1.26 | 1.54 | 1.69 | 2.53 |
| Inlet guard, open area (63 % of Ø73.9, script) | 27.01 | 1.11 | 1.35 | 1.48 | 2.22 |
| Impeller eye net of the hub cup (Ø52 / Ø32) | 13.19 | 2.27 | 2.77 | 3.03 | 4.55 |
| Wheel exit, radial (π D2 b2, script) | 21.36 | 1.40 | 1.71 | 1.87 | 2.81 |
| Clean-air seam, passage entry r 55.9 (3.72 mm square to the flow) | 13.04 | 2.30 | 2.80 | 3.07 | 4.60 |
| Clean-air seam, net of 4 struts at r 58.5 | 13.48 | 2.23 | 2.71 | 2.97 | 4.45 |
| Clean-air seam exit on the drum face, r 61.5 | 14.36 | 2.09 | 2.54 | 2.79 | 4.18 |

- The narrowest section of the fresh-air path is the nozzle (9.25 cm², 4.3 m/s at Medium); of the fume path, the perforated cone (12.67 cm², 3.2 m/s).
- The cone's open area is 12.67 cm² against the 13.0 cm² of the interior CFD model (40 % of 32.6 cm²). Lead 12.2 item 2 waived the 13.0 cm² target: about 0.7 Pa more by area ratio *(est.)*. A sixth row of holes does not fit between the drain and bend margins.
- The 1-D model uses these as-built areas (lead 12.2 item 10): cone 12.67 cm² in 0.35 mm sheet plus the mesh, nozzle 9.25 cm², hub annulus 13.17 cm², media 0.108 m² (the model reads CAD's 1,082 cm² as gross and takes 0.102 m² net, Issue 48), clean-plenum entry 15.0 cm², honeycomb face 34.2 cm², impeller eye 13.19 cm², seam 13.48 cm².
- K04's slot rule (3 m/s at Medium, ≤ 5 m/s at High) is met at the seam on the room-air basis (3.0 m/s and 4.5 m/s); the hot gas is faster by the expansion.

---

## 4. Parts, mass, cost

### 4.1 Production part list

Masses are CAD V4 as built [CAD V4] *(est. until weighed)*. Prices are not repeated here: `docs/BOM_and_cost.md` section 4 is the costed BOM (lead 9.1). Part numbers are kept from D3: every D3 number still names the same part, though parts 6, 7, 8, 9, 10, 16 and 17 changed their content (stepped basket, sleeve on the cone, CAD V4 cartridge, lower drum, cap band, head board, flex). The one new part, the deck board, takes the next free number, 19. No number is withdrawn or reused.

How to read this table: one row per production part or assembly, with its material, how it is made, its finish and its CAD mass in grams.

| # | Part | Material / grade | Process | Finish | Mass (g) |
|---|---|---|---|---|---|
| 1 | Dome glass, Ø280 × 3.0 mm, R 172, Ø92 hole, with frit bands | Soda-lime float, fully tempered (ASTM C1048 ≥ 69 MPa) | Cut, edge-grind, drill + polish hole, frit print, bend on a stock high-dome form, temper | Graphite ceramic frit: 20 mm band at the hole, 8 mm at the edge | 542 |
| 2 | Stepped rim, 4 seats on one plane (r about 124 to 166) | Platinum-cure silicone, heat-stabilised (≥ 250 °C intermittent), 55A | Compression mould, post-cure | Warm grey, matte | 108 |
| 2a | Rim trim band (baseline; omitted in the all-silicone fallback) | 304, 0.3 mm, 5 mm wide, at r 157.4 to 162.4 | Roll, weld, brush #4; held by a rolled edge over a moulded bead, no adhesive (lead 9.8) | Brushed | 12 |
| 3 | Hub (flange r 54, lugs, sleeve, well, ribs) | PPS-GF40, food-contact grade | Injection, slides for the external thread | Black, as moulded | 31 |
| 4 | Clamp nut + 6 posts + locking tab | PPS-GF40 | Injection, unscrewing core | Black | 24 |
| 5 | Glass gaskets G1, G2 | LSR, platinum-cure, 50A, 1.5 to 2 mm (lead 9.8) | LSR moulding | | 9 (at 1.2 mm as drawn; +2 to 6 at 1.5 to 2 mm) |
| 6 | Stepped basket, Ø148: drum, flange, perforated cone, drip dish, welded ledge ring | 304 or 316, 0.35 mm | Draw (one or two draws, about 24 mm deep); the cone's holes (R1.5 T2.0, 717 holes, burrs outside) cut after forming, the costed baseline, or a flat blank perforated before forming, chosen on quotes and samples; either route: open area ≥ 12.0 cm² after forming, no hole longer than 2.0 mm, no burr on the food side (lead 12.3 item 12); then bead-blast, weld the ledge ring, electropolish, passivate (lead 9.8) | Bead-blasted, tea-strainer detailing | 61 |
| 7 | Flame-trap sleeve on the cone | 304 woven 40-mesh × 0.18 mm, 2 layers | Cut, form as one ring, fit inside the cone (fixing method to be quoted by the stamping house) | | 5 |
| 8 | **Cartridge** (fitted; consumable): cap with nozzle lip, 12 ribs and flared chimney mouth 21.4; chimney 7.9; honeycomb 26.0; frame Ø146 with combs 6.9; mini-pleat pack 18.0; potting 3.9; seals 0.2 | Cap + chimney PP-GF30; frame with combs PP-GF30 (flame-retardant or metal: open); F9/E10-low glass media + PET scrims; polyurethane or silicone potting ≥ 140 °C; 200 cpsi carbon honeycomb; LSR seals G4, G5; N42SH magnet | Filter OEM: pleat, comb, cut round, pot into the frame, fit to the cap, insert honeycomb, 2K seals | Ember-orange cap | 84 |
| 9 | Lower drum: deck, skirt to the bottom edge, bellmouth, seam lower lip + bayonet hooks | PBT-GF30 V-0 non-PFAS (PPS-GF40 if A3 or S2 require); hooks black PPS | Injection | Warm graphite (skirt visible) | 38 |
| 10 | Cap band: top skin, R4 edge, seam upper lip, motor boss + 4 struts (end faces in the mould-pull direction, no lifters, lead 12.3 item 10) | PBT-GF20 V-0 non-PFAS | Injection; one shot in the body colour | Warm graphite VDI 24 to 27; fine matte texture on the seam passage and the struts, no paint (lead 12.3 item 11) | 31 |
| 11 | Head shell, neck, service top cap | PBT V-0 non-PFAS | Injection | Head warm graphite; neck black (Issue 13) | 19 |
| 12 | Halo light guide (three segments, opaque dividers) + floating cap button | Opal light guide (material and flammability class open, lead 9.8); black dividers; PBT cap | Injection, polished tool | | 4 |
| 13 | Inlet guard + felt liners | 304 0.5 mm perforated; PET acoustic felt 2.5 mm | Pierce; die-cut | | 10 |
| 14 | Fan: Ø80 wheel + outer-rotor BLDC | Wheel PA66-GF30 / PPS-GF30; SH magnets; 2 ball bearings, 150 °C non-PFAS grease | Fan OEM; balanced G2.5; 3 silicone grommets | | 32 |
| 15 | Cell pack | 18650 3.0 Ah, 75 °C discharge class (Samsung 30Q class); protection rated ≥ 5 A, 2.8 V UV, 4.25 V OV; resettable 72 to 77 °C TCO; NTC; 5 A fuse; keyed latching connector rated ≥ 3 A per contact, not JST-PH (lead 9.5, 9.6) | Pack house, UN 38.3 + IEC 62133-2 | Wrapped | 50 |
| 16 | Head board PCBA | Ø66 4-layer in two halves; MCU with 24 to 32 pins; charger with a second ISET resistor and FET for the fold-back; battery-rail switch with soft start (lead 12.1 item 5 (a)); 12 white + 6 amber + 3 red LEDs (lead 9.6). **Accelerometer not fitted** | SMT, conformal coat (not fluorinated), flash, test | | 9 |
| 17 | Harness and flex (switched battery rail, 3 mm power traces, soldered at the deck end), glass-bead exhaust NTC, 170 °C NC thermostat, magnet, grommets, screws, inserts, USB-C receptacle, G3 | | Purchased | | 11 |
| 18 | Packaging: kraft box, pulp cradle (glass rim-supported), manual, 0.5 m USB-C cable | | | | (not in the lid) |
| 19 | **Deck board PCBA (new)**: small 2-layer board on the fan deck with the 5 V boost converter, inductor, motor driver, current-sense shunt and amplifier, micropower Hall switch, exhaust-NTC pads | High-Tg FR-4 (Tg ≥ 170 °C), ENIG; every part rated to run at 125 °C ambient (lead 12.1 item 5 (c)); silicone conformal coat | SMT, coat, test | | not in the CAD mass (being added as a body, lead 12.3 item 16); about 3 to 5 *(est.)* |
| | **Total** | | | | **1,079** (CAD V4; parts 1 to 17) |

There is no check-skirt in the baseline (lead 9.2) and no hole ring in the glass (lead 12.2 item 6).

### 4.2 Mass budget

How to read this table: masses by group as the user handles the lid, from CAD V4; the notes say what is not yet in the model.

| Group | Mass (g) | Notes |
|---|---|---|
| Glass 3.0 mm, R 172, with frit | 542 | +36 g at 3.2 mm |
| Rim: silicone, 4 seats on one plane | 108 | The 10 in fin is extended about 7 mm for the common seat plane |
| Rim trim band, 304, 0.3 × 5 mm | 12 | Omitted in the all-silicone fallback (its volume is then silicone, +2 g) |
| Hub 31 + nut 24 + gaskets 9 | 63 | Gaskets at 1.2 mm as drawn; the 1.5 to 2 mm of lead 9.8 add 2 to 6 g |
| **Dome assembly** | **725** | Dishwasher; with the basket the dishwasher load is 790 g |
| Basket 61 + sleeve 5 | 66 | 0.35 mm 304 |
| Cartridge | 84 | Cap 21.4, chimney 7.9, honeycomb 26.0, frame 6.9, pack 18.0, potting 3.9, seals 0.2 |
| Drum (lower drum 38, cap band with struts and liners 31, wheel 14, motor 18, guard 8, felt 2, G3 2, harness and small parts not modelled 8) | 121 | The deck board is being added to CAD as a body, reported outside the mass total (lead 12.3 item 16): about 3 to 5 g more *(est.)* |
| Grip head and neck (cell pack 50, head board 9, shells and top cap 19, light guide + button 4, USB-C 1) | 84 | |
| **Power puck (twists off)** | **205** | |
| **Complete lid** | **1,079** | Target 1,100 g, hard limit 1,120 g (lead 10.6, 12.2 item 8): 21 g under the target. Weight 10.6 N |
| With the not-yet-modelled items | about 1,090 | + deck board 3 to 5 g + thicker gaskets 2 to 6 g *(est.)* |
| All-silicone rim | 1,069 | |
| 3.2 mm glass with trim band | about 1,115 | Over the target, under the hard limit; 3.0 mm stays the baseline, and 3.2 mm is accepted if it is the glass maker's stock thickness (lead 12.3 item 7) |
| 3.2 mm glass, all-silicone | about 1,105 | |

Glass and rim are 61 % of the lid.

**The light version (lead 8.6).** A moulded PPSU dome gives about 760 g complete (D3 estimate, not re-run). It is the route to a light version and stays a later option (lead D1).

### 4.3 Cost and price: summary of `docs/BOM_and_cost.md`

`docs/BOM_and_cost.md` at revision D4 is the cost authority (lead 12.3 item 13, which replaces 9.1 and 11 item 4). This section only summarises it; read the numbers there, with their status words, before using them. Every number is an estimate, not a quote: no supplier has priced a V2 part yet.

**What D4 costs that D3 did not.** The parts of lead sections 10 to 12, with their CAD V4 masses:
- the stepped basket with its 717 holes cut after forming (the costed route; lead 12.3 item 12): $3.88 at 1k against $2.35 for the D3 basket, the largest single change;
- the deck board with parts rated for 125 °C, the battery-rail switch with soft start and the charge fold-back (head board and deck board together $7.58 at 1k, against $6.65 for the D3 head board);
- the flex that carries 2.6 A through the neck;
- the wider cartridge with the nozzle lip, the 12 ribs and the flared mouth (+$0.12 at 1k);
- the rim with its longer 10 in fin and the narrower 5 mm trim band, the larger lower drum and the outlet seam.

Materials per lid rise by $2.96 at 1k (to $41.03) and by $2.45 at 10k (to $29.95). Hard tooling rises by about $5k: the basket restrike die and laser fixture, the larger cap tool, the deeper lower-drum tool, the deck-board test fixtures, and two allowances that stay until a moulder confirms they are not needed: lifters for the seam struts (their end faces are now drawn vertical so the cap band needs none, lead 12.3 item 10) and spray masking for the seam (the baseline finish is moulded in, lead 12.3 item 11).

How to read this table: one row per cost of one finished lid, at three production volumes and after the cost-down steps. "Ex-works" is the factory price; "landed" is the lid in a US warehouse after sea freight and import duty; "delivered" adds the warehouse, the postage to the buyer and a 4 % replacement reserve.

| Per lid, USD (`docs/BOM_and_cost.md` D4) | 1k units | 5k units | 10k units | 10k after cost-down |
|---|---|---|---|---|
| Materials | $41.03 | $32.92 | $29.95 | $27.35 |
| Ex-works | $52.79 | $40.88 | $36.34 | $33.19 |
| Landed, 25 % tariff (the floor for a China-made first run; tariff unverified) | $74.16 | $55.94 | $49.56 | $45.61 |
| Landed, 10 % tariff (policy-change case only) | $64.68 | $48.26 | $42.57 | $39.10 |
| Delivered (landed + fulfilment + 4 % reserve), 25 % tariff | $93.36 | $74.41 | $67.78 | $63.67 |

- **One-time costs.** Hard tooling about $99,000 (±30 %); bridge tooling for a first 1k to 3k run about $73,300. All one-time costs from prototypes to first production, contract-manufacturer route: about $209k (about $41k before the campaign, $168k after it). Prototypes: $5,168 (4.4).
- **Cost risks new in D4** (ex-works at 5k units): perforating a flat blank with a die instead of cutting the holes after forming, $39.40 (with $8k more tooling); a slow laser, $42.19; deck-board parts at the dear end of the 125 °C range, $41.82. A tariff of 35 % instead of 25 % adds $5.12 to the landed cost at 5k, more than either.
- **Against the requirements.** R25 (ex-works ≤ $47 at 1k, ≤ $32 at 10k, ≤ $28.5 after the cost-down; tooling ≤ $85k) is missed on all four. R10 (cartridge ≤ $2.5 at 1k, ≤ $1.8 at 10k): the cartridge builds up to $2.95 / $2.09 from the filter OEM at the 1k / 10k tiers, landed $3.82 / $2.74 [unverified]; missed (Issue 11). The filter-OEM quote replaces it.

**Price: two ladders, side by side (lead D8 and 12.3 item 14).** The founder decides the prices. The lead's ladder of D8 is the decided one; the cost model recommends moving it up $10, because you have said you would rather raise the price by $10 than cut engineering quality.

How to read this table: one column per ladder. The upper rows are the three prices; the lower rows say what one backer leaves toward the one-time costs at each of those prices (after platform fees, delivery, the 4 % reserve and 10 % marketing, 25 % tariff, organic-led campaign) and how many backers a campaign needs to pay for delivery.

| | Lead's ladder (D8, decided) | **Higher ladder: recommended, not yet confirmed by the founder** |
|---|---|---|
| Retail price (MSRP) | $99 | $109 |
| Launch price (crowdfunding) | $89 | $99 |
| Limited early bird, about 300 units | $79 | $89 |
| Left per backer at 5k units, at the retail / launch / early-bird price | $14.95 / $7.00 / −$0.95 | $22.90 / $14.95 / $7.00 |
| Left per backer at 1k units, same order | −$4.00 / −$11.95 / −$19.90 | $3.95 / −$4.00 / −$11.95 |
| Backers needed to pay for delivery (25 % tariff) | about 12,500 (300 at $79, the rest at $89) | about 8,475 (300 at $89, the rest at $99) |
| Cartridge | $9.99 each; $24.99 for three | Unchanged: $9.99 each; $24.99 for three |

**Read this plainly.**
- **At the lead's prices the programme does not pay for itself.** A $79 lid loses money on every unit up to 5k. At $89 a backer leaves $7.00 at 5k units, and paying for delivery takes about 12,300 backers at $89 alone: 3.9 times the best campaign in this category (AirHood, 3,153 backers; R01, R02). At 1k units even $89 and $99 do not cover each unit's own cost.
- **$99 is not a retail price at a 25 % tariff.** Even at 10k units after the cost-down, your own shop needs about $108 and Amazon about $112 to make their minimum margins (`docs/BOM_and_cost.md` section 9).
- **The higher ladder is necessary but not sufficient.** It cuts the campaign needed from about 12,500 to about 8,475 backers, still about 2.7 times AirHood. A pilot run first, outside money or the levers of `docs/BOM_and_cost.md` section 7.4 are still needed. K12 put the retail price for this cost level at $149 ($129 for a leaner design).
- **Cartridges.** At $9.99, or $24.99 for three, a cook costs the user $0.28 to $0.33 at about 30 cooks per cartridge [pending D4 model]. That fits the $25 to $50 a year that buyers accept (R01, R02) up to about three cooks a week; at four a week it is about $58 a year (`docs/BOM_and_cost.md` section 8). A single cartridge shipped on its own loses about $2.32 at the 1k tier: sell singles only as an add-on to another order.

### 4.4 Prototype parts (founder-buildable)

**Path (lead §7, 9.7):** Gate 0 (filter rig with the Delta bench blower and your V1 blower) → Rev A (works-like mule, metal basting-cover dome; the air tests on the clear PC dome) → Rev B (looks-like, works-like: clear polycarbonate dome, printed drum and head) → tempered-glass samples from the lid factories.

**Budget.** Plan cash on the line-by-line lists in `docs/BOM_and_cost.md` section 3 (D4): **$660 for Gate 0, $1,269 for Rev A and $3,239 for Rev B, $5,168 in all** (required items; $660.39 + $1,269.17 + $3,238.92 = $5,168.48), including about $782 of import duty and handling and $870 of reusable instruments, tools and safety gear, plus $597 of optional extras. The Delta bench blower (about $35 [unverified]) is in the Gate 0 total (lead 9.7). **Order the clear PC dome (RB-01) in week 0:** the Rev A fog test (A2) needs it in week 3. Borrow instruments from the makerspace where you can.

Price tags: [WEB Pxx] seen on the web in that report; [recalled]; [unverified].

**What the D4 lists add** (rows RA-47 to RA-55 and RB-26 to RB-30; the D3 basket rows RA-30 and RB-12 are gone):
- **The stepped basket to CAD V4** (RA-53, two sets; RB-30, a second iteration after the Rev A fog test): laser-cut 0.76 mm 304 flats for the drum strip, the flange annulus (r 50 to 74), the cone sector with the R1.5 T2.0 holes (5 rows, 717), the drip dish (Ø82) and the ledge ring, rolled and joined. 0.76 mm is SendCutSend's thinnest 304 [WEB P04], twice the production sheet, so the prototype cone loses a little more pressure than production will; a printed cone serves the cold fog runs.
- **The S1 heater** (RA-47): an 82 Ω 2 W resistor (0.30 W at 4.95 V) beside the dummy cell (RA-12; RB-29 for the two Rev B heads).
- **The NTC test plug set** (RA-48), including 3.16 kΩ and 4.12 kΩ for the cell step-up and 5.23 kΩ and 5.9 kΩ for the charge fold-back (`docs/electronics.md` A3, A9).
- **A second thermocouple logger and more thermocouples** (RA-49, RB-28): the 20-minute sear (A9), S1 and the gas-hob test (A10) log the fresh air in the inlet gap, the exhaust and the head at the same time.
- **A fog machine** (RA-50) for the timed dome-sweep test (A2) and the smoke test at the seam (A7).
- **15° and 30° seam inserts** for the Rev A drum, plus tape shims for the taped-seam experiment (RA-51; A8, S5).
- **A spare cartridge cap with a 1.5 mm nozzle** (RA-52; A12), printed in PPS-CF with the 12 ribs 0.5 mm lower.
- **A gas hob if you have none, and a CO alarm** (RA-54, RA-55) for the gas-hob test (A10).
- **The hole ring in the PC dome**: a step drill and foil tape (RB-26; A11).
- **Deck boards and power flexes** for the in-head board (RB-27).

**Not in the baseline plan:** a control build of the D3 basket (about $45), for comparison only; optional (lead 12.3 item 15).

**Prototype fans (lead D6, 9.7).** How to read this table: the fans in the order they are used. The reach is the flow each fan gives at full speed through the full D4 stack, cold on the bench and hot over a 230 °C pan with a clean cartridge (1-D model, `v2_fix.md` and `v2_fix.json`, on the fan curves of P01 and K04; est.).

| Order | Fan | Where it goes | Reach on the D4 stack at full speed | Price |
|---|---|---|---|---|
| (a) | **Your V1 blower** | Gate 0 bench: filter rig and cold system curve | Advertised 12 V, 3 W, 3,300 rpm, 18.5 CFM, 121 Pa shut-off, 48 dBA. P01 infers a 97 × 33 mm-class blower [EST]: measure its frame and wheel and read its label. About 3.7 L/s cold and 2.3 L/s hot: the Low and the 3.65 L/s Medium cold-equivalent points, **not Medium 4.0 and not High**; too weak for V2 in use | $0 (owned) |
| (b) | **Delta BFB1012VH-AF00** bench blower: **required** (lead 9.7) | Gate 0 filter rig | 97 × 33 mm, 486 Pa shut-off, 18 W, 60 dBA [WEB P01]. About 8.6 L/s cold and 7.1 L/s hot: reaches High | Price not seen; about $35 [unverified] |
| (c) | **Same Sky CBM-7530BF-150-493-22** (PWM + tach). If not stocked: -150-493-20 or -140-454-20 | Rev A drum, on a printed adapter deck on the production interface | 12 V, 5,000 rpm, 17.82 CFM, 256 Pa shut-off, 53.5 dBA rated, −10 to 70 °C [WEB P01]. About 5.0 L/s cold and 3.7 L/s hot: Low and, just, the 3.65 L/s Medium; **not Medium 4.0 and not High**. Rated 70 °C, below the exhaust it breathes over a 230 °C pan (about 74 °C at its full speed, 80 °C at Low): treat it as a consumable mule fan, keep hot runs short, electric or induction only (Issue 18) | -150-493-20: SGD 29.74 (about $23) for 1, SGD 18.55 (about $14) at 200 [WEB P01]. -140-454-20: $13.39 [WEB P01] |
| (d) | **Rev B: printed Ø80 backward-curved wheel on a small outrunner motor with a sensorless ESC** (the planned route, lead 9.7) | Rev B drum | The production-like wheel; should reach High (not measured). Drive: a hobby 2212-class 920 KV outrunner with a 30 A sensorless ESC, $66.86 for four sets on eBay [WEB P01 §3.6] (RB-20). It is larger than the production motor, and its six-step drive whines, so use it for flow, pressure and heat, not for the noise sign-off. **Fallback:** a taller swap-in cap (+14 mm) that takes the 7530 (RB-21), so Rev B never waits on the wheel | Wheel print (high-temp SLA, or MJF PA12-GF at JLC3DP) $10 to 40 [recalled, P04]. The Nidec 24H motor ($13.49 to 18.81, surplus [WEB P01]) stays a bench option for spinning the wheel |

The hot-wire anemometer is optional (lead 9.7). The 50- and 300-unit pilots would carry the 7530 too, so they would stand about 14 mm taller than the 60 mm target and could not reach High; no published number should come from pilot units (`docs/BOM_and_cost.md` section 11, items 6 and 16).

**What to build, part by part.**
- **Basket (RA-53):** roll and join the laser-cut flats (rivets, or high-temperature RTV108 [WEB P04, price recalled], never on filter media); the build steps are in `docs/build_and_test_plan.md`. Line the cone with two layers of 40 × 40 mesh 304 cloth formed as one ring (RA-31; Alcobra, $13.62 to 37.48 by size, or McMaster [WEB P04]). The web-confirmed cloth has 0.010 in wire and a 0.38 mm opening, a little finer than the production 0.455 mm; that is fine for the prototype. Let any RTV cure, then bake 2 h at 120 to 150 °C before cooking under it (K09).
- **Cartridges (×4 or more):** cut Ø138 discs from an off-the-shelf mini-pleat panel with 10 to 12 mm pleats and a face of at least 146 × 146 mm (G0-22; lead 9.2; no listing has been web-checked [unverified]). Pot each disc into a printed Ø146 frame ring and to a printed cap (with the nozzle lip at r 76 and the 12 ribs that set the 2.0 mm nozzle) and chimney, with a **neutral-cure** (alkoxy or oxime) high-temperature RTV silicone (G0-23); check the cure type and the temperature rating on the datasheet (RTV108 is believed to be acetoxy-cure, which K06 rules out for potting filter media). Cure 24 to 48 h, then bake 2 h at 60 to 70 °C (K06). A cut panel's media may be a charged synthetic, not glass: use these discs for fit, flow and pressure tests, and the glass sheet samples of F1 for efficiency. Honeycomb samples 200 and 300 cpsi (Alibaba 100 × 100 × 50, about $3 to 10 [WEB P02]) core-drilled to Ø66 (RA-03). No hand-pleated radial star is needed.
- **Dome mule (Rev A):** 12 in stainless basting cover ($9.50 to 25.97 [WEB P04]) or 13 in aluminium wok cover; **3-5/8 in (92 mm) bi-metal hole saw**; a universal silicone-rim glass lid as the donor rim for trials [WEB P04]. The donor lids seen fit 10 to 12 in pans; test the 12.5 in seat with a cast or printed silicone rim ring (lead 9.7).
- **Printed parts:** hub, nut, lower drum with an exchangeable seam insert, cap band, grip head, cartridge cap, chimney and frame ring in PA-CF / PPS-CF (own print, annealed) or MJF PA12-GF [WEB P04]. Plain PA12 (HDT about 95 °C at 1.82 MPa) only above the glass; the nut, the cap and anything in the hot dome air in PPS-CF or PA12-GF40 (P04).
- **Electronics (P03 stack and `docs/electronics.md` Part A; Rev B runs tethered from the Rev A electronics box until the in-head board arrives, lead 9.7):**
  - Cell: a flat-top Samsung 30Q with a separate 1S protection board rated 5 A or more, because a protected 30Q was not found for sale (P03; lead 9.5). A protected Samsung 35E ($11.99 [WEB P03]) is for **cold bench work only**: it is rated to 60 °C on discharge and 45 °C on charge.
  - Keystone 1043 holder ($2.90 [WEB P03]). Check that the cell and its protection fit.
  - Adafruit bq24074 charger #4755 ($14.95 [WEB P03]); Pololu U3V70F12 ($22.95 [WEB P03]) for the 12 V 7530; U3V70F5 for 5 V (about $20 to 23 [recalled, P03]); Seeed XIAO RP2040 (about $5.40 [WEB P03]).
  - **Wire the charger's enable pad (CE, wire W20) to the XIAO if the board brings it out.** With it, firmware 0.4 holds charging off while the cell is outside 5 to 43 °C ("waiting to charge", one white segment breathing) and halves the average charge current above 38 °C. Without it, the firmware can only show one red segment and you unplug (the prototype exception of lead 12.1 item 6; `docs/electronics.md` A8).
  - If the Pololu boost passes the cell voltage through when disabled, add a high-side P-MOSFET switch in its supply (RA-46) so "off" is a true off (lead 9.6; `docs/electronics.md` A9 stage 1, where this is measured first).
  - Glass-bead NTC ATH10K1R25 [WEB P03] for the exhaust, plus 2 × 10 k NTC; Bourns SC72AAA resettable TCO [WEB P03; price recalled]; a 5 A fast blade fuse in an inline holder within 50 mm of the cell's positive terminal (lead 9.5; the 7530 draws up to about 3.4 A near full speed, too close to a 4 A fuse, `docs/electronics.md` A7); Hall sensor + N42SH magnets.
  - Pack-side connectors rated 3 A or more per contact (not JST-PH; lead 9.6).
  - Light ring: Adafruit NeoPixel 24-pixel ring, 65.5 mm OD, $16.95 (RGB) or $19.95 (RGBW) [WEB P03]: 8 pixels per segment (lead 9.6). Print the dividers black. Cap the brightness at about 10 % in firmware: a 24-ring at full white can pull about 1.4 A (P03).
  - 16 mm momentary button [WEB P03].
  - **No TP4056/DW01 or MT3608 boards** (5.3.3).
  - Firmware 0.4 has run only on the host test harness: compile and load it on the XIAO first (Issue 41).

**SAFETY: lithium cell, on the bench and in the mule (K08 §8.7, lead 9.5, 12.1 item 5).**
- Run every new thermal situation (gas, fan-off) with the dummy aluminium cell first. Never use a dead or discharged Li-ion cell as a dummy.
- **A live cell goes in the head only after the dummy cell has passed rule S1** (9.3): with the 0.3 W heater beside it, in still air, under 48 °C after a 20-minute cook at Medium and under 55 °C after 60 minutes at any speed, with the step-up applied by hand at 52 °C.
- **Abort any live-cell test at 55 °C** (lead 9.5).
- Never connect a bare, unprotected cell straight to the boost. Use the protection board rated 5 A or more.
- Fit the 5 A fuse (within 50 mm of the cell's positive terminal) and the 72 °C TCO in series from the very first power-up. If the fuse opens without a fault, never fit a bigger one: find out why.
- Do not solder to the cell. Use the holder. Keep the cell's wrap intact: no sharp printed ribs or screws that can reach it.
- Check polarity before inserting the cell.
- Use silicone-insulated wire near the lid. PVC softens at 80 to 105 °C.
- Charge on a tile or metal tray, away from the stove, never unattended, never on or in a warm lid.
- Never charge a cell that is below 2.5 V, dented, or has a damaged wrap: take it to a battery drop-off point. Charge only at 5 to 43 °C: with the charger's CE wire the firmware waits by itself (one white segment breathing); without it, unplug when one segment blinks red.
- Keep the cell out of the hot path: on the bench, the electronics sit beside the dome, not on it.
- If a cell gets hot, swells, hisses or smokes: unplug the charger. If it is safe to do so, lift it with tongs (never bare hands) into a metal pot with a lid and take it outdoors. Do not breathe the fumes; ventilate the room. For a burning lithium-ion cell, plenty of water is acceptable to cool it (K08). Keep a fire blanket and an extinguisher at hand. Never use water on burning oil.

**SAFETY: cutting.** Support the basting cover on a wooden backing block shaped to its crown and clamp both; thin stainless chatters and grabs if it is unsupported (K10). Run the hole saw slowly with cutting oil, wear eye protection and gloves, and deburr the edge: cut stainless is sharp. Never drill, cut or grind tempered glass. Cutting glass-fibre media and carbon honeycomb makes dust: cut outdoors or under extraction, with a dust mask and gloves.

**Rev B looks-like, works-like (weeks 4 to 8).**
- 12 in clear PC dome (LightBulbSurplus 12013-CL, $96.61 [WEB P04]; RB-01, ordered in week 0) with a 92 mm hole. Cut the hole with a hole saw at low speed, the dome supported on a backing buck. **Never laser-cut PC**: it chars and gives off toxic fumes, and most makerspaces ban it in their lasers (K10). Drill the hole ring (12 to 16 holes Ø10 to 12 at about r 118; RB-26) at low speed with water only, no push at breakthrough, inspect each hole edge for cracks, and tape the holes shut (A11; lead 10.7).
- With the fan on over a 230 °C pan the coupled fix CFD, breathing the warm make-up air, puts the inside of the glass at about 60 °C mean and 87 °C at its hottest at Medium, and 65 / 92 °C at Low [CFD fix, coupled]. So the first hot run on the PC dome uses a 180 °C pan with thermocouples on the dome near the hub, at mid-radius and at the edge; go to 230 °C only if the PC stays below 100 °C, and stop if it passes 110 °C anywhere (`docs/build_and_test_plan.md` section 1).
- Rim from a donor universal lid, all-silicone (lead 8.4); a cast or printed ring for the 12.5 in seat (RB-24).
- Dyed MJF drum (lower drum, and the cap band with the 30° seam and its four struts) and grip head in the floating-disc form at the CAD V4 heights, with a black printed neck (RB-02); the printed wheel on an outrunner, or the 7530 under the taller cap (RB-19 to RB-21); electronics tethered from the Rev A box until the head board, deck board and flex arrive (RB-04, RB-27); the second stepped basket (RB-30).
- Custom cartridge samples from a filter OEM (RB-13), as built in CAD V4 with the 2.0 mm nozzle cap. P02 shows OEM filter and carbon cartridges at an MOQ of about 100 [WEB P02]; the flat mini-pleat disc needs its own quote.

**SAFETY: the clear PC dome (K10).** Fan-on use only. Induction or electric hobs only, never gas. Pan at 230 °C or below. Never unattended. With the fan off it reaches 120 to 140 °C and will sag. If the fan stops for any reason, turn off the heat and lift the lid off with oven gloves; after a fire stop or a flame, turn off the heat and leave the lid on. The fan-off test S2 and the gas tests A3 and A10 are never run on it: use the metal mule dome (9.4). The fire test S3 is a lab test, never at home (9.3). Clean with water and mild soap only: alcohol and some degreasers craze PC. PC hazes with repeated steam, so expect it to wear out. For hero video of a real sear, use a glass sample.

**Then: tempered-glass samples** (ordered in week 0, tested after Rev B; RB-14, RB-15).
- 5 to 10 samples, Ø280 × 3.0 mm, R 172 or a stock 62 to 68 mm-rise form, with a Ø92 hole, the 20 mm frit band round it and no other holes, from two lid factories: about $10 to 30 each + $100 to 300 set-up + courier (K10 [recalled]; P04). 3.0 mm is the baseline; ask for 3.2 mm only if it is the factory's stock thickness: it is then accepted (about 1,115 g, inside the 1,120 g limit and over the 1,100 g target; lead 12.3 item 7).
- **SAFETY: glass.** Wear cut-resistant gloves and eye protection when handling samples. Inspect the edge and the hole for chips before any heating. Run the thermal-shock and fragmentation tests (S4) behind a shield.

---

## 5. Fan, filter and electronics

This section specifies the three working systems inside the lid: the fan (5.1), the filter cartridge with the washable basket in front of it (5.2), and the battery and electronics with the controls (5.3). Their place in the lid is in 2.3 and 2.5; their sizes in 3.2.

### 5.1 Fan

**Production choice (lead D6): custom scroll-less backward-curved motorised impeller (K04 rank 1), Ø80 mm, in filtered air only, from a fan OEM.**
- **Wheel geometry** [CAD V4]. D2 80 mm, D1 54 mm (blade leading edge at r 27), eye Ø52 fed by a stationary bellmouth with an R5 lip moulded in the deck; net of the motor's hub cup the eye is 13.19 cm². b1 10 → b2 8.5 mm. 25° inlet and 40° backward exit angle, single circular-arc blades 1.0 mm thick, closed shroud. Running gaps: wheel to deck 1.09 mm (lead 9.8 asks ≥ 1 mm allowing for grommet sag; the sag allowance is still to be checked), wheel to cap band 0.30 mm, wheel to motor 0.51 mm, wheel to guard 3.80 mm.
- **Blade count and struts.** 11 blades with ±4° modulated spacing in production; 7 on the printed prototype. The clean air leaves the wheel through a vaneless gap of 17.5 mm (0.22 D) to the four struts of the outlet seam, unevenly spaced at 23 / 107 / 197 / 289° [CAD V4]. With four struts the lowest blade-strut interaction mode is |m| = 1 for both wheels (11 − 3 × 4 and 7 − 2 × 4), which radiates more readily than the |m| = 3 that D3's eight struts gave the 11-blade wheel *(est., K04 §11.4 method)*. The uneven strut spacing and the wide vaneless gap weaken it; test A5 listens for the tone (Issue 46).
- **Motor.** Outer-rotor 3-phase BLDC nested in the wheel hub, wound for the 5 V rail from the deck-board boost, sensorless sinusoidal/FOC drive with PWM above 25 kHz. Ball bearings with high-temperature non-PFAS grease, SH magnets.
- **Rating.** 120 °C continuous for the motor and wheel (lead 9.4), 150 °C survival.
- **Mounting.** 3 silicone grommets, 30A, mount natural frequency ≤ 20 Hz, soft in shear. Balance G2.5 (0.12 g·mm).

**Operating points (D4).** From the 1-D model re-run on the CAD V4 path (`analysis/model/results/v2_fix.md` and `v2_fix.json`), breathing the warm make-up air of the exterior study and calibrated against the interior fix CFD. The fan curve is K04's 82 mm design target scaled to 80 mm: a target, not data; the electrical power assumes 24 % wire-to-air efficiency. How to read this table: one row per duty, clean cartridge and 230 °C pan unless the row says otherwise; flows in L/s of room air with the hot volume flow at the fan beside it; blade-pass frequency = speed × blades / 60 *(all est.)*.

| Case | Flow (L/s) / hot flow at the fan (L/s) | Fan static pressure (Pa) | Speed (rpm) | Fan electrical (W) | Cell current (A) | Noise at 1 m, bare fan (dBA) | Exhaust (°C) | Blade-pass (Hz, 11 / 7 blades) |
|---|---|---|---|---|---|---|---|---|
| Low | 3.0 / 4.03 | 89 | 3,976 | 1.60 | 0.53 | 43.1 | 79.7 | 729 / 464 |
| Medium at 3.6 L/s (bottom of the tuning range) | 3.6 | 110 | 4,435 | 2.25 | 0.73 | 45.4 | 74.7 | 813 / 517 |
| Medium at 3.65 L/s (the prototype start) | 3.65 / 4.73 | 112 | 4,473 | 2.31 | 0.75 | 45.6 | 74.3 | 820 / 522 |
| **Medium 4.0** | **4.0 / 5.10** | **125** | **4,741** | **2.77** | 0.89 | **46.9** | 71.9 | 869 / 553 |
| High | 6.0 / 7.21 | 216 | 6,277 | 6.58 | 2.07 | 53.0 | 62.5 | 1,151 / 732 |
| Low, filter due (media ×2), flow held | 3.0 | 128 | 4,585 | 2.26 | | 46.2 | | |
| Medium 4.0, filter due, flow held | 4.0 | 174 | 5,363 | 3.80 | | 49.6 | | |
| Medium 4.0 at its 5,053 rpm speed cap, filter due | 3.60 / 4.68 | 155 | 5,053 | 3.12 | 1.00 | 48.3 | 74.7 | |
| Medium 3.65 at its 4,808 rpm speed cap, filter due | 3.29 / 4.34 | 141 | 4,808 | 2.65 | 0.85 | 47.2 | 77.2 | |
| High, filter due, flow held | 6.0 / 7.21 | 283 | 6,904 | 8.61, over the 8 W derating limit | 2.69 unconstrained; the 8 W limit caps it (5.3.4) | 55.0 | 62.5 | |
| Medium 4.0, 260 °C pan | 4.0 / 5.23 | 129 | 4,870 | 2.92 | 0.94 | 47.5 | 80.4 | |
| Low, 260 °C pan | 3.0 / 4.14 | 93 | 4,101 | 1.70 | 0.56 | 43.7 | 89.4 | |
| Medium 4.0, gas (45 °C make-up air, heat ×1.3; LOW confidence, not validated) | 4.0 / 5.39 | 135 | 5,034 | 3.12 | 1.00 | 48.2 | 91.1 | |
| High, gas, filter due (LOW confidence) | 6.0 / 7.66 | 305 | 7,372 | 9.84, over the limit | 3.07 unconstrained | 56.5 | 83.4 | |

Against D3 at Medium 4.0 L/s the fan needs 125 Pa instead of 113 Pa (+13 Pa): the air-wash nozzle raises the dome suction by about 11 Pa, the narrower 30° seam and the smaller as-built eye add 4.5 Pa, and the cartridge path is 2.7 Pa lower. Speed +164 rpm, power +0.26 W, noise +0.8 dB (v2_fix.md). The noise bands, about ±4 dB, are in 6.2.

**Fan RFQ acceptance points (re-issued for D4).** The duty points of the model, with the D2 and D3 margins on top (about +6 % speed and +13 % power):
- **Medium 4.0 L/s, clean, hot:** ≥ 125 Pa at 5.10 L/s (about 0.98 kg/m³), at ≤ 5,030 rpm and ≤ 3.1 W electrical (model: 4,741 rpm, 2.77 W).
- **High, clean:** ≥ 216 Pa at 7.21 L/s, at ≤ 6,660 rpm and ≤ 7.4 W (model: 6,277 rpm, 6.58 W).
- **High, filter due (media ×2), flow held:** 283 Pa at 7.21 L/s needs 6,904 rpm and 8.6 W, above the 8 W derating limit, so High runs a little below 6 L/s at filter due (5.3.4). On gas with the filter due (LOW confidence) about 7,370 rpm: the maximum speed stays 7,400 rpm.
- **Bare noise at 1 m: ≤ 45 dBA at the chosen Medium set-point: must.** The model does not meet it on its central estimate anywhere in the 3.6 to 4.0 L/s tuning range (45.4 to 46.9 dBA, about ±4 dB), so the set-point and this point wait for the lead's ruling under 11.5 (Issue 3).
- Give the fan OEM the as-built inlet: the eye net of the hub cup is 13.19 cm² [CAD V4], not the 21.2 cm² of the D3 sizing.

**Prototype route (lead D6, 9.7).** (a) V1 blower and the Delta BFB1012VH on the bench; (b) CBM-7530BF-150 in the Rev A drum; (c) Rev B: the printed Ø80 wheel on a small outrunner with a sensorless ESC, with a taller cap for the 7530 as the fallback. Details and limits in 4.4. Only the Delta and the printed wheel can reach High.

**Fallback.** If the custom-fan RFQ fails: a 97 × 33 catalog blower (Delta BFB1012L/M class [WEB P01]) in a Ø135 drum, at about +95 g, +12 mm diameter and long distributor lead times. At about 1,174 g (1,079 g + about 95 g, est.) the lid would break the 1,120 g limit.

### 5.2 Filter cartridge

The **cartridge** is the one part the user replaces (1.1). It carries stage 2 (particles) and stage 3 (odour); stage 1 (grease and flame) is the washable steel basket around it. Look at `cad/renders/v4_section.png` and `v4_exploded.png`: the orange cap, the pleated disc and the carbon block are the cartridge; the steel cup below is the basket.

**Stage 1: grease and flame (washable: the basket).**
- **Perforated cone, the only place fumes enter.** A short cone at the bottom of the basket, from r 50 down to r 41 at 38° from horizontal, 32.6 cm² gross. Standard perforation R1.5 T2.0 (1.5 mm holes on a 2.0 mm staggered pitch), 5 rows, 717 holes, **12.67 cm² open**: 3.2 m/s through the holes at Medium on the room-air basis [CAD V4]. The lowest hole edge is 1.10 mm above the dish floor and the highest 1.06 mm below the bend (≥ 1.0 and ≥ 0.9 mm required), so grease lying on the dish cannot bridge into the holes.
- **Flame-trap sleeve.** Two layers of 40-mesh 304 (0.18 mm wire, 0.455 mm aperture, below the about 0.9 mm MESG of hexane-type vapours, K06 §A4), formed as one ring on the inside of the cone: 28.7 cm² of mesh face [CAD V4]. It is a flame barrier for a clean, cool mesh and a brief flare only, and a droplet catcher; it is never claimed as a flame arrester in customer copy (K11).
- **Flange and drip dish.** The solid flange (r 50 to 74, falling 1 mm outward to drain to the drum corner) and the solid drip dish (Ø82) shield the filter from the pan's radiant heat (K09: a solid tray cuts the radiant load on the filter 4 to 13 times) and catch every drip from the pleat pack. The dish is the lowest point of the lid, 30 mm above the pan rim.
- **Loss.** With the real holes and the mesh over the holed band: 16.8 Pa at Medium (holes 8.0, mesh 8.8 Pa), 10.7 Pa at Low and 35.2 Pa at High (1-D model, `v2_fix.md`; 6.1). The fix CFD, which spread a 13.0 cm² open area over the whole cone, gives 13.0 Pa at Medium; the difference is the holes concentrated in the middle of the slope (Issue 42).
- Droplets that pass the mesh fall back onto the dish. No efficiency is credited to the basket.

**Stage 2: particulate (consumable).** One flat round mini-pleat pack; the flow goes up through it (lead D3: F9/E10-low glass, confirmed at gate F1; lead 9.2 and 10.2 item 3 geometry). How to read this table: one row per property of the pleated filter disc.

| Property | Value |
|---|---|
| Pleat pack | Flat, round, straight parallel pleats. Pleat field Ø138 in a Ø146 frame; pleat depth 10 mm (z −21 to −31); pitch 2.5 mm, about 55 pleats across the field; pleat mouths 1.4 mm. About 0.121 m² gross and **0.108 m² net** (90 % usable after the comb ribs, the folds and the potted ends; assumed). CAD V4 models 1,082 cm² |
| Pleat spacing | Two moulded comb ribs under the pack hold the pitch; no hot-melt beads (lead 9.2). The comb ribs are the lowest point of the cartridge, 3.65 mm above the flange [CAD V4] |
| Seals | Factory: the pleat ends are potted into the frame with polyurethane or silicone rated 140 °C or more (G9, the dirty/clean seal; lead 9.2). In the lid: the frame's lower outer edge sits on the ledge ring welded inside the basket (G10, 7.3), so there is no gap round the filter |
| Media | Wet-laid glass microfibre, **F9/E10-low grade**: flat-sheet Δp 40 to 50 Pa at 5.3 cm/s, MPPS ≥ 70 % mechanical. Laminated between two PET spunbond scrims (fibre containment, K09; total 0.55 mm). The lower scrim faces the dirty air and is sacrificial for grease |
| Flow and grease | Up-flow: the dirty face is the underside. Grease collects on the underside of the media and drips onto the flange and the dish (lead 9.2) |
| Feed | The cone feeds the dirty plenum under the pack: 11.6 mm deep over the dish and 4.65 to 5.65 mm over the flange [CAD V4]. In the simulation the face flow is 0.71 to 1.42 times the mean, highest at the centre, and the outer half of the pack area takes 45 % of the flow [CFD fix]. At a mean face velocity of 3.7 cm/s that is still a low velocity for this media, and a loaded area chokes itself: the criterion "face flow uniform to ±15 %" is withdrawn (lead 12.3 item 9). Watch item: test F3 inspects the loading pattern |
| Why mechanical | Oil and heat cannot discharge it; it is rated to 120 °C or more (binder-limited) |
| Pressure | Media and pleat channels: 52.7 Pa at Medium (48.6 + 4.1), 42.3 Pa at Low, 73.1 Pa at High in the design state; 97.2 Pa of media at Medium at "filter due" (1-D model, `v2_fix.md`, on 0.102 m² net, Issue 48). The fix-study comparison run gives 43.8 Pa at Medium with 25 °C make-up air and cooler gas |
| Efficiency *(est.)* | Model: MPPS about 70 % at 5.2 cm/s (the D3 hot face velocity; glass quality factor 0.026 Pa⁻¹). The D4 hot face velocity at Medium is 5.0 cm/s (`v2_fix.md`), so this holds. Honest band with the K06-audit quality factor 0.015 to 0.03 Pa⁻¹: **50 to 75 % at MPPS, 65 to 85 % by smoke mass per pass**, and it does not decay with oil. On the room-air basis the face velocity at Medium is 3.7 cm/s on 0.108 m² (3.9 cm/s on the model's 0.102 m²; D3: 4.0 cm/s) |
| Room level *(est.)* | The room sees about (1 − capture × η), about 20 to 35 % of an open pan's smoke while the lid is down (before deposition credit). Lid lifts are extra |
| Prototype | Ø138 discs cut from an off-the-shelf mini-pleat panel (10 to 12 mm pleats) and potted into a printed Ø146 ring (lead 9.2; 4.4) |

**Stage 3: carbon (consumable, same part; lead D4).** Extruded activated-carbon honeycomb, coconut-shell base, 200 cpsi, Ø66 × 22 mm, in the cartridge's chimney. How to read this table: one row per property of the carbon block.

| Property | Value |
|---|---|
| Mass and place | 26 g block (0.35 g/cm³ grade; carbon fraction to be certified), z −13.75 to +8.25, face 34.2 cm², about 1.2 m/s at Medium on the room-air basis [CAD V4]. The flared chimney mouth gives 15.0 cm² at the rim of the block; the fan guard is 1.25 mm above it (Issue 37) |
| Δp | 14.6 Pa at Medium, 11.3 Pa at Low, 21.8 Pa at High (laminar channels; 1-D model in the design state, `v2_fix.md`). Fix-study comparison run: 12.9 Pa at Medium, 9.5 Pa at Low |
| Channel residence / empty-bed contact time | 10.2 / 14.7 ms at Medium 4.0 L/s; 12.9 / 18.6 ms at Low; 7.2 / 10.4 ms at High (from the hot flows and channel speeds of `v2_fix.json`), against 3 to 6 ms in the category |
| Initial single pass, well-adsorbed probe *(est.)* | NTU 0.66 → **48 % at 4.0 L/s**, 51 % at 3.65 L/s, 52 % at 3.6 L/s, 58 % at Low, 36 % at High (`v2_fix.md`). Sh 3.5 laminar estimate: an upper-bound style figure that ignores competitive and humidity effects. Customer-facing: "about half per pass" (lead §6) |
| Relative humidity at the carbon | 32 % at Medium, 29 % at Low, 35 % at High, in the exhaust taken as well mixed (1-D model with the warm make-up air, `v2_fix.md`; dew point 47 °C at Medium). The fix-study comparison run gives 55 %, because breathing 25 °C air its exhaust is only 59 °C. Humid air lowers what carbon holds (K06); F2 tests at the measured humidity |
| Option for weak species | A 6 mm acid-impregnated (amines) or KMnO₄-alumina (aldehydes) honeycomb slice; add a downstream scrim if KMnO₄ is used (dust). Decide on the F2 odour panel |

**Life *(est.)*.** The 1-D model re-run (`v2_fix.md`) does not report a cartridge life, so the D3 estimates stay, marked as pending.
- **Particulate.** On D3's basis (0.099 m² net): K06's holding capacity of 15 to 30 g/m² to Δp doubling (LOW) gives 1.5 to 3.0 g; area-scaled from K06's 15 to 30 cooks at 0.08 m², that is **19 to 37 cooks** [pending D4 model]. The D4 pack has about 9 % more media. Up-flow lets grease drain off the dirty face, which may help; it is not credited. F3 measures it.
- **Carbon.** Wheeler-Jonas at 5 to 10 % working capacity on about 21 g of carbon: **18 to 36 cooks** [pending D4 model].
- **Rating.** "About 30 cooks [pending D4 model], or when the ring pulses amber." The signal is resistance-based (5.3.4) with a weighted fan-hour backup.

**Cartridge construction (bypass-free by design).**
- The cap (slot floor, nozzle lip and ribs), the chimney, the frame and the potting of the pleat ends form the whole boundary between dirty and clean air. It is made and sealed in the factory; there is no field seal on it.
- Three field seals touch the cartridge, and each is harmless if it leaks alone (7.4):
  - **G4**, the chimney's lip seal in the hub's well bore, separates fresh air from clean air. A leak only lets a little fresh air into the fan.
  - **G5**, the LSR bead on the cap skirt where the basket hooks on, closes the top of the 0.65 mm gap between the frame and the basket drum.
  - **G10**, the frame's lower outer edge on the basket's ledge ring, closes the bottom of the same gap. Only if G5 and G10 both leak can dome air reach the pack without passing the perforated cone and its mesh; it is still filtered.
- Three bayonet ears on the chimney base engage L-slots in the well bore (7.3). The cap's top face sits on the nut's six posts at r 58, so the depth of the air-wash slot is set by the nut, not by the cartridge.
- The basket hooks onto the cap skirt; cartridge and basket come out together.
- An N42SH magnet in the chimney rim drives the Hall switch on the deck board (the cartridge interlock).
- Whether the frame must be flame-retardant or metal is open (lead 9.8; Issue 13).

### 5.3 Power and electronics

`docs/electronics.md` revision 3 is the electronics document: Part A is the prototype build, Part B the production design. This section summarises it and points to it; it does not repeat its tables. The prototype firmware is `firmware/panhalo_proto/panhalo_proto.ino` version 0.4. It has passed the host test harness in `firmware/host_test/` (76 scenario runs, 428 checks, 30 deliberate rule breaks all caught) but has never been compiled for the XIAO board (Issue 41).

#### 5.3.1 Production architecture: head board, flex and deck board

**In plain words.** The electronics are split in two, so that the parts that make heat while the fan runs sit in the drum, where the outgoing air cools them, and not next to the battery (lead 12.1 item 5). 2.5 shows where each block sits.
- **Head board** (in the grip head; Ø66 mm, 4 layers, made as two halves beside the cell [CAD V4]): the cell pack and its protection, both cell NTCs, the charger with its power path and fold-back, the MCU, the halo LEDs, the button, and the **battery-rail switch** that feeds the flex. The head may release at most 0.3 W at Medium (filter due included) and 0.6 W at High (R31); the estimate is 0.16 W at Medium 3.65 L/s and 0.43 W at High (`docs/electronics.md` B7, on the D3 power budget).
- **Flex** through the neck: the switched battery rail and its return (up to 2.6 A), the fan enable (FAN_EN), the Hall supply and output, the exhaust NTC, the driver's PWM and FG lines and the fan-current signal (7.6; `docs/electronics.md` B6).
- **Deck board** (in the drum, on the fan deck): the TPS61022 5 V boost with its inductor and capacitors, the motor driver, the shunt and current-sense amplifier, the micropower Hall switch and the exhaust-NTC pads, with tabs to the 170 °C thermostat on the guard ring. Every part must run at 125 °C ambient and survive 120 °C unpowered, because a hot-lid wake can start the fan while the deck is still at 100 to 110 °C (lead 12.1 item 5 (c)); none is confirmed yet (Issue 40). High-Tg FR-4 (Tg ≥ 170 °C), ENIG, silicone conformal coat (`docs/electronics.md` B6).

How to read this table: one row per block of the production electronics, the choice made, why, and where `docs/electronics.md` gives the detail.

| Block | Choice | Why | Detail |
|---|---|---|---|
| Cell | 1 × 18650, 3.0 Ah, 10.8 Wh, discharge rated to 75 °C (30Q class; lead D7, 9.5) | Steel can, CID, vent (lead note 6). The 35E is only 60 °C (P03). In the grip head, out of the fume path. The head sits in a pocket of warm air (about 47 °C at Medium and 54 °C at Low in still air [CFD fix, exterior]), so the firmware steps the fan up above 52 °C cell temperature, and rule S1 must pass before a live cell goes in (5.3.4, 9.3) | B2.3, B7 |
| Pack protection | Protection circuit with OC trip ≥ 5 A, UV 2.8 V, OV 4.25 V (a flat-top cell plus a separate 1S protection board if no protected 30Q can be bought, lead 9.5); **resettable 72 to 77 °C TCO** (Bourns SC72/SC77 class) taped to the cell; 5 A fuse inside the wrap and a 5 A chip fuse at the connector; NTC; keyed, latching connector rated **≥ 3 A per contact, not JST-PH** (lead 9.6) | The DW01 + single-8205A combination trips at 3.0 to 3.6 A (P03); the derated worst-case draw is about 2.6 A. A one-shot fuse would die in one fan-off steam event (K11). JST-PH is a 2 A-per-contact family (K08) | B2.3 |
| Charger (head board) | TI BQ24075 power-path charger with the hardware NTC window and safety timer. 1.0 A, **folded back to 0.5 A while the cell is above 38 °C** (back below 36 °C; a second ISET resistor switched by the MCU, so 0.5 A is the default with the MCU erased). Firmware allows charging only at 5 to 43 °C and stops at 4.10 V (lead 9.5); outside the window a lid on the charger shows **"waiting to charge"** (one white segment breathing slowly) and starts charging by itself inside 7 to 41 °C (lead 12.1 item 6) | Hardware temperature window (K08, K11). The fold-back keeps the charger's own heat in the head from pushing the cell back out of the window (lead 12.1 item 5). The fan current no longer passes through the charger | B2.2 |
| USB-C | 5 V sink, 2 × 5.1 kΩ on CC, TVS ≥ 20 V stand-off, sealed receptacle at the back of the neck [CAD V4] (7.8) | No PD, no adapter in the box | B2.1 |
| Battery-rail switch (head board) | Logic-level P-MOSFET (R_DS(on) ≤ 10 mΩ at −2.5 V, ≥ 20 V, ≥ 6 A) at the head end of the battery rail, with soft start, driven by the FAN_EN net: MCU request **and** no USB (charger PGOOD) **and** cartridge present (Hall). Accepted by the lead (12.1 item 5 (a)) | With it off, the flex, the boost and the driver have no supply at all: the true "off" of lead 9.6, also asleep, on the charger and in ship mode. The soft start keeps the inrush from tripping the pack protection | B1, B2.4 |
| Fan rail (deck board) | TI TPS61022 synchronous boost to 5 V (6.5 A minimum valley current limit, P03), its EN on FAN_EN with its own pull-down on the deck board | Regulated rail = constant fan performance across the state of charge. A broken FAN_EN conductor turns it off | B2.4 |
| Motor drive (deck board) | Sensorless sinusoidal/FOC 3-phase driver for 5 V (TI DRV10964 / MCF8315 class), next to the boost; speed loop on the FG signal; 20 mΩ shunt and a gain-50 amplifier for the fan current | Quiet commutation (K04 §11.8). Its loss (about 0.25 W at Medium, est.) stays out of the head | B2.5 |
| MCU (head board) | A 24- to 32-pin part (lead 9.6), Arduino-programmable, with EEPROM for the counters, the fire latch and the wake lockout. About 19 signals plus the LEDs: a 32-pin part drives the 9 LED channels directly; the 24-pin ATtiny3217 needs an I²C LED driver; choose at schematic capture | Pin budget; the CH32V003 of the D1 cost-down has 20 pins or fewer and is outside the range (Issue 11 note) | B2.6 |
| Sensors | Glass-bead exhaust NTC (−40 to 270 °C) on leads from the deck board, under the inlet guard in the clean air leaving the carbon, 5 to 10 mm from the boost's heat (its place in the 1.25 mm gap above the carbon is not yet drawn, Issue 37); cell NTC; optional board NTC; Hall switch on the deck board, rated 125 °C, 2 to 4 mm from the magnet in the chimney rim | **No accelerometer in the baseline** (lead §3). A LIS2DH12-class footprint may stay as a do-not-fit option | B2.7 |
| Fire cut | **NC bimetal thermostat, 170 °C (provisional)**, clipped to the guard ring, between the boost output and the driver on the deck board | Works with the MCU erased. K11: at least 25 K above the measured gas maximum; set after tests A3 and A10 | B2.5, B4 |
| UI | Floating cap → snap dome; three-segment halo with **12 white + 6 amber + 3 red LEDs** (4 + 2 + 1 per segment; lead 9.6); optional mutable piezo. No dead-front icons: the ring's colours and motion carry the battery, filter and charging states | Lead §3; K14 states: colour plus count or motion, ≤ 2 Hz | B2.8, B2.9 |
| Not fitted | Radio, ionizer, UV, coin cell, PFAS coatings, accelerometer, dead-front icons | K11 "keep it dumb"; lead §3, 9.6 | |

The head board is conformally coated in acrylic or silicone, the deck board in silicone rated 150 °C or more; neither coat is fluorinated. Spacing is ≥ 1 mm between battery-positive and ground copper, and at least 1 mm of insulation separates the cell from the head board (lead 9.5; 1.15 mm in CAD V4). Sleep current is ≤ 15 µA; in ship mode the battery-rail switch is off, so the flex and the deck board are unpowered (`docs/electronics.md` B5).

#### 5.3.2 Protection chain (hardware first)

Each layer works with the MCU erased. `docs/electronics.md` B4 traces each interlock across the flex and shows that a broken flex conductor fails safe (fan off).
1. Cell CID and vent.
2. Protection circuit (≥ 5 A).
3. 5 A fuse (plus a chip fuse at the pack connector).
4. Charger NTC window and timer; 0.5 A default charge current without the MCU.
5. Resettable 72 to 77 °C TCO.
6. 170 °C thermostat in the motor supply on the deck board.
7. USB interlock: PGOOD on the FAN_EN net opens the battery-rail switch in the head and drops the boost and driver enables on the deck board (no fan on USB; lead 9.6).
8. Cartridge interlock: the Hall switch on the deck board, its output up the flex to the FAN_EN net: the same switch and enables.
9. Fixed perforated guard: the finger test passes with the power puck removed, with no switch needed (K11 §12.4).

The MCU adds the firmware layer of 5.3.4: the exhaust step-up, the cell step-up (52 °C on, 48 °C off), run-on, guardian, the fire-stop latch, the sensor-fault rule, the cell cut-offs, waiting to charge, the charge fold-back above 38 °C, the derating and the warnings.

#### 5.3.3 Prototype electronics

Use the P03 stack in 4.4 and `docs/electronics.md` Part A. Bench first on a 12 V adapter, then on the cell.
- **No TP4056/DW01 modules.** They trip at 3.0 to 3.6 A. The prototype's 7530 on its 12 V boost draws up to about 3.4 A from the cell near full speed (`docs/electronics.md` A6); the production fan at High draws about 2.1 A clean, and up to the 2.6 A of the 8 W derating cap at "filter due" (`v2_fix.md`).
- **No MT3608.** It is limited to about 3.6 W at 12 V.
- **True off.** If the Pololu boost passes the cell voltage when its EN is low, add a high-side P-MOSFET switch in its supply, driven by the interlock node (lead 9.6). The leak check in `docs/electronics.md` (A9, stage 5) must pass before any cooking test.
- **Charger enable wire (W20).** Wire the charger board's CE pad to the XIAO if it is brought out. Then the firmware holds charging off outside 5 to 43 °C (waiting to charge) and folds back above 38 °C by enabling charging 30 s of every 60 s, with its own 8-hour charging limit (accepted, lead 12.1 item 5 (e)). Without it the firmware can only show one red segment, and you unplug (the prototype exception of lead 12.1 item 6; `docs/electronics.md` A8).
- **Cell.** A flat-top 30Q with a 1S protection board rated 5 A or more (lead 9.5). Dummy-cell thermal tests first, to S1 as restated by lead 12.1 (0.3 W heater beside the dummy, still air: ≤ 48 °C after 20 min at Medium, ≤ 55 °C after 60 min at any speed with the step-up applied by hand at 52 °C); live-cell tests abort at 55 °C.
- **The cell step-up on the prototype.** In Rev A and the tethered Rev B the cell sensor is on the live cell in the electronics pod, not in the head, so the firmware's cell step-up reacts to the pod. In S1 the step-up is applied by hand; the test plugs exercise the rule on the bench (`docs/electronics.md` Issue 33).
- **Rev B** runs tethered from the Rev A electronics box until the in-head board arrives (lead 9.7). That board follows the production split: a head board with the battery-rail switch and a deck board with the boost and driver, joined by a flex sized for 2.6 A (RB-04, RB-27). What it drives (12 V for the ESC or the 7530, or 5 V) is still open (`docs/electronics.md` Issue 24).
- About 25 solder joints, all through-hole or wire-to-pad.
- Compile and load firmware 0.4 on the XIAO before the build (Issue 41).
- Follow the lithium SAFETY list in 4.4 from the first power-up.

#### 5.3.4 Controls and firmware behaviour (lead §3, 9.4 to 9.6, 12.1 items 5 and 6; firmware 0.4)

**What the user does.** One push button: the flush floating cap on top of the grip head. Nothing rotates. There is no user-visible Auto mode. How to read this table: one row per state the lid can be in, and what a short press and a 1 s hold do in it.

| Fan state | Short press (released within 1 s) | Hold 1 s |
|---|---|---|
| Off (asleep) | On at **Medium** (at High if a step-up is active, below) | Nothing |
| Running at Low, Medium or High | Next speed: Medium → High → Low → Medium, stepping from the speed the user chose | **Off**. Run-on starts if the lid is hot |
| Run-on or guardian (fan cooling a hot lid) | On at Medium | Nothing: run-on finishes by itself |
| Exhaust-sensor fault (fan at High, red blink) | Nothing: the fan stays at High | **Off** (lead 9.4) |
| Fire stop (latched) | Nothing until the exhaust is below 60 °C; then on at Medium | Nothing |
| Charging or waiting to charge (cable in) | Nothing: the fan is off in hardware while VBUS is present | Nothing |
| No cartridge | Nothing: the fan is locked out in hardware | Nothing |

- The button is debounced (about 30 ms). A short press acts on release. "Off" acts as soon as the hold reaches 1 s; the release that follows is ignored. A press held longer than 1 s from "off" does nothing, so a cap held down (for example by an inverted lid resting on its head) never starts the fan.
- **Safe default on power-up or reset:** the fan starts off and the unit goes to Asleep, unless the fire-stop flag is set (below).
- **Switch-on with a warm cell:** if the cell is still above the cell step-up threshold, the fan starts stepped up (Medium runs as High, three segments) rather than starting at Medium and jumping 10 s later (firmware 0.4).
- **New-cartridge reset (K14 §5).** After the power puck is refitted on a cartridge, the ring makes one white sweep and then one amber segment glows for 10 s. Hold the cap for 5 s inside that window to reset the cartridge counter *(pattern proposed; confirm in U1)*. Outside the window a 5 s hold does nothing, so a resting lid cannot reset it.
- With the user-visible charge used up, a press shows the red low-battery blink and the fan does not start. The protected reserve is kept for run-on and guardian.

**Protective behaviour: automatic and silent.** The user does not switch it and gets no extra signal. Protection sets a minimum speed (a floor); the fan runs at the higher of the user's choice and the floor. The ring always shows the speed actually running. All thresholds are provisional until tests A3, A10 and S1. How to read this table: one row per protective rule: what starts it, what it does, and what ends it.

| Protection | Trigger | Action | Ends |
|---|---|---|---|
| Hot-exhaust step-up (lead 9.4, 11.2) | Exhaust NTC above **85 °C** for 60 s | One step above the user's choice (Low → Medium, Medium → High); High at most; one step for this rule (with the cell step-up as well, Low can run High) | Exhaust below 82 °C (3 K hysteresis), after at least 30 s stepped up: back to the user's choice. No rate-of-rise trigger: without an arming temperature it would fire at every warm-up. A3 logs dT/dt to decide whether one is worth adding |
| **Cell step-up** (lead 12.1 item 5, provisional; firmware 0.4) | Cell NTC above **52 °C** for 10 s | One step above what would otherwise run (Low → Medium, Medium → High, High stays High); adds to the hot-exhaust step-up, High at most; also in run-on; not with the cell sensor faulty; never starts the fan by itself | Cell below 48 °C for 10 s, after at least 60 s stepped up. The threshold is set from the Rev A and Rev B head-temperature logs |
| Run-on | Hold-to-off while the exhaust is at or above 45 °C (or a 30Q cell above 60 °C) | Fan at Low (or the floor, if higher); the running segments breathe slowly (about 4 s) | Exhaust below 45 °C, or after 10 min (15 min if it was above 60 °C at "off"). Kept short: a long run-on desorbs odour from used carbon (K06). The run-on is how the lid handles fan-off heat soak now that the check-skirt is gone (lead 9.2) |
| Guardian | Asleep, cartridge present; exhaust NTC (sampled every 8 s) above 50 °C or rising fast (prototype placeholder: 0.5 K/s for 20 s above 40 °C; the rate is still to be set, Issue 19) | Fan at Low; slow-breathing ring. May draw on the **protected 15 % reserve** (1.6 Wh, about 51 min of Low, `v2_fix.md`) | As run-on |
| Fire stop (lead 9.4, 11.2) | Exhaust above **150 °C** (provisional level), or rising faster than 5 K/s (over 2 s) with the **rate-of-rise trip armed only above 120 °C**. Both are set from the gas-stove tests (A3, A10). An exhaust sensor that goes open or short while it last read above 120 °C also counts as a fire (burnt leads) | Fan stops and latches; all three segments blink red at 2 Hz; optional piezo | Exhaust below 60 °C and a button press, and nothing else. Hardware backstop: the 170 °C thermostat opens the motor supply |
| Exhaust-sensor fault (lead 9.4) | Exhaust NTC open or short (below 120 °C) | Fan goes to **High**, or to the highest speed the battery derating allows; the ring blinks red; the user can still switch off. From asleep, a press starts the fan at High with the red blink; the guardian cannot work without the sensor. With the sensor faulty, the 170 °C thermostat is the only fire protection: stop cooking and fix the sensor | Sensor reads valid again and a button press |
| Cell hot | See "Cell rules" below | | |

**Prototype rule (lead 9.4): no gas cooking with the fire stop enabled until the gas-stove test (A3) has set the thresholds.** In plain words: do not cook on gas with the prototype until A3 is done. The A3 gas run and the gas-hob test A10 are the only exceptions. In them the firmware fire stop only logs (build switch plus the `gasA3` command, until the next reset), the 170 °C thermostat stays in the fan supply as the fire cut, the cell is the dummy, a second person stands at the hob with the fire kit, and they never run on the PC dome (`docs/electronics.md` A11 rule 19).

**The fire-stop latch must survive everything except its own release.** Keep it as a flag in EEPROM. A USB cable plugged in and out, the power puck or cartridge taken off and refitted, a brown-out or an MCU reset all return the unit to Fire stop, not to Asleep. While the flag is set the guardian and run-on never start the fan. Without this rule, unplugging a charger or refitting the puck after a fire would clear the latch, and the guardian would restart the fan on a hot, smoking pan.

**Precedence, highest first:** hardware cut-offs (thermostat, TCO, protection circuit, the battery-rail switch with its VBUS and Hall interlocks); fire stop; cell discharge cut-off at 65 °C; the user's hold-to-off; the derating limit; the exhaust-sensor fault (High); the protection floor (exhaust step-up, cell step-up, run-on, guardian, cell hold at > 60 °C); the user's speed choice. The derating limit sits above the sensor-fault High and above both step-ups, so that a weak cell is never asked for more current than the fuse and the protection allow (firmware 0.3 and 0.4; confirmed by lead 11.2).

Why a fixed limit and not a thermostat loop: the exhaust temperature falls only about 3.5 K per extra L/s (CFD fit, K03 §1.9), so a set-point loop would sit at High through every sear. Speed changes ramp at ≤ 300 rpm/s.

**State machine (summary).** "Running" means the fan runs at the higher of the user's choice and the protection floor. How to read this table: one row per transition: the state, the event, and the state it leads to.

| From | Event | To |
|---|---|---|
| Asleep | Short press | Running, Medium (stepped up if a step-up is active) |
| Asleep | Exhaust above 50 °C or rising fast, cartridge present | Guardian (Low, breathing) |
| Running | Short press | Running, next speed (Medium → High → Low → Medium) |
| Running | Hold 1 s, exhaust at or above 45 °C | Run-on (Low, breathing) |
| Running | Hold 1 s, exhaust below 45 °C | Asleep |
| Run-on or guardian | Short press | Running, Medium |
| Run-on or guardian | Exhaust below 45 °C, or 10 min (15 min if above 60 °C at the start) | Asleep |
| Running, run-on or guardian | Exhaust sensor open or short | Sensor fault (High, red blink); hold 1 s → Asleep |
| Any | Exhaust above 150 °C, or rising faster than 5 K/s above 120 °C, or the sensor lost while it last read above 120 °C | Fire stop (latched; fan off; red 2 Hz) |
| Fire stop | Short press with the exhaust below 60 °C | Running, Medium |
| Any | USB cable in | Charging (fan off in hardware; moving segment), or Waiting to charge if the cell is outside 5 to 43 °C (one white segment breathing; starts by itself) |
| Charging or waiting | Cable out | Asleep, or Fire stop if the fire-stop flag is set |
| Any | Cartridge (or power puck) removed | Fan off in hardware; one amber segment blinks; when refitted: Asleep, or Fire stop if the flag is set |
| Power-up, brown-out or MCU reset | | Asleep with the fan off, or Fire stop if the flag is set |

**Constant flow and "filter due".**
- The speed set-point for each speed comes from the end-of-line clean curve (rpm and power at the reference orifice). The controller infers resistance from rpm and electrical power at constant flow (C3).
- Flow is held at the set-point as the filter loads, up to a Medium speed cap. The cap is set so that Medium still delivers 90 % of its set-point at media ×2 (`v2_fix.md`): for Medium at 4.0 L/s the cap is **5,053 rpm**, reached at about media ×1.49; for the 3.65 L/s prototype start it is 4,808 rpm (about ×1.53); for 3.6 L/s, 4,773 rpm. The firmware value is the lead's decision with the set-point.
- Beyond the cap, flow sags. At media ×2, Medium delivers 3.60 L/s from a 4.0 L/s set-point (3.29 L/s from 3.65 L/s), −10 %: **filter due** is declared (the ring pulses amber at switch-on). Noise at the cap is about 48.3 dBA at 4.0 L/s, just over the 48 dBA limit of R6, and 47.2 dBA at 3.65 L/s (Issue 3).
- A weighted fan-hour counter is the backup. Weights are 0.6 / 1.0 / 1.5 per hour for Low / Medium / High, counted at the speed actually running; the placeholder limit is about 30 cook-equivalents (8.0 weighted hours in firmware 0.4).

**Cell rules (lead 9.5, 12.1 items 5 and 6).** How to read this table: one row per cell temperature band and what the firmware or hardware does there.

| Cell temperature | Action |
|---|---|
| Outside 5 to 43 °C, on the charger | **Waiting to charge:** charging held off through the charger's enable, one white segment breathing slowly, no red; charging starts by itself inside 7 to 41 °C (lead 12.1 item 6). The charger's NTC window backs it up in hardware |
| Above 38 °C, charging | Charge current folded back from 1.0 A to 0.5 A; back to 1.0 A below 36 °C (lead 12.1 item 5) |
| Above 52 °C (back below 48 °C) | Fan one speed faster (cell step-up, provisional, lead 12.1 item 5) |
| 55 °C | Warning; live-cell tests abort here (lead 9.5) |
| > 60 °C (30Q) | Fan held at ≥ Low; the fan is the cell's cooling (K11 auditor) |
| 65 °C | Discharge cut-off: fan stops (lead 9.5) |
| 72 to 77 °C | Hardware TCO opens |

**Derating on loaded cell voltage.** How to read this table: the most power the fan may draw at each cell voltage.

| Loaded cell voltage | Maximum fan power |
|---|---|
| > 3.5 V | 8 W |
| 3.3 to 3.5 V | 5 W |
| 3.1 to 3.3 V | 3.5 W |
| < 3.1 V | Protective running only (run-on, guardian) |

If derating caps the power below what the running speed needs, the controller drops to the highest speed it can hold, and the ring shows that speed. High needs 6.6 W clean and 8.6 W at "filter due" (`v2_fix.md`): at "filter due" the 8 W limit already holds it a little below 6 L/s, and below 3.5 V (5 W cap) High drops to Medium. The derating caps also apply on top of both step-ups.

**Light ring (lead §3, 9.6, 12.1 item 6; K14 §4.3).** State is carried by segment count and motion first, colour second. There are no icons: the ring carries every state. Blinks are at 2 Hz or slower; transitions fade over 300 to 600 ms. Two breathing patterns exist and never appear together: run-on breathes the running segments over about 4 s with the fan on; waiting to charge breathes one segment over about 8 s with a cable in, when the fan can never run. Patterns marked *proposed* are to be confirmed in U1. How to read this table: one row per state and what the three segments show.

| State | Ring (three segments) |
|---|---|
| Off / asleep | Dark |
| Low / Medium / High | 1 / 2 / 3 segments, steady white |
| Protective step-up (exhaust or cell) | Shows the speed actually running (for example 3 segments when stepped up to High); no other signal |
| Run-on, guardian | The running speed's segments (normally one, Low; two if a step-up is active), slow breathing (about 4 s period) |
| Filter due | Three amber pulses of the ring at switch-on, then the speed in white |
| Low battery (from about 15 % charge, K14; threshold set in firmware) | The lit segments blink red briefly every few seconds; the count still shows the speed *(proposed)* |
| Exhaust-sensor fault | Three segments (High) with a red blink at 1 Hz; the fan runs *(proposed)* |
| Fire stop or other fault | All three segments blink red at 2 Hz; fan stopped |
| Charging (cable in) | One white segment moving round the ring (also at the folded-back rate); dark when the charge is complete *(proposed; the prototype shows the full ring for 10 s first)* |
| **Waiting to charge** (cable in, cell outside 5 to 43 °C) | One white segment breathing slowly (about 8 s), never red; it becomes the moving segment by itself when charging starts (lead 12.1 item 6) |
| Cartridge detected after the power puck is refitted | One white sweep, then one amber segment for the 10 s reset window *(proposed)* |
| No cartridge | One amber segment blinks *(proposed)* |

D1's "Auto plus Max" scheme, tilt-boost, the auto-start on "placed" and the inverted-lid button lock-out all needed the accelerometer. They are deleted. Nothing in the baseline behaviour depends on an accelerometer.

---

## 6. Budgets

This section adds up pressure (6.1), noise (6.2), heat and moisture (6.3), energy (6.4) and mass (6.5). The numbers come from the 1-D model re-run on the CAD V4 path (`analysis/model/results/v2_fix.md`, `v2_fix.json`; landed while D4 was being written), which breathes the warm make-up air of the exterior study and is calibrated against the interior fix CFD: with one calibration factor it reproduces the CFD's loss from the room to the top of the carbon within 1.7 % on every fix case but one. Beside them stand the fix-study CFD values. Still to come: the coupled final CFD report (`analysis/cfd/fix/fix_final.md`) for the temperatures inside the lid other than the exhaust (taken meanwhile from the case metrics of the coupled runs at Low and Medium), and a D4 cartridge-life estimate (the D3 values stay, marked as pending). All values *(est.)*: nothing is measured.

### 6.1 Pressure and flow

**In plain words.** The fan has to pull the air through everything on its way: the fresh-air inlet, the air-wash nozzle, the dome, the basket, the filters and the outlet seam. Each part costs a little pressure (measured in pascals, Pa); the fan must make at least the sum, at the hot flow. The suction this creates under the dome is what keeps smoke from leaking out at the rim.

**The D4 air path, element by element.** How to read this table: one row per part of the path, in the order the air meets it. The three middle columns are the pressure each part costs, in Pa, in the design state of the 1-D model (clean cartridge, 230 °C pan, 0.3 g/s of steam, make-up air 41.0 / 36.7 / 32.5 °C at Low / Medium / High; `v2_fix.md`). The fourth column is the fix-study CFD at Medium for comparison: it breathed 25 °C make-up air, so its gas is cooler and lighter-loaded; where the CFD lumps several parts into one value, the value stands against the first of them.

| # | Element (as built, CAD V4) | Low 3.0 L/s | Medium 4.0 L/s | High 6.0 L/s | [CFD fix], Medium, 25 °C make-up air | Basis of the model value |
|---|---|---|---|---|---|---|
| 1 | Fresh-air inlet: the shadow gap at the drum foot (18.93 cm²) | 0.71 | 1.21 | 2.55 | 4.6: the CFD's lumped entry loss (rows 1 to 3 and the nut posts) | K 0.5 sharp entry |
| 2 | Under the drum skirt and the under-deck channel (17.90 and 17.15 cm²) | 0.57 | 0.94 | 1.91 | (in row 1) | Skirt K 0.3 (estimate, range 0.15 to 1.0); radial friction |
| 3 | Turn down into the hub annulus (R3) and the annulus (13.17 cm² net of 6 ribs) | 1.71 | 2.81 | 5.86 | (in row 1) | Turn K 0.5 + annulus friction × the calibration factor 1.33 |
| 4 | Air-wash slot: turn under the sleeve, the six nut posts, friction to r 74 | 2.28 | 3.74 | 7.61 | 18.2: the rest the CFD resolves (annulus friction, slot and nozzle) | Turn K 0.7, posts K 0.3, slot friction × 1.33 |
| 5 | Air-wash nozzle: 2.0 mm at r 76, 9.25 cm² net of 12 ribs (the jet's speed is not recovered) | 8.82 | 15.01 | 31.57 | (in row 4) | Contraction, ribs and exit, K 1.1 in all, × 1.33 |
| – | **Room to the dome: the dome suction (mean)** | **14.1** | **23.7** | **49.5** | **22.8** (Low 13.2) | Least suction on the glass and rim about 7.3 / 12.6 / 26.3 Pa (53 % of the mean, CFD ratio). Lead 12.3 item 5: the nozzle costs about 11 Pa of dome suction |
| 6 | Dome: from the nozzle down the glass and in over the pan to the cone | about 0 | about 0 | about 0 | about 0 (dome pressures 21.0 to 25.4 Pa below the room) | The jet's energy is counted in row 5 |
| 7 | Perforated cone: 717 holes, 12.67 cm² open in 0.35 mm sheet | 4.86 | 8.04 | 16.71 | 13.0 for rows 7 and 8 together (the cone as a uniform 40 % open layer) | Idelchik thick-edged plate at the holed band's open fraction (0.50) |
| 8 | Flame-trap sleeve: 2 × 40-mesh over the holed band (25.1 cm²; mesh face 28.7 cm²) | 5.85 | 8.81 | 18.48 | (in row 7) | Idelchik screen, low-Re form. Over the whole sleeve the pair would cost 1.8 Pa less at Medium |
| 9 | Dirty plenum: 11.6 mm over the dish, 4.65 to 5.65 mm over the flange | 0.24 | 0.37 | 0.74 | about 0 | K 0.5 at the flange-ring entry + radial friction |
| 10 | Pleat pack: media + pleat channels (0.102 m² net in the model, Issue 48) | 42.3 | 52.7 | 73.1 | 43.8 | F9/E10-low glass, 46 Pa at 5.3 cm/s and 23 °C (representative data); channel factor 1.08 |
| 11 | Clean plenum and the turn into the chimney through the flared mouth (15.0 cm²) | 3.65 | 5.98 | 12.32 | 7.4 (modelled with a 13.5 cm² entry) | K 1.73 fitted to the fix CFD + wedge friction |
| – | **Room to the foot of the chimney (below the carbon)** | 71.0 | 99.6 | 170.8 | **85.1** (Low 64.0, narrow cone) | Lead 12.3 item 5: this is not the fan inlet |
| 12 | Carbon honeycomb Ø66 × 22, 200 cpsi | 11.28 | 14.60 | 21.80 | 12.9 | Laminar channels, fRe 28.45 + K 1.0 |
| – | **Room to the top of the carbon** | 82.3 | 114.2 | 192.6 | **97.9** (Low 73.5, narrow cone) | On the CFD's own geometry and 25 °C state the model gives 97.0 Pa against the CFD's 97.0 |
| 13 | Gap above the carbon (1.25 mm) and the inlet guard (63 % open, 27.0 cm²) | 0.74 | 1.23 | 2.56 | not in the CFD | Idelchik plate |
| 14 | Fan inlet: bellmouth (R5) and the eye, 13.19 cm² net of the motor's hub cup | 0.67 | 1.10 | 2.29 | not in the CFD | K 0.15 on the eye |
| 15 | Collector (felt-lined vaneless gap, wheel tip r 40 to the struts at r 57.5) and the clean-air seam (30° up, 6.5 mm passage, 13.48 cm² net of 4 struts) | 5.45 | 8.87 | 18.14 | not in the CFD | K 1.2 on the seam + laminar friction in the passage (assumed) |
| – | **Fan static pressure, clean** | **89.2** | **125.4** | **215.6** | | The wheel must make this at the hot flow: 4.03 / 5.10 / 7.21 L/s |

Room to the foot of the chimney and to the top of the carbon are sums of the model's rows. The model's dome suction is about 1 Pa above the CFD's, because the warmer make-up air is lighter and the CFD lumps its entry loss; its pack is 9 Pa above the CFD's comparison run, because the real gas is about 13 K warmer (72 against 59 °C at Medium) and the model's net media area is smaller (Issue 48).

**What the fan must deliver.** How to read this table: the total pressure of the whole path at each speed, in Pa: clean and at "filter due" (media resistance ×2) on hot gas over a 230 °C pan, and on the cold bench (25 °C, no heat) for the Gate 0 and Rev A rigs (`v2_fix.md`, `v2_fix.json`).

| Total for the whole path (Pa) | Low 3.0 L/s | Medium 3.6 L/s | Medium 3.65 L/s | Medium 4.0 L/s | High 6.0 L/s |
|---|---|---|---|---|---|
| Clean, hot | 89 | 110 | 112 | 125 | 216 |
| "Filter due" (media ×2), flow held, hot | 128 | | | 174 | 283 |
| Cold bench (25 °C, no heat) | 63 | | | 95 | 177 |
| D3 budget, clean, hot (for comparison) | 81 | | 101 | 113 | 189 |

**What D4 changes against the D3 budget, at Medium 4.0 L/s** (`v2_fix.md`):
- **Make-up path (= dome suction): +10.9 Pa** (23.7 against 12.9 Pa): the 2.0 mm air-wash nozzle instead of D3's 3.7 mm slot exit, as lead 10.2 item 4 expected.
- **Into the cartridge: −1.4 Pa** (17.2 against 18.6 Pa): the perforated cone and its mesh instead of D3's band; no gap down the side of the filter and no U-turn.
- **Pleat media and channels: −1.9 Pa** (52.7 against 54.6 Pa): the larger field and slightly cooler gas.
- **Clean plenum and chimney mouth: +0.6 Pa**; carbon unchanged (14.6 Pa).
- **Guard and fan eye: +0.7 Pa**: the eye net of the hub cup (13.19 against 21.2 cm²).
- **Collector and outlet: +3.8 Pa**: the 30° seam (13.48 cm² net) instead of D3's 17.4 cm² outlet.
- **Total: +12.6 Pa**, 125 against 113 Pa (filter due: 174 against 163 Pa).

**Against requirement R2.** R2 asks ≤ 99 Pa at 4.0 L/s, the pressure at which the D3 noise estimate reached 45 dBA. The D4 path needs 125 Pa (110 Pa at 3.6 L/s): **R2 is missed**. Lead 12.3 item 5 restates R2 once the model has landed; that ruling is still to come (Issue 3).

**Levers.** The first is the Medium set-point, tunable between 3.6 and 4.0 L/s (lead 9.3); if 45 dBA and the exhaust limit cannot both be met, the exhaust limit wins (lead 11.5). Model sensitivities at Medium (one change at a time, `v2_fix.md`): sharp corners on the entry path instead of the R3 rounds +3.8 Pa; the net media at the low end of its range (0.093 m²) +5.4 Pa, at the high end (0.107 m²) −2.1 Pa; a 1.5 mm nozzle +9.9 Pa (so a narrower nozzle is not a lever; section 10); breathing 25 °C air −4.3 Pa. A 2 mm lower flange would save only 1 to 2 Pa and cost 2 mm of food room (fix study: not worth it).

**Rim seepage.** The seated rim leaks inward; the model takes 0.24 L/s of the 4.0 L/s at Medium through the rim seal (estimate) and the rest, 3.76 L/s, through the shadow gap; the CFD assumed 0.1 L/s.

**Corners.**
- High at "filter due" with the flow held needs 283 Pa and 8.6 W, above the 8 W derating limit, so it runs a little below 6 L/s (5.3.4).
- High on gas with the filter due (LOW confidence, not validated) would need about 305 Pa and 9.8 W.
- The 7.5 L/s design-basis point is retired (C2, lead note 4).

### 6.2 Noise

These are bare-fan estimates at 1 m, free field, with **no installation credit**, from the 1-D model (`v2_fix.md`): the K04 duty law LpA = 1 + 10 lg Q + 20 lg Δp, minus 3 dB for a backward-curved wheel, cross-checked by the fan law from the K04 target rating. **Uncertainty about ±4 dB** (lead 9.3): the band in brackets. Measure early (A5).

How to read this table: one row per duty; the central estimate and its band in dBA at 1 m, the requirement, and the D3 estimate for comparison.

| Case | D4 estimate, central (band) (dBA) | Requirement (dBA) | D3 estimate (dBA) |
|---|---|---|---|
| Low 3.0 | 43.1 (38.5 to 47.6) | ≤ 41 (goal) | 42.2 |
| Medium at 3.6 L/s | 45.4 (41.4 to 49.5) | **≤ 45** (lead §5, 9.3; to be measured) | |
| Medium at 3.65 L/s (the prototype start) | 45.6 (41.6 to 49.7) | ≤ 45 | 44.9 |
| **Medium 4.0** | **46.9 (42.7 to 51.1)** | **≤ 45** | 46.1 |
| High 6.0 | 53.0 (47.5 to 58.4) | ≤ 52 (goal) | 52.2 |
| Medium 3.6 at its 4,773 rpm cap, "filter due" | 47.0 | ≤ 48 (R6) | |
| Medium 3.65 at its 4,808 rpm cap, "filter due" | 47.2 | ≤ 48 (R6) | 46.8 (at a 4,690 rpm cap) |
| Medium 4.0 at its 5,053 rpm cap, "filter due" | 48.3 | ≤ 48 (R6) | 48.0 (at a 4,930 rpm cap) |
| Low / Medium 4.0 / High, "filter due", flow held | 46.2 / 49.6 / 55.0 | (info) | |
| Medium 4.0, 260 °C pan | 47.5 | (info) | 46.5 |
| Medium 4.0, gas (LOW confidence) | 48.2 | (info) | 47.4 |
| Medium 4.0, fully sealed rim | 47.1 | (info) | |

**Read this plainly.** On the central estimate Medium does not reach 45 dBA anywhere in its 3.6 to 4.0 L/s tuning range. It reaches 45.0 dBA only at 3.49 L/s, where the exhaust would be 75.6 °C, over the 75 °C limit of R11 (reached at 3.56 L/s). Under lead 11.5 the exhaust limit wins, so the noise estimate is stated as it is: about 45.4 dBA at 3.6 L/s. A measured 45 dBA is possible inside the ±4 dB band; only test A5 can settle it. Low and High miss their goals by 2.1 and 1.0 dB on the central estimate, inside the uncertainty (Issue 14). At its "filter due" speed cap Medium at 4.0 L/s reaches 48.3 dBA, just over R6's 48 dBA; at 3.6 L/s it stays at 47.0 dBA (Issue 3).

**A warm battery can make the lid louder.** The cell step-up (5.3.4) runs the fan one speed faster while the cell is above 52 °C. In still air a long Low cook is expected to step up to Medium (R13), so it will sound like Medium for that time *(est.)*.

Possible upside, not counted:
- the inlet side is enclosed by the dome and the filters;
- the discharge passes a felt-lined vaneless collector (17.5 mm) and a 6.5 mm seam with no line of sight to the wheel for views more than about 20° above horizontal [CAD V4];
- isolation is by grommets.

K04 puts these at 3 to 6 dB. A hard-surfaced kitchen reads 2 to 4 dB higher at 1 m (K04 §10.4; over a worktop add about 3 dB, `v2_fix.md`). Every published claim must state the condition. Test A5 decides.

**Tonal and structural measures.**
- Uneven 11-blade wheel; four thin struts (1.2 mm), unevenly spaced at 23 / 107 / 197 / 289°, leaning 30° with the swirl and recessed 2 mm [CAD V4]. Their lowest interaction mode with the blades is |m| = 1 (5.1; Issue 46).
- Vaneless gap 0.22 D (17.5 mm) from the wheel tip to the struts [CAD V4]; sine/FOC drive above 25 kHz.
- Grommet-isolated motor; silicone puck/hub and rim interfaces keep the glass from acting as a soundboard.
- Firmware set-points parked away from the dome resonances measured in the tap test (K04 §12).

### 6.3 Thermal and moisture

**In plain words.** Everything inside the lid is heated by the pan. How hot it gets depends on how warm the air is that the lid breathes in, and that air is warmer than the room.

**Design basis (lead 12.1 item 3).** Every temperature in this document rests on the make-up air temperature, that is the temperature of the fresh air entering the inlet gap as the exterior study found it, not room temperature: **about 36.7 °C at Medium, 41.0 °C at Low and 32.5 °C at High in a 25 °C room** [CFD fix, exterior]. The air is warm because the pan's outer wall (180 °C) heats a layer of air that wraps round the rim, climbs the glass and is drawn into the inlet; none of it is exhaust (0.0 % returns with the 30° seam). Three sets of numbers exist today:
- the **1-D model** (`v2_fix.md`) on this basis, with the heat that the air picks up taken from the coupled fix-CFD runs with the warm make-up air (153 W at Medium, 127 W at Low): the exhaust temperatures below;
- the **coupled fix-CFD runs** (warm make-up air, the chosen basket, Low and Medium; case metrics `analysis/cfd/fix/cases/fix_cpl_Q3` and `fix_cpl_Q4`, quoted in `v2_fix.md` and `v2_fix.json`): the dome dew point, the glass margin and the temperatures of the glass, dome air, cartridge inlet and basket below. Their report (`analysis/cfd/fix/fix_final.md`) is not written yet, and High, the 10 in pan and the 260 °C pan have no coupled result yet;
- the **fix-study comparison runs**, which breathed 25 °C air: comparison values only, about 4 to 12 K under the coupled values (least at the hottest point of the glass).

How to read this table: one row per temperature or humidity inside the lid, over a 230 °C pan with 0.3 g/s of steam on an electric or induction hob, at each speed. The basis column says where each row comes from. Where a row gives the coupled fix-CFD value, the value in brackets is the 25 °C comparison run (Low on the narrow cone). Temperatures in °C.

| Quantity | Low 3.0 L/s | Medium 4.0 L/s | High 6.0 L/s | Basis |
|---|---|---|---|---|
| Make-up air at the inlet gap (the design basis) | 41.0 | 36.7 | 32.5 | [CFD fix, exterior]; 25 °C room; lead 12.1 item 3 |
| **Exhaust = cartridge outlet and fan inlet, central (band)** | **79.7 (76.6 to 82.8)** | **71.9 (68.7 to 74.8)** | **62.5 (59.6 to 66.4)** | 1-D model; band from dry gas to +10 % heat. Limit 75 °C at Medium (R11); the 85 °C step-up threshold |
| Exhaust at Medium 3.6 / 3.65 L/s | | 74.7 / 74.3 | | 1-D model; the 75 °C limit is reached at 3.56 L/s |
| Exhaust, dry gas, coupled fix CFD | 76.0 | 68.3 | not run | Coupled runs as quoted in `v2_fix.md` (the model's dry value: 76.6 / 68.7) |
| Exhaust, comparison run | 65.4 | 59.4 | not run | [CFD fix] |
| Cartridge inlet (pack underside), mean / hottest | 75.1 / 86.9 (64.9 / 78.5) | 67.6 / 77.2 (58.7 / 68.9) | not run | [CFD fix, coupled], case metrics; the study had estimated 67 to 70 °C mean at Medium. In brackets the comparison run [CFD fix] |
| Dome air, mean | 95.3 (84.8) | 87.1 (79.4) | not run | As above |
| Glass, inner mean / hottest; outer hottest | 65.0 / 91.6; 89.3 (55.1 / 87.1; 84.9) | 59.5 / 86.6; 84.4 (51.8 / 82.5; 80.5) | not run | As above |
| Flange underside, mean | 76.4 (64.6) | 69.2 (60.1) | not run | As above |
| Drip dish underside, mean / hottest | 102.8 / 109.8 (94.3 / 101.1) | 91.8 / 99.7 (84.4 / 92.5) | not run | As above |
| Basket drum outer wall, mean | 65.3 (52.9) | 59.3 (49.4) | not run | As above |
| Silicone rim, hottest | 153.8 (153.8) | 153.8 (153.7) | not run | As above; the rim land sits on the 180 °C pan rim in the model |
| Air round the grip head (still air) | 53.6 | 46.9 | 40.5 | [CFD fix, exterior], with assumed exhausts of 75 / 70 / 63 °C |
| **Dome dew point, dome mean** | **63.0** | **57.9** | not run | Coupled fix CFD as quoted in `v2_fix.md` and `v2_fix.json` (comparison runs: 60.9 on the narrow cone at Low; 57.8, and 58.3 on the finer mesh, at Medium). Target ≤ 60 °C at Medium, hard limit ≤ 65 °C at any speed (lead 12.3 item 1) |
| Condensation margin on the glass (K) | 22.2 (coupled; comparison run 11.3) | 19.5 (coupled; comparison run 11.2) | not run | ≥ 5 K required. The warm make-up air warms the glass more than the dome air |
| Effective dome flushing (L/s) / effective replacement time (s) | 1.31 (coupled) | 1.80 (coupled) / 2.7 | not run | Coupled runs (`v2_fix.json`); reported beside the dew point, not a pass/fail number (lead 12.3 item 1); about 1.70 L/s on the finer mesh at Medium |
| Exhaust dew point; relative humidity in the exhaust | 52; 29 % | 47; 32 % | 41; 35 % | 1-D model, the exhaust well mixed: nothing condenses in the cartridge or the fan |
| Heat picked up by the air (W) | 127 | 153 | 195 | 1-D model from the coupled runs (High extrapolated); the D3 basis gave 214 W at 4 L/s |

**Humidity: what counts (lead 12.3 item 1).** What matters is how humid the dome air gets, not the flushing flow as such. With 0.3 g/s of water leaving the food, a dome dew point of 60 °C corresponds to an effective flushing of about 1.67 L/s and 65 °C to about 1.25 L/s. The target is a dome-mean dew point of **60 °C or lower at Medium**; the hard limit is **65 °C at any speed**; the glass keeps a condensation margin of 5 K or more. Status in simulation: Medium 57.9 °C in the coupled run (57.8 °C in the comparison run, 58.3 °C on the finer mesh): target met, with little to spare. Low 63.0 °C in the coupled run (60.9 °C in the comparison run): inside the hard limit and above the target; accepted, because Low is the speed for gentle cooking, which releases less water than the 0.3 g/s assumed; the margin to the hard limit at Low is now 2 K (Issue 49). At Medium 3.6 L/s the model interpolates a 59.9 °C dome dew point: the target holds across the tuning range, only just at its bottom. The original 2 L/s flushing figure is not met and is withdrawn. A plain closed lid reaches a dew point of 86 to 97 °C (1-D model): its steam condenses on the lid and drips back, so food steams instead of searing.

**Fogging.** With the glass 19.5 to 22 K above the dew point of the air next to it in steady state in the coupled runs (11 K in the comparison runs) [CFD fix], the glass stays clear once warm; a cold start fogs briefly (A4 times it). The air-wash keeps the glass clean as well as warm: the fume level at the glass is about 2 % of the exhaust level at Medium [CFD fix].

**Exhaust against the limits.** At Medium 4.0 L/s the exhaust is 71.9 °C (band up to 74.8 °C), under the 75 °C limit of R11; at the bottom of the tuning range (3.6 L/s) it is 74.7 °C, at the limit. At Low it is 79.7 °C, 5 K under the 85 °C step-up threshold. On a 260 °C searing pan the model gives 80.4 °C at Medium and 89.4 °C at Low, where the hot-exhaust step-up (85 °C) moves the fan to Medium.

**SAFETY: hot glass, rim and basket.**
- The glass can reach about 100 °C over a searing pan [pending D4 model]; over a 230 °C pan the coupled fix CFD gives 87 °C at its hottest inside and 84 °C outside at Medium, and 92 / 89 °C at Low; the coupled 260 °C run has no result yet. The rim and its stainless trim band sit on the pan rim and can approach the 230 °C rim limit on a hot pan or on gas. Lift the lid by the grip head only, and say so in the manual.
- The basket's flange and drip dish run at about 69 and 92 °C mean at Medium in the coupled run (dish up to 100 °C; at Low 76 and 103 °C, up to 110 °C), and 150 to 215 °C in fan-off abuse (K09). Touch them only when cool (8).

**Gas: not validated (lead 12.1 item 4; R32).** The interior and exterior studies covered induction, ceramic and electric hobs only. On gas the same mechanism that warms the make-up air (hot air from the pan wall climbing the glass to the inlet) will carry flame gases up the dome to the inlet more strongly; it was not modelled. Until the Rev A gas-hob test (A10) has run, every document and any listing says "simulated for induction, ceramic and electric hobs only".
- The 1-D model's gas case, with an assumed 45 °C make-up air and heat ×1.3 (LOW confidence, not validated), gives an exhaust of about 91 °C at Medium 4.0 L/s and 83 °C at High with the filter due. On it the hot-exhaust step-up (85 °C) runs High on gas, below the 120 °C rating of the hot-side parts and below the 120 °C at which the rate-of-rise fire trip arms. K03 gives 45 to 145 °C at the inlet depending on the burner (LOW).
- A10 pass numbers (lead 12.3 item 4): air at the cartridge inlet 120 °C or lower; the dummy cell inside the S1 limits; a fire-trip level at least 25 K above the highest exhaust temperature measured. The inlet-gap temperature is recorded, and if it exceeds 60 °C the result goes to the lead before anything is said about gas.
- Prototype rule: no gas cooking with the fire stop enabled until A3 has set the thresholds (lead 9.4). The rating requires the flame within the pan base.

**Heat soak, fan off (K09 model, isolated mount; D1 geometry).**
- Lid left on a 260 °C cast-iron pan with the burner off: deck about 61 °C, cartridge about 85 °C, cell about 37 °C.
- Burner on for 60 min, fan off: cartridge 120 to 130 °C (cap and potting rated 120 °C continuous, 150 °C survival; potting compound ≥ 140 °C), deck about 83 °C (up to about 108 °C in K09's worst case), cell 43 to 46 °C on electric and about 59 °C in gas-like surroundings.
- After "off" on a hot lid the run-on keeps the fan at Low, which handles the soak (lead 9.2). The worst case is condensing steam with no fan at all (flat cell, fire stop), which test S2 covers.
- The hot-lid wake can start the fan while the deck board is still at 100 to 110 °C after such a soak: hence the 125 °C rating of every deck-board part (lead 12.1 item 5 (c); Issue 40). The basket reaches 150 to 215 °C in abuse, which is fine for stainless steel.

### 6.4 Energy and runtime

All values *(est.)*, from the 1-D model (`v2_fix.md`) unless stated. The spec's window: 85 % of the cell usable, of which 15 % is a protected reserve, so 70 % is user-visible; the model also quotes an 80 % window, given in brackets. How to read this table: one row per energy item.

| Item | Value |
|---|---|
| Cell | 10.8 Wh nominal; 85 % usable = 9.2 Wh; 15 % protected reserve = 1.6 Wh; **user-visible 7.6 Wh** |
| Typical cook (10 min Medium + 2 min High + 5 min run-on at Low) | 0.95 Wh from the cell with Medium at 4.0 L/s → **8.0 cooks per charge** (9.1 on the 80 % window), 6.4 with an end-of-life cell. With Medium at 3.6 L/s: 8.9 cooks (7.1 end of life) |
| Hard cook (filter loaded to media ×1.6; 8 min Medium + 4 min High + 5 min Low) | 1.09 Wh → 6.9 cooks; 1.17 Wh → 6.5 at 4.0 L/s [pending D4 model] (D3 values: the model re-run does not report this case) |
| Continuous | Medium 2.34 h at 4.0 L/s (2.68 h on 80 %), 2.86 h at 3.6 L/s (3.26 h): R16 asks 3 h. Low 3.94 h (4.51 h); High 1.00 h (1.14 h) |
| Fifteen-minute cooks per charge (80 % window) | Low 18, Medium 10.7, High 4.6 |
| Reserve | About 51 min of Low for guardian and run-on (1.6 Wh at the model's 1.91 W from the cell) |
| Cell current | 0.53 A at Low, 0.89 A at Medium 4.0 (0.75 A at 3.65), 2.07 A at High. High at "filter due" would need 8.6 W and 2.7 A; the 8 W derating limit caps the worst case at about 2.6 A (8 W at 3.5 V): this design limit, not the estimate, sizes the protection, fuse, connector, battery-rail switch and flex |
| Charge (from `docs/electronics.md` B7) | 1.0 A to 4.10 V, folded back to 0.5 A above 38 °C: about 3.3 to 3.6 h from a cool lid in a 25 °C room; 3.4 to 4.0 h straight after cooking; up to about 6 h in a 30 °C kitchen (est.). 3.5 h is the requirement from a cool lid; the longer times are accepted by the lead (12.1 item 5 (d); R17, Issue 44). The charger releases about 1.2 W in the head at 1.0 A and 0.6 W at 0.5 A |

- Against R16: about 8.0 typical cooks on a new cell, right at the 8-cook requirement (the model's 7.95 rounds to it); 6.4 with an end-of-life cell (≥ 6: met); continuous Medium 2.34 h at 4.0 L/s and 2.86 h at 3.6 L/s on the spec's window: missed (Issue 3).
- A long Low cook in still air may spend part of its time at Medium through the cell step-up (R13), so budget long Low sessions at up to the Medium figures (`docs/electronics.md` B7).
- `docs/electronics.md` B7 still works on the D3 power budget: its head-heat and cell-temperature estimates should be re-run with these cell currents (0.89 A at Medium against 0.81 A in D3).

### 6.5 Mass

How to read this table: the mass budget of 4.2 in one view, against the target and the hard limit (lead 10.6, 12.2 item 8), in grams.

| Case | Mass (g) | Against the 1,100 g target / 1,120 g limit |
|---|---|---|
| Complete lid, CAD V4 as built (3.0 mm glass, steel trim band) | 1,079 | 21 g under the target |
| As built with the deck board (3 to 5 g) and gaskets at 1.5 to 2 mm (+2 to 6 g) *(est.)* | about 1,090 | 10 g under the target |
| All-silicone rim | 1,069 | 31 g under the target |
| 3.2 mm glass with the trim band, if it is the glass maker's stock (lead 12.3 item 7) | about 1,115 | Over the target, 5 g inside the limit |
| Moulded PPSU dome, the light version (D3 estimate, not re-run) | about 760 | Later option (lead D1, 8.6) |

CAD V4 keeps its 1,079 g while the deck board is added as a body: it is reported outside the mass total (lead 12.3 item 16).

---

## 7. Interfaces

This section says how the parts meet: what holds them, what seals them and what happens if a seal leaks. The removal checks are CAD V4 (`cad/out_v4/checks.txt`).

### 7.1 Glass hole and the hub, nut and glass stack

- **Glass hole.** Ø92 ± 0.5 mm, ground and polished, arrised 0.5 to 1 mm both sides, cut before tempering. Polariscope and fragmentation acceptance include a 50 × 50 mm square at the hole. Two factories confirm the hole in writing (lead D2). The 20 mm graphite frit band round the hole (r 46 to 66) hides the hub, the gaskets and the nut's lip.
- **The stack, from the top** [CAD V4]: the PPS-GF40 hub's flange (out to r 54, top at z +3.7) presses gasket G1 onto the glass; the glass (3.0 mm, sloping 15.5 to 19° at the clamp); gasket G2 under it; the PPS-GF40 clamp nut, threaded onto the hub's outer sleeve from below. The sleeve (r 42 to 44.75) passes through the hole with 1.25 mm of radial clearance, centred by the gaskets' inner lips: no metal and no rigid plastic touches the glass edge (K10 §B3). The nut's lip meets the glass at r 65.7; its six Ø3 posts at r 58 land on the cartridge cap and set the depth of the air-wash slot.
- **Gaskets G1 and G2.** LSR, platinum-cure, 50A, conical to the glass slope, compressed about 25 %. They are specified **1.5 to 2 mm thick** to take the glass waviness (lead 9.8); CAD V4 still draws 1.2 mm (tracked, lead 12.3 item 16; +2 to 6 g at 1.5 to 2 mm).
- **Thread and lock.** A 4-start thread (modelled in CAD as annular ridges; nut bore 44.80 mm on a 44.75 mm sleeve), 90° to a hard stop with a snap detent. **Slip torque:** the hub must not turn on the glass under 3 N·m or more, and a locking tab on the nut stops it backing off (lead 9.8). The tab is not drawn in CAD V4 (tracked, lead 12.3 item 16). Tested in S4.
- **Thermal break.** PPS-GF40 conducts about 0.3 W/m·K, about 50 times less than stainless steel, so the power puck sits on a thermal-break mount. K09 §16 shows 14 K less on the fan deck in a soak with an isolated mount.
- **Permanent assembly.** The dome assembly (glass, rim with its trim band, hub, nut, gaskets) is assembled in the factory and is dishwasher-washed as one unit.

### 7.2 Power puck to hub: bayonet (turn 30° and lift) and seal G3

- **What the user does.** Push the grip head down slightly, turn the power puck 30° and lift it off. To refit it, set it on dot to dot, push and turn 30° until it clicks.
- **The bayonet** [CAD V4]. Three hooks (black PPS) on the lower drum engage three lugs on the hub flange: each 20° wide, r 47.5 to 55.5, z +3.0 to +4.2, at 90 / 205 / 330° (115 / 120 / 125° spacing, so the puck fits one way only). The hooks clear the hub by 0.25 mm. CAD checks both ways: after the 30° turn the puck lifts 30 mm with no interference; without the turn the hooks catch the lugs.
  - When the lid hangs from the grip head, its weight (10.6 N at 1,079 g) pulls the lugs into notches, so the bayonet cannot rotate under load (K14, K11). Detent clicks at both ends; release torque 0.5 to 1.0 N·m. The notches and detents are tool details, not drawn in CAD V4.
  - Alignment: a frit dot on the glass at the hole matches a dot on the drum skirt.
- **Design load.** 200 N axial and 3 N·m bending (K14). The shear capacity of three PPS lugs is more than 2,000 N (K11).
- **Seal G3.** An LSR lip on the deck (r 36.0 to 37.4) sits on the hub's well rim (z +3.7). It separates the fresh air in the under-deck channel from the clean air going into the fan. A leak lets a little fresh air straight into the fan, so the dome gets less (harmless).
- **One flat interface.** The same hub takes the 7530 mule deck (Rev A), the taller 7530 swap-in cap (Rev B fallback), the production power puck and a later "simmer cap" plug (an optional accessory that turns the dome into a plain lid, K09 §16.4 item 9).

### 7.3 Cartridge and basket: bayonet (turn 20° and drop), hook and ledge seal

- **What the user does.** With the lid upside down, push the basket and turn it about 20°: the basket and the cartridge come out together (with the lid upright they drop out). To refit: hook the basket onto the cartridge cap, push the pair up into the dome until the chimney enters the hub's well, then turn about 20° until it clicks.
- **The cartridge bayonet** [CAD V4]. Three ears on the chimney base (8° wide, out to r 36) run up the vertical legs of three L-slots cut 1 mm into the well bore (r 35.2 to 36.2) and turn 20° into the horizontal legs (z −9.6 to −8.0); locked, the ears sit at 45 / 165 / 285°. CAD checks both ways: after the 20° turn the cartridge and basket pull down 60 mm with no interference; without the turn the ears catch. The cap's top face rests on the nut's six posts at r 58, which set the slot depth; the spec asks for a 1.5 mm ramp and a detent in each slot so the bayonet pulls the cap firmly onto the posts and clicks (tool details, not drawn in CAD V4).
- **Chimney seal G4.** An LSR lip on the chimney (z +1 to +2) seals in the well bore: a Ø70.0 chimney in a Ø70.4 bore, with 0.4 mm of lip interference [CAD V4]. It separates the fresh air below from the clean air above the carbon.
- **The basket hook and G5.** The basket's rolled rim (top at z −19.4) hooks onto the cap skirt (skirt outer r 73.2, basket drum inner r 73.65), so cartridge and basket move as one and twisting the basket turns the cartridge. The LSR bead G5 on the skirt closes the 0.45 mm gap between them.
- **The ledge seal G10.** The frame's lower outer edge sits on the ledge ring welded inside the basket (r 72.6 to 73.65, 0.4 mm thick, at z −31.05) [CAD V4]. It closes the bottom of the 0.65 mm gap between the frame (outer r 73.0) and the basket drum, so there is no gap down the side of the filter and the fumes reach the pack only from the dirty plenum below it. It is a contact seal, plastic on welded steel, held by the hook; the stamping house quotes the ledge's flatness and weld (0.4), and S4 checks that it stays flat through 300 dishwasher cycles.
- **If a seal leaks.** G5 alone or G10 alone: nothing happens, because the gap is still closed at its other end. Both together: dome air reaches the underside of the pack without passing the perforated cone and its mesh. It is still filtered, but that share bypasses the flame trap. G10 is new in D4 (G6 stays retired with the check-skirt).
- **Hall interlock.** The N42SH magnet in the chimney rim is 2 to 4 mm from the Hall switch on the deck board, to be confirmed once the deck board is in CAD (lead 12.3 item 16). No cartridge means no fan, enforced in hardware (5.3.2).

### 7.4 Gasket and seal schedule

All seals are LSR, not TPE (lead 9.8). How to read this table: one row per seal: where it is, which two air streams it separates, what a leak would do, its material and when it is renewed.

| ID | Location | Separates | If it leaks | Material | Renewed |
|---|---|---|---|---|---|
| G1 / G2 | Glass ↔ hub flange / clamp nut | Room ↔ dome | Small inward leak (harmless: the dome is under suction) | LSR 50A, 1.5 to 2 mm (1.2 mm drawn in CAD V4) | Never (spare part) |
| G3 | Deck lip ↔ well rim | Fresh air ↔ clean air (fan inlet) | Less flow through the dome | LSR | With the power puck |
| G4 | Chimney lip ↔ well bore | Fresh air ↔ clean air (above the carbon) | Less flow through the dome | LSR, 2K on the cartridge | Every cartridge |
| G5 | Cap-skirt bead ↔ basket rim | Dome ↔ the gap behind the frame (top end) | Nothing alone; with G10, dome air bypasses the cone and mesh (not the filters) | LSR, 2K on the cartridge | Every cartridge |
| G10 | Frame's lower outer edge ↔ welded ledge ring | Dirty plenum ↔ the gap behind the frame (bottom end) | Nothing alone; with G5, as above | Contact face: PP-GF30 frame on 304 ledge (no separate seal part) | Every cartridge (frame side) |
| G7 | Motor grommets (3) | Vibration | Noise | Silicone 30A | |
| G8 | Neck ends (flex grommets or potting), head shell, service top cap, USB-C | Electronics bay | IPX4 loss | Silicone, O-rings | |
| G9 | Pleat-edge potting in the frame | **Dirty ↔ clean** | Filter bypass | Polyurethane or silicone, rated ≥ 140 °C | Factory, every cartridge |

There is no G6: the check-skirt is not in the baseline (lead 9.2). If it is tried as an experiment, it is an LSR flap at the slot.

### 7.5 Drip and condensate path (lead 12.3 item 8)

**The claim, restated.** Nothing that has passed through the filter pack or collected in the basket drips into the pan. With the fan off, clean condensate from the glass and from the air-wash slot can run down and drip into the pan, as with any glass lid. There is no drip edge on the cap (accepted, lead 12.3 item 8).
- **Glass.** Condensate runs outward along the glass (the hole edge is the high point) to the rim and back into the pan, as on a plain glass lid. With the air-wash working the glass stays 11 to 20 K above the dew point of the air next to it (comparison and coupled fix-CFD runs, 6.3), so this happens mainly in the first minute of a cold start (A4 watches it).
- **Fresh-air side.** Water that condenses in the hub annulus (a humid start, or gas) falls onto the cap top and runs down its cone to the nozzle lip at r 76. The lip overhangs the solid basket drum (r 74), so with the fan off the drop falls past the basket into the pan. It is clean condensate from room air.
- **Basket.** Droplets caught by the cone's mesh drain down the cone onto the drip dish. Grease that the media catches collects on the underside of the pack and drips onto the flange and the dish (lead 9.2). The flange falls 1 mm outward and drains to the drum corner, away from the cone; the holes stop 1.1 mm above the dish floor, so the dish holds about 5 cm³ of grease below the lowest hole (`cad/PARAMS_v4.md`). Everything stays in the basket and goes in the dishwasher with it.
- **Fan-off condensate in the cartridge.** Condensate in the honeycomb and the chimney runs down onto the clean (top) face of the pack, passes through the media and drips onto the flange and the dish (Issue 21). Test S2 checks that a pack wetted this way recovers its pressure drop once dry.
- **Power puck.** Nothing drains from it: it sees only filtered air.

### 7.6 Battery, boards and the flex through the neck

- **Grip-head contents** [CAD V4]. The 18650 pack lies across the head (left to right as seen by the cook), with the head board in two halves beside it (a 21.6 mm slot for the 19.3 mm pack), a 1.15 mm insulation gap to the board (lead 9.5 asks ≥ 1 mm), the button 0.40 mm above the pack and at least 1.76 mm of wall round the pack. The fan's boost, driver and current sense are not in the head: they sit on the deck board in the drum (lead 12.1 item 5).
- **Battery access (EU 2023/1542 Art. 11, from 18 February 2027).** The pack must come out with a common tool. D2's side drawer does not fit: its opening below the halo is 17.4 mm for a 19.3 mm pack [CAD V4]. CAD V4 instead uses a **service top cap**: the top land, with the halo and the button, unscrews and the pack lifts out (pack corner r 34.86, opening r 35.70). That route is to be confirmed (Issue 12). The pack is connectorised: keyed, latching, rated ≥ 3 A per contact, not JST-PH (lead 9.6).
- **The flex through the neck and its joints** (`docs/electronics.md` B6).
  - It runs from the deck board up the Ø50 neck and past the cell in a side channel to the head board, and carries the switched battery rail and its return (up to 2.6 A at the 8 W derating limit) plus the signals of 5.3.1.
  - Power conductors 3.0 mm wide at 1 oz copper, or 1.5 mm at 2 oz. The loop of both is about 23 mΩ: about 0.15 W at 2.6 A and 11 mW at Medium *(est.)*. The copper is kept no thicker than the current needs, so little heat flows up from the hot deck board: two 3 mm traces conduct about 0.04 W for a 30 K difference, where a pair of 22 AWG wires would conduct about three times that *(est.)*.
  - **Joints.** Soldered at the deck-board end: no connector to age in the hot drum, and the drum, neck and head come off together as the power puck, so the flex never needs unplugging in service. At the head end, solder it too, or use a connector whose power contacts are each rated 3 A or more, two contacts per power net in parallel. A ZIF connector cannot carry the power pair (contacts well under 1 A [recalled]).
  - Adhesiveless polyimide (the deck end sits in exhaust air, and up to 120 °C in a fan-off soak); stiffeners at both ends; static bend only, radius at least 10 × the flex thickness [recalled]. The wider power traces stiffen it: check the bend in the neck in CAD once the deck board and flex are drawn (lead 12.3 item 16).
  - Sealed with grommets or potting at both neck ends (G8).
- **Thermal measures.**
  - **Heat released in the head:** at most 0.3 W at Medium (filter due included) and 0.6 W at High (lead 12.1 item 5; R31). Estimate: 0.16 W at Medium 3.65 L/s, 0.24 W at Medium 4.0 L/s with the filter due, 0.43 W at High. At High at the 8 W derating limit with the filter due it is about 0.69 W, over the limit, mostly the cell's own resistance; the lead accepts that worst case as a temporary state that the amber ring asks the user to end, bounded by the 65 °C stop (12.1 item 5 (b); `docs/electronics.md` B7, on the D3 power budget).
  - Low-emissivity foil under the head and on the drum top inside the neck.
  - Neck conductance about 0.025 W/K (K09, for D1's 12 mm neck; the 10 mm neck conducts a little more).
  - The cell never touches the neck.
- **Marking.** The rating label is inside the battery access; the pack carries its own label (K11 §12.6).

### 7.7 Halo light ring (three segments)

- **Light guide.** Opal ring with a 45° chamfer face on the head's top edge (r 33.5 to 37 [CAD V4]), 0.6 mm black shadow gaps on both sides. It is split into **three equal segments** by narrow opaque dividers (4° in CAD V4). Each segment is its own light chamber, so one segment can be lit without bleeding into the next. The divider width is set on the light-guide mock-up. The light-guide material and its flammability class are open (lead 9.8; Issue 13).
- **What it shows.** One, two or three white segments = Low, Medium, High (lead §3), always the speed actually running. A slowly breathing white segment means run-on (fan on) or, with a cable in, waiting to charge. Amber and red carry filter due, no cartridge, low battery and faults; there are no icons (lead 9.6). The full state table is in 5.3.4; the user's version is in 8.
- **LEDs (lead 9.6).** 12 white (3,500 to 4,000 K), 6 amber and 3 red side-view LEDs on the head board's rim, about 14 mm pitch (about 2 × the light-guide depth, K14 audit): **4 white + 2 amber + 1 red per segment**. Red-orange at 610 to 620 nm reads well (K14 §4.3). Uniformity ≥ 70 % within each segment from a 50° view.
- **No light spill onto the neck.** The head floats on a recessed black neck (lead §4), and spill light would blur the segment count.
- **Power.** ≤ 30 mW typical. Two brightness levels; optional ambient-light sensor.
- **Prototype.** NeoPixel 24-pixel ring, 8 pixels per segment, under a printed light guide with black dividers (lead 9.6; 4.4).

### 7.8 Charging port (USB-C)

- **Where.** At the back of the neck [CAD V4], out of the cook's view: a sealed 16-pin USB 2.0-type receptacle (O-ring or IPX7 type), part of the IPX4 seal (G8).
- **Electrical** (`docs/electronics.md` B2.1). A 5 V sink only: 2 × 5.1 kΩ on CC, a TVS of 20 V or more stand-off (never a 5 V TVS), a ferrite bead and 1 µF 50 V at the charger. No USB PD, no adapter in the box.
- **Joint to the head board.** The receptacle sits in the neck wall, not on the board plane: it needs a short flex tail or a small daughter board, to be settled with the head CAD (`docs/electronics.md` B6).
- **Interlock.** While USB power is present the fan cannot run: the charger's PGOOD holds the FAN_EN net low in hardware (5.3.2; R17). The lid is never charged on a pan.
- **Charging.** 1.0 A, folded back to 0.5 A while the cell is above 38 °C; outside 5 to 43 °C the lid waits to charge and starts by itself (5.3.4). About 3.5 h from a cool lid; up to about 6 h after cooking or in a warm kitchen (R17; lead 12.1 item 5 (d)).

---

## 8. Cleaning and user flow

This is the order of use as the cook sees it, and the basis of the manual.

**The three groups.** Everything that comes off, comes off without tools (1.1). How to read this table: one row per group, what is in it, how it comes off and how it is cleaned.

| Group | What is in it | How it comes off | How it is cleaned |
|---|---|---|---|
| 1. **Power puck** | Drum, neck and grip head: fan, deck board, battery, head board, light ring | Push the grip head down slightly, turn 30°, lift | **Wipe only** (IPX4). Never in water or the dishwasher |
| 2. **Cartridge** | Orange cap with the air-wash nozzle lip, the pleated filter disc in its frame, the carbon block in the chimney | Comes out with the basket (turn about 20°), then unhooks from it | **Replaced, never washed**: about every 30 cooks [pending D4 model], or when the ring pulses amber at switch-on |
| 3. **Dome assembly and steel basket** | Glass, rim, hub and nut (permanent, Ø332 mm); the basket with its flange, perforated cone and drip dish | The basket comes off with the cartridge | **Dishwasher**: the dome assembly on the bottom rack (check that your rack takes 332 mm, Issue 15), the basket on the top rack |

**Cooking.**
1. Put the lid on the pan. Press the cap once: the fan starts at Medium (two white segments).
2. Press again to change speed: Medium → High → Low → Medium. Use High for searing and steam, Low for gentle cooking.
3. If the exhaust gets too hot, or the battery in the head gets warm, the fan steps up one speed by itself and the ring shows the speed actually running. It steps back when things cool down. You do nothing.
4. To stir or flip, lift by the grip head and tilt the far edge up, away from you. If the pan is smoking hard, press up to High first. (The benefit is not yet measured: CFD-4, A2.)
5. When done, hold the cap for 1 second. If the lid is hot, the fan keeps running at Low with the lit segment breathing slowly until the lid cools (10 to 15 min at most).
6. Lift the lid off and set it rim-down on the counter (the basket stays at least 30 mm clear).

**Hob types.** The lid is simulated for induction, ceramic and electric hobs only. Gas is not validated until the Rev A gas-hob test (A10): on gas, flame gases would climb the dome to the fresh-air inlet more strongly, and that was not simulated (lead 12.1 item 4). The prototypes are not used for gas cooking until the gas-stove test A3 has set the fire-trip thresholds (lead 9.4).

**SAFETY:** the glass can reach about 100 °C over a searing pan [pending D4 model], and the rim and its steel trim band sit on the hot pan rim. Lift by the grip head only.

**What the light ring tells you.** How to read this table: what you see on the ring, what it means and what you do. The patterns marked *proposed* in 5.3.4 are confirmed with users in U1.

| On the ring | It means | What you do |
|---|---|---|
| 1 / 2 / 3 white segments, steady | Low / Medium / High: the speed actually running | Nothing |
| One segment more than you chose | Protection stepped the fan up (hot exhaust or a warm battery) | Nothing: it steps back by itself |
| The lit segments breathing slowly (about 4 s), after you switched off | Run-on: the fan is cooling a hot lid | Wait: it stops by itself (15 min at most) |
| Three amber pulses at switch-on | Filter due | Fit a new cartridge (below) |
| One amber segment blinking | No cartridge | Fit the cartridge: the fan cannot run without it |
| One white sweep, then one amber segment for 10 s | Cartridge detected after refitting | After a new cartridge, hold the cap 5 s while the amber segment glows to reset the filter counter |
| The lit segments blink red briefly every few seconds | Low battery | Charge after this cook |
| One white segment moving round the ring (cable in) | Charging | Nothing |
| One white segment breathing slowly (about 8 s), cable in | **Waiting to charge:** the battery is still warm from cooking | Nothing: it starts charging by itself when the battery has cooled. It never shows red |
| Three segments with a red blink, fan at High | Exhaust-sensor fault | Stop cooking, hold 1 s to switch off, have the sensor fixed |
| All three red, blinking fast, fan stopped | Fire stop or another fault | Turn off the heat and leave the lid on. **Never use water on an oil fire** |

**After cooking (once the ring is dark).** The run-on stops after 15 minutes at most, so after a long sear the basket (its flange and drip dish) and the cartridge can still be hot when the ring goes dark (the cartridge 60 to 85 °C, K14 §5). Touch them only when they are cool.
1. Push the grip head down slightly, turn the power puck 30° and lift it off. The puck stands on its three hooks. Wipe only; charge it here if needed.
2. Turn the dome over like a bowl. Push the basket and turn it about 20° to lift out the basket together with the cartridge.
3. Unhook the basket from the orange cap and lift the cartridge out by its chimney (it is clean and dry outside). Stand it on its cap.
4. Put the dome assembly (332 mm across, bottom rack) and the basket (top rack) in the dishwasher. The **drip dish** at the bottom of the basket and the flange round it hold the grease that dripped from the filter; they are part of the basket and go in with it. These are the only washable parts, and they come off the centre module without tools.
5. Reassemble: hook the basket onto the cartridge cap, push the pair up into the dome and turn until it clicks, then fit the power puck dot to dot with push-and-twist. A white sweep across the three segments means "cartridge detected".

**Where drips go (lead 12.3 item 8).** Nothing that has passed through the filter or collected in the basket drips into the pan: the grease from the filter stays on the flange and in the drip dish until you wash the basket. With the fan off, clean condensate from the glass and from the air-wash slot can drip back into the pan, as with any glass lid.

**Filter change.** When the ring pulses amber at switch-on, fit a new cartridge using steps 1 to 3 and 5. Then, while one amber segment glows (10 s after refitting the puck), hold the cap for 5 s to reset the counter. Cartridges come sealed in foil pouches (carbon adsorbs odours from cardboard). Change the cartridge when the ring is dark: it can be at 60 to 85 °C straight after cooking (K14 §5).

**Charging.** Any 5 V USB-C source: about 3.5 h from a cool lid, longer straight after cooking (up to about 6 h in a warm kitchen). The fan cannot run while a cable is connected, so never charge while the lid is on a pan. If you plug in a lid that is still warm, it waits: one white segment breathes slowly until the battery has cooled, then charging starts by itself. One white segment moves round the ring while it charges.

**Do not.**
- Deep-fry, flambé, or use the lid in an oven, broiler or microwave.
- Use the lid on gas until gas is validated (above); on gas, never let the flame extend beyond the pan base.
- Immerse the power puck.
- Deglaze with the lid down: steam bursts of 5 to 10 g/s exceed any feasible fan flow (K03), so expect a puff at the rim.
- In a pan fire: turn off the heat and leave the lid on. The fan stops by itself and the ring blinks red. **Never use water on an oil fire.**

---

## 9. Validation: CFD, tests, prototype plan

Nothing has been measured. This section says what has been simulated, what the simulations can and cannot show, and which tests on the prototypes will measure each claim.

### 9.1 What has been simulated, and what it shows

Three sets of simulations exist. All are CFD (computational fluid dynamics) runs of the air under and around the lid, solved as **axisymmetric** (the lid treated as perfectly round, so a 3-D effect such as a strut, a pan handle or a draught cannot appear), **steady** (the average flow, with no switch-on or puffs) and in **still room air**. The steam from the food is carried as a **passive tracer**: it is followed but never condenses, so humidity numbers are indicative.

**(a) The older provisional geometry (11 reviewed runs, `analysis/cfd/README.md`, `results.md`)** [CFD old]. Steady axisymmetric RANS (k-ω SST, buoyancy, surface-to-surface radiation, a passive fume scalar) on a provisional lid: flat-then-elliptical glass of 65 mm rise, a Ø104 hole, a 4 mm air-wash under a deflector, a Ø90 basket about 30 mm below the slot, a 0.75 mm rim leak. Flows 3, 5 and 7.5 L/s, a mesh check and six one-change sensitivities. It is no longer V2's shape. What it still supports: the heat that the air picks up from a 230 °C pan (178 / 248 / 318 W at 3 / 5 / 7.5 L/s), which the 1-D model uses; the containment margins against stack and draught pressures (0.1 to 0.6 Pa); the scaling with pan temperature (180 / 230 / 260 °C); and the finding that without an air-wash the glass runs much hotter (86 °C mean against 62 °C at 5 L/s) and sees about 10 times more fume.

**(b) The final-geometry CFD of the D3 shape (`analysis/cfd/final/final_results.md`), for the record.** It showed why D3 could not be built: all of the fresh air leaving the slot turned straight into the perforated band 0.7 mm below it (100 % short-circuit at Low, Medium and High), so the dome was renewed only every 28 s and its dew point reached about 90 °C (steamed food); outside, about 91 % of the exhaust was drawn back into the inlet gap 10 mm below it. A 10 mm cap lip and a lowered band did not cure it. Containment was never lost. These findings led to lead sections 10 to 12 and are not D4 results.

**(c) The airflow fix study of 23 November (`analysis/cfd/fix/`)** [CFD fix]. Two parts, run on the lead 10.2 geometry and then on the variants that decision-record sections 10.4 and 12 allowed. The chosen shape is the one CAD V4 has built.

**Exterior: does the outlet feed the inlet?** (`exterior_results.md`, lead 12.1). Room air above and around the lid, r 0 to 420 mm, from the cooktop to 420 mm above the glass; the seam modelled as a continuous 360° slot carrying the exhaust at an assumed temperature (70 °C at Medium, 75 °C at Low, 63 °C at High); pan wall 180 °C; drum, neck and head adiabatic; about 20,500 cells, a check with all cell sizes ÷ 1.5. The finding: the air outside can settle into two patterns. *Escaped:* the warm jet rises away and the inlet takes room air. *Captured:* the jet curls down beside the drum and the inlet swallows about 82 % of it. Which one a lid runs in depends on how it got there, so every candidate was also started from the captured pattern.

How to read this table: one row per seam angle; "drawn back" is the share of the exhaust re-entering the inlet; "from captured" means the run was started in the captured pattern to see whether it lets go.

| Seam aim above horizontal | Hot (70 °C exhaust), clean start | Hot, from captured | Switch-on (30 °C exhaust), from captured | Verdict |
|---|---|---|---|---|
| 10° | 83.8 % drawn back | (is the captured state) | not run | Captured |
| 15° | 0.0 % | 81.8 % (stays captured) | 83.2 % (clean start) | Knife edge: most likely captured all session |
| 20° | 0.0 % | 0.0 % | 0.0 %, after 2 excursions up to 51 % | Lets go when hot; falls back at switch-on |
| 25° | not run | 0.0 % | 0.0 %, after 1 excursion up to 38 % | Lets go when hot; falls back once at switch-on |
| **30° (chosen)** | 0.0 % (seam as a passage) | **0.0 %** (also at 45 °C; Low; High; High at 45 °C; fine mesh) | **0.0 %, no excursion** | **Captured pattern never survived** |

Results for the 30° seam [CFD fix, exterior]:
- **0.0 % of the exhaust returns to the inlet** at Low, Medium and High, from every start tried (target ≤ 10 %, lead 10.3 item 4). Steeper than 30° was not run.
- **The make-up air is still warm, but not from the exhaust:** 36.7 °C mean at Medium (local maximum 45.8 °C) in a 25 °C room; 41.0 °C at Low, 32.5 °C at High. The pan's outer wall (180 °C) heats about 69 W of air into a layer that wraps round the rim, climbs the glass and is drawn into the inlet; the glass takes about 19 W back out of it. This is now the design basis for every temperature in the documents (lead 12.1 item 3).
- **A warm pocket round the neck and head:** the rising ring jet closes over the drum. Air round the head 46.9 °C at Medium (45 to 48 °C across the checks), 53.6 °C at Low, 40.5 °C at High; about half of it is filtered exhaust; slow (up to 0.8 m/s). A hand on the head feels warm air, not hot. A forearm crossing the jet 25 to 60 mm out from the drum meets up to about 61 °C at about 2 m/s at Medium (67 °C at Low). With the drum top and neck at 60 °C (warmed by the exhaust inside; bounding run) the air round the head rises to about 51 °C at Medium, and to about 57 °C at Low with them at 65 °C.

**Interior: does the air-wash sweep the dome and keep the glass clean?** (`interior_results.md` and the case metrics `cases/fix_int_*/metrics.json`; lead 12.2). The dome, the basket, the cartridge (pack, plenums, chimney and honeycomb as porous zones) and a 12 in, 50 mm deep pan with a 230 °C floor and 180 °C wall; 0.3 g/s of steam from the pan floor; sealed rim with 0.1 L/s of seepage; radiation between surfaces; 34,000 to 36,000 cells. **The make-up air in these comparison runs is 25 °C**, not the 37 °C of the exterior study, so temperatures inside the lid are roughly 10 to 12 K low. The coupled runs with the warm make-up air (Low and Medium) have been made and are quoted in the 1-D model's report (below); their own report (`analysis/cfd/fix/fix_final.md`) is not yet written.

How to read this table: one column per basket variant at Medium (4 L/s); "fume at the glass" is the fume concentration next to the glass as a fraction of the concentration in the exhaust (lower is cleaner glass).

| Medium, 4 L/s [CFD fix, 25 °C make-up air] | Outboard cone r 64→60 (lead 10.2) | Same, 1.5 mm nozzle | Narrow inboard cone r 50→46 | Cone r 40→36 | **Wide inboard cone r 50→41 (chosen, CAD V4)** |
|---|---|---|---|---|---|
| Fresh air short-circuiting into the basket (%) | 0.5 | 0.5 | 0.5 | 0.5 | **0.5** |
| Effective dome flushing (L/s) | 1.96 | 2.17 | 1.82 | 1.89 | **1.79** |
| Dome air replaced every (s, effective) | 2.5 | 2.2 | 2.7 | 2.6 | **2.7** |
| Dome dew point, mean (°C) | 57.5 | 56.0 | 57.6 | 57.0 | **57.8** |
| Fume at the glass (fraction of the exhaust level) | 0.92 | 0.85 | 0.023 | 0.021 | **0.021** |
| Air-wash attached to the glass down to r (mm) | 108 | 108 | 118 | 119 | **118** |
| Glass, inner mean / hottest (°C) | 67 / 113 | 66 / 112 | 52 / 83 | 52 / 83 | **52 / 82.5** |
| Condensation margin on the glass (K) | 11.3 | 11.2 | 11.2 | 11.2 | **11.2** |
| Loss across the perforated cone and mesh (Pa) | 15.0 | 15.1 | 23.6 | 36.5 | **13.0** |
| Room to the chimney foot, below the carbon (Pa) | 84.8 | 97.2 | 96.1 | 114.5 | **85.1** |
| Room to the top of the carbon (Pa) | 97.7 | 110.3 | 108.9 | 127.2 | **97.9** |
| Dome suction, mean (Pa) | 22.1 | 34.1 | 22.9 | 22.7 | **22.8** |
| Exhaust, mass-weighted (°C, 25 °C make-up air) | 60.0 | 62.6 | 59.3 | 59.8 | **59.4** |

What it shows:
- **Moving the cone inboard keeps the jet on the glass.** With the outboard cone the short-circuit was cured but the jet left the glass at r 108 and the glass sat in fume at about 90 % of the exhaust level. With the cone's top at r 50 the jet stays attached to r 118 and the fume at the glass falls to about 2 %; the glass is 15 K cooler on average and 30 K cooler at its hottest. Flushing and dew point hardly move.
- **A wide cone costs nothing.** The 4 mm-wide cone at r 50 added about 11 Pa; widening it to r 50→41 (32.6 cm² gross) brings the loss back to 13.0 Pa with the same clean glass.
- **The 1.5 mm nozzle** flushes 10 % more but does not wash the glass with the outboard cone and costs 12 Pa. It was not run with the inboard cone. It is kept as the first fallback (A12) because it changes only the cartridge cap.
- **No hysteresis:** the narrow-cone case started from a still, hot dome and from the old short-circuit flow ended in the same state as from a normal start (glass 51.8 °C, fume at the glass 0.023, flushing 1.82 L/s). The short-circuit start first passed through the outboard pattern (jet off the glass at r 107) and then reattached.
- **Finer mesh** (narrow cone, every cell 1.5 times smaller, 60,783 cells): the glass stays washed (fume at the glass 0.023, jet to r 119, glass 51.5 / 81.3 °C) and the dew point is 58.3 °C, but the **flushing falls 5 %, from 1.82 to 1.73 L/s**. Applied to the chosen cone, that puts its flushing at about 1.70 L/s (estimate), below the 1.8 L/s of lead 12.2 item 5; the study gives ±0.09 L/s as the uncertainty of the flushing. Lead 12.3 item 1 then made the dome dew point the criterion (60 °C or lower at Medium), which the finer mesh also meets (58.3 °C); the flushing is reported but is not a pass/fail number. What limits the flushing in every variant is the hot layer inside the pan, which the fresh-air loop does not enter.
- **What it costs:** the nozzle adds about 11 Pa at Medium (dome suction 22.8 Pa against 11.2 Pa in the failed geometry; lead 10.2 item 4 said about 9 Pa). The cone and mesh lose 13.0 Pa at Medium and an estimated 26 to 29 Pa at High (not run).
- **Low (3 L/s, narrow cone r 50→46):** short-circuit 0.5 %, flushing 1.50 L/s (dome air replaced every 3.2 s), dew point 60.9 °C, condensation margin 11.3 K, fume at the glass 0.019, jet attached to r 119, glass 55 / 87 °C, dome suction 13.2 Pa mean and at least 6.9 Pa everywhere on the glass and rim.
- **Inside the cartridge** (chosen cone, Medium): pack 43.8 Pa, carbon 12.9 Pa; the flow through the pack face is uneven, 0.71 to 1.42 times the mean, highest near the centre; the outer half of the pack area takes 45 % of the flow (acceptable: the ±15 % criterion is withdrawn, lead 12.3 item 9).
- **Where the fresh air goes:** 99.5 % of it runs past r 120 or below the dish before it enters the basket; its lowest path reaches about 32 mm above the pan floor (18 mm below the rim). The lowest 30 mm or so over the food is a separate hot, recirculating cell; fumes from the food join the through-flow by mixing.

How to read this table: the success criteria of lead 10.5 as restated by 12.2 item 5, at Medium, against the chosen basket.

| Criterion (Medium 4 L/s, 230 °C pan, seated rim, 0.3 g/s water) | Required | Chosen basket [CFD fix] | Met in simulation? |
|---|---|---|---|
| Fresh air short-circuiting into the basket | ≤ 20 % | 0.5 % (1 of 200 tracked paths) | Yes |
| Fresh air past r 120 or below the dish before it enters the basket | ≥ 50 % | 99.5 % | Yes |
| Dome humidity (lead 12.3 item 1, replacing the flushing figure) | Dome-mean dew point ≤ 60 °C at Medium (target), ≤ 65 °C at any speed (hard limit); glass margin ≥ 5 K | 57.8 °C (58.3 °C on the finer mesh; 57.9 °C coupled); 60.9 °C at Low (63.0 °C coupled); margin 11.2 K | Yes, with little to spare at Medium; Low inside the hard limit (accepted) |
| Effective dome flushing (reported, not pass/fail; the 2 L/s figure is withdrawn) | (none) | 1.79 L/s; about 1.70 L/s on the finer mesh (est.); 1.50 L/s at Low | (reported) |
| Fume level at the glass | ≤ 0.1 of the exhaust level | 0.021 | Yes |
| Air-wash attached to the glass | to r 115 or beyond | r 118 | Yes |
| Containment | 100 %; dome suction ≥ 5 Pa at Low | No escape; Low 13.2 Pa mean, ≥ 6.9 Pa everywhere | Yes |
| No hysteresis | Same result from a hot dome and from the short-circuit flow | Same state (narrow-cone variant) | Yes |
| Exhaust and make-up temperatures reported with the recirculated share | Reported | 0.0 % recirculated; make-up 36.7 °C at Medium (exterior); exhaust 59.4 °C with 25 °C make-up air (interior), 68.3 °C (dry gas) in the coupled run with the warm make-up air | Yes at Low and Medium; High not yet coupled |

**Limits of the fix study.** Read every number above with these:
- **Axisymmetric and steady**, still air: no draught, cooker hood, hand, tilt, lid lift, puffs or switch-on transient. The two-pattern behaviour outside is a property of this model; in a kitchen the flow is unsteady and 3-D, and a captured pattern may come and go rather than lock in. The exterior seam has no struts (a continuous slot).
- **Steam is a passive tracer**: no condensation, so the dew points and margins are indicative.
- **A low-Reynolds-number jet in a turbulence model.** The air-wash leaves a 2 mm gap at about 4 m/s: a Reynolds number of about 500 on the gap height *(est.)*, transitional. The k-ω SST model may misjudge how long such a jet stays on the glass; the fog and laser-sheet tests (A2, A6) are the real check (K03).
- **Interior runs breathe 25 °C air**; the real make-up air is about 37 °C at Medium. Temperatures inside the lid (exhaust, cartridge inlet, glass, basket, drum, deck board) are comparison values; the study's own estimate with the warm air was an exhaust of 68 to 71 °C and a cartridge inlet of 67 to 70 °C at Medium. Coupled runs with the warm make-up air (Low and Medium, chosen basket) have since been made (case metrics `fix_cpl_Q3`, `fix_cpl_Q4`, quoted in `v2_fix.md` and `v2_fix.json`). At Medium they give 68.3 °C exhaust for the dry gas (the 1-D model gives 71.9 °C with the steam), a cartridge inlet of 67.6 °C mean and 77.2 °C at its hottest, and the glass at 59.5 °C mean and 86.6 °C at its hottest (6.3). Their own report (`fix_final.md`) is not yet written. The dome dew point hardly changes at Medium (57.9 °C coupled), because no exhaust comes back. The exterior runs assumed the exhaust temperature (70 °C at Medium) and an estimated glass temperature: one-way coupling.
- **As modelled, not as built.** The cone is a uniform 40 % porous layer (13.0 cm² open) where the part has its 12.67 cm² of holes in the middle of the slope, so the mesh behind the holes sees a faster local flow and the real loss is probably a little higher (up to about 20 %, est.); the flange is flat where the part falls 1 mm outward; the nozzle has no ribs (9.55 cm²) where the part has 12 (9.25 cm²); the chimney entry is 13.5 cm² where CAD has 15.0 cm² (about 1 Pa). The lead accepted these differences without new runs (Issue 42).
- **Coverage.** Only the 12 in pan was run; the 10 in pan, High and a second mesh on the chosen cone belong to the coupled final runs (CFD-1, 9.2). The hysteresis, finer-mesh and Low cases used the narrow cone (r 50→46), which shows the same flow pattern; lead 12.3 item 17 asks the CFD review to state this as well.
- **Not modelled at all:** gas flames; fan-off; the filters' loading; food shapes and steam bursts; condensation; the 3-D exterior of the drum.

**Agreement with the 1-D model.** The 1-D model was re-run on the CAD V4 areas with the warm make-up air (lead 12.2 item 10; `analysis/model/results/v2_fix.md`, landed while D4 was written). With one calibration factor on the fresh-air path (1.33) and one fitted loss coefficient at the chimney mouth, it reproduces the CFD's loss from the room to the top of the carbon on the chosen basket exactly (97.0 Pa on the CFD's own geometry and 25 °C state) and on every other fix case within 1.7 %, except the narrow r 40 cone (4.2 %); the coupled runs within 0.3 %. It adds what the CFD does not cover (the real holes and mesh, the guard, the fan inlet, the collector and the seam) and sets the fan pressure at 125 Pa at Medium (6.1).

### 9.2 CFD to run

How to read this table: one row per planned simulation, with its present status and the result it must show.

| ID | Case | Status | Pass / fail |
|---|---|---|---|
| CFD-1 | **Coupled final runs** on the CAD V4 shape: interior with the warm make-up air of the exterior study (about 37 °C at Medium), Low, Medium and High, the 12 in and the 10 in pan; dome-air temperature and humidity at 0.3 g/s; rim, trim band and glass-edge temperatures | Low and Medium on the 12 in pan done and used by the 1-D model (`v2_fix.md`: dome dew point 63.0 / 57.9 °C, glass margin 19.5 K at Medium, dry exhaust 68.3 °C at Medium; cartridge inlet 67.6 °C mean and 77.2 °C hottest at Medium, 75.1 / 86.9 °C at Low; glass hottest 86.6 °C at Medium). High, the 10 in pan and the 260 °C pan, and the report (`analysis/cfd/fix/fix_final.md`), not yet | Criteria of lead 12.2 item 5 and the humidity criterion of 12.3 item 1 still met with the warm make-up air; cartridge face ≤ 80 °C and exhaust ≤ 75 °C at Medium on a 230 °C pan (R11); dome ≥ 5 Pa at Low |
| CFD-2 | Air-wash sweep and short-circuit: the fix study (`interior_results.md`) | **Met on the chosen basket at Medium** as ruled (9.1 (c)). Finer mesh and Low (both on the narrow cone): the glass stays washed; the finer mesh lowers the flushing 5 % (about 1.70 L/s for the chosen cone, est.) | Lead 12.2 item 5 and the humidity criterion of 12.3 item 1 (table in 9.1). The washed-glass condition of 12.2 item 11 holds; the dew point holds on the finer mesh (58.3 °C) |
| CFD-3 | Exterior recirculation and the head pocket | **Met in the axisymmetric still-air model**: 0.0 % at Low, Medium and High with the 30° seam. Still to run: a 3-D model with the four struts and a 0.3 m/s cross-draught | Recirculation ≤ 10 % (still air), ≤ 20 % (draught); report the air round the head (lead 12.1 item 5 accepts about 47 °C at Medium in still air, with the electronics split and the cell step-up) |
| CFD-4 | Lid tilted 20 / 30° on its far rim at Medium and High, open-pan plume 8 to 12 L/s | Not run | Report the capture fraction. Informative only (tilt-boost is deleted); it feeds the user guidance in section 8 |
| CFD-5 | Fan off, no check-skirt, 100 °C vapour source | Not run | Where the flow leaves; plume temperature at the head and at the deck board |
| CFD-6 | Gas: annular burner plume 1.2 / 2.6 / 3.5 kW around a 28 cm pan, with the exterior domain | Not run; **gas hobs are not validated** (lead 12.1 item 4) | Make-up air temperature at the inlet gap; exhaust and head temperatures against the 120 °C rating and S1 |
| CFD-7 | Cartridge interior | **Covered by the interior fix model** (pack, plenums, chimney and carbon as porous zones): cone 13.0 Pa, pack 43.8 Pa, carbon 12.9 Pa at Medium; pack face flow 0.71 to 1.42 × the mean | The D3 criterion (pack flow uniform to ±15 %) is withdrawn (lead 12.3 item 9); F3 watches the loading pattern. The losses feed the 1-D model |

The air-wash jet is transitional (Reynolds number about 500 on the gap): check it with fog and a laser sheet, not with RANS alone (K03).

### 9.3 Prototype tests and gates

How to read this table: one row per test. "What is done" is the method; "Measured" is what is recorded; "Pass" is the number from the decision record (or this spec where the record has none); "If it fails" is what follows. The step-by-step procedures are in `docs/build_and_test_plan.md`. Tests A6 to A12 and S5 are new in D4 (lead 10.7, 12.1 items 4, 5 and 7, 12.2 items 4 and 6).

**Gate 0: filter rig.**

| ID | Test | What is done | Measured | Pass | If it fails |
|---|---|---|---|---|---|
| **F0 (Gate 0, first milestone)** | Filter rig | Printed Ø100 duct, **Delta BFB1012VH bench blower** (required, lead 9.7) and your V1 blower, orifice; media flat sheets at 5.3 cm/s, then cartridge discs cut from a mini-pleat panel in a printed Ø146 ring at cold-equivalent Low, Medium and High flows; PMS5003 / SPS30 upstream and downstream; incense and heated-oil smoke | Δp, flow, particle counts | Rig repeatability ±5 % in Δp and ±5 points in efficiency | Fix the rig before any media decision |
| F1 (media gate) | Particulate grade and pack | F9/E10-low glass vs E10 glass vs charged H12-H13 composite: fresh, after IPA discharge (ISO 16890-4 style) and after 24 h at 85 °C. Then the Ø138 × 10 mm pack in its frame, and the basket + cartridge path (cone to the top of the honeycomb) | Δp and efficiency by size | Selected media: flat-sheet Δp ≤ 50 Pa at 5.3 cm/s; **PM2.5 by mass ≥ 65 %, PM1 ≥ 55 % discharged** (R7). Pack and path Δp at 4.0 L/s cold against the D4 model: pack ≤ 41 Pa and path ≤ 71 Pa (model 37.0 and 64.3 Pa, `v2_fix.json`, plus about 10 %, the margin D3 used) | Next media candidate; the lead decides the grade (D3) |
| F2 | Carbon | Honeycomb 200 / 300 cpsi and 16 / 22 mm vs a granular ring mock-up; toluene or ethanol probe with a PID or SGP41 pair; bacon and fish odour panel (n ≥ 6, blind) | Single-pass removal; panel scores | ≥ 45 % initial single-pass at Medium (R8); panel: lid-on at least 2 points better than an open pan on a 6-point scale at 1.5 m | Back to the lead (D4 decision) |
| F3 | Loading | 25 standard cooks (K03 bacon + steak protocol); weigh the cartridge to 0.01 g; Δp and rpm / power at fixed flow after each; inspect the pack underside, the flange and the dish for grease drainage, and the **loading pattern across the pack** (watch item, lead 12.3 item 9) | Δp rise per cook; mass gain; where grease collects | Media Δp ≤ ×2 after 20 cooks; rpm/power estimator flags ×2 within ±15 %; grease drains to the flange and dish, not into the cone holes | Media, pitch or life rating revisited (R9) |

**Rev A: works-like mule (week 3).** How to read this table: as the Gate 0 table above. Air tests run on the clear PC dome with the Rev A drum (fan on, electric or induction only, first hot runs on a 180 °C pan, stop at 110 °C on the PC, 4.4); heat tests on the metal basting-cover dome.

| ID | Test | What is done | Measured | Pass | If it fails |
|---|---|---|---|---|---|
| A1 | System curve | Full stack on the Rev A mule, cold and hot; dome pressure taps | Δp of each element; dome pressure | Medium ≤ 99 Pa hot at 4.0 L/s (R2, until the lead restates it: the D4 model needs 125 Pa, Issue 3); every element within ±25 % of the D4 model's budget (6.1); dome ≥ 5 Pa at Low (R3) | Medium set-point (A5); the cheapest element to open up |
| A2 | Containment and the **timed dome-sweep fog test** (lead 10.7, 12.3 item 2) | Smoke pencil and fog at the rim and seat on 10, 11, 12 and 12.5 in pans (12.5 in with a cast or printed rim ring, lead 9.7); spouted skillet. Then the timed fog test: pan hot at searing temperature (on the PC dome, 230 °C only once the PC has stayed below 100 °C on a 180 °C pan, 4.4), fan at Medium, a puff of fog fed at the pan floor, filmed; 3 repeats. A cold-pan run first shows the path of the air curtain. Fog fed into the inlet gap at four points to tag the fresh air. Hole ring taped (A11) | Time to 90 % clear, read from the video, at the rim, at mid-radius and just above the food (the pan's own layer is the slowest to clear, `interior_results.md`); where the tagged fresh air goes | Inflow everywhere at Low; no visible escape at Low to High (lid seated). **Hot pan, Medium: 90 % clear within 8 s passes; more than 9 s fails** (the humidity limit would be exceeded on a wet sear); **between 8 and 9 s, repeat three times and use the average** (lead 12.3 item 2). The simulation predicts about 6.5 s for the 4.9 L dome of the 12 in pan; the numbers are set for that pan, and on the other pans the time is recorded (Issue 47). The cold-pan run has no pass number (a cold dome was not simulated). Tagged fresh air reaches the rim before it turns into the basket (lead 10.5) | Before the basket and cap tools are frozen: A11 and A12 the same day, then the lead rules (lead 10.4 fallbacks, 12.2 item 4) |
| A3 | Heat, and the gas-stove test for the fire trip | Induction, radiant electric, gas 1.2 / 2.6 / 3.5 kW; 230 / 260 °C cast iron, steak and bacon; thermocouples on exhaust, glass (inside and outside), glass edge, rim and trim band, flange, dish, cartridge face, cap and potting, deck and deck board, head, cell. On gas the fire stop only logs, the cell is the dummy, a second person stays at the hob with the fire kit, never on the PC dome (lead 9.4) | Temperatures; gas maximum and its rate of rise | Exhaust ≤ 75 °C at Medium (electric, 230 °C; R11); ≤ 85 °C continuous on electric / induction with the step-up working; hot-side parts ≤ 120 °C and the deck board's parts within their rating; rim ≤ 230 °C; gas maximum recorded to set the fire level (provisional 150 °C), the rate-trip arming point (provisional 120 °C) and the 170 °C thermostat | Medium set-point and step-up threshold revisited; lead sets the thresholds |
| A4 | Fog and rain-back | Cold lid on a steaming pan; 8 min sear; weigh the dish, flange and cartridge | Time to a clear dome; mass gain | Glass clear within 2 min at Medium; no condensation on the glass once steady; no drip-back onto the food | Pre-heat guidance (K09) before hardware changes |
| A5 | Noise and the Medium set-point | 1 m, background ≤ 30 dBA, over a table and free-field equivalent; third-octaves; 7530 vs printed wheel; hard-mounted vs grommets; dome tap test. Set Medium between 3.6 and 4.0 L/s (lead 9.3) | dBA, spectra | **Medium ≤ 45 dBA** at the chosen set-point; goals Low ≤ 41, High ≤ 52 dBA; no tone more than 6 dB above the adjacent bands. If 45 dBA and the exhaust limit cannot both be met, the exhaust limit wins (lead 11.5) | Lead decides the set-point |
| **A6** | **Fume on the glass** (lead 12.2 items 4 and 5) | Steady Medium on a 180 °C pan (PC dome), fog or incense fed at the pan floor; laser sheet through the axis; sample the air 2 to 3 mm from the inner glass at r 90 to 110 with a thin tube to a particle sensor, and the air entering the cone with the same sensor | Whether a clear layer runs down the glass and how far; particle ratio glass / cone | The clear air-wash layer stays on the glass to r 115 or beyond; particle level at the glass ≤ 0.1 of the level entering the cone | Fit the spare 1.5 mm-nozzle cap (A12) and repeat the same day; then the lead |
| **A7** | **Smoke test at the seam** (lead 12.1 item 7) | A thin smoke stream held at the seam, and a thermocouple in the inlet gap; (1) at switch-on with a cool exhaust, (2) hot after 10 min at Medium, (3) after a hand or a card is waved past the drum to try to trip the captured pattern; Low, Medium, High | Whether outlet smoke is drawn down into the inlet; the inlet-gap temperature against the room, before and after the disturbance | Pass numbers confirmed by lead 12.3 item 3: no outlet smoke drawn into the inlet in still air (≤ 10 %, lead 10.3 item 4); the inlet-gap temperature does not jump after the disturbance. A captured pattern shows as a jump of about 25 K at Medium (simulated make-up air 64 °C captured against 37 °C escaped); 10 % recirculation would add about 3 K *(est.)*. **Backstop:** the inlet-gap air is no more than 20 K above the room at Medium, steady, on an induction or electric hob | A8 decides whether the angle is the cause; then the lead (12.1 item 1) |
| **A8** | **15° and 30° seam inserts** (lead 12.1 item 7) | Repeat A7 with a printed 15° insert and a 30° insert in the Rev A puck, same day, same pan | As A7, for each insert | The 30° insert never shows the captured pattern. The 15° insert is expected to capture (the model says the angle is decisive); if it does not, the model is pessimistic, which is safe | If the 30° insert captures: the lead decides (steeper seam, not yet simulated, would warm the head further) |
| **A9** | **20-minute sear log** (lead 12.1 item 7) | 20 minutes at Medium on a 230 °C cast-iron pan, electric or induction, metal dome; log the make-up air in the inlet gap, the exhaust under the inlet guard (where the exhaust NTC sits) and the head (dummy cell, head shell), plus the room | Temperatures every 2 s | Exhaust ≤ 75 °C (R11) and ≤ 85 °C throughout; make-up air near the design basis of about 37 °C in a 25 °C room (lead 12.1 item 3; report it); grip head ≤ 50 °C (R14); dummy cell ≤ 48 °C at 20 min (S1) | Lead revisits the design basis of all temperatures, the Medium set-point or the step-up threshold |
| **A10** | **Gas-hob test** (lead 12.1 item 4) | Medium flame, the 12 in pan and then the 10 in pan, metal dome, dummy cell, fire stop logging only, second person at the hob, never on the PC dome (same rules as A3; may run in the same session) | Make-up air in the inlet gap, air at the cartridge inlet, exhaust and head temperatures | Pass numbers confirmed by lead 12.3 item 4: air at the cartridge inlet 120 °C or lower; the dummy cell inside the S1 limits; a fire-trip level at least 25 K above the highest exhaust temperature measured. The inlet-gap temperature is recorded as well: **if it exceeds 60 °C, the result goes to the lead before anything is said about gas** | Listing stays "simulated for induction, ceramic and electric hobs only"; the lead decides |
| **A11** | **Hole-ring experiment** on the PC dome (lead 10.7, 12.2 item 6) | The PC dome is drilled with 12 to 16 holes Ø10 to 12 at about r 118 and taped shut; run A2 and A6 taped (the production configuration), then once with the holes opened | Clearance time and fume at the glass, taped and open | An experiment, not a gate: the production design has no hole ring. Record both | If the taped dome fails A2 or A6 and the open ring passes, the lead rules |
| **A12** | **Spare cap with a 1.5 mm nozzle** (lead 12.2 item 4) | A cartridge cap whose ribs set a 1.5 mm gap; repeat A2 and A6 | As A2 and A6 | As A6 | First fallback if A6 shows fume on the glass with the 2.0 mm nozzle; it changes only the cap. If it also fails, the lead rules |

**Rev B and later (weeks 4 to 8), safety and life.** How to read this table: as the Gate 0 table above.

| ID | Test | What is done | Measured | Pass | If it fails |
|---|---|---|---|---|---|
| S1 | **Cell in the head: rule S1** (lead 12.1 item 5) | Dummy aluminium 18650 with a thermocouple in the head, a **0.3 W heater resistor beside it (82 Ω at 4.95 V)** standing in for the head electronics, still air: a 20-minute cook at Medium, then 60 minutes at Low, Medium and High (one run each), applying the step-up by hand (one speed up when the dummy reads 52 °C); then a live cell; live tests abort at 55 °C (lead 9.5). Three normal cooks in a row with the live cell can follow as an extra | Dummy-cell and head temperatures; when the step-up was pressed | Dummy cell **≤ 48 °C after the 20-minute Medium cook and ≤ 55 °C in each 60-minute run** with the hand step-up (lead 12.1 item 5); grip head ≤ 50 °C (R14). Only then does a live cell go in | S5 (taped seam sectors) first; then the lead (threshold, Low use, head design) |
| **S5** | **Taped seam sectors** (optional; only if S1 fails or is marginal; lead 12.1 item 5) | Tape three sectors of the seam shut (25 to 30° each, evenly spaced) and repeat the S1 run that failed | As S1, plus the air round the head | S1's limits | Gaps in the ring jet should let room air into the warm pocket; the axisymmetric model cannot show this. If it helps, the lead decides on a design change |
| S2 | Fan-off abuse | 60 min boil and 30 min dry 250 °C pan, fan off and flat battery, induction and gas, without the check-skirt (the skirt only as an optional extra run); measure the outflow through the fresh-air inlet; dry the wetted pack and re-measure its Δp. **SAFETY:** dummy cell first; live cell only in a fire-safe area, aborted at 55 °C; never on the PC dome | Temperatures of cell, deck board, cap, potting and frame; outflow | Dummy cell ≤ 60 °C (goal) / ≤ 75 °C (must); TCO opens ≤ 77 °C; cap, potting and frame ≤ 150 °C with no deformation; deck-board parts ≤ 120 °C unpowered; outflow through the inlet measured; pack Δp back within 10 % once dry | Run-on and guardian rules; materials |
| S3 | Fire | Small measured quantity of oil ignited under the lid, on the metal mule dome (never the PC dome). **SAFETY: a deliberate oil fire. Never at home, never in any kitchen, and never run by the founder alone.** Only at a test lab (a fire-rated bay or outdoor fire-training area with a trained operator), after week 8; class K and CO₂ extinguishers and a metal cover at hand; never water on oil (`docs/build_and_test_plan.md` 4.20). At home the trips are checked with controlled heat and no flame (build plan T16) | Time to fan stop; flame path | Fan stops ≤ 3 s after flame reaches the basket; no flame past the mesh; flame out ≤ 60 s with the lid on | Flame trap and trip levels revisited |
| S4 | Mechanical and life | 10,000 oily lift cycles; 200 N / 3 N·m bayonet; hub-to-glass slip torque ≥ 3 N·m; 3 × 0.9 m puck drops; glass thermal shock from 180 °C into a cold rinse × 5, fragmentation (**SAFETY:** behind a shield, eye protection); 300 dishwasher cycles (dome with rim and trim band, basket); dome fit in a standard dishwasher rack (Ø332) | Damage, slip, corrosion | No release, crack, slip or cell exposure; trim band stays on its rolled edge and does not corrode; the basket's ledge stays flat enough to seal | Part redesign |
| E1 | Electrical | High at a 3.0 V cell (no protection trip); C-to-C charging; VBUS and Hall interlocks with the MCU erased: the battery-rail switch gives a true off (flex and deck board at 0 V); soft start does not trip the pack protection; button and ring logic of 5.3.4, including a cap held down for 60 s; waiting to charge and the charge fold-back with test plugs on the cell NTC; open and short the exhaust NTC while running; force a fire stop, then plug and unplug the cable, remove and refit the puck, and reset the MCU with the exhaust probe above 60 °C | Pass / fail per step | All pass; the fan stays off and the ring stays in fire stop until the exhaust is below 60 °C and the cap is pressed | Firmware or board fix |
| E2 | Runtime and charge time | Scripted typical cook to cut-off; charge from cool and from a warm start, logging the waiting and fold-back time | Cooks per charge; charge time | ≥ 8 cooks new (R16); ≤ 3.5 h from a cool lid in a 25 °C room (R17) | Medium set-point; cell choice |
| U1 | Users | 8 to 10 users (≥ 3 small hands), oily fingers and an oven mitt: first use of the one button without instructions (start, change speed, off, read the speed from the ring, read the amber, red and waiting-to-charge states), lift by the 10 mm neck, tilt to 90°, set down, filter change and reset, the warm air round the head; tall food (food room) | Success rate; knuckle air temperature | ≥ 8/10 succeed unaided; knuckle air ≤ 45 °C (expected warmer in still air: about 47 °C at Medium round the head, Issue 38) | Ring patterns, neck height (no growth allowed, lead 11.1), guidance |
| G1 | Glass RFQ | Two lid factories: Ø280 × 3.0 mm, Ø92 hole, R 172 (66 mm rise) or a stock 62 to 68 mm-rise form | Written confirmation; samples | Written confirmation of the hole; ΔT ≥ 180 K thermal shock; sample price ≤ $30, production ≤ $3.5 at 1k | Fallback Ø300 / Ø100 (D2) |

### 9.4 Schedule

Week 0 starts Monday 23 November 2026. The calendar dates assume no break; the holiday period and the university calendar push them back one-for-one.

How to read this table: one row per week or phase, with the work that falls in it.

| Week (starting) | Phase | Work |
|---|---|---|
| 0 (23 Nov) | Set-up | The airflow fix study is done (9.1 (c)); the 1-D model re-run has landed (`v2_fix.md`) and the coupled final CFD report is being written; the lead rules on the Medium set-point and R2 (Issue 3). RFQs (0.4): glass × 2, stamping house (stepped basket and trim band to CAD V4), filter OEM (cartridge to CAD V4, spare 1.5 mm-nozzle cap), fan OEM (the D4 points of 5.1), 125 °C deck-board parts. Order the Gate 0 and Rev A lists (with the Delta bench blower, thermocouples, seam inserts and the S1 heater) and the PC dome. Book the patent attorney's read. Compile firmware 0.4 for the XIAO |
| 1 to 2 (30 Nov, 7 Dec) | **Gate 0** | F0 rig and F1 flat sheets and cut mini-pleat discs with the Delta blower and the V1 blower; A1 cold system curve at Low, Medium and High; the passive-plus-blower gas survey (K03). Drill and tape the PC dome's hole ring; print the seam inserts |
| 3 (14 Dec) | **Rev A** | Works-like mule (metal basting-cover dome, CBM-7530BF-150 puck) on electric or induction. On the PC dome first: **A2** (timed fog test) with **A11** (hole ring taped, then open), **A6** (fume on the glass) and **A12** (1.5 mm cap) if A6 fails; **A7** and **A8** (seam smoke test, 15° and 30° inserts). On the metal dome: **A9** (20-minute sear log), **S1** with the dummy cell and heater (S5 if marginal), A3 (electric), A4; A5 with the 7530 to set the first Medium value |
| 4 (21 Dec) | **Gate** | Basket and cap for Rev B confirmed from A2 and A6 (CAD V4 baseline, or the 1.5 mm cap, or the lead's ruling); seam angle confirmed from A7 and A8; media confirmed (F1); first carbon read (F2); Medium set-point from A5 and the D4 model; fan RFQ re-issued with the D4 points; S1 passed before any live cell goes in the head |
| 4 to 8 (21 Dec to 18 Jan) | **Rev B** | Looks-like, works-like unit (clear PC dome, fan-on only; printed drum and grip head; printed wheel on a small outrunner with a sensorless ESC, or the 7530 under the taller cap; electronics tethered from the Rev A box until the in-head board and deck board arrive; donor all-silicone rim plus a cast or printed 12.5 in ring; three-segment ring). On the PC dome, fan-on and electric or induction only: F2, F3, E1, E2, U1, and A2 / A6 repeated. **A3 gas and A10 (gas-hob test), S2 (fan-off abuse) never on the PC dome:** run them with the Rev B puck on the Rev A metal dome (same interface), dummy cell first. **S3 (fire) is a lab test after week 8**, never at home |
| After Rev B | **Glass samples** | Repeat A2, A4, A6, A9 and S2 to S4 on the tempered samples from the lid factories |
| 8 (18 Jan 2027) | Freeze | Freeze for tooling quotes if the gates have passed: A2 meets its pass number (90 % clear within 8 s, lead 12.3 item 2) and A6 meets lead 12.2 item 5 on the real lid, A7 and A8 show no captured pattern, S1 has passed, the coupled CFD report has landed (the 1-D model already has) and the Medium set-point is set, and the cartridge losses are confirmed on the rig. Gas stays unlisted until A10 has run |

---

## 10. Rejected alternatives

How to read this table: one row per alternative that was considered and not taken, with the reason. The rows under "Airflow fix study" were simulated on 23 November [CFD fix] (axisymmetric, steady, still air; comparison runs with 25 °C make-up air): they are rejected on simulation results, not measurements.

| Alternative | Why rejected |
|---|---|
| **Airflow fix study (lead 10.4, 12.1, 12.2)** | |
| Perforations right below the air-wash slot exit (the D3 basket: a perforated band 0.7 mm below the slot) | All of the fresh air turned straight into the band (100 % short-circuit at Low, Medium and High): the dome was renewed only every 28 s and its dew point reached about 90 °C, so food would steam. A 10 mm cap lip and a lowered band did not cure it (9.1 (b)) |
| Perforated step near the flange edge: the outboard cone r 64 → 60 of lead 10.2 | It cured the short-circuit, but **the air curtain leaves the glass** at about r 108 and curls back: the glass sat in fume at 0.92 of the exhaust level and reached 67 °C mean and 113 °C at its hottest. Moving the cone inboard (r 50) keeps the jet on the glass to r 118 (fume at the glass 0.021, glass 52 / 82.5 °C). The flow returning to a suction opening near the flange edge peels the jet off the glass (lead 12.2) |
| Narrow inboard cone, r 50 → 46 (24.3 cm² gross) | The same clean glass as the chosen cone, but **it costs pressure**: 23.6 Pa across the cone and mesh against 13.0 Pa, and 96.1 Pa from the room to the foot of the chimney against 85.1 Pa (lead 12.2). It remains the case on which the hysteresis, finer-mesh and Low checks ran, because its flow pattern is the same |
| Cone further in, r 40 → 36 | Clean glass, but 36.5 Pa across the cone and 114.5 Pa to the foot of the chimney |
| 1.5 mm air-wash nozzle as the baseline | With the outboard cone it flushed the dome 10 % better (2.17 L/s) but **left the glass dirty** (fume at the glass 0.85) and cost about 12 Pa more. Not run with the inboard cone. Kept as the first fallback (A12), because it changes only the cartridge cap (lead 12.2 item 4) |
| 3 mm air-wash nozzle | Worse on every count: jet 2.7 m/s, flushing 1.48 L/s, fume at the glass 1.46, glass 74 / 116 °C, dew point 62 °C (lead 12.2) |
| Ring of holes through the glass (12 to 16 × Ø10 to 12 at r 118), carrying part or all of the fresh air (fallback 10.4 item 4, the V1 principle) | Not in the production design (lead 12.2 item 6): the inboard cone meets the criteria without it. It survives only as a taped-shut experiment on the prototype PC dome (A11). (Not a lead reason, but also true: it would add holes to tempered glass and leave the dome open with the fan off.) |
| Clean-air seam aimed 10 to 20° up (lead 10.3) | Outside the lid the air settles into **two flow patterns**: escaped (the jet rises away) and captured (the jet curls down beside the drum and the inlet swallows about 82 % of the exhaust). At 10° the drum ran captured; at 15° it stayed captured once captured and started captured at switch-on; at 20° it let go when hot but fell back at switch-on; 25° fell back once. At 30° the captured pattern did not survive in any case run, so 30° (±3°) is the baseline (lead 12.1 item 1) |
| The D3 puck: a 4 mm reveal with the inlet gap 5.5 mm below it | About 91 % of the exhaust was drawn back into the inlet (9.1 (b)) |
| A proud lip, skirt or shield at the fresh-air inlet | Not needed with the 30° seam; the open shadow gap stays as drawn (lead 12.1 item 2) |
| Flange 2 mm lower (6 mm plenum over the flange) | Would save only 1 to 2 Pa *(est.)*; not worth 2 mm of food room (fix study; dropped by the lead) |
| Cap lip 8 mm longer (fallback 10.4 item 3) | Not needed: the criteria were met as ruled without it (not run) |
| A pass/fail flushing target of 2 L/s | Withdrawn: what matters is the dome humidity (dew point ≤ 60 °C at Medium, ≤ 65 °C at any speed; lead 12.3 item 1) |
| **Battery, electronics and finish (lead 12.1, 12.3)** | |
| The fan's boost converter in the grip head (the first split of 12.1) | Its heat in the head put the cell, the step-up threshold and the test limit within 2 K of each other, and a step from Medium to High would not have cooled the cell. The boost and driver moved to the deck board in the drum (lead 12.1 item 5) |
| A load switch after the boost, on the deck board | It would leave the flex and the boost on the cell at all times (asleep, charging, ship mode): a damaged flex would be a live battery short in the hot drum. The switch sits at the head end of the battery rail instead (lead 12.1 item 5 (a)) |
| Wires or a ZIF connector for the battery rail through the neck | A ZIF contact is rated well under 1 A; 22 AWG wires would conduct about three times the heat of the flex into the head *(est.)*. A flex with 3 mm power traces, soldered at the deck end (7.6) |
| A red warning when the lid is put on the charger warm | Replaced by "waiting to charge" (one white segment breathing; lead 12.1 item 6). The red single-segment warning stays only for a prototype built without the charger's enable wire |
| Charging at the full 1.0 A whatever the cell temperature | In a warm kitchen the charger's own heat would push the cell out of the 43 °C window, and charging would stop and start. Folded back to 0.5 A above 38 °C (lead 12.1 item 5) |
| Seam struts that need lifters in the mould | Their end faces are drawn in the mould-pull direction (vertical); the blade the air meets is unchanged (lead 12.3 item 10) |
| A painted or sprayed black seam | Baseline: the graphite body colour moulded in, with a fine matte texture on the passage walls and the struts; no paint (lead 12.3 item 11) |
| **Earlier rejections (D1 to D3)** | |
| C1/C2/C3 holes of 110 to 112 mm; the CAD's 112 mm in 270 mm glass | Break the one-third tempering rule (lead note 3a); C1's would need ≥ 336 mm glass |
| C1 spin-curled stainless collar on tempered glass | Unproven process at the weakest zone of the glass |
| C1 separator shelf through a 100 mm bore | Geometrically impossible (judges); replaced by the cartridge cap below the glass |
| Radial pleated cylinder (D1, D2) | Does not close under the R 172 dome: the sloping slot floor cuts into the pack, potting takes 20 to 30 % of an 18 mm pack, and Medium missed its pressure and noise budget (lead 9.2). Replaced by the flat mini-pleat disc |
| Hot-melt bead pleat spacers; PA hot-melt potting | Moulded combs hold the pleat spacing; the pack is potted with polyurethane or silicone rated 140 °C or more (lead 9.2) |
| Silicone check-skirt on the air-wash slot in the baseline (C4) | A thin flap in a greasy zone, unproven. The run-on handles the fan-off heat soak. Kept only as an optional experiment (lead 9.2) |
| Hand-pleated radial star for prototype cartridges | Not needed: discs are cut from an off-the-shelf mini-pleat panel (lead 9.2) |
| Catalog 7530 blower in production (C2) | Duty law gives 47 to 51 dBA at Medium; 70 °C rating; no High (P01, judges). Rev A mule and Rev B fallback only |
| 97 × 33 blower in production | Needs a Ø135 drum and about +95 g; long lead times. At about 1,174 g the lid would break the 1,120 g limit. Fallback only (D6) |
| Combi media, carbon in the pleats (C1, C2, C5) | Thick laminate chokes the pleat channels and halves the media area (model §3; judges) |
| Judges' granular carbon ring around the wheel (10 mm 6×12 at r 47 to 57) | About 75 cm² of face at 0.63 m/s; Ergun with sphericity 0.7 gives **about 63 Pa at Medium**. A useful ring needs ≥ 100 cm² of face and about +10 mm of drum height (D4) |
| Packed granular bed across the face | About 600 Pa (K06) |
| Top-loaded deep disc through the hole (C3; design judge's 78 mm × 40 mm pack) | Area capped by the hole (about 0.10 m² at a Ø92 hole), adds about 12 mm of drum height for the inlet plenum, and leaves no low-Δp place for carbon. The D4 disc loads from below, inside the Ø148 basket |
| HEPA/H13 glass | About 290 Pa at 5.3 cm/s (P02) |
| Charged PP electret as the primary particulate stage | Low Δp (P02: 16 to 33 Pa) but oil and > 70 °C discharge it to about 25 to 45 % MPPS. Kept as an F1 candidate only |
| ePTFE membrane | About 100 Pa at 5.3 cm/s and blinds with grease (P02) |
| Two consumables (C3) | User cost and complexity; single cartridge chosen |
| C3 148 × 70 mm module; pouch cell over the fan | Bigger than V1; pouch cell in the fan-off plume |
| C4 PSU dome; power-ring cells; 178 mm lens; cap as grip | BPA-based polymer on the food side; hottest cell location; hides food; no hook grip |
| C5 side "Sidecar" handle | 1.2 kg on a 436 mm lever (1.9 N·m); handle root in flue gas; tilt-capture gain unproven |
| Rear-only louvre exhaust (C2) | Directional, the user must orient it; breaks the wheel's axisymmetric back-pressure (K04 §11.3) |
| Thermostat-loop Auto | Exhaust temperature barely responds to flow (about 3.5 K per L/s), so the loop would sit at High every sear |
| User-visible Auto; D1's "Auto plus Max" scheme; the 2.5 L/s Simmer floor | Lead §3: one button, three speeds; protection runs silently instead. Simmer existed only inside Auto |
| Tilt/lift boost and the accelerometer in the baseline | Lead §3: deleted from the user interface; accelerometer optional, not in the baseline |
| Dead-front battery and filter icons | Lead 9.6: the ring's colours carry those states |
| Bulbous pebble puck with a G2 R10 shoulder; light spill onto the neck | Lead §4: floating discs with near-vertical sides and a recessed black neck |
| D1's taller module (65 mm), shallow R 210 glass and deep basket | Lead §8: food room, wider pan range and a lower silhouette |
| Fixed 7.5 L/s Boost | 257 Pa, 7,140 rpm, 9.7 W and 55.7 dBA on the D3 stack: noise and power cost with no proven use (C2 §15) |
| $49 and $69 price tiers | Lead D8. After fees and fulfilment they carry at most $6 to $17 ($49) and $19 to $30 ($69) of landed cost (K12 §10.1); no first-campaign volume lands that low |
| TP4056/DW01 modules, MT3608, XL6009 in the build | Nuisance trips at 3.0 to 3.6 A; MT3608 is about 3.6 W at 12 V (P03) |
| JST-PH pack connector | A 2 A-per-contact family (K08); the pack connector must be rated 3 A or more (lead 9.6) |
| TPE seals | Seals in LSR (lead 9.8) |
| Adhesive-bonded rim trim band | Held by a rolled edge over a moulded bead (lead 9.8) |
| 3.2 mm glass as the baseline | 3.0 mm stays the baseline. 3.2 mm is accepted if it is the glass maker's stock thickness: about 1,115 g, inside the 1,120 g limit and over the 1,100 g target (lead 12.3 item 7, which replaces the mass reason of 9.8) |
| One-shot 77 °C thermal fuse (C2) | Destroyed by one fan-off steam event; above the 35E rating (K11) |
| Firmware-only safety, or dock-switch finger protection | K11: safety must hold with the MCU erased; the fixed guard and the battery-rail switch with its hardware interlocks are used instead |
| Ø300 glass with Ø100 hole | Not needed once the cartridge loads from below; kept as the G1 fallback (D2) |

---

## 11. Closed decisions

Closed by the lead engineer (`docs/V2_lead_decisions.md`, 23 November 2026). How to read this table: one row per decision of sections 1 to 9: what was decided, what it means in this specification now, and what is still to confirm. The rulings of sections 10 to 12 follow in the next table.

| # | Decision | What it means now | Still to confirm |
|---|---|---|---|
| **D1** | Dome: tempered glass for launch. The first prototype dome is a purchased clear polycarbonate dome (fan-on use only). A moulded PPSU "Light" dome stays a later option (about 760 g complete, lead 8.6) | Rev A uses a metal basting cover for heat and the PC dome for the air tests; Rev B the PC dome; then glass samples (lead §7) | Glass samples (G1) |
| **D2** | Glass Ø280 with a Ø92 hole; two lid factories confirm in writing. Fallback Ø300 with a Ø100 hole. R 172 or a stock 62 to 68 mm-rise form (lead 8.2) | Glass RFQs in week 0; no other holes in the glass (12.2 item 6) | Written confirmation (G1) |
| **D3** | Particulate media: mechanical F9/E10-low glass | Flat sheets and cut mini-pleat discs for F1 | Gate F1: discharged efficiency per pascal |
| **D4** | Carbon: honeycomb plug in the single cartridge | 200 and 300 cpsi samples for F2 | F2 ≥ 45 % at Medium and the odour panel; if missed, back to the lead |
| **D5, 9.3** | Speeds: Low 3.0, Medium 4.0, High 6.0 L/s. Medium is a firmware set-point, tunable between 3.6 and 4.0 L/s to meet 45 dBA | Prototype firmware starts Medium at 3.65 L/s (5.3.4); if 45 dBA and the exhaust limit cannot both be met, the exhaust limit wins (lead 11.5) | The lead's ruling on the 1-D model's results, then A5 (Issue 3) |
| **D6, 9.7** | Production fan: custom 80 mm backward-curved wheel and motor from a fan OEM. Prototype fans: V1 blower and the Delta BFB1012VH (required) on the bench; Same Sky CBM-7530BF-150 in the Rev A drum; Rev B: printed 80 mm wheel on a small outrunner with a sensorless ESC, with a taller cap for the 7530 as fallback | Fan RFQ in week 0 marked provisional, re-issued with the D4 points; prototype fans in 4.4 | RFQ replies by week 4 |
| **D7, 9.5** | Cell: one protected 30Q-class 18650 in the grip head; protection rated 5 A or more (flat-top cell plus a separate 1S protection board if no protected 30Q can be bought) | Pack-house RFQ before Rev B; the heat rules of 12.1 item 5 | S1, S2 |
| **D8, 12.3 item 14** | Retail $99, launch $89, limited $79 early bird; no $49 or $69 tiers; cartridges $9.99 each, $24.99 for three | Shown beside the higher ladder ($109 / $99 / $89), which is recommended, not yet confirmed by the founder (4.3) | The founder decides the ladder |
| **Controls** (lead §3, 9.6, 11.2, 12.1 items 5 and 6) | One button (the floating cap); first press Medium; short press steps Medium → High → Low → Medium; hold 1 s off; three-segment ring; no user-visible Auto; no tilt-boost; protection automatic and silent; accelerometer optional, not in the baseline; no dead-front icons; waiting to charge shown as one white segment breathing | 5.3.4, 7.7, 8 | U1, E1 |
| **Styling** (lead §4, 8.5, 10.6, 11.1) | Floating discs: Ø123 drum on the shadow gap; Ø74 grip head (23 mm) on a recessed black Ø50 neck (10 mm); three-segment halo; frit band; tea-strainer basket; at most three bands; reads as a lid with a low knob; 133 mm above the pan rim (0.40 of the lid diameter, accepted by 11.1) | 2.4; CAD V4 renders | Render review of the CAD touch-up (12.3 item 16) |
| **Geometry** (lead 8.1 to 8.4, 10.2 item 1, 12.2 item 7) | Food room 30 mm under the drip dish and 36 to 37 mm under the flange on every pan; pans 10 to 12.5 in on one seat plane; Ø280 R 172 glass; rim r about 124 to 166 with a 5 mm brushed-stainless trim band; all-silicone fallback | Sections 3, 4 | Real pans in A2, U1 |
| **Cartridge** (lead 9.2, 10.2 item 3) | Flat mini-pleat disc with up-flow: field Ø138 in a Ø146 frame, 10 mm pleats at 2.5 mm pitch, about 0.108 m²; the frame seals on a ledge in the Ø148 basket; cap cone as the slot floor, ending in the nozzle lip; no check-skirt; prototype discs cut from a mini-pleat panel | 2.3, 3.2, 5.2, 7.3 | F1, F3 |
| **Mass** (lead 8.6, 9.8, 10.6, 12.2 item 8, 12.3 item 7) | Target 1,100 g, hard limit 1,120 g, with 3.0 mm glass as the baseline (3.2 mm accepted if it is the glass maker's stock) | 4.2, 6.5: 1,079 g [CAD V4]; about 1,090 g as built | Weigh-in (T18) |
| **Temperatures** (lead 9.4, 11.2, 12.1 item 5) | Hot-side parts rated 120 °C continuous; step up one speed above 85 °C exhaust, no rate trigger; fire trip provisional 150 °C, rate-of-rise trip armed only above 120 °C, a sensor lost above 120 °C counts as fire; no gas cooking with the fire stop enabled until A3; exhaust-sensor fault → High, red blink, the user can still switch off; cell step-up one speed above 52 °C cell, back below 48 °C (provisional); deck-board parts run at 125 °C | 1.3 R12, R13, 5.3.4, 6.3 | A3, A9, A10, S1, E1 |
| **Electronics** (lead 9.6, 12.1 item 5) | 12 white, 6 amber, 3 red halo LEDs; pack connector ≥ 3 A (not JST-PH); battery-rail switch with soft start at the head end, on the interlock net; boost, driver and current sense on a deck board in the drum; head heat ≤ 0.3 W at Medium, ≤ 0.6 W at High; MCU with 24 to 32 pins; no dead-front icons; prototype ring 24 pixels | 2.5, 5.3, 7.6 | E1; the in-head board |
| **Cost authority** (lead 9.1, replaced by 12.3 item 13) | `docs/BOM_and_cost.md` at D4: ex-works $52.79 / $40.88 / $36.34 at 1k / 5k / 10k; landed at 25 % $74.16 / $55.94 / $49.56; hard tooling about $99k; all one-time costs about $209k; prototypes $5,168 | 4.3, 4.4 | Supplier quotes |
| **Explain-it rule** (lead 8.7) | Plain labels first for everything the founder reads | 0.1, 2.3, 8 | |

**Rulings of decision-record sections 10 to 12, in short form.** How to read this table: one row per ruling, with its section number, what it says in short, and where this specification applies it. Later rulings win: 12 over 10 and 11; 12.3 is the newest.

| Ruling | What it says | Where in this spec |
|---|---|---|
| 10.1 | The final-geometry CFD found the fresh air short-circuiting into the basket (100 %) and the exhaust drawn back into the inlet (about 91 %) | 9.1 (b); Issues 1, 2 (closed) |
| 10.2 item 1 | One seat plane for all four pans; the lid stands about 133 mm above every rim | 3.2, R19, R28 |
| 10.2 items 2 to 5 | Stepped basket, wider cartridge sealed on a ledge, 2.0 mm nozzle at r 76 set by 12 ribs, clean-plenum entry ≥ 15 cm² (item 2 replaced by 12.2 item 1) | 2.3, 3.2, 5.2 |
| 10.3 | One-drum puck; inlet = the shadow gap; one outlet seam (aim replaced by 12.1 item 1); recirculation target ≤ 10 % | 2.3, 2.4, R30 |
| 10.4 | Pre-authorised fallbacks: cone inboard (taken), 1.5 mm nozzle (kept as a fallback), longer lip (not needed), hole ring in the glass (prototype only, 12.2 item 6) | 10, A11, A12 |
| 10.5 | Success criteria for the dome sweep (flushing figure replaced by 12.3 item 1) | R29, 9.1 |
| 10.6 | Render review; target 1,100 g, hard limit 1,120 g | 2.4, 4.2, R18 |
| 10.7 | Rev A timed fog test of the dome sweep; PC dome drilled with the hole ring, taped shut | A2, A11, 9.4 |
| 11.1 | 133 mm above the rim (0.40 of the lid diameter) accepted; the 0.38 rule withdrawn; no part of the centre module may grow in height | R19, 2.4 |
| 11.2 | Firmware: one step-up at 85 °C exhaust, no rate trigger; derating outranks the sensor-fault High; a sensor lost above 120 °C counts as fire | 5.3.4 |
| 11.3 | Exhaust seam 4 mm unless the CFD chooses otherwise (replaced by 12.1 item 1) | 2.3 |
| 11.4 | Cost authority at D3 (replaced by 12.3 item 13) | 4.3 |
| 11.5 | The Medium set-point is decided after the fix study and the 1-D model; the exhaust limit wins over 45 dBA | 1.2, 6.1, A5 |
| 11.6 | All documents move to D4 in one pass | This revision |
| 12.1 item 1 | Seam aimed 30° up (±3°), passage ≥ 6 mm, 13.0 to 14.0 cm² net, sharp 1.5 mm lower lip, struts recessed and dark | 2.3, 3.2 |
| 12.1 item 2 | Fresh-air inlet = the open shadow gap; R3 rounds inside; path ≥ 17 cm² | 2.3, 3.3 |
| 12.1 item 3 | Design basis for every temperature: fresh air at about 37 °C at Medium in a 25 °C room | 6.3 |
| 12.1 item 4 | Gas hobs not validated: "simulated for induction, ceramic and electric hobs only" until the Rev A gas test | 0.1, R32, 6.3, 8, A10 |
| 12.1 item 5 | Battery stays in the head; power stage on the deck board; flex carries the battery rail; head heat ≤ 0.3 / 0.6 W; cell step-up at 52 °C (back at 48 °C); rule S1 restated; charge fold-back above 38 °C; (a) switch at the head end; (b) filter-due High accepted at about 0.7 W; (c) 125 °C deck-board parts tracked; (d) charge time up to about 6 h accepted; (e) prototype 8 h charge limit accepted; (f) S1 at Low only with the step-up | 2.5, 5.3, 7.6, R13, R17, R31, S1, S5 |
| 12.1 item 6 | Waiting to charge: one white segment breathing, starts by itself, never red (prototype without CE excepted) | 5.3.4, 8 |
| 12.1 item 7 | Rev A additions: seam smoke test with a thermocouple in the inlet gap, 15° and 30° inserts, 20-minute sear log | A7, A8, A9 |
| 12.2 item 1 | Basket: drum Ø148, flange r 50 to 74 falling 1 mm outward, cone r 50 to 41 at 38°, dish Ø82 | 2.3, 3.2, 5.2 |
| 12.2 item 2 | Perforation R1.5 T2.0, 5 rows, 717 holes, 12.67 cm² (13.0 cm² target waived); mesh sleeve inside | 3.2, 3.3, 5.2 |
| 12.2 item 3 | Sheet 0.35 mm 304 | 3.2, 4.1 |
| 12.2 item 4 | Nozzle unchanged at 2.0 mm; the 1.5 mm nozzle is the first fallback | 2.3, A12 |
| 12.2 item 5 | Criteria restated (flushing figure replaced by 12.3 item 1); fume at the glass ≤ 0.1; jet attached to r 115 or beyond | R29, 9.1 |
| 12.2 item 6 | No hole ring in the production glass | 2.1, 10, A11 |
| 12.2 item 7 | Food room 30 mm under the dish, 36 to 37 mm under the flange | 0.1, 3.2, R20 |
| 12.2 item 8 | Mass as built 1,079 g (all-silicone 1,069 g) | 4.2, 6.5 |
| 12.2 item 9 | Tracked: guard to carbon 1.25 mm; cone open area; seam 4.55 mm, 13.48 cm² | 11.1, Issue 37 |
| 12.2 item 10 | CAD V4 as built governs every dimension, area and mass | 3, Basis |
| 12.2 item 11 | Status: finer mesh and Low keep the glass washed | 9.1 |
| 12.3 item 1 | Humidity criterion: dome dew point ≤ 60 °C at Medium (target), ≤ 65 °C at any speed (limit), glass margin ≥ 5 K; flushing reported, not pass/fail; 2 L/s withdrawn | R29, 6.3, 9.1 |
| 12.3 item 2 | Fog test (A2): 90 % clear within 8 s passes, more than 9 s fails, 8 to 9 s repeat three times | A2 |
| 12.3 items 3 and 4 | Pass numbers of the seam smoke test (A7, plus a 20 K backstop) and the gas-hob test (A10, plus the 60 °C inlet-gap rule) | A7, A10 |
| 12.3 item 5 | Pressure wording: 85.1 Pa is room to the foot of the chimney, 97.9 Pa to the top of the carbon; the nozzle costs about 11 Pa; R2 restated when the model lands | R2, 6.1 |
| 12.3 item 6 | Trim band 0.3 × 5 mm at r 157.4 to 162.4, about 12 g | 2.4, 3.2, 4.1 |
| 12.3 item 7 | 3.0 mm glass baseline; 3.2 mm accepted if it is the stock thickness (about 1,115 g) | 4.2, 4.4, 6.5, 10 |
| 12.3 item 8 | Condensate: no drip edge; nothing that has passed the filter or collected in the basket drips into the pan | 7.5, 8 |
| 12.3 item 9 | Pack feed: the ±15 % uniformity criterion withdrawn; F3 watches the loading pattern | 5.2, F3 |
| 12.3 items 10 and 11 | Strut end faces drawn vertical (no lifters); seam finish: graphite moulded in, fine matte texture, no paint (cost allowances kept) | 2.4, 3.2, 4.1, 4.3 |
| 12.3 item 12 | Basket holes: quote both routes (cut after forming, flat blank perforated before forming); limits open area ≥ 12.0 cm², no hole longer than 2.0 mm, no burr on the food side | 0.4, 4.1 |
| 12.3 item 13 | Cost authority: `docs/BOM_and_cost.md` at D4 | 4.3 |
| 12.3 item 14 | Both price ladders shown; the higher one recommended, not yet confirmed by the founder | 0.3, R26, 4.3 |
| 12.3 item 15 | No control build of the D3 basket in the baseline plan (an option, about $45) | 4.4 |
| 12.3 item 16 | CAD touch-up in progress: labels, the deck board as a body outside the mass total, strut ends; gaskets, locking tab and sensor bead tracked | 11.1, Appendix B, Issue 36 |
| 12.3 item 17 | Requests to the CFD review (head-pocket temperatures with coupled exhausts; which checks ran on which cone; the 99.5 % correction) | 9.1 (not a spec change) |

**Targets that stay (lead §5 as amended by 8 to 12):** about 60 mm above the glass; complete lid ≤ 1,100 g target and 1,120 g hard limit with 3.0 mm glass; Medium ≤ 45 dBA at 1 m (to be measured; the exhaust limit wins, 11.5); temperatures per lead 9.4 (lead §5 says "9.3", Issue 20).

**Rules for every document (lead §6, as amended by 9.2 and 12.1 item 4):** performance figures are estimates until measured; smoke filtration is quoted as about 65 to 85 % of smoke mass per pass and odour as about half per pass, never "eliminates"; the check-skirt is no longer in the baseline and is tested only as an optional experiment; every part or price is marked web-confirmed, recalled or unverified; "simulated for induction, ceramic and electric hobs only" until the Rev A gas test; no V2 specifics in public before the provisional filing.

**Still open.**
- **The D4 numbers still to come:** a cartridge life (the 1-D model reports none) and the coupled CFD report with the temperatures inside the lid (Issue 31); the warm make-up air and the 75 °C exhaust limit (Issue 39).
- **Gas hobs** not validated (Issue 30).
- **Rule S1 at Low** passes only with the step-up, with about 3 K to spare (Issue 38).
- **Deck-board parts** rated for 125 °C, none confirmed (Issue 40).
- **Medium set-point** between 3.6 and 4.0 L/s, and the restated R2: the lead rules on the 1-D model's results; A5 measures (Issue 3).
- **Firmware** never compiled for the XIAO board (Issue 41); the guardian's "rising fast" number and the run-on / guardian alternation (Issue 19).
- **Battery access**: service top cap to be confirmed (Issue 12).
- **Rim** finish: trim band baseline, all-silicone fallback; the founder likes both.
- **Price ladder**: the founder decides (4.3).
- **Patent:** the attorney's read of US 12,185,869 B2 and the provisional filing.
- The tracked items of 11.1 and the other open items in "Issues found in the spec".

### 11.1 Tracked open items (lead 9.8, 12.1 item 5 (c), 12.2 item 9, 12.3 item 16)

To be resolved in CAD and with suppliers, not hidden. How to read this table: one row per tracked item, its requirement and where it stands in D4.

| Item | Requirement | Status in D4 |
|---|---|---|
| Glass gaskets | 1.5 to 2 mm thick to take glass waviness (lead 9.8) | Specified (7.1, 4.1). CAD V4 still draws 1.2 mm; the thicker gaskets add 2 to 6 g (lead 12.3 item 16) |
| Hub-to-glass slip torque | ≥ 3 N·m, with a locking tab on the nut | Requirement in 7.1, R22 and S4; the tab is not drawn in CAD V4 (lead 12.3 item 16) |
| Wheel-to-bellmouth running gap | ≥ 1 mm allowing for grommet sag | 1.09 mm nominal in CAD V4; the sag allowance is still to be checked |
| Basket finish | Order: bead-blast, weld, electropolish, passivate | In 4.1 and the stamping RFQ (0.4) |
| Basket perforation route | Both routes quoted; open area ≥ 12.0 cm² after forming, no hole longer than 2.0 mm, no burr on the food side (lead 12.3 item 12) | RFQ in 0.4; chosen on quotes and samples; the costed baseline is "cut after forming" |
| Seals | Liquid silicone rubber, not TPE | 4.1, 7.4 |
| Rim trim band | 0.3 × 5 mm at r 157.4 to 162.4, held by a rolled edge over a moulded bead, no adhesive (lead 9.8, 12.3 item 6) | 2.4, 3.2, 4.1; S4 |
| Light guide | Material and flammability class | Open (Issue 13) |
| Cartridge frame | Must it be flame-retardant, or metal? | Open: ask the filter OEM and the test lab (Issue 13) |
| Glass thickness | 3.0 mm baseline; 3.2 mm accepted if it is the stock thickness (lead 12.3 item 7) | 3.0 mm; 3.2 mm about 1,115 g |
| Guard to carbon | 3 mm asked; 1.25 mm as built (lead 12.2 item 9) | Tracked (Issue 37) |
| Exhaust sensor bead | Under the guard, 5 to 10 mm from the boost's heat | Not drawn in CAD V4 (lead 12.3 item 16; Issue 37) |
| Perforated-cone open area | 13.0 cm² target waived; 12.67 cm² accepted (lead 12.2 item 2) | Closed by the ruling; the 1-D model adds the real holes |
| Clean-air seam | 4.0 to 4.8 mm on the face, 13.0 to 14.0 cm² net (lead 12.1 item 1) | 4.55 mm and 13.48 cm² in CAD V4: inside the ruling |
| Deck-board parts | Run at 125 °C ambient (lead 12.1 item 5 (c)) | None confirmed (Issue 40); RFQ in 0.4 |
| Deck board and flex in CAD | Added as bodies with an interference check, outside the mass total (lead 12.3 item 16) | CAD touch-up in progress |
| Strut ends | Drawn in the mould-pull direction (lead 12.3 item 10) | CAD touch-up in progress; lifter allowance kept in the cost model until a moulder confirms |

---

## Appendix A. Numeric corrections carried into this specification

How to read this table: one row per error found in a source (a concept, a report, the decision record, an earlier revision of this document or a tool output) and how this specification treats it. The rows down to "Lead basis" were found for D1 to D3; the rows marked D4 were found in this revision.

| Source | Error found (judges, audits, this work) | Treatment here |
|---|---|---|
| C1 | 112 mm hole in 276 mm glass (40.6 %); shelf cannot pass a 100 mm bore; media velocity quoted cold (8.3 instead of 9.5 cm/s); combi channels about 0.85 mm (+25 Pa); "70 to 85 % at 0.3 µm" is a charged figure; 0.060 m² gives 11 to 22 cooks; 10.6 W Boost trips TP4056; 6.7 (not 7 to 8) cooks with reserve; 43 dBA needs ≥ 3 dB unverified credit; pill handle cannot hold 18650 + PCB; rim 1.4 cm² is about 144 g, not 75 g; BOM omits contract-manufacturer overhead | Hole 92/280; cartridge from below; all flows carried as hot volume (5.10 L/s at the fan at Medium 4.0 in D4, 1-D model); pleat-channel loss modelled; discharged efficiency only; worst cell current carried with ≥ 5 A protection; reserve counted; noise with no credit; Ø74 grip head; rim mass from CAD; overhead in the cost model (`docs/BOM_and_cost.md`) |
| C2 | 7530 noise basis 2 to 6 dB low; blower $3.30 too low; 70 °C blower in 68 to 100 °C exhaust; 110 mm hole; floor ports 13.5 cm² gross (about 10 cm² net); 4 L/s exhaust 68 to 78 °C, not 65 to 70 °C; mass 1,106 g; basket $1.00 too low; TP4056 trips at Max; one-shot 77 °C cut-off | Custom fan; catalog blower as mule only; hot-side parts rated 120 °C (lead 9.4); hole 92/280; areas net of ribs and posts; exhaust from the budget (D4: 71.9 °C at 4 L/s, 1-D model, 6.3); mass from CAD; protected cell; resettable TCO |
| C3 | 30 % rim leak (real 1 to 5 %); 42 dBA needs −4.8 dB credit; pouch at 1C asked for 3.3 A; Auto to Boost at 72 °C conflicts with fire safety; exhaust about 2 mm above the intake; micro-perforated moulded grille not mouldable | Rim seepage about 0.1 L/s; no credit; 18650 with ≥ 5 A protection; separate fire-stop logic; outlet seam 18 mm above the inlet (CAD V4); no grille (seam + struts) |
| C4 | BOM sums to $36.9; Ergun with sphericity 0.7 gives about 80 Pa, not 49; 6 mm wheel-to-ring gap (0.075 D); PSU is BPA-based; cell estimates ignore radiation; hand-pleating E11 at 2.5 mm not realistic | Sphericity included in all Ergun checks; vaneless gap ≥ 0.15 D (0.22 D in CAD V4); PPSU only; prototype discs cut from a mini-pleat panel, OEM samples for Rev B |
| C5 | Pleat channels about 0.6 mm (not 1.4); combi over-pleated (0.055 to 0.06 m², not 0.086); 43 dBA needs a −7 dB credit; charged efficiency quoted | Channel model; no combi media; no credit; discharged efficiency |
| Judges | Radial cylinder "OD 110 × ID 60 × 30 ≈ 0.13 m²": about 0.09 to 0.10 m² at 2.5 mm ID pitch | Re-sized: D1 OD 124 / ID 62 / 26 mm = 0.118 m²; D2 OD 140 / ID 62 / 18 mm = 0.103 m² net; D3 a flat disc of 0.099 m² net; D4 the Ø138 disc, 0.108 m² net |
| Judges | Carbon ring at r 47 to 57 "around the wheel" | About 63 Pa at Medium (Ergun); rejected (section 10, D4) |
| K06 | H13 electret "90 to 150 Pa": charged meltblown is 16 to 33 Pa (P02) | Charged media kept as an F1 candidate, rated on discharged efficiency |
| K08 | MT3608 "4 to 5 W at 12 V" is really about 3.6 W; TPS61022 limit is 6.5 A valley | Not used / sized from 6.5 A |
| P01 | BFB0712HH shut-off 248 Pa should be 243 Pa | 243 Pa used |
| P04 | SendCutSend's thinnest 304 is 0.76 mm | Prototype basket at 0.76 mm; production 0.35 mm stamped |
| CFD | Rim lift 0.75 mm gives 27 to 32 % rim inflow (realistic is 2 to 6 %) | Rim seepage about 0.1 L/s; CFD-1 with a sealed rim |
| CFD (D2) | D1 quoted "100 % capture" as a product-level CFD result and a jet that "turns across the food" | "No escape through any opening" with its conditions; in the fix study the fresh air turns in about 30 mm above the pan floor (2.3, 9.1) |
| CFD review (23 Nov) | The original CFD runs had an unconverged energy equation: face temperatures 2 to 5 K high, heat into the air 7 to 9 % high, the "6 mm slot doubles glass fume" finding wrong | 9.1 uses the reviewed numbers; every D3 budget uses the reviewed heat pick-up |
| D2 budgets (1-D model reconciliation) | Pre-review heat fit; the steam counted inside the flow in the humidity call (dew point 1 to 1.4 K high) and its heat left out; the clean pleat-channel factor kept at media ×2 (39 against 23 Pa at Medium); a fixed ×1.25 make-up factor | D3 script: reviewed heat with the steam in the energy balance; exact dry-air / vapour bookkeeping; channel factor recomputed for the loaded media; CFD-derived factor 1.315 |
| Lead 9.2 | "About 0.10 m² of media" | D3: 0.110 m² gross by the disc formula, 0.099 m² net at 90 % usable (assumed). D4: Ø138 field, 0.121 m² gross, 0.108 m² net (CAD V4 models 1,082 cm²) |
| Lead 9.2 | "Exit gap under the glass about 4 mm at r 74" with the cone ending at z −17.5 | D3: 3.7 mm as drawn. D4: the cone ends at z −17.9, so the slot is 4.1 mm deep just upstream of the 2.0 mm nozzle (lead 10.2 item 4; CAD V4) |
| Lead 9.2 | "3.6 mm annular gap between basket wall and filter frame" | D3: about 2.9 mm clear of the flame-trap sleeve. D4: no such gap; the frame seals on the ledge ring (lead 10.2 item 3) |
| Lead basis | "≤ $25 to 28 landed" at $79 to 89 | Not reachable at 1 to 5k units; re-stated as a 10k post-cost-down ex-works target ≤ $28.5 (R25); `docs/BOM_and_cost.md` D4 gets $33.19 |
| D4: lead 12.2 (summary), CFD metric names | "Room to fan inlet 85 Pa" | 85.1 Pa is from the room to the foot of the chimney, below the carbon; 97.9 Pa to the top of the carbon (lead 12.3 item 5). The guard, fan inlet, collector and seam come on top (6.1) |
| D4: lead 10.2 item 4 | The nozzle costs "about 9 Pa" of fan pressure at Medium | About 11 Pa of dome suction in the fix study (22.8 Pa against 11.2 Pa without it; lead 12.3 item 5) |
| D4: lead 8.4; D3 4.1 | Trim band "about 18 to 20 mm wide", 45 g in D3 | 0.3 × 5 mm at r 157.4 to 162.4, about 12 g, as built after the render review (CAD V4; lead 12.3 item 6) |
| D4: lead 9.8; D3 10, 11.1 | "3.2 mm glass with the trim band would exceed the mass limit"; D3 gave 1,134 g | About 1,115 g with the 5 mm band: over the 1,100 g target, inside the 1,120 g limit; 3.2 mm is accepted if it is the glass maker's stock thickness (lead 12.3 item 7) |
| D4: lead 10.5, 12.2 item 5 | Dome flushing ≥ 2 L/s, then ≥ 1.8 L/s, as a pass/fail number | Withdrawn: the dome dew point is the criterion (≤ 60 °C at Medium, ≤ 65 °C at any speed; lead 12.3 item 1). The chosen basket flushes 1.79 L/s, about 1.70 L/s on the finer mesh (est.) |
| D4: D3 6.3 | "Dew point of the dome air 47 °C at Medium" on a well-mixed assumption | That is the exhaust dew point (47.1 °C in the CFD). The dome is not well mixed: its mean dew point is 57.8 °C at Medium (6.3) |
| D4: D3 9.3 and the first D4 draft of A2 | Fog test pass "90 % clear within 1.28 s per litre" (from 1.8 L/s, well mixed); the D3 build plan used 1.15 s per litre (2 L/s) | Lead 12.3 item 2: 90 % clear within 8 s passes, more than 9 s fails, on a hot pan at Medium; the simulation predicts about 6.5 s for the 4.9 L dome; a cold-pan run has no pass number |
| D4: D3 9.2 (CFD-7) | Pack face flow "uniform to ±15 %" | Withdrawn (lead 12.3 item 9): 0.71 to 1.42 × the mean is a low face velocity for this media; F3 watches the loading pattern |
| D4: `interior_results.md`, criteria table | "100 %" of the fresh air passes r 120 or goes below the dish | 99.5 % (the detailed table and the metrics; lead 12.3 item 17) |
| D4: CAD V4 labels (`mass_table.json`, `parts.json`) | Honeycomb "66 × 20.25"; "6 thin struts"; seals G4 and G5 "TPE / LSR 2K"; top land "(icons)"; hole frit band "12 mm" | 66 × 22 mm; 4 struts; LSR; no icons; 20 mm (r 46 to 66), from the parameters and checks. Being corrected in the CAD touch-up (lead 12.3 item 16; Issue 36) |
| D4: D3 5.1 | Bellmouth "R6 lip, 2.5 mm overlap" | R5 lip (CAD V4) |
| D4: D3 5.1, 6.2 | "8 struts" and the blade-strut modes they gave | 4 struts (CAD V4); the lowest blade-strut mode is now \|m\| = 1 *(est.; Issue 46)* |
| D4: D3 sizing | Impeller eye 21.2 cm² | 13.19 cm² net of the motor's hub cup (CAD V4): the fan-inlet loss will grow (6.1) |
| D4: lead 10.2 item 2 | Perforated cone "about 31 cm² gross" and a 13.0 cm² open target | 32.6 cm² gross (wide cone) and 12.67 cm² open; the target is waived (lead 12.2 item 2) |
| D4: D3 4.4, 10 | 97 × 33 blower "at 1,098 g breaks the 1,100 g limit" | About 1,174 g (1,079 g + about 95 g) against the 1,120 g limit |
| D4: D3 4.4 | PC-dome safety quoted the failed geometry's glass (103 °C mean, 118 °C maximum) | The coupled fix CFD's 60 / 87 °C at Medium with the warm make-up air (52 / 83 °C in the 25 °C comparison run); the 180 °C first run and the 110 °C stop stay (4.4) |
| D4: D3 5.3.1 | The cell "stays in the coolest place, the grip head (K09: never above 46 °C on electric)" | The head sits in a pocket of warm air (about 47 °C at Medium, 54 °C at Low in still air); hence the cell step-up and rule S1 (lead 12.1 item 5) |
| D4: `docs/BOM_and_cost.md` section 11 item 2 | The struts lean 30°, so they would need four lifters | Their end faces are drawn in the mould-pull direction; no lifters (lead 12.3 item 10); the allowance stays in the cost model until a moulder confirms |

## Appendix B. Inputs used, method notes, CAD tracked items

**Inputs read for D4.**
- `docs/V2_lead_decisions.md` (binding, sections 1 to 12; 12.3 is the newest).
- CAD V4 as built: `cad/PARAMS_v4.md` (with its open items and the supplier notes for the basket), `cad/out_v4/checks.txt` and `checks.json`, `mass_table.json`, `parts.json`, `params_used.json`, `section_profiles.json`, and the renders in `cad/renders/` (`v4_section.png`, `v4_exploded.png` and the others).
- The airflow fix study: `analysis/cfd/fix/exterior_results.md` and `.json`, `exterior_geometry.json`, `interior_results.md` and `.json`, `winner_geometry.json`, the case metrics `cases/fix_int_*/metrics.json` and the hand checks `cases/_interior_hand_checks.json`. The failed final-geometry runs `analysis/cfd/final/final_results.md`, for the record.
- `docs/electronics.md` revision 3, `firmware/panhalo_proto/panhalo_proto.ino` version 0.4 and `firmware/host_test/`; `docs/_d4_notes_electronics.md`.
- `docs/BOM_and_cost.md` at D4 and `docs/_d4_pending/cost_canonical.json` (the canonical D4 cost numbers).
- The D3 specification (`docs/archive/V2_design_spec_D3.md`) and `analysis/spec_v2/v3_spec_results.json` (the D3 budgets).
- Research R01, R02; K03, K04, K06, K08, K09, K10, K11, K12, K14 (sections cited); P01 to P04.

**Landed while D4 was written.** The 1-D model re-run (`analysis/model/results/v2_fix.md`, `v2_fix.json` and `page_data.json`, 16:23 on 23 November): its values replace the D3 values for pressure, fan speed, power, noise, runtime, cooks per charge, the carbon single pass and the exhaust temperature (regenerated at 16:44 with the same values). The case metrics of the coupled fix-CFD runs at Low and Medium (`analysis/cfd/fix/cases/fix_cpl_Q3` and `fix_cpl_Q4`, 16:05; quoted in `v2_fix.json`): their temperatures inside the lid replace the 25 °C comparison values in 0.2, 4.4, 6.3 and 9.1. **Not yet available:** the coupled final CFD report (`analysis/cfd/fix/fix_final.md`) with High, the 10 in pan and the 260 °C pan, and a D4 cartridge-life estimate; every value that waits for them carries the marker `[pending D4 model]`, and the register is `docs/_d4_pending/specB_register.md`. Research reports K05, K07, K13, R04, R06 and R07 are still not available.

**Sizing script: `analysis/spec_v2/v4_spec_sizing.py`** (results in `v4_spec_results.json` next to it).
- It reads CAD V4 (`params_used.json`, `checks.json`, `mass_table.json`) and the fix-study results, and recomputes the glass geometry, the slot heights, every area and mean air speed of 3.3 at 3 / 3.65 / 4 / 6 L/s on the room-air basis, the food room and pan fit of 3.2, and the masses by part number of 4.1 and 4.2. It copies the CFD fix numbers quoted in 6.1, 6.3 and 9.1 from the case metrics.
- 65 consistency checks against CAD V4, all passing.
- `--check` also lints this specification: it fails on any D3 leftover outside the history sections (Appendix A's D1 to D3 rows, Appendix C, Appendix D, the revision notes, the rejected alternatives of section 10 and lines that name an old value as history), on a malformed table, on an internal reference to a section, issue, test or requirement that does not exist, and on a mismatch between the pending markers in this file and the register.
- It does not compute pressure, noise, power, runtime or temperatures.

**The 1-D model re-run (`analysis/model/results/v2_fix.md`, `v2_fix.json`).** The source of every pressure, fan speed, power, noise, runtime, cooks-per-charge, carbon and exhaust value of sections 1.2, 1.3, 4.4, 5.1, 5.2, 5.3.4 and 6. In short (its own report gives the detail): the reviewed 1-D model (`analysis/model/v2_final.py`) with `data/v2_fix.json`, the CAD V4 areas of lead 12.2 item 10, the make-up air of the exterior study (41.0 / 36.7 / 32.5 °C), the heat pick-up of the coupled fix-CFD runs, a calibration factor of 1.33 on the fresh-air losses the CFD resolves and a fitted K 1.73 at the chimney mouth; the real cone holes and the mesh over the holed band (Idelchik); the net media from CAD's 1,082 cm² less a potting band and the comb teeth (0.102 m²; Issue 48); K04's 82 mm fan target curve scaled to 80 mm with 24 % wire-to-air efficiency; noise by the K04 duty law minus 3 dB, about ±4 dB; speed caps by this document's rule (90 % of the set-point at media ×2).

**Method notes for 6.1.** The element rows are the model's (`v2_fix.json`, breakdown at Low, Medium and High). The CFD column takes the fix-study case metrics of the chosen basket at Medium (`fix_int_step50w`) and of the narrow cone at Low (`fix_int_step50_Q3`): the surface-averaged pressures of the dome, inside and outside the cone, the dirty plenum, the clean plenum, the foot of the chimney and the top of the carbon. The CFD lumps the inlet gap, the under-deck channel, the turn into the annulus and the nut posts into one entry loss (K 0.94 on the annulus velocity, 4.6 Pa at Medium).

**The D3 budgets.** The values still marked as pending (cartridge life, the hard cook) and the D3 comparison columns of 6 come from `analysis/spec_v2/v3_spec_sizing.py` on the D3 geometry (results in `v3_spec_results.json`; method notes in Appendix B of `docs/archive/V2_design_spec_D3.md`).

**CAD V4 tracked items.** How to read this table: where CAD V4 as built differs from this specification or is incomplete, and what follows.

| Item | Specification | CAD V4 | What follows |
|---|---|---|---|
| Glass gaskets G1, G2 | 1.5 to 2 mm (lead 9.8) | 1.2 mm | Tracked; +2 to 6 g (lead 12.3 item 16) |
| Locking tab on the nut | Required (lead 9.8) | Not drawn | Tracked (lead 12.3 item 16) |
| Guard to carbon | 3 mm | 1.25 mm | Tracked (lead 12.2 item 9; Issue 37) |
| Exhaust sensor bead | Under the guard, 5 to 10 mm from the boost | Not drawn | Tracked (lead 12.3 item 16; Issue 37) |
| Guard to blade leading edges | 4.5 mm (D2) | 3.80 mm | Accepted: 3.8 mm meets ISO 13857 for holes of 4 mm or less (K11) |
| Finger clearance under the head | 12 to 14 mm (K14) | 10.1 to 10.2 mm | Heights kept (lead 11.1); U1 (Issue 16) |
| Hub sleeve inner bottom round | R4 | R2.4 (the wall is only 2.75 mm) | Accepted deviation (`cad/PARAMS_v4.md`) |
| Bayonet ramps, notches and detents | 7.2, 7.3 | Plain L-slots and hooks | Tool details for the drawings |
| Perforated-cone open area | 13.0 cm² target | 12.67 cm² (shown OPEN in `checks.txt`) | Waived by lead 12.2 item 2 |
| Deck board and flex | `docs/electronics.md` B6 | Not yet bodies | Being added with an interference check, outside the mass total (lead 12.3 item 16) |
| Seam strut ends | Drawn in the mould-pull direction (lead 12.3 item 10) | Leaning struts as first drawn | Being changed in the touch-up |
| Part labels in `mass_table.json` and `parts.json` | Honeycomb 66 × 22, 4 struts, LSR seals, 20 mm frit at the hole, no icons | Stale labels | Being corrected (Issue 36); masses unaffected |

**CAD touch-up of lead 12.3 item 16 (in progress).** Labels corrected (honeycomb 66 × 22, four struts, LSR seals, the 20 mm frit band at the hole, no icons on the top cap); the deck board of `docs/electronics.md` B6 added as a body with an interference check and reported outside the mass total; the strut ends drawn in the mould-pull direction. The gaskets stay 1.2 mm in CAD with the 1.5 to 2 mm open item tracked; the nut's locking tab and the exhaust sensor bead are tracked as not drawn. No dimension that this document quotes changes, and the complete-lid mass stays 1,079 g by CAD (about 1,090 g expected as built with the deck board and the thicker gaskets).

## Appendix C. Changes from D2 to D3

**Key numbers, D1 → D2 → D3** (all estimates). How to read this table: one row per quantity as it stood in each revision (history, unchanged since D3).

| Quantity | D1 | D2 | D3 |
|---|---|---|---|
| Height above the glass | 65 mm | about 60 mm | about 60 mm |
| Glass | R 210, 48 mm rise, 479 g | R 172, 66 mm rise, 533 g | R 172, 66 mm rise, 541 g with frit [CAD v3] |
| Lid diameter | 312 mm | about 330 mm | about 330 mm (332 [CAD v3]) |
| Pans | 26 / 28 / 30 cm | 10 / 11 / 12 / 12.5 in | 10 / 11 / 12 / 12.5 in |
| Basket / pack | Ø128.8; radial OD 124 × 26 mm, 0.118 m² | Ø145; radial OD 140 × 18 mm, 0.103 m² net | Ø148; **flat mini-pleat** Ø132 × 10 mm, up-flow, 0.099 m² net |
| Food headroom on the smallest pan | Basket 0.2 mm below the rim plane | Tray 30 mm above it | Tray 30.0 mm above it (37.0 to 37.9 mm on the larger pans) |
| Check-skirt | Experimental | Experimental | Removed from the baseline |
| Complete lid | 944 g | 1,078 g (allocation) | 1,098 g [CAD v3] |
| Medium system pressure / dome | 94 / −14.0 Pa | 109 / −13.5 Pa | 113 / −12.9 Pa at 4.0 L/s; 101 / −10.8 Pa at 3.65 L/s |
| Low / Medium / High rpm | 3,650 / 4,330 / 5,670 | 3,850 / 4,550 / 5,900 | 3,830 / 4,580 (4,320 at 3.65) / 6,050 |
| Low / Medium / High fan power | 1.28 / 2.13 / 4.70 W | 1.48 / 2.45 / 5.37 W | 1.45 / 2.50 (2.10) / 5.85 W |
| Low / Medium / High noise | 41.0 / 44.6 / 50.2 dBA | 42.3 / 45.9 / 51.4 dBA | 42.2 / 46.1 (44.9) / 52.2 dBA, ±4 dB |
| Medium speed cap; noise at "filter due" | 4,800 rpm; 47.3 dBA | 5,150 rpm; 48.9 dBA | 4,690 rpm for 3.65 L/s; 46.8 dBA |
| Exhaust at Medium, 230 °C pan | 74 °C | 70 °C (reviewed) / 74 °C (budget basis) | 73 °C at 4.0 L/s; 75 °C at 3.65 L/s |
| Cooks per charge (new / end of life) | 10.4 / 7.9 | 9.1 / 6.9 | 9.7 / 7.4 at 3.65 L/s; 8.9 / 6.7 at 4.0 L/s |
| Continuous Medium | 3.0 h | 2.6 h | 3.1 h at 3.65 L/s; 2.6 h at 4.0 L/s |
| Particulate life | 20 to 40 cooks | 19 to 39 cooks | 19 to 37 cooks |
| Fire stop | 140 °C; rate trip above 100 °C | 140 °C; rate trip above 100 °C | 150 °C; rate trip armed above 120 °C (provisional) |
| Cell discharge stop | 70 °C | 70 °C | 65 °C |
| Ex-works at 1k / 10k | $46 / $32 (D1 BOM) | $46 / $32 (D1 BOM) | $49.3 / $33.6 (`docs/BOM_and_cost.md`, D3 parts) |
| Air-wash short circuit into the band (CFD) | none (older CFD) | not run | 100 % in the final-geometry CFD (section-8 basket); D3 entry not run |
| Exhaust drawn back into the fresh-air gap (CFD) | not run | not run | 90.6 % (72.7 % before the CFD review) |

**Where the text changed.** How to read this table: one row per part of the document, what D3 changed there and which ruling drove it (history, unchanged since D3).

| Where | Change | Driven by |
|---|---|---|
| Header, 0 | Revision D3; basis (CAD v3, cost authority, final-geometry CFD); what to do now (air-wash short circuit first, Medium set-point, filter-OEM RFQ for the flat disc, the Delta blower, the three CAD details); plain-words fume path for the flat disc; headline table re-run; cost from `docs/BOM_and_cost.md` | Lead §8, §9 |
| 1.1 to 1.4 | Parts table (basket hooks onto the cap; no skirt); Medium set-point; every requirement re-estimated; R2 re-based on the 45 dBA pressure; R29 (short circuit) and R30 (recirculation) added from the final-geometry CFD; R12, R13, R22 to R24, R27 from lead 9.4 to 9.8; R25 from `docs/BOM_and_cost.md` | Lead 9.1 to 9.8 |
| 2.1 to 2.4 | Half-section and fume path rewritten for the flat mini-pleat disc (band, down-gap, dirty plenum, up through the media, wedge clean plenum, chimney and honeycomb); fan-off without the skirt; Ø148 basket; no icons; rolled-edge trim band | Lead 9.2, 9.6, 9.8 |
| 3 | Glass table at r 74; stack-up rows for the cap, frame, pack, potting, down-gap, plenum, basket and tray; gaskets 1.5 to 2 mm; running gap ≥ 1 mm; headroom per pan from CAD v3; velocity table re-run | Lead 9.2, 9.8; CAD v3 |
| 4.1, 4.2 | Masses from CAD v3; price columns removed (cost authority); LSR seals; basket finish order; cell, connector, LED and MCU lines | Lead 9.1, 9.5, 9.6, 9.8 |
| 4.3 | The spec's own roll-up replaced by a summary of `docs/BOM_and_cost.md` | Lead 9.1 |
| 4.4 | Fans per lead 9.7 (Delta required; Rev B outrunner wheel, taller 7530 cap as fallback); cartridges cut from a mini-pleat panel; Ø148 basket; tethered Rev B electronics; 12.5 in rim ring; flat-top 30Q with a protection board; 55 °C abort; 24-pixel ring; budget from `docs/BOM_and_cost.md` | Lead 9.2, 9.5 to 9.7 |
| 5.1 | Operating points re-run; RFQ points at the D3 duty; noise point at the set-point; running gap | Lead 9.3, 9.8 |
| 5.2 | Stage 2 rewritten for the flat disc; U-turn; potting seal; life re-scaled; G5 on the cap skirt | Lead 9.2 |
| 5.3 | Load switch; ≥ 3 A connector; 24- to 32-pin MCU; red LEDs; no icons; cell limits; fire-trip levels; sensor-fault rule; speed cap 4,690 rpm | Lead 9.4 to 9.6 |
| 6.1 to 6.4 | Budgets re-run with the D3 script on the reviewed heat pickup; the final-geometry CFD's dome state added beside the design intent; sensitivity table of cheap levers; model cross-check; gas paragraph against the 120 °C rating and the fire-trip arming | Lead 9.2 to 9.4 |
| 7 | Gaskets, slip torque, seal schedule in LSR without G6, cartridge-basket hook, drip path for up-flow, battery access, halo LEDs | Lead 9.2, 9.5, 9.6, 9.8 |
| 8 | User flow for the basket hook and the ring-only states | Lead 9.2, 9.6 |
| 9 | CFD table for D3; the final-geometry results (short circuit, recirculation, dome state) and lead 9.2; CFD-7 added; tests updated (F0 with the Delta, F1 pack and path limits, A3 gas rule, A5 set-point, S2 without the skirt, S4 slip torque, E1 sensor fault and true off); schedule | Lead 9.2 to 9.7 |
| 10, 11 | Rows added for the radial cylinder, skirt, icons, connector, seals, trim adhesive, 3.2 mm glass; closed-decisions table extended to section 9; tracked open items (11.1) | Lead §9 |
| Issues | Rewritten for D3 | This work |

## Appendix D. Changes from D3 to D4

How to read this table: one row per change between revision D3 (`docs/archive/V2_design_spec_D3.md`) and this revision: what changed, the D3 state, the D4 state, why, and the source. Part numbers are those of 4.1: every D3 number still names the same part, none is withdrawn or reused, and the one new part takes number 19.

| What | D3 | D4 | Why | Source |
|---|---|---|---|---|
| Basis | Decision record 1 to 9; CAD v3; the final-geometry CFD | Decision record 1 to 12 (12.3 the newest); CAD V4 as built; the airflow fix study; electronics revision 3 and firmware 0.4 | The airflow defect and its fix | Lead 10 to 12 |
| Fit and height | Four seats on four levels; 126 mm above the 10 in rim under a 0.38 rule | One seat plane for all four pans (z −73); 133 mm above every rim, 0.40 of the lid diameter (accepted) | One fit height and the food room on every pan | Lead 10.2 item 1, 11.1 |
| Food room | Tray 30.0 mm above the 10 in rim (37.0 to 37.9 mm on the larger pans) | 30.0 mm under the Ø82 drip dish and 36 to 37 mm under the flange, on every pan | Stepped basket; one seat plane | Lead 12.2 item 7 |
| Basket (part 6) | Ø148 cup: plain 3 mm band, perforated band z −22.5 to −34 at 40 %, flat tray with a 2 mm lip | Stepped basket: solid drum Ø148, solid flange r 50 to 74 falling 1 mm outward, perforated cone r 50 to 41 at 38° (R1.5 T2.0, 717 holes, 12.67 cm² open), solid drip dish Ø82, welded ledge ring; 0.35 mm 304; 61 g | In the D3 shape 100 % of the fresh air short-circuited into the band; with the cone near the flange edge the jet left the glass | Lead 10.2, 12.2 items 1 to 3 |
| Flame-trap sleeve (part 7) | In the band | On the cone, 28.7 cm² of mesh face; 5 g | Follows the basket | Lead 12.2 item 2 |
| Cartridge (part 8) | Field Ø132 in a Ø140 frame, 0.099 m² net; a 3.6 mm gap down the side and a U-turn under the frame; cap exit at r 74 (3.7 mm) | Field Ø138 in a Ø146 frame, 0.108 m² net; the frame seals on the ledge (no gap); cap lip at r 76 with 12 ribs setting a 2.0 mm nozzle (9.25 cm²); flared chimney mouth 15.0 cm²; 84 g | No side gap to short-circuit; a fast, narrow jet that clings to the glass | Lead 10.2 items 3 to 5, 12.2 item 4 |
| Lower drum (part 9) and cap band (part 10) | Puck deck, skirt and bellmouth; upper shell with a dog-leg drop lip and a 4 mm reveal at z +15 to +19 | One drum Ø123: lower drum (deck, skirt to the bottom edge, bellmouth, seam lower lip, hooks), 38 g; cap band (top skin, R4 edge, seam upper lip, motor boss, four struts), 31 g; no drop lip | One outlet seam aimed up, far from the inlet | Lead 10.3, 12.1 item 1 |
| Clean-air outlet | 4 mm reveal 5.5 mm above the inlet gap; about 91 % of the exhaust drawn back | One seam, 4.55 mm on the face at z +18.45 to +23.0, aimed 30° up (±3°), 13.48 cm² net of 4 struts, sharp 1.5 mm lower lip; 0.0 % drawn back [CFD fix] | 10 to 20° sat on a knife edge between two flow patterns | Lead 12.1 item 1 |
| Fresh-air inlet | Gap at the puck foot, 10 mm below the reveal | Open shadow gap at the drum foot, 5.2 mm, 18.93 cm²; hub flange r 54 with R3 rounds; path ≥ 17 cm² | Lower loss; no lip or shield needed | Lead 12.1 item 2 |
| Trim band (part 2a) | 0.3 × 18 to 20 mm, 45 g | 0.3 × 5 mm at r 157.4 to 162.4, 12 g | Render review | Lead 10.6, 12.3 item 6 |
| Head board (part 16) | One PCBA in the head with the boost and "the load switch in the fan supply" | Head board with the battery-rail switch (soft start), the fold-back ISET resistor and FET; 9 g | Heat-making parts out of the head | Lead 12.1 item 5 |
| Flex (part 17) | Harness / FPC carrying the motor phases, Hall, exhaust NTC and thermostat loop | Flex with the switched battery rail (up to 2.6 A; 3 mm traces), soldered at the deck end, plus the signals; 11 g with the small parts | The power stage moved to the drum | Lead 12.1 item 5; `docs/electronics.md` B6 |
| Deck board (part 19, new) | (none) | Boost, inductor, driver, shunt and amplifier, Hall switch on a high-Tg board in the drum; every part rated to run at 125 °C; not in CAD yet, about 3 to 5 g (est.) | Exhaust air cools the power stage | Lead 12.1 item 5 (c) |
| Firmware | 0.3 | 0.4: cell step-up above 52 °C (back below 48 °C); waiting to charge; charge fold-back above 38 °C; 8 h charging limit on the prototype | The warm pocket round the head | Lead 12.1 items 5, 6 |
| Head heat and rule S1 | No head heat limit; S1 "three cooks, cell ≤ 45 °C" | Head ≤ 0.3 W at Medium, ≤ 0.6 W at High (R31); S1 with a dummy cell and a 0.3 W heater: ≤ 48 °C after 20 min at Medium, ≤ 55 °C after 60 min at any speed with the step-up by hand | The cell sits in about 47 °C air at Medium | Lead 12.1 item 5 |
| Charge time | About 3.3 h | 3.3 to 3.6 h from a cool lid; up to about 6 h after cooking or in a warm kitchen (accepted) | Fold-back | Lead 12.1 item 5 (d) |
| Mass | 1,098 g (CAD v3), hard limit 1,100 g | 1,079 g (CAD V4); target 1,100 g, hard limit 1,120 g; about 1,090 g expected as built | One seat plane; narrower trim band | Lead 10.6, 12.2 item 8 |
| 3.2 mm glass | 1,134 g, over the limit: rejected | About 1,115 g: accepted if it is the glass maker's stock thickness (3.0 mm stays the baseline) | Narrower trim band | Lead 12.3 item 7 |
| Airflow evidence | Final-geometry CFD: 100 % short-circuit, about 91 % recirculation, dome dew point about 90 °C | Fix study: short-circuit 0.5 %, 0.0 % recirculation, fume at the glass 0.021, dome dew point 57.8 °C, dome 22.8 Pa below the room [CFD fix] | The fix | Lead 12.1, 12.2 |
| Humidity criterion | Well-mixed dome dew point 47 °C (really the exhaust's); flushing ≥ 2 L/s | Dome-mean dew point ≤ 60 °C at Medium (target) and ≤ 65 °C at any speed (hard limit), glass margin ≥ 5 K; flushing reported only; 2 L/s withdrawn | What matters is how humid the dome gets | Lead 12.3 item 1 |
| Temperature basis | 25 °C room air | The fresh air the lid breathes: about 37 °C at Medium (41 °C at Low, 32.5 °C at High) in a 25 °C room | Air heated by the pan wall climbs the glass | Lead 12.1 item 3 |
| Hob types | Gas estimated (LOW confidence) | "Simulated for induction, ceramic and electric hobs only" until the Rev A gas test | Gas not modelled; the warm-air path would carry flame gases | Lead 12.1 item 4 |
| Pressure budget | D3 elements with the side gap and U-turn (12.2 Pa) and the band (3.8 Pa); 113 Pa at 4.0 L/s | D4 elements from the 1-D model: nozzle 15.0 Pa (dome suction +10.9 Pa), cone and mesh 16.8 Pa, seam and collector 8.9 Pa; fan static pressure 125 Pa at 4.0 L/s, so R2 (≤ 99 Pa) is missed. Beside it the fix CFD: room to the foot of the chimney 85.1 Pa, to the top of the carbon 97.9 Pa | New air path | Lead 12.3 item 5; `v2_fix.md`; 6.1 |
| Fan duty and noise at Medium | 4.0 L/s: 4,580 rpm, 2.50 W, 46.1 dBA; 3.65 L/s: 44.9 dBA; 45 dBA met at 3.69 L/s | 4.0 L/s: 4,741 rpm, 2.77 W, 46.9 dBA; 3.65 L/s: 45.6 dBA; 3.6 L/s: 45.4 dBA; 45 dBA only at 3.49 L/s, below the tuning range (all about ±4 dB) | Higher path pressure; the lead rules on the set-point (Issue 3) | `v2_fix.md`; 5.1, 6.2 |
| Exhaust at Medium | 73 °C at 4.0 L/s, on the 25 °C room-air basis | 71.9 °C at 4.0 L/s, 74.7 °C at 3.6 L/s, breathing the warm make-up air; the 75 °C limit is reached at 3.56 L/s | Warm make-up air, but less heat picked up (153 W against 214 W, from the coupled runs) | `v2_fix.md`; 6.3 |
| Runtime | 9.7 / 7.4 cooks per charge at 3.65 L/s (8.9 / 6.7 at 4.0); continuous Medium 3.1 h at 3.65 L/s | 8.0 / 6.4 cooks at 4.0 L/s (8.7 / 7.0 at 3.65); continuous Medium 2.34 h at 4.0 L/s, 2.86 h at 3.6 L/s | More fan power | `v2_fix.md`; 6.4 |
| Seals | G5 between the dome and the side gap | G5 closes the top of the gap behind the frame; new G10, the frame edge on the ledge, closes its bottom | No side gap any more | 7.3, 7.4 |
| Drip claim | "Never into the pan" | Nothing that has passed the filter or collected in the basket drips into the pan; clean condensate from the glass and the slot can, as with any glass lid | The nozzle lip overhangs the basket | Lead 12.3 item 8 |
| Pack feed criterion | Face flow uniform to ±15 % | Withdrawn; F3 watches the loading pattern | 0.71 to 1.42 × the mean is a low face velocity | Lead 12.3 item 9 |
| Seam struts and finish | 8 leaning struts; matte-black liners | 4 struts, end faces drawn vertical (no lifters); graphite moulded in with a fine matte texture, no paint | Tooling | Lead 12.3 items 10, 11 |
| Basket perforation | (band, Ø3.0 holes) | Two routes quoted (cut after forming; flat blank perforated before forming); limits ≥ 12.0 cm² open after forming, no hole longer than 2.0 mm, no burr on the food side | Price and hole quality | Lead 12.3 item 12 |
| Tests | A1 to A5, F0 to F3, S1 to S4, E1, E2, U1, G1 | Adds A6 to A12 and S5; A2 passes at 90 % clear within 8 s; A7 and A10 pass numbers confirmed with backstops | The fix and its risks | Lead 10.7, 12.1 item 7, 12.3 items 2 to 4 |
| Cost | Ex-works $49.26 / $37.90 / $33.58; tooling $94k; prototypes $4,623 | Ex-works $52.79 / $40.88 / $36.34; tooling about $99k; all one-time costs about $209k; prototypes $5,168 | Sections 10 to 12 costed | Lead 12.3 item 13 |
| Price | The D8 ladder only | Both ladders side by side; $109 / $99 / $89 recommended, not yet confirmed by the founder | Less is left per backer at the D4 cost | Lead 12.3 item 14 |
| Sections | 0.1 what to do now, 0.2 plain words, 0.3 what is decided, 0.4 headline estimates | 0.1 plain words, 0.2 what is decided, 0.3 headline numbers, 0.4 what to do this week; new 2.5, 6.5, 7.8 and this appendix | Founder first | Brief |
| Issues | 1 to 29 | Closed in D4: 1, 2, 4 to 10, 23, 28, 29, and 32 to 35, 43, 45 by lead 12.3; new 30 to 49 | | Issues list |
| Tags | [CFD], [CAD v3] | [CFD fix], [CFD old], [CAD V4]; `[pending D4 model]` for values that wait for the 1-D model or the coupled CFD | | Title block |

---

## Issues found in the spec

Errors, contradictions and open points found while writing D4, kept so the lead can overrule any reading taken here. Issues 1 to 29 keep their D3 numbers: each says whether lead sections 10 to 12 (or CAD V4) closed it and how. Issues 30 to 49 are new in D4; lead 12.3 closed 32 to 35, 43 and 45 in the same pass, and they are in the closed table. Where D4 had to choose a reading, the choice is stated.

**Open issues, most important first.** How to read this table: one row per open issue; "What D4 does" is how this document handles it now; "Needs" is what closes it.

| # | Where | Issue | What D4 does | Needs |
|---|---|---|---|---|
| 31 | Every section; 9.1 | **Some D3 values are still carried.** The 1-D model has landed (`v2_fix.md`) and D4 carries its pressure, speed, power, noise, runtime, cooks-per-charge, carbon and exhaust values. Still D3: the cartridge life (19 to 37 cooks; the model reports none), the hard-cook energy, and the glass temperature of the safety notes (about 100 °C). The other temperatures inside the lid come from the case metrics of the coupled runs at Low and Medium; their report (`fix_final.md`), with High, the 10 in pan and the 260 °C pan, is not yet written. `docs/electronics.md` B7 (head heat, cell temperatures, charge time) still rests on the D3 power budget; the D4 cell current at Medium is 0.89 A against 0.81 A | Each remaining D3 value is marked as pending and listed in `docs/_d4_pending/specB_register.md` (the register for the whole document) | A D4 life estimate (model or F3); `fix_final.md`; a re-run of `docs/electronics.md` B7 with the D4 currents |
| 39 | Lead 12.1 item 3; R11, R12, Issue 18 | **The lid breathes warm air:** about 37 °C at Medium in a 25 °C room (41 °C at Low), from the layer of air heated by the pan wall that climbs the glass. With it the 1-D model gives an exhaust of 71.9 °C at Medium 4.0 L/s (band 68.7 to 74.8 °C), 74.3 °C at 3.65 L/s and 79.7 °C at Low: under the 75 °C limit of R11 at 4.0 L/s, at it at the bottom of the tuning range (reached at 3.56 L/s), and 5 K under the 85 °C step-up at Low. The 7530 mule fan runs above its 70 °C rating (Issue 18); `docs/electronics.md` B7 rests on the D3 budget | R11 judged on the model (6.3); the warm make-up air is stated wherever a temperature is quoted | The coupled CFD report for the other temperatures; A9 measures the make-up air and the exhaust over a 20-minute sear; the lead's set-point ruling (Issue 3), where the exhaust limit wins over 45 dBA (lead 11.5) |
| 38 | Lead 12.1 item 5 (f); R13, R14, S1 | **Rule S1 at Low passes only with the step-up, with about 3 K to spare**, which is less than the uncertainty of the estimate (pocket air from a still-air axisymmetric model; head conductance known to a factor of two). Without the step-up a long Low cook takes the head to about 55.6 °C, so R14 (grip head ≤ 50 °C) is missed at Low; with the drum top warmed to 65 °C the air in the recess under the head reaches about 64 °C (bounding run) | Stated in 0.1, R13, R14 and S1; the cell step-up (firmware 0.4) and the taped-seam experiment (S5) are the levers | S1 with the dummy cell and heater decides; S5 if marginal; the lead sets the 52 °C threshold from the Rev A and Rev B logs |
| 30 | Lead 12.1 item 4; R32 | **Gas hobs are not validated.** The mechanism that warms the make-up air (hot air from the pan wall climbing the glass to the inlet) will carry flame gases more strongly; it was not simulated | "Simulated for induction, ceramic and electric hobs only" in 0.1, 0.3, 1.1 and R32 | A10 (gas-hob test) on a medium flame with the 12 in and 10 in pans, with A3; CFD-6 |
| 3 | Lead 9.3, 11.5, 12.3 item 5; R2, R5, R6, R11, R16 | **The 1-D model sets the Medium trade-off.** Medium at 4.0 L/s needs 125 Pa and is estimated at 46.9 dBA (±4 dB, no installation credit); at 3.6 L/s, 110 Pa and 45.4 dBA. The central estimate reaches 45.0 dBA only at 3.49 L/s, below the tuning range, where the exhaust would be 75.6 °C, over R11's 75 °C (reached at 3.56 L/s). So R2 (≤ 99 Pa) and R5 (45 dBA) are missed on the central estimate across the range, R6 (48 dBA at the filter-due cap) is missed by 0.3 dB at 4.0 L/s and met at 3.6 to 3.65 L/s, and continuous Medium (R16, 3 h) is missed everywhere (2.34 h at 4.0 L/s, 2.86 h at 3.6 L/s). A lower set-point is quieter and runs longer, but hotter, with less dome suction and a dome dew point closer to the 60 °C target (59.9 °C at 3.6 L/s) | The prototype firmware starts at 3.65 L/s; the model's values are stated as they are (lead 11.5) | The lead's set-point ruling and the restated R2 (lead 11.5, 12.3 item 5); A5 measures the noise on Rev A |
| 40 | Lead 12.1 item 5 (c); `docs/electronics.md` Issue 35; R12 | **Deck-board parts must run at 125 °C ambient** (a hot-lid wake can start the fan with the deck still at 100 to 110 °C after a fan-off soak). No boost converter or micropower Hall switch rated for it is confirmed; the TPS61022 has no automotive grade known | Part 19 specified at 125 °C; RFQ in 0.4 | Datasheets and supplier answers; fallback for the Hall switch: power it from an MCU pin and sample it |
| 37 | Lead 12.2 item 9; PARAMS_v4 open item 1 | **The fan guard is 1.25 mm above the carbon plug**, against the 3 mm the spec asked; the plug was raised to give the 15 cm² clean-plenum entry. The exhaust NTC bead sits under the guard, in the clean air leaving the carbon (5.3.1): its place in that gap is not drawn (tracked as not drawn, lead 12.3 item 16) | Tracked; the as-built 1.25 mm is quoted (3.2) | CAD and electronics to place the bead (5 to 10 mm from the boost's heat, `docs/electronics.md` B6); the lead to accept 1.25 mm or ask for a shorter plug |
| 11 | Lead 12.3 item 13; `docs/BOM_and_cost.md` D4 | The flat-disc cartridge builds up to $2.95 at 1k and $2.09 at 10k from the filter OEM (landed $3.82 / $2.74) and misses R10 (≤ $2.5 / $1.8). It is a build-up, not a quote, and sits at the optimistic end of the reports (K06 A8: $2.5 to $5 plus $1 to $3 for the honeycomb) | R10 states the D4 cost: **No** | A filter-OEM quote (RB-13 request) |
| 41 | `docs/build_and_test_plan.md`; firmware 0.4 | **The prototype firmware has never been compiled for the XIAO board** on this machine; it has only run on the host test harness | Compile and load early (0.4 item 6) | Week 0 compile; E1 on the bench |
| 42 | Lead 12.2 items 2 and 10 | **As modelled is not as built** in four places: cone open area 13.0 cm² modelled against 12.67 cm² real (target waived; about +0.7 Pa by area ratio, est.), and the real holes sit in the middle of the slope, so the mesh behind them sees a faster local flow (real loss up to about 20 % higher, est.); the flange flat in the model against a 1 mm outward fall; the nozzle 9.55 cm² without ribs against 9.25 cm² with 12 ribs; the chimney entry 13.5 cm² against 15.0 cm² (about 1 Pa) | Accepted by the lead without new runs; stated in 9.1. The 1-D model, with the real holes, mesh and ribs, gives 16.8 Pa for the cone and mesh at Medium against the CFD's 13.0 Pa (6.1) | A1 measures the losses; A2 and A6 the flow |
| 12 | 7.6; EU 2023/1542 Art. 11 | D2's side battery drawer does not fit (17.4 mm opening for a 19.3 mm pack). CAD V4 keeps the service top cap that unscrews with the halo and button (the pack corner clears the opening, r 34.86 against 35.70). That route must still allow removal with a common tool, keep IPX4, and survive the ring and button wiring being opened | Service top cap described in 3.2 and 7.6 | The lead and CAD to confirm; K11 to check the battery-regulation wording |
| 13 | Lead 9.8; lead §4 vs the tooling list | Open materials: the light-guide material and its flammability class; whether the cartridge frame must be flame-retardant or metal. The seam's colour split is settled by lead 12.3 item 11 (passage walls and struts in the graphite body colour with a fine matte texture, no paint, no second shot); still open from D2: the black neck shares a family tool with the graphite head shells | Flagged in 3.2 and 4.1 | Test lab and filter OEM for the frame; tool-maker for the neck colour |
| 44 | Lead 12.1 item 5 (d); R17 | **Charge time from a cool lid is at the 3.5 h limit:** 3.3 to 3.6 h (3.6 h at the low head conductance, est.). The longer times after cooking or in a warm kitchen (up to about 6 h) are accepted by the lead | R17 restated with the lead's conditions | E2 measures the charge time from cool |
| 14 | R5 | Low (43.1 dBA) and High (53.0 dBA) miss their goals of 41 and 52 dBA on the central estimate (`v2_fix.md`, about ±4 dB). The lead's binding noise target is Medium only | Kept as goals | The lead to confirm them as goals; A5 measures |
| 15 | Lead 8.4 | The dome assembly is 332 mm across. Many dishwasher bottom racks take plates of about 30 to 33 cm [recalled] | Flagged in 0.1, 1.1, R21 and S4 | Check in S4 and U1 |
| 16 | Lead 8.5 heights; lead 11.1 | The 10 mm neck gives 10.1 to 10.2 mm of finger clearance under the head [CAD V4], below K14's 12 to 14 mm. Lead 11.1 forbids any part of the centre module growing in height | Heights kept | U1 for the grip |
| 17 | Lead 9.4, 9.6 | The sensor-fault rule does not say what happens from asleep; D4 (as D3) lets a press start the fan at High with the red blink, and the guardian cannot work without the sensor. The ring patterns for the sensor fault, low battery, charging, waiting to charge, cartridge detected and no cartridge are proposals | Stated in 5.3.4 | The lead to confirm; E1 and U1 |
| 18 | Lead D6, 4.4; Issue 39 | The CBM-7530BF-150 is rated to 70 °C, but over a 230 °C pan the exhaust it breathes is about 74 °C at its full speed and 80 °C at Low (`v2_fix.json`, with the warm make-up air) | Treated as a consumable mule fan. The 50- and 300-unit pilots would carry it too, under the 14 mm taller cap (4.4): no published number from pilot units | Accept, or run long Rev A tests on a cooler pan (about 53 °C at the face with a 180 °C pan at 5 L/s [CFD old]) |
| 19 | 5.3.4 (from D1) | Run-on stops after 10 to 15 min even if the exhaust is still hot, but the guardian restarts the fan whenever the exhaust is above 50 °C; on a pan that stays hot the two can alternate. The guardian's "rising fast" has no number | Rules kept (the firmware extends the run-on instead of alternating) | The lead to set a guardian lock-out after a full run-on and a rate; E1 |
| 20 | Lead §5 | "Temperatures per section 9.3": the temperatures are in section 9.4; 9.3 is speeds and noise | 9.4 applied | The lead to correct the reference |
| 21 | Lead 9.2 (up-flow) | With the fan off, condensate from the honeycomb and chimney drips onto the clean face of the pack and must pass through the media | Drip path in 7.5; S2 re-measures the dried pack | S2 |
| 22 | Lead 9.2; 4.4 | No off-the-shelf mini-pleat panel has been web-checked, and its media may be a charged synthetic rather than glass | Cut discs used for fit, flow and pressure; glass sheets for F1 efficiency | Founder to buy and identify a panel (at least 146 × 146 mm) |
| 24 | Lead D6; 4.4 | "Web scouting identifies [the V1 blower] as a 97x33 mm class part": P01 infers this from its ratings; no listing was found | Worded as an inference | Founder to measure the V1 blower |
| 25 | Lead 8.7 vs CFD | The plain explanation of 8.7 says the wash "sweeps down over the food". In the fix study the fresh air turns in below the pan rim but about 30 mm above the floor of a 50 mm deep pan; the lowest layer over the food is a separate hot cell and fumes join the through-flow by mixing | Plain words in 0.1 and 2.3 say so | A2 and A6 on V2 |
| 26 | Lead §3, §4 vs K14 §4.3 | K14 recessed the cap 0.8 mm and used the accelerometer so an inverted lid resting on its head does not press the button. The lead specifies a flush cap and drops the accelerometer | Press-on-release and the 10 s reset window (5.3.4) so a held cap never starts the fan or resets the counter | Confirm in E1 and U1 |
| 27 | 1.4, brief | The brief's V1 module size, "141 × 112 mm plus a 90 mm handle arm", does not match the V1 STEP file measured in review | Both given in 1.4 | Founder to confirm on the physical V1 |
| 36 | CAD V4 labels; lead 12.3 item 16 | **Stale labels in the CAD part list** (`cad/out_v4/mass_table.json`, `parts.json`): the honeycomb is labelled "66 × 20.25" (the parameters and checks give 22 mm); the struts "6 thin struts" (the geometry and checks have 4); the seals G4 and G5 "TPE / LSR 2K" (lead 9.8: LSR, not TPE); the service top cap "top land (icons)" (no icons, lead 9.6); the hole frit band "12 mm" (20 mm, r 46 to 66). Masses are unaffected | Restated: the lead ordered the CAD touch-up (12.3 item 16), which corrects these labels, adds the deck board as a body outside the mass total and draws the strut ends vertical. D4 uses the parameters and checks, not the labels | The touch-up to land; nothing this document quotes changes |
| 46 | 5.1, 6.2; CAD V4 struts | **Four seam struts give a low-order blade-strut tone.** With 4 struts the lowest interaction mode of the blade-pass tone is \|m\| = 1 for both the 11-blade and the 7-blade wheel (11 − 3 × 4, 7 − 2 × 4), which radiates more readily than the \|m\| = 3 that D3's 8 struts gave the 11-blade wheel *(est., K04 §11.4 method)*. Lead 12.1 item 1 asks for as few and as thin struts as moulding allows, and 3 or 5 struts give \|m\| = 1 too | Stated; the uneven strut spacing and the 0.22 D vaneless gap are kept as the mitigations | The fan OEM to check the tone with the as-built seam; A5 listens for it; the lead to decide only if a tone shows |
| 47 | 9.3 A2; lead 12.3 item 2 | **The fog-test pass number names one dome.** Lead 12.3 item 2 sets 8 s / 9 s and quotes the simulation's 6.5 s for the 4.9 L dome (12 in pan). A2 runs on all four pans; the 10 in dome is smaller (about 3.5 L) and should clear faster | D4 applies 8 s / 9 s to the 12 in pan, the simulated case, and records the times on the other pans | The lead to say whether 8 s applies on every pan |
| 48 | 3.2, 5.2; lead 12.2 item 10; `v2_fix.md` | **Two readings of the net media area.** This document (from D3) takes the sharp-fold area of the Ø138 field, 0.121 m², as gross and 90 % of it, 0.108 m², as net (assumed); lead 12.2 item 10 gives the model 0.108 m². The 1-D model takes CAD's 1,082 cm² (the mid-surface of the folded media) as gross and subtracts a 1.5 mm potting band and the comb teeth: 0.102 m² net (range 0.093 to 0.107 m²). The model's reading gives 3.9 cm/s at Medium instead of 3.7 cm/s and about 2.6 Pa more media loss at Medium than 0.108 m² would (est., by area ratio) | Both stated; the budgets of 6 use the model's 0.102 m² | The lead to say which net area the documents carry; the filter OEM's drawing and F1 settle it |
| 49 | 6.3; lead 12.3 item 1; CFD-1 | **The Low dew point is higher with the warm make-up air.** Lead 12.3 item 1 accepted Low at 60.9 °C (comparison run, narrow cone). The coupled run on the chosen basket with the warm make-up air gives 63.0 °C at Low (flushing 1.31 L/s): still inside the 65 °C hard limit, with 2 K to spare. At Medium the coupled run gives 57.9 °C | Stated in 6.3 | The lead to confirm the acceptance at 63 °C; A2 at Low on Rev A |

**Closed issues.** How to read this table: each issue that lead sections 10 to 12, CAD V4 or the fix study closed, and how. "Closed in simulation" means the design meets the target in the CFD; the test named still has to measure it.

| # | D3 issue | How it was closed |
|---|---|---|
| 1 | The air-wash short-circuited: 100 % of the fresh air turned into the basket band; the dome was renewed every 28 s and steamed | **Closed in simulation** by lead 10.2 and 12.2: the perforated cone moved inboard and low (r 50 to 41), a solid flange r 50 to 74, a 2 mm nozzle at r 76. Short-circuit under 1 %, dew point 57.8 °C (the criterion of lead 12.3 item 1), flushing 1.79 L/s (about 1.70 L/s on a finer mesh), fume at the glass 0.021 (9.1). To be measured: A2, A6 |
| 2 | About 91 % of the exhaust was drawn back into the fresh-air gap | **Closed in simulation** by lead 12.1 item 1: one seam aimed 30° up with a sharp lower lip, 18 mm above the inlet; 0.0 % at Low, Medium and High from every start. To be measured: A7, A8; 3-D check CFD-3 |
| 4 | Mass margin of 2 g against a 1,100 g hard limit | Closed by lead 10.6 and 12.2 item 8: target 1,100 g, hard limit 1,120 g; CAD V4 weighs 1,079 g, about 1,090 g with the deck board and thicker gaskets. Note: 3.2 mm glass with the (now 5 mm) trim band would be about 1,115 g, inside the hard limit but over the target; lead 12.3 item 7 replaces 9.8's reason: 3.0 mm stays the baseline, and 3.2 mm is accepted if it is the glass maker's stock thickness |
| 5 | 5 mm exhaust reveal (decision record) against 4 mm (CAD v3) | Closed by lead 11.3 and 12.1 item 1: 4.0 to 4.8 mm on the drum face, 13.0 to 14.0 cm² net; CAD V4 has 4.55 mm and 13.48 cm² |
| 6 | Two readings of the D3 cartridge (down-gap clear of the sleeve; 5.5 mm under the chimney foot) | Closed by lead 10.2 items 3 and 5: no down-gap (the frame seals on a ledge); flared chimney mouth 15.0 cm² |
| 7 | Slot exit 3.7 mm, not "about 4 mm" | Closed by lead 10.2 item 4 and 12.2 item 4: the slot is 4.1 mm deep just upstream of a 2.0 mm nozzle set by ribs |
| 8 | Glass under 38 mm above the 10 in plane at r 100 | Closed by the single seat plane (lead 10.2 item 1): the glass underside is 43.5 mm above the rim plane at r 100 on every pan |
| 9 | 126 mm above the 10 in rim against the 0.38 rule; larger pans at 0.40 | Closed by lead 11.1: one seat plane, 133 mm on every pan, 0.40 accepted; the 0.38 rule is withdrawn |
| 10 | Dirty plenum 4 mm (lead) against 4.65 mm (CAD v3) | Superseded by lead 12.2 item 1: 4.65 to 5.65 mm over the flange and 11.6 mm over the dish |
| 23 | Grip-head cell estimate (46 °C) above the 45 °C requirement | Superseded by lead 12.1 item 5: rule S1 restated (48 °C after 20 min at Medium, 55 °C after 60 min with the step-up); open part carried in Issue 38 |
| 28 | Lead section 10 not yet applied to D3's sizes, budgets and masses | Closed by this revision: sizes and masses from CAD V4; budgets from the 1-D model re-run (6), with the values it does not report still pending (Issue 31); the 0.40 ratio accepted (lead 11.1); hard limit 1,120 g |
| 29 | Firmware 0.3 choices (one step-up at 85 °C with no rate trigger; derating above the sensor-fault High; a sensor lost above 120 °C counts as fire) | Confirmed by lead 11.2 |
| 32 | Dome flushing on the finer mesh (about 1.70 L/s) below the 1.8 L/s accepted in 12.2 item 5; the Low, hysteresis and finer-mesh cases ran on the narrow cone | Closed by lead 12.3 item 1: the dome humidity is the criterion (dome-mean dew point ≤ 60 °C at Medium as the target, ≤ 65 °C at any speed as the hard limit, glass margin ≥ 5 K); the flushing is reported beside it, not pass/fail; the 2 L/s figure is withdrawn. Medium 57.8 °C (58.3 °C on the finer mesh): met with little to spare. Which checks ran on which cone is stated in 9.1 |
| 33 | Low dome dew point 60.9 °C, over the 60 °C set at Medium | Closed by lead 12.3 item 1: inside the 65 °C hard limit and above the Medium target; accepted, because gentle cooking releases less water than the 0.3 g/s assumed |
| 34 | "Room to fan inlet 85 Pa" wording | Closed by lead 12.3 item 5: 85.1 Pa is from the room to the foot of the chimney (below the carbon), 97.9 Pa to the top of the carbon; the nozzle costs about 11 Pa of dome suction; R2 is restated when the 1-D model lands (6.1). The model has landed (125 Pa at 4.0 L/s); the restated R2 is carried in Issue 3 |
| 35 | Trim band 5 mm in CAD V4 against "about 18 to 20 mm" in lead 8.4 | Closed by lead 12.3 item 6: a flat 304 ring 0.3 × 5 mm at r 157.4 to 162.4, about 12 g; `docs/BOM_and_cost.md` D4 costs it |
| 43 | Pack face flow 0.71 to 1.42 × the mean against D3's ±15 % uniformity criterion | Closed by lead 12.3 item 9: the criterion is withdrawn (a low face velocity for this media; a loaded area chokes itself). Watch item: F3 inspects the loading pattern |
| 45 | Fresh-air-side drips leave the nozzle lip outside the basket and can fall into the pan; "never into the pan" no longer held as written | Closed by lead 12.3 item 8: accepted, no drip edge; the claim is restated in 7.5 and 8 (nothing that has passed the filter or collected in the basket drips into the pan; clean condensate from the glass and the slot can, as with any glass lid). A4 still watches for drips from the lip |

---

## Revision notes

**23 November 2026, D2 (and its independent review, same day).** D2 applied lead sections 1 to 8 to D1: the section-8 geometry, controls, floating-disc styling and prototype path. Its review adopted the re-converged CFD, rewrote the lithium safety notes to K08 §8.7, moved tests S2 and S3 off the PC dome, made the fire-stop latch persistent, corrected the cost labels and compared the prototype budget with `docs/BOM_and_cost.md`. Those changes are carried into D3 where they still hold.

**23 November 2026, revision D3.** Applies lead sections 8 and 9 throughout. What changed:
- **Cartridge (lead 9.2).** The radial pleated cylinder is replaced by a flat round mini-pleat disc with up-flow (field Ø132 in a Ø140 frame, 10 mm pleats at 2.5 mm pitch, 0.099 m² net), potted to the cap skirt, in a Ø148 basket with an 11.5 mm perforated band; the cap cone is the slot floor, exit at r 74. Half-section, air paths, plain-words explanation, dimension table, flow areas, part list, filter section, interfaces, seal schedule, drip path, user flow and tests rewritten for it.
- **Check-skirt removed** from the baseline everywhere (G6 deleted; the run-on handles fan-off heat soak; optional experiment only).
- **Budgets re-run** with the new script `analysis/spec_v2/v3_spec_sizing.py` on the reviewed CFD heat pickup: Medium 4.0 L/s 113 Pa, 4,580 rpm, 2.50 W, 46.1 dBA ±4 dB (no installation credit); the Medium set-point that meets 45 dBA is 3.69 L/s, and the prototype starts at 3.65 L/s (101 Pa, 44.9 dBA). Low 81 Pa / 42.2 dBA; High 189 Pa / 52.2 dBA. Exhaust 73 °C at Medium; dome air dew point 47 °C, 30 % RH. 9.7 cooks per charge at 3.65 L/s.
- **Mass** from CAD v3 (D3 parts): 1,098 g, 2 g under the limit (Issue 4).
- **Cost:** the spec's own roll-up removed; 4.3 now summarises `docs/BOM_and_cost.md` (lead 9.1); price columns removed from the part list.
- **Temperatures, cell and electronics (lead 9.4 to 9.6):** parts rated 120 °C continuous; step-up at 85 °C; fire trip 150 °C provisional with the rate trip armed above 120 °C; no gas cooking with the fire stop enabled until A3; sensor fault → High; charging 5 to 43 °C, discharge cut-off 65 °C, protection ≥ 5 A, 55 °C abort for live-cell tests, ≥ 1 mm cell-to-PCB gap; 12 white + 6 amber + 3 red LEDs; ≥ 3 A pack connector; load switch in the fan supply; 24- to 32-pin MCU; no dead-front icons; 24-pixel prototype ring.
- **Prototype route (lead 9.7):** Delta bench blower required; Rev B printed wheel on a small outrunner with a sensorless ESC, taller 7530 cap as the fallback; Rev B tethered electronics; 12.5 in seat on a cast or printed rim ring; cartridges cut from a mini-pleat panel.
- **Tracked open items (lead 9.8)** listed in 11.1; gaskets 1.5 to 2 mm, slip torque ≥ 3 N·m, running gap ≥ 1 mm, basket finish order, LSR seals, rolled-edge trim band, 3.0 mm glass applied where they bite.
- **D2 issues.** Closed by lead section 9 or by CAD v3: 2 (precedence, lead 9.1), 3 (gas design point, lead 9.4), 8 (costing, lead 9.1), 12 (head stack, fitted in CAD v3), 14 (Rev A metal, Rev B PC, lead §7), 15 (red LEDs, lead 9.6), 19 (bench blower, lead 9.7), 26 (sizing script, replaced by the D3 script), 31 (12.5 in seat, lead 9.7). Carried forward in a new form (D2 → D3): 1 → 3, 4 → 8, 5 and 32 → 9, 6 → 4, 9 → 25, 10 → 1, 11 → 13, 13 → 15, 16 → 26, 17 and 30 → 19 and 17, 18 → 17, 20 → 18, 25 → 23, 27 → 24, 33 → 11, 34 → 27. Superseded by the D3 geometry, by `docs/BOM_and_cost.md` or by the corrections in Appendix A: 7, 21, 22, 23, 24, 28, 29.
- **Final-geometry CFD (results of 08:46 to 08:56 UTC, read after the first D3 draft).** Its findings are carried into 0.1, 0.2, 0.4, R3, R29, R30, 2.3, 6.3, 9.1 to 9.4, 11 and new Issues 1 and 2: 100 % of the make-up air short-circuits into the basket band at Low and Medium, the dome is flushed only every 28 to 31 s, and 73 % of the exhaust is drawn back into the inlet gap. The budgets keep the reviewed heat pickup (the design intent, air-wash working), as instructed.
- `docs/design_facts.json` rewritten to the D3 numbers, including the final-geometry CFD results.

**23 November 2026, cross-document consistency and safety audit (D3 kept; no new design).** What changed:
- **Lead section 10** (added to the decision record after D3): a notice at the top, the RFQs of 0.1 and 9.4 (cartridge RFQ at the section-10 sizes, basket RFQ held for CAD V4, fan points to be re-issued), the timed fog test with the taped hole ring (0.1, A2, 9.4), the freeze criteria of lead 10.5, the 1,120 g limit of lead 10.6 and the single seat plane noted in 0.4, R18 to R20 and 11; new Issue 28. Sizes and budgets stay at D3 until D4.
- **Reviewed CFD numbers** (`final_results.md` review; lead 10.1): recirculation 72.7 % → 90.6 %, make-up air 41 → 35.6 °C, dome dew point 96 → 90 °C (qualitative), glass condensation margin −24 → −18 K, cartridge-inlet RH 240 → 224 %, volume above saturation 1.2 → 0.6 %, dew points of the fix runs 86 / 85 → 79 / 78 °C. High, the leaky seat and the 260 °C pan were run (D3 said not); High added to 9.1. The limits of the CFD (axisymmetric, steady, still air, passive steam, older radial cartridge inside the basket) stated in 0.4, 6.3 and 9.1.
- **Cost** (`docs/BOM_and_cost.md` now prices the D3 parts): ex-works $49.26 / $37.90 / $33.58 (was $48.51 / $37.32 / $33.04), cost-down $30.42, landed $69.60 / $52.08 / $45.97 at 25 %, delivered $88.62 / $70.40 / $64.05, tooling $94k, one-time about $202k, contribution and campaign size, cartridge $2.83 / $2.00 (R10 now **No**); prototype budget $660 / $1,014 / $2,949 = $4,623 (was $4,218). Issue 11 mostly closed.
- **Safety.** Prototype fuse 4 A → 5 A, as lead 9.5 and `docs/electronics.md` A7 (the 7530 draws up to about 3.4 A); the prototype cell current in 5.3.3; PC dome: 180 °C first run, 110 °C stop, and what to do if the fan stops; the gas rule written out in plain words; S3 (deliberate oil fire) is a lab test only, never at home or by the founder alone, and moved out of the Rev B weeks.
- **Firmware alignment (5.3.4):** step-up one step at 85 °C for 60 s with no rate trigger; derating above the sensor-fault High in the precedence; a sensor lost above 120 °C is a fire; guardian rate placeholder stated. New Issue 29 for the lead to confirm.
- **Rev B drive:** the 2212-class outrunner and ESC are in P01 (web-confirmed), not "none in P01".

**23 November 2026, revision D4.** Applies decision-record sections 10 to 12 (12.3, the newest, included) to the whole document, on CAD V4 as built and the airflow fix study. Written in two stages: the title block, sections 0 to 3, 4.1, 4.2, 9 and the Issues list first; then 4.3, 4.4, 5 to 8, 10, 11, the appendices, these notes and a last read of the whole document. What changed (one table in Appendix D):
- **Shape (lead 10, 12.1, 12.2):** one seat plane for all pans (133 mm above every rim); the stepped basket with the inboard perforated cone r 50 to 41, solid flange and Ø82 drip dish; the Ø138 / Ø146 cartridge sealed on a welded ledge, with the 2.0 mm air-wash nozzle at r 76 set by 12 ribs; the one-drum power puck with the open shadow-gap inlet and one seam aimed 30° up. Every size, area and mass from CAD V4 (1,079 g).
- **Airflow evidence:** the fix study replaces the failed final-geometry CFD as the basis (9.1); the failed runs are kept for the record. The fresh air no longer short-circuits (0.5 %), the glass stays washed (fume at the glass 0.021), none of the exhaust returns (0.0 %), all in simulation.
- **Rulings of 12.3 carried through:** the dome-humidity criterion (dew point ≤ 60 °C at Medium, ≤ 65 °C at any speed; the 2 L/s flushing figure withdrawn); the pass numbers of the fog, seam-smoke and gas-hob tests (A2, A7, A10); the pressure wording (85.1 Pa to the foot of the chimney, 97.9 Pa to the top of the carbon, the nozzle about 11 Pa); the 5 mm trim band; 3.2 mm glass accepted if it is the stock thickness; the condensate claim restated; the pack-feed criterion withdrawn; vertical strut ends and a moulded-in seam finish; both basket perforation routes quoted; `docs/BOM_and_cost.md` at D4 as the cost authority; both price ladders side by side; no control build of the D3 basket; the CAD touch-up in progress. Issues 32 to 35, 43 and 45 closed by them.
- **Electronics and firmware (lead 12.1 items 5 and 6; `docs/electronics.md` rev 3; firmware 0.4):** head board, flex with the switched battery rail and deck board; the battery-rail switch at the head end (accepted); 125 °C deck-board parts; cell step-up, waiting to charge, charge fold-back, rule S1. Every item of `docs/_d4_notes_electronics.md` that concerns this document is applied.
- **Budgets (6):** the pressure budget rebuilt element by element on the new air path from the 1-D model, with the fix-study CFD beside it; the thermal budget put on the design basis of lead 12.1 item 3 (fresh air about 37 °C at Medium); a mass budget (6.5) consistent with 4.2.
- **The 1-D model re-run landed during the pass** (`analysis/model/results/v2_fix.md`, 16:23): its pressure, fan speed, power, noise, runtime, cooks per charge, carbon single pass and exhaust temperature replace the D3 values in every section, with its findings: Medium misses 45 dBA on the central estimate across the whole 3.6 to 4.0 L/s range, R2 is missed (125 Pa), the exhaust meets 75 °C at 4.0 L/s and only just at 3.6 L/s (Issue 3). Still D3, marked `[pending D4 model]`: the cartridge life and the hard-cook energy (the model does not report them) and the glass temperature of the safety notes, which waits for the coupled CFD report; the other temperatures inside the lid were moved to the case metrics of the coupled runs at Low and Medium (6.3). Every marker is listed in `docs/_d4_pending/specB_register.md`, which replaces `specA_register.md`. No cost value is pending any more.
- **New in the text:** sections 2.5, 6.5 and 7.8; tests A6 to A12 and S5; requirements R31 and R32; seal G10; Issues 30 to 49; Appendix D. Appendix C keeps the D2 to D3 history unchanged.
- **Checks:** `analysis/spec_v2/v4_spec_sizing.py --check` passes: 65 consistency checks against CAD V4; no D3 leftover outside the history sections; every table well formed; every internal reference to a section, issue, test or requirement found; the pending markers match the register.
