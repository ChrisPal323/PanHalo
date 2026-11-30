# Cartridge package, round r4: geometry audit of the solids

**30 November 2026. Job: G-cart geometry audit.** Scope: every part that the work package "cartridge" (replacement filter
cartridge, chimney lead-in, basket hook band, cartridge tools; modules `lid_cartridge`, `lid_basket`, `lid_tools`) changed or
added in r4, as committed at `bed9134`. I looked at the solids only; another engineer checks the design itself. **This audit
changed no model file.**

How it was done: the measuring tools of the r3 audits (`proto/cad/p1/review/geom_tools.py`: `analyse_solid`, `holes`,
`section_png`; the reach test of `review/audit_geometry.run_access`), the limits of `fits.PROCESS`, the catalogue
`bought/fasteners.py`, and the pictures of `review/r4_tools.py`. The script is the joint audit's (`check/joint_geo/joint_geo.py`)
adapted to this package. Every number was measured on the solids the modules build, and on the same solids written to STEP and
read back. The r3 parts were built from the r3 hand-off (`git archive 15ff3c4`). Scripts, numbers and pictures:
`proto/docs/r4/check/cart_geo/`. Re-run:

    cd proto/cad/p1
    python3 ../../docs/r4/check/cart_geo/cart_geo.py build                            # r4 package + neighbours (hub, nut, glass)
    python3 ../../docs/r4/check/cart_geo/cart_geo.py build --pkg <r3 copy> --tag r3   # r3 hand-off, same modules
    python3 ../../docs/r4/check/cart_geo/cart_geo.py changed parts holes fasteners text engrave roundtrip access sections pictures

