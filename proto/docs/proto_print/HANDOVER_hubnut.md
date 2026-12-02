# Hand-over, package "hubnut": M-H01 hub and M-H02 clamp nut (printed test version, PLA)

Corrected after CHECK_hubnut.md and the lead's rulings 32 to 39 (job "P-hubnut correct", 2 December). The table "Finding -> what
was done" is at the end.

Module: `proto/cad/p1/fdm/pkg_hubnut.py`. Commands (ruling 38: two commands, both must end with 0 FAILED):

1. `bash -c "ulimit -v 4500000; timeout 2400 python3 fdm/pkg_hubnut.py"`: builds both parts, writes STL / BREP / pictures, printcheck
   and slicer, then the fast check rows (fits, lock, bayonet path, PLA, walls, master faces, supports).
2. `bash -c "ulimit -v 4500000; timeout 2400 python3 fdm/pkg_hubnut.py --thread"`: the thread rows THR-01 to THR-04 on the BREPs of
   the last run (12 steps of one turn, about 2 min a step). `--checksonly` runs the fast rows alone on the BREPs.
`--only M-H01|M-H02 --fast --nochecks` for one part without the slicer; `--reuse` takes the bodies from the last BREPs (supports only).
Report: `proto/cad/p1/fdm/out/hubnut_report.txt`. Support tops: `fdm/out/hubnut_hub_support_tops.txt`, `hubnut_nut_support_tops.txt`.
Layer-by-layer support file (ruling 21): `fdm/out/hubnut_correct/supports.py` (the check job's script, copied) and its
`supports.json` / `supports.log`.
`thread_ring(major_d, pitch, depth, flat, z0, z1, internal=False, radial_gap=0.0, lead_in=True, wall=2.0, lead=0.8, root_cap=None)`
and `thread_cutter(...)` are importable for the tools package's fit test (M-X20): use exactly these, with radial_gap 0.50,
root_cap = major/2 - 1.0 + 0.85 (here 44.15) and lead 0.8 (external) / 0.85 (internal).
All z below are in the lid frame (z 0 = dome outside at r 46).

## The printed thread (definition 2.6, rulings 33, 34, 36)

Major dia 87.6, pitch 3.0, depth 1.0, flanks 45 deg, crest and root flats 0.5, single start, right hand.
- Hub (external): z -7.1 to 0.5, root r 42.8, crest r 43.8. Lead-in 0.8 x 45 at the sleeve end (r 43.0 at z -7.1, full crest from
  z -6.3).
- Nut (internal): the hub's thread moved **0.50** outward in radius (flank gap 0.35, ruling 36): crest r 43.30; its root is cut
  flat at **r 44.15** (it would be 44.30) so that the collar wall to r 45.0 stays 0.85 (ruling 34). Hub crest to nut root 0.35,
  hub root to nut crest 0.50. Zone z -7.0 to -0.6. Countersinks 45 deg from r 44.15 at both faces to the crest r 43.30:
  0.85 from each face (ruling 33 says 0.8: a cone from r 44.10 would leave a 0.05 sliver on the root face).
- Full form on both: z -6.15 to -1.45 = 4.70 mm = 1.57 turns (zone overlap 6.4 mm = 2.13 turns).
Built as a loft of the plane section turned 15 deg per 0.125 of height.

{THREAD_ROWS}

## M-H01 hub

| | |
|---|---|
| Print position | Sleeve end (z -7.1) on the bed, top up. {HUB_SIZE}. Hub top / ball track z 3.7, lug underside 5.3, lug top 8.3 are print z 10.8, 12.4, 15.4: on the layer grid. Ball track, ramps, detent flanks, tongue tops, lug tops are top faces; register dia 72.50 and the thread are upright. |
| Print settings | **100 % infill, four walls, 10 C hotter than the usual PLA setting** (ruling 32: the lugs are loaded across the layers). |
| What differs and why | Printed thread (2.6) with 0.8 lead-in. Sleeve 0.1 longer (end z -7.1, r4 -7.0) so that every twist-lock height is on the 0.2 grid (C-hubnut-7); the well wall r 35.45 to 36.6 runs down to -7.1 too. Relief groove filled by a 45 deg cone from (r 42.8, z -0.5) to the flange. Sleeve bore r 41.85 in the thread zone (r4 42.0): wall 0.95 under the thread root. The 12 lock notches **2.6 wide** (r4 2.2; dog dia 2.0 + 0.30 a side, ruling 37), straight from z -7.1 to -5.9 (1.2), 45 deg gable roof over them, **0.4 x 45 on their bed edges**, run in to r 40.8. The six ribs run down to the bed between r 36.4 and 40.8. 0.4 x 45 on the well bore's bed edge. **The post under each lug thickened inward from r 51.6 to r 51.1** (z 1.0 to 8.3, over the block's width; ruling 32). Blocks, lugs, tongues, ramps, detents, register dia 72.50, flange top and the flange's underside (clamp face) as r4. |
| Designed support | {HUB_SUPPORT} |
| Fits | Thread: rows THR. Lock notch to the dog 0.30 a side (LOCK-02). Register dia 72.50, lug 3.0, lug underside z 5.3 and every twist-lock face: r4 numbers (the drum adapts). Post thickening to the printed lower drum's plunger boss through the turn: row HUB-02. |

