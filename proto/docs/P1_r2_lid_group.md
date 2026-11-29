# P1, second revision: the lower lid (everything below the fan drum)

Design definition for the CAD engineer. **Revision 3, 28 November 2026**, after two independent checks and the lead's rulings, **closed the same day by a closing check** (what it changed: section 14.4). Nothing here has been built, quoted or measured.

> **What is released at this revision.** Sections **2** (part list), **3** (glass), **4** (dimensions), **10** (interface upward), **11** (arrival checks and assembly) and **12.3** (not confirmed) are corrected to the lead's rulings in `PROTO_BRIEF.md` 10.8 item 2 and 10.9 and to the two checks (`docs/review/P1_r2_lid_check_A.md`, `P1_r2_lid_check_B.md`). Sections **5 to 9** keep their revision-2 text with the misleading numbers corrected. **Where an older sentence in sections 5 to 9 disagrees, the numbers file `P1_r2_lid_numbers.json` (printed by `P1_r2_lid_checks.py`) and section 4 win.** Section 14 is the revision record: every finding of the two checks and what was done about it.
>
> **Gate (ruling 10.9):** no machined part that follows the dome's shape is ordered before a lid factory has confirmed the dome's section in writing. Those parts are M-D02, M-D05, M-H01, M-H02, M-C01, M-C02, M-C02b, M-C02p, M-X03, M-X06 and M-X07.

- Frame: r from the lid's axis, z up, mm. **z = 0 is the dome's outer sphere at r 46.0.** The pans sit on the seat plane, **z -73.0**. Angles are counter-clockwise from +x seen from above. **Every height of the cartridge is given for the locked state** (ears in the detent).
- Every number can be recomputed: `python3 proto/docs/P1_r2_lid_checks.py` (it asserts the ones that must hold; all pass). Sketches: `python3 proto/docs/P1_r2_lid_figs.py` into `proto/docs/fig/`. The dome drawing: `python3 proto/docs/P1_glass_dome_drawing.py`.
- Tags: **(est.)** an estimate; **UNCONFIRMED** a fact nobody has checked (section 12.3); [V4] CAD V4; [R1] to [R9] the research reports; [DN] `proto/cad/p1/DESIGN_NOTES.md`; [A], [B] the two checks, whose computed values are used where they were accepted.
- Rubber forces are check A's computed sections (finite-element curves), at 60 Shore A unless stated; 70 Shore A gives 1.5 times as much.

Sketches: `fig/P1_r2_lid_section.svg`, `fig/P1_r2_rim_detail.svg`, `fig/P1_r2_hub_nozzle_detail.svg`. The dome drawing for the lid factory: `fig/P1_M-D01_glass_dome.pdf`, `.svg`, `.dxf`; the papers to send are in `proto/order/glass_dome/`.

---

## In plain words

**What this is.** The lower half of prototype P1: the glass dome, the rim that sits on the pan, the hub in the dome's hole, the filter cartridge and the grease basket, built round a tempered-glass dome from a pan-lid factory.

**What you need to know.**

1. **The glass.** A factory lid, 281 mm across, outer sphere of radius 172 mm, one hole. The hole is cut before the glass is bent, so it is wider on the outside than on the inside; the drawing gives the **smallest** diameter, 92.0 mm on the inside face, and "a 92.0 mm plug must pass". Glass of 2.8 to 4.2 mm fits.
2. **The rim.** One machined aluminium seat ring and a slim top ring with twelve flush screws that always close metal on metal. The glass edge stands on a flat silicone gasket. A soft silicone tube lies on that gasket in the groove between the glass edge and the ring's wall, wholly under the top ring: it centres the glass, holds it down and cannot move anywhere else. The top ring's opening is smaller than the smallest glass even on a gas flame, so the dome is always held by metal.
3. **The hub and its nut.** The nut's collar reaches up into the hole and gives the thread (M87.6 × 1.5) 3.4 to 4.4 turns. You tighten it by feel to about 4 N m with the hub spanner above the glass and a small key under it. Then one small lock screw in the nut is run into a notch of the hub, so that no twist of the drum or of the cartridge can loosen it. A ring of soft silicone tube under the hub's flange keeps the joint loaded when the flat gaskets settle.
4. **The cartridge** hangs on the nut by three ears machined on its chimney (no pins, no glue). The 2.0 mm air-wash nozzle is a separate plastic ring with twelve ribs that rest on the glass, pressed up by six short pieces of silicone tube.
5. **Nozzle ring material: PEEK, from an outside machining shop, for every test (decision of the closing check, section 2).** JLCCNC has no PEEK. A plastic ring grows off the aluminium land as it warms, and fresh air then escapes under it instead of through the nozzle. On induction the ring runs at about 64 C (55 to 73 C, est.). An acetal ring, even with its bore sized for it, then lets 7 to 12 % of the fresh air bypass the nozzle: over the 10 % limit at the upper estimate. PEEK lets 2 to 4 % bypass (9 % on a medium gas flame). So the PEEK ring M-C02p (Xometry or another shop that lists natural PEEK) is the baseline, and JLCCNC makes one acetal ring for cold fit checks only. The full ring of tube that would have sealed the gap needs 53 to 79 N just to stay locked (limit 40 N), so six pads are the spring (push 10 N, 28 N at the worst).
6. **What the cook may take apart: the basket only.** Everything else in the cartridge is the founder's.
7. **Mass.** The lower lid weighs about **1,200 g with 3.0 mm glass, 1,240 g with 3.2 mm, 1,370 g with 4.0 mm** (est.).

**What the glass tolerances cost.** With the head top at z 54.6 the lid stands 127.6 mm above the pan rim. The tallest dome the drawing allows (4.2 mm thick, 2 mm tall, 1 mm wide) brings that to 131.0 mm, 131.8 mm with our own sheet tolerances: inside 133.0. A low dome takes food room away: 26.8 mm at the worst (low and thick). Shims give back 1.0 to 1.8 mm: 3.0 mm pan silicone under the seat ring, and a 2.4 mm seat gasket under thin, narrow glass only.

---

## 1. What changed at revision 3 (the full record is section 14)

| Item | Revision 2 | Revision 3 | Why |
|---|---|---|---|
| Hole in the glass | Ø92.0 at an unstated face, wall drawn vertical | **Smallest diameter 92.0 +0.5 / 0 at the inner face**, wall square to the glass (Ø93.6 at the outer face) | [A-01]: the collar would not have passed a 4 mm lid |
| Edge tube | In a triangle of wall, top ring and glass that was open at two places | **Wall moved out to r 144.3; seat gasket widened to the wall; the tube lies on the gasket beside the glass edge, under the top ring** | [A-04]: one place for the tube |
| Top ring bore | Ø279.2 | **Ø278.0** | [A-11]: held by metal on gas |
| Seat ring web | 1.0 with a 1.2 land | **1.2 everywhere, one plane**; M3 tapped through | [A-05, A-19] |
| Nut on the hub | Quarter turn on flat gaskets, no lock | **Lock screw in a notch; tube spring under the flange; about 4 N m by feel** | [A-09, F8] |
| Nut spanner | Flat plate with a handle | **Disc Ø128 with a bent tongue; the handle is on the hub's spanner** | [A-10, F2] |
| Bayonet ears | 3 pressed pins Ø2 | **3 ears machined on the chimney**, slot set of [A-02] | [A-02, A-15, F1, F9] |
| Magnets | Open pockets at r 32.75 | **Pockets from below, closed roof, r 32.1, face z 7.45** | [A-14, F3, F20] |
| Nozzle ring | PEEK first; six pads in pockets; heights unlocked | **PEEK from an outside shop for every test (acetal: 11 to 12 % bypass at the upper estimate on induction, est.); one acetal ring from JLCCNC for cold fit checks; six pads bonded on an open ledge; heights for the locked state; 1.2 mm of travel up** | [A-03, A-13], R9, closing check |
| Basket | Bead all round | **Bead on three 10 mm arcs; skirt Ø146.0; keys through the wall; mesh bonded** | [A-08, F7, F19] |
| Head top | z 55.0 (128.0 mm) | **z 54.6 (127.6 mm)** | Ruling 10.9 (2) |

---

## 2. The part list of the lower lid

> **Decision on the nozzle ring's material (closing check, 28 November; script section 5, `ring.material_decision_numbers`).** **The baseline ring is PEEK, M-C02p, made by an outside machining shop (not JLC): Xometry first; Protolabs, Hubs, Fictiv or RapidDirect also list natural PEEK [R9]. It is used for every test, on induction and on gas. JLCCNC makes one acetal ring, M-C02, for cold fit checks only.** Why, in numbers (all est.): from the definition's own temperatures on induction (fresh air 37 to 41 C, cap 72 to 102 C, dome air 87 to 104 C; section 8) the ring runs at **55 to 73 C, about 64 C**. An acetal ring whose bore is sized to slide freely at 15 C (Ø137.68 +0.05 / 0, 0.010 mm per side left at 15 C with the tightest pair) lets **6.7 to 7.9 % / 8.8 to 10.0 % / 11.2 to 12.4 %** of the fresh air bypass the nozzle at 55 / 64 / 73 C (nominal to loosest pair). That is over the 10 % limit at the upper estimate, so acetal is not the baseline. PEEK with its bore Ø137.80 +0.05 / 0: **2.1 to 3.7 %** on induction, 9.2 % on a medium gas flame, free on the land down to -20 C. The 1.5 mm ring M-C02b stays acetal as ruled (brief 10.9); its warm air-wash readings are low by about the same bypass (lead to decide whether it is made in PEEK too).

Numbers keep the scheme of the first architecture (M-xx made, BP-xx bought, S and G for cut silicone). Masses from the check script (est.). Prices are estimates for **2 pieces** (one each of M-C02 and M-C02b) and are replaced by the quotes.

**For every JLCCNC drawing** [R9, brief 10.8 item 4]: a 2D drawing goes with the STEP file; it states every thread in full; tapped holes are modelled at tap-drill size; sizes without a tolerance are ISO 2768-m; anodising is **Type II, 8 to 15 µm**; the CNC remark of every anodised part reads **"Anodise only (Type II), NO bead blasting. Please do not blast: thin walls and small threads. Colour: clear (or black). Coating 8 to 15 µm."** JLCCNC blasts by default if this is not written.

### 2.1 Made parts

