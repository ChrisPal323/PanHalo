# R4 joint: the twist-lock between the upper and the lower lid, the fresh-air inlet, the drum's screw columns

Round r4, brief 10.17 and 10.18 item 3. Design definition for the model engineer. Written 30 November 2026.

**Status: complete as a definition; not yet reviewed, not yet modelled.** The model modules (`proto/cad/p1/*.py`) are not
changed by this file. A reviewer checks it first, the lead rules on section 15, then the model engineer follows it.

- **Frame:** the lid frame of `params.py`. r from the lid's axis, z up, mm. z = 0 is the glass's outer surface at r 46.0.
  Angles in degrees, counter-clockwise from +x seen from above; +y is the back (USB-C), -y faces the cook.
- **Where the numbers come from:** every dimension is in `joint/r4_joint_params.py` (the proposed parameter block).
  `joint/r4_joint_mock.py` builds solids from it and checks them (section 9). `joint/r4_joint_calc.py` computes preload,
  torque and strength (sections 3 and 4). `joint/r4_joint_figs.py` draws the two sketches. Outputs: `joint/*.out`, `*.json`, `*.png`.
- **Words:** "(est.)" = an estimate. "UNCONFIRMED" = nobody has checked it. "Locked" = drum turned home on the hub.
- **What could not be checked from here:** McMaster-Carr's pages cannot be opened from this machine, and the web search
  budget of this session was used up before this job could search. The ball plunger's data and the insert's hole size come
  from `research/R13_fasteners_inserts.md`, which read them from search snippets. They are UNCONFIRMED (section 14).

## 0. In plain words

- **The thin tabs are gone.** The hub's three 1.2 mm aluminium tabs and the drum's three 1.0 mm nylon hook feet are deleted.
- **The hub gets three solid blocks.** Each block is one piece with the hub. It has a flat tongue (the hub's top face carried
  outward), a short post, and on top a **lug 3.0 mm thick** that reaches outward to r 58.5, behind the drum's skirt.
- **The drum gets three closed claws inside its skirt.** A claw is: a **foot 3.0 mm thick** under the lug, a **stop
  block** 7.9 mm thick at its end, the skirt wall made **2.5 mm thick** behind the lug, and a **ring beam** under the
  deck above it. Nothing is a thin beam. The feet sit 2.0 mm above the skirt's edge, so nothing of the joint can be seen
  through the inlet gap, and the fresh air passes under them.
- **The drum is pushed up against the lugs** by three small stainless ball spring plungers (about 18 N together) and by the
  fresh-air seal's sponge (about 5 N). The feet's top faces on the lugs' undersides are the hard seat: three places on a
  circle of r 56.5. When you lift the lid by its head, the load goes straight through these faces. There is no play to take up.
- **Detent and stop.** Each plunger's ball runs up a short ramp on the hub's tongue and drops into a shallow pocket with a
  click, just as the stop block meets the lug. That is the end of the 30 degree turn.
- **One way only.** The block at the back (90 degrees) is wider than the other two (22 against 16 degrees). Rails inside the skirt close every gap
  except three openings. The drum can only come down in the one right position.
- **The inlet looks like a base.** The hub's flange edge becomes a continuous bevelled ring whose lip hangs down to 0.6 mm
  above the glass and hides the gasket's edge completely. Seen through the gap: one even black ring all the way round.
- **The drum's four screw columns** get brass heat-set inserts in closed, plain round columns. Nothing shows in the exhaust
  seam. The screws clamp steel on brass. The lower drum hangs on a flange of each steel sleeve.
- **Two numbers of the brief cannot both be met in every state** (section 4.4): 25 N of preload and 0.8 N m of twist
  torque when the faces are dry and at 100 C. The design gives about 23 N and 0.36 to 0.74 N m at room temperature, and
  up to about 0.9 N m (est.) dry at 100 C. The lead must rule (section 15, question 1).

## 1. The concept

### 1.1 Why this arrangement

| Question | Decision | Reason |
|---|---|---|
| Where is the joint? | In the ring r 54 to 60 between the glass and the deck, behind the skirt | The only place with room: 12 to 14 mm of height. At r 42 to 47 the under-deck channel is the fresh-air path's narrow place (17.15 cm2) and must stay free |
| Which part carries which feature? | Hub: lugs pointing outward. Drum: feet pointing inward from the skirt wall | The hub stays one turned and milled part. The drum's feet are tied into the skirt wall (2.5 thick there) and through it into the ring beam and the deck |
| How high? | Foot z 2.3 to 5.3, lug z 5.3 to 8.3, ring beam from z 8.7 | A first layout had the feet at z 0.5 to 3.5. The check script showed that feet there close a quarter of the section between the skirt and the hub's rim: 13.9 cm2 net. With the feet from z 2.3 (the top of the skirt's inner chamfer) the section from the skirt's corner to the hub passes under them (section 5.2) |
| How wide? | Lugs 16 degrees (15.8 mm), the key lug 22 degrees. A full-depth foot only under the locked lug; before it a narrow lead shelf; the stop is a block at lug level with nothing under it | A locked claw closes its arc from the hub to the skirt: the air must pass beside it. With 20 degree lugs, 28 degree feet and full-height stop webs the section at the claws was 16.4 cm2 (est.); now 18.2 cm2 (est.; r3 19.3; section 5.2) |
| Which way is the drum seated? | **Up**, against the lugs' undersides | Lifting by the head then needs no preload at all: the load path is already closed. Pressing down on the head is taken by a spring and, after 0.4 mm, by a hard stop |
| What is the spring? | Three bought ball-nose spring plungers (metal spring, steel ball on anodised aluminium) plus the seal's silicone sponge on a slip ring | Brief 10.17 item 2: no nylon spring. A ball slides with little friction and gives a detent that can be felt and heard. The r3 sponge rubbing on the hub is replaced by a nylon slip ring |
| Lead's starting idea | **Confirmed with three changes:** (1) the lugs stand on posts and reach out over a turned relief, not on the flange's rim itself; (2) the "raised bead" became a bevelled ring that does not stand higher than the r3 rim, because a raised ring cut the section between skirt and rim by 21 %; (3) the hard seat and the detent are separate: seat at the lugs (r 56.5), ball track on the hub's top plane (r 48.3), because a 9 mm plunger does not fit above a lug |

### 1.2 Section sketch

![section through a lug block](joint/fig_section.png)

`joint/fig_section.png`: section through the middle of a block, drum locked. The plunger sits in the same plane as the lug's
centre. The fresh air passes beside the blocks: their lugs take 54 of 360 degrees.

### 1.3 The bayonet path, unrolled

![developed view](joint/fig_developed.png)

`joint/fig_developed.png`. Upper picture, at r 58: the drum's claw seen from the axis. Lower picture, at r 48.3: the ball.

| Stage | Turn left to go | What happens | What stops a mistake |
|---|---|---|---|
| Put on | any | The drum rests on the three lug tops with its rails (2.6 mm high) or with shelves and feet (6.0 mm high). Turn it clockwise | The skirt's inner chamfer centres it on the lugs (1.5 mm of lead) |
| Entry | 30 to 28 | The three lugs meet the three openings together. The drum drops about 3 mm and comes to rest on the seal's sponge, 0.4 to 0.5 mm above its locked height (pressed down, on the ring beam: 0.4 below it) | Rails close every other arc. The 22 degree key lug enters only its own 26 degree opening |
| Free turn | 28 to 10 | The shelves' lead-ins (0.8 mm over 8 degrees) slip under the lugs and draw the drum down onto its height against the sponge (3 N). Then shelves and feet slide under the lugs. Torque 0.04 to 0.13 N m | Running clearance 0.4 mm if the drum is pressed down |
| Ramp | 10 to 3 | The three balls meet the tongues' ramps (0.80 rise over 5.9 mm) and are pushed in 0.35 mm. The drum is now held up against the lugs with about 20 N. Torque rises to its peak | - |
| Track | 3 to 0.5 | Balls on the flat track | - |
| Pocket and stop | 0 | Balls drop 0.10 mm into the pockets: click. The stop blocks meet the lugs' flanks 0.10 mm before the balls reach the pocket centres, so the balls keep pressing the drum against the stop | Hard stop: a nylon block 7.9 mm thick on aluminium |
| Unlock | - | Turn anti-clockwise. The balls climb 0.10 mm out of the pockets (the detent), then run down the ramps, which help | - |

## 2. Dimensions, tolerances, fits

### 2.1 Hub M-H01 (6061-T6, black anodise Type II 8 to 15 micrometres, NO bead blasting)

**Kept exactly as r3:** sleeve, thread M87.6 x 1.5, relief groove, spring groove, underside cone, well, six ribs, annulus
windows, twelve notches, hub top z 3.70 flat, the R3 step, and the flange top line from (r 47.0, z 3.70) through
(51.0, 1.23) to (54.0, 0.27).

**Deleted:** the three lugs z 3.0 to 4.2, r 47.5 to 55.5; the 1.2 thick rim with its upright face at r 54.0.

