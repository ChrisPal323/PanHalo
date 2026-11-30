# Round r4: the replacement filter cartridge. Design definition of the part (30 November 2026)

**Status: Revision B, closed.** This revision settles every finding of the three reviews (`R4_cart_review.md`,
`R4_cart_review_physics.md`, `R4_cart_review_hands.md`) and the lead's rulings 10.23, 10.24, 10.25 and 10.29. The
decision on each finding, with its numbers or its proof, is in `R4_cart_closing.md`. The model engineer builds from
this file; nothing here has been built.

**What changed from Revision A (first issue), in short:**
1. **Lip seal G11:** cut smaller (inside dia 134.0, outside dia 140.5) and **stretched 2 % onto its groove**; the lip
   group sits 0.3 higher (hinge z -23.7). Hot, the tip now stays on the cap's straight bore (Rev A ran 1.1 mm past its
   end); it cannot roll out of its groove or wrinkle. Wiped with a drop of cooking oil before fitting.
2. **The tell-tale is deleted:** no notch in the basket, no grey rim on the flange. The basket stays exactly r3. The
   cook's check is the cream filter seen every time the basket is off. The notch read as a fault, told little at the
   cook's angle of view, and opened a path round the grease mesh (5 % of the air).
3. **Carbon:** P1's carbon is the **honeycomb disc dia 64 x 15.5** (sample, ordered the same day). Five pad discs are
   dropped: their resistance is not known within a factor of ten and could starve the fan. Until the honeycomb is in,
   a cartridge gets **one pad disc** (dia 65.5), which keeps the airflow safe in every case.
4. **Spokes stronger:** 5.5 deep at the cup (was 4.0) and 8.0 wide at the ring (was 5.0). A 10 N push on the cup gives
   6.8 MPa (was 11.4 to 12.9).
5. **Tabs:** 2.5 thick (was 2.0), with a **hook lip** at the free end for a fingernail; no grip ridges.
6. **Pack:** 45 pleats (44 left a 1 mm crescent without media), notches 9 x 3 for wider webs, **pitch beads on both
   faces** (the clean face had none).
7. **Cup:** a 0.6 x 45 degree chamfer on its outer top edge, so that it finds the chimney.
8. **Gas:** P1's cartridges are for induction and electric hobs only (section 8.4).
9. One cartridge in both files: `R4_cartridge_use.md` Revision B follows this file.

What this file is: the definition of the cartridge as a part (the printed frame M-C10, its top grid M-C11, its lip
G11, the pack and the carbon in it), with numbers and the check behind each number. How the cartridge is made,
changed and cleaned, its life and the product version are in `R4_cartridge_use.md` (Revision B, same day).

Frame of reference: r from the lid's axis, z up, mm. z = 0 is the glass's outer surface at r 46. Every height is for
the cap locked on the nut, 3.0 mm glass. Angles are the frame's own; the cartridge fits at any angle.

How the numbers were checked:
- `proto/docs/r4/lid/cart_mockup.py` builds the Rev B frame in CadQuery and puts it into the r3 cap, nut, hub, glass,
  nozzle ring and basket (the r3 modules, unchanged). It prints every clearance, overlap, flow area and the mass
  (`cart_mockup.out`, `cart_numbers.json`) and draws the section `cart_section_2d.png`. Marked [mock-up].
- `proto/docs/r4/lid/cart_calc.py` holds the hand calculations: lip seal, leaks, thermal growth, pressure loss,
  strength, carbon life, bead positions (`cart_calc.out`, `cart_calc.json`). Marked [calc]. The cloth and pad formulas
  are the physics review's, coded again.
- `proto/docs/r4/lid/cart_pictures.py` renders the finished cartridge in its ordered colours (`cart_B_*.png`).
- Elastic data of silicone and hot nylon, friction and every force are estimates: (est.).

![section](lid/cart_section_2d.png)

## 1. In plain words

- The cartridge is **one unit shaped like a top hat**. The brim is a ring with the pleated filter in it. The crown is a
  cup that holds the carbon and goes up into the cap's chimney. Three spokes join the two. The frame is one printed
  nylon part (M-C10, 15 g). A small printed grid (M-C11) closes the cup.
- **Changing it:** lay the lid upside down, pull the basket off, hook a fingernail under each of the **two tabs** and
  lift straight up with both hands. Drop the new one in, cup first, at any angle; push the flange down with flat
  fingers. Push the basket on. No tool, no sealant.
- **The cap M-C01 and the basket M-K01 do not change at all.** The aluminium frame M-C04, the band G7 and the carbon
  wrap G8 of r3 are deleted.
- **Five things differ from the lead's baseline, each because a calculation forced it:**
  1. **The pack is dia 134, not 138.** Printed nylon grows about 0.5 mm in radius more than the aluminium cap between
     20 and 104 C. The baseline ring would jam hot. So the ring is 2 mm smaller and the seal is a **soft silicone lip**
     that bends (ruling 10.29 items 1 and 2).
  2. **The cup has no soft seal.** The gap round it is 0.5 mm wide and 18.7 mm long; hot it is 0.26 mm. Hot, 0.5 % of
     the air slips past the carbon there (cold, for the first minutes: 3.8 %). This air has passed the pleat pack.
  3. **The carbon is dia 64 x 15.5 mm, not 66 x 20.** The cup must sit between the chimney's mouth and the three plug
     stops. That is 25 % less carbon than the r3 plug.
  4. **The handle is two hook tabs on the dirty side, not the spokes.** In the upturned lid the spokes are behind the
     pack. There are no comb bars: spokes above and bars below would trap the pack.
  5. **No tell-tale and no key.** The shape lets it in one way up and at every angle; the cook sees the cream filter.
- **What holds it:** the basket's ledge carries it. With the basket off, the lip's grip (7 N oiled at the least, est.)
  holds its 0.5 N of weight. Two fingernails pull it out.
- **Pressure loss** of pack, carbon and the two closing cloths: 59 Pa at Medium with the honeycomb (P1) and 54 Pa for
  the product, against 76 Pa in the r3 basis. The fan has margin.

## 2. The frame M-C10: one printed part

Process: JLC3DP MJF PA12, **natural grey, not dyed** (ruling 10.29 item 10: it keeps dye away from the food side; if the
order form offers only black, black is accepted now that no tell-tale depends on the colour). MJF rules used (R1
section 6.1): wall 1.0 or more, static gap 0.2 to 0.4 per side, accuracy +-0.3 mm to 100 mm and +-0.3 % above (so
+-0.21 on the ring's radius, +-0.15 on the cup's), no closed cavity, sharpest edge R0.3 to 0.5.

### 2.1 Every element

