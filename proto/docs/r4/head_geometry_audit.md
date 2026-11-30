# Round r4, package "head": geometry audit of the solids

Job: G-head geometry audit, 30 November 2026. Read-only: no model file was changed.
What was audited: every part of the package's modules (`puck_head`, `harness`, `boards`) that round r4 changed or added,
built from `puck_head.py` / `params_r4_head.py` as committed in `b478afd` (working tree clean at the time; repository
head `07d64cc`). Neighbours `puck_top` (collar inserts, drum top) and `puck_fan` built for the fastener checks.
The design itself (does the latch work, is the light even) is the independent checker's job, not this one.

## How it was measured

    cd proto/cad/p1
    python3 ../../docs/r4/check/head_geo/head_geo.py build                          # r4 modules + neighbours, BREP cache
    python3 ../../docs/r4/check/head_geo/head_geo.py build --pkg <r3 copy> --tag r3   # r3 hand-off 15ff3c4 (git archive)
    python3 ../../docs/r4/check/head_geo/head_geo.py changed parts holes fasteners roundtrip sections pictures

- `head_geo.py` is the cartridge audit's script adapted (same tools as the r3 audits): `review/geom_tools.analyse_solid`
  (wall and gap by rays from 5 x 5 points on every face, knife edges under 30 deg, edges and faces under 0.05 mm, sharp
  inside corners), `geom_tools.holes` (every concave cylinder, and which part fills it), STEP written and read back.
