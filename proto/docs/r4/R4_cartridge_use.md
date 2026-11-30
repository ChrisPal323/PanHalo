# Round r4: the replacement filter cartridge M-C10. Making it, changing it, its life, cleaning the lid, the product cartridge

Job: D-cart making and use (brief 10.16 items 4 to 6, 10.24; lead's notes C3 and C4). Written 30 November 2026.
Status: first issue, for the three reviews and the closing revision. Scripts and outputs: `cart_use/`.
Companion: `R4_cartridge.md` (the cartridge's design, written at the same time from the same baseline `R4_cartridge_baseline.md`).
Where a size is set only by the design, this file says "(from the design)" and lists it in section 8.5.

Frame: r from the lid axis, z up, mm; z = 0 is the glass's outer surface at r 46.
(est.) = estimate. UNCONFIRMED = nobody has confirmed it. (calc) = worked out here; the script is named.

## 1. In plain words

- **The cartridge** is one black printed part (a ring with the pleated filter in it, three thin spokes, and a cup with
  the carbon) plus the filter, the carbon, silicone sealant and two silicone bands. Every material is one that US food
  law allows near food, or is closed in; **there is no glass fibre anywhere**. The first-build filter media is cut from
  a Filtrete MPR 1900 furnace filter; a 10 s lighter test on each filter proves it is plastic, not glass.
- **Making one** takes about 70 minutes of work at a kitchen table when you make three at once (about 2 h 15 min for
  the very first): cut a 150 x 940 mm strip, fold it on the printed press, cut the 138 mm disc on the guide, put it in
  the ring, seal its edge with DOWSIL 748, fill the cup with six carbon-pad discs between two wire-cloth discs. Then
  **48 hours of cure and a 2-hour bake at 60 to 70 C** before it is used. Two furnace filters give three cartridges and
  a spare strip.
- **Changing one** takes about a minute with bare hands: lid upside down in a bowl, basket off, cartridge out, new one
  in (it goes in one way), basket on, then plug in the charger and hold the button 5 s to reset the counter. The old
  one goes in the bin; it is never washed.
- **Measured on the model: the three spokes cannot be the handle**, because they sit behind the filter where no finger
  can reach. The design is asked for two small pinch tabs on the side the cook sees.
- **Life: 20 hours of fan running at Medium** (14 h if always on High, 25 h if always on Low). The firmware counts it
  and the light shows "change filter" at every switch-on and switch-off after that; it never slows the fan. The carbon
  sets the life. **The first-build carbon pad is thin: expect smell to come through after about 3 hours of frying**;
  the honeycomb carbon (a free sample to ask for) is what makes 20 hours true.
- **Cleaning:** after every cook, wash the basket by hand and wipe the glass, rim, nut, cap and nozzle ring (2 to 3
  minutes). Nothing anodised goes in the dishwasher. The upper lid is never wet. Three places cannot be reached (the
  fan wheel's passages, the drum's inside, the fresh-air passage in the hub): they go to the lead as findings.
- **A factory cartridge** (moulded PBT frame, glass-free nanofibre media, honeycomb carbon, silicone seal) would cost
  about **USD 1.1 to 1.9** each at 10,000 (est.) and sell at about **USD 27 for three** (est.). At 20 hours of life a
  regular cook would pay about USD 94 a year, so the product should aim for 40 hours or more.

## 2. What the cartridge is, and why it is safe beside food

Baseline (from `R4_cartridge_baseline.md` section 2): one printed "top hat" M-C10 (JLC3DP MJF PA12, black):
- ring r 69.2 to 70.4, z -31.0 to -21.4, flange to r 73.0 on the basket's ledge; the pleat pack (dia 138, 10 deep,
  46 pleats at 3.0 pitch, about 0.09 m2) potted in it;
- three spokes 1.5 wide at 0, 120, 240 degrees through the clean plenum: they are the handle;
- a cup (outside dia 66.7, wall 1.2) up in the chimney (bore 67.5) to z 5.75, carbon discs dia 64 stacked about 20
  mm between two scrim discs, a snap-in grid ring on top;
- a silicone band outside the ring (as G7) and a band or lips on the cup.

**What the cartridge does.** The fumes come up through the basket's slots and its two layers of stainless mesh (the
washable grease trap), then through the pleat pack (fine smoke), then into the cup through the carbon (smell), then
to the fan. The cartridge is the only part that is thrown away. Everything before it (basket, mesh) is washed.

### 2.1 The materials one by one

