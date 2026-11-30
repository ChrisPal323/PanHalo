# Review of R4_joint.md: the founder's eye and the user's hands

Independent review, 30 November 2026. Reviewed: `proto/docs/r4/R4_joint.md` as committed in 956c2c3, its scripts in
`docs/r4/joint/`, and the lead's rulings in brief 10.28 and `LEAD_NOTES.md` A. I did not write the definition. I look only
at what a person sees and does. The general review is a separate file (`R4_joint_review.md`).

**How I checked.**
- **Pictures.** I built the r4 hub and lower drum with the definition's own builders (`joint/r4_joint_mock.py`, imported,
  not changed) and the r3 glass, gaskets, nut and drum top, and rendered eleven views (`review/joint_hands/jh_pictures.py`,
  run from `proto/cad/p1`, about 8 min; pictures `review/joint_hands/jh_*.png`, each one looked at). The hub is drawn
  mid-grey so that its shape can be read; gasket G1 RED and G2 BLUE, so that any glimpse of them is obvious.
- **Numbers.** `review/joint_hands/jh_numbers.py` gives `jh_numbers.out`: the ball against the hub in both plunger
  settings, the riding heights while searching for the entry, the grip for the twist, carrying and knocking the head.
  Every input is the definition's number unless marked (est.).

Classes: **BLOCKER** = the founder's complaint is not answered, or a person cannot do the step; **MAJOR**; **MINOR**.

---

## 1. The founder's sentences, one by one

| Founder's sentence | Would the founder say "yes, that is what I meant"? |
|---|---|
| "the tabs coming from the lower lid are absolutely gonna break, these need to be super rigid" | **In use: yes.** Lugs and feet are 3.0 mm thick, the stresses are low, and there are two stops. **In the lower lid's STEP: half.** From the front, each block is a solid piece 20 to 26 mm wide (`jh_block330_out.png`). From the side, it is a hook: a lug 3.0 mm thick reaching 4.5 mm out over an empty slot, on a post 2.4 mm thick (`jh_block330_tan.png`). The blocks have sharp, radially cut flanks, and the lugs stick out 2.6 mm past the base ring (`jh_lower_lid_30.png`). An eye that is looking for "tabs" finds three. Finding 4. |
| "provide a twist fit that isn't too hard to twist apart again" | **At the flush setting: yes** (0.36 to 0.74 N m at room temperature). **At the "rigid" setting the lead has made standard: just.** Unlocking takes 1.04 N m dry at 20 C and 1.26 N m hot (est.). That is 26 to 32 N round an 80 mm cup. On a pan the lid turns at 1.1 N m, so the cook must hold the hot rim. Findings 2 and 7. |
| "make this gap that lets air in more intentional, right now it just looks like a missing gap on the bottom" | **Probably yes.** At eye level, and 6 and 12 degrees above it, the gap shows three things: the drum's unchanged edge, then one even dark band (the base ring), then the glass with the black nut under it (`jh_inlet_00.png`, `jh_inlet_06.png`). The red G1 shows in none of them. No hook or rib shows. The edge itself is the r3 edge, because brief 10.15 fixes the drum's outside, so the change is all in what stands behind it. **Two risks:** the water slit under the lip (finding 3), and the definition's own inlet pictures. Those show a pale band, which is G2 drawn in the pale silicone colour. In the STEP, G2 is dark (`part_style.SIL_ON_BLACK`). Re-render with the STEP's colours before the founder sees them (finding 13). |
| Exhaust lip: trapped nuts showing; heat-set inserts instead | **Yes.** Each column is one plain round shape (dia 8.4) with the insert sunk in the joint face, and no slot or block. The only thing left to see is the split line at z 17.0 across each column, inside the seam (finding 10). |
| "no visible bolt heads" | **Yes on the assembled lid.** The four column screws now sit under the deck and are seen only with the upper lid off and turned over. There they are the brightest thing in view (`jh_upper_from_below.png`). Brief 10.18 item 1 allows this. Finding 9. |
| "parts structurally sound and actually required" | **Yes, with one exception.** The base ring's lip exists only to hide G1's pale edge, and it makes a water trap (finding 3). Every other new piece does a job (section 5). |

