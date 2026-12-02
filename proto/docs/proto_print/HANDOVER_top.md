# Hand-over: package "top" (printed test version)

P-top model 2 December 2026, corrected after CHECK_top.md and rulings 53 to 60 (P-top correct). Module `proto/cad/p1/fdm/pkg_top.py`.
Commands (ruling 38, C-top-2), both from `proto/cad/p1`:

    bash -c "ulimit -v 4500000; timeout 1500 python3 fdm/pkg_top.py --nochecks"     parts, files, printcheck, slicer (report: fdm/out/top_report.txt)
    bash -c "ulimit -v 4500000; timeout 900 python3 fdm/pkg_top.py --checksonly"    the check rows on the solids the first command wrote
                                                                                     (fdm/out/brep), no rebuild; appended to the report and
                                                                                     written alone to fdm/out/top_checks.txt
    python3 fdm/pkg_top.py --only M-FW02 --fast                                      one part, slicer off (iteration)
    python3 fdm/pkg_top.py --only M-T01 --below                                      extra picture from below (fdm/out/png/top/)

The r4 builders are called after a few r4 parameters are overridden in this process only (`override_r4`): hat post tops 30.5,
motor screw passes dia 2.5, fan board z 30.5 to 31.5, neck blocks down to the trench floor. The lower drum was designed to as its
hand-over says ("For the top package"); nothing of the joint face changes.

## Parts

### M-T02 motor hat (unchanged in this correction)
| | |
|---|---|
| Differs from r4, why | PLA. Motor screw passes dia 2.5 (M2 pass rule; r4 2.2). The fan board's three M3 x 5 cut their thread in dia 2.7 holes through post and flange (r4 tapped M3). Post tops z 30.5 (r4 30.6) so that the seat (z 28.3) and the post tops lie on the 0.2 grid from the bed face z 25.5. Thermal pad left out: the board's copper ring is 0.25 over the boss top, no contact. 0.4 x 45 at the flange's and the pocket's bed edges. |
| Print position | Right way up: flange underside z 25.5 on the bed. Part's own first layer 1414 mm2 (row T-B02; the report's "bed" adds the web's foot). Boss top, post tops and countersinks are top layers. |
| Designed support | One web in the motor pocket (fins 0.5, 1.5 pitch under the motor seat because it is a functional face, 2.5 the other way, toothed tops 0.2 under the seat; full rings round the centre hole and the four screw holes). Removal: press the round tab in the centre hole dia 7 from the top; the web drops out of the pocket. |
| Fits | Motor bell (worst dia 26.6) in the pocket dia 27.6: 0.50 a side (T-M02). Flange dia 51.8 in the drum top's opening dia 52.42: 0.31 a side (T-F01), three crush ribs 0.8 wide, 0.15 into the flange (T-F02), 30 deg lead-in. Key 3.0 in notch 3.8: 0.4 a side. Post holes dia 2.7 x 5.0 for M3 x 5 (3.5 engaged; wall 1.90 measured, T-S05). Motor screws M2 x 4 countersunk, heads flush. |

