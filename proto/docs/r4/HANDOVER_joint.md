# Hand-over: r4 joint package (twist-lock, fresh-air inlet, drum columns, collar inserts)

30 November 2026, M-joint model. Definition: `proto/docs/r4/R4_joint.md` revision B (closed), closing note
`R4_joint_closing.md`, brief 10.28 and 10.32; the collar's inserts from `R4_head.md` revision B section 7 (closed:
`R4_head_closing.md` exists) with brief 10.31 item 6.

**Files of this package:** `proto/cad/p1/lid_hub_nut.py` (hub M-H01, gasket G1; the nut M-H02 is untouched),
`puck_drum.py`, `puck_top.py`, `lid_tools.py` (only `spanner()`), `params_r4_joint.py`, `r4_checks_joint.py` (new),
`review/r4_png/joint_*.png`, this file.

**How it was checked.** Every part built, one valid solid each (identical loose pieces for the screw, insert, plunger, plug
and sleeve sets). STEP round trip `python3 review/r4_tools.py roundtrip lid_hub_nut puck_drum puck_top`: 19 parts,
0 FAILED (log `out/r4_roundtrip_joint.txt`). Check rows `python3 r4_checks_joint.py` (results `out/r4_checks_joint.txt`).
Pictures opened and looked at. `python3 params.py` passes (height 127.60 nominal unchanged).

## 1. Part by part

