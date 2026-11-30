# Round r4: the replacement filter cartridge M-C10. Making it, changing it, its life, cleaning the lid, the product cartridge

Job: D-cart making and use (brief 10.16 items 4 to 6, 10.24; lead's notes C3 and C4). Written 30 November 2026.
**Status: Revision B, closed** (same day, after the three reviews; decisions in `R4_cart_closing.md`). Scripts and
outputs: `cart_use/` (Revision A's numbers; Revision B's are in `lid/cart_calc.py`, named where used).
Companion: `R4_cartridge.md` Revision B, the cartridge's design. **This file now describes the same cartridge as the
design file, size for size.** Where they ever differ, the design file wins.

**What changed from Revision A:** every size is the design's Revision B (pack dia 134 with 45 pleats and three web
notches; frame natural grey; one lip G11 stretched into its groove, no bands; honeycomb dia 64.0 x 15.5 as P1's carbon,
one pad disc dia 65.5 as the fallback; top grid bonded with three dabs, no snap; no key and no tell-tale); pitch beads
on both faces; a potting stand and a lip template (home-printed); the making order (carbon after the cure and bake);
hook tabs pulled with both hands; reset 10 s with USB power (head definition); P1 not on gas; the cartridge is taken out
only at a change; CAD pictures of the finished cartridge.

Frame: r from the lid axis, z up, mm; z = 0 is the glass's outer surface at r 46.
(est.) = estimate. UNCONFIRMED = nobody has confirmed it. (calc) = worked out; the script is named.

## 1. In plain words

- **The cartridge** is one grey printed part (a ring with the pleated filter in it, three spokes, and a cup with the
  carbon) plus the filter, the carbon between two stainless cloth discs, silicone sealant and one silicone lip. Every
  material is one that US food law allows near food, or is closed in; **there is no glass fibre anywhere**. The
  first-build filter media is cut from a Filtrete MPR 1900 furnace filter; a lighter test on each filter proves it is
  plastic, not glass. Pictures of the finished cartridge: `lid/cart_B_dirty_side.png`, `lid/cart_B_clean_side.png`.
- **Making one** takes about 75 minutes of work at a kitchen table when you make three at once (about 2 h 30 min for
  the very first): cut a 150 x 920 mm strip, fold 45 pleats on the printed press, lay two thin sealant lines on it, cut
  the 134 mm disc with its three notches round the printed guide, put it in the ring, seal its edge with DOWSIL 748,
  **48 hours of cure and a 2-hour bake at 65 to 80 C**, then the carbon and the cup's lid, 24 hours, then the lip.
  Two furnace filters give three cartridges and a spare strip.
- **Changing one** takes about a minute with bare hands: lid upside down in a bowl, basket off, **a fingernail under
  each of the two hook tabs, both hands, lift straight up**, new one in (cup first, any angle), push its edge down all
  round, basket on, then plug in the charger and hold the button 10 s to reset the counter. The old one goes in the
  bin; it is never washed and never put back.
