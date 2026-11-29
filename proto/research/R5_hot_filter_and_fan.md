# R5. Filter media, carbon and a bought blower for hot gas (gas hobs)

Date: 27 November 2026. Research round 2, step R5 (brief: `proto/PROTO_BRIEF.md` section 9). Status: complete. Nothing here has been bought, measured or heated.

Inputs read: `PROTO_BRIEF.md` (sections 1 to 9), `docs/P1_architecture.md` (sections 1, 2, 4 and 8.6), `research/R1_jlc_processes.md`, `research/R2_bought_parts.md`, `research/bought_parts.csv`, `research/R3_fan_motor_driver.md` (for the gas flow basis), and the earlier project reports `research/P01_fans_web.md`, `P02_filters_web.md`, `K04_fans_acoustics.md`, `K06_filters_carbon.md`.

Files of this step:
- this report;
- `R5_hot_calc.py`: every pressure, speed, efficiency-per-pascal, carbon-capacity and bearing-life number below (run it with `python3`; it imports `proto/docs/P1_airpath_check.py`, so the pleat pack and fan model are exactly the architecture's, and it scales to gas the same way as `R3_motor_sizing.py`);
- `R5_search_log.txt`: the notes from all 20 searches, so that every [S#] tag can be traced;
- `R5_parts.csv`: the new and changed part rows, for the lead to merge into `bought_parts.csv` (I have not edited that file).

**How facts are tagged**

| Tag | Meaning |
|---|---|
| [S1] to [S20] | Seen in a search result in this step (the log names the site). Listings change: re-check before paying |
| [R1], [R2], [R3], [P01], [P02], [K04], [K06] | From an earlier report of this project; its own confidence tag is kept where it matters |
| [arch] | `docs/P1_architecture.md` |
| (calc) | Calculated in `R5_hot_calc.py` |
| (est.) | An estimate or engineering judgement made here |
| (recalled) | From engineering memory, not checked in this step |
| UNCONFIRMED | Not checked by anyone: it is on the check list in section 7 |

No page could be opened from this machine. Every [S#] fact comes from the text of a search result, which is often a summary of the page.

---

## 0. In plain words

**The short answer.**
- **Filter:** the charged "HEPA-type" plastic media of the first round cannot go on gas. Use a plain (uncharged) fibre media that takes heat: **glass-fibre paper or a synthetic wetlaid media of class F7 to F8**, at 46 Pa or less as a flat sheet. Nothing of this kind can be bought on Amazon; it comes as free or cheap samples from filter-media makers. The same media works on induction, so **one cartridge serves both hobs**.
- **Carbon:** keep the 20 mm carbon honeycomb. It does not burn or soften at 125 C. But hot carbon holds much less smell: on gas expect roughly **a fifth to a half of what it holds on induction** for the main cooking smells, and almost nothing for the lightest ones (calc, est.).
- **Edge sealant:** **DOWSIL 748**, a food-grade, neutral-cure silicone (FDA 21 CFR 177.2600, NSF 51), rated -55 to 177 C, 204 C for short times [S11].
- **Fan:** **no bought blower of 75 to 97 mm with a speed input is rated to 85 C or more.** Every one found stops at 50 to 75 C. The gas fan has to be the printed wheel on the heat-rated motor (Module W, R3). The bought blower (Module B) stays an induction-only part.

**Why the first round's media is out on gas.** It is polypropylene that carries an electric charge, and the charge does most of its filtering. The charge is stable below about 70 C and drains away at 90 to 110 C, faster when humid [P02; S8]. 130 C is the temperature at which makers *put* the charge into polypropylene, because the plastic softens and the charges can move [S8]. Polypropylene melts at about 160 to 165 C and ages fast in hot air (recalled). On gas it would lose most of its efficiency within the first cooks and might shrink out of shape.

**Why not simply glass "HEPA" or E10/E11 glass paper.** Glass takes the heat easily, but at these grades it resists the air too much:

| Media | Flat resistance at 5.3 cm/s | Meets the 46 Pa rule? | Source |
|---|---|---|---|
| Glass F9 (Ahlstrom GT HWRDF901) | 57 Pa, 0.50 mm | No | [S1] |
| Glass F8 (Anya) | 69 Pa | No | [S7] (table garbled) |
| Glass F9 (generic Chinese paper) | up to 80 Pa, 0.33 mm | No | [S1] |
| Glass E10 (Ahlstrom) | 80 to 95 Pa | No | [S1] |
| Glass E11 (Ahlstrom) | 100 to 172 Pa | No | [S1] |
| PTFE membrane, pleatable, heat grade | about 130 to 430 Pa | No | (calc from [S3]) |
| Synthetic wetlaid F8 (Ahlstrom Trinitex P2S-F8) | **44 Pa, 0.45 mm** | **Yes** | [S2] |
| Synthetic wetlaid F7 (Trinitex P2S-F7) | **27 Pa, 0.50 mm** | **Yes** | [S2] |
| Glass F7 or F8 of the lowest-resistance lines (RT Air Filtech RT-HGF07, Ahlstrom "-A" series) | not seen | to be measured | [S2], [S20] |

So the heat-proof media that fit the rule are a **glass paper of class F7 (perhaps a low-resistance F8)** or **Ahlstrom Trinitex P2S-F8 or F7** if Ahlstrom confirms that it takes 130 C (its temperature is not published [S18]).

**What filtering you get at 46 Pa.** Any uncharged media at a given resistance catches about the same share of fine smoke; the class label only sorts them. From the three graded sheets found, an uncharged media at 46 Pa catches **about 70 % of particles of 0.3 to 1 micrometre** (ePM1), at 27 Pa about 50 % (calc). The charged media reads 99.97 % when new, but cooking oil and heat discharge it, and once discharged a 25 to 33 Pa sheet falls to about 50 to 60 % or less (calc, est.). After a few real cooks the uncharged F8 media is at least as good, and it stays that way.

**Carbon: the numbers.** Carbon holds smell molecules by a balance that tips toward letting go as it warms. The standard model for it (Dubinin-Radushkevich), with typical values for a cooking-grade carbon, gives for the hot gas at 125 C against induction's 72 C (calc; ranges cover the uncertain carbon and concentration):
- heavy frying smells (nonanal class): **about 50 %** of the induction capacity (30 to 70 %);
- middle smells, oxidised fat (hexanal class): **about 30 %** (10 to 50 %);
- light smells (acrolein from burnt oil, acetaldehyde): **about 1 %**, that is, none.
Air at 80 to 160 C is what solvent plants use to strip carbon clean [S19]. So a block that was loaded on induction will give back about 70 % of its middle-weight smells and about half of its heavy ones when it first meets gas heat (calc). The block survives; its smell work on gas is weak. Nothing that fits the lid does better hot: every carbon loses capacity the same way, and the pleated carbon webs and carbon foams are held together by plastics that do not take 125 C.

**Fans: what was found.** Same Sky CBM-75BF and CBM-97B (-10 to +70 C) [P01, R2], San Ace B97 (-10 to +70 C) [R2], Delta BUB (-10 to +70 C) [P01], ebm-papst RL48 (-20 to +70 C) and RG125 (+75 C) [P01], Orion ODC10025 (-20 to +65 C) [S14], Pelonis automotive blowers (-40 to +70 C) [S15], Micronel U51 and U65 (ambient -20 to +50 C) [S16]. The only +85 C fans found are Sanyo Denki's "San Ace T" axial fans [P01]: not blowers, and still below 125 C. Oven circulation fans keep their motor outside the hot box and run on mains AC (recalled). **So the answer is no.**

**Grease before the fan:** yes, a metal mesh or baffle ahead of the filter is normal practice in range hoods, ventless fryers and portable hoods [P02; recalled]. It catches spatter and large droplets, not smoke. P1 already has one: the two-layer 40-mesh stainless sleeve in the basket's cone (BP-28). Nothing new to buy.

**What I recommend for the prototype (section 6):**
1. One cartridge for gas and induction. Media: the heat-proof F7 to F8 sample that measures 46 Pa or less, glass first, Trinitex P2S-F8 if Ahlstrom confirms 130 C.
2. Ask for samples now from RT Air Filtech (glass RT-HGF07 and RT-HGF08, rated to 300 C [S20]) and Ahlstrom (Trinitex P2S-F8 and P2S-F7, and their lowest-resistance glass F8). Measure each on the Gate 0 rig (gate G6), and give strips 24 h in a kitchen oven at 130 C before choosing.
3. Carbon: the same KLC 20 mm honeycomb, if its seller confirms a mineral or carbon binder (no polymer). The firmware counts a gas cook as about three induction cooks for carbon life (est.).
4. Edge sealant: DOWSIL 748. No hot-melt glue anywhere in the pack; the frame's comb ribs keep the pleat pitch.
5. Fan on gas: Module W (R3). Module B is for induction only.

**What the lead must decide (section 8):** whether the 46 Pa rule stays (it rules out every glass F9 and E10 found); the cartridge frame, chimney and cap, which are nylon and acetal and are past their long-term limits at 125 C; and how the lid's smell claim is stated for gas.

**Web searches used: 20 of 20.**

---
## 1. Filter media for 120 to 130 C

### 1.1 What the media must do

- **Pleat pack:** 46 pleats at 3.0 mm pitch, 10 mm deep, in the 138 mm field; about 0.086 m² of media; media up to about 0.6 mm thick still leaves an open pleat mouth [arch 4.2].
- **Resistance rule (lead, ruling 7.2):** 46 Pa or less at 5.3 cm/s as a flat sheet. That is a room-air test figure, like every maker's rating.
- **Temperature (lead's gas range):** air through the media 85 to 125 C in use; design for 120 to 130 C continuous, with a margin for a fan-off soak (the gas study gives the soak value; section 8).
- **Grease:** cooking oil arrives as droplets and, at 125 C, partly as vapour. Oil discharges charged media [K06, P02]; it does not change an uncharged media's way of filtering, only loads it.

### 1.2 The candidates, class by class

| Class | Flat resistance at 5.3 cm/s | Efficiency class | Thickness | Folding (stiffness) | Temperature limit | Small amounts from | Price seen | Verdict |
|---|---|---|---|---|---|---|---|---|
| **Charged PP / PET composite (round 1)** | 16 / 21 / 33 Pa (E11 / E12 / H13 grades); composite "H13" ≤ 25 Pa, 0.33 mm [P02] | H13 when new; falls to its uncharged value as the charge drains | 0.33 mm [P02] | Soft; folds easily | **Charge: stable below about 70 C, drains at 90 to 110 C** [P02, S8]; 130 C is a charging temperature for PP [S8]; PP melts about 160 to 165 C, ages fast in hot air (recalled) | Chinese roll makers; purifier donors [P02] | rolls about $0.3 to 1.0 per m² (recalled in P02) | **Not for gas.** Marginal even on induction (air through it 63 to 89 C [R2 1.7]) |
| **Synthetic wetlaid, uncharged: Ahlstrom Trinitex HVAC** | **P2S-F7: 27 Pa; P2S-F8: 44 Pa** [S2]; P2S-F9 exists, value not seen [S5] | F7 = ePM1 50 %, F8 = ePM1 70 %, F9 = ePM1 80 % [S2, S5] | 0.50 mm (F7), 0.45 mm (F8) [S2]; 65 g/m² [S2] | Made for pleating; "mechanical resistance even in wet conditions" [S18]. Stiffness value not seen | **Not published.** "100 % mechanical, very high synthetic fibrous content" [S18]; the fibre is UNCONFIRMED (polyester would take about 120 to 150 C [K06], recalled) | Ahlstrom, B2B; samples on request through filtration@ahlstrom.com [S2, S18] | not seen | **Best fit to the rule if Ahlstrom confirms 130 C continuous in writing** |
| **Glass-fibre paper F7 / F8 / F9** | F9: 57 Pa, 0.50 mm (Ahlstrom GT HWRDF901) [S1]; F9 ≤ 80 Pa, 0.33 mm (generic) [S1]; F8: 69 Pa (Anya, garbled table) [S7]; **F7: not seen** | F7 ePM1 50 to 70 %, F8 ePM1 70 to 80 % (one supplier's grading) [S20] | 0.33 to 0.50 mm [S1] | Pleatable on mini-pleat machines (the normal use) (recalled); a sharp hand fold can crack fibres along the crease (recalled); the Ahlstrom sheets list a stiffness column, values not seen [S1] | **Glass itself is not the limit; the binder is.** Ratings seen: 150 C continuous / 170 C peak (one roll media) [S20]; 250 C / 300 C (SNY F8 high-temperature media) [S20]; 300 C / 350 C peak (RT Air Filtech RT-HGF06/07/08) [S20]. Ordinary acrylic binders about 120 to 150 C [K06, MED] | RT Air Filtech, Clairfiltech, SNY, Anya on Made-in-China (one listing says samples are available) [S7, S20]; Ahlstrom by request [S2] | not seen | **First choice if a grade measures ≤ 46 Pa** (most likely an F7, or the low-resistance "-A" F8 of Ahlstrom [S2]) |
| **Glass E10 / E11 paper** | E10: 80 Pa (Ahlstrom HEA, 0.43 mm), 95 Pa (Ahlstrom GT HWRH1001, 0.46 mm); E11: 100 Pa (HEA), 172 Pa (GT HWRH1101) [S1] | E10, E11 (EN 1822) | 0.43 to 0.46 mm [S1] | as glass above | as glass above | Ahlstrom by request; Chinese roll makers [S1, S7] | not seen | **Fails the rule by 1.7 to 3.7 times** |
| **PTFE membrane (ePTFE) on a PET or glass backing** | Nitto TEMISH NTF9310-H13: about 100 Pa, 0.32 mm [P02]; heat-grade pleatable ePTFE media of US 8,333,826: 3 to 10 cfm/ft² at 0.5 inH₂O, which is **about 130 to 430 Pa** at 5.3 cm/s (calc) [S3] | E10 to H13 offered (Donaldson Tetratex) [S3]; > 99 % at 0.3 µm (patent) [S3] | 0.3 mm class [P02] | Pleatable [S3] | PTFE 250 C or more; **PET backing about 120 to 135 C**: Donaldson's food-grade PTFE-polyester media 120 C continuous, 140 C peak [S5]; Torit-Tex High Temp 135 C [S5] | Donaldson, Nitto: B2B [S3, S5] | not seen | **Fails the rule by 2 to 9 times**; a surface membrane also blinds with sticky grease [K06] |
| **Meta-aramid** | Felts: thick bag media (recalled); research nanofibre sheet: 189.5 Pa at 5.33 cm/s for 99.92 % at 0.3 µm [S4] | high (nanofibre) | felts 1.5 to 2 mm (recalled); nanofibre web 4.6 g/m² [S4] | Felts cannot fold at 3 mm pitch (recalled); aramid needs resin to hold pleats [S4] | about 200 C continuous [S4]; nanofibre 250 C [S4] | No thin pleatable product found [S4] | - | **Not available in a usable form** |
| **PPS (polyphenylene sulphide)** | not found as a thin fine media | - | felts (recalled) | **Goes soft and loses its pleats when hot: its glass transition is about 90 C** [S4] | about 160 C continuous [S4] | - | - | **Rejected** (soft at 125 C) |
| **Polyester high-loft (Fibertex)** | not seen | G4 to F9 [S5] | **2.0 to 3.0 mm** [S5] | Too thick for 3.0 mm pitch (the pleat mouth is about 2 mm) (est.) | about 120 to 150 C (polyester, K06) | Fibertex, B2B | - | **Rejected** (thickness) |
| Laboratory glass microfibre sheets (Whatman and similar) | not given in the results; these are analytical grades of near-HEPA efficiency (recalled) | analytical | about 0.2 to 0.5 mm (recalled) | Brittle, small sheets | binder-free glass, very high | Lab suppliers: e.g. Whatman 934-AH, smallest sheet 2 × 12 in, 100 per pack, USD 180.54 [S6] | USD 180.54 / 100 sheets [S6] | **Rejected** (sheet size, resistance UNCONFIRMED, price) |

**What can be bought in small amounts:** none of the heat-proof media that meet the rule is sold on Amazon or by a hobby shop. Three searches aimed at small rolls or cut sheets of F7 to F9 glass or synthetic media found only laboratory filters and B2B roll listings [S6, S7, S20]. The route is a sample request to the makers. They normally send a metre or two of a roll width as a sample (recalled), which is ample: six packs need about 0.9 m² [arch, BP-05].

### 1.3 The rule, and what it means for filtering

The 46 Pa rule passes only the charged media (16 to 33 Pa), Trinitex P2S-F7 (27 Pa) and P2S-F8 (44 Pa). **Every glass paper with a figure found fails it** (57 to 172 Pa). A glass F7, or a low-resistance F8 line, may pass, but no figure was found for one.

**Efficiency per pascal.** For uncharged fibre media, the share of particles that gets through falls exponentially with resistance: penetration = exp(−q × Δp), where q is the media's "quality factor". From the three graded sheets found (calc):

| Sheet | Resistance | ePM1 | q (per Pa) |
|---|---|---|---|
| Trinitex P2S-F7 [S2] | 27 Pa | 50 % | 0.0257 |
| Trinitex P2S-F8 [S2] | 44 Pa | 70 % | 0.0274 |
| Ahlstrom GT glass F9 [S1] | 57 Pa | 80 % | 0.0282 |

The three are within 10 % of each other, glass and synthetic alike. So, at the 46 Pa rule, **any good uncharged media gives about ePM1 69 to 73 %**, and at 27 Pa about 50 % (calc). A discharged charged sheet of 16 to 33 Pa falls to about ePM1 35 to 60 % or less (calc, est.: same formula, and meltblown fibres sit at or below the low end of q). The trade-off is plain: lower resistance buys fan speed and quiet; higher resistance buys efficiency, at a fixed rate of about 2.7 % of the remaining penetration per pascal.

### 1.4 What the hot gas does to the pack's pressure loss

At the same mass of air, hot gas has more volume and a higher viscosity, and the media's loss is laminar, so it grows with both: **×1.07 at 85 C, ×1.17 at 105 C, ×1.28 at 125 C** against induction's 72 C at Medium (calc, Sutherland viscosity). For the media at the rule (46 Pa, 0.45 mm), in P1's pack (calc):

| Pack at Medium | Induction (72 C) | Gas 85 C | Gas 105 C | Gas 125 C | Gas 125 C, filter due (media resistance doubled) |
|---|---|---|---|---|---|
| Media at the rule, 46 Pa | 60.8 Pa | 64.8 Pa | 71.2 Pa | 77.8 Pa | 152.3 Pa |
| Trinitex P2S-F8, 44 Pa | 58.2 | 62.1 | 68.3 | 74.6 | 145.9 |
| Trinitex P2S-F7, 27 Pa | 37.1 | 39.6 | 43.5 | 47.6 | 91.3 |
| Glass F9, 57 Pa (fails the rule) | 75.1 | 80.1 | 88.0 | 96.2 | 188.5 |
| Glass E10, 80 Pa (fails) | 103.6 | 110.6 | 121.5 | 132.7 | 262.3 |

**What it asks of the gas fan (Module W, printed wheel at 0.85 of target, gas at 125 C; calc, same model as R3):**

| Media | Medium, clean / filter due | High, filter due | System at High, filter due |
|---|---|---|---|
| Trinitex P2S-F7, 27 Pa | 5,572 / 6,201 rpm | 8,328 rpm | 307 Pa |
| Trinitex P2S-F8, 44 Pa | 5,967 / 6,897 rpm | 9,118 rpm | 388 Pa |
| **Media at the rule, 46 Pa (R3's basis)** | **6,013 / 6,974 rpm** | **9,206 rpm** | **397 Pa** |
| Glass F9, 57 Pa | 6,266 / 7,401 rpm | 9,682 rpm | 451 Pa |
| Glass E10, 80 Pa | 6,737 / 8,210 rpm | 10,586 rpm | 560 Pa |
| Glass E11 or ePTFE H13, 100 Pa | 7,123 / 8,853 rpm | 11,339 rpm | 656 Pa |

The rule's row matches R3's table exactly (R3 used the same model), which checks the script. A 57 Pa glass F9 adds about 18 Pa at Medium on gas and about 14 % of air power at High, and with ruling 7.1's 30 % headroom its High filter-due point (9,682 × 1.3 = 12,590 rpm) is above the 12,000 rpm that R3's motor reaches (calc; at the rule it is 11,968 rpm). The rule is worth keeping.

### 1.5 Folding the media on the press

- **Thickness:** all the candidates that pass are 0.45 to 0.50 mm [S2]; the 3.0 mm pitch leaves pleat mouths of 2.0 to 2.1 mm (calc, as [arch 4.2]).
- **Glass paper:** fold once, firmly, on the press; do not crease it back and forth. Cracks along a crease let air bypass (recalled). Wear gloves and a dust mask when cutting glass media [R2 6].
- **Synthetic wetlaid media:** springier than glass (recalled). The holding comb of the press and the frame's comb ribs hold the pitch while the edge is potted [arch M-X02, M-C04]; no glue is needed in the pleats.
- **No hot-melt glue anywhere in the pack.** EVA pleat glue softens at 55 to 70 C, polyamide hot-melt is good for about 100 to 130 C only [K06, P02]. P1's pack needs none: the comb ribs hold the pleats.
- **Check before choosing (founder, section 7):** fold one 150 mm strip of each sample on the press, look at the folds against a light, and put strips 24 h in a kitchen oven at 130 C (oven thermometer) before measuring their flat resistance again on the Gate 0 rig.

---
## 2. Ready-made pleated packs that take heat

**Finding: no heat-tolerant pleated pack or filter with pleats of 8 to 15 mm was found.** The first round found none in panel form [R2 3.1]; this round looked again among high-temperature filters, oven and fryer filters, and made-to-order media packs.

| Where I looked | Nearest product | Pleat depth or size | Temperature | Why it does not serve | Source |
|---|---|---|---|---|---|
| High-temperature HEPA and fine filters (industrial ovens, pharma tunnels) | **Camfil Termikfil 2000**, sold as "low filter height" | 84 mm deep | 350 C, ceramic frame | 8 times too deep; cutting the pleat tips opens the pack [R2 3.1] | [S9] |
| same | Camfil Absolute 1FRSI (H13) | one model 78 mm deep | 250 C | too deep; H13 resistance | [S9] |
| same | Camfil Airopac HT / HT-HF (paint bake ovens) | box filters | 260 C continuous, 400 C peak | too deep | [S9] |
| same | **Camfil Opakfil HT**, "box type up to 120 C", F7 / F8 / ePM1 grades | compact (deep) box filter | 120 C | too deep; 120 C is the bottom of our range | [S20] |
| same | Chinese 250 C mini-pleat HEPA panels (SNY, Senbao, Vitto) with stainless or aluminium frames | mini-pleat, depth not given | 250 C (vendor claims) | H13 glass resistance; depth | [S9] |
| High-temperature mini-pleat media packs, made to order | **SNY "F8 fiberglass high temperature resistant" mini-pleat media** | made to order | 250 C continuous, 300 C peak | **the nearest thing to what we need**: an F8 glass pack. Whether they fold 10 mm pleats, and the resistance, are UNCONFIRMED | [S20] |
| same | RT Air Filtech hot-melt high-temperature mini-pleat pack (the maker named in R2) | made to order | not stated | R2's route (a): ask for 10 mm pleats in F7/F8 glass and **no hot-melt beads** (beads limit the pack to about 100 to 130 C [K06]); 250 C packs use glass thread or no separators (recalled) | [R2], [S20] |
| Shallow high-temperature panels | RT Air Filtech RT-HTZDC high-temperature panel | 25 mm deep | "below 250 C" | coarse grade (G4 / F5) | [S9] |
| same | The Cary Company "16x25x2 high temperature pleated disposable air filter", MERV 10 | 50 mm (2 in) | not in the result text | coarse; deep | [S9] |
| Air-fryer and fryer-lid odour filters | Instant Vortex "OdorErase" filters: called "carbon fiber" by Instant [S10], "glass" by one retailer, "cotton" by one marketplace seller [S10]; EcoFry EFEGF1 carbon filter; Kalorik Charcoalin set [S10]; Tefal fryer carbon filters [P02] | flat pads, not pleated | not stated | flat odour pads, not particle packs; size and rating not given | [S10], [P02] |
| Range-hood filters | metal mesh or baffle grease filters, and carbon trays or pads [P02] | flat | metal: no limit | grease catchers, not fine filters (section 5.4) | [P02], (recalled) |
| Vacuum-cleaner exhaust filters | Dyson V11 post-motor filter (third party), 90 × 130 × 68 mm [P02] | deep | motor-exhaust duty, not rated (recalled) | deep; probably glass or charged synthetic H-class media; not searched again this round | [P02] |
| Respirator and welding-fume filters | not searched this round. Recalled: pleated P2/P3 discs and cartridges use glass or charged media at room temperature, in plastic housings | about 10 to 20 mm (recalled) | room temperature duty (recalled) | not heat rated; P3/P100 resistance | (recalled, UNCONFIRMED) |

**What the nearest product is:** a made-to-order high-temperature glass mini-pleat pack (SNY or RT Air Filtech) in F7 or F8 glass, 10 mm deep, without hot-melt separators. That is still R2's route (a), a custom sample; it remains an optional parallel enquiry (ruling 7.2), not the plan. The plan stays the JLC-printed pleating press with media from a sample roll.

---

## 3. Sealant for the pack's edge at 130 C

**Recommended: DOWSIL 748 Noncorrosive Sealant** (Dow) [S11].

| Item | Value | Source |
|---|---|---|
| Cure | One part, neutral (alkoxy), cures with moisture from the air at room temperature; gives off methanol, not acid | [S11] (distributors) |
| Food contact | Meets FDA 21 CFR 177.2600 once fully cured and washed (subject to the end user's extractives limits); listed in Dow's NSF 51 / NSF 61 table | [S11] (Dow datasheet on Farnell; Dow food and beverage guide) |
| Temperature | -55 to 177 C, 204 C for shorter exposures (Dow guide); one distributor lists 149 C (300 F) maximum; UL recognised to 105 C "where elongation is not essential" | [S11]. **Read the current Dow data sheet; take 149 C as the safe figure** |
| Colour | White | [S11] |
| Other | Does not bond to concrete or masonry; "may corrode some metals" per one distributor | [S11] |
| Where to buy | Applied Industrial (90 ml tube, part 101915578); Motion (SKU 00786532); TestEquity; McMaster-Carr (DOWSIL page) | [S11] |
| Price | not seen; about $15 to $30 for a 90 ml tube (est.) | (est.) UNCONFIRMED |

**Why this one:**
- It is neutral cure. Acid-cure silicones (acetoxy, such as RTV108 and DOWSIL 732) give off acetic acid while they cure; K06 rules them out near the media and the electronics, and R2 already keeps RTV108 for food-side bonds only.
- It carries the food listings the founder asked for, and its temperature range covers 130 C with margin.
- It replaces BP-20, whose examples (DOWSIL 3145, Momentive RTV162) are neutral cure but have no food listing (recalled; UNCONFIRMED).

**How to use it on the pack (unchanged from K06 and R2, adjusted):**
1. Clean the frame's seat with isopropyl alcohol.
2. Run a 3 to 4 mm fillet round the cut pleat ends, and a bead on the upstream and downstream faces at the frame wall, so that no air can pass round the pack [K06 A7].
3. Let it cure 24 to 48 h at room temperature, then bake the pack 2 h at 60 to 70 C to drive off the cure methanol [K06 A7]. Then a first warm run before any food test.

**Second choice:** DOWSIL 732 (acetoxy; 177 C continuous [R2 BP-21 / P04]; FDA 21 CFR 177.2600 and NSF 51 (recalled, UNCONFIRMED)), only if 748 cannot be had: cure it fully, away from the boards, before the pack goes near the electronics. Not for an aluminium frame without a full cure first (acid).

**Adhesion check (UNCONFIRMED):** how well 748 holds on the MJF nylon frame is not known; silicone grips porous MJF by keying rather than by bonding (est.). It does not bond to acetal (POM) without a primer (recalled). The pack is potted into the nylon frame (M-C04), not into the acetal cap, so this is acceptable; test one potted strip in the 130 C oven soak (section 7).

---
## 4. Activated carbon at 100 to 130 C

### 4.1 Does the carbon itself survive?

Yes, if the block is mineral- or carbon-bonded.
- Activated carbon is made at 600 to 1,000 C and only loses capacity by heat above about 300 C [S13 patents]. A honeycomb seller lists ≤ 400 C operating temperature (a marketplace claim) [S13].
- Clean carbon ignites in air at about 350 to 450 C. A grease-loaded bed may have hot spots at 200 to 300 C, so K06 advised keeping the carbon below 120 C [K06 A4, LOW confidence]. At 85 to 125 C with the fan running, the thin block is cooled by the air that heats it (est.). The open question is the **fan-off soak on a lit gas burner** (section 8).
- **The binder is what to check.** Extruded honeycombs are bonded with clay or other mineral binders, or are all-carbon; some "honeycomb" filters are carbon-coated paper or polymer-bonded (recalled). Ask KLC which theirs is, and do the 130 C oven test on a slice (section 7).

### 4.2 How much smell it holds when hot

Carbon holds smell molecules by physical adsorption, which weakens as the temperature rises: at a given concentration in the air, the carbon holds less. Two facts from searches:
- capacity for toluene and acetone vapour falls as the temperature rises (25 to 45 C isotherms) [S12];
- air at 80 to 160 C regenerates used carbon, and 30 min at 145 C recovered 75 % of a carbon's capacity in one study [S19].

No search result gave capacities at 100 to 130 C, so I estimated them with the Dubinin-Radushkevich equation, the standard model for activated carbon (calc, `R5_hot_calc.py` section 4). Typical carbon (characteristic energy E₀ 20 kJ/mol), 1 ppm of each smell in the air; ratios to induction's 72 C (the absolute values depend on the carbon and are not used):

| Smell (class) | 25 C (room) | 72 C (induction) | 85 C | 105 C | 125 C | Range at 125 C (E₀ 16 to 24, 0.2 to 10 ppm) |
|---|---|---|---|---|---|---|
| Acrolein (light; burnt oil) | 25 × | 1 | 0.35 | 0.06 | **0.01** | 0.00 to 0.08 |
| Toluene (reference solvent) | 2.8 × | 1 | 0.71 | 0.40 | **0.22** | 0.06 to 0.44 |
| Hexanal (middle; oxidised fat) | 2.3 × | 1 | 0.76 | 0.48 | **0.29** | 0.10 to 0.51 |
| Nonanal (heavy; frying) | 1.5 × | 1 | 0.87 | 0.68 | **0.52** | 0.30 to 0.70 |

Read it as: **at 125 C the carbon holds about half of its induction capacity for heavy frying smells, about a quarter to a third for middle ones, and none for the light ones**; at 85 C it keeps 70 to 90 % except for the lightest. The 25 C column also shows that on induction it already holds only a half to a third of its room-temperature capacity for middle smells, which agrees with K06 (30 to 60 % lost from 25 to 60 C [K06 B4]).

**Two consequences:**
1. **Carbon life on gas is shorter.** Its working capacity, and so the number of cooks before it is spent, scales with these ratios (Wheeler-Jonas, [K06 B7]). A gas cook at 105 to 125 C counts as about two to three and a half induction cooks (calc: 1 / 0.48 to 1 / 0.29 for the middle smells; est.). I suggest the firmware weights it ×3.
2. **A loaded block gives smell back when it heats up.** At the same smell level in the air, a block in equilibrium at 72 C lets go of about 71 % of its hexanal-class load and 48 % of its nonanal-class load on reaching 125 C (calc). The lid may then blow a stale smell into the kitchen at the start of a hot gas cook, or during the run-on after it. K06 already warned of this for the run-on [K06, "Challenges", item 5]. The tests must look for it (section 7).

### 4.3 Is the first round's carbon block still the choice?

**Yes: the KLC 100 × 100 × 20 mm honeycomb, cored to a 66 mm plug, 20 mm deep (BP-06, ruling 7.3).**
- Every alternative loses capacity with heat in the same way; none gains on gas.
- The others are worse on heat for other reasons:
  - pleated carbon webs are held in polyester or polypropylene scrims with hot-melt [K06];
  - carbon foams are polyurethane, which softens and ages at about 100 to 120 C (recalled, UNCONFIRMED);
  - carbon cloth (Flexzorb class) takes the heat but holds under 150 g/m² of carbon [P02];
  - pellets cost several hundred pascals [R2].
- The Hakko A1001 pads (R2's quick fallback): their material and heat rating are not known. Use them on induction only.
- **Pressure loss on gas:** 15.0 Pa at Medium on induction becomes 16.0 / 17.6 / 19.2 Pa at 85 / 105 / 125 C (calc, laminar scaling). It is in the totals of section 1.4.
- **A deeper block does not help much:** twice the carbon gives twice the life at any temperature, but costs about 15 Pa more and 20 mm of height (est.). Not proposed.

**For induction:** the same block. It is the same part on both hobs.

---
## 5. Fans rated to 85 C or more, and grease capture before the fan

### 5.1 The search

Four searches in this round aimed at centrifugal blowers of about 75 to 97 mm with a speed input, rated to 85 C or more: general high-temperature blowers, automotive blowers, the high-temperature lines of fan makers, and oven and fryer circulation fans [S14 to S17]. P01 had already looked in the first project round [P01 3.7].

### 5.2 What exists (none qualifies)

| Blower | Size (mm) | Supply, speed input | Performance (12 V) | Operating temperature | Price and stock | Source |
|---|---|---|---|---|---|---|
| Same Sky CBM-7530BF-160-540-22 (P1's Module B) | 75.7 × 75.7 × 30 | 12 V, PWM + tach | 6,000 rpm, 9.5 L/s free air, 398 Pa shut-off, published curve | **-10 to +70 C**; life 70,000 h L10 at 40 C | Siblings $10.21 at 200 (-240-454-22) and SGD 29.74 for 1 (-150-493-20) at DigiKey; -160-540-22 stock UNCONFIRMED (sibling 11 weeks) | [R2], [P01] |
| Same Sky CBM-979433S-125-467-22 | 97 × 94 × 33 | 12 V, 390 mA, PWM + tach, sleeve bearing | not seen | not in the result text; its 24 V sibling -10 to +70 C | not seen | [S14], [P01] |
| San Ace B97 9BMB12P2K01 | 97 × 97 × 33 | 12 V, PWM + tach | 6,850 rpm, 26.8 L/s, 1,280 Pa, 40.8 W | **-10 (or -20) to +70 C** | $19.99 surplus; RS, element14, DigiKey listings | [R2] |
| Delta BUB series (e.g. BUB0812HN-00) | 79.6 × 79.6 | 12 V, 4 wires, sleeve | 4,300 rpm, 18.7 CFM | **-10 to +70 C**; marketed "ideal for high-temperature applications" (projectors) | DigiKey, Mouser | [P01], [S17] |
| ebm-papst RL48-19/12 | not in the result text | 12 V | - | **-20 to +70 C** | Arrow listing | [P01] |
| ebm-papst RG125 | 125 wheel | - | - | **+75 C max** | - | [P01] |
| Orion Fans ODC10025 series | 100 frame | 12 / 24 / 48 V, PWM + tach | - | **-20 to +65 C** | Mouser datasheet | [S14] |
| Pelonis RA12BL001-B40 (automotive centrifugal) | not in text | 12 V, variable-speed (VSP) and 3-speed versions | - | **-40 to +70 C** | Pelonis catalogue | [S15], [S17] |
| Micronel U51HP-012KM-43 | 51 radial | 12 V brushless, PWM 10 to 60 kHz, over-temperature protection | 6.3 L/s, 2,600 Pa | not in text; sister models U51DL and U65ML: **ambient -20 to +50 C**, housing up to 70 to 75 C | - | [S15], [S16] |
| Airodyn ANPB502012PBH54 | 50 | 12 V, PWM | - | **-20 to +70 C** | DigiKey | [S14] |
| Oriental Motor MBD series | 80 to 120 | 24 V DC | - | windings class E (120 C); ambient not in text | Oriental Motor | [S17] |
| Sanyo Denki San Ace T, 9GT | axial, not a blower | not in the result text | - | **-40 to +85 C** (the only 85 C fans found) | - | [P01] |
| Oven and fryer circulation fans | wheel in the hot box, motor outside | mains AC, no speed input (recalled) | - | wheel 250 C class (recalled) | - | (recalled) |

**Answer: no bought centrifugal blower of 75 to 97 mm with a speed input is rated to 85 C, let alone 125 C.** Small DC blowers are made for cooling electronics. Their limits are the bearing grease, the driver chip and Hall sensor on the hub's circuit board, and the plastic housing (recalled; K04 lists the same). Automotive and "high-temperature" lines stop at +70 C for blowers; +85 C appears only on axial fans.

### 5.3 What running a 70 C blower hotter would mean

The rule of thumb is that grease life halves for every 10 to 15 K of temperature rise [P01, K04]. From the CBM-75BF's 70,000 h at 40 C (calc, extrapolated beyond the rating, so only an order of magnitude):

| Air through the blower | Bearing life L10 (est.) |
|---|---|
| 70 C (its limit) | about 8,800 to 17,500 h |
| 85 C | about 3,100 to 8,800 h |
| 105 C | about 800 to 3,500 h |
| 125 C | about 200 to 1,400 h |

The grease is not the first worry above the rating. The hub electronics, the housing and the wheel are not rated there at all, and nothing says how they fail (UNCONFIRMED). So Module B should not be run on gas, not even as a sacrificial test: if it stops in a hot soak, the next fault is a pan's fumes with no extraction.

**Ideas considered and rejected:**
- **Cool the gas with room air before the blower.** Bringing 125 C gas down to 70 C takes about 1.1 parts of 20 C air per part of gas (calc: (125 − 70) / (70 − 20)). The blower's flow about doubles, its power rises about 2 to 3 times (est.), and the drum needs a bleed inlet. Rejected.
- **Ask a fan maker for an 85 or 105 C version** (wide-temperature grease, automotive electronics). That is right for production [K04 item 10] and wrong for the prototype's timeline.

**Conclusion: the fan for gas is Module W** (R3: Scorpion SII-2205-1490KV with magnets rated 200 C and windings rated 180 C, driven by the MCF8316A on the power board). Its remaining heat questions (bearing grease of the motor, the printed PA12 wheel at 125 C) belong to R3 and the CAD job; section 8 repeats them for the lead.

### 5.4 Grease capture before the fan

**A metal mesh or baffle ahead of the fine filter is normal practice for cooking fumes:**
- listed commercial recirculating systems (UL 710B) run baffle grease filter, then a mesh or pleated prefilter, then the fine particle stage, then carbon, then the fan [K06 A3, MED/LOW];
- kitchen range hoods put aluminium or stainless mesh, or baffle, grease filters in front of the fan and of any carbon (recalled);
- the Perfect Fry ventless fryer has a grease baffle upstream of its HEPA and carbon cartridges [P02];
- the Breetee portable hood has a four-layer mesh main filter in front of its round carbon discs [P02];
- AirHood ships two dishwasher-safe oil filters with its carbon sheets [P02].

A mesh catches spatter and large droplets: a single 20-mesh screen down to about 15 to 25 µm, several layers of 20 to 30 mesh about 8 to 12 µm, a knitted stainless pad about 3 to 5 µm; smoke particles under 1 micrometre pass all of them [K06 A5, MED/LOW]. **P1 already has this stage:** the two-layer 40-mesh stainless sleeve in the basket's cone (BP-28), which is also the flame trap. Nothing new is needed.

**What gas changes:** at 125 C more of the oil travels as vapour. Vapour passes the mesh, the media and the carbon (the carbon holds only part of the heavy ones, section 4.2) and condenses where the gas cools. On gas the whole path to the seam is hot, so some of it may condense after the seam, in the room, as a fine haze (est., UNCONFIRMED). The first gas tests should watch the seam with a light sheet or a torch beam.

---
## 6. Recommendation for the prototype

### 6.1 One cartridge for both hobs

The heat-proof media works just as well on induction, the carbon block is the same part on both, and a second cartridge type would add parts, labels and a way to fit the wrong one. **So P1 has one cartridge, built for gas.**

| Part | P1, gas and induction | Replaces | Why |
|---|---|---|---|
| Pleat media (BP-05) | **Uncharged F7 to F8 media, 46 Pa or less flat at 5.3 cm/s, 0.55 mm or thinner, rated 130 C continuous or more.** First choice: glass-fibre paper (RT Air Filtech RT-HGF07 or RT-HGF08, rated to 300 C [S20]; or Ahlstrom's lowest-resistance glass F8 [S2]), **if** the sample measures 46 Pa or less. Second: **Ahlstrom Trinitex P2S-F8** (44 Pa, 0.45 mm, ePM1 70 % [S2]) **if** Ahlstrom confirms 130 C in writing | Charged PP/PET composite (R2 BP-05) | Glass takes the heat for certain and oil cannot discharge it; Trinitex has the best efficiency found at the rule but no published heat rating |
| Pleat separators | **None.** The frame's comb ribs and the press's holding comb keep the pitch [arch M-C04, M-X02] | - | Hot-melt beads soften at 55 to 130 C [K06] |
| Edge sealant (BP-20) | **DOWSIL 748** [S11] | DOWSIL 3145 / RTV162 (no food listing) | Neutral cure, FDA 177.2600 and NSF 51, -55 to 177 C |
| Carbon (BP-06) | **KLC honeycomb 100 × 100 × 20 mm**, cored to Ø66 × 20 mm, if KLC confirms a mineral or carbon binder | unchanged | Survives 125 C; nothing better holds smell when hot (section 4.3) |
| Grease and flame stage (BP-28) | **Two-layer 40-mesh stainless sleeve** in the cone (unchanged) | unchanged | Normal practice; also the flame trap (section 5.4) |
| Fan on gas | **Module W** (R3) | Module B | No bought blower is rated above 75 C (section 5.2) |
| Fan on induction | Module B as ruled, or Module W | unchanged | - |

**Expected filtering with this cartridge (est.):** ePM1 about 50 to 70 %, the same new and after oil, on both hobs (section 1.3). The charged media would read higher when new on induction and lower after a few cooks; it cannot be used on gas.

**Expected odour work (est.):** on induction as the first round planned; on gas about a half (heavy smells) to a quarter (middle smells) of that, and nothing for the light ones (section 4.2).

### 6.2 How to choose the media (about one to three weeks, mostly waiting for samples; est.)

1. **Ask for samples now** (text in 6.3) from:
   - RT Air Filtech: RT-HGF07 and RT-HGF08 glass paper ([product page](https://rtfiltech.en.made-in-china.com/product/ysLEGXpdSCkj/China-Rt-Hot-Sales-Glass-Fiber-Filter-Paper.html)) [S20];
   - Ahlstrom (filtration@ahlstrom.com): Trinitex P2S-F8 and P2S-F7, and their lowest-resistance glass F8 of the "-A" series [S2, S18];
   - optionally a third glass maker: Anya ([F8 page](https://anyafiltermedia.com/high-performancef8-glassfiber-air-filter-paper-glass-microfiber-pocket-filter-media-anya.html)) [S7] or Clairfiltech ([page](https://clairfiltech.en.made-in-china.com/product/OFKGZhSYNjcN/China-Fiberglass-Air-Filter-Paper-for-High-Efficiency-Air-Purifier-Composite-Fiberglass-Filter.html)) [S20].
2. **Measure each sample** on the Gate 0 rig (gate G6 of the architecture): thickness under light pressure, flat resistance at 5.3 cm/s.
3. **Fold a strip** of each on the pleating press (M-X02); look for cracks against a light.
4. **Oven test:** strips of each media, a slice of the carbon block and a DOWSIL 748 bead on an MJF offcut, 24 h at 130 C in a kitchen oven with an oven thermometer. Measure the resistance again; look for shrinkage, brittleness, colour and smell.
5. **Pick** the glass sample with the highest class that is at or below 46 Pa after the oven test. If no glass sample is at or below 46 Pa, pick Trinitex P2S-F8 if Ahlstrom has confirmed 130 C and it passed the oven test. If neither, the lead decides between Trinitex P2S-F7 (27 Pa, about ePM1 50 %) and a 57 Pa glass F9 with a waiver of the rule (section 1.4 gives the fan cost).

### 6.3 Text for the sample request (paste into an email or the Made-in-China message form)

> Sample request, air filter media for a small pleated pack (prototype). Please send about 1 to 2 m² of each grade you propose, with its data sheet. We need: flat-sheet resistance at 5.33 cm/s of 46 Pa or less; efficiency class F7 or F8 (EN 779) or ePM1 50 to 80 % (ISO 16890); media without electrostatic charge, or the discharged efficiency stated; thickness 0.55 mm or less; continuous service temperature 130 C or more in hot, humid air with cooking-oil aerosol (please state the binder type and its temperature limit); suitable for pleating at 3 mm pitch and 10 mm depth (please give the stiffness). Please quote the price for 10 m² and the lead time.

### 6.4 Firmware and test changes that go with it

- **Carbon-life counter:** count a cook with the exhaust probe above about 85 C (a gas cook, est.) as three cooks for carbon (section 4.2). The particle filter's "due" signal (fan speed at a set duty) is unchanged.
- **Module B profile:** induction only. Ruling 8 (answer 14) already steps Low up to Medium above 72 C of exhaust. I suggest one addition: with Module B fitted, an exhaust reading above about 85 C for more than a minute (a gas hob, or abuse) turns the ring amber and is logged, while the fan keeps running, because stopping it would leave the fumes unextracted. The firmware job takes the exact rule from the lead.
- **Tests on gas:** smell at the seam at the start of a hot cook and during run-on (the "give-back" of section 4.2); haze at the seam (section 5.4); cartridge temperature in a fan-off soak (section 8).

### 6.5 Cost of the change (estimates)

| Item | Cost |
|---|---|
| Media samples from 2 to 3 makers | free to about $50 each, plus courier about $30 to $80 each (est.) |
| DOWSIL 748, one 90 ml tube | about $15 to $30 (est.) |
| Oven test | none (kitchen oven, an oven thermometer of about $10) (est.) |
| **Total** | **about $60 to $300** (est.) |

---
## 7. The founder's check list (confirm before ordering or building)

1. **Media samples (section 6.2):** send the request of 6.3 to RT Air Filtech (RT-HGF07, RT-HGF08), Ahlstrom (Trinitex P2S-F8 and P2S-F7; lowest-resistance glass F8) and optionally Anya or Clairfiltech. For each grade, get in writing:
   - the flat resistance at 5.33 cm/s;
   - the thickness;
   - the binder and its continuous temperature limit (glass) or the fibre and its continuous temperature limit (Trinitex: is it 130 C or more?);
   - whether the media is charged;
   - the price for 10 m² and the lead time.
2. **Anya F8:** its table was garbled in the search result; confirm that 69 Pa belongs to the F8 column.
3. **Gate G6 (rig):** measure thickness and flat resistance of every sample, before and after the 130 C oven test.
4. **Fold test** on the press M-X02: no cracks along the folds; pitch held by the comb.
5. **KLC honeycomb (BP-06):** the binder (mineral, all-carbon, paper or polymer?) and its temperature limit; the iodine number or CTC. Put a slice in the 130 C oven test.
6. **DOWSIL 748:** read the current Dow technical data sheet for the service temperature (sources say 177 C, 204 C short, and one says 149 C); check that the tube bought is within its shelf life. Test a bead on an MJF PA12 offcut in the oven test (adhesion after 24 h at 130 C).
7. **Hakko A1001 pads (R2's carbon fallback):** do not use on gas unless their material and temperature limit are known.
8. **Fans:** nothing to buy for gas. Optional: ask Same Sky and Sanyo Denki whether an 85 C version of the CBM-7530BF or of the B97 exists (none was found).
9. **First gas tests:** log the cartridge temperature (a probe in the clean plenum); smell at the seam at the start of a hot cook and in the run-on; haze at the seam with a torch beam.

Everything marked UNCONFIRMED or (recalled) in this report is on this list by reference; the most important ones are repeated in the summary returned with it.

---

## 8. Issues for the lead

1. **The 46 Pa rule rules out every glass F9 and E10 paper found** (57 to 172 Pa [S1, S7]). Heat-proof media that meet it are a glass F7 or low-resistance F8 (no figure found yet) and Ahlstrom Trinitex P2S-F8 / F7 (44 / 27 Pa [S2], temperature not published). Keeping the rule costs efficiency (ePM1 about 70 % at most at 46 Pa, calc); relaxing it to 57 Pa for a glass F9 (ePM1 80 %) costs about 18 Pa at Medium on gas and puts ruling 7.1's speed headroom on gas above the 12,000 rpm of R3's motor (section 1.4). **Recommendation: keep 46 Pa;** decide the fall-back of section 6.2 step 5 now so the sample results can be acted on at once.
2. **The cartridge's plastic parts on gas.** The media and the sealant now take 130 C, but the frame (M-C04) and the chimney (M-C03) are MJF PA12, rated for about 100 to 110 C long-term [R1], and the top cap (M-C01) is acetal, about 100 C long-term [R1]. At 85 to 125 C they creep, and the frame's flatness sets the G10 seal [R1 row 9]. This is for the gas ruling and the CAD job: a machined or spun aluminium frame (the pack is potted into it with DOWSIL 748) and a high-temperature cap material, or a gas-study result showing the cartridge below about 100 C.
3. **The fan-off soak on gas.** If the fan stops (fault, flat cell, fire stop) over a lit burner, the cartridge may go well above 125 C. Grease-loaded carbon was given a "keep below 120 C" limit at LOW confidence [K06]; charged media would melt; the glass pack would not. The fire thermostat (150 C) sits at the plate, not at the cartridge. The gas study should give the cartridge temperature in a fan-off soak.
4. **Odour on gas.** The carbon holds about a half to a quarter of its induction capacity for the main cooking smells at 125 C, none of the light ones, and may give smell back at the start of a hot cook (section 4.2, est.). The product's odour claim should be stated for induction; on gas it must be measured before anything is said.
5. **Oil vapour on gas** may pass the filter and condense after the seam as a haze (section 5.4, est.). It belongs in the gas tests.
6. **Module B is induction-only** (no blower rated above 75 C exists, section 5.2). The firmware rule of 6.4 is a suggestion for the lead.
7. **R3's open heat items** (repeated, not mine to answer): the printed PA12 wheel at 125 C and the motor's bearing grease rating.
8. **Parts table:** `R5_parts.csv` gives the changed rows for BP-05 (media, with a second-choice row), BP-20 (sealant), the BP-06 binder check, a note on BP-01 (induction only) and a new oven thermometer (its BP number is left for the lead: BP-42 is already taken by the CAD job's silicone sponge). I did not edit `bought_parts.csv`, so that no other job's changes are overwritten.
9. **Web search budget:** 20 of 20 used. Respirator and welding filters, vacuum exhaust filters and metal-mesh efficiency were not searched this round; what the report says about them is recalled or from P02 and K06.

---

## Sources

Earlier reports of this project: `proto/research/R1_jlc_processes.md`, `R2_bought_parts.md`, `bought_parts.csv`, `R3_fan_motor_driver.md`; `research/P01_fans_web.md`, `P02_filters_web.md`, `K04_fans_acoustics.md`, `K06_filters_carbon.md`; `proto/docs/P1_architecture.md` and `P1_airpath_check.py`.

Search results of this step (the log `R5_search_log.txt` gives the facts taken from each):

Filter media
- [S1] [Ahlstrom Glass HEA sell sheet](https://www.ahlstrom.com/globalassets/products/filter-media/ahlstrom_glass_hea_sell_sheet.pdf); [Ahlstrom GT Glass sell sheet](https://investors.munksjo.com/globalassets/products/filter-media/ahlstrom_gt_glass_sell_sheet_a4.pdf); [Made-in-China glass fiber filter paper (filtechzn)](https://filtechzn.en.made-in-china.com/product/jwgaDiPTYhGz/China-Glass-Fiber-Filter-Paper.html); [Ahlstrom glass HVAC sell sheet](https://www.abrasives.ahlstrom-munksjo.com/globalassets/products/filter-media/ahlstrom_glass_hvac_sell_sheet-a4-web_new.pdf)
- [S2] [Ahlstrom Trinitex HVAC sell sheet](https://www.ahlstrom.com/globalassets/x-old/_products/files/trinitex_hvac_sell_sheet-a4_web.pdf); [Ahlstrom Trinitex HVAC sell sheet (second copy)](https://www.abrasives.ahlstrom-munksjo.com/globalassets/products/filter-media/ahlstrom_trinitex_hvac_sell_sheet-a4.pdf); [Ahlstrom microfiber media launch (Nonwovens Industry)](https://www.nonwovens-industry.com/breaking-news/ahlstrom-launches-microfiber-media/)
- [S3] [Donaldson Tetratex pleatable filter media catalogue](https://pdf.directindustry.com/pdf/donaldson/tetratex-pleatable-filter-media/6182-356969.html); [US 8,333,826 pleatable PTFE media](https://patents.google.com/patent/US8333826); [US 5,478,372 high-temperature laminate](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5478372)
- [S4] [Meta-aramid nanofibrous filter (Advanced Fiber Materials, 2022)](https://link.springer.com/article/10.1007/s42765-022-00231-x); [US 8,652,230 media for hot gas filtration](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8652230); [US 7,985,275 high-temperature filter media](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7985275)
- [S5] [Donaldson FM Polyester AS PTFE Food](https://www.donaldson.com/content/dam/donaldson/dust-fume-mist/shop/emea/donaldson-replacement-filters/FM-Polyester-AS-PTFE-Food-M-DOCAM12160N.pdf); [Donaldson FM Torit-Tex Antistatic High Temp](https://www.donaldson.com/content/dam/donaldson/dust-fume-mist/shop/emea/donaldson-replacement-filters/FM-ToritTex-Antistatic-High-Temp-4215021GB.pdf); [Fibertex HVAC](https://fibertex.com/business-areas/filtration/air-filtration/hvac)
- [S6] [Cytiva binderless glass microfiber filters](https://www.cytivalifesciences.com/en/us/products/category/lab-filtration/glass-and-quartz-microfiber-filter/binderless-glass-microfiber-filter); [Fisher glass fiber filters](https://www.fishersci.com/us/en/browse/90179025/Glass-Fiber-Filters-and-Prefilters)
- [S7] [Anya F8 glassfiber air filter paper](https://anyafiltermedia.com/high-performancef8-glassfiber-air-filter-paper-glass-microfiber-pocket-filter-media-anya.html); [Alibaba H10 fiberglass filter paper roll](https://www.alibaba.com/product-introduction/H10-Fiberglass-Filter-Paper-in-roll_1600475819259.html)
- [S8] [Liu et al., heat and humidity on PP electret media (PMC7662889)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7662889); [Kilic et al., thermally stimulated charging (PMC7602006)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7602006)
- [S18] [Ahlstrom HVAC folder 2022](https://www.ahlstrom.com/globalassets/products/filter-media/ahlstrom_hvac_folder_2022_web.pdf); [Ahlstrom high-efficiency media sell sheet 2026](https://www.ahlstrom.com/globalassets/products/filter-media/ahlstrom-high-efficiency-media-sell-sheet-2026.pdf)
- [S20] [RT Air Filtech glass fiber filter paper RT-HGF06/07/08](https://rtfiltech.en.made-in-china.com/product/ysLEGXpdSCkj/China-Rt-Hot-Sales-Glass-Fiber-Filter-Paper.html); [Clairfiltech fiberglass air filter paper](https://clairfiltech.en.made-in-china.com/product/OFKGZhSYNjcN/China-Fiberglass-Air-Filter-Paper-for-High-Efficiency-Air-Purifier-Composite-Fiberglass-Filter.html); [SNY F8 fiberglass high-temperature media](https://snylifilter.en.made-in-china.com/product/hQyrpgYKJbVE/China-F8-Fiberglass-High-Temperature-Resistant-Synthetic-Fiber-Filter.html); [Glass fiber pocket filter material rolls](https://m.made-in-china.com/product/Factory-Supply-Glass-Fiber-Pocket-Air-Filter-Material-Rolls-883228195.html); [Camfil Opakfil HT](https://camfil.com/ar-ae/products/high-temperature-filters/box-type-up-to-120-c/opakfil-ht/opakfil-ht-_-47318)

Ready-made heat-tolerant filters
- [S9] [Camfil Absolute 1FRSI](https://www.camfil.com/products/high-temperature-filters/box-type-up-to-250-c/frsi/absolute--1frsi-_-32908); [Camfil Airopac HT-HF](https://www.camfil.com/en-au/products/high-temperature-filters/box-type-up-to-250-c/airopac-ht/airopac-ht-hf-_-5723); [Camfil Termikfil 2000](https://www.camfil.com/products/high-temperature-filters/box-type-up-to-350-c/termikfil/termikfil-2000-_-17209); [SNYLI 250 C HEPA filter](https://snylifilter.en.made-in-china.com/product/oQjpUvRgnMWw/China-250-Degrees-High-Temperature-Resistance-HEPA-Filter.html); [RT Air Filtech high-temperature panel](https://rtfiltech.en.made-in-china.com/product/BjNnZDEAAScR/China--HEPA-.html); [The Cary Company 16x25x2 high-temperature MERV 10](https://www.thecarycompany.com/16x25x2-high-temperature-pleated-disposable-air-filter-merv-10)
- [S10] [Instant OdorErase carbon fiber filter](https://instantpot.com/products/odorerase-carbon-fiber-filter-for-instant-air-fryer-grill-4-pack); [MediaMarkt Vortex ClearCook OdourErase filter](https://www.mediamarkt.nl/en/product/_vortex-clearcook-odourerase-filter-142915618.html); [EcoFry EFEGF1 carbon filter](https://argo.webstaurantstore.com/ecofry-efegf1-carbon-filter-for-efe115p-and-efe475pro/763EFEGF1.html); [Kalorik MAXX Charcoalin filter set](https://www.kalorik.com/collections/maxx-accessories/products/kalorik-maxx-charcoalin-activated-charcoal-filter-set)

Sealant
- [S11] [DOWSIL 748 data sheet (Farnell)](https://www.farnell.com/datasheets/2936567.pdf); [DOWSIL 748 90 ml at Applied Industrial](https://www.applied.com/c-brands/c-dow/c-dowsil-lentus/748-90ml-tube/DOWSIL-748-Non-Corrosive-Sealant/p/101915578); [Motion SKU 00786532](https://www.motion.com/products/sku/00786532); [Dow certified solutions for food and beverage processing 2022](https://tewipack.de/fileadmin/website/service/downloads/produktinfos/dow/dow-certified-solutions-food-beverage-processing-2022.pdf); [McMaster-Carr DOWSIL](https://mcmaster.com/products/dowsil)

Carbon
- [S12] [Pinewood-derived carbon, toluene and acetone vapour (PMC7643193)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7643193)
- [S13] [Alibaba honeycomb activated carbon block](https://chinese.alibaba.com/product-detail/Activated-Filter-Air-water-Purifying-Cube-1601013882737.html); [US 4,399,052 activated carbonaceous honeycomb](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4399052)
- [S19] [Thermal regeneration of spent activated carbon (HAL)](https://hal.archives-ouvertes.fr/hal-02427455); [Review, Springer s42834-022-00162-7](https://link.springer.com/10.1186/s42834-022-00162-7); [Alam 2017 MSc thesis (U. Alberta)](https://era.library.ualberta.ca/files/cqn59q4272/Alam_Monisha_2017_02_MSc.pdf)

Fans
- [S14] [Same Sky CBM-979433S-125-467-22](https://www.sameskydevices.com/product/thermal-management/dc-fans/centrifugal-blowers/CBM-979433S-125-467-22); [Same Sky CBM-4010C-160-267-22](https://www.sameskydevices.com/product/thermal-management/dc-fans/centrifugal-blowers/cbm-4010c-160-267-22); [Orion ODC10025 datasheet](https://www.mouser.com/datasheet/2/1491/ODC10025-3599576.pdf); [Airodyn ANPB502012PBH54](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/3705/ANPB502012PBH54_version1.pdf)
- [S15] [Micronel U51HP specification](https://inelso.ru/upload/specs/U51HP.pdf); [Pelonis automotive fans and blowers](https://catalog.pelonistechnologies.com/category/automotive-fans-and-blowers); [SPAL brushless catalogue](https://autoklima-webshop.hu/bemutato_oldalak/spal_ventilator/pdf/brushless_catalogue.pdf)
- [S16] [Micronel U51DL-024KK-4](https://pdf.directindustry.com/pdf/micronel/radial-blower-u51dl-024kk-4/21056-1058664.html); [Micronel U65ML-024KS-5](https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/38/Specification_5F00_U65ML_2D00_024KS_2D00_5.pdf); [Micronel U51DX-012KK-5](https://pdf.directindustry.com/pdf/micronel/u51dx-012kk-5/21056-1003217.html)
- [S17] [Oriental Motor MBD series](https://www.orientalmotor.com/cooling-fans/dc-centrifugal-fans-blowers-mbd-series.html); [Delta BUB blower fans at Mouser](https://www.mouser.in/en/new/delta-electronics/delta-bub-blower-fans/); [Pelonis P1232 Titan DC blower](https://catalog.pelonistechnologies.com/item/blowers/p1232-28-titan--series-dc-blower/p1232l12balb1b-28)
