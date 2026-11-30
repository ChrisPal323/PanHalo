# Round r4: closing revision of the filter cartridge (30 November 2026)

Closed: `R4_cartridge.md` (the design) and `R4_cartridge_use.md` (making, changing, life, cleaning, product), both now
**Revision B, closed**, against the three reviews, all complete when this was written: `R4_cart_review.md` (general,
16 findings), `R4_cart_review_physics.md` (strength and physics, 12), `R4_cart_review_hands.md` (founder's eye and
user's hands, 17). Rulings applied: brief 10.23, 10.24, 10.25, and 10.29 except where a review proved an item wrong
(items 4 and 7, below). Lead's notes C3 and C4 answered in the last section.

How the decisions were checked: `lid/cart_calc.py` (rewritten for Rev B: stretched-lip model with the sheet's
thickness, Wieghardt and Davies for the cloth and the pad, spokes as fixed-guided beams of varying section, bead
positions; `cart_calc.out`); `lid/cart_mockup.py` (Rev B frame built and measured in the r3 cap, basket, nut, hub,
glass and nozzle ring: one valid solid, 15.2 g, no overlap, every clearance in `cart_mockup.out`); `lid/cart_pictures.py`
(the finished cartridge in its colours, looked at). Classes as the reviews gave them: B = BLOCKER, M = MAJOR, m = MINOR.

## 1. Every finding and its decision

Reviews: G = general, P = physics, H = hands. "Check" = the row of the design file's 10.3 that keeps it from coming
back.

| Finding | Decision | What changed (section, numbers) or why the finding is wrong | Check |
|---|---|---|---|
| **P F1 (B)** five pad discs may block the air (47 to 417 Pa at Medium) | **Accepted; concept replaced** | Five pad discs are dropped. **P1's carbon is the honeycomb dia 64.0 x 15.5**, cut by the maker (sample, same day). Fallback until it comes: **one** pad disc dia 65.5; the rest of the cup empty. Totals at Medium: honeycomb 59 Pa, fallback 57 / 78 / 133 Pa (open / central / dense pad) against the r3 clean 76 and "due" 135; Rev A's five discs 94 to 464. Design 6.2, 7.2; use 3.7. The physics review's home U-tube check is not adopted (10.12 item 5: no measuring gates); one disc is safe at every value the calculation allows | K31 |
| P F2 (M), G F10 (m) pad discs cut dia 64 leave an edge gap | Accepted | Fallback pad disc cut **dia 65.5** (G said 65.0, P 66.0: 65.5 squeezes 1.0 into the 64.5 bore and stays flat); M-C11 is the template for the cloth discs only. Use 3.7 | - |
| **G F1 (M), P F3 (M)** lip tip runs past the end of the skirt bore; cold it can miss | **Accepted, own fix** | **G11 cut 134.0 / 140.5 and stretched 2.1 % onto the groove**; lip group 0.3 higher (hinge z -23.7). Stretch keeps the washer on its groove hot, so only its width grows: hot nominal tip **+0.44** above the straight bore (Rev A **-1.13**), cold worst narrow side touches (+0.06), tip in tension (+0.4 %: no wrinkles). Both stacked hot cases end 0.16 to 0.21 into the bore's R0.2 edge round: the lip then seals on that edge; the hot seal test (use 3.11) proves it. The reviews' own fix (upper rib's top flush with the ring top, hinge 1.9 under it) is **not** taken: hot, that rib grows to r 69.64, past the roof's step at r 69.34, and would become the up stop with 0 mm of float (frame clamped between ledge and roof). So the upper rib's top stays 0.4 under the ring's top. P F3's cold miss "0.5 off centre" is **rejected**: where the lip loses contact it pushes nothing, so the lip opposite pushes the frame back (friction 0.15 N against about 1 N, est.); the cup allows the movement. Design 4.1 | K21, K22, K23, K24 |
| **P F4 (M)** lip force 2 to 47 N; "trim it shorter" works the wrong way | Accepted | Force by P's buckled-strip law: 23 / 33 / 50 N normal at 50A / 60A / 70A; drag 7 (oiled) to 50 N (dry). Remedy changed: **oil the lip; a softer or thinner sheet; never shorter**. Sheet hardness to be read on the page (line 10). Tabs and hooks sized for 51 N. Design 4.1, 8.1; use 3.8, 8.1 | - |
| G F11 (m) nothing holds the lip in its groove | Accepted | The 2.1 % stretch (3.0 % over the upper rib) holds it; the change step says "look into the skirt: no loose ring". Design 4.1, 10.4 | K24 |
| H F9 (m) lip cut with a knife: -0.16 at the worst | Accepted in part | Template M-X08 is one printed ring with both edges (inside 134.0, outside 140.5), so the two cuts are concentric (width tolerance 0.3 counted in the cold worst case, which still touches). The ruler check is dropped: a ruler cannot read 0.2 mm | K22 |
| **H F4 (B), P F5 (M), G F12 (m)** tell-tale notch looks like a fault, tells little, and lets 5 % of the air bypass the grease mesh | **Accepted: notch and flange rim deleted** | Ruling 10.29 item 7 is proved wrong by two reviews: grey band visible 0.4 mm or less at the cook's 45 to 70 degree view (H `ch_numbers.out` item 7); bypass 0.25 L/s, 5 % of Medium (0.4 to 14 %), with the cartridge at its up stop (P). Basket M-K01 **exactly r3**; the cook's check is the cream filter seen at every basket-off. Design 5.3, 9; use 4.2 step 4 | K17, K33 |
| H F12 (m) the flange rim closes the fingernail slot | Accepted (follows) | Slot 2.5 high again (mock-up 2.50) | K9 |
| **H F3 (M), P F9 (m), G F9 (m)** spokes break under a hand (12.9 to 26 MPa) or a short fall | **Accepted, both fixes combined** | Deeper at the cup (P: underside z -20.25 from r 45 in; **2.0 x 5.5**) and wider at the ring (H: **8.0** at r 64.5; webs 8.0). Beam calc: 10 N on the cup **6.8 MPa** (Rev A 11.4), 30 N 20.5 (34.3), weight x 3 hot 0.8; a fall onto the cup breaks above about 0.24 m (Rev A 0.13, energy estimate). Entry outside the cup 14.84 cm2 (-1.3 %, inside 2 %; mock-up); feet unchanged, so the -3.9 % row stays. H's "3.0 wide at the cup" is not taken (it would cost -2.4 %). Potting on the stand M-X09 (G F9), so the spokes carry nothing while the founder works; "never press the middle" in the steps | K25, K12 |
| **H F2 (M), G F6 (m)** pulled by one tab the cup wedges | Accepted | Steps: both hands, both hooks, straight up (use 4.2 step 5); cup's outer top chamfer 0.6 x 45 degrees (H F2 b). The chimney's edge break (H F2 c) is not taken: the cap stays unchanged. G's printed bail is not taken (36 MPa in a 3 x 1 strap) | K27 |
| H F7 (m) putting it in is blind | Accepted | The chamfer plus the 0.5 gap give 1.1 mm of lead-in a side | K27 |
| P F8 (m) tabs 13.8 MPa under a pinch | Accepted | Tabs **2.5 thick** (r 67.0 to 69.5): 8.8 MPa | K26 |
| H F13 (m) tabs held by friction; the inner finger on the greasy pack | Accepted, thicker | **Hook lip** at each tab's end, inward over the potting band, **2.0 thick** (H said 1.2: under the 2.0 rule), 1.5 proud; 2.3 mm room for a fingernail; 6.1 MPa at 26 N x 3; 0.99 mm to the basket. Grip ridges dropped (G F8) | K26, K10 |
| **G F2 (M)** pleats held on one face only (0.10 to 1.04 mm lean) **against P item 38** (walls bow 0.08 mm: they stand) | **Accepted in part; the contradiction decided** | P is right for the middle of the pack (neighbouring walls push on each clean fold from both sides, so the fold stays put); G is right near the edges and for slow creep of soft PP over 20 hot hours, which no number settles. Two clean-face beads cost about 3 % of the clean mouths (est. +0.3 Pa) and remove the doubt: **x = +-13**, 2.0 wide, 1.0 high, laid in the female comb. G's x = +-15 is not taken: with the deeper spokes it touches (-0.25 mm); +-13 leaves 5.95 mm (calc G). Oven check loaded with 46 g on 150 cm2 (30 Pa) as P item 4 asks. Design 6.1; use 3.2, 3.4 | K28 |
| H F15 (m) pitch beads by hand will wave | Accepted | Holding comb M-X02c gets two stencil slots 2.5 wide at x = +-30; clean-face beads along a ruler. Beads drawn in the pictures | - |
| **G F3 (M), H F6 (M)** two files describe two cartridges | Accepted | The use file rewritten to Rev B size for size (sections 1 to 5 and 8; 2.1, 6, 7 patched): 134, 45 pleats, notches 9 x 3, grey, honeycomb 64.0 x 15.5 or one pad 65.5, top grid bonded with three dabs, one lip, no key, no tell-tale, 10 s reset. Steps the frame needs and neither file had: notches, lip, both bead pairs, stand | - |
| **H F1 (M), G F16 (m)** the founder has never seen the cartridge; no pictures | Accepted | `lid/cart_B_dirty_side.png`, `cart_B_clean_side.png`, `cart_B_upturned_basket_off.png` (pack, potting, beads, lip, honeycomb, frame grey). The product is the same shape (design 8.3, use 7), so no second picture. Jig pictures: the documents job (use 8.2). G F16's food-statement point is recorded: the Filtrete's glass-free status rests on the lighter test, not on a maker's sentence | - |
| **G F4 (M), P F6 (M)** gas not treated | Accepted; lead to rule | Both files and the guide: **"P1 with these cartridges: induction and electric hobs only. Not on gas."** (design 8.4). Product: media and frame for 170 C, oven gate 24 h at 170 C (P said 160 C; 170 gives the 4 K margin over 166). For the lead, item 1 | - |
| **G F5 (M)** fan wheel and drum inside cannot be cleaned | Passed to the lead | Not a cartridge part (joint and drum package). For the lead, item 2 | - |
| **H F5 (M)** the basket is hard to pull off with greasy hands | Passed to the lead | The basket and its cord are r3 parts outside this file. For the lead, item 3 | - |
| G F7 (m) 44 pleats leave a 23 x 1.0 crescent | Accepted | **45 pleats**, strip 150 x 920 (mock-up: 920) | K32 |
| G F8 (m) potting beads inside the pack's outline; small features under MJF's edge size | Accepted in part | Beads **0.6 high** (print as a real bump); pack stays dia 134 as ruled: its cut fold ends pass 0.4 over each crest and bend aside (soft media); the potting fills round them. G's pack 133.4 is not taken (a further -0.9 % of face for no gain). Grip ridges dropped | K30 |
| G F13 (m) making order, cure and the carbon | Accepted | Pot, 48 h, bake 2 h at 65 to 80 C (H: many ovens start at 77 C), **then** carbon and grid, dabs 24 h, lip last. Use 3 | - |
| G F14 (m) rulings the use file added | Decided in part | Four frames and four grids: yes (one to practise on and for the sealant and hot seal tests; about USD 5 each, est.). Two tubes of 748: yes (USD 18). Two sheets on line 10: yes (USD 15, est.). Weighted counter: for the lead, item 4. Pad life: now 0.4 h for one disc, honeycomb 16 h central (P F11) | - |
| G F15 (m) part numbers, sheet, disc guide | Accepted | Lip template **M-X08** (M-X07 is the dome gauge); potting stand **M-X09**; M-X04 deleted (honeycomb comes cut). Sheet: four lips from one 305 sheet, buy two. Disc guide M-X01 home-printed at dia 134 with three tongues and two sight lines (one JLCCNC line less) | - |
| H F8 (m) notches cut by eye | Accepted | Tongues 9 x 3 on M-X01: disc and notches in one pass | K29 |
| H F16 (m) sanding the honeycomb | Accepted | Ordered dia 64.0 x **15.5** cut by the maker; this amends 10.29 item 4's "64 x 16" (16 needs 0.2 scrims, which P1 does not buy) | - |
| H F17 (m) clean-face potting may stand proud | Accepted | Up to 1.0 proud (cap 2.9 mm above the pack at r 67). Use 3.6 | - |
| H F14 (m) a used cartridge re-fitted can tuck its lip | Accepted | Out only at a change; never put back; the fit check on the practice frame only. Use 3.9, 4.2, 6 | - |
| H F10 (m) basket in the dishwasher | Accepted in part | The guide's first cleaning line says hand wash (as Rev A). The engraved "HAND WASH" is **not** taken: it would change the basket, which now stays r3. Product: a 304 stainless basket, dishwasher-safe (recorded) | - |
| H F11 (m) may the lower lid be rinsed | Passed to the lead with the rim job | Cartridge side: the cap's inside and the chimney must be dry before a cartridge goes in (already in use 6). For the lead, item 6 | - |
| P F7 (m) closing cloth discs cost twice the figure | Accepted | Wieghardt: 22.9 Pa at Medium, 40.7 at High for the two (Rev A 12 / 17). Totals above include it | K31 |
| P F10 (m) cup touches the chimney hot at 150 ppm/K | Rejected (no change) | Gap 0.26 hot, 0.00 only at 150 ppm/K with the print large; it frees as it cools and the cartridge is changed cold. Dia 66.3 would cost carbon face for nothing | K6 |
| P F11 (m) life numbers | Accepted in part | Text: honeycomb 64 x 15.5 central **16 h** (3.6 to 60), one pad disc 0.4 h; R12's 300 to 350 g/m2 is 210 (noted). The firmware's 20 h stays (ruling 10.29 item 4) | - |
| P F12 (m) lip ribs 1.0 thick | Rejected as a rule breach; decided here | They are stubs (0.6 proud on 1.0 thick) loaded at 0.4 MPa, not bending cantilevers; the 2.0 mm rule of 10.15 is not meant for them, and 2.0 ribs would take the radial room the lip needs. Design 8.1 | K15 |

## 2. For the lead

Only the choices this revision cannot make alone, each with a recommendation and what it costs either way.

1. **Gas (G F4, P F6).** Rule that P1 with these cartridges is for induction and electric hobs only. *Recommendation:
   rule it.* Accepting costs nothing now and is honest: the first-build media and the PA12 frame soften at the 160 to
   166 C expected on gas (est.). Refusing means a media and a frame for 170 C (PTFE membrane on PPS or aramid, a
   different frame material), none of it in stock or on the list, and a new oven gate: weeks.
2. **Fan wheel passages and drum inside cannot be cleaned (G F5; use file F-1, F-2; brief 10.16 item 6).** *Recommendation:*
   a written exception for P1 (the founder opens the drum with its screws if a film shows, est. every 3 months, and
   looks through the guard with a torch), and "wheel or lower drum removable by hand" as a product requirement. A
   redesign now belongs to the joint package and would reopen its closed definition.
3. **The basket's pull-off with greasy hands (H F5).** Options: (a) a lower bead squeeze for 15 to 30 N; (b) a turned
   hook band on the basket rim's outside, 2 mm wide, 0.65 proud, 3 mm under the cap's shoulder, for a fingernail;
   (c) keep 36 to 74 N. *Recommendation: (b).* It keeps the retention that holds the basket on in a knock (it leaves
   the cord above 21 to 47 g, P item 34; (a) would halve that), costs one turning pass (est. USD 0 to 5), and reads as
   a thin turned line through the glass. Its clearance to the cap's shoulder, the nut and the glass must be a model
   check. (c) leaves the hardest step of every clean as it is.
4. **The counter: plain hours (10.24 item 5) or weighted by speed (4 / 5 / 7 a second).** *Recommendation: weighted.*
   No hardware cost; a cook who always uses High changes after 14 h instead of 20, a Low-only cook after 25.
5. **Confirm two rulings amended by proof.** (a) 10.29 item 7: the tell-tale is deleted (two reviews proved it weak and
   leaky); "cannot be left out unnoticed" is met by sight at every basket-off, the cook's guide says so, and the true
   interlock stays a product item. (b) 10.24 item 3 and 10.29 item 4: P1's carbon is the honeycomb, ordered **dia 64.0 x
   15.5** cut by the maker, with **one** pad disc as the fallback, not a pad stack. *Recommendation: confirm both.* The
   cost of (b): until the sample arrives, P1's cartridges catch smell for under an hour (est.); the alternative, more
   pad discs, risks 94 to 464 Pa at Medium against the fan's 135 Pa "filter due" line.
6. **Rinsing the lower lid under the tap (H F11),** with the rim job: allow it with the upper lid, basket and cartridge
   off, only if the rim's channel drains (the rim job knows); otherwise wipe only. *Recommendation:* ask the rim job;
   the cartridge's side needs only "cap and chimney dry before a cartridge goes in".

## 3. Not confirmed by anybody (only a built part can show it)

- **The lip:** its pull (7 to 50 N, est.), the sheet's hardness, its seal hot on the bore's edge round in the stacked
  tolerance cases, and that it stays in its groove: the practice cartridge and the hot seal test (use 3.11).
- **Thermal growth** of MJF PA12 (110, bound 150 ppm/K) and of the silicone sheet (300 ppm/K): no data sheet in hand.
- **The silicone potting's bond to PA12:** the bead on the practice frame; the design keys it by beads and webs.
- **The honeycomb sample:** that the maker cuts dia 64.0 x 15.5, the binder is mineral, and when it comes.
- **Pressure losses** of the pad, the honeycomb and the cloth discs: calculated (Davies, R5 scaled, Wieghardt), not
  measured.
- **Carbon life** (honeycomb 16 h central, 3.6 to 60 h) and the pack's grease load: the smell test and the weight gain.
- **The pleats over 20 hot hours** with four short beads: the loaded oven check, then the first cooks.
- **The Filtrete media:** polypropylene or polyester, glass-free (lighter test), which way its folds run, its shape at
  110 C.
- **Temperatures at the cartridge:** 87 to 104 C on induction and 160 to 166 C on gas are earlier estimates.
- **The spokes against a drop** (about 0.24 m onto the cup, energy estimate) and the comfort of the hook tabs with
  greasy fingers.
- **JLC3DP's natural (undyed) grey MJF PA12** on the order form (black is acceptable now).

## 4. The lead's notes C3 and C4

- **C3, one unit with its carbon:** the carbon is closed into the cup at making under a top grid bonded with three dabs;
  the cook cannot leave it out or take it out. The honeycomb (dia 64.0 x 15.5) and the fallback pad disc (dia 65.5,
  one) fit the same cup; the founder swaps one for the other on an unused cartridge by cutting the three dabs (design
  5.2, 6.2; use 3.7).
- **C4, the cook's hands:** a fingernail under the hook of each of two tabs, both hands, straight up; the cartridge
  comes out dirty face up, the carbon closed on both faces, its open end pointing into the chimney (toward the fan, not
  the food) (design 3; use 4.2).

## 5. Final key numbers (Rev B, scripts re-run)

Frame M-C10 15.2 g, one valid solid, no overlap with any r3 part; up stop 0.40; fingernail slot 2.50; flange on the
ledge 0.05, overlap 1.50. Lip G11 cut 134.0 / 140.5, stretched 2.1 %, interference 0.77 cold, tip +0.74 cold and +0.44
hot above the bore's straight end. Entry outside the cup 14.84 cm2 (-1.3 %), inside 14.45 (-3.9 %), carbon face 32.67
(-2.9 %), pack open face 130.7 (-5.9 %). Pressure at Low / Medium / High: P1 honeycomb 43 / 59 / 93 Pa, product 39 /
54 / 85, r3 clean basis 60 / 76 / 109. Spokes 6.8 MPa at 10 N on the cup; tabs 2.2 MPa at 51 N x 3; hook 6.1 MPa.
Honeycomb carbon 10.8 to 18 g, central life 16 h.
