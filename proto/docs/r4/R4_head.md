# Round r4: the head's mechanics. Design definition (30 November 2026)

**Status: first complete draft, for three reviews and a closing revision. Nothing here has been built or printed.**
The model follows this file only after the closing revision.

Starting point: `R4_head_baseline.md` (the lead's baseline). Rulings: brief 10.15, 10.18, 10.19, 10.23, 10.26.
The light and the USB port are in `R4_head_light_port.md` (another engineer).

Scripts and sketches (all in `proto/docs/r4/head/`):

| File | What it does |
|---|---|
| `mech_measure_r3.py` -> `mech_board_parts.json` | Measures the r3 head and every component of the board on the model |
| `mech_params.py` | Every number of this definition as one python dict (section 10.2 is its copy) |
| `mech_sweep.py` -> `mech_sweep.log`, `mech_sweep.json` | Lowers the cap and turns it home against the board, pack, base and tray |
| `mech_calc.py` -> `mech_calc.txt`, `mech_calc.json`, `mech_tray_pads.json` | The hand calculations: height, strength, plate, button, heat |
| `mech_sketch.py` -> `mech_sketch.png` | Three sketches: section through a key, plan of the closure, section of the button |

Frame: the lid frame of `proto/cad/p1/params.py`: r from the axis, z up, mm; z 0 = the glass's outer surface at r 46;
angles counter-clockwise from +x seen from above; +y (90 degrees) is the back with the USB-C port; -y (270) faces the
cook; 180 degrees is the cook's left. "(est.)" = estimate by calculation. "UNCONFIRMED" = nobody has checked it on a
real part or a data sheet. Nylon = MJF PA12: stiffness 1700 MPa at 23 C, about 1000 MPa at 60 to 70 C (est.), yield
about 30 MPa at 60 to 70 C (est.).

## 1. In plain words

- **The head stays the same size.** Dia 80, top at z 54.6 (127.6 mm above the pan-rim seat plane). Worst case with the
  design glass: 132.80 mm (limit 133.0).
- **The baseline's lock cannot be built as drawn.** Its lugs reach in to r 36.0. The circuit board is a full disc of
  r 37.3 and it is already in place when the cap goes on. The lugs would have to pass through the board. I measured
  this on the model (17 mm3 of overlap per lug). The board may not be changed.
- **The lock that fits.** The cap has only a ring 2.3 mm wide (r 37.7 to 40.0) for its wall and its lock. So the lock
  is turned inside out: **four stout keys on the hidden base reach outward into four pockets in the cap's wall.** The
  wall is thickened to 2.3 mm at these four places; 0.8 mm of wall stays outside each pocket, so nothing shows. The
  cap drops on, turns 12 degrees (8 mm at the rim) and stops hard. The keys then sit over a 2.3 mm thick lip of the
  cap. The hooked overlap is 1.15 mm, not the 2.0 mm of the brief: this is the most the space gives. **The lead must
  rule on this (question 1).**
- **It turns counter-clockwise to lock**, the opposite of the drum. So unlocking the drum (counter-clockwise) pushes
  the cap further onto its hard stop: it can never open the cap. Locking the drum (clockwise) pushes on the latch.
- **The latch** is a 10 mm tall tooth on a printed spring bar of the base. It clicks into a slot in the cap's wall at
  the cook's left. To open: put a fingernail into a small groove under the head's rim, push the tab toward the
  middle, turn the cap clockwise, lift.
- **Strength (est.):** 5 N m of twist gives 5.7 to 11.4 MPa on the stops and 10 MPa on the latch tooth. A 45 N lift
  gives 1.3 MPa on the lips and at most 5 to 10 MPa in the thin wall behind them. A pinch cannot open the lock: the
  base sits 0.3 mm inside the cap all round and stops the cup from going oval.
- **The top plate cannot be held by four pads.** A 1.0 mm nylon plate spanning 31 mm sags 1.4 mm under a 30 N press
  (est.) and would land on the parts. It needs a field of about 100 small pads on the light tray, placed by script
  between the parts. With them a 30 N press leaves 0.32 mm or more over every part.
- **The button cannot be a nylon diaphragm.** The baseline's dish would need about 75 N to click (est.): 20 to 40
  times too stiff. A separate hard button under a hole clicks well, but its gap sits at the bottom of a dish and lets
  wiping water run onto the switch, and there is only 0.3 mm of height for a seal under it. **Chosen: the baseline's
  sealed dish, made as a soft insert of black TPU** (the material of the USB cover), pressed into the cap from above.
  Dia 12 button face, 0.5 mm deep, click at about 3 N (2.0 to 5.8 N over print scatter, est.). No gap, no wobble,
  no rattle, cannot fall out.
- **Screws and nuts:** four M2 heat-set inserts in the base's posts hold the board and the tray. Four M3 inserts in
  the collar hold the base. No nut is left in the head. The four black screws on top are gone.
- **Insulation:** silicone sponge in place of the aerogel disc warms the battery by about 0.5 K (est.).

## 2. The stack and the height

Every layer from the collar's top to the head's top, on the axis side of the pack. Nominal values.

| Layer | Thickness | z from | z to |
|---|---|---|---|
| Head floor M-G01 (1.0 over the neck's bore, in the dia 54 x 0.5 recess) | 1.5 | 37.0 | 38.5 |
| Silicone ring 0.5 on the outer floor; in the recess the sponge disc 0.8 with 0.2 of air over it | 0.5 | 38.5 | 39.0 |
| Spreader plate M-G05 0.5 with polyimide tape 0.06 | 0.56 | 39.0 | 39.56 |
| Pack, Jauch LP103450JH at its listed 10.5 | 10.5 | 39.56 | 50.06 |
| Room for the pack to swell | 0.84 | 50.06 | 50.9 |
| Head board M-E01 | 1.0 | 50.9 | 51.9 |
| Tray pads (part of M-G06, stand on the board, carry the cap's plate) | 1.7 | 51.9 | 53.6 |
| Cap top plate M-G02 | 1.0 | 53.6 | **54.6** |
| Beside it: switch 1.5, 0.15 of air, button pad and face (the face is 0.5 under the top) | | 51.9 | 54.1 |

Nothing is added to the r3 stack. The cap's bosses (1.2) and plate (1.5) of r3 become tray pads (1.7) and plate (1.0).

**Worst case** by the method of architecture 3.1: only tolerances that add height count, each at its worst, printed
parts +0.3.

| Tolerance | Adds |
|---|---|
| Lower lid with the design glass (3.0 to 3.2 mm) / with the most unfavourable glass the ruling allows | +3.5 / +4.226 |
| Hub, machined | +0.10 |
| Lower drum, printed | +0.30 |
| Drum top with neck, printed | +0.30 |
| Head base, printed: floor underside to post tops | +0.30 |
| Head board | +0.10 |
| Tray pad height 1.7, printed (new: r3 had one printed part here, r4 has two) | +0.30 |
| Cap plate thickness 1.0, printed | +0.30 |
| **Worst case, design glass** | **132.80 mm** (limit 133.0; r3: 132.50) |
| **Worst case, most unfavourable glass** | **133.53 mm** (over by 0.53; r3: 133.23) |

Checked with `mech_calc.py` block 1. Brief 10.15 asks for 133.0 or less with the design glass: met with 0.20 to
spare. The head top is not lowered: every 0.1 mm above the board is in use (section 4). If the tray is printed at
home in PETG its pad height can be checked with a ruler's edge against the switch; the 0.3 is then pessimistic.

## 3. The closure

Sketches 1 and 2 in `head/mech_sketch.png`.

### 3.1 Why the baseline's lugs were dropped, and what was compared

Measured (`mech_measure_r3.py`): the board is a full disc, r 37.30, z 50.9 to 51.9. LED corners reach r 37.20. The
USB socket's corners reach r 38.21. The board is screwed down before the cap goes on, and the cap must come off
without disturbing it (to change the pack). So **nothing of the cap that ends below z 51.9 may come inside r 37.7**
(0.4 clear of the board). The cap has the ring r 37.7 to 40.0 for everything: 2.3 mm.

| Option | Hooked overlap | Result |
|---|---|---|
| A. Baseline: lugs r 36.0 to 38.5 under the base's floor | 2.2 | **Cannot be fitted.** The lug overlaps the board by 1.3 mm radially (17.3 mm3 per lug, `mech_sweep.py` last line) |
| B. Thin lugs r 37.7 to 38.5 under the base's rim | 0.5 | Fails. A pinch plus print scatter takes 0.9 mm away |
| **C. Keys on the base, pockets in thickened pads of the cap's wall** | **1.15** | **Chosen.** Hidden. Long faces (8 mm). The base backs the wall, so a pinch cannot open it |
| D. Fixed hooks at the front, cap tilted on, snap latch at the back | 2.5 at the front | Rejected. Half the lift would hang on a snap latch |
| E. Hooks of full wall thickness in L-shaped slots of a visible base band | 2.3, in the direction of the turn | Works and is the strongest. Rejected: four L-shaped seam lines show on the head's side. Kept as the fall-back if the lead does not accept C |

Any design with a radial hook has the same limit: wall (0.8 or more) + overlap + clearance must fit in 2.3 mm.

### 3.2 The geometry (cap locked)

**On the cap M-G02** (one printed cup: top plate z 53.6 to 54.6, side wall r 38.5 to 40.0 from z 37.0 to the top):

| Feature | Size |
|---|---|
| Four pads | The wall thickened inward to r 37.7 (2.3 thick in all), z 37.0 to 47.1, with a 45 degree lead-out above. Each 33.8 degrees long (22.7 mm): from 12.4 degrees clockwise of its key to 21.4 degrees counter-clockwise of it |
| Pad positions | Keys at **54.5, 131.0, 229.0, 305.5 degrees**. Pads cover 42.1 to 75.9, 118.6 to 152.4, 216.6 to 250.4, 293.1 to 326.9 degrees |
| Pocket in each pad | Cut from the inside to r 39.2. **0.8 of wall (the skin) stays outside it.** Along the circle: from 6.4 degrees clockwise of the key to 18.4 degrees counter-clockwise (16.7 mm). z 39.3 to 45.6 |
| Entry channel | The last 8.6 mm of the pocket (counter-clockwise end) is open down to the cap's bottom edge. The key comes up through it when the cap is lowered |
| Lip | The pad's solid bottom band under the rest of the pocket: r 37.7 to 39.2 plus the skin, 8.0 mm long. Its top is a ramp: z 39.3 at the entry, **39.9 at the stop wall** (0.05 mm per degree). 2.3 to 2.9 thick |
| Stop wall | 4.0 mm of solid pad at the pocket's clockwise end |
| End wall | 2.0 mm of solid pad beyond the entry |
| Latch pad | Wall thickened to r 37.7 from 173 to 196 degrees, z 37.0 to 50.5. A slot for the latch tooth: 4.6 mm along the circle at 180 degrees, to r 39.2, z 39.2 to 50.2. A nail groove in its bottom inner edge: 8 wide, out to r 39.0, up to z 38.5 |
| Radii | R0.5 where the lip's top meets the pocket floor, in every pocket corner and at the slot's flanks. R0.3 on the cap's bottom edge. 0.5 x 45 degree lead-in on every pad's bottom inner edge |

**On the base M-G01** (hidden):

| Feature | Size |
|---|---|
| Floor rim | r 38.2 (0.3 inside the cap's wall). Cut back to r 37.4 wherever a pad passes or sits (0.3 inside the pads). The r3 lip (r 37.1 to 38.2, to z 39.2) is deleted: the cap now covers the base to z 37.0 |
| Four keys | Blocks standing on the floor, 8.0 mm along the circle, from r 34.0 out to **r 38.85**, z 39.9 to 44.9. Below z 39.9 the block stays inside r 37.4 (the lip passes outside it). The underside follows the lip's ramp. Each key stands beside a floor screw boss and runs into it: the lift goes straight into the collar screws. R0.5 at the roots |
| Posts | Section 6. Each post has a flat at r 37.4 so that the pads can pass |

Clearances for MJF: pad to board 0.4. Pad to base rim 0.3. Wall to base rim 0.3. Key tip to pocket floor 0.35. Key
to entry channel 0.3 per side (0.28 measured on the proxy). Key top to pocket roof 0.7. These are assembly fits, used
a few times in the product's life, not running fits. They are under the 0.6 mm that research R1 section 6.1 advises
for moving printed parts, because the ring is only 2.3 mm wide. See risk 2.

The cap goes on **one way only**: the keys are not 180 degrees symmetric (5.5 degrees off, 3.7 mm at the rim, more
than the 0.3 of play in an entry channel).

### 3.3 The turn

- **12 degrees** (8.05 mm at the wall), not "about 20". The pads must fit between the pack's corner (27 degrees) and
  the USB opening (80 degrees), and their path must miss the socket. 12 degrees is what fits with 2 mm to spare.
- **Counter-clockwise to lock, seen from above.** The drum locks clockwise. Reason (lead's note B2): the hand that
  unlocks the drum (counter-clockwise) holds the cap. With this choice that twist presses the cap's keys harder
  against their stop walls. The cap cannot start to open when the drum is unlocked, and it is hard on its stop at
  the moment the lid is lifted. Locking the drum (clockwise) loads the latch, which is built for it.
- The ramp on the lips pulls the cap down onto the tray's pads over the last degrees (section 3.6).

### 3.4 The hard stop

The key's clockwise flank meets the stop wall of its pocket: four faces, each 1.15 x 5.0 = 5.75 mm2. The stop wall is
4.0 mm of solid pad, 2.3 thick, tied to the skin, the lip and the roof.

### 3.5 The latch

- **Shape.** A spring bar printed on the base: 1.6 thick (r 35.7 to 37.3), 10 high (z 39.5 to 49.5), 24.5 long. It
  grows out of the flank of the post at 225 degrees and runs clockwise along the rim to 180 degrees. At its free end
  a **tooth 4.0 long x 10 high** points outward. With the cap off the tooth's tip stands at r 39.6.
- **Where.** At 180 degrees: the cook's left. Nothing hangs under the board there (measured), and the pack ends at
  x -20.5, so the bar is free to move.
- **How it works.** When the cap is lowered, the latch pad's lead-in pushes the tooth in to r 37.7 (2.3 N, est.). The
  tooth rides on the pad while the cap turns. At 12 degrees it snaps 1.5 mm outward into the slot: a click that can
  be felt and heard. It then rests on the slot's floor, still bent by 0.4 mm (0.5 N): this takes up the side play.
- **Positive.** The tooth's locking flank leans back 5 degrees. A twist that tries to open the cap pulls the tooth
  deeper into the slot. The bar is then in tension, not in bending.
- **Release.** A tab under the tooth reaches down to z 37.2 inside the floor's cut-back. The nail groove in the cap
  opens a path to the tab's outer face from under the head's rim. Fingernail into the groove, push the tab 2.1 mm
  toward the middle (2.5 N, est.; strain in the bar 0.84 %), turn the cap clockwise. Nothing sticks out: a finger
  gripping the head cannot release it, only a nail in the groove.
- **Shear area and stress** are in 3.7.

### 3.6 What stops rattle

- **Up and down.** The cap's plate rests on the tray's pads. The lip ramp closes the play under the keys as the cap
  turns home: 0.6 mm of play at the entry, 0 at the stop, nominal. Print scatter moves this by about +-0.3 (est.;
  chain: base, cap, board, tray pads). If it comes out tight, the last degrees press the cap down on the pads: the
  board and the plate's rim give (about 50 N/mm, est.), so 0.3 mm of interference costs about 15 N and about 0.3 N m on
  the cap (lip ramp, lip friction and the plate rubbing on the pads). If it comes out loose, up to 0.3 mm of lift play is left. The pitch (4.3 degrees) is self-holding.
- **Sideways.** The latch presses the cap toward the cook's left with 0.5 N until the opposite pads lie on the
  base's rim (0.3 mm away at most).
- **Turning.** Stop walls on one side, the latch tooth on the other (0.3 mm of play in the slot, 0.45 degrees),
  held by the friction of the two preloads.
- The cap weighs about 14 g with the window ring (est.). **UNCONFIRMED until printed:** a loose-side print may tick
  when the lid is shaken upside down. The arrival check and the remedy are in 10.3 and 10.4.

### 3.7 Strength (est., `mech_calc.py` block 2; nylon at 60 to 70 C)

| Load | Where | Stress | Against |
|---|---|---|---|
| 5 N m, direction that closes the cap (unlocking the drum) = 131 N at r 38.3 | Four stop faces, 5.75 mm2 each | 5.7 MPa if all four share, 11.4 MPa if two do | 30 MPa yield; brief's 12 MPa for a shock |
| The same at the drum's normal 0.8 N m | Stop faces | 0.9 MPa | brief's 3 MPa for a long load |
| 5 N m, direction that opens the cap (locking the drum) | Latch tooth, bearing 1.3 x 10 = 13 mm2 | 10.0 MPa | as above |
| | Latch tooth, **shear area 4.0 x 10 = 40 mm2** | 3.3 MPa | |
| | Latch bar in tension, 16 mm2 | 8.2 MPa | |
| The same at 0.8 N m | Latch tooth bearing | 1.6 MPa | 3 MPa |
| 45 N lift (shock factor 3 included) | Four lip faces 1.15 x 7.76 = 8.9 mm2 | 1.3 MPa (four share), 2.5 MPa (two share) | 12 MPa |
| | Lip root in bending (2.3 thick, load 0.9 from the root) | 1.5 / 3.0 MPa | |
| | The 0.8 skin above the lip, bent by the load's 1.3 mm offset. The stop wall carries most of it through the lip's twist (decay length 9 mm) | 3.5 mean, 5.1 peak (four share); 6.9 mean, **10.3 peak** (two share) | 12 MPa. This is the weakest link |
| | Key root | 0.4 / 0.7 MPa | |

No loaded section is thinner than 2.0 mm except the latch bar (1.6: it carries the twist in tension) and the 0.8
skin (it carries part of the lift's offset; question 2). Both are named in the risks.

**Lifting the lid by the head can never pull the cap off:** with fingers under the rim the load goes into the base
directly. With a pinch on the cap's sides it goes through the four lips, which are solid nylon under solid keys.

### 3.8 A 30 N pinch on the cup

- The cup alone is soft. A 1.5 mm wall of dia 80 with a 1.0 mm top goes oval by about 11 mm per side at 60 to 70 C
  under 30 N (est., energy method with the top plate warping; a bare ring would give 55 mm). The lock must not rely
  on the cup's own stiffness.
- **It does not.** The base's rim sits 0.3 mm inside the wall and inside the pads all round. A pinch moves the wall
  in 0.3 mm (0.6 at the worst print scatter), then the base carries it. The bulge 90 degrees away is about the same.
- Overlap left on a key that sits on the bulge: 1.15 - 0.3 = 0.85 mm nominal; 1.15 - 0.3 (scatter) - 0.6 = 0.25 mm at
  the very worst. The two keys 90 degrees away gain overlap at the same time. **The lugs stay engaged in every case.**
  With the natural grip (fingers at the left and right) the keys sit 35 to 39 degrees from the bulge and lose only
  0.1 to 0.2 mm.

### 3.9 The sweep (`mech_sweep.py`, results in `mech_sweep.log`)

Proxy solids of the cap and base from `mech_params.py`, against the real board model (56 of its 122 components
tested one by one: all that reach beyond r 36.0 or above z 52.5), a disc of the board's measured radius, the pack,
and the tray's envelope (light chambers r 33.0 to 37.3 to z 53.3, four screw lugs). The cap is lowered 17 mm in 15
steps at 12 degrees before home, then turned home in 1 degree steps. The latch tooth is left out (it springs).

| Against | Overlap | Smallest distance | Where |
|---|---|---|---|
| Board disc | 0 | **0.40 mm** | Pads passing the board's edge |
| Components | 0 | **0.29 mm** | Wall passing the USB socket's corners (r 38.21). Not a pad: the pads never pass the socket |
| Pack | 0 | 0.82 mm | Wall at the pack's corners |
| Base | 0 | 0.28 mm | Key in its entry channel |
| Tray envelope | 0 | 0.30 mm | Plate over the light chambers |
| Button to the switch | 0 | 0.15 mm | The pre-travel, by design |
| Button to every other part | 0 | 0.70 mm | |
| Plate (r 12 to 33) to the nearest part | 0 | 0.50 mm | Inductor L1 (1.2 tall) |

The first run found two clashes, both corrected in the numbers above: the posts and the tray's screw lugs reached
r 38.2 and stood in the pads' way. They are now cut back to r 37.4.

## 4. The top plate

- **Plate:** z 53.6 to 54.6, 1.0 thick, flat underside (so the cap can turn on its supports). As the baseline.
- **The baseline's three or four pads are not enough.** Clamped plate, point load: sag = P a2 / (16 pi D). For 30 N
  on spans of about 31 mm at 60 to 70 C: **1.4 mm** (est.). The clearance over the parts is 0.5 to 0.7 mm.
- **Support: a field of pads on the tray M-G06.** Round pads dia 2.0, tops at z 53.6, standing on the board through
  the tray's floor. `mech_calc.py` places them: 8 on a ring at r 22, 12 seat pads at r 14.4 round the button, then
  pads next to the parts until no part can be reached: **88 + 12 pads**, each 0.6 mm or more from every component.
  Positions: `head/mech_tray_pads.json`. Rule behind it: no part under the plate is more than about 5 mm from its
  three nearest pads. The tray's maker may merge neighbouring pads into short ribs.
- **The plate rests on the pads.** They are the cap's down stop. The load of a press goes pad, board, posts. The
  parts move with the board, so the plate cannot reach them.
- **30 N at the worst places** (60 to 70 C, est.):

| Part under the plate | Top z | Unpressed clearance | Sag under 30 N | Clearance left |
|---|---|---|---|---|
| Inductor L1 (1.20) | 53.10 | 0.50 | 0.18 | **0.32** |
| U3 (1.00; 1.10 at most) | 52.90 | 0.70 | 0.31 | 0.39 (0.29 at its largest height) |
| C6, U2 (0.80) | 52.70 | 0.90 | 0.51 | 0.39 |

- The plate over the light chambers (r 33 to 38.5) spans 5.5 mm between the tray's inner wall and the cap's wall:
  stiff. The LEDs' clearance there is the light definition's.
- A 30 N press bends the board itself by 0.4 to 1.2 mm (section 6); the plate follows it on its pads.

## 5. The button

Height available over the switch: 54.6 - 53.4 = 1.2 mm. Over the transistors next to it (Q2, Q6: 1.0 tall, 5 to 6 mm
from the centre): 1.6 mm, of which 0.3 is clearance and 0.4 is travel. The switch: TS-1187A class, 1.6 or 2.5 N,
travel 0.2 to 0.25 mm (UNCONFIRMED which grade is on the board). Travel to the click: pre-travel 0.15 + 0.25 = 0.4 mm
at most.

| | A. Baseline: nylon dish, 0.5 thick ring r 7.8 to 12 | B. Separate nylon button on a printed three-arm flexure, under a hole | **C. Chosen: the dish as a soft TPU 95A insert** |
|---|---|---|---|
| Stiffness of the flexing part | 214 N/mm (clamped ring with a rigid centre, Timoshenko) | 0.6 to 2.2 N/mm (arms 18 x 2.5 x 1.0) | 4.2 N/mm (ring r 6 to 11.5, 0.6 thick, E 45 MPa est.) |
| Force at the finger | **about 75 N + switch. Fails** | 1.8 to 2.4 N (1.6 N switch) | **3.1 to 3.3 N nominal** (1.6 N switch) |
| Spread from print thickness | 109 to 469 N/mm for 0.4 to 0.65 thick | small | 1.4 to 10.5 N/mm (0.5 to 0.7 thick, E 26 to 70): **2.0 to 5.8 N**; 2.9 to 6.7 N with the 2.5 N switch |
| Stress, fatigue | about 70 MPa at the click: over the 48 MPa strength | 5.5 MPa in the arms: no limit in reach | 2.4 % strain; TPU breaks at several hundred %: no limit in reach |
| Never held down / always clicks | - | Rests on the switch with 0.2 N: yes / yes | Pad 0.15 above the switch. Stack scatter -0.3 to +0.6 worst (-0.1 to +0.4 likely). At -0.3 the ring pushes 1.3 N: under the switch's 1.6 N. No stop before the switch: it always clicks. See the arrival check |
| 30 N poke | - | Button on the switch; the switch takes it | Boss on the switch; the switch takes it. Switch's rating UNCONFIRMED (carried from r3, U-11) |
| Flat plate, 20 N | cannot reach | cannot reach | **cannot reach** (bridges the dia 23.7 dish, face 0.35 to 0.5 down) |
| 10 mm ball, 3 mm rod, 20 N | reach it | reach it | **reach it, like a finger.** A ball stays off a recessed button only if the opening is under 5 mm. Protection is the firmware (10.5) |
| Water, grease | sealed | **Gap 0.5 at the bottom of a dish: wiping water runs onto the switch.** Only 0.3 mm of height for a seal under it | **Sealed:** no gap; the cone seat wedges tight |
| Wobble, rattle, falling out | none | none if the flexure is clamped by the tray | none; three snap lips under the plate; the switch is 0.15 below |
| Parts | 0 | +1 printed part, clamps on the tray | +1 small TPU part, printed with the USB cover |

**Choice: C.** A is ruled out by a factor of 20 to 40. B clicks best but cannot be sealed in the height there is.

**Exact section of the insert M-G03** (TPU 95A black; r, z; revolved about the axis; sketch 3):

(0, 53.55) (2.0, 53.55) (2.0, 53.65) (11.5, 53.65) (11.5, 53.6) (11.6, 53.6) (12.4, 54.6) (11.85, 54.6) (11.5, 54.25)
(6.0, 54.25) (6.0, 54.1) (0, 54.1).

- Centre pad dia 4, bottom z 53.55: 0.15 above the switch's top (53.4).
- Button face dia 12 at z 54.1: **0.5 under the head's top.** 0.45 to 0.55 thick.
- Flexing ring r 6.0 to 11.5, z 53.65 to 54.25 (0.6 thick, top 0.35 under the head's top).
- Rim r 11.5 to 12.4, flush with the top. Its outside is a cone that sits in the cap's conical hole (r 11.6 at
  z 53.6, r 12.4 at z 54.6). Printed 0.1 large on the cone so that it wedges.
- Three snap lips under the plate: r 11.6 to 12.1, z 53.2 to 53.6, 4 mm long, at 100, 220 and 340 degrees.
- Checked on the proxy: 0.15 to the switch, 0.70 or more to every other part. Pressed 0.4: the boss's underside is
  0.25 to 0.35 above Q2 and Q6. The ring is soft; this is not the rigid plate's 0.3 rule (question 3).
- **Height datum:** the cap's plate rests on the twelve seat pads at r 14.4. So the pad-to-switch gap depends only
  on the seat pads (1.7), the switch (1.5) and the insert itself.
- Printed flat, face down on a textured bed, 0.2 layers. The founder can print it at home before ordering anything
  and try it on any 1.5 mm tactile switch. Order sheet: three inserts each with rings 0.5, 0.6 and 0.7 thick.

## 6. Board and tray fixing

- **Posts** on the base: four, dia 8, under the board's holes at (+-24.7, +-24.7), tops at z 50.9. Each is cut back
  to a flat at r 37.4 over its whole height (r3: r 38.2). The M2 nut slots of r3 are deleted.
- **M2 insert 94459A120** in each post: hole dia 3.3 x 4.7 deep from the top, printed straight. Nylon round the
  hole: 2.35 everywhere except at the flat, where **0.82 is left at the thinnest point** (brief 10.23 asks for a
  5.6 mm boss = 1.15). UNCONFIRMED: set one insert in a spare base first. If the flat bulges, shave it with a knife
  until the cap drops on.
- **Setting:** on the bare base, before anything else. Iron with tip 92160A311, press until the insert is flush with
  the post's top, then press a flat steel edge on it while it cools. Flush to 0.1 under; never proud (the board sits
  on the post).
- **Tray lugs** (my side of the interface with the light definition): four lugs on the board at the posts, dia 6.5
  cut back to r 37.4, **1.3 thick** (z 51.9 to 53.2), hole dia 2.4, 90 degree countersink dia 4.2.
- **Screw M2 x 6 flat head 92125A052** (head 4.0 x 1.2): 0.1 under flush in the lug. Through lug 1.3 and board 1.0:
  **3.7 mm of thread in the 4.0 mm insert.** Tip at z 47.2; hole bottom at z 46.2. 1.3 mm key. The tray locates on
  these four screws and clamps the board to the posts.
- **Board under a button press.** The board is held only at its four posts (49.4 mm square). 10 N at the centre
  bends it 0.23 to 0.39 mm (architecture 3.6; my plate formula gives 0.14 to 0.24). Room over the 10.5 mm pack:
  0.84 mm, so 0.45 or more is left. A 30 N poke bends it 0.4 to 1.2 mm: it may touch the pack's flat top lightly;
  no component is under the board's middle. Unchanged from r3. No support is added under the board: that room is the
  pack's room to swell.

## 7. Head to collar

- **M3 inserts 94459A130** in the collar's lobes at (+-16.0, +-26.5): the positions of the r3 nuts. Hole dia 4.0 x
  5.0 deep from the collar's top (z 37.0 to 32.0), printed straight. The r3 nut slots are deleted: nothing opens into
  the neck's bore any more.
- **The lobes go 1.0 deeper: bottom z 30.8** (r3: 31.8). A 5.0 deep hole in a 5.2 thick lobe would leave 0.2 of
  nylon. Now 1.2. The lobes are front and back, where no fingers go; 3.8 mm stays free over the drum's top.
- Nylon round each hole: 2.24 to the collar's edge, 2.96 to the neck's bore (boss rule 1.5: met).
- **Setting:** on the bare drum top, with its other inserts. Tip 92160A227. Flush with the collar's top or up to 0.1
  proud, never under: the steel spacer must sit on brass. Press a flat steel edge on it while it cools.
- **Screw: M3 x 8 socket head 91292A112**, stainless, 2.5 mm key, from inside the head, as r3. Under the head:
  washer 93475A210, the two-layer silicone washer, spacer M-S02. 3.64 mm of thread in the 4.3 mm insert; tip at
  z 33.4, hole bottom at 32.0.
- **Spacers M-S02 (steel, dia 5 x 2.95): kept.** They carry the screw's clamp from the washer to the brass insert,
  metal on metal with only the silicone washer between. Without them the nylon floor boss would be in the clamp and
  would relax when warm (brief 10.18 item 3).
- **Load path when the lid is lifted by the head:** hand, cap wall, four lips, four keys, base floor, floor bosses,
  washers, screw heads, screws, brass inserts, collar, neck. With fingers under the rim the first three drop out.
  49 N with shock on four inserts: 12 N each. Pull-out of an M3 heat-set insert in PA12 is about 300 N at 23 C and
  perhaps a third of that at 130 C (est., UNCONFIRMED): a factor of about 8.

## 8. Insulation

- **Closed-cell silicone sponge, 0.8 mm, plain back** (purchase line 24): one disc dia 53, in the floor's dia 54 x
  0.5 recess, in place of the aerogel disc. No fibres, no dust. 0.2 mm of air stays over it under the spreader
  plate. The silicone ring, the spreader plate and the foil tape under the floor stay as r3.
- **The pack's temperature**, with the heat balance of architecture 5.9. What changes is the layer over the neck's
  bore: aerogel 1.0 mm (0.021 W/m K) = 22 K/W; sponge 0.8 mm (0.06 to 0.08 W/m K) plus 0.2 mm of air = 8 to 10 K/W.
  The neck-to-pocket path rises from 13.9 to at most 16.9 to 17.4 mW/K. With the fan board at 90 C, the pocket at
  53 C and the head losing about 0.25 W/K to the air: **the pocket settles 0.4 to 0.5 K warmer (est.)**: 53.5 C at
  Medium, 56.5 C at Low. The 60 C pack keeps 2 to 4.5 K below its 58 C stop at Medium. The sponge's conductivity is
  from general data, UNCONFIRMED for this product.

## 9. Assembly order and service

Wire lengths and slack are unchanged from r3 (architecture 3.8, PARTS_PUCK "Wiring"): head cable 100 mm with 62 mm
of slack, folded in the front D-space; two supply wires 140 mm with 44 mm of slack, in the back D-space; the pack's
own 70 mm wires to terminal J2 at the back left. The cap carries no wire. Nothing of the closure enters the D-spaces
except the latch bar at the left rim (r 35.7 to 37.3, 180 to 218 degrees): keep the cable slack out of it.

**Building the head** (replaces steps B1 for the collar, C0 to C4 of architecture 6.4):

| Step | Do | Tool | Check |
|---|---|---|---|
| H0 | Bare parts first. Set 4 M3 inserts in the collar's lobes and 4 M2 inserts in the base's posts | Iron, tips, steel edge | Collar: flush to 0.1 proud. Posts: flush to 0.1 under. The cap drops onto the bare base and turns home with two fingers |
| H1 | Foil tape under the base's floor, cut open over the two slots. Base onto the collar, supply wires up the back slot, head cable up the front slot. At each boss: spacer, silicone washer, steel washer, M3 x 8 | 2.5 mm key | Base does not rock |
| H2 | Sponge disc into the recess, silicone ring round it, spreader plate on top, tape side up. Sponge plugs round the wires in both slots | Scissors | Plate lies flat |
| H3 | Board held beside the head on its cables. Supply wires into J3, head cable into J5. Meter on the pack, then its wires into J2. Pack into the pocket with its foam spacers | Meter, screwdriver | Lights run their start pattern |
| H4 | Board onto the posts, slack folded into the D-spaces, none at the left rim. Tray onto the board. 4 x M2 x 6 flat head | 1.3 mm key | Heads flush or under. Press the latch tab in and let go: it springs back |
| H5 | Button insert into the cap from above until its three lips click under the plate. Window ring into the cap (light definition) | - | Insert flush all round |
| H6 | Cap on: hold it with its USB opening 8 mm to the left of the socket as seen from the back (12 degrees clockwise of home, seen from above), lower it, turn it counter-clockwise until it clicks. USB cover in | - | Opening on the socket. Button clicks and comes back. No lift play, no tick when shaken |

**Service: changing the pack.** (1) USB cover out. (2) Fingernail into the groove under the rim at the cook's left,
push the tab toward the middle, turn the cap clockwise 8 mm, lift it off. (3) Four M2 screws out, tray off, board
lifted on its cables. (4) Pack wires out of J2 (press the terminal's button), pack out. (5) New pack: meter first,
wires in, pack in. (6) Board, tray, four screws. (7) Cap on as H6. No part is lost: the button stays in the cap.

## 10. Closing sections

### 10.1 Parts new, changed, deleted

| | Part | What |
|---|---|---|
| New shape and material | **M-G03 button** | TPU 95A black insert (section 5). Replaces the nylon button cap dia 47.4. Order 9 (3 each of 3 ring thicknesses) |
| Changed | **M-G02 cap** | Wall down to z 37.0; four pads with pockets; latch pad with slot and nail groove; plate 1.0 with a flat underside and the conical button hole. Deleted on it: seat bosses, countersinks, light slits, arc pockets, shadow line |
| Changed | **M-G01 base** | Four keys; latch bar and tab; posts with flats and M2 insert holes; rim cut-backs. Deleted on it: nut slots, the lip r 37.1 to 38.2 |
| Changed | **M-T01 drum top** (collar only) | Four insert holes dia 4.0 x 5.0; nut slots and bumps deleted; lobes to z 30.8 |
| Interface | **M-G06 light tray** (light definition) | Carries my 100 pads and four lugs (10.7) |
| New, bought | M3 insert **94459A130** x 4 (collar); M2 insert **94459A120** x 4 (posts); M2 x 6 flat head **92125A052** x 4 (tray); silicone sponge disc dia 53 x 0.8 (line 24) | BP numbers from the round's fastener table |
| Kept | M-S02 spacers x 4; M-G05 spreader plate; silicone ring and floor washers BP-57; M3 x 8 **91292A112** x 4 with washers 93475A210 | |
| Deleted | Button cap M-G03 (nylon); 4 black M2 x 8 cap screws and 4 M2 nuts (BP-59); 4 M3 collar nuts (BP-18); aerogel disc BP-56 | |

Cost against r3 (est.): about the same. Eight inserts and a TPU insert in; eight nuts, four black screws and the
large button cap out.

### 10.2 Parameter block for `proto/cad/p1/params_r4_head.py`

The block is `proto/docs/r4/head/mech_params.py` (dict `R4_HEAD`, every value with its comment). Copy it as it
stands; both scripts ran on it. Its keys: envelope (`head_r`, `z_under`, `z_top`, `board_r`, `board_z`); cap
(`cap_wall_r`, `cap_plate_z`, `cap_chamfer`, `cap_edge_R`, `pass_r`); closure (`turn_deg`, `turn_dir`, `key_deg`,
`key_w`, `key_tip_r`, `key_root_r`, `key_z`, `key_foot_r`, `pad_r_in`, `pocket_r`, `lip_z`, `lift_ramp`,
`lift_play`, `pocket_z`, `pad_top_z`, `entry_w`, `stop_wall`, `end_wall`, `base_rim_r`, `base_rim_r_pad`); latch
(`latch_deg`, `latch_root_deg`, `latch_beam`, `latch_tooth`, `latch_free_r`, `latch_slot_w`, `latch_pad_deg`,
`latch_pad_top_z`, `nail_groove`); plate support (`tray_pad_d`, `tray_pad_top_z`, `lug_xy`, `lug_d`, `lug_t`,
`lug_trim_r`); button (`btn_hole_r`, `btn_boss_r`, `btn_face_z`, `btn_pad`, `btn_ring`, `btn_section`,
`btn_lip_deg`, `btn_lips`, `switch_top_z`); fixing (`post_xy`, `post_d`, `post_top_z`, `post_trim_r`, `m2_insert`,
`m2_screw`); collar (`collar_xy`, `m3_insert`, `lobe_bottom_z`, `m3_screw`, `spacer`); insulation (`sponge`,
`recess`).

The whole block (identical to the file; `mech_sweep.py` and `mech_calc.py` ran on it):

```python
R4_HEAD = dict(
    # ---- envelope (unchanged from r3 / baseline)
    head_r=40.0,                 # head outer radius (dia 80)
    z_under=37.0,                # head underside = collar top
    z_top=54.6,                  # head top (127.6 mm above the seat plane): unchanged
    board_r=37.3,                # head board M-E01 outline radius (measured on the model)
    board_z=(50.9, 51.9),        # board underside, top face
    # ---- cap M-G02 (black MJF PA12): one cup
    cap_wall_r=(38.5, 40.0),     # side wall, 1.5 thick, from z_under to the top
    cap_plate_z=(53.6, 54.6),    # top plate 1.0 thick; its underside rests on the tray's pads (the cap's down stop)
    cap_chamfer=2.2,             # 45 deg chamfer of the top outer edge (the windows in it: light definition)
    cap_edge_R=0.3,              # edge break on the wall's bottom edge
    pass_r=37.7,                 # NOTHING of the cap below z 51.9 comes inside this radius (0.4 clear of the board)
    # ---- closure: 4 keys on the base, 4 pads with L-pockets in the cap's wall
    turn_deg=12.0,               # cap turn from "dropped on" to "locked"
    turn_dir="counter-clockwise to lock, seen from above (the drum locks clockwise)",
    key_deg=(54.5, 131.0, 229.0, 305.5),   # key centres on the base; mirror pairs about the x axis; NOT 180 deg symmetric (5.5 deg off): the cap goes on one way only
    key_w=8.0,                   # key width along the circle at r 38.3 (mm)
    key_tip_r=38.85,             # key tip radius: 0.35 short of the pocket floor
    key_root_r=34.0,             # key block runs in to this radius (it merges with the floor boss beside it)
    key_z=(39.9, 44.9),          # key's engaged part: underside (lift face), top
    key_foot_r=37.4,             # below key_z[0] the block stays inside this radius (the cap's lip passes outside)
    pad_r_in=37.7,               # pad = wall thickened inward to this radius
    pocket_r=39.2,               # pocket floor radius: 0.8 of skin left to the outside (r 40.0)
    lip_z=(37.0, 39.3),          # the pad's solid bottom band under the pocket: it hooks under the key; top at z 39.3 at the entry
    lift_ramp=(0.05, 0.6),       # lip top and key underside follow one helix: 0.05 mm per degree, 0.6 over the turn: lip top z 39.9 at the stop wall, 39.3 at the entry; key underside z 39.9 at its stop-side edge
    lift_play=0.0,               # play left when locked, nominal (print scatter: -0.3 = pressed onto the tray pads, to +0.3, est.)
    pocket_z=(39.3, 45.6),       # pocket: lip top to roof (0.7 above the key's top)
    pad_top_z=47.1,              # pad's top (1.5 of roof over the pocket), with a 45 deg lead-out above it
    entry_w=8.6,                 # entry channel width along the circle (key 8.0 + 0.3 per side)
    stop_wall=4.0,               # solid pad behind the pocket's closed end (the hard stop), along the circle
    end_wall=2.0,                # solid pad beyond the entry channel, along the circle
    base_rim_r=38.2,             # base floor rim: 0.3 inside the cap's wall
    base_rim_r_pad=37.4,         # base floor rim where a pad passes or sits: 0.3 inside the pad
    # ---- latch (printed on the base) and its pad on the cap
    latch_deg=180.0,             # tooth centre (the -x grip side; nothing hangs under the board there)
    latch_root_deg=218.4,        # the beam grows out of the flank of the post at 225 deg (beam in tension when the cap is forced open)
    latch_beam=(35.7, 37.3, 39.5, 49.5),   # beam r in, r out, z from, z to (1.6 thick, 10 high, 24.5 long from 218.4 to 180 deg)
    latch_tooth=(4.0, 10.0, 1.5, 5.0),     # tooth: width along the circle, height, depth in the slot, back rake deg
    latch_free_r=39.6,           # tooth tip radius with the cap off (0.4 beyond the slot floor: the preload)
    latch_slot_w=4.6,            # slot in the latch pad, along the circle
    latch_pad_deg=(173.0, 196.0),# latch pad on the cap (locked), z 37.0 to 50.5
    latch_pad_top_z=50.5,
    nail_groove=(8.0, 39.0, 38.5),   # groove in the latch pad's inner bottom edge: width, out to r, up to z (the nail goes in here)
    # ---- top plate support (pads are part of the light tray M-G06, stationary)
    tray_pad_d=2.0, tray_pad_top_z=53.6,   # round pads on the tray, their tops carry the cap's plate
    lug_xy=24.7, lug_d=6.5, lug_t=1.3,   # tray's four countersunk screw lugs at (+-24.7, +-24.7), on the board
    # ---- button M-G03 (TPU 95A black, pressed into the cap from above)
    btn_hole_r=(11.6, 12.4),     # conical hole in the plate: radius at z 53.6, at z 54.6
    btn_boss_r=6.0,              # the button: dia 12
    btn_face_z=54.1,             # its face: 0.5 under the head's top
    btn_pad=(2.0, 53.55),        # centre pad radius, bottom z (0.15 above the switch's top 53.4)
    btn_ring=(6.0, 11.5, 0.6, 53.65),   # flexing ring: r from, r to, thickness, underside z (its top z 54.25 = 0.35 under the head's top)
    btn_section=((0, 53.55), (2.0, 53.55), (2.0, 53.65), (11.5, 53.65), (11.5, 53.6), (11.6, 53.6), (12.4, 54.6), (11.85, 54.6), (11.5, 54.25), (6.0, 54.25), (6.0, 54.1), (0, 54.1)),   # the insert's section (r, z), revolved; printed 0.1 large on the cone
    btn_lip_deg=(100.0, 220.0, 340.0),   # the three snap lips (cap frame, locked): r 11.6 to 12.1, z 53.2 to 53.6, 4 long
    btn_lips=(3, 0.5, 0.4),      # snap lips under the plate: count, reach beyond the hole, thickness
    switch_top_z=53.4,           # SW1 (1.5 tall)
    # ---- board and tray fixing
    post_xy=24.7, post_d=8.0, post_top_z=50.9,
    post_trim_r=37.4,            # every post is cut back to this radius over its whole height (the cap's pads pass 0.3 outside); 0.82 of nylon is left outside the insert hole at the thinnest point
    lug_trim_r=37.4,             # the tray's screw lugs are cut back to the same radius
    m2_insert=("94459A120", 3.3, 4.7),   # part, hole dia, hole depth (from the post top)
    m2_screw=("92125A052", 6.0),         # M2 x 6 flat head, through lug 1.3 + board 1.0: 3.7 in the insert
    # ---- head to collar
    collar_xy=(16.0, 26.5),      # M3 inserts in the collar lobes at (+-16.0, +-26.5): as the r3 nuts
    m3_insert=("94459A130", 4.0, 5.0),   # part, hole dia, hole depth from the collar top z 37.0
    lobe_bottom_z=30.8,          # was 31.8: 1.2 of nylon under the 5.0 deep hole
    m3_screw=("91292A112", 8.0),         # M3 x 8 socket head: 3.64 of thread in the insert
    spacer=("M-S02", 5.0, 2.95),         # kept
    # ---- insulation
    sponge=(53.0, 0.8), recess=(54.0, 0.5),   # silicone sponge disc dia, thickness; floor recess dia, depth (0.2 of air over the disc)
)
```

### 10.3 Checks the model must pass

Measured on the real solids, smallest distance, not "no overlap".

| Id | What is measured | Limit |
|---|---|---|
| HEAD-M01 | Head top z | 54.60 +-0.01 |
| HEAD-M02 | Smallest radius of any cap solid below z 51.9 | 37.70 or more |
| HEAD-M03 | Largest radius of board, components (except J4), tray | 37.40 or less |
| HEAD-M04 | Sweep: cap lowered 17 mm at 12 degrees before home, then turned home in 1 degree steps, against board with every component, pack, base (tooth left out), tray: overlap | 0 at every step |
| HEAD-M05 | The same sweep: smallest distance to the board; to components; to the base; to the tray | 0.40; 0.28; 0.27; 0.30 or more |
| HEAD-M06 | Locked: radial overlap key over lip, each of four | 1.15 +-0.02 |
| HEAD-M07 | Locked: lip top to key underside, each of four | 0.00 to 0.02 (full face) |
| HEAD-M08 | Skin outside every pocket and the latch slot | 0.80 or more |
| HEAD-M09 | Cap wall and pads to the base's rim | 0.30 +-0.02 all round |
| HEAD-M10 | Cap turned 180 degrees: does it go down? | No: overlap with a key |
| HEAD-M11 | Latch tooth in its slot: radial depth; height; clearance along the circle | 1.5; 10.0; 0.3 each side |
| HEAD-M12 | Latch tooth pushed in 2.1 mm: clear of pack, wires, board parts | 0.3 or more |
| HEAD-M13 | Plate underside to every component outside the light zone and the button hole | 0.50 or more (L1), 0.70 others |
| HEAD-M14 | Plate underside to every tray pad top | 0.00 +-0.01 |
| HEAD-M15 | Every tray pad to every component | 0.60 or more |
| HEAD-M16 | Button pad to the switch's top | 0.15 +-0.01 |
| HEAD-M17 | Button insert to every other component; the same with the insert's centre lowered 0.4 | 0.70 or more; 0.25 or more |
| HEAD-M18 | Button face below the head's top | 0.50 +-0.01 |
| HEAD-M19 | M2 screw: thread in the insert; head under the lug's top | 3.7 +-0.1; 0 to 0.2 |
| HEAD-M20 | Nylon round each M2 insert hole | 0.80 or more at the flat, 2.3 elsewhere |
| HEAD-M21 | M3 insert hole: nylon below, to the collar's edge, to the bore | 1.2; 2.2; 2.9 or more |
| HEAD-M22 | M3 screw: thread in the insert; tip to hole bottom | 3.6 or more; 1.0 or more |
| HEAD-M23 | From outside, any direction, also from below: screw, nut, insert, key, latch bar visible | none (ray cast) |
| HEAD-M24 | Finger room on the grip sides, from r 40 in to r 28.5 | 8.0 high or more, as r3 |
| HEAD-M25 | Root radii on lip, key, tooth, stop wall | 0.5 or more |
| HEAD-M26 | STEP round trip of M-G01, M-G02, M-G03, M-T01 | every solid valid, volumes agree |

On arrival (for the guide): cap drops on and turns home with two fingers; it clicks; it cannot be turned back
without the nail; lifting the whole lid by a pinch on the cap shows no gap; button clicks and returns.

### 10.4 Changed assembly and service steps

Section 9 replaces architecture 6.4 steps B1 (collar part), C0 to C4 and the sentence "The head opens ... (four M2
screws on top)". Remedies to print in the guide:

- Cap will not turn home: rub the tray's pad tops on fine sandpaper laid flat, a few strokes at a time.
- Cap ticks when shaken: reprint the tray with pads 0.2 taller (a parameter).
- Cap rubs going on: sand the base's rim or the post flats lightly.
- Button stays down: shave 0.2 off the insert's centre pad with a knife.

### 10.5 Firmware rules

1. Debounce: a press counts after the switch has been closed for 30 ms; a release after 50 ms open.
2. From Off the fan starts only after a hold of 0.6 s. Short presses (under 0.6 s) step the speed. A hold of 2 s
   switches off (brief 10.19 item 2).
3. **Stuck button (drawer rule):** if the button is still held 5 s after the press began, the fan is off and the
   button is ignored until it has been open for 1 s. A utensil lying on the button can run the fan for 1.4 s at most.
4. **Filter counter reset** (brief 10.24 item 5): hold the button 10 s while USB power is present. The lid has no
   sensor for "off the pan"; on its charger it is off the pan. The stuck-button rule does not apply while USB power
   is present.

### 10.6 Risks and UNCONFIRMED

1. **Hooked overlap 1.15 mm**, not 2.0. Strength is in hand by calculation; the margin against a pinch with all
   print scatter at its worst is 0.25 mm.
2. **Fits of 0.3 to 0.4 mm between printed parts** where R1 advises 0.6 for moving parts. A first print may need
   sanding. JLC's stated +-0.3 on both parts could close a fit.
3. **The 0.8 mm skin** is under JLC's recommended 1.0 mm wall and is the most stressed place in a shock lift
   (10.3 MPa if only two keys carry). It may also show faintly on the outside as four patches.
4. **Latch bar and lip preload in nylon relax with heat and time** (est. to 30 to 40 %). Rattle behaviour is
   UNCONFIRMED until printed.
5. **TPU's stiffness** (26 to 70 MPa in data sheets) and the click's feel through 0.5 mm of TPU: UNCONFIRMED. Home
   print and try before ordering.
6. **Switch:** force grade, travel, the height of its body round the plunger, and its rating for a 30 N poke:
   UNCONFIRMED.
7. **M2 insert with 0.82 mm of nylon at the post's flat:** UNCONFIRMED; trial on a spare.
8. **Insert pull-out in PA12** hot, and the sponge's conductivity: UNCONFIRMED (general data).
9. The plate's sag between pads is a formula for a square plate, not a simulation. The pad field is generous.
10. All nylon values at 60 to 70 C are estimates.

### 10.7 Requests to the other definition (light and port)

1. **Radius rule.** Everything that stands still (tray, light chamber walls, shroud) stays inside r 37.4 at every
   height, except the USB socket and its shroud inside the port zone. Everything on the cap below z 51.9 (window
   ring's hoop, cover's tether) stays outside r 37.7.
2. **The tray carries** my 88 + 12 pads (dia 2.0, tops z 53.6 +-0.1, `mech_tray_pads.json`) on a floor or web of
   its own design, and four lugs as in section 6, cut back at r 37.4. The pads take 30 N on 3 mm2 (10 MPa): no
   foamed or hollow print there.
3. **Cap's angle.** The cap comes down 12 degrees clockwise of home, then turns. The USB opening is 8 mm to the side
   of the socket until the turn. The cover must be out, and its tether must not catch, while the cap is lowered and
   turned. The cap's wall passes the socket's corners at 0.29 mm.
4. **My pads near the port:** they reach 75.9 degrees (locked) and 106.6 degrees (lowering), up to z 47.1, at
   r 37.7 to 38.5. They stay outside the port zone by 0.4 and 2.0 mm. The cover's toggle bar behind the wall must
   stay within 78 to 102 degrees below z 47.1.
5. **Foil tape** under the plate only over the light chambers (r 33 or more): not where the plate rests on pads.
6. **Light leak:** the button insert is black TPU, 0.45 mm at its thinnest. The light chambers' inner walls (r 33)
   must keep the LEDs' light from the head's middle.
7. **Plate underside** is flat at z 53.6 everywhere, also over the chambers.

### 10.8 Questions for the lead, each with my recommendation

1. **Overlap 1.15 mm instead of 2.0 (brief 10.19 item 1).** The board blocks anything deeper. Recommend: accept
   option C. The alternative with full-thickness hooks (E) shows four L-shaped seams on the head's side.
2. **Skin 0.8 mm outside the pockets.** Recommend: accept and ask JLC to confirm. With a 1.0 skin the overlap falls
   to 0.95.
3. **Button as a TPU insert, visible disc dia 24.8, button face dia 12.** Recommend: accept; the nylon dish cannot
   click and a gapped button cannot be sealed. The soft ring may touch a transistor under an off-centre 30 N poke.
4. **A 10 mm ball and a 3 mm rod can press the button.** Recommend: accept, with firmware rules 2 and 3. A ball
   stays off only with an opening under 5 mm.
5. **Turn 12 degrees, counter-clockwise to lock.** Recommend: accept.
6. **Height: 132.80 mm worst case with the design glass; 133.53 with the most unfavourable glass.** The tray adds one
   printed tolerance. Recommend: accept (10.15 asks for the design glass).
7. **About 100 pads on the tray.** The tray becomes a spacer for the top plate as well as a light part. Recommend:
   accept; four pads fail by a factor of 5.
8. **Collar lobes 1.0 deeper (z 30.8).** Recommend: accept; needed for the insert's blind hole.
9. **Post flats leave 0.82 mm round the M2 insert.** Recommend: accept with the trial; the pads must pass.
10. **Fits of 0.3 to 0.4 mm and the sanding remedies of 10.4.** Recommend: accept for P1 and say so in the guide.