(parts are kept as BREP in `$CART_GEO_CACHE`; the STEP files of the round trip go there too and are not in git.)
Places are (r mm from the lid's axis, angle deg, z mm; z 0 = glass top at r 46), in the lid, cap frame turned by the nut's
5 deg: spokes and webs at 5, 125, 245 deg; finger tabs at 95, 275; cup notches at 65, 185, 305.

## Plain summary (for the founder)

- **Every changed or new part is one valid solid** (the two carbon cloth discs are the stated two loose pieces). Nothing
  floats, nothing is a second body, nothing is invalid. All 25 parts of the three modules read back from STEP valid, with the
  same faces and the same volume (largest change 0.004 %, on the unchanged nozzle ring).
- The cap and the basket changed only where the hand-over says (the chimney's lead-in, the hook band), and both new
  features are clean: no thin wall, no sliver, no knife edge, every face reachable by a cutter.
- **One blocker by the rule of this audit, carried over from r3 and not caused by r4:** the cartridge cap's outer skirt and
  shoulder hang on the cap's body through a ring only **0.56 mm** thick (and a 0.60 roof next to it); the rule for machined
  aluminium is 0.8 (CG-1). The skirt holds the basket. The stress is tiny (est.); the risk is in turning such a thin ring.
- **The engraved LOCK on the cap reads the right way** from the near side, upright, L-O-C-K, with its arrow after the K pointing
  the same way. It is unchanged since r3.
- **No screw, washer or insert is drawn in this package**, so there is nothing to compare with the catalogue.
- Six minor points, no major: thin crescent slivers (0 to 0.12 mm) where the frame's round spoke ends meet its flat webs (CG-2, and the
  same shape in the pack's potting, CG-3); the finger tab's outer root left sharp (CG-4, already for the lead); pointed lands
  in the engraved K (CG-5); hairline cracks in the holding comb tool (CG-6); the home-print tools have no process rule (CG-7).

## 1. Which parts changed: the hand-over's list against the solids and `git diff`

`git diff 15ff3c4 bed9134`: `lid_cartridge.py` +296/-114 lines (r4 build of the cartridge), `lid_basket.py` +15/-2 (the band),
`lid_tools.py` +91/-62 (the four cartridge tools and, from the joint package, the hub spanner), `params_r4_lid.py` and
`r4_checks_cart.py` new; none of them changed after `bed9134`. Every part of the three modules was built at r3 and at r4 and
compared solid against solid (volume of the symmetric difference and where it lies, faces, title): `out/changed.json`.

| Part | Hand-over (HANDOVER_cart 1) | Found (r3 -> r4) | Agrees |
|---|---|---|---|
| M-C01 cap | lead-in 1.0 x 30 deg only | 61.69 mm3 lost, **only** at z 7.25-8.25, r 34.67-35.25; faces 222 -> 222 | yes |
| M-K01 basket | hook band only | 607.33 mm3 gained, **only** at z -27.2 to -25.2, r 74.65-75.30; faces 506 -> 512 | yes |
| BP-05 pleat pack | dia 134, 45 pleats, potted, beads | changed throughout (63,614 mm3; faces 278 -> 859) | yes |
| M-C10, M-C11, G11, BP-06 honeycomb, BP-06 cloth discs | new | new | yes |
| M-C04, G7, G8, BP-06 carbon plug | deleted | deleted | yes |
| M-X01 disc guide, M-X02c holding comb | changed | changed (22,341 and 18,476 mm3; new shapes) | yes |
| M-X08, M-X09 new; M-X04a/b deleted | as listed | as listed | yes |
| M-C02, S4, S5, BP-28 mesh, M-X02a/b, M-X03A-E, M-X06b | unchanged | **0.000 mm3**, same faces, same titles | yes |
| M-X06a hub spanner | (joint package) | 511 mm3, the stepped notches | joint audit |

**No part of the package changed without being listed.** The cartridge hangs on the nut (5 deg turn, no shift with the 3.0
glass), and the joint package's changes to the nut moved none of it (cap, ring, pads, cord: 0.000 mm3).

## 2. One row per part

Rules (`fits.PROCESS`): MJF wall 1.0, smallest slot 0.5; CNC_AL wall 0.8, slot 1.0, inside corners R0.5 where a cutter makes
them. FDM (the three home-printed tools) is **not a key of `fits.PROCESS`** (CG-7); I used 0.8 wall (two lines of a 0.4 nozzle)
and 0.5 slot (est.). CUT and BOUGHT parts have no process rule; their numbers are given for the look of the STEP. Wall and gap:
rays along the inward / outward normal from a 5 x 5 grid on every face (3 x 3 on the pack), the r3 method. Knife: convex edge
sharper than 30 deg. Sliver: edge shorter or face narrower than 0.05. Sharp inside: concave edge without radius (vertical = a
cutter cannot make it; counted against the rule for machined parts only).

| Part | Process | Valid | Bodies (shells) | Smallest wall (rule) | Smallest gap (rule) | Knife | Slivers e / f | Sharp inside (vertical) | STEP round trip |
|---|---|---|---|---|---|---|---|---|---|
| **M-C01** cap | CNC_AL | yes | 1 (1) | **0.56** neck under the shoulder (70.85-71.2, all round, -21.4) and **0.60** roof (68.55-69.2, -20.4 to -21.0), both r3 (0.8) CG-1; **changed region: no wall under 1.1** (chimney 1.50, top land 0.92 wide) | 0.50 engraved grooves (cutter); the rays' 0.036 is an artefact, see 3 | 0 | 0 / 0 | 137 (0) | equal |
| **M-K01** basket | CNC_AL | yes | 1 (1) | 0.855 cone slots (43.5, all, -40.1), as r3 (0.8); **band region: no wall under 1.1** | 1.30 key notches (1.0) | 0 | 0 / 0 | 24 (6 = r3 key notches, G-18) | equal |
| **M-C10** frame | MJF | yes | 1 (1) | **1.00** cup wall, at the rule (1.0) | 0.94 lip groove at the hinge round (0.5) | 0 | 0 / **12** CG-2 | 199 (72; printed) + tab root CG-4 | equal |
| **M-C11** top grid | MJF | yes | 1 (1) | 1.20 (1.0) | 6.4 | 0 | 0 / 0 | 30 (30; printed) | equal |
| G11 lip | CUT | yes | 1 (1) | 0.674 at the drawn fold (sheet 0.8) | - | 0 | 0 / 0 | 1 | equal |
| BP-05 pleat pack (media + potting + beads) | BOUGHT (made by hand) | yes | 1 (1) | **0.006** potting skin over each web face CG-3 | **0.003** media meeting the potting face, CG-3 | **13** CG-3 | 1 / **6** CG-3 | 1985 (folds) | equal |
| BP-06 honeycomb | BOUGHT | yes | 1 (1) | 15.44 | - | 0 | 0 / 0 | 0 | equal |
| BP-06 cloth discs (2 loose) | CUT | 2 x yes | **2** (1 each), as stated | 0.47 (0.5 cloth less the drawn gap) | 15.5 | 0 | 0 / 0 | 0 | equal |
| M-X01 disc guide | FDM (home) | yes | 1 (1) | 2.40 (0.8 est.) | 0.60 sight grooves (0.5 est.) | 0 | 0 / 0 | 10 (6; printed) | equal |
| **M-X02c** holding comb | MJF | yes | 1 (1) | 1.80 (1.0) | **0.018** CG-6 (0.5) | 0 | 0 / 0 | 338 (20; printed) | equal |
| M-X08 lip template | FDM (home) | yes | 1 (1) | 3.25 | - | 0 | 0 / 0 | 0 | equal |
| M-X09 potting stand | FDM (home) | yes | 1 (1) | 1.00 tube (0.8 est.) | - | 0 | 0 / 0 | 2 | equal |

Round trip "equal": valid after read-back, same solids and faces, volume within 0.0001 %, bounding box within 0.00001 (section 5).
Numbers: `check/cart_geo/out/parts.json`, `parts_run.txt`.

## 3. Holes, text, loose bodies, cut-off features

- **Holes** (`out/holes.json`: concave cylinders up to dia 16 and what sits in each). M-C01: 19 groups of dia 0.5 (the
  engraving cutter's round ends and bends of the letters, lock lines and arrow, 0.3 deep), dia 0.8 (the keys' corner rounds), dia
  1.0 (the ears' roots), dia 2.0 (the plug stops' roots): all corner rounds of milled features, none a drilled hole. M-C10: dia 1.0
  x 14 (the hook's R0.5 root under each tab) and dia 1.0 x 10 (the webs' R0.5 roots to the bore, filled by the pack's potting).
  M-C11, M-X01, M-X02c, M-X08, M-X09: none. M-K01 not re-run: its r3-to-r4 difference is material gained in the band only
  (section 1), so no hole was added or removed. **Holes that go nowhere: 0.**
- **Text** (`out/text.json`, `out/engrave.json`, `png/cg_01_cap_lock_from_cook.png`): the cap's engraved LOCK lies on the slot
  floor at r 63.4 to 66.9. Four letter floors along increasing angle (counter-clockwise seen from above) at 188.3, 192.4, 195.6,
  199.0 deg; the floor with two wires (the O) is second; the L's area centre lies 0.57 back along the reading direction and 0.57
  below its box centre (letter tops towards the axis): **upright, not turned, not mirrored, L-O-C-K for a reader on the near
  side.** The arrow is one floor at 208.4 deg, after the K; its area centre lies 1.16 ahead of its box centre, so the head is at
  the far end: it points the way the text reads (the locking turn of `params.cart_lock_text`). Depth 0.300 (arrow 0.314);
  grooves 0.50 wide everywhere (the cutter), letter spacing 1.2 (r3 audit G-16 asked for 0.5 or more). The three lock lines at
  65, 185, 305 deg are 0.5 x 5.0 x 0.3. Unchanged from r3 (the cap's r3-to-r4 difference lies only at z 7.25 to 8.25, section 1).
  *Why the ray numbers of the table look worse than this:* the engraving's walls are vertical, its floor and the slot floor slope
  7.8 deg. A ray from 8 % under a wall's top edge leaves through the slope after 0.23 (false "wall"), and one from 8 % above its
  bottom edge grazes the groove's floor after 0.04 (false "gap"). Measured again with rays only from 0.10 to 0.20 under the slot
  floor (`run_engrave`): grooves 0.50, and the only lands under 0.5 are the pointed lands inside the K (CG-5).
- **Loose bodies:** none. Every made part is one solid with one shell. The cloth discs are the stated two loose pieces. The pack's
  dirty-face pitch beads (r 28 to 32 in the 5 deg section) are joined to the pack along their length.
- **Cut-off or mid-air features:** the frame's round spoke ends against its straight web faces (CG-2) and the same in the potting
  (CG-3). Nothing else found. The hook band and the lead-in are whole revolved features (sections `cg_s5`, `cg_s4`).

## 4. Bought fasteners

The package draws **no screw, washer, nut or insert** (`out/fasteners.json`): no part of `lid_cartridge`, `lid_basket` or
`lid_tools` names a McMaster number of the catalogue or carries a fastener solid; the cap and the basket have no threads. Its
bought parts are the pleat pack, the honeycomb, the cloth discs, the lip, the pads, the cord and the mesh sleeve, all as drawn.
The catalogue test (solid, axis, depth, engagement) therefore has nothing to test here.

## 5. STEP round trip

All 25 parts of the three modules written to STEP and read back (`review/r4_tools.roundtrip` method; `out/roundtrip.json`,
`roundtrip_run.txt`): **0 FAILED**; every solid valid; the same number of solids and faces; bounding boxes equal (0.00000);
volumes equal within 0.00006 % on every changed or new part (M-C10 15,058.793 -> 15,058.785 mm3; BP-05 859 faces, equal). The
largest volume change is the unchanged nozzle ring M-C02 (-0.004 %). STEP sizes and the release export with names and colours
were not checked (integration step).

**Reach** (`out/access.json`, machined parts, the r3 method): M-C01: **0 points** no cutter reaches (the lead-in included).
M-K01: 27 points, all on r3 geometry: 9 at r 73.7, z -33.3 to -35.4 by the key notches (101, 185, 269 deg; r3 finding G-19) and
18 on the detent bead's cone flanks at the ends of its three arcs (r 73.4, z -24.2; 93/97, 213/217, 333/337 deg), unchanged since
r3. **None on the hook band.**

## 6. Findings

| No. | Class | Part | What (measured) | Place (r, angle, z) | Picture |
|---|---|---|---|---|---|
| CG-1 | **BLOCKER** (rule: wall under the process minimum on a loaded feature; r3 geometry, unchanged in r4) | M-C01 cap | **The skirt and shoulder hang on a neck 0.56 thick.** Above z -21.4 the cap's body ends at r 71.2 (outer face, root R0.5 to the shoulder); below it the skirt starts at r 70.85 (bore, corner R0.2): they overlap by 0.35 in radius, and with the two rounds the thinnest section is 0.56 (calc from the profile: 1.262 between the round centres less 0.2 and 0.5; rays 0.566), all round. Inside it, the roof over the frame's ring is 0.60 thick from r 68.55 to 69.2 (rays 0.627). CNC_AL rule 0.8. The skirt carries the basket (cord squeeze, bead, keys), the cook's push and pull through the new hook band and the lip's squeeze: under 1 MPa (est.), so the risk is the turning (a 2.15 skirt on a 0.56 ring cut from both sides), not strength. Listed in the r3 self-check (`review/after_out/lid_selfcheck.json`, 0.566) but not raised by the r3 audit. | (70.85-71.2, all round, -21.4); (68.55-69.2, all round, -20.4 to -21.0) | `cg_s6_cap_neck_100deg.png` |
| CG-2 | MINOR | M-C10 frame | **Crescent slivers, 12 faces**, 0 to 0.124 wide (0.04 on average), 4 mm long: the spokes are revolved, so their ends are arcs (r 64.5 below, r 66.6 at the top step), while the webs are cut by straight planes (web's inner face x = 64.5, the top step x = 66.6 in the web's frame). Where they meet, a downward-facing crescent at z -22.0 and an upward-facing one at z -21.0 remain on both flanks of every web. Not loaded; MJF prints over them; they show as stray lines in the STEP (the founder's "slivers" class). | (64.53, 2.3/7.7, -22.0) and (66.63, 2.4/7.6, -21.0); the same at 122/128 and 242/248 deg | `cg_05_frame_crescent_under.png`, `cg_04_frame_crescent_top.png` |
| CG-3 | MINOR | BP-05 pack | Same cause in the potting, which is the ring r 64.5 to the bore less the frame: a **skin 0.006 to 0.124 thick** over each web's flat inner face, and the mirrored crescents (6 sliver faces, z -22.0). Also **wedges 0.003** where the media sheets enter the potting's face r 64.5 at a slant (48 to 138 deg and opposite), **13 knife edges** (8.5 to 11.9 deg) where the fold flanks meet the cut at r 67 under the potting (fold tips stand 0.26 below the potting's face, z -31.23) and at the notches, one edge 0.021. A hand-made, soft part drawn as one solid: its look in the STEP only. | (64.5, 3-7 deg and 120/240 +-3, -22 to -31); (67.0, 69-121 and 253-303, -31.1) | `cg_s8_pack_notch_across_r64p3.png`, `cg_06_pack_fold_tips.png` |
| CG-4 | MINOR (known) | M-C10 frame | **Finger tab's outer root is a sharp 270 deg corner**, 14 mm long, where the tab's outer face meets the flange's underside. Brief 10.15 asks R0.5 on every loaded root; the hand-over (3 item 1) gives it to the lead (R0.5 would bring the tab to 0.60 of the basket's ledge). | (69.5, 95 and 275, -31.0) | `cg_s2_tab_95deg.png` |
| CG-5 | MINOR | M-C01 cap | **Pointed lands in the engraved K:** between its arms and stem the metal left by a 0.5 cutter tapers to a point, 0.02 to 0.13 wide over the last 0.25, 0.3 tall (mid-depth rays). Anodised aluminium; a burr or a broken tip is cosmetic. Unchanged since r3. | (64.8-64.93, 198.5, -16.8) | `cg_01_cap_lock_from_cook.png` |
| CG-6 | MINOR | M-X02c holding comb (tool) | **Cracks 0.018 to 0.12** where the fold notches (cut only inside r 64.5) meet the end of each bar's stencil slot (also ended at r 64.5): a thin spike stands in the junction. MJF fuses a crack under 0.5; the spike may break off. The tool is not in the lid. | (64.4-64.5, 63/64, 116/117, 240/241, 299/300, -31.2 to -32.0) | `cg_08_comb_slot_end_crack.png` |
| CG-7 | MINOR | M-X01, M-X08, M-X09 | Their process **"FDM" is not a key of `fits.PROCESS`**, so no rule exists to check them by (checks fall back to nothing). Measured against 0.8 wall / 0.5 slot (est.): they pass (2.40, 3.25, 1.00; slot 0.60). | - | - |

## 7. Pictures (`proto/docs/r4/check/cart_geo/png/`, each opened and looked at)

| Picture | What I saw |
|---|---|
| `cg_01_cap_lock_from_cook` | "LOCK" then the arrow's shaft, left to right, upright, from the near side; the K's arms meet at a point (CG-5); grooves even |
| `cg_04_frame_crescent_top` | The web's top at 5 deg: the web flank's plan root and the spoke's round end against the straight step; the crescent is a hair-thin face at this scale (CG-2) |
| `cg_05_frame_crescent_under` | From below: a thin triangular face on the frame where the round spoke foot stands past the flat web face (CG-2) |
| `cg_06_pack_fold_tips` | The pack's edge at 87 deg from below: a media flank running out on the r 67 cut in a wedge (CG-3) |
| `cg_08_comb_slot_end_crack` | A fold notch and the slot end of the comb's bar: a small spike and a crack in the corner (CG-6) |
| `cg_s1_spoke_5deg` | Cup with cloth, honeycomb, cloth and top grid inside the chimney; spoke 1.0 under the cap; web, ring, ribs, folded lip, flange on the basket's ledge; the pack's pitch bead under it |
| `cg_s2_tab_95deg` | Tab with its hook (R0.5 root) and the sharp outer root under the flange (CG-4); potting beads in the pack |
| `cg_s3_cup_65deg` | Top grid's tab in the cup's notch, cloth on the honeycomb, 0.5 to the chimney |
| `cg_s4_leadin_95deg` | Chimney top: land r 33.75 to 34.67, chamfer 0.58 x 1.0 at 30 deg, nothing cut off |
| `cg_s5_hookband_35deg` | Basket wall 1.0 with the band 0.65 proud, 2.0 tall, under the cap's key; no step or sliver |
| `cg_s6_cap_neck_100deg` | The cap's body ends at r 71.2 with its R0.5 round; the skirt starts at r 70.85: a thin neck between the two rounds at z -21.4; the 0.6 roof to its left over the frame's ring (CG-1) |
| `cg_s7_web_ledge_across_r65` | Across the spoke at r 65.5: spoke and web the same width, potting beside; the crescents are too small to see at this scale |
| `cg_s8_pack_notch_across_r64p3` | Across the web notch at r 64.3: the media's cut ends at the notch, the web above (CG-3) |

## 8. Not checked here, and for the lead

- The design itself (loads, sweeps, flow, fits, the lip's squeeze): the design check's job (`r4_checks_cart.py`, 61 rows).
- **CG-1** (cap neck 0.56, roof 0.60; r3 geometry): rule whether it is fixed in r4. A fix that touches no fit: move the body's outer face above the shoulder from r 71.2 to r 71.65 (neck about 1.0), and lower the roof step at r 68.55-69.2 by 0.2 if the frame's 0.40 up stop allows (it bears at r 67.6-68.4, under the thick land); the cartridge engineer checks the nozzle ring and pads above the shoulder. Or the lead accepts it with a drawing note to JLCCNC (turn the bore before the outer face).
- **CG-4** (tab's outer root, sharp or R0.5): the lead's ruling, as the hand-over asks.
- **CG-2, CG-3** are modelling fixes for the cartridge engineer (`lid_cartridge.c10_web`, `c10_spoke_profile`, `build_pack`): cut
  the web's inner face and its top step as arcs (r 64.5 and r 66.6) instead of planes, or end the spoke's revolve on planes; the
  potting then follows the frame.
- **CG-6:** end the fold notches 0.5 inside the slot's end (r 64.0) in `lid_tools.press`, or run the slot 0.5 further out.
- **CG-7:** an `"FDM"` row in `fits.PROCESS` (fits.py: integration engineer), e.g. wall 0.8, hole 1.0, gap 0.5, home printer.
- Release export (`export.py`, names and colours) not run; drawings of M-C01 and M-K01 not updated (hand-over 8).
