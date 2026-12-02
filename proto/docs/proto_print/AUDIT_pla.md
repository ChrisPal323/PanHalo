# Audit: PLA and function (A-pla)

2 December 2026, independent audit of the whole printed lid with one lens: does it hold in PLA, and does the printed lid
still do what the smoke test is for. I designed none of it. Scratch scripts and their logs: `proto/cad/p1/fdm/out/audit_pla/`
(`press.py` press fits, `air.py` air sections, `sections.py` button / drum wall / release / hat posts, `pinhole.py`).
Numbers are measured on the assembled solids in `fdm/out/brep/` unless marked (est.) or named as a package row. When this
audit started (20:28) the lead's release was running and `build_proto/` held only five STL files; the solids and the package
STL files in `fdm/out/stl/` were used.

**Verdict:** the printed lid will hold and does the smoke test's job if it is used cold and assembled gently; no BLOCKER,
three MAJOR (screw tightening rule, heat notes for motor and charger), seven MINOR.

## Findings

| id | severity | part / package | what | evidence | proposed correction |
|---|---|---|---|---|---|
| A-pla-1 | MAJOR | M-D05 top ring (rim), M-T02 hat (top), M-X10 practice block (tools) | "Until the head sits, then one eighth of a turn" on self-cut M3 threads in PLA can strip the thread or crack a boss across its layers. | One eighth of a turn = 0.0625 mm of stretch (pitch 0.5). Joint stiffness in series (est.): top ring boss 25.5 mm2 over 5 (16.8 kN/mm) with PLA under the head and the screw: about 10 kN/mm -> about 600 N; strip F = tau pi d L 0.75 = 550 to 730 N (tau 15..20 MPa between layers, d 3.0, L 5.18); boss tension across layers at 600 N: 24 MPa. Hat posts (section 27.5 mm2 measured: wall 1.90 round a dia 2.68 hole, `sections.log`): about 20 kN/mm -> about 1,200 N against a strip load of 370 to 500 N (L 3.5). Rows RIM-P20/21 computed the thread at an assumed 0.10 N m (167 N), not at the turn the text asks for. | Rulings 7 / 22 and hat note: "turn in until the head sits and the screw stops turning easily, then stop; the next day, if one has gone slack, until it sits again". Keep the practice block's two rim bosses (ruling 44) to learn "sits". |
| A-pla-2 | MAJOR | M-T01, M-T02, M-FW02 (top); BUILD_PROTO | The note "ten minutes at the highest speed at most" protects nothing: the motor and hat reach their steady temperature within a few minutes (est.). What softens the PLA is warm air into the lid or a stalled / rubbing wheel. | Motor loss about 1.5 W, fan board 1.2 W at High (`P1_gas_thermal.md`, table "Motor and fan board", IND-H); motor 8 to 15 K over its air (R6 0.10-0.20 W/K), hat and fan board about 20 K over the air: in 22 C room air 40 to 45 C (est.), PLA softens at 55 to 60 C. Time constant of the motor about 30 s, hat and drum top a few minutes (est.). The same table shows 60 C gas at the fan on an induction hob. | Notes and BUILD_PROTO: "Room-temperature air only: the printed lid never goes on a warm pan or over a hob; fake smoke at room temperature. Stop the fan at once if the wheel rubs or does not spin up. If the drum top over the motor is too warm to keep a finger on, stop and let it cool." Keep "ten minutes" only as a rest rule if wanted. |
| A-pla-3 | MAJOR | head (M-G02 cap, M-G05 plate, M-G06 tray, M-G03b keeper); BUILD_PROTO | Charging at the wall-charger rate heats a closed PLA head. | Charger BQ24075 loses 1.25 W (1.78 W at a flat cell) at 0.89 A from 5 V, for up to about 2 h, fan off (`proto/pcb/head_board/DESIGN.md` D); the r4 aluminium spreader plate is PLA here. Closed head about 0.015 m2 outside: air in the head 20 to 25 K over the room, PLA next to the board 45 to 50 C, more over the chip (est.). | For the test: charge from a computer USB port (USB500: 0.41 A into the cell, about 0.5 W) or with the cap off; the firmware keeps ILIM_HI low while the printed head is used. One line in BUILD_PROTO. |
| A-pla-4 | MINOR | M-FW01 lower drum (drum) | At a 100 N lift on one lug the drum's wall above the foot is loaded across its layers about as hard as the hub's post (ruling 56); the drum row D-ST6 used 30 N only. | Wall above each foot measured 2.5 thick (r 59.0 to 61.5, z 5.3 to 10.3, at 89.5 / 205 / 330 deg, `sections.log`), foot 16.9 long (D-ST6), lever from the lug's middle (r 56.5) to the wall's middle 3.75: 100 x 3.75 / (16.9 x 2.5^2 / 6) + 100 / 42.3 = 23.7 MPa across the layers; 8 MPa at about 34 N (hub LUG-03: 31 N). | No change: the drum is not weaker than the hub. The lead extends ruling 56's text ("lift by the head gently") to the drum, and D-ST6 states the 100 N case. |
| A-pla-5 | MINOR | M-G09 bolt and spring tongue on M-G01 (head) | The tongue pushes the bolt out with only 0.13 N at rest (r4 0.3 N): a burr or a little first-layer squash in the pocket can keep the bolt from springing fully into the cap's slot, and the head is then not locked. | F = 3 E I d / L^3, I = 12.5 x 0.9^3 / 12 = 0.76 mm4, d 0.2 (measured preload 0.28 deep overlap, 9.03 mm3), L 22.4: 0.13 N (HD-L02 the same). | Preload 0.35: 0.23 N at rest, strain 0.12 % held, 0.80 % pushed at +0.15 (ruling 25's limit). Assembly line 6 stays. |
| A-pla-6 | MINOR | M-F04 plunger plugs (drum) | The plugs' ribs bear on a hole that the plunger has already threaded: BUILD.md 59 puts the plungers in from above, ball first, so the M4 thread is cut through z 13.37-14.30 where the ribs sit (dia 3.9 ribs on crests left at dia 3.6, grooves to 4.0). The hold is about half the drawn one (est.). | Rib overlap 9 pieces, 0.097 mm3 each, z 13.37 to 14.30 (`press.log`); BUILD.md line 235. | Accept with a line "if a plug is loose, it may be left out for the test (it only covers the plunger's slot)", or ribs to dia 4.2. |
| A-pla-7 | MINOR | M-G03 button (head) | The button is a PLA disc 0.6 thick (3 layers) of dia 23.8; pressed hard near its edge it is stressed to the design limit. | Measured: disc z 54.0 to 54.6, nub dia 3 to z 53.6, rim 0.41 at r 11.5 (`sections.log`). 10 N at r 8 with the near rim on the keeper's lip and the nub on the switch: moment 0.33 x 10 x 8 = 26 N mm on a chord 17.6 x 0.6: Z 1.06 mm3: about 25 MPa in the layers (est.; limit 20). | Text: "press the button in its middle". If the head package touches the button again: disc 0.8 (4 layers) by moving its underside down 0.2 (the rim then 0.1 over the lip: check HD-F17). |
| A-pla-8 | MINOR | M-FW02 wheel (top) | The two M2 heads clamp PLA cones that run warm (about 35 to 40 C next to the motor, est.); PLA creeps fastest there, and a wheel that works loose at 8000 rpm hits the drum. | Assembly line 9 checks the screws "the next day" only. | Add: "after the first run of ten minutes, check the two wheel screws (head sits; if slack, until it sits)". |
| A-pla-9 | MINOR | whole-lid report (lead) | `fdm/out/integrate_report.txt` (18:50) is older than the wheel of ruling 69 and the grid's ribs of ruling 61: it still declares "the cup's six crush ribs 0.10" into the motor (3.716 mm3) and has no grid / frame pair. | Report lines C and B; `integrate.py` DECLARED now lists the grid and DECLARED_BOUGHT is empty. | Re-run integrate.py on the released solids before BUILD_PROTO is closed. |
| A-pla-10 | MINOR | BUILD_PROTO (lead) | The test runs with no filter: the lid's resistance is much lower than the real unit's, so the fan moves more air and the capture looks better than the real unit will do. | No pack, carbon or cloth in M-C10 (HANDOVER_cart); the filter is the largest pressure drop of the r4 path (est.). | Line in "What is different" (section 5 below). |

