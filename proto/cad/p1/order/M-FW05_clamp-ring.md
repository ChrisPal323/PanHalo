# M-FW05 clamp-ring: order sheet

Wheel clamp ring with 3 solid pins and 3 countersinks.

| | |
|---|---|
| Revision | r3 (unchanged in r4; changed in release r3 of 29 Nov 2026: bore 28.4; black anodise): the same r3 files |
| Service | PCBWay CNC machining |
| Process | CNC milling |
| Material | Aluminum 6061-T6 (stock: plate 2 mm or bar) |
| Colour | Black |
| Finish | Anodized, Type II, NO bead blasting (not 'bead blast anodized') |
| Quantity | 2 (1 used, 1 spare) |
| Files to upload | `proto/cad/p1/out/step/P1_M-FW05_clamp-ring_r3.step`, `proto/cad/p1/drawings/P1_M-FW05_clamp-ring_r3.pdf` |
| How these words were confirmed | PCBWay's page words (Aluminum 6061-T6 / 6061-T651, Stainless steel 304, POM-C, Anodized Type II, Black / Clear) read in search results, pages not opened; the order form not seen: UNCONFIRMED (proto/research/R14_pcbway.md). PCBWay: the form's choices win over the drawing, so choose the finish and the threads on the form itself. |

## Remarks to paste (into PCBWay's notes field; addressed to PCBWay)

> Finish: Anodized, Type II, NO bead blasting (not 'bead blast anodized'). Please do not blast: thin walls and small threads. Colour: black. Coating: 8 to 12 um wanted; your standard film for this colour is accepted: please state its thickness in the quote. Untoleranced sizes ISO 2768-m; every thread is stated on the 2D drawing (tapped holes are modelled at tap-drill size in the STEP). The attached drawing PDF states every thread, tight tolerance and masking: please read it with the STEP. Bore dia 28.4. The countersinks leave a 0.3 land to the outside edge: intended, please do not change (drawing issue B, 29 Nov 2026).

## On arrival (by eye and ruler only; trying parts together by hand is allowed)

- Look: three pins under the ring, three countersinks on top; flat on the table.
- Try: the pins drop into the wheel's notches.

Source: drawing (machined and sheet parts) and STEP above; `proto/cad/p1/PART_LIST.md`; brief 10.12 (simplified design), 10.14 (appearance) and 10.15 to 10.45 (round r4); `proto/docs/r4/RELEASE_r4.md`. Sheet written by `proto/cad/p1/order.py` (release r4, 1 Dec 2026; supplier PCBWay on the founder's instruction of 1 Dec 2026, brief 10.50: the supplier changed, the design did not; `proto/research/R14_pcbway.md`).
