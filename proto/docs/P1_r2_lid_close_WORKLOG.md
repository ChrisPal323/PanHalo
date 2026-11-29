# Work log: closing the lower lid (revision 3 -> released), kept current; the machine can restart

Job: (1) glass papers -> proto/order/glass_dome/; (2) revision record vs findings, checks script; (3) nozzle ring material
decision; (4) section 10 = brief 10.8 item 2; (5) step 4 figures; (6) section 2 JLC rows, section 11 tools.
Resume: read this log, continue from the last line. Do NOT rename keys in P1_r2_lid_numbers.json (the architecture close job reads them).

## Progress
- 07:05 read brief 10.8/10.9, lid doc r3 (all), check A findings + Part 3, RFQ, drawing script. Rendered PDF/SVG/DXF.
  Drawing values = numbers file (C 68.02, h100 42.46, hole 92.0 inner / 93.63 outer, OD 281.0, t 3.0). No overlaps seen at 200 dpi.
  To fix on the drawing: note 10 (no engraving on tempered glass: sticker or fired mark), note 13 wording (confirm in writing
  before samples + 1.5 mm / 0.5 deg rule), "arrised" explained, "Not to scale" line, "100" text close to the plate line.
  To fix in the RFQ: greeting/sign-off, placeholders, flatness 0.5 in writing, option-B criterion in the text, diameter row
  (279-283 not backed by the r3 gland), M-C02p in the gate, "five parts" -> the list.
- 07:20 STEP 1 DONE: drawing r4 (notes 4,7,8,10,13, last lines, '100' dim moved), PDF+SVG+DXF rendered and looked at; RFQ r4 written; copies in proto/order/glass_dome/ (pdf, dxf, RFQ.md, request.txt). docs/P1_glass_dome_request.txt = same txt.
- 07:35 STEP 3 computed in script (ring 55/64/73 C est.; acetal bore 137.68 sized for 15 C: bypass 6.7-7.9 / 8.8-10.0 / 11.2-12.4 %; PEEK 2.1-3.7 %, gas 9.2 %) -> PEEK baseline. Gland: low/tall mould cases added (F25), min ring gap 0.61. numbers.json rewritten (keys only added). NEXT: doc edits (sec 2 top, 2.1, 4.6, 8, 12, 14), sec 10 chimney row, figs.
- 07:45 backups of r3 doc/script/RFQ/drawing in scratchpad. Web: BP-50 Accu SSD-M3-6-A2 (dog 1.5-1.75), BP-42 sponge 1/8 in (Zoro ZUSASSR 12x12/12x24, McMaster silicone foam), BP-28 McMaster 304 40x40 0.010 wire 12x12. Starting doc edits.
- 08:00 doc edits done (sec 1,2,2.1,2.3,4.1,4.6,6,8,10,11,12,14.1-14.4). Script 53 checks pass. NEXT: figs (step 4), final consistency, copy order files again.
- 08:15 figs regenerated and looked at (labels off the glass, M-C02p labels, seat-plane text moved, rim glass label merged). Script 53 checks pass, numbers.json rewritten (173 -> more keys, none renamed). NEXT: final re-read of sec 2/10/11/14, copy order files, report.
- 08:20 JOB DONE. Order folder verified identical to docs copies. Final: 53 checks pass. Open: A-04 gland not FE-checked; ring temperature/bypass to measure; PEEK shop quote; M-C02b material (lead); Hall element z on upper lid (11.7 in r2 arch text).
