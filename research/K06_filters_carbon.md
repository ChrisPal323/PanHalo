# K06 — Particulate filtration and activated-carbon odour stage

PanHalo V2 "coaxial air-wash puck". Written 23 Nov 2026 without web access. Every specific number carries a confidence tag:
**[HIGH]** = standard and well established; **[MED]** = recalled from datasheets or catalogues, plausible but must be verified; **[LOW]** = uncertain, must be verified; **[calc]** = derived here (only as good as its inputs).

Operating point (from the brief and K03): through-flow **3 / 5 / 7.5 L/s** (low / normal / boost). Gas at the cartridge is about **50–70 °C** with peaks of 90–100 °C while searing [LOW, K03/K09 assumption]. RH at that temperature is **40–80 %**. Air properties at about 50 °C: μ ≈ 1.96×10⁻⁵ Pa·s, ρ ≈ 1.09 kg/m³, ν ≈ 1.8×10⁻⁵ m²/s [HIGH].
Loads at the cartridge (K03 table, lines 336–341): fine smoke below 1 µm is about **100 mg per cook nominal and 1 g worst case**; coarse 1–20 µm aerosol is about 10 mg/min nominal; adsorbable organic vapour is about **60 mg per cook nominal and 500 mg worst case** (plus about 10 g of ethanol on a wine deglaze) [LOW].
K03 cartridge pressure budget, clean, at 5 L/s: **50 / 70 / 110 Pa** (three fan scenarios).

---

## 0. Bottom line (read this first)

1. **"HEPA/H13" does not fit.** A disc cartridge of about 90 mm usable diameter holds about 0.08 m² of pleated media. At 5 L/s that is a media velocity of about 6 cm/s. H13 glass gives about **390 Pa** there and H13 electret about **170 Pa**, against a 70 Pa budget [calc]. Do not design for, or claim, HEPA.
2. **The particulate grade that fits is MERV 15–16 / E10 synthetic electret**, giving 30 / 50 / 75 Pa at 3 / 5 / 7.5 L/s [calc, MED inputs]. With a 110 Pa fan budget, E11 electret or F9 glass/nanofibre also fits.
3. **Oil discharges electret media.** Design to the *discharged* (mechanical) efficiency. For an E10-class electret that is about **40–65 % at MPPS and about 55–75 % by smoke mass** [LOW–MED] [corrected by auditor: was 65–85 %, inconsistent with the §A1 "+5–20 points above MPPS" rule and with §A6]. Specify the discharged efficiency on the drawing.
4. **The particulate stage, not the carbon, sets cartridge life.** Sticky grease, about 120 mg per nominal cook reaching the cartridge, loads about 0.08 m² of fine media. Expect pressure-drop doubling after roughly **15–30 nominal cooks**, or **2–3 heavy sears** [LOW] [corrected by auditor: aligned with §A6, which derives 15–30 / 2–3]. Vertical or downward-draining pleats, a sacrificial depth layer, and fan-current-based clog sensing are the levers.
5. **A packed granular carbon bed is not feasible across a 90 mm face.** 12×30 mesh, 12 mm deep, costs about **600 Pa at 5 L/s** (Ergun, §B5). Use **pleated granule-laminated carbon media** (about 300–400 g/m², 15–25 Pa, 17–27 g carbon) or a **carbon honeycomb** (about 300 cpsi, 25 mm deep, about 14 Pa, NTU about 2, 35–50 g).
6. **Carbon life** (Wheeler–Jonas, 5 % working capacity): about **17 nominal cooks per 20 g** and **33 per 40 g**, but only 2–4 heavy cooks [calc/LOW]. "30–40 cooks" is honest only for the honeycomb or a 40 g variant, and only at nominal duty.
7. **Plain carbon is weak on the lightest odorants**: formaldehyde, acetaldehyde, acrolein, trimethylamine and H₂S. Blend in **acid-impregnated carbon** (for fish amines) and optionally a little **permanganate-alumina** (for light aldehydes). Ozone, ionisers, photocatalysis and plasma are rejected.
8. **The recommended production cartridge** is one replaceable Ø100 × about 50 mm part: washable knitted-mesh stage in the basket, then a 25 mm pleated E10-class particulate pack, then a 20–25 mm pleated carbon combi pack. Total about **40 / 70 / 110 Pa clean**, about 55–70 g, **about $2–4 COGS at 5k** [LOW], about 20–30 nominal cooks. The honeycomb carbon variant (about 35–50 g, 30–60 cooks) is the upgrade/fallback.

---

# PART A — PARTICULATE

## A1. Candidate media at the standard 5.3 cm/s media velocity

The values are typical clean flat-sheet figures. Efficiency is at MPPS unless noted. "Discharged" means after IPA or oil neutralisation of charge, which is what our filter will see after a few cooks.

| Media | ΔP @ 5.3 cm/s (Pa) | Eff. @ MPPS, charged | Eff. @ MPPS, discharged / mechanical | Notes | Conf. |
|---|---|---|---|---|---|
| MERV 13 synthetic electret (PP/PET) | 8–20 | 50–75 % | 15–35 % | Furnace / Filtrete-type | MED |
| MERV 14–15 synthetic electret | 15–35 | 75–90 % | 30–55 % | | MED |
| MERV 16 / E10 PP melt-blown electret | 25–50 | 85–95 % | 40–65 % | Purifier "pre-HEPA" grade | MED |
| E11 PP melt-blown electret | 40–70 | ≥ 95 % | 50–75 % | | MED |
| E12 PP melt-blown electret | 60–100 | ≥ 99.5 % | 65–85 % | | MED |
| H13 PP/PET electret composite ("H13" purifier) | 90–150 (auditor: doubtful, see audit note A3; some meltblown datasheets recalled at 40–80 Pa) | ≥ 99.95 % | 75–92 % | Most "H13" consumer filters | MED→LOW |
| F8–F9 glass microfibre (wet-laid) | 50–90 | — (mechanical) | 70–90 % @0.4 µm | Stable under oil and heat | MED |
| E10 glass microfibre | 70–110 | — | ≥ 85 % | | MED |
| E11 glass | 100–150 | — | ≥ 95 % | | MED |
| E12 glass | 150–220 | — | ≥ 99.5 % | | MED |
| H13 glass | 230–330 | — | ≥ 99.95 % | Classic HEPA paper ≈ 250–300 Pa | MED |
| ePTFE membrane, H13 (laminated on PET) | 100–180 | — | ≥ 99.95 % | Surface filter: low holding capacity; blinds with sticky grease | MED/LOW |
| ePTFE "washable HEPA" (vacuum type) | 120–250 | — | 99–99.97 % | Washability proven on dust, **not** grease | LOW |
| Nanofibre on cellulose/synthetic (MERV 14–15 / F9) | 50–120 | — | 60–90 % | Surface loading, stable | MED/LOW |
| Glass-fibre oil-mist coalescing depth media (3–10 mm) | 30–150 | — | 80–99 % @0.3 µm | Drains at steady state; CNC mist collectors | LOW |

**Scaling with velocity.** Fibrous media are in Darcy flow (fibre Re ≪ 1), so **ΔP ∝ v** [HIGH].
Diffusion-dominated penetration follows ln P ∝ η_D ∝ Pe^(-2/3) ∝ v^(-2/3) [HIGH, single-fibre theory]. Electrostatic capture falls roughly as 1/v, so charged media degrade faster with velocity [MED].
Worked example for E11 electret (95 % at 5.3 cm/s, ln P = −3.0): at 3.7 cm/s, ln P = −3.0×(5.3/3.7)^(2/3) = −3.8, giving 97.7 %; at 9.1 cm/s, ln P = −2.0, giving 87 % [calc].

**Most-penetrating particle size (MPPS).** Mechanical media: about **0.1–0.3 µm** at 5 cm/s (HEPA glass about 0.12–0.2 µm) [HIGH]. Charged electret: MPPS shifts down to about **0.03–0.1 µm** [MED].
Cooking smoke has its number mode at 30–80 nm and its mass mode at about 0.1–0.4 µm (K03). It sits squarely on the MPPS, so mass efficiency is typically 5–20 points above the MPPS rating [MED].

## A2. Behaviour under oil aerosol — the design-critical part

- **Why NIOSH has N/R/P classes** [HIGH]. N filters are tested with NaCl. R and P filters are tested with DOP oil to a 200 mg challenge, and P filters must not degrade further after that. The classes exist because oil aerosol **neutralises and shields electret charge**: deposited liquid films coat fibres and screen the charge, and the "minimum efficiency" occurs at a loading of the order of 100–200 mg per filter.
  N95 media can go from below 5 % to 10–30 %+ penetration under DOP loading [MED]. Cooking grease is a mixture of triglycerides, free fatty acids and oxidation products: liquid at 50–70 °C, semi-solid at room temperature. It behaves like DOP while hot.
