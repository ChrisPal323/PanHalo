# Independent check of the r4 rim (work package "rim")

**30 November 2026. Checker: V-rim (I did not design or model the rim).** Yardsticks: the founder's notes (`HANDOFF.md` section 1),
brief 10.15 onward (10.18, 10.23 and 10.30 above all), and the closed definition `proto/docs/r4/R4_rim.md` revision B.
Evidence: the parts written to STEP and read back, measured and pictured by my own scripts. I did not use the modeller's
hand-over numbers; where I quote one of its rows, I say whether my own measurement agrees.

**How I checked (all files in `proto/docs/r4/check/rim/`):**

| Script / file | What it does |
|---|---|
| `roundtrip_tool.out` | `python3 review/r4_tools.py roundtrip lid_rim lid_glass` run by me: 7 parts, **0 FAILED** |
| `r4_checks_rim_run.out` | the package's own check module, run by me: 59 rows, 2 FAILED (RIM-35, RIM-36: other owners' files). Each row read and tested below |
| `vr_measure.py` -> `vr_measure.out`, `.json` | exports each part to STEP, reads it back, then measures **on the read-back solids**: round trip with face counts, masses, every fit at all 12 screw places, the closing turn in 0.10 / 0.01 mm steps, the drop, the screw path, the hex key, walls, boss sections and second moments, small faces, pairs |
| `vr_extra.py` -> `vr_extra.out` | read-back r4 against the **released r3 STEP files in git** (`out/step/P1_M-D02_seat-ring_r3.step`, `P1_M-D05_top-ring_r3.step`), the bought screw's dimensions on the read-back solid, two walls, the turn with the ring off-centre, and the strength figures recomputed from the sections measured on the solids |
| `vr_pictures.py` -> `vr_01` to `vr_15*.png` | 15 pictures of the **read-back** parts in their true colours; every one opened and looked at (section 3.3) |

Run from `proto/cad/p1`: `python3 ../../docs/r4/check/rim/vr_measure.py` (3 min), `vr_extra.py` (40 s), `vr_pictures.py` (about 4 min).

---

## 1. Founder's notes and rulings: met or not

