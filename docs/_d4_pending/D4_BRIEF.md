# D4 brief from the lead engineer (binding for every agent on the D4 document pass)

Date: 23 November 2026. This brief tells you where the project stands, what to read, what changed since revision D3, which numbers are not final yet, who owns which file, and how to write. Your own job is in your prompt.

## 1. Where things stand

PanHalo V2 is a battery fan-and-filter lid for frying pans. The founder will build the prototypes by hand and later have parts made. The documents in `/home/user/panhalo/docs` are at revision D3. Since D3:

- The lead engineer wrote sections 10, 11 and 12 of the decision record. They answer an airflow defect found by the final-geometry CFD (fresh air short-circuiting into the basket, and exhaust being drawn back into the inlet) and set new rules for the battery pocket.
- CAD V4 was built to those sections and passes its checks.
- The exterior and interior airflow fix studies are done. The fixed geometry sweeps the dome, keeps the glass clean and no longer draws its exhaust back in (all in simulation; nothing is measured yet).
- Electronics document revision 3 and prototype firmware 0.4 already carry the new rules.

This pass moves the other documents to **revision D4**.

## 2. What to read, in order of authority

Later and higher entries win where sources differ.

1. **Decision record (binding):** `/home/user/panhalo/docs/V2_lead_decisions.md`. Read all of it. Sections 10, 11 and 12 are new since D3. Later sections override earlier ones (12 over 10 and 11; 10 over 8 and 9).
2. **CAD V4 as built (governs every dimension, area and mass; decision record 12.2 item 10):**
   - `/home/user/panhalo/cad/PARAMS_v4.md` (every parameter, open items, supplier notes for the basket)
   - `/home/user/panhalo/cad/out_v4/checks.txt` and `checks.json` (areas along both air paths, clearances, removal checks)
   - `/home/user/panhalo/cad/out_v4/mass_table.json`, `parts.json`, `params_used.json`, `section_profiles.json`
   - Pictures in `/home/user/panhalo/cad/renders/`: `v4_section.png` (labelled cut-through), `v4_exploded.png`, `v4_clearance.png`, `v4_groups.png`, `v4_low.png`, `v4_hero.png`, `v4_side.png`, `v4_pan_sizes.png`, `v4_top.png`. Look at `v4_section.png` and `v4_exploded.png` before you write about any part.
3. **Airflow results:**
   - Exterior: `/home/user/panhalo/analysis/cfd/fix/exterior_results.md`, `exterior_geometry.json`.
   - Interior: the lead's summary in decision record 12.2; the numbers in `/home/user/panhalo/analysis/cfd/fix/cases/fix_int_step50w/metrics.json` (chosen basket, Medium), `fix_int_step50_Q3/metrics.json` (Low, same cone position with the narrow cone), `fix_int_base/metrics.json` (the outboard step, for comparison). `/home/user/panhalo/analysis/cfd/fix/interior_results.md` may appear while you work; if it exists, read it and prefer it.
   - The failed geometry, for the record only: `/home/user/panhalo/analysis/cfd/final/final_results.md`.
4. **Electronics and firmware (already at the new state; do not rewrite them):** `/home/user/panhalo/docs/electronics.md` (revision 3), `/home/user/panhalo/firmware/panhalo_proto/panhalo_proto.ino` (version 0.4), `/home/user/panhalo/firmware/host_test/` (test harness).
5. **Stale statements already found:** `/home/user/panhalo/docs/_d4_notes_electronics.md` lists statements in the other documents that are now wrong, with corrected wording. Apply every item that concerns your document, and say in your report which ones you applied.
6. **The D3 documents** themselves, and the research they cite (`/home/user/panhalo/research`, K, P and R reports). They are the starting text, not an authority.

## 3. What changed since D3 (summary; the sources in section 2 govern if this list differs)

**Fit and height**
- One seat plane for all four pan sizes (10, 11, 12, 12.5 in). The lid stands 133 mm above the rim of every pan. Head top 60 mm above the glass.
- Food room: 30 mm under the drip dish (the dish is now Ø82), 36 to 37 mm under the basket flange, on every pan.

