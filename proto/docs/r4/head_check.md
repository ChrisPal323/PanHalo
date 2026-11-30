# Round r4, package "head": independent check of the model (V-head, 30 November 2026)

**What was checked.** The head as committed in `72c405c` (`proto/cad/p1/puck_head.py`, `params_r4_head.py`,
`r4_checks_head.py`), built with its neighbours (`boards`, `puck_top`, `harness`, `puck_fan`), against the founder's
notes (HANDOFF section 1), brief 10.15 to 10.38 and the closed definitions `R4_head.md` and `R4_head_light_port.md`
(revision B). I did not design or model the head. I did not trust the hand-over or its check rows: every number below
was measured by my own scripts on the built solids (cached as BREP from one build) or on the STEP files.

**Note on timing.** The lead's rulings 10.38 (bolt release through the cap's side wall, a perforated floor sheet for
the plate's pads, front segment accepted, radii and segment retention to be drawn, missing rows) came in while I
worked. The model I checked is the one before those corrections. Where 10.38 already rules a finding, I say so; where
the ruled fix itself has a problem, I say that too (finding F2).

Scripts, results and pictures: `proto/docs/r4/check/head/` (`vh_build.py` builds and caches; `vh_measure.py`,
`vh_walls.py`, `vh_sweep.py`, `vh_rays.py`, `vh_rays_board.py`, `vh_slide.py`, `vh_base_bend.py`, `vh_pictures.py`;
results in the `.txt` file of the same name; `vh_measure_part1.txt` holds the overlaps and the closure per key;
`vh_sweep_part1.txt` the first lowering steps; pictures in `png/`). Frame: lid frame, mm, angles counter-clockwise from
+x seen from above, +y = USB side, -y = cook. "(est.)" = estimate; "UNCONFIRMED" = nobody has checked it on a part.

## 1. Founder's notes and rulings: met or not

