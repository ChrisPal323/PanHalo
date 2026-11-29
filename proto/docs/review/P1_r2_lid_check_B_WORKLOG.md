# P1 r2 lid check B - work log

- 2026-11-28 start. Review dir was empty; starting fresh.
- Read: PROTO_BRIEF (all), P1_r2_lid_group.md (all), RFQ, author worklog; ran P1_r2_lid_checks.py (exit 0, FAILS none); rendered 4 SVGs (scratchpad PNGs).
- Findings so far (to verify/expand):
  F1 BLOCKER: L-slot horizontal leg z -10.6..-9.0 = 1.6 high, ear pin dia 2.0 (axis -9.6, spans -10.6..-8.6) -> pin cannot enter. Entry leg also tops at -9.0. (script has no axial check)
  F2 magnet pocket dia 3.25 at r 32.75 in boss reaching only r 31.0 -> inner wall 0.125 mm (<0.8 min).
  F3 pins dia2 x3 in 1.5 wall, 1.1 proud => 0.4 into bore; nothing sets protrusion with pliers; slot bottom clearance only 0.25. Step-8 gauge check muddled.
  F4 silent faults: nozzle ring off / upside down / pads missing / frame+pack missing / basket mesh missing / band G6 forgotten.
  F5 cartridge unlock direction = nut loosening direction (stuck bayonet unscrews nut). Drum unlock direction must tighten hub (interface).
  F6 RFQ option-B rule (5 mm at r100, 3 deg slope) far looser than design tolerances (+-2 height, G2 wedge).
  F7 S2 3.2 shim + thick/large glass -> tube squeeze and ring-to-glass gap: compute.
  F8 quarter-turn vs torque: angle rule unrealistic; give torque/feel rule; retighten after first heat cycles.
  F9 RTV108 film 3 g over 353 cm2 (0.08 mm) acetoxy under 2 mm sheet: cure >24 h; S1 recess zero clearance to knife-cut ring.
  F10 M3x10 screw tip vs 8.0 full thread: zero margin; countersink 6.4 < dk 6.72.
  F11 cook-side: no washing / removal instructions; dishwasher; lid on its back rests on head/button; hot basket.
  F12 doc says "seven decisions in section 11" but they are in 12.2 (minor).
- Read upper lid: arch_r2 (sections 0-2 only exist), arch worklog, P1_r2_checks.py (interface P dict, load path 15 N FoS>=4, mass 243 g), arch_drum.svg.
  Interface findings: guard tube in P1_r2_figs.py is r 37.1-38.6 to z 4.3 -> G3 sponge lands on the annulus, not on the well rim r 35.45-36.6 (V4 G3 r 36.0-37.4 overlapped 0.5);
  Hall kept at r 33.25 z 12.2 (lid asked 32.75 / 11.7); guard holes dia 4 (a loose 3.18 magnet passes); intake probe: lid says BP-04 bead clipped, brief 10.7 says M-E03 bead; upper lid 243 g not 210.
- Read V2_lead_decisions: 12.5 item 7 mesh sleeve FIXED in basket + solid lower band (no open mesh within 1 mm of dish floor) -> P1 [DN 2.3] removable sleeve laid to the dish floor = MISSED ruling. 12.4 item 9 lift level.
- Read gas_exterior (sec 3, 6), R4 (1.4, 2, 6), R1 (2.1), R2 silicone/RTV rows, R5 sealant, DN 2, hall_board DESIGN (TMAG5231C1 omnipolar, BOP 2-4 mT).
- NEXT: write scratch check script (slot/pin, pocket wall, S2 shim gland, Hall vs angle, nut torque, RFQ option B, touch temps, mass), then the report.
- More findings (to verify in calcs): nut spanner M-X06 is a flat 140x140 plate + 130 mm handle used on the posts INSIDE the dome -> collides with the glass (glass inner surface z -11.9 at r 70); G7 band 441 mm cannot be cut from a 305 mm sheet; RFQ option-B rule (5 mm at r100, 3 deg) ~ +-9 mm at the hole; screws M3x10 tip vs 8.0 full thread; 12 mm pack shrinks clean plenum entry to about 10.9 cm2; arrival check rejects 2.8-2.9 mm "3 mm" glass; tools missing (stand, polarisers, gauge pins, snips, IPA, A2 mat, weight).
- Writing calcs script: proto/docs/review/P1_r2_lid_check_B_calcs.py
- Calcs script runs (exit 0). Key results: B1 slot 1.6 vs pin 2.0 (blocker); B2 pocket inner wall 0.125; B3 nut spanner collides (plate >dia 140 at post height hits glass); B4 screw margin -0.39..+0.45;
  B6 S2 3.2 rule -> squeeze 57 %, ring gap 0.28, tube contact below corner; S2 kept 1.6 + S1 3.0 route keeps 44 % / 1.14 / 0.69; B7 2.8 mm glass OK;
  B8 Hall window +-6-8 deg inside the 13.4 deg retention -> OK; B9 quarter turn = 17 kN (impossible), hand torques give 2-19 MPa (glass safe), loosening torque 1.6-7.9 N m vs stuck-cartridge 3-10 N m;
  B10 option-B rule = +-7 mm at the hole, 3 deg -> G2 wedge 1.2 (metal on glass); B11 whole lid 1,424/1,458/1,596/1,630 g; B12 12 mm pack -> 10.9 cm2; B17 G7 441 > 305 sheet.
- Extra findings: frame band G7 in a 0.2 deep groove -> 0.1 mm GAP, no squeeze (author's script ignores the groove); keys reach r 73.55 < basket bore 73.65 -> engage only through the bead zone (0.3 x 0.8);
  top ring 1.5 mm saving -> sag 0.26 > own 0.15 limit; lead decision 12.5 item 7 (mesh fixed, solid lower band) missed.
- NEXT: write the report P1_r2_lid_check_B.md in pieces.
- 05:11 report part 1 (plain words + section 1 build steps) written
- 05:12 report sections 2 (cook) and 3 (failure table) written
- 05:12 report section 4 (food and people) written
- 05:13 report section 5 (brief rulings, pan fit, look) written
- 05:15 report sections 6 (interface) and 7 (papers, gate, arrival) written
- 05:16 shim-rule comparison added to calcs (B6); report numbers updated (food min 27.9 safe rule)
- 05:17 report section 8 (findings F1-F25) written
- 05:17 corrected upside-down ring effect (ribs on flange -> ~1 mm slit)
- 05:18 report sections 9-12 written; NEXT: proofread, then structured output
- 05:19 DONE: report proofread (rows fixed), calcs re-run exit 0. Structured output next.
