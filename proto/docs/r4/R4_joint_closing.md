# R4 joint: closing note of revision B

30 November 2026. This note closes `R4_joint.md` (twist-lock, fresh-air inlet, drum columns). The definition is now
**Revision B, closed**. Its scripts in `joint/` were updated and re-run. Revision A is in git (commit 8435574).

**Reviews used.** `R4_joint_review.md` (general; it arrived at 19:46, after this closing had started, and is fully
used), `R4_joint_review_physics.md` (physics), `R4_joint_review_hands.md` (hands). Also `LEAD_NOTES.md` section A and
the lead's answers to revision A's section 15 (brief 10.28).

**How decisions were checked.** Numbers are from `joint/r4_joint_calc.py` (preload, torque, tilt, strength) and
`joint/r4_joint_mock.py` (solids, sweep, keying, flow sections), both run for revision B. "(est.)" marks estimates.

## 1. The four decisions that changed the concept

1. **Sideways location: a metal pilot, not a cone.** All three reviews found that the locked drum could slide 0.3 to
   0.5 mm (0.6 to 0.9 at the worst print). Two reviews proposed a 45 degree cone on the seat faces. **Rejected, with
   the reviews' own measurement:** the nylon drum grows 0.35 to 0.39 mm more in radius than the aluminium hub between
   20 and 110 C (physics rows 27, 28). On a 45 degree cone that is 0.35 to 0.39 mm of height at every heat cycle. The
   0.09 mm down stop would be 0.45 mm hot, each ball would lose its 0.59 mm of push, and the worst-case height (132.98
   of 133.0 mm) would be passed by the print's radius error. **Replaced by:** the inlet sleeve M-F02 becomes a turned
   aluminium pilot sleeve that fits over a turned register on the hub's well rim: 0.05 to 0.10 mm radial, hot and
   cold. The same fit seals the fresh air, so the sponge ring and the slip ring are deleted.
2. **Down stop: the plunger's body, in a through hole, set from above against the hub itself.** One eighth of a turn
   back from touching: 0.09 mm. The print's tolerance is no longer in the chain.
3. **The hub's top is relieved between the blocks.** Without it, ball and steel body dragged on the black hub during
   the whole turn in the rigid setting (general F1, hands 2).
4. **No lip and no slit at the base ring; gasket G1 is black.** The lip hid the pale gasket by 0.04 mm and made a slit
   that held water.

## 2. Every finding

Class: B = blocker, M = major, m = minor. Decision: A = accepted, P = accepted in part, R = rejected.

### 2.1 General review `R4_joint_review.md`

