# M-H02 clamp-nut: order sheet

Clamp nut: M87.6 x 1.5 internal, 3 L-slots, 3 lumps M3, 6 posts.

| | |
|---|---|
| Revision | r3 (unchanged in r4; changed in release r3 of 29 Nov 2026: L-slots as the keyseat cutter leaves them; spokes end on the ring's flat top; round-ended sight notches): the same r3 files |
| Service | PCBWay CNC machining |
| Process | CNC turning, milling from below, keyseat cutter |
| Material | Aluminum 6061-T6 (stock: bar) |
| Colour | Black |
| Finish | Anodized, Type II, NO bead blasting (not 'bead blast anodized') |
| Quantity | 2 (1 used, 1 spare) |
| Files to upload | `proto/cad/p1/out/step/P1_M-H02_clamp-nut_r3.step`, `proto/cad/p1/drawings/P1_M-H02_clamp-nut_r3.pdf` |
| Gate | Order only after a pan-lid factory has confirmed the dome's section in writing (brief 10.9); ask for the quote before. |
| How these words were confirmed | PCBWay's page words (Aluminum 6061-T6 / 6061-T651, Stainless steel 304, POM-C, Anodized Type II, Black / Clear) read in search results, pages not opened; the order form not seen: UNCONFIRMED (proto/research/R14_pcbway.md). PCBWay: the form's choices win over the drawing, so choose the finish and the threads on the form itself. |

## Remarks to paste (into PCBWay's notes field; addressed to PCBWay)

> Finish: Anodized, Type II, NO bead blasting (not 'bead blast anodized'). Please do not blast: thin walls and small threads. Colour: black. Coating: 8 to 12 um wanted; your standard film for this colour is accepted: please state its thickness in the quote. Untoleranced sizes ISO 2768-m; every thread is stated on the 2D drawing (tapped holes are modelled at tap-drill size in the STEP). The attached drawing PDF states every thread, tight tolerance and masking: please read it with the STEP. Custom thread M87.6 x 1.5 internal 6H plus 0.10 (see drawing). The three L-slots are modelled as the cutters leave them: entry legs with an R1.1 end mill from below, horizontal legs and the dip with a dia 6 x 1.6 keyseat cutter through the entry legs (cutter axis on r 33.60; the passes are in the drawing's table; slot ends are the cutter's own R3): please confirm, and do not square the ends. 3 x M3-6H in the lumps from below, to the depth drawn (drawing issue B, 29 Nov 2026).

## On arrival (by eye and ruler only; trying parts together by hand is allowed)

- Look: three L-slots open and deburred; six posts straight; three sight notches on the lip.
- Try: runs onto the hub by hand; the M3 x 6 set screw runs into each lump by hand.

Source: drawing (machined and sheet parts) and STEP above; `proto/cad/p1/PART_LIST.md`; brief 10.12 (simplified design), 10.14 (appearance) and 10.15 to 10.45 (round r4); `proto/docs/r4/RELEASE_r4.md`. Sheet written by `proto/cad/p1/order.py` (release r4, 1 Dec 2026; supplier PCBWay on the founder's instruction of 1 Dec 2026, brief 10.50: the supplier changed, the design did not; `proto/research/R14_pcbway.md`).
