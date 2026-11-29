# PanHalo V2: Materials, cleaning and assembly

Document E4 (materials and operations), **revision D4**, 23 November 2026 (closed in the evening, once the last two sources were released). Status: engineering draft for the founder and the lead engineer. It replaces revision D3 (kept in `docs/archive/materials_cleaning_assembly_D3.md`); the first D4 draft of the same day is kept in `docs/archive/materials_cleaning_assembly_D4_stage2.md`. **Nothing in it has been measured.** Every temperature, life, mass, cost and cycle time is an estimate or a simulation result until the tests of spec section 9.3 and the build plan have run. **The independent review of the airflow simulation had not reported when this document was closed.** The temperatures, humidities and pressures inside the lid quoted here are the final simulation report's (`analysis/cfd/fix/fix_final.md`); if a dated review section appears at the end of that report, it wins over the simulation values quoted in this document.

## This document in plain words

**What it is.** The "what is it made of, how do I clean it, how is it put together, and what do I send to the factories" document. Part by part it says which material each piece is, why, whether it may touch food, how hot it gets and how hot it is allowed to get. Then it explains, as the user would do it, how the lid comes apart and is cleaned; then how a factory (and you, by hand, for the prototypes) puts it together; and last, the quotation requests (RFQs) for the glass, the silicone rim and seals, the filter cartridge, the steel basket and trim band, and the two plastic parts of the drum.

**What changed in D4.** The lid was reshaped to fix the airflow problem that the D3 simulation found, and the fan electronics were moved to keep the battery cool. This document describes the lid as built in CAD V4:
- The **steel basket** under the glass is a shallow cup whose wall and wide flat ring are solid. Smoke enters only through a narrow sloping ring of small holes near its bottom (the **perforated cone**), behind two layers of fine steel mesh whose lower edge is welded solid, so that oil cannot creep up it. The solid disc in the middle (the **drip dish**) catches what drips from the filter. The basket's top edge is folded inward and snaps onto the filter; three notches in it make the filter turn when you turn the basket.
- The **orange filter cap** ends in a lip with 12 tiny ribs that touch the glass. They are the only thing that sets the filter's height against the glass, and they hold a 2 mm slit through which the fresh air blows down the inside of the glass (the **air-wash**).
- The **drum** of the power puck has one outlet seam aimed 30 degrees upward with a knife-sharp lower lip. One of the four thin struts across the seam is hollow and carries a thin signal cable.
- The fan's power electronics sit on a small round board (the **fan board**) at the foot of the neck, on an aluminium disc moulded into the top of the drum that passes their heat down into the fan chamber. A reflective film across the neck and a bright ring under the grip head keep the drum's heat away from the battery. A short flexible circuit (the **flex**) joins the fan board to the grip head. A small sensor in the floor of the drum checks that a filter is fitted (the filter carries three magnets), and a heat-operated switch on the fan board cuts the fan in a fire, as a slow backup to the firmware.
- The rim seats all four pan sizes on one level; the steel **trim band** on the rim is a slim 5 mm ring set into a groove of the silicone, with silicone lips over both its edges.
- Cleaning changes in one place you will notice: **lift the lid level, or tip it away from the food.** The drip dish can spill through the holes when the lid is tilted.
- The cleaning, assembly and supplier sections are rewritten for these parts. The basket quotation request now goes out and asks for two ways of making the holes.

**The weight.** The lid weighs 1,095 g in CAD. With the thicker gaskets and the trim band's groove it is expected at 1,100 to 1,108 g as built: a few grams over the 1,100 g target, under the 1,120 g limit (lead 12.6 item 9). Nothing more may be added, and the tooling phase takes mass out of the silicone rim first.

**How final the numbers are.** Every source this revision rests on had been released when it was closed: CAD V4 (with the basket's snap edge and the fan board's fire switch), the final airflow report (the temperatures of the glass, the basket and the filter), and the final cost reconcile with its independent check (every price; decision record 12.7). No value here waits for a later pass. The one check still outstanding is the airflow review named in the status line above.

**What you do next.** Keep V2 private and send the five quotation requests in section 6 (list below). The lead has ruled on all sixteen points the first D4 draft of this document raised; the Issues list shows each one with its ruling. Start the compliance folder. Then write the manual's care pages from section 3. Three things only a test can settle, and the build plan schedules them: whether the mesh stays clean and dry of oil (an oil test and dishwasher cycles), how much grease the drip dish collects per cook (Rev A weighs it), and whether the 12 ribs mark the glass (500 fittings on a glass sample).

**Confidential.** This document carries V2 specifics. Do not publish it. Do not send V2 drawings to a supplier without a signed non-disclosure agreement (for Chinese factories, a non-use, non-disclosure, non-circumvention agreement) until the patent attorney has answered section 8.3 (lead §6).