Counts: BLOCKER 0, MAJOR 3, MINOR 7.

## Verified and found right (my numbers; formulas in the working notes below)

- Every press fit (10 pairs, `press.log`): the rib crushes in all of them (the walls behind are solid or end-on); pushes
  10 to 75 N nominal (est.), up to 90 N at 0.15 tight for the pilot sleeve; every body gap stays open at 0.15 tight. No press
  loads the motor's bearing, a board or the pack: the hat goes in before the motor, the shroud onto the wheel before the
  wheel goes on the motor, the keeper and plug into the cap with no board in it.
- Lug in its layers 11.3 MPa, foot in its layers 10.4 MPa at 100 N; stop at 5 N m: drum block 10 MPa, hub post end 3.8 MPa
  across the layers; key posts 6.3 MPa at 5 N m on two posts (8 MPa at 6.3 N m), and the feel "flange no longer turns by
  hand" stops near 2-3 N m; thread shear at a firm hand's 150 N about 0.2 MPa.
- Basket arms 0.56 % (0.84 % at Kt 1.5) pushed, 0.10 % held, 7 to 10 N to push on; in use the fan's suction pushes the
  basket up onto the cap. Latch tongue 0.07 / 0.63 / 0.74 % (ruling 25). Head cap keys and lips at twice HD-L05/06's load:
  0.5 and 4.8 MPa.
