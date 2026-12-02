# Independent check of package "cart" (P-cart check, 2 December 2026)

Checked: `proto/cad/p1/fdm/pkg_cart.py`, `HANDOVER_cart.md`, `fdm/out/cart_report.txt`, `fdm/out/cart_parts.json`, the STL files
`M-C01_cartridge-cap.stl`, `M-C02_nozzle-ring.stl`, `M-C11_top-grid.stl`, the solids in `fdm/out/brep/`, the pictures.
My scripts and logs: `proto/cad/p1/fdm/out/check_cart/` (`supports.py`, `fits.py`, `pics.py`, `thin.py`, `near.py`, `*.log`,
pictures in `png/`). The designer's outputs before my run are kept in `check_cart/orig/`. No model file was changed. Ruling 47
(13:15) already sends the correction job to model the basket and the frame first; findings 1 and 7 are input for that job.

**Verdict: do not print the cart files yet.** The cap and ring print, but the cap cannot be turned into the nut with the ring on
its rests (finding 2), and two of the five parts do not exist.

## Findings

| id | sev. | part | what | evidence | proposed correction |
|---|---|---|---|---|---|
| C-cart-1 | BLOCKER | M-K01, M-C10, M-C11 | Two of the five parts of definition section 3 are not modelled and not absorbed. Without M-C10 the top grid M-C11 has nothing to lie in (its notches are in M-C10's cup); without M-K01 the cap's L-slots hold nothing and the basket's air path (ruling 11) is not measured. BUILD steps 30, 31 (basket), 48 cannot be done. | `cart_parts.json`: 3 parts; hand-over "Not checked" 1; `fits_static.log`: grid nearest cap 0.655, nearest any part 2.36 (it floats). | Ruling 47 (model both first). Keep M-C11 out of the print list until M-C10 exists. |
| C-cart-2 | BLOCKER | M-C02 on M-C01 | The cap rides 0.40 higher while its ears pass over the nut's upper floor (z -10.8 against the dip floor -11.2). The ring lies on six RIGID rests, so it rises 0.40 too, but its rib tops are only 0.30 under the dome. Nominal overlap 3.3 mm3 at the riding height, 11.2 mm3 with 0.15 more (one part fat). The founder cannot push the ears onto the upper floor: the 20 deg turn is blocked (or forced through the ribs). Same with the lid upside down (BUILD 31): the ring lies on the dome and stops the cap at +0.30, 0.10 short. r4 had soft pads S4 (1.0 squeeze) that gave way; the printed rests do not. | `fits_ring.log`: ring lifted 0.0 / 0.1 / 0.2 / 0.3 / 0.4 / 0.55: nearest 0.300 / 0.210 / 0.119 / 0.029 / overlap 3.345 mm3 / overlap 11.180 mm3; nearest place r 72.5, z -13.41 (rib's inner top end). The package's BAY rows move the ears alone, RNG-04 is the locked state only. | Cut the 12 rib tops to 0.85 under the dome's inside (0.40 lift + 0.30 free + 0.15 print), not 0.30. The nozzle crest (AIR-01) does not change: the rests set the ring's height. Add a row: cap AND ring along the bayonet path against the dome, nominal and +0.15. |
| C-cart-3 | MAJOR | M-C02, M-C01, assembly | Assembly text cannot be followed: "lay the ring on the cap's rests" then "cap into the nut as BUILD 31" (BUILD 31: lid upside down, so the cap goes in chimney down and the loose ring falls off it). Line 4 ("ears up into the openings ... drops into the dips") describes the lid right way up and contradicts BUILD 31. | `HANDOVER_cart.md` Assembly 3, 4; `BUILD.md` step 31; ring has no bead (differs). | Write: "Lid upside down on a cloth. Lay the ring on the dome's inside round the nut, flat face up (it centres in the dome). Cap in, chimney first, through the ring; ears into the three openings; push; turn 20 deg clockwise as you look into the lid. Turn the lid over: the cap drops into the dips." Needs C-cart-2 first. |
| C-cart-4 | MAJOR | M-C01 support | The outermost inner fin (r 70.35, outer face r 70.60) stands 0.25 from the skirt's bore (r 70.85) all round, print z 0.3 to 5.3; fins 69.6 and 70.35 are 0.25 apart. Rule 2.4 asks 0.30. A single 0.5 line 0.25 from a perimeter usually prints touching it: the 12 pieces can be welded to the skirt's bore over 443 mm x 5 mm. | `supports.log`: support within 0.30 of the part on 26 layers (613 mm2), within 0.25 on 96 mm2, all at r 70.59; printcheck `fused 2,936 mm2`. | Fins under the land ring at r 68.25, 69.25, 70.20 (outer face 70.45: 0.40 to the bore; 0.5 between fins). |
| C-cart-5 | MAJOR | M-C01 ears | Each ear bears on the nut's dip floor on 3.41 mm2 only (ledge r 35.50 to 36.10, 6.8 wide, less the root radii), not the 6.8 x 0.70 the hubnut asked. With the cap 0.20 off centre (its locating play) 2.27 mm2; with the ear tip 0.15 small and the nut's bore 0.15 large as well 0.57 mm2. The bearing strip is the outer part of a 0.8 unsupported ledge (the part that droops). At a 20 N pull on two ears: 2.9 MPa nominal, 17.5 MPa at the worst sizes (est.), on a drooped edge: the ear may slip off the floor's edge. | `fits_bay.log` (ear moved inward 0 / 0.20 / 0.35 / 0.50: 3.41 / 2.27 / 1.42 / 0.57 mm2 per ear); printcheck ledge at z 15.8, r 36, 49/171/291 deg. | Ear tip r 36.20 as the hubnut wrote (tip gap 0.30, free; reach 0.90 is over the 0.85 ledge limit, so give the ear's underside a 0.2 x 45 deg chamfer at the chimney instead of reaching further). State the bearing per ear in a row (nominal and 0.35 inward). |
| C-cart-6 | MAJOR | M-C01 chimney / M-H01 | Above z -8.0 the chimney (r4 r 35.25) turns inside the printed hub's well wall r 35.45 at 0.20 (nearest at z -6.7), while 4 mm lower it is centred in the nut's ring bore at 0.20 too. The cap is turned at every filter change: class free (0.30). Two bores at 0.20 (the hub's from z -7.1 upward), both printed +-0.15, the nut on the hub with thread play: the chimney can bind or not enter. Not in the hand-over's tables. | `near.log`: hub 0.200 at cap r 35.25 z -6.70 to r 35.45; nut 0.000 (ear on floor) and 0.447 above -8.0; `fits_static.log` cap/hub 0.200. | Chimney r 35.15 from z -8.0 up to the hub's top (0.30 to the well; widens the pilot-bore gap, which the cart as master may do), r4 above. Write it under "Interfaces I changed". |
| C-cart-7 | MAJOR | M-K01 plan (cap's L-slots) | The basket locks by turning 4 deg the SAME way as the cap (counter-clockwise from above). Taking the basket off turns it clockwise: the cap's unlocking direction. A push of more than 0.7 on the basket (lug top to slot roof) lifts the cap out of its 0.4 dips, and the twist can then carry the cap round and drop cap and ring with the basket (est.; no basket to test). Also the leg and the dip are 4 deg apart, so the upper floor between them is only 0.43 (r 72.0) to 0.52 (r 73.35) wide. | `pkg_cart.py` `lug_slots`: leg at a - 4, dip at a; `fits_lug.log`: lug proxy 4.0 wide, 67 steps 0 overlap, seated play +-0.3 tangential. | Lock the basket clockwise (leg at a + 4 or more), so that the twist to take it off drives the cap's ears against their slot end. 8 to 10 deg of turn would give a real pass floor. Lead to rule before the basket is drawn. |
| C-cart-8 | MINOR | rows, json, hand-over | Wrong or untestable numbers: `cart_parts.json` M-C01 `differs` says "Ears 7.0 wide" (model 6.8); hand-over Fits "flanks, tip and top 0.300" (by design flanks 0.40, tip 0.40); RNG-02 measures the land's relief (z -20.4 to -18.0, 0.55), not the land (r 68.80, z -17.9 to -17.1: 0.300 by my code); RNG-03 and GRD-01 are hard-coded passes and cannot fail (ruling 30 / C-drum-12). | `pkg_cart.py` lines 247, 323, 327, 367; `fits_static.log` land 0.300. | Correct the texts; RNG-03 as a measured distance rests/ring; GRD-01 measured when M-C10 exists. |
| C-cart-9 | MINOR | M-C01 support | Plain (untoothed) fin tops under the 8 to 15 deg cone (ruling 20 asks toothed tops; the designer's reason: toothed tops left 3 empty layers). Under the sloped face 165 mm2 in four layers lie over two empty layers (ruling 21 asks none). | `supports.log` gap2 at z 9.9, 11.1, 12.3, 13.3 (r 60.6, 51.8, 43.1, 35.5); contact0 0, overlap 0. | Lead to rule; acceptable in my view (the face touches each fin on its low edge only). |
| C-cart-10 | MINOR | M-C02 | The nozzle crest (the air path's narrowest point) is at print z 2.89, not on the 0.2 grid, and its top layer (z 2.6 to 2.8) is a sliver 0.30 wide (thin 142 mm2 in 12 pieces at r 75.46). The printed crest ends 0.1 to 0.3 lower: the nozzle gap about 5 to 14 % wider than AIR-01's 1.816 (est.). AIR-01 is measured on the CAD, not on the layers. Also the ring has 0.30 radial play on the land (no bead) and the cap 0.20 in the nut: the nozzle gap varies round the ring by about +-0.13 to +-0.22 (+-7 to 12 %, est.: 0.446 x offset), mean area unchanged. | `thin.log`; printcheck thin 144.9 mm2; ring z -19.43 to -13.41. | Put the crest on the grid (ring underside to crest 3.0 instead of 2.89, rests unchanged) and state the printed crest gap; accept the eccentric gap in "what differs". |
| C-cart-11 | MINOR | M-C01 / assembly | BUILD 31's check "the three marks meet the three notches" cannot be done: the printed nut has no sight notches (HANDOVER_hubnut: "gone"), and the cap's marks and LOCK text are 0.5 wide, 0.3 deep on an 8 deg top surface (a 0.2 layer step every 1.4 mm): they will barely show. | `lid_cartridge.py` (cap_engrave 0.5, depth 0.3); HANDOVER_hubnut M-H02 row. | Assembly text: "locked when it has dropped; it must not turn back without being pushed up first". |
| C-cart-12 | MINOR | M-C01 ears | The ears' seat faces print as an unsupported ledge 0.80 wide (printcheck ledge bracket 0.60, within limits). A seat face should be a top face, upright or on a support (definition 2.4). | printcheck rows z 15.8 r 36. | See C-cart-5 (chamfer under the root); text: "scrape any loose strand off the ears' undersides". |

## What I verified and found right

1. **Reproduction.** Clean start (cart STL, BREP, PNG, report and json deleted), `timeout 1500 python3 fdm/pkg_cart.py`: 3 parts,
   0 FAILED, 20 check rows 0 FAILED; all six STL and BREP files byte-identical (md5) to the designer's; same print times (5 / 37 /
   602 min), on-gap, fused, ledge, bridge-line numbers (`run1.log`). The parts list: M-C01, M-C02, M-C11 present; M-K01 and M-C10
   missing and not absorbed (C-cart-1).
2. **printcheck --json** (`printcheck.json`): grid 610 mm2 on the bed, no ledge, bridge or slope; ring 2,766 mm2 on the bed, no
   ledge or bridge, thin 144.9 (C-cart-10); cap 16 bodies, worst ledge 0.60 bracket (land ring underside z 5.6 at r 69 to 70, and
   the ears), 227 bridge rows all 1.05 mm or less (z 4.8 shoulder, 5.6 land ring, the cone over the fins), none on a seat face.
3. **Supports, layer by layer** (`supports.log`, my code): 15 pieces, all on the bed (z 0); 12 inner pieces of 4.39 cm3, first
   layer 991 mm2 each (about 1,000 mm2 of face over each, ruling 20 met), 13.0 mm tall (fins 0.5: no ties needed); 3 outer pieces of
   0.75 cm3, 4.6 tall. Part lying directly on support: 0 mm2. Support inside the part: 0. Support standing on the part or starting
   in the air: 0. Two pieces closer than 0.25: never. Each piece has one tab; the inner tabs lie under the chimney's bore and the
   outer ones outside the shoulder: reachable after the cap is lifted. Pictures `png/M-C01_*` looked at from above, below and in a
   cut: the web is under the body only; no support in the ears, slots or chimney.
4. **Overlaps** (`fits_static.log`): cap, ring, grid against each other and against the printed nut, hub, dome, pilot sleeve and
   lower drum: 0.0000 mm3 in every pair. Nearest: cap/ring 0 (ring on the rests: rest tops z -19.430 = ring underside), cap/nut 0
   (ears on the dip floor), cap/hub 0.200, cap/dome 4.774, cap/sleeve 0.550, cap/drum 2.641. No bought part touches the package
   (no screws, inserts or plungers in it).
5. **Master faces:** chimney outside r 33.8 to 36.5, z -8.0 to 9.0 printed against the r4 builder: difference 0.66 mm3 (the 0.05
   taper at z -8.0): r4 kept as the hand-over says. Ring bore to the land r 68.80: 0.300 (free).
6. **Bayonet, my stepping** (`fits_bay.log`): leg 31 x 0.1, turn 41 x 0.5 deg, drop 9 x 0.05: 0 mm3 in 81 steps. Ears grown
   0.15 (flanks, tip, top, underside; riding 0.15 higher): 0 mm3 in 61 steps. Cap 0.20 off centre towards each ear: 0 mm3.
7. **Basket lug proxy in the cap's L-slots** (hand-over plan, my solid, `fits_lug.log`): up the leg, 4 deg turn in 0.25 deg steps,
   drop: 0 mm3 in 67 steps; seated play 0.3 each way. Wall behind the slot 1.15 (r 70.85 to 72.0).
8. **PLA by hand:** ear 6.8 x 1.2, 10 N (20 N pull on two ears), lever 0.5: 3.1 MPa in the layers (limit 20); shear 1.2 MPa (8);
   bearing 2.9 MPa nominal, 17.5 MPa worst (C-cart-5); chimney wall 1.5 at r 34.5 under 20 N: 0.06 MPa. Lug plan 4.0 x 1.2, reach
   1.35, 10 N at 0.95 from the bore: about 10 MPa (est., not drawn). No screws, inserts or bosses in the package.

## Not checked

- The slicer was run only inside the package run (not my own G-code reading); the slicer's 4,744 mm support wish on the cap was
  not located.
- Real sag of the dome's supported underside and of the ears' ledge (all numbers on nominal solids); the dome's stair is in the
  dome's BREP as drawn.
- The drum's twist-lock path and the upper lid going on over the chimney (lead's whole-lid run); air-path areas other than the
  nozzle.
- Basket and frame (not modelled); the grid in its cup; the plug stops against the grid.
- Removal of the support pieces by hand (no print); print times are the slicer's.
