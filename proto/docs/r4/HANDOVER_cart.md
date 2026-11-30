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

RESULTS_PLACEHOLDER

## 5. STEP round trip

`roundtrip` of lid_cartridge, lid_basket and the four changed tools (M-X01, M-X02c, M-X08, M-X09): **16 parts, 0 FAILED**
(every solid valid after read-back, volumes equal). Files in `out/r4_wip/`.

## 6. Pictures (`proto/cad/p1/review/r4_png/`, each looked at)

PICTURES_PLACEHOLDER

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

NOTDONE_PLACEHOLDER