- **Life: 20 hours of fan running** (the firmware's first value, ruling 10.24 item 5). With the honeycomb carbon the
  smell estimate is about 16 h of frying (3.6 to 60 h, est.). **The first-build fallback with one carbon-pad disc
  catches smell for well under an hour**: it is for fit, airflow, grease and heat tests; the smell test waits for the
  honeycomb sample.
- **Not on gas:** P1 with these cartridges runs on induction and electric hobs only (the media would soften on a gas
  flame).
- **Cleaning:** after every cook, wash the basket by hand and wipe the glass, rim, nut, cap and nozzle ring (2 to 3
  minutes). Nothing anodised goes in the dishwasher. The upper lid is never wet. Two places cannot be reached (the fan
  wheel's passages, the drum's inside): the lead rules on them.
- **A factory cartridge** (moulded PBT frame, glass-free nanofibre media, honeycomb carbon, moulded silicone lip)
  would cost about **USD 1.1 to 1.9** each at 10,000 (est.) and sell at about **USD 27 for three** (est.).

## 2. What the cartridge is, and why it is safe beside food

The design (`R4_cartridge.md` Revision B section 2): one printed "top hat" M-C10 (JLC3DP MJF PA12, natural grey):
- a ring r 67.2 to 68.4, z -31.0 to -21.4, with a flange to r 72.5 that lies on the basket's ledge, and two ribs on its
  outside with the lip G11 between them; the pleat pack (dia 134, 10 deep, 45 pleats at 3.0 pitch) potted in it;
- three spokes through the clean space over the pack, 2.0 wide at the cup and 8.0 at the ring;
- a cup (outside dia 66.5, bore 64.5) up in the chimney, holding the honeycomb carbon (dia 64.0 x 15.5) between two
  stainless cloth discs, closed by the top grid M-C11, bonded with three dabs of sealant;
- two hook tabs on the dirty side (the cook's grip).

**What the cartridge does.** The fumes come up through the basket's slots and its two layers of stainless mesh (the
washable grease trap), then through the pleat pack (fine smoke), then into the cup through the carbon (smell), then
to the fan. The cartridge is the only part that is thrown away. Everything before it (basket, mesh) is washed.

### 2.1 The materials one by one

| Element | P1 material | What the maker states | What is only expected (est.) or UNCONFIRMED | US food-contact rule for the polymer (quality bar, not a claim; R12 section 4) |
|---|---|---|---|---|
| Frame M-C10 and top grid M-C11 | JLC3DP MJF PA12, natural grey (undyed) | Heat deflection 175 C at 0.45 MPa, about 95 C at 1.82 MPa; keep long-term under 100 to 110 C (R1, citing JLC3DP and Materialise) | That an unloaded frame in 87 to 104 C fumes keeps its shape (est.: it carries only its own weight and the pack's push of about 0.5 N). JLC gives **no food statement** for any material (R1). MJF parts are porous and take up grease (R1): one more reason not to wash and reuse the frame | Nylon is listed under 21 CFR 177.1500 (recalled; the MJF powder grade is not certified). The frame is downstream of nothing that touches food |
| Pleat media, first build | Cut from a **Filtrete MPR 1900** 1 in furnace filter | 3M: polypropylene (US listing, 4 in size); 3M Canada lists the 1 in size as polyester (conflict). No glass named, but "no fiberglass" is not stated | **UNCONFIRMED until the lighter test** below. Charged media: catches roughly a quarter to a third of the finest smoke once cooking oil has removed the charge (R12 1.3, est.). Keeps its shape at 110 C (est.): the oven check below | Polypropylene: 21 CFR 177.1520; polyester: 177.1630 |
| Pleat media, product grade | Fibertex Pleatex E-Flow 100S35NP0 (sample) | Polyester with a nanofibre layer; "Fibertex products do not contain any glass fibre"; 11 Pa at 5.33 cm/s; ePM1 55 to 60 % measured discharged | Temperature limit **not published** (UNCONFIRMED); gate: 24 h at 120 C (brief 10.24 item 2) | 177.1630; ask Fibertex for the letter with the sample |
| Carbon, fallback only | **One disc** of a **polyester carbon pad** (R12: GreenR3 16 x 48 x 1/8 in, 104 g; 210 g/m2) | Listing: carbon-impregnated non-woven. Fibre and binder not stated | Polyester carrier (est.); cut edges shed a few grains (R12); one disc holds only 0.3 to 0.4 g of carbon (calc) | Carbon is not a food-contact polymer; it is closed in on both faces (10.16 item 3) |
| **Carbon, P1's design carbon** | Mineral-bonded honeycomb disc **dia 64.0 x 15.5**, cut by the maker (KLC International sample) | Activated carbon honeycomb, cells about 1.5 mm | Binder mineral, not polymer: **UNCONFIRMED** (ask); 10.8 to 18 g of carbon (est.) | as above |
| Closing discs on both faces of the carbon | **Stainless 304 wire cloth, 40 mesh, 0.25 mm wire**: offcuts of purchase-list line 17 (the basket's mesh) | Maker: 304 stainless | Stops grains of 0.4 mm and larger; finer dust passes (est.). Costs about 4 to 8 Pa per disc at Medium (calc, `cart_use/cart_use_calc.py` item 4) | Stainless 304 is a usual food-equipment metal (NSF 51 practice) |
| Pack potting | **DOWSIL 748** (line 21) | Neutral cure (gives off methanol, no acid); "when fully cured and washed, meets FDA 21 CFR 177.2600"; listed in Dow's NSF 51 table; -55 to 177 C, 204 C short | One distributor says 149 C: take 149 C as the safe figure (R5). We bake it instead of washing it (the media cannot be washed): the bake drives off the methanol; the "washed" condition of the claim is not met (honest note) | 177.2600 (rubber articles for repeated use) |
| Lip G11 (one ring, stretched into its groove; no bands) | Silicone sheet 0.8 mm, translucent, FDA (McMaster 86465K21, line 10) | McMaster: "FDA" grade, extreme temperature | Its temperature figure and hardness were not seen (UNCONFIRMED) | 177.2600 |

**No glass fibre anywhere in the cartridge.** No glass or mineral fibre is in any element above: the frame is unfilled
PA12 (not a glass-bead grade), the media is polypropylene or polyester, the carbon carrier is polyester or a mineral
binder (not a fibre), the closing discs are metal wire cloth, the sealant and the lip are silicone. The one element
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
   pan; the pack is potted at its edge; the carbon sits after the pack and is closed by wire cloth on both faces and a bonded grid; the
   whole cartridge sits behind the basket's mesh.
3. It is changed, not washed (a washed pack does not dry inside, and oil does not wash out of it).
4. **Food cooked under P1 is not eaten** (lower-lid definition section 11). That stays.

What we must not say: "food-grade filter", "FDA approved", "NSF certified". The words for a later product page are
"made only of materials allowed in food contact; no glass fibre".

## 3. Making one cartridge (the founder, at a kitchen table)

Numbers: `lid/cart_calc.py` (Revision B) and `cart_use/cart_use_calc.py` (strip plan, sealant). Make the three
cartridges as one batch: the cure (48 h) and the bake then run once for all three. **The order of the steps matters:**
the carbon goes in only after the cure and the bake (the curing sealant gives off methanol, which carbon would take up),
and the lip goes on last.

### 3.1 Tools and materials

- **Tools you have:** scissors (a sharp pair for media and carbon pad, an old pair for the wire cloth), a sharp craft
  knife, a steel ruler, a fine marker, a cutting board or thick cardboard, a lamp or phone torch, tweezers, a lighter,
  the kitchen oven and a baking tray with baking paper, a few heavy books, the FDM printer.
- **Household:** isopropyl alcohol and paper towel, wooden toothpicks, nitrile gloves, a sheet of white paper, a
  plate, a drop of cooking oil, zip bags.
- **From the order:** four cartridge frames M-C10 and four top grids M-C11 (JLC3DP, natural grey); the pleating press
  M-X02a (female comb), M-X02b (male comb), M-X02c (holding comb, with two stencil slots) (JLC3DP).
- **Printed at home (any filament, about 3 h of printing in all, est.):** the disc guide M-X01 (dia 134, three tongues,
  two sight lines), the lip template M-X08 (a ring, inside dia 134.0, outside dia 140.5), the potting stand M-X09 (a
  tube that carries the frame by its ring).
- **Bought:** the Filtrete MPR 1900 16 x 25 x 1 in filters (line 18), the 40-mesh stainless cloth offcuts (line 17),
  DOWSIL 748 (line 21), the 0.8 mm silicone sheet (line 10, two sheets) for the lips; the honeycomb discs (sample,
  line 19b); the carbon pad (line 19) only for the fallback.

### 3.2 Before the first cartridge: three tests (once per batch, about 1 h 30 min, mostly waiting)

1. **Lighter test** (section 2.1): one snip from each filter. Glass skeleton = do not use.
2. **Oven check of the media, loaded (brief 10.24 item 1; physics review).** Fold an offcut strip about 150 x 200 mm
   on the press (about 10 pleats, as in 3.4). Note its width on the ruler (about 150 mm). Lay it on baking paper with
   the pleats standing, and **lay a piece of card about 10 x 15 cm with a 46 g weight on it (for example nine coins of
   5 g) on the fold tips**: that is the 30 Pa the pack sees at High. Oven at **110 C (230 F) for one hour**,
   preheated. Let it cool 10 minutes.
   - **Pass:** width shrinks by 2 mm or less; pleats still stand about 10 mm, evenly spaced; the media is still soft
     and matt.
   - **Fail:** shrinks more than 2 mm, glossy spots, pleats lean or lie down, holes, brown colour. Then do not use this
     media hot; tell the lead.
3. **Sealant on the practice frame:** a 3 mm bead of DOWSIL 748 on the inside of the practice frame's ring; 48 h; then
   1 h at 110 C with the media check. Peel it by hand: if it comes away clean, the potting relies on the ring's beads
   and webs (that is how it is designed); write the result on the box.

### 3.3 Cutting the media strip from the furnace filter (first time 25 min per filter, est.)

**The strip for one pack: 150 x 920 mm** (calc: 45 pleats x 2 faces x 10.11 mm slant = 910 mm, plus 10 mm for the
ends; 150 = the 134 disc plus 8 mm a side). The 920 mm must run **across the filter's old folds** (only that direction
of the opened sheet is long enough).

1. Cut the media out of the cardboard frame: knife along the frame's inner edge on all four sides. If a wire or
   plastic grid is glued to one face, peel it off slowly; where it will not peel without tearing the media, leave that
   area out of the strips (UNCONFIRMED how the 1 in Filtrete is backed).
2. Open the pleats and lay the sheet flat under books for a night. The old creases only make small kinks in the new
   pleat faces, which do not leak (est.).
3. **Check which way the folds run before you cut** (UNCONFIRMED for this filter):
   - **Folds parallel to the 16 in side (expected):** the open sheet is about 369 x 1,370 mm. **Two strips side by
     side**, each 150 wide and 920 long across the folds. Left over: a lane about 65 x 920 (lighter snips, the oven
     sample) and pieces for practice folds. **One filter = two packs.**
   - **Folds parallel to the 25 in side:** the open sheet is about 597 x 850 mm, too short for 920. Then each pack is
     made of **two half-strips 150 x 470** that overlap by one pleat face (10 mm) at a fold, with a 3 mm line of DOWSIL
     748 along the overlap. Tell the lead: this is a second-best pack.
4. Mark the strips with the ruler and the marker; cut with the knife against the steel ruler on the board. Label each
   strip with its filter's lighter and oven results.

**Three cartridges: two filters** (four strips: three packs and one spare).

### 3.4 Folding 45 pleats at 3.0 mm on the press M-X02, and the clean-face beads (15 min, est.)

1. Female comb M-X02a on the table, ridges and pins up. Lay the strip across the ridges: its 150 mm width along the
   ridges (centred on the 170 mm comb), its 920 mm length across them, centred.
2. Male comb M-X02b onto the two dia 4 pins, teeth down. **Press it straight down with both palms, slowly (about 10
   seconds), until it sits fully home**; let the two loose ends feed in by themselves.
3. Leave it pressed for 5 minutes. Lift the male comb straight up. (The product-grade polyester media is held 10
   minutes in the closed press in a 100 C oven first; UNCONFIRMED until the first strip is folded.)
4. Count the pleats while they lie in the female comb: 45 full pleats in the middle. Cut off the extra tails with
   scissors at the top of a fold.
5. **Clean-face pitch beads.** The face you see now is the clean face (it will rest on the spokes). Lay the disc guide
   M-X01 on it, centred on the comb's pin holes, its 0-degree tongue pointing along the folds; mark the two sight lines
   (x = +-13 mm from the centre) at both ends with the marker. Lift the guide. Along a steel ruler laid across the
   folds on each mark, run a thin bead of DOWSIL 748 from a nozzle cut to **2 mm**: **2 mm wide, no higher than 1 mm**,
   touching every fold tip it crosses. Leave the strip in the comb for **24 h** (the beads skin and set).

### 3.5 Cutting the disc and its three notches, and setting the pack into the ring (10 min, est.)

1. Pack still in the female comb. Lay the disc guide M-X01 (dia 134) on the pack again, sight lines over the two beads.
   Hold it down flat with one hand.
2. Cut down along the guide's edge with the knife, blade vertical, in short sawing strokes, through the full 10 mm of
   the folds until the tip touches the ridges, **including round the three tongues** (they give the three notches 9 x 3
   for the frame's webs). Lift the offcuts away.
3. Wipe the inside of the ring M-C10 with isopropyl alcohol and let it dry (2 min).
4. **Put the pack into the ring from the flange side.** Turn the frame so that one spoke lies along the folds (the
   0-degree tongue's notch on that spoke's web). Hold the ring flange-down over the pack in the comb and lower it,
   notches over the webs; the ring's two small beads inside slide over the pack's soft edge; the clean fold tips come to
   rest against the spokes. Hold the comb to the ring, turn the two over together, lift the comb off: the pack now lies
   in the ring, dirty face up.
5. **Stand the frame on the potting stand M-X09** (the tube carries the ring's top face; the cup and spokes hang free
   inside it). The spokes now carry nothing while you work on the dirty face.
6. Lay the holding comb M-X02c on the dirty face, its bars in the folds, its ring on the flange, its two cut-outs
   round the two tabs.

### 3.6 Potting the pack's edge, and the dirty-face beads (25 min, est., plus 48 h cure and a 2 h bake)

Why: every pleat ends at the ring's wall, twice. Air must not pass round the media's cut edge between the pleat and
the wall. The sealant fills the last 2.5 mm of every pleat at the wall, on both faces, and flows round the three webs,
which key it in place.

1. Gloves on. Cut the tube's nozzle so that its opening is about **2 mm**. Practise one bead on scrap first.
2. **Dirty face first.** Point the nozzle at the corner between the pack and the wall. Run a continuous bead about
   **3 mm thick** round the whole wall (421 mm), pushing the nozzle tip into each pleat end. Under the two tabs, work
   from the tab's two ends and with a toothpick under the hook. Then go round once more with a toothpick, pushing the
   sealant **into each pleat end, 2.5 mm in from the wall**, and smoothing it into a fillet against the wall.
3. **Keep the sealant off the pleats** beyond 2.5 to 3 mm from the wall: each mm more blocks about 3 % of the pack's
   face. A smear further in is lifted off at once with the toothpick's tip; do not wipe it.
4. **Dirty-face pitch beads:** through the holding comb's two stencil slots (x = +-30), run one bead in each slot,
   **2.5 mm wide, about 1 mm high**, touching every fold tip. Lift the comb straight up after 30 minutes.
5. Wait 30 minutes (the sealant skins over; est.). Turn the frame over and lay it on its flange.
6. **Clean face** (the spoke side): sealant into each pleat end at the wall with the nozzle and the toothpick, between
   and round the spokes' roots. **The fillet may stand up to 1 mm above the fold tops** (the cap is 2.9 mm above the pack
   there). No sealant on the ring's top face, on its two ribs or in the groove between them (the lip goes there).
7. **Sealant used: about 12 ml per cartridge** (calc); three cartridges about 40 ml with the beads and the dabs: one
   90 ml tube, the second tube stays sealed.
8. **Cure:** lay the frame flat on its flange in a dry room at 18 to 25 C, not in a closed box (the sealant cures with
   moisture from the air). **48 h** for the 3 to 5 mm deep pot (about 3 mm per 24 h, typical; read Dow's figure on the
   tube's data sheet). Then **bake 2 h at 65 to 80 C** in the oven (many ovens start at 77 C, 170 F; PA12 and the media
   take it): it drives off the methanol of the cure. Methanol smell while curing is normal: ventilate.

### 3.7 The carbon and closing the cup (10 min, est., plus 24 h)

1. **Two cloth discs, dia 64.0**, from the offcuts of the basket's 40-mesh cloth (line 17): draw round a top grid
   M-C11 (outside dia 64.0) with the marker, cut on the line with the old scissors, rinse under the tap (washes off cut
   wire bits), dry.
2. Stand the cartridge on its flange, cup up. One cloth disc onto the cup's floor grid, flat.
3. **Honeycomb (P1's carbon):** blow its faces clean outdoors; lower the disc (dia 64.0 x 15.5) into the cup, flat.
   **Fallback, only until the honeycomb is in:** one disc of the carbon pad, **cut dia 65.5** (draw round M-C11 and cut
   0.75 mm outside the line, about the marker line's width plus a hair), pushed down flat onto the cloth disc with two
   fingers: it squeezes into the 64.5 bore and stays there by friction. Work over the white paper; shake the disc over
   the bin first. **One disc only**: a thicker stack could choke the airflow (the design file, section 7.2).
4. The second cloth disc on top (on the honeycomb, or loose under the grid in the fallback).
5. The top grid M-C11 into the three notches of the cup's top edge; **one dab of DOWSIL 748 on each of its three tabs**
   (a dab the size of a lentil), pressed flat with a toothpick. Nothing may stand above the cup's top edge: lay the
   ruler across the cup; it must lie on the cup's edge, not on the grid or a dab.
6. **24 h** before the lip goes on and the cartridge is used.
7. **Changing a fallback cartridge to honeycomb later** (founder only, on an unused cartridge): cut the three dabs with
   the knife, lift the grid, take out the cloth and the pad disc, put in the honeycomb between two cloth discs, three
   new dabs, 24 h.

### 3.8 The lip G11 (5 min, est.)

1. Lay the lip template M-X08 (a printed ring, inside dia 134.0, outside dia 140.5) on the 0.8 mm silicone sheet
   (line 10) on the cutting board. Knife round its outside edge, then round its inside edge, blade vertical, one smooth
   pass each, holding the template down flat. **Four lips come out of one 305 mm sheet** (2 x 2); buy two sheets.
2. Wipe the lip with a drop of cooking oil on a paper towel (lowers the pull when changing).
3. Stretch the ring over the upper rib (it stretches 3 %) and let it snap into the groove between the two ribs. It
   must lie flat and even all round, tight on the groove's bottom. **No sealant, no adhesive.**
4. If the lip was cut badly (a nick, a wavy edge): cut another; a lip costs a few cents.

### 3.9 Check of the finished cartridge (5 min)

| Check | How | Pass |
|---|---|---|
| Edge seal | Hold a lamp or phone torch behind the cartridge and look at the pack from the dirty side, slowly round the whole edge | The media glows evenly; **no bright line or point at the wall**, none at the webs. A bright point is a gap: fill it with 748, cure 24 h again |
| Pleats | Look along the pleats | Even pitch; no pleat lying down; no tear; the four beads touch every fold they cross |
| Nothing loose | Hold it by the ring over the white plate and shake hard for 5 s; then again | No rattle; on the second shake **no grain on the plate** |
| Spokes | Look at the three spokes and press the cup gently sideways with one finger | No white line (crack); the cup moves less than 1 mm and springs back |
| Lip | Run a finger round | Flat, even, tight in its groove all round |
| Mass | Kitchen scale if you have one: write the mass on a tab with the paint pen (line 28) | About 60 to 75 g with honeycomb (est.: frame and grid 16 g, media 5 to 9 g, sealant 14 g, honeycomb 17 to 23 g, two cloth discs 8.5 g, lip 1 g). **Weigh it again when it comes out used:** the gain is the grease it caught |
| Fit | Practice frame only (never a cartridge that will be used): into the lid (section 4), basket on, lid turned the right way up with the basket off, shake gently; then pull it out by the two hooks | It stays in; a firm two-hand pull on the hooks frees it |

### 3.10 Time per cartridge (est.)

| Step | First cartridge | In a batch of three, each |
|---|---|---|
| Print the three jigs (3.1) | 3 h of printing, 10 min of work | once |
| Tests (3.2) | 20 min work + 1 h oven | once per batch |
| Cut media (3.3) | 25 min | 12 min (two strips per filter) |
| Fold, clean-face beads (3.4) | 20 min | 12 min |
| Disc, notches, into the ring (3.5) | 15 min | 10 min |
| Pot, dirty-face beads (3.6) | 35 min | 25 min |
| Carbon and cup (3.7) | 15 min | 8 min |
| Lip (3.8) | 10 min | 5 min |
| Check (3.9) | 5 min | 5 min |
| **Hands-on** | **about 2 h 30 min** | **about 75 min** |
| Waiting | 24 h (beads) + 48 h cure + 2 h bake + 24 h (dabs) | the same, once for all three: about 4 days |

### 3.11 The hot seal test: the gate before the three cartridges go into use (1 h 30 min, once)

Make the practice frame into a complete cartridge first (it is the fourth). Then: cap on the nut, practice cartridge
in, basket on, the whole lower lid (no upper lid) in the oven at **110 C for one hour** on a tray. Take it out with oven
gloves, fit the upper lid, set the lid on a cold pan, fan on **Low**, and hold a lit incense stick under the basket's
slots for 30 s while the lid is still warm. Lift the upper lid off (the fan stops) and look down the chimney with a
torch: **no smoke trail, no brown line on the clean side of the lip or at the pack's edge.** Pull the cartridge by its
hooks: it comes out with a firm two-hand pull; the lip is still in its groove. Fail: tell the lead before the other
three cartridges are used (remedies: design file 4.1).

## 4. Changing the cartridge (the cook)

### 4.1 What the cook can reach (measured on the r3 model)

`cart_use/measure_r3_lid_fast.py` cut the r3 lower lid along vertical lines at 17 radii. In the upturned lid with the
basket off the cook sees only the pack's dirty face, the ring and the flange; the spokes are behind the pack. So the
grip is on the dirty side: **two tabs** at 90 and 270 degrees, 2.5 thick, 14 long, standing 4.3 mm proud of the
flange face, each with a **hook lip** at its free end (2.0 thick, 1.5 proud inward) and a 2.3 mm slot above the hook
for a fingernail. Second grip: a fingernail in the 2.5 mm slot under the cap's skirt, which is open all round now that
the flange has no rim. Room under the pack to the basket: 4.6 to 5.5 mm; the tabs keep 1.0 mm or more from it.

### 4.2 The cook's steps (bare hands, about 1 minute)

1. **Fan off, lid cool**: wait 10 to 15 minutes after cooking (the cap and basket run at 72 to 104 C, est.).
2. Lift the lid by the head; set it **upside down in the bowl with a towel**, on the counter beside the sink.
3. **Basket off:** both hands on the basket's rim, pull it straight up out of the upturned lid (36 to 74 N, like
   pulling a tight lid off a plastic food tub; r3, unchanged: see the closing file for the lead's choice on this grip).
   Put it in the sink to wash (section 6).
4. **You see the cream filter.** (If you see a black hole, no cartridge is in: put one in before the lid is used.)
5. **Cartridge out:** **a fingernail (or fingertip) of each hand under each of the two hooks; lift both straight up
   together**, level. It comes out pack first, cup last. **Never pull one tab alone**: the cup wedges in the chimney
   like a drawer. Grease is on the face you see: do not touch it.
6. **Old cartridge straight into a plastic bag, into household waste.** Do not wash it, do not blow it out, do not put
   it back: oil does not wash out of the media, and its lip may have turned over on the way out.
7. Wipe the cap's underside and the chimney's mouth dry with a paper towel. **Look into the skirt: no loose silicone
   ring** (a lip left behind would sit under the next one).
8. **New cartridge in:** out of its bag; **cup first into the chimney, at any angle**; it drops in (the cup has a
   lead-in). Push the flange down **with flat fingers all round the edge** until it stops. **Never press the middle.**
9. **Basket on:** notches over the keys, push until it clicks.
10. **Reset the counter** (section 5): plug in the charger and hold the button **10 s**; the light confirms.

**How the cook knows it is seated:** the flange lies flat and level, the same height all round; pressing its edge
moves nothing; the basket goes on fully and clicks. **If the basket does not go fully on, the cartridge is not home:
take the basket off, push the flange's edge down, try again; never force the basket.**

**Nothing falls onto the lid (lead's note C4):** the pack is potted at its edge, the carbon is closed by cloth on both
faces and the bonded top grid, and the cartridge leaves pack face up with the cup's open end pointing down into the
chimney, toward the fan side, never toward the food.

### 4.3 How often: 20 hours of fan running (brief 10.24 item 5)

The counter says when (section 5). The reasoning, in numbers (every input est.; method of R12 section 3.1, recomputed
in `lid/cart_calc.py` F):

| What wears out | How it was estimated | Result | What sets the life |
|---|---|---|---|
| **Carbon** (smell) | Carbon holds 2 to 4 % of its mass of cooking smells (aldehydes) when hot; frying gives off about 0.2 to 1 mg/min of them | **Honeycomb 64 x 15.5 (10.8 to 18 g): 3.6 to 60 h, central 16 h.** Fallback, one pad disc (0.3 to 0.4 g): **0.1 to 1 h, central 0.4 h** | **The carbon sets the life.** The counter's 20 h stays as the first value (ruled); the founder's smell test sets the real one |
| **Pleat pack** (grease) | Fine smoke reaching the pack 1 to 5 mg/min of frying (est.); the discharged media catches 30 to 60 % of its mass | **4 to 40 g per m2** at 20 h (0.4 to 3.6 g on the 0.09 m2 pack) | Below the 63 g/m2 dust-holding figure of the product media at 20 h; oil films the fibres, so the pressure may rise faster (UNCONFIRMED: P1 measures it) |

**What shortens it:** frying, searing and stir-frying at high heat; bacon, fish, curry and spices; smoking oil; a
basket mesh that was not washed. **What lengthens it:** boiling, steaming, simmering (mostly water vapour).

**Fallback cartridges (one pad disc): expect smell to come through within the first hour of frying.** The particle
pack is still good then. Use them for fit, airflow, grease and heat tests; do the smell test (after 5, 10, 20 and 30
h of fan running) with the honeycomb.

### 4.4 Signs before the counter says so

1. **Smell at the exhaust seam** while cooking (hold your nose 20 cm from the seam on the side): the carbon is used up.
2. **Less air:** the air coming out of the seam feels weaker on the back of the hand, and steam or smoke starts to
   escape at the rim or puffs out of the fresh-air gap. The pack is loaded with grease.
3. **The fan sounds different:** with a blocked pack the rush of air gets quieter and a higher whine stands out (est.).
4. **The pack looks brown and glossy all over** when the basket is off (spots are normal).
5. Founder only: **the cartridge weighs more** than its mass written on the tab (3.9).

## 5. The firmware rule

For the firmware job (brief 10.16 item 5, 10.24 item 5). The light's pattern and the button gesture belong to the head
definition (`R4_head.md` 10.5); this section says what the rule needs from them.

**What is counted.** Ruled (10.24 item 5): 20 hours of fan running. **Proposed, for the lead to rule** (closing file):
count weighted by the speed's air flow, in "Medium hours": each second the fan runs adds 4 at Low, 5 at Medium, 7 at
High (the flows 4.0 / 5.1 / 7.2 L/s), due at **360,000 units = 20 h at Medium** (25 h at Low only, 14 h at High only).
Reason: the cook chooses High for the cooking that loads the cartridge most, and the air passes the carbon faster.
If the lead keeps plain hours: due at 72,000 seconds of running at any speed. Either way the value is one constant
(`FILTER_DUE_UNITS`), so the founder's smell and weight tests can change it in one line.

**Storage.** A 32-bit count in the head board's non-volatile memory, written at every switch-off and every 10 minutes
of running; it stops at its top value and never wraps round to zero.

**The sign.** From due on, the light shows "change filter" **at every switch-on (about 3 s, before the speed shows) and
at every switch-off (about 3 s)**, never while the cook reads the speed; clearly different from the speed and battery
signs (the head definition chooses the pattern). At twice the due value it is also shown once every 10 minutes while
the fan runs ("overdue").

**Reset after a change: hold the button 10 s while USB power is present** (head definition 10.5 item 4: on its charger
the lid is off the pan; no clash with the 0.6 s start, the 2 s stop or the 5 s stuck-button rule, which does not apply
on USB power). One confirming light pattern; the count goes to zero. A reset without a change cannot be detected; the
guide says not to.

**Never:** the firmware never slows or stops the fan because the filter is due (a lid without suction pushes steam and
fumes out at the rim). The 45-minute auto-off (ruling 10.31 item 4) stops the fan; the counter only counts running.

## 6. Cleaning every part that gets dirty

Brief 10.16 item 6. The cook takes off **the basket and the cartridge** by hand, and twists the **upper lid** off (30
degrees, brief 10.17). Everything else stays on; the nozzle ring, the guard and the sleeve are the founder's.

**Three rules for every part:**
- **Anodised aluminium never goes in a dishwasher** (basket, cap, nut, hub, rim): dishwasher detergent is strongly
  alkaline and hot, and it dissolves the anodised layer: the part turns chalky grey, then the bare aluminium pits
  (est., common experience with anodised cookware). No oven cleaner, no bleach, no steel wool or scouring powder
  either (they scratch or etch it). Hot water, dish soap, a soft brush.
- **Printed nylon (MJF PA12) is washed by hand.** Its surface is porous and takes up grease and detergent (R1), and
  a dye may fade; the dishwasher has not been tried (UNCONFIRMED). The cartridge's frame is not washed at all.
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
| **Cartridge M-C10, outside** | Grease on the pack's dirty face | Lifted out by its two hooks (section 4), **only at a change** | **Not washable.** Never wet the cartridge; never put a used one back | **Yes** | Changed at the counter (20 h) |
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
2. Look at the pack's dirty face through the basket's place (4.4 sign 4). The cartridge comes out **only to change
   it** (a used one is never put back: its lip may have turned over); the cap's inside and the chimney are wiped then.
3. Toothbrush along the nozzle slot.
4. Upper lid off (30 degrees anticlockwise seen from above), set on a towel. Wipe the hub's top and lock features; dry
   brush round the drum's inlet gap; holding the upper lid upside down, wipe the guard; cotton buds into the exhaust
   seam from outside.
5. Founder, every 3 months (est.): sleeve and guard out and washed; a torch through the wheel's eye; the nozzle pin check.
6. Everything dry before it goes back together.

### 6.3 Places that cannot be reached for cleaning (findings for the design)

| ID | Place | Why it matters | What would remove it | Recommendation |
|---|---|---|---|---|
| **F-1** (lead to rule, closing file) | The fan wheel's blade passages (under its shroud) | Every bit of smoke that gets through the filter passes them; a film builds up and adds mass on one side (balance) (est.) | A wheel that comes off its motor by hand (for the product), or a guard and sleeve that come out by hand so that at least the eye can be wiped (P1, if they still do in r4) | P1: founder opens the drum (its screws) if a film shows; the product: wheel removable by hand. Lead to rule (10.16 item 6 says "redesigned") |
| **F-2** (lead to rule) | The drum's inside (round the wheel, behind the seam's lips) | As F-1, less flow speed: deposits less (est.) | A lower drum that comes off with the twist-lock (the product) | As F-1 |
| **F-3** | The fresh-air passage inside the hub (from the inlet gap down to the nozzle) | With the fan off on a hot pan, steam and fumes rise through the nozzle into the hub and out of the inlet gap (est.): grease can build up where nobody can reach | Use: **fan on before the lid goes on the pan and until it comes off** (guide rule). Design: none cheap | The guide rule; the founder looks into the inlet gap with a torch at every deep clean |
| **F-4** | Between the nozzle ring's bore and the cap's land, and the six pads S4 | Grease can creep into the ring's sliding fit and stiffen it | Founder takes the ring off (lower-lid procedure) | Founder's pin check monthly |

The clean plenum (cap's underside) and the chimney's bore, closed in r3, are now reached at every cartridge change.

## 7. The product's cartridge

What a factory would make (from R12 section 5; the design definition fixes the frame material, brief 10.24 item 6;
this is the making-and-use side's proposal):

| Element | Product version | Why |
|---|---|---|
| Frame | **Injection-moulded, unfilled PBT** (polybutylene terephthalate), black or natural; one part with ring, spokes, cup and two hook tabs; the cup's top grid a second small moulding, welded or bonded | 87 to 104 C fumes (est.): PP homopolymer is good only to about 100 to 110 C unloaded (R12 6.4: margin too small). Heat-stabilised PA grades that hold 100 C are mostly **glass-filled**, which 10.16 item 1 forbids; unfilled PA6 takes up 2 to 3 % water and grows about 0.5 % (0.7 mm on dia 146, est.), which upsets the seals. Unfilled PBT holds about 120 C long-term and takes up little water (est., recalled); its polymer is in 21 CFR 177.1660 (recalled). Fall-back: heat-stabilised PP if P1 measures 95 C or less at the cartridge |
| Pleat pack | Fibertex Pleatex E-Flow 100S35NP0 (or Ahlstrom Flow2Save PM180), pleated from the roll on a blade pleater at 3.0 mm, the pitch held by ribs moulded in the frame (no EVA hot-melt beads: they soften at 55 to 70 C, R12 5) | Glass-free, uncharged media keeps its efficiency in oil (R12 1.3) |
| Pack into frame | **Potted at its edge with a two-part, heat-cured silicone** (food-contact grade, 21 CFR 177.2600), dispensed by a meter-mix machine, cured in minutes in a tunnel oven | Polyurethane potting is good to about 100 to 120 C (R12 5): at our limit. Silicone has 70 K margin and the same food rule as P1's DOWSIL 748 |
| Carbon | **Mineral-bonded honeycomb disc** in a deeper cup on a product cap without plug stops (dia 64 x 20 or more: 15 to 25 g of carbon, est.), pressed into the cup | Most carbon at the least pressure loss, sheds nothing (R12 3) |
| Closing both faces of the carbon | A polyester spunbond scrim heat-staked to the cup on each face, or the cup's own moulded grids plus fine stainless mesh as in P1. The scrim's pressure loss at about 1.6 m/s must be measured first (UNCONFIRMED; a fine scrim there could cost tens of Pa) | 10.16 item 3 |
| Seals | A separate moulded silicone ring (LSR) pressed into the frame's groove, **its lip moulded already coned** at the bore's angle, so that its tip travels less than a flat cut washer's (design file 4.1); no seal on the cup | A moulded-on TPE softens at 100 C; LSR onto PBT in one shot needs special grades (est.) |
| Pull | Two hook tabs moulded on (section 4.1); no key (every angle is right) | The cook's grip |
| Packaging | Each cartridge **sealed in a polyethylene bag** (activated carbon takes up household smells while it waits), three in a printed carton with the change steps and "plug in, hold the button 10 s" on the back; date of manufacture on the bag | Carbon kept fresh; the reset step in the cook's hand |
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

**Gas (open product requirement):** the P1 cartridge is not for gas (design file 8.4). A product that works on gas
needs media and frame for 170 C or more (for example a PTFE membrane on a PPS or aramid backing; an oven gate of 24 h
at 170 C) and a frame material to match.

**What P1 must measure before the product cartridge is fixed:**
1. **Life:** smell breakthrough against Medium-hours (the founder's smell test at 2, 5, 10 h for pad carbon; 10, 20,
   30 h for honeycomb) and the weight gain of each used cartridge (3.9).
2. **Pressure loss** of a new and a used cartridge, and of the carbon stack with its two wire discs, at Low, Medium,
   High (the fan's speed and the air at the seam; the R5 test rig if it is built).
3. **Temperature at the cartridge** in real cooking (a kitchen probe thermometer pushed into the exhaust seam reads
   about the air that left the carbon, est.): it decides PP against PBT.
4. **Shape and seal after heat:** a used cartridge's lamp test (3.9) and whether the PA12 frame or the lip moved.
5. **Edge leaks:** incense smoke under the basket with the fan on Low; no smoke at the pack's edge when the basket is
   off and the cartridge is looked at against a lamp afterwards (no brown line round the edge on the clean side).
6. **Carbon shedding:** a white paper towel held at the exhaust seam for 10 minutes on High with a new cartridge: no
   black specks.
7. **The change by real hands:** time, how hard the lift-out is with greasy fingers, whether anything drops.
8. **Media in heat:** the oven check and a look at the pack after the first cook (brief 10.24 item 1).

## 8. Closing sections

### 8.1 Purchase-list lines (three cartridges)

For `proto/order/PURCHASE_LIST.md` lines 10 and 17 to 21 (the purchase-list job writes them; the links are R12's,
read in search-result text only, no shop page opened). **Line 18's present text ("the r3 MERV 13 furnace filter ...
withdrawn: do not buy them") is wrong under brief 10.24 item 1 and must be replaced.**

| # | Part: what to match | Need / **buy** | USD | Main link (exact page) | Confirmed | Alternate | Check when it arrives |
|---|---|---|---|---|---|---|---|
| 18 | **Filter media, first build: 3M Filtrete MPR 1900 Healthy Living Ultimate Allergen, 16 x 25 x 1 in, 4-pack** (polypropylene, no glass named: lighter test per filter). Media for 3 packs = 2 filters; 2 filters spare | 2 filters / **1 four-pack** | 80 to 96 | [Staples product 24592649](https://www.staples.com/filtrete-high-performance-air-filter-16-x-25-x-1-4-pack-1900-mpr/product_24592649), USD 95.79 | Search result only (R12); page not opened | [Walmart 55588972](https://www.walmart.com/ip/55588972), USD 79.57 to 83.98 | Label MPR 1900 and 16 x 25 x 1; **lighter test** on a snip (2.1); which way the folds run (3.3) |
| 18b | **Product-grade media: sample requests, not a purchase**: Fibertex Pleatex E-Flow 100S35NP0, Ahlstrom Flow2Save F2S-PM170 / PM180, HIFYBER; ask for 1 m of roll width, composition, highest continuous temperature, discharged efficiency, food-contact letter (R12 6.1) | 1 m each / **free (est.)** | 0 | e-mail the same day | - | - | 24 h at 120 C oven gate (10.24 item 2) |
| 19b | **Honeycomb carbon, P1's carbon: sample request, the same day as the order**: KLC International, mineral-bonded honeycomb, **discs dia 64.0 x 15.5 (-0.3 / +0), cut by the maker** (no sanding at home), 4 discs; or a block 100 x 100 x 20 if discs are refused (then the lead decides how to cut it); "mineral or carbon binder, no polymer" | 4 discs / **sample** | 0 to 30 (est.) | [KLC honeycomb page](https://www.klcintl.com/air-purification-materials-honeycomb-activated-carbon-particles) (B2B) | Search result only | Made-in-China honeycomb makers (R12 3) | Binder stated mineral; cells about 1.5 mm; dia 64.0 on the ruler; it drops into the cup |
| 19 | **Carbon pad, fallback only: cut-to-fit activated-carbon pad, polyester non-woven, about 3 mm (1/8 in), 16 x 48 in** (GreenR3, 104 g). **Not the polyurethane-foam pad** | 4 discs (one a cartridge) / **1 sheet** | 15 (est.) | **Exact Amazon page not found (UNCONFIRMED):** R12 saw the listing only on a mirror ([desertcart 355062831](https://www.desertcart.co.za/products/355062831-carbon-filter-cut-to-fit-carbon-pad-16-x-48)); the purchase-list job finds its /dp/ page | Search result only (mirror) | Tommy At Home cut-to-fit carbon pad 16 x 48 in (mirror); same doubt | Tears like felt, not like sponge; black; about 3 mm on the ruler |
| 17 | Stainless wire cloth 40 mesh (unchanged): the **eight closing discs dia 64** (2 a cartridge, four cartridges) come from the offcuts of the two 12 x 12 in pieces | no change | - | as the list | - | - | - |
| 21 | DOWSIL 748, 90 ml tube: **buy 2** (was 1). Three cartridges and the practice frame take about 45 ml; an opened tube cures in its nozzle in some weeks (est.), so the second stays sealed for the next batch | 1 / **2** | 36 | as the list (Ellsworth) | as the list | as the list | Label 748; expiry 6 months or more away |
| 10 | Silicone sheet 0.8 mm (McMaster 86465K21): the lips G11 (four from one 305 mm sheet, 2 x 2) besides G2 and G6. **Buy 2 sheets** (was 1). Read the sheet's **hardness** on the page before ordering: 50A to 60A wanted (UNCONFIRMED). Line 10's text still names G7 and G8: delete them | 1 + lips / **2** | +15 (est.) | as the list | as the list | as the list | 0.8 thick; soft |

Not on the purchase list (the order): **frames M-C10 and top grids M-C11, JLC3DP MJF PA12 natural grey: 4 each**
(three cartridges and one for practice and the sealant test; decided in the closing file). The holding comb M-X02c
with its two stencil slots (JLC3DP). Printed at home: M-X01, M-X08, M-X09. Household: isopropyl alcohol, toothpicks,
nitrile gloves, zip bags, a drop of cooking oil.

### 8.2 Changed assembly and use steps for the guides

`proto/guide/ASSEMBLY.md` and the lower-lid definition 11.2 (written by the documents job; brief 10.22 names two new
guides, `FILTER_CARTRIDGE.md` and `CLEANING.md`):
- **ASSEMBLY step 11 / 11.2 step 12 (cap):** delete "the two 67 mm discs cut from the carbon pad, in their G8 wrap,
  pushed up to the three plug stops" and the three dabs of sealant: the carbon is now in the cartridge.
- **ASSEMBLY step 13 / 11.2 step 14 (filter):** replace by "Make three cartridges: `FILTER_CARTRIDGE.md`" (this file's
  2.1 lighter test, 3.1 to 3.10). The frame M-C04 and the band G7 of r3 go.
- **ASSEMBLY step 16 / 11.2 step 17:** stays as the cap's lock into the nut; add a new step after the basket's cord:
  "Cartridge in: section 4.2 steps 8 and 9".
- **11.2 step 18 (final list):** "cartridge seated (pack, carbon, lip), basket clicks" replaces "carbon; frame with
  pack".
- **11.2 step 19:** the first warm run without food, after the cartridges' cure, bake and 24 h for the dabs.
- **FILTER_CARTRIDGE.md (new):** sections 2.1 (materials, lighter test), 3 (making), 4.2 (changing), 4.3 and 4.4 (life
  and signs), 5 (the light and the reset as the cook sees them). **Pictures:** the finished cartridge from both sides
  (`lid/cart_B_dirty_side.png`, `lid/cart_B_clean_side.png`), the cartridge in the upturned lid
  (`lid/cart_B_upturned_basket_off.png`), the section (`lid/cart_section_2d.png`); the documents job adds CAD pictures
  of the press, the disc guide with its tongues and sight lines, the potting stand and the lip template, and a sketch
  of the two-hand lift. Photographs of the first build replace them later.
- **CLEANING.md (new):** section 6 with its table and the two routines.
- **"Using it" (ASSEMBLY):** "**P1 with these cartridges: induction and electric hobs only. Not on gas.**"; "the cook
  takes off the basket and the cartridge"; "switch the fan on before the lid goes on the pan and leave it on until the
  lid is off" (finding F-3); "when the light shows change filter: section 4.2, then plug in and hold the button 10 s";
  "wash the basket by hand only".

### 8.3 The firmware rule in one table

| Item | Rule |
|---|---|
| Counted | Fan running time, any mode. Ruled: plain hours. Proposed (lead to rule): each second adds 4 at Low, 5 at Medium, 7 at High |
| Due | 20 h: 72,000 s of running (plain) or 360,000 units (weighted); constant `FILTER_DUE_UNITS` |
| Stored | 32-bit count in the head board's non-volatile memory; written at every switch-off and every 10 min of running; saturates, never wraps |
| Sign | From due on: the "change filter" pattern for about 3 s **at every switch-on (before the speed shows) and at every switch-off**; pattern chosen by the head definition |
| Overdue | From twice the due value: the pattern also once every 10 min while the fan runs |
| Reset | **With USB power present, hold the button 10 s** (head definition 10.5 item 4); one confirming pattern; count to zero |
| Never | The firmware never slows or stops the fan because the filter is due |

### 8.4 Risks and UNCONFIRMED

| # | Risk or open fact | What settles it |
|---|---|---|
| 1 | **The honeycomb sample** (binder, cut size 64.0 x 15.5, delivery time) | The maker's answer; until then the fallback cartridges have almost no smell capture |
| 2 | Which way the Filtrete's folds run: one way gives two strips per filter, the other none of 920 mm | Look at the first filter; the half-strip fall-back in 3.3 |
| 3 | Filtrete 1 in media: polypropylene or polyester (3M's two listings disagree); "no fiberglass" not stated in words | Lighter test (2.1) |
| 4 | Filtrete media at 110 C under the High load: shape kept (est.) | Loaded oven check (3.2) |
| 5 | DOWSIL 748's cure rate for 3 to 5 mm and its bond to MJF PA12 when hot | The tube's data sheet; the bead on the practice frame (3.2 item 3) |
| 6 | The lip's pull (7 to 50 N, est.) and the sheet's hardness | The page (line 10) and the practice frame (3.9, fit) |
| 7 | The lip's seal when hot | The hot seal test (3.11) on the practice cartridge |
| 8 | Pressure loss of the honeycomb and the cloth discs: calculated, not measured | The founder's air check at the seam (4.4 sign 2) |
| 9 | Grease load of the pack per hour; oil may raise the pressure faster than dust | Weight gain (3.9) and air at the seam |
| 10 | Carbon life: every number in 4.3 is an estimate | The smell test with the honeycomb |
| 11 | F-1, F-2: fan wheel and drum inside cannot be reached | Lead's ruling (closing file) |
| 12 | Whether the guard and sleeve still come out by hand in r4 | `R4_joint.md` |
| 13 | The product frame in PBT: its long-term limit (about 120 C) and food rule are recalled, not read | The resin maker's data sheet |
| 14 | The exact Amazon page for the carbon pad | The purchase-list job |
| 15 | A cartridge dropped onto its cup from over about 0.24 m may crack a spoke (est.) | Look before fitting (3.9); keep spares bagged in a box |

### 8.5 The other definition's requests and this file's requests: all closed

The design file's section 10.6 (Revision A) and this file's section 8.5 (Revision A) asked each other eleven and nine
things. Revision B of both files answers every one: pack entry from the flange side, depth stop on the spokes, pack
dia 134 with 45 pleats and notches 9 x 3; grip by two hook tabs; cup room 16.5 mm with honeycomb dia 64.0 x 15.5 or
one pad disc dia 65.5; pressure loss with the cloth discs (design 7.2); one lip G11 instead of bands; no key and no
tell-tale; potting room (the clean fillet may stand 1 mm proud); the mass written on a tab; PA12 at 87 to 104 C and the
ring's roundness (design 8.1, 4.1).

### 8.6 Questions of Revision A: where they went

1. Grip on the dirty side: **done** (two hook tabs).
2. First-build carbon and the 20 h counter: **decided** in the closing file (honeycomb for P1, one pad disc as the
   fallback; 20 h stays).
3. Reset gesture: **the head definition's 10 s with USB power**.
4. Count weighted by speed: **to the lead** (closing file).
5. Four frames, not three: **decided yes** (closing file).
6. Two tubes of DOWSIL 748: **decided yes** (closing file).
7. F-1 and F-2: **to the lead** (closing file).
8. Product frame material: **unfilled PBT**, ruled 10.29 item 11.
9. Product life target of 40 h or more: **recorded for the product**; P1's measured life decides.
