# Round r4: the replacement cartridge, reviewed for strength, physics and tolerances (30 November 2026)

What this is: an independent check of the numbers in `R4_cartridge.md` (the design) and `R4_cartridge_use.md` (making,
change, life, cleaning, product), written from `R4_cartridge_baseline.md`. I did not write them. Brief 10.15 to 10.30
apply; 10.29 (the lead's rulings on this cartridge) stands "unless a review proves one wrong", and findings F3, F5 and
F6 bear on its items 2, 7 and 4. Classes: **BLOCKER** (the part will not do its job as written), **MAJOR** (a number
is wrong or missing and the design must change or be tested before the order), **MINOR**. (est.) = estimate.
UNCONFIRMED = nobody has measured it.

How I checked (no web search: the allowance is used up; data from R1, R5, R9, R12, the lid definition and recall):
- `review/cart_physics/cp_geom.py` builds the r3 cap M-C01, basket M-K01, nut, hub, nozzle ring and cord with
  `assembly.build`, probes them along lines (cap underside, roof, skirt bore and its lower edge, plug stops, basket
  ledge, bore and flange), builds my own mock of M-C10 from section 10.2 of the definition, measures clearances at three
  axial positions and the plenum's free area net of the spokes on the real cap. Output `cp_geom.out`, `cp_geom.json`.
- `review/cart_physics/cp_calc.py` recomputes every other number from first principles (my own formulas, not the
  definition's script): pressure (R5/R12 pack model, Wieghardt for the wire cloth, Davies for the carbon pad), the lip
  (the definition's model and a buckled-strip model, silicone's own expansion), thermal gaps by process tolerance,
  spoke and tab stresses (variable section), what holds the unit, leak and bypass flows, carbon life, temperatures.
  Output `cp_calc.out`, `cp_calc.json`. Both run in about 1 minute and a second.

Material data used: MJF PA12 48 MPa and 1,700 MPa at 20 C (HP data sheet, recalled); at 110 C about half the
strength, 24 MPa, and about 400 MPa (est.); expansion 80 to 150 ppm/K (est.; fits.py uses 100, the definition 110).
Aluminium 23.6 ppm/K. Silicone rubber about 300 ppm/K (handbook range 250 to 310, recalled). Silicone modulus from
Shore A by Gent's relation: 50A 2.5, 60A 3.6, 70A 5.5 MPa; the hardness of sheet BP-45 (McMaster 86465K21) is not
known (UNCONFIRMED). MJF tolerance +-0.3 mm to 100 mm, +-0.3 % above (R1 6.1).

## 1. Verdict in short

The geometry is right: every clearance and flow area I measured on the r3 parts matches the definition within 0.05 mm
and 0.01 cm2. The pleat-pack pressure model, the frame's thermal gaps and the long-term stresses check. Three things do
not: **the first-build carbon (five pad discs) is very probably far more resistant than the 8 Pa assumed** (BLOCKER),
**the silicone lip was given the nylon's thermal growth, not its own**, so hot it runs past the end of the cap's bore
(MAJOR), and **the cartridge does not lie on the basket's ledge in use**, so the tell-tale notch opens a path round the
grease mesh (MAJOR). Gas use is not treated (MAJOR). The fixes are small and listed with numbers.

## 2. The numbers

| # | Quantity | Definition says | Recomputed (method) | Limit | Verdict |
|---|---|---|---|---|---|
| 1 | Cap underside, roof, skirt bore (r3 model) | profile of lid def 4.5 | same within 0.05; roof z -21.0 at r 67.6 to 69.2, -21.4 outside; bore r 70.85; **its cylinder ends at z -26.80**, R0.2 to -27.0; stops z 5.75, r 29.6 to 35.25 (probed) | - | OK |
| 2 | Frame to cap / basket / nut / hub / nozzle ring / cord | 0.40 / 0.05 / 2.25 / 2.20 / 2.01 / 1.33 | 0.40 / 0.05 / 2.25 / 2.20 / 2.01 / 1.335; at the up stop 0.00 / 0.45 / - / - / 1.62 / 0.94 (mock solid) | 0 overlap | OK |
| 3 | Spokes to the cap | 1.00 (0.60 at up stop) | plenum part 1.0; smallest 0.53, the feet to the chimney bore (radial, the same at the up stop) | > 0 | OK |
| 4 | Tabs to the basket | 1.16 / 1.15 | 1.08 smallest (probed flange face z -36.38 to -36.46) | 1.0 | OK |
| 5 | Plenum entry outside the cup, net of spokes | 14.93 cm2 | 14.93 (r 33.3, real cap); r 38: 15.27; r 42: 16.33 | 14.73 (2 %) | OK |
| 6 | Carbon face; floor grid open; top grid open | 32.67; 27.3; 26.7 | 32.67; 27.26; 26.73 (analytic) | ruled -2.9 % | OK |
| 7 | Pack open face inside the potting | 130.7 cm2 | 130.7; the spokes also lie on 2.1 cm2 of clean fold tips (+0.4 % velocity, est.) | ruled -5.9 % | OK |
| 8 | Pack loss at Medium, Filtrete / Pleatex | 23.9 / 18.5 Pa | 24.1 / 18.7 (R5/R12 model, own code) | - | OK |
| 9 | Two 40-mesh closing discs, Medium / High | 12 / 16.9 Pa (linear in flow) | **23.0 / 40.8** (Wieghardt, Re 47 to 66; the lower disc sees only the grid's 27.3 cm2) | - | MINOR F7 |
| 10 | Five 3.2 mm carbon-pad discs at 1.56 m/s, Medium | 8 Pa (4 to 15) | **47 to 417, central about 150** (Davies, solidity 3 to 6.5 % from 210 g/m2, fibres 50 to 100 um; same law gives 17 Pa for a 1 in furnace pad at 1.5 m/s, sold at 20 to 30) | - | **BLOCKER F1** |
| 11 | Honeycomb dia 64 x 15.5, Medium | 12.2 Pa | 12.2 (R5's 15 Pa scaled by face and depth) | - | OK |
| 12 | First build (pads) total, Low / Medium / High | 34 / 44 / 63 Pa | **66-328 / 94-464 / 160-777** | r3 basis clean 60 / 76 / 109; filter-due 105 / 135 / 191 | **BLOCKER F1** |
| 13 | Product (Pleatex + honeycomb) total, Medium / High | 42.7 / 61.3 | 54 / 85 | 76 / 109 | OK |
| 14 | Lip normal force cold | 13 to 15 N (70A) | **6 to 47 N**: definition's model at 50A to 70A 6 to 14; buckled strip (pi^2 D / 4 L^2) 20 / 29 / 44 N at 50A / 60A / 70A | - | MAJOR F4 |
| 15 | Pull to seat or remove (lip drag) | 4 to 12 N | **2 to 47 N** (mu 0.3 greasy to 1.0 dry silicone on anodise) | two fingers on 2 mm tabs | MAJOR F4 |
| 16 | Lip hot interference, nominal / worst | 1.47 / 2.03 | **2.62 / 2.93** (silicone grows 300 ppm/K, not as the nylon) | lip on the bore | MAJOR F3 |
| 17 | Lip tip hot, against the end of the bore (z -26.80) | not checked | **0.53 below the end** (at the up stop, straight strip) | above | MAJOR F3 |
| 18 | Hoop compression at the lip's tip hot | not checked | 3.6 to 4.0 % (est.) against wrinkling at 1.9 to 5.7 % (plate strip, root hinged to clamped) | under | MAJOR F3 |
| 19 | Lip cold, narrowest side | 0.25 (ring oval, no offset) | **-0.05: no contact** when the ring also sits 0.5 off centre in the cup's gap (linear stack); +0.30 RSS | > 0 | MAJOR F3 |
| 20 | Lip ribs under the lip's push | 0.24 MPa | 0.5 MPa at 47 N; ribs 1.0 thick, 0.6 to 0.8 proud | 3 MPa; 10.15 "no cantilever under 2.0" | MINOR F12 |
| 21 | Air past the carbon, cup gap 0.5 | 0.2 to 1.4 % | the same with the honeycomb (12 Pa); **with pad discs cut dia 64 and a 150 Pa stack: 2 to 19 %** (gap 0.25 to 0.5) | small | MAJOR F2 |
| 22 | Flange to basket bore, hot worst | 0.16 | 0.16 (150 ppm/K, print large) | > 0 | OK |
| 23 | Tab corner to the ledge lip, hot worst | 0.19 | 0.20 | > 0 | OK |
| 24 | Cup to chimney bore, hot worst | 0.00 | -0.00 (touches at 150 ppm/K only; 0.11 at 110) | >= 0 | MINOR F10 |
| 25 | Up stop hot (ring top to roof) | 0.54 at the cup | 0.33 nominal, 0.03 with the ring printed 0.3 tall | > 0 | OK |
| 26 | Spokes, weight x 3 at 110 C | 1.1 MPa (30 g) | 1.3 MPa (40 g, honeycomb case; fixed-guided, real section, peak at the cup end) | 12 | OK |
| 27 | Spokes, long-term at 110 C; sag | -; 0.1 mm | 0.45 MPa; 0.09 mm elastic | 3 | OK |
| 28 | Spokes, 10 N / 20 N hand push on the cup (20 C) | 12.9 MPa | 11.4 / 22.8 MPa; **a fall of 0.13 m onto the cup reaches 48 MPa** (energy) | 48 at 20 C | MINOR F9 |
| 29 | Tabs, 10 N pinch at the tip x 3 | not checked | **13.8 MPa** at 2.0 thick; 8.8 at 2.5 | 12 | MINOR F8 |
| 30 | Tabs, 20 N pull x 3 | 1.1 MPa | 1.1 | 12 | OK |
| 31 | Basket off, lid upright | drag 4 to 12 N against 0.5 N | 2 to 47 N against 0.46 to 0.6 N: 3 to 100 times | > 1 | OK |
| 32 | Up-force on the cartridge in use | 0.49 N at High | 0.9 N Medium, 1.5 N High (first build, central pads); 0.45 N with the honeycomb | weight 0.46 N | lifts: F5 |
| 33 | Flange on the ledge in use | "lies on it"; bypass under 2 % (0.1 gap) | **at its up stop: 0.45 above the ledge (0.1 to 0.75)**; air past the grease mesh via the notch **5 % (0.4 to 14 %) at Medium** | - | MAJOR F5 |
| 34 | Lid dropped upright | not stated | basket + cartridge leave the cord above 21 to 47 g (36 to 74 N on 162 to 177 g) | - | note |
| 35 | Carbon: pad / honeycomb | 2.2 g, 3 h / 11 to 18 g, 20 h | **1.4 to 2.0 g, 1.9 h** (0.5 to 7) / 10.8 to 18 g, **16 h** (3.6 to 60); contact 9.9 ms at Medium (r3 13.4) | 20 h ruled | MINOR F11 |
| 36 | PA12 frame, induction / gas medium | 87 to 104 C | margin +6 K to 110 C (stress 0.45 MPa); **gas 160 to 166 C** (lid def 8, R9): over its 150 C for minutes | 110 / 150 | MAJOR F6 |
| 37 | Filtrete PP media / pad carrier, gas | not treated | PP melts about 160 to 165 C; polyester carrier 100 to 130 C | - | MAJOR F6 |
| 38 | Pleat wall at High, hot (ruling 10.29 item 9) | not checked | bows about 0.08 mm under 30 Pa (t 0.5, E 5 MPa hot, est.) against a 1.0 half-channel | stands | OK (est.), test in 4 |

## 3. Findings

**F1 BLOCKER. The five carbon-pad discs very probably block the air.** The definition takes 8 Pa (4 to 15) at
Medium for a 15.5 mm stack of 3.2 mm polyester carbon pad; the use file calls it "not known". The pad weighs 210 g/m2
(104 g on a 16 x 48 in sheet, 0.496 m2; R12's table says 300 to 350: an arithmetic slip). Five discs squeezed to 15.5 mm
are 3 to 6.5 % solid (40 to 60 % of the mass carbon, est.). Davies' law for fibrous beds (checked on a 1 in polyester
furnace pad at 1.5 m/s: 17 Pa against the 20 to 30 Pa such pads are sold at) gives **47 to 417 Pa at Medium, about 150
central** (fibres 100 to 50 um). The first build is then 94 to 464 Pa at Medium against the r3 basis of 76 clean and
135 at "filter due"; at High 160 to 777 against 191. The fan would not reach Medium or High; fumes leave at the rim.
And the top grid is bonded at making, so a wrong stack wastes all three cartridges. **Fix:** (a) first build: **one
pad disc (3.2 mm, about 9 to 85 Pa) on top of a printed spacer ring**, or the honeycomb as soon as the sample comes;
(b) bond the top grid of the first cartridge only after its flow is checked (the plug stops hold it within 0.8 mm);
(c) a check at home before closing any cup: a U-tube of 1 m of clear tube half filled with water against a ruler
(1 mm of water = 9.8 Pa) across the cup's stack, the cup on a vacuum cleaner's hose throttled until a 30 L bag fills in
6 s (5 L/s): **pass at 3 mm of water (30 Pa) or less**, which keeps the first build at the r3 clean basis.

**F2 MAJOR. Pad discs cut to dia 64 leave a gap round the carbon.** The design cuts them round the top grid M-C11 (dia
64.0) into a 64.5 bore; scissors add +-0.25 (est.). With a stack of 50 to 150 Pa, a 0.25 to 0.5 mm edge gap passes 1
to 19 % of the air beside the carbon (laminar slot, 15.5 long). The use file cuts them 2.4 larger and pushes them in.
**Fix:** pad discs **dia 66.0** (1.5 over the bore), pushed in flat; M-C11 is the template for the mesh discs and the
honeycomb only. The honeycomb's 0.25 gap stays harmless (0.2 to 0.8 %, the definition's number).

**F3 MAJOR. Hot, the lip runs off the end of the bore, and cold it can miss on one side.** The definition grows the
lip as the nylon (+0.52). A free silicone washer grows about 300 ppm/K: its tip radius goes from 71.8 to 73.6 at 104 C
while the hinge (nylon) goes only to 69.64 and the bore to 70.99. Its inner edge lifts off the groove bottom by 1.1
mm but the lip's own push (0.03 N/mm) seats it again (0.002 N/mm needed). The free lip is then 3.97 long, not 2.83:
interference **2.62 (2.93 worst) instead of 1.47 (2.03)**. In use the cartridge sits at its up stop (F5), the hinge at
z -23.6; the folded tip reaches **z -27.33, 0.53 below the end of the bore's cylinder (z -26.80, measured on the r3
cap)**: it slips round the skirt's R0.2 edge and loses its line of contact, or (hoop compression 3.6 to 4.0 % against
1.9 to 5.7 % for wrinkling, est.) goes wavy. Cold, the ring is centred only by the cup's 0.5 gap (the buckled lip pushes
about the same at any interference, so it does not centre): with the print small, the lip cut small, the ring oval 0.2
and 0.5 off centre, the narrow side is 0.05 short of the bore (RSS +0.30). **Fix:** raise the lip: **upper rib z -22.4
to -21.4, outer r 69.0** (its top joins the ring's up-stop face, 0.4 under the roof z -21.0; it clears the roof step at
r 69.2), groove z -23.3 to -22.4, **lower rib z -24.3 to -23.3, outer r 69.0**: hinge 1.9 under the ring top. With G11
as cut (dia 143.6) the hot tip is 0.17 above the bore's end; with **G11 outer dia 143.2** 0.38 above, cold nominal
interference 0.75. Test hot, not cold: the first cartridge in the cap with the basket on, **1 h at 110 C in the oven**,
then fitted to the lid and run on Low with incense smoke under the basket while warm; no smoke at the seam's side of the
lip (torch through the chimney with the upper lid off). If it fails: a lip of food-grade EPDM sheet (about 150 C,
about 160 ppm/K, est.; a new purchase line) halves the hot growth.