| Element | Size (r, z) | Wall or section | Why this size |
|---|---|---|---|
| Ring wall | r 67.2 to 68.4, z -31.0 to -21.4 | 1.2 | Its top face is the up stop, 0.40 under the cap's inner roof (z -21.0). Moved 2.0 inside the baseline for the nylon's growth (section 8.2) |
| Flange | r 68.4 to 72.5, z -31.0 to -29.5 | 1.5 thick | Lies on the basket's ledge (top z -31.05, inner radius 71.0): 1.5 of overlap. **No rim on it** (Rev A's tell-tale rim deleted): the slot under the skirt's end is 2.5 high again, a second grip for a fingernail |
| Upper rib | r 68.4 to 69.0, z -22.8 to -21.8 | 1.0 thick, 0.6 proud | Holds the lip's inner edge from above when the cartridge is pulled out. Its top stays **0.4 under the ring's top**: hot, the rib grows past the roof's step (r 69.2) and must then meet the outer roof (z -21.4) no earlier than the ring meets the inner roof [calc C] |
| Lip groove | z -23.7 to -22.8, bottom r 68.4 | 0.9 wide | For the 0.8 sheet (0.70 to 0.90 measured in r2, 0.98 at the most) |
| Lower rib | r 68.4 to 69.0, z -24.7 to -23.7 | 1.0 thick, 0.6 proud, outer top edge R0.4 | The lip folds down over its outer top corner (the hinge, z -23.7) |
| Two potting beads | on the ring's bore, 0.6 high, z -29.6 to -28.4 and z -24.2 to -23.0 | 45 degree flanks | They key the potting ring to the wall (the silicone's bond to nylon is UNCONFIRMED). 0.6 so that MJF prints them as a real bump. The pack's cut edge passes 0.4 over each crest; the cut fold ends are soft media and bend aside |
| Three webs (the spokes' roots) | **8.0 wide**, r 64.5 to 67.25, z -31.0 to -21.0 (to -21.4 outside r 66.6), at 0, 120, 240 degrees | 8.0 x 2.75 | They stand inside the potting ring (no air passes there). The pack gets three notches 9 x 3 for them |
| Three spokes | 2.0 wide from the cup to r 50, widening to **8.0** at r 64.5, 8.0 to r 66.6. Underside: on the fold tips z -21.0 from r 66.6 to r 45, then a step (R0.5) to **z -20.25** from r 45 to the cup (r 33.25). Top 1.0 under the cap: (66.6, -19.08), (42.0, -15.7), (38.0, -15.5), (35.25, -14.75), (33.25, -14.75) | **2.0 x 5.5 at the cup**; 8.0 x 2.2 at the web | Rev A was 2.0 x 4.0 and 5.0 x 2.2. Section 8.1: a 10 N push on the cup gives 6.8 MPa (Rev A 11.4), a 30 N thumb 20.5 MPa (Rev A 34) |
| Spoke feet in the chimney's mouth | each spoke runs on under the cup's floor to r 29.5; underside from (33.25, -18.75) to (29.5, -13.75), top z -13.75 | 2.0 wide | As Rev A: deeper feet would cut the entry inside the cup below the ruled 4 % |
| Cup wall | r 32.25 to 33.25, z -13.75 to 4.95; **outer top edge chamfer 0.6 x 45 degrees** | 1.0 | 0.5 from the chimney's bore (0.26 hot). The chamfer and the gap give a lead-in of 1.1 a side, which the eye can hit |
| Floor grid | z -13.75 to -12.75. Hub dia 8, rings r 10.0 to 11.2 and r 21.0 to 22.2, three bars 2.0 wide (the spokes carried through) and three bars 1.2 wide at 60, 180, 300 degrees | 1.0 thick | Open area 27.3 cm2 [mock-up], against 14.5 cm2 at the entry |
| Three notches in the cup's top edge | 5.6 wide x 1.2 deep, at 60, 180, 300 degrees | | Seats of the top grid's tabs |
| Two finger tabs | **r 67.0 to 69.5 (2.5 thick)**, 14.0 long, z -35.3 to -31.0 (4.3 proud of the flange face), at 90 and 270 degrees. **Hook lip** at the free end: r 65.5 to 67.0, z -35.3 to -33.3 (2.0 thick, 1.5 proud, inward, over the potting band). No grip ridges | 2.5; hook 2.0; roots R0.5 | A fingernail goes into the 2.3 mm slot between the hook and the pack's face and pulls against an edge, not by friction (section 3) |
| Root radii | R0.5 at every loaded corner: webs, spokes (both ends and the step at r 45), the spoke's foot at the cup, tabs, hook lips | | Brief 10.15 |

Mass 15.2 g [mock-up, at 1.01 g/cm3, without fillets]. One solid, valid. Smallest wall 1.0 (cup wall, floor grid,
ribs). No closed cavity.

Pictures of the finished cartridge in its ordered colours (pack, potting, beads, lip, carbon; looked at):
`lid/cart_B_dirty_side.png` (the side the cook sees), `lid/cart_B_clean_side.png` (spokes and cup),
`lid/cart_B_upturned_basket_off.png` (in the upturned lid, basket off). The bare frame: `lid/cart_frame_top.png`,
`lid/cart_frame_below.png`.

![finished cartridge, dirty side](lid/cart_B_dirty_side.png)

![finished cartridge, clean side](lid/cart_B_clean_side.png)

**Top grid M-C11** (second printed part, same process, 0.74 g): a flat grid 1.2 thick, z 3.75 to 4.95. Outer ring
r 30.4 to 32.0 (**outside dia 64.0: it is also the cutting template for the closing cloth discs**), ring r 15.0 to
16.2, hub dia 8, three bars 1.5 wide, three tabs 5.0 wide reaching r 33.0 at 60, 180, 300 degrees. Open area 26.7 cm2
[mock-up]. It drops into the three notches and is fixed with **three dabs of DOWSIL 748** when the cartridge is made
(not at a change). The cap's three plug stops stand 0.8 above it and back it up in the lid. The dabs can be cut with
a knife: that is how the founder changes a first-build cartridge's carbon to the honeycomb (section 6.2).

### 2.2 Clearances to the r3 parts [mock-up]

| Between | Clearance (mm) | Note |
|---|---|---|
| Frame and cap M-C01, smallest anywhere | 0.40 | The up stop of the next row. No overlap |
| Ring top (z -21.4) to the cap's inner roof (z -21.0) | 0.40 | **The up stop** (section 3); 0.33 hot |
| Upper rib top (z -21.8) to the outer roof (z -21.4) | 0.40 (0.35 resting on the ledge, counted from the flange's 0.05) | The same as the up stop: the rib never becomes the stop |
| Ribs to the skirt bore r 70.85 | 1.85 | 1.35 hot, 0.91 worst (section 8.2): room for the 0.8 lip at its hinge |
| Ring wall to the skirt bore | 2.45 | |
| Flange top to the skirt's bottom face z -27.0 | 2.50 | The fingernail slot (Rev A: 0.50 under the rim) |
| Flange to the basket's bore r 73.65 | 1.15 | 0.62 hot, 0.16 worst |
| Flange underside to the ledge top | 0.05 | As r3: it lies on the ledge |
| Flange overlap on the ledge | 1.50 | 1.3 at the worst print |
| Finger tab corner to the ledge's inner edge r 71.0 | 1.15 | 0.64 hot, 0.20 worst |
| Finger tab; hook lip to the basket | 1.06; 0.99 | The basket's inner face is at z -36.30 at r 65.5, -36.46 at r 69.5 |
| Spokes to the cap's underside | 1.00 | 0.60 against the up stop. The feet are 0.50 from the chimney's bore, as the cup |
| Cup to the chimney bore r 33.75 | 0.50 | 0.26 hot, 0.00 worst (touches only at 150 ppm/K with the print large; it frees when cool) |
| Cup top (z 4.95) to the plug stops (z 5.75) | 0.80 | Larger than the up stop: the cup never reaches the stops first |
| Frame to the clamp nut, hub, nozzle ring, cord S5 | 2.25, 2.20, 2.01, 2.71 | (Rev A 1.33 to the cord: the flange rim is gone) |
| Frame to the basket's mesh BP-28; to the glass | 14.0; 7.9 | |

The lip G11 overlaps the skirt bore by 0.75 mm in radius as fitted: that is its squeeze, not a clash (section 4).

## 3. What sets the height and what holds the cartridge

- **Down:** the flange lies on the basket's ledge (r 71.0 to 72.5). The basket hangs on the cap by its cord and beads
  as in r3 (36 to 74 N to pull off).
- **Up:** the ring's top face (z -21.4) meets the cap's inner roof (z -21.0, band r 67.6 to 68.4) after 0.40 mm. The
  cartridge floats 0.1 to 0.75 mm along the axis with the print's +-0.3. The basket always reaches its click. The seal
  is radial, so the float does not matter to it, except for the lip tip's height (section 4.1 counts the lowest
  position).
- **The cup and the spokes carry no stop.** The cup top has 0.80 to the plug stops, twice the ring's 0.40.
- **Why not hard against the cap as in r3:** a printed ring clamped hard would have to be right within +-0.05. It is
  +-0.3.
- **Basket off, lid the right way up:** the lip's grip holds it: 7 to 50 N of drag (est.: sheet 50A oiled to 70A dry)
  against 0.5 to 0.6 N of weight. **Basket off, lid upside down** (the normal way to change it): gravity keeps it in.
- **Lifting out:** a fingernail under each tab's hook lip, one hand each side, and pull both straight up together.
  The pull is the lip's drag, 7 to 50 N (est.), over the first 3 mm. The hook takes it on an edge, not by friction.
  Then the cup slides out of its 0.5 mm gap. **Pulled by one tab, the cup wedges** (drawer rule: it jams when the pull
  acts more than L / 2 mu = 12 to 31 mm off the axis; a tab is 68 mm off). So: both tabs, together.
- **Pushing home:** drop it in, cup first. The cup's chamfer and gap give 1.1 mm of lead-in a side. Then push the
  flange down with flat fingers all round until it stops, or let the basket push it home. **Never press the middle**:
  that loads the pack, not the ring.
- **Carbon dust and fluff (lead's note C4):** the cartridge comes out level, dirty face up. The carbon is closed in the
  cup on both faces and all round; its open end points down into the chimney, so a loose grain falls toward the fan,
  never toward the food. The pack's clean face looks down into the cap.

## 4. Seals

### 4.1 Outer seal: the lip washer G11 on the skirt bore

Why a seal is needed at all: with no working seal, 0.67 L/s would pass the pack at Medium (13 % of the flow) [calc B].

**G11: a flat ring cut from the 0.8 mm silicone sheet (purchase line 10): inside dia 134.0, outside dia 140.5.** It is
stretched over the upper rib (3.0 % while it passes) into the groove, where it sits **stretched 2.1 %** on the groove
bottom (r 68.4). No adhesive. As fitted, its outer edge stands at r 71.6. In the bore (r 70.85) its outer 2.6 mm
fold down over the lower rib's corner like a wiper, toward the dirty side, so the suction presses it onto the bore.
Before fitting, the founder wipes the lip with a drop of cooking oil (lowers the drag; section 3).

Why stretched: first, it holds the washer in its groove when the cartridge is pulled out (Rev A's washer sat
without stretch and could roll out). Second, heat: silicone grows about 300 ppm/K, the nylon 110, the aluminium 24. A
loose washer grows from its centre, and hot its tip runs 1.8 mm further out; a stretched washer stays on its groove
(0.5 % of stretch is left at 104 C) and only its 3 mm width grows. That halves the hot growth of the lip. Third, the
folded tip is in slight tension (+0.4 %), so it cannot wrinkle (Rev A: 2 to 4 % compression).

The lip modelled as a rigid flap of the sheet's thickness, hinged at the lower rib's corner, its outer top corner on
the bore; its lowest point is compared with the end of the bore's straight part (z -26.80, measured on the r3 cap by
both reviews). Frame resting on the ledge (its lowest position) unless stated [calc A]:

| Case | Interference (mm) | Fold | Tip to the bore's end |
|---|---|---|---|
| Cold, nominal | 0.77 | 64 deg | +0.74 (at the up stop +1.14) |
| Cold, worst narrow side: print small, cut 0.3 narrow, ring 0.2 oval, sheet 0.70 | 0.06 | 38 deg | touches |
| Cold, the same as root-sum-square | 0.35 | 58 deg | +1.23 |
| Cold, worst wide side | 1.47 | 81 deg | +0.23 |
| **Hot 104 C, nominal** | 1.37 | 78 deg | **+0.44** (at the up stop +0.84) |
| Hot, PA12 at 150 ppm/K | 1.59 | 83 deg | +0.41 |
| Hot, root-sum-square of print, cut, oval, ribs 0.3 low | 1.79 | 82 deg | -0.16 |
| Hot, everything at its worst at once, sheet 0.98 | 2.30 | 90 deg | -0.21 |
| *Rev A, hot nominal, for comparison* | *2.62* | | *-1.13* |

- The lip touches in every case. A frame off centre in the cup's 0.5 gap does not count against contact: where the
  lip would lose contact it pushes nothing, so the lip on the other side pushes the frame back until it touches all
  round (friction on the ledge is about 0.15 N against a lip push of about 1 N over a sector, est.).
- In the two stacked hot cases the tip reaches 0.16 to 0.21 below the straight part, which is inside the bore's lower
  edge round (R0.2, z -26.80 to -27.00). The lip then lies on that edge: still a line of contact all round, pressed by
  its own bending and by the suction. The hot seal test (use file 3.11) is the proof.
- **Force** (a lip bent through a large angle pushes about pi^2 D / 4 L^2 per mm, physics review F4): 23 / 33 / 50 N
  all round for sheet hardness 50A / 60A / 70A. Drag 7 N (50A, oiled, mu 0.3) to 50 N (70A, dry, mu 1.0) (est.). The
  hardness of the sheet on purchase line 10 is not known: UNCONFIRMED; the founder reads it on the page (50A to 60A
  wanted).
- **If the pull is too hard:** oil the lip; if still too hard, cut the next lip from a softer or thinner sheet. **Never
  trim the lip shorter**: a shorter lip is stiffer, and 1 mm shorter loses contact (physics review F4).
- If it does not hold the cartridge with the basket off: cut the next lip's outside 0.5 larger (dia 141.0).

Leak path: the lip is one line of contact. Air from the dirty side must first pass the flange lying on the ledge, then
the lip. With the basket's notch deleted, the room outside the flange is closed by the cord S5 as in r3: no path round
the grease mesh.

### 4.2 The cup in the chimney: a long narrow gap, no soft part

Gap 0.50 cold (0.26 at 104 C), 18.7 mm long, dia 67.5. Pressure across the carbon and its two cloths 35 Pa at Medium
(honeycomb) [calc B]:

| Gap | Flow past the carbon | Share of Medium |
|---|---|---|
| 0.26 (hot: in use) | 0.027 L/s | 0.5 % |
| 0.50 (cold: the first minutes) | 0.19 L/s | 3.8 % |

The lip centres the ring in the bore, so the cup is centred within the print's own error (est. 0.2), not the full
0.5. This air has passed the pleat pack; it only misses the carbon. Ruling 10.29 item 3 (no soft seal on the cup)
stands: a band cannot sit in a gap that closes to 0.0 hot.

### 4.3 No sealant at a change

The pack's potting, the top grid's three dabs and the four pitch beads (section 6) are made once, when the cartridge is
made. The lip is dry but for a drop of oil. Nothing is applied at a change.

## 5. One way only, and "cannot be left out unnoticed"

### 5.1 One way only

The shape is the key. The cup (dia 66.5, standing 26 mm proud of the ring's top) fits only into the chimney. Upside
down the cartridge does not go in at all: its flange (dia 145.0) is larger than the skirt's bore (dia 141.7). It sits
on the skirt's end with the cup pointing at the cook, and the basket cannot be put on. **Every angle is right:** ring,
lip, flange and cup are round, and the spokes touch nothing (the general review swept 12 angles: no overlap). No
angular key (ruling 10.29 item 6).

### 5.2 Cannot be fitted without its carbon (lead's note C3)

Pack and carbon are one unit. The carbon is closed into the cup when the cartridge is made, and the top grid is
bonded with three dabs. The cook cannot take the carbon out or leave it out. Both carbons fit the same cup: the
honeycomb disc dia 64.0 x 15.5, or (first build, until the honeycomb is in) one pad disc dia 65.5 x 3.2 pressed onto
the lower cloth disc, the rest of the cup left empty (section 6.2).

### 5.3 Cannot be left out unnoticed

**Rev B has no tell-tale.** Rev A's notch in the basket and grey rim on the flange are deleted (reviews: hands F4,
physics F5, general F12). Reasons: the notch was a cut in a finished metal part, seen from outside through the glass
with the red cord in it; at the cook's angle of view (45 to 70 degrees into an upturned lid) the grey band showed 0.4 mm
or nothing; and, with the cartridge at its up stop, it let 5 % of the air (0.4 to 14 %) bypass the grease mesh.

**What the cook sees instead, every time:** the basket comes off after every cook for washing (cleaning, use file
section 6). With a cartridge in, the upturned lid shows a cream pleated disc 134 mm across with two tabs; without one,
a black cap and a 67 mm hole. The guide's step reads: "basket off: you see the cream filter. Never put the basket back
over a black hole." What the cook feels: nothing different; this is said plainly.

Recorded for the product (ruling 10.29 item 7): a true interlock on a moulded cap; and for the firmware job, as an idea
to test only: the fan runs measurably faster at a fixed drive without the cartridge's 59 Pa.

## 6. The pleat pack and the carbon

### 6.1 The pack BP-05

| | r3 | r4 Rev B |
|---|---|---|
| Disc | dia 138 x 10 | **dia 134 x 10** (r 67.0, z -31.0 to -21.0) |
| Pleats | 46 at 3.0 pitch | **45 at 3.0 pitch** (44 left a crescent 23 x 1.0 without media at the two sides) |
| Strip | 150 x 940 mm | **150 x 920 mm** (the 940 strips of the use file's cutting plan, trimmed) |
| Folds | | **parallel to the 0 degree spoke** (set by the disc guide's tongues) |
| Edge notches | | **three, 9 wide x 3 deep, at 0, 120, 240 degrees** (the webs, 8.0 wide); cut with the disc in one pass round guide M-X01 |
| Potting ring | at the edge | r 64.5 to 67.2 (2.5 into the pack), full depth, keyed by the ring's two beads and the three webs |
| Open face inside the potting | 138.9 cm2 | 130.7 cm2 (-5.9 %, ruled 10.29 item 1) [mock-up] |
| Media, open | 936 cm2 | 881 cm2; gross 951 cm2 |
| Held in pitch by | comb bars of the frame | **four beads of DOWSIL 748 across the folds**: two on the dirty face at x = +-30 (2.5 wide, 1.0 high, laid through two slots of the holding comb M-X02c); two on the clean face at **x = +-13** (2.0 wide, 1.0 high at most, laid along a ruler while the strip is still in the female comb). And the potting at both ends of every fold |

- The pack goes in **from the flange side** until its clean fold tips touch the spokes' undersides (z -21.0). The
  spokes are on the downstream side: the air pushes the pack against them.
- The clean-face beads at x = +-13 cross only the spokes' feet under the cup's floor, with 5.95 mm of room. At
  x = +-15 they would touch the deeper spokes (-0.25), so +-13 is fixed [calc G]. Free spans of a clean fold tip:
  54, 26 and 54 mm.
- Why beads on both faces: with beads on the dirty face only, each wall is held at one fold. In the middle of the pack
  the walls of a clean channel lean on each other and stand (physics review: 0.08 mm of bow at High hot); near the
  edges and where the pitch is uneven, soft polypropylene can lean over 20 hot hours (general review: 0.10 to 1.04 mm,
  est.). Two short beads cost about 3 % of the clean mouths' length (est. +0.3 Pa) and remove the doubt. The oven
  check with a load (use file 3.2) tests it.
- Media, first build: Filtrete MPR 1900 strip (brief 10.24 item 1). Product grade: Fibertex Pleatex E-Flow 100S35NP0,
  0.6 mm (item 2). A fold of 0.6 media is 1.2 thick at 3.0 pitch: it fits.
- Face velocity at Medium: 5.8 cm/s (r3: 5.4) [calc D].
- The clean-face potting fillet may stand up to 1.0 proud of the fold tops: the cap's underside is 2.9 mm above the
  pack at r 67 and 3.2 at r 64.5 (hands review F17).

### 6.2 The carbon in the cup BP-06

- Cup bore dia 64.5. Clear height between the floor grid and the top grid: **16.5 mm** (z -12.75 to 3.75).
- Stack: closing cloth disc, carbon, closing cloth disc. Two 40-mesh stainless discs of 0.5 mm, dia 64.0 (cut round
  M-C11): the carbon has **15.5 mm**.
- **P1's carbon: the honeycomb disc, mineral-bonded, dia 64.0 x 15.5 (-0.3 / +0)**, ordered cut to size from the
  maker (KLC International sample, sent the same day as the order; brief 10.24 item 3 as amended by 10.29 item 4: no
  sanding at home). Carbon **10.8 to 18 g**; its edge gap (0.25 x 15.5) passes 0.2 % of Medium: no edge seal. The
  sample request asks for 15.5, not 16 (10.29 item 4 named 16 with scrims of 0.2; P1 uses the 0.5 cloth already in
  hand).
- **Fallback, only until the honeycomb is in: one pad disc** of the polyester carbon pad (3.2 mm), cut **dia 65.5**
  (draw round M-C11 and cut 0.75 outside the line), pushed flat onto the lower cloth disc: it squeezes into the 64.5
  bore and leaves no edge gap; its own friction holds it there. The top cloth disc goes under the top grid; the 12.3
  mm between them stay empty. **Not five discs** (Rev A): the pad's resistance is not known within a factor of ten
  (47 to 417 Pa for five discs at Medium, physics review F1), and a full stack could starve the fan (section 7.2). One
  disc holds only 0.3 to 0.4 g of carbon: it catches smell for well under an hour of frying (est.). The first-build
  cartridge is for fit, airflow, grease and heat; the smell test waits for the honeycomb.
- **Swapping the carbon** (founder only, on an unused cartridge): cut the three dabs with a knife, lift the top grid,
  take out the cloth and the pad, put in the honeycomb between the two cloths, three new dabs, 24 h.
- Why not 20 mm: the cup's floor is at the chimney's mouth (z -13.75). Every millimetre lower takes 14 % from the
  plenum's entry. The cup's top is 0.8 under the plug stops (z 5.75). Floor grid 1.0 and top grid 1.2 are the print's
  minimum.

## 7. Flow and pressure

### 7.1 Flow areas against the lid definition, section 6

| Section | r3 (cm2) | r4 Rev B (cm2) | Difference | Verdict |
|---|---|---|---|---|
| Basket cone, mesh face, dirty plenum over the dish and over the flange | 12.89, 25.98, 28.34, 14.61 | the same | 0 | The tabs and hooks stand at r 65.5 to 69.5, over the potting band and outside the pack: no flow passes there |
| Pleat media, open | 936 | 881 | -5.9 % | Ruled 10.29 item 1 |
| Clean plenum entry, just outside the cup (r 33.3), net of the spokes | 15.03 | **14.84** | **-1.3 %** | Inside 2 %: the deeper spokes block 0.33 cm2 (Rev A 0.24) [mock-up] |
| Clean plenum entry, just inside the cup wall (r 32.2), net of the spoke feet | 15.03 | 14.45 | -3.9 % | Ruled 10.29 item 5 (feet unchanged) [mock-up] |
| Clean plenum under the flared mouth (r 38), net of the spokes | 15.52 | 15.24 | -1.8 % | Inside 2 % (calc: spokes 2.0 x 4.75 there) |
| Carbon face | 33.65 | 32.67 | -2.9 % | Ruled 10.29 item 5 |
| Floor grid, open; top grid, open | (none) | 27.3; 26.7 | new | 1.8 times the entry |
| Pack's clean face under the spokes | | 2.5 cm2 of fold tips (1.9 %) | | The channels stay open along their length (est. +0.2 Pa) |

The smallest section of this branch stays the basket's slots (12.89 cm2).

### 7.2 Pressure loss, clean, air at 95 C [calc D]

Pack: R12's model (3.4 Pa of channel loss plus 1.247 times the flat-sheet figure at Medium), dia 134. Closing cloths:
Wieghardt's screen law (the lower disc sees only the floor grid's 27.3 cm2). Pad: Davies' law with an inertia term,
for three structures of the pad (its fibres and carbon share are not known). Honeycomb: R5's 15 Pa for 66 x 20,
scaled.

| Pa | Low 4.0 L/s | Medium 5.1 L/s | High 7.2 L/s |
|---|---|---|---|
| Pack, Filtrete (15 Pa flat sheet) | 18.4 | 23.9 | 34.7 |
| Two 40-mesh cloth discs | 15.3 | 22.9 | 40.7 |
| Honeycomb 64 x 15.5 | 9.5 | 12.2 | 17.2 |
| **P1, honeycomb** | **43** | **59** | **93** |
| P1 fallback, one pad disc (open / central / dense pad) | 40 / 55 / 95 | 57 / 78 / 133 | 93 / 132 / 220 |
| *Rev A, five pad discs (open / central / dense)* | *66 / 137 / 328* | *94 / 199 / 464* | *159 / 347 / 777* |
| **Product: Pleatex pack, honeycomb, two cloths** | **39** | **54** | **85** |
| r3 basis: clean / filter due | 60 / 105 | 76 / 135 | 109 / 191 |

- The honeycomb build and the product stay under the r3 clean basis at every speed: the fan points do not move.
- The fallback with one pad disc stays under the r3 "filter due" line at Medium even with the densest pad (133 against
  135); at High the densest pad would reach 220 against 191 and High would deliver somewhat less air. Five discs could
  not run at all at the dense end. This is why the pad count is one.
- UNCONFIRMED: the pad's real loss; the honeycomb's (scaled from R5's figure).

## 8. Temperatures and materials

### 8.1 Strength of the frame [calc E]

MJF PA12 (R1): melts at about 187 C; keeps its shape under load to about 95 C at 1.82 MPa and 175 C at 0.45 MPa;
long service under about 100 to 110 C. Strength 48 MPa at 20 C, about 24 MPa at 110 C (est.). Brief 10.15: 3 MPa long
term, 12 MPa in a shock (factor 3, nylon at 110 C). Hand loads at room temperature are held to a third of 48 (16 MPa).
Spokes calculated as beams fixed at the web and guided at the cup (the cup moves without turning), with their real
varying section.

| Loaded place | Stress | Limit |
|---|---|---|
| Spokes, cup and carbon 40 g x 3, 110 C | 0.8 MPa (Rev A 1.3) | 12 |
| Spokes, 10 N push on the cup, 20 C | **6.8 MPa** at the web (Rev A 11.4 at the cup) | 16 |
| Spokes, 30 N push (a thumb), 20 C | 20.5 MPa (Rev A 34.3) | 48 breaks |
| Spokes, cartridge dropped onto its cup | breaks above a fall of about 0.24 m (Rev A 0.13), energy estimate, conservative | - |
| Finger tabs 2.5 x 14, 51 N pull on two tabs x 3 | 2.2 MPa | 12 |
| Finger tab, 10 N sideways pinch at its tip x 3 | 8.8 MPa (Rev A 2.0 thick: 13.8) | 12 |
| Hook lip 2.0 thick, 26 N on one hook x 3 | 6.1 MPa | 12 |
| Lip ribs (stubs: 0.6 proud on 1.0 thick) under the lip's push | 0.4 MPa | 3 |
| Ring top under the basket pushed on (74 N on the up stop) | 0.14 MPa | 12 |

- **Creep of the spokes:** 0.45 MPa long term at 110 C; the cup sags about 0.1 mm hot (est.), 0.2 with creep over 20 h.
- **The lip ribs are stubs, not cantilevers** (0.6 proud on 1.0 thick, loaded at 0.4 MPa): the 2.0 mm rule of 10.15
  is for thin bending members; it is not applied to them (physics review F12; decided here).
- **The top grid** carries nothing: it is bonded and the plug stops back it.
- **Grease, steam:** PA12 stands oils and fats and takes up little water (about 0.1 % growth, est.: 0.07 mm on the
  ring's radius, inside the gaps).
- **Bow:** a printed ring may come 0.2 out of round; the lip takes it (section 4.1). The potted pack then holds the
  ring's shape.
- **Home printing of the frame: not at home.** PLA and PETG soften below 80 C; ABS and ASA at about 95 to 100 C.
  Filaments filled with glass or carbon fibre are not allowed beside food (brief 10.16 item 1). The jigs (disc guide,
  lip template, potting stand) are home-printed in any filament.
- **A dropped cartridge:** look at the three spokes before fitting it; a crack shows as a white line in the grey
  nylon, and the cup wobbles. Keep spare cartridges in their bag in a box.

### 8.2 Thermal growth, 20 to 104 C [calc C]

Aluminium 23.6 ppm/K. MJF PA12 110 ppm/K (est.; 150 as the upper bound; UNCONFIRMED). Silicone about 300 ppm/K (est.).

| Place | Cold gap (mm) | Hot gap | Worst (print large, 150 ppm/K) |
|---|---|---|---|
| Ribs r 69.0 in the skirt bore r 70.85 | 1.85 | 1.35 | 0.91 |
| Flange r 72.5 in the basket's bore r 73.65 | 1.15 | 0.62 | 0.16 |
| Tab corner r 69.85 in the ledge's inner edge r 71.0 | 1.15 | 0.64 | 0.20 |
| Cup r 33.25 in the chimney bore r 33.75 | 0.50 | 0.26 | 0.00 |
| Up stop (axial, ring 9.6 high) | 0.40 | 0.33 | 0.03 (ring printed 0.3 tall) |
| Upper rib against the roof's step r 69.2 | rib r 69.0 | rib 69.64, step 69.34: overlaps radially | so its top is 0.4 under the ring's top (2.1) |

Verdict: nothing jams and nothing comes loose. The cup may touch the chimney only in the worst hot case; it frees as it
cools, and the cartridge is changed cold.

### 8.3 The other materials

- Lip G11: silicone sheet (line 10), rated 200 C or more (UNCONFIRMED for this sheet). Fumes 104 C: margin 96 K.
- DOWSIL 748 (potting, dabs, pitch beads): -55 to 177 C (brief 10.24 item 4); 149 C taken as the safe figure.
- Honeycomb carbon: mineral binder (UNCONFIRMED: ask), carbon to about 300 C.
- Media and pad: R12 section 6.4.
- **Product frame (ruling 10.29 item 11): unfilled PBT, moulded.** It keeps its shape to about 150 C at 0.45 MPa,
  takes up almost no water, and has food-contact grades. The product's lip is a **moulded silicone ring with its lip
  already coned**, which fixes the tip's travel that a flat cut washer has (section 4.1); see the use file, section 7.

### 8.4 Gas hobs: P1's cartridges are not for gas

On a medium gas flame the earlier studies put the air at the cartridge at 160 to 166 C (lid definition section 8,
R9). There the Filtrete polypropylene softens and melts (about 160 to 165 C), the pad's polyester carrier is past its
100 to 130 C, the MJF PA12 frame is past its 150 C for minutes, and the cup may stick in the chimney (gap 0.08, -0.07
with the print large). Since 10.12 no sensor protects it. So, in plain words in this file, the use file and the
guide: **"P1 with these cartridges: induction and electric hobs only. Not on gas."** The product, if it is to work
on gas, needs a media and a frame for 170 C or more (for example a PTFE membrane on a PPS or aramid backing, and an
oven gate of 24 h at 170 C, not 120 C): recorded as an open product requirement. The lead rules (closing file).

## 9. What changes on other parts

| Part | Change |
|---|---|
| **Cap M-C01** | **Nothing.** Faces the cartridge uses: the skirt bore r 70.85 (the lip runs on it), the inner roof z -21.0 at r 67.6 to 69.2 (up stop), the outer roof z -21.4, the chimney bore (0.5 gap). The three plug stops now only back up the top grid |
| **Basket M-K01** | **Nothing** (Rev A's notch deleted). Ledge, beads, key notches, mesh as r3 |
| Cord S5, nut, hub, glass, nozzle ring, pads S4 | Nothing |
| Pack BP-05 | Dia 134, 45 pleats, three notches 9 x 3, four pitch beads (was 138, 46, comb bars) |
| Carbon BP-06 | Honeycomb disc dia 64.0 x 15.5 between two cloth discs in the cup (was a plug dia 66 x 19.5 in a wrap); fallback one pad disc dia 65.5 |

Deleted: **M-C04** (aluminium frame with comb bars), **G7** (frame band), **G8** (carbon wrap), the plug's three dabs of
sealant, the comb bars, **M-X04** (coring jig: the honeycomb comes cut), Rev A's basket notch and flange rim.

New: **M-C10** (frame), **M-C11** (top grid), **G11** (lip washer), jigs **M-X08** (lip template) and **M-X09**
(potting stand).

## 10. Closing sections

### 10.1 Parts new, changed, deleted

| | Part | What | Process | Per cartridge |
|---|---|---|---|---|
| New | **M-C10** | Cartridge frame: ring, flange, two lip ribs, two potting beads, three webs and spokes, cup with floor grid and chamfer, two hook tabs | JLC3DP MJF PA12, natural grey | 1 (15.2 g) |
| New | **M-C11** | Top grid of the cup, dia 64.0, three tabs | JLC3DP MJF PA12, natural grey | 1 (0.7 g) |
| New | **G11** | Lip washer: ring inside dia 134.0, outside dia 140.5, cut from the 0.8 silicone sheet (line 10) round M-X08 | cut by the founder | 1 (1.0 g) |
| Changed | BP-05 | Pleat pack dia 134 x 10, 45 pleats, three notches 9 x 3, four pitch beads | made by the founder | 1 |
| Changed | BP-06 | Honeycomb dia 64.0 x 15.5 (sample, cut by the maker); fallback one pad disc dia 65.5; two 40-mesh cloth discs dia 64.0 | sample; cut by the founder | 1 |
| Changed (tool) | M-X01 | Disc guide: **dia 134, three tongues 9 x 3 at 0/120/240, two sight lines at x = +-13 across the 0 degree tongue's direction**, 3 mm thick | **home FDM** (was JLCCNC) | - |
| Changed (tool) | M-X02c | Holding comb: fits the flange side of M-C10, clears the two tabs, **two stencil slots 2.5 wide at x = +-30** for the dirty-face beads | JLC3DP | - |
| New (tool) | **M-X08** | Lip template: a flat ring, inside dia 134.0, outside dia 140.5, 3 mm thick; knife round both edges | home FDM | - |
| New (tool) | **M-X09** | Potting stand: a tube r 67.3 to 68.3, 32 tall, on a base plate dia 160; the frame stands on its ring's top face while the dirty face is potted, so the spokes carry nothing | home FDM | - |
| Unchanged | M-C01, M-K01 | Cap and basket as r3 | | |
| Deleted | M-C04, G7, G8, M-X04 | Aluminium frame, frame band, carbon wrap, coring jig | | |

P1's order: **four frames M-C10 and four grids M-C11** (three cartridges and one to practise on and to test the
sealant's hot bond: use file question, decided in the closing file).

### 10.2 Parameter block for `proto/cad/p1/params_r4_lid.py`

```python
CART_R4 = {
    # ---- frame M-C10 (MJF PA12, natural grey). r from the axis, z in the lid frame, cap locked, mm. Revision B (closed)
    "c10_ring_r": (67.2, 68.4),            # ring wall, inner and outer radius (wall 1.2)
    "c10_ring_z": (-31.0, -21.4),          # ring wall bottom and top; the top is the up stop, 0.40 under the cap's roof z -21.0
    "c10_flange_r": 72.5,                  # flange outer radius (basket bore 73.65: 1.15 cold, 0.16 worst hot)
    "c10_flange_z": (-31.0, -29.5),        # flange 1.5 thick; its underside lies on the basket's ledge (top z -31.05); NO rim on it
    "c10_rib_up": (69.0, -22.8, -21.8),    # upper lip rib: outer radius, z bottom, z top (top 0.4 under the ring top: hot it must not be the up stop)
    "c10_rib_lo": (69.0, -24.7, -23.7),    # lower lip rib: outer radius, z bottom, z top; outer top edge R0.4 (the lip's hinge, z -23.7)
    "c10_groove": (68.4, -23.7, -22.8),    # lip groove: bottom radius, z range (0.9 wide)
    "c10_pot_bead": ((-29.6, -28.4), (-24.2, -23.0), 0.6),  # two beads on the ring's bore: z ranges, height 0.6; 45 degree flanks
    "c10_web_r": (64.5, 67.25),            # the spokes' roots inside the potting ring
    "c10_web_w": 8.0,                      # web width (tangential)
    "c10_web_top_z": (-21.0, -21.4),       # web top inside r 66.6, and outside it (level with the ring top)
    "c10_spoke_ang": (0.0, 120.0, 240.0),  # three spokes; the pack's folds run parallel to the 0 degree spoke
    "c10_spoke_w": (2.0, 8.0),             # spoke width from the cup to r 50, and at r 64.5 to 66.6 (linear between r 50 and 64.5)
    "c10_spoke_gap_cap": 1.0,              # spoke top below the cap's underside, everywhere outside the chimney
    "c10_spoke_r_out": 66.6,               # outer end of the raised part (cap wall at r 67.6)
    "c10_spoke_under": ((66.6, -21.0), (45.0, -21.0), (45.0, -20.25), (33.25, -20.25)),  # underside: on the fold tips, step R0.5 at r 45, 0.75 above the tips to the cup
    "c10_spoke_foot": ((33.25, -18.75), (29.5, -13.75)),  # foot under the cup's floor: underside line; top z -13.75 (as Rev A)
    "c10_cup_r": (32.25, 33.25),           # cup wall (1.0); chimney bore 33.75: 0.50 cold, 0.26 hot
    "c10_cup_z": (-13.75, 4.95),           # cup bottom at the chimney's mouth; top 0.80 under the plug stops z 5.75
    "c10_cup_chamfer": 0.6,                # 45 degree chamfer on the cup's outer top edge (lead-in 1.1 a side with the gap)
    "c10_floor_t": 1.0,                    # floor grid thickness (z -13.75 to -12.75)
    "c10_floor_rings": ((10.0, 11.2), (21.0, 22.2)),  # floor grid rings
    "c10_floor_hub_d": 8.0,                # floor grid hub
    "c10_floor_bars": ((2.0, (0.0, 120.0, 240.0)), (1.2, (60.0, 180.0, 300.0))),  # bar width, angles
    "c10_top_notch": (5.6, 1.2, (60.0, 180.0, 300.0)),  # notches in the cup's top edge for M-C11's tabs: width, depth, angles
    "c10_tab_r": (67.0, 69.5),             # finger tabs, 2.5 thick
    "c10_tab_len": 14.0,                   # tangential length
    "c10_tab_z": -35.3,                    # lower end (4.3 proud of the flange face); basket 1.0 or more below
    "c10_tab_ang": (90.0, 270.0),          # two tabs
    "c10_hook": (65.5, -35.3, -33.3),      # hook lip at each tab's free end: inner radius, z range (2.0 thick, 1.5 proud inward); fingernail room 2.3 above it
    "c10_root_R": 0.5,                     # radius at the roots of webs, spokes (both ends and the step), tabs and hooks
    # ---- top grid M-C11
    "c11_z": (3.75, 4.95),                 # 1.2 thick, flush with the cup's top
    "c11_ring_r": (30.4, 32.0),            # outer ring; outside dia 64.0 is the cutting template for the cloth discs
    "c11_ring2_r": (15.0, 16.2),           # inner ring
    "c11_hub_d": 8.0,                      # hub
    "c11_bar_w": 1.5,                      # three bars at 0, 120, 240
    "c11_tab": (5.0, 33.0, (60.0, 180.0, 300.0)),  # tabs: width, outer radius, angles
    # ---- lip washer G11 (0.8 silicone sheet, purchase line 10)
    "g11_cut_d": (134.0, 140.5),           # as cut: inside dia, outside dia (template M-X08)
    "g11_r_fitted": (68.4, 71.6),          # as fitted, stretched 2.1 % on the groove bottom: inner and outer radius (flat, before the bore folds it)
    "g11_t": 0.8,                          # sheet thickness (0.70 to 0.90 measured in r2; 0.98 at most)
    "g11_z": (-23.7, -22.9),               # lies on the lower rib's top, in the groove
    # ---- pack BP-05 and carbon BP-06
    "pack_r": 67.0,                        # pack dia 134.0 (r3: 69.0)
    "pack_z": (-31.0, -21.0),              # 10 deep; fold tips touch the spokes at z -21.0
    "pleat": (45, 3.0, 0.45),              # pleats, pitch, media thickness (product media 0.6); folds parallel to the 0 degree spoke
    "pack_pot_w": 2.5,                     # potting ring reaches this far into the pack
    "pack_web_notch": (9.0, 3.0),          # three notches in the pack's edge for the webs: width, depth
    "pack_beads_dirty": (30.0, 2.5, 1.0),  # two beads across the folds at x = +-30 on the dirty face: x, width, height
    "pack_beads_clean": (13.0, 2.0, 1.0),  # two beads across the folds at x = +-13 on the clean face: x, width, height at most
    "carbon_r": 32.0,                      # honeycomb dia 64.0 (cloth discs dia 64.0)
    "carbon_z": (-12.25, 3.25),            # 15.5 high between two 0.5 cloth discs (clear height 16.5: z -12.75 to 3.75)
    "carbon_disc_t": 0.5,                  # 40-mesh stainless cloth disc on each face
    # ---- deleted in r4: frame_r, frame_z, frame_flange, frame_band_groove, comb, comb_slot (M-C04); g7; g8, g8_t; honey as a plug;
    #      Rev A's c10_rim_r, c10_rim_top_z (flange rim) and bk_tell_notch (basket notch): the basket M-K01 stays exactly r3
}
```

### 10.3 Checks the model must pass

Rows K21 onward come from the reviews' findings, so that none can come back (closing file, column "check").

| # | What is measured | Limit |
|---|---|---|
| K1 | M-C10 is one valid solid; M-C11 is one valid solid; STEP round trip | valid, volume within 0.2 % |
| K2 | Overlap of M-C10, M-C11 and G11 (as fitted, flat, less its squeeze ring) with cap, basket, mesh, nut, hub, nozzle ring, glass, cord | 0 mm3 |
| K3 | Ring top to the cap's inner roof | 0.40 +-0.02 |
| K4 | Cup top to the plug stops | 0.80 +-0.02; larger than K3 |
| K5 | Spokes to the cap's underside, smallest, outside the chimney | 1.0 or more |
| K6 | Cup to the chimney bore | 0.50 +-0.02 |
| K7 | Lip ribs to the skirt bore | 1.85 +-0.02 |
| K8 | Flange to the basket's bore; flange overlap on the ledge | 1.15 +-0.02; 1.50 +-0.02 |
| K9 | Flange top to the skirt's bottom face (the fingernail slot) | 2.50 +-0.02 |
| K10 | Finger tabs and hook lips: to the ledge's inner edge; to the basket | 1.1 or more; 0.95 or more (mock-up 1.06 and 0.99) |
| K11 | G11 as fitted: overlap with the skirt bore in radius; with anything else | 0.75 +-0.02; 0 |
| K12 | Plenum entry net of the spokes: outside the cup; inside the cup wall | 14.73 cm2 or more (2 %); 14.43 cm2 or more (4 %) |
| K13 | Carbon face; floor grid open; top grid open | 32.6 cm2 or more; 25 cm2 or more each |
| K14 | Pack open face inside the potting | 130 cm2 or more |
| K15 | Smallest wall of M-C10 and M-C11 | 1.0 or more |
| K16 | Root radii at webs, spokes, step, foot, tabs, hooks | R0.5 |
| K17 | Basket M-K01 | identical to r3 (volume and faces); no notch |
| K18 | Frame mass | 13 to 18 g |
| K19 | Every flow section of lid definition section 6 not named above | unchanged from r3 |
| K20 | The frame at 12 angles (0 to 110 degrees) in the cap and basket | no overlap at any angle |
| K21 | Lip tip (cart_calc.py A, frame on the ledge): hot nominal; hot root-sum-square | 0.3 or more above z -26.80; not below -27.00 (the bore's edge round) |
| K22 | Lip contact, cold, worst narrow side (print small, cut 0.3 narrow, 0.2 oval, sheet 0.70) | interference 0 or more |
| K23 | Upper rib's top below the ring's top | 0.40 +-0.02 |
| K24 | G11 cut dia 134.0 / 140.5; stretch on the groove bottom | 2.0 to 2.2 % |
| K25 | Spoke sections: at the cup (r 33.3); at the web (r 64.5); peak stress for 10 N on the cup (cart_calc.py E) | 2.0 x 5.5 or more; 8.0 x 2.2 or more; 8 MPa or less |
| K26 | Tabs: thickness; hook lip thickness and reach; fingernail room over the hook | 2.5; 2.0 and 1.5; 2.0 or more |
| K27 | Cup's outer top chamfer | 0.6 x 45 degrees |
| K28 | Clean-face pitch beads at x = +-13 (2.0 wide, top z -20.0): room under the spokes and their feet | 1.0 or more |
| K29 | Pack edge notches against the webs | 9 x 3 notch over an 8.0 web: 0.5 a side |
| K30 | Potting beads on the ring's bore | 0.6 high, 45 degree flanks |
| K31 | Pressure (cart_calc.py D): P1 honeycomb build and product at Low, Medium, High | under the r3 clean basis 60 / 76 / 109 Pa |
| K32 | Pack: 45 pleats; strip 920 | as stated |
| K33 | Parameter block: no c10_rim_*, no bk_tell_notch | absent |

### 10.4 Changed assembly, use and service steps (lower lid; the use file writes the full text)

- L12 (carbon plug with wrap and three dabs into the chimney): **deleted.**
- L14 (pack potted into the aluminium frame, band G7): **replaced** by "make the cartridge" (use file section 3):
  test the media; fold 45 pleats; clean-face beads in the female comb; cut disc and notches round M-X01; pack into the
  ring from the flange side; holding comb on; ring on the potting stand M-X09; pot the dirty face and lay the two
  dirty-face beads through the comb's slots; 30 min; pot the clean face; 48 h; bake 2 h at 65 to 80 C; carbon and top
  grid with three dabs, 24 h; lip G11 last; lamp and shake checks.
- L16, L17: cap on the nut as before. Then, lid upside down: **drop the cartridge in, cup first, any angle; push the
  flange down with flat fingers all round until it stops (never the middle); push the basket on.**
- **Change (cook):** fan off, lid cool; upside down in the bowl; basket off; **a fingernail under each hook, both
  hands, lift straight**; old cartridge into a bag; wipe the cap's inside and the chimney dry; **look into the skirt:
  no loose silicone ring**; new cartridge in as above; basket on; plug in the charger and hold the button **10 s**
  (head definition 10.5 item 4).
- **Never**: re-fit a used cartridge (its lip may have turned over); press the middle; run P1 on gas with these
  cartridges; wash the cartridge.

### 10.5 Risks and UNCONFIRMED

1. **The lip's forces are estimates** (7 to 50 N of drag); the sheet's hardness is not known. Remedy: oil; a softer or
   thinner sheet; never a shorter lip. The first frame is the test (ruling 10.29 item 2).
2. **The lip's tip in the stacked hot cases** lies on the bore's edge round (0.16 to 0.21 below the straight part).
   Proof by test: the hot seal test of the use file, section 3.11 (cartridge 1 h at 110 C in the oven, then fitted
   warm and run on Low with incense smoke under the basket).
3. **Thermal growth of MJF PA12** taken as 110 ppm/K, bound 150; of the silicone sheet as 300 ppm/K. UNCONFIRMED.
4. **Silicone on nylon:** the potting is keyed by the two beads and the three webs, not by its bond. The bond itself
   is UNCONFIRMED (a bead on the spare frame, 24 h at 110 C, peeled by hand).
5. **JLC3DP offers MJF PA12 undyed grey:** UNCONFIRMED on the order form. Black is acceptable.
6. **The honeycomb sample** (maker, binder, size 64.0 x 15.5 cut by the maker, delivery time): UNCONFIRMED. Until it
   comes, P1's cartridges have one pad disc and almost no smell capture.
7. **The pad's resistance** (one disc 10 to 86 Pa at Medium by calculation): UNCONFIRMED; one disc is safe at every
   value the calculation allows.
8. **Carbon life** of the honeycomb 64 x 15.5: central 16 h (3.6 to 60 h, est.), against the counter's 20 h (ruled).
9. **Spokes against a drop**: a cartridge dropped onto its cup from more than about 0.24 m may crack a spoke (energy
   estimate). Look before fitting; keep spares bagged in a box.
10. **The pleats over 20 hot hours** with four short beads: est.; the loaded oven check is the test.
11. **The ring may come out of round** by up to 0.2 (counted in section 4.1).
12. **Gas:** not covered (section 8.4).

## 11. Files

- `proto/docs/r4/lid/cart_mockup.py`: the CadQuery mock-up of Rev B and its measurements; `cart_mockup.out`,
  `cart_numbers.json`. `python3 cart_mockup.py` (about 3 minutes); `--draw` only redraws the 2-D section; `--shaded`
  adds the CAD section and the bare-frame pictures.
- `proto/docs/r4/lid/cart_calc.py`: the calculations; `cart_calc.out`, `cart_calc.json`. Runs in a second.
- `proto/docs/r4/lid/cart_pictures.py`: the finished cartridge in its colours (`cart_B_dirty_side.png`,
  `cart_B_clean_side.png`, `cart_B_upturned_basket_off.png`); about 2 minutes.
- `proto/docs/r4/lid/cart_section_2d.png`: the section through a spoke (from this file's numbers and the r3 profiles).
  `cart_section.png`: the same cut through the CAD solids, shaded. `cart_frame_top.png`, `cart_frame_below.png`: the
  frame alone.
- `proto/docs/r4/R4_cart_closing.md`: every review finding and its decision.
