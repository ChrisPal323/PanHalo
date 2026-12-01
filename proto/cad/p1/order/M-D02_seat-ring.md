# M-D02 seat-ring: order sheet

Seat ring: web 1.2, gland wall and outer wall (one closed band dia 304), 12 pockets, 12 bays with pads and stop webs between them, 12 holes dia 3.4 countersunk from below (no thread).

| | |
|---|---|
| Revision | **r4** (release of 1 Dec 2026, changed: no threads; 12 holes dia 3.4 on dia 296.30 countersunk dia 6.8 from below; 12 pads 1.25, 12 bays (top edges 0.5 x 45), 12 stop webs 2.5; pocket ends moved) |
| Service | PCBWay CNC machining |
| Process | CNC milling, two set-ups |
| Material | Aluminum 6061-T651 (stock: plate 340 x 340 x 12) |
| Colour | Clear |
| Finish | Anodized, Type II, NO bead blasting (not 'bead blast anodized') |
| Quantity | 2 (1 used, 1 spare) |
| Files to upload | `proto/cad/p1/out/step/P1_M-D02_seat-ring_r4.step`, `proto/cad/p1/drawings/P1_M-D02_seat-ring_r4.pdf` |
| Gate | Order only after a pan-lid factory has confirmed the dome's section in writing (brief 10.9); ask for the quote before. |
| How these words were confirmed | PCBWay's page words (Aluminum 6061-T6 / 6061-T651, Stainless steel 304, POM-C, Anodized Type II, Black / Clear) read in search results, pages not opened; the order form not seen: UNCONFIRMED (proto/research/R14_pcbway.md). PCBWay: the form's choices win over the drawing, so choose the finish and the threads on the form itself. |

## Remarks to paste (into PCBWay's notes field; addressed to PCBWay)

> Finish: Anodized, Type II, NO bead blasting (not 'bead blast anodized'). Please do not blast: thin walls and small threads. Colour: clear. Coating: 8 to 12 um wanted; your standard film for this colour is accepted: please state its thickness in the quote. Untoleranced sizes ISO 2768-m; every thread is stated on the 2D drawing (tapped holes are modelled at tap-drill size in the STEP). The attached drawing PDF states every thread, tight tolerance and masking: please read it with the STEP. NO THREADS in this part (drawing issue C, R4_rim rev B). 12 x dia 3.4 +0.1/0 THRU on dia 296.30 +-0.05 at 15 deg + 12 x 30 deg, each within dia 0.05 of its true position, same set-up as the channel and the 12 bays; 12 x countersink 90 +-1 deg to dia 6.8 +0.1/0 from the underside, each concentric with its hole within 0.05 (pick the part up on the holes after turning it over). Channel faces dia 291.00 and dia 301.60, each +-0.05, concentric with the outside dia 304.00 within 0.05. 12 bays: floor (pad) 1.25 0/-0.10 above the web top, round end R2.65 centred 1.10 before each hole, TOP EDGES OF EACH BAY 0.5 x 45 +0.1/0; 12 stop webs 2.5 +-0.2, the bay face's top edge 0.7 x 45 +0.1/0 at its middle, running out to the bay's 0.5 at 80 deg either side. Deburr: break the pad steps and the hole mouths on the pads 0.1 to 0.2. This part and M-D05 are a PAIR: both screw circles dia 296.30 +-0.05, not negotiable (if you cannot hold it, measure both circles and send the values with the parts); before shipping, M-D05 must drop into the channel with its 12 bosses and turn to the stop. Please add one anodised offcut about 40 x 40 from the same batch. Web 1.2 over dia 329: please confirm before machining. Underside flat within 0.3 when pressed down (ISO 10579-NR). Two walls 1.2 thick x 8.48 high with 12 pockets 5.3 wide between them (ends R2.65, cutter dia 5 or less): please confirm. The tops of both walls and of the 12 stop webs are ONE plane, 8.48 +-0.05 above the web. Band outside dia 304.00 +-0.05: it must be flush with the top ring M-D05. The 12 breather slots 3.0 x 0.3 across the outer wall's top are intended: please keep them (drawing issue C, round r4, 30 Nov 2026).

## On arrival (by eye and ruler only; trying parts together by hand is allowed)

- Look: bright satin anodise, not grey-blasted; web not bent or dished. The band is closed all round on the outside: no posts, no openings, only 12 small breather slots (3 mm wide) at its top edge. Root to the brim rounded, brim edge rounded.
- Ruler: outside about 329 across; the band about 304 across and 8.5 high above the brim.
- Try (dry fit, R4_rim 6.1 checks 4 to 8): top ring M-D05 face down on a towel, lower this ring onto it walls down, turn it clockwise until it stops; fit the twelve flat-head screws 92125A128 by hand: each runs in freely and ends in the middle of its countersink; a strip of printer paper does not enter the joint line; the long edge of a bank card laid over each head does not rock and shows no light.

Source: drawing (machined and sheet parts) and STEP above; `proto/cad/p1/PART_LIST.md`; brief 10.12 (simplified design), 10.14 (appearance) and 10.15 to 10.45 (round r4); `proto/docs/r4/RELEASE_r4.md`. Sheet written by `proto/cad/p1/order.py` (release r4, 1 Dec 2026; supplier PCBWay on the founder's instruction of 1 Dec 2026, brief 10.50: the supplier changed, the design did not; `proto/research/R14_pcbway.md`).
