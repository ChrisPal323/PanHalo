# Round r4: the head. Lens review of strength, physics and tolerances (30 November 2026)

**What this is.** An independent check of the engineering numbers in `R4_head.md` (mechanics) and
`R4_head_light_port.md` (light and USB port), both written from `R4_head_baseline.md`. I did not write them. I
recomputed each number with my own scripts, written before I read the definitions' scripts' internals. Brief limits used:
10.15 (no load-carrying nylon cantilever under 2.0 mm; nylon 3 MPa long-term, 12 MPa in a shock at 110 C; root radii
0.5 or more; no wall under the process minimum), 10.19, 10.26 item 3, 10.28 (drum twist up to 1.0 N m at room
temperature, 1.3 N m dry at 100 C). Tolerances: MJF plus or minus 0.3 (fits.py, R1 6.1); home FDM plus or minus 0.1 (est.).

**Materials and their sources.** PA12 (MJF): E 1700 MPa, yield 48 MPa at 23 C (R1 1.2); at 60 to 70 C E 1000 MPa,
yield 30 MPa (est., as the definition); at 110 C about half the room-temperature strength (as the task states).
TPU 95A: E 26 to 70 MPa (the definition's range, UNCONFIRMED). PETG: glass transition 78 to 80 C, HDT about 70 C at
0.45 MPa (est., general data). Friction nylon on nylon 0.2 to 0.4 dry, about 0.1 greasy (est.). LED: KT-0603W 360 mcd
at 5 mA, 120 degrees (R8). Everything with "(est.)" is a calculation of mine; "UNCONFIRMED" = nobody has checked it.

**Scripts** (all in `proto/docs/r4/review/head_physics/`; outputs next to them):

| Script | What it does |
|---|---|
| `hp_geom.py` -> `hp_geom.txt` | Builds the r3 board model (122 parts), pack and base; measures the board, the USB socket, LEDs; mock cap wall moved by tolerances against the socket (OCC distance and overlap); the latch bar's real lever |
| `hp_calc.py` -> `hp_calc.txt` | Curved-bar analysis of the latch (unit-load method, bending plus axial); stop sharing; overlap scan over pinch and offset; vertical chains; button stack and force; plate edge; skin; height; heat; growth to 70 C |
| `hp_light_mc.py` -> `hp_light_mc.txt` | My own 3D Monte Carlo of one lit segment (diffuse and mirror reflection, Kubelka-Munk window), 7 cases, LED current sharing, amber, luminance |
| `hp_light_variants.py` -> `hp_light_variants.txt` | Stronger window grading in the same model |

## 1. In plain words

- **The latch does not work as drawn (BLOCKER).** Its spring bar is curved. When the drum is locked, the twist pushes
  the tooth along the circle, and the bar straightens and pulls the tooth out of its 1.5 mm slot. Only friction holds
  it: enough when dry, not when greasy. If the tooth slips, the cap turns to its open position and the next lift by the
  head pulls the cap off. Simple fix: a solid block on the base right behind the tooth takes the push.
- **One hard stop, not four, takes a hard twist.** Printing scatter means one of the four stops touches first. At 5 N m
  that stop sees 23 MPa (48 MPa at the worst overlap). Fix: taller keys.
- **Tolerances are larger than the definition counts** in three places: the up-down play of the cap (plus or minus
  0.45 mm likely, 0.8 worst: it rattles or will not close), the button's pre-travel (minus 0.27 to plus 0.57 likely:
  the click force runs from 2 to 10 N, and the button can be held down), and the USB socket's metal nose, which the
  turning cap can scrape.
- **The light:** my Monte Carlo gives about 3.3 to 1 along a lit segment (the definition: 2.5 to 1), and 4.2 to 1
  with the window as thick as its slot really allows. More facts make it worse: taller LEDs (5.7 to 1 at 1.1 mm) and
  four white LEDs sharing one current source (about 4 to 1 typical with the 1.2 mm window).
  The 2 to 1 target is not reached by the chosen design. Brightness about 160 cd/m2 at 2.5 mA (definition 200).
