# M-G06 light-tray: order sheet

Light tray: white PETG on the head board: hoop, chamber walls, a baffle before each of the 18 LEDs, a perforated floor sheet 0.4 with 112 pads that stop the cap's plate, four countersunk lugs.

| | |
|---|---|
| Revision | **r4** (release of 1 Dec 2026, new part: white PETG light tray: baffles, perforated floor sheet 0.4 with pads (replaces the light arcs)) |
| Service | home print (FDM): not ordered |
| Process | FDM, any 0.4 nozzle printer |
| Material | PETG, white, opaque |
| Colour | white |
| Finish | as printed (floor sheet on the bed, no supports) |
| Quantity | 1 (+1 spare) |
| Files to upload | `proto/cad/p1/out/step/P1_M-G06_light-tray_r4.step` |

## Remarks to paste

> Home print; see the printing notes below.

## On arrival (by eye and ruler only; trying parts together by hand is allowed)

- Look: one piece; every window in the floor sheet open; 112 small pads standing; the baffles whole.
- Try: it lies flat on the head board with nothing of the board touching it; the four M2 flat-head screws sit flush in its lugs.

## Or print it at home (FDM)

- File: `proto/cad/p1/out/step/P1_M-G06_light-tray_r4.step` (as it prints: the floor sheet and the lugs on the bed).
- Material: white, opaque PETG (one spool, purchase line 30). Not PLA: the head reaches about 64 C under its rim [E-B7].
- Orientation: as the file lies; no supports (the walls, baffles and pads stand up from the sheet).
- Settings (est.): layer 0.1 mm (the sheet is 0.4: four layers); 2 walls; 100 % infill; nozzle 235-240 C, bed 80 C; slow (25 mm/s).
- Light: the baffles and the evenness are tuned on the first boards with this print (brief 10.35 item 3); the graded window is the first tuning print.

Source: drawing (machined and sheet parts) and STEP above; `proto/cad/p1/PART_LIST.md`; brief 10.12 (simplified design), 10.14 (appearance) and 10.15 to 10.45 (round r4); `proto/docs/r4/RELEASE_r4.md`. Sheet written by `proto/cad/p1/order.py` (release r4, 1 Dec 2026; supplier PCBWay on the founder's instruction of 1 Dec 2026, brief 10.50: the supplier changed, the design did not; `proto/research/R14_pcbway.md`).