| Element | P1 material | What the maker states | What is only expected (est.) or UNCONFIRMED | US food-contact rule for the polymer (quality bar, not a claim; R12 section 4) |
|---|---|---|---|---|
| Frame M-C10 (ring, spokes, cup, grid ring) | JLC3DP MJF PA12, black | Heat deflection 175 C at 0.45 MPa, about 95 C at 1.82 MPa; keep long-term under 100 to 110 C (R1, citing JLC3DP and Materialise) | That an unloaded frame in 87 to 104 C fumes keeps its shape (est.: it carries only its own weight and the pack's push of about 0.5 N). JLC gives **no food statement** for any material (R1). MJF parts are porous and take up grease (R1): one more reason not to wash and reuse the frame | Nylon is listed under 21 CFR 177.1500 (recalled; the MJF powder grade is not certified). The frame is downstream of nothing that touches food |
| Pleat media, first build | Cut from a **Filtrete MPR 1900** 1 in furnace filter | 3M: polypropylene (US listing, 4 in size); 3M Canada lists the 1 in size as polyester (conflict). No glass named, but "no fiberglass" is not stated | **UNCONFIRMED until the lighter test** below. Charged media: catches roughly a quarter to a third of the finest smoke once cooking oil has removed the charge (R12 1.3, est.). Keeps its shape at 110 C (est.): the oven check below | Polypropylene: 21 CFR 177.1520; polyester: 177.1630 |
| Pleat media, product grade | Fibertex Pleatex E-Flow 100S35NP0 (sample) | Polyester with a nanofibre layer; "Fibertex products do not contain any glass fibre"; 11 Pa at 5.33 cm/s; ePM1 55 to 60 % measured discharged | Temperature limit **not published** (UNCONFIRMED); gate: 24 h at 120 C (brief 10.24 item 2) | 177.1630; ask Fibertex for the letter with the sample |
| Carbon, first build | Discs of a **polyester carbon pad** (R12: GreenR3 16 x 48 x 1/8 in, 104 g) | Listing: carbon-impregnated non-woven. Fibre and binder not stated | Polyester carrier (est.); cut edges shed a few grains (R12); holds only about 2 to 3 g of carbon in the cup (calc, section 4.3) | Carbon is not a food-contact polymer; it is closed in on both faces (10.16 item 3) |
| Carbon, upgrade | Mineral-bonded honeycomb disc dia 64 x 20 (KLC International sample) | Activated carbon honeycomb, cells about 1.5 mm | Binder mineral, not polymer: **UNCONFIRMED** (ask); 15 to 25 g of carbon (est.) | as above |
| Closing discs on both faces of the carbon | **Stainless 304 wire cloth, 40 mesh, 0.25 mm wire**: offcuts of purchase-list line 17 (the basket's mesh) | Maker: 304 stainless | Stops grains of 0.4 mm and larger; finer dust passes (est.). Costs about 4 to 8 Pa per disc at Medium (calc, `cart_use/cart_use_calc.py` item 4) | Stainless 304 is a usual food-equipment metal (NSF 51 practice) |
| Pack potting | **DOWSIL 748** (line 21) | Neutral cure (gives off methanol, no acid); "when fully cured and washed, meets FDA 21 CFR 177.2600"; listed in Dow's NSF 51 table; -55 to 177 C, 204 C short | One distributor says 149 C: take 149 C as the safe figure (R5). We bake it instead of washing it (the media cannot be washed): the bake drives off the methanol; the "washed" condition of the claim is not met (honest note) | 177.2600 (rubber articles for repeated use) |
| Bands (outer band on the ring, inner band on the cup, if the design uses bands) | Silicone sheet 0.8 mm, translucent, FDA (McMaster 86465K21, line 10) | McMaster: "FDA" grade, extreme temperature | Its temperature figure was not seen (UNCONFIRMED in the list) | 177.2600 |

**No glass fibre anywhere in the cartridge.** No glass or mineral fibre is in any element above: the frame is unfilled
PA12 (not a glass-bead grade), the media is polypropylene or polyester, the carbon carrier is polyester or a mineral
binder (not a fibre), the closing discs are metal wire cloth, the sealant and bands are silicone. The one element
whose maker does not say "no glass" in words is the Filtrete media, so the founder tests it:

**The lighter test (first-build media, 2 minutes, outdoors or over the sink).** Hold a 10 x 10 mm snip of the cut
media with tweezers in a lighter flame for 3 s, then let it cool on a plate.
- Polypropylene: melts, shrinks into a bead and drips, burns with a small flame, smells of candle wax; nothing is left
  but a hard bead. **Pass.**
- Polyester: melts into a hard dark bead, sooty smoke, sweetish smell. **Pass** (it is still glass-free).
- Glass fibre: a white or grey web of fine fibres stays in the flame and does not melt into a bead. **Fail: do not
  use this filter.** Test a snip from each filter you cut, before you cut strips.

### 2.2 What "food-safe" honestly means here (R12 section 4)

An air filter over a pan is not a food-contact part, and no standard rates one as "food-safe". What we can truthfully say
about this cartridge:
1. Every material in it is one that US food law allows in contact with food (polypropylene or polyester, nylon,
   silicone, stainless steel) or is closed in (carbon). The P1 frame's printed nylon has no food statement from JLC.
2. Nothing in it is glass or mineral fibre, and nothing in it can drop onto the food: the air flows up and away from the
   pan; the pack is potted at its edge; the carbon sits after the pack and is closed by wire cloth on both faces; the
   whole cartridge sits behind the basket's mesh.
3. It is changed, not washed (a washed pack does not dry inside, and oil does not wash out of it).
4. **Food cooked under P1 is not eaten** (lower-lid definition section 11). That stays.

What we must not say: "food-grade filter", "FDA approved", "NSF certified". The words for a later product page are
"made only of materials allowed in food contact; no glass fibre".

## 3. Making one cartridge (the founder, at a kitchen table)

Numbers in this section: `cart_use/cart_use_calc.py` (output `cart_use_calc.txt`). Make the three cartridges as one
batch: the cure (48 h) then runs once for all three.

### 3.1 Tools and materials

- **Tools you have:** scissors (a sharp pair for media and carbon pad, an old pair for the wire cloth), a sharp craft
  knife, a steel ruler, a fine marker, a cutting board or thick cardboard, a lamp or phone torch, tweezers, a lighter,
  the kitchen oven and a baking tray with baking paper, a few heavy books, a kitchen scale if you have one.
- **Household:** isopropyl alcohol and paper towel, wooden toothpicks or coffee stirrers (to push the sealant into
  the pleat ends), nitrile gloves, a sheet of white paper, a plate.
- **From the order:** the cartridge frames M-C10 (JLC3DP), the pleating press M-X02a (female comb), M-X02b (male comb),
  M-X02c (holding comb) (JLC3DP), the disc guide M-X01 (dia 138, JLCCNC).
- **Bought:** the Filtrete MPR 1900 16 x 25 x 1 in filters (line 18), the carbon pad (line 19), the 40-mesh stainless
  cloth offcuts (line 17), DOWSIL 748 (line 21), the 0.8 mm silicone sheet (line 10) for the bands.

### 3.2 Before the first cartridge: two tests on the media (once per filter batch, 1 h 20 min, mostly waiting)

1. **Lighter test** (section 2.1): one snip from each filter. Glass skeleton = do not use.
2. **Oven check (brief 10.24 item 1).** Fold an offcut strip about 150 x 200 mm on the press (about 10 pleats, as in
   3.4). Measure its width on the ruler (about 150 mm) and the height of its pleats (10 mm). Lay it on baking paper
   with the pleats standing. Oven at **110 C (230 F) for one hour**, preheated; if you have an oven thermometer, use
   it (a dial is often 10 to 15 C off; a hotter oven only makes the test harder). Let it cool 10 minutes.
   - **Pass:** width shrinks by 2 mm or less; pleats still stand about 10 mm; the media is still soft and matt.
   - **Fail:** shrinks more than 2 mm, glossy or glassy spots (fibres melted together), pleats lie down, holes, brown
     colour. Then do not use this media hot; tell the lead (polypropylene is near its limit; the product media is
     the answer).
   - Write the result on the filter's box.

### 3.3 Cutting the media strip from the furnace filter (first time 25 min per filter, est.)

**The strip for one pack: 150 x 940 mm** (calc: 46 pleats x 2 faces x 10.11 mm slant = 930 mm, plus 10 mm for the
ends; 150 = the 138 disc plus 6 mm a side). The 940 mm must run **across the filter's old folds** (only that direction
of the opened sheet is long enough).

1. Cut the media out of the cardboard frame: knife along the frame's inner edge on all four sides. If a wire or
   plastic grid is glued to one face, peel it off slowly; where it will not peel without tearing the media, leave that
   area out of the strips (UNCONFIRMED how the 1 in Filtrete is backed).
2. Open the pleats and lay the sheet flat under books for a night. The old creases will not vanish; they only make
   small kinks in the new pleat faces, which do not leak (est.).
3. **Check which way the folds run before you cut** (UNCONFIRMED for this filter; calc with the fold depth and pitch
   of R12, frame lip 15 mm est.):
   - **Folds parallel to the 16 in side (expected):** the open sheet is about 369 x 1,370 mm (1,190 to 1,550 for
     fold factors 2.0 to 2.6). **Cutting plan: two strips side by side**, each 150 wide across the 369 mm and 940 long
     across the folds. Left over: a lane about 65 x 940 (lighter snips, the oven sample) and two pieces about 150 x 430
     (practice folds). **One filter = two packs.**
   - **Folds parallel to the 25 in side:** the open sheet is about 597 x 850 mm, too short for 940. Then each pack is
     made of **two half-strips 150 x 480** that overlap by one pleat face (10 mm) at a fold, with a 3 mm line of DOWSIL
     748 along the overlap (it blocks about 0.5 % of the pack's face, calc 5 x 138 / 15,000 mm2). One filter then
     gives about three packs. Tell the lead: this is a second-best pack.
4. Mark the strips with the ruler and the marker on the flattened sheet; cut with the knife against the steel ruler on
   the board. Label each strip with its filter's lighter and oven results.

**Three cartridges: two filters** (four strips: three packs and one spare). The other two filters of the 4-pack are
the spares for the next batch.

### 3.4 Folding 46 pleats at 3.0 mm on the press M-X02 (10 min, est.)

1. Female comb M-X02a on the table, ridges and pins up. Lay the strip across the ridges: its 150 mm width along the
   ridges (centred on the 170 mm comb, 10 mm free at each end), its 940 mm length across them, centred, the two long
   ends lying loose on the table on both sides.
2. Male comb M-X02b onto the two dia 4 pins, teeth down. **Press it straight down with both palms, slowly (about 10
   seconds), until it sits fully home**; let the two loose ends feed in by themselves; do not hold them tight (they
   tear). The press has 50 teeth; the strip fills the middle 46 or so; the end teeth may catch only a tail.
3. Leave it pressed for 5 minutes. Lift the male comb straight up. Filtrete media is not heat-set (R12 1.4: it holds
   a crease poorly and polypropylene creeps); the product-grade polyester media is held 10 minutes in the closed press
   in a 100 C oven before it is taken out (R12 1.4; UNCONFIRMED until the first strip is folded).
4. Count the pleats while they lie in the female comb: 46 full pleats in the middle. Cut off the extra tails with
   scissors at the top of a fold.

### 3.5 Cutting the disc and setting the pack into the ring (10 min, est.)

1. Leave the pack in the female comb (its ridges hold the pitch). Lay the disc guide M-X01 (dia 138) on the pack,
   centred on the comb's pin holes (by eye: equal overhang at the four pleat ends). Hold it down flat with one hand.
2. Cut down along the guide's edge with the knife, blade vertical, in short sawing strokes, through the full 10 mm of
   the folds until the tip touches the ridges. Do it all round in one go, then lift the offcuts away.
3. Wipe the inside of the ring M-C10 with isopropyl alcohol and let it dry (2 min): the sealant needs a clean face.
4. **Put the pack into the ring from the flange side (the dirty side).** The spokes cover the other side, so this is
   the only way in (request 8.5 item 1). Hold the ring flange-down over the pack in the comb and lower it over the
   pack; the pack's top folds come to rest against the spokes (and their pleat ribs, from the design). Hold the comb to
   the ring, turn the two over together, lift the comb off: the pack now lies in the ring, dirty face up.
5. Lay the holding comb M-X02c on the dirty face, its bars in the folds, its ring on the flange (from the design:
   the holding comb must fit the flange side of M-C10). It keeps the pitch while the sealant cures.

### 3.6 Potting the pack's edge with DOWSIL 748 (20 min, est., plus 48 h cure and a 2 h bake)

Why: every pleat ends at the ring's wall, twice (92 pleat ends). Air must not pass round the media's cut edge
between the pleat and the wall. The sealant fills the last 3 mm of every pleat at the wall and bonds the media's cut
edge to the wall, on both faces.

1. Gloves on. Cut the tube's nozzle so that its opening is about **2 mm**. Practise one bead on scrap first.
2. **Dirty face (holding comb side) first.** Point the nozzle at the corner between the pack and the wall. Run a
   continuous bead about **3 mm thick** round the whole wall (434 mm), pushing the nozzle tip into each pleat end that
   opens towards you so that sealant goes into it. Then go round once more with a toothpick, pushing the sealant
   **3 mm in from the wall and down into each pleat end**, and smoothing it into a fillet against the wall.
3. **Keep the sealant off the pleats:** the potted band must stay within **3 mm of the wall**. Each mm more blocks
   about 3 % of the pack's face (calc: a 3 mm band takes 8.5 % of the 138 disc, 4 mm 11.3 %). Keep the nozzle pointed
   at the wall, not at the pack. A smear further in is lifted off at once with the toothpick's tip; do not wipe it
   (wiping pushes it into the media).
4. Wait 30 minutes (the sealant skins over; est.). Turn the ring over, rest it on its flange edge on the holding comb.
5. **Clean face** (the spoke side): sealant into each pleat end at the wall with the nozzle and the toothpick, between
   the spokes, **filled flush with the tops of the folds, no bead standing proud.** Measured on the r3 model: the cap's
   underside lies 2.95 mm above the pack's top at r 66, **0.06 mm at r 68** and sits on the frame at r 69.6; a proud
   fillet would be squashed by the cap. Where a spoke meets the wall, work the sealant round its root. No sealant on
   the spokes' tops (request 8.5 item 7).
6. **Sealant used: about 12 ml per cartridge** (calc: a 3 mm band in the voids of the pleats plus two fillets);
   three cartridges about 35 ml plus waste: one 90 ml tube.
7. **Cure:** lay the ring flat, holding comb still on, in a dry room at room temperature (18 to 25 C), not in a closed
   box (the sealant cures with moisture from the air). DOWSIL 748: a one-part silicone of this kind cures about 3 mm
   per 24 h (R12 4; Dow's own figure for 748 UNCONFIRMED: read the tube's data sheet). **48 h** for the 3 to 5 mm deep
   pot. Then take the holding comb off and **bake the cartridge 2 h at 60 to 70 C** in the oven (drives off the
   methanol of the cure; R5 section 3). Methanol smell while curing is normal: ventilate.
8. **No cartridge goes into the lid before the 48 h and the bake.** Its first run is a warm run without food.

### 3.7 The carbon and closing the cup (10 min, est.)

1. **Carbon pad discs (first build).** The pad found in R12 is 3.2 mm (1/8 in) thick: **six discs** make the 20 mm
   stack (19.2 mm uncompressed). If the pad that arrives is about 10 mm thick, two discs. Draw round the **outside of
   the cup** (dia 66.7) on the pad with the marker and cut on the line: the disc is 2.4 mm larger than the cup's bore
   (64.3), so it squeezes in and leaves no gap at the wall for air to slip past. Work over the white paper; shake
   each disc over the bin to drop loose grains.
2. **Two wire-cloth discs, dia 64.0**, from the offcuts of the basket's 40-mesh cloth (line 17): draw round the cup's
   grid ring (from the design: outside = the cup's bore) or a 64 mm template, cut with the old scissors, rinse under
   the tap (washes off cut wire bits), dry.
3. Stand the cartridge on its flange, cup up. One wire disc onto the cup's grid floor. Push the carbon discs in one
   by one with two fingers, each flat, no fold at the edge. The second wire disc on top. Snap the grid ring in until
   it clicks (from the design). Nothing may stand above the cup's top edge.
4. **Honeycomb upgrade:** one honeycomb disc (dia and edge seal from the design) instead of the pad discs, the same two
   wire discs. Blow its cut faces clean outdoors before it goes in.

### 3.8 The bands (5 min, est.)

Cut from the 0.8 mm silicone sheet (line 10), width from the design. **Outer band on the ring:** about 442 mm long
(2 pi x 70.4): longer than the 305 mm sheet, so **two pieces of 221 mm** butted end to end in the ring's groove (as G7
in r3). **Inner band on the cup** (if the design uses a band and not printed lips): about 210 mm (2 pi x 33.35), one
piece. Stretch each slightly into its groove; a dot of DOWSIL 748 under each joint (fit the bands before the cure in
3.6 so that one cure does both).

### 3.9 Check of the finished cartridge (5 min)

| Check | How | Pass |
|---|---|---|
| Edge seal | Hold a lamp or phone torch behind the cartridge and look at the pack from the dirty side, slowly round the whole edge | The media glows evenly; **no bright line or point at the wall**, none where a spoke meets the wall. A bright point is a gap: fill it with 748 and cure again |
| Pleats | Look along the pleats | Even pitch; no pleat lying down; no tear |
| Nothing loose | Hold it by the ring over the white plate and shake hard for 5 s; then again | No rattle; on the second shake **no grain on the plate** |
| Bands | Run a finger round | Both lie in their grooves; joints closed |
| Mass | Kitchen scale (if you have one). Write the mass on the flange with the white paint pen (line 28) | About frame + 30 to 35 g (est.: media 5 to 9 g, sealant 12 g, pad 4 g, two wire discs 8.5 g). **Weigh it again when it comes out used:** the gain is the grease it caught. This is the founder's best measurement of the cartridge's life |
| Fit | Into the lid (section 4), basket on | Goes in one way, seats, basket clicks on |

### 3.10 Time per cartridge (est.)

| Step | First cartridge | In a batch of three, each |
|---|---|---|
| Tests on the media (3.2) | 20 min work + 1 h oven | once per batch |
| Cut media (3.3) | 25 min | 12 min (two strips per filter) |
| Fold (3.4) | 15 min | 10 min |
| Disc and into the ring (3.5) | 15 min | 10 min |
| Pot (3.6) | 30 min | 20 min |
| Carbon and cup (3.7) | 15 min | 8 min |
| Bands (3.8) | 10 min | 5 min |
| Check (3.9) | 5 min | 5 min |
| **Hands-on** | **about 2 h 15 min** | **about 70 min** |
| Waiting | 48 h cure + 2 h bake | the same, once for all three |

## 4. Changing the cartridge (the cook)

### 4.1 What the cook can reach: measured on the r3 model

`cart_use/measure_r3_lid_fast.py` (output `measure_r3_lid_fast.txt`, picture `r3_lid_section_cartridge.png`) cuts
the r3 lower lid along vertical lines at 17 radii. What it shows for the cook's hands:

- **The spokes cannot be the handle.** They run in the clean plenum, between the pack's top (z -21.06) and the cap's
  underside (z -14.6 at r 40, -17.1 at r 68): on the far side of the pack. In the upturned lid with the basket off,
  the cook sees only the pack's dirty face (a full disc dia 138), the ring and the flange. To reach a spoke the cook
  would have to push a finger through the pack. **The baseline's "lift it by two spokes" does not work; a grip on
  the dirty side is needed** (request 8.5 item 2).
- **What is there today:** a slot **3.0 mm high** between the end of the cap's skirt (z -27.0) and the top of the
  flange (z -30.0), **2.6 mm deep** (r 70.4 to 73.0), open all round when the basket is off. A fingernail goes in and
  levers the flange out. It works (est.), but not well with greasy fingers.
- **Room for a grip under the pack:** from the pack's dirty face (z -31.0) to the basket's inner face: **4.6 to 5.5
  mm** from r 50 to r 73 (basket z -35.65 to -36.5), **11 mm** inside r 41 (dish floor z -42.0). So a tab at the wall
  can stand at most about 3.5 mm proud (1.0 clear of the basket); a knob in the middle could stand about 8 mm.

**The grip the making-and-use side asks the design for (recommendation, the design decides):** two **pinch tabs** on
the ring's dirty-side edge at 90 and 270 degrees, each about 12 mm wide, 2.0 mm thick (10.15: no load-carrying nylon
under 2.0), standing 3.5 mm proud of the flange face, lying over the potted band (r 66 to 69: that band carries no
air anyway, so the tabs block nothing). A thumb and a middle finger reach both (138 mm apart; an adult hand spans about
180 mm). The fingernail slot stays as the second way. Option B, a knob in the middle (8 mm) on a post through the
pack, punctures the media and needs a separate part: not recommended.

### 4.2 The cook's steps (bare hands, about 1 minute)

1. **Fan off, lid cool**: wait 10 to 15 minutes after cooking (the cap and basket run at 72 to 104 C, est.).
2. Lift the lid by the head; set it **upside down in the bowl with a towel** (the stand of the guide), on the counter
   beside the sink.
3. **Basket off:** both hands on the basket's rim, pull it straight up out of the upturned lid. It takes a firm pull,
   **36 to 74 N** (like 4 to 7.5 kg; baseline), about like pulling a tight lid off a plastic food tub. Put it in the
   sink to wash (section 6).
4. **Cartridge out:** thumb and middle finger on the two pinch tabs (or a fingernail in the slot under the cap's
   skirt at two opposite places), lift it straight up. It comes out pack first, cup last; keep it level so that
   nothing drops into the lid. Grease is on the pack's face you see: do not touch it.
5. **Old cartridge straight into a plastic bag, into household waste.** Do not wash it, do not blow it out, do not
   reuse the pack: oil does not wash out of the media, a wet pack does not dry inside, and washing removes nothing from
   the carbon. (The frame of the first build is printed nylon soaked with grease: it is not reused either; section 7.)
6. Wipe the cap's underside and the chimney's mouth with a paper towel (section 6, row "cap's inside").
7. **New cartridge in:** take it out of its bag, cup first into the chimney, **the key at its mark** (from the design;
   it goes in one way only). Push it down with flat fingers on the flange until the flange lies flat all round.
8. **Basket on:** notches over the keys, push until it clicks.
9. **Reset the counter** (section 5): plug in the charger and hold the button 5 s; the light sweeps once.

**How the cook knows it is seated:** the flange lies flat and level, the same height all round, its key in the
notch; pressing on the flange moves nothing; the basket goes on fully and clicks. **If the basket does not go fully on,
the cartridge is not home or is turned wrong: take it out and try again; never force the basket.** (That the basket
cannot be pushed home without a cartridge, or shows it plainly, is the design's job: baseline "cannot be left out
unnoticed".)

**Nothing falls onto the lid (lead's note C4):** the pack is potted at its edge, the carbon is closed by wire cloth on
both faces and the cup's grid ring, and the cartridge leaves pack face up. The first-build pad discs can drop a
grain or two from their cut edges when new; that is why each disc is shaken off in 3.7 and the cartridge is shaken in
3.9 before it is used.

### 4.3 How often: 20 hours of fan running at Medium (brief 10.24 item 5)

The counter says when (section 5). The reasoning, in numbers (`cart_use_calc.py` item 5; every input est.):

| What wears out | How it was estimated | At 20 h | What sets the life |
|---|---|---|---|
| **Carbon** (smell) | R12 3.1: carbon holds 2 to 4 % of its mass of cooking smells (aldehydes) when hot; frying gives off about 0.2 to 1 mg/min of them, nearly all caught by a sealed lid | Honeycomb 15 to 25 g: **5 to 80 h, central 15 to 25 h**. Pad stack (first build, about 2 to 3 g): **1 to 10 h, central 3 h** | **The carbon sets the life.** 20 h fits the honeycomb. Cross-check (R12): a hood's several-hundred-gram carbon lasts 120 to 150 h; an air-fryer pad of a few grams about 13 h |
| **Pleat pack** (grease) | Fine smoke reaching the pack 1 to 5 mg/min of frying (est.); the discharged media catches 30 to 60 % of its mass | **4 to 40 g per m2** of media at 20 h (0.4 to 3.6 g on the 0.09 m2 pack); 8 to 80 g/m2 at 40 h | Below the 63 g/m2 dust-holding figure of the product media (Fibertex, for test dust) at 20 h; oil is a liquid that films the fibres, so the pressure may rise faster than with dust (UNCONFIRMED: P1 measures it) |

**What shortens it:** frying, searing and stir-frying at high heat; bacon, fish, curry and spices (strong smells);
smoking oil; a basket mesh that was not washed (more grease reaches the pack); a gas hob (hotter fumes: carbon holds
less). **What lengthens it:** boiling, steaming, simmering (mostly water vapour, which passes and is not caught).
Steam does not load the pack (est.: at 87 to 104 C the air stays above its dew point at the filter).

**First-build cartridges (pad carbon): expect the smell to come through after about 3 hours of frying** (calc,
range 1 to 10 h), long before the counter's 20 h. The particle pack is still good then. For the founder's tests this
is fine: the smell test (R12 6.5 item 4: after 10, 20 and 30 h; for pad carbon after 2, 5 and 10 h) and the weight
gain (3.9) set the real number. The honeycomb upgrade is what makes 20 h true (question 8.6 item 2).

### 4.4 Signs before the counter says so

1. **Smell at the exhaust seam** while cooking (hold your nose 20 cm from the seam on the side): the carbon is used up.
   The clearest sign, and the first one to come.
2. **Less air:** the air coming out of the seam feels weaker on the back of the hand, and steam or smoke starts to
   escape at the rim or puffs out of the fresh-air gap. The pack is loaded with grease.
3. **The fan sounds different:** the fan keeps its speed (the driver holds it), so it does not "labour"; with a
   blocked pack the rush of air gets quieter and a higher whine stands out (est.).
4. **The pack looks brown and glossy all over** when the basket is off (spots are normal; a glossy face is oil).
5. Founder only: **the cartridge weighs more** than its mass written on the flange (3.9). The weight gain at the change
   is the number that sets the life for later cartridges.

## 5. The firmware rule

For the firmware job (brief 10.16 item 5, 10.24 item 5). The light's pattern and the button gesture belong to the head
definition (`R4_head.md`); this section says what the rule needs from them.

**What is counted: fan running time, weighted by the speed's air flow, in "Medium hours".** Each second the fan runs
adds 4 at Low, 5 at Medium, 7 at High (the flows 4.0 / 5.1 / 7.2 L/s rounded to whole numbers, Medium = 5). Every
mode that runs the fan counts (bench and gas tests too). **"Change filter" is due at 360,000 units = 20 h at Medium**
(about 25 h at Low only, 14 h at High only; calc, `cart_use_calc.py` item 6).

Why weighted, not plain hours (decided):
1. The cartridge catches what the pan gives off, and cooks choose High for the cooking that gives off most grease and
   smell (frying, searing) and Low for simmering, which gives off mostly steam. The speed is the firmware's only clue
   to how dirty the cooking is (no sensors, brief 10.12).
2. At High the air passes the 20 mm of carbon in about 9 ms instead of 13 ms at Medium (calc, item 4), so smell gets
   through a part-used carbon sooner.
3. Plain hours would let a cook who always fries on High run a used-up cartridge about 40 % longer; Low-only users
   change about 20 % sooner than needed, which is the safe side.
4. It costs nothing: one table of three integers.

**Storage.** The count is a 32-bit number in the head board's non-volatile memory, written at every switch-off and
every 10 minutes of running (so a flat battery loses at most 10 minutes; about 120 writes per cartridge, harmless).
It stops at its top value, it never wraps round to zero.

**The sign.** From 360,000 units on, the light shows "change filter" **at every switch-on (for about 3 s, before the
speed shows) and at every switch-off (about 3 s)**, never while the cook is reading the speed. What the rule needs from
the head definition's light (it chooses the pattern):
- clearly different from the speed display (one, two, three steady white segments) and from the battery and fault
  signs (amber, red);
- seen in a lit kitchen from 1 m;
- suggestion: all three segments pulse slowly three times (1 s on, 1 s off).

**Reset after a change.** Brief 10.24: a long press with the lid off the pan. The firmware cannot sense whether the lid
is on a pan (no sensors). **Recommendation: the reset works only while USB-C power is plugged in** (the fan cannot run
then, so a long hold can never be mistaken for the 0.6 s start or the 2 s stop of brief 10.19 item 2): hold the button
**5 s**; the light confirms with one sweep round the segments; the count goes to zero. The guide says: "after a new
cartridge, plug in the charger and hold the button for 5 seconds". The head definition decides (question 8.6 item 3).
A reset without a change cannot be detected; the guide says not to.

**If the cook ignores it.** The fan always runs normally: the firmware never slows or stops the fan for a due filter
(a lid without suction pushes steam and fumes out at the rim, which is worse than a tired filter). At **720,000 units
(40 h at Medium, twice the value)** the sign is also shown once every 10 minutes while the fan runs, as "overdue". No
other consequence.

**The value is one constant** (`FILTER_DUE_UNITS = 360000`), so that the founder's smell and weight tests (sections
4.3 and 3.9) can change it in one line. For the first-build cartridges with the thin pad carbon, see section 4.3 and question
8.6 item 2.

## 6. Cleaning every part that gets dirty

Brief 10.16 item 6. The cook takes off **the basket and the cartridge** by hand, and twists the **upper lid** off (30
degrees, brief 10.17). Everything else stays on; the nozzle ring, the guard and the sleeve are the founder's.

**Three rules for every part:**
- **Anodised aluminium never goes in a dishwasher** (basket, cap, nut, hub, rim): dishwasher detergent is strongly
  alkaline and hot, and it dissolves the anodised layer: the part turns chalky grey, then the bare aluminium pits
  (est., common experience with anodised cookware). No oven cleaner, no bleach, no steel wool or scouring powder
  either (they scratch or etch it). Hot water, dish soap, a soft brush.
- **Printed nylon (MJF PA12) is washed by hand.** Its surface is porous and takes up grease and detergent (R1), and
  the black dye may fade; the dishwasher has not been tried (UNCONFIRMED). The cartridge's frame is not washed at all.
- **The upper lid (drum and head) never meets running water**: it holds the boards, the battery and the motor. It is
  wiped with a wrung-out cloth only, held so that nothing runs inside.

| Part | Gets dirty with | How it comes off | Dishwasher / hand wash / wipe | Must stay dry? | How often |
|---|---|---|---|---|---|
| **Basket M-K01 with its bonded mesh BP-28** (anodised 6061, 304 mesh bonded with RTV108) | Grease spatter and the oil droplets the mesh catches (it is the first thing the fumes meet); steam water with fat; food bits in the dish | Pulled off by hand (36 to 74 N), no tool | **Hand wash**: hot water and dish soap, a soft dish brush on both faces of the mesh and through the slots; heavy grease: soak 15 min first. Rinse, shake, towel. Not in the dishwasher (anodised) | Dry before it goes back (water in the mesh blocks air and drips onto the cartridge): towel, then 30 min in the air | **After every cook** |
| **Glass dome M-D01, inside** (the food side) | Steam water with fat, spatter | Stays on | **Wipe**: warm soapy cloth, damp cloth, dry towel. The glass with its rim is one assembly that does not go in the dishwasher or under the tap (anodised rim, bonded silicone, the rim's hollow band, the hub's air passage) | It may get wet on its faces; not soaked | After every cook |
| **Glass dome, outside** | Kitchen grease film, fingerprints, steam drips | Stays on | **Wipe**: soapy cloth or glass cleaner sprayed on the cloth, never at the head | - | Weekly |
| **Rim with its pan silicone S1** (seat ring, top ring; `R4_rim.md` may change them) | Grease and food on the silicone where it sits on the pan; spatter on the seat ring | Stays on | **Wipe**: warm soapy cloth, a soft brush on the silicone's face; do not lift S1's edge. If water got into the rim's band: stand the lid on its edge for a minute | Not soaked | After every cook |
| **Nut M-H02 and cap M-C01 faces under the glass**, with the cord S5 in the cap's skirt | Steam water with fat, spatter | Stay on (the cord too) | **Wipe**: soapy cloth; an old soft toothbrush round the nut's posts and lumps. With the basket off, the cap's skirt and the cord's groove are open: wipe them too | Not soaked | After every cook |
| **Nozzle ring M-C02** (acetal or PEEK) and its 2.0 mm slot | Fat at its lip; fumes that rise into the slot while the fan is off (est.) | Stays on (founder's) | **Wipe** its face; the toothbrush along the slot between the ribs; never prise it. Founder: if a 1.8 mm pin no longer enters the slot (lower-lid definition 11.2 step 17), the ring comes off and is washed by hand | - | Wipe after every cook; brush weekly; pin check monthly (founder) |
| **Cartridge M-C10, outside** | Grease on the pack's dirty face | Lifted out by hand (section 4) | **Not washable.** Wipe a greasy flange with a dry paper towel when changing; never wet the cartridge | **Yes** | Changed at the counter (20 h at Medium) |
| **Cap's inside**: its underside over the pack and the chimney's bore (the cup's seat) | A light film of what got through the pack | Reachable when the cartridge is out | **Wipe** with a dry or barely damp paper towel | **Dry before the cartridge goes back** | At every cartridge change |
| **Hub's top and lock features** (lugs, ramps and dimples, base ring; `R4_joint.md`) | Kitchen dust, a grease film from the kitchen air, steam when the fan is off | Seen when the upper lid is twisted off | **Wipe** with a damp cloth; a cotton bud in the dimples and under the lugs; dry | Dry before the upper lid goes back | Monthly, or when the twist feels gritty |
| **Drum's inlet gap** (fresh air, just above the glass) and the dark ring seen through it | Kitchen dust and lint, a grease film | Stays on (upper lid) | **Dry brush** (a clean soft paintbrush) round the gap; a wrung-out cloth on its outer edge | **Yes** (upper lid) | Monthly |
| **Inlet guard M-F01** (304 stainless, 511 holes) | Oily film from the smoke that gets through the filter; drips when the fan stops (est.) | Upper lid off, held **upside down** | Cook: **wipe** in place with a cloth and a drop of dish soap, then a damp cloth, then dry, the upper lid upside down so nothing runs into the fan. Founder: sleeve and guard out (below): the guard can go in the **dishwasher** (plain stainless, no anodise) or be hand washed | The upper lid behind it: **yes** | Wipe monthly; founder wash every 3 months (est.) |
| **Inlet sleeve M-F02** (PA12) with its sponge ring | As the guard | Founder: unsnaps from the drum's three hooks with a fingernail (r3; confirm in `R4_joint.md`) | **Hand wash** the sleeve (printed nylon); **wipe** the sponge ring only (it holds water) | Dry before refit | Every 3 months (est.) |
| **Fan wheel M-FW02** (PA12) | A thin oily film and carbon dust from the cartridge (est.) | **Cannot be reached by the cook.** With the guard out, only the wheel's eye (throat dia 52) is open | Founder: a cotton bud with soapy water, then a damp bud, then a dry one, into the eye; the blade passages under the shroud cannot be reached (**finding F-1**) | Yes (motor and fan board behind it) | Look with a torch through the guard every 3 months |
| **Drum's inside and the exhaust seam** (M-FW01, the seam's lips) | Oily film at the seam's lips (est.) | Seam: from outside. Inside: **cannot be reached** (**finding F-2**) | **Wipe** the seam's lips; cotton buds into the seam | **Yes** | Monthly |
| **Head's outside** (cap, light ring, button, USB cover) | Fingerprints, kitchen grease | Stays on | **Wipe** with a wrung-out cloth and a drop of dish soap, then dry; USB cover closed; no spray | **Yes** | Weekly |

### 6.1 After each cook (about 2 to 3 minutes of work)

1. Fan off, wait 10 to 15 minutes; lift the lid by the head; upside down in the bowl with the towel.
2. Basket off, into the sink: soapy water, brush both faces of the mesh, rinse, shake, towel, leave it to dry.
3. In the upturned lid: soapy cloth over the glass's inside, the nut and cap faces, the nozzle ring's face and the rim's
   silicone; then a damp cloth; then a dry towel. Do not wet the cartridge's pack.
4. Lid right way up on the counter: wipe the glass's outside and the head with a wrung-out cloth.
5. Basket back on once it is dry.

### 6.2 Deeper clean (monthly, or every 10 h of cooking)

1. The routine above; the basket soaked 15 minutes in hot soapy water first.
2. Cartridge out (section 4): wipe the cap's inside and the chimney's bore dry; look at the pack (4.4 sign 4); cartridge
   back in, or a new one.
3. Toothbrush along the nozzle slot.
4. Upper lid off (30 degrees anticlockwise seen from above), set on a towel. Wipe the hub's top and lock features; dry
   brush round the drum's inlet gap; holding the upper lid upside down, wipe the guard; cotton buds into the exhaust
   seam from outside.
5. Founder, every 3 months (est.): sleeve and guard out and washed; a torch through the wheel's eye; the nozzle pin check.
6. Everything dry before it goes back together.

### 6.3 Places that cannot be reached for cleaning (findings for the design)

| ID | Place | Why it matters | What would remove it | Recommendation |
|---|---|---|---|---|
| **F-1** | The fan wheel's blade passages (under its shroud) | Every bit of smoke that gets through the filter passes them; a film builds up and adds mass on one side (balance) (est.) | A wheel that comes off its motor by hand (for the product), or a guard and sleeve that come out by hand so that at least the eye can be wiped (P1, if they still do in r4) | P1: founder opens the drum (its screws) if a film shows; the product: wheel removable by hand. Lead to rule (10.16 item 6 says "redesigned") |
| **F-2** | The drum's inside (round the wheel, behind the seam's lips) | As F-1, less flow speed: deposits less (est.) | A lower drum that comes off with the twist-lock (the product) | As F-1 |
| **F-3** | The fresh-air passage inside the hub (from the inlet gap down to the nozzle) | With the fan off on a hot pan, steam and fumes rise through the nozzle into the hub and out of the inlet gap (est.): grease can build up where nobody can reach | Use: **fan on before the lid goes on the pan and until it comes off** (guide rule). Design: none cheap | The guide rule; the founder looks into the inlet gap with a torch at every deep clean |
| **F-4** | Between the nozzle ring's bore and the cap's land, and the six pads S4 | Grease can creep into the ring's sliding fit and stiffen it | Founder takes the ring off (lower-lid procedure) | Founder's pin check monthly |

The clean plenum (cap's underside) and the chimney's bore, closed in r3, are now reached at every cartridge change.

## 7. The product's cartridge

What a factory would make (from R12 section 5; the design definition fixes the frame material, brief 10.24 item 6;
this is the making-and-use side's proposal):

| Element | Product version | Why |
|---|---|---|
| Frame | **Injection-moulded, unfilled PBT** (polybutylene terephthalate), black; one part with ring, spokes, cup, key and two pinch tabs; the cup's top grid a second small moulding that snaps in | 87 to 104 C fumes (est.): PP homopolymer is good only to about 100 to 110 C unloaded (R12 6.4: margin too small). Heat-stabilised PA grades that hold 100 C are mostly **glass-filled**, which 10.16 item 1 forbids; unfilled PA6 takes up 2 to 3 % water and grows about 0.5 % (0.7 mm on dia 146, est.), which upsets the seals. Unfilled PBT holds about 120 C long-term and takes up little water (est., recalled); its polymer is in 21 CFR 177.1660 (recalled). Fall-back: heat-stabilised PP if P1 measures 95 C or less at the cartridge |
| Pleat pack | Fibertex Pleatex E-Flow 100S35NP0 (or Ahlstrom Flow2Save PM180), pleated from the roll on a blade pleater at 3.0 mm, the pitch held by ribs moulded in the frame (no EVA hot-melt beads: they soften at 55 to 70 C, R12 5) | Glass-free, uncharged media keeps its efficiency in oil (R12 1.3) |
| Pack into frame | **Potted at its edge with a two-part, heat-cured silicone** (food-contact grade, 21 CFR 177.2600), dispensed by a meter-mix machine, cured in minutes in a tunnel oven | Polyurethane potting is good to about 100 to 120 C (R12 5): at our limit. Silicone has 70 K margin and the same food rule as P1's DOWSIL 748 |
| Carbon | **Mineral-bonded honeycomb disc** dia 64 x 20 (15 to 25 g of carbon, est.), pressed into the cup | Most carbon at the least pressure loss, sheds nothing (R12 3) |
| Closing both faces of the carbon | A polyester spunbond scrim heat-staked to the cup on each face, or the cup's own moulded grids plus fine stainless mesh as in P1. The scrim's pressure loss at about 1.6 m/s must be measured first (UNCONFIRMED; a fine scrim there could cost tens of Pa) | 10.16 item 3 |
| Seals | A separate moulded silicone ring (LSR) pressed into the frame's groove; the cup's seal as moulded lips | A moulded-on TPE softens at 100 C; LSR onto PBT in one shot needs special grades (est.) |
| Pull | Two pinch tabs moulded on (section 4.1); the key moulded on | The cook's grip |
| Packaging | Each cartridge **sealed in a polyethylene bag** (activated carbon takes up household smells while it waits), three in a printed carton with the change steps and "plug in, hold the button 5 s" on the back; date of manufacture on the bag | Carbon kept fresh; the reset step in the cook's hand |
| Line | Pleat, cut disc, place in frame, pot, cure, press carbon in, stake scrims, fit ring, visual check, flow check of one in 50 on a bench, bag, carton | |

**Cost (est., `cart_use_calc.py` item 7, R12 section 5's lines plus the changes above):**

| | 1,000 cartridges | 10,000 cartridges |
|---|---|---|
| Per cartridge, without moulds | **USD 2.6 to 4.3** | **USD 1.1 to 1.9** |
| Moulds (frame USD 8,000 to 15,000, silicone ring 3,000 to 5,000, est.) | + USD 11 to 20 per cartridge if paid on the first 1,000 | + USD 1.1 to 2.0 if paid on 10,000 |
| **Retail, pack of three** | | **USD 27** (est.; R12: USD 25 to 30 is in line with replacement filters at USD 10 to 25 each). At 10,000 it is 2.3 to 8 times the factory cost of the three, mould paid or not |

**What it costs the cook to run (calc, life 20 h, USD 27 a 3-pack):** fan 2 h a week: about USD 47 a year; 4 h a week:
about **USD 94 a year**; 7 h a week: about USD 164 a year. A range-hood owner pays roughly USD 60 to 160 a year for
carbon filters (R12 2: changed every 3 to 6 months; their prices are not in R12, est.). At 40 h the cook's cost halves.
**A longer life is worth more to the product than a cheaper cartridge** (question 8.6 item 9).

**What P1 must measure before the product cartridge is fixed:**
1. **Life:** smell breakthrough against Medium-hours (the founder's smell test at 2, 5, 10 h for pad carbon; 10, 20,
   30 h for honeycomb) and the weight gain of each used cartridge (3.9).
2. **Pressure loss** of a new and a used cartridge, and of the carbon stack with its two wire discs, at Low, Medium,
   High (the fan's speed and the air at the seam; the R5 test rig if it is built).
3. **Temperature at the cartridge** in real cooking (a kitchen probe thermometer pushed into the exhaust seam reads
   about the air that left the carbon, est.): it decides PP against PBT.
4. **Shape and seal after heat:** a used cartridge's lamp test (3.9) and whether the PA12 frame or the bands moved.
5. **Edge leaks:** incense smoke under the basket with the fan on Low; no smoke at the pack's edge when the basket is
   off and the cartridge is looked at against a lamp afterwards (no brown line round the edge on the clean side).
6. **Carbon shedding:** a white paper towel held at the exhaust seam for 10 minutes on High with a new cartridge: no
   black specks.
7. **The change by real hands:** time, how hard the lift-out is with greasy fingers, whether anything drops.
8. **Media in heat:** the oven check and a look at the pack after the first cook (brief 10.24 item 1).

## 8. Closing sections

### 8.1 Purchase-list lines (three cartridges)

For `proto/order/PURCHASE_LIST.md` lines 17 to 21 (the purchase-list job writes them; the links are R12's, read in
search-result text only, no shop page opened). **Line 18's present text ("the r3 MERV 13 furnace filter ... withdrawn:
do not buy them") is wrong under brief 10.24 item 1 and must be replaced.**

| # | Part: what to match | Need / **buy** | USD | Main link (exact page) | Confirmed | Alternate | Check when it arrives |
|---|---|---|---|---|---|---|---|
| 18 | **Filter media, first build: 3M Filtrete MPR 1900 Healthy Living Ultimate Allergen, 16 x 25 x 1 in, 4-pack** (polypropylene, no glass named: lighter test per filter). Media for 3 packs = 2 filters; 2 filters spare | 2 filters / **1 four-pack** | 80 to 96 (48 to 57 on Amazon, page not found) | [Staples product 24592649](https://www.staples.com/filtrete-high-performance-air-filter-16-x-25-x-1-4-pack-1900-mpr/product_24592649), USD 95.79 | Search result only (R12); page not opened | [Walmart 55588972](https://www.walmart.com/ip/55588972), USD 79.57 to 83.98 | Label MPR 1900 and 16 x 25 x 1; **lighter test** on a snip (section 2.1); which way the folds run (3.3) |
| 18b | **Product-grade media: sample requests, not a purchase**: Fibertex Pleatex E-Flow 100S35NP0 (fibertex@fibertex.com), Ahlstrom Flow2Save F2S-PM170 / PM180 (filtration@ahlstrom.com), HIFYBER (info@hifyber.com); ask for 1 m of roll width, composition, highest continuous temperature, discharged efficiency, food-contact letter (R12 6.1) | 1 m each / **free (est.)** | 0 | e-mail the same day | - | - | 24 h at 120 C oven gate (10.24 item 2) |
| 19 | **Carbon pad, first build: cut-to-fit activated-carbon pad, polyester non-woven, about 3 mm (1/8 in), 16 x 48 in** (GreenR3, 104 g). **Not the polyurethane-foam pad** | 18 discs (6 a cartridge) / **1 sheet** (108 discs) | 15 (est.) | **Exact Amazon page not found (UNCONFIRMED):** R12 saw the listing only on a mirror ([desertcart 355062831](https://www.desertcart.co.za/products/355062831-carbon-filter-cut-to-fit-carbon-pad-16-x-48)); the purchase-list job finds its /dp/ page | Search result only (mirror) | Tommy At Home cut-to-fit carbon pad 16 x 48 in, 110 g ([desertcart mirror 253597089](https://www.desertcart.sg/products/253597089-tommy-at-home-cut-to-fit-carbon-pad-pre-filter)); same doubt | Tears like felt, not like sponge; black; about 3 mm on the ruler |
| 19b | **Honeycomb carbon, upgrade: sample request**, KLC International, mineral-bonded honeycomb, a disc dia 64 x 20 or a block 100 x 100 x 20 ("mineral or carbon binder, no polymer") | 3 discs / **sample** | 0 to 30 (est.) | [KLC honeycomb page](https://www.klcintl.com/air-purification-materials-honeycomb-activated-carbon-particles) (B2B) | Search result only | Made-in-China honeycomb makers (R12 3) | Binder stated mineral; cells about 1.5 mm |
| 17 | Stainless wire cloth 40 mesh (unchanged): the **six closing discs dia 64** (2 a cartridge) come from the offcuts of the two 12 x 12 in pieces (template E takes 112 x 123 of each) | no change | - | as the list | - | - | - |
| 21 | DOWSIL 748, 90 ml tube: **buy 2** (was 1). Three cartridges take about 35 ml plus practice (calc 3.6); an opened tube cures in its nozzle in some weeks (est.), so the second stays sealed for the next batch | 1 / **2** | 36 | as the list (Ellsworth) | as the list | as the list (Applied 101915578) | Label 748; expiry 6 months or more away |
| 10 | Silicone sheet 0.8 mm (unchanged): also the cartridges' bands (each: two 221 mm pieces outside, one 210 mm inside; width from the design). About 10,000 mm2 for three cartridges of the 93,000 mm2 sheet (calc at 5 mm width) | no change (check with the design's widths) | - | - | - | - | - |

Not on the purchase list (the order): **frames M-C10, JLC3DP MJF PA12 black: 4** (three cartridges and one for practice
and the sealant test; question 8.6 item 5). Household: isopropyl alcohol, toothpicks, nitrile gloves, zip bags (the
spare cartridges are kept sealed: the carbon takes up kitchen smells while it waits).

### 8.2 Changed assembly and use steps for the guides

`proto/guide/ASSEMBLY.md` and the lower-lid definition 11.2 (written by the documents job; brief 10.22 names two new
guides, `FILTER_CARTRIDGE.md` and `CLEANING.md`):
- **ASSEMBLY step 11 / 11.2 step 12 (cap):** delete "the two 67 mm discs cut from the carbon pad, in their G8 wrap,
  pushed up to the three plug stops" and the three dabs of sealant: the carbon is now in the cartridge.
- **ASSEMBLY step 13 / 11.2 step 14 (filter):** replace by "Make three cartridges: `FILTER_CARTRIDGE.md`" (this file's
  2.1 lighter test, 3.2 to 3.9). The frame M-C04 and the band G7 of r3 go.
- **ASSEMBLY step 16 / 11.2 step 17:** stays as the cap's lock into the nut (20 degrees); add a new step after the
  basket's cord: "Cartridge in: section 4.2 steps 7 and 8".
- **11.2 step 18 (final list):** "cartridge (pack, carbon, bands) seated, basket clicks" replaces "carbon; frame with pack".
- **11.2 step 19:** the first warm run without food after the cartridges' 48 h cure and 2 h bake.
- **FILTER_CARTRIDGE.md (new):** sections 2.1 (materials, lighter test), 3 (making), 4.2 (changing), 4.3 and 4.4 (life
  and signs), 5 (the light and the reset as the cook sees them). With pictures of the press, the disc cut, the potting
  and the lamp check (to be photographed at the first build).
- **CLEANING.md (new):** section 6 with its table and the two routines.
- **"Using it" (ASSEMBLY):** "The cook takes off the basket and the cartridge"; "**switch the fan on before the lid goes
  on the pan and leave it on until the lid is off**" (finding F-3); "when the light shows change filter: section 4.2,
  then plug in and hold the button 5 s"; "wash the basket by hand only" stays.

### 8.3 The firmware rule in one table

| Item | Rule |
|---|---|
| Counted | Fan running time, any mode; each second adds **4 at Low, 5 at Medium, 7 at High** |
| Due | **360,000 units = 20 h at Medium** (constant `FILTER_DUE_UNITS`; brief 10.24 item 5) |
| Stored | 32-bit count in the head board's non-volatile memory; written at every switch-off and every 10 min of running; saturates, never wraps |
| Sign | From due on: the "change filter" pattern for about 3 s **at every switch-on (before the speed shows) and at every switch-off**; pattern chosen by the head definition, distinct from speed and battery signs (suggestion: all segments pulse slowly three times) |
| Overdue | From 720,000 units (40 h at Medium): the pattern also once every 10 min while the fan runs |
| Reset | Recommended: **with USB-C plugged in, hold the button 5 s**; one sweep of the light confirms; count to zero (head definition decides the gesture) |
| Never | The firmware never slows or stops the fan because the filter is due |

### 8.4 Risks and UNCONFIRMED

| # | Risk or open fact | What settles it |
|---|---|---|
| 1 | **First-build carbon is thin:** the 3.2 mm pad stack holds about 2 to 3 g of carbon; smell passes after about 3 h of frying (calc, 1 to 10 h), not 20 h | Honeycomb sample; the smell test; question 8.6 item 2 |
| 2 | Which way the Filtrete's folds run: one way gives two strips per filter, the other none of 940 mm (calc) | Look at the first filter; the half-strip fall-back in 3.3 |
| 3 | Filtrete 1 in media: polypropylene or polyester (3M's two listings disagree); "no fiberglass" not stated in words | Lighter test (2.1) |
| 4 | Filtrete media at 110 C: shape kept (est.) | Oven check (3.2) |
| 5 | DOWSIL 748's own cure rate for 3 to 5 mm (the 3 mm per 24 h is a typical figure) and its bond to MJF PA12 when hot | The tube's data sheet; a bead on the spare frame, 24 h at 110 C, peel by hand |
| 6 | The cap's underside is 0.0 to 3.0 mm above the pack between r 66 and 69.6 (r3, measured): potting and spokes must fit there | Request 8.5 item 7 |
| 7 | Pack-entry conflict: spokes on the clean side and comb bars on the dirty side would trap the pack | Request 8.5 item 1 |
| 8 | Pressure loss of the 20 mm pad stack at 1.2 to 2.2 m/s face velocity: not known (R12 says "low", est.) | The design's flow table; the founder's flow check |
| 9 | Two 40-mesh closing discs: 4 to 8 Pa each at Medium (calc est.) | Request 8.5 item 4 |
| 10 | Grease load of the pack per hour: 1 to 5 mg/min of fine smoke (est.); oil may raise the pressure faster than dust | Weight gain (3.9) and flow at the seam |
| 11 | Carbon life in Medium-hours: every number in 4.3 is an estimate | The founder's smell test |
| 12 | The fingernail slot (3.0 x 2.6 mm, r3) alone is a poor grip with greasy fingers | Pinch tabs, request 8.5 item 2 |
| 13 | F-1 to F-3: fan wheel, drum inside and the hub's fresh-air passage cannot be reached | Lead's ruling, question 8.6 item 7 |
| 14 | Whether the guard and sleeve still come out by hand in r4 (r3: sleeve snaps under three hooks) | `R4_joint.md` |
| 15 | The product frame in PBT: its long-term limit (about 120 C) and food rule are recalled, not read | The resin maker's data sheet for the grade chosen |
| 16 | The exact Amazon page for the carbon pad | The purchase-list job |

### 8.5 Requests to the other definition (design, `R4_cartridge.md`)

1. **The pack must be able to enter the ring.** With the spokes over the clean face, a comb bar under the dirty face
   that is one body with the ring traps the pack. This file assumes the pack goes in **from the flange side (dirty
   side)** and its top folds rest against the spokes (pleat ribs under them, from the design), with nothing of M-C10
   across the dirty face. The holding comb M-X02c must then fit the **flange side** of M-C10, keep the pitch while
   the sealant cures, and leave the corner between the pack and the ring's wall open for the nozzle and a toothpick (about 3 mm).
   While the dirty face is potted the cartridge stands on its cup (dia 66.7): the cup must carry that.
2. **A grip on the dirty side:** the spokes are behind the pack (measured, 4.1). Recommended: two pinch tabs at 90 and
   270 degrees on the ring's dirty-side edge over the potted band (r 66 to 69), 12 wide, 2.0 thick, 3.5 proud of the
   flange face (the basket's inner face is at z -36.46 at r 69.6: 1.0 clearance). Keep the 3.0 x 2.6 slot under the
   cap's skirt as the fingernail way.
3. **Cup:** inside dia (baseline 64.3) and the clear height between the floor grid and the grid ring: **20 mm of carbon
   plus two wire discs (about 0.5 mm each) = about 21 mm**; the grid ring's outside usable as the 64 mm template for
   the wire discs; the honeycomb's diameter and its edge seal (it does not squeeze like the pad).
4. **Pressure loss:** include the two 40-mesh discs (4 to 8 Pa each at Medium, est.), the cup's floor grid and the grid
   ring, and the pad stack at 1.6 m/s, in the flow table; if over budget, say what open area the grids need or whether a
   20-mesh cloth is enough to hold grains.
5. **Bands:** widths and grooves. The outer band (about 442 mm) is longer than the 305 mm sheet: two pieces, or printed
   lips instead.
6. **Key** visible to the cook in the upturned lid, with a mark on the flange and on the cap's skirt; and the "cannot be
   left out unnoticed" feature.
7. **Room for the potting:** the cap's underside is 2.95 mm above the pack at r 66, 0.06 mm at r 68, and it rests on
   the frame at r 69.6 (r3, measured). The clean-face potting is flush with the folds (3.6 step 5); the spokes' roots
   and their pleat ribs must leave a toothpick's room (about 2 mm) at the wall between them, and the ring's top edge
   must not carry sealant that the cap would wipe off.
8. **A flat place on the flange** about 15 x 5 mm for the mass in paint pen (3.9).
9. **Temperature of PA12** for 20 h at 87 to 104 C (est.) unloaded, and the sealant's bond to MJF PA12: say how much
   the frame may bow (R1: flat faces over 100 mm bow 0.3 to 0.8 mm) and whether the band takes it up.

### 8.6 Questions for the lead, each with my recommendation

1. **The spokes cannot be the handle** (they are behind the pack, measured). Rule a grip on the dirty side.
   *Recommendation:* two pinch tabs (8.5 item 2) plus the fingernail slot that exists.
2. **First-build carbon and the 20 h counter.** The pad stack catches smell for about 3 h of frying (calc, 1 to 10 h).
   Brief 10.24 item 3 says a pad "about 10 mm thick"; the product R12 found is 3.2 mm (six discs make the 20 mm).
   *Recommendation:* keep `FILTER_DUE_UNITS` at 20 h (it is right for the honeycomb); for pad cartridges the founder
   changes on smell (4.4 sign 1) and records the hours; send the KLC honeycomb sample request the same day; accept six
   3.2 mm discs as the stack.
3. **Reset gesture.** *Recommendation:* only with USB-C plugged in, hold 5 s (the firmware cannot sense "lid off the
   pan"; no clash with the 0.6 s start and the 2 s stop). The head definition decides.
4. **Count weighted by speed** (Medium-hours, 4 / 5 / 7). *Recommendation:* yes (section 5).
5. **Four frames M-C10, not three** (one to practise on and to test the sealant's hot bond). *Recommendation:* yes;
   a frame costs a few dollars (est.).
6. **DOWSIL 748: two tubes.** *Recommendation:* yes (USD 18 more).
7. **Findings F-1 and F-2** (fan wheel passages and drum inside cannot be reached; 10.16 item 6 says such a part is
   redesigned). *Recommendation:* for P1, accept a founder's clean with tools every 3 months (est.) and a torch look
   through the guard; make "wheel or lower drum removable by hand" a product requirement. F-3: the guide rule "fan on
   whenever the lid is on a hot pan".
8. **Product frame material** (10.24 item 6, the design's choice). *Recommendation from this side:* unfilled PBT;
   heat-stabilised PP only if P1 measures 95 C or less at the cartridge; no glass-filled grade (10.16 item 1).
9. **Product life target.** At 20 h and USD 27 a 3-pack, a cook who runs the fan 4 h a week pays about USD 94 a year.
   *Recommendation:* set the product target at **40 h or more** (more carbon in the chimney, or a carbon layer that
   also uses the clean plenum) and let P1's measured life decide.