- **What holds:** the turn direction, the lift through the lips, the skin at nominal sizes, the pack temperature
  (53.4 to 53.7 C at Medium), the height (132.80 mm worst with the design glass), growth to 70 C, the inserts.

## 2. The numbers

| Quantity | Definition says | Recomputed | Limit | Verdict |
|---|---|---|---|---|
| Turn direction of the cap | CCW to lock; drum unlock presses the stops | Same; drum lock (CW) loads the latch every time | 10.19, LEAD_NOTES B2 | holds |
| Latch bar, 5 N m (push 130 N) | Tension 8.2 MPa; tooth shear 3.3 MPa | Curved bar: lever 9.85 mm (measured); 53 MPa if the slot holds the tooth, 306 MPa if not | 12 MPa shock; 30 MPa yield | **fails** (F1) |
| Latch, drum's own lock 1.0 / 1.3 N m | Bearing 1.6 MPa | 11 / 14 MPa if held; tooth leaves at 3.0 N push (0.12 N m) with no grip | 12 MPa | **fails** (F1) |
| Latch grip needed / available | "pulls the tooth deeper" | needs 0.38 x push radially; flank gives 0.40 dry (mu 0.3), 0.19 greasy | holds dry only | **fails** (F1) |
| Latch preload / ride / release | 0.5 / 2.3 / 2.5 N, 0.84 % | 0.5 / 2.5 / 2.7 N, 0.84 % (curved bar 1.30 N/mm at 23 C) | snap strain 3 % (R1) | holds |
| Latch creep at 60 C | 30 to 40 % relaxation | resting stress 1.6 MPa (0.16 % strain); preload to about 0.3 N; tooth stays (depth is geometric) | 3 MPa | holds |
| Latch bar thickness | 1.6, "in tension" | it bends: a load-carrying nylon cantilever | 2.0 mm (10.15) | **fails** (F1) |
| Hard stop, 5 N m | 5.7 MPa (4 share), 11.4 (2) | one stop carries first: 22.7 MPa; 47.5 at overlap 0.55 | 12 MPa; 30 MPa yield | **fails** (F2) |
| Hard stop, unlock at 1.3 N m | 0.9 MPa | 5.9 MPa (one stop); 12.4 at overlap 0.55 | 12 MPa | marginal |
| Hooked overlap key over lip | 1.15 nominal; 0.25 worst | 0.55 (radii +-0.15, cap in its 0.3 play); 0.25 with a pinch; -0.35 with every size at its worst; 0.86 likely (RSS) | 2.0 (10.19) | **fails the brief** (F3) |
| Lip bearing, 45 N lift | 1.3 / 2.5 MPa | same; 5.3 MPa at overlap 0.55, two keys | 12 MPa | holds |
| Skin 0.8 outside the pockets, 45 N | 10.3 MPa peak (two keys) | 10.1 (nominal); 12.4 at overlap 0.55 | 12 MPa; wall 1.0 (R1 1.1) | marginal; under the process minimum (F3) |
| Pinch 30 N on the cup, 60 C | cup alone 11 mm a side; base stops it at 0.3 (0.6) | bare 1.5 mm ring: 55 mm change of diameter; with the light slots the plate no longer closes the cup over 3 x 70 deg: only the stops count (base rim below, tray floor edge above, 0.3 / 0.6) | lugs engaged | holds as stops; loss counted in F3 |
| Lift play of the cap (vertical chain) | 0 nominal, +-0.3 (est.) | 4 sizes: +-0.45 likely, +-0.80 worst | no rattle; turns home | **fails** without fitting (F4) |
| Key in entry channel | 0.3 a side | 0 to 0.6 a side with +-0.3 on key and channel; 4 keys with position scatter | R1 moving fit 0.6 | marginal (F9) |
| Socket nose to the turning wall | 0.29 | 0.29 centred; 0.14 with bore -0.15; contact when the cap is pushed onto the shroud face; overlap 0.3 to 0.9 mm3 with the board's 0.2 hole play | 0 overlap | **fails** (F5) |
| Pads to board edge | 0.40 | 0.40 - 0.15 (pad) - 0.3 (cap offset) + board play: down to about 0 | no rub | marginal (F5) |
| Growth 20 to 70 C | not stated | cap and base same nylon: fits unchanged; gaps to board, socket, tray open 0.07 to 0.16; TPU insert 0.05 tighter, no snap-through | - | holds |
| Button pre-travel | 0.15; -0.3 to +0.6 worst; -0.1 to +0.4 likely | -0.81 to +1.11 worst; -0.27 to +0.57 likely (7 sizes) | 0.05 to 0.3 (task) | **fails** (F6) |
| Click force | 2.0 to 5.8 N (1.6 N switch) | 2.0 to 10.1 N over the likely window and the ring's range; held down at -0.81 with k 4.2 or more | 2 to 4 N; never held | **fails** (F6) |
| TPU ring stiffness | 4.2 N/mm (1.4 to 10.5) | same formula, same values; the cone rim is not truly clamped: real value lower (UNCONFIRMED) | - | agrees |
| Ring strain, fatigue, creep at 60 C | 2.4 % | 3.6 % at 0.4 mm, 8.9 % at 1.0 mm; loaded only while pressed: creep moves it off the switch | TPU: several hundred % | holds |
| 30 N on the button | switch takes it (UNCONFIRMED) | pad stress 2.4 MPa; board bends 0.42 to 0.72 mm; pack room 0.84 | switch's stop rating | holds; rating UNCONFIRMED |
| Nylon diaphragm (option A) | 214 N/mm, 75 N | 214 N/mm, 75 N | - | agrees: rejected |
| Flexure button (option B) | 5.5 MPa | 5.5 MPa, but 1.0 mm nylon arms carry the click | 2.0 mm (10.15) | rejected for that reason too |
| Plate over the lit arcs, 30 N | "spans 5.5 mm, stiff" | the slots (light M-1) cut it from the wall: a 4.5 to 6.7 mm overhang, 0.58 mm down; lands on the tray's walls after 0.3; LEDs keep about 0.2 | no contact | holds; text wrong (F8) |
| Plate on 100 pads, 30 N | clearance 0.32 or more | formula checked (0.0116 P s2 / D); pad layout not re-run | 0.3 | agrees in method |
| M2 insert at the post's flat | 0.82 nylon | knurl leaves about 0.5: the flat bulges 0.1 to 0.3 (est.) into the pads' 0.3 path | boss 1.15 (10.23) | **fails** 10.23 (F9) |
| M3 collar inserts | 2.24 / 2.96 / 1.2; 3.64 thread; factor 8 | same | boss 1.5 | holds |
| M2 tray screws | 3.7 in the insert; tip 47.2, hole 46.2 | same | - | holds |
| Pocket, Medium / Low | 53.4 to 53.5 / 56.5 C | 53.4 to 53.7 / 56.3 to 56.6 C (k 0.05 to 0.10, with or without the 0.2 air) | stop 58 C | holds |
| Head's loss to the air | 0.25 W/K | 0.24 W/K (5.9's coefficients, my areas) | - | agrees |
| Height, design glass | 132.80 mm | 132.80 (132.60 with the home-printed tray at +-0.1; about 132.9 with an est. 0.1 bow of the plate) | 133.0 | holds |
| Height, most unfavourable glass | 133.53 | 133.53 | 10.15 asks the design glass | as ruled |
| Evenness along a lit segment | 2.5 to 1 (2.2 to 4.1) | **3.2 to 3.5** (two seeds, 500 000 rays per LED) with 1.2 mm in front of the whites; **4.2** with the 1.0 mm the slot really gives there | about 2 to 1 | **fails** (F7) |
| The same, LEDs 1.1 tall | 4.1 | **5.7** | about 2 | fails (F7) |
| The same, white solder mask | 2.0 | 2.65 | about 2 | fails |
| The same, four LEDs on one 10 mA port | not studied | median 4.0, 90 % 4.6 (Vf +-0.05 V, est.); median 3.7 at +-0.03 V | about 2 | fails (F7) |
| Light that leaves the window | 2.6 % | 2.1 to 2.2 % (0.8 % if the roof sits 0.2 lower) | - | agrees roughly |
| Band luminance at 2.5 / 5 mA | 200 / 400 cd/m2 | 160 / 320 cd/m2 | readable indoors | agrees roughly |
| Amber dash | 3.2 mm, 11 %, "as bright as the band" | 3.0 mm, 8.2 %; per unit of LED light the dash is about 11 times brighter per mm than the white band | not outshine | firmware rule (F7) |
| Direct line LED to window | none (baffles) | none found in my in-plane geometry; amber and red see the 0.45 wall directly, by design | no point of light | LP-09 must still run |