**Steel basket (dishwasher part)**
- Solid drum Ø148. Solid flange from r 50 to r 74 with a 1 mm drain slope outward. Perforated cone from r 50 down to r 41: this is the only place fumes enter. Solid drip dish Ø82 at the bottom.
- Holes: standard pattern R1.5 T2.0 (1.5 mm holes on a 2.0 mm staggered pitch), 5 rows, 717 holes, 12.67 cm2 open. A 2 x 40-mesh flame-trap sleeve lines the cone inside.
- Sheet 0.35 mm 304 stainless.

**Cartridge (replaceable part)**
- Flat round mini-pleat disc: frame Ø146, pleat field Ø138, about 0.108 m2 of media. It seals on a ledge in the basket; there is no gap round it.
- Its cap ends in a lip at r 76. Twelve small ribs on the lip touch the glass and set a 2.0 mm nozzle. Fresh air leaves this nozzle and runs down the inside of the glass (the "air-wash").
- Carbon honeycomb plug in the chimney; flared chimney mouth (15 cm2 or more).

**Power puck (wipe-clean part)**
- One drum Ø123, 27 mm tall, with the neck (Ø50) and grip head (Ø74) above it.
- Fresh air enters through the shadow gap between the drum's bottom edge and the glass (about 5 mm, 18.9 cm2).
- Clean air leaves through one seam round the drum (4.55 mm tall on the drum face, 13.48 cm2 net of four struts), aimed 30 degrees upward, with a sharp lower lip.

**Airflow results (simulation; estimates)**
- Inside, Medium (4 L/s, 230 C pan, 25 C make-up air): under 1 % of the fresh air short-circuits (was 100 %). Dome flushing 1.8 L/s, dome dew point about 58 C (was about 90 C), glass about 52 C mean and 83 C at its hottest, fume level at the glass about 2 % of the exhaust level, dome suction about 23 Pa, 85 Pa from the room to the foot of the chimney (98 Pa to the top of the carbon plug), exhaust about 59 C. On a finer mesh the flushing is about 5 % lower (about 1.70 L/s) and the dew point 58.3 C. Low (3 L/s) keeps the glass washed too; dome suction about 13 Pa, at least 6.9 Pa everywhere on the glass and rim.
- Outside: with the seam at 30 degrees, 0.0 % of the exhaust returns to the inlet (was about 91 %). The air the lid breathes is still warm, about 37 C at Medium in a 25 C room, because air heated by the pan wall climbs the glass. A pocket of warm air sits round the neck and grip head: about 47 C at Medium, 40 C at High, 54 C at Low.
- These comparison runs used 25 C make-up air. The coupled final runs (make-up at about 37 C) are still running, so temperatures inside the lid will rise by roughly the same 10 to 12 K. See section 4.

**Battery, electronics, firmware**
- The cell stays in the grip head. The fan's boost converter and motor driver sit on a deck board in the drum; the head keeps the cell, protection, charger, controller, halo LEDs and button. The flex through the neck carries the battery rail (up to 2.6 A). A fan supply switch with soft start sits at the head end.
- Firmware 0.4: above 52 C cell temperature the fan runs one speed higher, and returns below 48 C. The 65 C stop is unchanged. Charging happens only between 5 and 43 C; outside that the lid shows "waiting to charge" (one white segment breathing) and starts by itself. Charge current folds back from 1.0 A to 0.5 A above 38 C.
- Prototype rule S1 (dummy cell plus a 0.3 W heater, limits 48 C after 20 minutes at Medium and 55 C after 60 minutes at any speed with the step-up) must pass before a live cell goes in the head.