| Feature | Dimension | Tolerance, reason |
|---|---|---|
| Base ring, bevel | From (54.0, 0.27) straight down to (**55.9, -2.17**): a cone face all round | ±0.1. It stays 5.98 from the skirt's inner corner (60.0, 2.3); the r3 rim was 6.33 away (section 5.2) |
| Base ring, outer face | r **55.9**, from z -2.17 down to z **-2.47** | Dia 111.8 ±0.1 |
| Lip underside | Parallel to the glass, **0.60** above it: (55.9, -2.47) to (54.3, -1.93) | Cone, form within 0.1. Its edge is 0.04 lower than the gasket's foot (z -2.43 at r 54.0). It never touches the glass: 0.25 at the least (section 2.5) |
| Lip inner face | r 54.3, from z -1.93 up to the gasket cone at z -1.02 | Dia 108.6 +0.2 / 0: the gasket G1 (r 50 to 54) fits inside with 0.3 |
| Blocks | Three, centred at **90, 205 and 330 degrees**. Post and lug **22 degrees wide at 90 (the key)**, **16 degrees** at 205 and 330 (r3: all 20) | Flanks radial, ±0.1 mm. Angles ±0.1 degree |
| Tongue | The hub top plane z 3.70 carried out to r 51.6; 20 degrees wide on every block (wider than the 16 degree posts) | z 3.70 ±0.05 to the lug's underside. Ra 0.8 on the ball track r 47.3 to 49.3 |
| Post | r 51.6 to 54.0, from the flange top up to z 8.30, as wide as its block | Outer face dia 108.0 ±0.1 (turned). Thickness 2.4; it stands only 1.6 free between the tongue (z 3.7) and the lug (z 5.3) |
| Lug | r 54.0 to **58.5**, z **5.30 to 8.30** (3.00 thick), as wide as its block | Thickness 3.00 ±0.05. Underside: see the note below. Outer face dia 117.0 0 / -0.1 |
| Lug root | **R1.0** where the underside meets the post's face (r 54.0) | Brief 10.17: 1.0 or more |
| Lug edges | 0.6 x 45 degrees on the outer lower and outer upper edge; all other edges R0.3 | The lower chamfer clears the foot's R1.0 root |
| Ramp | On each tongue's counter-clockwise side: a flat face from the block's centre +3 degrees (z 3.70) falling to z **2.90** at +10 degrees (the tongue's edge); across the tongue from r 46.3 to 51.5 | Slope 7.8 degrees ±1 at r 48.3. Ra 0.8, cusps 0.02 or less |
| Detent pocket | One per tongue: a sphere of **R3.0** (dia 6 ball-nose cutter) sunk **0.10** below the track, centre at r **48.3**, **0.12 degree clockwise** of the block's centre (at 89.88, 204.88, 329.88) | Depth 0.10 ±0.03. Position ±0.05 |

Note on the lug's height: the lug underside is dimensioned from the hub top plane: **1.60 ±0.05 above it** (5.30 - 3.70).
That one dimension sets the ball's compression (section 4.1).

Mass 43.0 g (mock-up; r3 37.0 g). Largest diameter 117.0 (r3 111.0): bar stock dia 120.

### 2.2 Lower drum M-FW01 (MJF PA12, black)

**Kept exactly as r3:** outside dia 123, skirt edge z 0.30 with its 0.5 land and R0.25, inner chamfer (60.0, 2.3) to
(61.0, 0.3), skirt inner face r 60.0, deck underside z 10.2, land, recess, bellmouth, seam floor and lip, guard pips,
sleeve snap hooks.

**Deleted:** the three hooks with their teeth and detent bumps; the three seat ribs at r 42.5 to 46.5.

All angles below are for the locked drum. For a block centred at angle a with half width h (11 degrees for the key block
at 90, 8 degrees for the other two):

| Feature | Dimension | Tolerance, reason |
|---|---|---|
| Ring beam | All round: r **56.6** to the skirt, z **8.70** to the deck (10.2); 0.5 x 45 degrees on its lower inner edge | Its underside is the landing face and the down stop: 0.40 over the lug tops, on a band 1.3 wide |
| Opening | From a - 30 - h - 2 to a - 30 + h + 2 degrees. Nothing below z 8.7 inside r 59.0 | 20 degrees wide for a 16 degree lug, 26 for the key lug |
| Lead shelf | From a - 30 + h + 2 to a - h - 1 degrees (11 degrees long; 5 at the key); r **56.6** to the skirt wall; z 2.30 to 5.30. Lead-in at its leading (clockwise) end: the top falls 0.8 over the first 8 degrees (on the key claw the lead-in runs on into the foot) | It stops a lug from rising between the opening and the foot (1.3 under the lug top's flat) and leads the lug onto the foot. Narrow, so that air passes inside it |
| Foot | From a - h - 1 to a + h degrees: only under the locked lug (17 degrees long; 23 at the key); r **54.6** to the skirt wall; z **2.30 to 5.30** | Top face z 5.30: flat within 0.1 over the seat band r 55.2 to 57.9 |
| Foot edges | Inner top edge 0.6 x 45 degrees. **R1.0** where the top meets the thick wall. Lower edges R0.5 | The chamfer clears the lug's R1.0 root. The shelf's lead-in takes the drum from where the sponge holds it (0.4 to 0.6 high) under the lug |
| Stop block | From a + h to a + h + 8 degrees; r 54.6 to the skirt wall; **z 5.30 up into the deck. Nothing below z 5.30** | Its clockwise face is the hard stop. 7.9 mm thick at r 56.5. Air passes under it |
| Thick wall | From the opening's start to the stop block's end: skirt inner face at r **59.0** (wall 2.5) from z 5.30 to the ring beam; 45 degree lead-in below it from (60.0, 4.3) to (59.0, 5.3) | 0.50 from the lug's end. It guides and centres |
| Rail | In each closed arc (from a stop block's end to the next opening's start): the ring beam hangs down to z **5.70**, r 56.6 to the skirt | A lug cannot rise there |
| Plunger boss | Three: dia 5.6 about (r 48.3, angle a). Lower face z **4.15**; through the deck to z 14.3 (2.8 above the deck top). Hole dia **3.4** from the lower face to z 13.75; vent dia 2.0 through the top | The M4 plunger cuts its own thread in the hole. The blind end is 9.6 deep: it is the stop when the plunger is driven home, but the plunger is set flush, 0.6 short of it |

The three claws, in numbers (degrees, locked drum):

| Block | Opening | Lead shelf | Foot | Stop block | Closed arc with rail |
|---|---|---|---|---|---|
| 90 (key, 22 wide) | 47 to 73 | 73 to 78 | 78 to 101 | 101 to 109 | 109 to 165 |
| 205 (16 wide) | 165 to 185 | 185 to 196 | 196 to 213 | 213 to 221 | 221 to 290 |
| 330 (16 wide) | 290 to 310 | 310 to 321 | 321 to 338 | 338 to 346 | 346 to 47 |

Mass 31.7 g (mock-up, with the new column stubs; r3 26.4 g).

### 2.3 Other parts of the joint

| Part | Dimension |
|---|---|
| Ball plunger (3, bought) | McMaster-Carr **85015A46** (UNCONFIRMED data): thread M4 x 0.7, 9 mm long, 18-8 stainless, slotted, ball dia 2.5 standing 0.8 proud, 4.0 N at the first touch, 10.2 N pushed flush. Screwed into the boss from below until its body end is **flush with the boss face** |
| Inlet sleeve M-F02 (changed) | Tube r 35.8 to 37.0 now ends at z **7.25** (r3: 5.9). Flange, snap fit and guard seat unchanged |
| Seal sponge ring (cut by the founder) | Closed-cell silicone sponge 3.2 mm, ring r **35.9 to 37.0**, bonded under the sleeve's foot with RTV108. Squeezed to 2.55 (20 %) |
| Slip ring **M-F03** (new, MJF PA12 black) | Ring r 35.9 to 37.0, 1.0 thick, flat, lower inner edge R0.3. Bonded under the sponge with RTV108. Its lower face rides on the hub's well rim at z 3.70 |

### 2.4 Tolerances by process

| Process | What is assumed | Source |
|---|---|---|
| JLCCNC turning and milling | ±0.05 on the dimensions the drawing states; ISO 2768-m elsewhere | R1 6.3, R9 |
| JLC3DP MJF PA12 | ±0.3 mm guaranteed up to 100 mm, ±0.3 % above. "Likely" in this file = ±0.15 on a dimension under 20 mm inside one part (est.) | R1 6.1 |
| Printed against machined, moving | 0.5 clearance or more per side | R1 6.1 gives 0.6 for printed against printed |
| Heat-set insert set with a flat block | Flush within 0.05 (est.) | Section 7 |

### 2.5 Fit table

"Worst" = every tolerance at its limit (straight sum). "Likely" = root sum of squares with the likely print tolerance.
Hot: nylon grows more than aluminium. At 100 C the radial clearances grow by about 0.35 mm; heights change by less
than 0.03 mm. A cold drum on a hot hub loses 0.11 mm of radial clearance. Nothing binds.

| Fit | Nominal | Likely | Worst | State |
|---|---|---|---|---|
| Foot top to lug underside | 0 (contact) | - | - | Locked: the seat |
| The same, drum pressed down while turning | 0.40 | 0.20 to 0.60 | 0.05 to 0.75 | Turning |
| Lug top to ring beam (down stop) | 0.40 | 0.20 to 0.60 | 0.05 to 0.75 | Locked. One printed gap of 3.40 against a machined 3.00 |
| Lug end r 58.5 to thick wall r 59.0 | 0.50 | 0.3 to 0.7 | 0.12 to 0.88 | Turning and locked. Print: 0.3 % of dia 118 = ±0.18 on the radius, roundness 0.15 (est.) |
| Foot inner end r 54.6 to post r 54.0 | 0.60 | 0.4 to 0.8 | 0.22 to 0.98 | Turning and locked |
| Lug in its opening, each side | 2.0 degrees = 2.0 mm | 1.7 to 2.3 | 1.5 to 2.5 | Entry |
| Lug top's flat under a shelf, rail or the ring beam: overlap | 1.3 | 1.1 | 0.8 | Any place but an opening, drum 0.5 off centre: a lug cannot slip past |
| Lug to the skirt's inner face r 60.0 while it comes down | 1.5 | - | 1.1 | Entry: the inner chamfer leads it in |
| Boss dia 5.6 to the post's inner face r 51.6 | 0.50 | 0.3 to 0.7 | 0.15 to 0.85 | Turning |
| Boss face to track | 0.45 | 0.30 to 0.60 | 0.10 to 0.80 | Locked |
| Ball pushed in, in the pocket | 0.25 | 0.05 to 0.45 | -0.28 to 0.78 | Locked. Below 0 the ball does not touch; over 0.80 it is solid: both cured by the trim of section 4.1 |
| Ball position at the stop, before the pocket centre | 0.10 | -0.10 to 0.30 | -0.25 to 0.45 | Locked. The ball is in the pocket while its centre is within 0.45 of the pocket's centre. Past the centre (minus) it rests at the centre and the web has that much play |
| Stop block to lug flank | 0 (contact) | - | - | Locked: the three flanks also centre the drum (section 5.3) |
| Lip of the base ring to the glass, square to it | 0.56 | 0.4 to 0.7 | 0.25 to 0.95 | Always. The 1.6 mm gasket sheet varies by ±0.28 (R9). First-fit check: a sheet of paper slides under the lip all round |
| Slip ring's inner edge to the chimney r 35.25 | 0.65 | 0.4 | 0.30 | Locked, drum 0.35 off centre |
| Slip ring on the well rim, width of contact | 0.70 | 0.45 | 0.35 | Locked, drum 0.35 off centre |
| Seal sponge squeeze | 0.65 (20 %) | 0.43 to 0.87 | -0.05 to 1.35 | Locked. Two prints and the hub in the chain |

The script measured the nominal values on the solids (section 9). Its 44-position sweep found no overlap.

## 3. Strength

Script `joint/r4_joint_calc.py`, part D; full table in `joint/r4_joint_calc.out`.

**Loads.** Lifting: 45 N on the three feet and 49.4 N above them (lower lid 1.40 kg, shock factor 3, as arch 3.7).
Sideways: 50 N on the head at mid height (z 46), no shock factor. Abuse: 5 N m at the hard stop (brief 10.19 item 1).
**Limits (brief 10.15):** nylon 12 MPa in a shock, 3 MPa for long. Nylon's yield at 130 C is taken as 10 MPa (est.,
arch 3.7). Aluminium 6061-T6: 215 MPa at 130 C (est.). "Factor" = limit / stress.

### 3.1 Lifting by the head, from the fingers down

| # | Section | Stress (MPa) | Limit | Factor |
|---|---|---|---|---|
| 1 | Head cap and its closure under the fingers | see `R4_head.md` | | |
| 2 | Collar: four M3 inserts hold the head's floor (owned by `R4_head.md`): pull-out 12.4 N each | 12.4 N | 200 N hot (est., R13) | 16 |
| 3 | Neck wall dia 56 / 52 in tension | 0.15 | 12 | 82 |
| 4 | Neck wall, lid carried on edge (49 N x 90 mm) | 1.01 | 12 | 12 |
| 5 | **Drum-top skin as a ring plate at the neck's foot** (definition: R5 foot, 1.5 skin) | 6.4 | 12 | 1.9 |
| 5a | The same on the r3 model: foot radius cut to R2 (audit G-26) | 7.8 | 12 | 1.5 |
| 5b | The same on the r3 model with the 0.30 relief of REVIEW R-3 under the foot (skin 1.30 at r 30) | **10.4** | 12 | **1.2** |
| 6 | Cap band as a ring on four columns, longest span 100 degrees | 5.3 | 12 | 2.3 |
| 7 | Column: M3 insert in the drum top, pull-out 12.4 N | 12.4 N | 200 N hot (est.) | 16 |
| 8 | Column screw M3, class 12.9: tension added to its clamp load | 2.5 | 970 | 395 |
| 9 | Column: sleeve flange on the nylon pocket floor (12.2 mm2 each) | 1.02 | 12 | 12 |
| 10 | Column: 2.7 mm of nylon over the pocket, shear round dia 7.0 | 0.21 | 7 | 33 |
| 11 | Column stub wall dia 9.4 / 7.0 in tension | 0.40 | 12 | 30 |
| 12 | Skirt wall 2.5 above a foot (16 degrees of it): tension | 0.36 | 12 | 34 |
| 13 | Skirt wall 2.5 above a foot: bending by the foot's moment (15 N x 3.7 mm; shelf and ring beam not counted) | 3.2 | 12 | 3.8 |
| 14 | Foot at its root (3.0 x 17.5): bending, load 2.45 mm from the wall | 1.4 | 12 | 8.6 |
| 15 | The same with the R1.0 root, stress concentration 1.5 (est.) | 2.1 | 12 | 5.7 |
| 16 | Foot: shear | 0.43 | 7 | 16 |
| 17 | Seat face foot on lug (43 mm2 each): bearing | 0.35 | 12 | 34 |
| 18 | Hub lug at its root (3.0 x 15.1, aluminium): bending | 1.7 | 215 | 127 |
| 19 | Hub post (2.4 x 14.7, aluminium): tension and bending | 4.4 | 215 | 49 |
| 20 | Hub to nut: thread M87.6 x 1.5, 3.4 turns or more; nut lip on the glass through gasket G2 (53 cm2) | 0.01 | - | - |
| 21 | Glass hanging from hub and nut: plate bending (est.; rim 14 N at the edge, glass 16 N) | 4.9 | 40 (est.) | 8 |

**Long-term loads on the nylon** (limit 3 MPa): static weight on the seat faces 0.11 MPa; permanent preload: seat faces
0.16 MPa, foot root 0.64 MPa, skirt wall above the foot 1.45 MPa, the plunger's end on the boss 1.1 MPa at the most.

**Stiffness.** Under the full 15 N per foot at 130 C the foot's inner end drops 0.13 mm (est.; shelf and neighbouring
wall not counted). The r3 hook foot (1.0 x 22.6 on a 1.5 leg) was stressed 6.4 MPa in the same case; the r4 foot 1.4 MPa.

