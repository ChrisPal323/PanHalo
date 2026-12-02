# Hand-over, package "tools": M-X06a hub spanner, M-X06b nut key, M-X10 practice block, M-X20 fit test (printed test version, PLA)

Module: `proto/cad/p1/fdm/pkg_tools.py`. Command: `bash -c "ulimit -v 4500000; timeout 1500 python3 fdm/pkg_tools.py"` (all parts,
slicer on, the check rows appended to `proto/cad/p1/fdm/out/tools_report.txt`; about 11 min (633 s on 2 December, 22:00), the fit-test rows take about 6 min).
One part without the slicer: `python3 fdm/pkg_tools.py --only M-X10 --fast` (also M-X06a, M-X06b, M-X20); `--nochecks` skips the rows.
The spanner and key are drawn on the printed hub and nut of `fdm/out/brep/` and checked against hubnut's follow-up solids
(`M-H01_hub.brep` 14:21, `M-H02_clamp-nut.brep` 14:25: ring bore r 34.95, posts with the 0.4 foot chamfer) and the printed dome
`M-D01_dome.brep` (08:06). No part has a designed support. The two thread pieces (M-X20a, M-X20b) are
exported at 0.005 / 0.03 by this module, as hubnut's; the release must copy these STL files or export them as finely.
**Last run (2 December, 22:00, follow-up of ruling 78): `package tools: 6 parts, 0 FAILED` with the slicer,
`check rows: 0 FAILED` (77 rows), exit 0; `fdm/out/tools_parts.json` holds the 6 parts.**

## Print times (slicecheck, standard settings)

| Part | Size (mm) | Time | PLA |
|---|---|---|---|
| M-X10 practice block | 62.0 x 20.0 x 10.0 | 56 min | 9.0 g |
| M-X20a fit-test bolt | 43.3 x 38.0 x 14.1 | 22 min | 5.0 g |
| M-X20b fit-test ring | 49.0 x 36.0 x 6.4 | 12 min | 2.9 g |
| M-X20c fit-test plate | 84.3 x 43.0 x 6.4 | 36 min | 6.3 g |
| M-X06a hub spanner | 140.0 x 219.9 x 6.8 | 183 min | 43.9 g |
| M-X06b nut key | 135.8 x 164.3 x 49.6 | 139 min | 30.3 g |

The three fit-test files sliced together on one plate (the three STL files of the final run joined side by side, 8 mm apart, in one
scratch file, 193 x 43 x 14; slicecheck re-run in the follow-up of ruling 78): **1 h 11 min, 14.2 g** (was 1 h 03 min, 12.6 g, before the
crush-rib boss), no slicer support wanted, longest bridge line 0 (ruling 45).

## M-X20 fit test (new): print this first

Three pieces, three files (ruling 45 accepts this): M-X20a bolt, M-X20b ring, M-X20c plate, printed together on one plate, about 1 h 10 min.

