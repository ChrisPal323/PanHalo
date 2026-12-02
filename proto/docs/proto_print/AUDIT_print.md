# Audit "print": will every file print as it lies, and do the designed supports come off (job A-print audit, 2 December)

Lens: printing only. I designed nothing of this. Every number below is measured by my own runs on the released STL files in
`build_proto/stl/` (36 files) unless a line says "(est.)" or "from the table" (`build_proto/print_table.json`). Ruling 71 (the
wheel's screw seats) is ruled but not yet in the files: not reported again.

Scripts and raw results, all in `proto/cad/p1/fdm/out/audit_print/`:
- `printcheck_all.log`, `printcheck_all.json`: `fdm/printcheck.py` on all 36 files.
- `sup_audit.py` -> `sup_audit.log/.json`: every support body of the 13 supported files, layer by layer: foot and top height, area on
  the bed, least plan gap to the part, part area lying 0 / 1 / 2 empty layers above the support's top, support foot lying on the part.
- `fused_thin.py` -> `fused_thin.json`: where printcheck's "fused" (gap under 0.25) and "thin" (under 0.40) areas are and between
  which bodies (part-part, part-support, support-support); it also drew `png/<file>_above.png` and `png/<file>_below.png`
  (part grey, supports orange) for 14 files.
- `zoom.py` -> `zoom.log`, `png/zoom_*.png`: layer plots of the doubtful places. `rz_sections.py` -> `png/rz_*.png`: r-z
  sections through the axis. `dome_walls.py` -> `dome_walls.log`: the dome web's walls layer by layer.
- `slicecheck3.log/.json` and `gcode/`: `fdm/slicecheck.py --keep` on the cartridge cap, filter frame and lower drum;
  `gcode_look.py` -> `gcode_look.log`: the kept G-code read at the doubtful places.

## Step log

1. printcheck on all 36 files: **36 files, 0 FAILED** (exit 0). No island, no slope. Worst ledge 0.60 (bracket), worst bridge
   4.58 (lower drum, print z 10.6).
2. Support bodies measured in 13 files (`sup_audit.log`); fused / thin areas located (`fused_thin.json`).
3. Pictures from above and below for 14 files drawn from the STL files and looked at, plus the packages' own pictures of the dome,
   drum, drum top, frame, cap, basket, wheel and nut key.
4. Slicer: cap, frame, lower drum sliced (PrusaSlicer, settings of definition 2.1). Times and grams equal the table (580, 248,
   476 min; 98.4, 38.3, 79.4 g). Longest free bridge line 8.1 / 11.4 / 14.7 mm (limit 15).
5. G-code read at the cap's ear feet, the frame's spoke fins and the drum's deck layers.
6. Print table summed.

## Findings

| id | severity | part (package) | what | evidence | proposed correction |
|---|---|---|---|---|---|
| A-print-1 | MAJOR | M-D01 dome and M-D01 test slice (rim) | The web's walls that stand on the bed are single lines (0.50) that stand **untied from the bed up to z 51 to 58**, before the first gable sheet ties them. The rule asks a tie for a 0.5 fin taller than 40 mm. Each dome piece has 6 such walls (arcs 48 to 82 mm long, r 45.9 to 78.2), 36 in the dome; the slice has 6 (arcs 25 to 41 mm). A wall that wobbles or is knocked over by the nozzle in the 20th hour leaves the nut's clamp land (r < 70.5) without its rings: a 30 h print lost. | `dome_walls.log`: dome piece 1, z 0.0: 6 islands on foot strips 1.9 wide; z 5.0 to 50.0: the same 6 islands, each w 0.50, L 48 to 82; first gable strips (w 0.79) appear at z 51.0 (r 74.9, 69.1) and reach the inner wall r 45.9 only at z 58.6. Same in the slice: 6 walls w 0.49 alone to z 51.0. `png/rz_dome_15.png`, `fdm/out/png/M-D01_dome_below.png`. | Tie the walls every 15 to 20 mm of height: 45 deg gable sheets (as above z 51) also at about z 15, 30 and 45, or radial ribs 0.8 thick every 15 deg between neighbouring walls (inside each 60 deg piece, so the pieces stay separate). Or make the six bed walls two lines (1.0) thick. Re-print the slice first, as now. |
| A-print-2 | MAJOR | M-C10 filter frame (cart) | **The part itself holds the bed on 151.6 mm2** (its two finger tabs) for a part 145 x 145 x 40.3 mm, 15.3 cm3. Everything else lies on its supports with the 0.2 gap: the cup (wall up to print z 40.4) stands on support rings from z 21.4 down, joined to the ring only by the three spokes. The nozzle drags on a 19 mm cup wall 20 to 40 mm above a part that is held by two tabs. No brim is asked. | `sup_audit.log`: part_first_mm2 151.6, part size 145.0 x 145.0 x 40.3; the 18 support pieces carry 1,142 / 113 / 191 to 214 mm2 each on the bed but only touch the part through the 0.2 gap. `png/rz_frame_60.png` (cup wall r 32.5 to 33.2, z 21.6 to 40.4, on the fin r 32.5 to 33.0, top 21.4). Table: settings {}. | Give the part its own hold: one-layer bed ears (0.2 thick, dia 16, as ruling 55 for the drum top) round the two finger tabs and a 5 mm brim in `settings`; or print the frame upside down if the cup's top edge and the ring's top can stand on the bed (the package compares). At least: "brim 5 mm, glue stick" in the row. |
| A-print-3 | MINOR | M-K01 basket (cart) | The removal direction is wrong in the hand-over and unclear in the table. The flange's underside slopes DOWN outward (print z 6.4 at r 49.3 to 5.35 at r 74.6) and the inner fins stand up to z 6.0, higher than the outer flange edge. A piece pulled outward ("sideways", HANDOVER_cart line 21) catches every inner fin under the outer flange (up to 0.65 of interference) and the fins break inside. Pulled straight down (basket off the bed, piece away from the flange) it comes free. | `png/rz_basket_15.png`: fin tops 5.8 to 6.0 at r 49.6 to 60, flange underside 5.35 to 5.6 at r 70 to 74.6. Table `remove`: "pull the twelve orange pieces out from under the flange by their tabs outside the wall" (no direction). | Table and hand-over: "lift the basket off the bed, turn it over, and pull each piece straight away from the flange by its tab (not outward)". |
| A-print-4 | MINOR | M-C10 filter frame (cart); M-G02 head cap (head); M-FW01, M-T01, M-C01 (drum, top, cart) | Supports nearer than 0.3 in plan to the part (rule 2.4). Frame: the three spoke pieces' fin ends are 0.146 to 0.188 from the web wall at r 64.4 from print z 4.5 to 14.1 (59.8 mm2 of gap under 0.25 summed over the layers); in the G-code the lines keep 0.22 of air (centre lines 0.673 apart), so they should not weld, but the margin is 0.03. Head cap: the three window-slot combs are 0.188 from the lower lip at print z 1.8 and 2.4 (the segment's seat; 18.6 mm2 under 0.25) and about 0.33 mm2 of lip lies directly on each comb. Smaller: drum top sectors 0.276 and about 0.8 mm2 of skin directly on each sector's teeth (12 sectors, 9.9 mm2); cap inner pieces 0.278 to 0.281 at print z 0.2 to 0.4; lower drum piece 0 a point contact at r 54.2, 221 deg, z 2.1 to 9.7. | `sup_audit.log` (plan_gap_min, contact_0gap_mm2); `fused_thin.json` part_sup_places; `png/zoom_frame_spoke_sup.png`, `png/zoom_headcap_slotcomb.png`; `gcode_look.log`. | Frame: shorten the spoke fins 0.15 at their outer ends. Head cap: pull the slot combs' teeth 0.15 back from the lip's chamfer. The others at the next run of each package. |
| A-print-5 | MINOR | M-C01 cartridge cap (cart) | The three ear supports' foot strips (14.5 mm2 each) stand 0.2 over the cap's top face, but **both faces lie exactly on layer mid-planes** (cap top print z 14.3, foot bottom 14.5). PrusaSlicer leaves the one empty layer (cap's top solid infill in the layer to 14.4, nothing in the layer to 14.6, the foot from the layer to 14.8); printcheck's slicing puts the foot directly on the cap (no empty layer), and another slicer may do the same: then the strips are welded on, 0.7 under the nut's ring. | `zoom.log` "cap ear foot": part under each foot 14.50 mm2 in the layer to 14.4, 0.00 in the layer to 14.6, support from the layer to 14.6; ray down at the three feet hits z 14.9, 14.5, 14.3. `gcode_look.log`: z 14.4 "Top solid infill", z 14.6 none, z 14.8 "Overhang perimeter". Ruling 21 (supports on the grid). | Foot strip bottom to print z 14.6 (on the grid, one full empty layer over the cap's top layer), its top and the fins 0.2 shorter. |
| A-print-6 | MINOR | M-D01 dome (rim) | Face over two empty layers is far larger than the hand-over says: per web piece 366 mm2 of dome lies one empty layer over the ring tops and 243 mm2 two empty layers over them (dome: 2,200 and 1,460 mm2; slice: 181 and 125 mm2). HANDOVER_rim open item 4 gives 172 mm2 (dome) and 16.8 (slice). Most of it is the nut's clamp land (r < 70.5), which then prints as small ledges, not on the rings. Ruling 21 asks none. | `sup_audit.log` dome pieces 0 to 5: contact_1gap 366, contact_2gap 243; slice: 180.5 and 125.3. The method counts each ring's top area by the first dome layer above it. | The lead decides whether this meets ruling 21 as accepted for sloped faces (ruling 52 for cap and hub). If not: ring tops stepped in two halves (inner and outer half of the 0.5 line one layer apart) where the land rises more than 0.1 across a ring. Correct the number in the hand-over either way. |
| A-print-7 | MINOR | M-D01 dome (rim), print table | **The dome is a 30.2 h print** (1812 min from the table; the slicer's default speeds), over 30 h, and longer than the 27.6 h ruling 8 accepted. The slice is 169 min (ruling 8 guessed about 1 h). | Table rows 04 (1812 min, 404.2 g) and 01 (169 min, 33.9 g). I did not slice the dome myself. | Write the number in BUILD_PROTO's row and the note "about 30 h at 50 mm/s walls; faster on a modern printer (est.)", so the founder plans the run. No change to the part asked. |
| A-print-8 | MINOR | `fdm/printcheck.py` (lead) | printcheck slices all bodies of a file as one: a support whose foot or top is fused to the part (no empty layer, or closer than 0.25 in plan) shows no fault and no "on-gap" row; it counts as material that carries. The cap's ear feet (A-print-5) and the frame's spoke fins (A-print-4) pass printcheck with 0 FAILED. | `printcheck.py` `check()`: one mesh, `layers_of(m, h)` on the merged bodies; only the merged layer's own gaps count as "fused". | Add the per-body rows of `audit_print/sup_audit.py` to printcheck (or to `run_package`): least plan gap support-to-part (limit 0.3), part over 0 empty layers above a support (limit 0), support foot on the part over 0 empty layers (limit 0). |

Counts: BLOCKER 0, MAJOR 2, MINOR 6.

## Verified and found right

- printcheck, my own run, all 36 files: 0 FAILED; no island, no slope; worst ledge 0.60 (bracket), worst bridge 4.58 (lower drum).
  Bridges over 1.5 mm, where they lie: lower drum deck underside print z 10.0 (4.41, r 39 to 57) and r 32.7 to 35.4 z 10.6 (4.58):
  air-path ceilings, not functional; basket flange underside z 6.0 (3.45, r 58), frame ring underside z 4.4 (3.13), drum top skin
  z 6.4 to 8.6 (up to 2.91), hat and wheel webs (1.54, 1.61). None is a seat, sliding face, ball track or thread flank.
- Functional faces on supports, as declared: hub lug undersides on toothed fins (print z 12.4, bridges 1.24 between teeth, 90 to
  93 mm2 per piece over one empty layer); the cap's ear seats on 5 fins (1.7 mm2 each over one empty layer); the dome's nut land on
  rings at 1.24 pitch (see A-print-6). The hub's flange cone prints as ledges of the 0.6 bracket every 0.4 (z 6.4 to 8.2,
  128 to 136 mm2 a layer), with the support 0.4 below (255 mm2 a piece): as ruling 52 accepted.
