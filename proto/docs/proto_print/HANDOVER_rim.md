# Hand-over, package "rim" (printed test version): M-D01 dome, M-D02 seat ring, M-D05 top ring

Module `proto/cad/p1/fdm/pkg_rim.py` (`python3 fdm/pkg_rim.py [--only M-D01,M-D01s,M-D02,M-D02b,M-D05 [--keep]] [--fast] [--nochecks]`;
`--keep` with `--only` keeps the other parts' rows, report lines and files of the last run, refreshes their notes, and runs the
check rows on their brep files: the table stays complete).
It overrides r4 rim parameters in its own process only (top of the module), then calls `lid_rim`; the r4 hub, nut and glass
(`lid_hub_nut.build()`, `lid_glass.build()`) are used unchanged as masters. Report: `fdm/out/rim_report.txt` (printcheck,
slicecheck, then my check rows RIM-P01 to RIM-P27). Revised 2 December after the independent check (`CHECK_rim.md`) and the lead's
rulings 7, 8 and 19 to 22: table at the end. Follow-up of 2 December (rulings 74, 81, 86): section at the end.

Last runs (slicer on). Rings (correction run, unchanged since): `python3 fdm/pkg_rim.py`, 5 parts 0 FAILED. Dome and slice (follow-up):
`python3 fdm/pkg_rim.py --only M-D01,M-D01s --keep`: `package rim: 5 parts, 0 FAILED` (dome and slice from this run, rings kept),
**38 check rows, 0 FAILED** (rings' rows on their brep files). `python3 fdm/supcheck.py fdm/out/stl/M-D01_dome.stl
fdm/out/stl/M-D01_dome-test-slice.stl --brim 5`: both ok. Slicer: **dome with web 1928 min (32.1 h), 410 g**; test slice 177 min
(3.0 h), 34 g; seat ring 574 min, 134 g (trimmed 516 min, 117 g); top ring 149 min, 32 g. Longest free bridge line in the G-code (ruling 19): 0.0 mm on all five files. The dome's and the slice's slicer
'support wish' is information only (designed web). Pictures looked at: `fdm/out/png/M-D01_dome.png`, `M-D01_dome_below.png`,
`M-D01_dome-test-slice.png`, `M-D01_dome-test-slice_below.png` (dome and slice again after the follow-up), `M-D02_seat-ring.png`, `M-D05_top-ring.png`.

## M-D05 top ring

| | |
|---|---|
| What differs from r4 and why | PLA. Bosses 5.1 wide x 7.3 long (r4 4.8 x 7.0), 7.0 high, root R0.5: the bought M3 x 8 flat head (92125A128, BP-17, as BUILD.md) cuts its own thread in a blind **dia 2.8** hole (ruling 7; r4: tapped M3). The hole's floor is 2.4 under the seen face, **1.02 past the screw's tip** with the head seated (ruling 22). The plate sits 0.08 lower (clamp plane z -61.40, r4 -61.32) so that the wall tops are 11.6 above the seat plane (layer grid). Top face unbroken as r4. |
| Print position | Seen face down on the bed, bosses up. 304 x 304 x 9.1. |
| Designed supports | None. Brim 5 mm (thin 2.0 plate 304 across lifts at the edge without one); cut the brim off the seen edge with a knife. |
| Fits | Bosses in the channel 0.40 a side (free class 0.30 or more); the root R0.5 clears the channel's 0.4 x 45 top breaks by 0.21. Boss end 0.20 above the pad (z). Blind hole dia 2.8, lead-in 0.4 x 45; boss wall round it 1.15 (RIM-P15, ruling 7). Engaged thread 5.18 (r4 4.6 nominal); the rule's 6 is not reachable with the bought 8 mm screw (accepted, ruling 7). |

## M-D02 seat ring (and M-D02 seat-ring_for-320-bed)

| | |
|---|---|
| What differs from r4 and why | PLA. The pan seal's recess is filled: the underside is flat at the seat plane z -73.0 (S1 gone). The 12 heads sit as in r4 (head top z -70.80): counterbore dia 7.0 from the underside 2.0 deep (0.4 x 45 at the bed), then the r4 90 deg countersink dia 6.8 printed as a 45 deg roof, pass dia 3.5. Gland wall and outer wall 0.9 thick (r4 1.2), faces dia 288.6 and dia 304.0 kept, so the channel is 5.9 wide (r4 5.3) and the 5.1 boss keeps 0.40 a side. Pad 1.20 high (top z -68.6 = 4.4 above the bed). All channel top edges 0.4 x 45 (r4: bays 0.5, pockets 0.2). **Each bay's clockwise round end (R2.95) is centred 0.70 before the screw axis (r4 1.10)**, so that the boss end (R2.55, centred 1.10 before the axis) stops with the boss's hole ON the seat ring's hole (C-rim-1, ruling 22); the stop web is 2.9 (r4 2.5). Breather slots 0.4 deep (r4 0.3). Second file trimmed to dia 318. |
| Print position | Underside down (the seat face is the bed face). 329 x 329 x 11.7 (trimmed 318). |
| Designed supports | None. No brim: about 36,000 mm2 lies on the bed (30,800 trimmed). Clean the bed with alcohol; let the ring cool on the bed. If the edge lifts on the first try: brim 5 mm. |
| Fits | Dome foot in the gland wall 0.20 radial (locating), rests on the web top. Top ring on the wall tops (PLA on PLA). Twist path of the bosses at +3.0 / 2.0 / 1.0 / 0.5 mm: 0 overlap, 0.20 or more (RIM-P14a to d); at 0.0 distance 0.000, overlap 0 (P14e); stepping clockwise in 0.05 from +0.30, the last position with 0 overlap is **0.00** (P14f): the holes are coaxial at the stop (r4 geometry gave 0.40 past). Trimmed ring: for a 320 bed with no margin, pans up to 318 mm across (the full ring: up to 326, as r4's pan seal). |

## M-D01 dome (printed stand-in for the glass)

| | |
|---|---|
| What differs from r4 and why | ONE PLA piece, outside = the glass's outside (sphere R 172), 3.0 thick (inner sphere R 169). Soft parts absorbed: a foot block r 139.5 to 144.1, z -69.8 to -61.6, sits on the seat ring's web (S2 gone), centred in the gland wall with 0.20, 0.20 under the top ring (S3 gone). Round the hole: a land r 50.4 to 53.7 whose top is the r4 hub flange's cone (G1 and S7 gone; the hub's spring groove stays empty); the underside from the hole out to r 70.5 is the r4 nut's top cone continued (G2 gone; up to 0.76 thicker than 3.0); the hole is dia 90.4 and centres the nut's collar (dia 90.0) with 0.20 (G6 gone; r4 hole 92.0 / 93.6). Between r 78.5 and 104 the underside is a stair, treads on the 0.4 grid, risers on the sphere: it prints without a web there; the dome is 3.0 to 3.4 thick on that band. Hole edges 0.3 x 45 above and 0.4 x 45 below. (Dome solid unchanged in this revision.) |
| Print position | Convex up, foot on the bed (z 0 = assembly z -69.8). 288.3 x 288.2 x 70.2. Slicer (default speeds): 1928 min (32.1 h), 410 g with the web; plan the run (faster on a modern printer, est.). |
| Designed supports | The web (orange), under the hole's lands, r 45.7 to 78.4, **six separate pieces** (60 deg each, 0.45 cuts between them, one grip tab 1.2 x 12 x 8 each at the bed inside the inner wall), 98.3 cm3 (6 x 16.4, ribs 5.1 cm3 of it). Each piece: 27 concentric ring arcs 0.5 thick at 1.240 pitch from r 45.95 to 78.18 (outermost ring's outer face 0.30 in plan inside the stair's first riser at r 78.74); six of them stand on the bed (walls about 7.4 apart, each on a foot strip 2.0 x 0.4); the others stand on five **gable sheets** between the walls: 0.8 thick in z, 45 deg up from each wall to the middle, so they print as two cones with no bridge (C-rim-4, ruling 19). **The six bed walls are tied (ruling 81, A-print-1):** radial ribs 0.8 thick between each pair of neighbouring walls at three levels (flat tops at print z 15.0, 30.0, 45.0; under each top a full bar 1.0 high, below it a 45 deg corbel out of each wall, so no bridge), every 15 deg at 7.5 + 15k (4 a piece and level, 7.5 deg clear of every sector cut: the six pieces stay separate). No wall stands untied more than 15 mm (bed to z 14.0, then 15 mm between levels, then 4.9 to 13.1 mm up to the gable sheets' feet at z 49.9 to 58.1). The ribs end 4.9 mm or more under the lowest gable sheet and 8 mm or more under the dome (the lowest ring top is z 53.2). **Ring tops on the 0.2 grid** (ruling 21): each top is one empty layer under the lowest dome layer right above the ring, and no dome layer lies within 0.3 in plan of a ring in any layer the ring fills. **Ring tops toothed** (ruling 20): notches 0.45 wide (0.52 at a bay's outer ring) and 0.4 deep at 1.5 pitch measured at the bay's inner wall: teeth 1.05 long; a notch lies on every sector cut. The outermost bay (r 75.7 to 78.2, 3 rings) has plain tops: notched there, the dome over the 0.74 gaps hung three layers running at r 77.4 (printcheck slope, 68 places at print z 54.2). Face over each piece about 650 mm2 (est.: ring tops 5,260 mm2, 70 % teeth in the inner four bays, / 6). |
| Removal | Lift the dome off the bed and turn it over. Grip a tab with flat pliers, twist the piece a little along the ring to break it free, then pull it straight out along the dome's axis (rings, ribs, sheets and walls together). Do not rock it outward or inward: with the ribs the pieces are stiff, and a rocked piece presses its rings into the dome (the old "rock and pull" assumed bendy single walls). A ring that stays comes out alone with the pliers, outer rings first. Never lever on the land round the hole (a clamp face); scrape it clean with a flat blade. The nut land is a clamp face that lies on the web: the web's teeth are under it (fins 1.24 pitch, rule 2.4's 1.5 or closer). |
| Fits | Hub flange cone on the land: 0 overlap, 0 distance (hub at its r4 height). Nut cone under the land: 0 overlap, 0 distance. Collar in the hole 0.20. Foot in the gland wall 0.20, on the web 0, under the top ring 0.20. r4 glass fully inside the printed dome (glass outside the dome 0.000 mm3). |

## M-D01 dome-test-slice (proof piece, ruling 8)

| | |
|---|---|
| What it is | The dome cut to a 30 deg slice (15 to 45 deg) from the foot to the hole, with its share of the web (one piece, with the tab of the web's second sector at 30 deg, and the same tie ribs: 2 per bay at each of z 15, 30, 45; web 8.30 cm3). Not part of the lid: `replaces` is empty; its brep in `fdm/out/brep/` overlaps the dome on purpose (the lead's integration must skip it, as it skips the trimmed seat ring). |
| Print position | As the dome (foot on the bed), centred. 107 x 90 x 70.2; slicer 177 min, 34 g (ruling 8 guessed about 1 h: the 70 mm height sets the time). Brim 5 mm. |
| What it must show | The web comes out by hand and pliers (twist along the ring, pull straight out) without force on the dome; the underside over the web is clean enough (no web left on the land round the hole); the stair's edges (r 78.5 to 104) are not curled up by more than about 0.3 mm (est.). If one of these fails: stop and report before printing the dome. |

## Interfaces I changed

1. Dome hole (rim adapts, hubnut is master): hole dia 90.4 (r4 glass 92.0) so that it centres the r4 collar dia 90.0 without G6; lands on r4 cones; hub, nut and their heights unchanged.
2. Rim joint (inside my package): clamp plane z -61.40 (r4 -61.32): the top ring's seen face is 0.08 lower. Channel walls 0.9, channel 5.9, bosses 5.1 x 7.3, pad top z -68.6. Bay's clockwise round end centred 0.70 before each screw axis (r4 1.10): the twist stop is at the holes' place (r4: 0.40 past). Boss holes dia 2.8 blind, floor z -61.80 (2.4 under the seen face).
3. Seat ring underside now at the seat plane z -73.0 (was S1's underside): the pan sees the same height.
4. Nothing else of r4 that another package uses was changed. The dome's outside is the glass's: the cart package (nozzle ring rests, cap) keeps its r4 numbers. The web is inside the dome only while it prints.

## Assembly: what the founder does differently from BUILD.md

1. Before the dome: print M-D01_dome-test-slice (about 3 h: slicer 177 min) and take its web out with flat pliers (twist a little along the ring, then pull straight out). The web must come out by hand and pliers and the underside must be clean enough; the stair's edges must not curl up. If not: stop and report. Then print the dome.
2. Dome: cut the brim off the foot and run a knife round the foot's lower outer edge; the foot must drop into the seat ring without force. Take the web out as the slice's (six pieces, a tab each, flat pliers: twist a little along the ring, then pull straight out; never rock, never lever on the land round the hole).
3. Step 10 (top ring arrival check) and step 11 (dry fit with screws) are replaced by a check WITHOUT screws: top ring face down on a towel; lower the seat ring onto it, walls down; turn the seat ring clockwise until it stops. Press it down by hand: printer paper does not enter the joint all round. Look through three screw holes from below with the torch: the boss's hole is in the middle of the seat ring's hole. Then step 12 (tape mark), lift the rings apart. No screw goes into a boss before step 18: each plastic thread is cut ONCE.
4. Steps 13 and 14: cut no pan seal, no seat gasket, no hub gasket, no nut gasket, no band, no edge tube, no spring ring.
5. Step 15: no seat gasket and no edge tube. Put the printed dome on the seat ring's web: its foot drops inside the wall.
6. Steps 16 and 17: as BUILD.md; at the stop the holes line up ("the thread is in the middle" holds: the hole is in the middle).
7. Steps 18 and 19: no grease. Turn each screw in until the head sits and the screw stops turning easily, then stop (ruling 74). No extra part-turn: a plastic thread strips if you go on. Check the 12 screws again the next day; if one has gone slack, turn it until its head sits again, then stop.
8. Steps 21 to 23 (pan seal) are left out.
9. Step 24: hub straight onto the dome's land, no spring ring, no gasket.
10. Step 25: no band and no nut gasket on the nut.
11. Step 26: tighten the nut by hand only, firm, not with a pull on the key: the land is PLA.
12. Tools: flat pliers and a flat blade (web removal; ruling 20).

## Not checked / open for the lead

1. No part was printed. Pull force of the web pieces, sag over the notches, curl of the stair: the test slice shows them.
2. Rim screws: ruling 74 replaces ruling 7's "then one eighth of a turn": "until the head sits and the screw stops turning easily, then stop" (assembly line 7 and the rings' notes). RIM-P20 (0.10 N m, est.: 6.8 MPa against 8) is the estimate for that feel; not measured.
3. Ruling 20's "teeth 1.0 long, 1.5 apart" read as 1.5 pitch (teeth 1.05, notches 0.45 to 0.52). A wider notch (1.5) makes the dome over it hang in the same place for 3 layers (printcheck "slope"), as the 1.0 sector cuts of my first try did (143 slope faults); 0.45 notches are within the 45 deg rule of the teeth either side.
4. Ruling 21 (no layer with two empty layers under it): under the dome's sloped underside a flat 0.5 ring top is one empty layer under the dome at the ring's lower edge; at its higher edge the dome's next layer starts over two empty layers. Counted ring by ring by the first dome layer above each ring top (the print audit's method, A-print-6, ruling 86): **2,200 mm2 of dome over one empty layer and 1,460 mm2 over two in the dome (366 and 243 a piece); 181 and 125 mm2 in the slice.** Most of it is the nut's clamp land (r under 70.5), which prints as fine steps over the rings. My rows RIM-P25 / P25b count only dome area that is new in its layer (1,623 / 175 mm2 in the dome, 134 / 17.0 in the slice) and so read lower: they are kept as information, the audit's numbers are the ones to use. Accepted as it prints (ruling 86); the test slice is the gate ("the underside is clean and flat enough for the nut's ring"). Rings cannot follow the slope inside one 0.5 line.
5. Engaged thread 5.18 is under the rule's 6: the screw length is fixed by BUILD.md (M3 x 8). A 10 mm screw would hit the top ring's seen face.
6. Shrinkage of a 288 mm dome against a 329 mm ring printed separately (0.2 locating gap): not checked. The dome as a shell under load: not computed. The trimmed seat ring on a real pan: not checked.
7. No whole-lid check was run (lead's work). The test slice and the trimmed seat ring are alternatives / proof pieces in `rim_parts.json`; integration must not put them in the lid.

## For the hubnut package

1. The dome clamps between your r4 faces: hub flange cone r 50.2 to 54.0 (land r 50.4 to 53.7), nut top cone (land from the hole to r 70.5), collar face r 45.0 (hole r 45.2). If you move any of them, the dome must follow: tell me the new (r, z) lines.
2. The hub's spring groove (r 45.8 to 50.2) stays empty over the dome. The clamp stack is the r4 one (3.0 glass + 1.5 + 0.75 of land), so the thread engagement is r4's.

## For the cart package

1. The dome's outside is the glass's (sphere R 172 about z -165.735) everywhere outside r 53.7; the hole is dia 90.4 (r4 92.0 / 93.6). Nothing of the dome stands above the sphere outside the hub's footprint.

## Findings of the check and the lead's rulings: what was done

| Finding / ruling | What was done | Measured after |
|---|---|---|
| C-rim-1 MAJOR, ruling 22 (holes coaxial at the stop) | Bay's clockwise round end centred 0.70 before the axis (was 1.10) in `build_seat_ring()`; stop web 2.9 | RIM-P14f: last free position 0.00 (limit 0.00 +0.05/-0.10); P14a-e 0 overlap |
| C-rim-2 MAJOR (pre-run hits the floor) | Pre-run dropped (assembly line 3); hole floor moved 0.4 deeper (ruling 22) | RIM-P17: floor 1.02 past the tip with the head seated |
| C-rim-3 MAJOR (web tops off the grid, welds, 0.04 to the riser) | Ring tops on the 0.2 grid, one empty layer under the lowest dome layer over the ring, 0.3 in plan to any dome in the ring's layers; pitch 1.240 so the outer ring is 0.30 inside the riser | RIM-P24: 0.000 mm2 of dome printed right on the web (was 70 mm2; strips under 0.03 wide ignored as printcheck does: the full run counted 1.02 mm2 as one full circle at print z 62.4 (centroid on the axis), about 0.003 wide (est. from 1.02 mm2 over a circle of r about 55): a facet sliver); P26 least plan gap 0.543 (was 0.042) |
| C-rim-4 MAJOR (ring-shaped shelf bridges 46 to 56 mm), ruling 19 | Flat shelves replaced by 45 deg gable sheets (no bridge) | slicecheck (PrusaSlicer, G-code): longest free bridge line 0.0 mm on the dome and on the slice; printcheck worst bridge 1.5 (dome), 3.8 (slice) |
| C-rim-5 MAJOR (web does not pull out), ruling 20 | Web cut into 6 pieces with a tab each; toothed ring tops; removal text with flat pliers; pliers and blade on the tool list (lead: BUILD_PROTO) | RIM-P27: 6 pieces; face per piece about 650 mm2 (est.) |
| C-rim-6 MAJOR, ruling 7 | Holes dia 2.8; RIM-P15 to the ruling's 1.15; assembly text "head seated, then one eighth" (replaced by ruling 74: see the follow-up) | RIM-P15: wall 1.150 |
| C-rim-7 MAJOR, ruling 8 | New file M-D01_dome-test-slice (30 deg with its web) and assembly line 1 | printcheck and slicecheck ok: 169 min, 34 g; RIM-P24 0.000, P26 0.549, one web piece (P27) |
| C-rim-8 MINOR (thread formed three times, "firm push") | No dry run with screws (line 3); "firm push" sentence excluded for rim screws (line 7); lead to remove it from BUILD_PROTO | Thread formed once. Torque at 1/8 turn: open item 2 |
| C-rim-9 MINOR (stair at the edge) | No model change; the test slice shows it | - |
| C-rim-10 MINOR (brim on the foot) | Part note and assembly line 2: cut the brim off, knife round the foot's lower edge | - |
| C-rim-11 MINOR (trimmed ring) | Note: for a 320 bed with no margin; pans up to 318 | - |
| Ruling 21 (supports on the grid, layer-by-layer proof) | Ring tops, sheet apexes, foot strips and tabs on the 0.2 grid; rows RIM-P24 to P26 count it layer by layer on the STL | RIM-P25 1,626 mm2 of dome over one empty layer; P25b 172 mm2 over two (open item 4); P26 least plan gap 0.543 |

## Follow-up of 2 December (rulings 74, 81, 86; findings A-print-1, -6, -7)

| Change | Measured after |
|---|---|
| Web walls tied (ruling 81, A-print-1): radial ribs 0.8 thick, corbels 45 deg out of both walls, full bar 1.0 under a flat top at print z 15.0, 30.0 and 45.0, every 15 deg at 7.5 + 15k, all bays (360 ribs in the dome, 5.1 cm3). Chosen over lower gable sheets (about +10 cm3 a level: the web would pass the 100 cm3 row) and over 1.0 bed walls (about +58 cm3, est.); the ribs keep the pieces separate (7.5 deg clear of the cuts) and print without bridge | supcheck: dome and slice ok, every piece untied 14.0 mm (was 51 to 58), plan gap 0.543 / 0.549, part on a piece 0.36 / 0.03 mm2, foot on part 0; printcheck ok (bridge 0.4 / 0.3, ledge 0.60 bracket); RIM-P23 web 98.35 cm3 (was 93.80, limit 100) |
| Test slice: the same ribs (2 per bay and level) | 177 min, 34.4 g (was 169 min, 33.9 g); web 8.30 cm3 |
| Removal text (dome and slice `remove`, hand-over): "rock and pull" no longer holds for stiff pieces: "twist a little along the ring to break it free, then pull straight out along the dome's axis; do not rock" | text only; pull force not measured (the slice shows it) |
| Print time (A-print-7): dome 1928 min (32.1 h), 410.4 g as sliced now (was 1812 min, 404 g); over ruling 8's 27.6 h | slicecheck, PrusaSlicer default speeds |
| Open item 4 (ruling 86, A-print-6): 2,200 / 1,460 mm2 (dome), 181 / 125 mm2 (slice) over one / two empty layers | the audit's numbers, not re-measured with its method after the ribs (the ribs stand 8 mm or more under the dome; my own rows changed by under 4 mm2) |
| Rim screws (ruling 74): "until the head sits and the screw stops turning easily, then stop"; next day "until its head sits again, then stop": assembly line 7, open item 2, and the notes of the top ring and both seat rings | rings' notes refreshed in the kept rows by `--keep` (geometry and files of the rings not rebuilt) |
| `--keep` option in `pkg_rim.py` (as the cart and top packages) | rim_parts.json 5 parts 0 FAILED; report 38 rows 0 FAILED |