- **Heat also discharges PP electrets.** Charge decay accelerates above about 70–80 °C (TSD peaks for PP are about 100–140 °C) [LOW–MED]. A cartridge in the basket under the glass can see 70–100 °C peaks. **Design to discharged efficiency** and require a "discharged efficiency" line on the spec (EN 1822-5 / ISO 16890-4 IPA conditioning).
- **Loading regimes for liquid aerosol on fibrous media** [MED; Frising/Contal et al. 2005, Payet 1992-era DOP loading work]:
  1. **Film formation.** Droplets wet the fibres. ΔP rises slowly and efficiency rises slightly.
  2. **Bridge and film filling** between fibres. ΔP rises roughly linearly, then exponentially, while efficiency can *fall* as bridges re-entrain droplets.
  3. **Steady state** (pure liquids in depth media). Drainage equals deposition and ΔP plateaus, often at 2–5× clean.
  Thin fine media such as HEPA paper and membranes **form a surface film quickly and do not reach a benign plateau**. Thick, open, oleophobic depth media drain.
- **Cooking grease differs from DOP.** It oxidises and polymerises ("varnish") over days and is solid when cold. Each cool-down freezes the accumulated oil in place, and the next cook re-melts it. Expect no permanent steady state: ΔP drifts up cook by cook [LOW–MED].
- **Holding capacity, planning values** for ΔP doubling with sticky cooking grease [LOW, must test]:
  - fine pleated media (E10–E12, synthetic or glass): **10–30 g/m²**
  - ePTFE membrane: **3–10 g/m²**
  - high-loft synthetic depth prefilter (MERV 8, 150–250 g/m², 5–10 mm): **100–300 g/m²**
  - paint-arrestor or grease-mat type media: 300–1000 g/m² (very coarse; does nothing for smoke)
- **Exploit drainage.** At 60 °C vegetable oil has a viscosity of about 15–25 mPa·s, against about 50–60 at 25 °C [MED]. Collected oil flows if the geometry lets it.
  Upflow through a horizontal disc puts the dirty face downward, so oil drips from the pleat tips back into the basket tray. A vertical-pleat radial cylinder drains down the pleats into the bottom tray, which is better still. Either way, add a **drain lip** to the frame so oil cannot wick into the gasket.

## A3. What commercial ventless / recirculating hoods do (UL 710B, EPA 202)

From memory; verify [MED/LOW]:
- **UL 710B** (recirculating systems for commercial cooking) limits exhaust grease to **5 mg/m³** measured by **EPA Method 202** (condensable particulate) under specified cooking [MED].
- The listed systems use a filter train of **UL 1046 baffle grease filter**, then a mesh or pleated **prefilter**, then a **high-efficiency particulate stage** (often specified as 95 % DOP or HEPA 99.97 % @0.3 µm, as bag or box filters of several m²), then a **deep carbon bed** (tens of kg of granular carbon), then the fan.
  They add **interlocks** (fan and cooking appliance disabled if any filter is missing) and **ΔP switches** that disable the appliance when a filter loads. They also carry fire suppression.
- **Filter-life practice**: baffles washed daily; prefilters weekly to monthly; HEPA replaced on ΔP (months); carbon replaced on hours or odour complaints (3–6 months) [LOW].
- **Lessons for PanHalo.** (i) They need m² of HEPA and kg of carbon for roughly 100–500 L/s, which is about 10–50 g carbon per L/s. Our 20–40 g at 5 L/s is about **4–8 g per L/s**, so a lower odour performance is to be expected [calc]. (ii) Use **ΔP-based** replacement logic, not just a timer. (iii) **Interlock the cartridge**: the fan must not run without it.

## A4. Temperature, humidity and flammability limits of filter components

| Component | Continuous max (°C) | Notes | Conf. |
|---|---|---|---|
| PP melt-blown (electret) | 70–80 (structure to about 90–100) | Charge decay accelerates above about 70 °C | MED |
| PET spunbond / needle felt | 120–150 | | MED |
| Glass microfibre with acrylic binder | 120–150 | Binder-limited; special binders above 250 | MED |
| ePTFE membrane | 250+ | Backing (PET) limits to about 130 | HIGH/MED |
| EVA hot-melt pleat beads | **55–70 (softens)** | **Not acceptable** | MED |
| Polyamide / APAO / PO hot-melt | 100–130 | Specify | MED |
| 2K PU potting (filter grade) | 80–110 (some 120) | | MED |
| Silicone RTV / LSR | 180–200+ | Use acetoxy-free (neutral cure) near food; outgassing low after cure | HIGH/MED |
| PP homopolymer frame | about 90–100 | PP-GF30: HDT about 130–150 | MED |
| ABS frame | 70–80 | **No** | HIGH |
| PBT-GF / PA66-GF frame | 130–150 | Good | HIGH/MED |
| Printed PETG (prototype) | about 65–70 | Marginal; use ASA/PC/PA-CF | MED |
| Activated carbon (adsorbed-organics-laden) self-heating / ignition | Clean AC 350–450; grease-loaded hot spots possibly 200–300 | Keep below 120 °C | LOW |

**Humidity.** Synthetic media are unaffected by RH but condensation wets them; wet cellulose fails, so avoid cellulose substrates. Water adsorption on carbon becomes significant above RH ≈ 50 % (type-V isotherm) [HIGH].
**Cold-start condensation.** The steam front from boiling hits a 20 °C cartridge, condenses, and temporarily raises ΔP. Run low speed for the first minutes; the NTC logic already does this. [auditor: this conflicts with §B4 — with 0.3 g/s steam, 3 L/s is supersaturated at 50 °C, so low speed during boiling *increases* condensation on the electret and carbon. Firmware should key fan speed to humidity/steam (e.g., raise flow or reduce capture) rather than run low speed while boiling; resolve with K03/K09.]

**Flammability.** A grease-loaded filter is fuel. PP and PET media melt and drip and burn; glass media do not burn but their grease does.
- Specify frame UL 94 V-0 or HB minimum and media meeting **UL 900** (filter flammability) or equivalent [MED].
- More important is **flame-trapping**: two layers of fine stainless mesh (aperture ≤ 0.5–0.6 mm, below the about 0.9 mm MESG of hexane-type vapours) in the basket band act as a Davy-lamp arrester at our low velocities [MED].
- The over-temperature cut-out (fan off at exhaust above about 90–100 °C) prevents a pan fire being drawn through the cartridge (K03 §fire).

## A5. Grease pre-separation (washable basket stage)

Single-fibre impaction (wire diameter d_f, Stokes number Stk = ρ_p d² U / (18 μ d_f)). Filter penetration ln P = −4 α η L / (π d_f (1−α)) [HIGH method].
Worked example for a **knitted 304 stainless pad**: wire 0.12 mm, solidity α = 0.025 (about 200 kg/m³), depth 8 mm, U = 2 m/s, oil ρ = 900 kg/m³.

| d (µm) | Stk | η_imp (approx.) | Pad penetration | Capture |
|---|---|---|---|---|
| 3 | 0.38 | 0.15–0.2 | 0.67 | **about 33 %** |
| 5 | 1.06 | 0.5–0.6 | 0.30 | **about 70 %** |
| 10 | 4.2 | about 0.85 | 0.16 | **about 84 %** (more with interception) |

[calc; η curve MED]

Cut-size comparison at 1–3 m/s [MED/LOW]:

| Separator | d50 | ΔP @ 2 m/s | Washable |
|---|---|---|---|
| Single 20-mesh screen | 15–25 µm | under 5 Pa | yes |
| 3–5 layers 20–30 mesh (V1, K03) | 8–12 µm | 5–15 Pa | yes |
| Aluminium expanded-metal hood mesh (5–7 layers) | 6–10 µm | 10–30 Pa | yes |
| Baffle filter (UL 1046) | 5–10 µm; about 0 below 3 µm | 20–60 Pa (at hood velocities) | yes |
| **Knitted stainless pad 6–10 mm, 0.1–0.15 mm wire** | **3–5 µm** | **10–30 Pa** | **yes, dishwasher** |

**Recommendation.** Put a 6–10 mm knitted 304/316 pad (demister-type) behind the perforated band, plus one ≥ 40-mesh layer as the flame trap. It removes most coarse grease (the 1–20 µm mass) and splatter. It **does nothing for smoke**; the cartridge does that. Keep band velocity at or below 2 m/s at boost (K03 flags flooding near 3 m/s).

## A6. Cartridge sizing — media area, ΔP and efficiency at our flows

### Disc pleat pack (primary)
Cartridge OD 100 mm, frame wall plus seal give a pack of about 93 mm, and pleat-end embedment leaves about **90 mm usable**.
- Face area A_f = π/4 × 0.090² = **6.36×10⁻³ m²**. Face velocity at 5 L/s = **0.79 m/s** [calc].
- Pleat media area ≈ A_f × 2h/p × k_loss (k_loss ≈ 0.9 for tips, beads and chord ends).

