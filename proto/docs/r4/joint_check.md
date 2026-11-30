# Independent check of the r4 joint package (twist-lock, fresh-air inlet, drum columns, collar inserts)

30 November 2026. Checked by an engineer who did not design or model the package. Yardsticks: the founder's notes
(`HANDOFF.md` section 1), brief 10.15 to 10.35, `R4_joint.md` revision B, and `R4_head.md` section 7 (collar inserts).
Evidence: the model's own solids (`proto/cad/p1`, built fresh), the STEP files written and read back, and my own scripts and
pictures in `proto/docs/r4/check/joint/` (scripts `vj_*.py`, results `vj_*.txt`, pictures `png/vj_*.png`). The modeller's
hand-over and check rows were tested, not trusted. Nothing in the model, the parameters or the package's documents was changed.

**Words.** "(est.)" = an estimate. "UNCONFIRMED" = nobody has checked it. Angles: counter-clockwise from +x seen from
above (+y is the back). z = 0 is the glass's outer surface at r 46. "Locked" = the drum turned home.

## 0. In plain words

- The thin tabs are really gone. The hub's three lugs are solid aluminium 3.00 mm thick, the drum's feet are 3.00 mm of
  nylon, every loaded section I cut is inside its stress limit when the lid is lifted or pushed sideways with 50 N.