**F4 MAJOR. The pull may be four times the estimate, and the stated remedy works the wrong way.** A lip that has
folded behaves as a buckled strip: it pushes about the Euler load, pi^2 D / (4 L^2), whatever the interference: 20 / 29
/ 44 N all round at 50A / 60A / 70A, against the definition's 13 to 15 N (its own model at 70A). With mu 0.3 greasy to
1.0 dry silicone on anodise the pull is **2 to 47 N** (est.), on two 2 mm tabs. Section 10.5 item 1 says "if the pull is
too hard, trim the lip's outside by 0.5 to 1 mm": a shorter lip is stiffer in both models (x 1.4 to 1.5 for 0.5 mm), and
1.0 mm leaves a 1.8 mm lip in a 1.85 mm gap: no contact. **Fix:** name the sheet's hardness on the purchase line (50A to
60A); if the pull is too hard, **a thinner sheet** (0.5 mm at 60A: 7 N), never a shorter lip; if the lip does not hold,
cut it larger. The first-frame test (ruling 10.29 item 2) states the pass: two fingers on the tabs pull it out greasy
and dry; it stays in with the lid upright and the basket off.

**F5 MAJOR. In use the flange stands off the ledge, so the tell-tale notch is a path round the grease mesh.** The
definition's leak case assumes the flange "lies on the ledge, loaded by its weight". But the cartridge is pushed home to
its up stop when fitted (the basket's ledge can only push it further up), the lip (2 to 47 N) holds it there, and the
suction lifts it there anyway (0.9 to 1.5 N against 0.46 N with the pads; 0.45 N with the honeycomb). The flange then
stands **0.45 above the ledge (0.1 to 0.75 with the print)**. Air from the pan enters the notch, runs round the 1.15 x
4 annulus outside the flange and under it into the space below the pack, missing the slots and both mesh layers
(38 Pa at Medium, 70 at High: slots K 1.3 est., mesh by Wieghardt). Bypass **0.25 L/s, 5 % of Medium (0.4 to 14 %)**,
6 % of High (0.5 to 18 %). It loads the pack with grease and goes round the flame trap (gaps under 1 mm still quench, est.).
This proves ruling 10.29 item 7 has a cost the definition did not count. **Fix:** delete the notch (the hands review F4
also finds it reads as a fault); the cook's check is the cream pleated disc seen in the upturned lid before the basket
goes on, plus the guide's line. If the lead keeps a tell-tale, it must not open the space outside the flange.

**F6 MAJOR. Gas is not treated.** Brief 10.8 builds P1 to survive gas; the lid definition (section 8, R9) gives 160 to
166 C at the cartridge on a medium flame, and 10.12 removed every sensor that would protect it. At that temperature the
Filtrete polypropylene melts (about 160 to 165 C, recalled), the PA12 frame is past its "150 C for minutes", the pad's
polyester carrier is past 100 to 130 C. **Fix (lead to rule):** the guide's first page and the cook's page: "the
first-build cartridges are for induction and electric hobs only; no gas runs with them". A gas run only with the product
media after an oven gate at **160 C for 24 h** (not 120 C) and with the honeycomb carbon.

**F7 MINOR. The closing discs cost twice the figure at Medium and 2.4 times at High.** Wieghardt's screen law (40 mesh,
0.25 wire, 37 % open, Re 37 to 66) gives 9.8 Pa for one disc at Medium, 13.2 for the one on the floor grid (27.3 cm2
open), 23.0 for both; at High 40.8, not 16.9 (the definition scales them with flow, not flow^1.7). Product totals stay
under the r3 basis (54 / 85 against 76 / 109). **Fix:** correct table 7.2.