### M-FW02 fan wheel (absorbs M-FW03 hub cup and M-FW05 clamp ring) and M-FW02b fan shroud (ruling 53)
| | |
|---|---|
| Differs from r4, why | Two printed pieces instead of r4's wheel (one MJF piece) + cup + clamp ring. **M-FW02**: back plate, hub disc, cup and the eleven blades in one; each blade's foot (z 14.6) carries a tenon (the blade's own outline, 1.2 thick, r 31.5 to 38.5, 15.0 mm2, 1.2 deep to its tip at z 13.40). **M-FW02b**: the r4 shroud ring (lip and bellmouth trim as r4, inner face flat at z 14.6, r4 a 0.2 cone) with eleven slots (tenon + 0.20 a side) and a staking pocket in its outer face (tenon + 0.60 a side, floor z 14.0). The cup grips the bell's outside with six crush ribs (ruling 59; r4 centred the cup on the shaft in an H7 bore, which PLA cannot hold); the two M2 x 3 countersunk screws (countersinks dia 4.4 x 90 deg) only hold it down; bore dia 2.1, free round the dia 1.5 shaft stub. Back plate z 23.0 to 24.0 (r4 23.1 to 24.1), recess 0.4 deep (r4 0.3): on the 0.2 grid. Balance by symmetry (11 blades and tenons, 6 vents, 6 ribs, 2 screws). |
| Print position | Wheel: on its back plate (z 24.0 on the bed), tenons up; own first layer 4401 mm2. Shroud: flat, inner face (z 14.6) on the bed, pockets up; own first layer 2043 mm2; no support. |
| Designed support | Wheel: one small web in the cup under the bell seat (the seat is a ceiling dia 28 in this print position; fins 0.5 at 1.5 pitch, toothed tops 0.2 under the seat, a whole ring fin round each of the six vents and round the recess, notches 0.3 clear of the six bell ribs, a grip bar 1.2 x 3 across it). Removal: pull the web out of the cup by its bar with flat pliers, straight out of the cup's mouth (it slides past the ribs). The bay webs of the one-piece wheel are gone (C-top-6). **Ruling 53 says "no support at all"; the cup floor still needs this one web** (see "Open for the lead" 1). |
| Fits | Bell (worst dia 26.6) in the cup dia 28.0: 0.70 a side between the ribs (T-M05); six ribs 0.8 wide, tip r 13.20: 0.10 into the bell's side (T-M07), 30 deg lead-in at the cup's mouth, 3.72 mm3 of rib in the bell in all (T-M04). Tenon in slot 0.19 to 0.20 a side away from the ribs (T-T02); three crush ribs a slot (two on one flank, one on the other), 0.15 into the tenon over the shroud's print layer z 0.4 to 0.6 only, the layer 0.2 to 0.4 at 0.03 (lead-in), the entry layer 0 to 0.2 without rib (the slot's straight part is only 0.6 long: the shroud is 1.0 to 1.2 thick and the pocket takes the rest); 1.52 mm3 of rib in all (T-T01). Staking: tip under the pocket floor 9.0 mm3 per tenon, pocket and slot room under the outer face 17.2 mm3 (T-T04): the melted tip fits with room to spare, nothing proud. Before staking the tips stand 0.02 (r 31.5) to 0.17 (r 38.5) proud of the shroud's outer face. Cup screws: countersink r 2.14 at the face (T-M06), the dia 3.8 head seats on the cone. |

### M-T01 drum top
| | |
|---|---|
| Differs from r4, why | PLA. Printed right way up on its column ends: crown, neck and LOCK are top layers. The hollow over the seam lip (r 55.9 to 59.0) is filled, so no support is trapped there. M3 insert holes dia 4.1 x 5.8 with 0.5 x 45 lead-ins in the four column ends (z 17.0 to 22.8) and the neck's four blocks (z 37.0 to 31.2); the four blocks are solid down to the trench floor (r4: they bridge the trench from z 30.8; in FDM that bridge has free ends). Three PLA crush ribs and a key with a 45 deg underside replace r4's ribs and key in the opening. Pilasters raised to z 30.3 (0.2 under the fan board, the hard stop where the four sponge pads BP-42 were); the pilasters' inner face is r 24.5 from z 28.4 up (r4 r 24.2; the r4 part's top corner was 0.25 from the board's parts with the board 0.1 lower): 0.40 from the board's underside parts (T-F09). Neck top z 37.0, r 35.2, holes at (+-16.0, +-26.5), trench and wire way as r4. The neck blocks' R0.5 rounds are refused by the kernel (blocks down to the floor): left sharp, inside the trench, not loaded. |
| Print position | Right way up, column ends z 17.0 on the bed. Four one-layer bed ears (0.2 thick, dia 16, ruling 55) round the column ends, each 0.03 off the column's 0.3 x 45 end chamfer (a separate closed body in the STL, joined by the slicer's closing radius in the first layer). Own first layer: column ends 126 + ears 602 = 728 mm2 (T-B01; aim 600). Clean bed, glue stick. |
| Designed support | Twelve 30 deg web sectors on the bed: fins 0.5 at 2.5 x 2.5, toothed tops one empty layer under the skin, following the face in 0.2 steps (one empty layer as the slicer cuts it: C-top-7 a); a solid stair under the 30 deg seam roof (ruling 54); an edge fin along each cut and a grip bar 1.2 x 3 on the bed in each; whole ring fins (no teeth) round the opening's edge, round each column at 0.35 from it (C-top-7 b), just outside each radius where a new layer of the skin begins (r 40.8 and 51.44: the ledges of C-top-1), plain ring fins at r 34, 44, 48 and 54 and a plain radial fin mid-sector (every 15 deg) against long slicer bridge lines over the teeth (C-top-1). The web keeps 0.30 from the ears in the first two layers and stands on-gap over them above (ruling 14). Four combs under the pilasters (their undersides are the hat's stop: 1.5 pitch). Removal: lift the part off the bed, turn it over, cut the four ears off the column ends with a knife held flat on the column end, lift each sector out by its grip bar (flat pliers), then the four combs. |
| Fits | Neck top as r4 except the insert lead-ins (see "Interfaces I changed"). Column ends z 17.0 on the lower drum's stubs as the drum hand-over says; insert holes 4.1 x 5.8 (T-N05, T-N06). Opening and hat: see M-T02. Wheel and shroud to the drum top 1.53 (T-W01). |

