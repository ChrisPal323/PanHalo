# Round r4: the replacement filter cartridge M-C10. Making it, changing it, its life, cleaning the lid, the product cartridge

Job: D-cart making and use (brief 10.16 items 4 to 6, 10.24; lead's notes C3 and C4). Written 30 November 2026. UNFINISHED.
Companion: `R4_cartridge.md` (the cartridge's design, written at the same time from the same baseline `R4_cartridge_baseline.md`).
Where a size is set only by the design, this file says "(from the design)" and lists it in section 8.5.

Frame: r from the lid axis, z up, mm; z = 0 is the glass's outer surface at r 46.
(est.) = estimate. UNCONFIRMED = nobody has confirmed it. (calc) = worked out here; the script is named.

## 1. In plain words

(written last)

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
| Carbon, first build | Discs of a **polyester carbon pad** (R12: GreenR3 16 x 48 x 1/8 in, 104 g) | Listing: carbon-impregnated non-woven. Fibre and binder not stated | Polyester carrier (est.); cut edges shed a few grains (R12); holds only about 2 to 3 g of carbon in the cup (calc, section 4.4) | Carbon is not a food-contact polymer; it is closed in on both faces (10.16 item 3) |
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
5. **Clean face** (the spoke side): the same bead and toothpick round the wall, between the spokes; where a spoke meets
   the wall, work the sealant round its root. No sealant on the spokes' tops (the clean plenum is only a few mm high).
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

Life: 20 h of fan running (brief 10.24 item 5; est., range 10 to 40 h). (to follow)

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

**The value is one constant** (`FILTER_DUE_UNITS = 360000`), so that the founder's smell and weight tests (section
4.4) can change it in one line. For the first-build cartridges with the thin pad carbon, see section 4.4 and question
8.6 item 2.

## 6. Cleaning every part that gets dirty

(to follow)

## 7. The product's cartridge

R12 section 5: about USD 2.5 to 4 at 1,000 units, USD 1.2 to 2.0 at 10,000 (est.); a 3-pack at USD 25 to 30 (est.). (to follow)

## 8. Closing sections

### 8.1 Purchase-list lines (three cartridges)
### 8.2 Changed assembly and use steps for the guides
### 8.3 The firmware rule in one table
### 8.4 Risks and UNCONFIRMED
### 8.5 Requests to the other definition (design)
### 8.6 Questions for the lead, each with a recommendation
