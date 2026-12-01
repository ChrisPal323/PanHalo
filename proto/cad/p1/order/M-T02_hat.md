# M-T02 hat: order sheet

Hat: motor pocket, 3 posts M3 blind, lead slot (one file, published motor height).

| | |
|---|---|
| Revision | r3 (unchanged in r4; changed in release r3 of 29 Nov 2026: post holes flat-bottomed 4.2 deep with 3.7 of thread): the same r3 files |
| Service | PCBWay CNC machining |
| Process | CNC turning and milling |
| Material | Aluminum 6061-T6 (stock: bar dia 55) |
| Colour | Black |
| Finish | Anodized, Type II, NO bead blasting (not 'bead blast anodized'); seat, post tops and threads masked (drawing) |
| Quantity | 2 (1 used, 1 spare) |
| Files to upload | `proto/cad/p1/out/step/P1_M-T02_hat_r3.step`, `proto/cad/p1/drawings/P1_M-T02_hat_r3.pdf` |
| Gate | Order only after the motors have arrived and passed the ruler check of the order guide (base holes 12 mm apart across a diagonal pair? bell-face holes 5 mm apart? shaft stub 1.5 mm?): the hat, the hub cup and the wheel are drawn round the FlyFishRC Flash 2004. |
| How these words were confirmed | PCBWay's page words (Aluminum 6061-T6 / 6061-T651, Stainless steel 304, POM-C, Anodized Type II, Black / Clear) read in search results, pages not opened; the order form not seen: UNCONFIRMED (proto/research/R14_pcbway.md). PCBWay: the form's choices win over the drawing, so choose the finish and the threads on the form itself. |

## Remarks to paste (into PCBWay's notes field; addressed to PCBWay)

> Finish: Anodized, Type II, NO bead blasting (not 'bead blast anodized'). Please do not blast: thin walls and small threads. Colour: black. Coating: 8 to 12 um wanted; your standard film for this colour is accepted: please state its thickness in the quote. Untoleranced sizes ISO 2768-m; every thread is stated on the 2D drawing (tapped holes are modelled at tap-drill size in the STEP). The attached drawing PDF states every thread, tight tolerance and masking: please read it with the STEP. Mask before anodising: motor seat, post tops, all threads. 3 x M3-6H BLIND: tap drill 2.5 flat-bottomed 4.2 deep, full thread 3.7 deep; 0.9 of metal must stay under the hole (do not drill through the flange) (drawing issue B, 29 Nov 2026).

## On arrival (by eye and ruler only; trying parts together by hand is allowed)

- Look: three posts with clean threads; motor seat bare (masked); lead slot open.
- Try: the motor sits in the pocket and the four M2 x 4 screws draw it up; an M3 x 5 runs into each post by hand.

Source: drawing (machined and sheet parts) and STEP above; `proto/cad/p1/PART_LIST.md`; brief 10.12 (simplified design), 10.14 (appearance) and 10.15 to 10.45 (round r4); `proto/docs/r4/RELEASE_r4.md`. Sheet written by `proto/cad/p1/order.py` (release r4, 1 Dec 2026; supplier PCBWay on the founder's instruction of 1 Dec 2026, brief 10.50: the supplier changed, the design did not; `proto/research/R14_pcbway.md`).
