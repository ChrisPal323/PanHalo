# M-H01 hub: order sheet

Hub (r4): flange with 3 solid twist-lock blocks (lugs 3.0 thick, ball ramps, detent flanks), sleeve with the M87.6 x 1.5 thread, 12 lock notches, well rim turned to dia 72.50 (pilot register).

| | |
|---|---|
| Revision | **r4** (release of 1 Dec 2026, changed: three solid lock blocks with 3.0 lugs, stop faces, bevelled base ring, detent flanks for the plungers; relieved flange; no flakes or slits) |
| Service | PCBWay CNC machining |
| Process | CNC turning and 3-axis milling (thread milled; dia 6 ball-nose for the R3.0 rounds) |
| Material | Aluminum 6061-T6 (stock: bar dia 120 x 17) |
| Colour | Black |
| Finish | Anodized, Type II, NO bead blasting (not 'bead blast anodized') |
| Quantity | 2 (1 used, 1 spare) |
| Files to upload | `proto/cad/p1/out/step/P1_M-H01_hub_r4.step`, `proto/cad/p1/drawings/P1_M-H01_hub_r4.pdf` |
| Gate | Order only after a pan-lid factory has confirmed the dome's section in writing (brief 10.9); ask for the quote before. |
| How these words were confirmed | PCBWay's page words (Aluminum 6061-T6 / 6061-T651, Stainless steel 304, POM-C, Anodized Type II, Black / Clear) read in search results, pages not opened; the order form not seen: UNCONFIRMED (proto/research/R14_pcbway.md). PCBWay: the form's choices win over the drawing, so choose the finish and the threads on the form itself. |

## Remarks to paste (into PCBWay's notes field; addressed to PCBWay)

> Finish: Anodized, Type II, NO bead blasting (not 'bead blast anodized'). Please do not blast: thin walls and small threads. Colour: black. Coating: 8 to 12 um wanted; your standard film for this colour is accepted: please state its thickness in the quote. Untoleranced sizes ISO 2768-m; every thread is stated on the 2D drawing (tapped holes are modelled at tap-drill size in the STEP). The attached drawing PDF states every thread, tight tolerance and masking: please read it with the STEP. THE STEP FILE IS THE ORDER FILE (r4): every edge and round as modelled. Custom thread M87.6 x 1.5 external 6g, pitch diameter reduced by 0.10 before anodising (see drawing); please confirm you can thread-mill it. Fitted pair with M-H02: the nut must run on by hand over the full thread after anodising. Critical: three lugs 3.00 +-0.05 thick, their undersides 1.60 +-0.05 above the hub top (z 3.70); register dia 72.50 0/-0.05 concentric with the thread within 0.05; ball track r 46.3-48.9 Ra 0.8; detent flank 15 +-1 deg. The R3.0 rounds at the blocks' feet are what a dia 6 ball-nose leaves; all other inside corners R0.5 or more; lug flank edges R0.3. The six windows between the ribs have corner radius R1.5 (cutter dia 3 or less, 10.7 deep). The spring groove under the flange is turned from below with a face-grooving tool. Please confirm in the quote that you can hold the lug thickness and the register.

## On arrival (by eye and ruler only; trying parts together by hand is allowed)

- Look: black anodise, thread clean and unbruised, 12 notches deburred; three solid blocks (one wider: the key at 90 deg), each with a lug, a sloping ramp and a small detent flank on its top; rounded feet; no burr on the lugs' edges.
- Ruler: lugs about 3 thick, about 117 across the lug ends.
- Try: the nut M-H02 runs on by hand over the whole thread; the pilot sleeve M-F02 slides over the turned well rim with no shake you can feel.

Source: drawing (machined and sheet parts) and STEP above; `proto/cad/p1/PART_LIST.md`; brief 10.12 (simplified design), 10.14 (appearance) and 10.15 to 10.45 (round r4); `proto/docs/r4/RELEASE_r4.md`. Sheet written by `proto/cad/p1/order.py` (release r4, 1 Dec 2026; supplier PCBWay on the founder's instruction of 1 Dec 2026, brief 10.50: the supplier changed, the design did not; `proto/research/R14_pcbway.md`).
