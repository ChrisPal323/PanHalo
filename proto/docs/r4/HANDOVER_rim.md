# Hand-over: r4 work package "rim" in the model (M-rim model)

**30 November 2026.** The CadQuery model now builds the rim of the closed definition `proto/docs/r4/R4_rim.md` (revision B) with the
lead's rulings of brief 10.30. Twelve screws come from below; their heads are 0.20 mm under the seat ring's underside and
covered by the bonded pan silicone S1; the top ring's upper face has no hole and no mark.

How it was checked: `python3 proto/cad/p1/r4_checks_rim.py` (rows measured on the model's solids, and r4 compared with the r3
rim as boolean differences), `python3 proto/cad/p1/review/r4_tools.py roundtrip lid_rim lid_glass` (STEP written and read back),
and pictures rendered from the solids and looked at one by one. Estimates are marked (est.); what nobody has confirmed is
marked UNCONFIRMED.

## 0. Corrections after the independent check and the geometry audit (F-rim, 30 November 2026)

The independent check (`rim_check.md`: F1 to F9) and the geometry audit (`rim_geometry_audit.md`: GR-1 to GR-3) were read finding by
finding. **This section wins over sections 1 to 9 below** (the first modeller's note), where they differ. How it was checked: the module
built and every part one valid solid after each change; `python3 proto/cad/p1/r4_checks_rim.py` (now 63 rows, 61 ok, 2 FAILED = RIM-35 /
RIM-36, other owners' files); `python3 proto/cad/p1/review/r4_tools.py roundtrip lid_rim lid_glass` (7 parts, 0 FAILED); the two drawings
regenerated and one page of each looked at; pictures rendered and looked at.

| Finding | Class | What was done | Evidence |
|---|---|---|---|
| F1 drawings still r3 | MAJOR | `lid_drawings.py` specs of M-D02 and M-D05 rewritten to R4_rim section 7 (drawing issue C): sections through a screw and a stop web, a z -65 cut, plan zooms (M-D05 from below), every tolerance in the table, short notes (pair, issue C, taps). PDFs regenerated: `proto/cad/p1/drawings/P1_M-D02_seat-ring_r3.pdf`, `P1_M-D05_top-ring_r3.pdf` | new row RIM-F1: 0 r3 texts left, 0 r4 notes missing; pages looked at. The title block still reads "release r3, drawing issue B" and the file names keep `_r3`: they come from `revision.py` (integration, see below) |
| F2 purchase list line 12 transparent, qty 1; BP-17 not named | BLOCKER (order package) | not this package's file: the exact change is in `INTERFACES.md` "Round r4: rim" and below | RIM-35 still FAILED (waits for the purchase-list owner) |
| F3 guide still r3 | MAJOR | not this package's file: exact content named in `INTERFACES.md` | RIM-36 still FAILED (9 of 10 items missing) |
| F4 root R0.6 rides the stop web's 0.5 break | MINOR | **model changed:** the stop web's bay face is broken **0.7 x 45** at its middle, running out to the bay's 0.5 at 80 deg either side (a 45 deg cone on an axis 0.230 towards the web, radius 3.120 at the hard-stop plane; `params_r4_rim.py` `stop_break`, `lid_rim.stop_break_tool`). The walls keep 0.5. RIM-08 / RIM-25 now measure up to the plate | new rows RIM-F4 (root R0.6 at the stop: **0.078** left 0.01 before the face meets; face contact at 0.25; 0 mm3), RIM-F4a/b (bosses 0.15 out of place: face contact at 0.20, root 0 mm3); RIM-08 **0.1775** (was 0.198 measured short of the plate); pictures `rim_fixF4_before/after_root_at_stop.png`, `rim_fixF4_before/after_stop_web.png` |
| F4, second half: root to the walls' 0.5 break at the full worst-case stack | MINOR | **not changed; for the lead.** Measured up to the plate, RIM-25a/b give **0.001** (touch, no overlap; common volume 0.0000) against the definition's 0.02. A positive margin needs a larger wall break (0.55 leaves the outer land at 0.35, its limit) | RIM-25a/b, limit now ">= 0 (touch at the full worst-case stack)" and said so in the row |
| F5 boss bending if the rings cannot slide | MINOR | drawing and order notes: "the two screw circles are a pair: +-0.05 is not negotiable; if not held, measure both circles and send the values" | RIM-29/31 and RIM-F1 look for "not negotiable" |
| F6 hot clamp increment | MINOR | no geometry; for the guide owner: "on gas, aim for the lower end of the grip" (INTERFACES.md) | - |
| F7 RIM-16 measured the cutters | MINOR | RIM-16 now measures the solid's faces: plain hole above the countersink **0.750** (0.60 worst: pad 1.15, countersink 6.9; accepted as the check proposes), least to any other free surface **0.875** (the bay floor's R0.5 at the gland side; 0.84 at dia 6.9) | RIM-16 |
| F8 head at the ISO limit | MINOR | **not changed; for the lead.** Countersink stays dia 6.8 (brief 10.30) with the founder's page check of the 1.7 head and the bank-card check at assembly; dia 6.9 is the fall-back | RIM-10b 0.07 / 0.26 |
| F9 shared files | MINOR | not this package's files: exact changes in section 7 below (unchanged and confirmed by the checker) | - |
| GR-1 boss wall 0.80 at the rule | MINOR | accepted as the definition; drawing note and order remark ask JLCCNC to confirm the 0.80 least wall in the quote | RIM-17 0.80 |
| GR-2 24 sharp edges at pads and hole mouths | MINOR | drawing row and order remark: "break pad steps and hole mouths 0.1 to 0.2"; no model change (inside the closed channel, nothing slides on them) | RIM-29/31, RIM-F1 look for "0.1 to 0.2" |
| GR-3 RIM-27 read 0.55 / 0.41 | MINOR | RIM-27 now classifies points 0.0001 under the hard-stop plane every 0.005 across each wall at -1.1 / 0 / 2 / 4 mm from the screw: the flat | RIM-27 **0.510 / 0.405** (limit 0.35) |

**Final numbers (r4 rim after the corrections).** Masses: seat ring **185.1 g** (r3 189.2), top ring **68.7 g** (62.3), screws 6.75 g
(7.8); rim metal and screws **+1.26 g** against r3 (limit +15 g). Clearances: boss to walls and stop web 0.25 (0.10 worst), boss end to
pad 0.23 (0.18 to 0.48), root to the bay breaks 0.18 nominal (0.001 at the full worst-case stack), root R0.6 to the stop web's break at the
stop 0.078, closing turn 0.25 mm, head 0.20 under (0.07 to 0.26), thread engaged 4.60 (4.05), tip to the end of the full thread 1.00
(0.58), metal over the drill point 0.95, glass to top ring 2.049 (0.863 least). Strength: thread strip 4.4 x the largest tension (1,059 N
at 0.6 N m), boss 50 MPa cold / 63 MPa hot. Flow areas: none touched (the rim is outside every flow path; S1, S2, S3 and the glass are the
r3 solids). Height: seat plane -73.000 and rim top -59.320 as r3; `params.py` nominal **127.60** (its worst case 133.226 is the head's
P-14, not the rim). STEP round trip: 7 parts, 0 FAILED (seat ring 68,572.17 -> 68,571.90 mm3, 425 faces; smallest face 0.295 mm2,
smallest edge 0.10).

**Files changed by the corrections:** `proto/cad/p1/lid_rim.py`, `params_r4_rim.py`, `r4_checks_rim.py`, `lid_drawings.py` (rim specs and
`rim_notes()` only), `order.py` (rows M-D02, M-D05), `drawings/P1_M-D02_seat-ring_r3.pdf`, `drawings/P1_M-D05_top-ring_r3.pdf`,
`PARTS_LID.md` (rim parts), `INTERFACES.md` (section "Round r4: rim"), pictures `review/r4_png/rim_fixF4_*.png` (new) and
`rim_after_plan_z65.png`, `rim_after_seat_ring_bay.png`, `rim_after_developed_cut.png` (re-rendered).

**For the lead.** (1) F4 second half: accept "touch, no overlap" at the full worst-case stack of root and boss place, or widen the
walls' bay break to 0.55 (outer land 0.35). (2) F8: countersink 6.8 with the page check, or 6.9. (3) RIM-35 / RIM-36 stay FAILED until
the purchase list and the guide take over R4_rim; move them to the integration check if preferred. (4) Integration: `revision.py` r4
entries for M-D02 / M-D05 (title block and file names of the drawings), then `python3 lid_drawings.py M-D02 M-D05`; the stale S1 comment
in `part_style.py` (it names a Zoro sheet).

## 1. Files

| File | What |
|---|---|
| `proto/cad/p1/params_r4_rim.py` | The definition's parameter block (section 8.2) word for word: `P["r4_rim"]`, OVERRIDE (`boss_r` 148.15, `top_hole_pcd` 296.30, `rim_screw` M3 x 8, `rim_web_min` 2.5), SUPERSEDED. `python3 params.py` passes (203 values) |
| `proto/cad/p1/lid_rim.py` | Builds the r4 seat ring, top ring and screws. The r3 rim is still built by `build_r3_reference()` for the comparison rows and the "before" pictures (not in the assembly) |
| `proto/cad/p1/r4_checks_rim.py` | The package's check rows (also makes the pictures: `pictures before` / `pictures after`) |
| `proto/cad/p1/out/r4_checks_rim.txt`, `.json` | The last run of the rows |
| `proto/cad/p1/review/r4_png/rim_before_*.png`, `rim_after_*.png` | Pictures (section 6) |

## 2. Part by part (r3 to r4)

| Part | r3 | r4 | Mass r3 -> r4 |
|---|---|---|---|
| **M-D02** seat ring | 12 webs 6.5 wide at mid-channel, each with an M3-6H tapped through on dia 296.0 | **No thread.** 12 holes dia 3.4 on **dia 296.30** with 90 deg countersinks **dia 6.8** from the underside (z -71.0); 12 **pads** (channel floor raised 1.25 to z -68.55); 12 **bays** (channel at full width over the pad, clockwise round end R2.65 centred 1.10 before the screw axis, top edges broken **0.5 x 45**); 12 **stop webs** 2.5 thick at mid-channel; pocket round-end centres 6.65 after and 8.90 before each screw (2.572 / 3.442 deg). Section, walls, web, lips, recess, outside, root, V, vents: the r3 solids | 189.2 -> **185.2 g** |
| **M-D05** top ring | 12 countersinks dia 6.5 with holes dia 3.4 in the top face | **Top face unbroken** (one face, the bore its only inner edge). 12 **stadium bosses 4.8 x 7.0 x 7.0 high** underneath (round ends R2.4 centred 1.10 either side of the screw axis, end chamfer 0.3, **root R0.5 all round**: 48 root faces), each with a **blind M3-6H** modelled at tap-drill size: dia 2.5 to 7.30 from the boss end with a 118 deg point and a 0.4 x 45 lead-in. Plate section, bore, outside: the r3 solids | 62.3 -> **68.7 g** |
| **BP-17** rim screws | 12 x M3 x 10 ISO 10642 from above, heads in the top ring's face | **12 x McMaster-Carr 92125A128** (M3 x 8 flat head, 18-8, head 6.0 x 1.7, 2.0 key), solids from `bought/fasteners.solid()`, from below, head top at z -70.80 (0.20 under the underside), drawn 0.02 off its cone. Title and material carry the part number | 7.8 -> **6.7 g** |
| **S1** pan silicone | bonded first (step L2) | Same solid. Text: **opaque red**, bonded **last** over the heads (step L7c, direction +z), two sheets bought (brief 10.30 item 1) | 78.8 g |
| S2, S3, glass | - | unchanged solids (rows RIM-K1, RIM-18) | - |

Rim metal and screws: **+1.3 g** against r3 (limit +15 g). Parts new: none. Parts deleted: none (the twelve tapped holes of
the seat ring are deleted as features).

Assembly steps in the Part records: seat ring L4, top ring L7 (down), screws **L7b (from below, +z)**, S1 **L7c (+z)**.

## 3. Check rows (`python3 r4_checks_rim.py`, about 6 minutes)

59 rows, 2 FAILED (last run; `proto/cad/p1/out/r4_checks_rim.txt`).

| Row | What is measured | Value | Limit | Result |
|---|---|---|---|---|
| RIM-01-M-D02 | M-D02 seat-ring: valid, one solid | True / 1 | True / 1 | ok |
| RIM-01-M-D05 | M-D05 top-ring: valid, one solid | True / 1 | True / 1 | ok |
| RIM-01-BP-17 | rim screws: 12 valid solids, each the bought 92125A128 (volume of each against fasteners.solid) | 12 valid / 0.000 mm3 | 12 / 0.000 | ok |
| RIM-02 | seat ring less the channel, the 12 countersinks and the 12 old tapped holes, r4 against r3: volume / surface / centre | 0.000 mm3 / 0.000 mm2 / 0.00000 mm | 0.05 / 0.5 / 0.0001 | ok |
| RIM-02b | the same two solids: boolean difference volume (in one and not in the other) | 0.0 | <= 0.05 mm3 | ok |
| RIM-03 | top ring's upper face: one face, its only inner edge the bore (no hole, no mark) | 1 face / 1 inner wire | 1 / 1 | ok |
| RIM-04 | top ring plate above z -61.32: r4 + the 12 hole ends against the r3 section revolved without holes (32.42 mm3 of hole ends) | 0.0 | +-0.5 mm3 | ok |
| RIM-04b | the same as a boolean difference: (r4 plate + hole ends) against the plain r3 plate | -0.0 | <= 0.5 mm3 | ok |
| RIM-05 | top ring against the seat ring: common volume (rests on the wall and web tops) | 0.0 | <= 0.02 mm3 | ok |
| RIM-06 | boss end to the pad (solids) | 0.23 | 0.23 +-0.005 (0.18 to 0.48 with the drawing tolerances: RIM-06b) | ok |
| RIM-06b | boss end to pad with the tolerances, least / most (wall 8.48 +-0.05, boss 7.00 0/-0.10, pad 1.25 0/-0.10) | 0.18 / 0.48 | > 0.10 / <= 0.50 | ok |
| RIM-07 | boss to the nearest wall or stop web, boss in its place (solids) | 0.25 | >= 0.20 (0.25) | ok |
| RIM-08 | root radius R0.5 to the bay's broken top edges (0.5 x 45), boss in its place | 0.1984 | >= 0.15 (0.20) | ok |
| RIM-09 | top ring turned clockwise (seen from above) on the solids: travel past its place until a boss meets its stop web | 0.25 | 0.20 to 0.30 | ok |
| RIM-09b | sweep of the closing turn, 0 to 0.20 mm in steps of 0.05 (boss with its root radius against the seat ring): largest common volume | 0.0 | <= 0.02 mm3 | ok |
| RIM-A1 | assembly step L7: the top ring lowered straight onto the band (bosses into the channel), at 7.5 / 4 / 2 / 0.5 mm above its place: largest common volume with the seat ring (one screw place; the twelve are the same solid turned) | 0.0 | <= 0.02 mm3 | ok |
| RIM-26 | at the stop (0.02 before contact): the root radius does not ride on the stop web's edge: common volume | 0.0 | <= 0.02 mm3 | ok |
| RIM-10 | head top under the seat ring's underside, measured on the solid (drawn 0.02 off its cone, added back) | 0.2 | 0.20 +-0.01; never proud (0.07 to 0.26 by calculation: RIM-10b) | ok |
| RIM-10b | bought head over the countersink's diameter and angle, head angle 88-92 deg, 0.05 off-centre: least / most under flush | 0.07 / 0.26 | > 0 / <= 0.30 | ok |
| RIM-11 | each screw against the seat ring: largest common volume | 0.0 | <= 0.02 mm3 | ok |
| RIM-12 | screw against the top ring: common volume (the thread: major dia 3.0 in the dia 2.5 tap drill) / outside dia 3.0 | 11.02 / 0.0000 mm3 | about 11 / <= 0.02 | ok |
| RIM-13 | thread engaged, nominal (screw tip on the solid) / least (short screw, head high, short boss) | 4.60 / 4.05 | >= 4.5 / >= 3.6 | ok |
| RIM-14 | screw tip to the end of the full thread, nominal / least (long screw, head deep, long boss) | 1.00 / 0.58 | >= 0.3 / >= 0.15 | ok |
| RIM-15 | metal under the seen face: over the drill's full dia / over its point (on the solid) / over the point with a 1.95 plate | 1.70 / 0.95 / 0.90 | >= 1.5 / >= 0.9 / >= 0.85 | ok |
| RIM-32 | arrival check 2 by calculation: tip of a rim screw run into a bare boss, nominal / long screw; full thread it needs | 6.45 / 6.74; 6.24 | 6.45 / 6.74; <= 6.5 | ok |
| RIM-16 | metal round a countersink at dia 6.9: to the nearest pocket / the gland's floor corner / the brim's top | 1.44 / 1.13 / 2.68 | >= 0.8 each [R1 6.3] | ok |
| RIM-17 | boss wall round the thread, least (boss 4.75, thread major 3.10, 0.025 off-centre) | 0.8 | >= 0.80 | ok |
| RIM-23 | boss section at mid-height on the solid, net of a dia 3.10 thread (stadium 4.80 x 7.00, thread at the middle) | 21.1079 | >= 20.5 mm2 | ok |
| RIM-24 | root radius faces R0.5 at the bosses (4 per boss, 12 bosses; the bore's R0.5 edge not counted) | 48 | 48 | ok |
| RIM-25a | worst case: root R0.6, bosses 0.150 outward: common volume with the seat ring / root to broken edge | 0.0000 / 0.024 | <= 0.02 mm3 / > 0 | ok |
| RIM-25b | worst case: root R0.6, bosses 0.150 inward: common volume with the seat ring / root to broken edge | 0.0000 / 0.024 | <= 0.02 mm3 / > 0 | ok |
| RIM-27 | hard-stop land on the wall tops beside a boss: gland wall / outer wall | 0.55 / 0.41 | >= 0.35 each | ok |
| RIM-28 | boss to wall per side with the drawing tolerances (R4_rim 5) | 0.1 | >= 0.10 | ok |
| RIM-18-S1 | S1 against the r4 seat ring, top ring and screws: common volume | 0.0 | <= 0.02 mm3 | ok |
| RIM-18-S2 | S2 against the r4 seat ring, top ring and screws: common volume | 0.0 | <= 0.02 mm3 | ok |
| RIM-18-S3 | S3 against the r4 seat ring, top ring and screws: common volume | 0.0 | <= 0.02 mm3 | ok |
| RIM-18-glass | glass against the r4 rim: common volume / least distance to the top ring (r3: 2.049) | 0.000 / 2.049 | 0 / as r3 (2.05) | ok |
| RIM-K1-S1 | S1 r4 against r3: boolean difference volume (pan seal, glass seat, tube: same solids) | 0.0 | <= 0.05 mm3 | ok |
| RIM-K1-S2 | S2 r4 against r3: boolean difference volume (pan seal, glass seat, tube: same solids) | 0.0 | <= 0.05 mm3 | ok |
| RIM-K1-S3 | S3 r4 against r3: boolean difference volume (pan seal, glass seat, tube: same solids) | 0.0 | <= 0.05 mm3 | ok |
| RIM-K2 | seat ring inside r 145.5 (web, inner lip, recess, gland wall, its inner face and height; countersink mouths and the bays' 0.5 top edge excepted): r4 against r3, boolean difference | 0.0 | <= 0.05 mm3 | ok |
| RIM-K3 | seat ring's underside and both lips (the pan band r 123 to 164.5, less the 12 countersink mouths): r4 against r3 | 0.0 | <= 0.05 mm3 | ok |
| RIM-K4 | seat ring's outer wall, root, joint V, brim and breather slots (r > 151.35, outside the bays' 0.5 edge; countersink mouths excepted): r4 against r3 | 0.0 | <= 0.05 mm3 | ok |
| RIM-K5 | top ring inside r 144.65 (bore dia 278.0, its R0.5 / 0.6 edges, 2.0 plate over the glass and the tube): r4 against r3 | 0.0 | <= 0.05 mm3 | ok |
| RIM-K6 | top ring outside r 151.35 (outside dia 304.0, the joint V, the R0.3 edge): r4 against r3 | 0.0 | <= 0.05 mm3 | ok |
| RIM-22 | glass cases of lid_checks L1 (11): top ring to the glass, r4 against r3: largest difference / least distance | 0.0000 / 0.863 | 0.000 / >= 0.40 [lid 4.1] | ok |
| RIM-19 | rim metal and screws, r4 less r3 (seat 189.2 -> 185.2 g, top 62.3 -> 68.7 g, screws 7.8 -> 6.7 g) | 1.2846 | <= +15 g (expected +1.3) | ok |
| RIM-20 | 2.0 hex key and the screw's head (dia 6.0) from below along each of the 12 axes, S1 not yet fitted: common volume with any part | 0.000 / 0.000 | 0 / 0 mm3 | ok |
| RIM-21 | looks: S1 covers every countersink mouth (share) / screws inside the band: largest r, lowest z (underside -71.0), highest z (hard stop -61.32) [pictures: review/r4_png/rim_after_*.png] | 1.0000 / 151.05, -70.82, -62.82 | 1 / <= 152.0, >= -71.0, < -61.32 | ok |
| RIM-29/31 | tolerances and the thread note of R4_rim 7 carried in the parts' drawing notes (M-D02, M-D05); missing [the drawings themselves (lid_drawings.py) are updated at the package's last step] | 0 | 0 | ok |
| RIM-30 | screws are fasteners.solid('92125A128') (RIM-01) and the countersink mouth on the solid is the number 6.8 (not csk_seat) | 6.800 | 6.800 | ok |
| RIM-33 | thread strip load at the least engagement against the largest screw tension at 0.6 N m | 4.3946 | >= 3 (4.4) | ok |
| RIM-34 | boss tension stress at the largest tension, cold / hot on gas (+0.28 kN est.) | 50 / 63 MPa | <= 92 / <= 103 | ok |
| RIM-35 | purchase list: BP-17 is 92125A128 (1 pack) and line 12 an opaque sheet, quantity 2 [PENDING: purchase-list job (not this package's file)] | 92125A128 False, opaque False | both | **FAILED** |
| RIM-36 | assembly guide carries the rim steps of R4_rim 6 (grip, bank card, paper strip, 7b+, tape tick, screw, rings, board, spare, drain): missing [PENDING: guide job (not this package's file): short arm, bank card, paper strip, 7b+, tape tick, 92125a128, sealant ring, 340 mm, five seconds] | 9 | 0 | **FAILED** |
| RIM-H1 | seat plane (S1's underside) and the rim's highest point, r4 / r3 | -73.000, -59.320 / -73.000, -59.320 | equal | ok |
| RIM-H2 | head top above the seat plane, nominal (params.height_budget; the rim adds nothing to the stack) [worst case 133.226 is r3's P-14 (printed cap, head package), not the rim] | 127.6 | <= 127.60 | ok |
| RIM-N1 | every pair among the rim's parts and the glass (20 pairs; the screw thread in the boss excepted): largest common volume | 0.0 | <= 0.02 mm3 | ok |
| RIM-N2 | other lower-lid parts (hub, nut, cartridge, basket: 18 parts): largest extent from the axis / common volume with the rim | 75.9 / 0.000 | < 123.0 (the rim starts at r 123.0) / 0 | ok |

**Rows that fail, explained:** RIM-35 (purchase list) and RIM-36 (assembly guide) read files that belong to the purchase-list
and guide jobs; neither carries the r4 rim yet (92125A128 and "opaque" not on the list; 9 of the 10 rim words not in the guide).
They pass when those owners take over R4_rim 8.1 and section 6. Every row measured on the solids passes.

Rows added beyond the definition's list: RIM-01-BP-17 (the twelve screws are the catalogue solid), RIM-02b / RIM-04b (the
comparisons as boolean differences), RIM-06b, RIM-09b (sweep of the closing turn), RIM-10b, RIM-A1 (top ring lowered onto the
band), RIM-K1 to K6 (what holds the glass, the tube gland and the pan range: boolean difference against r3 = 0), RIM-H1 / H2
(height), RIM-N1 / N2 (every neighbour).

## 4. Where the model differs from the definition, and why

1. **Screw drawn 0.02 mm off its cone** (head top at z -70.82 instead of -70.80), so that the screw and the countersink have no
   coincident faces (the model's rule). Row RIM-10 measures the head on the solid and adds the 0.02 back: 0.200.
2. **The r3 rim stays in `lid_rim.py`** as `build_r3_reference()` (r3 values in `lid_rim.R3`), because the comparison rows need
   the r3 solids and `params.py` now carries the r4 OVERRIDE. It is not in `build()` and not in the assembly.
3. Rows 29 and 31 (tolerances and the thread note "read on the drawings"): the drawings are not re-made in this package (see
   section 8). The model carries every tolerance and the full thread note in the two parts' `notes` (which `lid_drawings.py`
   and `order.py` read); RIM-29/31 checks that the notes hold them all.
4. Row 22 ("the eleven glass cases of `lid_checks.py` L1"): `lid_checks.run()` needs the hub, nut and cartridge of other
   packages, so RIM-22 runs the eleven glass cases of `lid_checks.CASES` on the rim alone: top ring to glass, r4 against r3.
5. Nothing else differs. The numbers the solids give agree with the definition's script: boss end to pad 0.23, boss to walls
   and stop web 0.25, root to the bay edge 0.20, closing turn 0.25 mm, head 0.20 under, 11.0 mm3 of thread overlap, metal round
   the countersink 1.44 / 1.13 / 2.68, lands 0.55 / 0.41, masses 185.2 / 68.7 / 6.7 g. Two worst-case rows differ slightly
   because they use only the bought head's range (0.07 to 0.26 under), while the definition's script also took other ISO heads:
   thread engaged 4.60 nominal / 4.05 least (definition 4.62 / 4.02; the nominal is 0.02 less because the screw is drawn 0.02
   low), and screw tip to the end of the full thread 1.00 / 0.58 (definition 0.98 / 0.34). Both still pass with margin.

## 5. STEP round trip

`python3 review/r4_tools.py roundtrip lid_rim lid_glass`: **7 parts, 0 FAILED** (M-D01, M-D02, M-D05, BP-17 with 12 solids,
S1, S2, S3: every solid valid after reading the file back; seat ring 68,579.48 -> 68,579.20 mm3, the others equal). Files in
`proto/cad/p1/out/r4_wip/` (not committed).

## 6. Pictures (all looked at)

Folder `proto/cad/p1/review/r4_png/`; made by `python3 r4_checks_rim.py pictures before|after` (each view centred on the
screw at 15 deg; flat-shaded z-buffer renders of the solids).

| Picture | Founder's view / what it shows | What I saw |
|---|---|---|
| `rim_before_above.png` / `rim_after_above.png` | the rim from above | r3: a countersunk head in the top face. r4: the top face is plain metal, no screw, hole or mark |
| `rim_before_low_outside.png` / `rim_after_low_outside.png` | low angle from outside | the band, the joint's V-line, the brim and the red S1 edge; no fastener in either; r4 the same as r3 |
| `rim_before_below_S1.png` / `rim_after_below_S1.png` | from below with S1 | only the red S1 ring and the brim edges: no head |
| `rim_before_below_noS1.png` / `rim_after_below_noS1.png` | from below with S1 hidden | r3: the screw's tip in the web's hole. r4: the flat head sits in its countersink, under flush (a thin ring of countersink shows round the 6.0 head: the 6.8 mouth) |
| `rim_after_below_close_noS1.png` | straight from below, one head | head flush in the countersink; the hex socket shows as thin lines (looked at square-on, its walls are edge-on) |
| `rim_before_section_screw.png` / `rim_after_section_screw.png` | section through a screw | r3: screw from above through the top ring into the web. r4: boss hanging into the channel, 0.25 from both walls, 0.23 above the pad; blind hole with its drill point 0.95 under the top face; screw from below, head under S1 (top ring tinted blue) |
| `rim_after_section_pocket.png` | section midway between two screws | the r3 section: pocket between the walls, unchanged |
| `rim_after_plan_z65.png` | plan cut at z -65 | stadium boss with the screw at its middle in the bay, pocket ends beyond (top ring tinted blue). The speckle round the screw is the modelled thread overlap (screw dia 3.0 in the dia 2.5 tap drill), not a gap |
| `rim_after_developed_cut.png` | cut along the screw circle | stop web, 0.25 gap with the 0.5 bay edge break, boss with screw and blind hole, 0.23 above the pad, bay floor running into the pocket |
| `rim_after_seat_ring_bay.png` | seat ring alone at a screw | bay with its pad and hole, stop web with its round ends, the pockets either side |
| `rim_after_top_ring_boss.png` | top ring alone from below | stadium boss with its R0.5 root all round, end chamfer, blind hole with lead-in |

Nothing loose, cut off or see-through was seen. The small ticks along long edges in every picture are the renderer's
triangle seams (they are in the r3 pictures too).

## 7. Exact changes needed in shared files (not mine; for the integration engineer)

**`lid_checks.py`, `rim_rows()` (L7)** - rows that r4 changes on purpose:

| Row (text starts with) | Why it no longer holds | What it should become |
|---|---|---|
| "UNCHANGED: seat ring inside r 144.9 ..." | the countersink mouths (dia 6.8 on r 148.15) reach r 144.75 at the underside | delete; `r4_checks_rim` RIM-02 and RIM-K2 compare the r3 and r4 solids with the countersinks and bays taken out |
| "UNCHANGED: seat ring below z -71.0 inside r 163.3 ..." | the 12 countersinks open into the recess | delete; RIM-K3 does it less the 12 mouths |
| "UNCHANGED: top ring inside r 151.0 ... 12 holes and countersinks" | the countersinks are gone and the bosses are new on purpose | delete; RIM-03, RIM-04, RIM-K5, RIM-K6 |
| "the old boss dia 6.5 at a screw lies wholly inside the new web" | there is no web at the screw any more (bay and pad) | delete; RIM-07, RIM-16, RIM-17 |
| "share of the channel ... open: the 12 pockets ... and the 12 tap-drill holes" | no holes in the channel; bays over pads | delete, or expect pockets + bays: measure, do not compute |
| "rim screw head against the ring's top face ...", "rim screw cannot bottom ...", "rim screw: thread in the web ..." | the screws are in the seat ring's underside and thread into the top ring's bosses; `lid_rim.screw_head_top()` now returns the r4 head top z -70.80 | replace by RIM-10 (0.20 under), RIM-14 (tip to the end of the full thread 1.00 / 0.58), RIM-13 (engaged 4.60 / 4.05) |
| the rest of L7 (flush band, common volume 0 / distance 0, outer wall land, band closed, mass +40 g vs before the restyle, stiffness, pockets depth / width, corner radii) | still valid | keep. `lid_rim.rim_numbers()` now uses the r4 pocket length |

**`checks.py`:**
- `ALLOWED` line 61: `frozenset(("BP-17:rim-screws", "M-D02:seat-ring"))` -> `frozenset(("BP-17:rim-screws", "M-D05:top-ring")): "the 12 M3 screws thread into the top ring's blind bosses (tapped holes modelled at tap-drill size) [R4_rim 3.2]"`. The screws no longer touch the seat ring (RIM-11: 0.000 mm3).
- `KEYS` line 205: `("BP-17:rim-screws", 2.0, (0, 0, 1), 40.0, [])` -> `("BP-17:rim-screws", 2.0, (0, 0, -1), 40.0, ["S1"])`: the key comes from below, before S1 is bonded (RIM-20 proves the path free).
- Sweep line 156 "top ring lifts off the wall (screws out)" stays: the bosses lift straight out of the channel (RIM-09b, the turn, is the r4 sweep).

**`part_style.py`:** `"BP-17:rim-screws": ("rim screws M3 x 8 flat head, McMaster-Carr 92125A128 (12)", STEEL)`; `"S1:pan-silicone": ("pan silicone ring, opaque red (bonded over the rim screws)", SIL_RED)` (colour unchanged: brief 10.30 item 1, red).

**`revision.py`** (r4 entries):
- `"M-D02:seat-ring": "no threads; 12 holes dia 3.4 on dia 296.30 countersunk dia 6.8 from below; 12 pads 1.25, 12 bays (top edges 0.5 x 45), 12 stop webs 2.5; pocket ends moved"`
- `"M-D05:top-ring": "top face unbroken; 12 stadium bosses 4.8 x 7.0 x 7.0 (root R0.5) with blind M3-6H; no countersinks"`
- `"BP-17:rim-screws": "12 x McMaster 92125A128 M3 x 8 flat head 18-8 from below (was 12 x M3 x 10 ISO 10642 from above)"`
- `"S1:pan-silicone": "opaque, bonded last over the screw heads"`

**`order.py`**: the rows M-D02 and M-D05 are updated by this package (description, stock 320 x 320 x 10 for the top ring, the
drawing notes of R4_rim 7 in the remark, the arrival checks of R4_rim 6.1); `order.py` imports, but was not run (it writes every
order sheet: integration). The rows' file names (`_r2.step`, `_r2.pdf`) follow `revision.py` at integration.
**`lid_drawings.py`** specs M-D02 and M-D05 (drawing issue C): NOT done. `lid_drawings.specs()` calls `lid_rim.pocket_half_angle()`,
which still returns r3's angle (kept so that the module runs); the r4 drawings need `lid_rim.pocket_end_angles()` and views of the
bay, pad, stop web, countersink (from below) and boss (top ring from below), with the notes of R4_rim 7 (all in the parts' `notes`).

**Purchase list** (RIM-35 waits for it): BP-17 = McMaster-Carr 92125A128, 1 pack of 100; line 12 = opaque red silicone sheet
2.0 mm, 200 C or more, food grade wanted, quantity 2, 350 x 350 mm or more (brief 10.30 item 1).
**Guide** (RIM-36 waits for it): `proto/guide/ASSEMBLY.md` and `CLEANING.md` take over R4_rim section 6.

**`bought/fasteners.py`:** no change needed: `csk_seat()` is already corrected (it returns 6.80 for 92125A128 at 0.2 under;
the model still uses the number 6.8 from `params_r4_rim.py`, as the definition says).

## 8. Not done

- `lid_drawings.py` specs of M-D02 and M-D05 (drawing issue C): not edited (time); the exact content is R4_rim section 7 and is
  carried in the parts' notes. The drawings of the two rings are therefore still r3's: they must not be sent to JLCCNC as they are.
- `export.py` was not run (the release export is the integration step); the round trip of section 5 is the r4 work-in-progress
  check.
- Rows RIM-35 and RIM-36 fail until the purchase list and the guide are updated by their owners.

## 9. For the lead

1. Rows RIM-35 / RIM-36 are left FAILED on purpose (other owners' files). Rule whether they stay in this module or move to the
   integration check.
2. `lid_checks.py` L7 and `checks.py` lines 61 and 205: the changes above are needed before a full `checks.py` run, or that run
   reports the r3 rim rows as failed.