**Weak link, and it is not in the joint:** rows 5a and 5b. The drum-top skin at the neck's foot was thinned twice in r3
(the foot radius from R5 to R2 for finger room, and the 0.30 relief over the wheel). Section 15, question 6.

### 3.2 Sideways push of 50 N on the head

| Section | Value | Limit | Factor |
|---|---|---|---|
| Neck wall at its foot: bending, 50 N x 19 mm | 0.21 MPa | 12 | 56 |
| Drum-top skin at the neck's foot, plate with a stiff hub under a moment (est.): definition / r3 with R2 / r3 with the relief | 8.7 / 10.5 / **13.9** MPa | 12 | 1.4 / 1.1 / **0.9** |
| Columns at the joint plane z 17: pull on each of the two far columns | 9.6 N | 200 N | 21 |
| Column sleeve in its hole: bearing | 0.93 MPa | 12 | 13 |
| Joint: the drum tilts once the push passes **13.7 N** (section 4.5); at 50 N the down stop carries 18 N on 21 mm2 | 0.8 MPa | 12 | 14 |
| Joint: each of the two feet that stay seated, up to 20 N | 1.9 MPa (bending) | 12 | 6.4 |
| Joint: 50 N of shear on one lug's end against the thick wall | 2.1 MPa | 12 | 5.8 |
| Glass round the hole, 3.0 mm tempered: plate bending under 2.4 N m (est.; the dome is stiffer than a plate) | 4.7 MPa | 40 (est.) | 8.5 |
| Gasket G1 under the flange: pressure change at its edge | 0.07 MPa | clamp 0.14 (est.) | The gasket stays squeezed all round |

The joint does not open: the feet stay under the lugs whatever the push; the stop blocks and the balls hold the angle.
It is not damaged. Whether it "rocks" is section 4.5.

### 3.3 Too much torque at the stop (5 N m)

| Section | Stress (MPa) | Limit | Factor |
|---|---|---|---|
| One stop block alone on its lug flank (11.7 mm2): bearing | 7.6 | 12 | 1.6 |
| Three blocks sharing | 2.5 | 12 | 4.8 |
| One block alone as a rib from the wall (7.9 thick, 4.9 high; deck and ring beam not counted): bending | 4.3 | 12 | 2.8 |
| At the largest working torque, 0.8 N m, one block: bending | 0.7 | 12 | 18 |

### 3.4 Creep of the nylon under the preload

Each foot carries 6.9 N for as long as the drum is locked. With a creep modulus of 120 MPa (1,000 hours at 100 to 130 C,
est.) the wall above the foot turns 0.033 rad and the seat band sinks **0.09 mm** (the shelf and the neighbouring wall
are not counted, so the true figure is smaller). The plungers follow: they lose 2.0 N of 17.8 N (11 %). The seal's sponge follows too (its squeeze goes
from 0.65 to 0.58). Nothing rattles. Silicone sponge takes a set of 10 to 25 % of its squeeze (est.): 0.1 to 0.15 mm, 1 N.
If the drum ever feels loose after many hours, each plunger gets a quarter turn in (section 4.1).

## 4. Preload, torque, detent, feel

Script `joint/r4_joint_calc.py`, parts A to C.

### 4.1 Preload and its range

- Three plungers. Ball pushed in **0.35 mm on the track, 0.25 mm in the pocket**. Force each: 4.0 N + 7.75 N/mm x 0.25 =
  5.9 N. Three: **17.8 N**.
- Seal sponge: 252 mm2, squeezed 20 %: **4.9 N** with soft sponge (24 kPa at 25 %, est.), 9.8 N with medium (48 kPa).
  The firmness of the sponge on the purchase list (line 13) is UNCONFIRMED.
- The upper lid weighs 2.1 N.

| Case | Ball pushed in (mm) | Three plungers (N) | Seal, soft sponge (N) | Total push up (N) | The same with medium sponge (N) |
|---|---|---|---|---|---|
| Nominal | 0.25 | 17.8 | 4.9 | **22.7** | 27.6 |
| Likely low | 0.05 | 13.3 | 3.2 | 16.5 | 19.7 |
| Likely high | 0.45 | 22.4 | 6.6 | 29.0 | 35.6 |
| Worst low | none | 0 | 0 | 0 | 0 |
| Worst high | 0.78 | 30.1 | 10.2 | 40.3 | 50.5 |

- **The tolerance chain of the ball:** printed step from the foot's top to the boss face (1.15 mm): ±0.15 likely, ±0.30
  worst; hub, lug underside to track: ±0.05; setting the plunger flush: ±0.10; pocket depth ±0.03; ball's stand-out ±0.05
  (est.). Likely ±0.20, worst ±0.53. The plunger's travel is 0.8 mm, so the worst stack does not fit inside it.
- **So there is one trim, and it needs no tool but a flat screwdriver:** if the locked drum can be rattled by hand, give
  each plunger a quarter turn in (0.175 mm, 1.4 N each, 4.1 N together). If the twist is too stiff, a quarter turn out.
  Brief 10.17 item 2 asks that ±0.35 mm be taken up by the spring: the likely ±0.20 is; the worst ±0.53 needs the trim.
- **The "rigid" setting, for the lead to choose:** every plunger half a turn in from flush. The steel bodies then stand
  0.10 mm over the track and become the down stop. Three plungers 25.9 N, total 30.8 N. Torque: section 4.2.

### 4.2 Twist torque