**Basis, in order of authority** (later sources win where they differ; D4 brief of 23 November, sections 8 and 9):
- **Binding:** `docs/V2_lead_decisions.md`, sections 1 to 12.7. Sections 12.4 to 12.7 are the newest rulings and win over anything older (12.7 carries the final cost numbers and settles four small differences between authors); 12 wins over 10 and 11, 10 over 8 and 9.
- **CAD V4 as built** governs every dimension, area and mass (lead 12.2 item 10): `cad/PARAMS_v4.md` (with its open items and supplier notes), `cad/out_v4/checks.txt`, `mass_table.json` and `parts.json` as released at 18:35 on 23 November (`docs/_d4_pending/DONE_cad.txt`), with the fan board, its plate, the heat shield, the Hall switch and its tail, the three magnets, the fire thermostat on the plate and the basket's inward hem installed (complete lid 1,094.7 g). Pictures: `cad/renders/v4_section.png` and `v4_exploded.png` (re-rendered with the fan board and the basket hem).
- **Airflow:** the coupled final simulation report `analysis/cfd/fix/fix_final.md` with `fix_final.json` (23 November, 19:08; released by `docs/_d4_pending/DONE_cfd.txt`), for every temperature, humidity and pressure inside the lid; the few local values it does not tabulate (the basket drum's hottest point, the perforated cone, the cartridge frame) are read from the metrics files of the same final runs. The exterior fix study (`analysis/cfd/fix/exterior_results.md`) for the outside air the report does not cover (the air round the grip head with a warm drum top). The 1-D system model `analysis/model/results/v2_fix.md` (fan pressure, speed, power, noise, runtime, exhaust temperature).
- **Electronics:** `docs/electronics.md` **revision 4** (B1, B6 plate and fan-board temperatures, B7 cell and head temperatures, B8 end-of-line test), and `docs/_d4_notes_electronics.md` (blocks "Revision 4 changes for the other documents" and "R4-E"; R4-E wins where they differ).
- **Spec:** `docs/V2_design_spec.md` at D4; part numbers follow its section 4.1 (lines 1 to 19, with 2a for the trim band and 19 for the fan board).
- **Cost:** `docs/BOM_and_cost.md` at D4 (final reconcile and its independent check, released by `docs/_d4_pending/DONE_cost.txt`) is the cost authority, with `docs/_d4_pending/cost_canonical.json` and `docs/bom_prototype.csv`; decision record 12.7 carries the headline numbers and replaces those of 12.3 items 13 and 14. Every price here is quoted from them, with its status word; none is re-estimated. Section 6.0 collects them.
- **Lead's lists for this pass:** `docs/_d4_pending/final_pass_inputs.md` (parts B and E).
- **Research:** K03, K04, K06, K09, K10, K11, K12, K14 (written without web access, then audited); P01 to P04 and R01, R02 (web).
- **Sister documents:** `docs/build_and_test_plan.md` (step-by-step prototype builds and tests), `docs/electronics.md` (A9 soldering sequence, A10 rule S1, B8 end-of-line test).

**Tags.**

How to read this table: each tag says where a number comes from and how much to trust it.

| Tag | Meaning |
|---|---|
| [WEB Pxx], [WEB Rxx] | Seen on the web in that report (web-confirmed) |
| [recalled Kxx] | From memory in that knowledge report; not checked on the web |
| [unverified] | A guess, or nobody has seen it |
| (est.) | A calculation or estimate made for this document, shown where it matters |
| (calc) | Arithmetic on stated inputs |
| [CAD V4] | From the CAD V4 model as built (23 November) |
| [CFD coupled] | From the coupled final airflow simulation of 23 November (`analysis/cfd/fix/fix_final.md`), inside and outside the lid joined through the make-up air: axisymmetric, steady, still room air, steam carried as a passive tracer, the air-wash a low-Reynolds-number jet in a turbulence model, a 230 °C pan with a 180 °C outer wall unless stated, breathing warm make-up air (41.0 / 36.7 / 32.5 °C at Low / Medium / High in a 25 °C room). Medium is case `fix_cpl_Q4`, Low `fix_cpl_Q3` (extended run), High `fix_cpl_Q6`, the 260 °C pan `fix_cpl_Q4_pan260_i2`, the leaking rim seat `fix_cpl_Q4_leaky_i2`, the 10 in pan `fix_cpl_Q4_10in_i2`. Simulation results, not measurements |
| [CFD fix] | From the airflow fix study: the exterior runs (the warm air round the head) and the interior comparison runs, which breathed 25 °C make-up air and are quoted here only for comparison |
| [model D4] | From the 1-D system model re-run on the final geometry (`analysis/model/results/v2_fix.md`, lead 12.4 part A): estimates |
| **SAFETY** | A step with a lithium-cell, hot-surface, glass or fire risk |

Words used throughout (the spec's terms): **fresh-air inlet** (the shadow gap at the foot of the drum), **clean-air outlet** or **seam** (the slit near the top of the drum), **air-wash nozzle** (the 2.0 mm slit at the cap lip), **power puck** (drum, neck and grip head: the part that twists off), **drum** (the puck's Ø123 body; its two mouldings are the **lower drum** and the **cap band**, whose top skin is the drum top), **service strut** (the one hollow strut of the four across the seam), **basket drum** (the basket's Ø148 wall), **hem** (the basket's top edge, folded inward), **flange**, **perforated cone**, **drip dish**, **ledge ring** and **flame-trap sleeve** (the basket's parts), **cap**, **nozzle lip**, **ribs**, **skirt**, **frame**, **pleat pack**, **chimney** and **carbon honeycomb** (the cartridge's parts), **dirty plenum** (the space under the pleat pack) and **clean plenum** (over it), **fan board** (the Ø33 board at the foot of the neck) on its **plate** (the Ø40 aluminium disc moulded into the drum top), **head board** (in the grip head), **main flex** (head board to fan board, down the neck), **tail** (the thin five-trace flex from the Hall switch and the exhaust sensor to the fan board), **heat shield** (the reflective film across the neck bore), **bright ring** (the low-emissivity underside of the grip head), **battery-rail switch** (the fan supply switch at the head end of the main flex), **fire thermostat** (the strip bimetal switch on the fan board, pressed against the plate), **food room** (the clearance over the food).

Hob types: **simulated for induction, ceramic and electric hobs only.** Gas is not validated until the Rev A gas test (spec A10; lead 12.1 item 4).

---

## What to do first, in order

1. **Keep V2 private.** Put the questions in section 8.3 to a patent attorney this week. Question 3 decides whether the RFQs below can go out before a provisional is filed.
2. **Send five RFQs** with the specifications in section 6, every size from CAD V4:
   - **Glass** (6.1): Ø280 × **3.0 mm only** at R 172 with a Ø92 hole. 3.2 mm is not pre-approved: a quote that offers only 3.2 mm comes back to the lead (lead 12.4 item 14). The inner face at r 72 to 77 mm is touched by the cap's 12 ribs. One merged glass RFQ with `build_and_test_plan.md` 3.12, not two.
   - **Rim and small seals** (6.2): one seat plane, the 10 in seal fin about 7 mm longer; platinum-cured silicone quoted both as compression moulding and as LSR injection (lead 12.4 item 12); the 5 mm trim band inlaid in a groove with silicone lips over both edges, snapped in or insert-moulded (lead 12.4 item 13).
   - **Cartridge** (6.3): the Ø146 frame and Ø138 pleat field sealing on the basket ledge (joint G10); the cap with the nozzle lip and 12 ribs, the only hard stop on the glass; the compliant ledge seal that gives 1.5 mm of spring travel; three magnets; the skirt ribs that key the basket; and a spare cap with a 1.5 mm nozzle (lead 12.4 items 10 and 11, 12.5 item 11, 12.6 items 7 and 13).
   - **Stamping house** (6.4): the stepped basket **quoted by both perforation routes** (lead 12.3 item 12), holes made from the food side inward (lead 12.4 item 8), the mesh sleeve seam-welded along both edges with a solid lower band (lead 12.4 item 7), the inward hem with three notches (lead 12.6 item 13), the trim band (0.3 × 5 mm ring) and the inlet guard.
   - **Drum moulder** (6.5): the lower drum and the cap band, with the aluminium plate moulded in, the hollow service strut, the grooves for the tail, the seam angle tolerance, the sharp lower lip and the strut ends (lead 12.1 item 1, 12.3 items 10 and 11, 12.4 item 15, 12.6 items 1 and 7).
   - Send them as **sample and budget quotes, not tooling orders.** Tooling waits for the week-4 gate (spec 9.4): the Rev A fog, fume and seam tests (A2, A6, A7, A8) can still move the cap (the 1.5 mm fallback) and the seam, and the dish-weighing result can add beads or a mesh to the dish (lead 12.4 item 9).
3. **Read the Issues list.** The lead has ruled on the sixteen points the first D4 draft raised (lead 12.3 item 11, 12.4 items 6 to 16, 12.5 items 9 and 16, 12.6 items 1 to 3, 7 and 13); this revision follows each ruling. What is still open for the basket, cartridge and rim before their designs freeze is in section 9: the detent and ramp of the bayonet, the compliant ledge seal, the potting gap, the comb support and the cap's heat rating.
4. **Start the compliance folder** (K11 §12.7). Ask every food-zone supplier for the documents in table 1.4, including the cartridge potting compound and the orange cap colourant (the cap's top is in a drip path, 1.3).
5. **Two free actions:** email CARB for a written applicability answer, and run a trademark knockout search on PANHALO and HALO (section 7 row 5; section 8.3 question 7).
6. **Before pilot unit 1, build the end-of-line fixtures** of 4.5: a reference orifice for the puck, a sealed plate for the complete lid, a magnet fixture with the three cartridge positions, and the board-set fixture that tests the head and fan boards through the main flex, with the tail (Hall switch and exhaust sensor) and the plate thermostat (`docs/electronics.md` B8 steps 4, 5 and 5a). K12: an orifice jig is the only way to catch a leaking gasket or a weak fan.
7. **Write the cleaning and care pages of the manual** from section 3.
8. **Track the open items** in section 9 until each has its test or quote.

---

## 1. Materials, part by part

Four tables cover the parts, numbered as spec 4.1 (lines 1 to 19, with 2a for the trim band; 8a to 8h are the cartridge's own pieces; the aluminium plate belongs to line 10, the heat shield and the bright ring to line 11, as the spec groups them). Table 1.1: every body of the CAD model, one row each, with its mass, material, the hottest temperature it sees in normal use and the rating it must have. Table 1.2: why each material was chosen. Table 1.3: the temperatures in detail, with hard use, fan-off soaks, margins and verdicts. Table 1.4: food-contact position and paperwork. Section 1.5 lists the rules that apply to every part. Section 2 gives the groups of parts that changed in D4 in detail.

**Masses.** CAD V4 as released (18:35, 23 November): complete lid **1,094.7 g** (all-silicone rim variant 1,084.8 g): dome assembly 724.8 g (glass 542.4, rim with trim band 119.2, hub with nut and gaskets 63.2), basket with sleeve 75.9 g, cartridge 84.4 g, power puck 209.6 g (drum 125.0, grip head 84.6). Every basket mass reported before 18:35 was 7 to 8 g too low (a fault in CAD's rim profile). CAD still draws the glass gaskets at 1.2 mm (the 1.5 to 2 mm of lead 9.8 add 2 to 6 g) and the trim band flat on the brim (the groove and lips of lead 12.4 item 13 are not drawn), so the lid as built is estimated at **1,100 to 1,108 g**: **the 1,100 g target is not met by a few grams on that estimate; the 1,120 g limit holds** (lead 12.6 item 9). No mass may be added. Mass to take out in the tooling phase, in the lead's order: core out the silicone rim (an estimated 15 g or more), the all-silicone rim variant (10 g), a 1.0 mm plate instead of 1.5 mm (under 2 g). Masses are estimates until weighed.

### 1.1 Every part: mass, material, temperature and rating

How to read this table: one row per body of the CAD model (`cad/out_v4/parts.json` and `mass_table.json`), in spec 4.1 order; "#" is the spec line. "In use" is the hottest temperature the part sees in normal use (Medium, a 230 °C pan, electric or induction; Low where it is hotter), with its source; table 1.3 has the hard-use and fan-off cases. Mass in grams, temperatures in °C.

| # | Part (CAD body) | Mass (g) | Material and grade | In use (°C) | Rating (°C) | Finish; washing |
|---|---|---|---|---|---|---|
| 1 | Dome glass Ø280 × 3.0 mm, R 172, one Ø92 hole (`glass`) | 537.25 | Soda-lime float glass, fully tempered. **3.0 mm only**; 3.2 mm is not pre-approved (lead 12.4 item 14) | Inner face 87 at its hottest at Medium, 92 at Low [CFD coupled] | About 250 continuous; thermal shock ΔT ≥ 180 K (6.1) [recalled K09] | Clear; dishwasher, as the dome assembly |
| 1 | Frit band at the hole, 20 mm, r 46 to 66 (`frit_hole`) | 2.12 | Lead- and cadmium-free graphite ceramic frit, fired on the outer face | Fresh-air side of the glass near the hole, about 37 to 60 (est.) | Fired with the glass | Graphite; with the dome |
| 1 | Frit band at the edge, 8 mm, r 132 to 140 (`frit_edge`) | 2.98 | As the hole band | As the glass at its edge | As the glass | Graphite; with the dome |
| 2 | Stepped rim, 4 seats on one plane (`rim`) | 107.67 | Platinum-cure silicone, heat-stabilised, 55 Shore A, post-cured; compression moulded or LSR-injected (lead 12.4 item 12) | 154 at the pan contact (set by the model's 180 °C pan wall; the same at Low, Medium and High) [CFD coupled] | About 200 continuous, 230 for limited hours [recalled K09]; the heat-stabilised grade ≥ 250 intermittent | Warm grey, matte; with the dome |
| 2a | Trim band 0.3 × 5 mm, r 157.4 to 162.4 (`rim_trim`) | 11.55 | 304 stainless, brushed #4, passivated; inlaid in a groove of the rim under silicone lips over both edges (lead 12.4 item 13) | Not modelled; over the 12.5 in seat roughly 80 to 170 (est.) | 304: heat tint above about 290 [recalled K09] | Brushed; with the dome |
| 3 | Hub: flange, lugs, sleeve, well, ribs (`hub`) | 30.53 | PPS-GF40, food-contact grade | Fresh-air side at the make-up air, about 37 (41 at Low) [CFD fix, exterior]; the well bore beside the chimney's gas, 72 (80 at Low) [model D4] | Heat-deflection 260 to 270; rated 120 continuous (lead 9.4) | Black; with the dome |
| 4 | Clamp nut, 6 posts, locking tab not yet drawn (`nut`) | 23.70 | PPS-GF40, food-contact grade | In the air-wash slot at the make-up air, about 37 | As the hub | Black; with the dome |
| 5 | Gasket G1 above the glass (`gasket_top`) | 4.50 | LSR, platinum-cure, 50A; **1.5 to 2 mm** specified, 1.2 mm drawn (lead 9.8) | 40 to 60 (est.) | Silicone 180 to 200 and more [K06 A4] | Hidden; with the dome |
| 5 | Gasket G2 below the glass (`gasket_bottom`) | 4.46 | As G1 | 40 to 60 (est.) | As G1 | Hidden; with the dome |
| 6 | **Stepped basket**: drum with the inward hem and three notches, flange, perforated cone, drip dish, welded ledge ring r 71.0 to 73.65 (`basket`) | 71.06 | 304 (or 316), **0.35 mm**, no stiffening bead (lead 12.2 item 3); holes R1.5 T2.0 made from the food side inward (lead 12.4 item 8) | Dish underside 100 at its hottest at Medium, 110 at Low; flange 71 (78 at Low) [CFD coupled] | 304: no limit in this range; heat tint above about 290 [recalled K09] | Bead-blasted, electropolished, passivated; dishwasher, top rack, rim down |
| 7 | Flame-trap sleeve, 2 × 40-mesh, open part (`mesh_sleeve`) | 4.17 | 304 woven cloth, 0.18 mm wire (0.455 mm opening); seam-welded along both edges (lead 12.4 item 7) | The gas entering the cone: 72 at Medium, 80 at Low [model D4] | 304 | Electropolished; with the basket |
| 7 | The sleeve's solid lower band (`mesh_band`) | 0.62 | 304: the mesh edge crushed and welded solid, so no open mesh lies within 1.0 mm of the dish floor (lead 12.4 item 7) | As the sleeve | 304 | With the basket |
| 8a | Cartridge cap: slot-floor cone, skirt with the G5 bead and three key ribs, nozzle lip with 12 ribs, flared chimney mouth (`cart_cap`) | 21.36 | PP-GF30, heat-deflection ≥ 140 at 0.45 MPa (≥ 150 preferred, Issue 12), heat-stabilised, food-contact grade | Top face in the fresh air, about 37; underside in the filtered gas, 72 (80 at Low) [model D4]; its hottest point 85.6 at Medium, 91.0 at Low [CFD coupled] | Rated 120 continuous, 150 survival (lead 9.4, spec R12) | Ember orange; never washed |
| 8a | Chimney with 3 bayonet ears and 3 magnet pockets (`cart_chimney`) | 7.92 | PP-GF30 | Filtered gas, 72 (80) [model D4] | As the cap | Never washed |
| 8b | Frame Ø146 with two comb ribs (`cart_frame`) | 6.94 | PP-GF30 (flame-retardant or metal: open, lead 9.8); its lower edge is the G10 sealing face | Gas entering the pack, 72 (80) [model D4]; the frame wall up to 73.3 at Medium, 81.2 at Low [CFD coupled] | As the cap | Never washed |
| 8c | Pleat pack, field Ø138, 10 mm pleats (`cart_pleats`) | 18.00 | Wet-laid glass microfibre, F9/E10-low, between two PET scrims; **about 0.10 m² active**, 0.108 m² before potting (lead 12.4 item 6) | Gas entering the pack, 72 (80) [model D4]; locally up to 77.2 at Medium, 88.1 at Low [CFD coupled] | Glass media and PET scrims 120 to 150 [K06 A4] | Never washed |
| 8d | Perimeter potting, seal G9 (`cart_potting`) | 3.90 | Polyurethane or silicone rated 140 or more (lead 9.2) | As the frame | ≥ 140 | — |
| 8e | Carbon honeycomb Ø66 × 22 mm, 200 cpsi (`cart_honeycomb`) | 26.00 | Extruded activated carbon, coconut-shell base, about 0.35 g/cm³ | Filtered gas, 72 (80) | Keep grease-loaded carbon below 120 [K06 A4, LOW] | Black |
| 8f | G4 chimney lip seal (`cart_seal_g4`) | 0.03 | LSR, not TPE (lead 9.8) | As the chimney | LSR 180 to 200 and more | — |
| 8f | G5 bead on the cap skirt; the basket's hem snaps over it (`cart_seal_g5`) | 0.15 | LSR | Between the fresh air and the dirty plenum, 37 to 72 | LSR 180 to 200 and more | — |
| 8g | Three interlock magnets 2 × 1 × 2 mm in the chimney rim (`magnets`) | 0.09 | N42SH NdFeB (150 °C grade), coated; insert-moulded or mechanically captured, never glued alone | Filtered gas, 72 (80); about 120 in a soak | 150 [WEB P04] | — |
| 8h | Pouch (not in CAD) | — | Barrier foil pouch, heat-sealed | Storage only | — | Lot code |
| 9 | Lower drum: deck with the Hall pocket and the tail groove, skirt, bellmouth, sharp seam lower lip (`puck_deck`) | 37.27 | PBT-GF30, UL 94 V-0 at the moulded thickness, non-PFAS (PPS-GF40 if A3 or S2 require it) | Deck top and bellmouth in the exhaust, 72 (80) [model D4]; deck underside in the fresh air, about 37 | Heat-deflection 205 to 210, thermal index 130 to 140 [recalled K09]; rated 120 (lead 9.4) | Warm graphite moulded in; wipe only |
| 9 | Three bayonet hooks (`puck_hooks`) | 0.97 | PPS-GF40, black | Fresh-air side, about 37 | Heat-deflection 260 to 270 | Black; wipe only |
| 10 | Cap band: top skin, R4 edge, seam upper wall at 30°, motor boss (`puck_shell`) | 27.50 | PBT-GF20, V-0, non-PFAS, graphite body colour moulded in | Inside in the exhaust, 72 (80); top skin outside 62 to 70 at Medium, 70 to 78 at Low (est., `electronics.md` B7) | Thermal index about 130 [recalled K09]; rated 120 | Graphite VDI 24 to 27; wipe only |
| 10 | Four struts across the seam, one of them the hollow service strut (`struts`) | 0.07 | Part of the cap band | Exhaust, 72 (80) | As the cap band | Fine matte texture |
| 10 | Seam passage walls: the matte texture layer, modelled 0.1 mm (`reveal_liners`) | 0.53 | Part of the two drum mouldings: body colour moulded in, fine matte texture, **no paint, no second shot** (lead 12.3 item 11) | Exhaust | As the drum mouldings | Fine matte texture |
| 10 | Aluminium plate Ø40 × 1.5, insert-moulded flush as the centre of the cap band's skin; the PBT motor boss is moulded onto its underside (`plate`) | 5.07 | Aluminium 6061-T6 or 1050, anodised ≥ 10 µm (it must not conduct), knurled edge, Ø2.6 lead hole (potted) | 79 at Medium, 83 at Low, 84 at High, 92 at the 8 W limit (pessimistic 84 / 86 / 97 / 108); 110 to 120 at a hot wake (est., `electronics.md` B6) | Aluminium: no limit here; the PBT round it is rated 120 continuous | Hidden inside the puck |
| 11 | Neck Ø50 (`neck`) | 3.54 | PBT V-0, non-PFAS | Between the drum top (62 to 70) and the head (about 50) | Thermal index about 130 [recalled K09] | Black; wipe only |
| 11 | Grip head shell 74 × 23 (`head_shell`) | 11.86 | PBT V-0, non-PFAS | About 51 at Medium, 56 at Low (est., B7) | Thermal index about 130 | Warm graphite VDI 24 to 27; wipe only |
| 11 | Service top cap: top land, no icons (`head_top`) | 3.85 | PBT V-0, non-PFAS | As the head | As the head | Warm graphite; wipe only |
| 11 | Heat-shield ring in the neck-bore groove (`neck_shield`) | 0.49 | PPS-GF30 | Neck air, about 50 to 80 (est.) | Heat-deflection about 260 | — |
| 11 | Shield film on the ring (`shield_film`) | 0.12 | Polyimide 25 to 50 µm, aluminised on both sides (emissivity 0.05 or less) | As the ring | 200 or more | — |
| 11 | **Bright ring** under the head, r 25 to 35, as CAD draws it (`lowe_film`; lead 12.7 item 5) | 0.05 | Aluminised film 25 µm, adhesive-backed, or a metallised coating, emissivity 0.1 or less (lead 12.6 item 3) | Faces the 62 to 70 °C drum top; runs near the head shell, about 50 to 56 (est.) | Film and adhesive: ask for 100 or more [unverified] | Bright metallic; wipe only, no abrasive pad |
| 12 | Halo segments, lit (`halo_on`) | 0.80 | Opal light guide: material and flammability class open (lead 9.8) | As the head | Polycarbonate heat-deflection 125 to 135 [recalled K12] | Opal white; wipe only |
| 12 | Halo segment, unlit (`halo_off`) | 0.40 | As the lit segments | As the head | As above | Opal white |
| 12 | Halo dividers (`halo_dividers`) | 0.04 | PBT, black | As the head | Thermal index about 130 | Black |
| 12 | Floating cap button Ø44 (`button`) | 3.19 | PBT | As the head | As the head | Warm graphite; wipe only |
| 13 | Inlet guard (`guard`) | 7.66 | 304, 0.5 mm, Ø4 holes on a 4.8 mm hexagonal pitch, 63 % open; **no thermostat on it in production** | Filtered gas, 72 (80) | 304 | Natural |
| 13 | Felt liner, lower (`felt_lower`) | 0.86 | PET acoustic felt, 2.5 mm | Exhaust, 72 (80) | PET felt 120 to 150 [recalled K06] | — |
| 13 | Felt liner, upper (`felt_upper`) | 1.46 | As the lower felt | Exhaust | As above | — |
| 14 | Wheel Ø80, 11 backward-curved blades (`impeller`) | 13.72 | PA66-GF30 or PPS-GF30 (5.4) | Exhaust, 63 at High to 80 at Low [model D4] | Rated 120 continuous, 150 survival (lead 9.4) | — |
| 14 | Outer-rotor motor (`motor`) | 18.00 | Purchased: SH-grade magnets, class F insulation, 2 ball bearings with 150 °C non-PFAS grease | Stator 82 at Medium (89 pessimistic), 90 (112) at the 8 W limit (est., `electronics.md` B6) | Class F 155; grease 150 | — |
| 14 | Motor leads up the hollow stator stem (`motor_leads`; mass in the motor) | 0.00 | 3 × 26 AWG, PTFE or polyimide insulation rated 200 | Between the stator and the plate, about 80 to 90 | 200 | — |
| 15 | Cell pack (`cell_pack`) | 50.00 | One 18650, 3.0 Ah, 75 °C discharge class (30Q class); protection ≥ 5 A; resettable 72 to 77 °C cut-off; 5 A fuse; NTC; keyed latching connector ≥ 3 A per contact, not JST-PH (lead 9.5, 9.6) | Steady, still air, fixed speed: 55.5 at Low, 50.7 at Medium, 49.6 at High; a long Low session steps itself up to Medium at 52 (est., lead 12.6 item 4, `electronics.md` B7) | Firmware stop 65; resettable cut-off 72 to 77; discharge rating 75 | Wrapped and labelled |
| 16 | Head board Ø66 in two halves (`pcb`) | 9.00 | FR-4, 4 layers, 1.0 mm, ENIG; acrylic or silicone coat, not fluorinated; grade not stated yet (Issue 29) | As the head: about 51 at Medium, 56 at Low (est., B7) | Parts 85 to 125; FR-4 glass transition 130 to 150 [recalled K11] | Coated |
| 17 | Main flex, head board to fan board, 12 mm, one S-fold (`main_flex`) | 0.30 | Adhesiveless polyimide, two 2.5 mm power traces (1 oz), soldered at both ends | Neck air between the head (about 50) and the fan board (79 to 92) | Polyimide well above 200 [recalled] | — |
| 17 | Hall switch in the deck flange pocket, potted (`hall`) | 0.01 | Micropower omnipolar Hall switch, X2SON class | About the exhaust, 72 (80); up to 120 in a soak | **125 ambient needed; none confirmed** (lead 12.6 item 10) | — |
| 17 | Tail, five traces: Hall switch 3, exhaust sensor 2 (`hall_tail`) | 0.05 | Adhesiveless polyimide, about 80 × 1.8 × 0.1 mm, potted in its grooves with a compound rated 150 or more | Exhaust 72 to 80 running, 120 in a soak (signals only, no self-heating) | Polyimide well above 200; potting ≥ 150 | — |
| 17 | Exhaust sensor bead in the seam roof (`ntc_bead`) | 0.01 | Glass-bead NTC, 10 kΩ | Mixed exhaust, 63 to 80; 89 at Low over a 260 °C pan [model D4]; about 120 in a soak | 270 [WEB P03] | — |
| 17 | G3 deck seal lip on the hub's well rim (`g3_seal`) | 1.88 | LSR | Between the fresh air and the filtered gas, 37 to 80 | LSR 180 to 200 and more | — |
| 17 | Sealed USB-C receptacle at the back of the neck (`usb_c`) | 1.00 | 16-pin, O-ring or IPX7 type | Neck air beside the fan board, about 55 to 80 (est.) | Typical receptacles 85 [recalled]: ask for 105 or more (Issue 33) | — |
| 17 | Not drawn: grommets, screws, potting, the USB-C tail (`misc_not_modelled`) | 6.55 | Silicone 30A grommets; A2 stainless thread-forming screws; potting compounds rated 150 or more | Grommets and potting in the drum see the exhaust, 72 (80) | Silicone 180 and more; potting ≥ 150 | — |
| 18 | Packaging (not in CAD) | — | Kraft box 355 × 355 × 160 mm, moulded-pulp tray, die-cut corrugated collar, manual, 0.5 m USB-C cable (4.7) | Storage and transport | — | Kraft |
| 19 | Insulating gap pad 0.2 mm under the fan board (`gap_pad`) | 0.24 | Thermally conductive, electrically insulating pad | As the plate | Ask for 150 or more continuous [unverified] | — |
| 19 | **Fan board** Ø33 with the tail tongue and the thermostat cut-out (`fanboard`) | 1.05 | 2-layer FR-4 0.8 mm, Tg ≥ 170, ENIG, SAC305; silicone conformal coat rated 150 or more, not acrylic, not fluorinated | The board sits at the plate's temperature; boost junction 84 (91) at Medium, up to 117 (142) at the 8 W limit (est., B6) | Every part runs at 125 ambient (AEC-Q100 grade 1 or equal) and survives 120 unpowered; junctions 150; inductor 125, 150 preferred | — |
| 19 | Fan-board parts: boost converter, inductor, motor driver, shunt and amplifier (`fanboard_parts`) | 1.10 | As above | As the board | As the board | — |
| 19 | **Fire thermostat** on the plate, in a cut-out of the fan board (`tstat`; CAD's 20 × 7.3 × 3.8 mm is the largest envelope allowed, the part specified is 15 to 20 × 5 to 7.3 × 2.5 to 3.8 mm, lead 12.7 item 5) | 1.00 | Strip-type normally-closed bimetal in a metal can; opens at 150 ± 5, auto-reset with a differential of 30 K or more; contacts ≥ 2 A at 5 to 12 V DC (lead 12.6 item 8) | It senses the plate: 79 to 92 running, about 108 at the 8 W limit (pessimistic), 100 to 120 in a hot soak (est.) | Opens at 150 ± 5 | — |
| | **Complete lid** (CAD, the bodies above) | **1,094.7** | | | | |

There is no check-skirt (G6) in the baseline (lead 9.2), no hole ring in the production glass (lead 12.2 item 6), and no thermostat on the production inlet guard (lead 12.6 item 8).

### 1.2 Why these materials

How to read this table: one row per spec line, with the reason for its material and the source.

| # | Why this material |
|---|---|
| 1 | Takes a hot rim, scouring and dishwashers; inert; what every lid factory already makes (K09 §3, K10 B). Polycarbonate fails on heat, crazing, scratching and the EU bisphenol-A ban (K09 §3.3). 3.0 mm keeps the lid inside its mass limit; 3.2 mm would put the lid as built over the 1,120 g limit (about 1,126 to 1,133 g in lead 12.4 item 14; about 1,136 to 1,144 g on the final mass estimate, 2.5) |
| 2 | The usual food-safe rubber for a hot pan rim (FKM also takes the heat but is a fluoropolymer, so it is excluded). Platinum cure plus post-cure keeps volatiles and smell low (K09 §6). Silicone, not TPE: TPE swells with cooking oil (K14 §3.5). The rim may be compression moulded (a high-consistency silicone) or LSR-injected; lead 9.8's "liquid silicone rubber" applies to the small seals (lead 12.4 item 12) |
| 2a | Lead §4 look: one bright line at the outer edge. 304, never 201 or 430, on anything washed (K09 §5.1). Inlaid under silicone lips so that no steel edge is exposed (lead 12.4 item 13) |
| 3, 4 | Heat-deflection 260 to 270 °C; UL 94 V-0 without an additive (so no PTFE anti-drip); no moisture growth, so the thread and bayonet stay to size; dishwasher-proof; about 0.3 W/m·K, so the hub is the puck's thermal break (K09 §4). The nut's posts keep 0.4 mm of clearance to the cap (lead 12.4 item 10), so they no longer set the slot depth, but the material must still not creep at the thread and the tab |
| 5 | Compliant clamp: no rigid part touches the glass (K10 B3). The thicker gaskets take up glass waviness (lead 9.8) |
| 6, 7 | The basket sees the fumes and the pan's radiant heat (1.3) and goes in the dishwasher; its flange and dish are the radiation shield and the drip catch (K09 §11.5). The sleeve catches droplets; its 0.455 mm opening is below the roughly 0.9 mm maximum experimental safe gap (MESG) of hexane-type vapour (K06 A4). Never called a flame barrier in customer copy (K11). It stays fixed in the basket, because a loose flame trap could be left out and the interlock cannot tell (lead 12.4 item 7) |
| 8 | PP-GF30 is the cheapest resin that holds its shape at about 100 °C on a part that is thrown away (K09 §9.1). The cap's cone is the air-wash slot floor and its 12 ribs set the 2.0 mm nozzle against the glass (2.2). Glass media give a mechanical efficiency that oil and heat cannot discharge; binder-limited to about 120 to 150 °C (K06 A4). The potting is the factory dirty-to-clean seal. The carbon honeycomb gives a low pressure drop for its contact time. Seals in LSR renew with every cartridge. Plain N-grade magnets weaken near 80 °C [WEB P04]; N42SH holds to 150 °C. The pouch stops the carbon taking up smells on the shelf (K06) |
| 9, 10 | Glass-filled PBT is the standard fan-housing resin; V-0 next to the electronics (K09 §4.2); it resists grease and detergent. The lower drum's seam lip edge is formed on the parting line (2.3). Graphite moulded in hides a chip better than paint (lead 12.3 item 11) |
| 11, 12 | V-0 round the cell. Hard textured surfaces; no soft-touch paint, which goes sticky with kitchen oil (K14 §3.5). The light guide gives even diffusion; its material is open (lead 9.8) |
| 13 | A fixed finger guard, so the fan needs no switch (ISO 13857 for holes of 4 mm or less, K11). The felt absorbs blade tones |
| 14 | A fan maker's wheel and motor rated for the hot side, in filtered air only |
| 15 | Lead D7, 9.5: hardware protection that works with the microcontroller erased |
| 16, 17 | Coat against condensate (`electronics.md` B6). No PFAS hiding in wire or tape (K11 §2.7); no plated steel where it is damp (K09 §9.1). A ZIF connector cannot carry 2.6 A, so the main flex is soldered at both ends (`electronics.md` B6). The tail carries signals only; no power crosses the seam (lead 12.6 item 8) |
| 18 | No EPS. Cable with RoHS, phthalate and chlorinated-paraffin statements (K11 §12.5) |
| 19 | The fan board sits at the foot of the neck because a board on the outer deck cannot be wired (the wheel's back plate runs 0.3 to 1.2 mm under the skin and the seam goes all the way round; lead 12.6). Aluminium carries the board's heat down into the fan chamber across the 1.1 to 1.2 mm gap over the wheel; anodising and the gap pad keep it from conducting. High-Tg FR-4 and a silicone coat because the board runs near 80 to 120 °C. The thermostat is a standard strip part: a thermostat on the production inlet guard would block part of the fan inlet, and its power loop would not fit through the service strut (lead 12.6 item 8) |
| 11 (shield, bright ring) | Radiation is the main heat path up the still air of the neck bore; a reflective film cuts it (an insulating foam disc would conduct more than the air it replaces). The bright ring under the head cuts the radiation from the warm drum top onto the head (lead 12.6 items 2, 3; `electronics.md` B6) |

### 1.3 Temperature seen against rating, in detail

"Normal use" means Medium (4.0 L/s), a 230 °C pan, electric or induction. Sources:
- **The coupled final airflow simulation** [CFD coupled] (`analysis/cfd/fix/fix_final.md`): the glass, the basket, the cartridge's local temperatures and the rim, breathing the warm make-up air. The basket drum's hottest point, the perforated cone and the cartridge frame, which the report does not tabulate, come from the metrics files of the same runs. One effect is not in these numbers: the warm air that climbs the outside of the glass. A sensitivity run with it (an estimate) puts the glass about 6 K warmer at Medium (65.8 mean, 92.8 at its hottest) and the exhaust 1.7 K warmer.
- **The 1-D model** [model D4] (`analysis/model/results/v2_fix.md`, lead 12.4 part A): **exhaust, and gas entering the cartridge, 80 / 72 / 63 °C at Low / Medium / High** (Medium band 69 to 75 °C), and over a 260 °C pan 80 °C at Medium and 89 °C at Low. Gas: about 91 °C at Medium (LOW confidence; gas is not validated). Estimates, not measurements. These are the design values the lead adopted (12.4 item 2). The coupled simulation's exhaust, 76.6 / 68.3 / 59.9 °C, is lower because it carries the steam as a passive tracer with no heat of its own: it sits at the dry end of the model's band (the model's own dry value at Medium is 68.7 °C).
- **Electronics revision 4** (`docs/electronics.md` B6 for the plate, fan board, motor and thermostat; B7 for the cell, head and drum top): estimates.
- The exterior fix study [CFD fix] for the air round the grip head, and older estimates for fan-off soaks and gas-like surroundings (K09 model; LOW confidence on gas), unchanged.

The margin column is the rating minus the hottest normal-use value in the row.

How to read this table: one row per part or group of parts; read across from what it sees to what it must withstand.

| # | Part | Normal use (°C) | Hard use or gas (°C) | Fan off: soak or abuse (°C) | Rating it must have (°C) | Margin in normal use (K) | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | Glass | Inner face 59.5 mean, 86.6 at its hottest at Medium; 65.0 / 91.6 at Low; 52.9 / 78.8 at High; outer face up to 84.4 at Medium [CFD coupled]. With the warm air outside the glass (sensitivity run, estimate): 65.8 / 92.8 at Medium | 260 °C pan at Medium: 69.6 / 104.2, outer face up to 101.4 [CFD coupled]. A rim seat that leaks (simulated, Medium): 65.4 / 98.5 [CFD coupled]. Gas: 105 to 145 mean, 150 to 250 at the rim [recalled K09, LOW] | 120 to 140; about 180 on gas [K09 model] | About 250 continuous; thermal shock ΔT ≥ 180 K (RFQ 6.1) [recalled K09] | About 160 (92 at Low) | Ample on temperature. The real risks are thermal shock (hot glass into cold water) and chips at the edge or the hole |
| 2 | Rim | Where it sits on the pan: silicone 154 at its hottest, set by the model's 180 °C pan wall (153.7 to 153.8 at Low, Medium and High; 150.2 on the 10 in pan) [CFD coupled]; 120 to 200 [recalled K09, LOW] | 260 °C pan: 181.5 [CFD coupled]; 150 to 250 on gas (est.) | As hard use | About 200 continuous, 230 for limited hours [recalled K09]; heat-stabilised grade ≥ 250 intermittent | About 45 (154 against 200) | **Thin on a very hot pan and on gas.** Test A3 logs the rim (pass ≤ 230 °C). Expect darkening |
| 2a | Trim band and the silicone lips over its edges | Not modelled. It lies over the 12.5 in seat (r 158), so on a 12.5 in pan it runs close to the pan-rim temperature less the drop through the silicone: roughly 80 to 170 (est.) | Up to about 200 on gas (est.) | — | 304: heat tint above about 290 [recalled K09]. The lips and groove: as row 2 | Over 100 for the steel | Fine for the metal. It is hot metal: never a grip (spec R14). Silicone grows far more than steel when hot (about 2.5 % more per 100 K, calc from K09 §6) and takes a compression set at 200 °C: the lips' hold is checked after heat ageing (S4) |
| 3 | Hub | Fresh-air side at the make-up air temperature: about 37 at Medium, 41 at Low in a 25 °C room [CFD fix, exterior]. The well bore faces the chimney: 72 at Medium, 80 at Low [model D4] | Gas: make-up air 45 to 145 [K03, LOW]; exhaust about 91 at Medium [model D4, LOW; gas not validated] | Similar to the deck, 61 to 83 (est., K09) | PPS-GF40: heat-deflection 260 to 270; thermal index 200 to 240 [recalled K09]. Rated 120 continuous (lead 9.4) | About 40 (80 at Low) | Large margin |
| 4 | Nut and posts | In the air-wash slot at the make-up air temperature, about 37 at Medium; the posts stand 0.4 mm clear of the cap (lead 12.4 item 10) | As row 3 | With the fan off, steam can leave up the fresh-air path past the nut: about 100 (spec 2.3) | As the hub | Over 80 | Large margin |
| 5 | G1, G2 | 40 to 60 (est.): fresh air and the glass near the hole | Up to 110 to 145 on gas (est.) | 100 (steam) | Silicone 180 to 200 and more [K06 A4] | Over 120 | Large margin |
| 6 | Basket | At Medium: drum wall outside 59.2 mean, 84.8 at its hottest; flange 69.2 / 70.6; perforated cone 71.4 / 76.4; **dish 91.8 / 99.7**. At Low: flange 76.3 / 77.9; dish 103.8 / 110.4 [CFD coupled]. 100 to 120 once oily [K09] | 260 °C pan at Medium: dish 107.5 / 117.3 [CFD coupled]. A rim seat that leaks (simulated, Medium): dish 126.8 / 128.4 [CFD coupled]. Gas: 125 to 165 [K09] | 150 to 215 [K09, for a solid tray under the filter] | 304: no limit in this range; heat tint above about 290 [recalled K09] | About 180 (110 at Low) | Large margin for the steel. The dish is the hottest part a user handles after cooking (3.2) |
| 7 | Sleeve and its solid band | The gas entering the cone: 72 at Medium, 80 at Low [model D4]; the cone wall under it 71.4 / 76.4 at Medium, 80.0 / 87.2 at Low [CFD coupled] | A brief flare: flame temperature | As the basket | 304 | — | Fine for the metal. The flame-trap action is LOW confidence until test S3 (K11) |
| 8 | Cartridge (cap, chimney, frame, pack, potting, honeycomb, seals, magnets) | Gas entering the pack: **72 at Medium 4.0 L/s (band 69 to 75), 80 at Low, 63 at High** [model D4]. Locally: gas entering the pack 67.6 mean, 77.2 at its hottest at Medium, 75.6 / 88.1 at Low; frame up to 73.3 at Medium, 81.2 at Low; cap up to 85.6 at Medium, 91.0 at Low [CFD coupled] | 260 °C pan: 80 at Medium and 89 at Low [model D4]; locally up to 88.7 entering the pack and 101.7 on the cap at Medium [CFD coupled]. A rim seat that leaks (simulated, Medium): gas entering the pack 83 mean, 116 at its hottest [CFD coupled]. Gas: about 91 at Medium; the 85 °C step-up then runs High, about 83 with the filter due [model D4, LOW; gas not validated] | 85 in a soak; 120 to 130 with the burner left on [K09 model]. The flange 4.65 to 5.65 mm and the dish 11.6 mm under the dirty face reach 150 to 215 [K09] | Rated 120 continuous, 150 survival (lead 9.4, spec R12). Cap and frame PP-GF30: heat-deflection ≥ 140 at 0.45 MPa. Potting ≥ 140 (lead 9.2). Glass media and PET scrims 120 to 150 [K06 A4]. LSR 180 to 200 and more. N42SH 150 [WEB P04]. Grease-loaded carbon: keep below 120 [K06 A4, LOW] | About 40 at Low on the gas (80), 32 on the hottest local gas (88.1), 29 on the cap's hottest point (91.0); 48 at Medium (72) | Fine on electric and induction; Low over a searing pan is the warm case, and Low is for gentle cooking (lead 12.4 item 4). A leaking rim seat pushes the hottest gas to near the 120 °C rating: the rim's seal on the pan matters for the filter too. Gas sits below the 120 °C rating on paper (not validated). **Fan-off abuse sits at the rating, the lower PET scrim faces a hot flange 4.65 mm away (Issue 11), and the 150 °C survival point is above the caps' ≥ 140 °C heat-deflection floor (Issue 12).** Test S2 decides (≤ 150 °C, no deformation; log the pack underside). An oil-loaded cartridge can self-heat (K09 §14.1, K11 hazard 16) |
| 9 | Lower drum | Deck top, bellmouth and seam lip in the exhaust: 72 at Medium, 80 at Low [model D4]; deck underside in the fresh air, about 37; the skirt's outside in the warm layer that climbs the glass, about 37 to 47 [CFD fix, exterior]. The interior airflow model does not include the drum | Gas: 85 to 120 [K09]; exhaust about 91 at Medium [model D4, LOW] | 61 to 83 with the isolated mount; up to 108 in K09's worst soak | PBT-GF30: heat-deflection 205 to 210, thermal index 130 to 140 [recalled K09]. Rated 120 continuous (lead 9.4) | About 40 (80 at Low) | OK. PPS-GF40 is the fallback if A3 or S2 show more |
| 10 | Cap band (with struts and the seam walls) | Inside, the struts and the seam's upper wall in the exhaust: 72 at Medium, 80 at Low [model D4]. **Top skin outside about 62 to 70 at Medium, 70 to 78 at Low, 53 to 60 at High** (est., `electronics.md` B7) | Exhaust about 91 on gas at Medium [model D4, LOW] | 59 to 67; 80 gas-like [K09]; round the plate insert up to 110 to 120 in a hot soak (B6) | PBT-GF20: thermal index about 130 [recalled K09]. Rated 120 | About 40 (80 at Low) | Material OK. **Touch target: puck top ≤ 60 °C (spec R14) is missed at Medium and Low on this estimate** (Issue 34). Rev B logs the drum top (TD) in every thermal test (lead 12.6 item 12) |
| 10, 19 | Aluminium plate (line 10), gap pad, fan board and its parts | **Plate 79 at Medium, 83 at Low, 84 at High, 92 at the 8 W limit** (pessimistic 84 / 86 / 97 / 108). The board's own heat 0.38 to 0.55 W at Medium, 1.1 to 1.5 W at High, 1.5 to 2.0 W at the 8 W limit. Boost junction 84 (91) at Medium, 117 (142) at the 8 W limit; inductor 91 (96) at Medium (est., `electronics.md` B6) | Not validated on gas: the plate about 100 to 115 by estimate (B6) | A hot-lid wake starts the fan with the plate at 110 to 120 (soaked unpowered to the 120 °C hot-side rating) | **Every part runs at 125 ambient** and survives 120 unpowered (lead 12.1 item 5 (c), 12.6 item 10); junctions 150; FR-4 Tg ≥ 170; silicone coat ≥ 150; gap pad ≥ 150 (ask) | About 33 to 125 at the 8 W limit (92), 17 pessimistic (108); 5 to 15 at a hot wake | **Open:** no 125 °C boost converter confirmed; the 25 K/W path from the boost converter to the plate is to be checked on the first board (lead 12.6 item 10). The PBT round the insert sees the plate's temperature: at a hot wake it reaches its 120 °C continuous rating for a short time |
| 19 | Fire thermostat on the plate | It senses the plate: 79 to 92 running; about 108 at the 8 W limit (pessimistic); 100 to 120 in a hot soak (est.) | Gas: plate about 100 to 115 by estimate | Hot soak with the fan off: the closest case, 25 to 45 K under the 145 °C lower trip limit; a trip there is harmless (the fan is off and the part resets) | Opens at 150 ± 5, auto-reset, differential ≥ 30 K | 53 or more to the 145 °C lower trip limit (running, central); about 35 at the 8 W limit (pessimistic) | A slow backup: with the fan running it opens 1.2 to 2 minutes after the exhaust steps to 350 °C, 1.7 to 2.8 minutes at 250 °C, 3 to 5.5 minutes at 180 °C (est., B6). Requirement: it opens within 3 minutes of a sustained 250 °C exhaust (test S3). **The firmware's fire stop on the exhaust sensor is the only fast cut** (fan stopped within 3 s of a flare) |
| 11 | Heat shield and bright ring | Shield in the neck air, about 50 to 80; bright ring near the head shell, about 50 to 56 (est.) | — | As the neck and head | PPS ring heat-deflection about 260; polyimide film ≥ 200; the ring film's adhesive ≥ 100 (ask) [unverified] | Over 100 for the shield | OK. The shield takes the bore's radiation from about 0.010 to 0.0004 W/K; the bright ring is worth about 1.3 to 1.5 K on the cell (B6, B7) |
| 11 | Head, neck, service top cap | **The head interior settles at 55.5 at Low, 50.7 at Medium, 49.6 at High** (still air, fixed speed, no step-up; ranges 54.5 to 56.8 / 49.0 to 53.1 / 46.2 to 54.6). Air round the head, scaled to the 1-D exhausts: about 55 to 57.5 at Low, 47 to 48.4 at Medium, 40 to 40.5 at High; with the warm drum top, the air under the head rim reaches up to about 58.5 at Medium and 63.8 at Low (est., `electronics.md` B7; exterior warm-cap runs [CFD fix]). The warm drum top sends about 0.6 to 0.9 W into the head at Medium | Gas: not modelled | 43 to 46 on electric; about 59 gas-like [K09] | PBT: thermal index about 130 [recalled K09] | About 75 | Material fine. Touch target grip head ≤ 50 °C (R14): missed on a long Low cook and, in the pessimistic case, at Medium (est.; `electronics.md` Issue 37; spec Issue 38). Low is for gentle cooking; on a searing-hot pan the lid moves itself up to Medium (lead 12.4 item 4) |
| 12 | Halo and cap | As the head | As the head | As the head | Polycarbonate heat-deflection 125 to 135 [recalled K12]; material still open | About 70 | Large margin for polycarbonate |
| 13 | Guard and felt | Filtered gas: 63 at High to 80 at Low [model D4] | About 91 on gas at Medium [model D4, LOW] | About 85 | 304: none. PET felt 120 to 150 [recalled K06] | About 40 for the felt (80 at Low) | OK in use. A flare that reaches the guard could scorch the felt before the firmware's fire stop or the plate thermostat acts: watch for it in S3 |
| 14 | Fan | Exhaust 63 at High to 80 at Low; over a 260 °C pan 80 at Medium and 89 at Low [model D4]. Stator 82 (89) at Medium, 90 (112) at the 8 W limit (B6) | About 91 at Medium on gas; High on gas with the filter due about 83 [model D4, LOW] | 61 to 83 | 120 continuous, 150 survival (lead 9.4); grease and SH magnets 150; class F 155 | About 40 for the wheel (80 at Low); 31 at Low over a 260 °C pan | OK on electric and induction; the gas margin depends on A3 and A10. Grease life roughly halves every 10 to 15 K, but the product needs only 200 to 500 h (K09 §14) |
| 15 | Cell pack | **Fixed speed, still air, no step-up (20 min / 60 min / steady): Low 44.9 / 54.4 / 55.5; Medium 41.9 / 49.8 / 50.7; High 41.4 / 48.8 / 49.6** (lead 12.6 item 4; `electronics.md` B7). With the cell step-up, capped at Medium (lead 12.6 item 5), a long Low session reaches 52 at about 39 minutes, steps to Medium and peaks at about 52.2 (52.9 pessimistic). The cell's own resistance releases about 28 mW at Medium and 0.15 W at High (35 mΩ) | Gas: to list gas at all, the dummy cell stays ≤ 55 (spec A10) | 43 to 46 on electric; about 59 gas-like [K09] | Charging only at 5 to 43 (a lid on the charger outside it waits and starts by itself, lead 12.1 item 6); cell step-up from Low to Medium above 52, back below 48 (provisional; never above Medium, lead 12.6 item 5); firmware discharge cut-off 65; resettable cut-off 72 to 77; 30Q discharge rating 75 (lead 9.5) | About 9.5 to the 65 °C stop at Low (steady), 14 at Medium (est.) | Inside the limits; **the cell runs warm on long cooks over a very hot pan, the largest thermal risk left in the design** (lead 12.6 item 4). **Rule S1 in the production heat configuration** (0.3 W head heater, a second heater for the fan board at the neck foot at 0.3 / 0.5 / 1.35 W, the shield and the bright ring fitted): ≤ 48 °C after 20 min at Medium (expected about 43) and ≤ 55 °C after 60 min at any speed with the step-up (expected peak 52.6 at Low, 54.4 pessimistic). That margin is under 3 K, which lead 12.5 item 5 calls marginal, so the taped-seam experiment S5 runs in Rev A in any case (lead 12.6 item 6). Live-cell tests abort at 55 °C |
| 16 | Head board | As the head. Heat released in the head: 0.14 / 0.18 / 0.42 W at Low / Medium / High and 0.59 W at the 8 W limit (limits 0.3 W at Medium, 0.6 W at High: met, est., B7). While charging (fan off) the charger adds about 1.2 W at 1.0 A and 0.6 W at 0.5 A (B2.2) | — | — | FR-4 glass transition 130 to 150 [recalled K11]; parts rated 85 to 125 | About 30 for an 85 °C part at Low (55.5 against 85) | Adequate; no part rated below 85 °C in the head |
| 17 | Main flex, tail, Hall switch, exhaust sensor, G3, USB-C | Main flex: neck air between the head (about 50) and the fan board (79 to 92). Tail and Hall switch: exhaust, 72 to 80 running. Exhaust sensor: mixed exhaust 63 to 80 (89 at Low over a 260 °C pan) [model D4]. USB-C: neck air beside the fan board, about 55 to 80 (est.) | — | Tail, Hall switch and sensor about 120 in a soak (the hot-side rating) | Adhesiveless polyimide well above 200; tail potting ≥ 150; glass-bead NTC to 270 [WEB P03]; Hall switch 125 (none confirmed); USB-C receptacle: ask ≥ 105 | Hall switch about 45 running, about 5 in a soak; USB-C about 5 to an 85 °C part (est.) | The Hall switch's grade is open (lead 12.6 item 10). The tail's joints at the Hall pocket, in the cap band and on the fan board, and the thermostat's joints on the fan board, cycle with every cook (2.4). The USB-C receptacle's rating is new (Issue 33) |
| 18 | Packaging | Storage and transport only | | | | | — |

### 1.4 Food-contact position and paperwork

The regulatory basis is unchanged from D3; D4 only moves parts between zones where the new shape changes where liquid can run or where hands go.

**Zones** (K09 §8.2, K11 §2.6). How to read this table: each zone, what it means, and which D4 parts are in it.

| Zone | What it means | Parts |
|---|---|---|
| 1. Drip-back | Inside the dome airspace; liquid can return to the pan | Glass underside; rim, with the 10 in seal fin under the glass; hub below the glass; clamp nut and posts; G2; the whole basket (drum and hem, flange, perforated cone, drip dish, ledge ring); flame-trap sleeve and its solid band; **the top of the cartridge cap (slot-floor cone, nozzle lip and ribs)**: with the fan off, clean condensate from the air-wash slot runs down the cap and drips from its lip, outside the basket, into the pan (lead 12.3 item 8). A lid lifted and tilted can also let liquid in the dish run out through the cone's holes (lead 12.4 item 9; 3.3) |
| 1-adjacent | Drains into the basket | The cartridge's skirt with its key ribs, frame, perimeter potting and the pack's lower (dirty) face; G5; the frame's G10 face. K11: declare their materials anyway |
| 2. Air path, no return | Not food contact. Still: V-0 near the cell, RoHS and REACH | Cartridge interior (clean plenum, chimney, honeycomb, upper scrim), inlet guard, felt, fan, the inside of the drum (deck, bellmouth, seam, struts), the Hall switch and the tail in their potted grooves, the exhaust sensor in the seam roof |
| 3. Hand contact | REACH, RoHS, California Prop 65 design limits | Cap band skin, the lower drum's skirt outside, head, **the bright ring under the head** (fingers rest there when you lift by the neck), neck, service top cap, floating cap, halo, G1, trim band, outer face of the rim |
| None | Inside the puck, away from air and hands | Cell pack, head board, main flex, fan board with its plate, gap pad and fire thermostat, heat shield, wiring |

**Rules and evidence by material.** Costs are recalled lab ranges [recalled K11 §2.6, LOW]; turnaround 7 to 10 working days. How to read this table: one row per material family, with the rule in each market, the papers to collect and what a test costs.

| Material (parts) | United States | European Union | What to collect | Rough cost (USD) |
|---|---|---|---|---|
| Tempered glass (1) | No specific 21 CFR section. Lead and cadmium matter only for decoration; the frit is outside, but specify it lead- and cadmium-free anyway (Prop 65, Canada) | Framework Regulation (EC) 1935/2004 only; no specific measure for glass | Supplier declaration; lead- and cadmium-free frit statement; one lead/cadmium test on the frit | $100 to 200 |
| Platinum silicone (rim 2 with the lips over the trim band; LSR seals G1 to G5; a compliant G10 lip if fitted; silicone potting if chosen, 8d) | 21 CFR 177.2600 (rubber articles for repeated use; extraction in water and n-hexane). A sealant or potting compound: 175.105 (adhesives) or 177.2600 once cured, food-grade neutral- or addition-cure only [recalled K11 §2.6] | 1935/2004. Silicone is not covered by plastics Regulation 10/2011: national rules apply (German BfR Recommendation XV: volatile organic matter ≤ 0.5 %; LFGB taste and odour test; the French order of 25 November 1992). REACH: siloxanes D4, D5, D6 below 0.1 % | FDA and LFGB reports **for each colour** and each compound; platinum cure only; post-cure ≥ 4 h at 200 °C for the rim and gaskets | FDA $150 to 300; LFGB $300 to 600 per colour |
| 304 stainless (2a, 6, 7, 13; 316 if chosen for 6) | No specific section; ≥ 16 % chromium is accepted practice (NSF/ANSI 51) [recalled] | Council of Europe resolution on metals and alloys: release limits such as nickel 0.14 and chromium 0.25 mg/kg of food [recalled] | Mill certificate; passivation record (ASTM A967); one metal-release test on the finished basket | $200 to 400 |
| PPS-GF40 (3, 4) | The section usually cited, 21 CFR 177.2490, may cover PPS coatings only. Moulded PPS may rest on the resin maker's own food-contact notification [doubtful, K11 audit] | Plastics Regulation (EU) 10/2011: written declaration of compliance; overall migration ≤ 10 mg/dm²; for repeated use the third of three tests counts; test at the worst-case hot, fatty condition [recalled] | Resin maker's notification number and its conditions of use (temperature, fatty food, repeated use); a food-contact black masterbatch (colourants: 21 CFR 178.3297); one migration test on the moulded part | $300 to 700 per test regime |
| PP-GF30 cap, chimney and frame (8a, 8b) | 21 CFR 177.1520 (olefin polymers) for the resin; confirm the glass fibre, the orange colourant and any flame retardant are covered [unverified] | 10/2011 declaration | Compounder's and moulder's declarations, also for the cap top as a drip-back surface (zone 1). A flame-retardant frame grade adds its own statements (no PIP (3:1), no decaBDE, no PFAS) | Declarations only |
| Polyurethane potting, if chosen (8d) | Depends on the chemistry [unverified]; 175.105 as an adhesive [recalled K11 §2.6] | No harmonised rule | Declaration naming the grade and its service rating | Declarations only |
| Glass media, PET scrims, carbon (8c, 8e) | PET: 177.1630 [recalled K11]. No clear section for the others | No harmonised rule | Supplier statements: no fluorochemical finish, no antimicrobial treatment, fibre-shedding behaviour, binder and its wet strength, carbon self-heating test (for shipping refills) | Declarations only |
| PBT, PPS shield ring, light guide, felt, bright film (9 to 13) | Not food contact | Not food contact | RoHS, REACH substances of very high concern, PAH ≤ 1 mg/kg on skin-contact parts coloured with carbon black (the graphite drum, head and cap band) [recalled K11], non-PFAS V-0 statements; the bright ring's film or coating is a skin-contact surface: RoHS and REACH statements | Screens $300 to 1,500 |
| Electronics, the plate (10), potting in the drum (15, 16, 17, 19) | Not food contact | Not food contact | RoHS, REACH; no fluorinated conformal coat; no PTFE or FEP wire except the motor leads' PTFE option inside the motor (prefer polyimide; 1.5 rule 1); the potting compounds' statements | In the screens above |

Other duties that come with food contact:
- **US:** there is no pre-market approval for housewares. Never write "FDA approved" (K11 §7.2).
- **California AB 1200:** publish a materials disclosure page. Stainless steel contains nickel and chromium (K11 §2.5.3).
- **EU:** traceability (Art. 17 of 1935/2004), good manufacturing practice (Regulation 2023/2006), and the glass-and-fork symbol on the pack unless food use is obvious (Art. 15).

### 1.5 Rules for every part

1. **No PFAS in any part PanHalo specifies, except inside the sealed cell** (K11 §2.7). Fluoropolymers hide in:
   - V-0 PBT, polycarbonate and flame-retardant polyolefins (PTFE anti-drip);
   - fan bearing grease (PFPE);
   - wire insulation (PTFE, FEP): the motor leads take polyimide-insulated wire where the motor maker can supply it;
   - FKM O-rings;
   - ePTFE vents;
   - fluorinated conformal coats (both boards);
   - oil-repellent filter finishes.

   Write "UL 94 V-0 at the moulded thickness, non-PFAS grade, no PTFE anti-drip, with the resin maker's written statement" into every purchase specification (K11 §12.3). Claim only "no PFAS in any food-contact or fume-path part". Never claim "PFAS-free".
2. **No bisphenol-A plastics (polycarbonate, polysulfone) in zone 1** (EU Regulation 2024/3190). A polycarbonate halo would be zone 3, which is allowed. Keep it out of the steam path.
3. **No adhesives and no printed parts in zone 1** (K09 §6, §7). Every zone 1 part is glass, 304, silicone, food-grade PPS or, for the cartridge cap, food-grade PP-GF30 (spec R24). The trim band is held mechanically: inlaid in a groove of the rim under silicone lips, snapped in or insert-moulded (lead 12.4 item 13). The cartridge, below the glass, adds PP-GF30, a potting compound rated 140 °C or more, LSR seals, carbon and three magnets; their declarations are in table 1.4. **Prototype exceptions** (4.6): the printed cartridge cap and frame, and the bonded joints of the hand-built basket. Any prototype sealant inside the dome is a **food-grade neutral-cure silicone** (G0-13), never an acetoxy-cure RTV (K11 §2.6). Food cooked under a prototype with a printed cap is for tests, not for serving to others (`BOM_and_cost.md` 5.2).
4. **UL 94 V-0 at the moulded thickness** for every plastic within reach of the cell, the boards or the fume path. Each grade's UL card goes in the bill of materials (K11 §12.3). The cartridge cap and frame and the light guide are open departures from this rule (lead 9.8; section 9).
5. **Silicone, not TPE, for every seal** (lead 9.8): the rim, G1 to G5, a G10 lip if fitted, G8 and the grommets. TPE swells with cooking oil (K14 §3.5). The rim is platinum-cured silicone and may be compression moulded; "liquid silicone rubber" applies to the small seals (lead 12.4 item 12).
6. **No aluminium, PA66, phenolic or 201 stainless on any washed part** (K09 §1). The aluminium plate is inside the power puck, which is never washed, and it is anodised.
7. **Passivate every formed or welded stainless part** (ASTM A967, citric) (K09 §5.3). The basket's order is bead-blast, weld, electropolish, passivate (lead 9.8).
8. **No burr on the food side of any stamped or perforated part.** The basket's holes are cut or pierced **from the food side inward**: the outside of the cone, which faces the pan, is smooth and free of burr; a raised edge of up to 0.15 mm on the inside is accepted, because it helps to keep an oil film from weeping through a hole (lead 12.4 item 8, which settles the "burr side" wording of the CAD supplier notes and the spec).
9. **Fasteners in A2 stainless**, none exposed in zone 1.
10. **Markings that survive:** fired ceramic on the glass, laser marks on steel and PBT; no paper labels where a rub test applies (K11 §2.3).
11. **Parts that carry power or sit in the drum run at 125 °C ambient** and survive 120 °C unpowered: every fan-board part and the Hall switch (lead 12.1 item 5 (c), 12.6 item 10). The fan board is high-Tg FR-4 with a silicone coat (`electronics.md` B6).
12. **Potting in the drum and the cap band** (the Hall pocket, the tail's grooves and the service strut's slot, the motor-lead hole in the plate) is rated 150 °C or more, neutral- or addition-cure silicone or a high-temperature epoxy [unverified], non-PFAS (`electronics.md` B6).
13. **Magnets mechanically captured**, never held by glue alone (K11 §12.8).

---

## 2. The parts that changed in D4

Look at `cad/renders/v4_section.png` (a labelled cut through the middle of the lid) and `v4_exploded.png` while you read this section (both re-rendered with the fan board and the basket hem, `docs/_d4_pending/DONE_cad.txt`). Heights z are in mm with z = 0 at the glass top at the hole edge; r is the radius from the lid's axis (CAD V4 frame, spec 3.1). Prices are collected in 6.0.

### 2.1 The stepped basket

**What it is, in plain words.** A shallow stainless-steel cup, 148 mm across, that hangs under the filter. Its wall (the **basket drum**) and the wide flat ring at its bottom (the **flange**) are solid. Inside the flange the bottom steps down through a short sloping ring full of small holes (the **perforated cone**) to a solid disc in the middle (the **drip dish**). Smoke can enter only through the cone, from below and close to the middle, far from the glass: that is what stops the fresh air short-circuiting into the basket (lead 12.2). Two layers of fine steel mesh (the **flame-trap sleeve**) line the cone on the inside; their lower edge is welded into a solid band. A flat ring welded inside the wall (the **ledge ring**) is what the filter frame sits on. The top edge of the wall is folded inward (the **hem**) and snaps over a silicone bead on the filter cap; three notches in it fit three small ribs on the cap, so turning the basket turns the filter.

**Sizes as built** [CAD V4]. How to read this table: one row per feature, with its size and the reason for it.

| Feature | Size as built | Why |
|---|---|---|
| Sheet | 304 (or 316), **0.35 mm**, no stiffening bead (lead 12.2 item 3) | Stiff enough for a flat flange and a flat ledge, and against dents in the dishwasher. Still thinner than K09's 0.4 to 0.5 mm and K12's 0.6 mm, so S4 includes a dent check |
| Basket drum and hem | Ø148 outside (r 74), inside r 73.65; solid from the flange up to the top edge at z −19.4, which is **folded inward into a hem from r 74.0 to r 73.30, 0.35 mm high (z −19.75 to −19.40), with three 1.3 mm notches at 30, 150 and 270°** (lead 12.6 item 13); drum-to-flange corner R1.0 | Solid wall: no suction beside the air-wash jet (lead 12.2). The hem is the basket's only hold on the cartridge (below) |
| Flange | Solid, r 50 to r 74; underside z −36.0 at r 50 falling **1.0 mm outward** to z −37.0 at r 74 (2.4°); **no lip at the top of the cone** | The drain slope carries grease that drips from the outer part of the filter away from the cone, into the corner against the drum wall (lead 12.2 item 1). Food room under it 37.0 to 36.0 mm |
| Perforated cone | From (r 50, z −36) to (r 41, z −43): 38° from horizontal, 11.4 mm along the slope, 32.6 cm² gross | The only place fumes enter; low and close to the axis, far from the glass |
| Holes | Standard pattern **R1.5 T2.0** (1.5 mm round holes on a 2.0 mm, 60° staggered pitch, about 51 % open in the field, 0.5 mm webs), 5 rows, **717 holes, 12.67 cm² open** (39 % of the cone) in an 8.75 mm band along the slope (8.43 mm used). Lowest hole edge 1.10 mm above the dish floor (rule ≥ 1.0), highest 1.06 mm below the bend (rule ≥ 0.9). A sixth row would need 10.16 mm and does not fit. **Cut or pierced from the food side inward** (lead 12.4 item 8) | Lead 12.2 item 2. The 13.0 cm² target is waived: 12.67 cm² costs about 0.7 Pa more (est.). In the 1-D model the holes take 8.0 Pa and the mesh behind them 8.8 Pa of the fan's 125 Pa at Medium [model D4]. The 1 mm clearance above the dish stops a grease film bridging into the lowest holes |
| Drip dish | Solid, Ø82 (r < 41), underside z −43.0: the lowest point of the lid, **30.0 mm above the rim of every pan** | Catches what drips from the middle of the filter; radiation shield |
| Ledge ring | Flat ring **r 71.0 to 73.65**, 0.4 mm, welded inside the drum with its sealing face at z −31.05: a **2.0 mm land** under the frame's bottom flange, 0.05 mm gap as drawn (joint G10, lead 12.4 item 11) | The cartridge frame sits on it, so there is no gap down the side of the filter (lead 10.2 item 3); the land and the gap make it a flame-quenching joint (below) |
| Flame-trap sleeve | Two layers of 40 × 40 mesh inside the cone; **open mesh from 1.0 mm above the dish floor** (open face 25.98 cm²), **a solid welded band below it**; seam-welded along both edges (lead 12.4 item 7) | Below |
| Dirty plenum (the space between the filter and the basket) | 4.65 mm over the flange at r 50 rising to 5.65 mm at r 74; 11.6 mm over the dish | Feeds the outer part of the filter through the ring over the flange |
| Mass | Basket 71.1 g with the ledge ring and the hem; sleeve 4.2 g; solid band 0.6 g | Every basket mass reported before CAD's release (61 to 63 g) was 7 to 8 g too low, because of a fault in CAD's rim profile (lead 12.6 item 9) |

**How it is made** (`BOM_and_cost.md` 4.2; CAD supplier notes). One draw from a blank of about Ø186 (draw ratio about 1.26, about 24 mm deep; "one or two draws" in the supplier notes), a restrike that forms the 38° cone, the 1 mm flange slope and the flat dish, then trim, fold the hem inward and cut its three notches. Bend radii about 0.4 mm. The holes are made by one of the two routes below, from the food side inward. Then comes the finish sequence below, during which the ledge ring and the sleeve are welded in.

**The drain slope and the drip dish, in numbers** (est., from the CAD geometry; liquid grease).
- The flange's corner trough against the drum wall holds about **5 cm³** before liquid reaches the top of the cone. It is a closed ring: when the lid tilts, the grease runs round to the low side and stays in the basket, except that on the high side, beyond about 2.4° of tilt, the flange slopes inward and what is there runs toward the cone.
- The drip dish holds about **6 cm³** before liquid reaches the lowest holes when the lid is level, but only about 2 cm³ at 1° of tilt, **0.8 cm³ at 2°**, 0.4 cm³ at 3° and almost nothing beyond 5° (lead 12.4 item 9 quotes the same 6 and 0.8 cm³). Beyond that, liquid grease runs out through the lowest holes on the low side, down the outside of the cone and off the bottom of the dish (3.3).
- **The mesh does not wick any more.** Cooking oil climbs open 40-mesh cloth by capillary action, about 30 mm by a simple estimate, so an open mesh edge in a pool would carry oil past the 1 mm margin of the holes. The sleeve's lower edge is therefore a solid welded band, and the open mesh starts 1.0 mm above the dish floor, level with the holes' margin (lead 12.4 item 7). A level dish fills to about 5 cm³ before liquid touches open mesh (calc).
- How much grease drips per cook is not known. **Rev A weighs what collects in the dish per cook**; if it is more than about 1 cm³, the dish gets concentric beads or a retaining mesh before the tool is cut (lead 12.4 item 9). A4 weighs the dish, flange and cartridge after an 8-minute sear, and F3 after each of 25 cooks. In the simulation the middle of the filter takes the most flow (face flow up to 1.42 times the mean at the centre, lead 12.3 item 9), so it may load, and drip onto the dish, first.

**The two perforation routes and their limits** (lead 12.3 item 12). The quote asks for both; the choice is made on quotes and samples; the costed baseline stays "cut after forming", the dearer one. Either route cuts or pierces from the food side inward (lead 12.4 item 8). Their prices are in 6.0.

How to read this table: each route, how it is done, and what can go wrong.

| Route | How | Price against the costed route | What can go wrong |
|---|---|---|---|
| **A. Holes cut after forming (costed baseline)** | Fibre laser on a rotary or 5-axis head with a scanner, about 0.1 s a hole, about 87 s a basket, aimed from the outside of the cone | The baseline | Holes true on the cone. Laser dross and recast collect on the exit side, which is the inside: within the 0.15 mm raised edge the ruling accepts there. A plain 5-axis head without a scanner is about 0.2 s a hole, and dearer |
| **B1. Flat blank perforated before forming**, flat-bed laser (fly-cutting, about 0.04 s a hole), then drawn | Cut from the face that becomes the outside | Cheaper, no extra tooling | The holes run to within about 1 mm of two bends and the webs are 0.5 mm: holes near the bends stretch into ovals and webs may crack; open area changes with the forming strain |
| **B2. Flat blank perforated by a 717-pin die**, then drawn | Punched from the face that becomes the outside, so the burr is on the inside | Cheapest at volume, with a die to pay for | As B1; how cheap strainers are made |
| C. Cam (wedge) pierce die after forming | Indexed sectors, punches normal to the cone, from the outside | Cheaper per piece, a costly die | Holes true; a long, costly die build; pays back only at high volume |
| D. Three pieces (drum and flange, a cone rolled from perforated coil, a dish) | Two laser seams | Cheaper per piece, small tooling | Not recommended: two seams and crevices in the grease path of a dishwasher part |

**Limits for either route** (lead 12.3 item 12, 12.4 item 8), checked on every sample and then by lot:
- **open area 12.0 cm² or more after forming** (12.67 cm² as drawn); measure by counting and sizing the holes from a camera image of the finished cone;
- **no hole longer than 2.0 mm** in any direction (a 1.5 mm hole may stretch by a third at most);
- **no burr on the food side.** The food side is the outside of the cone, which faces the pan: smooth and free of burr. A raised edge of up to 0.15 mm on the inside is accepted; it helps to keep an oil film from weeping through a hole (lead 12.4 item 8).

**Finish order** (lead 9.8): bead-blast, weld, electropolish, passivate.
1. Glass-bead blast the formed, perforated basket (not steel shot: iron contamination).
2. Weld in the ledge ring (laser-stitched, flat to its sealing face) and the sleeve (continuous seams, below).
3. Electropolish. It smooths the surface so grease releases in the dishwasher (K09 §5.3), and rounds hole edges. It brightens the bead-blasted look: approve the look on a sample.
4. Passivate (ASTM A967, citric).
5. Rinse and dry thoroughly. Electrolyte and acid can hide between the two mesh layers and between the mesh and the cone: rinse with flowing water through the cone and dry warm, or the crevice stains (est.; ask the finisher how they rinse woven-mesh assemblies).

**The flame-trap sleeve and how it is fixed** (lead 12.4 item 7).
- Two layers of 40 × 40 mesh, 0.18 mm wire, 0.455 mm opening, about 51 % open per layer (calc). Mesh face 28.7 cm² over the whole sleeve, 25.98 cm² of it open above the solid band [CAD V4].
- One formed ring: a developed sector of the cone, rolled to the 38° cone and seam-welded. The cone develops into an annular sector of radii about 52.0 and 63.5 mm over about 284° (calc), plus the overlap.
- **It stays fixed in the basket.** A loose flame trap could be left out, and the cartridge interlock cannot tell.
- **Both edges get a continuous seam weld, not tacks.** The lower seam is a solid band (the mesh edge crushed and welded), so that no open mesh lies within 1.0 mm of the dish floor. The seams fuse the cut edges: no loose wire end, and no open edge through which grease can wick into the mesh or creep between the mesh and the sheet. `BOM_and_cost.md` now costs two laser seams of about 314 and 258 mm, about 31 s on the basket's rotary fixture.
- A lab checks edges with a sharp-edge tester (K11 audit): no free wire end anywhere a hand or food can reach.
- **The test that checks it** (lead 12.4 item 7, in the cleaning series): 5 cm³ of cooking oil in the dish, lid level, 30 minutes hot, then no oil on the outside of the cone; and the cone's pressure drop and the basket's weight before and after dishwasher cycles (3.4).
- Prototype: the hand-built sleeve uses the mesh closest to production that the shopping list allows (RA-31: 0.165 mm wire, about 0.47 mm opening, about 55 % open; 0.18 mm wire is the exact match if a seller lists it; lead 12.5 item 13). Say which cloth was used wherever the cone's pressure is reported (4.6).

**How the basket is held, and the ledge joint G10** (lead 12.6 item 13, 12.4 items 10 and 11; CAD V4 as released).
- **The cartridge is the carrier.** Three ears on its chimney run in three L-slots in the hub well; a 20° turn locks it.
- **The basket hangs on the cartridge.** Its hem (inner r 73.30) snaps over the cartridge's G5 bead (outer r 73.62): 0.32 mm of radial interference, a soft snap that you pull apart by hand over the sink. CAD checks that the hem stops the bead and that the pair comes free once the bead is past it.
- **The basket turns the cartridge.** Three notches 1.3 mm wide in the hem, at 30, 150 and 270°, sit over three ribs 1.0 mm wide on the cap skirt (0.15 mm clearance each side), so turning the basket turns the cartridge in both directions.
- **The ledge joint G10.** The frame's bottom flange sits on the ledge ring's 2.0 mm land with 0.05 mm of gap as drawn. It is a flame-quenching joint, not a gas-tight one: a gap under 0.5 mm over a land of 2 mm or more (lead 12.4 item 11). A small leak there does not hurt filtration, because that air still passes through the pack. G5 and G10 are two barriers in series: only dome air that passes both bypasses the perforated cone and the mesh, and it is still filtered.
- **What presses the frame onto the ledge.** The 12 ribs on the cap's nozzle lip are the only hard stop against the glass; the ledge seal gives the preload and must take up 1.5 mm of travel for glass waviness (lead 12.4 item 10). A plain plastic-on-steel contact cannot give that travel, so a small compliant lip on the frame's bottom edge is expected; `BOM_and_cost.md` carries it as an allowance in the 2K seal tool.
- **Still to be detailed** (tracked open items, section 9; lead 12.6 item 13): the ramp that brings the 12 ribs onto the glass in the last 5° of the turn, the end-of-turn detent, and the 1.5 mm of spring travel. These are detail design for the tooling phase; they do not change the air path, the heights or the masses reported.
- The snap-on and pull-off forces and the G10 contact (proposed: a 0.1 mm feeler does not enter between frame and ledge anywhere; the rule is a gap under 0.5 mm) are set at the pilot. U1 checks the pull-off with greasy fingers.

A control build of the D3 basket is not in the baseline plan (lead 12.3 item 15); it remains an option at about $45.

### 2.2 The cartridge

**What it is, in plain words.** The replaceable filter. A flat, round, pleated filter disc (folded glass-fibre paper between two thin plastic scrims) potted into a plastic ring, under an orange cap whose central tube (the **chimney**) holds a block of carbon honeycomb. Air goes up through it. You never wash it; you change it about every 30 cooks (an estimate, range 19 to 37, carried from the D3 loading model; test F3 decides; lead 12.5 item 9).

How to read this table: one row per piece of the cartridge, with its size as built and the point to watch.

| Piece | Size as built [CAD V4] | Point to watch |
|---|---|---|
| Frame (8b) | Ø146 (r 72.0 to 73.0), z −21 to −31, PP-GF30; a 1.0 mm bottom flange from r 66 carries the pleat ends and sits on the basket's 2.0 mm ledge land (G10); two comb ribs (1.4 mm wide, 1.0 mm deep) run across the pleats under the pack at ±30 mm; 6.9 g | The comb ribs are the lowest point of the cartridge, 3.65 mm above the flange top. Combs on the dirty face only (Issue 10). Flame-retardant or metal: open (lead 9.8). The bottom edge is a sealing face (5.2) |
| Pleat pack (8c) | Straight parallel pleats, field Ø138 (r 69), 10 mm deep (z −21 to −31), 2.5 mm pitch, about 55 pleats, mouths about 1.4 mm; **about 0.10 m² active, 0.108 m² before potting** (CAD 1,082 cm²; the 1-D model takes 0.102 m² after a 1.5 mm potting band and the comb teeth, range 0.093 to 0.107 m²; lead 12.4 item 6); 18.0 g | Media velocity at Medium about 3.9 cm/s on the active area (room-air basis), 5.0 cm/s on the hot gas [model D4]. Up-flow: the dirty face is the underside. The simulated face flow is 0.71 to 1.42 times the mean, highest at the centre; the 15 % uniformity criterion is withdrawn and test F3 inspects the loading pattern (lead 12.3 item 9). The media takes about 42 % of the fan's pressure: lower-resistance media from the Gate 0 rig is the first lever if the measured noise is too high (lead 12.4 item 3) |
| Potting (8d, seal G9) | A 0.9 mm ring between the pleat field and the frame wall, full 10 mm depth; also joins the frame to the cap skirt; 3.9 g | The factory dirty-to-clean seal. Straight pleats cut round meet the circle at every angle: every cut pleat end must be sealed (Issue 14). A 0.9 mm gap is narrow for dispensing: ask the filter maker for its minimum gap and a low-viscosity grade that wets every pleat end (Issue 13) |
| Cap (8a) | One moulding with the chimney. Top: a cone from (r 42, z −13.5) to (r 74, z −17.9), raised to z −12.7 inside r 40, wall 1.2 mm; it is the air-wash slot floor. The nut's six posts at r 58 stand **0.4 mm clear** of it. Skirt r 72.0 to 73.2 down to z −21, with the G5 bead outside and **three key ribs** (1.0 mm wide, at 30, 150 and 270°) above the bead. **Nozzle lip** at r 76: lip crest at z −16.54 (r 75.5), 2.0 mm below the glass. **12 ribs**, 1.0 mm wide, r 72.5 to 76, 2.04 mm tall at the lip, touching the glass; net nozzle 9.25 cm², about 4.3 m/s at Medium. Flared chimney mouth underneath: 15.0 cm² at r 33. Cap 21.4 g | The ribs set the nozzle and are **the only hard stop on the glass** (lead 12.4 item 10), so glass tolerance does not change the gap. See "Ribs and glass" below |
| Chimney | r 33.5 to 35.0 (Ø70.0 against the Ø70.4 well bore), z −13.75 to +8.25; three bayonet ears (r 36, 8° wide) into L-slots in the well (20° turn); G4 lip at z +1 to +2 with 0.4 mm interference; three magnet pockets in the rim; 7.9 g | Draft and moulding tolerance on two glass-filled parts can use the 0.4 mm clearance (Issue 20). The pocket walls beside each magnet are 0.25 mm: insert-mould the magnets, or give each pocket a lug on its outer face |
| Carbon plug (8e) | Ø66 × 22 mm, 200 cpsi, z −13.75 to +8.25 (raised 1.75 mm to open the clean-plenum entry to 15.0 cm²); face 34.2 cm²; 26.0 g | Only 1.25 mm below the fan guard, against 3 mm asked (lead 12.2 item 9; tracked). Water-resistant grade; perimeter sealed to the chimney with the potting silicone; no loose fines |
| Seals G4, G5 (8f), and the G10 face | LSR, not TPE (lead 9.8). G10 is the frame's bottom face on the ledge (2.1), with a compliant lip expected for the 1.5 mm spring travel | LSR does not bond to PP and LSR moulds run hot: two-shot or separate rings is open (Issue 8) |
| Magnets (8g) | **Three** N42SH blocks, 2 × 1 × 2 mm, as CAD draws them (lead 12.7 item 5 settles the size; the 2.0 mm height gives the field margin), at 49, 169 and 289° in the chimney rim, one under the Hall switch in each of the three locking positions; the Hall element sits 3.53 mm above a magnet's top face; 0.09 g for the three | Mechanically captured or insert-moulded, never glued alone (K11 §12.8). Field margin about 1.2 to 2 times the switch's operate point by a dipole estimate: measure it on Rev A (RA-62; `electronics.md` Issue 41; lead 12.6 item 10). Counted once, in the cartridge (Issue 32) |

**Ribs and glass over many fittings** (lead 12.4 item 10). The cartridge comes out at every cook, because the basket goes in the dishwasher. One cartridge is therefore fitted about 30 times (an estimate, like its life), and the glass sees one fitting per cook for the life of the lid: roughly 470 fittings over three years at three cooks a week (est.).
- **What sets the cartridge against the glass.** The 12 ribs on the nozzle lip are the only hard stop; they set the 2.0 mm nozzle. The nut's posts at r 58 keep 0.4 mm of clearance. The ledge seal under the frame gives the preload and takes up 1.5 mm of travel for glass waviness (0.5 to 1 mm near a large hole, K12).
- **How they arrive.** The pair is pushed up until the chimney's ears enter the L-slots, then turned 20°. The bayonet ramp brings the ribs onto the glass only in the last 5° of the turn (about 7 mm of arc at r 76, calc), and the rib tips are rounded (about R0.3 to 0.5, with a resin-rich skin from the gate and fibre orientation along the rib). The ramp and the detent at the end of the turn are still to be drawn (2.1).
- **Where they touch.** The 12 ribs are 30° apart and the three ears are 120° apart, so the ribs land on the same 12 spots of the glass every time. Those spots are at r 72.5 to 76 on the inner face, outside the 20 mm frit band (which ends at r 66): visible from above, beyond the drum.
- **What they do to each other.** PP-GF30 is far softer than glass, so the ribs wear, not the glass, as long as the contact is clean. As the rib tips wear, the glass fibres in them are exposed; glass fibre is about as hard as the soda-lime glass, and grit caught between rib and glass (salt, sugar, burnt food, dust) is harder still. The likely result over hundreds of fittings is 12 short, faint scuff arcs on the inner glass and a light plastic smear that the dishwasher removes (est.; not measured). A scuff in the compressed surface layer of tempered glass is cosmetic; a deep scratch is a possible starting point for a crack under thermal shock.
- **The ribs renew with every cartridge**, so rib wear never adds up beyond about 30 fittings.
- **The test** (lead 12.4 item 10): 500 fittings on a glass sample, with a pinch of table salt on the contact ring (proposed), then a look for marks visible at arm's length. If the glass-filled ribs mark the glass, the rib tips get a softer insert. The glass RFQ (6.1) asks for the waviness at r 76.

**The ledge seal** is the joint G10, described with the basket hold in 2.1.

**Cost and tooling:** 6.0 (BOM line 8, the cartridge family tool and the 2K seal tool).

### 2.3 The drum of the power puck

**What it is, in plain words.** The Ø123 × 27 mm body of the power puck, which holds the fan. It is two mouldings: the **lower drum** (the floor the fan sits over, with a small pocket for the cartridge sensor; the skirt down to the bottom edge; the bellmouth that feeds the fan; and the lower lip of the outlet seam) and the **cap band** (the top skin with its rounded edge and the aluminium plate moulded into its centre, the seam's upper wall, the motor mount and four thin struts that bridge the seam, one of them hollow). The fresh air enters under its bottom edge; the clean air leaves through the seam near its top.

**The seam** [CAD V4; lead 12.1 item 1, 12.2 item 9, 12.6 item 7]. On the drum face from z +18.45 to +23.0 (4.55 mm); a passage 6.5 mm long, inclined **30° upward**, 3.72 mm wide measured square to the flow; **13.43 cm² net** of the four struts (13.4 cm² in lead 12.6 item 7; allowed 13.0 to 14.0 cm²), 13.20 cm² at the section of the exhaust sensor's bead. The struts are recessed 2 mm from the face at 23 / 107 / 197 / 289° (unevenly spaced, against tonal noise) and **stand straight in the mould-pull direction**: three are 1.2 mm wide, and the **service strut** at 289° is 2.5 mm wide and hollow, with a 2.0 × 0.4 mm slot for the tail (lead 12.6 item 7, 12.7 item 5).

**The seam angle and its tolerance: 30°, −3° / +3°.** In the exterior simulation the outside air can settle into an "escaped" pattern (the warm jet rises away) or a "captured" pattern (it curls down and the inlet swallows about 82 % of it). At 30° the captured pattern did not survive in any case run; 25° fell back once at switch-on, 15° stayed captured. So the low side of the tolerance is the one that matters. What sets the angle in production:
- the mould geometry, which is exact;
- warp of the lower drum's free top edge: the lip is the rim of a Ø123 glass-filled cup, whose fibres lie round the rim; glass-filled resins shrink less along the flow than across it (0.2 to 0.3 % against 0.5 to 0.8 % for glass-filled PPS, K09 §4; glass-filled PBT is similar in kind [recalled]), so the lip shelf can tilt;
- how the cap band seats on the lower drum, which sets the passage width (3.72 mm) and with it the net area.

What to specify (proposed): a hard axial stop between the two mouldings, so that the passage width holds ±0.15 mm (about ±4 % of the area), and ribs or the deck ring to keep the lip edge round and flat. Measure the angle and width at eight positions on first articles (profile projector or a CT scan), and the net area against 13.0 to 14.0 cm². The moulder is asked what it can hold (6.5).

**The sharp lower lip** (lead 12.1 item 1, 12.4 item 15). A 1.5 mm wall normal to the passage, **outer edge radius 0.2 mm or less** (the drawing value), no chamfer or round on the drum face below the seam (CAD V4 draws radius 0). The solid material at the edge is a 60° wedge: the passage floor rises outward at 30° and the drum face below it is vertical. A sharp edge makes the jet leave cleanly instead of bending down round a rounded lip.
- **It may relax to 0.5 mm.** Rev B compares machined (not printed) seam inserts with 0.2 mm and 0.5 mm edges (RB-32). If the 0.5 mm edge still keeps the exhaust out of the inlet, the drawing relaxes to 0.5 mm: less chipping and easier moulding (lead 12.4 item 15). The drum RFQ asks for both (6.5).
- **Moulding.** Put the lip edge on the parting line between the two mould halves, where an edge comes out sharp with no machined radius (`BOM_and_cost.md` 4.1); no slide is needed if the drum face carries about 1° of draft for its texture. The risks are flash and fill:
  - flash on the parting line is a burr on the lip: proposed limit 0.05 mm;
  - glass fibre wears the shut-off edge, so the flash grows over the tool's life: make the lip shut-off a hardened, replaceable insert and inspect it at set shot counts;
  - the lip fills last if the gate is far from it: vent it, or it fills rounded or burnt.
- **Handling.** The edge stands proud on the face of the drum, 18 mm above the counter when the puck stands on its hooks. A knock from a pan handle or a utensil, or a drop on its side (S4 drops it three times from 0.9 m), can chip it. Glass-filled PBT is brittle at a sharp edge.
- **What a chip means.** Cosmetically, the graphite colour is moulded in, so a chip shows less than on a painted part (lead 12.3 item 11). For the airflow, a local chip rounds the lip over a few millimetres of the circumference. The axisymmetric simulation cannot show the effect of a local defect; it is probably small (est.). Wear that rounds the whole lip could matter more. Inspect the lip after the S4 drops and repeat A7 on a dropped puck (proposed).
- **Touch.** A sharp plastic edge at the face: the test lab is asked about its sharp-edge check at the design review (lead 12.4 item 15; section 7 row 2). Wipe along the seam, not across it (3.5).

**The strut ends** (lead 12.3 item 10). The four struts stand straight in the mould-pull direction (CAD V4), so the cap band needs no lifters; the blade the air meets is unchanged. `BOM_and_cost.md`'s final reconcile has taken the lifters out of the tool. With the fine texture of the next paragraph the vertical faces need about 1° of draft (K14 §3.4 rule); ask the moulder.

**The service strut, the tail and the sensor pockets** (lead 12.6 items 7 and 8; CAD V4).
- **Service strut** at 289°: 2.5 mm thick, with a vertical 2.0 × 0.4 mm slot for the tail; its side walls are 0.25 mm. That is a moulding risk: a moulder may ask for 0.4 mm walls, which makes the strut 2.8 mm and takes a little more of the seam (ask, 6.5). One core pin forms the slot.
- **Tail grooves:** 2.0 × 0.3 mm in the deck top (under the lower felt) and 2.0 × 0.5 mm in the underside of the cap band's skin (leaving 1.0 mm of skin), both potted flush; the tail rises through a 2.0 × 0.4 mm slot in the skin at r 21.5 to the fan board's tongue.
- **Hall pocket** in the deck's inner flange at 289°, r 34.25: 1.4 × 1.1 mm, 0.55 mm deep, 0.45 mm of floor left above the gap over the guard; the switch is potted in it.
- **Exhaust sensor:** a Ø1.2 glass bead hanging from the seam roof at 295° (r 56.6, z 19.44), its two leads up through a Ø0.7 hole into the cap band's cavity, where they join the tail.
- **Plate insert:** the fan board's aluminium plate (2.4) is moulded flush into the centre of the skin (z 25.5 to 27.0), with the PBT motor boss moulded onto its underside and a Ø2.6 lead hole, potted after the motor leads pass.

**Colour and texture** (lead 12.3 item 11). "Matte black" in lead 12.1 means dark and not glossy. Baseline: the graphite body colour moulded in, with a fine matte texture on the passage walls and the struts; **no paint and no second shot**. `BOM_and_cost.md`'s final reconcile has removed the masked spray and its masking fixtures; a light body colour would bring them back (its cost risks). CAD V4 models the texture as a 0.1 mm layer on the passage walls (counted in the net area), and spec 4.1 now describes one shot in the body colour. The outer drum face keeps VDI 24 to 27; the passage gets a finer texture (proposed VDI 18 to 21), which changes the wall roughness of the passage negligibly (est.).

**Materials and mass.** Lower drum PBT-GF30 V-0 non-PFAS (PPS-GF40 if A3 or S2 require it), 37.3 g, with 3 bayonet hooks in black PPS (1.0 g). Cap band PBT-GF20 V-0 non-PFAS, 28.1 g with the struts and the seam walls, plus the 5.1 g aluminium plate. Graphite colour with carbon black: PAH ≤ 1 mg/kg on these skin-contact parts (1.4). Prices and tools: 6.0.

### 2.4 The fan board, the flexes and the heat shield

**What they are, in plain words.** The electronics that make heat while the fan runs (the converter that raises the battery voltage to 5 V for the fan, and the motor driver) sit on a small round board at the foot of the neck: the **fan board**. It lies on an aluminium disc moulded into the top of the drum (the **plate**), which passes its heat down into the fan chamber, where the moving air takes it away. A reflective film across the neck (the **heat shield**) and a bright ring under the grip head keep that heat, and the warm drum top's, out of the battery. A short flexible circuit (the **main flex**) runs down the neck from the head board to the fan board and carries the battery current (up to 2.6 A). The **battery-rail switch** at the head end of the main flex is the fan's supply switch: with it off, the main flex and the fan board carry no supply at all (lead 12.1 item 5 (a)). A thin second flex (the **tail**) brings the cartridge sensor's and the exhaust sensor's signals from the drum to the fan board. A board on the outer deck, as the first D4 draft had it, cannot be wired: the wheel's back plate runs 0.3 to 1.2 mm under the drum's top skin and the seam goes all the way round (lead 12.6).

**Fan board (part 19, on the plate of part 10)** (`docs/electronics.md` B1, B2.4, B2.5, B6; lead 12.6 item 1; CAD V4):
- **Where:** a Ø33 disc (r 1.5 to 16.5) with a tongue to r 22 at 289° for the tail's pads, on a 0.2 mm insulating gap pad on the plate. Board z 27.20 to 28.00; parts 3.0 mm high at most (top z 31.0); 1.2 mm from the USB-C body; about 7.8 mm free above the parts to the cell pack.
- **Carries:** the TPS61022 5 V boost with its 1 µH inductor and capacitors, the motor driver (DRV10964 class), the 20 mΩ shunt and current-sense amplifier, the pads for the tail (Hall switch and exhaust sensor), the pads for the three motor leads beside its Ø3.0 centre hole, and **the fire thermostat**: a 150 °C strip bimetal in series between the boost output and the driver, lying in a cut-out of the board with its can on the plate through a thin layer of thermal paste (or a 0.1 mm insulating pad if the can is live), on the side away from the boost IC and inductor, 8 mm or more from them, its pads on separate copper (CAD draws it 20 × 7.3 × 3.8 mm at x −10 to +10, y +4.5 to +11.8, z 27.10 to 30.90, on a 0.1 mm insulating interface; its end tabs solder to the board). That drawn envelope is the largest allowed: the part specified is 15 to 20 × 5 to 7.3 × 2.5 to 3.8 mm (lead 12.7 item 5). No power or thermostat loop crosses the seam (lead 12.6 item 8). The Hall switch is not on this board: it is in the deck flange.
- **What the fire thermostat can and cannot do** (lead 12.6 item 8, final wording). It senses the plate, which follows the gas in the fan chamber within about one to two minutes, so it is a slow backup, independent of the firmware, and it senses the same mixed gas as the exhaust sensor. The firmware's fire stop on the exhaust sensor is the only fast cut (fan stopped within 3 s of a flare). Trip 150 ± 5 °C, set from measurement; it must open within 3 minutes of a sustained 250 °C exhaust (test S3). **Fallback**, if the tests or the test lab want the backup to sense the gas directly: a thermostat on the collector floor after the wheel, with its loop through a second hollow strut (net seam area 13.38 cm²). The prototypes keep a thermostat on the guard in the taller Rev A drum and try the plate position in Rev B; tests A10 and S3 time both (4.6).
- **Plate:** aluminium 6061 or 1050, Ø40 × 1.5, anodised (it must not conduct), knurled edge, insert-moulded flush as the centre of the cap band's skin (CAD variant C2), with a Ø2.6 hole for the motor leads (potted). Its underside (1,257 mm²) faces the 1.1 to 1.2 mm gap over the spinning wheel's back plate, which runs at about the exhaust temperature; the gap carries 31 to 60 W/m²K (est.). 5.1 g; +2.4 g net against the PBT it replaces.
- **Temperatures and heat** (est., `electronics.md` B6, with the 1-D model's exhausts): the plate runs at **79 °C at Medium, 83 °C at Low, 84 °C at High and 92 °C at the 8 W limit** (pessimistic 84 / 86 / 97 / 108 °C); at a hot-lid wake after a fan-off soak it starts at 110 to 120 °C. The board's own heat is 0.38 to 0.55 W at Medium, 1.1 to 1.5 W at High and 1.5 to 2.0 W at the 8 W limit.
- **So every part must run at 125 °C ambient and survive 120 °C unpowered** (lead 12.1 item 5 (c), 12.6 item 10): inductor rated 150 °C (AEC-Q200) or at least 125 °C; X7S or X8R capacitors; a -Q1 current-sense amplifier; junctions rated 150 °C. **Not confirmed:** the TPS61022 has no known automotive grade. The 25 K/W path from the boost converter to the plate is a design target, checked on the first board with thermocouples on the plate and the IC case (B8 step 5a; lead 12.6 item 10).
- **Board and coating:** high-Tg FR-4 (Tg 170 °C or more), 2 layers, 0.8 mm, ENIG, SAC305; **silicone conformal coat rated 150 °C or more, not acrylic**, and not fluorinated (1.5 rule 1).
- **Sealing:** the fan board sits in the still air of the neck, on the dry side of the cap band's skin. The skin, its plate insert, the potted motor-lead hole and the potted tail slot are the barrier against damp drum air (the exhaust has a dew point of about 47 °C at Medium [CFD coupled; the 1-D model gives the same]). The heat shield is not a seal. The neck's joints to the skin and to the head are part of the puck's IPX4 seal G8 (spec 7.4).
- **Layout:** the exhaust sensor is about 35 mm from the board, so the old 5 to 10 mm rule between the boost and the sensor is met by placement. Keep the boost's hot loop within a few millimetres, with thermal vias into the bottom copper that sits on the plate.
- **Mass:** board 1.05 g, parts 1.1 g, gap pad 0.24 g, thermostat 1.0 g, plate 5.1 g [CAD V4].

**Heat shield and bright ring (part 11)** (`electronics.md` B6; lead 12.6 items 2 and 3):
- **Why a film:** the 11.5 mm column of air in the Ø47 neck bore does not convect, so radiation is its larger heat path; a reflective film cuts it from about 0.010 to 0.0004 W/K. A foam disc would conduct more than the still air it replaces.
- **Shield:** polyimide film 25 to 50 µm, aluminised on both sides (emissivity 0.05 or less), rated 200 °C or more, on a thin PPS-GF30 ring that snaps into a 0.3 mm deep, 1.1 mm wide groove in the neck bore at z 35.0 to 36.1 (CAD draws the ring r 21.5 to 23.75, OD 47.5, so that it reaches the groove; `electronics.md` gives 46.5). A slot for the main flex (13 × 1.5 mm at −y) and a notch for the USB-C socket's tail (+y), gaps 0.5 mm or less. 0.6 g. It must be on the main flex before the board set goes into the neck (4.4; Issue 35).
- **Bright ring:** a low-emissivity bright metallic finish (emissivity 0.1 or less: aluminised film or a metallised coating) on the head's underside, r 25 to 35, as CAD draws it (lead 12.7 item 5). It cuts the radiation from the 62 to 70 °C drum top onto the head and is worth about 1.3 to 1.5 K on the cell. **Accepted for styling** (lead 12.6 item 3): it is seen only from below and reads as a thin bright line. It is where fingers rest when you lift by the neck: wipe only, no abrasive pad (3.5).

**Main flex (part 17)** (`docs/electronics.md` B6):
- **Geometry:** 12 mm wide, adhesiveless polyimide, down the −y side of the neck, opposite the USB-C; a straight drop is about 20 mm, and one S-fold makes it about 30 mm, which cuts the copper's heat conduction into the head by about a third.
- **Conductors:** the switched battery rail (VBAT_SW) and its ground return at **2.5 mm wide in 1 oz copper** for up to 2.6 A; FAN_EN, Hall supply and output, exhaust NTC, PWM, speed (FG) and fan current at 0.2 mm. Loop resistance about 13.4 mΩ: 35 mV and 0.09 W at 2.6 A, 11 mW at Medium (est.).
- **Static bend only:** the puck, neck and head come off as one unit, so the flex never flexes in use. Bend radius 1 to 2 mm or more onto the solder pads.
- **Soldered at both ends.** The Ø33 fan board passes through the Ø47 neck bore, so the head board, the main flex and the fan board go in as one soldered set, lowered through the neck onto the plate before the head is closed (lead 12.6 item 1). The joint never needs to be undone in service. No connector, so no contact resistance and no ZIF limit.
- **The solder joints** (proposed, for the electronics assembler): hot-bar (pulse-heat) soldering of the flex onto pads on each board, with a stiffener and a strain relief beside the joint. The fan-board end sits at 79 to 92 °C running and 110 to 120 °C at a hot wake: ask for a thermal-cycling qualification of the joint (proposed: −20 to 125 °C, 500 cycles) and 100 % inspection.

**Tail (part 17)** (lead 12.6 items 7 and 8; `electronics.md` B6):
- **What:** one adhesiveless polyimide flex, signals only, about 80 mm long and 1.8 mm wide, 0.1 mm thick: three traces for the Hall switch (VDD, OUT, GND) from the flange pocket, joined in the cap band's cavity by the exhaust sensor's two leads. Five traces in all; no power and no thermostat loop cross the seam.
- **Route:** out of the flange pocket at 289°; along the potted deck groove under the lower felt; up the service strut's slot; through the roof of the seam into the cap band's cavity, where the sensor's leads join it; along the potted groove in the skin's underside to r 21.5; up through the skin slot to the fan board's tongue.
- **Materials:** it sees the exhaust (about 80 °C) and a 120 °C soak: adhesiveless polyimide and a potting compound rated 150 °C or more.
- **Its joints** at the Hall pocket, in the cap band's cavity and on the fan board, and the thermostat's joints on the fan board, cycle with every cook: they are in the joint qualification above.

**If a conductor breaks, the fan stops safely** (`electronics.md` B4): FAN_EN open, and the fan board's pull-downs hold the boost and driver off; Hall output or supply open anywhere along the tail or the main flex, and the interlock reads "no cartridge"; VBAT_SW or ground open, and the boost has no input and the MCU sees a stall. The fire thermostat opens +5V_FAN to +5V_MOTOR on the fan board itself. A short of VBAT_SW to ground with the switch on is caught by the pack protection (5 A or more) and the 5 A fuse.

**Battery-rail switch (on the head board, part 16).** A P-MOSFET of 10 mΩ or less at −2.5 V gate drive, 20 V or more, 6 A or more continuous, with soft start: the rail rises over about 1 ms, so the inrush into the fan board's capacitors does not trip the pack protection (`electronics.md` B2.4; tested at the end of line, 4.5).

**Motor leads (part 14)** (`electronics.md` B6, Issue 42): three 26 AWG leads with polyimide (or PTFE) insulation rated 200 °C, straight up from the stator through a hollow stator stem (bore about Ø2), through the potted Ø2.6 hole in the plate into the board's centre hole, soldered to pads beside it. The fan maker is asked for the hollow stem; the fallback is a slot in the PBT motor boss inside r 6, where nothing rotates over the leads (lead 12.6 items 1 and 10).

**An option recorded, not adopted** (lead 12.6 item 11; `electronics.md` B9): a motor with its driver built in and wound for the cell voltage, so there is no boost converter and no fan board. The fan maker's quote request asks for it.

**Cost:** BOM lines 16 (both boards) and 17 (flexes, sensors, thermostat, small parts), the plate in line 10 and the shield and bright ring in line 11: 6.0.

### 2.5 Rim, trim band, glass and gaskets

**Rim (part 2).**
- **One seat plane.** All four seats (r 128 / 139 / 149 / 158 for 10 / 11 / 12 / 12.5 in pans) lie at z −73, so the lid stands 133 mm above the rim of every pan (lead 10.2 item 1, 11.1). To reach the plane, **the 10 in seal fin is extended about 7 mm**: outer face r 131, about 13 mm tall, tapered from 2.4 mm at the root to 1.2 mm at the foot, so that it is not floppy. Rim mass 107.7 g [CAD V4].
- **Material: platinum-cure silicone, 55 Shore A, heat-stabilised (≥ 250 °C intermittent), post-cured.** The rim may be compression moulded (a high-consistency silicone, HCR, the costed route with a soft-steel tool); "liquid silicone rubber" in lead 9.8 applies to the small seals. The rim RFQ asks for both processes (lead 12.4 item 12). An LSR injection tool for a ring this size is recalled at $15k to 40k [recalled K10, LOW], which the cost model does not carry; that is a reason to prefer compression moulding unless the quotes say otherwise.
- **What the longer fin means.**
  - In a compression mould the fin tip fills last, where trapped air leaves voids: vent it off the contact line.
  - The fin hangs under the glass, closed at the top, so it is a water trap in the dishwasher: the dome must stand on its edge in the rack so that the fin drains (3.2).
  - A 13 mm fin can fold when the lid is pushed onto a 10 in pan off-centre, or set down on a counter; U1 checks it on real 10 in pans.
- **Rim temperature:** the silicone reaches about 154 °C where it sits on the 180 °C pan wall of the model, about 181 °C over a 260 °C pan [CFD coupled], and 150 to 250 °C is possible on gas (est.). Thin on a very hot pan and on gas: A3 logs it.

**Trim band (part 2a)** (lead 12.3 item 6, 12.4 item 13).
- **As built:** a flat 304 ring 0.3 × 5 mm at r 157.4 to 162.4, about 12 g. How it is made: a 5 mm ring is rolled edgewise from strip, butt-welded, flattened and brushed (`BOM_and_cost.md` line 2a). Rolling a 5 mm strip edgewise to r 160 strains its edges by about ±1.6 % (calc), easy for 304, but a thin strip rolled on its edge wants to dish, hence the flattening step; ask for its flatness.
- **How it is held (lead 12.4 item 13): inlaid in a groove of the rim, with both steel edges covered by silicone lips**, so that no steel edge is exposed; snapped in, or insert-moulded in the rim tool. No adhesive. This replaces the rolled edge over a moulded bead of the first D4 draft. CAD V4 still draws the band flat on the 1.1 mm brim; the groove and lips are to be drawn (they are rim-tool geometry and add little mass, est.).
- **Hot and cold:** the silicone grows far more than the steel when hot (about 2.5 % more per 100 K, calc from K09 §6) and takes a compression set at 200 °C. Hot, the lips squeeze the band's edges; cold after ageing, they can shrink away from it. Specify the lips' cold grip on the band (proposed: 0.2 to 0.3 mm of interference on each edge) and test the hold after heat ageing at 200 °C (S4).
- **Water:** a groove can hold dishwater under the band. The lips should close it at both edges; check for trapped water and tea staining after 300 dishwasher cycles (S4).
- **Heat:** the band lies right over the 12.5 in seat (r 158), so on a 12.5 in pan it runs close to the pan-rim temperature (1.3). It is hot metal: never a grip.
- **If the founder drops it:** the all-silicone rim remains the alternative, 10 g lighter (lead 12.4 item 13); its brim needs its own stiffness (Issue 16).

**Glass (part 1)** (lead 8.2, 12.4 item 14).
- Ø280, spherical R 172 (edge 66 mm below the hole edge; a stock high-dome form with 62 to 68 mm rise is acceptable if the food room holds), Ø92 hole, tempered soda-lime. Frit: 20 mm band at the hole (r 46 to 66) and 8 mm at the edge, outer face only.
- **3.0 mm only.** 3.2 mm is not pre-approved: as built, with the fan electronics, thicker gaskets and the trim detail, the lid would be about 1,126 to 1,133 g with 3.2 mm glass, over the 1,120 g limit (lead 12.4 item 14). With CAD at 1,094.7 g, 3.2 mm glass (+36 g) would come to about 1,131 g before the thicker gaskets and the trim detail, and 1,136 to 1,144 g as built (calc from the 1,100 to 1,108 g estimate of lead 12.6 item 9). The glass RFQ asks for 3.0 mm; a quote that offers only 3.2 mm comes back to the lead.
- New contact: the cap's 12 ribs touch the inner face at r 72.5 to 76 (2.2). No coating or print may be there, and the RFQ asks for the waviness at that radius.

**Gaskets G1, G2 (part 5)** (lead 9.8; tracked open item).
- **Specified: LSR, platinum-cure, 50A, 1.5 to 2 mm thick, conical to the 15.5 to 19° glass slope at r 46 to 56, compressed about 25 %, to take the glass waviness.** CAD V4 still draws 1.2 mm.
- At about 25 % compression a 1.5 to 2 mm gasket squeezes 0.38 to 0.5 mm; a ±0.2 mm glass tolerance moves that between about 18 % and 32 % (calc). The thicker gaskets add 2 to 6 g.
- The nut's hard stop sets the squeeze, so the gasket thickness and the stop must be drawn together. The clamp must hold the hub at 3 N·m or more against twisting on the glass (lead 9.8; S4 after heat ageing and greasing).
- Closed by: the glass makers' waviness answer (6.1), gasket samples, and S4 slip and leak tests on clamped, fritted glass samples.

---

## 3. Cleaning and care, from the user's side

These are the care rules for the manual, written as the user would do them. In plain words, the lid comes apart into **three groups**, without tools:
1. **The power puck is wiped.** It holds the fan, the battery and the electronics.
2. **The cartridge is replaced**, never washed.
3. **The lid (the dome assembly) and the steel basket go in the dishwasher.**

### 3.1 What comes apart, and how

The basket snaps onto the cartridge's orange cap, and the cartridge carries the bayonet, so the two come out of the dome together and go back together (lead 12.6 item 13). How to read this table: one row per piece, with its mass (CAD V4), how it comes off, how it goes back and how it is cleaned.

| Piece | Mass (g) | How it comes off | How it goes back | How it is cleaned |
|---|---|---|---|---|
| **Power puck** (drum, neck and grip head, one unit) | 210 | Push the grip head down about 2 mm, **turn 30°**, lift. One motion | Dot on the drum to dot on the glass; push down and turn 30° to the click | Wipe only (IPX4: splashes only) |
| **Basket with the cartridge on it** | 160 (76 + 84) | Turn the dome over like a bowl. Hold the basket, push it in a little, **turn it about 20°** (it turns the cartridge with it) and lift the pair out. One motion | Push the pair into the hub until the chimney enters the well; turn about 20° to the click. The 12 small ribs on the cap touch the glass when it clicks home: that is normal | — |
| **Cartridge** | 84 | Over the sink, hold it by its orange chimney and pull the basket down: the basket's folded top edge snaps off the silicone bead on the cap | Line up the three notches in the basket's top edge with the three small ribs on the orange cap, and press the basket on until it snaps | Never washed. Replaced |
| **Basket** | 76 | Free once pulled off | — | Dishwasher, top rack, rim down |
| **Dome assembly** (glass, rim, trim band, hub, nut, gaskets) | 725 | Stays together for life. Never unscrew the nut | — | Dishwasher, bottom rack, on its edge |

**Count, per cook.** How to read this table: the hand actions in order, taking apart on the left and putting back on the right.

| Taking it apart | Putting it back |
|---|---|
| 1. Puck off | 1. Press the basket onto the cartridge cap (notches over the ribs) until it snaps |
| 2. Basket and cartridge out of the dome | 2. Push the pair into the hub and turn to the click |
| 3. Pull the basket off the cartridge | 3. Puck on |

Three actions apart and three back, plus turning the dome over and back. Both removals are checked in CAD V4: zero interference along the path, and the bayonets hold without the turn. CAD also checks the snap: the basket's hem stops the cartridge's bead until it is pulled past it (0.32 mm of interference), then the pair comes free. Pulling the basket off must work with greasy fingers and without touching the cartridge's underside, which is its dirty face. The snap force is set at the pilot and checked in U1; the bayonet's detent at the end of the turn is still to be drawn (2.1).

### 3.2 After every cook

About 2 to 3 minutes of handling, plus the dishwasher (est.).

0. **Wait until the ring is dark, then until the parts are cool.** After "off" on a hot lid the fan runs on at Low (one segment breathing slowly) until the exhaust has cooled, for 15 minutes at most (spec 5.3.4). So after a long sear the glass, basket and cartridge can still be hot when the ring goes dark.
   **SAFETY:**
   - The glass reaches about 87 °C at its hottest at Medium, about 92 °C at Low and about 104 °C over a 260 °C searing pan [CFD coupled].
   - The drip dish reaches about 100 °C at its hottest at Medium, about 110 °C at Low and about 117 °C over a 260 °C searing pan [CFD coupled]. It is the hottest part you handle after cooking.
   - The rim and its steel trim band sit on the hot pan rim (up to about 230 °C on gas, est.).
   - The outlet jet is up to about 60 °C a few centimetres from the drum at Medium (about 69 °C at Low) [CFD coupled]; the top of the drum runs at about 62 to 70 °C at Medium (est., `electronics.md` B7): touch it only when it is cool.
   - **Lift the lid by the grip head, and keep it level or tip it away from the food**: liquid grease in the drip dish can run out through the cone's holes when the lid is tilted (3.3; lead 12.4 item 9).
   - Set it rim-down on a heat-proof surface (a trivet or heat-proof mat), not on bare wood or laminate.
   - Touch the glass, rim, trim band, basket and cartridge only when they are cool to the touch.
1. **Puck off.** Push, turn 30°, lift. Stand it on its three hooks. Wipe it with a damp cloth and a drop of dish soap, then dry it. The bright ring under the grip head is wiped too: no scouring pad on it. If it needs charging, plug it in once it is dry, away from the hob. If the battery is still warm it waits: one white segment breathes slowly, and charging starts by itself when it has cooled (lead 12.1 item 6).
2. **Basket and cartridge out.** Turn the dome over. Push the basket in a little, turn it about 20° and lift the pair out. Keep them level, or tip them away from you over the sink: the drip dish holds liquid grease.
3. **Pull the basket off the cartridge.** Do this over the sink or a plate: the underside of the filter is where grease collects (lead 9.2). Hold the cartridge by its orange chimney and pull the basket down; its folded top edge snaps off the silicone bead. Set the cartridge down the way it sits in the lid, orange cap up, on a plate or a folded paper towel, away from the sink (Issue 23).
4. **Empty the basket.** Wipe the grease out of the drip dish and out of the corner where the flange meets the basket wall with a paper towel, into the bin. Never pour fat down the sink: it blocks the drain.
5. **Dishwasher.**
   - Dome on the bottom rack, standing on its edge like a large plate (so that water drains out of the 10 in seal fin and from under the trim band's lips), or convex side up. Never bowl-up: it fills with water.
   - Basket rim-down on the top rack. The water then runs out of the open cup, and the spray reaches the mesh from inside.
   - Normal programme and detergent.
   - The dome is 332 mm across [CAD V4]. Check that it fits your rack (spec Issue 15).
6. **Hand-washing instead.** Hot soapy water and a non-scratch sponge; for the cone and its mesh, see 3.4. No steel wool on the basket or the trim band: it leaves iron particles that rust on stainless. No chlorine bleach on the basket: it pits stainless steel [recalled]. The spec does not mention hand-washing yet; confirm this wording.
7. **Let the basket and the hub well dry** before you refit the cartridge. Shake the dome once, rim down, to empty water from the seal fin and from under the trim band's lips. Water on the cartridge raises its resistance and wets the carbon (K06 A4).
8. **Put it back together.**
   - Press the basket onto the cartridge's orange cap, its three notches over the cap's three small ribs, until it snaps.
   - Push the pair into the hub until the chimney enters the well, then turn about 20° to the click.
   - Puck on, dot to dot. Push and turn 30°.
   - One white sweep across the ring means "cartridge detected".

### 3.3 The drip dish, the flange, and where grease and condensate go

**In plain words.** Grease that the filter catches drips onto the basket's flange and drip dish; you wipe it out and wash the basket after every cook. Clean water that condenses on the glass, or in the fresh-air path, can run back into the pan, as under any glass lid. While the lid sits on the pan, nothing that has passed through the filter or collected in the basket drips into the pan. When you lift the lid, keep it level or tip it away from the food.

- **On the glass.** Condensate runs outward along the inside of the glass to the rim and back into the pan; the hole edge is the high point. On a 10 in pan it runs down the inside of the rim's seal fin. In the simulation the glass stays well above the dew point of the air next to it once warm (19.5 K at Medium and 22.2 K at Low at its coolest point [CFD coupled]), so this happens mainly in the first minute or two of a cold start. The air under the dome is humid but stays inside its limits in the simulation: a dome-mean dew point of 57.9 °C at Medium and 62.1 °C at Low (the extended Low run) [CFD coupled], against a target of 60 °C at Medium and a hard limit of 65 °C at any speed. Low is inside the hard limit with about 3 K to spare and is accepted, because it is for gentle cooking, which releases less water (lead 12.3 item 1, 12.5 item 2, 12.4 item 4). The old 2 L/s flushing figure is withdrawn; the simulated flushing is 1.80 L/s at Medium, reported but not a pass number.
- **On the fresh-air side.** Drips in the hub's fresh-air annulus (a humid start, or gas) fall onto the cap's cone, the dry side, and run out to the nozzle lip at r 76. The lip lies outside the basket's top edge (r 74.0), so they fall past the basket into the pan. This is clean condensate and it is accepted (lead 12.3 item 8).
- **In the basket.** Droplets caught at the cone and its mesh drain onto the dish. Grease that the filter catches collects on its underside and drips onto the flange (outer part of the filter) and onto the dish (middle part). The flange drains outward into the corner against the basket wall, away from the cone; the dish holds what falls on it.
- **With the fan off.** Condensate in the honeycomb and chimney runs down onto the clean (top) face of the filter, passes through it and drips onto the flange and the dish (spec Issue 21). S2 checks that a filter wetted this way recovers once dry.
- **The puck.** Nothing drains from it: it sees only filtered air.

**The claim** (lead 12.4 item 9, which narrows 12.3 item 8): **while the lid sits on the pan, nothing that has passed through the filter pack or collected in the basket drips into the pan.** With the fan off, clean condensate from the glass and from the air-wash slot can run down and drip into the pan, as with any glass lid. **When the lid is lifted and tilted, whatever is in the dish can run out through the smoke holes**, as condensate runs off any lid. The user instructions therefore say: **lift it level, or tip it away from the food.**

**Why tilt matters** (est., from the CAD geometry). How to read this table: how much liquid grease each catch holds before it spills toward the cone, at each tilt of the lid.

| Tilt of the lid (degrees) | Drip dish: holds before liquid reaches the lowest holes (cm³) | Flange corner trough (cm³) |
|---|---|---|
| 0 (level) | about 6 (about 5 before it touches the open mesh above the sleeve's solid band) | about 5 before it reaches the top of the cone |
| 1 | about 2 | it runs round the ring to the low side and stays in the basket |
| 2 | about 0.8 | as at 1° |
| 3 | about 0.4 | beyond about 2.4°, what sits on the high side runs inward toward the cone |
| 5 | about 0.2 | as at 3° |
| 10 | almost none | as at 3° |

So a lid lifted and tilted with its far edge up over the pan pours any liquid grease in the dish out through the low-side holes of the cone, down the outside of the cone and into the pan. The manual says:
- to stir or flip, lift the lid by the grip head and keep it level, or tip it away from the food (over the hob beside the pan, not over the food); or set it aside rim-down on a heat-proof surface;
- empty and wash the basket after every cook;
- when frying in oil, never let liquid run off a lifted lid into the hot oil (K11 §12.6).

**The tests that check these claims.**
- **Dish weighing (Rev A; lead 12.4 item 9):** weigh what collects in the dish per cook. If it is more than about 1 cm³, the dish gets concentric beads or a retaining mesh before the basket tool is cut. A4 also weighs the dish, flange and cartridge after an 8-minute sear, and F3 after each of 25 cooks.
- **Oil wicking (cleaning series; lead 12.4 item 7):** 5 cm³ of cooking oil in the dish, lid level, 30 minutes hot, then no oil on the outside of the cone.
- **Tilt spill (U1, proposed):** a measured oil charge in the dish, the lid lifted level and tipped away from the food as the manual says: nothing reaches the food.

### 3.4 Cleaning the perforated cone and the mesh sleeve

- **What the dishwasher reaches.** With the basket off the cartridge and rim-down on the top rack, the lower spray arm hits the inside of the cone (the mesh side) and the upper arm the outside of the cone and the dish. Bead-blasted, electropolished 304 releases grease well (K09 §5.3).
- **What it may not clear.** Grease that has crept between the two mesh layers or between the mesh and the perforated sheet, and oil that has baked to a varnish over many cooks. It shows as dark, filled patches when you hold the basket up to a light and look through the cone.
- **By hand, when you see dark patches** (or every few weeks):
  1. soak the basket for 30 minutes in hot water with dishwasher detergent;
  2. brush the mesh from the inside, along the cone, with a soft nylon brush;
  3. rinse hard from the outside, through the holes;
  4. then the dishwasher.

  Never a wire brush or steel wool: they tear the 0.18 mm wire and leave iron. No chlorine bleach.
- **Honest statement.** A fixed two-layer mesh behind a perforated sheet is a crevice. Whether it stays open over 300 dishwasher cycles and many greasy cooks is not known; **it is the part of the lid most likely to stay dirty.** The clean mesh already takes about 9 Pa of the fan's 125 Pa at Medium [model D4]; grease that closes part of it raises that sharply and starves the air flow. The design does what it can: the sleeve's edges are seam-welded, so grease cannot creep in at a cut edge, and its lower edge is a solid band, so oil in the dish cannot wick up into it (lead 12.4 item 7). The tests decide: the oil-wicking test (3.3), and the cone's pressure drop and the basket's weight measured before and after dishwasher cycles (lead 12.4 item 7), after F3's 25 bacon cooks and S4's 300 cycles.

### 3.5 Weekly (or every 5 to 7 cooks)

About 5 minutes.

- **Puck outside.** Wipe the fresh-air gap at the foot of the drum, the outlet seam and its struts with a soft brush and a damp cloth. **Wipe along the seam, not across it:** its lower lip is a knife edge that a cloth can catch and a hard tool can chip (2.3). Never poke anything into the seam.
- **Under the grip head.** The bright ring is a reflective film or coating: damp cloth only, no scouring pad, no abrasive cream.
- **Light ring and button.** Damp cloth only. No alcohol or degreaser sprays: a polycarbonate light guide can craze (the light-guide material is still open).
- **Rim.** Look along the glass edge, at the silicone lips over both edges of the trim band and inside the 10 in seal fin for trapped water or grease (K09 §6). Dry them with a cloth. The band must sit flat in its groove with both lips closed over its edges; a lifted lip or a loose band goes back to support.
- **Glass.** Look at the hole edge and the outer edge for chips or cracks. **SAFETY:** any chip or crack means stop using the lid (K11 §12.6 item 7). Faint marks in a ring just outside the dark band round the hole, on the inside of the glass, are where the cap's ribs touch (2.2): expected. A scratch you can catch with a fingernail there goes to support (proposed).
- **Basket.** Hold it to the light: the mesh evenly open, not torn or pushed in; the ledge ring inside the wall flat and attached; the folded top edge and its three notches undamaged, and the snap onto the cartridge still firm; no rust spots.
- **Cartridge underside.** If it is wet with grease and dripping, change it early (proposed; F3 will show what a used one looks like).
- **USB-C port.** Dry and clean.

### 3.6 What is replaced, and when

How to read this table: one row per wear or service part, with when it is changed, how you know, and who does it.

| Part | When | How you know | Who | Notes |
|---|---|---|---|---|
| Cartridge | About every 30 cooks: an estimate, range 19 to 37 for the filter and 18 to 36 for the carbon, carried from the D3 loading model (lead 12.5 item 9) | The ring pulses amber three times at switch-on, then shows the speed in white | User, 3.7 | $9.99 each, $24.99 for three (lead D8; unchanged by lead 12.3 item 14 and 12.7). Life is an estimate until test F3 |
| Seals G4 and G5, the G10 face | With every cartridge | — | Automatic: they come on the cartridge | LSR (lead 9.8) |
| Gaskets G1 and G2 | Not routine; only if cracked or leaking | Visual | Service only: needs the clamp nut removed | Spare part |
| Rim with trim band | Not routine; if it cracks, hardens, no longer seals, or a lip lifts off the band | Visual; fit on the pan | Service only (the dome assembly is permanent) | A wear part on gas (K09, K10); Issue 25 |
| Basket | Not routine; if the mesh is torn or stays clogged after cleaning, the ledge ring is loose, the folded edge or a notch is bent so that it no longer snaps, or the basket is dented | Visual; the light test (3.4) | Spare part | |
| Cell pack | When the runtime per charge becomes too short (cell ageing) | The red low-battery blink comes early | User, through the service top cap (one screw under the button [CAD V4]; the access route is still open, spec Issue 12) | EU: spare packs for at least 5 years after the last sale (K11 §5.3). **SAFETY:** fit only the PanHalo pack. Never fit a dented, swollen or wet pack. Take the old pack to a battery drop-off point, never household waste |
| Puck, fan, electronics | Not user-serviceable | Red 2 Hz blink with the fan stopped | Warranty | |

### 3.7 Changing the cartridge, and what the ring tells you

**The signal.** The ring pulses amber three times when you switch on, then shows the speed in white. There are no icons (lead 9.6). The trigger is the filter's resistance: twice the clean media resistance, inferred from fan speed and power at constant flow, with a weighted fan-hour counter as a backup, set at about 30 cook-equivalents (an estimate, like the cartridge life; spec 5.3.4). Medium is 4.0 L/s (lead 12.4 item 1). In the 1-D model its speed cap is 5,053 rpm, reached at about 1.5 times the clean media resistance; at "filter due" Medium then delivers 3.60 L/s, 10 % below its set flow (spec R1), and its noise is estimated at 48.3 dBA against the 48 dBA of requirement R6, stated as it is (lead 12.4 item 3) [model D4].

**The change: 8 steps, 9 hand actions.** The steps are an ordinary clean plus the swap and the reset. How to read this table: one row per step, with the number of hand actions it takes.

| # | Step | Hand actions |
|---|---|---|
| 1 | **Wait until the ring is dark and the cartridge is cool to the touch.** It can be 60 to 85 °C straight after cooking [recalled K14 §5], and the run-on stops after 15 minutes at most. **SAFETY** | 0 |
| 2 | **Puck off:** push, turn 30°, lift | 1 |
| 3 | **Basket and cartridge out:** dome over, push, turn about 20°, lift out, level | 1 |
| 4 | **Pull the basket off** the old cartridge, over the sink; wipe out the drip dish | 1 |
| 5 | **Old cartridge into a bag:** the new cartridge's foil pouch or any bag, then household waste. Do not cut it open: it holds glass fibres between scrims. **SAFETY:** never throw it hot into the bin. Oil-soaked filters can self-heat (K11 hazard 16) | 1 |
| 6 | **New cartridge out of its pouch** just before fitting: carbon picks up smells from the air. Wash the basket now if you like | 1 |
| 7 | **Press the basket onto the new cap (notches over the ribs) until it snaps; push the pair into the hub and turn to the click** | 2 |
| 8 | **Puck on and reset the counter.** Puck on, dot to dot, push and turn. The ring makes one white sweep (cartridge detected), then one amber segment glows for 10 s. Hold the cap for 5 s inside that window to reset the counter (pattern proposed, spec 5.3.4). Missed the window? Take the puck off and refit it to reopen it | 2 |

**No cartridge fitted:** one amber segment blinks and the fan is locked out in hardware (the Hall switch in the drum's floor and the three magnets in the cartridge's chimney, one for each locking position). The basket cannot be fitted without a cartridge: it has no hold of its own.

### 3.8 Never do this

- **Never immerse the puck, rinse it under the tap or put it in the dishwasher.** It holds a lithium cell and electronics; IPX4 means splashes only. **SAFETY:**
  - If it gets soaked, do not charge it. Leave it on a non-flammable surface, away from anything that burns, let it dry and contact support.
  - If it gets hot, swells, hisses, smokes or smells: do not charge it and do not pick it up with bare hands. If it is safe to do so, move it with tongs or an oven mitt onto a non-flammable surface (a metal tray, the sink or outdoors), away from anything that burns. If it smokes or catches fire, leave the room, close the door and call the fire service.
- **Never run the fan without a cartridge.** Never defeat the interlock with a loose magnet.
- **Never cook with the basket and cartridge removed, even with the fan off.** Hot fumes and grease then go straight up the well into the puck.
- **Never wash, vacuum or bake a cartridge to "refresh" it.**
  - Water ruins the glass-fibre media and wets the carbon.
  - Heat drives the stored odours back out.
- **Never tip a lifted lid toward the food.** Keep it level, or tip it away from the food (3.3).
- **Never put a hot dome into cold water or onto a cold, wet surface.** **SAFETY: glass**, thermal shock.
- **Never use a chipped or cracked dome.**
- **Never unscrew the clamp nut.** The dome assembly is permanent.
- **Never lift the lid by the rim or the steel trim band, and never pry at the band or the silicone lips over its edges.** The band is hot in use, and the lips are what hold it.
- **Never use the lid in an oven, broiler or microwave.** Do not deep-fry or flambé under it.
- **Hobs:** the lid is simulated for induction, ceramic and electric hobs only. Gas is not validated until the gas test (spec A10) has run; until then, do not use it on gas (lead 12.1 item 4).
- **In a pan fire:** turn off the heat and leave the lid on. The fan stops by itself and the ring blinks red. **Never use water on an oil fire.**
- **Never charge on or next to the hob, and never while the lid is on a pan.** Charge only when the puck is dry. If you plug in a puck that is still warm, it waits: one white segment breathes slowly until the battery has cooled, then charging starts by itself. A charge takes about 3.5 h from a cool lid in a 25 °C room, and up to about 6 h straight after cooking or in a warm kitchen (lead 12.1 item 5 (d)).

### 3.9 Speeds, noise and the warm grip head: notes for the manual

- **Speeds.** First press gives Medium (4.0 L/s, lead 12.4 item 1); short presses step Medium, High, Low. On the prototype, Medium may be tuned between 3.6 and 4.0 L/s, but only on measured data: lower only if the measured noise at Medium is above 45 dBA and, at the lower flow, the measured exhaust stays at or below 73 °C, rule S1 passes with 3 K or more to spare and the fog test still passes (lead 12.4 item 1). **Low is for gentle cooking.** On a searing-hot pan Low is a part-time speed by design: the lid moves itself up to Medium when its exhaust passes 85 °C or its battery passes 52 °C, and the ring shows the speed actually running (lead 12.4 item 4, 12.6 item 5).
- **Noise.** Medium is estimated at about 47 dBA at 1 m (46.9 dBA, range 42.7 to 51.1): **the 45 dBA target is not met on the central estimate** (lead 12.4 item 3) [model D4]. Low is about 43 dBA and High about 53 dBA. Nothing is measured yet; test A5 measures it, and the manual quotes only measured figures.
- **The warm grip head.** The head sits in warm air while you cook (about 47 °C round it at Medium in still air [CFD fix, exterior], warmer at Low), and the top of the drum is warmer still (2.3). Lift the lid by the grip head or the neck; a hand feels warm air, not hot. The bright ring under the head is part of what keeps the battery cool (2.4).
- **Hobs.** Simulated for induction, ceramic and electric hobs only, until the gas test has run.

---

## 4. Assembly

### 4.1 Who makes what

The contract manufacturer (CM) buys finished sub-assemblies from specialist suppliers. K12 §12.5 advises buying glass, stainless, silicone, cartridge and fan tools directly, not marked up through the CM. How to read this table: one row per supplier, with what it delivers, its main operations and the checks it makes before shipping.

| Supplier | Delivers | Main operations | Key checks at the supplier |
|---|---|---|---|
| Lid-glass factory | Dome glass, 3.0 mm; possibly with the rim already fitted (K10 B1, K12 §3.4) | Cut, edge-grind, cut and polish the hole, print the frit, bend on a stock high-dome form, temper | Hole and OD gauges, chips, polariscope, batch fragmentation and thermal-shock samples (6.1) |
| Silicone moulder | Rim **with the trim band inlaid** in its groove under silicone lips over both edges; G1, G2, G3 in LSR; G4, G5 (and a G10 lip) if they become separate rings (Issue 8) | Compression moulding (or LSR injection) of the rim (lead 12.4 item 12; 6.2); LSR injection of the small seals; post-cure ≥ 4 h at 200 °C; the band snapped into its groove, or insert-moulded in the rim tool (lead 12.4 item 13) | Hardness, seat plane and seat dimensions, the 10 in fin free of voids, flash off seal faces, post-cure record; band seated in its groove with both lips closed over its edges all round, pull-out force on a sample |
| Stamping house | Basket with the ledge ring and the sleeve welded in and the hem folded with its three notches; trim band; inlet guard | Basket: 4.3. Band: roll edgewise, butt-weld, flatten, brush, passivate. Guard: pierce or cut from perforated sheet | 4.3 for the basket; band flatness and weld; guard hole pattern |
| Injection moulders | Hub and nut (PPS); lower drum with its Hall pocket and tail groove, cap band with the **aluminium plate moulded in**, the hollow service strut, the skin groove and the sensor hole (PBT); head family and the shield ring; light guide | Moulding (5.2, 6.5); the plate is anodised before it is loaded into the cap-band tool | First-article report; thread and post-length gauges; seam angle, passage width and lip edge on the drum parts; plate flush with the skin, no flash on its top face, the anodising unbroken (no continuity from the plate's top face, proposed); the service strut's slot open |
| Fan maker | Wheel and motor on grommets, balanced, with the three motor leads up a hollow stator stem (lead 12.6 item 1) | Mould (and weld) the wheel; wind the motor; balance; 100 % run test | Balance record (G2.5), current and speed at the duty points of the 1-D model (Low 3,976, Medium 4,741, High 6,277 rpm [model D4]), running gap ≥ 1 mm in its fixture; lead length and insulation |
| Pack house | Cell pack | Cell, protection (≥ 5 A), 72 to 77 °C cut-off, fuse, NTC, wrap, keyed connector (≥ 3 A, not JST-PH), label | Open-circuit voltage, internal resistance, NTC value, cut-off continuity; UN 38.3 and IEC 62133-2 documents |
| Electronics assembler | **Board set: head board, main flex and fan board soldered together, with the heat shield threaded onto the main flex and the fire thermostat soldered in the fan board's cut-out; coated, programmed and tested.** Also the **tail with the Hall switch reflowed at its end** (an X2SON part cannot be hand-soldered at the CM) | SMT on both boards (and the tail); main flex hot-bar soldered at both ends (2.4); conformal coat (head: acrylic or silicone; fan board: silicone, thermostat window and pads masked); flash; test | `electronics.md` B8 steps 1 to 7, with steps 4 and 5 run on the set as it goes into the neck and a fixture standing in for the tail (4.5); step 5a on first articles |
| Filter maker | Cartridges in foil pouches | 4.2 | 4.2 |

### 4.2 Cartridge sub-assembly at the filter maker

The cap, chimney and frame come from one family tool (`BOM_and_cost.md` 6.1). Stations are proposals for the filter maker to confirm. How to read this table: one row per station, in order, with how parts are joined and what is checked.

| Station | Operation | Joining | Check |
|---|---|---|---|
| C1 Media in | Laminate the glass media between two PET scrims, or buy laminated roll | Lamination | Media Δp and efficiency per lot, charged and after IPA discharge (K06 A8); flat-sheet Δp 40 to 50 Pa at 5.3 cm/s |
| C2 Pleat | Mini-pleat (rotary or knife pleater) to 10 mm depth at 2.5 mm pitch | None: no hot-melt beads (lead 9.2) | Pleat depth and pitch; no cracked folds (glass media is brittle at the fold) |
| C3 Load the combs | Cut a pleat block to length; load it into the frame, each pleat tip in its comb slot (both faces if combs are added on the clean face, Issue 10) | Mechanical | Every pleat in its slot; no pinched, doubled or skipped pleats (light table) |
| C4 Cut round | Trim the block to the Ø138 field. About a fifth of the pleated media is lost in the corners (about 0.15 m² pleated for 0.12 m² in the field, `BOM_and_cost.md` section 8) | Knife or die | Diameter; clean cut edge; no torn media at the cut |
| C5 Pot | Dispense the potting compound (rated ≥ 140 °C) into the 0.9 mm ring between the pleat field and the frame, over the full 10 mm depth, and join the frame to the cap skirt. Proposed: one pour with the cap upside down. Cure as the compound maker says | Potting = seal G9, dirty to clean | No dry pleat ends, no voids (light table); fillet visible all round; cure check on a witness cup per batch (hardness); a cure test on our media before the first lot (some binders can stop an addition-cure silicone from curing [recalled, general practice]) |
| C6 Honeycomb | Insert the Ø66 × 22 mm plug into the chimney (z −13.75 to +8.25); seal its skin to the chimney wall with the same silicone (Issue 20) | Press fit + perimeter seal | Plug seated at its height (it sits 1.25 mm under the fan guard); no gap round its skin |
| C7 Magnets | **Three** magnets into the chimney rim at 49, 169 and 289°, insert-moulded at the moulder or pressed into pockets with a retaining lug (the pocket walls are 0.25 mm) | Mechanically captured (no glue-only magnets, K11 §12.8) | 100 % field check with a Hall probe at each of the three positions |
| C8 Seals G4, G5 and the G10 lip | LSR (lead 9.8): two-shot moulded on the cap and frame at the moulder (before C5), or separate LSR rings fitted into grooves here (Issue 8). The compliant lip on the frame's bottom edge (G10, the 1.5 mm spring travel) is an allowance until it is detailed (2.1) | Two-shot or stretch fit | Lip and bead dimensions on a sample; rings seated all round; the G5 bead's outer diameter (it sets the basket's snap) |
| C9 Gauge | The rib height at the lip (2.04 mm as drawn; proposed ±0.1 mm), the rib-tip radius, the lip profile, the frame's bottom-edge flatness (proposed ±0.1 mm), the three key ribs on the skirt and the chimney OD at the G4 land | — | 100 % on a go / no-go gauge (`BOM_and_cost.md` costs the rib-height and frame-edge gauges) |
| C10 Test | — | — | 100 % Δp at a reference cold flow (catches torn media and blocked or pinched packs); bypass per lot by particle counts up- and downstream (catches leaks at the cut pleat ends and the frame joint); mass (carbon ±5 %, K06); odour at 60 °C for 1 h on a sample (K06) |
| C11 Pack | Barrier foil pouch, heat-sealed; lot code; 3-pack box | — | Pouch seal on a sample |

Cycle time: a few minutes of labour per cartridge (est.). `BOM_and_cost.md` carries the disc's assembly and test, gauges included [unverified]. The potting cure sets the work in progress (racks or an oven), not the labour. A spare cap with a 1.5 mm nozzle is wanted for the Rev A fallback test: its lip crest is 0.5 mm higher and its ribs 0.5 mm shorter, so the cap stays where it is and only the nozzle closes (lead 12.5 item 11); ask whether the rib height and the lip crest can be set by an exchangeable tool insert.

### 4.3 Basket sub-assembly at the stamping house

Stations are proposals for the stamping house to confirm (CAD supplier notes; `BOM_and_cost.md` 4.2). How to read this table: one row per station, in order, with what is checked there.

| Station | Operation | Check |
|---|---|---|
| B1 Blank and draw | Blank about Ø186 from 0.35 mm 304 2B coil; one draw (or two) to the Ø148 drum, about 24 mm deep | Draw depth; no splits at the corners |
| B2 Restrike | Form the 38° cone, the 1 mm flange slope and the flat dish | Cone angle; flange slope 1.0 mm; dish flat |
| B3 Trim, hem, notches | Trim the top; fold the hem inward to r 73.30 (0.35 mm high, top at z −19.4); cut its three 1.3 mm notches at 30, 150 and 270° | Hem inner diameter (it sets the 0.32 mm snap interference: proposed ±0.05 mm); hem flat and even; notch width and position |
| B4 Perforate | Route A: laser after forming, 717 holes R1.5 T2.0 in 5 rows, cut from the outside (food side) inward. (Route B perforates the flat blank before B1, from the face that becomes the outside.) | Hole count by camera; open area ≥ 12.0 cm²; no hole longer than 2.0 mm; the outside free of burr, any raised edge on the inside 0.15 mm or less (lead 12.3 item 12, 12.4 item 8) |
| B5 Bead-blast | Glass bead, not steel shot | Even matte finish; no embedded iron |
| B6 Weld the ledge ring | Flat ring r 71.0 to 73.65, 0.4 mm, laser-stitched inside the drum with its face at z −31.05 (the 2.0 mm land of G10) | Ledge flat (proposed ±0.1 mm) and level to the hem |
| B7 Fit and weld the sleeve | Formed two-layer cone ring inside the cone; **continuous laser seams along both edges**; the lower edge crushed and welded into a solid band (lead 12.4 item 7) | Every hole covered; no loose wire end; open mesh starting 1.0 mm or more above the dish floor; seams continuous all round |
| B8 Electropolish | — | Look approved on a sample (it brightens the blast) |
| B9 Passivate, rinse, dry | ASTM A967, citric; flowing rinse through the cone; warm dry | No staining in the mesh crevice after a humidity spot check |
| B10 Golden-cartridge check (sample per lot) | Snap the basket onto a golden cartridge, turn it, pull it off | Snap-on and pull-off force in the pilot window; the notches engage the skirt ribs and the basket turns the cartridge both ways; frame on the ledge all round (G10: gap under 0.5 mm; proposed: a 0.1 mm feeler does not enter); G5 bead in contact |
| B11 Pack | Nested in trays | Edges free of burrs (sharp-edge check on a sample, K11 audit) |

### 4.4 Final assembly at the contract manufacturer

Station names are ST0 to ST13, so they do not clash with the spec's test IDs (S1 to S5). Joining methods marked "proposed" are not set by the spec; they need confirming in CAD (Issue 27). The order follows the parts as built: the tail is laid through the drum before the drum is closed, and the board set comes down the neck onto the plate afterwards (`docs/_d4_notes_electronics.md` R4-E item E34; `electronics.md` B6). Touch times are estimates scaled from K12 §3.9.1 (CM line: 14.5 min touch time for a simpler module). How to read this table: one row per station, in order, with the joining method, touch time and in-line check.

| Station | Work | Joining | Touch time (min, est.) | In-line check |
|---|---|---|---|---|
| ST0 Incoming QC | Sample every lot | — | Sampled, not per unit | AQL 2.5 major / 4.0 minor (K12). Glass: go/no-go gauges at 91.5 and 92.5 mm, chips over 0.5 mm rejected, polariscope on a sample. PPS: thread gauge and post-length gauge. Rim: band seated in its groove, both lips closed. Basket: camera hole count and open area record, ledge flatness, hem diameter, golden-cartridge fit (4.3). Cartridge: Δp, bypass and rib-height records per lot. Drum parts: seam angle, passage width and lip edge on a sample; the plate flush and insulated. Pack: 100 % voltage, resistance, NTC, cut-off continuity. Fan: run sample, lead length. Board set and tail: test records (B8 steps 1 to 7); thermostat opening temperature on a sample per lot (proposed, B8 step 5a's hot plate) |
| ST1 Rim onto glass (skip if the glass factory fits it) | Press the glass edge into the rim's U-channel; the trim band arrives inlaid | Stretch or press fit; no adhesive in zone 1 | 1.0 | Rim seated all round (feeler at four points); seal fin straight, not folded; no metal touching the glass |
| ST2 Hub and nut | Hub and G1 from above, in a fixture that indexes a hub lug to the frit alignment dot. G2 and nut from below. Turn the nut 90° to its hard stop; the locking tab engages | 4-start thread to a hard stop with a detent and a locking tab. The stop sets the gasket squeeze, not torque (K10 audit) | 1.7 (0.2 for the slip check) | Tab engaged; gasket lips visible all round; no glass-to-plastic contact; dot aligned. **Slip-torque proof:** 3 N·m on the hub for 2 s with the glass held; the dot must not move (lead 9.8; proposed 100 %) |
| ST3 Lower drum | Inlet guard (no thermostat in production); the Hall switch at the tail's end into the deck flange pocket at 289°, potted; the tail laid in its deck groove and potted flush; lower felt over it; G3 lip | Potting rated ≥ 150 °C (1.5 rule 12); felt by pins or a heat-rated adhesive (proposed); the guard captured by the deck | 1.5 | Hall switch flush in its pocket; tail not lifted out of its groove; potting flush (no bump under the felt, which sits 0.23 mm from the tail) |
| ST4 Cap band and closing the drum | Motor leads up the hollow stator stem and through the plate's Ø2.6 hole; fan onto the cap band's motor boss on its 3 grommets; upper felt. The exhaust sensor bead into the seam-roof hole at 295°, its leads into the cap band's cavity. The tail's free end threaded up the service strut's slot into the cavity, the sensor's leads soldered to its pads there; the tail laid in the skin's underside groove and potted; its end led up through the skin slot at r 21.5. Then the cap band onto the lower drum against its hard axial stop | Grommets pressed into pockets: no screw clamps through a grommet (K04 §11.7). Snaps or hidden screws for the drum (proposed). Hand soldering of the two sensor leads (proposed: a small fixture holds the tail) | 2.5 | Wheel spins free by hand; running-gap gauge between bellmouth and wheel ≥ 1 mm (1.09 mm nominal [CAD V4]; lead 9.8); seam width 3.72 mm ± 0.15 at four places (proposed, 2.3); the tail not pinched at the strut; the motor leads and the tail's end standing up through the skin |
| ST5 Neck | Neck onto the cap band; sealed USB-C receptacle into the back of the neck | Snaps or hidden screws (proposed); G8 at the neck's joints and the USB-C (spec 7.4) | 0.8 | Neck seated and sealed; USB-C square in its opening |
| ST6 Board set down the neck | Thermal paste on the plate under the thermostat's window (and the gap pad, if not pre-applied to the board); lower the board set through the neck bore: the Ø33 fan board onto the plate. Solder the three motor leads to their pads beside the board's centre hole and the tail's end to the tongue, through the neck. Pot the lead hole and the skin slot. Snap the heat shield (already on the main flex) into its groove at z +35. Connect the USB-C socket's tail to the head board | Hand or selective soldering through the neck (proposed); potting rated ≥ 150 °C | 2.5 | **Plate thermostat continuity at the fan board (+5V_FAN to +5V_MOTOR); Hall output with the magnet fixture in each of the three cartridge positions; exhaust NTC reading at room temperature** (R4-E item E34); thermostat can on the plate (no gap); main flex not twisted or kinked, bend radius as drawn; shield seated, gaps round the flex and the USB-C tail 0.5 mm or less |
| ST7 Grip head | Head board halves into the head shell; build the service top cap (top land, halo segments and dividers, floating cap); close the head shell on the neck. Leave the top cap off: the pack goes in at ST8 | Snaps plus hidden thread-forming screws (proposed); seals G8 | 2.5 | Cap travel and click; light-leak check with all LEDs on in a dark booth; at least 1 mm between the cell's place and the board; the bright ring under the head unmarked |
| ST8 Cell pack | Plug the keyed connector; lay the pack across the head; apply the serial and rating label inside the battery access; fit the service top cap with its screw and seal | Keyed latching connector (≥ 3 A); one screw; seal | 0.5 | Seal seated; at least 1 mm of insulation between cell and board (lead 9.5; 1.15 mm in CAD V4). **SAFETY:** packs stored in a metal cabinet; damaged or dented packs quarantined, never fitted |
| ST9 Puck test and calibration | 4.5 | — | 2.5 | 4.5 |
| ST10 Lid end-of-line | Snap a basket onto the golden test cartridge; push the pair into the dome and turn; puck on; lid on the sealed fixture plate | Bayonets | 1.5 | 4.5; G5 seated and the frame on the ledge (G10), by eye and feeler (the leak test cannot see them) |
| ST11 Charge and ship mode | USB-C 5 V for 15 s, then ship mode at ≤ 30 % charge | — | 0.5 | 4.5 |
| ST12 Clean, inspect | Wipe; cosmetic check against signed golden samples; serial (applied at ST8) matches the test record | — | 1.2 | Seam lip unchipped all round; gaps concentric within 0.1 to 0.15 mm (K14 §3.3); no scratches on the glass or the brushed band; band lips closed all round; frit dot visible |
| ST13 Pack-out | 4.7 | — | 2.0 | Weigh every sealed box: it catches a missing basket (76 g) or cartridge (84 g plus pouch). Glass thickness tolerance alone moves the box by about ±35 g (est.), which hides a cable or manual: check those with a pocket-fill check |

**Line totals (est.).**
- Touch time is about **20.7 minutes** a unit, or about **24 minutes** with handling and rework (÷ 0.85, K12). Against the first D4 draft (18.4 minutes) it grew by about 2.3 minutes: the Hall switch and the tail potted into the drum, the sensor joint in the cap band, and the board set soldered through the neck. The potting cure adds work in progress (racks), not touch time.
- That is above K12's 14.5 minutes because V2 has a separate head, neck and drum, two boards and two flexes.
- At $5 to 7.50 an hour (CM rates [recalled K12]) that is about $2.00 to 3.05 of direct labour (est.). `BOM_and_cost.md` carries its own labour line, set-up and engineering included (6.0); at 10k units it sits near the bottom of this range.
- With 8 to 10 operators the takt is 2.4 to 3.0 minutes: about 160 to 200 units per 8-hour shift.
- ST4, ST6, ST7 and ST9 (2.5 min each) are at or above that takt. Split ST4 and ST6 between two operators each and run two ST9 test fixtures (est.).

**SAFETY on the line.**
- Cut-resistant gloves and eye protection when handling glass, the 0.3 mm trim band and the perforated basket.
- ESD control at ST3 to ST9.
- Fume extraction at the soldering and potting stations (ST3, ST4, ST6); potting compounds handled per their safety data sheets.
- Lithium packs in a fire cabinet, with a written procedure for a hot or swollen pack.
- Never mail back a unit with a damaged battery (K11 §3.1).

### 4.5 End-of-line test

The board tests run at the electronics assembler on the joined board set (`electronics.md` B8 steps 1 to 7, and 5a on first articles). The tests below then run on the assembled puck and lid at the CM. How to read this table: one row per test, with its set-up, what is measured and the pass rule.

| Test | Where (B8 step) | Set-up | Measure | Pass |
|---|---|---|---|---|
| Rails, programming, sleep, charger, NTCs, LEDs, button | Assembler (B8 1, 2, 3, 6, 7) | Head board on a bed of nails | Rails, programming, sleep current, charge current at both ISET settings and with the MCU in reset, NTC channels, every LED channel including the three red | Per B8: ≤ 15 µA asleep; about 1.0 A and 0.5 A charge; no charge at the cold and hot NTC values; NTCs within ±1 K |
| Fan board power and soft start | Assembler (B8 4) | The board set as it goes into the neck: head board, main flex and fan board | Boost into a 1.6 A load; then VBAT_SW switched on with the fan board's capacitors discharged, from a pack | 5.0 V ± 5 %; the switch-on does not trip the pack protection |
| Interlocks through the flexes | Assembler (B8 5) | The board set, with a fixture standing in for the tail (Hall switch and exhaust NTC), MCU held in reset, then commanding on | FAN_EN low: VBAT_SW and +5V_FAN at 0 V. With the MCU commanding on: VBUS present, no magnet, the Hall line opened, FAN_EN opened at the fan-board end each give +5V_FAN off; **the plate thermostat's contacts opened by the fixture** (or the board on a 160 °C hot plate, first articles only) give +5V_MOTOR off | All off, measured at VBAT_SW and +5V_FAN (lead 9.6): the battery-rail switch gives a true off |
| **Fan-board thermal and thermostat check** | First articles and pilot only (B8 5a) | The puck at High on the hot run, thermocouples on the plate and the boost case. **The thermostat's opening and reset temperatures on a sample, on a controlled hot plate** | Plate and boost-case temperatures; opening and reset temperatures | Plate within the B6 estimate + 10 K; boost case 110 °C or less; **thermostat opens at 150 ± 5 °C and resets 30 K or more lower** |
| Tail, sensors and plate thermostat in the puck | CM, ST6 (after the board set is soldered) | Fan-board test pads through the neck; magnet fixture | Thermostat continuity +5V_FAN to +5V_MOTOR; Hall output in each of the three cartridge positions; exhaust NTC reading | Continuity; the Hall switch acts in all three positions; NTC within ±1 K of room temperature |
| Flow, speed, power | CM, ST9 (B8 8) | Puck alone on the reference orifice fixture, at Low, Medium (4.0 L/s, lead 12.4 item 1) and High | Fan speed and electrical power at each set-point. **Write them to EEPROM as the unit's clean curve:** the constant-flow control and the "filter due" estimate depend on it (spec 5.3.4) | Inside the window set from pilot golden units |
| Cartridge interlock | CM, ST9 (B8 9) | Magnet fixture in each of the three locking positions, and out | Fan state | Fan runs in all three positions, never without the magnet |
| Noise and tones | CM, ST9 (B8 10) | Quiet box, Medium | A-weighted level and tones (third-octaves) | No tone above the pilot limit. This is a consistency check against golden units: the design estimate for Medium is about 47 dBA at 1 m, over the 45 dBA target on the central estimate (lead 12.4 item 3) |
| Leak and system | CM, ST10 | Complete lid with the golden cartridge on a sealed fixture plate (rim sealed), Medium | Dome under-pressure, plus fan speed and power | Inside the golden-unit window. A weak dome suction means a leak at G1 to G4 or a slot that is too deep; a strong one means a nozzle or slot that is too narrow or a blocked path. The design value is about 24 Pa below the room at Medium (23.8 Pa dome mean in the coupled simulation [CFD coupled]; 23.7 Pa in the 1-D model [model D4]); the cold fixture value is set at the pilot. A leak at G5 and G10 bypasses only the cone and the flame trap and does not show here: it is checked by eye and feeler at ST10 |
| User interface | CM, ST9 | Button sequence | Ring: 2 segments, then 3, 1, 2; hold 1 s for off; the white sweep and the 10 s amber reset window after the puck is refitted | Correct sequence |
| Charge | CM, ST11 | USB-C 5 V | Charge current about 1.0 A within 10 to 20 s from a cool unit; fan inhibited while the cable is in | Pass |
| Pack, incoming | CM, ST0 (B8 11) | Pack | Open-circuit voltage, internal resistance, NTC value, cut-off continuity; protection trip on a sample (≥ 5 A) | Per the pack specification |
| Ship mode | CM, ST11 (B8 12) | Set the charge to 30 % or less; enter ship mode | Unit wakes on USB | Pass |
| Record | — | — | Every value against the serial number | 100 % |

After ST10 the golden cartridge goes back to the fixture. The customer's cartridge ships sealed in its pouch (4.7). This keeps the shipped carbon fresh and teaches the swap on day one (K14 §11).

Fixtures: `BOM_and_cost.md` budgets the end-of-line fixtures (flow, rpm, leak, the board-set power and interlock test through the flexes and the tail; 6.0); K12 puts an orifice jig at $500 to 1,500.

### 4.6 The hand-built prototype (Rev A and Rev B)

The step-by-step builds are in `docs/build_and_test_plan.md` section 3, and the electronics build with its meter checks in `docs/electronics.md` A9 and A10. This section lists what the D4 parts change for the hand build, and the material rules that keep a prototype safe to cook under. Prices are the prototype shopping-list rows of `bom_prototype.csv` (6.0).

**Material rules for prototypes.**
- Hot printed parts (hub, nut, cartridge cap and frame, the Rev A drum) in PPS-CF or PAHT-CF, annealed; never PETG or PLA. The cap sees the hot side's temperatures (1.3).
- Nothing printed below the glass except the cartridge cap and frame. The cap's top is in the drip path (1.4): a prototype exception, so food cooked under it is for tests (1.5 rule 3).
- **Sealants in the dome: food-grade neutral-cure silicone only** (G0-13, which also bonds the hand-built basket; G0-23 and RA-35 for potting the cartridges), never an acetoxy-cure RTV (K11 §2.6). Cure 24 to 48 h, then bake as the shopping list says before cooking under it (K09). Casting silicones (SORTA-Clear 37, RA-34; Smooth-Sil 940) post-cured as their maker says before any food contact. SLA resins, latex gloves and sulphur clay can stop platinum silicone curing (K10): seal or test the mould first.

**The stepped basket from flats** (RA-53: 2 sets of laser-cut 0.76 mm 304 flats; RB-30 after the Rev A fog test; build plan 3.3).
- 0.76 mm is SendCutSend's thinnest 304 (P04), about twice production. In 0.76 mm sheet a 1.5 mm hole is about half as long as it is wide (production: about a quarter); the plan's handbook estimate puts the prototype holes within about 1 Pa of production at Medium (est.). Use a printed cone for cold fog runs if the steel one is late.
- **Pieces** (build plan 3.3): the drum strip with dovetail ends; the flange annulus with up-tabs; the cone sector (701 holes open, 98 % of production's area, because the cone's 5 mm lap has none) with top and bottom tabs; a Ø84 dish; the ledge ring r 71.0 to 73.55 with down-tabs (the production 2.0 mm land); the inlet-guard disc.
- **Joints: bonded with the food-grade neutral-cure silicone G0-13, no rivets** (a rivet head inside the drum would hit the frame 0.65 mm away; one under the dish or flange would take food room). Every joint is a crevice: wash and inspect after each cook.
- **Sleeve:** two layers of the closest stocked mesh (RA-31: 0.165 mm wire, about 0.47 mm opening; lead 12.5 item 13). Keep the open mesh at least 1.0 mm clear of the dish floor, as production's solid band does: fold the lower edge or seal it with G0-13 (lead 12.4 item 7). State which cloth was used wherever the cone's pressure is reported.
- **Finish:** passivate in citric acid, rinse, dry. RB-17 (optional) buys an electropolish and bead-blast lot.
- **Build check:** with the basket on a cartridge, measure from the cap's top face at r 58 down to the dish underside: 27.3 mm (z −15.70 to −43.0, CAD V4; ±0.3 mm in the plan). This is what keeps the 30 mm of food room.
- **How the prototype basket is held:** the plan uses a three-lug J-slot bayonet with the lugs printed on the frame and a ledge seal formed in place (build plan 3.3). Production uses the inward hem over the G5 bead with three notches (2.1); the hand-built drum strip cannot form the hem.

**Cartridges.**
- Ø138 discs cut from donor mini-pleat panels with **10 mm pleats only (9.5 to 10.5 mm; a 12 mm pack does not fit**, lead 12.5 item 12; G0-22, face at least 146 × 146 mm), potted with neutral-cure silicone (G0-23) into printed Ø146 frames (lead 9.2).
- The cap printed in PPS-CF and annealed, with the nozzle lip and the 12 ribs; a spare cap with the lip crest 0.5 mm higher and the ribs 0.5 mm shorter gives the 1.5 mm nozzle (RA-52; lead 12.5 item 11).
- The ribs set the gap against whatever dome is fitted. On the PC dome and the metal basting-cover dome, whose curves differ from the R 172 glass, check the 2.0 mm gap at the lip with a feeler gauge at four places.

**Dome, rim, gaskets.**
- **Measure the clear PC dome (RB-01) first**, including its volume with water (the fog test's pass number is per litre, lead 12.5 item 3). If its inside height at r 100 differs from the glass design by more than 5 mm, the air tests on it are indicative only and the vacuum-formed dome on a printed R 172 form (RB-33, optional) is ordered (lead 12.5 item 14).
- The PC dome is drilled with the fallback ring of 12 to 16 holes at about r 118 and the holes are taped shut (RB-26; spec A11): a prototype experiment only, never in the production glass (lead 12.2 item 6).
- A donor all-silicone universal rim (10 to 12 in) and a cast 12.5 in seat ring (RB-24 mould, RA-34 silicone; lead 9.7). No trim band on the prototypes.
- Gaskets cast 1.5 to 2 mm in the casting silicone, or cut from 1.6 mm FDA silicone sheet (RA-32).

**Puck.**
- **Rev A:** the 7530 blower in a printed drum about 14 mm taller than production, with an exchangeable seam insert (15° and 30°, RA-51). Its fire thermostat stays on the inlet guard (RA-63: 150, 170 and 190 °C samples; lead 12.6 item 8), and its exhaust sensor sits under the inlet guard, ahead of the 7530. The 7530 cannot reach the production flows hot: with Medium at 4.0 L/s it runs flat out at Medium and High (`electronics.md` Issue 25; build plan).
- **Rev B:** the printed drum cap band (RB-02, MJF PA12) at the production drum height, with the fan board on an aluminium plate on top of the printed skin (CAD variant C1), the **strip thermostat on the plate** (the production position) and the exhaust sensor on the seam roof. Tests A10, S2 and S3 compare the guard and plate positions (TG on the guard in Rev A, TPL on the plate in Rev B; lead 12.6 item 8). Rev B repeats A7, A9 and S1 at the production drum height (lead 12.5 item 6) and logs the drum top (TD) and the air under the head rim (TU) in every thermal test (lead 12.6 item 12).
- A printed lip cannot hold an edge radius of 0.2 mm (layer lines and powder fusion round it): sand or file the drum face below the seam flat up to the lip, check the edge under a magnifier, and note the edge state in the A7 record. Rev B compares **machined** seam inserts with 0.2 mm and 0.5 mm edges (RB-32; lead 12.4 item 15).

**Electronics.**
- Rev A runs tethered from a pod on the counter, with the high-side switch (RA-46) so that every interlock gives a true off.
- Rev B moves to the in-head board (RB-04) with a fan board on an aluminium plate under a heat shield, the main flex soldered at both ends and the tail to the Hall switch in the deck flange (RB-27), brought up on the bench supply first (A9 stages 1 to 5). Measure the Hall switch's field over one magnet with a gaussmeter (RA-62; `electronics.md` Issue 41).
- **Rule S1 before any live cell goes in the head, in the production heat configuration** (lead 12.6 item 6; `electronics.md` A10): the dummy cell with the 0.3 W head heater (RA-47), a second heater standing in for the fan board at the neck foot at 0.3 / 0.5 / 1.35 W for Low / Medium / High (RA-56, from a second bench supply RA-59), the neck heat shield (RA-57) and the bright film under the head (RA-58) fitted. Pass: under 48 °C after a 20-minute cook at Medium (expected about 43 °C) and under 55 °C after 60 minutes at any speed (expected peak 52.6 °C at Low, 54.4 °C pessimistic). **The hand step-up applies in the Low run only:** go to Medium when the dummy reads 52 °C (lead 12.6 item 5). That margin is marginal by lead 12.5 item 5, so **the taped-seam experiment S5 runs in Rev A in any case**, the same week (lead 12.6 item 6).
- A prototype charger board whose enable pin is not wired cannot hold charging off: on that build only, unplug when one segment blinks red (lead 12.1 item 6).
- Firmware 0.4 (Medium 4.0 L/s, the cell step-up capped at Medium) has so far run only on the host test harness: compile and load it on the XIAO board early (spec Issue 41).

**Order (Rev B):**
1. Dome: G1 on the hub flange, hub through the hole, G2, nut to its stop; rim, or the 12.5 in ring.
2. Cartridge with the basket on its bayonet: push in, turn 20°.
3. Puck: guard, Hall switch and tail in the deck, fan on its grommets, running gap ≥ 1 mm, felt, exhaust sensor in the seam roof, cap band; the fan board on its plate with the strip thermostat, the main flex up the neck, the heat shield.
4. Head: ring, light guide, button, dummy cell and heater, bright film underneath.
5. Puck onto the hub, dot to dot. Check the interlocks and the button sequence (`build_and_test_plan.md` 3.11).

### 4.7 Packaging

- **Box:** kraft box that ships in its own container (K12 §3.10), **355 × 355 × 160 mm** outside (lead 12.4 item 16; `BOM_and_cost.md` 4.4). The lid is 332 mm across and 135.3 mm tall overall, from the rim underside to the head top [CAD V4]; the box leaves about 11 mm of moulded pulp round the rim and about 12 mm over the head. The D3 box (34 × 34 × 14.5 cm) was too small.
- **Cradle:** a moulded-pulp tray, no EPS, and a die-cut corrugated collar.
  - The lid ships assembled with the puck on, convex side up, the tray holding the rim; the collar locates the head so the puck cannot lever the glass. The hole edge bears on nothing (K10 B5). The seal fin, the trim band's lips and the seam's sharp lip bear on nothing hard.
  - Nesting the puck inside the dome does not work in V2: the basket and cartridge fill the space under the glass (`BOM_and_cost.md` 4.4).
  - **The basket ships unfitted**, in a pulp pocket under the dome, clear of the glass and of the box floor: it has no hold of its own without a cartridge, and the first cartridge stays sealed in its pouch. The quick-start card shows the first assembly: cartridge out of its pouch, basket snapped onto it, the pair into the dome. `BOM_and_cost.md` describes the tray as holding the lid "with the basket clear of the box floor"; the pocket for an unfitted basket is to be confirmed with the pulp-tray maker (Issue 31).
- **Separate pulp pocket:** the first cartridge in its sealed foil pouch; the 0.5 m USB-C cable; the manual and a quick-start card with pictograms. No wall adapter (K11 §2.5.4).
- **Lithium mark:** the UN3481 mark is printed on every retail box from day one (K11 §3.1). The master carton (4 units) also carries it.
- **Other markings:** country of origin; the food-contact symbol for the EU version; the California disclosure link (K11 §12.6).
- **Transit test:** qualify the box to ISTA 3A, or the Amazon method if that channel opens (K10 B5, K12 §3.10). Budget 0.5 to 1 % breakage until the drop test proves better (K10).
- **Freight, storage and postage** follow from the box size and are re-costed in `BOM_and_cost.md` 4.4 (6.0).

---

## 5. Design-for-manufacture notes

The basket, the cartridge, the drum, the fan board with its flexes and heat shield, and the rim, trim band, glass and gaskets are treated in section 2. This section holds the general moulding rules and the remaining notes per part.

### 5.1 Rules for all moulded parts

How to read this table: one row per topic, with the rule and its source.

| Topic | Rule | Source |
|---|---|---|
| Draft | Polished faces 0.5°. Light texture (VDI 21 to 24) 1 to 1.5°. VDI 27 to 30: 2 to 3°. Rule of thumb: 1° plus 1° per 0.025 mm of texture depth. Design the draft into the form: a "near-vertical" side at 2° still reads as vertical | K14 §3.4, K12 §3.1.5 |
| Walls and ribs | 2.0 to 2.5 mm where the spec allows; ribs 50 to 60 % of the wall; avoid sudden steps (sink marks, warp) | K12, K14 §6 |
| Gates | On hidden faces only: inside the drum, under the head, inside the chimney. Never on a sealing land, an optical face, the seam's lip, the cap's ribs or the plate's top face | K14 §6 |
| Parting lines | Hide them in a functional gap (the outlet seam, the fresh-air gap) or under an overhang (the head's underside). The seam's sharp lower lip is put on a parting line on purpose (2.3). Where two materials meet, use a 0.6 to 1.0 mm shadow gap at least twice as deep as it is wide | K14 §3.3; `BOM_and_cost.md` 4.1 |
| Undercuts | Each slide or lifter adds $600 to 1,500 and some flash risk. Design them out where a pass-through core works | K12 §3.1.1 |
| Colour | One master colour plaque and one texture plaque before tooling; the same tool shop textures all body parts. Graphite moulded in, no paint (lead 12.3 item 11) | K14 §6, §12 |
| Glass-filled PPS | Mould at 135 to 150 °C on oil; hardened inserts (glass fibre wears P20). Brittle: 1.5 to 2 % elongation, so no snap fits, ≥ 1 mm radii at lugs, weld lines away from lugs. Shrink 0.2 to 0.3 % along flow and 0.5 to 0.8 % across, so flat rings warp unless ribbed | K09 §4, K12 §3.1 |
| Glass-filled PBT on show faces | Fibre can bloom on cosmetic surfaces above about 15 % glass. Texture hides flow lines | K14 §3.5 |
| Screws | Thread-forming screws into bosses; no brass heat-set inserts in production (saves $0.10 to 0.20 and an operation) | K12 §3.1.5 |

### 5.2 Each moulded part

How to read this table: one row per moulded part, with its draft, parting line, gate, walls, texture and the points to watch.

| Part | Draft | Parting line | Gate (hidden face) | Walls | Texture | Watch-outs |
|---|---|---|---|---|---|---|
| Hub (PPS-GF40) | 0.5 to 1° on hidden faces; **≤ 0.25° on the G4 seal land in the well bore** | Through the external thread (slides); the witness is hidden under the glass and the nut | Sub-gates on the tops of the annulus ribs, under the drum. Not on the G1 land, not on the well-rim land where G3 seals | Sleeve 2.75, well 1.3, ribs 1.2 mm, a 1.6 mm clamping skirt outboard of the step at r 50: blend the transitions | As moulded | (1) Well bore Ø70.4 against chimney Ø70.0: a 0.5° draft changes the bore by about 0.28 mm in diameter over 16 mm (est.), most of the 0.4 mm clearance. Dimension the bore and the chimney at the G4 land and at the ear zone, with the draft direction stated (Issue 20). (2) The 3 L-slots (horizontal leg z −9.6 to −8.0) can be pass-through windows with shut-offs and no side action; check in CAD. (3) The 3 lugs (r 47.5 to 55.5, z +3.0 to +4.2) need pass-through cores (not through the G1 land) or side actions. (4) The R3 rounds at the hub step and at the turn into the annulus are airflow features (lead 12.1 item 2): no parting line or gate vestige on them. (5) Keep weld lines off the lugs, the L-slots and the notch for the nut's locking tab. (6) Choose the thread hand so the larger twist (puck release, 0.5 to 1.0 N·m) tightens the hub-to-nut thread; the locking tab then holds against the lock twist (lead 9.8) |
| Clamp nut + 6 posts + locking tab (PPS-GF40) | 0.5 to 1° | On the outer face | Edge or sub-gate on the lower face between two posts. Vestige ≤ 0.1 mm: it sits in the air-wash slot | Ring with a sloped underside (z −7.0 at r 44.75 to −9.0 at r 56); posts Ø3 | As moulded | (1) Internal thread on an unscrewing core. (2) The posts stand 0.4 mm clear of the cartridge cap at r 58: the 12 ribs set the cap's height and the posts are only a back-stop (lead 12.4 item 10). Hold their length (proposed ±0.1 mm) so that the clearance stays positive over the cap's stack, and gauge it at ST0. (3) The lip meets the glass at r 65.7, 0.3 mm clear of it outside the gasket. (4) The locking tab is on brittle PPS (1.5 to 2 % elongation): make it a short, stiff key that drops into a hub notch at the end of the 90° turn, or a separate stainless spring clip; not a thin snap arm (Issue 21). Not yet drawn (lead 12.3 item 16). (5) The tab and the detent must hold the hub at 3 N·m on the glass after heat ageing (lead 9.8) |
| Lower drum (PBT-GF30 V-0) | Outer face: 1.5 to 2.5° for VDI 24 to 27 (K14), or about 1° with a finer texture (`BOM_and_cost.md` 4.1 assumes 1°). Over the 18 mm skirt, 1° moves the bottom edge in by about 0.3 mm and 2.5° by about 0.8 mm (calc): check the inlet path stays ≥ 17 cm² | At the seam's lower lip edge, on purpose (2.3) | Ring of sub-gates under the deck, away from the lip. Not a diaphragm gate at the bellmouth throat: its trimmed vestige would sit on the lip that sets the running gap | Skirt 1.5 mm with an inner chamfer at the bottom edge; deck plate 1.3 mm | Warm graphite moulded in, VDI 24 to 27 outside; fine matte texture on the passage floor (lead 12.3 item 11) | (1) The 3 bayonet hooks (black PPS) are undercuts: lifters, or separate hooks fixed to the deck; windows through the deck would leak clean air into the fresh-air channel. (2) The bellmouth lip (R5) sets the running gap to a wheel mounted on a different part (the cap band's boss): ≥ 1 mm allowing for grommet sag (lead 9.8; section 9). (3) The lip is the free top edge of the cup: keep it round and flat (2.3). (4) The Hall pocket in the deck's inner flange (1.4 × 1.1 mm, 0.55 mm deep, 0.45 mm floor) and the 2.0 × 0.3 mm tail groove in the deck top are small cores: keep the pocket floor free of sink and the groove's edges crisp, so the potting fills flush |
| Cap band (PBT-GF20 V-0, with the aluminium plate moulded in) | 1.5 to 2.5° on the near-vertical side at VDI 24 to 27; the struts stand in the pull direction with about 1° for the fine texture | Inside the seam (the dark seam hides it, K14 §3.3) | The plate now fills the centre, so the old centre pin gate goes: gates in the boss ring under the plate (hidden; flow runs out round the plate's edge), or three sub-gates on the skin's underside. Check the weld lines on the top skin in a fill simulation | 1.5 mm skin; 1.0 mm left over the tail groove | Warm graphite VDI 24 to 27 outside; the passage roof and struts in fine matte texture, no paint, no second shot (lead 12.3 item 11; Issue 6) | (1) GF20 is above K14's ≤ 15 % guidance for show faces: fibre-bloom risk; check T1 shots. (2) Radial fibre orientation can dish the 0.5 mm crown; tune with ribs. (3) Struts: four, recessed 2 mm, standing straight in the mould pull, so no lifters (lead 12.3 item 10; `BOM_and_cost.md` has removed them). Three are 1.2 mm; the hollow **service strut** at 289° is 2.5 mm with a 2.0 × 0.4 mm slot and 0.25 mm side walls: one core pin, and ask whether the walls must be 0.4 mm (a 2.8 mm strut). (4) The hard axial stop to the lower drum that sets the passage width (2.3). (5) **The plate insert** (Ø40 × 1.5, anodised, knurled edge): located in the tool by pins or a ring, its top face flush with the skin and free of flash (the fan board sits on it), the PBT boss ring moulded onto its underside; preheat the insert to limit sink and moulded-in stress round it [recalled, general practice]. (6) The skin's underside groove (2.0 × 0.5 mm), the skin slot at r 21.5 and the Ø0.7 sensor hole in the seam roof at 295°: small cores and pins |
| Head shell, neck, service top cap (PBT V-0 family) | 1.5 to 2.5° at VDI 24 to 27; draft the side so the 23 mm disc does not read as two cones | Head: at the halo shadow gaps and the underside edge. Neck: at the end hidden by the head | Inside, under the board or the cap opening | 1.2 to 1.5 mm | Head warm graphite; neck black | (1) A family tool runs one colour per shot: the black neck needs its own cavity run or tool (spec Issue 13). (2) The light guide cannot share a PBT family tool (`BOM_and_cost.md` 6.1). (3) Battery access: CAD V4 uses a service top cap with one screw under the button; it must open with a common tool and keep IPX4 (spec Issue 12). Cross-head screw, not Torx (K11 audit: "common household tools"). (4) The neck's Ø47 bore passes the Ø33 fan board with room to spare (lead 12.6 item 1). (5) The heat shield's ring snaps into a 0.3 × 1.1 mm groove in the neck bore at z 35.0 to 36.1: a shallow internal undercut, usually stripped off the core; ask the moulder, or use a moulded ledge and a snap ring (`BOM_and_cost.md` 6.1 assumes no cost). (6) The bright ring on the head's underside (r 25 to 35, lead 12.7 item 5): an adhesive-backed aluminised film in a shallow recess, or a metallised coating (vacuum metallising on PBT usually needs a base coat [recalled]); its edge must not lift when wiped |
| Halo light guide (material open) | 0.5° on polished faces | At the inner edge, under the head | On the inner, non-optical wall. With three gates, the three weld lines fall under the three opaque dividers | 3 to 4 mm wide, 6 to 8 mm deep from LED to face (K14 §4.2) | Polished tool (SPI A2); light texture on the top face; inner surface textured | (1) The dividers need two-shot moulding or separate black inserts. (2) Uniformity ≥ 70 % per segment from a 50° view. (3) **Material and flammability class open** (lead 9.8): most flame-retardant polycarbonate grades carry a PTFE anti-drip additive (K11 §2.7), so ask for a non-PFAS grade or the lab's acceptance (section 9) |
| Floating cap (PBT) | 1° | Underside edge | Underside (snap-dome side) | 1.2 to 1.5 mm | As the head | Gap round the cap must be even: concentric datums, 0.1 to 0.15 mm (K14) |
| **Cartridge cap: cone, lip and ribs, skirt, chimney** (PP-GF30, ember orange) | 0.5 to 1°; **near zero on the chimney OD at the G4 land** | Under the nozzle lip and the skirt | Diaphragm gate inside the chimney base (hidden, symmetric fill; radial flow lays the fibres along the radial ribs) | 1.2 mm cone, 1.5 mm chimney | As moulded | (1) **The cone is the air-wash slot floor and the ribs set the nozzle.** Hold the rib height (2.04 mm at the lip; proposed ±0.1 mm) and the lip crest; vent the rib tips, which fill last; round the tips about R0.3 to 0.5 with a resin-rich skin (2.2). (2) The ribs are the only hard stop on the glass; the nut's posts at r 58 stand 0.4 mm clear (lead 12.4 item 10). (3) The flared chimney mouth underneath sets the 15.0 cm² clean-plenum entry. (4) The skirt carries the G5 bead, whose outer diameter sets the basket's 0.32 mm snap, and three key ribs above it at 30, 150 and 270° (1.0 mm wide; lead 12.6 item 13); a potting trough joins the frame. (5) The bayonet ramp brings the ribs onto the glass only in the last 5° of the turn, and the ears hold the preload at the cap's working temperature (1.3): the ramp and the end-of-turn detent are still to be drawn (2.1); check after S2 that the ribs still reach the glass. (6) Three magnet pockets in the chimney rim at 49, 169 and 289°, with 0.25 mm walls: insert-mould the magnets, or give each pocket a lug on its outer face (`electronics.md` B6). (7) Consistent orange is harder with glass fibre; set a colour plaque. (8) LSR does not bond to PP, and a hot LSR mould may distort PP (Issue 8). (9) An exchangeable insert for the lip crest and the rib height, for the 1.5 mm-nozzle variant (lip crest 0.5 mm higher, ribs 0.5 mm shorter; lead 12.5 item 11; 4.2) |
| **Frame** (PP-GF30; flame-retardant or metal open) | 0.5 to 1° | At the frame's mid-height | Two or three sub-gates on the outer wall, away from the bottom edge | Ring 1.0 mm (r 72.0 to 73.0), 10 mm tall; bottom flange 1.0 mm from r 66; comb ribs 1.4 × 1.0 mm [CAD V4] | As moulded | (1) **The bottom flange is the sealing face on the basket's ledge ring (G10, a 2.0 mm land):** flat (proposed ±0.1 mm), no flash, no gate vestige; a compliant lip for the 1.5 mm spring travel is expected there (2K, an allowance until it is detailed; lead 12.4 item 10). (2) The comb slots hold pleat tips at 2.5 mm pitch: teeth about 1 mm wide in glass-filled resin are a fine EDM detail with fill and tooth-breakage risk; check T1 shots. (3) Combs on the dirty (bottom) face only; up-flow pushes the pleats toward the clean face (Issue 10). (4) The 0.9 mm potting ring (Issue 13). (5) Same family tool as the cap (`BOM_and_cost.md` 6.1) |
| Fan wheel (PA66-GF30 or PPS-GF30; fan maker's tool) | 0.5 to 1° | Between back-plate and shroud if two-piece (5.4) | Centre diaphragm gate in the hub: symmetric fill and weld lines, so the wheel starts near balance | Blades 1.0 mm | As moulded | Closed shroud: two-piece and ultrasonically welded, or a complex tool (K04 §7.1). Balance and material notes in 5.4 |
| **Rim** (platinum silicone; compression moulding or LSR injection, 2.5) | 1 to 3° | Off the four seat faces (the seal fin's foot and the three seats on the outer land), off the U-channel lips and off the trim band's groove and lips | LSR: cold-runner gates on the underside of the brim; compression: no gate; vents and flash lines away from seal faces | 0.8 to 1.2 mm in the lips and brim; the fin 2.4 mm at the root to 1.2 mm at the foot; a corner block under the glass edge, cored from inside [CAD V4] | Matte | (1) The 13 mm seal fin fills last: vent its tip off the contact line, or trapped air leaves voids. (2) The cored corner block must not leave blind pockets open to the dome: they hold grease and dishwater (K09 §6). (3) The 1.1 mm brim takes its stiffness from the steel band, so the all-silicone fallback needs a stiffer brim, by a tool insert or its own profile (Issue 16). (4) The groove for the trim band and the two lips over its edges are cavity shape (lead 12.4 item 13): hold the groove to the band (proposed: 0.2 to 0.3 mm of grip at each lip), keep flash off the lips, and if the band is insert-moulded, locate it on pins so it cannot float. (5) Thick sections need a long cure; post-cure 4 h at 200 °C. (6) Compression moulding or LSR injection: both quoted (lead 12.4 item 12). (7) The rim is the largest mass lever: coring it out (an estimated 15 g or more) is the lead's first step to take mass out in the tooling phase (lead 12.6 item 9) |
| G1, G2 (LSR) and G3 (LSR lip, r 36.0 to 37.4) | — | Flash off the sealing lips | LSR injection | G1, G2 **1.5 to 2 mm** (lead 9.8); CAD V4 draws 1.2 mm | — | Cones matching the 15.5 to 19° glass slope; squeeze and tolerance in 2.5. The thicker gaskets add 2 to 6 g (spec 4.2) |

### 5.3 Stamped parts not covered in section 2

**Basket hem.** The top of the basket drum is folded inward into a hem (r 74.0 to 73.30, 0.35 mm high) with three 1.3 mm notches (lead 12.6 item 13). A fold with a gap inside holds dishwater and grease, and the electropolish and passivation may not reach into it. Ask the stamping house for a hem folded tight, so that nothing enters, or open enough to drain; check after the 300 dishwasher cycles (S4). Its inner diameter sets the 0.32 mm snap over the G5 bead: hold it (proposed ±0.05 mm).

**Inlet guard (part 13).**
- Blank it from 0.5 mm perforated 304: Ø4 holes on a 4.8 mm hexagonal pitch, 63 % open, about 0.8 mm webs (est.); r 36.95, at z +9.5 to +10.0.
- It is 3.80 mm below the wheel, which meets ISO 13857 for holes of 4 mm or less (K11), and **1.25 mm above the carbon plug**, against the 3 mm the spec asked (lead 12.2 item 9; tracked). The exhaust sensor now hangs from the seam roof (2.3), so the gap no longer has to take it.
- **No thermostat on the production guard** (lead 12.6 item 8): a standard body there would block part of the fan inlet. The taller Rev A drum keeps one on its guard (4.6).

### 5.4 Fan wheel and balance

- **Duty points** [model D4]: Low 89 Pa at 3,976 rpm, Medium 125 Pa at 4,741 rpm, High 216 Pa at 6,277 rpm; the 8 W limit holds High a little below 6 L/s when the filter is due (lead 12.4 items 2 and 5). The fan maker is asked to check the four struts (uneven spacing allowed) for a tone with its wheel; test A5 listens for it (lead 12.5 item 10).
- **Motor leads.** Ask for a hollow stator stem (bore about Ø2) for the three leads (2.4; lead 12.6 item 1), and, for comparison only, a motor with its driver built in and wound for the cell voltage (lead 12.6 item 11).
- **Construction.** The wheel is Ø80 with a closed shroud and 11 blades 1.0 mm thick. A closed shroud needs either two parts (blades on the back-plate, then a separate shroud ultrasonically welded) or a complex tool (K04 §7.1). Balance after welding.
- **Gate.** A centre diaphragm gate keeps the weld lines symmetric.
- **Blade spacing.** The blades are unevenly spaced (±4°) to spread the tones. Choose a modulation pattern whose mass centre lies on the axis. Then the moulded wheel starts close to balance and needs little correction (est.).
- **Balance grade.**
  - G2.5 per ISO 21940-11: residual unbalance 0.12 g·mm for a 30 g rotor balanced at 6,000 rpm (spec 5.1, K04 §7.2).
  - The highest speed in the 1-D model is about 7,370 rpm (High on gas with the filter due, LOW confidence; `v2_fix.md`). G2.5 there is about 0.10 g·mm (calc). **State the balance speed in the fan RFQ** when it is re-issued with the D4 points.
  - 0.12 g·mm on a 40 mm radius is about 3 mg. Correct it by removing material at dedicated balance lands on the back-plate and shroud rims. No balance putty: it must survive 120 °C.
  - A wheel this narrow (about 10.5 mm against 80 mm) is usually balanced in one plane [recalled]. Let the fan maker decide.
  - Balance every wheel and record the result by lot.
- **Isolation.** Size the grommets for G6.3 or worse, not G2.5 (K04 audit). Films of grease or condensate weigh tens of milligrams, far more than the balance tolerance. This wheel sees only filtered air, which helps.
- **Running gap.** At least 1 mm to the bellmouth, allowing for grommet sag (lead 9.8). A mount tuned to 20 Hz sags about 0.62 mm under 1 g (calc): at a 90° tilt that is most of the 1.09 mm nominal gap [CAD V4]. The wheel hangs from the cap band's boss and the bellmouth is on the lower drum, so the gap also depends on how the two drum mouldings stack (2.3). Section 9 tracks it.
- **Material** (the spec allows PA66-GF30 or PPS-GF30).
  - PA66-GF30 grows 0.3 to 0.6 % with moisture (K12 audit). At the shroud eye (r about 26) that is about 0.08 to 0.16 mm of radial growth, 8 to 16 % of a 1 mm gap; at the tip (r 40) it is 0.12 to 0.24 mm (calc). Axial growth also changes the overlap with the bellmouth, and uneven growth shifts the balance.
  - The exhaust carries steam (dew point about 47 °C at Medium [CFD coupled; the 1-D model gives the same]), and K11 advises against PA66 in steam service (hydrolysis).
  - If PA66 is chosen, condition the wheels before balancing and check the gap at saturation. PPS-GF30 does not grow.

---

## 6. Supplier specifications (RFQs)

Every size below is CAD V4 as built. Send each with a one-page 2-D drawing of the part made from CAD V4, under a signed agreement (section 8.3 question 3). Tolerances marked "proposed" must be checked against the mating parts in CAD. Ask each supplier for its own price; the cost model's estimates are in 6.0 for your comparison only.

### 6.0 Prices quoted in this document

Every price in this document comes from the cost documents (`docs/BOM_and_cost.md` at D4, final reconcile; `docs/_d4_pending/cost_canonical.json`; `docs/bom_prototype.csv`) and is collected here, so that the sections above and the RFQs below can refer to it. Every one is an estimate, recalled or unverified: no supplier has quoted a V2 part. The RFQs ask the suppliers for their own prices; do not send them ours.

How to read this table: one row per BOM line, ex-works component price in USD before scrap, labour and the contract manufacturer's overhead, at three volumes; the status word is the cost document's.

| BOM line | Part | $ @1k | $ @5k | $ @10k | Status |
|---|---|---|---|---|---|
| 1 | Dome glass 3.0 mm | $3.35 | $2.75 | $2.52 | no change (same print pass) |
| 2 | Stepped rim (compression moulded, groove and lips for the band) | $2.69 | $2.17 | $1.98 | unverified (by weight) |
| 2a | Trim band, inlaid | $0.95 | $0.72 | $0.64 | unverified |
| 5 | Gaskets G1, G2 | $0.37 | $0.28 | $0.25 | unverified |
| 6 | Stepped basket (holes cut after forming) | $3.88 | $3.29 | $3.06 | unverified (process build-up, basket_elements) |
| 7 | Flame-trap sleeve, seam-welded | $0.85 | $0.73 | $0.69 | unverified |
| 8 | Cartridge, fitted (factory price) | $3.06 | $2.41 | $2.17 | unverified (element build-up) |
| 9 | Lower drum | $1.01 | $0.77 | $0.69 | unverified (by weight) |
| 10 | Cap band with the aluminium plate insert | $1.22 | $0.93 | $0.83 | unverified |
| 11 | Head shell, neck, top cap, heat shield, bright ring | $1.26 | $0.95 | $0.84 | unverified |
| 13 | Inlet guard and felt | $0.45 | $0.34 | $0.30 | unverified |
| 14 | Fan (wheel and motor) | $4.50 | $3.55 | $3.20 | no price change (K04 band, recalled) |
| 16 | Head board and fan board (PCBA) | $7.64 | $6.14 | $5.59 | unverified (125 C parts not confirmed) |
| 17 | Main flex, tail, sensors, fire thermostat, small parts | $1.37 | $1.08 | $0.97 | unverified |
| 18 | Packaging (box 355 × 355 × 160 mm, tray, collar, manual, cable) | $3.40 | $2.78 | $2.55 | unverified |
| — | Labour (assembly, test, pack; set-up and engineering included) | $3.00 | $2.60 | $2.20 | estimate (K12 rates) |
| | **Materials, whole lid** | **$42.31** | **$34.02** | **$30.98** | |

How to read this table: the hard production tools this document refers to, with a cheaper bridge tool for a first run of 1k to 3k lids, in USD.

| Tool | Production tool | Bridge option | Note |
|---|---|---|---|
| Basket: draw, restrike and trim-hem dies; rotary laser fixture; ledge weld fixture | $9,500 | $9,500 |  |
| Sleeve: cone-forming and seam-weld fixture | $1,000 | $1,000 |  |
| Cartridge cap, chimney (three magnet pockets) and comb frame, family tool | $8,500 | $8,500 | first D4 costing: $8,000 |
| 2K seal over-mould (G4, G5 and a lip at the G10 joint, an allowance) | $4,000 | $4,000 | first D4 costing: $3,000 |
| Honeycomb round die | $2,000 | $2,000 |  |
| Round-cut, comb-loading and potting fixtures | $2,000 | $2,000 |  |
| Lower drum (seam lip on the parting line; Hall pocket and tail-groove cores) | $9,800 | $4,200 | first D4 costing: $9,500 |
| Cap band (straight struts, no lifters; service-strut core pin; plate insert location) | $8,000 | $4,000 | first D4 costing: $9,000 |
| Head, neck, top cap and floating cap family | $11,000 | $5,000 |  |
| Rim, compression tool (groove and lips for the band are cavity shape) | $3,500 | $1,500 |  |
| Trim band: edgewise roller, weld, flattening and brushing fixtures | $2,500 | $2,500 |  |
| Gaskets G1, G2 (LSR) | $3,000 | $1,000 |  |
| Glass jig and frit screen | $2,000 | $800 |  |
| Inlet guard die | $1,500 | $1,500 |  |
| Fan wheel | $5,000 | $5,000 |  |
| Motor NRE (hollow stator stem; integrated-driver option asked) | $3,000 | $3,000 |  |
| End-of-line fixtures (flow, rpm, leak; board-set power and interlock test through the flexes and the tail) | $3,500 | $3,500 |  |
| Packaging: pulp tray tool, box and collar dies | $3,000 | $3,000 | first D4 costing: $2,500 |
| **All hard tooling** | **$99,800** | **$74,500** | about ±30 % |

How to read this table: the ways to make the basket's 717 holes (2.1), with the perforation step alone, what it does to the basket price against the costed route, and the extra hard tooling.

| Route for the cone holes | Perforation step @1k / @10k | Basket line against the costed route @1k / @10k | Extra hard tooling |
|---|---|---|---|
| A. Laser after forming, rotary / 5-axis head with a scanner (costed) | $1.20 / $1.06 | +$0.00 / +$0.00 | - |
| A, slow: plain 5-axis head, about 0.2 s a hole | $2.20 / $1.93 | +$1.25 / +$1.09 | - |
| B1. Perforate the flat blank on a flat-bed laser (fly-cutting, about 0.04 s a hole), then draw | $0.32 / $0.28 | -$1.10 / -$0.98 | - |
| B2. Perforating die with 717 pins in the blanking station, then draw | $0.10 / $0.06 | -$1.37 / -$1.25 | $8,000 |
| C. Cam (wedge) pierce die after forming, indexed sectors, punches normal to the cone | $0.30 / $0.20 | -$1.12 / -$1.08 | $15,000 |
| D. Three pieces: drawn drum and flange, a cone rolled from stock perforated R1.5 T2.0 coil, a dish; two laser seams | $0.75 / $0.60 | -$0.56 / -$0.58 | $2,000 |

How to read this table: the cost of one lid at each production volume, from `cost_canonical.json` and decision record 12.7 item 1, step by step from the factory gate to the backer's door; 25 % import duty is the reference case. Estimates, not quotes.

| Quantity (USD) | 1k units | 5k units | 10k units |
|---|---|---|---|
| Materials per lid | $42.31 | $34.02 | $30.98 |
| Ex-works per lid (factory gate) | $54.31 | $42.14 | $37.50 |
| Landed per lid in a US warehouse, 25 % duty | $77.07 | $57.93 | $51.30 |
| Landed per lid, 10 % duty | $67.35 | $50.05 | $44.12 |
| Delivered to the backer per lid, 25 % duty | $97.40 | $77.50 | $70.59 |
| Cartridge, factory price | $3.06 | | $2.17 |

**One-time costs** (lead 12.7 item 1): hard tooling $99,800 (bridge option for a first run, $74,500); all one-time costs $210,506 ($41,821 before a campaign, $168,685 after); prototypes $5,613.98 (Gate 0 $707.39, Rev A $1,454.17, Rev B $3,452.42; the optional items, $747, not included).

**Price: two ladders, side by side** (lead D8, 12.3 item 14 and 12.7 items 2 to 4). The founder decides the prices. How to read this table: one column per ladder; the last rows say what one backer leaves toward the one-time costs at 5k units and how many backers a campaign needs to pay for delivery.

| | D8 ladder (decision record D8) | **Higher ladder: recommended, not yet confirmed by the founder** |
|---|---|---|
| Retail / launch / limited early bird (about 300) | $99 / $89 / $79 | $109 / $99 / $89 |
| Left per backer at 5k units, retail / launch / early bird | $11.87 / $3.92 / -$4.03 | $19.82 / $11.87 / $3.92 |
| Backers needed to pay for delivery | about 15,825 | about 9,400 |
| Cartridge | $9.99 each; $24.99 for three | Unchanged |

**What these numbers say** (lead 12.7 items 3 and 4). About 9,400 backers on the recommended ladder is about three times what the nearest comparable campaign reached. A later shop price needs about $111 on the founder's own site and about $117 on Amazon at 10k units after the cost-down, so $109 retail is itself tight. The $10 price step is needed and is not enough on its own: a pilot run first, outside money, or the cost levers remain part of any plan. The levers named by the lead are a motor with a built-in driver (about $2 ex-works), perforating the basket blank flat before forming (about $1.50; route B1 or B2 above) and the all-silicone rim (about $0.90). The price is the founder's decision.

How to read this table: the prototype shopping-list rows this document names (`bom_prototype.csv`), with the unit price, the quantity and the subtotal in USD.

| Row | Item | Unit price × quantity | Subtotal |
|---|---|---|---|
| G0-13 | Sealing silicone | $15.00 × 1 | $15.00 |
| G0-22 | Donor mini-pleat panels for the test cartridges | $25.00 × 3 | $75.00 |
| G0-23 | Potting silicone for the cut discs | $15.00 × 1 | $15.00 |
| RA-31 | Flame-trap mesh | $20.00 × 1 | $20.00 |
| RA-32 | Gasket sheet | $11.65 × 2 | $23.30 |
| RA-34 | Casting silicone | $41.29 × 1 | $41.29 |
| RA-35 | Cartridge build consumables | $20.00 × 1 | $20.00 |
| RA-46 | Fan-supply switch | $5.00 × 1 | $5.00 |
| RA-47 | S1 heater | $1.00 × 2 | $2.00 |
| RA-51 | Seam inserts for the Rev A drum | $10.00 × 1 | $10.00 |
| RA-52 | Spare cartridge cap with a 1.5 mm nozzle | $10.00 × 1 | $10.00 |
| RA-53 | Stepped basket and guard blanks, 2 sets | $45.00 × 2 | $90.00 |
| RA-56 | S1 fan-board stand-in RF | $3.00 × 2 | $6.00 |
| RA-57 | Neck heat shield SH for S1 | $12.00 × 1 | $12.00 |
| RA-58 | Low-emissivity film UF for the head underside | $8.00 × 1 | $8.00 |
| RA-59 | Second bench supply for S1 | $45.00 × 1 | $45.00 |
| RA-62 | Hall field check | $45.00 × 1 | $45.00 |
| RA-63 | Fire thermostats TH1 for the Rev A guard | $2.00 × 3 | $6.00 |
| RB-01 | Clear dome | $96.61 × 1 | $96.61 |
| RB-02 | Printed puck and head, 2 sets | $90.00 × 2 | $180.00 |
| RB-04 | Custom head board, 5 assembled | $300.00 × 1 | $300.00 |
| RB-13 | OEM cartridge samples | $400.00 × 1 | $400.00 |
| RB-14 | Tempered glass samples, factory A | $420.00 × 1 | $420.00 |
| RB-15 | Tempered glass samples, factory B | $420.00 × 1 | $420.00 |
| RB-17 | Basket finish (optional) | $150.00 × 1 | $150.00 |
| RB-24 | 12.5 in seat rim ring | $20.00 × 1 | $20.00 |
| RB-26 | Hole ring in the PC dome | $25.00 × 1 | $25.00 |
| RB-27 | Fan boards, plates and flexes for the in-head board, 5 of each | $150.00 × 1 | $150.00 |
| RB-30 | Stepped basket, second iteration, 2 sets | $45.00 × 2 | $90.00 |
| RB-32 | Machined seam-lip inserts, 0.2 mm and 0.5 mm edges | $60.00 × 2 | $120.00 |
| RB-33 | Vacuum-formed clear dome on an R 172 form (optional) | $150.00 × 1 | $150.00 |
| | **Prototype totals, required items with duty** (the optional items, $747, not included): Gate 0 / Rev A / Rev B / together | | $707.39 / $1,454.17 / $3,452.42 / $5,613.98 |


### 6.1 RFQ specification: tempered glass dome

Candidate factories, to get two good answers: Chaozhou Shixing, Fujian Master Xiao, Yongkang Proshui, Meanco [all WEB P04]. One merged glass RFQ with `build_and_test_plan.md` 3.12. How to read this table: one row per requirement to send.

| Item | Specification |
|---|---|
| Part | Tempered soda-lime glass dome for a cookware lid. **One centre hole only: no knob, vent or other holes** (there is no hole ring in the production design, lead 12.2 item 6) |
| Size and form | Ø280 mm. Spherical cap R 172 mm: the edge sits 66 mm below the hole edge (lead 8.2). Your stock high-dome form with a 62 to 68 mm rise is acceptable: tell us its R and rise (we check the food room with it) |
| Outside diameter tolerance | Please state it. Proposed: ±1.0 mm (±1.5 mm acceptable if the rim fit passes) [recalled K12: ±1.0 to 1.5 mm typical] |
| Thickness | **3.0 mm nominal. Please quote 3.0 mm only** (lead 12.4 item 14). State the tolerance (float glass is typically ±0.2 mm [recalled]). If you can only offer 3.2 mm, tell us: that quote comes back to our engineering lead before anything is ordered |
| Rise tolerance | Please state it. K12 expects ±1.5 to 2 mm [recalled] |
| Hole | One centre hole Ø92 ± 0.5 mm, concentric with the OD within ±1.0 mm. Cut before tempering. Fine-ground and polished bore, arrised 0.5 to 1 mm on both faces. **No chip over 0.5 mm** |
| Clamp zone, r 46 to 56 | Our gaskets are 1.5 to 2 mm thick and squeeze about 0.4 to 0.5 mm (est.). **State the waviness you hold in this ring zone** (K12 expects 0.5 to 1 mm near a large hole). The clamp must hold the hub against 3 N·m of twist, so no coating or print on the inner face in this zone |
| **Rib contact ring, r 72 to 77, inner face** | Twelve small plastic ribs on our filter cap touch the inner face here: they are the only hard stop of the filter against the glass and set a 2.0 mm air gap. **State the height tolerance and waviness of the inner face at r 76 relative to the clamp zone.** No coating or print on the inner face here. We will run 500 fittings of the cap on samples and inspect for marks (2.2; lead 12.4 item 10) |
| Edge | Ground and arrised (pencil or C-edge). No chip over 0.5 mm |
| Temper | Fully tempered. Surface compression ≥ 69 MPa (the ASTM C1048 fully-tempered level; ASTM C1464 covers bent glass), or your EN 12150-1 or GB 15763.2 equivalent. Send polariscope or stress data, including the zone round the hole |
| Fragmentation | Your standard (EN 12150-1 or GB 15763.2). State the count you reach at 3.0 mm in a 50 × 50 mm square, **including one square at the hole**. EN 12150-1 is recalled as asking 15 particles for 3 mm against 40 for 4 to 12 mm [recalled K10 audit, VERIFY-NEXT 27]; state yours |
| Thermal shock | ΔT ≥ 180 K: heat, then quench in 15 to 20 °C water, no fracture. State your method. We repeat it 5 times on our samples (spec S4, whose "from 180 °C into a cold rinse" is only about 160 K: Issue 19) |
| Impact | State your ball-drop test (ball mass, height) [recalled K10 as 227 g or 500 g from 0.5 to 1.0 m, LOW] |
| Heat-soak (EN 14179-1) | Quote as an option. Advice differs: K11 and K12 favour heat-soaked lots; the K10 audit says nickel-sulphide breakage is rare at this mass and edge quality matters more |
| Frit | Lead- and cadmium-free graphite ceramic frit, **outer (convex) face only**: a 20 mm band round the hole (r 46 to 66), an 8 mm band at the edge (r 132 to 140), one alignment dot at the hole. Fired during tempering. Send a lead/cadmium test report on the frit. Run fragmentation and thermal shock on fritted samples: frit can lower the surface strength of the printed area [recalled K14: 30 to 50 %, LOW], and gasket G1 clamps on this band |
| Optical | No stones, bubbles or scratches visible at arm's length under diffuse light in the clear area (proposed; agree a limit sample) |
| Marking | None on the food (inner) side. Any fired mark (brand, maximum temperature, "not for oven" pictogram, K11 §12.6) on the outer face only, on the lead's decision |
| Rim (option) | Quote fitting our stepped rim with its inlaid steel trim band (6.2), or your own heat-stabilised platinum-silicone universal rim for 10, 11, 12 and 12.5 in pans for samples |
| Food contact | Declarations for the glass and the frit (US and EU 1935/2004) |
| In writing, please | The largest centre hole you have tempered in a 280 mm and a 300 mm dome. Do you accept Ø92 in Ø280 × 3.0 mm? If not, quote Ø300 × 3.0 mm with a Ø100 hole (lead D2 fallback) |
| Quantities | 5 to 10 samples at 3.0 mm; prices at 1k and 5k; MOQ; sample and production lead times; tooling if a new bending mould is needed. Our targets: samples ≤ $30, production ≤ $3.5 at 1k (spec G1); the prototype sample lots are RB-14 and RB-15 (6.0) |
| Packing | Each piece in a rigid carton, edge protected |

Web anchors: stock 30 cm lids at about $1.10 to 1.30 with a steel rim; silicone-rim lids at $1.60 to 3.00 FOB at MOQ 1k to 2k, some of them smaller 20 to 24 cm lids [WEB P04]. No listing advertised a custom 100 to 110 mm centre hole, the sizes searched [WEB P04].

### 6.2 RFQ specification: silicone rim (and the small seals)

How to read this table: one row per requirement to send.

| Item | Specification |
|---|---|
| Part | Stepped universal rim for a Ø280 glass dome, permanently fitted. Seats for 10, 11, 12 and 12.5 in pans at r 128 / 139 / 149 / 158 mm, **all four on one seat plane** (the lid sits at the same height on every pan). Rim r about 124 to 166 mm (lid OD 332 mm). Send our rim section drawing |
| Profile (from our CAD) | A U-channel on the glass edge: a top lip from r 137 over the glass (1.2 mm thick at the glass edge, feathered to 0.3 mm), 1.2 mm round the ground edge, a 0.8 mm grip layer under the glass from r 124 to the edge. A **seal fin** under the glass for the 10 in pan: outer face r 131, about 13 mm tall, 2.4 mm thick at the root tapering to 1.2 mm at the foot, 1.4 mm foot. An outer land on the seat plane for the 11, 12 and 12.5 in seats, with a locating rib inside each seat (2.0 mm tall, 1.0 mm tip, 30° lead-in; 1.5 mm on the 10 in seat). A brim that carries the steel trim band in a groove, ending in an R2 bullnose at r 166. A land plate 1.2 mm under the glass edge, with the corner block cored from inside |
| Material | Platinum-cure silicone, heat-stabilised: state continuous and intermittent ratings; we need ≥ 250 °C intermittent. 55 ± 5 Shore A. **No peroxide cure.** Silicone, not TPE |
| Process | **Quote both:** (a) compression moulding of a platinum-cure high-consistency silicone (HCR), one cavity; (b) LSR injection, one cavity (lead 12.4 item 12: the rim may be compression moulded; liquid silicone rubber is for the small seals). Flash and vents off the four seat faces, the U-channel lips and the band's groove and lips; vent the fin tip. An LSR tool for a ring this size is recalled at $15k to 40k [recalled K10, LOW]; K12: LSR pays back only above about 20,000 to 50,000 a year |
| Mass | The rim is the lid's largest mass lever: please propose how far it can be cored out (we estimate 15 g or more) without losing the seal or the fin's stiffness (lead 12.6 item 9) |
| Colour and finish | Warm grey, matte. Colour plaque to approve. Expect slow darkening at the pan seat (K12) |
| Post-cure | ≥ 4 h at 200 °C. Send the record per lot |
| Glass fit | Stretch or press fit, **no adhesive, no overmoulding onto the glass** (K10). Quote your groove interference. Advice differs: K10 suggests a groove 1 to 2 % smaller than the glass OD; K09 asks 4 to 5 % pre-stretch and at least 8 mm of glass engaged. Proposed: hot pull-off test after heat ageing (K09 §6) |
| Trim band (baseline) | Our 304 band: a flat ring 0.3 × 5 mm at r 157.4 to 162.4, brushed #4, **inlaid in a groove of the rim with both steel edges covered by silicone lips, so that no steel edge is exposed; no adhesive** (lead 12.4 item 13). Quote both ways: (a) the band snapped into the moulded groove on a fixture; (b) the band insert-moulded in the rim tool. Tell us the lip grip you can hold on each edge (we propose 0.2 to 0.3 mm). Also quote the all-silicone variant (10 g lighter): its brim needs its own stiffness without the band (Issue 16) |
| Tests | Hardness; the seat plane and every seat (proposed ±0.5 mm); the fin free of voids (section a sample); compression set at 200 °C (proposed: ASTM D395 method B); band hold (pull-out) after heat ageing at 200 °C (proposed); 300 dishwasher cycles on a sample with the trim band (spec S4: the band stays in its groove under both lips, no corrosion, no trapped water) |
| Food contact | FDA 21 CFR 177.2600 extraction and LFGB (BfR XV volatiles ≤ 0.5 %, taste and odour) reports **for this colour**. Test at the worst-case temperature: a rim on a searing pan can pass 200 to 230 °C (K11 §5.4). REACH: D4, D5, D6 below 0.1 %. PAH ≤ 1 mg/kg if carbon black is used. No PFAS |
| Small seals, same RFQ | G1 and G2: **LSR**, platinum-cure 50A, **1.5 to 2 mm**, conical to the 15.5 to 19° glass slope at r 46 to 56 (lead 9.8). G3: LSR lip ring, r 36.0 to 37.4, for the deck (it sits on the hub's well rim). If the cartridge seals become separate rings (Issue 8): G4 chimney lip ring (0.4 mm interference in a Ø70.4 bore), G5 skirt bead ring (outer Ø73.62: it is also what the basket snaps over) and a compliant lip for the frame's ledge joint G10, in LSR, sized to our cap drawing. No check-skirt. Same food-contact reports |
| Quantities | Samples; 1k, 3k, 5k; MOQ; lead time; tool ownership in writing |

**Prototype.** The first prototype uses a donor all-silicone universal rim (lead §8.4); the donor lids seen fit 10 to 12 in pans [WEB P04]. Cast the 12.5 in seat ring in a printed mould (lead 9.7; RB-24) with a casting silicone on its maker's food-safe list, such as Smooth-On SORTA-Clear 37 (RA-34) or Smooth-Sil 940 (21 CFR 177.2600(e) when properly post-cured) [WEB P04]. Post-cure as the maker says before any food contact.

### 6.3 RFQ specification: filter cartridge

How to read this table: one row per requirement to send; section 2.2 explains each piece.

| Item | Specification |
|---|---|
| Part | Single replaceable cartridge: a **flat round mini-pleat disc with up-flow**, potted into a comb frame and to an ember-orange cap. The cap's top is the floor of our air-wash slot and ends in a **nozzle lip with 12 ribs that touch our glass**; its chimney carries a carbon honeycomb plug, three bayonet ears, three magnets and a lip seal. The frame's bottom flange **seals on a steel ledge** in our basket (joint G10), so there is no gap round the filter. Our steel basket snaps onto the cap's skirt. The whole dirty-to-clean boundary is inside the part: the cap, the chimney and the perimeter potting. Send our cartridge drawing and half-section |
| Pleat pack | Straight parallel pleats. **Pleat field Ø138 mm in a Ø146 frame.** Pleat depth 10 mm (z −21 to −31). Pitch 2.5 mm, about 55 pleats, mouths about 1.4 mm. Media in the field 0.108 m² before potting (our CAD); our airflow model assumes **about 0.10 m² active** after a 1.5 mm potting band and the comb teeth (0.102 m², range 0.093 to 0.107; lead 12.4 item 6): **tell us your net usable area**. Flow from below, up through the pack; the dirty face is the underside. Media velocity at our Medium flow about 3.9 cm/s on the active area at room temperature, 5.0 cm/s on the hot gas [model D4] |
| Pleat spacing | Moulded combs in the frame; **no hot-melt beads** (lead 9.2). Our CAD has two comb ribs (1.4 × 1.0 mm) on the dirty face. Tell us where your combs go; we prefer support on both faces. Show that the pack holds its pleat spacing at 570 Pa, twice our highest working pressure (the fan's static pressure at High with the filter due, 283 Pa [model D4]) (proposed) |
| Media | Wet-laid glass microfibre, F9/E10-low grade, laminated between two PET spunbond scrims (0.55 mm total). Flat-sheet Δp 40 to 50 Pa at 5.3 cm/s. Report efficiency at 0.3 µm and 5.3 cm/s **both charged and after IPA discharge** (ISO 16890-4 or EN 1822-5 style); MPPS ≥ 70 % mechanical. Binder type, its temperature rating (≥ 120 °C) and its wet strength. **No fluorochemical finish, no antimicrobial treatment.** State fibre-shedding behaviour. A media with lower resistance at the same efficiency is welcome: the media takes about 42 % of our fan pressure, and it is our first lever on noise (lead 12.4 item 3) |
| Pack pressure | Media + pleat channels about 37 Pa at 4.0 L/s on a cold bench in our model [model D4]; proposed acceptance ≤ 41 Pa (spec F1 sets the final limit); measured on our fixture |
| Potting | Polyurethane or silicone **rated 140 °C or more in service** (lead 9.2). Our CAD leaves a **0.9 mm ring** between the pleat field and the frame wall, over the full 10 mm depth: tell us your minimum gap (Issue 13). Name the grade and show the rating: filter-grade 2-part PU is recalled at 80 to 110 °C (some 120 °C) [recalled K06 A4]; reactive PUR end-cap adhesives exist but no service rating was found [WEB P02]. Silicone: neutral- or addition-cure only, never acetoxy (K06). It must seal every cut pleat end and join the frame to the cap skirt. PP is hard to bond: say how you key or treat it. State the embed depth, the cure schedule, any cure inhibition by the media, and the potting mass |
| Frame | Ø146 ring (r 72.0 to 73.0), 10 mm tall, 1.0 mm bottom flange from r 66, two comb ribs; PP-GF30 as our baseline, same tool family as the cap. **Also quote a flame-retardant grade (non-halogen, non-PFAS) and a stainless frame** (lead 9.8): the test lab decides which we need. **The bottom flange is the sealing face** on our 0.4 mm steel ledge, a 2.0 mm land: flat to ±0.1 mm (proposed), no flash, no gate vestige. The joint is flame-quenching, not gas-tight: the gap must stay under 0.5 mm over the 2 mm land (lead 12.4 item 11) |
| Carbon | Extruded activated-carbon honeycomb, coconut-shell base, 200 cpsi, **Ø66 × 22 mm**, about 26 g at 0.35 g/cm³. Certify the carbon fraction and CTC ≥ 60 % or iodine number ≥ 1,000 mg/g (K06 A8). Water-resistant grade. Seal its skin to the chimney wall with the potting silicone. No loose fines. Send a UN self-heating (N.4) test statement so that refills ship as ordinary goods (K11 §3.1). Also quote a 15 mm plug (a noise lever, lead 12.4 item 3) |
| Cap and chimney | PP-GF30, heat-deflection ≥ 140 °C at 0.45 MPa (we prefer ≥ 150 °C, Issue 12), heat-stabilised, food-contact grade (the cap's top is a drip-back surface, 1.4); rated 120 °C continuous (lead 9.4). One moulding: **cone** from (r 42, z −13.5) to (r 74, z −17.9), raised to z −12.7 inside r 40, wall 1.2 mm; **nozzle lip** at r 76 with its crest 2.0 mm below our glass; **12 ribs**, 1.0 mm wide, r 72.5 to 76, 2.04 mm tall at the lip (proposed ±0.1 mm), tips rounded about R0.3 to 0.5 with no exposed fibre (2.2); skirt r 72.0 to 73.2 down to z −21 with the G5 bead outside (outer Ø73.62) and **three key ribs** above it (1.0 mm wide, to r 73.55, at 30, 150 and 270°: our basket's notches fit over them); **flared chimney mouth** underneath giving 15.0 cm² at r 33; chimney r 33.5 to 35.0, z −13.75 to +8.25; 3 bayonet ears (r 34.7 to 36.0, 8° wide) for L-slots with a 20° turn; three magnet pockets in the chimney rim; the nut's posts stand 0.4 mm clear of the cap at r 58. Ember-orange colour plaque. State the UL 94 class |
| How the cartridge sits against the glass (please answer) | The 12 ribs are the **only hard stop** against our glass (lead 12.4 item 10). The ledge seal under the frame gives the preload and must take up **1.5 mm of travel** for glass waviness: propose how (we expect a small compliant LSR lip on the frame's bottom flange, moulded in the seal shot). Our bayonet ramp brings the ribs onto the glass only in the last 5° of the turn. (1) How do you hold the rib height and the tip radius? (2) Can the rib height and the lip crest be set by an exchangeable insert, for **a spare cap variant with a 1.5 mm nozzle** (lip crest 0.5 mm higher, ribs 0.5 mm shorter; lead 12.5 item 11)? Quote 20 of those caps. (3) We will run 500 fittings on glass; if the glass-filled ribs mark it, the tips get a softer insert: say how you would make one |
| Seals | G4 chimney lip (0.4 mm interference in a Ø70.4 bore), G5 bead on the skirt (r 73.21 to 73.62 against our basket at r 73.65; our basket's hem, inner r 73.30, snaps over it with 0.32 mm of interference) and the G10 lip. **LSR, not TPE** (lead 9.8). LSR does not bond to PP, and LSR moulds run hot [recalled, general practice]: quote (a) separate LSR rings in moulded grooves and (b) two-shot moulding with a mechanical lock, and tell us how you keep the cap from distorting. State the grade, its oil resistance and temperature rating (we need 150 °C survival) |
| Magnets | **Three** N42SH (150 °C) blocks, 2 × 1 × 2 mm, coated, at 49, 169 and 289° in the chimney rim, one under our sensor in each locking position. The pocket walls are 0.25 mm: insert-mould them, or give each pocket a lug. Never glued alone. Field per our drawing; we check it with a gaussmeter |
| Temperature | Electric and induction, gas entering the dirty face: about **63 to 80 °C continuous** (High to Low; 72 °C at Medium), 80 °C at Medium and 89 °C at Low over a 260 °C searing pan [model D4]; locally up to about 88 °C at Low on the pack's underside and about 91 °C on the cap; with a rim seat that leaks, up to about 116 °C locally on the pack's underside at Medium [CFD coupled]. Gas: to be measured (model estimate about 91 °C at Medium, LOW confidence). Fan-off soak 85 °C; abuse 120 to 130 °C with a hot steel flange 4.65 mm under the dirty face. **Survival: 150 °C with no deformation** (spec R12, S2); proposed test: 30 minutes, no odour afterwards. Tell us how the media and potting behave wet |
| Tests, each lot | 100 % Δp at our reference cold flow on our fixture. Proposed acceptance ±10 % of nominal: the "filter due" estimate is ±15 % (F3), so cartridge-to-cartridge scatter must be well below it. Plus: 100 % rib-height and frame-flange gauge; a bypass test by particle counts per lot (the cut pleat ends and the frame joint); dimensions (cone profile, lip crest, chimney OD, G5 bead OD, key ribs); mass; odour (60 °C, 1 h); magnet field at each of the three positions. Proposed type test: K09's oven test on a cartridge loaded with 10 to 20 g of used oil at 140 °C, core not above oven temperature (K11 hazard 16) |
| Packing | Individual barrier foil pouch, heat-sealed, lot code; 3-pack box. State the shelf life |
| Documents | Food-contact declarations for the cap (including the orange colourant), frame, seals and potting (K11); RoHS, REACH, no-PFAS statements; media flammability statement (UL 900 or equivalent, K06) |
| Quantities and price | Samples (P02 saw OEM round H13 + carbon cartridges at MOQ about 100, listing band $2.98 to 4.50 [WEB P02]; our sample budget is RB-13, about 20 pieces with freight); 1k, 3k, 5k, 10k. The cost model's build-up (6.0) is above the spec's R10 target of ≤ $2.5 at 1k and ≤ $1.8 at 10k (Issue 18). K06 A8 expects $2.5 to 5 at 1k plus $1 to 3 for the honeycomb [recalled] |

**Prototype cartridges** (lead 9.2): 4.6. Use the cut discs for fit, flow and pressure; their media may be a charged synthetic, so efficiency comes from glass sheets (spec F1).

### 6.4 RFQ specification: stepped basket, trim band and inlet guard (stamping house)

How to read this table: one row per requirement to send; section 2.1 explains the basket and 2.5 the trim band.

| Item | Specification |
|---|---|
| Basket: material | 0.35 mm 304 (or 316) 2B, no stiffening bead. Mill certificate per lot |
| Basket: form | One drawn part (one or two draws, about 24 mm deep on Ø148; bend radii about 0.4 mm). **Drum** Ø148 outside, solid, from the flange up to the top edge at z −19.4, which is **folded inward into a hem** from r 74.0 to r 73.30, 0.35 mm high, with **three notches 1.3 mm wide at 30, 150 and 270°**: the hem snaps over a silicone bead on our cartridge (0.32 mm of radial interference) and the notches fit three ribs on it (lead 12.6 item 13). Tell us how you fold the hem tight, so that it holds no water, and the tolerance on its inner diameter (we propose ±0.05 mm). **Flange** r 50 to r 74, solid, falling **1.0 mm outward** (2.4°), no lip at r 50; quote its flatness. **Perforated cone** from (r 50, z −36) to (r 41, z −43): 38° from horizontal, 11.4 mm along the slope. **Drip dish** Ø82, flat and solid; underside at z −43 (the lowest point). Drum-to-flange corner R1.0 |
| Basket: perforation | **R1.5 T2.0** (1.5 mm holes on a 2.0 mm, 60° staggered pitch), **5 rows, 717 holes, 12.67 cm² open**, on the cone only; lowest hole edge 1.0 mm or more above the dish floor, highest 0.9 mm or more below the bend. **Quote both routes** (lead 12.3 item 12): **(A) holes cut after forming** (laser on a rotary or 5-axis head; our costed baseline), and **(B) a flat blank perforated before forming** (flat-bed laser or a perforating die), with your price, tooling and a measured sample for each. **Holes cut or pierced from the food side inward** (the outside of the cone, which faces the pan; lead 12.4 item 8). **Limits for either route:** open area 12.0 cm² or more after forming; no hole longer than 2.0 mm in any direction; **the outside smooth and free of burr; a raised edge of up to 0.15 mm on the inside is accepted.** Tell us how you measure the open area, the hole length and the edge height on the formed part |
| Basket: ledge ring | Flat ring **r 71.0 to 73.65**, 0.4 mm 304, laser-stitched inside the drum with its sealing face at z −31.05. Our cartridge frame's bottom flange sits on it over a **2.0 mm land** (joint G10: gap under 0.5 mm, a flame-quenching joint; lead 12.4 item 11): quote its flatness (we propose ±0.1 mm) and how you keep the weld from distorting it |
| Basket: flame-trap sleeve | Two layers of 40 × 40 mesh 304 cloth, 0.18 mm wire (0.455 mm opening), formed as one cone ring that lines the inside of the cone and covers every hole (open mesh face 25.98 cm² above the solid lower band [CAD V4]). **Fixed in the basket by a continuous laser seam along both edges, not tacks; the lower edge crushed and welded into a solid band, so that no open mesh lies within 1.0 mm of the dish floor** (lead 12.4 item 7). No loose wire end. Tell us the seam you can hold on two layers of 0.18 mm wire on 0.35 mm sheet |
| Basket: finish | Glass-bead blast, weld (ledge ring and sleeve), electropolish, passivate (ASTM A967, citric), in that order (lead 9.8). Rinse the mesh crevice with flowing water and dry warm. Send the passivation record per lot |
| Basket: tests | Hole count and open area by camera, hole length and edge height on every sample and per lot; flange and ledge flatness; the hem's inner diameter; snap-on and pull-off force on our golden cartridge (values from the pilot) and the notches over its ribs; frame-on-ledge contact (gap under 0.5 mm; proposed: a 0.1 mm feeler does not enter); weld pull on a sample; salt or humidity spot check; one metal-release test on the finished basket (table 1.4); 300 dishwasher cycles (S4); dent check (a drop onto a counter). We also run an oil test on samples: 5 cm³ of cooking oil in the dish, level, 30 minutes hot, no oil on the outside of the cone (lead 12.4 item 7) |
| Trim band | 304, 0.3 mm, pre-brushed #4: **a flat ring 0.3 × 5 mm at r 157.4 to 162.4** (lead 12.3 item 6), made by rolling a strip edgewise, butt-welding, flattening and brushing (our costed route); quote also blanking or spinning if you prefer. It is **inlaid flat in a groove of our silicone rim**, with silicone lips over both edges (lead 12.4 item 13): no curl or rolled edge. State the flatness you hold and the edge condition (deburred both edges). Passivate after forming |
| Inlet guard | 0.5 mm perforated 304, Ø4 holes on a 4.8 mm hexagonal pitch, 63 % open; disc r 36.95. No thermostat land in production |
| Quantities and price | Samples of the basket by both routes; 1k, 3k, 5k; tooling and ownership |

### 6.5 RFQ specification: the drum mouldings (lower drum and cap band)

How to read this table: one row per requirement to send; section 2.3 explains each point.

| Item | Specification |
|---|---|
| Parts | Two injection mouldings that together make a Ø123 × 27 mm drum, with one outlet seam round it. **Lower drum:** a cup from its bottom edge (z +0.3) up to the seam's lower lip (z +18.45): skirt 1.5 mm with an inner chamfer at the bottom edge, a deck plate (underside z +9.5 inside r 38.5 and +10.2 outside; top z +11.5), a bellmouth (throat r 26, R5 lip, tip z +16.0), a small sensor pocket in the deck's inner flange (1.4 × 1.1 mm, 0.55 mm deep, 0.45 mm floor), a 2.0 × 0.3 mm groove in the deck top, and 3 bayonet hooks (black PPS). **Cap band:** the top skin (1.5 mm, R4 top edge, 0.5 mm crown) down to the seam's upper wall at z +23.0, with an **aluminium plate moulded in** at its centre (below), a motor boss moulded onto the plate's underside, a 2.0 × 0.5 mm groove in the skin's underside (1.0 mm of skin left), a 2.0 × 0.4 mm slot through the skin at r 21.5, a Ø0.7 sensor hole in the seam roof at 295°, and 4 struts across the seam. Send our drawings and half-section |
| **The plate insert** | Aluminium 6061 or 1050, Ø40 × 1.5 mm, anodised (10 µm or more; it must not conduct), knurled edge, a Ø2.6 hole at its centre; insert-moulded **flush** as the centre of the skin (z 25.5 to 27.0), its top face free of flash (a circuit board sits on it), the PBT boss ring moulded onto its underside (lead 12.6 item 1). Please answer: how you locate and preheat the insert; the flatness and flushness you hold; whether the anodising survives moulding; what a plate 1.0 mm thick instead of 1.5 mm would change (a mass lever, lead 12.6 item 9) |
| The seam | A passage **30° above horizontal (−3° / +3°)**, 6.5 mm long, 3.72 mm wide square to the flow, opening on the drum face from z +18.45 to +23.0; **13.0 to 14.0 cm² net** of the struts (ours: 13.43 cm²). Struts: 4, at 23 / 107 / 197 / 289°, recessed 2 mm from the face, **straight in the mould-pull direction**: three 1.2 mm wide, and a **hollow service strut** at 289°, 2.5 mm wide, with a vertical 2.0 × 0.4 mm slot for a thin flex (side walls 0.25 mm) |
| Questions on the seam and the struts | What angle tolerance can you hold on the passage, given the lower drum's lip is the free rim of a glass-filled cup? How will you measure it (we propose eight positions per first article)? Propose the joint between the two parts: we want a hard axial stop that holds the passage width to ±0.15 mm (proposed). Can you mould the service strut's 0.25 mm walls, or do you need 0.4 mm (a 2.8 mm strut)? Confirm that the straight struts need **no lifters** (lead 12.3 item 10), and state the draft their faces need with the fine texture below |
| **Sharp lower lip** | A 1.5 mm wall normal to the passage; **outer edge radius 0.2 mm or less** (our drawing value); **no chamfer or round on the drum face below the seam** (lead 12.1 item 1). We expect the edge on the parting line. We may relax it to 0.5 mm after our own tests (lead 12.4 item 15): **quote both edges**. Please answer: flash you can guarantee there (we propose 0.05 mm or less); steel and hardness of the shut-off (a hardened, replaceable insert?); shots before the edge needs service; venting so the lip fills sharp; how the edge stands up to a 0.9 m drop of the finished drum (sample test) |
| Colour and texture | **Graphite body colour moulded in; no paint, no second shot** (lead 12.3 item 11). Outer drum faces VDI 24 to 27. **Passage walls and struts: a fine matte texture** (we propose VDI 18 to 21) so the seam reads dark and not glossy |
| Gates | Never on the lip, the plate's top face or a sealing land. With the plate at the cap band's centre, propose gates in the boss ring under the plate or sub-gates on the skin's underside, and show the weld lines on the top skin |
| Draft on the drum face | 1.5 to 2.5° for VDI 24 to 27 (K14), or about 1° with a finer texture: tell us which, and the resulting radius of the lower drum's bottom edge |
| Material | Lower drum: PBT-GF30, UL 94 V-0 at the moulded thickness, non-PFAS grade, no PTFE anti-drip, with the resin maker's written statement; also quote PPS-GF40. Cap band: PBT-GF20, the same V-0 and non-PFAS conditions. Rated for 120 °C continuous service (lead 9.4); the skin round the plate reaches 110 to 120 °C for short times at a hot-lid wake (2.4). UL cards with the quote |
| Tests | First-article report with the seam angle and width at eight positions, the net open area, the lip edge radius (section or optical), the plate's flushness and insulation, the service strut's slot, and the running-gap stack with our fan; colour and texture plaques; a drop test of an assembled drum (3 × 0.9 m) with the lip inspected afterwards |
| Quantities and price | 1k, 3k, 5k, 10k; tooling (production and bridge) and ownership |

The hub and nut (PPS-GF40) and the head family (with the groove for the neck's heat shield and the bright ring under the head, 5.2) follow 5.2; their requests can use the same format.

---

## 7. Compliance checklist: US launch first, EU later

**Everything in this section comes from K11, a knowledge report written without web access, and its audit. Every row is to be verified with a test lab or counsel before spending.** Costs are recalled quote ranges [K11 §10, LOW]. How to read this table: one row per compliance item, with what it is, why it applies, what it costs, what to do now, and the check.

| # | Item | What it is | Why it applies to PanHalo | Rough cost and time | Action now | Check |
|---|---|---|---|---|---|---|
| 1 | **Lithium cell and pack** | Cell: UL 1642, IEC 62133-2 and a UN 38.3 test summary from the cell maker. Pack: UN 38.3 and IEC 62133-2 on the finished pack | One 10.8 Wh Li-ion cell in a product that sits over a stove. This is the first thing every lab, insurer and marketplace looks at (K11 §0.3) | Stock certified pack: $0. Custom pack: UN 38.3 $0.8k to 8k and IEC 62133-2 $1k to 8k (Asia to US lab), 4 to 8 weeks, 16 to 24 packs plus 20 to 40 cells consumed | Pack-house RFQ requiring both reports, a label with Wh, protection rated 5 A or more (lead 9.5), a keyed connector rated 3 A or more (lead 9.6) and shipment at ≤ 30 % charge. Keep the keyed pack behind a service cover that opens with a common tool (EU Art. 11 from 18 Feb 2027; the US loose-cell concern) | Verify with a test lab or counsel before spending |
| 2 | **Appliance safety** | US: UL 507 (fans and hoods) with UL 2595 battery requirements, through a Nationally Recognised Testing Laboratory (NRTL). International: IEC 60335-1 Annex B with IEC 60335-2-31 (cooking fume extractors) | No US law requires a listing for a 5 V battery appliance, but Amazon, retailers and insurers do (K11 §2.1). A lab will run normal heating, abnormal (locked rotor, blocked filter, fan off on a boiling pan), finger probe, 0.9 m drops, spill and marking tests (K11 §2.3) | Preliminary design review $1.5k to 4k, 1 to 3 weeks. One-off test report $5k to 10k ($2.5k to 6k in Asia), 4 to 8 weeks. US + Canada listing $12k to 25k, 8 to 14 weeks, plus $2k to 4k a year upkeep. Expect one failure: plan 4 to 6 more weeks | Ask three labs to quote with K11's identity sentence ("battery-operated household cooking-fume extractor, lid type; Class III..."). Book the design review before tooling, and ask it three questions: the cartridge frame (flame-retardant or metal) and the light guide's flammability class (lead 9.8), and whether the drum seam's sharp lower lip (edge radius 0.2 mm or less, perhaps 0.5 mm after Rev B) passes their sharp-edge check (2.3; lead 12.4 item 15). Run K11 §13.3 pre-compliance tests on every revision | Verify with a test lab or counsel before spending |
| 3 | **EMC** | US: FCC Part 15 Subpart B, Class B, Supplier's Declaration of Conformity. Canada: ICES-003 statement. EU: EN IEC 55014-1 and -2 | A microcontroller, a boost converter and a motor driver are a "digital device". The appliance exemption (47 CFR 15.103(d)) probably applies, but Amazon and the EU need the test anyway (K11 §2.4) | Pre-scan $0.5k to 1.5k, 1 day. FCC Class B test and report $1.5k to 3.5k, 1 to 2 weeks. EU EMC $2.5k to 6k ($0.8k to 2k in Asia), 2 to 3 weeks | No radio, ever. Test charging (through a USB adapter) and running. The boost and driver now sit on the fan board at the foot of the neck, with the battery current running down the main flex: pre-scan the first in-head board early. A US responsible party; the FCC statement in the manual | Verify with a test lab or counsel before spending |
| 4 | **Battery-charger energy (US)** | DOE standard for consumer battery chargers (10 CFR 430.32(z)); certification in DOE's online system before distribution | The charger is built into a USB-charged product (K11 §2.5.4). Estimated use with the linear charger is well under the limit (about 0.7 to 1.8 kWh a year against 4.5) | Self-test $0; lab $0.8k to 2.5k, 1 week. Canada: a third-party verification mark is likely | Design rule: under 100 mW idle at the USB port. Measure in the pilot | Verify with a test lab or counsel before spending |
| 5 | **California air-cleaner rule (CARB)** | Certification of "indoor air cleaning devices"; mechanical-only devices need UL 507 certification plus a CARB application | Applicability to a filtering lid is unclear (K11 §2.5.1, LOW) | Inquiry free. If it applies: the NRTL certification moves before the first California sale | Email CARB for a written answer during the pilot. Never say "air purifier", "air cleaner" or "CADR" | Verify with a test lab or counsel before spending |
| 6 | **Food contact** | US: FDA 21 CFR sections by material; no pre-market approval. EU: Regulation 1935/2004, plastics Regulation 10/2011, national silicone rules, Council of Europe metals guide, bisphenol-A ban 2024/3190 | Everything inside the dome can drip back into the pan; the cartridge cap's top drips clean condensate into the pan with the fan off (lead 12.3 item 8); a lid lifted and tilted can let the drip dish's contents run out through the holes (lead 12.4 item 9); the rest of the cartridge drains into the basket (table 1.4) | Each test $150 to 700, 7 to 10 working days. US set $0.5k to 2k; EU set $1k to 3k | Collect declarations now (table 1.4), including the cartridge potting compound, the orange cap colourant and the LSR seals. Order the cheap tests on production-material parts before the first sale | Verify with a test lab or counsel before spending |
| 7 | **Chemical disclosure and restrictions** | California Prop 65; California AB 1200 cookware disclosure; state PFAS cookware laws (Minnesota since 2025; Maine and Colorado 2026; Connecticut labelling 1 July 2026 and ban 2028; Rhode Island 2027; Vermont date doubtful; New Mexico phased) and Minnesota's PFAS reporting; US TSCA bans on PIP (3:1) and decaBDE in articles; EU RoHS, REACH, POPs | A cookware item with a stainless and silicone food zone, a cable and V-0 plastics. The Li-ion cell contains PVDF, so the product can never be called "PFAS-free" (K11 §2.7) | AB 1200 page $0. Chemical screens $0.3k to 1.2k (US). RoHS XRF $0.3k to 1.5k per bill of materials; REACH screen $0.2k to 0.5k per sample. An attorney's view on the cell and the state PFAS laws (cost unknown) | Put Prop 65 limits (lead ≤ 90 to 100 ppm, listed phthalates < 0.1 %, no bisphenol A) and the no-PFAS rule into every supplier specification. Publish the disclosure page before California sales | Verify with a test lab or counsel before spending |
| 8 | **Labelling and instructions** | Puck: brand, model, serial and date code; "5 V DC, 1 A"; "Li-ion 3.6 V, 3000 mAh, 10.8 Wh"; Class III, do-not-immerse and read-the-manual symbols; maker and country of origin (inside the battery access). Pack label with Wh. Box: UN3481 mark, contents, pan sizes, disclosure link. Manual: K11 §12.6's nine-point list | Federal origin marking, FCC statement, lithium shipping and lab requirements; Canada bilingual; EU: CE, crossed-out bin (product and battery), Triman (France), EU responsible person, food-contact symbol, translations | Design time; laser marking in the unit cost. Canada bilingual pack $0.5k to 3k. EU translations $0.8k to 2.5k | Symbols, not words, on the product (one design for every market). Laser-etched or moulded marks to pass the rub test. The manual carries the hob wording of row 9 | Verify with a test lab or counsel before spending |
| 9 | **Crowdfunding platform and advertising rules** | Kickstarter: a working prototype, no photorealistic renders, an honest risks section, no health claims, disclosure of AI-generated images; fees 5 % plus about 3 % + $0.20 per pledge. FTC: substantiate claims before you make them | A hardware campaign with performance claims. The AI-edited "black rim" image may not be shown as the product (K11 §7.2) | Claims evidence $0.3k in-house up to $8k for one third-party run; third-party performance and noise tests $5k to 15k | No V2 images or specifics before the provisional (lead §6). Use only measured, typical numbers with the method: smoke "about 65 to 85 % of smoke mass per pass", odour "about half per pass" (lead §6). Hobs: "simulated for induction, ceramic and electric hobs only" until the gas test (lead 12.1 item 4). The air-wash keeping the glass clean, and the dome being cleared, are simulation results until Rev A measures them (A2, A6): no "clean glass" or "no steaming" promise before then. The drip claim is "nothing that has passed through the filter drips into the pan while the lid sits on the pan" (lead 12.4 item 9), never without that condition. No "45 dBA" or "whisper-quiet" claim: Medium is estimated at about 47 dBA (lead 12.4 item 3); quote only measured noise. Never "HEPA", "smokeless", "eliminates", "UL listed" before it is, or "FDA approved". Word the $1 reservation as a refundable deposit with no delivery date | Verify with a test lab or counsel before spending |
| 10 | **Shipping lithium products** | UN3481 "lithium-ion batteries contained in equipment"; IATA PI 967 Section II (air); 49 CFR 173.185(c) (US ground); a UN 38.3 test summary for the exact pack; the lithium mark on packages (single parcels with ≤ 2 batteries are excepted); ≤ 30 % charge recommended by air from 2026 | Every unit ships with a 10.8 Wh cell, under the 20 Wh cell limit by a factor of 1.85 | Labels $15 to 30 a roll; cartons $20 to 100 at pilot scale. Transit test (ISTA 3A) $0.8k to 2k, 1 week | Hardware ship mode (wake on USB); pack at ≤ 30 % charge. UN3481 mark on every box. Check the carrier's lithium page before the first shipment. Spare packs ground-only (UN3480). Damaged batteries never by air. Carbon refills: get the self-heating statement | Verify with a test lab or counsel before spending |
| 11 | **CPSC reporting, incident log, insurance** | CPSC §15(b): report within 24 hours of information that a product could create a substantial hazard; Health Canada within 2 days. Product-liability insurance | Applies from the first unit handed out, pilot units included (K11 §2.8) | Log $0. Insurance about $0.6k to 2.5k a year (small pilot policy), $2k to 6k for $1M/$2M, $3k to 10k at Kickstarter scale. Read for lithium exclusions | Serial numbers on every unit and pack lot; an incident log; a named person who decides on reports; insurance before the first unit leaves your hands | Verify with a test lab or counsel before spending |
| 12 | **EU later** | General Product Safety Regulation (EU responsible person, risk file); Machinery Directive, replaced by the Machinery Regulation from 20 Jan 2027 (a battery appliance with a motor is below the Low Voltage Directive); Battery Regulation 2023/1542 (label since 18 Aug 2026; user-replaceable battery from 18 Feb 2027; spares 5 years); WEEE, battery and packaging registrations in each country | Any EU sale | EU/UK add-on $12.2k to 34k: CB report $4k to 10k, EU EMC $1.5k to 4k (less than row 3 because it is bundled with the NRTL project), food-contact $1k to 3k, RoHS/REACH file $1k to 3k, representative $0.4k to 1.5k a year, registrations in 2 to 4 countries $2k to 6k, translations $0.8k to 2.5k, EU and UK design and trademark filings $1.5k to 4k | Do not open "ships to all of Europe" on Kickstarter. Pick 2 or 3 countries, or use an importer that carries the registrations (K11 §5.7). The UK is the cheap third market | Verify with a test lab or counsel before spending |

**Spend by stage** (K11 §11.2, recalled, LOW). Verify with a test lab or counsel before spending. How to read this table: the compliance spend at each stage of the launch.

| Stage | Range (USD) | Lean but responsible (USD) |
|---|---|---|
| Pilot, 25 to 50 units, friends and family | $1.3k to 8.7k | |
| 300 units direct, US | $7.3k to 40.7k | $12k to 20k |
| Kickstarter scale, US + Canada | $36.6k to 98.5k (about $12 to 33 a unit at 3,000) | $40k to 50k |
| EU / UK add-on | $12.2k to 34k | |

---

## 8. IP note

This is an engineer's summary for a patent attorney. **It is not legal advice.** Verify every fact, date and fee below with the attorney before filing or spending.

### 8.1 What the research found

How to read this table: one row per document or fact, with its source.

| Item | Facts | Source |
|---|---|---|
| **US 6,997,975 B2**, "Universal pan lid absorbing and filtering steam and smell" | Italian priority 30 Aug 2002; US filed 20 Aug 2003; granted 14 Feb 2006. **Expired:** R02 gives fee-related expiry with an adjusted date of 28 Jan 2024; R01 says the 20-year term ended Aug 2023. Either way, expired. Discloses: a universal lid with a tempered-glass flat and a central opening; a filter in a chamber in the knob; a battery suction fan in the knob; coconut activated charcoal; a filter that changes colour at saturation; concentric steps for several pan sizes; a two-shell knob for filter access | [WEB R01, R02; patent record from search extracts] |
| **US 12,185,869 B2**, "Cooking vessel lid and fan system" | Filed 16 Nov 2020; granted 7 Jan 2025; presumed in force. The specification describes a lid with an internal fan near the centre, below the handle, drawing air away from the vessel interior, a vent system, an internal power source and a switch, for cooling food. **Claims not retrieved** | [WEB R01] |
| Other documents to check | US 2024/0268600 A1 (passive lid directing smoke to a hood, pending); US 12,446,729 B2 and US 12,042,092 B2 (adjacent titles, contents not retrieved); any filings by Oilvent's maker (none found) | [WEB R01 §8] |
| The V1 landing page | Public since about 12 March 2026. The date comes from a screenshot file name, so first publication may be earlier. The US one-year grace period for what it showed ends about **12 March 2027**. Most other countries have no grace period, so V1 features are probably already unprotectable there. After that date the V1 page also becomes prior art against V2 claims in the US (K11 audit) | `reference/chat_summary_*`, K11 §9.1, R01 §8.4 |
| The lead's rule | Do not publish V2 specifics before a provisional is filed. An attorney must read the claims of US 12,185,869 B2 | Lead §6 |

### 8.2 What it means (engineer's reading)

- The basic idea is free to use and cannot be patented by anyone: a glass lid with a central opening, a filter and a battery fan in the knob, carbon, a saturation indicator, a stepped universal rim.
- Possibly protectable, if novel in detail (R01 §8.4, K11 §9.1):
  - the fresh-air path through the hub annulus and the radial air-wash slot under the glass, whose floor is the cartridge cap, ending in a nozzle lip whose ribs touch the glass and set the gap;
  - the stepped basket whose only fume entry is a perforated cone low and close to the axis, under a solid flange that drains away from it, with the filter frame sealing on a ledge inside the basket;
  - the cartridge that carries the whole dirty-to-clean boundary and the bayonet, loaded from below with the basket snapped onto it (an inward hem over the cap's seal bead, keyed by three notches): a flat up-flow mini-pleat disc whose grease drains onto the flange and dish;
  - the single outlet seam aimed 30° upward with a sharp lower lip, above an open shadow-gap inlet;
  - the cell-in-the-grip-head thermal layout: the fan's power stage on a fan board at the foot of the neck, cooled through an aluminium plate moulded into the drum top into the fan chamber, a reflective shield across the neck and a bright underside of the head, and the battery-rail switch at the head end;
  - the hardware fail-safe chain (a fire thermostat on the fan board's plate, the battery-rail switch, a cartridge interlock with three magnets and a sensor tail through a hollow seam strut);
  - the weight-locked bayonet;
  - the look (design patents on the lid, the puck and the cartridge).
- The RFQs in section 6 describe several of these features to suppliers.

### 8.3 Questions for the patent attorney

1. Do the independent claims of US 12,185,869 B2 read on V2 as specified: a central fan module drawing from under a lid, an internal battery, a switch, vents? Is a freedom-to-operate letter warranted (K11: about $2k to 5k [LOW])?
2. What exactly did the V1 page disclose, and when was it first public (Carrd history, social posts, class or competition presentations, supplier emails without an NDA)? Does that set a 12 March 2027, or earlier, US deadline? Which V1 features are still claimable?
3. Can this week's RFQs (glass, rim and seals, cartridge, basket and trim band, drum mouldings, fan) go out before a provisional is filed? Under which agreement (an NNN for Chinese factories)? With how little drawing?
4. Which V2 features in 8.2 are worth claiming over Stefanoni and the other art? How should the provisional be drafted so it supports later claims: drawings, alternatives (radial and flat cartridges; basket entries as a band, an outboard cone and an inboard cone; seam angles; a hole ring in the glass; power-stage positions in the head, on the deck and at the neck foot), ranges, simulation and test data?
5. Design applications for the lid, the puck and the cartridge (the cartridge design deters copy refills, since a warranty cannot): file now or at first showing? A China design within 6 months of the US filing?
6. Inventorship and ownership:
   - AI tools assisted the design. Keep dated notes of the founder's own decisions, and say so to the attorney (K11 §9.4).
   - Does Yale claim any interest? Get it in writing.
   - Anyone who contributed a claimed feature must assign their rights.
   - Form an LLC and assign the IP to it before the first unit leaves your hands.
7. Trademark: is PANHALO clear in classes 11 and 21 ("HALO" is crowded)? Are the feature names (Halo, AirWash) usable? When should the mark be filed in China (first-to-file) relative to sending drawings to factories?
8. Is the $1 VIP reservation an "offer for sale" that starts the on-sale clock?
9. Micro-entity eligibility and current USPTO fees: K11 recalls a $65 provisional for a micro entity; the design fee is uncertain ($220 to 260).

### 8.4 Rough costs (K11 §9, recalled, LOW; verify with the attorney)

How to read this table: one row per filing or opinion, with its rough cost.

| Item | Cost (USD) |
|---|---|
| Provisional | USPTO $65 micro / $130 small; up to about $4k attorney-reviewed |
| Non-provisional (due 12 months after the provisional) | About $400 micro / $800 small in fees; attorney $8k to 15k |
| Freedom-to-operate letter, if the claim chart calls for one | $2k to 5k |
| US design patent, with drawings | $0.7k to 3k |
| Trademark, intent to use | $350 per class |
| China trademark through an agent | $500 to 800 |

Mark "patent pending" only after a filing exists. Never "patented" before grant.

---

## 9. Tracked open items

The lead asks for these to be resolved in CAD, with suppliers and by test, not hidden (lead 9.8, 12.1 item 5 (c), 12.2 item 9, 12.4, 12.5, 12.6 items 8 to 10 and 13). One table, with who closes each item and the test or quote that closes it. Test IDs are the spec's (9.3); weeks are the spec's schedule (9.4: RFQs in week 0, gate in week 4 on 21 December, freeze in week 8 on 18 January 2027). How to read this table: one row per open item, where it stands, who owns it and what closes it.

| # | Item | Where it stands | Owner | Closed by (test or quote) | When |
|---|---|---|---|---|---|
| 1 | Glass gaskets 1.5 to 2 mm thick to take glass waviness (lead 9.8) | Specified in LSR (2.5, 6.2). CAD V4 still draws 1.2 mm; the thicker gaskets add 2 to 6 g, inside the 1,100 to 1,108 g as-built estimate | Lead engineer and CAD; silicone moulder; glass factories | Glass RFQ answer on clamp-zone waviness (6.1); gasket samples; S4 slip and leak on clamped, fritted glass samples; the weigh-in | Glass answers week 2; S4 after Rev B |
| 2 | Hub-to-glass slip torque ≥ 3 N·m, with a locking tab on the nut (lead 9.8) | Requirement in spec R22 and S4; the tab is not drawn; brittle PPS needs a stiff key, not a snap (5.2) | Lead engineer and CAD; PPS moulder | S4 slip-torque test after heat ageing and greasing; the ST2 proof check on every unit (proposed) | Tab drawn before the freeze; S4 on glass samples |
| 3 | Wheel-to-bellmouth running gap ≥ 1 mm, allowing for grommet sag (lead 9.8) | 1.09 mm nominal [CAD V4]; a 20 Hz mount sags about 0.62 mm at 90° tilt (calc); the gap depends on both drum mouldings (5.4) | CAD; fan OEM; drum moulder | Tolerance stack in CAD; rub check at 90° tilt and in 0.9 m drops on the Rev B wheel (S4, U1); the fan RFQ states the gap | Fan RFQ replies week 4; Rev B |
| 4 | Basket finish order: bead-blast, weld, electropolish, passivate (lead 9.8) | In 2.1, 4.3 and the stamping RFQ (6.4), with the rinse of the mesh crevice and the tight hem | Stamping house | Quote with this route; a finished sample: look, metal-release test (table 1.4), salt or humidity check, 300 dishwasher cycles (S4) | Quote week 2 to 4; sample before the freeze |
| 5 | Seals in liquid silicone rubber, not TPE (lead 9.8); the rim may be compression moulded (lead 12.4 item 12) | Rim: both processes quoted (6.2). Open: how LSR goes onto the PP cap (Issue 8), and the compliant G10 lip | Filter OEM; silicone moulder; lead engineer | Cartridge and rim RFQ answers; S2 at 150 °C; a hot-oil soak of the seals | Week 4 gate |
| 6 | Trim band inlaid in a groove of the rim under silicone lips (lead 12.4 item 13); 0.3 × 5 mm ring (lead 12.3 item 6) | Ruled; the groove and lips are not drawn in CAD V4; hold when hot and after ageing; water under the band | Lead engineer and CAD; silicone moulder; stamping house | Rim and stamping quotes; band pull-out after heat ageing at 200 °C; 300 dishwasher cycles with no loosening, trapped water or staining (S4) | Detail drawn before the RFQs freeze; S4 on rim samples |
| 7 | Light-guide material and its flammability class (lead 9.8) | Open (1.1 line 12, 5.2) | Lead engineer; test lab; moulder | The lab's preliminary design review (section 7 row 2); a resin choice with its UL card and a non-PFAS statement | Design review before tooling |
| 8 | Must the cartridge frame be flame-retardant, or metal? (lead 9.8) | Open. PP-GF30 is the baseline; a stainless frame adds a few grams (est.) and must keep a flat sealing flange on the ledge | Test lab; filter OEM | The lab's preliminary design review; the filter OEM's quote for PP, flame-retardant and stainless frames (6.3); fire test S3 with the chosen frame, at the lab | Design review before tooling; S3 at a test lab after week 8, on the metal mule (never at home: it is a deliberate oil fire) |
| 9 | Glass thickness: 3.0 mm only (lead 12.4 item 14) | Ruled; 3.2 mm would put the lid over the 1,120 g limit | Lead engineer; glass factories | Glass RFQ answers at 3.0 mm; a 3.2 mm-only quote goes to the lead | Glass answers week 2 |
| 10 | Fan-board parts and the Hall switch must run at 125 °C ambient (lead 12.1 item 5 (c), 12.6 item 10) | No 125 °C boost converter confirmed; no 125 °C micropower Hall switch confirmed (spec Issue 40; `electronics.md` Issue 35) | Electronics; distributors | Datasheets; a hot-soak and hot-wake test of the first fan board | Before the in-head board is ordered |
| 11 | The 25 K/W path from the boost converter to the plate (lead 12.6 item 10) | A design target (exposed pad, vias, gap pad) | Electronics | Thermocouples on the plate and the IC case on the first board (`electronics.md` B8 step 5a) | First Rev B board |
| 12 | Hall switch field margin with three small magnets (lead 12.6 item 10) | About 1.2 to 2 times the operate point by a dipole estimate; the magnets are 2 × 1 × 2 mm, the taller block (lead 12.7 item 5) | Electronics; filter OEM | Gaussmeter on Rev A (RA-62); a switch with a low operate point at 125 °C (`electronics.md` Issue 41) | Rev A |
| 13 | Hollow stator stem for the motor leads (lead 12.6 item 10) | Asked in the fan RFQ; fallback a slot in the motor boss inside r 6 | Fan OEM | The fan maker's answer | Fan RFQ replies week 4 |
| 14 | Fire thermostat on the fan board's plate (lead 12.6 item 8) | Drawn in CAD in a board cut-out (20 × 7.3 × 3.8 mm, the largest envelope allowed; the part specified is 15 to 20 × 5 to 7.3 × 2.5 to 3.8 mm, lead 12.7 item 5); trip 150 ± 5 °C, set from measurement; must open within 3 minutes of a sustained 250 °C exhaust (S3); fallback on the collector floor with a second hollow strut (2.4) | Electronics; test lab | Rev A times the guard position, Rev B the plate (A10, S3); B8 step 5a on samples | Rev B; S3 at the lab |
| 15 | Fan guard to carbon plug 1.25 mm against 3 mm (lead 12.2 item 9) | Accepted for now; the exhaust sensor has moved to the seam roof, so the gap no longer has to take it | CAD; lead engineer | The lead accepts 1.25 mm or asks for a shorter plug (a 15 mm plug is also a noise lever, lead 12.4 item 3) | Before the freeze |
| 16 | Perforated-cone open area: 12.67 cm² as drawn (13.0 waived, lead 12.2 item 2); 12.0 cm² or more after forming by either route (lead 12.3 item 12) | Both routes in the stamping RFQ (6.4) | Stamping house; lead engineer | Measured samples of both routes; the route chosen on quotes and samples | Samples before the freeze |
| 17 | Exhaust seam as built: 4.55 mm on the face, 13.43 cm² net with the service strut, at 30°; the angle tolerance and the service strut's 0.25 mm walls on real parts (2.3) | Inside lead 12.1 item 1 in CAD; on parts unknown | Drum moulder; CAD | First-article angle, width and area at eight positions (6.5); A7 and A8 on the Rev A inserts | T1 shots |
| 18 | Seam lip edge 0.2 mm, or 0.5 mm (lead 12.4 item 15) | 0.2 mm is the drawing value | Lead engineer; test lab | Rev B machined inserts (RB-32) in A7; the lab's sharp-edge check at the design review | Rev B |
| 19 | Basket and cartridge hold: the bayonet ramp (ribs onto the glass in the last 5°), the end-of-turn detent and the 1.5 mm spring travel of the ledge seal (lead 12.6 item 13, 12.4 item 10) | The hem, notches and skirt ribs are drawn; the ramp, detent and spring travel are detail design for the tooling phase | CAD; filter OEM; stamping house | Drawn details; golden-cartridge fit, snap forces and G10 contact on samples (4.3 B10); the 500-fitting test | Before the basket and cap tools are frozen |
| 20 | Grease per cook in the drip dish (lead 12.4 item 9) | The dish holds about 6 cm³ level, 0.8 cm³ at 2° | Founder (Rev A); lead engineer | Rev A weighs the dish per cook; more than about 1 cm³ adds concentric beads or a retaining mesh to the dish before the tool is cut | Rev A, before the basket tool |
| 21 | Mesh sleeve cleanability and wicking (lead 12.4 item 7) | Continuous seams and a solid lower band specified | Founder (tests); stamping house | The oil test (5 cm³, level, 30 min hot); the cone's pressure drop and the basket's weight before and after dishwasher cycles (F3, S4) | Rev A and Rev B |
| 22 | Rib marks on the glass (lead 12.4 item 10) | Rounded rib tips; ribs on the glass only in the last 5° | Founder (test); filter OEM | 500 fittings on a glass sample; a softer tip insert if the ribs mark the glass | With the glass samples |
| 23 | Lid mass: CAD 1,094.7 g; as built 1,100 to 1,108 g (lead 12.6 item 9) | The 1,100 g target is missed by a few grams on the estimate; the 1,120 g limit holds; no mass may be added | Lead engineer; CAD; silicone moulder | The tooling phase takes mass out: core out the rim (15 g or more, est.), the all-silicone variant (10 g), a 1.0 mm plate (under 2 g); the weigh-in of the first complete lid | Before the rim tool |
| 24 | The cell in the head: the largest thermal risk left (lead 12.6 items 4 to 6) | S1 in the production heat configuration is expected to pass with under 3 K to spare at Low: marginal, so S5 runs in Rev A in any case | Founder (tests); electronics; lead engineer | S1 and S5 (Rev A), S1 again at the production drum height (Rev B), with the drum top (TD) and the air under the head rim (TU) logged | Rev A and Rev B |
| 25 | Strut tone (lead 12.5 item 10) | A watch item: four struts can excite a low-order tone | Fan OEM; founder (A5) | The fan maker's check; A5 listens for it | Fan RFQ; Rev A |
| 26 | Touch temperature of the drum top (Issue 34) and the grip head (spec R14) | The drum top is estimated at 62 to 70 °C at Medium against the 60 °C puck-top target; the head misses 50 °C on a long Low cook | Lead engineer; founder (tests) | Rev B logs the drum top (TD) and the head; the lead decides whether R14's puck-top target stands | Rev B |

---

## Issues found in the spec and its sister documents

"Spec" means `V2_design_spec.md` at D4 unless D3 is named. Part A shows how the lead ruled on the sixteen points the first D4 draft of this document raised, and what this document now says. Part B lists the other issues, open or new; they are listed, not fixed. How the D3 issues of this document were carried or closed is in Appendix A.

**A. The sixteen points of the first D4 draft, as ruled.** How to read this table: one row per point, with the first draft's issue number (a dash where it was raised in the tables or the register rather than the Issues list), the ruling and where this document follows it.

| Point | First-draft issue | What was raised | Ruling | What this document now says |
|---|---|---|---|---|
| 1. Mesh sleeve: cleaning and wicking | 1 | The fixed two-layer mesh is a crevice; its lower edge sat 0.37 mm above the dish floor, so oil could wick up it past the holes' 1 mm margin | **Ruled, lead 12.4 item 7:** the sleeve stays fixed; both edges get a continuous seam weld, not tacks; the lower seam is a solid band, so no open mesh lies within 1.0 mm of the dish floor (CAD now draws it); a new oil test and before-and-after dishwasher measurements | 2.1 (sleeve and fixing), 3.3 (tests), 3.4 (cleaning), 4.3 B7, 6.4 |
| 2. Drip dish under tilt | 2 (and 23) | The dish holds about 6 cm³ level but 0.8 cm³ at 2°: a tilted lid pours grease through the holes; spec 8 told the user to tilt the far edge up | **Ruled, lead 12.4 item 9:** the claim is narrowed to "while the lid sits on the pan"; the instructions say lift it level or tip it away from the food; Rev A weighs what collects per cook, and more than about 1 cm³ adds beads or a retaining mesh to the dish | 3.2, 3.3 (claim, table, tests), 3.8, section 7 row 9. The spec's user flow now says the same (lift it level or tip it away from the food) |
| 3. 3.2 mm glass | 3 | 3.2 mm glass broke the 1,120 g limit once the items CAD did not carry were added | **Ruled, lead 12.4 item 14:** 3.2 mm is not pre-approved; ask for 3.0 mm; a 3.2 mm-only quote comes back to the lead | 1.1, 2.5, 6.1 (3.0 mm only) |
| 4. Which side of the cone may carry a burr | 4 | "Burrs to the outside of the grease path" put the burr on the food side | **Ruled, lead 12.4 item 8:** holes cut or pierced from the food side inward; the outside smooth and burr-free; a raised edge up to 0.15 mm on the inside accepted | 1.5 rule 8, 2.1, 4.3 B4, 6.4. CAD's supplier notes and the spec now say so |
| 5. Ribs against posts (two stops for one part) | 5 | The nut's posts and the cap's ribs both touched; glass waviness would load the glass or open the nozzle | **Ruled, lead 12.4 item 10:** the 12 ribs are the only hard stop; the posts get 0.4 mm of clearance (CAD now draws it); the ledge seal gives the preload and takes 1.5 mm of travel; the ramp brings the ribs on in the last 5°; rounded tips; a 500-fitting test | 2.1, 2.2, 5.2, 6.1, 6.3 |
| 6. Matte seam without a second shot | 6 | Spec 4.1 line 10 and a CAD label still said "two-shot, matte-black second shot" | **Ruled, lead 12.3 item 11:** body colour moulded in, fine matte texture, no paint; the final cost reconcile removed the spray and its masking fixtures; spec 4.1 now says one shot in the body colour and the CAD label says texture | 1.1, 2.3, 5.2, 6.5 |
| 7. Rim process | 15 | Did lead 9.8's "seals in LSR" cover the rim? The cost model priced a compression-moulded rim | **Ruled, lead 12.4 item 12:** the rim is platinum-cured silicone and may be compression moulded; "liquid silicone rubber" is for the small seals; the RFQ asks for both | 1.1, 1.5 rule 5, 2.5, 5.2, 6.2 |
| 8. Trim band's edges and hold | 7 | The rolled edge over a bead was not drawn, added mass, left a 0.3 mm cutting edge and could trap water | **Ruled, lead 12.4 item 13:** the band is inlaid in a groove of the rim with both steel edges covered by silicone lips, insert-moulded or snapped in; the all-silicone rim stays the alternative (10 g lighter) | 1.1, 2.5, 3.5, 3.8, 4.1, 5.2, 6.2, 6.4 |
| 9. Basket hold | 9 | The basket's hooks were not drawn, and they also set the frame's preload on the ledge | **Ruled, lead 12.5 item 16 and 12.6 item 13:** the cartridge is the carrier; the basket's hem snaps over the G5 bead and three notches key it to three ribs on the cap skirt (CAD now draws it); the ramp, the detent and the 1.5 mm spring travel are tracked | 2.1, 2.2, 3.1, 3.2, 4.3, 5.2, 5.3, 6.3, 6.4; section 9 item 19 |
| 10. Board set through the neck | 27 | With the flex soldered at both ends the board set had to pass the neck's Ø47 bore | **Ruled, lead 12.6 item 1:** the fan board (Ø33) sits at the foot of the neck on the plate; the board set passes through the neck bore. The joining of the drum parts, the neck and the head is still to be confirmed in CAD with the tool maker | 2.4, 4.1, 4.4 (ST4 to ST7) |
| 11. Air round the head at Low | — (1.2 row 11 and the register) | The air-round-the-head figures assumed a 75 °C exhaust at Low; the 1-D model gives 80 °C, so the head would be warmer | **Ruled, lead 12.6 items 2 to 6, with 12.4 item 4:** the shield in the neck and the bright underside; the expected cell temperatures (Low 55.5 °C steady); the step-up capped at Medium; S1 in the production heat configuration and S5 in Rev A in any case; Low is for gentle cooking; Rev B logs the drum top and the air under the head rim (12.6 item 12) | 1.1, 1.3 rows 11 and 15, 2.4, 3.9, 4.6 |
| 12. Media area | — (1.1 row 8c and the register) | "0.108 m²" (CAD) against 0.102 m² in the model | **Ruled, lead 12.4 item 6:** 0.108 m² before potting; about 0.10 m² active (0.102, range 0.093 to 0.107) | 1.1, 2.2, 6.3 |
| 13. Cartridge life | — (the register) | The life of about 30 cooks was a D3 estimate held pending | **Ruled, lead 12.5 item 9:** "about 30 cooks (range 19 to 37), estimate", carried from the D3 loading model, no pending marker; test F3 decides | 2.2, 3.6, 3.7 |
| 14. Packaging | 31 | The D3 box (34 × 34 × 14.5 cm) left about 4 mm of pulp | **Ruled, lead 12.4 item 16:** the box is re-sized to about 355 × 355 × 160 mm; freight and storage re-costed (done in `BOM_and_cost.md` 4.4) | 4.7, 6.0. Open detail: the tray's pocket for an unfitted basket (4.7) |
| 15. Sharp seam lip | 28 | A knife edge on the outside of the product, in brittle glass-filled PBT | **Ruled, lead 12.4 item 15:** 0.2 mm stays the drawing value; Rev B compares machined 0.2 and 0.5 mm inserts and the drawing relaxes to 0.5 mm if the exhaust stays out; the lab is asked about its sharp-edge check | 2.3, 4.6, 6.5, section 7 row 2 |
| 16. Magnet and sealant notes | 32 and 22 | The interlock magnet was on two spec lines; the prototype list's acetoxy RTV108 was listed for the basket | **Magnets ruled, lead 12.6 item 7:** three magnets, in the cartridge (final-pass inputs C.4: counted once). **Sealant:** not a numbered decision-record item; settled by the lead's inputs for this pass (final-pass inputs D.4, cost reconcile inputs C.7): any prototype sealant inside the dome is a food-grade neutral-cure silicone, and G0-13 is now one | 1.1 (8g, counted once in line 8), 2.2, 1.5 rule 3, 4.6 |

**B. Other issues, open or new.** How to read this table: one row per issue, where it comes from, what is wrong, and its status or a suggested way forward for the lead.

| # | Where | Issue | Status, or suggested way forward (lead decides) |
|---|---|---|---|
| 8 | Lead 9.8 (seals in LSR) against spec 4.1 line 8 (2K seals on a PP-GF30 cap) | **LSR does not bond to PP, and LSR moulds run hot** (about 150 to 200 °C [recalled, general practice]), at or above the cap's ≥ 140 °C heat-deflection floor. A two-shot LSR overmould may distort the cone and the ribs that set the nozzle. The G10 lip adds a second LSR feature, on the frame | Open. Quote G4, G5 and the G10 lip as separate LSR rings in moulded grooves and as two-shot with a mechanical lock (6.3). A cap in a resin LSR bonds to is a costlier third option |
| 10 | Lead 9.2 (moulded combs) against CAD V4 | **Comb support is on the dirty face only.** Flow is upward, so the pressure pushes the pleats toward the clean face, where nothing holds their spacing. Mini-pleat packs normally carry spacers on both faces [recalled K06] | Open. Ask the filter OEM for combs on both faces, or a test showing the spacing holds at twice the highest working pressure (6.3) |
| 11 | Lead 9.2 (up-flow); lead 12.2 item 1 | **The pack's dirty face looks at a hot steel flange.** The lower PET scrim (rated 120 to 150 °C, K06 A4) is 4.65 mm above the flange at r 50, which reaches 150 to 215 °C in fan-off abuse [K09] (about 70 °C in normal use at Medium, 78 °C at Low [CFD coupled]) | Open. S2 to log the pack underside and the flange, not only the cap and potting; consider a higher-rated lower scrim if S2 shows scorching |
| 12 | Spec 3.2 row 28, 4.1 line 8 against R12 and S2 | The cartridge cap and frame are specified at heat-deflection ≥ 140 °C (0.45 MPa), but the cartridge must survive 150 °C with no deformation. The cone is the air-wash slot floor and the ribs set the nozzle, so a small sag changes the jet | Open. Ask for ≥ 150 °C at 0.45 MPa in the cartridge RFQ (6.3); S2 decides |
| 13 | Lead 9.2 (PU or silicone ≥ 140 °C); CAD V4 potting ring 0.9 mm | **A polyurethane potting rated 140 °C may not exist in filter grades** (K06 recalls 80 to 110 °C, some 120 °C; P02 found no rating). Silicone reaches 180 to 200 °C (K06). Both bond poorly to PP without a key or treatment. CAD V4 leaves only a 0.9 mm ring for it | Open. Plan on a neutral- or addition-cure silicone; the filter OEM names the grade, its rating, how it keys to the PP, its minimum gap, and checks cure on our media (6.3) |
| 14 | Lead 9.2 (straight pleats cut round) | **Every cut pleat end round the perimeter is a possible bypass** | Open. Per-lot bypass test by particle counts (6.3); a light-table check of the potting at C5 |
| 16 | Lead §8.4 and 12.4 item 13 (all-silicone alternative) against CAD V4 | **The all-silicone alternative is not just "band off".** The brim takes its stiffness from the band | Open. Give the alternative its own brim profile, by a tool insert or a separate tool; quote it in the rim RFQ (6.2) |
| 17 | Spec 4.2 against CAD | **Mass items not in CAD** (the thicker gaskets, the trim band's groove and lips) | **Ruled, lead 12.6 item 9:** CAD 1,094.7 g; as built 1,100 to 1,108 g; the target is missed by a few grams, the limit holds; no mass may be added; mass comes out of the rim first (section 9 item 23) |
| 18 | Spec R10 against `BOM_and_cost.md` section 8 | **The cartridge misses the consumable cost target on paper** (6.0) against R10's ≤ $2.5 at 1k and ≤ $1.8 at 10k | Open. The filter OEM's quote decides (RB-13; 6.3) |
| 19 | Spec 9.3 S4 against G1 | G1 asks the glass makers for ΔT ≥ 180 K, but S4 quenches "from 180 °C into a cold rinse", which is only about 160 to 165 K with 15 to 20 °C water | Open. Make S4 match G1 (heat to about 200 °C before the quench), or lower G1 |
| 20 | Spec 3.2 rows 23, 29 | The chimney (Ø70.0, PP-GF30) runs in the well bore (Ø70.4, PPS-GF40) with 0.4 mm diametral clearance. Draft, ovality and moulding tolerance on two glass-filled parts can use all of it | Open. Near-zero draft on short seal lands (5.2); a tolerance study; the honeycomb's skin sealed with the potting silicone (4.2 C6) |
| 21 | Spec 7.1 against K09 §4, K12 §3.1 | The clamp nut's snap detent and locking tab are on PPS-GF40, which has 1.5 to 2 % elongation and is unsuited to snap features. The tab is not drawn | Open. A short, stiff key into a hub notch, or a separate stainless spring clip; test the hold after heat ageing (section 9 item 2) |
| 24 | Spec 4.1 line 8, R24 against K11 §12.3, §12.8, §13.1 | K11 asks for synthetic media (no glass fibre: fibre shedding above food, and Prop 65 lists inhalable glass-wool fibres). The spec uses glass media between scrims (lead D3) | Open, not a change to D4. Get a fibre-shedding statement and a media flammability statement; a Prop 65 view from counsel |
| 25 | Spec 1.1 (dome assembly permanent) against K09 §6 and K10 B7, B8 | K09 and K10 treat the rim as a replaceable wear part on gas and warn that stretch-on rims trap dishwater and grease. The rim is permanent, with a 13 mm seal fin and a band under lips | Open. Decide whether the rim is user-removable; if not, make it a service part (3.6) and give it drain paths; S4 checks for trapped water |
| 26 | Spec 7.4 (seal schedule) | The frame-to-ledge seal had no ID | **Ruled, lead 12.4 item 11:** G10, a flame-quenching joint (gap under 0.5 mm over a land of 2 mm or more); spec 7.3 and 7.4 carry G10 with CAD's 2.0 mm land and the flame-quenching rule |
| 29 | Spec 4.1 line 16; `electronics.md` B6 | The head board's FR-4 grade is not stated (K11 asks for a glass transition of 150 °C or more); the fan board's is (Tg ≥ 170 °C) | Open. Add the grade to the head-board specification |
| 30 | `BOM_and_cost.md` 6.1 (end-of-line fixtures "flow, rpm, leak") | The leak test is budgeted but not defined in the spec | Open. Proposed definition in 4.5 (complete lid on a sealed plate, dome suction against a golden-unit window; G5 and G10 checked by eye and feeler) |
| 33 | `electronics.md` B6 (fan board 1.2 mm from the USB-C body) | **The USB-C receptacle sits in the neck air beside the fan board** (plate 79 to 92 °C running, 110 to 120 °C at a hot wake). Typical sealed receptacles are rated to about 85 °C [recalled]; the neck air there is estimated at about 55 to 80 °C (est.) | New. Specify a receptacle rated 105 °C or more, or confirm the 85 °C part's margin with a thermocouple on the receptacle in Rev B (TD and TU are already logged) |
| 34 | Spec R14 (puck top ≤ 60 °C in use) against `electronics.md` B7 | **The drum top is estimated at 62 to 70 °C at Medium and 70 to 78 °C at Low** (est.): over the 60 °C puck-top touch target. Spec R14 still lists the puck top as "not yet estimated" | New. The lead decides whether R14's puck-top target stands (the drum top is not a grip: the head and neck are), or a lower-emissivity or textured skin is wanted; Rev B logs the drum top (TD) in every thermal test (lead 12.6 item 12) |
| 35 | `electronics.md` B6 (board set soldered at both ends) and CAD (shield with a closed flex slot) | **The heat shield must be on the main flex before the second end is soldered.** Its flex slot is closed (13 × 1.5 mm) and neither board passes it, so the shield cannot be fitted after the board set is made | New. The electronics assembler threads the shield onto the main flex before soldering its second end (4.1, 4.4 ST6); or the slot is opened to the edge (more radiation through the gap). CAD and electronics to confirm |
| 36 | Lead 12.6 item 3 (bright ring r 25 to 37) against CAD (`lowe_film` r 25.05 to 35.0) | The bright ring was drawn 2 mm short of the ruled radius (the head's outer edge round is at r 35 to 37) | **Ruled, lead 12.7 item 5:** r 25 to 35 mm, as CAD draws it; the finish does not run onto the edge round. This document says r 25 to 35 (1.1, 2.4, 5.2) |

---

## Appendix A. Changes from D3 to D4

**Why.** The D3 shape failed in simulation: all of the fresh air short-circuited into the basket band 0.7 mm below the air-wash slot, and about 91 % of the exhaust was drawn back into the fresh-air gap. The lead ruled the fix (decision record sections 10 to 12), CAD V4 was built to it, and the fix study found it works in simulation. Then the fan electronics were moved to the foot of the neck to keep the cell cool (lead 12.6). This revision moves the document to those parts.

**What changed, section by section.**
- **Opening.** A one-screen plain-words summary replaces the D3 notices ("lead section 10 came after this revision") and the [§10] tags. Basis re-ordered by authority (decision record 1 to 12.7, CAD V4 as released, the airflow results, electronics revision 4, spec D4, BOM D4 final). Tags: [CAD V4], [CFD coupled], [CFD fix], [CFD old] and [model D4]; no pending tag is left. "What to do first" sends five RFQs, the basket one included.
- **1.** One row per CAD body with its mass, material, temperature and rating (1.1); the reasons per spec line (1.2); the detailed temperatures (1.3) from the coupled airflow runs, the 1-D model and electronics revision 4; the zones (1.4); rules (1.5) with the burr side, the 125 °C parts, the potting in the drum and the captured magnets.
- **2.** The groups of changed parts in detail: stepped basket (with the hem, the wider ledge and the seam-welded sleeve), cartridge, drum (with the plate insert and the service strut), fan board with the flexes and the heat shield, rim with the inlaid trim band, glass and gaskets.
- **3.** Cleaning for the D4 parts: the three groups; the basket snapped onto the cartridge; the narrowed drip claim with "lift it level or tip it away from the food"; the tests that check it; the cone and mesh cleaning; charging that waits; the notes on speeds, noise and the warm head.
- **4.** Assembly: the board set (head board, main flex, fan board) from the electronics assembler; basket stations B1 to B11; CM stations ST0 to ST13 in the order the parts allow (tail through the drum, then the board set down the neck); end-of-line test mapped to `electronics.md` B8, with the thermostat's hot-plate check; the hand-built prototype; packaging re-sized.
- **5.** DFM: the lower drum and cap band with the plate insert, the service strut and the sensor pockets; the frame's sealing flange; the basket's hem; no thermostat on the guard.
- **6.** A price section (6.0) and RFQs at D4 sizes: glass 3.0 mm only; rim by both processes with the inlaid band; cartridge with the ribs as the only stop, the G10 joint, three magnets and the spare cap; stamping house with both perforation routes, holes from the food side, the seam-welded sleeve and the hem; drum mouldings with the plate insert and the hollow strut.
- **7, 8.** Compliance and IP kept, with the D4 features, the narrowed drip claim, the noise wording and the sharp-lip question.
- **9 and Issues.** Tracked open items extended to 26; the Issues list shows the sixteen points of the first D4 draft as ruled.

**Changes in the final pass** (23 November, evening; decision record 12.4 to 12.6, electronics revision 4, CAD released at 18:35, the final cost reconcile). What changed in the body:
- "Deck board" became the **fan board** at the foot of the neck on an aluminium plate moulded into the drum top, with the heat shield, the bright ring, the main flex soldered at both ends and the five-trace tail through the hollow service strut (lead 12.6 items 1 to 3 and 7).
- The fire thermostat moved from the inlet guard to the fan board's plate (lead 12.6 item 8, final wording); the exhaust sensor to the seam roof; the Hall switch to the deck flange over three magnets.
- The basket gained the inward hem with three notches (lead 12.6 item 13), the wider ledge ring (G10, lead 12.4 item 11) and the seam-welded sleeve with its solid band (lead 12.4 item 7); its mass is 71.1 g (the earlier 61 to 63 g figures were low by a CAD fault).
- The rulings of lead 12.4 items 6 to 16 and 12.5 items 9, 11 to 14 and 16 were applied (Issues, part A).
- The temperatures inside the lid were taken from the coupled final runs, the cell and head temperatures from electronics revision 4, and the plate and fan-board temperatures from its B6. The first draft had quoted the basket's outer wall as the puck drum's outer face; the puck drum is not in the interior model, and 1.3 now says so.
- Medium is 4.0 L/s, one number; the noise estimate is stated as it is (about 47 dBA, the 45 dBA target not met on the central estimate); Low is for gentle cooking.
- Mass: 1,094.7 g by CAD; 1,100 to 1,108 g expected as built.
- Prices: collected in 6.0 from the final cost reconcile.

**Changes in the closing pass** (23 November, late evening; the final airflow report `fix_final.md` and the cost documents released, decision record 12.7 added). What changed in the body:
- Every value that waited for a release is now the released value; no pending tag is left. The status line at the top states where the independent review of the airflow simulation stood at closing.
- Temperatures from the final report where they differed from the runs read earlier: Low (its run was extended) dish 103.8 / 110.4 °C, gas entering the pack 75.6 / 88.1 °C, frame up to 81.2 °C; the 260 °C pan (second coupling step) glass 69.6 / 104.2 °C and outer face 101.4 °C, dish 107.5 / 117.3 °C, gas entering the pack up to 88.7 °C, cap up to 101.7 °C; the leaking rim seat (second coupling step) gas entering the pack up to 116 °C and dish 126.8 / 128.4 °C; the rim over a 260 °C pan about 181 °C (it read 182 by rounding). Medium and High were unchanged.
- The Low dome dew point is 62.1 °C, not 63.0 °C (the extended run; lead 12.5 item 2). The glass's condensation margin is quoted from the report (19.5 K at Medium, 22.2 K at Low).
- Added from the report: the sensitivity run with warm air outside the glass (about 6 K warmer glass), the leaking seat's glass, the cone at Low, the dish over a 260 °C pan in the safety lines, and why the report's exhaust (68.3 °C at Medium) sits below the 1-D model's design value (72 °C). The outlet jet is quoted from the coupled runs (about 60 °C at Medium, 69 °C at Low; the exterior study gave 61 and 67).
- 6.0 checked price by price against the released cost files (all 82 unchanged) and given the rest of lead 12.7: landed at 10 % duty, delivered to the backer, the one-time costs, the optional prototype items, and what the numbers say (items 3 and 4).
- Lead 12.7 item 5 applied: magnets 2 × 1 × 2 mm; the bright ring r 25 to 35 mm (Issue 36 closed); the thermostat's drawn envelope is a maximum and the part specified is 15 to 20 × 5 to 7.3 × 2.5 to 3.8 mm; struts three of 1.2 mm and one service strut of 2.5 mm. Lead 12.6 item 8's fallback (a thermostat on the collector floor with a second hollow strut) and its plain statement that the thermostat is a slow backup sensing the same mixed gas are now in 2.4.

**Part numbers.** Every D3 number still names the same part (spec 4.1 at D4); 19 (the fan board, with its gap pad and the fire thermostat) is new; the aluminium plate belongs to part 10 and the heat shield and the bright ring to part 11, as spec 4.1 groups them; none is withdrawn or reused. Parts 6, 7, 8, 9, 10, 11, 14, 16 and 17 changed their content.

**Key numbers, D3 → D4.** How to read this table: one row per number that moved, with both values and the reason.

| Quantity | D3 | D4 | Reason |
|---|---|---|---|
| Seat planes | Two (10 in at z −66, others at about −73) | One, z −73; 10 in fin extended about 7 mm | Lead 10.2 item 1 |
| Trim band | 0.3 × about 18 to 20 mm (CAD v3 flat ring r 142.4 to 162.4), 45 g, shape open | 0.3 × 5 mm flat ring r 157.4 to 162.4, 12 g, edgewise-rolled, inlaid under silicone lips | Lead 10.6, 12.3 item 6, 12.4 item 13 |
| Basket | Ø148 cup, flat tray with a 2 mm lip, 11.5 mm perforated band, 55 g | Stepped: drum with an inward hem and three notches, flange r 50 to 74 falling 1 mm, cone r 50 to 41 with 717 holes, dish Ø82, ledge ring r 71.0 to 73.65; 71.1 g | Lead 10.2, 12.2, 12.4 items 7 and 11, 12.6 item 13 |
| Basket capacity before spilling (level) | Tray about 28 mL | Dish about 6 cm³, flange corner about 5 cm³ (est.); 0.8 cm³ at 2° of tilt | New shape; lead 12.4 item 9 |
| Cartridge | Ø132 field in a Ø140 frame, 0.099 m² net, cap to r 74, 83 g | Ø138 field in a Ø146 frame on a ledge, about 0.10 m² active (0.108 m² before potting), nozzle lip at r 76 with 12 ribs, three magnets, 84 g | Lead 10.2 items 3 to 5, 12.2 item 4, 12.4 item 6, 12.6 item 7 |
| Puck | Deck + upper shell with a 4 to 5 mm reveal and 8 struts | One drum: lower drum + cap band with the aluminium plate, seam 30° up, 4 straight struts (one hollow), sharp lip | Lead 10.3, 12.1 item 1, 12.6 items 1 and 7 |
| Electronics | One head board with the boost and a load switch; signal flex on ZIF connectors | Head board with the battery-rail switch; fan board at the foot of the neck on the plate, with the fire thermostat; 2.6 A main flex soldered at both ends; five-trace tail; heat shield; bright ring | Lead 12.1 item 5, 12.6 |
| Fire thermostat | 170 °C part on the inlet guard | 150 ± 5 °C strip bimetal on the fan board's plate, a slow backup | Lead 12.6 item 8 |
| Lid mass | 1,098 g (CAD v3), limit 1,100 g | 1,094.7 g (CAD V4); 1,100 to 1,108 g as built; target 1,100 g, limit 1,120 g | Lead 10.6, 12.6 item 9 |
| 3.2 mm glass | Rejected: 1,134 g | Not pre-approved: about 1,136 to 1,144 g as built (calc) | Lead 12.4 item 14 |
| Medium | 3.6 to 4.0 L/s, set later | 4.0 L/s; about 47 dBA estimated | Lead 12.4 items 1 and 3 |
| Touch time at the CM | About 17.9 min | About 20.7 min (est.) | Fan board, tail and sensors, board set through the neck |
| Prices and tooling | Ex-works $49.26 / $37.90 / $33.58 at 1k / 5k / 10k; hard tooling about $94k | Ex-works $54.31 / $42.14 / $37.50; hard tooling $99,800 (6.0) | Lead 11 item 4 (D3); lead 12.7 item 1 (final reconcile) |

**This document's D3 issues.** How to read this table: each D3 issue number and where it went.

| D3 issue | Now |
|---|---|
| 1 Trim band shape | Closed: lead 12.3 item 6 and the BOM route (edgewise-rolled flat ring). Its hold: ruled by lead 12.4 item 13 (Issues part A, point 8) |
| 2 Band hold with temperature | As D3 issue 1; the lips' hold after heat ageing is tested in S4 |
| 3 LSR on a PP cap | Issue 8 |
| 4 All-silicone fallback brim | Issue 16 |
| 5 Comb support | Issue 10 |
| 6 Basket top band with four jobs | Superseded by the stepped basket; the hold: ruled (Issues part A, point 9) |
| 7 Flat tray holds grease only level | Superseded by the dish and flange; ruled (Issues part A, point 2) |
| 8 Dirty face looks at a hot tray | Issue 11 (now the flange) |
| 9 Mass items | Ruled, lead 12.6 item 9 (Issue 17) |
| 10 PU potting at 140 °C | Issue 13 |
| 11 Cut pleat ends | Issue 14 |
| 12 Cartridge cost | Issue 18 |
| 13 Cap heat-deflection | Issue 12 |
| 14 Spec 8 step 3 wording | Ruled with the tilt (Issues part A, point 2); spec 8 for its author |
| 15 S4 against G1 | Issue 19 |
| 16 Synthetic media | Issue 24 |
| 17 Permanent rim | Issue 25 |
| 18 Joining of puck parts | Ruled in part (Issues part A, point 10); the joining methods are still to confirm in CAD |
| 19 Chimney and well clearance | Issue 20 |
| 20 PPS locking tab | Issue 21 |
| 21 Prototype RTV108 | Closed (Issues part A, point 16) |
| 22 FR-4 grade and Hall grade | Partly closed by `electronics.md` (fan board Tg ≥ 170 °C, 125 °C Hall switch still to find); the head board: Issue 29 |
| 23 Leak test undefined | Issue 30 |
| 24 Lead section 10 not yet applied | Closed by this revision |

**Kept out of the body on purpose** (history): the D3 band 0.7 mm below the slot and its 100 % short-circuit; the 91 % recirculation; the [CFD final] temperatures (glass 103 / 118 °C, tray 177 °C, the supersaturated cartridge inlet); the D3 tray capacities; the held basket RFQ and the "as drawn" D3 basket for the fog test (now not in the baseline plan, lead 12.3 item 15); the first D4 draft's deck board on the outer deck, its rolled-edge trim band, its outward-curled basket rim, its tacked sleeve and its comparison-run temperatures.

---

## Revision notes

**23 November 2026, revision D4, closing pass** (decision record 1 to 12.7, with 12.5 item 2 and 12.6 items 7, 8, 9 and 13 in their final wording; `analysis/cfd/fix/fix_final.md` and `fix_final.json` of 19:08, released by `DONE_cfd.txt`; the cost documents released by `DONE_cost.txt`; CAD as released by `DONE_cad.txt`). Notes on method:
- Every value that had waited for a release (24 simulation values and 82 prices) was checked against its released source; what moved is listed in Appendix A, "Changes in the closing pass". The register `docs/_d4_pending/materials_register.md` records the check and that no marker remains.
- Simulation values: the tables of `fix_final.md` and `fix_final.json`; the basket drum's hottest point, the perforated cone and the cartridge frame from the metrics files of the same final cases (`fix_cpl_Q4`, `fix_cpl_Q3`, `fix_cpl_Q4_pan260_i2`, `fix_cpl_Q4_leaky_i2`). Prices: `cost_canonical.json`, `BOM_and_cost.md` tables `bom_lines`, `tooling`, `basket_routes` and `waterfall_ref`, and `bom_prototype.csv`. Masses: `mass_table.json` (unchanged).

**23 November 2026, revision D4, final pass** (decision record 1 to 12.6; CAD V4 released at 18:35; electronics revision 4; the 1-D model `v2_fix.md`; the coupled final airflow runs; the final cost reconcile; `docs/_d4_pending/final_pass_inputs.md` parts B and E). The first D4 draft of the same day is kept in `docs/archive/materials_cleaning_assembly_D4_stage2.md`. Notes on method:
- Masses are `cad/out_v4/mass_table.json` as released (complete lid 1,094.7 g), one row per CAD body in 1.1.
- Temperatures inside the lid: the coupled runs `fix_cpl_Q3`, `fix_cpl_Q4`, `fix_cpl_Q6` and `fix_cpl_Q4_pan260` (and `fix_cpl_Q4_leaky` for the leaking seat), read from their metrics files because their write-up `analysis/cfd/fix/fix_final.md` had not landed (the closing pass replaced them with the report's values). Exhaust, fan and noise figures: `analysis/model/results/v2_fix.md`. Cell, head, drum-top, plate and fan-board temperatures: `docs/electronics.md` revision 4, B6 and B7.
- Prices: collected in 6.0 from `docs/BOM_and_cost.md`, `docs/_d4_pending/cost_canonical.json` and `docs/bom_prototype.csv`.
- Applied from `docs/_d4_notes_electronics.md`: the block "Revision 4 changes for the other documents" (R4-D items 1 to 13) and the block R4-E (items E33 to E38), R4-E winning where they differ.
- New estimates made here, each marked (est.) or (calc): the dish and flange capacities and the dish's fill before it reaches open mesh, the rib-contact geometry, the trim band's edge strain, the cone development, the touch time, the neck-air temperature at the USB-C receptacle, 3.2 mm glass on the as-built estimate.
- Kept from D3 without change: the compliance rows and IP facts (with their "verify" flags), the regulatory basis of table 1.4, and the moulding rules of 5.1.

**23 November 2026, revision D4, first draft** (decision record sections 10 to 12.3; CAD V4; airflow fix study; `electronics.md` revision 3). It moved the document from D3 to the CAD V4 parts and raised the sixteen points that lead 12.3 item 11, 12.4, 12.5 and 12.6 then ruled.

**23 November 2026, revision for spec D3, and its cross-document consistency and safety audit.** Applied lead sections 8 and 9 (flat mini-pleat cartridge with up-flow, check-skirt deleted, LSR seals, rolled-edge trim band, basket finish order, tracked open items) and the audit's corrections (reviewed CFD numbers, fire test S3 at a lab only, the [CFD final] tag's limits). The independent review of the D2-based version and its change table are in `docs/archive/materials_cleaning_assembly_D3.md`.

*End of document E4.*
