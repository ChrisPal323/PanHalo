# Round r4: the lead's notes on the three design definitions (30 November 2026)

These are points the lead wants examined by the reviewers and decided, with numbers, in each definition's closing
revision. They are not rulings (rulings are in `proto/PROTO_BRIEF.md` 10.15 onward); where the definition already
answers a point well, the closing revision says so in one line.

## A. Joint (R4_joint.md): twist-lock, inlet, columns

1. **Rocking in both directions.** With the drum pushed up against the lugs by spring plungers, the joint is hard in one
   direction only. A sideways push on the head tips the drum about the line through two claws; at the third claw the
   drum moves DOWN against a plunger's spring until something hard stops it. Brief 10.17 item 2 wants no play that can
   be felt. So the joint needs a hard stop downward as well, within about 0.15 mm of the locked position, and that
   clearance must not depend on a printed size (MJF is plus or minus 0.3). One way to examine: the threaded plunger's
   steel body is the adjustable down-stop, set once at assembly (turned in until the drum cannot be rocked, then backed
   off an eighth of a turn, which is 0.09 mm on an M4 x 0.7 thread), held by its thread's friction in the nylon or a
   locking patch. Decide between this and any better way; state the rock that is left at the head's top, in mm, for a
   50 N sideways push.
2. **The plunger's real force.** R13 read one McMaster row for the M4 ball-nose plunger 85015A46 as "0.8, 2.5, 0.9, 2.3"
   without labels and guessed 40 N. The more likely reading is travel 0.8 mm, ball 2.5 mm, 0.9 lbf at the start and
   2.3 lbf pressed in (about 4 N and 10 N), which is also what the common tables for M4 ball plungers give (est.,
   UNCONFIRMED). Three of those give 12 to 30 N, not 25 N or more at every tolerance. Design with 4 to 10 N per M4
   plunger unless a page proves otherwise; take a larger plunger, a heavier spring grade or more of them if the preload
   needs it, and show where its body goes (an M5 or M6 body is 12 to 14 mm long). The shared web-search allowance is
   used up: mark the plunger's data UNCONFIRMED and put "open the page and read force, travel and length" into the
   checks before ordering. The preload figure of 10.17 item 2 may be lowered by the closing revision if both
   directions are hard: what counts is no rattle when the lid is shaken and no play that a hand can feel.
3. **What the ball runs on.** A steel ball under 4 to 10 N on anodised aluminium is fine. Check the dimple's depth
   against the ball's travel (the ball must not bottom), the click torque that results, and that the ball cannot fall
   into the lug's edge on the way in.
4. **Threaded plungers in nylon.** How is the plunger held: an M4 heat-set insert (none is in the catalogue: name the
   part and its hole), a printed and tapped hole, or a press fit? It must survive a few adjustments and 110 C.
5. **The view from the lower lid alone.** The founder looked at the lower lid's STEP and saw "tabs" that would break.
   Three blocks with lugs must read as part of the hub's base ring, not as new tabs: blend them into the ring with
   generous radii, and show the picture.
6. **Cleaning.** The claws are closed pockets on the fresh-air side: can grease and water get out of them (drain when
   the upper lid is rinsed or wiped), and is there any closed cavity that holds printing powder?

## B. Head (R4_head.md): closure, button, lit chamfer, USB port

1. **The light: where the dark points are.** The six LEDs of a group stand at an even 12 degree pitch (7.6 mm at
   r 36.1): white, amber, white, white, red, white. With white only, the gaps are at the amber and the red LED: 15 mm
   between white LEDs there, 7.6 mm in the middle. A simple estimate for a white-walled mixing channel about 1.5 mm
   high and 5 mm wide gives a decay length of the glow of roughly 3 to 4.5 mm along the ring (est.), which would show
   about 3 to 1 between the brightest and the darkest place of a lit segment. Points to examine, with a small Monte
   Carlo: (a) the board's solder mask is black and swallows the light: a white floor (a film or a thin printed mask
   with windows for the LEDs) is probably needed and is cheap; (b) the roof and walls as white as the chosen material
   allows, or lined with the aluminium foil tape already on the purchase list; (c) **grading the window**: make the
   translucent chamfer wall thicker in front of each white LED and thinner at the amber and red positions, so that the
   transmission evens out what the chamber does not (a 3 to 1 grading is within reach of 0.6 to 1.6 mm of white
   nylon or resin, est.); (d) no direct line from any LED to the eye through the window. State the evenness reached
   (the ruling asks about 2 to 1), the brightness in daylight at the board's LED currents (2.5 mA per white LED at the
   10 mA port setting; the driver can give more), and what amber and red look like through the same window.
