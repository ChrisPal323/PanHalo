# Hand-over LID, cut for the Creality K1 (A1, A17, A2, A18, A3)

The dome and the pan rim were too large for a 220 x 220 bed. Each is now four quarters: the dome is A1 twice and A17 twice, the pan rim is A2 twice and A18 twice.
Nothing of this has been printed. Every fit below is a computer check on the drawn shapes and on the slicer's lines; say "should" until a print has shown it.

`python3 pkg_lid.py [A1 A2 A3 A17 A18]` writes the files (about 1 minute), `python3 check_lid.py` runs the proofs below (about 10 minutes, 174 rows),
`python3 integrate.py build`, `clash` and `move` put the whole lid together and move it.

## 1. Parts and settings
ABS, 0.2 layers, 0.4 nozzle, closed chamber, bed 100 degrees. **Switch the slicer's own supports off** for all five files. No skirt. Every file fits the bed as it is exported; do not scale.
Use the slicer's normal ("Arachne") walls, as Creality Print, OrcaSlicer and PrusaSlicer do by default.

| No | File | Print | On the bed | Print position | Settings | Time, weight each (PrusaSlicer; brim, strips and breakaway pieces included) | In the file besides the part |
|---|---|---|---|---|---|---|---|
| A1 | A1_dome-quarter-a.stl | **2** | 124.7 x 178.0 with its brim (file 94.7 x 148.0), 139.6 high | standing on its flat cut face, as exported | 4 walls, 30 % infill, **slicer brim 15**, **minimum layer time 10 to 12 s with slow-down on** | 5 h 27, 61.1 g | 3 breakaway pieces: one thin sheet in the quarter-round of the hole, two fins on the hollow side |
| A17 | A17_dome-quarter-b.stl | **2** | 124.7 x 175.6 with its brim (file 94.7 x 145.6), 139.6 high | as A1 | as A1 | 5 h 26, 60.9 g | 3, as A1 |
| A2 | A2_rim-quarter-with-catch.stl | **2** | 191.8 x 178.3, 9.4 high | upside down, flat top on the bed, as exported | 3 walls, 15 % infill, **slicer brim 0** (the brim is drawn into the file) | 2 h 49, 34.5 g | 3 one-layer strips: the brim |
| A18 | A18_rim-quarter-plain.stl | **2** | 178.3 x 191.8, 9.4 high | as A2 | as A2 | 2 h 48, 34.4 g | 3, as A2 |
| A3 | A3_spring-ring.stl | 1 | 106.8 x 106.8, 9.1 high | upside down, ring flat on the bed | **8 walls** (the ring is then solid) | 48 min, 7 g (not changed) | nothing |

The four dome quarters and the four rim quarters together: 33.0 h and 382 g. The whole set of 18 files (22 pieces): 62.3 h, 694 g.
out/print_times.json is the reference for times and weights; out/lid.json now carries the same numbers (both sliced with the brim). In lid.json, `size` is the part alone, `file_size` the file with its extra pieces, `on_bed` the file with its slicer brim.

**Why the rim's brim is in the file.** Cut into quarters, the groove for the dome's foot is open at both ends, so a slicer counts it as "outside" and lays its brim into it: about 1100 mm2 of skin
in the groove, the lug openings and round the catch arm of every quarter (it covers the groove from both edges but for 0.65 in the middle). The strips in the file lie only where a knife can run along an open edge. **Do not add a slicer brim to A2 or A18.**

**Why the dome's brim is 15.** A dome quarter leans: its weight centre lies 14.4 beside the face it stands on. A brim of 15 puts it just inside the brim's outline. The two fins are now tied to the wall by four small necks each, so they prop the quarter from the first layer on.
The last 4 mm of a dome quarter are very small layers (down to 15 mm of line); without the minimum layer time they should come out soft.

