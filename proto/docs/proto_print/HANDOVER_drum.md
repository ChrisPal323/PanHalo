# Hand-over: package "drum" (printed test version)

Module: `proto/cad/p1/fdm/pkg_drum.py` (`python3 fdm/pkg_drum.py [--only M-XXX] [--fast]`). Report: `fdm/out/drum_report.txt`
(printcheck and slicecheck rows of `run_package`, then my own check rows "D-..." appended by the same run).

## Lower drum M-FW01: print position chosen on paper before modelling

| | Right way up (skirt edge on the bed) | Upside down (seam lip on the bed) |
|---|---|---|
| On the bed | skirt foot ring r 60.5-61.5, 2.0 wide, flat | only the seam lip's R0.3 edge at r 61.5 (a knife edge), the stubs 1.2 above the bed |
| Feet tops (twist-lock seat) | top faces: clean | face DOWN: would lie on a support: not allowed |
| What hangs | deck underside r 38.6-56.6, land, guard recess, lower bellmouth, bosses, pockets, catches, ring beam, rails, stop blocks, feet and shelves | the whole deck top r 38-60 (the fan chamber floor), the bellmouth, the inside of the seam lip, the feet's seats |
| Designed support | one web inside the skirt, standing on the bed, 2 to 11 mm tall, pulled out downward | a web inside the chamber up to the deck top, 7 mm, plus webs on the feet seats |
| Seen faces | outside wall and seam lip upright or top: as printed | the seam face on the bed |

Choice: **right way up**. The feet tops stay top faces (the seat), the seen outside is upright wall, and every face that hangs is
under the deck inside the skirt, where one support web can stand on the bed and come out downward in one piece.

## Parts

### M-FW01 lower drum (absorbs M-S01 column sleeves)
| | |
|---|---|
| Differs from r4 and why | PLA. Sleeves absorbed: solid columns, dia 3.5 screw pass, the screw head bears on PLA at z 13.3 (PLA has no creep reason for steel at this load; the test is cold). Ring beam left out over each lead shelf and foot (it would hang over the seat where no support may stand); over each opening it stays (the landing face at entry, 0.4 over the lug tops), its end cut at 45 deg. The three catches are replaced by a bore ring wall r 40.0-41.4 (z 8.1-10.3) for the printed sleeve's crush ribs. Plunger holes dia 3.6 (rule for the M4 self-cut), boss wall 1.4 (three lines). The flat pads dia 11 under the deck became 45 deg gussets round the bosses (r 3.2 at z 9.0 to r 4.5 at the deck). Deck underside z 10.3 (r4 10.2), guard recess ceiling flat z 10.9 (r4 11.0): on the 0.2 print grid. The bellmouth's air side below its 45 deg point is a 45 deg cone (r4 R5) and the seam lip's underside is filled down to the deck top at 45 deg (r4 30 deg from the horizontal): both would hang. No pips (they stand on the printed guard). |
| Print position | right way up, skirt edge z 0.3 on the bed (see the comparison above) |
| Designed support | one web inside the skirt, standing on the bed: 14 concentric fins 0.5 thick (r 27.9 to 59.1, pitch 2.3 to 3.2), 24 radial ties, a ring under each boss bottom, two rings in each column pocket (pitch 0.8 under the screw-head seat), a centre post dia 10 x 12 to pull by. Each fin's top is 0.2 to 0.4 under the face above it (rays cast through the part, grid 0.2). Comes off: lift the drum off the bed, turn it over, pull the web out by the centre post with flat pliers; then the pocket and boss rings with pliers. Functional faces on the support: the screw-head seats in the four pockets (rings at 0.8 pitch) and the boss lower faces (thread start; not a fit face). The feet tops, foot inner ends, stop faces, thick wall and the pilot bore are top faces or upright walls. |
| Fits | see the check rows D-COL, D-PL, D-TL, D-SL in `fdm/out/drum_report.txt` |

### M-F02 pilot sleeve (kept as a printed part)
Absorbing it into the drum was rejected: the guard (dia 72.8) is put in from below and is trapped by the sleeve, and the tube's lower end
(z 1.9) would hang 1.6 over the bed with a thin ring support under the bore mouth.
| | |
|---|---|
| Differs | PLA. Bore dia 73.0 on the register dia 72.50 (0.25 per side, free/pilot class; r4 72.60). Wall 0.9 at the bore (outside r 37.4; r4 r 37.1, 0.8): the inlet annulus at the skirt's end becomes pi (42^2 - 37.4^2) = 11.47 cm2 instead of 12.18 (-6 %) (est., flow not checked). The flange stands on a 45 deg cone; no notches, no catches, no RTV: four crush ribs 0.8 wide on its outside (r 39.7 to 40.15) press 0.15 into the drum's bore r 40.0; it stops with its flange top on the drum's land z 9.5. Rim r 38.8-39.7 round the land (0.2), rim top 0.2 under the deck. |
| Print position | right way up, bore mouth on the bed (0.4 x 45 chamfer), brim 5 mm (the first layer is a ring 0.5 wide) |
| Supports | none |