T lock = N seat x mu seat x r seat + F plungers x r track x tan(ramp + ball's friction angle) + F seal x mu x r rim.
T unlock = the same with the pocket's steepest slope (14.8 degrees at its mouth) in place of the ramp (7.8 degrees).
Radii: seat 56.55 mm, ball track 48.3 mm, slip ring on the rim 36.25 mm. N seat = plungers + seal - the upper lid's weight.

**Friction values used (est.):**

| State | Nylon on anodised aluminium (seat) | Steel ball on anodised aluminium | Slip ring on the rim |
|---|---|---|---|
| Greasy (cooking oil film) | 0.12 | 0.05 | 0.12 |
| Dry, 20 C | 0.30 | 0.12 | 0.30 |
| Dry, 100 C | 0.40 | 0.15 | 0.40 |

**Torque in N m:**

| Case | State | Free turn | Lock (ramp top) | On the track | Unlock (out of the pocket) | Of which the detent |
|---|---|---|---|---|---|---|
| **Nominal, soft sponge** | greasy | 0.04 | **0.36** | 0.23 | **0.44** | 0.27 |
| | dry, 20 C | 0.10 | **0.70** | 0.56 | **0.74** | 0.34 |
| | dry, 100 C | 0.13 | **0.87** | 0.74 | **0.91** | 0.37 |
| Nominal, medium sponge | greasy | 0.09 | 0.41 | 0.28 | 0.49 | 0.27 |
| | dry, 20 C | 0.24 | 0.83 | 0.70 | 0.88 | 0.34 |
| | dry, 100 C | 0.32 | 1.06 | 0.92 | 1.09 | 0.37 |
| Likely low | greasy / dry 20 C / dry 100 C | 0.02 to 0.08 | 0.27 / 0.52 / 0.65 | | 0.32 / 0.54 / 0.65 | 0.20 to 0.27 |
| Likely high, medium sponge | greasy / dry 20 C / dry 100 C | 0.13 to 0.43 | 0.52 / 1.05 / 1.34 | | 0.63 / 1.13 / 1.40 | 0.35 to 0.47 |
| Trimmed a quarter turn out, soft sponge | greasy / dry 20 C / dry 100 C | | 0.30 / 0.58 / 0.72 | | 0.35 / 0.60 / 0.73 | 0.21 to 0.29 |
| "Rigid" setting, soft sponge | greasy / dry 20 C / dry 100 C | | 0.49 / 0.94 / 1.17 | | 0.62 / 1.04 / 1.26 | 0.40 to 0.54 |

Read it like this:
- **At room temperature, nominal, soft sponge: 0.36 to 0.74 N m. Inside the brief's 0.3 to 0.8.**
- **Dry at 100 C: 0.87 to 0.91 N m (est.), 0.1 over.** A quarter turn out on the plungers brings every state to 0.30 to
  0.73 N m, with 18.6 N of push instead of 22.7 N.
- A firmer sponge adds about 0.15 N m when dry. The trim covers it. A sponge check is in section 13.
- The lid on a pan holds about 1.1 N m before it turns on the rim (13.9 N x 0.6 x 0.13 m), and the hub in the glass about
  1 N m greasy (brief 10.8). So 0.9 N m still works on the pan; 1.3 N m (the "rigid" setting, dry and hot) would not.

### 4.3 The detent

- Three balls, 5.9 N each, in pockets whose slope is 14.8 degrees at the mouth.
- Force to push the drum out of the detent, at r 48.3: **5.7 N greasy, 7.1 N dry at 20 C, 7.7 N dry at 100 C** (0.27 to
  0.37 N m). This part of the torque hardly depends on grease. The rest is friction under the preload.
- The balls drop 0.10 mm in the last 0.4 mm of travel: a click of steel on aluminium that is felt and heard.
- Because the stop comes 0.10 mm before the pocket centre, the balls keep pushing the drum against the stop with up to
  2 to 3.8 N. There is no play in angle (likely case; 0.25 mm at the worst print).
- Hertz pressure of the ball: about 1,400 MPa on the flat track, 940 MPa in the pocket (est.). Aluminium yields under a
  ball at about 380 MPa, so the balls will polish three bright lines 0.1 mm wide through the anodising on the tongues.
  They are hidden, do no harm, and make the track smoother. Stated so that nobody is surprised.

### 4.4 Why 25 N and 0.8 N m do not meet when dry and hot

Friction alone, under 25 N on the seat at r 56.5: 0.17 N m greasy, 0.42 N m dry, **0.57 N m dry at 100 C**. A detent
that can be felt needs 0.25 N m or more on top. So 25 N gives 0.8 N m or more when dry and hot, whatever the detent
looks like, as long as nylon slides on aluminium under the preload. The brief's two numbers are both met greasy and dry
at room temperature (0.36 to 0.74 N m at 22.7 N). Choices for the lead: section 15, question 1.

Why less than 25 N is enough here: the drum is seated **upward**. Lifting the lid adds to the seat force; it cannot
open the seat. The preload only has to hold the upper lid (2.1 N) up against a finger on the button (3 N), a shake of
3 g (6.4 N) and a sideways push. 16.5 N (likely low) does that with a factor of 2.

### 4.5 Does it rock? The sideways push

- The push that starts to tilt the drum: the holding moment is (plungers at r 48.3 + seal - weight) about the line
  through two feet. Smallest: **0.56 N m = 13.7 N at the head** (z 46), with the nominal preload.
- A lid that only sits on a pan cannot pass on more than that: the whole lid (13.9 N) slides at 8 to 14 N or tips about
  the pan's rim at about 15 N. **On a pan, the lid moves on the pan before the joint tilts.**
- With the rim held and 50 N on the head, the drum tilts until the ring beam meets a lug top: **0.40 mm of play** at
  r 57 (0.05 to 0.75 over the worst prints) = 0.27 degrees = **0.23 mm sideways at the head's top** (0.03 to 0.44). It
  comes back by itself. With the "rigid" setting: 0.10 mm of play, 0.07 mm at the head's top.
- So: no rocking and no rattle in use. A hard 50 N push with the rim held moves the head by 0.2 mm against a stop.
  Brief 10.17 item 1 says "must not rock": a three-point seat with a spring holds a moment of F x r / 2, so no rocking at
  all at 50 N would need 73 N of preload and 2 to 3 N m of twist. Section 15, question 2.

### 4.6 What the cook feels

| Step | Feel |
|---|---|
| Put the upper lid on, turn clockwise | It slides on three points, then **drops** about 3 mm: it has found its place |
| Go on turning | Free for 20 degrees (two finger widths at the head) |
| Last 10 degrees | Resistance grows smoothly: the balls go up the ramps |
| End | **Click**, and a firm stop |
| Lift the whole lid by its head | Solid. Nothing shifts |
| Press the button | Nothing moves (3 N against 20 N) |
| Lean on the head (over about 20 N) | The drum gives 0.4 mm on its springs and comes back |
| Take off: turn anti-clockwise | A short firm start (0.4 to 0.7 N m), then it runs free, helped by the ramps. Lift off |
| If it does not turn | "Hold the basket" (brief 10.8) |

## 5. The fresh-air path

### 5.1 The named sections

Computed by the model's own function `checks.flow_areas()` (run by the mock-up script; the parameters it uses do not
change in r4), and by the formula of `docs/P1_r2_checks.py` for the annulus entry.

| Section | r3 (cm2) | r4 (cm2) | Change | Why it does not change |
|---|---|---|---|---|
| Shadow gap at the drum foot | 19.51 | **19.51** | 0 % | Skirt edge z 0.30 and dia 123 untouched; the glass untouched |
| Under-skirt path | 17.90 (V4, with its 0.16 frit); 18.47 by the same formula on the P1 glass | **18.47** (17.91 with the frit) | 0 % | Its narrowest place is at the foot's inner edge (61.0, 0.3), 4.89 mm from the glass. No new feature comes near it: everything new is inside r 60 and above z 2.3 |
| Under-deck channel at r 42 | 17.15 | **17.15** | 0 % | Deck z 10.2 and hub top z 3.7 untouched. The three seat ribs just outside r 42 are gone (+0.28) |
| Entry to the annulus beside the sleeve | 12.41 | **12.41** | 0 % | Sleeve, sponge and slip ring all end at r 37.0 |
| Hub annulus | 12.89 (model), 13.01 (definition) | 12.89 | 0 % | Untouched |
| Seam entry | 13.77 | **13.77** | 0 % | Seam faces untouched (section 7) |

### 5.2 Every section between the drum and the hub, net of blocks, feet, shelves, rails and bosses

The V4 method (`passage_min`): from each point of the drum's wall to the nearest point of the glass or hub, revolved.
The script then takes out, at each radius of the section, the arc that lies inside a lug, foot, shelf, stop block, rail,
thick wall, post, tongue or boss (r3: hooks, lugs, seat ribs, screw heads). Checked on the solids at four sections (section 9).

| Station (point on the drum) | r3 gross | r3 net | r4 gross | r4 net | Change of net |
|---|---|---|---|---|---|
| Foot outer edge r 61.5 (by this method; the named 19.51 uses the full radius) | 19.27 | 19.27 | 19.27 | 19.27 | +0.0 % |
| Foot inner edge r 61.0: the under-skirt throat | 18.47 | 18.47 | 18.47 | 18.47 | +0.0 % |
| Skirt inner corner (60.0, 2.3) to the hub's rim | 22.68 | 22.68 | 21.66 | 21.66 | -4.5 % |
| Deck at r 54 | 29.84 | 28.80 | 30.03 | 27.84 | -3.3 % |
| Deck at r 51 | 23.50 | 23.03 | 23.62 | 22.60 | -1.9 % |
| Deck at r 49 | 20.51 | 20.31 | 20.56 | 19.53 | -3.8 % |
| Deck at r 47 | 19.20 | 19.20 | 19.20 | 18.31 | -4.6 % |
| Deck at r 45 | 18.38 | 18.11 | 18.39 | 18.39 | +1.6 % |
| Deck at r 42 (named) | 17.15 | 17.15 | 17.15 | 17.15 | +0.0 % |

- **No named section falls.** The smallest section of the whole stretch is still r 42 (17.15).
- Under the deck between r 47 and r 54 the sections fall by 2 to 5 %, because the blocks and the plunger bosses stand in
  the channel (at r 45 the section grows by 1.6 %: the seat ribs are gone). They stay above 17.15, the stretch's own smallest, and far above the branch's smallest (annulus
  entry 12.41, nozzle 9.13). Brief 10.15 allows this only with the lead's ruling: section 15, question 3.
- The skirt's inner corner now sees the base ring's bevel 5.98 mm away (r3: the rim 6.33 mm away): the section there is 21.66 cm2 against 22.68 in r3 (-4.5 %).

**The section at the claws (est.).** The table above takes out only what stands in each straight section. It misses
one thing: a locked claw (foot, lug, post) closes its whole arc from the hub to the skirt, so the air can cross the ring
r 54 to 60 only beside the claws. `claw_section()` in the script counts it that way: the cone from the skirt's inner
corner to the hub over the open arcs, the smaller section inside the lead shelves, nothing where a foot sits under a
lug, and the small side panels under the feet through which air leaves a closed arc sideways.

| | Arc (degrees) | Gap (mm) | Area (cm2) |
|---|---|---|---|
| r4: open arcs | 276 | 5.98 | 16.61 |
| r4: lead shelves (corner r 56.6) | 27 | 3.30 | 0.86 |
| r4: feet under the lugs (closed by lug and post) | 57 | - | 0.00 |
| r4: side panels under the feet, 9 | - | - | 0.74 |
| **r4, sum** | | | **18.21** |
| r3: open arcs | 288 | 6.33 | 18.15 |
| r3: hook arcs (air passes under the hook foot, corner r 52.0) | 72 | 1.04 | 0.68 |
| r3: side panels, 6 | - | - | 0.51 |
| **r3, sum** | | | **19.33** |

- This section is the reason for three choices: lugs 16 degrees wide instead of 20, a full-depth foot only under the
  locked lug with a narrow lead shelf before it, and a stop block at lug level with nothing under it. With 20 degree
  lugs, 28 degree feet and full-height stop webs the same count gave 16.4 cm2.
- Against r3 this section falls by about 6 %. It is about 1.4 % under the foot's throat (18.47) and 1.7 % over the named
  17.90. It is an estimate of a three-dimensional flow by areas; the air test of the first run is the real check.
- One change outside this definition would give it back with room to spare: gasket G1 cut to r 53.0 instead of 54.0.
  The base ring could then end at r 54.9 and the corner would see it 6.56 mm away: about 20 cm2 at the claws (est.).
  Section 15, question 3.
- An earlier layout (feet at z 0.5, a raised bead on the rim) gave 13.9 cm2 at the skirt's corner. Any later change near
  the skirt's corner or to the claws must re-run the script.

### 5.3 The fresh-air seal on the well rim

- **What it must do:** keep fresh air from short-cutting from the annulus straight into the fan's inlet. About 80 Pa
  stand across it (est.). A gap of 0.1 mm all round would leak about 0.17 l/s (est.), some 5 % of the fan's flow.
- **How it seals now:** the sleeve's foot (z 7.25), the sponge ring (3.2 squeezed to 2.55), and under it the slip ring
  M-F03, a flat nylon ring 1.0 thick that lies on the well rim (r 35.45 to 36.6) over a band 0.7 wide. The sponge presses
  the ring flat onto the machined rim with about 5 N; the thin ring follows the rim. Face on face: no gap to speak of.
