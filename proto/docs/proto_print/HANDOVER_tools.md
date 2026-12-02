# Hand-over, package "tools": M-X06a hub spanner, M-X06b nut key, M-X10 practice block, M-X20 fit test (printed test version, PLA)

Module: `proto/cad/p1/fdm/pkg_tools.py`. Command: `bash -c "ulimit -v 4500000; timeout 1500 python3 fdm/pkg_tools.py"` (all parts,
slicer on, 52 check rows appended to `proto/cad/p1/fdm/out/tools_report.txt`; about 6 min, the thread steps take 3.5 min).
One part without the slicer: `python3 fdm/pkg_tools.py --only M-X10 --fast` (also M-X06a, M-X06b, M-X20); `--nochecks` skips the rows.
The spanner and key are drawn on the printed hub and nut of `fdm/out/brep/` (hubnut's last run) and checked against them and the
printed dome `M-D01_dome.brep`. No part has a designed support. The two thread pieces (M-X20a, M-X20b) are exported at 0.005 / 0.03
by this module, as hubnut's (at the default tolerance the slicer wanted 584 and 398 mm of support on the thread flanks' facets);
the release must copy these STL files or export them as finely.
**Last run (2 December): `package tools: 6 parts, 0 FAILED` with the slicer, `check rows: 0 FAILED` (52 rows), 379 s.**

## Print times (slicecheck, standard settings)

| Part | Size (mm) | Time | PLA |
|---|---|---|---|
| M-X20a fit-test bolt | 43 x 38 x 17.4 | 32 min | 7.1 g |
| M-X20b fit-test ring | 51 x 39 x 6.4 | 17 min | 3.7 g |
| M-X20c fit-test plate | 55 x 44 x 8.0 | 40 min | 7.0 g |
| M-X10 practice block | 40 x 20 x 10 | 35 min | 5.9 g |
| M-X06a hub spanner | 132 x 216 x 5.6 | 138 min | 33.1 g |
| M-X06b nut key | 135 x 164 x 49.6 | 137 min | 30.0 g |

## M-X20 fit test (new): print this first

