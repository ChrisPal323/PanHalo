# PanHalo V2: lead decisions on spec draft D1

Date: 23 Nov 2026. This file is binding. Where it differs from `V2_design_spec_draft.md`, this file wins.

## 1. Baseline
Spec draft D1 is accepted as the V2 baseline: C2 lid platform (PPS hub and nut clamp, make-up annulus in the hub, basket fitted from below), a C1-type puck (scroll-less backward-curved wheel, 360-degree exhaust reveal), a radial pleated cartridge with a carbon honeycomb plug loaded from below, one 18650 in the grip head.

## 2. Open decisions closed
| # | Decision |
|---|---|
| D1 | Dome: tempered glass for launch. First prototype uses a purchased clear polycarbonate dome (fan-on use only). A moulded PPSU "Light" dome stays a later option. |
| D2 | Glass 280 mm with a 92 mm hole; ask two lid factories to confirm in writing. Fallback 300 mm with a 100 mm hole. |
| D3 | Particulate media: mechanical F9/E10-low glass media, to be confirmed on the filter rig (gate F1) by discharged efficiency per pascal. |
| D4 | Carbon: honeycomb plug in the single cartridge. |
| D5 | Speeds: Low 3 L/s, Medium 4 L/s, High 6 L/s (the draft's Quiet / Normal / Boost). See section 3 for the controls. |
| D6 | Production fan: custom 80 mm backward-curved wheel and motor from a fan OEM. Prototype fans, in order: (a) the founder's own V1 blower, which web scouting identifies as a 97x33 mm class part and which is good enough for bench flow tests in the new low-resistance path; (b) Same Sky CBM-7530BF-150 in the Rev A puck; (c) printed 80 mm wheel on a Nidec 24H motor as the stretch goal. |
| D7 | Cell: one protected 30Q-class 18650 in the grip head. |
| D8 | Price: retail 99 USD, launch 89 USD, a limited 79 USD early-bird. Drop the 49 and 69 USD tiers. Cartridges 9.99 USD each, 24.99 USD for three. Say plainly to the founder that 79 USD retail does not carry the landed cost at 1-5k units. |

## 3. Controls (founder's instruction, 23 Nov)
The founder wants one button and an LED speed indicator. Nothing rotates. There is no user-visible Auto mode.
- One push button: the floating cap on top of the grip head.
- First press turns the fan on at Medium. Each further short press steps Medium -> High -> Low -> Medium. Press and hold for one second turns it off.
- Light ring split into three segments: one, two or three lit segments show Low, Medium, High (white).
- The same ring shows states: slow breathing while the fan runs on to cool a hot lid after "off"; amber for filter due; red blink for low battery or a fault; a moving segment while charging.
- Protective behaviour stays automatic and silent: step up one speed when the exhaust sensor exceeds its limit, run-on while the lid is hot, fan stop on the fire trip. The ring always shows the speed actually running.
- The draft's "Auto plus Max" scheme and tilt-boost are deleted from the user interface. The accelerometer is optional and not in the baseline BOM.

## 4. Styling language: floating discs
- Two crisp coaxial discs. The puck floats above the glass on the make-up shadow gap; the grip head floats above the puck on a recessed black neck.
- Puck: 123 mm, near-vertical sides, tight soft top edge (about R6), 1 mm crown, one 5 mm exhaust reveal treated as a fine dark seam (struts recessed and matte black). Not a bulbous pebble.
- Grip head: 74 mm disc about 23-24 mm tall on a 50 mm neck (section 8.5); halo is the 45-degree opal chamfer ring on the top edge, split into three segments; flush floating cap button in the centre.
- Graphite frit band on the glass around the hole hides the hub and gaskets. The stainless basket under the glass is detailed like a tea strainer and reads as the puck's twin below the glass.
- Rim: stepped warm-grey silicone seal with a slim brushed-steel trim band on top (section 8.4). The founder likes both materials.
- At most three bands in side elevation above the glass.

## 5. Targets that stay
Complete lid 1,100 g or less with 3.0 mm glass (section 8.6); about 60 mm above the glass (section 8.5); Medium at 45 dBA or less at 1 m (to be measured); temperatures per section 9.3.

## 6. Honesty rules for every document
- Performance figures are estimates until measured. Quote smoke capture as a range (about 65-85 percent of smoke mass per pass) and odour as about half per pass. Never "eliminates".
- The check-skirt on the air-wash slot is experimental: test with and without it; delete it if grease makes it stick.
- Mark every part or price as web-confirmed (reports R01, R02, P01-P04), recalled, or unverified.
- Do not publish V2 specifics before a provisional patent application is filed; a patent attorney must read the claims of US 12,185,869 B2.

## 7. Prototype path names
Gate 0: filter test rig plus the V1 blower on the bench. Rev A: works-like mule (metal basting-cover dome). Rev B: looks-like, works-like unit (clear polycarbonate dome, printed puck). Then tempered-glass samples from lid factories.

## 8. Founder feedback, second round (23 Nov): geometry changes
The founder accepted the cost structure and likes the design, and asked for four things: food that stands above the pan rim must not hit the filter basket; the lid must seal pans from 10 to 12.5 in; washable parts must come off the centre module and go in the dishwasher; there must be room for the battery. They like both the steel and the silicone rim. They also said "I don't really know what I'm looking at" and asked where the air under the lid comes from.

8.1 Food headroom (new hard requirement). The underside of the basket tray is at least 30 mm above the pan-rim plane on every pan size (worst case: the 10 in seat). In the ring between the basket and r = 100 the glass is at least 38 mm above that plane.

8.2 Glass. 280 mm diameter, 3.0 mm, spherical R 172, so the glass edge is at z = -66 and the hole edge at z = 0. Hole 92 mm, unchanged. A lid factory's stock high-dome form with 62-68 mm rise is acceptable if 8.1 still holds.

8.3 Cartridge and basket: flatter and wider.
- Pleat pack OD 140 / ID 62, 18 mm tall (z -15.5 to -33.5), 77 pleats, about 0.108 m2.
- Bottom cap to z -34.5. Tray underside at z -36.
- Basket 145 mm diameter; perforated band z -18 to -33.
- Cartridge top cap radius 72; the air-wash slot floor and exit move out to r 72 (exit height 4.5 mm). Check-skirt and nut posts move out to suit. Other slot, annulus and hub dimensions unchanged.

8.4 Rim. Seats for 10, 11, 12 and 12.5 in pans at about r 128 / 139 / 149 / 158. Rim r 126 to 165, lid outside diameter about 330 mm. Baseline construction: stepped platinum-silicone seal with a slim brushed-stainless trim band (0.3 mm, about 18-20 mm wide) on its top face. All-silicone is the fallback and what the first prototype uses (rim from a donor universal lid).

8.5 Heights and proportion (founder: "not too tall where it looks weird").
- Module trimmed to about 60 mm above the glass at the hole: puck top at +27, neck 10 mm, grip head about 23 mm (as low as the 18650 and its walls allow).
- The lid stands about 126 mm above the pan-rim plane (the previous draft was 113 mm).
- Proportion rule: total height above the pan rim is at most 0.38 of the lid diameter, and the silhouette must read as a lid with a low knob, not a tower. If a render looks tall, lower the head and neck first, then reduce the headroom to 27 mm; do not make the puck wider.

8.6 Mass. Expected about 1.05-1.09 kg with 3.0 mm glass (glass about 535 g). The 950 g target is withdrawn for the glass version; hard limit 1,100 g. The moulded PPSU dome (about 760 g complete) is the route to a light version. Show both to the founder.

8.7 Explain-it rule for everything the founder reads. Lead with plain labels.
- The lower gap around the puck is the fresh-air inlet. It replaces V1's ring of holes: one inlet all the way round instead of 16 holes in the lid.
- The upper gap is the clean-air outlet.
- Fresh room air goes down through the hub and is blown outward along the inside of the glass, sweeps down over the food and is pulled up through the basket, filter and fan.
- The fan removes more air than can leak in, so the dome stays under slight suction and every gap leaks inward.
- The air under the dome (about 5 litres) is replaced roughly once a second, so steam cannot build up and food sears instead of steaming. Quote the humidity and dew-point numbers from the model.

8.8 CFD on the final geometry must report: dome under-pressure at each speed with a sealed rim; the fraction of make-up air that short-circuits straight into the basket band (the band now sits just below the slot exit); temperature and humidity of the dome air at 0.3 g/s evaporation; recirculation from the exhaust reveal back into the inlet gap.

## 9. Rulings on issues raised by the document authors and reviewers (23 Nov)

9.1 Precedence. Section 8 and this section override sections 4 and 5 and both spec revisions where they differ. `BOM_and_cost.md` is the cost authority (ex-works about 48.5 / 37.3 / 33.0 USD at 1k / 5k / 10k, tooling about 95k USD); the spec cites it instead of carrying its own roll-up.

9.2 CARTRIDGE RE-ARCHITECTURE: flat mini-pleat disc, up-flow. The radial pleated cylinder does not close under the R 172 dome (the sloping slot floor cuts into the pack, potting takes 20-30 percent of an 18 mm pack, Medium misses its pressure and noise budget). Replace it:
- Cap (ember orange): top surface is a cone from (r 42, z -13.5) to (r 74, z -17.5); it is the air-wash slot floor. Exit gap under the glass about 4 mm at r 74. Outer skirt down to about z -21. Central chimney with the carbon honeycomb plug (66 x 22, z -15.5 to +6.5), bayonet ears and lip seal as before. The nut's six posts land on the cap at r 58.
- Filter: one flat round mini-pleat pack, straight parallel pleats, pleat field 132 mm diameter in a 140 mm frame, pleat depth 10 mm (z -21 to -31), pitch 2.5 mm, about 0.10 m2 of media. Pleat spacing is held by moulded combs in the frame (no hot-melt beads); the perimeter is potted to the cap skirt with a polyurethane or silicone compound rated 140 C or more. This is the factory dirty/clean seal.
- Flow: fumes enter the basket band, go down a 3.6 mm annular gap between basket wall and filter frame, turn inward under the pack (dirty plenum z -31 to -35), rise through the media, collect in the wedge-shaped clean plenum between the pack and the conical cap, and go up the chimney through the honeycomb to the fan. Grease collects on the underside of the media and drips onto the tray. The U-turn into the dirty plenum is the droplet separator.
- Basket: 148 mm diameter, 0.35 mm stainless; plain 3 mm band at the top, perforated band z -22.5 to -34 at about 40 percent open with the two-layer mesh sleeve; flat tray with a 2 mm raised lip, underside at z -36. It hooks onto the cap skirt.
- Food headroom stays 30 mm (tray underside to the 10 in seat plane). Height above the glass is unchanged.
- Check-skirt: removed from the baseline (thin flap in a greasy zone; unproven). Fan-off heat soak is handled by the run-on; keep the skirt only as an optional experiment.
- Prototype consequence: test cartridges can be cut from an off-the-shelf mini-pleat panel filter (10-12 mm pleat depth) and potted into a printed ring. No hand-pleated radial star is needed.
- The CFD run on the "final" geometry used the radial pack inside the basket. The dome-side flow is the same; say so wherever those results are quoted.

9.3 Speeds and noise. Low 3.0, Medium 4.0, High 6.0 L/s. Medium is a firmware set-point, tunable between 3.6 and 4.0 L/s on the prototype to meet 45 dBA at 1 m. The estimate sits at the target with no margin and about 4 dB of uncertainty: measure early.

9.4 Temperatures. Hot-side parts (fan, deck, hub, nut, cartridge cap and potting) are rated for 120 C continuous. Controls: step up one speed when the exhaust sensor passes 85 C. Fire trip: provisional level 150 C, rate-of-rise trip armed only above 120 C; both are set from the gas-stove test. Prototype rule: no gas cooking with the fire stop enabled until that test has set the thresholds. Exhaust-sensor fault (open or short): fan goes to High, ring blinks red, the user can still switch off.

9.5 Cell. 30Q-class 18650 (75 C discharge rating) with a protection circuit rated 5 A or more (a flat-top cell plus a separate 1S protection board if no protected 30Q can be bought). Firmware: charging allowed 5-43 C; discharge cut-off 65 C. Hardware: charger NTC window, resettable 72-77 C cut-off, 5 A fuse. Prototype rule: dummy-cell thermal tests first; live-cell tests abort at 55 C. Leave at least 1 mm of insulation gap between cell and PCB.

9.6 Electronics. Halo LEDs: 12 white, 6 amber, 3 red. Pack connector rated 3 A or more (not JST-PH). Add a load switch in the fan supply driven by the hardware interlock chain so "off" is a true off (prototype: a high-side P-MOSFET if the boost module passes voltage when disabled). MCU: a 24-32 pin part. The dead-front battery and filter icons are deleted; ring colours carry those states. Prototype ring: 24 pixels.

9.7 Prototype route. Rev B fan: a printed 80 mm wheel on a small outrunner motor with a sensorless ESC is the planned route; a taller swap-in cap (+14 mm) for the Same Sky 7530 blower is the fallback so Rev B never waits on the wheel. The Delta BFB1012VH bench blower is a required purchase for the filter rig (the V1 blower cannot reach High-speed pressure); the anemometer is optional. Rev B electronics run tethered from the Rev A electronics box until the in-head board arrives. The 12.5 in seat is tested with a cast or printed rim ring (donor rims cover 10-12 in).

9.8 Mechanical details to carry as tracked open items (resolve in CAD and with suppliers, do not hide): glass gaskets 1.5-2 mm thick to take glass waviness; a hub-to-glass slip-torque requirement of 3 N m or more with a locking tab on the nut; wheel-to-bellmouth running gap 1 mm or more allowing for grommet sag; basket finish order bead-blast, weld, electropolish, passivate; seals in liquid silicone rubber, not TPE; trim band held on the rim by a rolled edge over a moulded bead, no adhesive; light-guide material and its flammability class; whether the cartridge frame must be flame-retardant or metal; 3.0 mm glass is the baseline (3.2 mm with the trim band would exceed the mass limit).

## 10. Airflow fix after the final-geometry CFD (binding; supersedes 8 and 9 where they differ)

> **Read section 12 with this section.** Section 12.1 (exterior: seam aimed 30 degrees up, make-up air about 37 C) and section 12.2 (interior: perforated cone moved inboard to r 50 to 41, flange r 50 to 74, dish Ø82) replace parts of 10.2 to 10.5. Anyone told to read section 10 must read section 12 too. As-built dimensions and areas: /home/user/panhalo/cad/out_v4/checks.txt and /home/user/panhalo/cad/PARAMS_v4.md.

### 10.1 What the final-geometry CFD found (analysis/cfd/final/final_results.md)

Two defects with the same cause: a suction opening sits right beside the jet that is meant to carry air away from it.

- **Inside:** the perforated band started 0.7 mm below the air-wash slot exit. All of the fresh air turned straight into the band (100 % short-circuit at Low, Medium and High). The dome was not swept: air change about 28 s instead of 1.25 s, dew point about 90 C (qualitative), food would steam. A 10 mm cap lip and a lowered band did not cure it.
- **Outside:** the fresh-air gap at the puck foot sat 5.5 mm below the exhaust reveal. About 91 % of the exhaust was drawn back in (first reported as 73 %; the independent review corrected the sink boundary condition).
- Containment was never lost (dome -6 to -25 Pa, inflow at every opening).
- The provisional geometry did not short-circuit because its band was 19 mm inboard of the flange edge, 30 mm or more below it, and the jet was faster (about 3 m/s).

### 10.2 Interior fix (baseline for the CFD fix study and for CAD)

1. **One seat plane for all pans.** All four seats at z = -73 (the 10 in fin is extended about 7 mm). The lid then sits the same height on every pan, about 133 mm above the pan rim. The lid itself is not taller.
2. **Stepped basket.** Upper drum Ø148 with a solid wall down to z -36. Solid flange (outer tray) r 64 to 74 at z -35/-36. Lower step: steep perforated cone from (r 64, z -36) to (r 60, z -43), lined with the 2 x 40-mesh sleeve, about 31 cm2 gross. Solid dish floor r < 60, top at z -42, underside z -43. The dish and flange catch every drip from the pleat pack. Food headroom 30 mm under the dish and 37 mm under the flange, on all pans.
3. **Cartridge.** Frame Ø146, pleat field Ø138, pack still z -21 to -31, media about 0.108 m2. No annular down-gap: the frame's lower outer edge seals on a ledge in the basket. Dirty plenum is 4 mm under the outer ring and 11 mm over the dish. Fumes enter through the lower step, from below and inboard of the flange.
4. **Air-wash nozzle.** The cartridge cap ends in a lip at r 76. Exit gap 2.0 mm (CFD may choose 2 to 3 mm), set by 12 small ribs on the cap that touch the glass, so glass tolerance does not change it. Upstream of the lip the slot stays 4 mm or more. Jet about 4 m/s at Medium. Cost: about 9 Pa more fan pressure at Medium (dome suction about 20 Pa instead of 11); accepted.
5. Narrow sections reported by CAD (clean-plenum entry 11.4 cm2) to be opened to 15 cm2 or more with a flared chimney mouth.

### 10.3 Exterior fix

1. **The puck becomes one drum**, Ø123, from z 0 to +27. Elevation reads as three bands: head, neck, drum.
2. **Fresh-air inlet** = the shadow gap between the drum's bottom edge and the glass (about 5 mm, about 19 cm2), drawing inward along the glass. Path area 17 cm2 or more to the hub annulus.
3. **Clean-air outlet** = one 4 mm seam around the drum at z about +19 to +23, aimed 10 to 20 degrees upward, with a sharp 1.5 mm lower lip so the jet leaves cleanly. Cap band above the seam z +23 to +27 with an R4 edge.
4. Target: 10 % or less of the exhaust drawn back into the inlet.

### 10.4 Pre-authorised fallbacks for the CFD study, in this order

1. Move the perforated step inboard (r 50, then r 40) and widen the flange to match.
2. Nozzle gap 1.5 mm.
3. Cap lip 8 mm longer.
4. A ring of 12 to 16 holes Ø10 to 12 through the glass at r 118 carrying 30 to 50 % of the make-up air; as a last resort all of it (the V1 principle).

### 10.5 Success criteria (Medium 4 L/s, 230 C pan, seated rim, 0.3 g/s water)

- Short-circuit 20 % or less of the make-up air; half or more of it passes r 120 or goes below the dish before it enters the basket.
- Effective dome flushing 2 L/s or more; dome dew point 65 C or lower; no condensation on the glass (margin 5 K or more).
- Containment 100 %; dome suction 5 Pa or more at Low.
- Same result when started from a still hot dome and from the short-circuit solution (no hysteresis).
- Exhaust and make-up temperatures reported with the recirculated share included.

### 10.6 Render review (lead) for the CAD rebuild

- Halo ring reads as chrome; it must read as softly lit white opal.
- Dark angular reflections in the glass; use soft studio lighting.
- Hero on the 12 in pan so the rim does not overhang; remove the food from the hero (keep it in the clearance view).
- Rim: steel trim reads as one slim band; silicone below it should look thinner.
- Mass: target 1,100 g, hard limit 1,120 g after 10.2 item 1.

### 10.7 Prototype consequence

Rev A must include a smoke test of the dome sweep (visible fog fed at the pan floor, timed clearance) before the basket and cap tools are frozen, and the PC dome is drilled with the fallback hole ring (10.4 item 4), taped shut, so the alternative can be tested the same day.

## 11. Rulings after the D3 document audit (binding)

1. **Height rule restated.** With one seat plane (10.2) the lid stands about 133 mm above the rim of every pan, a ratio of 0.40 to the lid diameter. Accepted: the lid itself is unchanged and three of the four pan sizes already sat at this height. Section 8.5's 0.38 figure applied to the 10 in pan only and is withdrawn. No part of the centre module may grow in height to pay for anything else.
2. **Firmware behaviours confirmed (spec Issue 29).** One step-up at 85 C exhaust and no rate trigger. Battery derating outranks the sensor-fault High. An exhaust sensor lost while above 120 C counts as fire.
3. **Exhaust seam** is 4 mm as in 10.3 unless the exterior CFD study chooses otherwise; the older 5 mm figure is withdrawn.
4. **Cost authority.** BOM_and_cost.md at D3 is canonical (ex-works $49.26 / $37.90 / $33.58 at 1k / 5k / 10k; landed at 25 % tariff $69.60 / $52.08 / $45.97; tooling about $94k; prototypes $4,623) until the section-10 parts are re-costed in D4.
5. **Medium set-point.** Decided after the fix study and the 1-D model update report the new pressure and exhaust temperature. If 45 dBA and the exhaust limit cannot both be met, the exhaust limit wins and the noise estimate is stated as it is.
6. **D4 pass.** After the CFD fix study and CAD V4 land, all documents move to D4 in one pass (sizes, budgets, masses, costs, RFQ texts). Until then the section-10 notices in each document stand.

## 12. Rulings after the airflow fix study (binding; supersedes 10 and 11 where they differ)

### 12.1 Exterior: clean-air outlet and fresh-air inlet (analysis/cfd/fix/exterior_results.md, exterior_geometry.json)

What the study found (axisymmetric, steady, still air; estimates, not measurements):
- The air outside the lid can settle into two patterns. Escaped: the warm jet from the seam rises away and the inlet gap takes room air. Captured: the jet curls down beside the drum and the inlet swallows it (about 82 % of the exhaust returns). Which one a lid runs in depends on how it started.
- With the seam aimed 10 to 20 degrees up (10.3) the drum is on a knife edge: 10 degrees runs captured, 15 degrees stays captured once it is captured and starts captured at switch-on, 20 degrees lets go when hot but falls back for a while at switch-on.
- Aimed 30 degrees up, the captured pattern did not survive in any case run (Low, Medium, High; 30, 45 and 70 C exhaust; all started from the captured pattern): 0.0 % of the exhaust returned. 25 degrees fell back once at switch-on. Steeper than 30 degrees was not run.
- The make-up air is still warm, but not from the exhaust: about 37 C at Medium (41 C at Low, 32.5 C at High) with a 25 C room. The pan's outer wall (180 C) heats a layer of air that wraps round the rim, climbs the glass and is drawn into the inlet gap.
- The rising ring jet closes over the drum and keeps a pocket of slow warm air round the neck and grip head: about 47 C at Medium, 40 C at High, 54 C at Low (with an assumed 75 C exhaust at Low). About half of that air is filtered exhaust. A hand on the head feels warm air, not hot; a forearm crossing the jet 25 to 60 mm out from the drum meets up to about 61 C at about 2 m/s.

Rulings:
1. **Seam aim: 30 degrees above horizontal, tolerance -3 / +3.** Passage at least 6 mm long, constant width; net open area normal to the flow 13.0 to 14.0 cm2 after struts (the opening on the drum face is 4.0 to 4.8 mm tall, CAD's 4.5 mm at z +18.5 to +23 is the baseline); sharp lower lip (1.5 mm wall, outer edge radius 0.2 mm or less, no chamfer or round on the drum face below the seam); struts recessed, matte black, as few and as thin as moulding allows. This replaces "10 to 20 degrees" in 10.3 and the 4 mm figure in 11.3.
2. **Fresh-air inlet:** the open shadow gap at the drum foot, as drawn. No proud lip, skirt or shield. Inside the drum the hub step and the turn into the hub annulus are rounded (3 mm or more) and the path keeps 17 cm2 or more up to the annulus.
3. **Design basis for every temperature in the documents:** the lid breathes air at the make-up temperature of the exterior study (about 37 C at Medium in a 25 C room), not room air. The coupled final CFD and the 1-D model use it.
4. **Gas hobs are not validated.** The same mechanism will carry flame gases up the dome to the inlet, more strongly; this was not modelled. Until the Rev A gas test has been run, every document and any listing says: simulated for induction, ceramic and electric hobs only. The gas test logs make-up air temperature in the inlet gap, exhaust temperature and head temperature on a medium flame with the 12 in pan and with the 10 in pan.
5. **Battery in the grip head: accepted, with these changes** (revised the same day after the electronics review: with the first wording the test limit, the step-up threshold and the predicted temperatures all sat within 2 K of each other, and a step from Medium to High would not have cooled the cell because the power stage heated the head).
   - The limits of 9.5 stay (30Q-class cell rated 75 C on discharge; firmware stop at 65 C; charging only at 5 to 43 C; live-cell tests abort at 55 C).
   - **Heat-making electronics leave the head.** The fan boost converter and its load switch move to the deck board in the drum, next to the motor driver, where the exhaust air cools them. The head keeps the cell and its protection, the charger, the controller, the halo LEDs and the button. The flex through the neck carries the battery rail (up to 2.6 A) instead of the 5 V fan rail. Limits for the heat released inside the head: 0.3 W at Medium (filter due included), 0.6 W at High.
   - **Firmware rule (version 0.4): cell-temperature step-up.** Above a provisional 52 C the fan runs one speed higher (Low to Medium, Medium to High); it returns below 48 C. The voltage caps (battery derating) still outrank it and the 65 C stop is unchanged. With the power stage in the drum the head settles at an estimated 48 to 49 C at Medium, about 55 C at Low and 42 to 43 C at High in still air, so the rule acts on long Low sessions and is a real reserve at Medium. The threshold is set from the Rev A and Rev B head-temperature logs.
   - **Prototype rule S1, restated.** Dummy cell in the head with a 0.3 W heater resistor standing in for the head electronics, still air: under 48 C after a 20-minute cook at Medium, and under 55 C after 60 minutes at any speed with the step-up applied (by hand in Rev A: go up one speed when the dummy reads 52 C). Only then does a live cell go in.
   - **Charger heat.** The charge current folds back from 1.0 A to 0.5 A while the cell is above 38 C, so the charger's own heat in the head does not push the cell back out of the charge window.
   - **Optional Rev A experiment, only if S1 fails or is marginal:** tape three sectors of the seam shut (25 to 30 degrees each, evenly spaced) and repeat. Gaps in the ring jet should let room air into the warm pocket; the axisymmetric model cannot show this.
   - **Rulings on the electronics review's open points (electronics.md rev 3, Issues 31, 32, 34, 35):**
     (a) Issue 34, accepted as proposed: the fan supply switch sits at the head end of the battery rail, on the interlock net, with soft start. With it off, the flex and the deck board carry no supply at all; this is the true "off" of 9.6. The boost stays on the deck board.
     (b) Issue 31: the 0.6 W head limit applies to High with a filter that is not yet due. The worst case (High at the 8 W limit with the filter due, about 0.7 W, mostly the cell's own resistance) is accepted: it is a temporary state that the amber ring asks the user to end, and the 65 C stop bounds it.
     (c) Issue 35 is a tracked open item for the production electronics design: every deck-board part must work at 125 C board temperature (a hot-lid wake can start the fan while the deck is still at 100 to 110 C). No such boost converter or micropower Hall switch is confirmed yet.
     (d) Issue 32, charge time: 3.5 h applies from a cool lid in a 25 C room. After cooking or in a warm kitchen the fold-back may stretch a full charge to about 6 h; accepted (the lid charges overnight).
     (e) The prototype's 8-hour charging time limit in firmware 0.4 (added because the prototype can only fold back by switching the charger on and off) is accepted.
     (f) Rule S1 is expected to pass at Low only with the step-up applied, with about 3 K to spare, which is less than the uncertainty of the estimate. The measurement decides; the taped-seam experiment is the first fallback.
6. **Charging after cooking.** A lid put on the charger while the cell is outside 5 to 43 C shows "waiting to charge" (one white segment breathing slowly) and starts charging by itself once inside the window. It does not show red. Prototype exception: with a charger board whose enable pin is not wired the firmware cannot hold charging off, so the red single-segment warning of electronics.md stays for that build only.
7. **Rev A additions (to 10.7):** smoke at the seam with a thermocouple in the inlet gap, at switch-on and hot, and after waving a hand or a card past the drum to try to trip the captured pattern; one 15-degree and one 30-degree seam insert; make-up air, exhaust and head temperatures logged over a 20-minute sear.

### 12.2 Interior: basket step, air-wash nozzle, perforation (analysis/cfd/fix/ cases fix_int_*, interior_results.md; CAD as built in cad/out_v4/checks.txt and cad/PARAMS_v4.md)

What the study found (axisymmetric, steady; Medium 4 L/s, 230 C pan, 25 C make-up air in these comparison runs; estimates, not measurements):
- **The step of 10.2 cured the short-circuit but did not keep the glass clean.** With the perforated cone at r 64 to 60, under 1 % of the fresh air short-circuits (was 100 %), the dome is flushed at about 2 L/s and the dome dew point is about 57 C (was about 90 C). But the air-wash jet left the glass at about r 108 and fume reached most of the glass: the fume level at the glass was about 0.9 of the level in the exhaust, glass 67 C mean and 113 C at its hottest.
- **Moving the cone inboard keeps the jet on the glass.** With the top of the cone at r 50 the jet stays attached to r 118 and the fume level at the glass falls to about 0.02 (2 % of the exhaust level); glass 52 C mean, 83 C at its hottest. Flushing and dew point hardly move (1.8 L/s, 57.6 C). The suction opening is further from the glass, so the flow returning to the cone no longer peels the jet off.
- **A narrow inboard cone costs pressure; a wide one does not.** The 4 mm wide cone at r 50 raised the loss across the cone from 15 to 23.6 Pa (room to chimney foot 85 to 96 Pa). Widening it to r 50 to 41 (32.6 cm2 gross) gives 13.0 Pa across the cone and 85.1 Pa from the room to the foot of the chimney (below the carbon plug; 97.9 Pa to the top of the carbon), with the same clean glass (0.021), the same jet (attached to r 118), flushing 1.79 L/s, dew point 57.8 C, condensation margin on the glass 11.2 K, exhaust 59.4 C, short-circuit 0.5 %.
- **Nozzle width.** A 1.5 mm nozzle with the outboard cone raised flushing to 2.17 L/s but left the glass dirty (0.85) and cost 12 Pa. A 3 mm nozzle was worse on every count.
- **No hysteresis found.** Started from a still, hot dome and from the old short-circuit flow, the inboard-cone case ended in the same state (glass 51.8 C, fume at the glass 0.023, flushing 1.82 L/s).

Rulings:
1. **Basket geometry (replaces 10.2 item 2).** Upper drum Ø148, solid wall down to z -36. Solid flange from r 50 to r 74; its underside is at z -36 at r 50 and falls 1 mm outward to z -37 at r 74 (drain slope away from the cone, no lip at the top of the cone). Perforated cone from (r 50, z -36) to (r 41, z -43): 38 degrees from horizontal, 11.4 mm along the slope. Solid dish r < 41 (Ø82), underside z -43. Dirty plenum 4.65 mm high at r 50 rising to 5.65 mm at r 74, and 11.6 mm over the dish.
2. **Perforation.** Standard pattern R1.5 T2.0 (1.5 mm round holes, 2.0 mm pitch, 60-degree staggered), 5 rows, 717 holes, open area 12.67 cm2 (39 % of the cone). Lowest hole edge 1.0 mm or more above the dish floor so a grease film cannot bridge into the holes; highest hole edge 0.9 mm or more below the bend. The 13.0 cm2 target given to CAD is waived: 12.67 cm2 is accepted (about 0.7 Pa more by area ratio, an estimate). The cone keeps its 2 x 40-mesh flame-trap sleeve on the inside (mesh face 28.7 cm2). The CFD treats the cone as a 40 % open band; the 1-D model adds the loss of the real holes and of the mesh.
3. **Sheet.** 0.35 mm 304 stainless (was 0.30), no stiffening bead. About 9 g more.
4. **Air-wash nozzle unchanged:** 2.0 mm at the lip, r 76, set by 12 ribs that touch the glass (net 9.25 cm2, about 4.3 m/s at Medium). The 1.5 mm nozzle is not adopted. It is the first fallback if the Rev A smoke test shows fume on the glass, because it is a change to the cartridge cap only.
5. **Criteria of 10.5 restated.** Dome flushing counts as met at 1.8 L/s or more when the dome dew point is 60 C or lower and the glass keeps a condensation margin of 5 K or more. The 2 L/s figure was a round target, and the flushing number moves by about 5 % with the choice of averaging region; 1.79 L/s counts as met. Added criterion at Medium: fume level at the glass 0.1 or less of the exhaust level, and the air-wash jet attached to r 115 or beyond.
6. **No hole ring through the glass in the production design.** Fallback 10.4 item 4 survives only as the prototype experiment of 10.7 (PC dome drilled, holes taped shut).
7. **Food room.** 30.0 mm under the dish on all four pans; the low zone is now Ø82 instead of Ø120. Under the flange 37.0 mm at r 50 falling to 36.0 mm at r 74 (the drain slope). "37 mm under the flange" in earlier sections becomes "36 to 37 mm".
8. **Mass as built:** complete lid 1,079 g (all-silicone rim variant 1,069 g). Target 1,100 g and limit 1,120 g unchanged.
9. **Tracked open items from CAD** (do not hide): gap between the fan guard and the carbon plug 1.25 mm against 3 mm in the spec; cone open area as in item 2; exhaust seam as built is 4.55 mm tall on the drum face (z +18.45 to +23.0), 3.72 mm wide normal to the flow, 13.48 cm2 net of four struts, which is inside ruling 12.1 item 1.
10. **As-built authority.** Where a document, the CFD or the 1-D model needs a dimension, an area or a mass, the CAD as built governs: cad/out_v4/checks.txt, cad/PARAMS_v4.md, cad/out_v4/mass_table.json. For the 1-D model: perforated cone 12.67 cm2 open in 0.35 mm sheet plus the mesh sleeve, nozzle 9.25 cm2, hub annulus 13.17 cm2, pleat media 0.108 m2, clean-plenum entry 15.0 cm2, honeycomb face 34.2 cm2, impeller eye 13.19 cm2 net of the hub cup, seam 13.48 cm2 net at 30 degrees.
11. **Status (updated 23 Nov, 16:00):** the finer-mesh check and the Low-speed case have finished (both on the narrow inboard cone, which has the same flow pattern). The glass stays washed in both (fume at the glass 0.023 and 0.019, jet attached to r 119). The finer mesh lowers the flushing flow by about 5 %; see 12.3 item 1.

### 12.3 Rulings after the first D4 pass and the finer-mesh check (binding; they answer the questions raised by the spec and cost authors)

1. **Dome humidity criterion restated** (replaces the flushing figures in 10.5 and in 12.2 item 5). What matters is how humid the dome air gets, not the flushing flow as such. With 0.3 g/s of water leaving the food, a dome dew point of 60 C corresponds to an effective flushing of about 1.67 L/s, and 65 C to about 1.25 L/s.
   - Target: dome-mean dew point 60 C or lower at Medium. Hard limit: 65 C at any speed (as in 10.5). Condensation margin on the glass 5 K or more.
   - The flushing flow is reported beside these but is not a pass/fail number. The original 2 L/s figure is not met and is withdrawn; the documents say so plainly.
   - Status: Medium 57.8 C (58.3 C on the finer mesh; flushing 1.79 L/s, about 1.70 L/s on the finer mesh, uncertainty about 0.09 L/s): target met, with little to spare. Low 60.9 C: inside the hard limit and above the target; accepted, because Low is the speed for gentle cooking, which releases less water than the 0.3 g/s assumed.
2. **Fog test pass number (Rev A).** Hot pan at searing temperature, Medium, a puff of fog fed at the pan floor, timed from video: 90 % clear within 8 s passes; more than 9 s fails (the humidity limit would be exceeded on a wet sear); between 8 and 9 s, repeat three times and use the average. The simulation predicts about 6.5 s for the 4.9 L dome. A cold-pan run shows the path of the air curtain but has no pass number, because a cold dome was not simulated.
3. **Seam smoke test (spec test A7): pass numbers confirmed as the spec derived them** (no visible capture; no jump in the inlet-gap temperature; about +3 K would mean 10 % of the exhaust returning, about +25 K the captured pattern). Added backstop: the inlet-gap air is no more than 20 K above room at Medium, steady, on an induction or electric hob.
4. **Gas-hob test (spec test A10): pass numbers confirmed as the spec derived them** (air at the cartridge inlet 120 C or lower; dummy cell inside the S1 limits; fire trip at least 25 K above the highest exhaust temperature measured). In addition the inlet-gap temperature is recorded, and if it exceeds 60 C the result comes to the lead before anything is said about gas.
5. **Pressures: wording.** "Room to fan inlet 85 Pa" was wrong wording. 85.1 Pa is from the room to the foot of the chimney, below the carbon plug. To the top of the carbon it is 97.9 Pa (Medium, 25 C make-up air). The air-wash nozzle costs about 11 Pa of dome suction (10.2 item 4 said about 9). Fan pressure, noise and runtime follow from the 1-D model re-run; requirement R2 (99 Pa at Medium) is restated when it lands, and 11 item 5 still applies.
6. **Trim band:** a flat 304 ring 0.3 x 5 mm at r 157.4 to 162.4, about 12 g, as built after the 10.6 render review. This replaces "about 18 to 20 mm" in 8.4.
7. **Glass thickness:** 3.0 mm stays the baseline. 3.2 mm is accepted if it is the glass maker's stock thickness: about 1,115 g, inside the 1,120 g limit and over the 1,100 g target. This replaces the reason given in 9.8.
8. **Condensate (spec Issue 45): accepted, no drip edge.** With the fan off, clean condensate from the glass and from the air-wash slot can run down and drip into the pan, as with any glass lid. The claim is restated: nothing that has passed through the filter pack or collected in the basket drips into the pan.
9. **Pack feed (CFD-7):** the criterion "face flow uniform to 15 %" is withdrawn. The simulated face flow is 0.71 to 1.42 times the mean, highest at the centre; at a mean of 3.7 cm/s that is still a low face velocity for this media, and a loaded area chokes itself. Watch item: test F3 inspects the loading pattern.
10. **Strut ends.** The end faces of the four seam struts are drawn in the mould-pull direction (vertical), so the cap band needs no lifters. The blade the air meets is unchanged (1.2 mm). The lifter cost stays in the cost model as an allowance until a moulder confirms.
11. **Seam finish.** "Matte black" in 12.1 means dark and not glossy. Baseline: the body colour (graphite) moulded in, with a fine matte texture on the passage walls and the struts. No paint. The spray and masking in the cost model stay as an allowance in case a light body colour is ever chosen.
12. **Basket perforation route.** The quote request asks for both routes: holes cut after forming, and a flat blank perforated before forming. Limits for either route: open area 12.0 cm2 or more after forming; no hole longer than 2.0 mm; no burr on the food side. Chosen on quotes and samples. The costed baseline stays "cut after forming" (the dearer one).
13. **Cost authority (replaces 11 item 4):** BOM_and_cost.md at D4. Ex-works $52.79 / $40.88 / $36.34 at 1k / 5k / 10k; landed at 25 % tariff $74.16 / $55.94 / $49.56; hard tooling about $99k; all one-time costs about $209k; prototypes $5,168. Estimates, not quotes.
14. **Price: a recommendation to the founder, who decides.** At the D4 cost the D8 ladder ($99 retail, $89 launch, $79 early bird) leaves $14.95 / $7.00 / -$0.95 per backer at 5k units and 25 % tariff. The founder has said they would rather raise the price by $10 than cut engineering quality. Recommended ladder: $109 retail, $99 launch, $89 early bird capped at about 300 units ($22.90 / $14.95 / $7.00 per backer; about 8,475 backers to fund delivery). Every document shows both ladders side by side and labels the higher one "recommended, not yet confirmed by the founder". Cartridge prices are unchanged ($9.99, three for $24.99).
15. **No control build of the D3 basket** in the baseline plan. It may be mentioned as an option (about $45).
16. **CAD touch-up (requested, in progress):** stale labels in mass_table.json and parts.json corrected (honeycomb 66 x 22, four struts, LSR seals, 20 mm frit band at the hole, no icons on the top cap); the deck board of electronics.md B6 added as a body with an interference check and reported outside the mass total; strut ends as in item 10. The gaskets stay 1.2 mm in CAD with the open item of 9.8 (1.5 to 2 mm) tracked. The nut's locking tab and the exhaust sensor bead are tracked as not drawn. The complete-lid mass stays 1,079 g by CAD; about 1,090 g is expected as built with the deck board and thicker gaskets.
17. **For the review of the airflow fix:** report the air temperature in the pocket round the neck and grip head at Low, Medium and High with the coupled exhaust temperatures; say which checks (hysteresis, finer mesh, Low) were run on the narrow inboard cone and which on the chosen wide cone; correct the "100 %" in the criteria table of interior_results.md (the detailed table and the metrics say 99.5 %).

### 12.4 Rulings after the 1-D model re-run and the materials review (binding)

Source for part A: analysis/model/results/v2_fix.md (1-D model on the CAD V4 geometry, calibrated to the fix-study CFD, breathing the warm make-up air). Estimates; nothing is measured. The numbers stand subject to the independent review of the airflow fix.

**A. Speeds and the Medium set-point (closes 11 item 5)**

1. **Medium is 4.0 L/s.** One number for the design, the documents and the review page. The prototype firmware starts there. The 3.6 to 4.0 L/s tuning window stays for the prototype, but it is used only on measured data: go lower only if the measured noise at Medium is above 45 dBA and, at the lower flow, the measured exhaust stays at or below 73 C, rule S1 passes with 3 K or more to spare and the fog test still passes. Reason: at 3.6 L/s the estimate gains 1.5 dB (inside a 4 dB uncertainty) but leaves no margin on three limits at once (exhaust 74.7 C against 75 C, dome dew point 59.9 C against 60 C, head temperature).
2. **Estimates at Low / Medium / High** (3 / 4 / 6 L/s, clean cartridge, 230 C pan, make-up air 41 / 37 / 32.5 C): fan static pressure 89 / 125 / 216 Pa; fan speed 3,976 / 4,741 / 6,277 rpm; fan power 1.60 / 2.77 / 6.58 W; noise at 1 m 43.1 / 46.9 / 53.0 dBA (uncertainty about 4 dB); exhaust 80 / 72 / 63 C; dome suction (mean) 14 / 24 / 50 Pa; continuous runtime 4.5 / 2.7 / 1.1 h on an 80 % battery window (3.9 / 2.3 / 1.0 h on the spec's 70 % window); a typical mixed cook 9.1 per charge (8.0 on the 70 % window, 6.4 with an aged cell). These replace the D3 numbers.
3. **The 45 dBA target at Medium is not met on the central estimate** (46.9 dBA, range 42.7 to 51.1). It stays the target, and the documents state the estimate as it is. The airflow fix cost about 12 Pa of fan pressure (the air-wash nozzle). Requirement R2 is restated: fan static pressure at Medium 125 Pa with a clean cartridge and 174 Pa when the filter is due. R6 (48 dBA when the filter is due) is estimated at 48.3 dBA and stated as it is. If the measured noise is too high, the levers are, in this order: filter media with lower resistance, chosen from the Gate 0 rig results (the media takes 42 % of the fan pressure); a shorter carbon plug (22 to 15 mm, about 5 Pa); Medium toward 3.6 L/s under the conditions of item 1.
4. **Low on a searing-hot pan is a part-time speed, by design.** Exhaust at Low is about 80 C (5 K under the 85 C step-up; a 260 C pan gives about 89 C), and the air round the grip head is warmest at Low. The lid moves itself up to Medium when the exhaust passes 85 C or the cell passes 52 C. The documents say this plainly: Low is for gentle cooking.
5. **High with a filter that is due** would need 8.6 W, over the 8 W limit. The firmware's power limit then holds the flow a little below 6 L/s (as designed; the ring shows amber).
6. **Filter media area.** 0.108 m2 is the media inside the Ø138 field before potting. About 0.102 m2 is active after the potting band and the comb (range 0.093 to 0.107). The documents say "about 0.10 m2 active". Cartridge life stays "about 30 cooks, estimate" until test F3.

**B. Basket, cartridge, rim and glass details (from the materials review)**

7. **Mesh sleeve.** It stays fixed in the basket (a loose flame trap could be left out, and the interlock cannot tell). Both edges get a continuous seam weld, not tacks. The lower seam is a solid band, so that no open mesh lies within 1.0 mm of the dish floor: oil climbs open mesh by capillary action (about 30 mm, estimate) and would otherwise bypass the 1 mm margin of the holes. New test in the cleaning series: 5 cm3 of cooking oil in the dish, lid level, 30 minutes hot, then no oil on the outside of the cone; and the cone's pressure drop and the basket's weight before and after dishwasher cycles.
8. **Hole edges.** Cut or pierced from the food side inward. The food side (the outside of the cone) is smooth and free of burr. A raised edge of up to 0.15 mm on the inside is accepted; it helps to keep an oil film from weeping through a hole. This settles the "burr side" wording in the CAD supplier notes and in the spec.
9. **Drip claim and tilt.** The dish holds about 6 cm3 with the lid level and about 0.8 cm3 at 2 degrees of tilt. The claim of 12.3 item 8 is narrowed: while the lid sits on the pan, nothing that has passed through the filter pack or collected in the basket drips into the pan. When the lid is lifted and tilted, whatever is in the dish can run out through the smoke holes, as condensate runs off any lid; the user instructions say to lift it level or tip it away from the food. Rev A weighs what collects in the dish per cook. If it is more than about 1 cm3, the dish gets concentric beads or a retaining mesh before the tool is cut.
10. **What sets the cartridge against the glass.** The 12 ribs on the nozzle lip are the only hard stop; they set the 2.0 mm nozzle. The posts at r 58 get 0.4 mm of clearance. The ledge seal gives the preload and must take 1.5 mm of travel for glass waviness. The bayonet ramp brings the ribs onto the glass only in the last 5 degrees of the turn, and the rib tips are rounded. A 500-fitting test on glass is added; if the glass-filled ribs mark the glass, the tips get a softer insert.
11. **Ledge joint.** The contact between the cartridge frame and the basket ledge gets an ID in the spec's seal schedule (G10, as the spec now numbers it). It is a flame-quenching joint, not a gas-tight one: a gap under 0.5 mm over a land of 2 mm or more. A small leak there does not hurt filtration, because that air still passes through the pack.
12. **Rim material.** The rim is platinum-cured silicone and may be compression moulded. "Liquid silicone rubber" in 9.8 applies to the small seals. The rim request asks for both processes.
13. **Trim band, if the founder keeps it:** inlaid in a groove of the rim with both steel edges covered by silicone lips, so that no steel edge is exposed; insert-moulded or snapped in. This replaces "rolled edge over a moulded bead" in 9.8. The all-silicone rim remains the alternative (10 g lighter).
14. **Glass thickness (corrects 12.3 item 7).** 3.2 mm glass is not pre-approved. As built, with the fan electronics, thicker gaskets and the trim detail, the lid is about 1,090 g with 3.0 mm glass and about 1,126 to 1,133 g with 3.2 mm, over the 1,120 g limit. Ask for 3.0 mm; a quote that offers only 3.2 mm comes back to the lead.
15. **Seam lip.** The 0.2 mm edge radius stays the drawing value. Rev B compares machined (not printed) inserts with 0.2 mm and 0.5 mm edges; if 0.5 mm still keeps the exhaust out of the inlet, the drawing relaxes to 0.5 mm (less chipping, easier moulding). The test lab is asked about its sharp-edge check at the design review.
16. **Packaging.** The D3 box (34 x 34 x 14.5 cm) is too small for a 332 x 135 mm lid with protection. The box is re-sized (about 355 x 355 x 160 mm) and freight and storage are re-costed in the final cost reconcile.

### 12.5 Rulings on the questions from the second D4 pass (binding)

**A. Requirements and criteria**

1. **Runtime requirement R16 restated.** Continuous Medium is estimated at 2.7 h on an 80 % battery window and 2.3 h on the spec's 70 % window, against the old 3 h. R16 becomes: 2.3 h or more of continuous Medium on the 70 % window, and 8 or more typical cooks per charge. One 3.0 Ah cell stays (cells with more capacity are rated to 60 C on discharge, below this design's 65 C stop).
2. **Low dew point confirmed.** The coupled run gives a dome dew point of 62.1 C at Low in its final, extended form (63.0 C before the run was extended; the comparison run gave 60.9 C). It is inside the 65 C hard limit of 12.3 item 1 with about 3 K to spare; accepted, with 12.4 item 4 (Low is for gentle cooking). The documents quote the final value from analysis/cfd/fix/fix_final.md.
3. **Fog test (spec test A2), completing 12.3 item 2.** The pass number scales with the volume under the dome: 1.65 s per litre or less passes (8 s for the 4.9 L of the 12 in pan under the glass dome); more than 1.85 s per litre fails. In between, repeat three times; an average at or under 1.65 s per litre passes, over 1.85 fails, and anything between goes to the lead with the videos. The test is judged on the 12 in pan; the times on the other pans are recorded. On the polycarbonate prototype dome, measure its volume with water first and use the per-litre numbers.
4. **Seam smoke test (A7): a "jump"** is a rise of 3 K or more in the inlet-gap temperature that lasts 2 minutes or more. Confirmed as the plan reads it.
5. **Rule S1: "marginal"** is a pass with less than 3 K to spare. A marginal S1 triggers the taped-seam experiment (spec test S5).
6. **Rev B repeats A7, A9 and S1** at the production drum height, because the Rev A drum is about 14 mm taller to take the prototype blower. Spec 9.4 says so.
7. **Spec test E1** tests each speed at the lowest cell voltage at which firmware 0.4 allows it (High just above 3.50 V, lower speeds just above their caps), not "High at 3.0 V".
8. **Charging test E2 (warm start)** runs once as a controlled exception to the prototype rule "never charge on a warm lid": power puck off the lid, in the charging bag, attended, and only after S1 has passed. Confirmed.
9. **Cartridge life** stays "about 30 cooks (range 19 to 37), estimate". It is carried from the D3 loading model; the active media area is within a few per cent of D3's. No pending marker; test F3 decides. The "hard cook" energy figure may be scaled from D3 by the model's fan-power ratio and labelled as an estimate.
10. **Seam struts and tone (spec Issue 46).** Four struts can excite a low-order tone with either wheel. Accepted as a watch item: the struts are thin and far from the wheel, uneven spacing is allowed, the fan maker is asked to check it, and test A5 listens for it.

**B. Prototype parts and lists**

11. **Spare cap with a 1.5 mm nozzle:** the lip crest is 0.5 mm higher and the ribs 0.5 mm shorter, so the cap stays where it is and only the nozzle closes (as CAD's nozzle_gap = 1.5).
12. **Donor pleat panels** must have 10 mm pleats (9.5 to 10.5); a 12 mm pack does not fit.
13. **Prototype mesh** for the flame-trap sleeve should match the production 40-mesh as closely as the shopping list allows; the difference is stated where the cone's pressure is measured.
14. **Polycarbonate dome.** Measure it first. If its inside height at r 100 differs from the glass design by more than 5 mm, the air tests on it are indicative only and a vacuum-formed dome on a printed R 172 form is ordered; that dome goes into the lists as an optional item.
15. **Items the tests need** are added to the shopping lists: a 532 nm line laser with goggles for the smoke light-sheet, a small sampling pump for A6, a guard box for wheel spins, safety glasses, gloves and masks.
16. **Basket hold and seals.** CAD is asked to confirm and draw what holds the basket and cartridge up and turns them (ears, ramps, detent) and the seals round the frame (G5 bead, G10 ledge); the spec's 7.3 and 7.4 follow CAD.

### 12.6 Fan electronics layout and the heat path into the grip head (binding; replaces "deck board" in 12.1 item 5 and wherever else it appears)

What was found (CAD study docs/_d4_pending/hub_space_from_cad.md; electronics.md revision 4, B6 and B7; estimates):
- A board on the outer deck cannot be wired: the wheel's back plate runs 0.3 to 1.2 mm under the drum's top skin and the outlet seam goes all the way round, so neither the flex from the head nor the motor leads can reach it.
- The head model of electronics revision 3 left out the heat that comes up from the drum top (about 62 to 70 C at Medium) through the neck and by radiation onto the underside of the head: 0.6 to 0.9 W at Medium, more than the head's own electronics release. With it, the cell settles at about 52.5 C at Medium and 58 C at Low in still air as CAD stood, not 48 to 49 C and 55 C.

Rulings:
1. **Fan board.** The boost converter and the motor driver sit on a Ø33 board at the foot of the neck, on an aluminium plate Ø40 x 1.5 mm moulded flush into the centre of the drum's top skin. The plate carries the board's heat down into the fan chamber, across the 1.1 to 1.2 mm gap over the spinning wheel. The flex from the head board drops straight down the neck (12 mm wide, about 30 mm long, soldered at both ends; the board set passes through the neck bore). The motor leads come up through a hollow stator stem (fallback: a slot in the motor boss). The name "fan board" replaces "deck board" everywhere.
2. **Reflective shield in the neck.** An aluminised polyimide film on a ring at the top of the neck, between the fan board and the head, with a slot for the flex and a notch for the USB-C tail. Radiation is the main heat path in the still air of the neck; the film cuts it. (An insulating foam disc would conduct more than the air it replaces.)
3. **Bright underside of the head.** The ring under the head (r 25 to 37) gets a low-emissivity bright metallic finish. Accepted for styling: it is seen only from below and reads as a thin bright line.
4. **Expected cell temperature with items 1 to 3, still air, fixed speed, no step-up (20 min / 60 min / steady):** Low 44.9 / 54.4 / 55.5 C; Medium 41.9 / 49.8 / 50.7 C; High 41.4 / 48.8 / 49.6 C. The 65 C stop and the 75 C cell rating are unchanged, so these are inside the limits; the cell runs warm on long cooks over a very hot pan, and that is the largest thermal risk left in the design.
5. **Cell step-up capped at Medium.** Above 52 C the lid goes from Low to Medium and no further (it returns below 48 C). A step from Medium to High does not reliably cool the cell. The exhaust step-up (85 C) may still go to High, and the 65 C stop is the backstop. Firmware 0.4 is changed accordingly, with harness checks.
6. **Rule S1 is run in the production heat configuration:** the 0.3 W head heater, a second heater standing in for the fan board at the neck foot (0.3 / 0.5 / 1.35 W at Low / Medium / High), the shield and the bright underside fitted. Limits unchanged: under 48 C after 20 minutes at Medium (expected about 43 C); under 55 C after 60 minutes at any speed with the step-up (expected peak 52.6 C at Low, 54.4 C pessimistic). By 12.5 item 5 that is marginal, so **the taped-seam experiment (S5) is run in Rev A in any case**, not only after a failure.
7. **Cartridge-presence switch.** A Hall switch in a pocket in the deck's inner flange, 3.5 mm from the magnet. Three magnets in the chimney rim, because the cartridge locks in three positions. A thin tail of five signal traces (three for the switch, two for the exhaust sensor; no power crosses the seam, see item 8) runs in a groove in the deck, up through one hollow "service strut" (2.5 mm thick; the other three stay 1.2 mm; net seam area 13.4 cm2) and in a groove in the underside of the top skin to the fan board.
8. **Exhaust sensor and fire thermostat (revised again at 18:00 after the CAD install).** The exhaust sensor bead sits on the roof of the seam passage, on the top-skin side. The hardware fire cut-out stays in the design, but not on the inlet guard: CAD shows that a standard bimetal thermostat does not fit there in the production drum without blocking part of the fan inlet, and that its power loop does not fit through the service strut. **Baseline:** a standard strip-type bimetal thermostat on the fan board at the foot of the neck, in thermal contact with the aluminium plate, in series with the fan supply right where that supply is made. It senses the plate, which follows the gas in the fan chamber within about one to two minutes. Trip value about 150 C, set from measurement (the plate is expected at up to about 97 C in use, 108 C at the power limit and 100 to 120 C in a hot soak). The firmware's own fire stop on the exhaust sensor stays the fast cut; the thermostat is the independent backup. **Fallback** if tests or the test lab want the backup to sense the gas directly: a thermostat on the collector floor after the wheel, with its loop through a second hollow strut (net seam area 13.38 cm2). The prototypes keep a thermostat on the guard in the taller Rev A drum and try the plate position in Rev B; tests A10 and S3 time both. The tail through the service strut stays at five signal traces. **Confirmed by the electronics check (18:15):** trip 150 C plus or minus 5, auto-reset with a differential of 30 K or more (the firmware's stall detection latches the fault); estimated time to open with the fan running 1.2 to 2 min at 350 C exhaust, 1.7 to 2.8 min at 250 C, 3 to 5.5 min at 180 C. New requirement for test S3: the hardware cut opens within 3 minutes of a sustained 250 C exhaust. It is a slow backup and it senses the same mixed gas as the exhaust sensor; the firmware's fire stop remains the only fast cut (fan stopped within 3 s of a flare). The documents say this plainly.
9. **Mass (final CAD figure, 18:35).** Complete lid 1,094.7 g by CAD (all-silicone rim variant 1,084.8 g): glass 542.4, rim 119.2, hub 63.2, basket with sleeve 75.9, cartridge 84.4, power puck 125.0, grip head 84.6. This includes the plate, the fan board, the shield, the thermostat, the wider ledge and the mesh band, and it corrects an error: every basket mass reported before was 7 to 8 g too low because of a fault in the rim profile. With thicker gaskets and the trim detail the lid as built is estimated at 1,100 to 1,108 g. **The 1,100 g target is therefore not met by a few grams on the as-built estimate; the 1,120 g limit holds.** No mass may be added. Mass to take out in the tooling phase, in this order: core out the silicone rim (it is 119 g; an estimated 15 g or more), the all-silicone rim variant (10 g), a 1.0 mm plate instead of 1.5 mm (under 2 g).
10. **Tracked open items:** 125 C part grades for the fan board and the Hall switch (the boost converter's grade is unconfirmed); the Hall switch's field margin with three small magnets; a hollow stator stem from the motor maker; the 25 K/W path from the boost converter to the plate, to be checked on the first board.
11. **Production option recorded, not adopted** (electronics.md B9): a motor with an integrated driver wound for the cell voltage, so that there is no boost converter and no fan board. The fan maker's quote request asks for it.
12. **For the review of the airflow fix and for Rev B.** The exterior simulation ran the drum and head as adiabatic walls with no radiation. If time allows, the review runs one exterior case with the drum top, neck and head at realistic wall temperatures (or conducting) and reports the air temperature under and beside the head and the heat flux into it. Rev B logs the drum-top temperature and the air temperature under the head rim in every thermal test.
13. **How the basket and cartridge are held (from CAD's statement; replaces the open point of 12.5 item 16).** The cartridge is the carrier: three ears on its chimney run in three L-slots in the hub well (turn 20 degrees). The basket hangs on the cartridge. As drawn it is held only by the silicone bead G5 between the cap skirt and the basket wall, which is not enough. Concept to draw and then detail: the basket's rolled rim curls inward and snaps over the G5 bead (soft snap, pulled apart by hand over the sink), and three notches in the rim engage three ribs on the cap skirt so that turning the basket turns the cartridge in both directions. Still to be detailed, as tracked open items: the ramp that brings the 12 ribs onto the glass in the last 5 degrees of the turn, the end-of-turn detent, and the spring travel of 1.5 mm that keeps the ribs on the glass (12.4 item 10). These are detail design for the tooling phase; they do not change the air path, the heights or the masses reported.

### 12.7 Final cost numbers after the reconcile and its independent check (binding; replaces the numbers in 12.3 items 13 and 14)

Source: docs/BOM_and_cost.md at D4 final and docs/_d4_pending/cost_canonical.json. Estimates, not quotes.

1. **Cost.** Ex-works $54.31 / $42.14 / $37.50 at 1k / 5k / 10k units. Landed in a US warehouse at 25 % tariff $77.07 / $57.93 / $51.30 (at 10 % tariff $67.35 / $50.05 / $44.12). Delivered to the backer at 25 % tariff $97.40 / $77.50 / $70.59. Hard tooling $99,800. All one-time costs $210,506 ($41,821 before a campaign, $168,685 after). Prototypes $5,613.98 (Gate 0 $707.39, Rev A $1,454.17, Rev B $3,452.42; optional items $747 not included).
2. **What is left per backer** at 5k units and 25 % tariff: -$4.03 at $79, $3.92 at $89, $11.87 at $99, $19.82 at $109.
3. **Backers needed to fund delivery:** about 15,825 on the D8 ladder ($99 / $89 / $79) and about 9,400 on the recommended ladder ($109 retail, $99 launch, $89 capped early bird), which is about three times what the nearest comparable campaign reached. A later shop price needs about $111 on the founder's own site and about $117 on Amazon at 10k units after the cost-down, so $109 retail is itself tight.
4. **Reading.** The price step of $10 is needed and is not enough on its own. A pilot run first, outside money, or the cost levers (a motor with a built-in driver, about $2 ex-works; perforating the basket blank flat, about $1.50; the all-silicone rim, about $0.90) remain part of any plan. The price is the founder's decision; every document shows both ladders and labels the higher one "recommended, not yet confirmed by the founder".
5. **Small differences between authors, settled:** magnets 2 x 1 x 2 mm (as CAD); the bright ring under the head r 25 to 35 mm (as CAD); the strip thermostat's drawn envelope 20 x 7.3 x 3.8 mm is a maximum, the part specified is 15 to 20 x 5 to 7.3 x 2.5 to 3.8 mm; struts are three of 1.2 mm and one service strut of 2.5 mm.
