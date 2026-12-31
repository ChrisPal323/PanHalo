# R5 3D model

The simpler redesign of `docs/r5/R5_DESIGN.md` (revision B) as a 3D model: all 23 kinds of part, 1,313 g, top 127.2 above the rim of a 10 in pan.
It is a design model. Nothing has been built, quoted, measured, or run in the airflow tool in this shape.

| File | What it does |
|---|---|
| `model.py` | builds every part: `python3 model.py <folder>` (about 35 s), needs `docs/r5/R5_geom.py` and the r4 helpers in `../p1` |
| `check.py` | looks for parts that run into each other, adds up the mass: `python3 check.py <folder>` (about 15 s) |
| `steps.py` | writes one STEP file per sub-assembly from the same folder |
| `r5_lid_step.zip` | the whole lid as one STEP file, every part named and coloured |

## Where the model differs from the definition, and why

Modelling the parts showed these faults in the definition. The model has the corrected shape; `R5_DESIGN.md` and `R5_geom.py` still hold the old sizes.

1. **Filter cross beam ran into the cap.** From about r 52 outwards its top now follows the cap's floor, 0.6 below it.
2. **Filter seal had no room.** A 4 x 3 tube squeezed to 3 high needs about 4.6 of width and had 3.6. The frame's outer radius is 69.3 (was 70.4, wall 2.0) and the seal's centre is at r 71.65 (was 72.2).
3. **The board hardly rested on anything** (0.4 ledge). Three wider seats were added: left, right and front.
4. **Vanes met the three screw posts.** All vanes are turned by 5 degrees.
5. **Motor shaft met the wheel screws' heads.** The definition's 4.5 heads do not fit at 5.0 centres beside the 1.5 shaft. The model has 3.4 heads; screws of that kind still have to be found.
6. **The battery's corners met the head.** The raised sides start their rise at x 28.6 (was 27) and the board ledge has shallow notches for the pack.
7. **The motor wires crossed the pack.** Their trench now runs straight to the solder pads (at 112 degrees), not to the back.
8. Tube-end seal drawn 3.08 wide to fit its groove.

## Drawn in a simplified way

- The new circuit board is not laid out. Its parts are the right kinds and sizes; their places are illustrative.
- Cap lugs: flat ramp with one lead-in step. Filter cloth: 1.2 thick (2.1 cannot be folded at a 6 pitch in 9.7 height).
- Seals and the gasket are drawn as squeezed in the closed lid.

`check.py` still lists small overlaps on purpose: screw threads in their holes, windings on the bearing tube, bead wires in the bead. The motor wires also touch the upper body by 0.06 mm3.
