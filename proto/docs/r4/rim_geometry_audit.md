# Rim, round r4: geometry audit of the solids

**30 November 2026. Job: G-rim geometry audit.** Scope: every part that the work package "rim" (modules `lid_rim`, `lid_glass`)
changed or added in r4, as committed at `d8fbf31`. I looked at the solids only; another engineer checks the design itself.
**This audit changed no model file.**

How it was done: the same measuring tools as the r3 audits (`proto/cad/p1/review/geom_tools.py`: `analyse_solid`, `holes`,
`section_png`; the reach test of `review/audit_geometry.py`; the pictures of `review/r4_tools.py`), the limits of `fits.PROCESS`,
and the catalogue `bought/fasteners.py`. Every number below was measured on the solids that `lid_rim.build()` makes, and on the
same solids written to STEP and read back. Scripts, numbers and pictures: `proto/docs/r4/check/rim_geo/`. Re-run (about 4 min):

    cd proto/cad/p1
    python3 ../../docs/r4/check/rim_geo/rim_geo.py build parts fine holes screws access faces roundtrip pictures
    python3 ../../docs/r4/check/rim_geo/rim_edges.py

(`build` keeps the parts as BREP files in `$RIM_GEO_CACHE`, default `/tmp/rim_geo_cache`; the STEP files of the round trip go
there too and are not in git.) Estimates are marked (est.); what nobody has confirmed is marked UNCONFIRMED.

## Plain summary (for the founder)

- **No blocker and no major fault.** The two new aluminium rings are each one clean solid. No loose piece, no wall thinner than
  the machining rule (0.8 mm), no knife edge, no sliver, no hole that goes nowhere, no feature cut off in mid-air.
- **The top ring's upper face is one plain surface.** 34,560 test rays from above all land on it at the same height: no hole,
  no mark, no trace of the twelve blind holes. There is no text on any rim part.
- **The twelve screws are the exact bought part** (McMaster-Carr 92125A128, M3 x 8 flat head), each on the axis of its hole,
  countersink and thread (offset 0.000 mm), head 0.2 mm under the surface, tip 1.0 mm short of the end of the thread.
- **The STEP files read back valid,** with the same faces and the same volume (largest difference 0.0004 %).
- Three small points (MINOR): the boss wall round each thread is exactly at the 0.8 mm limit in the worst tolerance case;
  24 small inside edges of the seat ring are left sharp (a "deburr" note covers them); one check row reports a land 0.05 mm
  wider than the solid has.

## 1. Which parts changed: the hand-over's list against `git diff`

`git diff 15ff3c4 HEAD` (r3 release to now) over the package: `lid_rim.py` changed (+235 / -28 lines), `params_r4_rim.py` is new,
`lid_glass.py` is **unchanged**. The four keys that `params_r4_rim.OVERRIDE` changes (`boss_r`, `top_hole_pcd`, `rim_screw`,
`rim_web_min`) are read by no other part-building module (searched: only `lid_checks.py` rows and `params.py` use them);
`lid_tools.py` (templates) does not read the rim. `build_soft()` and `build_tube()` changed only in their text (S1: title,
material, assembly step L7c), not in any size.

| Part | Hand-over (HANDOVER_rim.md 2) | Found | Agrees |
|---|---|---|---|
| M-D02 seat ring | changed | new pads, bays, stop webs, countersinks, holes; r3 threads gone | yes |
| M-D05 top ring | changed | bosses, blind holes; countersinks gone | yes |
| BP-17 rim screws | changed (92125A128 from below) | 12 catalogue solids from below | yes |
| S1 pan silicone | same solid, new text | same solid (same code and sizes; row RIM-K1: difference 0) | yes |
| S2, S3, S2b, M-D01 glass | unchanged | unchanged | yes |

**No part changed without being listed. No new part.**

## 2. One row per part

Rules (`fits.PROCESS`): CNC_AL smallest wall 0.8, smallest gap inside one part 1.0, inside corners R0.5 or more where a cutter
must make them; CUT parts have no holes. Wall and gap: rays from a 12 x 12 grid on every face (75,076 samples on M-D02, 31,120 on
M-D05; the 5 x 5 grid of the r3 audits gave the same places). Knife: convex edge sharper than 30 deg. Sliver: edge shorter or
face narrower than 0.05. Sharp inside: concave edge without a radius (vertical ones are the ones a cutter cannot make).

