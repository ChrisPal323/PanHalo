# Review of R4_joint.md (twist-lock, fresh-air inlet, drum columns): independent first-round review

Round r4. Reviewer: an engineer who did not write the definition. Written 30 November 2026.
Reviewed: `docs/r4/R4_joint.md` (status "complete as a definition") with its scripts `joint/r4_joint_params.py`,
`r4_joint_mock.py`, `r4_joint_calc.py` and their outputs, against brief 10.12 to 10.28 (10.28 is the lead's ruling on
this definition's section 15) and research R1 section 6, R9, R13.

**How I checked.** Two scripts of my own in `docs/r4/review/R4_joint/`:
- `rj_geom.py` (output `rj_geom.out`): builds the r4 hub from the definition's own parameter block (its builder in
  `r4_joint_mock.py`), then measures on the solid: the plunger ball as a true sphere against the hub on the whole 30 degree
  path, the plunger body at the "rigid" setting, the hub spanner as described, and the glass and gasket heights.
- `rj_calc.py` (output `rj_calc.out`): tilt threshold, sideways hold, detent push, torque at the rigid setting against
  10.28, the column screw's clamp, the RTV layer, the plunger boss, carrying the lid with the glass upright.

"(est.)" = my estimate. UNCONFIRMED = nobody has checked it. **The web search budget of this session was used up before
this review, so the plunger's data (U1, U2) could not be looked up here either.** I did not read the two lens reviews
(`R4_joint_review_hands.md`, `_physics.md`) before doing my own checks; where we agree, I say so at the end of the finding.

## 1. Findings

Classes: BLOCKER = cannot work or breaks a ruling; MAJOR = must be fixed before ordering; MINOR.

### F1 BLOCKER: the "rigid" setting of 10.28 item 1, done as the definition says (plungers half a turn in), jams the turn

Evidence (`rj_geom.out` G1, G2). The hub's flat top z 3.70 runs out to r 47.0 between the blocks, then the R3 step and
the 31.7 degree slope. The plunger sits at r 48.3, so its body (dia 4.0) covers r 46.3 to 50.3 and its ball touches the
slope near r 47.6.

| Setting (definition 4.1) | Ball on the free turn (phi 11 to 30 deg) | Plunger body end over the hub top on the free turn |
|---|---|---|
| Flush, nominal print | +0.20 mm clear | (body 0.45 up, not a stop) |
| Flush, boss face printed 0.3 low (worst) | -0.06 (ball drags) | - |
| Rigid, nominal print | -0.10 (ball drags the whole free turn) | +0.10 |
| Rigid, boss face 0.15 low (likely) | -0.23 | **-0.05: steel body on the hub top: the drum cannot turn on** |
| Rigid, boss face 0.30 low (worst) | - | **-0.20** |

The steel body that is meant to be the down stop only at the locked place stands over the flat hub top all the way
round. In the likely print it hits it; the drum is held up against the lugs and cannot lift to pass. The ball drags
through the anodising for the whole turn and the "free turn" is not free.

Fix (est., to be measured on the model): (1) between the blocks, start the flange's slope at **r 45.5 instead of 47.0**
(same 31.7 degree slope and R3; this region is milled anyway, 8.1 set-up 3). At r 46.3 the surface is then 0.49 lower
than z 3.70: the body end clears by about 0.3 at the rigid setting with the worst print, the ball by 0.43 (rigid, worst)
and 0.99 (flush, nominal). The tongues keep z 3.70 from r 46.0 to 51.6 at the blocks; the named section at r 42 does not
change; the sections at r 45 to 47 grow. (2) Start each ramp lower, at z 2.4 instead of 2.90, so that a ball set deep
meets the ramp's face and not its edge. (3) Set the down stop by feel, not by "half a turn": with the drum unlocked,
screw the plungers in until the locked drum can no longer be pressed down, then back each one an eighth of a turn. With
the print's ±0.3 a fixed half turn can put the body below the track (z 3.50 against 3.70) and the drum will not lock.
Then re-run G1 and G2 (rows to add to the checks: J10b ball and J10c body, least distance on the free turn 0.3 or more
at the worst print).

### F2 BLOCKER: the locked drum is not located sideways (10.28 item 1: no movement up to 20 N, 0.15 mm at 50 N)