## M-H02 clamp nut

| | |
|---|---|
| Print position | Right way up on the bayonet ring's underside (z -12.0). {NUT_SIZE}. Upper pass floor -10.8, dip floor -11.2, slot roof foot -9.6, thread zone -7.0 are print z 1.2, 0.8, 2.4, 5.0: on the grid. Slot floors, dip floors and the top cone are top faces; the thread is upright. |
| What differs and why | Printed thread (2.6, gap 0.50, root flat at r 44.15, countersinks 0.85). Bayonet slots redrawn for 7.0 mm PLA ears (r4 2.0): see "For the cart package"; dip 0.4 deep (r4 0.3) so that it prints on the grid (ruling 39); roof foot at z -9.6 (was -9.5). **Key posts dia 5.0 (r4 3.0) at r 58 end 0.6 under the top cone** (C-hubnut-1: they broke through it), from the bed face z -12.0 (r4 tips -14.79). Spokes run down to z -12.0 from r 36.3 to 45.9 and up at 45 deg to the roof at r 50.4; lumps dia 6 from z -12.0 to -8.0. Lock screw axis r 42.1 (r4 42.9) with a dia 2.7 hole through the lump. 0.4 x 45 on the ring bore's, posts' and holes' bed edges. Top cone, collar r 45.0 (top z -0.6), lip, roof (underside) and sight notches as r4. |
| Designed support | {NUT_SUPPORT} |
| Fits | Thread: rows THR. Ear in slot: rows BAY. Screw: self-cut M3 in dia 2.7 (wall 1.65 to the lump's edge, three walls). |

## For the cart package (cap M-C01 ears; numbers in the lid frame with the nut locked = r4 angles + 5 deg; the cap turns with the nut)

Slots (nut, 3 off): entry legs centred on 25 / 145 / 265 deg of the nut frame, locked (dip) centred on 45 / 165 / 285 deg; turn
20 deg counter-clockwise seen from above, as r4. Every upright end face of a slot (leg sides, slot end, dip ends) is a plane
PARALLEL to the ear's centre line, 3.80 from it. Slot from the ring bore r 35.50 to the slot bottom r 36.50 (back wall 0.90).
Leg open from the ring's underside z -12.0. Upper pass floor z -10.8. **Dip floor z -11.2 (0.4 deep)** from the plane 4.10
clockwise of the locked line to the plane 3.80 counter-clockwise of it; 30 deg ramp up from the 4.10 plane on the clockwise side.
Roof: 45 deg from (r 36.5, z -9.6) up to (r 35.2, z -8.3).

Ears to draw (3 off at 45 / 165 / 285 deg of the cap frame): width 7.00 with flat flanks parallel to the ear's centre line (R0.5 or
more where they meet the chimney); tip an arc r 36.20 about the lid axis (r4 36.35); **z -11.2 to -10.0** (seat on the dip floor
z -11.2: the cap body stays where r4 has it, the ear's underside is 0.1 lower on the cap than r4's -11.1); 0.3 x 45 chamfer on the
tip's top edge. Gaps then (rows BAY): tip to slot bottom 0.30, each flank 0.30, top to roof 0.3 or more while riding on the upper
floor (lifted 0.4). **Centre the chimney in the nut's ring bore r 35.50 with the locating gap 0.20 (chimney r 35.30 there)**
(C-hubnut-9, ruling 39), so that each ear bears on its full 0.70 x 7.0 ledge. Stress of a 7.0 x 1.2 ear: row BAY-04.

## For the tools package