## Interfaces I changed
- **Neck top (the head package's master face, I am master):** the four insert holes have a 0.5 x 45 lead-in: dia 5.1 at the neck top z 37.0 (r4 dia 4.0 hole at the face), r 2.50 at 0.05 under the face (T-N07). Only widens; the M3 inserts are set flush, so 0.55 of air shows round each insert's rim at the face. Neck top z 37.00 (T-N01), r 35.20 (T-N02), holes at (+-16.0, +-26.5), trench and the latch zone (r 29.5 to 33.7, 170 to 222 deg, above z 37.0) as r4.
- **Fan board:** its underside is z 30.5 (r4 30.6), 0.1 lower; the pilasters are a hard stop 0.2 under it; the board's rim (r 25.0) lies over 0.5 of the raised pilaster (r 24.5 to 26.0); the pilasters' inner face is r 24.5 from z 28.4 up (r4 24.2).
- **Fan:** wheel and shroud are two printed pieces; back plate top z 24.0 (0.1 lower than r4); the wheel centres on the bell's outside, not on the shaft; before staking the tenon tips stand up to 0.17 below the shroud's outer face (towards the lower drum), after staking nothing.
- **Drum halves:** none (column ends z 17.0, insert holes 4.1 x 5.8 as the drum hand-over expects; the bed ears are cut off before assembly).

## For the head package
Neck top z 37.0 flat, r 35.2; inserts flush at (+-16.0, +-26.5) in holes with a 0.5 x 45 lead-in (dia 5.1 at the face); trench r 28.0 to 33.0 and the neck between r 29.5 and 33.7 from 170 to 222 deg: nothing above z 37.0 (as r4). Fan board underside z 30.5, top z 31.5 (0.1 lower than r4).

## For the drum package and the whole-lid check
The fan as assembled is `fdm/out/brep/M-FW02_fan-wheel.brep` + `M-FW02b_fan-shroud.brep` (tenon tips not yet staked: the worst case). Least distance to the printed lower drum 1.30 over four steps of a quarter blade pitch (T-W03). The drum top's BREP has no ears (they are cut off).

## Assembly: what the founder does differently from BUILD.md (in this order)
1. Before anything else: set the eight M3 inserts in the drum top (four column ends, four neck top) flush with the soldering iron, after the four bed ears are cut off and the web is out.
2. The hub cup and the clamp ring are part of the printed wheel: skip their steps; the three clamp screws are not used. BUILD.md's "shaft into the bore" no longer holds: the wheel sits on the bell's outside, the shaft stub stays free in the dia 2.1 hole.
3. Fan: lay the wheel on its back plate, press the shroud (flat face down) onto the eleven tenons until it sits on every blade foot (a firm push with both thumbs, round the ring). Then touch each tenon tip with the soldering iron (PLA setting) and press it flat into its pocket: run a fingernail over the shroud's outer face; nothing may stand above it.
4. Press the hat into the drum top's opening from below, key into the notch, pushing on the hat's own flange until it stops on the pilasters (the three ribs make it a firm push).
5. Motor into the hat's pocket from below, leads through the slot; the four M2 x 4 countersunk screws from above through the neck's bore (the fan board is not on yet) until the heads sit flush, then stop.
6. Push the wheel's cup straight onto the motor's bell from below (the six ribs grip: firm push until the cup floor sits on the bell face); then the two M2 x 3 countersunk screws through the cup floor into the bell face until the heads sit, then stop.
7. Run-out check: spin the wheel by hand with a pencil tip held near its rim: under 0.3 mm of wobble. If more, take the two screws out, turn the wheel half a turn on the bell and try again.
8. No thermal pad, no sponge pads. Fan board screws M3 x 5 with washers cut their thread in the posts: until the head sits, then one eighth of a turn.
9. The next day: check the four motor screws and the two cup screws (they clamp PLA): if one has gone slack, turn it until the head sits, then stop.
10. Run the fan at the highest speed ten minutes at most, then let it cool: PLA softens at 55 C.

## Results (last runs, 2 December: `--nochecks` with the slicer, 24 min; then `--checksonly`, 5 min)
| Part | printcheck | slicer | supports | notes |
|---|---|---|---|---|
| M-T02 hat | ok: ledge 0.30, bridge 1.5; own first layer 1414 mm2 (1808 with the web's foot) | 36 min, 6.3 g, longest bridge line 1.9 | web 0.88 cm3 | unchanged |
| M-FW02b fan shroud | ok: no ledge, no bridge; first layer 2043 mm2 | 16 min, 2.7 g, slicer support wish 0 | none | new (ruling 53) |
| M-FW02 fan wheel | ok: ledge 0.60 (at the limit), bridge 2.1; own first layer 4401 mm2 | 104 min, 16.2 g, longest bridge line 0.0 | cup web 2.68 cm3, one piece | was 193 min with bay webs |
| M-T01 drum top | ok: ledge 0.30 (was 1.20), bridge 2.9; own first layer 728 mm2 with the ears (T-B01) | 657 min, 89.2 g, longest bridge line 9.1 (was 17.2) | 12 sectors, 4 combs, 4 ears: 35.5 cm3 | 141 min longer than before: the extra plain fins (est. most of it) |

Package: 4 parts, 0 FAILED. Own check rows: 42 rows, 0 FAILED (`fdm/out/top_checks.txt`, also at the end of `fdm/out/top_report.txt`).
Pictures looked at: `fdm/out/png/M-T02_hat.png`, `M-FW02_fan-wheel.png`, `M-FW02b_fan-shroud.png`, `M-T01_drum-top.png`; from below:
`fdm/out/png/top/M-FW02_fan-wheel_below.png` (cup web, ring fins round the vents, the six bell ribs), `M-T01_drum-top_below.png`, `M-T02_hat_below.png`.

## Not checked / open for the lead
1. **Ruling 53 says the wheel prints "with no support at all"; it cannot in this form.** On its back plate the cup's floor (the bell seat, dia 28, a functional face) is a ceiling 9.2 over the bed. It keeps one small web (2.68 cm3, one piece, pulls straight out of the cup's mouth past the six ribs). The only way without any support is a third piece (the r4 hub cup M-FW03 printed floor down, joined to the wheel). Lead to rule: accept the cup web, or ask for the third piece.
2. The shroud's slots are only 0.6 long in their straight part (shroud 1.0 to 1.2 thick, pocket floor at 0.6 from the inner face): the crush ribs are full size over one layer (0.2), with one lead-in layer. They locate the shroud before staking; the staked tips hold it. The feel of the press and of the staking was not tried.
3. Bell ribs: press force and the ribs' crush with the bell's real outside not computed (est. a firm push); the bell's outside is the motor model's worst dia 26.6.
4. Not computed: dynamic balance; motor temperature in the PLA hat and cup (note: ten minutes at most).
5. The fan board 0.1 lower (z 30.5) and the raised pilasters against the head package's parts above the board: not checked (head side).
6. The drum top's bed ears are 0.03 off the column's chamfer as separate bodies; that the slicer joins them in the first layer (closing radius) is the slicer's default behaviour, not seen in a G-code here.
7. The cup web and the drum top's web: removal not tried in PLA; numbers in the tables.
8. New fastener question: none (M2 x 3 and M2 x 4 countersunk, M3 x 5, the inserts are on BUILD.md); the three clamp-ring M2 x 4 are no longer used.

## Findings of CHECK_top.md and rulings 53 to 60 -> what was done
| Finding | What was done |
|---|---|
| C-top-1 BLOCKER (not at 0 FAILED: wheel ledges 0.67 at the vents, drum top ledges 1.05 to 1.20, slicer line 17.2) | Wheel: whole ring fin 0.3 outside each of the six vents; the bay webs are gone (two-piece wheel). Drum top: whole ring fins just outside each radius where a new layer of the skin begins (found by `contour_radii` on the face: 40.8 and 51.44), plain ring fins at r 34, 44, 48 and 54 and a plain radial fin mid-sector against long bridge lines. Last run: worst ledge drum top 0.30 (was 1.20), wheel 0.60 (at the limit, passes), longest slicer bridge line 9.1 mm. Package 4 parts, 0 FAILED. |
| C-top-2 MAJOR (command does not finish in 1500 s) | Two commands (ruling 38): `--nochecks` (parts, files, printcheck, slicer: 24 min) and `--checksonly` (rows on the saved BREPs, no rebuild: 5 min). |
| C-top-3 MAJOR (bed hold 125 mm2) | Ruling 55: four ears 0.2 thick dia 16 round the column ends: own first layer 728 mm2 (T-B01). Web 0.30 from the ears in the first two layers. Cut-off line in the removal text. |
| C-top-4 MAJOR (nothing centres the wheel) | Ruling 59: six crush ribs in the cup, 0.10 into the bell's side, 30 deg lead-in (T-M04, T-M07); countersinks dia 4.4 x 90 deg (T-M06): the bore-countersink sliver is gone (they merge). Run-out check in the assembly text (line 7). Unbalance at 8000 rpm for 0.05 off centre: 0.52 N (est., T-S07). |
| C-top-5 MINOR (pilasters 0.20 from the board's parts) | Pilasters' inner face r 24.5 from z 28.4 up (the raised part and the r4 part's top corner, which my first row found at 0.25): 0.40 to the parts envelope (T-F09, rule 0.30); the board's rim still lies on 0.5 of pilaster; the hat's stop face z 27.0 unchanged (T-F04). |
| C-top-6 MINOR (bay webs' pull direction) | Falls away: no bay webs (ruling 53). |
| C-top-7 MINOR (a) teeth 0.10 to 0.15 under the skin, (b) 0.275 plan clearance, (c) solid stair | (a) The slicer cuts each layer at its mid-plane: where the face is 0.10 to 0.15 over a tooth top at z 8.0, the face is over the mid-plane 8.1, so the skin's first layer is 8.2 to 8.4 and one full layer 8.0 to 8.2 stays empty. Measured on the STL layers: at r 50.5 the face is z 8.13, the support's top layer is 7.8 to 8.0, layer 8.0 to 8.2 is empty, the skin starts 8.2. No margin: a margin of 0.02 that I tried left two empty layers in a ring band r 50.3 to 51.4, which the slicer bridged along the ring (16.2 mm, FAILED); it is out. Left as a risk: where the face is within about 0.01 (the STL tolerance) over 8.1, a band under 1 mm wide may print the skin directly on the teeth (est.). (b) Web 0.35 from the round columns. (c) Accepted by ruling 54 (sectors 223 to 231 mm2 at 0.2, each with its grip bar). |
| C-top-8 MINOR (wrong numbers, T-F08 probe, T-S05 from parameters, lead-ins not listed) | Own first layers measured (T-B01, T-B02); T-F08 probes beside the hole: 30.50; T-S05 measured on the solid (wall 1.90, post + flange 5.00); lead-ins listed under "Interfaces I changed" with a row (T-N07). |
| C-top-9 MINOR (assembly order, next-day check, BUILD 50) | Assembly lines reordered: inserts first, fan staked, hat, motor, wheel; next-day check (line 9); BUILD 50's "shaft into the bore" replaced (line 2). |
| C-top-10 MINOR (another package's files in commit 9a9e0d0) | For the lead; this job committed only its own files. |
| Ruling 53 (two-piece wheel) | Done: M-FW02 + M-FW02b, tenons, slots, three crush ribs a slot, staking pockets, rows T-T01 to T-T07. The cup web remains (open point 1). |
| Ruling 60 | All items above; the package's own check rows: 42 rows, 0 FAILED. |
