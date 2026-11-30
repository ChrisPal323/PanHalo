# P1 round r4: review of the rim definition, lens "strength, physics and tolerances"

Independent audit of the numbers in `proto/docs/r4/R4_rim.md` (30 November 2026), before anything is modelled. Written by a reviewer who did not write the definition. Only the engineering numbers are reviewed; the other reviews of this definition are beside this file (`R4_rim_review*.md`).

**How it was checked.**
- `review/rim_physics/rim_geom_audit.py` builds the r4 seat ring and top ring a second way, from the definition's numbers. It uses plain sectors, cylinders and cones, not the definition's script. The r3 profiles come from `proto/cad/p1/lid_rim.py`, which is imported and not changed. It also builds a mock of r3 the same way, so that r4 is compared with r3 like for like. Then it measures sections, gaps, the closing turn, the metal round the countersink, section stiffness from the real cut faces, and masses. Output: `rim_geom_audit.out` and `.json`.
- `review/rim_physics/rim_calc_audit.py` recomputes the rest by hand formulas, with every input and its source listed at the top: threads, boss, clamp, heat, tolerance stacks, flatness, a drop, and the S1 sheet. Output: `rim_calc_audit.out` and `.json`.
- Tags: **(est.)** an estimate; **UNCONFIRMED** nobody has checked it.

**Material data used** (handbook values from memory, est.):
- 6061-T6/T651: E 68.9 GPa; yield 276 MPa; tensile 310 MPa; shear 0.65 x tensile.
- 6061 at temperature, after 10,000 h there (the cautious values): yield 262 / 214 / 103 / 34 MPa at 100 / 149 / 204 / 260 C. A shorter time at temperature leaves it stronger.
- Expansion: aluminium 23.6e-6/K, 18-8 stainless 17.3e-6/K, glass 9.0e-6/K (the same as the r3 script).
- Screw: either A2-70, which breaks at 3,521 N, or the "70,000 psi" that McMaster's tables print for 18-8 (R13 snippet), which breaks at 2,430 N. Which one 92125A128 is: **UNCONFIRMED**.
- The rim has no nylon. So the nylon limits of brief 10.15 (2.0 mm cantilevers, 3 / 12 MPa) do not apply. What does apply: "root radii of 0.5 or more on every loaded corner", "no wall under the process minimum" (0.8 mm in metal [R1 6.3]), and rulings 10.18 item 2 and 10.23 item 5.

---

## 1. Table: quantity / definition says / recomputed / limit / verdict