| | |
|---|---|
| Print position | All flat as drawn, nothing hangs. Bolt: hexagon flange (38 across flats, 1.2 thick) on the bed, thread up, pin on top: 43 x 38 x 14.1. Ring: on its face, lug on the bed: 49 x 36 x 6.4. Plate: plate 1.2 on the bed, bosses up: 84 x 43 x 6.4. |
| What it is | Bolt: external thread major dia 30 built with hubnut's own `thread_ring` (pitch 3.0, depth 1.0, 45 deg flanks, flats 0.5), 8.4 long (2.8 turns), 0.8 x 45 lead-in at its top; bore dia 22 under the thread, a 45 deg cone up to dia 16 under the pin; on top a dia 20.0 pin 4.5 long (0.5 x 45 lead). Ring: internal thread = the bolt's moved 0.50 out in radius (flank gap 0.35, ruling 36), root cut flat at r 15.35, 6.4 tall like the nut's thread zone, 0.8 countersinks both faces (2.13 turns, 1.60 full form: as the hub/nut), wall 2.5 (outside dia 36); a lug 3.0 thick, 10 wide, from the ring to r 31 (the hub's lug thickness), R1.0 at its two root corners (FIT-14). Plate 1.2: dia 20.4 hole (locating 0.20) and dia 20.6 hole (free 0.30) in bosses 4.0 tall; M3 insert hole 4.1 x 5.8 in a boss 6.4 tall and M2 insert hole 3.3 x 4.0 in a boss 5.0 tall (0.5 lead-in), each with a screw pass under it (dia 3.5 / 2.5, through) so that no test screw bottoms; M3 self-cut 2.7 through 6.0 and M2 self-cut 1.75 through 5.0; slot 3.6 x 10.6 through a block 6.0 tall for the lug; **crush-rib hole (ruling 78)**: body dia 20.6 (free class 0.30 to the pin, so that only the ribs touch) in a boss 4.0 tall with a 4.0 wall (outside dia 28.6), three ribs at 90, 210, 330 deg, 0.8 wide, crown r 9.85 (0.15 into the dia 20.0 pin), full crown over 1.0 in the middle of the boss (z 1.5 to 2.5), 30 deg lead-in (from the axis) at both ends (0.78 long), so that the pin goes in from either face; the lower lead prints as a 30 deg face. Every bore and slot has 0.4 x 45 at its bed edge. |
| Where things are on the plate | Plate seen from above, bosses up, the two big holes at the back: back left the 20.4 hole, back right the 20.6 hole (next to the slot block). Front row left to right: M3 insert, M2 insert, M3 self-cut, M2 self-cut, slot block. At the right end, alone in a thick boss: the crush-rib hole (three small ribs inside). |
| Fits (measured on the solids) | FIT-01 ring turned along the helix in 12 steps of one turn: nearest 0.350 to the bolt (limit 0.30); FIT-02 whole pieces 0 overlap in the 12 steps; FIT-03 both 0.15 fat: 0.050, still turns; FIT-06 pin in 20.4: 0.200; FIT-07 pin in 20.6: 0.300 (4.0 engaged); FIT-08 lug 3.00 in slot 3.60: 0.30 a side; FIT-09 lug ends 0.30; FIT-10..13 hole diameters and depths as definition 2.6 (insert depth measured on the ledge beside the pass), walls 1.85 to 2.05. Rib hole, plate seated on the bolt's top face: FIT-15 overlap 0.454 mm3, all of it in the three ribs (0 elsewhere); FIT-16 0.151 / 0.151 / 0.151 mm3 a rib; FIT-17 body to pin 0.300 (0.00 with both parts 0.15 fat); FIT-18 push-on force 27 N (14..54) nominal, FIT-18f 62 N (31..124) with both parts 0.15 fat (est., formula below); FIT-19 boss ring bending 6.6 / 14.9 / 29.9 MPa (nominal / fat at p 30 / fat at p 60, est.). |

**How it must feel (for the lead to paste), and what to change if it does not.** One slicer setting does the corrections:
PrusaSlicer, Print Settings > Advanced > "XY Size Compensation" (0 by default). A NEGATIVE value makes every hole larger and every
outside smaller; a positive value the other way. Change it in steps of 0.05 and print the three pieces again.
1. Ring on bolt (thread gap 0.50 in radius, 0.35 on the flanks, as hub and nut): the ring starts by hand without searching and
   turns down to the flange with two fingers along the whole thread. While it is on the thread it rocks a little (you feel the
   play); seated on the flange it stops rocking. If it binds or will not start: -0.05 (then -0.10). If it slops on the thread so
   much that it starts crooked: +0.05. The hub and nut have the same thread gap: what the ring needs, they need.
2. Pin in the 20.4 hole (0.20 a side, locating class): the plate goes onto the pin by hand without pushing. It is not a snug
   fit: on a pin only 4 mm long a 0.4 mm play lets the plate rock a few degrees. If it must be pushed or twisted on: -0.05. If it
   rocks as freely as on the 20.6 hole: +0.05.
3. Pin in the 20.6 hole (0.30 a side, free class): goes on and off loosely, turns on the pin without any force, and rocks
   clearly more than on the 20.4 hole. If it goes on no more easily than the 20.4 hole, or must be pushed: -0.05 (the free
   fits of the twist-lock, the bayonet and the button would be tight too).