| Part | Valid | Bodies (shells) | Smallest wall (rule) | Smallest gap (rule) | Knife | Slivers e / f | Sharp inside (vertical) | STEP round trip |
|---|---|---|---|---|---|---|---|---|
| **M-D02** seat ring r4 | yes | 1 (1) | **1.11** outer lip, r 163.3, z -71.6, all round (0.8) | **3.00** breather slot, r 151.0, z -61.6, 30k deg (1.0) | 0 | 0 / 0 | 24 (0): the breather slots' floor edges, as r3 | valid, 395 -> 395 faces, 68,579.48 -> 68,579.20 mm3 (-0.0004 %) |
| M-D02 r3 (reference) | yes | 1 | 1.12 same place | 2.50 (tap drill) | 0 | 0 / 0 | 24 (0) | - |
| **M-D05** top ring r4 | yes | 1 (1) | **1.15** boss wall round the dia 2.5 tap drill, r 145.75 / 150.55, each screw angle, z -68.3 to -61.8 (0.8) (GR-1) | **2.50** the tap drill (1.0) | 0 | 0 / 0 | 12 (0): drill point to bore, a drill makes it | valid, 200 -> 200 faces, 25,460.36 mm3 equal |
| M-D05 r3 (reference) | yes | 1 | 1.82 | 3.40 | 0 | 0 / 0 | 0 | - |
| **BP-17** rim screws | 12 / 12 | 12 loose (1 each) | bought: catalogue solid (section 4) | - | - | - | - | 12 / 12 valid, 156 -> 156 faces, 850.89 mm3 equal |
| S1 pan silicone | yes | 1 (1) | sheet 2.0 | no hole | 0 | 0 / 0 | 0 | valid, 4 faces, equal |
| S2 seat gasket | yes | 1 (1) | sheet 1.6 | no hole | 0 | 0 / 0 | 0 | valid, 4 faces, equal |
| S3 edge tube | yes | 1 (1) | tube | - | 0 | 0 / 0 | 0 | valid, 6 faces, -0.00002 % |
| M-D01 glass (unchanged) | yes | 1 (1) | 3.0 | - | 0 | 0 / 0 | 0 | valid, 4 faces, equal |

M-D02's STEP volume differs by 0.28 mm3 while every face's area agrees within 0.002 mm2 and the total surface within 0.001 mm2:
the difference is in the volume integration, not in the shape (est.).