- **Why the slip ring:** silicone sponge on anodised aluminium has a friction of about 1 (est.): 5 N would cost 0.18 N m
  of twist. Nylon on aluminium costs 0.02 to 0.07 N m.
- **Does the seal still work over the tolerances?** Squeeze 0.43 to 0.87 mm in the likely range: always in contact. At
  the worst print stack it can lose contact by 0.05 mm: the smoke check of the first run (arch 6.5) stays in the guide.
- **Centring.** When the cook turns the drum home, the three stop blocks meet three lug flanks 112 to 125 degrees apart.
  Three flank contacts fix the drum's place as well as its angle. Position errors: prints ±0.15 to 0.3, hub ±0.1: the
  drum sits within about **0.35 mm** of centre (est.). The slip ring then keeps 0.30 from the chimney and 0.35 on the rim.
- The seal's push (3 to 10 N) is part of the preload. It acts at the centre, so it helps against tilting in every direction.

## 6. How the inlet looks

Brief 10.17 item 4. Pictures from the mock-up solids (r4) and from the r3 parts for comparison, seen from the side at
300 degrees, the picture 68 mm wide: `joint/inlet_view_r4_00.png`, `_20.png`, `_45.png`, `inlet_view_r3_00.png`, `_20.png`, `_45.png`.

**r4, level with the gap (0 degrees):**

![r4, 0 degrees](joint/inlet_view_r4_00.png)

**r4, 20 degrees above level:**

![r4, 20 degrees](joint/inlet_view_r4_20.png)

**r4, 45 degrees above level:**

![r4, 45 degrees](joint/inlet_view_r4_45.png)

**For comparison, r3 as it is today, level with the gap:**

![r3, 0 degrees](joint/inlet_view_r3_00.png)

What the pictures show (each one was looked at):
- **r4, eye level:** under the skirt's edge one even dark band 2.7 mm tall, the base ring, then the glass. No pale line,
  no block, no foot, no post. The thin grey line under the band is the 0.6 mm slit; the picture has no shadows, in
  daylight the slit is dark.
- **r4, 20 and 45 degrees:** the skirt's edge over bare glass. Nothing of the joint.
- **r3, eye level:** a pale band 1.5 mm tall runs round under the drum: the gasket's edge under a thin rim. That and the
  hook legs behind it are what looked unfinished.
- The round posts at the bottom of the eye-level pictures belong to the clamp nut under the glass (lower lid, unchanged).
  They are seen through the glass and are not part of this definition.

The shapes behind the gap, drawn grey so that they can be seen (both parts are black): the hub on the glass
(`joint/hub_r4_from_above.png`) and the lower drum from below (`joint/drum_r4_from_below.png`).

![r4 hub](joint/hub_r4_from_above.png)

![r4 lower drum from below](joint/drum_r4_from_below.png)


### 6.1 What the eye meets, by geometry (figure in section 1.2)

| Eye height | Highest sight line under the skirt's edge | What is seen through the gap |
|---|---|---|
| 0 degrees (level with the gap) | Level at z 0.30 | The base ring all round, black: its bevel from z 0.27 down to z -2.17 and a 0.30 upright band below that. Under it a dark slit 0.6 tall, then the glass. Nothing else: the feet are 2.0 above the line, the lugs 5.0; the posts stand behind the bevel's top edge |
| 10 degrees | Meets the bevel at r 54.9, z -0.87 | The lower half of the bevel, the band, the slit, the glass |
| 20 degrees | Meets the bevel at r 55.6, z -1.84 | The bevel's lowest 0.3 mm, the band, the slit, the glass |
| 45 degrees | Meets the glass at r 57.5 | Glass only |
| 20 degrees from below (lid on a shelf above eye level) | Rises to z 2.3 at r 56.0 | The inner ends of the three feet's flat undersides just come into view: plain black nylon |

Sight lines computed along the section of figure 1.2 and cross-checked by a second small calculation.

- **The gasket's edge** (silicone, at r 54.0, from z -2.43 on the glass up to z -0.93) is wholly behind the lip. The lip's
  edge is at z -2.47 at r 55.9: 0.04 lower than the gasket's foot. No sight line from level or above reaches the gasket.
  A first version of the ring (outer r 55.1, lip 0.7 over the glass) left 0.33 mm of the gasket in view at eye level; the
  picture showed it as a pale line, and the ring was widened.
- **The skirt's edge** keeps its 0.5 land and R0.25 all round. It needs no change: what made the r3 gap look unfinished
  was what stood behind it (hook legs down to z 2.0 at three places, a square rim, a pale gasket edge 1.5 mm tall).
- **The blocks' posts** rise from the flange top at r 54.0. Level sight lines pass at z 0.30 or lower, and the bevel's
  top edge is at z 0.27: 0.03 mm of post could be seen. Nothing.
- Colour: hub black anodised, drum black nylon. The gasket G1 may stay translucent.

## 7. The four screw columns of the drum

Brief 10.18 items 1, 3, 4. Columns stay at r 51.2 and at 40, 125, 225 and 310 degrees.

### 7.1 What changes

| | r3 | r4 |
|---|---|---|
| Drum top M-T01, column | Round stub dia 8 with a head block 8.4 x 8.65 (z 17.0 to 22.7) and a nut slot open along the rim | **One plain round column dia 8.4** from the skin down to z 17.0. No block, no slot, no opening. Blind hole from below: dia **4.0 x 5.0 deep** for the insert, then dia 3.4 to z 23.5 |
| Thread | Captive M3 nut | **Brass heat-set insert, McMaster-Carr 94459A130**, M3 x 0.5, straight, 4.3 long (hole 4.0, OD about 4.7: UNCONFIRMED, R13). Set **flush with the column's end face** (z 17.0) |
| Sleeve M-S01 (turned SUS304) | Dia 5 x 9.0, bore 3.2, across the joint | **Flanged: barrel dia 5.0 x 3.10, flange dia 6.6 x 0.60, bore 3.2, overall 3.70 ±0.03.** It stays in the lower drum; its top bears on the insert |
| Screw | M3 x 12 button head from below, head 1.65 proud under the deck | **M3 x 8 socket head cap, black-oxide alloy steel, McMaster-Carr 91290A113** (head 5.5 x 3.0, key 2.5), sunk 0.1 under flush in a pocket |
| Lower drum M-FW01, stub | Dia 8, hole dia 5.3 right through | **Dia 9.4 up to z 15.3, then a cone to dia 8.4 at z 17.0.** Pocket dia **7.0** from the deck's underside up to z **14.30**. Hole dia 5.3 above it. Relief dia 5.9 x 0.3 at the joint face (room for the insert's flash) |
| Under the flange | - | A ring of RTV108 (the sealant already on the list), squeezed to about 0.4 mm when the screw is tightened |

### 7.2 The stack, and what bears on what

| z | Part |
|---|---|
| 10.20 | Deck underside: mouth of the pocket |
| 10.30 to 13.30 | Screw head |
| 13.30 to 13.90 | Sleeve flange. The head bears on it: steel on steel |
| 13.90 to 14.30 | RTV108, cured in place between the flange and the pocket floor |
| 14.30 to 17.00 | Nylon of the lower drum's stub round the sleeve's barrel (2.70) |
| 13.30 to 17.00 | Sleeve, overall 3.70 |
| 17.00 | Joint faces of the two drum halves. The sleeve's top meets the insert's face here: steel on brass |
| 17.00 to 21.30 | Insert. The screw (8 mm under the head) ends at z 21.30: the whole insert is engaged |
| 22.00 | End of the dia 4.0 hole; 23.5 end of the dia 3.4 pilot |

- **The clamp runs metal to metal:** screw head, sleeve, insert. The screw pulls the insert down onto the sleeve, not
  out of the nylon. Tightening torque 0.4 to 0.6 N m (R13). No nylon is in the clamp, so it does not relax when hot.
