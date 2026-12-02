# Check of package "drum" (M-FW01 lower drum, M-F02 pilot sleeve, M-F01 inlet guard, M-F04 plugs, M-F05 caps): printed test version

Job "P-drum check", 2 December 2026. I did not design this package. I changed no model file. Scratch scripts, logs and pictures:
`proto/cad/p1/fdm/out/check_drum/`. The designer's files as handed over are copied to `check_drum/orig/` (STL md5 in `orig/md5.txt`).

## 1. Re-run from a clean start

`bash -c "ulimit -v 4500000; timeout 1500 python3 fdm/pkg_drum.py"` (slicer on), log `check_drum/rerun.log`, exit code 0:
- `package drum: 5 parts, 0 FAILED` and `own check rows: 46 rows, 0 FAILED`: reproduced. The five STL files are byte-identical to the
  handed-over ones (md5 checked). Sizes, volumes, bed areas, bridge 6.7, ledge 0.43, on-gap 4611 mm2, print 462 min / 71.1 g as the report.
- BUT this run still used the `run_package` of before 06:53 (the process had imported it). The lead's tools changed at 06:53-06:54
  (ruling 19: the slicer's bridge lines are measured; a bridge fault is no longer excused by designed supports). My direct run of the
  current `fdm/slicecheck.py` on the five STL files (`check_drum/slicecheck.log`, `.json`) gives **M-FW01 FAILED: 14 bridge lines with
  more than 15 mm of air under them, longest free stretch 25.7 mm at print z 10.20, x 2.0, y 54.1** (the deck underside over the key
  foot). With the current tools the package run therefore ends with 1 FAILED part (C-drum-2).
- Parts against the definition's list (section 3): M-FW01, M-F02, M-F01, M-F04, M-F05 are there; M-S01 is absorbed into M-FW01
  (stated in `replaces` and in the hand-over, reason: no creep reason for steel at this load in a cold test; the definition's
  baseline allows it). Nothing is missing.
- Rulings made after the hand-over (06:43) that this package does not yet meet: 11 (guard holes 3.0 across flats, open area within
  5 %), 19 (ring bridges), 20 (supports that let go: toothed tops, pieces of 1,000 mm2 or less with their own tab), 21 (support
  layer grid under slopes). See the findings.

## 2. Findings

| id | severity | part | what | evidence (numbers, files) | proposed correction |
|---|---|---|---|---|---|
| C-drum-1 | BLOCKER | M-FW01 web | The web is one piece with about 4,600 mm2 of the drum resting on it (0.2 gap), plain flat fin tops, no teeth, one grip: the centre post dia 10, tied to the web only by a cross of two bars 1.0 x 3.0 mm. Ruling 20 rejects exactly this ("pull the whole web out in one piece ... not accepted"). The founder will either break the cross off the post or tear fins off and leave them under the deck. | printcheck on the STL: on-gap 4,611 mm2 (`check_drum/printcheck.json`); my layer script (`supports.py`, `supports.log`): support area inside r 29 above z 3.0 is 78.5 mm2 = the post alone, 174.4 mm2 below z 3.0 (post + cross); pictures `check_drum/png/drum_from_below.png`, `drum_web_alone.png`. | Cut the web into sectors of 1,000 mm2 of face or less (e.g. 12 sectors of 30 deg, plus the bore ring under the land), each with its own tab reaching the skirt's open end; toothed fin tops (teeth 1.0 long, 1.5 apart) per ruling 20; drop the centre post. |
| C-drum-2 | MAJOR (package run FAILS with the current tools) | M-FW01 | Ring-shaped bridge: the deck underside over each foot and lead shelf (no fins there, r 52.3 to 59) is bridged by the slicer along the ring. | current `slicecheck.py` on the STL: 14 bridge lines over 15 mm, longest free stretch 25.7 mm at print z 10.20, x 2.0, y 54.1 (key foot, 88 deg) (`check_drum/slicecheck.log`). printcheck alone sees radial spans of 6.7. Section picture `png/drum_keyfoot_section.png`: no fin over the foot. | Ruling 19: radial walls 20 deg apart or closer, or fins standing on the foot top with a 0.2 gap under them as well (ruling 14; the foot top is the seat, so the fins' feet need the one empty layer), then re-run the package with the slicer. |
| C-drum-3 | MAJOR | M-F05 caps | The caps are not held. The rib is full size (r 3.65) only in its first layer (z 10.30 to 10.49) and tapers to r 3.2 at the top; that first layer sits in the pocket's mouth chamfer (pocket r 3.74 at z 10.35, r 3.50 from z 10.6). Real interference 0 to 0.07, not 0.15. With the drum assembled the pocket mouths face down: a loose cap drops onto the hub flange at r 51 (twist-lock zone). Also no 0.4 chamfer on the cap's bed edge (rule 2.3). | `fits.log`: cap/drum overlap 0.03 mm3 per cap (whole cap); pocket radius 3.74 / 3.50 / 3.50 at z 10.35 / 10.6 / 11.0. D-CAP4 measures the rib at z 10.4 against the pocket radius at z 10.8, so it reads 0.15. | Put the ribs' full size in the middle of the cap (z 10.5 to 10.9), lead-in at the top, 0.4 chamfer on the bed edge; or a thicker cap (1.0) with ribs over 0.6. Measure the crush at the same z as the bore. |
| C-drum-4 | MAJOR | M-F01 / M-F02 | The guard can lie 0.6 off centre in the recess before the sleeve goes in (guard r 36.4, recess wall r 37.0), but the sleeve's step wall (r 36.6) has a square top edge and no lead-in: its top face (z 9.49, r 36.6 to 38.8) lands on the guard's rim over up to 0.4 and the "firm push" (crush ribs) crushes or tilts the 0.6 disc. The founder cannot feel the difference between ribs and guard. | `fits.log`: guard z 9.03 to 10.70, drum at z 9.8 from r 37.0; sleeve step at r 36.2: z up to 9.0, step wall to 9.49; section `png/sleeve_guard_section.png`. Only the centred case is in the designer's rows (D-GD1 0.2). | 0.5 x 45 lead-in on the step wall's top inner edge (r 36.6 -> 37.1 at z 9.49) so that the sleeve centres the guard, and an assembly line "centre the guard by eye before pushing". |
| C-drum-5 | MAJOR | M-FW01 (twist-lock) | The vertical window that lets the lug pass from the opening onto the shelf is r4's 0.4 (beam over the opening above, shelf below, both under the same lug at 10 to 12 deg of the turn). In print both the beam underside (on the web) and the hub's lug undersides (on the hub's web) are supported faces that sag (est. up to 0.3, hand-over note 3). With the drum's faces grown 0.15 the path is free at ONE height only (dz -0.2) instead of 0 to -0.4; with the lug also 0.15 thicker it binds. | My sweeps (`motion.log`, `grow.py`/`grow.log`): nominal drum free at dz 0, -0.1, -0.2, -0.3, -0.4 over 30 -> 0 deg in 0.5 deg steps; drum grown 0.15: overlaps at dz 0 (0 to 20.5 deg), -0.1 (0 to 19.5), -0.3 (9 to 30), -0.4 (8.5 to 30); free only at -0.2. | Raise the beam underside over the openings by 0.2 (to 0.6 over the lug tops); it stays under the boss-face stop (0.8 over the track, D-TL7), so the down-stop does not change. Re-run D-TL3, TL8, TL9. |
| C-drum-6 | MAJOR | M-F01, M-F02 (air) | Ruling 11 (air paths within 5 % of r4) is not met and the package has no row for its smallest section. Guard open area 1,682 mm2 against 2,312 (-27 %). Free plan area between r 36.26 and 44.9 (outside the hub's register): -2 % at z 2.5, -3.5 % at z 5.0, -11 % at z 6.5, -28 % at z 8.0 (the sleeve's 45 deg cone and the new bore ring wall). | `pics.log`: guard solid area inside r 36 = 2,390 of 4,072 mm2; sections printed / r4: 1,248 / 1,272 (z 2.5), 1,936 / 2,006 (z 5.0), 1,794 / 2,006 (z 6.5), 1,428 / 1,975 (z 8.0) mm2. Whether z 6.5 to 8.0 outside the sleeve is on the flow path I did not establish. | Guard holes 3.0 across flats, webs 0.9 (ruling 11); designer states the smallest section of the path against r4 in a row, and keeps the sleeve's cone / bore wall out of the flow if that space carries air. |
| C-drum-7 | MAJOR | M-F04, M-F05 files | The BREP files of the plugs and caps hold ONE piece at x = y = 0 (cap at z 10.3 to 11.1, plug at z 13.1 to 15.3, both on the lid's axis, inside the inlet), not the 3 / 4 pieces in their assembled places. `fdm/integrate.py` loads each BREP as assembled: the whole-lid check will test them in the wrong place and miss 6 of the 7 pieces. | `fits.log` BBOX lines: plug x -2.60..2.60, cap x -3.65..3.30. tools.py: brep = "the part alone in the ASSEMBLED position". | `body` = compound of all pieces at their columns / bosses (as r4's `build()` did), the print body one piece. |
| C-drum-8 | MAJOR | M-FW01 | The drum stands on the bed on a ring 1.0 wide, not 2.0 as the hand-over's comparison table says; everything else of the first layer is the (unfused) web. 45 g of part for 7.7 h on 373 mm2, no brim: a lifting edge makes the skirt and the feet out of flat. | First layer 3,236 mm2 total (printcheck) minus 2,863 mm2 of web (my `supports.log`) = 373 mm2 = 2 pi 61 x 0.97. | Brim 5 mm on the outside (settings brim=5, removed from the seen edge with a blade), or the skirt's inner taper ends at r 59.5 so the ring is 2.0. |
| C-drum-9 | MINOR | M-FW01 / M-F02 | The land (z 9.5), where the sleeve's flange stops, hangs: ledges up to 0.43 and bridges at r 37.1 in print layer z 9.2; fins under it at r 36.4 and 38.0 (pitch 1.6, the rule asks 1.5 for a functional face). The sleeve sits up to 0.3 lower (est.); guard play grows from 0.23 to about 0.5; nothing binds. | printcheck rows z 9.2 (`printcheck.json`), D-SL3. | Fin at r 37.2 as well, or accept and write it in the hand-over. |
| C-drum-10 | MINOR | column screws | D-ST2 assumes 150 N. "Head seated plus one eighth of a turn" in a stiff stack (M3, 0.5 pitch: 0.06 mm) is limited only by finger torque: at 0.3 Nm (est.) the clamp is about 500 N (est.), 35 MPa on the 14.1 mm2 under the head, over 20. | Head annulus dia 5.5 / 3.5 = 14.1 mm2; F = T / (0.2 d). | "Until the head sits, then stop", plus ruling 15's next-day check; or the lead keeps ruling 7's wording and accepts. |
| C-drum-11 | MINOR | M-FW01 feet | D-ST1 checks only the foot's bending in the layers (3.1 MPa). The weaker section is the thick wall above the foot, loaded in tension and bending ACROSS the layers: 30 N at 3.5 lever on 16.9 x 2.5 gives about 6.7 MPa (est., wall alone; the stop block adds section) against 8. | Hand formula: 30/42 + 6 x 105 / (16.9 x 2.5^2). | Add the row; with the stop block counted it passes. |
| C-drum-12 | MINOR | check rows | Rows that cannot fail: D-CAP5 (ok hard-coded True), D-PL2 (ok hard-coded True), D-GD2 (z gap not tested); D-CAP4 measures at the wrong height (C-drum-3); D-CAP3 0.20 is 0.19 on my solids at the chamfer. | `pkg_drum.py` lines 449, 458, 485. | Test the values. |
| C-drum-13 | MINOR | M-F02 | The sleeve's four crush ribs bite only about 1.0 mm in height (full r 40.15 from z 8.65 to 9.67; bore r 40.0 from z 8.5): 0.59 mm3 of crush in all. If they print 0.15 small the sleeve has 0.15 play on top of the 0.25 pilot gap. | `fits.log` radial probes at z 8.4 to 10.05. | Run the ribs down the cone to the bore's mouth (z 8.3) to double the length. |
| C-drum-14 | MINOR | M-F04, M-F05 | 21 and 35 mm2 first layers, 40 s and 21 s prints: printed one at a time the layers do not cool. | `slicecheck.log`. | Notes: print the 3 plugs and 4 caps on one plate (or beside the sleeve). |

Count: 1 BLOCKER, 7 MAJOR, 6 MINOR.

## 3. The founder at the bench (BUILD.md tool list: hex keys, 2 mm screwdriver, knife, tweezers; flat pliers and blade per ruling 20)

1. Web out of the drum: as drawn, by the centre post (C-drum-1); no way to judge the force; fins under the deck and the small rings in
   four pockets and under three bosses come out one by one with pliers. After C-drum-1's sectors: one tab per sector, reachable from
   the open skirt end.
2. Guard into the upside-down drum, pips down: it lies anywhere within 0.6 of centre; he must centre it by eye before the sleeve
   (C-drum-4).
3. Sleeve pushed in by thumb pressure on its flange until the flange stops on the land: the stop is felt (flange on land, D-SL3 0.01),
   the ribs give a "firm push" over about 1 mm only (C-drum-13).
4. Plungers: M4 cut through 9.8 mm of PLA from the chamber side with the 2 mm screwdriver in the plunger's slot: reachable (boss top
   z 14.3 is open before the drum top goes on); then the setting of BUILD.md 60-62 on the printed hub. Each re-setting turns the thread
   in PLA again: tell him to set once, slowly.
5. Plugs pressed in from the chamber side: reachable before step 64.
6. Column screws: from the deck side with the 2.0 key into the drum top's inserts; heads visible in the 7.0 pockets; the "one eighth
   of a turn" is a feel he can judge, but see C-drum-10. Caps by thumb: they do not hold (C-drum-3).
7. Taking apart: caps out with a knife tip (easy, they are loose), screws out, plugs out with a pick, plungers out (thread in PLA
   worn), the sleeve out by pushing on its bore from the chamber side through the guard (the guard's 0.6 disc lies in the way: he must
   push on the sleeve's flange edge through the inlet, not on the guard). Not stated in the hand-over.

## 4. What I verified and found right (my own code, numbers)

- Re-run reproduces the hand-over (section 1); STL files byte-identical.
- printcheck on the five STL (`printcheck.json`): 0 FAILED; drum 2 bodies (part 36.59 cm3, web 23.48 cm3, the web ONE piece);
  246 bridge rows (worst 6.74 at print z 10.0, deck underside, r 39 to 55.5), 88 ledges (worst 0.43, z 9.2, the land, C-drum-9), on-gap
  areas at z 2.0 (feet undersides), 5.4 (rails), 7.8 (bore ring wall), 8.4 (beam over the openings: the entry landing face, fins about
  1.1 pitch), 9.2, 10.0 (deck, 2,046 mm2), 10.6 (recess ceiling), 13.0 (screw-head seats on rings 0.8 pitch). Sleeve, guard, plugs,
  caps: no rows; slicer support wish 0 for all four.
- Web against the part, layer by layer with part and web sliced separately (`supports.py`): the part lies directly on the web in no
  layer (0 mm2); no web material stands on the part or starts in mid-air (0 mm2); web within 0.25 of the part in plan: 1.2 mm2 summed
  over all layers (0.03 mm2 per layer at r 54.1, 221 deg: negligible); within 0.3: 2.5 mm2; part with two empty layers over the web:
  6.8 mm2 in all (6.5 at print z 10.1, r 47.7, 96 deg, beside a boss gusset). The web stands on the bed in one piece (2,863 mm2) and
  nothing of the drum is under it: it can come out downward. Tallest fins 12.8 (pocket rings, 0.5 wall, round: stand without ties).
- Fits (`fits.py`, `fits.log`, on the BREP files): sleeve bore to the r4 hub AND to the printed hub `M-H01_hub.brep`: 0.250, overlap 0
  (register r 36.25, bore r 36.5). Sleeve to drum: 0.590 mm3 overlap, all of it in the four rib wedges (0.0000 outside them); sleeve
  OD 39.70 to bore 40.00 = 0.30 between ribs; rib tip 40.15 (0.15). Guard: overlap 0 with drum and sleeve; pips 0.20 under the ceiling;
  guard resting 0.03 over the sleeve step. Screws 92855A309 at z 13.3: overlap 0 with the drum, head seated (distance 0), tip z 21.3,
  pass dia 3.5 (wall at r 1.9 from z 13.3 to 16.7, relief above as r4). Cap to screw head 0.200. Plugs: pin end 0.312 over the plunger,
  overlap with the drum 0.29 mm3 each (ribs). Plungers overlap the dia 3.6 hole by 19.6 mm3 each (body dia 4.0: the thread they cut,
  intended). Boss wall 1.4 (r 1.8 to 3.2). Locked drum against r4 hub and printed hub: overlap 0, least distance 0 (the seat).
- Master faces (drum is master of the joint face z 17.0, the columns, the seam): printed against r4 lower drum (built in my process
  with r4 values) between z 16.0 and 17.5: nothing removed; added 9.49 mm3 per column at z 16.0 to 16.7 (the sleeve barrel hole filled:
  M-S01 absorbed, declared); joint face and stub tops unchanged; seam top side r4 at z 16.5 / 17.5; the fill under the seam lip at
  z 15.5 is declared in the hand-over.
- Motion (`motion.py`): landing at entry (30 deg) at dz -0.4 on both hubs (first overlap at -0.5); turn 30 -> 0 deg in 0.25 deg
  steps at dz 0, -0.2, -0.4: overlap 0 on the r4 hub and on the printed hub. Drum off centre 0.15 (x, y, and both): overlap only at 0
  deg, the stop face (1.5 to 2.1 mm3), i.e. it stops a fraction of a degree early; no bind on the way. Grown sizes: C-drum-5.
- PLA by hand: foot in-plane 3.1 MPa (as D-ST1); wall across layers about 6.7 MPa (est., C-drum-11); stop block 6 N on 8.9 mm2 (0.7
  MPa); plunger thread 10.2 N on 47 mm2 of PLA shear (0.2 MPa); column shear-out over the head 150 N on dia 5.5 x 3.7 = 2.3 MPa; no
  springs, snaps or ears in this package.
- Screws: M3 x 8 low head: head on PLA at z 13.3, 3.7 of PLA clamped, 4.3 of thread in the insert (the whole insert z 17.0 to 21.3),
  tip 1.5 above the hole's floor z 22.8 (the drum top's hole is the top package's, not built yet). Only BUILD.md fasteners are used
  (5b, 5i); no inserts in this package.

## 5. Not checked

- The package run with the CURRENT `run_package` (I ran the current slicecheck directly; its FAULT is C-drum-2).
- Where printcheck's "thin" 101 mm2 and "fused" 628 mm2 of the drum lie (not between web and part: my layer check shows 1.2 mm2 there).
- The force to pull the web, and how much of the deck underside lifts with it: not tried.
- The air path topology (which annulus carries fresh air), any flow number.
- Against neighbours not built yet or not in my scope: drum top (top package), fan wheel, cartridge cap and chimney (ruling 13: the
  lead's whole-lid run), the nut, the glass.
- Sag of the bridges and supported faces: estimates only; PLA interlayer strength of the founder's print.
- The printed hub's lug undersides as printed (sag) against the drum: only the nominal printed-hub BREP was swept.
