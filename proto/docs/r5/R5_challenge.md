# Challenge of the R5 design: what breaks before anyone models it

STATUS: complete (31 December 2026). Checked: `R5_DESIGN.md`, its drawings, `R5_geom.py`, `R5_draw.py`, `R5_numbers.py`, the audit, the three judges' reports, and the r4 and research files named below. Nothing was modelled, printed or quoted.
Every number marked calc comes from `R5_challenge_checks.py` in this folder (run `python3 R5_challenge_checks.py`). est. = estimate. UNCONFIRMED = nobody has checked it. Sizes in mm. "r" is the distance from the centre line, "z" the height above the glass at the edge of its hole. "The document" is `R5_DESIGN.md`.

---

## 1. The answer on one page

**The idea survives. The dimension table does not.** Dropping one sealed fan unit through the glass and using the filter cap as the nut is right: the part count, the height sum and all the main air openings are as stated. But four places cannot work with the sizes given, and two of them (B2, B3) carry a safety promise. **Do not start CAD until section 3 is redrawn.** All four can be cured with shapes, without a new part and without a taller lid.

| | Blocker | In one line |
|---|---|---|
| **B1** | The joint that holds the glass has no give | It must swallow about +-0.6 of normal error (calc) and has 0.3. With the 4.2 thick glass that the drawing still allows it is 1.3 too tight |
| **B2** | The inner lock | It cannot be opened by hand, and it does not check itself: a half-closed lock lets the filter in with about 0.3 N of extra push per post (calc). This check is the reason why concept D was chosen |
| **B3** | The wires in the head | Three motor wires, 1.4 thick, must pass under the battery. That uses up all of the 1.4 of swelling room. The chosen terminals do not hold such wires; the ones that do are 1.5 too tall |
| **B4** | The filter's seal and lock ring | The basket's pips hit the filter flange (0.5 overlap), the filter's keys stand in the same place as the ring seal, and the seal needs 120 to 190 N to close (calc) |

**The five safety answers**

| Point | Holds? | Why |
|---|---|---|
| 1. Fast fan stop | **Partly** | The circuit is right. The bead's wires have no way in except across the spinning wheel (1.0 gap), and the hair-dryer test does not show that the hardware path works (M1) |
| 2. Handle | **Yes** | 12.2 all round, 19.2 in the scoops, 25 overhang (recomputed) |
| 3. Twisting cannot free the fan unit | **Partly** | True once the lock is home. But nothing reliable shows that it is home (B2), and the shelf that carries the glass is 0.34 to 0.8 thick (M2) |
| 4. Room to swell | **No**, as drawn | The wires use it (B3) |
| 5. Cannot slide off | **Mostly** | The steps work, but the "24 N" is never reached: a push at the head tips the lid at 14 to 17 N (calc) (M9) |

**What the founder asked for:** far fewer parts: **yes** (147 pieces down to 29, recounted). No bolts in sight: **yes**. Nicer vent: **yes**. Much cheaper: **yes for the prototype order** (less than half), **no for the product** (about 6 to 10 % per lid, calc and est.).

---

## 2. Recount

| | Document | My count | |
|---|---|---|---|
| Kinds of part | 23 | 23 | agrees (rows 1 to 23) |
| Pieces | 29 | 29 | 20 single + 4 + 2 + 3 screws |
| Fasteners | 9 | 9 | none visible on the assembled lid |
| Made to our drawing, prototype | 11 | 11 | 1, 2, 4, 5, 7, 11, 12, 13, 20, 22, 23 |
| Made to our drawing, product | 11 | **12** | the hole gasket (3) becomes our own moulding |
| r4 kinds removed | 52 | 52 | rows of section 12 add up; 73 - 52 + 2 = 23 |
| Jigs | 0 | **1 at least** | the glow seal (22) has no maker, it is always cast at home in a printed two-part mould. Up to 3 with the rim mould and the pleating tool |
| Overnight waits | 1 | **3 at least** | filter sealant, glow seal casting, and the sealant in the wire slot. 4 if the rim is cast |
| Build steps | 16 | **17**, plus the castings | sealing the wire slot is only in a footnote, not in the steps (M5) |