| Finding | Decision | What changed in the definition, or the proof |
|---|---|---|
| F1 (B) rigid setting jams the turn | A, and more | Hub top flat only to r 44.2, then (44.9, 3.00) to (51.0, 1.23) between the blocks (2.1). Ramp 11 degrees long from z 2.20 (2.1). Setting by feel (13.2). The review's own fix (slope from r 45.5) was not enough: with the sponge gone the drum can ride 0.4 to 0.75 mm low on the free turn. Now: ball 0.69 clear (0.31 when 0.4 low), body 0.95 clear (0.2 when 0.75 low). Checks J10b, J10c |
| F2 (B) drum not located sideways | A, by option (c) in another place | Pilot sleeve on the well rim (1.1, 2.3). The review's ring over the lug ends cannot be put in: the feet reach in to r 54.6 below it. The cone options (a) and (b) are rejected (section 1 above). Check J18 |
| F3 (M) detent does not push onto the stop | A | Straight 15 degree flank, 1.5 long, ball resting 0.62 past its edge: 2.9 to 5.5 N onto the stop (4.3). Not the review's 20 degree cone pocket: a cone also wedges across the track, and the ball sits 0.33 mm further out when hot. Check J11 |
| F4 (M) torque over the limit at the rigid setting | A | No sponge and no slip ring rub any more; track at r 47.6. Nominal 0.48 to 0.89 N m at 20 C, 1.07 dry at 100 C (limits 1.0 and 1.3). With a 20 % strong spring 1.08 dry at 20 C: PTFE grease on the seats (0.78) is the care step (4.2) |
| F5 (M) 20 N at the head's top not met; carrying case | P | Everything is now computed at z 54.6 and the carrying case is in 4.4. Tilt starts at 13.1 N, not 20 N: three M4 plungers cannot give more. The movement is bounded at 0.06 mm. **For the lead**, point 1 |
| F6 (M) half spheres in the mock-up | A | Both `makeSphere` calls corrected; the detent is a prism now; ball rows are measured on true solids (9). Check J28 |
| F7 (M) boss too thin, closes on the post hot | A (the physics review's fix) | Boss dia 6.4 at r 47.6: 1.2 mm of nylon outside the thread; 0.80 to the post cold, 0.45 hot, 0.10 hot at the worst print (2.2, 2.5). Not the review's thinner post (1.9): thin posts read as tabs. The thread is tried on the test block M-X08 first; no M4 screw is added to the list |
| F8 (M) "snug then a quarter turn" breaks the screw | A | Guide text changed: short end of the key between thumb and one finger, until it stops (7.2, 13.1 D5) |
| F9 (M) gasket edge hidden by 0.04 mm only | A, differently | The lip is withdrawn. G1 is black and ends at r 53.7 (2.3, 6.1). The review's "G1 to r 53.0 with the lip" keeps the slit of F10 |
| F10 (M) slit cannot be cleaned | A | No lip, no slit (2.1, 6.1). Check J14 |
| F11 (M) plunger data and drive not confirmed | P | Through hole: either slot end works (13.1 D4b, 13.2). The data stay UNCONFIRMED: U1, U2 and **for the lead**, point 6 |
| F12 (m) part numbers, 18-8 screw | A | BP-70 = M3 insert, BP-72 = plunger, BP-16 = 91292A112 (10, 11) |
| F13 (m) hub spanner lies tilted | A | Stepped notches for the wider tongues (8.3); check J24. The engineer who models the hub changes the tool (brief 10.28) |
| F14 (m) vent holes seen through the seam | A | Black plug M-F04 on each boss (2.3); check J27 |
| F15 (m) the RTV layer moves | A | Text corrected: 0.07 mm hanging, 0.22 mm in a shock (7.2). Print note: pocket floor to joint face 2.70 +0 / -0.2 (8.2) |
| F16.1 (m) blade check on the ball | A | The flush check is gone: the plunger is set by feel against the hub (13.2) |
| F16.2 (m) root radii on the stop block | A | R1.0 at the stop block's roots and the shelf's root (2.2); check J3 |
| F16.3 (m) hub may turn in the glass | A | Cook's step: hold the rim or the basket (13.3, 4.2) |
| F16.4 (m) is the click heard | A | UNCONFIRMED U11; listen on the first hub |
| F16.5 (m) key block against its tongue | A | Tongue from 11 degrees clockwise at the key block (2.1) |
| F16.6 (m) push at the head's top | A | `z_push` = 54.6 in the script; all rows (3.2, 4.4) |

### 2.2 Physics review `R4_joint_review_physics.md`

| Finding | Decision | What changed in the definition, or the proof |
|---|---|---|
| 1 (B) no sideways location | A; its fix R | Pilot sleeve. The 45 degree cone is rejected with the review's own rows 27 and 28 (section 1 above). Head's top at 50 N: 0.14 to 0.19 mm (was 0.36 to 0.62) |
| 2 (M) down stop cannot be reached or kept | A; its rib replaced | Through hole, set from above (13.2). Instead of the review's rib (4.0 x 1.5 to the ring beam: as a beam it adds about 6 N/mm at the creep modulus, 12 % of the deck's own stiffness, est.) a **deck pad** dia 11, deck 2.1 thick: stress 3.9 to 1.6 MPa, creep 0.18 to 0.04 mm (est.; 2.2, 3.4). The wall above the foot still creeps 0.10 mm (est.): check after two cooks (13.4 step 8) |
| 3 (M) boss rubs the post hot, wall thin | A | As written by the review: r 47.6, dia 6.4 (2.2) |
| 4 (M) detent and stop | A | 15 degree flank; length 1.5 instead of 0.8 so that the worst stop tolerance (plus or minus 0.35) fits: window 0.16 to 1.08, rest 0.62 (4.3) |
| 5 (M) torque at the likely-high end | A | See F4. Choice (a) of the review (PTFE grease on the seats) is the care step; choice (b) is moot: no sponge |
| 6 (m) seal can open on one side | A | No sponge seal. The pilot fit is the seal: 0.3 to 2.7 % leak (5.3) |
| 7 (m) lower drum on RTV is not rigid | A | Said plainly (7.2). The RTV stays: without it the drum halves have 0.1 to 0.7 mm of free play |
| 8 (m) stub at the seam entry | A | Cone from z 13.4 to 15.1 (7.1); check J22 |
| 9 (m) J4 and the widths | A | J4: 40 mm2; 22 / 16 degrees in every table |
| 10 (m) skin at the neck's foot | P | Not this definition's part (M-T01). Row in 3.2: 13.8 MPa at 50 N on the head's top (est.). **For the lead**, point 3 |
| A1 to A4 of the review | A | As above |