- Process rule from `fits.PROCESS` (MJF wall 1.0 / gap 0.5; SHEET 0.5 / 1.0; CNC_STEEL 0.8 / 1.0). `FDM_PETG` and
  `FDM_TPU` are not keys of `fits.PROCESS`: I used 0.8 (two 0.4 lines) and 0.6 (r3 audit's TPU value), both (est.).
- Numbers: `proto/docs/r4/check/head_geo/out/*.json`. Pictures: `proto/docs/r4/check/head_geo/png/` (every one opened
  and looked at; five unclear close-ups were deleted and replaced by sections).
- Places are given as (r mm, angle deg counter-clockwise from +x, z mm); z is the CAD frame (head top z 54.60).

## 1. Which parts changed (git diff r3 15ff3c4 to r4, tested on the solids)

`changed.json`: symmetric-difference volume r3 against r4 for every part of the three modules.

| Module | Result |
|---|---|
| `puck_head` | Changed or new: M-G01, M-G02, M-G03 (button-cap deleted, button new), M-G05, M-G06 (light-arcs deleted, light-tray new), M-G07 (+ open variant), M-G08 new, M-G09 new, BP-56 (aerogel deleted, sponge new), BP-57 head-silicone-ring, BP-16 collar-screws, BP-59 (cap-screws and post-nuts deleted, tray-screws new), BP-71 new. Same solid, title only: M-S02, BP-52 pack. Unchanged: BP-57 floor-washers |
| `harness` | All four parts identical to r3 (0.000 mm3) |
| `boards` | M-E01 and M-E02 changed by the **boards** package (commits 55ed28f, b76d0cb; listed in `HANDOVER_boards.md`), not by the head |

Every changed `puck_head` part is in `HANDOVER_head.md` section 2, except **BP-57 head-silicone-ring** (finding HG-14).

## 2. Part by part

Smallest wall / gap: the smallest found by the rays; "-" = no pair of facing surfaces. Round trip: STEP written, read
back, every solid valid, volume and faces compared (`roundtrip.json`).

| Part | Process (wall / gap rule) | Valid | Bodies | Smallest wall | Smallest gap | Knife edges | Slivers < 0.05 (edges / faces) | Sharp inside corners (vertical) | Round trip |
|---|---|---|---|---|---|---|---|---|---|
| M-G01 head base | MJF (1.0 / 0.5) | yes | 1, **but 2 shells** (sealed hollow, HG-2) | **0.019** brow fin (HG-3); 0.40 roof (HG-1), foot lip (HG-5) | **0.049** brow; 0.15 (HG-9); 0.40 (HG-6) | 2 (1.3 deg) | 9 / 6 (HG-10) | 347 (97): not a rule for MJF | ok, 328 / 328 faces, 0.0 % |
| M-G09 latch bolt (new) | MJF | yes | 1 | 1.45 | - | 0 | 0 / 0 | 3 (0) | ok |
| M-G02 head cap | MJF | yes | 1 | **0.50** snap lips (HG-4); skins 0.80 (ruled 10.31) | 0.177 at the lip ends (sliver artefact); grip grooves 0.70 | 0 | 30 / 17 (HG-10) | 667 (166) | ok, 485 / 485, +0.00015 % |
| M-G03 button | FDM_TPU (0.6 est.) | yes | 1 | **0.30** ring (HG-7) | 7.0 | 0 | 0 / 1 | 5 (0) | ok |
| M-G06 light tray | FDM_PETG (0.8 est.) | yes | 1 | 0.40 floor strips (layers: fine); 0.57 baffles | 0.66 | 0 | 0 / 0 | 224 (138) | ok |
| M-G08 window segments (new) | FDM_PETG | yes | 3, as stated (identical) | 1.14 along the inner face's normal (faces not parallel) | - | 0 | 0 / 0 | 0 | ok |
| M-G07 USB cover | FDM_TPU | yes | 1 | **0.34** strap (HG-8) | **0.002** hairline (HG-8) | 0 | 4 / 4 | 27 (6) | ok |
| M-G07 usb-cover-open (variant) | FDM_TPU | yes | **2 loose** (HG-11) | 0.34 | 6.0 | 0 | 0 / 0 | 13 (4) | ok, +0.006 % |
| M-G05 spreader plate | SHEET (0.5 / 1.0) | yes | 1 | 0.50 = the sheet | 2.2 | 0 | 0 / 0 | 2 (laser: fine) | ok |
| BP-56 sponge disc (new) | CUT | yes | 2, as stated (cut open over the kidney slots) | 0.80 | 2.0 | 0 | 0 / 0 | - | ok |
| BP-57 head-silicone-ring | CUT | yes | 2, as stated | 0.44 | 18 | 0 | 0 / 0 | - | ok |
| M-S02 floor spacer (title only) | CNC_STEEL (0.8 / 1.0) | yes | 4, as stated | 0.90 | 3.2 | 0 | 0 / 0 | 0 (plain tube) | ok |
| BP-57 floor washers (unchanged) | CUT | yes | 4 | 0.77 | 3.2 | 0 | 0 / 0 | - | ok |
| BP-16, BP-71, BP-59 fasteners | BOUGHT | yes | 8 / 4 / 4 | catalogue solids, section 3 | | | | | ok |
| Harness (4 parts), M-E01 (530 solids), M-E02 (344) | | yes | | not re-measured (not changed by the head) | | | | | ok, 0.0 % |

**STEP round trip: 24 parts, 0 FAILED** (every solid valid after reading back; volume within 0.006 %; faces equal;
bounding boxes equal to 0.00001 mm). Sharp inside corners matter only for machined parts: the package's only machined
part is M-S02, a plain tube with none; the laser-cut plate's two square inside corners take the beam's radius.

**Text:** the package has no engraved or raised text (the "SLIDE" arrow was never drawn and is deleted by 10.38 item 4).
Nothing to read the wrong way round.

**Holes** (`holes.json`): M-G01 has 13 holes: four 3.3 insert holes (inserts and screws in them), four 5.2 floor holes
(spacers), four 8.0 screw clearances (washers and screw heads), and the **dia 2.0 release hole** at (37.0, 180, 36.5 to
38.5) with nothing in it (HG-12). M-G02: the port opening's round ends (cover in them). M-G06: four 2.3 lug holes
(screws in them). No other hole goes nowhere.

## 3. Bought parts drawn in the package (`fasteners.json`, pictures `hg_s10`, `hg_s11`)

Each solid was compared with the catalogue's solid (`bought/fasteners.py`) built at the same place (symmetric
difference), its axis with every hole it passes (vertical cylinders and cones within 0.5 mm of it), and its overlap
with every other placed part.

| Set | Catalogue | Difference to catalogue solid | Axis to its holes | Engagement / depth | Overlap with other parts |
|---|---|---|---|---|---|
| BP-16, 4 x M3 x 8 socket head + washer 3.2 x 7 x 0.5 at (30.96, 58.9 / 121.1 / 238.9 / 301.1) | 91292A112, 93475A210 | 0.000 mm3 each; tilt 0.000 deg | 0.000 to base hole 5.2, spacer bore 3.2, drum-top insert hole 4.0, collar insert | thread 3.64 in the insert 94459A130 (z 32.7 to 37.0); tip 0.66 inside the insert's far end, 1.36 above the hole's floor | only the insert's thread (8.17 mm3, by design) |
| BP-71, 4 x M2 insert at (34.93, 45 / 135 / 225 / 315), top z 50.90 | 94459A120 | 0.000 mm3 | 0.000 to the 3.3 hole | hole 4.7 deep, insert 4.0: 0.70 spare; melt-in 6.60 mm3 each (knurl in nylon, by design) | only the screw's thread |
| BP-59, 4 x M2 x 6 flat head, head top z 53.15 | 92125A052 | 0.000 mm3 | 0.000 to the tray's countersink and 2.3 hole, board hole 2.4, insert | thread 3.75 in the insert; tip 0.25 inside its far end | only the insert's thread |