---

## 2. Findings

### 1. BLOCKER: the "rigid" setting cannot be made by hand as the definition builds the plunger boss, and the plunger may not even go in

**What I walked through.**
- The lead's standard (10.28 item 1) is a down-stop set once at assembly to 0.10 mm or less. "Turn in until it cannot be
  rocked, back off an eighth of a turn" needs a hand on the plunger while the drum is locked on the hub. The definition's
  boss makes that impossible:
  - the boss is blind from above (a dia 2.0 vent);
  - the plunger is driven from below;
  - when locked, its drive end faces the hub's tongue.
- So every try is a full cycle (twist off, turn over, a quarter turn, twist on, feel): about 3 per plunger, 9 to 12 in
  all, one plunger at a time.
- **The drive's end is UNCONFIRMED (U2).** Most catalogue ball plungers that are "slotted" have the slot at the threaded
  back end. Ball-side slots are a special variant. If 85015A46 has its slot at the back, step D4b cannot be done at all:
  the plunger cannot be screwed in from below.

**Change (no new part).**
- Make each plunger boss a **plain through hole dia 3.4** (z 4.15 to 14.3, no vent). Drive the plunger **from above** by
  its back end, and set it with the **lower drum alone** locked on the hub, before the drum top goes on (section 4).
- The purchase line asks for an M4 ball plunger with its drive (slot or hex) at the back end. The founder confirms this
  on the McMaster page before paying. Add it to the "check before you pay" list next to force, travel and length.
- The back end then sits 1.15 mm down the hole (z 13.15 against 14.3): a 2.5 to 3 mm blade reaches it. Air through a
  plunger's body into the fan chamber is negligible (est.).

### 2. MAJOR: in the "rigid" setting the balls rub on the visible black flange, and the twist goes over 1.0 N m

**What I computed** (`jh_numbers.out` part 1).
- With the steel body 0.10 mm over the track, the ball is pushed in 0.70 of its 0.80 mm travel. Its free tip is then at
  z 3.00:
  - **0.10 mm above the ramp's lower edge**, where the definition's own check J10 asks for 0.4 or more. The ball meets
    the edge, not the slope: I feel a bump at the start of every lock.
  - **0.10 mm into the hub's flange top between the blocks.** That flange is the cone from (47.0, 3.70) to (51.0, 1.23),
    which slopes 31.7 degrees. The ball touches it at about r 47.6.
- So in the last 20 degrees before each block, each ball scrapes the milled black flange under about 4 N. The result is
  three bright arcs on the lower lid, which is in plain view whenever the upper lid is off.
- In the flush setting the clearance is +0.20 nominal and +0.03 at the likely low print, so the rub is new with the
  rigid setting.
- The definition's own table gives the rigid setting 0.94 / **1.04** N m dry at 20 C (lock / unlock) and 1.17 / 1.26 hot.
  The unlock at room temperature is over the lead's 1.0.

**Change.**
- Turn the flange top's cone from **r 46.0** instead of r 47.0, to the same point (51.0, 1.23). This is hidden and turned.
  The sections between r 45 and r 47 grow, and r 42 is untouched. The hub spanner, which lies on this cone at r 48,
  sits about 0.4 lower and still bears on the posts.
- Let each ramp fall **1.10** (to z 2.60, level with the new flange at r 48.3), not 0.80. Its slope becomes 10.6 degrees.
- The result: ball tip 0.40 over the ramp's edge and 0.26 clear of the flange, in the rigid setting.
- The closing revision re-runs `r4_joint_calc.py` for the rigid setting with the steeper ramp. If unlocking is still over
  1.0 N m at room temperature, take the next lighter spring grade of the same plunger rather than more preload: with a
  hard down-stop, rattle no longer depends on preload.
- Say plainly that the steel bodies on the tongues and the balls in the pockets will leave bright marks on the tongues.
  The tongues are seen with the upper lid off. The definition calls them "hidden", which they are not.

### 3. MAJOR: the 0.6 mm slit under the base ring's lip is a water trap at the exact place the founder looks