## 3. Findings

**F1. BLOCKER. The latch cannot carry the drum's locking twist.** Evidence: the bar runs on an arc from its root at
218.4 degrees (centre of section at x -28.60, y -22.67) to the tooth at 180 degrees, whose bearing face is at x -38.45.
The cap's push on the tooth is tangential (+y there): its line passes 9.85 mm outside the root (`hp_geom.txt`). The bar
is therefore bent, not in tension. Unit-load analysis of the curved bar at 60 to 70 C (`hp_calc.txt` block 1): a free
tooth moves 0.50 mm inward per newton of push, so with no grip it leaves its 1.5 mm slot at 3.0 N of push (0.12 N m).
To stay in, the slot's flank must give a radial force of 0.38 times the push; a 5 degree back rake with friction 0.3
gives 0.40 (barely), with greasy fingers (0.1) 0.19: it slips. If it holds, the bar sees 11 MPa at the drum's 1.0 N m,
14 MPa at 1.3 N m and 53 MPa at 5 N m (definition: 8.2 MPa). The bar is also a 1.6 mm nylon cantilever under load
(10.15: 2.0 mm). Consequence: a hard twist to lock the drum turns the cap 12 degrees to its open position; the next
lift by the head can pull the cap off a hot lid (10.19 item 1: "can never pull the cap off").
**Fix (numbers):** a rigid **backstop on the base** 0.2 mm on the +y side of the tooth's inner end (a block r 35.0 to
37.3, z 39.5 to 49.5, about 172 to 176 degrees; its face radial, so the tooth still slides in 2.1 mm for release; the
board model has no part under the board between 150 and 200 degrees beyond r 30, checked; the pack ends at x -20.5). The push then goes tooth -> backstop: bearing 130 N / (1.6 x 10) =
8.1 MPa, tooth bending about 5.6 MPa (tooth 4.0 x 10, lever 1.15 mm), shear 3.3 MPa at 5 N m; the bar only sees the
0.2 mm closing the gap (about 1 N). R1.0 at the bar's root. Alternative: a radial sliding bolt in a guide.