**F8 MINOR. The finger tabs, pinched, exceed 12 MPa by the rule's letter.** A 10 N sideways pinch at the tip (lever 4.3)
on a 2.0 x 14 root gives 4.6 MPa, 13.8 with the shock factor. **Fix:** tabs **2.5 thick, r 67.0 to 69.5** (inward, over
the potting band, which carries no air): 8.8 MPa; the clearances to the ledge and basket do not change.

**F9 MINOR. The spokes are weak against hands and a fall; agree with the hands review F3.** Peak stress is at the cup
end (fixed-guided, real section): 3.4 MPa per N on one spoke. 10 N on the cup gives 11.4 MPa, 20 N 22.8 MPa (20 C,
break 48); a cartridge that falls 0.13 m onto its cup stores enough energy to reach 48 MPa (0.046 J). **Fix:** lower the
spokes' underside from r 33.25 to r 45 to **z -20.25** (0.75 above the fold tips) instead of rising to -18.75: section
height 4.0 to 5.5 at the cup, stress x 0.53; plenum entry outside the cup 14.93 to 14.84 cm2 (-1.3 % on r3, inside 2 %);
keep the feet inside the bore as they are (the inside entry stays 14.45); R0.5 at the step. While potting, stand the
frame on its ring (a 25 mm tall tin of dia 120 to 140), not on its cup.