- **Three things do not work yet and must be fixed before ordering:**
  1. **The two drum halves are not held sideways against each other.** The column screws clamp only metal (on purpose), so
     the drum top can slide 0.15 mm on the lower drum (measured on the solids). That alone is more than the whole
     rigidity allowance of brief 10.33 (0.10 mm at the head's top up to 13 N). Fix: crush ribs in the four sleeve holes.
  2. **The stop blocks touch the lugs over 3.0 to 3.6 mm2, not 10.5 mm2.** A hard twist of 5 N m on one block gives
     about 25 MPa in the nylon (limit 12). Fix: sharper edges on the stop faces.
  3. **The fan wheel's back plate is 0.90 mm from the thicker drum-top skin** (the modeller found it; I confirm it): it
     can rub at the worst tolerances. The lead must rule.
- **A column screw head can be seen from below through the glass** (bright stainless, in a narrow band of views along the
  lid's edge, 10 to 30 deg below the glass): finding F12.
- Smaller faults: the three plunger plugs are not held (they can fall into the fan), and five thin walls break the
  process rules (catches 0.6, sleeve rim 0.4, hub 0.73 over the spring groove at the ramp ends, plus the two the modeller
  listed), and six aluminium slivers 0.1 mm thick sit at the lug flanks.
- The fresh-air path keeps its areas; the STEP files read back clean; the collar and column inserts sit in walls of
  2.2 mm or more and every insert, plunger and screw can be reached by its tool.

## 1. The founder's notes and the rulings: met or not

| Note / ruling | Status | Evidence |
|---|---|---|
| "Tabs from the lower lid are absolutely gonna break; super rigid" (10.17.1: engaged sections 3.0 or more, roots R1.0 or more) | **Met** for the sections and the lift/side loads; **partly** for the stop (finding F3) | Lug 3.000, foot 3.000, post 2.40, thick wall 2.50 at all three blocks (`vj_measure.txt`); stresses section 3 |
| Rigid, no play when locked (10.17.2, 10.28.1, 10.33: 0.10 mm at the head's top up to 13 N, 0.17 at 20 N, 0.20 at 50 N) | **Not met** | Pilot fit 0.050 all round (as designed), but drum top free to slide 0.15 mm on the lower drum and to turn 0.17 deg (`vj_halves.txt`; F1) |
| "Twist fit that is not too hard to twist apart" (10.17.3, 10.28.1: 1.0 N m at 20 C, 1.3 dry at 100 C) | **Partly / UNCONFIRMED** | Geometry that sets the torque checked on the solids (ball pushed in 0.59 on the flank, 0.71 on the track, stop play 0.0875); the torque itself rests on the plunger's UNCONFIRMED data and estimated friction |
| Detent, hard stop, one position only (10.17.3) | **Met** (geometry) | Package rows J7/J8 re-run; set down at a wrong angle the upper lid stands 2.64 to 3.09 mm high (section 3, Movement); stop faces meet at locked (least distance 0.000) |
| "Make this gap that lets air in more intentional" (10.17.4) | **Met** in the pictures, once G1 is coloured black at integration (F11) | One even black band under the drum's edge at a block, a closed arc, the key block and an opening, eye 0, 8, 20 deg; no lug, foot, screw or pale edge (`png/vj_inlet_*`; section 3, Looks) |
| Fresh-air areas kept (10.15, 10.17.4) | **Met** | Smallest cylinder section between r 42 and 60 on the solids: 17.40 cm2 at r 43 (named 17.15 at r 42); skirt edge z 0.300 all round; sleeve outer r 37.0 (annulus entry 12.41) (`vj_flow.txt`) |
| "Heated inserts instead of trapped nuts at the exhaust lip; the exact one in the BOM" (10.18.3, 10.23.1) | **Met** in the model | 4 + 4 inserts titled McMaster-Carr 94459A130 (BP-70); holes 4.0 x 5.0; nylon round each 2.20 (columns) and 2.25 (collar); 1.20 under the collar holes; no nut, no slot (`vj_measure.txt`) |
| No visible fasteners (10.18.1) | **Not met** from below (F12); met from above, the side, the seam and under the head; at risk from the loose plugs (F4) | A column screw head shows through the glass and the inlet gap (`png/vj_colscrew_-20_-60.png`; 750 of 31,104 rays from the four heads escape, `vj_visible.txt`); no magenta in the inlet, seam and under-head views (`png/vj_seam_*`, `png/vj_inlet_*`, `png/vj_collar_*`) |
| Exact fasteners in the STEP (10.18.4) | **Met**, except the plunger (UNCONFIRMED data, not in `bought/fasteners.py`, as the hand-over says) | Titles and materials of BP-16, BP-70, BP-72 |
| Structurally sound, no wall under the process minimum (10.15) | **Not met** at five places (F5, F6) | Ray-cast wall map (`vj_measure.txt`, section "wall thickness") |
| Height 127.60 nominal, 133.0 at most with the design glass (10.15) | **Met** | `python3 params.py`: nominal 127.60, 132.50 with 3.0-3.2 glass; the joint keeps the r3 chain (seat on the lug undersides, printed drum faces) |
| Drum-top skin 1.8 from r 28 to 36, neck foot R3.5 (10.32.3, 10.28.5) | **Met** in shape; **wheel clearance not met** (F2) | Skin z 25.05-26.85 (1.80) from r 31.5 to 35.9; torus face R3.5 at the neck's foot; wheel 0.904 away |
| STEP round trip (task, HANDOFF 2) | **Met** | 19 parts, 0 FAILED (`roundtrip.log`); M-T01's read-back volume differs by 15.3 mm3, but the boolean difference both ways is 0.000 mm3 and the face count is the same (241): an integration artefact, not a change of shape |

## 2. Findings

Classes: BLOCKER = does not work, breaks, or breaks a ruling; MAJOR = must be fixed before ordering; MINOR = should be fixed.

**F1 BLOCKER. The drum top is not held sideways on the lower drum: 0.15 mm of free slide and 0.17 deg of free turn.**
- Evidence (`vj_halves.txt`): the drum top with its inserts, screws and flanged sleeves (clamped together, metal to metal)
  was moved sideways on the solids in 8 directions: 0.000 mm3 of overlap with the lower drum at 0.03, 0.05, 0.10 and
  0.15 mm; the first contact comes at 0.20 mm (1.18 mm3), when the four sleeve barrels (dia 5.00) meet their holes
  (dia 5.30; least distance 0.150). Turned about the axis it is free to 0.10 deg and touches at 0.17 deg. Nothing else
  locates the halves: their only contact is the four column faces at z 17.0 (83 mm2), which are not clamped (the sleeve is
  0.40 longer than the nylon on purpose, `R4_joint.md` 7.2), and there is no spigot.
- What it does: a push on the head moves the drum top on the lower drum until the barrels bear. Only the RTV108 ring under
  each flange (0.4 thick, bonded, about 12 mm2) resists it: shear stiffness about 10 to 30 N/mm per column (est., G 0.3 to
  1.0 MPa), 40 to 120 N/mm in all. At 13 N that is 0.11 to 0.15 mm (capped by the barrels) on top of the pilot's 0.05 to
  0.10: 0.16 to 0.25 mm at the head's top against the 0.10 of brief 10.33. With the MJF tolerance on the dia 5.3 holes
  (plus or minus 0.15 likely) the free slide can reach 0.30. At 50 N: 0.29 to 0.49 against 0.20. The definition's
  rigidity table (4.4) does not count this play. The twist also has 0.17 deg of backlash between the halves.
- Fix (proposed): hole for each sleeve barrel in the lower drum printed dia 5.60 with three crush ribs to dia 4.90
  (class R of `fits.py`; 0.05 mm interference on the barrel dia 5.00 0/-0.05), z 14.3 to 17.0. The halves then locate on
  four steel barrels with no play; the RTV ring stays; the screw still clamps metal only. Re-run a sideways and a twist
  row on the solids (barrel to hole: 0 clearance, ribs 0.05 into the barrel).

**F2 BLOCKER (already raised by the modeller as J25a; confirmed). Fan wheel to the drum top: 0.904 mm nominal.**
- Evidence: least distance M-FW02 to M-T01 0.904 on my build (`vj_measure.txt`; the thin gap under the skin is seen in `png/vj_sec_neck.png`); the skin is z 25.05 to 26.85 (1.80)
  from r 31.5 to 35.9 and z 25.56 (relief) beyond r 37. With the r3 note's worst stack of 1.10 the wheel rubs (-0.20).
- The lead must rule. Of the modeller's three choices, (c) (skin 1.8 only from r 28 to 31.5) leaves about 0.98 there by
  the modeller's own figure (not re-measured here), still under the 1.40 needed: it does not cure the rub on its own, and
  my estimate of the skin's root stress (strip model, `vj_measure.txt`: 6.5 to 12.0 MPa under 50 N at the head's top,
  depending on where the skin is effectively held, r 43 to r 61) leaves no room to thin it. I recommend (a): relieve the
  wheel's back plate 0.6 from r 28 to 36 (the fan's owner), or (b) the motor shim if the hub cup allows it.

**F3 MAJOR. The stop blocks bear on the lugs over 3.0 to 3.6 mm2, a third of the definition's 10.5 mm2.**
- Evidence (`vj_stop.txt`): stop block to lug flank at locked 0.000; turned 0.01 / 0.05 / 0.10 / 0.40 deg further: 3.0 /
  3.6 / 4.1 / 6.1 mm2; the contact patch is r 54.60 to 57.93, **z 5.80 to 7.34** (1.5 mm of the lug's 3.0). The hub carries
  R1.5 rounds on the lugs' flank top edges (six horizontal-axis R1.5 cylinders, `vj_radii.txt`), where the definition asks
  R0.3 ("others R0.3"; R1.5 only on the outer upper edge; the lug's top reads rounded on all sides in `png/vj_block330_close.png`), and the lower 0.5 mm of the flank does not meet the block either.
- What it does: brief 10.19 item 1 asks 5 N m without damage through the drum's twist-lock. On one block alone (the three
  share only within print tolerance, plus or minus 0.3 at r 56): 88.5 N on 3.6 mm2 = 24.6 MPa (definition 8.4; limit 12).
  The nylon face dents by a few tenths before the area grows. At 1.3 N m working torque: 6.4 MPa (fine).
- Fix: on each lug's clockwise (stop) flank keep the top and bottom edges at R0.3; check the stop block's lower corner
  (foot top to stop face) so that the patch runs z 5.4 to 8.0 and r 54.6 to 57.5: about 7.5 to 8 mm2, 11 to 12 MPa. If more
  margin is wanted, the stop block could also bear on the post (r 54.0 to 54.6) by bringing the foot's inner end to r 54.3.

**F4 MAJOR. The three plunger plugs M-F04 are not held and sit beside the fan.**
- Evidence: plug pin dia 3.46 (3.50 - 0.04 in `puck_drum.py`) in the dia 3.50 hole, and the plunger is screwed in from
  above (13.1 D4b), so the top 1.5 mm of each hole has been threaded M4 by the plunger before the plug goes in. The pin
  then sits in a thread with nothing to grip. The plug's head is on the deck in the fan chamber, 5.0 mm from the wheel's
  swept tip circle (package row J23b).
- What it does: a plug that walks out rattles in the fan chamber and can reach the wheel; without it the plunger's steel end
  shows in the exhaust seam (brief 10.18 item 1).
- Fix: pin dia 4.2 x 1.2 with three crush ribs (or a plain pin dia 4.3) pressed into the threaded top of the hole, head
  dia 5.2 x 1.0 kept; or replace the plug by a dab of black RTV108 (already on the list) smoothed flush.

**F5 MAJOR. Walls under the process minimum (brief 10.15: "no wall under the process minimum"), measured by ray casting
on every changed part (`vj_measure.txt`, section "wall thickness").**
| Part | Where | Measured | Rule | In the hand-over? | Fix (proposed) |
|---|---|---|---|---|---|
| M-FW01 | the three catches for the pilot sleeve (r 38.3-39.3, z 7.85-8.45; seen as a thin tab under the flange in `png/vj_sec_pilot.png`) | **0.60** | MJF 1.0 | no | catch z 7.45 to 8.45 (1.0 thick); nothing else moves |
| M-F02 | the rim r 38.7-39.1 round the land | **0.40**; knife edges **0.013 to 0.15** where the three flats cut the rim (at about 11 deg from each flat's centre) | CNC 0.8 | no | rim r 38.7-39.5 (0.8) with the catch legs moved out to r 39.8-40.9, or delete the rim and let the RTV bed and the land fit centre the sleeve; end the flats in R1.0 so no knife edge is left |
| M-F02 | pilot skirt | 0.70 | CNC 0.8 | yes | definition's fall-back U7, or ask JLCCNC in the quote |
| M-S01 | flange | 0.60 | CNC steel 0.8 | yes | flange 0.8 thick with the same overall 3.70 (barrel 2.90) and the pocket floor raised to z 14.50 (nylon over it 2.50; head position unchanged), or ask JLCCNC |
| M-H01 | flange over the spring groove at each ramp's run-out (+14 deg of each block, r 46.7, z 2.2) | **0.73** (0.80 measured upright) | CNC 0.8; definition 2.1: "1.2 or more over the spring groove" | no | clip each ramp at the relieved flange surface (never below the line (44.9, 3.00)-(51.0, 1.23)); the balls pass 0.31 to 0.69 over that surface on the free turn, so nothing changes in use |
| M-H01 | flange over the spring groove between the blocks, r 45 to 51 | 1.04 | definition 2.1: 1.2 or more | no | state the true figure (the r3 flange had 1.05 at r 51); or lower the spring groove's top 0.2 if 1.2 is needed |
| M-FW01 | bellmouth wall r 26.9, z 15.8 (kept from r3) | 0.95 | MJF 1.0 | no | pre-existing; 1.0 at the next change |

**F6 MINOR. Slivers in the hub's STEP.** At each of the six lug flanks a fin 0.10 mm thick (z 5.25 to 5.35), r 54.0 to
55.0 and 3 deg long (2.9 mm) stands past the flank (`vj_hubthin.txt`: at 212.5 deg the hub is solid at z 5.251-5.350 and
again from 5.413; at 213.5 deg nothing); the root sweep under the lug runs past the flank. Twelve more micro-faces of 0.002
to 0.012 mm2 at the tongues' ends (r 51.6, z 3.78 and r 44.1, z 3.67). They show as stray edges in the STEP and on the
drawing and cannot be machined; under the key lug they show as a saw-tooth edge (`png/vj_block90_close_low.png`). Fix: cut the R1.0 root sweep with the block's own sector before it is fused.

**F7 MINOR. The stop block's root at the thick wall is sharp.** The definition (2.2) asks R1.0 where the stop block meets
the thick wall and the ring beam; the lower drum carries only three R1.0 rounds with a horizontal axis in the claw zone and
no upright one (`vj_radii.txt`). Under 5 N m the block's shear section at the wall (28.8 mm2) carries 3.1 MPa on average;
a sharp corner may double it (est.; limit 7 in shear). Fix: R1.0 upright at each stop block's wall corner (the lug's R1.0
plan corner still clears it: lug end to wall 0.50).

**F8 MINOR. Pilot sleeve on the cartridge's chimney while the drum is being found.** With the drum 1.2 mm off centre
(possible: lug end r 58.5, skirt face r 60.0 below the thick wall), lowering at the entry angle, the first contact is
the sleeve's bore on the cap M-C01 at dz +4 (3.6 mm3; `vj_sweep_part2.txt`), before the thick wall centres the drum. The
chimney's 1.0 x 30 deg lead-in turns it into a sliding, centring touch (the definition's R9 accepts a mark). With 0.45 mm
off centre the first contact is the pilot's chamfer on the register's chamfer at dz +1.0 (as intended: capture 0.890,
needed 0.88 at the worst). Nothing to change; the cook's page could say "set it down level".

**F9 MINOR. The sleeve's rim on the nylon land tightens hot and loosens by creep.** Rim bore r 38.70 on the land r 38.60
(0.10 cold). Between 20 and 110 C the land grows 0.27 mm more than the aluminium (est.: 90 K x 77e-6 x 38.6), so the fit
is 0.17 tight hot (nylon about 1.8 MPa, aluminium rim about 46 MPa, est.); the land creeps and the cold play grows. The
sideways chain then rests on the RTV bed (stiffness UNCONFIRMED, U9). Accept for P1 with check 13.4 step 3, or bring the
location into the aluminium (the pilot) only.

**F10 MINOR. Package check rows that do not measure what they say** (re-run: 87 rows, 1 FAILED, values identical,
`package_rows.txt`).
- J15a "under-deck channel at r 42" reads 22.31 cm2 because at r 42.0 the hub's top is the round on the annulus's outer
  lip (z 2.10 all round at r 42.05). The narrow place is just outside it: 17.53 cm2 gross, 17.40 net at r 43 (hub top
  z 3.70 to deck z 10.19), the smallest of all cylinder sections from r 42 to 60 (`vj_flow.txt`). It passes, but the row
  does not measure it.
- J12b's limit says "4.3 or higher for walls" but the row passes anything at 2.3 or higher; J24a and J21e are always true.
- J3 (root radii) and J16 (section at the claws) have no row; J9 is measured at the key block only (I measured all
  three: identical); J4 passes the blocks at 205 and 330 with 40.2 mm2 against 40 (key block 52.7).
- J5 moves only the drum's own set (fine for turning); I lowered the whole upper lid onto the whole lower lid (22 against 20
  parts, 21 heights) and turned the drum on its real path (0.4 low on the free turn, rising on the ramps): 0.000 mm3
  everywhere (`vj_sweep_part1.txt`, `vj_sweep_part2.txt`).