**F2. MAJOR. One hard stop carries the twist, not four.** Evidence: a stop's stiffness is about 1400 N/mm (est.), so
131 N closes 0.09 mm; key and stop positions scatter 0.3 each on two parts, so the stops differ by up to 0.6 mm. One
stop touches first; a second only after the cap shifts in its 0.3 play. At 5 N m: 22.7 MPa on one 1.15 x 5.0 face,
47.5 MPa at an overlap of 0.55 (block 2). Limit 12 MPa (shock), 30 MPa yield at 60 to 70 C. **Fix:** keys and pockets
taller: key z 39.9 to 48.4 (8.5 high), pocket roof 49.1, pad top 50.6 (still below z 51.9 outside r 37.7, so no clash
with the board): one stop at 5 N m = 13.4 MPa nominal, 28 MPa at the worst overlap (under the yield at 23 C, where
abuse happens). Re-run the sweep with the taller pads: when lowered, the pad at 42 degrees passes the pack's corner
(27 degrees), where the definition measured 0.82 to the wall with pads ending at z 47.1.

**F3. MAJOR (lead to rule, with 10.19's 2.0 mm). The hooked overlap at worst tolerance.** Evidence (block 3, scan over
pinch axis, offset direction and the four keys): 1.15 nominal; 0.55 with both radii at plus or minus 0.15 and the cap
offset in its 0.3 play (the latch pushes it to one side all the time); 0.25 with a 30 N pinch; -0.35 if the play also
grows to 0.6 by tolerance; 0.86 likely. A pinch bulges at most two keys out, so the cap cannot come fully off, but two
keys then carry: the 0.8 skin peaks at 12.4 MPa at an overlap of 0.55 (limit 12) and is under JLC's 1.0 mm MJF wall
(R1 1.1; brief 10.15). The two needs pull against each other: a 1.0 skin (process rule) takes the overlap to 0.95
nominal and about 0.35 at the worst. **Fix:** (a) halve the offset: the base's rim at the four pads at r 37.5 (0.2
gap, a static fit by R1) instead of 37.4, which gives back about 0.1 at the worst key; (b) skin 1.0, pocket floor
r 39.0, key tip r 38.65; (c) or the definition's option E (full-wall hooks, 2.3 overlap, four seam lines). I recommend
(a) + (b) for the process rule; the skin's peak stays about 13 MPa at two keys and the worst overlap (est.: the stiffer
skin takes a larger share of the twist, decay length 6.4 instead of 9 mm), at the 12 MPa limit; only option E clears it
with margin. The lead rules on 2.0 against about 1.0 mm and on E against the seams.

