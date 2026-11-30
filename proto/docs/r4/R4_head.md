# Round r4: the head's mechanics. Design definition

**Revision B, closed (30 November 2026).** Revision A (first draft) went through three reviews: `R4_head_review.md`
(general), `R4_head_review_physics.md` (strength and physics), `R4_head_review_hands.md` (founder's eye, user's hands).
Every finding is settled in `R4_head_closing.md`; the lead's rulings of brief 10.31 are applied. **The model follows
this revision.** Nothing here has been built or printed.

**What changed from revision A (short record):**

| Topic | Revision A | Revision B | Why |
|---|---|---|---|
| Foot | Cap wall down to z 37.0 | The base keeps a full-diameter **foot** z 36.5 to 38.5 (2.0 thick); the cap ends 0.5 above it (shadow line) | Brief 10.31 item 1; general review 3 (1.5 foot = 13.2 MPa) |
| Closure height | Lips z 37.0 to 39.9, keys 39.9 to 44.9 | Lips z 39.0 to 41.9, keys 41.9 to 49.0 (taller) | The foot takes the lowest 2 mm (general review 2); physics F2 |
| Latch | Tooth on a curved 1.6 mm spring bar | **Separate bolt M-G09** sliding radially in a guide of the base, square flanks; a spring tongue only pushes it out | General review 1, physics F1: the bar pulled the tooth out at 0.12 to 0.50 N m |
| Release | Fingernail in a groove under the rim | **Hex key (1.3 or 1.5 mm) pushed up through a 2.0 mm hole in the foot** | The foot closes the nail's path (general review 2) |
| Hard stops | Four key flanks (one carries first: 23 to 48 MPa) | The **bolt is the first stop in both directions**; the keys' stop walls are a second stop 0.3 mm behind | Physics F2 |
| Lip / key face | Flat | **20 degree cone**: a lift pulls the lip inward and centres the cap | General review 9, physics F3 |
| Pinch backing, wires | Base rim r 38.2 at z 37.0 to 38.5 | **Rim wall** on the base, 1.0 thick, z 38.5 to 44.5, 0.3 inside the cap: backs the wall and fences the wire slack | General review 2, hands review 3 |
| Up-down fit | Lip ramp, sanding | **Select fit:** the home-printed tray in three pad heights | Physics F4 |
| Plate pads | 88 + 12 | **20 + 12** (10.31 item 5: 0.1 left under 30 N) | Brief 10.31 item 5 |
| Button | Section with a thin centre; 4.2 N/mm claimed | Stiff centre r 4.5, ring 0.45 (about 0.5 N/mm, est.); switch grade 2.5 N recommended; three centre-pad lengths (select fit) | General review 5, physics F6, hands review 2 |
| USB socket | Bore passes the nose at 0.29 | **Relief r 38.9** in the bore over the arc that sweeps the nose | Physics F5 |
| Pad end wall | 2.0 (pad 0.19 from the shroud) | 1.7 (0.48) | General review 4 |
| Spreader plate M-G05 | unchanged | Cut back to x -30.5 for abs(y) under 9.0 (the bolt's guide) | General review 11 |

Starting point: `R4_head_baseline.md`. Rulings: brief 10.15, 10.18, 10.19, 10.23, 10.26, 10.28, **10.31**. The light
and the USB port are in `R4_head_light_port.md` (revision B, closed).

Scripts and sketches (all in `proto/docs/r4/head/`; all re-run for revision B):

| File | What it does |
|---|---|
| `mech_measure_r3.py` -> `mech_board_parts.json` | Measures the r3 head and every component of the board on the model |
| `mech_params.py` | Every number of this definition as one python dict (section 10.2 is its copy) |
| `mech_sweep.py` -> `mech_sweep.log`, `mech_sweep.json` | Lowers the cap and turns it home against the board, pack, base (foot, rim wall, keys, bolt guide, bolt pushed in, port shroud) and tray; static checks of the base against every board part |
| `mech_calc.py` -> `mech_calc.txt`, `mech_calc.json`, `mech_tray_pads.json` | Hand calculations: height, closure, bolt, foot, fit, plate, button, heat |
| `mech_sketch.py` -> `mech_sketch.png` | Three sketches: section through a key and the bolt, plan of the closure, section of the button |

Frame: the lid frame of `proto/cad/p1/params.py`: r from the axis, z up, mm; z 0 = the glass's outer surface at r 46;
angles counter-clockwise from +x seen from above; +y (90 degrees) is the back with the USB-C port; -y (270) faces the
cook; 180 degrees is the cook's left. "(est.)" = estimate by calculation. "UNCONFIRMED" = nobody has checked it on a
real part or a data sheet. Nylon = MJF PA12: stiffness 1700 MPa at 23 C, about 1000 MPa at 60 to 70 C (est.), yield
about 30 MPa at 60 to 70 C (est.).

## 1. In plain words

- **The head stays the same size.** Dia 80, top at z 54.6 (127.6 mm above the pan-rim seat plane). Worst case with the
  design glass: 132.80 mm (limit 133.0).
- **The head is two black parts you see:** the cap (top, chamfer and side wall) and, under it, a thin full-diameter
  foot of the hidden base. Between them one even 0.5 mm shadow line. Fingers that lift the lid by the head lift on
  the foot, which is screwed to the drum top. The cap's lock only has to hold the cap.
- **The lock.** The board (a full disc of r 37.3) leaves the cap a ring 2.3 mm wide. Four stout keys on the base reach
  outward into four pockets in the cap's wall, 0.8 mm of wall stays outside each pocket. The cap drops on and turns 12
  degrees counter-clockwise. The key's underside and the pocket's lip are a shallow cone: when the cap is pulled up,
  the lip is pulled inward onto the key, so the cap centres itself and cannot slide off. Hooked overlap 1.15 mm; 0.85
  mm with both prints at their worst (the lead asked 0.8).
- **The latch is a small separate bolt.** It slides in and out in a slot of the base at the cook's left and snaps into
  a pocket of the cap's wall when the cap is home: a click. The twist of the hand pushes on its square side, which
  goes straight into the base. Nothing can push it out of its pocket. It is the cap's hard stop in both directions.
- **To open the head** (only to change the battery): push the short end of a 1.3 mm or 1.5 mm hex key up into the small
  hole under the head at the cook's left, turn the cap clockwise 8 mm, lift it off.
- **Strength (est.):** 5 N m of twist gives 12.5 MPa on the bolt (17 MPa if every size is at its worst, under the 30
  MPa yield). The drum's own 1.3 N m gives 3.2 MPa. A 45 N lift on the foot gives 2.4 MPa. A 45 N lift through the cap
  gives 1.3 to 2.5 MPa on the lips.
- **No rattle, by a select fit.** The light tray is a home print of minutes. It is printed in three pad heights; the
  founder fits the tallest one with which the cap still turns home and clicks. The board on its posts is the spring.
- **The top plate rests on 32 pads** of the tray (20 between the parts, 12 round the button). A 30 N press anywhere
  leaves 0.18 mm or more over every part.
- **The button is a soft, sealed TPU insert** with a stiffer centre, home-printed. With the 2.5 N switch grade it clicks
  at 2.6 to 3.2 N (est.). Three centre-pad lengths are printed; the founder fits the one that clicks soonest without
  being held down.
- **Screws and nuts:** four M2 inserts in the base's posts hold the board and the tray; four M3 inserts in the collar
  hold the base. No nut is left in the head. Nothing of a screw shows from outside.

## 2. The stack and the height

Every layer from the collar's top to the head's top, on the axis side of the pack. Nominal values. Unchanged from
revision A; the foot hangs outside the collar and does not enter the stack.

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
| Outside the collar (r 35.6 to 40.0): the base's foot | 2.0 | 36.5 | 38.5 |

**Worst case** by the method of architecture 3.1: only tolerances that add height count, each at its worst.

| Tolerance | Adds |
|---|---|
| Lower lid with the design glass (3.0 to 3.2 mm) / with the most unfavourable glass the ruling allows | +3.5 / +4.226 |
| Hub, machined | +0.10 |
| Lower drum, printed | +0.30 |
| Drum top with neck, printed | +0.30 |
| Head base, printed: floor underside to post tops | +0.30 |
| Head board | +0.10 |
| Tray pad height: the tallest of the three select-fit trays is +0.2, plus 0.1 of home printing | +0.30 |
| Cap plate thickness 1.0, printed | +0.30 |
| **Worst case, design glass** | **132.80 mm** (limit 133.0) |
| **Worst case, most unfavourable glass** | **133.53 mm** (as ruled in 10.31 item 6: the design glass counts) |

Checked with `mech_calc.py` block 1.

## 3. The closure

Sketches 1 and 2 in `head/mech_sketch.png`. The concept (keys of the base in pockets of the cap's wall) is revision A's,
accepted in 10.31; its lowest 2 mm moved up over the foot, its latch replaced, its faces coned.

### 3.1 Why keys in pockets (unchanged reasoning)

The board is a full disc of r 37.30 and is screwed down before the cap goes on. Nothing of the cap below z 51.9 may come
inside r 37.7. The cap has the ring r 37.7 to 40.0 for its wall and its lock. Any radial hook must fit wall (0.8) +
overlap + clearance into 2.3 mm. Option E of revision A (full-thickness hooks in L-slots) still gives 2.3 of overlap
but shows four L-shaped seams; with the foot of 10.31 it would also break the even shadow line. Not taken.

**Can the twist-lock be made sound in 2.3 mm? Yes, with three changes**, all in this revision: (1) the lift of the
lid goes into the foot, not through the lock (10.31 item 1); (2) the latch and the hard stop are a guided bolt whose
square flank cannot be pushed out; (3) the lip and the key meet on a cone, so that a lift centres the cap and the
overlap cannot shrink under load. What stays thin: the 0.8 skin outside the pockets (ruled, 10.31 item 1).

### 3.2 The base M-G01 (hidden; black MJF PA12)

| Feature | Size |
|---|---|
| Floor | Inside r 35.6: z 37.0 to 38.5, on the collar (as r3). Recess dia 54 x 0.5 for the sponge |
| **Foot** | r 35.6 to 40.0, underside z 36.5, top z 38.5 (2.0 thick); R1.0 on the lower outer edge. Its inner face at r 35.6 stands 0.4 outside the collar's edge (r 35.2) |
| Capillary break | A groove in the foot's top face under the cap's wall: r 38.7 to 39.6, 0.5 deep, sharp edges. Water drawn into the shadow line stops at its outer edge |
| **Rim wall** | 1.0 thick, z 38.5 to 44.5, outer face r 38.2 (0.3 inside the cap's wall); r 37.4 (0.3 inside the pads) over every arc a pad passes or sits on: from 12 degrees clockwise of each pad's locked position to its locked end, plus 1 degree each side. Merges into the keys, the posts, the bolt guide and the port shroud. **Interrupted from -33 to +33 degrees**, where the pack's +x end stands (its corners reach r 37.68 at +-27.2 degrees; the sweep found the wall touching them): there the pack fills the space and no wire lies. It backs the cap's wall against a pinch and keeps the wire slack inside |
| Four keys | At **54.5, 131.0, 229.0, 305.5 degrees**, 8.0 mm along the circle, from r 34.0 out to **r 38.85**. Engaged part: underside z **41.9** at r 37.7 at the key's stop-side edge, falling **20 degrees** toward the tip (z 41.48 at r 38.85) and following the lip's helix (0.05 mm per degree); top z **49.0**. **Above z 46.1 the key's inner face steps out to r 36.0** (terminal J3 under the board reaches r 35.7 from z 46.4 over the key at 54.5 degrees; same on all four). Below the underside the block stays inside r 37.4 down to the floor. Each key merges into the floor screw boss beside it. R0.5 at every root |
| **Bolt guide** | A block r 31.0 to 37.4, 168 to 192 degrees, z 38.5 to 50.4, merged into the floor, the foot and the rim wall. A pocket 5.3 wide through it radially (0.15 a side to the bolt), from z 40.3 up, open at the top. A front roof r 36.6 to 37.4, z 50.0 to 50.4 (the bolt's outward stop). A slot through the floor under the pocket for the bolt's release tab, joining the release hole |
| **Release hole** | Dia 2.0 at r 37.0, 180 degrees, straight up through the foot into the guide's floor slot. Seen only from below |
| **Spring tongue** | Printed with the base: 1.2 thick (r 31.6 to 32.8), 8.0 high (z 41.5 to 49.5), 20 long, rooted on the guide block's back and running clockwise; its free end bears on the bolt's inner end. 0.3 N with the bolt out, 1.2 N riding, 1.5 N released (est.). It is a spring only: no twist reaches it |
| Posts | Four, dia 8, at (+-24.7, +-24.7), tops z 50.9, each cut to a flat at r 37.4 over its whole height (the pads pass from z 39.0 to 51.5). M2 insert 94459A120 (BP-71) in each (section 6) |
| Port shroud | `R4_head_light_port.md` B2 (its owner) |

### 3.3 The bolt M-G09 (new part; black MJF PA12, ordered with the base, 2 pieces)

| Feature | Size |
|---|---|
| Body | 5.0 along the circle, 9.5 high (z 40.4 to 49.9), from r 33.0 to its tip at **r 39.0 when out**. 0.2 x 45 degree edge breaks on the tip's two vertical edges; a 1.0 x 45 degree chamfer on the top outer edge |
| Outward stop | A step 0.4 high on the top inside r 36.6 (z 49.9 to 50.3) meets the guide's front roof: the tip stops at r 39.0, **0.2 short of the slot's floor**. The 0.8 skin is never pushed |
| Travel | 1.6 inward: tip at r 37.4 (0.3 inside the latch pad's inner face r 37.7) |
| Release tab | Under the body from r 36.0 to 37.9, z 38.9 to 40.4, in the guide's floor slot. Its outer lower edge is a 45 degree face from (r 37.0, z 38.9) to (r 37.9, z 39.8): the hex key pushed up at r 37.0 meets it and drives the bolt in |
| Fit | Slides in the guide's 5.3 pocket. Put in from above before the board; the board (z 50.9) keeps it in |

### 3.4 The cap M-G02 (black MJF PA12): one cup

| Feature | Size |
|---|---|
| Wall | r 38.5 to 40.0 from **z 39.0** (0.5 over the foot: the shadow line) to the plate. R0.3 edge break on the bottom outer edge |
| Plate | z 53.6 to 54.6, 1.0 thick, flat underside; chamfer, window slots, foil, corner fillet: light definition |
| Four pads | The wall thickened inward to r 37.7 (2.3 in all), z 39.0 to **50.7**, 45 degree lead-out to (r 38.5, z 51.5). Each runs from 4.0 mm (stop wall) clockwise of the pocket to **1.7 mm** (end wall) beyond the entry channel. Locked spans: 42.1 to 75.4, 118.6 to 151.9, 216.6 to 249.9, 293.1 to 326.4 degrees |
| Pocket | From the inside to r 39.2 (**0.8 skin**), from the lip's top to the roof at **z 49.5**; along the circle from 4.3 mm clockwise of the key's centre (locked) to the entry channel |
| Entry channel | 8.6 wide (key 8.0 + 0.3 a side), open down to the cap's bottom edge, at the pocket's counter-clockwise end |
| Lip | The pad's bottom band under the pocket, r 37.7 to 40.0. Its top: a **cone falling 20 degrees outward** (0.42 lower at r 38.85 than at r 37.7), and a helix rising 0.05 mm per degree: **z 41.3 at r 37.7 at the entry, 41.9 at the stop** |
| Key stop gap | With the bolt on its closing flank, each key's flank stands **0.3 mm** (at r 38.3) short of its stop wall (4.0 of solid pad) |
| **Latch pad** | Wall thickened to r 37.7 from **171.5 to 197.5 degrees** (locked), z 39.0 to 50.7 with the same lead-out. A 45 degree chamfer 1.0 on its bottom inner edge (it pushes the bolt in when the cap is lowered). **Bolt slot** at 180 degrees: **5.3 wide** (0.15 a side), r 37.7 to 39.2 (0.8 skin), z 40.2 to 50.1 |
| USB relief | The bore cut back to **r 38.9** (wall 1.1) from 94 to 110 degrees (locked), from the wall's bottom (z 39.0) to z 51.2, opening into the plug opening: the strip of wall that passes the socket's nose while the cap is lowered and turned (the anchor recess, 0.5 deep, lies inside it where they meet) |
| Radii | R0.5 where the lip's top meets the pocket floor, in every pocket corner and at the slot's flanks. 0.5 x 45 degree lead-in on every pad's bottom inner edge |

Clearances for MJF (assembly fits, used a few times in the product's life): pad to board 0.4; pad to rim wall 0.3;
wall to rim wall 0.3; key tip to pocket floor 0.35; key to entry channel 0.3 a side; key top to roof 0.5; bolt to its
slot 0.15 a side, tip to slot floor 0.2; bolt to its guide 0.15 a side. Fits under R1's 0.6: sanding remedies in 10.4.

The cap goes on **one way only**: the keys are 5.5 degrees off 180-degree symmetry (3.7 mm at the rim, more than the
0.3 of play in an entry channel).

### 3.5 The turn and the stops

- **12 degrees** (8.05 mm at the wall), **counter-clockwise to lock** (10.31 item 2). The hand that unlocks the drum
  (counter-clockwise) turns the cap toward its stops; the hand that locks the drum (clockwise) turns it toward the bolt's
  other flank. Both are hard faces now.
- **Closing direction (unlocking the drum):** the bolt's clockwise flank meets the slot's flank first. The keys meet
  their stop walls 0.3 mm later: under a 5 N m abuse they share once the bolt and its guide have given 0.3 mm or one
  face has bedded in by hundredths of a millimetre.
- **Opening direction (locking the drum):** the bolt's other flank meets the slot's other flank. The flanks are square
  and the bolt runs in a radial guide: a tangential push cannot move it inward. Only the hex key can.
- The bolt drops into its slot 0.3 mm before its closing contact (the slot's clearance): it always clicks before the cap
  stops, whatever the print scatter of the keys' stop walls (+-0.3).
- The lip ramp pulls the cap down onto the tray's pads over the last degrees (section 3.7).

### 3.6 Strength (est., `mech_calc.py` blocks 2 and 3; nylon at 60 to 70 C)

| Load | Where | Stress | Against |
|---|---|---|---|
| 5 N m either way (abuse) = 130 N at r 38.35 | Bolt flank, 1.1 x 9.5 = 10.4 mm2 | **12.5 MPa**; 17.2 if every size is at its worst (0.8 engaged) | 12 MPa shock rule; 30 MPa yield at 60 to 70 C |
| Drum lock 1.3 N m hot dry / 1.0 N m | Bolt flank | 3.2 / 2.5 MPa | 3 MPa long; these last a second |
| 5 N m | Bolt in bending at the guide's lip / in shear / on the guide's pocket wall | 3.1 / 2.7 / 6.9 MPa | 12 MPa |
| 5 N m | Guide block at its root (14.2 x 6.4 with the pocket) | 4.2 MPa | 12 MPa |
| 5 N m, if a key carries after the 0.3 gap | One key's stop face 1.15 x 7.3 = 8.4 mm2 / two keys | 15.5 / 7.8 MPa | 30 MPa yield |
| Lift 45 N through the cap (a hand gripping the head's sides), cone 20 deg | Lip bearing, four / two keys | 1.3 / 2.5 MPa | 12 MPa |
| | Lip band bent by the cone's inward pull (4.1 / 8.2 N per key) | 3.7 / 7.4 MPa (band only, est.) | 12 MPa |
| | Skin 0.8 above the lip (revision A's method) | 5.1 peak (four keys share: the cone centres the cap); 10.3 if two | 12 MPa |
| Lift 45 N on the foot (fingers under the rim, two hands, 15 mm contact) | Foot overhang beyond the rim wall, 2.0 thick / under the capillary groove, 1.5 thick | 2.4 / 2.6 MPa | 12 MPa |
| Bolt spring tongue at rest (0.4 mm) | Tongue root | 3.1 MPa at 23 C (1.8 at 60 to 70 C); a spring, not a load path | 3 MPa long |

**The hooked overlap:** 1.15 nominal; **0.85 with the key's tip 0.15 short and the pad 0.15 wide** (MJF +-0.3 on a
diameter). Revision A's lower values (0.55 to 0.68 off-centre, 0.25 with a pinch) came from the cap sitting off-centre
in its 0.3 of radial play. The cone removes that under any lift: to slide outward the lip must move down, against the
lift; the lift pulls it inward until it is centred. At rest the lip ramp's preload (section 3.7) centres it as well.

**Lifting the lid by the head can never pull the cap off:** fingers under the rim lift on the foot, which is screwed to
the collar; a hand gripping the cap's sides lifts through four coned lips under four solid keys.

### 3.7 What stops rattle and play

- **Up and down: select fit.** Four printed sizes set the cap's height (base, board, tray pads, cap): +-0.45 likely,
  +-0.80 worst (physics review). The tray is a home print of minutes, so the founder prints it with pad tops at **z
  53.4, 53.6 and 53.8** and fits the tallest with which the cap turns home with a firm, easy turn and clicks. That
  leaves 0 to 0.2 mm of interference, taken by the board on its four posts and the plate (about 50 N/mm, est.): 0 to
  10 N of preload, up to 0.2 N m more to close. FR-4 does not creep; the PETG pads under 0.1 MPa do not either.
- **Sideways:** the cone, under the lip ramp's preload, centres the cap on its keys. A deliberate sideways push larger
  than that preload's grip moves the cap up to 0.3 mm until its wall meets the rim wall (hard), and the cone brings it
  back. UNCONFIRMED whether 0.3 mm can be felt; a 0.2 rim gap is the remedy if it can (sanding may then be needed).
- **Turning:** the bolt in its 5.3 slot: 0.3 mm (0.45 degree) between its two flanks, held by the preload's friction.
- The cap weighs about 14 g with the window segments (est.).

### 3.8 A 30 N pinch on the cup

The cup alone is soft (a 1.5 mm ring of dia 80 at 60 C changes its diameter by tens of millimetres under 30 N, est.;
in the lit arcs the window slots also cut the plate from the wall). It does not rely on itself: from z 39.0 to 44.5 the
wall meets the base's rim wall after 0.3 (0.6 at the worst fit), everywhere except over the pack's end (-33 to +33
degrees), where it meets the pack's corners after 0.8; its top edge meets the tray's baffles and end walls
through the window segments after 0.3 to 0.6 (light definition A2). Under a pinch-and-lift the cone draws any bulged
key's lip back inward (3.6).

### 3.9 The sweep (`mech_sweep.py`, results in `mech_sweep.log`)

Proxy solids of the revision B cap (wall from z 39.0, pads with pockets and entry channels, latch pad with its slot,
USB relief, the plug opening, the TPU button) and base (floor, foot, rim wall with its cut-backs, posts with flats,
keys to z 49.0, bolt guide with its pocket, the bolt pushed in, the port shroud with its band and window), against the
real board model (56 components beyond r 36.0 or above z 52.5 one by one), a disc of the board's radius, the pack and
the tray's envelope (walls and baffles to z 53.4). Cones and the ramp are drawn flat at their most intruding level.
The cap is lowered 17 mm in 15 steps at 12 degrees before home, then turned home in 1 degree steps.

The full sweep ran before the last three corrections (key step at J3, brow at z 50.95, relief widened to 94 degrees); each of them only moves material away, so its numbers stand as lower bounds, and the quick re-run (`HEAD_SWEEP_QUICK=1`, `mech_sweep_quick.log`) checked the rest on the final numbers.

| Against | Overlap | Smallest distance | Where / note |
|---|---|---|---|
| Board disc | 0 at every step | **0.400 mm** | Pads passing the board's edge |
| Components (56 tested one by one) | 0 at every step | **0.288 mm** | J4, the USB socket, while the cap is lowered (this run had the relief from 99.8 degrees); with the relief widened to 94 degrees (quick re-run, `mech_sweep_quick.log`): **0.532 mm** |
| Pack | 0 at every step | 0.820 mm | Cap's wall at the pack's corners |
| Base (foot, rim wall, keys, guide, bolt pushed in, shroud) | 0 at every step | 0.279 mm | Key in its entry channel |
| Tray envelope (walls to z 53.4) | 0 at every step | 0.200 mm | Plate over the walls (the foil is 0.1 of it) |
| Button to the switch / to every other part | 0 | 0.150 / 0.700 mm | Pre-travel by design |
| Plate (r 12.5 to 33) to the nearest part | 0 | 0.500 mm (E1-L1 2.2uH) | |
| **Static** (quick re-run on the final numbers): base to every board component except J4 / shroud's window to J4's shell / base to the pack | 0 | 0.298 mm (E1-J3 WAGO 2060-452) / 0.050 / 1.059 mm | Found and corrected on the way: the rim wall on the pack's corners (now interrupted at -33 to +33 degrees); the raised key at 54.5 degrees on terminal J3 (now stepped out to r 36.0 above z 46.1) |
| **Locked:** cap to the bolt (out) / to the shroud / to the base | 0 | 0.125 / 0.300 mm; lowered (12 deg clockwise): 0.300 / 0.279 mm | Bolt 0.15 a side and 0.2 at its tip by design (the proxy's sectors read 0.13); to the base: each key's flank 0.3 short of its stop wall, by design |

## 4. The top plate

- **Plate:** z 53.6 to 54.6, 1.0 thick, flat underside (so the cap can turn on its supports).
- **Support: 20 pads plus 12 seat pads** on the tray M-G06 (dia 2.0, tops at the select-fit height, standing on the
  board between its parts, each 0.6 or more from every part; positions in `head/mech_tray_pads.json`). `mech_calc.py`
  block 4 adds pads until a 30 N press anywhere leaves 0.15 mm (10.31 item 5 asks 0.1): the worst places are Q13 and U3
  (0.18 left, pads 12.2 mm apart) and L1 (0.22). The 12 seat pads at r 14.4 round the button are the button's height
  datum. All can be joined to the tray's hoop by spokes 1.5 wide between the parts (general review, `rh_spokes.txt`).
- **The plate rests on the pads**: they are the cap's down stop. A press goes pad, board, posts; the parts move with
  the board.
- **Over the lit arcs** (r 33 to 38.5) the window slots cut the plate from the wall (physics F8): the plate's edge
  there is carried by the window segments in compression, and under a press it lands on the tray's walls and baffles
  after 0.2 (tops z 53.4 under the foil at 53.5). The LEDs keep 0.4 or more.
- A 30 N press bends the board itself 0.4 to 0.7 mm (section 6); the plate follows it on its pads.

## 5. The button

Height available over the switch: 54.6 - 53.4 = 1.2 mm. Neighbours under the face: Q2 (r 5.21) and Q6 (r 5.92), 1.0
tall (1.1 at most); C16, R27, R28, R46 lower (general review, `rh_geom.txt` block 2).

**Choice: the sealed TPU 95A insert (10.31 item 3)**, revised so that it is what was calculated. Revision A's section
had a centre thinner than its ring (0.45 under 0.6): it was not a stiff centre, and the membrane came out 0.14 to 1.09
N/mm, about ten times softer than claimed (general review 5). Softer is not bad here: the force then hardly depends on
the stack's scatter, and the button can never hold the switch down. The two reviews' fixes are combined:

| | Revision B |
|---|---|
| Section M-G03 (r, z), revolved | (0, 53.55) (1.5, 53.55) (1.5, 53.6) (4.5, 53.6) (4.5, 53.8) (11.5, 53.8) (11.5, 53.6) (11.6, 53.6) (12.4, 54.6) (11.85, 54.6) (11.5, 54.25) (6.0, 54.25) (6.0, 54.1) (0, 54.1) |
| Stiff centre | r 0 to 4.5, 0.5 to 0.55 thick; centre pad r 0 to 1.5, 0.15 above the switch's top (53.4) |
| Face | dia 12 at z 54.1: **0.5 under the head's top**; visible disc dia 24.8 |
| Ring | r 4.5 to 11.5, **0.45 thick** (three 0.15 layers), underside z 53.8 |
| Stiffness | about **0.5 N/mm** (0.2 to 1.4 over TPU's E 26 to 70 MPa and a ring of 0.40 to 0.55, est.; the boss is not rigid) |
| **Switch grade** | **2.5 N recommended** (a parts-list value of SW1, no layout change; which grade the board carries is UNCONFIRMED): click at **2.6 to 3.2 N** with the select fit. With the 1.6 N grade: 1.7 to 2.3 N (under the brief's 2 N at the low end) |
| **Select fit** | Three inserts with the centre pad's bottom at **z 53.40, 53.55, 53.70** (gap 0.0, 0.15, 0.30). Fitted after the tray's select fit (which moves the plate). The founder fits the one that clicks soonest without being held down |
| Never held down | At the worst stack (pad 0.81 into the switch) the ring pushes 1.1 N (est.): under either grade |
| Travel to the click | 0.30 to 0.50 mm with the select fit; the face's underside over Q2 and Q6 has 0.60 to 0.70: 0.10 or more left |
| 30 N poke | The centre on the switch; the switch takes it (its rating UNCONFIRMED, as r3) |
| Drawer | A flat object bridges the dish. A 10 mm ball or a 3 mm rod reaches the face like a finger: the firmware's 0.6 s hold, stuck-button rule and 45 min auto-off (10.5) protect the battery |
| Water | Sealed: no gap; the cone seat wedges tight (printed 0.1 large). The fill test of 10.3 (HEAD-M33) checks it |
| Wobble | A soft button tilts under an off-centre press (hands review 2, est. 2 to 10 degrees). **Home-print test before the cap is ordered, pass / fail:** press 3 mm off centre with a fingertip: it clicks; the far edge stays below the head's top; the face does not feel spongy before the click. Printed beside it: a variant with face dia 14 and ring r 7.0 to 11.5 |
| Fallback if both fail | Option B of revision A (a hard nylon button dia 12 on a printed three-arm flexure, arms 2.0 thick, under a hole with 0.3 of gap): clicks best, but the gap at the bottom of the dish is not sealed: the guide then says "wipe the head, do not rinse it". The lead names it now (closing file) so that it is not decided after the order |
| Print | Flat, face down on a textured bed, 0.15 layers, home printer with TPU 95A (JLC3DP's TPU has a 1.2 mm smallest wall: general review 13). The founder's printer must take TPU: UNCONFIRMED |

Three snap lips under the plate, r 11.6 to 12.1, z 53.2 to 53.6, 4 mm long, at 100, 220 and 340 degrees: unchanged.

## 6. Board and tray fixing

- **Posts** on the base: four, dia 8, under the board's holes at (+-24.7, +-24.7), tops at z 50.9, each cut to a flat
  at r 37.4 over its whole height. (Physics F9 proposed the flat only above z 46.2: not possible, the pads pass the
  posts from z 39.0 up.) The M2 nut slots of r3 are deleted.
- **M2 insert 94459A120 (BP-71)** in each post: hole dia 3.3 x 4.7 deep from the top, printed straight. Nylon at the
  flat: **0.82** to the hole, about 0.6 beyond the knurl (OD 3.7, est.) (ruled, 10.31 item 6). **Order two bases**
  (hands review 10) and practise first on a home-printed block with 3.3 and 4.0 holes. Set the insert, then shave any
  bulge of the flat with a knife until the cap drops on.
- **Setting:** on the bare base, before anything else. Iron with tip 92160A311, press until flush with the post's top,
  then press a flat steel edge on it while it cools. Flush to 0.1 under; never proud.
- **Tray lugs:** four, dia 6.5 cut back to r 37.4, 1.3 thick (z 51.9 to 53.2), hole dia 2.4, 90 degree countersink
  dia 4.2.
- **Screw M2 x 6 flat head 92125A052** (head 4.0 x 1.2, **1.3 mm hex key**): 3.7 mm of thread in the insert. **Turn it
  until the head is flush, then stop** (about 0.05 N m; 16 MPa on the PETG; a full 0.15 N m would crush the lug,
  general review 12). The board needs no clamp: the cap's preload presses it onto the posts.
- **The board goes in with a slide** (port definition B2): lower it 1.2 mm toward the cook, slide it back until its
  edge meets the shroud's band. To lift it out: slide it 1.2 mm toward the cook first. A moulded arrow and the word
  SLIDE on the tray's top near the back (hidden under the cap).
- **Board under a button press:** 10 N at the centre bends it 0.14 to 0.39 mm; 30 N 0.4 to 0.7 (est.). Room over the
  pack 0.84. Unchanged from r3.

## 7. Head to collar

- **M3 inserts 94459A130 (BP-70)** in the collar's lobes at (+-16.0, +-26.5): hole dia 4.0 x 5.0 deep from the collar's
  top, printed straight. The r3 nut slots are deleted. **The lobes go 1.0 deeper: bottom z 30.8** (ruled 10.31 item 6).
- Nylon round each hole: 2.24 to the collar's edge, 2.96 to the neck's bore, 1.2 below.
- **Setting:** on the bare drum top. Tip 92160A227. Flush to 0.1 proud, never under (the steel spacer sits on brass).
- **Screw: M3 x 8 socket head 91292A112** (stainless, 2.5 mm key) from inside the head: washer 93475A210, the two-layer
  silicone washer, spacer M-S02. 3.64 mm of thread; tip z 33.36, hole bottom z 32.0.
- **Spacers M-S02 (steel, dia 5 x 2.95): kept** (clamp metal on metal, brief 10.18 item 3).
- **Load path of a lift by the head:** fingers, foot, floor, floor bosses, washers, screw heads, screws, inserts,
  collar. 49 N with shock on four inserts: 12 N each; pull-out about 100 N hot (est., UNCONFIRMED): factor about 8.

## 8. Insulation

- **Closed-cell silicone sponge, 0.8 mm** (purchase line 24): one disc dia 53 in the floor's recess, instead of the
  aerogel disc. Pocket 0.4 to 0.5 K warmer (est.): 53.5 C at Medium. Unchanged from revision A (confirmed by the
  physics review: 53.4 to 53.7 C).
- **The foil tape under the base's floor is a disc of dia 70** (inside the collar ring): it cannot show under the foot
  (hands review 9).
- The silicone ring on the outer floor and the spreader plate M-G05 are **cut back to x -30.5 for abs(y) under 9.0**:
  the bolt's guide stands there (general review 11). M-G05 is a JLCCNC laser-cut part: its DXF changes.

## 9. Assembly order and service

Wire lengths and slack as r3. Nothing of the closure enters the D-spaces except the keys (r 34.0 and out) and the bolt's
guide at the cook's left; the rim wall keeps the slack inside r 37.2.

**Building the head:**

| Step | Do | Tool | Check |
|---|---|---|---|
| H0 | Practise one insert in a home-printed block. Set 4 M3 inserts in the collar's lobes and 4 M2 inserts in the base's posts | Iron, tips, steel edge | Collar: flush to 0.1 proud. Posts: flush to 0.1 under; shave a bulging flat |
| H0b | Bolt into its guide from above; push it in with a finger and let go: it springs out | - | It slides freely; sand its sides if not |
| H1 | Foil disc dia 70 under the base's floor, cut open over the two slots. Base onto the collar, supply wires up the back slot, head cable up the front slot. At each boss: spacer, silicone washer, steel washer, M3 x 8 | 2.5 mm key | Base does not rock |
| H2 | Sponge disc into the recess, silicone ring round it, spreader plate on top, tape side up (both cut back at the bolt's guide). Sponge plugs round the wires in both slots | Scissors | Plate lies flat |
| H3 | Blacken the board's underside strip beside the socket and its edge over the socket with a permanent marker (light definition B3). Board held beside the head on its cables. Supply wires into J3, head cable into J5. Meter on the pack, then its wires into J2. Pack into the pocket with its foam spacers | Marker, meter, screwdriver | Lights run their start pattern |
| H4 | Slack folded into the D-spaces, inside the rim wall. **Board lowered 1.2 mm toward the cook onto the posts, slid back until it stops.** Tray (first the middle pad height) onto the board, 4 x M2 x 6 flat head: flush, then stop | 1.3 mm key | Run a finger round the board's edge: no wire outside the rim wall |
| H5 | Button insert (middle pad length) into the cap from above until its three lips click. Window segments, foil strips and USB cover into the cap (light definition C4) | - | Insert flush all round |
| H6 | Cap on: USB opening 8 mm to the left of the socket seen from the back (12 degrees clockwise of home seen from above), lower it, turn counter-clockwise until it clicks | - | Turns home with a firm, easy turn; clicks; no tick when shaken; does not turn back |
| H7 | **Select fits.** Tray: if the cap ticks or lifts, the next taller tray; if it will not turn home, the next lower. Then button: the insert that clicks soonest without being held down | 1.3 mm key, hex key for the release | As H6; the button clicks at a light press and returns |

**Service: changing the pack.** (1) Cable out of the port. (2) The hex key's short end up into the hole under the head
at the cook's left; push; turn the cap clockwise 8 mm; lift it off (cover, segments and button stay in it). (3) Four
M2 screws out, tray off. (4) **Board slid 1.2 mm toward the cook, then lifted** on its cables. (5) Pack wires out of J2
(press the terminal's button), pack out. (6) New pack: meter first, wires in, pack in. (7) Board lowered 1.2 forward,
slid back; tray; four screws flush. (8) Finger round the edge for wires. Cap on as H6.

## 10. Closing sections

### 10.1 Parts new, changed, deleted

| | Part | What |
|---|---|---|
| **New** | **M-G09 latch bolt** | Black MJF PA12, 5.0 x 9.5 x 6.0 with step and release tab; order 2 with the base (0.3 g, est. under 1 USD) |
| New shape and material | **M-G03 button** | TPU 95A black insert, home-printed (section 5); 3 pad lengths x 2 face sizes for the trial |
| Changed | **M-G02 cap** | Wall from z 39.0; four raised pads with coned lips and pockets; latch pad with the bolt slot; USB relief; plate 1.0 with the conical button hole. Deleted on it: seat bosses, countersinks, light slits, arc pockets, r3 shadow line |
| Changed | **M-G01 base** | Foot dia 80 x 2.0 with capillary groove and release hole; rim wall; four keys to z 49.0; bolt guide with spring tongue; posts with flats and M2 insert holes. Deleted: nut slots, the r3 lip. **Order 2** |
| Changed | **M-T01 drum top** (collar) | Four insert holes dia 4.0 x 5.0; nut slots deleted; lobes to z 30.8 |
| Changed | **M-G05 spreader plate** | Cut back to x -30.5 for abs(y) under 9.0 (new DXF); the silicone ring cut the same way with scissors |
| Interface | **M-G06 light tray** (light definition) | Carries the 20 + 12 pads; printed in three pad heights; four lugs |
| Bought | M3 insert **94459A130 (BP-70)** x 4; M2 insert **94459A120 (BP-71)** x 4; M2 x 6 flat head **92125A052** x 4; silicone sponge dia 53 x 0.8 (line 24) | |
| Kept | M-S02 spacers x 4; silicone ring and floor washers BP-57; M3 x 8 **91292A112** x 4 with washers 93475A210 | |
| Tool (lead to rule) | One **1.3 mm hex key** (for the M2 flat heads and the release); a 1.5 mm key also opens the latch | |
| Deleted | Nylon button cap M-G03 (r3); 4 black M2 x 8 cap screws and 4 M2 nuts (BP-59); 4 M3 collar nuts (BP-18); aerogel disc BP-56; revision A's latch bar | |

**Cost of the head against r3 (est., one lid, lead's note B7):**

| | r3 | r4 revision B |
|---|---|---|
| Cap (MJF) | about 9 USD (with slits, bosses) | about 9 USD (one cup, similar volume) |
| Base (MJF) | about 7 USD | about 8 USD each, **two** ordered: 16 USD (the spare is for a cracked post) |
| Button | MJF cap dia 47.4, about 2 USD | TPU home print: under 0.1 USD |
| Bolt | - | under 1 USD (MJF, with the base) |
| Light | three resin arcs, about 5 USD | tray and three segments in white PETG: about 0.15 USD; a spool 0.5 kg (about 15 USD) if none is at home |
| Fasteners | 4 black M2 x 8, 4 M2 nuts, 4 M3 nuts | 4 M3 + 4 M2 inserts, 4 M2 x 6 flat heads (packs of 50 bought for the whole lid) |
| Tools added | - | soldering iron tips (10.18, whole lid); a 1.3 mm hex key (est. 3 USD) |
| **Head, per lid** | about 23 USD | about 19 USD; **in cash for one build** about 40 USD with the spare base and the spool |

### 10.2 Parameter block for `proto/cad/p1/params_r4_head.py`

The block is `proto/docs/r4/head/mech_params.py` (dict `R4_HEAD`, every value with its comment). Copy it as it stands;
`mech_sweep.py`, `mech_calc.py` and `mech_sketch.py` ran on it. The whole block, identical to the file:

```python
R4_HEAD = dict(
    # ---- envelope (unchanged from r3 / baseline)
    head_r=40.0,                 # head outer radius (dia 80)
    z_under=37.0,                # collar top = the base's underside inside r 35.6
    z_top=54.6,                  # head top (127.6 mm above the seat plane): unchanged
    board_r=37.3,                # head board M-E01 outline radius (measured on the model)
    board_z=(50.9, 51.9),        # board underside, top face
    # ---- B: the base's FOOT (brief 10.31 item 1): full diameter, the fingers lift on it
    foot_z=(36.5, 38.5),         # B: underside z 36.5 outside foot_inner_r (2.0 thick: general review 3), top face z 38.5
    foot_inner_r=35.6,           # B: inside this radius the base's underside stays at z 37.0 (0.4 clear of the collar's edge r 35.2)
    foot_edge_R=1.0,             # B: round on the foot's lower outer edge
    moat=(38.7, 39.6, 0.5),      # B: capillary break in the foot's top under the cap's wall: r from, r to, depth (sharp edges)
    release_hole=(37.0, 180.0, 2.0),   # B: hole through the foot from below for the 1.3 or 1.5 mm hex key: r, angle, dia
    # ---- B: the base's RIM WALL: pinch backing of the cap's wall and fence for the wire slack (hands review 3)
    rim_wall=(1.0, 38.5, 44.5),  # B: thickness, z from, z to; its outer face at base_rim_r (base_rim_r_pad where a pad passes or sits)
    rim_wall_gap_deg=(-33.0, 33.0),   # B: no rim wall over the pack's +x end (its corners reach r 37.68 at +-27.2 deg; the sweep found 0.000 to the pack): there the pack fills the space and no wire lies
    base_rim_r=38.2,             # 0.3 inside the cap's wall
    base_rim_r_pad=37.4,         # 0.3 inside the pads
    # ---- cap M-G02 (black MJF PA12): one cup
    cap_wall_r=(38.5, 40.0),     # side wall, 1.5 thick
    cap_bottom_z=39.0,           # B: the wall ends 0.5 over the foot: the even shadow line of 10.31 item 1
    cap_plate_z=(53.6, 54.6),    # top plate 1.0 thick; its underside rests on the tray's pads (the cap's down stop)
    cap_chamfer=2.2,             # 45 deg chamfer of the top outer edge (the window slots in it: light definition)
    cap_edge_R=0.3,              # edge break on the wall's bottom outer edge
    pass_r=37.7,                 # NOTHING of the cap below z 51.9 comes inside this radius (0.4 clear of the board)
    usb_relief=(38.9, 94.0, 110.0, 39.0, 51.2),   # B: relief in the cap's bore over the strip that passes the socket's nose while the cap is lowered and turned: r, from deg, to deg (locked), z from (the wall's bottom), z to; it opens into the plug opening (80.2 to 99.8 deg, z 45.6 to 52.9); wall 1.1 behind it (physics F5)
    # ---- closure: 4 keys on the base, 4 pads with L-pockets in the cap's wall
    turn_deg=12.0,               # cap turn from "dropped on" to "locked"
    turn_dir="counter-clockwise to lock, seen from above (the drum locks clockwise)",
    key_deg=(54.5, 131.0, 229.0, 305.5),   # key centres on the base; NOT 180 deg symmetric (5.5 deg off): the cap goes on one way only
    key_w=8.0,                   # key width along the circle at r 38.3 (mm)
    key_tip_r=38.85,             # key tip radius: 0.35 short of the pocket floor
    key_root_r=34.0,             # key block runs in to this radius (it merges with the floor screw boss beside it)
    key_step=(46.1, 36.0),       # B: above z 46.1 the key's inner face steps out to r 36.0: terminal J3 under the board (r 35.7, from z 46.4) stands over the key at 54.5 deg (the static check found 0.000)
    key_z=(41.9, 49.0),          # B: key underside at r 37.7 at its stop-side edge (raised 2.0 over the foot), key top (taller: 7.1 at r 37.7, 7.5 at the tip)
    cone_deg=20.0,               # B: key underside and lip top are a cone that falls 20 deg toward the outside (the key's tip hangs 0.42 lower than at r 37.7): a lift pulls the lip INWARD and centres the cap (general review 9 asked 30; 20 keeps the lip band under 12 MPa with two keys)
    key_foot_r=37.4,             # below the key's underside the block stays inside this radius (the cap's lip passes outside)
    pad_r_in=37.7,               # pad = wall thickened inward to this radius
    pocket_r=39.2,               # pocket floor radius: 0.8 of skin left to the outside (10.31 item 1)
    lip_z=(39.0, 41.3),          # B: the pad's bottom band: from the cap's bottom edge to its top at r 37.7 at the entry
    lift_ramp=(0.05, 0.6),       # lip top and key underside follow one helix: 0.05 mm per degree, 0.6 over the turn
    lift_play=0.0,               # nominal; print scatter is taken up by the tray's select fit (tray pad tops 53.4 / 53.6 / 53.8) and the board's spring
    pocket_z=(41.3, 49.5),       # B: pocket: lip top at the entry to the roof (0.5 over the key's top)
    pad_top_z=50.7,              # B: pad's top (1.2 of roof), 45 deg lead-out to (38.5, 51.5)
    entry_w=8.6,                 # entry channel width along the circle (key 8.0 + 0.3 per side)
    stop_wall=4.0,               # solid pad behind the pocket's closed end, along the circle
    key_stop_gap=0.3,            # B: the keys reach their stop walls 0.3 mm (at r 38.3) AFTER the bolt has reached its closing flank: the bolt is the first hard stop, the keys the second
    end_wall=1.7,                # B: was 2.0: the pad at 54.5 deg ends 0.48 from the port shroud (general review 4)
    # ---- B: latch = a separate BOLT M-G09 sliding radially in a guide of the base (replaces the spring bar's tooth)
    latch_deg=180.0,             # bolt centre (the cook's left; nothing hangs under the board there)
    bolt=(5.0, 9.5, 33.0, 39.0, 40.4),     # B: width along the circle, height, inner end r, tip r (bolt out), underside z  -> z 40.4 to 49.9; a release tab hangs under it to z 38.9 (r 36.0 to 37.9)
    bolt_travel=1.6,             # B: pushed in by 1.6 the tip is at r 37.4: 0.3 inside the latch pad's inner face
    bolt_chamfer=1.0,            # B: 45 deg chamfer on the bolt's top outer edge (the latch pad's bottom pushes it in when the cap is lowered); 0.3 on its tip's vertical edges
    bolt_shoulder_r=36.6,        # B: outward stop: a 0.4 high step on the bolt's top inside r 36.6 meets the guide's front roof (r 36.6 to 37.4, z 50.0 to 50.4): the tip stops at r 39.0, 0.2 short of the slot floor (the skin is never pushed)
    guide=(31.0, 37.4, 168.0, 192.0, 38.5, 50.4),   # B: guide block on the base: r from, r to, from deg, to deg, z from, z to; pocket 5.3 wide (0.15 a side), open at the top (the board above keeps the bolt in)
    guide_pocket_w=5.3,
    spring_tongue=(1.2, 8.0, 20.0),        # B: printed tongue of the base behind the bolt, running clockwise from the guide (r 31.6 to 32.8): thickness, height, free length; 0.3 N with the bolt out, 1.5 N pushed in; a spring only: the twist never reaches it
    release_ramp=((37.0, 38.9), (37.9, 39.8)),   # B: 45 deg face on the release tab's outer lower edge (bolt out): the hex key pushed up through release_hole meets it at z 38.9; about 1.8 mm more moves the bolt in 1.6 (check HEAD-M12)
    latch_pad_deg=(171.5, 197.5),          # B: latch pad on the cap (locked), z 39.0 to 50.7 like the other pads
    latch_slot=(5.3, 40.2, 50.1),          # B: slot for the bolt: width along the circle (0.15 a side), z from, z to; r 37.7 to 39.2 (0.8 of skin)
    latch_pad_top_z=50.7,
    # ---- top plate support (pads are part of the light tray M-G06, stationary)
    tray_pad_d=2.0, tray_pad_top_z=53.6,   # round pads on the tray; their tops carry the cap's plate
    tray_select=(53.4, 53.6, 53.8),        # B: the founder prints the tray with three pad heights and fits the tallest with which the cap turns home, clicks and does not tick (physics F4)
    tray_wall_top_z=53.4,                  # B: tray walls and baffles stand 0.1 under the foil (the plate rests on the same part's pads)
    lug_xy=24.7, lug_d=6.5, lug_t=1.3,     # tray's four countersunk screw lugs at (+-24.7, +-24.7), on the board
    # ---- button M-G03 (TPU 95A black, home-printed, pressed into the cap from above)
    btn_hole_r=(11.6, 12.4),     # conical hole in the plate: radius at z 53.6, at z 54.6
    btn_boss_r=4.5,              # B: the stiff centre (face disc) r 0 to 4.5, 0.5 to 0.55 thick
    btn_face_r=6.0,              # the button's face: dia 12
    btn_face_z=54.1,             # its face: 0.5 under the head's top
    btn_pad=(1.5, 53.55),        # B: centre pad radius, bottom z (0.15 above the switch's top 53.4); select fit: 53.40 / 53.55 / 53.70
    btn_ring=(4.5, 11.5, 0.45, 53.80),     # B: flexing ring: r from, r to, thickness, underside z (top 54.25 = 0.35 under the head's top); about 0.8 N/mm (est.)
    btn_section=((0, 53.55), (1.5, 53.55), (1.5, 53.6), (4.5, 53.6), (4.5, 53.8), (11.5, 53.8), (11.5, 53.6), (11.6, 53.6), (12.4, 54.6), (11.85, 54.6), (11.5, 54.25), (6.0, 54.25), (6.0, 54.1), (0, 54.1)),   # B: the insert's section (r, z), revolved; printed 0.1 large on the cone
    btn_lip_deg=(100.0, 220.0, 340.0),     # the three snap lips (cap frame, locked): r 11.6 to 12.1, z 53.2 to 53.6, 4 long
    btn_lips=(3, 0.5, 0.4),      # snap lips under the plate: count, reach beyond the hole, thickness
    switch_top_z=53.4,           # SW1 (1.5 tall); B: grade 2.5 N recommended (lead to rule)
    # ---- board and tray fixing
    post_xy=24.7, post_d=8.0, post_top_z=50.9,
    post_trim_r=37.4,            # every post is cut back to this radius over its whole height (the pads pass 0.3 outside from z 39.0 to 51.5)
    lug_trim_r=37.4,             # the tray's screw lugs are cut back to the same radius
    m2_insert=("94459A120", 3.3, 4.7),   # BP-71: part, hole dia, hole depth (from the post top)
    m2_screw=("92125A052", 6.0),         # M2 x 6 flat head, through lug 1.3 + board 1.0: 3.7 in the insert; flush, then stop (about 0.05 N m)
    # ---- head to collar
    collar_xy=(16.0, 26.5),      # BP-70 M3 inserts in the collar lobes at (+-16.0, +-26.5): as the r3 nuts
    m3_insert=("94459A130", 4.0, 5.0),   # part, hole dia, hole depth from the collar top z 37.0
    lobe_bottom_z=30.8,          # was 31.8: 1.2 of nylon under the 5.0 deep hole
    m3_screw=("91292A112", 8.0),         # M3 x 8 socket head: 3.64 of thread in the insert
    spacer=("M-S02", 5.0, 2.95),         # kept
    spreader_notch=(30.5, 9.0),  # B: the spreader plate M-G05 and the silicone ring are cut back to x -30.5 for |y| < 9.0 (the bolt's guide stands there)
    # ---- insulation
    sponge=(53.0, 0.8), recess=(54.0, 0.5),   # silicone sponge disc dia, thickness; floor recess dia, depth (0.2 of air over the disc)
    foil_disc=70.0,              # B: the foil under the base's floor is a disc of dia 70 (inside the collar): it cannot show under the foot (hands review 9)
)
```

### 10.3 Checks the model must pass

Measured on the real solids, smallest distance, not "no overlap". Rows HEAD-M27 onward are new in revision B; each
answers a review finding so that it cannot come back.

| Id | What is measured | Limit |
|---|---|---|
| HEAD-M01 | Head top z | 54.60 +-0.01 |
| HEAD-M02 | Smallest radius of any cap solid below z 51.9 | 37.70 or more |
| HEAD-M03 | Largest radius of anything stationary: below z 51.9 (board, components except J4, base's posts, tray's lugs) / above z 51.9 (tray) | 37.40 or less / 38.20 or less (general review 10) |
| HEAD-M04 | Sweep: cap lowered 17 mm at 12 degrees before home, then turned home in 1 degree steps, against board with every component, pack, base (foot, rim wall, keys, guide, bolt pushed in, port shroud), tray: overlap | 0 at every step |
| HEAD-M05 | The same sweep: smallest distance to the board; components; base; tray | 0.40; 0.28; 0.27; 0.20 or more |
| HEAD-M06 | Locked: radial overlap key over lip, each of four | 1.15 +-0.02 |
| HEAD-M07 | Locked: lip top to key underside along the cone, each of four | 0.00 to 0.02 (full face) |
| HEAD-M08 | Skin outside every pocket and the bolt slot | 0.80 or more |
| HEAD-M09 | Cap wall to the rim wall, and pads to the rim wall's cut-backs | 0.30 +-0.02 all round |
| HEAD-M10 | Cap turned 180 degrees: does it go down? | No: overlap with a key |
| HEAD-M11 | Bolt out in its slot: tip to slot floor; flank clearance each side; bolt to guide each side | 0.20; 0.15; 0.15 (+-0.02) |
| HEAD-M12 | Bolt pushed in 1.6: tip to the latch pad's inner face; clear of pack, wires, board parts. A dia 1.3 rod pushed up 2.0 mm above the foot's top through the release hole moves it in 1.6 or more | 0.30 or more; yes |
| HEAD-M13 | Plate underside to every component outside the light zone and the button hole | 0.50 or more (L1), 0.70 others |
| HEAD-M14 | Plate underside to every tray pad top (middle tray) | 0.00 +-0.01 |
| HEAD-M15 | Every tray pad to every component | 0.60 or more |
| HEAD-M16 | Button pad to the switch's top (middle insert) | 0.15 +-0.01 |
| HEAD-M17 | Button insert to every other component; the same with the centre lowered 0.5 | 0.70 or more; 0.10 or more |
| HEAD-M18 | Button face below the head's top | 0.50 +-0.01 |
| HEAD-M19 | M2 screw: thread in the insert; head under the lug's top | 3.7 +-0.1; 0 to 0.2 |
| HEAD-M20 | Nylon round each M2 insert hole | 0.80 or more at the flat, 2.3 elsewhere |
| HEAD-M21 | M3 insert hole: nylon below, to the collar's edge, to the bore | 1.2; 2.2; 2.9 or more |
| HEAD-M22 | M3 screw: thread in the insert; tip to hole bottom | 3.6 or more; 1.0 or more |
| HEAD-M23 | From outside, any direction, also from below: screw, nut, insert, key, bolt visible (ray cast). Exempt: the bolt's release tab seen straight up through the release hole | none |
| HEAD-M24 | Finger room on the grip sides: from the foot's underside (z 36.5) down to the drum top, r 35.6 to 40 | 9.5 high or more |
| HEAD-M25 | Root radii on lip, key, bolt flanks, guide, stop wall | 0.5 or more |
| HEAD-M26 | STEP round trip of M-G01, M-G02, M-G03, M-G09, M-T01, M-G05 | every solid valid, volumes agree |
| HEAD-M27 | Shadow line: cap's bottom edge to the foot's top, all round | 0.50 +-0.02 |
| HEAD-M28 | Foot: thickness outside r 35.6; under the capillary groove | 2.0; 1.5 or more |
| HEAD-M29 | Combined sweep with the light and port parts: cap with window segments, cover and strap, against the shroud, tray, board (general review 4) | 0.30 or more (pads to the shroud 0.45 or more) |
| HEAD-M30 | Cap's bore to the USB socket's nose while the cap is lowered and turned, board slid 0.2 back | 0.40 or more (physics F5) |
| HEAD-M31 | Spreader plate and silicone ring to the bolt's guide | 0.50 or more (general review 11) |
| HEAD-M32 | Rim wall: present on every arc where no key, post, guide or shroud stands, z 38.5 to 44.5, except -33 to +33 degrees; to the pack 0.3 or more (hands review 3) | yes |
| HEAD-M33 | Cone angle of key underside and lip top; key's tip lower than its root | 20 +-1 degrees; 0.42 +-0.03 |
| HEAD-M34 | Bolt's closing flank meets the slot before any key meets its stop wall, by | 0.30 +-0.02 (at r 38.3) |
| HEAD-M35 | Base (keys, guide, bolt, rim wall, posts) to every component under the board (J2, J3, J5, D20, U5 ...) and to the pack | 0.30 or more (J3 0.30 measured on the proxy) |

On arrival (for the guide): the bolt slides freely in its guide; the cap drops on and turns home with a firm, easy
turn; it clicks; it cannot be turned back without the hex key; lifting the whole lid by a pinch on the cap shows no
gap; the button clicks and returns; a dish of water on the button for 10 minutes leaves a tissue under the plate dry;
coloured water wiped along the shadow line does not reach the floor (hands review 8).

### 10.4 Remedies to print in the guide

- Cap will not turn home: the next lower tray (select fit); if the lowest does not, sand the rim wall or the post flats.
- Cap ticks when shaken: the next taller tray.
- Bolt sticks in its guide: sand its two long sides on fine paper laid flat.
- Bolt does not click into its slot: sand its tip's two vertical edges.
- Button stays down: the next shorter insert. Button needs a hard press: the next longer insert.
- Board will not slide home under the shroud's brow: two strokes of fine paper under the brow (light definition B2).

### 10.5 Firmware rules (for the firmware job)

1. Debounce: a press counts after the switch has been closed for 30 ms; a release after 50 ms open.
2. From Off the fan starts only after a hold of 0.6 s; during that hold the front arc fades up (the cook sees the
   press being taken, hands review 6). Short presses step the speed. A hold of 2 s switches off.
3. **Stuck button:** if the button is still held 5 s after the press began, the fan is off and the button is ignored
   until it has been open for 1 s. A utensil lying on the button can run the fan for 1.4 s at most.
4. **Auto-off** (brief 10.31 item 4): the fan switches off by itself after 45 minutes without a button press.
5. **Filter counter reset** (brief 10.24 item 5): hold the button 10 s while USB power is present. The stuck-button
   rule does not apply while USB power is present.
6. Status by blinking, not by a steady colour (hands review 6): low battery = the front white arc blinks twice every
   10 s; change filter = three amber dashes blink at 1 Hz for 10 s after switching on; charge full = the front arc
   breathes once, then dark. Light levels: light definition C5.

### 10.6 Risks and UNCONFIRMED

1. **Bolt at 5 N m: 12.5 MPa nominal, 17.2 at the worst sizes** (over the brief's 12 MPa shock rule, under the yield).
   Under the drum's own twist 3.2 MPa. The lead rules (closing file).
2. **Hooked overlap 0.85 at the worst prints** relies on the cone centring the cap; a cone of 20 degrees centres
   against dry nylon friction (0.2 to 0.36), not if the faces are oily and stiff (UNCONFIRMED).
3. **Skin 0.8** under JLC's 1.0 mm MJF wall (ruled; ask JLC3DP); may show faintly as four patches.
4. **Fits of 0.15 to 0.4 mm between MJF parts**: the bolt in its guide (separate parts, sanding remedy).
5. **The select fits** need the founder to print three trays and three button inserts (minutes each).
6. **Switch grade, travel, plunger size and 30 N rating** of SW1: UNCONFIRMED. The 2.5 N grade is a lead ruling.
7. **TPU's stiffness and the soft button's feel and tilt:** UNCONFIRMED until the home print; fallback named.
8. **M2 insert with 0.82 mm of nylon at the post's flat:** trial on a block; spare base ordered.
9. **Insert pull-out in PA12 hot, the sponge's conductivity:** UNCONFIRMED (general data).
10. All nylon values at 60 to 70 C are estimates; the plate's sag is a formula, not a simulation.
11. **A 0.3 mm sideways shift** of the cap under a hard side push may be felt (3.7).

### 10.7 Interface with the light definition (settled)

1. **Radius rule.** Stationary parts: inside r 37.4 below z 51.9 (except the USB socket and its shroud), inside r 38.2
   above z 51.9. Cap parts below z 51.9: outside r 37.7.
2. **The tray carries** 20 + 12 pads (dia 2.0, tops at the select-fit height) on spokes, and four lugs cut back at
   r 37.4. Its walls and baffles stand to z 53.4. It is printed in three pad heights.
3. **Cap's angle.** Lowered 12 degrees clockwise of home, then turned. The cover stays in the cap (it lies within the
   wall's 1.5 mm); a plugged cable stops the turn.
4. **Pads near the port:** the pad of the key at 54.5 degrees ends at 75.4 degrees locked (end wall 1.7): 0.48 from the
   shroud's side face.
5. **Foil tape** only under the plate over the light chambers, not where it rests on pads.
6. **The USB relief** (r 38.9, 94 to 110 degrees, z 39.0 to 51.2) starts at x 2.7: clear of the strap notch (x -2.2 to
   2.2); where it meets the anchor recess (x up to 4.5, r 39.0) the recess is the deeper of the two.
7. **Plate underside** flat at z 53.6 everywhere.

### 10.8 Questions of revision A: settled

All ten questions of revision A were ruled in brief 10.31 or settled in `R4_head_closing.md`. What remains for the lead
is in that file's section "For the lead".
