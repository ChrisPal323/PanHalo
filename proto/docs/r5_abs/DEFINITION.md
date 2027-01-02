# R5, version printed entirely in ABS: definition

Binding for everyone who draws a part of it. Frame, angles and names as in `cad/r5/model.py` (z 0 = glass top at the hole's edge, back/USB = +y).

## 1. What was asked
A version of R5 that is printed entirely at home in **ABS**, 0.2 layers. It is not for testing (nothing is cooked with it), but it goes together and
works **exactly like the real model**: basket turns off, filter drops out, the two tabs unlock, the fan unit turns off the cap, the fan runs, the button
clicks, the ring shines, the USB port opens and closes. Easy to print, no slicer supports; where a support cannot be designed away it is a small
breakaway piece in the STL. Shapes may become flat where that makes them easy to print, but the look and the use of R5 stay. The owner gets the needed
STL files only, so: no test pieces, no jigs, no optional parts, as few parts as possible.
No fire feature, no beeper, no temperature bead. Never call it safe, or fit for a hot pan: ABS softens at about 100 C and is not food grade.

## 2. Print rules (measured on the STL with `cad/p1/fdm/printcheck.py`, `supcheck.py`, and sliced with `slicecheck.py`)
- Nozzle 0.4, line 0.45, layer 0.2, 4 walls, 5 top/bottom layers, 30 % gyroid (a part may ask otherwise in its row). Bed 350 x 350 (the owner told us earlier); nothing larger than 335.
- One STL per part in its print position (lowest point z 0, centred). Faces up to 45 degrees from the vertical; one free step of 0.6 or less; flat bridges of 10 or less held at both ends, never ring-shaped, never a functional face; horizontal holes up to dia 6 round, larger with a 45 degree roof.
- No wall under 0.9, no gap under 0.35 between faces that must stay apart, 0.4 x 45 chamfer on bed edges of fits, R0.5 or more in loaded corners.
- ABS warps: large flat parts get rounded outlines and no sharp corner on the bed; tall parts on a narrow foot say "brim 8". Draughtless closed printer is assumed and written in the settings.
- ABS shrinks 0.5 to 0.8 %: the settings tell the owner to switch on the slicer's shrinkage compensation. Fits must still go together if a part comes out 0.3 % small or 0.1 % large against a **bought** part, and 0.1 % against another printed part.
- Fits per side: turning/sliding 0.30 (diameters over 120: 0.40); put together once 0.20 (over 120: 0.30); to bought parts 0.30 (board dia 88: 0.40); z play 0.2 to 0.4 in 0.2 steps.
- ABS stress: 14 MPa along the layers, 6 across. Strain in a part bent in use 1.0 % along the layers, 0.4 % across; bent once 2.0 / 0.6 %. **A spring arm must lie in the bed plane.**
- Screws: M3 and M2 cut their own thread in a plain hole (M3: dia 2.6, M2: dia 1.7), 5 turns or more or a reason. No visible screws from above or from the side. As few kinds as possible.
- ABS parts may be welded with ABS glue (acetone with ABS in it) only where the real part is one piece (never at a joint the user opens). Prefer joints that also hold without it.

## 3. Parts
| No | Part | How it differs from R5 and why | Print position |
|---|---|---|---|
| A1 | Dome half, 2 off | the glass, 3.0 thick, split in two halves on the plane x = 0; tongue and groove along the cut so that the seam is tight and flush | standing on the cut face: the steepest face is then 45 to 55 degrees only in the last 20 mm: add thickness or a rib outside the visible zone if the check fails there |
| A2 | Pan rim | the silicone rim as a **flat** ring: its whole top is one plane, the four pan steps (10, 11, 12, 12.5 in) stay underneath | upside down, flat top on the bed, steps up |
| A3 | Spring ring | replaces the soft gasket: centres the fan unit in the hole and pushes it up off the glass with flat arms (travel 0.8) so that the lid does not rattle | flat |
| A4 | Cap floor | flat air-slot floor instead of a 7.8 degree cone, with skirt, basket pips, nozzle lip, 12 nozzle ribs, ring rib with gates | upside down, flat top face on the bed |
| A5 | Cap chimney | split off the cap; base flange under the floor, joined for good | open: your choice |
| A6 | Filter frame | the seat of the bought silicone tube stays | bottom flange on the bed |
| A7 | Grease screen | printed grid, closed edge, instead of the etched disc | flat |
| A8 | Basket | flat bottom on the bed over the whole width; the air slots sit in a raised ring with two 45 degree flanks so that grease stays in the dish | upright |
| A9 | Tube and skirt | lower half of the lower body: a flat disc with the tube and the drum's skirt | upside down, disc on the bed |
| A10 | Vent plate | upper half of the lower body: flat plate with grille, bellmouth, lower vent lip, 36 slats, closed sides | upright, flat on the bed |
| A11 | Roof and neck | drum top with neck and motor seat | upright, flat underside on the bed; at most one breakaway disc under the motor seat |
| A12 | Head bowl | battery and board housing, flat floor; the raised grip sides become 45 degree bevels | upright, floor on the bed |
| A13 | Fan wheel (+ shroud if two pieces are needed) | same blades | back plate on the bed |
| A14 | Top plate with button | cap, lit ring and button in one plate: 36 small light holes over the LEDs, the button hangs on thin arms cut into the plate | top face on the bed |
| A15 | USB cover | thin strap that lies flush in the wall, springs open sideways and stays on the lid | on its edge |
An owner of parts may merge two parts or change a print position if that is better by these rules; the reason goes in the hand-over.

## 4. Decisions on the interfaces (owner first; the other side adapts)
1. **Heights.** Glass unchanged. The filter group (A6, A7, A8, skirt end, pips) may sit up to 2.5 lower than in R5, so that the flat cap floor has room. Basket bottom not below z -47.5. Lid top not above z 55.5.
2. **Dome and hub (package LID owns).** Hole r 46.0. Dome upper and lower faces at the hole as the glass, so A3 and the cap's ribs touch as in R5. The dome's foot: r 138.7 to 140.5 region may be reshaped for A2.
3. **Dome to rim (LID).** A2 carries the dome halves together like a hoop and is held on by a quarter-turn or snap that needs no tool; the lid is lifted by the head, so A2 must hang on the dome. A drop-in groove needs a 45 degree roof.
4. **Cap floor A4 (CAP owns).** Top face flat, at the height that leaves 2.0 +0.4/-0.2 square to the glass at the nozzle lip r 75.5; everywhere inside that at least R5's gap. The ribs touch the glass underside at r 75.5 as in R5 (the flat face on the bed cannot have ribs standing above it: form them as the outer wall's slits, as separate feet, or by lowering the lip; owner's choice, no supports).
5. **Cap to fan-unit tube (CAP owns both sides of the twist-lock; UNIT copies them).** Tube inside r 37.1, outside r 39.5, end z -12.3, flange r 42.0. Chimney outside r 36.7, inside r 34.2. Locks by a turn of about 20 degrees up a small ramp to a stop, held by two catches at 90 and 270 that are pressed **inward from inside the chimney** and are **blocked while the filter's two posts are in**. The way in is unique (uneven angles). R5's genders may be swapped (lugs on the tube, slots in the chimney). R5's upright tabs do not work in ABS (2 % across the layers): the catch arm must lie in the bed plane. CAP writes the tube's features as a function `tube_features(body)` in `pkg_cap.py`, which UNIT applies to A9.
6. **Tube-end seal and filter seal** stay the bought silicone tube (4.0 x 3.0) in the same grooves.
7. **Basket to cap (CAP owns).** Same push-up, turn, drop-in stop as R5 (pocket 1.0 deep); slot roofs in 45 degree shape where they are ceilings.
8. **A9 to A10 to A11 (UNIT owns).** A9's disc and A10's plate lie on each other in the height of R5's deck where possible. Three screws from below (hidden under the drum, at r 49.6, angles 60/180/300) hold A9 + A10 + A11 together; A3 seats on the screw bosses as R5's columns did (LID owns A3, seat heights from UNIT: boss lower end z = as R5's `zb`). Vent: 36 slats, opening about 6.9 square to the flow, closed over +-35 degrees at both grip sides.
9. **A11 to A12 (UNIT owns).** The neck's top flares at 45 degrees and is screwed to the head's floor from inside the bowl (countersunk, under the battery pad). Finger gap under the head 10.4 or more, neck r 22. The motor hangs in A11 as in R5 (four M2 from above through the neck, before the head goes on). Wire way r5: hole beside the motor, up the neck, to the board's edge at 112 degrees.
10. **Head inside (UNIT).** Same pack pocket 55 x 69 x 7.8, board dia 88 x 1.0 with its underside at R5's height above the floor, same notches; board layout comes from `pcb/r5_board` (being drawn at the same time; LED ring r 40.9 to 41.4, 36 LEDs every 10 degrees from 95 with the two beside the USB at 82 and 98, switch in the centre, USB at the back, three motor pads at 112 degrees). Light holes must accept an LED anywhere from r 40.5 to 41.8.
11. **A14 (UNIT).** Turns or snaps into the wall with no screw and no visible tool mark; the holes line up with the LEDs only in the closed position; button: disc dia 14 on two or three arms in the plate's plane, 0.3 to 0.6 travel at 2 to 4 N including the switch's 1.6 N, a pip above the switch with 0.1 to 0.2 play, flush or 0.6 sunk. The plate holds the board down.
12. **A15 (UNIT).** Anchored in the wall under A14, cannot get lost, covers the port flush, lip or bump holds it shut, thumb edge to open, springs clear of a plug body 12.5 x 7.
13. **Bought parts** stay those of R5: motor, 2 + 4 + 3 screws (kinds may change), battery, board, silicone tube, filter cloth, foam pad.

## 5. Files
`cad/r5_abs/common.py` (lead; ask before changing), `pkg_lid.py` (A1 to A3), `pkg_cap.py` (A4 to A8), `pkg_unit.py` (A9 to A15). Each package has `parts()` returning a list of `Part(no, name, qty, body, ops, colour, note, settings)`:
`body` = shape in its assembled place (home, closed), `ops` = moves to the print position, `sup` = breakaway pieces in the assembled frame. `python3 pkg_x.py` writes `out/stl`, `out/brep` and prints its checks.
Nobody edits `cad/r5`, `docs/r5` or `cad/p1`.

## 6. As built (state of the delivered files; where this differs from sections 2 to 4, this section counts)
- **18 files, 22 pieces, cut for a Creality K1 (bed 220 x 220 x 250).** The wheel's shroud is its own part **A16**, glued onto the eleven blade feet of A13. No piece with its brim is larger than 192 x 178; `common.py` fails any part over 210 x 210 or 250 high.
- **Dome: four quarters, A1 twice and A17 twice**, standing on a flat cut face in print, slicer brim 15, two breakaway fins tied on by small necks. The faces that lay on the bed (seam A, in line with the USB port) are lined up by two straight pieces of 1.75 filament a side and locked by two slanted ones. The faces that stood upright (seam B, across) have one straight pin a side and a printed strap that clicks into a pocket (0.6 of room). Ten pins, holes 2.1. Glue on both seams; tape holds them shut while it sets.
- **Pan rim: four quarters, A2 twice (with catch arm) and A18 twice (plain)**, cut at 0, 90, 180 and 270 degrees, printed flat top down. Each joint is two fork keys pressed straight down into two sockets (hooks 0.2 larger than the socket: a light press fit; a tongue between the prongs stops them letting go). Their brim is three one-layer strips drawn into the file; slicer brim 0, because a slicer's brim would fill the groove the dome's foot turns in. Glued at the keys only, with the dome locked in as the gauge.
- **A3:** each of the three feet ends in two prongs with an open slot for the fin of A9.
- **A5:** two strips one layer thick close the first layer in front of the tooth windows; they come off with the brim.
- **A13:** shaft and both wheel screws sit in one slot 7.3 x 2.3.
- **A14:** four lugs at the edge lock it by a 14 degree turn; four separate feet beside the resting places stand 0.20 over the board. Pip 0.50 over the switch; button arms 0.6 thick; travel about 0.75 until the switch clicks.
- **A15:** slides down 7.2 in a T-shaped slide (tongues 0.9 behind wall lips 0.9), two clicks, stop at the bottom, held under A14 at the top. It does not bend open.
- **Pack pocket:** for two cells of at most 53.0 x 34.8 x 5.8 side by side; wire ways round both back corners; 1.0 soft foam without foil under the cells, slotted over the motor wires; heat pad 10 x 8 between cells and board.
- **Screws:** the three M3 x 20 hold in 3 to 4 turns (rule 2 asks for 5). Accepted: they are tightened once and only until the head touches.
- **Vent:** only the lower lip is part of A10; the opening is about 6 % narrower at the fresh-air ring than in R5.
- **Checks:** `check_lid.py`, `check_cap.py`, `check_unit.py`, `integrate.py build clash move`. Times and weights: `cad/r5_abs/out/print_times.json`.
