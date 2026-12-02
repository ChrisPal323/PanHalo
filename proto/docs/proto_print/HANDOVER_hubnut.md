# Hand-over, package "hubnut": M-H01 hub and M-H02 clamp nut (printed test version, PLA)

Module: `proto/cad/p1/fdm/pkg_hubnut.py` (`python3 fdm/pkg_hubnut.py [--only M-H01|M-H02] [--fast] [--nochecks]`).
Report and check rows: `proto/cad/p1/fdm/out/hubnut_report.txt`. Pictures (looked at): `fdm/out/png/M-H01_hub.png`,
`M-H02_clamp-nut.png`, `hubnut_hub_below.png`, `hubnut_hub_below_nosupport.png`.
`thread_ring(major_d, pitch, depth, flat, z0, z1, internal=False, radial_gap=0.0, lead_in=True, wall=2.0)` and
`thread_cutter(...)` are importable for the tools package's fit test. All z below are in the lid frame (z 0 = dome outside at r 46).

## The printed thread (definition 2.6)

Major dia 87.6, pitch 3.0, depth 1.0, flanks 45 deg, crest and root flats 0.5, single start, right hand. Hub thread z -7.0 to 0.5
(root r 42.8, crest r 43.8), 45 deg lead-in from the root at the sleeve end. Nut thread = the hub's moved 0.35 outward (crest
r 43.15, root r 44.15; flank gap 0.25), z -7.0 to -0.6, 45 deg countersinks: top r 44.55 at z -0.6, bottom r 44.85 at z -7.0.
Built as a loft of the plane section turned 15 deg per 0.125 of height. (A twist sweep was tried first: BRepExtrema returned a false
0.0 on it; on the loft it returns 0.247, the theoretical flank gap.) Proof rows THR-01 to THR-06 in the report.

## M-H01 hub

| | |
|---|---|
| Print position | Sleeve end (z -7.0) on the bed, top up. 109.7 x 112.5 x 15.3 mm, 13.3 cm3, support 11.0 cm3. Ball track, ramps, detent flanks, tongue tops, lug tops are top faces; register dia 72.50 and the thread are upright. |
| What differs and why | Printed thread instead of M87.6 x 1.5 (2.6). Relief groove filled by a 45 deg cone from (r 42.8, z -0.5) to the flange (a groove roof would hang); the thread's top 1.0 is therefore partial (the nut never comes above z -0.6). Sleeve bore r 41.85 in the thread zone (r4 42.0) so that the wall under the thread root is 0.95. The 12 lock notches 2.2 x 1.2 as r4 but run in to r 40.8 and have a 45 deg gable roof (a flat roof hung). The six ribs run down to the bed between r 36.4 and 40.8 (their r4 underside z -5.8 hung over the notches). 0.4 x 45 on the well bore's bed edge. Blocks, lugs, tongues, register, flange top and the flange's underside (clamp face) as r4. |
| Designed support | ONE piece standing on the bed: base plate r 44.6 to 59.2, 0.6 thick; 7 rings 0.5 thick at 1.35 pitch (r 45.35 to 53.45) up to 0.2 under the flange's underside; under each lug three arcs 0.5 thick at r 55.0 / 56.4 / 57.6 up to z 5.1 (0.2 under the seat), with end fins; grip tab at 150 deg. The lug undersides (twist-lock seat) and the flange's clamp face lie on it: fins 1.35 to 1.4 pitch (2.4). Removal: lift the hub straight up out of it (the rings are round the sleeve, nothing hooks). |
| Fits | Thread: see rows THR. Register dia 72.50, lug 3.0, lug underside z 5.3 and every twist-lock face: r4 numbers, unchanged (the drum adapts). |

## M-H02 clamp nut