### 2.3 Hands review `R4_joint_review_hands.md`

| Finding | Decision | What changed in the definition, or the proof |
|---|---|---|
| 1 (B) rigid setting cannot be made by hand | A | Through hole dia 3.5; set from above with the lower drum alone on the hub; the review's procedure is section 13.2 |
| 2 (M) balls rub the flange, twist over 1.0 | A | See F1 and F4. The marks on the tongues are said plainly (4.3) |
| 3 (M) water slit under the lip | A, simpler | No lip. The review's version (ring to r 55.9 over a gasket to r 55.6) puts the ring's corner 1.0 mm higher: 5.4 mm from the skirt's corner instead of 6.0, about 10 % less section at the claws (est.). So the ring goes back to r 54.0 and G1 ends at r 53.7 |
| 4 (M) blocks read as tabs | A | R3.0 at the blocks' feet, R1.0 lug corners, R1.5 lug top edge; posts flush with the base ring's face (2.1). The review's R4 at the bevel has no place any more (no bevel). Check J26 |
| 5 (M) seal ring cannot be cut or bonded | A | Deleted with the sponge (1.1). The pilot sleeve needs one bead of RTV108 and a 60 degree turn (13.1 D1) |
| 6 (m) searching for the entry | A | Engraved triangle on the drum top at 60 degrees (`index_mark`; 13.3) |
| 7 (m) twisting off hot | A | Cook's page (13.3). A grip texture on the cup belongs to the head package: **for the lead**, point 7 |
| 8 (m) thread cutting through a small slot | A | Hole dia 3.5, through (a stuck plunger can be pushed out); test block first (8.3, U3) |
| 9 (m) underside of the upper lid | A | 0.3 chamfers on pocket mouths and boss edges (2.2, 7.1) |
| 10 (m) split line across each column | A | 0.3 chamfers on both columns' edges at z 17.0 (7.1) |
| 11 (m) inserts: test piece, crooked insert | A | Test block M-X08 (8.3); the re-set method in D4a |
| 12 (m) sleeve the wrong way round | A | Ruler check in D5 |
| 13 (m) texts and pictures | A | "Wipe only" (13.5). Pictures re-rendered with G1 black and G2 in the STEP's colour (6) |
| 14 (m) knocking the head on a shelf | P | Joint: stop 110 N, thread shear 2.9 MPa (3.2). The neck's foot: **for the lead**, point 3 |

### 2.4 The lead's notes (LEAD_NOTES A) and answers (brief 10.28)

| Point | Result in revision B |
|---|---|
| A1 rocking both ways | Down stop = plunger body, 0.09 mm, set against the hub. Rock at the head's top at 50 N: **0.14 to 0.19 mm** in all (tilt 0.06, boss 0.03, pilot 0.05 to 0.10) |
| A2 plunger force | 4.0 to 10.2 N per plunger used throughout; 8.6 N each when locked. UNCONFIRMED; page check before ordering (U1) |
| A3 what the ball runs on | It cannot bottom (the body touches first, 0.09 mm of travel left). Detent torque 0.39 to 0.53 N m. It cannot fall off an edge: the ramp runs out at the tongue's edge and the hub top is relieved beside it |
| A4 threaded plunger in nylon | Printed through hole dia 3.5, boss dia 6.4, no insert (brief 10.28 item 3). 110 N knock: 2.9 MPa shear in the thread |
| A5 the view from the lower lid alone | Radii and flush posts (2.1). The mock-up picture has no radii: check J26 asks for the model's picture |
| A6 cleaning | Claws drain upside down; through holes are plugged; no closed cavity; no slit on the hub |
| Q1, Q2 rigid standard | Applied. Where it is not met as written: for the lead, point 1 |
| Q3 flow sections | Accepted in writing by the lead. In revision B two un-named sections are still smaller than in r3 (r 54: -4.7 %, r 45: -1.4 %); the others are larger, and the section at the claws is 20.58 cm2 against 19.33 (5.2) |
| Q4 thread in nylon | Applied |
| Q5 18-8 screws 91292A112 | Applied (7.1) |
| Q6 skin at the neck's foot | Recorded for M-T01 (`neck_foot` in the block). See point 3 |
| Q7 hub spanner | Note in 8.3 for the hub's engineer |
| Q8 part numbers | Applied |
| Q9 G1 stays as it is | **Reversed, with proof:** the lip covered the gasket's foot by 0.04 mm; the gasket sheet is 1.6 plus or minus 0.28 (review F9). G1 keeps its seat and thickness; it is cut from black sheet, 0.3 smaller in radius |

