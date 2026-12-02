# Hand-over, package "hubnut": M-H01 hub and M-H02 clamp nut (printed test version, PLA)

Corrected after CHECK_hubnut.md and the lead's rulings 32 to 39 (job "P-hubnut correct", 2 December). The table "Finding -> what
was done" is at the end.

Module: `proto/cad/p1/fdm/pkg_hubnut.py`. Commands (ruling 38: two commands, both must end with 0 FAILED):

1. `bash -c "ulimit -v 4500000; timeout 2400 python3 fdm/pkg_hubnut.py"`: builds both parts, writes STL / BREP / pictures, printcheck
   and slicer, then the fast check rows (fits, lock, bayonet path, PLA, walls, master faces, supports).
2. `bash -c "ulimit -v 4500000; timeout 900 python3 fdm/pkg_hubnut.py --thread"`: the thread rows THR-01 to THR-04 on the BREPs of
   the last run (12 steps of one turn; 221 s here). `--checksonly` runs the fast rows alone on the BREPs (84 s).
Last run (2 December 15:38, follow-up 2, ruling 56): command 1 about 15 min with the slicer, `package hubnut: 2 parts, 0 FAILED`,
check rows 0 FAILED (39 rows plus the info line BORE-02, 197 s); command 2 thread rows 0 FAILED (4 rows, 287 s).
`--only M-H01|M-H02 --fast --nochecks` for one part without the slicer; `--reuse` takes the bodies from the last BREPs (supports only).
Report: `proto/cad/p1/fdm/out/hubnut_report.txt`. Support tops: `fdm/out/hubnut_hub_support_tops.txt`, `hubnut_nut_support_tops.txt`.
Layer-by-layer support file (ruling 21): `fdm/out/hubnut_correct/supports.py` (the check job's script, copied) and its
`supports.json` / `supports.log`. Pictures looked at: `fdm/out/png/M-H01_hub.png`, `M-H02_clamp-nut.png`,
`fdm/out/hubnut_correct/png/` (from above and below, part alone from below, support alone; `pics.py`).
Follow-up pictures: `fdm/out/hubnut_followup/nut_part_below.png`, `nut_post_below.png`,
`nut_slot_below.png` (`pics.py` there).
`thread_ring(major_d, pitch, depth, flat, z0, z1, internal=False, radial_gap=0.0, lead_in=True, wall=2.0, lead=0.8, root_cap=None)`
and `thread_cutter(...)` are importable for the tools package's fit test (M-X20): use exactly these, with radial_gap 0.50,
root_cap 44.15 (= major/2 - depth + 0.35) and lead 0.8 on both.
All z below are in the lid frame (z 0 = dome outside at r 46).

## Follow-up of 2 December (job "P-hubnut follow-up", rulings 46 and 49; one line per change)

1. Nut: bayonet ring bore r 34.95 (was 35.50): a ring r 34.95 to 35.8, z -12.0 to -8.3, fused in before the slots are cut; the
   slots, floors, dip, ramp, roof, slot bottom r 36.50, end planes 3.80 and angles are as closed (BAY-10: the old 7.0 ear still
   sees 0.300). The bore's bed edge 0.4 x 45 moved with it. Grown material 335 mm3.
2. Nut: 0.4 x 45 chamfer at the bed-face end of each of the six key posts, now on the solid (the old cutter lay outside the post
   above z -12.0 and cut nothing). Row KEY-02: dia 4.22 at the bed face, full 19.63 mm2 (dia 5.00) from 0.4 up, all six posts.
3. Check rows: proxy cap of ruling 49 (ear 6.8 wide, tip r 36.10, chimney r 34.75) on the bayonet path (BAY-01 to -03), chimney
   to the bore and to the hub (BAY-05, -06), floor under the ears nominal / 0.20 off centre / worst (BAY-07 to -09), slots kept
   (BAY-10), ear stress at the new lever (BAY-04), the grown ring against the printed parts (BORE-01, -02).
4. HUB-02 re-run on the current printed drum: 0.300, unchanged; the hub is not changed (open point 5).
5. The thread, the hub and both supports are unchanged; none of the three items forced a change there.
6. Grown ring against the r4 parts (one-off script, not a row; `lid_glass`, `lid_hub_nut`, `lid_cartridge`, `lid_basket` built):
   r4 hub 1.30, r4 cartridge frame M-C10 1.70, carbon honeycomb 2.95, carbon cloth 3.02, lock screw 5.90, dome and G2 over 11;
   the r4 cap M-C01 overlaps 175 mm3 (its chimney r 35.25: the cart's to change, ruling 49). Printed parts (BORE-01): nearest of
   another package the dome, 10.9; the printed hub is 1.2 above (sleeve end z -7.1, ring top -8.3); the cart's printed cap
   overlaps 205 mm3 and its printed filter frame M-C10 is 1.70 away (BORE-02; cart adapts to the cap).

## Follow-up of 2 December, second (job "P-hubnut follow-up 2", ruling 56; one line per change)

1. Hub: the inner face of each of the three lug posts back out from r 51.10 to **r 51.40** (r4 51.60); z 1.0 to 8.3 and the
   block's width as before. Hub volume 13.31 cm3 (was 13.4). Nothing else of the hub changed: 99 % infill (solid), four walls,
   "10 C hotter" note, supports, thread, notches as closed.
2. HUB-02 on the printed drum (`M-FW01_lower-drum.brep`, 11:27): **0.600** through the turn (0 to 30 deg out of lock, z 0 and
   +0.4, 16 steps); limit of the row raised to 0.60 (ruling 56). HUB-03 locked overlap 0.000.
3. LUG-02: post 2.6 x 14.7 (r 51.4 to 54.0), 100 N on one lug at r 56.5: **25.5 MPa** across the layers (was 21.6); the row's
   limit is now "ruling 56: about 25 accepted (<= 26)". LUG-03: **31 N** on one lug gives 8 MPa (was 37 N).
4. Thread unchanged; THR-01 to -04 were run again anyway on the new BREPs (command 2): 0.350 / 0.000 / 0.050 / 0.900, as before.
   Hub printcheck and slicer: ok, 161 min, 29.8 g, longest bridge line 11.1 mm (was 9.9; limit 15).
5. The nut is not touched (its BREP and STL are written again by command 1 from the same code).

## The printed thread (definition 2.6, rulings 33, 34, 36)

Major dia 87.6, pitch 3.0, depth 1.0, flanks 45 deg, crest and root flats 0.5, single start, right hand.
- Hub (external): z -7.1 to 0.5, root r 42.8, crest r 43.8. Lead-in 0.8 x 45 at the sleeve end (r 43.0 at z -7.1, full crest from
  z -6.3).
- Nut (internal): the hub's thread moved **0.50** outward in radius (flank gap 0.35, ruling 36): crest r 43.30; its root is cut
  flat at **r 44.15** (it would be 44.30) so that the collar wall to r 45.0 stays 0.85 (ruling 34). Hub crest to nut root 0.35,
  hub root to nut crest 0.50. Zone z -7.0 to -0.6, out to r 44.75 (the roof's crease). Countersinks 0.8 x 45 deg at both faces:
  r 44.10 at the face to the crest r 43.30 (ruling 33).
- Full form on both: z -6.2 to -1.4 = 4.8 mm = 1.60 turns (zone overlap 6.4 mm = 2.13 turns). The 12 lock notches cut the
  sleeve's teeth locally up to their gable apex z -4.4 (12 x 2.6 mm of the 275 mm circumference, 11 %, in the lowest 2.7 mm).
Built as a loft of the plane section turned 15 deg per 0.125 of height.

Proof (second command, `--thread`, 221 s; results at the end of the report): THR-01 the nut's thread zone turned along the
helix in 12 steps of one turn (30 deg, 0.25 each): nearest distance to the hub's thread zone 0.350 at every step (limit 0.30);
THR-02 full nut against full hub assembled: overlap 0.000 mm3; THR-03 both parts 0.15 fat on every face (modelled as the nut's
thread at gap 0.076 and its root cap 0.30 lower): 0.050, it still turns; THR-04 the rest of the nut (collar, spokes, lumps) to the
rest of the hub at steps 0, 3, 6, 9: 0.900. In the first command: THR-05 zone 6.4 mm, 2.13 turns; THR-06 full form 4.8 mm,
1.60 turns; THR-07 tooth shear 0.78 MPa at 500 N (est.); THR-08 crest to root 0.350.

## M-H01 hub

| | |
|---|---|
| Print position | Sleeve end (z -7.1) on the bed, top up. 109.7 x 112.5 x 15.4 mm, 13.3 cm3, support 11.0 cm3 in three pieces; slicer 161 min, 29.8 g, longest bridge line 11.1 mm (limit 15). Hub top / ball track z 3.7, lug underside 5.3, lug top 8.3 are print z 10.8, 12.4, 15.4: on the layer grid. Ball track, ramps, detent flanks, tongue tops, lug tops are top faces; register dia 72.50 and the thread are upright. |
| Print settings | **Solid infill, four walls, 10 C hotter than the usual PLA setting** (ruling 32: the lugs are loaded across the layers). `settings` says infill 99: PrusaSlicer refuses its default gyroid pattern at 100 % (the slicer check failed on it); 99 % gyroid or 100 % rectilinear is the same part. |
| What differs and why | Printed thread (2.6) with 0.8 lead-in. Sleeve 0.1 longer (end z -7.1, r4 -7.0) so that every twist-lock height is on the 0.2 grid (C-hubnut-7); the well wall r 35.45 to 36.6 runs down to -7.1 too. Relief groove filled by a 45 deg cone from (r 42.8, z -0.5) to the flange. Sleeve bore r 41.85 in the thread zone (r4 42.0): wall 0.95 under the thread root. The 12 lock notches **2.6 wide** (r4 2.2; dog dia 2.0 + 0.30 a side, ruling 37), straight from z -7.1 to -5.7 (1.4), 45 deg gable roof over them (apex z -4.4), **0.4 x 45 on their bed edges**, run in to r 40.8. The six ribs run down to the bed between r 36.4 and 40.8. 0.4 x 45 on the well bore's bed edge. **The post under each lug thickened inward from r 51.6 to r 51.4** (z 1.0 to 8.3, over the block's width; ruling 32, set back out from r 51.1 by ruling 56). Blocks, lugs, tongues, ramps, detents, register dia 72.50, flange top and the flange's underside (clamp face) as r4. |
| Designed support | Three pieces standing on the bed, parted at 30 / 150 / 270 deg (0.4 gaps), each with a grip tab (r 59 to 66, 3 high) at 90 / 205 / 330 deg. Each: base plate r 44.6 to 59.2, 0.6 thick; 7 rings 0.5 thick at 1.35 pitch (r 45.35 to 53.45) under the flange underside (the clamp face), tops on the 0.2 grid one empty layer under the lowest face over each (print z 8.4, 8.2, 7.8, 7.4, 6.8, 6.4, 6.0); under each lug three arcs 0.5 thick at r 55.0 / 56.4 / 57.6 to print z 12.2 (lug undersides at 12.4) with end fins to 11.6. Toothed (notches 1.5 long, 0.4 deep, every 2.5, staggered) on the arcs and on the ring under the flat z 1.5; the six rings under the sloped clamp cone and spring groove are plain (see open point 3). Layer by layer (`hubnut_correct/supports.log`): no layer of the hub lies on a support (contact 0.0 mm2), none within 0.3 in plan, 272 mm2 on one empty layer, 295 mm2 over two empty layers (the sloped groove floor r 46 to 50 between rings, open point 3). Removal: lift the hub straight up out of the three pieces, pull any that stays by its tab. The lug undersides (twist-lock seat) and the clamp face are functional and lie on support: fins at 1.2 to 1.4 pitch there (2.4). | |
| Fits | Thread: rows THR. Lock notch to the dog 0.30 a side (LOCK-02). Register dia 72.50, lug 3.0, lug underside z 5.3 and every twist-lock face: r4 numbers (the drum adapts). Post's inner face r 51.40 to the printed lower drum's plunger boss (r 50.80) through the turn: 0.600 (row HUB-02, ruling 56). |

## M-H02 clamp nut

| | |
|---|---|
| Print position | Right way up on the bayonet ring's underside (z -12.0). 124.1 x 124.1 x 11.5 mm, 16.5 cm3, support 10.4 cm3 in six pieces; slicer 164 min, 32.5 g, longest bridge line 0.0 mm. Upper pass floor -10.8, dip floor -11.2, slot roof foot -9.6, thread zone -7.0 are print z 1.2, 0.8, 2.4, 5.0: on the grid. Slot floors, dip floors and the top cone are top faces; the thread is upright. |
| What differs and why | Printed thread (2.6, gap 0.50, root flat at r 44.15, countersinks 0.85). Bayonet slots redrawn for 7.0 mm PLA ears (r4 2.0): see "For the cart package"; dip 0.4 deep (r4 0.3) so that it prints on the grid (ruling 39); roof foot at z -9.6 (was -9.5). **Bayonet ring bore r 34.95 (r4 35.5; ruling 49)**: the ring is 0.55 wider inward so that each ear bears on 1.15 of floor. **Key posts dia 5.0 (r4 3.0) at r 58 end 0.6 under the top cone** (C-hubnut-1: they broke through it), from the bed face z -12.0 (r4 tips -14.79), 0.4 x 45 at their feet (ruling 46). Spokes run down to z -12.0 from r 36.3 to 45.9 and up at 45 deg to the roof at r 50.4; lumps dia 6 from z -12.0 to -8.0. Lock screw axis r 42.1 (r4 42.9) with a dia 2.7 hole through the lump. 0.4 x 45 on the ring bore's, posts' and holes' bed edges. Top cone, collar r 45.0 (top z -0.6), lip and roof (underside) as r4. The three r4 sight notches in the bore's underside (r 44.75 and in) are gone: the printed thread ring fills that zone. |
| Designed support | Six pieces on the bed, parted at the three spokes (10 / 110 / 240 deg) and half way between them (60 / 175 / 305 deg), each with a grip tab from r 62.4 (0.4 from the lip's edge) at the piece's middle. Each: plate r 44.0 to 62.3, 0.6 thick; a ring at r 44.45 under the flat z -7.0 (r 44.10 to 44.75, toothed, print z 4.8); 15 rings 0.5 thick at 1.15 pitch (r 45.65 to 61.75) under the 10 deg roof, tops on the grid (print z 4.6 down to 1.8); a tube round each post (0.3 clear, top one layer lower than the rings it crosses); 0.3 clear in plan of spokes, lumps and posts. Layer by layer: contact 0.0 mm2, 2,449 mm2 on one empty layer, 2.9 mm2 over two empty layers (was 106), 1.0 mm2 of support within 0.3 of the nut (a tube's top near a post at r 57, est. harmless: nothing within 0.25). Removal: lift the nut straight up off the six pieces (posts, spokes and lumps come up out of their clearance holes), pull any that stays by its tab. The roof is not a functional face. | |
| Fits | Thread: rows THR. Ear in slot: rows BAY. Screw: self-cut M3 in dia 2.7 (wall 1.65 to the lump's edge, three walls). |

## For the cart package (cap M-C01 ears; numbers in the lid frame with the nut locked = r4 angles + 5 deg; the cap turns with the nut)

Ruling 49 (follow-up of 2 December): the nut's ring bore is **r 34.95** (was 35.50); every other face of the bayonet is as closed
at 11:42.

Nut (3 slots): entry legs centred on 25 / 145 / 265 deg of the nut frame, locked (dip) centred on 45 / 165 / 285 deg; turn
20 deg counter-clockwise seen from above, as r4. Every upright end face of a slot (leg sides, slot end, dip ends) is a plane
PARALLEL to the ear's centre line, 3.80 from it. Ring: bore **r 34.95**, outside r 37.4, underside z -12.0 (bed face, 0.4 x 45 on
the bore's edge there: r 35.35 at z -12.0 to r 34.95 at z -11.6), top z -8.3. Slot from the bore r 34.95 to the slot bottom
r 36.50 (back wall 0.90). Leg open from the ring's underside z -12.0. Upper pass floor z -10.8. **Dip floor z -11.2 (0.4 deep)**
from the plane 4.10 clockwise of the locked line to the plane 3.80 counter-clockwise of it; 30 deg ramp up from the 4.10 plane on
the clockwise side. Roof: 45 deg from (r 36.5, z -9.6) up to (r 35.2, z -8.3); inside r 35.2 the slot is open up to the ring's
top z -8.3 all along the path (nothing of the ring above a floor there). The floors are 1.55 wide (r 34.95 to 36.50).

Cap to draw (3 ears at 45 / 165 / 285 deg of the cap frame):
- Chimney outside **r 34.75** from just under the ears (the proxy starts at z -11.6) to its top z 8.25: locating gap 0.20 in the
  bore r 34.95 (BAY-05: 0.200 below the nut, seated and riding); it clears the hub's well bore r 35.45 by 0.70 (BAY-06, printed hub).
- Ears **6.80 wide** with flat flanks parallel to the ear's centre line, 3.40 from it (R0.5 or more where they meet the chimney);
  tip an arc **r 36.10** about the lid axis; **z -11.2 to -10.0** (seat on the dip floor z -11.2); 0.3 x 45 chamfer on the tip's top
  edge, turned about the lid axis (it follows the tip's arc to the flanks).
- Gaps (rows BAY, proxy ear and chimney of these numbers on the printed nut): path up the leg, 20 deg turn lifted 0.4, drop into the
  dip: overlap 0.000 mm3 in 54 steps (BAY-01); flanks 0.40 to the slot ends, tip 0.40 to the slot bottom: seated, nearest face
  other than the dip floor 0.400 (BAY-02); riding on the upper floor, nearest face other than the floor 0.400 (BAY-03).
- **Floor under a seated ear: 1.15 radial** (bore r 34.95 to tip r 36.10), **bearing area 7.8 mm2 per ear**, 23 mm2 on three
  (BAY-07). Cap 0.20 off centre away from one ear: 0.95, 6.5 mm2 (BAY-08). Ear tip 0.15 short, bore 0.15 large and the cap shifted
  0.35 by the larger play: 0.50, 3.4 mm2 (BAY-09): exactly ruling 49's limit 0.5; a chimney 0.15 thin as well leaves 0.35 (est.,
  not modelled). The cart's own proof rows (ruling 49) must run on its real cap.
- Ear stress (BAY-04, info, the cart's part): 6.8 x 1.2, lever 0.78 from the chimney face to the middle of the floor: 23.7 MPa in
  the layers at 50 N on ONE ear (beam formula; L/h 0.65, so conservative), 20 MPa at 42 N on one ear, shear 6.1 MPa. With the
  old 7.0 ear on a chimney r 35.30 it was 17.9 (lever 0.60). The cart or the lead rules on the load.
- The grown ring (r 34.95 to 35.5, 335 mm3) overlaps the cart's current printed cap M-C01 (BREP in `fdm/out/brep` at the final run) by 205 mm3 and the r4 cap
  by 175 mm3: their chimney is still r 35.25 / 35.30 there. That is the cart's to change (ruling 49); nothing else touches it
  (BORE-01, see "Follow-up of 2 December").

## For the tools package

Nut key posts (follow-up of 2 December, ruling 46 / C-tools-9: the chamfer is now on the solid, row KEY-02): 6 posts dia 5.00 at
r 58.0, at 30 + 60k deg of the nut frame (35 + 60k in the lid frame, nut locked), from the roof down to z -12.0; **0.4 x 45 at
the foot: dia 4.20 at z -12.0 (section 14.0 mm2), full dia 5.00 from z -11.6 up** (19.6 mm2). Holes in the key dia 5.6 (0.30 a
side on the full post); a key that sits on z -12.0 or higher engages the full dia 5.0 above z -11.6. Free room for the key: below z -12.0
nothing of the nut; above it the key must keep 0.3 from the roof (z = -7.0 - 0.178 (r - 44.75), i.e. -9.36 at r 58, -10.07 under
the lip edge r 62), from the spokes (3.0 wide at 10 / 110 / 240 deg of the lid frame, out to r 50.4) and lumps (to r 45.9). A flat
key ring r 51.0 to 61.5 can rise to z -10.3: posts engaged 1.7.
Hub spanner seats: r4 blocks at 90 / 205 / 330 deg, 22 / 16 / 16 deg wide; **the post under each lug now reaches in to r 51.4**
(r4 51.6; it was r 51.1 until ruling 56): a spanner that grips the blocks from inside must stay outside r 51.1 (a spanner drawn
to stay outside r 50.8 keeps 0.6). The nut is tightened with the printed key
while the printed spanner holds the hub (assembly line 4).
Fit test M-X20: thread_ring as written at the top (gap 0.50, root cap 44.15, lead-ins 0.8); lock notch 2.6 for the dog dia 2.0.

## Interfaces I changed (all to make it printable; gaps only widen, except where a line says otherwise)

1. Hub and nut thread: printed thread of 2.6, gap 0.50, nut root flat at r 44.15, hub lead-in 0.8, nut countersinks 0.85 (pair is mine).
2. Hub: sleeve end z -7.1 (r4 -7.0): the hub and its well wall reach 0.1 lower. Room below it: nut spokes and lumps (top z -8.0)
   0.9 below; nut bayonet ring (top -8.3) 1.2 below. **This narrows the gap to the nut by 0.1** (my pair).
3. Hub: 12 lock notches 2.6 wide (r4 2.2) from z -7.1 to -5.7 with a 45 deg gable roof to -4.4 and 0.4 chamfers, run in to r 40.8; ribs reach
   z -7.1 between r 36.4 and 40.8; sleeve bore r 41.85 in z -7.1 to 0.5.
4. Hub: relief groove filled (nothing of another part was there).
5. **Hub: post under each lug from r 51.4 (r4 51.6), z 1.0 to 8.3, over each block's width (rulings 32, 56). This narrows the room
   for the drum's plunger boss (r4 to r 50.8): 0.60 left (row HUB-02 on the printed drum).**
6. Nut: posts dia 5 ending z -12.0 and 0.6 under the top cone (tools adapts: key above z -12.0).
7. Nut: spokes and lumps reach z -12.0 (r 36.3 to 50.4 at the three spokes).
8. Nut: lock screw axis r 42.1, hole dia 2.7 through the lump only.
9. Nut: bayonet slots for 7.0 ears, dip floor z -11.2 (0.4 deep), roof foot z -9.6 (cart adapts, numbers above).
10. Nut: bayonet ring bore r 34.95 (r4 35.5; ruling 49, follow-up of 2 December). **This narrows the room for the cap's chimney**
    (r4 r 35.25): the cart draws the chimney r 34.75 there (ruling 49). Nothing else is within 1.3 of the grown ring (BORE-01).
Kept as r4: hub flange underside and its edge, nut top cone (row NUT-01: 0 mm3 above it), collar r 45.0 to z -0.6, every
twist-lock face except the post's inner face (line 5), register dia 72.50.

## Assembly: what the founder does differently from BUILD.md

1. Print the hub with 99 % gyroid (or 100 % rectilinear) infill, four walls and 10 C hotter than your usual PLA setting.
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

1. **Nut root cut flat at r 44.15** instead of the hub's thread moved 0.50 (root r 44.30): needed to keep the collar wall at 0.85
   (ruling 34; 0.70 otherwise). Hub crest to nut root 0.35 nominal, 0.05 with both parts 0.15 fat (THR-08, THR-03). Lead to rule.
2. **Full-form engagement 1.60 turns (4.8 mm), not 1.8** (ruling 33): the nut's zone is z -7.0 to -0.6 (r4 collar top and roof);
   0.8 countersinks at both ends take 1.6 mm. More needs a taller collar or the nut's thread zone below the roof (interface
   changes). Shear at 500 N: 0.78 MPa (THR-07): strength is not the issue.
3. **Teeth only under level faces** (lug undersides, flat rings). Under the 16 to 17 deg clamp cone and spring groove and the
   nut's 10 deg roof the fins are plain: with teeth printcheck failed (375 and 721 slope places). Their contact is a line along each
   fin's low edge through one empty layer (est. it lets go like the teeth). Lead to rule whether that meets ruling 20.
   **Ruling 21 is not fully met under the hub's sloped faces:** flat fin tops on the grid leave 295 mm2 of the spring groove's
   floor (r 46 to 50) over two empty layers (the check job measured 0.0 on the old off-grid tops). Fin tops that follow the slope
   0.2 under it (tried) gave thin top slivers and 375 slope places in printcheck. The groove floor is not a clamp face (the
   clamp cone starts at r 50.2). Lead to rule.
4. **LUG-02 25.5 MPa across the layers** at 100 N on one lug with the post at r 51.4 (ruling 56; lever from the post's middle,
   r 52.7; the lead's ~25 est.). 31 N on one lug keeps 8 MPa. Assembly line 8 says lift gently. Beam formula only (est.).
5. **HUB-02 (ruling 56 done): the posts' inner faces r 51.40 are 0.600 from the printed drum's plunger bosses** (face r 50.80)
   through the turn (0 to 30 deg out of lock, z 0 and +0.4, 16 steps) on the drum BREP `M-FW01_lower-drum.brep` (written 11:27).
   With both parts 0.15 fat: 0.30 (est., not modelled). The row measures the added post sector only; the drum's own path rows
   (ruling 29) were not re-run on the printed hub.
6. **Sleeve end z -7.1**: the hub is 0.1 nearer the nut's spokes and lumps (THR-04) and the r4 cartridge cap; the hub against
   the r4 cap / nozzle ring / basket was NOT re-run (the check job had hub / r4 cap 0.20 somewhere: if that is at the sleeve end
   it is now 0.10). The lead's whole-lid run must look at it.
7. **Nut spokes and lumps lowered 0.3 inside r 44.75** (the bore cut goes 0.3 into their tops): only clearance grows.
8. The bayonet rows use my proxy cap (ruling 49: ear 6.8 x 1.2, tip r 36.10, z -11.2 to -10.0, 0.3 x 45 turned chamfer; chimney
   r 34.75 from z -11.6 to 8.25); the cart's real cap must be re-run against `M-H02_clamp-nut.brep`. BAY-09 sits exactly on
   ruling 49's 0.5; BAY-04 (ear bending at 50 N on one ear) is 23.7 MPa by the beam formula: the cart or the lead rules.
9. Support pieces' face area: from printcheck's on-gap area (hub 888 mm2 in 3 pieces, about 300 each; nut 4125 mm2 in 6, the two
   50 deg pieces about 560, the four 65 deg pieces about 750, est. by volume share). The removal of the plain (untoothed) fins under
   the clamp face is not tested; the clamp face may need a flat blade.
10. Loads in THR-07, BAY-04, KEY-01 and LUG are estimates (500 N, 50 N, 3 N m on 2 posts, 100 N); no test numbers exist.
11. STL tessellation: both STLs are written at 0.005 / 0.03 by this module (ruling 35); the release copies them.
12. Not run: the slicer's G-code was not opened (bridge lines are from slicecheck only); sections through the print files.
13. Air path (rulings 11, 41): AIR-01 measures only the open annulus inside the hub's sleeve at z -3.0 (printed 1253 mm2 against
    r4 1289 mm2, -2.8 %: bore r 41.85 in the thread zone, r4 42.0). The ring between the pilot sleeve's skirt and the hub's bore
    and the six windows (ruling 41) were not measured here: the hub's faces above z 0.5 are r4; the audit measures the ring.

## Finding -> what was done

| finding | what was done | evidence |
|---|---|---|
| C-hubnut-1 MAJOR, posts through the top cone | Each post cut 0.6 under the r4 top cone (`post_skin`); the post still fuses with the roof (roof -9.36 at r 58, post top -8.9 to -9.4). | NUT-01: printed minus r4 above the cone 0.000 mm3 (r4 itself has 1.08 mm3 there: the collar foot's R0.2); NUT-02 nut / printed dome overlap 0.000; picture M-H02 shows no marks on the cone. |
| C-hubnut-2 MAJOR, command does not finish | Ruling 38: two commands (top of this file). The fast rows take about 1.5 min; the thread rows run alone with `--thread`. | Both commands' results at the end of `hubnut_report.txt`. |
| C-hubnut-3 MAJOR, lock notch r4-tight | Notch 2.6 wide (dog 2.0 + 0.30 a side), 0.4 x 45 on its bed edges, straight part 1.4 (to -5.7) so that the dog's top edge keeps 0.42 from the gable. Assembly 5 and 6 rewritten (look through the hole; if it stops, back out and move the nut a hair). | LOCK-01 overlap 0, LOCK-02 0.300 (limit 0.30), LOCK-05 dog 1.1 into the notch. |
| C-hubnut-4 MAJOR, supports (rulings 20, 21), partly | Hub: three pieces (parted at 30 / 150 / 270 deg, 0.4 gaps), nut: six (at the spokes and half way), each with a tab. Every fin top on the 0.2 grid, one empty layer under the lowest face over it (`grid_top`). Toothed tops (1.5 notches every 2.5, 0.4 deep, staggered) on every fin under a LEVEL face (lug arcs, the hub's flat ring z 1.5, the nut's flat z -7.0); fins under the sloped clamp cone (17 deg), spring groove (16 deg) and nut roof (10 deg) are plain: toothed there, printcheck found 375 to 721 slope places (bands of the face over the notches with nothing two layers below); a flat fin top under a sloped face meets it only along its low edge. (d) nut: 2.9 mm2 over two empty layers (was 106). Hub: 295 mm2 of the sloped groove floor over two empty layers (open point 3). (e) gone: with the hub's bed at -7.1 no face of either part lies on a layer mid-plane; contact 0.0 mm2 at the mid-plane and +-0.03. | SUP-hub, SUP-nut rows (0 off grid); `hubnut_correct/supports.log`; pictures. |
| C-hubnut-5 MAJOR, rulings 32, 33 | Post under each lug from r 51.1 (z 1.0 to 8.3), r 51.4 since ruling 56; `settings` infill 100, walls 4; note "10 C hotter"; lead-ins 0.8 on the hub and both nut faces. | LUG-02 25.5 MPa with the post at r 51.4 (ruling 56; it was 21.6 at r 51.1), LUG-03 31 N on one lug at 8 MPa; HUB-02 0.600 to the printed drum through the turn; THR-06. |
| C-hubnut-6 MAJOR, thread gap | Gap 0.50 (ruling 36, RULES); nut root flat at r 44.15 (see "Not checked" 1). | THR-01 to THR-04, THR-08. |
| C-hubnut-7 MINOR, half layers | Hub bed at -7.1: hub top 10.8, lug underside 12.4, lug top 15.4. Nut: dip floor -11.2 (0.8, dip 0.4 deep), upper floor 1.2, roof foot -9.6 (2.4). | Part down faces in `hubnut_correct/supports.log`. |
| C-hubnut-8 MINOR, tab welded to the lip | Nut tabs from r 62.4 (0.4 from the lip's edge in plan; at the bed they join the plate). | picture. |
| C-hubnut-9 MINOR, ear ledge 0.70 | "For the cart package": chimney centred in the ring bore with the locating gap 0.20 (r 35.30). | text. |
| C-hubnut-10 MINOR, hub not held | Assembly 4: printed spanner holds the hub, key turns the nut, feel given. | text. |
| C-hubnut-11 MINOR, support count | `remove` and this file: hub three pieces, nut six. | `hubnut_parts.json`. |
| C-hubnut-12 MINOR, THR-05 length | Row THR-06 now: full form -6.2 to -1.4 = 4.8 mm, 1.60 turns (nut countersinks 0.8 at both faces; the hub is full from -6.3). | THR-06. |
| (new) ear proxy | The flat tip chamfer of the old proxy ear left square corners 0.24 from the roof; chamfer now turned about the axis, and the cart text says so. | BAY-03. |
| (new) open mesh at the nut's crease | Thread ring cut back to the roof's crease r 44.75 (r 44.5 left a sliver of the r4 sight notch at 40 deg); support fins shifted off the post clearance radius. | printcheck: closed mesh. |