**F11 MINOR (for integration).** G1 is black in its title and material but `part_style.py` still colours it semi-clear;
the founder's STEP will show a pale band in the inlet until integration changes it (hand-over section 5 asks for it).
The inserts have no brass colour yet.

**F12 MAJOR. A column screw head (18-8 stainless, bright) can be seen from below through the glass, with the upper lid on.**
- Evidence: `png/vj_colscrew_-20_-60.png` (only the column screws magenta): from 20 deg below, the head of the screw at
  40 deg shows in its pocket through the glass and the inlet gap, between the hub's edge and the drum's skirt. Ray cast
  from each head's lower face (`vj_visible.txt`; glass see-through; hub, drum, nut, gaskets, cartridge, basket, fan, rim
  and pan silicone opaque): 750 of 31,104 rays escape (2.4 %), all of them 10 to 30 deg below horizontal and heading 55
  to 120 deg from the screw's own radial direction, i.e. along the lid's edge. All four screws: 139 to 243 rays each.
- Why it matters: brief 10.18 item 1 allows screws on the deck's underside because that face is "only seen after the
  upper lid has been twisted off"; through the clear dome it is also seen with the upper lid on. Ruling 10.28 item 4 made
  these screws stainless (bright), so they would catch the eye. The founder turns the STEP and looks from below.