**After printing a dome quarter (A1, A17):**
- Cut the brim off along the cut face, inside and outside. The face has a 0.3 edge all round, which the knife can follow.
- The sheet under the edge of the hole: push its middle toward the hollow side, then the other way; it should break off in one piece. One empty layer lies between it and the arch.
- The two fins: bend each to and fro until its four necks break (they are 0.8 x 0.6 each, at 8, 18, 28 and 42 above the bed). Scrape the eight marks flush with a knife.
- The strap (A1 only) must spring: it is joined to the wall only beyond 2.5 from the cut face. If it sticks to the wall nearer the face, slide a blade between strap and wall.
- **Try a piece of 1.75 filament in every pin hole before any glue** (five holes a quarter: the two straight holes in the face that lay on the bed, the straight hole in the upright face, and the two slanted holes). It should go in with the fingers.
  The holes are drawn 2.1; on the slicer's lines they come out 2.00 (measured on a slice of A1, Arachne walls), so a pin has about 0.12 of play a side. Only if a pin does not go in, turn a 2.0 drill through that hole by hand; the slanted holes can only be reached before seam A is glued.

**After printing a rim quarter (A2, A18):** cut the three strips off with a knife: along the outer round edge, along the inner round edge, one straight cut along the cut face at the socket end
(this opens the mouths of the sockets and the end of the groove), and one straight cut across the tips of each pair of prongs. The round edges and the cut face have 45 degree edges for the knife to follow.
Nothing lies in the groove, in the lug openings, round the catch arm, inside the sockets or between the prongs. The first three layers of keys and sockets stand back 0.3, 0.2 and 0.1.
On the seat side, the wall between the inner socket and the step of the seats ends in a thin edge; if it comes out ragged, trim it.

## 2. The joints
**Dome, seam A (the faces that lay on the bed; in the closed dome it runs left to right, at 90 and 270 degrees; the plane x = 0 in the code).** Nothing can stick out of a face that lies on the bed, so this seam uses short pieces of filament:
two straight pins on each side of the hole (at 60 and 112 from the middle) line the faces up and set them flush; two **slanted** pins on each side, pushed in from the inside after closing,
cross the seam in two different directions. With them in, the quarters should not come apart any more: held by shape, not by friction. All bosses are on the inside; the outside is untouched.
The pins stop the seam after 0.2 to 0.3 of play; they do not pull it shut.

**Dome, seam B (the faces that stood upright; it runs front to back, at 0 and 180 degrees; the plane y = 0 in the code).** One straight pin on each side of the hole (at 60 from the middle) sets the faces flush.
Further out (at 91) a printed strap of A1 reaches over the inside of A17; its tooth drops into a shallow pocket of A17 with a **click**. The strap also stops A17 from standing inward.
Two straps, 180 mm apart, hold the two halves together. The tooth has 0.6 of room: it should click even if the printer lays its lines 0.10 too wide a side (0.2 of room is then left).
The price: a clicked strap holds the seam only to within 0.6. It is a catch, not a clamp: **tape holds the seam shut while the glue sets.**

**Pins:** 10 pieces of 1.75 filament, each 12 mm long (8 for seam A, 2 for seam B). In its hole a pin has about 0.12 of play a side (0.175 as drawn), so two quarters can stand up to 0.25 out of line (0.35 as drawn); press the outsides flush with the fingers while taping.

**Pan rim: four joints, at 0, 90, 180 and 270 degrees.** Each quarter has two fork keys on one end and two sockets on the other. A key is two prongs with a hook on the outside of each; it goes right through the rim.
The quarters are pressed together **straight down** on a table. The hooks are 0.2 larger than their sockets, so each prong bends in by 0.2: a light press fit. Pulled apart in the rim's plane, the hooks should hold (0.2 of play).
A tongue between the prongs stops them from bending far enough to let go. The keys lie clear of the groove, the 45 degree cone, the ledges, the channels and the catch arms, which keep their exact shape.
Up and down, nothing but the press (and later the glue) holds a joint: a quarter can be pushed out the way it went in.

