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

(to follow)

## 4. Changing the cartridge (the cook)

Life: 20 h of fan running (brief 10.24 item 5; est., range 10 to 40 h). (to follow)

## 5. The firmware rule

(to follow)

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
