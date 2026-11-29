# Page stage 2a: text that describes geometry (CAD V4 final)

Page: `page/panhalo_v2_design_review.html`. Date: 23 November 2026.

Rule for this pass: numbers and claims were not edited. Each line below quotes the page text that describes geometry which changed with CAD V4 (source: `docs/_d4_pending/D4_BRIEF.md` sections 1 and 3, `cad/README.md` V4 section, `cad/PARAMS_v4.md`) and proposes wording for the later numbers pass. "Where" gives the section and the HTML element or DATA key.

## A. Already corrected in this pass (captions of replaced pictures, asset-status notes; no numbers touched)

| Where | Was | Now |
|---|---|---|
| s5, Fig 5.3 caption | "The render is CAD v3 on the 10 in pan; in V4 every pan size has the room in the table above." | "The render is the V4 lid on the 10 in pan; every pan size has the same room (table above)." |
| s6, Fig 6.1 caption | "From the top: button and light ring, the battery cell, grip head, fan puck, centre fitting and clamp, glass and rim, the orange cartridge, the basket." | "From the top: button, top cap and light ring; the battery cell and its circuit board; grip head and neck; the puck's cap, motor, fan wheel and drum; the centre fitting, gaskets and clamp nut; glass and rim; the orange cartridge with its pleats; the steel basket with its perforated cone." (order checked against the V4 explode vectors and `v4_exploded.png`) |
| s6, Fig 6.3 caption | "From below: the stepped rim and the basket under the glass" | "From below: the stepped rim, and under the glass the basket's solid drip dish ringed by the perforated cone where the smoky air goes in" |
| s6, Fig 6.3 alt text | "...the stepped rim and the perforated stainless basket under the glass." | "...the stepped rim, and under the glass the steel basket's drip dish ringed by its perforated cone." |
| DATA.meta.cad_note (not displayed) | "...Its renders are drafts, so the images are still CAD v3 until the final V4 renders exist..." | "CAD v4 final (...) passes its checks; its renders, 3D model, section outlines and measured numbers are used here (assets_manifest.json: cad_version v4)." |
| s13, DATA.notes[0], last clause | "Spec update to D4 and the final V4 renders: pending (only cad/renders/v4_draft_*.png exist)." | "Spec update to D4: pending. The final V4 renders exist and are the images on this page." (the rest of the note, with its numbers, is unchanged; see C) |
| s13, DATA.notes[1] | "The page mixes CAD versions on purpose until the final V4 renders exist: images are CAD v3; ..." | "The images, the 3D model, the side outline, the cut-through of the fix and the measured weights, heights and food room are CAD v4 final. The cut-through of the failed arrangement stays on CAD v3 on purpose... The moving paths of the fix are interim (the interior study of the chosen basket) until the coupled final simulation writes its pathlines." |
| s13, FILES `assets_manifest.json` | "Switch CAD v3 to v4 here (one line)" | "Where each asset comes from; set to CAD v4 final (the failed-airflow cutaway is pinned to v3)" |
| s13, FILES `renders/` | "v3_*.png (final), v4_draft_*.png (drafts; final v4_*.png pending)" | "v4_*.png (final, used on this page), v3_*.png (the record), v4_draft_*.png (drafts)" |
| s3, cut-through stamp, `#fixSourceLine`, key, labels | design-intent wording, "nozzle lip", "basket takes air from below" | New as-built V4 labels and a colour key; stamp says "Simulated (CFD), interim: interior study of the chosen basket"; source line explains the interim pathlines and the dashed legs. |

## B. Geometry wording to change (proposed; for the numbers/claims pass)

1. **s3, `#flowNoteFix`, first sentence.** Page: "The basket wall is now solid all the way down and the smoky air goes in only from underneath, through a perforated step below a solid ledge."
   Propose: "The basket's drum and its flange are now solid; the smoky air goes in only through a perforated cone near the centre, between the flange and the solid drip dish, behind a flame-trap mesh."
2. **s3, `#flowNoteFix`, second sentence.** Page: "The fresh-air slot ends in a [fix_nozzle_gap] lip held off the glass by small ribs, so the jet ... hugs the glass out to the rim."
   Propose: "The cartridge cap ends in a lip; small ribs on the lip touch the glass and set a [fix_nozzle_gap] nozzle, so the fresh air leaves as a thin jet that runs down the inside of the glass (the air curtain)." (D4: twelve ribs, lip at r 76.)
3. **s3, `#flowNoteFix`, third sentence.** Page: "Outside, the clean-air seam moves up and points [fix_outlet_angle = 10–20°] upward, away from the fresh-air gap."
   V4 as built: one seam round the drum, aimed **30 degrees** up, with a sharp lower lip. The wording is fine; the number is stale (see C1).
4. **s3, Q1.** Page: "The air runs down a ring channel inside the centre fitting and is blown out sideways along the inside of the glass."
   Propose: "The air runs down a ring channel inside the centre fitting, along the slot over the cartridge cap, and leaves through the nozzle at the cap's lip, along the inside of the glass." Also "From the room, through the gap at the foot of the puck" could name it: "through the shadow gap between the bottom edge of the puck's drum and the glass".