Evidence (`rj_calc.out` C2). Nothing radial fits closer than 0.5 mm (lug end to thick wall 0.50, 0.12 to 0.88 over the
prints; foot to post 0.60). The drum is held sideways only by friction on the three seat faces and by the balls in their
shallow pockets:

| Setting | Seat friction greasy / dry 20 C / dry 100 C (N) | Balls, only after about 0.45 mm of travel (N) |
|---|---|---|
| Flush nominal (22.7 N) | 2.5 / 6.2 / 8.2 | 2.0 to 3.8 |
| Rigid (30.8 N) | 3.4 / 8.6 / 11.5 | 2.9 to 5.5 |

A push of 3 to 12 N at the joint slides the drum by up to 0.5 mm (0.88 worst). The head's top then moves that much: three
times the 0.15 mm that 10.28 allows at 50 N, and at well under 20 N. The stop flanks do not help (F3: nothing presses
the drum onto them). Same finding as the physics lens review, by my own numbers.

Fix, with the trade made plain: sideways hold from springs and slopes costs twist torque, because both come from the
same friction. A 45 degree cone on the three seat faces (lug underside turned as a cone, foot top printed to match) at the
rigid preload holds 15.5 N dry and 22.6 N greasy sideways (est.) and raises the seat's share of the twist by 41 %
(0.49 to 0.69 N m dry). Meeting 20 N dry needs about 37 N of push (3 x 11.4 N plungers), and the twist then comes to
about 1.4 N m to lock and 1.6 N m to unlock dry at 20 C (est.), over the 1.0 of 10.28. **The lead must choose:** (a) cone
seat and 37 N, with about 1.6 N m allowed at room temperature; (b) cone seat at 30 N and "no movement up to 15 N"; or
(c) a positive radial fit between
two machined parts (for example a turned aluminium locating ring of dia 117.1 +0.05 bonded inside the skirt over the
lug ends: 0.05 to 0.15 mm of play, no torque cost, +6 g, one more JLCCNC part; est.).

### F3 MAJOR: the detent does not push the drum onto its stop

Evidence (C3). The ball stops 0.10 mm before the centre of a spherical pocket R3.0 x 0.10 deep. There the pocket's face
slopes **3.3 degrees**, less than the ball's own friction angle (2.9 degrees greasy, 6.8 dry). Push onto the stop per
ball: 0.34 N with no friction, 0.04 N greasy, **0 dry**. The definition's "2 to 3.8 N" is not reproduced. With the print
tolerance of the stop (ball -0.10 to +0.30 before the centre, 2.5) the drum sits anywhere in up to 0.30 mm of angular
play at r 48, held by nothing but friction. The physics lens review found the same.

Fix (est.): a conical pocket with 20 degree flanks (140 degree included, cut with a 140 degree spot drill or a ball-nose
path), the ball 0.25 before its centre: push 1.4 N per ball dry, 4.2 N on the three stops; the detent's share of the
unlock torque rises from 0.34 to 0.44 N m. The depth must keep the ball on the flank over the stop's tolerance
(0.10 to 0.40 before the centre): flank length 0.6 or more.

### F4 MAJOR: the rigid setting is over 10.28's torque limit, and the limit leaves no room for F2 and F3

