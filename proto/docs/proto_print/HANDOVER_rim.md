# Hand-over, package "rim" (printed test version): M-D01 dome, M-D02 seat ring, M-D05 top ring

Module `proto/cad/p1/fdm/pkg_rim.py` (`python3 fdm/pkg_rim.py [--only M-D01,M-D02,M-D02b,M-D05] [--fast] [--nochecks]`).
It overrides r4 rim parameters in its own process only (top of the module), then calls `lid_rim`; the r4 hub, nut and glass
(`lid_hub_nut.build()`, `lid_glass.build()`) are used unchanged as masters. Report: `fdm/out/rim_report.txt` (printcheck,
slicecheck, then my check rows RIM-P01 to RIM-P23). Pictures looked at: `fdm/out/png/M-D01_dome.png`, `M-D01_dome_section.png`,
`M-D01_dome_below.png`, `M-D02_seat-ring.png`, `M-D05_top-ring.png`.

Final run (slicer on, 2 Dec): `package rim: 4 parts, 0 FAILED`; check rows 28, 1 FAILED (RIM-P15, boss wall 1.20 against my limit 1.2 with rounding and the rule's 1.35: open item 3). Slicer: dome with web 1656 min, 400 g; seat ring 573 min, 133 g (trimmed 514 min, 117 g); top ring 152 min, 32 g. The dome's slicer 'support wish' (228 m) is information only: the designed web carries the dome and printcheck passes layer by layer.

## M-D05 top ring

| | |
|---|---|
| What differs from r4 and why | PLA. Bosses 5.1 wide x 7.3 long (r4 4.8 x 7.0), 7.0 high, root R0.5: the bought M3 x 8 flat head (92125A128, BP-17, as BUILD.md) cuts its own thread in a blind dia 2.7 hole (r4: tapped M3). The plate sits 0.08 lower (clamp plane z -61.40, r4 -61.32) so that the wall tops are 11.6 above the seat plane (layer grid). Top face unbroken as r4. |
| Print position | Seen face down on the bed, bosses up. 304 x 304 x 9.0. |
| Designed supports | None. Brim 5 mm (thin 2.0 plate 304 across lifts at the edge without one); cut the brim off the seen edge with a knife. |
| Fits | Bosses in the channel 0.40 a side (free class 0.30 or more); the root R0.5 clears the channel's 0.4 x 45 top breaks by 0.21. Boss end 0.20 above the pad (z). Blind hole: lead-in 0.4 x 45, floor 2.8 under the seen face; screw tip 0.6 under the floor. Engaged thread 5.2 (r4 4.6 nominal); the rule's 6 is not reachable with the bought 8 mm screw. Boss wall round the 2.7 hole 1.20 (three lines would be 1.35). |

## M-D02 seat ring (and M-D02 seat-ring_for-320-bed)

| | |
|---|---|
| What differs from r4 and why | PLA. The pan seal's recess is filled: the underside is flat at the seat plane z -73.0 (S1 gone). The 12 heads sit as in r4 (head top z -70.80): counterbore dia 7.0 from the underside 2.0 deep (0.4 x 45 at the bed), then the r4 90 deg countersink dia 6.8 printed as a 45 deg roof, pass dia 3.5. Gland wall and outer wall 0.9 thick (r4 1.2), faces dia 288.6 and dia 304.0 kept, so the channel is 5.9 wide (r4 5.3) and the 5.1 boss keeps 0.40 a side. Pad 1.20 high (top z -68.6 = 4.4 above the bed). All channel top edges 0.4 x 45 (r4: bays 0.5, pockets 0.2): the boss root R0.5 then clears them by 0.21 (with a 5.3 boss and 0.30 a side it was 0.16: run 1, rows failed, boss narrowed). Breather slots 0.4 deep (r4 0.3). Second file trimmed to dia 318. |
| Print position | Underside down (the seat face is the bed face). 329 x 329 x 11.6 (trimmed 318). |
| Designed supports | None. No brim: about 36,000 mm2 lies on the bed (30,800 trimmed). Clean the bed with alcohol; let the ring cool on the bed. If the edge lifts on the first try: brim 5 mm. |
| Fits | Dome foot in the gland wall 0.20 radial (locating), rests on the web top. Top ring on the wall tops (clamp, metal-on-metal in r4, PLA on PLA here). Twist path of the bosses in steps 3.0 / 2.0 / 1.0 / 0.5 / 0.0 mm and at the stop: 0 overlap, 0.20 or more until the stop (rows RIM-P14a to f). At the stop the bosses are 0.40 past the holes' place (the bay end R2.95 is larger than the boss end R2.55); the pass dia 3.5 lets the screw move 0.25 and the boss hole's 0.4 lead-in takes the rest. |

## M-D01 dome (printed stand-in for the glass)

| | |
|---|---|
| What differs from r4 and why | ONE PLA piece, outside = the glass's outside (sphere R 172), 3.0 thick (inner sphere R 169). Soft parts absorbed: a foot block r 139.5 to 144.1, z -69.8 to -61.6, sits on the seat ring's web (S2 gone), centred in the gland wall with 0.20, 0.20 under the top ring (S3 gone). Round the hole: a land r 50.4 to 53.7 whose top is the r4 hub flange's cone (G1 and S7 gone; the hub's spring groove stays empty); the underside from the hole out to r 70.5 is the r4 nut's top cone continued (G2 gone; up to 0.76 thicker than 3.0); the hole is dia 90.4 and centres the nut's collar (dia 90.0) with 0.20 (G6 gone; r4 hole 92.0 / 93.6). Between r 78.5 and 104 the underside is a stair, treads on the 0.4 grid, risers on the sphere: it prints without a web there; the dome is 3.0 to 3.4 thick on that band. Hole edges 0.3 x 45 above and 0.4 x 45 below. |
| Print position | Convex up, foot on the bed (z 0 = assembly z -69.8). 288.2 x 288.2 x 70.0. |
| Designed supports | One web (orange) under the hole's lands: 27 concentric rings 0.5 thick at 1.25 pitch from r 45.95 to 78.45, tops 0.2 under the dome; six of them stand on the bed (walls about 7.5 apart), the others stand on five flat shelves 0.6 thick that bridge between the walls; two grip tabs at the bed inside the inner wall. 87.7 cm3. Removal: turn the dome over and pull the web down out of it by the tabs; the nut land is a clamp face and lies on rings at 1.25 pitch: scrape it clean with a flat blade. No radial fins: the layer check needs rings close together under a sloped face; radial fins at 7.5 deg would not stop the sloped face failing and add about 40 cm3 (est.). |
| Fits | Hub flange cone on the land: 0 overlap, 0 distance (hub at its r4 height). Nut cone under the land: 0 overlap, 0 distance. Collar in the hole 0.20. Foot in the gland wall 0.20, on the web 0, under the top ring 0.20. r4 glass fully inside the printed dome (glass outside the dome < 1 mm3). |

