# Inputs for the final document pass (from the lead engineer, 23 November 2026)

The spec, the build and test plan and the materials document were rewritten for D4 earlier today. Since then the lead has ruled sections 12.4 to 12.6 of the decision record, the 1-D model and the coupled CFD have landed, electronics went to revision 4, CAD installed the fan board, and each author found things in the other documents. This file lists what the final pass must apply. The decision record governs; this list is the lead's reading of it, document by document.

## A. Sources for final values (read these, do not copy numbers from this file)

| What | Where |
|---|---|
| Rulings | `/home/user/panhalo/docs/V2_lead_decisions.md`, all of it; 12.3 to 12.6 are the newest |
| Dimensions, areas, masses, part names | `/home/user/panhalo/cad/out_v4/checks.json`, `checks.txt`, `mass_table.json`, `parts.json`, `/home/user/panhalo/cad/PARAMS_v4.md` (CAD now includes the fan board, plate, shield, switch, tail, magnets; the complete-lid mass has changed from 1,079.3 g: read it) |
| Fan pressure, speed, power, noise, runtime, cooks per charge, exhaust temperature | `/home/user/panhalo/analysis/model/results/v2_fix.md` (Medium is 4.0 L/s: one number) |
| Temperatures and humidity inside the lid, dome suction, the 10 in pan, the leaky seat, the 260 C pan, High | `/home/user/panhalo/analysis/cfd/fix/fix_final.md` and `fix_final.json` (the coupled final runs; includes any dated review section at its end, which wins over the body) |
| Exterior: exhaust return, make-up air temperature, air round the head | `/home/user/panhalo/analysis/cfd/fix/exterior_results.md`, and fix_final.md where it re-ran the exterior |
| Electronics, firmware, cell temperatures, rule S1 | `/home/user/panhalo/docs/electronics.md` revision 4; firmware 0.4 in `/home/user/panhalo/firmware/` |
| Statements in your document that electronics revision 4 makes stale, with corrected wording | `/home/user/panhalo/docs/_d4_notes_electronics.md`, blocks "Revision 4 changes for the other documents" and "R4-E" (R4-E wins where they differ) |
| Cost | `/home/user/panhalo/docs/_d4_pending/cost_canonical.json` (final reconcile) and `/home/user/panhalo/docs/BOM_and_cost.md`; shopping-list rows in `/home/user/panhalo/docs/bom_prototype.csv` |

If a source does not exist yet when you need it (for example fix_final.md), say so in your report, keep the value you have with the marker `[pending review]`, and list it in your register. Every other pending marker must be resolved.

## A2. Sources still being finished: flag files

Three sources are being finished while the final pass runs. Each is final when its flag file exists in `/home/user/panhalo/docs/_d4_pending/`:

| Flag file | Source it releases |
|---|---|
| `DONE_cost.txt` | `cost_canonical.json`, `BOM_and_cost.md`, `bom_prototype.csv` (final reconcile and its independent check) |
| `DONE_cad.txt` | CAD's last details: the thermostat on the fan board, the basket snap and keys; the mass total (1,087.3 g when this was written) may move by a gram or two |
| `DONE_cfd.txt` | `analysis/cfd/fix/fix_final.md` with its review section, and any regenerated `analysis/model/results/v2_fix.md` |

Do everything that does not depend on them first. Before you finish, look for each flag. If it is there, take the final values from that source. If it is not, keep the value you have, put `[pending review]` after it, list it in your register and say so in your report. Do not wait idle for a flag.

## B. For every document