Evidence (C4, the definition's own formula, which I reproduce exactly: flush dry 20 C 0.70 / 0.74 N m).

| Rigid setting | Greasy lock / unlock | Dry 20 C | Dry 100 C | 10.28 limit |
|---|---|---|---|---|
| Nominal print | 0.49 / 0.62 | 0.94 / **1.04** | 1.17 / 1.26 | 1.0 at 20 C, 1.3 dry at 100 C |
| Likely high print (+0.20) | 0.56 / 0.72 | **1.07 / 1.21** | **1.35 / 1.46** | |

Over the limit before F2 and F3 add their share. Fix: the lead re-rules the limit together with F2 (one number for
"no movement" and one for torque that the physics allows), or the trim of 4.1 is turned into a rule: "set the plungers so
that the lid twists off dry at room temperature with a firm one-hand grip; if not, a quarter turn out".

### F5 MAJOR: "no movement up to 20 N at the head's top" is not met by the rigid preload either

Evidence (C1). The definition measures the push at z 46 (head mid). 10.28 names the head's top: z 54.6, 49.3 mm above
the seat plane (z 5.3), 21 % more moment. Tilt starts at:

| Setting | Seats as points at r 56.55 (definition's model) | Seats as the ends of the seat patches at r 57.9 |
|---|---|---|
| Flush nominal | 11.4 N at the head's top (13.8 at z 46: the definition's 13.7 confirmed) | 14.5 N |
| Rigid nominal | 15.9 N | 20.2 N |
| Rigid, likely low print | 13.3 N | 17.0 N |

20 N needs 3 x 11.1 N (points) or 3 x 8.5 N (patch ends). Pressing straight down, the flush setting moves at 20.6 N
nominal and 14.3 N with a likely low print. **Carrying the lid by its head with the glass upright** (to the sink), the
lower lid's weight puts 0.48 to 0.90 N m on the joint (centre of mass z -30 to -60, est.) against 0.56 to 0.71 N m of
hold (flush) and 0.78 to 1.00 (rigid): the joint opens by its down-stop play in that case. The definition does not
treat it; 10.28 names it as the reason for the 20 N rule. Fix: the same ruling as F2 and F4; the definition then states
the tilt threshold at z 54.6 and the carrying case.

### F6 MAJOR: the check script's detent pockets and balls are half spheres

Evidence. `r4_joint_mock.py` lines 134 and 303 call `cq.Solid.makeSphere(R, centre)` without angles. In CadQuery 2.8
that makes only the upper half sphere. The pocket cutter spans z 6.6 to 9.6, wholly above the track, so **the hub solid
has no detent pockets**, and each ball has no lower half. The script's ball rows ("free balls ... 1.00 mm",
"in the pocket 0.25", sweep 0.000 mm3 for the balls) were not measured on solids; the true free-turn clearance is 0.20,
not 1.00 (F1). The model's own modules pass the angles (`lid_cartridge.py` line 190, `bought/fasteners.py` line 237).
Fix: `makeSphere(R, centre, Z, -90, 90, 360)` in both places; re-run; add J10b and J10c of F1. The model engineer must
not copy these two lines.

### F7 MAJOR: the plunger boss is too thin for a self-cut M4 thread and closes on the post when hot

Evidence (C7). Boss dia 5.6 round a thread of dia 4.0: **0.80 mm of nylon outside the thread's crests** (MJF rule 1.0),
boss to thread ratio 1.40 (thread-forming in plastics wants 2.0 to 2.5, est.). The boss stands 6 mm free under the deck.
Driving 9.6 mm of thread into it with the slot of a small plunger may split the boss or chew the slot. Hot: boss to post
0.50 cold, **0.19 at 100 C**, -0.16 with the drum 0.35 off centre; worst print -0.16 hot centred. The boss passes the
post's inner face over the last 8 degrees of the turn. The physics lens review found the hot jam too.
Fix (est.): post inner face from r 51.6 to **52.1** (post 1.9 thick, aluminium: stress about 5.6 MPa, factor 38; tongue
out to 52.1): clearance 1.0 cold, 0.7 hot. Boss as a stadium 5.6 radial x 8.0 tangential (1.3 more wall where the
thread's split would start), and the thread formed first with an M4 x 10 18-8 socket head screw turned in and out with a
3 mm key (McMaster number to be confirmed, 10.23 item 2 rule), then the plunger.

### F8 MAJOR: guide step D5 "snug, then a quarter turn" breaks the column screw or strips the insert

Evidence (C5). The column clamps steel on steel on brass: a quarter turn past snug is 0.125 mm of stretch, 6 to 19 kN at
50 to 150 kN/mm (est.); the M3 A2 screw's proof load is 2.3 kN. The definition's 0.4 to 0.6 N m (450 to 1000 N) is
reached 4 to 12 degrees past snug. The founder has no torque tool. Fix (guide text): "Hold the key by its short end
between thumb and one finger, turn until it stops. Do not lean on it." Remove "a quarter turn".

### F9 MAJOR: the pale gasket edge is hidden by 0.04 mm only; the gasket's own tolerance shows it again

Evidence (G4). Lip edge z -2.472 at r 55.9; gasket G1's foot z -2.431 at r 54.0: 0.041 mm of cover. G1 is 1.6 ±0.28
(R9) and the lip-to-glass gap varies 0.25 to 0.95 (2.5). With the hub 0.10 / 0.28 / 0.39 mm higher than nominal, 0.06 /
0.24 / 0.35 mm of the translucent gasket shows under the black ring at eye level: the r3 complaint (a pale line in the
gap) comes back. With **G1 cut to r 53.0** the glass is 0.33 higher at the gasket's edge: hidden up to +0.37 (0.02 at
+0.39). That cut also brings the claw section back to about 20 cm2 (the definition's own 5.2 option). Fix: G1 to r 53.0
(the lid definition owns G1; check its clamp pressure, 25 % less width) and cut from black sheet if one is food-safe
(UNCONFIRMED). This reverses the definition's question 9 "no change".

### F10 MAJOR: the slit under the base ring cannot be cleaned (10.16 item 6)

The slit 0.6 high and 1.6 deep runs all round under the lip. A brush or cloth does not enter 0.6 mm; grease from room air
that enters the inlet and wash water collect in it next to the 100 C hub (risk R5 of the definition). 10.16 item 6: "a
part that cannot be reached for cleaning is redesigned". The hands lens review found the same. Fix options for the
lead: (a) the slit filled at assembly with a bead of black food-contact silicone in the lip's corner (product to be
named: UNCONFIRMED; RTV108 is translucent and would show as a pale line); (b) G1 cut from a black food-contact silicone
sheet (product UNCONFIRMED) and the slit opened so that a cloth corner wipes it: lip gap 1.2, lip depth 0.8 (inner face
r 55.1). A black gasket edge may then show in the slit; that is acceptable, a pale one is not. Note: with a translucent
G1 the slit cannot be opened, because at lip gap 1.0 the edge of a G1 cut to r 53.0 already shows by 0.03 mm (G4
numbers). I recommend (b) if a black sheet is found, otherwise (a).