### M-F01 inlet guard
PLA disc dia 72.8 x 0.6 (three layers), hexagonal holes 2.4 across flats on a 3.3 pitch (webs 0.9) inside r 33.0, plain rim to r 36.4;
six pips dia 3.0 x 1.07 at r 34.8 standing on it (r4: pips dia 2.0 hanging from the drum's ceiling, which would start in mid-air).
Sits on the sleeve's step z 9.0 (r 35.8-36.6, seat 0.6 wide), 0.2 from the step wall; pips 0.2 under the ceiling. No silicone ring.
Open area: number of holes x 4.99 mm2 (value in the part's `differs`), r4 2312 mm2. Printed flat, pips up, no support.

### M-F04 plunger plugs (x3)
PLA: head dia 5.2 x 1.0, pin core dia 3.2 x 1.2 (0.2 per side in the dia 3.6 hole), three crush ribs 0.8 wide to dia 3.9 (0.15), 30 deg
lead-in. Printed head down. Pin end 0.31 over the plunger's top. No silicone.

### M-F05 screw caps (x4)
PLA disc dia 6.6 x 0.8 (r4 1.0) in the dia 7.0 pocket (0.2 per side), three crush ribs 0.8 wide to dia 7.3 (0.15), lead-in at the top.
Flush with the deck underside z 10.3, 0.2 under the screw head. Printed visible face down.

## For the top package
1. Joint face: z 17.0, on the four column stubs dia 8.4 at r 51.2 (40, 125, 225, 310 deg) as r4, each with a relief dia 5.9 x 0.3 round the screw pass for the insert's raised lip. The seam lip of the lower drum is r4 on its top (seam floor) side.
2. Columns: the four steel sleeves M-S01 are absorbed (solid PLA in the lower drum). Nothing of M-S01 enters the drum top.
3. Screw passes: dia 3.5 through the lower drum's columns from the head seat z 13.3 to the joint face z 17.0; pockets dia 7.0 from the deck underside z 10.3 to z 13.3 hold the head (dia 5.5 x 2.0) and the cap M-F05.
4. Screw: M3 x 8 low head, McMaster 92855A309 (BUILD.md 5b), head seated at z 13.3, tip at z 21.3.
5. Insert in the drum top: 94459A130 (BUILD.md 5g) in a hole dia 4.1 x 5.8 from the joint face z 17.0 (to z 22.8), insert flush with the column end: the screw has 4.3 of thread in the insert (the whole insert, z 17.0-21.3) and ends 1.5 short of the hole's floor.

## Interfaces I changed
- Twist-lock (master hubnut, r4 faces kept): only the drum side changed, and only by taking material away near the lugs (ring beam over the shelves and feet) or keeping the r4 gaps. The beam over each opening (the landing face at entry) is kept.
- Pilot bore: dia 72.60 -> 73.0 (widened, as allowed). Skirt outside r 37.1 -> 37.4 (wall 0.9 rule): the cart package's chimney/cap must clear r 37.4 below z 5.9 (not measured against the cart's solids here).
- Drum halves (I am master): see "For the top package".
- Deck underside 10.2 -> 10.3 and the guard recess ceiling 11.0 -> 10.9 (inside the drum only).

## Assembly: what the founder does differently from BUILD.md
1. Lower drum: after printing, lift the drum off the bed, turn it over and pull the support web out by its centre post with flat pliers; pull the small rings out of the four column pockets and from under the three bosses; scrape any whisker off the pocket roofs.
2. Step 57 instead: the inlet guard (printed, pips up towards the drum) goes into its recess with no silicone ring.
3. Step 58 instead: push the printed pilot sleeve, flange first, straight up into the drum's bore until its flange stops on the land (four crush ribs: firm push, no turning, no silicone, no waiting overnight). Step 59's first check (sleeve cannot be moved by hand) is done at once.
4. Step 59: the ball plungers are screwed straight into the printed bosses (holes dia 3.6) as in BUILD.md; turn slowly, PLA cuts cleanly but warms if driven fast.
5. Step 63 instead: press each printed plug into the top of its plunger hole with no silicone.
6. Step 64 instead: no column sleeves (M-S01 is part of the printed drum) and no silicone: in each of the four pockets an M3 x 8 low-head screw (#5b), 2.0 mm key, turned until the head sits, then no more than a quarter turn (the head bears on PLA).
7. Then press a printed cap (M-F05) into each pocket's mouth by thumb, flush with the deck.
