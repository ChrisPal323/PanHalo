# Round r4: the head's mechanics. Design definition (30 November 2026)

**Status: SKELETON with the baseline's numbers. Sections are filled one at a time; a section marked "(open)" is not
done yet.** The model follows this file after three reviews and a closing revision. Nothing here has been built.

Starting point: `R4_head_baseline.md` (the lead's baseline). Rulings: brief 10.15, 10.18, 10.19, 10.23, 10.26.
The light and the USB port are in `R4_head_light_port.md` (another engineer). Scripts: `head/mech_*.py`.

Frame: the lid frame of `proto/cad/p1/params.py`: r from the axis, z up, mm; z 0 = the glass's outer surface at r 46;
angles counter-clockwise from +x seen from above; +y (90 degrees) is the back with the USB-C port; -y (270) faces the
cook. "(est.)" = estimate by calculation. "UNCONFIRMED" = nobody has checked it on a real part or a data sheet.

## 1. In plain words

(open: written last)

## 2. The stack and the height

(open) Baseline: collar top z 37.0; floor 37.0 to 38.5; pack 39.56 to 50.06; board 50.9 to 51.9; top plate 53.6 to
54.6; head top z 54.6 = 127.6 mm above the seat plane.

## 3. The closure

(open; first finding, measured: `head/mech_measure_r3.py`) **The baseline's lugs cannot be fitted.** The head board is a
full disc of r 37.30 (LED corners reach r 37.20) and it is on its posts when the cap goes on. A lug whose inner edge is at
r 36.0 would have to pass through the board: 1.3 mm of overlap. Everything of the cap that ends up below the board must
come down outside r 37.7 (0.4 clear of the board), so the cap has only the ring r 37.7 to 40.0 (2.3 mm) for its wall
and its lock. The closure is therefore redrawn: **keys on the base that reach outward into pockets in thickened pads of
the cap's wall** (radial overlap 1.15 mm, not 2.0). Numbers follow.

## 4. The top plate

(open) Baseline: plate z 53.6 to 54.6 (1.0 thick), three or four pads on the light tray between r 15 and r 28.

## 5. The button

(open) Baseline: dish dia 14, 0.6 deep; ring thinned to 0.5 over r 7 to 12; pad 0.1 above the switch (SW1 top
z 53.4).

## 6. Board and tray fixing

(open) Baseline: four posts dia 8 at (+-24.7, +-24.7), M2 insert 94459A120 (hole 3.3 x 4.7), four M2 x 6 flat-head
screws 92125A052 through the tray's lugs (1.3 thick) and the board.

## 7. Head to collar

(open) Baseline: four M3 inserts 94459A130 in the collar's lobes at (+-16.0, +-26.5), hole 4.0 x 5.0, boss 7.0.

## 8. Insulation

(open) Baseline: closed-cell silicone sponge disc 0.8 mm under the pack instead of the aerogel disc.

## 9. Assembly order and service

(open)

## 10. Closing sections

### 10.1 Parts new, changed, deleted
### 10.2 Parameter block for `proto/cad/p1/params_r4_head.py`
### 10.3 Checks the model must pass
### 10.4 Changed assembly and service steps
### 10.5 Firmware rules
### 10.6 Risks and UNCONFIRMED
### 10.7 Requests to the other definition (light and port)
### 10.8 Questions for the lead