**What I walked through.**
- I wash the lower lid and set it on its rim to dry. Water runs into the slit (0.6 high, 1.6 deep, all round), and
  capillary action holds it. In a 0.6 mm gap, water can rise about 12 mm (est.); the pocket is only 1.6 mm deep and
  slopes up inward by about 0.5 mm. "Rinse the slit and shake the water out" (13.2) cannot empty it.
- It dries to a line of limescale or soap at the foot of the dark ring. That is the bottom of what is seen through the
  gap at eye level (`jh_inlet_00.png`): a pale line exactly where the founder asked for a clean dark base.
- The lip exists only to hide G1's semi-clear edge. That is a feature whose only job is to hide something (10.15).

**Change (asks the lead to reopen Q9).**
- **Cut G1 from black silicone sheet, 1.6 mm** (it is on the fresh-air side and touches no food; product UNCONFIRMED).
- Take it out to **r 55.6**.
- Raise the lip's underside to the flange's gasket plane, about 1.5 above the glass, so that G1 fills the space and
  **no slit is left**. G1's black edge then stands 0.3 inside the ring's face and reads as part of the dark base.
- The open path for the air (above the bevel) does not change. The definition's R5 remedy, a bead of RTV108 at
  assembly, is a fix and not a design. Delete it.

### 4. MAJOR: in the lower lid's STEP the blocks still read as tabs; give them the radii the lead asked for (A5)

**What I saw.**
- From the side (`jh_block330_tan.png`), each block is a hook: a post 2.4 mm thick, a lug 3.0 mm thick reaching 4.5 mm
  out, and an empty slot under it.
- The flanks are sharp radial cuts. The definition puts R0.3 on "all other edges".
- From above (`jh_lower_lid_30.png`), three lugs stand 8 mm up and 2.6 mm out past the base ring.
- The base ring cannot grow out to meet them: the bevel reaches 0.6 above the glass at r 56.2.

**Change** (every radius modelled in the STEP, then the tangent view rendered again):
- **R3.0 where each block's flanks meet the flange top.** The dia 6 ball-nose that finishes the flange between the
  blocks leaves this radius anyway (8.1, set-up 3), so it costs nothing.
- **R4 where the post's outer face meets the base ring's bevel.** It is tangent 1.4 mm up the post (top at z 1.7), so it
  stays 0.6 under the feet.
- **R1.0 on the two outer upright corners of each lug** (in plan). The stop face left is 3.5 x 3.0 = 10.5 mm2: one web alone
  at 5 N m sees 8.5 MPa, under 12. The rounded corners also help the lug find its opening by touch.
- **R1.5 on the lug's outer top edge** instead of the 0.6 chamfer. This only adds clearance to the thick wall and the
  ring beam.
- Keep the 0.6 chamfer on the lug's outer lower edge (it clears the foot's root).

### 5. MAJOR: the seal ring cannot be cut or bonded by hand as written

**What I walked through.**
- **Step D1.** I must cut a sponge ring 1.1 mm wide (0.8 mm "if firm") and 3.2 mm tall, about 230 mm round, from sheet
  with a knife. Freehand it comes out wavy, and a strip 1.1 wide by 3.2 tall rolls over when squeezed.
- I then glue it to a tube end 1.2 mm wide, and glue a 1.0 x 1.1 mm nylon ring under it.
- "Lay the drum on a flat table, ring down, with a book on it" presses nothing. The skirt's edge (z 0.30) is the drum's
  lowest point, and the slip ring hangs 3.4 mm above the table.

**Change.**
- **A printed cutting jig**, printed at home and its file put in the order package: a disc dia 71.8 and a ring of inner
  dia 74.0, both 4 mm tall. Lay the sponge sheet over the disc, press the ring down over it, and run the knife along
  each wall.
- **Delete the 0.8 mm option.** With the rigid setting the drum's height is fixed by its two stops, so a firmer sponge
  only adds force: about +5 N, about +0.14 N m dry (est.). The sponge check then only tells us the torque to expect.