Three pieces, three files (`run_package` takes one solid per file): M-X20a bolt, M-X20b ring, M-X20c plate. The founder puts all
three on one plate in the slicer. Print time about 1.5 h for the three (est. from slicecheck's 32 + 17 + 40 min; less on one plate): three times the 30 min asked (open point 10).

| | |
|---|---|
| Print position | All flat as drawn, nothing hangs. Bolt: hexagon flange (38 across flats, 3.0) on the bed, thread up, pin on top: 43 x 38 x 17.4. Ring: on its face, lug on the bed: 51 x 39 x 6.4 (the lug's top face is print z 3.0). Plate: plate 2.0 on the bed, bosses up: 55 x 44 x 8.0. |
| What it is | Bolt: hollow (bore dia 16), external thread major dia 30 built with hubnut's own `thread_ring` (pitch 3.0, depth 1.0, 45 deg flanks, flats 0.5), 8.4 long (2.8 turns), 0.8 x 45 lead-in at its top; on top a dia 20.0 pin 6.0 long (0.5 x 45 lead). Ring: internal thread = the bolt's moved 0.50 out in radius (flank gap 0.35, ruling 36), root cut flat at r 15.35 (0.35 over the crest, as the nut's 44.15), 6.4 tall like the nut's thread zone, 0.8 countersinks both faces (2.13 turns, 1.60 full form: as the hub/nut); a lug 3.0 thick, 10 wide, 12 long on its side (the hub's lug thickness). Plate: dia 20.4 hole (locating 0.20) and dia 20.6 hole (free 0.30) in bosses 6.0 tall; M3 insert hole 4.1 x 5.8 and M2 insert hole 3.3 x 4.0 (0.5 lead-in); M3 self-cut 2.7 through 8.0 and M2 self-cut 1.75 through 6.0; slot 3.6 x 10.6 through a block 8.0 tall for the lug. Every bore and slot has 0.4 x 45 at its bed edge. |
| Where things are on the plate | Plate seen from above, bosses up, the two big holes at the back: back left the 20.4 hole, back right the 20.6 hole (next to the slot block). Front row left to right: M3 insert, M2 insert, M3 self-cut, M2 self-cut, slot block. |
| Fits (measured on the solids) | FIT-01 ring turned along the helix in 12 steps of one turn: nearest 0.350 to the bolt (limit 0.30); FIT-02 whole pieces 0 overlap in the 12 steps; FIT-03 both 0.15 fat: 0.050, still turns; FIT-06 pin in 20.4: 0.200; FIT-07 pin in 20.6: 0.300; FIT-08 lug 3.00 in slot 3.60: 0.30 a side; FIT-09 lug ends 0.30; FIT-10..13 hole diameters and depths as definition 2.6, walls 1.85 to 2.05. |

**How it must feel (for the lead to paste), and what to change if it does not:**
1. Ring on bolt: the ring starts by hand without searching, turns down to the flange with two fingers along the whole thread, and when it sits on the flange it does not rock by more than a hair. If it binds or will not start: raise the slicer's XY hole compensation (or lower its outer-wall / XY size compensation) by 0.05, print the two again; if still tight, 0.1. If it rocks clearly (you can tilt it a visible amount): the printer prints thin; lower hole compensation by 0.05. The hub and nut use the same thread gap: what the ring needs, they need.
2. Pin in the 20.4 hole: the plate slides onto the pin by hand with no force and sits without visible play (locating class). If it must be pressed: hole compensation +0.05. If it wobbles visibly: -0.05.
3. Pin in the 20.6 hole: drops on under its own weight and turns freely with a little play you can feel (free class). If it does not drop on, the free fits (twist-lock, bayonet, button) will be tight too: hole compensation +0.05 to +0.1.
4. Lug in the slot (lug pushed in edge-on, its flat faces against the slot's walls): slides in and out with no force over the full 8 mm and rattles very slightly. If it must be pushed: outer-wall compensation -0.05 (the lug's thickness is from layers: also check the first layer is not squashed, "elephant foot" compensation 0.1 to 0.2). This is the play of the hub's lugs in the drum.
5. Inserts: an M3 and an M2 insert sink in with the iron by their own heat and stand straight; an M3 x 8 then turns in by hand. If the plastic bulges out round the insert, the hole prints small: hole compensation +0.05.
6. Self-cut holes: an M3 x 8 (5c) and an M2 x 6 (5f) cut their thread with the hex key at a firm but steady turn and hold when pulled. If the M3 needs a hard push to start, the hole prints small; the definition's dia 2.7 stays, the slicer is corrected instead (hole compensation +0.05).
A slicer correction found here is kept for every other part (write the value on the printer).

## M-X06a hub spanner

| | |
|---|---|
| Print position | Flat, its underside (the face that rests on the hub) on the bed. 132 x 216 x 5.6. No support. |
| What differs and why | PLA 5.6 thick (r4 stainless 2.0): PLA is about a tenth as strong and a sixtieth as stiff. Body ring r 66 (r4 64): the ring beside each notch is 6.7 wide. Opening dia 96, notches and handle (25 wide to r 150, dia 6 hole at r 130) as r4 except: the outer notch steps 0.4 deg wider and the inner steps out to r 52.05 (r4 51.8), because with r4's numbers two places were 0.16 and 0.19 from the printed hub (the R3.0 rounds at the feet of the posts thickened to r 51.1, and the tongues' ends at r 51.6). R5 where the handle meets the ring. 0.4 x 45 on the bed edges of the opening and the notches. |
| Fits | Rests on the hub's flange cone with its opening edge at z 1.98 (lid frame) as r4 (SPN-01). Every face 0.356 or more from the blocks (SPN-02, locating 0.20). Turns 0.51 deg each way before a flank bears on a block (SPN-04; r4 about 0.5). 1.82 from the printed dome (SPN-05). Lowered on from 12 mm above: 0 overlap (SPN-03). |
| PLA at 3 N m | Handle root 2.5 MPa in the layers (SPN-06). Ring beside the key notch with all 3 N m on one block: 15.5 MPa, 0.47 % (SPN-07, SPN-08; est. as a short beam, limit 20 / 1.0 %). Bearing on a post's flank 4.1 MPa (SPN-09). |

## M-X06b nut key

| | |
|---|---|
| Print position | Upside down: the ring's face that meets the nut on the bed, the tongue rising outward at 50 deg from the horizontal (its underside 40 deg from the vertical: no support). 135 x 164 x 49.6. |
| What differs and why | PLA 5.6 (r4 stainless 2.0 with one bend). A ring r 51.0 to 62.0 (flat top), its outer edge a 45 deg cone down to r 67.6; six holes dia 5.4 on the printed nut's dia 5.0 posts (r4 3.6 on 3.0), 0.4 x 45 at their entry; the tongue 24 wide (r4 20) x 60, 50 deg down as r4, between two posts (65 deg in the lid frame), printed solid in one piece, R3 at its inside root. A flat handle cannot be used: the dome's underside comes down to z -10.6 at r 66. |
| Fits | Top face z -10.4 (lid frame), the posts engaged 1.6 (KEY-06). Post to hole 0.200 (KEY-02, locating). Rest of the nut (roof, lip edge, spokes, lumps) 0.372 (KEY-03). Printed dome 0.703 (KEY-04). Pushed up from 8 mm below: 0 overlap (KEY-05). Turns 0.23 deg each way on the posts (KEY-07). |
| PLA at 3 N m | Tongue root 2.8 MPa with a hand 45 mm along it (KEY-08, compared with the across-layer 8 MPa because the tongue rises 50 deg in print). Bearing of a post in its hole 4.3 MPa with the torque on 2 of 6 posts (KEY-09). |

## M-X10 practice block

| | |
|---|---|
| Print position | As drawn: bottom face on the bed, holes open at the top. 40 x 20 x 10. No support. |
| What differs and why | PLA instead of MJF nylon; 40 x 20 x 10 (r4 20 x 15 x 10) so that it holds every hole kind of definition 2.6: two M3 insert holes dia 4.1 x 5.8 and two M2 insert holes dia 3.3 x 4.0 (0.5 x 45 lead-in, blind), one M3 self-cut hole dia 2.7, one M2 self-cut hole dia 1.75, one M4 plunger hole dia 3.6 (r4 3.5), the last three through 10 with 0.4 x 45 at the bed edge and 0.3 x 45 at the top. |
| Hole layout | Top view, long side towards you: back row left to right M3 insert, M3 insert, M2 insert, M2 insert; front row left to right M3 self-cut, M2 self-cut, plunger. |
| Fits | Rows BLK: diameter and depth measured on the solid, wall round each hole 3.45 or more. |

## For the hubnut package (and the lead's integration)

The tools are drawn on `M-H01_hub.brep` and `M-H02_clamp-nut.brep` of hubnut's last run. If any of these change, re-run this package:
the nut's six posts (dia 5.00 at r 58.0, 35 + 60k deg in the lid frame, ends z -12.0), the nut's roof and lip edge over r 51 to 62
(the key keeps 0.372), the hub's blocks (posts from r 51.1, tongues to r 51.6, lugs r 54 to 58.5) and the flange cone the spanner
rests on (z 1.98 at the opening's edge). The fit test uses `pkg_hubnut.thread_ring` itself: a change of the thread's numbers there
changes M-X20a / M-X20b at the next run.

## Interfaces I changed

None. The tools adapt to the printed hub and nut (hubnut is master). The spanner's notches are opened from r4 (outer step +0.4 deg,
inner step to r 52.05) to keep 0.2 from the printed hub; that only widens the tool's own gaps.

## Assembly: what the founder does differently from BUILD.md

1. Before any other part, print the fit test M-X20 (the three files together on one plate) and try it as written under "How it must feel". Correct the slicer first if a fit is wrong, then print everything else with that setting.
2. Jig 6 (hub spanner) and jig 7 (nut key) are printed in PLA, not ordered in steel. Jig 14 (practice block) is printed in PLA too, one piece (BUILD.md orders two).
3. Practice block: two M3 inserts, two M2 inserts, then an M3 x 8 into the dia 2.7 hole and an M2 x 6 into the dia 1.75 hole until they cut their thread, then the ball plunger into the dia 3.6 hole as BUILD.md step 6 says, and out again.
4. The nut key is pushed up onto the nut's six posts from below with its tongue pointing down and away from the dome; it goes on in any of six positions.
5. Hold the hub with the spanner from above (wide notch on the wide block) and turn the key by its tongue, a firm one-hand pull near its end: never hang your weight on the PLA tools.
6. Do not use the PLA spanner as the flat steel face for cooling an insert (BUILD.md step 5 names the spanner): use the ruler.

## Not checked / open for the lead

1. The slicer's G-code was not opened; print times and bridge lines are from slicecheck only.
2. M-X20 is three files, not one: `run_package` allows one solid per file. If the lead wants one STL, the release can join them.
3. Size labels on the fit-test plate were tried (engraved text) and dropped: the cut solid became invalid when moved. The holes are named by place in the text above.
4. Stresses at 3 N m are hand estimates (est.): a real hand on the key's tongue may give more. No break test. The spanner's ring beside the key notch is the highest at 15.5 MPa (limit 20).
5. The key-to-dome gap (0.703) and spanner-to-dome gap (1.82) are against the rim package's printed dome BREP of today; if the dome changes they must be run again.
6. The key's ring at r 62.0 keeps 0.372 from the nut's lip edge: a nut printed 0.15 fat leaves about 0.2 (est.).
7. The fit test's thread is at dia 30, not 87.6: the flank gap, depth and pitch are the same, but a larger printed circle can be less round; the hub and nut may still need a second try even when the ring turns well.
8. The ring's thread check FIT-03 (both 0.15 fat) models the fat parts as a smaller thread gap, as hubnut's THR-03; it is not a tolerance analysis.
9. Hubnut's text gave the root cap as "major/2 - depth + 0.35"; its number 44.15 is major/2 + 0.35. I used major/2 + 0.35 (r 15.35).
10. **The fit test prints in about 1.5 h, not 30 min** (slicecheck: bolt 32, ring 17, plate 40 min). It can be cut to about 45 min
    (est.) by making the bolt solid-walled and shorter (pin 4 instead of 6), the plate 1.6 thick and the bosses 1 mm lower; not done
    for lack of time. Lead to rule whether 1.5 h is accepted for the first print.
11. The spanner's ring-beside-notch stress row SPN-07 uses r4's notch width (23 deg); the printed notch is 23.4 deg (+0.1 MPa, est.).