- Fix (proposed, either): (a) a black cap over each head: pocket 1.0 deeper (head z 11.3-14.3, flange 14.3-14.9, pocket
  floor z 15.3, nylon over it 1.7: 0.35 MPa in shear under the lift, est.) and a printed black cap dia 7.0 x 1.0 pressed in
  flush (crush ribs), taken out with a knife tip for service; or (b) close the line of sight: the rays pass under the
  drum's deck between r 54 and 56.6 in the closed arcs; a black skirt-side baffle is not possible without touching the
  inlet's area, so (a) is preferred. Re-run `vj_visible.py`: 0 rays.

## 3. What I verified as correct (with the numbers)

**Build and STEP.** All parts of `lid_hub_nut`, `puck_drum`, `puck_top` built from the committed files (unchanged since
dd6f721): every part valid, one solid each or identical loose pieces (BP-72 x3, M-F04 x3, M-S01 x4, BP-16 x4, BP-70 x4 +
x4). Round trip `python3 review/r4_tools.py roundtrip lid_hub_nut puck_drum puck_top`: 19 parts, 0 FAILED, volumes equal
(M-T01: see the table in section 1). Masses: hub 36.50 g, lower drum 31.93, drum top 29.30, pilot sleeve 5.82, G1 1.95.

**Package rows re-run** without touching its output file (`run_package_rows.py`): 87 rows, 1 FAILED (J25a), values
identical to the modeller's, now against 45 neighbour parts (the head package has grown since).