| Note / ruling | Verdict | Evidence |
|---|---|---|
| Smaller top button (founder) | **met** in size | Face dia 12.0 (was a cap dia 47.4), seen disc dia 24.8, face 0.50 under the head's top (measured: button to SW1 0.150, face z 54.10). Picture `vh_01_above_cook.png`, `vh_16_sec_button.png` |
| Button "feels good", "cannot wobble" (founder, 10.19 item 2) | **partly** | Soft sealed TPU insert, no gap round it (button to cap 0.000, touching on the cone). But the face's edge ring r 4.5 to 6.0 is only **0.30 thick** (F5): that is the hinge the face tilts on. Feel and tilt are UNCONFIRMED until the home-print gate (R4_head 5) |
| Button cannot be pressed in a drawer (founder) | **partly** | 0.5 dish: a flat object bridges it; a 10 mm ball reaches the face. The 0.6 s hold, stuck-button rule and 45 min auto-off are firmware rules (not checkable here) |
| Button cannot fall out (10.19 item 2) | **not met** | The cap's three snap lips lie wholly outside the button (F6, `vh_17_sec_button_edge.png`); only a 0.1 press on a cone that opens upward holds it |
| Lit 45 degree chamfer like the V2 review (founder, 10.19 item 3, 10.35) | **met in geometry**, evenness est. | Three white segments on the chamfer, slot 2.0 wide, +-35 deg at 0, 180, 270 deg; back dark (`vh_01`, `vh_02`, `vh_03`). Segment to slot 0.021, to tray 0.300. Evenness 1.9 to 1 (sides) and 2.9 to 1 (front) are the modeller's Monte Carlo estimates (not re-run here); front accepted in 10.38 item 3 |
| No visible bolt heads, no fastener seen from any side (founder, 10.18 item 1) | **met** as far as checked | No screw, insert or nut in any outside view (`vh_01` to `vh_05`, `vh_21`); the open-port ray test met no fastener (0 of 89 700 lines). The general ray test from every fastener's surface (HEAD-M23) was started but not finished (machine load); not proven by rays |
| Exact bolts in the STEP (founder, 10.18 item 4) | **met** | Collar: 4 x 91292A112 + 93475A210 into 94459A130 (puck_top); posts: 4 x 94459A120; tray: 4 x 92125A052; all solids from `bought/fasteners.py`, part numbers in the titles |
| USB port shows nothing of the board when the plug is out (founder, 10.19 item 4, LP-16) | **not met** (small) | Ray test, 25 directions, 0.2 mm grid (89 700 lines, 72 795 of them reach the opening): 4 reach the **ESP32 module U1, 60 mm deep inside the head, looking straight in**, 108 reach the white board (0.15 %); of these 14 meet the board's edge outside the 8 mm marker strip (LP-16 asks 0.1 % and only the two slits) (F3) |
| Head reads as one solid black unit (10.14, 10.19 item 1) | **partly** | Yes from above and the sides; the grip grooves sit in five separate patches (F12); light-grey glimpses in the shadow line at 0 and 180 deg in `vh_02`, `vh_03` (F13) |
| Height 127.6 nominal, worst <= 133.0 with the design glass (10.15) | **met** by the definition's stack; model's own calculator stale | Cap top z 54.60 = 127.60. `python3 params.py`: 127.60 nominal, 133.226 worst (r3 stack), 132.50 with 3.0 to 3.2 glass; the r4 head stack (select-fit tray +0.3) gives 132.80 (R4_head 2): params.py does not compute it (F15) |
| Structure: walls at the process minimum, no thin load-carrying nylon (10.15) | **not met** in places | Walls under MJF's 1.0: brow flake 0.05 (F4), foot's outer land 0.40 (F7), snap lips 0.48, cover flange 0.23 (TPU) (section 3 of this report and F8) |
| Cap lock: hooked overlap 1.15, cone 20 deg, skin 0.8 (10.31 item 1) | **met** | Measured on all four keys: overlap **1.146 to 1.147**, cone **20.0 deg** (drop 0.381 over 1.05 mm), skin **0.798**, key-to-lip gap 0.022 to 0.025 across the whole key width |
| Bolt is the first hard stop both ways, keys 0.3 mm later (10.35, HEAD-M34) | **met** | Bolt flank gaps 0.150 / 0.150; keys reached after 0.45 to 0.6 deg (overlap 4.3 mm3 at 0.6 deg) |
| Bolt released by the hex key (10.35 item 6) | **not met** (ruled 10.38 item 1) | Rods dia 1.3 and 1.5 pushed up at r 37.00 to 37.35 all stop at **z 38.92 on the bolt's flat underside**: they lift it, never push it in (F1) |
| 5 N m on the bolt (10.19 item 1, 10.35 item 1) | **met as ruled** | Engaged flank **11.95 mm2** on the solids: 10.9 MPa nominal, about 14 MPa at the worst prints (12 MPa shock rule; 30 MPa yield; 17.2 accepted in 10.35) |
| Lift 45 N on the foot / through the cap (10.17, 10.31) | **met** (est.) | Foot 2.00 thick inside r 38.5, 1.50 under the groove, **1.36** where the groove meets the edge round (r 39.5): 3.2 MPa (est.). Base floor in bending to the screws: 4.7 MPa at the worst chord (x 18, 22.5 N per hand at r 39.4) (`vh_base_bend.txt`). Lip bearing 1.2 MPa on four keys |
| 50 N sideways on the head; 0.10 mm at the head's top up to 13 N (10.17, 10.33) | **not met** at the cap | The locked cap has about 0.3 mm of free sideways play to the rim wall (R4_head 3.7, risk 11, accepted with rev B); 10.33's figure is taken at the head's top (F9) |
| Plate rests on pads; 30 N press leaves 0.1 mm (10.31 item 5) | **not met** (ruled 10.38 item 2) | No pads drawn: the plate rests on nothing in the model; cap pressed down 0.2 meets the tray |
| No trapped nuts, inserts set with an iron (10.18 item 3) | **met** | Iron path over every M3 insert on the bare drum top and every M2 insert on the bare base: 0 overlap (section 4) |
| Head opened only to change the pack; cook never needs a tool (10.35) | **not met** until F1/F2 are done | See F1, F2 |

## 2. Findings

Classes: BLOCKER = does not work, breaks, or breaks a ruling; MAJOR = must be fixed before ordering; MINOR.