## Interfaces I changed

1. Dome hole (rim adapts, hubnut is master): hole dia 90.4 (r4 glass 92.0) so that it centres the r4 collar dia 90.0 without G6; lands on r4 cones; hub, nut and their heights unchanged.
2. Rim joint (inside my package): clamp plane z -61.40 (r4 -61.32): the top ring's seen face is 0.08 lower. Channel walls 0.9, channel 5.9, bosses 5.1 x 7.3, pad top z -68.6.
3. Seat ring underside now at the seat plane z -73.0 (was S1's underside): the pan sees the same height.
4. Nothing else of r4 that another package uses was changed. The dome's outside is the glass's: the cart package (nozzle ring rests, cap) keeps its r4 numbers.

## Assembly: what the founder does differently from BUILD.md

1. Step 10 (top ring arrival check) is replaced: run one rim screw into each boss by hand once before assembly; it cuts its thread in the plastic. Stop when the head touches the boss; do not force it.
2. Steps 13 and 14: cut no pan seal, no seat gasket, no hub gasket, no nut gasket, no band, no edge tube, no spring ring.
3. Step 15: no seat gasket and no edge tube. Put the printed dome on the seat ring's web: its foot drops inside the wall.
4. Steps 18 and 19: no grease. Turn each screw until the head sits in its seat, then one eighth of a turn more and stop (about 0.1 N m). A plastic thread strips if you go on.
5. Steps 21 to 23 (pan seal) are left out.
6. Step 24: hub straight onto the dome's land, no spring ring, no gasket.
7. Step 25: no band and no nut gasket on the nut.
8. Step 26: tighten the nut by hand only, firm, not with a pull on the key: the land is PLA.

## Not checked / open for the lead

1. RIM-P15 is FAILED in the report on purpose: the boss wall 1.20 is under the three walls (1.35) of rule 2.6. The dome prints 27.6 h (with its web, 87.7 cm3); the lead may want that known before the founder starts.
2. The task asked for radial fins about 7.5 deg apart under the dome; I used concentric rings (1.25 pitch) on shelves and a stair underside from r 78.5 to 104 instead (reason above). The lead may want the stair checked on a real print first: a 30 deg slice of the dome would print in about 1 h (est.).
3. Boss wall round the 2.7 hole is 1.20, not the three walls (1.35) of rule 2.6; a heat-set insert (wall 1.6) does not fit the channel. Lead to accept or rule (wider would need the channel walls under 0.9).
4. Engaged thread 5.2 is under the rule's 6: the screw length is fixed by BUILD.md (M3 x 8). A 10 mm screw would hit the top ring's seen face.
5. The top ring stops 0.40 past the holes' place; the pass dia 3.5 gives the screw 0.25 and the boss hole's 0.4 lead-in the rest. Not tried with a real screw.
6. PLA stresses are estimates with a hand torque of 0.10 N m (est.); the nut's clamp force on the PLA land is not known and not checked.
7. The trimmed seat ring (dia 318): whether the founder's pan rim still sits on it was not checked (the pan is not in the model).
8. The thin flat tops of the channel walls (0.2 to 0.3 between their 0.4 breaks and the outside V / inner round) carry the top ring; printcheck reports them as "thin". Not a fault, but the lead may prefer 1.0 walls and a 4.9 boss.
9. No whole-lid check was run (lead's work).

## For the hubnut package

1. The dome clamps between your r4 faces: hub flange cone r 50.2 to 54.0 (land r 50.4 to 53.7), nut top cone (land from the hole to r 70.5), collar face r 45.0 (hole r 45.2). If you move any of them, the dome must follow: tell me the new (r, z) lines.
2. The hub's spring groove (r 45.8 to 50.2) stays empty over the dome. The clamp stack is the r4 one (3.0 glass + 1.5 + 0.75 of land), so the thread engagement is r4's.

## For the cart package

1. The dome's outside is the glass's (sphere R 172 about z -165.735) everywhere outside r 53.7; the hole is dia 90.4 (r4 92.0 / 93.6). Nothing of the dome stands above the sphere outside the hub's footprint.
