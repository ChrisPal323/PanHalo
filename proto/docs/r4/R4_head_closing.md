# Round r4: the head. Closing revision (30 November 2026)

Closes `R4_head.md` (mechanics) and `R4_head_light_port.md` (light and USB port): both are now **revision B, closed**.
Inputs: the two revision A files, their scripts, the three reviews (`R4_head_review.md` general, 14 findings;
`R4_head_review_physics.md`, 10 findings; `R4_head_review_hands.md`, 11 findings; all three complete with their
verdicts when this revision started), brief 10.15 to 10.31 and `LEAD_NOTES.md` section B.

**How it was checked.** Every changed number was recomputed with the definitions' scripts, updated and re-run:
`head/mech_params.py` (the parameter block), `head/mech_calc.py` -> `mech_calc.txt` (closure, bolt, foot, fit, plate
pads, button), `head/mech_sweep.py` -> `mech_sweep.log` (revision B proxies of cap and base, including the port shroud,
swept against the real board model, the pack and the tray; static checks of the base), `head/mech_sketch.py` ->
`mech_sketch.png` (looked at), and two new light scripts, `head/light_mc_closing.py` and `head/light_mc_tune.py`
(the physics review's Monte Carlo, used unchanged, with the white mask, the real window, the baffles' translucency).
Classes: B = blocker, M = major, m = minor (as each review classed them).

## 1. Every finding and its decision

### 1.1 The blockers first

| Finding | Decision | What changed (section, numbers) or the proof |
|---|---|---|
| General 1 (B) and physics F1 (B): the latch's curved bar is bent, not in tension; a greasy cap opens at 0.12 to 0.50 N m | **Accepted; concept replaced** | The spring bar no longer carries anything. **New part M-G09: a bolt 5.0 x 9.5 that slides radially in a guide block of the base** (r 31.0 to 37.4, 168 to 192 degrees), square flanks, 0.15 a side in its slot (R4_head 3.2, 3.3). A twist pushes it along the circle into the guide: no force component can move it inward. A 1.2 mm printed tongue only pushes it out (0.3 to 1.5 N). Both reviews' own fixes (a radial pocket or a backstop 0.2 mm from a printed-in-place tooth) need 0.2 mm gaps inside one MJF part, which fuse in the powder (R1 asks 0.6 for moving printed parts): hence a separate part. 5 N m: 12.5 MPa bearing, 3.1 MPa bending, 4.2 MPa in the guide's root (`mech_calc.txt` 2) |
| General 2 (B): the foot of 10.31 item 1 undoes the closure's lowest 2 mm, its release and its pinch backing | **Accepted; solved in the design** | Foot z 36.5 to 38.5 at full diameter, cap from z 39.0 (0.5 shadow line). Lips, keys and pockets raised: lip top 41.3 / 41.9, keys 41.9 to 49.0, roof 49.5, pads to 50.7. Pinch backing: a **rim wall** on the base, 1.0 thick, z 38.5 to 44.5, 0.3 inside the cap (interrupted at -33 to +33 degrees where the pack's end stands: the first sweep found the wall on the pack's corners). Release: **a 2.0 mm hole up through the foot at the cook's left; the short end of the 1.3 mm (or 1.5 mm) hex key pushes the bolt's 45 degree tab** (a nail cannot push 4 mm up into a slot). R4_head 3.2 to 3.4 |
| Physics F2 (M; the lead counts it among the blockers: "a second hard stop"): one of four key stops carries 5 N m first, 23 to 48 MPa | **Accepted** | The **bolt is the first hard stop in both directions**; the keys' stop walls are a second stop 0.3 mm behind it, and the keys are taller (7.1 to 7.5 mm, faces 8.4 mm2). 5 N m on the bolt: **12.5 MPa** nominal, 17.2 with every size at its worst (30 MPa yield at 60 to 70 C); a key, if it carries after the 0.3 mm: 15.5 MPa alone, 7.8 shared. The drum's own 1.3 N m: 3.2 MPa. The bolt always clicks into its slot 0.3 mm before any stop (R4_head 3.5, HEAD-M34). The rest over 12 MPa at 5 N m: For the lead 1 |
| General 9 (M) and physics F3 (M; "the lock's overlap at the worst prints, 0.25 to 0.55"): 0.85 only when centred | **Accepted** | The key's underside and the lip's top are a **20 degree cone** falling outward: a lift pulls the lip inward, so the cap centres on its keys and the lip cannot slide off (to slide out it would have to move down against the lift). **0.85 mm at the worst prints** (key tip -0.15, pad +0.15), 1.15 nominal; 10.31 item 1 asks 0.8. 20, not the general review's 30 degrees: with 30 the inward pull bends the lip band to about 12.5 MPa when two keys carry (at the limit); with 20 it is 7.4 MPa. The pinch case (0.25) came from the cap sitting off-centre and a bulge; under a lift the cone takes both out. Skin stays 0.8 (ruled 10.31 item 1; with 1.0 the worst overlap would be 0.65, under the 0.8 asked): the two rules conflict, and the ruling decides |
| Physics F7 (M; lead: blocker): light 3.3 to 4.2 to 1, not 2.5 | **Accepted; recomputed honestly with the white mask** | In the physics review's model, white mask: **3.1 to 1** for the ruled design as everybody modelled it; **5.8 to 1** once the 0.6 mm white PETG baffles are allowed to pass the 29 % of light their own material model gives; 5 to 6 with the window's real thickness; opaque (foil-backed) baffles or black shutters move the brightest place to the gaps (4.5 to 5.8). No geometry tried reaches 2 to 1 robustly; the definition's own model gives 2.0. **What the founder will see: a band with a soft brighter patch in front of each white LED and dimmer stretches between, about 3 to 5 to 1 (est.), no point of light.** Changes: white mask (no tray floor), walls and baffles to z 53.4 (loss over them 20 % to 8 %), window inner face down to z 51.9 (0.68 to 1.81 thick as the slot gives), dips 0.45 with a +-12 degree ramp; tuning on the real board with ten-minute reprints (foil strip on the baffles, baffle height, dip thickness). Light-port A4, A6. For the lead 2 |

