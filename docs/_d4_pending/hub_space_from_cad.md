# Hub space for the fan board: facts from CAD V4 (staging study)

Source: `cad/study_hub_space.py`. It builds the accepted CAD V4 (step50w) and adds the study bodies. Results are in `cad/out_v4_stage_hub/`: `hub_study_results.json`, STLs and `hub_study_bodies.step`. Nothing has been installed in `cad/out_v4`.

Conventions:
- All dimensions are in mm.
- Coordinates are CAD (r, z). z = 0 is the glass top at the hole edge (r 46); z points up.
- Angles are measured about the axis. 90 deg is the back of the neck (+y), where the USB-C socket is.
- "Running clearance" means clearance to a rotating part (the wheel).

## 0. What is around the hub (as built, unchanged)

1. **Wheel back plate** (rotates): r 6.0 to 39.7, z 23.5 to 24.3. The hub cup is the rotor: wall r 15.0 to 16.0 from z 16.4 up to the back plate, bottom disc at z 14.5 to 15.5. The cup is closed below and open above only inside r 6 (the back plate's inner edge).
2. **Stator** (the motor body as drawn, 18 g):
   - Body r 0 to 14.0, z 16.6 to 23.0.
   - Gaps to the rotor: 1.0 radial (r 14.0 to 15.0) and 0.5 above (z 23.0 to 23.5).
   - Mounting stem r 0 to 4.5, z 23.0 to 24.8.
3. **Cap-band skin** (PBT-GF20, 1.5 thick, crowned):

   | r | Underside z | Top z |
   |---|---|---|
   | 0 | 25.50 | 27.00 |
   | 10 | 25.49 | 26.99 |
   | 20 | 25.44 | 26.94 |
   | 30 | 25.36 | 26.86 |
   | 39.7 | 25.26 | 26.76 |

4. **Motor boss** (part of the skin): a ring r 4.6 to 8.0 hanging down to z 24.6. The stator stem sits inside it (r ≤ 4.5). Stem top 24.8; skin underside above the stem 25.50, so a 0.70 gap.
5. **Gap between the skin underside and the back plate top** (running): 1.20 at r 6, 1.19 at r 8, 1.16 at r 16, 1.14 at r 20, 1.10 at r 25, 1.06 at r 30, 1.02 at r 35, 0.96 at r 39.7. The boss ring bottom (24.6) to the back plate top (24.3) is 0.30; this is the existing minimum, check "impeller / puck_shell".
6. **There is no metal mounting plate in the CAD.** The stator stem is fixed into the PBT boss.
7. **Neck:**
   - Wall r 23.5 to 25.0 (inner bore dia 47), z 26.97 to 38.45. It is empty apart from the USB-C socket.
   - USB-C socket body: at 90 deg (+y), r 17.2 to 24.7 (7.5 deep inward from the neck wall), |x| ≤ 4.5, z 30.30 to 33.60.
8. **Head above the neck:**
   - Cell pack (cylinder along x): bottom at z 38.80 at y = 0, rising to 48.45 at |y| = 9.65.
   - Head board: two halves, |y| ≥ 10.8, r ≤ 33, z 47.95 to 48.95 (L4 is the underside at 47.95).
   - Head shell floor ring: r 25.05 to 37, z 37.0 to 38.5.
   - Inside r 25 the neck bore opens straight into the head.

## 1. Board position B: fan-chamber side, between the motor mount and the cap-band underside

1. **B does not fit as drawn.** Every candidate space on that side is either solid or a running gap:
   - Above the back plate: at most 1.20 of air (r 6 to 16: 1.20 to 1.16). A 1.0 running clearance leaves 0.2 for board plus parts, against the 0.8 + 3.0 needed.
   - Inside the boss diameter (r < 8): the stem fills r ≤ 4.5, the boss ring fills r 4.6 to 8.0, and the stem top has 0.70 to the skin.
   - Inside the rotor cup: 1.0 radial and 0.5 above the stator, both to rotating walls.
2. **To make B fit, one of these would have to move** (I have not drawn either):
   - (a) **A raised "hat" in the skin centre, inside the neck foot.**
     - The skin underside rises from 25.45 to at least 29.1 over the board area: 24.3 back plate + 1.0 running + 3.0 parts + 0.8 board. So the hat is +3.7, and its top is at about 30.6 inside the neck.
     - Its outline must stay inside r 16.5, or it hits the USB-C body (z 30.30 at r ≥ 17.2).
     - A hat of r 16.5 gives about 850 mm² of board.
     - No exterior height changes, because the hat is hidden in the neck. But it adds a 3.7-high air pocket above the wheel hub, outside the through-flow; that is a small CFD geometry change. The flex would also have to pass the skin through a sealed slot.
   - (b) **Lower the wheel and motor by 3.7 or more.** This changes b2, the bellmouth gap and the fan; not acceptable.
3. **Thermally, B-hat would put the board** in fan-chamber air above the hub. That air is the exhaust dragged round by the back plate (75 C class), not the through-flow.

## 2. Board position C: top of the cap band, inside the neck foot

1. **C fits, with a large margin.** It was modelled and checked with zero interference, in two variants:
   - **C1 (drawn):** a plate on top of the skin.
     - Aluminium plate dia 40.0 × 1.5, r ≤ 20.0, z 27.03 to 28.53 (it sits on the crown; the crown falls only 0.06 to r 20).
     - Board z 28.56 to 29.36 (0.8 FR-4).
   - **C2 (computed, not drawn):** the plate insert-moulded flush as the skin centre, z 25.5 to 27.0, its underside forming the skin underside. Board z 27.03 to 27.83.
2. **Plate fit and weight:**
   - Dia 40 × 1.5 fits inside the neck bore: 3.5 to the neck wall (r 23.5).
   - Mass: aluminium 5.09 g, copper 16.89 g, steel 14.89 g.
   - C2 replaces 1.885 cm³ of PBT-GF20 skin (2.73 g), so in aluminium it is +2.36 g net.
   - In C2 the plate can also be the stator mount: the stem screws into the plate instead of the PBT boss.
3. **Board outline that fits:**
   - Largest: a disc r 1.5 to 22.5 (1,583 mm²; the r 1.5 centre hole is for the motor leads). Its edge is 1.00 from the neck wall.
   - Recommended: a disc **r 1.5 to 16.5 (848 mm², about 3.4 × the 250 mm² parts estimate)**, which stays clear of the USB-C socket entirely.
4. **Heights and clearances**, with tall parts 3.0 high:

   | Variant | Board outline | Parts top z | Free above parts to the cell pack | Parts to USB-C body | Board to USB-C body | Parts to neck wall |
   |---|---|---|---|---|---|---|
   | C1 | Recommended (r 16.5) | 32.36 | 6.44 | 1.20 | 1.17 | 7.50 |
   | C2 | Recommended (r 16.5) | 30.83 | 7.97 | 1.20 | 2.57 | 7.50 |
   | C1 | Largest (r 22.5) | 32.36 | 6.44 | 0.34 (parts ≤ 0.6 high under the socket) | 0.94 | 2.00 |

   - Free height above the board top to the pack bottom: 9.44 (C1) or 10.97 (C2).
   - With the largest outline, parts in the USB-C shadow (|x| ≤ 5.2, y ≥ 16.0) must be 0.6 high or less.
   - Parts to the head shell: 5.84 or more.
   - Below the board there is only the plate (C1) or the plate/skin (C2): no room for parts underneath unless standoffs are added.
5. **Heat path, as geometry for the thermal call:**
   - C1: board → plate (dia 40) → 1.5 PBT skin → skin underside (area 1,257 mm² inside r 20) → 1.14 to 1.20 running gap → back plate (rotating; the air in the gap is fan-chamber air, not the through-flow).
   - C2: board → plate, whose underside is the skin underside facing that same 1.14 to 1.20 gap, with no PBT layer between.
   - Either way the board itself sits in the neck air, outside the exhaust. The neck bore is closed below by the skin and opens into the head above.
   - Metal path to the stator: through the stem, dia 9 (r 4.5).
   - Below the board, the skin (C1) or the plate (C2) separates it from the fan chamber. The wheel's through-flow runs under the skin, below z 24.3 out to r 40, then out to the seam at r 55.87.
6. **Motor leads:**
   - The three phase leads come straight up from the stator, through the stem (r ≤ 4.5, top at z 24.8), through a dia 2.6 hole in the skin centre (z 25.5 to 27.0) and the plate, into the board's central hole (dia 3.0). Modelled as a dia 2.0 bundle 3.8 long, 5.03 clear of the wheel.
   - This needs a hollow stem, or leads that leave the stem top: a question for the motor supplier.
   - The skin hole is potted, like the neck seals (G8).
7. **Flex from the head board down the neck to board C:**
   - Runs on the −y side, opposite the USB-C socket. Plane y = −15.5, 12 wide (x ±6), 0.2 thick.
   - It drops straight from the head board's L4 (z 47.95) to the board top: 18.6 (C1) or 20.1 (C2).
   - Width available at y = −15.5 inside the neck bore: x ±18.1, so up to about 36.
   - Clearances: cell pack 5.76, neck wall 6.79. It never comes near the USB-C socket (32.6 away, on the opposite side).
   - Both ends are 90-degree bends onto solder pads. A bend radius of 1 to 2 (10 × the thickness) is easily available; there is room for 5 or more.
   - A pad strip with no parts is kept on the board under the flex: x ±6.5, y −16.5 to −14.5.
   - The USB-C socket's own connection to the head board stays at +y (electronics B6).

## 3. Cartridge Hall switch near the magnet

1. **Magnets (drawn):**
   - N42SH blocks 2.0 tangential × 1.0 radial × 1.5 high, in the chimney rim: r 33.75 to 34.75, z 6.75 to 8.25, top flush with the rim (z 8.25).
   - **Three magnets at 289, 49 and 169 deg.** The cartridge ears (45/165/285) fit three identical L-slots, so the cartridge can lock in three orientations; with one magnet every 120 deg, one always sits under the Hall.
   - Chimney wall left beside each magnet: 0.25 inside and 0.25 outside (wall r 33.5 to 35.0). This is thin for PP-GF30. Insert-moulding, or a local lug on the outer face (free to r 36 at that height), would make it robust.
   - Each magnet is about 0.02 g.
   - Clearances: guard 1.25, honeycomb 0.75, G3 seal 1.24, hub 3.13.
2. **Hall pocket (drawn):**
   - In the top of the deck's inner flange at **289 deg, centred r 34.25**. The flange is z 11.0 to 12.0 at r 31 to 38.
   - Pocket r 33.35 to 35.15, 1.5 tangential, z 11.45 to 12.0. That leaves a **0.45 floor** above the 1.0 air gap over the guard (guard z 9.5 to 10.0).
   - Hall package (X2SON class, 1.4 × 1.1 × 0.4) at z 11.58 to 11.98, potted flush. Sensing element at about **(r 34.25, z 11.78)**.
3. **Distance from the Hall element to the magnet:**
   - **3.53 to the magnet's top face** and 4.28 to its centre, straight above it. That is within the 2 to 4 target (spec 7.3).
   - Between them are the 0.5 guard, which must stay austenitic 304 (non-magnetic), and the 0.45 pocket floor.
   - To reach about 2.5, the Hall would go in the flange underside instead (in the 1.0 gap over the guard); the tail route is worse that way.
4. **Hall clearances:** to the wheel's shroud lip (r 29.1 to 40, z 13.8) 1.89 running; to the guard 1.58.

## 4. Hall tail path (drawn; 3 traces, 1.5 wide × 0.1 thick; about 80 long)

1. **Out of the pocket** at r 35.15 the tail rises to the floor of a **groove in the deck top, 2.0 wide × 0.3 deep, potted flush**:
   - r 34.25 to 38: groove z 11.7 to 12.0.
   - Step down at r 38.
   - r 38 to 58.9: groove z 11.2 to 11.5, in the 1.3 deck plate, leaving 1.0 under the groove.
2. **Relative to the lower felt** (r 44 to 50.5, sitting on the deck top at z 11.53 to 14.0): the tail runs under it in the potted groove, 0.23 below the felt.
3. **Relative to the guard:** the tail is on the top of the deck, 1.45 or more above the guard, with the 1.0 flange and the 1.0 air gap between. It never enters the clean plenum.
4. **Under the wheel's shroud lip** (r 29.1 to 40) the tail is in the flush groove, 1.8 or more below the lip.
5. **At r 58.5 the tail turns vertical** (width tangential, thickness radial):
   - Through the open pocket under the seam lip: deck top 11.5 to lip underside 14.99, a free span of 3.5 (clip or pot it).
   - Through a 2.0 × 0.4 slot in the lower lip (z 14.99 to 16.72).
   - Up the slot in the service strut (lip top 16.72 to roof 21.27).
   - Through a slot in the roof sheet (z 21.27 to 22.77) into the cap band's cavity above the roof (r 55.87 to 59, up to the skin underside at 24.98).
6. **Groove in the cap-band skin underside, 2.0 wide × 0.5 deep, r 21 to 59, potted flush:**
   - **Skin left above it: 1.0** (of 1.5).
   - It passes above the upper felt, which is glued under the skin at r 44 to 54.5. The felt covers the flush groove; the tail is 0.46 from the felt.
   - Over the wheel (r 21 to 39.7) the potted surface is the old skin underside, so **the back-plate running clearance is unchanged** (0.96 to 1.13 there). The tail itself is 1.34 or more from the wheel.
7. **At r 21.5 the tail goes up through a 2.0 × 0.4 slot in the skin** (z 25.43 to 26.93) into the neck foot:
   - Outside the C plate (r 20) and inside the neck wall (1.07 to the wall).
   - It meets board C's underside pad at r 21.5; the board overhangs the plate edge between r 20 and 22.5. With the recommended r 16.5 board, a short pad tongue out to r 21.5 is needed, or the hole moves in to r ≤ 16 and the tail passes through the plate (C1) or the insert (C2).
8. **Puck removal (turn 30 deg, lift 30 mm), with the Hall, tail, service strut, bead and cut parts moving and the chimney, magnets, cap, nut, hub and glass fixed:** worst common volume 0.00 mm³. The control without the turn is 147.8 mm³, so the bayonet still holds.
9. **Cartridge and basket withdrawal (turn 20 deg, drop 60 mm)** with the magnets on the chimney: 0.00 mm³.
10. **Interference** over every part pair, including all study bodies: 0 pairs.

## 5. Service strut (drawn)

1. **The strut at 289 deg is the hollow one.** It is 30 deg or more from every bayonet hook and foot (hook legs and feet occupy 80 to 106.5, 195 to 221.5 and 320 to 346.5 deg). The strut at 107 deg would sit 0.5 deg from a hook leg.
2. **Dimensions:**
   - **2.5 tangential**, radial r 57.5 to 59.5 (recessed 2 from the face, as before).
   - Straight in the mould pull.
   - Vertical slot **2.0 tangential × 0.4 radial**, centred at r 58.5.
   - Slot walls 0.25 at the sides (tangential) and 0.8 at the ends (radial).
   - The 0.25 side walls are thin for PBT-GF20 over about 4.3 of height. A moulder may want 0.4 (strut 2.8). Alternatively, turn the slot so the tail width runs radially: the strut then needs 3.0 of radial length (r 56.5 to 59.5) and can stay 1.2 thick plus walls.
3. The other three struts are unchanged: 1.2 thick at 23, 107 and 197 deg.
4. **Net seam area normal to the flow:**
   - 13.478 cm² before, **13.429 cm² with the service strut**.
   - **13.415 cm² with the NTC bead** as well (bead blocks about 1.4 mm²).
   - Both are inside 13.0 to 14.0.

## 6. Exhaust NTC bead on the cap-band side (drawn)

1. **Position:** glass bead dia 1.2, hanging from the seam passage roof just inside the entry, at **295 deg** (6 deg, about 5.9 of arc, from the service strut, out of its wake).
   - **Centre (r 56.6, z 19.44)**.
   - Roof underside there is z 20.04; passage floor z 15.75 (entry at r 55.87).
   - The bead sits in the stream entering the seam, fully mixed after the wheel.
2. **Leads:** two dia 0.4 leads go up through a dia 0.7 hole in the roof sheet and liner into the cap band's cavity. They run about 6 along the cavity to the tail at 289 deg; from there the tail carries 5 traces (about 1.8 wide, still inside the 2.0 skin groove) to the board.
3. **Clearances:** struts 4.22, upper felt 1.91, deck 3.01, wheel 15.95. It never crosses the seam, and it stays on the cap band's part.
4. **Distance to board C** is about 35 or more, well over the 5 to 10 that electronics B6 asks between the boost and the bead.

## 7. Withdrawn

1. The outer-deck board of the last touch-up is removed from the staged model.

## 8. Clearances under 1 mm in this study

| Pair | Clearance | Note |
|---|---|---|
| Hall tail / service-strut slot walls | 0.15 per side | by design |
| Hall tail / seam liners | 0.15 | by design |
| Hall tail / lower felt | 0.23 | groove potted flush |
| Hall tail / upper felt | 0.46 | |
| Hall pocket floor | 0.45 thick | |
| Service-strut slot side walls | 0.25 thick | moulding risk |
| Magnet pocket walls in the chimney rim | 0.25 thick | moulding risk |
| Magnet / honeycomb | 0.75 | |
| Board C (largest outline) / USB-C body | 0.94 | 1.17 (C1) or 2.57 (C2) with the recommended r 16.5 board |
| Board C parts under the USB-C (largest outline only) | 0.34 | avoided by the r 16.5 board |
| Board C (largest outline) / neck wall | 1.00 | |
| Head flex / head board, motor leads / stator | 0.03 | the joints themselves |

Unchanged from the accepted build:

| Pair | Clearance | Note |
|---|---|---|
| Wheel back plate / motor boss ring | 0.30 | running |
| Wheel back plate / skin underside | 0.96 to 1.20 | running |
| Struts / deck, struts / cap band | 0.16 | through the 0.1 liners |

## 9. What does not change, and mass

1. **No flow area, height or reported clearance changes**, except the seam net: 13.48 to 13.43, and 13.42 with the bead.
2. **The complete lid stays 1,079.3 g** (all-silicone rim 1,069.4 g), with every group unchanged at 0.1 g. Unrounded, the cuts change the drawn masses by:
   - deck −0.02 g, cap band −0.07 g, struts +0.01 g, chimney −0.01 g;
   - the potting that fills the grooves (not drawn) adds back about +0.06 g.
3. **Not in the total** (would be extras until the lead decides):
   - Board C: Ø33 laminate about 1.3 g plus parts about 1.1 g.
   - Plate: C1 aluminium +5.09 g, or C2 +2.36 g net.
   - Hall, magnets, tail, bead and leads: about 0.1 g together; these were already counted inside `misc_not_modelled` (8 g).
   - Lid with C2 and the board: about 1,084 g; with C1, about 1,087 g. Both are under the 1,100 g target.

## 10. Recommendation

1. **C, preferably C2:**
   - The plate is insert-moulded flush as the skin centre and also forms the stator mount.
   - The board is a dia 33 disc on it, with the motor leads straight up through the centre and the head flex straight down the −y side of the neck.
   - It fits with 1.2 or more to everything; it changes no reported height, flow area or exterior surface; and it adds about 2.4 g of plate.
   - C1 is the same without the insert, at +5.1 g, with the board 1.5 higher, and with a 1.5 PBT layer in the heat path.
2. **B needs the cap-band skin raised 3.7 into the neck foot (or the wheel lowered),** and it gives the same thermal position as C2 with a harder assembly. Not recommended.
3. **Open for the electronics author:**
   - Whether the heat path of C2 (plate dia 40, 1,257 mm² facing a 1.1 to 1.2 gap over the rotating back plate, plus the dia 9 stem to the stator) carries the 0.46 W (Medium) to 1.5 W (8 W limit) of the boost and driver.
   - Whether the motor supplier can bring the leads up through the stem.