**Sections and fits, at all three blocks** (`vj_measure.txt`). Lug 3.000 thick (z 5.30-8.30); lug underside 1.600 over
the track; foot 3.000 (top z 5.300); lug on foot 0.000 (the seat); lug top to ring beam 0.400; lug end to thick wall
0.500; foot end to post 0.600; boss to post 0.800; boss face to track 0.800. Seat area 52.7 / 40.2 / 40.2 mm2 (rule 40).
Pilot fit 0.0500 radial at 72 angles; capture of the two chamfers 0.890 (definition 0.88 needed). Plunger bodies 0.0875
over the tongues; balls on the flank touch, no overlap. Pilot sleeve to the cartridge cap 0.550, to the guard 1.25.
Skirt edge z 0.300 all round. Root radii present: lug root R1.0 (torus), lug outer top edge R1.5, plan corners R1.0,
foot root R1.0 (`vj_radii.txt`); the R3.0 rounds at the blocks' feet are swept faces (seen in `png/vj_block330_close.png`).

**Strength from the real sections** (`vj_measure.txt`; areas cut from the solids; loads: lifting 45 N on three feet = 15 N
each; 50 N at the head's top z 54.6 = 2,465 N mm about the seat, worst single foot 39.2 N with the preload share; limits
of 10.15: nylon 12 MPa short, 3 MPa long; aluminium 215 MPa).
| Section | Key block (90) | Blocks 205, 330 | Limit |
|---|---|---|---|
| Lug at r 55 (62.1 / 44.8 mm2), 50 N case | 3.2 MPa | 4.5 MPa | 215 |
| Post at z 4.5 (48.7 / 35.4 mm2), 50 N case | 8.4 MPa | 11.5 MPa | 215 |
| Foot root at r 59.9 (72.4 / 53.5 mm2), x 1.5 for the root: lift / 50 N | 2.1 / 5.5 MPa | 2.8 / 7.4 MPa | 12 |
| Skirt wall over the foot, z 6.5 (60.5 / 44.7 mm2): preload (long) / lift / 50 N | 1.4 / 2.5 / 6.4 MPa | 1.9 / 3.3 / 8.7 MPa | 3 / 12 / 12 |
| Stop block, 5 N m on one block | 24.6 MPa (F3) | 24.6 MPa (F3) | 12 |
| Stop block to wall, shear at 5 N m | 3.1 MPa average (F7) | 3.1 MPa | 7 |
- Plunger thread in nylon: 8.29 mm engaged; a knock of 110 N on one down stop: 2.4 MPa shear (limit 7). Nylon outside an
  M4 thread in the boss: 1.20.
