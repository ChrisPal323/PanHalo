# R5 3D model

The simpler redesign of `docs/r5/R5_DESIGN.md` (revision C) as a 3D model: all 22 kinds of part, 1,312 g, top 127.6 above the rim of a 10 in pan.
It is a design model. Nothing has been built, quoted, measured, or run in the airflow tool in this shape.

| File | What it does |
|---|---|
| `model.py` | builds every part: `python3 model.py <folder>` (about 35 s), needs `docs/r5/R5_geom.py` and the r4 helpers in `../p1` |
| `check.py` | looks for parts that run into each other, adds up the mass: `python3 check.py <folder>` (about 15 s) |
| `steps.py` | writes one STEP file per sub-assembly from the same folder |
| `r5_lid_step.zip` | the whole lid as one STEP file, every part named and coloured |

## Where the model differs from the definition, and why

Modelling the parts showed these faults in the definition. The model has the corrected shape; the body of `R5_DESIGN.md` (revision B) still holds the old sizes.

1. **Filter cross beam ran into the cap.** From about r 52 outwards its top now follows the cap's floor, 1.8 below it, so that the filter can rise when the basket is taken off.
2. **Filter seal had no room.** A 4 x 3 tube squeezed to 3 high needs about 4.6 of width and had 3.6. The frame's outer radius is 68.5 (was 70.4) and the seal's centre is at r 71.3 (was 72.2).
3. **The board hardly rested on anything** (0.4 ledge). Three wider seats were added: left, right and front.
4. **Vanes met the three screw posts.** All vanes are turned by 5 degrees.
5. **Motor shaft met the wheel screws' heads.** The definition's 4.5 heads do not fit at 5.0 centres beside the 1.5 shaft. The model has 3.4 heads; screws of that kind still have to be found.
6. **The battery's corners met the head.** The raised sides start their rise at x 28.6 (was 27) and the board ledge has shallow notches for the pack.
7. **The motor wires crossed the pack.** Their trench now runs straight to the solder pads (at 112 degrees), not to the back.
8. Tube-end seal drawn 3.08 wide to fit its groove.

## Drawn in a simplified way

- The circuit board is the released board 20 (`../../pcb/r5_board`, revision 3), read by `board20.py`: real outline, all 151 parts at their places, the maker's USB socket. Never built.
- Fitting it changed the lid a little: the USB opening and cover follow the real socket, the wall at the tool slot is smaller, and there is a pocket for the cell wires at the pack's back right corner (the drawn 1.65 wires have about 0.1 there; use thin leads).
- Cap lugs: flat ramp with one lead-in step. Filter cloth: 1.2 thick (2.1 cannot be folded at a 6 pitch in 9.7 height).
- Seals and the gasket are drawn as squeezed in the closed lid.

`check.py` still lists small overlaps on purpose: screw threads in their holes, windings on the bearing tube. The motor wires also touch the upper body by 0.06 mm3.

- The etched mesh's holes (about 15,500 of 0.5) are not drawn.

## The safety review of 31 December 2026 and what was done

Owner's decision: **no fire feature and no beeper**; warnings are light patterns. So the reviewer's pan-fire point stays open by decision: the lid cannot smother a fire.

| Point | Done |
|---|---|
| Basket could turn off by itself | drop-in stop in every hook slot |
| Exhaust at the hand | vent closed at both grip sides, higher elsewhere |
| Battery kept heating after the stop | cells for higher temperature, new steps, light warning. In the worst case calculated the cells still reach about 80 C if nobody lifts the lid |
| Raw-cut mesh | etched disc with a solid edge |
| Tool slot beside the bare pouch | wall between them |
| Build order, loose cells | solder first, pack last; no loose cells |
| Food grade | statements asked for; none found for the dyed nylon |

Not checked: strength of the cap's lock, breaking of the glass, fit on real pans.

## Airflow check of the closed vent

A simplified 3D airflow model (quarter of the lid, hand as a block, no slats, no fan swirl, walls that give off no heat); not a measurement.

- Air touching the hand at Medium: 55 C average and 64 C peak with the full ring, room temperature with the closed sides; the same at Low. In reality expect about 25 to 35 C (est.). The drum roof under the fingertips stays at about 50 to 60 C (est.).
- No exhaust returns to the fresh-air gap at Medium or Low. The fan works about 3 Pa harder at Medium.
- The warm air now leaves to the front and back: about 46 C at 200 mm from the centre, 37 C at 400 mm.
- Not run: High, draughts, a cold start, a finer mesh. The jet leaves at about 24 degrees, flatter than the 27 to 33 aimed at: do a smoke test at switch-on.
- With the fan off over boiling food, steam still leaves the fresh-air gap below the fingers. Hold the lid at the two raised sides and lift it with the fan running. If the fan has stopped, take the pan off the heat, wait, and use an oven mitt.