Places are given as r (mm from the lid's axis), angle (deg, screws at 15 + 30k), z (mm, the pan-rim seat plane at -73.0).
Numbers: `check/rim_geo/out/parts.json`, `fine.json`, `roundtrip.json`.

Face types of every rim part: only planes, cylinders, cones and tori (no B-spline or other free-form faces, which engraved or
raised letters would bring). Each solid has one shell: no hidden void (`out/faces.json`).

## 3. The new features, measured on the solids

| Feature | Measured | How | Picture |
|---|---|---|---|
| Stop web (M-D02) | top flat 1.80 wide at mid-channel (r 148.15), 3.5 / 3.7 at the walls; full height to z -61.32; round ends R2.65 tangent to both walls | rays from above every 0.005 mm | `rg_03_stop_web.png` |
| Bay and pad | pad top z -68.55 (1.25 over the channel floor); bay floor radius R0.5; bay round end on the stop web's face; pad steps into the pocket 4.0 mm counter-clockwise of each screw axis | planar cut along the screw circle | `rg_01_bay_above.png`, `rg_05_tangent_section.png` |
| 0.5 x 45 bay break into the 0.2 pocket break | runs out over about 1.7 mm (est. from the round end's geometry) past the bay's end; no step, no sliver (smallest edge and face over 0.05) | looked at; edge and face sizes | `rg_02_break_runout.png` |
| Hard-stop lands (top of the walls, where the top ring sits) | beside each bay: gland wall **0.50** (r 144.50 to 145.00), outer wall **0.40** (r 151.30 to 151.70); between the screws 0.80 / 0.70 | rays from above every 0.005 mm at -1.1, 0, 2 and 4 mm from each screw | `rg_04_section_screw.png` (GR-3) |
| Countersink (M-D02, from below) | 90 deg, dia 6.8 at z -71.0, axis on the screw (0.000); plain dia 3.4 hole 0.75 long above it, open into the bay | cone and cylinder axes | `rg_07_csk_below.png`, `rg_04` |
| Stadium boss (M-D05) | 4.8 x 7.0, end at z -68.32, 0.23 over the pad; root R0.5 all round (48 root faces; 50 tori in all = 48 + the bore's R0.5 + the outer R0.3); end chamfer 0.3; land between chamfer and lead-in 0.45 at the narrowest (from the sizes) | faces, section | `rg_06_boss_below.png` |
| Blind hole (M-D05) | dia 2.5, full diameter z -67.92 to -61.02 (6.90), 118 deg point at -60.28; **0.95** of metal over the point to the seen face (rule of brief 10.30 item 6: 0.85) | ray along each axis (0.02 off it) | `rg_04`, `rg_05` |

Reach (`run_access`, the r3 audit's method): **0** face points on M-D02 or M-D05 that no cutter reaches from above, from below,
along the face's normal or radially (`out/access.json`).

## 4. The bought fasteners (BP-17)

| Item | Measured (all 12 screws the same) | Limit |
|---|---|---|
| Solid against `fasteners.solid("92125A128")` at its place | 0.0000 mm3 difference (both ways) | 0 |
| Title / material | "12 x M3 x 8 flat head screw, 18-8 stainless steel (McMaster-Carr 92125A128)" / part number in the material | part number in both |
| Axis against the seat ring's dia 3.4 hole / countersink cone / top ring's blind hole | 0.0000 / 0.0000 / 0.0000 mm; tilt 0.000 deg | 0.05 |
| Head top | z -70.82: 0.18 under the underside on the solid (drawn 0.02 off its cone: nearest distance 0.014 = 0.02 on a 45 deg cone), 0.20 seated | 0 to 0.3 under (brief 10.23 item 5) |
| Shank in the clearance hole | dia 3.0 in dia 3.4: 0.20 per side; common volume with the seat ring 0 | 0 |
| Thread engaged | 5.10 mm of the shank inside the full-diameter drill (common volume 11.02 mm3 / annulus 3.0 over 2.5); 4.60 after one pitch off the tip = row RIM-13 | 4.62 nominal (R4_rim 4.3) |
| Tip | z -62.82: 1.00 under the end of the full thread (6.5 from the boss end), 1.80 under the end of the drill's full diameter, 2.55 under the drill point | does not run out of the hole |
| Common volume with the glass, S1, S2, S3 | 0 | 0 |

## 5. Holes, text, loose bodies, cut-off features

- **Holes** (`out/holes.json`): M-D02 has 12 holes dia 3.4 on r 148.15 at 15 + 30k deg, each with a screw in it. None is left
  at r3's r 148.0 (the twelve tapped holes are gone). The other concave cylinders R2.65 are the round ends of bays and pockets
  (36), not holes. M-D05 has 12 blind holes dia 2.5, each with a screw. **Holes with nothing in them: 0.**
- **Text:** none on any rim part (no letter-like faces; the seen face is one plane, see section 3). Nothing to read the wrong way.
- **Loose bodies:** M-D02 and M-D05 one solid and one shell each; BP-17 the stated 12 identical loose screws.
- **Cut-off or mid-air features:** none found. The bosses join the plate through their root radius (one solid; 48 root faces);
  the bay breaks run out into the pocket breaks without a step (`rg_02`); the breather slots still open into the pockets (the
  pockets moved 0.44 deg; a slot at 30k deg lies about 30 mm from either end of its pocket).

## 6. Findings

| No. | Class | Part | What (measured) | Place (r, angle, z) | Picture | Proposed |
|---|---|---|---|---|---|---|
| GR-1 | MINOR | M-D05 | **Boss wall round the thread is at the process minimum, with no margin.** On the solid 1.15 at the dia 2.5 tap drill; 0.90 at the thread's nominal major dia 3.0; **0.80 at the worst drawing case** (boss 4.75, thread major 3.10, 0.025 off centre: row RIM-17) = the CNC_AL wall rule 0.8. It carries the screw's pull (up to 1,059 N, est., R4_rim 6). Not under the rule, so not a blocker. | r 145.75 and 150.55 (both long sides of every boss), 15 + 30k deg, z -68.3 to -61.8 | `rg_06_boss_below.png`, `rg_04_section_screw.png` | Lead: accept as the closed definition does, or ask JLCCNC in the quote whether a 0.8 wall round an M3 thread mill path is fine (UNCONFIRMED). Widening the boss would eat the 0.25 to the channel walls. |
| GR-2 | MINOR | M-D02 | **24 sharp (90 deg) convex edges new in r4, unbroken:** the pad's step edge into each pocket (12 x, 5.02 long) and the upper mouth of each dia 3.4 hole on the pad (12 x). Every other top edge in the channel has 0.2 or 0.5. The count of sharp convex edges is 145 in r4 and 145 in r3 (r3's sharp tapped-hole mouths are gone). Inside the closed channel: not seen, nothing slides on them (the boss is 0.5 away and 0.23 above). | pad step: across the channel (edge centre r 148.2), z -68.55, 4.0 mm (1.55 deg) counter-clockwise of each screw; hole mouth: r 148.15 +-1.7, z -68.55 | `rg_01_bay_above.png`, `rg_05_tangent_section.png` | No model change. The M-D02 drawing (issue C, not yet made) should carry "break sharp edges 0.1 to 0.2". UNCONFIRMED that the r3 drawing has such a note. |
| GR-3 | MINOR | check row RIM-27 | **The row reports the hard-stop lands beside the bays as 0.55 / 0.41; the flat on the solid is 0.50 / 0.40.** The row takes the area of a slice 0.01 under the stop plane, which counts part of the gland wall's R0.2 edge and of the chamfers. Both still pass the row's limit (0.35). | gland wall r 144.50 to 145.00, outer wall r 151.30 to 151.70, z -61.32, from -1.1 to +4.0 mm about each screw | `rg_04_section_screw.png`, `rg_03_stop_web.png` | Rim engineer: measure the flat (rays from above), or state that the row includes the edge radius. |

Close-up per finding: GR-1 `rg_06` (boss and hole from below) and `rg_04` (section: the wall between hole and boss side);
GR-2 `rg_01` (pad and hole mouth from above) and `rg_05` (the pad step in the cut along the screw circle); GR-3 `rg_04`
(section through the screw: the narrow flats on both wall tops) and `rg_03` (the 0.5 break on the bay side of the walls).
No BLOCKER and no MAJOR finding: the founder's earlier fault classes (cut-off features, loose bodies, slivers, knife edges,
stray holes, text the wrong way round) do not occur in the r4 rim.

## 7. Pictures (folder `proto/docs/r4/check/rim_geo/png/`, all opened and looked at)

| Picture | What it shows | What I saw |
|---|---|---|
| `rg_01_bay_above.png` | seat ring alone at a screw, from outside, nearly from above | stop web, bay with pad and the dia 3.4 hole (white: it goes through), pad step into the pocket, 0.5 break round the bay narrowing to 0.2 along the pocket. The outer wall's edge hides the hole's outer rim at this angle (not a cut) |
| `rg_02_break_runout.png` | outer wall's inner top edge where the bay's 0.5 break meets the pocket's 0.2 break | a smooth taper with one short crossing edge, no step, no sliver |
| `rg_03_stop_web.png` | stop web from inside above (the flat dark faces in front are the picture's clip at r 147.6) | web top flat between a 0.5 break (bay side) and a 0.2 break (pocket side); round ends tangent to the walls; no cusp |
| `rg_04_section_screw.png` | section through a screw axis (15 deg) with S1 | head in its countersink under S1; shank 0.2 clear in the hole; boss 0.25 from both walls, 0.23 over the pad; blind hole with point, 0.95 under the seen face |
| `rg_05_tangent_section.png` | cut along the screw circle | stop web, bay over the pad, boss with thread overlap, screw tip 1.8 under the drill's full diameter, pad step and pocket floor radius |
| `rg_06_boss_below.png` | top ring alone from below at a boss | stadium boss, root radius all round, end chamfer, lead-in and hole; nothing cut off |
| `rg_07_csk_below.png` | seat ring and screw from below, S1 hidden | head centred in the 6.8 countersink, a thin even ring of countersink round it; the hex socket shows only its lit walls (renderer) |

The rim engineer's own pictures (`proto/cad/p1/review/r4_png/rim_after_*.png`) show the founder's views (from above, low from
outside, from below with and without S1); I did not repeat them.

## 8. Not checked here, and for the lead

- The design itself (loads, tolerances, assembly order, the founder's view of the whole lid): the design check's job. Rows
  RIM-35 / RIM-36 (purchase list, guide) are not geometry.
- **Drawings:** `lid_drawings.py` still draws M-D02 and M-D05 as r3 (`pocket_half_angle()`, HANDOVER_rim 8). The solids are
  right, the drawings are not: they must not go to JLCCNC with the r4 STEP until issue C is made.
- The STEP files of the round trip were written with `cadquery.exporters.export`, as `review/r4_tools.roundtrip` does; the
  release export (`export.py`, names and colours) was not run (integration step).
- To rule: GR-1 (accept 0.80 at the worst case), GR-2 (deburr note on the M-D02 drawing), GR-3 (row method).