| No. | Part | Process and material at JLC | Finish and the remarks the drawing must carry | Mass (g) | Price for 2 (est.) |
|---|---|---|---|---|---|
| M-D01 | Glass dome | Pan-lid factory, tempered soda-lime float glass (not JLC). Drawing `fig/P1_M-D01_glass_dome.pdf` | Clear; edge and hole ground. Thickness 3.0 or 3.2 first, 4.0 accepted | 528 / 562 / 699 (3.0 / 3.2 / 4.0 mm) | see the RFQ |
| M-D02 | Seat ring | JLCCNC machining, aluminium **6061-T651 plate** 340 × 340 × 12 | Clear anodise, NO bead blasting. "12 × M3-6H THRU; threads to gauge after coating (chase if needed)". "Underside flat within 0.3 restrained: pressed on a flat plate by 12 loads of 10 N on the bosses (ISO 10579-NR); free state not specified". Wall top to land 8.48 ±0.05. Rack marks in the recess only | 158 | $170 to $380 |
| M-D05 | Top ring | JLCCNC machining, 6061-T651 plate (not laser-cut sheet: countersinks on sheet are not confirmed [R9]) | Clear anodise, NO bead blasting. Bore Ø278.0 +0.2 / 0; lower inner edge R0.5; 12 countersinks 90° to Ø6.5 +0.1 / 0. Flat within 0.5 | 64 | $60 to $130 |
| M-H01 | Hub | JLCCNC machining (turned and milled), 6061-T6 | **Black anodise Type II (not hardcoat), NO bead blasting**, thread included. "Custom thread M87.6 × 1.5 external: major Ø87.57 0 / -0.24, pitch Ø86.49 0 / -0.16 (6g less 0.10 for anodising), root Ø85.76 max; please confirm you can thread-mill it. Fitted pair with M-H02: the nut must run on by hand over the full length after anodising." "The space under the three lugs is a turned groove." | 36 | $80 to $160 |
| M-H02 | Clamp nut with bayonet ring | JLCCNC machining (turned, milled, one keyseat cutter), 6061-T6 | Black anodise Type II, NO bead blasting. "Custom thread M87.6 × 1.5 internal: minor Ø85.98 +0.30 / 0, pitch Ø86.73 +0.21 / 0 (6H plus 0.10). Fitted pair with M-H01." "3 × M3-6H THRU in the lumps, to gauge after coating." "L-slots cut with a Ø6 × 1.6 keyseat cutter through the entry legs: please confirm." Roof Ra 3.2 | 45 | $110 to $220 |
| M-C01 | Cartridge cap with chimney and three ears | JLCCNC machining (turned and milled), 6061-T6, from bar Ø155 × 40 (or plate, if Ø155 is not turned) | Black anodise Type II, NO bead blasting. Chimney outside Ø70.50 0 / -0.05; land Ø137.60 0 / -0.05; skirt outside Ø146.0 0 / -0.1; cord groove bottom Ø143.3 ±0.05; ledge to the ears' underside ±0.05. Three engraved marks on the top face | 81 | $130 to $260 |
| **M-C02p** | **Nozzle ring, 2.0 mm, PEEK: the baseline ring** (order 2) | **Outside machining shop, not JLC** (JLCCNC lists no PEEK): **Xometry** first; Protolabs, Hubs, Fictiv or RapidDirect also list natural PEEK [R9]. CNC turning and milling, **natural (unfilled) PEEK** | As machined, edges broken 0.2. On the drawing: "Material natural unfilled PEEK. Tolerances as drawn, not the shop's default for plastics. Rib height above the lip crest 2.00 ±0.05 on all 12 ribs: please include it in the inspection report." Bore Ø137.80 +0.05 / 0; bead inside Ø137.40; ISO 2768-m elsewhere | 8 | est. $60 to $200 a ring, 1 to 2 weeks [R9], UNCONFIRMED |
| M-C02 | Nozzle ring, 2.0 mm, acetal: **one ring, for cold fit checks only** (order 1) | JLCCNC machining, **POM-C (acetal copolymer)**, black or natural | As machined, edges broken 0.2. "Rib height above the lip crest 2.00 ±0.05: please include it in the inspection report (12 ribs)." Bore Ø137.80 +0.05 / 0 (as the PEEK ring, so that it is a true stand-in for the fit checks); bead inside Ø137.30 | 9 | $25 to $50 for 1 (est.) |
| M-C02b | Nozzle ring, 1.5 mm, acetal (as ruled; warm readings are low by the bypass) | as M-C02 (lip crest 0.5 higher, ribs 0.5 shorter) | as M-C02, "1.50 ±0.05" | 9 | $25 to $50 for 1 (est.) |
| M-C04 | Filter frame (order 4) | JLCCNC machining, 6061-T6 | Clear anodise, NO bead blasting. Flange underside flat within 0.1 | 16 | $100 to $200 for 4 |
| M-K01 | Basket | JLCCNC machining (turned, 116 slots milled), 6061-T6 [DN section 2] | Clear anodise, NO bead blasting. Bore Ø147.3 +0.1 / 0; slots 1.5 ±0.1 wide; 3 key notches 1.3 +0.1 / 0 wide | 67 | $300 to $800 [R1] |
| M-X01 | Filter-disc cutting guide Ø138 | JLCCNC sheet metal, laser cut, 5052, 1.5 mm | Deburred | - | $10 to $25 |
| M-X02 | Pleating press with holding comb | JLC3DP MJF PA12 | - | - | as the architecture |
| M-X03 | Templates, five separate flat parts: A (S1) r 124.5 to 163.0; B (S2) r 133.0 to 144.1; C (G1) r 50.0 to 54.0; D (G2) r 46.3 to 62.0; E the mesh pattern (cone development from the basket's CAD) | JLCCNC sheet metal, laser cut, 5052, 1.5 mm | Deburred; two Ø3.2 pin holes each | - | $30 to $70 |
| M-X04 | Carbon coring jig | JLC3DP MJF PA12 | - | - | as the architecture |
| M-X06a | Hub spanner: flat plate, opening Ø96 with three notches (r 48 to 56.5, 21° wide at 90, 205, 330°) for the hub's lugs, handle 25 wide out to r 150 with a **Ø6 hole at r 130** for the luggage scale (3.1 kg there is 4 N m). Used above the glass | JLCCNC sheet metal, laser cut, 304, 2.0 mm | Deburred | - | $8 to $20 |
| M-X06b | Nut key: **disc Ø128**, centre opening Ø78, six holes Ø3.6 on r 58 at 0, 60, ... degrees, one tongue 20 wide × 60 long **bent 50° downward at r 64** | JLCCNC sheet metal, laser cut and one bend, 304, 2.0 mm (or the founder bends the tongue in a vice) | Deburred | - | $8 to $20 |
| M-X07 | Dome gauge: a foot that stands on the plate with go and no-go steps for the height at the hole (66.0 and 70.0) and at r 100 (40.5 and 44.5); and a plug disc **Ø91.9 ±0.1** (laser cutting holds ±0.1 [R9]: the disc is then never over 92.0 and never rejects a good hole; the collar with its band is 91.6) | JLCCNC sheet metal, laser cut, 5052, 2.0 mm | Deburred. Measure the plug disc on arrival and write its size on it | - | $10 to $25 |

**Deleted at revision 3:** the ear pins BP-47 and the retaining compound BP-49 (ears are machined); the mesh retainer M-K02 (the mesh is bonded); the spacer screws BP-48; the 3.2 mm seat gasket; the 4 mm cord plug of the tube joint.

### 2.2 Silicone parts cut by the founder from bought sheet, tube and cord

| No. | Part | Cut from | Size | Where and how |
|---|---|---|---|---|
| S1 | Pan silicone ring | BP-07, solid sheet **2.0 mm** (3.0 mm for a low dome, section 11.1) | Ø249 / Ø326 (template A) | Bonded under the seat ring with RTV108 in three beads |
| S1x | Alternative pan ring, induction only | BP-42, closed-cell silicone sponge 3.0 mm | template A | Only if the measured rim leak spoils the air-wash (ruling 10.9) |
| S2 | Glass seat gasket | BP-08, 1.6 mm | Ø266 / Ø288.2 (template B) | On the seat ring, under the glass edge **and out to the wall**: it is also the floor under the edge tube. A second ring of 0.8 on top (2.4 in all) only under glass that is 3.4 mm or thinner, 281.5 mm or narrower and low (11.1) |
| G1 | Hub gasket (narrowed) | BP-08, 1.6 mm | Ø100 / Ø108 (template C) | Under the hub flange, outside the spring ring |
| S7 | Hub spring ring | BP-44 tube 2 × 3 mm | 302 mm, ends butted | In the groove under the hub flange at r 48 |
| G2 | Nut gasket | BP-45, 0.8 mm, the tight-tolerance sheet | Ø92.6 / Ø124 (template D) | Between the glass and the nut |
| G6 | Centring band | BP-45, 0.8 mm | 4 × 283 | **Bonded to the nut's collar with a dot of RTV108** |
| G7 | Frame band | BP-45, 0.8 mm | 4.5 × 440, in two pieces butted at the comb bars | In the frame's 0.1 deep groove: a slip fit |
| G8 | Carbon wrap | BP-45, 0.8 mm (1.6 if the cored plug is small) | 19 × 210 | Round the plug: a slip fit; three dabs of DOWSIL 748 hold the plug |
| S3 | Edge tube | BP-43 tube 4 × 6 mm | 890 mm; ends butted with RTV108 over a 10 mm sleeve of the 2 × 3 tube | On S2 in the groove between the glass edge and the wall; the joint under a screw |
| S4 | Nozzle-ring pads | BP-44 tube 2 × 3 mm | 6 pieces of 8 mm | **Bonded with RTV108** on the cap's ledge at 0, 60, ... degrees |
| S5 | Basket cord | BP-46 cord 2.0 mm, the red 232 C grade | 456 mm, joined in the groove | In the cap skirt's groove |

### 2.3 Bought parts (listings from R9 where one was found; open each before buying)

| No. | Part | Listing [R9] | Status |
|---|---|---|---|
| BP-05 | Pleat media: glass-fibre F7 to F8, 46 Pa or less, on both hobs (brief 10.8) | [R5] | as R5 |
| BP-06 | Carbon honeycomb 100 × 100 × 20, cored to Ø66 and **trimmed to 19.5 mm** | [R2] | as R2 |
| BP-07 | Silicone sheet 2 mm, 350 mm square or larger; and 3 mm for low domes | RS PRO 205-543 (2 mm, 1 × 1.2 m) [R9]; RS PRO 205-545 (3 mm) [R2]; 230 C | a 260 C sheet of this size was not found |
| BP-08 | Silicone sheet 1/16 in (1.6 mm), 305 × 305, tolerance ±0.28 | Zoro BULK-RS-S60CLRFDA-9 | measure it |
| BP-11 | Magnets N42SH, 1/8 × 1/16 in | **K&J D21SH** (D41SH in `bought_parts.csv` is the 1/4 in size: wrong) | 10 |
| BP-17 | M3 × 10 countersunk, ISO 10642, A2 | RS PRO 232-8366 | 30 |
| BP-21 | Momentive RTV108 (bonds S1, pads, band, mesh; joins tube and cord) | [R2] | RTV106 is the 260 C grade for S1 on gas |
| BP-20 | DOWSIL 748 (pack potting, plug dabs) | [R5] | as R5 |
| BP-28 | 304 wire cloth, 40 mesh (two layers for the basket's sleeve) | McMaster-Carr 304 wire cloth 40 × 40, wire 0.010 in, opening 0.015 in, 12 × 12 in sheet; or Wovenwire 40X40-0-0095-T-304-PW [web search, 28 Nov 2026, pages not opened] | UNCONFIRMED: price, and that template E fits a 305 mm sheet |
| BP-42 | Closed-cell silicone sponge sheet 1/8 in (3.2 mm), for a ring of Ø326: 350 mm square or larger | McMaster-Carr silicone foam (closed cell, -100 to 500 F); Zoro ZUSASSR red 1/8 × 12 × 12 in (500 F) and Global Industrial 1/8 × 12 × 24 in are too small for one piece [web search, 28 Nov 2026, pages not opened] | UNCONFIRMED: a 350 mm sheet; alternative pan ring only (a 305 mm sheet needs the ring in three butted arcs) |
| BP-43 | Silicone tube 4 mm bore × 6 mm, 70 Shore A, 216 C, FDA | Zoro ZUSA-HT-3667, 10 ft | post-cure 4 h at 200 C if it smells [A] |
| BP-44 | Silicone tube 2 mm bore × 3 mm | a no-name listing only (uxcell), no food statement | UNCONFIRMED; measure it; about 1.5 m needed |
| BP-45 | Silicone sheet 1/32 in (0.8 mm), 305 × 305 | McMaster 86465K21 (±0.18) for G2; Zoro BULK-RS-S60-50 (red, 260 C) for the bands | measure it: G2 must be 0.70 to 0.90 |
| BP-46 | Silicone cord 2 mm, red, 232 C | Zoro ZUSA-RC-330 | the blue grade is rated 177 C only |
| **BP-50** | Set screws **M3 × 6, dog point, ISO 4028 (DIN 915), A2**: dog Ø1.75 to 2.0, 1.5 to 1.75 long, 1.5 mm hex key (the nut's lock) | Accu SSD-M3-6-A2 [web search, 28 Nov 2026: listing states dog Ø1.75 to 2.0 and length 1.5 to 1.75; page not opened] | UNCONFIRMED price; 1 used, buy 10. Measure the dog: it must be longer than 1.2 (the notch depth) |
| **BP-51** | Thread grease: **silicone-free, food-grade PTFE grease** (silicone grease attacks the silicone gaskets) | Super Lube 21030 | - |
| **BP-52** | Tools and checks: polarising film (Edmund XP40HT-40), pin gauges 1.31 to 4.99 mm (Vermont 102400200) or drill shanks 1.4, 1.6, 1.8, 2.0, 2.2 and 2.8, feeler gauges (Draper 51720, with a 0.05 blade), paint pen, luggage scale, 1.5 and 2.0 mm hex keys | [R9] (shanks, scale, pen and keys: any) | - |

**Screws in the lower lid: 12 × M3 × 10 countersunk (rim, 2.0 mm key) and 1 × M3 × 6 dog-point set screw (nut lock, 1.5 mm key). All M3, A2.**

---

## 3. The glass dome M-D01 (drawing `fig/P1_M-D01_glass_dome.pdf` and `.dxf`; request for quotes `P1_glass_dome_RFQ.md`)

| Item | Value | Note |
|---|---|---|
| Shape | Spherical; mould reference the **outer** surface, R 172.0 | Inner surface 172 − t |
| Thickness | 3.0 or 3.2 preferred, 4.0 accepted; ±0.2. **Every interface takes 2.8 to 4.2** | 5 mm cannot be used |
| Hole | **Smallest diameter 92.0 +0.5 / 0, at the inner (concave) face; a Ø92.0 plug must pass.** Wall as cut in the flat blank, square to the glass (15.8° from the axis) | Ø93.6 at the outer face with 3.0 mm glass, Ø94.3 with 4.2 mm |
| Largest diameter | 281.0 ±1.0 over the outer corners of the edge | CAD V4 280.0 |
| Edge | Ground on the flat blank, C-edge preferred, flat edge with arrised corners accepted; no band | Edge points (3.0 mm): outer corner r 140.50, z -66.52; inner corner r 138.05, z -68.25 |
| Height C | **68.0 ±2.0** from a flat plate to the top face at the upper edge of the hole; 42.5 ±2.0 at r 100 | The same dome as before: the plate is 68.25 below the frame's z 0 (the sphere at r 46.0); the hole's real upper edge is at r 46.8, 0.23 lower |
| Flatness of the edge | No gap over 0.5 on a plate | It decides the rim's leak on the pan (section 9) |
| Mass | 528 / 562 / 699 / 733 g at 3.0 / 3.2 / 4.0 / 4.2 mm | |

From the seat plane up: S1 2.0 (z -73.0 to -71.0), seat-ring web 1.2 (to -69.8), S2 1.6 squeezed to 1.55 (to -68.25), glass.

---

## 4. Dimensions, part by part (revision 3)

For 3.0 mm glass at its nominal size, cartridge locked. "Profile" lists the corner points (r, z) of the revolved section in order, joined by straight lines unless a radius is given. General tolerance ISO 2768-m; tighter values are stated. Break every edge 0.2 to 0.3; inside corners R0.5 unless stated. The sphere: centre on the axis at z -165.735; outer surface z = -165.735 + sqrt(172² − r²); inner surface (3.0 mm) z = -165.735 + sqrt(169² − r²). **No wall is under 0.8 mm in metal or 1.5 mm in plastic** (the script lists 29 of them).

### 4.1 Seat ring M-D02 (6061-T651, one part)

| Feature | Dimension | Tolerance, reason |
|---|---|---|
| Web | r 123.0 to 164.5; underside z -71.0; **1.2 thick everywhere, one flat top face at z -69.8** | ±0.1 |
| Gland wall | **r 144.3 to 145.5** (1.2 thick), from the web up to z **-61.32** (8.48 above it); inner face Ø288.6 ±0.1, Ra 1.6 | Height 8.48 ±0.05: the hard stop of the clamp |
| Bosses | 12 × Ø6.5, axis at **r 148.0**, every 30° from 15°, same top as the wall, merged with it; **M3-6H tapped right through boss and web** (9.7 of thread path) | A rim screw reaches 8.4 at most: it cannot bottom. The holes end in the recess, under the bonded S1 |
| Edge lips | Inner: r 123.0 to 124.2, down to z -72.0. Outer: r 163.3 to 164.5, down to z -72.0 (1.2 wide, 1.0 deep) | Outside the pan band r 125 to 162; 1.0 above the seat plane |
| Flatness | Underside flat within 0.3 **restrained** (12 loads of 10 N on the bosses); free state not specified | Clamped to the glass, the ring takes the shape of the glass edge [A] |

- **The gland and the edge tube (the cure for finding A-04).** The glass edge stands on S2. S2 runs on to the wall (r 144.1), so the space beside the glass edge has a floor. The 6 × 4 tube lies on that floor between the glass edge and the wall: its centre at r 141.3, 3.0 above S2; its top at r 141.3, **2.3 mm outboard of the top ring's bore**, so the ring covers it; 0.9 mm of room between the tube and the ring's underside, so the ring closes on metal without rolling the tube. The glass's corner also pushes the tube upward: if friction does not hold it, it rises by that 0.9 mm at most, leans on the ring (0.2 N/mm at most: 0.03 mm of sag between two screws) and still presses 0.3 mm into the loosest glass. **So the tube's place is fixed to within 0.9 mm, in a closed cell of gasket, wall, ring and glass.** The glass's outer corner presses 1.6 mm into the tube's side (27 %); over every glass the arrival check accepts, 0.85 to 2.7 mm (14 to 45 %); 0.4 mm with the loosest glass at the gas upper bound. **The tube cannot drop** (S2 is under it and the glass stands on S2) **and cannot leave past the top ring** (its top is under metal; the slit between the ring and the glass, 0.67 to 2.6 mm, is beside its upper inner quarter, where nothing pushes it). Force on the glass (est., 60 Shore A): 0.17 N/mm, about 155 N all round, which centres the glass; about 85 N of it holds the glass down. The first-choice tube is 70 Shore A: 1.5 times these.
- **Clearances to the glass:** wall to the glass's outer corner 3.8 mm (3.3 with the largest glass); top ring to the glass 1.77 mm square to it (0.67 with the tightest glass, 0.61 with a factory's tall mould at the tightest, 0.97 with the 2.4 mm seat gasket under thin narrow glass). Low and tall moulds (C ∓2 at the same diameter, outer radius 175.0 and 169.3) were added to the gland cases at the closing check (F25): tube squeezed 0.87 to 2.65 mm.
- **Machine access:** set-up 1 from the top (web top, wall, bosses, tapped holes, contours); set-up 2 from below (the 1.0 deep recess between the lips). No undercut. Stock 340 × 340 × 12. **Mass 158 g.**
- **Cheaper alternative considered:** the all-sheet stack of the first architecture (about $60 to $170 against about $230 to $510 with the top ring): 60 more parts, visible nuts, a 30 mm wide double ring, and the glass held by spring force only. Kept as the fall-back if JLCCNC refuses the ring.

### 4.2 Top ring M-D05 (6061-T651)

Flat ring, **bore Ø278.0 +0.2 / 0** (r 139.0), outside Ø304.0 (r 152.0), 2.0 thick; underside at z -61.32 on the wall and bosses. 12 holes Ø3.4 on Ø296.0 at 15 + 30k°, **countersunk 90° to Ø6.5 +0.1 / 0** from the top: a real M3 head then sits between 0.1 proud and 0.5 under flush. Inner edge: **R0.5 below**, 0.6 × 45° above. Mass 64 g. The smallest glass (Ø280.0) stays 0.65 mm larger than the bore at the gas upper bound (ring 245 C, glass 150 C) and 1.8 mm larger cold: the dome is held by metal in every case.

### 4.3 Hub M-H01 (6061-T6)

| Feature | Dimension | Tolerance, reason |
|---|---|---|
| Flange underside | Cone through (r 46.0, z 1.50) and (r 54.0, z -0.93); it bears on G1 from r 50.0 to 54.0 | Form within 0.1 |
| **Spring groove** | In the flange underside, centred on r 48.0: 4.4 wide (r 45.8 to 50.2), 0.2 deep | Holds the ring S7 (2 × 3 tube, squeezed 1.3 mm, about 48 N at 60 Shore A, est. [A]). It keeps the joint loaded when the flat gaskets settle, and holds the hub against turning in the hole with about 3 N m dry, 1 N m greasy |
| Flange | Outer radius 54.0; rim 1.2 thick (top z 0.27 at r 54); top through (r 51.0, z 1.23) to z 3.7 at r 47.0, R3 on the step as V4 | |
| Hub top | z **3.7**, flat, r 35.45 to 47.0 | ±0.1: the drum's seat |
| Sleeve | Inner radius 42.0; the R3 at the annulus mouth starts at z 1.5; end at z -7.0 | |
| Thread | **M87.6 × 1.5** external from z -7.0 up to z 0.5; major Ø87.57 0 / -0.24; pitch Ø86.49 0 / -0.16; root Ø85.76 max. Relief groove **Ø85.8**, z 0.5 to 1.5 | Neck at the groove 0.9; wall under the root 0.88 |
| **Lock notches** | 12 radial notches across the sleeve's end, **2.2 wide × 1.2 deep**, every 30° from 0°; deburred (they cut the thread's first turn) | For the nut's lock screw |
| Well | Bore Ø70.90 +0.07 / 0 (r 35.45); outside r 36.6; from z **-7.0** to 3.7 | Guides the chimney (0.2 per side) |
| Ribs | 6 × 1.0 at 30 + 60k°, r 36.6 to 42.0, z -6.0 to 3.2 | Annulus net 13.01 cm² |
| Drum lugs | 3 at 90, 205, 330°; 20° wide; r 47.5 to 55.5; z 3.0 to 4.2 | As V4. **The space under the lugs is a turned groove**: say so on the drawing |

Machine access: lathe from below (sleeve, thread, groove, cone, spring groove, well bore), lathe from above (flange top, hub top, the groove under the lug ring), mill from above (annulus slots between the ribs, lugs) and from below (the 12 notches). Mass 36 g.

### 4.4 Clamp nut M-H02 (6061-T6)

| Feature | Dimension | Tolerance, reason |
|---|---|---|
| Top face (under G2) | Cone through (r 46.0, z -3.87) and (r 62.0, z -9.27) | Form within 0.1 |
| Underside (slot roof) | Flat at z -7.0 from r 43.95 to 44.75, then the line through (44.75, -7.0) and (56.0, -9.0) out to r 62 [V4] | Ra 3.2 |
| Lip | Ends at r 62.0 with an edge **0.8 thick**; G2 reaches the edge | Step in the slot roof 1.55 (V4 0.7) |
| **Marks** | Three V-notches 1.5 wide × 1.0 deep in the lip's edge at 60, 180, 300° | They line up with the cap's three lines when the cartridge is locked; seen through the glass |
| Collar | r 43.95 to 45.0, top at z -0.6 | Ø90.0 in a hole of Ø92.0 or more: 1.0 per side, with the bonded 0.8 band G6 |
| Thread | M87.6 × 1.5 internal from the collar top to z -7.0; minor Ø85.98 +0.30 / 0; pitch Ø86.73 +0.21 / 0 | Engaged 4.4 / 4.3 / 3.6 / 3.4 turns at 2.8 / 3.0 / 4.0 / 4.2 mm glass |
| Posts | 6 × Ø3.0 0 / -0.1 at r 58, 30 + 60k°, from the roof down to z -14.79 (0.7 above the cap); R0.5 at the root | The key's drive pins |
| Spokes | 3 × **3.0 wide** at **105, 235 and 5°**, r 37.4 to 43.95, z **-10.5 to -8.0** | 1.0 under the hub's sleeve end at 3.0 mm glass; 0.79 at 2.8 mm; 0.2 left with thin sheets and both parts at their limits |
| **Lock lumps** | 3 × Ø6.0, axis vertical at r 42.9 on the three spokes, z **-11.0 to -8.0**, **M3-6H tapped through** | For the M3 × 6 dog-point screw BP-50. The three lumps stand 5, 15 and 25° past a notch pitch: one of them faces a notch every 10° of nut position (0.04 mm of travel). **One screw is fitted, in the lump that faces a notch; the other two lumps stay empty:** a second screw has nowhere to wait (5.6 mm between the cap and the sleeve's end for a 6.0 mm screw). Run in until it touches and backed off a quarter turn, the dog is 1.1 in the notch, 2.7 to 3.0 mm of thread stay in the lump from 2.8 to 4.2 mm glass, and the screw's lower end stays 0.5 mm or more above the cap in every state. A dab of RTV108 on its thread keeps it from turning |
| **Sight notches** (added at this revision) | 3 notches **2.2 wide × 0.5 deep** across the flat of the underside, from the thread out to r 44.75, at **135, 265 and 35°** (30° after each lump) | The dog (Ø2.0) enters a 2.2 notch only within ±0.1 mm (±0.13°), and the lump hides the notch it faces. When a sight notch lines up edge to edge with a notch of the hub, the nearest lump faces a notch. Seen from below with a torch; the sleeve's end is level with this flat at 3.0 mm glass |
| Bayonet ring | r 35.5 to 37.4, z **-12.0 to -8.3**; top outer corner chamfered 1 × 45° | 1.3 under the hub's well at 3.0 mm glass. The chamfer keeps 12.9 cm² between the ring and the sleeve's end |
| L-slots | 3, 1.1 deep (to r 36.6). Entry legs 10° wide centred at 25, 145, 265°, open at the bottom, up to z -9.2. Horizontal legs: **floor z -10.8, roof z -9.2**, from the entry to the locked positions 45, 165, 285°. Over the last 4° the floor dips 0.3 (to z **-11.1**) down a 30° ramp: the detent. End wall 2° beyond the locked position | Floor to the top cone at r 46: ±0.1 (two set-ups) |

- **Machine access:** lathe from above (top cone, collar, thread), mill from below (roof round the posts, spokes, lumps, ring bore, entry legs, tapped holes), a Ø6 × 1.6 keyseat cutter through the entry legs for the horizontal legs and the dip: **the one undercut of the lower lid.** Fall-back if refused: windows 1.6 high through the ring's wall.
- Three lumps on the spokes take 0.3 cm² of the slot inlet (16.84 cm², -1.8 % against V4). Mass 45 g.

### 4.5 Cartridge cap with chimney M-C01 (6061-T6, one part)

Profile of the cap body (r, z): (35.25, -12.7), (40.0, -12.7), (42.0, -13.5), the slot floor as a straight cone to (68.8, -17.19) [the line through (42, -13.5) and (74, -17.9)], down the land to (68.8, -20.4), out along the flat to (71.2, -20.4), down to (71.2, -21.4), out along the ledge to (75.5, -21.4), down to (75.5, -22.2), in to (73.0, -22.2), down the skirt to (73.0, -27.0), in to (70.85, -27.0), up the skirt bore to (70.85, -21.4), in to (69.2, -21.4), up to (69.2, -21.0), in to (67.6, -21.0), up to (67.6, -18.22), then the underside 1.2 below the cone to (42.0, -14.7), the flared mouth through (38.0, -14.5) to (35.25, -13.75).

| Feature | Dimension | Tolerance, reason |
|---|---|---|
| Chimney | r 33.75 to 35.25, z -13.75 to 8.25; outside Ø70.50 0 / -0.05 | In the hub's well |
| **Ears** | 3, machined on the chimney at 45, 165, 285°: **2.0 wide (tangential), 1.3 high (z -11.1 to -9.8), 1.1 proud (to r 36.35)**, lower corners R0.3 | No pins, no adhesive. In the slot: 0.3 of play on the floor while turning, 0.85 engaged, 0.25 off the slot's bottom. Load 2.4 N per ear, anodised on anodised, a trace of grease BP-51 |
| **Magnet bosses and pockets** | 3 at 270, 30, 150°: boss from the bore inward to r 29.6, 5.5 wide, z 5.75 to 8.25. **Pocket Ø3.25 × 1.7 deep cut from below**, centre r **32.1**, closed by a roof of 0.8 | Magnet face at z **7.45**. A dab of RTV108, then the carbon plug (top at z 5.75) traps them. The cutter comes up the Ø67.5 bore (reach 22 mm) |
| Land | Ø137.60 0 / -0.05 (r 68.8) from the slot floor down to z -20.4; relief 0.25 deep from z -20.4 up to z **-17.9**; wall behind it to r 67.6 | The ring's bead runs in the relief: 1.2 mm of travel upward |
| Flat | z -20.4, r 68.8 to 71.2 | The ring's down stop (1.0 below its locked place) |
| **Ledge for the pads** | z **-21.4**, r 71.2 to 75.5, open to the outside; 0.8 of flange under it | Six pads bonded at r 73.3, at 0, 60, ... degrees |
| **Lock marks** | Three engraved lines 0.3 deep × 5 long on the slot floor, r 63 to 68, at 60, 180, 300° | They meet the nut's three notches when locked |
| Skirt | Outside **Ø146.0 0 / -0.1** (r 73.0), bore Ø141.7 +0.1 / 0 (r 70.85), down to z -27.0 | Bead of the basket clears it by 0.25 per side |
| Cord groove | 2.2 wide, bottom **Ø143.3 ±0.05**, centre z **-25.2** | The 2.0 cord stands line to line with the basket's bore |
| Keys | 3 ribs 1.0 wide, **out to r 74.2**, z -24.2 to -22.2, at 30, 150, 270° (milled from below) | 0.55 into the basket's notches |

Machine access: lathe from above and from below; mill from above (ears' flanks, lines); mill from below (keys, magnet pockets through the bore, the three bosses left standing). Four set-ups. Mass 81 g.

### 4.6 Nozzle rings M-C02p (PEEK, 2.0 mm, the baseline), M-C02 (acetal, 2.0 mm, cold fit checks only), M-C02b (acetal, 1.5 mm)

Profile (r, z), locked: bore (68.9, -17.20) on the cone, along the cone to (74.0, -17.9), up to the lip crest (75.5, **-16.54**), lip nose (76.0, -17.14), back to (75.5, -17.74), down to (75.5, **-19.4**), in along the flat bottom to (68.9, -19.4).

| Feature | Dimension | Tolerance, reason |
|---|---|---|
| Ribs | 12 × 1.5 wide at 15 + 30k°, r 72.5 to 75.45; tops on the sphere R 169.0 that passes **2.00 above the lip crest** at r 75.5; top edges R0.5 | **2.00 ±0.05: the nozzle** (1.50 ±0.05 on M-C02b, crest at z -16.04) |
| Bottom | Flat at z -19.4: the ring is 1.5 thick at r 74 | To the rib tips ±0.1 |
| Bore and bead | **Bore Ø137.80 +0.05 / 0 in both materials** (0.10 per side on the land at 20 C). **Bead inside Ø137.40 in PEEK, Ø137.30 in acetal**, 0.3 wide at the bore's lower edge | The bead only keeps the ring on the cap in the hand: it lets go above about 80 C (PEEK) or 45 C (acetal), so a warm cartridge is carried ring-up. The PEEK ring is free on the land down to -20 C. The acetal ring (cold checks only) grips the land below about 3 C: do the pin check of step 17 in a room of 10 C or more |
| Travel when locked | **1.2 up** (bead to the end of the relief), **1.0 down** (to the flat) | Needed: ±0.32 statistically, ±1.10 with ten errors all at their limits (7.2): 3.1 times the statistical need; 0.10 short of the arithmetic worst |

**The spring (ruling 10.9).** First choice by the ruling: one full ring of the 2 × 3 tube in a turned groove, which would also seal the gap under the ring. **It cannot keep the push to lock under 40 N:** 461 mm of tube squeezed 1.0 mm pushes with 53 N (60 Shore A) or 79 N (70) when locked, 76 or 115 N while the ears ride on the slot floor, and about 300 N or more at the worst stack (script section 5; tube sections from [A]). A squeeze small enough for 40 N (0.8 mm at most) cannot span the ±1.10 mm of float. **So the fall-back of the ruling is used: six pads of the 2 × 3 tube, 8 mm long, bonded with RTV108 on the open ledge**, squeezed 1.0 mm when locked.

| Six pads | 60 Shore A | 70 Shore A |
|---|---|---|
| Preload when locked, nominal | 5.2 N | 8.0 N |
| Preload at the low end of the statistical stack | 3.5 N | 5.4 N |
| Push to lock (pads plus 2.5 N of cartridge), nominal | 10 N | 14 N |
| Push to lock with the pads squeezed flat (the worst) | 19 N | **28 N** |

**What the pads do not do: seal the gap under the ring. So the ring's material decides the leak, and the ring is PEEK (decision at the top of section 2).** The plastic ring grows off the aluminium land as it warms. The share of the fresh air that leaves under the lip instead of through the nozzle is check A's estimate (0.7 % at 0.10 mm per side; 6 % at 0.23; 9 % at 0.29; 25 % at 0.58; 16 Pa in the slot), interpolated by the script; **10 % is reached at 0.311 mm per side**.

| Ring (bore +0.05 / 0 on a land Ø137.60 0 / -0.05) | Per side at 15 C, tightest pair | Bypass on induction, ring 55 / 64 / 73 C (cap 72 / 87 / 102 C), nominal to loosest pair (est.) | Gas, medium flame (ring 138 C, cap 166 C), loosest |
|---|---|---|---|
| **PEEK, bore Ø137.80 (the baseline, M-C02p)** | 0.092 | 2.1 to 3.1 % / 2.3 to 3.3 % / **2.5 to 3.7 %** | 9.2 % |
| Acetal, bore sized to slide at 15 C: Ø137.68 | 0.010 | 6.7 to 7.9 % / 8.8 to 10.0 % / **11.2 to 12.4 %** | 37 % (and over its 100 to 110 C limit) |
| Acetal, bore Ø137.80 (M-C02, cold checks only) | 0.070 | 9.7 to 10.9 % / 11.7 to 13.0 % / 14.3 to 15.6 % | - |

The ring's temperature is a four-path heat balance from the definition's own temperatures (section 8, induction): its top face is swept by the fresh air (37 to 41 C, h 35 to 50 W/m² K), its bore sits on the cap's land and its underside faces the cap's ledge (cap 72 to 102 C), its nose faces the dome air (87 to 104 C). Result 55 to 73 C (script `ring.temperature_induction_C`, est.). With the fan off the ring goes to about 100 C in steam, but then no air-wash runs. **The 10 % rule fails for acetal at the upper estimate, so every test uses the PEEK ring.** The acetal ring M-C02 is a cheap stand-in for the trial fits, the rib-height check and the pin check; the smoke test on the glass in the first air run shows the leak.

**Why plastic:** anodised aluminium is as hard as the glass or harder, and a scratch on tempered glass is where it breaks.

### 4.7 Filter frame M-C04 (6061-T6)

Wall r 69.2 to **70.1**, z -31.0 to **-21.4**. Flange r 70.1 to 73.0, z -31.0 to -30.0: its underside is the G10 face on the basket's ledge (flat within 0.1). Band groove on the outside: 4.7 wide × **0.1 deep**, z -26.2 to -21.5: the 0.8 band G7 then slips into the skirt bore with 0.05 per side. **The basket's ledge holds the frame; the band only steadies and closes it.** Two comb bars across the pack at y = ±30: **2.0 wide**, z -32.0 to -30.0, with 46 V-notches 1.0 deep at 3.0 pitch on their top edges. **Use 10 mm packs:** a 12 mm pack stands 2 mm higher and cuts the clean plenum's entry at the carbon from 15.0 to 10.9 cm² (-28 %). Mass 16 g.

### 4.8 Basket M-K01

As [DN] section 2 (bore Ø147.3 +0.1 / 0, wall 1.0, flange top z -35.65 at r 50 falling 1.0 outward, cone 38° with 116 radial slots 1.5 wide, 12.89 cm², dish underside z -43.0, ledge top z -31.05 with inner radius 71.0), with these changes:

| Feature | Revision 3 | Why |
|---|---|---|
| Rim top | z **-22.5** | 0.3 under the cap's flange (z -22.2) |
| Detent bead | **Three arcs of 10 mm only**, at 90, 210, 330°; 0.4 high, 45° flanks, z -24.4 to -23.4 | A bead all round would need 570 to 1,500 N to pass the cord [A]. With three arcs: about 36 to 74 N (script; [A]: 37 to 99 N) |
| Plain bore | Line to line with the cord (cord outside Ø147.3) | 130 N of grip all round is removed |
| Key notches | 3 slots through the wall, 1.3 wide × 2.0 deep from the rim top, at 30, 150, 270° | The cap's keys reach r 74.2 |
| **Mesh sleeve** | Two layers of 40-mesh 304 cut with template E, laid on the cone's inside, **bonded at both edges with a continuous bead of RTV108**; the lower bead covers the mesh up to 1.0 mm above the dish floor | The flame trap must not be removable, and oil must not climb the mesh past the slots' 1.0 mm margin (lead decision 12.4 item 7). No retainer ring |
| Mass | 67 g | |

Carried open point from [DN]: the flange is 0.65 mm thicker on the food side (36.35 / 35.35 mm under the flange).

### 4.9 Tools in the order

Templates M-X03 A to E, hub spanner M-X06a, nut key M-X06b and dome gauge M-X07 as in table 2.1. The nut key lies on the posts 2.5 mm up from their tips: its top face at z -12.3, 3.0 mm under the glass at its edge (r 64) and 2.2 mm under the nut's lip. Its holes are Ø3.6 over the Ø3.0 posts.

---

## 5. What a real factory dome does (numbers corrected at revision 3; script section 9)

"Height" is the seat plane to a head top at z 54.6 (ruling: 127.6). "Food room" is under the basket's dish. The cartridge hangs on the nut, so glass thickness does not enter its fit; the tube takes the diameter and the edge.

| The dome is... | Absorbed by | Edge tube squeezed | Seat plane z | Height | Food room |
|---|---|---|---|---|---|
| **3.0 mm, Ø281.0, C 68.0 (design)** | - | 1.6 mm (27 %) | -73.00 | 127.6 | 30.0 |
| 2.8 mm | Nut 0.21 higher: 0.79 mm left to the hub | 1.55 | -72.88 | 127.5 | 30.1 |
| 3.2 mm | Nut 0.21 lower | 1.7 | -73.11 | 127.7 | 29.9 |
| 4.0 mm | Nut 1.04 lower, 3.6 turns. Slot inlet +15 % | 1.95 | -73.58 | 128.2 | 29.5 |
| 4.2 mm | Nut 1.25 lower, 3.4 turns. Magnets 1.3 further from the Hall element | 2.0 | -73.69 | 128.3 | 29.4 |
| 2 mm too tall | Nothing at the rim or hub; nozzle-ring float 0.17 | 1.6 | -75.00 | 129.6 | 32.0 |
| 2 mm too low | Float 0.17; shims (below) | 1.6 | -71.00 | 125.6 | 28.0 |
| Ø282 / Ø280 | Edge tube | 2.0 / 1.2 | -73.70 / -72.31 | 128.3 / 126.9 | 30.7 / 29.3 |
| Hole 1 mm off centre | Nothing: the hub tilts 0.33° against the rim | - | tilted ±0.4 at r 74 | +0.0 | -0.2 on one side |
| Edge wavy ±0.5 | Edge tube, S2 | 1.3 to 1.9 | locally ±0.5 | - | - |
| **Tallest:** 4.2 mm, +2, Ø282 | Tube at 2.7 mm (45 %), top ring 0.67 from the glass | 2.7 | -76.39 | **131.0** (131.8 with our sheet tolerances) | 32.1 |
| **Lowest:** 2.8 mm, -2, Ø280 | Tube at 0.85 mm | 0.85 | -70.19 | 124.8 | 27.4 (29.2 with both shims) |
| **Low and thick:** 4.2 mm, -2, Ø280 | - | 1.6 | -71.00 | 125.6 | **26.8** (27.8 with S1 3.0) |

**Height:** the glass can use 3.4 mm and our sheets 0.8 mm of the 5.4 mm between 127.6 and the 133.0 limit; 1.2 mm is left. **Food room and shims (ruling 10.9):** the seat gasket S2 stays 1.6 mm; a low dome is made up **under the seat ring with 3.0 mm pan silicone** (+1.0 mm, the gland does not change); S2 becomes 2.4 mm only under glass that is 3.4 mm or thinner **and** 281.5 mm or narrower **and** still low (+0.8 mm; top ring then 0.97 mm from the glass). The 3.2 mm seat gasket is deleted. A dome that is both low and thick ends at 27.8 mm: use it for tests on a deep pan, or keep it as the spare.

---

## 6. Flow areas against CAD V4 (3.0 mm glass, cartridge locked; script section 8)

| Section | CAD V4 (cm²) | P1 r3 (cm²) | Difference | Reason |
|---|---|---|---|---|
| Shadow gap at the drum foot (z 0.30) | 18.93 | 19.51 | **+3.0 %** | No frit on the P1 glass |
| Inlet path under the drum skirt | 17.90 | 18.47 | **+3.2 %** | The same 0.16 mm [A-18] |
| Under-deck channel at r 42 | 17.15 | 17.15 | 0 | |
| Hub annulus net of 6 ribs | 13.17 | 13.01 | -1.2 % | Well r 35.45 to 36.6, ribs 1.0 |
| **Turn under the sleeve's end** (bayonet ring's chamfered corner to the sleeve) | not a section in V4 | 12.92 | new | The nut's bayonet ring stands under the well; its corner is chamfered 1 × 45° for this [A-18] |
| Slot inlet at r 42, net of 3 spokes and lumps | 17.15 | 16.84 | -1.8 % | |
| Slot at the posts, r 58 | 21.98 | 21.98 | 0 | |
| Slot upstream of the lip, r 74 | 19.08 | 19.08 | 0 | |
| **Air-wash nozzle, 2.0 mm** | 9.25 | **9.13** | -1.3 % | Ribs 1.5 wide (plastic) |
| Basket cone, open | 12.67 | 12.89 | +1.7 % | 116 slots [DN] |
| Mesh face | 25.98 | 25.98 | 0 | less the 1.0 mm bonded band at the dish floor (as V4's welded band) |
| Dirty plenum over the dish | 30.01 | 28.34 | **-5.6 %** | 1.0 mm aluminium dish grows inward to keep the food room; still the widest section |
| Dirty plenum over the flange | 14.61 | 14.61 | 0 | |
| Pleat media | 1,082 | about 905 gross [architecture] | ruled | 46 pleats at 3.0 mm |
| Clean plenum entry at the carbon rim | 15.03 | 15.03 (10.9 with a 12 mm pack) | 0 | Use 10 mm packs |
| Clean plenum under the flared mouth | 15.52 | 15.52 | 0 | |
| Carbon face | 34.21 | 33.65 | -1.6 % | Three magnet bosses to r 29.6 |

Outside 3 %: the two rows that feel the missing frit (larger), and the dish plenum (justified). New steps in the air-wash slot: 1.55 mm in the roof at r 62 where the nut ends (V4 0.7), and up to ±1.0 mm (±0.3 typical) where the floating ring meets the cap's cone at r 68.9. **Under the PEEK ring 2 to 4 % of the nozzle's air leaves under the lip on induction, 9 % on a medium gas flame (est., 4.6); an acetal ring would let 11 to 12 % out on induction.** The smoke test on the glass is the check.

---

## 7. Tolerance stack-ups (corrected at revision 3)

**7.1 Nozzle gap.** Set inside one part, the nozzle ring: 2.00 ±0.05 on the drawing; 1.999 to 2.031 on every accepted dome: **2.00 +0.08 / -0.05, provided the ribs reach the glass** (7.2).

**7.2 The nozzle ring's float** (table of [A], accepted, with ±0.10 instead of ±0.05 for the ring's own height, which is cut in two set-ups; ± mm, worst / in the root-sum-square):

| Contribution | Worst | Statistical |
|---|---|---|
| G2 sheet (measured on arrival) and its squeeze | 0.10 | 0.10 |
| G2 uneven round the nut, seen at r 74 | 0.04 | 0.04 |
| Nut: seat to the three slot floors (three-point lever) | 0.12 | 0.09 |
| Three ear heights (lever) | 0.12 | 0.09 |
| Cap ledge; ring bottom to rib tips | 0.05 + 0.10 | 0.05 + 0.10 |
| Dome form (C ±2); glass 4.2 mm; waviness | 0.17 + 0.07 + 0.15 | 0.17 + 0.07 + 0.15 |
| Sideways play of chimney and ring | 0.18 | 0.09 |
| **Total** | **1.10** | **0.32** |

Travel when locked: 1.2 up, 1.0 down. Pads squeezed 1.0 (0.68 to 1.32 statistically): 3.5 to 8.0 N at 60 Shore A.

**7.3 The nut.** Travel 1.25 mm from 3.0 to 4.2 mm glass and 0.21 mm the other way to 2.8 mm; 3.4 to 4.4 turns engaged. Clearance to the hub 1.0 mm (spokes, lumps) and 1.3 mm (bayonet ring) at 3.0 mm glass. One lock position every 10° (0.04 mm).

**7.4 The seat plane.** Glass: ±2.0 (height), ±0.7 (diameter). Ours: S1 ±0.3, web ±0.1, S2 ±0.28 [R9], G1 ±0.16: ±0.84 worst. Measure every sheet before cutting.

**7.5 The basket's hold.** Cord 2.0 ±0.1 in a groove of Ø143.3 ±0.05, line to line with the bore Ø147.3 +0.1 / 0; squeezed 0.40 mm (0.25 to 0.5) on the three 10 mm arcs of the bead only. Pull-off 36 to 74 N (script), 37 to 99 N [A]; the basket with grease weighs 1.1 N.

**7.6 Magnets and Hall switch** (brief 10.8: magnets r 32.1, face z 7.45; element r 32.1, z 11.5 or lower):

| Case | Gap (mm) | Field (mT, est.) | Against the 4.0 mT highest operate point |
|---|---|---|---|
| 3.0 mm glass, cold, nominal | 4.05 | 20.6 | 5.1 × |
| 3.0 mm, worst (0.5 further, 1.0 off axis, 125 C) | 4.55 | 12.8 | 3.2 × |
| 4.2 mm, worst | 5.82 | 7.2 (6.4 by [A]'s model) | **1.8 ×** (1.6 × [A]); required 1.4 × |

---

## 8. Temperatures and materials

Revision-2 table, corrected. The interior gas study and `docs/P1_gas_thermal.md` have since reported and are the basis by brief 10.8 item 3; where they give a part temperature, it replaces the assumption here (R9 quotes 160 to 166 C for the cartridge on a medium flame).

| Part | Induction | Gas, medium flame | Limit | Verdict |
|---|---|---|---|---|
| Glass dome | Inner face to 87 to 104 C | Outer face to 154 C | Lid makers state 180 to 240 C [R9]; shock 180 K | OK. High flame 215 C: over a 180 C lid |
| Seat ring, top ring (6061) | 80 to 115 C (est.) | 160 to 200 C (est.), 245 C upper bound | Loads are small (39 MPa); **clear anodise** (a black dye fades above 200 C) | OK. The rim is bare hot metal: gloves on gas |
| S1 pan silicone and its RTV108 bond | 154 to 182 C at the pan | to 245 C at the outer edge (upper bound) | Sheet 230 C, RTV108 204 C; RTV106 260 C | At or over its rating at the outer edge on gas: replaceable |
| S2, edge tube S3 | about 96 C | 137 C | 216 to 232 C | OK |
| Hub, nut, G1, G2, spring ring | 37 to 41 C; 100 C as steam | 131 to 138 C | Silicone 200 C or more | OK |
| **Nozzle ring** | **55 to 73 C with the fan running** (heat balance of 4.6, est.); about 100 C in steam with the fan off | 131 to 138 C | Acetal about 100 to 110 C. PEEK 250 C | **PEEK on both hobs** (closing check): acetal lets 11 to 12 % of the fresh air bypass the nozzle at 73 C and fails on a medium gas flame [R9, gas study] |
| Pads, cord, bands | as above | 131 to 172 C | 200 C or more | OK |
| Cap with chimney, frame (6061) | 72 to 102 C | to about 166 C | none | OK |
| Magnets N42SH (RTV108, trapped by the carbon) | to 80 C | to about 166 C | 150 C | Over the rating at the worst: they weaken a little for good; the field margin (1.8 to 5 ×) and the firmware's stops cover it |
| Filter media (glass fibre on both hobs), DOWSIL 748, carbon | 63 to 89 C | 85 to 166 C | [R5] | As R5 |
| Basket, mesh, RTV108 beads | Dish 92 to 117 C | assumed 150 to 200 C | RTV108 204 C | OK on induction; on gas at its rating |

High flame (not allowed with P1): as revision 2: the pan silicone and its bond go first; nothing fails suddenly.

---

## 9. The rim: stiffness, clamp and mass (corrected at revision 3; script sections 3, 10, 11)

| Check | Result | Limit |
|---|---|---|
| A. The top ring closes metal on metal; the tube is not squeezed by it | Tube pressed by the glass 1.6 mm (0.85 to 2.7): about 155 N all round at 60 Shore A (est. [A] sections), 85 N of it downward | - |
| B. Top ring between two screws (77 mm) | 0.03 mm if the tube is pushed up under it | 0.15 mm |
| C. Lifted by the brim's edge, straight up (1.45 kg × 2) | Web 1.2: 39 MPa | 184 MPa |
| **C2. Held level by one side of the brim** [A-19] | 92 MPa, 183 MPa with the factor 2 (script: 100 mm of rim carries the 2.2 N m); 74 and 148 MPa by [A] | 184 MPa. **Carry the lid by its head** |
| D. On a pan | The wall makes the section 44 times stiffer than a flat 1.2 ring. **But a hard flat seat cannot follow a pan that is not flat** [A-12]: a mean gap of 0.25 mm leaks about 0.75 L/s of the fan's 4.0 (est.) | **Every air test measures and reports the rim leak** (0.1 mm feeler round the rim, smoke). The sponge ring S1x is the alternative on induction |
| E. Lifted by the head | 3.5 N of rim against 85 N | - |
| F. Heat | The gland opens 0.4 to 0.6 mm on gas: tube still 0.4 mm into the glass at the loosest; the smallest glass stays 0.65 mm larger than the top ring's bore | Held by metal |

| Mass (est.) | g |
|---|---|
| Rim: seat ring 158, top ring 64, S1 84, S2 19, tube 17, screws and RTV 14 | 355 |
| Hub 36, nut 45, gaskets, band, spring ring, lock screw 10 | 91 |
| Cartridge: cap 81, ring 9, frame 16, carbon 25, pack 21, small parts 5 | 156 |
| Basket 67, bonded mesh 6 | 73 |
| **Lower lid with 3.0 / 3.2 / 4.0 / 4.2 mm glass** | **1,202 / 1,237 / 1,374 / 1,407** |

Brief 10.8 takes 1.40 kg with 4.0 mm glass as the load case of the drum's hooks: 1,374 g is inside. Mass is accepted (ruling 10.9); no saving that costs function is taken.

---

## 10. The interface upward (binding: `PROTO_BRIEF.md` 10.8 item 2)

The drum, neck and head are defined in `docs/P1_architecture_r2.md`. These numbers are the joint; they are the brief's, with what the lower lid adds marked "lower lid".

| Item | Value |
|---|---|
| Hub top | z 3.7, flat, r 35.45 to 47.0 |
| Drum lugs on the hub | z 3.0 to 4.2, r 47.5 to 55.5, at 90, 205 and 330°, 20° wide. Hub flange top under them: z 0.27 at r 54 rising to z 1.23 at r 51 (lower lid) |
| Drum hooks | Nylon on anodised aluminium, sized for **45 N**: the lower lid (up to 1.40 kg with 4.0 mm glass; 1,374 g by this document) hanging from the drum, shock factor 3, nylon at 130 C |
| Drum foot | z 0.30 (shadow gap 19.5 cm² on the bare glass: lower lid) |
| Well rim (the drum's fresh-air seal stands on it) | r 35.45 to 36.6 at z 3.7. The sleeve's foot and its sponge ring cover r 35.5 to 37.0; squeeze stated by the upper lid; smoke check for a leak in the first run |
| Annulus the drum feeds | r 36.6 to 42.0, 13.01 cm², ribs at 30 + 60k° with their tops at z 3.2 (lower lid) |
| Chimney top | z 8.25, outer r 35.25 (3.0 mm glass). 1.25 mm under the guard (z 9.5); with 2.8 mm glass and thin gaskets **0.85 mm when locked and 0.55 mm while the cartridge is being turned** (it rides 0.3 higher on the slot floor), which is the brief's "within 0.6 mm"; 2.5 mm with 4.2 mm glass. The guard does not come lower than z 9.5 |
| Inlet guard | z 9.5 to 10.0, never lower; holes over r 29 to 35 are 2.5 mm or smaller |
| Magnets | 3 × N42SH Ø3.18 × 1.59 (K&J D21SH) at **r 32.1, top face z 7.45** with 3.0 mm glass, at 270, 30 and 150° when locked; in pockets cut from below with a closed 0.8 mm roof. They move 11.1 mm when the cartridge is unlocked |
| Hall element | r 32.1, z 11.5 or lower. Field with 4.2 mm glass, hot, off axis: 7.2 mT by this document, 6.4 mT by check A: **1.8 or 1.6 times** the 4.0 mT highest operate point (required 1.4) |
| Turn directions | Drum: clockwise seen from above to lock, 30°. Cartridge: clockwise as the cook looks into the upturned lid, 20° (entry at 25, 145, 265°; locked at 45, 165, 285°). Hub thread right-hand. Both locking turns tighten the hub joint; **the nut is locked to the hub by an M3 dog-point screw in one of 12 notches**, and a paint mark across hub and glass shows any movement |
| Hub against turning in the glass | The tube ring S7 under the flange: about 3 N m dry, 1 N m greasy (est.). The drum's bayonet must turn free with 0.5 N m or less; guide: "if the drum does not turn, hold the basket" |
| Marks | Arrow and LOCK on the drum top and on the cartridge (upper lid and guide); three notches in the nut's lip meet three lines on the cap when locked (lower lid). The light ring blinks once when the cartridge sensor closes |
| Intake-air probe | The probe board M-E04 under the deck. Nothing for it in the lower lid; the hub top stays clear |
| Carbon top | z 5.75 (the block is trimmed to 19.5 mm); 3.75 mm under the guard |

---

## 11. Arrival checks, tools and assembly of the lower lid

The documents job writes the illustrated guide; this is its content for the lower lid. **RTV108 needs 72 hours before heat. Food cooked under P1 is not eaten.**

**Tools and materials:** 2.0 mm and 1.5 mm hex keys; hub spanner M-X06a and nut key M-X06b; templates M-X03 A to E; dome gauge and plug disc M-X07; **a stand that holds the lid upside down: a bowl 20 to 26 cm across with a towel in it**; three tins of equal height (to raise the lid right way up); a flat reference (stone worktop or a piece of float glass); cutting mat A2 or larger, craft knife, steel rule; calipers with a depth rod; feeler gauges (with a 0.05 blade); gauge pins or drill shanks 1.4, 1.6, 1.8, 2.0, 2.2 and 2.8 mm; a torch (a phone light will do); polarising film (or polarised sunglasses and a phone screen); tin snips; a board 340 mm or larger and a 2 to 5 kg weight; isopropyl alcohol and lint-free cloth; nitrile and cotton gloves; a syringe or fine nozzle for sealant; RTV108, DOWSIL 748, grease BP-51; paint pen; kitchen scale and luggage scale; the kitchen oven (60 to 70 C bake).

### 11.1 Checks on arrival

| Part | Check | Pass |
|---|---|---|
| Glass dome (each numbered one) | Thickness at the hole. Hole: the plug disc of M-X07 (Ø91.8 to 92.0, its measured size written on it) passes from the inside; calipers at the inner face. Largest diameter: steel rule across two diameters. Flatness on the flat reference. Height C: rule across the hole, depth rod down to the plate, at three places; **subtract the rule's thickness**. Chips: fingernail round both edges. Tempering: through two polarisers. The dome gauge M-X07 stood over the dome gives pass or fail at a glance (steps at the hole and at r 100); the rule and depth rod give the number for the shims | **2.8 to 4.2**; plug passes, 92.0 to 92.5 (93.0 if agreed); 280 to 282; no gap over 0.5 (1.0 at most: then pick the flattest); 66.0 to 70.0; none over 0.5; pattern seen |
| - | **Shims from the measured C and thickness t:** food-room change = (C − 68.0) − 1.05 × (t − 3.0) | 0 or more: S1 2.0, S2 1.6. Below 0: **S1 from 3.0 mm sheet**. Below -1.0 and t 3.4 or less and diameter 281.5 or less: also a 0.8 ring on S2 (2.4). Below -2.0: tests on a deep pan only, or the spare |
| Silicone sheets, tubes, cord | Calipers, without squeezing | G2 sheet 0.70 to 0.90; S2 sheet 1.4 to 1.9 (use the measured value above); tubes 6.0 ±0.3 and 3.0 ±0.15; cord 2.0 ±0.1 |
| Seat ring | Wall height above the web: 8.48 ±0.05 (depth rod, 6 places). An M3 screw runs through every boss by hand. Pressed on the flat reference it lies flat | as stated; 0.3 |
| Top ring | Bore 278.0 to 278.2. A screw's head sits between 0.1 proud and 0.5 under flush | as stated |
| Hub and nut | The nut runs onto the hub by hand over its whole thread. Six posts, three lumps with clean M3 threads, twelve notches deburred | Runs freely |
| Cap | Chimney into the hub's well: slides. **Trial fit, before the dome is built:** screw the nut on the bare hub, put the bare cap into the nut's ring and turn it to the lock: it drops into the detent with a click, and the three lines meet the three notches | as stated |
| Nozzle rings | Rib height above the lip crest: the shop's inspection report (PEEK ring: the outside shop; acetal rings: JLC), and the depth rod from a rib top down to the crest beside it. Bore with calipers: 137.80 to 137.85 | 2.00 ±0.05 (1.50 ±0.05) |
| Frame, basket | Frame flange flat. Basket: a 1.4 mm pin passes the slots, a 1.6 mm pin does not, on 20 slots; 116 slots; bore 147.3 to 147.4 | as stated |

### 11.2 Assembly steps

| Step | What | Check |
|---|---|---|
| 1 | Measure the dome and choose the shims (11.1). Cut S1, S2, G1, G2 with the templates; cut G6, G7 (two pieces), G8, the edge tube S3 (890 mm), the spring ring S7 (302 mm), six pads S4 (8 mm), the cord S5 (456 mm), the mesh with template E. If the tube smells, bake the cut pieces 4 h at 200 C | Sizes as section 2.2 |
| 2 | **Bond S1.** Degrease the seat ring's recess and S1 with isopropyl alcohol. RTV108 in **three beads, about 8 to 10 g** (at r 130, 144 and 158). Lay S1 in, press under the board and the weight. Bond a 30 mm offcut on scrap aluminium at the same time | **72 h.** S1 stands 1.0 proud of the lips (depth rod, 6 places). The offcut does not peel by hand |
| 3 | Join the edge tube: push both ends 5 mm onto a 10 mm piece of the 2 × 3 tube wetted with RTV108, butt them | 24 h before step 6; then it holds a gentle stretch of 10 % |
| 4 | Seat ring on the table, bosses up. S2 on the web, out to the wall | S2 lies flat, 0.2 from the wall |
| 5 | Cotton gloves. Lower the dome onto S2, hole up, centred in the wall (3.8 mm all round) | - |
| 6 | Wet the tube with water. **Press it down into the groove between the glass edge and the wall until it lies on S2 all round**; its joint where a screw will be | The tube's top is level all round, below the wall's top |
| 7 | Top ring on: it sits on the wall at once. Twelve M3 × 10 screws, star pattern, firm | **No gap between ring and wall (0.05 feeler). With a torch: the tube is in place all round under the ring.** Ring to glass 0.7 to 2.6 mm, even within 1 mm. The glass does not move when pushed sideways |
| 8 | **Hub.** Lid right way up on three tins. Spring ring S7 into the groove under the hub's flange, G1 outside it; a film of grease BP-51 on the thread; hub down through the hole | - |
| 9 | From below: bond the band G6 round the nut's collar with a dot of RTV108 (**tick it on the list: it cannot be seen later**); G2 on the nut; start the nut by hand | Turns freely to touch-down: 4.3 turns from first thread contact with 3.0 mm glass (3.6 with 4.0 mm). **Stopped before 3.0 turns: something is in the way** |
| 10 | Hub spanner on the lugs from above; nut key on the six posts from below, tongue down. Tighten until the hub's flange sits on G1 all round, then **by feel to about 4 N m: a firm one-hand pull on the spanner's handle, not more** (the luggage scale in the handle's hole reads about 3 kg). No quarter turn after that | A 0.05 feeler does not enter between the flange and G1 anywhere. The hub cannot be turned by hand. Under 0.2 MPa on the glass (est.) |
| 11 | **Lock.** Turn the lid over into the bowl. With a torch, look at the three sight notches on the nut's inner edge. With the nut key alone, turn the nut on (clockwise) until one sight notch lines up edge to edge with a notch in the end of the hub's sleeve: 10° at most. A dab of RTV108 on the thread of **one** M3 × 6 dog-point screw; run it, dog first, into the lump nearest to that sight notch until it touches; back it off a quarter turn. **The other two lumps stay empty** | The hub did not turn with the nut (if it did: back onto the tins, use the hub spanner). The screw's end stands about 1 mm out of the lump with 3 mm glass and is about level with it with 4 mm glass; 1.2 mm more means it stands on the sleeve's end, not in a notch. The nut cannot be turned back with the key. Lid right way up: **paint mark across hub and glass** |
| 12 | **Cap.** Magnets into the three pockets from below with a dab of RTV108 each. Six pads bonded on the ledge with RTV108. Carbon: wrap G8 round the cored and trimmed plug (19.5 mm), three dabs of DOWSIL 748, push it up against the bosses, chimney-up | 72 h. Plug flush with the chimney's lower end |
| 13 | Snap the nozzle ring over the land: **the PEEK ring M-C02p for every run**; the acetal ring M-C02 only for the trial fits and the cold pin check | It rests on all six pads without rocking, 3.0 mm above the ledge (a 2.8 mm drill shank goes under it between two pads). A light push with two fingers (about 0.5 kg in all) takes it down 1 mm; it comes back by itself and turns freely |
| 14 | Filter pack: fold on the press, set the folds in the comb, pot with DOWSIL 748 from the syringe, cure, bake 2 h at 60 to 70 C. Band G7 in the frame's groove; frame into the skirt | No light through the pack's edge |
| 15 | **Basket.** Lay the mesh on the cone's inside; a continuous bead of RTV108 along its top edge and along its bottom edge, the bottom bead covering the mesh up to 1.0 mm above the dish floor | 72 h. No open mesh within 1.0 mm of the dish floor; every slot covered |
| 16 | Cord S5 into the skirt's groove, joined in place with RTV108. Notches to keys, push the basket on until it clicks | It hangs. Luggage scale: 4 to 10 kg pulls it off |
| 17 | **Cartridge into the lid**, lid upside down in the bowl: ears into the entry legs, push (1 to 3 kg), turn clockwise as you look into it, 20°, until it drops into the detent | The three lines meet the three notches (seen through the glass). **Nozzle: a 1.8 mm pin enters between two ribs and a 2.2 mm pin does not, at four places; seen from above, all 12 ribs touch the glass** |
| 18 | Final list: tube under the top ring; band G6 ticked; lock screw in; paint mark; pads; ring; carbon; frame with pack; mesh bonded; cord | All ticked |
| 19 | First warm run without food after every RTV cure. **Re-check the nut (paint mark, spanner) after the first three heat cycles** | Mark unmoved |

**For the cook's page of the guide:** the cook takes off **the basket only** (pull it down; wash it by hand with a brush, mesh and all; aluminium must not go in a dishwasher). The nozzle ring, pads, frame and carbon are the founder's. Lift the lid by its head only and keep it level. The rim is bare hot metal: gloves on gas, wait 10 to 15 minutes, set it down on a trivet. Before each cook: the three marks meet; the tube shows evenly under the top ring. If the glass breaks: burner off, do not reach in; the centre unit lies in the pan; gas tests are made with the dummy pack.

---

## 12. Risks, rulings, and what is not confirmed

### 12.1 Risks (revision 3)

| ID | Risk | What removes it |
|---|---|---|
| R-1 | No factory tempers a 92 mm (smallest diameter) hole in a 281 mm dome | The RFQ to three factories; 2.8 to 4.2 mm fits; R4's insurance routes |
| R-2 | The delivered dome is not R 172 | The gate: written confirmation of the section before any shaped part is ordered |
| R-3 | JLCCNC refuses or warps the seat ring | Web 1.2, flatness specified restrained; fall-back: the all-sheet stack |
| R-4 | **A plastic nozzle ring leaks under the lip when warm** (acetal 11 to 12 % at 73 C, PEEK 2 to 4 %, est.) | PEEK ring from an outside shop as the baseline (section 2); smoke test on the glass in the first air run. If the PEEK ring is late, the first air runs use the acetal ring and their nozzle readings are marked low by about a tenth |
| R-5 | Nozzle ring does not reach the glass at the far end of the stack (0.10 mm short of the arithmetic worst) | Go / no-go pins at step 17; G2 sheet measured |
| R-6 | The nut's keyseat cut is refused | Windows through the ring's wall |
| R-7 | The seat on the pan leaks (hard flat silicone, 14 N of lid) | Edge flat within 0.5 asked; leak measured in every air test; sponge ring S1x |
| R-8 | The S1 bond lets go at the hot outer edge on gas | Lips hold it in place; RTV106; re-bond |
| R-9 | Food room under 30 mm with a low dome (26.8 mm at the worst) | Shims of section 5; the spare dome |
| R-10 | Tempered glass breaks and the centre unit drops into the pan | Attended tests, dummy pack on gas, fire blanket |
| R-11 | Magnets weaken above 150 C on gas | 1.8 times field margin; firmware stops |
| R-12 | BP-44 (2 × 3 tube) and BP-50 (dog-point screws) have no confirmed listing | Measure the tube; any M3 × 6 ISO 4028 A2 screw serves |

### 12.2 The seven decisions: ruled (brief 10.9)

(1) Mass accepted; 3.0 or 3.2 mm glass asked for first. (2) The drawing keeps its height with ±2.0 (it now reads C 68.0, the same dome); the head stays at 127.6. (3) Cartridge on the nut and floating nozzle ring: accepted with the corrections of this revision. (4) JLCCNC lists no PEEK; the acetal ring could not meet the 10 % bypass limit on induction (closing check), so the PEEK ring from an outside shop is the baseline and one acetal ring is ordered for cold fit checks. (5) Machined seat ring. (6) No hole in the glass but the centre hole. (7) Settled in brief 10.8 item 2 (section 10).

**What this revision could not meet as ruled is listed with its numbers in 14.3:** the full tube ring as the nozzle ring's spring (53 to 79 N when locked against the 40 N limit; six pads are used, so the gap under an acetal ring is not sealed: 4.6); the acetal ring's own bore (now moot: the baseline ring is PEEK, section 2); the drawing's height figure (68.0 instead of 68.3: the hole's real upper edge is 0.23 mm below the frame's zero, section 3); one lock screw instead of three; and the ring's travel against the arithmetic worst of the float.

### 12.3 Not confirmed

1. A lid factory's written answer: hole, thickness, edge section, mould, flatness, price, lead time.
2. JLCCNC, to ask with the quote [R9]: the nut's keyseat cut; thread milling M87.6 × 1.5; whether threads are masked during anodising; the largest diameter it turns (cap Ø151, basket Ø149); the acetal grade (copolymer) and stock for a Ø152 ring; an inspection report with the 12 rib heights; whether it will accept the seat ring's 1.2 mm web over Ø329.
3. The outside shop for the PEEK ring (Xometry first): price, lead time, and that it holds ±0.05 on a Ø152 PEEK ring with the rib-height report.
4. Listings not found [R9]: a food-grade 2 × 3 mm tube from a named maker; M3 × 6 dog-point set screws; a 260 C food-grade sheet of 2 mm at 350 mm; closed-cell silicone sponge sheet 3 mm; the 40-mesh cloth.
5. Rubber forces: the tube and cord sections are computed [A], not measured; hardness 60 to 70 Shore A changes them by 1.5; compression set after 100 hot hours is estimated at 12 to 35 % [A].
6. The ring's temperature on induction (55 to 73 C), the leak under the nozzle ring (PEEK 2 to 4 % on induction) and the rim leak on a pan (0.75 L/s at a 0.25 mm mean gap) are estimates [A, closing check]; all three are measured in the first air tests (a thermocouple on the ring's lip, smoke).
7. Which surface of the glass the factory's mould controls (RFQ question b).
8. RTV108's bond to anodised aluminium and to the stainless mesh at 200 C; the Hall switch's release point.
9. The edge tube in its new gland (section 4.1) has not been through the checker's finite-element model: its squeeze is geometry (the free tube against the glass), its force the checker's flat-plate curve.

---

## 13. Files

| File | What |
|---|---|
| `proto/docs/P1_r2_lid_group.md` | This document (revision 3) |
| `proto/docs/P1_r2_lid_checks.py`, `P1_r2_lid_numbers.json` | Every number, recomputed and asserted |
| `proto/docs/P1_r2_lid_figs.py`, `fig/P1_r2_lid_section.svg`, `fig/P1_r2_rim_detail.svg`, `fig/P1_r2_hub_nozzle_detail.svg` | Section sketches |
| `proto/docs/P1_glass_dome_drawing.py`, `fig/P1_M-D01_glass_dome.pdf`, `.svg`, `.dxf` | The dome drawing for the lid factory |
| `proto/docs/P1_glass_dome_RFQ.md`, `P1_glass_dome_request.txt` | The request for quotes (revision 4) and its e-mail text |
| `proto/order/glass_dome/` | What the founder sends to the lid factories: drawing PDF and DXF, the request as .md and .txt |
| `proto/docs/review/P1_r2_lid_check_A.md`, `P1_r2_lid_check_B.md` | The two checks |
| `proto/docs/P1_r2_lid_WORKLOG.md`, `P1_r2_lid_close_WORKLOG.md` | Work logs (design; closing check) |

---

## 14. Revision record: every finding of the two checks

"Accepted" means the finding is right and the design or the text was changed as shown. Numbers are from `P1_r2_lid_checks.py` at this revision unless a source is named. Nothing was refuted outright; four findings were accepted with a different cure, and one cure could not be carried out. Those five are marked **(different cure)** or **(not met)** with the number that decided it.

### 14.1 Check A (`docs/review/P1_r2_lid_check_A.md`)

| Finding | Subject | Verdict | What changed at revision 3 |
|---|---|---|---|
| A-01 | Hole in the glass not located | Accepted | Drawing and RFQ: "smallest diameter 92.0 +0.5 / 0 at the inner face; a Ø92.0 plug must pass"; wall drawn square to the glass (15.8° from the axis); Ø93.6 at the outer face with 3.0 mm glass, Ø94.3 with 4.2 |
| A-02 | Ear pins 0.4 taller than their slots | Accepted | Ears machined on the chimney, 2.0 × 1.3 × 1.1; A's slot set taken whole (floor z -10.8, roof -9.2, dip to -11.1, ring -12.0 to -8.3, spokes -10.5 to -8.0, well to -7.0). New checks: 0.3 axial play, 0.85 engaged, 0.25 off the slot bottom |
| A-03 | Nozzle ring cannot rise when locked | Accepted | Every height is for the locked state. Relief z -20.4 to -17.9, bead 0.3 wide: **1.2 up, 1.0 down**. Pads squeezed 1.0 when locked. Float table with the lever and the sideways play; the ring's own height entered at ±0.10 (two set-ups, A Part 2) instead of ±0.05: **±1.10 worst, ±0.32 statistical** (A: 1.05 / 0.31). Pockets replaced by an open ledge |
| A-04 | Edge tube has no fixed place | Accepted **(different cure)** | A's "Cures for A-04" was still empty when this revision was written, and its computed sections show the tube still moving with a bore of 278. Chosen here: wall out to r 144.3, S2 out to the wall, the 6 × 4 tube on S2 between the glass edge and the wall, wholly under the top ring (bore r 139.0, tube top at r 141.3). Tube pressed by the glass 1.6 mm (0.85 to 2.7); its place is fixed to within 0.9 mm in a closed cell. No new bought part. **Not yet through A's section model (12.3 item 9)** |
| A-05 | Rim screws bottom | Accepted | M3 tapped through boss and web: 9.7 mm of thread path for a reach of 8.4 at most. M3 × 10 kept |
| A-06 | Nut 0.5 from the hub | Accepted | 1.00 (spokes, lumps) and 1.30 (bayonet ring) at 3.0 mm glass; 0.79 at 2.8 mm; 0.20 left with thin sheets and both parts at ±0.2. For this the lumps' top is z -8.0, not A's -7.5 (which gives 0.5) |
| A-07 | Ten walls under JLCCNC's minimum | Accepted | 29 walls listed and asserted. The ten: magnet pocket wall 0.125 → 0.875 and roof 0.30 → 0.8; pad pockets deleted (open ledge, 0.8 of flange under it); nut ring 0.30 → 0.9 above the slots; nut lip 0.40 → 0.8; land wall 0.55 → 0.95; hub neck 0.59 → 0.9; cap shelf 0.60 → 1.0; seat ring under the holes 0.68 → tapped through; nozzle ring at r 74: 1.30 → 1.5 |
| A-08 | Basket cord far too stiff | Accepted | Bead on three 10 mm arcs; plain bore line to line with the cord (groove bottom Ø143.3); skirt Ø146.0 (bead clears it by 0.25). Pull-off 36 to 74 N (A: 37 to 99 N) |
| A-09 | Nut has no lock; hub can turn | Accepted, **one detail different** | Three lumps with M3 threads, twelve notches 2.2 × 1.2, spring ring S7 (squeezed 1.3 mm, 48 N), G1 narrowed to r 50 to 54, paint mark: as A's question 6. **Only one screw is fitted:** a second, parked screw has 5.6 mm between the cap and the sleeve's end for its 6.0 mm. Three sight notches on the nut are added, because the Ø2.0 dog enters a 2.2 notch only within ±0.13° and the lump hides it |
| A-10 | Nut spanner does not fit under the dome | Accepted | Nut key: disc Ø128, holes Ø3.6, tongue bent 50° down at r 64; its top face is 3.0 mm under the glass. The long handle is on the hub's spanner, with a hole for the luggage scale |
| A-11 | Top ring bore lets go of the glass on gas | Accepted | Bore Ø278.0: the smallest glass stays 0.65 mm larger at the gas upper bound (1.8 cold); 0.67 mm clear of the tightest glass |
| A-12 | Hard flat seat leaks on a pan | Accepted | Edge flat within 0.5 asked on the drawing; every air test measures and reports the rim leak; sponge ring S1x (BP-42) is the bought alternative |
| A-13 | Plastic ring leaks under the lip when hot | Accepted; tube-ring cure **(not met)**; closed by the material | The full tube ring cannot keep the push to lock under 40 N: 53 N (60 Shore A) or 79 N (70) when locked, 76 or 115 N while turning, about 300 N at the worst stack. Fall-back used: six pads on an open ledge (push 10 N, 28 N at the worst). **Closing check:** ring 55 to 73 C on induction (est.); acetal with a bore sized for 15 C bypasses up to 12.4 % (limit 10 %), PEEK 3.7 % at most (9.2 % on gas). **The baseline ring is PEEK from an outside shop (M-C02p); one acetal ring for cold fit checks** (section 2, 4.6; script `ring.material_decision_numbers`) |
| A-14 | Magnets can leave their pockets | Accepted | Pockets from below, closed roof 0.8, r 32.1, face z 7.45, RTV108, trapped by the carbon. Hall element to r 32.1, z 11.5 (upper lid) |
| A-15 | Ear pins' fit not reliable | Accepted | No pins: ears machined. BP-47 and BP-49 deleted |
| A-16 | Drawing notes | Accepted | Notes block replaced as Part 3.3 writes it; one height (C 68.0 ±2.0, see 14.3); no "profile ±1.0"; edge wording; standing height 74.5; flatness 0.5 (confirmed in writing). Drawing r4 (closing check): sample numbering by sticker or fired mark (no engraving), the 1.5 mm / 0.5° rule in note 13, "chamfered or rounded" for "arrised". PDF and SVG rendered and inspected at 200 dpi: no text touches another |
| A-17 | Tube joint makes a hard spot | Accepted | RTV108 butt joint over a 10 mm sleeve of the 2 × 3 tube, under a screw. The 4 mm cord plug is deleted |
| A-18 | Flow rows | Accepted | Skirt row 18.47 cm² (+3.2 %). New row: 12.92 cm² between the bayonet ring's chamfered corner (1 × 45°) and the sleeve's end. Heights for the locked state |
| A-19 | Brim held level by one side | Accepted | Web 1.2 everywhere: 183 MPa with the factor 2 by this script (A: 148), limit 184; 39 MPa on a straight pull. Guide: carry the lid by its head |
| A-20 | Bands do not grip | Accepted | G7 a slip fit (groove 0.1 deep, 0.05 per side), the basket's ledge holds the frame; G8 a slip fit with three dabs of sealant; G6 bonded to the collar |
| A-21 | Food room and shim rule | Accepted | Smallest food room stated as 26.8 mm. S2 3.2 deleted; rule: change = (C − 68.0) − 1.05 × (t − 3.0), constant corrected for the hole's real upper edge |
| A-22 | Hall margin | Accepted | Recomputed for the new place: 7.2 mT at the worst with 4.2 mm glass, hot (A's model: 6.4): 1.8 or 1.6 times the highest operate point; 1.4 required. Magnets over their rating on gas named in section 8 |
| A-23 | Wrong figures in the text | Accepted | Glass corner to wall 3.8 (was "3.0" for 2.60); lips 1.2 wide × 1.0 deep; web 1.2 adds 14.6 g; band groove 4.7 × 0.1; the seven decisions are in 12.2; ring 1.5 thick at r 74; "gap", not "overlap", for the top ring |
| A-24 | Manufacture | Accepted | Drawing remarks in table 2.1: turned groove under the lugs named; NO bead blasting; threads to gauge after coating; comb bars 2.0 wide; ±0.1 for the nut's slot floor and the ring's bottom, both in the float table |
| A-25 | "A further quarter turn" impossible | Accepted | About 4 N m by feel (3 kg on the luggage scale at r 130), then the lock |
| A-26 | Spokes; chimney under the guard | Accepted | Spokes 3.0 wide. Chimney top to guard 0.55 mm with 2.8 mm glass and thin gaskets, stated to the upper lid in section 10 |
| A-27 | Countersinks | Accepted | Ø6.5 +0.1 / 0: real heads (Ø5.6 to 6.0) sit 0.25 to 0.50 under flush; a head at the standard's largest size (Ø6.72, sharp edge) would stand 0.06 to 0.11 proud |

### 14.2 Check B (`docs/review/P1_r2_lid_check_B.md`)

| Finding | Subject | Verdict | What changed at revision 3 |
|---|---|---|---|
| F1 | Ear pins do not fit the slots | Accepted **(different cure)** | Machined ears in A's slot set (ruling), not Ø1.5 pins. The axial check B asked for is in the script: 0.3 play |
| F2 | Nut spanner cannot reach | Accepted | Nut key disc Ø128 (ruling; B: Ø124 or less): its top face z -12.3, the glass 3.0 mm above it at r 64 |
| F3 | Magnet pocket wall 0.125 | Accepted | Pocket moved to r 32.1 and cut from below; boss to r 29.6: wall 0.875. Carbon face 33.65 cm² (-1.6 %) |
| F4 | Request accepts a dome that does not fit | Accepted | "Send us your section; we confirm in writing before samples are made"; heights within 1.5 mm at every radius, slope at the hole within 0.5°: in the text the factory receives (question c) and in drawing note 13 (closing check); first-article measurements (question f, note 11), flatness and the highest service temperature in writing |
| F5 | Shim rule overloads the rim | Accepted | Low dome made up under the seat ring with 3.0 mm pan silicone; S2 2.4 only under glass 3.4 mm or thinner, 281.5 mm or narrower and low (top ring then 0.97 mm from the glass); S2 3.2 deleted. Ring-to-glass band in step 7: 0.7 to 2.6 |
| F6 | Silent misassembly | Accepted | The cook removes the basket only; pads bonded; three marks on the nut's lip and on the cap's top face (r 63 to 68, where they show through the glass); light-ring blink asked of the upper lid; G6 bonded and ticked; final list (step 18) |
| F7 | Mesh removable and reaching the dish floor | Accepted | Mesh bonded at both edges with RTV108, the lower bead covering it to 1.0 mm above the dish floor. Retainer M-K02 deleted; no pick |
| F8 | A stuck cartridge unscrews the nut | Accepted **(different cure)** | Lock screw in a notch (ruling). The bayonet's hand is **not** reversed: brief 10.8 item 2 keeps both turn directions. End wall 2° beyond the detent as B asks; nut re-checked after three heat cycles (step 19) |
| F9 | Pin protrusion not controlled | Accepted | No pins. B's trial fit of the bare cap in the nut before the dome is built is kept (11.1) |
| F10 | Frame band does not grip; too long for the sheet | Accepted | Slip fit by ruling (groove 0.1 deep, frame wall to r 70.1; the ledge holds the frame). G7 cut in two pieces of 220 mm |
| F11 | The cook's side not written | Accepted | Cook's page content at the end of section 11; the bowl with a towel as the stand; marks; hand wash only; lift level |
| F12 | Broken glass drops the centre unit | Accepted | Risk R-10 and the cook's page: dummy pack on gas, attended tests, fire blanket, burner off and do not reach in |
| F13 | Drum's seal misses the well rim | Accepted | Section 10: foot and sponge over r 35.5 to 37.0, squeeze stated by the upper lid, smoke check |
| F14 | Bare hot rim | Accepted | Cook's page: lift by the head only, gloves on gas, wait 10 to 15 minutes, trivet |
| F15 | Screws bottom; countersinks | Accepted, countersink **(different cure)** | Tapped through. Countersink Ø6.5 +0.1 / 0, not Ø6.9: Ø6.9 would let a Ø5.6 head sink 0.65 mm, outside the ruled 0.5 |
| F16 | S1 bond | Accepted | 8 to 10 g in three beads at r 130, 144, 158; isopropyl alcohol; 72 h; peel test on an offcut; template A r 124.5 to 163.0 |
| F17 | Arrival check of the glass | Accepted | Thickness 2.8 to 4.2; diameter measured; rule's thickness subtracted; polarisers and a flat reference listed; the gauge's use described; rib height by depth rod or JLC's report |
| F18 | Tools and checks missing | Accepted | Tool list of section 11 (no pick: the mesh is bonded); the three unmeasurable checks replaced by go and no-go pins and the look from above |
| F19 | Basket keys barely engage | Accepted | Keys out to r 74.2 through three notches in the wall: 0.55 engaged |
| F20 | A loose magnet can reach the motor | Accepted | Closed-roof pockets; guard holes of 2.5 mm or less over r 29 to 35 (brief 10.8) |
| F21 | 12 mm pack | Accepted | Stated: entry at the carbon 15.0 → 10.9 cm² (-28 %); use 10 mm packs |
| F22 | Mass and the savings list | Accepted | Lower lid 1,202 / 1,237 / 1,374 / 1,407 g at 3.0 / 3.2 / 4.0 / 4.2 mm glass. The savings list is removed (ruling: mass accepted) |
| F23 | Intake probe | Accepted | The probe is the board M-E04 under the deck (brief 10.8); nothing for it in the lower lid |
| F24 | Carbon wrap depends on hand work | Accepted | Wrap a slip fit, 0.8 or 1.6 mm to suit the measured plug, cut 210; three dabs of DOWSIL 748 hold the plug |
| F25 | Editorial and script | Accepted | References to 12.2; old notes removed from the script; section 8 points to brief 10.8 item 3; the old arris check is gone with the old gland. The gland is checked on thick, thin, wide, narrow, wavy, hot and shimmed glass and, **added at the closing check, on low and tall factory moulds** (C ∓2, outer radius 175.0 and 169.3): 17 cases, tube 0.85 to 2.69 mm, top ring 0.61 mm or more from the glass; the drawing was laid out again |

### 14.3 Rulings of brief 10.9 this revision does not meet as written

| Ruling | What was done instead | The number |
|---|---|---|
| Nozzle ring spring: one full ring of the 2 × 3 tube, push to lock 40 N or less | The ruling's own fall-back: six pads bonded on an open ledge | Full ring: 53 to 79 N when locked, 76 to 115 N while turning. Pads: 10 N, 28 N at the worst |
| "The sealed tube ring is what makes acetal usable"; acetal with its own bore; acetal for induction | **Closing check: PEEK from an outside shop is the baseline ring; one acetal ring for cold fit checks** | Ring 55 to 73 C on induction (est.). Acetal with its own bore (Ø137.68, sized to slide at 15 C): 6.7 to 12.4 % bypass, over the 10 % limit at the upper estimate. PEEK: 2.1 to 3.7 % |
| The drawing keeps height 68.3 ±2.0 | The drawing reads C 68.0 ±2.0: the same dome | C is taken at the hole's real upper edge (r 46.8), 0.23 mm below the frame's zero at r 46.0; the plate is 68.25 below that zero |
| Lock: each lump with a screw | One screw fitted; two lumps empty | 5.6 mm of room for a second 6.0 mm screw |
| Nozzle ring travel against the float | 1.0 down, 1.2 up | 3.1 times the statistical float (±0.32); 0.10 short of ten errors all at their limits (±1.10) |

### 14.4 Closing check (28 November): what was verified and what was changed

Every blocker and major of both checks (A-01 to A-16; F1 to F14) was traced to the numbers file, the script and the released sections. Each is closed there, with the exceptions listed under "Still open". The script passes all 53 of its checks (`python3 P1_r2_lid_checks.py`).

| Item | Found | Changed |
|---|---|---|
| Glass drawing (r3 → r4) | Values equal the numbers file (C 68.02, 42.46 at r 100, hole 92.0 at the inner face and 93.63 at the outer, Ø281.0, 3.0 ±0.2, apex 74.5). No overlapping text. The "100" dimension's figure touched the plate line; the last note ran off the page in the PDF; "fired or engraved" mark (engraving marks tempered glass) | "100" moved; last note split; numbering by sticker or fired mark; "arrised" written as "chamfered or rounded"; flatness to be confirmed in writing; the 1.5 mm / 0.5° rule and "we confirm in writing before samples are made" in note 13; drawing r4 |
| Request for quotes (r3 → r4) | Read as a factory clerk: no greeting or closing; it claimed "a small hardware company"; flatness not asked in writing; the numeric rule for the factory's own mould was only in the founder's table; the diameter row said the rim takes 279 to 283 mm (the r3 gland takes 280 to 282: a 279 mm glass is held only by the tube on gas, a 283 mm one brings the top ring to 0.24 mm); M-C02p missing from the gate | All corrected; plain-text e-mail `P1_glass_dome_request.txt`; the papers copied to `proto/order/glass_dome/` |
| Nozzle-ring material | Acetal at the induction temperature exceeds the 10 % bypass limit (4.6) | PEEK from an outside shop is the baseline, named in section 2; one acetal ring for cold checks; sections 1, 2, 4.6, 6, 8, 11, 12 and 14 updated; script section 5 computes it |
| Gland (F25) | Low and tall moulds were not among the cases | Three cases added; all pass (top ring 0.61 mm or more from the glass) |
| Lock screw | The script assumed a 1.5 mm dog; ISO 4028 M3 dogs are 1.5 to 1.75 long [web search: Accu listing] | Check added: the dog is longer than the notch is deep, so the tip stops on the notch roof. BP-50 now has a listing |
| Frame band | Slip fit computed but not asserted | Check added |
| Dome gauge plug disc | Ø92.0 0 / -0.1 cannot be held by laser cutting (±0.1): a 92.1 disc would reject good holes | Ø91.9 ±0.1, measured and marked on arrival |
| Bought parts | BP-28, BP-42, BP-50 had no listing | Listings from a web search (pages not opened: UNCONFIRMED); BP-07 3 mm backed by R2 |
| Section 10 | Equal to brief 10.8 item 2 in every number. The chimney-to-guard figure is 0.55 mm while turning (0.85 locked) against the brief's "within 0.6" | Wording made explicit; no value changed |
| Section 11 | 2.8 mm shank (step 13) and a torch (step 11) were not in the tool list; step 13 still said "acetal for induction" | Added; step 13 uses the PEEK ring |

**Still open (section 12.3):** the A-04 gland has not been through check A's finite-element section model; the ring's temperature and the bypass are estimates to be measured in the first air run; the outside shop's price, lead time and its holding of ±0.05 on PEEK.
