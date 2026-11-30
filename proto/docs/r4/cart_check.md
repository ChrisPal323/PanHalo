# Round r4, package "cartridge": independent check of the model (30 November 2026)

Checked: the r4 model of the replacement filter cartridge and the two parts it changes, as committed in `bed9134`
(modules `lid_cartridge.py`, `lid_basket.py`, `lid_tools.py`, `params_r4_lid.py`; neighbours `lid_hub_nut.py`,
`lid_glass.py`). Parts: frame M-C10, top grid M-C11, lip G11, pleat pack BP-05, carbon BP-06 (honeycomb and two cloth
discs), cap M-C01 (new chimney lead-in), basket M-K01 (new hook band), tools M-X01, M-X02c, M-X08, M-X09.

Yardsticks: the founder's notes (HANDOFF.md section 1), brief 10.15 onward, `R4_cartridge.md` and `R4_cartridge_use.md`
(Revision B). I did not design or model this package. I did not trust the hand-over note or its check rows: every number
below is my own measurement on freshly built solids, unless it says "calc" (a hand calculation shown here).

How I checked (all scripts and outputs in `proto/docs/r4/check/cart/`; nothing in the model folder was edited):
- `roundtrip.log`: `python3 review/r4_tools.py roundtrip lid_cartridge lid_basket lid_tools` (12 parts) and the 13 tools
  in `vc_measure.py` (the tools are "variants" and the package's command skips them).
- `run_package_rows.py` -> `package_rows.txt`: the package's own 61 rows re-run without touching its output file.
- `vc_measure.py` -> `vc_measure.txt` (sections 1 to 6) and `vc_measure_2.py` -> `vc_measure_2.txt` (7 to 9): validity
  and closed cavities, the frame's profile read from planar sections, walls by ray casting, installed overlaps and
  distances to every lower-lid part, every fit cold (measured all round) with hot and worst computed, flow sections by
  thin shells on r4 and on r3 built from a git worktree of the r3 hand-off commit `15ff3c4` (same method on both),
  r3 -> r4 boolean differences of the cap and the basket, masses, height, strength from cross-sections cut out of the
  frame.
- `vc_walls.py` -> `vc_walls.txt`: where the frame reads under 1.0 mm, grouped by place.
- `vc_sweep.py` -> `vc_sweep_rot.txt`, `vc_sweep_lift_centred.txt`, `vc_sweep_basket.txt`, and `vc_lift_off.py` ->
  `vc_lift_off_*.txt`: the cartridge turned a full turn, lifted out centred and off centre, the basket pushed home over
  it, the flat lip on its way in.
- `vc_pilot.py` -> `vc_pilot.txt`: the drum's pilot sleeve M-F02 lowered off centre onto the new chimney lead-in.
- `vc_extra.py` -> `vc_extra.txt`: the strip at the bottom of the pack's web notches; the colours the shared style file
  gives the package's parts today.
- `vc_pictures.py`, `vc_extra.py` -> `png/vc_01` to `vc_28`, each opened and looked at.

## 1. The founder's notes and the rulings: met or not

| Note / ruling | Verdict | Evidence |
|---|---|---|
| "Cannot have glass fiber near food ... filters need to be reasonably safe" | **Met** (one UNCONFIRMED) | Material of every part of the package read from the model: pack "polypropylene filter media 0.45 (no glass fibre)" potted in DOWSIL 748; frame and grid PA12 unfilled; lip silicone; carbon closed by two 304 cloth discs and the bonded grid. The only glass in the lower lid is the dome. The honeycomb's mineral binder is UNCONFIRMED (definition 8.3): ask the maker that it is fibre-free (`vc_extra.txt` 2) |
| "make replacement filter cartridges and what that looks like" | **Met** | One unit (frame, potted pack, lip, carbon, grid), lifted out by two hooks, any angle, one way up (flange dia 145.0 cannot enter the skirt bore dia 141.7). Pictures `vc_05`, `vc_14` to `vc_16`; sweeps in section 3 |
| "the parts that get dirty are cleanable" | **Partly** (as ruled) | Basket: hand wash, hook band to pull it (`vc_21`); cap's underside and chimney bore open and wipeable with the cartridge out (`vc_07`). Fan wheel and drum inside: not reachable, the written exception of 10.34 item 2 (not this package's parts) |
| "make sure parts are structurally sound and actually required" | **Partly** | Spokes 6.8 MPa at 10 N, 1.8 MPa long term (pass). Finger tab 12.7 MPa in the definition's own x3 pull case and a sharp loaded root: finding 1 |
| "remove visible bolt heads" (10.18) | **Met** | The package has no fastener at all; none added |
| 10.15 height | **Met** | `python3 params.py`: nominal 127.60; 132.50 with the design glass (the 133.226 worst is the head package's open point) |
| 10.15 flow sections within 2 % of r3 | **Partly** | With the clean-face pitch beads, which the rows K12 leave out: r 38 (named section) -2.4 %, inside the cup -4.5 % (ruled -3.9 %): finding 4 |
| 10.15 walls, 2.0 mm cantilevers, R0.5 roots, stress limits | **Partly** | Walls 1.00 at the least (pass). Tab 2.5, hook 2.0 (pass). Tab's outer root sharp; tab 12.7 MPa > 12: finding 1 |
| 10.16 item 3 carbon after the particle filter, closed both faces | **Met** | Section `vc_11`: cloth, honeycomb, cloth, bonded grid in the cup, downstream of the pack |
| 10.16 item 4 one unit, bare hands, one way, no tool or sealant at a change | **Met** | Sweeps (section 3); no fastener; nothing to glue at a change |
| Definition 6.1, use file 3.6: no air round the media's cut edges | **Not met in the model** | An open, unpotted strip 0.5 x 9 x 10 mm at each of the three web notches: finding 3 |
| 10.29 items 1 to 11 (pack dia 134, lip, no cup seal, carbon 64 x 15.5, no key, no notch, bonded grid, no comb bars, grey frames) | **Met in geometry**; grey **not yet in the STEP** | Profile read from the solid matches the definition (section 3). The shared style file shows the frame black and the pack white: finding 6 |
| 10.32 item 7 lead-in on the chimney's top | **Met** | 0.577 radial over 1.0 axial, 30 deg to the axis, only metal removed (61.7 mm3). The pilot sleeve lowered 1.0, 1.3 and 1.5 mm off centre in 8 directions always lands on the 30 deg face, never on the flat top land (`vc_pilot.txt`) |
| 10.34 item 3 hook band on the basket | **Met** | Added 607.3 mm3 only at r 74.65 to 75.30, z -27.2 to -25.2; nothing removed; 3.0 under the cap's shoulder (`vc_measure_2.txt` 7) |
| 10.34 item 5 a, b: no tell-tale notch; honeycomb | **Met** | Basket = r3 + band (boolean difference); honeycomb dia 64.0 x 15.5 between two 0.5 cloth discs |
| Order package for the changed parts (10.21, 10.22) | **Not done** | `order.py` and `lid_drawings.py` rows of M-C10, M-C11, M-C01 (lead-in), M-K01 (band), tools: finding 2 |

## 2. Findings

Classes: BLOCKER (does not work, breaks, or breaks a ruling), MAJOR (must be fixed before ordering), MINOR.
One BLOCKER, by the letter of brief 10.15 (a loaded root drawn sharp); its fix is small.

**1. BLOCKER (by the letter of 10.15; small fix). The finger tab's outer root is sharp, and the tab takes 12.7 MPa in the definition's own pull case.**
Evidence (sections cut out of the solid, `vc_measure_2.txt` 9): tab section 14.0 x 2.5 (35.0 mm2, I 18.2 mm4,
centroid r 68.25). The fingernail pulls on the hook, at r 66.25, 2.0 mm inside the tab's centre line, so the pull also
bends the tab. Definition 8.1 counts only the tension (2.2 MPa). With the bending: 51 N on two tabs x 3 gives
**12.7 MPa** on the inner face just under the flange (10.6 at the hook's root), over the 12 MPa that 10.15 sets for a
shock and that the definition applies to this case (the pull is made cold, where a third of PA12's 48 MPa is 16); a
normal pull (x 1) gives 4.2 MPa. The outer root under the flange is drawn sharp (`vc_10`, hand-over deviation 1); it is in
compression under the pull, but in tension when the tab is pushed inward (a pinch or a slip: 8.2 MPa nominal x 3 there,
times the notch effect of a sharp corner, about 2 to 3, est.). Brief 10.15 asks R0.5 at every loaded corner.
Fix (keeps every clearance and the media): make each tab **20 long** (was 14) and draw it as a revolved arc, not a flat
extrusion, so that its outer face is r 69.4 all along (today the flat face's ends reach r 69.85); tab r 67.0 to 69.4
(2.4 thick), **outer root R0.5** (reaches r 69.9 at the flange: 1.10 to the ledge's edge cold, 0.60 hot, 0.15 worst,
as today's corners); hook section unchanged (2.0 x 1.5), 20 long. Calc: pull x 3 -> 9.4 MPa, pinch x 3 -> 6.7 MPa,
hook 26 N x 3 -> 4.4 MPa. Mass +0.3 g. Row K26 then reads 2.4 (the 2.0 mm rule of 10.15 holds). The holding comb M-X02c's two cut-outs grow to 22 mm. This answers the lead's
question in hand-over section 3 item 1 without accepting 0.6 mm to the ledge. (Thickening the tab inward is not
possible: its top would cut the last fold's tips, z -31.0 to -31.2.)


**2. MAJOR. The order package does not yet carry this package's changes.**
Evidence: `order.py` and `lid_drawings.py` are unchanged (hand-over section 8): the M-C01 spec still calls the plug
stops "the carbon plug's seat" and has no lead-in row; the M-K01 spec has no band row; M-C04 and M-X04 rows still
exist; M-C10, M-C11 (MJF PA12 natural grey, 4 each), M-X08, M-X09 are missing. A shop that machines from the drawing
would miss the band and the lead-in.
Fix: as listed in `HANDOVER_cart.md` section 7 ("order.py", "lid_drawings.py"), plus the chimney bore tolerance of
finding 5, before anything is ordered.


**3. MINOR. An open, unpotted strip through the pack at each web notch (a filter bypass, and a sliver in the model).**
Evidence: the pack's notches are cut 3.0 deep (to r 64.0), but the potting starts at r 64.5 and the web's inner face is
at r 64.5. The strip r 64.0 to 64.5, 9 wide, full depth (z -31.0 to -21.0), holds no media, no potting and no frame:
measured 96 % empty at each of the three webs, 91 to 98 % open at every depth on the dirty side and 62 % open at the
clean face (the spoke covers the rest) (`vc_extra.txt` 1). The cut ends of the pleat channels open into it, so dirty air
can pass from the dirty face to the clean plenum without crossing the media: about 0.03 L/s, 0.6 % of Medium
(calc: slot flow, 3 x 9 mm wide, 0.5 gap, 10 long, 24 Pa across the pack; est.). It shows as a thin dark L beside each
web on the dirty face (`vc_26`, `vc_05`). The use file (3.6) tells the founder to pot "2.5 mm in from the wall", which
leaves the notch bottom open in the same way.
Fix (either): (a) the potting reaches past the notch bottom at each web: in the model a pad of potting from r 63.5,
11 mm wide, round each notch (0.33 cm2 of open face, 0.25 %); in the use file 3.6, "fill each of the three notches to
its bottom and 0.5 past it, round the web, on both faces"; or (b) cut the notches 2.5 deep (to r 64.5, the potting's
edge; the disc guide's three notches 9 x 2.5). Add a row: empty volume of the notch strip = 0.


**4. MINOR (lead to rule). Two flow sections fall by more than 10.15 allows once the clean-face pitch beads are counted.**
Evidence (thin shells on the real solids, r4 and r3 by the same method, `vc_measure.txt` 6): the two clean-face beads
(x = +-13, 2.0 wide, 1.0 high) cross every radius of the clean plenum; rows K12a/b leave them out. With them:
plenum entry outside the cup (r 33.31) 14.74 cm2 (named r3 value 15.03: -1.9 %; the K12a limit 14.73 passes by 0.01);
inside the cup wall (r 32.2) 14.37 (-4.5 % against r3 15.03; ruled -3.9 % in 10.29 item 5; K12b limit 14.43 would fail);
under the flared mouth (r 38, a named section) 15.15 against 15.51 (-2.4 %, not ruled). None is the smallest of its
branch (basket slots 12.89 cm2); the cost is a few tenths of a pascal (est.).
Fix: either the lead accepts the three figures in writing (my recommendation: the beads hold the pleats, 10.29 item 9),
or the clean beads become 1.5 wide x 0.7 high (half the blockage). Either way K12a/b count the beads.


**5. MINOR. The cup can be pinched in the chimney when hot, because the chimney's bore has no tolerance on the drawing.**
Evidence: cup to bore 0.50 cold (measured all round), 0.26 hot (calc). The bore dia 67.5 is not toleranced in the
M-C01 spec (row A tolerances only the chimney's outside), so ISO 2768-m applies (+-0.3 on the diameter). With the print
large and 150 ppm/K the gap becomes **-0.15** hot (definition: 0.00, counted without the bore's tolerance). Hoop strain
of the 1.0 mm cup wall 0.45 %, about 2 to 4 MPa in hot PA12 (est.), at the long-term limit of 3 MPa; the cartridge
sticks until it cools.
Fix: M-C01 drawing, a new row: "chimney bore dia 67.50 +0.10 / 0" (turned in the same set-up as row A, no cost). The
hot worst gap is then 0.00 (touch, as the definition accepted).


**6. MINOR (integration). In the STEP the frame and grid come out black and the pack white.**
Evidence: `part_style.py` has no rows for M-C10, M-C11, G11 and the two BP-06 parts; its fall-back gives the frame
rgba 0.16 (black), the pack 0.95 (white), and the rows of the deleted M-C04, G7, G8 and the carbon plug are still there
(`vc_extra.txt` 2). The founder asked for true colours; 10.29 item 10 says natural grey.
Fix: the rows listed in `HANDOVER_cart.md` section 7 go into `part_style.py` before the assembly STEP is written.


**7. MINOR. Sharp free edges on the tabs and hooks, where the fingers go.**
Evidence: `vc_28` (frame alone): every free edge of the tab and its hook is drawn sharp. Brief 10.14 item 5 asks for
broken edges where a hand goes; MJF leaves about R0.3 anyway, so the STEP should show it.
Fix: R0.3 on the free edges of each tab and hook (not on the hook's top face edge that the nail pulls against, which
may stay R0.2).


**8. MINOR. Three numbers of the definition's fit tables are optimistic; harmless, but the table should say so.**
(a) Flange to the basket: 1.15 is to the bore; the basket's R0.3 inside corner at the ledge comes to **0.85** of the
flange's lower edge (radial, calc from the profile; my smallest 3-D distance in the bore band 1.016). Hot 0.33, worst
-0.14: the flange may ride up the round by up to 0.14 mm, inside the frame's 0.40 axial float. (b) Up stop: with the
ring printed 0.3 tall, 150 ppm/K and the roof's +-0.05, the gap is -0.05 hot: the basket is pushed 0.05 mm, nothing
else. (c) The lip's worst narrow case counts a cut width tolerance of 0.3; `fits.PROCESS["CUT"]` says +-0.5 for a knife,
and the skirt bore is +0.10/0: at those values the cold worst-case interference is about -0.14 to -0.19 (est., scaled
from calc A), so a sector may not touch for the first minutes of a cook. The definition's remedy (cut the next lip 0.5 larger)
stays; the use file's lamp check at fitting should say "light must not show anywhere round the lip".
Fix: correct table 2.2 and 8.2 of the definition; no model change.

## 3. What I verified as correct

**Validity and round trip.** All 20 lower-lid parts built from `lid_glass lid_hub_nut lid_cartridge lid_basket` are
valid; each solid has one shell (no closed cavity, no trapped powder in the MJF parts). STEP round trip: 12 parts of
`lid_cartridge` and `lid_basket` 0 FAILED, volumes equal (nozzle ring 6168.38 -> 6168.13, unchanged part); the 13 tools
(M-X01, M-X02c, M-X08, M-X09 among them) one valid solid each, read back valid, volumes equal. The package's 61 rows
re-run: 61 ok, identical to the committed `out/r4_checks_cart.txt`.

**The frame's shape against the definition** (vertices of planar sections through the axis at 0, 45 and 90 deg):
ring r 67.20 to 68.40, z -31.0 to -21.4; flange to r 72.50, z -31.0 to -29.5 with R0.3 on its top outer edge and R0.5
at its root; lower rib z -24.7 to -23.7 with R0.4 hinge; groove -23.7 to -22.8; upper rib to -21.8 (0.40 under the
ring's top); two potting ridges 0.6 high, 45 deg flanks; cup r 32.25 to 33.25, z -13.75 to 4.95, chamfer 0.60; floor
grid 1.0 thick (hub r 4, rings 10 to 11.2 and 21 to 22.2); spoke top 1.0 under the cap (-14.75 at r 35.25, -19.08 at
r 66.6), underside -20.25 to r 45 then on the fold tips at -21.0, R0.5 roots at the step, at the web and at the cup;
foot (29.5, -13.75) to (33.25, -18.75); tab r 67.0 to 69.5, z -35.3 to -31.0, hook r 65.5 to 67.0, z -35.3 to -33.3,
R0.5 under the tab. All as the definition's 2.1 and 10.2.

**Walls** (rays from 16,165 mesh points, `vc_walls.txt`): smallest real wall 1.00 (cup wall, floor grid, ribs), the
MJF minimum. Readings under 1.0 are only on the lower rib's R0.4 round (0.95: a ray from a round edge, not a wall) and
the cup's curved wall (0.99: mesh sag). Top grid 1.19. Basket at the band 0.97 (mesh sag on a 1.0 wall; CNC minimum
0.8). Cap: the chimney's top land is 0.92 wide after the lead-in (r 33.75 to 34.67), over the CNC minimum of 0.8.

**Installed** (every pair, `vc_measure.txt` 4): largest overlap of the six cartridge parts with each other and with
every lower-lid part 0.0000 mm3. Smallest distances: frame to cap 0.40 (the up stop), to the basket 0.05 (the flange on
its ledge), to the clamp nut 2.25, hub 2.20, nozzle ring 2.01, pads S4 2.83, cord S5 2.71; lip to the cap's bore 0.03
(drawn folded, its developed radius 71.60 gives the 0.75 squeeze), to the cord 0.93; top grid to the cap 0.66; pack to
the cap 0.47 (at its potted edge, below the cap's wall at r 67.6).

**Fits, cold measured all round / hot / worst** (calc for hot and worst, 20 to 104 C, PA12 110 ppm/K, worst 150 ppm/K
with the print at its tolerance): ribs to the skirt bore 1.85 / 1.35 / 0.91; ring wall 2.45 / 1.96 / 1.52; tab corner to
the ledge's edge 1.15 / 0.64 / 0.20; hook to the basket below 0.995 / 0.95 / 0.63; cup top to the plug stops
0.80 / 0.54 / 0.02; fingernail slot under the skirt 2.50; flange overlap on the ledge 1.50 (1.28 with the print small);
spokes to the cap's underside 0.99 vertical, 0.965 normal at the chimney's flare (larger than the 0.40 up stop, so
they never touch). The lip's tip as drawn: z -26.06, 0.74 above the end of the bore's straight part (z -26.80; the bore
reaches z -26.93 at r 70.9 through its R0.2 edge round).

**Flow** (r4 / r3 same method): carbon face 32.67 (r3 33.65, -2.9 %, ruled); floor grid open 27.26, top grid open 26.69
of 32.67; the slab through the plug stops 34.99; dirty side over the pack r 50 to 64: 14.39 to 20.86 against r3 14.48 to
20.93 (-0.3 to -0.6 %); at r 66 the tabs take 0.57 cm2, outside the pack's open face (r 64.5), where no air goes.

**Strength from real sections** (spoke cut every 0.5 mm from r 33.3 to 64.3, guided at the cup, fixed at the web, its
real I(r) from 32.1 mm4 at the cup to 7.3 at the web): 10 N on the cup 6.80 MPa at the web (definition 6.8; limit 16 at
20 C); 30 N thumb 20.4 (breaks at 48); cup and carbon 27 g x 3 at 110 C 0.55 (limit 12); x 1 long term 0.18 (limit 3);
and a case the definition did not count, the whole pressure of a due filter (191 Pa on the pack, 35 Pa on the carbon)
carried by the spokes alone, long term at 110 C: **1.78 MPa** (limit 3, conservative). Hook lip 2.0 x 14, 26 N x 3 at
mid reach: 6.3 MPa (limit 12). Tab pinch 10 N x 3: 8.2 MPa nominal (see finding 1 for its root).
The load cases of 10.17 (lid hanging from the head, 50 N push) and 10.19 (5 N m on the head) do not pass through the
cartridge: it lies on the basket's ledge; carrying the lid puts only its own 57.6 g x 3 = 1.7 N on the ledge
(0.003 MPa on the 1.5 mm bearing ring).

**r3 -> r4 by boolean difference** (r3 built in a worktree of `15ff3c4`): cap: 61.69 mm3 removed, only at z 7.25 to
8.25, r 34.67 to 35.25 (the lead-in; section `vc_13`: top land r 33.75 to 34.67, then 30 deg to the axis down to
(35.25, 7.25)); nothing added; 76.41 -> 76.25 g. Basket: nothing removed; 607.3 mm3 added only at r 74.65 to 75.30,
z -27.2 to -25.2; 66.54 -> 68.18 g.

**Masses:** frame 15.21 g (definition 13 to 18), grid 0.74, lip 1.43, pack 19.0 (est.), honeycomb 14.0 (est.), cloth
discs 7.19; one replacement cartridge 57.6 g.

**Moving** (`vc_sweep_*.txt`, `vc_lift_off_*.txt`): the cartridge turned a full turn in the cap and basket (frame and
grid every 3 deg, pack every 15 deg; carbon and cloth are round): 0.0000 mm3. Lifted straight out of the upturned lid,
centred, every part but the folding lip against every lower-lid part but the basket, 1 mm steps to 45 mm: 0.0000 mm3.
Off centre by 0.45 (inside the cup's 0.5 gap), frame and grid against the cap, toward +x, +y and 225 deg: 0.0000 mm3. The basket pushed home over
the cartridge from 30 mm, 1 mm steps: 0.0000 mm3 with the cartridge and with the cap; its bead meets the cord S5 only
in the last 2 mm (1.2 and 4.4 mm3, the designed squeeze), 0 at home. The lip, flat as fitted, first meets the skirt's
end face 4.0 mm before home (z -27.0, r 71.05 to 71.6, past the bore's R0.2 round), so the skirt pushes its outer edge
toward the dirty side: the fold direction the definition wants; going in, the tip trails.

**Assembly and use, walked in the model.** Order of the use file: cap on the nut (r3 step; the lead-in only adds metal
removal), then, lid upside down, the cartridge cup first (the sweep above, reversed), then the basket (sweep above).
No screw, insert or soldering-iron step belongs to this package. The cook's change: basket off by the band (`vc_20`),
a fingernail into the 2.08 to 2.3 mm slot over each hook (`vc_10`), both hooks straight up (sweep), wipe the cap's inside
(`vc_07`), new cartridge in, basket on. The founder's carbon swap: the top grid sits 0.03 above the floors of its three
notches with nothing over it in the frame, so it lifts straight out once the three dabs are cut.

**The drum's pilot sleeve and the lead-in** (`vc_pilot.txt`): sleeve lowered from 14 mm above home in 0.25 mm steps,
off centre 1.0, 1.3 and 1.5 mm toward 8 directions: the first contact with the cap is always on the 30 deg face
(z 7.6 to 8.0, r 34.8 to 35.05), never on the flat top land; with 1.5 mm off centre the sleeve's lower step (r 35.8)
then still lands 0.08 mm outside the land's edge, on the face. The smaller reading of "1.0 x 30" works: the lead need not
choose the larger one (hand-over section 3 item 4).

**Pictures, looked at** (`check/cart/png/`): from above with the glass (`vc_01`: nothing of the cartridge shows; with the
upper lid off, the grey top grid is seen down the hub's well, a clean grid, allowed by 10.18 item 1); from the side at
the rim (`vc_02`: the band reads as a thin turned line under the cap); from below (`vc_03`, `vc_04`: basket, slots,
nothing loose); upturned with the basket off (`vc_05`: cream pleats, two dirty-face beads, grey potting edge, two tabs:
what the cook sees); tab close-up (`vc_06`); cartridge out (`vc_07`: the cap's inside and chimney open, smooth, black,
wipeable); sections through a spoke, the lip, a tab, the cup and the spoke's foot (`vc_08` to `vc_12`: lip folded like
a wiper onto the bore, flange on the ledge, cloth/honeycomb/cloth/grid in the cup 0.5 inside the chimney, foot under the
floor); the web notch from both faces (`vc_26`, `vc_27`: finding 3); the tab's free end (`vc_28`: finding 7).
`vc_13`: the lead-in in section, a clean 30 deg bevel and a flat top land; `vc_14` to `vc_16`: the replacement
cartridge alone (dirty side: pleats, two beads, two tabs, the webs in the potted edge; clean side: cup with its grid,
three spokes, two clean beads; from the side: cup, spokes, lip, flange, a tab below): it reads as one tidy part;
`vc_17` to `vc_19`: the bare frame as printed (ring, ribs, webs, spokes stepping at r 45, floor grid, the spoke's foot
under the floor): no loose body, no sliver, no thin fin; `vc_20`, `vc_21`: the band is a thin turned ridge 3.0 under the
cap's shoulder, 0.7 below the bottom of the basket's (r3) key notches; `vc_22`: the cap's chimney with its fine bevel
and the three plug stops; `vc_23` to `vc_25`: the holding comb on the flange (tabs through its cut-outs), the frame
upside down on the potting stand (only the ring's top face carries it), the disc guide and the lip template.
No fastener, insert or pocket shows; no loose body; no text in this package; nothing shows a circuit board.

**Manufacture.** MJF (fits.PROCESS, R1 6.1): walls 1.00 and up; slots inside the frame 0.9 (groove) and up, over the
0.5 minimum; no closed cavity; largest frame 145 x 145 x 40 mm, inside the build volume; the cup's floor grid open, so
powder leaves. Machined (CNC_AL, R9): the lead-in is a lathe chamfer on the chimney's top; the band is turned in the
rim's set-up, its two edges broken 0.1 / 0.2 (`vc_09`); no undercut is added (the basket's existing ledge undercut is
r3). Tools: M-X01, M-X08, M-X09 home FDM, one solid each; M-X02c sits on the frame with 0 mm3 overlap and 1.0 to the
tabs; the frame stands upside down on M-X09 on its ring's top face only (`vc_23`, `vc_24`).

## 4. Verdict

**Done after the listed corrections.** The cartridge works as defined: it goes in and out by hand, fits every
neighbour with the defined clearances, holds its loads, keeps glass fibre away, and the cap and basket changes are
exactly the two ruled features. Before it is called done: findings 1, 3 and 7 in the model (tabs 20 long
with an arc face and R0.5 root; pack potting at the notches; edge breaks), finding 6 in `part_style.py` (colours),
findings 2 and 5 in the order package (order and drawing rows; chimney bore tolerance), finding 8 in the definition's
tables. For the lead to rule: finding 4 (accept -2.4 % at r 38 and -4.5 % inside the cup
with the beads, or slimmer beads); finding 1 replaces the hand-over's question about the tab root; the lead-in may stay
at 0.58 x 1.0 (verified).
