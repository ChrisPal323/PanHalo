# Hand-over UNIT (A9 to A15, plus A16)

`python3 pkg_unit.py [A10 ...]` writes the files and runs printcheck and slicecheck; `python3 check_unit.py` runs the proofs (about 12 minutes; it also slices A12 and A15 with PrusaSlicer). `parts()` returns the list for the lead.
This is a model that fits and works like R5. ABS near a hot pan has not been judged here.

## 1. Parts and settings
0.2 layers, 4 walls, 5 top/bottom, 30 % gyroid for all. No slicer supports for any part. Results of the last run on the final files:

| No | Part | On the bed | Time, weight | Supports |
|---|---|---|---|---|
| A9 | Tube and skirt | upside down, disc on the bed | 174 min, 33.4 g | none |
| A10 | Vent plate | as it sits, plate on the bed | 237 min, 38.8 g | none |
| A11 | Roof and neck | as it sits, roof on the bed | 199 min, 39.0 g | one round breakaway piece under the motor seat, in the STL: push it out from the neck side through the wire hole |
| A12 | Head bowl | as it sits, floor on the bed | 114 min, 21.5 g | none |
| A13 | Fan wheel | back plate on the bed | 85 min, 11.7 g | one round grid in the cup, in the STL: push it out with a 2 to 2.5 mm rod through the three round holes in turn (not through the slot in the middle), before A16 is glued on |
| A14 | Top plate with button | upside down, top face on the bed | 82 min, 14.1 g | none |
| A15 | USB cover | upside down, standing | 4 min, 0.5 g with its brim | none; **brim 5** |
| A16 | Wheel shroud | flat | 16 min, 2.4 g | none |

## 2. Going together
1. Take both breakaway pieces out. Put A16 on the eleven feet of A13's blades with ABS glue; let it dry lying flat.
2. Motor up into A11 from below, wires through the hole beside it; four M2 x 5 from above through the neck.
3. Wheel up onto the motor; two M2 x 4 from below. Turn it by hand: it must run free and without wobble.
4. A10 up over the wheel (one position only: its pip goes into the pocket under A11, closed walls at the grips), A9 under it; three **M3 x 20 countersunk** from below (r 49.6, 60/180/300 degrees). They hold in **3 to 4 turns** of A11 (thread 1.6 to 2.1 deep), not in the 5 turns the DEFINITION asks for: the roof over the hole is 3.2 thick in all and must stay closed on top. So: stop when the head touches, take them out as seldom as possible, start in the old thread.
5. A12 onto the neck (goes on one way only); three **M3 x 10 countersunk** from inside the bowl (r 18.2, 30/165/285).
6. **USB cover A15 now**, from above, ridge outside, one tongue into the pocket on each side. It cannot go in once the board is in.
7. Wires into the trench (112 degrees); foam pad, cut open 6 wide over the trench; battery on top: the two cells side by side, their wires to the right (or left), in the middle. The wires go round the back corner of the pack, one above the other. Solder, board down onto its ledges.
8. A14 on, turned 14 degrees counter-clockwise from home; press and turn clockwise until it clicks and stops. Off: turn back.

USB: push the ridge down 7.2 until it clicks; the plug goes in. Push up to close.

## 2b. Changed by the corrector (after the three independent checks)
- **Screws:** heads are sunk for real countersunk heads of dia 5.5 to 6.0. Room in front of the tips: body 0.35 to 0.60, neck 1.15 to 1.40.
- **A10/A11 key:** pip 1.0 high on A10's closed wall at angle 0, pocket in A11. Turned by 120 or 240 degrees A10 stands 1.0 off.
- **A12/A14 lock:** lugs r 45.7 in a groove r 46.1, click 0.20 on smooth ramps, stop 0.45 degrees past home.
- **A13:** plain back plate, blade edges in one line, three push-out holes of dia 3.
- **Cell wires** in `integrate.py` go to the holes of board rev 3: MID (-6.8, 36.4), minus (5.9, 36.4), plus (11.0, 36.2).

## 2c. Changed after the last independent check
- **A15 in A12, new joint.** The 45 degree dovetail was lost in slicing: the printed cover could fall out. Now the cover has a tongue on each side (0.9 thick, r 45.15 to 46.05, out to x 11.75) that runs in a pocket behind a lip of the wall (0.9 thick, r 46.1 to 47.0, from x 10.3). 1.45 behind each lip as sliced, 1.15 when pushed to one side. Gap 0.3 beside plate and tongues, 0.5 of play in depth. The visible plate is 20.0 wide and flush, as before; 0.9 thick. Behind it a hidden wall up to z 52.8. Travel 7.2, two clicks, stop: as before.
- **A14, button and board:** four feet stand 0.20 over the board, the pip 0.50 over the switch. A board that rises as far as it can still leaves 0.30. The feet cannot stand at 0.10 to 0.15: board top and A14 both lie on whole 0.2 layers, so only 0 or 0.2 can be printed. The arms are 0.6 thick (three layers, was 0.8), so that the longer way stays under 1 % strain. The button goes down about 0.75 until the switch clicks.
- **A14, lugs:** neck 1.6 thick (was 1.2) and 3 degrees longer behind the click. Stress: see 2d.
- **A12, battery:** pocket y +-35.3 (was 34.9) for two cells of 53.0 x 34.8 x 5.8. Ways for the wires at both back corners (44 to 66 and 114 to 136 degrees), r 45.75, wall 1.25 left: a wire of 2.04 passes beside cells that lie in the middle.
- **A13, shaft and wheel screws:** one slot 7.3 x 2.3 instead of three holes with 0.25 between them. Shaft (1.5) has 0.4 to each side. A screw head seats on 5.2 mm2 (dia 3.8) or 6.2 mm2 (dia 4.0), a horseshoe open toward the middle. Tighten by hand only.
- **A9, A10, A11:** the thin round edges on the drum are made of short cones now. The mesher made a saw-tooth of up to 0.13 there; now the radius within a layer is the same to 0.004.