### F11 MAJOR (BLOCKER if the slot is at the back): the plunger's data and drive are not confirmed

R13 reads the 85015A46 row as **9 lbf = 40 N** compressed; the definition reads the same row as 0.9 / 2.3 lbf (4.0 /
10.2 N). A factor of 4 in the part that sets preload, torque, tilt and the setting. If the slot is at the back end (the
usual form of a slotted ball plunger, est.), D4b cannot be done from below, and the trim of 13.3 (quarter turns at the
first fitting) needs the drum opened at each try. I could not check (no web searches left). Fix: open the McMaster page
before modelling the boss; buy a plunger with a hex or slot at the ball end if one exists (UNCONFIRMED); otherwise the
hands lens review's route (set from above on the lower drum alone) and a fixed rule instead of a trim.

### F12 MINOR: part numbers and the column screw against 10.28 items 4 and 6

Sections 10 and 11 still give BP-70 = plunger, BP-71 = M3 insert, BP-72 = screw, the black-oxide 91290A113 and
"deleted BP-16 column screws". 10.28: BP-70 = M3 insert 94459A130, BP-71 = M2 insert, BP-72 = plunger; the column screws
are **18-8 91292A112** and keep their joint's BP number (BP-16). Fix: update the table and the dict before modelling.

### F13 MINOR: the hub spanner as described cannot lie at z 3.1

Evidence (G3). Its 17 degree notches are narrower than the 20 degree tongues: 5.7 mm3 of common volume at z 3.10; it
rests on the tongues' clockwise edges at z 3.70 at the two narrow blocks and on the slope (3.08) at the key block (23
degree notch): it lies tilted. Fix: stepped notches, 21 degrees from r 47 to 51.8 and 17 / 23 degrees from r 51.8 to
59.3: free at z 3.10 (0.00 mm3), still bearing 2.0 mm on the posts.

### F14 MINOR: the boss tops' vent holes can be seen through the exhaust seam

Geometry (est.): lines along the seam (30 degrees down inward, between z 15.2 and 19.7 at the seam floor r 55.87) reach
the deck (z 11.5) at r 49.5 and inward; those that leave the seam floor between z 17.05 and 19.7 meet the boss tops
(z 14.3, r 45.5 to 51.1) between r 51.1 and 46.5. The dia 2.0 vent at r 47.3 to 49.3 shows the
plunger's stainless back 0.6 below it: a "screw end looking into the exhaust seam" (10.18 item 1). Fix: no vent (the
dia 3.4 hole is open from below; MJF powder is blown out of an open blind hole); if plungers are set from above (F11),
close the dia 4.2 hole with a printed black plug. Check with a picture into the seam at 30 degrees.

### F15 MINOR: the column's RTV layer moves; the text says it cannot