All fasteners are exact catalogue parts, on their holes' axes, and none runs out of its insert into another part.

## 4. Findings

Classes: BLOCKER = invalid solid, loose body in a made part, or a wall under the process minimum on a loaded feature;
MAJOR = will not be made as drawn, or fails its function or its definition; MINOR = tidy-up. None is in the r3 solids
(r3 base and cap measured the same way: 1 shell, smallest wall 1.0, no knife edge, no sliver).

**HG-1 BLOCKER (by rule). M-G01: the bolt guide's roof ledge is 0.40 thick** (z 50.0 to 50.4) over r 36.6 to 37.35,
177 to 184 deg; MJF minimum wall 1.0. It is the bolt's outward stop: the bolt's 0.4 step bears on its inner edge
(contact about 2 mm2, est.). Load: the spring tongue's push only (under 2 N, est.), so the lead may downgrade it; but
the bolt redesign of 10.38 item 1 should give the stop 1.0 or more. Picture `hg_s7b_bolt_roof_180deg.png`.

**HG-2 MAJOR. M-G01 holds a sealed hollow of 403.5 mm3** (the solid's second shell): a box x -4.62 to +4.62,
y 29.0 to 34.5, z 38.5 to 46.44, i.e. r 29.0 to 34.5 at 90 deg, under the USB socket's shelf. Floor, back web
(y 28 to 29), cheeks, shelf (z 46.44 to 47.44) and front block close it on every side; no part sits in it. In MJF it
fills with loose powder that can never get out (about 0.2 g, est.); a printer's file check may refuse or query it, and
a viewer of the STEP finds a hidden void. Not in r3. Cure: run the front block back to the web (block from y 29.0
under the shelf), or open the floor under it. Pictures `hg_s1_void_90deg.png`, `hg_s1b_void_87deg.png`.

**HG-3 MAJOR. M-G01: a knife fin at the top of the USB opening.** The brow's 0.3 x 45 deg lead-in is cut by a flat
prism starting at y 37.44, but the band's inside is the cylinder r 37.45: a fin is left, 0.019 thick at 90 deg growing to
0.28 at x = +-4.62, 0.3 tall (z 50.95 to 51.25), 9.2 long, wedge angle 1.3 deg, at r 37.45, 84 to 96 deg. MJF cannot
make it (minimum 1.0): it prints as a ragged fringe right where the founder looks with the plug out. Cure: start the
lead-in cutter inside the band (from r 37.1) or make it a revolved cut. Picture `hg_s2_brow_90deg.png`.

**HG-4 MAJOR. M-G02: the three snap lips are 0.50 x 0.40** (r 11.6 to 12.1, z 53.2 to 53.6, 4 mm long at 100, 220,
340 deg), half the MJF minimum, and they touch nothing: the button's cone ends at r 11.6 at z 53.6, so as modelled the
lips hold no load and nothing keeps the button from being pushed up out of its seat (for the design check). Either
delete them, or make them reach over the button at 1.0 or more (they then carry load and the rule applies). At each lip
end a 0.003 mm sliver face remains (6 faces, 0.008 mm edges): that is the 0.177 "gap" of the table. Pictures
`hg_s5_cap_snap_100deg.png`, `hg_04_cap_snap_lips.png`.

**HG-5 MAJOR (by definition). M-G01: the foot's outer lip is 0.40 wide x 0.50 tall all round** (r 39.6 to 40.0,
z 38.0 to 38.5), left by the capillary groove r 38.7 to 39.6 x 0.5 that `R4_head.md` defines. MJF minimum 1.0. It is the
visible edge of the foot in the shadow line and will chip; it is not in the lifting load path (the foot under the groove
is 1.5). Lead: groove r 38.7 to 39.0 (lip 1.0), or accept. Picture `hg_s3_foot_lip_120deg.png`.

**HG-6 MAJOR. M-G01: the bolt's spring tongue stands 0.40 from the guide block** (r 33.0 to 33.4, 185 to 189 deg,
z 41.5 to 49.5); MJF minimum gap 0.5. If the slit sinters shut the tongue is fixed to the guide and the latch has no
spring. Cure: 0.6 or more. Picture `hg_s7c_tongue_187deg.png` (and `hg_s7_bolt_guide_186deg.png`).