| Depth h | Pitch p | Media area | v_media @3 / 5 / 7.5 L/s |
|---|---|---|---|
| 20 mm | 3.0 mm | 0.076 m² | 3.9 / 6.6 / 9.9 cm/s |
| 25 mm | 3.5 mm | **0.082 m²** | **3.7 / 6.1 / 9.1 cm/s** |
| 25 mm | 2.5 mm | 0.114 m² (thin media only; channel losses rise) | 2.6 / 4.4 / 6.6 |
| 28 mm | 3.0 mm | 0.107 m² | 2.8 / 4.7 / 7.0 |
| 88 mm usable, 25 / 3.5 | | 0.078 m² | — |

All [calc]. The optimum pitch for 0.3–0.6 mm-thick media at about 25 mm depth and 0.8 m/s face velocity is about 2.5–3.5 mm [MED rule of thumb]. Take **25 mm / 3.5 mm / 0.082 m²** as baseline (robust to pleat crowding as grease loads).

Pack ΔP = media ΔP@5.3 × (v/5.3) × k_geo, with k_geo ≈ 1.2 for channel and entry losses at this face velocity [MED/LOW]. The resulting multipliers are **0.84 / 1.38 / 2.06** at 3 / 5 / 7.5 L/s.

| Grade (media ΔP@5.3 used) | ΔP 3 / 5 / 7.5 L/s (Pa) | MPPS eff. charged 3 / 5 / 7.5 | MPPS eff. discharged 3 / 5 / 7.5 | Fits budget? |
|---|---|---|---|---|
| MERV 13 electret (15) | 13 / 21 / 31 | 72 / 60 / 50 % | 32 / 25 / 20 % | Yes, too weak once oiled |
| MERV 15 electret (25) | 21 / 35 / 52 | 85 / 76 / 66 % | 50 / 41 / 34 % | Yes |
| **E10 / MERV 16 electret (35)** | **29 / 48 / 72** | **95 / 88 / 80 %** | **58 / 47 / 38 %** | **Yes (70 Pa budget)** |
| E11 electret (55) | 46 / 76 / 113 | 98 / 94 / 88 % | 70 / 60 / 50 % | 110 Pa budget only |
| F9 glass (70) | 59 / 97 / 144 | — | 88 / 82 / 75 % (@0.4 µm) | 110 Pa budget only |
| E12 electret (80) | 67 / 110 / 165 | 99.8 / 99.3 / 98 % | 82 / 75 / 66 % | No |
| H13 electret (120) | 100 / 166 / 247 | — | — | No |
| E10 glass (90) | 76 / 124 / 185 | — | 91 / 85 / 78 % | No (unless fan budget ≥ 150 Pa) |
| H13 glass (280) | 235 / 386 / 577 | — | — | **No** |

[calc from §A1 values; efficiency extrapolated by ln P ∝ v^(-2/3)]

**Smoke-mass efficiency.** Most mass lies at 0.2–0.5 µm, above the MPPS. For E10 electret that gives about **85–95 % fresh and about 55–70 % discharged**; for E11/F9 about 90–97 % fresh and about 65–85 % discharged [LOW] [corrected by auditor: was 65–80 % / 75–90 %; the discharged MPPS value at 5 L/s is ~47 % and the mass mode (0.1–0.4 µm) overlaps the mechanical MPPS, so +10–20 points is the defensible uplift]. Because the dome encloses the source, room emission ≈ generated × (1 − capture × η). At 85–90 % capture and 60 % η, the room sees about **45–50 % of an open pan's smoke** [corrected by auditor: was 35–40 % at 70 % η], before counting deposition on the dome, basket and mesh, which helps further [calc/LOW]. Use the room-level test (K03/K11), not media ratings, for claims.

### Short cylinder, radial inward flow (production alternative)
OD 100 / ID 64 mm, 45 mm tall, pleat depth 18 mm, pitch 3.5 mm at the 82 mm mean diameter:
- 258 mm / 3.5 → **74 pleats**
- area = 74 × 2 × 0.018 × 0.040 (potted ends) ≈ **0.106 m²**, which is +30 % over the disc [calc]
- at 60 mm tall, about 0.15 m²

**Pros.** It matches the side-entry basket directly (band → mesh → pleats, then up the core to the fan eye). Pleats are vertical, so it **drains grease** to the tray. It gives more area.
**Cons.** The carbon must go elsewhere (a disc on top of the core, or an inner pleated annulus). It is taller, and the potted end caps are a moulding/PU process. **Evaluate it in CAD** if the basket can hang at least 45–50 mm below the glass.

### Expected life (particulate)
**Assumptions** [LOW]:
- To the cartridge per nominal cook: about 80 mg fine smoke + about 30–50 mg coarse that passes the mesh, about **120 mg**.
- Worst case: about **1.2 g**.
- Allowable loading for ΔP doubling: E10 electret pack at **15–30 g/m²** → 1.2–2.5 g on 0.082 m².
- Add a 3–5 mm PET depth layer laminated or placed on the upstream face: about +0.5–1 g. [auditor: a 3–5 mm layer cannot follow a 3.5 mm-pitch pleat (channel gap ≈ 1.25 mm), so it is a flat layer on 0.0064 m² at 0.79 m/s face velocity; it catches little sub-µm smoke, so this extra capacity is only realised if grease actually deposits in it, and its oil-loaded ΔP at face velocity can exceed the 5 Pa budgeted in §C1. Treat as unverified.]

The usable mass is about **1.7–3.5 g**, which gives **15–30 nominal cooks and 2–3 heavy sears** to ΔP doubling. Fan auto-speed tolerates about 1.5–2× ΔP before boost flow is lost (K04).
**This matches, not exceeds, the carbon life.** Pilot measurement (weigh the cartridge to 0.01 g, measure ΔP at fixed flow) is mandatory.

## A7. Off-the-shelf options for the prototype

All prices and dimensions are recalled [LOW] unless noted.