**F4. MAJOR. The cap's up-down play is set by four printed sizes.** Evidence (block 4): base key underside to post top
(+-0.3), board (+-0.1), tray pads (+-0.1, home FDM), cap plate underside to lip top (+-0.3): plus or minus 0.45 mm
likely, 0.80 worst (definition: 0.3). Loose: the 14 g cap ticks when the lid is shaken and a button press first moves
the cap. Tight: about 22 N on the board and 0.4 N m extra to close. The definition's remedies (sand the pads, reprint
the tray 0.2 taller) work but are a fitting loop. **Fix for P1 (cheap, no tools):** the tray is a home print of minutes,
so print it in three pad heights (tops at z 53.4, 53.6, 53.8) and fit the tallest with which the cap still turns home
and clicks. Say in the guide that this also moves the button's pre-travel (F6) by the same amount. For the product: an
elastic take-up (silicone, not a nylon beam, as 10.17 item 2 rules for the joint).

**F5. MAJOR. The turning cap can scrape the USB socket's metal nose.** Evidence (`hp_geom.txt`, OCC distance on the
board model): the nose corners stand at r 38.212; the cap's bore r 38.5 passes them at 0.288 centred, 0.138 with the
bore 0.15 small. The cap can be pushed toward the cook until its bore meets the shroud's face (r 38.2, part of the base)
and the shroud's frame does not locate the socket front to back (the board's 2.4 holes on M2 screws give 0.2): overlap
0.001 mm3 (touching) with a nominal bore, 0.3 mm3 with the bore 0.15 small and the board 0.2 back, 0.9 mm3 if the
shroud face is also 0.15 small. Over the 12 degree turn the wall beside the port opening sweeps these corners. The pads
to the board edge (0.40) have the same chain and can come down to about 0. **Fix:** a relief in the cap's bore, r 38.9
(wall 1.1, above the 1.0 minimum), over the arc the nose sweeps (from the opening's edge 9 mm toward the lowering
position, z 47.2 to 51.2); and locate the board front to back at the socket (the frame's back face 0.15 behind the
nose's shoulder) so the nose cannot stand proud of the shroud's face.

**F6. MAJOR. Button: the pre-travel scatter is three times the window, and the force spreads 2 to 10 N.** Evidence
(block 5): seven sizes: plate thickness (+-0.3: the insert hangs from the top face by its cone), the cap's cone
(+-0.19 axial), the insert's cone (+-0.12), its pad (+-0.1), the seat pads (+-0.1), the switch (+-0.1), solder (+-0.05):
-0.27 to +0.57 likely, -0.81 to +1.11 worst (definition: -0.1 to +0.4, -0.3 to +0.6). Click force = switch + ring x
(pre-travel + 0.25): with the nominal ring 2.7 to 5.1 N over the likely window; with the stiff ring (10.5 N/mm) up to
10.1 N; at -0.81 with k 4.2 or more the dome is held at its peak force (button held down: the fan never stops); at -0.27
with 10.5 N/mm it rests at 1.6 N, on the edge of the snap. **Fix (numbers):** (a) a softer ring, about 2 N/mm (0.47 mm
at E 45 MPa, or a wider ring): 2.1 to 3.2 N over the likely window, and at -0.27 it rests 0.03 into the switch with
0.5 N (not held); this is the main lever, because it makes the force insensitive to the scatter; (b) the 1.6 N (160 gf)
switch grade, confirmed on the board's BOM; (c) the home-printed insert in three pad lengths (+0.2, 0, -0.2) instead of
three ring thicknesses, the one fitted that "clicks at a light press and never by itself" (with F4's tray choice made
first, since that moves the plate); (d) the bench test with a spare switch before ordering, as the definition says.
With (a) to (c) every likely build clicks at 2 to 4 N and none is held down.

**F7. MAJOR. The light: about 3.3 to 1 along a segment, not 2 to 1; worse with tall LEDs and with current sharing.**
Evidence (`hp_light_mc.txt`; model and assumptions in the script's header: 3D chamber unrolled along the ring, white
0.85 / floor 0.78 / foil 0.85 with 60 % mirror, black 0.05, board 0.10, LED bodies 0.45, Kubelka-Munk window S 4 /mm,
K 0.02 /mm, exit blurred by the wall thickness, 1 mm running mean, evenness between the outer white LEDs): chosen
design 3.46 and 3.20 (two seeds), 2.1 to 2.2 % of the light out; LED 1.1 tall 5.67; white mask 2.65; plain chamber 19;
baffles only 9.3; roof 0.2 lower 3.7 with 0.8 % out; dull white 4.5. Brightest at the middle pair, darkest at the dips.
**New:** the four white LEDs of a group share one 10 mA constant-current port with 33 ohm ballasts (DESIGN.md H). With
a dynamic resistance of about 35 ohm (est.), a Vf scatter of +-0.05 V (est., one reel) gives 1.4 to 3.6 mA per LED:
evenness median 4.0, 90 % 4.6. The board may not change (10.15); at 5 mA per LED the same scatter costs about half as
much. Amber and red: 3.0 mm dashes; per unit of LED light about 11 times brighter per mm than the white band, so equal
currents do not give equal brightness. **The modelled 1.2 mm is not in the part either:** at the window's inner face
(r 37.8) the slot gives 1.32 mm square to the chamfer at z 52.6 and 0.68 at z 53.5 (outer face r + z = 92.26), so the
real grading is weaker than both models take. Variants in my model (`hp_light_variants.txt`, 300 000 rays per LED):
1.6 / 0.45 gives 2.4; 1.6 / 0.30 (ramp +-12 degrees) 2.1 (2.8 with 1.1 mm LEDs); 2.0 / 0.30 1.55, at 1.6 % out. With
the 1.0 mm the slot really gives in front of the whites: 1.0 / 0.45 gives 4.2 (6.5 with 1.1 mm LEDs; 3.45 with a white
mask); 1.0 / 0.30 gives 3.4 (5.3 with 1.1 mm LEDs; 2.65 with a white mask). **Fix:** thinner dips (0.30, two
0.15 layers) and the +-12 degree ramp cost nothing; a thicker wall in front of the whites needs the window's inner face
lower than z 52.6 or further in than r 37.8, which collides with the baffles' 0.3 turning gap: the closing revision
must choose. Tie the white hold level to 5 mA per LED where the heat budget allows (C5 rule 1: halves the sharing
error); set amber and red by brightness on the first boards, not by current; keep the bench test as the gate and add
one step: lay the ruler's edge on the first board's LEDs and switch (0.8 or 1.1 decides the baffle height 53.2 or
53.3). The lead should rule on about 3 to 1 as the P1 target unless the white mask is chosen.

**F8. MINOR. The two definitions disagree about the plate over the lit arcs.** Mechanics 4 says the plate "spans
5.5 mm between the tray's inner wall and the cap's wall: stiff". The light definition's slots (M-1) cut the plate from
the wall over 3 x 70 degrees. It is a cantilever from the last pads (r 31.5): 0.58 mm down under 30 N at r 36 (60 to
70 C). It lands on the tray's inner wall and baffles after 0.3; the LEDs keep about 0.2 under the press. Nothing breaks,
but the closing revision must say so, and the cup's pinch stiffness from the plate (mechanics 3.8) is gone in those arcs.

**F9. MINOR. Fits under R1's 0.6 and a thin boss.** Key 8.0 in an 8.6 channel, pads 0.3 from the base rim, 0.4 from the
board: with plus or minus 0.3 on each feature a fit can close (definition's risk 2; sanding is the remedy; keep it in
the guide). The M2 insert beside the post's flat keeps 0.82 mm of nylon (10.23 asks 1.15): the knurl of the insert
melts within about 0.5 of the flat (est.), so the flat may bulge into the pads' 0.3 path. Fix: post centres stay; flat at
r 37.4 only above z 46.2 (below the insert's hole bottom the post may stay round), and set the insert before trimming
any bulge with a knife (the definition's remedy). The PETG tray's lugs under the M2 screws relax at 60 to 70 C (light
risk 3): the board is then held by the cap's preload only; check the four screws after the first hot run.

**F10. MINOR. The shroud's upper band (0.75) and the 0.8 skin are under JLC's 1.0 mm MJF wall.** The band carries no load
(accept, light question 2). The skin carries the lift (F3): make it 1.0.

## 4. The lead's notes, section B, in numbers

1. Light: 3.2 to 3.5 to 1 (my model), 2.65 with a white floor; the white floor is in the design; foil roof assumed; graded
   window used; no direct line found. Brightness 160 cd/m2 at 2.5 mA. Amber and red: 3.0 mm dashes, about 11 times the
   band's brightness per unit of LED light (F7).
2. Closure under 5 N m: the closing direction (drum unlock) goes to the stops: 22.7 MPa on one stop (F2). The opening
   direction (drum lock) goes to the latch: shear area 40 mm2 and 3.3 MPa in the tooth as the definition says, but the
   bar bends: 53 MPa held, and the tooth can be pulled out (F1). No creep problem at 60 C (1.6 MPa resting).
3. Squeeze and lift: a 1.5 mm ring of dia 80 at 60 C changes its diameter by 55 mm under 30 N (it is no structure);
   only the stops at 0.3 (0.6) hold it; overlap left 0.25 with all at worst (F3).
4. Drawer and water: not my lens (the general review covers it); the sealed TPU insert has no gap.
5. to 7.: not my lens, except the port's scrape (F5) and cost (not checked).
8. Heights on the board: the button's pad 0.15 over SW1 is inside a scatter of -0.27 to +0.57 (F6); L1 0.50 over and
   0.32 pressed (definition; formula agrees). 9. Socket: the shell is 8.94 wide (model agrees: x -4.47 to 4.47).

## 5. What I could not check, and why

- No finite-element model: the latch, the skin and the plate are hand methods (curved bar by unit loads; plate formulas).
  The latch result does not depend on the method's detail: the lever is 9.85 mm against a 1.6 mm bar.
- The pad layout of the plate (100 pads) was not re-run; only its formula was checked.
- The light model is mine, not a measurement; reflectances and the window's scattering are estimates. Its difference
  from the definition's (3.3 against 2.5) shows how soft both are: the bench test decides.
- LED Vf scatter within a reel, the switch's force grade and stop rating, TPU's modulus, the insert's knurl size, the
  sponge's conductivity: UNCONFIRMED (no data sheet could be opened; the search allowance is used up).
- The joint's r4 stack (R4_joint.md) was not re-added to the height; the lower lid's +3.5 is taken from the architecture.
- Light leaks, the USB ray-cast and the drawer and water points belong to the general review.