- **Cure the bond on the real hub.** Lay baking paper over the hub's well rim, fit the lower drum (or the upper lid),
  lock it, and leave it 24 h. The slip ring then sets flat at the real squeeze.

### 6. MINOR: searching for the entry without looking is bumpy

**What I walked through** (`jh_numbers.out` part 2).
- I set the upper lid down at a random angle and turn it clockwise. Over a full search turn the support under the three
  lugs changes 21 times:
  - on the feet it rides 6.0 mm high;
  - on the rails it rides 2.6 mm high;
  - one or two lugs drop into wrong openings, tilting the drum 3.0 to 6.4 mm across.
- Then comes the one level drop of 3.0 mm at 28 to 32 degrees. A partial drop can be taken for the real one.

**Change (free).**
- Engrave a 3 mm triangle on the drum's top face near its edge at **60 degrees** (locked frame), the centre of the key
  opening. In the entry position it stands over the wide key block, which is visible from above before the drum covers it.
- Guide: "triangle over the wide block, it drops, turn right to the click". Searching blind still works; the click
  confirms.

### 7. MINOR: twisting off hot with greasy hands

**What I walked through.**
- Lid off the pan first; left hand on the rim (about 100 C: dry cloth), right hand turns the cup. On the pan it cannot
  work: the lid turns on the pan's rim at 1.1 N m.
- Unlocking at 1.04 to 1.26 N m needs 26 to 32 N round an 80 mm smooth cup: with oily fingers (friction about 0.3, est.)
  87 to 105 N of squeeze. Firm, but within an adult's grip.

**Change.**
- Finding 2 lowers the torque.
- The cook's page says "lift the lid off, hold the rim with a dry cloth, turn the head".
- The head package should give the cup's grip sides a texture or a flat that a greasy thumb can push against. It owns
  the cup.

### 8. MINOR: the plunger cuts its own M4 thread in the nylon through a small slot

- Forming M4 in a 3.4 mm hole 9 to 10 mm deep in PA12 takes an estimated 0.5 to 1 N m. That is about what a small slot
  takes before the blade cams out. Nobody has tried it (UNCONFIRMED). A torn slot would leave a plunger half-way in a
  blind hole.
- With finding 1's through hole a stuck plunger can be pushed out from below. Guide: "turn steadily; if it stalls, back
  out a turn, then go on". If the first slot tears: hole dia 3.5 (est.).

### 9. MINOR: the underside of the upper lid is what the cook looks at every filter change

- Upside down (`jh_upper_from_below.png`), four bright stainless socket heads sit in black 7 mm holes, and three plain
  bosses with steel ends stand 6 mm proud. Brief 10.18 item 1 and the lead's Q5 allow this.
- **Change (free):** 0.3 x 45 degree chamfers on the pocket mouths and the boss ends, so that they read as designed.

### 10. MINOR: the split line across each column in the exhaust seam

- The drum top's column (dia 8.4) meets the stub's cone at z 17.0. Print (±0.15 to 0.3) and location (±0.2) can leave a
  step of 0.2 to 0.3 mm at the join. It sits in the seam, which is the one place the founder now looks for the nuts.
- **Change:** a 0.3 x 45 degree chamfer on both columns' edges at z 17.0. The join becomes a deliberate fine V-line that
  hides any step. It does not touch the clamp (the insert face and the sleeve face stay flat).

### 11. MINOR: heat-set inserts, home soldering iron

**What I walked through.**
- **Order and access:** inserts go into M-T01 first, while it is a bare print: four into the columns with the part upside
  down, four into the collar's lobes from above (head package). Straight down both times; nothing is in the 1/4 in tip's
  way. The spanner's plate sets them flush; "a screw must turn in by hand" catches a crooked one.