## 2d. Changed after the check of 2c (A14 only)
- **Feet off the lugs.** The feet that hold the board stood on the lugs, which go down at the click: 0.20 at nominal, but 0.40 with lines 0.10 a side too wide and 0.38 with A12 0.3 % small (sliced lines, both wall methods). With 0.20 under them they met the board. Now four feet of their own (`A_HOLD`: 6 to 11, 54 to 58, 187 to 192, 276.5 to 281.5 degrees, r 42.6 to 43.6, 0.20 over the board) stand beside the places where the plate rests on the wall. There the plate goes down 0.05 at a click of 0.20 and 0.10 at 0.40. The lugs themselves meet the board only at 0.60.
- **Neck ends widened at 45 degrees** into the plate (`NECK_FL` 2.0): the pull peaked in that sharp corner.
- Both worst cases together (0.10 a side too wide and A12 0.3 % small) ask for 0.58: the lugs just clear the board if it lies on its seats.

| Finite elements, E 2000, board and wall rigid | pull across the layers, worst lug (exceeded in 0.2 mm3), was | now | force on the board, was | now |
|---|---|---|---|---|
| click 0.20, no board in the way | 4.5 MPa | 2.5 | 0 | 0 |
| click 0.40, board on its seats | 11.4 | 5.0 | 51 N | 0 |
| click 0.20, board 0.20 high | 9.5 to 12.7 (checker) | 2.7 | 61 N (checker) | 9 N |
| click 0.40, board 0.20 high | not run | 5.4 | not run | 18 N |

Limit 6 MPa. In 0.05 mm3 at the corners it is higher (up to 6.6 at 0.40, 6.9 with the board high as well). The 2.0 MPa given here before was too low. Calculated, not tested.
- **Trap in the CAD kernel:** lugs that share the cylinder of the plate's rim vanished without a word (the result was still one valid solid). They now end flat under the plate; `top_plate()` weighs the result and `check_unit.py` counts lugs and feet on the STL.

