# Round r4, package "cartridge": hand-over of the model (30 November 2026)

Job: M-cart model. Design: `R4_cartridge.md` and `R4_cartridge_use.md` Revision B (closed), closing note `R4_cart_closing.md`,
brief 10.29, 10.32 item 7 (lead-in on the cap's chimney), 10.34 (hook band on the basket, no tell-tale, honeycomb carbon).
The founder's notes this package answers: no glass fibre near food; a replacement filter cartridge; dirty parts cleanable.

Files changed (mine only): `proto/cad/p1/lid_cartridge.py`, `lid_basket.py`, `lid_tools.py` (not the hub spanner),
`params_r4_lid.py`, `r4_checks_cart.py` (new), `review/r4_png/cart_*.png`, this file.

How it was checked: every module builds, every part is one valid solid; `python3 r4_checks_cart.py` (rows measured on the
built solids; result in section 4 and `out/r4_checks_cart.txt`); STEP round trip of every part changed or added (section 5);
pictures rendered and looked at (section 6). `python3 params.py` passes (203 values; height nominal 127.60).

## 1. Part by part: what changed (r3 -> r4)

| Part | r3 | r4 | Mass r3 -> r4 |
|---|---|---|---|
| **M-C01** cap (6061, black) | chimney top outer edge: break R0.2 | **lead-in 1.0 x 30 deg** on the chimney's top outer edge: 1.0 along the axis, 30 deg to the axis, 0.58 in radius; top land r 33.75 to 34.67 (brief 10.32 item 7; `R4_joint.md` risk R9). Nothing else (row LI-2: boolean difference only there) | 76.4 -> 76.2 g |
| **M-K01** basket (6061, clear) | plain rim outside r 74.65 | **turned hook band** r 74.65 to 75.30 (0.65 proud), z -27.2 to -25.2 (2.0 wide, its top 3.0 under the cap's shoulder z -22.2); pull edge broken 0.1, lower edge 0.2 [CAD]. Nothing else (row K17) | 66.5 -> 68.2 g |
| **M-C10** cartridge frame | (new) | as `R4_cartridge.md` 2.1: ring r 67.2-68.4 z -31.0..-21.4 (up stop 0.40), flange r 72.5 x 1.5, ribs and groove for G11 (lower rib's hinge R0.4), two potting beads 0.6, three webs 8.0 (R0.5 to the bore), three spokes (2.0 x 5.5 at the cup, 8.0 x 2.2 at the web; step R0.5 at r 45; roots R0.5), cup r 32.25-33.25 with floor grid and 0.6 chamfer, three notches 5.6 x 1.2, two tabs 2.5 x 14 with hook lips 2.0 x 1.5 (root R0.5). MJF PA12 natural grey. Order 4 | new, 15.2 g |
| **M-C11** top grid | (new) | dia 64.0 x 1.2, rings, hub, three bars 1.5, three tabs 5.0 to r 33.0; drawn 0.03 over the notches' floor | new, 0.74 g |
| **G11** lip seal | (new) | 0.8 silicone, cut 134.0 / 140.5, stretched 2.1 % into the groove; **drawn folded** on the skirt's bore (65.1 deg; the calc's cold nominal is 64.5 deg), tip z -26.06 (0.74 above the bore's straight end) | new, 1.43 g |
| **BP-05** pleat pack | dia 138, 46 pleats, folds along y, in M-C04 | dia 134, 45 pleats at 3.0, folds along x (parallel to the 0 deg spoke), three notches 9 x 3, potting r 64.5 to the ring full depth, four pitch beads (dirty x +-30 2.5 x 1.0, clean x +-13 2.0 x 1.0); drawn as one solid: media + potting + beads | 21.0 -> 19.0 g (est.) |
| **BP-06** carbon | plug dia 66 x 19.5 in the chimney, wrap G8 | honeycomb dia 64.0 x 15.5 in the cup (z -12.25..3.25) + **two 40-mesh cloth discs** dia 64.0 x 0.5 (part "carbon-cloth-discs", two identical loose pieces) | 24.5 -> 14.0 g (est.) + 7.2 g cloth |
| **Deleted** | M-C04 filter frame (15.4 g), G7 band (1.7 g), G8 wrap (3.2 g), the r3 carbon plug | - | -45.8 g (r3 cartridge parts 65.8 g -> r4 57.6 g) |
| M-C02, S4, S5 | | unchanged | |
| **Tools** (`lid_tools.py`) | M-X01 disc guide dia 138, 5052 laser cut; M-X02c holding comb for M-C04; M-X04a/b coring jig | **M-X01** home print: disc dia 134 x 3 with three notches 9 x 3 at 0/120/240 deg and two sight grooves 0.6 x 0.6 at x +-13. **M-X02c** for M-C10: ring r 67.6-72.5 x 3 on the flange face, cut-outs round the two tabs (1.0 clear), two bars at x +-30, each two rails 2.0 round a 2.5 stencil slot, a notch over every dirty fold. **New M-X08** lip template (ring 134.0 / 140.5 x 3, home print). **New M-X09** potting stand (tube r 67.3-68.3 x 32 on a base dia 160 x 3, home print). **M-X04a/b deleted** | |

All new parts carry `asm_with="frame"` and `asm_step="L14"` (the r3 group of the frame and pack), so the existing turning and
insertion sweeps of `lid_checks.py` and `checks.py` take the r4 cartridge as one group.

## 2. Masses

Lower lid change: cap -0.2, basket +1.7, cartridge parts 65.8 -> 57.6 g (-8.2). Net about -6.7 g. Per replacement cartridge
(frame, grid, lip, pack, honeycomb, cloth): 15.2 + 0.7 + 1.4 + 19.0 + 14.0 + 7.2 = 57.5 g (pack, honeycomb est.).

## 3. Where the model differs from the definition, and why

1. **Finger tab's outer root under the flange is sharp** (the definition lists "tabs" among the R0.5 roots). R0.5 there brings
   the tab to 0.60 mm (0.29 at the tab's ends) of the basket ledge's lip, against K10's 1.1 (hot 0.64, worst 0.20 already
   without it). The tab is pulled at its hook, which loads this corner in compression; the other loaded corner (hook under the
   tab) is R0.5. MJF leaves about R0.3 there anyway. **Lead to rule** (keep sharp, or R0.5 and accept 0.6 cold).
2. **Lip G11 drawn folded**, not flat: a flat lip would overlap the skirt by 0.75 mm in every interference check. K11 reads the
   squeeze from the lip's developed radius (71.60). Its mass is 1.4 g, not the definition's 1.0 g (1,401 mm2 x 0.8 x 1.15 g/cm3 =
   1.29 g plus the fold region; the definition's 1.0 is low).
3. **Pack as one solid** (media, potting and beads fused). Where the ring's two potting beads stand 0.4 into the media's
   cut ends the media is cut back by them (the real ends bend aside, definition 2.1).
4. **Lead-in read as a drawing chamfer "1.0 x 30 deg"**: 1.0 along the axis at 30 deg to the axis (0.58 radial). The other
   reading (1.0 radial, 1.73 axial) leaves a 0.5 top land; both clear the pilot sleeve's 1.05 mm. **Lead to confirm.**
5. M-X01's "tongues" (use file 3.5) are modelled as **notches in the guide's edge** (the knife goes round them and leaves the
   pack's 9 x 3 notches). The guide file should call them notches.
6. Spokes are 1.00 below the cap's underside measured vertically (as the definition draws them); the normal distance on the
   7.8 deg slope is 0.99 (K5 note).
7. The two clean-face pitch beads (x +-13) cross the plenum entry just outside the cup: they block a further few hundredths of
   a cm2, which the definition's K12 does not count (K12 note gives the number).

## 4. Check rows (`python3 r4_checks_cart.py`, `out/r4_checks_cart.txt`)

61 rows (K1 to K33 of the definition's list, overlaps against every lower-lid part, the 12-angle sweep, the lift-out sweep,
the two rulings' rows LI and HB, the height, the tools). Result of the last run: see the line at the end of
`out/r4_checks_cart.txt`: **61 rows, 0 FAILED** (run of 30 Nov, after the corrections below). Key numbers, all measured on the solids:

| Row | What | Value | Limit |
|---|---|---|---|
| K1 | M-C10, M-C11 one valid solid; STEP round trip | valid; volume change 0.0001 % | valid, 0.2 % |
| K2 | overlap of the six cartridge parts with each other and with every lower-lid part (cap, ring, pads, cord, basket, mesh, nut, hub, gaskets, glass, screw) | 0.000 mm3 | 0 |
| K3 / K4 | up stop (ring top to the cap's roof) / cup top to the plug stops | 0.40 / 0.80 | 0.40 / 0.80 |
| K5 | spokes to the cap's underside, vertical (11 radii) | 0.999 (probe 0.004 wide, resolution 0.002); normal distance 0.965 at the chimney's flare (r 35.6, 15 deg slope) | 1.0 |
| K6 / K7 | cup to chimney bore / ribs to skirt bore | 0.50 / 1.85 | as defined |
| K8 / K9 | flange to basket bore 1.15, on the ledge 1.50 overlap, 0.04 above it; fingernail slot 2.50 | as listed | as defined |
| K10 | tabs to the ledge's edge 1.148, to the basket 1.057; hooks to the basket 0.995 | | 1.1; 0.95; 0.95 |
| K11 | lip's squeeze (developed r 71.60 on the bore r 70.85) | 0.75 | 0.75 |
| K12 | plenum entry net of the spokes: outside the cup 14.83, inside 14.45 cm2 (the clean pitch beads take 0.08 more: 14.74 / 14.36) | | 14.73 / 14.43 |
| K13 / K14 | carbon face 32.67; floor grid 27.26 and top grid 26.69 open; pack open face 130.7 cm2 | | 32.6; 25; 130 |
| K15 / PR-1 | smallest wall 1.00 (cup, floor grid, ribs); smallest gap to the cap 0.40 | | MJF 1.0; 0.3 |
| K16 | six R0.5 roots present (spoke step, spoke on the web, spoke foot at the cup, hook under the tab, flange on the ring, web on the bore) | 6 of 6 | all; tab's outer root sharp, section 3 item 1 |
| K17 | basket = r3 + band: lost 0.000 mm3, gained 607.3 mm3, only inside r 75.30, z -27.2..-25.2 | | |
| K18 | frame mass | 15.21 g | 13 to 18 |
| K19 | basket slots (smallest section of the branch) | 12.89 cm2 | unchanged |
| K20 | cartridge turned 0 to 110 deg in the cap and basket | 0.000 mm3 | 0 |
| SW-1 | cartridge lifted straight out 1 to 22 mm (lip left out, it folds) | 0.000 mm3 | 0 |
| K21 / K22 | lip tip hot nominal +0.44 above z -26.80, hot RSS tip z -26.96; cold worst narrow side interference 0.064 (calc A re-run) | | 0.3; -27.0; 0 |
| K23 / K24 | upper rib 0.40 under the ring top; lip stretch 2.09 % (inner r 68.40) | | |
| K25 | spokes 2.00 x 5.78 at r 33.3, 7.95 x 2.21 at r 64.5; 6.8 MPa for 10 N (calc E) | | 2.0 x 5.5; 8.0 x 2.2; 8 |
| K26 | tab 2.50; hook 2.00 thick, 1.50 reach; fingernail room over the hook 2.08 (to the dirty fold tips) | | 2.5; 2.0, 1.5; 2.0 |
| K27 | cup chamfer | 0.59 | 0.6 |
| K28 | clean pitch beads to the frame | 1.75 | 1.0 |
| K29 | media to the webs | 0.50 | 0.5 |
| K30 | potting beads | 0.60 | 0.6 |
| K31 | pressure, P1 honeycomb / product (calc D): Low 43/39, Medium 59/54, High 93/85 Pa | | under r3 60 / 76 / 109 |
| K32 / K33 | 45 folds, strip 920; no rim or notch keys | | |
| LI-1 / LI-2 | chimney lead-in 0.572 radial over 1.0 axial (29.8 deg, probe); cap = r3 less 61.7 mm3 only at z 7.25..8.25, r <= 35.25 | | 1.0 x 30 |
| HB-1 / HB-2 | band r 75.30, 2.00 wide, 3.00 under the shoulder; to the shoulder 3.0; to the cap's nearest feature (a key, inside the basket's notch) 1.12; nut 18.4; glass 9.6; nozzle ring 5.7; hub 31.8 | | |
| H-1 | height (python3 params.py) | nominal 127.60 (worst 133.226 is the head's open point, not this package's) | 127.60 |
| T | M-X01, M-X02c, M-X08, M-X09 one valid solid each; holding comb on the frame 0 mm3, 1.00 to the tabs; frame upside down on the stand 0 mm3, cup and spokes 0.40 free | | |

Earlier runs found and fixed: the pack's folds stood 1.5 past the dirty face (a mitre of the offset outline: K26 read
1.30): the media is now clipped at its faces. Three rows measured with too wide a probe (K5, K25) or the wrong region (HB-2:
it took a key for the shoulder) were corrected.

## 5. STEP round trip

`roundtrip` of lid_cartridge, lid_basket and the four changed tools (M-X01, M-X02c, M-X08, M-X09): **16 parts, 0 FAILED**
(every solid valid after read-back, volumes equal). Files in `out/r4_wip/`.

## 6. Pictures (`proto/cad/p1/review/r4_png/`, each looked at)

Before (r3, same views): `cart_before_section_axis.png`, `cart_before_basket_off_below.png`, `cart_before_basket_rim_side.png`,
`cart_before_chimney_top.png`.

After: `cart_after_section_axis.png`, `cart_after_basket_off_below.png`, `cart_after_basket_rim_side.png`,
`cart_after_chimney_top.png` (the same views); sections `cart_after_section_spoke.png`, `cart_after_section_lip_band.png`
(lip, flange on the ledge, hook band), `cart_after_section_cup.png`, `cart_after_section_chimney_leadin.png`,
`cart_after_section_tab.png`; the founder's notes: `cart_after_note_cartridge_in_lid.png` (glass-free cream media, the
replacement cartridge as the cook sees it, basket off), `cart_after_note_clean_cartridge_out.png` (cartridge out: the cap's
inside can be wiped), `cart_after_note_basket_hook_band.png` (the basket alone, hand wash), `cart_after_basket_rim_close.png`;
the replacement cartridge alone for the guide: `cart_after_cartridge_dirty_side.png`, `cart_after_cartridge_clean_side.png`,
`cart_after_cartridge_exploded.png` (top grid, cloth, honeycomb, cloth, frame, lip, potted pack).

What the pictures show (looked at, each): the frame grey, the pack cream with its potting band, the three web notches
and the four pitch beads; the lip folded on the bore like a wiper; the flange on the basket's ledge with the 2.5 slot over it;
the cup 0.5 inside the chimney with its chamfer, cloth, honeycomb, cloth and top grid under the plug stops; the tab with its
hook and 2.08 of fingernail room; the crisp 1.0 x 30 deg lead-in on the chimney; the hook band as a thin turned line on the
basket's rim, 3.0 under the cap's shoulder. No stray edges, slivers or loose bodies. An earlier run showed the pack's folds
1.5 mm proud of the dirty face (a mitre of the offset outline): fixed in the model (media clipped at its faces), pictures
re-made. The hook band is small at whole-lid scale (`cart_after_basket_rim_side.png`); the close-up `cart_after_basket_rim_close.png`
and the section `cart_after_section_lip_band.png` show it.

## 7. Exact changes needed in shared files (for the integration engineer)

**part_style.py** (STYLE; PA12 by its words would come out black, so the grey frame needs a row):
```python
    "M-C10:cartridge-frame": ("cartridge frame", (0.60, 0.60, 0.58, 1.0)),      # MJF PA12 natural grey (undyed)
    "M-C11:cartridge-top-grid": ("cartridge top grid", (0.60, 0.60, 0.58, 1.0)),
    "G11:cartridge-lip": ("cartridge lip seal", SIL_CLEAR),
    "BP-05:pleat-pack": ("pleat pack, potted", (0.93, 0.90, 0.80, 1.0)),       # cream polypropylene (replaces MEDIA white)
    "BP-06:carbon-honeycomb": ("carbon honeycomb", CARBON),
    "BP-06:carbon-cloth-discs": ("carbon cloth discs (2)", MESH),
```
and delete the rows `BP-06:carbon-plug`, `G8:carbon-wrap`, `M-C04:filter-frame`, `G7:frame-band`.

**revision.py** (r4): changed `M-C01:cap` "chimney top outer edge lead-in 1.0 x 30 deg (brief 10.32 item 7)"; `M-K01:basket`
"turned hook band 2.0 x 0.65, 3.0 under the cap's shoulder (brief 10.34 item 3)"; `BP-05:pleat-pack` "dia 134, 45 pleats, potted,
four pitch beads"; `BP-06` "honeycomb dia 64.0 x 15.5 + two cloth discs". New: `M-C10`, `M-C11`, `G11`, `M-X08`, `M-X09`;
changed tools `M-X01` (home print), `M-X02c`. Deleted: `M-C04`, `G7`, `G8`, `M-X04a`, `M-X04b`.

**checks.py**
- the insertion row "carbon plug with its wrap down out of the chimney" (L12, `with:carbon`) is **deleted** (no plug).
- the row "frame with the pack and band down out of the cap's skirt (basket off)" (L14): keep the motion (`with:frame` now
  holds the whole r4 cartridge), text "replacement cartridge (frame, pack, lip, carbon) down out of the cap (basket off; the lip
  G11 slides on the bore)", obstacles `["M-C01", "S5"]`, picture parts `["M-C10", "M-C01"]`. The lip is drawn 0.03 off the
  bore, so the sweep needs no allowance; r4_checks_cart SW-1 found 0 mm3 over 22 mm without the lip.
- the basket row (L16): obstacles drop `with:carbon` (empty group).
- flow row "carbon face" (line ~371, formula with P["honey"] and the stops): becomes the cup's bore,
  `pi * P["r4_lid"]["c10_cup_r"][0] ** 2 / 100` = 32.67 cm2 against the definition's 32.67 (r3 33.65: -2.9 %, ruled 10.29 item 5).

**lid_checks.py**
- flow rows "carbon face" (slab over r P["honey"]) and "clean plenum entry" (shell r 33.03 with BP-05, M-C04, G8): replace by
  r4_checks_cart K13a (32.67) and K12a / K12b (net of the spokes outside and inside the cup: definition 14.84 / 14.45 against
  r3 15.03); their reference values change to the definition's.
- any row using M-C04, G7, G8: delete.

**order.py** (not done here): delete the M-C04 row and the M-X04a/b rows; new rows M-C10 and M-C11 (JLC3DP MJF PA12 natural
grey, qty 4 each, STEP only); M-X01 becomes a home-print row (any filament); new home-print rows M-X08, M-X09; M-C01 drawing
remark "chimney top outer edge 1.0 x 30 deg"; M-K01 drawing remark "hook band dia 150.60 0/-0.1 x 2.0, z -25.2 to -27.2".
**lid_drawings.py** (not done): M-C04 spec deleted; M-C01 and M-K01 specs gain the lead-in and the band (a section view through
each). **part_list.py** line 55: BP-05 / BP-06 texts to the r4 pack and honeycomb. **lid_renders.py** line 27 and
**renders_simple.py** line 188: replace BP-06, G8, M-C04, G7 by M-C10, M-C11, G11, BP-06 (explode offsets as the frame's).
**assembly.py** docstring: groups 'carbon' (empty) and 'frame' (the r4 cartridge).

**For the joint engineer:** nothing is needed in `lid_hub_nut.py`. The chimney's top now carries the 1.0 x 30 deg lead-in
the joint definition asked for (risk R9): the joint's sweep J5 should see it (it builds from `lid_cartridge`).

## 8. Not done

- `order.py`, `lid_drawings.py` rows and specs of this package's parts (M-C10, M-C11, M-X01, M-X08, M-X09 new or changed;
  M-C04, M-X04 deleted; M-C01 and M-K01 remarks): not edited, the exact changes are in section 7.
- The use file's wording for M-X01 ("tongues") should read "notches" (definition owner / documents job).
- Not modelled (as the definition): the clean-face potting fillet that may stand up to 1.0 proud; the three dabs under M-C11;
  the fallback pad disc.
- The tab's outer root (section 3 item 1) and the lead-in's reading (section 3 item 4) wait for the lead.

## The lead's rulings on the audit and on section 3 (30 November, 22:26 UTC)

The corrections engineer follows `proto/PROTO_BRIEF.md` section **10.39**: the cap's thin neck and roof are brought to 0.8 mm by metal on the outside only (CG-1); the finger tabs' outer root is R0.5 with the tab moved 0.5 mm inward (CG-4); the lead-in stays as modelled; the frame's crescent slivers and the comb's cracks go; how to treat the independent check's findings is item 7.

Added 23:10 UTC: brief 10.39 items 8 to 11 rule on the independent check: tabs 20 long with the arc face at r 69.4 and R0.5; the open strips at the web notches are closed (model and making procedure); the plenum sections with the clean beads are accepted in writing and counted in rows K12; the cap's drawing tolerances the chimney bore.

## Round r4 corrections (F-cart, 30 November, 23:00 to 24:00 UTC): finding -> what was done -> evidence

Sources: the independent check `cart_check.md` (findings 1 to 8) and the geometry audit `cart_geometry_audit.md` (CG-1 to CG-7),
with the lead's rulings brief 10.39 (items 1, 2, 5, 7). Files changed: `lid_cartridge.py`, `lid_tools.py` (not the hub spanner),
`params_r4_lid.py`, `r4_checks_cart.py`, `review/r4_png/cart_fix_*.png`, the cartridge rows of `order.py` and the M-C01 / M-K01 specs of
`lid_drawings.py` (PDFs re-made), the cartridge block of `PARTS_LID.md`, the section "Round r4: cartridge" of `INTERFACES.md`, this file.
Every corrected finding has a check row so that it cannot come back (rows named below). "Before" pictures are the checker's and the
auditor's own (`check/cart/png/vc_*`, `check/cart_geo/png/cg_*`); the "after" pictures have the same views (`review/r4_png/cart_fix_*.png`).

| Finding | What was done | Evidence (rows of `out/r4_checks_cart.txt`, pictures) |
|---|---|---|
| Check 1 (BLOCKER by 10.15) / audit CG-4 / brief 10.39 item 2: finger tab's outer root sharp; 12.7 MPa in the pull case x 3 | Tab drawn as a revolved arc r 67.0 to 69.4 (2.4 thick), 20 long at its outer face (was a flat plate 2.5 x 14 whose ends reached r 69.85); outer root R0.5 (its round ends at r 69.9 on the flange); hook lip unchanged 2.0 x 1.5 with R0.5 root. The 1.0 cold clearance of 10.39 item 2 is kept by the arc face (0.1 inward at the middle, 0.45 at the ends), not by a 0.5 shift | FX-4 9.5 MPa on the measured section (A 47.1 mm2, 2.40 x 19.6) <= 12; K10a tab to the ledge's edge 1.171 cold, 0.66 hot, 0.23 worst (calc); K16 7 of 7 roots; K26 tab 2.40, 19.9 long; pictures `cart_fix_tab_free_end`, `cart_fix_section_tab` |
| Check 7: sharp free edges on tabs and hooks | R0.3 on every free edge of the tab and hook (in the outline along the arc; a fillet on both end faces), R0.2 on the hook's top inner edge (the fingernail pulls on it) | K16b 6 of 6 broken; `cart_fix_tab_free_end` |
| Check 1 (tool): holding comb's cut-outs | M-X02c cut-outs are annular sectors from the hook's face less 1.0 to the root's edge plus 1.0, 1.0 longer than the tab at each end | T-2 overlap 0, 1.05 to the tabs; `cart_fix_comb_on_frame` |
| Check 3: open, unpotted strip at each web notch (bypass about 0.6 % of Medium) | Fix (a): each notch is potted to its bottom and past it, from r 63.5, 11 wide, full depth, round the web (0.33 cm2 of open face). The notch's bottom is now an arc r 64.0 (M-X01's notch bottom is that arc), so it stands 0.50 off the web everywhere | FX-3 open volume in the three notch zones 0 mm3; FX-5 / K29 media to web 0.50; K14 pack open face; pictures `cart_fix_web_notch_dirty`, `cart_fix_web_notch_clean` |
| Audit CG-2: 12 crescent slivers where round spoke ends met flat web faces | The web's inner face and its top step are arcs (r 64.5, r 66.6), as the spoke's revolved ends; the spoke is full width (8.0) from r 63.7, before its R0.5 root on the web, so the root's sides are the web's own flanks | FX-2 0 sliver faces, 0 edges under 0.05 (was 12 faces; a first try left 6 faces of 0.011 and 6 edges of 0.025 beside the root: fixed); `cart_fix_web_spoke_top`, `cart_fix_web_spoke_under` |
| Audit CG-3: potting skins and wedges in the pack (made by hand, 10.39 item 5: only where it takes minutes) | The skin over the web faces is gone with the arc faces; the potting's edge is r 64.45 (0.05 past the web's face, so that the two are not one surface: OCC failed on it; the use file's 2.5 mm stays); the media inside the potting is cut away before the fuse. The fold-tip knife edges at r 67 under the potting stay (a sheet cut by a cylinder; not ordered from its STEP) | K2 overlap 0 (see the note under the table) |
| Audit CG-1 / brief 10.39 item 1: the cap's neck 0.56 and roof 0.60 (CNC_AL 0.8) | Neck: metal added on the outside only: the body's outer face between the flat (z -20.4) and the pad ledge (z -21.4) moves from r 71.2 to r 71.5, root R0.5 kept: neck 0.82. The pads S4 move with it from r 73.3 to r 73.6 (they would touch the bigger root). Roof: NOT thickened: its outer face is the flat, which is the nozzle ring's down stop (the ring's underside lands on it at 1.0 travel), and its inner face is the frame's up-stop roof; 0.8 is not reachable on the outside without moving one of them. As 10.39 item 1's last sentence says, the r3 roof stays and the drawing and order remark say "0.60 ... please confirm you can turn it" | FX-1a neck 0.821; FX-1b roof 0.61 (r3); FX-1c cap to S4, M-C02, M-K01 overlap 0; FX-1d pads 0.10 clear of the root and of the ledge's round; FX-1e changed region to glass, nut, hub > 0; LI-2 cap = r3 less the lead-in plus the neck only; `cart_fix_cap_neck_section` |
| Audit CG-6: cracks 0.018 in the holding comb where fold notches met the slot ends | A fold notch is cut only where it runs right across both rails of a bar inside r 63.95 (0.5 inside the stencil slots' ends): no notch ends obliquely in a rail (a first try that ended the notches on a circle left 0.14 wedges) | FX-6 smallest gap 0.79 (rays), 0 slivers; `cart_fix_comb_slot_end` |
| Check 2 (MAJOR): order package without this package's changes | `order.py`: M-C01 and M-K01 rows (issue C remarks: lead-in, bore tolerance, neck, roof "confirm"; hook band), M-C04 deleted, new rows M-C10 and M-C11 (JLC3DP MJF PA12 natural grey UNDYED, 4 each), M-X01 / M-X08 / M-X09 home prints, M-X02c retitled, M-X04 deleted. `lid_drawings.py`: M-C01 rows A (lead-in, bore) and E (neck, roof), M-K01 row F (band), issue-C notes, M-C04 spec deleted, M-X01 sheet note deleted. PDFs re-made: `drawings/P1_M-C01_cap_r3.pdf`, `drawings/P1_M-K01_basket_r2.pdf` (looked at: rows, balloon F on the band, notes 5 and 6) | DOC-1, DOC-2. `python3 order.py` was NOT run (it rewrites every sheet; the integration engineer runs it after `revision.py`) |
| Check 5: chimney bore without tolerance (cup pinched hot) | Drawing row A and the order remark: "chimney bore dia 67.50 +0.10/0, same set-up as the outside" | DOC-1 |
| Check 4: two flow sections with the clean pitch beads (-4.4 % inside the cup, -2.3 % at r 38) | Not changed (10.39 item 7: for the lead). Rows K12a/b/c now count the beads | K12a 14.74 (-1.9 %, ok); K12b 14.36 (-4.4 %) and K12c 15.15 (-2.3 %) FAILED on purpose: LEAD TO RULE |
| Check 6: frame black, pack white in the STEP | Integration (`part_style.py`): rows in section 7 above | - |
| Check 8: three fit-table numbers of the definition | The definition `R4_cartridge.md` is not this job's file: for its owner (tables 2.2 and 8.2: flange to the ledge round 0.85 cold / 0.33 hot / -0.14 worst; up stop -0.05 hot worst; lip cut tolerance +-0.5 and the lamp check "no light anywhere round the lip") | - |
| Audit CG-5 (pointed lands in the engraved K), CG-7 (FDM not in fits.PROCESS) | CG-5 stays (10.39 item 5); CG-7 integration (10.39 item 6) | - |

**Note on K2 (overlaps).** The potted pack has about 900 faces and touches the frame on shared faces. Three faults of the first
corrected pack were found by the rows and fixed in the model: (1) potting fused first and cut by the frame after: OCC kept 675 mm3 of
frame inside it; (2) the media fused into the potting while overlapping it: a pack that overlapped the frame by 221 mm3 once turned into
the lid; (3) box-shaped notch pads: at the 120 and 240 deg webs OCC's cut left the web's 216 mm3 inside the pad. Now: the potting's edge
is r 64.45 (0.05 off the web's arc face), each potting piece is cut by the frame before the fuse, the notch pads are annular sectors (11
wide at r 63.5), and the media inside the potting is removed before the media and potting are fused. `_cv` counts only the solids of an
intersection (OCC can return open shells whose Volume() is not a volume). Measured: frame and pack 0 mm3 in the cap's frame and in the
lid (turned 5 deg); open volume in the three notch zones about 0 (row FX-3).

**Use file (not this job's file; for the definition's owner or the documents job):** R4_cartridge_use.md 3.6: "fill each of the three
notches with sealant to its bottom and 0.5 past it, round the web, on both faces"; 3.5: M-X01's "tongues" are notches with a curved bottom.

**Result of the last run (1 Dec, 00:20 UTC): `python3 r4_checks_cart.py` 79 rows, 2 FAILED = K12b and K12c, the two flow sections
with the clean pitch beads that wait for the lead (check finding 4). Every corrected finding's row passes.**

### Final numbers after the corrections (measured on the solids; rows of `out/r4_checks_cart.txt`)

| What | Value |
|---|---|
| Masses | frame M-C10 15.38 g (was 15.21: longer tabs, arc webs); top grid 0.74 g; lip 1.43 g; pack 19 g (est.); honeycomb 14 g (est.); cloth discs 7.2 g; **one replacement cartridge about 57.8 g**. Cap M-C01 76.6 g (r3 76.4: lead-in -0.17, neck +0.36); basket M-K01 68.2 g (r3 66.5) |
| Tabs | 2.4 x 20 arc, R0.5 outer root, R0.3 edges; pull case x 3: 9.5 MPa (limit 12); to the basket ledge's edge 1.171 cold, 0.66 hot, 0.23 worst (calc); to the basket 1.057; hooks to the basket 1.007; fingernail room over the hook 2.08 |
| Cap | neck 0.821 (rule 0.8); roof 0.61 (r3, confirm on the drawing); chimney lead-in 0.572 radial x 1.0 axial; cap to pads, ring, basket 0 mm3 |
| Fits (unchanged) | up stop 0.40; cup to the plug stops 0.80; cup to the bore 0.50; ribs to the skirt 1.85; flange to the basket's bore 1.15, on the ledge 1.50; lip squeeze 0.75 |
| Flow | carbon face 32.67 cm2 (r3 33.65, ruled); plenum entry with spokes and beads: outside the cup 14.74 (-1.9 %), inside the cup 14.36 (-4.4 %, lead), at r 38 15.15 (-2.3 %, lead); pack open face 130.5 cm2 (was 130.7: the notch pads take 0.33 and the potting edge 0.05 more); basket slots 12.89 unchanged (the branch's smallest) |
| Moving | cartridge turned 0 to 110 deg in the cap and basket 0 mm3; lifted out 1 to 22 mm 0 mm3; holding comb on the frame 0 mm3, 1.05 to the tabs |
| STEP round trip | `lid_cartridge` 10 parts and `lid_basket` 2 parts 0 FAILED; tools M-X01, M-X02c, M-X08, M-X09 0 FAILED |
| Height | `python3 params.py` nominal 127.60 (the cartridge is in no stack); 132.50 with the design glass; 133.226 worst is the head package's point |

### For the lead

1. **Check finding 4 (flow with the clean pitch beads):** inside the cup 14.36 cm2 (-4.4 % against r3 15.03; 10.29 item 5 ruled -3.9 % without the beads) and at r 38, a named section, 15.15 (-2.3 %). Neither is the smallest section of its branch (basket slots 12.89). Rows K12b and K12c fail until you rule: accept (the checker's recommendation: the beads hold the pleats, 10.29 item 9), or clean beads 1.5 wide x 0.7 high (about half the blockage; a use-file change).
2. **Audit CG-1, the roof 0.60:** kept as r3 by 10.39 item 1's last sentence (its faces are the nozzle ring's down stop and the frame's up stop); the drawing and the order remark ask JLCCNC to confirm. The neck is 0.82.
3. **Pads S4 moved 0.3 outward** (r 73.6) because of the thicker neck: an assembly-guide line if the guide gives their place (it does not today).
4. **Not this job's files, for their owners:** `part_style.py` colours (check 6, section 7 above), `revision.py` r4 entries (they also rename the drawings and fix their title blocks, which still say issue B / r3), then `python3 order.py` and `python3 lid_drawings.py M-C01 M-K01`; `fits.PROCESS["FDM"]` (CG-7); `R4_cartridge.md` tables 2.2 and 8.2 (check 8); `R4_cartridge_use.md` 3.5 and 3.6 (notch potting, "notches" not "tongues").
