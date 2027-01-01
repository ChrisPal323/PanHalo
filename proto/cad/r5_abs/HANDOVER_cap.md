# Hand-over CAP (A4 to A8 and the fan unit's tube)

## 1. For UNIT: the lower end of the tube (stable, use it now)
`from pkg_cap import tube_features`; `body = tube_features(body)` as the LAST step on A9 (after the fins). Your body needs only a plain tube r 37.1 to 39.5
that ends anywhere between z 5 and z -6; everything between r 36 and r 46 below z -6.0 is cut off and drawn new. Keep r 36.4 to 39.5 free of holes between z -16 and z 7.2.

| Feature | Size |
|---|---|
| Thick end | r 39.5 at z -6.4, 45 degrees out to r 43.0 at z -9.9, straight down to z -15.9 (was r 42.0, z -12.3). No feature sticks out: it is round all the way |
| End face at the bore | z -12.1 at r 37.1, falls 45 degrees outward to the groove |
| Seal groove (bought tube 3.0 x 2.0) | r 38.9 to 42.0, top z -13.48, open below. **The seal now sits in the fan unit's tube**, not in the cap, and presses on the 45 degree foot of the chimney |
| Three lug pockets | home at 0, 110, 235 degrees; way in at -20 degrees from there; blind, up to r 38.9, z -10.0 to -5.2 at the bore; both long faces at 45 degrees |
| Two catch pockets | 90 and 270 degrees, +-6.05 degrees, z 1.6 to 7.0 at the bore, blind up to r 38.6 (0.9 of wall stays, nothing shows outside). **Made smaller at 19:20: build A9 again**, the function's name and use are unchanged |
| Print | upside down, deck on the bed: no ledge, no bridge (printcheck of a plain tube with the features: 0 faults) |
| Use | drops on turned by +20 degrees, then turns clockwise seen from above to the stop and clicks |

The way through the hole: the thickest place of the fan unit's tube is r 43.0, so A3 must leave r 43.6 or more free (R5's gasket: 44.5).
Nothing of A9 or A10 may stand inside r 34 between z 7.5 and z 8.0; the filter's posts rise to z 6.8 at r 26 to 33.5.

## 2. For LID
- Twelve small ribs of A4 touch the glass underside at **r 79.9** (R5: r 75.5), at 15, 45, 75 ... degrees, 1.8 wide. They set the nozzle gap (2.02 square to the glass at r 75.5). The dome's underside must be clean from r 79 to 81 (its seam lies at 90 and 270 degrees, between two ribs).
- A3 must let r 43.0 pass (see above). A4's flat top is at z -16.8.

## 3. My parts
| No | Shape in one line | Joins |
|---|---|---|
| A4 cap floor | flat floor z -16.8 to -18.8, skirt r 70.9 to 73.6 down to z -29.5, collar r 44.1 to 46.3 down to z -21.6 with two gates (90, 270), 8 single ribs and 2 rib pairs, 3 pips at 30, 150, 270 | A5 glued in; basket on the pips |
| A5 chimney | r 34.2 / 36.7, 45 degree foot to r 43.9; three lugs; two catch arms 1.5 x 8 x 21.7 inside the wall, each with a tooth (7.4 wide) and a larger finger hook (room for a fingertip 16 x 12); stop 0.55 degrees past home | goes into A4 from below: three keys (45, 150, 300) fit one way only, three nubs hold it, the cone carries the pull, ABS glue on the cone and keys |
| A6 filter frame | flange r 73.0 (z -34.1 to -32.5), ring r 67.3 to 68.6, cross wall 3.0 from the bed up, grip in the middle (z -15), two posts to z 5.0 at r 33.45 | holds the filter cloth as **two halves** (dia 134, 9.7 high, a 3.2 slot in the middle, folds parallel to the wall), glued at the edge as in R5; filter seal (tube 4.0 x 3.0, 448 long) glued on the flange |
| A7 screen | dia 147.3 x 0.8, hexagon holes 2.4, bars 0.9, closed edge from r 69.6; both faces alike | clicks under three nubs of A8, lies on A8's ledge; A6 stands on its edge |
| A8 basket | dia 153.2, z -47.5 to -24.8, wall 1.8 to 2.6; 48 slots 3.0 wide in a raised ring at r 43 to 50.7; blind hook slots | pushed up, turned 15 degrees, drops 1.0 into the pocket |

