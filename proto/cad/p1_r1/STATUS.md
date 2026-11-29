# P1 CAD package: status log (kept current; the machine can restart without warning)

Job: CAD skeleton (params, fits, bought models, interfaces, design points of the lead's rulings).
If you are resuming: read this log, then continue from the last line.

- 2026-11-24 start: inputs read (brief 7 and 8, architecture, R1, R2, bought_parts.csv, V4 sources).
  Decisions taken while reading (worked out in DESIGN_NOTES.md):
  * Module B: blower located by its BODY (corner/side ribs), not its inlet -> drum Ø123 independent of the
    unconfirmed inlet-axis offset; deck hole r 30.5 covers an inlet offset up to 6 mm.
  * Blower floats on a 3.2 mm closed-cell silicone sponge (seal ring round the inlet + pads): takes the stack-up.
  * Plate on the blower's top face inside the neck (heat sinks into the blower's own airflow);
    drum top and neck merged into one MJF part; crowned skin gives a wire crawl space over the blower.
  * Rim: thin rings are the clamp springs; washer stacks as hard stops in the silicone at every screw.
  * Basket: turned + milled 6061, walls 1.0; flange thickened on the food side (-0.65 mm under the flange),
    dish thickened on the inside (food room 30.0 kept).
- 02:10 INTERFACES.md rev 1 written (board jobs were already running: their early choices for the head board
  are adopted: Ø82 with flat y +40.6, holes r 37 at 60/120/240/300, LEDs r 39.5). Studies: studies/seam_study.py
  (seam arc 120 deg chosen), studies/basket_slots_study.py (114 radial slots, 12.8 cm2 surface area).
  Next: params.py, fits.py, lib.py, bought/, part modules, assembly/checks/export, DESIGN_NOTES.md.
- 02:40 params.py, fits.py, lib.py, bought/catalog.py written and run. lid_dome_rim.py (REAL): dome 280.3 g,
  rim parts + hardware 421.3 g. lid_basket.py (REAL): 116 slots, 12.89 cm2 (CAD removed volume / wall = analytic),
  basket 70.8 g with the turned 'lip' ledge. Next: lid_hub_cart.py (skeleton), puck modules, assembly/checks/export.
- 03:15 All six part modules build valid shapes (46 parts, 15 s): lid_hub_cart (skeleton), puck_drum_b, puck_top,
  puck_head; assembly.py mass budget 1,278.2 g with the blower at its worst-case 100 g (target 1,300).
  Next: checks.py (interference, sweeps, clearances, process rules, flow areas, mass), export.py, sketches, DESIGN_NOTES.md.
- 03:55 checks.py found 28 real problems in the first full run (rim hardware heights, hub L-slot cut skipped by OCC,
  worst-case blower envelope too tall, thermostat touching the blower, board screw tips below the plate, USB opening,
  basket rim touching the cap, light-ring 0.5 mm neck). All fixed: cut_all now cuts one by one; board screws are
  M3x10 countersunk up from the plate (INTERFACES B3 updated: keep-out r 5.0 round the holes); light ring re-sectioned.
  sketches.py and studies/rim_stiffness_study.py written. Full checks rerunning.
- 04:20 DESIGN_NOTES.md rev 1 written (sections 1-7), README.md, order/README.md, drawings/README.md. INTERFACES B7
  (USB-C mouth at y 41.1, counterbore outside) added. Last full checks run: 6 failures, all fixed; rerunning.
  Next: final checks, export (STEP), sketches, final numbers into DESIGN_NOTES section 4.
