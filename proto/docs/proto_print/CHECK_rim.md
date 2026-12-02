# Check of package "rim" (M-D01 dome, M-D02 seat ring, M-D05 top ring): printed test version

Job "P-rim check", 2 December 2026. I did not design this package and I changed no model file. Checked: `fdm/pkg_rim.py`,
`HANDOVER_rim.md`, `fdm/out/rim_report.txt`, `rim_parts.json`, the STL, brep and png files of M-D01, M-D02 (both files), M-D05,
against DEFINITION.md and LEAD_NOTES.md (rulings 1 to 18 as of 06:50). My scripts and their logs: `proto/cad/p1/fdm/out/check_rim/`
(`sect.py`, `fits.py`, `twist.py`, `screw_alone.py`, `supports.py`, `webgap.py`, `slice_dome.py`, `neigh2.py`, `pics.py`; `*.log`,
`printcheck.json`, `seat_below.png`, `seat_above.png`, `top_bosses.png`). All my measurements are on the solids in `fdm/out/brep/`
or on the STL files, with my own sections and booleans, not with the package's check functions.

Verdict: the three parts print and go together, but seven things need the designer before the founder prints: two wrong assembly
instructions that would make him force or doubt the screws, the dome's support web (gaps, two welds, 50 mm bridges, removal), and
two of the lead's rulings that the package does not yet carry out.

## Findings