| Source | What you get | Use | Approx. price |
|---|---|---|---|
| MERV 13–16 furnace filter (Filtrete MPR 1500/1900/2200, Nordic Pure MERV 13/14) | 1" pleated electret on wire backing | Cut media sheets and repleat; grade-A/B tests | $15–30 each [MED] |
| Desktop-purifier "H13" cylinders (Levoit Core 300 / Core Mini RF, generic 3–4" units) | Pleated PP "H13" (really E11–H13 electret) cylinder, often with a carbon layer | Cut pleat packs; Core Mini-size cylinders can test the radial concept | $10–30 [LOW] |
| Automotive cabin filter with carbon (any "activated carbon cabin filter", about 215×245×30 mm class) | Pleated carbon combi + particulate layer | Cut 90 mm discs (3–4 per filter) → carbon combi pack | $12–25 [MED] |
| Robot-vacuum pleated filters (Roomba etc.) | Small rectangular packs about 60×35 mm | Too small; skip | — |
| Respirator P100 pancakes (3M 2091/2291/2097) | Oil-proof P100 media | **Not usable**: rated about 42 L/min per filter (0.7 L/s) at 100–250 Pa; we need 7× the flow | $10–15/pair [MED] |
| Vacuum HEPA bags | Multi-layer meltblown | Not useful | — |
| "HEPA filter media sheet" rolls (Amazon/eBay) | Usually PP electret, occasionally glass | Glass sheet → F9/E10 glass test | $15–40/m² [LOW] |

**DIY sealed cartridge (prototype procedure)**
1. Print a **frame ring** (ASA, PC or PA-CF; *not* PETG/PLA): 100 mm OD, 2.5 mm wall, 50 mm tall, with an internal step at 26 mm to seat the particulate pack and a 1 mm drain lip at the bottom.
2. Pleat or stabilise the media on a **printed pleating comb**: 3.5 mm pitch, 25 mm depth, 26 slots. On a pre-pleated pack, run **beads of high-temperature hot-melt** across the pleat tips (polyamide stick, about 120 °C rating, not craft EVA) every 15–20 mm, on both faces.
3. Cut the stabilised pack to Ø 92 mm with a **hot knife or serrated bread knife**, freezing the pack first if it is soft.
4. Seat the pack in the ring and **pot the cut pleat ends** with a 3–4 mm fillet of **neutral-cure RTV silicone** [corrected by auditor: the examples given, Momentive RTV 108/106 and Permatex high-temp red, are to the auditor's recollection **acetoxy (acetic-acid) cure**, contradicting the neutral-cure requirement; pick an alkoxy/oxime neutral-cure grade and confirm the cure chemistry on the datasheet] [MED→LOW]. Run a bead all round on the upstream and downstream faces so there are no bypass paths. Cure 24–48 h, then bake at 60–70 °C for 2 h to drive off cure volatiles.
5. Carbon pack above it (§B), potted the same way.
6. **Gasket**: 3 mm silicone O-ring cord or silicone foam strip (McMaster) in a printed groove on the cartridge top face, compressing 20–30 % against the fan-plate seat.
7. **Leak check**: smoke pencil or incense at the joints with the fan running, or a PM sensor downstream with the media face masked. Any bypass above 1–2 % caps efficiency.

## A8. Custom OEM cartridge route (production)

- **Process**: media lamination (if combi), rotary or knife pleating, hot-melt bead separators, cut to disc, frame **injection moulded** (PP-GF30 or PBT-GF) with the pack **potted in PU or ultrasonically/heat staked**, moulded or dispensed **foam/TPE gasket**, then individual sealed **barrier bag** (carbon must not adsorb VOCs on the shelf).
- **Who**: Chinese purifier-filter OEMs (Guangdong, Jiangsu, Zhejiang, Fujian clusters; dozens on Alibaba), who already make round "H13 + carbon" cartridges. Media suppliers to name on the spec or ask for: Hollingsworth & Vose (glass, Technostat), Lydall/Unifrax (glass), Ahlstrom, Freudenberg (Viledon / micronAir carbon combi), Berry (meltblown), Kuraray/Calgon/Jacobi (carbon) [MED names].
- **MOQ**: 500–3,000 pcs per SKU for a custom frame. Mould tooling **$3–10k** (single-cavity aluminium/P20) [LOW].
- **Unit cost** (particulate pack + pleated carbon pack + frame + gasket + bag): **$2.5–5 @1k; $2–4 @5k** [LOW]. The honeycomb carbon variant adds $1–3 [LOW].
- **Lead time**: samples 2–4 weeks; tooling 4–6 weeks; production 3–5 weeks plus sea freight 4–6 weeks [LOW].
- **What goes on the drawing/spec**:
  - OD/height/tolerances and gasket compression
  - media grade, basis weight, thickness, supplier/part, and **efficiency both charged and after IPA discharge** (ISO 16890-4 / EN 1822-5 method) at 0.3 µm and at 5.3 cm/s
  - **clean ΔP at 3/5/7.5 L/s** on our fixture, plus a 100 % or AQL ΔP test
  - pleat count, depth and pitch
  - hot-melt type and **≥ 100 °C rating**
  - potting or adhesive spec and temperature
  - frame resin and UL 94 rating
  - media flammability (UL 900 or equivalent)
  - carbon: type (coconut), CTC ≥ 60 % or iodine number ≥ 1000 mg/g, mesh, mass ± 5 %, impregnation and ratio
  - odour/outgassing check (60 °C, 1 h, no odour)
  - RoHS/REACH; packaging in a sealed barrier bag; lot code; dimensional and **leak** test
  - for production, a **"no-cartridge" interlock** feature (key or magnet)

---

# PART B — ODOUR (activated carbon and alternatives)

## B1. What smells, and how well carbon takes it

[MED for chemistry; capacity qualitative]

| Odorant (source) | bp (°C) | Plain AC affinity | Better option |
|---|---|---|---|
| Formaldehyde (all frying, gas burners) | −19 | **Very poor** (about 0) | KMnO₄-alumina, amine-impregnated AC, MnOx catalyst |
| Acetaldehyde | 20 | **Poor** | KMnO₄-alumina; amine-impregnated |
| **Acrolein** (overheated oil, glycerol) | 53 | **Poor–moderate** (breaks through fast) | KMnO₄-alumina |
| Hexanal, heptanal, 2-heptenal, nonanal, 2,4-decadienal ("fried/fatty" oxidised oil) | 130–245 | **Good–very good** | Plain coconut AC |
| Acetic acid | 118 | Moderate | KOH/K₂CO₃-impregnated |
| Butyric/hexanoic acids | 164–205 | Good | Basic impregnation helps |
| H₂S, methanethiol (eggs, brassicas, alliums) | −60 / 6 | Poor | KOH/KI or catalytic AC; KMnO₄ |
| Dimethyl sulfide | 37 | Moderate | |
| Diallyl disulfide, allyl methyl sulfide (garlic) | 138–180 | Good | |
| **Trimethylamine** (fish) | 3 | **Poor** | **Acid-impregnated AC (phosphoric/citric)**: excellent |
| Pyrazines, furans (searing, roasting) | 100–200 | Good | |
| Ethanol (deglazing) | 78 | Weak–moderate; competes for sites | — |
| Water vapour | — | Competes above 50 % RH | — |
| PAH / heavy semi-volatiles | High | Mostly particle-bound → particulate stage | — |

The perceived "frying smell" that lingers is dominated by **C6–C10 aldehydes and dienals plus grease-borne semi-volatiles** (K03). Plain carbon handles these well, and the particulate stage removes the semi-volatile carriers. The irritant **acrolein/formaldehyde** fraction is where carbon is honest-to-goodness weak.

## B2. Impregnations

[MED]
- **Phosphoric or citric acid** (5–15 wt %): amines and NH₃ (fish). For the prototype, **DIY** by soaking GAC in 10 % citric acid, draining, and drying at 90–110 °C.
- **KOH / K₂CO₃ / KI** (5–10 wt %): H₂S, mercaptans, acid gases, short acids. Caustic; buy rather than DIY.
- **KMnO₄ on activated alumina** (4–8 % KMnO₄): oxidises formaldehyde, acetaldehyde, acrolein, H₂S and SO₂. Low *mass* capacity (about 1–3 % by weight for formaldehyde) but real. It is a **self-indicating** purple→brown filter-life indicator.
  *Caution*: it is a strong oxidiser in contact with grease. Keep it downstream of the particulate and carbon stages, limit it to about 10–20 % of the bed, and confirm compatibility with UL/fire testing [LOW].
- Suggested production blend (if granular or honeycomb): **70–80 % coconut AC + 15–20 % acid-impregnated AC + 0–15 % KMnO₄-alumina**. For pleated combi media, ask suppliers for a "kitchen/odour" combi with an acid layer.

## B3. Carbon bed engineering — contact time and kinetics

Industry contact-time rules [MED]:
- respirator OV cartridges: about **0.2–0.5 s**
- commercial HVAC odour beds: 0.05–0.1 s
- kitchen recirculating hoods: about 0.02–0.05 s
- consumer purifier carbon "prefilters": 0.005–0.02 s, which is why many do little

Ours: a 12 mm bed at 0.79–0.88 m/s face velocity gives **about 14 ms**. A pleated layer at 6–10 cm/s with 0.7 mm thickness gives **about 7–11 ms**, but with very fine granules [calc].

Short contact time is acceptable **if the granule size is small**, because external mass transfer scales with the specific area. The useful figure of merit is NTU.

**NTU estimate** (external film, Wakao–Funazkri: Sh = 2 + 1.1 Sc^(1/3) Re^0.6; D ≈ 0.75–1.0×10⁻⁵ m²/s for C6–C9 aldehydes; Sc ≈ 1.8–2.4) [method HIGH, inputs MED]:

| Format @ 5 L/s | dp (mm) | v (m/s) | L | k (m/s) | a (m⁻¹) | NTU | Single-pass (fresh, film-limited) |
|---|---|---|---|---|---|---|---|
| Granular 12×30, 85 mm face, 12 mm | 1.0 | 0.88 | 12 mm | 0.16 | 3,600 | about 7.8 | above 99 % (but see ΔP) |
| Granular 4×8, 10 mm | 3.4 | 0.88 | 10 mm | 0.09 | 1,060 | about 1.1 | about 65 % (intra-particle limits → about 50 %) |
| **Pleated combi, 400 g/m² (0.67 mm layer of 0.45 mm granules)** | 0.45 | 0.096 | 0.67 mm | 0.095 | 8,000 | **about 5** | **above 99 %** |
| **Honeycomb 300 cpsi, Dh 1.17 mm, L 25 mm** | — | 1.25 in channel | 25 mm | 0.035 (Sh ≈ 4.1, Gz ≈ 7) | 4/Dh | **about 1.8–2.4** | **about 83–91 %** (3 L/s: about 97 %; 7.5 L/s: about 80 %) |

Real single-pass efficiency is lower than film-limited because of intraparticle (wall) diffusion and competitive adsorption: plan **85–98 % fresh for C6+ aldehydes in pleated combi, 75–90 % in honeycomb, and far lower (10–50 %, falling within minutes) for acetaldehyde/formaldehyde/acrolein on plain carbon** [LOW].

## B4. Humidity, temperature and grease fouling

- **RH**: K03's 0.3 g/s vapour into about 5.5 g/s of air adds about 55 g/kg (≈ 63 g/kg with ~8 g/kg room moisture). Saturation is about 86 g/kg at 50 °C and 150 g/kg at 60 °C [HIGH]. Converting via vapour partial pressure (not the ratio W/W_sat), the **RH at the carbon is about 75 % at 50 °C and 47 % at 60 °C at 5 L/s** [corrected by auditor: was 35–65 %, which is the degree of saturation, not RH]. At **3 L/s** the mix is ≈ 100 g/kg: **supersaturated (condensing) at 50 °C** and ≈ 70 % RH at 60 °C; at 7.5 L/s ≈ 34–55 %. Low fan speed during boiling therefore drives the cartridge toward condensation.
  Above about 50 % RH, capacity for ppm-level hydrophobic VOCs drops by about 20–50 %, and for water-miscible light species much more [MED].
  Pre-adsorbed water also slows uptake. Coconut microporous carbon is the right choice; it is not exempt.
- **Temperature**: from 25 to 60 °C, equilibrium capacity at ppm levels falls by about 30–60 % for mid-volatility VOCs (Dubinin–Radushkevich, RT ln(Ps/P) term) [MED]. Heavy aldehydes are less affected.
- **Desorption on cool-down/run-on ("stale-hood smell")**: weakly held species (ethanol, light aldehydes, water) partly re-emit when clean, cooler room air passes. Keep the **run-on short and at low speed**, and do not run room-air "purify" modes through a used carbon stage [MED].
- **Grease fouling**: oil aerosol blinds carbon pores irreversibly. A pleated carbon layer *behind* the particulate stage is protected at roughly the discharged efficiency (the 30–50 % of fine smoke that passes still deposits on it).
  Expect the carbon's own capacity loss from grease to be comparable to its VOC loading [LOW]. That is another reason the particulate grade above E10 is not wasted.

## B5. Pressure drop of carbon formats (Ergun worked numbers)

Ergun: ΔP/L = 150 μ (1−ε)² v / (ε³ d_e²) + 1.75 ρ (1−ε) v² / (ε³ d_e) [HIGH], with ε = 0.40 and d_e = sphericity (about 0.65) × mean sieve size.

For the **85 mm face (5.67×10⁻³ m²)**, v = 0.53 / 0.88 / 1.32 m/s at 3 / 5 / 7.5 L/s:

| Bed | d_e | ΔP 3 / 5 / 7.5 L/s | Carbon mass |
|---|---|---|---|
| 12×30 coconut, 12 mm | 0.70 mm | **300 / 590 / 1070 Pa** | about 31 g |
| 12×30 coconut, 6 mm | 0.70 mm | 150 / 300 / 535 Pa | about 15 g |
| 20×50, 4 mm | 0.40 mm | about 270 / 500 / 860 Pa [corrected by auditor: was 290/440/760] | about 10 g |
| 4×8 pellets/granules, 10 mm | 2.2 mm | 40 / 95 / 185 Pa [corrected by auditor: was 50/95/165] | about 26 g (and poor kinetics) |

**Verdict: no packed granular bed across the puck face is compatible with a 50–110 Pa total budget** [calc, HIGH confidence in the conclusion].

| Format | ΔP 3 / 5 / 7.5 L/s | Carbon in Ø90 | Kinetics | Verdict |
|---|---|---|---|---|
| **Pleated combi 400 g/m², 25 mm deep, 5.5 mm pitch (0.052 m²)** | **9 / 15–25 / 25–40 Pa** | **about 21 g** | Excellent | **Primary** |
| Same at 30 mm deep / 5 mm pitch (0.069 m²) | 8 / 13–20 / 20–30 Pa | about 27 g | Excellent | Primary-plus (taller) |
| **Carbon honeycomb 300 cpsi, Ø90 × 25 mm** | **8 / 14 / 22 Pa** | **about 35–50 g of honeycomb** (auditor: 159 cm³ × ~0.22–0.3 g/cm³; this is *block* mass. Ceramic-bonded honeycombs are often only ~30–60 % carbon, i.e. ~12–30 g carbon; verify carbon content) | Good (NTU about 2) | **Upgrade/fallback; oven-regenerable if ceramic-bonded** |
| Honeycomb 100 cpsi × 15 mm | about 2 / 4 / 6 Pa | about 25 g | Weak (NTU about 0.4 → about 30 %) | No |
| Bonded carbon block (porous) | High | — | — | No |
| Carbon-impregnated foam / 2 mm sheet (V1) | Low | **50–150 g/m² → 0.4–1 g in Ø95** | Poor (binder-blocked powder) | **Why V1 smelled** |
| Activated carbon cloth/felt (ACC, about 100–200 g/m²) | Low | 1–1.5 g flat; about 10 g pleated | Excellent kinetics, low mass, expensive | Niche |

[auditor: "400 g/m²" is often quoted as *total* combi-media basis weight (scrims + adhesive + carbon); if so carbon is ~70–85 % of it, i.e. ~15–18 g in 0.052 m², not 21 g. Also, a 0.67 mm layer is only ~1.5 granule diameters thick; packed-bed NTU correlations overstate performance for such thin, non-uniform, adhesive-bonded layers (gaps and bypass), so treat NTU ≈ 5 as an upper bound.]
Pleated combi ΔP worked at 5 L/s: v = 0.096 m/s; Ergun viscous term with d_e = 0.35 mm gives 1.35×10⁵ × 0.096 ≈ 13,000 Pa/m; × 0.67 mm ≈ 9 Pa; + scrims 5 Pa; × k_geo 1.3 → **about 18 Pa** [calc].
Honeycomb ΔP: ΔP = 28.4 μ L u / Dh² ≈ 12.7 Pa, plus entry/exit about 1.3 Pa → **about 14 Pa** [calc].

## B6. Precedents

[LOW–MED; verify]
- **Domestic recirculating range-hood carbon**: typically **150–500 g** of granular or "grained" carbon per hood at 100–300 m³/h. Replace every **3–6 months or about 120 h** of use. Cheap hoods use carbon-impregnated nonwoven and work poorly.
- **Regenerable "long-life" hood carbon** (Bosch/Siemens/Neff "CleanAir"/regenerative modules, Elica "Long Life"): oven-bake about **200 °C for about 2 h every 3–4 months**, quoted life up to about 10 years [LOW]. The format is ceramic/honeycomb-style, which supports the honeycomb upgrade path.
- **AirHood carbon disc 140 mm × 8 mm**: if it is a granular-filled sandwich, about 35–55 g; if it is foam, about 5–15 g. Unknown; verify.
- **Deep-fryer lid filters** (DeLonghi, T-fal): metal mesh + small carbon pad, replaced about every 3 months; marketed odour reduction is modest.
- **Respirator OV cartridges**: tens of g of carbon (about 40–80 g per cartridge [LOW]) at about 0.25–0.7 L/s each. Service life follows **Wheeler–Jonas**:
  t_b = (W_e·W)/(C₀·Q) − (W_e·ρ_B)/(k_v·C₀) · ln((C₀−C_x)/C_x)
  - W_e = working capacity (g/g); W = carbon mass (g); C₀ = inlet concentration (g/m³); Q = volumetric flow (m³/min)
  - ρ_B = bed bulk density (g/cm³); k_v = rate coefficient (min⁻¹); C_x = breakthrough concentration (g/m³)

## B7. Capacity and lifetime for PanHalo (Wheeler–Jonas first term)

C₀ = 6 mg/min ÷ 0.3 m³/min = **20 mg/m³** nominal. Q = 0.3 m³/min. W_e = 3–10 % for the mixed C6+ odour load at 50–60 °C and RH 50 % [LOW].
Life (minutes) = W_e·W / (C₀·Q), at 10 min per cook:

| Carbon mass | W_e = 3 % | 5 % | 10 % | Worst-case cook (50 mg/min) at 5 % |
|---|---|---|---|---|
| 20 g (pleated) | 10 cooks | **17 cooks** | 33 cooks | 2 cooks |
| 40 g (honeycomb) | 20 | **33** | 67 | 4 |
| 80 g | 40 | 67 | 130 | 8 |

[calc]

Light aldehydes break through within the first cook regardless of mass. Carbon also does not stop being useful at "breakthrough", because odour perception is logarithmic: a 50 %-loaded bed still cuts heavy aldehydes substantially. A pragmatic **filter-life counter** = Σ (fan-on minutes × flow × temperature weight), set so that about **25 cooks (pleated)** or **40 cooks (honeycomb)** triggers "replace soon". Cross-check with clogging inferred from fan current/RPM at fixed duty (§C).

**Oven regeneration feasibility**:
- Pleated combi (PET/PP scrims, hot-melt, plastic frame): **no**.
- Honeycomb with ceramic binder in a metal ring: **yes** technically (150–200 °C, 1–2 h). It restores 50–80 % of capacity for volatile species but not for grease-polymerised fouling, and it makes the user's oven smoke and smell [LOW]. It is a credible V3 "permanent carbon" story; not for launch.

## B8. Alternatives — honest feasibility

| Option | Verdict | Reason |
|---|---|---|
| Hydrophobic zeolite (high-silica ZSM-5/Y) | Supplement at most | Pores too small for C8–C10 aldehydes; good for small molecules; costly; no advantage at our scale [MED] |
| TiO₂ photocatalysis + UV-A/C LED | **No** | Needs seconds of contact; makes formaldehyde and acetaldehyde as by-products; grease fouls the catalyst; LED power budget [MED] |
| Ozone generators / ionisers | **No** | Ozone reacts with alkenes and terpenes to form secondary aerosol and aldehydes. CARB limits air-cleaner ozone to 0.050 ppm; UL 2998 is "zero ozone". Reputational risk [HIGH/MED] |
| Non-thermal plasma | **No** | Ozone/NOx by-products, HV electronics, efficiency at ms residence; commercial-duct-only [MED] |
| Room-temperature MnOx formaldehyde catalyst (honeycomb) | Maybe later | Real (used in purifiers) but poisoned by grease and humidity; only behind good particulate [LOW] |
| Pt/Pd oxidation catalyst | **No** | Needs above 200–250 °C light-off |
| Electrostatic precipitator for smoke | Interesting, not now | Ozone, HV and cleaning; it would relieve the fine-media ΔP problem (V3 study) |

## B9. Prototype carbon purchases

[LOW prices]
- Coconut-shell GAC 12×40 or 8×30 (water/aquarium/"air" grade), 1–5 lb: $10–25. Use it for impregnation experiments and as a granular reference (it will show the ΔP problem).
- Carbon cabin filters: source of pleated **combi** media (likely only 100–200 g/m², i.e. about 5–10 g per Ø90 pack). Cheapest real-world pleated carbon.
- "Activated carbon pleated filter" purifier replacements, or bulk **granule-laminated carbon media rolls** (Alibaba/Amazon, "activated carbon filter media 200 gsm / 400 gsm").
- **Honeycomb activated-carbon blocks** ("honeycomb activated carbon 100×100×50 mm", sold for VOC and spray-booth use): $10–30 for a few. Check the cell size; many are 100–200 cpsi (too coarse). Cut a Ø90 core with a hole saw or bandsaw and seal the cut periphery with RTV.
- Citric acid (food grade) for DIY acid impregnation. KMnO₄-alumina beads, sold as "ethylene absorber" for produce or refrigerators, $10–20.

---

# PART C — RECOMMENDED CARTRIDGE ARCHITECTURE

## C1. Production primary: "C-1 stacked pleat" (single replaceable part)

```
            ↑ to fan eye (clean side)
 ┌──────────────────────────┐  gasket (TPE/foam) on top face, magnet/key for interlock
 │ Pleated CARBON combi      │  25 mm deep, 5.5 mm pitch, ≈0.052 m², 400 g/m² → ≈21 g
 │ (coconut + 15–20% acid)   │  (optionally a thin KMnO4-alumina-loaded layer)
 ├──────────────────────────┤
 │ Pleated PARTICULATE        │  25 mm deep, 3.5 mm pitch, ≈0.082 m²,
 │ E10/MERV16 electret       │  spec: charged ≥85% & IPA-discharged ≥50% @0.3 µm, 5.3 cm/s
 │ + 3 mm PET depth layer    │  sacrificial loading layer on the upstream (lower) face
 └──────────────────────────┘  drain lip; frame PP-GF30 or PBT-GF, Ø100 × ≈52 mm
            ↑ from knitted stainless pad + flame-trap mesh in washable basket
```

| Parameter | 3 L/s | 5 L/s | 7.5 L/s | Conf. |
|---|---|---|---|---|
| ΔP particulate (clean) | 29 | 48 | 72 Pa | calc / MED |
| ΔP carbon pack | 9 | 18 | 30 Pa | calc |
| ΔP depth layer + frame entry/exit | 2 | 5 | 10 Pa | LOW |
| **Total cartridge clean** | **about 40** | **about 70** | **about 110 Pa** | calc. Matches K03's 70 Pa scenario with **zero margin** [auditor: uses the mid-range E10 value (35 Pa flat); at the top of the §A1 range (50 Pa) the total is ≈ 90 Pa at 5 L/s. The knitted pad (10–30 Pa) and flame-trap mesh are not in this total; confirm K03's budget allocates them separately] |
| Smoke mass eff., fresh | 92–97 % | 85–95 % | 80–90 % | LOW |
| Smoke mass eff., oil-discharged | 65–78 % | 55–70 % | 48–62 % | LOW [corrected by auditor: was 70–85 / 65–80 / 55–72 %] |
| C6+ aldehyde single-pass, fresh carbon | above 98 % | 90–98 % | 85–95 % | LOW |
| Light aldehydes (acrolein/HCHO) | 10–40 %, short-lived | | | LOW |

- **Mass**: media 8–10 g; carbon media about 25 g; hot-melt 3 g; frame 15–20 g; gasket 2 g → **about 55–65 g**.
- **COGS**: $2–4 at 5k [LOW], which supports a **$8–10 retail** two-pack economics.
- **Life**: **about 20–30 nominal cooks** (particulate loading and carbon reach end of life at a similar point), or 2–4 heavy sears. Recommended consumer guidance: "**replace about monthly with regular cooking, or when the halo shows amber**".

**Variant C-1H (110 Pa fan budget)**: E11 electret or F9 glass particulate pack instead (ΔP about 76–97 Pa) → total about 95–115 Pa at 5 L/s. Discharged smoke-mass efficiency rises to about 75–90 %. Choose this if K04's fan delivers 5 L/s at 150 Pa system ΔP within 45 dBA.

## C2. Production upgrade / fallback: "C-2 honeycomb carbon"

The same particulate pack, with carbon as a **Ø90 × 25 mm, about 300 cpsi activated-carbon honeycomb** (35–50 g).
- **ΔP**: about 39 / 67 / 104 Pa total [corrected by auditor: 29+8+2 / 48+14+5 / 72+22+10; was 38/64/97].
- **Single-pass for C6+**: 80–90 % fresh.
- **Life**: about **30–60 nominal cooks** *if* the honeycomb holds 35–50 g of **carbon**; a ceramic-bonded block with ~12–30 g carbon gives only ~10–30 cooks (§B7 scaling) [auditor caveat].
- **Cost**: +$1–3 [LOW].
- **Mass**: +15–25 g.

Pick this if the pilot shows odour complaints before the particulate stage clogs. It also opens a regenerable separate-carbon-cassette path (V3).

## C3. Geometry alternative to study: "C-3 radial cylinder"

A pleated cylinder of about 0.106 m² (45 mm tall) fills the basket, with side entry and vertical draining pleats. Carbon goes as a pleated disc capping the core under the fan eye.
- **Gain**: +30 % particulate area (ΔP and life up to about +30 %) and better grease drainage.
- **Cost**: two-part pack and PU end caps.
- **Decide** after the basket height is fixed in CAD.

## C4. Prototype build now (founder, about 2–3 weeks, about $150–250 total)

1. Build **three particulate packs** (25 mm / 3.5 mm, Ø92, RTV-potted in printed ASA rings):
   - (A) MERV 13 furnace media
   - (B) "H13" purifier-cylinder media (really E11–H13 electret), repleated or cut
   - (C) F9/E10 glass sheet if obtainable
2. Build **two carbon packs**:
   - (i) pleated combi cut from a carbon cabin filter
   - (ii) a Ø90 honeycomb core, if one with ≥ 200 cpsi can be bought
   - plus one 12×30 granular 10 mm tray *only* to confirm the ΔP verdict
3. Measure on a flow bench:
   - **ΔP at 3/5/7.5 L/s**: Sensirion SDP810-500 Pa or a $20 digital manometer; flow from a calibrated orifice or anemometer
   - **efficiency** with incense or oil smoke: two PM sensors (Sensirion SPS30 / Plantower PMS5003) up- and downstream; ratio only, since cheap sensors mis-size oil smoke
   - **odour proxy**: SGP41/BME688 upstream and downstream, qualitatively, plus blind sniff panels
4. Cook-loading test: 20 cooks of a standard sear (K03 protocol). Weigh the cartridge (0.01 g) and log ΔP and fan current after each cook. This **directly calibrates the life counter and the claim**.
5. Firmware: with a fixed-PWM BLDC, rising RPM / falling current at constant duty indicates clogging. Calibrate it against ΔP and use it as a second life signal. Inhibit the fan if the cartridge interlock is open.

## C5. Honest claim language

- **Avoid**: "HEPA", "True HEPA", "H13", "eliminates odours/smoke", "99.97 %", and anything with ozone/ionisation. FTC substantiation applies (K11).
- **Defensible after testing**: "Multi-stage filtration: washable stainless grease screen + fine particle filter + activated-carbon odour filter."
- **Defensible after testing**: "Captures up to X % of cooking smoke particles in lab tests" (state test, particle size, flow, and that X is the *room-level* reduction vs an uncovered pan).
- **Defensible after testing**: "Activated carbon reduces cooking odours"; "replace the filter about every month of regular cooking (about 25 cooks)."
- If you ever want a filter rating, test the cartridge flat media to **ISO 16890 (ePM1)** and quote "ePM1 ≥ x %" rather than inventing a HEPA class.

---

# CHALLENGES TO THE PROVISIONAL ARCHITECTURE

1. "Fine particulate media" must be **E10-class electret at most** within the 70 Pa budget. A HEPA-grade cartridge is off the table unless the fan budget about triples.
2. **Grease, not carbon, limits filter life.** Without drainage-friendly geometry and a sacrificial depth layer, 30–40 cooks is optimistic. Vertical pleats (radial cylinder) are worth the CAD study.
3. **Packed granular carbon cannot sit across the puck face.** Use pleated combi or honeycomb. Expect 20–40 g carbon, not 30–80 g, unless the height grows.
4. **Cartridge temperature**: a cartridge in the basket below the glass may see 70–100 °C. That excludes PP-only frames, EVA hot-melt and PETG prototypes, and accelerates electret decay. Confirm the temperature at the cartridge face (K09). The NTC cut-out threshold should protect the *cartridge*, not just the exhaust.
5. **Run-on cool-down desorbs light odorants** from used carbon. Keep it short and low-flow.
6. A **cartridge-present interlock** and **clog sensing via fan current/RPM** should be part of the electronics spec (K08), not only a cook counter.
7. The **basket band mesh should be a knitted pad plus a ≤ 0.6 mm-aperture flame-trap layer**, not plain 20-mesh.

---

# VERIFY-NEXT (priority order; about 15–20 searches)

1. **Media ΔP and efficiency at 5.3 cm/s.** Queries: "Hollingsworth Vose Technostat datasheet pressure drop 5.3 cm/s"; "E10 E11 meltblown electret filter media pressure drop Pa"; "H13 glass fiber HEPA media 5.3 cm/s pressure drop Lydall". Confirms the table in §A1, which sets the particulate grade.
2. **Discharged efficiency of electret media**: "IPA discharged efficiency MERV 16 electret ISO 16890-4"; "electret filter oil aerosol DOP loading efficiency degradation".
3. **Liquid / cooking-oil aerosol loading of fibrous filters, g/m² versus ΔP**: "Frising Contal 2005 oil mist filter clogging"; "cooking oil aerosol HEPA loading pressure drop"; "UL 710B filter loading test grease".
4. **UL 710B limit and train**: "UL 710B 5 mg/m3 EPA Method 202"; vendor manuals for ventless hoods (Giles, Wells WVU/ventless, Halton, CaptiveAire RVH) for filter train and replacement intervals.
5. **Pleated granular carbon combi media**: "activated carbon composite filter media 400 gsm pressure drop" (Freudenberg Viledon, Kuraray, Jacobi, Chinese mills). Confirms g/m², thickness, ΔP and minimum pleat pitch.
6. **Carbon honeycomb availability**: "activated carbon honeycomb 300 cpsi", "honeycomb activated carbon 400 cpsi carbon content density". Find vendors with small diameters or block sizes, carbon content and BET/iodine number.
7. **Regenerable hood carbon precedent**: "Bosch regenerative activated carbon filter 200 °C 2 hours"; "Siemens iQdrive cleanAir regenerative"; "Elica long life filter regenerate".
8. **Domestic recirculating hood carbon mass and interval**: "range hood charcoal filter weight grams replacement 120 hours".
9. **AirHood carbon disc construction and mass** (R02 has the product): search "AirHood replacement filter carbon weight".
10. **Hot-melt and potting temperatures**: "polyamide hot melt filter pleating temperature resistance"; "PU potting compound filter 120 °C continuous".
11. **PP electret thermal charge decay**: "polypropylene electret charge stability 70 °C 80 °C filter efficiency".
12. **Knitted wire mesh demister efficiency versus droplet size at 2 m/s, thin pads**: "knitted mesh mist eliminator efficiency 5 micron 0.11 mm wire"; Koch-Otto York, Amacs datasheets.
13. **Flame arrestor**: "MESG hexane 0.93 mm"; "fine wire mesh flame arrestor aperture hydrocarbon".
14. **Activated-carbon adsorption of acrolein, acetaldehyde and formaldehyde, and trimethylamine on acid-impregnated carbon**: "acrolein breakthrough activated carbon", "trimethylamine phosphoric acid impregnated activated carbon capacity".
15. **KMnO₄-alumina compatibility with grease/organics and fire classification**: "potassium permanganate alumina media safety kitchen exhaust Purafil".
16. **Off-the-shelf parts**: Levoit Core Mini / Core 300 filter dimensions and media type; carbon cabin filter carbon g/m² (e.g., Bosch/Mann CUK series); 3M 2091/2097 airflow resistance at 85 L/min; Sensirion SDP810-500Pa price; SPS30 price.
17. **OEM cartridge pricing/MOQ**: Alibaba "custom round H13 carbon filter cartridge 100 mm MOQ price" (get 3 quotes); mould cost for a Ø100 PP-GF frame.
18. **FTC/HEPA claim guidance** (cross-check with K11): "FTC HEPA claim air purifier substantiation"; ISO 16890 ePM1 consumer labelling.

Added by auditor (doubtful items; verify before design freeze):
19. **Electret ΔP by grade** (H13/E12/E11 PP meltblown composite at 5.33 cm/s; auditor recalls some datasheets at 40–80 Pa for "H13", far below the 90–150 Pa used) and their **IPA-discharged** efficiency. If lower, E12/H13 electret may fit the budget; the discharged efficiency, not the grade name, decides.
20. **Pleated carbon combi: basis weight split** (carbon g/m² versus total g/m²), thickness and minimum pleat pitch.
21. **Carbon honeycomb carbon content** (wt % carbon in ceramic-bonded versus all-carbon honeycombs) and block density.
22. **RTV cure chemistry** for any named silicone (Momentive RTV 106/108, Permatex red believed acetoxy-cure); choose a confirmed neutral-cure grade.
23. **Cooking-oil holding capacity (g/m²) to ΔP doubling** for fine pleated electret media, and whether a flat PET depth layer at 0.8 m/s face velocity adds usable capacity.
24. **Smoke-mass efficiency of discharged E10/E11 media** against a real frying-oil aerosol (scanning mobility or gravimetric), to replace the 55–70 % estimate.
25. **Steam/condensation at low flow**: measure RH and condensation at the cartridge at 3 / 5 / 7.5 L/s during boiling (K03/K09); the 0.3 g/s steam assumption makes 3 L/s supersaturated at 50 °C.
26. **EN 1822-5 discharge-conditioning** reference: confirm that EN 1822-5 (not only ISO 16890-4 / ISO 29463) specifies an IPA/discharged efficiency test before writing it on the drawing.

---

## Independent audit notes

Auditor: independent re-derivation, 23 Nov 2026, **no web access**. Everything below marked "recall" is the auditor's own memory and is **not verified**. Calculations were re-run numerically (μ = 1.96×10⁻⁵ Pa·s, ρ = 1.09 kg/m³, ν = 1.8×10⁻⁵ m²/s).

| # | Claim | Verdict | Reasoning |
|---|---|---|---|
| A1 | Media area 0.082 m², v_media 3.7/6.1/9.1 cm/s, face 0.79 m/s | Agree | π/4·0.09² = 6.36×10⁻³ m²; ×(2·25/3.5)×0.9 = 0.0818 m²; 5 L/s → 0.786 m/s face, 6.1 cm/s media. Other pleat rows also re-checked (0.076, 0.114, 0.107, 0.078). |
| A2 | Pack multiplier 0.84/1.38/2.06 (k_geo 1.2) | Agree (nit) | (v/5.3)×1.2 = 0.83/1.38/2.07. A Poiseuille estimate of the ~1.25 mm pleat channels gives an **additive** ≈ 8 Pa at 5 L/s, not a multiplier: right for E10, pessimistic for H13 glass (~330 Pa rather than 386). The conclusion is unchanged. With thicker high-loft electret media (≥ 0.6 mm), the channel gap shrinks and this loss grows. |
| A3 | H13 glass ~390 Pa; H13 electret ~170 Pa at 5 L/s | Glass agree; electret **doubtful** | Glass HEPA paper at 250–330 Pa / 5.33 cm/s matches the auditor's recall. For PP meltblown "H13" composite, the auditor recalls Chinese media datasheets listing roughly 40–80 Pa at 5.33 cm/s (charged rating), so 90–150 Pa may be about 2× too high. Design impact: E12/H13 electret might fit the 70–110 Pa budget charged, but the discharged efficiency is set by the fibre structure (see added insight on quality factor), so the "no HEPA claim" conclusion stands. VERIFY 19. |
| A4 | E10 electret pack 29/48/72 Pa | Agree with caveat | 35 × 0.83/1.38/2.07. The input is the mid-range of 25–50 Pa; at 50 Pa the pack is ≈ 69 Pa and the cartridge ≈ 90 Pa. Zero margin to the 70 Pa scenario (noted in §C1). |
| A5 | E11 / F9 pack ≈ 76 / 97 Pa | Agree (arithmetic) | 55×1.38 = 76, 70×1.38 = 97. The inputs are recalled [MED]. |
| A6 | Discharged E10 MPPS 40–65 %; smoke mass 65–80 % | MPPS agree; mass **corrected** | ln P ∝ v^(−2/3) extrapolation reproduces 58/47/38 % from a 50 % mid-value. The report's own rule ("mass 5–20 points above MPPS") gives ~55–70 %, not 65–80 %. Corrected in §0, §A6 and §C1; room-level estimate becomes ~45–50 % of open-pan smoke. Charged-efficiency extrapolation also uses v^(−2/3) although the text says electrostatic capture falls ~1/v, so the charged values at 7.5 L/s are slightly optimistic (E10 ≈ 74 % rather than 80 %). |
| A7 | MPPS 0.1–0.3 µm mechanical, 0.03–0.1 µm electret | Agree | Consistent with single-fibre theory and the auditor's recall. Minor inconsistency: §A1 says the mass mode sits "on" the MPPS, while §A6 says it is "above" it. |
| A8 | Holding 15–30 g/m² → 1.2–2.5 g (+0.5–1 g depth layer) | Arithmetic agree; depth-layer part **doubtful** | 0.082 × 15–30 = 1.2–2.5 g. A 3–5 mm layer cannot pleat at 3.5 mm pitch, so it is flat on 0.0064 m² at 0.79 m/s. It collects little sub-µm smoke, so its 100–300 g/m² capacity is largely unused, and when oiled its ΔP at face velocity may exceed the 5 Pa allowance. LOW tag is appropriate. VERIFY 23. |
| A9 | Particulate life 15–30 cooks; 2–3 sears | Agree (arithmetic) / inconsistency fixed | 1.7–3.5 g ÷ 0.12 g = 14–29; ÷ 1.2 g = 1.4–2.9. The bottom line said 15–40 / 2–6 and 100–150 mg; aligned to §A6. |
| A10 | Granular 12×30, 12 mm: 300/590/1070 Pa | Agree | Ergun with ε 0.40, d_e 0.70 mm → 301/594/1069 Pa. With ε 0.45–0.5 it is ~½ of that, still infeasible. Rows 20×50 and 4×8 were slightly off (now 270/500/860 and 40/95/185). The conclusion stands. |
| A11 | Pleated combi 0.052 m², ~21 g, 9/18/30 Pa, NTU ~5 | Area/ΔP agree; mass and NTU **doubtful** | Area 6.36e-3 × 9.09 × 0.9 = 0.052; Ergun viscous 1.35×10⁵ × 0.096 × 0.67 mm = 8.7 Pa → ~18 Pa. Wakao: Re 2.4, Sh 4.4, k 0.083 m/s, a 8000 m⁻¹ → NTU 4.6. Problems: (i) 400 g/m² is often the total-media basis weight, giving ~15–18 g carbon; (ii) 400 g/m² in 0.67 mm implies 0.6 g/cm³, denser than GAC bulk density (0.45–0.5), so the layer is likely thicker or lighter; (iii) a 1.5-granule layer is not a packed bed, so NTU 5 is an upper bound. VERIFY 20. |
| A12 | Honeycomb 300 cpsi: 8/14/22 Pa, NTU 1.8–2.4, 35–50 g | ΔP/NTU agree; mass **doubtful** | Pitch 1.47 mm, OFA 0.64, u_ch 1.24 m/s, Re 81, laminar ΔP = 28.4μLu/Dh² = 12.6 Pa (+ developing flow/entry ≈ 14–16 Pa). Gz ≈ 8, Sh ≈ 4 → NTU ≈ 2.0 → 87 %. 35–50 g is block mass (159 cm³ × 0.22–0.3 g/cm³); ceramic-bonded types may hold only ~12–30 g of carbon. C2 life of 30–60 cooks depends on this. Corrected/caveated in §B5 and §C2. C2 total ΔP was 64 Pa; the components sum to 67 Pa (fixed). |
| A13 | V1 sheet 0.4–1 g carbon, < 1 cook | Agree | 7.09×10⁻³ m² × 50–150 g/m² = 0.35–1.06 g; at W_e 5 % that is 18–53 mg against 60 mg/cook. |
| A14 | Wheeler–Jonas: 17 cooks/20 g, 33/40 g, worst 2–4 | Agree (arithmetic); inputs LOW | 0.05×20 g / (0.020 g/m³ × 0.3 m³/min) = 167 min = 16.7 cooks of 10 min. This is the first (stoichiometric) term only, so it is an upper bound. Missed: a 10 g ethanol deglaze is ~10× the bed's whole working capacity (~1 g), so it passes straight through and temporarily occupies sites. |
| A15 | RH at carbon 35–65 % | **Corrected** | The author divided W by W_sat (degree of saturation). Via partial pressure, with ~8 g/kg room moisture: 5 L/s → 76 % RH at 50 °C, 47 % at 60 °C; **3 L/s → supersaturated at 50 °C**; 7.5 L/s → 34–55 %. This contradicts the §A4 advice to run low speed during the steam front (annotated there). Carbon capacity loss is then at the high end of 20–50 %. |
| A16 | Plain AC weak on HCHO, acetaldehyde, acrolein, TMA, H₂S; acid-AC and KMnO₄-alumina fixes | Agree | Standard sorbent chemistry; HIGH is justified. KMnO₄ media shed coloured dust: add a downstream scrim. |
| A17 | Knitted pad 33/70/84 % at 3/5/10 µm, d50 ~4 µm | Agree at 2 m/s | Stk 0.38/1.06/4.25 re-derived; Landahl–Herrmann η = 0.14/0.52/0.85; ln P = −2.18η → 27/68/84 %. Missed: at 3 L/s (~0.8 m/s) Stk falls 2.5× and d50 rises to ~6–7 µm. Real knitted-mesh η is below the isolated-cylinder value at Re_f ≈ 13. |
| A18 | C-1 total 40/70/110 Pa, 55–65 g, $2–4 | Arithmetic agree; margin/COGS LOW | 29+9+2, 48+18+5, 72+30+10. There is no margin, the mid-range media ΔP is assumed, and the pad and flame-trap are excluded. COGS cannot be assessed without web access. |
| A19 | Temperature limits (EVA, PP electret, PA hot-melt, PP-GF/PBT-GF, neutral silicone) | Agree; **example products corrected** | The limits match the auditor's recall. However, Momentive RTV 106/108 and Permatex high-temp red are, to the auditor's recollection, acetoxy-cure, contradicting "neutral cure". Fixed in §A7. VERIFY 22. |
| A20 | UL 710B: 5 mg/m³ via EPA Method 202; baffle→prefilter→HEPA→carbon, interlocks | Agree (recall) | Matches the auditor's recollection. MED is appropriate. The "10–50 g carbon per L/s" ratio understates commercial practice (tens of kg at 100–500 L/s ≈ 20–500 g per L/s), so PanHalo's deficit is 5–50×, not 2–10×. |
| A21 | P100 pancake ~42 L/min per filter, ~7× too little | Agree | NIOSH tests at 85 L/min per pair, i.e. 42.5 L/min = 0.71 L/s each; 5/0.71 = 7.0. This is a test flow, not a "rating". |
| A22 | EN 1822-5 IPA conditioning | Cannot assess | ISO 16890-4 is the IPA discharge method; the auditor is unsure that EN 1822-5 contains an equivalent. VERIFY 26. |

**Added insights**
1. **Quality-factor check ties ΔP to discharged efficiency independently of grade labels.** Mechanical fibrous media have q = −ln P / ΔP ≈ 0.015–0.03 Pa⁻¹ at MPPS (glass HEPA: 8.1/300 ≈ 0.027). With ~40 Pa of media ΔP at 5 L/s, the discharged MPPS efficiency is at most ~45–70 % whatever the label. Only higher-q media (nanofibre, q ≈ 0.03–0.05 if datasheets hold) improve this at fixed ΔP. That makes nanofibre-on-synthetic, which is mechanical and does not discharge, worth a prototype pack.
2. **Steam/condensation is the under-treated failure mode.** Low flow while boiling saturates the cartridge, wetting electret and carbon (capacity loss, mould, odour) and possibly carrying grease emulsion through. Fan logic should key off humidity as well as temperature.
3. **Zero ΔP margin.** The recommended C-1 lands exactly on 70 Pa only at mid-range media values and with no grease loading; the life model allows a 1.5–2× rise. Either take the 110 Pa fan scenario as baseline or reduce particulate media ΔP.
4. **Carbon mass is the key odour-life input and is double-uncertain** (basis-weight split for pleated combi, carbon fraction for honeycomb). Both C-1 and C-2 life claims could be ~25–60 % lower.
5. **Ethanol and water dominate carbon loading on wine-deglaze and boiling cooks**, and are later displaced or desorbed ("stale smell"). A cook-count life model should weight these events.
6. **Carbon/KMnO₄ fines shedding** downstream into the fan and room: add a downstream scrim.
7. **Flow-dependent pre-separation**: the knitted pad's cut size roughly doubles at low speed, so more coarse grease reaches the fine media in the 3 L/s mode.