| Founder's note / ruling | State | Evidence |
|---|---|---|
| "We need to do a better job of hiding bolt heads as we should not be able to see them" and "definitly need to remove the visible bolt heads espically around the rim" (HANDOFF 1); brief 10.18 item 1 | **Met in the model. Partly met for the build** (finding F2: the purchase list still buys a transparent pan silicone) | Pictures `vr_01` (from above), `vr_02` (side, eye level), `vr_03` (whole rim from below), `vr_04` (straight below a screw), `vr_05` (joint line at 2 deg), `vr_06` (top face, raking), `vr_11` (down through the glass): no head, hole, boss or mark anywhere. Read-back top ring: its upper face is **1 plane face with 1 inner edge (the bore)**. Heads 0.20 under the seat ring's underside, covered by S1 (S1 r 124.50 to 163.00; countersink mouths r 144.75 to 151.55) |
| "in the STEP file make sure you model the exact bolt you use for assembly"; brief 10.18 item 4, 10.23 | **Met** | 12 solids from `bought/fasteners.solid("92125A128")`. On the read-back solid: **8.000 overall, head dia 6.000, hex 2.000 across flats (2.309 across corners), socket 1.08 deep** (catalogue 1.1). Part title: "12 x M3 x 8 flat head screw, 18-8 stainless steel (McMaster-Carr 92125A128)". (Naming in the assembly STEP is the integration step.) |
| "make sure parts are structurally sound and actually required"; brief 10.15 "Structure and need" | **Met** (one upper-bound case, F5) | Boss net section **20.71 mm2** measured on the solid; at the largest screw tension (1,059 N) **51 MPa** (6061-T651 yields at 241 to 276 MPa). Thread strip **4,616 N = 4.4 x** the largest tension. Root R0.5 on all 48 boss root edges (50 torus faces with the bore's). Every new feature has a job: pad (countersink), bay (room for the boss), stop web (locates the ring) |
| "Make sure again the parts that get dirty are cleanable"; brief 10.16 item 6 | **Met in the model**; guide not yet (F3) | Each hidden compartment (stop web to stop web) has exactly one breather slot: it drains with the lid upside down. Nothing changed in the food zone: seat ring inside r 144.95 identical to the released r3 file (0.0000 mm3) |
| 10.18 item 2: screws from below into blind threads in bosses of the top ring, heads flush under the bonded S1, top face unbroken, clamp metal on metal, glass / tube / pan range sizes kept | **Met** | Top ring against seat ring: **0.000 mm3** common, resting on the wall and stop-web tops. Boss end to pad **0.230** at all 12 places. Glass to top ring 2.049 (r3 2.05). Seat ring r < 144.95 and r > 151.60, top ring r < 144.65 and r > 151.30 and its plate away from the 12 screw places: **0.0000 mm3** different from the released r3 STEP files |
| 10.18 item 5: as few fasteners as possible; stainless where wet | **Met** | one screw type, 18-8 stainless, 12 off |
| 10.15 height (127.60 nominal, 133.0 at most) | **Met: the rim adds nothing** | Seat plane z -73.000 and rim top z -59.320, the same as r3. `python3 params.py`: nominal 127.60; its worst case 133.226 is r3's head point P-14 (head package, brief 10.31 item 6), not the rim |
| 10.15 air path, glass, boards unchanged | **Met** | see the r3-release comparison above; S1, S2, S3 and the glass are the r3 solids (RIM-K1, RIM-18 confirmed by my pair check: 0.0000 mm3 in all 20 pairs except the modelled thread) |
| 10.14 item 4: one band, at most +40 g | **Met** | outer band identical to the released r3 file; rim metal and screws **+1.3 g** (seat 185.16 g, top 68.74 g from the read-back volumes) |
| 10.23 item 5: head 0 to 0.3 under flush | **Met for the catalogue head** | 0.20 on the solid (0.18 drawn + 0.02 drawn off the cone); 0.07 to 0.26 by tolerance. See F8 for a head at the ISO limit |
| 10.30 item 1: S1 opaque red, two sheets | **Partly** | Model: S1 is drawn opaque red (alpha 1) and its text says so. Purchase list line 12: still the **transparent** Amazon sheet B0F3WNLBFZ, quantity 1 (F2) |
| 10.30 item 2: the +-0.05 tolerances on the drawings | **Not met yet** | They are in the two parts' `notes` only; `lid_drawings.py` still holds the r3 specs of M-D02 and M-D05 (F1) |
| 10.30 item 3: `csk_seat()` corrected | **Met** | `fasteners.csk_seat("92125A128", 0.2)` returns 6.80 |
| 10.30 item 5: one line in the order guide on what hiding the heads costs | **Not done** (order guide, other owner) | not in `proto/order/ORDER_GUIDE.md` |
| 10.30 item 6: screw at the middle of the stadium boss; flat-bottomed hole allowed; 0.85 under the seen face | **Met** | boss section centroid on the screw axis (0.000 off); note present in M-D05's notes; drill point 0.949 under the seen face |

---

## 2. Findings

### F1 MAJOR: the two rings' drawings are still r3 drawings
- **Evidence:** `lid_drawings.py` specs "M-D02" and "M-D05" (lines 271 to 316) still say "12 x M3-6H THRU in the webs on dia 296.0", "12 holes dia 3.4 on dia 296.0 ... countersunk 90 deg from the top, dia 6.5", "web 6.5 wide" (via `lid_rim.pocket_half_angle()`), and carry none of the +-0.05 tolerances, the thread note or the acceptance test of R4_rim section 7. A drawing regenerated now would show the r4 solids with r3 text. The hand-over says so itself (section 8).
- **Row that hides it:** RIM-29/31 reports "ok" but measures only the strings in `Part.notes`, not the drawings that the definition's rows 29 and 31 name.
- **Fix:** rewrite both specs to R4_rim section 7 (M-D02 notes 1 to 10, M-D05 notes 1 to 8), with views: a section through a screw, a section through a stop web, a plan cut at z -65 at a bay, the countersink from below, the top ring's boss from below; use `lid_rim.pocket_end_angles()` (2.572 / 3.442 deg). Regenerate the two PDFs and read them back. **Do not send the r3 PDFs to JLCCNC.**

### F2 BLOCKER for the order package (not the model): the pan silicone on the purchase list is transparent, quantity 1
- **Evidence:** `proto/order/PURCHASE_LIST.md` line 12: "Amazon Transparent Silicone Rubber Sheet Food Grade 500 x 500 mm, B0F3WNLBFZ", quantity 1. The fastener lines do not yet name 92125A128. RIM-35 FAILED. Through a clear sheet the twelve heads, paper squares and sealant rings show from below: the founder's note and brief 10.30 item 1 are not met on the real lid.
- **Fix (purchase-list owner):** line 12 an opaque red (or black) 2.0 mm sheet, 200 C or more, food grade wanted, 350 x 350 mm or larger, **quantity 2**; if no food-grade opaque sheet is found, the line's own alternate (SOFIALXC red 2 mm, B0812YRSVZ, not stated food grade) is allowed by 10.30 item 1 and the list must say so. BP-17: McMaster-Carr 92125A128, 1 pack of 100. Also correct the stale comment for S1 in `part_style.py` (it names a Zoro sheet).

### F3 MAJOR: the assembly guide still describes the r3 rim
- **Evidence:** `proto/guide/ASSEMBLY.md` step 6: "start all 12 x M3 x 10 countersunk screws ... (2.0 key from above)", top ring "countersinks up"; the cleaning line says "stand the lid on its edge for a minute", the definition says "hold it upside down for five seconds" (the vents drain only that way up). None of the definition's checks (short-arm grip, bank card, paper strip, step 7b+, tape tick, sealant rings, board of 340 mm and 4 to 5 kg, spare ring) is in it. RIM-36 FAILED (9 of 10 items missing).
- **Fix (guide owner):** take over R4_rim sections 6.1 to 6.4 as written.

### F4 MINOR: at the stop, the boss's root radius meets the stop web's 0.5 edge break; with the root at its largest it rides up the break
- **Evidence (`vr_measure.out`, TURN):** turned clockwise from 3.0 mm before its place, the ring touches nothing until **0.25 mm** past it; the first contact point is at z -61.82, the foot of the stop web's 0.5 x 45 break, at the same step as the boss face touches the web. In the section plane the root R0.5 and the break 0.5 are exactly equal, so the root's tangent line meets the break's top edge when the boss face arrives. With the drawing's root **R0.6** (R0.5 +0.1 / 0) and the break at 0.5, the root reaches the break first (by about 0.07 mm normal to the break) and the ring climbs onto it at that boss when it is turned firmly.
- **Same cause across the channel:** root R0.6 and bosses 0.15 out of place leave **0.000** between root and wall break at the plate's underside (no overlap). RIM-25 reports 0.024 and RIM-08 reports 0.198 because both rows stop measuring 0.001 below the plate, just short of the root's tangent line; on the solids the nominal value is **0.177 to 0.184** (limit 0.15: still met).
- **Effect:** small (the ring may sit a few hundredths high against its stop until the screws pull it back 0.25 mm, which the guide already asks for), but the definition's rows 8, 25 and 26 claim a margin the solids do not have.
- **Fix:** break the stop web's bay-face top edge **0.7 x 45 +0.1 / 0** (the walls keep 0.5, so the lands of RIM-27 do not change; the stop web's flat top shrinks from 1.8 to 1.6 at mid-channel). Then the boss face always stops first (0.07 at the worst). Correct RIM-08 / RIM-25 to measure up to the plate (z -61.32).

