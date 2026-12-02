# Hand-over: package "drum" (printed test version)

Module: `proto/cad/p1/fdm/pkg_drum.py`. Two commands (ruling 38; command 1 took 10 min with the lead's faster printcheck of 11:35, before that up to 50 min):
`bash -c "ulimit -v 4500000; timeout 4500 python3 fdm/pkg_drum.py --nochecks"` (parts, files, pictures, printcheck, slicer), then
`bash -c "ulimit -v 4500000; timeout 900 python3 fdm/pkg_drum.py --checksonly"` (the own check rows "D-...", appended to
`fdm/out/drum_report.txt`). While iterating: `--only M-XXX`, `--fast` (no slicer). One part again with the slicer, the others'
rows and report lines kept from the last run: `--only M-FW01 --keep --nochecks`, then command 2 (follow-up of 2 December).
Corrected after the independent check (CHECK_drum.md) and the lead's rulings 28 to 32: the table "finding -> what was done" is at the end.

## Lower drum M-FW01: print position chosen on paper before modelling

| | Right way up (skirt edge on the bed) | Upside down (seam lip on the bed) |
|---|---|---|
| On the bed | skirt foot ring r 60.5-61.5 (1.0 wide: the skirt's inside tapers), plus a 5 mm brim | only the seam lip's R0.3 edge at r 61.5 (a knife edge), the stubs 1.2 above the bed |
| Feet tops (twist-lock seat) | top faces: clean | face DOWN: would lie on a support: not allowed |
| What hangs | deck underside r 38.6-56.6, land, guard recess, lower bellmouth, bosses, pockets, beam, rails, stop blocks, feet and shelves | the whole deck top r 38-60 (the fan chamber floor), the bellmouth, the inside of the seam lip, the feet's seats |
| Designed support | a web inside the skirt, standing on the bed, in 12 sectors, plus a small piece on each foot | a web inside the chamber up to the deck top, 7 mm, plus webs on the feet seats |
| Seen faces | outside wall and seam lip upright or top: as printed | the seam face on the bed |

Choice: **right way up**. The feet tops stay top faces (the seat), the seen outside is upright wall, every face that hangs is
under the deck inside the skirt.

## Parts

### M-FW01 lower drum (absorbs M-S01 column sleeves)
| | |
|---|---|
| Differs from r4 and why | PLA. Sleeves absorbed: solid columns, dia 3.5 screw pass, the screw head bears on PLA at z 13.3. Ring beam left out over each lead shelf and foot (it would hang over the seat where no support may stand). **Over each opening the beam's underside is z 9.9 (r4 8.7): 1.6 over the lug tops** and **the plunger boss faces are z 4.9 (r4 4.5): 1.2 over the track** (both on the print grid: print z 9.6 and 4.6) (ruling 29: the lug's window must take 0.15 growth of both parts and 0.3 sag of two supported faces). The three catches are replaced by a bore ring wall r 40.0-41.4 (z 8.1-10.3) for the printed sleeve's crush ribs. Plunger holes dia 3.6 (M4 self-cut), boss wall 1.4. The flat pads dia 11 under the deck became 45 deg gussets round the bosses. Deck underside z 10.3 (r4 10.2), guard recess ceiling flat z 10.9 (r4 11.0): on the 0.2 grid. The bellmouth's air side below its 45 deg point is a 45 deg cone (r4 R5); the seam lip's underside is filled down to the deck top at 45 deg. No pips (they stand on the printed guard). Stop blocks carried down to the feet's underside (r4 touched the foot along a line only). |
| Print position | right way up, skirt edge z 0.3 on the bed; **brim 5 mm** on the outside (`settings`), cut off the seen edge with a blade |
| Designed support | see below |
| Fits | rows D-COL, D-PL, D-TL, D-SL in `fdm/out/drum_report.txt` |

**Designed support of M-FW01** (orange in `fdm/out/png/M-FW01_lower-drum.png`; from below: `M-FW01_lower-drum_below.png`):
- **Lower web: 12 separate sectors** standing on the bed, cut at 15, 50, 75, 105, 135, 165, 195, 215, 255, 285, 320, 345 deg
  (5.5 deg or more from every column pocket, 10 deg from every boss). Each sector: concentric fins 0.5 thick at r 29.3, 30.5, 31.7, 34.1,
  36.4, 37.3, 38.1, 39.4, 40.7, 43.0, 45.3, 47.6, 49.9, 52.3, 53.5, 54.7, 55.85, 57.0, 58.1, 59.1 (pitch 0.8 under the land z 9.5, the
  sleeve's stop face), radial ties every 7.5 deg or closer and every 5 deg next to the feet (r 49.9-55.0), the ring r 2.25-2.95 under its
  boss face (r 1.8-3.2), the rings in its column pocket (pitch 0.8 under the screw-head seat; where a part wall stands beside a pocket ring under its top,
  the ring gets a gap through its whole width: only at the 225 deg column, outer ring r 4.1-4.6, 166.5 to 178.0 deg about the
  column's axis, beside the stop block's corner at r 54.2, 221 deg; ruling 87), and **its own grip tab** r 21.0-29.3, 1.2 thick, 5.0 tall in the open
  centre (nothing of the drum is over r 27.5). Between two sectors the cut is 0.6 wide and lies 1.5 deg before or after the sector line
  on alternate rings (no straight radial slot under the deck). Face carried per sector: 530 to 991 mm2 (plan area of the deck in the
  sector, an upper bound).
- **Upper pieces: one on each foot** (78-101, 196-213, 321-338 deg): a plate r 55.5-58.25, 0.4 thick, lying 0.2 over the flat foot
  top (print z 5.2; ruling 14), three fins r 55.9, 57.05, 58.0 and radial ties every 4 deg on it, their tops 0.2 under the deck.
  Face carried: about 106 mm2 each. The lead shelves (sloped tops) get none: there the deck spans 2.9 from the fin r 55.85 to the
  wall over 5 to 11 deg.
- **Every fin top is toothed** (ruling 20): teeth 1.0 long, notches 1.5 long and 0.4 deep (40 % of the fin touches). Every top is
  (lowest face over the fin's footprint widened by 0.28) - 0.2, down to the 0.2 grid (ruling 21: rays through the part).
- Comes off: lift the drum off the bed with the web inside, turn it over, pull each sector out by its tab (flat pliers, straight
  out; the pocket and boss rings come with their sector); then in each lug channel grip the inner fin of the foot piece and slide it
  inward. Functional faces on the support: the screw-head seats (pocket rings, pitch 0.8), the land z 9.5 (pitch 0.8), the boss
  faces (thread start). The feet tops, foot inner ends, stop faces, thick wall and the sleeve's bore are top faces or upright walls.

### M-F02 pilot sleeve (kept as a printed part)
Absorbing it into the drum was rejected: the guard is put in from below and is trapped by the sleeve, and the tube's lower end
(z 1.9) would hang 1.6 over the bed.
| | |
|---|---|
| Differs | PLA. Bore dia 73.0 on the register dia 72.50 (0.25 per side; r4 72.60). Wall 0.9 at the bore (outside r 37.4; r4 37.1). The flange stands on a 45 deg cone; no notches, no catches, no RTV: four crush ribs 0.8 wide (r 39.7 to 40.15) press 0.15 into the drum's bore r 40.0; their underside follows the 45 deg cone (a flat underside from z 8.3 made the slicer want support) and their 30 deg lead-in covers only the crush, so they bite from z 8.60 to 9.90 (1.3; D-SL8; was about 1.0). It stops with its flange top on the drum's land z 9.5. **The guard's step wall is a 45 deg lead-in** from r 36.6 at z 9.0 to r 37.09 at z 9.49: a guard lying up to 0.6 off centre lands on the cone and is pushed to the centre (D-GD6). |
| Print position | right way up, bore mouth on the bed (0.4 x 45 chamfer), brim 5 mm (the first layer is a ring 0.5 wide) |
| Supports | none |

### M-F01 inlet guard
PLA disc dia 72.8 x 0.6 (three layers), **hexagonal holes 3.0 across flats on a 3.9 pitch (webs 0.9), the pattern cut off at r 35.3
and 2.4 round each pip's axis** (ruling 11); plain rim r 35.3 to 36.4; six pips dia 3.0 x 1.07 at r 34.8 standing on it (r4: pips
dia 2.0 hanging from the drum's ceiling). **Open area 2283 mm2 measured on the solid = 98.8 % of r4's 2312** (D-AIR1). Sits on the
sleeve's step z 9.0 (r 35.8-36.4, 0.6 of seat), 0.23 from the lead-in; pips 0.2 under the ceiling. No silicone ring. Printed flat,
pips up, no support.

### M-F04 plunger plugs (x3)
PLA: head dia 5.2 x 1.0, pin core dia 3.2 x 1.2 (0.2 per side in the dia 3.6 hole), three crush ribs 0.8 wide to dia 3.9 (0.15), 30
deg lead-in. Printed head down. Pin end 0.31 over the plunger's top. `asm` holds the three plugs in their places (ruling 28).

### M-F05 screw caps (x4)
PLA disc dia 6.6 x 0.8 in the dia 7.0 pocket (0.2 per side), 0.4 x 45 chamfer on its bed (seen) edge. **Three crush ribs 0.8 wide,
r 3.15 to 3.65, that stand up to z 11.7 beside the screw head** (0.40 clear of the head in plan, 0.20 in z over the disc): full size
0.15 into the pocket's straight bore from z 10.60 to 11.45 (0.85 long, measured at the same z as the bore, D-CAP4), 45 deg under the
rib at the pocket mouth, 30 deg lead-in at the top. Flush with the deck underside z 10.3. Printed visible face down. `asm` holds the
four caps in their places (ruling 28).

Plugs and caps: print the 3 plugs and 4 caps together on one plate beside the pilot sleeve (alone a layer takes 1 to 2 s and does
not cool).

## For the top package
1. Joint face: z 17.0, on the four column stubs dia 8.4 at r 51.2 (40, 125, 225, 310 deg) as r4, each with a relief dia 5.9 x 0.3
   round the screw pass for the insert's raised lip. The seam lip of the lower drum is r4 on its top (seam floor) side.
2. Columns: the four steel sleeves M-S01 are absorbed (solid PLA in the lower drum). Nothing of M-S01 enters the drum top.
3. Screw passes: dia 3.5 through the lower drum's columns from the head seat z 13.3 to the joint face z 17.0; pockets dia 7.0 from the
   deck underside z 10.3 to z 13.3 hold the head (dia 5.5 x 2.0, z 11.3-13.3) and the cap M-F05 (z 10.3-11.7, ribs r 3.15-3.65).
4. Screw: M3 x 8 low head, McMaster 92855A309 (BUILD.md 5b), head seated at z 13.3, tip at z 21.3.
5. Insert in the drum top: 94459A130 (BUILD.md 5g) in a hole dia 4.1 x 5.8 from the joint face z 17.0 (to z 22.8), insert flush with
   the column end: the screw has 4.3 of thread in the insert (the whole insert, z 17.0-21.3) and ends 1.5 short of the hole's floor.
6. Nothing of this correction changes the drum above the deck top or the joint: the top package's faces are as before.

## Interfaces I changed
- Twist-lock (master hubnut, r4 faces kept): only the drum side changed, by taking material away. Ring beam left out over the lead
  shelves and feet; **over each opening its underside raised 8.7 -> 9.9 (1.6 over the lug tops at the locked height)**; **plunger boss
  faces raised 4.5 -> 4.9 (1.2 over the track, boss axis and outline as r4)**. Checked against the r4 hub (D-TL1..12) and the printed
  hub M-H01 with its posts at r 51.1 (ruling 32; D-TL13).
- Pilot bore: dia 72.60 -> 73.0 (widened, as allowed). Skirt outside r 37.1 -> 37.4 (wall 0.9 rule): the cart package's chimney/cap
  must clear r 37.4 below z 5.9 (not measured against the cart's solids here; ruling 13: the lead's whole-lid run).
- Drum halves (I am master): see "For the top package" (unchanged by this correction).
- Deck underside 10.2 -> 10.3 and the guard recess ceiling 11.0 -> 10.9 (inside the drum only).
- Plugs and caps: their BREP files now hold all pieces in their assembled places (`asm`, ruling 28).

## Assembly: what the founder does differently from BUILD.md
1. Lower drum: cut the brim off the outside edge with a blade. Lift the drum off the bed with the web inside, turn it over and pull
   the 12 sectors of the web out one by one by their tabs in the centre (flat pliers, straight out). Then in each of the three lug
   channels grip the inner fin of the small piece lying on the foot and slide it inward out of the channel. Scrape any whisker off
   the pocket roofs.
2. Step 57 instead: the inlet guard (printed, pips up towards the drum) goes into its recess with no silicone ring; centre it by eye.
3. Step 58 instead: push the printed pilot sleeve, flange first, straight up into the drum's bore until its flange stops on the land
   (its 45 deg lead-in pushes the guard to the centre; four crush ribs: firm push, no turning, no silicone, no waiting overnight).
   Step 59's first check (sleeve cannot be moved by hand) is done at once.
4. Step 59: the ball plungers are screwed straight into the printed bosses (holes dia 3.6) as in BUILD.md; turn slowly, PLA cuts
   cleanly but warms if driven fast. Set them once (each re-setting turns the thread in the PLA again). The plunger's height is set on
   the hub as BUILD.md 60-62 says, with one change to step 61 (ruling 74): turn it in a quarter turn at a time until the knock is
   gone, then stop: do not turn on until it "turns hard" and give it no extra part-turn (in PLA that is where the thread strips).
   The boss face is 0.4 higher than in r4, so the plunger stands 0.4 further out of its boss.
5. Step 63 instead: press each printed plug into the top of its plunger hole with no silicone. A plug that is loose may be left
   out (ruling 77).
6. Step 64 instead: no column sleeves (M-S01 is part of the printed drum) and no silicone: in each of the four pockets an M3 x 8
   low-head screw (#5b), 2.0 mm key: **turn it in until the head sits and the screw stops turning easily, then stop** (no extra
   part-turn; the head bears on PLA; ruling 74). Check these four screws again the next day: if one has gone slack, until its head
   sits again, then stop.
7. Then press a printed cap (M-F05) into each pocket's mouth by thumb, ribs first, flush with the deck.
8. Lift the finished lid by the head gently: the drum's wall above each of its three feet carries the lower lid, as the hub's lugs
   do (ruling 77).
9. Taking apart: caps out with a knife tip in the mouth chamfer, screws out, plugs out with a pick, plungers out, then the sleeve out
   by pushing on its flange edge through the inlet (not on the guard).

## Results of the last run (`python3 fdm/pkg_drum.py`, slicer on)
Run on 2 December, ending 23:04 (follow-up; command 1, slicer on): **package drum: 5 parts, 0 FAILED**; command 2: **own check rows:
53 rows, 0 FAILED** (both in `fdm/out/drum_report.txt`). `fdm/supcheck.py fdm/out/stl/M-FW01_lower-drum.stl --brim 5`: ok.

| Part | Size as printed | PLA | Support | Print (slicer) | printcheck / slicer |
|---|---|---|---|---|---|
| M-FW01 lower drum | 123.0 x 123.0 x 18.0 | 36.4 cm3 | 29.3 cm3 in 15 pieces (12 sectors 1.3 to 3.4 cm3, 3 foot pieces 0.09 to 0.14 cm3; plan gap to the part 0.296 to 0.353) | 477 min, 79.4 g with the web | worst bridge 4.6, worst ledge 0.60, on-gap 4290 mm2; longest bridge line 14.7 (limit 15) |
| M-F02 pilot sleeve | 79.5 x 79.5 x 8.2 | 3.7 cm3 | none (brim 5) | 20 min, 4.6 g | ok; slicer support wish 0 |
| M-F01 inlet guard | 72.8 x 72.8 x 1.7 | 1.2 cm3 | none | 16 min, 1.6 g | ok; slicer support wish 0 |
| M-F04 plug (x3) | 5.2 x 5.2 x 2.2 | 0.03 cm3 | none | 1 min | ok |
| M-F05 cap (x4) | 7.0 x 6.7 x 1.4 | 0.03 cm3 | none | under 1 min | ok |

Pictures looked at: `fdm/out/png/M-FW01_lower-drum.png`, `M-FW01_lower-drum_below.png` (the 12 sectors with their tabs, the pocket
and boss rings), `M-F01_inlet-guard.png`, `M-F02_pilot-sleeve.png`, `M-F05_screw-caps.png` (follow-up: the drum's two pictures looked at again; the 0.87 mm
gap in the pocket ring is too small to see in them). The foot pieces are hidden in the lug
channels in the picture from below (not drawn separately).

## Follow-up of 2 December (ruling 87 and A-print-4; texts of rulings 74 and 77)
- Lower drum, support: `supcheck.py` found sector 8 (215-255 deg) 0.146 in plan from the part at r 54.2, 221 deg, print z 2.1 to
  9.7. Piece and face: the 225 deg column's outer pocket ring r 4.1-4.6 (about the column's axis) passed beside the corner of the
  foot's stop block (the block is carried down to the foot's underside, print z 2.1); the ring's 24 height rays did not see the
  2.1 mm2 block corner.
- Change: rays every 0.5 deg at 0.05 / 0.15 / 0.27 outside every pocket and boss ring; where one finds the part under the ring's
  top + 0.15, the ring gets a gap through its whole width, 4.5 deg beyond the wall on each side. Found only this one: gap 166.5 to
  178.0 deg about the 225 deg column (0.87 long at r 4.35; 4.3 mm3 less support). The gap is cut on its own (cut together with the
  ring's notches in one compound, OCC left the gap out: tried, the plan gap stayed 0.146).
- supcheck on the drum's STL (`--brim 5`): ok; piece 0 now 0.296; all 15 pieces 0.296 to 0.353 in plan; 0.0 mm2 of part on any
  piece; 0.0 mm2 of any foot on the part; longest untied single-line wall 11.8 (limit 40); bed hold 373 mm2 with brim 5.
- printcheck: worst bridge 4.6, worst ledge 0.60, on-gap 4290 mm2 as before; no ledge or bridge row within 1.5 mm of the gap
  (nearest at print z 10.0: ledge 0.30 and bridge 0.65, 2.6 mm away, as before the change: not compared row by row with the old
  STL, which is not in git).
- `--keep` (with `--only`): the other parts' table rows and report lines are kept from the last run (as the cart and top packages).
- Texts (parts' notes and assembly lines 4 to 8): column screws "until the head sits and the screw stops turning easily, then stop",
  next day "until its head sits again, then stop" (ruling 74); plungers: BUILD.md 61 turned in only until the knock is gone, then
  stop (no "turns hard", no part-turn); a loose plug may be left out; "lift by the head gently" names the drum's three feet and the
  hub's lugs (ruling 77).

## Not checked / open for the lead
1. **Air beside and above the sleeve (ruling 30, C-drum-6): for the lead to rule.** The guard is within 5 % (98.8 %). For the space
   outside the sleeve I measured the deck at z 10.8 between r 38.7 and 56.5: what is not solid there is 184 mm2 printed and 183 mm2
   in r4, and that is only the four blind screw pockets and the three plugged plunger holes (D-AIR2). The sleeve's flange closes
   the land in both. So I found no way for air to leave that space upward in r4 or in the print, and I did not change the sleeve's
   cone or the bore ring wall. The checker's sections there (z 6.5: -11 %, z 8.0: -28 % against r4) are in that space. If the lead
   knows a flow path through it (from the hub's windows?), the cone and the bore ring wall must be redrawn; I did not trace the flow.
2. **Plunger travel against the window (ruling 29): for the lead to rule.** With worst-case parts (growth 0.15, lug +0.15, sag 0.3 on
   both supported faces) the path is free only with the drum 0.6 to 1.0 under its locked height (D-TL12). The plungers, set on the
   hub as BUILD.md 60-62, are pushed in 0.59 / 0.71 of their 0.8 when locked (D-BL1): 0.21 / 0.09 of travel is left. In the
   worst case the balls bottom before the drum is low enough to turn: the twist is then stiff. Nominal parts turn at the locked
   height and 0.4 lower (D-TL8, D-TL9, D-TL13). Options: set the plungers 0.4 shallower in the printed test (less preload), or accept.
3. The boss faces are 0.4 higher than r4 (z 4.9): the plunger thread in the boss is 7.89 (D-PL3, rule 6.0); the plunger stands 0.4
   further out of its boss. BUILD.md's setting is from the hub, so the ball height is as r4.
4. Not tried: the force to pull a sector or a foot piece, how much the deck's underside lifts with it, the real sag of the supported
   faces (estimates only).
5. Not measured against neighbours other than the r4 hub and the printed hub M-H01 (nominal file, no sag): the nut, glass, cartridge
   cap and chimney (cart), drum top, fan wheel and hat (top). New material near them: bore ring wall r 40.0-41.4 (z 8.1-10.3), the
   sleeve's cone (r 37.4-39.7, z 5.9-8.2), the 45 deg fill under the seam lip (r 55.9-60, z 11.5-15.9), the bellmouth cone
   (r 27.5-29.0): ruling 13, the lead's whole-lid run.
6. PLA strength rows use estimated loads (lower lid 1.2 kg (est.), 2.5 g; clamp 150 N; 1 Nm by hand). Creep under the four screw heads
   over weeks is not checked: the assembly text has the next-day check.
7. The shelves and the foot's first 4 deg have no support piece: the deck spans 2.9 there (from the fin r 55.85 to the wall) over
   5 to 11 deg; its sag (est. up to 0.3) leaves 1.7 or more over the lug tops.
8. **Plunger setting (follow-up of 2 December): for the lead to confirm.** BUILD.md 61 turns the plunger in "until the knock is
   gone and it turns hard; then back one eighth of a turn". In PLA I wrote "until the knock is gone, then stop" (ruling 74: no
   turning on to "hard" in a printed thread). That sets each plunger at the first knock-free height, a little less preload than
   BUILD.md's (not measured); see item 2 for the travel left.

## Findings of CHECK_drum.md -> what was done
| Finding | Severity | What was done | Proof |
|---|---|---|---|
| C-drum-1 web one piece, no teeth, post pull | BLOCKER | Web cut into 12 sectors (20-40 deg, each 991 mm2 of deck or less) with their own tab; centre post and cross removed; toothed tops (1.0 / 1.5, 0.4 deep) on every fin, tie and ring | supports listed per piece in the run log; picture from below |
| C-drum-2 ring-shaped bridge over feet and shelves | MAJOR | A piece on each foot (plate 0.2 over the foot top, three fins, ties every 4 deg); extra lower ring r 53.5 and lower ties every 5 deg next to the feet | slicer bridge line max in the results table |
| C-drum-3 caps not held | MAJOR | Ribs stand up to z 11.7 beside the head; full 0.15 from z 10.60 to 11.45 in the straight bore; 0.4 bed chamfer | D-CAP4 (measured at the same z), D-CAP5, D-CAP1 0.20 |
| C-drum-4 sleeve crushes an off-centre guard | MAJOR | Step wall is a 45 deg lead-in r 36.6 -> 37.09; assembly line "centre by eye" | D-GD1 0.23, D-GD6 37.07 > 37.0 |
| C-drum-5 lug window 0.4 | MAJOR | Ruling 29: beam underside over openings 8.7 -> 9.9 (1.6 over the lug tops); boss faces 4.5 -> 4.9 (1.2 over the track; with 0.8 the boss bounded the window) | D-TL3 1.60, D-TL7 1.20, D-TL12 free at dz -0.6 to -1.0 (band 0.4) with growth and sag; D-TL13 printed hub 0 overlap |
| C-drum-6 air: guard -27 %, no row | MAJOR | Hex 3.0 / pitch 3.9 cut off at r 35.3: 2283 mm2 = 98.8 % of r4. Space beside and above the sleeve: see "Not checked" 1 | D-AIR1, D-AIR2 |
| C-drum-7 BREP one piece on the axis | MAJOR | `asm` with all pieces in place (ruling 28); `body` one piece in its own place | run_package self check (qty, asm) |
| C-drum-8 drum on a 1.0 ring | MAJOR | Brim 5 mm (`settings`), assembly line to cut it off | parts.json settings |
| C-drum-9 land on fins 1.6 apart | MINOR | Fins r 37.3 and 38.1 under the land (pitch 0.8) | printcheck ledges at z 9.2 |
| C-drum-10 one eighth of a turn | MINOR | "Until the head sits and the screw stops turning easily, then stop" plus next-day check (ruling 74, which replaces 15 and 31) | assembly line 6 |
| C-drum-11 wall across layers | MINOR | Row added: 6.7 MPa, wall alone (est. load) | D-ST6 |
| C-drum-12 rows that cannot fail | MINOR | D-CAP5, D-PL2, D-GD2 test their values; D-CAP4 rib and bore at the same z; D-CAP3 above the chamfer | rows in the report |
| C-drum-13 sleeve ribs bite 1.0 | MINOR | Lead-in over the crush only: bite z 8.60 to 9.90 (1.3). Running the rib down to z 8.3 needs a flat underside that the slicer wants to support (tried: 116 mm of slicer support) | D-SL8 |
| C-drum-14 tiny prints | MINOR | Notes: plugs and caps on one plate beside the sleeve | parts' `notes` |
