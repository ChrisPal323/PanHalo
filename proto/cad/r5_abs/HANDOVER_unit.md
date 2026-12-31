# Hand-over UNIT (A9 to A15, plus A16)

`python3 pkg_unit.py [A10 ...]` writes the files and runs printcheck and slicecheck; `python3 check_unit.py` runs the proofs (about 10 minutes). `parts()` returns the list for the lead.
This is a model that fits and works like R5. ABS near a hot pan has not been judged here.

## 1. Parts and settings
0.2 layers, 4 walls, 5 top/bottom, 30 % gyroid for all. No slicer supports for any part. Results of the last run on the final files:

| No | Part | On the bed | Time, weight | Supports |
|---|---|---|---|---|
| A9 | Tube and skirt | upside down, disc on the bed | 174 min, 33.4 g | none |
| A10 | Vent plate | as it sits, plate on the bed | 238 min, 38.8 g | none |
| A11 | Roof and neck | as it sits, roof on the bed | 199 min, 39.0 g | one round breakaway piece under the motor seat, in the STL: push it out from the neck side through the wire hole |
| A12 | Head bowl | as it sits, floor on the bed | 115 min, 21.9 g | none |
| A13 | Fan wheel | back plate on the bed | 85 min, 11.7 g | one round grid in the cup, in the STL: push it out with a 2 to 2.5 mm rod through the three holes in turn, before A16 is glued on |
| A14 | Top plate with button | upside down, top face on the bed | 81 min, 14.0 g | none |
| A15 | USB cover | upside down, standing | 2 min, 0.35 g | none; **brim 5** |
| A16 | Wheel shroud | flat | 16 min, 2.4 g | none |

## 2. Going together
1. Take both breakaway pieces out. Put A16 on the eleven feet of A13's blades with ABS glue; let it dry lying flat.
2. Motor up into A11 from below, wires through the hole beside it; four M2 x 5 from above through the neck.
3. Wheel up onto the motor; two M2 x 4 from below. Turn it by hand: it must run free and without wobble.
4. A10 up over the wheel (one position only: its pip goes into the pocket under A11, closed walls at the grips), A9 under it; three **M3 x 20 countersunk** from below (r 49.6, 60/180/300 degrees). They cut 5 turns into A11.
5. A12 onto the neck (goes on one way only); three **M3 x 10 countersunk** from inside the bowl (r 18.2, 30/165/285).
6. **USB cover A15 now**, from above into its groove, ridge outside. It cannot go in once the board is in.
7. Wires into the trench (112 degrees), pad and battery on top, solder, board down onto its ledges.
8. A14 on, turned 14 degrees counter-clockwise from home; press and turn clockwise until it clicks and stops. Off: turn back.

USB: push the ridge down 7.2 until it clicks; the plug goes in. Push up to close.

## 2b. Changed by the corrector (after the three independent checks)
- **Screws:** heads are sunk for real countersunk heads of dia 5.5 to 6.0. Room in front of the tips: body 0.35 to 0.60, neck 1.15 to 1.40.
- **A10/A11 key:** pip 1.0 high on A10's closed wall at angle 0, pocket in A11. Turned by 120 or 240 degrees A10 stands 1.0 off.
- **A12/A14 lock:** lugs r 45.7 in a groove r 46.1, click 0.20 on smooth ramps, stop 0.45 degrees past home, a small inner foot on each lug holds the board (0.35 of play, taken up by three dots of silicone).
- **A15/A12:** cover 20 wide; recess floor r 45.60; the cover is drawn where it rests (0.2 out). It bends 0.20 over a click.
- **A13:** plain back plate, blade edges in one line, three push-out holes of dia 3, shaft hole 2.2.
- **Cell wires** in `integrate.py` go to the holes of board rev 3: MID (-6.8, 36.4), minus (5.9, 36.4), plus (11.0, 36.2).

## 3. Interfaces
- **LID (A3):** A9's bosses end at z 4.5; disc underside z 7.3; fins 1.6 thick at 0/120/240, tips r 45.1 from z 0.5 to -3.6. Same number as `Z_BOSS` in pkg_lid.py.
- **CAP:** `tube_features()` is the last step of A9 (CAP's version of 19:38 is built in). Nothing of A9 or A10 inside r 34 between z 7.5 and 8.0.
- **Seams:** A9/A10 z 8.9, A10/A11 z 25.5, A11/A12 z 39.2. Lid top z 55.4. Finger gap 10.5.
- **Board 20:** outline, LEDs, switch and socket from `pcb/r5_board`. Underside z 49.0, top 50.0. The **whole board sits 0.5 further to the front** (y -0.5) than in the board's own frame. Room above it 2.5 at any place between r 3.6 and 41.9 (tallest part 2.40). Nothing may go on its underside at the ledges (0 and 180 degrees 40 wide, 270 degrees 30 wide, r 40.5 outward).
- If the board's LEDs move, change `leds()` (and `LIGHT_POCKETS`) in pkg_unit.py and build A14 again.

## 4. Where it differs from R5 or the DEFINITION, and why
- **A15 slides down instead of bending open.** A strap would need about 57 degrees of wall and roughly 2 % strain at its root; the limit is 1 %. The slide is flush, held by dovetails, and the top plate keeps it in.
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
| Button (calculated, E 2000 MPa assumed) | 2.8 N at 0.35, 3.7 N at 0.60; strain 0.80 % |
| USB cover | clicks shut and open, cannot come off up, down or backwards; bends 0.20 over a click, 0.30 % (calculated); with wall and cover both 0.10 wide 1.02 %; both 0.15 wide it jams |
| Plug body 12.5 x 7 with the cover open | free |
| A9 to A11 against A1 to A8 (separate script) | no overlap; A5 see below |

## 6. Open
1. Settled: A5's brep is mended by pkg_cap.py; `integrate.py clash` finds no overlap of A9 and A5.
2. Nothing has been printed. Feel of clicks and button, strength of the glued shroud and the wheel's balance show only on the real part. The button and cover numbers are calculated.
3. Airflow was not simulated in this shape.
4. The cells' own wires are drawn in `integrate.py` (dia 1.4, from the strip behind the cells up to the three holes).
5. The board was being finished while this was made. Outline unchanged. The fixed positions rewritten at 19:52 were compared: all 36 LEDs still under their holes.
6. Only 0.12 lies between a plug body 7 high and the edge of the top plate. A thicker plug body would touch.

Integrator's note: A12 has a shallow relief in its wall at 46 to 66 degrees (r 43 to 45, wall 2.0 left) for the three cell wires on their way to the board. `integrate.py` checks the whole lid and its movements.