**Limits and open points the documents must state**
- Gas hobs are not validated. Until the Rev A gas test: "simulated for induction, ceramic and electric hobs only".
- No hole ring through the glass in the production design; it survives only as a taped-shut prototype experiment.
- Tracked open items: guard-to-carbon-plug gap 1.25 mm against 3 mm; deck-board parts must work at 125 C and none is confirmed yet; rule S1 at Low passes only with the step-up and with about 3 K to spare; the prototype firmware has never been compiled for the XIAO board on this machine (only tested on a host harness).

**Mass:** complete lid 1,079 g (all-silicone rim variant 1,069 g). Target 1,100 g, limit 1,120 g.

## 4. Numbers that are not final yet

Two jobs are still running: the 1-D system model re-run for the new geometry (it will write `/home/user/panhalo/analysis/model/results/v2_fix.md` and `page_data.json`) and the coupled final CFD (`/home/user/panhalo/analysis/cfd/fix/fix_final.md`).

Until they land, these quantities keep their D3 values: fan static pressure, fan speed, electrical power, noise, runtime, cooks per charge, cartridge life, the Medium set-point, and every temperature inside the lid that depends on the make-up air temperature (exhaust, cartridge inlet, glass, basket, drum, deck board) at each speed.

Rules:
- Do not invent D4 values for them and do not scale them yourself.
- Wherever your document states one, keep the D3 value and put the marker `[pending D4 model]` directly after it.
- Add one line per marker to your register file `/home/user/panhalo/docs/_d4_pending/<your agent name>_register.md`: file, heading, the quantity, the D3 value, and what result will replace it. A later pass replaces the values from these registers and removes the markers.
- If `v2_fix.md` or `fix_final.md` exists when you reach a number, read it, use its value, cite it, and do not add a marker for that number.
- Cost numbers owned by the cost agent that you need before it has finished get the marker `[pending D4 cost]` and a register line in the same way.

## 5. Who owns which file

Edit only the files your prompt gives you. If another document needs a change, put it in your report under `issues_for_lead`; do not edit it.

| File | Owner |
|---|---|
| `docs/V2_design_spec.md`, `analysis/spec_v2/v4_spec_sizing.py` and its results | spec agents (A then B) |
| `analysis/cost/cost_model.py`, `docs/cost_model.json`, `docs/BOM_and_cost.md`, `docs/bom_prototype.csv` | cost agent |
| `docs/build_and_test_plan.md` | plan agent |
| `docs/materials_cleaning_assembly.md` | materials agent |
| `docs/design_facts.json` | facts agent, after the others |
| `docs/V2_lead_decisions.md`, `docs/electronics.md`, firmware, CAD, CFD, this brief | nobody on this pass |

Before your first edit, copy each file you own to `/home/user/panhalo/docs/archive/` with `_D3` before the extension (create the folder if needed). Edit the live file in place.

## 6. How to write

The founder reads these documents and has said they do not always know what they are looking at. Write for them.

- Open each document with one screen in plain words: what this document is, what changed in D4, what the founder does next. No jargon there.
- Say what a thing is before you give its number. Define each term once and then keep using the same term.
- The body states the current design only. History goes in a "Changes from D3 to D4" appendix or the revision notes, not in the running text. Remove the D3 "section 10 came after this revision" notices: D4 carries sections 10 to 12.
- Every table gets one line above it saying how to read it. Units in the column headers.
- Honesty rules (decision record section 6): nothing has been measured. Mark every estimate as an estimate and every simulation result as a simulation result, with its limits where it matters (axisymmetric, steady, still air, steam as a passive tracer, a low-Reynolds-number jet in a turbulence model). Do not round a risk away.
- SI units. Pan sizes in inches, as the founder says them.
- Revision label D4, date 23 November 2026.
- Never write the name of an AI model or tool vendor into a file.

## 7. Do not

- Do not edit the decision record. If a ruling looks wrong, missing or in conflict with CAD, take the most cautious reading, carry on, and report it under `issues_for_lead`.
- Do not search the web (the search budget for this project is used up). A new price or part is an "unverified" estimate with your reasoning.
- Do not start CFD, renders or other heavy jobs: the machine is running solvers. Light Python is fine.
- Do not shorten the engineering content to save effort. Shorter text is welcome only where the content is superseded or repeated.

