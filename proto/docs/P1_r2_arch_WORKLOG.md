# Work log: P1 architecture revision 2 (kept current; the machine can restart)

Job: write `P1_architecture_r2.md`, `P1_r2_checks.py`, `fig/arch_*.svg` (made by `P1_r2_figs.py`).
If you are resuming: read this log, then the files named above if they exist, and continue from the last line.

## Inputs read so far (28 Nov)
- PROTO_BRIEF (all; 10.7 wins), P1_architecture.md (all), R6 (sections 0-11)
- R6_motor_calc.py (run), R3_motor_sizing.py, P1_airpath_check.py, R7 (all), R8 (all + csv), R3 (1, 3, 5, 6, 7), R5 (0, 1, 5.4, 6-8)
- PARAMS_v4.md (all), out_v4/checks.txt (all), panhalo_v4.py (derive, deck_profile, hooks, guard, hub_geom, plate, fanboard, hub_cuts, wheel, shell, liners, struts, neck, head, flow-area checks)
- NOT present at 02:40: P1_r2_lid_group.md, P1_glass_dome_RFQ.md, gas_interior.md, P1_gas_thermal.md, P1_gas_design.md -> work to CAD V4 interface; list as open; re-check before finishing.

## Key V4 geometry facts (for the checks script)
- seam: reveal_z 18.45-23.0, 30 deg, len 6.5, floor r 55.87; normal width hp = (4.55 - 2*(0.1+0.03))*cos30 = 3.715; net = (2*pi*58.5 - sum(strut w))*hp = 13.43 cm2 with 1.2/1.2/1.2/2.5
- deck: bellmouth throat r 26, lip R5 centre (31,16), tip z 16, wall 1.0; deck underside 9.5 (r 37-38.5) / 10.2 (r 38.5-60); top 11.5 (12.0 inside r 38); skirt inner r 60, chamfer (61.0,0.3)-(60,2.3); guard r 36.95 z 9.5-10.0
- wheel: tip r 40, LE r 27, 11 blades 25/40 deg, back plate z 23.5-24.3, shroud lip r 29.1 z 13.8, shroud top at tip 15.0, hub cup r 16 nose z 14.5
- plate z 25.5-27.0 r 20; skin 1.5; crown 0.5; edge R4; neck r 25 wall 1.5; head z 37-60 r 37
- Also read: V2_lead_decisions 12.1-12.6, electronics.md B6+B7, e1_rev3_calcs.py (all), proto/cad/p1 (STATUS, DESIGN_NOTES 1, INTERFACES all),
  head_board/DESIGN.md (all), power_board/DESIGN.md (3, 4, 7, 10), hall_board/DESIGN.md, both STATUS.md, gas_exterior.md (plain words, 3, 5, 6),
  R1 (1, 2.1, 4, 6), R2 csv, R4 tolerances (dome height +-1.5 to 2 mm, K09 LOW), firmware 0.4 (thresholds, commands), TOOLING 8.

## Design thinking so far (to be turned into numbers by P1_r2_checks.py)
- Thermal crux found: fan board on the hat sits 0.5-5 mm under the head floor, right under the cell. Bore conduction must be computed
  honestly (air gap per part height), not the V4 11.5 mm column. Levers: neck dia 50 (small bore), foil on floor underside, aerogel pad,
  WAGO terminals as low as possible / gap over them.
- Hat: flange must be much larger than V4's dia 40 plate to keep the board <= 95 C (annulus outside the motor pocket is what cools it).
  Hat flange = centre of the drum top skin (replaces nylon skin there), neck screws into tapped bosses of the hat (threads in aluminium).
- Neck + head lower shell = one printed part; screws from inside the head (in the D-spaces beside the pack) down into the hat.
- Seam: keep flow width 3.715 normal (V4 between liner faces); struts carry the drum-top-to-lower-drum screws.

## DECISIONS LOCKED (28 Nov, after the design study; numbers go into P1_r2_checks.py P dict)
- r2 duty (induction clean): Low 4,291 / Medium 5,111 / High 6,747 rpm (R6: 4,276/5,092/6,720). Script part 1 written and runs.
- Neck: dia 56 (bore r 26, wall 2.0), 10 high, ONE PART with the drum top (M-T01), with a collar r 28->33.5 x 3 at its top (z 34-37)
  carrying 4 captive nuts at (+-16, +-25); head floor screwed on from inside the head (M3x8 cap + washer + 3.0 spacer). Why 56: fan
  board needs dia 50 (3 WAGO + sockets), wires need 4 mm kidney slots beside the 40.5 pack inside the bore, thermostat fits the annulus.
- Hat M-T02: 6061, flange dia 51.8 x 1.5 flush in the skin (z 25.5-27.0), inserted from below, bears UP on a nylon ledge ring in the
  neck bore (z 27.0-28.5, r 23-26), 3 shoulder posts + M3x5 button screws + washers; RTV bead seals. Boss dia 30 to z 30.5, pocket dia 27.6.
  Hat machined AFTER the motors are measured (no shim for first choice; bought M2 shim washers for trim / second source).
- Drum: lower drum M-F01 + drum top M-T01 joined by 4 screw columns at r 51.5 (inboard of the seam entry r 55.87, 11.5 from wheel tip),
  M3x16 from below into captive nuts; NO struts in the seam (entry 13.04 cm2 is the minimum, as V4); column faces set the seam width.
  One extra hollow, side-open service column for the drum harness. Plug cannot pass a strut in the seam with area >= 13.0 (show numbers).