Nut key posts: 6 posts dia 5.00 at r 58.0, at 30 + 60k deg of the nut frame (35 + 60k in the lid frame, nut locked), from the
roof down to z -12.0, 0.4 x 45 at the foot (print bed edge); holes in the key dia 5.6. Free room for the key: below z -12.0
nothing of the nut; above it the key must keep 0.3 from the roof (z = -7.0 - 0.178 (r - 44.75), i.e. -9.36 at r 58, -10.07 under
the lip edge r 62), from the spokes (3.0 wide at 10 / 110 / 240 deg of the lid frame, out to r 50.4) and lumps (to r 45.9). A flat
key ring r 51.0 to 61.5 can rise to z -10.3: posts engaged 1.7.
Hub spanner seats: r4 blocks at 90 / 205 / 330 deg, 22 / 16 / 16 deg wide; **the post under each lug now reaches in to r 51.1**
(r4 51.6): a spanner that grips the blocks from inside must stay outside r 50.8. The nut is tightened with the printed key
while the printed spanner holds the hub (assembly line 4).
Fit test M-X20: thread_ring as written at the top (gap 0.50, root cap, lead-ins); lock notch 2.6 for the dog dia 2.0.

## Interfaces I changed (all to make it printable; gaps only widen, except where a line says otherwise)

1. Hub and nut thread: printed thread of 2.6, gap 0.50, nut root flat at r 44.15, hub lead-in 0.8, nut countersinks 0.85 (pair is mine).
2. Hub: sleeve end z -7.1 (r4 -7.0): the hub and its well wall reach 0.1 lower. Room below it: nut spokes and lumps (top z -8.0)
   0.9 below; nut bayonet ring (top -8.3) 1.2 below. **This narrows the gap to the nut by 0.1** (my pair).
3. Hub: 12 lock notches 2.6 wide (r4 2.2) from z -7.1 to -5.9 with a gable roof and 0.4 chamfers, run in to r 40.8; ribs reach
   z -7.1 between r 36.4 and 40.8; sleeve bore r 41.85 in z -7.1 to 0.5.
4. Hub: relief groove filled (nothing of another part was there).
5. **Hub: post under each lug from r 51.1 (r4 51.6), z 1.0 to 8.3, over each block's width (ruling 32). This narrows the room for
   the drum's plunger boss (r4 to r 50.8): 0.30 left (row HUB-02 on the printed drum).**
6. Nut: posts dia 5 ending z -12.0 and 0.6 under the top cone (tools adapts: key above z -12.0).
7. Nut: spokes and lumps reach z -12.0 (r 36.3 to 50.4 at the three spokes).
8. Nut: lock screw axis r 42.1, hole dia 2.7 through the lump only.
9. Nut: bayonet slots for 7.0 ears, dip floor z -11.2 (0.4 deep), roof foot z -9.6 (cart adapts, numbers above).
Kept as r4: hub flange underside and its edge, nut top cone (row NUT-01: 0 mm3 above it), collar r 45.0 to z -0.6, every
twist-lock face except the post's inner face (line 5), register dia 72.50.

## Assembly: what the founder does differently from BUILD.md

1. Print the hub with 100 % infill, four walls and 10 C hotter than your usual PLA setting.
2. Take each part off the bed with its orange supports, lift the part straight up out of them, then pull out any piece that stays
   in by its tab (hub: three pieces, nut: six). Scrape any whisker off the hub's lug undersides with a flat blade.
3. There are no gaskets G1, S7, G2, G6: the hub's flange and the nut clamp the printed dome directly, dry.
4. Screw the nut onto the hub's sleeve from below by hand; the thread is coarse (3 mm a turn). Then hold the hub with the printed
   spanner from above (lid on its side, or a second person holds the spanner) and turn the nut with the printed key until the
   hub's flange no longer turns on the dome when you twist the hub by its lugs with your fingers; then stop.
5. Turn the nut on a little until one of its three lump holes lines up with a hub notch (one lump meets a notch every 10 deg).
   Look up through the lump's hole: you must see the notch's slot, not the sleeve's end face.
6. Turn the M3 x 6 dog-point set screw into that hole from below with the 1.5 key; it cuts its own thread in the plastic. Stop when
   the screw's end is flush with the lump's underside. If it stops before that, turn it back out, move the nut a hair and try again.
7. The cartridge cap goes in as before: push it up into the three openings, turn it 20 deg counter-clockwise (seen from above)
   until it drops into the dips.
8. Lift the lid by its head gently, never yank it: the hub's lugs are loaded across the layers. A lug that snaps: glue it with
   superglue, or print the hub again (about 2.5 h).
9. No thread glue, no silicone anywhere on these two parts.

## Not checked / open for the lead

{OPEN}

## Finding -> what was done

{TABLE}
