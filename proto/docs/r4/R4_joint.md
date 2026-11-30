# R4 joint: the twist-lock between the upper and the lower lid, the fresh-air inlet, the drum's screw columns

Round r4, brief 10.17, 10.18 item 3, 10.23, 10.28 and 10.32. Design definition for the model engineer.

**Status: Revision B, closed (30 November 2026).** Three reviews were written on revision A (`R4_joint_review.md`,
`R4_joint_review_physics.md`, `R4_joint_review_hands.md`). Every finding is decided in `R4_joint_closing.md`. This file is
the result. **The lead accepted revision B as the design to model (brief 10.32).** The model engineer follows this file
and nothing else. Revision A is in git (commit 8435574). The model modules
(`proto/cad/p1/*.py`) are not changed by this file.

**What changed from revision A (short record).**

| # | Revision A | Revision B | Why (finding) |
|---|---|---|---|
| 1 | The drum was held sideways by friction only, inside 0.5 mm of clearance | **Pilot sleeve M-F02 in turned aluminium** fits over a turned register on the hub's well rim: 0.05 to 0.10 mm radial play, the same hot and cold | Blocker in all reviews. A cone seat was examined and rejected (section 1.1) |
| 2 | Sponge ring and slip ring M-F03 sealed the fresh air | **Deleted.** The pilot fit is the seal | Could not be cut or bonded by hand; could open on one side |
| 3 | Plunger in a blind boss, set flush from below; "rigid" setting as an option | **Through hole.** The plunger's steel body is the down stop, set by feel from above with the lower drum alone on the hub: touch, then one eighth of a turn back (0.09 mm) | Lead's ruling 10.28 item 1; the blind boss could not be set |
| 4 | Plunger at r 48.3, boss dia 5.6, deck 1.3 thick round it | r **47.6**, boss dia **6.4**, a deck pad dia 11 (deck 2.1 thick), black plug M-F04 on top | Boss rubbed the post when hot; wall too thin; deck crept; plunger end seen through the seam |
| 5 | Hub top plane flat to r 47 all round | Flat to r **44.2**; **relieved between the blocks**; tongues 24 degrees wide; ramp 11 degrees long, 1.50 high | In the rigid setting ball and body dragged on the hub the whole turn |
| 6 | Detent: spherical pocket R3.0 x 0.10 | **Straight flank 15 degrees, 1.5 long**, then a 45 degree back face | The pocket did not press the drum onto its stop |
| 7 | Base ring to r 55.9 with a lip 0.6 over the glass | **No lip, no slit.** Flange edge at r 54.0 as r3, with a 0.8 chamfer. **Gasket G1 cut from black sheet**, its edge 0.3 inside | The lip hid the gasket by 0.04 mm only; the slit held water and could not be cleaned |
| 8 | Column stub cone from z 15.3 | Cone from z **13.4** to 15.1 | The stub stood 0.03 past the seam entry |
| 9 | Column screw black-oxide 91290A113; BP-70 to BP-72 proposed | **18-8 91292A112 (BP-16)**; BP-70 = M3 insert, BP-72 = plunger | Brief 10.28 items 4 and 6 |
| 10 | Blocks with sharp flanks, R0.3 edges | Radii R3.0 at the blocks' feet, R1.0 on the lugs' corners, R1.5 on the lugs' top edge; posts flush with the base ring | The blocks still read as tabs |
| 11 | Push measured at the head's mid height | Everything at the **head's top (z 54.6)**; carrying the lid tilted is a load case | Brief 10.28 item 1 |