**F1 BLOCKER (ruled in 10.38 item 1; confirmed). The cap cannot be opened, so the pack cannot be changed.** On the
solids: a dia 1.3 or 1.5 rod pushed up through the dia 2.0 hole in the foot (at r 37.00, and at the hole's outer side
r 37.25 to 37.35) stops at z 38.92 on the release tab's flat underside (r 36.0 to 37.0); the tab's 45 deg face
(r 37.0 to 37.45) is never reached first, and the bolt can only rise 0.1 mm to the guide's roof. Row HEAD-M12c agrees.
Fix: as ruled in 10.38 item 1 (pinhole through the cap's wall), with F2.

**F2 MAJOR (the ruled fix as written has no margin).** 10.38 item 1 asks (a) the rod to bring the bolt's tip 0.3 mm
inside the latch pad's face (tip at r 37.40) and (b) the cap to turn open with the rod in place, 0 overlap. On the
solids the bolt guide's outer face is at **r 37.398** over 168 to 192 deg, exactly where the rod's tip sweeps when the
cap turns clockwise from 180 to 168 deg. Rod dia 1.5 at z 44.6 with its tip at r 37.40: smallest distance to the
guide **0.000** over the turn (it rubs); with its tip at r 37.55: 0.150 clear, but then the bolt's tip is only 0.15
inside the pad face. Fix: cut the guide's outer face back to **r 36.90 from 165 to 181 deg, z 43.0 to 46.5** (the
bolt's pocket stays 5.3 wide; the guide keeps r 33.4 to 36.9 there); then rod tip r 37.40 leaves 0.50 to the guide
and 0.30 to the pad. Also: the spring tongue is modelled with **no preload** (its outer face r 33.00 = the bolt's
inner end; the definition asks 0.4 mm, 0.3 N with the bolt out), so the last 0.4 mm of the bolt's snap into the slot
has no push: draw the free tongue at r 33.40 (or the bolt's inner end at r 32.60). Row: bolt fully out under the
tongue's force with the guide's friction 0.3 (est.).

**F3 MAJOR (founder's USB note). Lines through the open port reach the ESP32 module and the bare board edge.** Ray
test on the solids (`vh_rays.txt`, `vh_rays_board.txt`): 89 700 lines from 25 directions over the opening; first thing
met: cap 37 507, base (shroud) 22 621, socket J4 9 639, the bare board 108, **U1 (ESP32-C3 module) 4**, drum top 28. The 4 U1
lines are level and straight on, at x -4.60, z 50.70: they enter the 0.15 mm slit beside the socket's shell, pass over
the shroud's cheeks and back web (their tops z 50.50, the board's underside z 50.90) and run 60 mm under the board to
U1 (hit at y -21.9). 14 lines meet the board's edge at x 4.0 to 4.61, outside the 8 mm strip the founder blackens.
About 90 lines meet the board's underside within 4.6 mm of the socket, at y 33.3 to 37.15 (inside the marker strip; part
of them in the 0.1 mm wedge over the shell's rounded top corners that a marker cannot reach). Fix: (a) cheeks, shelf
and back web up to **z 50.80** (0.10 under the board, which sits on the posts), and two back fins x +-4.40 to +-4.62,
y 28.0 to 29.3, z 47.44 to 50.80 (behind the slid-forward socket's rear at y 29.4), so a line in a side slit ends on
black nylon; (b) marker strip on the board's edge **10 mm wide** (x -5.0 to 5.0); (c) re-run `vh_rays.py` part A:
nothing but cap, shroud, socket and the marked strips.

**F4 MAJOR. A 0.05 mm flake on the shroud's brow (base M-G01).** Wall test: **0.050 mm** at r 37.50, 86.8 and 93.2
deg, z 51.05 to 51.15 (`vh_walls.txt`; section `vh_19_sec_brow_x2.png`). Cause: the brow's 45 deg lead-in is cut by a
prism whose back face is the plane y 37.44, while the band's back face is the cylinder r 37.45; between them a
feather is left (0 at x 0, 0.05 at x +-2.1, up to about 0.28 at x +-4.6) under the lead-in. It cannot be printed
cleanly, breaks off, and lies on the face the board slides against. Fix: make the lead-in cutter's back face the
cylinder r 37.40 (or start the prism at y 37.0) so the whole corner goes; re-run the wall test (smallest wall of the
band 0.75 as ruled).

**F5 MAJOR (founder's "wobble"). The button's face edge is 0.30 thick.** The revolved section (definition R4_head 5,
copied exactly) has the face at z 54.10 from r 0 to 6.0 and the ring's underside at z 53.80 from r 4.5: from r 4.5 to
6.0 the TPU is **0.30 thick** (wall test 0.300 all round at r 5.2 to 5.96), thinner than the 0.45 ring that the
stiffness (0.5 N/mm) and the tilt were worked out for. That band is the hinge. Fix: stiff centre out to **r 6.0**
(underside z 53.60 from r 1.5 to 6.0, i.e. 0.50 thick), ring 0.45 from r 6.0 to 11.5. Q2 (r 5.21) and Q6 (r 5.92),
tops z 53.0 (1.1 tall worst): 0.60 before travel, 0.10 to 0.30 after the 0.30 to 0.50 travel. Re-run HEAD-M17.

**F6 MAJOR. Nothing holds the button in.** The three snap lips under the plate (r 11.6 to 12.1, z 53.2 to 53.6, as
in r3) lie outside the button's lowest outer edge (r 11.6 at z 53.6): they touch it only at a corner
(`vh_17_sec_button_edge.png`). The cone opens upward, so a pull (a sticky cloth, a fingernail) lifts the insert out;
the brief asks "cannot fall out". The lips are also 0.48 thick (MJF minimum 1.0) and serve no part: they are an r3
leftover. Fix: delete the lips; give the TPU insert a retaining flange under the plate, r 11.5 to 12.3, 0.4 thick
(z 53.2 to 53.6), that snaps through the r 11.6 hole (TPU strain about 7 %, est.); check it against the tray's new
pads (10.38 item 2) with 0.3 mm; row: button pulled up 0.3 overlaps the cap.

**F7 MAJOR (process rule 10.15). The foot's outer land beside the capillary groove is 0.40 wide.** Groove r 38.7 to
39.6, 0.5 deep; the land outside it is r 39.6 to 40.0 = **0.40** x 0.5 high, all round (wall test 0.365 at r 39.97,
z 38.17), under MJF's 1.0. It is the visible lower lip of the shadow line and the edge the fingers lift on.
Fix: groove **r 38.6 to 39.0** (0.4 wide, 0.5 deep, still under the cap's wall r 38.5 to 40.0), leaving a 1.0 land;
foot under the groove 1.5 as before.

**F8 MINOR. USB cover's anchor flange thins to 0.23.** The flange is a flat plate cut by a cylinder r 38.99: at its
ends (x +-4.06) it is 0.23 thick (wall test), too thin for a 0.4 mm nozzle; the 0.36 at x +-2.5 is the strap's
corner. Fix: make the flange an arc, r 38.52 to 38.97 (0.45 constant).

**F9 MAJOR (lead to rule). The locked cap shifts about 0.3 mm sideways under a light push.** By construction the
cap's bore (r 38.5) is 0.30 from the rim wall (r 38.2) and the pads (r 37.7) 0.30 from the cut-backs (r 37.4) (not
measured all round: row HEAD-M09 is missing and my all-round probe was stopped for time) (R4_head 3.7: "a push larger than the preload's
grip moves the cap up to 0.3 mm"); the preload is 0 to 10 N (select fit), friction 0.2 to 0.36, so 0 to 3.6 N moves
it. 10.33 limits the head's top to 0.10 mm up to 13 N (written for the joint, but measured at the head's top).
Fix proposed: four crush ribs on the rim wall at 45, 135, 225, 315 deg (1.0 wide, z 39.5 to 44.0, 0.40 proud: 0.10
interference nominal, shaved by the first fitting; class R of `fits.py`), which also centre the cap. Or the lead
accepts the 0.3 mm in writing as part of the 10.33 figure.

**F10 MAJOR (ruled 10.38 item 2). The plate rests on nothing.** No pads drawn: HEAD-M14 and 10.31 item 5 (30 N press,
0.1 mm left) cannot be checked; the cap lowered 0.2 meets the tray's clipped walls. Fix as ruled.

**F11 MINOR. Shared-file gaps found on the way.** (a) `fits.PROCESS` has no FDM_TPU or FDM_PETG: the process-rule
check cannot run on the button, tray, segments and cover; integration adds them (home FDM, 0.4 nozzle: walls 0.8 or
more, 0.4 only as two-layer floors). (b) The supply wire "+" overlaps the shroud's cheek by 0.289 mm3 (ruled 10.38
item 6). (c) Cover to cap overlap 0.038 mm3 at the anchor recess (a contact; make the flange 0.02 thinner).

**F12 MINOR (looks). The grip grooves sit in five patches.** Grooves (0.25 deep, every 3 deg) are left out over the
four pockets, the bolt slot and the port, so they appear as separate clusters of 3 to 10 lines with plain stretches
between (`vh_01`, `vh_02`, `vh_03`, `vh_21_grip_close.png`); from the cook's side it reads as irregular. Proposal:
one even ribbed band all round above the pockets' roofs, z 50.0 to 52.0 (the wall is whole there), broken only over
the port (76 to 113 deg). The lead or founder chooses (10.35 item 8 left the choice to the model).

**F13 MINOR (looks; confirmed). A light-grey strip shows in the shadow line at the pack end.** At 0 deg the rim wall
is open (-33 to +33 deg); looking level into the 0.5 mm shadow line (z 38.5 to 39.0) one sees the edge of the silicone
ring BP-57 (z 38.5 to 39.0, r 36.2), about 6 mm wide, light grey in the model (`vh_22_shadow_0deg.png`; at 180 deg
the bolt's guide fills the line: `vh_23_shadow_180deg.png`). Fix: a black skirt on the base, r 37.2 to 38.2, z 38.5 to
39.3, over -33 to +33 deg (0.26 under the pack's lowest corner at z 39.56), or the silicone bought black (purchase
line) and the model coloured to match.

**F14 MINOR. Check rows that do not measure what they say** (`r4_checks_head.py`). HEAD-M06 (overlap) and HEAD-M28
(foot) are hard-coded `ok`; HEAD-M03a counts the keys (wrong window) and HEAD-M11 moves the bolt 0.05 (both ruled
10.38 item 5); HEAD-M05 compares the button's designed 0.15 over SW1 with the 0.28 limit for other parts (exclude
SW1 from "parts"); HEAD-M10 tries only 180 deg; HEAD-M22 assumes the hole bottom at z 32.0 instead of measuring it;
HEAD-M04 turns in 2 deg steps; LP-13 reports only the smallest gap (0.05 above), not sides and below; no rows for
walls, the snap lips, the brow lead-in or the open-port rays. Every finding above should get its row.

**F15 MINOR. `params.py` height model is r3.** It prints worst 133.226 and "button cap 127.40"; the r4 head stack
(R4_head 2: 132.80 with the design glass; button face 127.10) is not in it. Integration engineer.

## 3. Verified as correct (with numbers)

- **Build and STEP round trip:** all modules built (38 parts, 71 s). `python3 review/r4_tools.py roundtrip puck_head`:
  16 parts, **0 FAILED**, every volume back within 0.01 mm3 (`check/head/roundtrip_head.log`). M-T01 and BP-70
  (`--pn M-T01,BP-70` of puck_top): **0 FAILED**; M-T01 reads back 15.3 mm3 (0.05 %) smaller, within the 0.2 % rule
  (also seen by the joint check). Every made head part is one valid solid (window segments: three identical pieces).
- **Static overlaps** (`vh_measure_part1.txt`): every pair of the 16 head parts, the drum top, collar inserts and the
  four wire sets: none, except screws in inserts and inserts in their bosses (by design) and F11 (b), (c). Head parts
  against all 122 board bodies and the bare board: **0**.
- **Closure:** see table row "Cap lock". Shadow line **0.519** at r 39.8 all round (0.50 +-0.02 with the R0.3 edge).
  Bolt: slot 5.300 wide, bolt 5.000: flank gaps **0.150 / 0.150**; tip to slot floor **0.202**; skin outside the slot
  **0.798**; guide pocket gaps 0.150 / 0.150; bolt pushed in 1.6: tip r 37.400, latch pad face r 37.702 (0.30 clear),
  bolt to cap 0.324.
- **Sweep** (`vh_sweep_part1.txt`, `vh_sweep.txt`): the turning set (cap, button, three segments, cover) lowered from
  17 mm to 0 at -12 deg (12 steps) and turned home in 0.5 deg steps: overlap **0.000 mm3 at every step** run, against
  the base with the bolt pushed in, the bare board, the 329 board bodies near the path, the pack, the tray, the four
  wire sets, the drum top and the screws, down to and including the locked position (worst of the whole sweep: 0.0000
  for every neighbour). Not finished (machine shared by many jobs; stopped): the smallest distances along the sweep,
  the bolt-as-cam table, the measured sideways play and the one-way test at every angle (the code is in `vh_sweep.py`).
- **Board slide** (`vh_slide.txt`, LP-15): the board lowered from 6 mm to its seat 1.2 mm toward the cook and slid
  back in 0.1 mm steps: **0 overlap** with base, bolt, pack and inserts at every step; seated it rests on the posts
  (0.000), 0.600 from the bolt, 0.490 from the pack. Lowered straight down without the slide, the socket strikes the
  brow (0.57 to 1.04 mm3): the guide's slide step is essential, as the definition says.
- **Fits** (`vh_measure.txt` 5): button touching the cone (0.000, 0.0005 mm3: the defined press); button 0.150 to SW1,
  0.700 to every other part; segments 0.021 to their slots, 0.300 to the tray; tray 0.390 to the nearest top-face part
  (R117); cap 0.500 to L1, 0.600 to the LEDs, 0.447 to the bare board; base 0.050 to J4's shell, 0.298 to J3, 0.480 to
  J2 and U5; pack 0.470 to the base, 0.820 to the cap; the cap can be pressed 0.20 down before it lands on the tray's
  walls (no pads: F10).
- **Strength from the real sections** (section 1 rows; nylon at 60 to 70 C, limits 10.15): bolt flank 11.95 mm2,
  10.9 MPa at 5 N m (14 at the worst prints; ruled), 2.8 MPa at the drum's 1.3 N m; guide block 50.5 to 56.3 mm2 at
  every height (2.6 MPa in shear at 5 N m); lip bearing 1.2 MPa (four keys), 2.4 (two); foot 3.2 MPa at its thinnest
  (1.36); base floor 4.7 MPa at the worst chord.
- **Walls:** bolt 1.45 (MJF 1.0), segments 1.57, spreader plate 0.50 (its sheet), tray floor strips 0.40 (as defined;
  two layers), cap skin 0.80 over pockets and slot (ruled), cap lips at the entry channels 0.68 (the 0.8 skin with its
  R0.3 bottom edge).
- **Tool access:** soldering-iron path (dia 4.5 est.) over every M3 insert on the bare drum top and every M2 insert on
  the bare base: 0 overlap; the 2.5 key straight down onto every collar screw with only the base fitted: 0 overlap;
  the 1.3 key onto every tray screw with the cap off: 0 overlap with tray and parts.
- **Masses (model):** base 12.29 g (two ordered), cap 8.97, bolt 0.30, button 0.26, tray 0.53, segments 0.37 (three),
  cover 0.15, spreader plate 3.03; head parts with the pack and fasteners, without the board: 69.0 g.

## 4. Verdict

**Not acceptable yet; done after the listed corrections.** The closure itself is right on the solids (overlap 1.15,
20 deg cone, 0.8 skin, bolt first, 0 overlap over the whole drop and turn), the head is one black unit with no
fastener in sight, and every part survives the STEP round trip. But the head cannot be opened (F1, with the ruled
fix needing F2's 0.5 mm cut), the open USB port still lets a straight look reach the ESP32 module (F3), the base has
a 0.05 mm flake on the brow and a 0.4 mm land on the foot (F4, F7), and the button has a 0.30 hinge and nothing that
keeps it in (F5, F6). F9 and F10 need the lead's ruling or the 10.38 work. The minors can go with the integration.
