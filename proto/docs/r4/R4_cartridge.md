# Round r4: the replacement filter cartridge. Design definition of the part (30 November 2026)

**Status: SKELETON with the lead's baseline numbers. Sections are filled and checked one at a time; a section that
still says "baseline, not checked" has not been worked yet.**

What this file is: the definition of the cartridge as a part (frame M-C10, its seals, its key, the pack and the carbon
in it), with numbers and the checks behind them. How it is made, changed and cleaned, its life and the product version
are in `R4_cartridge_use.md` (another engineer). The model follows this file after three reviews and a closing revision.

Frame of reference: r from the lid's axis, z up, mm. z = 0 is the glass's outer surface at r 46. Every height is for
the cap locked on the nut, 3.0 mm glass. Angles are in the cap's own frame (keys of the cap at 30, 150, 270 degrees).

Scripts and pictures: `proto/docs/r4/lid/cart_*.py`, `cart_*.png`, `cart_numbers.json`.

## 1. In plain words

(written last)

## 2. The frame M-C10: one printed part

Baseline, not checked.

| Element | Baseline (r, z) |
|---|---|
| Ring wall | r 69.2 to 70.4, z -31.0 to -21.4 |
| Flange | r 70.4 to 73.0, z -31.0 to -30.0, on the basket's ledge (ledge top z -31.05, inner radius 71.0) |
| Pack support | comb bars or printed pleat ribs under the pack |
| Three spokes | 1.5 wide, at 0, 120, 240 degrees, 1.0 under the cap's underside |
| Cup | outside dia 66.7, wall 1.2, z about -14 to 5.75, floor grid, snap-in top grid |

## 3. What sets the height and what holds the cartridge

Baseline, not checked.

## 4. Seals

Baseline, not checked. Outer band against the skirt bore (r 70.85); cup seal against the chimney bore (r 33.75).

## 5. One way only, and "cannot be left out unnoticed"

Baseline, not checked.

## 6. The pleat pack and the carbon

Baseline, not checked. Pack: dia 138, 10 deep, 46 pleats at 3.0 pitch. Carbon: discs dia 64 stacked to about 20 mm.

## 7. Flow and pressure

Baseline, not checked. Plenum entry 15.0 cm2 (r3); spokes take about 2 % (the lead accepts up to 4 %).

## 8. Temperatures and materials

Baseline, not checked. Fumes 87 to 104 C, cap 72 to 102 C; frame MJF PA12.

## 9. What changes on other parts

Baseline, not checked. Deleted: M-C04 (aluminium frame), G8 (carbon wrap), the plug's three sealant dabs.

## 10. Closing sections

### 10.1 Parts new, changed, deleted
### 10.2 Parameter block for `proto/cad/p1/params_r4_lid.py`
### 10.3 Checks the model must pass
### 10.4 Changed assembly steps
### 10.5 Risks and UNCONFIRMED
### 10.6 Requests to the other definition (making and use)
### 10.7 Questions for the lead