2. **The closure carries the twist of the drum's lock.** The hand that locks and unlocks the drum holds the cap. So the
   cap's own lock must hold 5 N m in both directions without the latch creeping at 60 C, and the cap must not start to
   open when the drum is unlocked. Say which way each turns and why; give the latch's shear area and stress.
3. **Squeeze and lift.** Fingers squeeze the cup and lift 1.4 kg with a shock. The lugs' overlap must survive the cup
   going oval under a 30 N pinch (state the ovalisation of a 1.5 mm nylon wall of 80 mm diameter at 60 C).
4. **The button in a drawer and under water.** Recess and guard ridge against a flat object and against the corner of
   another utensil (a 10 mm ball and a 3 mm rod as test bodies); the gap round the button must not let water from a
   rinse reach the board (a labyrinth or a membrane), since the head will be wiped with a wet cloth.
5. **The USB port from every angle**, including from above through the joint between the shroud's two halves, and with
   a torch: only black plastic and the socket's mouth.
6. **The halo ring unlit.** A white ring on a black head is a strong feature: make it deliberate and even all round
   (also at the back over the USB port, where no LEDs are), or make the unlit parts black. Decide and show both.
7. **Cost.** The ring replaces three light arcs; the button replaces a larger cap; the four black M2 screws and four
   nuts go. State the head's cost against r3 (est.).

8. **Heights on the board's top face (brief 10.26 item 3, found by the board models' check):** inductor L1 is 1.20 mm
   tall at (x -10.5, y 22.7) and touched the r3 cap; SW1 1.50; LEDs up to 1.10; small transistors and U3 up to 1.10.
   The cap, the ring, the button's flexure and the light chamber's floor must clear each by 0.3 mm or more, also while
   the cap turns. The coloured board model (`proto/cad/p1/boards.py` with `board_models.py`, every part as its own
   sub-shape) is now in the repository: test against it.
9. **The USB-C socket's shell** is 8.94 x 3.26 mm at its mouth; the board model's four "legs" beside it were drawn
   0.3 mm too wide and are being corrected: design the shroud to the shell.

## C. Lid (R4_rim.md, R4_cartridge.md)

1. **Rim bosses.** A boss of 4.8 mm with an M3 thread has a wall of 0.9 mm. Show the thread's stripping strength and
   the boss's tension and bending strength against the clamp force and against a lid dropped on its rim; use a larger
   boss if the channel between the walls allows it. Blind tapping 6.5 mm deep in a 7 mm boss: is that a normal job for
   the machining shop (bottoming tap or thread mill), and what does the drawing say?
2. **Opening the rim later.** Peeling the bonded pan silicone destroys it; one spare ring must be in the sheet that is
   bought (check the sheet size) and the guide must say so.
3. **The cartridge's carbon.** One unit must hold pack and carbon (10.16 item 4) although the carbon sits up in the
   chimney and the pack lies flat below it. Show how the unit is handled as one piece, how it is kept from being
   fitted without its carbon, and how the first-build carbon (scissor-cut pad discs, 10.24 item 3) and the upgrade
   (a honeycomb disc) both fit the same cup.
4. **The cook's hands.** Lifting the cartridge out of an upturned greasy lid: where do the fingers hold it (a tab or a
   finger hole), and does it come out without tipping carbon dust or pleat-pack fluff onto the lid?
