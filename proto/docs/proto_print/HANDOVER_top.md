# Hand-over: package "top" (printed test version)

P-top model, 2 December 2026. Module `proto/cad/p1/fdm/pkg_top.py`. Commands:

    python3 fdm/pkg_top.py                          parts, files, printcheck, slicer, then the check rows (appended to fdm/out/top_report.txt)
    python3 fdm/pkg_top.py --only M-T02 --fast      one part, slicer off
    python3 fdm/pkg_top.py --checksonly             the check rows only

The r4 builders are called after a few r4 parameters are overridden in this process only (`override_r4`): hat post tops 30.5,
motor screw passes dia 2.5, fan board z 30.5 to 31.5, neck blocks down to the trench floor. The lower drum was designed to as its hand-over
says ("For the top package"); nothing of the joint face changes.

STATUS AT HAND-OVER: see "Results" and "Not checked / open for the lead" at the end. Parts not proven are marked there.

## Parts

### M-T02 motor hat
| | |
|---|---|
| Differs from r4, why | PLA. Motor screw passes dia 2.5 (M2 pass rule; r4 2.2). The fan board's three M3 x 5 cut their thread in dia 2.7 holes through post and flange (r4 tapped M3). Post tops z 30.5 (r4 30.6) so that the seat (z 28.3) and the post tops lie on the 0.2 grid from the bed face z 25.5. Thermal pad left out: the board's copper ring is 0.25 over the boss top, no contact. 0.4 x 45 at the flange's and the pocket's bed edges. |
| Print position | Right way up: flange underside z 25.5 on the bed (bed contact 1808 mm2). Boss top, post tops and countersinks are top layers. |
| Designed support | One web in the motor pocket (fins 0.5, 1.5 pitch under the motor seat because it is a functional face, 2.5 the other way, toothed tops 0.2 under the seat; full rings round the centre hole and the four screw holes). It carries a round tab that stands up through the centre hole dia 7. Removal: press the tab from the top; the web drops out of the pocket. |
| Fits | Motor bell (worst dia 26.6) in the pocket dia 27.6: 0.5 a side. Flange dia 51.8 in the drum top's opening dia 52.4: 0.3 a side, three crush ribs 0.8 wide, 0.15 into the flange, 30 deg lead-in. Key 3.0 in notch 3.8: 0.4 a side. Post holes dia 2.7 x 5.0 for M3 x 5 (3.5 engaged). Motor screws M2 x 4 countersunk, heads flush. |

### M-FW02 fan wheel (absorbs M-FW03 hub cup and M-FW05 clamp ring)
| | |
|---|---|
| Differs from r4, why | One printed piece: wheel, hub ring, cup and clamp in one. The r4 three-piece build needs M2 threads in a 1.5 thick cup flange (the rule asks for 5 of depth) and a pressed dia 1.50 bore: neither holds in PLA. The two M2 x 3 countersunk screws through the cup floor into the bell face carry the torque and centre the wheel (bore dia 2.1, free round the 1.5 shaft stub). Back plate top z 24.0 (r4 24.1, plate 0.9) so the bell seat is on the grid; recess 0.4 deep (r4 0.3). Blades behind the lip run in to the lip's inner face; shroud's inner face flat at z 14.6 (r4 a 0.2 cone). Balance by symmetry (11 blades, 6 vents, 2 screws). |
| Print position | Upside down: back plate and hub disc on the bed (4687 mm2). |
| Designed support | (1) a small web in the cup under the bell seat (fins 1.5 pitch, functional face) with a grip bar; (2) a web in each of the eleven bays under the shroud, standing on the back plate's inner face with one empty layer (ruling 14) on a 0.6 foot. |
| Fits | Bell (worst dia 26.6) in the cup dia 28.0: 0.7 a side. See the check rows for the clearances to the hat, the drum top and the lower drum. |

### M-T01 drum top
| | |
|---|---|
| Differs from r4, why | PLA. Printed right way up on its column ends: crown, neck and LOCK are top layers. The hollow over the seam lip (r 55.9 to 59.0) is filled, so no support is trapped there. M3 insert holes dia 4.1 x 5.8 with 0.5 x 45 lead-ins in the four column ends (z 17.0 to 22.8) and the neck's four blocks (z 37.0 to 31.2); the four blocks are solid down to the trench floor z 27.6 (r4: they bridge the trench from z 30.8; in FDM that bridge has free ends). Three PLA crush ribs and a key with a 45 deg underside replace r4's ribs and key in the opening. Pilasters raised to z 30.3: the hard stop 0.2 under the fan board where the four sponge pads were (pads BP-42 left out). Neck top z 37.0, r 35.2, holes at (+-16.0, +-26.5), trench and wire way as r4. |
| Print position | Right way up, column ends z 17.0 on the bed. What holds it on the bed: the four column ends only (4 x 42 mm2 est.); the part rests on its web (not bonded) once the skin starts. Clean bed and glue stick. |
| Designed support | A web of fins 0.5 at 2.5 x 2.5, toothed tops one layer under the skin, following the seam roof's 30 deg slope in 0.2 steps, cut into twelve 30 deg sectors with an edge fin along each cut and a grip bar 1.2 x 3 on the bed in each. Four small combs under the pilasters (their undersides are the hat's stop: 1.5 pitch). Removal: lift the part off the bed, turn it over, lift each sector out by its grip bar with flat pliers, then the four combs. |
| Fits | Neck top as r4 (the head package's master face). Column ends z 17.0 on the lower drum's stubs as the drum hand-over says; insert holes 4.1 x 5.8 as the drum hand-over expects. |

## Interfaces I changed
- Drum top to the head: none. Neck top z 37.0, r 35.2, insert holes at (+-16.0, +-26.5) now dia 4.1 x 5.8 (the rule's insert hole), flush inserts as r4.
- Drum halves: none (column ends z 17.0, insert holes 4.1 x 5.8 as the drum hand-over expects).
- Fan board on the hat: the board's underside is z 30.5 (r4 30.6), 0.1 lower; pilasters are a hard stop 0.2 under it.
- Fan wheel: the cup and clamp ring are no separate parts; the wheel's back plate top is z 24.0 (0.1 lower).

## Assembly: what the founder does differently from BUILD.md
1. The hub cup and the clamp ring are part of the printed wheel: skip their steps; the three clamp screws are not used.
2. Screw the motor to the hat with the four M2 x 4 countersunk screws until the heads sit flush, then stop.
3. Put the wheel's cup over the motor bell from below and drive the two M2 x 3 countersunk screws through the cup floor into the bell face, through the wheel's eye; until the heads sit, then stop. Turn the wheel by hand: it must run true and touch nothing.
4. Press the hat (with motor and wheel) into the drum top's opening from below, key into notch, until the flange stops on the pilasters.
5. No thermal pad, no sponge pads. Fan board screws M3 x 5 with washers: they cut their thread in the posts; until the head sits, then one eighth of a turn.
6. Set the eight M3 inserts in the drum top (four column ends, four neck top) flush with the soldering iron before anything is fitted.
7. Run the fan at the highest speed ten minutes at most, then let it cool: PLA softens at 55 C.

## For the head package
Neck top z 37.0 flat, r 35.2, inserts flush at (+-16.0, +-26.5); trench r 28.0 to 33.0 and the neck between r 29.5 and 33.7 from 170 to 222 deg nothing above z 37.0 (as r4).

## Results
(filled in at the end of the run)

## Not checked / open for the lead
(filled in at the end)