5. **s3, Q2.** Page: "The fix moves the seam up to [fix_outlet_z] above the glass and tilts it upward". Propose: "...and tilts it 30 degrees upward, with a sharp lower lip" (number pass: see C2).
6. **s2, callout 3 (Fan puck).** Page: "Fresh air goes in through the gap at its foot; clean air comes out of the thin seam round its side." Propose adding "..., aimed upward, away from the gap below." Optional.
7. **s2, callout 4 (Filter basket and drip dish).** Page: "A stainless basket under the glass holds the orange filter cartridge. Grease drips land in its dish." Propose adding: "Smoky air enters only through the perforated cone round the dish." Optional.
8. **s5, food room paragraph and the pan table.** Page: "... under the centre dish and [37 mm] under the ledge around it"; table header "Room under the ledge"; s12 proof item "37 mm under the ledge on every pan".
   In V4 the outer solid part is the **flange** (r 50 to 74, falling 1 mm outward); "ledge" in the CAD is now the welded ring inside the drum that the cartridge frame seals on. Propose "flange" in all three places (the V4 clearance render already says "37 mm under the basket flange").
9. **s6, parts table, basket row (`DATA.series.parts`).** Sub-line: "stainless cup with a two-layer flame-trap mesh". Propose: "stainless drum with a solid flange, a perforated cone and a solid drip dish; a two-layer flame-trap mesh lines the cone". "repl: ... if the mesh tears or the cup dents" could read "the basket dents".
10. **s7, pressure-budget chart labels (`DATA.series.budget`).** "Slot under the glass (air-wash)" and "Basket side holes and turn" describe the section-9 geometry. The caption already marks the budget as section-9 and the update as pending. When the 1-D budget is redone, use "Slot and 2 mm nozzle (air-wash)" and "Perforated cone and mesh".
11. **s11, risk 1 (`DATA.series.risks`).** "Pre-agreed fallbacks, in order: move the basket entry inboard, a 1.5 mm nozzle, a longer cap lip, and last a ring of 12 to 16 holes through the glass at r 118 mm."
    V4 has already moved the entry inboard (cone r 50 to 41). D4: no hole ring through the glass in the production design; it survives only as a taped-shut prototype experiment. Propose rewording the fallbacks as "the entry is already inboard (V4); remaining fallbacks: a 1.5 mm nozzle, a longer cap lip; the taped-shut hole ring is a prototype experiment only, not part of the production design."
12. **s11, week 4 plan (`DATA.schedule`).** "Basket entry chosen from the fix CFD and the smoke test". V4 already carries the chosen cone (step50w, assumed winner); propose "Basket entry confirmed (V4 cone r 50 to 41) from the fix CFD and the smoke test".
13. **s3, limits list, third item.** "The flawed run used the section-8 basket with the older round filter; the dome-side flow applies to the later geometry." Still true for the failed run; add for the fix: "The moving paths of the fix come from the interior study (25 C make-up air, puck not modelled) until the coupled final run is in."
14. **s8, electronics map paragraph** (not geometry, but placement changed per D4 3): "Everything sits in the grip head except the motor, its driver, the fire thermostat and two sensors, which sit in the puck". D4: the fan's boost converter and motor driver sit on a deck board in the drum; the head keeps cell, protection, charger, controller, halo LEDs and button. FYI for the electronics pass.

## C. Numbers on the page that the V4 geometry contradicts (not edited; for the numbers pass)

1. `fix_outlet_angle` = 10 to 20 degrees (lead 10.3). CAD V4 and D4: **30 degrees**.
2. `fix_outlet_z` = 19 to 23 mm. CAD V4 seam face z 18.45 to 23.0 (4.55 mm tall).
3. Masses: the page has `mass_total` 1,106.7 g, `mass_all_silicone` 1,061.6 g, `mass_trim_saving` 45.1 g, `mass_dishwasher` 817.9 g, `mass_power_puck` 205.1 g, risk "Weight: 1,107 g ... 13 g under the 1,120 g hard limit", proof "Weight 1,107 g", DATA.notes "CAD v4 weighs 1,106.7 g". Final cad/out_v4/mass_table.json totals: complete lid **1,079.3 g**, all-silicone **1,069.4 g** (so the trim saving is about 9.9 g, not 45.1 g: the V4 trim is 5 mm wide), dishwasher load **790.5 g**, power puck **204.5 g**, dome assembly 724.8 g. The rim decision text in s12 ("is [mass_trim_saving] lighter") will change meaning with the new number.
4. `ratio_s10` 0.401 and DATA.notes "every pan sits at 0.401"; notes[0] "4 mm reveal at z +15 to +19 and the 10 in seat 7 mm higher" (describes D3 documents; check wording after D4).
5. `outlet_sep_v4` 18.2 mm: re-read from the final cad/out_v4/checks.txt (seam face now z 18.4 to 23.0, 4.55 mm tall; passage 30.00 deg).
6. `fix` table (s3): all rows pending; interim interior results exist (D4 3: under 1 % short-circuit, dome flushing 1.8 L/s, dew point about 58 C, Low suction at least 6.9 Pa on the glass and rim, 0.0 % exhaust returning outside).
7. `puck_dia`, `head_dia` cite "CAD v3"; re-cite CAD v4 (values unchanged: 123, 74).
8. Firmware in FILES: "Prototype firmware v0.3"; D4: version 0.4.

## D. Checked and still correct for V4 (no change needed)

Hero alt and Fig 2.1 caption; callouts 1, 2, 5, 6; Fig 2.2 caption (V4 module with the basket, beside V1); Fig 5.1 caption; Fig 5.2 caption ("the same height on each"); Fig 5.4 caption; Fig 6.2 caption; Fig 8.2 caption (two of three segments lit, as in v4_top.png); s12 rim pair captions; s4 viewer caption ("the pan and roast are there for scale": the V4 viewer pack has the pan and food).
