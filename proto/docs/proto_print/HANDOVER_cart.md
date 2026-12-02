# Printed test version, package "cart": hand-over (2 December 2026)

Module `proto/cad/p1/fdm/pkg_cart.py`. Commands (from `proto/cad/p1`):
`bash -c "ulimit -v 4500000; timeout 1500 python3 fdm/pkg_cart.py"` (all parts done, slicer on, check rows appended to
`fdm/out/cart_report.txt`); one part: `python3 fdm/pkg_cart.py --only M-C01 --fast`.

**State: M-C11, M-C02 and M-C01 are modelled. M-K01 basket and M-C10 filter frame are NOT done** (see "Not checked / open").
The cap's L-slots for the basket are drawn (the basket's half of the hold is not).

## M-C11 top grid

| | |
|---|---|
| What differs and why | r4 shape in PLA. Not bonded (no sealant in the test): it lies loose in the cup's three notches. |
| Print position | flat, as in the lid (its underside on the bed). No support. |
| Fits | tabs 5.0 in notches 5.6: 0.30 a side (free). Walls 1.2 to 1.6. Open area as r4 (same shape). |

## M-C02 nozzle ring

| | |
|---|---|
| What differs and why | Bore dia 138.20 (r4 137.68): free 0.30 on the cap's land r 68.80. The inside bead is left out: a bead that still catches the land would leave under 0.3 to the land's relief. The 12 rib tops are cut to a sphere 0.30 inside the glass's inner sphere (R 168.70 about the glass centre): r4's ribs touch the glass on squeezed pads S4; here the ring lies on six rigid rests on the cap, so the crest (the nozzle) stays where r4 has it. 0.4 x 45 at the bore's bed edge. |
| Print position | flat underside (z -19.43) on the bed. No support. The lip at r 76 hangs 40 deg from the vertical. |
| Fits | rows RNG-01 to RNG-05, AIR-01 in `cart_report.txt`. |

## M-C01 cartridge cap

| | |
|---|---|
| What differs and why | (1) Ears for the printed nut (hubnut "For the cart package"): 6.8 wide (hubnut wrote 7.0; with the R0.5 roots a 7.0 ear came 0.16 from the slot's side planes, row BAY-02 of the first run), tip arc r 36.10 (hubnut 36.20: so that the ear hangs 0.80 from the chimney in print, printcheck's ledge limit), z -11.2 to -10.0, 0.3 x 45 tip chamfer turned about the axis. (2) Chimney r 35.30 from z -12.7 to -8.0 (locating 0.20 in the nut's ring bore r 35.50); above -8.0 it is r4 (pilot bore). (3) Cord groove and the three keys replaced by a skirt band r 73.35 (0.30 to the basket's bore r 73.65) with three L-slots at 30 / 150 / 270 deg for the basket's lugs (twist hold, no cord). (4) Six rigid rests (r 72.6 to 74.6, 8 mm long, where the pads S4 sat) from the ledge z -21.4 up to the ring's underside z -19.43. (5) Plug stops redrawn with a 45 deg underside from the chimney's bore (r4 blocks hang 4.15 in print); they now stand 1.3 to 2.5 over the top grid instead of 0.8. |
| Print position | skirt end down (z -27.0 on the bed), as in the lid. Seat faces (ears' undersides) hang 0.80; the slot floors, ledge, rests, land and flat are top faces or upright. |
| Designed supports | Inner web: concentric fins 0.5 at 1.25 pitch (r 34.5 to 67.0) and two under the land ring (r 68.4, 70.0), tops 0.2 under the underside on the 0.2 grid, toothed (notches 1.5 every 2.5, 0.4 deep), on a 0.6 plate, cut into 12 pieces of 30 deg, each with a tab reaching in under the chimney's bore. Outer web: two fins (r 74.15, 75.0) under the shoulder, 3 pieces with tabs outside. |
| Fits | rows BAY-01 to BAY-05, EAR-01 to EAR-04, CAP-* in `cart_report.txt`. |

## Interfaces I changed

1. Cap chimney r 35.30 (r4 35.25) from z -12.7 to -8.0 only (hubnut asked for it, C-hubnut-9); the chimney above -8.0 is r4.
2. Cap ears 6.8 wide, tip r 36.10 (hubnut's numbers were 7.0 and 36.20): gaps to the nut's slot widen.
3. Cap skirt: band r 73.35 instead of r 73.0 with the cord groove; keys gone; L-slots for the basket (the basket is mine).
4. Nozzle ring: rib tops 0.30 under the dome (the dome is the rim's, unchanged).

## Assembly: what the founder does differently from BUILD.md

1. No pads, no cord, no glue on the top grid: lay the grid into the cup's notches.
2. Cap: take off the orange pieces (twelve inside, three on the shoulder) as `remove` says.
3. Nozzle ring: lay it on the cap's six rests, flat face down; it does not snap on.
4. Cap into the nut as BUILD.md step 31: ears up into the three openings, push, turn 20 degrees, it drops into the dips.

## Not checked / open for the lead

1. **M-K01 basket and M-C10 filter frame are not modelled.** Plan for the basket: printed dish down; cone steepened to 45 deg
   (r4 38 deg from the horizontal hangs 52 deg); designed ring web under the flange; slots re-pitched for 0.9 webs at r4's open
   area +-5 %; three lugs 4.0 wide on the bore (flat seat at z -25.4, 45 deg underside, top -24.2) that enter the cap's L-slots,
   turn 4 deg, drop 0.4 into the dip; rim top -23.2. Frame: tabs on the bed need a web under the flange, the cup floor and the
   spokes: not designed.
2. The basket's bore over the cap's skirt band leaves 0.30 all round: a leak of about 1.4 cm2 past the slots (est.; r4's cord sealed it).
3. Ear root R0.5 kept on the flanks; the ear's underside meets the chimney square (a fillet would run into the 0.2 gap to the nut).