- Fan wheel at 8000 rpm: hoop 1.39 MPa; blade fixed-pinned about 1.6 MPa across layers; the shroud carries its own spin.
- Release pinhole: dia 2.0 through the cap's 0.8 wall at 180 deg, z 44.15 to 46.15; the bolt's tip is at r 39.0 behind it
  (0.2 inside the wall) over z 40.4 to 49.9: a pin dia 1.0 to 1.3 reaches the bolt after 1.0 and pushes it in (`pinhole.log`).
- Button: nub 0.20 over the switch at rest and the rim 0.21 over the keeper's lip (HD-F08 / F17, the head's rows); measured
  here only the disc's thickness (A-pla-7).
- Fan board posts in the hat: hole dia 2.68, walls 1.90 each side at z 29 (three posts, `sections.log`).
- Air (section below): every section measured is within 3 % of r4 or wider, except the ring beside the sleeve (-5.2 %,
  within ruling 41's 10 %).

## Air paths: smallest sections, printed (measured) against r4 (INTERFACES.md / HANDOVER_joint.md numbers)

| Section | Printed, measured | r4 | Change |
|---|---|---|---|
| Inlet under the skirt, r 61.5 (2 pi r h) | gap 5.57 (dome to drum foot, 12 angles) -> 2152 mm2 | glass top z -5.11 to foot z 0.30: 5.41 -> 2090 mm2 | +3 % |
| Under the deck, r 42 / r 43 (2 pi r h, 36 angles) | 2250 / 1783 mm2 (least height 8.51 / 6.60) | 2231 / 1740 mm2 (J15a 22.31, 17.40) | +0.9 / +2.5 % |
| Ring beside the sleeve, z 2.0 (plan) | r 37.40 to 42.03: 1155 mm2 | pi (42.0^2 - 37.1^2) = 1218 mm2 (12.18) | -5.2 % (ruling 41 accepts 10 %; the lead estimated 8 %) |
| Hub annulus, z -3.0 (plan) | r 36.60 to 41.85: 1291 mm2 between the ribs, about 1260 with the six 1.0 ribs | 12.84 cm2 | -1.9 % |
| Exhaust seam, vertical gap at r 58 / 60 / 61 | 4.51 (18 angles) | 3.92 normal on the 30 deg roof = 4.53 vertical | as r4 |
| Chimney bore inside r 34.0 (plan) | 3369 mm2 at z -8 to 3; 2705 at the grid (z 4.0); 3539 above | bore dia 67.5 and grid as r4 (r4 builder) | not compared on an r4 solid |
| Not re-measured by me | guard 98.8 % (D-AIR1), basket slots 12.88 cm2 (AIR-02), wheel exit 0.988 (T-W04), nozzle 1.816 (AIR-01; may print 5-14 % wider, cart open point 5) | | |

Order of the fresh-air path: inlet 21.5 cm2, under the deck 17.8, ring beside the sleeve 11.6 (the smallest), hub annulus
12.6, hub windows (not measured). No printed change narrows any path by more than 5 % except the ring beside the sleeve,
which is ruled. With no filter in the cartridge the flow is higher than in the real unit (A-pla-10).

## Function of the head

- Button reaches the switch: nub 0.20 over the plunger, pressed travel to the switch's bottom 0.45 (est.), rim lands on the
  keeper's lip; tilt in the hole 0.30 a side. Clicks: yes if the switch's travel is 0.25 or more (head open point 5, not
  confirmed).
- Light: the tray and the three window segments must be white or natural PLA (ruling 18). White PLA 1.6 thick passes
  only part of the light and spreads it (est.): the band will look dimmer and more even than the real frosted windows.
- USB: the plug comes out by its tab with about 7 to 15 N on the first pull (est., four ribs about 0.2 mm2 each); the cable
  goes into the r4 opening 13.2 x 7.3 (not measured here).
- Shorts: the only metal near the head board is the r4 set (M2 inserts and screws, M3 screws below the floor); the r4
  aluminium spreader plate is now PLA, so the printed head has less metal near the board than r4. Distances to bare pads
  not measured.

## For BUILD_PROTO.md, "What is different from the real unit" (plain lines)

1. There is no filter in the test cartridge: the air meets much less resistance, so the fan moves more air than the real lid
   will, and the smoke capture looks better than it will be. Smell removal is not tested at all.
2. The printed lid is for cold tests only: PLA softens at about 55 C. Never put it on a warm pan or a hob; use smoke at room
   temperature. How the real lid handles heat is not tested.
3. Charge the battery from a computer's USB port or with the head's cap off: a wall charger heats the closed plastic head.
4. The air sections are the real ones within 3 %, except the fresh-air ring beside the sleeve (5 % narrower) and the nozzle
   gap round the rim (it may print 5 to 14 % wider).
5. The printed fan wheel is not balanced like the real one: it hums and shakes more; its sound is not the real unit's sound.
6. The twist-lock lugs are plastic loaded across the print layers: test how the twist feels, not how strong it is. Lift the
   lid by the head gently.
7. Screws that cut their own thread in plastic and small crush ribs replace the real tapped holes and glued joints: how tight
   things feel is not how the real unit feels.
8. The lit band shows through white plastic: dimmer and more spread than the real windows. The button is a hard disc, not the
   sealed soft button, and nothing is sealed: no water test.

## Not checked

- No print was made: every force, strain and temperature above is a hand formula or an estimate; strip and crush pressures
  (15 to 60 MPa) are assumed PLA values, not tests.
- r4 solids were not rebuilt for the air sections; the r4 column uses the numbers in INTERFACES.md / HANDOVER_joint.md.
- Hub windows, inlet guard, basket slots, cartridge frame grid and wheel exit not re-measured (package rows quoted only).
- The cartridge frame's finger tabs (not loaded beyond the frame's weight, 0.4 N est.) not computed.
- Head board: distances from bare pads to screws and inserts; the switch's real travel; the USB plug's overmould against
  the opening.
