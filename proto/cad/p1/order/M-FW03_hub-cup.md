# M-FW03 hub-cup: order sheet

Hub cup: bore 1.50 H7, flange with 3 x M2 through.

| | |
|---|---|
| Revision | r3 (unchanged in r4; changed in release r3 of 29 Nov 2026: recess dia 9 x 0.3 reaches the bore (no 0.01 collar); black anodise): the same r3 files |
| Service | PCBWay CNC machining |
| Process | CNC turning and milling |
| Material | Aluminum 6061-T6 (stock: bar dia 40) |
| Colour | Black |
| Finish | Anodized, Type II, NO bead blasting (not 'bead blast anodized'); bore and threads masked (drawing) |
| Quantity | 2 (1 used, 1 spare) |
| Files to upload | `proto/cad/p1/out/step/P1_M-FW03_hub-cup_r3.step`, `proto/cad/p1/drawings/P1_M-FW03_hub-cup_r3.pdf` |
| Gate | Order only after the motors have arrived and passed the ruler check of the order guide (base holes 12 mm apart across a diagonal pair? bell-face holes 5 mm apart? shaft stub 1.5 mm?): the hat, the hub cup and the wheel are drawn round the FlyFishRC Flash 2004. |
| How these words were confirmed | PCBWay's page words (Aluminum 6061-T6 / 6061-T651, Stainless steel 304, POM-C, Anodized Type II, Black / Clear) read in search results, pages not opened; the order form not seen: UNCONFIRMED (proto/research/R14_pcbway.md). PCBWay: the form's choices win over the drawing, so choose the finish and the threads on the form itself. |

## Remarks to paste (into PCBWay's notes field; addressed to PCBWay)

> Finish: Anodized, Type II, NO bead blasting (not 'bead blast anodized'). Please do not blast: thin walls and small threads. Colour: black. Coating: 8 to 12 um wanted; your standard film for this colour is accepted: please state its thickness in the quote. Untoleranced sizes ISO 2768-m; every thread is stated on the 2D drawing (tapped holes are modelled at tap-drill size in the STEP). The attached drawing PDF states every thread, tight tolerance and masking: please read it with the STEP. Black so that no bright metal shows through the exhaust seam (drawing issue B, 29 Nov 2026). The recess dia 9 x 0.3 in the floor's top reaches the bore (no thin collar): the H7 length is the 0.9 of floor under it. Webs of 0.65 between the bore and the two dia 2.2 holes are intended (motor maker's screw spacing 5.0 and shaft 1.5). Mask the dia 1.50 H7 bore and the M2 threads. M2 tapping is required: if PCBWay does not tap M2, do not order this part and tell the lead (an M2 nut does not fit under the flange: its flat meets the cup wall at r 15.0) [REVIEW R-6].

## On arrival (by eye and ruler only; trying parts together by hand is allowed)

- Look: bore clean and round; six vents open.
- Try: it slides onto the motor's shaft stub and sits flat on the bell face.

Source: drawing (machined and sheet parts) and STEP above; `proto/cad/p1/PART_LIST.md`; brief 10.12 (simplified design), 10.14 (appearance) and 10.15 to 10.45 (round r4); `proto/docs/r4/RELEASE_r4.md`. Sheet written by `proto/cad/p1/order.py` (release r4, 1 Dec 2026; supplier PCBWay on the founder's instruction of 1 Dec 2026, brief 10.50: the supplier changed, the design did not; `proto/research/R14_pcbway.md`).
