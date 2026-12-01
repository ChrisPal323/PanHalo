# M-G03 button: order sheet

Button: sealed black TPU insert, face dia 12 (0.5 under the head's top), flexing ring 0.45, skirt with a retaining bead that snaps under the cap's hole.

| | |
|---|---|
| Revision | **r4** (release of 1 Dec 2026, new part: sealed black TPU button insert with its own retaining bead (replaces the button cap)) |
| Service | home print (FDM), or PCBWay 3D printing (FDM, TPU 95A HF, black) if it gives an even matt face (brief 10.31 item 3) |
| Process | FDM TPU 95A |
| Material | TPU 95A flexible filament |
| Colour | black |
| Finish | as printed, the seen face smooth |
| Quantity | 3 (one of each pad length, R4_head 5) |
| Files to upload | `proto/cad/p1/out/step/P1_M-G03_button_r4.step` |

## Remarks to paste

> Flexible TPU 95A, black, matt. The ring is 0.45 thick and the bead 0.4 proud ON PURPOSE: please do not thicken them.

## On arrival (by eye and ruler only; trying parts together by hand is allowed)

- Look: the face flat and smooth; the bead even all round under the rim.
- Try: pressed into the cap's hole from above it snaps in and sits 0.5 under the top (a ruler across the top does not touch it); it takes a deliberate pull with a fingernail to come out (est. 3 to 8 N); pressed, it clicks once.

## Or print it at home (FDM)

- File: `proto/cad/p1/out/step/P1_M-G03_button_r4.step` (pad bottom z 53.55; print the 53.40 and 53.70 lengths too, R4_head 5).
- Material: TPU 95A, black, matt.
- Orientation: face down on a smooth bed (the seen face is the smooth one); no supports.
- Settings (est.): layer 0.1 mm; 3 walls; 100 % infill; nozzle 225-235 C, bed 50 C; 15 mm/s.
- Fit: press it into the cap's hole from above until the bead snaps under the plate; a film of RTV108 in the seat at final assembly seals it (brief 10.40 item 2). Choose the pad length with which it clicks once and does not tick.

Source: drawing (machined and sheet parts) and STEP above; `proto/cad/p1/PART_LIST.md`; brief 10.12 (simplified design), 10.14 (appearance) and 10.15 to 10.45 (round r4); `proto/docs/r4/RELEASE_r4.md`. Sheet written by `proto/cad/p1/order.py` (release r4, 1 Dec 2026; supplier PCBWay on the founder's instruction of 1 Dec 2026, brief 10.50: the supplier changed, the design did not; `proto/research/R14_pcbway.md`).