**F10 MINOR. The cup touches the chimney hot only at 150 ppm/K with the print large.** No harm (it frees when cool).
Accept, or make the cup's outside dia 66.3 (carbon face -0.6 %).

**F11 MINOR. Life numbers.** Honeycomb dia 64 x 15.5 holds 10.8 to 18 g of carbon: central **16 h** (3.6 to 60), below
the ruled 20 h first value; the pad stack 1.4 to 2.0 g: central **1.9 h** (0.5 to 7), not 3 h. Contact time 9.9 ms at
Medium against 13.4 in r3: single-pass capture is lower too (UNCONFIRMED). **Fix:** write 16 h (central) and 2 h in the
definitions, keep 20 h in firmware as ruled; correct R12's 300 to 350 g/m2 to 210.

**F12 MINOR. The lip ribs are 1.0 thick and carry the lip.** Stress 0.5 MPa at 47 N, far under 3 MPa, but 10.15 says
no load-carrying nylon cantilever under 2.0. They are stubs (0.6 to 0.8 proud on 1.0). **Lead to rule** them outside the
rule as stubs; making them 2.0 costs 2 mm of the bore that F3 needs.

## 4. The lead's notes C3 and C4, and ruling 10.29 item 9

- **C3, one unit with its carbon:** yes, the carbon is closed in at making and the grid is bonded, so it cannot be left
  out. Both carbons fit the same cup if the pad discs are cut oversize (F2) and the stack passes F1's check.