1. **Medium is 4.0 L/s, one number** (12.4 item 1). Remove the double presentation "3.65 / 4.0". The 3.6 to 4.0 window is mentioned once, as a prototype tuning window with its conditions.
2. **Noise:** Medium about 47 dBA estimated (46.9; range 42.7 to 51.1); the 45 dBA target is not met on the central estimate (12.4 item 3). Say it plainly wherever noise is mentioned.
3. **Low is for gentle cooking** (12.4 item 4): on a searing-hot pan the lid moves itself up to Medium.
4. **"Fan board" replaces "deck board"** (12.6). It sits at the foot of the neck on an aluminium plate moulded into the drum's top skin. Reflective shield in the neck; bright ring under the head. Cartridge-presence switch in the deck flange with three magnets; one tail through one service strut; exhaust sensor on the seam roof. **Fire thermostat: on the fan board, on the aluminium plate, in production** (12.6 item 8 in its final wording: trip 150 C plus or minus 5, auto-reset, a slow backup that opens within 3 minutes of a sustained 250 C exhaust; the firmware's fire stop on the exhaust sensor is the only fast cut). Prototypes: Rev A keeps a thermostat on the inlet guard in its taller drum, Rev B tries the plate position; tests A10, S2 and S3 compare them. The tail through the service strut carries five signal traces and no power.
5. **Cell temperatures** are those of 12.6 item 4 and electronics revision 4 B7, not the earlier 48 to 49 C. The cell step-up acts from Low to Medium only (12.6 item 5).
6. **Humidity criterion** (12.3 item 1, 12.5 item 2): dew point target 60 C at Medium, hard limit 65 C at any speed; the 2 L/s flushing figure is withdrawn; Low is 63.0 C in the coupled run, accepted.
7. **Glass:** 3.0 mm; 3.2 mm is not pre-approved (12.4 item 14). **Media:** about 0.10 m2 active, 0.108 m2 before potting (12.4 item 6). **Cartridge life:** about 30 cooks, estimate, no marker (12.5 item 9).
8. **Prices:** both ladders side by side, the higher one "recommended, not yet confirmed by the founder" (12.3 item 14), with the final reconciled numbers.
9. **Mass:** the new CAD total; about 1,095 g expected as built (12.6 item 9).
10. **Hobs:** "simulated for induction, ceramic and electric hobs only" until the gas test.

## C. Specification (`V2_design_spec.md`)

1. Requirements restated: R2 (fan static pressure 125 Pa clean, 174 Pa filter due, at Medium), R6 (48.3 dBA estimate at filter due, stated as it is), R16 (2.3 h or more on the 70 % window and 8 or more typical cooks) (12.4 item 3, 12.5 item 1). Close the open issue on the Medium set-point.
2. Tests: A2 per litre with the three-repeat rule (12.5 item 3); A7 "jump" (item 4); S1 "marginal" and S5 run in Rev A in any case (12.5 item 5, 12.6 item 6); S1 in the production heat configuration (12.6 item 6; electronics A10); 9.4 says Rev B repeats A7, A9 and S1 at production drum height (12.5 item 6); E1 and E2 wording (items 7, 8); new tests from 12.4: oil in the dish against wicking (item 7), weighing what collects in the dish per cook (item 9), 500 fittings of the ribs on glass (item 10), machined seam-lip inserts with 0.2 and 0.5 mm edges in Rev B (item 15). Rev B logs drum-top and under-rim air temperature (12.6 item 12).
3. F3 cites a "K03 bacon + steak protocol" that does not exist: cite the build plan's own protocol. F1's PM1 figure and F2's ethanol option cannot be verified at home: mark them as needing a lab or the filter maker's data.
4. Part list: the fan board (part 19) redefined; add the aluminium plate, the shield and the bright ring where the list needs them; the interlock magnets counted once (three of them), not on two lines. Line 10's "two-shot, matte-black second shot" contradicts 12.3 item 11: body colour moulded in, matte texture, no paint.
5. Seals and holds (section 7): the ledge joint is G10, a flame-quenching joint (12.4 item 11); the 12 ribs are the only hard stop on the glass, posts 0.4 mm clear, bayonet ramp, rounded tips (12.4 item 10); what holds the basket and cartridge follows 12.6 item 13 and CAD's statement in PARAMS_v4.md: the cartridge is the carrier (three ears in L-slots in the hub well), the basket snaps over the G5 bead and is keyed to the cap skirt by three notches; the ramp, the detent and the 1.5 mm spring travel are tracked open items.
6. Section 8, user flow: do not tell the user to tilt the lid to stir. Lift it level or tip it away from the food; the narrowed drip claim (12.4 item 9).
7. Basket: mesh sleeve fixed, continuous seam welds, solid lower band (12.4 item 7); holes cut from the food side inward, food side free of burr (item 8) - correct "burrs to the outside of the grease path" wherever it appears; donor panels with 10 mm pleats only (12.5 item 12).
8. Rim may be compression moulded; trim band inlaid with covered edges (12.4 items 12, 13). Seam lip (item 15). Packaging re-sized (item 16). Strut tone accepted as a watch item (12.5 item 10).
9. "3.2 mm accepted if stock" in 4.4 and elsewhere must go (12.4 item 14).
10. The Issues list: close what 12.4 to 12.6 closed and say how; add the open items of 12.6 item 10 and electronics revision 4's open issues that matter to the product (drum-top heat as the largest thermal risk; S1 margin at Low; part grades; Hall field margin; hollow stator stem).

