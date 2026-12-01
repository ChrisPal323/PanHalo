# M-C01 cap: order sheet

Cartridge cap with chimney (1.0 x 30 deg lead-in on its top outer edge), 3 ears, 3 plug stops, cord groove, 3 keys, engraved marks and LOCK.

| | |
|---|---|
| Revision | **r4** (release of 1 Dec 2026, changed: chimney top outer edge lead-in 1.0 x 30 deg (brief 10.32 item 7); neck and roof 0.8 from the outside (CG-1)) |
| Service | PCBWay CNC machining |
| Process | CNC turning and milling, four set-ups |
| Material | Aluminum 6061-T6 (stock: bar dia 155 x 40, or plate) |
| Colour | Black |
| Finish | Anodized, Type II, NO bead blasting (not 'bead blast anodized') |
| Quantity | 2 (1 used, 1 spare) |
| Files to upload | `proto/cad/p1/out/step/P1_M-C01_cap_r4.step`, `proto/cad/p1/drawings/P1_M-C01_cap_r4.pdf` |
| Gate | Order only after a pan-lid factory has confirmed the dome's section in writing (brief 10.9); ask for the quote before. |
| How these words were confirmed | PCBWay's page words (Aluminum 6061-T6 / 6061-T651, Stainless steel 304, POM-C, Anodized Type II, Black / Clear) read in search results, pages not opened; the order form not seen: UNCONFIRMED (proto/research/R14_pcbway.md). PCBWay: the form's choices win over the drawing, so choose the finish and the threads on the form itself. |

## Remarks to paste (into PCBWay's notes field; addressed to PCBWay)

> Finish: Anodized, Type II, NO bead blasting (not 'bead blast anodized'). Please do not blast: thin walls and small threads. Colour: black. Coating: 8 to 12 um wanted; your standard film for this colour is accepted: please state its thickness in the quote. Untoleranced sizes ISO 2768-m; every thread is stated on the 2D drawing (tapped holes are modelled at tap-drill size in the STEP). The attached drawing PDF states every thread, tight tolerance and masking: please read it with the STEP. Engraving (3 lines, LOCK, arrow): single passes of a dia 0.5 cutter, 0.3 deep, before anodising; the cutter paths are in the STEP. Round r4 (drawing issue C, 30 Nov 2026): chimney top outer edge chamfer 1.0 along the axis x 30 deg to the axis; chimney bore dia 67.50 +0.10/0, turned in the same set-up as the chimney's outside dia 70.50 0/-0.05; body outer face under the flat dia 143.0 +-0.05 (R0.5 to the pad ledge). Thin ring, intended: the roof over the cartridge is 0.60 thick (between the flat z -20.4 and the roof z -21.0, r 68.55 to 69.2): please confirm you can turn it.

## On arrival (by eye and ruler only; trying parts together by hand is allowed)

- Look: three ears and three keys present; three engraved lines, and beside the line at 180 deg the word LOCK with an arrow, on the flat ring outside where the nut's lip will be. Fill the lines, the word and the arrow with a white paint marker or nail varnish and wipe the face: black on black they hardly show through the glass.
- Ruler: skirt about 146 across.
- Look (r4): a narrow bright-edged bevel all round the chimney's top outer edge (the drum's pilot sleeve finds it).
- Try: the chimney slides into the hub's well; in the bare nut the ears drop into the detent and the three lines meet the nut's three notches.

Source: drawing (machined and sheet parts) and STEP above; `proto/cad/p1/PART_LIST.md`; brief 10.12 (simplified design), 10.14 (appearance) and 10.15 to 10.45 (round r4); `proto/docs/r4/RELEASE_r4.md`. Sheet written by `proto/cad/p1/order.py` (release r4, 1 Dec 2026; supplier PCBWay on the founder's instruction of 1 Dec 2026, brief 10.50: the supplier changed, the design did not; `proto/research/R14_pcbway.md`).