**HG-7 MAJOR. M-G03: the button's flexing ring is 0.30 thick, not 0.45, from r 4.5 to 6.0** (z 53.80 to 54.10): the
face (top z 54.10, dia 12) is 0.15 lower than the ring's top (54.25), and the ring's underside is 53.80 everywhere
(`params_r4_head.btn_section`). The hinge zone is thinner than `btn_ring` = 0.45 says: its bending stiffness is about
0.3 times the intended (t cubed, est.) and the "sealed" membrane is two 0.15 layers. Picture `hg_s6_button_45deg.png`.

**HG-8 MAJOR. M-G07: the strap is 0.34 thick, not 0.5** (r 38.63 to 38.97, 86 to 94 deg, z 42.8 to 45.7): its inside is
flat and its outside the cylinder r 38.97, so it thins towards its edges; under the TPU rule 0.6 (est.) and under its
title "strap 4.0 x 0.5". Where it meets the stopper (r 38.8, 84 and 96 deg, z 45.85) two faces stand 0.002 apart
(hairline crack) with 0.007 sliver faces. Picture `hg_s8_cover_strap_90deg.png`.

**HG-9 MINOR. M-G01: slit 0.15 wide x 1.5 deep** at (33.9, 54 and 306 deg, z 38.5 to 40.0) between the dia 8.0 screw
clearance and the key root (r 34.0); also 0.23 at (34.0, 53/126/233/306, 39.75). Under the MJF gap 0.5: it will fuse
shut, which harms nothing. Cure: run the clearance to r 33.5 or into the key. Picture `hg_s4_key_gap_306deg.png`.

**HG-10 MINOR. Slivers under 0.05 mm** (modelling left-overs; they print as nothing but make faces other CAD flags):
M-G01 rim-wall step at (36.4, 29.2, 38.5 to 44.5): cylinder face 0.034 wide, plane 0.013; brow corner (37.9, 97, 50.95)
0.010; guide (35.85, 175.8, 40.3) 0.049. M-G02: the lofted pocket ends at (38.45, 60.1, 49.5) and (39.2, 311.1, 40.75 and
49.5), 0.007 wide, four of each. Picture `hg_06_base_cheek_sliver.png`.

**HG-11 MAJOR. M-G07 usb-cover-open is two loose bodies** (the anchor flange and the stopper, the strap not joining
them). It is not a made part (order 0), but `export.py` writes every variant as its own STEP and the open-port pictures
use it: a floating cover is the kind of fault the founder has seen before. Picture `hg_08_cover_open_bodies.png`.

**HG-12 MINOR. The dia 2.0 release hole in the foot** (37.0, 180, z 36.5 to 38.5) leads to a tab that cannot release
the bolt (HEAD-M12c). Ruled deleted (10.38 item 1): check after the fix that it is gone and that the new dia 2.0 hole in
the cap's wall meets the bolt's tip on its axis.

**HG-13 MINOR. FDM_PETG and FDM_TPU are not keys of `fits.PROCESS`**, so four parts (M-G03, M-G06, M-G07, M-G08) have
no process rule; the walls above were held against 0.8 / 0.6 (est.). The tray's baffles are 0.57 (one and a half 0.4
lines: the slicer prints one wide line, est.). For the integration engineer: add the two keys.

**HG-14 MINOR. BP-57 head-silicone-ring changed without a row in the hand-over's part table** (lost 56.2 mm3 at r 31.8
to 36.8, z 38.5 to 39.0: dia 72.4 and the cut at the guide; mentioned only in sections 3 and 4 item 8) and it is missing
from the `revision.py` list of section 5.

**HG-15 MINOR. Part numbers BP-59 and BP-16 name different screws:** BP-59 is the head's M2 x 6 flat head 92125A052 and
also the fan's motor, cup and clamp screws (M2 x 3 / x 4); BP-16 is the head's M3 x 8 91292A112 and also the fan
board's M3 x 5 button heads. One number per bought part is needed for the purchase list (integration).

## 5. For the lead

1. HG-1: accept a 0.40 stop ledge loaded by the spring only, or require 1.0 in the bolt redesign of 10.38.
2. HG-5: keep the 0.4 foot lip of the defined groove, or narrow the groove so the lip is 1.0.
3. HG-4: delete the snap lips, or make them hold the button at 1.0 (then the design check decides what keeps the button in).
4. The corrections engineer (F-head) should also fix HG-2, HG-3, HG-6, HG-7, HG-8, HG-11; HG-13 and HG-15 go to integration.
5. After F-head's changes this audit can be re-run in about 5 minutes with the commands at the top (cache in
   `$HEAD_GEO_CACHE`); the sections and pictures are listed in `sections.json` and `pics.json`.