- Holes with a horizontal axis: no file has a bridge over 4.6 in printcheck, so no unroofed horizontal hole over dia 6 exists outside
  the supported zones.
- Slicer against printcheck (step 5): bridge lines' longest free stretch cap 8.1, frame 11.4, drum 14.7 (limit 15); in the drum's
  deck layer (top z 10.2) the slicer draws 12.9 m of bridge lines with a free stretch of 14.7 where printcheck sees a span of 4.41:
  the slicer lays the lines along the ring between fins. Within the limit, and the deck underside is not functional. The cap's ear
  feet: the slicer keeps the empty layer that printcheck does not see (A-print-5). The frame's spoke fins: the slicer keeps 0.22 of
  air (A-print-4). The slicer's "support wanted" for the three files (5,248 / 20,344 / 7,564 mm) lies where the designed supports
  stand (z up to 15.6 / 21.4 / 13.4).
- Support pieces: count in each STL = count in the `remove` sentence (hub 3, nut 6, cap 18, basket 12, frame 18, drum 15, drum top
  12 sectors + 4 combs + 4 ears, hat 1, wheel 1, head base 5, head cap 8, dome 6, slice 1). Every piece is one closed body that
  stands on the bed, except the drum's three foot pieces, the head base's five combs, the head cap's four pocket combs (foot on the
  part over one empty layer: 30 to 44, 7.8 to 8.7, 8.2 mm2) and the cap's ear supports (A-print-5). Face over each piece: dome 609,
  drum top 334, cap 375 (inner) / 64 (outer), drum 101 to 210, nut 340 to 448, basket 153, frame 25 to 51 mm2: all under the
  1,000 mm2 of rule 2.4. Plan gaps: hub 0.46, basket 0.60, dome 0.54, frame cup and ring pieces 0.35 or more, drum pieces 1 to 14
  0.296 to 0.353; nut 0.295, hat 0.293, wheel 0.294 (0.3 within the facets).