- Dynamic balance of the wheel; creep over weeks; temperatures in the head and hat (estimates only).
- The released `build_proto/stl/` files (the release was being written while this audit ran).

## Working notes


### Step 1: press fits measured on the assembled solids (`audit_pla/press.py`, `press.log`)

Formula used for every fit: the push force is friction on the rib's normal force, F = mu x n x N, mu 0.3 (PLA on PLA, est.).
N is the smaller of (a) the force to crush the rib: N = p x A, A = the rib's contact area measured on the overlap solid,
p 30 MPa (bead crests) to 60 MPa (PLA's compressive yield) (est.), and (b) the force to make room by bending the wall or the
part behind the rib (stiffness from the measured section, E 3300). "0.15 tight" = the rib 0.30 in instead of 0.15; every
rib here is 0.35 to 0.45 proud of a body gap of 0.20 to 0.30, so the bodies stay free at 0.15 tight and only the rib crushes
deeper (p and A nearly the same: the force grows by about the lead-in's share, est. 1.2 x).

| Fit | Measured (overlap pieces, contact, what is behind) | Crush or stretch | Push nominal / 0.15 tight (est.) | Force goes through |
|---|---|---|---|---|
| Pilot sleeve M-F02 in drum M-FW01 | 4 ribs, 0.168 mm3 each, z 8.50-10.10, contact about 0.8 x 1.3; behind it the drum's bore ring 1.42 thick (r 40.0-41.4, joined to the deck) and the sleeve's flange 3.3 solid | crush (both sides solid rings) | 37-75 N / 45-90 N | hand on the sleeve, drum's deck; guard not clamped |
| Screw caps M-F05 in drum pockets | 12 pieces (3 a cap), 0.128 mm3 each, z 10.51-11.70; behind them the drum column (7 or more solid) | the ribs above the disc (0.6 free height, 0.5 thick) bend in and yield, the rest crushes | about 18 N a cap / 22 N | thumb, drum column; ribs keep 0.25 from the screw head when bent 0.15 |
| Plunger plugs M-F04 | 9 pieces (3 a plug), 0.097 mm3 each, z 13.37-14.30 | crush | 10-20 N a plug | thumb, drum boss; nothing on the plunger (pin end 0.31 over it) |
| Hat M-T02 in drum top M-T01 | 3 ribs, 0.095 mm3 each, z 26.07-27.00, contact about 0.8 x 0.8; drum top solid 12 behind, hat flange solid 12 behind | crush | 19-38 N / 23-46 N | hand on the hat's flange; motor NOT yet in (assembly line 4 before 5): no bearing loaded |
| Shroud M-FW02b on wheel tenons | 33 ribs, 0.046 mm3 each, z 14.00-14.40 (full over ONE layer, 0.2); tenon 1.2 thick | crush (the tenon is pinched three-point: 1100 N/mm, rib 6-12 N) | 5-11 N a tenon, 60-120 N for all 11 if pressed at once / same | thumbs, blades, back plate on the table; wheel not yet on the motor (line 3 before 6) |
| Top grid M-C11 in frame cup M-C10 | 3 ribs, 0.078 mm3 each, z 3.48-4.40; behind: the cup wall 0.88 thick radially but 5.3 long in the push direction (end-on) | crush | 10-30 N (cart: 28 N, ruling 70) | thumb, frame lying on the table |
| Window segments M-G08 in cap M-G02 | 12 pieces (4 a segment): 0.060 mm3 (z 52.79-53.50) and 0.086 mm3 (z 52.00-53.28) a rib; behind: cap post 8.4 solid, segment 7.7 along its arc | crush (the arc is stiff end-on; bowing out is stopped by the slot's lip) | 17-34 N an end / 25-45 N | thumb from inside on the segment's END (line 7 "ends first") |
| USB plug M-G07 in cap | 4 pieces, 0.032-0.034 mm3, contact about 0.2 mm2 a rib | crush | in 7-15 N, first pull-out of the same order | fingertip; nothing on the socket (plug 1.30 from the board, HD-F11) |
| Button keeper M-G03b in cap | 4 ribs, 0.034 mm3, z 53.60-53.96, contact 0.8 x 0.36; keeper ring 2.44 behind; ring with 4 loads would need 55 N a rib to flex 0.15 (Roark, I = 0.9 x 2.7^3/12) | crush | 11-21 N / 13-25 N | finger, cap's plate; no board part touched (board not in the cap) |
| Latch tongue on bolt (preload) | 1 piece, 9.03 mm3, the tongue 0.28 into the bolt over z 38.6-49.5 | spring (designed) | bolt held out with 0.13 N | see A-pla-5 |

No press fit loads the motor's bearing, a circuit board or the battery pack in the assembly order of the hand-overs. Every
press body keeps its body gap at 0.15 tight (only the ribs go deeper). The largest single push is the pilot sleeve (est.
45-90 N at 0.15 tight): a firm two-hand push, on the drum's deck only.

### Step 2: strength by hand formulas (numbers measured on the solids or in the rows named; my own arithmetic)

- Twist-lock, lift of 100 N on one lug. Hub post (LUG-02) 25.5 MPa across the layers: ruled (56), not reported again. Drum
  side, same load: the drum's thick wall above the foot is loaded ACROSS its layers too (drum printed right way up, the foot
  hangs from the wall and pulls it up). Drum row D-ST6 gives 6.68 MPa at 30 N (bending 30 x 3.5 on 16.9 x 2.5 plus tension);
  at 100 N: 22 MPa; 8 MPa is reached at 36 N. See A-pla-4 (wall measured 2.5 thick, `sections.log`).
- Foot in its own plane at 100 N (D-ST1 scaled): 10.4 MPa in the layers (limit 20): ok. Lug in the layers (LUG-01): 11.3 MPa: ok.
- 5 N m twist against ONE stop, at r 56: 89 N on the stop. Drum stop block 8.9 mm2 in bearing: 10 MPa (in plane, limit 20):
  ok. Hub's post end in bending about its base (2.6 x 14.7, lever about 4 to mid-height, est.): M 357 N mm, Z 93.6 mm3:
  3.8 MPa across the layers (limit 8): ok.
- Printed thread, firm hand on the key until "the flange no longer turns by hand": the hub held by fingers needs about 1 N m;
  hub flange on the dome (mu 0.3, r 50): 67 N of clamp. Nut torque T = F (0.5 d2 tan(lambda + rho') + mu r_b) with d2 86.6,
  pitch 3, flank 45 deg (rho' = atan(0.3 / cos 45) = 23 deg), r_b 48: 0.033 m x 67 N = 2.2 N m. A firm hand on the key
  (5 N m, est.) gives 150 N; thread shear at 150 N about 0.23 MPa (hubnut area 645 mm2): ok, the thread is not the limit.
- Nut key posts at 5 N m on two of six posts at r 58: 43 N a post, lever 1.8, Z = pi 5^3/32 = 12.3 mm3: 6.3 MPa across the
  layers (limit 8): ok; 8 MPa at 6.3 N m. The feel ("flange no longer turns") stops near 2-3 N m: ok.
- Spanner: the same 2-3 N m on three blocks at r 55: 15-20 N a block: no issue.
- Cap ears: ruled (57). Basket arms: BSK-06 checked by hand: eps = 3 t d / (2 L^2) = 3 x 1.0 x 0.42 / (2 x 10.6^2) = 0.56 %,
  x Kt 1.5 = 0.84 % pushed (limit 1.0 in use), 0.10 % held: ok. Arm force 3 E I d / L^3 = 1.57 N, push-on 7.1 to 9.8 N: ok;
  the basket weighs 0.56 N and the fan's suction pushes it UP onto the cap: the hold is not loaded in use.
- Head cap keys and lips (HD-L05, HD-L06): rechecked the formula at 2 x the load: 0.5 and 4.8 MPa: ok.
- Latch tongue: eps = 3 t d / (2 L^2), t 0.9, L 19.6: 0.07 % at rest (d 0.2), 0.63 % pushed (d 1.8), 0.74 % at t 1.05: ok
  (25). Force at rest F = 3 E I d / L^3, I = 12.5 x 0.9^3 / 12 = 0.76 mm4, L 22.4: 0.13 N. See A-pla-8.
- Button: the disc measures 0.6 thick (not 1.0: the print's 1.0 includes the nub). Pressed off centre (10 N at r 8) it
  tips until its near rim lands on the keeper's lip, the nub on the switch: reactions 0.33 F at the nub, 0.67 F at the lip;
  moment 26 N mm on the chord at r 8 (17.6 x 0.6, Z 1.06 mm3): about 25 MPa in the layers (est.). See A-pla-7.
- Drum columns: screw head on PLA (D-ST2) at "head sits, then stop": ok as ruled (15, 31).
- Fan wheel at 8000 rpm (838 1/s): hoop rho w^2 r^2 = 1240 x 838^2 x 0.040^2 = 1.39 MPa (limit 20): ok. Blade as a beam held
  at the back plate and only located at the shroud (now two pieces): fixed-pinned instead of fixed-fixed, moment x 1.5: about
  1.6 MPa across the layers (T-S02 1.05 x 1.5): ok. Shroud: carries its own spin (1.39 MPa); the staked tenons only locate
  it: ok. Balance by symmetry 0.000 (T-T07); 0.1 mm off centre is 1.05 N (T-S07).
- Self-cut threads, "head seated plus one eighth of a turn" (rulings 7, 22; hat notes, top assembly line 8). One eighth of a
  turn is 0.5 / 8 = 0.0625 mm of stretch for M3. The clamp it makes is that times the joint's stiffness (springs in series):
  * Top ring boss (rim, 12 screws): boss in tension 25.5 mm2 over about 5 (RIM-P21's net section): 3300 x 25.5 / 5 =
    16.8 kN/mm; PLA under the flat head (26.4 mm2, about 3 thick) 29 kN/mm; screw 125 kN/mm: in series about 10 kN/mm
    -> 0.0625 mm gives about 600 N (est.). Thread strip in PLA across the layers: F = tau x pi x d x L x 0.75 with d 3.0,
    L 5.18 and tau 15 to 20 MPa (est. ultimate in shear between layers): 550 to 730 N. The boss itself in tension across
    its layers at 600 N: 24 MPa (est. ultimate between layers 20 to 30 MPa).
  * Hat posts (fan board, 3 x M3 x 5, dia 2.7, 3.5 engaged, wall 1.90): post section pi/4 (6.5^2 - 2.7^2) = 27.5 mm2 over
    3.5: 26 kN/mm; FR4 and screw stiffer: about 20 kN/mm -> about 1,200 N (est.); strip F = 15..20 x pi x 3 x 3.5 x 0.75 =
    370 to 500 N.
  Both are crude (the first bit of the turn goes into bedding-in, which this ignores), but they say the same thing: in PLA
  the elastic stretch of one eighth of a turn is of the order of the strip load. See A-pla-1.
  The M3 lock set screw (flush, no clamp) and the M4 plungers (set by feel, no clamp) are not affected.
  Plunger thread in PLA under the spring (D-ST5 0.30 MPa): ok.

### Step 3: heat (estimates)

- Motor loss at the highest speed in room air: about 1.5 W, fan board about 1.2 W (`proto/docs/P1_gas_thermal.md`, table
  "Motor and fan board", case IND-H; that table's gas is 60 C, ours is room air). R6's motor conductance 0.10 to 0.20 W/K
  gives a motor 8 to 15 K above the air round it; the table puts the hat and fan board about 20 K over the gas. In room air
  (22 C) with the fan running: motor 30 to 37 C, hat and fan board about 40 to 45 C (est.). The PLA softens at about 55 to
  60 C. Time constant: motor about 5 J/K over 0.15 W/K, about half a minute; hat and drum top a few minutes (est.): the
  steady state is reached within the "ten minutes", so ten minutes does not limit anything. What limits the PLA is the
  temperature of the air the fan pulls in and a stalled or rubbing wheel (losses several times higher). See A-pla-2.
- Head board: the charger BQ24075 loses 1.25 W (1.78 W at a flat cell) while charging at 0.89 A from a wall charger
  (`proto/pcb/head_board/DESIGN.md` section D), for up to about 2 h; the fan is off while charging. The r4 aluminium
  spreader plate is PLA here, and the head is closed by a PLA cap. Closed head about 80 x 16, outside about 0.015 m2 at
  8 W/m2K: about 0.12 W/K outside plus a similar resistance inside: the air in the head about 20 to 25 K over the room
  (est.), PLA next to the board 45 to 50 C, at the chip more. See A-pla-3. LEDs: 18 x 2.5 mA, about 0.14 W in all: no issue.
