# M-D05 top-ring: order sheet

Rim top ring: bore dia 278.0, outside dia 304.00 flush with the seat ring's band, unbroken top face, 12 stadium bosses with blind M3-6H underneath.

| | |
|---|---|
| Revision | **r4** (release of 1 Dec 2026, changed: top face unbroken; 12 stadium bosses 4.8 x 7.0 x 7.0 (root R0.5) with blind M3-6H; no countersinks) |
| Service | PCBWay CNC machining |
| Process | CNC milling |
| Material | Aluminum 6061-T651 (stock: plate 320 x 320 x 10) |
| Colour | Clear |
| Finish | Anodized, Type II, NO bead blasting (not 'bead blast anodized') |
| Quantity | 2 (1 used, 1 spare) |
| Files to upload | `proto/cad/p1/out/step/P1_M-D05_top-ring_r4.step`, `proto/cad/p1/drawings/P1_M-D05_top-ring_r4.pdf` |
| Gate | Order only after a pan-lid factory has confirmed the dome's section in writing (brief 10.9); ask for the quote before. |
| How these words were confirmed | PCBWay's page words (Aluminum 6061-T6 / 6061-T651, Stainless steel 304, POM-C, Anodized Type II, Black / Clear) read in search results, pages not opened; the order form not seen: UNCONFIRMED (proto/research/R14_pcbway.md). PCBWay: the form's choices win over the drawing, so choose the finish and the threads on the form itself. |

## Remarks to paste (into PCBWay's notes field; addressed to PCBWay)

> Finish: Anodized, Type II, NO bead blasting (not 'bead blast anodized'). Please do not blast: thin walls and small threads. Colour: clear. Coating: 8 to 12 um wanted; your standard film for this colour is accepted: please state its thickness in the quote. Untoleranced sizes ISO 2768-m; every thread is stated on the 2D drawing (tapped holes are modelled at tap-drill size in the STEP). The attached drawing PDF states every thread, tight tolerance and masking: please read it with the STEP. TOP FACE IS THE SEEN FACE: no holes, no marks, no witness of the blind holes below; even finish Ra 1.6 (drawing issue C, R4_rim rev B). 12 bosses underneath, slot shape 4.80 0/-0.05 x 7.00 +-0.10, round ends R2.40, 7.00 0/-0.10 high, on dia 296.30 +-0.05 at 15 deg + 12 x 30 deg, each within dia 0.05, ROOT RADIUS R0.5 +0.1/0 ALL ROUND, end chamfer 0.3 x 45. 12 x M3-6H blind at the centre of each boss: FULL THREAD 6.5 MIN; tap drill dia 2.5 118 deg, its full diameter 0.30 MAX past the plate's underside, or flat-bottomed dia 2.5 0.90 MAX; 0.85 MIN of solid metal under the top face; thread mill or bottoming tap, TAPER AND PLUG TAPS NOT ACCEPTABLE; lead-in 0.4 x 45; please confirm the method in the quote, and that the least wall of 0.80 round the thread (boss 4.75, thread major dia 3.10) is fine. This part and M-D02 are a PAIR: both screw circles dia 296.30 +-0.05, not negotiable (if you cannot hold it, measure both circles and send the values). Rinse the blind holes after anodising; gauge the threads after anodising: an M3 x 8 flat-head screw runs in by hand until its head touches the boss end, at every boss. Outside dia 304.00 +-0.05: flush with the band of the seat ring M-D02; lower outer edge 0.3 x 45. Rough both faces before finishing either.

## On arrival (by eye and ruler only; trying parts together by hand is allowed)

- Look: flat, no blasting; the top face has no hole, no mark, no dimple over the twelve bosses; a small even chamfer on the lower outer edge.
- Ruler: bore about 278, outside about 304; bosses about 7 high.
- Try: one rim screw 92125A128 (only this flat-head screw) runs by hand into each of the twelve bosses until its head touches the boss end; a gap under the head means a short thread: the part goes back. A stiff screw: run it in and out twice with a trace of grease BP-51; never force it. On the seat ring M-D02 its outside is level with the band's all round (fingernail across the joint).

Source: drawing (machined and sheet parts) and STEP above; `proto/cad/p1/PART_LIST.md`; brief 10.12 (simplified design), 10.14 (appearance) and 10.15 to 10.45 (round r4); `proto/docs/r4/RELEASE_r4.md`. Sheet written by `proto/cad/p1/order.py` (release r4, 1 Dec 2026; supplier PCBWay on the founder's instruction of 1 Dec 2026, brief 10.50: the supplier changed, the design did not; `proto/research/R14_pcbway.md`).