Evidence (C6, RTV108 Shore A 25, E 0.92 MPa, shape factor, est.): at 0.40 thick the cured ring compresses 0.06 mm with
the lid hanging and 0.22 mm in the shock case; at 0.70 thick 0.16 and 0.59. "Once cured the two drum halves cannot move"
is not true; the seam opens by that much when the lid is lifted. Small, and better than r3's 0.1 to 0.7 of free play.
Fix: correct the text; keep the layer thin by a print note "pocket floor to joint face 2.70 +0 / -0.2" (0.40 to 0.60).

### F16 MINOR: smaller points

1. D4b's check "lay the screwdriver blade across the boss" cannot work: the ball (dia 2.5, 0.8 proud) is in the middle
   of the 5.6 face and the blade rests on it. Use a steel ruler's edge laid across the boss 1.5 mm beside the ball.
2. Root radii (10.15: 0.5 or more on every loaded corner): the stop block's roots to the thick wall and to the ring beam
   and the shelf's root carry the 5 N m abuse load (7.6 MPa bearing) and are not given. Give R1.0.
3. With the rigid setting dry, the unlock torque (1.04 to 1.46 N m) passes the hub's grip in the glass (about 1 N m
   greasy, brief 10.8): holding the rim, the hub and its nut may turn in the glass instead. The cook's step "hold the
   basket" covers it; say it on the cook's page.
4. The detent's click is a 0.10 mm drop under 6 N (0.6 mJ per ball): whether it is heard is UNCONFIRMED. Bench test on
   the first hub before the drum order is repeated.
5. The key block is 22 degrees wide but its tongue 20: the post overhangs the tongue by 1 degree on each side; say which
   surface is under it (the slope) on the drawing.
6. The definition's figure for the push "at mid height" (z 46) should be replaced everywhere by the head's top (F5).

## 2. Rulings of the brief, line by line

| Ruling | Met? | Evidence |
|---|---|---|
| 10.15 height, drum outside, air path (named sections within 2 %) | Met | Nothing changes above z 17 but the columns; named sections 0 % (scripted, model's own `flow_areas`) |
| 10.15 structure: nylon load sections, 3 / 12 MPa | Met | Definition 3.1 to 3.4 (rows checked by sampling, consistent) |
| 10.15 root radii 0.5+ on loaded corners | Partly | F16.2 |
| 10.15 no wall under the process minimum | Not met | Plunger boss 0.80 outside the thread (F7) |
| 10.15 every part needed; deleted parts listed | Met | Section 10; slip ring needed for torque (0.18 N m saved) |
| 10.16 item 6 cleanable | Not met | F10 |
| 10.17 item 1 sections 3.0, roots 1.0, load cases | Partly | 3.0 and R1.0 met; the 50 N push rocks (F5) |
| 10.17 item 2 hard seat r 42+, no creeping spring | Met | Seat r 56.5; steel springs |
| 10.17 item 3 detent, stop, lead-ins, one position | Partly | Stop and keying met (keying scan not affected by F6); detent push zero (F3) |
| 10.17 item 4 inlet: area, view, three pictures | Partly | Areas and pictures met; gasket edge returns with G1's tolerance (F9) |
| 10.17 item 5 hub machined, drum printed | Met | |
| 10.18 item 1 nothing visible | Partly | Columns met; vent holes in the seam view (F14) |
| 10.18 item 3 inserts, no trapped nuts, clamp on metal | Met | Columns; plunger thread in nylon accepted by 10.28 item 3 |
| 10.18 item 4 exact parts | Not yet | Plunger data UNCONFIRMED (F11); insert hole UNCONFIRMED (U4) |
| 10.18 item 5 few fasteners, black where seen | Met | Pocket screws 18-8 by 10.28 item 4, hidden |
| 10.23 items 1, 2 insert and screw families | Met | 94459A130 in a dia 4.0 x 5.0 hole, column dia 8.4 (wall 1.85, boss 7.0 rule met); 91292A112 |
| 10.28 item 1 rigid: play 0.10, no movement to 20 N, 0.15 at 50 N, 1.0 / 1.3 N m | Not met | F1, F2, F4, F5 |
| 10.28 item 2 un-named flow sections | Met | Ruled |
| 10.28 item 4 18-8 pocket screws | Not met in the text | F12 |
| 10.28 item 5 drum-top skin relief from r 33, R3.5 | Open | Owned by the M-T01 modeller; not in this definition's dict |
| 10.28 item 6 BP numbers | Not met in the text | F12 |

## 3. Manufacture and fastener data

- **JLCCNC hub (R1 6.3, R9):** every new surface is open to a lathe or a 3-axis mill. The turned relief (5.0 wide, 4.5
  deep, between the base ring and the lug ring) is an external groove: a standard grooving insert, two plunges (est.).
  R9 says undercuts are accepted by quote: ask in the quote; the fall-back of 8.1 stands. Stock dia 120 x 17.
- **JLC3DP MJF (R1 6.1):** walls 1.0 and over except the plunger boss (F7). The slip ring M-F03 (1.1 x 1.0, dia 74) is
  at the wall limit and will not be flat; the sponge presses it flat with about 5 N: acceptable, order three as written.
- **R13:** insert 94459A130 hole 4.0 and OD 4.7 UNCONFIRMED (U4, agreed); 91292A112 dimensions as 10.23; plunger F11.

## 4. Walk-through: assembly, use, service

| Step | Can it be done with basic tools in that order? |
|---|---|
| D1 sponge and slip ring | Yes. The two RTV bond lines (0.05 to 0.2 each, est.) add to the 20 % squeeze; within the likely range |
| D4a inserts, flush with the spanner's plate | Yes, if the four column ends at z 17.0 are the lowest points of M-T01 (its seam wall is at z 19.7 at the seam floor; est., check on the model): the plate then rests on all four and sets each insert flush |
| D4b plungers from below | Only with a ball-end drive (F11); the flush check as written fails (F16.1) |
| D5 sleeves, RTV, screws | Yes after F8's wording; 24 h cure |
| D6 / 13.3 first fitting and trim | Each trim needs the upper lid off and upside down; with a back-end slot, the drum opened (F11) |
| L8 hub spanner | Works, but tilted on the tongues (F13) |
| Cook: fit, lock, unlock | Yes; unlock dry and rigid may turn the hub in the glass (F16.3) |
| Service: open the drum | Yes: the RTV bonds the flanges to the lower drum, not the halves together; screws come out, sleeves stay |

**The founder's complaints in another form:** wobble (F2, F3, F5), something that can break (the boss, F7; the column
screw, F8), a fastener in view (F14), a pale line in the gap (F9), a part that cannot be cleaned (F10). No fibre, no
board, no accidental press in this definition.

