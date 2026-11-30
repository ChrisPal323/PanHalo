# Joint package, round r4: geometry audit of the solids

**30 November 2026. Job: G-joint geometry audit.** Scope: every part that the work package "twist-lock, fresh-air inlet and
drum columns" (modules `lid_hub_nut`, `puck_drum`, `puck_top`, `lid_tools.spanner`) changed or added in r4, as committed at
`dd6f721`. I looked at the solids only; another engineer checks the design itself. **This audit changed no model file.**

How it was done: the measuring tools of the r3 audits (`proto/cad/p1/review/geom_tools.py`: `analyse_solid`, `holes`,
`section_png`; the reach test of `review/audit_geometry.run_access`; the text test of `audit_geometry.run_text`), the limits of
`fits.PROCESS`, the catalogue `bought/fasteners.py`, and the pictures of `review/r4_tools.py`. Every number was measured on
the solids the modules build, and on the same solids written to STEP and read back. The r3 parts were built from the r3
hand-off (`git archive 15ff3c4`) for the comparison. Scripts, numbers and pictures: `proto/docs/r4/check/joint_geo/`. Re-run:

    cd proto/cad/p1
    python3 ../../docs/r4/check/joint_geo/joint_geo.py build                          # r4 package + neighbours
    python3 ../../docs/r4/check/joint_geo/joint_geo.py build --pkg <r3 copy> --tag r3   # r3 hand-off, same modules
    python3 ../../docs/r4/check/joint_geo/joint_geo.py changed parts holes fasteners access text roundtrip sections pictures

