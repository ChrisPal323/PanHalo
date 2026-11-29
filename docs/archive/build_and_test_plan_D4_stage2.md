# PanHalo V2: Build and test plan

**Document E3, revision D4. 23 November 2026 (week 0).** For the founder. It replaces revision D3 of the same day (kept in `docs/archive/build_and_test_plan_D3.md`).

## Start here

**What this plan is.** Your workbook for the next eight weeks. It says what to buy, what to make by hand, in what order, and how to test each thing, from the filter rig (Gate 0) through the first working lid (Rev A) to the lid that looks and works like the product (Rev B), and then the factory glass. The design specification says *what* the lid must do and gives each test its ID and its pass number; this plan says *how* you do each test and what you write down. Nothing in the design has been measured yet: every number below is an estimate or a computer simulation until your tests measure it.

**What changed in D4, in plain words.**
- **The airflow problem found in D3 is fixed on the computer.** The fresh air now runs down the inside of the glass as a thin layer and keeps it clean, and the warm clean air leaving the lid no longer gets sucked back into the inlet. Your first job on Rev A is to check this with fog and smoke, on a real lid, before any production tool is ordered.
- **Three parts changed shape, so the build changed.** The steel basket now has a solid wall and a solid flange, and takes the fumes in only through a small perforated cone at its bottom (section 3.3 tells you how to make it from laser-cut flats). The filter cartridge is wider and its orange cap ends in a lip that blows the fresh air along the glass through a 2 mm slit. The part above the glass is one drum whose outlet seam points 30 degrees up; for Rev A you print it with exchangeable 15-degree and 30-degree seam pieces.
- **The lid sits at the same height on all four pan sizes** (133 mm above the pan rim), with 30 mm of food room under its lowest point.
- **New tests.** A timed fog test on a hot pan, a check that fume stays off the glass, a smoke test at the outlet seam with a thermocouple in the inlet gap, a 20-minute temperature log, a gas-hob test, the drilled "hole ring" experiment, and the battery-heat rule S1 with a dummy cell and a small heater. The test names now follow the specification's IDs (A2, A7, S1 and so on), so you can look a test up in either document.
- **The battery rules are stricter.** No live cell goes into the grip head until a dummy aluminium cell with a 0.3 W heater has passed rule S1. The firmware (version 0.4) adds two automatic behaviours you will see: one speed faster when the cell is warm, and "waiting to charge" (one white segment breathing) when the lid is put on the charger warm.
- **The shopping lists cost more:** $5,168.48 for all three stages (D3: $4,623).
- **Some numbers are not final.** The fan pressure, noise and battery numbers now come from the re-run 1-D model, which landed during this revision. Its central estimate puts Medium above 45 dBA everywhere in the allowed range (45.4 dBA at 3.6 L/s, about ±4 dB), so your noise test decides it, and the lead sets the Medium speed. The temperatures of the parts inside the lid wait for the coupled CFD report, and the cartridge life keeps its D3 value; those are marked as pending (see Tags). The tests do not wait for them.

**What to do this week** (details in section 0).
1. Keep V2 private and book the patent attorney.
2. Send the quotation requests: glass, the stamping house (basket and trim band), the filter maker, the fan maker, the 125 °C deck-board parts.
3. Order the Gate 0 list ($660.39) and the Rev A list ($1,269.17), the clear polycarbonate dome (RB-01) and the other long-lead items.
4. Draw the basket flat patterns (section 3.3) and send them to the laser cutter; print the rig.
5. Compile the prototype firmware for the XIAO board for the first time (section 3.8).
6. Do not cook on gas with any prototype.

**How to use this plan.** Section 0 is this week. Section 1 is the safety rules: read it before you buy a cell or heat a pan. Section 2 is the route at a glance. Section 3 is the build, in the order you will do it. Section 4 is the tests, grouped by stage, each under its specification ID. Section 5 is the calendar, the gates and the money. Section 6 lists problems found in the other documents. Appendix A lists what changed from D3.

### Sources, in order of authority

Later and higher entries win where they differ.
1. The lead engineer's decision record, `docs/V2_lead_decisions.md`, sections 1 to 12 (binding). Section 12.3 is the newest ruling: it sets the humidity criterion and the pass numbers of the fog, seam-smoke and gas tests.
2. CAD V4 as built: `cad/PARAMS_v4.md`, `cad/out_v4/checks.txt`, `cad/out_v4/mass_table.json`; parts to print are in `cad/out_v4/stl/`. Look at `cad/renders/v4_section.png` (labelled cut-through) and `v4_exploded.png` before you build anything.
3. The airflow fix study (`analysis/cfd/fix/exterior_results.md`, `interior_results.md`).
4. `docs/electronics.md` revision 3 (Part A is the prototype electronics) and the prototype firmware `firmware/panhalo_proto/panhalo_proto.ino`, version 0.4, with its host test harness in `firmware/host_test/`.
5. The specification at D4, `docs/V2_design_spec.md`: test IDs and pass numbers in section 9.3, schedule and freeze criteria in 9.4.
6. The cost authority `docs/BOM_and_cost.md` (section 3) and the shopping lists `docs/bom_prototype.csv`. A row ID such as RA-53 or RB-01 means a row of those lists.

**Honesty rules (decision record section 6).** Every performance number here is an estimate until you measure it. Quote smoke capture as a range (about 65 to 85 % of smoke mass per pass) and odour as about half per pass. Never write "eliminates". Until the Rev A gas test has run, the lid is **simulated for induction, ceramic and electric hobs only**.

### Tags

How to read this list: each tag says where a number or a part comes from.
- [WEB Pxx]: seen on the web in that report (web-confirmed). [recalled]: from a knowledge report or memory, not checked online. [unverified]: no source, a placeholder.
- [est.]: a calculated estimate. [calc]: arithmetic done for this plan (the method is given where it matters).
- [CAD V4]: from the CAD model as built on 23 November.
- [CFD fix]: from the airflow fix study of 23 November. It is axisymmetric (the lid treated as perfectly round), steady (no switch-on, no puffs), in still room air, with the steam carried as a tracer that never condenses, and the air-wash is a low-Reynolds-number jet inside a turbulence model, which may misjudge how long it stays on the glass. The interior runs breathe 25 °C air ("comparison runs"); the real fresh air is about 37 °C at Medium, so temperatures inside the lid will be roughly 10 to 12 K higher once the coupled runs land.
- [model D4]: from the 1-D system model re-run for the D4 geometry (`analysis/model/results/v2_fix.md`, 23 November 16:44), calibrated against the fix study and breathing the warm make-up air. An estimate: the noise carries about ±4 dB.
- `[pending D4 model]`: a D3 value kept until the coupled final CFD report (`analysis/cfd/fix/fix_final.md`) or a later model run replaces it. Every marker is listed in `docs/_d4_pending/plan_register.md`.

### Words this plan uses

How to read this table: the left column is the word, the right column what it means. They are the same words as the specification.