## 5. Confirmed by recomputation

- Twist torque formula and the flush table (dry 20 C 0.70 / 0.74 N m) and the rigid row (0.49 / 0.94 / 1.17 lock,
  0.62 / 1.04 / 1.26 unlock): reproduced exactly (C4).
- Tilt threshold 0.56 N m = 13.7 N at z 46 with the point model (C1: 0.560 N m, 13.8 N).
- Plunger force 5.9 N each in the pocket, 17.8 N for three; pocket mouth slope 14.8 degrees; ball stays in the pocket
  within 0.45 mm (C3).
- Lip edge z -2.47, gasket foot z -2.43, glass sphere heights (G4).
- Column stack: sleeve 3.70 against 2.70 + 0.60 (0.40 gap); screw tip at z 21.30 = the insert's end; insert wall 1.85
  in the dia 8.4 column (10.23 boss 7.0 met).
- Hot growth: about 0.35 mm more radial clearance at r 58 per 80 K (definition 2.5), used in C7.
- The r4 hub solid from the parameter block is valid, one solid (15,915 mm3).
- Named flow sections: not recomputed (the definition used the model's own function); its claw-section estimate is
  plausible and ruled by 10.28 item 2.

## 6. Verdict

**Needs redesign of the seat (vertical and sideways location of the locked drum) before modelling**, because the lead's
rigid standard of 10.28 item 1 is not met by any setting of this concept: the rigid setting jams (F1), the drum slides
sideways at 3 to 12 N (F2), the detent does not hold the stop (F3), and the torque limit is already passed (F4). The lead
must first rule on F2 / F4 / F5 together (which of 20 N, 0.15 mm and 1.0 N m gives way, or a machined locating ring).
The rest is **ready after the listed fixes**: the inlet's base ring (with F9 and F10), the columns with inserts (F8,
F15), the hub's machining, the keying. F6 must be corrected before any check of this joint is believed.

Questions for the lead: (1) F2 option a, b or c; (2) F9 G1 to r 53.0 and black; (3) F10 option; (4) F1 the flange slope
start at r 45.5; (5) F11 who opens the McMaster page and when.