| | |
|---|---|
| Print position | Right way up on the bayonet ring's underside (z -12.0). 124.1 x 124.1 x 11.4 mm, 16.7 cm3, support 9.2 cm3. Slot floors, dip floors and the nut's top cone are top faces or face up; the thread is upright. |
| What differs and why | Printed thread (2.6). Bayonet slots redrawn for 7.0 mm PLA ears (r4 2.0): see "For the cart package". Key posts dia 5.0 (r4 3.0) at r 58, ending at the ring's underside z -12.0 (r4 tips -14.79) so that the nut prints on one plane. Spokes run down to z -12.0 from r 36.3 to 45.9 and up at 45 deg to the roof at r 50.4; lumps dia 6 from z -12.0 to -8.0 (r4 -11.0). Lock screw axis r 42.1 (r4 42.9) with a dia 2.7 hole through the lump: its dog (dia 2.0, r 41.1 to 43.1) then passes inside the nut's thread crest r 43.15, so the hole no longer has to go up through the thread (in print that roof hung). 0.4 x 45 on the ring bore's, posts' and holes' bed edges. Top cone, collar r 45.0 (top z -0.6), lip, roof (underside) and sight notches as r4. |
| Designed support | ONE piece on the bed: plate r 45.1 to 62.3, 0.6 thick; 14 rings 0.5 thick at 1.23 pitch (r 45.6 to 61.6) up to 0.2 under the roof (the roof is 10 deg from flat: a new 1.13 mm strip every layer); a tube round each post; 0.3 clear in plan of spokes, lumps and posts; three grip tabs outside the lip. Removal: lift the nut straight up off it (posts, spokes and lumps come up out of their clearance holes). The roof is not a functional face. |
| Fits | Thread: rows THR. Ear in slot: 0.30 radial, 0.30 each side, roof 0.3 or more when riding (row BAY-02). Screw: self-cut M3 in dia 2.7 (wall 1.65 to the lump's edge, three walls). |

## For the cart package (cap M-C01 ears; numbers in the nut's own frame = r4 angles; the cap turns with the nut)

Slots (nut, 3 off): entry legs centred on 25 / 145 / 265 deg, locked (dip) centred on 45 / 165 / 285 deg; turn 20 deg counter-clockwise
seen from above, as r4. Every upright end face of a slot (leg sides, slot end, dip ends) is a plane PARALLEL to the ear's centre
line, 3.80 from it. Slot from the ring bore r 35.50 to the slot bottom r 36.50 (back wall 0.90). Leg open from the ring's underside
z -12.0. Upper pass floor z -10.8. Dip floor z -11.1 (0.3 deep) between the two planes 3.80 either side of the locked line, 30 deg
ramp on its clockwise side. Roof: 45 deg from (r 36.5, z -9.5) up to (r 35.3, z -8.3), i.e. z -9.2 at r 36.2.

Ears to draw (3 off at 45 / 165 / 285 deg of the cap frame): width 7.00 with flat flanks parallel to the ear's centre line (R0.5 or
more where they meet the chimney); tip at r 36.20 (r4 36.35); z -11.1 to -9.9 (seat on the dip floor z -11.1 as r4; 1.2 tall, r4 1.3);
0.3 x 45 chamfer on the tip's top edge. Gaps then: tip to slot bottom 0.30, each flank 0.30, top to roof 0.3 or more while riding on
the floor (lifted 0.3). The chimney passes the ring bore r 35.50: r4 chimney r 35.25 gives 0.25; the free class wants 0.30, so the
chimney may be r 35.20 there (the cart decides; it is the cart's face). Stress of a 7.0 x 1.2 ear: row BAY-03.

## For the tools package

Nut key posts: 6 posts dia 5.00 at r 58.0, at 30 + 60k deg of the nut frame (35 + 60k in the lid frame, nut locked), from the roof
down to z -12.0, 0.4 x 45 at the tip; holes in the key dia 5.6. Free room for the key: below z -12.0 nothing of the nut; above it the
key must keep 0.3 from the roof (z = -7.0 - 0.178 (r - 44.75), i.e. -9.36 at r 58, -10.07 under the lip edge r 62), from the spokes
(3.0 wide at 10 / 110 / 240 deg of the nut frame, out to r 50.4) and lumps (to r 45.9). A flat key ring r 51.0 to 61.5 can rise to
z -10.3: posts engaged 1.7; a key with a 10 deg coned top can reach 2.3 at the posts. Hub spanner seats: unchanged r4 (blocks at
90 / 205 / 330 deg, 22 / 16 / 16 deg wide; relieved flange top; R4 spanner numbers apply).

## Interfaces I changed (all to make it printable; gaps only widen)

1. Hub and nut thread: printed thread of 2.6 (pair is mine).
2. Hub: notches run in to r 40.8 with a gable roof; ribs reach z -7.0 between r 36.4 and 40.8; sleeve bore r 41.85 in z -7.0 to 0.5 (annulus area about 40 mm2 smaller there, est. 3 %).
3. Hub: relief groove filled (nothing of another part was there).
4. Nut: posts dia 5 ending z -12.0 (tools adapts: key above z -12.0).
5. Nut: spokes and lumps now reach z -12.0 (r 36.3 to 50.4 at the three spokes). NOT checked against the cap's or basket's solids.
6. Nut: lock screw axis r 42.1, hole dia 2.7 through the lump only.
7. Nut: bayonet slots for 7.0 ears (cart adapts, numbers above).
Kept as r4: hub flange underside and its edge, nut top cone, collar r 45.0 to z -0.6, every twist-lock face, register dia 72.50.

## Assembly: what the founder does differently from BUILD.md

1. Take each part off the bed with its orange support and lift the part straight up out of the support.
2. There are no gaskets G1, S7, G2, G6: the hub's flange and the nut clamp the printed dome directly, dry.
3. Screw the nut onto the hub's sleeve from below by hand; the thread is coarse (3 mm a turn), so it seats in about two turns.
4. Tighten with the printed key until the nut sits firmly on the dome and the hub does not turn when you twist it by hand; then no further (hand force on the key only).
5. Turn the nut on a little until one of its three lump holes lines up with a hub notch (one lump meets a notch every 10 deg).
6. Turn the M3 x 6 dog-point set screw into that hole from below with the 1.5 key; it cuts its own thread in the plastic. Stop when the screw's end is flush with the lump's underside, then one eighth of a turn back if it binds.
7. The cartridge cap goes in as before: push it up into the three openings, turn it 20 deg counter-clockwise (seen from above) until it drops into the dips.
8. No thread glue, no silicone anywhere on these two parts.

## Not checked / open for the lead

(filled from the full run: see the end of this file)