| id | severity | part | what | evidence | proposed correction |
|---|---|---|---|---|---|
| C-rim-1 | MAJOR | M-D05 / M-D02 | At the twist stop the holes do NOT line up: the boss's hole is 0.40 to 0.45 mm clockwise of the seat ring's hole. BUILD steps 11, 16 and 17 ("turn clockwise until it stops: the two halves line up"; "check through one screw hole: the thread is in the middle") are left unchanged by the hand-over, so the founder sees an off-centre hole and the tape of step 17 holds the ring in the wrong place. The hand-over's explanation is also wrong: the flat head's 90 deg cone centres the screw on the seat ring's hole when it seats; the top ring must move back 0.40 for the screw to be coaxial with the boss (if it does not, the screw forms a second thread 0.40 off the first one). | `twist.py` (log `twist.log`): boss turned from +6.0 mm in 0.05 mm steps: overlap 0 down to -0.40 mm, first overlap at -0.45 mm (0.524 mm3); shifted 0.15 radially: stop at -0.35 to -0.40. Cause: bay's clockwise round end R2.95 and boss end R2.55 are both centred 1.10 before the screw axis (pkg_rim.py lines 34 to 43 keep r4's `bay_cw_end`). Screw tip (dia 2.56 at z -62.85) still finds the 3.5 lead-in mouth at 0.40 off (0.40 + 1.28 = 1.68 < 1.75). | Move the bay's clockwise round end 0.40 towards the screw (centre 0.70 mm before the axis instead of 1.10) in the package's overrides, so that at the stop the holes line up; re-run RIM-P14. If not changed: the hand-over must amend steps 11, 16, 17 ("at the stop the hole looks 0.4 mm off; the first screw pulls the ring back"). |
| C-rim-2 | MAJOR | M-D05 | Hand-over assembly line 1 (replaces BUILD step 10): "run one rim screw into each boss ... Stop when the head touches the boss" cannot be done: the screw's tip reaches the blind hole's floor 0.30 mm before its head touches the boss. A founder who follows the line (or BUILD step 10's "the head must touch the boss each time") forces the tip into the 2.8 mm floor under the seen face (bulge or white mark on the seen face, or a stripped fresh thread), or rejects a good ring. | `screw_alone.py`: 92125A128 from `bought/fasteners.py`: head cone ends (dia 3.0) at z -69.12 in the assembly, tip z -62.82 (6.30 of shank). Run in alone, the head cone meets the boss's 0.4 lead-in after the screw moves 0.92 up: tip at z -61.90, floor at z -62.20: 0.30 past the floor. In the assembled stack the tip is 0.62 short of the floor (RIM-P17 is right for the assembly only). | Drop the pre-run (the screw forms its thread in step 18, in the stack, where its length is right), or reword: "turn it in until it stops on the bottom of the hole (about 12 turns); the head stays a little above the boss; do not force it". |
| C-rim-3 | MAJOR | M-D01 web | The web's tops are not 0.2 under the dome everywhere, as the hand-over says. Ring tops are drawn 0.2 under the cone at the ring's lower edge but are not on the layer grid, so in printcheck's own slicing 70 mm2 of dome lies directly on ring tops (no empty layer: welded) on three full circles, and 430 mm2 over two empty layers. The outermost ring (r 78.2 to 78.7) stands 0.04 in plan from the stair's first riser (r 78.74) for one layer: welded on a full circle (rule 2.4: 0.3 in plan). | `webgap.py`: dome over web with 0 empty layers 70 mm2 (print z 54.8 at r 76.15, z 55.4 at r 74.9, z 56.0 at r 73.6, z 62.8 at r 54.9: 2.4 mm2), with one empty layer 2044 mm2, with two 430 mm2. `supports.py`: gap ring top to dome in the y 0 section 0.18 to 0.50 (71 samples at 0.2, 144 at 0.3, 53 at 0.4); least plan gap 0.042 at print z 53.2. printcheck: fused 21 mm2 at z 53.3. | Put each ring's top on the print grid (multiple of 0.2 above the dome's bed) at the highest grid height that is 0.2 or more under the LOWEST dome layer above the ring, so that exactly one empty layer is left; outermost ring at r 78.2 - 0.3 or the stair's start at r 79.1. Re-run `webgap`-style count: 0 mm2 with no empty layer. |
| C-rim-4 | MAJOR (bridges measured in the slicer; their sag est.) | M-D01 web | The web's four annular shelves (0.6 thick, 6.5 between walls) are not bridged radially by the slicer: PrusaSlicer bridges each shelf in one direction, so about half its bridge lines run along the ring as chords of 46 to 56 mm free length. printcheck measures 6.5 (radial) and passes them. A sagging or failed first shelf layer is under the rings that carry the nut land, 20 h into a 27.6 h print. | `slice_dome.py` (slicecheck's own settings, supports off; log `slice_dome.log`): "Bridge infill" moves on the shelf layers: print z 53.2 longest 55.9 mm (90 deg to radial, r 69.4), z 56.6 52.9 mm, z 59.0 49.8 mm, z 61.6 46.4 mm; 316 to 502 moves per shelf layer more than 60 deg off radial. | Replace each flat shelf by a 45 deg conical shelf from wall to wall (prints without a bridge), or tie the two walls under each shelf with radial fins 0.5 thick every 6 mm of arc so that no free span exceeds 6.5 in any direction. Check the G-code again. |
| C-rim-5 | MAJOR (force est.) | M-D01 web | "Pull the web (in one piece) down out of the dome by its two tabs" will not work: 27 full rings carry about 5,200 mm2 of ring tops 0.2 under the dome (plus the welds of C-rim-3); the two tabs are 1.2 x 8 x 12 mm and hang on a 0.5 ring. Even a weak interface (0.3 MPa, est.) needs about 1,500 N, far beyond a finger pull on such tabs. In practice the web comes out ring by ring with pliers, inside a 70 mm deep dome, next to the nut land (a clamp face). BUILD's tool list has no pliers. | `supports.py`: web top area with a gap under 0.45: 5,228 mm2 (section, revolved); tabs x 33.95 to 46.2, 1.2 thick, z 0 to 8. Web is one body (87.7 cm3). Picture `fdm/out/png/M-D01_dome_below.png` looked at. | Removal text: "turn the dome over; with flat pliers pull the rings out one by one from the outside in, then the shelves; never lever on the hole's land". Flat pliers on the tool list. Break the web into 6 sectors (1.0 slots through shelves and rings) with a tab per sector so that pieces come out. Ruling 8's test slice (C-rim-7) must show it before the long print. |
| C-rim-6 | MAJOR | M-D05 | Lead's ruling 7 is not carried out: the self-cut holes in the 12 bosses are still dia 2.7 (ruling: 2.8 where the wall is under 1.35), and RIM-P15 is still FAILED in the report. | Section at 15 deg (`fits.log`): hole 146.8 to 149.5 = 2.70 at z -68.0 to -62.4; boss 145.6 to 150.7 = 5.10; wall 1.20 (1.05 after a 3.0 thread is formed). `pkg_rim.py` line 60: `HOLE_FORM = RULES["hole_M3_form"]` (2.7). | Hole dia 2.8 in `top_hole()`, RIM-P15 to the ruling's limit, re-run with the slicer, hand-over table updated (wall 1.15). |
| C-rim-7 | MAJOR | M-D01 | Lead's ruling 8 is not carried out: there is no `M-D01_dome-test-slice` file, part row or assembly line ("print this slice first"). The stair (C-rim-9), the web (C-rim-3 to -5) and its removal are exactly what it must prove. | `fdm/out/stl/`: only M-D01_dome, M-D02 (2 files), M-D05; `rim_parts.json`: 4 rows; HANDOVER_rim.md: no such line. (`fdm/out/test/dome_sector.stl` from `sector_test()` is a 12 deg tuning file, not a release part.) | Add the 30 deg slice (foot to hole, with its share of the web, corrected per C-rim-3/4) as a part row and an STL, with the hand-over line. |
| C-rim-8 | MINOR | M-D05 / M-D02 | Each self-cut PLA thread would be formed or re-run three times (hand-over line 1 = step 10, then BUILD step 11's dry fit with 12 screws tightened and removed, then step 18), and BUILD's tool section still says for rim screws "stop when a firm push no longer turns it", which strips PLA. The hand-over's "head seated + 1/8 turn" is the right feel (ruling 10) but its load is at the limit: 1/8 turn = 0.0625 mm into a stack of about 3,300 N/mm (est.) = about 200 N, thread shear 8.4 MPa against 8 across layers (designer's own formula); boss root in tension 6.5 MPa x about 1.5 at the R0.5 (est.). | Stack stiffness (est.): boss 3300 x 25.9 / 7 = 12,200 N/mm in series with thread, walls, pad, head seat (each 14,000 to 43,000 N/mm, est.). RIM-P20 uses 0.10 N m = 167 N. | Hand-over: no pre-run (C-rim-2), dry fit of step 11 without screws (tape mark at the stop), "head seated, then stop; one eighth only if the joint still moves"; the lead removes the "firm push" sentence for rim screws in BUILD_PROTO. |
| C-rim-9 | MINOR | M-D01 | The stair between r 78.5 and 104 is printed as 0.63 to 0.75 mm of overhang in one layer and none in the next (on average 58 to 62 deg from the vertical), on a 288 mm round face. It passes printcheck (ledge 0.33 to 0.50 beyond the rule, never 3 layers running) but is at the edge of what PLA does cleanly: curled edges are likely (est.), not a functional face. | printcheck.json: 63 ledges, r 75 to 104, worst 0.50 at print z 52.8 (r 79.5). | No model change; the test slice (C-rim-7) shows it. |
| C-rim-10 | MINOR | M-D01 | The dome's brim (5 mm, `settings`) is on the foot's outer edge, which is the locating face in the gland wall (0.20 a side). A brim stub left there stops the foot dropping in. | `rim_parts.json` M-D01 settings brim 5; foot face r 144.1, 0.4 x 45 at the bed; gland wall r 144.3. | Note in the part's `notes` and the assembly text: "cut the brim off the foot and run the knife round its lower outer edge; the foot must drop into the seat ring without force". |
| C-rim-11 | MINOR | M-D02 trimmed | The ring trimmed to dia 318 seats on pans up to dia 318 only (r4's pan seal reached dia 326), and it does not fit a 320 mm bed with printcheck's 5 mm margin (318 > 310). | `trim_318()` r 159.0; r4 S1 r 124.5 to 163 (template dia 249 / 326). | Say in its notes: "for a 320 bed with no margin; pans up to 318 mm across". (Designer's open item 7, confirmed.) |

Count: 0 BLOCKER, 7 MAJOR, 4 MINOR.

## What I verified and found right

1. **Re-run from a clean start** (`rerun.log`, with the slicer): `package rim: 4 parts, 0 FAILED`, the same sizes, volumes, bed areas,
   print times (dome 1656 min, 400 g; seat ring 573 min; trimmed 514 min; top ring 152 min) as the designer's report; check rows
   28, 1 FAILED (RIM-P15), so the process exits with code 1. All three parts of the definition's list are there, plus the trimmed
   seat ring (definition 5). Absorbed parts: S1 (seat ring), S2, S3, G1, S7, G2, G6 (dome): each with its land, as definition 4.
2. **printcheck on the STL files** (`printcheck.json`): 4 files, 0 FAILED. Dome: 2 bodies (dome 254.9 cm3, web 87.7 cm3: the web is
   one piece and stands on the bed, six walls 0.5 thick, closed rings, tied by the shelves; the tallest free wall is a closed ring,
   not a fin). Seat ring: 1 body, 36,382 mm2 on the bed, no bridge, ledge or slope. Top ring: 1 body, 11,370 mm2, none. Thin and
   fused areas located (`layers.log`): dome thin 136.8 mm2 = the last layer of the top; dome fused 160 mm2 = the V-groove between
   shell and foot (same part); seat ring thin 55.6 mm2 = the top layer of the wall tops (gland wall top flat 0.48 wide, outer wall
   0.30 at z -61.45: its last layer may not print; the top ring then bears on the gland wall there; contact stress about 3 MPa, est.).
   Pictures looked at: the designer's five, and mine from below and above (`seat_below.png`, `seat_above.png`, `top_bosses.png`).
   No pin under dia 3, no text, no wall under 0.9 in the parts (web fins 0.5 as allowed).
3. **Overlaps, all 0.000 mm3** (`fits.log`, booleans): dome / seat ring, dome / top ring, seat ring / top ring, dome / r4 hub, dome /
   r4 nut, dome / trimmed seat ring, trimmed seat ring / top ring, screws / seat ring, screws / dome; dome / printed hub M-H01 of the
   hubnut package (in progress) 0.000 and distance 0.000. Screws / top ring 6.82 mm3 each = the thread the screw forms (r 1.35 to 1.5
   over 5.1 mm): the designed self-cut thread, not a fault.
4. **Fits, my sections at 0, 7 and 15 deg**: dome foot / gland wall 0.200 radial (locating); foot on the web 0.000; foot top to the
   top ring 0.200 (z); boss 5.10 in the 5.90 channel: 0.40 a side (free 0.30 or more); boss end 0.20 over the pad; screw shank 3.0
   in the 3.5 pass (0.25); head 6.0 in the 7.0 counterbore (0.5); head on its 45 deg seat 0.014; tip 0.62 under the hole's floor in
   the stack; dome hole / r4 nut collar 0.200 at z -1 to -3 (0.33 at z -3.5); hub flange cone and nut cone on the lands: distance 0.
5. **Master faces against r4**: gland wall inner face r 144.30 and outside r 152.00 as r4; top ring bore r 139.0 and outside r 152.0
   as r4; top ring 0.08 lower (declared). Dome outside = r4 glass outside within 0.01 at r 48 to 72; r4 glass outside the dome 0.000
   mm3; the dome stands above the glass's sphere only at the hub land (r 50.4 to 53.7, up to 1.5, under the hub flange) and the foot
   (under the top ring). Underside thicker than the glass only r 45.2 to 104 (0.84 at r 60, nut land; up to 0.4 on the stair).
6. **r4 neighbours** (`neigh2.log`, from the r4 round-trip STEP files in `out/r4_wip/`, 30 Nov / 1 Dec): overlap 0 with the nozzle
   ring (distance 0.027, same as the r4 glass: unchanged), cap 5.32 (same), lower drum 3.27 (r4 glass 4.68: the hub land, still
   clear), basket 7.18 (7.48), filter frame 7.83 (7.93).
7. **Motion**: twist path in 0.05 mm steps from +6.0 mm to the stop: no overlap anywhere before the stop, nominal and with the top
   ring 0.15 off radially (C-rim-1 is about where the stop is, not about the path). Lowering the top ring over the dome: the dome is
   at most r 136.97 at z -61.7, the bore r 139.0 (2.0 clear). The dome's foot drops into the wall with 0.2 a side.
8. **Screws**: M3 x 8 92125A128 (BUILD BP-17, no new fastener): length fits the stack, head seated, tip 0.62 clear, 5.1 to 5.2
   engaged (rule's 6 not reachable, accepted by ruling 7).
9. **PLA, dome clamp** (est.): hand on the nut 3 to 5 N m gives about 285 N, with the key at 15 N m about 850 N; bearing on the hub
   land (1,079 mm2) 0.26 to 0.8 MPa, bending of the land about 3 MPa: well under 20 / 8 MPa. Top ring plate punching at 200 N over
   20.4 x 2.0 mm2: 4.9 MPa (< 8).
10. **Assembly at the bench**: dome in, top ring on and turned, tape, lid over into the bowl stand, screws from below with the 2.0 key
    in a 7.0 counterbore 2.2 deep: all reachable and visible. Taking apart: screws out from below, ring turned back and lifted,
    dome lifted out: no hidden catch.

## Not checked

- No part was printed. The force to pull the web (C-rim-5), the sag of the shelf bridges (C-rim-4), the curl of the stair (C-rim-9)
  and the stack stiffness (C-rim-8) are estimates. Bridging was looked at in PrusaSlicer only; the founder's slicer is not known.
- The r4 neighbours were read from the r4_wip STEP exports of 30 Nov / 1 Dec, not built fresh (a fresh build of lid_cartridge and
  lid_basket did not finish in 900 s). The upper lid, boards and pack are not near the rim and were not checked.
- The hubnut package's printed nut (not yet in `fdm/out/brep/`) against the dome; hub / nut thread engagement over the dome's land
  (hubnut's check). The cart package's nozzle ring against the dome (cart adapts; r4 distance 0.027).
- Shrinkage of a 288 mm dome against a 329 mm ring printed separately (the 0.2 locating gap assumes the same scale on both).
- The dome as a shell under the upper lid's weight and twisting: not computed. The pan seat of the trimmed ring on a real pan.
- No whole-lid check (lead's work).