4. Lug in the slot (the ring's lug pushed in edge-on, its flat faces against the slot's long walls; 3.0 in 3.6, 0.30 a side):
   slides in and out with no force and rattles: 0.6 mm of play across, easy to feel. If it must be pushed: look first at the
   lug's and the slot's bed edges (a squashed first layer: raise "Elephant foot compensation" by 0.1), then -0.05 (the slot
   widens; the lug's thickness is built from layers and does not change). This tests the free class between a layer-built
   thickness and a printed slot; the hub's lugs in the drum have more room (thickness + 0.8, ruling 29), so it does not
   tell you how the twist-lock will feel. If the play is clearly more than 1 mm across: +0.05.
5. Inserts: an M3 and an M2 insert go in with the soldering iron and light pressure and end flush and straight. Then an M3 x 5
   button head (5d) turns into the M3 insert by hand until the head sits and the screw stops turning easily, then stop; an
   M2 x 6 flat head (5f) into the M2 insert the same way (a screw pass under each insert: neither can bottom). If the plastic bulges up round an insert, the hole prints
   small: -0.05. If an insert turns with the screw or pulls out by hand, the hole prints large: +0.05.
6. Self-cut holes: an M3 x 8 socket head (5c, 2.5 mm hex key) into the dia 2.7 hole and an M2 x 6 flat head (5f) into the
   dia 1.75 hole cut their thread at a firm but steady turn; turn each until the head sits and the screw stops turning easily,
   then stop (ruling 74: no extra part-turn). They do not pull out by hand. If the M3 needs a hard push
   to start: -0.05 (the definition's dia 2.7 stays; the slicer is corrected). If a screw turns with almost no resistance or
   does not hold: +0.05.
7. Crush ribs (the hole at the plate's right end, ruling 78): the bolt's pin pushes into the ribbed hole with a thumb and does
   not fall out when the plate is turned over; if it needs a tool: -0.05. (The lid has ten fits made with crush ribs like these:
   pilot sleeve, plugs, screw caps, hat, shroud, button keeper, USB plug, window segments, top grid.)
A slicer correction found here is kept for every other part (write the value on the printer).

## M-X06a hub spanner

| | |
|---|---|
| Print position | Flat, its underside (the face that rests on the hub's flange) on the bed. 140 x 220 x 6.8. No support. |
| What differs and why | PLA 6.8 thick (r4 stainless 2.0): PLA is about a tenth as strong and a sixtieth as stiff, and 6.8 lets the lower lid stand upside down on it with the hub's block tops 0.49 clear of the table (ruling 43). Body ring r 70 (r4 64): the band behind each notch is 10.7 wide. **R1.0 in the four inside corners of each notch** (12 corners, r 59.3 and r 52.05; r4 sharp). Opening dia 96, notches and handle (25 wide to r 150, dia 6 hole at r 130) as r4 except: the outer notch steps 0.4 deg wider and the inner steps out to r 52.05 (r4 51.8), because with r4's numbers two places were 0.16 and 0.19 from the printed hub. R5 where the handle meets the ring. 0.4 x 45 on the bed edges of the opening and the notches. |
| Use (ruling 43) | The spanner lies flat on the table with the face that lay on the printer's bed (the chamfered edges) UP. The lower lid is set upside down on it: the hub's three blocks drop into the notches (the wide notch takes the wide block: one way only), the hub's flange rests on the spanner's opening edge. One hand holds the handle down. |
| Fits | Rests on the hub's flange cone with its opening edge at z 1.98 (lid frame) as r4 (SPN-01). Every face 0.358 or more from the blocks (SPN-02, locating 0.20). Turns 0.51 deg each way before a flank bears on a block (SPN-04; r4 about 0.5). 1.82 from the printed dome (SPN-05). Lowered on from 12 mm above: 0 overlap (SPN-03). Lid upside down: block tops z 8.30, the table at z 8.78: 0.49 clear (SPN-10). Notch corners: 12 rounds, R1.00 (SPN-11). |
| PLA at 5 N m (a firm one-hand pull, C-tools-2) | Handle root 3.3 MPa in the layers (SPN-06). Band behind the key notch with all 5 N m on one block: 8.5 MPa, 0.26 % (SPN-07, SPN-08; short beam, the printed notch width 23.4 deg); 14.4 MPa with a stress concentration of 1.7 at the R1.0 corner (SPN-07k, est.; limit 20). Bearing on a post's flank 6.0 MPa (SPN-09). |

## M-X06b nut key

| | |
|---|---|
| Print position | Upside down: the ring's face that meets the nut on the bed, the tongue rising outward at 50 deg from the horizontal (its underside 40 deg from the vertical: no support). 136 x 164 x 49.6. |
| What differs and why | PLA 5.6 (r4 stainless 2.0 with one bend). A ring r 51.0 to 62.2 (flat face), its outer edge a 45 deg cone to r 67.8; six holes **dia 5.6** on the printed nut's dia 5.0 posts (free class 0.30, as the hubnut hand-over; r4 3.6 on 3.0), 0.4 x 45 at their entry; the tongue 24 wide (r4 20) x 60, at 50 deg as r4, between two posts (65 deg in the lid frame), printed solid in one piece, R3 at its inside root. A flat handle cannot be used: the dome's underside comes down to z -10.6 at r 66. |
| Use (ruling 43) | The lower lid lies upside down on the spanner (above). Put the key on the nut's six posts FROM ABOVE, tongue pointing up and away from the dome (any of six positions), keep it pressed down with the hand and turn by the tongue in short strokes. |
| Fits | Face at z -10.4 (lid frame, key hanging) the posts engaged 1.60 (KEY-06); pressed home the key moves 0.37 further until it meets the nut's lip edge: 1.97 engaged (KEY-06p). Post to hole 0.300 (KEY-02, free). Rest of the nut (roof, lip edge, spokes, lumps) 0.372 (KEY-03). Printed dome 0.640 (KEY-04). Pushed on from 8 mm: 0 overlap (KEY-05). Turns 0.31 deg each way on the posts (KEY-07). Wall outside each hole at the face, entry chamfer included: 1.12 measured (KEY-10, rule 0.9). The nut's six posts carry the 0.4 x 45 foot chamfer (hubnut follow-up): 4.26 at the end, 5.00 from 0.42 up, all six (KEY-06c, a check row). Full dia 5.0 in the key's straight hole: 1.17 pressed home, 0.80 hanging (both chamfers off). |
| PLA at 5 N m | Tongue root 4.6 MPa with a hand 45 mm along it (KEY-08, compared with the across-layer 8 MPa because the tongue rises 50 deg in print). Bearing of a post in its hole with the torque on 2 of 6 posts: 7.4 MPa pressed home on 1.17 of full dia (KEY-09), 10.8 MPa hanging on 0.80 (KEY-09h). |

## M-X10 practice block

| | |
|---|---|
| Print position | As drawn: bottom face on the bed, holes open at the top. 62 x 20 x 10. No support. |
| What differs and why | PLA instead of MJF nylon; 62 x 20 x 10 (r4 20 x 15 x 10) so that it holds every hole kind of definition 2.6: two M3 insert holes dia 4.1 x 5.8 and two M2 insert holes dia 3.3 x 4.0 (0.5 x 45 lead-in, blind), one M3 self-cut hole dia 2.7, one M2 self-cut hole dia 1.75, one M4 plunger hole dia 3.6 (r4 3.5), the last three through 10 with 0.4 x 45 at the bed edge and 0.3 x 45 at the top; **and two copies of a rim boss (ruling 44)**: from the top face the seat ring's 90 deg countersink dia 6.8 and dia 3.5 pass, 2.60 down to the "boss end", then the top ring's dia 2.8 blind hole (0.4 x 45 lead-in) 6.60 deep, with a wall of 1.15 round it from z 1.0 to 5.6 (a moat 1.6 wide open to the bed round a dia 5.1 tube; the moat's roof is a 45 deg cone, no bridge). |
| Hole layout | Top view, long side towards you: back row left to right M3 insert, M3 insert, M2 insert, M2 insert; front row left to right M3 self-cut, M2 self-cut, plunger; at the right end, in the middle, the two countersunk rim boss copies. |
| Fits | Rows BLK-01..05: diameter and depth measured on the solid, wall round each hole 3.45 or more. Rows BLK-06/07 (each rim copy): hole 2.80, blind 6.60, wall 1.15 (the rim's RIM-P15 1.150), pass 3.50; an M3 x 8 flat head seated engages 5.20 with its tip 1.00 above the floor (rim: RIM-P16 5.18, RIM-P17 1.02). The wall is the rim's measured 1.15, not the 1.2 of ruling 44's text: the practice copy follows the real boss. |

## For the hubnut package (and the lead's integration)

The tools are checked on `M-H01_hub.brep` (14:21) and `M-H02_clamp-nut.brep` (14:25) of hubnut's follow-up. If any of these change,
re-run this package: the nut's six posts (dia 5.00 at r 58.0, 35 + 60k deg in the lid frame, ends z -12.0, **0.4 x 45 foot chamfer
on the solid**: dia 4.26 at the end, 5.00 from 0.42 up, KEY-06c), the nut's roof and lip edge over r 51 to 62.2 (the key keeps
0.372), the hub's blocks (posts from r 51.40 measured on the 15:29 hub, SPN-02r, ruling 56; they were r 51.10 on the 14:21 hub, SPN-02 0.358 either way; tongues to r 51.6, lugs r 54 to 58.5, tops z 8.30: the spanner's 6.8 is sized on z 8.30)
and the flange cone the spanner rests on (z 1.98 at the opening's edge). The fit test uses `pkg_hubnut.thread_ring` itself (built with
the thread starting at z 3.0 and moved down 1.8, because OCC gives an invalid ring at other heights): a change of the thread's numbers
there changes M-X20a / M-X20b at the next run.
For the rim package: the practice block copies the rim's boss on these numbers: countersink dia 6.8 at z -71.0, pass 3.5, boss end
z -68.40, hole dia 2.8 to z -61.80, wall 1.15, screw 92125A128. If the rim changes one of them, tell the tools package.

## Interfaces I changed

None. The tools adapt to the printed hub and nut (hubnut is master). The spanner's notches are opened from r4 (outer step +0.4 deg,
inner step to r 52.05) and rounded R1.0 in their inside corners; the key's holes are dia 5.6 as hubnut's hand-over says. Both only
widen the tools' own gaps (SPN-02 0.358, KEY-02 0.300).

## Assembly: what the founder does differently from BUILD.md

1. Before any other part, print the fit test M-X20 (the three files together on one plate, about 1 h 10 min) and try it as written under "How it must feel". Correct the slicer first if a fit is wrong, then print everything else with that setting.
2. Jig 6 (hub spanner) and jig 7 (nut key) are printed in PLA, not ordered in steel. Jig 14 (practice block) is printed in PLA too, one piece (BUILD.md orders two).
3. Practice block: two M3 inserts, two M2 inserts, then an M3 x 8 into the dia 2.7 hole and an M2 x 6 into the dia 1.75 hole: each cuts its thread; turn it until the head sits and the screw stops turning easily, then stop. Then the ball plunger into the dia 3.6 hole as BUILD.md step 6 says, and out again.
4. Practice block, the two countersunk holes at its end: one rim screw (#5a, M3 x 8 flat head) into each, with the 2.0 mm key, exactly as the rim's twelve will go: turn it in until the head sits in its countersink and the screw stops turning easily, then stop (ruling 74: no extra part-turn). The two copies teach what "sits" feels like; the twelve rim screws are done ONCE that way, with no dry run.
5. Tightening the nut (ruling 43; one person): lay the hub spanner flat on the table, the face that lay on the printer's bed
   (chamfered edges) up. Set the lower lid upside down on it so that the hub's three blocks drop into the spanner's notches (the
   wide notch takes the wide block: it goes on one way only) and the hub's flange rests on the spanner. Hold the spanner's handle
   down on the table with one hand. With the other, put the nut key on the nut's six posts from above, tongue pointing up and away
   from the dome, press it down onto the nut and turn it in short strokes. After each stroke, let go of the key and try to twist
   the lid by its dome against the spanner: as soon as the dome no longer turns on the hub's flange by hand, stop. Never hang
   your weight on the PLA tools, and never use a lever on them.
6. Do not use the PLA spanner as the flat steel face for cooling an insert (BUILD.md step 5 names the spanner): use the ruler.

## Not checked / open for the lead

1. The slicer's G-code was not opened; print times and bridge lines are from slicecheck only. The fit test's "63 min on one plate" is a slicecheck of the three STL files joined into one file (a scratch file, not a release file).
2. The stress concentration 1.7 at the spanner's R1.0 corners is an estimate from the usual charts (r/d about 0.1), not computed. No break test.
3. "A firm one-hand pull" is taken as 5 N m (50 N at about r 100, est.). The hubnut stop (flange no longer turns on the dome) is estimated by the checker at about 2.4 N m: both tools have margin at 5 N m.
4. The key's engagement on the posts is 1.60 hanging and 1.97 pressed home; of that, the full dia 5.0 in the key's straight hole is 0.80 / 1.17 (the posts' new foot chamfer and the key's entry chamfer take 0.4 each). In the upside-down posture of ruling 43 the hand presses it home, so 1.97 / 1.17 are the working values; longer posts (3 mm or more engaged) can only come from hubnut (its interface). Not asked by ruling 43; the lead may still want it.
5. The upside-down posture (ruling 43) is checked only for the hub against the table (SPN-10) and the spanner against the hub and dome. Not checked: whether the lower lid rests steadily on the hub flange alone (it is balanced on a ring of r 48 under a lid of about 1 kg, est.), and the rim and seat ring nowhere near the table (they are 60 mm or more above it, est. from the frame).
6. M-X20 is three files, not one (ruling 45 accepts this).
13. The crush-rib hole's push-on force (FIT-18, FIT-18f) is the cart package's estimate F = mu p A (mu 0.3, crest pressure p 15 to
    60 MPa, A = rib overlap / crush depth): 27 N (14..54) nominal, 62 N (31..124) with both parts 0.15 fat. Not tried on a print.
    The boss ring's bending (FIT-19) is a thin-ring estimate for three equal radial loads: 29.9 MPa only in the worst case (both
    parts fat AND the crest at 60 MPa); that case is the one where the feel line says "-0.05".
14. The fit test is now 1 h 11 min on one plate by slicecheck (was 1 h 03 min): 8 min more for the rib boss. The lead asked for
    "about an hour"; I kept the boss wall 4.0 instead of cutting time: with the 2.4 wall of the other two pin bosses the ring would bend
    17 MPa nominal and 39 MPa with both parts fat at p 30 (est., same formula), over the 20 MPa limit.
7. The fit test's thread is at dia 30, not 87.6: the flank gap, depth and pitch are the same, but a larger printed circle can be less round; the hub and nut may still need a second try even when the ring turns well. FIT-03 (both 0.15 fat) models the fat parts as a smaller thread gap, as hubnut's THR-03; it is not a tolerance analysis.
8. Hubnut's text gave the root cap as "major/2 - depth + 0.35"; its number 44.15 is major/2 + 0.35. I used major/2 + 0.35 (r 15.35).
9. The rim boss copies' wall is 1.15 from z 1.0 to 5.6 only; above it the moat's 45 deg roof thickens it to the block (the first 1.8 of thread the screw cuts is in thicker PLA than in the rim).
10. The key-to-dome gap (0.640) and spanner-to-dome gap (1.82) are against the rim package's dome BREP of 08:06; if the dome changes they must be run again.
11. The "how it must feel" lines are reasoned from the measured gaps, not tried on a print. The one remedy setting (XY Size
    Compensation) changes every part's outer sizes and holes together; that is intended (the fit test sets it for all parts).
12. Closed in the follow-up of ruling 78: the hub solid now has its lug posts at r 51.40 (SPN-02r 51.400); the spanner rows were
    re-run on it, SPN-02 0.358 unchanged.

## Corrections after the independent check (CHECK_tools.md): finding -> what was done

Every "Measured after" value below is from the follow-up's final run (15:14, slicer on, 0 FAILED), on the follow-up hub and nut.

| Finding | Severity | What was done | Measured after |
|---|---|---|---|
| C-tools-1 spanner notch corners sharp | MAJOR | R1.0 in all 12 inside corners (the notch cutter's convex corners filleted); body ring r 66 -> 70 (band 6.7 -> 10.7); thickness 5.6 -> 6.8 (ruling 43) | SPN-11 12 rounds, smallest R1.00; SPN-02 0.358 (was 0.356); SPN-07 8.5 MPa at 5 N m (was 15.5 at 3 N m), 14.4 with Kt 1.7 (est.) |
| C-tools-2 strength rows at 3 N m, text "firm pull" | MAJOR | Every strength row at 5 N m (constant `TQ`); assembly line 5 now stops at hubnut's feel (flange no longer turns on the dome) | SPN-06 3.3, SPN-07 8.5, SPN-09 6.0, KEY-08 4.6, KEY-09 7.2 MPa: all within 2.7 |
| C-tools-3 key holds on 1.6 mm of post | MAJOR | Ruling 43: the key goes on from above with the lid upside down and is pressed on by the hand; the engagement pressed home is measured. Longer posts are hubnut's (open point 4) | KEY-06 1.60 hanging, KEY-06p 1.97 pressed home; full dia 1.17 pressed / 0.80 hanging, bearing 7.4 / 10.8 MPa (KEY-09, KEY-09h) |
| C-tools-4 no posture for one person | MAJOR | Ruling 43 written as assembly line 5 and in the parts' notes; spanner 6.8 thick so the lid stands on it | SPN-10 block tops 0.485 clear of the table; assembly line 5 (one person, after each stroke let go and twist the dome) |
| C-tools-5 no practice for the rim's self-cut holes | MAJOR | Two rim boss copies in the practice block (ruling 44): csk 6.8, pass 3.5, dia 2.8 blind 6.6, wall 1.15; assembly line 4 | BLK-06/07: 2.80, 6.60, 1.15, 3.50, engaged 5.20, tip 1.00 over the floor |
| C-tools-6 M3 x 8 bottoms in the insert test | MINOR | Screw pass (dia 3.5 / 2.5) through under both insert holes, test screw M3 x 5 (#5d) named in feel line 5 and the plate's fasteners | FIT-10 / FIT-11 depth 5.80 / 4.00 on the ledge, pass through; the M3 x 5 (5d) ends 0.7 under the 4.3 insert, in the pass |
| C-tools-7 "the play of the hub's lugs" untrue | MINOR | Feel line 4 reworded (free class between layers and a printed slot; the twist-lock has more room). Follow-up: all six feel lines checked against the measured gaps and reworded where they promised more than the gap gives (20.4 hole: 0.4 play on a 4 mm pin rocks a few degrees; lug: 0.6 of play is a clear rattle; inserts go in with light pressure); each line has a remedy both ways in one named setting (PrusaSlicer XY Size Compensation, steps of 0.05) | text, against FIT-01, -06, -07, -08 (0.350, 0.200, 0.300, 0.300) |
| C-tools-8 key holes 5.4, master says 5.6 | MINOR | Holes dia 5.6; the ring's flat runs to r 62.2 (was 62.0) so the wall at the face stays over 0.9 | KEY-02 0.300, KEY-10 1.12, KEY-03 0.372 |
| C-tools-9 posts have no 0.4 foot chamfer | MINOR | Not tools' interface; KEY-06 text corrected, new info row KEY-06c measures the post ends; the lead adds the chamfer in hubnut (ruling 46) | Follow-up: the chamfer is now on hubnut's solid (14:25); KEY-06c is a check row: 4.26 at the end / 5.00 from 0.42 up, all six posts; KEY-02 still 0.300 |
| C-tools-10 fit test print time | MINOR | Cut (ruling 45): flange 3.0 -> 1.2, bore dia 16 -> 22 under the thread with a 45 deg cone, pin 6.0 -> 4.5, ring wall 4.0 -> 2.5, plate 2.0 -> 1.2, bosses as low as their holes allow; notes give the time | bolt 22, ring 12, plate 29 min alone; the three on one plate 1 h 03 min 33 s, 12.6 g (slicecheck re-run in the follow-up; was 89 min); notes of M-X20a say so |
| Checker's "not checked": lug root R1.0 may be dropped | - | It WAS dropped (the lug's root lay outside the ring at its corners); the lug now starts inside the ring wall and a row counts the rounds | FIT-14 2 rounds |
| Hand-over open point 11 (SPN-07 used r4's notch width) | - | SPN-07 uses the printed 23.4 deg | in SPN-07 |

## Follow-up of 2 December (job "P-tools finish"; one line per change)

1. Key rows re-run on hubnut's follow-up nut (`M-H02_clamp-nut.brep` 14:25: ring bore r 34.95, posts with the 0.4 foot chamfer):
   KEY-01 to -10 unchanged in value (KEY-02 0.300, KEY-03 0.372, KEY-04 0.640, KEY-06 1.60, KEY-06p 0.37 / 1.97, KEY-10 1.12).
2. KEY-06 now reads the post end from the nut solid (z -12.00, highest of six) instead of a typed -12.0.
3. KEY-06c is now a check row on all six posts (end <= 4.30, 0.42 up = 5.00): 4.26 / 5.00. It was an info row reading 5.00 / 5.00.
4. KEY-09 counts only the full dia 5.0 in the key's straight hole (post foot chamfer and key entry chamfer off): 1.17 pressed home,
   7.4 MPa (was 7.2 on 1.2 hanging); new row KEY-09h hanging, 0.80, 10.8 MPa. Both within 20.
5. Spanner rows re-run on the follow-up hub (`M-H01_hub.brep` 14:21): SPN-01 to -11 unchanged in value. New info row SPN-02r: the
   blocks' innermost radius measured 51.10 (ruling 56's r 51.40 is not yet on the hub solid; when it is, SPN-02 only widens).
6. "How it must feel" lines 1 to 6 rewritten to say only what the measured gaps give (C-tools-7), each with a remedy for too
   tight and too loose in one named slicer setting.
7. Assembly line 5 rewritten for one person (ruling 43): after each stroke let go of the key and twist the dome against the spanner.
8. Hand-over placeholders filled from the final run: print times, row count, run time; the one-plate slicecheck of the fit test
   re-run on the final STL files (1 h 03 min, 12.6 g).
9. No geometry changed in this follow-up: the module's diff since the correction job touches only `spanner_rows` and `key_rows`;
   the six STL files were written again by the final run from the same builders (the STL files are not under git, so no byte compare).

## Follow-up of 2 December, ruling 78 (job "P-tools follow-up"; A-fit-1; one line per change)

1. M-X20c: new crush-rib hole at the plate's right end (x 57, y 0): body dia 20.6 (0.30 free to the pin), three ribs 0.8 wide at
   90 / 210 / 330 deg, crown r 9.85 (0.15 into the dia 20.0 pin), full over 1.0 (z 1.5 to 2.5), 30 deg leads 0.78 at both ends; boss 4.0
   tall, wall 4.0 (dia 28.6). Plate lengthened from x 40.5 to 46.0: 84.3 x 43.0 x 6.4 (was 53.7 x 41.7). No support; printcheck 0 bridge,
   0 ledge; slicer: no support wanted, longest bridge line 0.
2. New rows FIT-15 (overlap 0.454 mm3, all in the ribs), FIT-16 (0.151 a rib), FIT-17 (body to pin 0.300), FIT-18 (27 N, 14..54, est.),
   FIT-18f (both 0.15 fat: 62 N, 31..124, est.), FIT-19 (boss ring 6.6 / 14.9 / 29.9 MPa, est.). Rows: 77, 0 FAILED (the
   committed report of 15:14 has 71 rows, counted the same way).
3. Print time: plate 29 -> 36 min alone; the three on one plate 1 h 03 min -> 1 h 11 min, 12.6 -> 14.2 g (slicecheck of the three
   final STL files joined in a scratch file); M-X20a's notes say "about 1 h 10 min".
4. Feel line 7 added (crush ribs): "the bolt's pin pushes into the ribbed hole with a thumb and does not fall out when the plate is
   turned over; if it needs a tool: -0.05"; the plate's notes carry it.
5. Ruling 74 in the texts: feel lines 5 and 6 and assembly lines 3 and 4 say "until the head sits and the screw stops turning easily,
   then stop"; "one eighth of a turn" is gone from this hand-over; the two rim boss copies teach what "sits" feels like.
6. No other part changed: M-X10, M-X20a, M-X20b, M-X06a, M-X06b print as before (same times) and every other row has the value of
   15:14 except SPN-02r: the hub solid in `fdm/out/brep/` now has ruling 56's posts, innermost r 51.40 (was 51.10); SPN-02 is
   still 0.358 (its nearest place is not at the posts). Open point 12 is closed by this.