| Word | Meaning |
|---|---|
| **Fresh-air inlet** | The lower gap: the dark shadow gap, about 5 mm, between the drum's bottom edge and the glass, all the way round. Room air comes in here. That room air is the **fresh air**; its temperature is called the **make-up air temperature** |
| **Clean-air outlet, the seam** | The upper gap: one thin seam round the drum, aimed 30° up. The filtered air leaving it is the **exhaust** |
| **Air-wash slot, air-wash nozzle, air-wash** | Under the glass the fresh air runs outward in the **air-wash slot** above the orange cap, leaves through the **air-wash nozzle** (the 2.0 mm slit between the cap's lip at r 76 and the glass) and runs down the inside of the glass as a thin fast layer, the **air-wash** |
| **Power puck** | Drum + neck + grip head: the part you twist off. The **drum** is its Ø123 body (it holds the fan); inside it, the **lower drum** (deck, skirt, bellmouth, the seam's lower lip) and the **cap band** (top skin, the seam's upper lip). The **grip head** (Ø74) holds the battery, the button and the light ring |
| **Deck board, head board, flex** | Production electronics: the deck board in the drum (fan power stage), the head board in the grip head, the flex through the neck |
| **Basket** | The Ø148 stainless part under the glass: **basket drum** (its solid wall; never just "drum"), **flange** (solid, r 50 to 74), **perforated cone** (r 50 to 41, the only place fumes enter), **drip dish** (Ø82 in production), **ledge ring** (the filter frame seals on it), **flame-trap sleeve** (two layers of 40-mesh inside the cone) |
| **Cartridge** | The replaceable filter: orange **cap** with the **nozzle lip** and 12 **ribs**, the **frame** (Ø146) with the **pleat pack** (Ø138 field), the **chimney** with the **carbon honeycomb**. Under the pack is the **dirty plenum**, above it the **clean plenum** |
| **Food room** | Height from the pan-rim plane up to the lid's lowest point. **Seat plane**: the level where every pan's rim meets the silicone rim |
| **Fume at the glass** | The fume concentration next to the glass as a fraction of the concentration in the exhaust (lower is cleaner glass) |
| **Escaped / captured pattern** | The two ways the air outside the lid can settle: escaped (the exhaust rises away) or captured (it curls down and the inlet swallows it) |
| r, z | Radius from the lid's axis and height, in mm. z = 0 is the glass top surface at the edge of the hole; z is negative below it |

**Speeds.** Low / Medium / High = 3.0 / 4.0 / 6.0 L/s of room air (lead D5, 9.3). Medium is a firmware set-point that may be set anywhere from 3.60 to 4.00 L/s so that Medium meets 45 dBA at 1 m; the prototype firmware starts at 3.65 L/s. On the model's central estimate no set-point in that range reaches 45 dBA (45.4 dBA at 3.6 L/s, 46.9 dBA at 4.0 L/s) and the exhaust limit of 75 °C is reached at 3.56 L/s [model D4], so the lead sets the value with your A5 measurement (lead 11 item 5: the exhaust limit wins). One button: first press Medium; short presses Medium → High → Low → Medium; hold 1 s for off. No Auto mode. The firmware steps up one speed by itself when the exhaust passes 85 °C or the cell passes 52 °C, runs on to cool a hot lid, and stops the fan on the fire trip.

---

## 0. This week (week 0: 23 to 29 November)

Do these in order. Thanksgiving is Thursday 26 November and December parcels are slow: order everything with a lead time now.

1. **Keep V2 private** (lead §6). Book the patent attorney's read of US 12,185,869 B2 and plan the provisional filing. Until it is filed: no public photos, video, renders or dimensions; a one-page confidentiality note for every user tester and panelist; drawings to suppliers show only their own part.
2. **Send the quotation requests (RFQs).** The full wording for each is in `docs/BOM_and_cost.md` section 1 and spec section 0.4; take every drawing from CAD V4.
   - **Glass**: the RFQ table in 3.12 below, to four lid factories to get two written answers. No holes other than the centre hole.
   - **Stamping house: the stepped basket and the trim band** (decision record 12.3 item 12). Ask for **both perforation routes**: holes cut after the basket is formed, and a flat blank perforated before forming. Limits for either route: open area 12.0 cm² or more after forming; no hole longer than 2.0 mm; no burr on the food side. The costed baseline stays "cut after forming".
   - **Filter maker**: the cartridge at the CAD V4 sizes, and a price for a **spare cap with a 1.5 mm nozzle** (the first fallback, lead 12.2 item 4).
   - **Fan maker**: price, tooling and samples, at the D4 acceptance points of spec 5.1 (re-issued from the 1-D model: at least 125 Pa at 5.10 L/s hot for Medium 4.0 L/s, at most 5,030 rpm and 3.1 W; maximum speed 7,400 rpm).
   - **Deck-board parts**: a 5 V boost converter, a motor driver and a micropower Hall switch that run at 125 °C ambient (none is confirmed yet; lead 12.1 item 5 (c)).
3. **Order the Gate 0 and Rev A lists** (`docs/BOM_and_cost.md` 3.1 and 3.2). They include the Delta bench blower (G0-20, required), the donor mini-pleat panels (G0-22: buy one and measure it before buying more), the neutral-cure potting silicone (G0-23), the fog machine (RA-50), the S1 heater (RA-47), the NTC test plugs (RA-48), the second temperature logger (RA-49), the CO alarm (RA-55) and the gas hob if you need one (RA-54).
4. **Order the long-lead Rev B items now**: the clear polycarbonate (PC) dome RB-01 (the Rev A fog test in week 3 needs it), the hole-ring drill and tape RB-26, the OEM cartridge samples RB-13, the glass samples RB-14 and RB-15, the outrunner and ESC sets RB-20, the second thermocouple set RB-28.
5. **CAD this week** (you, in your own CAD tool, from the CAD V4 files):
   - the basket flat patterns (3.3) as DXF files for SendCutSend (RA-53), and the basket assembly jig;
   - the rig: duct, nozzles, flat-sheet holder, cartridge box (3.1);
   - the test-cartridge frame and cap prints (3.2), checked against `cart_frame.stl` and `cart_cap.stl`;
   - the Rev A drum around the 7530 with its seam inserts (3.6);
   - the 7-blade wheel and its hub for the motor you ordered (3.10), so RB-19 can be ordered as soon as it is drawn.
6. **Firmware: compile version 0.4 for the XIAO RP2040 for the first time** (3.8). It has only ever run on a desktop test harness.
7. **Buy or borrow the safety kit before any hot or lithium work** (section 1): the extinguisher and fire blanket (G0-18), the CO alarm (RA-55), the charging bag (RA-41), safety glasses, cut-resistant gloves, P2/N95 masks.
8. **Book the makerspace**: an enclosed printer with a hardened nozzle that reaches 310 to 340 °C (for PPS-CF), a drill press that runs slowly, an oven you can check with a thermocouple. Ask about its winter-break hours and its rules on student IP.
9. **Find your spaces**: a window for the rig exhaust; a room where the room-level smoke test (T7) will not set off a building alarm; a gas hob you may use for the Rev A gas test (not a cassette butane stove).
10. **Do not cook on gas with any prototype** until the gas tests (A3 gas run, A10) have run (lead 9.4, 12.1 item 4).

---

## 1. Safety rules

These apply at every stage. Each test repeats its own limits. How to read this table: one row per hazard and the rules for it.

| Hazard | Rules |
|---|---|
| **Lithium cell** (lead 9.5, 12.1; `docs/electronics.md` A11) | Never solder to a cell. The 30Q (RA-10) is a flat-top cell, always used with its 1S protection board rated 5 A or more (RA-11). A 5 A fuse within 50 mm of the cell's positive terminal and the resettable 72 °C cut-off (RA-17) are in place from the very first power-up. XT30 pack connectors, never JST-PH. At least 1 mm of insulation between the cell and any board. Charge only while you are in the room, on a tile or metal tray, in the charging bag (RA-41), away from the hob, never on a warm lid (the one controlled exception is E2 step 4), never overnight. Never charge a cell that is below 2.5 V, dented, or has a damaged wrap: take it to a battery drop-off point. Charge only at 5 to 43 °C: with the charger's CE wire (W20) the firmware waits by itself (one white segment breathing); without it, unplug when one segment blinks red. **Dummy cell first in every new thermal situation** (first hot cook, gas, fan-off): the 18 × 65 mm aluminium slug with a thermocouple (RA-12, RB-29), never a dead or discharged Li-ion cell. **No live cell goes in a grip head until the dummy cell with the 0.3 W heater has passed rule S1 in that head** (4.4). **Abort any live-cell test at 55 °C cell surface**: firmware 0.4 logs `CELL_55_ABORT_TEST` there and blinks the lit segments red. From 52 °C the firmware runs the fan one speed faster (`CELL_STEPUP_ON`): that is a cooling aid, not a reason to stop. It stops discharge at 65 °C (30Q profile) or 58 °C (35E profile). The protected 35E (RA-09) is for cold bench work only (rated to 60 °C). No TP4056/DW01 or MT3608 boards. If a cell gets hot, swells, hisses or smokes: unplug, lift it with tongs into a metal pot with a lid, take it outdoors if safe, ventilate, do not breathe the fumes. Plenty of water is acceptable on a burning lithium-ion cell; never on burning oil |
| **Hot surfaces** | The stainless mule, the basket and the pan exceed 100 °C, and in a fan-off soak the mule stays hot for 20 minutes or more. Oven mitts; label it HOT; cool it on a trivet. Lift any lid by the grip head only. Read stainless temperatures only on a dot of high-temperature black paint or Kapton |
| **Hot oil and fire** | No deliberate oil fires at home: the flare test S3 is lab-only (4.9). Oil never above 250 °C (thermocouple in the oil), never unattended. Within reach: a metal lid or baking sheet, the fire blanket and the extinguisher (G0-18). Never water on oil. Working smoke alarm. In a pan fire: heat off, leave the lid on |
| **Smoke and fog** | Fog machine (RA-50) with water-glycol or glycerin fluid only, never an oil-based haze fluid near a hob. Keep the machine itself off the stove; feed the fog through its metal tube. Air the room after each run. Never disable a building smoke alarm; run smoky tests only where they are allowed; vent the rig outdoors |
| **Gas hob** (lead 9.4, 12.1 item 4) | **No gas cooking with any prototype until the gas tests (A3 gas run, A10) have run and the lead has set the fire thresholds.** On the gas runs themselves: the fire stop in log-only mode (`ALLOW_GAS_SURVEY_MODE = true` and the serial command `gasA3`; it ends at the next reset), the 170 °C thermostat in the fan supply as the only fire cut, the dummy cell, a second person at the hob with the fire kit, never on the PC dome. Flame inside the pan base. **CO alarm (RA-55) in the room, and ventilate between runs** (the runs themselves are in still air). Never a cassette butane stove (a 12 in pan overhangs it and heats the canister). A portable propane stove only where its instructions allow it: many are for outdoor use only. Set `ALLOW_GAS_SURVEY_MODE` back to false and upload again afterwards |
| **Clear PC dome** (RB-01; K10) | Fan on, induction or electric only, pan at 230 °C or less, never unattended, never gas, never fan-off tests (S2) or the fire test (S3). With the fan off it reaches 120 to 140 °C and sags. If the fan stops for any reason (fault, low battery, USB), turn off the heat and lift the lid off with oven gloves; after a fire stop or a flame, turn off the heat and leave the lid on, even if the PC distorts. **The first hot run on each PC dome uses a 180 °C pan**, with thermocouples on the inside of the PC at r about 85 (just past the nozzle), 110 and 130 (near the rim); go to 230 °C only if the PC stays below 100 °C. **Stop if the PC passes 110 °C anywhere.** For reference, the fix study puts the glass at about 52 °C mean and 82.5 °C at its hottest at Medium over a 230 °C pan with 25 °C make-up air [CFD fix]; with the real, warmer make-up air it will be higher (coupled runs pending). Clean with mild soap and water only: alcohol and many degreasers craze PC |
| **Glass** | Safety glasses and cut-resistant gloves for every glass test. Tape the glass and work inside a large cardboard box. Never thermal-shock polycarbonate or annealed glass. Never drill, cut or grind tempered glass (the Walfos donor lid RA-04 is tempered: take its rim off, never drill it) |
| **Rotating parts** (3.10) | A printed wheel spins up the first time inside a closed clear guard box, glasses on, nobody in the plane of the wheel. Every wheel gets a proof spin before it goes into a puck. Hold the ESC throttle at zero while you power up. Never stop a wheel by hand. The Delta bench blower (G0-20) is an 18 W fan with an open inlet: fingers and sleeves clear |
| **Cutting and drilling** | Clamp every workpiece: a hole saw grabs thin sheet and spins it. Glasses on; no gloves, loose sleeves or loose hair at the drill press. Cut stainless edges are sharp: deburr. Never laser-cut polycarbonate (it chars and gives off toxic fumes) |
| **Laser sheet** | A line laser of 5 mW or less, 532 nm goggles, beam below eye level, nobody else in the room |
| **Dust, solvents, silicone** | Glass-fibre media, cut mini-pleat panels and carbon dust: nitrile gloves, long sleeves, P2/N95 mask, glasses; cut outdoors or under extraction; clean with a damp cloth, never compressed air. Isopropyl alcohol: small amounts, ventilated, no flame. Let silicone cure in a ventilated place; RTV108 (G0-13) gives off acetic acid while it cures |
| **Food** | Food cooked under a prototype with printed or bonded parts in the drip path is for you only, or the bin (K09 §8.5). Odour panelists smell; they do not taste |

---

## 2. The path at a glance

How to read this table: one row per stage, what you have at its end, when, and the gate that closes it.

| Stage | What you get | Weeks | Gate |
|---|---|---|---|
| **Gate 0** | The filter rig with the Delta bench blower and your V1 blower; test cartridges cut from donor mini-pleat panels and pleated from glass media; measured fan curves; the media choice; the pressure across the cone, the pack and the carbon on the rig | 0 to 2 | **G0**, end of week 2 |
| **Rev A** | The works-like mule. The air tests run on the clear PC dome (fog, fume on the glass, seam smoke, the hole ring, the 1.5 mm cap); the heat tests run on a metal basting-cover dome (20-minute sear log, rule S1, heat, gas). Printed hub, nut and drum around the Same Sky 7530 blower; the stepped steel basket; test cartridges; tethered electronics | 1 to 4 (tests in week 3) | **GA**, start of week 4 |
| **Rev B fan** | A printed Ø80 wheel on an outrunner with a sensorless ESC, balanced and proof-spun (planned route); the 7530 under a taller cap as the fallback | 0 to 3 | GA |
| **Rev B** | The looks-like, works-like unit at production height: PC dome, printed drum and grip head, the 12.5 in rim ring, electronics tethered from the Rev A box until the head and deck boards arrive; then moved onto a tempered-glass sample. It repeats the air tests at production height and carries the user, noise, filter-life and safety tests | 4 to 8 | **GB**, week 8 (freeze for tooling quotes) |
| **Glass samples** | RFQ to four lid factories; 5 to 10 samples from two | 0 to 7 | **G1**: answers in week 2, samples in weeks 4 to 7 |

At week 8 you decide whether this is the prototype you are happy with and freeze it for tooling quotes (spec 9.4). Section 5.3 lists what must be true. The air-wash and the outlet seam are the main risks: they are checked first (week 3), and again on Rev B and on glass.

---

## 3. Build

Sizes are CAD V4 as built (lead 12.2 item 10) unless a step says "prototype". Print every part you can from `cad/out_v4/stl/`; the STEP assembly is `cad/out_v4/panhalo_v4_assembly.step`. Where a prototype part must differ from production (thicker steel, a taller drum for the 7530, a dome that is not the glass), the step says what differs and what that does to the measurement.

### 3.1 Gate 0: the filter rig

**Goal.**
- A rig that measures flow, pressure drop (Δp) and single-pass particle capture of flat media and of whole cartridges in their basket, repeatable to ±5 % in Δp and ±5 points in efficiency (test F0).
- Split taps that measure the three parts of the fume path separately: the perforated cone with its mesh, the pleat pack, and the chimney mouth with the carbon.
- Measured curves for your V1 blower, the Delta bench blower and the 7530.

**Parts.** How to read this table: what each item is for and its shopping-list row. Prices are in the lists.

| Item | Use | Row |
|---|---|---|
| Delta BFB1012VH-AF00 bench blower (97 × 33 mm, 12 V, 1.5 A, 18 W, 486 Pa shut-off), **required** (lead 9.7). Speed by supply voltage (7 to 13.2 V) and the rig's throttle gate; never on the cell | Bench suction; reaches the High-speed points | G0-20 |
| Bench power supply 0-30 V, 5 A, current limit | Delta and V1 speed; electronics bring-up later | G0-02 |
| Your V1 blower | Quiet low-flow source; about 3.7 L/s cold through the D4 lid on the bench, 2.3 L/s with hot gas [model D4]: Low and Medium cold-equivalent points only. Measure its frame, wheel and label | G0-01 |
| Sensirion SDP810-500Pa ×2 and SDP810-125Pa | Nozzle Δp; split taps; leak checks | G0-03, RA-38 |
| 2 × Plantower PMS5003 (or 2 × Sensirion SPS30; the same model for both) | Upstream and downstream particles | G0-05 |
| Logger microcontroller | Reads the sensors, one CSV line per second | G0-04 (see B below) |
| INA219 current/power breakout | Fan electrical power (the firmware does not log it) | RA-23 |
| Printed rig parts (PETG; cold side only) | Ø100 duct, three nozzles, flat-sheet holder, cartridge box, well plate, throttle gate | G0-06 |
| Smoke sources: incense, smoke pellets, smoke pen | Aerosol; leak finding | G0-15 |
| Rig wiring, silicone tubing | | G0-17 |
| RTV108 sealing silicone (acetoxy cure) | Rig joints and the basket joints only, **never filter media** (its acetic acid would load the carbon and taint odour tests) | G0-13 |
| Hot-wire anemometer, **optional** (lead 9.7; borrow one if you can) | Cross-check of the nozzle calibration | RA-45 |
| Not in the lists: a 30 to 60 L clear storage tote with lid, a small 5 V fan, a hot plate, a small stainless cup, canola oil, 99 % isopropyl alcohol, polyethylene film | Aerosol box and sources; media discharge; release film for potting | [unverified]; own or sundries |

**Tools.** Printer, fine-tooth saw, long serrated knife, deburring tool, multimeter, soldering iron, kitchen oven checked with a thermocouple, caulking gun or 20 to 60 mL syringe, flat spatula, bone folder, 1 mm steel rod.

#### A. The rig

Layout (suction; room air enters at the left):

```
room air -> TOTE (aerosol source + mixing fan) -> NOZZLE -> duct: upstream PM sensor, tap p1
         -> TEST SECTION (flat-sheet holder, or the cartridge box with basket and cartridge)
         -> tap p2, downstream PM sensor -> THROTTLE (sliding gate)
         -> BLOWER (Delta BFB1012VH or V1) -> hose out of the window
```

1. Print a Ø100 mm duct in short flanged sections. Seal each flange with a ring cut from 1/16 in silicone sheet (RA-32) and four screws.
2. Print three long-radius inlet nozzles and sand the inside smooth to 400 grit:
   - **30 mm throat** for cartridges and fans, 2 to 8 L/s: about 11 / 17 / 20 / 45 / 80 Pa at 3 / 3.65 / 4 / 6 / 8 L/s [calc, Cd 0.97];
   - **12 mm throat** for flat sheets: about 6 Pa at 0.34 L/s, which is 5.3 cm/s through a Ø90 sample [est.];
   - **5 mm throat** for leak checks.
3. Mount the nozzle in the tote wall, inlet inside the tote. Measure the nozzle Δp between the tote and a ring of four 1 mm static taps at the throat.
4. Tote: the small fan stirs the air; one Ø50 open port lets room air in; the aerosol enters through a metal tube.
5. Put each PM sensor **inside** the duct on a printed sled, so its own fan sees the same pressure on both sides; bring the cable out through a sealed grommet; keep each sensor at least three duct diameters from the test section.
6. Taps p1 and p2: 1 mm holes in the duct wall, half a diameter before and after the test section.
7. Throttle: a printed sliding gate before the blower.
8. Exhaust: a hose out of the window or into a fume hood. Never into the room.

#### B. The rig logger

- One CSV line per second over USB: `t_s, Q_noz_Pa, Q_Lps, dP_1_Pa, dP_2_Pa, dP_3_Pa, PM1_up, PM25_up, PM1_dn, PM25_dn, T_air, RH, V_fan, I_fan, P_fan`.
- The SDP810s all have the same I²C address, so they need separate I²C buses (or an I²C multiplexer). The two PM sensors each need a serial input.
- The listed XIAO RP2040 (G0-04) can do it: put one bus on D4/D5 (I2C1) and a second on D2/D3 (I2C0, GP28/GP29), and read the second PM sensor with the arduino-pico core's PIO serial port (`SerialPIO`) on a spare pin. A Raspberry Pi Pico (about $4, not in the lists) brings both buses and both serial ports out on labelled pins and is easier. Either is fine.
- The INA219 shares a bus (it has its own address).

#### C. Calibration

1. **Bag in a box** (primary; needs no anemometer): a thin 50 L bag inside a rigid box of known volume on the blower outlet; time it from flat to full (10 s at 5 L/s). Do it at three flows and fit the 30 mm nozzle's discharge coefficient Cd.
2. If you have the anemometer (RA-45, optional): traverse a printed Ø50 calibration duct (2 m/s at 4 L/s) at 10 points on two diameters, at three flows. Expect the two methods to agree within 5 to 10 %.
3. If Cd differs from 0.97 by more than 5 %, check the nozzle surface and the taps before trusting it.
4. Calibrate the 12 mm nozzle the same way over its range.

#### D. Flat-sheet holder

- Two printed flanges clamp the sheet between 1/16 in silicone rings, Ø90 exposed; a coarse printed grid (80 % open) on the downstream side stops the sheet bulging.
- Leak check: clamp an aluminium-foil disc and set 60 Pa across the holder. Use the **5 mm** nozzle, read on the SDP810-125Pa (zero it first): 0.2 Pa or less, a leak of about 0.01 L/s, 3 % of the 0.34 L/s sheet flow [est., Cd 0.9].

#### E. The cartridge box and the split taps

The basket and cartridge do not fit a Ø100 duct, so they hang in a box that copies the space under the dome.
- A sealed box about Ø200 × 120 mm (printed, or a stiff food container). Tap p1 moves to the box wall.
- Its lid is a printed **well plate** that copies the hub well: a Ø70.4 bore with the three L-slots (horizontal leg z −9.6 to −8.0, 20° turn), room for the G4 lip seal, and the **six posts at r 58** (Ø3) that the cap is pulled up against in the lid. Take the shapes from `hub.stl` and `nut.stl`. Print the posts so the cap's top face at r 58 sits where it does in the lid (z −15.7).
- The basket hooks onto the cartridge (3.3); the pair hangs from the well plate by the chimney bayonet, as in the lid. Air enters the box from the upstream duct, enters the basket only through the perforated cone and its mesh, spreads in the dirty plenum, rises through the pack, collects under the cap and leaves up the chimney through the honeycomb into the downstream duct. On the rig the nozzle lip and the air-wash play no part.
- **Split taps** (used by F1 and F3), on any basket and on the cartridges that carry the cap tap (C1, C3):
  - **dirty plenum**: a 1 mm stainless or brass tube pushed through one cone hole from outside, its tip 3 mm into the dirty plenum, the gap round it sealed with a dab of putty; pull it out after the measurement (one hole of 701 is blocked meanwhile);
  - **clean plenum**: a 1 mm tube through the printed tap boss in the cap at about r 50, tip 2 mm below the cap's underside;
  - the three SDP810 channels then read: box → dirty plenum (**cone + mesh**), dirty → clean plenum (**the pack**), clean plenum → downstream duct (**chimney mouth + carbon**).
- **Cone with and without the mesh.** Run the cone once with the flame-trap sleeve and once with it lifted out (its RTV dots cut; refit after). The difference is the mesh's own loss, which matters because the prototype mesh is not the production mesh (3.3).

**Time.** Rig: 3 to 4 days (print 1 to 2 days, assemble and wire 1 day, calibrate half a day).

**Done looks like.** Rig repeatable within ±5 % on Δp and ±5 points on efficiency (F0); empty-rig particle ratio between 0.95 and 1.05 after swapping the sensors; curves for the V1 blower, the Delta and the 7530.

### 3.2 Test cartridges (and the spare cap with a 1.5 mm nozzle)

**What you build.** Flat mini-pleat discs with up-flow, as CAD V4 draws them (lead 9.2, 10.2 item 3): a Ø138 pleat field, 10 mm pleats, potted into a printed Ø146 frame, under a printed cap that ends in the nozzle lip with 12 ribs, with the carbon plug in the chimney.

**Geometry** (CAD V4; files `cart_cap.stl`, `cart_chimney.stl`, `cart_frame.stl`, `cart_honeycomb.stl`, `cart_seal_g4.stl` in `cad/out_v4/stl/`). How to read this table: one row per piece, with its CAD V4 size.

| Piece | CAD V4 size |
|---|---|
| **Cap** (ember orange; 1.2 mm wall) | Top surface = the air-wash slot floor: a cone from (r 42, z −13.5) to (r 74, z −17.9), raised to −12.7 inside r 40. **Nozzle lip** at r 76, its crest at z −16.54, 2.0 mm below the glass underside at r 75.5. **12 ribs**, 1.0 mm wide, from r 72.5 to the lip, 2.04 mm tall at the lip so that they touch the glass and set the 2.0 mm gap. Skirt r 72.0 to 73.2 down to z −21. Underneath: the **flared chimney mouth** (15.0 cm² at the rim of the carbon). The nut's six posts land on the cap at r 58 (z −15.7) |
| **Chimney** | Wall r 33.5 to 35.0 (Ø70.0 in the Ø70.4 well bore), z −13.75 to +8.25; three bayonet ears (r 36, 8° wide); lip seal G4 at z +1 to +2; a pocket for the interlock magnet in the rim |
| **Carbon honeycomb** | Ø66 × 22 mm, 200 cpsi, z −13.75 to +8.25 (its top is 1.25 mm below the inlet guard in CAD V4: a tracked open item, the spec asks 3 mm) |
| **Frame** | Wall r 72.0 to 73.0 (Ø146), z −21 to −31; bottom flange r 66 to the wall, 1.0 mm, carrying the pleat ends; two comb ribs (1.4 mm wide, 1.0 mm deep) under the pack at y = ±30 mm. Its lower outer edge seals on the basket's ledge ring: there is no gap down the side of the filter |
| **Pleat pack** | Straight parallel pleats, field Ø138 (r 69), 10 mm deep (z −21 to −31), 2.5 mm pitch (about 55 pleats across, mouths about 1.4 mm); about 0.121 m² gross and 0.108 m² net [est.] |
| **Potting** | 0.9 mm ring at the frame: the only seal between dirty and clean air |

**Prototype additions to the printed parts.**
- On the frame's outer face, **three bayonet lugs** for the basket: 3.0 mm wide, 1.5 mm tall, standing 1.3 mm proud of the frame (r 73.0 to 74.3), centred at z −24.5, 120° apart. Print them 0.3 mm taller at the top (you sand them to set the basket height, 3.3 step 12). Thicken the frame wall inward behind each lug (there is room in the potting zone).
- On cartridges C1 and C3, a tap boss in the cap at about r 50 for the clean-plenum tap (3.1 E): a 1 mm hole, closed flush with the cap top by a small silicone plug whenever the cartridge is in a lid.
- No G5 bead on the skirt: on the prototype the frame seals on the ledge instead (3.3).

**Make at least five.**
- **C1, C2: donor-panel discs** (route A) for fit, flow and pressure. C2 is the sacrificial "smoke" cartridge for the fog and incense tests (fog and incense load a cartridge). A donor panel's media is probably a charged synthetic: identify it in F1; if it is, these discs serve fit, flow and pressure only.
- **C3, C4: hand-pleated discs** (route B) of the chosen glass media: C3 for loading (F3), C4 as the reference. Efficiency and life come from these. If the glass media has not arrived by week 2, build Rev A's cartridges from donor panels and add the glass ones later.
- **C5: a donor disc on the spare 1.5 mm-nozzle cap** (A12; see the end of this section).
- If the clear dome is not the glass shape, the caps used on it may need adjusting (3.4 C).

Wear the dust kit for every cutting step. Only scrim-covered glass media goes into anything that cooks (K09).

**1. Print the frame and the cap.** PPS-CF (RA-25), annealed; PAHT-CF (RA-26) only for electric and induction runs. Not PETG or PLA: the cap runs at about 74 to 81 °C in use [pending D4 model] and 120 to 130 °C in a 60-minute fan-off soak (K09), and hot-side parts are rated 120 °C continuous (lead 9.4). Dry the spool, anneal a coupon first and scale for the shrink you measure.
- Frame: from `cart_frame.stl`. For a hand-pleated pack give the comb ribs teeth about 1.0 to 1.2 mm thick at 2.5 mm pitch, 2 to 3 mm deep, that sit in the pleat valleys, and print two loose toothed bars for the top face; for a donor pack, plain bars (its own beads or threads hold the pitch). The bottom edge must be flat: lay it on a glass plate; a 0.1 mm feeler must not pass anywhere.
- Cap and chimney: from `cart_cap.stl` and `cart_chimney.stl`, as one print or two parts bonded with the potting silicone. Solid walls for the skirt and the chimney (at least four perimeters, 100 % infill below the cone): a printed wall that leaks lets dirty air bypass the filter. A ledge inside the chimney at z −13.75 so the honeycomb cannot slide down; the magnet pocket; the G4 groove.
- **Ribs.** Check each rib with calipers: 2.0 mm tall at the lip, measured along the lid's axis from the lip crest to the rib's top line (CAD 2.04 mm). The ribs set the nozzle; a rib 0.2 mm short changes the gap by 10 %.
- Paint only the visible outer rim ember orange (heat-rated paint), if you want the look. Nothing on the slot floor or inside.

**2a. Route A: cut a disc from a donor panel.**
1. Measure the panel: pleat depth, pitch (count the pleats over 50 mm), media thickness, what holds the pleats (glue beads or threads). Cut a sample for F1.
2. **Pleat depth must be 10 mm (9.5 to 10.5).** A deeper pack does not fit D4: the clean plenum under the cap's outer edge is only about 2.6 mm [CAD V4] and the dirty plenum over the flange about 4 mm, so 2 mm more pack would close one of them. A different pitch changes the media area roughly as 1 / pitch: note it.
3. Mark a Ø140 circle (1 mm of each pleat end is buried in the potting; the open field stays Ø138). Clamp the panel between two printed plates with a Ø140 hole so the pleats cannot splay.
4. Cut round the plate with the serrated knife or the fine-tooth saw, short strokes, outdoors. Do not crush the pleat ends.

**2b. Route B: pleat a flat strip on a simple comb.**
1. **Cut the strip**: 142 mm wide and about 1.15 m long (57 pitches × 2 flanks × 10.1 mm [calc]), about 0.16 m² per cartridge; 1 m² of media makes about six.
2. **Score the folds**: a printed guide with a notch every 10.1 mm; crease each line over the 1 mm rod with the bone folder, alternating faces. Glass media cracks at a sharp fold, not at a round one.
3. **Fold the accordion** loosely by hand.
4. **Pleat on the comb**: a flat PETG plate about 150 × 150 mm with straight parallel ribs 1.0 to 1.2 mm thick and 4 mm tall at 2.5 mm pitch (about 57 ribs). Press the accordion onto it so each rib enters one valley; put a second comb on top, ribs into the other valleys; clamp the two at 10 mm pack depth with corner spacers.
5. **Fit the comb bars**: lift off the top comb, set the frame over the block on its toothed bottom ribs, lay the two loose bars on top with their teeth in the top valleys, tack them to the frame with a dot of potting silicone; let it skin for an hour.
6. **Cut round** along the inside of the frame wall with the serrated knife, leaving about 1 mm of pleat inside the potting annulus.

**3. Pot the pack into the frame.** Neutral-cure silicone only (alkoxy or oxime), rated 140 °C or more on its data sheet (G0-23, RA-35; lead 9.2). Not RTV108 (acetoxy), not a two-part polyurethane (typically rated 80 to 120 °C, K06 [recalled]).
1. Lay the frame, bottom face down, on polyethylene film on a flat plate; centre the disc with three printed spacer clips.
2. **First lift**: fill the annulus between the disc and the frame wall to half its depth (about 5 mm). Work the silicone into every pleat end with the spatula: each channel end closed for about 3 mm. Fillet it where it meets the frame. Cure 24 h (one-part silicone cures from its open surface inward).
3. **Second lift**: turn it over and fill the other half. Cure 24 to 48 h. Press a pin into a test bead from the same tube: if it is still soft inside, wait.
4. Hold it to a light: every pleat end buried, no bubbles or channels in the potting line.

**4. Pot the frame to the cap.** Set the frame's top edge into the cap skirt. Run a bead of the same silicone round the joint inside (through the chimney, before the plug goes in) and outside. Cure 24 to 48 h. The frame's bottom edge must stay flat and square to the axis: it seals on the basket's ledge.

**5. Bake and air.** 2 h at 60 to 70 °C, then at least 48 h in moving air before any carbon or odour test (K06).

**6. Honeycomb plug.**
- Saw 22 mm slabs (and one 16 mm slab for the carbon comparison, F2) from the 100 × 100 × 50 mm blocks (G0-10, G0-11), channels through the thickness.
- Core each slab to Ø66 with the 70 mm hole saw (RA-03; check its kerf first): dry, slow, vacuum at the cut, outdoors, mask on.
- A band of silicone cord (RA-33) round the plug seals it in the chimney, so you can swap 200 / 300 cpsi and 16 / 22 mm plugs. It sits on the z −13.75 ledge.
- Dry plugs 2 h at 100 °C before weighing. Expect about 26 g per 22 mm plug [CAD V4].

**7. Magnet and seals.** Bond an N42SH disc (RA-20) into the chimney-rim pocket with the potting silicone. G4: silicone cord in the groove round the chimney at z +1 to +2, about 0.4 mm interference in the Ø70.4 bore.

**8. Leak-check every cartridge** on the rig, plug out.
- **Frame, joint and cap**: stretch cling film over the whole underside and tape it to the frame's bottom edge, so air can enter only through the frame wall, the frame-to-cap joint and the cap. Connect the chimney to the downstream duct through the well plate. With the 5 mm nozzle set 50 Pa across: a nozzle reading of 12 Pa or less is a bypass of 0.08 L/s or less, 2 % of Medium [calc, Cd 0.9]. Above that, find the leak with the smoke pen and re-seal.
- **Potting line (scan)**: remove the film, mount the cartridge in the open well plate so its underside is in room air, run the rig at Medium flow, and move the smoke pen or an incense stick slowly 5 mm under the potting line all the way round, then under the middle of the pack. Mark and re-seal any spot where the downstream sensor reads more than twice the mid-pack reading.

**9. Record** each cartridge: ID, route, media, pleat depth and pitch, net field diameter, mass with and without the plug, the rib heights, the leak readings.

**The spare cap with a 1.5 mm nozzle** (RA-52; lead 12.2 item 4: the first fallback if fume reaches the glass). The 1.5 mm nozzle needs the **lip crest 0.5 mm higher** (closer to the glass) **and the 12 ribs 0.5 mm shorter** (1.5 mm at the lip), with the cone from r 42 to r 74 unchanged, so the slot upstream of the lip stays 4.1 mm deep. Lowering only the ribs would leave the gap at 2.0 mm, because the nut's posts, not the ribs, hold the cap's height. Two ways to get the file:
- with the CAD script, on your own computer: `python3 cad/panhalo_v4.py --out cad/out_v4_noz15 --set nozzle_gap=1.5 --no-step --no-viewer --no-interference`, then take `cart_cap.stl` from that folder;
- or in your CAD tool from `cart_cap.stl`: raise the lip crest 0.5 mm and trim the ribs.
The net nozzle area drops from 9.25 to about 6.9 cm² [calc]. Build cartridge C5 on it from a donor disc and label the cap "1.5". It is a change to the cap only, which is why the lead chose it as the first fallback.

**Time.** Donor-panel cartridge: about 1.5 h of work plus two potting lifts and the frame-to-cap joint (24 to 48 h each). Hand-pleated: about 4 h the first time, about 2 h later, plus the same cures. Print frames and caps in batches. Honeycomb plugs: 1 to 2 h.

### 3.3 The stepped steel basket

**What production looks like** (CAD V4; spec 3.2 rows 34 to 39). 0.35 mm 304 or 316, drawn in one or two draws:
- the **basket drum**: Ø148 outside (inside r 73.65), solid, with a rolled rim whose top is at z −19.4;
- the **flange**: solid, r 50 to 74, its underside at z −36.0 at r 50 falling 1.0 mm outward to −37.0 at r 74 (it drains grease to the basket drum's corner, away from the cone);
- the **perforated cone**: from (r 50, z −36) down to (r 41, z −43), 38° from horizontal, 11.4 mm along its slope, 32.6 cm² gross; standard perforation **R1.5 T2.0** (1.5 mm holes on a 2.0 mm 60° staggered pitch), 5 rows, 717 holes, **12.67 cm² open**; the lowest hole edge 1.1 mm above the dish floor (so a grease film cannot bridge into the holes), the highest 1.06 mm below the bend. **This cone is the only place fumes enter;**
- the **drip dish**: solid, Ø82, underside z −43.0, the lowest point of the lid (30.0 mm above every pan rim);
- the **ledge ring**: r 72.6 to 73.65, 0.4 mm, welded at z −31.05; the cartridge frame seals on it;
- the **flame-trap sleeve**: two layers of 40-mesh 304 (0.18 mm wire, 0.455 mm opening) formed as one ring inside the cone, 28.7 cm² of mesh face.

**What the prototype keeps and what it changes.** The prototype is cut from 0.76 mm 304 by SendCutSend (RA-53, two sets; the thinnest 304 they stock, P04) and bonded by hand.
- **Kept**: every surface on the food side (the outside), so the food room is as in production: dish underside z −43.0 (30.0 mm), flange underside z −36.0 at r 51 falling to −37.0 at the basket drum (37 to 36 mm); the basket drum's **inside** Ø147.3, so the printed cartridge fits as drawn. The extra sheet thickness goes inward and upward.
- **Changed: the cone stands on the dish.** It keeps the production slope (38°), slant (11.4 mm), five rows at the production positions along the slant and the production number of holes in each row, but it sits 0.76 mm higher and about 1 mm further out (its outer surface runs from r 42.0 at the dish to r 51.0 at the flange top). The dish becomes Ø84. Because the cone's seam has a 5 mm lap with no holes, **701 holes are open, 12.39 cm²: 98 % of production** [calc; the table below].
- **Changed: bonded, not welded or riveted.** Every joint is bonded with RTV108 (G0-13). A rivet head inside the basket drum would hit the cartridge frame, which is only 0.65 mm away; a rivet under the dish or flange would take food room.
- **Changed: how it hooks on.** The basket hangs from the cartridge on a three-lug **J-slot bayonet** (lugs printed on the frame, 3.2), and the frame seals on the ledge ring through a silicone gasket formed in place. The cap-skirt bead G5 is not fitted: the ledge seal does its job, and the bayonet slots lie above it.
- **Changed: the mesh.** The listed cloth (RA-31: 0.010 in, 0.25 mm wire, 0.38 mm opening) is about 36 % open against about 51 % for the production mesh, so it costs more pressure (below). If you can find 40-mesh 304 with 0.18 mm wire, use it [unverified source].
- **Side effects.** The dirty plenum is about 0.4 mm lower everywhere and about 1.2 mm lower over the cone's top tabs (r 51 to 54.5) [calc]: a little more loss feeding the outer pack, not computed. The basket weighs about 2.2 times production (about 140 g with the mesh) [calc]: weigh it, and never count it in the lid mass.

**What the thicker sheet does to the pressure measured across the cone.** In 0.76 mm sheet a 1.5 mm hole is about half as long as it is wide; in 0.35 mm sheet about a quarter: the prototype holes are about twice as long. Two effects pull opposite ways. A longer hole adds wall friction (the flow in the holes is laminar: about 3.2 m/s and a Reynolds number of about 300 at Medium), and it lets the jet from each hole partly reattach inside the hole, which recovers some pressure. A handbook estimate for thick perforated plates (Idelchik's thickness correction [recalled], with a laminar friction term) puts the two holes within about 0.2 Pa of each other at 4 L/s cold (about 6 Pa each; the 1-D model gives 5.9 Pa for the production holes [model D4]), and a developing-flow friction term could add up to about 1 Pa to the prototype [est.]. So: **expect the prototype holes to read within about ±1 Pa of production at Medium (est.)**. Two other differences are larger, and you can measure both:
- **the hole size**: 1.5 ± 0.1 mm is ±13 % in area and about ±25 % in the hole loss, because the loss goes as 1 / (open area)². Measure the holes and compute the real open area (step 2);
- **the mesh**: the 1-D model puts the production sleeve (0.18 mm wire) at 6.4 Pa at 4 L/s cold [model D4]. Two layers of the listed 0.25 mm-wire cloth are less open and are estimated at roughly twice that, about 14 Pa (est., the same handbook woven-screen formula with its low-speed correction; uncertain at these speeds).
So the prototype cone with its sleeve is expected to read roughly 8 Pa more than production at Medium on the cold rig (est.), almost all of it from the mesh. The model's production values at 4 L/s cold are 5.9 Pa for the holes and 6.4 Pa for the sleeve [model D4]. **Measure the cone with and without the sleeve** (3.1 E) and report the three numbers (holes, mesh, total) beside the open area you counted, and compare the holes with 5.9 Pa. The fix study gives 13.0 Pa across the cone and mesh at Medium [CFD fix], but hot and modelled as a uniform 40 % porous layer.

**Flat parts to order** (RA-53, per set; draw them as DXF files in your CAD tool; add your sheet-metal bend allowance for 0.76 mm). How to read this table: one row per laser-cut flat, with its finished size.

| Part | Finished size and features |
|---|---|
| **B1 basket drum strip** | 465.1 mm between its two joint lines (the mid-thickness circumference for a Ø147.3 inside) × 17.6 mm tall (z −19.4 to −37.0). Butt joint with two **dovetails** on one end and matching sockets on the other (neck 3.0 mm, head 5.0 mm, depth 4.0 mm, 0.1 mm clearance), centred 5 mm and 12 mm below the top edge. Three **J-slots** at the top edge, 120° apart, the joint midway between two of them (sizes below) |
| **B2 flange** | Annulus, inner edge r 51.0, outer edge r 73.55 (a sliding fit in the basket drum); 16 tabs on the outer edge, 6 mm wide, bent **up** 90° to lie 3 mm up the basket drum's inside wall |
| **B3 cone sector** | Flat pattern of the cone's mid-surface: an annular sector, **inner radius 52.88 mm, outer radius (the top bend line) 64.29 mm, angle 289.06°** (284.17° for the cone plus a 4.89° lap, 5 mm at mid-slant) [calc]. Top flap: from R 64.29 to R 67.8, cut into 24 tabs by radial slits every 11.84° ending in Ø1 mm relief holes, bent **outward** to lie flat on the flange. Bottom: six tabs 5 mm wide from R 52.88 in to R 48.9, every 47.36°, the first at 23.7°, bent **inward** to lie flat on the dish. Holes: the row table below; no holes in the first 4.89° and the last 4.89° (the lap) |
| **B4 drip dish** | Disc Ø84.0, solid |
| **B5 ledge ring** | Annulus r 71.0 to 73.55; 6 tabs 6 mm wide on the outer edge, bent **down** 90° to lie 2.5 mm down the basket drum's wall, placed so they miss the flange's tabs |
| **B6 inlet guard** | Disc Ø73.9 with Ø4 holes on a 4.8 mm hexagonal pitch (63 % open) [CAD V4]: for the Rev A and Rev B decks (3.6, 3.11) |

**Hole rows of the cone sector B3** [calc]. How to read this table: one row of holes per line; "flat radius" is where the row lies on the flat pattern, measured from the sector's centre; angles are measured on the flat pattern from the sector's first straight edge (the one that goes under the lap). Rows 2 and 4 start half a pitch later than rows 1, 3 and 5, so the pattern is staggered.

| Row | Along the slope from the cone's bottom (mm) | Radius on the formed cone, outside (mm) | Flat radius (mm) | Holes | Angular pitch on the flat (°) | First hole at (°) |
|---|---|---|---|---|---|---|
| 1 | 2.66 | 44.08 | 55.54 | 132 | 2.1049 | 5.941 |
| 2 | 4.39 | 45.44 | 57.27 | 136 | 2.0444 | 6.933 |
| 3 | 6.13 | 46.81 | 59.01 | 140 | 1.9872 | 5.882 |
| 4 | 7.86 | 48.18 | 60.74 | 144 | 1.9200 | 6.809 |
| 5 | 9.59 | 49.55 | 62.47 | 149 | 1.8695 | 5.823 |
| | | | | **701** | | |

Each angular pitch is 284.17° divided by the production hole count of that row (135, 139, 143, 148, 152), so the holes sit at the production spacing round the formed cone (about 2.04 mm apart along the row, a 0.54 mm web). Holes Ø1.50 mm. The lowest hole edge is 1.77 mm above the dish floor (1.01 mm above the six bottom tabs) and the highest is 1.06 mm below the top bend [calc]: both margins as in production. The arithmetic behind the table: a cone whose wall makes an angle α with its axis unrolls into a flat ring sector of angle 360° × sin α (here sin α = 9 / 11.40 = 0.789, so 284.17°), and each circle on the cone lies on the flat at its distance from the cone's apex measured along the slope (the mid-surface of the 0.76 mm sheet is used, because a rolled sheet keeps the length of its mid-surface).

**The J-slot bayonet** (in B1; measured down from the basket drum's top edge). How to read this list: one feature per line.
- Entry leg: 3.3 mm wide, open at the top edge, 7.6 mm deep.
- Horizontal leg: 2.0 mm tall (5.6 to 7.6 mm below the top edge), running 8.0 mm from the entry leg **in the direction you turn the cartridge to lock it** (seen from below).
- Notch at the far end: 3.3 mm wide, rising from the horizontal leg to 4.35 mm below the top edge.
- How it works: push the basket up so the lugs enter the entry legs, turn it in the locking direction to the end of the horizontal legs, let go: the basket drops a little and the lugs sit in the notches. The locked basket now turns the cartridge both ways. Turning it in the locking direction works even while you push up (the legs' far ends drive the lugs); to unlock, pull down slightly while you turn, so the lugs stay in the notches.

**Order and check.** SendCutSend's quoting tool checks minimum hole size and web width for the material you choose; whether it accepts 1.5 mm holes with 0.54 mm webs in 0.030 in 304 is not confirmed [unverified]. If it refuses, in this order:
1. OSH Cut's 304 shim of about 0.5 mm (P04, if offered) with the same drawing: closer to production thickness anyway (re-check the flat radii, which move by a quarter of the thickness change);
2. commercial R1.5 T2.0 perforated 304 sheet, 0.5 to 0.8 mm [unverified source], with the sector cut by hand: the rows will not follow the cone's circles, so count the open holes in the band and record the open area;
3. for cold rig tests only, a resin-printed cone (G0-06).

**Tools.** Fine file and Scotch-Brite pad, gauge pins or drill-bit shanks 1.45 / 1.50 / 1.55 mm, flat-nose pliers, a small rawhide or plastic mallet, a vise, clamps and spring clips, toothpicks, the printed jigs below, citric acid for passivation, a kitchen oven checked with a thermocouple.

**Steps.**
1. **Draw and order** B1 to B6 (RA-53, two sets): set 1 for the Rev A lid, set 2 for the rig and as the spare. Rev B gets two more sets after the Rev A tests (RB-30).
2. **Deburr and measure.** Laser cutting leaves dross on the exit face. File and pad **both** faces of every part, the cone holes especially: **no burr on the food side** (the outside; decision record 12.3 item 12), and smooth inside, where grease drains. Measure ten holes with the gauge pins; record the mean diameter; open area = number of open holes × π d² / 4.
3. **Passivate** the parts in citric acid (K09), rinse, dry.
4. **Print the jigs** (PETG; cold work only):
   - the **nest**: a solid of revolution whose top surface is the basket's underside: a dish seat at z −43.0 (Ø84), the cone seat (the cone's outer surface from r 42.0, z −42.24 to r 51.0, z −35.24), the flange seat falling from z −36.0 at r 51 to −37.0 at r 73.55, and a wall at r 74.41 (Ø148.8) for the outside of the basket drum;
   - a **male cone mandrel** matching the cone's inside (38°, 11.4 mm slant, from r 41.5 at the bottom to r 50.5 at the top), with a handle;
   - a **ring mandrel** Ø147.3 for rolling the basket drum (or a pipe of about Ø144 to 145 to allow for springback);
   - a **ledge gauge**: a ring that rests on the flange and holds the ledge ring's top face 12.4 mm below the basket drum's top edge (z −31.8).
5. **Form the cone.** Roll the sector B3 by hand round the male mandrel, then press it between the mandrel and the nest's cone seat in the vise to set the 38°. Over-bend a little for springback. Check that the lap closes evenly (the free edge 5 mm past the other).
6. **Form the flame-trap sleeve.** Cut two layers of the 40-mesh cloth (RA-31) to a sector of inner radius 53.3 mm, outer radius 63.3 mm and about 294° (the cone's 284.2° plus a 10 mm lap); roll them together on the male mandrel, laps 180° apart.
7. **Bend the tabs**: the cone's top tabs outward to horizontal and its six bottom tabs inward to horizontal (on the nest), the flange's 16 tabs up 90°, the ledge ring's six tabs down 90°.
8. **Roll the basket drum** (B1) round the ring mandrel; pre-bend the last 20 mm of each end by hand first so the joint comes out round. Engage the dovetails and tap them flat on the mandrel. Check the inside: the cartridge frame slides in with an even gap all round (0.65 mm in CAD).
9. **Bond** with RTV108 (thin coats, clamp in the jigs, 24 h cure between stages):
   1. dish and flange into the nest; the cone onto them, its bottom tabs on the dish and its top tabs on the flange; bond the lap with its free edge on the outside;
   2. fill the small wedge between the cone's outer face and the flange's inner edge on the underside with RTV108, smoothed flush (food side); run a thin fillet inside along the cone-to-dish joint, kept below the lowest holes;
   3. the basket drum over the flange's up-tabs, its bottom edge level with the flange's underside at the basket drum (z −37.0); bond the tabs; fillet the inside corner, where the grease drains to;
   4. seal the dovetail joint line on the outside;
   5. the ledge ring on the ledge gauge, tabs down against the drum wall; bond;
   6. the sleeve into the cone; four dots of RTV108 at its top edge and four at its bottom edge, put on with a toothpick, never over a hole.
10. **Cure and bake.** Cure 24 to 48 h, then bake 2 h at 120 to 150 °C in the checked oven before you cook under it (K09). Air it at least 48 h before any odour or carbon test: RTV108 gives off acetic acid while it cures, and carbon soaks it up.
11. **Form the ledge seal in place.** Use a sacrificial donor cartridge with no carbon plug. Lay a 1.5 mm bead of RTV108 round the ledge ring's top (r 72 to 73.5); wrap the frame's bottom edge in cling film; lock the cartridge into the basket's bayonet; let the frame squeeze the bead; cure 24 h; unlock and peel the film. The cured bead is a gasket shaped to the frame.
12. **Build checks** (write each down):
    - **Height (the food-room check before any glass exists).** With the basket locked on a cartridge, the dish underside is **27.3 ± 0.3 mm** below the cap's top face at r 58 (where the nut's posts land); the flange underside 20.3 mm below it at r 51 and 21.3 mm at the basket drum [calc from CAD V4]. Too low: the lugs sit too low (re-print the frame); too high: sand the lug tops a little at a time. The basket drum's top edge must still clear the cap above it.
    - **Bayonet**: the locked basket turns the cartridge both ways; nothing rattles.
    - **Leak** (on the rig, 3.1 E): tape the cone shut from outside with aluminium tape, hang basket and cartridge in the cartridge box, set 50 Pa across; the 5 mm nozzle reads 12 Pa or less (0.08 L/s, 2 % of Medium) [calc]. Above that, find the leak with the smoke pen (ledge seal, dovetail joint, flange corner).
    - The open-hole count and the measured hole diameter; the mass.

**Time.** Drawing 1 day; SendCutSend about a week door to door [recalled]; forming, bonding and curing 3 to 4 days of elapsed time, about one day of work.

**Production order, for reference** (lead 9.8): bead-blast, weld, electropolish, passivate. The prototype is bonded and passivated only.

A control build of the old D3 basket (side band beside the slot) is not part of this plan (decision record 12.3 item 15); if you ever want it as a comparison, it is an option of about $45.

### 3.4 The domes: the metal mule, the flow pan and the clear PC dome

Rev A uses two domes. **The clear polycarbonate dome (RB-01) carries the air tests** (fog, fume on the glass, seam smoke, the hole ring): you have to see the air. **The metal basting cover (RA-01) carries the heat tests** (20-minute sear log, rule S1, heat, gas, fan-off), where the PC dome is not allowed. Neither is the glass shape, so every air and glass-temperature result on them is indicative; the binding repeats are on a tempered-glass sample (spec 9.4).

#### A. The metal mule (RA-01)

1. Remove the cover's handle (grind off its rivets or spot welds; a centre handle comes out with the hole).
2. Measure the cover: diameter, sheet thickness, and its profile from r 40 to r 90 with a printed contour template.
3. Backing buck: two layers of 18 mm MDF, a 200 mm disc sanded to the crown's curve, on a block tall enough to reach up inside the cover. Set the cover **crown-up** over the buck so the saw cuts down through the crown with the buck right under the cut. Clamp the buck to the drill-press table and the cover's lip to the buck. Thin stainless chatters and grabs when unsupported.
4. Find the centre with three chords; drill the pilot.
5. Cut the 92 mm hole (RA-02) at **40 to 60 rpm** (10 to 20 m/min at the teeth, right for a bi-metal saw in 304; K10). Most drill presses do not go below 200 to 300 rpm: use a low-gear hand drill with its side handle, or a variable-speed press. Plenty of cutting oil, firm steady feed; back out every 10 to 15 s. If it rubs, 304 work-hardens and the saw burns. **Cut the PC dome first** (C below), while the saw is new.
6. Deburr and file the hole smooth.
7. Instrument holes with the step drill: two 3 mm pressure taps at r about 80 and 110 (barbed fittings in silicone grommets); six 6 mm thermocouple pass-throughs with silicone grommets.
8. Rim: a strip of high-temperature silicone or split silicone tube round the lip, held with Kapton tape for the first tests, or the Walfos rim (RA-04) if it seats.
9. **Mule adapters**, so the cap and nozzle see the geometry they were drawn for (3.0 mm glass on an R 172 sphere): a printed **spacer ring** between G1 and the cover that makes up the missing glass thickness, and a printed **slot-roof ring** under the cover that copies the glass underside from the nut lip (r 65.7) out to r 82, bonded to the cover with silicone. The cap's ribs bear on this ring and set the 2.0 mm nozzle; the jet then leaves the ring onto the cover. Print both in PPS-CF.

#### B. The flow pan (cold tests only)

A cheap pan you will not cook in, sized so the dome seats on its rim, with a 32 mm hole in its floor and the printed 30 mm nozzle sealed underneath. It stands on three blocks. With the fresh-air inlet taped shut, every litre the fan moves comes in through the nozzle, so you can map fan duty to flow (A1). Build it in week 1: the gas pre-survey uses it too.

#### C. The clear PC dome (RB-01), with the taped hole ring

1. **Measure it on arrival** (its height is not published, P04): overall height, thickness at the crown and at r 100, and its top-surface and underside profiles from r 46 to r 140 with printed contour templates. Compare the underside with the glass (spec 3.1): with z = 0 on the dome's top surface at r 46, the R 172 glass underside lies at z −6.28 at r 56, −10.16 at r 66, −13.80 at r 74, −14.79 at r 76, −16.87 at r 80, −29.50 at r 100 and −44.75 at r 118.
2. **Cut the 92 mm hole** without cracking it. Leave the protective film on. Clamp the **flange** to a plywood frame, never the dome; a crowned MDF buck under the top supports the cut. Mark the centre with three chords. Pilot with a 3 to 4 mm bit ground for plastic (zero rake) or a step drill, low speed, no push at breakthrough. Cut with RA-02 (still sharp) at 150 to 300 rpm and a light feed; back out every 5 to 10 s; a little water is the only coolant (no oil, no WD-40, no solvent); stringy or melted chips mean slow down. Never laser-cut polycarbonate. Deburr with a scraper; wet-sand the edge 400 then 1000; no flame polishing. Inspect the edge with light at a low angle: a crack or craze line means a new dome.
3. **Instrument holes**, the same way: two 3 mm pressure taps at r about 80 and 110; 6 mm thermocouple holes at r about 85, 110 and 130 (the PC safety thermocouples of section 1, taped to the inside surface; inside r 66 the nut covers the glass); one 6 mm port at r about 125 for the fog tube down to the pan floor; one 3 mm port at r 100 for the A6 glass-sampling tube (its tip 2 to 3 mm from the inner surface); one 3 mm port at r about 90 for the A6 cone-sampling tube, bent to reach under the basket. Silicone grommets; no thread-locker or solvent glue on PC (both craze it).
4. **The fallback hole ring** (lead 10.4 item 4, 10.7, 12.2 item 6): 12 to 16 evenly spaced holes, Ø10 to 12 mm, through the dome at r 118, with the step drill (RB-26) at low speed, no push at breakthrough, water only. Deburr and inspect each edge. **Tape them shut from the outside with the aluminium tape (RB-26) for every normal run**; test A11 opens them. It is an experiment only: the production glass has no hole ring.
5. **Fit the air-wash to this dome.** The nozzle gap is set by the 12 ribs touching the dome, and the cap's height by the nut's posts; on a dome that is not the glass shape these two can disagree. Fit a complete cartridge with the CAD cap (C1) in the dome, turn the dome over onto a padded ring so you can reach the nozzle, and check:
   - **do the ribs touch?** A strip of thin paper under each rib must be gripped;
   - **does the cap sit on the posts?** A 0.1 mm feeler must not pass between any post and the cap at r 58;
   - **the gap**: feeler gauges pushed square to the dome into the nozzle between two ribs read about 1.8 mm on the glass shape (2.0 mm along the axis at a 26° slope).
   If the ribs do not touch, the dome is higher at r 76 than the glass by δ ≈ (feeler reading − 1.8) / cos(slope at r 76). If the cap does not reach the posts, the dome is lower by about the post gap. For |δ| above 0.3 mm, print a **dome-matched cap**: lip crest and rib tops moved by δ, the cone from r 42 to r 74 unchanged (keep the slot just upstream of the lip 4 mm or more). The PC-dome cartridges (C2, and C5 with its 1.5 mm nozzle) then carry matched caps. Record δ and which caps you used.
6. **Rim**: the Walfos donor rim (RA-04) or a silicone strip, so the dome seals on your 10, 11 and 12 in pans; the 12.5 in seat uses the cast ring (3.11 H).
7. **Frit look** (photos only): mask a 20 mm band round the hole (r 46 to 66) and an 8 mm band at the edge on the outside and paint them graphite with PC-safe paint, or use matte vinyl.
8. **Volume under the lid**, once for each test pan: tape the centre hole and the hole ring shut from outside, turn the dome over, fill it with water from a measuring jug up to the rim seat; add the pan's own volume up to its rim. A2 needs it: its pass numbers are set for 4.9 L, the space under the glass with the 12 in pan up to its rim.
9. Clean with mild soap and water only.

### 3.5 Hub, nut, seals and rim

**Hub and nut** (CAD V4 `hub.stl`, `nut.stl`; PPS-CF RA-25, annealed). The hub: flange to r 54 with R3 rounds at its step (r 50) and at the turn into the annulus (lead 12.1 item 2); the fresh-air annulus r 36.5 to 42 with six 1.2 mm ribs; the well (bore Ø70.4) with three L-slots; the outer sleeve r 42 to 44.75 with the 4-start thread; three bayonet lugs for the puck at 90°, 205° and 330° (r 47.5 to 55.5). The nut: bore r 44.8, underside from z −7.0 at the sleeve to −9.0 at r 56, lip meeting the glass at r 65.7, and **six Ø3 posts at r 58** that the cartridge cap is pulled up against (they set the slot depth).
1. Print a test coupon first: 30 mm of the thread (hub and nut), a section of the Ø70.4 bore with one L-slot, one lug. Anneal it, measure the shrink, scale the critical diameters.
2. Print the hub flange-down, axis vertical (threads and bore round; lugs along the layers). Print the nut flat face down, posts up.
3. The nut's locking tab is not drawn in CAD V4 (tracked, lead 9.8): paint a line across nut and hub and check it after every hot run.

**Seals** (production: all LSR, lead 9.8). How to read this list: one seal per line, with what the prototype uses.
- **G1 / G2** (glass to hub, glass to nut): 1.5 to 2 mm thick (lead 9.8: to take glass waviness; CAD draws 1.2 mm). Cast them in SORTA-Clear 37 (RA-34) in printed moulds and post-cure as Smooth-On says, or cut them from 1/16 in sheet (RA-32). The nut must still reach its hard stop: the stop sets the preload, never the torque. Some SLA resins stop platinum silicone curing: seal the mould or test first (latex gloves and sulphur clay do the same).
- **G3** (deck lip on the well rim, r 36.0 to 37.4 at z +3.7): a cast lip or silicone cord in a printed groove.
- **G4** (chimney lip in the well bore): cord in its groove, about 0.4 mm interference (3.2 step 7).
- **G5** (bead on the cap skirt): not fitted on the prototype; the frame-to-ledge seal formed in place does its job (3.3 step 11).
- **G7** motor grommets (Rev B); **G8** head, service top cap and USB-C: O-ring cord or cast gaskets.
- No G6: there is no check-skirt (lead 9.2).

**Rim.** The first prototype uses an all-silicone donor rim (lead 8.4): the Walfos lid (RA-04) fits 10, 11 and 12 in pans only. The production rim puts all four seats on one plane at z −73, 1.93 mm below the glass underside at its edge [CAD V4]; a donor rim will not sit exactly there, so the food room is measured on each real pan with the gauges of T18. The 12.5 in seat gets a cast ring (3.11 H). The steel trim band (0.3 × 5 mm at r 157.4 to 162.4) is a production part: put a sample from the stamping house through the dishwasher test (S4).

### 3.6 The Rev A drum around the 7530, the seam inserts, the neck and the grip head

The Same Sky 7530 blower (RA-05) is 30 mm tall, so the Rev A drum is about 14 mm taller than production, like the Rev B fallback cap (RB-21). Keep everything the airflow depends on at its production place; put the extra height above the seam.

**Keep from CAD V4** (start from `puck_deck.stl`, the lower drum):
- drum Ø123; its bottom edge at z +0.3 with the inner chamfer, so the **fresh-air inlet** is 5.2 mm tall (vertical) and 18.9 cm² all round;
- the skirt, the deck underside at z +9.5 inboard of r 38.5 and +10.2 outboard (the 6.5 mm under-deck channel, 17.15 cm² at r 42), the G3 seat, and 17 cm² or more everywhere from the inlet to the hub annulus;
- the three bayonet hooks (push 2 mm, turn 30°, detents at both ends, release torque 0.5 to 1.0 N·m): print them as separate PPS-CF pieces lying flat and screw them to the deck, so the hook load runs along the layers;
- the inlet guard (laser-cut B6) at z +9.5 to +10.0, with the 170 °C thermostat (RB-10) clipped hard against its metal ring;
- the Hall switch (RA-19) on the deck, 2 to 4 mm from the chimney magnet; a boss with a pressure tap into the fan-inlet plenum (p_plen, for A1).

**The 7530 adapter deck.** The blower sits inlet-down over the deck's eye; replace the bellmouth with a gasketed opening that fits the 7530's inlet. Its side outlet blows into an annular plenum inside the drum that feeds the seam all the way round. Between the plenum and the seam passage put a printed **equaliser ring** (about 30 % open, Ø2 holes) so the jet leaves evenly round the drum: the airflow study treats the jet as one even ring. The exhaust NTC (RA-15) sits in the clean air just ahead of the 7530 inlet, bead in free air 5 to 10 mm from any surface, PTFE or glass-fibre sleeve on its leads (`docs/electronics.md` A7).

**The seam, at its production height, with exchangeable inserts** (lead 12.1 items 1 and 7; RA-51). Split the drum at the seam: the lower drum up to about z +16, a **seam insert ring** that carries both walls of the passage and the struts, and the cap band above. How to read this table: the 30° insert is the baseline; the 15° insert changes only the angle.

| Feature | 30° insert (baseline, CAD V4) | 15° insert (comparison) |
|---|---|---|
| Passage | 6.5 mm long, 3.72 mm wide square to the flow, constant width, from r 55.87 to the drum face at r 61.5 | Same length and width |
| Aim | 30° above horizontal (±3°) | 15° above horizontal |
| Lower lip | Its edge at z +18.45 on the drum face (18.15 mm above the drum's bottom edge); a sharp 1.5 mm shelf, outer edge radius 0.2 mm or less, no chamfer or round on the drum face below it | Same edge position and finish |
| Opening on the drum face | z +18.45 to +23.0 (4.55 mm) | About 3.85 mm tall [calc] |
| Struts | Four, 1.2 mm wide, recessed 2 mm from the face, at 23°, 107°, 197° and 289°, leaning 30° with the swirl | Same |
| Finish | Passage walls and struts dark and not glossy (12.3 item 11): print in black or paint matte black | Same |

Print both in PAHT-CF (RA-26). Print the lower lip with its edge on the build plate, or sand it sharp, and check it under a loupe. Mark each insert with its angle. Fix the insert and the cap band with screws into heat-set inserts (RA-28) placed in the cooler outer wall.

**The cap band above the seam**: about 18 mm tall (to about z +41) to clear the 7530, R4 top edge. **What this changes**: the seam is at its production height above the inlet, so A7 and A8 test the mechanism that matters (a jet aimed up from 18 mm above a suction gap); but the wall above the seam is taller than production and the neck and head sit 14 mm higher. Rev B repeats A7 and S1 at production height.

**For the taped-seam experiment (S5)**: three sectors 25 to 30° wide (about 27 to 32 mm of arc on the drum face), 120° apart, shut with aluminium tape (RB-26) over the opening or with the three printed shims of RA-51 pushed into the passage. Neither may touch the inlet gap.

**Neck and grip head** (`neck.stl`, `head_shell.stl`, `head_top.stl`, `button.stl`; PAHT-CF RA-26): neck Ø50 × 10 mm, head Ø74 × 23 mm, finger clearance under the head 10.1 to 10.2 mm [CAD V4]. The Rev A head carries:
- the **dummy cell** (RA-12) with a thermocouple taped at mid-length, lying across the head where the cell lies;
- the **S1 heater** (RA-47): the 82 Ω 2 W resistor glued or tied to a scrap of FR-4 the size of one head-board half, fitted where that board half would be, **1 to 2 mm from the dummy cell, not touching it**; its 26 AWG silicone pair runs out through the neck;
- a thermocouple on the head shell's underside where the knuckles go, and one in the air 10 mm below the head;
- the light ring (RA-21) and button (RA-22) if you want the user feel early; otherwise they stay in the pod (`docs/electronics.md` A10);
- a service top cap with a cable exit for the umbilical and the thermocouples.

### 3.7 Electronics and wiring

`docs/electronics.md` Part A is the build guide; this plan does not copy it. Work through it in this order. How to read this list: each step names the electronics.md section and what you have when it is done.

1. **A11 safety rules**; the kit of section 1 on the bench before any cell arrives.
2. **A3 parts**, which are rows RA-06 to RA-24 and RA-46 to RA-48 of the Rev A list. Order the two 170 °C thermostats (RB-10) with the Rev A list: Rev A needs one before its first hot cook (T16), and the lists carry them under Rev B.
3. **A12.1**: install the tools and compile (3.8 below).
4. **A9 stage 1**: each module alone on the bench supply, no cell anywhere. Record the 12 V boost's output with EN low and the charger's LOAD voltage. If the boost output with EN low is above about 1 V, fit the high-side switch Q5 (RA-46; A4) before any cooking test (lead 9.6).
5. **A4, A5 and A9 stages 2 and 3**: the interface board, checked unpowered and then on 5 V. Fit the charger's CE wire **W20 if the board brings CE out**, and set `USE_CE_PIN = true`: "waiting to charge", the half-rate fold-back and the 8 h charge limit all need it (lead 12.1 items 5 and 6).
6. **A9 stage 4**: the whole power chain on the bench supply; the interlocks with the XIAO held in reset, in its bootloader and removed. These are the "MCU erased" checks of E1.
7. **A9 stage 5**: the 7530 on the bench supply; step 6 sets the duties on the flow pan (with A1); **step 7, the leak check, must pass before any cooking test**: in OFF at 4.2 V the fan does not turn at all.
8. **A9 stages 6 and 7**: the battery assembly (5 A fuse within 50 mm, the 72 °C cut-off, the protection board, XT30), the first cell connection, and the first attended charge with the hardware and firmware charge-window checks.
9. **A9 stage 8**: the fault checks with the NTC test plugs (RA-48): fire by level, rate and sensor loss, the latch across a reset, the exhaust-sensor fault, the cell stops, **the cell step-up with the 3.16 kΩ and 4.12 kΩ plugs (step 9a)**, and `gasA3` refused in the normal build.
10. **A9 stage 9**: strain relief, Kapton, conformal coat before any steamy test.
11. **A10 Rev A**: the pod on the counter on a tile, the 300 to 500 mm silicone umbilical in braided sleeve (W26 to W34) up and away from the burner, the dummy cell and the S1 heater in the head. **The cell NTC RT2 stays on the live cell in the pod** (never move it to the dummy: it protects the live cell), so on Rev A the firmware's cell step-up reacts to the pod cell; in S1 you apply the step-up by hand from the dummy-cell thermocouple.
12. **A10 Rev B, tethered**: after extending the umbilical with the ring and button wires (W35 to W39), repeat A9 stages 4, 6 and 8.

The thermocouples log on their own loggers (RA-36 and RA-49, 8 channels together): every XIAO pad is already used. Line the logs up in time as 4.0 says.

**The in-head board for Rev B** (RB-04 with the deck boards and flexes RB-27) follows the production split (lead 12.1 item 5): the head board with the battery-rail switch in the grip head, a deck board in the drum with the boost and the motor driver, and a flex sized for 2.6 A, soldered at the deck end (no ZIF connector on the power pair). Before you order it, decide at GA which Rev B fan it drives (12 V for the ESC or the 7530, or 5 V; `docs/electronics.md` Issue 24). When it arrives: bring it up on the bench supply first (A9 stages 1 to 5, adapted), then run S1 in that head with the board itself running from the bench supply and the dummy cell in the cell's place, and only then the live cell (4.4). The Rev B boards need not use 125 °C parts; production must (`docs/electronics.md` Issue 35).

### 3.8 Firmware: the first compile

**Where it stands.** Firmware 0.4 (`firmware/panhalo_proto/panhalo_proto.ino`) follows lead §3 and 9.3 to 9.7 and 12.1: one button, three segments on a 24-pixel ring, Medium starting at 3.65 L/s (until the lead sets it) with the `m` command, the exhaust step-up at 85 °C, **the cell step-up at 52 °C (back below 48 °C)**, run-on, the fire stop at 150 °C or 5 K/s above 120 °C, the sensor fault to High, the 30Q discharge stop at 65 °C and the 55 °C abort event, **"waiting to charge"** and the **charge fold-back above 38 °C** (with the CE wire), the 8 h charge limit, the outrunner-ESC fan profile and the log-only mode for the gas test. **It has never been compiled for the XIAO RP2040.** Where it was written there was no Arduino command-line tool, no arduino-pico board package and no ARM compiler. It was compiled on a desktop PC against stand-in headers and runs in a host test harness (`firmware/host_test/`): 76 scenario runs and 428 checks pass, and 30 of 30 deliberate rule-breaks (mutation checks) are caught (`docs/electronics.md` A12.6). The first real compile is your job this week.

**Steps.**
1. Install the Arduino IDE 2.x; in Boards Manager add the "Raspberry Pi Pico/RP2040" core by Earle F. Philhower (arduino-pico); in Library Manager install Adafruit NeoPixel; Tools > Board: Seeed XIAO RP2040 (A12.1).
2. Open the sketch. Leave section 1 at its defaults for the first compile (`FAN_7530_4WIRE`, `CELL_35E`, `USE_CE_PIN = false`, `ALLOW_GAS_SURVEY_MODE = false`).
3. Compile (Verify). Then compile, without uploading, each variant you will use: `CELL_30Q`; `USE_CE_PIN = true`; `FAN_OUTRUNNER_ESC`; `FAN_V1_2WIRE`; and the gas build (`ALLOW_GAS_SURVEY_MODE = true`, which you upload only for the gas runs).
4. Upload to a bare XIAO (if it is not found, hold its BOOT button while plugging it in; use a data cable). Serial Monitor at 115200: `#` lines with the settings, then one CSV line per second with the 0.4 header (4.0). On a bare XIAO the analog pins float, so the temperatures are nonsense and the fault column may show `NTC_EXH`, `NTC_CELL` or `FIRE`: expected. A `FIRE` latch is kept in flash; A9 stage 3 step 3 clears it.
5. Type `?` (help), `c` (settings) and `gasA3`: it must answer "refused".

**If it does not compile.**
- Fix one error at a time, starting with the first one the compiler prints. The likely places (A12.6): the names `rp2040.wdt_begin` and `EEPROM.commit`, the pico-sdk `pwm_*` calls (all written from memory), Arduino's automatic function prototypes (add a prototype near the top for a function used before it is declared), a `static_assert` on a `constexpr float` (if the compiler refuses it, turn it into a start-up check that refuses to run), and `isnan` (use `std::isnan` or include `<math.h>`).
- **Never make it compile by deleting or loosening a protection**: the fire stop and its latch, the cell stops and step-up, the charge window, the derating, the interlocks.
- After every change, re-run the harness on your PC: `firmware/host_test/run.sh` (needs g++; `--quick` skips the mutation checks; run the full one before any hot test). It must still pass every scenario and catch every mutation. Note each fix in the sketch's revision notes and bump the version (0.4.1 and so on).
- If a fix touches a protection rule, or you cannot get the harness to pass, stop: send the compiler output, your change and the harness output to the lead before the board drives a fan over a pan.

**If the board misbehaves.** How to read this table: what you see, what it probably is, what to do.

| What you see | Probably | What to do |
|---|---|---|
| The board is not found for upload | Bootloader not entered, or a charge-only cable | Hold BOOT while plugging in; another cable |
| `BOOT` appears in the log while running | Watchdog restart (the loop stalled) or the 5 V logic boost dropping out under load (it needs about 2.9 V in) | Supply leads; A9 stage 4 step 5. If it happens with nothing running, report it |
| A temperature is off by a constant | `ADC_VREF` not set, wrong pull-up, wrong NTC curve | A9 stage 3 step 2; A12.5 |
| The fan turns, even slowly, in OFF | The boost passes the cell voltage through | Stop. Fit Q5 (A4); no cooking until A9 stage 5 step 7 passes |
| LOW is faster than MEDIUM | PWM sense inverted | Flip `pwmInverted` for that fan |
| The rpm reads double or half | Tach pulses per turn | Set `tachPpr` (A9 stage 5 step 3) |
| Dark pixels not under the dividers | Ring orientation | `RING_ROTATE` |
| The ESC does not arm | No zero-throttle hold, or its range not calibrated | Check the 3 s of 1000 µs at power-up and the 50 Hz signal with a meter's frequency range; calibrate the ESC (3.10) |
| Whole ring red at power-up with nothing hot | A fire latch restored from flash (`FIRE_LATCH_RESTORED`) | Press with the exhaust below 60 °C. After an "erase all flash" upload, re-run A9 stage 8 step 5 |
| Any protection does not act on its test plug | A firmware or wiring fault | The board does not drive a fan over a pan until it does; report it |

On first power-up on hardware also confirm the 25 kHz PWM (or the 50 Hz servo pulses) with a meter's frequency range, the tach count with a phone strobe app, and the ring orientation.

### 3.9 Rev A assembly and build checks

**Order.**
1. Dome (the PC dome for the air tests, the metal mule for the heat tests): G1 on the hub flange; hub down through the hole; spacer ring (mule, and the PC dome if its thickness needs it); G2; nut to its hard stop; paint mark; on the mule, the slot-roof ring.
2. Cartridge (plug and magnet in) locked into the basket's bayonet (3.3); push the pair up into the well; turn about 20° until it clicks.
3. Lower drum with the 7530, guard, NTC, thermostat and Hall; the 30° seam insert; the cap band; neck; head with the dummy cell and the heater.
4. Puck onto the hub dot to dot; push and twist 30°.
5. Function check: no cartridge, no fan; first press Medium, then Medium → High → Low → Medium; hold 1 s for off; USB in, no fan.

**Build checks** (write each down; repeat after any rebuild). How to read this list: what to measure and what it should read.
- **Nozzle**: the rib, post and gap checks of 3.4 C step 5, on each dome you use.
- **Fresh-air inlet**: 5.2 ± 0.3 mm (vertical, at r 61) between the drum's bottom edge and the dome at eight points (pin gauges or drill shanks). On the PC dome or the mule the dome's slope differs from the glass: if the gap is off, sand or extend the drum's bottom edge so the gap is right all round.
- **Seam**: opening 4.55 mm on the drum face (30° insert) at eight points, the struts in place, the lower lip sharp.
- **Height of the basket**: the dish underside 27.3 ± 0.3 mm below the cap's top face at r 58 (3.3 step 12); then the gauges on real pans (T18 part A).
- **Interlocks and true off**: T16 passed; A9 stage 5 step 7 passed.

**Time.** Domes: half a day each. Printing and annealing hub, nut, drum, inserts and head: 3 to 4 days of printer time. Basket: about a week's lead plus a day of work. Electronics pod: 2 days. Assembly and checks: 1 day. About two weeks elapsed, overlapping Gate 0.

**Done looks like.** The lid assembled on both domes; nozzle, inlet, seam and basket height recorded; Low and Medium duties set on the flow pan and corrected on the hot run (A1); T16 and the true-off check passed; ready for the week-3 tests on induction or electric.

### 3.10 Rev B fan: printed Ø80 wheel on an outrunner (planned), the 7530 under a taller cap (fallback)

Lead 9.7. The printed wheel is the only production-type wheel you can build, the only prototype fan that should reach High, and the only one whose sound tells you anything about the 45 dBA target. The fallback means Rev B never waits for it.

**Parts.** How to read this table: one row per part with its row ID.

| Part | Row |
|---|---|
| Printed Ø80 wheel ×3: D2 80, D1 54, eye Ø52, b1 10 → b2 8.5 mm, **7 blades** on the prototype (CAD V4 draws the 11-blade production wheel, `impeller.stl`), 40° exit angle, 1.0 mm blades, closed shroud. High-temperature SLA with its thermal post-cure, or MJF PA12-GF. Hub drawn to suit the motor you receive | RB-19 |
| Hobby 2212-class 920 KV outrunner + 30 A sensorless ESC, four sets | RB-20 |
| Optical tachometer, reflective-tape type: optional in the lists, **needed here** (the ESC profile has no tach) | RB-25 (optional) |
| Nidec 24H bench motor with built-in driver: spins the same wheel on 24 V for a quieter noise check | RB-23 (optional) |
| Fallback: taller swap-in cap band (+14 mm) and two 7530s | RB-21, RB-05 |
| Clear guard box for spin tests: 3 mm or thicker PC sheet box with a lid, about 200 × 200 × 150 mm, or plywood with a PC window | Not in the lists [unverified] |
| Knife-edge balancing stand (two steel rules on blocks), Kapton or aluminium tape for trial masses, the 0.01 g scale | Own; G0-16 |

**Build and balance.**
1. **Draw the wheel and hub.** Measure the motor's bell, shaft or prop adapter first and draw the hub to it (the rotor bell bolts straight to a printed hub, K04). Order RB-19 as soon as it is drawn: MJF prints take 7 to 12 days door to door [recalled K10].
2. **Fit check.** The production drum has the wheel between z +13.8 (shroud lip) and +24.3 (back plate) under a drum top at +27 [CAD V4]. A "2212" motor is a 22 mm stator with a 12 mm stack [recalled]; the can and mount add height. If motor and wheel do not fit under the production-height cap band, run the outrunner under the taller cap (RB-21) as well, and keep the production-height band for looks and handling. Record which.
3. **Inspect each wheel**: no cracks at the blade roots, shroud fully bonded, eye round; post-cure SLA as the resin maker says; weigh it.
4. **Mount** the wheel on the bell through its printed hub; spin it by hand against a fixed pointer at the eye and at the tip; reject a wheel that wobbles visibly.
5. **Static balance**: if the rotor (bell and wheel) comes off the stator, roll its shaft on the knife edges and add tape opposite the heavy point until it stays wherever you leave it.
6. **Dynamic balance** (single plane, K04 8.1): in the guard box, at a Medium-like speed, read the vibration at shaft rate (rpm ÷ 60; about 75 Hz at the model's 4,473 rpm for Medium at 3.65 L/s [model D4]; the 7-blade prototype wheel may run faster) with a phone accelerometer app on the box. Four runs: without a trial mass, then with the same trial tape at 0°, 120° and 240°; the correction lies towards the lowest reading; refine. Target about 0.2 g·mm (K04), about 5 mg at the 40 mm rim [calc]: weigh ten pieces of tape and divide.
7. **ESC set-up** (`docs/electronics.md` A6): ESC on the 12 V rail through the 170 °C thermostat; signal on J9; its red BEC wire not connected. Calibrate its throttle range to 1000 to 2000 µs as its manual says [recalled]. Firmware `FAN_TYPE = FAN_OUTRUNNER_ESC`: no pulses while the rail is off, and 1000 µs (stop) for 3 s after the rail comes on, so the ESC arms at zero throttle.
8. **Proof spin, before the wheel goes into any puck.** In the closed guard box, glasses on, nobody in line with the wheel, raise the speed in steps to about 1.2 × the fastest speed you will ever run it [recalled practice]: that is 1.2 × the High throttle cap you set in step 9. Hold 1 minute, stop, inspect. A wheel that cracks, creeps or rubs is scrap.
9. **Cap the throttle.** The outrunner can spin far faster than the wheel needs (about 11,000 rpm unloaded at 12 V, 920 KV × 12 V [est.]). Set the firmware's HIGH throttle point from A1 and never above the proof-spin speed. Never use `t100` with this fan.
10. **Curve and noise on the rig**: print a test housing with the production bellmouth (R5 lip, Ø52 eye), the vaneless gap (wheel tip r 40 to the strut circle r 57.5) and the 30° seam. Measure its curve at three or four throttle settings with the tachometer (A1), and its noise at 1 m (A5). Expect the ESC's six-step drive to whine (P01, K04): its noise reading is an upper bound.
11. **Running gap in the drum** (lead 9.8): check the wheel-to-deck gap all round with a 1.0 mm feeler, the puck upright and upside down (grommet sag): 1 mm or more everywhere (CAD V4 1.09 mm).

**Safety: a spinning printed wheel.** First spin of every wheel, and every proof spin, inside the closed guard box; glasses on; nobody in the plane of the wheel. Throttle at zero whenever power is applied; unplug the ESC signal before you reach into the puck. Never touch or stop a spinning wheel. High-temperature SLA is brittle: no snap or press fits on the blades; inspect after every hot session and after any rub or knock. Printed-part limits (K09 §7): high-temperature SLA about 150 °C unloaded, MJF PA12 about 110 °C. The firmware cannot see a jammed wheel (no tach in the ESC profile): stay with it and switch off at SW1 if it rubs or its sound changes. In the puck the inlet guard stays fitted.

**Fallback: the 7530 under the taller cap.** The taller cap band (RB-21, +14 mm) goes on the production lower drum and keeps the seam's geometry (30°, 6.5 mm passage, sharp lower lip). Mount the 7530 (RB-05) on a printed adapter deck as on Rev A, `FAN_7530_4WIRE`. On the D3 stack it was estimated to reach Low and the 3.65 L/s Medium hot, not 4.0 L/s hot and not High; the D4 lid needs about 11 % more pressure at Medium (125 against 113 Pa at 4.0 L/s [model D4]), so expect a little less, and A1 measures it. It is rated only to 70 °C, below the exhaust over a 230 °C pan: treat it as a consumable. The lid stands 14 mm taller: note it on every photo and in T18.

**Time.** Drawing the wheel and hub: 1 day. Prints: 7 to 12 days. Balance and proof spin: about a day per wheel. Rig curve: half a day.

**Done looks like.** One balanced, proof-spun wheel per Rev B unit and a spare; a measured curve; a noise reading at the Medium set-point (ESC: upper bound; Nidec, if built: closer to production); the fit decision (production-height cap band or the taller one).

### 3.11 Rev B: looks-like, works-like

**Goal.** A unit at production height that looks like the product (three bands above the glass: drum, recessed black neck, grip head) and works like it. First on the clear PC dome (fan-on only), then on a tempered-glass sample. It repeats the air tests at production height and carries the user, noise, filter-life and safety tests.

#### A. What to print from

CAD V4 (`cad/out_v4/stl/`) is the source for every Rev B part. How to read this table: the part, its file, and what to check before you print.

| Part | File | Check before you print |
|---|---|---|
| Hub; clamp nut with 6 posts | `hub.stl`; `nut.stl` | The nut's locking tab is not drawn yet (lead 9.8) |
| Gaskets G1, G2 | `gasket_top.stl`, `gasket_bottom.stl` | Drawn 1.2 mm; cast them 1.5 to 2 mm (3.5) |
| Lower drum: deck, skirt, bellmouth, seam lower lip; hooks | `puck_deck.stl`; `puck_hooks.stl` | Leave room on the deck for the deck board (`docs/electronics.md` B6); it is not yet a CAD body (decision record 12.3 item 16) |
| Cap band with the seam's upper lip; struts; seam liners | `puck_shell.stl`, `struts.stl`, `reveal_liners.stl` | 30° seam, 4.55 mm on the face, 13.48 cm² net. Liners: print black or paint matte black |
| Felt liners | `felt_lower.stl`, `felt_upper.stl` | PET acoustic felt 2.5 mm; not in the lists, optional for Rev B |
| Inlet guard | `guard.stl` | 304, laser-cut (B6 of RA-53), not printed |
| Wheel | `impeller.stl` | The 11-blade production wheel; print the 7-blade variant (3.10) |
| Neck, head shell, service top cap, button | `neck.stl`, `head_shell.stl`, `head_top.stl`, `button.stl` | Print a second top cap with a cable exit for the tethered build |
| Halo light guide | `halo_on.stl`, `halo_off.stl`, `halo_dividers.stl` | Three segments with opaque dividers |
| Basket and flame-trap sleeve | `basket.stl`, `mesh_sleeve.stl` | Steel from flats (3.3; RB-30) |
| Cartridge | `cart_cap.stl`, `cart_chimney.stl`, `cart_frame.stl`, `cart_honeycomb.stl`, seals | 3.2 |
| Test pans | `pan_10in.stl` to `pan_12_5in.stl` | For the 12.5 in ring (H) |
| Fit checks only | `cell_pack.stl`, `pcb.stl`, `usb_c.stl` | |

Some labels inside `mass_table.json` and `parts.json` are being corrected (12.3 item 16); no dimension changes.

#### B. What you decide at GA (start of week 4)

- **Basket and cap**: the CAD V4 baseline, or the 1.5 mm cap, or the lead's ruling, from A2, A6, A11 and A12.
- **Seam angle** confirmed from A7 and A8 (30° unless the lead rules otherwise).
- **Fan**: the printed wheel on the outrunner if it passed 3.10 (fit, balance, proof spin, curve); otherwise the 7530 under the taller cap. Either way Rev B goes ahead.
- **Electronics**: Rev B runs tethered from the Rev A box (lead 9.7) until the in-head board arrives; decide what that board drives before you order RB-04 and RB-27 (3.7).

#### C. Parts

How to read this table: what Rev B buys, by row. Prices are in the lists.

| Part | Rows |
|---|---|
| Clear PC dome (already used in Rev A) and the hole-ring drill and tape | RB-01, RB-26 |
| MJF PA12 dyed black: cap band, head shell, neck, service top cap, floating cap, two sets; clear SLA light guides | RB-02, RB-03 |
| Head boards (5) and deck boards with power flexes (5) | RB-04, RB-27 |
| Printed wheels, outrunner and ESC sets, taller cap bands, fallback 7530s | RB-19, RB-20, RB-21, RB-05 |
| Cells, protection boards, cut-offs, exhaust NTCs, 170 °C thermostats, Hall switches for two units; light ring for unit 2 | RB-06 to RB-11, RB-22 |
| Dummy cells for the two heads (S1) | RB-29 |
| Second set of thermocouples | RB-28 |
| Stepped basket, second iteration, two sets | RB-30 |
| OEM flat-disc cartridge samples (if they arrive in time) | RB-13 |
| Glass samples from two factories | RB-14, RB-15 |
| PETG mould for the 12.5 in rim ring; casting silicone | RB-24, RA-34 |
| Optional: vapour smoothing, basket finish, packaging mock-up, Nidec bench motor, tachometer | RB-16, RB-17, RB-18, RB-23, RB-25 |
| Not in the lists: water-based paint for PC, filler primer, satin warm-graphite and matte black paint, the guard box | [unverified] |

#### D. Material and orientation per part

How to read this table: the temperature each part sees (electric or induction, 230 °C pan, Medium), the material for Rev B, and how to print it. Hot-side parts are rated 120 °C continuous (lead 9.4).

| Part | Temperature it sees | Rev B material | Print orientation | Notes |
|---|---|---|---|---|
| Hub | Glass contact: glass about 52 °C mean, 82.5 °C at its hottest in the comparison runs [CFD fix]; 115 to 125 °C in a fan-off soak (K09) | PPS-CF, annealed (own print) | Flange down, axis vertical | MJF PA12-GF is fine fan-on, marginal in a soak |
| Clamp nut + posts | Fresh air about 37 °C at Medium in a 25 °C room [CFD fix]; glass contact | PPS-CF, annealed | Flat face down, posts up | The posts take the cartridge pull-up in compression |
| Lower drum (deck, skirt, bellmouth, lower lip), hooks | The exhaust: 63 / 72 / 80 °C at High / Medium / Low over a 230 °C pan, 89 °C at Low over 260 °C [model D4] | PPS-CF or PAHT-CF, annealed; MJF PA12-GF for electric and induction only | Plate down; hooks as separate flat pieces | The hooks carry the lid: S4 pulls 200 N |
| Cap band, struts | Inside: the exhaust. Outside: touch, at most 60 °C (R14) | MJF PA12 dyed black (HDT about 95 °C at 1.8 MPa [WEB P04]); a PAHT-CF copy for gas runs | Ask the bureau to treat it as warp-sensitive | Seam walls and struts dark, not glossy |
| Wheel | The exhaust | High-temperature SLA after post-cure, or MJF PA12-GF | Bureau's choice | 3.10 |
| Neck, grip head, service top cap | The warm pocket round the head: about 47 °C at Medium, 54 °C at Low, 40 °C at High in still air [CFD fix] | MJF PA12 | Axis vertical; parting face down | PA12 is flammability class HB: use a flame-retardant grade before any unit leaves your hands (K09) |
| Floating cap button; halo light guide | As the head | MJF PA12 or tough SLA; clear SLA frosted to opal | Visible face up | 0.3 mm button travel; 0.6 mm black shadow gaps, three segments |
| Cartridge cap, chimney, frame | 74 to 81 °C in use [pending D4 model]; 120 to 130 °C in a 60-minute fan-off soak (K09) | PPS-CF, annealed (PAHT-CF for electric and induction only) | Cone up, chimney vertical; frame flat | Solid walls (3.2) |
| Basket, sleeve | Fume side | 304 only | — | Nothing printed below the glass except the cartridge |

Annealing: follow the filament maker's data sheet. Dry every PA and PPS spool before printing. Anneal a coupon first and scale bore, thread and sleeve diameters by the shrink you measure.

#### E. Heat-set inserts

Where: head shell, service top cap, neck to drum, cap band to lower drum (screws from below), board standoffs; keep inserts out of the hot deck. Hole size: the insert maker's figure. Iron temperatures to try on a coupon [recalled]: PA12 about 230 °C, PAHT-CF 260 to 280 °C, PPS-CF 320 to 340 °C; start low. Press straight with the iron in the drill press or a guide, stop flush, hold 5 to 10 s while it cools. Hot parts creep: let a silicone gasket be the spring and the plastic the stop (K10 §C5).

#### F. Gaskets and seals

As 3.5. Rev B adds the motor grommets G7 and the head seals G8.

#### G. Finishing and paint

MJF parts come dyed black; vapour smoothing (RB-16) is optional. For the warm-graphite look: scuff, prime, satin warm graphite, matte finish. No paint in the exhaust path (deck, bellmouth, inside the struts) unless it is heat-rated. The seam walls and struts are dark and not glossy (12.3 item 11). Halo frosted opal, shadow gaps masked. Nothing painted in the food zone.

#### H. The 12.5 in seat ring (lead 9.7)

The donor rims fit 10 to 12 in pans; the 12.5 in seat (r 158) gets a cast silicone ring.
1. Print a two-part PETG mould (RB-24) for a ring that clips over the dome's edge and gives a flat seat land at r 150 to 165. In production every seat lies on one plane, 1.93 mm below the glass underside at its edge [CAD V4]: copy that relation if you can. On the PC dome the ring sits under the flange; on a glass sample it grips the glass edge (size its groove to the measured edge thickness).
2. Cast it in RA-34 silicone. Check the silicone's service temperature on its data sheet before any hot run. If it is too soft to hold its shape, cast it thicker or bond in a printed stiffening ring, and keep that version to cold tests.
3. Check it on `pan_12_5in.stl` and on a real 12.5 in (31.8 cm) pan: level, sealed all round (A2), and the dish clears the gauge (T18).

#### I. Tethered electronics

As 3.7 step 12: the live cell and all modules stay in the Rev A pod; the looks-like head carries the ring, the button, the dummy cell (RB-29) with its thermocouple and the S1 heater; the drum carries the fan, the 170 °C thermostat, the exhaust NTC and the Hall switch. The umbilical leaves through the works-like service top cap, in braided sleeve, up and away from the burner, strain-relieved at both ends.

#### J. Assembly order

1. Check every print: annealed, inserts set, threads chased. Dry-fit hub and nut on the dome and the puck on the hub before any glue.
2. Dome assembly as 3.9 step 1; rim (or the 12.5 in ring) on.
3. Basket and cartridge as on Rev A.
4. Drum: guard into the deck; motor and wheel onto the cap band's boss on silicone grommets; check the running gap (3.10 step 11); felt (if used); Hall, exhaust NTC and thermostat on the deck; wiring up the neck; cap band onto the lower drum.
5. Head: ring, light guide, button, dummy cell and heater; works-like top cap with the umbilical.
6. Head and neck onto the drum; bring-up on the bench supply, then on the pod's cell (as Rev A).
7. Puck onto the hub dot to dot; check the interlocks and the button sequence; the build checks of 3.9.
8. When a glass sample has passed T17, move the hub, nut, cartridge, basket and puck onto it in the same order, without the spacer ring.

**Time.** MJF prints 7 to 12 days door to door [recalled K10]; own prints 3 to 4 days; finishing 2 to 3 days; the 12.5 in ring 2 days with its cure; assembly 2 days; moving to glass half a day. About three weeks elapsed from GA.

**Done looks like.** From 1 m it looks like the renders. It runs Low, Medium and High from the cap button with the three-segment ring. It survives a cook on the PC dome with the PC below 110 °C. It seals on the 10, 11, 12 and 12.5 in pans. It moves to a glass sample once one passes T17.

### 3.12 Tempered-glass samples

**When.** RFQ this week; chase on day 5. A written answer on the hole by the end of week 2; order samples then. Samples take 2 to 5 weeks [recalled K10]: expect them in weeks 4 to 7. A stock form needs no new tool; a new R 172 form adds tooling and time, so ask. Chinese New Year (early February 2027 [recalled]) closes factories for weeks: get pilot quotes in before mid-January.

**Who.** Four lid makers from P04, to get two good answers [all WEB P04]: Chaozhou Shixing Tempered Glass Lid Factory; Fujian Master Xiao (silicone-rim lids); Yongkang Proshui (sample quantities); Meanco (high-dome lids).

**What to send.** A one-page 2-D drawing of the glass only (from `glass.stl`), and this list. `docs/materials_cleaning_assembly.md` section 4.5 adds tolerances: merge the two and send one RFQ. How to read this table: one line of the RFQ per row.

| Item | Content |
|---|---|
| Part | Tempered soda-lime glass lid dome, spherical cap R 172 mm (lead 8.2). Your stock high-dome form with a 62 to 68 mm rise at Ø280 is acceptable if our food-room rule still holds: tell us its radius and rise |
| Size | Ø280 mm, your tolerance; rise (hole edge to glass edge) about 66 mm |
| Thickness | 3.0 mm (our baseline). 3.2 mm is acceptable if it is your stock thickness (decision record 12.3 item 7): quote both |
| Hole | One centre hole Ø92 ± 0.5 mm, ground and polished, arrised 0.5 to 1 mm on both faces, cut before tempering. **No other holes** (lead 12.2 item 6) |
| Edge | Ground and arrised; no chips over 0.5 mm. Tell us the edge profile |
| Temper | Fully tempered; surface compression ≥ 69 MPa (ASTM C1048) or your equivalent; send polariscope or stress data |
| Fragmentation | Your standard (EN 12150-1 or GB 15763.2); state the count you reach at 3.0 mm, including one 50 × 50 mm square at the hole |
| Thermal shock | ΔT ≥ 180 K; state your method |
| Mass | Nominal mass and tolerance at 3.0 mm (our design: about 537 g bare, 542 g with frit [CAD V4]) |
| Frit (option; samples may be plain) | Lead- and cadmium-free graphite ceramic frit on the outer face: a 20 mm band round the hole (r 46 to 66), an 8 mm band at the edge, one alignment dot |
| Rim (option) | Your stepped platinum-silicone rim, heat-stabilised, with seats for 10, 11, 12 and 12.5 in pans at about r 128 / 139 / 149 / 158 mm, **all on one plane** 1.93 mm below the glass underside at its edge; rim r about 124 to 166, lid Ø332. Quote it with and without a brushed-stainless trim band 0.3 × 5 mm at r 157.4 to 162.4, held by a rolled edge over a moulded bead, no adhesive (lead 9.8, 12.3 item 6). Samples may come with your stock rim |
| Food contact | Declarations for glass, frit and silicone (FDA / LFGB) |
| In writing, please | The largest centre hole you have tempered in 280 mm and 300 mm domes. Do you accept Ø92 in Ø280 × 3.0 mm? If not, quote Ø300 × 3.0 mm with a Ø100 hole (lead D2 fallback) |
| Quantities and prices | 5 to 10 samples, mostly 3.0 mm; sample price, set-up fee and courier; price at 1k and 5k; MOQ; sample and production lead times; tooling if a new mould is needed |
| Packing | Each piece in a rigid carton, edge protected |

**Why the rise matters.** The rim hangs from the glass edge, so a form with less than about 66 mm rise lifts every pan seat by about the difference and takes the same amount off the 30 mm food room, unless the rim's seal fin is made longer [calc]. T18 part B checks each sample. **Why 3.0 mm**: 3.2 mm glass takes the lid to about 1,115 g, inside the 1,120 g limit but over the 1,100 g target (12.3 item 7).

**Pass at G1** (spec 9.3): written confirmation of the hole; ΔT ≥ 180 K; sample price ≤ $30; production ≤ $3.5 at 1k. If no factory confirms: the second factory, then the Ø300 / Ø100 fallback (lead D2).

**Tools for receiving samples.** Calipers, printed go/no-go gauges (91.5 and 92.5 mm), an R 172 template, the T18 bridge gauge, two polarising sheets, a loupe, clear packing tape, a centre punch, a kitchen scale (1 g), safety glasses and cut-resistant gloves.

**Time.** About 2 h to write and send the RFQ; 15 min a day to chase; half a day to inspect a batch (T17, T18). **On arrival, run T17 before any sample goes on a hot pan.**

---

## 4. Tests

Each test carries its ID from spec section 9.3 (F = filter, A = air and heat on Rev A, S = safety, E = electrical, U = users, G = glass). Four plan-only checks keep their old numbers: **T16** (fire trips on the bench), **T17** (glass sample acceptance), **T18** (food room, fit, height and mass) and **T7** (room-level smoke). For each test: why, where and when, set-up and instruments (by list row), the steps, what to write down, the pass and fail numbers, and what follows a fail. The pass numbers come from the decision record (section 12.3 wins) and spec 9.3; where the plan had to choose how to apply one, it says so and section 6 lists it for the lead.

### 4.0 Common rules

**Logging.**
- Firmware 0.4 writes one CSV line per second on the USB serial port (115200; `docs/electronics.md` A12.4): `t_s, state, user_spd, run_spd, stepup, cell_stepup, cap, rail, duty_pct, rpm, rpm_set, T_exh_C, dTdt_Kps, T_cell_C, V_bat, V_bus, usb, ce_inhibit, chg_fold, charged, cart, hotlid_wake, filter_wh, filter_due, fault, events`. Lines starting with `#` carry the settings (fan, cell, Medium set-point, every trip level) at every start. `stepup` is the exhaust step-up, `cell_stepup` the cell step-up, `chg_fold` the charge fold-back.
- It does not log fan power, pressures or thermocouples. Log fan power with the INA219 (RA-23) and the pressures with the SDP810s on the rig logger (3.1 B); the thermocouples on the two 4-channel loggers (RA-36, RA-49).
- **Lining the files up**: start both thermocouple loggers together; at the start of every run press the button three times quickly (the `events` column shows the presses) and write down the loggers' clock times.

**Firmware test hooks** (version 0.4). How to read this list: the serial command and what it does.
- `t<duty>`: a fixed duty for calibration runs (`t0` or `x` ends it). Neither step-up acts in this TEST state; every stop still applies; a button press ends it.
- `s`: a duty sweep, 20 to 100 % in 10 % steps of 20 s.
- `m<L/s>`: the Medium set-point, 3.60 to 4.00 L/s, until the next reset (A5). Values outside the range are refused.
- `g`: hot-lid wake on or off until the next reset. For fan-off tests set `HOT_LID_WAKE_DEFAULT = false` and upload instead, so a reset cannot turn it back on.
- `gasA3`: fire stop log-only until the next reset, for the gas runs only (refused unless the build has `ALLOW_GAS_SURVEY_MODE = true`).
- `?` help, `c` settings, `h` header. Every protective action logs a `fault` code and an `events` entry, with the fire-stop cause (`FIRE_LEVEL`, `FIRE_RATE`, `FIRE_SENSOR_LOST`) and the cell events (`CELL_STEPUP_ON`, `CELL_STEPUP_OFF`, `CELL_55_ABORT_TEST`).
- Not in it: a scripted typical cook. Run E2 by hand on a timer.

**Rules for the hooks (safety).**
- No test mode ever disables the fire trip, the cell-temperature stops or the low-voltage cut-off, with **one exception: the gas runs** (A3 gas run, A10), where the fire stop only logs so that you learn the gas maximum. That mode needs the build switch and a deliberate command after each reset; its name (`FIRE_LOG_ONLY`) is on every CSV line; every reset returns the normal fire stop. During it the 170 °C thermostat is the only fire cut, the cell is the dummy, a second person stands at the hob with the fire kit, and it never runs on the PC dome.
- Every power-up or reset starts in normal mode with all protections on and the trips at the lead 9.4 values: **150 °C level, 5 K/s rate armed only above 120 °C** (provisional until the gas runs). A sensor lost while it last read above 120 °C counts as fire.
- The fire-stop latch survives a reset, a brown-out, USB and a puck or cartridge refit (it is kept in flash): the fan stays off until the exhaust is below 60 °C and the button is pressed.
- The button is debounced; a cap held down never starts the fan.

**Run sheet** (one per run):
- run ID, for example `A2-RA-20261215-03` (test, build, date, run);
- configuration: dome (PC, mule or glass sample), puck (Rev A drum or Rev B), seam insert (30° or 15°) and any taped sectors, fan, cartridge ID and its cap (2.0 or 1.5 mm, matched or CAD), basket set, hole ring taped or open, Medium set-point, firmware version and build switches, S1 heater on or off;
- pan and size, hob and setting, pan temperature (IR at three marked spots, RA-40);
- room temperature and RH; **still air** confirmed: doors and windows shut, no extractor hood, no fan blowing, nobody moving within 2 m, 5 min settled (the simulations and rule S1 are in still air);
- what happened; photo and video file names.

**Thermocouples.** Glass-braid K-type (RA-37, RB-28) on 8 channels (RA-36 + RA-49). Fix junctions with Kapton tape; run wires through the dome's grommets, never under the rim. How to read this table: the channel name used in the tests, and where its junction goes.

| Name | Where |
|---|---|
| IN1, IN2 | **Fresh-air inlet gap**: at the drum foot, mid-height of the gap, 2 mm in from the drum face, junction in free air; IN1 away from the pan handle, IN2 at 180° (the wire taped to the top of the glass) |
| EX | **Exhaust**: in the clean air next to the exhaust NTC, under the inlet guard (spec A9; on Rev A just ahead of the 7530's inlet); a second junction 2 mm inside the seam passage if you have a spare channel |
| CI | **Cartridge inlet**: in the dirty plenum 2 mm under the pack centre, the wire passed up through one cone hole from outside |
| DC | **Dummy cell** at mid-length (RA-12, RB-29) |
| HS, HA | **Head shell** underside where the knuckles go; **head air** 10 mm below the head |
| RM | **Room**: 1 m from the hob, 1 m high, shaded |
| PAN | Pan floor (or the IR thermometer at three marked spots) |
| PC85, PC110, PC130 | Inside of the PC dome at r 85, 110 and 130 (the PC safety set, section 1) |
| GI, GO, GE | Mule or glass: inside at r 85, outside at r 110, near the rim |
| CAP, FL, DISH, DECK, PT, RIM | Cartridge cap underside at the skirt by the potting; flange; dish underside; fan deck or motor; puck top outside; rim underside and trim band |
| `T_exh`, `T_cell` | The firmware's NTCs: exhaust NTC; the live cell in the pod |

Channel sets used below: **PC set** PC85, PC110, PC130, IN1, EX, RM, PAN, DC. **Sear set** IN1, IN2, EX, CI, DC, HS, HA, RM. **Gas set** IN1, IN2, EX, CI, DC, HS, RM, PAN. **Heat-map sets** (run twice): IN1, EX, CI, CAP, DECK, PT, RIM, RM, then GI, GO, GE, FL, DISH, HS, DC, PAN.

**Pans and hobs.** A 12 in (30 cm) cast-iron pan for thermal and loading runs (K09) and for the timed fog test (the simulated case). The four seats: 10, 11, 12 and 12.5 in pans (25.4, 27.9, 30.5 and 31.8 cm) plus one spouted skillet; the donor rim seals 10 to 12 in, the 12.5 in uses the cast ring. A portable 1.8 kW induction hob for repeatable heat [recalled K03]; a household radiant hob where a test names it; gas only in the gas runs. Pans and hobs are not in the lists.

**Repeats.** Thermal and flow: 2 runs. Particle and Δp: 3 runs. Room smoke: 4 to 5 runs per arm in random order. Odour: 6 or more panelists. Noise: each set-point twice, on different evenings. The timed fog test: as A2 says.

**Stop the test at once if:**
- a live cell reaches 55 °C (`CELL_55_ABORT_TEST`), or a dummy cell passes 55 °C (S1 has failed);
- oil reaches 250 °C;
- a printed part reaches its realistic limit (K09 §7 [recalled]: MJF PA12 about 110 °C, PAHT-CF about 130 °C, PPS-CF about 180 °C, high-temperature SLA about 150 °C unloaded);
- the fan on the PC dome stops, or the PC passes 110 °C anywhere (heat off, lid off with oven gloves);
- in a log-only gas run the exhaust passes 150 °C (heat off), or the CO alarm sounds (heat off, ventilate, leave the room);
- anything burns: heat off, lid on, metal cover.

**Fallbacks, in their order.** How to read this table: the finding, then what you try, left to right. Each step is a same-day swap; the lead rules after the last one.

| Finding | First | Then | Then |
|---|---|---|---|
| Fume reaches the glass (A6 fails) | **The spare cap with the 1.5 mm nozzle** (A12), same day | **The hole ring opened** (A11), as an experiment | The lead (lead 10.4: cap lip 8 mm longer; the cone further inboard is a CAD change) |
| The fog clears too slowly (A2 fails) | Check the nozzle and the inlet gap (3.9 build checks) and repeat | A12 (the 1.5 mm nozzle flushed about 10 % more in the simulation, though not with the inboard cone) | A11, then the lead |
| Outlet air captured by the inlet (A7 fails) | A8: the 15° and 30° inserts, same day | | The lead (a steeper seam was not simulated and would warm the head) |
| Rule S1 fails, or passes with less than 2 K to spare | **The taped seam sectors** (S5) | | The lead (step-up threshold, Low use, head design) |
| Exhaust over 75 °C at Medium (A9) | Confirm the flow (A1) | | The lead (lead 11 item 5: the exhaust limit wins over 45 dBA) |
| Gas: inlet gap over 60 °C, or a gas pass number missed (A10) | | | The lead, before anything is said about gas |

### 4.1 Gate 0 tests: the filter rig

#### F0. Rig qualification (weeks 1 to 2)

- **Why.** Prove the rig measures Δp and efficiency well enough to choose a media.
- **Set-up and instruments.** The rig (3.1): nozzles, SDP810s (G0-03, RA-38), the two PM sensors (G0-05), the bag-in-box calibration (anemometer RA-45 optional); the flat-sheet holder, then the cartridge box.
- **Steps.**
  1. Empty rig. Incense on a metal dish in the tote; upstream PM2.5 between 50 and 300 µg/m³ (cheap sensors saturate and mis-size above that [recalled]). Log 5 min at 0.34 L/s and at 4 L/s. Swap the two sensors and repeat. The mean down/up ratio is the rig factor k.
  2. One media sheet, clamped and re-clamped three times: Δp at 0.2 / 0.34 / 0.5 L/s; efficiency at 0.34 L/s.
  3. One cartridge with its basket in the cartridge box, removed and refitted three times: Δp at 3.0 / 3.65 / 4.0 / 6.0 L/s (6 L/s needs the Delta); efficiency at 3.65 and 4.0 L/s.
  4. The leak checks: the foil disc (3.1 D), each cartridge (3.2 step 8), the basket (3.3 step 12).
- **Record.** Rig CSV; k; every repeat; leak readings.
- **Pass** (spec F0). Δp repeats within ±5 %; efficiency within ±5 points; 0.95 ≤ k ≤ 1.05 after averaging both sensor positions; leak checks as in 3.1 to 3.3.
- **If it fails.** Leaks at flanges and taps (smoke pen); a sensor too close to a fitting; the aerosol not mixed (stronger tote fan); concentration too high (dilute); the nozzle Cd (recalibrate). Fix the rig before any media decision.

**Efficiency used in F1 and F3:** η = 1 − (C_down / C_up) / k, from 2 to 3 minute steady averages, background subtracted, averaged over both sensor positions.

#### F1. Media, pack and path (weeks 1 to 2; the G0 decision)

- **Why.** Choose the particulate grade by discharged efficiency per pascal (lead D3), learn what media the donor panel carries, and measure the three parts of the fume path in their basket: cone with mesh, pack, chimney mouth with carbon.
- **Instruments.** The rig; media G0-07, G0-08, G0-09, the donor panel G0-22, MERV 13 G0-19 (optional); IPA; an oven checked with a thermocouple; canola oil, a stainless cup, a hot plate, a thermocouple in the oil.
- **Part A: flat sheets.** Ø90 exposed at 5.3 cm/s (0.34 L/s). The D4 pack runs slower (3.7 cm/s at Medium on 0.108 m² [CAD V4]), so the sheet test is conservative on Δp. Three pieces of each media, each in three states: fresh; discharged (24 h in a closed box over an open dish of 99 % IPA, not touching it, ISO 16890-4 style, then 24 h airing outdoors in the shade); heat-aged (24 h at 85 °C). For each piece: Δp at 0.2 / 0.34 / 0.5 L/s; efficiency at 0.34 L/s with incense; efficiency with heated-oil smoke (5 mL canola at 230 to 250 °C in the cup on the hot plate, never above 250 °C, never unattended, fumes led into the tote).
- **Part B: cartridges in their basket.** Cartridge box with the split taps (3.1 E); cartridges C1 and C4 (C4 for efficiency if it is glass). Δp of the three parts and of the whole path at 3.0 / 3.65 / 4.0 / 6.0 L/s, honeycomb in and out, **the cone with and without the flame-trap sleeve**; efficiency at 3.0 / 3.65 / 4.0 / 6.0 L/s with incense and heated-oil smoke. Count the open cone holes and use the measured hole diameter (3.3 step 2).
- **Record.** Δp; PM1 and PM2.5 efficiency per state; quality factor q = −ln(1 − η) / Δp; the three split pressures; the cone's open area; the media area of each cartridge.
- **Expected** at 4.0 L/s cold on the bench [model D4, production parts]: cone holes 5.9 Pa, flame-trap sleeve 6.4 Pa, dirty plenum 0.3 Pa, pleat media 34.1 Pa and pleat channels 2.9 Pa (the pack: 37.0 Pa), clean plenum and chimney mouth 4.4 Pa, carbon 10.3 Pa: **64.3 Pa from the cone to the top of the carbon**. The prototype cone with the listed mesh is expected to read roughly 8 Pa more (est., 3.3). Hot at Medium the fix study gives 13.0 Pa across the cone and mesh, 43.8 Pa across the pack and 12.9 Pa across the carbon [CFD fix]. About 65 to 85 % of smoke mass per pass (lead §6).
- **Pass** (spec F1, R7).
  - The chosen media: flat-sheet Δp ≤ 50 Pa at 5.3 cm/s; **PM2.5 by mass ≥ 65 % discharged** (goal 75 %); sensor-reported PM1 ≥ 55 % (indicative only: these sensors do not see below about 0.3 µm, section 6).
  - **Pack ≤ 41 Pa and path ≤ 71 Pa at 4.0 L/s cold** (spec F1: the model's 37.0 and 64.3 Pa plus about 10 %). Correct the pack for your actual media area first (at equal flow the media part scales as 1 / area). For the path, use the run with the sleeve lifted out plus the model's 6.4 Pa for a production sleeve, because the listed cloth is coarser than production (3.3). Each part within ±25 % of its model value (A1).
  - Donor media: if its efficiency falls sharply after IPA it is a charged synthetic; use the donor cartridges for fit, flow and pressure only.
- **If it fails.** The glass grade misses on efficiency: test E10 glass in a cartridge (more pressure). The charged media wins fresh but loses after IPA or 85 °C: it stays rejected (spec 10). Pack high: pleat pitch (crowding), potting that blinds pleat ends near the frame. Cone high: the open area (hole size, blocked holes, the lap) and the mesh. Tell the lead before changing grade (D3).

#### F2. Carbon and odour (Gate 0 rig part; panel on Rev B in weeks 6 to 7)

- **Why.** Show that the carbon makes a difference people can smell.
- **Part A: blind panel (at home).** Bacon (F3 protocol) in the kitchen: open pan against PanHalo at Medium (and the Walfos plain lid if time allows); separate sessions in random order; air the room back to baseline between sessions. Five minutes after cooking ends and the pan is taken out, 6 or more panelists enter one at a time and rate odour at 1.5 m from the hob on a 6-point scale (0 none to 5 very strong); again at 30 min. They do not know which arm they smell. No tasting. Repeat with fish if you can.
- **Part B: carbon single pass.** Toluene probe with a PID upstream and downstream of the honeycomb at Medium flow, in a fume hood at a university lab (toluene is toxic: not at home; 4.9). At home an ethanol probe with an SGP41 pair (not in the lists) is a rough rig check only: ethanol is weakly adsorbed and reads low (section 6). Compare 200 / 300 cpsi and 16 / 22 mm plugs.
- **Record.** Scores per panelist; PID ratio (lab); plug grade and length.
- **Pass** (spec F2, R8). Lid-on at least 2 points better than the open pan at 1.5 m. At least 45 % initial single pass on toluene at Medium (estimate 48 % at 4.0 L/s and 52 % at 3.6 L/s [model D4]).
- **If it fails.** The 300 cpsi plug; 22 against 16 mm; then the spec's options (an acid-impregnated slice for amines, KMnO₄-alumina for aldehydes). Back to the lead (decision D4).

#### F3. Loading, grease path and clogging (Rev A from week 3; Rev B to week 8)

- **Why.** Cooks to "filter due"; that grease drains to the flange and dish and not into the cone holes; whether the holes and the mesh clog; data for the life estimator.
- **Protocol** (proposed from K09 §19 and §22; the spec's "K03 bacon + steak protocol" does not exist, section 6):
  1. Bacon: 8 slices, 225 ± 10 g, the same brand and cut every time, straight from the fridge.
  2. The same 30 cm cast-iron pan; induction at a fixed setting; preheat with the lid on to a 200 °C pan floor (IR, three spots).
  3. Before heating, run 60 s at the fixed Medium duty and log rpm and fan power (INA219): the estimator signal.
  4. Bacon in, lid on at Medium. 4 min; flip (lid up 10 s or less); 4 min. Heat off; run-on as the firmware does it.
  5. Weigh the cooked bacon and the poured-off fat.
  6. **Basket and sleeve into the dishwasher after every cook** (this counts for S4 too).
  7. Cartridge (C3): cool 30 min in a closed box; weigh it without its plug to 0.01 g (G0-16) next to an unused control cartridge weighed at the same time (corrects for humidity); weigh the plug separately.
  8. **Grease path** (lead 9.2, 12.2): with a torch, look at the pack's underside, the flange and the dish before washing. Grease should drip from the pack onto the flange and dish, run outward on the flange to the basket drum's corner, and pool in the dish below the cone; none should bridge into the cone holes. Photograph them.
  9. **Loading pattern** (spec F3; Issue 43): photograph the pack's underside under even light at cooks 5, 10, 20 and 25. The simulation expects the centre to load faster (its face flow is 0.71 to 1.42 times the mean, highest at the centre [CFD fix]).
  10. **Clogging**: C3 in its basket on the rig with the split taps (3.1 E): the cone-with-sleeve Δp at 4 L/s after each washed cook at 0, 5, 10, 20 and 25 cooks; hold the washed basket against a light and count blocked holes.
  11. The pack Δp (split taps) at 4 L/s cold after every cook; full efficiency (F1 part B) at cooks 5, 10, 20 and 25.
  12. Stop at 25 cooks, or when the pack Δp reaches 2 × clean.
- **Record.** Mass gain per cook; Δp of pack and cone; rpm and power at the fixed duty; fat mass; grease and loading photos; blocked holes; room temperature and RH.
- **Expected.** About 120 mg per typical cook reaches the cartridge; life about 30 cooks (19 to 37), carbon 18 to 36 [pending D4 model]. Bacon is a heavy load, so cooks-to-due on bacon read low.
- **Pass** (spec F3, R9). Media Δp ≤ 2 × clean after 20 cooks; the estimator flags 2 × within ±15 %; a projection of ≥ 25 typical cooks (goal 35); grease drains to the flange and dish, not into the cone holes. Proposed here: the cone-with-sleeve Δp back within 10 % of new after each wash, and no hole blocked after 25 washes.
- **If it fails.** Grams per cook high: the mesh and the cone must catch more before the pack. Δp climbs fast: check that the pack's underside drains. Holes bridge with grease: the lowest-hole margin and the flange slope (lead). Then tell the lead: life sets the cartridge cost per cook.

### 4.2 Rev A air tests on the clear PC dome (week 3)

PC rules for all of these (section 1): fan on, electric or induction, the first hot run on a 180 °C pan with the PC set of thermocouples, 230 °C only if the PC stayed below 100 °C, stop at 110 °C. Use the smoke cartridge C2 (and C5 for A12), with dome-matched caps if 3.4 C step 5 called for them. Send the videos and the times of every configuration to the lead the same day: these results decide the basket and cap before any tool is ordered (lead 10.7).

#### A2. Containment and the timed fog test of the dome sweep

- **Why.** The air under the dome must be replaced fast enough that food sears instead of steaming. Decision record 12.3 item 1 sets what matters: the dome's average **dew point** (60 °C or lower at Medium; 65 °C hard limit at any speed) with the glass at least 5 K above it. The flushing flow itself is not a pass number (the older 2 L/s figure is withdrawn). The fog test checks it on the real lid, and A2 also checks that no smoke escapes at the rim.
- **When and where.** Rev A puck on the PC dome in week 3; Rev B on the PC dome in week 6; **the binding repeat on a tempered-glass sample** with the 12 in pan (spec 9.4).
- **Instruments.** Fog machine (RA-50) with its metal tube through the r 125 port down to 10 mm above the pan floor centre; a phone on a tripod at 60 fps with focus and exposure locked, side-on at rim height, and a second view at about 45° from above that sees into the pan; black cloth behind the lid; a lamp from the side; the 532 nm line laser (5 mW or less; not in the lists) for the cold run; smoke pen (G0-15); SDP810-125Pa (RA-38) on the dome taps; IR thermometer (RA-40); the PC thermocouple set. Free video software (Tracker, or ImageJ / Fiji) to read brightness.
- **Before you start.** Measure the volume under the lid with each pan (3.4 C step 8): V in litres.

**Part 1: containment** (cold first, then an empty pan at 180 °C).
1. Read the dome pressure p_dome at Low, Medium and High (High as far as the fan reaches).
2. Hold the smoke pen 5 mm outside the rim at 8 points, at the spout and at the pan handle. Film each.
3. Repeat with the lid shifted 5 mm off-centre.
4. On the 10, 11, 12 in pans (donor rim), the 12.5 in pan (cast ring; check the ring's seal at the 8 points first and whether the lid sits level) and the spouted skillet.

**Part 2: the cold run, the path of the air curtain** (no pass number: a cold dome was not simulated; 12.3 item 2).
1. Cold pan; dark room; laser sheet through the axis (or the side lamp).
2. Fan off: fill the dome with fog from the pan floor until the rim area is opaque. Start the fan at Medium and film. Repeat at Low and High.
3. **Tag the fresh air**: with the fan running, feed a little fog into the inlet gap through a thin tube held at the gap, at four points round it in turn. Mark r 100, 115 and 118 on the outside of the dome with thin tape. Write down where the tagged air leaves the glass and where it turns in towards the basket.

**Part 3: the timed hot run (the pass test, 12.3 item 2).**
1. The 12 in cast-iron pan on induction (the simulated case: 4.9 L under the glass, the pan up to its rim included); hole ring taped.
2. Pan floor at searing temperature, 230 °C (IR at three marked spots), after the PC's first run at 180 °C stayed below 100 °C.
3. Medium (the set-point in use; also 4.0 L/s if the fan reaches it); 10 minutes steady with the lid on.
4. Camera running; a **2 s puff** of fog at the pan floor with the fan running. Time from the end of the puff.
5. **Reading "90 % clear"**: in the video software draw four boxes: the whole dome; just above the pan floor (top view); under the glass at about r 100; near the rim. For each, subtract the brightness of the clear dome before the puff; the box is 90 % clear when its extra brightness has fallen to 10 % of its peak. The pass number applies to the whole-dome box; write down all four (the layer over the pan clears last, `interior_results.md`).
6. Run it three times (spec A2) and take the average as the result. If that average is between 8 and 9 s, run three more puffs and use their average (12.3 item 2).
- **Record.** V; the four times per run; videos; p_dome per speed and pan; containment pass or fail at each point; where the tagged air leaves the glass; PC and pan temperatures; room temperature and RH.
- **Expected.** About 6.5 s to 90 % clear for the 4.9 L dome at Medium [CFD fix]; dome suction 22.8 Pa mean at Medium and 13.2 Pa at Low (at least 6.9 Pa everywhere on the glass and rim at Low) [CFD fix]; the air-wash attached to about r 118; inflow at every opening.
- **Pass.**
  - **Timed hot run** (12.3 item 2): **90 % clear within 8 s passes; more than 9 s fails** (on a wet sear the humidity limit would be exceeded); between 8 and 9 s the average of three repeats decides. Plan reading: an average of 8 s or less passes, over 9 s fails, and an average still between 8 and 9 s is marginal and goes to the lead with the videos.
  - **Dome size** (plan reading): the 8 s and 9 s are for the 12 in pan under the glass (4.9 L). On a dome whose volume is more than 10 % larger (the PC dome probably is), 8 s still passes; a time between 8 s and 9 s × V / 4.9 counts as "indicative, confirm on glass"; above 9 s × V / 4.9 it fails. On a smaller dome (the 10 in pan) record the time only.
  - **Containment** (R3, R4): inflow at every point at Low; no visible escape from Low to High with the lid seated, on all four pans and the spouted skillet; dome suction 5 Pa or more at Low.
  - **Tagged fresh air** (lead 10.5): it runs down the glass close to the rim before it turns into the basket (judged by eye).
- **If it fails.** Check the nozzle (3.4 C step 5) and the inlet gap first and repeat. Then the fallbacks of 4.0 the same day: A12 (1.5 mm cap), then A11 (hole ring open). Then the lead. A leak at a spout or a warped pan: the rim lip (K03 §5.1); on the 12.5 in pan, the cast ring's fit first.
- **On glass** (the binding repeat): add a hot start: on the 230 °C pan, fan off for 1 minute with the lid on (glass only, never PC), then switch on at Medium and time a puff as in part 3: the same result is expected (no hysteresis was found in the simulation).

#### A6. Fume on the glass

- **Why.** The air-wash must keep fume off the glass (lead 12.2 items 4 and 5). With the cone moved inboard the simulation keeps the glass at about 2 % of the fume level of the air entering the cone.
- **Set-up.** PC dome, Rev A puck at Medium, steady 10 min on a 180 °C pan (and on 230 °C if the PC rule allows); incense (G0-15) burning on a small metal dish at the pan floor, or fog fed slowly through the tube, so the air entering the cone reads 50 to 300 µg/m³; the laser sheet through the axis; tape marks at r 100, 115 and 118.
- **Instruments.** One PM sensor (G0-05) in a small sealed box with two Ø1.5 to 2 mm metal sampling tubes: the **glass tube** through the r 100 port, its tip 2 to 3 mm from the inner surface, and the **cone tube** through the r 90 port, bent down outside the basket and in under it, its tip 5 mm below the cone's holes. The dome is under suction, so the sample must be pulled out: a small 5 V diaphragm air pump (about 0.5 L/min; not in the lists) after the sensor box, exhausting outdoors; or connect the box outlet to the fan-inlet plenum tap (p_plen), whose suction is far stronger than the dome's, so the sample flows through the box into the fan with no pump. A three-way valve or two pinch clamps choose the tube.
- **Steps.**
  1. Background with no smoke: 2 min on each tube.
  2. Smoke on; wait 3 min.
  3. Sample the cone tube 2 min, then the glass tube 2 min; repeat three times.
  4. Film the laser sheet: is there a clear, dark layer along the inside of the glass, and down to which tape mark does it reach?
  5. After the bacon cooks of F3 on the PC dome or glass, wipe the inside of the glass with a white tissue at r 90 to 110 and near the rim: a yellow film means fume reached the glass.
- **Record.** The six 2-minute means and backgrounds; ratio = (C_glass − C_background) / (C_cone − C_background); how far the clear layer reaches; the wipe results.
- **Expected.** Fume at the glass 0.021 of the exhaust level; the air-wash attached to r 118 [CFD fix, 25 °C make-up air; the jet is transitional and the turbulence model may misjudge it: this test is the real check].
- **Pass** (spec A6; lead 12.2 item 5). The clear air-wash layer stays on the glass **to r 115 or beyond**; the particle level at the glass is **0.1 or less** of the level entering the cone.
- **If it fails.** Fit the spare 1.5 mm cap (A12) and repeat the same day; then A11; then the lead.

#### A11. The hole-ring experiment

- **Why.** The fallback of lead 10.4 item 4 (the V1 principle: fresh air in through the dome), kept only as a prototype experiment (lead 12.2 item 6). The production glass has no hole ring.
- **Steps.** Run A2 part 3 and A6 with the holes taped (the production configuration; these are the A2 and A6 runs). Then, the same day, peel the tape off all the holes and repeat both. Hold the smoke pen at a few open holes: smoke must be drawn in (the dome stays under suction).
- **Record.** Clearance times and the fume ratio, taped and open; p_dome both ways.
- **Pass.** An experiment, not a gate: record both. With the holes open some fresh air bypasses the nozzle, so the air-wash is weaker; that is expected.
- **If** the taped dome fails A2 or A6 and the open ring passes: the lead rules.

#### A12. The spare cap with a 1.5 mm nozzle

- **Why.** The first fallback if fume reaches the glass with the 2.0 mm nozzle (lead 12.2 item 4); it changes only the cartridge cap.
- **Steps.** Swap to cartridge C5 (3.2). Re-calibrate the dome-pressure flow meter for this cap on the flow pan (A1 step 3): the narrower nozzle raises the dome suction (about 10 Pa more at Medium: 33.6 against 23.7 Pa [model D4]). Repeat A2 part 3 and A6 at the same settings.
- **Record.** As A2 and A6, plus p_dome and the flow.
- **Pass.** As A6 (and A2 part 3).
- **If it also fails.** The lead rules.

#### A7. Smoke test at the seam, with thermocouples in the inlet gap

- **Why.** The air outside the lid can settle in two patterns: escaped (the warm jet rises away) or captured (it curls down and the inlet swallows it, about 82 % in the simulation). The 30° seam did not hold the captured pattern in any simulated case, but the model is round, steady and in still air. This test tries to trip it (lead 12.1 item 7).
- **Set-up.** Rev A puck with the **30° insert** on the PC dome; 12 in pan on induction; still air; thermocouples IN1 and IN2 in the inlet gap, EX, RM, PAN and the PC set (8 channels); the firmware log (T_exh). Smoke pen (G0-15) or a thin fog stream from the fog machine's tube.
- **Step 0: is the jet even?** Tape eight tissue tufts (5 × 30 mm) 5 mm above the seam at 45° spacing. At Medium they should all lean out at about the same angle. If some sectors are weak, fix the equaliser ring (3.6) before going on.
- **Steps**, at Low, Medium and High (High as far as the fan reaches):
  1. **Switch-on, cool exhaust**: lid on the cold pan, fan on, then the hob on to bring the pan to 230 °C (180 °C for the PC's first run). For the first 5 minutes hold the smoke stream 10 mm out from the seam at four points round the drum, and once 10 mm below the seam, between seam and inlet.
  2. **Hot**: after 10 minutes at the speed on the hot pan, the same smoke positions.
  3. **Disturbance**: wave an A4 card (or your hand) past the drum about 50 mm out at about 0.5 to 1 m/s, three passes; step back; watch the smoke and the inlet thermocouples for 3 minutes.
- **Record.** Videos; IN1, IN2, EX, RM at 1 Hz. For each disturbance: the 60 s mean of IN1 and IN2 just before, and the mean from 30 to 150 s after; the rise in kelvin.
- **Expected** [CFD fix, exterior; 25 °C room]: inlet air about 37 °C at Medium (41 °C at Low, 32.5 °C at High), warmed by the pan wall, not by the exhaust; locally up to about 46 °C. The captured pattern would put it at about 64 °C at Medium.
- **Pass** (spec A7; decision record 12.3 item 3):
  - no outlet smoke drawn down into the inlet in still air;
  - **no jump in the inlet-gap temperature after the disturbance**. About +3 K would mean 10 % of the exhaust returning, about +25 K the captured pattern. Plan reading: a rise of less than 3 K that does not last 2 minutes passes; a rise of 3 K or more that lasts 2 minutes fails;
  - **backstop**: the inlet-gap air is no more than 20 K above the room at Medium, steady, on an induction or electric hob.
- **If it fails.** A8 the same day (is the angle the cause?), then the lead (12.1 item 1).

#### A8. The 15° and 30° seam inserts

- **Steps.** The same day and pan as A7: heat off, lift the lid to a trivet (PC rule), swap to the **15° insert**, repeat A7 steps 1 to 3 at Medium; then swap back to the 30° insert and repeat once more, to show the 30° result repeats.
- **Record.** As A7, for each insert.
- **Pass** (spec A8). The 30° insert never shows the captured pattern. The 15° insert is expected to capture (the model says the angle decides it); if it does not, the model is pessimistic, which is safe: record it.
- **If the 30° insert captures.** The lead decides (a steeper seam was not simulated and would warm the head further).

#### A4. Fog and rain-back

- **Set-up.** PC dome; a cold lid on a pan of water at a steady simmer at a fixed induction setting; then an 8-minute sear.
- **Steps.** Lid on, Medium: time to a clear dome; watch for drips falling back into the pan and for condensation on the glass. Then an 8-minute sear (two strip steaks or bacon): weigh the basket and the cartridge (plug out) before and after (G0-16).
- **Record.** Time to clear; where each drip came from; the mass gains.
- **Pass** (spec A4). Glass clear within 2 min at Medium; no condensation on the glass once steady (the simulation gives the glass 11.2 K above the dome dew point [CFD fix]); no drip-back onto the food. Decision record 12.3 item 8: clean condensate from the glass or the air-wash slot may drip into the pan during a cold start or with the fan off, as with any glass lid; **nothing that has passed the filter or collected in the basket may drip into the pan.**
- **If it fails.** Preheat guidance (K09) before any hardware change; tell the lead.

### 4.3 Rev A flow, sound and heat (weeks 2 to 4)

#### A1. Flow and pressure: the system curve, and the flow meter for hot runs

- **Why.** Know the real flow at Low, Medium and High, where the pressure goes, and the duties that give each speed hot.
- **Set-up.** Fans alone on the rig (V1, Delta, 7530, the printed wheel): throttle from open to shut at fixed duties or supply voltages. Then the full Rev A stack on the flow pan, cold, with the dome tap (p_dome) and the fan-inlet plenum tap in the deck (p_plen). Then hot: the same lid on the 12 in cast-iron pan on induction, empty, 230 °C.
- **Instruments.** The 30 mm nozzle and an SDP810 (flow); SDP810s for p_dome and p_plen (RA-38 for p_dome); INA219 (RA-23, fan power); the firmware CSV (rpm, duty); tachometer RB-25 for the ESC fan.
- **Steps.**
  1. Fan curves: flow against static pressure rise at each duty.
  2. Full stack, fresh-air inlet taped shut, so all air comes in through the flow-pan nozzle. Duty sweep (`s`). At each step record Q, p_dome, p_plen, rpm and fan power: this calibrates the filter stack's Δp (p_dome − p_plen) against flow, in place.
  3. Inlet open, nozzle plugged: normal operation. The same sweep. Read the flow from step 2 and so calibrate **p_dome against flow**. The fresh-air path carries fresh air even over a hot pan, so this curve is your flow meter for the hot runs. Repeat it whenever the cap (nozzle), the dome or the drum changes.
  4. Hot: each speed, 10 minutes steady. Record p_dome, p_plen, rpm, power, IN1 and T_exh. Read the flow from step 3's curve after multiplying p_dome by 298 / (273 + IN1 in °C) [calc; about ±5 %]: the fresh air is warmer than the room. Set the duties (or rpm) for Low 3.0, Medium 3.60 and 4.00, and High 6.0 L/s on this hot run and write them into the fan profile (the firmware interpolates Medium between its 3.60 and 4.00 points). On the 7530, the 4.00 L/s and High points are full speed.
  5. Optional, 30 min: your V1 lid on the flow pan, to settle its real flow (the model puts it at about 2.4 L/s, 1.8 L/s with a denser pad [model D4]).
- **Record.** CSV `duty, rpm, P_fan`; Q; p_dome; p_plen; T_exh; IN1.
- **Expected** [model D4]. Fan static pressure hot over a 230 °C pan: 89 / 125 / 216 Pa at Low / Medium 4.0 / High (110 Pa at 3.6 L/s, 112 Pa at 3.65 L/s); dome suction 14.1 / 23.7 / 49.5 Pa mean (about half of that at the least-sucked point of the glass and rim). On the cold bench at 4.0 L/s, element by element (the budget the ±25 % pass uses): fresh-air path 22.9 Pa (of which the air-wash nozzle 14.5), cone holes 5.9, sleeve 6.4, dirty plenum 0.3, pack 37.0, clean plenum and chimney mouth 4.4, carbon 10.3, inlet guard 0.9, fan eye 0.8, collector and seam 6.5: **95.4 Pa in all**. The fix study agrees on the part it covers: at Medium, hot, 85.1 Pa from the room to the foot of the chimney and 97.9 Pa to the top of the carbon [CFD fix]. The 7530 was estimated to reach about 3.9 L/s hot on the D3 stack; the D4 lid needs about 11 % more pressure, so expect a little less.
- **Pass** (spec A1). Medium ≤ 99 Pa hot at 4.0 L/s (R2, until the lead restates it: the model needs 125 Pa, spec Issue 3); every element within ±25 % of the model's budget above; dome suction 5 Pa or more at Low (R3).
- **If it fails.** The lever is the Medium set-point (A5), not a hardware change; the lead decides which element to open up.

#### A5. Sound, and the Medium set-point for 45 dBA (lead 9.3)

- **Why.** Medium at 45 dBA or less at 1 m is the lead's target (lead §5, 9.3). The model's central estimate misses it everywhere in the allowed range (45.4 dBA at 3.6 L/s) with about ±4 dB of uncertainty [model D4]: only a measurement settles it.
- **Set-up** (K04 §14.2). The quietest, softest room, late in the evening, with the fridge, heating and computers off; background 30 dBA or less. The lid on its pan on a hard table, cold, fresh cartridge. Microphone 1.0 m from the drum's centre on a line rising 45° from the table; nothing reflective within 1 m.
- **Instruments.** The calibrated USB microphone UMIK-1 with REW software (RA-39) for levels and spectra; a class 2 sound level meter, borrowed (not in the lists), checked with a 94 dB calibrator if you can borrow one; a phone app only for quick A/B (its self-noise is about 30 to 35 dBA, K04).
- **Which fan tells you what.** The 7530 on Rev A (week 3): an upper bound (a forward-curved blower, about 48 dBA rated at a lower duty and 53.5 dBA at full speed, P01). The printed wheel on the outrunner (3.10): the production-type wheel, but the ESC whines (P01, K04): an upper bound too, and closer. The printed wheel on the Nidec 24H (RB-23, optional): the quietest drive you can build; use it when the outrunner reading is within about 2 dB of 45. The fan maker's sample is the final check.
- **Steps: the noise map.**
  1. Background: Leq over 30 s, before and after.
  2. Each speed: A-weighted Leq over 30 s at four positions round the unit; energy average and maximum.
  3. Correct for background; a difference under 6 dB is not a valid reading.
  4. Spectrum at each speed and during a slow 20 to 100 % sweep. Mark the shaft rate, the blade-pass frequency (7 blades: about 522 Hz at the model's 4,473 rpm for Medium at 3.65 L/s, 553 Hz at 4,741 rpm for 4.0 L/s [model D4; calc]; the prototype wheel's own speed may differ) and their harmonics; a line outside them is a whistle or a resonance. Note the ESC's whine separately.
  5. Tap the dome with a fingertip and record its ring; keep the fan's set-points away from those frequencies (K04 §12).
  6. Repeat hot after a cook, and on the 10, 11, 12 and 12.5 in pans.
  7. A/B at 0.25 m for development only; never quote them.
- **Steps: the Medium set-point** (on Rev A in week 3 for a first value; on the printed wheel in weeks 3 to 6 for the value that counts).
  1. Start at the set-point the lead has ruled, or at the firmware default of 3.65 L/s until then.
  2. Put the hot duties (or rpm) from A1 step 4 in the fan profile. Step Medium with `m3.60`, `m3.65`, `m3.70`, `m3.80`, `m3.90`, `m4.00` (the 7530 stops short of 4.0 L/s hot).
  3. At each step, lid on a cold pan on the table: the four-position Leq at 1 m, background-corrected, twice, and the rpm. Separately, on a 230 °C pan, log T_exh and p_dome at the same set-points.
  4. The candidate: the highest flow from 3.60 to 4.00 L/s whose Leq is 45.0 dBA or less on the production-type wheel, with the exhaust at 75 °C or less there (A9) and the dome suction 5 Pa or more at Low.
  5. Give the candidate and its evidence to the lead, who sets the value (lead 11 item 5: if 45 dBA and the exhaust limit cannot both be met, the exhaust limit wins; the model reaches the 75 °C limit at 3.56 L/s). Then write it into `MEDIUM_LPS_DEFAULT`, recompile, and re-run the harness (3.8).
  6. Measure Medium at "filter due" with the loaded F3 cartridge at the firmware's speed cap (R6).
- **Record.** Leq per position, speed and set-point; background; spectra; rpm; the candidate set-point.
- **Expected** [model D4; bare fan at 1 m, free field, no installation credit, about ±4 dB]: Low 43.1; Medium 45.4 dBA at 3.6 L/s, 45.6 dBA at 3.65 L/s and 46.9 dBA at 4.0 L/s; High 53.0 dBA. The central estimate reaches 45.0 dBA only at 3.49 L/s, below the allowed range (and over the exhaust limit there). Medium at filter due, at the speed cap: 47.0 dBA (3.6 L/s set-point) and 48.3 dBA (4.0 L/s). Over a worktop the model expects about 3 dB more than free field: write down which you report. The enclosed inlet, the felt-lined collector and the grommets may be worth 3 to 6 dB (K04), not counted.
- **Pass** (spec A5, R5, R6). Medium ≤ 45 dBA at the chosen set-point. Goals: Low ≤ 41, High ≤ 52 dBA. No tone more than 6 dB above the neighbouring third-octave bands. Medium at filter due ≤ 48 dBA. Rev A with the 7530 is expected to fail: it is the baseline. Every claim states its condition: "dBA at 1 m on Medium, table-top, quiet room, new filter".
- **If it fails.** Never go below 3.60 L/s (lead 9.3). Levers for the lead: the felt liner, grommets, blade count, unequal strut spacing and rounded edges for tones (K04 §12.5).

#### A3. Heat on electric and induction, and the gas-stove survey for the fire trip

- **Why.** Map the temperatures of the hot-side parts, the glass, the rim and the head; collect the gas data that sets the fire-trip thresholds (lead 9.4).
- **Set-up.** The metal mule with the Rev A puck (later the Rev B puck on the mule; never the PC dome). Dummy cell and the S1 heater in the head. The heat-map thermocouple sets (run each case twice, once per set); T_exh and T_cell from the firmware.
- **Steps.**
  0. **Gas pre-survey** (weeks 1 to 2, spec 9.4; no prototype electronics on the lid). Mule dome with a Ø50 tube through the 92 mm hole down to basket level, joined by aluminium flex duct to the Delta blower standing away from the hob; room air enters through the annulus round the tube. Set the blower voltage for 3 / 3.65 / 4 / 6 L/s from a cold calibration on the flow pan. The blower is rated to 70 °C (P01): give it at least 1 m of flex duct, log the air at its inlet, stop if that air passes 70 °C. Log the air at r 61.5 just above the dome (where the inlet will be) and at the head position (37 to 60 mm above the glass), the rim and the dome. Three flame settings at each flow, plus 10 min passive (blower off). Empty pan, IR on its floor, 260 °C at most. **Gas rules of section 1**: CO alarm, ventilation between runs, second person, fire kit.
  1. **Induction, empty 30 cm cast iron**, pan floor at 230 °C: Medium (the set-point in use) for 20 min (this run is A9 when logged with the sear set), then Low 15 min, High 15 min (the highest the fan reaches), then Medium on a 260 °C pan for 15 min.
  2. **Food on induction**: bacon (F3 protocol); two 25 mm strip steaks, 3 min a side (K09 §22).
  3. **Radiant electric**: as step 1, at Medium.
  4. **The gas-stove survey** (spec A3): the gas build (`ALLOW_GAS_SURVEY_MODE = true`) and `gasA3` after every reset, so the fire stop only logs; the 170 °C thermostat in place; the dummy cell; a second person with the fire kit; CO alarm; largest burner, flame inside the pan base; low, medium and high flame, at Medium and at High, 10 min each; one bacon cook. No prototype fan is rated for this (the 7530 to 70 °C): keep each run short and replace the fan if it slows or rattles. Heat off if the exhaust passes 150 °C. A10 can run in the same session. Afterwards set the build switch back to false and upload.
  5. **After-cook soak with the run-on**: at the end of the 260 °C Medium run, heat off, hold the button 1 s: the run-on keeps Low until the exhaust is below 45 °C (10 to 15 min at most). Log 30 min. Watch whether run-on and the hot-lid wake alternate. (The worst case, with the fan unable to run, is S2.)
- **Record.** All channels at 1 Hz; each maximum and when it occurs; T_exh against the p_dome flow; IN1 against the room.
- **Expected** [model D4, with the warm make-up air]: exhaust 80 / 72 / 63 °C at Low / Medium 4.0 / High over a 230 °C pan (Medium band 69 to 75 °C; 74.3 °C at Medium 3.65 L/s); over a 260 °C pan 89 °C at Low (the 85 °C step-up acts) and 80 °C at Medium; on gas about 91 °C at Medium (low confidence, not validated; K11 and K03 quote 117 to 153 °C on a high flame, so the gas run may move the trip level). The coupled fix CFD gives 68.3 °C at Medium (dry gas). The other part temperatures wait for the coupled CFD report.
- **Pass** (spec A3). Exhaust ≤ 75 °C at Medium on electric or induction with a 230 °C pan (R11); ≤ 85 °C continuous on electric or induction with the step-up working; hot-side parts (fan, deck, hub, nut, cap and potting) ≤ 120 °C, and the deck board's parts within their rating (Rev B with the in-head board); rim and trim band ≤ 230 °C. **Gas: record the highest exhaust temperature in normal gas cooking at every flame and speed**: the lead sets the fire-trip level (provisional 150 °C), the rate-trip arming point (provisional 120 °C) and the thermostat (at least 25 K above the gas maximum) from it. Until then: no gas cooking with the fire stop enabled.
- **If it fails.** Exhaust high: confirm the flow (A1) first, then the lead (the Medium set-point and the step-up threshold). A cool exhaust with a hot glass would mean the air-wash is not working: look at A2 and A6 before reading anything into T_exh. Gas too hot for the trips: the lead decides the gas rating.

#### A9. The 20-minute sear log

- **Why.** The lid breathes air warmed by the pan's wall (about 37 °C at Medium in a 25 °C room, simulated), and every temperature in the documents now rests on that (12.1 item 3). This run measures the make-up air, the exhaust and the head together (lead 12.1 item 7).
- **Set-up.** Metal mule with the Rev A puck (30° insert); the 12 in cast-iron pan on induction or electric, preheated to 230 °C; still air; the dummy cell in the head with the **S1 heater on** (0.3 W, 3.6 and RA-47), starting at room temperature. The sear set of thermocouples (IN1, IN2, EX, CI, DC, HS, HA, RM); the pan by IR every 2 minutes; the firmware log.
- **Steps.** Lid on at t = 0 and press once (Medium, the set-point in use). 20 minutes. Then hold 1 s (run-on) and keep logging until the run-on ends. This run is also **S1's 20-minute Medium run** (4.4). Repeat it on Rev B at production height, and on a glass sample (spec 9.4).
- **Record.** Every channel at 1 Hz; the 20-minute values; the room temperature.
- **Expected.** Make-up air about 36.7 °C mean at Medium in a 25 °C room [CFD fix, exterior]; air round the head about 47 °C [CFD fix]; the head settling at about 48 to 49 °C at Medium (est., `docs/electronics.md` B7); the dummy at about 41 to 45 °C after 20 minutes (est., electronics A10). The Rev A head sits 14 mm higher than production (3.6). Exhaust: as in A3.
- **Pass** (spec A9). Exhaust ≤ 75 °C (R11) and ≤ 85 °C throughout; the make-up air near the design basis of about 37 °C in a 25 °C room (report it; it is the basis of every temperature); grip head ≤ 50 °C (R14); dummy cell ≤ 48 °C at 20 minutes (S1).
- **If it fails.** The lead revisits the design basis, the Medium set-point or the step-up threshold.

#### A10. The gas-hob test

- **Why.** Gas hobs are not validated: the same mechanism that warms the make-up air will carry flame gases up the dome to the inlet, more strongly, and that was not simulated (lead 12.1 item 4). Until this test has run and the lead has ruled, every document and listing says **"simulated for induction, ceramic and electric hobs only"**.
- **Safety, before anything else.** T16 passed. Metal mule only, never the PC dome. The gas build uploaded and `gasA3` typed after the reset (every CSV line shows `FIRE_LOG_ONLY`); the 170 °C thermostat in place; the dummy cell and the heater; **the CO alarm (RA-55) on, a window you can open, a second person at the hob with the fire blanket and the extinguisher**; flame inside the pan base. A fixed kitchen gas hob is best. A portable propane stove on a hose to a separate cylinder (RA-54) only where its instructions allow it (many are outdoor-only; outdoors, shield the lid from wind with a three-sided box open at the top, and record the wind); never a cassette butane stove. Afterwards set the build switch back to false and upload.
- **Steps.**
  1. 12 in cast-iron pan, medium flame within the pan base, lid on, Medium: 20 minutes, logging the gas set (IN1, IN2, EX, CI, DC, HS, RM, PAN).
  2. Ventilate 10 minutes with the window open; close it and wait 5 minutes for still air.
  3. The same with the 10 in pan.
  4. Stop at once if the exhaust passes 150 °C, the CO alarm sounds, or the fan slows or rattles.
- **Record.** All channels at 1 Hz; the maxima; the flame setting (photo of the knob and the flame); the room.
- **Pass** (decision record 12.3 item 4; spec A10):
  - air at the **cartridge inlet** (CI) **120 °C or lower**;
  - the **dummy cell inside the S1 limits**: 48 °C or lower after the 20 minutes at Medium, and never above 55 °C;
  - the **fire trip at least 25 K above the highest exhaust temperature measured**: with the provisional 150 °C level, the highest exhaust must be 125 °C or lower, or the lead sets a new level;
  - and in any case: **record the inlet-gap temperature; if it exceeds 60 °C, the result goes to the lead before anything is said about gas.**
- **If it fails.** The listing stays "simulated for induction, ceramic and electric hobs only"; the lead decides.

### 4.4 The battery in the head, and charging

#### S1. Rule S1: the dummy cell and the 0.3 W heater, before any live cell goes in the head

- **Why.** The cell lives in the grip head, which sits in a pocket of warm air: about 47 °C at Medium, 54 °C at Low and 40 °C at High in still air [CFD fix]. Rule S1 (lead 12.1 item 5, restated) must pass in a head before a live cell goes into that head.
- **Where and when.** The Rev A head on the metal mule in week 3 (the first read; this head sits 14 mm higher than production, 3.6). **The Rev B head at production height** on the metal dome in weeks 6 to 7: this is the run that decides whether a live cell may go into that head. Again with the in-head board, when it arrives.
- **Set-up** (`docs/electronics.md` A10). Still air (4.0). Electric or induction; the 12 in cast-iron pan at 230 °C. The dummy cell (RA-12, RB-29) with its thermocouple across the head; the **heater** (RA-47, 82 Ω 2 W) 1 to 2 mm from it, fed **4.95 V** from the bench supply (G0-02; the pod's cell runs the electronics, so the supply is free): 0.30 W, about 60 mA. Measure the voltage at the resistor; a 5 V USB supply (4.75 to 5.25 V) gives 0.28 to 0.34 W, so prefer the bench supply. The heater runs from switch-on for the whole test. Thermocouples DC, HS, HA, IN1, EX, RM, PAN.
- **Steps.**
  1. **20 minutes at Medium**, the dummy at room temperature at the start: this is the A9 run.
  2. **60 minutes at Low, then at Medium, then at High**: three runs, each from room temperature. **Apply the step-up by hand**: when the dummy reads 52 °C, press once to go up one speed (Low to Medium, Medium to High); if it then falls below 48 °C, go back to the run's speed (two presses, passing through the next speed). Note the time of every press. (On Rev A the firmware's own cell step-up watches the pod cell, not the head, so you are the step-up here.)
  3. Only when every run has passed does a live cell go in that head (A11 rule 6). A live-cell test aborts at 55 °C (`CELL_55_ABORT_TEST`).
- **With the in-head board.** Run S1 again in that head with the board itself running from the bench supply and the dummy cell in the cell's place; the board's own heat replaces the resistor (keep the resistor only for parts not yet fitted). Then the live cell.
- **Record.** DC, HS, HA, IN1, EX, RM at 1 Hz; every press with its time; the heater voltage. These logs also set the provisional 52 °C step-up threshold (lead 12.1 item 5).
- **Expected** (est., `docs/electronics.md` A10, from `firmware/host_test/e1_rev3_calcs.py`): 20 minutes at Medium about 41 to 45 °C (2.6 to 7 K under 48 °C); 60 minutes at Low reaches 52 °C after about 22 to 37 minutes, then about 49 to 51 °C at Medium, peak about 52 °C (3 K under 55 °C); 60 minutes at Medium about 49 °C and at High about 42 °C, with no step-up. Without the step-up, Low would end at about 55.6 °C and fail. These are first-order estimates with about 3 K of margin: a pass is expected, not certain (lead 12.1 item 5 (f)).
- **Pass** (spec S1; lead 12.1 item 5). The dummy cell **≤ 48 °C after the 20-minute Medium cook** and **≤ 55 °C in each 60-minute run** with the hand step-up; the grip head ≤ 50 °C (R14).
- **If it fails, or passes with less than 2 K to spare** (plan reading of "marginal"): S5 the same week; then the lead (the threshold, Low use, the head design).

#### S5. Taped seam sectors (only if S1 fails or is marginal)

- **Why.** Gaps in the ring jet should let room air into the warm pocket round the head; the axisymmetric model cannot show this (lead 12.1 item 5).
- **Steps.** Shut three sectors of the seam, 25 to 30° each, 120° apart (aluminium tape RB-26 or the shims of RA-51, 3.6). Read the flow from the dome pressure (A1 step 3; the taped seam lowers the flow at each duty: record it) and repeat the S1 run that failed, with HA and one more thermocouple 10 mm above the drum next to a taped sector. Then a short A7 (Medium, hot, disturbance) with the sectors taped: the inlet must still not capture.
- **Record.** As S1, plus the air round the head, the flow and T_exh.
- **Pass.** S1's limits, and A7's.
- **If it helps.** The lead decides on a design change.

#### E1. Electrical checks, including charging

- **Set-up.** The pod on the bench supply (current limit) in place of the cell, then the cell; the NTC test plugs (RA-48); the USB-C meter (RA-42); an A-to-C and a C-to-C cable; the INA219; the firmware log. Most of these are `docs/electronics.md` A9 stages 4, 7 and 8: run them there and tick them off here.
- **Steps.**
  1. **Highest current.** High at the lowest voltage at which the firmware allows it (just above 3.50 V on the bench supply), 10 minutes: no trip of the protection board (5 A or more), the 5 A fuse intact; record the current (the 7530 draws up to about 3.4 A). Switch on and off ten times at that voltage: the start-up surge must not trip the protection.
  2. **Button and ring** (lead §3): first press Medium; short presses Medium → High → Low → Medium; hold 1 s for off; the cap held down for 60 s turns off once and stays off; a held cap never starts the fan; lower the supply: warning at 3.45 V, High capped below 3.50 V, Low only below 3.30 V, user speeds stop at 3.10 V.
  3. **Charging** (needs the CE wire W20 and `USE_CE_PIN = true`; A9 stage 7):
     - a C-to-C and an A-to-C cable both charge (if only A-to-C works, the board's CC resistors are missing: note it);
     - **waiting to charge**: while charging, swap the cell NTC for the **3.9 kΩ plug** (47.8 °C): charging stops (the board's charge LED goes off and the USB meter's current drops), the log shows `CHG_TEMP_WAIT`, and **one white segment breathes slowly (about 8 s), no red**. Back to 10 kΩ: charging **starts by itself** (`CHG_TEMP_OK`). The same with the **33 kΩ plug** (0.4 °C, too cold). Pull the cable while waiting: `CHG_WAIT_USB_OUT`;
     - **fold-back**: the **5.23 kΩ plug** (40.3 °C): charging carries on but switches on for 30 s and off for 30 s (charge LED and USB meter), `chg_fold` = 1, `CHG_FOLD_ON`, the ring keeps its moving segment, no red. The 5.9 kΩ plug (37.4 °C, inside the 36 to 38 °C band): no change. 10 kΩ: `CHG_FOLD_OFF`, steady charging;
     - **the 8-hour charge limit** (prototype only; lead 12.1 item 5 (e)): the host harness tests it. To see it on hardware without an 8-hour charge, compile a test build with `CHG_ON_LIMIT_MS` set to 10 minutes, label the board "TEST BUILD", and charge a part-charged cell: after 10 minutes of enabled charging the log shows `CHG_TIMEOUT`, charging is held off and one segment blinks red until you unplug; a new cable starts a new count. With the 5.23 kΩ plug the limit comes after about 20 minutes, because only enabled charging counts. Then upload the normal build (8 h) and re-run the harness. A shorter limit only makes the test build more cautious;
     - without the CE wire: one segment blinks red while the cell is outside 5 to 43 °C; unplug;
     - the charger's own window (A9 stage 7 step 4): 3.3 kΩ and 33 kΩ on its TS pads stop charging.
  4. **Hardware layers with the XIAO erased, held in reset or removed** (A9 stage 4): no fan with USB connected; no fan without a cartridge; the fan rail at 0 V in OFF (the true off, lead 9.6); the 170 °C thermostat cuts the fan (T16).
  5. **Exhaust sensor**: open, then short the exhaust NTC while running: the fan goes to High, the running segments blink red and white, a 1 s hold switches it off (lead 9.4).
  6. **Fire latch**: force a fire stop (180 Ω plug), then plug and unplug the cable, remove and refit the puck, and reset the XIAO with the exhaust plug reading above 60 °C: the fan stays off and the ring stays in fire stop until the exhaust is below 60 °C and the cap is pressed.
  7. **Cell step-up** (A9 stage 8 step 9a): Low on 10 kΩ; the 3.16 kΩ plug: after about 10 s two segments, `cell_stepup` = 1, `CELL_STEPUP_ON`; the 4.12 kΩ plug: back after about 10 s (at least 60 s after the step began), `CELL_STEPUP_OFF`.
- **Record.** Pass or fail per step; currents; the log lines.
- **Pass** (spec E1). Every step passes. (The spec's wording "High at a 3.0 V cell" cannot be run: this firmware allows High only above 3.50 V and stops user speeds below 3.10 V. Step 1 tests the highest current the prototype can draw; section 6.)
- **If it fails.** A firmware or board fix; no cooking until it passes.

#### E2. Runtime and charge time

- **Set-up.** A full charge (log it too); the lid on the flow pan, cold, clean cartridge, so the fan sees its real load; INA219; the firmware log.
- **Steps.**
  1. **Typical cook by hand on a timer**: 10 min Medium + 2 min High + 5 min Low (on a cold pan the run-on does not start, so run the Low by hand), repeated to the cut-off. On a tray, with you nearby.
  2. **Continuous Medium** to the cut-off, on a second charge.
  3. **Charge from cool** (25 °C room, cell near room temperature): log the charge current (USB meter), `ce_inhibit` and `chg_fold`, and the time to full.
  4. **Charge after cooking** (Rev B with the in-head board and the live cell in the head, only after S1 has passed in that head): straight after a cook, twist the power puck off the lid, put it on a tile inside the charging bag (RA-41), attended, fire kit at hand, and plug it in (the one controlled exception to "never on a warm lid", section 1). Log the cell temperature at plug-in, the time spent waiting (`CHG_TEMP_WAIT` to `CHG_TEMP_OK`), the time folded back (`chg_fold` = 1) and the total. On Rev A the live cell is in the pod on the counter, so the fold-back will rarely act there.
- **Record.** V_bat, fan power, T_cell; cooks completed; hours; charge times with their waiting and fold-back parts.
- **Expected.** Charge about 3.3 h from cool; about 3.4 to 4.0 h from a 50 °C start in a 25 °C room; up to about 6 h in a 30 °C kitchen (est., `docs/electronics.md` A8, B7). Production fan [model D4]: 9.1 typical cooks per charge with Medium at 4.0 L/s on an 80 % window (8.0 on the spec's 70 % window, 6.4 with an aged cell); 8.9 on the spec window with Medium at 3.6 L/s; continuous 4.51 / 2.68 / 1.14 h at Low / Medium 4.0 / High (3.26 h at 3.6 L/s), all on the 80 % window. On Rev A the 7530 draws far more: continuous Medium about 0.9 to 1.1 h (est., `docs/electronics.md` A12.8). A cell step-up on a long Low cook runs one speed faster and shortens these times.
- **Pass** (spec E2; R16, R17). ≥ 8 cooks new (R16): only the production-type fan can show it (section 6). **≤ 3.5 h from a cool lid in a 25 °C room** (R17); up to about 6 h after cooking or in a warm kitchen is accepted (lead 12.1 item 5 (d)).
- **If it fails.** Runtime low: measure the fan's power against the model's 2.31 W at Medium 3.65 L/s (2.77 W at 4.0 L/s) [model D4] and the boost efficiency. Slow charge from cool: the charger's current setting, the cable.

### 4.5 Safety, mechanics, cleaning and users

#### T16. Over-temperature and fire-trip check on the bench (spec S3 home part, E1, R23)

**At home you test the trips with controlled heat, never with flame.** Run this before the first hot cook on Rev A, and again on Rev B.
- **Set-up.** The puck off the lid, on the bench, on a metal tray, fan at Medium, powered from the current-limited bench supply in place of the cell (no live cell near the hot-air gun). A magnet held at the Hall sensor (test only; remove it after). The glass-bead exhaust NTC pulled out on its leads with a reference thermocouple tied to it. Normal build (`ALLOW_GAS_SURVEY_MODE = false`).
- **Steps.**
  1. **Level trip.** Heat the NTC slowly with a hot-air gun aimed at the bead only; shield the plastic with foil. Keep the rise under about 2 K/s once above 120 °C (watch the CSV), or the rate trip fires first. Stop heating when the fan trips, and at 170 °C at the latest (the bead is rated to 270 °C [WEB P03]). The fan must stop and latch when T_exh passes **150 °C** (provisional).
  2. **Rate trip.** Bring the NTC to between 120 and 150 °C, then heat it fast (more than 5 K/s): the fan stops within 3 s. Then check that a fast rise **below** 120 °C does not trip it.
  3. **Latch.** It stays off until T_exh is below 60 °C and the button is pressed. Trip it again, reset the XIAO while T_exh is still above 60 °C: the fan stays off.
  4. **Sensor fault.** Open, then short, the NTC lead while running below 120 °C: the fan goes to High, the ring blinks red and white, a 1 s hold switches it off. Open it while it reads above 120 °C: fire stop.
  5. **Thermostat.** The 170 °C thermostat (RB-10) alone on an aluminium block on the hot plate, with a thermocouple: note where it opens and where it recloses. Then in circuit, with the XIAO erased: heating it stops the fan.
  6. **Pack cut-off.** The SC72AAA (RA-17) alone on the aluminium block, never attached to a cell: note where it opens (rated 72 °C) and recloses (about 40 °C [WEB P03]). Lead 9.5 needs it open by 77 °C.
  7. **The other hardware layers with the XIAO erased** (R23): USB present, no fan; no cartridge, no fan; the fan rail at 0 V in OFF; cell NTC hot, no charge.
  8. The NTC test plugs of A9 stage 8 repeat steps 1 to 4 electrically (180 Ω reads about 155 °C, 330 Ω about 128 °C, 560 Ω about 108 °C, 1.0 kΩ about 88 °C for the 85 °C step-up); run them as well.
- **Record.** CSV (T_exh, fault, events, rpm); the reference thermocouple; the stop time from video.
- **Pass.** The fan stops within 3 s of either trip and stays latched, also across a reset. No trip on a fast rise below 120 °C. The sensor fault runs High and can be switched off. The thermostat opens at 170 °C within its tolerance. The pack cut-off opens by 77 °C. Every hardware layer works with the XIAO erased.
- **If it fails.** Fix it before any further hot test.

#### S2. Fan-off abuse, without a check-skirt

- **Why.** With the fan unable to run (flat cell, fire stop, cable in, no cartridge) and no check-skirt (lead 9.2), find where the steam and fumes go, how much leaves by the fresh-air inlet, and whether the cell, the head and the cartridge stay within their limits.
- **Set-up.** The metal mule (**never the PC dome**) with the Rev A puck (later the Rev B puck); dummy cell (heater off: the head electronics are idle when the fan cannot run); thermocouples IN1, EX, HS, HA, CAP, DECK, DC, PAN; moisture-indicator paper in the head and on the deck; a dark background and side light. `HOT_LID_WAKE_DEFAULT = false` uploaded, and the pod switched off at SW1, so neither run-on nor the hot-lid wake can start the fan.
- **Steps.**
  1. 2 L of water at a rolling boil; lid on; fan off; 60 min.
  2. Dry abuse: 30 min on an empty pan at 250 °C, fan off.
  3. Steps 1 and 2 on induction first, then on gas (S2 asks for both): gas only after A10, under the gas rules of section 1, with the dummy cell.
  4. **Outflow through the fresh-air inlet**: film the steam leaving the inlet gap and the seam; log IN1 and EX; if you have the anemometer, read the air speed at four points round the inlet.
  5. **Wetted pack**: after step 1, dry the cartridge 24 h in moving air and re-measure its pack Δp on the rig.
  6. A live cell only if the dummy stays at or below 55 °C, with the 55 °C abort, in a fire-safe area. Never on gas.
  7. Optional experiment only: step 1 with a cast check-skirt fitted, logged "skirt in".
- **Record.** Where the steam leaves (video); all temperatures; water on the indicators; pack Δp before and after; any deformation.
- **Pass** (spec S2, R13, R15). Dummy cell ≤ 60 °C (goal) and ≤ 75 °C (must); the cut-off opens by 77 °C (T16); cap, potting and frame ≤ 150 °C with no deformation (potting rated 140 °C or more); deck-board parts ≤ 120 °C unpowered (Rev B with the in-head board); grip ≤ 60 °C and no water at the board; the outflow through the inlet measured and recorded (no pass mark); pack Δp back within 10 % of clean once dry.
- **If it fails.** Steam at the grip or water at the board: deflect the steam, or a guardian that keeps a minimum speed (K11); tell the lead before re-introducing the skirt. Cell hot: the K11 options. The pack does not recover: a drip shield over the clean face under the chimney (lead).

#### S3. Fire: a lab test only

A deliberate oil fire: **never at home, never in any kitchen, never run by you alone.** It runs after week 8 at a test lab (4.9). At home the trips are checked with controlled heat and no flame (T16).

#### S4. Mechanics, the dishwasher and cleaning

**Part A: mechanics** (bench; Rev A parts, then Rev B parts).
1. **Bayonet**: 200 N axial for 60 s, and 3 N·m bending. Mount a spare hub and nut on a 6 mm aluminium or plywood plate with a 92 mm hole (a stand-in for the glass), lock the puck on, clamp the head in padded jaws, and hang about 20.4 kg from the plate over a padded box with a 20 to 30 mm drop, feet clear. For the bending load, clamp the plate flat and hang about 3.1 kg from a bar fixed across the head, 100 mm from the axis. At room temperature, and again with hub and deck heated to about 85 °C. Never hang loads from a glass sample.
2. **Release torque**: a lever on the puck and a luggage scale; at 100 mm, 0.5 to 1.0 N·m reads 0.5 to 1.0 kg.
3. **Unintended unlock**: on the pan, push down and twist the head as a user might.
4. **Hub slip torque on glass** (lead 9.8; R22): one sacrificial glass sample, convex side up on a rubber mat inside the box, held by a padded strap round its edge; lock the puck on and turn it with the lever and the luggage scale at 100 mm. At 3.1 kg (3 N·m) the hub must not turn on the glass and the nut must not back off. Gloves and glasses. Repeat after a hot run.
5. **Lift cycles**: 500 oily cycles by hand or with a simple cam jig, checking the detent every 100. The full 10,000 (R22) come before tooling freeze.
6. **Rest stability**: lid rim-down on the counter; push sideways at the head; record the force or angle at which it tips.
7. **Puck drop**: the puck alone, with the dummy cell, three drops from 0.9 m onto wood.
8. **Lid drop onto the module**: the full lid upside down, three drops from 150 mm onto a wooden counter, landing on the head: the PC dome first; then one sacrificial glass sample, taped, in a box, with glasses and gloves.

**Part B: the dishwasher and cleaning** (alongside, from week 3).
- **Parts**: the basket with its sleeve, the silicone gaskets, the donor rim and the cast 12.5 in ring, a glass sample with frit (when one exists), a trim-band sample if the stamping house sends one. Not the PC dome, the puck, the cartridge, or the printed hub and nut (not production material).
- **Steps.**
  1. Passivate the steel first (3.3 step 3).
  2. Normal cycle, standard detergent, one to three cycles a day; every F3 bacon cook adds one.
  3. Every 10 cycles inspect: rust or tea staining; the bonded joints and the dovetail joint (the prototype's weak point: re-bond and note it, a production basket is welded); the sleeve's fixing and shape; **blocked holes** (hold the basket against a light and count); silicone tack or swelling; the glass hole edge under a loupe; frit colour against a grey-card photo; the trim band on its edge. Every 10 cycles repeat the basket leak check (3.3 step 12): the ledge seal must still seal.
  4. Once: does the Ø332 dome assembly fit your dishwasher's bottom rack, and the basket the top rack (spec Issue 15)?
- **Grease draining to the dish, and clogging of the holes and the mesh**: measured in F3 (steps 8 to 10).

- **Record.** Part A: loads, torques, pass or fail, photos. Part B: cycle count, inspection notes and photos, blocked holes, leak readings.
- **Pass** (spec S4, R21, R22). No release or damage at 200 N and 3 N·m; release torque 0.5 to 1.0 N·m; no unintended unlock; no hub slip below 3 N·m; puck drop: cell enclosed and undented, cap shut; lid drop: no glass fracture, hub and nut intact, bayonet still locked (proposed; the spec has no lid-drop criterion). Dishwasher, interim at 50 cycles within the eight weeks: no rust, no loose joint, sleeve in place, no blocked hole, the basket still seals, no glass chips, the trim band on its rolled edge and not corroded. The full 300 cycles (R21) come later, on production-material parts.
- **If it fails.** Grip and bayonet: lug and hook sections, detent, material. Slip: gasket thickness and hardness, the nut's locking tab. A lid drop that breaks glass is a safety finding: tell the lead at once. Dishwasher: electropolish (RB-17), another silicone grade.

#### U1. Users

- **Rules.** Users handle a warm lid, not a hot one (the knuckle air comes from A9 and S1). Every user signs the confidentiality note. No photos.
- **Who.** 8 to 10 people, at least 3 with small hands; bare oily fingers, then an oven mitt.
- **Tasks.**
  1. Lift the lid off the pan one-handed by the head and its 10 mm neck; set it rim-down on the counter. (Finger clearance under the head is 10.1 to 10.2 mm [CAD V4] against K14's 12 to 14 mm: ask about it.)
  2. Tilt the far edge up 30 to 40 mm as if to flip food, then to 90°.
  3. Slide the lid 50 mm sideways on the pan, and back.
  4. Press the cap, the first time without instructions: on (Medium), step to High, Low, Medium; hold 1 s for off. Read the speed from the ring. Read the amber (filter due), red (fault, low battery) and **"waiting to charge"** (one white segment breathing) states.
  5. Twist the puck off and on. Change the cartridge: turn the basket and cartridge about 20° and pull them down; separate the basket from the cartridge (on the prototype's bayonet: pull down slightly while turning); fit a new cartridge; reset the counter in the 10 s window (hold 5 s).
  6. Hold a hand near the head during Medium: the air there is warm (about 47 °C in still air [CFD fix]). Ask what they think.
  7. Tall food on the 10 in pan (T18 part C).
- **Record.** Success unaided, time, errors, comfort (1 to 5), any touch on the glass or the exhaust, comments; the knuckle air (HA) during the session.
- **Pass** (spec U1). ≥ 8 of 10 succeed unaided; knuckle air ≤ 45 °C (expected warmer in still air, about 47 °C round the head at Medium; spec Issue 38).
- **If it fails.** Ring patterns, guidance; the neck may not grow taller (lead 11 item 1); tell the lead.

### 4.6 Glass, fit, height and mass

#### G1. Glass RFQ answers

Send the RFQ of 3.12 in week 0. **Pass** (spec G1): written confirmation of the Ø92 hole; ΔT ≥ 180 K; sample price ≤ $30; production ≤ $3.5 at 1k. **If it fails**: the second factory; then the Ø300 / Ø100 fallback (lead D2).

#### T17. Glass sample acceptance (spec G1, S4 glass)

- **Why.** Check the factory glass before it goes on a pan.
- **Steps.**
  1. Measure every sample: outside diameter; thickness; hole diameter at three angles (go/no-go gauges at 91.5 and 92.5 mm); dome radius with the R 172 template and the rise (hole edge to glass edge, about 66 mm; 62 to 68 mm is accepted only if T18 holds, lead 8.2); the edge profile; mass to 1 g (about 537 g bare at 3.0 mm and 542 g with frit; about 573 g at 3.2 mm [CAD V4]).
  2. Hole and edge under a loupe: reject chips over 0.5 mm.
  3. The quench pattern between two polarising sheets; compare samples; a faint or uneven pattern round the hole is a warning [recalled method].
  4. Sacrifice one sample per thickness: five thermal shocks from 180 °C (checked oven) into a cold rinse. Lift it out with oven gloves over the cut-resistant gloves, set it convex side up in a plastic tub inside the box (never on metal or stone), pour 1 to 2 L of cold tap water over it from a jug; stand back. Tap water at about 15 °C makes this about ΔT 165 K: a proof test below the RFQ's 180 K. Then tape the convex face, centre-punch near the edge, and count the fragments in a 50 × 50 mm square, and in one at the hole. Glasses, gloves, inside a box.
  5. Fit check: hub, 1.5 to 2 mm gaskets and nut reach the hard stop with no radial contact between glass and plastic (1.25 mm clearance).
  6. Run T18 on every sample that passes.
- **Pass.** Dimensions within the RFQ tolerances; no edge chips; survives five shocks; the fragment count meets the factory's stated standard for that thickness; it fits; T18 holds.
- **If it fails.** The second factory; then the Ø300 / Ø100 fallback (lead D2). 3.2 mm glass is acceptable if it is the factory's stock thickness (12.3 item 7).

#### T18. Food room, pan fit, height and mass (lead 8.1, 10.2 item 1, 12.2 items 7 and 8; spec R18 to R20, R28)

- **Why.** Prove the hard 30 mm of food room on every pan seat, and check the height and the mass, with gauges you can trust more than a ruler.
- **The numbers** [CAD V4]. All four seats on one plane (z −73), 1.93 mm below the glass underside at its edge. Dish underside **30.0 mm** above that plane on every pan; flange underside **37.0 mm at r 50 falling to 36.0 mm at r 74**; glass underside 59.2 mm at r 74 and 43.5 mm at r 100 (the rule asks 38 mm or more between the basket and r 100). Height **133.0 mm** above the rim of every pan, 60 mm above the glass at the hole: 0.40 of the 332 mm lid, accepted (lead 11 item 1). Mass **1,079 g** (target 1,100 g, limit 1,120 g); 1,069 g with the all-silicone rim; about 1,090 g once the deck board and the thicker gaskets are in; about 1,115 g with 3.2 mm glass.
- **Gauges** (print in PETG; check each with calipers).
  - **Pan gauge** (go/no-go), one per pan: lay a straightedge across the pan rim through the centre and measure down to the floor at the centre with the calipers' depth rod: that is d. Print a hollow block (about Ø40) of height d + 29.0 mm; press a 1.0 mm layer of modelling clay flat on top between two 1.0 mm shims, so the clay top is at d + 30.0 mm. Label it.
  - **Flange gauge**, one per pan: the same with height d + 35.0 mm (clay top at d + 36.0 mm), stood under the flange's outer part at r about 70.
  - **Bridge gauge** (go/no-go, for glass samples before the rim goes on): a stiff straight bar about 300 mm long with a printed post at its centre whose clay tip sits **28.07 mm** below the bar's underside. With the dome upside down the bar rests on the glass edge's inner corner (the underside at r 140, z −71.07); the seat plane is 1.93 mm beyond it, so a dish 28.07 mm below the bar is 30.0 mm above the production seat plane [calc from CAD V4]. If the factory edge is arrised, measure where the bar actually rests and correct the post.
  - **r 100 post** (information): a pan gauge of height d + 38.0 mm (clay included), stood 100 mm from the centre of the 10 in pan.
- **Part A: every build and every pan it seals** (Rev A, Rev B on PC, each glass sample).
  1. Stand the pan gauge on the pan floor under the centre of the dish and the flange gauge under the flange; lower the lid gently onto the pan; do not press; lift it straight off.
  2. **GO**: the clay is untouched and the lid sat level and sealed (no rocking when you press lightly at four points on the rim). **NO-GO**: a mark in the clay, or the lid rocked.
  3. On a NO-GO, find the real value: swap in a block of d + 25.0 mm and measure the gap with stacked feeler gauges through the clear dome, or read the clay imprint.
  4. On the 10 in pan: the r 100 post; record whether the glass touches its clay.
  On the prototype domes the donor rim does not sit exactly where the production rim will: Part A on them records the real food room; the pass is on glass (Part B) plus the basket's build check (dish 27.3 mm below the cap top at r 58, 3.3 step 12).
- **Part B: every glass sample, before the rim goes on.** Fit the hub, nut, a cartridge and the basket. Turn the dome over and rest it in a padded pot so the glass edge is level. Lay the bridge gauge across the edge through the centre. **GO**: the bar rests on the glass edge at both ends and the clay is untouched. NO-GO: the dish is less than 30 mm above the production seat plane. A sample with a rise under about 66 mm will usually fail: the seats move up with the glass edge (3.12).
- **Part C: food** (with U1). Tall food on the 10 in pan, for example bone-in chicken thighs standing up or a 76 to 78 mm roast: nothing touches the basket.
- **Part D: height.** On glass, on each pan: the head top above the pan rim (straightedge across the rim, ruler to the head top): about 133 mm; the height above the glass at the hole: about 60 mm; the lid diameter. On a taller-cap puck add the 14 mm and say so.
- **Part E: mass.** Weigh the glass sample with its frit to 1 g. Add the CAD V4 masses of the other groups: rim with trim band 119.2 g, hub, nut and gaskets 63.2 g, basket with sleeve 65.7 g, cartridge 84.3 g, drum 120.7 g, grip head and neck 83.8 g: **536.9 g** together [CAD V4]. The glass may then weigh up to about 563 g for the 1,100 g target and 583 g for the 1,120 g limit; the deck board (3 to 5 g) and the thicker gaskets (2 to 6 g) take up to about 11 g of that [est.]. Printed and prototype-steel parts do not weigh like production parts: weigh them for information only.
- **Record.** GO or NO-GO per pan and build; the measured food room where NO-GO; the glass at r 100; heights; masses; photos of the clay.
- **Pass** (hard requirements). GO on all four seats on glass (Part B with the production-type basket and cartridge); the complete lid within the 1,120 g limit (target 1,100 g) by Part E. Any miss goes to the lead; no part of the centre module may grow in height to pay for anything else (lead 11 item 1).
- **If it fails.** Food room: first the basket's height on the cartridge (a bayonet sitting low takes the dish with it), then the glass rise and the rim's seat height. Mass: the all-silicone rim (1,069 g) or the spec's mass-down levers.

### 4.7 T7. Room-level smoke: PanHalo against an open pan and a plain lid (plan only)

- **Why.** What the room sees, which is what users notice (K03 test 5). Not a spec test; it supports the containment and capture claims.
- **Set-up.** A closed room of 30 to 40 m³: door and windows shut, heating and ventilation off, and only where smoke will not trigger a building alarm. Portable induction hob. The PM sensors (G0-05) at 1.5 m height: one 1 m from the hob, one at the far side. A small fan stirs the room from far away.
- **Arms.** Open pan; plain glass lid (the Walfos, RA-04); PanHalo lid-down at Low, Medium (the set-point in use) and High; PanHalo at Medium with two 5-second lifts (realistic use). 4 to 5 runs per arm, in random order.
- **Source.** 10 g of canola at 250 °C for 3 min in the same pan at the same setting (K03), thermocouple in the oil, never above 250 °C. Heat off at 3 min; PanHalo runs on for 2 min, then the lid comes off; the plain lid lifts at 5 min; log 30 min. Background below 10 µg/m³ before each run.
- **Record.** PM time series; room volume V; the loss rate L fitted to the decay; the emitted mass M = V × [ΔC(T) + L × ∫ΔC dt] per run (K03).
- **Expected** [est.]: with the lid down the room sees about 20 to 35 % of an open pan's smoke (spec 5.2). Optical sensors miss particles below about 0.3 µm, so they flatter the filter (K03, K10).
- **Pass** (proposed). Medium lid-down cuts M by at least 50 % against the open pan and beats the plain lid by more than the run-to-run scatter.
- **If it fails.** Look first at A2 (leaks) and F1 (filter); if both pass, the smoke escapes at lid-off: the run-on length and lifting.

### 4.8 Tests by stage and gate

How to read this table: one row per test, the spec requirements it checks, the build it runs on, the weeks, and the gate that uses it.

| Test | Checks (spec) | Build | Weeks | Gate |
|---|---|---|---|---|
| F0 | F0 | Rig | 1-2 | G0 |
| F1 | F1, R7; path budget (R2) | Rig | 1-2 | G0 (media, lead D3) |
| F2 | F2, R8 | Rig; Rev B panel; lab probe | 2; 6-7 | GA (first read), GB |
| F3 | F3, R9 | Rev A, then Rev B | 3-8 | GB |
| A1 | A1, R2, R3 | Rig, Rev A, Rev B | 2-6 | GA, GB |
| A2 | A2, R3, R4, R28, R29 | Rev A on PC; Rev B on PC; glass | 3; 6; 7-8 | GA, GB |
| A6 | A6, R29 | Rev A on PC; Rev B on PC; glass | 3; 6; 7-8 | GA, GB |
| A11 | A11 (experiment) | Rev A on PC | 3 | GA (information) |
| A12 | A12 | Rev A on PC | 3 (if A6 fails) | GA |
| A7 | A7, R30 | Rev A on PC; Rev B at production height | 3; 6 | GA, GB |
| A8 | A8, R30 | Rev A on PC | 3 | GA |
| A4 | A4 | Rev A on PC; glass | 3; 7-8 | GB |
| A5 | A5, R5, R6 | Rev A; Rev B fan on the rig; Rev B | 3-6 | GA (first value), GB |
| A3 | A3, R11, R12, R32 | Gas pre-survey; Rev A on the mule | 1-2; 3-4 | GA (gas data) |
| A9 | A9, R11, R13, R14 | Rev A mule; Rev B; glass | 3; 6-7; 7-8 | GA, GB |
| A10 | A10, R32 | Rev A on the mule | 4 | GA (gas stays unlisted until the lead rules) |
| S1 | S1, R13, R14, R31 | Rev A head; Rev B head; in-head board | 3; 6-7 | GA (first read); GB and before any live cell in a head |
| S5 | S5 | As S1 | When needed | — |
| E1 | E1, R17, R23, R27 | Bench, Rev A | 2-3 | Before any hot cook (with T16) |
| E2 | E2, R16, R17 | Rev A; Rev B | 4; 7 | GB |
| T16 | S3 (home part), E1, R23 | Bench | 2, before the first hot cook; Rev B | Before any hot work |
| S2 | S2, R13, R15 | Rev A or Rev B puck on the mule | 4; 7 | GB |
| S3 | S3 | Lab | After 8 | Tooling freeze |
| S4 | S4, R21, R22 | Bench; dishwasher; glass | 3-8 | GB (interim) |
| U1 | U1, R27 | Rev B | 7 | GB |
| G1 | G1 | Factories | 0-2 | G1 |
| T17 | G1, S4 (glass) | Glass samples | 4-7 | G1, GB |
| T18 | R18, R19, R20, R28 | Every build; glass | 3-8 | GB |
| T7 | Supports the R4 and R7 claims | Rev B | 6-7 | GB |

### 4.9 What needs a lab, and what to ask for

In D3 this was section 4.20; spec 9.3 S3 and `docs/electronics.md` A11 still point there. How to read this table: the test, why it cannot run at home, and what the lab needs.

| Test | Why not at home | What the lab needs |
|---|---|---|
| Flare / fire test (S3; K11 test 15) | It is a deliberate oil fire | A fire-rated bay or outdoor fire-training area; a trained operator; class K and CO₂ extinguishers; a metal cover. A small measured quantity of oil ignited in the pan under the metal dome (never the PC dome), fan on High; a thermocouple at the perforated cone; the exhaust NTC logged; video. Pass: fan stops ≤ 3 s after flame reaches the basket; no flame past the mesh; flame out ≤ 60 s with the lid on. Ask a university fire-protection lab, or the safety lab at a preliminary design review (K11 §10). Ask too whether the cartridge frame must be flame-retardant or metal (lead 9.8) |
| Oil-loaded cartridge self-heating (K09 §14.1) | Oily-rag ignition risk in a home oven | Load a cartridge with 10 to 20 g of used oil, hold it at 140 °C for hours with a thermocouple in the core, watch for the core rising above the oven temperature |
| Carbon single pass on toluene (F2, R8) | Toxic solvent; needs a fume hood and a PID | A university lab with a PID |
| Particle number; PM1 below 0.3 µm | Cheap optical sensors cannot see it | A condensation particle counter or SMPS (university lab) |
| Declared noise (sound power) | Needs a qualified room | ISO 3744 / IEC 60704 lab ($1,500 to 4,000, K11 [recalled]) |
| 10,000 lift cycles; 300 dishwasher cycles | Time | A jig or a lab, on production-material parts |
| Live-cell fan-off abuse beyond the dummy | Cell hazard | A battery lab, as part of the IEC 62133-2 and product-safety work |

---

## 5. Schedule, gates and spend

### 5.1 Calendar

Week 0 starts Monday 23 November 2026. Weeks 4 and 5 are the holidays: parcels slow down and the makerspace may close. If you travel, slide weeks 4 and 5 by two weeks; only the supplier lead times are tied to dates. How to read this table: one row per week; tests in bold are the ones the gates wait for.

| Week | Dates | Build | Test | Suppliers and admin | Decision |
|---|---|---|---|---|---|
| 0 | 23-29 Nov | CAD: basket flats and jigs, rig, cartridge frame and cap, Rev A drum with seam inserts, the 7-blade wheel and hub. **First firmware compile** (3.8) | — | All RFQs (section 0); order the Gate 0 and Rev A lists with the basket DXFs (RA-53); RB-01, RB-13, RB-14, RB-15, RB-20, RB-26, RB-28; safety kit; makerspace; attorney | — |
| 1 | 30 Nov-6 Dec | Rig; flow pan; electronics pod (electronics A9 stages 1 to 5); first donor cartridge; first pleated strip; measure and cut the PC dome, drill and tape its hole ring; cut the mule; order the wheels (RB-19) | F0; A3 step 0 (gas pre-survey, no electronics on the lid) | Chase the glass answers | — |
| 2 | 7-13 Dec | Five cartridges (C5 with the 1.5 mm cap); form and bond the baskets (set 1 for the lid, set 2 for the rig); print the drum, inserts, head; Rev A assembly; outrunner on its bench mount | **F1** (sheets; cartridges in their basket with split taps; cone with and without the sleeve); A1 cold; A2 part 1 cold; **T16**; **E1**; electronics A9 stages 6 to 8 | Glass written answers; order samples | **G0** (end of week) |
| 3 | 14-20 Dec | Rev A on the PC dome (air) and on the mule (heat); wheels arrive: balance and proof spin | **On the PC dome: A2 (cold run, timed hot run), A6, A11, A12 if A6 fails, A7, A8, A4.** **On the mule: A1 hot, A9 (= S1's 20-minute run), S1's 60-minute runs, S5 if needed**, A3 steps 1 to 3 and 5; A5 on the 7530 (first Medium value); A1 and A5 for the printed wheel on the rig; F3 starts (one cook a day); S4 part A bayonet | Filter and fan quotes in. **Air-test videos and times to the lead the same day** | — |
| 4 | 21-27 Dec | Order the Rev B prints after the GA rulings (head and neck can go earlier); taller cap bands as the fallback; decide what the in-head board drives and order RB-04, RB-27 | **A3 gas run and A10** on the mule (gas rules); F3; S4 part B; S2 on Rev A; E2 on Rev A | — | **GA** (start of week) |
| 5 | 28 Dec-3 Jan | Rev B assembly, tethered; cast the 12.5 in ring; basket second iteration (RB-30) | F3; S4; T16 on Rev B | Glass samples may arrive | — |
| 6 | 4-10 Jan | Rev B on the PC dome | A1, **A2** (all four pans), **A6**, **A7 at production height**, A5 with the set-point step; **A9 and S1 in the Rev B head**; T7; T17 and T18 as samples land | Pilot glass quotes before the New Year closures | The lead sets the fire thresholds from the gas data |
| 7 | 11-17 Jan | Rev B moved onto a glass sample | **A2, A6, A4 and A9 on glass** (spec 9.4); S2 with the Rev B puck on the mule; **T18 on glass**; S4 slip torque; F2 panel; **U1**; E2 with the Rev B fan | Book the lab tests (4.9) | — |
| 8 | 18-24 Jan | Fixes | F3 ends (25 cooks), F1 efficiency on the loaded cartridge, A5 at filter due; S4 interim (50 cycles); data review | Provisional filed before any public demo | **GB**: freeze for tooling quotes (5.3) |

### 5.2 What runs in parallel

- **Filter track** (rig, media, cartridges, loading) beside the **mule track** from week 1. One person can do both: potting and RTV cures take 24 to 48 h at a time.
- **Rev B fan track** (wheel drawing, prints, balance, proof spin, rig curve) in weeks 0 to 3, so GA can choose the wheel or the taller cap.
- **Electronics and firmware** in the evenings of weeks 0 to 2: the first compile, then electronics A9.
- **Suppliers** (glass, stamping house, filter maker, fan maker, deck-board parts) in the background from week 0. They decide when Rev B moves to glass.
- **Long, low-effort tests** every day from week 3: one bacon cook (F3), which is also one dishwasher cycle (S4).
- **People tests** (T7 room, F2 panel, U1 users) in weeks 6 and 7, when people are back.
- **The coupled CFD report**, still being written, replaces the values marked as pending (see Tags) when it lands; the 1-D model has landed. The tests do not wait for them; the Medium set-point (a lead ruling) and the freeze do.
- **The GA rulings** gate the Rev B prints of the cap, basket and drum (the puck's). If they slip past week 4, Rev B slips week for week; the head, neck and halo do not wait.

### 5.3 Gates and what must be true

How to read this table: one row per gate, what is decided there, and on what evidence.

| Gate | When | What you decide | On what evidence |
|---|---|---|---|
| **G0** | End of week 2 | The media grade (lead D3); the cartridge recipe (donor disc or pleated strip; potting); the cone, pack and carbon pressures against the model (pack ≤ 41 Pa, path ≤ 71 Pa at 4.0 L/s cold, spec F1); the plug grade and length (lead D4, preliminary) | F0, F1 |
| **G1** | Week 2 (answers); weeks 4 to 7 (samples) | Ø280 / Ø92 or Ø300 / Ø100 (lead D2); which form (rise); 3.0 or 3.2 mm | Written factory answers; T17; T18 part B |
| **GA** | Start of week 4 | With the lead: the basket and cap for Rev B (CAD V4 baseline, the 1.5 mm cap, or the lead's ruling); the seam angle; the first Medium value; the Rev B fan route (lead 9.7); what the in-head board drives; the gas data for the fire thresholds (lead 9.4); go Rev B | A2, A6, A11, A12, A7, A8 on the PC dome; A1, A3, A5, A9, S1, A10 on Rev A; the Rev B wheel on the rig; F1, F2 |
| **GB** | Week 8 | Is this the prototype you are happy with? Freeze for tooling quotes | The list below (spec 9.4) |

**"Happy with" at GB means**, on Rev B with a tempered-glass sample:
- **A2 and A6 pass on the real lid** (glass, 12 in pan): 90 % clear within 8 s on a hot pan at Medium; fume at the glass 0.1 or less of the level entering the cone, the air-wash attached to r 115 or beyond (lead 12.2 item 5, 12.3 items 1 and 2);
- **A7 and A8 show no captured pattern** with the 30° seam, on Rev A and at production height on Rev B, and the inlet gap stays within 20 K of the room at Medium;
- **S1 has passed in the Rev B head** (and, before a live cell goes in, with the in-head board);
- **the coupled CFD report has landed (the 1-D model already has) and the lead has set the Medium set-point**, with A5 measured at 45 dBA or less on the production-type wheel, or a written plan if no quiet enough drive was available;
- **the cartridge losses are confirmed on the rig** (F1 split taps against the D4 model);
- containment on all four pan sizes (A2 part 1);
- temperatures pass on electric and induction (A3, A9); the gas maximum is known and the lead has set the fire thresholds; **gas stays unlisted until A10 has run and the lead has ruled**;
- single pass ≥ 65 % PM2.5 (F1);
- the fan-off steam path passes without a skirt (S2); every hardware safety layer works with the microcontroller erased (T16, E1);
- 8 of 10 users succeed (U1); no glass failure in S4 or T17; no hub slip below 3 N·m;
- the cartridge-life trend projects ≥ 25 cooks, and grease drains to the flange and dish, not into the cone holes (F3);
- a written glass confirmation from a factory (G1);
- **T18 holds on glass**: 30 mm of food room on all four seats and the mass within the 1,120 g limit (target 1,100 g); or the lead has signed off each miss.

Anything not met is listed with its fix and an owner. The lab items (4.9) are booked.

### 5.4 Spend

The spend is the three shopping lists of `docs/BOM_and_cost.md` section 3 (`docs/bom_prototype.csv`), the cost authority (decision record 12.3 item 13). How to read this table: the required total of each list, how it splits (from BOM 3.4), and what it buys. Estimates, not quotes; very few prices are quoted, and the import duty (30 % plus $20 per China parcel) is unverified.

| Stage | Total (required items) | Parts / reusable instruments, tools and safety / import duty | What it buys |
|---|---|---|---|
| Gate 0 | **$660.39** | $348 / $280 / $32 | The rig, the Delta bench blower, instruments, media and honeycomb samples, donor mini-pleat panels, potting silicone, extinguisher and fire blanket |
| Rev A | **$1,269.17** | $734 / $535 / $0 | Basting cover, hole saws, two 7530s, the electronics with the 24-pixel ring and fan-supply switch, cells and protection boards, print materials, two sets of basket blanks, mesh, gasket materials, two temperature loggers, thermocouples, the dome-pressure sensor, UMIK-1, fog machine, seam inserts, the 1.5 mm cap, S1 heater, NTC test plugs, gas hob, CO alarm, charging bag |
| Rev B | **$3,238.92** | $2,433 / $55 / $750 | The PC dome (ordered in week 0), MJF prints, head and deck boards, the Rev B fan route, two glass-sample lots ($840), OEM cartridges ($400), the basket's second iteration, hole-ring tools, thermocouples, dummy cells, the 12.5 in ring mould |
| **All three** | **$5,168.48** | $3,516 / $870 / $782 | |

**Optional rows this plan uses** (outside the $5,168.48): the tachometer RB-25 ($20; needed for the ESC), the hardened nozzle RA-27 ($25, unless the makerspace printer has one), the Nidec bench motor RB-23 ($32, the quiet drive for A5), the anemometer RA-45 ($120, optional: borrow one or use the bag method). The lists' optional rows total $597.

**Outside the lists** [unverified estimates]: safety glasses, cut-resistant gloves and P2/N95 masks; a 532 nm line laser of 5 mW or less with goggles (A2, A6); a small diaphragm sampling pump (A6; or the free p_plen method); a guard box for wheel spins; a class 2 sound meter (borrow); optionally a Raspberry Pi Pico for the rig logger and an SGP41 pair; citric acid, modelling clay, MDF, plywood, a tote, a small fan, a hot plate: about $200 to 400. Pans and a portable induction hob if you do not own them: about $100 to 250. Test consumables (food, oil, incense, fog fluid, IPA, detergent, spare thermocouples, thank-you gifts for panelists): about $200 to 400 [est.].

**Eight weeks in all**: about $5,750 to 6,400; about $6,900 to 7,700 with 20 % contingency [calc]. After week 8, not included: the lab flare test; sound power ($1,500 to 4,000); a safety-lab preliminary design review ($1,500 to 4,000); a chamber performance test ($3,000 to 10,000) (K11 [recalled]). Borrowing instruments from the makerspace or a lab is the biggest saving you control.

### 5.5 Top risks

How to read this table: the risk, what it would do, the early test that retires it, and when.

| # | Risk | Effect | Early test that retires it | When |
|---|---|---|---|---|
| 1 | **The air-wash does not behave on a real lid as in the simulation**: the jet is transitional (a Reynolds number of about 500) inside a turbulence model, the model is round and steady, and the fresh-air loop does not enter the hot layer over the food (flushing about 1.70 L/s on the finer mesh, little to spare on the 60 °C dew-point target) | Slow fog clearance (a steamy dome on a wet sear), fume on the glass | A2 and A6 on the PC dome, with A12 and A11 the same day; then on glass | Week 3; weeks 6 to 8 |
| 2 | **The captured pattern outside** in a real kitchen (3-D struts, draughts, a hand passing) | Warm, smoky air back into the inlet; hotter lid and head | A7 and A8 (Rev A), A7 at production height (Rev B) | Weeks 3, 6 |
| 3 | **The head runs too warm**: S1 passes at Low only with the step-up and about 3 K to spare; the Rev A head sits 14 mm higher than production | No live cell in the head; head or electronics redesign | S1 on Rev A, then in the Rev B head; S5 | Weeks 3, 6 to 7 |
| 4 | **The exhaust passes 75 °C** with the warm make-up air (the model gives 71.9 °C at Medium 4.0 L/s, band 68.7 to 74.8, and 74.3 °C at 3.65 L/s; the limit is reached at 3.56 L/s [model D4]) | R11 missed; the Medium set-point moves up and noise with it (the exhaust limit wins, lead 11 item 5) | A9 and A3 on Rev A | Week 3 |
| 5 | **Medium louder than 45 dBA** even at 3.6 L/s (the model's central estimate misses everywhere in the range: 45.4 dBA at 3.6 L/s, 46.9 at 4.0 L/s, about ±4 dB [model D4]) | Misses the lead's target | A5 with the printed wheel (Nidec drive if needed); the fan maker's sample | Weeks 3 to 6 |
| 6 | **Gas**: flame gases climb the dome to the inlet more strongly than the pan-wall plume | No gas listing; fire thresholds move | A3 gas run and A10 | Weeks 1 to 4 |
| 7 | **No factory confirms Ø92 in Ø280 × 3.0 mm**, or only a lower-rise stock form | The Ø300 / Ø100 fallback or a new form; a lower rise costs food room about mm for mm | G1 answers; T17; T18 part B | Weeks 0 to 2; 4 to 7 |
| 8 | **The prototype basket is not representative**: 0.5 mm webs refused by the laser cutter, a coarser mesh, bonded joints | Cone losses read high; joints fail in the dishwasher | F1 with the sleeve in and out; the open-area count; S4 part B with the leak check | Weeks 2 to 8 |
| 9 | **The firmware has never run on its board** | A late surprise in a protection | The first compile in week 0, the harness after every change, A9 stage 8 and T16 | Weeks 0 to 2 |
| 10 | **Module and dome separate**: the printed bayonet creeps hot, or the hub slips on the glass below 3 N·m | Glass dropping over a hot pan: the worst failure in this product (K14) | S4 part A: 200 N at 85 °C; unintended unlock; slip torque on glass | Week 3; week 7 |

**Watch list** (managed, not in the top ten): cartridge life under 25 cooks or uneven loading (F3; the simulated pack feed is 0.71 to 1.42 times the mean); grease bridging into the cone holes (F3); the PC dome's shape and volume differing from the glass (3.4 C); a printed wheel failing at speed (guard box, proof spin) or the outrunner not fitting the production drum (taller cap); containment on the 12.5 in cast ring (A2); no donor panel with 10 mm pleats, or only charged media (route B); bypass in hand-built cartridges (leak check on every one); the 7530 above its 70 °C rating (consumable); the 125 °C deck-board parts (production only, not confirmed); the guard-to-carbon gap of 1.25 mm against 3 mm (tracked); holiday shipping and makerspace hours; building fire alarms; disclosure before the provisional is filed.

---

## 6. Issues found in the specification and its sister documents

Listed here, not fixed there. Where the decision record applies, this plan follows it. The specification's second half was being edited while this plan was written; items it had already settled (the fog-test numbers in A2, the backstop in A7, the gas pass numbers in A10, the D4 prototype budget in 4.4, the old "build plan T5" reference) are not repeated.

1. **12.3 item 2, the repeats.** "Between 8 and 9 s, repeat three times and use the average" does not say what that average is judged against, and spec A2 already asks for three repeats. Plan reading: the average of the three runs is the result; if it is between 8 and 9 s, three more runs and their average; an average still between 8 and 9 s is marginal and goes to the lead.
2. **12.3 item 2 and the dome size** (spec Issue 47). The 8 s and 9 s are set for the 4.9 L dome of the 12 in pan under the glass; the spec records the time only on the other pans. The PC dome is not the glass shape and its height is not published (P04), so its volume is probably larger even on the 12 in pan. Plan reading: 8 s passes on any dome; on a dome more than 10 % larger, a time up to 9 s × V / 4.9 counts as indicative and is confirmed on glass; the binding run is on glass.
3. **12.3 item 3, the "jump"; 12.1 item 5, "marginal".** Plan readings: a rise of the inlet-gap temperature of 3 K or more that lasts 2 minutes after the disturbance is a fail (about 10 % of the exhaust returning); an S1 run that passes with less than 2 K to spare is marginal and triggers S5.
4. **Spec 9.4 repeats A2 and A6 on Rev B but not A7, A9 and S1.** The Rev A drum must be about 14 mm taller to take the 7530, so its head sits higher and the wall above its seam is taller than production. This plan repeats A7, A9 and S1 on Rev B at production height; the spec's schedule should say so.
5. **Spec E1 "High at a 3.0 V cell"** cannot be run on firmware 0.4 (High is allowed only above 3.50 V; user speeds stop below 3.10 V). E1 step 1 tests the highest current the prototype can draw.
6. **References to "build plan 4.20".** Spec 9.3 S3 and `docs/electronics.md` A11 rule 18 point to `docs/build_and_test_plan.md` 4.20 for the lab tests; in D4 that is section 4.9.
7. **The prototype domes are not the glass.** The PC dome's slope, curvature and volume differ from R 172 glass, and the basting cover even more. Air and glass-temperature results on them are indicative; the binding repeats are on glass samples. If the PC dome's shape is far from R 172, a vacuum-formed clear dome on a printed R 172 buck (P04 row 12) is the alternative; it is not in the lists.
8. **Burr direction.** `cad/PARAMS_v4.md` supplier notes and spec 0.4 say "burrs to the outside of the grease path"; decision record 12.3 item 12 says "no burr on the food side", which is the outside. This plan deburrs both faces. The spec, the PARAMS notes and the BOM's RFQ text should say the same thing.
9. **BOM RA-53 note.** "The 0.76 mm cone has holes twice as long as they are wide, so its pressure drop is higher than production": a 1.5 mm hole in 0.76 mm sheet is about half as long as it is wide (twice as long as in 0.35 mm sheet). The handbook estimate (3.3) puts the prototype holes within about ±1 Pa of production at Medium; the listed mesh (RA-31: 0.25 mm wire, about 36 % open against 51 %) is the larger difference, roughly 8 Pa more at 4 L/s cold (est.). RA-53's flat list also gives the ledge ring at its production size (r 72.6 to 73.65, too thin to cut and fix by hand in 0.76 mm); this plan cuts it r 71.0 to 73.55 with tabs, and the dish Ø84. No price change. A 0.18 mm-wire 40-mesh cloth, if one can be sourced, would make the prototype sleeve match production.
10. **BOM RA-52** says the 1.5 mm cap is "the 2.0 mm cap with the 12 ribs 0.5 mm lower". That alone leaves the gap at 2.0 mm (the nut's posts hold the cap's height): the lip crest must also rise 0.5 mm (CAD `nozzle_gap = 1.5`).
11. **BOM G0-22 and spec 0.4 item 4** ask for donor panels with "pleats 10 to 12 mm". A 12 mm pack does not fit D4: the clean plenum at the cap's outer edge is about 2.6 mm and the dirty plenum over the flange about 4 mm. Donor panels need 10 mm pleats (9.5 to 10.5).
12. **`bom_prototype.csv` RB-14 note**: "3.2 mm glass with the trim band is 1,134 g (spec 4.2), over the 1,100 g limit" is stale: about 1,115 g, inside the 1,120 g limit and over the 1,100 g target (12.3 item 7).
13. **Items the tests need that are not in the lists**: a 532 nm line laser with goggles (A2, A6), a small sampling pump for A6, a guard box for wheel spins, safety glasses, cut-resistant gloves and masks. Suggest rows for them (about $60 to 120 [unverified]).
14. **The production basket's hook and seals are not fully drawn.** CAD V4 has the basket hooking onto the cap skirt with a 0.45 mm radial gap closed by the G5 bead, and the frame sealing on the ledge; how the basket is held up and turned is not drawn. The prototype uses a J-slot bayonet with lugs on the frame and a seal formed in place on the ledge, and leaves G5 out. The CAD and spec 7.3 / 7.4 should draw the production hook and say which seal is primary (spec author A proposed the seal ID G10 for the frame-to-ledge seal).
15. **Spec F3 cites a "K03 bacon + steak protocol" that does not exist.** This plan defines one (F3).
16. **F1's PM1 ≥ 55 % cannot be verified with the specified sensors.** PMS5003 and SPS30 do not detect below about 0.3 µm (K03, K10). It needs an optical counter with real sub-micron channels, or a lab.
17. **F2's ethanol option cannot verify R8.** Ethanol is weakly adsorbed; toluene needs a fume hood and a PID: a lab test.
18. **S4's glass thermal shock and G1's ΔT disagree.** S4 shocks the glass "from 180 °C into a cold rinse", about ΔT 165 K with tap water; G1 asks the factory for ΔT ≥ 180 K. T17 treats S4 as a proof test.
19. **The fragmentation count for 3.0 mm glass is not specified** (spec 7.1, G1). The RFQ asks each factory to state its standard.
20. **E2 cannot be verified on any prototype fan.** The 7530 on a 12 V boost draws far more than the design fan, and the hobby outrunner's efficiency is unknown: "≥ 8 cooks" needs the production-type fan (the model gives 7.95 on the spec window at 4.0 L/s, just under). E2 measures the electronics' losses and the fan power at each duty instead.
21. **Setting Medium from the 7530.** The 7530 is a forward-curved blower, louder than the target wheel, and the ESC on the printed wheel whines (P01, K04): both readings are upper bounds. Only the printed wheel on a quiet drive, or the fan maker's sample, can settle 45 dBA, and the model's central estimate already misses it in the whole allowed range.
22. **The Rev B outrunner** (RB-20) is larger than the production motor and its fit in the production drum is unchecked (3.10 step 2); it has no tach in the firmware profile. The in-head board must drive whichever Rev B fan is chosen (`docs/electronics.md` Issue 24).
23. **Cartridge life.** K06's holding capacity per square metre times the media area, divided by the grease per cook, gives a lower range than the spec's area-scaled cook counts; the D4 model gives no life; F3 measures it.
24. **S2 asks for the outflow through the fresh-air inlet but gives no method.** S2 uses video, thermocouples and, if available, the anemometer.
25. **E2's warm-start charge and `docs/electronics.md` A11 rule 4** ("never on a warm lid"). Spec E2 asks for a charge from a warm start. This plan runs it once, with the in-head board after S1, the power puck taken off the lid onto a tile in the charging bag, attended, and treats it as the one controlled exception.
26. **Sister documents.** `docs/materials_cleaning_assembly.md` 4.5 carries the glass RFQ's tolerances: merge it with 3.12 into one RFQ. The firmware log has no fan-power, pressure or thermocouple columns; they are logged on separate instruments.

---

## Appendix A. Changes from D3 to D4

**Basis.** Decision record sections 10 to 12 (12.3 newest), CAD V4 as built, the airflow fix study, `docs/electronics.md` revision 3 and firmware 0.4, spec D4 sections 0 to 4.2 and 9, the D4 shopping lists. The D3 "section 10 came after this revision" notices and the [§10] tags are gone: this plan carries sections 10 to 12.

**Structure.** A one-screen opening; tests are now named by the specification's IDs. How to read this table: the D3 test number and where its content now is.

| D3 | D4 |
|---|---|
| T1 | F0 |
| T2, T3 (cartridge box), T6 (new) | F1 |
| T3 (lid and fans) | A1 |
| T4 | A2 part 1 |
| T5 | A2 (parts 2 and 3), A6, A7, A11, A4 |
| T6 (after loading), T12 | F3 |
| T7 | T7 (plan only) |
| T8 | F2 |
| T9 | A5 |
| T10 | A3, A9, A10, S1 |
| T11 | E1, E2 |
| T13, T14 part B | S4 |
| T14 part A | U1 |
| T15 | S2 |
| T16, T17, T18 | Unchanged numbers |
| — (new) | A8, A12, S5 |

**Build.**
- **Basket**: the D3 flat-tray basket is replaced by the stepped basket, built from 0.76 mm flats with given flat patterns (the cone as a ring sector R 52.88 to 64.29 mm, 289.06° with its lap), a five-row hole table (701 open holes, 98 % of production), bonded joints, a J-slot bayonet and a ledge seal formed in place; what the thicker sheet and the coarser mesh do to the measured pressure; the height build check (dish 27.3 mm below the cap top at r 58). No control build of the D3 basket (12.3 item 15).
- **Cartridges**: Ø138 field in a Ø146 frame, the cap with the nozzle lip and 12 ribs from CAD V4, 10 mm pleats only, bayonet lugs on the frame, five cartridges including C5 on the 1.5 mm cap (lip up 0.5 mm, ribs 0.5 mm shorter).
- **Domes**: measure the PC dome first; check ribs, posts and gap and print dome-matched caps if needed; the hole ring at r 118 taped shut; ports for the fog tube and the A6 sampling tubes; the PC safety thermocouples moved to the inside at r 85, 110 and 130 (inside r 66 the nut covers the glass).
- **Rev A drum**: built round the 7530 with the seam at its production height, 15° and 30° inserts, an equaliser ring, a cap band about 14 mm taller.
- **Electronics**: a step-by-step pointer to `docs/electronics.md` Part A instead of copied steps; the head carries the dummy cell, the 0.3 W heater and the head thermocouples; the in-head board follows the head / deck split.
- **Firmware**: version 0.4; the first compile as a step-by-step section with what to do if it fails or the board misbehaves.
- **Rev B**: the CAD V4 file map; production-height drum; temperatures from the fix study and the 1-D model.
- **Glass RFQ**: no other holes; frit 20 mm at the hole; one seat plane; 5 mm trim band; 3.2 mm acceptable if stock.

**Tests.** A2 with the fog-test numbers of 12.3 item 2 (cold run without a pass number) and the humidity criterion of 12.3 item 1 (the 2 L/s and 1.15 s per litre are gone); A6, A7 (12.3 item 3 with its backstop), A8, A9, A10 (12.3 item 4), A11, A12, S5 new; S1 restated (0.3 W heater, 48 / 55 °C, step-up by hand at 52 °C); E1 with waiting to charge, the fold-back and the 8 h limit; E2 with the warm-start charge; F1 with split taps across cone, pack and carbon and the mesh in and out; F3 with the grease path to the flange and dish, the loading pattern and clogging; S4 with the basket leak check after dishwashing; T18 with one seat plane, 30 / 36 to 37 mm, 133 mm, 1,079 g and the 28.07 mm bridge gauge. A fallback ladder in 4.0.

**Numbers.** The expected values of A1, A3, A5, E2 and F1 come from the 1-D model re-run that landed during this revision ([model D4]); the F1 pass numbers are spec F1's (pack ≤ 41 Pa, path ≤ 71 Pa at 4.0 L/s cold). The D3 cold per-element table, the D3 noise, runtime and exhaust estimates and the 2 L/s flushing criterion are gone.

**Items of `docs/_d4_notes_electronics.md` applied**: 18 (cell step-up and waiting to charge in the rules), 19 (firmware 0.4), 20 (the D3 sentence on the missing third NTC channel is gone; the head air is a thermocouple), 21 (load 0.4; `USE_CE_PIN = true` with W20), 22 (0.4 thresholds and the 3.16 / 4.12 kΩ plugs), 23 (S1 as restated; the in-head board's head / deck split and 2.6 A flex), 24 (the 0.4 CSV header with `cell_stepup` and `chg_fold`), 25 (0.4 hooks; neither step-up acts in TEST), 26 and 27 (S1 procedure and pass), 27a (the S1 heater in the parts and the head), 28 (charging plugs 3.9 kΩ, 33 kΩ, 5.23 kΩ, 5.9 kΩ), 28a (expect about 3.3 h from cool; record waiting and fold-back), 29 (compile 0.4 in week 0), and from its B-list the steps for lead 12.1 items 4 and 7 (A7, A8, A9, A10).

**Spend.** The lists' total rose from $4,623 to $5,168.48: the basket blanks, the S1 heater, the NTC plugs, the second logger, the fog machine, the seam inserts, the 1.5 mm cap, a gas hob and a CO alarm, the hole-ring tools, deck boards and flexes, thermocouples and dummy cells; the D3 basket rows (RA-30, RB-12) are gone.

---

## Revision notes

**23 November 2026, revision D4** (decision record sections 10 to 12; CAD V4; spec D4; electronics revision 3 and firmware 0.4; D4 shopping lists). Rewritten as Appendix A describes. The 1-D model re-run (`analysis/model/results/v2_fix.md`) landed during this revision and its values are used, tagged [model D4]. Values that wait for the coupled CFD report (part temperatures inside the lid) or have no D4 source yet (cartridge life) keep their D3 numbers and are marked as pending (see Tags); each marker is listed in `docs/_d4_pending/plan_register.md`. Plan readings where the decision record is silent are in section 6 (items 1 to 4, 14 and 25).

**23 November 2026, revision for spec D3, and the consistency and safety audit of the same day.** The flat mini-pleat disc and the Ø148 basket of lead 9.2; the Rev B fan route of lead 9.7; the check-skirt removed; T18 added; the gas log-only exception; the cell rules of lead 9.5. The audit aligned the fuse (5 A), the PC-dome 180 °C start and 110 °C stop, and the lab-only flare test across the documents.

**Earlier review notes (kept as a record).** The independent review of the section-8 version applied lead §8 throughout, made food room a tested hard requirement, moved the flat-sheet leak check to the 5 mm nozzle, put the hole saw on a buck that supports the crown, and added the safety rules on test hooks, reset states, the fire latch, button debounce, the bench supply near the hot-air gun, the PC-dome thermocouples and the bench blower's 70 °C inlet limit. Those points survive in this revision where the design still has them.