| # | Quantity | Definition says | Recomputed (method) | Limit | Verdict |
|---|---|---|---|---|---|
| 1 | Sizes that hold the glass, tube and pan range (seat ring outside the channel; top ring bore, thickness, faces) | Unchanged, 0.000 mm3 difference | **0.0000 mm3** volume in one part and not in the other. Top ring bore r 139.000 in both; gland wall face the same in both; hard stop z -61.320; lips z -72.000; outside r 164.500. Sections at 28 deg (pocket) and 13.5 deg (stop web): top ring 25.70 mm2 in both. Measured on my own solids | Unchanged (10.18 item 2, 10.14 item 4) | **Holds** |
| 2 | Pan range 10 to 12.5 in | Unchanged | S1 is the same part; the seat plane and the lips are unchanged (row 1) | Unchanged | **Holds** |
| 3 | Boss end to pad, nominal / with tolerances | 0.23 / 0.18 to 0.48 | 0.230 on the solids. 0.18 to 0.48 by tolerance. Clamping at 1 kN closes it 0.011 more; anodising changes it by 0 (two coated faces raise the ring, two close the gap). Least: **0.17** | > 0.10: the ring closes on the walls | **Holds** |
| 4 | Clamp: separating load against preload, per screw | about 20 N against about 800 N | Tube under the ring: 15.5 N at most (0.2 N/mm x 77.6). Flat drop: 49 N. Preload at 0.6 N m: **463 / 741 / 1,059 N** for friction 0.25 / 0.15 / 0.10 (countersunk cone friction included) | Preload larger than the separating load | **Holds, 30 times or more** |
| 5 | Thread strip load at the least engagement (4.02 mm) | 6,900 N (pi x 3 x L x 0.875 x 207 MPa) | **4,490 N** with the standard internal-thread shear area (22.3 mm2, M3 6H against 6g); the definition's area is 1.5 times too large | Above the screw's breaking load | **Holds at room temperature:** 1.28 times A2-70, 1.85 times a 70 ksi screw (not "1.9 times"). At 149 C it is 3,390 N, below the A2-70 breaking load |
| 6 | Thread engaged, nominal / least | 4.62 / 4.02 | 4.62 / 4.02 (same stack, re-derived) | 4.5 / 3.6 | Holds |
| 7 | Screw tip to the end of the full thread, least | 0.34 | **0.29** (my smallest ISO real head 5.54 sits 0.55 under; long screw, long boss, low ring) | 0.15 | Holds |
| 8 | Boss in tension (not computed by the definition) | - | Net area beside the thread 9.8 mm2 (boss 4.70 at its minimum, thread major 3.10). **76 / 108 MPa** cold at 0.6 N m (friction 0.15 / 0.10); 180 MPa at 1.0 N m; **131 MPa at 200 C** with the hot preload | Below yield: 276 cold; **103 to 111 MPa after long time at 200 C** | Cold: holds. **On gas it creeps and loses preload** (finding 5) |
| 9 | Hoop stress in the boss wall | 35 MPa at 1,000 N | 46 MPa at 1,059 N. Von Mises with the tension: 109 MPa | Yield 276 | Holds |
| 10 | Root of the boss | R0.2 at most | Peak stress at R0.2 (Kt about 2.3, est.): **326 MPa** at 1.0 N m, which yields locally. At R0.5 (Kt 1.75): 248 MPa | **10.15: R0.5 or more on every loaded corner** | **Does not meet the brief** (finding 2) |
| 11 | Boss wall, least | 0.90 | (4.70 - 3.10)/2 = 0.80, less 0.02 to 0.05 if the thread is off-centre in the boss: **0.75 to 0.78** | 0.8 [R1 6.3] | **Below the rule on paper** (finding 6) |
| 12 | Boss bending (side load on the thread, arm 4.3 mm) | - | First yield **647 N**, fully plastic 1,018 N. Side stiffness 58 kN/mm | - | See findings 1 and 7 |
| 13 | Countersink and holes on two circles that do not match (wedge of the head) | Not considered | A mismatch of 0.05 / 0.10 on the radius pushes each boss sideways with **245 / 491 N**. That bends the boss root at **105 / 210 MPa** without the root's Kt, and 241 / 482 MPa with Kt 2.3 at R0.2. The hole circle has no tolerance on the drawing: ISO 2768-m allows +-0.5 on dia 296.30 | Below yield | **Not held by the drawing** (finding 1) |
| 14 | Head under flush, McMaster 6.0 x 1.7 in dia 6.8 | 0.20 | 0.200 nominal; **0.124** with the angles at their worst (countersink 90 +-1 deg, head 88 to 90 deg); less up to 0.05 more for each 0.05 the head is off-centre in its countersink | 0 to 0.3 under (10.23 item 5) | Holds, if the positions are toleranced (finding 1) |
| 15 | Head under flush, largest ISO 10642 head (6.72 theoretical) | 0.04 | 0.040 nominal; **-0.048 (proud)** with the angle tolerances | Never proud | Fails, but only for a head that is not bought (finding 8) |
| 16 | Metal round the countersink (dia 6.9) | 1.44 to the pocket; 1.13 to the gland floor; 2.68 to the brim | 1.24 (my pocket has no R0.5 floor fillet, so it is the cautious value) / 1.13 / 2.68. 1.70 at the channel face | 0.8 | Holds |
| 17 | Metal over the drill point | 0.95 | 0.95 nominal; **0.80** with a short boss (6.90) and a thin plate (1.95) under the drawing's "7.3 MAX from the boss end" | 0.9 (the drawing's own note) | **The drawing contradicts itself** (finding 4) |
| 18 | Boss to wall, per side, least | 0.10 | 0.10 only if each wall face is held to +-0.05. As drawn, the channel faces are located only through the wall thickness (general +-0.10), and the countersink may be 0.1 off its hole after the part is turned over: **-0.10 on paper**. With the tolerances of finding 3: 0.125 | Greater than 0 | **Not held by the drawing** (finding 3) |
| 19 | Closing turn: travel to the stop web | 0.25 | **0.2499** on my solids (bisection) | 0.20 to 0.30 | Holds |
| 20 | Clamp gain when hot | +0.4 kN at 150 K | **+0.19 kN at 150 K; +0.28 kN at 225 K** (est.). The load path folds (walls up 8.6 mm, boss down 4.3 mm), so the net aluminium length equals the steel length, 4.35 mm. Joint stiffness about 46 kN/mm | Gets tighter, not looser | Holds (the definition's value is about twice mine; same sign) |
| 21 | Glass against the top ring's bore (r3 numbers, 4.1 / 4.2 / 9) | Unchanged | Smallest glass minus bore: 1.80 cold, 1.40 induction, 0.95 gas medium, **0.65 at the gas upper bound**. The same as r3, because no size changed | > 0.5 | Holds |
| 22 | Temperature difference between the two rings | - | Heat crosses the walls in about 1.0 s. It would take 71 K between the rings to close the 0.25 boss gap | - | No risk |
| 23 | Seat ring alone, out-of-plane I (series along the ring) | 494 -> 479 mm4 (-3 %) | From the cut faces: pocket 474 / 477, web or stop web 1,091, pad 467 (the countersink takes web away). In series: **502 -> 489 mm4 (-2.6 %)** | - | Agrees |
| 24 | Top ring between screws: sag under the tube's 0.2 N/mm | 0.03 | **0.032** (span 77.57) | 0.15 | Holds |
| 25 | Top ring flat within 0.5 in the free state, pulled down by 12 screws | "screws pull it flat" | Gap left between two screws: **0.03 (2 lobes) to 0.08 mm (3 lobes)** | Dry-fit check "no light anywhere" | **The check can fail on a part that meets the drawing** (finding 9) |
| 26 | Masses: seat ring / top ring / total change | 185.0 / 66.3 / -1.4 g | 184.8 / 66.3. Like for like on the mocks: seat -4.25 g, top +4.01 g; with the screws (7.8 -> 6.7 g): **about -1.3 g**. Method error: 0.16 g | +15 g | Holds |
| 27 | Lid dropped on its rim (0.9 m, 1.41 kg, 12.4 J) | Not treated | Thread axial load in a flat drop: 49 N per screw. Dropped on the band's edge (est.): a dent 0.45 to 0.8 mm deep, peak 17 to 40 kN. Joint's side capacity: friction 2.7 kN + 12 bosses at first yield 7.8 kN = **10.4 kN**. In r3, 12 screws in shear gave about 25 kN (est.) | No failure | Threads safe. Bosses may bend a few hundredths (finding 7) |
| 28 | S1 rings from the bought sheet | "four rings" (36 x 36 in sheet) | Purchase line 12 is now 500 x 500 mm: **1 ring** of dia 326 per sheet | One spare ring in hand | **Wrong**: buy 2 sheets (finding 10) |
| 29 | Torque that strips the boss | "the key's socket gives first" | 2.6 N m at friction 0.10. A 2.0 mm key and socket give way at about 1.5 to 2 N m (est.) | - | Holds |
| 30 | Screw while tightening at 1.0 N m, friction 0.10 | - | 351 MPa axial, 130 MPa twist, 417 MPa von Mises | A2-70 yield 450 MPa | Holds for A2-70. **A 70 ksi grade would yield** (finding 5) |

---

## 2. Findings

### F1. MAJOR: the countersinks and the bosses lie on two circles, and the drawing does not tie them together. A countersunk head then acts as a wedge and bends the boss.

**Evidence.**
- A 90 degree head in a 90 degree countersink centres the screw on the countersink.
- The screw's thread is held by the boss of the other part, 1.0 to 1.4 mm away.
- If the countersink's axis and the boss's axis are offset by d, the head touches one side of its cone first. It then sits higher by d, because at 45 degrees a sideways gap equals the same height.
- When the screw is tightened, that one flank pushes sideways with about 0.74 x the preload: up to 784 N at 0.6 N m.
- An offset that changes from screw to screw is taken up by the ring moving and bending between screws: about 65 N for 0.05 mm.
- An offset that is the same at every screw is different. If the countersink circle is a little larger or smaller than the boss circle, the ring must stretch or shrink in the hoop direction. The two rings together resist that at 4,900 N per mm, per screw.
- The result: **245 N per boss for 0.05 mm and 491 N for 0.10 mm.** That bends the boss root at 105 / 210 MPa, and 241 / 482 MPa with the R0.2 root's Kt. Add 85 MPa of tension at the root.
- What the drawing says now: bosses on dia 296.30 +-0.10. The holes on dia 296.30 have **no tolerance**, so ISO 2768-m allows +-0.5. Each countersink may sit 0.1 off its hole, and it is cut after the part is turned over (set-up 2).
- **Fix (numbers):** on both parts, dia **296.30 +-0.05** for the circle of holes and countersinks and for the circle of bosses. Each countersink **concentric with its hole within 0.05**. Each boss and each hole **within dia 0.05 of true position**.
- The worst offset left is 0.05: 245 N, which gives 105 MPa plus 85 MPa tension = 190 MPa nominal. That is under 276 MPa. With the stadium boss of F2 it falls to about 100 MPa.
- Add to the dry fit (6.1): "each head turns in smoothly to its seat and ends level or under; none stops off-centre in its countersink".

### F2. MAJOR: the boss root R0.2 does not meet brief 10.15 (R0.5 or more on every loaded corner), and the round boss cannot grow. Use a stadium boss with root R0.5.

**Evidence.**
- The root carries the whole clamp in tension (row 8) and every side load (rows 12, 13 and 27).
- At R0.2 the peak is 326 MPa at 1.0 N m (est., Kt 2.3). The definition chose R0.2 only so that the fillet clears the walls' 0.2 x 45 top-edge break.
- The channel is 5.30 wide and the boss 4.80, so a round boss cannot be larger: this answers the lead's C.1.
- **But the boss can grow along the channel:**
  - **Stadium boss 4.80 across x 7.00 along**: its clockwise end stays the R2.40 round centred on the screw's axis, so the closing turn and the stop web are unchanged. It reaches 2.2 mm counter-clockwise, over the pad and the pocket's round end, which are 0.23 or more below it.
  - Net tension area: 20.1 mm2, against 9.8.
  - Bending strength across the channel about 2 times; along the channel about 4 times (est.).
  - Mass +2.4 g. Machining is the same.
- **Root R0.5,** with the channel's top edges broken **0.5 x 45 along each bay only** (from the stop web to 4.0 past the axis). Checked on the profile:
  - The R0.5 fillet clears the 0.5 break even with the boss touching the wall.
  - Bearing left on the wall tops at the bays: 0.5 mm on the gland wall, 0.4 mm on the outer wall, plus the stop web. That is plenty for 7.8 MPa of mean contact pressure.
- Peak stress at R0.5: 248 MPa at 1.0 N m. With the stadium boss (root area 22.8 mm2): about 135 MPa.
- The other choice is the lead's written exception for a static aluminium corner (then say so in 10.15).

### F3. MAJOR: the channel faces are not toleranced where the bosses need them. The worst case on paper is -0.10 (boss into the wall), not the definition's 0.10.

**Evidence.**
- The drawing tolerances the gland face (dia 288.6 +-0.1), the outside (dia 304.00 +-0.05) and the channel width (5.30 +-0.10).
- The channel's own place is reached only through two 1.2 mm walls at the general +-0.10, so each face may be +-0.15 off.
- The countersinks (set-up 2) may be 0.1 off the holes (set-up 1), and the screws centre the top ring on the countersinks.
- Stack: 0.25 - 0.15 - 0.05 - 0.05 - 0.10 = **-0.10**.
- A boss that touches a wall at its side does no harm with the R0.2 root, which just touches the 0.2 break. With the R0.5 root of F2, it needs the 0.5 break.
- **Fix:**
  - "Channel faces: dia 291.00 +-0.05 and dia 301.60 +-0.05, in the same set-up as the holes."
  - Together with F1, the least gap becomes 0.25 - 0.025 - 0.025 - 0.025 - 0.05 = **0.125**.
  - The bay's round end centred on the hole's axis within 0.05 (not 0.1). The closing turn then ends 0.20 to 0.30 past the axis.

### F4. MINOR: the drill-depth note cannot meet its own floor.

**Evidence.**
- "Tap drill 7.3 MAX from the boss end" with a boss at 6.90 (allowed) and a plate at 1.95 (allowed) leaves **0.80** over the drill point.
- The same note asks for "at least 0.9".
- **Fix:** state the depth from the plate: "tap drill full diameter ends 0.30 or more below the top ring's underside, i.e. at most 7.30 from the end of a 7.00 boss; full thread 6.5 MIN from the boss end".
  - Least floor: 1.95 - 0.30 - 0.75 = **0.90**.
  - Lead for the tap: 0.70 to 0.80 (1.4 to 1.6 pitches). That is a bottoming tap (chamfer 1 to 1.5 pitches) or a thread mill.
- **Lead's C.1, the blind thread:** M3 tapped 6.5 deep is 2.2 diameters, an ordinary blind tapping job for a spiral-flute bottoming tap. A plug tap (3 to 5 pitches of chamfer) would leave 1 to 2 mm short. Drawing note 4 already names the tool and asks JLCCNC to confirm: keep it. **UNCONFIRMED** until quoted.
- Anodising narrows the pitch diameter by about 0.016 to 0.03, so a thread cut at the 6H minimum can bind. Note 5 (plug or re-tap) stays.
- Rinse the blind holes well after anodising: acid left in a blind hole stains the face. Add "rinse blind holes" to note 1.

### F5. MINOR: on a gas flame the bosses and threads creep and the preload relaxes. Fine at 0.6 N m; not at 1.0 N m; uncertain for a 70 ksi screw.

**Evidence.**
- The rim reaches 160 to 200 C on gas, and 245 C at the upper bound (r3 section 8).
- Hot preload: 1,059 + 225 = 1,285 N. That gives 131 MPa in the boss beside the thread, against yield 103 to 111 MPa after long time at 200 C.
- The thread strips at 1,900 N at 204 C. At 245 C it strips at 1,050 N, below the hot preload.
- So the clamp relaxes, by creep, to what the hot aluminium can carry. Cold, after that, 500 to 860 N is left (est.). That is still 30 times the separating load (row 4). It is self-limiting, not a failure.
- If 92125A128 is the "70 ksi" 18-8 grade, its yield is about 300 MPa (est.). A hard 1.0 N m (417 MPa von Mises, row 30) would then yield the screw.
- **Fix:**
  - Guide: "firm, not hard: short arm of the 2.0 mm key in the screw, the long arm between thumb and one finger (about 0.4 N m)". That gives 309 to 706 N cold and 96 MPa at 200 C.
  - With the stadium boss of F2: 46 MPa (0.4 N m) to 64 MPa (0.6 N m) at 200 C.
  - The order guide asks the founder to read the property class (or tensile strength) on the 92125A128 page. **UNCONFIRMED.**

### F6. MINOR: the boss wall is 0.75 to 0.80 at its worst, not 0.90.

**Evidence.**
- Boss dia 4.80 0/-0.10, thread major 3.00 to about 3.10 as tapped, and the thread up to 0.05 off-centre in the boss.
- **Fix:** boss dia **4.80 0/-0.05** (least wall 0.80; with the stadium boss of F2, 2.0 along the channel).

### F7. MINOR: a lid dropped on its rim. The threads are safe. The bosses are now the weakest part of the joint's side strength: about 10 kN, against about 25 kN in r3 (est.).

**Evidence (rows 4 and 27).**
- In a flat drop the threads see at most 49 N per screw: nothing.
- In a drop on the band's edge (0.9 m, est.):
  - The aluminium dents 0.45 to 0.8 mm.
  - The impact peak is of the order of 17 to 40 kN.
  - The part of it across the joint is of the order of 10 kN.
  - Friction plus 12 bosses carry 10.4 kN before the first boss yields.
- So a few hundredths of permanent bend in the bosses is possible. That costs nothing: the screws still hold, and the clamp is unchanged.
- The weak points stay those of r3: the 12.5 mm brim of 1.2 mm web and the glass's edge against the gland wall.
- With the stadium boss (F2): about 18 kN.
- The guide keeps the rule "carry the lid by its head".

### F8. MINOR: the countersink dia 6.8 is right for the bought screw. The claim that it suits "every head" is not right.

**Evidence (rows 14 and 15).**
- McMaster 6.0 x 1.7: 0.20 nominal, 0.12 at the worst angles; never proud. This meets 10.23 item 5 (0 to 0.3).
- The ISO 10642 theoretical largest head ends 0.05 proud at the worst angles. At dia 7.0 it would be under, but the McMaster head would then sit 0.30 to 0.35 under, outside 10.23 item 5.
- **Keep dia 6.8 +0.1/0** (the lead's acceptance stands). State: "only 92125A128 (or a head of dia 6.0 or less, measured on its page)"; "countersink angle 90 +-1 deg".

### F9. MINOR: the dry-fit check "no light between the top ring and the band anywhere" can fail on good parts.

**Evidence.**
- A top ring flat within 0.5 in the free state, pulled down at 12 screws, keeps gaps of 0.03 to 0.08 mm between the screws (row 25).
- The 12 breather slots (3.0 x 0.3) also show light if the gland-wall joint has any hairline gap.
- **Fix:** either drawing "flat within 0.2, free state" for M-D05 (gap 0.03 or less; cost UNCONFIRMED). Or change the check to: "a strip of ordinary printer paper (0.1 mm) does not enter the joint anywhere; a hairline of light at the 12 breather slots is normal".
- **UNCONFIRMED:** how flat a 2.0 mm ring comes out after 7 mm of a 10 mm plate is machined off one side. Ask JLCCNC to rough both faces and finish after unclamping.

### F10. MINOR, with a fact to correct (the lead's note): one S1 ring per bought sheet, not four.

**Evidence.**
- Purchase line 12 is now one 500 x 500 x 2 mm sheet (ASIN B0F3WNLBFZ). It gives **one** ring of dia 326 (500 / 326 = 1 in each direction).
- The definition's "four rings from the 36 x 36 in sheet" (6.3 step 6, 8.5 risk 3, 8.6 item 6) refers to r3's Zoro sheet, which has been dropped.
- **Fix:** **line 12 quantity 2 sheets** (one for the build, one spare ring in hand; about USD 30 more, est.).
- Correct 6.3 step 6 ("a new S1 cut from the second sheet of line 12") and risk 3 ("one spare ring").
- The guide says: opening the rim uses up S1; order a new sheet when the spare is used. A 3.0 mm sheet is not needed.

### Points checked and found right (no change)

- The metal-to-metal stop: the boss never lands on the pad (row 3).
- The pad holds the countersink: 2.45 of metal, of which 1.70 is solid at the channel face. Shear round it is 35 MPa at 1 kN.
- The screw cannot bottom (0.29).
- Twelve screws at 15 + 30k deg on the mid circle: 0.25 to both walls nominal.
- The stop-web turn: 0.25.
- Heat makes the clamp tighter: +0.2 to 0.3 kN.
- Glass-to-bore margin: 0.65 hot.
- Mass: -1.3 g.
- Stiffness of both rings: -2.6 % for the seat ring alone; 0.032 sag between screws.
- No nylon is used, so the nylon rules do not apply.
- The lead's eight acceptances of 8.6:
  - Items 1, 3, 4, 5 and 7 stand.
  - Item 2 (dia 6.8) stands, with F8's wording.
  - Item 6 stands with F10's quantity.
  - Item 8 adds the second sheet of line 12.

---

## 3. What I could not check, and why

1. **The real strength class and head of McMaster 92125A128.** The page cannot be opened from here and the web-search allowance is used up. I assumed A2-70 or 70 ksi, and a head of 6.0 x 1.7 with a 0.2 land. Open the page before ordering.
2. **Elevated-temperature data for 6061** are handbook values from memory (est.), taken at 10,000 h. Real cooking hours are fewer, so the real creep is smaller.
3. **Stress concentration factors** (Kt 2.3 at R0.2, 1.75 at R0.5) were read by eye from the shape of the standard shoulder-fillet charts (est.). No finite-element run was made.
4. **The drop** is an energy estimate with a crude crush law for an aluminium edge on tile. It gives the order of magnitude, not a force to design to. The glass's own impact on the gland wall is r3's and was not redone.
5. **Joint stiffness** (46 kN/mm) and the thermal preload gain are estimates of the VDI 2230 kind. The real temperature field on gas comes from r3's estimates (160 to 245 C), not from a measurement.
6. **JLCCNC:** the blind-tapping tool, masking of threads for anodising, flip-over registration, and flatness from 10 mm plate. All UNCONFIRMED until quoted.
7. My mock has no pocket floor fillets and no 0.2 edge breaks. The masses agree with the real r3 within 0.16 g, and the countersink-to-pocket distance is the cautious one (1.24 against 1.44).
8. I did not re-run the definition's own script, and I did not review the S1 bonding procedure, the paper squares or the look. That is the general review's job.

## 4. For the lead to rule

1. **F1:** tie the two circles together (dia 296.30 +-0.05 on both parts; countersink on its hole within 0.05). Take this before any drawing goes out.
2. **F2:** stadium bosses 4.8 x 7.0 with root R0.5 and a 0.5 x 45 break on the bays' top edges, or a written exception to the R0.5 rule for this static aluminium root.
3. **F3:** tolerance the channel's faces (dia 291.00 and 301.60 +-0.05).
4. **F5:** set the guide's torque words to about 0.4 N m.
5. **F10:** line 12 quantity 2.