- **Gaps.**
  - There is no part to practise on: the hole size is UNCONFIRMED (U4) and the only holes are in the expensive drum top.
    **Add a test block** to the JLC3DP order: 15 x 15 x 9 mm, PA12, with two holes dia 4.0 x 5.0 and one dia 3.3 x 4.7
    (the head's M2). Cost about 1 USD (est.).
  - **A crooked insert:** heat it, thread a screw in, pull it out hot, let it cool, set it again straight (in the guide).
    A re-set insert still works here: the clamp presses it onto the sleeve, and at 0.5 N m the face friction (about
    0.3 N m, est.) stops it spinning even if its knurl is weak.

### 12. MINOR: step D5 can be done wrong without being noticed

**The mistake.** A sleeve put in flange-up still enters. Then three things go wrong:
- the screw head stands about 2.6 mm out of the pocket (est.);
- the clamp runs through the nylon floor;
- only about 1.6 mm of the screw's thread reaches the insert.

**Change:** one check in D5 before the RTV cures: "lay the ruler across each pocket: it must not touch the screw head".
Squeezed-out RTV in the 7 mm hole is cleaned with a cotton bud.

### 13. MINOR: two texts disagree, and the definition's pictures mislead

- **Cleaning.** The definition (13.2) says "upper lid: wipe only, never in water", while the lead's Q5 answer says "wiped
  and rinsed". For the cook it must be one rule: **wipe only** (the fan and the boards are inside). The claws are open
  pockets that drain when the lid is upside down. With finding 1 there is no vent hole and no closed cavity.
- **Pictures.** In the definition's `inlet_view_*.png`, the grey band under the drum is mostly G2 seen through the glass,
  drawn pale. Re-render with `part_style` colours (G2 is `SIL_ON_BLACK`) and fill in PICTURES_BLOCK before the founder
  sees them.

### 14. MINOR (for the lead): knocking the head on a shelf

- Carried at 0.3 to 0.5 m/s and stopped within about 1 mm, the head takes about 60 to 175 N (est.). That is 2.8 to
  7.9 N m about the joint.
- The joint takes it (one down-stop about 110 N on steel, feet about 4 MPa). The drum top's skin at the neck's foot
  might not: 9 to 10 MPa at 50 N after the R3.5 change, so its limit is near 60 to 70 N (est.). Ask for a knock case.

---

## 3. Walk-throughs, first person (what my hand does / what can go wrong / what the design does)

| Situation | Hand | Can go wrong | Design |
|---|---|---|---|
| Fitting without looking | Set the lid on the hub, turn right until it drops, turn on to the click | Bumps and partial drops (finding 6) | One level drop, then the click and a hard stop. Index triangle proposed |
| Greasy hands | The same, slipping on the cup | Partial turn: the feet are under the lugs after 2 to 4 degrees, so the lid already carries | Click to confirm; finding 7 |
| Wrong angle, pressing down hard | I push it down off the openings | It rides on the lug tops; nothing enters a wrong place (keying 28 to 32 only) | Good. A 300 N lean goes onto the steel stop (rigid setting) or the ring beam: no damage |
| Twisting past the stop | 5 N m with two hands | Webs 7.6 MPa (one alone) | The rail's end (1.2 mm of radial overlap with the lug) is a second, smaller stop behind each web. Good |
| Twisting off hot | Rim in a cloth, head turned | Lid turns on the pan instead | Finding 7: lift it off first |
| Carrying by the head, tipped | The lower lid hangs from the joint | 0.33 / 0.47 / 0.66 N m at 30 / 45 / 90 degrees (lower lid's centre of mass about 48 mm under the joint, est.) | Rigid setting: no shift. Flush setting: 0.56 N m holds up to about 55 to 60 degrees, then clunks 0.2 to 0.4 mm. Hence 10.28 is right |
| Knocking the head on a shelf | - | Neck foot, not the joint | Finding 14 |
| The lower lid's STEP alone | I orbit it | "Tabs" from the side | Finding 4 |
| Looking through the gap, all heights | Crouch, stand, hold the lid high | 0 to 12 degrees: an even dark band. 20 degrees and up: glass only. From below, through the glass: hub, G1, nut and G2 rings, as on any glass lid (`jh_inlet_m15.png`) | Good, except the slit (finding 3) |
| Cleaning the hub | Brush and water | The slit holds water (finding 3); the relief under each lug is open, so a brush reaches | Finding 3 |
| Cleaning the drum's inlet | Upper lid upside down, cloth and cotton bud | Grease in the column pockets round the heads | Open, flat, reachable; wipe only |
| Inserts with the iron | Finding 11 | Crooked insert, no test piece | Test block, re-set method |
| Every screw with its key | 2.5 mm key straight up into each column pocket; flat blade on the plungers | - | Clear (J21). The plungers need finding 1 to be reachable for setting |

## 4. Setting the down-stop: the procedure in words (for the closing revision; assumes finding 1)

1. Before the drum top goes on, screw each plunger in from above, ball first, until its ball end is level with the boss's
   lower face. Check from below with the screwdriver's blade laid across the boss.
2. Put the lower drum alone onto the lower lid's hub. Turn it to the click.
3. Hold the drum's edge over one plunger and try to rock it: press that edge down, lift the opposite edge. You feel a
   small knock (about 0.4 mm).
4. Turn that plunger a quarter turn clockwise seen from above (the screw goes down). Feel again. Repeat until no knock
   can be felt and turning the drum off and on is clearly stiffer. Then turn it back an eighth of a turn: the slot moves
   from "12 o'clock" to "half past one".
5. Do the same at the other two plungers. Twist the drum off and on three times: click, firm stop, no knock.
6. Put a dot of paint across each plunger's end and the boss, so that any movement shows.
7. **How it is kept:** the thread the plunger cut in the nylon grips it like a nylon lock nut. After the first two
   cooks, try step 3 again. If there is a knock, the drum top comes off (four screws) and that plunger gets a sixteenth
   of a turn.

## 5. Cost and part count

- **New pieces against r3:** 3 plungers and 1 slip ring; inserts replace nuts (cents, shared pack); sleeves stay turned.
- **Extra cost for P1** (est.): plungers 3 x 3 to 6 USD (price UNCONFIRMED), slip ring (3 MJF prints) about 3 USD, hub
  from dia 120 bar with the milled flange between the blocks +5 to 15 USD: about **+20 to 30 USD per lid**. That is above the founder's "+10 USD for quality" figure, but it is quality spending,
  and "shouldn't cost extra" was said of the light ring, not the joint.
- **Every new piece is needed:** the plungers are spring, click and (rigid) down-stop; the slip ring takes the sponge's
  friction off the turn.
- **Left only to hide something:** the base ring's lip (finding 3). Findings 1, 4, 6, 9 and 10 add no part. Finding 3
  changes G1's colour and size, and finding 11 adds a test block.

## 6. The lead's notes A1 to A6, from this lens

| Note | Answer |
|---|---|
| A1 rocking, down-stop | The plunger body as the stop works if it can be turned with the drum locked: finding 1. It couples the stop to the ball: finding 2 fixes the geometry |
| A2 plunger force | 4 to 10 N per plunger used throughout. Add "which end is the drive" to the page check |
| A3 what the ball runs on | Rigid setting: the ball meets the ramp's edge and rubs the flange; finding 2 |
| A4 plunger thread | Straight in the nylon (ruled). Finding 8 for the hand. A through hole lets a stuck one be pushed out |
| A5 the lower lid alone | Finding 4, with radii and numbers |
| A6 cleaning, powder | Claws drain upside down. The vent hole goes with finding 1. The real trap is the hub's slit (finding 3) |

## 7. Good: do not change in later corrections

- **Feet 2.0 mm above the skirt's edge.** Nothing of the joint shows through the gap; confirmed at 0, 6 and 12 degrees.
- **The key block, 26 degrees, with rails closing every other arc.** Lowered level, the lid can only go in one way, and
  the hub spanner fits one way too.
- **The drum seated upward on the lugs.** Lifting by the head closes the seat instead of opening it.
- **The full-height stop webs, with the rail's end as a second, smaller stop.** 5 N m does not pass.
- **Columns as plain round shapes, the insert in the joint face, the clamp steel on brass.** The screws are reachable
  straight up with one 2.5 mm key.
- **The bevelled base ring** in place of a raised bead, which kept the flow sections.
- **The hub spanner** bears on the posts' full 2.0 mm.
- **The open claws:** no closed cavity, no trapped powder.