### 1.2 General review (`R4_head_review.md`)

| Finding | Decision | What changed or the proof |
|---|---|---|
| 1 (B) latch | Accepted, concept replaced | 1.1 above |
| 2 (B) foot undoes the closure | Accepted | 1.1 above |
| 3 (M) foot 1.5 = 13.2 MPa | **Accepted** | Foot **2.0** thick (underside z 36.5 outside r 35.6), and the rim wall stands on it: an L-ring. 45 N on 15 mm per hand: **2.4 MPa**; 2.6 under the capillary groove (`mech_calc.txt` 3). Finger room 9.7 mm high (drum top z 26.8). Height unchanged |
| 4 (M) cap pad 0.19 from the shroud | **Accepted** | End wall 2.0 -> **1.7**: the pad ends at 75.4 degrees. Combined sweep with the shroud in `mech_sweep.py`: cap to shroud 0.30 (bore to the shroud's face), locked and lowered; HEAD-M29 asks the combined sweep on the model |
| 5 (M) TPU button ten times softer; 1.65 to 2.04 N with the 1.6 N switch; face lands on Q2/Q6 at the upper scatter | **Accepted** (combined with physics F6; the two contradict on the switch grade, decided below) | Section corrected to a stiff centre r 4.5 (0.5 to 0.55) and a 0.45 ring: about 0.5 N/mm (0.2 to 1.4, est.). **Switch grade 2.5 N** (the general review's choice): click 2.6 to 3.2 N with the select fit; three centre-pad lengths (gap 0.0 / 0.15 / 0.30) so the travel to the click is 0.30 to 0.50 and the face keeps 0.10 or more over Q2 and Q6. HEAD-M16, M17 rewritten. R4_head 5 |
| 6 (M) four white LEDs share one port: 1.3 to 2.2 to 1 | **Accepted** | Stated in the evenness ("times the LEDs' own spread": 1.3 median at 2.5 mA with +-0.05 V, about 1.15 at 5 mA, `light_mc_closing.txt`); order note: whites from one reel (UNCONFIRMED that JLCPCB promises it); arrival check with printer paper over the bare board; a segment 0.3 thinner in front of a dim LED; firmware: a hold of 5 mA where the heat allows (light-port A4, A6, C5) |
| 7 (M) the slots free the plate from the wall over 210 degrees; thin lips | **Accepted in part** | Said plainly: the segments are structural (crush ribs; a 30 N press test in the bench test). The wall's top is backed through the segments by the baffles and end walls (0.3), not by a tray floor rim: a rim at r 37.5 to 38.2 would collide with the window segment that now reaches down to z 51.9 as the cap turns. Lips (0.55) on the JLC3DP question list; black lines drawn with a 0.2 edge break. Band width: see hands 1 |
| 8 (M) brow 0 to 0.05 over the shell | **Accepted** | Brow underside **z 50.95** with a **0.3 x 45 degree lead-in**; marker on the board's underside strip and on its edge over the socket; sanding remedy (light-port B2, LP-13, LP-19) |
| 9 (M) overlap 0.8 only centred | Accepted | 1.1 above (cone) |
| 10 (m) the definitions disagree | **Accepted** | Radius rule by height (HEAD-M03: 37.4 below z 51.9, 38.2 above); cover stays in the cap (R4_head 9, light-port C4); the 1.2 mm board slide in both texts and the guide; 45 min auto-off (R4_head 10.5 rule 4); BP-70 and BP-71 named |
| 11 (m) latch bar stands on the spreader plate | **Accepted** | The bar is gone; the bolt's guide needs the room: **M-G05 and the silicone ring cut back to x -30.5 for abs(y) under 9.0** (new DXF), HEAD-M31 |
| 12 (m) M2 screws crush PETG lugs; 1.3 mm key | **Accepted** | "Flush, then stop" (about 0.05 N m, 16 MPa); the 1.3 mm key: For the lead 3 |
| 13 (m) TPU parts not printable by JLC3DP | **Accepted** | Both TPU parts are home prints; the order sheet says so; the founder's printer must take TPU 95A (UNCONFIRMED) |
| 14 (m) the strap notch reads as a keyhole | **Accepted** | Cover with a tongue 4.0 x 2.3 filling the notch, strap behind it (light-port B1, LP-20) |

### 1.3 Physics review (`R4_head_review_physics.md`)

| Finding | Decision | What changed or the proof |
|---|---|---|
| F1 (B) latch | Accepted, concept replaced | 1.1 above |
| F2 (M) one hard stop | Accepted | 1.1 above. Its own fix (keys 8.5 tall, pad top 50.6) does not fit over the foot: with the closure raised 2.0 the pads would reach z 52.6, into the board's level inside r 38.2; the keys reach 7.1 to 7.5 |
| F3 (M) overlap at worst 0.25 to 0.55; skin 0.8 under the MJF minimum | Accepted in part | Cone (1.1 above). Its (a), the base's rim at r 37.5 (0.2 gap): not taken, the cone centres the cap and a 0.2 printed fit may need sanding; kept 0.3 (R4_head 3.7 names the residual 0.3 mm shift under a hard side push). Its (b), skin 1.0: rejected, it would bring the worst overlap to 0.65, under 10.31's 0.8 |
| F4 (M) up-down play +-0.45 likely | **Accepted** | Select fit: tray printed with pad tops at **z 53.4 / 53.6 / 53.8**; the tallest that turns home is fitted: 0 to 0.2 interference, 0 to 10 N of preload on the board (FR-4 does not creep). Height worst case unchanged (the tallest tray is inside the +0.3 counted). R4_head 3.7, step H7 |
| F5 (M) the turning cap can scrape the socket's nose | **Accepted** | Relief in the bore to **r 38.9** (wall 1.1) from **94 to 110 degrees** (locked), from the wall's bottom to z 51.2: the sweep's first runs showed that the wall under and beside the plug opening passes the socket's corners at 0.29 while the cap is lowered, so the relief covers the whole strip the nose passes (0.532 mm in the quick re-run with the widened relief). The board's slide back stops on the band's back face (r 37.45), so the nose cannot stand further out than 0.15. HEAD-M30, LP-14 |
| F6 (M) button scatter -0.27 to +0.57, force 2 to 10 N, can be held down | **Accepted**; contradiction with general 5 decided | The two reviews agree on a soft ring and the select fit; they disagree on the grade: physics 1.6 N (with a 2 N/mm ring), general 2.5 N. **Decided 2.5 N**: with the soft revision B ring the 1.6 N grade clicks at 1.7 to 2.3 N, under the brief's 2 N at its low end; with 2.5 N, 2.6 to 3.2 N, and the worst resting push (1.1 N) still holds nothing down. The design also works with 1.6 N if the lead prefers not to touch the parts list (For the lead 4) |
| F7 (M) light | Accepted | 1.1 above |
| F8 (m) plate over the lit arcs is a cantilever | **Accepted** | R4_head 4 corrected: the plate's edge is carried by the segments; under a press it lands on the tray's walls after 0.2 (walls now to 53.4); LEDs keep 0.4 |
| F9 (m) fits under 0.6; the M2 insert's boss | Accepted in part | Fits: sanding remedies in the guide (R4_head 10.4). Its fix "flat only above z 46.2": **rejected**, the cap's pads pass the posts from z 39.0 to 51.5, so the flat must run the whole height. Two bases ordered (hands 10); a trial insert in a printed block first |
| F10 (m) band 0.75, skin 0.8 under the MJF wall | Accepted as ruled | 10.31 items 1 and 9; on the JLC3DP question list |

### 1.4 Hands review (`R4_head_review_hands.md`)

| Finding | Decision | What changed or the proof |
|---|---|---|
| 1 (M) the stripe is 0.40 of V2's width; the founder has not been told | **Accepted in part** | The band stays **2.0 mm**: its proposed 2.4 needs black lines of 0.35, thinner than the 0.55 lips the general review already finds under the MJF wall (7), and leaks more; the two reviews contradict and the process minimum decides. **Accepted:** the founder sees `review/head_hands/hh_01`, `hh_02` beside the V2 hero before the cap is ordered, with the sentence "the stripe is 2 mm because the head may not grow; V2's ring was 5 mm" (For the lead 2) |
| 2 (M) the soft button rocks off-centre | **Accepted** | Stiffer centre (r 4.5); the home print is a pass / fail gate before the cap is ordered (press 3 mm off centre: it clicks, the far edge stays below the top, no sponginess); a dia 14 variant printed beside it; **fallback named now:** a hard button on a three-arm flexure 2.0 thick under a 0.3 gap, unsealed, "wipe, do not rinse" (R4_head 5; For the lead 4) |
| 3 (M) wire slack can be pinched by the cap | **Accepted** | The rim wall is the fence (z 38.5 to 44.5, under the board's slide zone); guide: "a finger round the board's edge: no wire outside" (H4, H6, HEAD-M32) |
| 4 (M) the board's slide missing in the mechanics; brow can be cracked | **Accepted** | One slide text in both definitions and the guide, "slide it 1.2 mm toward the cook first" before lifting; moulded arrow and SLIDE on the tray (R4_head 6, 9; light-port B2) |
| 5 (m) opening not discoverable, turns the "wrong" way | **Accepted** | The guide shows the release hole from below and "open = clockwise"; no mark on the head; HEAD-M23 exempts the tab seen through the hole |
| 6 (m) light meanings hard to read; two states share a pattern | **Accepted** | Firmware rules: status by blinking, the front arc fades up during the 0.6 s hold (R4_head 10.5 rules 2 and 6; light-port C5) |
| 7 (m) the cable's plug; the keyhole | **Accepted** | Tongue on the cover; a 1.5 mm plug test plate; "plug body up to 13 x 7 mm" (light-port B1) |
| 8 (m) wiping water drawn into the shadow line | **Accepted in part** | Capillary break: a sharp-edged groove r 38.7 to 39.6, 0.5 deep, in the foot's top under the wall. The 5 degree slope: not taken (0.13 mm over 1.5 mm does nothing visible or useful). Wipe test with coloured water and the button fill test on arrival (R4_head 10.3) |
| 9 (m) foil under the floor may show | **Accepted** | Foil disc dia 70 (R4_head 8) |
| 10 (m) no spare base | **Accepted** | Two bases M-G01 ordered; practice block for the inserts |
| 11 (m) cost | **Accepted** | Table in R4_head 10.1: per lid about 19 USD against 23 (est.); in cash for one build about 40 USD with the spare base and a 0.5 kg spool if none is at home |

### 1.5 The lead's notes B1 to B9 (`LEAD_NOTES.md`), one line each

| Note | Answer |
|---|---|
| B1 light: dark points, white floor, foil, grading, no direct line, 2 to 1, daylight, amber and red | White mask ruled and modelled; foil roof kept; grading by the real slot and 0.45 dips; no direct line below the baffles' tops; **3 to 5 to 1 likely, 2 to 1 not promised** (1.1); 160 to 500 cd/m2 at 2.5 mA (est.); amber and red short dashes, set by brightness on the first board |
| B2 the closure carries the drum's twist | Counter-clockwise to lock: unlocking the drum pushes onto the bolt and then the keys; locking it pushes on the bolt's other square flank. Bolt shear area 47.5 mm2 (5.0 x 9.5), 2.7 MPa in shear, 12.5 MPa bearing at 5 N m; no creep path (the twist never reaches the spring) |
| B3 squeeze and lift; ovalisation | A bare 1.5 mm ring of dia 80 is no structure at 60 C (tens of mm under 30 N, est.); the rim wall stops the wall at 0.3; under a lift the cone centres the cap: overlap 0.85 or more |
| B4 drawer and water | A flat object cannot reach the face; a 10 mm ball or 3 mm rod can (firmware protects); the button is sealed; the shadow line has a capillary break |
| B5 USB port from every angle | Ray-cast of revision A stands (only the board's underside through two 0.15 slits, from below: blackened); the brow's fit and the cover's tongue settled; LP-16 repeats it on the model |
| B6 halo unlit | Decided black where no light reaches (three white arcs, black back); the founder sees the pictures (hands 1) |
| B7 cost | R4_head 10.1 table |
| B8 heights on the board | Plate 0.50 over L1, 0.70 over the rest; 0.18 or more left under 30 N with 32 pads; button 0.10 or more over Q2/Q6 at the click; tray 0.34 to the LEDs |
| B9 socket shell 8.94 x 3.26 | The shroud's window 9.24 x 3.51 round it (0.15 a side, 0.05 to 0.10 above) |

### 1.6 The rulings of brief 10.31, applied

Item 1 (foot, 0.5 shadow line, overlap 0.8 at worst, bearing stated, skin 0.8): applied; overlap 0.85, bearing 9.5 mm2
per lip on the cone. Item 2 (12 degrees counter-clockwise, one latch): applied; the latch is a bolt, released by a
hex key instead of a nail (the foot closes the nail's path). Item 3 (TPU insert, about 3 N): applied, 2.6 to 3.2 N with
the 2.5 N grade; home-printed (JLC3DP cannot). Item 4 (45 min auto-off): in the firmware rules. Item 5 (fewest pads,
0.3 unloaded, 0.1 under 30 N): 20 + 12 pads, 0.18 left. Item 6 (height, lobes, post flats, fits): applied. Item 7 (white
mask): applied, the tray lost its floor. Item 8 (white PETG tray and segments, baffles, graded window, bench test as a
gate, 5 mA then 2.5 mA): applied; the gate's scope is For the lead 2. Item 9 (band 0.75): applied.

### 1.7 Found by this revision's own checks

| What | Decision |
|---|---|
| The 0.6 mm white PETG baffles let about 29 % of the light through; both earlier models took them as opaque | Counted in the light's evenness (1.1); a foil strip on their window side is the tuning option |
| The rim wall touched the pack's corners (r 37.68 at +-27.2 degrees; static check 0.000) | Rim wall interrupted from -33 to +33 degrees: 1.06 mm to the pack |
| The raised key at 54.5 degrees stood in terminal J3 under the board (static check 0.000) | Above z 46.1 every key's inner face steps out to r 36.0: 0.30 to J3 (HEAD-M35) |
| The wall under and beside the plug opening passes the socket's corners at 0.29 while the cap is lowered | Relief widened to 94 to 110 degrees from the wall's bottom: 0.53 |
| The lip's cone at 30 degrees (general review 9) bends the lip band to about 12.5 MPa with two keys | 20 degrees: 7.4 MPa, still centring against dry nylon friction |

## 2. Final key numbers (revision B)

| Quantity | Value | Source |
|---|---|---|
| Head top / worst case with the design glass | z 54.6 (127.6 mm) / 132.80 mm | `mech_calc.txt` 1 |
| Hooked overlap nominal / worst prints | 1.15 / 0.85 mm | `mech_calc.txt` 2 |
| Bolt at 5 N m / at the drum's 1.3 N m | 12.5 (17.2 worst) / 3.2 MPa | `mech_calc.txt` 2 |
| Foot at 45 N lift | 2.4 MPa | `mech_calc.txt` 3 |
| Lip band at a 45 N lift through the cap, two / four keys | 7.4 / 3.7 MPa | `mech_calc.txt` 2 |
| Plate pads; clearance left under 30 N | 20 + 12; 0.18 mm | `mech_calc.txt` 4 |
| Button click (2.5 N grade, select fit) | 2.6 to 3.2 N | `mech_calc.txt` 5 |
| Sweep: board / components / pack / base / tray | 0.400 / 0.288 (J4; 0.532 with the widened relief) / 0.820 / 0.279 / 0.200 mm; overlap 0 at every step | `mech_sweep.log` |
| Light: ruled design / with translucent baffles / likely first build | 3.1 / 5.8 / 3 to 5 to 1 (est.) | `light_mc_closing.txt`, `light_mc_tune.txt` |
| Band luminance at 2.5 mA per LED | 160 to 500 cd/m2 (est.) | `light_mc_closing.txt` |

## 3. For the lead

Only the genuine choices. Each with my recommendation and its cost either way.

1. **The 5 N m abuse twist on the bolt: 12.5 MPa nominal, 17.2 MPa if every size is at its worst** (brief 10.15: 12 MPa
   in a shock, at 110 C; yield 30 MPa at 60 to 70 C). *Recommend: accept.* The head runs at 60 to 70 C, not 110; a
   hand on a smooth 80 mm cap gives about 3 N m (est.); past 12.5 MPa the face beds in by hundredths and the keys'
   stops join after 0.3 mm. The alternative is to rule the abuse figure to 3 N m (then 7.5 / 10.3 MPa): no cost in parts.
   Making the bolt bigger is not possible in the 2.3 mm ring.
2. **The light: what the gate means, and the look.** No geometry in the pessimistic model reaches 2 to 1; the first
   build will most likely show a beaded band, 3 to 5 to 1 (est.). *Recommend:* (a) the bench test of 10.31 item 8
   gates the cap's **slot, leaks and look** (it cannot measure the evenness of a single torch hole); (b) the evenness is
   tuned on the first real boards with ten-minute home prints (foil on the baffles, baffle height, dip thickness),
   target 2 to 1 on a photo with locked exposure, or the lead accepts what is reached; (c) the founder sees the stripe
   against V2 (hands review `hh_01`, `hh_02`) and this paragraph before the cap is ordered. Costs nothing; the
   alternative (hold the cap order until the boards arrive) costs one lead time. A deliberately dotted halo (four short
   dashes per arc) is available as a segment print if the founder prefers it to a beaded band; no cap change.
3. **A 1.3 mm hex key on the purchase list** (one key, est. 3 USD): it drives the four M2 flat heads (92125A052) and
   opens the head's latch. Brief 10.12 item 5 says no tools; 10.18 already added a soldering iron. *Recommend: add it.*
   Without it the founder must own a 1.3 key (uncommon in cheap sets); a 1.5 key opens the latch but does not fit the
   screws. The other way is an M2 flat head with a Phillips drive, which is outside the families of 10.23 item 2.
4. **The button: switch grade and fallback.** *Recommend:* SW1 **2.5 N grade** as a parts-list value (no layout change;
   10.20 item 3 says the released fabrication files are not touched, so it needs the lead's ruling); with 1.6 N the
   button clicks at 1.7 to 2.3 N, at or under the brief's 2 N floor, but works. **Fallback**, if the home-printed TPU
   button fails the off-centre test: the hard button on a 2.0 mm three-arm flexure under a 0.3 gap, unsealed, with
   "wipe, do not rinse" in the guide. Choosing now costs nothing; choosing after the order costs a reprint of the cap.
5. **The separate bolt M-G09 and the hex-key release** replace 10.31 item 2's "printed latch released by a fingernail".
   *Recommend: accept;* the foot of item 1 leaves no path for a nail, and a printed-in-place guided tooth needs gaps
   that MJF fuses. Cost: one 0.3 g MJF part (under 1 USD), one small hole under the head's left side.
6. **Two bases** (about 8 USD more, est.) for the M2 inserts beside 0.82 mm of nylon. *Recommend: order two.*

## 4. Not confirmed by anybody (only a built part can show it)

- The bolt's slide in its guide and its click (MJF fits of 0.15 a side between two parts); the hex key's push on the
  release tab (HEAD-M12 checks the geometry).
- The cone's centring with real MJF faces (friction 0.2 to 0.36 dry, est.; worse if oily).
- Whether 0.3 mm of sideways shift of the cap under a hard push can be felt.
- Whether the select-fit tray removes every tick when the lid is shaken; the board's spring rate (50 N/mm, est.).
- The 0.8 mm skin and the 0.55 slot lips: printable and invisible as patches (JLC3DP to confirm).
- The soft button's feel, tilt and click; TPU 95A's stiffness; SW1's grade, plunger and 30 N rating.
- The light's evenness, brightness and the baffles' real transmission; the LEDs' height (0.8 or 1.1); the white LEDs'
  forward-voltage spread; the foil tape's thickness; the AW9523B's headroom at 20 mA per port.
- The white solder mask at JLCPCB without extra lead time; white LEDs from one reel.
- The M2 insert beside 0.82 mm of nylon; insert pull-out hot; PETG lugs and pads creeping at 70 C.
- The capillary break and the button's seal against a wet cloth.
- The plug sizes of the founder's own cables (13.2 x 7.3 opening).