- **The seam's width is still set by the printed joint faces at z 17.0**, which touch. The sleeve is 0.4 longer than the
  nylon it passes through (3.70 against 2.70 + the flange's 0.60), so the screw cannot clamp the nylon: the gap under the
  flange is 0.40 nominal, 0.10 to 0.70 over the print's ±0.3.
- **The RTV fills that gap exactly, whatever the print.** Once cured the two drum halves cannot move against each other.
  r3 left 0.1 to 0.7 mm of play there: the lower drum dropped onto the screw heads whenever the lid was lifted.
- **What the lower drum hangs on:** the four sleeve flanges, through the cured RTV, on the pocket floors. 12.4 N per
  column in the shock case: bearing 1.0 MPa, shear of the nylon over the pocket 0.2 MPa (section 3.1 rows 9 to 11). If
  the RTV is left out, it still hangs on the flanges, after 0.1 to 0.7 mm of drop.
- **The two halves are located sideways** by the screws in the sleeves (0.1) and the sleeves in their holes (0.15), four
  times: about ±0.2 mm, as in r3.
- **Setting the insert flush:** push it in with the soldering iron until it stands about 0.3 proud, then at once press a
  flat piece of metal (the hub spanner's plate) on it until the plate sits on the nylon. A sunk insert would let the
  sleeve pull it back out; a proud one keeps the joint faces apart. Cut off any raised rim of nylon with a knife.

### 7.3 What does not change

- **Seam entry area: 13.77 cm2** (limit 13.0). The seam's faces and the columns' outer reach are untouched: the columns
  end at r 55.4, 0.47 inside the seam entry, as in r3.
- Nothing but smooth black nylon shows in the exhaust seam: four plain round columns.
- **In the fan chamber** the lower stubs grow from dia 8.0 to 9.4 below z 15.3. Their inner side comes to r 46.5:
  6.5 mm from the wheel's tip (r3: 7.2 at the stubs, 7.0 at the heads). The three plunger bosses add three low bumps
  (dia 5.6, 2.8 high) at r 48.3, 5.5 mm from the tip. Both are a small noise risk (section 14).
- **Key access:** a 2.5 mm hex key straight up into each pocket, with the upper lid off and upside down. The pockets are
  at 40, 125, 225 and 310 degrees; the plunger bosses at 90, 205 and 330: 17 mm or more apart.
- **Under the deck** the four pockets are 7.0 mm holes with a black screw head 0.1 under flush: allowed by brief 10.18
  item 1 (a face only seen with the upper lid off). The screw heads no longer stand in the fresh-air channel (+0.38 cm2).

## 8. Manufacture

### 8.1 Hub M-H01 at JLCCNC (one part, as before)

| Set-up | What is cut | New in r4 |
|---|---|---|
| 1. Lathe from below | Sleeve, thread, relief groove, underside cone, spring groove, well bore | The lip: the cone runs on to r 54.3, then the lip's inner face, underside cone and outer face r 55.9. All open to the tool |
| 2. Lathe from above | Hub top z 3.70 carried out flat to r 51.6; a ring wall r 51.6 to 58.5 up to z 8.30; **the relief under the lug ring: the outside turned down to dia 108.0 between z 0.27 and z 5.30, with R1.0 at the top corner**; the bevel from (54.0, 0.27) to (55.9, -2.17) | The relief replaces r3's "turned groove under the lug ring": the same kind of cut, 5.0 wide and 4.5 deep. It is the hub's only cut that a mill cannot reach |
| 3. Mill from above | Annulus windows (as r3). **Between the blocks:** the ring wall and the lug ring are milled away, and the flange top is finished to the r3 surface (R3 step, cone to the rim) with a ball-nose cutter. Block flanks, ramps (flat faces at 7.8 degrees), three pockets (dia 6 ball-nose, 0.10 deep), edge chamfers | More milling than r3: the flange top between the blocks is a milled surface now (r3: turned) |
| 4. Mill from below | Twelve notches (as r3) | Nothing |

- **Cutters:** dia 6 end mill and dia 6 ball-nose for the blocks; dia 3 for the windows (as r3). No T-slot or keyseat cutter.
- **Stock:** bar dia 120 x 17 (r3: dia 112 x 13).
- **Fall-back if the relief is refused:** mill the lugs' undersides from below with a long dia 6 cutter after moving the
  posts' outer faces out to r 55.9 (flush with the base ring). The bevel is then cut away over the three blocks' arcs: three
  upright facets show in the base ring at eye level. Not preferred.

**Drawing notes for M-H01 (new or changed):**
1. "Three blocks at 90, 205, 330 degrees; post and lug 22 degrees wide at 90, 16 degrees at 205 and 330; every tongue 20 degrees. Flanks radial."
2. "Lug underside 1.60 ±0.05 above the hub top face. Lug thickness 3.00 ±0.05. Both faces Ra 1.6."
3. "The relief under the three lugs is turned (dia 108.0, z 0.27 to 5.30 in the part's frame), R1.0 at the lug root."
4. "Ball track on each tongue, r 47.3 to 49.3, with its ramp: Ra 0.8, no steps. Three pockets: spherical R3.0, 0.10 ±0.03 deep."
5. "Lip underside: cone parallel to the glass seat cone, see section. Break all edges 0.2 to 0.3; lug edges as drawn."
6. "Black anodise Type II 8 to 15 micrometres, NO bead blasting" (as r3).
7. "Flange top between the blocks: milled, cusp height 0.02 or less, Ra 1.6."

### 8.2 Lower drum M-FW01 and drum top M-T01 at JLC3DP (MJF PA12)

| Point | Value |
|---|---|
| Thinnest new wall | 1.0 (cap over the plunger hole); 1.1 (boss round the plunger hole); stop block 7.9; foot and shelf 3.0; thick wall 2.5; ring beam 3.4 x 1.5; stub wall 1.2 round the pocket |
| Clearances | Printed against machined 0.5 to 0.6 radial, 0.4 axial; the fit table of section 2.5 |
| Trapped powder | None. Claws and openings are open pockets. Plunger holes are dia 3.4 x 9.6 with a dia 2.0 vent through the top. Column holes are open from the joint face |
| Overhangs | No rule in MJF. Rails and ring beam are plain steps |
| Seat faces | Three foot tops in one plane, flat within 0.1 each. Note on the order: "do not blast the three foot top faces harder than the rest" |
| Insert holes | Dia 4.0 x 5.0 as printed (R13); do not drill. Check with the first insert |
| Plunger holes | Dia 3.4 as printed. If a plunger will not start, open the hole's mouth with the tip of a knife; do not drill through |
| Drum top | Columns become plain cylinders dia 8.4: less to print than r3 |

**Notes for the order sheets:** M-FW01: "three foot top faces and the ring beam's underside are functional: no support
marks, no filler"; "holes dia 3.4 and dia 5.3 and pockets dia 7.0 must be free of powder". M-T01: "four holes dia 4.0 x
5.0 from the column ends: free of powder".

### 8.3 Other made parts

- **M-S01 column sleeve, flanged** (JLCCNC, turned SUS304, no finish): barrel dia 5.00 0 / -0.05, flange dia 6.6 ±0.1 x
  0.60 ±0.03, bore 3.2, overall **3.70 ±0.03**, ends square, deburred. Six ordered, four used.
- **M-F03 slip ring** (JLC3DP MJF PA12 black): ring dia 71.8 / 74.0 x 1.0. Order three (it is thin).
- **M-F02 inlet sleeve:** tube 1.35 shorter.
- **Hub spanner M-X06a** (laser-cut 304, 2.0): the three notches run out to **r 59.3** (r3: 56.5); the notch at 90
  degrees is **23 degrees wide**, the other two **17** (r3: all 21). Opening dia 96, body ring, handle and hole unchanged.
  The plate lies on the hub's step at about z 3.1 to 5.1 and bears on the posts' flanks over its full 2.0 mm (r3: 1.2 mm
  of lug). At 4 N m: 26 N per post on 4.8 mm2 of flank: 5.4 MPa on aluminium. The plate fits one way only.

## 9. The check script

`joint/r4_joint_mock.py` (CadQuery 2.8; `python3 r4_joint_mock.py --pictures`, about 15 minutes; results in
`joint/r4_joint_mock.out` and `.json`). It imports the r3 modules (`params`, `lib`, `lid_hub_nut`, `puck_drum`,
`lid_glass`, `puck_top`, `checks`, `renders_simple`) and builds the r4 hub and lower drum from the parameter block.

| Check | Result |
|---|---|
| Solids | r4 hub and r4 lower drum: valid, one solid each |
| Path: lowering at 30 degrees in 12 steps, then 30 to 0 degrees in 2 degree steps at the locked height and 0.4 lower (44 positions), against hub, glass and gasket G1 | Worst common volume **0.000 mm3** |
| Control: locked drum lifted 1.0 | 190 mm3 of overlap: the feet hold |
| Control: locked drum turned 2 degrees further | 67 mm3: the stop blocks hold |
| Control: locked drum pushed down 0.6 | 18 mm3: the ring beam stops it at 0.4 |
| Keying: all 360 drum angles, drum down | Could stand at 0 to 32, 125 to 149, 248 to 267 degrees (0 to 32 is the locked range). Reachable by lowering: **28 to 32 only** |
| Keying: each block alone against the ring of shelves, feet, stop blocks and rails | **Key block: 28 to 32 only.** Block 205: 28 to 32, 140 to 150, 263 to 267. Block 330: 28 to 32, 153 to 157, 265 to 275 |
| Clearances of the fit table | As section 2.5 (nominal values measured on the solids) |
| Flow: `checks.flow_areas()` and the section scan | Section 5 |
| Flow sections cut on the solids (0.02 mm cone shells) at four stations | drum point (42.0, 10.2): scan 17.15, solids 17.05 cm2; drum point (61.0, 0.3): scan 18.47, solids 18.32 cm2; drum point (54.1, 10.2): scan 27.84, solids 27.86 cm2; drum point (49.0, 10.2): scan 19.53, solids 20.01 cm2. The solids carry the R3 round on the hub's step, which the scan's straight walls leave out: hence the small differences |

**Why no wrong position can be locked.** A lug can get above a foot only through an opening; rails, shelves and stop
blocks close every other way. The key block (22 degrees) passes only its own opening (26 degrees); the other two
openings are 20 degrees. So the key block can only ever be over its own foot, and then the other two are over theirs.
The angles 125 to 149 and 248 to 267, where the three lugs would fit over the wrong feet if they could be put there,
cannot be reached. A drum that is set down wrong rests 2.6 or 6.0 mm high on the lug tops and turns until the three
lugs meet their own openings. One narrow lug can drop into a wrong opening on the way; the drum then sits tilted and
blocks within a few degrees, because the key lug meets a shelf's end. Lift it and start again: it cannot lock there.

## 10. Parts: new, changed, deleted

| Part | Number | What |
|---|---|---|
| **New** | **M-F03** | Seal slip ring, MJF PA12, dia 71.8 / 74.0 x 1.0 (1 per lid; order 3) |
| **New, bought** | BP-70 (proposed) | Ball-nose spring plunger M4, McMaster-Carr 85015A46, 3 per lid (UNCONFIRMED data) |
| **New, bought** | BP-71 (proposed) | Brass heat-set insert M3, McMaster-Carr 94459A130, 4 per lid in the drum columns (the same insert as elsewhere in r4) |
| **New, bought** | BP-72 (proposed) | Screw M3 x 8 socket head, black-oxide, McMaster-Carr 91290A113, 4 per lid in the drum columns |
| Changed | M-H01 | Hub: base ring with lip, three blocks (tongue, post, lug, ramp, pocket); the three thin lugs gone |
| Changed | M-FW01 | Lower drum: three claws (lead shelf, foot, stop block, thick wall), ring beam with rails, three plunger bosses, column stubs with pockets; hooks and seat ribs gone |
| Changed | M-T01 | Drum top: four plain round columns with insert holes; head blocks and nut slots gone |
| Changed | M-S01 | Column sleeve: flanged, 3.70 long (was plain, 9.0) |
| Changed | M-F02 | Inlet sleeve: foot at z 7.25 |
| Changed | BP-42 seal ring | Sponge ring r 35.9 to 37.0 (was 35.5 to 37.0), squeezed 20 % (was 31 %), on the slip ring |
| Changed | M-X06a | Hub spanner: notches to r 59.3, 23 degrees wide at 90, 17 at 205 and 330 |
| **Deleted** | BP-16 column screws | Four M3 x 12 button head screws |
| **Deleted** | BP-18 column nuts | Four M3 hex nuts in the column heads |
| Deleted features | - | Hub: three lugs 1.2 thick. Drum: three hooks with feet 1.0, teeth, detent bumps; three seat ribs. Drum top: four nut slots |

Count for the drum and the joint: r3 had 4 screws, 4 nuts, 4 sleeves, 1 sponge ring (13 pieces). r4 has 4 screws,
4 inserts, 4 sleeves, 1 sponge ring, 1 slip ring, 3 plungers (17 pieces). The four extra pieces are the springs and the
slip ring that brief 10.17 item 2 asks for.

## 11. Parameter block for `params.py`

The block is the file `joint/r4_joint_params.py` (python dict `R4`, every value with its reason). It goes into
`proto/cad/p1/params_r4_joint.py` as `R4 = dict(...)`. Its table `R3_CHANGED` lists the r3 keys that change, for
`OVERRIDE` and `SUPERSEDED`. Copy of the dict:

```python
R4 = dict(
    # ---------------------------------------------------------------- hub M-H01 (machined 6061-T6, black anodise Type II)
    lug_angles=(90.0, 205.0, 330.0),   # kept from r3 (brief 10.8): three lug blocks, spans 115 / 125 / 120 deg
    lug_w_deg=(22.0, 16.0, 16.0),      # post and lug widths: the block at 90 deg is the KEY, 22 deg wide; the other two 16 deg (15.8 mm at r 56.5)
    lug_r=(54.0, 58.5),                # the lug proper: it overhangs the block's post (face r 54.0) by 4.5; a turned relief under it
    lug_z=(5.3, 8.3),                  # lug 3.0 thick; underside z 5.3 = the hard seat of the drum's feet (+-0.05 to the hub top)
    lug_root_R=1.0,                    # fillet under the lug at r 54.0 (the turning tool's corner radius) [brief 10.17: >= 1.0]
    lug_edge_chamfer=0.6,              # 0.6 x 45 deg on the lug's lower outer edge (clears the foot's R1 root) and upper outer edge
    stem_r=(51.6, 54.0),               # the block's post under the lug: from the flange top up to z 8.3, 2.4 radial, as wide as the block
    tongue_w_deg=20.0,                 # every tongue is 20 deg wide (the posts and lugs are 16 or 22 deg): the ramp ends at the tongue's edge
    tongue_r=(46.0, 51.6),             # the hub top plane (z 3.7) carried outward to the post over the block's width: the ball track
    track_r=48.3,                      # radius of the plunger ball's track on the tongue
    ramp_deg=(3.0, 10.0),              # ramp on the tongue's counter-clockwise side: from +3 deg (z 3.7) to the tongue's edge at +10 deg
    ramp_drop=0.80,                    # the ramp's edge is 0.80 below the track (z 2.90): slope 7.8 deg at r 48.3
    dimple=(3.0, 0.10, -0.12),         # detent pocket: sphere radius (dia 6 ball-nose cutter), depth, centre angle from the block's centre (0.10 mm past the ball's stop place)
    base_ring_r=(54.3, 55.9),          # continuous base ring at the flange's edge: lip inner face, outer face
    base_ring_bevel=((54.0, 0.27), (55.9, -2.17)),   # the flange top stays as r3 to (54.0, 0.27); from there a bevel falls to the ring's outer face
    lip_gap=0.60,                      # lip underside parallel to the glass, this far above it; its edge (z -2.47) is lower than the gasket's foot (z -2.43)
    # ---------------------------------------------------------------- lower drum M-FW01 (MJF PA12)
    beam=((56.6, 60.0), 8.7),          # ring beam under the deck, all round: r, underside z (0.4 over the lug tops = the down stop)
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
    foot_lead=(0.8, 8.0),              # lead-in on the shelf's top at its leading end: 0.8 down over 8 deg (the sponge can hold the drum 0.4 to 0.6 high at entry)
    foot_root_R=1.0,                   # fillet where the foot's top meets the thick wall [brief 10.17]
    web_w_deg=8.0,                     # stop block: from the foot's top level (z 5.3) up into the deck, 8 deg = 7.9 mm thick at r 56.5; nothing below z 5.3
    rail_z=5.7,                        # in the three closed arcs the ring beam hangs down to this z: a lug cannot enter there
    turn=30.0,                         # degrees, clockwise seen from above to lock [brief 10.8, 10.17]
    boss=(48.3, 5.6, 4.15, 14.3),      # plunger boss: axis radius, diameter, lower face z (0.45 over the track), top z (bump on the deck)
    boss_hole=(3.4, 13.75, 2.0),       # hole for the M4 plunger: diameter (it cuts its own thread), blind end z, vent through the top
    # ---------------------------------------------------------------- bought: ball-nose spring plunger (3 per lid)
    plunger=dict(pn="85015A46", thread="M4 x 0.7", length=9.0, ball_d=2.5, travel=0.8, f_ext=4.0, f_comp=10.2,
                 note="McMaster-Carr, 18-8 stainless, slotted. Ball, travel and forces are READ FROM A SEARCH SNIPPET: UNCONFIRMED"),
    plunger_set=0.0,                   # the plunger body's end is set flush with the boss face (0.0); + = proud
    # ---------------------------------------------------------------- fresh-air seal on the well rim
    sleeve_foot_z=7.25,                # inlet sleeve M-F02: tube r 35.8-37.0 now ends here (r3: 5.9): 2.55 left for the 3.2 sponge (20 %)
    seal_r=(35.9, 37.0),               # sponge ring (3.2 sheet squeezed to 2.55) and slip ring
    slip_ring=(35.9, 37.0, 1.0),       # M-F03 slip ring (MJF PA12): r, r, thickness; bonded under the sponge; rides on the rim z 3.7
    # ---------------------------------------------------------------- drum columns (4, at r 51.2, angles kept)
    col=dict(r=51.2, angles=(40.0, 125.0, 225.0, 310.0), split_z=17.0,
             insert=dict(pn="94459A130", thread="M3 x 0.5", length=4.3, od=4.7, hole_d=4.0, hole_depth=5.0,
                         note="McMaster-Carr brass heat-set insert, straight. OD 4.7 is an estimate; hole 4.0 from a reseller: UNCONFIRMED (R13)"),
             head_d=8.4,                 # drum top: one plain round column dia 8.4 from the skin down to z 17.0 (no head block, no slot)
             sleeve=dict(d=5.0, bore=3.2, flange_d=6.6, flange_t=0.6, length=3.70),   # M-S01 r4: flanged, SUS304, length +-0.03
             pocket=(7.0, 14.3),         # lower drum: pocket for head and flange from the deck underside: diameter, floor z
             hole_d=5.3,                 # lower drum: hole for the sleeve's barrel above the pocket
             stub_d=(9.4, 15.3, 8.4),    # lower drum stub: diameter up to z 15.3, then a cone to dia 8.4 at z 17.0
             screw=dict(pn="91290A113", size="M3 x 8", head=(5.5, 3.0), key=2.5,
                        note="McMaster-Carr black-oxide alloy steel socket head cap screw; alternate 18-8: 91292A112")),
)
```

## 12. Checks the model must pass

| # | What is measured | Limit |
|---|---|---|
| J1 | Every exported STEP of M-H01, M-FW01, M-T01, M-S01, M-F02, M-F03 re-imported: solids | Valid, one solid each |
| J2 | Lug thickness; lug underside above the hub top; foot and shelf thickness; post thickness; thick wall; stop block at r 56.5 | 3.00; 1.60; 3.00; 2.4; 2.5; 7.9 (3.0 or more where brief 10.17 item 1 asks it: lug and foot) |
| J3 | Root radius under each lug and at each foot's root | 1.0 or more |
| J4 | Seat band: overlap of foot top and lug underside, radial; area per lug | 2.7 or more; 40 mm2 or more |
| J5 | Sweep: drum lowered at 30 degrees, then 30 to 0 degrees in 2 degree steps, at the locked height and 0.4 lower, against hub, glass, G1, nut and cartridge | Common volume 0.02 mm3 or less at every step |
| J6 | Controls: locked drum lifted 1.0; turned 2 degrees further clockwise; pushed down 0.6 | Each must overlap (more than 0.02 mm3) |
| J7 | Keying: drum lowered straight down at every angle 0 to 359 | Free at 28 to 32 only |
| J8 | Keying: the key block alone against the ring of shelves, feet, stop blocks and rails, every angle | Passes at 28 to 32 only |
| J9 | Fit table: lug top to ring beam; lug end to thick wall; foot end to post; boss to post; boss face to track | 0.40; 0.50; 0.60; 0.50; 0.45 (each ±0.02 on the model) |
| J10 | Ball: free tip above the ramp's edge; pushed in on the track; in the pocket | 0.4 or more; 0.35; 0.25 |
| J11 | Ball's place at the stop: before the pocket centre, along the track | 0.10 ±0.02 |
| J12 | Lowest point of every drum feature inside r 60 other than the skirt; lowest point of the stop blocks and thick wall | z 2.30 or higher; z 4.3 or higher |
| J13 | Nothing of hub or drum at r over 55.9 and under z 2.3 except the skirt (view through the gap) | True; pictures at 0, 20 and 45 degrees viewed |
| J14 | Lip of the base ring to the glass, least distance; lip's lowest edge against the gasket's foot at r 54.0 | 0.50 to 0.60; lower by 0.02 or more |
| J15 | Named flow sections: shadow gap, under-skirt throat, under-deck r 42, annulus entry, seam entry | 19.51, 18.47, 17.15, 12.41, 13.77, each -2 % at the most |
| J16 | Section scan of section 5.2 on the model's own solids: smallest net section between r 42 and r 61.5; the section at the claws by `claw_section()` | 17.15 or more (it is the r 42 section); 18.1 or more |
| J17 | Skirt inner corner (60.0, 2.3) to the nearest point of the hub | 5.9 or more |
| J18 | Seal: slip ring inner edge to the chimney; slip ring on the rim; outer radius of sleeve, sponge and ring | 0.65; 0.70; 37.0 or less |
| J19 | Column: sleeve overall against nylon under it plus flange (3.70 against 2.70 + 0.60) | Sleeve longer by 0.40 ±0.02 |
| J20 | Column: screw tip against the insert's end; against the hole's end | Level with it or beyond; 0.5 or more short |
| J21 | Column: head under flush in its pocket; key path dia 2.5 straight from below | 0.1; clear |
| J22 | Columns' outer reach against the seam entry r 55.87 | 0.4 or more inside |
| J23 | Column stubs and plunger bosses to the wheel's tip, radial | Stated (6.5 and 5.5 expected); wheel sweep clear |
| J24 | Hub spanner M-X06a on the r4 hub: bears on the posts; turned 3 degrees it overlaps; clear of the base ring; fits one way only | 2.0 of flank; more than 0; 0.3 or more; true |
| J25 | Height | Head top unchanged: 127.6 mm nominal. This definition changes nothing above z 17 but the columns' shape |

## 13. Assembly steps and the cook's steps

### 13.1 Changed assembly steps (upper lid, arch 6.4)

| Step | r4 |
|---|---|
| Before D1 (new) | **Sponge check.** Put a 20 x 20 mm piece of the 3.2 mm sponge under a 1 kg pack of sugar on a table. It should sink by about a quarter of its thickness (seen against a ruler). If it hardly moves, the sponge is firm: expect a stiffer twist and use the trim of 13.3 step 4 |
| D1 (changed) | Guard and inlet sleeve as before. Cut the sponge ring with the slip ring M-F03 as the template: lay it on the 3.2 mm sheet and cut round it, outside and inside, with a sharp knife. Glue the sponge ring under the sleeve's foot with a thin line of RTV108. Glue the slip ring M-F03 under the sponge the same way. Lay the drum on a flat table, ring down, with a book on it, for an hour. **No measuring of the gap and no choice of sheet any more** |
| D4a (new) | **Inserts into the drum top.** Drum top upside down. Heat the iron with the M3 tip. Push an insert into each of the four column holes until it stands about 0.3 mm proud. At once press the hub spanner's flat plate on it until the plate sits on the column's face. Let it cool for a minute. Trim any raised nylon round the insert with a knife. A screw must turn in by hand |
| D4b (new) | **Plungers into the lower drum.** Lower drum upside down. Screw a plunger into each of the three bosses with a flat screwdriver, ball outward, until its body end is level with the boss face. Check with the blade of the screwdriver laid across the boss: the body must not stand out; the ball does |
| D5 (changed) | Put the lower drum onto the drum top (still upside down). Into each of the four pockets: a pea of RTV108 on the pocket floor, then the flanged sleeve (flange towards you), then the screw. Tighten with the 2.5 mm key: snug, then a quarter turn (0.4 to 0.6 N m). Wipe off what is squeezed out. Leave it for 24 hours before the lid is lifted by its head. The seam gauge check of 6.2 stays |
| D6 (changed) | **Fit the upper lid to the lower lid:** as the cook does (13.2). Then the checks of 13.3 |
| Lower lid, L8 (changed) | The hub spanner now bears on the three posts and fits one way only (wide notch on the wide block). After the nut is tight: a sheet of paper must slide under the base ring's lip all round (the lip must not sit on the glass). Nothing else changes |

### 13.2 The cook's steps

**To fit the upper lid**
1. Hold it by the head. LOCK and the arrow on the drum's top face you.
2. Set it on the hub. Turn it clockwise until it drops.
3. Keep turning, about two finger widths, until it clicks and stops.

**To take it off**
1. Let the lid cool for 10 to 15 minutes, or wear a glove.
2. Hold the lid's rim or the basket with one hand. Turn the head anti-clockwise until it runs free (two finger widths).
3. Lift it off.

**Care**
- Lower lid: wash by hand as before. The three blocks and the base ring are plain aluminium shapes with open corners.
  A brush reaches under the lugs. Rinse the slit under the base ring's lip and shake the water out.
- Upper lid: wipe only. Never put it in water: the plungers and the fan are in it.
- A drop of the food-grade PTFE grease (already on the list for the hub's thread) on the three lug undersides once in a
  while keeps the twist light. It is not needed.

### 13.3 Checks at the first fitting (no measuring tool)

1. The drum drops in at one place only. Try it at other places: it must stay high.
2. It turns to a click and a stop. LOCK faces the cook.
3. Locked, try to rattle the drum with two fingers at its edge. **Rattle: give each plunger a quarter turn in.**
4. Twist it off and on five times. **Too stiff: a quarter turn out on each plunger.** Not more than half a turn either way.
5. Lift the whole lid by the head and shake it lightly: nothing moves.
6. Look through the inlet gap at eye level, all round: an even black ring, nothing else.
7. Smoke check for a leak at the inlet sleeve in the first run (as arch 6.5).

## 14. Risks, and what is UNCONFIRMED

| # | Risk or open fact | What it could do | What to do |
|---|---|---|---|
| U1 | **Plunger 85015A46: force, ball size and travel are read from a search snippet** (R13 reads "9 lbf = 40 N compressed"; this file reads the same row as 0.8 mm stand-out, dia 2.5 ball, 0.9 lbf first touch, 2.3 lbf pushed flush, which is what an M4 ball plunger of the usual kind has) | With 40 N plungers the twist would be over 2 N m | **Open mcmaster.com/85015A46 before ordering.** The part must have: M4 x 0.7, 9 to 10 long, ball 2.4 to 2.6, travel 0.7 to 1.0, 3 to 5 N first touch, 9 to 12 N flush, stainless. If the page shows other values, tell the lead: the pocket, the boss height and the torque table are recomputed with `r4_joint_calc.py` (change the dict `plunger`) |
| U2 | On which end the plunger's screwdriver slot is | A slot only at the back end cannot be reached in a blind hole | The usual ball plunger has its slot across the ball end. If not: open the hole's top (dia 4.2 from above instead of the dia 2.0 vent) and set the plungers from above before the drum top goes on |
| U3 | The M4 plunger cuts its own thread in a printed dia 3.4 hole: a thread in nylon without an insert | Against the letter of brief 10.18 item 3 | It carries 10 N at the most and clamps nothing. Section 15, question 4 |
| U4 | Insert 94459A130: hole 4.0 from a reseller, OD 4.7 an estimate, pull-out 200 N hot an estimate (R13) | Hole too tight or too loose | Read the hole size from McMaster's drawing; try one insert in a spare column first |
| U5 | Friction values are estimates; nylon on anodised aluminium at 100 C was not found measured | Torque dry and hot 0.9 N m, perhaps more | First-fit check 4; the trim; the PTFE grease |
| U6 | Sponge firmness of purchase line 13 unknown | Seal push 5 or 10 N | Sponge check before D1 |
| U7 | MJF may print the 3.40 claw gap or the 1.15 step at its guaranteed limit (±0.3) instead of the likely ±0.15 | Ball not touching, or solid; down-stop play up to 0.75 | The trim covers ±0.35. A claw gap under 3.05 would jam on the lug: first-fit check 2 shows it at once (reprint) |
| R1 | The balls mark the anodised tracks | Three bright lines on hidden faces | Accepted; stated in 4.3 |
| R2 | Stubs dia 9.4 and three boss bumps nearer to the wheel's tip (6.5 and 5.5 mm; r3 7.0) | A tone from the fan | Listen at the first run. Bumps can be cut to 1.7 high by leaving the plunger holes open at the top; stubs can return to dia 8 with a washer-less screw and a smaller flange (dia 6.0) |
| R3 | Un-named flow sections fall: skirt corner to hub -4.5 %, under the deck between r 47 and r 54 by 2 to 5 % (all above 17.15); the section at the claws is 18.2 cm2 (est.), 1.4 % under the foot's throat | A little more loss in the fresh-air branch (est. under 1 Pa) | Lead's ruling, question 3. The air test of the first run measures the branch |
| R4 | JLCCNC refuses the turned relief under the lugs | Hub cannot be made as drawn | Fall-back in 8.1 |
| R5 | The slit under the base ring's lip (0.6 high, 1.6 deep, all round) holds water and grease | Hygiene, drip marks | Rinse and shake; it is outside the food side of the glass. If it annoys: close the slit at assembly with a bead of RTV108 |
| R6 | Hub and blocks reach 100 C or more after cooking | Hot aluminium where the drum was | As before: the cook's page says wait or wear a glove |
| R7 | The drum-top skin at the neck's foot is the weakest element of the whole lifting path (factor 1.2 lifting, 0.9 under the 50 N push, est.) | A crack at the neck's foot | Outside this definition: question 6 |
| R8 | RTV108 under the sleeve flanges needs 24 hours before the lid is lifted by its head | Play in the drum joint if rushed or left out | Guide step D5; the joint is still safe without it |
| R9 | While the drum is lowered, the slip ring (inner r 35.9) passes the cartridge's chimney top (r 35.25, z 8.25) before the lugs centre the drum (1.5 mm of play at that height) | The ring can land on the chimney's top edge on one side; the sponge gives, and it slips over as the drum centres. A hard knock could tear the sponge's bond | Cook's step: set the upper lid on roughly centred. Ask the lid definition for a lead-in of 1.0 x 30 degrees on the chimney's top outer edge (question 10). r3 had the same pass with 0.25 mm for its sponge |

## 15. Questions for the lead

1. **Preload against torque.** 25 N of preload and 0.8 N m when dry at 100 C cannot both hold (section 4.4).
   (a) Flush setting: 22.7 N; 0.36 to 0.74 N m at room temperature; 0.91 N m dry at 100 C.
   (b) A quarter turn out: 18.6 N; 0.30 to 0.73 N m in every state.
   (c) "Rigid": 30.8 N; 0.49 to 1.04 N m at room temperature; 1.26 N m dry at 100 C; down-stop play 0.10 mm.
   **Recommendation: (a), with (b) as the founder's trim if the twist feels stiff.** The drum is seated upward, so lifting
   needs no preload; 16 N or more is enough against rattle. Brief 10.17 item 2 would then read "20 N or more nominal".
2. **"Must not rock" at 50 N sideways.** The joint holds 13.7 N at the head without any movement, which is more than a
   lid on a pan can pass on. Beyond that it tilts 0.27 degrees against a hard stop (0.23 mm at the head's top) and comes
   back. No rocking at all at 50 N needs 73 N of preload. **Recommendation: accept, and write the rule as "no movement up
   to 12 N at the head; at 50 N no more than 0.5 mm at the head's top, no damage, no opening".**
3. **Flow sections between the skirt and r 45** (section 5.2). No named section changes. Three un-named ones fall:
   the skirt's corner to the hub (21.66 cm2 against 22.68, -4.5 %), the sections under the deck between r 47 and r 54 (2 to 5 %), and
   the section at the claws (18.2 cm2 against 19.3 in r3, est.; 1.4 % under the foot's throat). All stay above the
   stretch's smallest (17.15 at r 42). **Recommendation: accept in writing.** If the lead wants the claw section back
   above 19 cm2: ask the lid definition to cut gasket G1 to r 53.0; the base ring then ends at r 54.9 (about 20 cm2, est.).
4. **The plunger's thread in nylon without an insert** (risk U3). **Recommendation: accept as the one exception**, because
   the thread only holds the plunger in place. The other way is an M4 heat-set insert in a boss of dia 9: R13 has no M4
   number, the post would have to become thinner or the boss stand further into the channel, and a bought number would have to be found.
5. **Black-oxide steel screws in the drum's pockets** (91290A113). They are in the fresh-air path, dry, hidden, and
   allowed by brief 10.18 item 1. R13 warns that black oxide rusts near steam. **Recommendation: use them; alternate
   18-8 91292A112** (bright heads in black pockets, seen only with the upper lid off and upside down). If R13 finds a
   black stainless M3 x 8 socket head, take that.
6. **The drum-top skin at the neck's foot** (rows 5a and 5b of 3.1, second row of 3.2) is outside this definition but
   in the load path: 7.8 to 10.4 MPa when lifting, 10.5 to 13.9 MPa under the 50 N push (est.), against 12. r3 cut the
   foot radius from R5 to R2 and put the 0.30 relief under it. **Recommendation: the model engineer for M-T01 starts the
   relief at r 33 instead of r 26.2 and makes the foot radius R3.5 (finger room 8 mm high stays to r 31.5); or the head
   definition confirms the finger room with R5.** Then: 7 MPa and 9 to 10 MPa.
7. **Hub spanner M-X06a** changes (notches to r 59.3; 23 degrees wide at 90, 17 at 205 and 330). It is in the lower lid's tool set
   (`lid_tools.py`). **Recommendation: the lid model engineer makes the change with the hub.**
8. **Part numbers BP-70 to BP-72** are proposed here for the plunger, the M3 insert and the M3 x 8 black screw. The head
   and rim definitions use the same insert and may use the same screw. **Recommendation: the lead gives one number per
   bought part across the three definitions.**
9. **The gasket G1 stays translucent** and is hidden by the lip (the lip's edge is 0.04 lower than the gasket's foot).
   If the lead wants belt and braces, the lid definition can cut G1 from black sheet or 0.5 smaller; this definition does
   not need it. **Recommendation: no change.**
10. **A lead-in on the cartridge's chimney** (risk R9): 1.0 x 30 degrees on its top outer edge, so that the seal's slip
    ring slides over it. The chimney belongs to the lid definition (`R4_cartridge.md`). **Recommendation: add it there.**
