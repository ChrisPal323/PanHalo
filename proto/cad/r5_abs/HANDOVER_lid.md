# Hand-over LID (A1 to A3)

`python3 pkg_lid.py [A1 A2 A3]` writes the files (A2 takes about 2 minutes), `python3 check_lid.py` runs the proofs below (about 5 minutes).

## 1. Parts and settings
| No | Part | Print position | Settings | Time, weight (PrusaSlicer) | Supports |
|---|---|---|---|---|---|
| A1 | Dome half, print **2** of the same file | standing on the cut, 140 high | 4 walls, **brim 8** (541 mm2 of the part on the bed) | 9 h 28 and 112.5 g each with the brim | one breakaway sheet in the half-round hole, in the STL |
| A2 | Pan rim, 326.8 across | upside down, flat top on the bed | 3 walls, 15 % infill, brim 8 outside only | 9 h 58, 130.5 g with the brim | none |
| A3 | Spring ring | upside down, ring flat on the bed | **8 walls** (the ring is then solid, lines run along the spring) | 48 min, 7 g | none |

Taking the sheet out of A1: push its middle toward the hollow side, then the other way; it breaks off in one piece. One empty layer lies between it and the arch.

## 2. Going together
1. **Changed by the corrector:** the halves meet on plain flat faces 3.0 wide in the plane x = 0 (no tongue, no groove). Four 12 mm pieces of the 1.75 filament line them up, in bosses on the inside at r 60 and r 112 of both arms.
   ABS glue on the faces is **required** (the glass is one piece in the real lid).
2. Lay the rim on a table, flat top up. Put the dome in with its four lugs in the four openings (it fits in two positions, half a turn apart), press lightly, turn the **dome counter-clockwise** seen from above
   by 12.5 degrees (30 mm at the edge) until it stops and clicks. To take it off, turn back firmly. The openings and catches lie under the dome: nothing shows from above.
3. Push A3 from below over the tube of the fan unit (A9), slots onto the three fins, until it meets the three bosses. Then the dome goes on, then the cap.

## 3. Interfaces
- **Dome:** outside, underside, hole r 46.0 as the glass (above the rim nothing sticks out of the real glass). Different: hole edges broken 0.8 x 45 (r 46 to 46.8, above and below), underside a straight cone from r 129.8 outward
  (at most 0.8 off the glass, near the rim), foot at r 139.6. Seam in the plane x = 0.
- **Cap ribs (CAP):** touch the underside at r 75.5 on the true sphere. The seam passes at 90 and 270 degrees: a rib exactly there would stand on the joint (step at most 0.15).
- **Rim:** flat top z -65.2; seats at the real heights -73.0 / -71.8 / -70.6 / -69.4 with the real radii; outside r 163.4; lip r 119 to 120.3 down to -74.6 (0.1 more than real, whole layer).
- **A3 / UNIT:** bosses end at **z 4.5** (UNIT has taken this over; R5: 6.65). A3's top is z 6.3, disc underside z 7.3. Ring r 46.4 to 53.4 x 2.2; feet at 0, 120, 240 degrees, r 43.7 to 53.4, 11 wide, with 2.2 wide slots for the fins, open to r 46.0;
  a tab on each foot reaches into the hole (r 45.7) down to z -2.8. The slot runs right through the tab, which so stands as two prongs 4.4 wide and 2 thick (before, a skin of 0.3 was left behind the slot). **If UNIT moves Z_BOSS or its disc, A3 must follow (`Z_BOSS` in pkg_lid.py).**

## 4. Proofs (check_lid.py, all shapes intersected)
| Proof | Result |
|---|---|
| Halves slid together along x over the four pins from 10 to 0, 9 steps | no overlap; closed they touch along the seam; the pins stop a shift of 0.35 up, down or sideways |
| Rim up from below (9 steps), turned home (26 steps) | no overlap, except the two catches, which are pushed 0.7 aside (0.96 % strain, 2.8 N each by calculation) |
| Rim at home | dome stands on the rim's 45 degree cone, which presses the halves together; stopped 0.5 degrees past home, held by the catches 0.5 degrees back |
| Rim hanging | play 0.4, then 127 mm2 of four lugs on the ledges, also with the rim pushed 0.35 sideways |
| Whole 1.3 kg on the rim, x 3 for a jerk (calculation) | 2.6 MPa in the ledges, 2.7 MPa in the lugs. The ABS lid as sliced weighs about 0.8 kg |
| Rim 0.1 % smaller or larger than the dome | goes on; stands 0.15 lower or 0.10 higher |
| Pans 10, 11, 12, 12.5 in | contact area the same as the real rim (2366, 2605, 2844, 2964 mm2), no overlap, stopped at the same sideways step |
| A3 onto the fan unit (10 steps), dome over both (8 steps), fan unit turned on the dome | no overlap (against UNIT's A9 as its code was at that moment) |
| Dome against A4, A5, A6 and the outline of A8 | no overlap; A4's ribs touch the glass (distance 0). A7 lies inside A8 and was not compared |
| Spring at 1.0 / 1.8 / 2.6 squeezed (beam calculation, E 2000) | 7.6 / 13.8 / 19.9 N, strain 0.30 / 0.55 / 0.79 % |
| Print | printcheck and slicecheck without faults for all three, supcheck of A1 without faults (with brim) |

## 5. Different from the real lid, or open
- Spring force 13.8 N at rest (real gasket 23 N by calculation), 7.6 to 19.9 N over +-0.8. The ABS lid is much lighter, so it is enough to carry fan unit, cap and filter (about 4 to 5 N) also at the low end. At the far end (2.6 squeezed) the
  stress is 15.7 MPa, over the 14 of the definition; strain 0.79 % is inside its 1.0 %. ABS creeps: expect it to lose part of its force over months (not calculated).
- The real gasket narrows the hole to r 44.5; A3 does so only at its three feet, so the ring for the air round the tube is larger. A closed ring there would need supports. The nozzle at r 75.5 stays the narrowest place. No airflow run was made for this.
- A3 also stands in the inflow under the disc: about 2.2 of the 7.5 height at r 47 to 53 is ring.
- Not printed, not measured: catch force (2.8 N an arm, about 1 N m to close and 4 N m to open), how easily the sheet comes out in ABS, and warping of A2 are calculations or judgement.
- `common.run()` meshes with cadquery's relative tolerance, which left facets 0.14 deep on the dome. pkg_lid.py meshes finer (0.01 absolute, `fine_stl`). Worth taking over for other large round parts. An integration script must use out/stl as written here and not export A1 and A2 again with the old call.