### 2.5 Where the reviews disagreed

| Subject | Reviews | Decision and why |
|---|---|---|
| Boss against post | Physics: boss to r 47.6. General: thinner post, stadium boss | Physics. The post keeps 2.4 mm |
| Hub top | General: slope from r 45.5. Hands: cone from r 46.0 | Deeper than both (flat to r 44.2), because the drum rides low on the free turn |
| Detent | Physics: 15 degree flank. General: 20 degree cone | Straight flank: no wedging across the track, 0.1 N m less to unlock |
| Deck under the plunger | Physics: rib to the ring beam | Pad: a plate's stress falls with the square of its thickness |
| Lip and gasket | Hands: wider black gasket under a raised lip. General: gasket to r 53.0 with the lip, or an opened slit | No lip at all |
| RTV under the sleeve flanges | Physics: leave it out. General: keep it thin | Kept. Re-setting a down stop costs four screws and fresh RTV |

## 3. Final key numbers (est. unless marked)

| Quantity | Revision A | Revision B | Limit |
|---|---|---|---|
| Preload on the seat | 20.6 N (flush) | 23.6 N (25.7 N from the plungers) | 20 N or more |
| Twist, lock / unlock, dry 20 C | 0.94 / 1.04 N m (rigid) | 0.85 / 0.89 | 1.0 |
| Twist, dry 100 C | 1.17 / 1.26 | 1.04 / 1.07 | 1.3 |
| Down stop's play | 0.10 on a 1.3 mm deck | 0.09, set against the hub | 0.10 |
| Sideways play | 0.3 to 0.5 (0.9 worst) | 0.05 to 0.10, hot and cold | - |
| Tilt starts at (push on the head's top) | 15.9 N (rigid) | 13.1 N | 20 N |
| Head's top at 50 N | 0.36 to 0.62 mm | 0.14 to 0.19 mm | 0.15 mm |
| Push onto the stop by the detent | 0 dry | 2.9 to 5.5 N | more than 0 |
| Named flow sections | unchanged | unchanged | -2 % |
| Hub mass | 43.0 g | 36.3 g (r3: 37.0) | - |
| Section at the claws (est.) | 18.21 cm2 | 20.58 cm2 (r3: 19.33) | - |

## 4. For the lead

**Ruled in brief 10.32 (written after this note was first committed).** All seven points are ruled as recommended, and
`R4_joint.md` is brought in line with 10.32 (skin 1.8 mm from r 28 to r 36, G1 black, who models what).
**One correction to point 1 (a), found when the figures were added up for 10.32:** the wording proposed here, "0.10 mm
or less up to 20 N", holds only up to 13 N. Between 13 and 20 N, in a direction that tilts the drum, the down stop's
0.06 mm adds to the pilot's 0.05 to 0.10: **0.11 to 0.17 mm at 20 N.** At 50 N the 0.20 holds (0.14 to 0.19). The
choices are in `R4_joint.md` section 15: (a) write the rule as "0.10 up to 13 N, 0.17 at 20 N, 0.20 at 50 N"
(recommended, no cost); (b) set the stop one sixteenth of a turn back (0.08 to 0.14 at 20 N; a finer setting by hand);
(c) also a pilot fit of 0.03 to 0.07 (0.06 to 0.11; needs JLCCNC's word on the tolerance). The text below is as the
lead read it.

1. **"No movement up to 20 N at the head's top."** Revision B: tilt starts at 13.1 N (10 to 16 N over the spring's
   scatter) and is stopped after 0.06 mm; sideways the drum can shift 0.05 to 0.10 mm under 3 to 9 N. Carrying the lid
   tilted holds up to 60 degrees and is at its edge with the glass upright.
   - (a) **Accept revision B (recommended).** Costs nothing. The rule would read: "movement of the head's top 0.10 mm
     or less up to 20 N and 0.20 mm or less at 50 N".
   - (b) Stronger plungers: 12.3 N each needs an M5 heavy-spring plunger. Its page must be opened first (force, travel,
     length). Boss dia 8 at r 46.8. The twist then rises to about 1.3 N m dry at 20 C (est.), over the 1.0 limit, unless
     the seats are always greased.
2. **The pilot's fit.** 0.05 to 0.10 radial (defined; standard plus or minus 0.05 tolerances; 0.14 to 0.19 mm at
   50 N; closes if the hub is 60 K warmer than the sleeve) or 0.03 to 0.07 (needs plus or minus 0.02 on two diameters,
   UNCONFIRMED at JLCCNC; 0.12 to 0.16 mm; closes at 36 K). **Recommended: keep 0.05 to 0.10 and ask JLCCNC in the
   quote what they hold.**
3. **The drum-top skin at the neck's foot (M-T01).** With R3.5 and 1.5 mm (brief 10.28 item 5) it sees 13.8 MPa under
   50 N on the head's top (est.; limit 12), and a knock on a shelf can be 60 to 175 N (hands 14). **Recommended: skin
   1.8 mm from r 28 to r 36** (9.6 MPa; the drum-top engineer checks the 0.3 mm against the wheel). Otherwise: accept,
   and add a knock test to the verification.
4. **Gasket G1 from black sheet.** This reverses the answer to question 9. It needs one purchase line (black silicone
   sheet 1.6 mm, 60 Shore A, 200 C; product UNCONFIRMED; about 10 to 15 USD). If refused: the lip of revision A with G1
   cut to r 53.0 (0.37 mm of cover), and the slit stays. **Recommended: black.**
5. **The pilot sleeve in turned aluminium** is a new machined part against the concept accepted in 10.28 (about +12
   to 20 USD, est.). Without it no sideways figure under 0.3 mm can be promised. **Recommended: confirm.**
6. **Who opens the McMaster page of 85015A46, and when.** It decides force (4 to 10 N, or 40 N), travel, length and the
   slot's end. **Recommended: the founder, before the JLC3DP order is paid; it is a "check before you pay" step.**
7. **Other packages must take over:** head package: a grip texture or flat on the cup's sides (hands 7). Drum-top
   engineer: the triangle (`index_mark`), the neck foot (`neck_foot`), the columns. Lid engineer: hub M-H01 as section
   2.1, G1 black to r 53.7, the hub spanner's stepped notches, a 1.0 x 30 degree lead-in on the cartridge's chimney.
   Purchase list: BP-72 (3), BP-70 (+4), 91292A112 (4), black sheet; delete the sponge sheet line if nothing else uses it.

## 5. Not confirmed by anybody (only a built part can show it)

- The plunger's force, travel, ball size, length and slot end (U1, U2). Every torque and tilt figure moves with them.
- Friction of nylon and of the steel ball on black anodise, dry and at 100 C. A spring scale on the head is the test.
- The M4 plunger cutting its own thread in a printed dia 3.5 hole, and how well that thread keeps the setting (U3).
- The insert's hole size (U4).
- What JLCCNC holds on the two fit diameters, and whether it accepts the 0.80 rim, the 0.70 skirt and the turned relief.
- The RTV108 bed of the pilot sleeve: its stiffness and its life at 100 C under the twist.
- Creep of the printed claws and pads at cooking temperature: how fast the down stop opens (0.09 to 0.23 mm, est.).
- Whether 0.05 to 0.10 mm of play at a steel stop and an aluminium fit can be felt or heard by a hand.
- Whether the clack is loud enough.
- A tone from the fan with the stubs and bosses 4.4 to 6.5 mm from the wheel's tip.
- The look of the black gasket's edge under the black ring, and a black silicone sheet to buy.
- The drum-top skin's strength under a knock (plate formulas recalled, not looked up).