## D. Build and test plan (`build_and_test_plan.md`)

1. Everything in B and the test changes of C.2, with the method for each new test.
2. Rule S1 as electronics revision 4 A10 now gives it: 0.3 W head heater, a second heater at the neck foot standing in for the fan board (0.3 / 0.5 / 1.35 W at Low / Medium / High), the reflective shield and the bright ring fitted; expected values and margins; the hand step-up applies in the Low run only; S5 (taped seam sectors) run the same day in Rev A.
3. The prototype blower cannot reach the production flows: with Medium at 4.0 L/s it runs flat out at Medium and High (about 3.7 L/s hot by the model). Say for each test which flows the prototype can and cannot reach, what that does to the result, and which tests wait for a fan maker's sample.
4. Shopping-list rows after the final reconcile (read bom_prototype.csv again: rows were added for the line laser and goggles, the sampling pump, the guard box, safety gear, the second heater, and an optional vacuum-formed dome). Donor panels 10 mm. Mesh as close to production 40-mesh as the lists allow. Neutral-cure food-grade silicone for any sealant inside the dome.
5. The polycarbonate dome: measure it first, including its volume with water; if its inside height at r 100 is more than 5 mm off the glass design, the air tests on it are indicative only (12.5 item 14).
6. Firmware: version 0.4 now has Medium at 4.0 L/s and the cell step-up capped at Medium; the harness passes 441 checks; still never compiled for the board.
7. Cross-references into the spec's test table and into electronics.md Part A must resolve after both changed.

## E. Materials, cleaning and assembly (`materials_cleaning_assembly.md`)

1. Everything in B.
2. Its own findings as ruled: mesh sleeve (12.4 item 7), hole edges (item 8), drip claim and tilt (item 9), ribs and posts (item 10), ledge joint G10 (item 11), rim (item 12), trim band (item 13), glass (item 14), seam lip (item 15), packaging (item 16), seam finish (12.3 item 11), basket hold (12.5 item 16).
3. New parts and materials from 12.6 and electronics revision 4: aluminium plate (anodised) moulded into the top skin; the insulating pad; the fan board; the shield film and its ring; the bright low-emissivity ring under the head; three magnets; the tail and the service strut; potting of the grooves; the strip thermostat on the fan board against the plate (thermal paste, window in the board). Temperatures each sees (plate and board from electronics B6).
4. Temperatures: resolve the 12 pending values from fix_final.md (glass, basket, dish, cap, drum) and from electronics revision 4 (cell, head).
5. Assembly sequence and end-of-line checks updated for the fan board set that passes through the neck, the plate insert, the shield, the tail routing and potting.