## 3. Going together
Glue: ABS cement or ABS dissolved in acetone. No joint pulls its seam shut by itself: tape the dome's seams, and glue the rim with the dome locked in.

**Dome**
1. Cut ten pins, 12 mm long, from 1.75 filament. Try a pin dry in every hole (section 1).
2. Make two halves. Each half is **one A1 and one A17**, joined on the faces that lay on the bed (seam A). Push two straight pins half way into the two holes of one face. Spread glue thinly on the whole face. Push the other quarter on until the faces touch.
3. Look into the hollow side: next to the seam are two pairs of small slanted tubes. For each pair, lay a pin against the wall at the tube's open end on A1 and push it in with a fingertip or the flat of a blade, until it is level with the tube's end. Stop there: it can go 3 too deep.
   Now the half should not come apart. Press the seam shut, feel that the outsides are flush, and put two strips of tape across it on the outside.
4. Join the two halves on the faces that stood upright (seam B). Push one straight pin half way into the hole near the hole's edge on each side. Spread glue thinly on both faces.
   **Hold one half in each hand** with the faces parallel and push them together. (A half cannot lie flat on a table: its two lugs stand 2.6 below the foot and it leans. On a table, lay a strip of 2.6 mm card under each seam end.)
   Each strap rides up over the other half; push until **both straps click**. If one does not, lift its end a little with a fingernail and push again.