The corrected design should still be 23 to 24 kinds and 29 to 31 pieces (est.).

---

## 3. Blockers

### B1. The glass joint cannot take up real glass and real prints

**How it works in the document.** Six feet press on the soft strip above the glass. Twelve rib tips of the cap press under the glass. The cap's lock stops at one fixed height. So the distance from the feet to the rib tips is fixed, and only the soft strip gives: 0.3.

**What it has to swallow (calc)**

| Cause | Change |
|---|---|
| Glass 2.8 / 3.2 / 4.0 / **4.2** thick (4.2 is written in the document's own table 4.2) | -0.22 / +0.22 / +1.12 / **+1.34** |
| Dome 2 too tall or too low (also allowed) | +-0.21 |
| Lower body and cap, printed. R1 says **+-0.3**; the document quotes R1 as +-0.2 | +-0.3 each |
| Bow of the cap (the document says 0.3 to 0.8) | 0.3 or more |
| Strip thickness, waves in the glass | +-0.16, +-0.15 |
| **Together, for 3.0 +-0.2 glass** | **+-0.62 likely, +-1.58 worst** |

- r4 had the same problem and solved it: a threaded nut with 1.25 of travel, and a loose nozzle ring with 1.2 up and 1.0 down, because +-0.32 (likely) and +-1.10 (worst) were needed **even with machined parts** (`P1_r2_lid_group.md` 7.2). **R5 removed both parts, and the function went with them without a word.**
- **The strip is not the spring.** Six feet on a 1.5 thick strip are about 7 times stiffer (803 N/mm) than the cap (114 N/mm). Of the 0.3, the strip takes 0.04 and the cap bends 0.26. Clamp force 30 N cold, 15 N at 75 C, and less as nylon creeps (calc).
- **Too tight:** 4.2 glass needs about 164 N against the ramp. **Too loose:** 2.8 glass with prints 0.3 short leaves 0.22 of rattle.
- "All 12 ribs touch, trim with a file" is one evening for one lid. It is not possible for 1,000 lids.
- **The feet are drawn flat, but the glass slopes 16.8 degrees there.** A flat foot digs 1.3 into a 1.5 thick strip exactly at the hole edge, the weakest place of tempered glass.
- **The strip itself:** cut 289 long, its leg tips must reach 339, so they stretch 17 % (calc). It will want to pull itself off the edge.

**Fix**
1. One soft gasket with real travel: a hollow bulb under the feet, **1.6 travel, 15 to 30 N**. Cast it in a printed mould together with seal 22. This also cures the stretched strip. The part count stays.
2. Shorten the feet by what the bulb is taller. The height does not change.
3. Cone the feet to 16.8 degrees and keep them off the first 2 mm at the hole edge.
4. Take glass of 3.0 or 3.2 +-0.2 only (the quote request already prefers it) and strike "4.2" from the R5 table. That also saves about 0.5 of worst-case height. If a factory has only 4.0, a second cap with its lugs 1.1 lower is needed.
5. State the ribs' job as "at least 9 of 12 touch, gap 1.8 to 2.3".

### B2. The lock cannot be opened by hand, and it does not check itself

**Opening.** The two teeth click **outward** into windows of the tube. To open, each tab must move **inward** by 1.2. The hand is inside a smooth bore of dia 68.4. Fingers inside a bore can only push outward. The tab's inner face is flush with the bore, and behind it is a gap of 0.4. There is nothing to pull. "Pinch the two tabs" is not possible, so the glass, the rim and the cap can never be taken apart to wash.

**Self-check.** The document says: cap not home, tabs lean in, the filter's posts hit them, the filter stays 8 proud. But (calc):
- the post is a strip 12 x 1.5 and 26 long. Its tip bends sideways with **about 1 N per mm**;
- it does not hit a step. It meets a slope of 6 degrees and has to give way by 0.7;
- that takes 0.7 N sideways, or **about 0.3 N of extra push** per post. Nobody will feel it. The filter goes home and the basket goes on, over an open lock.
- "The lock cannot open, whatever is twisted or pulled" fails for the same reason: the posts add 0.7 N to a tab spring of 3.6 N.

**One of three.** The cap has 3 lugs at 120 degrees and 2 teeth at 180 degrees. It goes in three ways, and **only one of them reaches the windows**. In the other two the lugs sit home, nothing clicks, and the check above does not warn. r4 had marks on the cap that could be seen through the glass; they are gone.

**Fix**
1. Give each tab an ear to pull, about 3 inward and 6 wide, near its upper end. Notch the post round it.
2. The underside of the ear is a **square step**. With the tab leaning in, the end of the post meets it head-on (1.0 overlap or more).
3. Ribbed post (T shape, rib 4 deep): more than 10 times stiffer (est.). Tie its foot to the frame ring, not to the 0.8 spokes.
4. Uneven lug spacing (for example 0, 110, 235 degrees) so that the cap goes in one way only.
5. One mark on the cap's edge and one on the drum foot, seen through the glass.
6. **Test before anything else is printed:** cap, tube end and filter frame. Try to fit the filter over an open lock with 50 N.

### B3. No way for the wires, the wrong terminals, and no swelling room left

- The motor's leads are 22 AWG, **about 1.4 thick** over the insulation (R6). They come up in the middle of the head, under the battery. The document never says how they get past it.
- To the left and right there is no way: the pack ends at 28, the scoop wall begins at about 28.4. They must run about 35 to the front or back **between floor and pack**.
- The free height is 7.4 - 0.6 - 5.4 = 1.4. With the wires: **0.0** (calc). A wire pressed into a soft battery cell is itself a hazard. Safety point 4 fails as drawn.
- **Terminals.** The document takes the WAGO 2059 class, 2.7 tall. Our own research R8 rejected it: made for **solid** wire; "stranded silicone motor leads would not hold reliably in it". The type R8 recommends (2060) is **4.5 tall**; the room is 3.0.
- **Height is no way out.** The worst case is 132.4 of 133.0. One fix by height gives 133.8, both give 135.3 (calc).
- The board drawing has no notch for the five wires (gap to the wall 1.0).
- Nothing holds the pack down. Turned over for a filter change, 40 g drops 1.0 to 1.4 onto the board.

**Fix**
1. A trench in the head floor from the neck to the back, 10 wide and 1.6 deeper than now. It shows as a soft swell under the head at the back, where no finger goes. Close it with a strip of tape before the pad goes in.
2. Type 2060 terminals **under** the board in the free space behind the pack (10 long, 7.4 high), as r4 had them. The board then has parts on both sides: about USD 25 to 50 more for two (est.).
3. A second soft pad on top of the pack at its two ends, so that it neither rattles nor loses its room.

### B4. Filter, ring seal and basket do not fit together

| Clash (from table 4.2) | Number |
|---|---|
| Basket pips reach in to r 72.7. The filter flange goes out to r 73.2, and the pips must pass it every time | **0.5 overlap** at three places |
| The same pips scrape ring seal 9, which reaches to r 73.6 | 0.9 |
| The two keys on the filter flange (z -29.7 to -23.2, in skirt notches r 70.9 to 73.6) stand in the same place as ring seal 9 (r 70.6 to 73.6, z -29.9 to -26.9) | the keys cut the ring |
| The skirt's end is the sealing face, but it has 2 notches 6.6 wide and 3 groove mouths | 5 breaks; about 0.3 L/s if the notches stay open |
| No groove is given for ring 9 | it falls out when the basket is off |
| Squeeze of ring 9 is 0.3; four parts at +-0.3 add up to +-0.6 | it may not touch. **A gap of 0.2 lets about 10 % of the fume pass the filter** |
| Force to squeeze a solid 3.0 cord by 10 % | **118 N (50 A) to 194 N (60 A)**. r4's rule was 40 N at most by hand, and r4 dropped a full ring of tube at its nozzle for this very reason (`P1_r2_lid_group.md` 4.6) |
| Torque to turn the basket against that | 1.7 to 5.6 N m, on a greasy ring 150 across that nobody can span with one hand (hand length 160 to 205, K14) |
| **Ring seal 10**: its top is at z -12.3, the tube ends at z -12.3 | **squeeze 0.0**. By the document's own figure the open gap costs 0.55 of 4 L/s |

**Fix**
1. Pips outward on the cap, L-slots through the basket's steel wall. Nothing then points inward. It also takes the grooves out of the cap's mould.
2. No keys on the flange: make the two posts unequal in width.
3. The seal belongs on the **cartridge**, as in r4: a soft hollow or sponge profile with 1.0 or more of travel and **40 N at most in total**. It is changed with the filter, so a tired seal never stays in the lid.
4. Skirt end unbroken. Ring 10 raised to z -13.0 (0.3 squeeze).

---

## 4. Major findings

**M1. The fire bead's wires, and a test that proves too little.**
- The bead sits at r 43.3, outside the wheel (r 40). The way up is a slot beside the motor (r 14 or less). Between them the two wires must cross the wheel in the **1.0 gap** over it. The document says only "lead its two wires up". A worn-through wire reads as open and stops the fan; two touching wires read as hot. So it fails safe, but the lid is dead.
- Build step 8 calls the hair dryer the proof. A dryer blows about 80 to 120 C at the vent (est.). Below 110 C the hardware can never trip. At 120 C it takes 6.8 s, but the software rule (85 C) stops the fan after about 3 s (calc). **The test passes with a dead safety circuit.**
- *Fix:* a groove 1.3 deep in a thicker roof (see M3), closed with sealant, for the two wires. A test mode (hold the button while plugging in) that switches the software rule off and blinks which path tripped. Test with the bead against a cup of boiling water plus one resistor that lowers the trip to 90 C, or with a hot-air gun set to 150 C.

**M2. The shelf that carries the glass is far too thin.** The tube ends at z -12.3 and the lug's underside is at z -11.5: **0.8**, and because of the 0.6 ramp only 0.34 at the lug's tail and **0.2** at the start. The document's own minimum is 1.2. Bending in the shelf: 22 MPa at 3 times the weight, 26 at the audit's 45 N (calc); limit 12. Only the lug was checked, not the shelf. *Fix:* lug 2.2 high instead of 3.0, shelf 2.0 at home and 1.4 at the start. Then 2 MPa at 3 times the weight, 10 at 200 N.

**M3. Lifting by the head bends the drum roof toward the wheel.** The whole lower lid (11.3 N) hangs on three posts in a 1.6 roof with no ribs, over 68 to 84 C air. Warm, the roof comes down by 0.23 to 0.57 at the wheel tip while the lid is held, and by 0.7 to 1.7 for a jerk of 3 times (calc). The gap is 1.0. The document does not check this. *Fix:* 2.4 roof or ribs of the same stiffness (jerk then 0.2 to 0.5).

**M4. Three of the four mouldings do not come out of a simple mould.** Concept D was marked down for exactly this fault, and the document says it is cured. The vanes are cured. These are not:

| Part | As drawn | Claimed |
|---|---|---|
| 12 Upper body | The neck is a closed chamber: dia 40 inside, but only a dia 22 hole in the head floor and the motor plate below. The core cannot come out. And each scoop is 3.5 higher than the edge in front of it: a slide pulling sideways is hooked in | "two side slides" |
| 11 Lower body | Between grille (top z 10.2) and bellmouth (underside z 11.0 and up) there is a hidden space from r 26 to 36 | "straight pull" |
| 4 Cap | Lugs 2.0 above the floor, L-grooves outside, teeth outside. Holes under the lugs would break the groove of ring 10 | "straight pull" |

*Fix:* open the head floor to dia 40 (heat: see M6). Let the scoop run out through the edge, so the notch is seen, or accept a fifth moulding. Make the grille a small snap-in disc (one more part), or shape its bars so that they join the bellmouth. Plan three slides for the cap. Tools then about **80,000 to 92,000** (est., +-30 %), not 72,000: 8 to 20 % under the old design, not 28 %. **The prototype is not touched by this: nylon printing makes all of it.**

**M5. An unsealed wire slot blows wet, hot air on the battery.** The slot is 3 x 8 between the exhaust and the head. With the wires in it about 18 mm2 stay open: about 0.05 L/s at 68 C (est.). Its dew point is about 57 C (sim, judge), the battery pocket is at 53 C: **water condenses on battery and board.** The sealant is only in a footnote ("not counted"), missing from the 16 steps and from the waiting time. *Fix:* a build step of its own with cure time, or better a small rubber plug with five holes (one more part, no wait).

**M6. The battery has less margin than "2.3 K".**
- All battery figures are for a **25 C kitchen** (r4's airflow runs); the document does not say so. At 30 C the same model gives **59.9 / 57.4 / 57.4 C** at Low / Medium / High, at 35 C it gives 64.0 / 61.6 / 61.6 (calc). The fan stops at 58, so in a kitchen of about **31 C** it stops at Medium during a long cook. r4 had the same weakness.
- With the neck opened so that it can be moulded (M4): 57.3 / 54.5 / 54.2 (calc).
- **Low does not really exist for long cooking.** It settles at 55.7, and the rule moves to Medium at 55. So "134 min at Low" is not a promise for one long run.
- The sensor on the board "reads about 2 K low". Uncorrected, the 58 C stop comes at 60 C, the cell's limit.
- *Fix:* say "25 C kitchen" in every table. Pass mark of test 2: 53 C at Medium in a 25 C room. Correct the sensor in software. Keep one measure in hand, for example a bright foil under the head (0.6 K, concept D).

**M7. The motor has lost its heat sink and its wheel its true centre.** r4 held the motor in an aluminium hat and an aluminium cup, in the exhaust air. R5 puts it between two nylon walls. The motor's own loss (0.72 / 0.99 / 1.73 W, r4 table 4.2) is not in the document's heat list. Rough balance: motor and hub screws at about 83 to 87 C, and **about 103 C with a full filter and the worst exhaust** (est., +-40 % on the rise). Nylon is good for 100 to 110; R6 advises against wheel screws in warm nylon. Also, a printed 1.5 bore is +-0.3 (R1): 0.15 off centre gives 1.35 g mm, against 0.21 allowed in r4: about 0.7 N of shaking at 113 Hz in the handle (calc). r4's balancing step is gone. *Fix:* print the bore at 1.2 and drill it 1.5. Metal washers under the wheel screws. Three small holes in the hub so that air goes through the motor. A balancing step with a bit of tape. Measure the hub with a full filter.

**M8. The head cannot be opened as described.** "A 2.5 flat tool through the USB opening frees the latch." The opening is 9.6 x 3.4 and the USB socket fills it (shell about 8.9 x 3.2, standard size, recalled): 0.3 free at the sides, 0.1 above. So the battery cannot be changed. Above the opening only 0.1 of wall is left (z 51.1 against 51.2). *Fix:* make the USB window an open notch that the glow seal closes. Give the latch its own slot, 3 x 1, inside one of the finger scoops, where nobody sees it.

**M9. Pan rim: the sizes are assumed, and the lid tips before it climbs.**
- The document's "10 in" pan is 259 across. A true 10.0 in pan (254, rim 3 wide) leaves **0.0** of free shift, not 2.5: the inner lip lands on the pan and lifts the lid. For 11.0 / 12.0 / 12.5 in: 1.7 / 4.4 / 2.2. For 26 / 28 / 30 / 32 cm: 3.0 / 2.0 / 2.0 / 3.5 (calc).
- "24 N to push it over a step": pushed at the head the lid tips at 14 N on a 10 in and 17 N on a 12.5 in pan (calc). Still almost 4 times better than flat sliding (3.8 N).
- *Fix:* measure the four pans first (test 1 already asks for it). Move the inner lip in to about r 120. Pass mark of the push test: at rim height, not at the head.

**M10. The order of use does not work as written.**
- Step 1: "hold the lid by its head and turn the basket down". Step 2: "lift the filter out" of the cap. But only the basket holds the filter. It comes down **with** the basket. r4's filter stayed in the lid by its lip.
- Turned over, the lid stands on a dia 88 disc. A push of about 5 N at the rim tips it (calc). The steel basket is at 92 to 117 C after cooking, and no waiting time is given.
- "The fat stays in its dish": the slots begin 0.55 above the dish floor. It holds about **3 ml** and spills at the first tilt (calc).
- The two finger bars are 2.5 high: too low to grip.
- *Fix:* write it as it happens: wait 10 minutes (est.), let the filter come out lying in the basket, swap it on the table. That is simpler than the text. Make the dish floor 1.5 deeper (about 11 ml, food room 28.5 instead of 30 on a 10 in pan, calc); starting the slots higher would cost inlet area. Say "never turn the lid over with the basket on".

**M11. Cost.**

| Claim | Check |
|---|---|
| Prototype USD 710 to 2,280 | Sum is right. But section 11 says the glass may need its own mould (300 to 1,500), and that is not in the table: **1,010 to 3,780**. r4's figure leaves it out as well, so the saving in money (about USD 2,200 in the middle) stands. The three tests add about 310 |
| Material "about 38", -10 % | Sum is right (38.05). The cartridge at 2.10 is under our own research R12 (2.5 to 4.0 at 1,000). With R12's figure: 38.4 to 39.9, **-6 to -9 %** |
| Tools 72,000, -28 % | See M4: more likely 80,000 to 92,000 (est.) |

---

## 5. Minor findings

| No. | What | Number | Fix |
|---|---|---|---|
| m1 | "Two flame barriers, not one" | Slots 3.0 wide do not stop a flame (gap needed about 2 to 2.5, recalled, UNCONFIRMED); r4 had 1.5 slots and two mesh layers. R5 has **one** real barrier | Two mesh layers, or say one |
| m2 | Mesh area 55 cm2 | Only the part inside r 50 is over the slots: 29 to 37 (calc). Still above 26. Wire 0.2 gives 47 % open, not 36 % | Correct the table; name the wire (0.25 gives 37 %) |
| m3 | Printed basket: slots close by up to 0.5 | 12.9 becomes 10.3. With the advised 3.4 slots it is 11.8, still under 12.9 | Order 3.6 slots (web 1.9), or measure and file |
| m4 | 36 lights in one even ring | The USB socket stands where one or two of them should be, so the back has a dark spot of about 13 (est.) | Shift the lights beside the socket; try it in silicone |
| m5 | Lights straight from the battery, two in series | At 6.4 V little voltage is left, at 8.4 V plenty: brightness falls as the battery empties | Correct it in software; check at 6.4 V |
| m6 | Lock windows open to the fresh-air ring | about 0.10 L/s of clean air is lost (calc) | Close round the tooth, or accept |
| m7 | Walls under the document's own 1.2 | filter spokes 0.8, cap hooks 1.0, wall behind the hook pockets 1.1 | 1.2, or JLC's yes to 1.0 |
| m8 | "Three hooks and one latch" on a round cap | Side hooks cannot swing in while the front one is the hinge | One hook in front, three snaps |
| m9 | Product: bodies welded together | The wheel can never be reached for cleaning or repair. Not in the "given up" list | Say so, or keep the three hidden screws |
| m10 | No fuse is named in section 8; only the bought pack's own protection board (rated 2 A or more, type not chosen) stands between cells and wiring | no trip current given | Name the trip current, or add a small fuse on the board |
| m11 | Head dia 94 | K14: weak above 85 to 90 for small hands (low confidence). Not in the "given up" list | Print it and try it. The hook grip helps |

---

## 6. What held

- **Counts and height:** 23 kinds, 29 pieces, 9 hidden screws. Stack 127.2 and worst case 132.4 follow from the table. r4 comparison sound.
- **All main air openings, recomputed from the table:** foot 19.5, ring 12.95 (about 12.6 past the lug housings), nozzle 9.13, basket 12.90, exhaust 13.85 cm2. Exhaust 30 degrees, lips 6.5 long, 18.1 above the air-in gap.
- **The vent:** 36 equal vanes on the lower body pull straight out of a mould. The body joint is hidden behind them. No column or screw crosses it.
- **Nothing fastened in sight** from above, from the side or through the glass. With the filter out, two wheel screws can be seen through the grille; that is acceptable.
- **The grip** is a real handle.
- **The principle of point 3:** the lock is inside. 5 N m gives 2.8 MPa on the teeth and 34 N on each body screw.
- **The fire circuit's principle:** the driver's off pin switches all six switches off in hardware (checked in R10). 110 C is 26 above the worst normal exhaust. The document says honestly that 3 s is not met.
- **Two cells in series without a step-up:** power, current and run time recompute (134 / 85 / 40 min).
- **The glass drawing is unchanged,** so the quote request that is out stays valid.
- **The document is honest** about the unproven rim, the small saving per lid and the missing airflow run of the exact shape.

---

## 7. Sizes to change before CAD

| Where | Now | Change to |
|---|---|---|
| Gasket under the feet | flat 1.5 strip, 0.3 squeeze | cast bulb, 1.6 travel, 15 to 30 N |
| Feet | flat | cone 16.8 degrees, shorter by the bulb |
| Glass thickness accepted | 2.8 to 4.2 | 2.8 to 3.4 |
| Lug / shelf | 3.0 high / 0.8 (0.2 at the start) | 2.2 / 2.0 (1.4) |
| Lug positions | 0, 120, 240 | uneven, one way only |
| Lock tabs | flush | ear 3 inward with a square step |
| Filter posts | flat 12 x 1.5 | T-shaped, unequal widths, no keys on the flange |
| Basket pips | inward on the basket | outward on the cap, slots in the basket |
| Ring seal 9 | solid 3.0 cord, 0.3 squeeze | soft profile on the cartridge, 1.0 travel, 40 N at most |
| Ring seal 10, centre | z -13.3 | z -13.0 |
| Drum roof | 1.6 | 2.4 or ribs, with a covered groove for the bead wires |
| Head floor | 1.6, closed | trench 10 wide, 1.6 deeper, to the back |
| Terminals | 2059 on top | 2060 underneath, behind the pack |
| USB window | 0.1 wall above it | open notch; latch slot in a scoop |
| Wheel bore | printed 1.5 | printed 1.2, drilled 1.5 |

A thicker roof takes 0.8 from the 12.2 finger height if it grows upward. In the scoops 18.4 remain. That is acceptable.

**Cheapest first test (about USD 30 to 60, est.):** print only the tube end of part 11, the cap 4 and the filter frame 7. They answer B1, B2, B4 and M2 in one evening with any 3 mm sheet between them.

---

## 8. Not checked

- No airflow run of my own. The runs quoted are the air judge's.
- Heat numbers use the judge's hand model or a rough balance (good to a few K at best). The motor figure is the weakest (+-40 % on the rise).
- Stiffness of warm nylon (700 MPa at 75 C) and of silicone (3.6 MPa) are estimates. Creep is only named, not calculated.
- The USB shell size, the flame gap and the hair-dryer temperature are recalled values, UNCONFIRMED.
- No price was asked for.

**Sources:** this folder; `proto/docs/P1_r2_lid_group.md` 4.4 to 4.6, 5, 7; `proto/docs/P1_architecture_r2.md` 4.2, 5.7; `proto/research/R1` 1.1, `R6` 7, `R8` 3.1, `R10`, `R12`; `research/K14_industrial_design.md` 2.2 to 2.4; `analysis/cfd/fix/fix_final.md`.