**Agreement with the rulings written after revision A was started.** Brief 10.23 (fasteners): the insert is 94459A130
in a printed hole dia 4.0 x 5.0 in a column of dia 8.4 (rule: 7.0 or more); the column screw is 91292A112 from the
listed family; no black-oxide screw and no assortment kit is used; the plunger is the one bought part outside the
listed families and carries BP-72. Brief 10.24 (filter): this definition holds no filter media; its only sponge (the
seal ring) is deleted. Brief 10.25 (motor): nothing in the joint depends on the motor; the optional four-pack motor
changes nothing below the drum's deck. Brief 10.28: applied item by item (`R4_joint_closing.md`, section 2.4). Brief
10.32 (the lead's rulings on the closing note): applied; one of its figures needs a correction (section 15).

- **Frame:** the lid frame of `params.py`. r from the lid's axis, z up, mm. z = 0 is the glass's outer surface at r 46.0.
  Angles in degrees, counter-clockwise from +x seen from above; +y is the back (USB-C), -y faces the cook.
- **Where the numbers come from:** every dimension is in `joint/r4_joint_params.py` (the parameter block, section 11).
  `joint/r4_joint_mock.py` builds solids from it and checks them (section 9). `joint/r4_joint_calc.py` computes preload,
  torque, tilt and strength (sections 3 and 4). `joint/r4_joint_figs.py` draws the two sketches. Outputs: `joint/*.out`, `*.json`, `*.png`.
  All three scripts were re-run for revision B on 30 November.
- **Words:** "(est.)" = an estimate. "UNCONFIRMED" = nobody has checked it. "Locked" = drum turned home on the hub.
- **What could not be checked from here:** no shop page can be opened from this machine and the web search allowance is
  used up. The ball plunger's data, the insert's hole size and the black silicone sheet are UNCONFIRMED (section 14).

## 0. In plain words

- **The thin tabs are gone.** The hub's three 1.2 mm aluminium tabs and the drum's three 1.0 mm nylon hook feet are deleted.
- **The hub has three solid blocks.** Each is one piece with the hub: a flat tongue (the hub's top face carried outward), a
  short post that rises flush from the hub's base ring, and on top a **lug 3.0 mm thick** that reaches out to r 58.5.
- **The drum has three closed claws inside its skirt.** A claw is a **foot 3.0 mm thick** under the lug, a **stop block**
  7.9 mm thick at its end, the skirt wall **2.5 mm thick** behind the lug, and a ring beam above. Nothing is a thin beam.
  The feet sit 2.0 mm above the skirt's edge: nothing of the joint shows through the inlet gap.
- **Up and down: hard both ways.** Three small stainless ball spring plungers push the drum up against the lugs with
  about 26 N. That is the hard seat when the lid is lifted. Each plunger's steel body ends 0.09 mm above the hub: that is
  the hard stop when the head is pushed. It is set once, by feel, with a screwdriver.
- **Sideways: metal on metal.** A turned aluminium sleeve in the drum's inlet fits over a turned rim on the hub with 0.05
  to 0.10 mm of play. Both are aluminium, so the fit is the same hot and cold. The same fit seals the fresh air: the
  sponge ring and the slip ring of revision A are gone.
- **Detent and stop.** Each ball runs up a ramp on the hub's tongue and drops onto a short slope with a clack, just as the
  stop block meets the lug. The slope keeps pushing the drum against its stop.
- **One way only.** The block at the back (90 degrees) is wider. Rails close every gap but three openings. An engraved
  triangle on the drum shows where it goes in.
- **The inlet looks like a base.** The hub's flange edge is a plain chamfered black ring. The gasket under it is cut from
  black sheet and ends 0.3 mm inside the ring. No lip, no slit, nothing pale, nothing that holds water.
- **The drum's four screw columns** get brass heat-set inserts in plain round columns. Nothing shows in the exhaust seam.
- **The numbers (est.):** twist 0.48 to 0.89 N m at room temperature and 1.07 N m dry at 100 C (limits 1.0 and 1.3).
  The head's top moves 0.05 to 0.10 mm under a push of up to 13 N, 0.11 to 0.17 mm at 20 N and 0.14 to 0.19 mm at 50 N
  (revision A: 0.36 to 0.62). Brief 10.32 item 1 allows 0.10 mm up to 20 N and 0.20 mm at 50 N: the 50 N figure is met;
  between 13 and 20 N the figure is passed by up to 0.07 mm, because the drum then tilts onto its down stop (section 15).

## 1. The concept

### 1.1 Why this arrangement

| Question | Decision | Reason |
|---|---|---|
| Where is the joint? | In the ring r 54 to 60 between the glass and the deck, behind the skirt | The only place with room. At r 42 the under-deck channel is the fresh-air path's narrow place (17.15 cm2) and must stay free |
| Which part carries which feature? | Hub: lugs pointing outward. Drum: feet pointing inward from the skirt wall | The hub stays one turned and milled part. The feet are tied into the skirt wall and through it into the ring beam and the deck |
| Which way is the drum seated? | **Up**, against the lugs' undersides | Lifting by the head needs no preload: the load path is already closed |
| What is the spring? | Three bought ball-nose spring plungers (steel spring, steel ball on anodised aluminium) | Brief 10.17 item 2: no nylon spring. The ball gives the detent |
| What stops the drum going down? | The plungers' steel bodies on the hub's tongues, 0.09 mm away, set by feel | Brief 10.28 item 1. A printed gap (plus or minus 0.3) cannot be the stop. The thread sets it against the hub itself |
| **What holds the drum sideways?** | **A pilot: aluminium sleeve in the drum over an aluminium register on the hub** | See the three rows below |
| Why not a cone on the seat faces (both lens reviews proposed 45 degrees)? | **Rejected** | The nylon drum grows 0.35 to 0.39 mm more in radius than the aluminium hub between 20 and 110 C (physics review rows 27, 28). On a 45 degree cone that is 0.35 to 0.39 mm of height at every heat cycle: the 0.09 mm down stop would open to 0.45 mm hot and each ball would lose all of its 0.59 mm of push. The print's radius error (0.33 worst) would also become height: the lid's worst-case height is 132.98 of 133.0 today |
| Why not V grooves or keys that the springs press together? | Rejected | A sprung face that holds 20 N sideways also resists the twist: at least 2 N m to unlock (est.; sideways hold x 1.5 x the radius 0.057 m) |
| Why not a ring bonded inside the skirt over the lug ends (general review, option c)? | Rejected | It cannot be put in: the feet reach in to r 54.6 below it. And any metal piece that sits in the nylon moves with the nylon unless it is a closed ring that centres on the hub. The inlet sleeve is such a ring, it exists already, and it is in the middle |
| Why aluminium on aluminium? | Same growth, hub and sleeve | Radial play 0.05 to 0.10 mm at 20 C and at 110 C. Any nylon to aluminium fit at r 36 would change by 0.25 mm |
| Is the hub still one part, the drum still printed? | Yes | Brief 10.17 item 5. The pilot sleeve M-F02 changes from printed nylon to turned aluminium |

### 1.2 Section sketch

![section through a lug block](joint/fig_section.png)

`joint/fig_section.png`: section through a block, drum locked. The white dashed line is the hub's top between the blocks.

### 1.3 The bayonet path, unrolled

![developed view](joint/fig_developed.png)

`joint/fig_developed.png`. Upper picture, at r 58: the drum's claw seen from the axis. Lower picture, at r 47.6: the ball.

| Stage | Turn left to go | What happens | What stops a mistake |
|---|---|---|---|
| Put on | any | The drum rests on the three lug tops with its rails or with shelves and feet. Turn it clockwise | The skirt's inner chamfer centres it on the lugs (1.5 mm of lead). The pilot sleeve's bore is 1.0 mm larger in radius than the cartridge's chimney |
| Entry | 30 to 28 | The three lugs meet the three openings together. The drum drops 3 mm onto the lug tops (ring beam on lug tops, 0.4 mm under its locked height). In the last 1.8 mm of the drop the pilot slips over the hub's rim | Rails close every other arc. The 22 degree key lug enters only its own 26 degree opening. The triangle on the drum stands over the wide block |
| Free turn | 28 to 14 | Shelves and feet slide under the lugs. Nothing else touches: the balls pass 0.31 mm over the relieved hub top (0.69 with the drum held at its locked height). Torque under 0.02 N m | - |
| Ramp | 14 to 3 | The three balls meet the ramps (1.50 rise over 9.1 mm). First they lift the drum 0.4 mm onto its seat, then they are pushed in 0.71 mm. Torque rises to its peak | - |
| Track | 3 to 1 | Balls on the flat track. The plunger bodies are over the tongues, 0.09 mm up | - |
| Flank and stop | 0 | Balls run 0.62 mm down the 15 degree flank: clack. The stop blocks meet the lugs' flanks. The balls stay on the slope and keep pushing the drum against the stop with 2.9 to 5.5 N | Hard stop: a nylon block 7.9 mm thick on aluminium |
| Unlock | - | Turn anti-clockwise. The balls climb the flank (the detent), cross the track, run down the ramps, which help | - |

## 2. Dimensions, tolerances, fits

### 2.1 Hub M-H01 (6061-T6, black anodise Type II 8 to 15 micrometres, NO bead blasting)

**Kept exactly as r3:** sleeve, thread M87.6 x 1.5, relief groove, spring groove, underside cone, well bore dia 70.90,
annulus windows, twelve notches, hub top z 3.70 from the well to r 44.2, the flange top line from (51.0, 1.23) to
(54.0, 0.27), the flange's edge at r 54.0, the gasket cone under it.

**Deleted:** the three lugs z 3.0 to 4.2; the square rim edge; revision A's ring to r 55.9 with its lip.

| Feature | Dimension | Tolerance, reason |
|---|---|---|
| Hub top between the blocks | From (44.2, 3.70) down to (**44.9, 3.00**), then straight to (51.0, 1.23), then the r3 line to (54.0, 0.27). R1.0 on the two corners | Milled (revision A milled this region too). The flange stays 1.2 mm thick or more over the spring groove (r3: 1.25 at its thinnest) |
| Base ring | The flange's edge: face at r **54.0** from z -0.93 up to z -0.27, then a **0.8 x 45 degree** chamfer to (53.2, 0.53) | Dia 108.0 plus or minus 0.1, as r3. No lip. Black |
| Blocks | Three, centred at **90, 205 and 330 degrees**. Post and lug **22 degrees wide at 90 (the key)**, **16 degrees** at 205 and 330 | Flanks radial, plus or minus 0.1 mm. Angles plus or minus 0.1 degree |
| Tongue | The hub top plane z 3.70 carried out from r 44.2 to r 51.6, from **10 degrees clockwise** of the block's centre (11 at the key block) to **14 degrees counter-clockwise** | z 3.70 plus or minus 0.05 to the lug's underside. Ra 0.8 on the ball track r 46.3 to 48.9 |
| Post | r 51.6 to 54.0, from the flange top up to z 8.30, as wide as its block. Its outer face is flush with the base ring's face | Outer face dia 108.0 plus or minus 0.1 (turned). Thickness 2.4 |
| Lug | r 54.0 to **58.5**, z **5.30 to 8.30** (3.00 thick), as wide as its block | Thickness 3.00 plus or minus 0.05. Outer face dia 117.0 0 / -0.1 |
| Lug underside | **1.60 plus or minus 0.05 above the hub top plane** | This one dimension sets the seat against the track and the stop |
| Lug root | **R1.0** where the underside meets the post's face | Brief 10.17: 1.0 or more |
| Lug edges | Outer lower edge: 0.6 x 45 degrees. Outer upper edge: **R1.5**. The two outer upright corners (in plan): **R1.0**. Others R0.3 | The lower chamfer clears the foot's R1.0 root. The stop face left on a flank is 3.5 x 3.0 mm |
| Blocks' feet | **R3.0** where every flank of a post and of a tongue meets the flange top | The dia 6 ball-nose cutter leaves it. The blocks grow out of the ring |
| Ramp | One flat face on each tongue's counter-clockwise side, across the whole tongue (r 44.2 to 51.6). With y measured square to the block's centre line: z = 3.70 at y = 2.49 (the +3 degree line at r 47.6), falling to z **2.20** at y = 11.52 (the +14 degree line at r 47.6): z = 3.70 - 0.1662 x (y - 2.49). It runs out at the tongue's edge | Slope 9.4 degrees plus or minus 0.5. Ra 0.8, cusps 0.02 or less |
| Detent | One per tongue, across the track from r 46.6 to 48.6. Seen along the track, going clockwise: the track's edge at **0.62 mm before** the block's centre line (counter-clockwise side); from it a flat flank falls **15 degrees** over a length of **1.5** (0.39 deep); then a 45 degree back face rises to the track | Flank angle plus or minus 1 degree. Edge position plus or minus 0.05. Cut with a small ball-nose; a corner radius up to 0.5 at the foot of the flank is allowed |
| Register on the well rim | The rim's outside turned to dia **72.50 0 / -0.05** from z 3.70 down to z **0.9** (the level of the rib tops). 0.4 x 45 degrees on its top outer edge | The rim's wall is 0.80 there (r 35.45 to 36.25). Turned in the same set-up as the lug ring: concentric with the thread within 0.05 |
| Six ribs | r 36.6 to 42.0 as r3, but their tops at z **0.9** (r3: 3.2) | Room for the pilot's skirt. The annulus keeps its sections (section 5.1) |

Mass 36.3 g (mock-up; r3 37.0 g). Largest diameter 117.0 (r3: 111.0): bar stock dia 120.

### 2.2 Lower drum M-FW01 (MJF PA12, black)

**Kept exactly as r3:** outside dia 123, skirt edge z 0.30 with its 0.5 land and R0.25, inner chamfer (60.0, 2.3) to
(61.0, 0.3), skirt inner face r 60.0, deck underside z 10.2, land, recess, bellmouth, seam floor and lip, guard pips.

**Deleted:** the three hooks with their teeth and detent bumps; the three seat ribs; the three snap hooks of the sleeve.

All angles are for the locked drum. For a block centred at angle a with half width h (11 degrees for the key block at
90, 8 degrees for the other two):

| Feature | Dimension | Tolerance, reason |
|---|---|---|
| Ring beam | All round: r **56.6** to the skirt, z **8.70** to the deck (10.2); 0.5 x 45 degrees on its lower inner edge | Its underside is the landing face while the drum is turned: 0.40 over the lug tops |
| Opening | From a - 30 - h - 2 to a - 30 + h + 2 degrees. Nothing below z 8.7 inside r 59.0 | 20 degrees wide for a 16 degree lug, 26 for the key lug |
| Lead shelf | From a - 30 + h + 2 to a - h - 1 degrees; r **56.6** to the skirt wall; z 2.30 to 5.30. Lead-in at its leading (clockwise) end: the top falls 0.8 over the first 8 degrees | It stops a lug from rising between the opening and the foot. Narrow, so that air passes inside it |
| Foot | From a - h - 1 to a + h degrees: only under the locked lug; r **54.6** to the skirt wall; z **2.30 to 5.30** | Top face z 5.30: flat within 0.1 over the seat band r 55.2 to 57.9 |
| Foot edges | Inner top edge 0.6 x 45 degrees. **R1.0** where the top meets the thick wall. Lower edges R0.5 | The chamfer clears the lug's R1.0 root |
| Stop block | From a + h to a + h + 8 degrees; r 54.6 to the skirt wall; **z 5.30 up into the deck. Nothing below z 5.30.** **R1.0** where it meets the thick wall and the ring beam | Its clockwise face is the hard stop. 7.9 mm thick at r 56.5. Air passes under it |
| Thick wall | From the opening's start to the stop block's end: skirt inner face at r **59.0** (wall 2.5) from z 5.30 to the ring beam; 45 degree lead-in below it from (60.0, 4.3) to (59.0, 5.3) | 0.50 from the lug's end. It guides the drum until the pilot takes over |
| Rail | In each closed arc: the ring beam hangs down to z **5.70**, r 56.6 to the skirt | A lug cannot rise there |
| Plunger boss | Three: dia **6.4** about (r **47.6**, angle a). Lower face z **4.50**, 0.3 x 45 degrees on its edge; through the deck to z 14.3. **Through hole dia 3.5** | The M4 plunger cuts its own thread (brief 10.28 item 3). 1.2 mm of nylon outside the thread. Hole size UNCONFIRMED until the test block (section 8.3) |
| Deck pad | Round each boss: dia **11.0** about the plunger's axis, underside z **9.4** (the deck is 2.1 thick there), R0.5 at its edge | The deck under the spring's steady push: 1.6 MPa (limit 3). It passes 1.1 over the post's top |
| Catches | Three **rigid** catches at 60, 180 and 300 degrees for the pilot sleeve's flange: leg r 39.3 to 40.4, catch tip r 38.3, catch top face z 8.45, 4.0 wide. No flexing | The sleeve's flange has three flats and is turned under them (section 2.3) |

The three claws, in numbers (degrees, locked drum):

| Block | Opening | Lead shelf | Foot | Stop block | Closed arc with rail |
|---|---|---|---|---|---|
| 90 (key, 22 wide) | 47 to 73 | 73 to 78 | 78 to 101 | 101 to 109 | 109 to 165 |
| 205 (16 wide) | 165 to 185 | 185 to 196 | 196 to 213 | 213 to 221 | 221 to 290 |
| 330 (16 wide) | 290 to 310 | 310 to 321 | 321 to 338 | 338 to 346 | 346 to 47 |

Mass 31.9 g (mock-up; r3 26.4 g).

### 2.3 Pilot sleeve M-F02 and the other parts of the joint

**Pilot sleeve M-F02: turned 6061-T6, black anodise Type II (r3: printed nylon).** It keeps the inlet guard in place as
before, and now it also centres the drum on the hub and seals the fresh air.

| Feature | Dimension | Reason |
|---|---|---|
| Tube | r 35.8 to 37.0, from the flange down to its end at z **1.9** | Outside r 37.0 as r3: the annulus entry keeps its 12.41 cm2 |
| Pilot bore | Dia **72.60 +0.05 / 0** from the tube's end (z 1.9) up to a shoulder at z 4.6; 0.5 x 45 degrees at its mouth. Above the shoulder the bore is r 35.8 as r3 | Radial clearance on the hub's register **0.05 to 0.10**. Skirt wall 0.70. Length over the register 1.8, of which 0.9 is full cylinder after both chamfers |
| Flange | r 35.8 to **39.1**, z 8.5 to 9.5; top stepped down to z 9.0 inside r 36.6 (under the guard's silicone ring, as r3) | It seats on the drum's land (z 9.5) |
| Rim | On the flange's outer edge: r 38.7 to 39.1, up to z 10.1 | Its bore (r 38.7) sits round the drum's land (r 38.6). Nylon inside aluminium: the fit tightens when hot, never loosens |
| Flats | Three, at 0, 120 and 240 degrees, each cut to r 38.0 through flange and rim (18 mm long) | They pass the three catches. The sleeve is pushed up to the land and turned 60 degrees: the catches are then under the full flange (0.8 of overlap) |
| Fixing | A thin bead of RTV108 on the land before the sleeve goes in. It fills the 0.10 gap round the land and beds the flange | Silicone joins the two materials without play and lets them grow differently. Stiffness about 2,000 N/mm or more sideways (est., UNCONFIRMED): 0.03 mm at 50 N |

Mass 6.3 g (est.; r3 sleeve with sponge 1.6 g).

| Part | Dimension |
|---|---|
| Ball plunger **BP-72** (3, bought) | McMaster-Carr **85015A46** (UNCONFIRMED data): thread M4 x 0.7, 9 mm long, 18-8 stainless, slotted, ball dia 2.5 standing 0.8 proud, 4.0 N at the first touch, 10.2 N pushed flush. Locked, its body's end stands **0.09 over the tongue** (one eighth of a turn back from touching) |
| Plug **M-F04** (3, new, MJF PA12 black) | Pin dia 3.5 x 1.0 with a head dia 5.2 x 0.6. Pushed into the top of each plunger hole after the setting. It hides the plunger's end from the exhaust seam (brief 10.18 item 1). Order 6 |
| Gasket **G1** (lid definition's part) | Cut from **black** silicone sheet 1.6 mm, r 50.0 to **53.7** (r3: semi-clear, to r 54.0). Thickness and seat unchanged |
| Deleted | Slip ring M-F03 (revision A); sponge seal ring BP-42 |

### 2.4 Tolerances by process

| Process | What is assumed | Source |
|---|---|---|
| JLCCNC turning and milling | Plus or minus 0.05 on the dimensions the drawing states; ISO 2768-m elsewhere | R1 6.3, R9 |
| JLC3DP MJF PA12 | Plus or minus 0.3 mm guaranteed up to 100 mm, 0.3 % above. "Likely" = plus or minus 0.15 on a dimension under 20 mm inside one part (est.) | R1 6.1 |
| Printed against machined, moving | 0.5 clearance or more per side | R1 6.1 |
| Heat-set insert set with a flat block | Flush within 0.05 (est.) | Section 7 |
| Plunger set by feel | Plus or minus one thirty-second of a turn: plus or minus 0.02 mm (est.) | Section 13.2 |

### 2.5 Fit table

"Worst" = every tolerance at its limit. "Likely" = root sum of squares with the likely print tolerance. Hot = 110 C:
nylon to aluminium radial clearances grow by about 0.35 mm at r 58 and 0.33 at r 48; heights change by less than 0.03 mm.

| Fit | Nominal | Likely | Worst | What it does |
|---|---|---|---|---|
| Foot top to lug underside | 0 (contact) | - | - | The seat (up) |
| **Plunger body to the tongue** | **0.09** | 0.07 to 0.11 | up to 0.23 after 1,000 hot hours if never re-set (est.) | **The stop (down). Set by feel, section 13.2** |
| **Pilot bore on the register, radial** | **0.075** | - | **0.05 to 0.10**, hot and cold | **Sideways** |
| Lug top to ring beam | 0.40 | 0.20 to 0.60 | 0.05 to 0.75 | Landing face while turning. Not the stop |
| Lug end r 58.5 to thick wall r 59.0 | 0.50 | 0.3 to 0.7 | 0.12 to 0.88; hot 0.85 | Guides the drum until the pilot enters |
| Pilot lead-in (two chamfers) against that | 0.9 of capture | - | 0.88 needed | The pilot always finds the rim |
| Foot inner end r 54.6 to post r 54.0 | 0.60 | 0.4 to 0.8 | 0.22 to 0.98 | Free |
| Lug in its opening, each side | 2.0 degrees = 2.0 mm | 1.7 to 2.3 | 1.5 to 2.5 | Entry |
| Lug body under a shelf, a rail or the ring beam: radial overlap | 1.9 | - | 1.0 with the drum 0.88 off centre | A lug cannot slip past. The R1.5 on its top edge is a lead-in |
| Boss dia 6.4 to the post's inner face r 51.6 | 0.80 | 0.6 to 1.0 | 0.45; hot 0.45 nominal, 0.10 worst | Free, hot and cold (revision A: 0.50, jammed hot) |
| Boss face z 4.50 to the track | 0.80 | 0.65 to 0.95 | 0.50 to 1.10 | Free also with the drum 0.75 low |
| Ball pushed in: on the track / on the flank | 0.71 / 0.59 | set against the hub: the print is not in it | 0.47 to 0.68 on the flank over the stop's tolerance | 0.09 of travel is left: the body touches first, the ball cannot go solid |
| Ball's rest place on the flank, past its top edge | 0.62 | 0.42 to 0.82 | 0.27 to 0.97 | Wholly on the flank from 0.16 to 1.08 |
| Free ball over the relieved hub top, free turn | 0.69 (0.31 with the drum 0.4 low) | - | touches lightly if the drum drops more than 0.72 | No dragging |
| Plunger body over the hub, free turn | 0.95 | - | 0.2 with the drum 0.75 low | No dragging |
| Stop block to lug flank | 0 (contact) | - | - | Locked: the angle |
| Flange edge to the glass | 1.4 | - | - | Filled by G1 to r 53.7: no slit |
| Pilot skirt's end over the rib tops / shoulder over the rim | 1.0 / 0.9 | - | 0.25 / 0.15 with the drum 0.75 low | Free |
| Pilot tube bore to the chimney r 35.25 | 0.55 | - | as r3 | Free |
| Sleeve rim on the drum's land, radial | 0.10 | 0 to 0.25 | filled with RTV108 | Fixed |

The script measured the nominal values on the solids (section 9).

## 3. Strength

Script `joint/r4_joint_calc.py`, part D; full table in `joint/r4_joint_calc.out`.

**Loads.** Lifting: 45 N on the three feet and 49.4 N above them (lower lid 1.40 kg, shock factor 3). Sideways: 50 N on
the **head's top (z 54.6)**, no shock factor. Abuse: 5 N m at the hard stop. A knock of 110 N on one down stop.
**Limits (brief 10.15):** nylon 12 MPa in a shock, 3 MPa for long. Aluminium 6061-T6: 215 MPa at 130 C (est.).

### 3.1 Lifting by the head, from the fingers down

| # | Section | Stress (MPa) | Limit | Factor |
|---|---|---|---|---|
| 1 | Collar: four M3 inserts hold the head's floor (owned by `R4_head.md`): pull-out 12.4 N each | 12.4 N | 200 N hot (est., R13) | 16 |
| 2 | Neck wall dia 56 / 52: tension; carried on edge | 0.15; 1.01 | 12 | 82; 12 |
| 3 | **Drum-top skin at the neck's foot** (M-T01: R3.5 foot, skin 1.8 from r 28 to r 36, brief 10.32 item 3) | 4.9 | 12 | 2.4 |
| 4 | Cap band as a ring on four columns, longest span 100 degrees | 5.3 | 12 | 2.3 |
| 5 | Column: M3 insert in the drum top, pull-out | 12.4 N | 200 N hot (est.) | 16 |
| 6 | Column screw M3 18-8 (91292A112): clamp 833 N at 0.5 N m (est.) plus the lift | 168 | 450 (proof) | 2.7 |
| 7 | Column: sleeve flange on the nylon pocket floor (12.2 mm2 each) | 1.02 | 12 | 12 |
| 8 | Column: 2.7 mm of nylon over the pocket, shear; stub wall dia 9.4 / 7.0, tension | 0.21; 0.40 | 7; 12 | 33; 30 |
| 9 | Skirt wall 2.5 above a foot (16 degrees of it): tension; bending by the foot's moment | 0.36; 3.2 | 12 | 34; 3.8 |
| 10 | Foot at its root (3.0 x 17.5): bending; with the R1.0 root (factor 1.5, est.); shear | 1.4; 2.1; 0.43 | 12; 12; 7 | 8.6; 5.7; 16 |
| 11 | Seat face foot on lug (42.6 mm2 each): bearing | 0.35 | 12 | 34 |
| 12 | Hub lug at its root (3.0 x 15.1, aluminium); hub post (2.4 x 14.7) | 1.7; 4.4 | 215 | 127; 49 |
| 13 | Glass hanging from hub and nut: plate bending (est.) | 4.9 | 40 (est.) | 8 |

**Long-term loads on the nylon** (limit 3 MPa) under the steady preload of 23.6 N on the seat: seat faces 0.18 MPa, foot
root 0.73 MPa, skirt wall above the foot 1.66 MPa, the deck pad round a plunger boss 1.6 MPa, the plain deck at the
pad's edge 1.9 MPa (both est., scaled from the physics review's plate figure of 3.9 MPa for the 1.3 mm deck).

### 3.2 Sideways push of 50 N on the head's top

| Section | Value | Limit | Factor |
|---|---|---|---|
| Neck wall at its foot: bending, 50 N x 28 mm | 0.31 MPa | 12 | 39 |
| **Drum-top skin at the neck's foot** (M-T01; R3.5 foot, skin 1.8 as ruled in 10.32 item 3; est.) | 9.6 MPa (13.8 with the 1.5 skin) | 12 | 1.3 |
| Columns at the joint plane z 17: pull on each of the two far columns | 12.5 N | 200 N | 16 |
| Column sleeve in its hole: bearing | 0.93 MPa | 12 | 13 |
| Pilot: 50 N on the fit (dia 72.5 x 0.9, aluminium on aluminium) | 0.8 MPa | 215 | 280 |
| Pilot sleeve's rim on the drum's land (nylon) | 1.1 MPa | 12 | 11 |
| Down stop: 25 N on one plunger body, 6.5 mm2 of steel on aluminium | 3.8 MPa | 215 | 56 |
| The same under a knock of 110 N: the plunger's thread in the nylon (hole dia 3.5, 8.2 long) | 2.9 MPa shear | 7 | 2.4 |
| Glass round the hole, 3.0 mm tempered: plate bending (est.) | 5.6 MPa | 40 (est.) | 7.2 |
| Gasket G1 under the flange: pressure change at its edge | 0.09 MPa | clamp 0.14 (est.) | It stays squeezed all round |

**The weak link is not in the joint.** It is the drum-top skin at the neck's foot (M-T01): factor 1.3 with the 1.8 mm
skin that brief 10.32 item 3 rules (it was 0.9 with 1.5 mm). The plate formulas are recalled, not looked up: est.

### 3.3 Too much torque at the stop (5 N m)

| Section | Stress (MPa) | Limit | Factor |
|---|---|---|---|
| One stop block alone on its lug flank (10.5 mm2 with the R1.0 corners): bearing | 8.4 | 12 | 1.4 |
| Three blocks sharing | 2.8 | 12 | 4.3 |
| One block alone as a rib from the wall (7.9 thick, 4.9 high): bending | 4.3 | 12 | 2.8 |
| At the largest working torque, 1.3 N m, one block: bending | 1.1 | 12 | 11 |

### 3.4 Creep, and what it does to the down stop

Each foot carries 7.9 N for as long as the drum is locked. With a creep modulus of 120 MPa (1,000 hours at 100 to 130 C,
est.) the wall above the foot turns and the seat band sinks 0.10 mm (the shelf and the neighbouring wall are not counted:
the true figure is smaller). The deck pad gives 0.04 mm (revision A's plain deck: 0.18). The drum rises by that much on
the hub and takes the plungers with it: **the down stop's play grows from 0.09 to about 0.23 mm (est.) over a long hot
life if it is never re-set.** Most of it comes early. Hence the check after the first two cooks (section 13.4).

## 4. Preload, torque, detent, rigidity

Script `joint/r4_joint_calc.py`, parts A to C.

### 4.1 Preload

- Each plunger is turned in until its body touches the tongue, then one eighth of a turn back: 0.0875 mm.
- The ball is then pushed in **0.71 mm on the track and 0.59 mm on the detent flank**. Force each: 4.0 + 7.75 x 0.59 = 8.6 N.
  Three: **25.7 N.** Less the upper lid's weight: 23.6 N on the seat. (Lead: 20 N or more.)
- The printed parts are not in this chain. The setting is made against the hub itself.

| Case | Ball pushed in (mm) | One plunger (N) | Three (N) |
|---|---|---|---|
| Nominal | 0.59 | 8.6 | **25.7** |
| Spring 20 % weak (est. scatter) | 0.59 | 6.9 | 20.6 |
| Spring 20 % strong | 0.59 | 10.3 | 30.9 |
| Set one sixteenth of a turn too far back | 0.55 | 8.2 | 24.7 |
| Stop block 0.45 early / late (ball higher / lower on the flank) | 0.68 / 0.47 | 9.3 / 7.7 | 27.9 / 22.9 |

### 4.2 Twist torque

T lock = N seat x mu seat x r seat + F plungers x r track x tan(ramp + ball's friction angle).
T unlock = the same with the detent flank (15 degrees) in place of the ramp (9.4 degrees).
Radii: seat 56.55 mm, ball track 47.6 mm. No sponge and no slip ring rub any more.

**Friction values used (est.):** nylon on anodised aluminium 0.12 greasy, 0.30 dry at 20 C, 0.40 dry at 100 C; steel
ball on anodised aluminium 0.05, 0.12, 0.15.

| Case | State | Lock (ramp top) | On the track | Unlock (up the flank) | Of which the detent | Limit (10.28) |
|---|---|---|---|---|---|---|
| **Nominal** | greasy | **0.48** | 0.25 | **0.55** | 0.39 | 1.0 |
| | dry, 20 C | **0.85** | 0.61 | **0.89** | 0.49 | 1.0 |
| | dry, 100 C | **1.04** | 0.80 | **1.07** | 0.53 | 1.3 |
| Spring 20 % strong | greasy / dry 20 C / dry 100 C | 0.57 / 1.02 / 1.26 | | 0.67 / **1.08** / 1.29 | | 1.0 / 1.0 / 1.3 |
| Spring 20 % weak | greasy / dry 20 C / dry 100 C | 0.38 / 0.67 / 0.82 | | 0.44 / 0.71 / 0.84 | | |
| Spring 20 % strong, PTFE grease on the three seat faces | 20 C / 100 C | 0.69 / 0.75 | | 0.78 / 0.83 | | |

- **Nominal: inside the lead's limits in every state.** Revision A's rigid setting: 1.04 dry at 20 C, 1.26 hot.
- With a spring 20 % stronger than the catalogue value, unlocking dry at room temperature is 1.08 N m: 0.08 over. A
  drop of the PTFE grease (already on the list) on the three lug undersides brings it to 0.78. It is a care step
  (section 13.5), and the first-fit check 13.3 step 5 asks for it if the twist feels stiff.
- Free turn: under 0.02 N m. The turn is light for 14 degrees, then it rises smoothly on the ramps.
- The lid on a pan holds about 1.1 N m before it turns on the rim, and the hub in the glass about 1 N m greasy (brief
  10.8). Dry and hot, the lid must be held by its rim or basket to unlock. The cook's page says so.

### 4.3 The detent

- Three balls, 8.6 N each, on flanks of 15 degrees.
- To unlock, the balls climb the flank: 0.39 to 0.53 N m of the unlock torque. It hardly depends on grease.
- **The flank pushes the drum onto its stop:** 5.5 N greasy, 3.7 N dry, 2.9 N dry at 100 C (tangential, at r 47.6). The
  ball rests on the slope, never past a centre. Revision A's spherical pocket gave 0 dry (reviews F3, physics 4).
- Seat friction is larger than this push. So the hand, not the detent, brings the drum to the stop. Once there, flank and
  friction both hold it. Turn to the stop: the clack is the stop block on the lug.
- Window: the ball is wholly on the flank from 0.16 to 1.08 mm past its top edge. It rests at 0.62. The stop's tolerance
  from the prints is plus or minus 0.20 likely and plus or minus 0.35 worst. It fits with 0.11 to spare.
- The detent is a straight groove across the track. A ball that sits 0.33 mm further out when hot, or 0.3 mm off by the
  print, meets the same slope.
- Hertz pressure of the ball on the track: about 1,570 MPa (est.). The balls will polish three bright lines 0.1 mm wide
  on the tongues, and the plunger bodies may mark them when the head is pushed hard. The tongues are seen when the upper
  lid is off. Said here so that nobody is surprised (hands review, finding 2).
- Whether the clack is loud enough is UNCONFIRMED (section 14).

### 4.4 Rigidity: the lead's rule, number by number

Brief 10.28 item 1 asked: down stop set to 0.10 mm or less; no movement up to 20 N at the head's top; 0.15 mm at 50 N.
**Brief 10.32 item 1 replaces these figures:** movement of the head's top 0.10 mm or less up to 20 N in any direction
and 0.20 mm or less at 50 N, no damage, no opening. The table gives what revision B reaches against both.

| Rule | Revision B (est.) | Met? |
|---|---|---|
| Down stop 0.10 mm or less | 0.09 mm, set by feel against the hub | Yes when set. It grows by creep (3.4): re-check |
| Up (lifting) | Hard seat, no play, any load | Yes |
| Sideways | Pilot: hard after 0.05 to 0.10 mm. Inside that play only seat friction holds: 2.8 N greasy, 7.1 N dry, 9.4 N dry at 100 C | Accepted by 10.32 (0.10 or less). Revision A: 0.3 to 0.5 mm, 0.6 to 0.9 at the worst print |
| Tilt: a push on the head's top | Holding moment 0.65 to 0.69 N m: **no tilt up to 13.1 N** (10.3 N with a weak spring). Past that the drum tilts 0.07 degrees until the plunger body meets the tongue: **0.06 mm at the head's top** | Stronger plungers are not taken (10.32 item 1) |
| Up to 13 N on the head's top: movement, all causes | Pilot only: **0.05 to 0.10 mm** | Yes (10.32: 0.10) |
| At 20 N on the head's top, in a direction that tilts | Pilot 0.05 to 0.10 + tilt 0.059 + give of the boss 0.006 = **0.11 to 0.17 mm** | **No: up to 0.07 over** 10.32's 0.10. Section 15 |
| At 50 N: movement of the head's top, all causes | Tilt 0.059 + give of the boss 0.032 + pilot 0.05 to 0.10 = **0.14 to 0.19 mm** | Yes (10.32: 0.20). Revision A at its rigid setting: 0.36 to 0.62 |
| At 50 N: damage, opening | Stop 25 N on steel: 3.8 MPa. Feet stay under the lugs | Yes |
| Twist 1.0 N m at room temperature, 1.3 dry at 100 C | 0.48 to 0.89; 1.07 | Yes, nominal |

**Carrying the lid by its head, tilted** (the lower lid, 13.5 N, hangs from the joint; its centre of mass is about 48 mm
under the seat plane, est., range 35 to 65):

| Tilt | Tilting moment (N m) at 35 / 48 / 65 mm | Hold (N m) | Result | Sideways on the pilot |
|---|---|---|---|---|
| 30 degrees | 0.24 / 0.32 / 0.44 | 0.98 | Holds | 6.7 N, hard |
| 45 degrees | 0.33 / 0.46 / 0.62 | 0.92 | Holds | 9.5 N, hard |
| 60 degrees | 0.41 / 0.56 / 0.76 | 0.85 | Holds | 11.7 N, hard |
| 90 degrees (glass upright) | 0.47 / 0.65 / 0.88 | 0.67 | Holds at 48 mm. At 65 mm it opens by the stop's play: 0.09 mm | 13.5 N, hard |

- So the purpose of the rule is met up to 60 degrees of tilt with a factor of 1.1 or more, and at 90 degrees it is at its
  edge. The clunk of revision A (0.2 to 0.5 mm) is gone. What is left is 0.05 to 0.10 mm.
- **Why not 20 N with no tilt at all:** a three-point seat with springs holds a tilting moment of spring force x
  26 to 30 mm. 20 N at the head's top is 0.99 N m: it needs about 38 N of springs, 12 to 13 N per plunger. The M4
  plunger gives 10.2 N at the most, and stronger ones would push the twist over 1.0 N m (brief 10.32 item 1).
- **Why not a tighter pilot:** 0.05 mm of least clearance lets the hub be 60 K warmer than the sleeve before the fit
  closes (a cool upper lid put on a hot lower lid). The fit stays 0.05 to 0.10 with standard tolerances, and JLCCNC is
  asked in the quote what it holds (brief 10.32 item 2).

### 4.5 What the cook feels

| Step | Feel |
|---|---|
| Put the upper lid on, triangle over the wide block, turn clockwise | It **drops** 3 mm: it has found its place |
| Go on turning | Free for 14 degrees |
| Last 14 degrees | Resistance grows smoothly: the balls go up the ramps |
| End | **Clack**, and a firm stop |
| Lift the whole lid by its head | Solid. Nothing shifts |
| Press the button | Nothing moves (3 N against 26 N) |
| Push the head sideways, hard | Solid. A push over about 13 N moves the head's top 0.1 to 0.2 mm against steel |
| Take off: turn anti-clockwise | A short firm start (0.55 to 0.9 N m), then it runs free, helped by the ramps. Lift off |
| If it does not turn | Hold the rim or the basket. Dry cloth if hot |

## 5. The fresh-air path

### 5.1 The named sections

Computed by the model's own function `checks.flow_areas()` (run by the mock-up script), and by the formula of
`docs/P1_r2_checks.py` for the annulus entry.

| Section | r3 (cm2) | r4 (cm2) | Change | Why it does not change |
|---|---|---|---|---|
| Shadow gap at the drum foot | 19.51 | **19.51** | 0 % | Skirt edge z 0.30 and dia 123 untouched; the glass untouched |
| Under-skirt path | 18.47 (17.91 with the 0.16 frit of V4) | **18.47** | 0 % | Its narrowest place is at the foot's inner edge. Nothing new comes near it |
| Under-deck channel at r 42 | 17.15 | **17.15** | 0 % | Deck z 10.2 and hub top z 3.7 untouched there. Bosses and pads start at r 42.1 |
| Entry to the annulus beside the sleeve | 12.41 | **12.41** | 0 % | The pilot sleeve's outside is r 37.0, as the r3 sleeve and sponge |
| Hub annulus | 12.89 (model) | 12.89 | 0 % | Below z 0.9 untouched. From z 0.9 to 1.9 the ribs are gone and the rim is thinner (14.1). From z 1.9 to 3.7 the sleeve's skirt stands in it at r 37.0: 12.41, the same as the entry |
| Seam entry | 13.77 | **13.77** | 0 % | Seam faces untouched (section 7) |

### 5.2 Every section between the drum and the hub, net of blocks, feet, shelves, rails, bosses and pads

The V4 method (`passage_min`): from each point of the drum's wall to the nearest point of the glass or hub, revolved,
with the arcs that lie inside a block, tongue, foot, shelf, stop block, rail, thick wall, boss or pad taken out.

| Station (point on the drum) | r3 gross | r3 net | r4 gross | r4 net | Change of net |
|---|---|---|---|---|---|
| Foot outer edge r 61.5 (the shadow gap) | 19.27 | 19.27 | 19.27 | 19.27 | +0.0 % |
| Foot inner edge r 61.0 (under-skirt throat) | 18.47 | 18.47 | 18.47 | 18.47 | +0.0 % |
| Skirt inner face, z 2.3 | 22.68 | 22.68 | 23.79 | 23.79 | +4.9 % |
| Deck underside r 54 | 29.84 | 28.80 | 31.36 | 27.44 | -4.7 % |
| Deck underside r 51 | 23.50 | 23.03 | 27.04 | 25.09 | +8.9 % |
| Deck underside r 49 | 20.51 | 20.31 | 24.30 | 22.29 | +9.8 % |
| Deck underside r 47 | 19.20 | 19.20 | 20.32 | 19.30 | +0.5 % |
| Deck underside r 45 | 18.38 | 18.11 | 18.36 | 17.85 | -1.4 % |
| Deck underside r 42 (named 17.15) | 17.15 | 17.15 | 17.15 | 17.15 | +0.0 % |

Sections cut on the r4 solids (0.02 mm cone shells) for comparison: drum point (42.0, 10.2): sampled 17.15, on the solids 17.05; drum point (61.0, 0.3): sampled 18.47, on the solids 18.32; drum point (54.1, 10.2): sampled 27.44, on the solids 27.33; drum point (49.0, 10.2): sampled 22.29, on the solids 22.96.

- **No named section falls.** The smallest section of the whole stretch is still r 42 (17.15).
- Revision A lost 0.6 to 5.4 % under the deck between r 45 and r 57 (accepted by brief 10.28 item 2). Revision B
  relieves the hub top there, so most of these sections are now larger than in r3.
- Two sections that have no name are still smaller than in r3: at r 54 (the lugs and feet stand there) and at r 45 (the
  bosses' inner edges and the pads). Both are far above 17.15 and inside what brief 10.28 item 2 accepted.
- From the skirt's inner corner the nearest wall is now the glass, 6.43 mm away (r3: the rim, 6.33; revision A: the
  ring's bevel, 5.98): the ring is back at r 54.0 and its edge is chamfered.

**The section at the claws (est.).** A locked claw closes its whole arc from the hub to the skirt, so the air crosses the
ring r 54 to 60 only beside the claws. `claw_section()` counts it that way:

| | r3 | r4 revision B |
|---|---|---|
| **Section at the claws (cm2)** | **19.33** | **20.58** |
| Parts | open arcs: 18.15; hook arcs (air passes under the hook foot, corner r 52.0): 0.68; side panels, 6: 0.51 | open arcs: 18.24; lead shelves (corner r 56.6): 0.95; feet under the lugs (closed by lug and post): 0.00; side panels under the feet, 9: 1.39 |

- Revision A: 18.21 cm2. Revision B is 6.4 % over r3 and 11.4 % over the under-skirt throat (18.47). It is an estimate of a three-dimensional flow by areas; the air test of the first run is the real check.

### 5.3 The fresh-air seal

- **What it must do:** keep fresh air from short-cutting from the annulus into the fan's inlet. About 80 Pa stand
  across it (est.).
- **How it seals now:** the pilot fit itself. A ring gap of 0.05 to 0.10 mm, 0.9 mm long (plus the two chamfers), all
  round. Leak: **0.011 to 0.091 l/s = 0.3 to 2.7 % of the fan's 3.4 l/s** (est., sleeve centred; more if it lies to one
  side). The cartridge's cup was accepted with 0.2 to 1.4 % (brief 10.29 item 3).
- No sponge, no bonded ring, nothing to cut, nothing that rubs. The smoke check of the first run (arch 6.5) stays.

## 6. How the inlet looks

Brief 10.17 item 4. Pictures from the mock-up solids (r4 revision B) and from the r3 parts, seen from the side at 300
degrees, the picture 68 mm wide. Gasket G1 is drawn black as it is now cut; G2 under the glass is drawn in the STEP's
colour (silicone on the black nut).

| Eye height | r3 | r4 revision B |
|---|---|---|
| level with the gap | ![](joint/inlet_view_r3_00.png) | ![](joint/inlet_view_r4_00.png) |
| 20 degrees above | ![](joint/inlet_view_r3_20.png) | ![](joint/inlet_view_r4_20.png) |
| 45 degrees above | ![](joint/inlet_view_r3_45.png) | ![](joint/inlet_view_r4_45.png) |

Also: `joint/hub_r4_from_above.png` (the hub on the glass, drawn grey; the blend radii of 2.1 are not in the mock-up) and
`joint/drum_r4_from_below.png` (the lower drum with plungers and pilot sleeve).

**What the pictures show** (each one viewed, 30 November). At eye level an even dark band stands under the drum's edge:
the hub's flange edge and the black gasket. In the r3 picture the same place is a pale band: the semi-clear gasket's
edge. Below it, through the glass, the grey ring is the nut with its gasket G2, and the round posts are the nut's, as
on r3. No hook, no lug, no post, no pale line. At 20 degrees only the drum, the glass and the nut's ring under the
glass are seen; at 45 degrees the glass.

### 6.1 What the eye meets, by geometry

| Eye height | What is seen through the gap |
|---|---|
| 0 degrees (level with the skirt's edge z 0.30) | The flange's chamfer and face, black, from z 0.5 down to z -0.93. Under it the black edge of G1, 0.3 mm back, down to the glass. One dark base all round. The feet are 2.0 above the line, the lugs 5.0. At the three blocks the post's foot rises flush from the ring's face |
| 10 to 20 degrees above | The lower part of the flange's face, G1's black edge, the glass |
| 45 degrees above | Glass only |
| 20 degrees from below (lid on a shelf above eye level) | The inner ends of the three feet's flat undersides: plain black nylon |

- **Nothing pale.** G1 is black. With a semi-clear G1 this design shows a pale band 1.4 mm tall: the black sheet is part
  of the design, not an option (section 14, U8).
- **No slit.** Between the flange's edge and the glass there is a step 0.3 deep and 1.4 high, filled by the gasket's
  edge. A cloth wipes it. Revision A's lip is withdrawn: it hid the gasket by 0.04 mm (review F9) and made a slit 0.6
  high and 1.6 deep that held water (hands 3, review F10).
- **The skirt's edge** keeps its 0.5 land and R0.25 all round.
- Colour: hub black anodised, drum black nylon, G1 black, pilot sleeve black anodised.

## 7. The four screw columns of the drum

Brief 10.18 items 1, 3, 4; 10.23; 10.28 item 4. Columns stay at r 51.2 and at 40, 125, 225 and 310 degrees.

### 7.1 What changes from r3

| | r3 | r4 |
|---|---|---|
| Drum top M-T01, column | Round stub dia 8 with a head block and a nut slot open along the rim | **One plain round column dia 8.4** from the skin down to z 17.0. Blind hole from below: dia **4.0 x 5.0 deep** for the insert, then dia 3.4 to z 23.5. 0.3 x 45 degrees on its lower outer edge |
| Thread | Captive M3 nut | **Brass heat-set insert BP-70, McMaster-Carr 94459A130**, M3 x 0.5, straight, 4.3 long (hole 4.0: UNCONFIRMED, R13). Set **flush with the column's end face** (z 17.0) |
| Sleeve M-S01 (turned SUS304) | Dia 5 x 9.0, bore 3.2 | **Flanged: barrel dia 5.0 x 3.10, flange dia 6.6 x 0.60, bore 3.2, overall 3.70 plus or minus 0.03** |
| Screw BP-16 | M3 x 12 button head, head proud under the deck | **M3 x 8 socket head cap, 18-8 stainless, McMaster-Carr 91292A112** (head 5.5 x 3.0, key 2.5), sunk 0.1 under flush in a pocket |
| Lower drum M-FW01, stub | Dia 8, hole dia 5.3 right through | **Dia 9.4 up to z 13.4, a cone to dia 8.4 at z 15.1, dia 8.4 to z 17.0** (0.3 x 45 degrees on its top edge). Pocket dia **7.0** from the deck's underside up to z **14.30**, 0.3 x 45 degrees at its mouth. Hole dia 5.3 above it. Relief dia 5.9 x 0.3 at the joint face |
| Under the flange | - | A ring of RTV108, squeezed to about 0.4 mm when the screw is tightened |

### 7.2 The stack, and what bears on what

| z | Part |
|---|---|
| 10.20 | Deck underside: mouth of the pocket |
| 10.30 to 13.30 | Screw head |
| 13.30 to 13.90 | Sleeve flange. The head bears on it: steel on steel |
| 13.90 to 14.30 | RTV108, cured in place between the flange and the pocket floor |
| 14.30 to 17.00 | Nylon of the lower drum's stub round the sleeve's barrel (2.70 +0 / -0.2) |
| 17.00 | Joint faces of the two drum halves. The sleeve's top meets the insert's face: steel on brass |
| 17.00 to 21.30 | Insert. The screw (8 mm under the head) ends at z 21.30: the whole insert is engaged |

- **The clamp runs metal to metal:** screw head, sleeve, insert. No nylon is in the clamp, so it does not relax when hot.
- **Tightening: with the short end of the key between thumb and one finger, until it stops. Do not lean on it.** That is
  0.4 to 0.6 N m. A quarter turn past snug would stretch the screw by 0.125 mm and break it or strip the insert (review F8).
- **The seam's width is set by the printed joint faces at z 17.0**, which touch. The sleeve is 0.4 longer than the nylon
  it passes through, so the screw cannot clamp the nylon: the gap under the flange is 0.40 nominal, 0.40 to 0.60 with
  the print note of 8.2.
- **The RTV fills that gap.** It is soft: the lower drum moves 0.07 mm on it when the lid hangs and about 0.22 mm in a
  shock (est., reviews physics 7, F15). r3 had 0.1 to 0.7 mm of free play there. Without the RTV the drum still hangs on
  the flanges.
- **Setting the insert flush:** push it in with the soldering iron until it stands about 0.3 proud, then at once press a
  flat piece of metal on it until the metal sits on the nylon. Cut off any raised rim of nylon with a knife.

### 7.3 What does not change

- **Seam entry area: 13.77 cm2.** The columns end at r 55.4, 0.47 inside the seam entry at every height (the stub's
  cone now starts below the seam lip's underside).
- Nothing but smooth black nylon shows in the exhaust seam: four plain round columns with a fine V line at the joint
  (the two 0.3 chamfers hide a step of up to 0.3 mm), and three black plugs on the plunger bosses.
- **In the fan chamber** the stubs' inner side comes to r 46.5: 6.5 mm from the wheel's tip (r 40). The three plunger
  bosses stand 2.8 high plus the plug's head 0.6, their inner side at r 44.4: 4.4 mm from the tip. Section 14, R2.
- **Key access:** a 2.5 mm hex key straight up into each pocket, with the upper lid off and upside down.

## 8. Manufacture

### 8.1 Hub M-H01 at JLCCNC (one part, as before)

| Set-up | What is cut | New in r4 revision B |
|---|---|---|
| 1. Lathe from below | Sleeve, thread, relief groove, underside cone to the edge r 54.0, spring groove, well bore | Nothing new (revision A's lip is gone) |
| 2. Lathe from above | Hub top z 3.70 carried out flat to r 51.6; a ring wall r 51.6 to 58.5 up to z 8.30; **the relief under the lug ring: the outside turned down to dia 108.0 between the flange and z 5.30, with R1.0 at the top corner**; the edge chamfer 0.8 x 45; **the register on the well rim: dia 72.50 0 / -0.05 from z 3.70 down to z 0.9** | The relief is the hub's only cut that a mill cannot reach: an outside groove 4.5 wide. The register is a plain outside diameter |
| 3. Mill from above | Annulus windows as r3, **with the six ribs' tops at z 0.9**. **Between the blocks:** ring wall, lug ring and tongue plane are milled away down to the relieved flange top of 2.1, with a dia 6 ball-nose (R3.0 at the blocks' feet). Block flanks, lug corners R1.0, ramps (flat faces at 9.4 degrees), three detent flanks, edge radii | The flange top between the blocks is a milled surface |
| 4. Mill from below | Twelve notches (as r3) | Nothing |

- **Cutters:** dia 6 end mill and dia 6 ball-nose for the blocks; dia 3 for the windows (as r3); a dia 1 to 2 ball-nose
  for the detent flanks. No T-slot or keyseat cutter.
- **Stock:** bar dia 120 x 17.
- **Fall-back if turning the relief is refused:** the lugs overhang the flange's edge (r 54.0), so their undersides
  can be milled from below in set-up 4 with a dia 6 end mill with R1.0 corners. The shape does not change.

**Drawing notes for M-H01 (new or changed):**
1. "Three blocks at 90, 205, 330 degrees; post and lug 22 degrees wide at 90, 16 degrees at 205 and 330. Flanks radial."
2. "Lug underside 1.60 plus or minus 0.05 above the hub top face. Lug thickness 3.00 plus or minus 0.05. Both faces Ra 1.6."
3. "The relief under the three lugs is turned (dia 108.0), R1.0 at the lug root."
4. "Ball track on each tongue, r 46.3 to 48.9, with its ramp: Ra 0.8, no steps. Detent flank 15 degrees plus or minus 1, see detail."
5. "Well rim register dia 72.50 0 / -0.05, concentric with the thread within 0.05, Ra 1.6. Do not thin the rim below 0.75."
6. "Black anodise Type II 8 to 15 micrometres, NO bead blasting" (as r3). "Dimensions apply after anodising."
7. "Flange top between the blocks: milled, cusp height 0.02 or less, Ra 1.6. R3.0 at the blocks' feet."

### 8.2 Lower drum M-FW01 and drum top M-T01 at JLC3DP (MJF PA12)

| Point | Value |
|---|---|
| Thinnest new wall | 1.2 (round the plunger thread); 1.2 (stub wall round the pocket); stop block 7.9; foot and shelf 3.0; thick wall 2.5; ring beam 3.4 x 1.5; deck pad 2.1 |
| Clearances | Printed against machined 0.5 to 0.8 radial, 0.4 axial; the fit table of section 2.5 |
| Trapped powder | None. Claws and openings are open pockets. Plunger holes are through holes. Column holes are open from the joint face |
| Seat faces | Three foot tops in one plane, flat within 0.1 each |
| Insert holes | Dia 4.0 x 5.0 as printed (R13); do not drill. Try one insert in the test block first |
| Plunger holes | Dia 3.5 as printed. Try a plunger in the test block first. If it will not start, open the hole's mouth with the tip of a knife |
| Pocket floor to joint face | 2.70 +0 / -0.2 (keeps the RTV layer at 0.4 to 0.6) |
| Drum top | Columns are plain cylinders dia 8.4; an engraved triangle 3 mm on its top face (section 11, `index_mark`) |

**Notes for the order sheets:** M-FW01: "three foot top faces are functional: no support marks, no filler"; "holes dia
3.5 and dia 5.3 and pockets dia 7.0 must be free of powder". M-T01: "four holes dia 4.0 x 5.0 from the column ends: free
of powder".

### 8.3 Other made parts

- **M-F02 pilot sleeve** (JLCCNC, turned 6061-T6, black anodise Type II, no bead blasting): section 2.3. One lathe
  set-up from each end and three milled flats. Drawing notes: "bore dia 72.60 +0.05 / 0, Ra 1.6, dimensions after
  anodising"; "skirt wall 0.70: do not clamp on it". Order 2 (one spare).
- **M-S01 column sleeve, flanged** (JLCCNC, turned SUS304, no finish): barrel dia 5.00 0 / -0.05, flange dia 6.6 plus or
  minus 0.1 x 0.60 plus or minus 0.03, bore 3.2, overall **3.70 plus or minus 0.03**, ends square, deburred. Six ordered, four used.
- **M-F04 plug** (JLC3DP MJF PA12 black): pin dia 3.5 x 1.0, head dia 5.2 x 0.6. Order 6.
- **M-X08 test block** (JLC3DP MJF PA12, about 1 USD, est.): 20 x 15 x 10 mm with two holes dia 4.0 x 5.0 (M3 insert),
  one dia 3.3 x 4.7 (the head's M2 insert) and one through hole dia 3.5 (plunger). The founder practises on it first.
- **Hub spanner M-X06a** (laser-cut 304, 2.0; changed by the joint's model engineer, brief 10.32 item 7): its notches must
  clear the wider tongues. Stepped notches: from 11 degrees clockwise to 15 degrees counter-clockwise of each block's
  centre between r 44 and r 51.8; then 17 degrees wide (23 at the key) from r 51.8 to r 59.3. It bears on the posts'
  flanks over its full 2.0 mm and fits one way only. The plate lies on the relieved flange: check its seat on the model
  (review F13).

## 9. The check script

`joint/r4_joint_mock.py` (CadQuery 2.8; `python3 r4_joint_mock.py --pictures`; results in `joint/r4_joint_mock.out` and
`.json`). It imports the r3 modules and builds the r4 hub, lower drum, plungers and pilot sleeve from the parameter
block. Run for revision B on 30 November:

| Check | Result |
|---|---|
| Solids | r4 hub and r4 lower drum: valid, one solid each. Hub 36.3 g (r3 37.0 g), lower drum 31.9 g (r3 26.4 g) |
| Path: lowering at 30 degrees in 12 steps, then 30 to 0 degrees in 2 degree steps at the locked height and 0.4 lower (44 positions), drum against hub, glass and gasket G1 | Worst common volume **0.000 mm3** |
| Pilot sleeve against the hub: lowering, and turning at the locked height and 0.75 lower | Worst common volume **0.000 mm3** |
| Plunger bodies, free balls (true spheres) and bosses on the free turn, 30 to 16 degrees, drum 0.75 lower | Worst common volume 0.011 mm3 (limit 0.02): a free ball just touches the relieved hub top when the drum is more than 0.72 low |
| Plunger bodies from 14 degrees to locked, at the locked height | Worst common volume 0.000 mm3; least distance to the tongue when locked **0.0875 mm** (the down stop) |
| Free balls to the hub on the free turn, drum at the locked height; plunger bodies the same | 0.69 mm; 0.95 mm |
| Ball as a true sphere at its rest place on the detent flank | Pushed in **0.590 mm** on the solid (formula 0.591); 0.713 on the track |
| Pilot sleeve to the hub, locked: least distance | **0.050 mm** (the radial fit, nominal) |
| Control: locked drum lifted 1.0 | 190 mm3 of overlap: the feet hold |
| Control: locked drum turned 2 degrees further | 67 mm3: the stop blocks hold |
| Control: locked drum pushed down 0.6 | 11 mm3: the ring beam lands on the lug tops at 0.4 |
| Keying: all 360 drum angles, drum down | Could stand at 0 to 32, 125 to 149, 248 to 267 degrees. Reachable by lowering: **28 to 32 only** |
| Keying: each block alone against the ring of shelves, feet, stop blocks and rails | **Key block: 28 to 32 only.** Block 205: 28 to 32, 140 to 150, 263 to 267. Block 330: 28 to 32, 153 to 157, 265 to 275 |
| Clearances of the fit table | Lug top to ring beam 0.40; lug end to thick wall 0.50; foot end to post 0.60; boss to post 0.80; boss face to track 0.80; hub to glass 1.39 (no slit) |
| Flow: `checks.flow_areas()` and the section scan | Section 5 |

**What the mock-up does not hold:** the blend radii of the blocks (R3.0, R1.0, R1.5), the 0.3 chamfers, the catches and
the flats of the sleeve, the plugs. They take material off or sit where nothing moves. The model engineer builds them;
checks J3 and J26 cover them. The balls and the detent are true solids now (review F6: revision A's script made half
spheres, so its hub had no pockets).

**Why no wrong position can be locked.** A lug can get above a foot only through an opening; rails, shelves and stop
blocks close every other way. The key block passes only its own opening.

## 10. Parts: new, changed, deleted

| Part | Number | What |
|---|---|---|
| **New** | **M-F04** | Plunger-hole plug, MJF PA12 black (3 per lid; order 6) |
| **New** | **M-X08** | Test block for inserts and plunger thread, MJF PA12 (1) |
| **New, bought** | **BP-72** | Ball-nose spring plunger M4, McMaster-Carr 85015A46, 3 per lid (UNCONFIRMED data) |
| **New, bought** | **BP-70** | Brass heat-set insert M3, McMaster-Carr 94459A130: 4 per lid in the drum columns (the same number wherever it is used) |
| New, bought | black silicone sheet 1.6 mm | For gasket G1 (a piece 120 x 120 mm is enough; 60 Shore A, 200 C). One purchase line (brief 10.32 item 4). Product UNCONFIRMED |
| Changed | M-H01 | Hub: three blocks (tongue, post, lug, ramp, detent flank), relieved top between them, chamfered edge, register on the well rim, lower ribs; the three thin lugs gone |
| Changed | M-FW01 | Lower drum: three claws, ring beam with rails, three plunger bosses with pads and through holes, rigid catches, column stubs with pockets; hooks, seat ribs and snap hooks gone |
| Changed | M-T01 | Drum top: four plain round columns with insert holes; engraved triangle; head blocks and nut slots gone. Neck foot R3.5, relief from r 33, **skin 1.8 thick from r 28 to r 36** (brief 10.28 item 5, 10.32 item 3; the 0.3 is checked against the fan wheel's back plate) |
| Changed | **M-F02** | Inlet sleeve becomes the **pilot sleeve: turned aluminium**, longer, with pilot bore, rim and flats |
| Changed | M-S01 | Column sleeve: flanged, 3.70 long (was plain, 9.0) |
| Changed | BP-16 | Column screws: 4 x M3 x 8 socket head 18-8, McMaster-Carr 91292A112 (was M3 x 12 button head) |
| Changed | G1 | Hub gasket: black sheet, outer r 53.7 (lid definition's part) |
| Changed | M-X06a | Hub spanner: stepped notches (section 8.3) |
| **Deleted** | M-F03 | Slip ring of revision A (never modelled) |
| **Deleted** | BP-42 | Fresh-air seal sponge ring |
| **Deleted** | BP-18 | Four M3 hex nuts in the column heads |
| Deleted features | - | Hub: three lugs 1.2 thick. Drum: three hooks, teeth, detent bumps, seat ribs, snap hooks. Drum top: four nut slots |

Count for the drum and the joint: r3 had 4 screws, 4 nuts, 4 sleeves, 1 sponge ring (13 pieces). r4 has 4 screws, 4
inserts, 4 sleeves, 3 plungers, 3 plugs (18 pieces). The plungers are the springs and stops that brief 10.17 and 10.28
ask for; the plugs hide them.

**Cost against revision A (est., one lid):** pilot sleeve in turned aluminium about +12 to 20 USD; slip rings and sponge
-3 USD; hub slightly less metal to remove. Against r3: about +30 to 45 USD in all (hub from dia 120 bar with milled
blocks, plungers, sleeve).

## 11. Parameter block for `params.py`

The block is the file `joint/r4_joint_params.py` (python dict `R4`, every value with its reason). It goes into
`proto/cad/p1/params_r4_joint.py` as `R4 = dict(...)`. Its table `R3_CHANGED` lists the r3 keys that change. Exact copy:

```python
R4 = dict(
    rev="B",
    # ---------------------------------------------------------------- hub M-H01 (machined 6061-T6, black anodise Type II)
    lug_angles=(90.0, 205.0, 330.0),   # kept from r3 (brief 10.8): three blocks, spans 115 / 125 / 120 deg
    lug_w_deg=(22.0, 16.0, 16.0),      # post and lug widths: the block at 90 deg is the KEY, 22 deg wide; the other two 16 deg
    lug_r=(54.0, 58.5),                # the lug: it overhangs the post's face (r 54.0) by 4.5; a turned relief under it. OD dia 117.0 0 / -0.1
    lug_z=(5.3, 8.3),                  # lug 3.00 +-0.05 thick; underside z 5.3 = the hard seat of the drum's feet (1.60 +-0.05 above the hub top)
    lug_root_R=1.0,                    # fillet under the lug at r 54.0 [brief 10.17: >= 1.0]
    lug_edge_chamfer=0.6,              # 0.6 x 45 deg on the lug's lower outer edge (clears the foot's R1 root)
    lug_top_R=1.5,                     # radius on the lug's outer upper edge (rev A: 0.6 chamfer) [hands 4]
    lug_corner_R=1.0,                  # radius in plan on the lug's two outer upright corners [hands 4]; stop face left 3.5 x 3.0
    block_foot_R=3.0,                  # radius where every flank of a block (post and tongue) meets the flange top: left by the dia 6 ball-nose [hands 4]
    stem_r=(51.6, 54.0),               # the post under the lug: from the flange top up to z 8.3, 2.4 radial; its outer face is FLUSH with the base ring's face
    hub_flat_r=44.2,                   # the hub top plane z 3.70 ends here between the blocks (r3: 47.0)
    flange_relief=((44.2, 3.70), (44.9, 3.00), (51.0, 1.23), (54.0, 0.27)),   # flange top between the blocks (milled); r3: (47.0, 3.70), (51.0, 1.23), (54.0, 0.27)
    tongue_r=(44.2, 51.6),             # at each block the hub top plane z 3.70 is carried out to the post: ball track and down-stop land
    tongue_deg=(-10.0, 14.0),          # tongue from 10 deg clockwise of the block's centre (11 at the key block) to 14 deg counter-clockwise
    track_r=47.6,                      # radius of the plunger's axis (rev A: 48.3) [physics 3]
    ramp_deg=(3.0, 14.0),              # ramp on the tongue's counter-clockwise side: z 3.70 at +3 deg, falling to ramp_low_z at +14 deg (the tongue's edge)
    ramp_low_z=2.20,                   # 1.50 below the track: slope 9.4 deg at r 47.6; radially level; across the whole tongue r 44.2 to 51.6
    detent=dict(flank_deg=15.0, flank_len=1.5, rest=0.62, back_deg=45.0, r=(46.6, 48.6)),
    #   straight flank falling 15 deg in the locking direction (clockwise), 1.5 long (0.39 deep), then a 45 deg back face; the ball's
    #   centre rests 0.62 past the flank's top edge when the stop block meets the lug (window 0.17 to 1.08)
    base_ring=dict(r=54.0, chamfer=0.8, face_z=(-0.93, -0.274)),   # flange edge as r3 at r 54.0 with a 0.8 x 45 deg chamfer; NO lip, NO slit (rev A: ring to r 55.9 with a lip)
    g1=dict(r=(50.0, 53.7), t=1.6, colour="black"),   # gasket G1: cut from BLACK silicone sheet, its edge 0.3 inside the ring's face (lid definition's part)
    rim_reg=dict(d=72.50, tol="0 / -0.05", z=(0.9, 3.70), chamfer=0.4),   # well rim: outside turned to dia 72.50 (r 36.25, wall 0.80) = the pilot's register
    rib_top_z=0.9,                     # the six ribs r 36.6 to 42 end at z 0.9 (r3: 3.2): room for the pilot skirt
    # ---------------------------------------------------------------- lower drum M-FW01 (MJF PA12)
    beam=((56.6, 60.0), 8.7),          # ring beam under the deck, all round: r, underside z (0.4 over the lug tops: landing face while turning)
    beam_chamfer=0.5,                  # 45 deg on the beam's lower inner edge
    wall_r=59.0,                       # skirt inner face in the three travel zones, z 5.3 to 8.7 (wall 2.5 thick; 0.5 from the lug ends)
    wall_lead=1.0,                     # 45 deg lead-in at the thick wall's lower edge: (60.0, 4.3) to (59.0, 5.3)
    foot_r=(54.6, 60.0),               # foot: inward ledge tied into the skirt wall; inner end 0.6 from the post. Only under the locked lug
    foot_margin=1.0,                   # the foot starts this many degrees before the locked lug's clockwise flank
    shelf_r=56.6,                      # lead shelf between the opening and the foot: same z as the foot, but only from this radius to the wall
    foot_z=(2.3, 5.3),                 # 3.0 thick; underside at the top of the skirt's inner chamfer: the inlet section passes under it
    open_slack=2.0,                    # an opening is the lug's width + 2 x this (deg): 20 deg for the 16 deg lugs, 26 deg for the key lug
    # per lug of half width h (deg), from the block's centre, drum locked: opening -30-h-2 .. -30+h+2; lead shelf -30+h+2 .. -h-1;
    # foot -h-1 .. +h (stop face); stop block +h .. +h+8 (from the foot's top level up); closed arc (rail) from the block's end to the next opening
    foot_chamfer=0.6,                  # 0.6 x 45 deg on the foot's inner top edge (clears the lug's R1 root)
    foot_lead=(0.8, 8.0),              # lead-in on the shelf's top at its leading end: 0.8 down over 8 deg
    foot_root_R=1.0,                   # fillet where the foot's top meets the thick wall [brief 10.17]
    web_w_deg=8.0,                     # stop block: from the foot's top level (z 5.3) up into the deck, 8 deg = 7.9 mm thick at r 56.5; nothing below z 5.3
    web_root_R=1.0,                    # R1.0 where the stop block meets the thick wall and the ring beam, and at the shelf's root [review F16.2]
    rail_z=5.7,                        # in the three closed arcs the ring beam hangs down to this z: a lug cannot enter there
    turn=30.0,                         # degrees, clockwise seen from above to lock [brief 10.8, 10.17]
    boss=(47.6, 6.4, 4.50, 14.3),      # plunger boss: axis radius, diameter (1.2 of nylon outside the thread), lower face z (0.80 over the track), top z
    boss_hole=(3.5, "through"),        # THROUGH hole dia 3.5 as printed: the M4 plunger cuts its own thread; driven and set from above
    boss_chamfer=0.3,                  # 0.3 x 45 deg on the boss's lower edge and on the column pocket mouths [hands 9]
    pad=(11.0, 9.4),                   # deck doubled round each boss: pad dia 11 about the plunger's axis, underside z 9.4 (deck 2.1 thick there) [physics 2]
    catches=dict(angles=(60.0, 180.0, 300.0), catch_r=38.3, leg_r=(39.3, 40.4), z=(7.85, 8.45), w=4.0),   # three RIGID catches for the pilot sleeve's flange (r3: snap hooks)
    # ---------------------------------------------------------------- bought: ball-nose spring plunger BP-72 (3 per lid)
    plunger=dict(bp="BP-72", pn="85015A46", thread="M4 x 0.7", length=9.0, ball_d=2.5, travel=0.8, f_ext=4.0, f_comp=10.2,
                 note="McMaster-Carr, 18-8 stainless, slotted. Ball, travel, forces and the slot's end are READ FROM A SEARCH SNIPPET: UNCONFIRMED"),
    stop_play=0.0875,                  # the plunger body's end stands this far over the track when locked: one eighth of a turn of M4 x 0.7 back from touching
    plug=dict(pn="M-F04", pin=(3.5, 1.0), head=(5.2, 0.6)),   # printed black plug in the top of each plunger hole (hides the plunger's end from the exhaust seam)
    # ---------------------------------------------------------------- pilot sleeve M-F02 (turned 6061, black anodise): centres the drum, seals the fresh air
    pilot=dict(flange_r=(35.8, 39.1), flange_z=(8.5, 9.5), rim=((38.7, 39.1), 10.1), tube_r=(35.8, 37.0), foot_z=1.9,
               bore_d=72.60, bore_tol="+0.05 / 0", bore_z=(1.9, 4.6), bore_chamfer=0.5, top_step=(36.6, 9.0),
               flats_r=38.0, flats_at=(0.0, 120.0, 240.0)),
    #   radial clearance on the hub's register 0.05 to 0.10; skirt wall 0.70; three flats pass the catches, then the sleeve is turned 60 deg
    # ---------------------------------------------------------------- drum columns (4, at r 51.2, angles kept)
    col=dict(r=51.2, angles=(40.0, 125.0, 225.0, 310.0), split_z=17.0, split_chamfer=0.3,
             insert=dict(bp="BP-70", pn="94459A130", thread="M3 x 0.5", length=4.3, od=4.7, hole_d=4.0, hole_depth=5.0,
                         note="McMaster-Carr brass heat-set insert, straight. OD 4.7 is an estimate; hole 4.0 from a reseller: UNCONFIRMED (R13)"),
             head_d=8.4,                 # drum top: one plain round column dia 8.4 from the skin down to z 17.0 (no head block, no slot)
             sleeve=dict(d=5.0, bore=3.2, flange_d=6.6, flange_t=0.6, length=3.70),   # M-S01 r4: flanged, SUS304, length +-0.03
             pocket=(7.0, 14.3),         # lower drum: pocket for head and flange from the deck underside: diameter, floor z (floor to joint face 2.70 +0 / -0.2)
             hole_d=5.3,                 # lower drum: hole for the sleeve's barrel above the pocket
             stub_d=(9.4, 13.4, 8.4, 15.1),   # lower drum stub: dia 9.4 up to z 13.4, cone to dia 8.4 at z 15.1, dia 8.4 to z 17.0 [physics 8]
             screw=dict(bp="BP-16", pn="91292A112", size="M3 x 8", head=(5.5, 3.0), key=2.5,
                        note="McMaster-Carr 18-8 stainless socket head cap screw [brief 10.28 item 4]")),
    # ---------------------------------------------------------------- for the drum top M-T01 (owned by the head / drum-top engineer)
    index_mark=dict(angle=60.0, size=3.0, r=57.0),   # engraved triangle on the drum top's face: over the wide key block at the entry position [hands 6]
    neck_foot=dict(relief_from_r=33.0, foot_R=3.5, skin_t=1.8, skin_r=(28.0, 36.0)),  # brief 10.28 item 5 and 10.32 item 3: skin 1.8 thick from r 28 to r 36
    test_block=dict(pn="M-X08", size=(20.0, 15.0, 10.0), holes=((4.0, 5.0), (4.0, 5.0), (3.3, 4.7), (3.5, "through"))),   # practice piece [hands 11]
)

# r3 keys of params.P that r4 changes or deletes (for the model engineer's OVERRIDE / SUPERSEDED tables)
R3_CHANGED = dict(
    lug_r="(47.5, 55.5) -> R4['lug_r'] (54.0, 58.5), on a post and tongue",
    lug_z="(3.0, 4.2) -> R4['lug_z'] (5.3, 8.3)",
    lug_w_deg="20.0 -> (22.0, 16.0, 16.0): the block at 90 deg is the key",
    hub_flange_top="((54.0, 0.27), (51.0, 1.23), (47.0, 3.7)) -> R4['flange_relief'] between the blocks; tongues at the blocks",
    hub_flange_r="54.0 kept (rev A's 55.9 ring with lip is withdrawn)",
    hub_rim_t="1.2 -> the flange edge with a 0.8 x 45 deg chamfer (R4['base_ring'])",
    hub_rib="top z 3.2 -> R4['rib_top_z'] 0.9",
    well_r="(35.45, 36.6): outside turned to r 36.25 from z 0.9 to 3.70 (R4['rim_reg'])",
    hooks="deleted (feet, stop blocks, ring beam instead)",
    seat_ribs="deleted",
    drum_press="0.5 -> not used (no pressing down to turn)",
    seal_r="deleted: no sponge ring (BP-42 deleted), no slip ring",
    sleeve_flange="((35.8, 38.5), (8.5, 9.5)) -> R4['pilot'] flange r 35.8 to 39.1 with a rim",
    sleeve_tube="((35.8, 37.0), (5.9, 8.5)) -> tube to z 1.9 with the pilot bore (R4['pilot']); the part is turned aluminium",
    up14_snap="snap hooks -> R4['catches'] (rigid)",
    cols="head block and nut slot deleted; sleeve 5 x 9 -> flanged 5 x 3.70; screw M3 x 12 button -> M3 x 8 socket head 91292A112; nut -> insert",
    spanner="notches: 26 deg wide from r 44 to 51.8 (from 11 deg clockwise to 15 deg counter-clockwise of each block's centre), "
            "then 17 deg (23 at the key) from r 51.8 to 59.3; opening dia 96 kept [review F13]",
    g1="colour: black sheet; outer r 54.0 -> 53.7",
)
```

## 12. Checks the model must pass

| # | What is measured | Limit |
|---|---|---|
| J1 | Every exported STEP of M-H01, M-FW01, M-T01, M-S01, M-F02, M-F04 re-imported: solids | Valid, one solid each |
| J2 | Lug thickness; lug underside above the hub top; foot and shelf thickness; post thickness; thick wall; stop block at r 56.5 | 3.00; 1.60; 3.00; 2.4; 2.5; 7.9 |
| J3 | Root radius under each lug, at each foot's root, at each stop block's roots; blocks' feet; lug corners; lug top edge | 1.0 or more; R3.0; R1.0; R1.5 |
| J4 | Seat band: overlap of foot top and lug underside, radial; area per lug | 2.7 or more; 40 mm2 or more |
| J5 | Sweep: drum (with pilot sleeve) lowered at 30 degrees, then 30 to 0 degrees in 2 degree steps, at the locked height and 0.4 lower, against hub, glass, G1, nut and cartridge | Common volume 0.02 mm3 or less at every step |
| J6 | Controls: locked drum lifted 1.0; turned 2 degrees further clockwise; pushed down 0.6 | Each must overlap (more than 0.02 mm3) |
| J7 | Keying: drum lowered straight down at every angle 0 to 359 | Free at 28 to 32 only |
| J8 | Keying: the key block alone against the ring of shelves, feet, stop blocks and rails, every angle | Passes at 28 to 32 only |
| J9 | Fit table: lug top to ring beam; lug end to thick wall; foot end to post; boss to post; boss face to track | 0.40; 0.50; 0.60; 0.80; 0.80 (each plus or minus 0.02 on the model) |
| J10 | Plunger body to the tongue, locked, least distance on the solids (true cylinder) | 0.0875 plus or minus 0.01 |
| J10b | Free balls (true spheres) to the hub from 30 to 16 degrees of turn: drum at the locked height; drum 0.4 lower | 0.65 or more; 0.25 or more |
| J10c | Plunger bodies and bosses to the hub from 30 to 16 degrees with the drum 0.75 lower | No overlap (0.02 mm3 or less) |
| J11 | Ball as a true sphere at its rest place on the detent flank: pushed in; rest place past the flank's top edge | 0.59 plus or minus 0.02; 0.62 plus or minus 0.02 |
| J12 | Lowest point of every drum feature inside r 60 other than the skirt; lowest point of the stop blocks and thick wall | z 2.30 or higher; z 4.3 or higher |
| J13 | Nothing of hub or drum at r over 54.0 and under z 2.3 except the skirt; G1 is black in the STEP and ends at r 53.7; pictures at 0, 20 and 45 degrees viewed with the STEP's colours | True; no pale line |
| J14 | Flange edge: no face of the hub nearer than 1.0 to the glass outside r 53.7 (no slit) | True |
| J15 | Named flow sections: shadow gap, under-skirt throat, under-deck r 42, annulus entry, hub annulus, seam entry | 19.51, 18.47, 17.15, 12.41, 12.89, 13.77, each -2 % at the most |
| J16 | Section scan of section 5.2 on the model's own solids: smallest net section between r 42 and r 61.5; the section at the claws by `claw_section()` | 17.15 or more (it is the r 42 section); 20.0 or more |
| J17 | Skirt inner corner (60.0, 2.3) to the nearest point of the hub | 6.3 or more |
| J18 | Pilot: radial clearance bore to register; bore length over the register; skirt end over the rib tops; shoulder over the rim; sleeve outside radius | 0.05 nominal; 1.8; 1.0; 0.9; 37.0 or less |
| J18b | Pilot sleeve: the three flats pass the catches; turned 60 degrees it overlaps them; rim bore to the land | Free; 0.8 of overlap; 0.10 |
| J19 | Column: sleeve overall against nylon under it plus flange (3.70 against 2.70 + 0.60) | Sleeve longer by 0.40 plus or minus 0.02 |
| J20 | Column: screw tip against the insert's end; against the hole's end | Level with it or beyond; 0.5 or more short |
| J21 | Column: head under flush in its pocket; key path dia 2.5 straight from below | 0.1; clear |
| J22 | Columns' outer reach against the seam entry r 55.87, at every height from z 13.4 to 17 | 0.4 or more inside |
| J23 | Column stubs and plunger bosses with plugs to the wheel's tip, radial; wheel sweep | 6.5 and 4.4 expected; clear |
| J24 | Hub spanner M-X06a on the r4 hub: lies flat; bears on the posts; turned 3 degrees it overlaps; fits one way only | True; 2.0 of flank; more than 0; true |
| J25 | Height | Head top unchanged: 127.6 mm nominal. This definition changes nothing above z 17 but the columns' shape, the triangle and the skin (1.8 mm from r 28 to r 36, thickened downward: clearance to the fan wheel's back plate stated) |
| J26 | Tangent view of one block of the lower lid's STEP with all radii, rendered and viewed (lead's note A5) | The block reads as part of the base ring |
| J27 | Picture into the exhaust seam at 30 degrees and at 40 degrees | Four columns and three black plugs; no metal |
| J28 | The two `makeSphere` calls of the mock-up are not copied without angles (review F6); every ball in the model is a full sphere | True |

## 13. Assembly, setting, the cook's steps, care, service

### 13.1 Changed assembly steps (upper lid, arch 6.4)

| Step | r4 revision B |
|---|---|
| Before anything | **Practise on the test block M-X08:** two inserts with the iron, one plunger into the dia 3.5 hole with the screwdriver. The plunger must turn in firmly without the slot tearing. Look at the plunger: **which end has the slot?** |
| D1 (changed) | Guard and its silicone ring as before. **Pilot sleeve M-F02:** put a thin bead of RTV108 round the drum's land. Hold the sleeve with its three flats at the three catches, push it up against the land, turn it 60 degrees. Wipe off what is squeezed out. Leave it overnight. **No sponge, no cutting, no measuring** |
| D4a (new) | **Inserts into the drum top.** Drum top upside down. Push an insert into each of the four column holes with the iron until it stands about 0.3 mm proud. At once press the hub spanner's flat plate on it until the plate sits on the column's face. Let it cool for a minute. Trim any raised nylon with a knife. A screw must turn in by hand. A crooked insert: heat it, thread a screw in, pull it out hot, let it cool, set it again |
| D4b (new) | **Plungers into the lower drum.** Slot at the back end (the usual kind): screw each plunger in **from above**, ball first, until the ball end is about level with the boss's lower face. Slot at the ball end: screw it in from below, back end first, to the same place. Turn steadily; if it stalls, back out a turn, then go on |
| D4c (new) | **Set the three down stops:** section 13.2. Then push the three plugs M-F04 into the bosses' tops |
| D5 (changed) | Put the lower drum onto the drum top (upside down). Into each of the four pockets: a pea of RTV108 on the pocket floor, then the flanged sleeve (**flange towards you**), then the screw. Tighten with the 2.5 mm key held by its short end between thumb and one finger, until it stops. **Check: lay the ruler across each pocket: it must not touch the screw's head.** (A sleeve put in the wrong way round leaves the head 2.6 mm proud.) Clean the pockets with a cotton bud. Leave it for 24 hours before the lid is lifted by its head |
| D6 (changed) | **Fit the upper lid to the lower lid** as the cook does (13.3). Then the checks of 13.4 |
| Lower lid | G1 is cut from the **black** sheet, 0.3 mm smaller in radius than the flange (cut round the template, then trim a knife's width). The hub spanner fits one way only |

### 13.2 Setting the down stops (once, at assembly; a flat screwdriver, no gauge)

Do this with the **lower drum alone** (pilot sleeve in, plungers in), on the finished lower lid.

1. Put the lower drum on the hub and turn it clockwise to the stop.
2. Hold the drum's edge above one plunger. Press that edge down and let go, a few times. You feel and hear a small knock.
3. Turn that plunger **in** (clockwise seen from above) a quarter turn. Try the knock again. Go on, a quarter turn at a
   time, until the knock is gone. The plunger then turns hard all at once: its body is on the hub. **Stop. Do not force it.**
4. Turn it **back one eighth of a turn**: the slot moves through half a right angle, from 12 o'clock to half past ten.
5. Do the same at the other two plungers.
6. Twist the drum off and on three times. Each time: free turn, rising resistance, clack, firm stop. Press each edge: no knock.
7. Draw a line with a marker across each plunger's end and its boss. A line that has moved shows a plunger that has turned.
8. Push the three plugs in.

If the plunger's slot is at the ball end, the same is done from below in steps: twist the drum off, a quarter turn on
each plunger, twist on, feel. At the end, one eighth back. It takes about ten fittings.

**How the setting is kept.** The thread that the plunger cut in the nylon grips it all along its 8 mm, like the nylon
ring of a lock nut. Nothing turns the plunger in use: the ball rolls and slides on its tip. The marker line shows it.

### 13.3 The cook's steps

**To fit the upper lid**
1. Hold it by the head. Find the small triangle on the drum's top edge. Hold it over the wide block of the lower lid.
2. Set it down. It drops in. (Without looking: set it down anywhere and turn clockwise until it drops level.)
3. Turn clockwise, about three finger widths at the drum's edge, until it clacks and stops.

**To take it off**
1. Lift the lid off the pan. Let it cool for 10 to 15 minutes, or hold the rim with a dry cloth.
2. Hold the rim or the basket with one hand. Turn the head anti-clockwise until it runs free.
3. Lift it off.

### 13.4 Checks at the first fitting and after the first two cooks (no measuring tool)

1. The drum drops in at one place only. Try it at other places: it must stay high.
2. It turns to a clack and a stop. LOCK faces the cook.
3. Locked, press down on the drum's edge all round, and push the head sideways: no knock, no shift that can be seen.
4. Lift the whole lid by the head, tip it, shake it lightly: nothing moves.
5. Twist it off and on five times. If the twist is too stiff to do with one dry hand: a drop of the PTFE grease on each
   of the three lug undersides.
6. Look through the inlet gap at eye level, all round: an even black base, nothing pale.
7. Smoke check for a leak at the inlet sleeve in the first run (as arch 6.5).
8. **After the first two cooks, and then twice a year: step 3 again.** A knock means the nylon has settled (section
   3.4). Then: four column screws out, lower drum off (the wheel stays on the motor), plug out, the plunger one
   sixteenth of a turn in, try on the hub as in 13.2, plug in, fresh RTV under the four sleeve flanges, screws in.

### 13.5 Care

- **Lower lid:** wash by hand as before. The three blocks are plain aluminium shapes with open corners; a brush reaches
  under the lugs and into the ramps. There is no slit. Wipe the step round the black gasket with the cloth.
- **Upper lid: wipe only. Never in water, never under the tap:** the fan, the boards and the plungers are in it. The
  claws are open pockets: turned upside down, they drain. Wipe the pilot sleeve's bore and the pockets round the
  screw heads with a cloth or a cotton bud.
- A drop of the food-grade PTFE grease on the three lug undersides once in a while keeps the twist light.

## 14. Risks, and what is UNCONFIRMED

| # | Risk or open fact | What it could do | What to do |
|---|---|---|---|
| U1 | **Plunger 85015A46: force, ball size and travel are read from a search snippet** (R13 reads "9 lbf = 40 N compressed"; this file reads the same row as 0.8 mm stand-out, dia 2.5 ball, 0.9 lbf first touch, 2.3 lbf pushed flush) | With 40 N plungers the twist would be over 3 N m | **Open mcmaster.com/85015A46 before ordering.** The part must have: M4 x 0.7, 9 to 10 long, ball 2.4 to 2.6, travel 0.7 to 1.0, 3 to 5 N first touch, 9 to 12 N flush, stainless. Other values: tell the lead; change the dict `plunger` and re-run `r4_joint_calc.py` |
| U2 | Which end of the plunger has the slot | None for the design: the hole is a through hole. It decides how 13.2 is done | Read it on the page; look at the part |
| U3 | The plunger cuts its own thread in a printed dia 3.5 hole | Too tight: the slot tears. Too loose: the setting moves | Test block first. Too tight: open the hole with a 3.6 drill by hand. Too loose: order the drum with dia 3.4 holes |
| U4 | Insert 94459A130: hole 4.0 from a reseller, OD 4.7 an estimate, pull-out 200 N hot an estimate (R13) | Hole too tight or too loose | Read the hole size from McMaster's drawing; test block first |
| U5 | Friction values are estimates | Twist dry and hot 1.07 N m, perhaps more | First-fit check 5; the PTFE grease |
| U6 | The spring's scatter (taken as plus or minus 20 %) | Twist 0.71 to 1.08 dry at 20 C; tilt threshold 10 to 16 N | The same |
| U7 | JLCCNC and the two fit diameters (72.50 0 / -0.05 and 72.60 +0.05 / 0), the 0.80 rim and the 0.70 skirt | A looser fit: more sideways play. A refusal of the thin walls | Ask in the quote. Fall-back: register dia 72.30 (rim 0.70, skirt 0.80) |
| U8 | **Black silicone sheet 1.6 mm for G1 (ruled in brief 10.32 item 4): no product confirmed yet** | With the semi-clear sheet a pale band 1.4 mm tall shows in the gap | Purchase list. It lies on top of the glass, outside the dome, away from food: any black silicone sheet, 60 Shore A, rated 200 C. Until it is found, G1 can be cut from the semi-clear sheet for fit checks only |
| U9 | The RTV108 bed of the pilot sleeve: stiffness about 2,000 N/mm (est.) | A soft bed adds sideways play | First-fit check 3. The rim round the land limits it to 0.10 mm even with no RTV |
| U10 | Creep of the nylon above the feet and under the pads (creep modulus 120 MPa, est.) | The down stop opens from 0.09 to about 0.23 mm over a long hot life | Check 13.4 step 8 |
| U11 | Whether the clack is heard | A quiet stop | Listen on the first hub. A deeper flank needs only a new hub program |
| R1 | The balls mark the anodised tongues; the plunger bodies may mark them | Bright lines on faces seen with the upper lid off | Accepted; stated in 4.3 |
| R2 | Stubs dia 9.4 and three bosses with plugs near the wheel's tip (6.5 and 4.4 mm; r3: 7.0) | A tone from the fan | Listen at the first run |
| R3 | The pilot fit closes if the hub is 60 K warmer than the sleeve | A cool upper lid will not go onto a very hot lower lid for some seconds | It frees itself as the thin skirt warms. Cook's page: "if it does not drop in, wait a moment" |
| R4 | JLCCNC refuses the turned relief under the lugs | Hub cannot be made as drawn | Fall-back in 8.1 |
| R5 | Aluminium on aluminium at the pilot, both anodised | Wear marks on the register over the years | Light load (under 15 N); a trace of the PTFE grease |
| R6 | Hub and blocks reach 100 C or more after cooking | Hot aluminium where the drum was | The cook's page says wait or use a cloth |
| R7 | The drum-top skin at the neck's foot (M-T01): 9.6 MPa under 50 N on the head's top with the 1.8 mm skin (est.; limit 12). A knock on a shelf can be 60 to 175 N (hands review) | A crack at the neck's foot after a hard knock | Skin 1.8 as ruled. A knock test belongs in the verification |
| R8 | RTV108 needs 24 hours | Play if rushed | Guide steps D1 and D5 |
| R9 | While the drum is lowered, the sleeve's mouth (r 36.3) passes the cartridge's chimney top (r 35.25) before the lugs centre the drum (1.5 mm of play at that height) | The sleeve can touch the chimney's top edge on one side. Aluminium on the cap: a mark, no damage | The sleeve's mouth has a 0.5 chamfer. The lid definition is asked for a 1.0 x 30 degree lead-in on the chimney's top outer edge |

## 15. For the lead

The points of `R4_joint_closing.md` section 4 are ruled in brief 10.32: revision B is the design to model; the pilot's
fit stays 0.05 to 0.10; the drum top's skin is 1.8 mm from r 28 to r 36; G1 is black; the pilot sleeve is confirmed; the
founder opens the plunger's page before paying; the other packages' work is named.

**One figure of 10.32 item 1 needs a correction, and it comes from this closing's own wording.** The closing note
proposed "0.10 mm or less up to 20 N". That is true up to 13 N. Between 13 and 20 N, in a direction that tilts the drum,
the 0.06 mm of the down stop's play adds to the pilot's 0.05 to 0.10: **0.11 to 0.17 mm at 20 N** (section 4.4).
At 50 N the 0.20 holds (0.14 to 0.19).

| Choice | Result | Cost |
|---|---|---|
| (a) Write the rule as "0.10 mm or less up to 13 N, 0.17 mm or less at 20 N, 0.20 mm or less at 50 N" (**recommended**) | Revision B as it is | None |
| (b) Set the down stop one sixteenth of a turn back instead of one eighth (0.044 mm) | 0.08 to 0.14 mm at 20 N | A setting twice as fine by hand; creep opens it the same |
| (c) Pilot fit 0.03 to 0.07 as well | 0.06 to 0.11 mm at 20 N with (b) | Plus or minus 0.02 on two diameters at JLCCNC (UNCONFIRMED); the fit closes if the hub is 36 K warmer |