## 3. Interfaces
- **LID (A3):** A9's bosses end at z 4.5; disc underside z 7.3; fins 1.6 thick at 0/120/240, tips r 45.1 from z 0.5 to -3.6. Same number as `Z_BOSS` in pkg_lid.py.
- **CAP:** `tube_features()` is the last step of A9 (CAP's version of 19:38 is built in). Nothing of A9 or A10 inside r 34 between z 7.5 and 8.0.
- **Seams:** A9/A10 z 8.9, A10/A11 z 25.5, A11/A12 z 39.2. Lid top z 55.4. Finger gap 10.5.
- **Board 20:** outline, LEDs, switch and socket from `pcb/r5_board`. Underside z 49.0, top 50.0. The **whole board sits 0.5 further to the front** (y -0.5) than in the board's own frame. Room above it 2.5 at any place between r 3.6 and 41.9 (tallest part 2.40). Nothing may go on its underside at the ledges (0 and 180 degrees 40 wide, 270 degrees 30 wide, r 40.5 outward).
- A14 comes down to z 50.2 at r 42.6 to 43.6 (feet) and 50.6 (lugs) while it turns 14 degrees: no part and no wire on the board outside r 41.9 at 6 to 72, 141 to 176, 187 to 241, 276 to 296 and 316 to 351 degrees (the wires at 112 are free).
- If the board's LEDs move, change `leds()` (and `LIGHT_POCKETS`) in pkg_unit.py and build A14 again.

## 4. Where it differs from R5 or the DEFINITION, and why
- **A15 slides down instead of bending open.** A strap would need about 57 degrees of wall and roughly 2 % strain at its root; the limit is 1 %. The slide is flush, held by a tongue behind a lip on each side, and the top plate keeps it in.
- **A16 is one part more than planned.** The wheel in one piece would need supports between the blades. R5's wheel is one piece, so gluing is in the rules.
- Vent (changed by the integrator): no upper lip. The slats run straight up to the roof's flat underside, which closes the vent 3.3 higher than R5's lip on the inside; the lower lip is raised by 1.1 (`LIP_UP`), so the opening is again 6.9 square to the flow. The earlier row of pointed arches looked like stray cuts and is gone.
- Grille of rings and six bars, 2171 mm2 open (R5: 2432; the wheel's eye: 2124).
- Head contents 0.6 higher; lid edge chamfer 0.8 instead of R5's 3; grip bevel 39 degrees from the vertical; screws countersunk from below and inside, none visible from above or the side.
- Light through 36 holes dia 1.6 with funnels, no light ring. The holes stand in one even ring, every 10 degrees (changed by the integrator); five LEDs near the socket stand up to 6.6 degrees away from their hole and share a flat pocket with it, so the holes at 85 and 95 degrees will be dimmer.

## 5. Checks (check_unit.py, final geometry: 0 failed)
| Proof | Result |
|---|---|
| Any two pieces at home, bought parts included (motor screws in their own thread left out) | 0.000 mm3 |
| Motor, wheel, vent plate, head, battery, board, top plate moved in step by step | 0.000 mm3 each |
| Drivers: motor (dia 4.2), wheel (3.8), body (6), neck (6.2) | all reach in the build order |
| Wheel to A10 / A11 | 1.55 / 1.50, at any angle |
| Three motor wires dia 1.35, motor to pads | free |
| Top plate | click 0.20, stop, cannot be lifted; 36 holes open; 31 LEDs right under their hole, five in a shared pocket |
| Top plate, board in place | lugs pressed 0.40 down touch no board; four lugs and four feet counted on the STL |
| Board against button | feet 0.20 over the board, pip 0.50 over the switch, 0.30 left when the board sits high |
| Button (calculated, E 2000 MPa assumed; switch travel 0.25 est., no figure found) | 2.7 N at 0.75, 2.9 N at 0.85; strain 0.76 and 0.86 % |
| Two cells 53.0 x 34.8 x 5.8 | free, also 0.4 off the middle; a wire of 2.04 passes at both back corners |
| Outer edges of A9 to A12 and A14, on the STL | radius within one layer the same to 0.004 |
| USB cover, shapes | clicks shut and open, stop below, cannot come up under the top plate; bends 0.20 over a click, 0.39 % strain and 3.1 N outward (finite elements); with wall and cover both 0.10 wide 0.62 and 1.2 %, 9.6 N: over the 1 % limit for use, it clicks hard but does not break; with lines 0.05 narrow there is hardly a click |
| USB cover, sliced lines (PrusaSlicer, Arachne and Classic) | held in every layer (75 shut, 57 half, 39 open), also 0.45 sideways, turned 4 degrees, lines 0.05 narrower; leaning 4 degrees as a whole: blocked too |
| USB cover slides | free with lines up to 0.10 a side wider on both parts, and with either part 0.3 % small. With Classic walls and 0.10 the lowest three layers of the lips touch: scrape the two lower corners of the opening. Both 0.15 wide: jams |
| Plug body 12.5 x 7 with the cover open | free |
| A9 to A11 against A1 to A8 (separate script) | no overlap; A5 see below |

## 6. Open
1. Settled: A5's brep is mended by pkg_cap.py; `integrate.py clash` finds no overlap of A9 and A5.
2. Nothing has been printed. Feel of clicks and button, strength of the glued shroud and the wheel's balance show only on the real part. The button and cover numbers are calculated.
3. Airflow was not simulated in this shape.
4. Settled: `integrate.py` draws the chosen cells, foam, heat pad and four cell wires, see section 7.
5. The board was being finished while this was made. Outline unchanged. The fixed positions rewritten at 19:52 were compared: all 36 LEDs still under their holes.
6. Only 0.12 lies between a plug body 7 high and the edge of the top plate. A thicker plug body would touch.

7. The foam between cells and board pushes the board up in its middle, toward the button. How much depends on the foam (not known here); take a soft one. 0.50 of gap is there for it.

## 7. What integrate.py draws in the head
- **Cells:** two of 53.0 x 34.8 x 5.8 (largest size, protection strip included), in the middle of the pocket, on 1.0 of foam (56 x 69, no foil), z 42.2 to 48.0. The foam has a slot 6 wide along the trench, as in R5: the motor wires (1.35) stand 0.4 out of the trench, which is 1.0 deep. The strip at the wire end (right) is drawn 4.0 x 32 x 2.0: its real size is not known. `clash` therefore also tries the two full blocks.
- **Heat pad** 10 x 8 under RT1 and RT2 (place read from `pcb/r5_board/placement.json`; its middle is 1.3 further to the front, over the middle of the copper patch, as in R5), drawn squeezed to the 1.0 between cells and board (z 48.0 to 49.0); it is 1.5 thick when bought.
- **Cell wires:** four of dia 1.4, two from each cell, one above the other round the back right corner. From the bottom: MID, MID (both into the hole at -6.8), minus, plus.
- `move`, "usb": slide, stop below, no way up or out, insertion from above, plug. `move`, "button": 0.45 free, switch met at 0.6.

`integrate.py` checks the whole lid and its movements.