- Drum-top skin: 1.80 thick from r 31.5 to 35.9 (probe), R3.5 round at the neck's foot (torus face), relief 1.23 beyond
  r 37. Independent estimate of its root stress under 50 N at the head's top (radial strips from the neck, r 28, clamped
  at r 43 / 51 / 61): 6.5 / 9.0-9.4 / 11.6-12.0 MPa. The definition's 9.6 MPa (est.) sits inside this range; the margin
  to 12 is thin, as the definition says (R7).

**Inserts** (`vj_measure.txt`). Column inserts: nylon round the dia 4.0 hole 2.20 all round at z 17.5, 19.5, 21.0
(column dia 8.4; rule boss dia 7.0); hole open from z 17.0 to 23.5 along the axis. Collar inserts: 2.25 at the thinnest
(definition 2.24), 1.20 of nylon under each hole (z 30.80-32.00). Each insert is titled with McMaster-Carr 94459A130.

**Flow** (`vj_flow.txt`). Cylinder sections between the floor (hub or glass) and the deck, net of every solid: smallest
17.40 cm2 at r 43 (named 17.15), 19.30 at r 45, 25 or more from r 50, 33.4 or more across the claw ring r 57 to 60.
Annulus entry 12.41 (sleeve outer r 37.000, the definition's formula); hub annulus 12.84 (package row J15c, -0.4 %).
Skirt edge z 0.300 all round (shadow gap and under-skirt throat unchanged).

**Movement** (`vj_sweep_part1.txt`, `vj_sweep_part2.txt`, package rows J5 to J11). The whole upper lid (22 parts: drum,
sleeve, guard, plugs, screws, sleeves, drum top, inserts, hat, motor, wheel, ...) lowered at the entry angle from 20 mm
onto the whole lower lid (20 parts: glass, hub, nut, gaskets, cap, nozzle ring, cartridge, basket): 0.000 mm3 at all 21
heights. Turned 30 to 0 deg on the real path (0.4 low on the free turn, rising over the ramps): 0.000 mm3. Plunger bodies
on that path: 0.000. Set down 10, 60, 150 or 250 deg away from the entry angle, the upper lid stands 2.64 to 3.09 mm high:
it cannot drop in a wrong place. Off centre by 0.45 the first touch is chamfer on chamfer at the pilot (as designed).

**Assembly and tools** (`vj_access.txt`). Soldering iron (tip dia 5, barrel dia 12) along each column insert's axis on
the bare drum top: nothing of the drum top lies below z 17.0 between r 40 and 62, the barrel is free; along each collar
insert's axis from above: free. Flat screwdriver (shaft dia 4 for 60 mm, handle dia 25) along each plunger's axis from
above, lower drum alone, and with guard and pilot sleeve in: free. 2.5 mm key along each column screw's axis from below,
with 14 mm of finger room: free. Lower drum (with sleeve, guard, plungers, plugs) brought onto the drum top with motor,
hat and wheel in place, 30 mm of travel: 0.000 mm3 at every step; the same path backwards is the service step 13.4.8
(wheel stays on the motor). Hub onto glass and G1: free (the nut's thread overlap is the modelled thread envelope, as r3).

**Looks** (pictures in `check/joint/png/`, each opened and looked at; screws, inserts, plungers and sleeves drawn
magenta in the `_diag` and inlet/seam/collar views so that any one that shows cannot be missed).
- Inlet at a block (330), a closed arc (125), the key block (90) and an opening (60), eye 0, 8 and 20 deg: one even
  black band under the drum's edge, the glass below; no magenta, nothing pale, no lug or foot. At 90 and 125 the posts'
  R3.0 rounds show as two soft curves in the band at eye level (`vj_inlet_key90_00.png`): they read as part of the base.
- From 10 and 25 deg below through the glass, looking straight in (`vj_inlet_below_*`): the block's post rising from the
  base ring; no magenta. Looking along the lid's edge from below, a column screw does show (F12).
- Whole lid from the side, 20, 60 and 90 deg below and 60 deg above (`vj_whole_*`): nothing of this package shows in
  magenta except F12's narrow view. The twelve magenta dots on the rim in the views from below are the rim's screws, drawn
  without the pan silicone S1 that covers them (I left S1 out of those pictures; the rim is checked in `rim_check.md`).
- Exhaust seam at each of the four columns, from 25 and 40 deg above (`vj_seam_col*`): a plain round black column with its
  fine V line and the stub's cone; no metal, no slot, no nut.
- Under the head (`vj_collar_under_head_10.png`, `_-5.png`): the collar ring and its lobes, no insert or screw shows.
- Upper lid from below (`vj_upper_below_-50.png`): four stainless screw heads sunk in their pockets and three balls, as
  brief 10.18 item 1 and 10.28 item 4 allow for faces seen only with the upper lid off.

## 4. Verdict

**Done after the listed corrections, not before.** The concept works on the solids: the lugs and feet are solid, the
bayonet path is clear at every step, it cannot be fitted in a wrong place, the inlet shows one even black base, the seam
shows only round black columns, the inserts sit in sound walls, the flow areas are kept and the STEP files are clean.
But the package is not ready to order:

1. **F1 (BLOCKER):** locate the drum top on the lower drum (crush ribs round the four sleeve barrels), or the rigidity
   ruling 10.33 cannot be met whatever the plungers and the pilot do.
2. **F2 (BLOCKER, the lead to rule):** the wheel's back plate 0.90 from the 1.8 skin.
3. **F3, F4, F5, F12 (MAJOR):** hide the column screws from below (F12); stop faces to about 8 mm2 each; a plug that grips; the five thin walls (catches 1.0, sleeve rim
   0.8 or deleted with no knife edges, ramps clipped at the flange surface, and the lead's ruling on the sleeve skirt and the
   M-S01 flange that the hand-over already raised).
4. F6 to F11 (MINOR) at the same pass: the slivers at the lug flanks, the stop block's wall round, the weak check rows
   (J15a, J12b, J3, J16), G1's colour at integration.

After the corrections, re-run: the round trip, the package rows plus new rows for F1 (sideways and twist play of the drum
top on the lower drum: 0.00), F3 (stop contact area 7.5 mm2 or more per block), F4 (plug interference), F5 (ray-cast wall
map: nothing under the process minimum), F12 (`vj_visible.py`: 0 rays escape from the column screws), and the scripts here
(`check/joint/vj_*.py`).

**For the lead to rule:** F2 (which of the three fixes); F5's two CNC walls already listed by the modeller (pilot skirt
0.70, M-S01 flange 0.60); whether the definition's "1.2 over the spring groove" stands (the model and r3 have 1.04).