- Ways out (sections and pictures): the drum's 12 sectors come straight down out of the skirt (fin tops below every face above them;
  `png/rz_drum_15.png`); the cap's 12 inner sectors (r 34.5 to 70.45) pass the skirt's bore (r 70.85) downward; the dome's six
  pieces come down out of the open dome; nothing is trapped in a closed space in the 13 supported files.
- First layer: seat ring 36,382 mm2 (329 across, 11.6 high) without brim: enough (est.); top ring 11,370 mm2 with brim 5; dome
  foot 4,213 mm2 (part alone) with brim 5; lower drum 373 mm2 with brim 5 (ruling 30); pilot sleeve 140 mm2 with brim 5; drum top
  125 mm2 + four one-layer ears (150 mm2 each, 0.027 from the columns, ruling 68); hub 485 mm2 (sleeve end, 15.4 high) with three
  support feet of 1,595 mm2; cap 924 mm2 (skirt ring 2.0 wide, 151 across) with twelve feet of 991 mm2; nut key 3,752 mm2 for a
  49.6 high tool (the tongue at 50 deg from the bed rises over its own ring); the small parts (plugs 21, caps 29, segments 48,
  bolt 55, USB plug 78 mm2) are told to print together on one plate.
- Thin and small: part areas under 0.40 are top-layer slivers (hub lug tops 3.6 to 4.9 mm2 at z 15.3, drum skirt top 101 mm2 at
  z 17.9, drum top 104 mm2 at z 2.9, nut key 3.0 mm2), the nozzle ring's crest (143.5 mm2, C-cart-10 as accepted), the basket arm's
  45 deg slit (two 0.3 strips at z 14.8 to 15.0: the slit fuses there; the blade pass of ruling 62 is in the table) and the head
  base tongue's 0.4 x 45 bed chamfer (7.4 mm2 at z 0.1). Near the head base tongue the only gap under 0.25 is 0.12 mm2 at the end of
  the slit (r 33.1, 218 deg) in the first two layers (`png/zoom_base_tongue.png`): not judged further.
- Print table summed (quantities applied, 02b left out as the alternative): **one lid's parts 93.9 h, 1,079 g (28 files);
  with the fit test, the three tools and the dome slice 104.1 h, 1,208 g (35 files)**. Designed supports in all files: 289 cm3,
  about 360 g (est., solid PLA): about 30 % of the filament. Longest prints: dome 30.2 h, drum top 10.9 h, cartridge cap 9.7 h
  (then seat ring 9.6 h, lower drum 7.9 h). Over 30 h: the dome only (A-print-7).

## Not checked

- Slicing of the dome, drum top, basket, hub and the head parts by me (only cap, frame, lower drum); the dome's G-code.
- Whether the single-line walls of A-print-1 actually stand (no part was printed; the test slice will show it, with shorter arcs).
- The 0.4 x 45 bed chamfer on every fit, bore and thread start: not checked file by file (only the head base tongue seen).
- Pins under dia 3 and slots under 0.4 outside the places named above: not searched systematically.
- Engraved / raised text ("LOCK" on the drum top and the cap): stroke width in 0.2 layers not measured.
- Warping of the 329 mm seat ring and the 288 mm dome: judged on the bed area only (est.), not computed.
- Pull force of any support piece: not measured (no print).