- **C4, the cook's hands:** the tabs are the right grip (F8: 2.5 thick). The pull is 2 to 47 N (F4), which the first
  frame must show. Dust: in the upturned lid the cup's clean face points down into the chimney; grains under 0.39 mm can
  pass the 40-mesh into the chimney and the fan, never toward the food. The use file's shake check (3.9) covers it.
- **Item 9, pleats under High when hot:** a pleat wall between two folds (span 10.1, t 0.5, E about 5 MPa at 104 C,
  est.) bows about 0.08 mm under the 30 Pa across the media at High, against a 1.0 mm half-channel: the pleats stand
  (est.). What no number shows is whether soft PP folds lean between the two bead lines over 20 h hot. Add to the oven
  check of the use file (3.2): the pleated sample with a card of 150 cm2 and 46 g on its tips (30 Pa) for the hour at
  110 C; pass: pitch even, no fold lying down.

## 5. What I could not check, and why

- The pad's real structure (fibre size, carbon share): it sets F1 by a factor of ten. Only the U-tube check settles it.
- The hardness of BP-45 and the silicone's expansion: no data sheet in the repository (recalled ranges used).
- The lip's force and wrinkling: plate and buckled-strip estimates, no finite elements; the hot test settles them.
- MJF PA12's expansion and hot modulus: no figure in R1 (80 to 150 ppm/K, 400 MPa at 110 C used, est.).
- Loss coefficient of the basket's slots (1.3, est.), so F5's bypass is +-50 % (est.).
- Temperatures: induction 87 to 104 C and gas 160 to 166 C are the earlier studies' estimates, not measurements.
- Drop: the deceleration of a lid on a floor is not known; I give the threshold (21 to 47 g) only.

## 6. Files

`proto/docs/r4/review/cart_physics/`: `cp_geom.py` (r3 parts probed, mock frame, plenum areas; `cp_geom.out`,
`cp_geom.json`), `cp_calc.py` (sections A to H and C2; `cp_calc.out`, `cp_calc.json`).