| Part | r3 | r4 (as modelled) | Mass r3 -> r4 |
|---|---|---|---|
| **M-H01 hub** | 3 lugs 1.2 thick (r 47.5-55.5, z 3.0-4.2); flange top to (47.0, 3.7); rim edge 1.2; ribs to z 3.2 | 3 blocks at 90 (key, 22 deg), 205, 330 (16 deg): tongue z 3.70 from r 44.2 to 51.6 (-10/-11 to +14 deg), post r 51.6-54.0 flush with the base ring, **lug r 54.0-58.5, z 5.3-8.3 (3.00)**, root R1.0, top edge R1.5, outer corners R1.0, lower edge 0.6 x 45; **R3.0 rounds at the blocks' feet** (both post flanks and the tongue's clockwise flank, running down the edge chamfer); ramp (flat, 9.4 deg, z 3.70 to 2.20) and detent flank (15 deg x 1.5, 45 deg back face) on each tongue; top relieved between the blocks (44.2, 3.70) - (44.9, 3.00) - (51.0, 1.23) - (54.0, 0.27) with R1.0; base ring face r 54.0 with 0.8 x 45 chamfer (no lip); well rim turned to **dia 72.50** from z 0.9 to 3.70 (0.4 chamfer) as the pilot's register; ribs' tops z 0.9 (window corners R1.5 kept) | 37.0 -> **36.5 g** |
| **G1 hub gasket** | semi-clear sheet r 50-54.0 | **black** silicone sheet r 50.0-**53.7** (title and material say so; the colour is in `part_style.py`, see 6) | 2.0 -> 1.95 g |
| **M-FW01 lower drum** | 3 hooks with teeth and bumps, 3 seat ribs, 3 snap hooks, stubs dia 8 with through holes 5.3 | ring beam r 56.6-60, underside z 8.7 (0.5 chamfer); per block: opening, lead shelf (r 56.6, z 2.3-5.3, lead-in 0.8 over 8 deg), **foot 3.0 thick** (r 54.6, z 2.3-5.3, 0.6 chamfer, R1.0 root), **stop block 8 deg = 7.9 at r 56.5** (z 5.3 up into the deck), thick wall r 59.0 (2.5) with 45 deg lead-in, rail to z 5.7 in the closed arcs; 3 plunger bosses dia 6.4 at r 47.6 (face z 4.50, 0.3 chamfer, through hole dia 3.5) with deck pads dia 11 (underside z 9.4); 3 rigid catches (60/180/300 deg); stubs dia 9.4 to z 13.4, cone to dia 8.4 at 15.1, dia 8.4 to 17.0 (0.3 chamfer), pockets dia 7.0 to z 14.30 (0.3 at the mouth), hole 5.3, relief dia 5.9 x 0.3 at the joint face | 26.4 -> **31.9 g** |
| **M-F02** | inlet sleeve, printed nylon, flange r 35.8-38.5, tube to z 5.9, snapped | **pilot sleeve, turned 6061 black anodised** (renamed `pilot-sleeve`): tube r 35.8-37.0 to z 1.9, pilot bore dia 72.60 z 1.9-4.6 (0.5 chamfer), flange r 35.8-39.1 z 8.5-9.5, rim r 38.7-39.1 to z 10.1, three flats to r 38.0 (modelled in the locked turn, 60 deg from the catches) | 1.6 (with sponge) -> **5.8 g** |
| **M-T01 drum top** | 4 column heads with nut slots (stub dia 8 + block 8.4 x 8.65); foot R2; skin 1.5 with a 0.30 relief r 26.2-40.8; collar nut slots with bumps, lobes to z 31.8 | 4 plain round **columns dia 8.4** to z 17.0 (0.3 chamfer) with blind holes dia 4.0 x 5.0 + dia 3.4 to z 23.5; **neck foot R3.5**; **skin 1.8 from r 28 to r 36** (thickened downward), 45 deg back to the r3 skin, relief kept from r 36.6 to 40.8; **index triangle** 3 mm, 0.4 deep at 60 deg, tip at r 57.0; collar: **4 insert holes dia 4.0 x 5.0 from z 37.0**, lobes to **z 30.8**, nut slots, bumps and dia 3.5 holes deleted | 26.7 -> **29.3 g** |
| M-F04 plug (new) | - | pin dia 3.5 x 1.0, head dia 5.2 x **1.0** (definition 0.6: MJF wall rule) | 0.09 g (3) |
| M-S01 column sleeve | dia 5 x 9.0 plain | flanged: barrel 5.0 x 3.10, flange 6.6 x 0.60, bore 3.2, 3.70 long, at z 13.30-17.00 | 3.3 -> 1.6 g (4) |
| BP-16 column screws | 4 x M3 x 12 button head | **4 x M3 x 8 socket head 18-8, McMaster-Carr 91292A112** (from `bought/fasteners.py`), head z 10.30-13.30 (0.1 under the deck's underside) | 3.8 g (4) |

**New parts:** BP-70 column inserts (4 x 94459A130, flush at z 17.0, 1.7 g), BP-70 collar inserts (4 x 94459A130, flush
with the collar top z 37.0, 1.7 g), BP-72 ball plungers (3 x 85015A46, body M4 x 9 with a slot, ball dia 2.5; body end
0.0875 over the tongue; ball at its rest place on the detent flank, pushed in 0.59; 2.4 g est.), M-F04 plugs (3, pin
3.5 x 1.0, head 5.2 x 0.6, MJF black).
**Deleted parts:** BP-42 `seal-ring` (fresh-air sponge; the pilaster pads keep the BP-42 number), BP-18 `column-nuts`
and BP-18 `collar-nuts` (8 nuts). Deleted features: hub lugs 1.2; drum hooks, teeth, bumps, seat ribs, snap hooks;
column nut slots; collar nut slots and bumps.
**Hub spanner M-X06a** (`lid_tools.spanner`): stepped notches, 26 deg (-11 to +15) to r 51.8, then 17 deg (23 at the key)
to r 59.3.

## 2. Check rows (`r4_checks_joint.py`, results in `out/r4_checks_joint.txt`)

Run 2 (21:20): **87 rows, 1 FAILED** (J25a, a real finding for the lead). Run 1 had 9 FAILED: 6 were faults of the rows
(filters that picked the neighbours' BP-16 and BP-57 sets, the sweep counting the sprung plunger bodies at 0.4 down on the
ramps where the ramps lift the drum, J11b taken on the ramp, J23 measured in 3D to the bellmouth), 1 an allowed overlap (crush
ribs on the hat, as r3); all corrected and re-run.

| Rows | Result (measured on the solids) |
|---|---|
| J1 | Every changed or new part valid; one solid each (sets: identical pieces). Masses in section 1 |
| J2 | Lug 3.00; lug underside 1.60 over the track; foot 3.00; shelf 2.40 at its lead-in end (3.0 behind it); post 2.40; thick wall 2.50; stop block 7.89 at r 56.5 |
| J4 | Seat: 133 mm2 for three lugs (44 each); radial overlap of the flat faces 2.74 |
| J5 | **Sweep: 74 positions** (lowered at 30 deg at 12 heights; 30 to 0 deg in **1 deg steps** at the locked height and pressed down 0.4): drum, pilot sleeve, plugs, sleeves, screws against hub, glass, G1, nut and the cartridge cap: **0.000 mm3 at every step** |
| J5b | Plunger bodies 30 to 0 deg in 1 deg steps at the locked height, and 30 to 16 deg 0.4 down: 0.000 mm3 |
| J6 | Controls: lifted 1.0: 185 mm3 (feet hold); turned 2 deg on: 57 mm3 (stop blocks hold); pushed 0.6 down: 4.8 mm3 (ring beam on the lug tops at 0.4) |
| J7, J8 | Keying, 360 angles: the drum can stand down at 0-32, 125-149, 248-267 deg, **reachable by lowering at 28-32 only**; the key block alone: 28-32 only |
| J9 | Lug top to ring beam 0.40; lug end to thick wall 0.50; foot end to post 0.60; boss to post 0.80; boss face to track 0.80 |
| J10 | Plunger body to tongue, locked: **0.0875**; balls at their rest place touch the flank (0.000 mm3); free balls 0.69 clear on the free turn (0.31 with the drum 0.4 low); bodies and bosses 0.75 low: 0.000 mm3 |
| J11 | Ball pushed in 0.590 on the flank, 0.713 on the track |
| J12-J14, J17 | Nothing of the drum inside r 60 below z 2.30; nothing of hub or drum at r 54-60 below z 2.3; G1 ends at r 53.70; hub 1.42 from the glass outside r 53.7 (no slit); skirt corner 6.52 from the hub between the blocks |
| J15 | Under-deck r 42: 22.3 cm2 by 2 pi r h on the solids (the named 17.15 is the definition's own net figure: not reduced); annulus entry 12.41; hub annulus 12.84 (-0.4 % of 12.89); skirt edge z 0.30 (shadow gap and under-skirt unchanged) |
| J18 | Pilot fit 0.050 radial; skirt end 1.0 over the ribs; shoulder 0.9 over the rim; 1.8 of bore over the register; sleeve outside r 37.0; flats pass the catches (0.000 mm3); turned 60 deg it hangs on them |
| J19-J22 | Sleeve 0.40 longer than nylon plus flange; screw tip level with the insert's end, 2.2 short of the hole's end; head 0.10 under flush; key path clear; inserts' melt-in 68 mm3 (allowed, 82 max); columns 0.4 or more inside the seam entry where the seam is open |
| J23 | Column stubs 6.5 and bosses with plugs 4.4 from the wheel's swept tip circle (r 40.0) |
| J24 | Spanner: flat at z 3.70 (on the R3.0 rounds, not on the flange: 4.5); bears 2.0 on the block flanks; turned 3 deg overlaps 42 mm3; fits one way only |
| **J25a FAILED** | **Drum top to the fan wheel's back plate: 0.904 nominal**, at r 36.0 (skin underside z 25.00, back plate z 24.10). r3 had 1.46 (relief). With the r3 note's worst stack of 1.10 this is **-0.20 (rub)** against the rule of 0.3 at the worst. Brief 10.32 item 3 counted 0.3 from the plain 1.5 skin; the r3 skin over the wheel was 1.2 (relief), so the 1.8 skin takes 0.56 |
| J25b | Drum top's highest point z 37.00; `python3 params.py`: height 127.60 nominal, unchanged |
| J28 | The three free balls are full spheres (24.544 mm3); the modelled ball's lowest point z 3.577 (pushed in 0.59) |
| JN | Every part of this package against every other part of lid_hub_nut, puck_drum, puck_top, lid_glass, lid_cartridge, puck_fan, puck_head (43 parts): 0.000 mm3, except allowed: crush ribs on the hat (0.425, as r3), screws in their inserts (thread not drawn), the inserts' melt-in |

**M-F04 after run 2:** the plug's head was made 1.0 thick (the definition's 0.6 is under the MJF wall rule 1.0, fits.PROCESS);
re-checked alone: one valid solid each, 5.0 from the wheel's swept tip circle, 0.000 mm3 against every part, round trip ok.

**Process rules (fits.PROCESS) not met, as the definition draws them (lead to rule):** M-F02 pilot sleeve skirt wall 0.70
(CNC aluminium minimum 0.8; the definition's own fall-back U7: register dia 72.30, rim 0.70, skirt 0.80 - but the hub's rim
would then be 0.70); M-S01 flange 0.60 thick (CNC steel minimum wall 0.8; it is a turned flange, toleranced 0.60 +-0.03). The
hub's register rim is 0.80, at the minimum.

## 3. Pictures (`proto/cad/p1/review/r4_png/`, all opened and looked at)

Before (r3): `joint_before_hub_above`, `_upper_below`, `_inlet_00/20/45`, `_seam_col40`, `_section_lug`, `_section_column`.
After (r4), same views and the sections:

| Picture | What it shows (looked at) |
|---|---|
| `joint_after_inlet_00.png` | Eye level with the gap: one even dark base under the drum's edge (hub chamfer, black G1); r3 showed a pale band there. Through the seam: plain round columns |
| `joint_after_inlet_20.png` | 20 deg: drum, glass and the nut's ring under the glass; in the seam a column with its fine V line and a black plug |
| `joint_after_inlet_45.png` | 45 deg: glass only under the drum |
| `joint_after_hub_above.png` | Lower lid alone from above: three solid blocks growing out of the base ring (posts flush with the ring's face, lugs 3.0) |
| `joint_after_block_close.png` | The key block close: lug with R1.5 top edge and R1.0 corners, post, tongue with ramp and detent flank, R3.0 feet |
| `joint_after_upper_below.png` | Upper lid alone from below: four screw heads sunk in their pockets, three plunger bosses with the balls, claws in the skirt, pilot sleeve |
| `joint_after_seam_col40_30.png`, `_40.png` | Exhaust seam at a column, from outside at 30 and 40 deg: a smooth round nylon column with a V line at the joint and the stub's cone; no metal, no nut |
| `joint_after_section_lug.png` | Section at the key block's centre: lug on the foot (seat), ring beam 0.4 over the lug, thick wall 0.5 beyond its end, plunger in its boss with the ball on the track; G1 black |
| `joint_after_section_opening.png` | Section through the key block's opening (60 deg) |
| `joint_after_section_column.png` | Column: screw head 0.1 under the deck's underside, flanged sleeve, insert flush at z 17.0, V line at the joint, relief dia 5.9 |
| `joint_after_section_collar.png` | Collar: insert flush with the collar's top, hole bottom z 32.0, 1.2 of nylon under it (lobe to z 30.8); the head's r3 screw and spacer are drawn in it |
| `joint_after_section_plunger.png` | Plunger body 0.0875 over the tongue, plug on top, pilot sleeve's skirt over the register |

All parts are black, so the sections have little contrast between the hub and the drum; the shapes were read with the
grey working views (`lid_hub_nut` block close-up) and the probe rows. The inserts show grey because `part_style.py` has no
brass colour yet (5).

## 4. Where the model differs from the definition, and why

1. **Skin 1.8 against the fan wheel (brief 10.32 item 3 asks for the check).** See row J25a: the skin's underside from r 28
   to 36 is now z 25.08 to 25.00 (r3: relief flat z 25.56). The 0.3 the brief counts is from the plain 1.5 skin; against
   the r3 relief (1.2 skin) it is 0.48 to 0.56. **The lead must rule** whether the wheel's back plate keeps 0.3 at the
   worst stack (the r3 note puts the worst stack at 1.10).
2. **Crown surface.** The R3.5 foot moves the crown's end from r 30 to r 31.5. Drawn as a new arc, the LOCK arrow's
   engraving cut failed silently (a 34.7 mm3 tool piece came back as a loose solid). The crown is therefore drawn on the
   r3 arc's circle, only ended at r 31.5: the same surface as r3 (difference under 0.01 mm), and the part is one solid.
3. **Index triangle:** the block gives `r 57.0` with a 3 mm size; a 3 mm triangle centred at r 57.0 would run onto the
   R4 edge round (it starts at r 57.5). Modelled with its tip at r 57.0 pointing outward (centroid r 55.7).
4. **Hub: rounds.** R3.0 at the blocks' feet is modelled on both post flanks and on the tongue's clockwise flank (as
   rounds a dia 6 ball-nose leaves, built as swept quarter-round sections, cut flush with the base ring's face). Not on
   the tongue's counter-clockwise flank (the ramp runs out there) or on the tongue's outer end face beside the post.
   Where the ramp's flat face meets the hub top plane inside r 44.9 it leaves a small pocket at +14 deg (it is in the
   definition's mock-up the same way).
5. **Hub spanner seat (J24).** The plate does not lie on the relieved flange as section 8.3 expects: it rests at z 3.70 on
   the tops of the R3.0 rounds beside the tongues' clockwise flanks (the inner notch step stops at -11 deg, the round
   reaches about -14 deg at r 48). It lies flat (three equal seats), bears on the block flanks over its full 2.0 mm
   (z 3.70-5.70: post 1.6, lug 0.4), overlaps when turned 3 deg (42-43 mm3), and fits one way only (overlap 83-100 mm3
   at 115/125/235/245 deg). If the lead wants it on the flange: inner step from -14 deg (a one-number change).
6. **J22 heights.** The stub's cone (dia 9.4 at z 13.4) stands beyond r 55.47 below z 15.2, i.e. under the lower lip, in
   the fan chamber, where the seam is closed; the row is measured where the seam is open (z 15.20 to 17.0).
7. **J17** is measured between the blocks (150 deg): at a block the lug is 3.6 from the skirt's corner, which is the
   claw's own clearance, not the flow section the row means.
8. **Plunger BP-72 is not in `bought/fasteners.py`** (it is not a screw, washer or insert): modelled from the definition's
   data (UNCONFIRMED, U1/U2), mass 0.8 g each est.
9. **Not modelled:** RTV108 beds (sleeve flange, pilot sleeve), the marker lines, threads.
10. The r3 keys of `P` (lug_r, hooks, seat_ribs, cols, sleeve_*, seal_r ...) are NOT overridden (other modules and r3 rows
   read them); this package reads `P["r4_joint"]` only. `puck_drum.SLEEVE`, `SLEEVE_Z`, `NUT_SLOT_FLOOR` are kept as r3
   constants because `puck_checks.py` imports them.

## 5. Exact changes needed in shared files (integration engineer)

- **part_style.py:** `"G1:hub-gasket": ("hub gasket (black sheet)", <black silicone, e.g. the TPU_BLACK or a SIL_BLACK (0.10, 0.10, 0.11, 1)>)`;
  new keys `"M-F02:pilot-sleeve": ("pilot sleeve", AL_BLACK)`, `"BP-72:ball-plungers": ("ball plungers 85015A46 (3)", STEEL)`,
  `"M-F04:plunger-plugs": ("plunger plugs (3)", <black PA12>)`, `"BP-70:column-inserts"` and `"BP-70:collar-inserts": (..., <brass>)`,
  `"BP-16:column-screws": ("column screws M3 x 8 91292A112 (4)", STEEL)`. Remove `"M-F02:inlet-sleeve"` if listed.
- **checks.py:** ALLOWED pairs `("BP-16:column-screws", "BP-18:column-nuts")` and `("BP-16:collar-screws", "BP-18:collar-nuts")`
  become `("BP-16:column-screws", "BP-70:column-inserts")` "screw in its insert (thread not drawn)", `("BP-70:column-inserts", "M-T01:drum-top")`
  "heat-set insert melted in (68 mm3)", `("BP-70:collar-inserts", "M-T01:drum-top")` the same, `("BP-72:ball-plungers", "M-H01:hub")` "ball on the
  detent flank (touch)" and, for the head package, the collar screws in `BP-70:collar-inserts`. Line 436 (sponge over the well rim) is replaced by
  row J18a (pilot fit 0.05). Line 440 (`lug_z == (3.0, 4.2)`) becomes `P["r4_joint"]["lug_z"] == (5.3, 8.3)`. Line 466 GROUP: `"M-F02": ["M-F02"]`
  (no BP-42 seal ring).
- **puck_checks.py:** lines 103-117 (column clamp through a 9.0 sleeve, nut engagement) are replaced by J19-J21 of
  `r4_checks_joint.py`; line 121 and line 406 (collar nuts and nut slots) by the head package's HEAD-M21/M22 and J1 here
  (`BP-70:collar-inserts`).
- **lid_checks.py:** lines 304-318 (spanner resting on the r3 lugs) are replaced by row J24 here (or read
  `P["r4_joint"]["lug_z"]`, `["lug_r"]`, `["lug_w_deg"]` per block).
- **revision.py (r4):** changed M-H01, G1 (black, r 53.7), M-FW01, M-T01, M-F02 (renamed pilot-sleeve, turned aluminium),
  M-S01 (flanged 3.70), BP-16 (M3 x 8 SHCS 91292A112), M-X06a (stepped notches); new BP-70 (x2 sets), BP-72, M-F04;
  deleted BP-42 seal-ring, BP-18 column-nuts, BP-18 collar-nuts.
- **order.py / puck_drum, puck_top, lid drawings:** NOT done (see 7): rows M-FW01, M-F02 (now JLCCNC, turned aluminium,
  2 pieces), M-F04 (new, 6), M-X08 test block (new, not modelled), M-S01 (6), M-X06a, and the drawing specs.
- **assembly.py:** nothing; the new assembly steps are named D4a, D4b, D4c (definition 13.1) and H0 (head).

## 6. Rows of the r3 checks that r4 changes on purpose

r3 rows that measured hooks, seat ribs, the sponge seal, the 9.0 sleeve, the nuts and the spanner on 1.2 lugs (listed in
5) will fail or measure nothing on r4: they are replaced by the J rows here.

## 7. Not done

- `order.py` rows and the drawing specs of `lid_drawings.py` / `puck_drawings.py` for M-H01, M-FW01, M-T01, M-F02 (now
  JLCCNC turned aluminium, order 2), M-S01 (order 6), M-F04 (new, order 6), M-X06a; the test block M-X08 is not modelled.
- Check J16 (section at the claws by `claw_section()`, 20.58 cm2 on the definition's mock-up) is not reproduced on the model:
  the claws' sectors are the definition's own (`puck_drum.claw_features()` = the mock's `drum_features()`), so the figure
  carries over, but it was not re-measured.
- J26 / J27 are the pictures above (viewed), not automatic rows.
- The shared-file changes of section 5 (integration engineer).
- The full check run was made with the drum top as it stood before the collar change (the collar inserts were modelled while
  it ran); the collar is covered by the round trip (one valid solid), the section picture and the probe in 4.

## 8. For the lead to rule

1. **J25a:** the 1.8 skin from r 28 to 36 leaves 0.90 nominal to the wheel's back plate (r3: 1.46), -0.20 at the r3 worst
   stack. Choices (est.): (a) relieve the wheel's back plate 0.6 from r 28 to 36 (puck_fan's part); (b) shim the motor down
   0.5 with the bought shim washers (10.12 item 4) and check the hub cup; (c) skin 1.8 only from r 28 to r 31.5 (the neck's
   foot round, where the stress is) and the r3 relief beyond: clearance about 0.98 at r 28-31.5, 1.46 beyond - the skin
   stress figure of 9.6 MPa (R4_joint 3.2) would need re-checking.
2. Pilot sleeve skirt 0.70 and sleeve flange 0.60 under the CNC wall rule (section 2); plug head made 1.0 (section 2).
3. Hub spanner seats on the R3.0 rounds at z 3.70 instead of the flange (4.5): accept, or inner step from -14 deg.

## The lead's rulings on the check and the audit (30 November, 22:20 UTC)

The corrections engineer follows `proto/PROTO_BRIEF.md` section **10.37** (nine rulings on F1 to F11 and JP-1 to JP-11) and section **10.36** (where the thicker skin goes). In short: crush ribs locate the two drum halves (F1); the inside of the drum top stays as r3 over the wheel (F2); stop faces 7.5 mm2 or more (F3); plugs that grip (F4); no wall under the process rule except the two listed places (F5); hub without flakes, slits or sharp upright corners; the practice block is M-X10.

Added 22:45 UTC: brief 10.37 has a new item 10 for the check's finding F12 (the column screw heads seen from below through the glass): each pocket is closed by a black printed cap M-F05, pressed in flush.

## 9. Corrections after the independent check and the geometry audit (F-joint, 30 Nov / 1 Dec 2026)

Sources: `joint_check.md` (F1 to F12), `joint_geometry_audit.md` (JP-1 to JP-11), brief 10.36 and 10.37. Files changed:
`lid_hub_nut.py` (hub only), `puck_drum.py`, `puck_top.py`, `lid_tools.py` (`spanner()` only), `params_r4_joint.py` (block `CORR` and
the updates under it), `r4_checks_joint.py` (rows `JC-*`, J12b, J15a, J24a corrected). Work scripts and pictures:
`proto/docs/r4/check/joint_fix/`, `review/r4_png/joint_fix_*.png`. How it was checked: every module built, every part one valid solid;
`python3 r4_checks_joint.py` (full run with the sweep and the neighbours); `python3 review/r4_tools.py roundtrip lid_hub_nut puck_drum
puck_top` 19 parts 0 FAILED, plus M-X10 and M-X06a 0 FAILED (`out/r4_roundtrip_joint.txt`); geometry of the hub, pilot sleeve, drum and
drum top measured with the audit's own tool (`review/geom_tools.analyse_solid`, edges, faces, rays); pictures opened and looked at.

### 9.1 Finding -> what was done -> evidence

| Finding | What was done | Evidence (measured on the solids) |
|---|---|---|
| **F1 BLOCKER** drum halves 0.15 free sideways, 0.17 deg in twist | Each of the 4 barrel holes in M-FW01 printed dia 5.60 with 3 crush ribs (class R: 1.0 wide, 0.5 proud, tips on dia 4.60, 0.5 x 45 lead-in) from the pocket floor z 14.5 to the relief under the joint face. The screw still clamps metal only (sleeve 0.40 longer than nylon + flange, J19) | JC-F1a: rib tips r 2.295; interference per side 0.180 to 0.205 nominal on the barrel 5.00 0/-0.05; with MJF +-0.3 on the diameter 0.030 to 0.355 (still grips when printed large; the rib's tip crushes when printed small). JC-F1b: every barrel held by its ribs: free play 0.00 |
| **F2 BLOCKER** wheel 0.90 from the skin | Brief 10.36 applied: inside of M-T01 back to r3 (the 0.30 relief r 26.2-40.8, flat z 25.56, whole); the top raised 0.3 from the neck's foot (r 31.5) to r 36, out to nothing by r 38; the R3.5 foot round now rises 3.2 (it still meets the neck at z 30.35, under the collar's root round) | J25a (full run): see 9.2. JC-F2: skin 1.59 / 1.58 / 1.55 / 1.54 / 1.42 / 1.22 at r 31.5 / 33 / 35 / 36 / 37 / 38. **Stress (10.37 item 2), the check's strip model scaled by (1.80/1.54)^2: 8.9 to 16.4 MPa under 50 N at the head's top (est.), limit 12: over the limit unless the skin is held near r 43. For the lead (9.4)** |
| **F3 MAJOR** stop contact 3.0-3.6 mm2 | Lug flanks: R0.3 on the top edges (the whole top contour R0.3), R0.3 on the lower edges from r 55.2 (where the foot's top is flat) to the plan corner; the R1.5 and the 0.6 chamfer are now turned on the outer edges only (they ran round the plan corners onto the flanks). The drum's stop block reaches in to r 54.2 (was 54.6) | JC-F3: 9.4 / 9.4 / 9.4 mm2 per block (rule 7.5); 5 N m on one block: 9.4 MPa (limit 12). J6b: the stop blocks hold |
| **F4 MAJOR** plugs not held | M-F04 pin: core dia 3.4 x 1.2 with 3 crush ribs (1.0 wide) to dia 4.2, pressed into the plunger hole's threaded top (crests 3.5, M4 roots 4.0); RTV108 under the head at assembly | JC-F4: 0.35 per side into the crests, 0.10 into the roots; 3.03 mm3 pressed in (3 plugs); a pick takes it out |
| **F5a / JP-5** catches 0.60 | Catches z 7.45-8.45 (1.0 thick); legs moved out to r 39.8-40.9 for the wider rim | JC-F5a 1.00; J18f/J18g: the sleeve passes the catches and hangs on them |
| **F5b / JP-1** pilot rim 0.40 (BLOCKER by the audit's rule) | Rim r 38.7-39.5 (0.80), flange to r 39.5 | JC-F5b 0.800 |
| **JP-4** knife edges at the flats | The three flats are notches 6.6 wide to r 38.0 with R1.0 inside corners and square sides: the rim ends square | JC-JP4: 0 knife edges, 0 edges under 0.05 on M-F02 |
| **F5c** pilot skirt 0.70 | Tube to r 37.1: skirt 0.80 (10.37 item 5c allows it within 2 % of every fresh-air area) | JC-F5b 0.800; J15b annulus entry 12.18 cm2 (-1.9 % of 12.41); J15a 17.42 at r 43; J15c 12.84 |
| **F5d / JP-6** M-S01 flange 0.60 | Flange 0.80, overall 3.70 (barrel 2.90); pocket floor z 14.5; the stub keeps dia 9.4 up to z 14.2 (cone to 8.4 at z 15.1) so the nylon round the pocket floor stays 1.0 or more (hidden under the seam's lower lip) | JC-F5d 0.80; J19 0.40; J22 0 (nothing in the open seam) |
| **F5e** hub 0.73 over the spring groove at the ramp run-outs | Ramp and detent cutters cut only the tongue: never the turned body (nor the post, nor the rounds) | JC-F5e 1.04 (the r3 wall; 10.37 item 5f accepts 1.04) |
| F5f hub 1.04 between the blocks | Accepted by 10.37 item 5f (r3 wall); the definition's "1.2" is to be read 1.04 | - |
| F5g bellmouth 0.95 (r3) | Not changed: the bellmouth is drawn from params.py `bm` (r3, not this package's file); listed for integration (9.3) | - |
| **F6 / JP-2** flakes 0.05-0.22 at the lug ends | Lug built as one upper block (post top + lug) with its edges made in a fixed order; the root R1.0's top is inside a sharp flank edge: nothing sticks out | JC-JP3 (no face or edge under 0.03); walls by rays: no flake |
| **JP-3** slits 0.005-0.04, 34 slivers at the tongue ends | Tongue's clockwise flank is the post's own (16 deg blocks: -8 deg, was -10; the 2 deg carried nothing: detent -1.5 to +0.8 deg, plunger +-2.4 deg); ONE R3.0 round along each clockwise flank, its ends cylinders; tongue end ON the post's face r 51.6; rounds sunk 0.1-0.4 under the floor so they leave it at an angle | JC-JP3: shortest edge 0.034, narrowest face 0.032 (audit: 0.002 / 0.006; 45 edges and 34 faces under 0.05, now 3 and 8). Left on purpose: 6 square ends 0.3 x 0.3 of the lower flank rounds at r 55.2; 2 ends of the post's round above the ramp at r 51.6; 3 creases where a round's tail crosses the relief's kink at r 51.0 |
| **JP-9** 16 upright sharp inside corners | As JP-3 (the ramp cutter no longer notches the post; no round ends in a plane) | JC-JP9: 0 |
| **F7** stop block's wall corner sharp | R1.0 upright where each stop face meets the thick wall, z 6.3 up into the beam (added as an exact filler: OCC's fillet refused that 3-round corner); R1.0 under the beam kept | JC-F7 3 of 3; three edges of 0.017 where the filler meets the beam's underside (left) |
| F8 sleeve on the chimney when set down 1.2 off centre | Nothing to change (10.37 item 9); the cook's page says "set the upper lid down level, then turn" | - |
| F9 sleeve's rim on the nylon land | Accepted for P1 (10.37 item 6); RTV bed in the rigidity table (9.2); first-fit check for the guide: "the sleeve cannot be moved by hand after the cure" | - |
| **F10** weak rows | J15a measures the narrow place at r 43 net of every solid; J12b measures under the stop blocks and the thick wall in the openings; J24a states where the spanner rests and fails if not on the flange; new JC rows for every correction | rows in `out/r4_checks_joint.txt` |
| F11 G1 colour, insert colour | Integration (`part_style.py`, section 5 of this note) | - |
| **F12 MAJOR** a column screw head seen from below through the glass | **Not changed: for the lead (9.4)** (no ruling in 10.37; the check's fix moves the screw head 1.0 up and breaks the stub's wall rule, see 9.4) | ray test of the check not re-run |
| JP-7 MJF cracks 0.05-0.25 (lead-in, stub cone) | Not changed (minor; fused when printed) | - |
| JP-8 tiny edges in the LOCK engraving | Not changed (r3 engraving; minor) | - |
| **JP-10** stale titles | M-T01's title (inserts, not nuts; inside as r3), M-F02, M-S01, M-F04 titles and notes corrected; this note's section 1 is the first model's record (M-F04 head was 0.6 there: the model has 1.0) | - |
| **JP-11** M-X08 clash | Practice block is **M-X10** (10.37 item 8): modelled in `puck_drum.practice_block()` (variant, not in the assembly): 20 x 15 x 10, 2 x M3 insert holes 4.0 x 5.0, 2 x M2 insert holes 3.3 x 4.7, plunger hole dia 3.5 through; 2.72 g; order 2 | JC-X10; round trip 0 FAILED |
| J24 (spanner) | `lid_tools.spanner()`: inner notch steps start 15.5 deg (key) / 12.5 deg clockwise of the block centre, clear of the R3.0 rounds: the plate now lies on the relieved flange (definition 8.3) | J24a: rests at z 2.10, three seats; J24b-d pass |

### 9.2 Final numbers (measured on the solids unless marked est.)

| Quantity | Value |
|---|---|
| Masses | hub M-H01 36.4 g; lower drum M-FW01 32.0 g; drum top M-T01 28.8 g; pilot sleeve M-F02 6.7 g (turned aluminium); column sleeves M-S01 4 x 0.43 g; plugs M-F04 3 x 0.03 g; practice block M-X10 2.7 g; screws BP-16 3.8 g, inserts BP-70 2 x 1.7 g, plungers BP-72 2.4 g (est.) |
| Seat | 3 lugs 3.00 on 3 feet 3.00; seat area 138.7 mm2 for the three (was 133; the key block's is the largest; rule 3 x 40) |
| Stop | 9.4 mm2 per block (rule 7.5); 5 N m on one block 9.4 MPa (limit 12) |
| Fits | lug top to ring beam 0.40; lug end to thick wall 0.50; foot to post 0.60; boss to post 0.80; boss face to track 0.80; plunger body 0.0875 over the tongue; pilot 0.050 radial; crush ribs 0.18-0.21 per side on the barrels |
| Walls (the rule's minimum) | catches 1.00 (MJF 1.0); pilot rim and skirt 0.80 (CNC 0.8); M-S01 flange 0.80 (0.8); hub over the spring groove at the ramps 1.04 (0.8); hub: no upright sharp inside corner, narrowest face 0.032 (was 0.006) |
| Flow (fresh air) | under-deck at r 43 17.42 cm2 (named 17.15); annulus entry 12.18 (-1.9 % of 12.41, within the 2 % of 10.37 item 5c); hub annulus 12.84 (-0.4 %); skirt edge z 0.30 (shadow gap and under-skirt unchanged) |
| Drum top's skin | 1.54-1.59 from r 31.5 to 36 (inside r3, top raised 0.3); stress under 50 N at the head's top 8.9 to 16.4 MPa (est., the check's strip model scaled), limit 12 |
| Height | unchanged: 127.60 nominal; 132.50 at the worst with the design glass 3.0-3.2 (`python3 params.py`); nothing of this package above z 37.0 |
| Rigidity (10.33, 10.37 items 1 and 6; est.) | crush ribs: about 4,000 N/mm per rib at 20 C and 1,900 at 100 C (PA12 E 1,700 / 800 MPa, 1.0 x 1.2 contact, 0.5 tall), about 24,000 / 11,500 N/mm for the four columns sideways: 50 N gives 0.002 to 0.004 at the joint (the check's F1 added 0.11 to 0.30 before). The four RTV rings under the flanges (40 to 120 N/mm) are now in parallel with the ribs and do not count. The pilot's RTV bed: flat bed about 350 mm2 x 0.4 (G 0.3 to 1.0 MPa: 260 to 870 N/mm) plus the rim's 0.10 layer (about 2,300 N/mm, est.): 2,600 to 3,200 N/mm, under about 20 N at the pilot for 13 N at the head (est.) 0.006 to 0.008. So the definition's figures accepted in 10.33 (0.10 or less to 13 N, 0.17 at 20 N, 0.20 at 50 N, which include the pilot's 0.05-0.10 clearance) stand, with about 0.01 added (est.) |

Full-run rows (`out/r4_checks_joint.txt`): see 9.6.

### 9.3 Shared files (integration engineer), in addition to section 5

- `part_style.py`: `"M-X10:practice-block"` black PA12; `"M-F02:pilot-sleeve"` black aluminium (was `inlet-sleeve`); G1 black; BP-70 brass.
- `checks.py` ALLOWED: (`M-S01:column-sleeve`, `M-FW01:lower-drum`) "crush ribs grip the barrels (class R)"; (`M-F04:plunger-plugs`, `M-FW01:lower-drum`)
  "plug pin's crush ribs in the hole's threaded top". r3 rows on the sleeve 9.0 and the nut slots: replaced by J19-J21 and JC-F1.
- `revision.py` r4: M-X10 new; M-S01, M-F02, M-F04, M-H01, M-FW01, M-T01, M-X06a changed again by these corrections (drawing title blocks
  still say "release r3"/"unchanged since r2": names and issue letters are the integration's).
- F5g: the bellmouth's 0.95 place (r 26.9, z 15.8, r3 geometry from `params.py` `bm`) is not this package's file: thicken to 1.0 on the side
  away from the flow at integration if the lead wants it.
- `export.py`: the variant M-X10 (`puck_drum` derived `variants`) gets its STEP like the cartridge's tools.

### 9.4 For the lead to rule

1. **F2, the drum top's skin stress.** With 10.36 applied (inside as r3, +0.3 outside) the skin is 1.54-1.59 thick from r 31.5 to 36 (not
   1.8): the check's strip model scaled gives 8.9 to 16.4 MPa under 50 N at the head's top (est.), limit 12. Choices: (a) accept (the
   upper figure assumes the skin held only at r 61); (b) raise the outside by 0.55 instead of 0.3 (skin 1.8 again; finger room under the head
   0.55 less between r 31.5 and 36); (c) a 1.8 skin only at the neck's foot round (r 28-31.5), where the stress peaks (needs a new estimate).
2. **F12 (MAJOR, not in 10.37): a column screw head seen from below through the glass** (the check's ray test: 750 of 31,104 rays, 10-30 deg
   below the horizon along the lid's edge). Not changed. The check's fix (a black cap in the pocket's mouth, head moved 1.0 up) does not fit
   as written: with the head 1.0 higher the pocket floor goes to z 15.5, where the stub is dia 8.4 and the nylon round a dia 7.0 pocket is
   0.70 (MJF 1.0). It works if the pocket shrinks to dia 6.2 with the sleeve's flange dia 5.8 (the head dia 5.5 still bears on it):
   nylon 1.10; sleeve 2.70 long (flange 0.8, barrel 1.9); crush ribs 1.2 long; a new black MJF cap M-F05 dia 6.2 x 1.0 with crush ribs,
   flush with the deck's underside, taken out with a knife tip. Alternative without moving anything: a black cap clipped into the screw's
   hex socket standing 1.0 below the deck (z 9.2-10.2): 0.9 over the lug tops locked, 0.5 on the free turn, 0.15 with the drum 0.75 low
   (tight). Recommendation: the first. One picture (`joint_fix_below_colscrew.png`, one direction) shows no screw; the ray test was not re-run.
3. The lug's lower flank round R0.3 runs from r 55.2 (where the foot's top is flat) and stops square there: inside r 55.2 the lug's R1.0 root
   blends the underside into the post, and a round there would leave a knife edge. Accept as modelled.
4. Residual small faces on the hub (0.032 to 0.036 wide, 11 in all, listed in JC-JP3): the order file has no slit or flake; accept.
5. The hub spanner now lies on the relieved flange (definition 8.3) at z 2.10 and bears on the posts' flanks over 2.0 (z 2.1-4.1), not on
   the lugs: accept.
6. The collar inserts: `R4_head_closing.md` exists and `R4_head.md` is revision B, closed; its section 7 and brief 10.31 item 6 are what the
   model has (lobes to z 30.8, holes dia 4.0 x 5.0, 1.20 under each, 2.25 round). Nothing to look at again from this package.

### 9.5 Documents brought up to date

`PARTS_LID.md` (M-H01, G1), `PARTS_PUCK.md` (M-FW01, M-F04 new, M-X10 new, M-F02, M-S01, M-T01), `INTERFACES.md` (new section "Round r4:
twist-lock, fresh-air inlet and drum columns"), `order.py` rows M-H01, M-S01, M-FW01, M-F02 (now JLCCNC, turned aluminium, 2), M-F04 (new, 6),
M-X10 (new, 2), M-T01; drawing specs `lid_drawings.py` (M-H01, M-X06a), `puck_drawings.py` (M-S01 flanged, M-F02 new); drawings regenerated
for these four and looked at (one page each). `order.py` was not run (it writes every sheet; integration).

### 9.6 Check runs after the corrections

- Full run 1 (`r4_checks_joint.py`, sweep, keying and 45 neighbour parts): 101 rows, 2 FAILED, both answered since:
  J5 (sweep) 0.18 mm3 with the drum locked and pressed down 0.4: the definition's R1.0 under the ring beam at each stop block met the
  lug's top corner once the lug's flank edges became R0.3 (F3). The beam stands 0.40 over the lug's top, so that round is now **R0.40**
  (it ends level with the lug's top): 0.012 mm3 left at that position (the beam landing on the lug tops, as J6c intends), 0.000 locked.
  J25a: the nearest point to the wheel is the r3 key and crush ribs at the opening (r 26.2, z 25.50): 1.400, r3's own figure; the row now
  states it and the skin (r3 relief) separately.
- Quick run 2 after these two changes: 75 rows, 0 FAILED. STEP round trip of `puck_drum` re-run: 8 parts, 0 FAILED.
- **Full run 2 (after both fixes): 101 rows, 0 FAILED** (J5 sweep 0.0122 mm3 at worst; J25a 1.400 overall at the r3 opening, 1.460 over the skin).
- Keying J7/J8: set down only at 28-32 deg from locked; J10/J11: plunger 0.0875, ball 0.59 / 0.71; J6a-c controls hold; JN: 0 overlap
  with every part of the package's modules and the neighbours (allowed pairs listed in the rows).

## 10. Two late changes made by the lead (brief 10.42, 1 December 2026)

| Point | What was done | Evidence |
|---|---|---|
| 9.4 item 1, the drum top's skin stress | `params_r4_joint.py`: `neck_foot["raise"]` 0.3 -> **0.55** (outside only; inside as r3). Skin 1.84 / 1.83 / 1.80 / 1.79 at r 31.5 / 33 / 35 / 36, run-out to r 38 | Probe on the solid (150 deg): top z 27.40 at r 31.5, 27.35 at r 36, 26.78 at r 38; inside z 25.56. Row JC-F2 (limit 1.78). Stress 6.5 to 12 MPa (est.) |
| 9.4 item 2 / check F12, screw heads seen from below | Column screws BP-16 -> **92855A309** low head (head z 11.30 to 13.30); new part **M-F05 screw caps** (4 fitted, order 8): disc dia 6.6 x 1.0, three crush ribs to dia 7.4, z 10.20 to 11.20 (flush with the deck's underside) | `puck_drum.cap_solid`; rows J21 (head 1.1 under flush), JC-F12a to d (flush, 0.10 to the head, core covers head and flange, ribs 0.05 to 0.35 per side over the printing tolerance, 1.65 mm3 pressed in, 0 against screws and sleeves) |

For the integration engineer: `part_style.py` needs `M-F05:screw-caps` (black PA12); `checks.py` ALLOWED needs the pair `M-F05:screw-caps` / `M-FW01:lower-drum` (crush ribs, as the plugs) and the key size of the column screws is 2.0 mm; `revision.py`: M-F05 new. For the order engineer: `order.py` row M-F05 (JLC3DP MJF PA12 black, 8 pieces); purchase list: 92855A309 (pack of 50) for the columns, 91292A112 only for the head's collar.
