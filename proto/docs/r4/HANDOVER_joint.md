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