The filter group sits 2.5 lower than in R5. `bought()` gives the filter halves and both seals as they sit (the tube-end seal simplified).

## 4. Joining and use
1. Press A5 into A4 from below until the three nubs click (dry), then again with ABS glue on the 45 degree cone. Keep glue off the arms.
2. Tube-end seal: 254 long, ends joined, into the groove of A9 with a few dots of silicone sealant.
3. Fan unit on the cap: only one way in (three lugs at uneven angles). Drop on, press down, turn clockwise seen from above to the stop: both teeth click.
4. Screen into the basket (click), filter into the basket, both up together: turn until the cross wall drops between the rib pairs, turn the basket 15 degrees until it drops. The filter fits two ways, both right (as in R5).
5. Off: push the basket up, turn, lower. Filter out. Two fingers from below behind the two finger hooks, pull them toward each other, turn the cap.
Lock not home: the arms stand in the way of the filter's posts, so the filter and the basket cannot go on. Filter in: the posts stand behind the arms, so they cannot be pressed.

## 5. Where it differs from R5, and why
- Tube-end seal in the tube instead of in the cap (a level groove on the chimney cannot be printed without support).
- Glass ribs outside the nozzle, level with the floor's top, because the floor lies on the bed.
- Lugs, pips and their slots bear on 45 degree faces; the catches are horizontal arms with finger hooks; the pockets for them are blind, so nothing shows on the tube's outside and no air leaks there.
- Hook slots of the basket are blind (R5 cut them through the wall).
- Basket slots 14.3 cm2 (R5 12.9), nozzle gap 2.02. Over the filter the narrowest ring (under the collar) has 8.0 cm2 for about 55 % of the air, comparable with R5's 11.8 for 74 %. The slot above the floor is up to 0.9 lower than R5 between r 66 and 74 (R5's floor dips there) and higher further in.

## 6. Checks
`python3 pkg_cap.py` (mesh, printcheck, slicecheck of every part) and `python3 check_cap.py [lock filter basket small clash air]`; results in section 7.
Not checked: forces by test, creep of ABS under the seals' push, glue strength, noise, airflow in this shape.

## 7. Results
`python3 pkg_cap.py`: all five parts without faults. `python3 check_cap.py`: no row failed. The basket's mesh is cleaned of needle triangles before it is written (`clean_stl`), because the slicer took them for overhangs.

## 8. Corrected after the last independent check
- **Round edges of A4, A5, A8.** OCC meshes a rounded edge of a turned part with coarse teeth, whatever fineness it is asked for (A8's outer radius ran over 0.173 within one layer). `turned_body()` now draws every rounding of the three
  turned outlines as a chain of straight lines, at most 0.005 off the arc. Measured on the STL files, spread of the outer radius within one layer: A8 0.005, A4 0.010, A5 0.009 (plain wall), A6 0.002 (not changed). The printed lines
  of A8's top edge: 0.036 at most (was 0.186). No triangle of A8 is flatter than 45 degrees from below, and the slicer wants no support for A8 or A4.
- **A5 and its brim.** The tooth windows were open on the first layer, so an outer brim ran inside (1470 mm2 there). The file now has two strips, one layer thick, 0.9 wide, in front of the windows (`bed_strips()`, r 36.9 to 37.8).
  They close the outline on layer 1 only. With "5 mm, outside only" the slicer now lays 1222 mm2 of brim outside and none inside, with both wall methods; the arms, teeth and hooks are free from the first layer.
  The strips stand 0.6 in front of the teeth, lie in the brim and are cut off with it. They are not in out/brep, because they are not part of the finished chimney; cap.json counts them as `supports: 2`. **They must be cut off flush:**
  left on, they are wider than the bore of A9.
- `python3 check_cap.py files` measures both points on the STL files.