(parts are kept as BREP in `$JOINT_GEO_CACHE`; STEP files of the round trip go there too and are not in git.)
Places are (r mm from the lid's axis, angle deg, z mm; z 0 = glass top at r 46). Blocks of the hub at 90 (key), 205, 330 deg.

## Plain summary (for the founder)

- **Every changed part is one clean solid** (the sets of screws, inserts, plungers, plugs and sleeves are the stated number of
  identical loose pieces). Nothing floats, nothing is a second body. The STEP files read back valid, with the same faces and
  volume.
- **The LOCK text on the drum top reads the right way** from the cook's side, upright, left to right, with the arrow under it
  pointing clockwise (the locking turn). The index triangle is cut cleanly. 1.02 mm of nylon is left under the letters.
- **The screws and inserts are the exact catalogue parts and sit exactly on their holes** (offset 0.000 mm). The drum's four
  screws reach the full 4.3 mm of their inserts and stop level with the insert's end; the head's four collar screws reach 3.64
  mm into the collar inserts and stop 1.36 mm above the hole's floor.
- **One blocker by the rule of this audit:** the pilot sleeve M-F02 has a rim only **0.40 mm** thick (aluminium rule 0.8) and
  that rim is what holds the drum sideways on the sleeve (JP-1).
- **Five major faults:** thin flakes of metal (0.05 mm) left where the hub's lug root rounding runs past the lug's rounded ends,
  at all six lug ends (JP-2); slits 0.005 mm wide and slivers at the hub's tongue ends (JP-3); knife edges where the pilot
  sleeve's flats cut its rim (JP-4); the drum's three catches are 0.60 mm thick (printing rule 1.0) (JP-5); the column sleeve's
  flange 0.60 (steel rule 0.8, already for the lead) (JP-6).
- Five minor points (cracks that the printer closes, tiny edges, sharp inside corners on the hub, stale part text, a part-number
  clash).

## 1. Which parts changed: the hand-over's list against the solids and `git diff`

`git diff 15ff3c4 dd6f721`: `lid_hub_nut.py` +261 lines, `puck_drum.py` +315, `puck_top.py` +127, `lid_tools.py` +153 (the
spanner and, from the cartridge package, M-X01, M-X02c, M-X08, M-X09), `params_r4_joint.py` and `r4_checks_joint.py` new.
Each part of the four modules was built at r3 and at r4 and compared solid against solid (volume of the symmetric difference,
faces, title): `out/changed.json`.

| Part | Hand-over (HANDOVER_joint 1) | Found (r3 -> r4) | Agrees |
|---|---|---|---|
| M-H01 hub | changed | 3,590 mm3 differ, faces 169 -> 340 | yes |
| G1 hub gasket | changed (black, r 53.7) | 146 mm3, 1,837 -> 1,691 mm3 | yes |
| M-FW01 lower drum | changed | 7,645 mm3, faces 126 -> 202 | yes |
| M-F02 | renamed pilot-sleeve, turned aluminium | inlet-sleeve deleted, pilot-sleeve new | yes |
| M-T01 drum top | changed | 55,449 mm3, faces 293 -> 241 | yes |
| M-S01 column sleeve | changed (flanged 3.70) | 281 mm3, 417 -> 207 mm3 | yes |
| BP-16 column screws | M3 x 8 SHCS 91292A112 | 426 mm3, title changed | yes |
| M-X06a hub spanner | stepped notches | 511 mm3 | yes |
| BP-70 x 2, BP-72, M-F04 | new | new | yes |
| BP-42 seal-ring, BP-18 x 2 | deleted | deleted | yes |
| M-H02, S7, G2, G6, BP-50(lid), M-F01, BP-57, BP-42 pads | not listed | **0.000 mm3**, same faces, same text | yes |

**No part of the package changed without being listed.** The other `lid_tools` changes belong to the cartridge package.

## 2. One row per part

Rules (`fits.PROCESS`): MJF wall 1.0, smallest slot 0.5; CNC_AL and CNC_STEEL wall 0.8, slot 1.0, inside corners R0.5 or more
where a cutter makes them. Wall and gap: rays along the inward / outward normal from a 5 x 5 grid on every face (the r3
method). Knife: convex edge sharper than 30 deg. Sliver: edge shorter or face narrower than 0.05. Sharp inside: concave edge
without radius (vertical = a cutter cannot make it; counted for machined parts only).

| Part | Process | Valid | Bodies (shells) | Smallest wall (rule) | Smallest gap (rule) | Knife | Slivers e / f | Sharp inside (vertical) | STEP round trip |
|---|---|---|---|---|---|---|---|---|---|
| **M-H01** hub | CNC_AL | yes | 1 (1) | **0.05** lug-root flake, (54.96, 101, 5.35) (0.8) JP-2; 0.80 register rim | **0.005** slit at the tongue end, (51.66, 216, 1.03) JP-3 | 0 | **45 / 34** JP-3 | 206 (**16**) JP-9 | RT |
| G1 hub gasket | CUT | yes | 1 (1) | 1.6 sheet | - | 0 | 0 / 0 | 0 | RT |
| **M-FW01** lower drum | MJF | yes | 1 (1) | **0.60** the three catches, (38.5-39.2, 60/180/300, 7.85-8.45) (1.0) JP-5 | **0.048** (59.23, 78, 5.03) JP-7; 0.075 (55.8, 125, 13.7) | 0 | 0 / 0 | 167 (33; printed, no cutter) | RT |
| **M-F02** pilot sleeve | CNC_AL | yes | 1 (1) | **0.40** rim r 38.7-39.1, z 9.5-10.1 (0.8) JP-1; 0.70 skirt | none inside 20 | **6** at 10.9 deg JP-4 | 0 / 0 | 6 (0) | RT |
| M-T01 drum top | MJF | yes | 1 (1) | 1.00 crush ribs (26.0, 0/120/240 +-1, 25.8-26.8), at the rule | 0.80 between LOCK strokes (0.5) | 0 | **5** / 0 JP-8 | 165 (printed) | RT |
| M-F04 plugs (3 loose) | MJF | 3 x yes | 3 (1 each) | 1.00 head, at the rule | - | 0 | 0 / 0 | 3 (0) | RT |
| M-S01 sleeves (4 loose) | CNC_STEEL | 4 x yes | 4 (1 each) | **0.60** flange (0.8) JP-6 | 3.20 bore | 0 | 0 / 0 | 4 (0) | RT |
| M-X06a hub spanner | SHEET | yes | 1 (1) | 2.0 plate | 6.0 | 0 | 0 / 0 | 14 (laser cut: fine) | RT |
| BP-16 screws, BP-70 inserts (2 sets), BP-72 plungers | BOUGHT | 4, 4, 4, 3 x yes | as stated | catalogue solids (section 4) | | | | | RT |

RT: see section 5. Numbers: `check/joint_geo/out/parts.json`, `parts_run.txt`.

## 3. Holes, text, loose bodies, cut-off features

- **Holes** (`out/holes.json`, concave cylinders up to dia 16 and what sits in each): M-FW01: 3 plunger holes dia 3.5 (plunger + plug in each), 4 pockets dia 7.0, holes
  dia 5.3 and reliefs dia 5.9 (sleeve + screw in each); M-S01: 4 bores dia 3.2 (a screw in each); M-F02, M-F04: none. M-H01:
  only the 24 round ends (dia 3.0) of the six fresh-air windows in the well (r 38.1 / 40.5): air passes, nothing is meant to
  sit there, unchanged from r3. The R1.0 corner at (58.1, 100/212/337 deg, z 7.7) of M-FW01 holds the lug's end when locked.
  M-T01: 4 insert holes dia 4.0 x 5.0 in the columns and 4 in the collar (insert + screw in each); behind each column insert a dia 3.4 x 1.5 blind relief (z 22.0-23.5) that stays empty: room for the screw tip (2.2 short of its end) and the melt, as the definition draws it, closed inside the column; the round stroke ends of LOCK (dia 0.8) and the triangle's corners (dia 0.6) are engravings, not holes; two concave faces dia 7.4 inside the neck (r 27.5 at 0 and 180 deg) are the neck's r3 shape (not looked at further). **Holes that go nowhere: 0.**
- **Text** (`out/text.json`, `png/jg_09_lock_from_cook.png`): the engraved LOCK at 270 deg has four letter floors, left to right
  for the cook (+x) at 261.1, 267.3, 272.5, 277.7 deg; the floor with two wires (the O) is second; the L's area centre lies
  0.39 left of and 0.47 below its box centre: **upright, not turned, not mirrored**. Depth 0.48 under the crown, **1.02 left**
  under every floor (MJF 1.0: at the rule). Strokes 0.8, lands 0.8 or more (rays). The arrow is one floor (shaft and head); its
  area centre lies at 268.95 deg, on the clockwise side of the shaft's middle (270): the head points clockwise. Index triangle
  at 60.0 deg, r 55.3 (centroid), depth 0.41, 1.09 left under it (`png/jg_10_index_mark.png`).
- **Loose bodies:** none. Every made part is one solid with one shell; the sets are the stated number of identical pieces.
- **Cut-off or mid-air features:** the hub's lug-root rounding ends in mid-air past each lug end (JP-2). Nothing else found.

## 4. The bought fasteners (`out/fasteners.json`)

| Item | Measured (every piece the same) | Limit |
|---|---|---|
| BP-16 column screws, 4 x | solid against `fasteners.solid("91292A112")` at its place: **0.000 mm3** difference; tilt 0.000 deg; axis on the drum's pocket dia 7.0, hole dia 5.3, sleeve bore 3.2, insert hole 4.0: **0.000 mm** each; head z 10.30-13.30 in the pocket (z 10.50-14.30), bearing on the sleeve flange at 13.30; thread engaged **4.30** = the whole insert (z 17.0-21.3); tip z 21.30, level with the insert's end, 0.70 short of the hole's end (22.0) and 2.20 short of the dia 3.4 extension's end (23.5); common volume only with its insert (9.70 mm3: thread not drawn) | 0.05; engagement 4.3 |
| BP-70 column inserts, 4 x | against `fasteners.insert_solid("94459A130", up)`: 0.000 mm3; axis on the dia 4.0 hole: 0.000; z 17.0-21.3 in a hole 17.0-22.0 (5.0 deep, 0.7 spare); melt-in 17.07 mm3 each (modelled knurl in nylon) | |
| BP-70 collar inserts, 4 x | 0.000 mm3; axis 0.000; flush at z 37.0, body to 32.7 in a hole 37.0-32.0 (0.7 spare), lobe bottom z 30.8 | |
| Head's collar screws (puck_head `BP-16:collar-screws`, 91292A112) | axis on the collar insert: 0.000; engaged **3.64** of 4.3; tip z 33.36: 0.66 above the insert's end, **1.36 above the hole's floor**, 0.000 mm3 in the drum top | does not run out |
| BP-72 plungers, 3 x (not in the catalogue: not a screw, washer or insert; McMaster 85015A46 data UNCONFIRMED) | body axis on the boss hole dia 3.5 (z 4.5-14.3): 0.000; body z 3.58 (ball) to 12.79; thread in nylon 24.17 mm3 each (M4 body in the dia 3.5 hole, intended); 0.51 under the plug's pin | |

Titles and materials name the McMaster number on every set. Overlaps found only with the tools of `lid_tools` (the pleating
press drawn at the lid's place, not part of the assembly): not a fault of this package.

## 5. STEP round trip (`out/roundtrip.json`)

All 33 parts of the four modules written to STEP and read back (`review/r4_tools.roundtrip` method; `out/roundtrip.json`,
`roundtrip_access_run.txt`): **0 FAILED**; every solid valid; the same number of solids and faces; bounding boxes equal
(0.00000). Volumes equal within 0.00002 %, except **M-T01: 29,009.92 -> 28,994.64 mm3 (-0.053 %)**, inside the round's
0.2 % limit. Looked at: the read-back solid and the model cut each other to **0.000 mm3 both ways**, and only one face's area
differs (977.57 -> 975.93 mm2, the crowned skin with the engravings): the difference is in the property integration of that
face, not in the shape (est.). STEP sizes and the release export with names and colours were not checked (integration step).

**Reach** (`out/access.json`, machined parts, the r3 method): M-F02 and M-S01: 0 points no cutter reaches. M-H01: 31 points:
the spring groove under the flange (r 42.9, z 0.8-1.2, as r3 finding G-19, unchanged) and **new: 9 points on the R3.0 rounds
at r 51.7, z 2.9-3.6** beside each tongue end (97-99, 209-212, 334-337 deg), boxed in by the post above, the tongue and the
other flank (part of JP-3).

## 6. Findings

| No. | Class | Part | What (measured) | Place (r, angle, z) | Picture |
|---|---|---|---|---|---|
| JP-1 | **BLOCKER** (rule: wall under the process minimum on a loaded feature) | M-F02 pilot sleeve | **Rim 0.40 thick** (r 38.7 to 39.1, 0.6 tall), CNC_AL rule 0.8. It stands round the drum's land, 0.10 from the land's face (r 38.6, measured by radial rays at 60, 90, 150 deg); outside it is free except at the three catches (0.2): it is the sleeve's only radial seat in the drum, so the sideways push on the head (50 N, brief 10.17) passes through it. **Not in the hand-over's list** of rule breaks (that list has the skirt 0.70 only). | r 38.7-39.1, z 9.5-10.1, all round except the three flats | `jg_s3_pilot_60deg.png`, `jg_s4_pilot_0deg.png` |
| JP-2 | MAJOR | M-H01 hub | **Flakes 0.05 to 0.22 thick:** the R1.0 root rounding under each lug runs on past the lug's R1.0 rounded end corners and ends as a free ledge at the lug's underside level (z 5.30 to 5.35, r 54.0 to 55.0). No cutter leaves it; it is the "cut-off feature" class. Six places, both ends of every lug. Not loaded. No overlap with the drum (row JN of the joint checks). | r 54.0-55.0, z 5.30-5.35, at 79, 101, 197, 213, 322, 338 deg | `jg_s1_hub_101deg.png`, `jg_01_hub_lug_flake.png`, `jg_02_..._below.png` |
| JP-3 | MAJOR | M-H01 hub | **Slits and slivers where the tongue ends meet the post feet and the R3.0 rounds:** gap 0.005 (slit) at 104, 216, 341 deg and 0.038 at 195, 320 deg; 34 sliver faces 0.006 to 0.047 wide (smallest 0.002 mm2 at r 51.6, z 3.78); 45 edges 0.010 to 0.05 long. A cutter cannot make a 0.005 slit; the drawing would show a line nobody can machine (the r3 class G-15). | r 51.6-51.7, z 1.0-1.3 and 3.7-3.8, at the blocks' +11 to +14 deg and -10 deg sides | `jg_03_hub_tongue_crack.png`, `jg_04_hub_crack_320.png`, `jg_s2_hub_216deg.png` |
| JP-4 | MAJOR | M-F02 pilot sleeve | **Six knife edges 10.9 deg, 0.63 long:** each flat (to r 38.0) cuts through the 0.40 rim and leaves a feather edge where it meets the rim's inner face. In aluminium it burrs and bends. | r 38.7, z 9.5-10.1, at 11, 109, 131, 229, 251, 349 deg | `jg_05_pilot_rim_knife.png`, `jg_s4_pilot_0deg.png` |
| JP-5 | MAJOR | M-FW01 lower drum | **The three catches are 0.60 thick** (z 7.85 to 8.45), MJF rule 1.0. They hold the pilot sleeve when the drum is lifted. **Not in the hand-over's list.** | r 38.3-40.4, z 7.85-8.45, at 58-62, 178-182, 298-302 deg | `jg_06_drum_catch.png`, `jg_s3_pilot_60deg.png` |
| JP-6 | MAJOR (known) | M-S01 column sleeve | Flange 0.60 thick (CNC_STEEL 0.8); the hand-over gives it to the lead (turned flange 0.60 +-0.03). The screw head bears on it. | flange z 13.30-13.90, r 2.5-3.3 about each column (40, 125, 225, 310 deg, r 51.2) | `jg_s5_column_40deg.png` |
| JP-7 | MINOR | M-FW01 lower drum | Cracks MJF fuses (rule 0.5): 0.048 at the key opening's thick-wall lead-in (one place) and 0.066 at 189, 314 deg; 0.075 to 0.25 between each column stub's cone and the wall at 125, 226, 309 deg. Harmless once fused; they show as lines in the STEP. | (59.2, 78, 5.0); (59.35, 189/314, 4.9); (55.6-55.8, 125/226/309, 13.7-14.3) | `jg_07_drum_crack_78.png`, `jg_08_drum_stub_cone.png` |
| JP-8 | MINOR | M-T01 drum top | 5 edges under 0.05: 0.0005, 0.004, 0.021, 0.021 in the LOCK engraving and 0.004 at r 28.0, 38 and 218 deg, z 30.35 (where the 1.8 skin's start meets the neck foot). No sliver face. | (46.9, 270.7, 26.67), (45.4, 273.8), (44.1, 266.3), (48.0, 260.5), (28.0, 38/218, 30.35) | `jg_09_lock_from_cook.png`, `jg_11_neck_r28_edge.png` |
| JP-9 | MINOR | M-H01 hub | 16 vertical sharp inside corners (cusps 357.5 deg at r 51.65; 268 to 273 deg at r 44.2, 44.9, 51.6, 51.7), where a cutter leaves R0.5 or more. The R3.0 rounds cover the block feet; these are at the tongue ends and the relief's start. | r 44.2-51.7, z 1.1-4.0, at 79, 105, 195, 220, 320, 333, 341, 345 deg | `jg_03`, `jg_04` |
| JP-10 | MINOR | M-T01, hand-over | **Stale text:** M-T01's title still says "collar ... lobes that hold the 4 head-floor nuts in closed slots" and "0.30 relief ... r 26.2-40.8, flat z 25.56": the nuts are gone (inserts) and the relief now starts at r 36.6. HANDOVER_joint section 1 "New parts" still gives M-F04's head as 0.6 (the model has 1.0). | - | - |
| JP-11 | MINOR | numbering | The hand-over names the joint's test block "M-X08 (not modelled)"; `lid_tools.py` already uses **M-X08 for the cartridge's lip template**. One of them needs a new number. | - | - |

## 7. Pictures (`proto/docs/r4/check/joint_geo/png/`, each opened and looked at)

| Picture | What I saw |
|---|---|
| `jg_s1_hub_101deg` | Section at a lug end: the lug (rounded corner), and below it a ledge 1 mm wide and 0.05 thick sticking out of the post at z 5.3 (JP-2); the drum's foot 0.2 below its end |
| `jg_01`, `jg_02` hub lug flake | From outside and below: the quarter-round root continues past the lug's rounded end and stops as a flat ledge in the air |
| `jg_03`, `jg_04`, `jg_s2` | Tongue end against the post foot: the R3.0 round, the tongue's end face and a hairline slit beside it (JP-3) |
| `jg_s3`, `jg_s4`, `jg_05` pilot sleeve | The rim 0.4 x 0.6 standing in the drum's groove (60 deg); at 0 deg the flat has removed the rim; from above, the flat's run-out on the rim (JP-1, JP-4) |
| `jg_06` | The catch (grey) under the sleeve's flange (blue), a thin plate (JP-5) |
| `jg_07`, `jg_08` | Drum cracks at the lead-in and at the stub cone (JP-7) |
| `jg_09` | LOCK reads left to right, upright, from the cook's side; arrow under it, head on the left = clockwise. The dotted lines in the O and C are the renderer's face seams, not gaps (no sliver face found there) |
| `jg_10` | Index triangle cut cleanly in the crown, tip outward |
| `jg_11` | The neck foot at r 28: the 0.004 edge is too small to see; no step |
| `jg_s5`, `jg_s6` | Column: screw head in the pocket on the sleeve flange, insert flush at z 17.0. Collar: insert flush at z 37.0, 1.2 of nylon under the hole |

## 8. Not checked here, and for the lead

- The design itself (loads, sweep, flow, height): the design check's job. The J25a clearance to the wheel is not geometry.
- Rule on **JP-1** (rim 0.40: make it 0.8, e.g. r 38.7-39.5 if the drum's groove wall moves out 0.4, or seat the sleeve
  radially on its tube instead and let the rim be cosmetic) and **JP-5** (catches 1.0 thick: lower face to z 7.45, check the
  sleeve's fitting); **JP-2, JP-3, JP-4** are modelling fixes for the joint engineer (trim the root rounding with the lug's
  corner rounds; run the tongue's end into the post or stop it 1.0 short; break the flats' run-out with a 0.3 radius or end
  the flats before the rim); JP-6 is already in the hand-over.
- Release export (`export.py`, names and colours) not run; drawings of M-H01, M-FW01, M-F02, M-T01 not yet made (hand-over 7).
