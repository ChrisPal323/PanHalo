# Printed test version, package "cart": hand-over (2 December 2026, after the correction job and follow-ups 1 and 2)

Module `proto/cad/p1/fdm/pkg_cart.py`. Commands (from `proto/cad/p1`):
`bash -c "ulimit -v 4500000; timeout 2400 python3 fdm/pkg_cart.py"` (all five parts, slicer on, check rows appended to
`fdm/out/cart_report.txt`); `--fast` (slicer off); `--only M-K01 --fast` (one part and its rows); `--nochecks` (no rows);
`--checksonly` (rows on the BREPs of the last run); `--only M-K01,M-C11 --keep` runs the listed parts only and keeps the
other parts' files, table rows and report lines from the last run; with `--keeprows` also the last check rows (only when no
geometry changed) (follow-up of 2 December).

Last run (follow-up 2 of 2 December, slicer on, `--only M-C10 --keep --nochecks`, then `--only M-C01 ...`, then `--only M-K01 ...`,
then `--checksonly`): **5 parts, 0 FAILED**; check rows: see "Runs" at the end. The single full command did not finish in its
2400 s on a machine shared by several jobs (load about 11): 31 min in, the basket alone had been built and was being sliced. Run the
parts one by one with `--only <pn> --keep --nochecks` (each 8 to 25 min with the slicer at that load), then `--checksonly` (about
15 min) (ruling 38).
**State: all five parts modelled** (M-K01 basket and M-C10 frame new in this job; rulings 47
to 52 carried out).

## M-K01 basket (new)

