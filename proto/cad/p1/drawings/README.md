# Drawings (release r3, 29 Nov 2026: simplified design of brief 10.12 with the corrections of brief 10.14)

One PDF per machined part (JLCCNC machining) and a PDF plus DXF per sheet part (JLCCNC sheet metal): every thread stated,
tapped holes at tap-drill size in the STEP, untoleranced sizes ISO 2768-m, finish remark on each drawing.

- Machined, lower lid (`lid_drawings.py`): M-D02 seat ring, M-D05 top ring, M-H01 hub, M-H02 clamp nut, M-C01 cap, M-C02 nozzle ring, M-C04 filter frame, M-K01 basket.
- Machined, upper lid (`puck_drawings.py`, issue B of 29 Nov 2026 for brief 10.14 and the audits): M-T02 hat (one file; post holes G-7), M-FW03 hub cup (black; recess G-4), M-FW05 clamp ring (black; bore 28.4, G-8), M-S01 column sleeve, M-S02 floor spacer. The polycarbonate top ring M-G02 is gone: the head cap M-G02 is printed (STEP only).
- Sheet (PDF + DXF): M-F01 inlet guard, M-G05 spreader plate (a strip, issue B, G-5); tools M-X01, M-X03A to E, M-X06a, M-X06b.
- `sketch_*.svg`: section sketches cut from the model (`sketches.py`).

Printed parts (JLC3DP) need no drawing: their STEP files in `out/step/` are the order.

**Release r3 file names (`revision.py`):** a drawing of a part that changed in r3 ends in `_r3` (PDF and DXF), the same as its STEP:
M-D02, M-D05, M-H01, M-H02, M-C01, M-C02, M-C04 (`lid_drawings.py`), M-T02, M-FW03, M-FW05 and M-G05 (`puck_drawings.py`), and the
template M-X03C. Their title block says "release r3, part changed in r3, drawing issue B". Unchanged parts keep their `_r2` drawings
(M-K01, M-S01, M-S02, M-F01 and the other tools): the part is the same solid as in r2, compared by volume, area, centre of mass and
inertia with the released r2 assembly (`review/integ_r3/find_changes.py`). Re-make one drawing with
`python3 lid_drawings.py M-D02` or `python3 puck_drawings.py M-T02`.