## 8. Added after stage 1 (16:00): new rulings and hand-over files

- **Decision record section 12.3 is new.** It answers the questions the first two authors raised: the humidity criterion (dew point 60 C target at Medium, 65 C hard limit; the 2 L/s flushing figure is withdrawn), the pass numbers of the fog, seam-smoke and gas tests, the pressure wording, the trim band, glass thickness, condensate, pack feed, strut ends, seam finish, the basket perforation route, the cost authority, the price ladders, the control build, the CAD touch-up. Read it and carry it into your document wherever it bites.
- **Stage 1 is finished.** The first half of the spec (title block, sections 0 to 3, 4.1, 4.2, 9, Issues) and the cost documents are at D4. Read `/home/user/panhalo/docs/_d4_pending/specA_handover.md` (what changed, the part-number map, the terms to use) and `/home/user/panhalo/docs/_d4_pending/cost_canonical.json` (the canonical D4 cost numbers, with the D3 value and the reason for each change). Use the same terms and the same numbers.
- **Test IDs and pass numbers** live in spec section 9.3 (new tests A6 to A12 and S5; S1 restated). Where 12.3 differs from what spec 9.3 says today, 12.3 wins; the spec is being brought into line.
- **Prototype shopping-list rows:** RA-30 and RB-12 no longer exist. New rows RA-47 to RA-55 and RB-26 to RB-30. RB-01 (the PC dome) is ordered in week 0. Totals: Gate 0 $660.39, Rev A $1,269.17, Rev B $3,238.92, together $5,168.48.
- **CAD touch-up running:** labels in `mass_table.json` and `parts.json` are being corrected and the deck board added (12.3 item 16). No dimension that the documents quote changes, and the complete-lid mass stays 1,079 g by CAD.

## 9. Added at 17:10: rulings 12.4 to 12.6, the 1-D model, electronics revision 4

- **Decision record sections 12.4, 12.5 and 12.6 are new and are the newest rulings.** 12.4: Medium is 4.0 L/s (one number); the model's estimates at each speed; the 45 dBA target is not met on the central estimate (46.9 dBA); requirements R2 and R6 restated; Low is for gentle cooking; media area; mesh sleeve; hole edges; the drip claim and tilt; what sets the cartridge against the glass; ledge joint; rim; trim band; glass thickness; seam lip; packaging. 12.5: runtime requirement restated; Low dew point; fog-test numbers per litre; test wording; cartridge life; prototype parts and lists. 12.6: the fan board moves to the foot of the neck on an aluminium plate; reflective shield in the neck; bright underside of the head; expected cell temperatures; the cell step-up capped at Medium; rule S1 in the production heat configuration; the cartridge-presence switch and its tail; sensor and thermostat on the seam roof; mass.
- **The 1-D model has landed:** `/home/user/panhalo/analysis/model/results/v2_fix.md` (and `page_data.json`). Section 4's list of pending quantities is therefore closed except for anything the independent review of the airflow fix changes. `[pending D4 model]` markers are now resolved from it (and from `/home/user/panhalo/analysis/cfd/fix/fix_final.md` when it exists).
- **Electronics is at revision 4** (`docs/electronics.md`): the fan board at the neck foot, the corrected heat balance of the head (heat from the drum top through the neck was missing before), new cell temperatures, the S1 procedure with a second heater. Its block "Revision 4 changes for the other documents" in `docs/_d4_notes_electronics.md` lists every statement in the other documents that must change, with the corrected wording.
- **The name "fan board" replaces "deck board" everywhere.**
- **CAD is installing the fan board, the shield and the switch** and re-rendering the section, exploded and clearance views; the complete-lid mass in `cad/out_v4/mass_table.json` will rise to about 1,084 to 1,085 g.
- All four documents (spec, cost, build and test plan, materials) have been rewritten once for D4. What remains is to apply 12.4 to 12.6 and electronics revision 4, to take the final numbers, and to check the documents against each other.