5. Press seam B fully shut, feel that the outsides are flush, and tape across it in three places on each side of the hole (or put a rubber band round the foot). Wipe off the glue that comes out on the lowest 10 mm (the foot turns in the rim)
   and on the inside between 79 and 81 from the middle (the cap's ribs slide there). Let it set standing on its foot.

**Pan rim**
1. Lay one A2 on a flat table, **flat top down**. The two kinds must alternate round the ring: A2, A18, A2, A18. Two of the same kind side by side would put the openings for the dome's lugs in the wrong places.
2. Hold the next quarter over its place and press its keys straight down into the sockets (or its sockets down over the keys) until its top lies on the table. It should go with a light press of the thumbs.
   The last quarter goes down into both neighbours at once. No glue yet.
3. Turn the ring over without bending it. Put the finished dome in and lock it (see below). Press the dome down firmly once all round: this seats the four quarters on the dome's foot. The dome's weight alone does not do it.
   Turn the dome open and shut once: it should turn and click.
4. Turn rim and dome over together and stand them on the dome's top, on a towel. Now glue **the keys only**, from the seat side, with **thick** ABS paste (ABS dissolved in acetone until it is like honey).
   **Keep off the band from 134 to 141 from the middle** (the groove lies behind it): each cut leaves a slit of 0.2 right through the groove, and thin glue would creep along it and glue the dome in.
   After about two minutes and again after five, turn the dome a little way open and back, to be sure it is free. Leave the dome locked in until the glue has set.

**Dome into rim (as before):** rim on the table, flat top up. Put the dome in with its four lugs in the four openings (it fits in two positions, half a turn apart), press lightly,
turn the **dome counter-clockwise** seen from above by 12.5 degrees (30 mm at the edge) until it stops and **clicks**. To take it off, turn back firmly.

**Spring ring (as before):** push A3 from below over the tube of the fan unit (A9), slots onto the three fins, until it meets the three bosses. Then the dome goes on, then the cap.

## 4. Interfaces
- **Dome outside:** as the old halves and as the glass: nothing sticks out, also not at the seams. Hole r 46.0, foot, cone and the four lugs (60, 120, 240, 300 degrees) are not changed.
  Seam A has a 0.3 x 45 edge inside and outside as before; new: the same edge also runs round its two short ends (the foot's cone and tip, the hole's edge), so the first layer's squash cannot stand out there.
  Seam B is sharp and flush outside; only its inside edge is broken 0.3 x 45.
- **Dome inside, new:** near seam A, slanted tubes (4 across, 6 long each side) at 89.5 and 101 from the middle. Near seam B, a pin boss at 60 and the strap from 82.7 to 111, 1.5 high, with its tooth.
  Between 79 and 81 from the middle the inside is clean all round: there the twelve ribs of the cap (A4) touch, at 15, 45, 75 ... degrees (the task sheet said 75.5; pkg_cap.py puts them at 79.9 to 80.6).
  The marks of the fins' necks lie at 72.4 to 77.5 and at 83.4 from the middle (and beyond 118): outside that band.
  At home no rib stands on a seam. While the cap turns 20 degrees to lock, ribs slide across the seams; the step there should be at most 0.25 (the pins' play in their holes).
- **Spring ring A3:** its foot at 0 degrees stands on seam B at the hole's edge. The seam is flush there as drawn (a step of up to 0.25 is possible by the pins' play); the nearest joint part is the pin boss at 60, inside.
- **Rim:** flat top z -65.2; seats at the real heights and radii; groove, cone, ledges, channels and catch arms as the old ring. New: a slit of 0.2 at each of the four cuts, with a 0.3 x 45 edge along it on the flat top;
  keys and sockets at 121.4 to 132.6 and 146.4 to 157.6 from the middle, through the full thickness (they show on the flat top and on the seats as fine outlines).
  The outermost prong of each outer key ends flat at the height of the outer seat (4.2 thick) instead of carrying a feather edge of the 45 degree step between two seats.
- **A3 / UNIT:** not changed (bosses end at z 4.5; `Z_BOSS` in pkg_lid.py must follow UNIT).
- **integrate.py:** sub-assembly "dome" is A1 + A17 + the ten pins, "rim_and_ring" is A2 + A18 + A3. out/brep holds the rim quarters with their prongs bent in 0.2, as they sit in the sockets, and no strips or breakaway pieces.
- **common.py:** run() now slices with the part's own brim, so a package's json carries the same minutes and grams as out/print_times.json; it also writes `file_size`. cap.json and unit.json were not written again.

## 5. Proofs (check_lid.py: 174 rows, all ok; shapes intersected unless said otherwise)
| Proof | Result |
|---|---|
| Four dome quarters closed | no overlap, neighbours touch along both seams; ten pins in their holes without overlap |
| Seam A going together: quarter slid on over two straight pins (9 steps), then each slanted pin pushed in along its hole (9 steps) | no overlap; 1.14 of free room round the pin's line on its way in (it needs 0.875) |
| Seam B going together: halves slid together over two pins (12 steps) with the straps lifted 0.7 | no overlap. Not lifted, the teeth are in the way: they must ride up |
| The click, drawn shapes | with the seam still open by 0.60 the tooth can drop in; at 0.65 it still rides (before: only at 0.20) |
| The click, slicer's lines (16 layers hold the tooth; Arachne and classic walls) | room 0.60 as drawn, 0.40 with lines 0.05 wider a side, 0.20 with 0.10 (before: 0.20, 0.00, -0.20). With classic walls one layer of the tooth comes out 0.26 fatter (room 0.34 there) |
| Strap strain while the tooth rides up 0.7 | 0.69 % and 1.1 N on the tooth, counted from the root's corner nearest the tooth (13.5 away). Before, with the strap fused on right up to the seam: 8.9 and 1.59 %. A plate calculation gives 0.72 % and 0.9 N |
| Seam A closed | free for 0.15 along the seam and 0.20 across it; stopped by the pins at 0.20 and 0.30 (holes as drawn, 2.1). With the straight pins alone it could be pulled off: the slanted pins are the lock |
| Seam B closed | pulled apart: free for 0.55, held by both teeth at 0.70 and at 1.40. Along the seam: free for 0.15, stopped by the pins at 0.20. A17 standing inward: stopped by the strap at 0.35 |
| Two quarters against the old half | 99.9 % the same volume; missing 100 mm3 (pocket, new pin holes, inside edge), added 337 mm3 (bosses, strap). The outer 0.8 of the wall with foot, cone and lugs is equal; no point lies outside the glass's sphere; step at the seams as drawn 0 |
| Walls | 0.88 between a straight pin hole and the outside (as in the old halves), 2.2 at the slanted ones; 2.0 left under the pocket |
| Dome quarter in print | face on the bed 315 mm2; weight centre 14.4 beside it, 0.6 inside the outline of the brim of 15; tipping moment 0.0077 N m, the bed must hold with 0.005 MPa. With the two fins tied on, the footprint is 37.9 deep instead of 11.8 and the weight centre lies 12 inside it |
| Dome quarter, breakaway pieces | each fin tied in 12 layers (4 necks of 3 layers); in all other layers the three pieces stand 0.34 to 0.44 free. The strap's root starts on the wall (before: 4 layers began in the air, 1.5 from the wall) |
| Dome quarter, first layer | stands back 0.2 all round the face on the bed, foot and hole's edge included; only the four pin bosses on the hollow side do not |
| Four rim quarters closed (prongs bent in 0.2) | no overlap. As printed the hooks overlap their sockets by 15.7 mm3 a joint: that is the press fit |
| A rim quarter pressed straight down between both neighbours, 7 steps | no overlap; held 0.5 off its place it does not go in |
| Rim joint closed | pulled apart or pushed together: free for 0.15, stopped by shape at 0.30; still hooked at 3, 5 and 8. Shifted sideways: the hooks spring it back; the stiff foot of the prongs stops it at 0.35 |
| Rim joint on the slicer's lines (0.45 lines, Arachne and classic walls, every layer) | lines as drawn: each hook gives way 0.20 (strain 0.45 %), about 3 N to slide a joint in. Lines 0.05 / 0.10 wider a side: 0.30 / 0.40 (at most 0.475, strain 0.77 %), about 4 / 6 N: should still go by hand. Lines 0.05 thinner: 0.10. Lines 0.10 thinner: no press, 0.45 of play; the hooks still hold. Held against pulling apart in all 114 prong layers in every case |
| Rim quarter, the strips | 3 strips of one layer. None in the groove's band, the lug openings, the channels, round the catch arm, deeper than 0.5 in a socket or beside a prong. Sliced with slicer brim 0: the first layer is one piece (strips welded to the part), about 3970 mm2 beside the part, 0 of it in the groove (the slicer's brim of 8 put about 1100 mm2 there). The slicer would add no support |
| Four rim quarters against the old ring | further than 8 degrees from a cut: equal to 0.01 mm3 (all ledges, channels, catch arms). Groove and seat cone at the cuts: only the four slits are missing. Flat tops all at -65.2. 1.16 of wall between a socket and the groove |
| Dome into rim: up from below (9 steps), turned home (26 steps) | no overlap except the two catches (pushed 0.7 aside, 0.96 % strain); stopped 0.5 degrees past home, held by the catches 0.5 degrees back; hanging on 127 mm2 of lugs |
| The same with the rim joints at the ends of their play: all pulled apart 0.2, all pushed together 0.2, one quarter alone 0.25 out or in | goes in, turns home, stops and is held by the catch in all six cases. Rim height changes by +0.10 to -0.25; play left between standing and hanging 0.15 to 0.50; lugs on the ledges 116 to 138 mm2. Catch strain 0.63 to 1.29 % |
| Pans 10, 11, 12, 12.5 in | no overlap; contact 2313, 2603, 2792, 2939 mm2 (old ring 2366, 2605, 2844, 2964: up to 2 % less, the slits and sockets); stopped at the same sideways step |
| K1 bed | 18 files in out/stl, A1 to A18. Largest piece: 191.8 x 178.3 (A2 with its strips; allowed 210 x 210), highest 139.6 (allowed 250). common.py fails any part that is larger |
| Print checks | printcheck and slicecheck without faults for all five files |
| Spring ring, pans, other packages | as before: unchanged rows all ok (A3 on the fan unit, dome over both, dome against A4, A5, A6, A8, A9) |
| Whole lid (integrate.py) | build: 50 pieces, 765 g (761 before: the rim quarters' sliced weights now count their strips in, about 0.85 g each; the strips are cut off, so the finished lid should weigh about 761 g). clash: 0 pairs overlap (the two screw threads left out, as before). move: 0 of 29 movements failed; the cap's ribs only touch the dome while it turns |

## 6. Open, or only calculated
- **Nothing is printed.** Press fit of the rim joints, click of the straps, fit of the pins, hold of the strips on the bed: all from the drawing and from the slicer's lines.
- **The rim's strips are printed as one piece with the part**, not laid beside it as a slicer's brim is. They must be cut, not torn off; not tried. They do not run along the cut face at the key end (the prongs are in the way; only the prongs' tips are held).
  If a corner there lifts in your printer, use glue stick on the bed; do not switch the slicer's brim on.
- **The strap holds with 0.6 of play** and the pins with 0.2 to 0.3: the tape is what keeps the dome's seams shut while the glue sets. A seam that sets open makes the foot larger and uses up the play between the lugs and the rim's ledges
  (0.40 as drawn; 0.10 if the dome's seams and the rim's joints are all at the wrong end of their play. It still went in, turned and stopped in the check).
- **The strap runs 0.25 from its own quarter's wall** for the 2.5 before the seam (0.30 measured in the layer). If your printer welds such a gap, free it with a blade; the strap then bends as calculated.
- **Classic walls:** one layer of the tooth comes out 0.26 fatter; with lines 0.10 too wide as well, the click could fail. Arachne walls do not show this.
- **Pin holes** are drawn 2.1 and come out 2.00 on the slicer's lines (1.90 if the printer lays its lines 0.05 too wide a side: still free for a 1.75 pin). The seams can stand up to 0.25 out of line until taped flush.
- **A rim joint has no hold up or down** but its press and the glue. A bump on a hook's flank would give one; not drawn, because it would have to be printed as an overhang of its own.
- **The dome quarter leans.** It relies on the brim of 15, a clean hot bed and the two tied fins. Brim up to 20 still fits the bed.
- **The slicer will want supports under the inside of the dome** near the foot (it is up to 50 degrees from the upright). The same was true of the old half and was accepted; the inside may look rough there. Leave supports off.
- **Seam B has nothing near the foot.** Pin at 60, strap at 91, then about 50 mm of seam down to the foot held by tape and glue; once in the rim, the rim's cone presses it shut (as it did for the old seam).
- **Rim joint with thin lines.** If your printer lays lines 0.10 thinner a side than the slicer says, there is no press fit: the joint has 0.45 of play and only the hooks and the glue hold it. That is why the rim is glued with the dome locked in.
- **Catch arm.** If a catch quarter is glued 0.25 too far in, its catch is pushed 0.94 aside instead of 0.70: 1.29 % strain for a moment, over the 1.0 % the design keeps to (printed ABS yields at about 2 %, an estimate). Gluing with the dome in should prevent it.
- **The two rim kinds can be put together in the wrong order** (the keys are all alike). A2 has the little arm with a slot behind it; A18 has none. Alternate them.
- **Air:** the new bosses and straps stand 1 to 3 into the air path under the dome. No airflow run was made for them.
- Not changed and still open from before: spring force of A3 (13.8 N at rest, it will creep), A3 narrows the hole only at its feet, catch force 2.8 N an arm by calculation.
- `fine_stl` (0.005 absolute mesh) is still used for all lid files. An integration script must use out/stl as written here.
- **Outside this folder, not updated:** /home/user/panhalo/proto/order/R5_abs/make_package.py (line 32 renames A1_dome-half.stl) and make_bom.py (line 117), the BUILD_GUIDE files and /home/user/panhalo/proto/docs/r5_abs/PRINT_AND_BUILD.md still speak of 16 files and a dome half.
  They must take over: 18 files, slicer brim 15 and minimum layer time for A1 and A17, slicer brim 0 for A2 and A18, trying the pins dry, tape on the dome's seams, thick paste on the rim's keys only.