### F5 MINOR: the boss's bending under a circle mismatch is larger than the definition's figure if the rings do not slide
- **Evidence (`vr_extra.out`, MISMATCH):** with the screw circles 0.05 apart on the radius (the drawings' limit) and both rings free to change size, the side force on a boss is **214 N** (springs from the solids: top ring hoop 6,259 N/mm, seat ring hoop 17,717 N/mm, boss 58,156 N/mm per screw) and the boss sees **101 MPa** nominal, 177 MPa at the R0.5 root (definition: 245 N, 113 / 198 MPa: agrees). If clamp friction stops the rings from sliding, the head rides up its cone and pushes with up to 0.74 x the tension: **783 N, 233 MPa nominal, about 410 MPa local at the root (est.)**: local yielding at the root, nominal 3 to 16 % under yield.
- **Effect:** none likely: the 6H / 6g thread's play (0.01 to 0.10 mm on the radius) absorbs most of 0.05, and a one-time local yield at a root in 6061 is not a crack. But it is why the +-0.05 on both circles (brief 10.30 item 2) must not be relaxed.
- **Fix:** none in the model. Add one line to the drawing notes: "the two screw circles are a pair: +-0.05 is not negotiable"; if the shop refuses +-0.05, ask for the two parts' hole circles to be measured and sent with the parts.

### F6 MINOR: the hot clamp increment is 1 to 3 times the definition's estimate
- **Evidence (`vr_extra.out`, HOT):** aluminium against stainless over the 4.7 mm between the head's cone and the middle of the thread: 0.0053 mm at a 180 K rise; with a clamp stiffness of 60 to 120 kN/mm (est.) the tension rises **+320 to +640 N** (definition: +200 to +300). At 1,059 + 640 = 1,700 N the boss carries 82 MPa (long-time yield at 204 C about 103 MPa, definition's value) and the thread is near its hot strip load (about 1,900 N at 204 C, definition's est.).
- **Effect:** the definition's conclusion stands (on a gas flame at the top of its range the thread creeps until the tension falls; nothing opens), with less margin. UNCONFIRMED either way.
- **Fix:** none in the model. The guide's gentle grip (0.4 to 0.6 N m) and the paper-strip check after the first gas cooking stay essential; say in the guide "on gas, aim for the lower end of the grip".

### F7 MINOR: two check rows measure tool shapes, not the solid, and the "no wall under 0.8" statement is not true as written
- **Evidence (`vr_extra.out`, WALL):** on the read-back seat ring the nearest free surface to the countersink cone is the **pad top round the hole: 0.752** (it is the 0.75 plain hole of R4_rim 4.2; 0.60 with the countersink at dia 6.9 and the pad at 1.15). RIM-16 reports 1.44 / 1.13 / 2.68 because it measures to the cutters' shapes; on the solid the gland-corner value is 1.250 and the nearest outside surface is the root R2.0 at **1.995** (all fine).
- **Effect:** none: a 0.75 land round a hole in a 2.45 mm pad is not a thin wall, and the head bears on the cone (about 55 MPa at 1,059 N). Only the record is wrong.
- **Fix:** RIM-16 to measure on the solid (cone faces to the bay floor, pockets and outside), and the definition's sentence "No wall under 0.8" to read "the plain hole above the countersink is 0.75 (0.60 at the worst): accepted".

### F8 MINOR: a head at the ISO 10642 limit would sit only 0.04 under flush (definition 4.1 already says so)
- **Evidence:** McMaster's table gives 6.0 x 1.7 (UNCONFIRMED, page not opened). ISO 10642 allows a head height up to 1.86 (sharp diameter 6.72): in the dia 6.8 countersink it sits 0.04 under nominal and up to about 0.10 proud at the worst. A proud head is a 0.1 mm bump in S1 on the 12 in pan's seal line.
- **Fix (for the lead):** keep dia 6.8 if the founder's "check before you pay" confirms 1.7 on the page (the bank-card check finds a proud head at assembly); otherwise dia **6.9 +0.1 / 0** (the catalogue head then sits 0.25 nominal, 0.12 to 0.31 under: 0.01 beyond the 0.3 of brief 10.23 item 5).

### F9 MINOR: shared files for integration
`lid_checks.py` L7 rows (r3 screw-from-above rows; they fail on r4), `checks.py` ALLOWED and KEYS, `part_style.py` titles, `revision.py` r4 entries (M-D02, M-D05, BP-17, S1), and the `_r2` file names in `order.py` rows M-D02 / M-D05: the hand-over section 7 gives exact changes. I checked its proposed ALLOWED change against the solids: the screws touch only the top ring (11.015 mm3 each, all inside dia 3.0) and never the seat ring (0.000 mm3, 0.014 mm off the cone). Correct.

---

## 3. What I verified as correct

### 3.1 STEP round trip (my own export and read-back, `vr_measure.out`)

| Part | Solids | Valid | Volume model -> read back | Faces |
|---|---|---|---|---|
| M-D02 seat ring | 1 -> 1 | yes | 68,579.48 -> 68,579.20 mm3 (-4.0 ppm) | 395 -> 395 |
| M-D05 top ring | 1 -> 1 | yes | 25,460.36 -> 25,460.36 (0.0 ppm) | 200 -> 200 |
| BP-17 screws | 12 -> 12 | yes | 850.89 -> 850.89 | 156 -> 156 |
| S1, S2, S3, M-D01 | 1 each | yes | equal (0.0 to -0.2 ppm) | equal |

No face under 0.05 mm2 on either ring (no sliver). Shortest edges: 0.10 mm on the seat ring, 0.42 on the top ring (the boss end chamfers, 0.3 x 45).

### 3.2 Fits, at all 12 screw places, on the read-back solids

| Fit (definition section 5) | Measured, all 12 places | Definition |
|---|---|---|
| Boss to gland wall / outer wall / stop web | **0.250 / 0.250 / 0.250** | 0.25 |
| Boss end to pad | **0.230** | 0.23 (0.18 to 0.48 with tolerances: recomputed, agrees) |
| Root R0.5 to the bays' 0.5 breaks | **0.184** (0.177 in the section) | 0.20 claimed; limit 0.15 met (F4) |
| Top ring against seat ring | **0.000 mm3** | <= 0.02 |
| Head under the underside | **0.180** drawn + 0.020 off the cone = **0.200** | 0.20 |
| Screw head to its countersink | 0.014 mm normal (the 0.02 drawn gap), 0.000 mm3 | 0 |
| Shank in the dia 3.4 hole | 0.20 per side (0.07 where the head's cone enters the hole) | 0.2 |
| Screw in the top ring | **11.015 mm3**, all inside dia 3.0 (thread) | about 11 |
| Screw tip | z -62.82 (-62.80 seated): 1.00 to the end of the full thread | 0.98 |
| Thread wall: drill to boss outside | **1.150** -> 0.85 to a dia 3.10 thread major | 0.90 nominal / 0.80 least |
| Drill point to the seen face | **0.949** | >= 0.85 |
| Stop web at mid-channel | **2.499** | 2.5 |
| Countersink to S2's space / to the brim's root | 1.250 / 1.995 | >= 0.8 |

### 3.3 Pictures (read-back parts; all opened and looked at)

| Picture | What the founder would see | What I saw |
|---|---|---|
| `vr_01_above_full` | whole lid rim from above at 50 deg | one clean band; top face plain, no hole or mark; even V-line at the joint |
| `vr_02_side_eye` | side at eye level | band, V-line, brim, a thin red line of S1 underneath; nothing else |
| `vr_03_below_full`, `vr_04_below_close` | from below, S1 on | only red silicone and the lips; no head, no outline of one |
| `vr_05_joint_low` | joint line at 2 deg, screw place centred | an even V-line; nothing of the boss or bay shows (the outer band is the released r3 solid: 0.0000 mm3 difference) |
| `vr_06_top_close` | top face over a screw, raking light | plain face; no witness of the blind hole |
| `vr_11_through_glass` | down through the glass at the rim | top ring, gland wall, tube and S2 as r3; bosses hidden behind the gland wall |
| `vr_07`, `vr_08`, `vr_14` sections | through a screw, a stop web, along the screw circle | boss hanging 0.25 from both walls and the stop web, 0.23 over the pad; screw from below, head under S1; drill point 0.95 under the face; stop web full height under the top ring |
| `vr_09`, `vr_13`, `vr_15` seat ring alone | bay, pad, hole, step to the pocket | clean; the 0.5 break tapers into the pocket's 0.2 break along the round end (machinable with the same chamfer tool) |
| `vr_10` top ring alone from below | stadium boss | root R0.5 all round, end chamfer, lead-in: clean |
| `vr_12` below, S1 removed (service) | head in its countersink | head 0.2 under, hex socket clean |

Nothing loose, cut off, see-through or out of place. The short ticks along rounded long edges (`vr_05`, `vr_06`, `vr_13`) are the renderer's triangle seams: they sit on faces that are identical to the released r3 file.

### 3.4 Assembly, use and service walked on the solids

| Step (definition 6.2) | Check | Result |
|---|---|---|
| L4 to L6: seat ring, S2, glass, tube | as r3 (same solids) | 0.0000 mm3 in every pair |
| L7: top ring lowered at 2.0 mm before its place (tape tick 1 to 3 mm), dz 10 -> 0 | common volume with the seat ring, and the whole ring with the tube and the glass | **0.0000 mm3** at every height; ring 0.960 above the tube, 2.049 from the glass |
| L7: turned clockwise to the stop | 0.10 mm steps from +3.0, 0.01 mm steps from +0.2 | **0.0000 mm3 until 0.25 mm past its place**, then contact (boss on stop web; F4) |
| L7 with the ring pushed against one wall (+-0.24 radial) | the same sweep | 0 until 0.08 mm past its place: the stop simply comes earlier; never before the place |
| L7a / L7b: screw from below along its axis, dz -12 -> 0 | common volume with the seat ring / top ring | **0.0000** with the seat ring all the way; with the top ring only the thread once the tip is in the boss (0.22 -> 11.02 mm3) |
| L7b: screw started with the ring at its stop | hole radial room 0.20 against 0.25 offset | the tip (chamfer to dia 2.5) enters the dia 3.3 lead-in; the ring moves back 0.05 as the guide says ("do not hold the ring against its stop") |
| L7b: 2.0 hex key from 80 mm below, 12 axes, S1 not yet on | common volume with any part | **0.0000 mm3** |
| L7c: S1 bonded over the heads | S1 against the rings and screws | 0.0000 mm3; S1 covers every mouth |
| Lid lifted by the head (10.17 case) | weight that can hang on the screws | seat ring, S1 and S2 (281 g) x 3 = **0.7 N per screw** against 309 N of least tension |
| 50 N sideways push, 5 N m twist (10.17, 10.19) | load path | through the glass, tube, gland wall and S1 to the pan; the screwed joint carries none of it |
| Service: open the rim (6.3) | key path from below once S1 is peeled | free (as L7b) |
| Cook: drain (6.4) | one breather slot per compartment (stop web to stop web), slot floor 0.3 under the plate | drains with the lid upside down |

### 3.5 Strength from the solids (`vr_extra.out`)

| Item | Recomputed | Definition |
|---|---|---|
| Screw tension, 0.4 N m dry / 0.5 N m / 0.6 N m greased | 309 / 617 / **1,059 N** | 309 / 617 / 1,059 |
| Long arm of the key (1.5 N m) | 2,648 N: can break a 70 ksi screw (2.4 kN); still under the thread's 4,616 N | as definition 6 (the grip matters) |
| Thread strip at 4.02 mm engaged | shear area 22.30 mm2, **4,616 N = 4.4 x** | 4,616 N, 4.4 x |
| Boss tension at 1,059 N | net section 20.71 mm2 on the solid: **51 MPa** | 20.9 mm2, 51 MPa |
| Boss bending, circles 0.05 apart | 214 N, 101 MPa (rings free); up to 783 N, 233 MPa (F5) | 245 N, 113 MPa |
| Boss second moments (mid-height face on the solid) | 44.42 mm4 across the channel, 90.84 mm4 along it | - |

### 3.6 Manufacture
- **Process rules (`fits.PROCESS["CNC_AL"]`, R1 6.3):** smallest metal 0.75 (plain hole land, F7), 0.85 (thread wall, nominal), 0.949 (floor), 1.2 (web, walls, unchanged), 2.5 (stop web); new inside corners R0.5 (pad floor, boss root); pocket depth 1.6 x width; channel cutter dia 5, 8.48 deep (1.7 x dia).
- **Tool access:** seat ring set-up 1 from above (bays, pads, chamfers, holes), set-up 2 from below (recess, countersinks, picked up on the holes); top ring set-up 1 underside up (bosses 7.0 high with a 0.5 corner-radius cutter, blind holes), set-up 2 top up. No undercut on either.
- **Tolerances at every fit** are on the parts' notes and agree with definition section 5; they are not yet on the drawings (F1).

---

## 4. Verdict

**The model of the rim is done; the package is done after the listed corrections.** The STEP files carry exactly the closed
definition: the twelve heads are hidden under the pan silicone, the top face is unbroken, the exact McMaster screw is in the
model, nothing that holds the glass or seals the pan changed (0.0000 mm3 against the released r3 files), and every fit,
sweep and strength figure holds on the read-back solids.

Before the rim is ordered: **F1** (the two drawings, this package's last step) and **F2** (purchase line 12 opaque, quantity 2;
BP-17 = 92125A128) must be done; **F3** (guide) before it is assembled. F4 (stop web break 0.7) is a small drawing and model
change I recommend; F5 to F8 change no geometry.

**For the lead to rule:** (1) F4: stop web break 0.7 x 45, or accept riding at the stop with a root R0.6; (2) F8: countersink
6.8 (with the page check) or 6.9; (3) whether RIM-35 / RIM-36 stay in the rim module or move to the integration check.