| | |
|---|---|
| What differs and why | Cone 45 deg: outer line (43.0, -43.0) to (50.0, -36.0) (r4 (41, -43) to (50, -36) = 52 deg from the vertical does not print); dish and flange heights as r4. 106 keystone slots with webs 0.9 of constant width (r4 116 x 1.5, webs 0.8): open area on the cone 12.88 cm2 measured (r4 12.89; AIR-02). Ruling 48: the cord S5 and the bead are gone; three spring arms (90 / 210 / 330 deg, the r4 bead places) 13.0 long along the rim, 1.0 thick, cut free by a 45 deg slit under them (normal gap 0.3) and a 0.5 slit at the free end; each carries a nub (4.0 wide, tip r 72.55, 45 deg flanks both ways) that clicks into the cap's V groove. Ruling 62: the slit's end at each arm's root is rounded R0.5 at both corners: a hole dia 1.0 through the wall along the slit's 45 deg plane, centred on the slit's old square end (the arm keeps its length; the hole's roof prints at 45 deg as the slit does). Key notches 2.1 wide (cap's keys 1.5: 0.30 a side), bottom z -26.3 (r4 1.3 x 2.0; the printed keys reach lower). Hook band taken off over the arms. Ledge "solid" (r4 builder option, no undercut lip), top z -31.6 (r4 -31.05): the frame sits 0.55 lower. Rim top -22.5 as r4. |
| Print position | Dish down (z -43.0 on the bed), 150.6 x 150.6 x 20.6. The flange's underside (5.4 to 6.4 over the bed) is the only face that needs support; nubs, arm undersides (45 deg slit), hook band (0.65 step), notch bottoms print without. |
| Designed supports | Ring fins 0.5 at r 49.95 and at 1.25 pitch r 51.0 to 72.25, plus 73.4 and 74.35, toothed tops one empty layer under the flange, on a 0.6 plate (r 49.5 to 74.5); the fin at 49.95 stops the slicer bridging the corner at the cone along the ring (it drew 21 mm lines without it; now 11.8 longest); 12 pieces of 30 deg, each with a tab outside the wall (r 74.3 to 78.0). Ruling 84: lift the basket off the bed, turn it over, and pull each piece straight away from the flange by its tab (straight up out of the turned-over basket, not outward: the inner fins stand higher than the flange's outer edge). 25.4 cm3. Print 364 min, 66.5 g with supports. |
| Fits | Pushed on straight: basket without its arms from 6.0 below to +0.28 in 0.25 steps: overlap 0 (BSK-01); hanging on the nubs: whole basket against the cap 0 mm3 (BSK-02), nubs on the groove's lower flank (BSK-03), rim 0.30 under the cap's shoulder (BSK-04: the up stop), keys in the notches (BSK-05). Snap: nub deflection 0.45, arm strain and force BSK-06 to 08. Root relief R0.5 present and clean (BSK-09). Strain at the root with R0.5 (BSK-10, est.): eps = Kt x 3 t d / (2 L^2), t 1.0, L 10.6, Kt 1.5 (est.; Peterson's stepped flat bar in bending at r/d = 0.5 / 5.4 gives 1.7, the arm bends out of the wall's plane, which concentrates less): pushed on (nub deflection 0.42 measured: nub tip r 72.58 to the skirt's r 73.0) 0.56 % nominal (BSK-06), 0.85 % at the root (1.0 % allowed in use; 0.73 % at Kt 1.3, 0.96 % at Kt 1.7); at rest, hanging, the nub's 45 deg flank takes the weight (0.56 N of basket, frame and grid as solid PLA, 0.19 N an arm, radial without friction) and the arm bends 0.050: 0.10 % at the root (0.3 % allowed held). |

## M-C10 filter frame (new)

| | |
|---|---|
| What differs and why | r4 shape in PLA (r4 builder), placed 0.55 lower than r4 on the basket's lowered ledge (flange 0.05 over it as r4): the ring's top keeps 0.95 to the cap's roof, 0.65 with the basket pushed up to its stop (r4 0.40 would close to 0.10). Finger tabs' end faces with sharp edges (r4 R0.3 there tessellates into open slivers; r4 parameter c10_tab_edge overridden in this process). No pack, lip, carbon or potting: it drops into the basket empty. |
| Print position | Right way up on its two finger tabs (z -35.95 on the bed), 145.0 x 145.0 x 40.4. Ruling 82: the part's own bed hold is the two tabs (151.6 mm2) plus four one-layer bed ears (0.2 thick, dia 16, centred on each tab's two ends on its mid radius r 68.2, 0.03 off the tab: bodies of their own, 170.5 mm2 each): 834 mm2 (FRM-07; supcheck 834); brim 5 in `settings`; notes: clean bed, glue stick. Cut-off line: turn the frame over, cut the four ears and the brim off the tabs' ends with a knife, blade flat on the tab's end face. Print 250 min, 38.4 g with supports and ears (slicer; brim not counted). |
| Designed supports | A: under the ring, flange and the three webs: ring fins (64.95 to 72.1) on a plate, 12 pieces with tabs outside (r 72.3 to 76.5), kept 0.3 clear of the two finger tabs; in the first two layers (print z 0 to 0.4) they keep 0.3 from the four bed ears and stand over them on-gap above (as the drum top's web, ruling 68). B: under each spoke (underside z -20.25 / -21.0): radial fins at 0.9 / 1.15 spacing plus a fin along each flank, tied across every 5 mm, one piece per spoke; the fins' outer ends at r 64.05 (ruling 82: 0.15 shorter; they keep 0.296 in plan from the web wall in the fins' top layer, print z 14.0 to 14.2, and 0.333 below it: supcheck, FRM-08). C: under the cup's floor grid and the cup wall: ring fins (hub, grid rings, cup wall) and radial fins under the six bars, toothed except at the hub, 3 pieces of 120 deg with tabs between the spokes. All stand on the bed. 16.4 cm3 with the four ears. |
| Fits | Frame against cap 0 mm3 (FRM-01); ring top to the cap's roof FRM-02; cup and spoke feet to the cap FRM-03; against the basket 0 mm3, flange 0.05 over the ledge, tabs' ends to the basket's flange (FRM-04 to 06). |

## M-C11 top grid

| | |
|---|---|
| What differs and why | r4 shape in PLA; not bonded. Ruling 61: a light press fit in the cup's three notches (notch 5.6, tab 5.0). One crush rib on the counter-clockwise flank of each tab, all three on the same side: 0.8 wide (r 32.2 to 33.0), 0.75 off the flank, so tab + rib = notch + 0.15. The ribs turn the grid 0.52 deg clockwise until each tab's plain flank bears on its notch (GRD-03: 0.001) and each rib is 0.15 into the other flank. (A rib only 0.15 into a flank of a centred tab would leave 0.15 free on the plain flank: the grid would turn and nothing would crush.) 30 deg lead-in on the rib's lower end, the end that enters first: 0.15 clear of the flank at the bottom, full size from 0.52 up (0.68 of the 1.2 thickness). The assembled BREP is the grid pressed in: overlap with the frame 0.234 mm3, all of it in the three ribs (0.078 each; GRD-01, 02). 0.55 lower than r4 with the frame. |
| Print position | Flat, as in the lid, rib lead-ins on the bed. No support. Print 5 min, 0.89 g (slicer). |
| Fits | Press: overlap = the three ribs only (GRD-01, 02); plain flanks bear (GRD-03). Push-in force (est., GRD-04): F = 2 mu p A, mu 0.3, A = rib overlap / 0.15 = 1.56 mm2 for the three ribs, p 30 MPa: about 28 N (14 N at p 15, the printed beads' crests; 56 N at p 60, PLA's compressive yield). The pull-out on the first removal is of the same order, less after the ribs have set. |

## M-C02 nozzle ring

| | |
|---|---|
| What differs and why | Bore dia 138.20 (r4 137.68): free 0.30 on the cap's land r 68.80. Inside bead left out. The 12 rib tops are cut to a sphere 0.70 inside the dome's inner sphere (ruling 50; was 0.30): the ring lies on six rigid rests and rides 0.40 up with the cap while it is turned; the rib tops then keep 0.30. The crest between the ribs stays where r4 has it. |
| Print position | Flat underside (z -19.43) on the bed. No support. Print 36 min, 7.4 g. |
| Fits | Land 0.30 (RNG-02, now measured on the land z -17.9 to -17.1); on the rests (RNG-03, measured); rib tops to the dome at home RNG-04; riding 0.40 and 0.55 (= +0.15 fat), turned 0 / 10 / 20 deg: overlap 0 (RNG-06, 07); nozzle crest to the dome AIR-01. |

## M-C01 cartridge cap

| | |
|---|---|
| What differs and why | (1) Ruling 49: chimney outside r 34.75 (r4 35.25) from the top face z -12.7 (0.3 x 45 root) to the top, r4's lead-in 1.0 x 30 deg at its top; bore r 33.75 kept (wall 1.0). (2) Ears 6.8 wide, tip r 36.10, z -11.2 to -10.0, 0.3 x 45 tip chamfer. (3) Ruling 48: the r4 square cord groove is turned as a 45 deg V (lower flank from r 73.0 at z -26.5 to the bottom r 71.65 at -25.15, upper flank out to -23.8): it prints, and the basket's nubs click into it. (4) Keys 1.5 wide (r4 1.0), r 73.0 to 74.2, top at the shoulder -22.2, underside 45 deg from the skirt at -26.45 (r4 keys hang 1.2 in print); they fill the groove where they stand. (5) Six rigid rests (r 72.3 to 74.3, 8 long) on the pad ledge carry the nozzle ring (pads S4 gone). (6) Plug stops with 45 deg undersides. The L-slots and the skirt band of the first model are removed. |
| Print position | Skirt end down (z -27.0 on the bed), 151.0 x 151.0 x 35.3. Print 579 min, 98.4 g with supports (54.9 cm3). |
| Designed supports | Inner web: concentric fins 0.5 at 1.25 pitch r 34.5 to 67.0 (plain tops under the 8 to 15 deg cone: ruling 52) and three toothed fins under the land ring at r 68.25, 69.25, 70.20 (outer face 70.45: 0.40 to the skirt's bore, C-cart-4); 12 pieces with tabs under the chimney's bore. Outer web under the shoulder: fins r 74.15, 75.0, 3 pieces, cut 0.3 clear of the keys. Ear supports (ruling 49): under each ear five radial fins 0.5 at 1.5 pitch (r 35.35 to 36.05), one empty layer under the ear's seat, on a foot strip 0.4 thick over the cap's top face z -12.7 (ruling 14), with a grip tab out to r 39.0; pull with flat pliers. Ruling 83: the cap's top face lies at print z 14.3 (a layer's mid-plane); the foot strips start at print z 14.6 (were 14.5), on the 0.2 grid, one full empty layer (14.4 to 14.6) over the layer that holds the cap's top face in every slicer; foot 14.6 to 15.0, fins 15.0 to 15.6, one empty layer under the ears' seats at 15.8 (CAP-E01, CAP-E02; supcheck: foot on the part 0 mm2, plan gap 0.603). |
| Fits | Ears on the printed nut along the bayonet path, riding and seated (BAY-01 to 04); chimney to the nut's ring bore (BAY-05: 0.75 to today's printed nut, 0.20 to ruling 49's bore r 34.95); bearing of one ear on a nut with ring bore r 34.95: nominal, 0.20 off centre, and 0.50 (0.20 + ear 0.15 short + bore 0.15 large) (EAR-05 to 07). Against the printed hub, dome, pilot sleeve, lower drum (CAP rows). |

## For the hubnut, drum, rim and top packages

- Hubnut (ruling 49): the nut BREP of 15:32 has its ring bore at r 34.95 (z -12.0 to -8.3); every BAY row ran against it: the
  chimney r 34.75 keeps 0.200 (locating, BAY-05); ears 6.8 wide, tip r 36.10 (slot bottom r 36.50: 0.40), seat z -11.2, top
  -10.0: path 0 mm3, flanks, tip and top 0.300 riding and seated (BAY-01 to 04).
- Hub: the chimney r 34.75 keeps 0.70 to the hub's well r 35.45 (CAP-H01).
- Drum: the chimney's outside above z -8.0 is r 34.75 (r4 35.25), its top lead-in 1.0 x 30 deg from r 34.18 at z 8.25: the gap
  to your pilot sleeve is 0.50 wider than the r4 faces you designed to (CAP-F02 states it).
- Rim: nozzle ring rib tops 0.70 under the dome's inside at home, 0.30 with the cap riding; nothing of the cart touches the dome.
- Nothing of the cart changes the basket's or frame's neighbours outside the cart.
- Whole-lid check (follow-up of 2 December): the top grid M-C11 and the filter frame M-C10 now overlap ON PURPOSE: 0.234 mm3 in
  all, 0.078 mm3 in each of the grid's three crush ribs (0.15 into the cup's notch flanks; GRD-01, 02). Any other overlap of
  the two is a fault. The grid's BREP is turned 0.52 deg clockwise against r4 (pressed in, plain flanks bearing).

## Interfaces I changed

1. Cap chimney outside r 34.75 (r4 35.25) from z -12.7 to its top (ruling 49; widens the gaps to the nut, hub and pilot sleeve).
2. Cap ears 6.8 wide, tip r 36.10, z -11.2 to -10.0 (hubnut's numbers 7.0 / 36.20; gaps widen).
3. Cap skirt: r4 outside r 73.0 kept; cord groove turned as a 45 deg V (bottom r 71.65 as r4); keys 1.5 wide with 45 deg
   undersides (r4 1.0 wide, flat underside). Inside the cart only (basket).
4. Nozzle ring: rib tops 0.70 under the dome at home (the dome is the rim's, unchanged).
5. Basket ledge top -31.6 and the frame and grid 0.55 lower than r4 (inside the cart only).

## Assembly: what the founder does differently from BUILD.md

1. Press the top grid into the cup's three notches: at each of its three tabs in turn, with a thumb (the small ribs on the tabs
   crush a little the first time; ruling 70). A knife tip under its rim takes it out. No pads, no cord, no glue, no pack, no carbon: the frame drops into the basket empty.
2. Take the orange pieces off as each part's `remove` says (cap: twelve inside, three on the shoulder, three small ones under the
   ears with flat pliers; basket: lift the basket off the bed, turn it over, and pull each piece straight away from the flange by its
   tab (straight up out of the turned-over basket, not outward), twelve pieces; frame: turn it over, cut the four thin bed ears and
   the brim off the finger tabs' ends with a knife, blade flat on the tab's end, then twelve round the ring, three under the spokes,
   three under the cup).
3. Basket: run a flat blade once through the slit under each of the three arms; each arm must spring out by finger pressure.
4. Lid upside down on the spanner. Lay the nozzle ring in the dome round the nut, ribs towards the dome. Then the cap, chimney
   first, through the ring; ears into the nut's three openings; push; turn 20 degrees until it drops. Locked when it has dropped
   and does not turn back without being lifted first (the nut has no sight notches).
5. Turn the lid right way up: the ring drops onto the cap's six rests.
6. Basket (with the frame in it): keys into the notches, push it straight up onto the cap until the three arms click (3 to 10 N,
   est.); to take it off, pull it straight down. Do not twist it.

## Not checked / open for the lead

1. The nut's ring bore r 34.95 arrived in the nut BREP at 15:32, during this job; the final rows ran against it. The cap is
   located by the chimney in that bore at 0.20: the hubnut package must keep the bore at r 34.95 from z -12.0 to -8.3.
2. Basket arm force 7.1 N (friction 0.2) to 9.8 N (0.35) in all, est. from a cantilever 10.6 long, 1.0 x 5.4; the hook band
   is taken off over the arms. The slit's end at the arm's root is now R0.5 (ruling 62; strain at the root BSK-10, est.).
   The slit under each arm prints with a 0.42 air gap at 45 deg (one empty layer each side): it may need one pass with a blade.
3. The cap's skirt wall at the V groove's bottom is 0.80 (r 70.85 to 71.65, r4's numbers): under the 0.9 rule, unchanged.
4. Basket and frame lie 0.55 lower than r4 (ledge -31.6): the frame's top grid and the plug stops are then 1.85 to 3.05 apart
   (r4 0.80); the grid is now pressed into the cup's notches by three crush ribs (ruling 61), so it cannot lift.
5. The nozzle crest stays as r4 (ruling 50): its top layer is a sliver 0.30 wide at print z 2.6 to 2.8, so the printed crest may
   end 0.1 to 0.3 lower and the nozzle gap be 5 to 14 % wider than AIR-01's 1.816 (est., C-cart-10 not changed).
6. Frame supports B (oblique flank fins) have plain tops; cup and ring supports toothed. Removal of every piece not tried (no print).
7. Basket key notches 2.1 wide: the r4 hook band is cut there too (notch through the band).
8. Not run: the slicer's own G-code beyond `slicecheck`; any whole-lid sweep; real sag of the ear seats on their fins.

## Runs

- `python3 fdm/pkg_cart.py` (slicer on), 2 December about 16:10: 5 parts, 0 FAILED: basket 364 min / 66.5 g, longest bridge line
  11.8; frame 248 min / 38.3 g, 11.4; grid 5 min / 0.9 g; ring 36 min / 7.4 g; cap 580 min / 98.4 g, 8.1. The slicer's own
  support wish (basket 6,690 mm, frame 20,344 mm, cap 5,248 mm) is information only: these parts carry designed supports.
  Its check rows: 45 rows, 1 FAILED: BAY-05's limit was written for the old nut (0.75); the nut BREP had meanwhile been changed to
  ring bore r 34.95 and the row measured 0.200, the locating gap. Limit corrected to 0.20 (0.17..0.25).
- `python3 fdm/pkg_cart.py --checksonly` (now covers all five parts) on the BREPs of that run: **45 rows, 0 FAILED** (the report `fdm/out/cart_report.txt` holds this block after the run's printcheck and slicer lines).
- Follow-up of 2 December, about 19:20: `--only M-K01,M-C11 --keep --nochecks` (slicer on): basket ok, 364 min / 66.5 g,
  longest bridge line 11.8, ledge 0.60, bridge 3.45; grid ok, 5 min / 0.89 g, no support wish; table `fdm/out/cart_parts.json`
  5 parts, 0 FAILED (M-C10, M-C02, M-C01 kept from the 16:10 run, code unchanged). Then `--checksonly` on the BREPs (19:47):
  **49 rows, 0 FAILED** (GRD-01 to 04, BSK-09, BSK-10 new). Pictures looked at: `M-C11_top-grid.png` (the ribs show as small
  steps on one flank of each tab), `M-K01_basket.png` (round slit ends at the arm roots). No picture from below.
- After ruling 70 (19:55): `--only M-C11 --keep --keeprows --nochecks` (slicer on) for the grid's new `notes` text only (geometry
  unchanged): grid ok, 5 min; table 5 parts, 0 FAILED; the 49 rows of 19:47 kept in the report (`--keeprows`).
- Pictures looked at: `fdm/out/png/M-K01_basket.png`, `M-C10_filter-frame.png`, `M-C01_cartridge-cap.png` (the ear supports
  show as small orange combs under the ears), `M-C02_nozzle-ring.png`, `M-C11_top-grid.png`. No picture from below was made.

## Follow-up of 2 December, second (rulings 82 to 84; AUDIT_print.md A-print-2 to A-print-5)

- M-C10 frame (ruling 82, A-print-2): four one-layer bed ears, 0.2 thick, dia 16, centred on both ends of each finger tab on its mid
  radius r 68.2, 0.03 off the tab (bodies of their own; the slicer joins them as a brim): 170.5 mm2 each. Bed hold 151.6 -> 834 mm2
  (FRM-07; supcheck 834). `settings` brim 5. `notes`: clean bed, glue stick. `remove`: turn it over, cut the four ears and the brim
  off the tabs' ends with a knife, blade flat on the tab's end face, then the 18 support pieces. 22 support bodies in the STL (18 + 4 ears).
- M-C10 ring supports (A): cut 0.3 clear of the ears in the first two layers only (print z 0 to 0.4); above they stand on-gap over
  the ears, as the drum top's web (ruling 68). Each piece still one body with its tab.
- M-C10 spoke supports (B, ruling 82, A-print-4): fin ends at r 64.05 (was 64.2): plan gap to the web wall 0.296 in the fins' top
  layer (print z 14.0 to 14.2; was 0.146) and 0.333 below it (was 0.188) (supcheck; row FRM-08 measures print z 4.6 to 14.3).
- M-C01 cap (ruling 83, A-print-5): the three ear supports' foot strips start at print z 14.6 (were 14.5), one full empty layer
  (14.4 to 14.6) over the layer that holds the cap's top face (14.3); foot 14.6 to 15.0, fins 15.0 to 15.6, seat 15.8: one empty layer
  (rows CAP-E01, CAP-E02; supcheck: foot on the part 0 mm2, part on the pieces 0 mm2, plan gap 0.603).
- M-K01 basket (ruling 84, A-print-3): `remove` and assembly line 2: "lift the basket off the bed, turn it over, and pull each piece
  straight away from the flange by its tab (straight up out of the turned-over basket, not outward)". No geometry change.
- New rows: FRM-07 (bed hold), FRM-08 (support plan gap at the web wall), CAP-E01, CAP-E02.
- `fdm/supcheck.py` on the three files: frame (`--brim 5`) ok, 23 bodies, bed hold 834 mm2; cap ok, 19 bodies, smallest plan gap
  0.278 (inner pieces at the bed, unchanged); basket ok, 13 bodies, 0.595.

## Follow-up of 2 December (rulings 61 to 64)

- M-C11 top grid (ruling 61): one crush rib on the counter-clockwise flank of each of its three tabs, 0.8 wide (r 32.2 to 33.0),
  0.75 off the flank (tab 5.0 + rib 0.75 = notch 5.6 + 0.15), 30 deg lead-in on the lower end (0.15 clear at the bed face, full
  size from 0.52 up). Pressed in, the grid turns 0.52 deg clockwise and each rib is 0.15 into its notch's flank.
- M-C11 rows: GRD-01 (overlap with the frame = the three ribs only, 0.234 mm3), GRD-02 (0.078 mm3 per rib), GRD-03 (plain flanks
  bear, 0.001), GRD-04 (push-in force est. F = 2 mu p A: 28 N, 14 to 56 N); the old GRD-01 (free 0.30 to the flanks) is gone.
- Whole-lid check: grid and frame overlap on purpose, 0.234 mm3, in the ribs only (section "For the hubnut, ..." above).
- Assembly line 1: "press the top grid into the cup's three notches", in ruling 70's words (each tab in turn with a thumb; a
  knife tip under its rim takes it out); the grid's `notes` say the same.
- M-K01 basket (ruling 62): R0.5 at both corners of the slit's end at each arm's root (hole dia 1.0 along the slit's plane);
  rows BSK-09 (relief present) and BSK-10 (strain at the root, est.). The "one pass with a blade" line stays (assembly line 3).
- Package command: `--only` takes a list; `--keep` keeps the other parts' files, table rows and report lines. Only M-K01 and
  M-C11 were run again; M-C10, M-C02 and M-C01 (code unchanged) keep their files and rows of the 16:10 run.
- Rulings 63 and 64: nothing changed (open points 3, 4, 5, 6 accepted; the nut's ring bore r 34.95 is the hubnut's master face).

## Finding -> what was done (CHECK_cart.md, rulings 47 to 52)

| finding | what was done |
|---|---|
| C-cart-1 BLOCKER (basket, frame missing) | M-K01 and M-C10 modelled, printcheck and slicer run (see Runs); GRD-01 now measured in the printed frame's cup: 0 mm3, tabs 0.300 to the notches. |
| C-cart-2 BLOCKER (ring ribs hit the dome while riding) | Ruling 50: rib tops 0.70 under the dome at home (RNG-04 0.700); riding 0.40: nearest 0.339 (RNG-07); riding 0.55 (+0.15 fat), turned 0 / 10 / 20 deg: 0 mm3 (RNG-06). |
| C-cart-3 MAJOR (assembly text) | Assembly lines 4 to 6 as ruling 51. |
| C-cart-4 MAJOR (fin 0.25 from the skirt) | Fins under the land ring at r 68.25, 69.25, 70.20 (outer face 70.45: 0.40 to the bore); printcheck "fused" on the cap 14.3 mm2 (was 2,936). |
| C-cart-5 MAJOR (ear bearing 0.6 wide) | Ruling 49: chimney r 34.75, ears tip 36.10 on a nut bore r 34.95: radial overlap 1.15 / 0.95 (0.20 off centre) / 0.65 (and both parts 0.15 unfavourable), area 7.8 / 6.5 / 4.4 mm2 per ear (EAR-05 to 07); bearing 2.3 MPa at 10 N at the worst sizes (EAR-03). |
| C-cart-6 MAJOR (chimney 0.20 in the hub's well) | Chimney r 34.75 from z -12.7 up: 0.70 to the printed hub (CAP-H01), 1.05 to the pilot sleeve (CAP-F02). |
| C-cart-7 MAJOR (basket twist undoes the cap) | Ruling 48: no twist. Three spring arms with nubs in a 45 deg V groove; keys 1.5 in notches 2.1 (BSK-05); push on / pull off straight (BSK-01 to 04, 06 to 08). L-slots and skirt band removed. |
| C-cart-8 MINOR (wrong texts, rows that cannot fail) | `differs` texts rewritten (ears 6.8); RNG-02 measures the land itself (0.300); RNG-03 measured (0.000 apart, 4.8 mm3 overlap with the ring 0.05 lower: it bears); GRD-01 measured. |
| C-cart-9 MINOR (plain fin tops under the cone) | Accepted by ruling 52; unchanged. |
| C-cart-10 MINOR (crest off the grid) | Not changed: ruling 50 keeps the crest where r4 has it (AIR-01 1.816 = r4). Open point 5. |
| C-cart-11 MINOR (marks and notches cannot be seen) | Assembly line 4: "locked when it has dropped and does not turn back without being lifted first". |
| C-cart-12 MINOR (ear seat on a free ledge) | Ruling 49: each ear's seat lies on five fins at 1.5 pitch with one empty layer, on a foot strip 0.2 over the cap's top face (ruling 14); pulled with flat pliers. |