- Sensors: M-E03 on the deck (Hall + intake bead down through the deck + connector), M-E04 on the skin at r 45 (exhaust NTC through a
  slot into the collector ceiling, 2 sockets: in from M-E03, out 6-wire to the fan board), cable crosses r 28..46 in a taped groove on
  TOP of the skin (floor 1.0, groove 1.0 deep, ridge 0.5), enters the neck through a foot notch. Spares: M-E04 boards on 2-pin sockets.
- Head: dia 80, z 37.0-55.0 (18.0): floor 1.5, pad 0.5, pack 10.0, swell 1.5, board 1.0, parts 1.5, gap 0.5, cap 1.5.
  Top ring + button cap printed nylon (aluminium: no thermal use now, hot to touch on gas, cuts BLE); button cap dia 52 snaps in and hides
  4 M3 screws (from above, into captive nuts in the 4 board posts) that clamp top ring + board; light ring = 3 frosted PC arcs (machined).
- Thermal bridge rule: NO metal screw may run from the hat up to the head floor (4 x M3 A2 = 0.027 W/K = 1 W into the head).
- Load path FoS (PA12 at 130 C, yield about 10 MPa est.): skin plate 4.5 with R3 neck fillet; cap band ring on 4 columns 7.7; hooks 4.7 (weakest).

## Progress
- P1_r2_checks.py COMPLETE and passing (51 checks): air path+duty, power tree, hat/bore/head heat, stack, drum areas, motor stack,
  fan-board fit, load path, I2C, mass, counts. Key results: height 128.4 nominal / 132.1 worst; fan board needs neck dia 56;
  Medium 5,111 rpm 3.31 W at 9 V 1.07 A battery; High capped by 2.0 A: 5.6 L/s at 3.7 V; head heat 0.17/0.32/0.89 W;
  cell pocket steady (baseline B: recess + 1.0 aerogel over the bore + spreader plate): Low 57.7, Medium 53.8 (51.7-56.5), High 54.2;
  brief's literal stack (A) 61.9 at Medium; gas: 55 C in 15/10/7 min at 80/100/130 C air; upper lid 243 g, lid about 1,384 g (est.).
- NEXT: fig script (P1_r2_figs.py -> fig/arch_*.svg), then P1_architecture_r2.md (sections 1-9), then final re-check of lid/gas files.
- 04:40 lid definition appeared (P1_r2_lid_group.md, numbers json): lid adds up to 4.1 mm (any glass) -> head cut to 17.6 (cap rests on the
  switch, no separate clearance layer; swell 1.4): nominal 127.6, worst 133.0. Lower lid 1,180 g (3.0) / 1,352 (4.0): lid 1,423 / 1,595 g.
  Magnets r 32.75 top z 8.15 at 270/30/150; Hall r 33.25 z 12.2; nozzle 9.13; shadow gap 19.51 (no frit). Script updated, 52 checks pass.
- NEXT: P1_r2_figs.py (6 SVGs: arch_stack, arch_drum, arch_neck, arch_head_x, arch_head_y, arch_boards), then the document.
- 05:10 figures written (P1_r2_figs.py -> fig/arch_stack, arch_drum, arch_neck, arch_head_x, arch_head_y, arch_boards .svg), checked by eye.
  Head board: posts at (+-24, +-24) as wall pilasters; underside: 2 x WAGO 2-pole (entries to the centre), USB centre, MINI-1, PH, 6-pin.
  Checks: 55 pass. NEXT: write P1_architecture_r2.md in chunks (1-2, 3, 4, 5, 6, 7-9).
- 05:25 document: header, plain words, section 1 written
- 05:35 document: section 2 (part list) written
- 06:40 design consolidated: Hall at r 32.75 z 11.7; M-E03 parts on top (J1 5-pin, J2 intake 2-pin, deck NTC); M-E04 22x8 with 2x10 neck (exhaust under skin, intake under deck); service channel U 10x6 at 285.8 deg; columns 40/125/225/310; fan-board layout data FB_TOP/FB_BOT in the script; top ring = one frosted PC ring (M-G04 retired); posts (24.5, 24.5); LEDs left/front/right; new fig arch_harness.svg; 77 checks pass. Document: sections 1-2 written and patched; NEXT sections 3-9.
- 07:20 document: section 3.1-3.3 written
- 07:55 document: section 3.4 written; inlet sleeve M-F02, seat ribs, hook z, 4-screw top ring in script (83 checks) and figures
- 08:10 document: sections 3.5-3.8 written
- 08:30 document: section 4 written
- 08:55 document: section 5.1-5.4 written
- 09:10 document: sections 5.5-5.8 written
- 09:25 document: sections 5.9-5.11 written
- 09:50 document: section 6 written
- section 7 written
- section 8 written
- section 9 written; document complete in first draft. NEXT: verification pass (numbers vs script), figures re-run, final check for lid/gas changes
- verification: document cross-check added to the script (29 numbers), 89 checks pass; figures regenerated
- FINAL: P1_architecture_r2.md complete (sections 1-9, 146 kB); P1_r2_checks.py 89 of 89 checks pass incl. document cross-check; P1_r2_figs.py writes 7 SVGs (arch_stack, arch_drum, arch_neck, arch_head_x, arch_head_y, arch_boards, arch_harness). gas_interior.md arrived at the end: exhaust 150 C used for the gas pocket table and the 150 C duty rows. P1_gas_thermal.md (draft) referenced in D-24, 5.9 sensitivity, U-17. Nothing left to do but hand over.
